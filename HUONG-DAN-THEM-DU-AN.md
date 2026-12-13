# Thêm dự án vào portfolio

Viết theo `design-system/portfolio/VAN-PHONG.md` và đối chiếu khuôn v6 trong `design-system/portfolio/MASTER.md`.

1. Chép mẫu bên dưới vào `content/projects/<slug>.md`. Dùng cùng một slug cho tên file, khóa `slug` và thư mục tài nguyên.
2. Lưu ảnh bằng chứng ở `assets/img/<slug>/` và tài liệu được phép công khai ở `files/<slug>/`. Viết đường dẫn từ gốc portfolio, dùng tên file không dấu và không có khoảng trắng. Chọn một ảnh bằng chứng làm ảnh thu nhỏ, ưu tiên ảnh dễ nhận ra khi cắt theo tỷ lệ 16:10 từ phía trên.
3. Thêm bản tiếng Anh tại `content/en/projects/<slug>.md`. Giữ slug, nhóm, thứ tự, số liệu và tệp đích. Dịch tiêu đề, chú thích ảnh, nhãn tải xuống và văn bản hiển thị.
4. Chạy `python build.py` từ gốc repo. Đọc kết quả kiểm đường dẫn khoá, cảnh báo và danh sách liên kết ngoài. Kiểm trang dự án, thẻ trang chủ và liên kết chuyển ngôn ngữ ở cả hai bản.
5. Mở trang bằng trình duyệt ở 1440, 768 và 390 px. Thử phím Tab, mở ảnh bằng bàn phím, dùng mũi tên để chuyển ảnh và Esc để đóng. Kiểm bảng hoặc đoạn mã rộng cuộn trong khung.

## Thông tin đầu file

Mỗi khóa có một dòng dạng `khóa: giá trị` giữa hai dòng `---`. Dùng `|` để ngăn các mục trong một giá trị.

| Khóa | Yêu cầu | Giá trị |
| --- | --- | --- |
| `title`, `headline` | Bắt buộc | Tên dự án và một câu mô tả. |
| `slug`, `order` | Bắt buộc | Slug riêng gồm chữ thường không dấu, số và gạch nối. Giá trị `order` là số nguyên nhỏ đứng trước. |
| `group` | Tùy chọn | `ngan-hang` hoặc `fintech` vào nhóm Ngân hàng và fintech. `upbase` vào nhóm Công việc tại UpBase và là mặc định. |
| `role`, `period`, `scope` | Bắt buộc | Vai trò, thời gian và phạm vi. |
| `org`, `tools` | Tùy chọn | Đơn vị được phép công khai và các công cụ đã dùng. Mỗi công cụ ngăn bằng `\|`. |
| `ai` | Bắt buộc | Phần AI hỗ trợ và phần bạn tự quyết. Hiện ở cuối mục Cách làm với nhãn “Công cụ AI.” hoặc “AI tools.”. |
| `result` | Bắt buộc | Một câu kết quả có số cho thẻ. Có thể in đậm số chính. |
| `card_role` | Bắt buộc | Vai trò trên thẻ, ví dụ `Data Analyst · dự án cá nhân`. |
| `thumb`, `thumb_alt` | Bắt buộc | Đường dẫn một ảnh bằng chứng sẵn có và mô tả cụ thể của ảnh. |
| `skills` | Tùy chọn | Tối đa bốn kỹ năng ngăn bằng `\|`, ví dụ `SQL \| Power BI \| Python`. |
| `figures` | Bắt buộc | Hai hoặc ba mục dạng `số=nhãn`. Dùng số có trong kết quả dự án. Đặt `~` trước số để hiển thị theo kiểu số so sánh, ví dụ `~8,11%=Nợ xấu khi duyệt tất cả`. |
| `downloads` | Tùy chọn | Các mục dạng `Nhãn=đường/dẫn/file` trong Bằng chứng. Tệp `.html` mở ở tab mới. Các tệp khác được tải xuống. |
| `hidden` | Tùy chọn | `true` bỏ qua dự án khi dựng. Chỉ dùng cho dự án ngoài danh sách trang khoá. |
| `cover`, `cover_alt`, `tag`, `tag_style` | Tùy chọn | Khóa cũ, build bỏ qua. |

## Sáu mục trên trang dự án

| Thứ tự | Việt | Anh | ID |
| --- | --- | --- | --- |
| 1 | Bài toán | Problem | `bai-toan` |
| 2 | Cách làm | Approach | `cach-lam` |
| 3 | Kết quả | Results | `ket-qua` |
| 4 | Bằng chứng | Evidence | `bang-chung` |
| 5 | Giới hạn và hướng học tiếp | Limits and next steps | `gioi-han` |
| 6 | Dự án liên quan | Related projects | `du-an-lien-quan` |

Viết năm tiêu đề đầu bằng `##`, đúng tên và thứ tự. Build tự tạo mục cuối, ưu tiên dự án cùng nhóm rồi xếp theo `order`. Dùng `###` cho tiêu đề con. Khi chuyển bài cũ, gộp thông tin còn cần từ Tóm tắt vào Bài toán và giữ các sự kiện, số liệu gốc.

- Nêu nguồn dữ liệu và vai trò ở Bài toán. Đánh số các bước ở Cách làm. Build chèn các số lớn từ `figures` vào đầu Kết quả.
- Giữ 2–6 ý trong Giới hạn và hướng học tiếp. Bắt đầu đúng một ý bằng `**Điều tôi học được.**` ở bản VI hoặc `**What I learned.**` ở bản EN.
- Thân bài tối đa 650 chữ ở bản VI và 750 từ ở bản EN. Chú thích ảnh tính vào giới hạn. Build bỏ qua bảng và khối mã nằm trong Bằng chứng khi đếm.
- Dùng dòng trống để ngăn các đoạn. Viết liên kết bằng `[nhãn](đường/dẫn)` và mã hóa khoảng trắng trong địa chỉ thành `%20`.

### Bằng chứng

Đặt 3–4 ảnh hiện sẵn, mỗi ảnh một dòng. Các ảnh liền nhau lên lưới và mở được trong lightbox. Chú thích bắt đầu bằng tên sản phẩm hoặc động từ, kết thúc bằng dấu chấm và dài tối đa 140 ký tự. Dùng khối `:::xem-them` cho các ảnh còn lại và đặt `:::` ở cuối khối.

```markdown
:::truoc-sau
![Trước: Bảng kiểm theo từng nguồn.](assets/img/doi-soat-mau/truoc.png)
![Sau: Bảng đối soát chung.](assets/img/doi-soat-mau/sau.png)
:::

:::xem-them
![Bảng quy tắc đối chiếu theo ngày.](assets/img/doi-soat-mau/quy-tac.png)
:::
```

Hai ảnh trước/sau đều tính vào số ảnh hiện sẵn. Bản EN dùng tiền tố `Before:` và `After:`. Có thể đặt đoạn văn, tiêu đề con, liên kết, bảng và đoạn SQL ngắn giữa các nhóm ảnh. Dùng `:::nhung Tên khung=files/<slug>/dashboard/index.html` để nhúng một trang HTML nội bộ, kèm nút **Mở toàn màn hình**. Khi đưa đoạn SQL, thêm một câu phía trên nói đoạn mã trả lời câu hỏi gì. Giữ đoạn mã khoảng 15 dòng trở xuống và chỉ đưa bằng chứng được phép công khai.

### Trang chủ VI và EN

Điền `content/site.md` và `content/en/site.md`. Viết `eyebrow`, `lead`, `facts` và `contact_text` phù hợp với các vị trí ứng tuyển. Nút tải CV của cả hai bản dùng `files/CV_GiapHuyHoang_DA.pdf`. Mỗi tiêu đề `##` trong thân file tạo một cột kỹ năng, nên dùng ba mục.

```text
stats: 77,3%=Giao dịch khớp tự động trên mẫu=doi-soat-qr | 59=Tính năng được đặc tả=mua-hang-cong-no | 266=Đầu việc được chuẩn hóa=campaign-hub
```

`stats` có đúng ba mục `số=nhãn=slug`. Build dùng slug tìm tên và liên kết của dự án theo ngôn ngữ hiện tại. Phần Cách tôi làm việc dùng `ai_title` và 3–4 mục `Nhãn=Mô tả` trong `ai_items`. Có thể bỏ trống hoặc bỏ qua `ai_lead` và `ai_result`.

`highlights` có đúng ba mục `câu có số=slug`, hiện thành ba dòng nổi bật dưới dòng học vấn ở phần mở đầu, kèm liên kết tới dự án. Chọn kết quả khác với ba số trong `stats` và chỉ dùng số đã có trên trang dự án.

## Kiểm đường dẫn khoá

Sau khi ghi HTML, build đọc `duong-dan-khoa.json` để kiểm các trang, ngôn ngữ, tiêu đề dự án, anchor trang chủ, chuyển hướng `#vay-so` và SHA-256 của tệp khoá. Nếu một mục khoá sai, build in `LỖI` và trả mã thoát 1. Build cũng rà `href` và `src` của các trang vừa tạo, cảnh báo đích hoặc anchor nội bộ bị thiếu và liệt kê liên kết ngoài.

Khi có thay đổi đã được duyệt, cập nhật dòng tương ứng trong `design-system/portfolio/duong-dan-khoa.md`, rồi cập nhật `pages`, `anchors` hoặc `files` trong JSON cho khớp. Dùng `Get-FileHash -Algorithm SHA256 -LiteralPath 'files/<tệp>'` để lấy mã của tệp được duyệt và ghi mã bằng chữ thường. Dựng lại và kiểm đường dẫn cũ từ các CV liên quan.

Có thể dựng thử từ bốn bản chép trong `.tam` bằng `python build.py --content .tam/<nội-dung> --out .tam/<kết-quả>`. Đặt hai file `site.md` ở đúng cây VI/EN và các dự án cần thử trong `projects/` tương ứng. Build thử dùng các trang đã dựng ở gốc và tài nguyên gốc cho những đích còn lại. Chạy `python build.py` ở gốc để kiểm toàn bộ danh sách khoá.

## Cảnh báo khi tạo trang

| Thông báo | Cách xử lý |
| --- | --- |
| Thiếu khóa front matter bắt buộc | Điền khóa được nêu. |
| Slug trùng hoặc sai, `order` sai, `group` sai, thiếu bản EN | So lại tên file, metadata và bản dịch. |
| Tiêu đề cũ, thiếu mục, sai thứ tự hoặc có mục lặp | Dùng năm tiêu đề trong bảng. Để build tự sinh mục Dự án liên quan. |
| Mục Giới hạn cần 2–6 ý | Viết 2–6 mục danh sách. |
| Mục Giới hạn cần đúng một ý bắt đầu bằng nhãn bài học | Dùng một lần nhãn in đậm `**Điều tôi học được.**` hoặc `**What I learned.**` ở đầu mục danh sách. |
| Có từ về công cụ AI ngoài mục quy định | Ghi phần công cụ hỗ trợ trong khóa `ai` của dự án. Các cụm chỉ tính năng được chấp nhận theo `AI_PRODUCT_PHRASES` trong `build.py`. Trên trang chủ, build kiểm `lead`, `contact_text` và `stats`. |
| Có từ giọng chuyên gia | Dùng động từ cụ thể để mô tả việc đã làm, ví dụ “đối chiếu” hoặc “đề xuất”. |
| `figures` sai định dạng hoặc sai số mục | Dùng 2–3 mục `số=nhãn`. |
| `stats` sai định dạng, sai số mục hoặc không tìm thấy slug | Dùng đúng 3 mục `số=nhãn=slug` với slug dự án đã có. |
| `ai_items` sai định dạng hoặc sai số mục | Dùng 3–4 mục `Nhãn=Mô tả`. |
| `skills` quá 4 mục, `result` thiếu số | Rút danh sách kỹ năng và ghi một câu kết quả có số. |
| Mục Bằng chứng thiếu hoặc thừa ảnh hiện sẵn | Giữ 3–4 ảnh, chuyển phần còn lại vào `:::xem-them`. |
| Chú thích ảnh sai | Bỏ ngôi “Tôi”, rút còn tối đa 140 ký tự và dùng tiền tố đúng cho ảnh trước/sau. |
| Khối trước/sau, xem thêm, nhúng hoặc mã sai cú pháp | So lại định dạng và dòng đóng khối. |
| Từ tự khen, mã nội bộ hoặc chuỗi giống số điện thoại | Viết lại bằng mô tả cụ thể và bỏ thông tin nội bộ. Kiểm cả tài liệu và ảnh trước khi công khai. |
| Thân bài vượt giới hạn | Rút gọn bài và chú thích theo giới hạn của ngôn ngữ. |
| Đường dẫn, anchor, PNG hoặc mục tải xuống sai | Sửa đích, tên file, dữ liệu ảnh hoặc cặp `Nhãn=đường/dẫn/file`. |
| Liên kết GitHub của nội dung cũ cần thay | Thay đường dẫn repo `credit-risk-scorecard-home-credit` bằng bằng chứng được phép chia sẻ. |

## File mẫu để chép

Thay đường dẫn mẫu bằng ảnh và tài liệu của dự án. Thay số mẫu bằng số có nguồn hoặc ghi rõ số thuộc dữ liệu minh họa.

````markdown
---
title: Đối soát mẫu
headline: Dùng cùng một mốc ghi nhận để kiểm tra chênh lệch
slug: doi-soat-mau
order: 8
group: fintech
role: Business Analyst
period: 11/2026
scope: Dự án cá nhân dùng dữ liệu minh họa
tools: SQL | Bảng tính
card_role: Business Analyst · dự án cá nhân
thumb: assets/img/doi-soat-mau/so-do.png
thumb_alt: Sơ đồ đối chiếu hai nguồn theo mốc ghi nhận
skills: SQL | Excel | Đối soát
result: Bảng kiểm ghi nguyên nhân của **3 chênh lệch** trên hai nguồn mẫu.
figures: 3=Chênh lệch có nguyên nhân | 2=Nguồn dữ liệu mẫu
downloads: Tải bảng mẫu=files/doi-soat-mau/bang-mau.xlsx
ai: AI hỗ trợ soạn nháp, tôi chọn quy tắc đối soát và duyệt kết quả.
---

## Bài toán
Hai bảng minh họa ghi nhận giao dịch theo các mốc khác nhau.

## Cách làm
1. Chốt mốc ghi nhận chung.
2. Đối chiếu từng giao dịch và ghi nguyên nhân lệch.

## Kết quả
Ghi nguyên nhân của 3 chênh lệch trên 2 nguồn dữ liệu minh họa.

## Bằng chứng
![Sơ đồ đối chiếu theo mốc ghi nhận.](assets/img/doi-soat-mau/so-do.png)
![Bảng kiểm ghi nguyên nhân từng chênh lệch.](assets/img/doi-soat-mau/bang-kiem.png)
![Tiêu chí nghiệm thu cho hai bảng mẫu.](assets/img/doi-soat-mau/nghiem-thu.png)

### Kiểm số dòng theo nguồn

| Nguồn | Chênh lệch |
| --- | ---: |
| Hai bảng mẫu | 3 |

Đoạn SQL đếm số dòng chênh lệch theo nguồn trong bảng minh họa.

```sql
SELECT nguon, COUNT(*) AS so_chenh_lech
FROM bang_mau
WHERE bi_chenh_lech = 1
GROUP BY nguon;
```

## Giới hạn và hướng học tiếp
- Kết quả dựa trên hai bảng minh họa, chưa kiểm thử trên dữ liệu vận hành.
- **Điều tôi học được.** Dùng cùng mốc ghi nhận giúp so hai nguồn chính xác hơn.
- Tìm hiểu cách xử lý giao dịch đến muộn trước khi thử trên dữ liệu vận hành.
````
