# Thêm dự án vào portfolio

1. Chép file mẫu ở cuối hướng dẫn vào `content/projects/<slug>.md`, rồi thay nội dung. Dùng cùng một `<slug>` cho tên file, khóa `slug` và tên thư mục chứa tài nguyên.
2. Đặt ảnh bìa SVG tại `assets/img/covers/<slug>.svg`, ảnh minh họa trong `assets/img/<slug>/` và tài liệu trong `files/<slug>/`. Ghi đường dẫn từ gốc portfolio. Dùng tên file không dấu, không khoảng trắng. Ảnh bìa nên có `viewBox="0 0 1200 750"` và `preserveAspectRatio="xMidYMid meet"` để hiện trọn khung trên điện thoại.
3. Tại thư mục gốc portfolio, chạy `python build.py` và xử lý cảnh báo. Mở `du-an/<slug>/index.html` bằng trình duyệt để kiểm bố cục, ảnh, liên kết và nút tải xuống. Kiểm thêm thẻ dự án trên `index.html`.
4. Khi đã kiểm xong, dùng `git status` để rà các thay đổi. Thêm file Markdown, ảnh, tài liệu tải xuống và các trang HTML được tạo hoặc cập nhật vào commit, rồi `git push` nhánh đang làm. GitHub Pages chỉ đăng nhánh `main`: trang thật đổi sau khi gộp vào `main` và push, thường mất 1–2 phút.

## Thông tin đầu file (front matter)

Đặt khối này ngay đầu file, giữa hai dòng `---`. Viết mỗi khóa một dòng theo dạng `khóa: giá trị`, giữ nguyên tên khóa, mỗi khóa chỉ xuất hiện một lần. Có thể bỏ các dòng tùy chọn.

| Khóa | Yêu cầu | Ví dụ | Ý nghĩa |
| --- | --- | --- | --- |
| `title` | Bắt buộc | `Đối soát mẫu` | Tên dự án. |
| `headline` | Bắt buộc | `Chuẩn hóa cách kiểm tra dữ liệu` | Mô tả ngắn dưới tên dự án và trên thẻ dự án. |
| `slug` | Bắt buộc | `doi-soat-mau` | Tên dùng trong địa chỉ trang. Dùng chữ thường `a–z`, số `0–9` và gạch nối giữa các cụm. Mỗi dự án có một slug riêng. |
| `order` | Bắt buộc | `5` | Số nguyên để sắp xếp thẻ dự án. Số nhỏ đứng trước. Chọn số riêng để thứ tự dễ kiểm soát. |
| `group` | Tùy chọn | `upbase` | Chọn `ngan-hang` cho dự án ngân hàng tự làm hoặc `upbase` cho công việc tại UpBase. Thẻ được xếp theo `order` trong nhóm. Bỏ khóa này thì thẻ vào nhóm cuối. |
| `role` | Bắt buộc | `Business Analyst` | Vai trò của bạn. |
| `period` | Bắt buộc | `11/2026` | Thời gian thực hiện. |
| `result` | Bắt buộc | `Hoàn thành **quy trình đối soát mẫu**.` | Kết quả ngắn trên thẻ ở trang chủ. Có thể dùng chữ đậm và liên kết Markdown. |
| `cover` | Bắt buộc | `assets/img/covers/doi-soat-mau.svg` | Đường dẫn ảnh bìa trên thẻ dự án. |
| `cover_alt` | Bắt buộc | `Sơ đồ quy trình đối soát` | Mô tả nội dung ảnh bìa cho người dùng trình đọc màn hình. |
| `tag` | Tùy chọn | `Vận hành · Dữ liệu` | Nhãn ngắn trên thẻ và đầu trang dự án. |
| `tag_style` | Tùy chọn | `bank` | Dùng `bank` để đổi màu nhãn sang tông vàng. Bỏ dòng này để dùng kiểu mặc định. |
| `org` | Tùy chọn | `Dự án cá nhân` | Bối cảnh hoặc đơn vị được phép công khai. |
| `tools` | Tùy chọn | `SQL \| Bảng tính` | Các công cụ, cách nhau bằng dấu `\|`. |
| `downloads` | Tùy chọn | `Tải bảng mẫu=files/doi-soat-mau/bang-mau.xlsx \| Xem bảng điều khiển=files/doi-soat-mau/dashboard/index.html` | Mỗi nút có dạng `Nhãn=đường/dẫn/file`. Ngăn cách các nút bằng dấu `\|`. Tệp `.html` mở trong tab mới, các tệp khác dùng để tải xuống. |

## Thân bài

Giữ đúng năm tiêu đề `##` trong file mẫu, theo thứ tự **Tóm tắt 30 giây**, **Bài toán**, **Cách tôi làm**, **Kết quả và sản phẩm**, **Điều tôi học được**. Mục đầu chỉ gồm ba dòng `- **Bài toán:** …`, `- **Tôi làm:** …`, `- **Kết quả:** …` để hiện thành ba ô.

- Đoạn văn cách nhau bằng dòng trống. Các dòng liền nhau trong cùng đoạn được nối bằng dấu cách.
- Dùng `## Tiêu đề` cho mục chính và `### Tiêu đề` cho mục con. Dùng `**chữ đậm**` hoặc `[tên liên kết](đường/dẫn)` trong câu. Với đường dẫn có khoảng trắng, dùng `%20`.
- Dùng `- Mục` hoặc `1. Mục` cho danh sách một cấp. Có thể bắt đầu đoạn bằng `**1. Tên bước.**` để làm nổi bật tên bước.
- Dùng `![Chú thích ảnh](assets/img/<slug>/anh.png)` cho ảnh. Phần trong ngoặc vuông dùng làm mô tả và chú thích ảnh.
- Viết mỗi hàng bảng như `| Ô 1 | Ô 2 |`, có dấu `|` ở hai đầu. Để có hàng tiêu đề, thêm `| --- | --- |` ngay dưới hàng đầu. Nếu cần chú thích, đặt một đoạn ngắn ngay sau bảng, cách bảng và đoạn kế tiếp bằng dòng trống.

Thêm mục `## Bằng chứng` ngay sau **Tóm tắt 30 giây** và trước **Bài toán** nếu có 3–4 ảnh thể hiện phần việc đã làm. Viết mỗi ảnh trên một dòng, chú thích tối đa 140 ký tự.

```markdown
## Bằng chứng
![Tôi vẽ sơ đồ đối soát.](assets/img/doi-soat-mau/so-do.svg)
![Tôi lập bảng kiểm dữ liệu.](assets/img/doi-soat-mau/bang-kiem.png)
![Tôi viết tiêu chí nghiệm thu.](assets/img/doi-soat-mau/nghiem-thu.png)
```

Dùng khối trước/sau ở bất kỳ mục nào. Đặt ảnh cũ trước ảnh mới, mỗi ảnh trên một dòng.

```markdown
:::truoc-sau
![Trước: Bảng kiểm tra theo từng nguồn.](assets/img/doi-soat-mau/truoc.png)
![Sau: Bảng đối soát chung.](assets/img/doi-soat-mau/sau.png)
:::
```

Để nhúng bảng điều khiển, viết dòng sau và đặt tệp cùng tài nguyên đi kèm trong repo. Người đọc có thể mở khung trong tab mới bằng nút **Mở toàn màn hình**.

```markdown
:::nhung Bảng điều khiển đối soát=files/doi-soat-mau/dashboard/index.html
```

Bao đoạn SQL giữa hai hàng rào ba dấu huyền. Có thể bỏ tên ngôn ngữ nếu chỉ cần hiển thị mã dạng văn bản. Đoạn dài cuộn ngang trong khung.

````markdown
```sql
SELECT cot_trang_thai
FROM bang_mau;
```
````

## Cảnh báo khi tạo trang

| Thông báo | Cách xử lý |
| --- | --- |
| `thiếu khoá front matter bắt buộc` | Thêm khóa được nêu và điền giá trị. |
| `slug bị trùng` | Đặt slug riêng cho dự án. File bị trùng sẽ bị bỏ qua. |
| `slug không hợp lệ, dùng …` | Sửa slug theo quy tắc ở trên. Chương trình đang lấy tên từ tên file. |
| `order phải là số nguyên` | Nhập một số nguyên, ví dụ `5`. |
| `thiếu mục` | Thêm các tiêu đề `##` được nêu, đúng chính tả. |
| `các mục bắt buộc chưa đúng thứ tự hoặc bị lặp` | Giữ mỗi tiêu đề bắt buộc một lần, theo thứ tự trong mẫu. |
| `phần thân vượt 650 chữ` | Rút gọn thân bài, kể cả tiêu đề và chú thích. |
| `phần thân có hơn 8 ảnh` | Giữ tối đa 8 ảnh trong thân bài, tính cả Bằng chứng và khối trước/sau. |
| Cảnh báo về mục Bằng chứng | Kiểm tra vị trí, số ảnh và độ dài chú thích. |
| Cảnh báo về khối trước/sau, khung nhúng hoặc dòng đóng | So lại cú pháp với các ví dụ trong hướng dẫn. |
| `group phải là ngan-hang hoặc upbase` | Chọn giá trị hợp lệ hoặc bỏ khóa. |
| `có mã nội bộ trong nội dung` | Bỏ mã như `US-01` và mô tả bằng từ phổ thông. |
| `có chuỗi giống số điện thoại` | Bỏ số điện thoại hoặc viết lại đoạn có chuỗi số bị nhận nhầm. |
| `mục tải xuống sai định dạng` | Viết `Nhãn=đường/dẫn/file` với đủ hai vế. |
| `đường dẫn không hợp lệ` | Sửa cú pháp đường dẫn. Với liên kết ngoài, ưu tiên `https://`. |
| `đường dẫn nằm ngoài portfolio` | Đưa tài nguyên được phép công khai vào đúng thư mục trong portfolio và sửa đường dẫn. |
| `không tìm thấy file` | Kiểm tra tên, đường dẫn và đuôi file, rồi bổ sung file hoặc sửa liên kết. |
| `không đọc được kích thước PNG` | Xuất lại ảnh dưới dạng PNG hợp lệ. |

Nếu gặp `LỖI` về dòng phân cách hoặc cú pháp front matter, sửa hai dòng `---`, tên khóa, dấu `:` và khóa bị lặp, rồi chạy lại. Đích kiểm tra là `0 cảnh báo`.

## Nội dung được công khai

- Dùng số liệu minh họa và ghi rõ là số giả. Bỏ số liệu kinh doanh thật, tên brand, tên đồng nghiệp, số điện thoại và mã nội bộ như `US-01`.
- Kiểm cả ảnh và file tải xuống để loại bỏ dữ liệu nội bộ. Ảnh PNG/JPG có chiều ngang tối đa 2400 px. Thân bài tối đa 650 chữ (gồm chú thích) và 8 ảnh (gồm Bằng chứng và trước/sau). Tự kiểm kích thước và nội dung ảnh trước khi đăng.

## File mẫu để chép

Mẫu giả định bạn đã đặt ảnh bìa SVG và `bang-mau.xlsx` đúng đường dẫn. Thay bằng file của bạn hoặc bỏ dòng `downloads` nếu chưa có tài liệu tải xuống.

```markdown
---
title: Đối soát mẫu
headline: Chuẩn hóa cách kiểm tra dữ liệu
slug: doi-soat-mau
order: 5
group: upbase
role: Business Analyst
org: Dự án cá nhân
period: 11/2026
result: Hoàn thành **quy trình đối soát mẫu**.
cover: assets/img/covers/doi-soat-mau.svg
cover_alt: Sơ đồ quy trình đối soát mẫu
tag: Vận hành · Dữ liệu
tools: SQL | Bảng tính
downloads: Tải bảng mẫu=files/doi-soat-mau/bang-mau.xlsx
---

## Tóm tắt 30 giây
- **Bài toán:** Hai nguồn dùng quy tắc ghi nhận khác nhau.
- **Tôi làm:** Thống nhất quy tắc và viết bảng kiểm đối soát.
- **Kết quả:** Người đọc bảng mẫu có thể lần theo nguyên nhân chênh lệch.

## Bài toán
Hai bảng mẫu tổng hợp theo các mốc thời gian khác nhau.

## Cách tôi làm
**1. Chốt mốc ghi nhận.** Tôi dùng cùng một mốc để so sánh hai bảng.

**2. Đối chiếu từng dòng.** Tôi dùng dữ liệu giả để minh họa chênh lệch.

## Kết quả và sản phẩm
- Bảng đối soát mẫu ghi rõ nguyên nhân của từng chênh lệch.

## Điều tôi học được
Thống nhất mốc ghi nhận trước khi so sánh tổng.
```

## Xem thêm bằng chứng

Mỗi trang hiện sẵn tối đa 5 hình (gồm cả cặp trước/sau). Hình còn lại đặt cuối mục `## Bằng chứng`, trong khối thu gọn:

```
:::xem-them
![Chú thích](assets/img/<slug>/hinh.png)
:::
```
