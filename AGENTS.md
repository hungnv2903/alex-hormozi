# AGENTS.md — Quy Trình Dịch Thuật & Biên Tập Xuyên Phiên / Đa Thiết Bị

Repository này chứa dự án dịch thuật và biên tập trọn bộ sách của **Alex Hormozi** từ tiếng Anh sang tiếng Việt. Mọi trạng thái công việc được lưu trực tiếp trong Git (branch làm việc: `translate`) để bất kỳ phiên chat hay thiết bị nào cũng nối tiếp được ngay lập tức.

## 1. Tài Liệu Bắt Buộc Đọc Đầu Phiên

Trước khi dịch, hiệu đính hoặc trả lời câu hỏi về tiến độ, hãy đọc 2 file ngắn sau:
1. **[`TRANSLATION_STATUS.md`](TRANSLATION_STATUS.md)** — Bảng điều phối tiến độ toàn bộ 6 cuốn sách và trạng thái chi tiết từng chương (`raw` → `draft` → `reviewed` → `done`), cùng công việc kế tiếp ưu tiên.
2. **[`_bmad/custom/knowledge/translation-guide.md`](_bmad/custom/knowledge/translation-guide.md)** — Từ điển thuật ngữ chuẩn (Glossary), văn phong Alex Hormozi, quy tắc định dạng số `#,###`, quy ước phân cấp tiêu đề và đặt tên ảnh `assets/images/`.

## 2. Cấu Trúc Thư Mục

- `pdf/`: File PDF tiếng Anh gốc (dùng để đối chiếu bố cục và trích xuất hình minh họa).
- `en/`: Bản Markdown tiếng Anh. Các cuốn lớn (>50 KB) đang biên tập được tách theo chương bằng `bmad-shard-pro` vào thư mục `en/<Tên_Sách>/` (bản nguyên khối gốc nằm ở `.source/`).
- `vi/`: Bản dịch tiếng Việt. Các cuốn lớn đang biên tập được tách theo chương vào `vi/<Tên_Sách>/` để sửa độc lập từng chương; khi hoàn thiện có thể xuất lại thành file đơn `vi/<Tên_Sách>.md`.
- `assets/images/<book-slug>/`: Hình ảnh minh họa trích xuất từ PDF (`<part>-<chapter>-<index>.png`).
- `notes/`: Ghi chú đúc kết kiến thức cốt lõi theo từng cuốn/phần (có thể dùng skill `bmad-distill`).
- `src/book_tools.py`: Bộ công cụ CLI hỗ trợ tiền xử lý rác OCR, trích xuất ảnh từ PDF và gộp các shard chương thành file sách đơn hoàn chỉnh.

## 3. Quy Trình Thực Thi Chuẩn Trong Mỗi Phiên Chat

Khi người dùng yêu cầu *"Làm tiếp phần dịch đang dở"* hoặc chỉ định một chương cụ thể:

1. **Xác định mục tiêu:** Xem `TRANSLATION_STATUS.md` để lấy đúng cuốn và chương cần xử lý.
2. **Nạp ngữ cảnh tối giản (Context Hygiene):**
   - Đối với sách đã tách shard (ví dụ `vi/Gym-Launch-Secrets-Alex_Hormozi_vi/`): mở file mục lục chính để tra tên file shard, sau đó **chỉ đọc đúng shard tiếng Anh + shard tiếng Việt của chương đang làm** (không đọc toàn bộ sách hay thư mục `.source/`).
3. **Biên tập / Dịch thuật theo chuẩn `translation-guide.md`:**
   - Chuẩn hóa phân cấp tiêu đề (`## Phần`, `### Chương X: ...`, `####`, `#####`), xóa sạch `######` thô, dòng `Copyright`, số trang rời, thẻ `<u>` vỡ và nối câu bị ngắt trang.
   - Đồng nhất thuật ngữ theo Glossary và định dạng toàn bộ con số theo chuẩn `#,###` (`$10,000`, `1,000`).
   - Nếu chương có khối `<!-- Start of picture text -->` hoặc bảng/sơ đồ hình ảnh từ PDF: dùng `python3 src/book_tools.py extract-images` (hoặc PyMuPDF `fitz`) để kiểm tra trang PDF tương ứng, trích xuất ảnh PNG vào `assets/images/<book-slug>/` và chèn link ảnh vào đúng vị trí.
4. **Kiểm tra & Cập nhật trạng thái:**
   - Nếu sửa sách dạng shard: chạy `python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check <thư_mục_sách>` (và `map <thư_mục_sách>` nếu có đổi `title`/`summary` ở frontmatter).
   - Nếu người dùng yêu cầu review độc lập: chạy skill `bmad-review` trên shard vừa biên tập.
   - Cập nhật ngay trạng thái chương mới và mục **"Việc kế tiếp"** trong `TRANSLATION_STATUS.md`.
5. **Đồng bộ đa thiết bị:** Khi kết thúc phiên hoặc hoàn thành một mốc chương, `git commit` (ghi rõ tên sách & chương) và `git push` lên `origin/translate` theo yêu cầu của người dùng.

## 4. Lệnh Tiện Ích Nhanh (`src/book_tools.py` & `bmad-shard-pro`)

- Kiểm tra tính toàn vẹn của thư mục sách đã tách shard:
  `python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check vi/Gym-Launch-Secrets-Alex_Hormozi_vi`
- Gộp toàn bộ shard của một cuốn thành 1 file Markdown đơn sạch đẹp để đọc liền mạch / xuất bản:
  `python3 src/book_tools.py compile vi/Gym-Launch-Secrets-Alex_Hormozi_vi -o vi/Gym-Launch-Secrets-Alex_Hormozi_vi_compiled.md`
- Làm sạch sơ bộ rác OCR (`Copyright`, số trang rời, thẻ `<u>` đứt dòng) trên một file Markdown thô:
  `python3 src/book_tools.py clean-ocr <file.md>`
- Liệt kê / trích xuất hình ảnh từ các trang cụ thể của PDF gốc:
  `python3 src/book_tools.py pdf-images pdf/<file.pdf> --pages 120-135 --out-dir assets/images/<slug>`
