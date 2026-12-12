---
layout: thtt_article
title: "Ứng dụng một đẳng thức trong chứng minh bất đẳng thức"
slug: "10-ung-dung-mot-dang-thuc-trong-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)"
issue: 537
month: 3
year: 2022
magazine_pages: "39–42"
pages: "39–42"
lang: vi
permalink: /thtt/537/10-ung-dung-mot-dang-thuc-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trước đây trên Tạp chí Toán học và Tuổi trẻ có bài ứng dụng của đẳng thức
$$(a + b + c)(ab + bc + ca) = (a + b)(b + c)(c + a) + abc$$
vào giải toán chứng minh BĐT. Trong bài viết này tác giả tiếp tục khai thác đẳng thức trên vào bài toán chứng minh BĐT. Từ đẳng thức trên có thể viết lại dưới hai dạng tương đương sau:

- **Dạng 1:** $\dfrac{a + b}{c} + \dfrac{b + c}{a} + \dfrac{c + a}{b} + 2 = \dfrac{a + b}{c} \cdot \dfrac{b + c}{a} \cdot \dfrac{c + a}{b}$.
- **Dạng 2:** $\dfrac{ab}{(c + a)(c + b)} + \dfrac{bc}{(a + b)(a + c)} + \dfrac{ca}{(b + c)(b + a)} + \dfrac{2abc}{(a + b)(b + c)(c + a)} = 1$.

Bây giờ chúng ta đi tìm hiểu ứng dụng của hai dạng trên thông qua một số thí dụ sau.

## 1. Ứng dụng trong đổi biến số để chứng minh bất đẳng thức

### a) Ứng dụng của dạng 1

**Thí dụ 1.** *Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z + 2 = xyz$, chứng minh rằng*
$$\frac{1}{\sqrt{x + 4}} + \frac{1}{\sqrt{y + 4}} + \frac{1}{\sqrt{z + 4}} \le \sqrt{\frac{3}{2}} \quad (1).$$

**Chứng minh.** Từ giả thiết $x + y + z + 2 = xyz$ tồn tại các số thực dương $a, b, c$ sao cho $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$. Ta có:
$$(1) \Leftrightarrow \sqrt{\frac{a}{4a + b + c}} + \sqrt{\frac{b}{4b + c + a}} + \sqrt{\frac{c}{4c + a + b}} \le \sqrt{\frac{3}{2}}.$$
Áp dụng BĐT Bunyakovsky ta có:
$$\text{VT} \le \sqrt{3\left(\frac{a}{4a + b + c} + \frac{b}{4b + c + a} + \frac{c}{4c + a + b}\right)}.$$
Ta cần chứng minh $\sum \dfrac{a}{4a + b + c} \le \dfrac{1}{2} \Leftrightarrow \sum \dfrac{b + c}{4a + b + c} \ge 1$. Áp dụng BĐT Schwarz:
$$\sum \frac{(b + c)^2}{(b + c)^2 + 4a(b + c)} \ge \frac{4(a + b + c)^2}{2(a^2 + b^2 + c^2) + 10(ab + bc + ca)} = \frac{2(a + b + c)^2}{(a + b + c)^2 + 3(ab + bc + ca)} \ge 1 \quad (\text{đpcm}).$$

**Thí dụ 2.** *Cho các số thực $a, b, c > 1$ thỏa mãn $a + b + c + 2 = abc$. Chứng minh rằng*
$$bc\sqrt{a^2 - 1} + ca\sqrt{b^2 - 1} + ab\sqrt{c^2 - 1} \le \frac{3\sqrt{3}}{2}abc.$$

**Chứng minh.** Từ giả thiết tồn tại $x, y, z > 0$ sao cho $a = \dfrac{y + z}{x},\ b = \dfrac{z + x}{y},\ c = \dfrac{x + y}{z}$. Do $a, b, c > 1$ nên $x, y, z$ là độ dài ba cạnh một tam giác. BĐT tương đương:
$$\sum \sqrt{1 - \frac{1}{a^2}} \le \frac{3\sqrt{3}}{2} \Leftrightarrow \sum \frac{\sqrt{3(x + y + z)(y + z - x)}}{y + z} \le \frac{9}{2}.$$
Theo BĐT Cauchy: $\sqrt{3(x + y + z)(y + z - x)} \le 2(y + z) - x$, suy ra $\text{VT} \le 6 - \left(\dfrac{x}{y + z} + \dfrac{y}{z + x} + \dfrac{z}{x + y}\right) \le \dfrac{9}{2}$ (theo BĐT Nesbitt, đpcm).

**Thí dụ 3.** *Cho các số thực $a, b, c > 1$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$. Chứng minh $(a - 1)(b - 1)(c - 1) \ge 8$.*

**Chứng minh.** Từ dạng 1 suy ra $\dfrac{1}{1 + \frac{b+c}{a}} + \dfrac{1}{1 + \frac{c+a}{b}} + \dfrac{1}{1 + \frac{a+b}{c}} = 1$, nên tồn tại $x, y, z > 0$ sao cho $a = \dfrac{x + y + z}{x},\ b = \dfrac{x + y + z}{y},\ c = \dfrac{x + y + z}{z}$. Khi đó BĐT trở thành $(x + y)(y + z)(z + x) \ge 8xyz$ (đúng theo AM–GM).

**Thí dụ 4.** *Cho các số thực $x, y, z > 0$ thỏa mãn $x + y + z = xyz$. Chứng minh rằng*
$$\frac{1}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + y^2}} + \frac{1}{\sqrt{1 + z^2}} \le \frac{3}{2} \quad (1).$$

**Chứng minh.** Giả thiết tương đương $\dfrac{1}{xy} + \dfrac{1}{yz} + \dfrac{1}{zx} = 1$. Đặt $xy = 1 + \dfrac{a + b}{c},\ yz = 1 + \dfrac{b + c}{a},\ zx = 1 + \dfrac{c + a}{b}$ ($a, b, c > 0$), suy ra $x^2 = \dfrac{a(a + b + c)}{bc}$, tương tự cho $y^2, z^2$. Khi đó:
$$(1) \Leftrightarrow \sqrt{\frac{ab}{(c + a)(c + b)}} + \sqrt{\frac{bc}{(a + b)(a + c)}} + \sqrt{\frac{ca}{(b + c)(b + a)}} \le \frac{3}{2}.$$
Áp dụng AM–GM cho từng căn thức: $\text{VT} \le \dfrac{1}{2}\left(\dfrac{a}{c + a} + \dfrac{b}{c + b} + \dfrac{b}{a + b} + \dfrac{c}{a + c} + \dfrac{c}{b + c} + \dfrac{a}{b + a}\right) = \dfrac{3}{2}$.

### b) Ứng dụng của dạng 2

**Thí dụ 1.** *Cho $x, y, z > 0$ thỏa mãn $xy + yz + zx + 2xyz = 1$. Chứng minh rằng*
$$\sqrt{1 - x^2} + \sqrt{1 - y^2} + \sqrt{1 - z^2} \le \frac{3\sqrt{3}}{2}.$$

**Chứng minh.** Đặt $x = \dfrac{a}{b + c},\ y = \dfrac{b}{c + a},\ z = \dfrac{c}{a + b}$ ($a, b, c > 0$). BĐT tương đương:
$$2\sum_{\text{cyc}} (a + b)(a + c)\sqrt{(a + b + c)(3b + 3c - 3a)} \le 9(a + b)(b + c)(c + a).$$
Theo AM–GM: $\text{VT} \le \sum_{\text{cyc}} (a + b)(a + c)(4b + 4c - 2a)$. Hiệu $\text{VP} - \text{VT}$ quy về $2(a^3 + b^3 + c^3) \ge a^2(b + c) + b^2(c + a) + c^2(a + b)$, luôn đúng theo AM–GM (vì $a^3 + a^3 + b^3 \ge 3a^2 b$, ...).

**Thí dụ 2.** *Cho $x, y, z > 0$ thỏa mãn $x^2 + y^2 + z^2 + 2xyz = 1$. Chứng minh rằng $xy + yz + zx \le \dfrac{1}{2} + 2xyz$.*

**Chứng minh.** Đặt $x = \sqrt{\dfrac{bc}{(a + b)(a + c)}},\ y = \sqrt{\dfrac{ca}{(b + c)(b + a)}},\ z = \sqrt{\dfrac{ab}{(c + a)(c + b)}}$ ($a, b, c > 0$). Quy đồng và biến đổi BĐT tương đương:
$$2a\sqrt{bc(b + a)(c + a)} + 2b\sqrt{ca(c + b)(a + b)} + 2c\sqrt{ab(a + c)(b + c)} \le (a + b)(b + c)(c + a) + 4abc.$$
Theo AM–GM: $2a\sqrt{bc(b + a)(c + a)} = 2a\sqrt{(ab + bc)(ac + bc)} \le a(ab + ac + 2bc)$. Cộng ba đánh giá tương tự ta được đúng vế phải.

**Thí dụ 3.** *Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{(a + 1)^2} + \dfrac{1}{(b + 1)^2} + \dfrac{1}{(c + 1)^2} + \dfrac{2}{(a + 1)(b + 1)(c + 1)} = 1$. Chứng minh rằng $abc \ge 1$.*

**Chứng minh.** Từ giả thiết tồn tại $x, y, z > 0$ sao cho $a + 1 = \sqrt{\dfrac{(x + y)(x + z)}{yz}}$, tương tự cho $b + 1, c + 1$. Khi đó $a = \dfrac{\sqrt{(x + y)(x + z)} - \sqrt{yz}}{\sqrt{yz}}$. Theo BĐT Bunyakovsky, $\sqrt{(x + y)(x + z)} \ge x + \sqrt{yz} \Rightarrow a \ge \dfrac{x}{\sqrt{yz}}$. Nhân ba BĐT tương tự ta có $abc \ge 1$.

**Thí dụ 4.** *Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*
$$(1 + \cos^2 A)(1 + \cos^2 B)(1 + \cos^2 C) \ge \frac{125}{64} \quad (1).$$

**Chứng minh.** Ta có $\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A \cos B \cos C = 1$. Nếu $\triangle ABC$ tù hoặc vuông thì $\cos^2 A + \cos^2 B + \cos^2 C \ge 1$, BĐT hiển nhiên đúng. Với $\triangle ABC$ nhọn, tồn tại $x, y, z > 0$ sao cho $\cos A = \sqrt{\dfrac{yz}{(x + y)(x + z)}}$, ... Đặt $a = \dfrac{2x}{y + z},\ b = \dfrac{2y}{z + x},\ c = \dfrac{2z}{x + y}$ thì $a + b + c \ge 3,\ abc \le 1$ và $ab + bc + ca + abc = 4$. Khi đó $(1) \Leftrightarrow (4 + ab)(4 + bc)(4 + ca) \ge 125 \Leftrightarrow \dfrac{3}{abc} + 4(a + b + c) + abc \ge 16$, đúng do $\dfrac{1}{abc} + abc \ge 2,\ \dfrac{2}{abc} \ge 2,\ 4(a + b + c) \ge 12$.

## 2. Ứng dụng để thu gọn và chứng minh bất đẳng thức

**Thí dụ 1.** *Cho $x, y, z \ge 0$. Chứng minh $(x + y)^2(y + z)^2(z + x)^2 \ge xyz(x + y + 2z)(y + z + 2x)(z + x + 2y)$.*

**Chứng minh.** Nếu $xyz = 0$ thì BĐT hiển nhiên. Với $xyz > 0$, đặt $a = \dfrac{x + y}{z},\ b = \dfrac{y + z}{x},\ c = \dfrac{z + x}{y}$ thì $a + b + c + 2 = abc$ và $a + b + c \ge 6$. BĐT quy về $a^2 b^2 c^2 \ge (a + 2)(b + 2)(c + 2) \Leftrightarrow a^2 + b^2 + c^2 \ge a + b + c + 6$, đúng vì $a^2 + b^2 + c^2 \ge \dfrac{(a + b + c)^2}{3} \ge 2(a + b + c) \ge a + b + c + 6$.

**Thí dụ 2.** *Cho $a, b, c > 0$. Chứng minh $\sqrt{\dfrac{a^3}{a^3 + (b + c)^3}} + \sqrt{\dfrac{b^3}{b^3 + (c + a)^3}} + \sqrt{\dfrac{c^3}{c^3 + (a + b)^3}} \ge 1$.*

**Chứng minh.** Đặt $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$ thì $x + y + z + 2 = xyz$. Ta có $\dfrac{1}{\sqrt{1 + x^3}} = \dfrac{1}{\sqrt{(1 + x)(1 - x + x^2)}} \ge \dfrac{2}{2 + x^2}$. Do đó chỉ cần chứng minh $\sum \dfrac{2}{2 + x^2} \ge 1 \Leftrightarrow 3(x^2 + y^2 + z^2) + 12 \ge 2(xy + yz + zx) + 4(x + y + z)$, đúng do $2(x^2 + y^2 + z^2) \ge 2(xy + yz + zx)$ và $x^2 + y^2 + z^2 + 12 \ge \dfrac{(x + y + z)^2}{3} + 12 \ge 4(x + y + z)$.

**Thí dụ 3.** *Cho $a, b, c > 0$. Chứng minh $\dfrac{a^2}{2a^2 + (b + c - a)^2} + \dfrac{b^2}{2b^2 + (c + a - b)^2} + \dfrac{c^2}{2c^2 + (a + b - c)^2} \le 1$.*

**Chứng minh.** Đặt $x = \dfrac{b + c}{a} - 1,\ y = \dfrac{c + a}{b} - 1,\ z = \dfrac{a + b}{c} - 1$, ta có $xy + yz + zx + xyz = 4$. BĐT quy về $\sum \dfrac{1}{2 + x^2} \le 1 \Leftrightarrow x^2 y^2 + y^2 z^2 + z^2 x^2 + x^2 y^2 z^2 \ge 4$, đúng theo Bunyakovsky: $\text{VT} \ge \dfrac{(xy + yz + zx + xyz)^2}{4} = 4$.

**Thí dụ 4.** *Chứng minh với mọi $a, b, c > 0$ ta có $\dfrac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \dfrac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \dfrac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8$.*

**Chứng minh.** Đặt $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$ thì $x + y + z + 2 = xyz$ và từ BĐT Schur suy ra $xy + yz + zx \ge 2(x + y + z)$. BĐT tương đương:
$$\sum \frac{(x + 2)^2}{x^2 + 2} \le 8 \Leftrightarrow \sum \frac{(x - 1)^2}{x^2 + 2} \ge \frac{1}{2}.$$
Theo Schwarz: $\text{VT} \ge \dfrac{(x + y + z - 3)^2}{x^2 + y^2 + z^2 + 6} \ge \dfrac{1}{2} \Leftrightarrow x^2 + y^2 + z^2 + 4(xy + yz + zx) + 12 \ge 12(x + y + z)$, đúng do $4(xy + yz + zx) \ge 8(x + y + z)$ và $x^2 + y^2 + z^2 + 12 \ge 4(x + y + z)$.

## BÀI TẬP ÁP DỤNG

1. Cho $a, b, c > 0$ thỏa mãn $a + b + c + 2 = abc$. Chứng minh: a) $\sqrt{a} + \sqrt{b} + \sqrt{c} \le \dfrac{3}{2}\sqrt{abc}$; b) $\dfrac{1}{\sqrt{7 + a}} + \dfrac{1}{\sqrt{7 + b}} + \dfrac{1}{\sqrt{7 + c}} \le 1$.
2. Cho $a, b, c \ge 0$ thỏa mãn $\dfrac{1}{a^2 + 1} + \dfrac{1}{b^2 + 1} + \dfrac{1}{c^2 + 1} = 2$. Chứng minh $ab + bc + ca \le \dfrac{3}{2}$.
3. Cho $x, y, z > 1$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2$. Chứng minh $\sqrt{x + y + z} \ge \sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1}$.
4. Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + 2abc = 1$. Chứng minh: a) $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 4(a + b + c)$; b) $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} \le \dfrac{3}{2}$.
5. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + 2abc = 1$. Chứng minh: a) $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} + 4abc \ge 2$; b) $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge \dfrac{3}{2}$.
6. Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{(a + 1)^2} + \dfrac{1}{(b + 1)^2} + \dfrac{1}{(c + 1)^2} + \dfrac{2}{(a + 1)(b + 1)(c + 1)} = 1$. Chứng minh $a^2 + b^2 + c^2 + 5 \ge 2abc + 2(ab + bc + ca)$.
7. Cho $a, b, c > 0$. Chứng minh $\dfrac{(b + c - a)^2}{a^2 + (b + c)^2} + \dfrac{(c + a - b)^2}{b^2 + (c + a)^2} + \dfrac{(a + b - c)^2}{c^2 + (a + b)^2} \ge \dfrac{3}{5}$.
