#!/usr/bin/env python3
# /// script
# dependencies = [
#   "pymupdf",
#   "pymupdf4llm",
# ]
# ///
"""
book_pipeline.py — CLI toàn diện cho quy trình Dịch thuật & Biên tập sách (PDF -> EN/VI Shards -> Audit -> Compile).

Các lệnh chính:
  - pdf-to-md:  Chuyển file PDF gốc sang Markdown tiếng Anh thô (dùng pymupdf4llm).
  - clean-ocr:  Dọn rác OCR chân trang (Copyright, số trang đứng lẻ, dòng trống thừa).
  - pdf-images: Quét, trích xuất ảnh nhúng hoặc render trang vector từ PDF ra PNG.
  - audit:      Kiểm định tự động chất lượng bản dịch Markdown (1 file hoặc cả thư mục shard):
                  * Rác OCR (Copyright, số trang rời, khối Start of picture text chưa cắt ảnh)
                  * Thẻ <u>...</u> bị vỡ hoặc còn sót
                  * Heading ###### thô chưa phân cấp
                  * Code fence ``` bị lẻ
                  * Số hàng nghìn dùng dấu chấm kiểu VN ($5.000, 10.000) thay vì #,### ($5,000, 10,000)
                  * Link hình ảnh bị gãy (file ảnh không tồn tại trên đĩa)
                  * Cảnh báo nghi vấn bẫy dịch máy ("trong chương trình này/tiếp theo" khi EN là "chapter")
                  * Kiểm tra khớp 1-đối-1 danh sách shard với thư mục tiếng Anh gốc (--en-dir)
  - compile:    Gộp các shard trong thư mục sách thành 1 file Markdown đơn hoàn chỉnh để xuất bản.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

COPYRIGHT_RE = re.compile(
    r"^\s*Copyright\s*©.*?(?:ACQUISITION\.COM|NOT FOR DISTRIBUTION|KHÔNG ĐƯỢC PHÉP SAO CHÉP).*$",
    re.IGNORECASE,
)
STANDALONE_PAGE_RE = re.compile(r"^\s*\d{1,4}\s*$")
RAW_H6_RE = re.compile(r"^######\s+")
PICTURE_BLOCK_RE = re.compile(r"<!--\s*Start of picture text\s*-->", re.IGNORECASE)
UNDERLINE_TAG_RE = re.compile(r"</?u>", re.IGNORECASE)
DOT_THOUSANDS_RE = re.compile(
    r"(?:\$\s*[1-9]\d{0,2}(?:\.\d{3})+|\b[1-9]\d{0,2}(?:\.\d{3})+\s*(?:USD|đô|điểm|khách|người|hội viên|phòng gym|năm|tháng|ngày|%))",
    re.IGNORECASE,
)
CHAPTER_TRAP_RE = re.compile(
    r"\b(?:trong|ở|cuối|đầu|sau)\s+chương\s+trình\s+(?:này|tiếp theo|trước|sau)\b",
    re.IGNORECASE,
)
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def strip_frontmatter(text: str) -> tuple[dict[str, str], str, int]:
    """Tách YAML frontmatter khỏi nội dung Markdown. Trả về (meta, body, body_start_line_1_indexed)."""
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}, normalized, 1
    end = normalized.find("\n---\n", 4)
    if end == -1:
        return {}, normalized, 1
    raw_fm = normalized[4:end]
    meta: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    body = normalized[end + 5 :]
    start_line = normalized[: end + 5].count("\n") + 1
    return meta, body, start_line


def ordered_shards(folder: Path) -> list[Path]:
    """Lấy danh sách các shard theo đúng thứ tự trong file index chính hoặc .shards.json."""
    main_md = folder / f"{folder.name}.md"
    shards_json = folder / ".shards.json"

    ordered: list[Path] = []
    seen: set[str] = set()

    if main_md.is_file():
        content = main_md.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^)#]+\.md)\)", content):
            rel = match.group(1)
            candidate = (folder / rel).resolve()
            if candidate.is_file() and candidate.parent == folder.resolve() and candidate.name != main_md.name:
                if candidate.name not in seen:
                    meta, _, _ = strip_frontmatter(candidate.read_text(encoding="utf-8"))
                    if "part_of" in meta:
                        ordered.append(candidate)
                        seen.add(candidate.name)

    if shards_json.is_file():
        plan = json.loads(shards_json.read_text(encoding="utf-8"))
        for group in plan.get("groups", []):
            for item in group.get("shards", []):
                fname = item.get("file", "")
                candidate = folder / fname
                if candidate.is_file() and fname not in seen:
                    ordered.append(candidate)
                    seen.add(fname)

    return ordered


def cmd_pdf_to_md(args: argparse.Namespace) -> int:
    try:
        import pymupdf4llm
    except ImportError:
        print(
            "Lỗi: Chưa cài pymupdf4llm. Chạy bằng: uv run --with pymupdf4llm <script> pdf-to-md ...",
            file=sys.stderr,
        )
        return 1

    input_pdf = Path(args.pdf)
    if not input_pdf.is_file():
        print(f"Lỗi: Không tìm thấy file PDF '{input_pdf}'", file=sys.stderr)
        return 1

    out_path = Path(args.output) if args.output else Path("en") / f"{input_pdf.stem}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Đang trích xuất Markdown từ '{input_pdf}'...")
    md_content = pymupdf4llm.to_markdown(str(input_pdf))
    out_path.write_text(md_content, encoding="utf-8")
    print(f"Hoàn tất: {out_path} ({len(md_content):,} ký tự)")
    return 0


def cmd_compile(args: argparse.Namespace) -> int:
    folder = Path(args.folder).resolve()
    if not folder.is_dir():
        print(f"Lỗi: Không tìm thấy thư mục shard '{folder}'", file=sys.stderr)
        return 1

    shards = ordered_shards(folder)
    if not shards:
        print(f"Lỗi: Không tìm thấy shard hợp lệ trong '{folder}'", file=sys.stderr)
        return 1

    out_path = Path(args.output).resolve() if args.output else folder.parent / f"{folder.name}.md"

    parts: list[str] = []
    for shard in shards:
        _, body, _ = strip_frontmatter(shard.read_text(encoding="utf-8"))
        if out_path.parent == folder.parent:
            body = body.replace("](../../assets/", "](../assets/")
        parts.append(body.strip("\n"))

    compiled = "\n\n".join(parts) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(compiled, encoding="utf-8")
    print(f"Đã gộp {len(shards)} shard -> {out_path} ({len(compiled):,} ký tự)")
    return 0


def cmd_clean_ocr(args: argparse.Namespace) -> int:
    target = Path(args.file)
    if not target.is_file():
        print(f"Lỗi: Không tìm thấy file '{target}'", file=sys.stderr)
        return 1

    original = target.read_text(encoding="utf-8")
    lines = original.splitlines()

    cleaned_lines: list[str] = []
    removed_copyright = 0
    removed_pages = 0

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if COPYRIGHT_RE.match(line):
            removed_copyright += 1
            i += 1
            while i < n and not lines[i].strip():
                i += 1
            if i < n and STANDALONE_PAGE_RE.match(lines[i]):
                removed_pages += 1
                i += 1
            continue
        cleaned_lines.append(line)
        i += 1

    result = "\n".join(cleaned_lines)
    result = re.sub(r"\n{3,}", "\n\n", result).strip() + "\n"

    out_path = Path(args.output) if args.output else target
    if args.dry_run:
        print(
            f"[Dry-run] {target}: sẽ xóa {removed_copyright} dòng Copyright, "
            f"{removed_pages} dòng số trang đi kèm."
        )
        return 0

    out_path.write_text(result, encoding="utf-8")
    print(
        f"Đã dọn OCR {out_path}: xóa {removed_copyright} dòng Copyright, "
        f"{removed_pages} số trang đi kèm."
    )
    return 0


def parse_page_range(spec: str, max_pages: int) -> list[int]:
    pages: set[int] = set()
    for token in spec.split(","):
        token = token.strip()
        if not token:
            continue
        if "-" in token:
            a, b = token.split("-", 1)
            start, end = max(1, int(a)), min(max_pages, int(b))
            pages.update(range(start, end + 1))
        else:
            p = int(token)
            if 1 <= p <= max_pages:
                pages.add(p)
    return sorted(pages)


def cmd_pdf_images(args: argparse.Namespace) -> int:
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print(
            "Lỗi: Chưa cài đặt PyMuPDF. Chạy bằng: uv run --with pymupdf <script> pdf-images ...",
            file=sys.stderr,
        )
        return 1

    pdf_path = Path(args.pdf)
    if not pdf_path.is_file():
        print(f"Lỗi: Không tìm thấy PDF '{pdf_path}'", file=sys.stderr)
        return 1

    doc = fitz.open(pdf_path)
    total = len(doc)
    pages = parse_page_range(args.pages, total) if args.pages else list(range(1, total + 1))

    out_dir = Path(args.out_dir) if args.out_dir else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    found = 0
    for pno in pages:
        page = doc[pno - 1]
        imgs = page.get_images(full=True)
        if not imgs and not args.render_pages:
            continue
        if args.render_pages and out_dir:
            pix = page.get_pixmap(dpi=args.dpi)
            dest = out_dir / f"page_{pno:03d}.png"
            pix.save(dest)
            found += 1
            print(f"Trang {pno:3d}: đã render -> {dest}")
            continue

        for idx, img in enumerate(imgs, 1):
            xref = img[0]
            base = doc.extract_image(xref)
            w, h, ext = base["width"], base["height"], base["ext"]
            if w < args.min_size or h < args.min_size:
                continue
            found += 1
            if out_dir:
                dest = out_dir / f"p{pno:03d}_img{idx:02d}.{ext}"
                dest.write_bytes(base["image"])
                print(f"Trang {pno:3d} [#{idx}] ({w}x{h}): đã lưu -> {dest}")
            else:
                print(f"Trang {pno:3d} [#{idx}]: {w}x{h} ({ext})")

    print(f"Tổng số trang quét: {len(pages)}/{total} | Hình ảnh khớp: {found}")
    return 0


def audit_single_file(md_file: Path) -> list[dict[str, object]]:
    """Quét một file Markdown để tìm các lỗi định dạng/OCR/dịch thuật theo quy chuẩn dự án."""
    issues: list[dict[str, object]] = []
    raw_text = md_file.read_text(encoding="utf-8")
    _, body, start_line = strip_frontmatter(raw_text)
    lines = body.splitlines()

    in_fence = False
    fence_count = 0

    for offset, line in enumerate(lines):
        lineno = start_line + offset
        stripped = line.strip()

        if stripped.startswith("```"):
            in_fence = not in_fence
            fence_count += 1
            continue

        if COPYRIGHT_RE.match(line):
            issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "copyright", "detail": stripped[:90]})

        if not in_fence and STANDALONE_PAGE_RE.match(line):
            prev_empty = offset == 0 or not lines[offset - 1].strip()
            next_empty = offset == len(lines) - 1 or not lines[offset + 1].strip()
            if prev_empty and next_empty:
                issues.append({"file": str(md_file), "line": lineno, "severity": "warning", "rule": "standalone-page-number", "detail": f"Số đứng lẻ: '{stripped}'"})

        if not in_fence and RAW_H6_RE.match(line):
            issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "raw-h6-heading", "detail": stripped[:90]})

        if PICTURE_BLOCK_RE.search(line):
            issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "unextracted-picture-text", "detail": "Còn khối <!-- Start of picture text --> chưa thay bằng ảnh PNG"})

        if not in_fence and UNDERLINE_TAG_RE.search(line):
            issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "html-underline-tag", "detail": stripped[:90]})

        if not in_fence:
            for m in DOT_THOUSANDS_RE.finditer(line):
                issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "number-format-dot-thousands", "detail": f"Sai chuẩn #,###: '{m.group(0)}'"})

            for m in CHAPTER_TRAP_RE.finditer(line):
                issues.append({"file": str(md_file), "line": lineno, "severity": "warning", "rule": "chapter-vs-program-trap", "detail": f"Kiểm tra bẫy dịch 'chapter': '{m.group(0)}'"})

            for m in MD_IMAGE_RE.finditer(line):
                img_target = m.group(1)
                if img_target.startswith(("http://", "https://")):
                    continue
                resolved = (md_file.parent / img_target).resolve()
                if not resolved.is_file():
                    issues.append({"file": str(md_file), "line": lineno, "severity": "error", "rule": "broken-image-link", "detail": f"Không tìm thấy ảnh: '{img_target}'"})

    if fence_count % 2 != 0:
        issues.append({"file": str(md_file), "line": start_line + len(lines) - 1, "severity": "error", "rule": "unbalanced-code-fence", "detail": f"Tổng số dấu ``` là lẻ ({fence_count})"})

    return issues


def cmd_audit(args: argparse.Namespace) -> int:
    target = Path(args.target)
    if not target.exists():
        print(f"Lỗi: Không tìm thấy '{target}'", file=sys.stderr)
        return 1

    files_to_check: list[Path] = []
    if target.is_file():
        files_to_check.append(target)
    else:
        shards = ordered_shards(target)
        if shards:
            files_to_check.extend(shards)
        else:
            files_to_check.extend(
                sorted(p for p in target.glob("*.md") if p.name != f"{target.name}.md")
            )

    all_issues: list[dict[str, object]] = []

    if args.en_dir and target.is_dir():
        en_dir = Path(args.en_dir)
        if not en_dir.is_dir():
            print(f"Lỗi: Không tìm thấy thư mục EN '{en_dir}'", file=sys.stderr)
            return 1
        en_names = [p.name for p in ordered_shards(en_dir)]
        vi_names = [p.name for p in files_to_check]
        missing_in_vi = sorted(set(en_names) - set(vi_names))
        extra_in_vi = sorted(set(vi_names) - set(en_names))
        if missing_in_vi:
            all_issues.append({"file": str(target), "line": 0, "severity": "error", "rule": "shard-parity-missing", "detail": f"Thiếu shard bên VI so với EN: {missing_in_vi}"})
        if extra_in_vi:
            all_issues.append({"file": str(target), "line": 0, "severity": "warning", "rule": "shard-parity-extra", "detail": f"Shard thừa bên VI so với EN: {extra_in_vi}"})

    for f in files_to_check:
        all_issues.extend(audit_single_file(f))

    errors = [x for x in all_issues if x["severity"] == "error"]
    warnings = [x for x in all_issues if x["severity"] == "warning"]

    if args.json:
        print(
            json.dumps(
                {
                    "ok": len(errors) == 0,
                    "checked_files": len(files_to_check),
                    "error_count": len(errors),
                    "warning_count": len(warnings),
                    "issues": all_issues,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"Đã kiểm định {len(files_to_check)} file trong '{target}': {len(errors)} lỗi, {len(warnings)} cảnh báo.")
        for item in all_issues:
            tag = "ERROR" if item["severity"] == "error" else "WARN "
            loc = f"{item['file']}:{item['line']}" if item["line"] else str(item["file"])
            print(f"  [{tag}] ({item['rule']}) {loc} — {item['detail']}")

    return 1 if (errors and args.strict) else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI quy trình dịch thuật & biên tập sách theo chương (Sharded Markdown).")
    sub = parser.add_subparsers(dest="command", required=True)

    p_pdf2md = sub.add_parser("pdf-to-md", help="Chuyển PDF tiếng Anh gốc sang Markdown thô.")
    p_pdf2md.add_argument("pdf", help="Đường dẫn file PDF nguồn")
    p_pdf2md.add_argument("-o", "--output", help="File Markdown đầu ra (mặc định: en/<pdf_stem>.md)")
    p_pdf2md.set_defaults(func=cmd_pdf_to_md)

    p_clean = sub.add_parser("clean-ocr", help="Xóa dòng Copyright chân trang và số trang đi kèm.")
    p_clean.add_argument("file", help="File Markdown cần làm sạch")
    p_clean.add_argument("-o", "--output", help="File đầu ra (mặc định: ghi đè file đầu vào)")
    p_clean.add_argument("--dry-run", action="store_true", help="Chỉ thống kê, không ghi file")
    p_clean.set_defaults(func=cmd_clean_ocr)

    p_pdf = sub.add_parser("pdf-images", help="Quét hoặc trích xuất hình ảnh từ PDF gốc.")
    p_pdf.add_argument("pdf", help="Đường dẫn file PDF trong pdf/")
    p_pdf.add_argument("--pages", help="Khoảng trang cần quét, ví dụ: 120-140 hoặc 15,18,22")
    p_pdf.add_argument("--out-dir", help="Thư mục xuất ảnh (bỏ trống nếu chỉ muốn liệt kê)")
    p_pdf.add_argument("--render-pages", action="store_true", help="Render nguyên trang thành PNG (hữu ích khi sơ đồ là vector)")
    p_pdf.add_argument("--dpi", type=int, default=200, help="DPI khi render trang (mặc định: 200)")
    p_pdf.add_argument("--min-size", type=int, default=80, help="Kích thước tối thiểu (px) để lọc bỏ icon nhỏ")
    p_pdf.set_defaults(func=cmd_pdf_images)

    p_audit = sub.add_parser("audit", help="Kiểm định chất lượng kỹ thuật & quy chuẩn định dạng trên file hoặc thư mục shard.")
    p_audit.add_argument("target", help="Đường dẫn tới 1 file .md hoặc thư mục sách đã tách shard")
    p_audit.add_argument("--en-dir", help="Thư mục shard tiếng Anh tương ứng để kiểm tra khớp 1-đối-1")
    p_audit.add_argument("--json", action="store_true", help="Xuất kết quả dưới dạng JSON")
    p_audit.add_argument("--strict", action="store_true", help="Trả về exit code 1 nếu có bất kỳ lỗi (error) nào")
    p_audit.set_defaults(func=cmd_audit)

    p_compile = sub.add_parser("compile", help="Gộp các shard trong thư mục sách thành 1 file .md hoàn chỉnh.")
    p_compile.add_argument("folder", help="Đường dẫn tới thư mục sách đã tách shard (ví dụ: vi/100M-OFFERS-Alex-Hormozi_vi)")
    p_compile.add_argument("-o", "--output", help="Đường dẫn file đầu ra (mặc định: <parent>/<folder_name>.md)")
    p_compile.set_defaults(func=cmd_compile)

    return parser


if __name__ == "__main__":
    cli = build_parser()
    ns = cli.parse_args()
    sys.exit(ns.func(ns))
