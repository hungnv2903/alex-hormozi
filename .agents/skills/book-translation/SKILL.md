---
name: book-translation
description: >-
  End-to-end Git-native book translation, transcreation, copy-editing, OCR cleanup,
  PDF figure extraction, automated quality auditing, and compilation workflow (EN -> VI).
  Use this skill whenever the user asks to translate, edit, proofread, onboard, shard,
  audit, extract PDF figures for, or compile any book or chapter in this project,
  or asks to continue the next pending translation task in TRANSLATION_STATUS.md.
---

# Book Translation & Transcreation Pipeline (`book-translation`)

Quy trình chuẩn hóa khép kín để biên dịch, hiệu đính (transcreation & copy-editing), trích xuất minh họa và xuất bản sách dài kỳ từ tiếng Anh sang tiếng Việt với tính nhất quán xuyên phiên / đa thiết bị.

## Nguồn Tri Thức & Cấu Hình Dự Án (Context Hygiene)

Trước khi thực thi, luôn đọc **đúng và đủ** ngữ cảnh tối giản sau:
1. **Bảng điều phối tiến độ:** [`TRANSLATION_STATUS.md`](../../../TRANSLATION_STATUS.md) — xác định cuốn sách, chương/shard mục tiêu và trạng thái (`raw` → `draft` → `done` → `reviewed`).
2. **Quy chuẩn dịch thuật & Glossary của dự án:** [`_bmad/custom/knowledge/translation-guide.md`](../../../_bmad/custom/knowledge/translation-guide.md) — văn phong tác giả, bảng thuật ngữ giữ nguyên vs dịch tiếng Việt, chuẩn định dạng số `#,###` và quy ước đường dẫn ảnh.
3. **Nguyên tắc nạp tài liệu tiết kiệm token:**
   - Với sách lớn đã tách shard (`>50 KB`): chỉ mở file index của thư mục sách để tra tên shard, sau đó **chỉ đọc đúng cặp 1 shard tiếng Anh (`en/<Book_en>/<shard>.md`) + 1 shard tiếng Việt (`vi/<Book_vi>/<shard>.md`)** đang xử lý. Tuyệt đối **không** đọc thư mục `.source/` hay đọc toàn bộ các chương khác không liên quan.

---

## Công Cụ CLI Tích Hợp

Mọi thao tác kỹ thuật được đóng gói trong [`scripts/book_pipeline.py`](./scripts/book_pipeline.py):

```bash
# 1. Chuyển PDF mới sang Markdown tiếng Anh thô
uv run --with pymupdf4llm .agents/skills/book-translation/scripts/book_pipeline.py pdf-to-md pdf/<Book>.pdf -o en/<Book_en>.md

# 2. Dọn sơ bộ rác OCR (Copyright chân trang & số trang đi kèm)
python3 .agents/skills/book-translation/scripts/book_pipeline.py clean-ocr <file.md>

# 3. Quét hoặc trích xuất hình minh họa từ PDF gốc
uv run --with pymupdf .agents/skills/book-translation/scripts/book_pipeline.py pdf-images pdf/<Book>.pdf --pages 40-55 --out-dir assets/images/<slug>

# 4. Kiểm định tự động lỗi OCR, thẻ <u>, ######, số $5.000, ảnh gãy & khớp shard EN-VI
python3 .agents/skills/book-translation/scripts/book_pipeline.py audit <file_or_shard_dir> --en-dir <en_shard_dir> --strict

# 5. Gộp toàn bộ shard của một cuốn thành 1 file Markdown hoàn chỉnh
python3 .agents/skills/book-translation/scripts/book_pipeline.py compile vi/<Book_vi> -o vi/<Book_vi>.md
```

---

## 4 Luồng Thực Thi Chuẩn (Standard Operating Workflows)

### Luồng A: Khởi Tạo Sách Mới (`raw` Monolith → Sharded Pipeline)
Áp dụng khi bắt đầu làm một cuốn sách mới (ví dụ `$100M Leads`, `$100M Money Models`):
1. **Tiền xử lý OCR:** Chạy `clean-ocr` trên cả file `en/<Book_en>.md` và `vi/<Book_vi>.md` (nếu đã có bản dịch thô).
2. **Phân loại theo kích thước:**
   - **File nhỏ (`< 50 KB`, ví dụ phụ bản `Lost Chapters` hoặc `Bonus`):** Giữ nguyên dạng file đơn `en/<Book_en>.md` và `vi/<Book_vi>.md` để biên tập trực tiếp, không cần tách shard.
   - **Sách lớn (`>= 50 KB`):** Kích hoạt skill **`bmad-shard-pro`** để tách cả bản EN (`en/<Book_en>/`) và bản VI (`vi/<Book_vi>/`) theo ranh giới Phần/Chương.
     - **Bắt buộc khớp 1-đối-1:** Đặt tên file shard giữa `en/<Book_en>/` và `vi/<Book_vi>/` trùng khớp 100% (ví dụ `00-frontmatter.md`, `ch01-...md`, ..., `90-conclusion.md`).
     - Sau khi tách shard, xóa file đơn bản nháp thô cũ ở ngoài thư mục `en/` và `vi/` (bản gốc trước khi tách đã được `bmad-shard-pro` lưu trong `.source/`). Khi toàn bộ cuốn sách đạt `done`, mới dùng lệnh `compile` để xuất file đơn hoàn chỉnh `vi/<Book_vi>.md`.
3. **Cập nhật bảng điều phối:** Lập bảng theo dõi từng shard trong `TRANSLATION_STATUS.md`.

### Luồng B: Biên Tập / Dịch Thuật Từng Chương (`raw` / `draft` → `done`)
Áp dụng trong mỗi phiên làm việc hàng ngày:
1. **Đọc song song 1-đối-1:** Đọc toàn văn shard EN gốc và shard VI tương ứng.
2. **Hiệu đính & Bản địa hóa (Transcreation):**
   - Đối chiếu từng đoạn để khôi phục mọi câu/dòng bị dịch sót và sửa mọi con số bị lệch.
   - Tái cấu trúc câu theo nhịp tiếng Việt tự nhiên, gãy gọn, giàu năng lượng theo đúng giọng tác giả; đồng nhất thuật ngữ theo `translation-guide.md`.
   - Chuẩn hóa toàn bộ con số sang định dạng `#,###` (`$10,000`, `1,000`, `2.5`).
   - Phân cấp lại tiêu đề Markdown (`## Phần`, `### Chương`, `####`, `#####`), xóa sạch `######` thô, thẻ `<u>` vỡ, dòng `Copyright`, số trang rời và nối các câu bị ngắt trang.
3. **Xử lý hình ảnh minh họa:**
   - Nếu gặp `<!-- Start of picture text -->` hoặc sơ đồ/bảng vẽ trong PDF: tìm trang PDF tương ứng, dùng `pdf-images` (hoặc PyMuPDF `fitz` crop vùng vector) xuất ảnh sắc nét sang `assets/images/<book-slug>/<part_2d>-<chapter_2d>-<index_2d>.png`.
   - Chèn link ảnh chuẩn (`../../assets/images/<slug>/<file>.png` cho file trong thư mục shard; `../assets/images/<slug>/<file>.png` cho file đơn ở `vi/`) và xóa khối text OCR vỡ.
4. **Chạy cổng kiểm định chất lượng (Quality Gate):**
   - Xem chi tiết tại [`references/quality-gates.md`](./references/quality-gates.md).
   - Chạy `book_pipeline.py audit <shard_hoặc_thư_mục> --strict` → đảm bảo **0 errors**.
   - Nếu là sách shard: chạy `python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check vi/<Book_vi>` (và chạy lệnh `map` nếu có sửa `title`/`summary` trong frontmatter).
5. **Cập nhật trạng thái:** Đánh dấu shard sang `done` và cập nhật mục **Việc Kế Tiếp Ưu Tiên** trong `TRANSLATION_STATUS.md`.

### Luồng C: Kiểm Duyệt Độc Lập (`done` → `reviewed`)
Khi người dùng yêu cầu review chất lượng độc lập:
1. Gọi skill **`bmad-review`** trên shard hoặc cụm chương cần kiểm duyệt (hệ thống tự nạp `_bmad/custom/bmad-review.toml` và `translation-guide.md`).
2. Khắc phục các phát hiện xác đáng, chạy lại `book_pipeline.py audit --strict` và nâng trạng thái lên `reviewed`.

### Luồng D: Đóng Gói Xuất Bản & Đúc Kết Kiến Thức (Book Completion)
Khi 100% các shard của một cuốn sách đạt `done` (hoặc `reviewed`):
1. **Kiểm tra đồng bộ Mục lục & Parity:** Chạy `book_pipeline.py audit vi/<Book_vi> --en-dir en/<Book_en> --strict` và `shard_tool.py check vi/<Book_vi>`. Đảm bảo tên Phần/Chương trong shard mục lục khớp hoàn toàn với tiêu đề thực tế ở từng chương.
2. **Xuất bản file đơn nguyên cuốn:**
   `python3 .agents/skills/book-translation/scripts/book_pipeline.py compile vi/<Book_vi> -o vi/<Book_vi>.md`
3. **Đúc kết ghi chú (tùy chọn):** Dùng skill **`bmad-distill`** để tạo/cập nhật bản đúc kết kiến thức cốt lõi tại `notes/<BOOK-SLUG>.md`.
