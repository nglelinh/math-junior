---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Viết số vào hình tròn» — Sinh năm nào?"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Đoàn Kim Sang"
issue: 264
month: "06"
year: 1999
magazine_pages: "24"
pages: "24"
lang: vi
permalink: /thtt/264/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Viết số vào hình tròn»

Giả sử trong hai hình quạt kề nhau ta viết hai số $a, b$ và trong hai hình quạt đối xứng qua tâm hình tròn viết hai số $a', b'$ thì theo giả thiết phải có: $a + b = a' + b'$. Giả sử $a > a'$ thì $b' > b$ và $a - a' = b' - b$. Từ đó suy ra hiệu số dương của mỗi cặp số đối xứng là một số không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-14-vong-tron-giai.svg' | relative_url }}" alt="Hình tròn chia 10 hình quạt với các cặp số đối xứng">
  <figcaption>Minh họa các cặp hình quạt đối xứng qua tâm</figcaption>
</figure>

Kí hiệu các số được viết từ $1$ đến $10$ là $a_i$ và $a'_i$, $a_i > a'_i$ ($i = 1, 2, 3, 4, 5$), ta có:
$$a_1 - a'_1 = a_2 - a'_2 = a_3 - a'_3 = a_4 - a'_4 = a_5 - a'_5 = k.$$

Nếu $k$ chẵn thì cặp $a_i, a'_i$ phải cùng chẵn hay cùng lẻ nên không thể có $5$ số chẵn, $5$ số lẻ. Mặt khác $k$ phải nhỏ hơn các số $a_1, a_2, a_3, a_4, a_5$ nên $k$ chỉ có thể lấy giá trị là $1, 3, 5$. Thử thấy $k = 3$ không thỏa mãn.

- Với $k = 1$ có các cặp $(1, 2),\, (3, 4),\, (5, 6),\, (7, 8),\, (9, 10)$.
- Với $k = 5$ có các cặp $(1, 6),\, (2, 7),\, (3, 8),\, (4, 9),\, (5, 10)$.

Xét $k = 1$. Vì các số nằm trên vòng tròn nên không mất tính tổng quát, đầu tiên ta chọn cố định cặp $(1, 2)$ và xét các số đứng kề theo chiều kim đồng hồ. Số đứng kề với $a'_1 = 1$ phải là số lớn trong $4$ cặp số còn lại nên có $4$ cách chọn, gọi số đó là $a_2$. Số đứng kề với $a_2$ phải là số nhỏ trong $3$ cặp số còn lại nên có $3$ cách chọn, gọi số đó là $a'_3$. Số đứng kề $a'_3$ phải là số lớn trong $2$ cặp số còn lại nên có $2$ cách chọn, gọi số đó là $a_4$. Số đứng kề $a_4$ phải là số nhỏ trong $1$ cặp số còn lại nên có $1$ cách chọn. Như vậy có $4 \cdot 3 \cdot 2 \cdot 1 = 4! = 24$ cách viết.

Tương tự với $k = 5$ có $24$ cách viết. Tổng cộng là $48$ cách viết số vào hình tròn.

### Thí dụ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-14-vong-tron-vi-du.svg' | relative_url }}" alt="Các thí dụ cách viết số vào hình tròn cho k = 1 và k = 5">
  <figcaption>Các thí dụ minh họa với $k = 1$ và $k = 5$</figcaption>
</figure>

**Nhận xét.**
1. Hai bạn Cao Ngọc Cường (9A, Diễn Thọ, Diễn Châu, Nghệ An) và Phạm Minh Tuấn ($11\text{A}_1$, chuyên thị xã Cao Lãnh, Đồng Tháp) có đáp án là $48$ cách viết số. Bạn Tuấn in ra đủ $48$ cách viết. Bạn Trần Minh Quang (10T, ĐHSP Vinh, Nghệ An) đã cho một chương trình máy tính để viết ra $42$ cách. Bạn Tô Thị Xâm (T3, ĐHSP Quy Nhơn, Bình Định) nêu hướng giải và $48$ cách viết. Bạn Đặng Bình Phương (Nam Định) đưa ra được $32$ cách viết số; các bạn Phạm Thanh Bình (Hải Phòng), Lê Thị Hòa (Hà Tây), Phạm Cung Sơn (Nghệ An), Huỳnh Anh Vũ (Đà Nẵng) đã đưa ra được $24$ cách viết.
2. Rất nhiều bạn gửi đáp án đúng với số lượng từ $1$ cho đến $20$ cách viết.

*BÌNH PHƯƠNG*

---

## Sinh năm nào?

Trong đợt hội giảng toàn tỉnh vừa qua các học sinh làm quen với một cô giáo dạy toán và muốn biết tuổi của cô. Cô giáo nói: *"Nếu đọc ngược số năm sinh của tôi thì được một số có $4$ chữ số. Lấy số đó trừ đi số năm sinh của tôi thì được một kết quả lớn gấp $2$ lần kết quả khi ta cũng làm như thế với năm tôi $16$ tuổi"*.

Em nào giỏi toán hãy giải đáp hộ.

*ĐOÀN KIM SANG*
