---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Bài 43 & Bài tập đề nghị 45"
slug: 12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-43
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 514
month: "04"
year: 2020
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/514/12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-43/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài 43 *(2000 Beijing Math Contest — Đề nghị ở TH&TT số 510, tháng 12/2019)*

*Gọi $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tam giác $ABC$. Chứng minh rằng*

$$\frac{\cos A}{\sin^2 A} + \frac{\cos B}{\sin^2 B} + \frac{\cos C}{\sin^2 C} \ge \frac{R}{r}.$$

**Lời giải.** Kí hiệu $a = BC, b = CA, c = AB$ và $p = \dfrac{a + b + c}{2}$. Theo định lý sin có $R = \dfrac{a}{2\sin A} = \dfrac{b}{2\sin B} = \dfrac{c}{2\sin C}$, và từ công thức diện tích $S = \dfrac{abc}{4R} = pr$ suy ra $abc = 4Rrp$.

Nhận xét: Với mọi $x, y > 0$, $(x^2 - y^2)\left(\dfrac{1}{x} - \dfrac{1}{y}\right) \le 0 \Rightarrow \dfrac{x^2}{y} + \dfrac{y^2}{x} \ge x + y$ (1).

Theo định lý cosin và định lý sin:

$$\frac{\cos A}{\sin^2 A} = \frac{b^2 + c^2 - a^2}{2bc} : \frac{a^2}{4R^2} = \frac{2R^2}{abc} \cdot \frac{b^2 + c^2 - a^2}{a} = \frac{R}{2rp}\left(\frac{b^2}{a} + \frac{c^2}{a} - a\right).$$

Tương tự:

$$\frac{\cos B}{\sin^2 B} = \frac{R}{2rp}\left(\frac{c^2}{b} + \frac{a^2}{b} - b\right), \qquad \frac{\cos C}{\sin^2 C} = \frac{R}{2rp}\left(\frac{a^2}{c} + \frac{b^2}{c} - c\right).$$

Cộng theo vế ba đẳng thức trên và áp dụng (1):

$$\begin{aligned}
\frac{\cos A}{\sin^2 A} + \frac{\cos B}{\sin^2 B} + \frac{\cos C}{\sin^2 C} &= \frac{R}{2rp}\left(\frac{b^2}{a} + \frac{a^2}{b} + \frac{c^2}{b} + \frac{b^2}{c} + \frac{a^2}{c} + \frac{c^2}{a} - a - b - c\right) \\
&\ge \frac{R}{2rp}\big((a + b) + (b + c) + (c + a) - a - b - c\big) = \frac{R}{2rp} \cdot 2p = \frac{R}{r}.
\end{aligned}$$

*Nhận xét (Như Hoàng):* BĐT (1) là hệ quả trực tiếp của BĐT Schwarz; nhiều bạn đọc ở Điện Biên, Thừa Thiên Huế, Bến Tre, Hà Nội, Hưng Yên, Quảng Bình, Quảng Trị giải đúng theo hướng này.

## Bài tập đề nghị *(Gửi lời giải trước ngày 31/5/2020)*

**Bài 45.** Cho $x, y, z$ là các số thực thỏa mãn $3x + y + 2z \ge 3$ và $-x + 2y + 4z \ge 5$. Tìm giá trị nhỏ nhất của $7x + 5y + 10z$.
— *Khánh Hữu (Hà Nội)*
