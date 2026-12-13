---
title: Rủi ro tín dụng tiêu dùng và ngưỡng duyệt vay
headline: Phân tích 307.511 hồ sơ vay công khai để chọn tỷ lệ duyệt cân bằng giữa tăng trưởng và nợ xấu
slug: rui-ro-tin-dung
order: 0
group: ngan-hang
role: Data Analyst
period: 12/2026
scope: Dự án cá nhân trên dữ liệu công khai Home Credit (Kaggle), không phải dữ liệu Việt Nam; lợi nhuận là mô phỏng; chưa triển khai
result: Duyệt 75% hồ sơ cho tỷ lệ nợ xấu nhóm được duyệt là 4,60%, so với 8,11% khi duyệt tất cả, trên tập kiểm tra 92.221 hồ sơ.
tools: SQL (DuckDB) | Python (pandas, scikit-learn) | Power BI (DAX) | Mermaid
downloads: Báo cáo lãnh đạo (HTML)=files/rui-ro-tin-dung/bao-cao-lanh-dao.html
ai: AI (Claude Code, Codex) viết mã SQL, Python và dựng trang 2–3 dashboard theo phiếu việc; một agent khác tính lại độc lập để soát. Tôi đối chiếu các số chính trên dashboard với số kiểm, chốt câu hỏi phân tích, duyệt từng phiếu và kết quả, tự dựng trang 1 Power BI.
card_role: Data Analyst · dự án cá nhân
thumb: assets/img/rui-ro-tin-dung/the-danh-doi-duyet-no-xau.png
thumb_alt: Đường tỷ lệ nợ xấu theo mức duyệt, đánh dấu ngưỡng được đề xuất
skills: SQL | Power BI | Python
figures: 75%=Tỷ lệ duyệt đề xuất | 4,60%=Nợ xấu nhóm được duyệt | 8,11%=Nợ xấu khi duyệt tất cả
---

## Bài toán

Công ty tài chính tiêu dùng cần chọn tỷ lệ duyệt hồ sơ và tín hiệu rủi ro. Tôi đặt câu hỏi, giao việc cho AI và duyệt kết quả.

Dự án [Vay tín chấp số](du-an/vay-tin-chap-so/) thiết kế quy trình với ngưỡng giả định. Dự án này chọn ngưỡng từ dữ liệu.

Dữ liệu Home Credit Default Risk (Kaggle) gồm 307.511 hồ sơ, nợ xấu 8,07%. Khách ở nước ngoài, tiền theo đơn vị gốc. Định nghĩa nợ xấu khác nợ nhóm 3–5 ở Việt Nam.

## Cách làm

**1. Mô hình dữ liệu.** Nạp 8 bảng vào DuckDB, kiểm khoá, gộp thành một dòng mỗi hồ sơ.

**2. SQL.** 15 câu hỏi kinh doanh, dùng CTE và hàm cửa sổ (window function).

**3. Bảng điểm tín dụng (scorecard).** Hồi quy logistic. Tập kiểm tra: AUC 0,75, Gini 0,50, PSI dưới 0,01.

**4. Chọn ngưỡng.** Mô phỏng lợi nhuận ở 11 mức duyệt × 13 kịch bản (cơ sở: lãi 20%, chi phí vốn 8%, tổn thất khi vỡ nợ 75%, vận hành 2%).

**5. Power BI.** Dashboard có 3 trang. Tôi dựng trang 1, dùng AI hỗ trợ trang 2–3 và giao diện.

## Kết quả

- **Ngưỡng duyệt.** Duyệt khoảng 75% hồ sơ (điểm cắt 550): nợ xấu nhóm được duyệt giảm từ 8,11% xuống 4,60%, chặn 57% khách xấu.
- **Lợi nhuận mô phỏng.** Cao hơn khoảng 40% so với duyệt tất cả (2,64 tỷ so với 1,88 tỷ đơn vị tiền), có lãi ở 12/13 kịch bản. Có 18.040 khách tốt (21,3%) bị từ chối.
- **Tín hiệu hành vi.** Dùng trên 70% hạn mức thẻ: nợ xấu 15,59–18,95%, so với 5,61% ở khách có thẻ nhưng không dùng. Hơn nửa số hồ sơ trước bị từ chối: 15,93%, so với 7,07% ở khách chưa từng bị từ chối.
- **Kiểm chứng AI.** Tôi thiết kế quy trình: AI viết mã, agent khác tính lại độc lập (41/41 số khớp). Tôi đối chiếu các số chính trên dashboard với số kiểm. Nhật ký ghi 8 lỗi.

## Bằng chứng

![Power BI trang 1: 307.511 hồ sơ, nợ xấu 8,07%, cơ cấu loại vay, nợ xấu theo thu nhập.](assets/img/rui-ro-tin-dung/pbi-trang-1.png)
![Power BI trang 2: chín yếu tố rủi ro; cột cam là nhóm có nợ xấu cao hơn mức chung.](assets/img/rui-ro-tin-dung/pbi-trang-2.png)
![Power BI trang 3 ở mức duyệt 75%: nợ xấu nhóm được duyệt 4,60%, lợi nhuận mô phỏng.](assets/img/rui-ro-tin-dung/pbi-trang-3.png)
![Nợ xấu nhóm được duyệt tăng dần khi nới mức duyệt từ 40% lên 90%.](assets/img/rui-ro-tin-dung/danh-doi-duyet-no-xau.png)
:::xem-them
![Lợi nhuận mô phỏng theo mức duyệt, kịch bản cơ sở, đạt đỉnh ở mức 75%.](assets/img/rui-ro-tin-dung/loi-nhuan-co-so.png)
![Nợ xấu của phần hồ sơ duyệt thêm, so với mức hoà vốn giả định.](assets/img/rui-ro-tin-dung/ty-le-xau-bien.png)
![Tỷ lệ nợ xấu theo mức sử dụng thẻ trong 12 tháng.](assets/img/rui-ro-tin-dung/02-12-su-dung-the.png)
![Tỷ lệ nợ xấu theo tỷ trọng hồ sơ từng bị từ chối.](assets/img/rui-ro-tin-dung/02-11-tu-choi.png)
![Biểu đồ tỷ lệ nợ xấu thay đổi không đều giữa các nhóm.](assets/img/rui-ro-tin-dung/03-mau-hinh-khong-don-dieu.png)
:::

:::tai-xuong

### Nhật ký kiểm chứng

| Bước | Sai gì | Phát hiện bằng | Ảnh hưởng nếu không phát hiện |
| --- | --- | --- | --- |
| Phạm vi tệp | Người giao việc yêu cầu ghi một tệp ngoài phạm vi. | AI đối chiếu phiếu với danh sách tệp được phép. | Kết quả khó tìm hoặc vi phạm phạm vi tệp. |
| Chuẩn bị dữ liệu | AI dùng số thực để cộng và so tiền, làm kết quả lệch giữa các lần chạy. | Chạy lại toàn bộ và so dấu kiểm từng cột. | Tỷ lệ trả thiếu sai lệch, số huấn luyện có thể khác báo cáo. |
| Chia nhóm thu nhập | Người giao việc chỉ định NTILE, AI làm theo, tách hồ sơ cùng thu nhập. | Tính lại bằng pandas với hai thứ tự ngược nhau cho giá trị trùng. | Tỷ lệ nợ xấu theo nhóm đổi khi đổi thứ tự hồ sơ. |
| Xếp hạng yếu tố | AI gọi là top 10 khi chỉ xét 16 biến của hồ sơ hiện tại. | Tính chênh lệch cho các biến lịch sử bằng pandas. | Báo cáo bỏ sót yếu tố lịch sử thẻ và nơi làm việc. |
| Chọn tín hiệu | AI xếp theo IV, giữ tỷ lệ răng cưa và bỏ tín hiệu đơn điệu hữu ích. | Đọc bảng tỷ lệ theo nhóm và xem biểu đồ kỳ hạn vay. | Báo cáo có thể khuyến nghị theo mẫu hình không dùng được để ra chính sách. |
| Nhãn biểu đồ | AI ghi tên nhóm thay cho khoảng giá trị. | Mở từng ảnh để kiểm. | Người đọc không biết nhóm rủi ro là ai. |
| Báo cáo lãnh đạo | Người giao việc trừ số khách xấu được duyệt khi tính số khách tốt bị từ chối. | Đếm trực tiếp khách tốt dưới điểm cắt trên bảng điểm. | Báo cáo phóng đại cái giá của ngưỡng duyệt thêm 1.043 khách. |
| Bộ kiểm SQL | AI bỏ cột bộ kiểm cần đọc, rồi thêm cột giả qua lớp bọc. | Chạy thẳng lệnh kiểm gốc. | Lệnh trong hướng dẫn lỗi dù báo cáo ghi đã đạt. |

### Đoạn SQL mẫu

Tính và chia nhóm mức sử dụng thẻ như thế nào?

```sql
WITH theo_khach AS (
    SELECT SK_ID_CURR, avg(AMT_BALANCE / nullif(AMT_CREDIT_LIMIT_ACTUAL, 0)
                          ORDER BY SK_ID_PREV, MONTHS_BALANCE, AMT_BALANCE, AMT_CREDIT_LIMIT_ACTUAL)
               FILTER (WHERE MONTHS_BALANCE >= -12 AND AMT_CREDIT_LIMIT_ACTUAL > 0) AS ty_le
    FROM credit_card_balance
    GROUP BY SK_ID_CURR
), chia_nhom AS (
    SELECT CASE WHEN k.SK_ID_CURR IS NULL THEN 0 WHEN ty_le IS NULL THEN 1
                WHEN ty_le <= 0 THEN 2 WHEN ty_le <= 0.30 THEN 3 WHEN ty_le <= 0.70 THEN 4
                WHEN ty_le <= 1 THEN 5 ELSE 6 END AS thu_tu,
           TARGET, ty_le
    FROM application_train LEFT JOIN theo_khach AS k USING (SK_ID_CURR)
)
```

Tính và chia nhóm tỷ lệ hồ sơ bị từ chối như thế nào?

```sql
WITH theo_khach AS (
    SELECT SK_ID_CURR, count(*) FILTER (WHERE NAME_CONTRACT_STATUS = 'Refused') / count(*) AS ty_le
    FROM previous_application
    GROUP BY SK_ID_CURR
), chia_nhom AS (
    SELECT CASE WHEN ty_le IS NULL THEN 0 WHEN ty_le = 0 THEN 1 WHEN ty_le <= 0.25 THEN 2
                WHEN ty_le <= 0.50 THEN 3 ELSE 4 END AS thu_tu,
           TARGET
    FROM application_train LEFT JOIN theo_khach USING (SK_ID_CURR)
)
```

Chia nhóm thế nào để hồ sơ cùng thu nhập ở chung nhóm?

```sql
-- ...
nguong AS (
    SELECT quantile_cont(x, [0.2, 0.4, 0.6, 0.8]) AS phan_vi
-- ...
), chia_nhom AS (
    SELECT x, TARGET, phan_vi,
           CASE WHEN x IS NULL THEN 'NULL'
                WHEN x <= moc[1] THEN '1'
                WHEN x <= moc[2] THEN '2'
                WHEN x <= moc[3] THEN '3'
                WHEN x <= moc[4] THEN '4'
                ELSE (len(moc) + 1)::VARCHAR
           END AS nhom
    FROM gia_tri
    CROSS JOIN (SELECT phan_vi, list_sort(list_distinct(phan_vi)) AS moc FROM nguong)
)
-- ...
```

Mã nguồn để riêng tư, có thể trình bày khi phỏng vấn.

## Giới hạn và hướng học tiếp

- **Giới hạn.** Dữ liệu nước ngoài, chưa kiểm theo thời gian. Lợi nhuận là mô phỏng, kết quả là tương quan. Tôi đọc mã do AI viết và duyệt kết quả.
- **Bài học.** Tính lại theo cách khác giúp phát hiện lỗi. Ví dụ, câu top 10 chỉ xét 16/56 biến.
- **Sẽ làm khác.** Tách tập kiểm tra theo thời gian nếu dữ liệu có ngày nộp hồ sơ.
- **Cần học thêm.** Quy định phân loại nợ và dữ liệu CIC; kiểm định mô hình chấm điểm ở ngân hàng; DAX nâng cao.
