---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 26 & Bài toán 28)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn, Lê Mai & Đoàn Cát Nhơn"
issue: 505
month: "07"
year: 2019
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/505/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 26
*Tìm các số nguyên $x, y$ thỏa mãn phương trình: $x^2 + xy + y^2 = x^2y^2$.* *(Nguyễn Đức Tấn — TP. Hồ Chí Minh)*

- **Cách 1.** Biến đổi $(x + y)^2 = xy(xy + 1)$. Vì $(x + y)^2$ là số chính phương còn $xy$ và $xy + 1$ là hai số nguyên liên tiếp nên $xy = 0$ hoặc $xy + 1 = 0$.
  + $xy = 0 \Rightarrow x^2 + y^2 = 0 \Leftrightarrow x = y = 0$.
  + $xy = -1 \Rightarrow (x; y) \in \{(1; -1), (-1; 1)\}$.
- **Cách 2.** Biến đổi $(2x + y)^2 = y^2(4x^2 - 3)$. Nếu $y = 0 \Rightarrow x = 0$. Nếu $y \ne 0 \Rightarrow 4x^2 - 3 = z^2$ ($z \in \mathbb{N}$) $\Rightarrow (|2x| + z)(|2x| - z) = 3 \Rightarrow |2x| = 2 \Leftrightarrow x = \pm 1$, suy ra $(1; -1), (-1; 1)$.
- **Cách 3.** Nếu $x = 0 \Rightarrow y = 0$. Với $x, y \ne 0$, đặt $d = \gcd(x, y)$, $x = x_1 d, y = y_1 d$ với $\gcd(x_1, y_1) = 1$. Khi đó $x_1^2 + x_1 y_1 + y_1^2 = d^2 x_1^2 y_1^2 \Rightarrow x_1 \mid y_1^2 \Rightarrow x_1 = \pm 1$; tương tự $y_1 = \pm 1$. Do vậy $d^2 \in \{1; 3\} \Rightarrow d = 1$, thử lại được $(1; -1), (-1; 1)$.
- **Cách 4.** Viết thành PT bậc hai theo $x$: $(y^2 - 1)x^2 - yx - y^2 = 0$. Xét $y = \pm 1$ cho $(-1; 1), (1; -1)$. Với $y \ne \pm 1$, $\Delta = y^2(4y^2 - 3)$ là số chính phương $\Rightarrow y = 0 \Rightarrow x = 0$.
- **Cách 5.** Không mất tính tổng quát giả sử $|x| \le |y|$. Ta có $x^2 y^2 = x^2 + xy + y^2 \le 3y^2$. Nếu $y = 0 \Rightarrow x = 0$; nếu $y \ne 0 \Rightarrow x^2 \le 3 \Rightarrow x = \pm 1$, suy ra $(1; -1), (-1; 1)$.
- **Cách 6.** Giả sử $|x| \le |y|$. Nếu $|x| = 0 \Rightarrow x = y = 0$; nếu $|x| = 1 \Rightarrow (1; -1), (-1; 1)$. Nếu $|x| \ge 2$ thì $1 = \dfrac{1}{y^2} + \dfrac{1}{xy} + \dfrac{1}{x^2} \le \dfrac{3}{4}$ (vô lý).
- **Cách 7.** Biến đổi $(2xy + 1)^2 - (2x + 2y)^2 = 1 \Leftrightarrow [(2xy + 1) + (2x + 2y)][(2xy + 1) - (2x + 2y)] = 1 \Rightarrow 2x + 2y = 0$ và $2xy + 1 = \pm 1$, suy ra $(0; 0), (1; -1), (-1; 1)$.

Vậy các nghiệm nguyên của PT là $(0; 0)$, $(1; -1)$, $(-1; 1)$.

## Bài toán 28 (Đề nghị)

*Cho $a, b$ là các số dương thỏa mãn $a + b = \dfrac{5}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{4}{a} + \dfrac{1}{4b}$.*
*(Đoàn Cát Nhơn — GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
