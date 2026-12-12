---
title: Rủi ro tín dụng tiêu dùng và ngưỡng duyệt vay
headline: Phân tích 307.511 hồ sơ vay công khai để chọn tỷ lệ duyệt cân bằng giữa tăng trưởng và nợ xấu
slug: rui-ro-tin-dung
order: 0
group: ngan-hang
tag: Phân tích dữ liệu · Dự án cá nhân
tag_style: bank
role: Data Analyst
period: 12/2026
scope: Dự án cá nhân trên dữ liệu công khai Home Credit (Kaggle), không phải dữ liệu Việt Nam; lợi nhuận là mô phỏng; chưa triển khai
result: Đề xuất duyệt **75%** hồ sơ: nợ xấu nhóm được duyệt **4,60%** so với 8,11% nếu duyệt tất cả, trên tập kiểm tra 92.221 hồ sơ.
cover: assets/img/covers/rui-ro-tin-dung.svg
cover_alt: Đường tỷ lệ nợ xấu theo mức duyệt, điểm đánh dấu ở mức duyệt 75%
tools: SQL (DuckDB) | Python (pandas, scikit-learn) | Power BI (DAX) | Mermaid
downloads: CV Data Analyst (PDF)=files/CV_GiapHuyHoang_DA.pdf
ai: AI (Claude Code, Codex) viết mã SQL, Python và dựng trang 2–3 dashboard theo phiếu việc; một agent khác tính lại độc lập để soát. Tôi tự tính lại các số chính bằng Excel, chốt câu hỏi phân tích, duyệt từng phiếu và kết quả, tự dựng trang 1 Power BI.
---
## Tóm tắt
- **Bối cảnh.** Công ty tài chính tiêu dùng cần biết nên duyệt bao nhiêu phần trăm hồ sơ vay và tín hiệu rủi ro nào đáng tin.
- **Vai trò.** Dự án cá nhân: đặt câu hỏi phân tích, giao việc cho AI agent, duyệt kết quả, chọn mức duyệt.
- **Kết quả.** Duyệt khoảng 75% hồ sơ (điểm cắt 550): nợ xấu nhóm được duyệt giảm từ 8,11% xuống 4,60%, chặn 57% khách xấu.

## Bối cảnh
Dự án nối tiếp [Vay tín chấp số](du-an/vay-tin-chap-so/): ở đó BA thiết kế quy trình vay và để ngưỡng duyệt là giả định; ở đây DA chọn ngưỡng từ dữ liệu.

Dữ liệu Home Credit Default Risk (Kaggle): 307.511 hồ sơ, nợ xấu 8,07%. Khách ở nước ngoài, tiền không phải VND; "nợ xấu" theo định nghĩa của Home Credit, khác nợ nhóm 3–5 ở Việt Nam.

## Cách tiếp cận
**1. Mô hình dữ liệu.** Nạp 8 bảng vào DuckDB, kiểm khoá, gộp thành một dòng mỗi hồ sơ.

**2. SQL.** 15 câu hỏi kinh doanh, dùng CTE và hàm cửa sổ (window function).

**3. Bảng điểm tín dụng (scorecard).** Hồi quy logistic. Tập kiểm tra: AUC 0,75, Gini 0,50, PSI dưới 0,01.

**4. Chọn ngưỡng.** Mô phỏng lợi nhuận ở 11 mức duyệt × 13 kịch bản (cơ sở: lãi 20%, chi phí vốn 8%, tổn thất khi vỡ nợ 75%, vận hành 2%).

**5. Power BI.** Dashboard 3 trang: tôi tự dựng trang 1; trang 2–3 và giao diện dựng cùng AI agent; tôi tự kiểm số.

## Bằng chứng
![Power BI trang 1: 307.511 hồ sơ, nợ xấu 8,07%, cơ cấu loại vay, nợ xấu theo thu nhập.](assets/img/rui-ro-tin-dung/pbi-trang-1.png)
![Power BI trang 2: chín yếu tố rủi ro; cột cam là nhóm có nợ xấu cao hơn mức chung.](assets/img/rui-ro-tin-dung/pbi-trang-2.png)
![Power BI trang 3 ở mức duyệt 75%: nợ xấu nhóm được duyệt 4,60%, lợi nhuận mô phỏng.](assets/img/rui-ro-tin-dung/pbi-trang-3.png)
![Nợ xấu nhóm được duyệt tăng dần khi nới mức duyệt từ 40% lên 90%.](assets/img/rui-ro-tin-dung/danh-doi-duyet-no-xau.png)
:::xem-them
![Lợi nhuận mô phỏng theo mức duyệt, kịch bản cơ sở, đạt đỉnh ở mức 75%.](assets/img/rui-ro-tin-dung/loi-nhuan-co-so.png)
![Nợ xấu của phần hồ sơ duyệt thêm, so với mức hoà vốn giả định.](assets/img/rui-ro-tin-dung/ty-le-xau-bien.png)
:::

## Kết quả
- **Ngưỡng đề xuất.** Lợi nhuận mô phỏng cao hơn khoảng 40% so với duyệt tất cả (2,64 tỷ so với 1,88 tỷ đơn vị tiền), có lãi ở 12/13 kịch bản. Cái giá: 18.040 khách tốt (21,3%) bị từ chối.
- **Tín hiệu hành vi.** Dùng trên 70% hạn mức thẻ: nợ xấu 15,59–18,95%, so với 5,61% ở khách có thẻ nhưng không dùng. Hơn nửa số hồ sơ trước bị từ chối: 15,93%, so với 7,07% ở khách chưa từng bị từ chối.
- **Kiểm chứng AI.** Thiết kế quy trình kiểm chứng: AI viết mã, một agent khác tính lại độc lập (41/41 số khớp), tôi tự tính lại các số chính bằng Excel; [nhật ký](https://github.com/huyhoang123ct-cloud/credit-risk-scorecard-home-credit/blob/main/docs/nhat-ky-kiem-chung-ai.md) ghi 8 lỗi thật.
- **Giới hạn.** Dữ liệu nước ngoài; chưa kiểm theo thời gian; lợi nhuận là mô phỏng; kết quả là tương quan. Mã do AI viết, tôi đọc hiểu và duyệt kết quả.

[Mã nguồn và báo cáo trên GitHub](https://github.com/huyhoang123ct-cloud/credit-risk-scorecard-home-credit).

## Bài học và hướng học tiếp
- **Bài học.** Tính lại theo cách khác tìm ra lỗi mà đọc lại mã không thấy, như câu "top 10" chỉ xét 16/56 biến.
- **Sẽ làm khác.** Tách tập kiểm tra theo thời gian nếu dữ liệu có ngày nộp hồ sơ.
- **Cần học thêm.** Quy định phân loại nợ và dữ liệu CIC; kiểm định mô hình chấm điểm ở ngân hàng; DAX nâng cao.
