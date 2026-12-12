---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 27)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội) & Ngô Văn Thái (Thái Bình)"
issue: 498
month: "12"
year: 2018
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/498/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 496, tháng 10/2018.

## Bài 27 *(Singapore – National Team Test 2001–2002)*

*Cho các số thực dương $x_1, x_2, x_3$. Chứng minh rằng:*

$$\dfrac{(x_1^2 + x_2^2 + x_3^2)^3}{(x_1^3 + x_2^3 + x_3^3)^2} \le 3. \qquad (1)$$

### Cách 1 *(dùng BĐT Bunyakovsky)*

Áp dụng BĐT Bunyakovsky ta có:

$$\left(\sqrt{x_1^3}\cdot\sqrt{x_1} + \sqrt{x_2^3}\cdot\sqrt{x_2} + \sqrt{x_3^3}\cdot\sqrt{x_3}\right)^2 \le \left(x_1^3 + x_2^3 + x_3^3\right)\left(x_1 + x_2 + x_3\right)$$

$$\Leftrightarrow (x_1^2 + x_2^2 + x_3^2)^2 \le (x_1^3 + x_2^3 + x_3^3)(x_1 + x_2 + x_3) \Leftrightarrow \dfrac{(x_1^2 + x_2^2 + x_3^2)^4}{(x_1 + x_2 + x_3)^2} \le (x_1^3 + x_2^3 + x_3^3)^2. \qquad (2)$$

Mặt khác, cũng theo BĐT Bunyakovsky ta có:

$$(1\cdot x_1 + 1\cdot x_2 + 1\cdot x_3)^2 \le (1^2 + 1^2 + 1^2)(x_1^2 + x_2^2 + x_3^2) \Leftrightarrow (x_1 + x_2 + x_3)^2 \le 3(x_1^2 + x_2^2 + x_3^2). \qquad (3)$$

Từ $(2)$ và $(3)$ suy ra

$$(x_1^3 + x_2^3 + x_3^3)^2 \ge \dfrac{(x_1^2 + x_2^2 + x_3^2)^4}{3(x_1^2 + x_2^2 + x_3^2)} \Leftrightarrow \dfrac{(x_1^2 + x_2^2 + x_3^2)^3}{(x_1^3 + x_2^3 + x_3^3)^2} \le 3.$$

Dấu "$=$" xảy ra khi $x_1 = x_2 = x_3$.

### Cách 2 *(dùng BĐT Holder)*

Nhắc lại BĐT Holder: Với $p, q > 1$ và $\dfrac{1}{p} + \dfrac{1}{q} = 1$, cùng $2n$ số thực dương $a_i, b_i$, ta có $\sum\limits_{i=1}^n a_i b_i \le \left(\sum\limits_{i=1}^n a_i^p\right)^{\frac{1}{p}}\left(\sum\limits_{i=1}^n b_i^q\right)^{\frac{1}{q}}$.

Áp dụng với $p = 3,\; q = \dfrac{3}{2},\; n = 3,\; a_1 = a_2 = a_3 = 1,\; b_i = x_i^2$, ta có:

$$x_1^2 + x_2^2 + x_3^2 \le 3^{\frac{1}{3}}\left(x_1^3 + x_2^3 + x_3^3\right)^{\frac{2}{3}} \Leftrightarrow \dfrac{(x_1^2 + x_2^2 + x_3^2)^3}{(x_1^3 + x_2^3 + x_3^3)^2} \le 3.$$

### Cách 3 *(dùng BĐT Cauchy)*

Ta có $(1)$ tương đương với:

$$\left(x_1^6 + 2x_1^3 x_2^3 - 3x_1^4 x_2^2\right) + \left(x_1^6 + 2x_1^3 x_3^3 - 3x_1^4 x_3^2\right) + \left(x_2^6 + 2x_2^3 x_1^3 - 3x_2^4 x_1^2\right)$$

$$+ \left(x_2^6 + 2x_2^3 x_3^3 - 3x_2^4 x_3^2\right) + \left(x_3^6 + 2x_3^3 x_1^3 - 3x_3^4 x_1^2\right) + \left(x_3^6 + 2x_3^3 x_2^3 - 3x_3^4 x_2^2\right)$$

$$+ 2\left(2x_1^3 x_2^3 + 2x_1^3 x_3^3 + 2x_2^3 x_3^3 - 6x_1^2 x_2^2 x_3^2\right) \ge 0. \qquad (4)$$

Ta có $x_1^6 + 2x_1^3 x_2^3 = x_1^6 + x_1^3 x_2^3 + x_1^3 x_2^3 \ge 3\sqrt[3]{x_1^6 \cdot x_1^3 x_2^3 \cdot x_1^3 x_2^3} = 3x_1^4 x_2^2$. Do đó ngoặc thứ nhất không âm. Chứng minh tương tự cho các ngoặc còn lại trong tổng, thì BĐT $(4)$ luôn đúng, do đó BĐT $(1)$ đúng.

*Nhận xét.* Ngoài 3 cách trên, bài này còn có thể giải bằng BĐT Jensen, BĐT Schwarz... *(Hoan nghênh các bạn gửi lời giải đúng từ Hà Nội, Bắc Ninh, Quảng Ngãi, Thừa Thiên Huế.)* — *Như Hoàng (Hà Nội)*

## Bài tập đề nghị *(gửi lời giải trước ngày 31.1.2019)*

**Bài 27.** Cho ba số thực dương $a, b, c$. Chứng minh rằng:

$$\dfrac{ab}{c(c + a)} + \dfrac{bc}{a(a + b)} + \dfrac{ca}{b(b + c)} \ge \dfrac{a}{c + a} + \dfrac{b}{a + b} + \dfrac{c}{b + c}.$$

*Ngô Văn Thái (Thái Bình)*
