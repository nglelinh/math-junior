---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Hoàng Minh Quân, Cao Ngọc Toản"
issue: 482
month: "08"
year: 2017
magazine_pages: "42–44"
pages: [44, 45, 46]
lang: vi
permalink: /thtt/482/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán — THTT Số 482">
  <figcaption>Mục Nhiều cách giải cho một bài toán — Số 482 (08/2017)</figcaption>
</figure>

## Bài toán 4 (IMO 1995)

Cho ba số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:
$$\frac{1}{a^3(b+c)} + \frac{1}{b^3(c+a)} + \frac{1}{c^3(a+b)} \ge \frac{3}{2}. \qquad (1)$$

### Lời giải 1 (Dùng BĐT Cauchy–Schwarz dạng phân thức)

Viết lại mỗi phân thức dưới dạng $\dfrac{1}{a^3(b+c)} = \dfrac{\frac{1}{a^2}}{a(b+c)}$, áp dụng bất đẳng thức Schwarz:
$$\text{VT}(1) = \frac{\frac{1}{a^2}}{a(b+c)} + \frac{\frac{1}{b^2}}{b(c+a)} + \frac{\frac{1}{c^2}}{c(a+b)} \ge \frac{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2}{2(ab + bc + ca)}.$$
Vì $abc = 1$ nên $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = ab + bc + ca$. Do đó:
$$\text{VT}(1) \ge \frac{(ab + bc + ca)^2}{2(ab + bc + ca)} = \frac{ab + bc + ca}{2} \ge \frac{3\sqrt[3]{a^2b^2c^2}}{2} = \frac{3}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

### Lời giải 2 (Đổi biến $x = ab, y = bc, z = ca$)

Đặt $x = ab, y = bc, z = ca$ ($x, y, z > 0$ và $xyz = 1$). Ta có $a = \dfrac{1}{y}, b = \dfrac{1}{z}, c = \dfrac{1}{x}$ và:
$$\text{VT}(1) = \frac{1}{a^2(ab+ac)} + \frac{1}{b^2(bc+ba)} + \frac{1}{c^2(ca+cb)} = \frac{y^2}{z+x} + \frac{z^2}{x+y} + \frac{x^2}{y+z}.$$
Áp dụng BĐT Schwarz và AM–GM:
$$\frac{x^2}{y+z} + \frac{y^2}{z+x} + \frac{z^2}{x+y} \ge \frac{(x+y+z)^2}{2(x+y+z)} = \frac{x+y+z}{2} \ge \frac{3\sqrt[3]{xyz}}{2} = \frac{3}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1 \Leftrightarrow a = b = c = 1$.

### Lời giải 3 (Thay $1 = a^2b^2c^2$ và dùng Schwarz)

Vì $abc = 1$, thay $1 = a^2b^2c^2$ ở tử số, bất đẳng thức $(1)$ tương đương với:
$$\frac{a^2b^2}{c(a+b)} + \frac{b^2c^2}{a(b+c)} + \frac{c^2a^2}{b(c+a)} \ge \frac{3}{2}.$$
Áp dụng BĐT Schwarz và BĐT Cauchy:
$$\text{VT}(1) \ge \frac{(ab + bc + ca)^2}{2(ab + bc + ca)} = \frac{ab + bc + ca}{2} \ge \frac{3\sqrt[3]{a^2b^2c^2}}{2} = \frac{3}{2}.$$

### Lời giải 4 (Bất đẳng thức Bunyakovsky)

Áp dụng BĐT Bunyakovsky cho hai bộ số:
$$\bigl[a(b+c) + b(c+a) + c(a+b)\bigr]\left(\frac{b^2c^2}{a(b+c)} + \frac{c^2a^2}{b(c+a)} + \frac{a^2b^2}{c(a+b)}\right) \ge (bc + ca + ab)^2.$$
Suy ra $\text{VT}(1) \ge \dfrac{ab + bc + ca}{2} \ge \dfrac{3}{2}$.

### Lời giải 5 (Chọn điểm rơi với BĐT Cauchy)

Áp dụng BĐT Cauchy cho từng số hạng (dự đoán điểm rơi $a = b = c = 1$):
$$\frac{a^2b^2}{c(a+b)} + \frac{c(a+b)}{4} \ge ab, \qquad \frac{b^2c^2}{a(b+c)} + \frac{a(b+c)}{4} \ge bc, \qquad \frac{c^2a^2}{b(c+a)} + \frac{b(c+a)}{4} \ge ca.$$
Cộng vế theo vế ba bất đẳng thức trên ta được:
$$\frac{a^2b^2}{c(a+b)} + \frac{b^2c^2}{a(b+c)} + \frac{c^2a^2}{b(c+a)} \ge \frac{ab + bc + ca}{2} \ge \frac{3\sqrt[3]{a^2b^2c^2}}{2} = \frac{3}{2}.$$

### Lời giải 6 (Dùng tích vô hướng của hai vectơ trong $Oxyz$)

Trong không gian $Oxyz$, xét hai vectơ:
$$\overrightarrow{OA} = \bigl(\sqrt{a(b+c)},\; \sqrt{b(c+a)},\; \sqrt{c(a+b)}\bigr), \qquad \overrightarrow{OB} = \left(\frac{bc}{\sqrt{a(b+c)}},\; \frac{ca}{\sqrt{b(c+a)}},\; \frac{ab}{\sqrt{c(a+b)}}\right).$$
Ta có $\overrightarrow{OA}\cdot\overrightarrow{OB} = ab + bc + ca \le |\overrightarrow{OA}|\cdot|\overrightarrow{OB}|$, tức là:
$$ab + bc + ca \le \sqrt{2(ab+bc+ca)}\cdot \sqrt{\frac{b^2c^2}{a(b+c)} + \frac{c^2a^2}{b(c+a)} + \frac{a^2b^2}{c(a+b)}}.$$
Bình phương hai vế và rút gọn ta được $\text{VT}(1) \ge \dfrac{ab+bc+ca}{2} \ge \dfrac{3}{2}$.

## Bài toán 1' (Tổng quát hóa BĐT IMO 1995 — cũng là Lời giải 7)

Cho ba số thực dương $a, b, c$ thỏa mãn $abc = 1$ và số thực $\lambda \ge 2$. Chứng minh rằng:
$$\frac{1}{a^\lambda(b+c)} + \frac{1}{b^\lambda(c+a)} + \frac{1}{c^\lambda(a+b)} \ge \frac{3}{2}.$$

**Lời giải.** Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$ ($x, y, z > 0$, $xyz = 1$). Vế trái trở thành:
$$\frac{x^{\lambda-1}}{y+z} + \frac{y^{\lambda-1}}{z+x} + \frac{z^{\lambda-1}}{x+y}.$$
Do tính đối xứng, giả sử $x \ge y \ge z > 0$. Vì $\lambda \ge 2$ nên $x^{\lambda-2} \ge y^{\lambda-2} \ge z^{\lambda-2}$ và $\dfrac{1}{y+z} \ge \dfrac{1}{z+x} \ge \dfrac{1}{x+y}$, suy ra $\dfrac{x^{\lambda-2}}{y+z} \ge \dfrac{y^{\lambda-2}}{z+x} \ge \dfrac{z^{\lambda-2}}{x+y}$.

Áp dụng bất đẳng thức hoán vị hai lần:
$$\frac{x^{\lambda-1}}{y+z} + \frac{y^{\lambda-1}}{z+x} + \frac{z^{\lambda-1}}{x+y} \ge z\cdot\frac{x^{\lambda-2}}{y+z} + x\cdot\frac{y^{\lambda-2}}{z+x} + y\cdot\frac{z^{\lambda-2}}{x+y},$$
$$\frac{x^{\lambda-1}}{y+z} + \frac{y^{\lambda-1}}{z+x} + \frac{z^{\lambda-1}}{x+y} \ge y\cdot\frac{x^{\lambda-2}}{y+z} + z\cdot\frac{y^{\lambda-2}}{z+x} + x\cdot\frac{z^{\lambda-2}}{x+y}.$$
Cộng hai bất đẳng thức trên theo vế rồi chia cho $2$:
$$\frac{x^{\lambda-1}}{y+z} + \frac{y^{\lambda-1}}{z+x} + \frac{z^{\lambda-1}}{x+y} \ge \frac{1}{2}\left(x^{\lambda-2} + y^{\lambda-2} + z^{\lambda-2}\right) \ge \frac{3}{2}\sqrt[3]{x^{\lambda-2}y^{\lambda-2}z^{\lambda-2}} = \frac{3}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. Khi $\lambda = 3$, ta thu được lời giải thứ 7 cho Bài toán IMO 1995.

*(Hoàng Minh Quân — GV THPT Ngọc Tảo, Phúc Thọ, Hà Nội)*

## Bài toán đề nghị kỳ tới

**Bài toán 5.** Cho hình chữ nhật $ABCD$. Gọi $H$ là hình chiếu vuông góc của $B$ lên $AC$; $M$ và $N$ lần lượt là trung điểm của $AH$ và $CD$. Chứng minh rằng $BM \perp MN$.

*(Cao Ngọc Toản — GV THPT Tam Giang, Phong Điền, Thừa Thiên Huế)*
