#!/usr/bin/env python3
# /// script
# dependencies = [
#   "pymupdf",
# ]
# ///
"""
Bộ công cụ tiện ích hỗ trợ workflow dịch thuật & biên tập sách theo chương (Sharded Markdown):
  - compile:    Gộp các shard trong thư mục sách thành 1 file Markdown đơn hoàn chỉnh để xuất bản/đọc liền mạch.
  - clean-ocr:  Làm sạch sơ bộ rác OCR (Copyright chân trang, số trang đứng lẻ, thẻ <u> đứt dòng) trên file Markdown.
  - pdf-images: Tìm hoặc trích xuất hình ảnh / render vùng trang từ PDF gốc ra assets/images/<slug>/.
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


def strip_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Tách YAML frontmatter (nếu có) khỏi nội dung Markdown của shard (hỗ trợ cả LF và CRLF)."""
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}, normalized
    end = normalized.find("\n---\n", 4)
    if end == -1:
        return {}, normalized
    raw_fm = normalized[4:end]
    meta: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    body = normalized[end + 5 :]
    return meta, body


def ordered_shards(folder: Path) -> list[Path]:
    """Lấy danh sách các shard theo đúng thứ tự trong .shards.json hoặc theo link trong file chính."""
    main_md = folder / f"{folder.name}.md"
    shards_json = folder / ".shards.json"

    ordered: list[Path] = []
    seen: set[str] = set()

    # Ưu tiên thứ tự link hiện tại trong file index chính (phản ánh cả các shard thêm/sửa sau khi build)
    if main_md.is_file():
        content = main_md.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^)#]+\.md)\)", content):
            rel = match.group(1)
            candidate = (folder / rel).resolve()
            if candidate.is_file() and candidate.parent == folder.resolve() and candidate.name != main_md.name:
                if candidate.name not in seen:
                    meta, _ = strip_frontmatter(candidate.read_text(encoding="utf-8"))
                    if "part_of" in meta:
                        ordered.append(candidate)
                        seen.add(candidate.name)

    # Fallback sang .shards.json nếu file chính chưa liệt kê đủ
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
        _, body = strip_frontmatter(shard.read_text(encoding="utf-8"))
        # Chuẩn hóa đường dẫn ảnh khi xuất từ thư mục cấp 2 (vi/<book>/<shard>.md) ra cấp 1 (vi/<book>.md)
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
            # Nếu ngay sau dòng Copyright là dòng trống + số trang + dòng trống thì bỏ luôn số trang đó
            while i < n and not lines[i].strip():
                i += 1
            if i < n and STANDALONE_PAGE_RE.match(lines[i]):
                removed_pages += 1
                i += 1
            continue
        cleaned_lines.append(line)
        i += 1

    result = "\n".join(cleaned_lines)
    # Rút gọn quá 2 dòng trống liên tiếp thành 1 dòng trống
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
            "Lỗi: Chưa cài đặt PyMuPDF. Chạy bằng: uv run --with pymupdf src/book_tools.py pdf-images ...",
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Công cụ hỗ trợ biên tập sách dạng shard.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_compile = sub.add_parser("compile", help="Gộp các shard trong thư mục sách thành 1 file .md hoàn chỉnh.")
    p_compile.add_argument("folder", help="Đường dẫn tới thư mục sách đã tách shard (ví dụ: vi/Gym-Launch-Secrets-Alex_Hormozi_vi)")
    p_compile.add_argument("-o", "--output", help="Đường dẫn file đầu ra (mặc định: <parent>/<folder_name>.md)")
    p_compile.set_defaults(func=cmd_compile)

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

    return parser


if __name__ == "__main__":
    cli = build_parser()
    ns = cli.parse_args()
    sys.exit(ns.func(ns))
