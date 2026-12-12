---
layout: thtt_article
title: "Bất đẳng thức Cauchy–Bunyakovski–Schwarz"
slug: "08-bat-dang-thuc-cauchy-bunyakovski-schwarz"
section: "Từ kho tàng toán học"
author: "Gabriel Dospinescu – Trần Nam Dũng"
issue: 360
month: "06"
year: 2007
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/360/08-bat-dang-thuc-cauchy-bunyakovski-schwarz/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-kho-tang.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

Bên cạnh các bất đẳng thức kinh điển như AM–GM, Schur, Jensen và Hölder, bất đẳng thức Cauchy–Bunyakovski–Schwarz (CBS) đóng vai trò nền tảng trong nhiều bài toán thi học sinh giỏi, đặc biệt khi xuất hiện tổng các căn thức hoặc tổng các bình phương.

### Dạng kinh điển

$$\left(\sum_{i=1}^n a_i b_i\right)^2 \le \left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n b_i^2\right).$$

**Thí dụ 1** *(Đề đề nghị IMO, Ba Lan).* Với $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + y^2 + z^2 = 2$, chứng minh $x + y + z \le 2 + xyz$.

*Lời giải.* Viết bất đẳng thức dưới dạng $x(1 - yz) + (y + z) \le 2$. Áp dụng CBS cho hai cặp $\bigl(x, y + z\bigr)$ và $\bigl(1 - yz, 1\bigr)$:

$$x(1 - yz) + (y + z) \le \sqrt{\bigl(x^2 + (y + z)^2\bigr)\bigl((1 - yz)^2 + 1\bigr)} = \sqrt{2(1 + yz)(2 - 2yz + y^2z^2)}.$$

Bất đẳng thức $2(1 + yz)(2 - 2yz + y^2z^2) \le 4$ tương đương với $y^3z^3 \le y^2z^2$, hiển nhiên đúng vì $2yz \le y^2 + z^2 \le 2 \Rightarrow yz \le 1$. $\square$

**Thí dụ 2.** Cho $a, b, c, x, y, z > 0$ thỏa mãn $ax + by + cz = xyz$. Chứng minh $x + y + z > \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}$.

*Lời giải.* Đặt $a = yzu, b = zxv, c = xyw$ với $u, v, w > 0$ và $u + v + w = 1$. Cần chứng minh $\sqrt{z(yu + xv)} + \sqrt{x(zv + yw)} + \sqrt{y(zu + xw)} < x + y + z$. Theo CBS:

$$\left(\sum_{\text{cyc}}\sqrt{z(yu + xv)}\right)^2 \le (x + y + z)\bigl((u + v + w)(x + y + z) - (ux + vy + wz)\bigr) < (x + y + z)^2. \quad \square$$

**Thí dụ 3** *(Cuộc thi CH Séc–Slovakia–Ba Lan, 2001).* Với $a_1, a_2, \dots, a_n > 0$ ($n \ge 2$), chứng minh:

$$(a_1^3 + 1)(a_2^3 + 1)\dots(a_n^3 + 1) \ge (a_1^2 a_2 + 1)(a_2^2 a_3 + 1)\dots(a_n^2 a_1 + 1).$$

*Lời giải.* Áp dụng CBS: $(1 + a_i^2 a_{i+1})^2 \le (1 + a_i^3)(1 + a_{i+1}^2 a_i)$ (chỉ số theo môđun $n$). Nhân theo vế thu được:

$$\left(\prod_{i=1}^n (a_i^2 a_{i+1} + 1)\right)^2 \le \prod_{i=1}^n (a_i^3 + 1) \cdot \prod_{i=1}^n (1 + a_{i+1}^2 a_i).$$

Tương tự, đổi chiều hoán vị cho tích thứ hai:

$$\left(\prod_{i=1}^n (1 + a_{i+1}^2 a_i)\right)^2 \le \prod_{i=1}^n (a_i^3 + 1) \cdot \prod_{i=1}^n (a_i^2 a_{i+1} + 1).$$

So sánh hai tích $\prod(a_i^2 a_{i+1} + 1)$ và $\prod(1 + a_{i+1}^2 a_i)$ suy ra đpcm. $\square$

**Thí dụ 4** *(CHLB Nga, 1999).* Cho $x, y > 0$ thỏa mãn $x^2 + y^3 \ge x^3 + y^4$. Chứng minh $x^3 + y^3 \le 2$.

*Lời giải.* Theo CBS và AM–GM:

$$(x^3 + y^3)^2 \le (x^3 + y^4)(x^3 + y^2) \le (x^2 + y^3)(x^3 + y^2) \le \left(\frac{x^2 + y^2 + x^3 + y^3}{2}\right)^2,$$

suy ra $x^3 + y^3 \le x^2 + y^2$. Mặt khác $(x^2 + y^2)^2 \le (x + y)(x^3 + y^3) \le (x + y)(x^2 + y^2) \Rightarrow x^2 + y^2 \le x + y \le \sqrt{2(x^2 + y^2)}$, do đó $x^3 + y^3 \le x^2 + y^2 \le 2$. $\square$

**Thí dụ 5.** Cho $x, y, z \in [-1; 1]$ thỏa mãn $x + y + z + xyz = 0$. Chứng minh $\sqrt{x + 1} + \sqrt{y + 1} + \sqrt{z + 1} \le 3$.

*Lời giải.* Nếu $x + y + z \le 0$ thì theo CBS, $\sum\sqrt{x + 1} \le \sqrt{3(x + y + z + 3)} \le 3$. Nếu $x + y + z > 0$ thì $xyz < 0$; giả sử $z < 0$, khi đó $x, y \in (0; 1]$. Áp dụng CBS cho hai căn đầu: $\sqrt{x + 1} + \sqrt{y + 1} + \sqrt{z + 1} \le \sqrt{2x + 2y + 4} + \sqrt{z + 1}$. Cần chứng minh $\sqrt{2x + 2y + 4} + \sqrt{z + 1} \le 3$. Với $1 + z = \dfrac{(1 - x)(1 - y)}{1 + xy}$, biến đổi tương đương về $xy + \sqrt{(1 - x)(1 - y)(1 + xy)} \le \sqrt{1 + \dfrac{x + y}{2}}$. Dùng CBS:

$$xy + \sqrt{(1 - x)(1 - y)(1 + xy)} = \sqrt{x}\sqrt{xy^2} + \sqrt{1 - x}\sqrt{1 + xy - y - xy^2} \le \sqrt{1 + xy - y} \le 1 \le \sqrt{1 + \frac{x + y}{2}}. \quad \square$$

**Thí dụ 6** *(Crux Mathematicorum).* Với $a, b, c, x, y, z > 0$, chứng minh:

$$\frac{a}{b + c}(y + z) + \frac{b}{c + a}(z + x) + \frac{c}{a + b}(x + y) \ge 3\cdot\frac{xy + yz + zx}{x + y + z}.$$

*Lời giải.* Cộng thêm $\sum(y + z)$ vào vế trái:

$$\sum \frac{a}{b + c}(y + z) + \sum (y + z) = \frac{1}{2}\left(\sum(b + c)\right)\left(\sum \frac{y + z}{b + c}\right) \ge \frac{1}{2}\left(\sum\sqrt{y + z}\right)^2.$$

Ta chứng minh $\dfrac{1}{2}\left(\sum\sqrt{y + z}\right)^2 \ge \dfrac{3\sum yz}{\sum x} + 2\sum x$. Khai triển và dùng $\sum\sqrt{x^2 + (xy + yz + zx)} \ge \sqrt{(\sum x)^2 + 9\sum yz}$, bài toán quy về $(\sum x)\sqrt{(\sum x)^2 + 9\sum yz} \ge (\sum x)^2 + 3\sum yz$, đúng sau khi bình phương hai vế. $\square$

### Dạng phân thức (Cauchy–Schwarz dạng Engel)

$$\sum_{k=1}^n \frac{a_k^2}{b_k} \ge \frac{\left(\sum_{k=1}^n a_k\right)^2}{\sum_{k=1}^n b_k} \qquad (a_k \in \mathbb{R},\; b_k > 0).$$

**Thí dụ 7** *(Tournament of the Towns).* Với $a, b, c > 0$, chứng minh:

$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ac + a^2} \ge \frac{a^2 + b^2 + c^2}{a + b + c}.$$

*Lời giải.* Viết $VT = \sum \dfrac{(a^2)^2}{a(a^2 + ab + b^2)} \ge \dfrac{(\sum a^2)^2}{\sum a(a^2 + ab + b^2)}$. Chú ý $\sum a(a^2 + ab + b^2) = (\sum a)(\sum a^2)$, suy ra đpcm. $\square$

**Thí dụ 8** *(Nhật Bản, 1997).* Với $a, b, c > 0$, chứng minh:

$$\frac{(b + c - a)^2}{a^2 + (b + c)^2} + \frac{(c + a - b)^2}{b^2 + (a + c)^2} + \frac{(a + b - c)^2}{c^2 + (a + b)^2} \ge \frac{3}{5}.$$

*Lời giải.* Đặt $x = \dfrac{b + c}{a}, y = \dfrac{c + a}{b}, z = \dfrac{a + b}{c}$. Áp dụng CBS dạng phân thức, bài toán quy về $(x + y + z - 3)^2 \ge \dfrac{3}{5}(x^2 + y^2 + z^2 + 3) \Leftrightarrow (\sum x)^2 - 15\sum x + 3\sum xy + 18 \ge 0$. Theo bất đẳng thức Schur, $xy + yz + zx \ge 2(x + y + z)$, nên $VT \ge (\sum x)^2 - 9\sum x + 18 \ge 0$ (đúng vì $x + y + z \ge 6$). $\square$

**Thí dụ 9** *(Mở rộng IMO 2001).* Cho $k \ge 8$ và $a, b, c > 0$. Chứng minh:

$$\frac{a}{\sqrt{a^2 + kbc}} + \frac{b}{\sqrt{b^2 + kca}} + \frac{c}{\sqrt{c^2 + kab}} \ge \frac{3}{\sqrt{k + 1}}.$$

*Lời giải.* Áp dụng CBS hai lần: $\left(\sum \dfrac{a}{\sqrt{a^2 + kbc}}\right)\left(\sum a\sqrt{a^2 + kbc}\right) \ge (\sum a)^2$ và $\left(\sum a\sqrt{a^2 + kbc}\right)^2 \le (\sum a)\bigl(\sum(a^3 + kabc)\bigr)$. Cần chứng minh $(k + 1)(\sum a)^3 \ge 9\sum(a^3 + kabc) \Leftrightarrow (k - 8)(a^3 + b^3 + c^3) + 3(k + 1)(a + b)(b + c)(c + a) \ge 27kabc$, hiển nhiên theo AM–GM. $\square$

### Bài tập áp dụng

**Bài 1.** *(Iran, 1998)* Cho $x, y, z > 1$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2$. Chứng minh $\sqrt{x + y + z} \ge \sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1}$.

**Bài 2.** Chứng minh rằng nếu $a_1, \dots, a_6 \in \left[\dfrac{1}{\sqrt{3}}; \sqrt{3}\right]$ thì $\dfrac{a_1 - a_2}{a_2 + a_3} + \dfrac{a_2 - a_3}{a_3 + a_4} + \dfrac{a_3 - a_4}{a_4 + a_5} + \dfrac{a_4 - a_5}{a_5 + a_6} + \dfrac{a_5 - a_6}{a_6 + a_1} + \dfrac{a_6 - a_1}{a_1 + a_2} \ge 0$.

**Bài 3.** *(Olympic 30/4, 1996)* Cho $x \in [0; 1]$. Chứng minh $x(13\sqrt{1 - x^2} + 9\sqrt{1 + x^2}) \le 16$.

**Bài 4.** *(Kvant, 1989)* Chứng minh rằng với $2n$ số thực $a_1, \dots, a_n, x_1, \dots, x_n$:

$$\sum_{i=1}^n a_i x_i + \sqrt{\left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n x_i^2\right)} \ge \frac{2}{n}\left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n x_i\right).$$

Đẳng thức xảy ra khi nào?

**Bài 5.** *(Cuộc thi Mathlinks, 2005)* Cho $a, b, c, x, y, z \in \mathbb{R}$ thỏa mãn $(a + b + c)(x + y + z) = 3$ và $(a^2 + b^2 + c^2)(x^2 + y^2 + z^2) = 4$. Chứng minh $ax + by + cz \ge 0$.
