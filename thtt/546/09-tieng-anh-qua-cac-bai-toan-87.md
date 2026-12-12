---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 87 & Bài dịch số 85)"
slug: "tieng-anh-qua-cac-bai-toan-87"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
issue: 546
month: 12
year: 2022
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/546/tieng-anh-qua-cac-bai-toan-87/
---

## Bài số 87

**PROBLEM:** Given a polygon whose vertices have integer coordinates (lattice points). Show that its area is a rational number.

**Solution:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-09-1.svg' | relative_url }}" alt="Figure 1 và Figure 2: Đa giác lưới và tam giác ABC nội tiếp hình chữ nhật CEDF">
</figure>

It is enough to prove the statement for a triangle since we can always divide any polygon into several triangles.

And for the triangle $ABC$ we can extend to the rectangle $CEDF$ as shown in the Figure 2. It is clear that the vertices $C, E, D, F$ also have integer coordinates.

Therefore the areas of the rectangle $CEDF$ and the triangles $ABD, AFC, BEC$ are rational numbers. Hence so is the area of $ABC$.

**Remark:** We can have a beautiful formula for the areas of such polygons in terms of number of special points on lattice. It is Pick's theorem.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| *polygon* | đa giác |
| *rational number* | số hữu tỉ |
| *lattice points* | các điểm trên lưới (có tọa độ nguyên) |

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 85

**Bài toán.** Tìm đỉnh của parabol có phương trình $y = (x - 2)(x - 8)$.

**Lời giải.** Chúng ta biết rằng đường parabol có phương trình $y = ax^2 + bx + c$ ($a \ne 0$) có trục đối xứng là đường thẳng có phương trình $x = -\dfrac{b}{2a}$ và trục đối xứng này đi qua đỉnh của nó.

Ta cũng biết rằng nếu phương trình tương ứng $ax^2 + bx + c = 0$ có các nghiệm $x_1, x_2$ thì $x_1 + x_2 = -\dfrac{b}{a}$. Do đó, trong bài tập này trục đối xứng của parabol có phương trình là
$$x = -\dfrac{b}{2a} = \dfrac{x_1 + x_2}{2} = \dfrac{2 + 8}{2} = 5.$$

Tung độ đỉnh của parabol ở đề bài là $y = (5 - 2)(5 - 8) = -9$. Vậy tọa độ đỉnh của parabol ở đề bài là $(5; -9)$.

*Nhận xét.* Bạn Trần Thị Thanh Thư (12 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) có bài dịch tương đối tốt. — *Hồ Hải (Hà Nội)*
