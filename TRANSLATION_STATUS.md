# TRANSLATION_STATUS.md — Bảng Điều Phối Tiến Độ Dịch Thuật & Biên Tập

> **Branch làm việc:** `translate`
> **Quy chuẩn bắt buộc:** [`_bmad/custom/knowledge/translation-guide.md`](_bmad/custom/knowledge/translation-guide.md) | **Quy trình phiên chat:** [`AGENTS.md`](AGENTS.md)

## Quy Ước Trạng Thái

- `done` — Đã hoàn thành hiệu đính câu chữ, chuẩn hóa tiêu đề Markdown, định dạng số `#,###`, dọn rác OCR và chèn đủ ảnh minh họa.
- `reviewed` — Đã biên tập hoàn chỉnh và vượt qua lượt kiểm duyệt độc lập (`bmad-review`).
- `draft` — Đang biên tập dở (mới sửa sơ bộ tiêu đề/câu chữ hoặc mới xóa Copyright), cần rà soát hoàn thiện theo chuẩn.
- `raw` — Bản dịch máy thô v1 (`c3ef972`), chưa chuẩn hóa tiêu đề `######`, chưa dọn OCR/Copyright hoặc chưa trích xuất hình ảnh.

---

## Việc Kế Tiếp Ưu Tiên (Next Up)

1. **`Gym Launch Secrets` (Đang làm dở tại Phần II → Phần III):**
   - Hoàn thiện hiệu đính 3 chương đang ở mức `draft`:
     - [`ch12-making-the-shift.md`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/ch12-making-the-shift.md)
     - [`ch13-attrition-leaky-bucket.md`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/ch13-attrition-leaky-bucket.md)
     - [`ch14-how-retention-multiplies-revenue.md`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/ch14-how-retention-multiplies-revenue.md)
   - Biên tập tiếp từ **`ch15-process-consistent-experience.md`** đến hết **`ch21-product-killer-workout.md`** (khép lại Phần III).
2. **`$100M Offers - Lost Chapters` (File ngắn ~99 dòng, dễ dứt điểm nhanh):**
   - Hoàn thiện [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi_v2.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi_v2.md) (sửa thẻ `<u>` đứt câu, đồng nhất số `#,###`, sửa lỗi dịch `"chapter"` → `"chương"`).

---

## Tổng Quan 6 Cuốn Sách Trong Dự Án

| # | Tác phẩm | Bản gốc EN | Bản dịch VI đang làm việc | Định dạng | Tiến độ tổng thể | Ghi chú chính |
|---|---|---|---|---|---|---|
| 1 | **Gym Launch Secrets** | [`en/Gym-Launch-Secrets-Alex_Hormozi_en/`](en/Gym-Launch-Secrets-Alex_Hormozi_en/Gym-Launch-Secrets-Alex_Hormozi_en.md) | [`vi/Gym-Launch-Secrets-Alex_Hormozi_vi/`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md) | Sharded (32 phần) | **13/32 `done`**, **3 `draft`**, **16 `raw`** | Xong Mở đầu & Ch.1–11; Ch.12–14 `draft`; Ch.15–Phụ lục `raw` (còn 12 hình chưa cắt) |
| 2 | **$100M Offers** | [`en/100M-OFFERS-Alex-Hormozi_en.md`](en/100M-OFFERS-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Alex-Hormozi_vi_v2.0.1.md`](vi/100M-OFFERS-Alex-Hormozi_vi_v2.0.1.md) | File đơn | **`v2.0` hoàn chỉnh ảnh/số**; `v2.0.1` đã chuốt kỹ **Phần I** | Đủ 40 ảnh & format số `#,###`; còn 21 dòng `Copyright`; Phần II–V chờ chuốt câu chữ `v2.0.1` & ghi chú [`notes/100M-OFFERS.md`](notes/100M-OFFERS.md) |
| 3 | **$100M Offers: Lost Chapters** | [`en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md`](en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi_v2.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi_v2.md) | File đơn (nhỏ) | **`draft`** | Đã xóa Copyright/số trang; còn lỗi thẻ `<u>` vỡ, số `$5.000` vs `$1,000`, dịch nhầm `"chương trình"` |
| 4 | **$100M Leads** | [`en/100M-LEADS-Alex-Hormozi_en.md`](en/100M-LEADS-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Alex-Hormozi_vi.md`](vi/100M-LEADS-Alex-Hormozi_vi.md) | File đơn (chờ shard) | **`raw`** | Bản dịch AI v1 (4,498 dòng); khi bắt đầu làm sẽ chạy `clean-ocr` + `bmad-shard-pro` |
| 5 | **$100M Leads: Bonus** | [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`raw`** | Bản dịch AI v1 (350 dòng); còn 4 dòng Copyright & 2 số trang rời |
| 6 | **$100M Money Models** | [`en/100M-MONEY-MODELS-Alex-Hormozi_en.md`](en/100M-MONEY-MODELS-Alex-Hormozi_en.md) | [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) | File đơn (chờ shard) | **`raw`** | Bản dịch AI v1 (3,343 dòng); khi bắt đầu làm sẽ chạy `clean-ocr` + `bmad-shard-pro` |

---

## Chi Tiết Từng Shard — `Gym Launch Secrets`

> Mọi tên file shard khớp **1-đối-1** giữa `en/Gym-Launch-Secrets-Alex_Hormozi_en/<file>` và `vi/Gym-Launch-Secrets-Alex_Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú tồn đọng cần lưu ý |
|---|---|---|---|---|
| `00a-praise.md` | Lời khen dành cho *Gym Launch Secrets* | `done` | 0 | |
| `00b-contents-and-intro.md` | Trang tên sách, Mục lục & Mở đầu | `done` | 0 | Còn 2 lỗi gõ chữ nhỏ ở Mục lục (*"Thuyết phục họóc hàng"*) và Mở đầu (*"nhữngh khớp"*) |
| `ch01-selling-your-soul.md` | Phần I & Chương 1: Vấn đề "Bán Linh Hồn" | `done` | 1 | |
| `ch02-client-financed-acquisition-model.md` | Chương 2: Mô Hình Kiếm Khách Thực Chiến | `done` | 9 | |
| `ch03-get-paid-to-get-clients.md` | Chương 3: Được Trả Tiền Để Thu Hút Khách Hàng | `done` | 0 | *(Có 2 ảnh `01-03-00.png`, `01-03-01.png` trong `assets/images/gym-launch/` có thể kiểm tra lại nếu muốn dùng thay khối text)* |
| `ch04-get-them-to-show.md` | Chương 4: Khiến Họ Xuất Hiện | `done` | 0 | |
| `ch05-get-them-to-buy.md` | Chương 5: Chốt Sale (Get Them To Buy) | `done` | 3 | |
| `ch06-closer-formula.md` | Chương 6: Công thức C-L-O-S-E-R | `done` | 2 | *(Có sẵn thêm `01-06-01.png` trong `assets/images/gym-launch/` nếu cần đối chiếu)* |
| `ch07-lose-money-business-formula.md` | Phần II & Chương 7: Công Thức Kinh Doanh Càng Làm Càng Lỗ | `done` | 3 | |
| `ch08-price-profit-levers.md` | Chương 8: Đòn bẩy Giá cả & Lợi nhuận | `done` | 3 | |
| `ch09-capacity-profit-levers.md` | Chương 9: Đòn Bẩy Công Suất & Lợi Nhuận | `done` | 0 | |
| `ch10-overhead-lever.md` | Chương 10: Đòn Bẩy Chi Phí Chung (Overhead) | `done` | 0 | |
| `ch11-new-gym-on-paper.md` | Chương 11: Mô Hình Phòng Gym Mới Trên Giấy | `done` | 0 | |
| `ch12-making-the-shift.md` | Chương 12: Tạo Sự Chuyển Dịch | `draft` | 0 | Commit `7259ed4`: cần đọc rà soát lần cuối câu chữ & định dạng số |
| `ch13-attrition-leaky-bucket.md` | Phần III & Chương 13: Sự thất thoát hội viên (Attrition) | `draft` | 2 | Commit `01c8271`: đã chèn `03-13-00.png`, `03-13-01.png`; cần rà soát kỹ văn phong & số liệu |
| `ch14-how-retention-multiplies-revenue.md` | Chương 14: Cách Tỷ Lệ Giữ Chân Làm Tăng Doanh Thu | `draft` | 2 | Commit `01c8271`: đã chèn `03-14-00.png`, `03-14-01.png`; viết hoa tiêu đề `Chương 14` và chuốt lại câu chữ |
| `ch15-process-consistent-experience.md` | Chương 15: QUY TRÌNH — Trải Nghiệm Khách Hàng Nhất Quán | `raw` | 0 | Đã gỡ dấu ```` ``` ```` lỗi OCR; cần chuẩn hóa 4 heading `######` và biên tập nội dung |
| `ch16-process-five-horsemen-of-retention.md` | Chương 16: QUY TRÌNH — Ngũ Kỵ Sĩ Giữ Chân Khách Hàng | `raw` | 0 | Còn 9 heading `######`, kiểm tra sơ đồ trong PDF nếu có |
| `ch17-people-dream-team.md` | Chương 17: CON NGƯỜI — Xây Dựng Đội Ngũ Trong Mơ | `raw` | 0 | Còn 5 heading `######` |
| `ch18-people-communication-cycles.md` | Chương 18: CON NGƯỜI — Chu Kỳ & Nhịp Điệu Giao Tiếp | `raw` | 0 | Còn 8 heading `######` |
| `ch19-people-five-musts.md` | Chương 19: CON NGƯỜI — 5 Yêu Cầu Cốt Lõi Cho Mọi Vị Trí | `raw` | 0 | Còn 13 heading `######` |
| `ch20-product-unmotivated-trainers.md` | Chương 20: SẢN PHẨM — Truyền Lửa Cho HLV | `raw` | 0 | Còn 9 heading `######` |
| `ch21-product-killer-workout.md` | Chương 21: SẢN PHẨM — Vận Hành Buổi Tập Đỉnh Cao | `raw` | 0 | Còn 7 heading `######` + đoạn Kết luận 3 vấn đề chính |
| `ch22-wedding-cake-gym-profit-model.md` | Phần IV & Chương 22: Mô Hình Lợi Nhuận Bánh Cưới | `raw` | 0 | Còn 21 heading `######` + 1 khối `Start of picture text` cần cắt ảnh |
| `ch23-tier1-large-group-training.md` | Chương 23: Tầng 1 — Đào Tạo Nhóm Lớn | `raw` | 0 | Còn 11 heading `######` |
| `ch24-tier2-semi-privates.md` | Chương 24: Tầng 2 — Tập Luyện Bán Riêng Tư (1 kèm 4) | `raw` | 0 | Còn 8 heading `######` |
| `ch25-tier3-supplement-sales.md` | Chương 25: Tầng 3 — Bán Thực Phẩm Bổ Sung | `raw` | 0 | Còn 11 heading `######` + 1 khối `Start of picture text` cần cắt ảnh |
| `ch26-sprinkles-internal-plays.md` | Chương 26: Lớp Phủ Trang Trí (Sprinkles) — Chiến Thuật Nội Bộ | `raw` | 0 | Còn heading `######`, kiểm tra bảng biểu/ví dụ |
| `90-conclusion.md` | Lời Kết (Conclusion) | `raw` | 0 | Còn heading `######` |
| `91a-bonus-obstacle-overcomes-time-and-spouse.md` | BONUS (Phần 1): Xử lý từ chối — Ví, Do dự, Thời gian & Vợ/Chồng | `raw` | 0 | Còn heading `######`, rà soát văn phong kịch bản thoại chốt sale |
| `91b-bonus-obstacle-overcomes-money-and-program.md` | BONUS (Phần 2): Xử lý từ chối — Tiền bạc, Tập luyện, Lịch & Sức khỏe | `raw` | 0 | Còn heading `######`, chú ý bẫy dịch `"program"` vs `"chapter"` |
| `92-appendix-and-backmatter.md` | Phụ lục sơ đồ, Lời cảm ơn & Về tác giả | `raw` | 0 | Còn 10 khối `Start of picture text` (các sơ đồ tổng hợp cuối sách) |
