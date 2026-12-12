---
layout: thtt_article
title: "Lý thuyết đồ thị giúp Hóa học tìm ra chất mới"
slug: "12-ly-thuyet-do-thi-giup-hoa-hoc-tim-ra-chat-moi"
section: "Toán học và đời sống"
author: "Phan Thanh Quang (Theo Courrier international)"
issue: 446
month: "08"
year: 2014
magazine_pages: "30–31"
pages: "30–31"
lang: vi
permalink: /thtt/446/12-ly-thuyet-do-thi-giup-hoa-hoc-tim-ra-chat-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-toan-doi-song.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

Suốt hai thế kỉ qua, các nhà hóa học liên tục tổng hợp những phân tử mới qua phản ứng hóa học. Trước đây quá trình thiết kế đường tổng hợp dựa nhiều vào kinh nghiệm và trực giác, nhưng ngày nay cơ sở dữ liệu hóa học đã chứa khoảng 10 triệu phân tử cùng 7 triệu phản ứng đã biết. Vì một quy trình tổng hợp có thể kéo dài hàng chục bước và mỗi bước có nhiều lựa chọn, số con đường khả dĩ lên tới hàng nghìn tỉ — đòi hỏi công cụ toán học để tìm lộ trình ngắn nhất và tiết kiệm nhất.

## Từ bài toán bảy cây cầu ở Königsberg đến Lý thuyết đồ thị

Lời giải bắt nguồn từ một bài toán thế kỉ 18 tại thành phố Königsberg (nay là Kaliningrad): *Có tồn tại hay không một hành trình đi qua cả bảy cây cầu bắc qua sông Pregel sao cho mỗi cây cầu chỉ đi qua đúng một lần?*

Năm 1735, nhà toán học Léonard Euler đã chứng minh không tồn tại con đường như vậy, khai sinh ra **Lý thuyết đồ thị**. Ông mô hình hóa mỗi vùng đất (đảo và bờ sông) thành một *đỉnh* và mỗi cây cầu thành một *cạnh*. Đồ thị thu được gồm 4 đỉnh có bậc lần lượt là $3, 3, 3, 5$ (cả bốn đều lẻ), trong khi theo định lí Euler một hành trình đi qua mỗi cạnh đúng một lần chỉ tồn tại khi số đỉnh bậc lẻ là $0$ hoặc $2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/konigsberg-map.webp' | relative_url }}" alt="Bản đồ Königsberg thời Euler">
  <figcaption>Bản đồ Königsberg thời Euler, mô tả vị trí thực của bảy cây cầu và sông Pregel</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/konigsberg-graph.svg' | relative_url }}" alt="Mô hình đồ thị bảy cây cầu ở Königsberg">
  <figcaption>Mô hình hóa bài toán bảy cây cầu ở Königsberg thành đồ thị 4 đỉnh, 7 cạnh</figcaption>
</figure>

## Ứng dụng Lý thuyết đồ thị trong Hóa học hiện đại

Sang thế kỉ 20 và đặc biệt với sự bùng nổ của Tin học ở thế kỉ 21, Lý thuyết đồ thị trở thành công cụ đắc lực cho Hóa học. Giáo sư *Marcin Fialkowski* (Viện Hàn lâm Khoa học Ba Lan), tác giả cuốn *"Lý thuyết đồ thị trong Hóa học"*, cùng phòng thí nghiệm của Giáo sư *Bartosz Grzybowski* tại Đại học Northwestern (Chicago) đã biểu diễn toàn bộ mạng lưới phân tử và phản ứng hóa học dưới dạng một đồ thị khổng lồ:

- **Nhân cứng của Hóa học hiện đại:** Chỉ khoảng 340 phân tử và 500 phản ứng cốt lõi đủ để tổng hợp gần 80% các hợp chất đang sử dụng trong công nghiệp hóa học.
- **Cấu trúc fractal và "sân bay trung tâm":** Đồ thị phản ứng có cấu trúc phân nhánh dạng *fractal*; một số phân tử đóng vai trò như "sân bay lớn" có rất nhiều liên kết (xu hướng phát triển bền vững), trong khi đa số phân tử khác giống như "sân bay địa phương" ít kết nối.
- **Phần mềm Chematica:** Được phát triển tại Đại học Northwestern nhằm tối ưu hóa quy trình tổng hợp hóa học theo nhiều tiêu chuẩn. Chẳng hạn, khi phân tích quy trình tổng hợp một dược phẩm chống *cholesterol* vốn gồm 19 giai đoạn, *Chematica* chỉ mất vài giây để tìm ra con đường mới rút gọn xuống còn 5 giai đoạn, giảm mạnh chi phí và thời gian sản xuất.
