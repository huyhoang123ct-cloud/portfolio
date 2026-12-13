---
title: Mua hàng – công nợ
headline: Rà soát đặc tả mua hàng có hạn mức tín dụng và duyệt nhiều cấp
slug: mua-hang-cong-no
order: 4
group: upbase
role: Business Analyst
org: UpBase
period: 11/2026
scope: Giai đoạn đặc tả, trước khi xây hệ thống mua hàng
result: Xác định khoảng 10 điểm lệch giữa tài liệu và hệ thống trước khi xây, gồm nghi vấn dư nợ bị cộng lặp có thể làm cảnh báo vượt hạn mức bật sai.
tools: Lark Base | Lark Docs, Sheets | Lark Whiteboard | Wireframe HTML
downloads:
ai: Bản tổng hợp, wireframe và hình vẽ lại làm với sự hỗ trợ của công cụ AI, cả khi đọc tài liệu. Tôi rà soát nguồn, chốt các điểm lệch và đề xuất.
card_role: Business Analyst · UpBase
thumb: assets/img/mua-hang-cong-no/chuoi-duyet.png
thumb_alt: Sơ đồ duyệt nhiều cấp từ lập kế hoạch đến thanh toán
skills: Lark Base | Lark Docs, Sheets | Lark Whiteboard | Wireframe HTML
figures: 59=Tính năng được đặc tả | khoảng 10=Điểm lệch và việc còn mở
---

## Bài toán

Trước khi xây hệ thống, cần đối chiếu tài liệu quy trình mua hàng với dữ liệu thật.
Tôi làm Business Analyst: đối chiếu nguồn, viết đặc tả, chuỗi duyệt, phân quyền và wireframe.

Với hàng mua đứt, công ty chịu tồn kho và công nợ. Mỗi đợt nhập làm tăng dư nợ, trong giới hạn hạn mức do thương hiệu (brand) cấp. Nhiệm vụ là kiểm tra tài liệu của ba giai đoạn lập kế hoạch, đặt hàng và thanh toán đã đủ để xây hay chưa.

## Cách làm

**1. Đọc hết nguồn trước khi kết luận.** Đọc ba tài liệu gốc, bình luận và năm sơ đồ liên kết, rồi so với cấu trúc dữ liệu thật bằng quyền chỉ đọc. Tài liệu tổng hợp ghi trạng thái đọc của từng nguồn.

**2. Ghi rõ nghi vấn dư nợ.** Mỗi dòng mặt hàng lưu giá trị của cả đơn, nên cộng theo dòng thì dư nợ bị tính lặp. Phát hiện và báo cáo nghi vấn này, kèm đề xuất tách đầu phiếu khỏi dòng hàng.

| Cách lưu | Đơn | Dòng hàng | Dư nợ tính ra |
|---|---|---|---|
| Hiện tại | 1 đơn, giá trị 100 | 3 dòng, mỗi dòng ghi 100 | 300 |
| Đề xuất | Đầu phiếu ghi 100 | 3 dòng: 40, 35, 25 | 100 |

Số minh hoạ, đơn vị tùy ý.

**3. Đề xuất đổi thứ tự kiểm soát.** Dựa trên bình luận của bộ phận tài chính, đề xuất kiểm hạn mức và tồn kho trước khi đặt hàng, sau đó đối chiếu giá vốn theo hoá đơn.

**4. Đặc tả và phác thảo màn hình.** Đặc tả 59 tính năng, chuỗi duyệt nhiều cấp và quyền của từng vai trò. Mỗi lần từ chối phải trả phiếu kèm lý do. Yêu cầu tạo đơn gửi lại nhiều lần vẫn chỉ tạo một đơn. Wireframe chia 8 khu, chỉnh qua nhiều vòng góp ý.

## Kết quả

- **Tài liệu nguồn.** Một tài liệu thay cho ba tài liệu và nhiều sơ đồ rời; đặc tả 59 tính năng.
- **Điểm lệch.** Khoảng 10 điểm lệch và việc còn mở: lệch giữa tài liệu, lệch với dữ liệu thật, nghi vấn công thức, thông tin tích hợp còn thiếu.

## Bằng chứng

:::truoc-sau
![Trước: Kiểm hạn mức sau khi đặt hàng; nếu vượt có thể phải huỷ đơn.](assets/img/mua-hang-cong-no/truoc-kiem-sau.png)
![Sau: Kiểm hạn mức và tồn kho trước khi đặt, rồi đối chiếu giá vốn theo hoá đơn.](assets/img/mua-hang-cong-no/sau-kiem-truoc.png)
:::

![Chuỗi duyệt ba giai đoạn, với hai điểm kiểm soát đề xuất: trước khi đặt hàng và khi đối chiếu hoá đơn.](assets/img/mua-hang-cong-no/chuoi-duyet.png)
![Luồng dữ liệu giữa Base và hệ thống kho, kèm cách tránh tạo trùng đơn.](assets/img/mua-hang-cong-no/luong-tich-hop.png)
:::xem-them
![Ma trận phân quyền: ai lập, ai duyệt, ai xem ở từng bước.](assets/img/mua-hang-cong-no/ma-tran-phan-quyen.png)
![Wireframe kế hoạch quý: số theo mặt hàng, ngân sách và trạng thái chờ thương hiệu duyệt.](assets/img/mua-hang-cong-no/wireframe-ke-hoach-quy.png)
![Wireframe sửa kế hoạch tháng: chia số cần nhập thành các đợt, báo phần chưa chia.](assets/img/mua-hang-cong-no/wireframe-chia-dot.png)
![Tài liệu nguồn tổng hợp, có cột trạng thái đọc của từng tài liệu.](assets/img/mua-hang-cong-no/tai-lieu-nguon.png)
:::

## Giới hạn và hướng học tiếp

- **Giới hạn.** Đề xuất sửa cấu trúc đơn mua đã trình nhưng chưa triển khai. Cần kiểm tra dữ liệu để xác nhận nghi vấn dư nợ. Hình trên trang là bản vẽ lại; tài liệu gốc là nội bộ.
- **Điều tôi học được.** Bình luận trong tài liệu có thể chứa quy tắc nghiệp vụ còn thiếu trong sơ đồ.
- **Sẽ làm khác.** Xác nhận nghi vấn trên dữ liệu và chốt cấu trúc đơn mua trước khi viết chi tiết màn hình.
- **Cần học thêm.** Kế toán công nợ và đối chiếu giá vốn.
