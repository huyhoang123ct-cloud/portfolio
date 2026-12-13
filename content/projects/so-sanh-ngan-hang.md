---
title: ROE của MB đến từ đâu
headline: So sánh MB với 4 ngân hàng qua báo cáo tài chính 2021-2025
slug: so-sanh-ngan-hang
order: 3
group: ngan-hang
role: Business Analyst
org: Dự án cá nhân
period: 12/2026
scope: Bài tập phân tích cá nhân trên báo cáo tài chính công khai đã kiểm toán
result: Tách ROE của 5 ngân hàng giai đoạn 2021-2025 bằng Excel, tính lại bằng SQL và dựng dashboard web có bộ lọc.
tools: Excel (công thức, biểu đồ) | SQL (SQLite) | Dashboard web (Chart.js) | Python | Báo cáo tài chính hợp nhất
downloads: Memo (Word)=files/so-sanh-ngan-hang/memo.docx | Mở dashboard web=files/so-sanh-ngan-hang/dashboard/index.html
ai: Phần đọc báo cáo, viết mã và soạn nháp làm với sự hỗ trợ của công cụ AI. Tôi chốt quy ước, đối chiếu từng số và rút nhận xét.
card_role: Phân tích tài chính · dự án cá nhân
thumb: assets/img/so-sanh-ngan-hang/dashboard-web.png
thumb_alt: Bảng điều khiển web so sánh chỉ số ngân hàng, có bộ lọc và biểu đồ theo năm
skills: Excel | SQL (SQLite) | Dashboard web
figures: 23,5%=ROE bình quân của MB | 10,2 lần=Đòn bẩy bình quân của MB
---

## Bài toán

So sánh ROE (lợi nhuận trên vốn chủ sở hữu) của MB với Vietcombank, Techcombank, ACB và VPBank giai đoạn 2021-2025 để luyện đọc báo cáo tài chính.

Tôi đối chiếu số liệu, tách ROE bằng Excel, tính lại bằng SQL và dựng dashboard.

Bài tập phân tích cá nhân dựa trên số liệu công khai, không phải đánh giá hay khuyến nghị đầu tư.

## Cách làm

**1. Lấy số có nguồn.** Ghi tài liệu, trang, link cho gần 20 khoản mục mỗi ngân hàng mỗi năm. Trong 125 cặp đối chiếu giai đoạn 2021-2025, 25 cặp lệch do trình bày lại; phân tích dùng số trình bày mới nhất.

**2. Chốt quy ước.** ROE dùng lợi nhuận và vốn chủ thuộc cổ đông ngân hàng mẹ. Số bình quân lấy đầu và cuối kỳ. CAR (tỷ lệ an toàn vốn) để trống ở năm chưa tìm thấy số.

**3. Tách ROE trong Excel.** Các thành phần: thu nhập lãi thuần / tổng tài sản bình quân (xấp xỉ NIM, biên lãi thuần), thu ngoài lãi, chi phí, dự phòng, thuế và đòn bẩy. Cột kiểm tra đối chiếu ROE tách với ROE tính trực tiếp.

**4. Tính lại bằng SQL.** Từ cùng số liệu gốc, tính lại các chỉ số, gồm xấp xỉ NIM, ROE và tách ROA. Cả 10 số kiểm khớp với Excel.

## Kết quả

- **ROE của MB.** Bình quân cao nhất nhóm, chủ yếu nhờ biên thu nhập trên tài sản và đòn bẩy.

| Bình quân 2021-2025 | MB | Techcombank | ACB |
| --- | --- | --- | --- |
| ROA | 2,37% | 2,80% | 2,12% |
| Đòn bẩy | 10,2 lần | 6,4 lần | 10,8 lần |
| ROE | 23,5% | 17,6% | 22,9% |

- **Bình quân 2021-2025.** Techcombank có ROA cao hơn MB. Chi phí dự phòng của MB bằng 1,06% tài sản bình quân, cao thứ hai nhóm.
- **Chỉ số cần theo dõi.** Năm 2025, cho vay của MB tăng 39,6%, tiền gửi khách hàng tăng 29,0%. Tỷ lệ bao phủ nợ xấu giảm từ 268% năm 2021 xuống 94% năm 2025. Theo dõi thêm CAR 2025. Các chỉ số lấy theo phạm vi hợp nhất của MB, ngoài MBV.
- **Sản phẩm.** Excel 5 sheet, SQL có chú thích, dashboard web, memo 2 trang, bảng nguồn và bảng đối chiếu.

Nguồn: báo cáo tài chính hợp nhất đã kiểm toán 2021-2025 của 5 ngân hàng; CAR từ báo cáo thường niên; các tỷ lệ là số tự tính.

## Bằng chứng

![Bảng tách ROE bằng công thức, cột cuối kiểm tra khớp ROE (trích 3 ngân hàng).](assets/img/so-sanh-ngan-hang/excel-tach-roe.png)
![Truy vấn SQL tính lại chỉ số, so 10 kết quả với Excel.](assets/img/so-sanh-ngan-hang/sql-doi-chieu.png)
![Bảng nguồn: trang nguồn của từng số, giữ số gốc để đối chiếu.](assets/img/so-sanh-ngan-hang/nguon-doi-chieu.png)
![Bảng điều khiển Excel gồm 8 biểu đồ so sánh các ngân hàng giai đoạn 2021-2025.](assets/img/so-sanh-ngan-hang/dashboard-excel.png)

:::nhung Dashboard web: lọc theo ngân hàng, từng năm hoặc bình quân 2021-2025=files/so-sanh-ngan-hang/dashboard/index.html

### Đoạn SQL mẫu

Lấy ROE, ROA và đòn bẩy bình quân của từng ngân hàng thế nào?

```sql
SELECT n.ten, b.ma, b.roe, b.roa, b.don_bay
FROM v_binh_quan_5_nam AS b
JOIN ngan_hang AS n USING (ma)
ORDER BY n.thu_tu;
```

Tính ROE và các chỉ số ngân hàng thế nào?

```sql
CREATE VIEW v_chi_so AS
SELECT ma, nam,
    thu_nhap_lai_thuan / tong_tai_san_bq AS nim,
    chi_phi_hd / toi AS cir,
    lnst / tong_tai_san_bq AS roa,
    lnst_me / von_csh_me_bq AS roe,
    no_xau / cho_vay_gop AS ty_le_no_xau,
    du_phong_cho_vay / no_xau AS bao_phu_no_xau,
    chi_phi_du_phong / cho_vay_gop_bq AS chi_phi_tin_dung,
    cho_vay_gop / cho_vay_gop_dau_ky - 1 AS tang_truong_cho_vay,
    tien_gui_kh / tien_gui_kh_dau_ky - 1 AS tang_truong_tien_gui
FROM v_binh_quan;
```

## Giới hạn và hướng học tiếp

- **Giới hạn.** Các chỉ số chưa đủ để kết luận về rủi ro; cần thêm cơ cấu cho vay và định hướng kinh doanh của từng ngân hàng.
- **Điều tôi học được.** So sánh chỉ có nghĩa khi cùng công thức và cùng phạm vi số liệu. Giữ cả số công bố ban đầu và số trình bày lại giúp truy vết.
- **Sẽ làm khác.** Bổ sung chất lượng tài sản theo nhóm nợ và cơ cấu cho vay trước khi nhận xét về chi phí dự phòng.
- **Cần học thêm.** Chuẩn an toàn vốn Basel và cách đọc CAR; đọc thuyết minh báo cáo tài chính; dựng dashboard bằng Power BI.
