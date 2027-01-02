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

1. **[Ưu tiên #4 — `Gym Launch Secrets`] Siết audit `draft` & hoàn thiện 16 shard `raw` còn lại:**
   - Rà soát hoàn thiện 15 shard `draft` (`00a`, `00b`, `ch01`–`ch04`, `ch06`–`ch14`) và biên tập `ch15`–`92` (`518 audit errors`, `3 warnings`).
2. **[Tùy chọn — `$100M Offers`, `Lost Chapters`, `$100M Leads`, `Bonus` & `$100M Money Models`] Chạy kiểm duyệt độc lập (`bmad-review`) hoặc đúc kết ghi chú (`notes/100M-LEADS.md`, `notes/100M-MONEY-MODELS.md`):**
   - Đã hoàn tất **100% (`done`, `0 audit errors`)** cả 5 ấn phẩm `$100M`: `$100M Offers`, `Lost Chapters`, `$100M Leads`, `Bonus`, và **`$100M Money Models`** (20/20 shard + file gộp `298,881` ký tự, `85` ảnh PNG duy nhất / `88` lượt chèn).

---

## Tổng Quan 6 Cuốn Sách Theo Thứ Tự Ưu Tiên

| Ưu tiên | Tác phẩm | Bản gốc EN | Bản dịch VI đang làm việc | Định dạng | Tiến độ tổng thể | Ghi chú chính |
|---|---|---|---|---|---|---|
| **1a** | **$100M Offers** | [`en/100M-OFFERS-Alex-Hormozi_en/`](en/100M-OFFERS-Alex-Hormozi_en/100M-OFFERS-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Alex-Hormozi_vi/`](vi/100M-OFFERS-Alex-Hormozi_vi/100M-OFFERS-Alex-Hormozi_vi.md) & [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) | Sharded (18 phần) + File gộp | **18/18 `done` (100%)** | Đã hoàn thiện trọn bộ Phần I–V (`00` → `90`, `0 audit errors`), xuất file gộp đơn nguyên cuốn & hoàn tất [`notes/100M-OFFERS.md`](notes/100M-OFFERS.md) |
| **1b** | **$100M Offers: Lost Chapters** | [`en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md`](en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`done` (100%)** | Đã trích xuất ảnh bìa `00-cover.png`, khôi phục 4 khung `Pro Tip` / `READ THIS` bị OCR bỏ sót từ PDF, chuẩn hóa số `#,###`, dọn sạch thẻ `<u>` & đạt `0 audit errors` |
| **2a** | **$100M Leads** | [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md) & [`vi/100M-LEADS-Alex-Hormozi_vi.md`](vi/100M-LEADS-Alex-Hormozi_vi.md) | Sharded (20 phần) + File gộp | **20/20 `done` (100%)** | Đã hoàn thiện trọn bộ **Phần I–V** (`00` → `90`, `172` ảnh PNG, khôi phục đủ hộp `Pro Tip`/`Author Note`/`FREE GIFT`, `0 audit errors` cả shard & file gộp `549,818` ký tự) |
| **2b** | **$100M Leads: Bonus** | [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`done` (100%)** | Phát hiện & thay thế cả 2 file EN/VI cũ bị lưu nhầm bản `$100M Offers` bằng đúng 24 trang [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf) (*The Bonus Chapters: Section A*), trích `2` ảnh PNG (`00-00-01.png`, `01-00-01.png`), khôi phục `4` khung ảnh `Pro Tip`/`Author Note`, `0 audit errors` |
| **3** | **$100M Money Models** | [`en/100M-MONEY-MODELS-Alex-Hormozi_en/`](en/100M-MONEY-MODELS-Alex-Hormozi_en/100M-MONEY-MODELS-Alex-Hormozi_en.md) | [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi/`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) & [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) | Sharded (20 phần) + File gộp | **20/20 `done` (100%)** | Đã hoàn thiện trọn bộ **Mở đầu & Phần I–VI (`00` → `90`)** (`85` ảnh PNG duy nhất / `88` lượt chèn, `0 audit errors` cả 20 shard & file gộp `298,881` ký tự) |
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
| `ch17-advertising-in-real-life-open-to-goal.md` | Phần V & Chương 17: Quảng cáo trong thực tế — Làm đến khi đạt mục tiêu (`Open To Goal`) | `done` | 8 | Đã trích 7 ảnh PNG mới (`05-00-00`, `05-17-00`..`05`, lặp lại QR `04-00-09` thành 8 lượt chèn), thêm bảng `Advertising Daily Checklist`, khôi phục hộp `FREE GIFT` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch18-the-roadmap.md` | Chương 18: Lộ trình — Kết nối mọi mảnh ghép | `done` | 5 | Đã trích 4 ảnh PNG mới (`05-18-00`..`03`, lặp lại QR `04-00-09` thành 5 lượt chèn), khôi phục `Pro Tip` & `FREE GIFT`, sửa lỗi Level 1 (`Warm Outreach`) & bẫy `"chương trình"`→`"chương"`, chuẩn hóa số `#,###` (`0 audit errors`) |
| `90-a-decade-in-a-page-and-cta.md` | Chương 19: Một thập kỷ thu gọn trong một trang giấy & Lời kêu gọi hành động | `done` | 3 | Đã trích 3 ảnh PNG mới (`05-19-00`..`02`: viên xúc xắc, lộ trình Bonus & chữ ký tay), sửa lỗi gõ (`"đangật lộn"`…), chuẩn hóa số `#,###`, hoàn tất **100% `$100M Leads`** (`0 audit errors`) |

> **Phụ bản ưu tiên #2b:** [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) — **`done`** (`0 audit errors`, đã thay thế cả 2 file EN/VI cũ bị lưu nhầm bản `$100M Offers` bằng đúng nội dung 24 trang [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf), chèn `2` ảnh PNG [`00-00-01.png`](assets/images/100m-leads-bonus/00-00-01.png) & [`01-00-01.png`](assets/images/100m-leads-bonus/01-00-01.png), và khôi phục đầy đủ `4` khung ảnh `Pro Tip` / `Author Note`).

---

## Chi Tiết Từng Shard — Ưu Tiên #3: `$100M Money Models`

> Mọi tên file shard khớp **1-đối-1** giữa `en/100M-MONEY-MODELS-Alex-Hormozi_en/<file>` và `vi/100M-MONEY-MODELS-Alex-Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú tồn đọng cần lưu ý |
|---|---|---|---|---|
| `00-frontmatter-and-start-here.md` | Mọi Người Nói Gì, Mục Lục & Bắt Đầu Từ Đây | `done` | 5 | Đã trích `5` ảnh PNG (`00-cover`, `00-00-01`..`04`), sửa đảo ngôi lời đề tặng Leila, chuẩn hóa Mục lục & xóa sạch `<u>`, gỡ code fence hỏng, sửa lỗi OCR (`Doμπh`, `các sáu`), chuẩn hóa số `#,###` (`0 audit errors`) |
| `01-what-is-a-money-model.md` | Phần I: Mô Hình Kiếm Tiền (`Money Model`) Là Gì? | `done` | 4 | Đã trích `4` ảnh PNG (`01-00-01`..`04` gồm sơ đồ lộ trình, hình vẽ tay chuỗi Offer, 4 loại Offer & QR), sửa tiêu đề `"MÔ HỎNG"`→`"Mô Hình"`, sửa lỗi OCR (`Vết rồi`, `vui vẻóc ví`, `chỉăm chăm`, `#### quầy.`) & dịch sai (`Core Offer`→`Offer`), dọn `<u>` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `02-attraction-offers-intro-and-win-your-money-back.md` | Phần II: Mở đầu `Attraction Offers` & Hoàn Tiền Nếu Đạt Mục Tiêu | `done` | 6 | Đã trích `6` ảnh PNG (`02-01-01`..`04` gồm lộ trình Phần II, thang Free–Discount, biểu tượng nam châm, doodle `Win Your Money Back` & 2 mã QR `02-00-qr-32`, `02-00-qr-41`), sửa dịch sai (`Core Offer`→`Offer`, `follow-up offer`), dọn `<u>` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `03-giveaways.md` | `Giveaways` (Chương Trình Tặng Quà) | `done` | 3 | Đã trích `3` ảnh PNG (`02-02-01` doodle 3 bước, `02-02-02` ví dụ Skool.com, `02-02-qr-50`), sửa 2 bẫy `"chương trình"`→`"chương"`, lỗi ký tự lạ (`bình화`), lỗi gõ (`Thìn thầm`), dọn `<u>`/bold lồng & chuẩn hóa số `#,###` (`0 audit errors`) |
| `04-decoy-offer.md` | `Decoy Offer` (Ưu Đãi Mồi Nhử) | `done` | 3 | Đã trích `3` ảnh PNG (`02-03-01` bản FREE!, `02-03-02` bản 91% OFF!, `02-03-qr-57`), sửa lỗi dịch thuật/Glossary (`bảo hành`→`cam kết`, `buộc phải giới thiệu về mặt pháp lý`), dọn `13` thẻ `<u>` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `05-buy-x-get-y-free.md` | `Buy X Get Y Free` (Mua X Tặng Y Miễn Phí) | `done` | 9 | Đã trích `8` ảnh PNG duy nhất (`02-04-01`..`07`, `02-04-qr-65`, lặp lại `02-04-04` thành `9` lượt chèn gồm ảnh mặt tiền *Boot Factory* & các doodle áo/tất), sửa dịch sai (`Core Offer`→`Offer`), dọn `5` thẻ `<u>` & bold lỗi, chuẩn hóa số `#,###` (`$1,800`, `$6.67`) (`0 audit errors`) |
| `06-pay-less-now-or-pay-more-later.md` | `Pay Less Now or Pay More Later` (Trả Ít Hơn Bây Giờ) | `done` | 2 | Đã trích `2` ảnh PNG (`02-05-01` doodle Pay Later vs Pay Now, `02-05-qr-70`), sửa lỗi gõ (`Trả Ít Hôn`, `đồng dụ`, `bìnhh thường`), sửa dịch sai (`Core Offer`→`Offer`, `bảo hành`→`cam kết`), dọn `9` thẻ `<u>` (`0 audit errors`) |
| `07-free-goodwill-offer-and-conclusion.md` | `Free Goodwill Offer` & Kết Luận `Attraction Offers` | `done` | 4 | Đã trích `4` ảnh PNG (`02-06-01`..`04` gồm minh họa tặng sách, đánh giá 5 sao, chữ ký tay & nam châm kết Phần II), dọn `4` thẻ `<u>`, sửa lỗi OCR (`_<$100M`) & chuẩn hóa số `#,###` (`$50,000`, `$1,000`, `$2,000`, `$10,000,000`, `€1,500`), hoàn tất **Phần II** (`0 audit errors`) |
| `08-upsell-offers-intro-and-classic-upsell.md` | Phần III: Mở đầu `Upsell Offers` & `The Classic Upsell` | `done` | 7 | Đã trích `7` ảnh PNG (`03-01-01`..`05`, `03-01-qr-78`, `03-01-qr-85` gồm lộ trình Phần III, icon Upsells, Burger Method, doodle Classic Upsell & *The Magnetic Middle*), sửa lỗi dịch/số (`ba mươi mốt`→`ba mươi hai`, `tỷ phú`→`CEO công ty đại chúng`, `Core Offer`→`Offer`/`Attraction Offer`), dọn `5` thẻ `<u>` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `09-menu-upsell.md` | `Menu Upsell` (Upsell Dạng Thực Đơn) | `done` | 3 | Đã trích `3` ảnh PNG (`03-02-01` doodle 4 bước, `03-02-02` *The Economist Play*, `03-02-qr-94`), khôi phục 1 đoạn dịch sót ở câu chuyện tháng 11/2016, sửa sai số (`10 phút`→`15 phút`) & lỗi gõ (`đếnámấy`), dọn `25` thẻ `<u>` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `10-anchor-upsell.md` | `Anchor Upsell` (Upsell Mỏ Neo) | `done` | 2 | Đã trích `2` ảnh PNG (`03-03-01` doodle *Gasp*→*Relief*, `03-03-qr-100`), sửa 5 lỗi dính chữ (`bộâu phục`), đổi toàn bộ `"mồi nhử"`→`"neo giá/mỏ neo"` (tránh nhầm `Decoy`), dọn `3` thẻ `<u>` (`0 audit errors`) |
| `11-rollover-upsell-and-conclusion.md` | `Rollover Upsell` & Kết Luận `Upsell Offers` | `done` | 4 | Đã trích `4` ảnh PNG (`03-04-01` doodle Rollover, `03-04-02` *Gift Card Play*, `03-04-qr-107`, `03-04-03` kết Phần III), khôi phục `$500`/`$200` (thay `500k`/`200k` tự chế), sửa `khan hiếm`→`tính cấp bách` & `Core Offer`→`Offer`, dọn `8` thẻ `<u>` & chuẩn hóa số `#,###` (`$4,000`, `$1,900,000`, `$1,000`), hoàn tất **Phần III** (`0 audit errors`) |
| `12-downsell-offers-intro-and-payment-plan.md` | Phần IV: Mở đầu `Downsell Offers` & `Payment Plan Downsells` | `done` | 5 | Đã trích `5` ảnh PNG (`04-01-01`..`03`, `04-01-qr-112`, `04-01-qr-120` gồm lộ trình Phần IV, icon Downsells & *The Seesaw Close*), sửa tiêu đề dịch sai (`"Cách Downsell 'Vào Xe'"`→`"Cách Không Nên Downsell"`), sửa lỗi gõ (`"Tài Chính Bên Thẻ Tín Dụng"`→`"Tài Trợ Bên Thứ Ba"`) & `Core Offer`→`Offer`, dọn `11` thẻ `<u>` & chuẩn hóa số `#,###` (`$5,000`, `14,000`) (`0 audit errors`) |
| `13-trial-with-penalty.md` | `Trial With Penalty` (Dùng Thử Kèm Điều Kiện) | `done` | 7 | Đã trích `7` ảnh PNG (`04-02-01`..`06`, `04-02-qr-130` gồm doodle `Trial With Penalty` & 5 bước quy trình chào bán), sửa dịch ngược nghĩa (`"Hoàn tiền nếu không đạt kết quả"`→`"Hoàn tiền nếu đạt mục tiêu"`), bẫy `"chương trình"`→`"chương"` & `Core Offer`→`Main Offer`, dọn `5` thẻ `<u>` (`0 audit errors`) |
| `14-feature-downsells-and-conclusion.md` | `Feature Downsells` & Kết Luận `Downsell Offers` | `done` | 3 | Đã trích `3` ảnh PNG (`04-03-01` doodle `Feature Downsells`, `04-03-qr-139`, `04-03-02` kết Phần IV), đổi toàn bộ `"chính sách bảo hành"`→`"cam kết / cam kết hoàn tiền"`, sửa dịch sai phân hạng ghế máy bay (`First Class → Business Class → Economy`), thoại `The Minimum` & câu kết Phần IV, dọn `30` thẻ `<u>`, hoàn tất **Phần IV** (`0 audit errors`) |
| `15-continuity-offers-intro-and-bonus.md` | Phần V: Mở đầu `Continuity Offers` & `Continuity Bonus Offers` | `done` | 5 | Đã trích `5` ảnh PNG (`05-01-01`..`03`, `05-01-qr-143`, `05-01-qr-152` gồm lộ trình Phần V, doodle `Continuity Bonus` & biểu đồ `One-Time Price vs. Continuity`), khôi phục cụm `_even more_` bị lệch dòng OCR, sửa 2 bẫy `"chương trình"`→`"chương"`, đồng nhất thuật ngữ `Continuity` & chuẩn hóa số `#,###` (`$1,000`, `$15,880`), dọn `8` thẻ `<u>` (`0 audit errors`) |
| `16-continuity-discount-offers.md` | `Continuity Discount Offers` (Giảm Giá Định Kỳ) | `done` | 6 | Đã trích `6` ảnh PNG (`05-02-01`..`05`, `05-02-qr-160` gồm sơ đồ chung, 4 cách áp dụng giảm giá & QR đào tạo), sửa `"Giao Hẹn Tiếp Tục"`→`"Ưu Đãi Định Kỳ"`, `"Feature Downsell"`, lỗi gõ (`chiếcếc`, `Vậy`), đồng nhất `$` & dọn sạch `7` thẻ `<u>` (`0 audit errors`) |
| `17-waived-fee-offer-and-conclusion.md` | `Waived Fee Offer` & Kết Luận `Continuity Offers` | `done` | 3 | Đã trích `2` ảnh PNG mới (`05-03-01` doodle `Waived Fee Offer`, `05-03-02` biểu tượng kết Phần V; tái sử dụng QR `05-02-qr-160.png` thành `3` lượt chèn), sửa 2 lỗi dịch nghĩa (`"đẩy mức phí lên"`→`"hạ mức phí xuống"`, `"làm cho chúng bền vững"`→`"đặt chúng ở bước cuối cùng"`), sửa `"Ghê nhỉ"` / `"mô hình tiền tỷ"` & dọn sạch `6` thẻ `<u>`, hoàn tất **Phần V** (`0 audit errors`) |
| `18-make-your-money-model.md` | Phần VI: Thiết Kế Mô Hình Tiền Tệ (`Money Model`) | `done` | 3 | Đã trích `2` ảnh PNG mới (`06-01-01` lộ trình Phần VI, `06-01-02` sơ đồ lắp ghép 4 loại `Offer`; tái sử dụng QR `05-02-qr-160.png` thành `3` lượt chèn), chuẩn hóa `## Phần VI`, số `#,###` (`$16,000`..`$4,400,000`), sửa thuật ngữ (`Continuity Bonus`/`Discount`, `Decoy Offer`, `Feature Downsell`) & lỗi dịch (`"Core Offer"`→`Offer`), dọn sạch `15` thẻ `<u>` (`0 audit errors`) |
| `90-ten-years-in-ten-minutes-and-free-goodies.md` | Mười Năm Trong Mười Phút, Suy Nghĩ Cuối Cùng & Quà Tặng | `done` | 4 | Đã trích `4` ảnh PNG mới (`06-02-01` bản đồ tóm tắt, `06-02-02` ảnh so sánh 2013 vs 2020, `06-02-03` chữ ký tay, `06-02-04` lộ trình hoàn tất), sửa `Core Offer`→`Offer`, `"bảo hành"`→`"cam kết"`, lỗi gõ (`ẩn nấy`, `bộ máy vận xem`), chuẩn hóa số `#,###` (`1,000%`, `$500`, `$400`, `$1M`), dọn sạch `26` thẻ `<u>`, hoàn tất **100% `$100M Money Models`** (`0 audit errors`) |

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
