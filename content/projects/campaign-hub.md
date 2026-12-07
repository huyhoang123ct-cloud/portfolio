---
title: Campaign Hub
headline: Ứng dụng web duyệt và theo dõi chiến dịch
slug: campaign-hub
order: 4
group: upbase
tag: Kiểm soát thay đổi
tag_style: default
role: Product Owner kiêm BA
org: UpBase
period: 09–12/2026
scope: Từ chuẩn hoá quy trình đến sẵn sàng thí điểm và bàn giao
result: Sẵn sàng thí điểm với **4 thương hiệu** và đã bàn giao; **khoảng 120 thay đổi** đều qua bước duyệt, không có sự cố mất dữ liệu.
cover: assets/img/covers/campaign-hub.svg
cover_alt: Các bước theo dõi chiến dịch từ đăng ký đến báo cáo
tools: Lark Docs | GitHub | Supabase (PostgreSQL) | Vercel | Claude Code, Codex
downloads:
ai: Mã do agent AI (Claude Code, Codex) viết theo phiếu việc tôi soạn; một agent khác soát độc lập. Tôi chốt phạm vi, đặc tả và duyệt từng thay đổi trước khi áp.
---
## Tóm tắt
- **Bối cảnh.** Chiến dịch của nhiều thương hiệu được theo dõi trên nhiều bảng tính; trưởng nhóm khó thấy chiến dịch nào đang trễ, và ai có link đều xem được toàn bộ.
- **Vai trò.** Product Owner kiêm BA: chuẩn hoá quy trình, viết đặc tả, chốt phạm vi, duyệt từng thay đổi.
- **Kết quả.** Ứng dụng sẵn sàng thí điểm (pilot) với 4 thương hiệu và đã bàn giao; khoảng 120 thay đổi đều qua bước duyệt, không có sự cố mất dữ liệu.

## Bối cảnh
Mỗi chiến dịch cần 4–5 đội phối hợp từ đăng ký tới báo cáo. Quy trình nằm rải rác trên Base đăng ký cũ và nhiều bảng tính. Trưởng nhóm phải đọc báo cáo dài mới biết việc nào trễ.

:::truoc-sau
![Trước: Nhiều bảng tính rời; trưởng nhóm theo dõi việc trễ qua báo cáo dài.](assets/img/campaign-hub/truoc-bang-tinh.png)
![Sau: Một ứng dụng chung, phân quyền theo vai trò.](assets/img/campaign-hub/sau-mot-app.png)
:::

## Cách tiếp cận
**1. Chuẩn hoá quy trình.** Viết yêu cầu, đặc tả và tiêu chí nghiệm thu từ tài liệu và file mẫu của các đội; trưởng nhóm duyệt ở từng cổng. Quy trình có 7 giai đoạn, 13 loại chiến dịch và thư viện 266 đầu việc để tự sinh checklist khi khởi động (kick off) chiến dịch.

**2. Đặt luật duyệt và trả lại.** Trưởng nhóm và người phụ trách (PIC) được lùi từng bước, bắt buộc ghi lý do. Chiến dịch đang chạy chỉ được tạm hoãn hoặc huỷ.

**3. Kiểm quyền của 6 vai trò.** Yêu cầu chặn quyền ở tầng database; kiểm từng quyền đọc, thêm, sửa, xoá bằng tài khoản đúng vai.

**4. Kiểm soát thay đổi.** Mỗi thay đổi database có phương án hoàn tác và được thử trong giao dịch luôn huỷ. Vì môi trường thử và thật dùng chung database, mỗi lệnh đều được duyệt trước khi áp.

**5. Chốt phạm vi thí điểm.** Giữ checklist, luồng duyệt và nhập số dạng bảng. Bảng điều khiển tự động và dữ liệu bán hàng để sau thí điểm. Màn hình dùng số minh hoạ trong lúc chờ phê duyệt dữ liệu.

## Bằng chứng
![Luật trả lại: ai được lùi bước, lùi mấy bước và khi nào phải ghi lý do.](assets/img/campaign-hub/luong-duyet.png)
![Ma trận kiểm quyền: chạy bằng tài khoản đúng vai, so từng kết quả với kỳ vọng.](assets/img/campaign-hub/ma-tran-quyen.png)
![Quy trình kiểm soát thay đổi database: hoàn tác, soát độc lập, duyệt từng lệnh trước khi áp.](assets/img/campaign-hub/kiem-soat-thay-doi-db.png)
:::xem-them
![Lộ trình theo cổng duyệt; mỗi cổng có tiêu chí để qua.](assets/img/campaign-hub/lo-trinh-cong-duyet.png)
![Wireframe bảng theo dõi của trưởng nhóm cho giai đoạn sau thí điểm: so thực hiện với kế hoạch theo từng chỉ số.](assets/img/campaign-hub/wireframe-bang-lead.png)
![Cấu trúc bộ tài liệu: yêu cầu, đặc tả, phiếu việc, chạy thử và bàn giao.](assets/img/campaign-hub/bo-tai-lieu.png)
:::

## Kết quả
- **Ứng dụng.** Chạy trên môi trường thật, sẵn sàng thí điểm với 4 thương hiệu; luồng từ đăng ký tới báo cáo chạy được trên ứng dụng.
- **Thay đổi.** Khoảng 120 thay đổi mã và gần 50 thay đổi database, tất cả qua cùng một bước duyệt; không có sự cố mất dữ liệu.
- **Sao lưu.** Thử khôi phục bản sao lưu: mọi bảng khớp số dòng và nội dung với bản gốc.
- **Bàn giao.** Tài liệu rủi ro, kiến trúc và vận hành hằng ngày. Hình trên trang là bản vẽ lại, số minh hoạ; ảnh màn hình thật có dữ liệu nội bộ.

## Bài học và hướng học tiếp
- **Bài học.** Soát độc lập giúp phát hiện phần lớn lỗi phân quyền; quy tắc cần ghi vào phiếu việc để agent AI áp dụng nhất quán.
- **Sẽ làm khác.** Tách database thử và thật ngay từ đầu, thay vì bù bằng bước duyệt từng lệnh.
- **Cần học thêm.** Quy trình quản lý thay đổi và kiểm soát truy cập theo chuẩn áp dụng trong ngân hàng.
