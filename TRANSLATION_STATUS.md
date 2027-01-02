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

1. **[Hoàn tất 100% cả 6 cuốn sách — `0 audit errors`!] Bước tùy chọn tiếp theo:**
   - Chạy kiểm duyệt độc lập (`bmad-review`) để nâng từng cuốn từ `done` → `reviewed`.
   - Đúc kết ghi chú kiến thức (`notes/100M-LEADS.md`, `notes/100M-MONEY-MODELS.md`, `notes/GYM-LAUNCH-SECRETS.md`) bằng skill `bmad-distill`.

---

## Tổng Quan 6 Cuốn Sách Theo Thứ Tự Ưu Tiên

| Ưu tiên | Tác phẩm | Bản gốc EN | Bản dịch VI đang làm việc | Định dạng | Tiến độ tổng thể | Ghi chú chính |
|---|---|---|---|---|---|---|
| **1a** | **$100M Offers** | [`en/100M-OFFERS-Alex-Hormozi_en/`](en/100M-OFFERS-Alex-Hormozi_en/100M-OFFERS-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Alex-Hormozi_vi/`](vi/100M-OFFERS-Alex-Hormozi_vi/100M-OFFERS-Alex-Hormozi_vi.md) & [`vi/100M-OFFERS-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Alex-Hormozi_vi.md) | Sharded (18 phần) + File gộp | **18/18 `reviewed` (100%)** | Đã vượt qua kiểm duyệt độc lập `bmad-review`, áp dụng sửa lỗi (`00-frontmatter`, `ch02`, `ch06`, `ch15`, `ch16`, `90-execution`), xuất lại file gộp `365,275` ký tự (`0 audit errors`) & hoàn tất [`notes/100M-OFFERS.md`](notes/100M-OFFERS.md) |
| **1b** | **$100M Offers: Lost Chapters** | [`en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md`](en/100M-OFFERS-Lost-Chapters-Alex-Hormozi_en.md) | [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`reviewed` (100%)** | Đã vượt qua `bmad-review`, sửa lỗi câu chữ/sót ý (`This stuff matters.`), đồng nhất tiền tệ `#,### USD`, `Acquisition.com` & backtick (`0 audit errors`) |
| **2a** | **$100M Leads** | [`en/100M-LEADS-Alex-Hormozi_en/`](en/100M-LEADS-Alex-Hormozi_en/100M-LEADS-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Alex-Hormozi_vi/`](vi/100M-LEADS-Alex-Hormozi_vi/100M-LEADS-Alex-Hormozi_vi.md) & [`vi/100M-LEADS-Alex-Hormozi_vi.md`](vi/100M-LEADS-Alex-Hormozi_vi.md) | Sharded (20 phần) + File gộp | **20/20 `done` (100%)** | Đã hoàn thiện trọn bộ **Phần I–V** (`00` → `90`, `172` ảnh PNG, khôi phục đủ hộp `Pro Tip`/`Author Note`/`FREE GIFT`, `0 audit errors` cả shard & file gộp `549,818` ký tự) |
| **2b** | **$100M Leads: Bonus** | [`en/100M-LEADS-Bonus-Alex-Hormozi_en.md`](en/100M-LEADS-Bonus-Alex-Hormozi_en.md) | [`vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md`](vi/100M-LEADS-Bonus-Alex-Hormozi_vi.md) | File đơn (nhỏ) | **`done` (100%)** | Phát hiện & thay thế cả 2 file EN/VI cũ bị lưu nhầm bản `$100M Offers` bằng đúng 24 trang [`pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf`](pdf/100M-LEADS-Bonus-Alex-Hormozi_en.pdf) (*The Bonus Chapters: Section A*), trích `2` ảnh PNG (`00-00-01.png`, `01-00-01.png`), khôi phục `4` khung ảnh `Pro Tip`/`Author Note`, `0 audit errors` |
| **3** | **$100M Money Models** | [`en/100M-MONEY-MODELS-Alex-Hormozi_en/`](en/100M-MONEY-MODELS-Alex-Hormozi_en/100M-MONEY-MODELS-Alex-Hormozi_en.md) | [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi/`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) & [`vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md`](vi/100M-MONEY-MODELS-Alex-Hormozi_vi.md) | Sharded (20 phần) + File gộp | **20/20 `done` (100%)** | Đã hoàn thiện trọn bộ **Mở đầu & Phần I–VI (`00` → `90`)** (`85` ảnh PNG duy nhất / `88` lượt chèn, `0 audit errors` cả 20 shard & file gộp `298,881` ký tự) |
| **4** | **Gym Launch Secrets** | [`en/Gym-Launch-Secrets-Alex_Hormozi_en/`](en/Gym-Launch-Secrets-Alex_Hormozi_en/Gym-Launch-Secrets-Alex_Hormozi_en.md) | [`vi/Gym-Launch-Secrets-Alex_Hormozi_vi/`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md) & [`vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md`](vi/Gym-Launch-Secrets-Alex_Hormozi_vi.md) | Sharded (32 phần) + File gộp | **32/32 `done` (100%)** | Đã hoàn tất toàn bộ **Mở đầu, Phần I–IV, Kết luận, Bonus & Phụ lục (`00a` → `92`)** (`0 audit errors` cả 32 shard & file gộp `639,164` ký tự, `2` cảnh báo benign về *"chương trình"* tập luyện) |

---

## Chi Tiết Từng Shard — Ưu Tiên #1: `$100M Offers`

> Mọi tên file shard khớp **1-đối-1** giữa `en/100M-OFFERS-Alex-Hormozi_en/<file>` và `vi/100M-OFFERS-Alex-Hormozi_vi/<file>`.

| Shard File | Nội dung | Trạng thái | Ảnh đã chèn | Ghi chú hoàn thiện |
|---|---|---|---|---|
| `00-frontmatter-and-start-here.md` | Mở đầu, Lời cảm ơn, Mục lục & Bắt đầu từ đây | `reviewed` | 1 | Đã đồng bộ link ảnh `../../assets/`, Việt hóa `Lời Cảm Ơn`/`Bản quyền`, hạ cấp H2 trong Mục lục thành list, đồng bộ TOC–Glossary, sửa `.99 xu`→`99 xu ($0.99)`, `khai thác`, `10,000,000 USD`/`23,000,000 USD` & dọn `_ _.` |
| `ch01-how-we-got-here.md` | Phần I & Chương 1: Cách chúng ta đến được đây | `reviewed` | 4 | Đã chuẩn hóa heading `## Phần I` / `### Chương 1`, số `1,500,000 USD` / `4,400,000 USD`, sửa lỗi dấu `_` lẻ & 4 link ảnh `../../assets/` |
| `ch02-grand-slam-offers.md` | Chương 2: Grand Slam Offers | `reviewed` | 2 | Đã gỡ bullet OCR thừa (L31–35), chuẩn hóa Unicode NFC (`mấy`), đồng nhất `3M USD`–`100M+ USD` & `Acquisition.com` |
| `ch03-pricing-commodity-problem.md` | Phần II & Chương 3: Định giá — Bài toán hàng hóa thông thường (`Commodity`) | `reviewed` | 2 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `## Phần II` / `### Chương 3`, bảng biểu & link ảnh `../../assets/` |
| `ch04-pricing-starving-crowd.md` | Chương 4: Định giá — Tìm kiếm thị trường phù hợp (Đám đông đói khát) | `reviewed` | 3 | Đã biên tập hoàn chỉnh, bổ sung câu dịch sót, sửa lỗi số thập phân/thẻ `<u>` & link ảnh `../../assets/` |
| `ch05-pricing-charge-what-its-worth.md` | Chương 5: Định giá — Hãy định giá xứng đáng với giá trị | `reviewed` | 3 | Đã biên tập hoàn chỉnh, sửa hội thoại & đại từ, chuẩn hóa số thập phân & link ảnh `../../assets/` |
| `ch06-value-equation.md` | Phần III & Chương 6: Giá trị `Offer` — Phương trình Giá trị (`The Value Equation`) | `reviewed` | 4 | Đã thay 4 thẻ `<br>` trong bảng so sánh *Thiền định vs `Xanax`*, viết hoa `Acquisition.com` & chèn đủ 4 ảnh |
| `ch07-free-goodwill.md` | Chương 7: Thiện ý miễn phí (`Free Goodwill`) | `reviewed` | 0 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `### Chương 7` & dọn thẻ `<u>` |
| `ch08-thought-process.md` | Chương 8: Giá trị `Offer` — Quá trình tư duy (`The Thought Process`) | `reviewed` | 2 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Giá Trị Offer`, số thập phân `4.4` & link ảnh `../../assets/` |
| `ch09-problems-and-solutions.md` | Chương 9: Giá trị `Offer` — Tạo ra `Grand Slam Offer` Phần I: Vấn đề & Giải pháp | `reviewed` | 4 | Đã biên tập hoàn chỉnh, đặt đúng vị trí 2 ảnh Brooke Castillo (`03-09-02`, `03-09-03`), sửa lỗi gõ & link ảnh `../../assets/` |
| `ch10-trim-and-stack.md` | Chương 10: Giá trị `Offer` — Tạo ra `Grand Slam Offer` Phần II: Cắt tỉa & Xếp chồng | `reviewed` | 2 | Đã biên tập hoàn chỉnh, đồng nhất thuật ngữ `Fulfillment` / `Delivery Cube` / `Trim & Stack`, sửa lỗi dịch câu chuyện nhà hàng & link ảnh `../../assets/` |
| `ch11-enhancing-the-offer.md` | Phần IV & Chương 11: Nâng tầm `Offer` — Tổng quan 5 đòn bẩy tâm lý | `reviewed` | 6 | Đã biên tập hoàn chỉnh, chuẩn hóa heading `## Phần IV` / `### Chương 11` (sửa dấu `**` lồng nhau), số `0.001%` & 6 link ảnh `../../assets/` |
| `ch12-scarcity.md` | Chương 12: Nâng tầm `Offer` — Sự khan hiếm (`Scarcity`) | `reviewed` | 1 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Nâng Tầm Offer`, sửa sạch lỗi `"khang hiếm"` & lỗi dịch `"M&A"`, cập nhật link ảnh `../../assets/` |
| `ch13-urgency.md` | Chương 13: Nâng tầm `Offer` — Tính cấp bách (`Urgency`) | `reviewed` | 1 | Đã biên tập hoàn chỉnh, đồng nhất tiêu đề `Nâng Tầm Offer`, sửa lỗi gõ & cập nhật link ảnh `../../assets/` |
| `ch14-bonuses.md` | Chương 14: Nâng tầm `Offer` — Quà tặng kèm (`Bonuses`) | `reviewed` | 1 | Đã biên tập hoàn chỉnh, khôi phục 5 dòng hoa hồng liên kết bị dịch sót, đồng nhất `Core Offer` / `Splinter Stack` / `38.95 USD` & link ảnh `../../assets/` |
| `ch15-guarantees.md` | Chương 15: Nâng tầm `Offer` — Cam kết (`Guarantees`) | `reviewed` | 2 | Đã sửa `"bảo hành hoàn tiền"`→`"cam kết hoàn tiền"`, `"bảo hiểm"`→`"bù đắp"`, `đô-la`→`đô la` & giữ đủ 13 mẫu cam kết |
| `ch16-naming.md` | Chương 16: Nâng tầm `Offer` — Đặt tên (`Naming`) | `reviewed` | 3 | Đã chú thích số `4,000 USD` (bản gốc in `10,000 USD`), bổ sung ví dụ `Get Some Ass Masterclass`, đổi `Trợ giá`→`Giảm giá`/`Giảm`, `$100k`→`100,000 USD` (giữ nguyên ví dụ song ngữ theo yêu cầu) |
| `90-execution-your-first-100k.md` | Phần V: Thực thi — `100,000 USD` đầu tiên của bạn & Lời kết | `reviewed` | 1 | Đã sửa `bằng giá nào`→`bằng mọi giá`, hạ `> ### TẤM VÉ VÀNG`→`> ####`, `đô-la`→`đô la` & link ảnh `../../assets/` |

> **Phụ bản ưu tiên #1b:** [`vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md`](vi/100M-OFFERS-Lost-Chapters-Alex-Hormozi_vi.md) — **`reviewed`** (`0 audit errors`, đã sửa `chủ doanh nghiệp thể hình`, bổ sung `Chuyện này thực sự rất quan trọng.`, đồng nhất tiền tệ `#,### USD`, `Acquisition.com` & backtick `` `double down` ``).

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
| `00a-praise.md` | Lời khen dành cho *Gym Launch Secrets* | `done` | 0 | Đã chuẩn hóa `74` số `#,###`, sửa `2` ký tự CJK lỗi OCR (`truyền授`, `hoàn전히`) & các lỗi gõ (`0 audit errors`) |
| `00b-contents-and-intro.md` | Trang tên sách, Mục lục & Mở đầu | `done` | 0 | Đã xóa `<u>` ở Mục lục, sửa lỗi gõ (`Thuyết phục họ mua hàng`, `những khớp`, `mọe gì ráo cả`), chuẩn hóa số `#,###` (`$100,000`, `1,200`, `1,500`, `4,000`) & gỡ `\$` thừa (`0 audit errors`) |
| `ch01-selling-your-soul.md` | Phần I & Chương 1: Vấn đề "Bán Linh Hồn" | `done` | 1 | Đã xóa `<u>`, chuẩn hóa số `#,###` (`1,500 USD`, `$2,250`, `$1,199`) & số thập phân `1.5 tháng` (`0 audit errors`) |
| `ch02-client-financed-acquisition-model.md` | Chương 2: Mô Hình Kiếm Khách Thực Chiến | `done` | 9 | Đã chuẩn hóa số `#,###` (`$2,000`, `$16,000`), đổi `"bảo hành/cam kết"`→`"cam kết"`; cảnh báo `"cuối chương trình này"` là benign (nói về fitness program) (`0 audit errors`) |
| `ch03-get-paid-to-get-clients.md` | Chương 3: Được Trả Tiền Để Thu Hút Khách Hàng | `done` | 0 | Đã chuẩn hóa toàn bộ `16` số `#,###` (`$1,200`..`100,000 USD`, `1,000 người`) (`0 audit errors`) |
| `ch04-get-them-to-show.md` | Chương 4: Khiến Họ Xuất Hiện | `done` | 0 | Đã chuẩn hóa `30,000 USD` (`0 audit errors`) |
| `ch05-get-them-to-buy.md` | Chương 5: Chốt Sale (Get Them To Buy) | `done` | 3 | `0 audit errors` |
| `ch06-closer-formula.md` | Chương 6: Công thức C-L-O-S-E-R | `done` | 2 | Đã chuẩn hóa số `#,###` (`1,500`, `1,000`) & dọn `4` thẻ `<u>` (`0 audit errors`) |
| `ch07-lose-money-business-formula.md` | Phần II & Chương 7: Công Thức Kinh Doanh Càng Làm Càng Lỗ | `done` | 3 | Đã chuẩn hóa `22` số `#,###` & dọn `3` thẻ `<u>` (`0 audit errors`) |
| `ch08-price-profit-levers.md` | Chương 8: Đòn bẩy Giá cả & Lợi nhuận | `done` | 3 | Đã chuẩn hóa `14` số `#,###` & dọn `2` thẻ `<u>` (`0 audit errors`) |
| `ch09-capacity-profit-levers.md` | Chương 9: Đòn Bẩy Công Suất & Lợi Nhuận | `done` | 0 | Đã chuẩn hóa `5` số `#,###`, dọn `5` thẻ `<u>` & nâng cấp `8` tiêu đề `######`→`#####` (`0 audit errors`) |
| `ch10-overhead-lever.md` | Chương 10: Đòn Bẩy Chi Phí Chung (Overhead) | `done` | 0 | Đã chuẩn hóa `15` số `#,###` (`0 audit errors`) |
| `ch11-new-gym-on-paper.md` | Chương 11: Mô Hình Phòng Gym Mới Trên Giấy | `done` | 0 | Đã chuẩn hóa `10` số `#,###` & nâng cấp `2` tiêu đề `######`→`#####` (`0 audit errors`) |
| `ch12-making-the-shift.md` | Chương 12: Tạo Sự Chuyển Dịch | `done` | 0 | Đã chuẩn hóa `4` số `#,###` (`0 audit errors`) |
| `ch13-attrition-leaky-bucket.md` | Phần III & Chương 13: Sự thất thoát hội viên (Attrition) | `done` | 2 | Đã chuẩn hóa `8` số `#,###` (`0 audit errors`) |
| `ch14-how-retention-multiplies-revenue.md` | Chương 14: Cách Tỷ Lệ Giữ Chân Làm Tăng Doanh Thu | `done` | 2 | Đã viết hoa tiêu đề `Chương 14` (`0 audit errors`) |
| `ch15-process-consistent-experience.md` | Chương 15: QUY TRÌNH — Trải Nghiệm Khách Hàng Nhất Quán | `done` | 0 | Đã nâng cấp `4` tiêu đề `######`→`####` (`0 audit errors`) |
| `ch16-process-five-horsemen-of-retention.md` | Chương 16: QUY TRÌNH — Ngũ Kỵ Sĩ Giữ Chân Khách Hàng | `done` | 0 | Đã gộp tiêu đề `### Chương 16`, nâng cấp `######`→`####` & chuẩn hóa `1,000 khách` (`0 audit errors`) |
| `ch17-people-dream-team.md` | Chương 17: CON NGƯỜI — Xây Dựng Đội Ngũ Trong Mơ | `done` | 0 | Đã gộp tiêu đề `### Chương 17`, nâng cấp `######`→`####` & chuẩn hóa `14` số `#,###` (`0 audit errors`) |
| `ch18-people-communication-cycles.md` | Chương 18: CON NGƯỜI — Chu Kỳ & Nhịp Điệu Giao Tiếp | `done` | 0 | Đã gộp tiêu đề `### Chương 18` & nâng cấp `######`→`####` (`0 audit errors`) |
| `ch19-people-five-musts.md` | Chương 19: CON NGƯỜI — 5 Yêu Cầu Cốt Lõi Cho Mọi Vị Trí | `done` | 0 | Đã gộp tiêu đề `### Chương 19` & nâng cấp `######`→`####` (`0 audit errors`) |
| `ch20-product-unmotivated-trainers.md` | Chương 20: SẢN PHẨM — Truyền Lửa Cho HLV | `done` | 0 | Đã gộp tiêu đề `### Chương 20` (sửa `Truyền Lực`→`Truyền Lửa`), nâng cấp `######`→`####` & chuẩn hóa `10` số `#,###` (`0 audit errors`) |
| `ch21-product-killer-workout.md` | Chương 21: SẢN PHẨM — Vận Hành Buổi Tập Đỉnh Cao | `done` | 0 | Đã gộp tiêu đề `### Chương 21` & nâng cấp `######`→`####`, hoàn tất **Phần III** (`0 audit errors`) |
| `ch22-wedding-cake-gym-profit-model.md` | Phần IV & Chương 22: Mô Hình Lợi Nhuận Bánh Cưới | `done` | 1 | Đã trích & chèn `04-22-00.png` (sơ đồ Bánh Cưới từ PDF p314), gộp `## Phần IV` / `### Chương 22`, xóa số trang `241`, `<u>`, nâng `######`→`####` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `ch23-tier1-large-group-training.md` | Chương 23: Tầng 1 — Đào Tạo Nhóm Lớn | `done` | 0 | Đã nâng cấp `11` `######`→`####` & chuẩn hóa `7` số `#,###` (`0 audit errors`) |
| `ch24-tier2-semi-privates.md` | Chương 24: Tầng 2 — Tập Luyện Bán Riêng Tư (1 kèm 4) | `done` | 0 | Đã nâng cấp `8` `######`→`####`, chuẩn hóa `33` số `#,###` & sửa lỗi số `\$2.0005`→`\$2,085` (`0 audit errors`) |
| `ch25-tier3-supplement-sales.md` | Chương 25: Tầng 3 — Bán Thực Phẩm Bổ Sung | `done` | 0 | Đã nâng cấp `11` `######`→`####`, chuẩn hóa `9` số `#,###` & thay khối text `34 x .85 = 29` (`0 audit errors`) |
| `ch26-sprinkles-internal-plays.md` | Chương 26: Lớp Phủ Trang Trí (Sprinkles) — Chiến Thuật Nội Bộ | `done` | 0 | Đã nâng cấp `10` `######`→`####` & chuẩn hóa `9` số `#,###` (`0 audit errors`) |
| `90-conclusion.md` | Lời Kết (Conclusion) | `done` | 0 | Đã nâng cấp `2` `######`→`####` & chuẩn hóa số `#,###` (`0 audit errors`) |
| `91a-bonus-obstacle-overcomes-time-and-spouse.md` | BONUS (Phần 1): Xử lý từ chối — Ví, Do dự, Thời gian & Vợ/Chồng | `done` | 0 | Đã nâng cấp `13` `######`→`####` & chuẩn hóa số `#,###` (`0 audit errors`, `1` warn benign) |
| `91b-bonus-obstacle-overcomes-money-and-program.md` | BONUS (Phần 2): Xử lý từ chối — Tiền bạc, Tập luyện, Lịch & Sức khỏe | `done` | 0 | Đã nâng cấp `39` `######`→`####` & chuẩn hóa `3` số `#,###` (`0 audit errors`) |
| `92-appendix-and-backmatter.md` | Phụ lục sơ đồ, Lời cảm ơn & Về tác giả | `done` | 8 | Đã thay `10` khối `Start of picture text` bằng sơ đồ PNG (`01-01-00`, `01-05-01`, `01-06-00`, `02-07-00`, `02-08-03`, `03-13-00`, `03-14-00`, `04-22-00`), gộp `## Phụ Lục`, nâng `######`→`####`, dọn `<u>` & chuẩn hóa `11` số `#,###` + `1.5 tháng` (`0 audit errors`) |
