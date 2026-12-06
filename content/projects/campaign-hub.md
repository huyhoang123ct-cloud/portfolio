---
title: Campaign Hub
headline: Web app duyệt và theo dõi chiến dịch
slug: campaign-hub
order: 3
tag: Kiểm soát thay đổi
tag_style: default
role: Product Owner kiêm BA
org: UpBase
period: 09–12/2026
result: Đã sẵn sàng pilot với **4 brand** và đã bàn giao; **khoảng 120 thay đổi** đều qua bước duyệt, không mất dữ liệu.
cover: assets/img/campaign-hub/cover.svg
cover_alt: Các bước theo dõi chiến dịch từ đăng ký đến báo cáo
tools: Lark Docs | GitHub | Supabase (PostgreSQL) | Vercel | Claude Code, Codex
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Chiến dịch của nhiều brand được theo dõi trên nhiều bảng tính; trưởng nhóm không thấy chiến dịch nào đang trễ, ai có link là xem được hết.
- **Tôi làm:** Làm Product Owner kiêm BA: chuẩn hóa quy trình, viết đặc tả, chốt phạm vi, duyệt từng thay đổi trước khi đưa lên môi trường thật.
- **Kết quả:** App đã sẵn sàng pilot với 4 brand và đã bàn giao; khoảng 120 thay đổi đều qua bước duyệt, không có sự cố mất dữ liệu.

## Bài toán
Mỗi chiến dịch cho brand cần 4–5 đội cùng làm, đi từ đăng ký, duyệt, lập kế hoạch tới chạy và báo cáo. Trước dự án, luồng này nằm trên một bảng đăng ký cũ đã bị bỏ dùng và nhiều bảng tính, mỗi đội một kiểu.

Trưởng nhóm phải đọc báo cáo dài mới biết chiến dịch nào lệch kế hoạch, thường khi đã muộn. Ai có link là xem được hết.

## Cách tôi làm
**1. Chuẩn hóa trước khi số hóa.** Từ tài liệu quy trình và file mẫu của các đội, tôi viết BRD, SRS và tiêu chí nghiệm thu cho từng module, tổng cộng hơn 30 tài liệu nghiệp vụ, trưởng nhóm duyệt ở từng cổng. Quy trình chốt 7 giai đoạn; 13 loại chiến dịch gắn với thư viện 266 đầu việc, checklist tự sinh khi kick off.

**2. Duyệt và trả lại có kiểm soát.** Chỉ trưởng nhóm và người phụ trách được đưa chiến dịch lùi bước, mỗi lần một bước và bắt buộc ghi lý do. Chiến dịch đang chạy thì chỉ tạm hoãn hoặc hủy. Logic này giống luồng trả hồ sơ tín dụng: ai được trả, trả mấy bước, vì sao.

**3. Phân quyền 6 vai trò chặn ở database.** Ẩn nút thì dữ liệu vẫn đọc được qua đường khác, nên quyền được chặn ở tầng database và kiểm bằng ma trận vai trò × quyền. Chạy thử bằng tài khoản đúng vai, không dùng tài khoản quản trị.

**4. Kiểm soát thay đổi.** Tôi không viết code; agent AI viết theo phiếu việc tôi soạn, một agent viết, một agent khác soát. Mỗi thay đổi database có phương án hoàn tác, chạy thử trong giao dịch luôn hủy, tôi duyệt rồi mới áp. Đổi tốc độ lấy an toàn, vì lúc đầu môi trường thử và thật dùng chung database.

**5. Cắt phạm vi cho kịp.** MVP giữ checklist, duyệt và nhập số dạng bảng giống bảng tính. Bảng điều khiển tự động và dữ liệu bán hàng để sau pilot; trong lúc chờ phê duyệt dữ liệu, màn hình dựng bằng số giả.

## Kết quả và sản phẩm
- App chạy trên môi trường thật, đã sẵn sàng pilot với 4 brand; luồng từ đăng ký tới báo cáo chạy được trên app.
- Khoảng 120 thay đổi mã và gần 50 thay đổi database, tất cả qua cùng một bước duyệt; không có sự cố mất dữ liệu.
- Thử khôi phục bản sao lưu: mọi bảng khớp số dòng và nội dung với bản gốc.
- Đã bàn giao tài liệu rủi ro, kiến trúc, vận hành hằng ngày. Ảnh màn hình có dữ liệu nội bộ nên không đưa lên đây.

## Điều tôi học được
- Quy tắc cho agent phải viết thành văn bản; nhắc trong chat thì phiên sau quên.
- Tách người viết và người soát, kể cả khi cả hai là AI. Phần lớn lỗi quyền được bắt ở vòng soát độc lập.
- Hệ thống chạy được chưa chắc đã được dùng; khảo sát khóa luận của tôi cho thấy sự ủng hộ của trưởng nhóm quyết định việc dùng.
