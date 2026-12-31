# Checklist Kiểm Định Xuất Bản (Quality Gates)

Mỗi chương/shard trước khi được chuyển sang trạng thái `done` trong `TRANSLATION_STATUS.md` bắt buộc phải vượt qua toàn bộ 5 nhóm tiêu chí dưới đây:

## 1. Đối Chiếu Nội Dung (1-to-1 Completeness)
- [ ] **Không sót đoạn / sót dòng:** Đã đọc song song shard tiếng Anh gốc (`en/<Book_en>/<shard>.md`) và shard tiếng Việt (`vi/<Book_vi>/<shard>.md`) từ dòng đầu tới dòng cuối. Các bảng biểu, danh sách bullet, chú thích chân trang có giá trị nội dung và hộp tóm tắt hành động (*Action Steps*) phải đầy đủ 100%.
- [ ] **Chính xác con số & phép tính:** Mọi con số doanh thu, chi phí, tỷ lệ phần trăm, bội số (`36:1`, `4.4x`, `0.001%`) khớp tuyệt đối với bản tiếng Anh gốc.
- [ ] **Bẫy dịch máy đã loại bỏ:**
  - `"chapter"` → **chương** (không bị dịch nhầm thành *"chương trình"*).
  - `"program"` → **chương trình tập / gói giải pháp**; `"programming"` → **thiết kế giáo án** (không dịch là *"lập trình"*).
  - `"guarantee"` → **Cam kết** (không dịch là *"bảo hành"* trừ khi nói về máy móc vật lý).

## 2. Văn Phong Bản Địa Hóa (Transcreation Voice)
- [ ] **Thoát ly cấu trúc tiếng Anh:** Không còn câu bị động nặng nề (*"điều này được thực hiện bởi..."*), không dịch từ-nối-từ.
- [ ] **Nhịp văn thực chiến:** Câu văn gãy gọn, trực diện, giữ đúng năng lượng mạnh mẽ, hài hước sắc sảo của tác giả.
- [ ] **Xưng hô nhất quán:** Tác giả xưng **tôi** (hoặc **chúng tôi** khi đại diện công ty/đội ngũ), gọi độc giả là **bạn** (hoặc **các bạn**). Trong hội thoại minh họa chốt sale, xưng hô tự nhiên theo ngữ cảnh Việt Nam.
- [ ] **Thuật ngữ chuẩn Glossary:** Tuân thủ tuyệt đối bảng thuật ngữ tại `_bmad/custom/knowledge/translation-guide.md`.

## 3. Định Dạng Số & Cấu Trúc Markdown
- [ ] **Chuẩn số `#,###`:** Dùng dấu phẩy `,` phân tách hàng nghìn và dấu chấm `.` cho phần thập phân trên toàn văn bản (`$10,000`, `1,500,000 USD`, `2.5 lần`). Không còn sót bất kỳ số kiểu `$5.000` hay `10.000 đô` nào.
- [ ] **Phân cấp tiêu đề chuẩn:**
  - `#`: Tên sách / Mục lục tổng (chỉ ở đầu sách).
  - `##`: Phần lớn (`## Phần I: ...`), Mở đầu, Kết luận, Phụ lục.
  - `###`: Tiêu đề Chương (`### Chương 1: ...`).
  - `####` & `#####`: Các mục và tiểu mục bên trong chương.
  - **0 thẻ `######` thô** từ OCR.
- [ ] **Sạch rác OCR:**
  - 0 dòng `Copyright © ...` hoặc `NOT FOR DISTRIBUTION`.
  - 0 số trang đứng lẻ một dòng; các câu bị ngắt qua ranh giới trang PDF đã được nối liền mạch.
  - 0 thẻ `<u>` hoặc `</u>` vỡ lửng lơ.
  - Cặp dấu code fence ```` ``` ```` chẵn và hợp lệ.

## 4. Hình Ảnh Minh Họa (`assets/images/`)
- [ ] **0 khối `<!-- Start of picture text -->`:** Mọi hình vẽ, sơ đồ, bảng biểu đồ họa từ PDF đã được trích xuất rõ nét sang PNG vào `assets/images/<book-slug>/<part_2d>-<chapter_2d>-<index_2d>.png`.
- [ ] **Đường dẫn ảnh hợp lệ:**
  - Trong file shard (`vi/<Book_vi>/<shard>.md`): `../../assets/images/<book-slug>/<file>.png`.
  - Trong file đơn không tách shard (`vi/<Book_vi>.md`): `../assets/images/<book-slug>/<file>.png`.

## 5. Xác Thực Tự Động (Automated CLI Gate)
- [ ] Chạy `python3 .agents/skills/book-translation/scripts/book_pipeline.py audit <target> --strict` trả về **0 lỗi (`0 errors`)**.
- [ ] Với sách tách shard: chạy `python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check <vi_book_folder>` trả về `"ok": true, "failures": []`.
