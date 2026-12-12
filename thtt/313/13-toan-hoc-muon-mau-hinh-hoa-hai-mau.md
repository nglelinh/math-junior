---
layout: thtt_article
title: "Toán học muôn màu: Hình hoa hai màu — Giải đáp «Sàng nguyên tố trên bảng số bậc thang»"
slug: "13-toan-hoc-muon-mau-hinh-hoa-hai-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 313
month: "07"
year: 2003
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/313/13-toan-hoc-muon-mau-hinh-hoa-hai-mau/
---

## Hình hoa hai màu

Một họa sĩ thiết kế mĩ thuật muốn in hình hoa hai màu bằng cách in màu vàng một hình tròn trung tâm đường kính $a = 100\text{ mm}$ và in màu đỏ một số hình tròn nhỏ bằng nhau sao cho chúng phủ kín hình tròn trung tâm, những phần không giao nhau tạo thành các cánh hoa. Các cánh hoa có thể chồm lên nhau. Lúc đó hình tròn trung tâm có màu da cam.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/bia3-hinh-hoa-hai-mau.svg' | relative_url }}" alt="Hình 1: Hình hoa hai màu">
  <figcaption>Hình 1 — Hình hoa hai màu</figcaption>
</figure>

**Dành cho bạn đọc:**
1. $4$ hình tròn nhỏ phải có đường kính nhỏ nhất là bao nhiêu cm (chẳng hạn như hình 1) để chúng phủ kín được hình tròn trung tâm?
2. Bạn có thể sắp xếp $5$ hình tròn nhỏ đều có đường kính $b = 6,1\text{ cm}$ *(nguyên bản in 61cm)* để chúng phủ kín hình tròn trung tâm?

## Giải đáp: Sàng nguyên tố trên bảng số bậc thang

Trong bảng số bậc thang kiểu 2 (h. 2) (xem THTT số 309 tháng 3/2003) ta kí hiệu $S(m, n)$ là số của ô ở cột thứ $m$ (từ trái sang) và hàng thứ $n$ (từ trên xuống). Kí hiệu số $a, b, c$ trong bảng như hình 3, ta có các hệ thức sau:
$$a = S(m, n) = (n - 1)^2 + m \qquad (1)$$
$$b = S(m - 1, n + 1) = n^2 + m - 1 = S(m, n) + 2(n - 1) \qquad (2)$$
$$c = S(m + 1, n + 1) = n^2 + m + 1 = S(m, n) + 2n \qquad (3)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/bia3-bang-so-bac-thang.svg' | relative_url }}" alt="Hình 2: Bảng số bậc thang kiểu 2">
  <figcaption>Hình 2 — Bảng số bậc thang</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/bia3-o-a-b-c.svg' | relative_url }}" alt="Hình 3: Vị trí các ô a, b, c">
  <figcaption>Hình 3 — Kí hiệu các ô $a, b, c$</figcaption>
</figure>

Để tìm công thức tính các dãy số $B(x), C(x), D(x), E(x)$ với mỗi $i$ ta đặt $P_i(0) = S(i, 1) = S(i - 1, 2) = P_i(1)$, $P_i(3) = S(i - 2, 3)$, ... Từ $(1), (2)$ có $P_i(x) = S(i - x, x + 1) = S(i - x + 1, x) + 2(x - 1) = P_i(x - 1) + 2(x - 1)$. Tiếp tục như thế được:
$$P_i(x) = P_i(1) + 2[(x - 1) + (x - 2) + \dots + 1] \quad \text{hay} \quad P_i(x) = S(i - 1, 2) + x(x - 1).$$

Dãy số $B(x)$ ứng với $P_{11}(1) = S(10, 2) = 11$ nên $B(x) = x^2 - x + 11$ và lấy $10$ giá trị *nguyên tố* tương ứng với các giá trị nguyên liên tiếp $x = 0, 1, 2, \dots, 9$. Dãy số $C(x)$ ứng với $P_{17}(1) = S(16, 2) = 17$ nên $C(x) = x^2 - x + 17$ và lấy $16$ giá trị *nguyên tố* liên tiếp tương ứng với $x = 0, 1, 2, \dots, 15$. Tương tự, dãy số $D(x) = x^2 - x + 41$ lấy $40$ giá trị *nguyên tố* ứng với $x = 0, 1, 2, \dots, 39$ (Ơ-le tìm ra đa thức này). Dãy số $E(x) = x^2 - x + 33$ lấy $17$ giá trị *hợp số* ứng với $x = 9, 10, 11, \dots, 25$. Quan sát bảng ta cũng tìm được dãy số $F(x) = x^2 - x + 63$ lấy $29$ giá trị *hợp số* ứng với $x = 24, 25, \dots, 52$.

Để tìm công thức tính dãy số $A(x)$ với mỗi $j$ đặt $Q_j(0) = S(1, j)$, $Q_j(1) = S(2, j + 1)$, ... Từ $(1), (3)$ có $Q_j(x) = S(x + 1, j + x) = S(x, j + x - 1) + 2(j + x - 1) = Q_j(x - 1) + 2(j + x - 1)$. Tiếp tục như thế được $Q_j(x) = S(1, j) + x(x + 2j - 1)$. Dãy số $A(x)$ ứng với $S(1, 3) = 5$ nên $A(x) = x(x + 5) + 5$ với $x = 0, 1, 2, \dots$. Nếu đổi biến số có thể viết $A(x) = x(x - 1) - 1 = x^2 - x - 1$ với $x = 3, 4, 5, \dots$

Các bạn sau có lời giải tốt được nhận tặng phẩm:
1. Trương Ngọc Thảo, 2645/4 Lạc Long Quân, P. 10, Q. Tân Bình, TP. Hồ Chí Minh.
2. Trần Hoàng Tiến, 11A6, THPT Phụng Hiệp, Cần Thơ.

*PHI PHI*
