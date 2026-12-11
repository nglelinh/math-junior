---
layout: thtt_article
title: "Khai thác một bài toán bất đẳng thức"
slug: "08-khai-thac-mot-bai-toan-bat-dang-thuc"
section: "Bạn đọc tìm tòi"
author: "Tôn Thất Hiệp (GV THPT Phan Đăng Lưu, Thừa Thiên – Huế)"
issue: 354
month: "12"
year: 2006
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/354/08-khai-thac-mot-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/photos/banner-bdtt.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

> *Trong bài viết này chúng tôi đưa ra một bài toán bất đẳng thức quen thuộc và giải nó; đồng thời sử dụng các phép suy luận như đặc biệt hóa, tổng quát hóa, tư duy phân tích và tổng hợp để hình thành nên các bài toán mới và nêu cách giải chúng. Trong bài này kí hiệu $e = \displaystyle\lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^n \approx 2{,}71$.*

### Bài toán 1

*Cho hai số thực $x, y$ thỏa mãn $x > y \ge e$. Chứng minh rằng $y^x > x^y$.*

**Lời giải.** Ta có $y^x > x^y \iff \dfrac{\ln y}{y} > \dfrac{\ln x}{x}$. Xét hàm số $f(t) = \dfrac{\ln t}{t},\; t \in [e; +\infty)$. Ta có $f'(t) = \dfrac{1 - \ln t}{t^2}$, $f'(t) = 0 \iff t = e$ và $f'(t) < 0$ với $t > e$, suy ra $f(t)$ nghịch biến trên $[e; +\infty)$. Vì vậy với $x > y \ge e$ thì $f(y) > f(x) \iff \dfrac{\ln y}{y} > \dfrac{\ln x}{x} \iff y^x > x^y$. $\blacksquare$

**Lời bình.** Áp dụng Bài toán 1 cho $m, n \in \mathbb{N}$ với $m > n \ge 3$ thì $n^m > m^n$. Vấn đề đặt ra: có tồn tại số $a$ lớn nhất để $n^m \ge m^n + a,\; \forall m, n \in \mathbb{N},\; m > n \ge 3$ hay không?

### Bài toán 2

- **a)** *Tìm $a$ lớn nhất sao cho $3^m \ge m^3 + a,\; \forall m \in \mathbb{N},\; m \ge 4$.*
- **b)** *Tìm $a$ lớn nhất sao cho $n^{n+1} \ge (n + 1)^n + a,\; \forall n \in \mathbb{N},\; n \ge 3$.*

**Lời giải.**

**a)** Xét dãy số $(u_m)$ với $u_m = 3^m - m^3,\; m \ge 4$. Đặt $T_m = u_{m+1} - u_m = 2 \cdot 3^m - 3m^2 - 3m - 1$. Ta chứng minh $T_m > 0,\; \forall m \ge 4$ bằng quy nạp:
- Với $m = 4$, $T_4 = 17 > 0$.
- Giả sử $T_m > 0$ ($m \ge 4$), khi đó $T_{m+1} = 2 \cdot 3^{m+1} - 3(m + 1)^2 - 3(m + 1) - 1 = 3T_m + (6m^2 - 4) > 0$.

Do đó $(u_m)$ tăng, suy ra $u_m \ge u_4 = 17 \implies 3^m \ge m^3 + 17,\; \forall m \ge 4$. Nếu $a_0 > 17$ thì với $m = 4$ ta có $3^4 \ge 4^3 + a_0 \implies a_0 \le 17$, vô lí. Vậy $a = 17$ là lớn nhất.

**b)** Xét dãy số $(v_n)$ với $v_n = n^{n+1} - (n + 1)^n,\; n \ge 3$. Ta chứng minh $v_{n+1} > v_n$:

$$(n + 1)^{n+2} - (n + 2)^{n+1} > n^{n+1} - (n + 1)^n \iff (n + 1)^{n+1}\left(n + 1 + \frac{1}{n + 1}\right) > (n + 2)^{n+1} + n^{n+1}$$

$$\iff n + 1 + \frac{1}{n + 1} > \left(1 + \frac{1}{n + 1}\right)^{n+1} + \left(1 - \frac{1}{n + 1}\right)^{n+1}. \qquad (1)$$

Thật vậy, ta có:

$$\left(1 + \frac{1}{n + 1}\right)^{n+1} = 2 + \sum_{k=2}^{n+1} \frac{(n + 1)!}{k!(n + 1 - k)!(n + 1)^k} < 2 + \sum_{k=2}^{n+1} \frac{1}{k!} < 2 + \sum_{k=2}^{n+1} \frac{1}{(k - 1)k} = 3 - \frac{1}{n + 1} < 3.$$

Mặt khác $\left(1 - \dfrac{1}{n + 1}\right)^{n+1} < 1$, suy ra vế phải của (1) nhỏ hơn $4 < n + 1 + \dfrac{1}{n + 1}$ với mọi $n \ge 3$. Vậy $(v_n)$ là dãy tăng, suy ra $v_n \ge v_3 = 17$, tức $n^{n+1} \ge (n + 1)^n + 17$. Do $v_3 = 17$ nên $a = 17$ là giá trị lớn nhất.

### Bài toán 3

*Tìm $a$ lớn nhất sao cho $n^m \ge m^n + a,\; \forall m, n \in \mathbb{N},\; m > n \ge 3$.*

**Hướng dẫn.** Với mỗi $n \in \mathbb{N},\; m > n \ge 3$, xét hàm số $f(x) = n^x - x^n,\; x \in [n; +\infty)$; chứng minh $f(x)$ là hàm số tăng trên $(n; +\infty)$. Từ đó kết hợp Bài toán 2b tìm được $a = 17$.

### Bài toán 4

*Tìm tất cả các nghiệm nguyên $(m; n)$ của phương trình $n^m = m^n + 17$.*

**Đáp số:** Phương trình có ba nghiệm nguyên $(m; n)$ là $(1; 18)$, $(4; 3)$ và $(-16; 1)$.
