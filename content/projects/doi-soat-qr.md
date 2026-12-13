---
title: Thu tiền bằng QR động và tự động đối soát
headline: Phân tích nghiệp vụ thu tiền qua kết nối ngân hàng cho doanh nghiệp vừa và nhỏ
slug: doi-soat-qr
order: 1
group: ngan-hang
role: Business Analyst
period: 12/2026
scope: Dự án cá nhân; phần mềm kế toán, Hub kết nối ngân hàng và dữ liệu đều là giả định; chưa triển khai thực tế
result: SQL khớp tự động 187/242 giao dịch (77,3%) trên dữ liệu giả lập.
tools: BPMN 2.0 (bpmn.io) | PlantUML | OpenAPI 3 | Postman | dbdiagram (DBML) | SQL (SQLite) | Excel | Word | Jira | Confluence
downloads: BRS (Word)=files/doi-soat-qr/brs.docx | Bảng quy tắc khớp (Excel)=files/doi-soat-qr/quy-tac-khop.xlsx | OpenAPI (YAML)=files/doi-soat-qr/openapi.yaml | Postman collection (JSON)=files/doi-soat-qr/doi-soat-qr.postman_collection.json | Test case UAT (Excel)=files/doi-soat-qr/uat-test-cases.xlsx | Bản mẫu màn hình=files/doi-soat-qr/man-hinh/index.html
ai: Dữ liệu mẫu, truy vấn SQL, đặc tả API, sơ đồ và bản mẫu màn hình làm với sự hỗ trợ của công cụ AI. Tôi chọn đề tài, duyệt quy tắc khớp và ngưỡng gợi ý, rồi kiểm chéo kết quả.
card_role: Business Analyst · dự án cá nhân
thumb: assets/img/doi-soat-qr/man-2-hang-cho.png
thumb_alt: Màn hàng chờ giao dịch ngoại lệ có lý do và độ tin cậy của gợi ý khớp
skills: BPMN | OpenAPI | Postman | SQL (SQLite)
figures: 77,3%=Giao dịch giả lập khớp tự động | 55=Giao dịch vào hàng chờ ngoại lệ | 38=Test case UAT
---

## Bài toán

Doanh nghiệp vừa và nhỏ nhận chuyển khoản trả hoá đơn, rồi kế toán tải sao kê và dò từng dòng với sổ công nợ.
Đây là dự án cá nhân. Tôi viết BRS (tài liệu yêu cầu nghiệp vụ), quy tắc khớp, đặc tả API, backlog và kịch bản UAT (kiểm thử chấp nhận người dùng).

Đề tài giả định phần mềm kế toán nhận thông báo biến động số dư (webhook) từ "Hub kết nối ngân hàng". Phần mềm tự khớp giao dịch với hoá đơn, lập chứng từ thu và đưa giao dịch không khớp vào hàng chờ. Dữ liệu là giả lập; phân tích thị trường chỉ dùng tài liệu công khai.

## Cách làm

**1. Xem thị trường.** So sánh 4 nhóm giải pháp, đề xuất 5 cải tiến kèm đánh đổi.

**2. Chốt bộ mã chung.** Một file đặc tả giữ trạng thái, 9 trường hợp khớp, 4 mã ngoại lệ và 14 mã lỗi API cho mọi tài liệu.

**3. Vẽ quy trình.** Bốn sơ đồ BPMN (ký hiệu chuẩn cho sơ đồ quy trình), hợp lệ theo lược đồ BPMN 2.0.


**4. Đặc tả tích hợp.** Sơ đồ tuần tự có webhook gửi lại và khoá idempotency (để một giao dịch chỉ ghi sổ một lần). OpenAPI 3 gồm 5 API, chữ ký HMAC; Postman đạt 96/96 kiểm tra trên máy chủ giả lập.

**5. Kiểm quy tắc bằng SQL.** Sinh 200 hoá đơn và 250 sự kiện webhook phủ đủ 9 trường hợp, từ trả thiếu, trả thừa đến hoàn tiền.

**6. Thử gợi ý khớp bằng AI.** Chấm điểm 30 giao dịch sai cú pháp; chọn ngưỡng 0,9 vì không có gợi ý sai, ca còn lại chuyển người duyệt.

## Kết quả

- **Khớp tự động.** Trên 242 giao dịch giả lập, quy tắc khớp tự động 187 giao dịch (77,3%); 55 giao dịch vào hàng chờ ngoại lệ.
- **Tài liệu.** BRS gồm 24 yêu cầu (17 chức năng và 7 phi chức năng), 8 quy tắc nghiệp vụ và ma trận truy vết tới story, test case.
- **Backlog và UAT.** 4 epic, 18 user story trên Jira; 38 test case UAT phủ mọi story và trường hợp khớp.
- **Kiểm chứng.** SQL phân loại đúng 242/242 giao dịch giả lập theo bảng quy tắc.

## Bằng chứng

![Sơ đồ BPMN luồng mới: tạo QR động, nhận webhook, kiểm trùng, khớp và lập chứng từ.](assets/img/doi-soat-qr/to-be-cap-1.png)
![Sơ đồ tuần tự: chữ ký webhook, gửi lại, chống trùng và đối chiếu cuối ngày.](assets/img/doi-soat-qr/tuan-tu.png)
![Màn hàng chờ ngoại lệ: mã lý do, tuổi tồn theo giờ, gợi ý AI kèm độ tin cậy.](assets/img/doi-soat-qr/man-2-hang-cho.png)
![Kết quả SQL trên dữ liệu giả lập: khớp tự động 187/242 giao dịch (77,3%).](assets/img/doi-soat-qr/ket-qua-sql.png)
:::xem-them
![Bảng ngưỡng gợi ý khớp bằng AI: ngưỡng 0,9 cho 13 gợi ý đúng, 0 gợi ý sai.](assets/img/doi-soat-qr/nguong-ai.png)
![BPMN xử lý ngoại lệ, có bước kế toán trưởng duyệt.](assets/img/doi-soat-qr/to-be-cap-2-ngoai-le.png)
![BPMN quy trình hiện tại: dò sao kê thủ công.](assets/img/doi-soat-qr/as-is-cap-1.png)
![ERD 12 bảng dữ liệu.](assets/img/doi-soat-qr/erd.png)
![Màn khớp thủ công có gợi ý AI.](assets/img/doi-soat-qr/man-3-khop-thu-cong.png)
![Màn báo cáo đối soát, dữ liệu giả lập.](assets/img/doi-soat-qr/man-4-bao-cao.png)
![Backlog trên Jira cá nhân của dự án.](assets/img/doi-soat-qr/jira-backlog.png)
![Bảng sprint trên Jira cá nhân.](assets/img/doi-soat-qr/jira-board.png)
![Trang BRS trên Confluence cá nhân.](assets/img/doi-soat-qr/confluence-brs.png)
:::

## Giới hạn và hướng học tiếp

- **Giới hạn.** Dữ liệu tự sinh nên tỷ lệ khớp chỉ minh hoạ cách đo; một số điểm pháp lý cần kiểm lại. Chưa chạy trên hệ thống thật.
- **Điều tôi học được.** Chốt bộ mã trạng thái và mã lỗi trước khi viết giúp BRS, API, SQL và test case không lệch nhau.
- **Sẽ làm khác.** Hỏi người làm kế toán công nợ cách họ dò sao kê trước khi vẽ quy trình hiện tại.
- **Cần học thêm.** Bảo mật API và webhook; chuẩn QR và thanh toán liên ngân hàng tại Việt Nam; kế toán công nợ và chứng từ điện tử; ISO 20022.
