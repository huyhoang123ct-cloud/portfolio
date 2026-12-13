---
title: Vay tín chấp số
headline: Phân tích và đề xuất luồng vay tín chấp trên app ngân hàng
slug: vay-tin-chap-so
order: 2
group: ngan-hang
role: Business Analyst
period: 12/2026
scope: Dự án cá nhân; luồng phía khách từ nguồn công khai, phần xử lý nội bộ là giả định
org:
result: Bộ đặc tả gồm BRD với 22 yêu cầu chức năng, 15 user story trên Jira và 30 test case UAT.
tools: BPMN 2.0 (bpmn.io) | draw.io | Jira | Confluence | Word | Excel
downloads: BRD (Word)=files/vay-tin-chap-so/brd.docx | Deck (PowerPoint)=files/vay-tin-chap-so/deck.pptx
ai: Nháp tài liệu, wireframe và deck làm với sự hỗ trợ của công cụ AI. Tôi chốt phạm vi, các đánh đổi và duyệt từng sản phẩm.
card_role: Business Analyst · dự án cá nhân
thumb: assets/img/vay-tin-chap-so/bpmn-l1-moi.png
thumb_alt: Sơ đồ BPMN luồng vay đề xuất với các thay đổi được đánh dấu
skills: BPMN | Jira | Confluence
figures: 22=Yêu cầu chức năng trong BRD | 15=User story trên Jira | 30=Test case UAT
---

## Bài toán

Bài tập rèn luyện kỹ năng BA trên quy trình vay tín chấp hoàn toàn trên app, từ lúc mở mục Vay đến lúc nhận tiền.
Đây là dự án cá nhân. Tôi phân tích quy trình, viết BRD, backlog Jira, wireframe và bộ test.

Dự án luyện bốn kỹ năng thường gặp trong tin tuyển BA ngân hàng: phân tích yêu cầu, mô hình hoá quy trình, kiểm thử và Agile.

Tôi dựng luồng phía khách từ hướng dẫn công khai về app MB và VPBank, theo góc nhìn khách hàng, không có dữ liệu nội bộ. Với một "Ngân hàng X" giả định, tôi vẽ các bước xử lý phía sau: chấm điểm, thẩm định, tra CIC và giải ngân. CIC là Trung tâm Thông tin tín dụng quốc gia.

## Cách làm

**1. Quy trình hiện tại.** Dựng 13 bước từ năm bài hướng dẫn công khai; bước nào nguồn không nêu thì ghi rõ. Xác định 9 điểm có thể cải thiện từ góc nhìn khách hàng. Mỗi điểm kèm lý do ngân hàng có thể đang duy trì cách làm hiện tại, vì nhiều điểm là bước kiểm soát rủi ro.

**2. Quy trình đề xuất.** 9 thay đổi, vẽ bằng BPMN 2.0 (ký hiệu chuẩn cho sơ đồ quy trình). Mỗi thay đổi ghi rõ điều ngân hàng phải đánh đổi. Ví dụ: hiện hạn mức sơ bộ sớm thì khách có thể hiểu nhầm là cam kết cho vay.

**3. Yêu cầu và backlog.** BRD (tài liệu yêu cầu nghiệp vụ) gồm 22 yêu cầu chức năng, 20 phi chức năng, 17 quy tắc nghiệp vụ và 15 chỉ số đo. Tôi chia yêu cầu thành 15 user story (yêu cầu viết từ góc nhìn người dùng, kèm tiêu chí nghiệm thu). Tôi nhập các story vào Jira và lập Sprint 1.

**4. Wireframe và kiểm thử.** Wireframe 8 màn bấm thử được, mỗi màn có trạng thái chờ và lỗi. 30 test case UAT (kiểm thử chấp nhận người dùng) phủ cả 15 story, gồm 13 luồng lỗi như sai OTP hay CIC không phản hồi.

## Kết quả

- **Sản phẩm.** Sơ đồ quy trình, BRD (Word và Confluence), backlog Jira, wireframe 8 màn, 30 test case, deck 10 slide.
- **Truy vết.** Mỗi yêu cầu truy được tới user story, test case và chỉ số đo.

## Bằng chứng

:::truoc-sau
![Trước: BPMN cấp 1 quy trình hiện tại; phần giả định vẽ nét đứt.](assets/img/vay-tin-chap-so/bpmn-l1-hien-tai.png)
![Sau: BPMN cấp 1 quy trình đề xuất; nhãn số đánh dấu 9 thay đổi.](assets/img/vay-tin-chap-so/bpmn-l1-moi.png)
:::

:::truoc-sau
![Trước: Hành trình khách hàng hiện tại; số đỏ là điểm khách dễ bị vướng.](assets/img/vay-tin-chap-so/hanh-trinh-hien-tai.png)
![Sau: Hành trình khách hàng đề xuất; số vàng là thay đổi.](assets/img/vay-tin-chap-so/hanh-trinh-moi.png)
:::
:::xem-them
![BPMN cấp 2 bước thẩm định: tra CIC và mốc báo trễ hạn.](assets/img/vay-tin-chap-so/bpmn-l2-tham-dinh.png)
![BPMN cấp 2 bước giải ngân.](assets/img/vay-tin-chap-so/bpmn-l2-giai-ngan.png)
![User story trên Jira, kèm tiêu chí nghiệm thu.](assets/img/vay-tin-chap-so/jira-story.png)
![Đặc tả màn thông tin: phần có sẵn và phần khách bổ sung.](assets/img/vay-tin-chap-so/wireframe-dong-y.png)
![Danh sách yêu cầu trong BRD bản 1.2 trên Confluence.](assets/img/vay-tin-chap-so/confluence-brd.png)
:::

## Giới hạn và hướng học tiếp

- **Giới hạn.** Quy trình hiện tại chỉ dựa trên nguồn công khai. Ngưỡng và mục tiêu chỉ số là giả định. Ở dự án [Rủi ro tín dụng](du-an/rui-ro-tin-dung/), tôi chọn ngưỡng từ dữ liệu. Tôi chưa chạy bộ test.
- **Điều tôi học được.** Mỗi đề xuất cần kèm điều ngân hàng phải đánh đổi; nhờ đó người duyệt cân nhắc được cả lợi ích và rủi ro.
- **Bài học.** Khi chỉ có nguồn công khai, các điểm chưa biết cần được ghi lại; chúng thành danh sách câu hỏi cho dự án thật.
- **Sẽ làm khác.** Hỏi một số người đã vay qua app trước khi chốt các điểm có thể cải thiện.
- **Cần học thêm.** Quy định hiện hành về cho vay tiêu dùng và eKYC; đo hành trình khách bằng dữ liệu thật (tỉ lệ rớt theo bước).
