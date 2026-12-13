---
title: Vận hành và dữ liệu
headline: Chuẩn hoá quy trình, đối soát số liệu và khảo sát
slug: van-hanh-du-lieu
order: 6
group: upbase
role: Chuẩn hoá quy trình, đối soát số liệu
org: UpBase, khoá luận
period: 09–12/2026
scope: Vận hành livestream tại UpBase; khảo sát cho khoá luận tốt nghiệp
result: Quy trình livestream v3.0 ban hành 10/2026 có bước đối soát cuối tháng giữa 6 bên.
tools: Lark Docs, Base | PostgreSQL (SQL chỉ đọc) | SPSS
downloads:
ai: Truy vấn chỉ đọc, nháp câu trả lời, mã bản tin và hình vẽ lại làm với sự hỗ trợ của công cụ AI. Tôi phân loại vấn đề, kiểm kết quả và đề xuất quy tắc.
card_role: Chuyển đổi số · Vận hành dữ liệu (UpBase, thực tập và thử việc)
thumb: assets/img/van-hanh-du-lieu/doi-soat-6-ben.png
thumb_alt: Sơ đồ các bên tham gia đối soát số giờ livestream và hai nhánh thanh toán
skills: Lark Docs, Base | PostgreSQL (SQL chỉ đọc) | SPSS
figures: 6=Bên đối soát cuối tháng | 3=Nguồn được đối chiếu bằng SQL | 123=Phiếu khảo sát hợp lệ
---

## Bài toán

Đối soát số giờ livestream chưa có mốc chung; số liệu giữa các hệ thống bị lệch.
Tôi viết lại quy trình, đối chiếu dữ liệu bằng SQL chỉ đọc và làm khảo sát cho khoá luận.

Công ty có phòng livestream ở Hà Nội và TP.HCM với hơn 100 cộng tác viên. Thương hiệu đặt số giờ livestream mỗi tháng. Sau mỗi phiên, công ty đối soát số giờ với thương hiệu để thu tiền và với cộng tác viên để trả công.

Tài liệu xếp lịch còn mô tả quy tắc cũ, và mỗi bên chốt số theo cách riêng.

## Cách làm

**1. Viết lại quy trình theo hệ thống đang chạy.** Chốt hiện trạng tại một ngày, rồi viết 5 quy trình con trong một mục lục chung. Thêm mốc nghiệm thu và đối soát cuối tháng giữa 6 bên; kế toán thống nhất trước khi ban hành.

**2. Đối chiếu 3 nguồn bằng SQL chỉ đọc.** So lịch, bảng báo cáo và số phiên từ sàn. Xác định nhóm lệch do báo cáo chỉ ghi ngược một lần hoặc phiên phát sinh chưa được ghi. Báo cáo tiến độ theo khu vực để quản lý biết cần nhắc nhóm nào.

**3. Phân loại phản hồi.** Chia phản hồi thành lỗi hệ thống, thiếu quy tắc và thao tác sai. Tôi viết các ngoại lệ như ca qua đêm thành đề xuất kèm bằng chứng.

**4. Tự động hoá bản tin.** Đối chiếu từng mục với bản làm tay; chỉ đưa vào các mục đã rõ định nghĩa.

**5. Khảo sát khoá luận.** Câu hỏi nghiên cứu: yếu tố nào ảnh hưởng tới ý định sử dụng hệ thống mới của nhân sự vận hành? Thu về 151 phiếu, lọc theo tiêu chí đặt trước còn 123 phiếu hợp lệ. Phân tích bằng SPSS (EFA, hồi quy bội) theo mô hình UTAUT. Mô hình có 4 nhân tố: kỳ vọng hiệu quả, kỳ vọng nỗ lực, ảnh hưởng xã hội, điều kiện thuận lợi.

## Kết quả

- **Quy trình.** Quy trình livestream v3.0 ban hành 10/2026, có bước đối soát cuối tháng giữa 6 bên. Bộ tài liệu đặt trong một mục lục chung.
- **Đối chiếu.** Truy vấn đối chiếu 3 nguồn và báo cáo tiến độ theo khu vực, dùng trong họp quản lý đầu tháng.
- **Bản tin.** Tạo bằng một lệnh, bỏ bước chép số tay.
- **Khảo sát.** Phân tích 123 phiếu hợp lệ. Trong 4 nhân tố, chỉ ảnh hưởng xã hội có ý nghĩa thống kê (Beta 0,431; p < 0,001). Mô hình giải thích 60,7% biến thiên ý định sử dụng.

## Bằng chứng

![Bảng nguồn dữ liệu, hướng đồng bộ và phần cần điền tay.](assets/img/van-hanh-du-lieu/nguon-va-dong-bo.png)
![Truy vấn chỉ đọc đối chiếu 3 nguồn, nhóm sai lệch theo khu vực.](assets/img/van-hanh-du-lieu/sql-doi-chieu.png)
![Mốc đối soát cuối tháng giữa 6 bên, đã thống nhất với kế toán.](assets/img/van-hanh-du-lieu/doi-soat-6-ben.png)
![Kiểm 4 nhân tố UTAUT bằng hồi quy bội; chỉ ảnh hưởng xã hội có ý nghĩa thống kê.](assets/img/van-hanh-du-lieu/khao-sat-utaut.png)
:::xem-them
![Mục lục chung gồm 5 quy trình con và 4 tài liệu ứng dụng.](assets/img/van-hanh-du-lieu/muc-luc-quy-trinh.png)
![Ma trận RACI và vòng duyệt của quy trình order tháng.](assets/img/van-hanh-du-lieu/raci-order-thang.png)
![Luật xếp lịch viết lại theo hệ thống đang chạy.](assets/img/van-hanh-du-lieu/luat-xep-lich.png)
:::

## Giới hạn và hướng học tiếp

- **Giới hạn.** Dữ liệu từ cùng một bảng hỏi có thể gây sai lệch.
- **Điều tôi học được.** Tài liệu phải khớp với hệ thống tại một ngày chốt. Ghi rõ bảng nguồn và hướng đồng bộ giúp giải thích số lệch.
- **Sẽ làm khác.** Kết hợp bảng hỏi với dữ liệu sử dụng thật của hệ thống để giảm sai lệch do một nguồn.
- **Cần học thêm.** SQL nâng cao và mô hình hoá dữ liệu.
