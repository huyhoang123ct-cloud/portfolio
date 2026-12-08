---
title: ROE của MB đến từ đâu
headline: So sánh MB với 4 ngân hàng qua báo cáo tài chính 2021-2025
slug: so-sanh-ngan-hang
order: 3
group: ngan-hang
tag: Ngân hàng · Phân tích tài chính
tag_style: bank
role: Business Analyst
org: Dự án cá nhân
period: 12/2026
scope: Bài tập phân tích cá nhân trên báo cáo tài chính công khai đã kiểm toán
result: Tách ROE của **5 ngân hàng** giai đoạn 2021-2025 bằng Excel, tính lại bằng **SQL** và dựng **dashboard web** có bộ lọc.
cover: assets/img/covers/so-sanh-ngan-hang.svg
cover_alt: Phân tích ROE của MB và 4 ngân hàng qua báo cáo tài chính 2021-2025
tools: Excel (công thức, biểu đồ) | SQL (SQLite) | Dashboard web (Chart.js) | Python | Báo cáo tài chính hợp nhất
downloads: File Excel=files/so-sanh-ngan-hang/phan-tich-ngan-hang.xlsx | Memo (Word)=files/so-sanh-ngan-hang/memo.docx | Truy vấn SQL=files/so-sanh-ngan-hang/truy-van.sql | Mở dashboard web=files/so-sanh-ngan-hang/dashboard/index.html
ai: Claude và Codex hỗ trợ đọc báo cáo, viết mã và soạn nháp. Tôi chốt quy ước, đối chiếu từng số và rút nhận xét.
---
## Tóm tắt
- **Bối cảnh.** Bài tập phân tích cá nhân: ROE của MB đến từ đâu khi so với Vietcombank, Techcombank, ACB và VPBank giai đoạn 2021-2025.
- **Vai trò.** Dự án cá nhân: đối chiếu số liệu, tách ROE bằng Excel, tính lại bằng SQL, dựng dashboard.
- **Kết quả.** ROE bình quân 2021-2025 của MB là 23,5%, cao nhất nhóm; biên thu nhập trên tài sản và đòn bẩy là hai yếu tố đóng góp chính.

## Bối cảnh
Bài tập phân tích cá nhân dựa trên số liệu công khai, không phải đánh giá hay khuyến nghị đầu tư.

Mục tiêu là luyện đọc báo cáo tài chính ngân hàng: tách ROE (lợi nhuận trên vốn chủ sở hữu) thành từng phần đóng góp.

## Cách tiếp cận
**1. Lấy số có nguồn.** Ghi tài liệu, trang, link cho gần 20 khoản mục mỗi ngân hàng mỗi năm. Trong 125 cặp đối chiếu giai đoạn 2021-2025, 25 cặp lệch do trình bày lại; phân tích dùng số trình bày mới nhất.

**2. Chốt quy ước.** ROE dùng lợi nhuận và vốn chủ thuộc cổ đông ngân hàng mẹ. Số bình quân lấy đầu và cuối kỳ. CAR (tỷ lệ an toàn vốn) để trống ở năm chưa tìm thấy số.

**3. Tách ROE trong Excel.** Các thành phần: thu nhập lãi thuần / tổng tài sản bình quân (xấp xỉ NIM, biên lãi thuần), thu ngoài lãi, chi phí, dự phòng, thuế và đòn bẩy. Cột kiểm tra đối chiếu ROE tách với ROE tính trực tiếp.

**4. Tính lại bằng SQL.** Từ cùng số liệu gốc, tính lại các chỉ số, gồm xấp xỉ NIM, ROE và tách ROA. Cả 10 số kiểm khớp với Excel.

:::nhung Dashboard web: lọc theo ngân hàng, từng năm hoặc bình quân 2021-2025=files/so-sanh-ngan-hang/dashboard/index.html

## Bằng chứng
![Bảng tách ROE bằng công thức, cột cuối kiểm tra khớp ROE (trích 3 ngân hàng).](assets/img/so-sanh-ngan-hang/excel-tach-roe.png)
![Truy vấn SQL tính lại chỉ số, so 10 kết quả với Excel.](assets/img/so-sanh-ngan-hang/sql-doi-chieu.png)
![Bảng nguồn: trang nguồn của từng số, giữ số gốc để đối chiếu.](assets/img/so-sanh-ngan-hang/nguon-doi-chieu.png)
![Bảng điều khiển Excel gồm 8 biểu đồ so sánh các ngân hàng giai đoạn 2021-2025.](assets/img/so-sanh-ngan-hang/dashboard-excel.png)

## Kết quả

| Bình quân 2021-2025 | MB | Techcombank | ACB |
| --- | --- | --- | --- |
| ROA | 2,37% | 2,80% | 2,12% |
| Đòn bẩy | 10,2 lần | 6,4 lần | 10,8 lần |
| ROE | 23,5% | 17,6% | 22,9% |

- **Bình quân 2021-2025.** Techcombank có ROA cao hơn MB. Đòn bẩy 10,2 lần góp phần đưa ROE của MB lên cao hơn. Chi phí dự phòng của MB bằng 1,06% tài sản bình quân, cao thứ hai nhóm.
- **Chỉ số cần theo dõi.** Năm 2025, cho vay của MB tăng 39,6%, tiền gửi khách hàng tăng 29,0%. Tỷ lệ bao phủ nợ xấu giảm từ 268% năm 2021 xuống 94% năm 2025. CAR năm 2025 cũng là chỉ số cần theo dõi. Các chỉ số dùng phạm vi hợp nhất của MB, ngoài MBV.
- **Giới hạn.** Các chỉ số chưa đủ để kết luận về rủi ro; cần thêm cơ cấu cho vay và chiến lược từng ngân hàng.
- **Sản phẩm.** Excel 5 sheet, SQL có chú thích, dashboard web, memo 2 trang, bảng nguồn và bảng đối chiếu.

Nguồn: báo cáo tài chính hợp nhất đã kiểm toán 2021-2025 của 5 ngân hàng; CAR từ báo cáo thường niên; các tỷ lệ là số tự tính.

## Bài học và hướng học tiếp
- **Bài học.** So sánh cần cùng công thức, cùng phạm vi số liệu; giữ cả số công bố ban đầu và số trình bày lại để truy vết.
- **Sẽ làm khác.** Bổ sung chất lượng tài sản theo nhóm nợ và cơ cấu cho vay trước khi nhận xét về chi phí dự phòng.
- **Cần học thêm.** Chuẩn an toàn vốn Basel và cách đọc CAR; đọc thuyết minh báo cáo tài chính; dựng dashboard bằng Power BI.
