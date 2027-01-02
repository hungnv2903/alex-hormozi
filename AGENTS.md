# AGENTS.md — Quy Tắc Điều Phối Dự Án Dịch Thuật & Biên Tập Sách

Repository này chứa dự án dịch thuật, bản địa hóa (transcreation) và biên tập trọn bộ sách của **Alex Hormozi** từ tiếng Anh sang tiếng Việt trên branch `translate`.

## 1. Kiến Trúc & Nguyên Tắc Bắt Buộc

1. **Kích hoạt Skill chuyên trách:**
   - Khi người dùng yêu cầu dịch, biên tập, dọn OCR, tách chương, trích xuất ảnh PDF, kiểm định (`audit`), gộp sách (`compile`) hoặc làm tiếp phần dịch đang dở: **bắt buộc nạp và tuân thủ skill `book-translation`** (`.agents/skills/book-translation/SKILL.md`).
2. **Đọc ngữ cảnh tối giản đầu phiên (Context Hygiene):**
   - Đọc [`TRANSLATION_STATUS.md`](TRANSLATION_STATUS.md) để nắm tiến độ 6 cuốn sách và nhiệm vụ ưu tiên kế tiếp.
   - Đọc [`_bmad/custom/knowledge/translation-guide.md`](_bmad/custom/knowledge/translation-guide.md) khi thực hiện dịch thuật, hiệu đính hoặc kiểm duyệt câu chữ.
   - Với sách đã tách shard: **chỉ đọc đúng cặp shard EN + shard VI của chương đang làm**; tuyệt đối không đọc thư mục `.source/` hoặc toàn bộ sách.
3. **Quy ước đặt tên sạch (Version-free Naming):**
   - Không gắn hậu tố phiên bản (`_v1`, `_v2`, `_v2.0.1`) vào tên file hoặc thư mục trong `en/` và `vi/`. Lịch sử phiên bản được quản lý hoàn toàn bằng Git commit/tag.
   - Cấu trúc chuẩn:
     - `pdf/<Book>.pdf` — Sách PDF tiếng Anh gốc.
     - `en/<Book>_en/` (hoặc `en/<Book>_en.md` với sách ngắn `< 50 KB`) — Bản Markdown tiếng Anh.
     - `vi/<Book>_vi/` — Thư mục các shard chương tiếng Việt đang làm việc (khớp tên file 1-đối-1 với `en/<Book>_en/`).
     - `vi/<Book>_vi.md` — Bản dịch file đơn (dành cho sách ngắn `< 50 KB`, hoặc bản xuất gộp hoàn chỉnh từ `vi/<Book>_vi/` sau khi đạt 100% `done`).
     - `assets/images/<book-slug>/<part_2d>-<chapter_2d>-<index_2d>.png` — Hình minh họa trích xuất từ PDF.
     - `notes/<BOOK-SLUG>.md` — Ghi chú đúc kết kiến thức cốt lõi của từng cuốn.

## 2. Cổng Kiểm Định Trước Khi Đánh Dấu `done`

Trước khi nâng trạng thái bất kỳ chương/cuốn nào lên `done` trong `TRANSLATION_STATUS.md`, phải chạy kiểm định tự động đạt **0 lỗi**:

```bash
python3 src/book_tools.py audit <file_hoặc_thư_mục_vi> --strict
```
*(Nếu là thư mục sách tách shard, chạy kèm `python3 .agents/skills/bmad-shard-pro/scripts/shard_tool.py check <thư_mục_vi>`).*
