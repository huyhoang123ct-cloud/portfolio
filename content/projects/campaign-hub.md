---
title: Campaign Hub
headline: Web app duyệt và theo dõi chiến dịch
slug: campaign-hub
order: 4
group: upbase
tag: Kiểm soát thay đổi
tag_style: default
role: Product Owner kiêm BA
org: UpBase
period: 09–12/2026
result: Đã sẵn sàng pilot với **4 brand** và đã bàn giao; **khoảng 120 thay đổi** đều qua bước duyệt, không mất dữ liệu.
cover: assets/img/covers/campaign-hub.svg
cover_alt: Các bước theo dõi chiến dịch từ đăng ký đến báo cáo
tools: Lark Docs | GitHub | Supabase (PostgreSQL) | Vercel | Claude Code, Codex
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Chiến dịch của nhiều brand được theo dõi trên nhiều bảng tính; trưởng nhóm không thấy chiến dịch nào đang trễ, ai có link là xem được hết.
- **Tôi làm:** Làm Product Owner kiêm BA: chuẩn hóa quy trình, viết đặc tả, chốt phạm vi, duyệt từng thay đổi trước khi đưa lên môi trường thật.
- **Kết quả:** App đã sẵn sàng pilot với 4 brand và đã bàn giao; khoảng 120 thay đổi đều qua bước duyệt, không có sự cố mất dữ liệu.

## Bằng chứng
![Tôi đặt luật trả lại: ai được lùi, lùi mấy bước và khi nào phải ghi lý do.](assets/img/campaign-hub/luong-duyet.png)
![Tôi kiểm quyền bằng tài khoản đúng vai và so từng kết quả với kỳ vọng.](assets/img/campaign-hub/ma-tran-quyen.png)
![Tôi yêu cầu phương án hoàn tác, soát độc lập và duyệt từng lệnh trước khi áp.](assets/img/campaign-hub/kiem-soat-thay-doi-db.png)
:::xem-them
![Tôi chia dự án theo cổng duyệt; mỗi cổng có tiêu chí qua cổng.](assets/img/campaign-hub/lo-trinh-cong-duyet.png)
![Wireframe bảng theo dõi của Lead cho giai đoạn sau pilot: so thực hiện với kế hoạch theo từng chỉ số.](assets/img/campaign-hub/wireframe-bang-lead.png)
![Tôi tổ chức tài liệu từ yêu cầu, đặc tả và phiếu việc đến chạy thử và bàn giao.](assets/img/campaign-hub/bo-tai-lieu.png)
:::

## Bài toán
Mỗi chiến dịch cần 4–5 đội phối hợp từ đăng ký tới báo cáo. Quy trình nằm rải rác trên Base đăng ký cũ và nhiều bảng tính. Trưởng nhóm phải đọc báo cáo dài mới thấy việc trễ.

:::truoc-sau
![Tôi rà các bảng tính rời và cách trưởng nhóm theo dõi việc trễ.](assets/img/campaign-hub/truoc-bang-tinh.png)
![Tôi gom luồng theo dõi về một ứng dụng có phân quyền theo vai.](assets/img/campaign-hub/sau-mot-app.png)
:::

## Cách tôi làm
**1. Chuẩn hóa quy trình.** Tôi viết yêu cầu, đặc tả và tiêu chí nghiệm thu từ tài liệu và file mẫu của các đội. Trưởng nhóm duyệt ở từng cổng. Quy trình có 7 giai đoạn, 13 loại chiến dịch và thư viện 266 đầu việc để tự sinh checklist khi kick off.

**2. Đặt luật duyệt và trả lại.** Trưởng nhóm và người phụ trách được lùi từng bước, bắt buộc ghi lý do. Chiến dịch đang chạy chỉ được tạm hoãn hoặc huỷ.

**3. Kiểm quyền của 6 vai trò.** Tôi đặt yêu cầu chặn quyền ở database và kiểm từng quyền đọc, thêm, sửa, xoá bằng tài khoản đúng vai.

**4. Kiểm soát thay đổi.** Một agent viết theo phiếu tôi soạn, agent khác soát. Mỗi thay đổi database có phương án hoàn tác và được thử trong giao dịch luôn huỷ. Tôi duyệt từng lệnh trước khi áp vì môi trường thử và thật dùng chung database.

**5. Chốt phạm vi pilot.** Tôi giữ checklist, duyệt và nhập số dạng bảng. Bảng điều khiển tự động và dữ liệu bán hàng để sau pilot. Màn hình dùng số giả trong lúc chờ phê duyệt dữ liệu.

## Kết quả và sản phẩm
- App chạy trên môi trường thật, đã sẵn sàng pilot với 4 brand; luồng từ đăng ký tới báo cáo chạy được trên app.
- Khoảng 120 thay đổi mã và gần 50 thay đổi database, tất cả qua cùng một bước duyệt; không có sự cố mất dữ liệu.
- Thử khôi phục bản sao lưu: mọi bảng khớp số dòng và nội dung với bản gốc.
- Đã bàn giao tài liệu rủi ro, kiến trúc, vận hành hằng ngày. Hình trên trang là bản vẽ lại, số minh hoạ; ảnh màn hình thật có dữ liệu nội bộ.

## Điều tôi học được
- Viết quy tắc vào phiếu việc để agent dùng được ở mỗi phiên.
- Soát độc lập giúp phát hiện phần lớn lỗi quyền.
- Khảo sát khoá luận cho thấy ảnh hưởng xã hội liên quan đến ý định sử dụng hệ thống.
