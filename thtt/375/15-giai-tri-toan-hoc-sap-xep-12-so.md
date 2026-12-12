---
layout: thtt_article
title: "Giải đáp: Sắp xếp 12 số"
slug: "15-giai-tri-toan-hoc-sap-xep-12-so"
section: "Giải trí toán học"
author: "Đan Quỳnh"
issue: 375
month: "09"
year: 2008
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/375/15-giai-tri-toan-hoc-sap-xep-12-so/
---

*(Đề đăng trên THTT số 373, tháng 7.2008)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

Kí hiệu các số cần điền vào các hình tròn như ở Hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/15-hinh-1.svg' | relative_url }}" alt="Hình 1 — Kí hiệu 12 hình tròn">
  <figcaption>Hình 1</figcaption>
</figure>

- Gọi $T$ là tổng bốn số trong bốn hình tròn sao cho mỗi hình tiếp xúc với hai hình. Theo giả thiết có

$$T = 1 + a + c + 6 = c + 6 + g + h = g + h + k + 12 = b + c + e + g = 6 + d + h + i. \qquad (1)$$

Từ đó

$$3T = 4T - T = (1 + a + c + 6) + (g + h + k + 12) + (b + c + e + g) + (6 + d + h + i) - (c + 6 + g + h)$$

$$= 1 + a + b + c + 6 + d + e + g + h + i + k + 12 = 1 + 2 + \dots + 12 = \frac{12 \cdot 13}{2} = 78.$$

Suy ra $T = \dfrac{78}{3} = 26$.

- Gọi $S$ là tổng bốn số trong bốn hình tròn xếp theo hàng ngang (hoặc cột dọc). Theo giả thiết có

$$S = 1 + c + g + 12 = a + 6 + h + k = b + c + 6 + d = e + g + h + i. \qquad (2)$$

Từ đó và $(1)$ có $4S - 26 = 4S - T = 1 + 2 + \dots + 12 = 78$, suy ra $4S = 104$ nên $S = 26$.

- Từ $(1)$, $(2)$ và $T = S = 26$ có:
  - $13 = 1 + 12 = b + e = 6 + h$ $(3)$
  - $13 = c + g = a + k = d + i$ $(4)$
  - $1 + a = b + d = g + h$ $(5)$
  - $12 + k = e + i = c + 6$ $(6)$

Từ $(3)$ có ngay $h = 7$. Thay vào $(5)$ được $a = g + 6$ $(7)$; từ $(6)$ có $c = k + 6$ $(8)$; thay vào $(4)$ được $g + k = 7$ $(9)$.

Suy ra $(g; k)$ chỉ có thể bằng $(2; 5), (5; 2), (3; 4), (4; 3)$. Thay lần lượt vào $(3), (4), (5), (6)$ suy ra có **bốn nghiệm** ứng với các số $h, g, k, a, c, b, d, e, i$:

| $h$ | $g$ | $k$ | $a$ | $c$ | $b$ | $d$ | $e$ | $i$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 7 | 5 | 2 | 11 | 8 | 9 | 3 | 4 | 10 |
| 7 | 5 | 2 | 11 | 8 | 3 | 9 | 10 | 4 |
| 7 | 3 | 4 | 9 | 10 | 8 | 2 | 5 | 11 |
| 7 | 3 | 4 | 9 | 10 | 2 | 8 | 11 | 5 |

Hai nghiệm được thể hiện trên Hình 2 và Hình 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/15-hinh-2.svg' | relative_url }}" alt="Hình 2 — Nghiệm thứ nhất của bài toán sắp xếp 12 số">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/15-hinh-3.svg' | relative_url }}" alt="Hình 3 — Nghiệm thứ ba của bài toán sắp xếp 12 số">
  <figcaption>Hình 3</figcaption>
</figure>

*Các bạn có lời giải tốt được nhận tặng phẩm:* Nguyễn Thu Thủy (Yên Bái), Vũ Hồng Thái (Bắc Ninh), Vũ Minh Thắng, Lê Tiến Cường, Phạm Việt Hà (Hà Nội), Phan Thanh Hải (Hà Nam), Lê Hữu Nguyên (Thanh Hóa), Phan Bá Lộc (Nghệ An), Lê Nguyên Khánh (Quảng Ngãi), Nguyễn Bảo Nhi (Khánh Hòa).
