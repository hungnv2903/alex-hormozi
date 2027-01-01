# TRANSLATION_STATUS.md — Bảng Điều Phối Tiến Độ Dịch Thuật & Biên Tập

> **Branch làm việc:** `translate`
> **Quy chuẩn bắt buộc:** [`_bmad/custom/knowledge/translation-guide.md`](_bmad/custom/knowledge/translation-guide.md) | **Skill thực thi:** [`.agents/skills/book-translation/SKILL.md`](.agents/skills/book-translation/SKILL.md) | **Quy tắc repo:** [`AGENTS.md`](AGENTS.md)

## Quy Ước Trạng Thái

- `done` — Đã hoàn thành hiệu đính câu chữ, chuẩn hóa tiêu đề Markdown, định dạng số `#,###`, dọn rác OCR, chèn đủ ảnh minh họa và vượt qua `book_tools.py audit --strict` (`0 errors`).
- `reviewed` — Đã đạt `done` và vượt qua thêm lượt kiểm duyệt độc lập (`bmad-review`).
- `draft` — Đang biên tập dở (mới sửa sơ bộ tiêu đề/câu chữ hoặc mới xóa Copyright), cần rà soát hoàn thiện theo chuẩn.
- `raw` — Bản dịch máy thô ban đầu, chưa chuẩn hóa tiêu đề `######`, chưa dọn OCR/Copyright hoặc chưa trích xuất hình ảnh.

---

## Thứ Tự Ưu Tiên Toàn Dự Án

1. **$100M Offers** *(bao gồm cuốn chính & bản mở rộng `Lost Chapters`)*
2. **$100M Leads** *(bao gồm cuốn chính & tài liệu `Bonus`)*
3. **$100M Money Models**
4. **Gym Launch Secrets**

---

## Việc Kế Tiếp Ưu Tiên (Next Up)

1. **[Ưu tiên #2a — `$100M Leads`] Hoàn thiện 3 shard cuối (Phần V: `ch17`–`90`, `17/20 done`):**
   - Đã tách xong 20 shard khớp 1-đối-1 giữa [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) & [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md), hoàn thành trọn vẹn Phần I, II, III & **Phần IV** (`00-frontmatter-and-start-here.md` → `ch16-affiliates-and-partners.md`, `158` file ảnh PNG minh họa, `0 audit errors`).
   - Nhiệm vụ kế tiếp: Biên tập & trích xuất ảnh từ [`pdf/100M-LEADS-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Alex-Hormozi_en.pdf) cho 3 shard cuối cùng của Phần V: `ch17-advertising-in-real-life-open-to-goal.md`, `ch18-the-roadmap.md` và `90-a-decade-in-a-page-and-cta.md` (`51 audit errors`).
2. **[Ưu tiên #2b — `$100M Leads: Bonus`] Dọn OCR & biên tập dứt điểm file ngắn (350 dòng):**
   - Dọn Copyright, chuẩn hóa định dạng số `#,###`, xóa thẻ `<u>`, xử lý 2 số trang rời (`52 audit errors`, `2 warnings`) và biên tập hoàn chỉnh [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) đối chiếu với [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) & [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf).
3. **[Tùy chọn — `$100M Offers` & `Lost Chapters`] Chạy kiểm duyệt độc lập (`bmad-review`):**
   - Đã hoàn tất **100% (`done`, `0 audit errors`)** cả cuốn chính [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) (18/18 shard) lẫn phụ bản [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md).

---

## Tổng Quan 6 Cuốn Sách Theo Thứ Tự Ưu Tiên

| Ưu tiên | Tác phẩm | Bản gốc EN | Bản dịch VI đang làm việc | Định dạng | Tiến độ tổng thể | Ghi chú chính |
|---|---|---|---|---|---|---|
| **1a** | **$100M Offers** | [`en/100M-OFFERS-Alex-Hormozi_en/`](en/100M-OFFERS-Alex-Hormozi_en/100M-OFFERS-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Alex-Hormozi_vi/`](vi/100M-OFFERS-Alex-Hormozi_vi/100M-OFFERS-Alex-Hormozi_vi.md) & [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) | Sharded (18 phần) + File gộp | **18/18 `done` (100%)** | Đã hoàn thiện trọn bộ Phần I–V (`00` → `90`, `0 audit errors`), xuất file gộp đơn nguyên cuốn & hoàn tất [`notes/100M-OFFERS.md`](notes/100M-OFFERS.md) |
| **1b** | **$100M Offers: Lost Chapters** | [`en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md`](en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`done` (100%)** | Đã trích xuất ảnh bìa `00-cover.png`, khôi phục 4 khung `Pro Tip` / `READ THIS` bị OCR bỏ sót từ PDF, chuẩn hóa số `#,###`, dọn sạch thẻ `<u>` & đạt `0 audit errors` |
| **2a** | **$100M Leads** | [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md) | Sharded (20 phần) | **17/20 `done`**, **3 `raw`** | Đã tách 20 shard 1-đối-1 EN/VI; xong trọn vẹn **Phần I–IV** (`00`, `ch01`–`ch16`, 158 ảnh PNG, khôi phục đủ hộp `Pro Tip`/`Author Note`/`FREE GIFT`, `0 audit errors`); chỉ còn 3 shard Phần V (`ch17`–`90`) |
| **2b** | **$100M Leads: Bonus** | [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`raw`** | Bản dịch thô (350 dòng); `52 audit errors` (`23 <u>`, `29` số `#.###`), `2` cảnh báo số trang rời & `1` dòng Copyright + đoạn thông báo bản quyền |
| **3** | **$100M Money Models** | [`en/100M-MONEY-MODELS-Alex-Hormozi_en.md`](en/100M-MONEY-MODELS-Alex-Hormozi_en.md) | [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) | File đơn (chờ shard) | **`raw`** | Bản dịch thô (3,343 dòng); `260 audit errors` (`1 copyright`, `220 <u>`, `39` số `#.###`); khi bắt đầu làm sẽ chạy `clean-ocr` + `bmad-shard-pro` + trích xuất ảnh |
| **4** | **Gym Launch Secrets** | [`en/Gym-Launch-Secrets-Alex_Hormozi_en/`](en/Gym-Launch-Secrets-Alex_Hormozi_en/Gym-Launch-Secrets-Alex_Hormozi_en.md) | [`vi/Gym-Launch-Secrets-Alex_Hormozi_vi/`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md) | Sharded (32 phần) | **1/32 `done`**, **15 `draft`**, **16 `raw`** | Tạm xếp sau 3 cuốn `$100M`; theo chuẩn `audit --strict` (`0 errors`), chỉ `ch05` đạt `done`; 12 shard từng đánh dấu `done` trước khi siết audit (`00a`, `00b`, `ch01`–`ch04`, `ch06`–`ch11`) hạ về `draft` cùng `ch12`–`ch14`; tổng `518 audit errors`, `3 warnings` |

---

## Chi Tiết Từng Shard — Ưu Tiên #1: `$100M Offers`

> Mọi tên file shard khớp **1-đối-1** giữa `en/100M-OFFERS-Alex-Hormozi_en/<file>` và `vi/100M-OFFERS-Alex-Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú hoàn thiện |
|---|---|---|---|---|
| `00-frontmatter-and-start-here.md` | Mở đầu, Lời cảm ơn, Mục lục & Bắt đầu từ đây | `done` | 1 | Đã đồng bộ link ảnh `../../assets/`, dọn sạch thẻ `<u>` & toàn bộ tên Phần/Chương tại Mục lục |
| `ch01-how-we-got-here.md` | Phần I & Chương 1: Cách chúng ta đến được đây | `done` | 4 | Đã chuẩn hóa heading `## Phần I` / `### Chương 1`, số `1,500,000 USD` / `4,400,000 USD`, sửa lỗi dấu `_` lẻ & 4 link ảnh `../../assets/` |
| `ch02-grand-slam-offers.md` | Chương 2: Grand Slam Offers | `done` | 2 | Đã chuẩn hóa heading `### Chương 2` / `####`, sửa ký tự lỗi OCR (*"khoảnh khắc"*), nối dòng đứt & 2 link ảnh `../../assets/` |
| `ch03-pricing-commodity-problem.md` | Phần II & Chương 3: Định giá — Bài toán hàng hóa thông thường (`Commodity`) | `done` | 2 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `## Phần II` / `### Chương 3`, bảng biểu & link ảnh `../../assets/` |
| `ch04-pricing-starving-crowd.md` | Chương 4: Định giá — Tìm kiếm thị trường phù hợp (Đám đông đói khát) | `done` | 3 | Đã biên tập hoàn chỉnh, bổ sung câu dịch sót, sửa lỗi số thập phân/thẻ `<u>` & link ảnh `../../assets/` |
| `ch05-pricing-charge-what-its-worth.md` | Chương 5: Định giá — Hãy định giá xứng đáng với giá trị | `done` | 3 | Đã biên tập hoàn chỉnh, sửa hội thoại & đại từ, chuẩn hóa số thập phân & link ảnh `../../assets/` |
| `ch06-value-equation.md` | Phần III & Chương 6: Giá trị `Offer` — Phương trình Giá trị (`The Value Equation`) | `done` | 4 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `## Phần III` / `### Chương 6`, chèn đủ 4 ảnh (`03-00`, `03-06-00`..`02`) & link `../../assets/` |
| `ch07-free-goodwill.md` | Chương 7: Thiện ý miễn phí (`Free Goodwill`) | `done` | 0 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `### Chương 7` & dọn thẻ `<u>` |
| `ch08-thought-process.md` | Chương 8: Giá trị `Offer` — Quá trình tư duy (`The Thought Process`) | `done` | 2 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Giá Trị Offer`, số thập phân `4.4` & link ảnh `../../assets/` |
| `ch09-problems-and-solutions.md` | Chương 9: Giá trị `Offer` — Tạo ra `Grand Slam Offer` Phần I: Vấn đề & Giải pháp | `done` | 4 | Đã biên tập hoàn chỉnh, đặt đúng vị trí 2 ảnh Brooke Castillo (`03-09-02`, `03-09-03`), sửa lỗi gõ & link ảnh `../../assets/` |
| `ch10-trim-and-stack.md` | Chương 10: Giá trị `Offer` — Tạo ra `Grand Slam Offer` Phần II: Cắt tỉa & Xếp chồng | `done` | 2 | Đã biên tập hoàn chỉnh, đồng nhất thuật ngữ `Fulfillment` / `Delivery Cube` / `Trim & Stack`, sửa lỗi dịch câu chuyện nhà hàng & link ảnh `../../assets/` |
| `ch11-enhancing-the-offer.md` | Phần IV & Chương 11: Nâng tầm `Offer` — Tổng quan 5 đòn bẩy tâm lý | `done` | 6 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `## Phần IV` / `### Chương 11` (sửa dấu `**` lồng nhau), số `0.001%` & 6 link ảnh `../../assets/` |
| `ch12-scarcity.md` | Chương 12: Nâng tầm `Offer` — Sự khan hiếm (`Scarcity`) | `done` | 1 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Nâng Tầm Offer`, sửa sạch lỗi `"khang hiếm"` & lỗi dịch `"M&A"`, cập nhật link ảnh `../../assets/` |
| `ch13-urgency.md` | Chương 13: Nâng tầm `Offer` — Tính cấp bách (`Urgency`) | `done` | 1 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Nâng Tầm Offer`, sửa lỗi gõ & cập nhật link ảnh `../../assets/` |
| `ch14-bonuses.md` | Chương 14: Nâng tầm `Offer` — Quà tặng kèm (`Bonuses`) | `done` | 1 | Đã biên tập hoàn chỉnh, khôi phục 5 dòng hoa hồng liên kết bị dịch sót, đồng nhất `Core Offer` / `Splinter Stack` / `38.95 USD` & link ảnh `../../assets/` |
| `ch15-guarantees.md` | Chương 15: Nâng tầm `Offer` — Cam kết (`Guarantees`) | `done` | 2 | Đã biên tập hoàn chỉnh, xóa sạch 84 thẻ `<u>`, sửa lỗi gõ tiêu đề, đổi toàn bộ `"bảo hành/bảo hiểm"` → `"Cam kết"` theo Glossary & link ảnh `../../assets/` |
| `ch16-naming.md` | Chương 16: Nâng tầm `Offer` — Đặt tên (`Naming`) | `done` | 3 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Nâng Tầm Offer`, công thức `M-A-G-I-C`, sửa lỗi gõ/sai số (`12 tháng`) & 3 link ảnh `../../assets/` |
| `90-execution-your-first-100k.md` | Phần V: Thực thi — `100,000 USD` đầu tiên của bạn & Lời kết | `done` | 1 | Đã biên tập hoàn chỉnh, sửa lỗi gõ `"BIẾT ĐIỀU NÀY"`, chuẩn hóa heading `## Phần V`, dọn thẻ `<u>` & link ảnh `../../assets/` |

> **Phụ bản ưu tiên #1b:** [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) — **`done`** (`0 audit errors`, đã chèn ảnh bìa `../assets/images/100m-offers-lost-chapters/00-cover.png`, khôi phục đủ 4 khung `Pro Tip` & `READ THIS` từ PDF gốc, chuẩn hóa số `#,###` và dọn sạch thẻ `<u>`).

---

## Chi Tiết Từng Shard — Ưu Tiên #2: `$100M Leads`

> Mọi tên file shard khớp **1-đối-1** giữa `en/100M-LEADS-Alex-Hormozi_en/<file>` và `vi/100M-LEADS-Alex-Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú tiến độ & tồn đọng |
|---|---|---|---|---|
| `00-frontmatter-and-start-here.md` | Mở đầu, Lời cảm ơn, Mục lục & Phần I: Bắt đầu từ đây | `done` | 2 | Đã chèn bìa `00-cover.png` & sơ đồ `01-00.png`, khôi phục 2 hộp `Pro Tip` từ PDF, sửa ngôi trích dẫn gửi Leila, chuẩn hóa Mục lục & số `#,###` (`0 audit errors`) |
| `ch01-how-i-got-here.md` | Chương 1: Tôi đã đến đây bằng cách nào? | `done` | 3 | Đã chèn đủ 3 ảnh (`01-01-00`..`02`), sửa lỗi đảo ngôi hội thoại Alex–Leila & các lỗi dịch sai, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch02-the-problem-this-book-solves.md` | Chương 2: Vấn đề mà cuốn sách này giải quyết | `done` | 4 | Đã chèn đủ 4 ảnh (`01-02-00`..`03`), khôi phục 2 hộp `Author Note` & `GOLDEN TICKET` từ PDF, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch03-leads-alone-arent-enough.md` | Phần II & Chương 3: Chỉ có `Leads` thôi là chưa đủ | `done` | 2 | Đã chèn sơ đồ `02-00.png` & hình vẽ `02-03-00.png`, đồng nhất thuật ngữ `Engaged Leads`, sửa lỗi chính tả (`0 audit errors`) |
| `ch04-engage-your-leads-lead-magnets.md` | Chương 4: Thu hút `Leads` tương tác — `Offer` và `Lead Magnet` | `done` | 17 | Đã chèn đủ 17 ảnh (`02-04-00`..`16`), khôi phục 4 hộp `Author Note` / `Pro Tip` / `FREE GIFT`, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch05-warm-outreach.md` | Phần III & Chương 5: `#1` Tiếp cận ấm (`Warm Outreach`) | `done` | 18 | Đã chèn đủ 18 ảnh (`03-00`..`04`, `03-05-00`..`12`), khôi phục 11 hộp `Pro Tip` / `Author Note` / `FREE GIFT` & bảng `Warm Reach Outs Daily Checklist` từ PDF, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch06-post-free-content-part-1.md` | Chương 6: `#2` Đăng nội dung miễn phí — Phần I | `done` | 11 | Đã chèn đủ 11 ảnh (`03-06-00`..`10`), khôi phục 2 hộp `Author Note` & `Pro Tip` từ PDF, sửa lỗi dịch sai (`20 tuổi`, `sao chép`), chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch07-post-free-content-part-2.md` | Chương 7: `#2` Đăng nội dung miễn phí — Phần II | `done` | 11 | Đã chèn đủ 11 ảnh (`03-07-00`..`10`), khôi phục 6 hộp `Pro Tip` / `FREE GIFT` & bảng `Post Content Daily Checklist` từ PDF, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch08-free-goodwill.md` | Chương 8: Thiện ý miễn phí (`Free Goodwill`) | `done` | 4 | Đã chèn đủ 4 ảnh (`03-08-00`..`03` gồm hộp quà tặng sách, đánh giá 5 sao, mã QR Review & chữ ký tay), đồng nhất giọng văn với `$100M Offers` (`0 audit errors`) |
| `ch09-cold-outreach.md` | Chương 9: `#3` Tiếp cận lạnh (`Cold Outreach`) | `done` | 10 | Đã chèn 10 ảnh (`03-09-00`..`09`), khôi phục các hộp `Pro Tip` / `Author Note` / `FREE GIFT` \& bảng `Cold Reach Outs Daily Checklist` (`0 audit errors`) |
| `ch10-run-paid-ads-part-1.md` | Chương 10: `#4` Quảng cáo trả phí (`Paid Ads`) — Phần I: Tạo mẫu quảng cáo | `done` | 9 | Đã chèn 9 ảnh (`03-10-00`..`08`), dọn lỗi rò rỉ prompt/OCR, khôi phục 6 hộp `Pro Tip` / `Author Note` (`0 audit errors`) |
| `ch11-run-paid-ads-part-2.md` | Chương 11: `#4` Quảng cáo trả phí (`Paid Ads`) — Phần II: Bài toán tài chính | `done` | 8 | Đã trích 7 ảnh mới (`03-11-00`..`06`, lặp lại `03-11-00` ở p227 thành 8 lượt chèn), khôi phục hộp `FREE GIFT` & bảng `Paid Ads Daily Checklist`, dọn `"""` rác/lỗi gõ/dịch sai, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch12-core-four-more-better-new.md` | Chương 12: Nhân bội sức mạnh Bộ tứ cốt lõi — Nhiều hơn, Tốt hơn, Mới hơn | `done` | 10 | Đã trích 10 ảnh PNG (`03-12-00`..`09`), khôi phục 3 hộp `Pro Tip` & 1 hộp `FREE GIFT`, sửa lỗi dịch sai/số `#,###`, hoàn tất **Phần III** (`0 audit errors`) |
| `ch13-customer-referrals.md` | Phần IV & Chương 13: `#1` Khách hàng giới thiệu — Truyền miệng (`Word of Mouth`) | `done` | 27 | Đã trích 26 ảnh PNG (`04-00-00`..`09`, `04-13-00`..`15`, lặp lại QR `04-00-09` thành 27 lượt chèn), khôi phục 6 hộp `Pro Tip` & 2 hộp `FREE GIFT`, sửa lỗi ký tự lạ/đảo ngôi Alex–Leila/thuật ngữ (`Guarantee`, `Offer`), chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch14-employees.md` | Chương 14: `#2` Nhân sự (`Employees`) | `done` | 5 | Đã trích 4 ảnh PNG mới (`04-14-00`..`03`, lặp lại QR `04-00-09` thành 5 lượt chèn), khôi phục 1 hộp `Pro Tip`, 1 `Author Note` & 1 `FREE GIFT`, định dạng bảng Bộ tứ cốt lõi nội bộ, xóa dòng rò rỉ prompt/OCR, sửa `LTV`→`LTGP`, chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch15-agencies.md` | Chương 15: `#3` Đơn vị dịch vụ quảng cáo (`Agencies`) | `done` | 4 | Đã trích 3 ảnh PNG mới (`04-15-00`..`02`, lặp lại QR `04-00-09` thành 4 lượt chèn), khôi phục 1 `Author Note`, 1 `Pro Tip` & 1 `FREE GIFT`, sửa lỗi ngược nghĩa/dịch sai (`Core Offer`→`Offer`, `"tài trợ tài khoản"`), chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch16-affiliates-and-partners.md` | Chương 16: `#4` Đối tác liên kết (`Affiliates & Partners`) & Tổng kết Phần IV | `done` | 18 | Đã trích 17 ảnh PNG mới (`04-16-00`..`16`, lặp lại QR `04-00-09` thành 18 lượt chèn), khôi phục 1 `Author Note`, 5 `Pro Tip` & 1 `FREE GIFT`, sửa lỗi số `$270`→`$200`, `LTV`→`LTGP`, ghi chú lỗi in `12.5:1`/`13.5:1`, hoàn tất **Phần IV** (`0 audit errors`) |
| `ch17-advertising-in-real-life-open-to-goal.md` | Phần V & Chương 17: Quảng cáo trong thực tế — Làm đến khi đạt mục tiêu (`Open To Goal`) | `raw` | 0 | `20 audit errors` (`7 raw-h6`, `9 <u>`, `4 #.###`); Kỷ luật định mức hàng ngày (`Open To Goal`) & Checklist Quảng cáo một trang (trang 358–373) |
| `ch18-the-roadmap.md` | Chương 18: Lộ trình — Kết nối mọi mảnh ghép | `raw` | 0 | `15 audit errors` (`2 raw-h6`, `10 <u>`, `3 #.###`); 6 cấp độ xây dựng Cỗ máy `Leads` `$100M+` (trang 374–380) |
| `90-a-decade-in-a-page-and-cta.md` | Chương 19: Một thập kỷ thu gọn trong một trang giấy & Lời kêu gọi hành động | `raw` | 0 | `16 audit errors` (`4 raw-h6`, `12 <u>`); Đúc kết 10 năm bài học kinh doanh, ẩn dụ viên xúc xắc nhiều mặt & `CTA` cuối sách (trang 381–390) |

> **Phụ bản ưu tiên #2b:** [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) — **`raw`** (file đơn ngắn 350 dòng, `52 audit errors` [`23 <u>`, `29 #.###`], `2` cảnh báo số trang rời & `1` dòng Copyright + đoạn thông báo bản quyền; sẽ dọn OCR, trích xuất ảnh từ [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf) và biên tập trực tiếp không cần tách shard).

---

## Chi Tiết Từng Shard — Ưu Tiên #4: `Gym Launch Secrets`

> Mọi tên file shard khớp **1-đối-1** giữa `en/Gym-Launch-Secrets-Alex_Hormozi_en/<file>` và `vi/Gym-Launch-Secrets-Alex_Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú tồn đọng cần lưu ý |
|---|---|---|---|---|
| `00a-praise.md` | Lời khen dành cho *Gym Launch Secrets* | `draft` | 0 | Hạ từ `done` (từng sửa trước khi siết audit): `66 audit errors` (`66 #.###`) |
| `00b-contents-and-intro.md` | Trang tên sách, Mục lục & Mở đầu | `draft` | 0 | Hạ từ `done`: `2 audit errors` (`1 <u>`, `1 #.###`); còn 2 lỗi gõ chữ nhỏ ở Mục lục (*"Thuyết phục họóc hàng"*) và Mở đầu (*"nhữngh khớp"*) |
| `ch01-selling-your-soul.md` | Phần I & Chương 1: Vấn đề "Bán Linh Hồn" | `draft` | 1 | Hạ từ `done`: `4 audit errors` (`3 #.###`, `1 <u>`) |
| `ch02-client-financed-acquisition-model.md` | Chương 2: Mô Hình Kiếm Khách Thực Chiến | `draft` | 9 | Hạ từ `done`: `2 audit errors` (`2 #.###`), `1 warn` (`chapter-vs-program-trap`) |
| `ch03-get-paid-to-get-clients.md` | Chương 3: Được Trả Tiền Để Thu Hút Khách Hàng | `draft` | 0 | Hạ từ `done`: `16 audit errors` (`16 #.###`); *(có 2 ảnh `01-03-00.png`, `01-03-01.png` trong `assets/images/gym-launch/` có thể kiểm tra lại nếu muốn dùng thay khối text)* |
| `ch04-get-them-to-show.md` | Chương 4: Khiến Họ Xuất Hiện | `draft` | 0 | Hạ từ `done`: `1 audit error` (`1 #.###`) |
| `ch05-get-them-to-buy.md` | Chương 5: Chốt Sale (Get Them To Buy) | `done` | 3 | `0 audit errors` |
| `ch06-closer-formula.md` | Chương 6: Công thức C-L-O-S-E-R | `draft` | 2 | Hạ từ `done`: `6 audit errors` (`2 #.###`, `4 <u>`); *(có sẵn thêm `01-06-01.png` trong `assets/images/gym-launch/` nếu cần đối chiếu)* |
| `ch07-lose-money-business-formula.md` | Phần II & Chương 7: Công Thức Kinh Doanh Càng Làm Càng Lỗ | `draft` | 3 | Hạ từ `done`: `25 audit errors` (`22 #.###`, `3 <u>`) |
| `ch08-price-profit-levers.md` | Chương 8: Đòn bẩy Giá cả & Lợi nhuận | `draft` | 3 | Hạ từ `done`: `16 audit errors` (`14 #.###`, `2 <u>`) |
| `ch09-capacity-profit-levers.md` | Chương 9: Đòn Bẩy Công Suất & Lợi Nhuận | `draft` | 0 | Hạ từ `done`: `18 audit errors` (`5 #.###`, `5 <u>`, `8 raw-h6`) |
| `ch10-overhead-lever.md` | Chương 10: Đòn Bẩy Chi Phí Chung (Overhead) | `draft` | 0 | Hạ từ `done`: `15 audit errors` (`15 #.###`) |
| `ch11-new-gym-on-paper.md` | Chương 11: Mô Hình Phòng Gym Mới Trên Giấy | `draft` | 0 | Hạ từ `done`: `12 audit errors` (`10 #.###`, `2 raw-h6`) |
| `ch12-making-the-shift.md` | Chương 12: Tạo Sự Chuyển Dịch | `draft` | 0 | Commit `7259ed4`: `4 audit errors` (`4 #.###`); cần đọc rà soát lần cuối câu chữ & định dạng số |
| `ch13-attrition-leaky-bucket.md` | Phần III & Chương 13: Sự thất thoát hội viên (Attrition) | `draft` | 2 | Commit `01c8271`: đã chèn `03-13-00.png`, `03-13-01.png`; `8 audit errors` (`8 #.###`); cần rà soát kỹ văn phong & số liệu |
| `ch14-how-retention-multiplies-revenue.md` | Chương 14: Cách Tỷ Lệ Giữ Chân Làm Tăng Doanh Thu | `draft` | 2 | Commit `01c8271`: đã chèn `03-14-00.png`, `03-14-01.png`; `0 audit errors`; viết hoa tiêu đề `Chương 14` và chuốt lại câu chữ trước khi nâng `done` |
| `ch15-process-consistent-experience.md` | Chương 15: QUY TRÌNH — Trải Nghiệm Khách Hàng Nhất Quán | `raw` | 0 | `4 audit errors` (`4 raw-h6`); đã gỡ dấu ```` ``` ```` lỗi OCR |
| `ch16-process-five-horsemen-of-retention.md` | Chương 16: QUY TRÌNH — Ngũ Kỵ Sĩ Giữ Chân Khách Hàng | `raw` | 0 | `10 audit errors` (`9 raw-h6`, `1 #.###`); kiểm tra sơ đồ trong PDF nếu có |
| `ch17-people-dream-team.md` | Chương 17: CON NGƯỜI — Xây Dựng Đội Ngũ Trong Mơ | `raw` | 0 | `19 audit errors` (`5 raw-h6`, `14 #.###`) |
| `ch18-people-communication-cycles.md` | Chương 18: CON NGƯỜI — Chu Kỳ & Nhịp Điệu Giao Tiếp | `raw` | 0 | `8 audit errors` (`8 raw-h6`) |
| `ch19-people-five-musts.md` | Chương 19: CON NGƯỜI — 5 Yêu Cầu Cốt Lõi Cho Mọi Vị Trí | `raw` | 0 | `13 audit errors` (`13 raw-h6`) |
| `ch20-product-unmotivated-trainers.md` | Chương 20: SẢN PHẨM — Truyền Lửa Cho HLV | `raw` | 0 | `19 audit errors` (`9 raw-h6`, `10 #.###`) |
| `ch21-product-killer-workout.md` | Chương 21: SẢN PHẨM — Vận Hành Buổi Tập Đỉnh Cao | `raw` | 0 | `7 audit errors` (`7 raw-h6`) + đoạn Kết luận 3 vấn đề chính |
| `ch22-wedding-cake-gym-profit-model.md` | Phần IV & Chương 22: Mô Hình Lợi Nhuận Bánh Cưới | `raw` | 0 | `40 audit errors` (`21 raw-h6`, `1 <u>`, `17 #.###`, `1` khối `Start of picture text`), `1 warn` số trang rời |
| `ch23-tier1-large-group-training.md` | Chương 23: Tầng 1 — Đào Tạo Nhóm Lớn | `raw` | 0 | `18 audit errors` (`11 raw-h6`, `7 #.###`) |
| `ch24-tier2-semi-privates.md` | Chương 24: Tầng 2 — Tập Luyện Bán Riêng Tư (1 kèm 4) | `raw` | 0 | `41 audit errors` (`8 raw-h6`, `33 #.###`) |
| `ch25-tier3-supplement-sales.md` | Chương 25: Tầng 3 — Bán Thực Phẩm Bổ Sung | `raw` | 0 | `21 audit errors` (`11 raw-h6`, `9 #.###`, `1` khối `Start of picture text`) |
| `ch26-sprinkles-internal-plays.md` | Chương 26: Lớp Phủ Trang Trí (Sprinkles) — Chiến Thuật Nội Bộ | `raw` | 0 | `19 audit errors` (`10 raw-h6`, `9 #.###`), kiểm tra bảng biểu/ví dụ |
| `90-conclusion.md` | Lời Kết (Conclusion) | `raw` | 0 | `3 audit errors` (`2 raw-h6`, `1 #.###`) |
| `91a-bonus-obstacle-overcomes-time-and-spouse.md` | BONUS (Phần 1): Xử lý từ chối — Ví, Do dự, Thời gian & Vợ/Chồng | `raw` | 0 | `14 audit errors` (`13 raw-h6`, `1 #.###`), `1 warn` (`chapter-vs-program-trap`); rà soát văn phong kịch bản thoại chốt sale |
| `91b-bonus-obstacle-overcomes-money-and-program.md` | BONUS (Phần 2): Xử lý từ chối — Tiền bạc, Tập luyện, Lịch & Sức khỏe | `raw` | 0 | `42 audit errors` (`39 raw-h6`, `3 #.###`), chú ý bẫy dịch `"program"` vs `"chapter"` |
| `92-appendix-and-backmatter.md` | Phụ lục sơ đồ, Lời cảm ơn & Về tác giả | `raw` | 0 | `45 audit errors` (`23 raw-h6`, `10` khối `Start of picture text`, `11 #.###`, `1 <u>`) |
