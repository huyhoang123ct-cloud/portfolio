---
title: Campaign Hub
headline: Ứng dụng web duyệt và theo dõi chiến dịch
slug: campaign-hub
order: 5
group: upbase
role: Product Owner kiêm BA
org: UpBase
period: 09–12/2026
scope: Từ chuẩn hoá quy trình đến sẵn sàng thí điểm và bàn giao
result: Ứng dụng sẵn sàng thí điểm với 4 thương hiệu và đã bàn giao.
tools: Lark Docs | GitHub | Supabase (PostgreSQL) | Vercel
downloads:
ai: Mã ứng dụng làm với sự hỗ trợ của công cụ AI (Claude Code, Codex), theo phiếu việc tôi soạn và có một lượt soát độc lập. Tôi chốt phạm vi, đặc tả và duyệt từng thay đổi trước khi áp.
card_role: Product Owner kiêm BA · UpBase
thumb: assets/img/campaign-hub/sau-mot-app.png
thumb_alt: Bản vẽ ứng dụng chung theo dõi tiến độ, có quyền xem theo vai trò
skills: Lark Docs | GitHub | Supabase (PostgreSQL) | Kiểm soát thay đổi
figures: 4=Thương hiệu trong phạm vi thí điểm | khoảng 120=Thay đổi mã qua bước duyệt | gần 50=Thay đổi cơ sở dữ liệu qua bước duyệt
---

## Bài toán

Mỗi chiến dịch cần 4–5 đội phối hợp từ đăng ký tới báo cáo. Quy trình nằm rải rác trên Base đăng ký cũ và nhiều bảng tính. Trưởng nhóm phải đọc báo cáo dài mới biết việc nào trễ. Ai có liên kết đều xem được toàn bộ.

Tôi làm Product Owner kiêm BA: chuẩn hoá quy trình, viết đặc tả, chốt phạm vi và duyệt từng thay đổi.

## Cách làm

**1. Chuẩn hoá quy trình.** Viết yêu cầu, đặc tả và tiêu chí nghiệm thu từ tài liệu và file mẫu của các đội; trưởng nhóm duyệt ở từng cổng. Quy trình có 7 giai đoạn, 13 loại chiến dịch và thư viện 266 đầu việc để tự sinh checklist khi khởi động (kick off) chiến dịch.

**2. Đặt luật duyệt và trả lại.** Trưởng nhóm và người phụ trách (PIC) được lùi từng bước, bắt buộc ghi lý do. Chiến dịch đang chạy chỉ được tạm hoãn hoặc huỷ.

**3. Kiểm thử quyền của 6 vai trò.** Thiết kế yêu cầu chặn quyền ở tầng database; kiểm thử từng quyền đọc, thêm, sửa, xoá bằng tài khoản đúng vai.

**4. Kiểm soát thay đổi.** Mỗi thay đổi database có phương án hoàn tác và được thử trong giao dịch luôn huỷ. Vì môi trường thử và thật dùng chung database, tôi duyệt từng lệnh trước khi áp.

**5. Chốt phạm vi thí điểm.** Giữ checklist, luồng duyệt và nhập số dạng bảng. Bảng điều khiển tự động và dữ liệu bán hàng để sau thí điểm. Màn hình dùng số minh hoạ trong lúc chờ phê duyệt dữ liệu.

## Kết quả

- **Ứng dụng.** Chạy trên môi trường thật, sẵn sàng thí điểm với 4 thương hiệu; luồng từ đăng ký tới báo cáo chạy được trên ứng dụng.
- **Checklist.** Thư viện 266 đầu việc đã chuẩn hoá giúp tự sinh checklist khi khởi động chiến dịch.
- **Thay đổi.** Khoảng 120 thay đổi mã và gần 50 thay đổi database, tất cả qua cùng một bước duyệt; không có sự cố mất dữ liệu.
- **Sao lưu.** Thử khôi phục bản sao lưu: mọi bảng khớp số dòng và nội dung với bản gốc.
- **Bàn giao.** Tài liệu rủi ro, cấu trúc hệ thống và vận hành hằng ngày.

## Bằng chứng

:::truoc-sau
![Trước: Nhiều bảng tính rời; trưởng nhóm theo dõi việc trễ qua báo cáo dài.](assets/img/campaign-hub/truoc-bang-tinh.png)
![Sau: Một ứng dụng chung, phân quyền theo vai trò.](assets/img/campaign-hub/sau-mot-app.png)
:::

![Luật trả lại: ai được lùi bước, lùi mấy bước và khi nào phải ghi lý do.](assets/img/campaign-hub/luong-duyet.png)
![Ma trận kiểm quyền: chạy bằng tài khoản đúng vai, so từng kết quả với kỳ vọng.](assets/img/campaign-hub/ma-tran-quyen.png)
:::xem-them
![Quy trình kiểm soát thay đổi database: hoàn tác, soát độc lập, duyệt từng lệnh trước khi áp.](assets/img/campaign-hub/kiem-soat-thay-doi-db.png)
![Lộ trình theo cổng duyệt; mỗi cổng có tiêu chí để qua.](assets/img/campaign-hub/lo-trinh-cong-duyet.png)
![Wireframe bảng theo dõi của trưởng nhóm cho giai đoạn sau thí điểm: so thực hiện với kế hoạch theo từng chỉ số.](assets/img/campaign-hub/wireframe-bang-lead.png)
![Cấu trúc bộ tài liệu: yêu cầu, đặc tả, phiếu việc, chạy thử và bàn giao.](assets/img/campaign-hub/bo-tai-lieu.png)
:::

## Giới hạn và hướng học tiếp

- **Bằng chứng.** Hình trên trang là bản vẽ lại, số minh hoạ; ảnh màn hình thật có dữ liệu nội bộ.
- **Điều tôi học được.** Soát độc lập tìm ra phần lớn lỗi phân quyền. Quy tắc nào cũng cần ghi vào phiếu việc thì mới được áp dụng nhất quán.
- **Sẽ làm khác.** Tách database thử và thật ngay từ đầu, thay vì bù bằng bước duyệt từng lệnh.
- **Cần học thêm.** Quản lý môi trường thử và thật; kiểm thử tự động cơ bản.
