---
title: Vay tín chấp số
headline: Thiết kế lại luồng vay trên app ngân hàng
slug: vay-tin-chap-so
order: 1
tag: Ngân hàng · Dự án cá nhân
tag_style: bank
role: Business Analyst
period: 12/2026
org:
result: Bộ hồ sơ BA trọn vẹn: sơ đồ quy trình, **BRD 22 yêu cầu chức năng**, **15 user story** trên Jira, **30 test case** UAT.
cover: assets/img/vay-tin-chap-so/cover.png
cover_alt: Wireframe màn đề nghị vay chính thức
tools: BPMN 2.0 (draw.io) | Jira | Confluence | Word | Excel
downloads: BRD (Word)=files/vay-tin-chap-so/brd.docx | Deck (PowerPoint)=files/vay-tin-chap-so/deck.pptx
---
## Tóm tắt 30 giây
- **Bài toán:** Vay tín chấp trên app: khách chưa biết hạn mức khi bắt đầu điền hồ sơ, và chờ mà không biết hồ sơ đang ở đâu.
- **Tôi làm:** Dựng quy trình hiện tại từ nguồn công khai, thiết kế quy trình mới, viết BRD, backlog Jira, wireframe và bộ test.
- **Kết quả:** Bộ hồ sơ BA đầy đủ; mỗi yêu cầu truy được tới user story, test case và chỉ số đo. Chưa chạy kiểm thử thật.

## Bài toán
Tin tuyển BA ngân hàng yêu cầu phân tích yêu cầu, mô hình hóa quy trình, giám sát kiểm thử và làm Agile. Tôi chọn một quy trình đủ nhỏ để làm trọn cả bốn: vay tín chấp hoàn toàn trên app, từ lúc mở mục Vay đến lúc nhận tiền.

Luồng phía khách dựng từ hướng dẫn công khai về app MB và VPBank. Phần hậu trường (chấm điểm, thẩm định, tra CIC, giải ngân) là thiết kế của tôi cho một "Ngân hàng X" giả định.

## Cách tôi làm
**1. Quy trình hiện tại.** Không chụp app, không nộp hồ sơ thật: 13 bước lấy từ năm bài hướng dẫn công khai, bước nào nguồn không nêu thì ghi rõ. Tôi tìm ra 9 chỗ gây khó cho khách và ghi vì sao ngân hàng có thể đang giữ chúng, vì nhiều chỗ là kiểm soát rủi ro.

![Hành trình khách hàng hiện tại. Ô đỏ là chỗ gây khó cho khách.](assets/img/vay-tin-chap-so/hanh-trinh-hien-tai.png)

**2. Quy trình mới.** 9 thay đổi, vẽ bằng BPMN (ký hiệu chuẩn cho sơ đồ quy trình). Mỗi thay đổi ghi ngân hàng phải chịu gì; ví dụ hiện hạn mức sơ bộ sớm thì khách có thể hiểu nhầm là cam kết.

![Quy trình mới cấp 1, vẽ trên draw.io.](assets/img/vay-tin-chap-so/quy-trinh-moi.png)

**3. Yêu cầu và backlog.** BRD gồm 22 yêu cầu chức năng, 20 phi chức năng, 17 quy tắc nghiệp vụ và 15 chỉ số đo. Tôi chia thành 15 user story (yêu cầu viết từ góc nhìn người dùng, kèm tiêu chí nghiệm thu), nhập vào Jira và lập Sprint 1.

![Một user story trên Jira: tiêu chí nghiệm thu dạng Given–When–Then và dòng truy vết tới yêu cầu, quy tắc nghiệp vụ.](assets/img/vay-tin-chap-so/jira-story.png)

**4. Wireframe và kiểm thử.** Wireframe 8 màn bấm thử được, mỗi màn có trạng thái chờ và lỗi. 30 test case UAT (kiểm thử chấp nhận) phủ cả 15 story, gồm 13 luồng lỗi như sai OTP hay CIC không phản hồi.

![Màn thông tin (bước 3/4): dữ liệu điền sẵn có nút sửa, tách khỏi phần khách cần bổ sung; thông tin cá nhân được che.](assets/img/vay-tin-chap-so/wireframe-dong-y.png)

## Kết quả và sản phẩm
- Sơ đồ quy trình, BRD (Word và Confluence), backlog Jira, wireframe 8 màn, 30 test case, deck 10 slide.
- Giới hạn: quy trình hiện tại chỉ dựa trên nguồn công khai; các ngưỡng và mục tiêu chỉ số do tôi đặt; bộ test chưa chạy.
- AI (Claude, Codex) soạn nháp và dựng wireframe, deck theo đặc tả của tôi; tôi chốt phạm vi, các đánh đổi và duyệt từng sản phẩm.

![BRD trên Confluence, bản 1.2.](assets/img/vay-tin-chap-so/confluence-brd.png)

## Điều tôi học được
- Mỗi đề xuất cần một câu "ngân hàng phải chịu gì", nếu không nó chỉ là danh sách mong muốn.
- Với nguồn công khai, ghi rõ chỗ chưa biết cũng là kết quả: nó cho biết cần hỏi gì khi vào dự án thật.
- Số liệu giữa các tài liệu dễ lệch khi sửa, nên tôi đếm thẳng từ sơ đồ và dùng script sinh file để các bản luôn khớp.
