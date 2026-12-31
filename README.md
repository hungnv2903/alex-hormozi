# Alex Hormozi — Dự Án Dịch Thuật & Biên Tập Sách (EN → VI)

Dự án biên dịch và bản địa hóa trọn bộ sách của **Alex Hormozi** sang tiếng Việt theo kiến trúc **Git-Native + Sharded Chapter Pipeline** (làm việc xuyên suốt qua mọi phiên chat Agent và mọi thiết bị trên branch `translate`).

## Cấu Trúc Thư Mục & Tài Liệu Trung Tâm

- **[`AGENTS.md`](AGENTS.md)** — Quy tắc điều phối cốt lõi và chuẩn đặt tên của repository.
- **[`.agents/skills/book-translation/`](.agents/skills/book-translation/SKILL.md)** — Skill đóng gói toàn bộ quy trình dịch thuật, hiệu đính, trích xuất ảnh PDF, kiểm định tự động (`audit`) và xuất bản (`compile`).
- **[`TRANSLATION_STATUS.md`](TRANSLATION_STATUS.md)** — Bảng điều phối tiến độ 6 cuốn sách và từng chương (`raw` → `draft` → `done` → `reviewed`).
- **[`_bmad/custom/knowledge/translation-guide.md`](_bmad/custom/knowledge/translation-guide.md)** — Từ điển thuật ngữ chuẩn (Glossary), văn phong Alex Hormozi, quy tắc số `#,###` và quy ước hình ảnh `assets/images/`.
- **`pdf/` | `en/` | `vi/` | `assets/images/` | `notes/`** — Nguồn PDF gốc, bản tiếng Anh, bản tiếng Việt (không gắn hậu tố version trên tên file), kho ảnh minh họa và ghi chú đúc kết.

## Cách Làm Việc Trên Mọi Thiết Bị

1. Đồng bộ branch `translate`: `git checkout translate && git pull`
2. Mở phiên chat với Agent và yêu cầu tự nhiên, ví dụ:
   - *"Làm tiếp mục ưu tiên kế tiếp trong `TRANSLATION_STATUS.md`"*
   - *"Tách chương cuốn `$100M Leads` và chuẩn bị biên tập"*
   - *"Review độc lập Phần I cuốn `$100M Offers` bằng `/bmad-review`"*

## Bộ Lệnh CLI (`src/book_tools.py` / `book_pipeline.py`)

- **Kiểm định chất lượng kỹ thuật & định dạng (OCR, thẻ `<u>`, `######`, chuẩn số `#,###`, link ảnh, khớp shard EN–VI):**
  ```bash
  python3 src/book_tools.py audit vi/100M-OFFERS-Alex-Hormozi_vi --en-dir en/100M-OFFERS-Alex-Hormozi_en --strict
  ```
- **Kiểm tra toàn vẹn cấu trúc tất cả thư mục sách đã tách shard:**
  ```bash
  python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check . --all
  ```
- **Gộp các shard chương thành 1 file `.md` đơn hoàn chỉnh để đọc/xuất bản:**
  ```bash
  python3 src/book_tools.py compile vi/100M-OFFERS-Alex-Hormozi_vi -o vi/100M-OFFERS-Alex-Hormozi_vi.md
  ```
- **Làm sạch sơ bộ rác OCR (`Copyright`, số trang rời) trên file Markdown:**
  ```bash
  python3 src/book_tools.py clean-ocr <path_to_md>
  ```
- **Quét / trích xuất hình ảnh từ PDF gốc:**
  ```bash
  uv run --with pymupdf src/book_tools.py pdf-images pdf/100M-LEADS-Alex-Hormozi_en.pdf --pages 20-40 --out-dir assets/images/100m-leads
  ```
- **Chuyển PDF mới sang Markdown tiếng Anh thô:**
  ```bash
  uv run --with pymupdf4llm src/book_tools.py pdf-to-md pdf/<source.pdf> -o en/<target_en.md>
  ```