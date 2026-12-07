---
title: Vận hành và dữ liệu
headline: Quy trình, đối soát, khảo sát
slug: van-hanh-du-lieu
order: 5
group: upbase
tag: Vận hành · Dữ liệu
tag_style: default
role: Chuẩn hóa quy trình, đối soát số liệu
org: UpBase, khoá luận
period: 09–12/2026
result: Quy trình livestream v3.0 ban hành 10/2026, **6 bên** cùng đối soát cuối tháng; SQL đối chiếu 3 nguồn; khảo sát **123 phiếu**.
cover: assets/img/covers/van-hanh-du-lieu.svg
cover_alt: Minh họa đối soát, đối chiếu SQL từ ba nguồn và khảo sát
tools: Lark Docs, Base | PostgreSQL (SQL chỉ đọc) | SPSS
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Đối soát livestream thiếu mốc chung, số liệu giữa các hệ thống bị lệch.
- **Tôi làm:** Viết lại quy trình, đối chiếu bằng SQL chỉ đọc, tự động hoá bản tin (có AI hỗ trợ) và làm khảo sát khoá luận.
- **Kết quả:** Quy trình v3.0 ban hành 10/2026 với bước đối soát cuối tháng giữa 6 bên; SQL đối chiếu 3 nguồn; khảo sát 123 phiếu hợp lệ.

## Bằng chứng
![Tôi xác định nguồn gốc, hướng đồng bộ và dữ liệu cần điền tay.](assets/img/van-hanh-du-lieu/nguon-va-dong-bo.png)
![Tôi dùng truy vấn chỉ đọc để đối chiếu 3 nguồn và nhóm sai lệch theo khu vực.](assets/img/van-hanh-du-lieu/sql-doi-chieu.png)
![Tôi đưa mốc đối soát giữa 6 bên vào quy trình và thống nhất với kế toán.](assets/img/van-hanh-du-lieu/doi-soat-6-ben.png)
![Tôi kiểm 4 nhân tố UTAUT bằng hồi quy bội; chỉ ảnh hưởng xã hội có ý nghĩa thống kê.](assets/img/van-hanh-du-lieu/khao-sat-utaut.png)
:::xem-them
![Mục lục gom 5 quy trình con và 4 tài liệu app.](assets/img/van-hanh-du-lieu/muc-luc-quy-trinh.png)
![RACI và vòng duyệt của quy trình order tháng.](assets/img/van-hanh-du-lieu/raci-order-thang.png)
![Luật xếp lịch tôi viết lại từ hệ thống đang chạy.](assets/img/van-hanh-du-lieu/luat-xep-lich.png)
:::

## Bài toán
Công ty có phòng livestream ở Hà Nội và TP.HCM với hơn 100 cộng tác viên. Brand đặt số giờ live mỗi tháng; sau phiên, số giờ phải được đối soát với brand để thu tiền và với cộng tác viên để trả công.

Tài liệu xếp lịch mô tả quy tắc cũ. Mỗi bên chốt số theo cách riêng.

## Cách tôi làm
**1. Viết lại quy trình theo hệ thống đang chạy.** Tôi chốt hiện trạng tại một ngày rồi viết 5 quy trình con trong một mục lục. Tôi thêm mốc nghiệm thu và đối soát cuối tháng giữa 6 bên, được kế toán thống nhất trước khi ban hành.

**2. Đối chiếu 3 nguồn bằng SQL chỉ đọc.** Tôi so lịch, bảng báo cáo và số phiên từ sàn. Tôi xác định nhóm lệch do báo cáo chỉ ghi ngược một lần hoặc phiên phát sinh chưa được ghi, rồi chỉ rõ dữ liệu nào tự đồng bộ, dữ liệu nào điền tay. Tôi báo cáo tiến độ theo khu vực để quản lý biết cần nhắc ai.

**3. Phân loại phản hồi.** Tôi chia phản hồi thành ba loại: lỗi hệ thống, thiếu quy tắc và thao tác sai. Ngoại lệ như ca qua đêm được viết thành đề xuất kèm bằng chứng.

**4. Tự động hoá bản tin (có AI hỗ trợ).** Tôi đối chiếu từng mục với bản làm tay và chỉ đưa vào các mục đã rõ định nghĩa.

**5. Khảo sát khóa luận.** Câu hỏi: điều gì khiến nhân sự vận hành chịu dùng một hệ thống mới? 151 phiếu thu về, lọc theo luật ghi trước còn 123 phiếu hợp lệ. Phân tích bằng SPSS (EFA, hồi quy bội) theo mô hình UTAUT với 4 nhân tố: kỳ vọng hiệu quả, kỳ vọng nỗ lực, ảnh hưởng xã hội, điều kiện thuận lợi.

## Kết quả và sản phẩm
- Quy trình livestream v3.0 ban hành 10/2026, bộ tài liệu đặt trong một mục lục chung.
- Truy vấn đối chiếu 3 nguồn và báo cáo tiến độ theo khu vực, dùng trong họp quản lý đầu tháng.
- Bản tin sáng tạo bằng một lệnh, bỏ bước chép số tay.
- Khảo sát: trong 4 nhân tố, chỉ ảnh hưởng xã hội có ý nghĩa thống kê (Beta 0,431, p < 0,001). Mô hình giải thích 60,7% biến thiên ý định dùng. Cùng một bảng hỏi có thể gây sai lệch.

## Điều tôi học được
- Tài liệu phải khớp hệ thống tại một ngày chốt.
- Bảng nguồn gốc và hướng đồng bộ giúp giải thích số lệch giữa các hệ thống.
- Quyền chỉ đọc đủ cho phần lớn việc BA và an toàn hơn cho hệ thống.
- Lãnh đạo có vai trò trong việc đưa hệ thống vào sử dụng.
