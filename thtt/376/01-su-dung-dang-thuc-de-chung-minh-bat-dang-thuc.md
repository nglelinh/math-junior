---
layout: thtt_article
title: "Sử dụng đẳng thức để chứng minh bất đẳng thức"
slug: "01-su-dung-dang-thuc-de-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Võ Quốc Bá Cẩn (SV K32 lớp YY0647 A1, ĐH Y Dược Cần Thơ)"
issue: 376
month: "10"
year: 2008
magazine_pages: "1–2, 5"
pages: "1–2, 5"
lang: vi
permalink: /thtt/376/01-su-dung-dang-thuc-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Hiện nay, có rất nhiều phương pháp chứng minh bất đẳng thức (BĐT), nhưng để có một lời giải đẹp và đơn giản thì không dễ gì thực hiện được. Trong bài viết này, chúng tôi giới thiệu với bạn đọc một kĩ thuật chứng minh bất đẳng thức với những lời giải thực sự đẹp và ấn tượng: *chứng minh bất đẳng thức nhờ sử dụng các đẳng thức.* Dưới đây là các thí dụ.

**Thí dụ 1.** *Cho các số thực $x, y$ ($x + y \ne 0$). Chứng minh rằng*

$$x^2 + y^2 + \left(\frac{1 + xy}{x + y}\right)^2 \ge 2.$$

**Lời giải.** Đặt $z = -\dfrac{1 + xy}{x + y}$ ta có $xy + yz + zx = -1$ và BĐT đã cho trở thành

$$x^2 + y^2 + z^2 \ge 2 \Leftrightarrow x^2 + y^2 + z^2 \ge -2(xy + yz + zx) \Leftrightarrow (x + y + z)^2 \ge 0 \quad (\text{luôn đúng}).$$

Vậy BĐT được chứng minh.

---

**Thí dụ 2.** *Cho các số thực phân biệt $a, b, c$. Chứng minh rằng*

$$\frac{1 + a^2b^2}{(a - b)^2} + \frac{1 + b^2c^2}{(b - c)^2} + \frac{1 + c^2a^2}{(c - a)^2} \ge \frac{3}{2}.$$

**Lời giải.** Ta có hệ thức

$$\frac{1 + ab}{a - b} \cdot \frac{1 + bc}{b - c} + \frac{1 + bc}{b - c} \cdot \frac{1 + ca}{c - a} + \frac{1 + ca}{c - a} \cdot \frac{1 + ab}{a - b} = 1.$$

Mặt khác $x^2 + y^2 + z^2 \ge xy + yz + zx$, dẫn đến

$$\left(\frac{1 + ab}{a - b}\right)^2 + \left(\frac{1 + bc}{b - c}\right)^2 + \left(\frac{1 + ca}{c - a}\right)^2 \ge 1.$$

Lại có $\dfrac{1 - ab}{a - b} \cdot \dfrac{1 - bc}{b - c} + \dfrac{1 - bc}{b - c} \cdot \dfrac{1 - ca}{c - a} + \dfrac{1 - ca}{c - a} \cdot \dfrac{1 - ab}{a - b} = -1$. Từ $x^2 + y^2 + z^2 \ge -2(xy + yz + zx)$ dẫn đến

$$\left(\frac{1 - ab}{a - b}\right)^2 + \left(\frac{1 - bc}{b - c}\right)^2 + \left(\frac{1 - ca}{c - a}\right)^2 \ge 2.$$

Vậy

$$\frac{2(1 + a^2b^2)}{(a - b)^2} + \frac{2(1 + b^2c^2)}{(b - c)^2} + \frac{2(1 + c^2a^2)}{(c - a)^2} = \sum \left(\frac{1 + ab}{a - b}\right)^2 + \sum \left(\frac{1 - ab}{a - b}\right)^2 \ge 1 + 2 = 3.$$

---

**Thí dụ 3.** *Cho các số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{a}{(a + 1)^2} + \frac{b}{(b + 1)^2} + \frac{c}{(c + 1)^2} - \frac{4}{(a + 1)(b + 1)(c + 1)} \le \frac{1}{4}.$$

**Lời giải.** Đặt $x = \dfrac{1 - a}{1 + a}$, $y = \dfrac{1 - b}{1 + b}$, $z = \dfrac{1 - c}{1 + c}$, suy ra $-1 < x, y, z < 1$ và $a = \dfrac{1 - x}{1 + x}$, $b = \dfrac{1 - y}{1 + y}$, $c = \dfrac{1 - z}{1 + z}$. Do $abc = 1$ nên $(1 - x)(1 - y)(1 - z) = (1 + x)(1 + y)(1 + z)$, dẫn đến $x + y + z + xyz = 0$.

Mặt khác $\dfrac{4a}{(a + 1)^2} = 1 - x^2$, $\dfrac{2}{a + 1} = 1 + x$, nên BĐT cần chứng minh tương đương với

$$1 - x^2 + 1 - y^2 + 1 - z^2 \le 1 + 2(1 + x)(1 + y)(1 + z)$$

$$\Leftrightarrow x^2 + y^2 + z^2 + 2(xy + yz + zx) + 2(x + y + z + xyz) \ge 0 \Leftrightarrow (x + y + z)^2 \ge 0 \quad (\text{luôn đúng}).$$

---

**Thí dụ 4.** *Cho các số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{2}{(1 + a)(1 + b)(1 + c)} \ge 1.$$

**Lời giải.** Đặt tương tự như Thí dụ 3, ta có BĐT cần chứng minh tương đương với

$$(1 + x)^2 + (1 + y)^2 + (1 + z)^2 + (1 + x)(1 + y)(1 + z) \ge 4 \Leftrightarrow x^2 + y^2 + z^2 + x^2y^2z^2 \ge 4xyz.$$

Sử dụng BĐT Cauchy cho hai số không âm, ta có

$$x^2 + y^2 + z^2 + x^2y^2z^2 \ge 2\sqrt{x^2y^2} + 2\sqrt{z^2 \cdot x^2y^2z^2} \ge 4\sqrt[4]{x^4y^4z^4} = 4|xyz| \ge 4xyz.$$

---

**Thí dụ 5.** *Cho các số thực phân biệt $a, b, c$. Chứng minh rằng*

$$\frac{a^2 + ab + b^2}{(a - b)^2} + \frac{b^2 + bc + c^2}{(b - c)^2} + \frac{c^2 + ca + a^2}{(c - a)^2} \ge \frac{9}{4}.$$

**Lời giải.** Ta có $a^2 + ab + b^2 = \dfrac{3}{4}(a + b)^2 + \dfrac{1}{4}(a - b)^2$, nên

$$\frac{a^2 + ab + b^2}{(a - b)^2} + \frac{b^2 + bc + c^2}{(b - c)^2} + \frac{c^2 + ca + a^2}{(c - a)^2} = \frac{3}{4}\left[\left(\frac{a + b}{a - b}\right)^2 + \left(\frac{b + c}{b - c}\right)^2 + \left(\frac{c + a}{c - a}\right)^2 + 1\right].$$

Mặt khác có đẳng thức $\dfrac{a + b}{a - b} \cdot \dfrac{b + c}{b - c} + \dfrac{b + c}{b - c} \cdot \dfrac{c + a}{c - a} + \dfrac{c + a}{c - a} \cdot \dfrac{a + b}{a - b} = -1$, do đó $\left(\dfrac{a + b}{a - b}\right)^2 + \left(\dfrac{b + c}{b - c}\right)^2 + \left(\dfrac{c + a}{c - a}\right)^2 \ge 2$. Dẫn đến vế trái $\ge \dfrac{3}{4}(2 + 1) = \dfrac{9}{4}$.

---

**Thí dụ 6.** *Cho các số thực phân biệt $a, b, c$. Chứng minh rằng*

$$(a^2 + b^2 + c^2)\left(\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}\right) \ge \frac{9}{2}.$$

**Lời giải.** Theo Thí dụ 5 ta có $\sum \left(\dfrac{a + b}{a - b}\right)^2 \ge 2$, suy ra

$$\sum \frac{2(a^2 + b^2)}{(a - b)^2} = \sum \frac{(a + b)^2 + (a - b)^2}{(a - b)^2} = \sum \left(\frac{a + b}{a - b}\right)^2 + 3 \ge 5.$$

Mặt khác, từ $\left(\dfrac{a}{b - c} + 1\right)\left(\dfrac{b}{c - a} + 1\right)\left(\dfrac{c}{a - b} + 1\right) = \left(\dfrac{a}{b - c} - 1\right)\left(\dfrac{b}{c - a} - 1\right)\left(\dfrac{c}{a - b} - 1\right)$ suy ra

$$\frac{a}{b - c}\cdot\frac{b}{c - a} + \frac{b}{c - a}\cdot\frac{c}{a - b} + \frac{c}{a - b}\cdot\frac{a}{b - c} = -1 \Rightarrow \left(\frac{a}{b - c}\right)^2 + \left(\frac{b}{c - a}\right)^2 + \left(\frac{c}{a - b}\right)^2 \ge 2.$$

Do đó

$$(a^2 + b^2 + c^2)\sum \frac{1}{(a - b)^2} = \sum \frac{a^2 + b^2}{(a - b)^2} + \sum \left(\frac{a}{b - c}\right)^2 \ge \frac{5}{2} + 2 = \frac{9}{2}.$$

---

**Thí dụ 7.** *Cho các số không âm $a, b, c$ và không có hai số nào trong chúng đồng thời bằng $0$. Chứng minh rằng*

$$\left(\frac{a}{b + c}\right)^2 + \left(\frac{b}{c + a}\right)^2 + \left(\frac{c}{a + b}\right)^2 + \frac{10abc}{(a + b)(b + c)(c + a)} \ge 2.$$

**Lời giải.** Đặt $x = \dfrac{2a}{b + c}$, $y = \dfrac{2b}{c + a}$, $z = \dfrac{2c}{a + b}$, ta có $\dfrac{1}{x + 2} = \dfrac{b + c}{2(a + b + c)}$. Cộng lại được

$$\frac{1}{x + 2} + \frac{1}{y + 2} + \frac{1}{z + 2} = 1 \Rightarrow xy + yz + zx + xyz = 4.$$

Ta phải chứng minh $x^2 + y^2 + z^2 + 5xyz \ge 8$. Đặt $p = x + y + z$, $q = xy + yz + zx$, $r = xyz$, ta có $q + r = 4$ và bất đẳng thức trở thành $p^2 - 2q + 5r \ge 8 \Leftrightarrow p^2 - 7q + 12 \ge 0$.
- *Nếu $p \le 4$:* Theo BĐT Schur ta có $r \ge \dfrac{p(4q - p^2)}{9} \Rightarrow 4 \ge q + \dfrac{p(4q - p^2)}{9} \Leftrightarrow q \le \dfrac{p^3 + 36}{4p + 9}$. Khi đó

$$p^2 - 7q + 12 \ge p^2 - \frac{7(p^3 + 36)}{4p + 9} + 12 = -\frac{(p - 3)(p^2 - 16)}{4p + 9} \ge 0,$$

đúng vì $4 \ge p \ge \sqrt{3q} \ge 3$ (nếu $q \ge 3$; nếu $q < 3$ thì $p^2 - 7q + 12$ hoặc $p \ge 3$ kiểm tra tương tự).
- *Nếu $p \ge 4$:* Ta có $p^2 \ge 16 \ge 4q$, nên $p^2 - 2q + 5r \ge p^2 - 2q \ge \dfrac{p^2}{2} \ge 8$.

Bất đẳng thức được chứng minh.

## Bài tập tự luyện
1. Cho các số thực phân biệt $a, b, c$. Chứng minh rằng $\dfrac{(a - 2b)^2 + (a - 2c)^2}{(b - c)^2} + \dfrac{(b - 2c)^2 + (b - 2a)^2}{(c - a)^2} + \dfrac{(c - 2a)^2 + (c - 2b)^2}{(a - b)^2} \ge 22$.
2. Cho các số thực phân biệt $a, b, c$. Chứng minh rằng $\dfrac{(1 - a^2)(1 - b^2)}{(a - b)^2} + \dfrac{(1 - b^2)(1 - c^2)}{(b - c)^2} + \dfrac{(1 - c^2)(1 - a^2)}{(c - a)^2} \ge -1$.
3. Cho các số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{a + 3}{(a + 1)^2} + \dfrac{b + 3}{(b + 1)^2} + \dfrac{c + 3}{(c + 1)^2} \ge 3$.
4. Cho các số không âm $a, b, c$ không có hai số nào đồng thời bằng $0$. Chứng minh rằng $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} + \dfrac{4abc}{(a + b)(b + c)(c + a)} \ge 2$.
