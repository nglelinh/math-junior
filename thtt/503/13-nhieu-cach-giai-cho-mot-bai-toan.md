---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 24 & Bài toán 26)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn, Lê Mai & Nguyễn Đức Tấn"
issue: 503
month: "05"
year: 2019
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/503/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Tiêu đề mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 24.** *Giải phương trình $2(x^2 + 2) = 5\sqrt{x^3 + 1}$. (1)*

**Lời giải.** Điều kiện: $x \ge -1$.

- **Cách 1 (Đặt ẩn phụ một ẩn).** Viết $(1) \Leftrightarrow 2(x + 1) + 2(x^2 - x + 1) = 5\sqrt{(x + 1)(x^2 - x + 1)}$. Vì $x = -1$ không là nghiệm, đặt $t = \sqrt{\dfrac{x + 1}{x^2 - x + 1}} > 0$ ta được $2t^2 - 5t + 2 = 0 \Leftrightarrow t = 2$ (vô nghiệm) hoặc $t = \dfrac{1}{2} \Leftrightarrow x^2 - 5x - 3 = 0 \Leftrightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 2 (Chia cho $x^2$, đặt $t = \dfrac{1}{x}$).** Đưa về $9t^4 - 16t^2 + 25t - 4 = 0 \Leftrightarrow (3t^2 + 5t - 1)(3t^2 - 5t + 4) = 0 \Rightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 3 (Đặt ẩn phụ hai ẩn).** Đặt $a = \sqrt{x + 1} > 0,\; b = \sqrt{x^2 - x + 1} > 0$, thu được $2a^2 + 2b^2 = 5ab \Leftrightarrow (2a - b)(a - 2b) = 0 \Rightarrow 2a = b \Leftrightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 4 (Đặt $a = x^2 + 2, b = x + 1$).** Thu được $2a = 5\sqrt{b(a - b)} \Leftrightarrow (4a - 5b)(a - 5b) = 0 \Rightarrow a = 5b \Leftrightarrow x^2 - 5x - 3 = 0 \Rightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 5 (Chia cho $x \neq 0$, đặt $a = x + \dfrac{1}{x}, b = \dfrac{1}{x}$).** Giải hai trường hợp $x > 0$ và $-1 \le x < 0$, thu được $a = 4b + 5 \Rightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 6 (Bình phương và phân tích nhân tử).** $(1) \Leftrightarrow 4x^4 - 25x^3 + 16x^2 - 9 = 0 \Leftrightarrow (x^2 - 5x - 3)(4x^2 - 5x + 3) = 0 \Rightarrow x = \dfrac{5 \pm \sqrt{37}}{2}$.
- **Cách 7 (Nhân liên hợp tạo nhân tử $x^2 - 5x - 3$).** Biến đổi $(1) \Leftrightarrow 2(x^2 - 5x - 3) = 5\sqrt{x + 1}\left(\sqrt{x^2 - x + 1} - 2\sqrt{x + 1}\right) \Leftrightarrow (x^2 - 5x - 3)\left[2 - \dfrac{5\sqrt{x + 1}}{\sqrt{x^2 - x + 1} + 2\sqrt{x + 1}}\right] = 0$.
- **Cách 8 (Nhân liên hợp tạo nhân tử $4x^2 - 5x + 3$).** Biến đổi $(1) \Leftrightarrow (4x^2 - 5x + 3)\left[1 - \dfrac{5\sqrt{x + 1}}{2\sqrt{x^2 - x + 1} + \sqrt{x + 1}}\right] = 0$.

Vậy phương trình có 2 nghiệm $x = \dfrac{5 \pm \sqrt{37}}{2}$.
— *Đoàn Cát Nhơn (Bình Định) & Lê Mai (Hà Nội).*

## Bài toán mới

**BÀI TOÁN 26.** *Tìm các số nguyên $x, y$ thỏa mãn phương trình $x^2 + xy + y^2 = x^2 y^2$.*
— *Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
