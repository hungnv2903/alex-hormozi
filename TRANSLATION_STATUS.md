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

1. **[Ưu tiên #2a — `$100M Leads`] Tiếp tục biên tập & trích xuất ảnh từ `ch11` trở đi (`11/20 done`):**
   - Đã tách xong 20 shard khớp 1-đối-1 giữa [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) & [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md), hoàn thành `00-frontmatter-and-start-here.md` → `ch08-free-goodwill.md` (`72` ảnh minh họa, `0 audit errors`).
   - Nhiệm vụ kế tiếp: Biên tập & trích xuất ảnh từ [`pdf/100M-LEADS-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Alex-Hormozi_en.pdf) cho `ch09-cold-outreach.md` (Chương 9) và các chương tiếp theo của Phần III (`ch09`–`ch12`).
2. **[Ưu tiên #2b — `$100M Leads: Bonus`] Dọn OCR & biên tập dứt điểm file ngắn (~350 dòng):**
   - Chạy `clean-ocr` và biên tập hoàn chỉnh [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) đối chiếu với [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) & [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf).
3. **[Tùy chọn — `$100M Offers` & `Lost Chapters`] Chạy kiểm duyệt độc lập (`bmad-review`):**
   - Đã hoàn tất **100% (`done`, `0 audit errors`)** cả cuốn chính [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) (18/18 shard) lẫn phụ bản [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md).

---

## Tổng Quan 6 Cuốn Sách Theo Thứ Tự Ưu Tiên

| Ưu tiên | Tác phẩm | Bản gốc EN | Bản dịch VI đang làm việc | Định dạng | Tiến độ tổng thể | Ghi chú chính |
|---|---|---|---|---|---|---|
| **1a** | **$100M Offers** | [`en/100M-OFFERS-Alex-Hormozi_en/`](en/100M-OFFERS-Alex-Hormozi_en/100M-OFFERS-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Alex-Hormozi_vi/`](vi/100M-OFFERS-Alex-Hormozi_vi/100M-OFFERS-Alex-Hormozi_vi.md) & [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) | Sharded (18 phần) + File gộp | **18/18 `done` (100%)** | Đã hoàn thiện trọn bộ Phần I–V (`00` → `90`, `0 audit errors`), xuất file gộp đơn nguyên cuốn & hoàn tất [`notes/100M-OFFERS.md`](notes/100M-OFFERS.md) |
| **1b** | **$100M Offers: Lost Chapters** | [`en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md`](en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`done` (100%)** | Đã trích xuất ảnh bìa `00-cover.png`, khôi phục 4 khung `Pro Tip` / `READ THIS` bị OCR bỏ sót từ PDF, chuẩn hóa số `#,###`, dọn sạch thẻ `<u>` & đạt `0 audit errors` |
| **2a** | **$100M Leads** | [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md) | Sharded (20 phần) | **11/20 `done`**, **9 `raw`** | Đã tách 20 shard 1-đối-1 EN/VI; xong Phần I, Phần II & Ch.5–10 (`00`, `ch01`–`ch10`, 91 ảnh, khôi phục đủ hộp `Pro Tip`/`Author Note`/`FREE GIFT`, `0 audit errors`); kế tiếp làm `ch11`–`90` |
| **2b** | **$100M Leads: Bonus** | [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`raw`** | Bản dịch thô (350 dòng); còn 4 dòng Copyright & 2 số trang rời |
| **3** | **$100M Money Models** | [`en/100M-MONEY-MODELS-Alex-Hormozi_en.md`](en/100M-MONEY-MODELS-Alex-Hormozi_en.md) | [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) | File đơn (chờ shard) | **`raw`** | Bản dịch thô (3,343 dòng); khi bắt đầu làm sẽ chạy `clean-ocr` + `bmad-shard-pro` + trích xuất ảnh |
| **4** | **Gym Launch Secrets** | [`en/Gym-Launch-Secrets-Alex_Hormozi_en/`](en/Gym-Launch-Secrets-Alex_Hormozi_en/Gym-Launch-Secrets-Alex_Hormozi_en.md) | [`vi/Gym-Launch-Secrets-Alex_Hormozi_vi/`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md) | Sharded (32 phần) | **13/32 `done`**, **3 `draft`**, **16 `raw`** | Tạm xếp sau 3 cuốn `$100M`; đã xong Mở đầu & Ch.1–11; Ch.12–14 `draft`; Ch.15–Phụ lục `raw` |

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
| `ch11-run-paid-ads-part-2.md` | Chương 11: `#4` Quảng cáo trả phí (`Paid Ads`) — Phần II: Bài toán tài chính | `raw` | 0 | 3 giai đoạn mở rộng ngân sách, `LTV:CAC` & `Client-Financed Acquisition` (trang 219–233) |
| `ch12-core-four-more-better-new.md` | Chương 12: Nhân bội sức mạnh Bộ tứ cốt lõi — Nhiều hơn, Tốt hơn, Mới hơn | `raw` | 0 | Quy tắc 100 (`Rule of 100`) & khung mở rộng `More – Better – New` (trang 234–250) |
| `ch13-customer-referrals.md` | Phần IV & Chương 13: `#1` Khách hàng giới thiệu — Truyền miệng (`Word of Mouth`) | `raw` | 0 | Đòn bẩy `Lead Getters`, 6 cách nâng giá trị vượt kỳ vọng & 7 cách chủ động xin `Referral` (trang 251–288) |
| `ch14-employees.md` | Chương 14: `#2` Nhân sự (`Employees`) | `raw` | 0 | Bộ tứ cốt lõi nội bộ, đào tạo `Ghi chép – Làm mẫu – Nhân bản` & tính `ROI` nhân sự (trang 289–306) |
| `ch15-agencies.md` | Chương 15: `#3` Đơn vị dịch vụ quảng cáo (`Agencies`) | `raw` | 0 | Chiến lược thuê `Agency` để học quy trình & chuyển giao về nội bộ (trang 307–320) |
| `ch16-affiliates-and-partners.md` | Chương 16: `#4` Đối tác liên kết (`Affiliates & Partners`) & Tổng kết Phần IV | `raw` | 0 | 6 bước xây dựng mạng lưới `Affiliate`, 3 nghiên cứu điển hình & tổng kết Phần IV (trang 321–357) |
| `ch17-advertising-in-real-life-open-to-goal.md` | Phần V & Chương 17: Quảng cáo trong thực tế — Làm đến khi đạt mục tiêu (`Open To Goal`) | `raw` | 0 | Kỷ luật định mức hàng ngày (`Open To Goal`) & Checklist Quảng cáo một trang (trang 358–373) |
| `ch18-the-roadmap.md` | Chương 18: Lộ trình — Kết nối mọi mảnh ghép | `raw` | 0 | 6 cấp độ xây dựng Cỗ máy `Leads` `$100M+` (trang 374–380) |
| `90-a-decade-in-a-page-and-cta.md` | Chương 19: Một thập kỷ thu gọn trong một trang giấy & Lời kêu gọi hành động | `raw` | 0 | Đúc kết 10 năm bài học kinh doanh, ẩn dụ viên xúc xắc nhiều mặt & `CTA` cuối sách (trang 381–390) |

> **Phụ bản ưu tiên #2b:** [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) — **`raw`** (file đơn ngắn ~350 dòng, sẽ dọn OCR, trích xuất ảnh từ [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf) và biên tập trực tiếp không cần tách shard).

---

## Chi Tiết Từng Shard — Ưu Tiên #4: `Gym Launch Secrets`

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
