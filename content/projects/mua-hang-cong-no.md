---
title: Mua hàng – công nợ
headline: Hạn mức tín dụng và duyệt nhiều cấp
slug: mua-hang-cong-no
order: 2
tag: Gần ngân hàng · Tín dụng
tag_style: bank
role: Business Analyst
org: UpBase
period: 11/2026
result: Tìm ra **khoảng 10 điểm lệch** trước khi xây, gồm nghi vấn dư nợ bị cộng lặp làm cảnh báo vượt hạn mức có thể bật sai.
cover: assets/img/mua-hang-cong-no/cover.svg
cover_alt: Sơ đồ duyệt nhiều cấp và kiểm tra dư nợ theo hạn mức
tools: Lark Base | Lark Docs, Sheets | Lark Whiteboard | Wireframe HTML
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Phân hệ mua hàng sắp được xây, nhưng tài liệu quy trình, tài liệu giải pháp và dữ liệu thật chưa ai kiểm xem có khớp nhau không.
- **Tôi làm:** Đọc hết tài liệu và cấu trúc dữ liệu, gộp thành một tài liệu nguồn, đặc tả tính năng, chuỗi duyệt nhiều cấp, phân quyền và wireframe.
- **Kết quả:** Khoảng 10 điểm lệch được nêu trước khi xây, trong đó có nghi vấn dư nợ bị cộng lặp làm cảnh báo vượt hạn mức có thể bật sai.

## Bài toán
Với một số brand, công ty mua đứt hàng rồi tự bán, nên gánh tồn kho và công nợ. Brand cho công ty nợ tới một hạn mức tín dụng; mỗi đợt nhập làm tăng dư nợ.

Quy trình có ba giai đoạn: lập kế hoạch nhập, đặt hàng, đối chiếu hàng nhận với hóa đơn rồi thanh toán. Tài liệu do nhiều người viết ở nhiều thời điểm. Câu hỏi cho tôi: đã đủ để xây chưa, còn thiếu gì?

## Cách tôi làm
**1. Đọc đủ rồi mới kết luận.** Tôi đọc ba tài liệu gốc kèm mọi bình luận và năm sơ đồ liên kết, rồi so với cấu trúc bảng dữ liệu thật (chỉ đọc). Tài liệu tổng hợp có cột "trạng thái đọc" cho từng nguồn, để người đọc biết phần nào đã kiểm.

**2. Tách "đã kiểm" và "nghi vấn".** Bảng đơn mua lưu mỗi dòng là một mặt hàng nhưng cột tiền chứa giá trị cả đơn. Nếu công thức cộng theo dòng, dư nợ bị tính gấp nhiều lần và cảnh báo vượt hạn mức bật sai. Vì mới đọc từ cấu trúc, tôi ghi đây là nghi vấn cần xác nhận trên dữ liệu, kèm đề xuất tách đơn thành đầu phiếu và dòng hàng.

| Cách lưu | Đơn | Dòng hàng | Dư nợ tính ra |
|---|---|---|---|
| Hiện tại | 1 đơn, giá trị 100 | 3 dòng, mỗi dòng ghi 100 | 300 |
| Đề xuất | Đầu phiếu ghi 100 | 3 dòng: 40, 35, 25 | 100 |

Số giả, đơn vị tùy ý.

**3. Đặt lại thứ tự kiểm soát.** Một bình luận của tài chính cho thấy sơ đồ ngược thực tế: đặt hàng rồi mới kiểm hạn mức thì phải hủy đơn khi vượt. Tôi đề xuất kiểm hạn mức trước khi đặt hàng và thêm bước đối chiếu giá vốn theo hóa đơn.

**4. Đặc tả và wireframe.** 59 tính năng; chuỗi duyệt nhiều cấp, từ chối ở cấp nào cũng trả về người lập kèm lý do; ma trận phân quyền. Luồng tạo đơn tự động sang phần mềm bán hàng chống tạo trùng: gọi lại nhiều lần vẫn chỉ ra một đơn. Wireframe qua nhiều vòng góp ý.

## Kết quả và sản phẩm
- Một tài liệu nguồn thay cho ba tài liệu và nhiều sơ đồ rời.
- Khoảng 10 điểm lệch và việc còn mở: lệch giữa tài liệu, lệch với dữ liệu thật, nghi vấn công thức, thông tin tích hợp còn thiếu.
- Đặc tả 59 tính năng, chuỗi duyệt, phân quyền, wireframe.
- Đề xuất sửa cấu trúc đơn mua đã trình, chưa triển khai. Tài liệu nội bộ không đưa lên đây.

## Điều tôi học được
- Đọc hết, kể cả bình luận, trước khi kết luận: phát hiện về thứ tự kiểm hạn mức nằm trong một bình luận.
- Ghi rõ đâu là nghi vấn cho tới khi xác nhận trên dữ liệu.
- Sửa cấu trúc dữ liệu trước, dựng app sau.
- Logic này gần với ngân hàng: hạn mức và dư nợ, duyệt nhiều cấp kiểu người lập – người duyệt, đối chiếu đơn – phiếu nhận – hóa đơn trước khi chi tiền.
