---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 32 & Bài toán 34)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Phạm Duy Khánh, Lê Mai & Đoàn Cát Nhơn"
issue: 511
month: "01"
year: 2020
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/511/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 32

*Giải phương trình:*

$$x^2 - 4x - 8 + 4\sqrt{2x + 5} = 0 \quad (1).$$

**Lời giải.** ĐK: $x \ge -\dfrac{5}{2}$.

**Cách 1.** PT (1) $\Leftrightarrow -(2x + 5) + 4\sqrt{2x + 5} + x^2 - 2x - 3 = 0$.

$$\Delta'_{\sqrt{2x + 5}} = 4 + x^2 - 2x - 3 = x^2 - 2x + 1 = (x - 1)^2.$$

Vậy $(1) \Leftrightarrow \left[\begin{array}{l} \sqrt{2x + 5} = \dfrac{-2 + x - 1}{-1} = 3 - x \\ \sqrt{2x + 5} = \dfrac{-2 - x + 1}{-1} = x + 1 \end{array}\right.$
- $\sqrt{2x + 5} = 3 - x \Leftrightarrow \begin{cases} x \le 3 \\ x^2 - 8x + 4 = 0 \end{cases} \Leftrightarrow x = 4 - 2\sqrt{3}$.
- $\sqrt{2x + 5} = x + 1 \Leftrightarrow \begin{cases} x \ge -1 \\ x^2 = 4 \end{cases} \Leftrightarrow x = 2$.

Vậy phương trình (1) có hai nghiệm $x = 4 - 2\sqrt{3}$ và $x = 2$.

**Cách 2.** PT (1) $\Leftrightarrow 4 - 4\sqrt{2x + 5} + 2x + 5 = x^2 - 2x + 1 \Leftrightarrow \left(2 - \sqrt{2x + 5}\right)^2 = (x - 1)^2 \Leftrightarrow \sqrt{2x + 5} = 3 - x$ hoặc $\sqrt{2x + 5} = x + 1 \Leftrightarrow x = 4 - 2\sqrt{3}$ hoặc $x = 2$.

**Cách 3.** PT (1) $\Leftrightarrow (x + 1)^2 - 4(x + 1) = 2x + 5 - 4\sqrt{2x + 5}$. Đặt $u = x + 1, v = \sqrt{2x + 5}$, ta có $u^2 - 4u = v^2 - 4v \Leftrightarrow (u - v)(u + v - 4) = 0 \Leftrightarrow \sqrt{2x + 5} = x + 1$ hoặc $\sqrt{2x + 5} = 3 - x$, cho nghiệm $x = 2; x = 4 - 2\sqrt{3}$.

**Cách 4.** Đặt $\sqrt{2x + 5} = y$, ta có hệ $\begin{cases} x^2 - 4x - 8 = -4y \\ 2x + 5 = y^2 \end{cases} \Rightarrow x^2 - 2x - 3 = y^2 - 4y \Leftrightarrow (x - 1)^2 = (y - 2)^2 \Leftrightarrow y = 3 - x$ hoặc $y = x + 1$, suy ra $x = 4 - 2\sqrt{3}$ và $x = 2$.

**Cách 5.** $(1) \Leftrightarrow (x + 1)^2 - 6x - 9 = -4\sqrt{-4(x + 1) + 6x + 9}$. Đặt $y + 1 = \sqrt{-4(x + 1) + 6x + 9}$, ta có hệ:

$$\begin{cases} (x + 1)^2 - 6x - 9 = -4(y + 1) \\ (y + 1)^2 - 6x - 9 = -4(x + 1) \end{cases}$$

Trừ theo vế: $(x - y)(x + y + 2) = 4(x - y) \Leftrightarrow (x - y)(x + y - 2) = 0 \Leftrightarrow y = x$ hoặc $y = 2 - x$, cho nghiệm $x = 4 - 2\sqrt{3}$ và $x = 2$.

**Cách 6.** Đặt $\sqrt{2x + 5} = y + 1$, ta có hệ $\begin{cases} x^2 - 4x + 4y - 4 = 0 \\ y^2 + 2y - 2x - 4 = 0 \end{cases}$. Trừ theo vế: $(x - y)(x + y) - 2(x - y) = 0 \Leftrightarrow (x - y)(x + y - 2) = 0 \Leftrightarrow y = x$ hoặc $y = 2 - x$, thu được $x = 4 - 2\sqrt{3}$ và $x = 2$.

— *Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)*

*Nhận xét:* Ngoài $6$ cách giải của bạn Phạm Duy Khánh, Tòa soạn còn nhận được nhiều lời giải tốt từ Hà Nội, Hà Tĩnh, Quảng Trị, Bến Tre. — *Lê Mai (Hà Nội)*

## Bài toán 34 (Đề nghị)

*Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng:*

$$\frac{a}{(b + c)^2} + \frac{b}{(c + a)^2} + \frac{c}{(a + b)^2} \ge \frac{9}{4}.$$

— *Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
