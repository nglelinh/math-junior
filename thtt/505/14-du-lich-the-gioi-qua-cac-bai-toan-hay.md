---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 34 & Bài 36)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Phùng Chí Tự"
issue: 505
month: "07"
year: 2019
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/505/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài 34 (Rumania Mathematical Olympiad, 2006)
*Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge a^2 + b^2 + c^2$ (1).*

**Lời giải.** Ta biến đổi (1) thành:

$$\frac{(a - 1)^2}{a^2} + \frac{(b - 1)^2}{b^2} + \frac{(c - 1)^2}{c^2} + 2(ab + bc + ca) + 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 12.$$

Ta chỉ cần chứng minh $ab + bc + ca + \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 6$ (2). Theo nguyên lý Dirichlet, trong ba số $a - 1, b - 1, c - 1$ có hai số có tích không âm, giả sử $(a - 1)(b - 1) \ge 0 \Leftrightarrow ab \ge a + b - 1$. Khi đó

$$\text{VT}(2) \ge \frac{4}{a + b} + \frac{1}{c} + a + b - 1 + c(3 - c) = \frac{4}{3 - c} + \frac{1}{c} + 2 + 2c - c^2 \quad (0 < c < 3).$$

Ta cần chứng minh $\dfrac{4}{3 - c} + \dfrac{1}{c} \ge c^2 - 2c + 4 \Leftrightarrow c^4 - 5c^3 + 10c^2 - 9c + 3 \ge 0 \Leftrightarrow (c - 1)^2(c^2 - 3c + 3) \ge 0$, luôn đúng.

**Cách giải ngắn gọn** *(bạn Trương Quang An — Quảng Ngãi)*: Vì $x + \dfrac{1}{x} \ge 2$ với mọi $x > 0$, nên

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} - (a^2 + b^2 + c^2) = \sum_{\text{cyc}} \left(\frac{1}{a} - a\right)\left(\frac{1}{a} + a\right) \ge 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - (a + b + c)\right) \ge 2\left(\frac{9}{a + b + c} - (a + b + c)\right) = 0.$$

Dấu "$=$" xảy ra $\Leftrightarrow a = b = c = 1$. *(Như Hoàng — Hà Nội)*

## Bài tập đề nghị — Bài 36

*Cho tam giác $ABC$ nội tiếp trong đường tròn $(O)$. $M$ là một điểm thuộc cung $\wideparen{BC}$ của đường tròn $(O)$ không chứa $A$. Gọi $D, E, H$ lần lượt là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Chứng minh rằng*

$$\frac{BC}{MD} = \frac{CA}{ME} + \frac{AB}{MH}.$$

*(Phùng Chí Tự — GV THPT Anhxtanh, Hà Nội)*
