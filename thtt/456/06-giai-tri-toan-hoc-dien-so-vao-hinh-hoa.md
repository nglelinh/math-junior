---
layout: thtt_article
title: "Giải đáp: Điền số vào hình hoa (Số 450)"
slug: "06-giai-tri-toan-hoc-dien-so-vao-hinh-hoa"
section: "Giải trí toán học"
author: "Phi Phi (Hà Nội)"
issue: 456
month: "06"
year: 2015
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/456/06-giai-tri-toan-hoc-dien-so-vao-hinh-hoa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

*(Đề đăng trên TH&amp;TT số 450, tháng 12 năm 2014)*

Kí hiệu các số trong các ô tròn như ở Hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giaitri-h1.svg' | relative_url }}" alt="Hình 1 — Kí hiệu các ô tròn trên hình hoa">
  <figcaption>Hình 1</figcaption>
</figure>

Từ giả thiết ta có $m = a' + b' + c' + d' = 40$ (1). Đặt $n = a + b + c + d$ và $p = e + g + h + k$. Xét tổng các số nằm trên sáu vòng tròn ta có $3(m + 10) + 2(n + 9) + (p + 15) = 50 \cdot 6$, hay $3m + 2n + p = 237$ (2). Từ (1) và (2) suy ra $2n + p = 117$ (3).

Tổng tất cả các số được điền là $4 + 5 + \dots + 18 = 165 = m + n + p + 15 + 10 + 9$, kết hợp (1) suy ra $n + p = 91$. Thay vào (3) tìm được $n = 26$ và $p = 65$ (4).

Thay (4) vào (2) được $m + 2(a' + b' + a + b) + 2(c + c' + h) + 2(d + d' + k) + e + g = 237 + h + k$, từ đó $40 + 2 \cdot 35 + 2 \cdot 31 + 2 \cdot 31 + e + g = 237 + h + k$, tức là $e + g = 3 + h + k$ (5). Kết hợp với $p = e + g + h + k = 65$ suy ra $e + g = 34 = 18 + 16$ và $h + k = 31 = 17 + 14$.

- Với $e = 16, g = 18$ và $h = 17, k = 14$, suy ra $c + c' = 14$, $d + d' = 17$, $a + a' = 17$, $b + b' = 18$. Kết hợp với (1), (4) thu được hai nghiệm $(e, g, h, k, c, c', d, d', a, a', b, b')$:
  $$(16, 18, 17, 14, 6, 8, 4, 13, 5, 12, 11, 7) \quad \text{và} \quad (16, 18, 17, 14, 6, 8, 5, 12, 4, 13, 11, 7).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giaitri-h2.svg' | relative_url }}" alt="Hình 2 — Một nghiệm của bài toán điền số vào hình hoa">
  <figcaption>Hình 2</figcaption>
</figure>

- Với $e = 16, g = 18$ và $h = 14, k = 17$: không thỏa mãn (1).
- Với $e = 18, g = 16$: đối xứng qua trục thẳng đứng đi qua các ô $15, 10, 9$ cho thêm $2$ nghiệm nữa.

Vậy bài toán có tất cả **bốn nghiệm**.
