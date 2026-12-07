---
title: Mua hàng – công nợ
headline: Hạn mức tín dụng và duyệt nhiều cấp
slug: mua-hang-cong-no
order: 3
group: upbase
tag: Gần ngân hàng · Tín dụng
tag_style: bank
role: Business Analyst
org: UpBase
period: 11/2026
result: Tìm ra **khoảng 10 điểm lệch** trước khi xây, gồm lỗi dư nợ bị cộng lặp làm cảnh báo vượt hạn mức bật sai.
cover: assets/img/covers/mua-hang-cong-no.svg
cover_alt: Sơ đồ duyệt nhiều cấp và kiểm tra dư nợ theo hạn mức
tools: Lark Base | Lark Docs, Sheets | Lark Whiteboard | Wireframe HTML
downloads:
---
## Tóm tắt 30 giây
- **Bài toán:** Tài liệu mua hàng và dữ liệu thật chưa được đối chiếu trước khi xây.
- **Tôi làm:** Đối chiếu nguồn, viết đặc tả tính năng, chuỗi duyệt, phân quyền và phác thảo màn hình.
- **Kết quả:** Khoảng 10 điểm lệch được nêu trước khi xây, trong đó có lỗi dư nợ bị cộng lặp làm cảnh báo vượt hạn mức bật sai ở 2 brand.

## Bằng chứng
![Tôi vẽ chuỗi duyệt và đề xuất hai điểm kiểm soát trước khi đặt hàng và khi đối chiếu hoá đơn.](assets/img/mua-hang-cong-no/chuoi-duyet.png)
![Tôi xác định dữ liệu đi giữa Base và hệ thống kho, cùng cách tránh tạo trùng đơn.](assets/img/mua-hang-cong-no/luong-tich-hop.png)
![Tôi lập ma trận để xác định ai lập, ai duyệt và ai xem ở từng bước.](assets/img/mua-hang-cong-no/ma-tran-phan-quyen.png)
![Wireframe kế hoạch quý tôi dựng: số theo mặt hàng, ngân sách và trạng thái chờ brand duyệt.](assets/img/mua-hang-cong-no/wireframe-ke-hoach-quy.png)

## Bài toán
Với hàng mua đứt, công ty chịu tồn kho và công nợ. Mỗi đợt nhập làm tăng dư nợ tới hạn mức brand cấp. Tôi cần kiểm tài liệu của ba giai đoạn lập kế hoạch, đặt hàng và thanh toán xem đã đủ để xây hay chưa.

## Cách tôi làm
**1. Đọc đủ rồi mới kết luận.** Tôi đọc ba tài liệu gốc, bình luận và năm sơ đồ liên kết, rồi so với cấu trúc dữ liệu thật bằng quyền chỉ đọc. Tài liệu tổng hợp ghi trạng thái đọc theo nguồn.

![Tôi gom tài liệu về một nguồn và ghi phần đã đọc ở từng tài liệu.](assets/img/mua-hang-cong-no/tai-lieu-nguon.png)

**2. Kiểm lỗi dư nợ trên dữ liệu.** Mỗi dòng mặt hàng lưu giá trị cả đơn. Cộng theo dòng thì dư nợ bị tính lặp. Tôi kiểm trên Base bằng quyền chỉ đọc: dư nợ tính ra lớn hơn nhiều lần tổng giá trị đơn, cảnh báo vượt hạn mức bật sai ở 2 brand. Tôi đề xuất tách đầu phiếu khỏi dòng hàng.

| Cách lưu | Đơn | Dòng hàng | Dư nợ tính ra |
|---|---|---|---|
| Hiện tại | 1 đơn, giá trị 100 | 3 dòng, mỗi dòng ghi 100 | 300 |
| Đề xuất | Đầu phiếu ghi 100 | 3 dòng: 40, 35, 25 | 100 |

Số giả, đơn vị tùy ý.

**3. Đặt lại thứ tự kiểm soát.** Từ bình luận của tài chính, tôi đề xuất kiểm hạn mức và tồn kho trước khi đặt, rồi đối chiếu giá vốn theo hoá đơn.

:::truoc-sau
![Tôi phát hiện vượt hạn mức sau khi đặt có thể buộc phải huỷ đơn.](assets/img/mua-hang-cong-no/truoc-kiem-sau.png)
![Tôi đề xuất kiểm hạn mức và tồn kho trước khi đặt, rồi đối chiếu giá vốn.](assets/img/mua-hang-cong-no/sau-kiem-truoc.png)
:::

**4. Đặc tả và phác thảo màn hình.** Tôi đặc tả 59 tính năng, chuỗi duyệt nhiều cấp và quyền từng vai. Mỗi lần từ chối phải trả phiếu kèm lý do. Gọi lại yêu cầu tạo đơn nhiều lần vẫn chỉ ra một đơn. Wireframe chia 8 khu, từ Việc cần làm tới Quản trị, và qua nhiều vòng góp ý.

![Wireframe sửa kế hoạch tháng: chia số cần nhập thành các đợt, báo phần còn chưa chia.](assets/img/mua-hang-cong-no/wireframe-chia-dot.png)

## Kết quả và sản phẩm
- Một tài liệu nguồn thay cho ba tài liệu và nhiều sơ đồ rời.
- Khoảng 10 điểm lệch và việc còn mở: lệch giữa tài liệu, lệch với dữ liệu thật, lỗi công thức dư nợ, thông tin tích hợp còn thiếu.
- Đặc tả 59 tính năng, chuỗi duyệt, phân quyền, wireframe.
- Đề xuất sửa cấu trúc đơn mua đã trình, chưa triển khai. Hình trên trang là bản vẽ lại; tài liệu gốc là nội bộ.

## Điều tôi học được
- Bình luận có thể chứa quy tắc nghiệp vụ còn thiếu trong sơ đồ.
- Cần kiểm công thức trên dữ liệu thật và sửa cấu trúc trước khi dựng app.
- Hai điểm gần nghiệp vụ ngân hàng là kiểm dư nợ theo hạn mức và đối chiếu chứng từ trước khi chi tiền.
