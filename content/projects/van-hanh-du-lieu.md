---
title: Vận hành và dữ liệu
headline: Quy trình, đối soát, khảo sát
slug: van-hanh-du-lieu
order: 4
tag: Vận hành · Dữ liệu
tag_style: default
role: Chuẩn hóa quy trình, đối soát số liệu
org: UpBase, khoá luận
period: 09–12/2026
result: Quy trình livestream v3.0 ban hành 10/2026, **6 bên** cùng đối soát cuối tháng; SQL đối chiếu 3 nguồn; khảo sát **123 phiếu**.
cover: assets/img/van-hanh-du-lieu/cover.svg
cover_alt: Minh họa đối soát, đối chiếu SQL từ ba nguồn và khảo sát
tools: Lark Docs, Base | PostgreSQL (SQL chỉ đọc) | Python | SPSS
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Lịch livestream và số liệu đối soát giữa nhiều bên không có mốc chung; số trên các hệ thống lệch nhau mà không ai biết vì sao.
- **Tôi làm:** Viết lại quy trình theo hệ thống đang chạy, truy vấn SQL chỉ đọc để đối chiếu số, tự động hóa bản tin sáng, và làm khảo sát khóa luận.
- **Kết quả:** Quy trình v3.0 ban hành 10/2026 với bước đối soát cuối tháng giữa 6 bên; SQL đối chiếu 3 nguồn; khảo sát 123 phiếu hợp lệ.

## Bài toán
Công ty có phòng livestream ở Hà Nội và TP.HCM với hơn 100 cộng tác viên. Brand đặt số giờ live mỗi tháng; sau phiên, số giờ phải được đối soát với brand để thu tiền và với cộng tác viên để trả công.

Hệ thống xếp lịch đã chạy, nhưng tài liệu mô tả logic cũ, chưa có bước đối soát nên mỗi bên chốt số một kiểu, và số giữa các hệ thống lệch nhau.

## Cách tôi làm
**1. Viết lại quy trình từ logic đang chạy.** Tôi đọc thẳng logic trên hệ thống tại một ngày chốt rồi viết lại thành 5 quy trình con và một mục lục, mỗi bên chỉ đọc phần của mình. Quy trình có mốc cố định trong tháng, thêm bước nghiệm thu – đối soát cuối tháng giữa 6 bên (brand, account, tăng trưởng, quản lý live, kế toán, cộng tác viên), được kế toán thống nhất trước khi ban hành.

**2. Đối chiếu số bằng SQL chỉ đọc.** Tôi viết truy vấn PostgreSQL bằng tài khoản chỉ đọc, đối chiếu 3 nguồn: hệ thống xếp lịch, bảng báo cáo và số phiên từ sàn. Kết quả chỉ ra các nhóm nguyên nhân lệch, như dữ liệu chỉ ghi ngược một lần hay phiên phát sinh không được ghi, từ đó tách phần hệ thống tự đồng bộ và phần phải điền tay. Báo cáo tiến độ chia theo khu vực để quản lý biết cần nhắc ai.

**3. Phân loại phản hồi.** Câu hỏi từ đội live được xếp vào ba loại: lỗi hệ thống, quy tắc chưa có, thao tác sai. Ngoại lệ như ca qua đêm được viết thành đề xuất quy tắc kèm bằng chứng.

**4. Tự động hóa bản tin sáng.** Script tạo bản tin vận hành hằng ngày, đối chiếu từng mục với bản làm tay trước khi dùng; mục chưa rõ định nghĩa thì chưa đưa vào.

**5. Khảo sát khóa luận.** Câu hỏi: điều gì khiến nhân sự vận hành chịu dùng một hệ thống mới? 151 phiếu thu về, lọc theo luật ghi trước còn 123 phiếu hợp lệ. Phân tích bằng SPSS (EFA, hồi quy bội) theo mô hình UTAUT.

## Kết quả và sản phẩm
- Quy trình livestream v3.0 ban hành 10/2026, bộ tài liệu đặt trong một mục lục chung.
- Truy vấn đối chiếu 3 nguồn và báo cáo tiến độ theo khu vực, dùng trong họp quản lý đầu tháng.
- Bản tin sáng tạo bằng một lệnh, bỏ bước chép số tay.
- Khảo sát: chỉ ảnh hưởng xã hội có ý nghĩa (Beta 0,431; p < 0,001), mô hình giải thích 60,7% biến thiên ý định dùng. Tôi ghi rõ hạn chế: có thể có sai lệch do cùng một bảng hỏi.

## Điều tôi học được
- Tài liệu phải khớp hệ thống tại một ngày chốt.
- Có nhiều nguồn dữ liệu thì cần một bảng nói rõ nguồn nào là gốc và đồng bộ theo hướng nào; thiếu bảng này thì mọi chênh lệch đều trông như lỗi.
- Quyền chỉ đọc đủ cho phần lớn việc BA và an toàn hơn cho hệ thống.
- Triển khai hệ thống là việc của lãnh đạo, không chỉ của tính năng.
