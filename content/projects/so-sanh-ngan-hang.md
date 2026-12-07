---
title: ROE của MB đến từ đâu
headline: So sánh MB với 4 ngân hàng qua phân tích báo cáo tài chính 2021-2025
slug: so-sanh-ngan-hang
order: 2
group: ngan-hang
tag: Ngân hàng · Phân tích tài chính
tag_style: bank
role: Business Analyst
org: Dự án cá nhân
period: 12/2026
result: Tôi tách ROE của **5 ngân hàng** giai đoạn 2021-2025 bằng Excel, tính lại bằng **SQL** và dựng **dashboard web** có bộ lọc.
cover: assets/img/covers/so-sanh-ngan-hang.svg
cover_alt: Phân tích ROE của MB và 4 ngân hàng qua báo cáo tài chính 2021-2025
tools: Excel (công thức, biểu đồ) | SQL (SQLite) | Dashboard web (Chart.js) | Python | Báo cáo tài chính hợp nhất
downloads: File Excel=files/so-sanh-ngan-hang/phan-tich-ngan-hang.xlsx | Memo (Word)=files/so-sanh-ngan-hang/memo.docx | Truy vấn SQL=files/so-sanh-ngan-hang/truy-van.sql | Mở dashboard web=files/so-sanh-ngan-hang/dashboard/index.html
---
## Tóm tắt 30 giây
- **Bài toán.** ROE của MB đến từ đâu khi so với Vietcombank, Techcombank, ACB và VPBank giai đoạn 2021-2025?
- **Tôi làm.** Tôi đối chiếu số liệu kiểm toán, tách ROE bằng công thức Excel, tính lại bằng SQL và dựng dashboard có bộ lọc.
- **Kết quả.** ROE bình quân 2021-2025 của MB là 23,5%, cao nhất nhóm, nhờ biên thu nhập trên tài sản và đòn bẩy.

## Bằng chứng

![Tôi tách ROE bằng công thức; cột cuối kiểm tra phần tách khớp ROE (trích 3 ngân hàng, 5 cột).](assets/img/so-sanh-ngan-hang/excel-tach-roe.png)

![Tôi tính lại bằng SQL và so 10 kết quả với Excel.](assets/img/so-sanh-ngan-hang/sql-doi-chieu.png)

![Tôi ghi trang nguồn cho từng số và giữ số gốc để đối chiếu.](assets/img/so-sanh-ngan-hang/nguon-doi-chieu.png)

![Tôi dựng 8 biểu đồ Excel để so các ngân hàng giai đoạn 2021-2025.](assets/img/so-sanh-ngan-hang/dashboard-excel.png)

## Bài toán
Tôi muốn biết từng phần đóng góp vào ROE của MB và những điểm cần theo dõi khi so với các ngân hàng có quy mô và mô hình khác nhau.

## Cách tôi làm
- **Lấy số có nguồn.** Tôi ghi tài liệu, trang và link cho gần 20 khoản mục mỗi ngân hàng mỗi năm. Trong 125 cặp đối chiếu giai đoạn 2021-2025, 25 cặp lệch do trình bày lại. Tôi dùng số mới nhất.
- **Chốt quy ước.** ROE dùng lợi nhuận và vốn chủ thuộc cổ đông ngân hàng mẹ. Số bình quân lấy đầu và cuối kỳ. CAR để trống ở năm chưa tìm thấy số.
- **Tách ROE trong Excel.** Tôi tính thu nhập lãi thuần / tổng tài sản bình quân (xấp xỉ NIM), thu ngoài lãi, chi phí, dự phòng, thuế và đòn bẩy. Tôi dùng cột kiểm tra để đối chiếu ROE tách với ROE tính trực tiếp.
- **Tính lại bằng SQL.** Từ cùng số liệu gốc, tôi tính lại các chỉ số, gồm TN lãi thuần / TS bq (xấp xỉ NIM), ROE và tách ROA. Cả 10 số kiểm khớp với Excel.
- **Dựng dashboard web.** Tôi thêm bộ lọc để xem theo ngân hàng, từng năm hoặc bình quân 2021-2025.

:::nhung Dashboard web: chọn ngân hàng và kỳ để xem lại 8 biểu đồ=files/so-sanh-ngan-hang/dashboard/index.html

## Kết quả và sản phẩm

| Bình quân 2021-2025 | MB | Techcombank | ACB |
| --- | --- | --- | --- |
| ROA | 2,37% | 2,80% | 2,12% |
| Đòn bẩy | 10,2 lần | 6,4 lần | 10,8 lần |
| ROE | 23,5% | 17,6% | 22,9% |

- **Bình quân 2021-2025.** Techcombank có ROA cao hơn MB. Đòn bẩy 10,2 lần góp phần đưa ROE của MB lên cao hơn. Chi phí dự phòng của MB bằng 1,06% tài sản bình quân, cao thứ hai nhóm.
- **Điểm cần theo dõi.** Năm 2025, cho vay của MB tăng 39,6%, tiền gửi khách hàng tăng 29,0%. Bao phủ nợ xấu từ 268% năm 2021 xuống 94% năm 2025. CAR của MB năm 2025 cũng là điểm cần theo dõi. Các chỉ số dùng phạm vi hợp nhất của MB, ngoài MBV.
- **Sản phẩm.** Excel 5 sheet, SQL có chú thích, dashboard web, memo 2 trang, bảng nguồn và bảng đối chiếu.
- **Vai trò của AI.** Claude và Codex hỗ trợ đọc báo cáo, viết mã và soạn nháp. Tôi chốt quy ước, đối chiếu số và rút kết luận.

Nguồn: báo cáo tài chính hợp nhất đã kiểm toán 2021-2025 của 5 ngân hàng, CAR từ báo cáo thường niên; tỉ lệ do tôi tự tính.

## Điều tôi học được
Dùng cùng công thức để so sánh giữa ngân hàng. Giữ cả số công bố ban đầu và số trình bày lại để truy vết. Đọc ROE cùng biên lợi nhuận và đòn bẩy.
