Viết theo `design-system/portfolio/VAN-PHONG.md`.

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
| `group` | Tùy chọn | `upbase` | Dùng `ngan-hang` hoặc `fintech` để hiện thẻ lớn cùng nhóm Ngân hàng và fintech. Dùng `upbase` cho công việc tại UpBase. Thẻ xếp theo `order` trong nhóm. Bỏ khóa này thì thẻ vào nhóm cuối. |
| `hidden` | Tùy chọn | `true` | Ẩn dự án khỏi trang chủ và danh sách liên quan, đồng thời bỏ qua bước tạo trang VI và EN trong lần dựng. |
| `role` | Bắt buộc | `Business Analyst` | Vai trò của bạn. |
| `period` | Bắt buộc | `11/2026` | Thời gian thực hiện. |
| `scope` | Bắt buộc | `Dự án cá nhân, dữ liệu minh họa` | Phạm vi công việc và nguồn dữ liệu. |
| `ai` | Bắt buộc | `AI hỗ trợ soạn nháp, tôi chọn quy tắc đối soát và duyệt kết quả.` | Một câu về phần AI hỗ trợ và phần bạn tự quyết. Ghi chú hiện cuối bài. |
| `result` | Bắt buộc | `Bảng kiểm ghi nguyên nhân của **3 chênh lệch** trong dữ liệu mẫu.` | Kết quả ngắn trên thẻ ở trang chủ. Có thể dùng chữ đậm và liên kết Markdown. |
| `cover` | Bắt buộc | `assets/img/covers/doi-soat-mau.svg` | Đường dẫn ảnh bìa trên thẻ dự án. |
| `cover_alt` | Bắt buộc | `Sơ đồ quy trình đối soát` | Mô tả nội dung ảnh bìa cho người dùng trình đọc màn hình. |
| `tag` | Tùy chọn | `Vận hành · Dữ liệu` | Nhãn ngắn trên thẻ và đầu trang dự án. |
| `tag_style` | Tùy chọn | `bank` | Dùng `bank` để đổi màu nhãn sang tông vàng. Bỏ dòng này để dùng kiểu mặc định. |
| `org` | Tùy chọn | `UpBase` | Đơn vị được phép công khai. Hiện cạnh vai trò. |
| `tools` | Tùy chọn | `SQL \| Bảng tính` | Các công cụ, cách nhau bằng dấu `\|`. |
| `downloads` | Tùy chọn | `Tải bảng mẫu=files/doi-soat-mau/bang-mau.xlsx \| Xem bảng điều khiển=files/doi-soat-mau/dashboard/index.html` | Mỗi nút có dạng `Nhãn=đường/dẫn/file`. Ngăn cách các nút bằng dấu `\|`. Tệp `.html` mở trong tab mới, các tệp khác dùng để tải xuống. |

## Thân bài

Giữ đúng sáu tiêu đề `##` theo thứ tự sau.

1. **Tóm tắt.** Viết đúng ba dòng `- **Bối cảnh.** …`, `- **Vai trò.** …`, `- **Kết quả.** …` để hiện thành ba ô.
2. **Bối cảnh.** Nêu lý do thực hiện và giới hạn nguồn dữ liệu.
3. **Cách tiếp cận.** Đánh số các bước đã làm.
4. **Bằng chứng.** Đặt sau Cách tiếp cận và trước Kết quả. Hiện sẵn 3–4 ảnh. Có thể dùng hai khối trước/sau để hiện đủ bốn ảnh. Đưa ảnh còn lại vào khối Xem thêm bằng chứng.
5. **Kết quả.** Nêu sản phẩm, số liệu đo được và giới hạn.
6. **Bài học và hướng học tiếp.** Viết 2–6 dòng bắt đầu bằng `- `, nêu bài học và việc cần tìm hiểu thêm.

- Đoạn văn cách nhau bằng dòng trống. Các dòng liền nhau trong cùng đoạn được nối bằng dấu cách.
- Dùng `## Tiêu đề` cho mục chính và `### Tiêu đề` cho mục con. Dùng `**chữ đậm**` hoặc `[tên liên kết](đường/dẫn)` trong câu. Với đường dẫn có khoảng trắng, dùng `%20`.
- Dùng `- Mục` hoặc `1. Mục` cho danh sách một cấp. Có thể bắt đầu đoạn bằng `**1. Tên bước.**` để làm nổi bật tên bước.
- Dùng `![Chú thích ảnh](assets/img/<slug>/anh.png)` cho ảnh. Chú thích bắt đầu bằng danh từ hoặc động từ, kết thúc bằng dấu chấm và dài tối đa 140 ký tự.
- Viết mỗi hàng bảng như `| Ô 1 | Ô 2 |`, có dấu `|` ở hai đầu. Để có hàng tiêu đề, thêm `| --- | --- |` ngay dưới hàng đầu. Nếu cần chú thích, đặt một đoạn ngắn ngay sau bảng, cách bảng và đoạn kế tiếp bằng dòng trống.

Dùng khối trước/sau ở bất kỳ mục nào. Đặt ảnh cũ trước ảnh mới, mỗi ảnh trên một dòng.

Bước dựng trang lấy tỉ lệ của ảnh cao hơn so với bề rộng để làm khung chung cho cả cặp. Nếu một ảnh có tỉ lệ từ 2,2:1 trở lên, hai ảnh xếp dọc và dùng toàn bộ bề rộng vùng ảnh. Các cặp còn lại nằm cạnh nhau từ 768 px. Bấm vào ảnh trong cặp để xem ở kích thước gốc, rồi dùng nút **Kích thước gốc** để chuyển về chế độ vừa khung hoặc phóng lại.

```markdown
:::truoc-sau
![Trước: Bảng kiểm tra theo từng nguồn.](assets/img/doi-soat-mau/truoc.png)
![Sau: Bảng đối soát chung.](assets/img/doi-soat-mau/sau.png)
:::
```

Trong mục Bằng chứng, gom ảnh hiện khi người đọc mở phần xem thêm vào khối sau.

```markdown
:::xem-them
![Bảng đối chiếu từng nguồn.](assets/img/doi-soat-mau/bang-kiem.png)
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

## Số liệu và cách làm việc với AI trên trang chủ

Điền các khóa sau trong phần thông tin đầu file của `content/site.md` và `content/en/site.md`. Dùng dấu `|` giữa các mục.

| Khóa | Nội dung |
| --- | --- |
| `stats` | Đúng ba mục theo dạng `số=nhãn`. Đối chiếu mỗi số với tài liệu dự án. |
| `ai_title` | Tiêu đề mục làm việc với AI. |
| `ai_lead` | Đoạn mở đầu ngắn về phạm vi AI hỗ trợ và phần bạn quyết định. |
| `ai_items` | Đúng bốn mục theo dạng `Nhãn=Mô tả`. Trang tự đánh số theo thứ tự nhập. |
| `ai_result` | Dòng kết quả dưới bốn thẻ. |

## Bản tiếng Anh

- Chép trang chủ vào `content/en/site.md` và từng dự án vào `content/en/projects/<slug>.md`. Giữ nguyên slug, nhóm, thứ tự, đường dẫn ảnh và file tải xuống. Dịch chữ hiển thị, gồm tên nút tải xuống và chú thích ảnh.
- Giữ thứ tự sáu mục `Summary`, `Context`, `Approach`, `Evidence`, `Results`, `Lessons and next steps`. Ba nhãn tóm tắt lần lượt là `**Context.**`, `**Role.**`, `**Result.**`. Chú thích cặp ảnh bắt đầu bằng `Before:` và `After:`.
- Thân bài tiếng Anh tối đa 750 từ. Áp dụng cùng giới hạn ảnh và chú thích như bản Việt. Trong `content/en/site.md`, khoá `cv` trỏ tới CV tiếng Anh (`files/CV_GiapHuyHoang_BA_EN.pdf`); nút hiện nhãn `CV (PDF)`.
- Chạy `python build.py` để tạo `en/index.html` và `en/du-an/<slug>/index.html`. Khi thiếu bản dịch dự án, build báo `thiếu bản tiếng Anh: <slug>` và nút EN của dự án dẫn tới trang chủ tiếng Anh.

## Vị trí dự án ngân hàng và fintech thứ ba

Tạo bản nháp với `group: fintech` hoặc `group: ngan-hang` và `hidden: true`, hoặc bổ sung file khi nội dung đã sẵn sàng. Để bật dự án, bỏ `hidden` hoặc đổi thành `hidden: false`, thêm bản tiếng Anh cùng slug rồi chạy build. Khối thẻ lớn tự thêm hàng theo số dự án đang hiện. Nếu dự án đã từng được xuất bản, rà lại trang HTML sinh từ lần dựng cũ trước khi đăng.

## Cảnh báo khi tạo trang

| Thông báo | Cách xử lý |
| --- | --- |
| `thiếu khoá front matter bắt buộc` | Thêm khóa được nêu và điền giá trị. |
| `slug bị trùng` | Đặt slug riêng cho dự án. File bị trùng sẽ bị bỏ qua. |
| `slug không hợp lệ, dùng …` | Sửa slug theo quy tắc ở trên. Chương trình đang lấy tên từ tên file. |
| `order phải là số nguyên` | Nhập một số nguyên, ví dụ `5`. |
| `thiếu mục` | Thêm các tiêu đề `##` được nêu, đúng chính tả. |
| `tiêu đề cũ, đổi thành …` | Dùng tiêu đề mới mà cảnh báo nêu. |
| `các mục bắt buộc chưa đúng thứ tự hoặc bị lặp` | Giữ mỗi tiêu đề bắt buộc một lần, theo thứ tự trong mẫu. |
| Cảnh báo về số dòng hoặc thứ tự nhãn tóm tắt | Dùng đúng ba dòng nhãn in đậm theo mẫu. |
| `nhãn tóm tắt nên kết thúc bằng dấu chấm` | Đổi dấu hai chấm thành dấu chấm trong nhãn in đậm. |
| Cảnh báo về số ý trong mục Bài học và hướng học tiếp | Viết từ 2 đến 6 dòng danh sách bắt đầu bằng `- `. |
| `chú thích ảnh không bắt đầu bằng "Tôi"` | Mở đầu bằng tên sản phẩm hoặc việc đã làm. |
| `có từ tự khen` | Thay các từ được nêu bằng mô tả việc đã làm hoặc kết quả đo được. Kiểm cả mô tả mở đầu và phần liên hệ ở trang chủ. |
| `phần thân vượt 650 chữ` | Rút gọn thân bài, kể cả tiêu đề và chú thích. |
| `phần thân có hơn 5 ảnh hiện sẵn` | Đưa ảnh bổ sung vào khối `:::xem-them` trong mục Bằng chứng. |
| Cảnh báo về ảnh trong mục Bằng chứng | Giữ 3–4 ảnh hiện sẵn, mỗi ảnh một dòng. Rút chú thích còn tối đa 140 ký tự. |
| Cảnh báo về khối trước/sau, khung nhúng hoặc dòng đóng | So lại cú pháp với các ví dụ trong hướng dẫn. |
| `group phải là ngan-hang, fintech hoặc upbase` | Chọn giá trị hợp lệ hoặc bỏ khóa. |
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
- Kiểm cả ảnh và file tải xuống để loại bỏ dữ liệu nội bộ. Ảnh PNG/JPG có chiều ngang tối đa 2400 px. Thân bài tối đa 650 chữ, tính cả chú thích, và 5 ảnh hiện sẵn, tính cả cặp trước/sau.

## File mẫu để chép

Thay đường dẫn ảnh bìa, ảnh bằng chứng và bảng mẫu bằng file của bạn. Có thể bỏ dòng `downloads` khi chưa có tài liệu tải xuống.

```markdown
---
title: Đối soát mẫu
headline: Chuẩn hóa cách kiểm tra dữ liệu
slug: doi-soat-mau
order: 5
role: Business Analyst
period: 11/2026
scope: Dự án cá nhân, dữ liệu minh họa
ai: AI hỗ trợ soạn nháp, tôi chọn quy tắc đối soát và duyệt kết quả.
result: Bảng kiểm ghi nguyên nhân của **3 chênh lệch** trong dữ liệu mẫu.
cover: assets/img/covers/doi-soat-mau.svg
cover_alt: Sơ đồ quy trình đối soát mẫu
tag: Vận hành · Dữ liệu
tools: SQL | Bảng tính
downloads: Tải bảng mẫu=files/doi-soat-mau/bang-mau.xlsx
---

## Tóm tắt
- **Bối cảnh.** Hai nguồn dùng mốc ghi nhận khác nhau.
- **Vai trò.** Chọn quy tắc so sánh và lập bảng kiểm đối soát.
- **Kết quả.** Bảng kiểm ghi nguyên nhân của 3 chênh lệch trong dữ liệu mẫu.

## Bối cảnh
Hai bảng minh họa tổng hợp theo các mốc thời gian khác nhau. Dữ liệu dùng trong bài là số giả.

## Cách tiếp cận
**1. Chốt mốc ghi nhận.** Dùng cùng một mốc để so sánh hai bảng.

**2. Đối chiếu từng dòng.** Ghi quy tắc và nguyên nhân chênh lệch vào bảng kiểm.

## Bằng chứng
![Sơ đồ đối soát theo cùng mốc ghi nhận.](assets/img/doi-soat-mau/so-do.svg)
![Bảng kiểm ghi nguyên nhân từng chênh lệch.](assets/img/doi-soat-mau/bang-kiem.png)
![Tiêu chí nghiệm thu cho hai bảng mẫu.](assets/img/doi-soat-mau/nghiem-thu.png)

## Kết quả
Bảng kiểm ghi nguyên nhân của 3 chênh lệch trên dữ liệu giả. Chưa kiểm thử trên dữ liệu vận hành.

## Bài học và hướng học tiếp
- Thống nhất mốc ghi nhận trước khi so sánh tổng.
- Tìm hiểu cách xử lý giao dịch đến muộn trước khi thử trên dữ liệu vận hành.
```

## Xem thêm bằng chứng

Mỗi trang hiện sẵn tối đa 5 hình (gồm cả cặp trước/sau). Hình còn lại đặt cuối mục `## Bằng chứng`, trong khối thu gọn:

```
:::xem-them
![Bảng quy tắc đối chiếu theo ngày ghi nhận.](assets/img/<slug>/hinh.png)
:::
```
