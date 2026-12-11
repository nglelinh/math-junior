---
layout: thtt_article
title: "Giải trí toán học: Lễ sinh nhật mèo Đôrêmon — Bài toán về điền số — Đố vui máy tính"
slug: "04-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Đào Trọng Quang, Nguyễn Dũng"
issue: 201
month: "3"
year: 1994
magazine_pages: "9, 11"
pages: "9, 11"
lang: vi
permalink: /thtt/201/04-giai-tri-toan-hoc/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/201/photos/giai-tri-toan-hoc.webp' | relative_url }}" alt="Mục Giải trí toán học">
</figure>

## Giải đáp bài: Lễ sinh nhật mèo Đôrêmon

*Tác giả: Bình Phương*

Từ nhận xét của Đôrêmon suy ra cách mỗi vị mèo cộc một vị thì có một vị mèo cộc. Vậy có dãy gồm cộc ($C$) và không cộc ($K$) như sau:

$$\dots * C * C * K * C * C * K * C * C * K * \dots$$

Như vậy giữa 333 vị khách ngồi cách một sẽ có 222 mèo cộc. Bởi vì đa số khách là cộc đuôi cho nên dãy cũng sẽ như thế đối với số mèo còn lại (ghi dấu $*$). Nghĩa là có cả thảy 444 mèo cộc đuôi.

Dãy được sắp xếp như sau:

$$\dots CCCCKKCCCCKKCCCCKK \dots$$

Ta nhận thấy dãy có chu kì 6: $CCCCKK$. Vậy có thể sắp xếp 666 vị khách ngồi quanh bàn tròn.

---

## Bài toán về điền số

*Sưu tầm: Đào Trọng Quang*

Điền các chữ số từ 1 đến 9 vào 9 ô của bảng dưới đây, sao cho:

- Số có ba chữ số nằm ở hàng ngang giữa bằng tổng của hai số (có ba chữ số) của hai hàng còn lại.
- Số có ba chữ số nằm ở cột giữa bằng tổng của hai số (có ba chữ số) của hai cột còn lại.

Biết rằng tổng 3 chữ số của hàng giữa và của cột giữa đều bằng 18.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-06-dien-so-3x3.svg' | relative_url }}" alt="Bảng 3×3 bài toán điền số từ 1 đến 9">
  <figcaption>Bảng $3 \times 3$ điền các chữ số từ $1$ đến $9$</figcaption>
</figure>

---

## Đố vui máy tính

*Tác giả: Nguyễn Dũng (tr. 11)*

Máy tính bỏ túi thô sơ có nút bấm căn bậc hai, cho giá trị gần đúng thiếu của căn bậc hai với 8 chữ số. Nếu bình phương căn thiếu của số $N$ lên, ta không được $N$.

Thí dụ, bấm `[5]` `[\sqrt{}]` ta được căn thiếu của 5 là `2,2360679` rồi ấn tiếp `[×]` `[=]` ta được bình phương thiếu của nó là `4,9999996`.

Hãy tìm một số mà *bình phương bằng máy tính* đúng bằng $10$.

**Đáp:** Hãy bấm `[10]` `[÷]` `[\sqrt{}]` `[×]` `[=]`.

Số phải tìm là `3,1622777` xuất hiện sau khi bấm `[×]`, và số `10` xuất hiện sau khi bấm `[=]`.
