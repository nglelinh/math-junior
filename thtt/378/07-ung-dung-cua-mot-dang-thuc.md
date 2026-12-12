---
layout: thtt_article
title: "Ứng dụng của một đẳng thức"
slug: "07-ung-dung-cua-mot-dang-thuc"
section: "Bạn đọc tìm tòi"
author: "Hoàng Đức Nguyên (GV khối THPT chuyên ĐHSP Hà Nội)"
issue: 378
month: "12"
year: 2008
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/378/07-ung-dung-cua-mot-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-bdtt.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong các số báo trước, các bạn đã biết đến rất nhiều ứng dụng của đẳng thức:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

Trong quá trình làm toán tôi cũng gặp một đẳng thức cũng có nhiều ứng dụng sau đây:
$$(x + y)(y + z)(z + x) = (x + y + z)(xy + yz + zx) - xyz. \qquad (1)$$

Đẳng thức này có thể chứng minh đơn giản bằng cách đặt $x + y + z = m$ và biến đổi:
$$\begin{aligned}
(x + y)(y + z)(z + x) &= (m - z)(m - x)(m - y) \\
&= (m^2 - m(z + x) + zx)(m - y) \\
&= m^3 - m^2(x + y + z) + m(xy + yz + zx) - xyz \\
&= (x + y + z)(xy + yz + zx) - xyz.
\end{aligned}$$

Sau đây là một vài thí dụ ứng dụng của đẳng thức $(1)$.

### Thí dụ 1

*Cho $x, y, z$ là ba số thoả mãn điều kiện $(x + y + z)(xy + yz + zx) = xyz$. Chứng minh rằng*
$$x^{2009} + y^{2009} + z^{2009} = (x + y + z)^{2009}.$$

**Lời giải.** Từ giả thiết, sử dụng đẳng thức $(1)$ ta có $(x + y)(y + z)(z + x) = (x + y + z)(xy + yz + zx) - xyz = 0$.

Không mất tính tổng quát giả sử $x + y = 0$ hay $x = -y$, suy ra $x^{2009} = -y^{2009}$ và do đó $x^{2009} + y^{2009} + z^{2009} = z^{2009} = (x + y + z)^{2009}$. $\square$

### Thí dụ 2

*Cho ba số nguyên $x, y, z$ có tổng chia hết cho $6$. Chứng minh rằng biểu thức $M = (x + y)(y + z)(z + x) - 2xyz$ cũng chia hết cho $6$.*

**Lời giải.** Sử dụng đẳng thức $(1)$ ta có $M = (x + y + z)(xy + yz + zx) - 3xyz$. Vì $(x + y + z) \;\vdots\; 6$ nên $x + y + z$ chẵn, suy ra trong ba số $x, y, z$ có ít nhất một số chẵn. Do đó $3xyz \;\vdots\; 6$. Vậy $M \;\vdots\; 6$. $\square$

### Thí dụ 3

*Cho các số dương $x, y, z$. Chứng minh rằng*
- a) $(x + y)(y + z)(z + x) \ge \dfrac{8}{3}(x + y + z)\sqrt[3]{x^2 y^2 z^2} \qquad (2)$
- b) $\dfrac{(x + y)(y + z)(z + x)}{8} \ge \dfrac{(x + y + z)(xy + yz + zx)}{9} \qquad (3)$
- c) $\sqrt[3]{\dfrac{(x + y)(y + z)(z + x)}{8}} \ge \sqrt{\dfrac{xy + yz + zx}{3}} \qquad (4)$

**Lời giải.**

a) Từ đẳng thức $(1)$ ta có
$$\begin{aligned}
(x + y)(y + z)(z + x) &= (x + y + z)(xy + yz + zx) - xyz \\
&\ge (x + y + z) \cdot 3\sqrt[3]{x^2 y^2 z^2} - xyz \\
&= \sqrt[3]{x^2 y^2 z^2}\left(3(x + y + z) - \sqrt[3]{xyz}\right) \\
&\ge \sqrt[3]{x^2 y^2 z^2}\left(3(x + y + z) - \frac{1}{3}(x + y + z)\right) = \frac{8}{3}(x + y + z)\sqrt[3]{x^2 y^2 z^2}.
\end{aligned}$$

b) Sử dụng đẳng thức $(1)$ thì bất đẳng thức $(3)$ tương đương với
$$\frac{(x + y + z)(xy + yz + zx) - xyz}{8} \ge \frac{(x + y + z)(xy + yz + zx)}{9} \Leftrightarrow (x + y + z)(xy + yz + zx) \ge 9xyz.$$
Bất đẳng thức này đúng do $x + y + z \ge 3\sqrt[3]{xyz}$ và $xy + yz + zx \ge 3\sqrt[3]{x^2 y^2 z^2}$.

c) Dùng BĐT $(3)$ và BĐT $(x + y + z)^2 \ge 3(xy + yz + zx)$ ta có
$$\sqrt[3]{\frac{(x + y)(y + z)(z + x)}{8}} \ge \sqrt[3]{\frac{(x + y + z)(xy + yz + zx)}{9}} \ge \sqrt[3]{\frac{\sqrt{3(xy + yz + zx)}(xy + yz + zx)}{9}} = \sqrt{\frac{xy + yz + zx}{3}}.$$

*Chú ý:* Nếu có thêm điều kiện $xyz = 1$ thì từ BĐT $(2)$ ta có $(x + y)(y + z)(z + x) \ge \dfrac{8}{3}(x + y + z)$. $\square$

### Thí dụ 4 (APMO 1998)

*Cho các số dương $x, y, z$. Chứng minh rằng*
$$\left(1 + \frac{x}{y}\right)\left(1 + \frac{y}{z}\right)\left(1 + \frac{z}{x}\right) \ge 2\left(1 + \frac{x + y + z}{\sqrt[3]{xyz}}\right).$$

**Lời giải.** Theo BĐT $(2)$ ta có $\dfrac{(x + y)(y + z)(z + x)}{xyz} \ge \dfrac{8}{3}\cdot \dfrac{x + y + z}{\sqrt[3]{xyz}}$. Từ đó
$$\left(1 + \frac{x}{y}\right)\left(1 + \frac{y}{z}\right)\left(1 + \frac{z}{x}\right) \ge 2\left(\frac{1}{3}\cdot \frac{x + y + z}{\sqrt[3]{xyz}} + \frac{x + y + z}{\sqrt[3]{xyz}}\right) \ge 2\left(1 + \frac{x + y + z}{\sqrt[3]{xyz}}\right). \quad \square$$

### Thí dụ 5

*Cho các số dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng:*
- a) $(x + y)(y + z)(z + x) \ge 2(1 + x + y + z)$ $\qquad (5)$ *(Bài T8/310 – THTT tháng 4/2003)*
- b) $\sqrt{\dfrac{x + y}{x + 1}} + \sqrt{\dfrac{y + z}{y + 1}} + \sqrt{\dfrac{z + x}{z + 1}} \ge 3$ $\qquad (6)$

**Lời giải.**

a) Sử dụng đẳng thức $(1)$ và $xyz = 1$ thì thấy $(5) \Leftrightarrow (x + y + z)(xy + yz + zx) - 1 \ge 2(1 + x + y + z) \Leftrightarrow (x + y + z)(xy + yz + zx) \ge 2(x + y + z) + 3$. Từ BĐT $x + y + z \ge 3\sqrt[3]{xyz} = 3$, ta có
$$(x + y + z)(xy + yz + zx) \ge 3\sqrt[3]{x^2 y^2 z^2}(x + y + z) = 3(x + y + z) \ge 2(x + y + z) + 3.$$
Từ đó suy ra BĐT $(5)$ được chứng minh. $\square$

b) Trước hết ta chứng minh $(x + y)(y + z)(z + x) \ge (x + 1)(y + 1)(z + 1)$ $(7)$. Thật vậy, nhờ đẳng thức $(1)$ và $xyz = 1$, ta thấy
$$(7) \Leftrightarrow (x + y + z)(xy + yz + zx) \ge xy + yz + zx + x + y + z + 3.$$
Vì $xyz = 1$ nên $x + y + z \ge 3$ và $xy + yz + zx \ge 3$. Do đó
$$(x + y + z)(xy + yz + zx) = \frac{x + y + z}{3}(xy + yz + zx) + (x + y + z)\frac{xy + yz + zx}{3} + \frac{(x + y + z)(xy + yz + zx)}{3}$$
$$\ge (xy + yz + zx) + (x + y + z) + 3,$$
suy ra BĐT $(7)$ được chứng minh. Sử dụng BĐT $(7)$ và BĐT Cauchy cho ba số dương ta có ngay BĐT $(6)$. $\square$

*Chú ý:* Ta cũng có ngay BĐT $(5)$ khi thay $xyz = 1$ vào BĐT ở Thí dụ 4.

### Thí dụ 6

*Cho tam giác $ABC$ có độ dài ba cạnh là $a, b, c$ và $S$ là diện tích tam giác. Chứng minh rằng:*
- a) $(a + b + c)(a^2 + b^2 + c^2) + 9abc \ge 2(a + b + c)(ab + bc + ca)$ $\qquad (8)$
- b) $a^2 + b^2 + c^2 + 3\sqrt[3]{a^2 b^2 c^2} \ge 2(ab + bc + ca)$ $\qquad (9)$

**Lời giải.** Đặt $x = p - a$, $y = p - b$, $z = p - c$, $p = \dfrac{a + b + c}{2}$.
- a) Khi đó $(8) \Leftrightarrow 9(x + y)(y + z)(z + x) \ge 8(x + y + z)(xy + yz + zx) \Leftrightarrow (3)$.
- b) Ta có $(9) \Leftrightarrow 3\sqrt[3]{(x + y)^2(y + z)^2(z + x)^2} \ge 4(xy + yz + zx) \Leftrightarrow (4)$. $\square$

### Thí dụ 7

*Cho các số dương $x, y, z$. Chứng minh rằng*
$$x^2(y + z) + y^2(z + x) + z^2(x + y) \ge (xy + yz + zx)\sqrt[3]{(x + y)(y + z)(z + x)}.$$

**Lời giải.** Với $\alpha$ là số thực dương tùy ý thì BĐT ở bài ra vẫn đúng khi thay $x, y, z$ bởi $\alpha x, \alpha y, \alpha z$. Bởi vậy, không mất tính tổng quát giả sử $(x + y)(y + z)(z + x) = 8$. Ta chứng minh
$$x^2(y + z) + y^2(z + x) + z^2(x + y) \ge 2(xy + yz + zx). \qquad (10)$$

Từ đẳng thức $(1)$ ta có $8 = (x + y)(y + z)(z + x) = (x + y + z)(xy + yz + zx) - xyz \Rightarrow xy + yz + zx = \dfrac{8 + xyz}{x + y + z}$. Lại có:
- $8 = (x + y)(y + z)(z + x) \ge 8xyz \Rightarrow xyz \le 1$.
- $8 = (x + y)(y + z)(z + x) \le \left(\dfrac{2(x + y + z)}{3}\right)^3 \Rightarrow x + y + z \ge 3$.

Vậy $xy + yz + zx \le 3$ $(11)$ và $x^2(y + z) + y^2(z + x) + z^2(x + y) = (x + y)(y + z)(z + x) - 2xyz = 8 - 2xyz \ge 6$ $(12)$. Từ $(10)$, $(11)$ và $(12)$ ta có đpcm. $\square$

## Bài tập

1. Cho $P = (x + y)(y + z)(z + x) - xyz$ với $x, y, z$ là các số nguyên. Chứng minh rằng nếu $x + y + z$ chia hết cho $4$ thì $P$ cũng chia hết cho $4$.
2. Cho các số dương $a, b, c$. Chứng minh rằng:
   a) $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$ *(APMO 2004)*
   b) $\left|\dfrac{a^3 - b^3}{a + b} + \dfrac{b^3 - c^3}{b + c} + \dfrac{c^3 - a^3}{c + a}\right| \le \dfrac{(a - b)^2 + (b - c)^2 + (c - a)^2}{4}$ *(Moldova TST 2004)*
3. Cho tam giác $ABC$ có độ dài ba cạnh là $a, b, c$ và diện tích tam giác là $S$. Chứng minh rằng $S \le \dfrac{\sqrt{3}}{4}\sqrt[3]{a^2 b^2 c^2}$.
4. Chứng minh rằng $(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8$, trong đó $a, b, c$ là các số thỏa mãn điều kiện $ab + bc + ca = abc$ *(T2/306 – THTT, 4-2003)*.
5. Cho các số dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng $(x + y)(y + z)(z + x) \ge 4(x + y + z - 1)$.
