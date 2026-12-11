---
layout: thtt_article
title: "Một hằng đẳng thức đẹp"
slug: "02-mot-hang-dang-thuc-dep"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Bình Phương (Cai Lậy, Tiền Giang)"
issue: 272
month: "02"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/272/02-mot-hang-dang-thuc-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Hằng đẳng thức sau nhiều bạn đã biết:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

Từ đó suy ra:

a) $a^3 + b^3 + c^3 = 3abc \iff \left[\begin{array}{l} a + b + c = 0 \\ a = b = c \end{array}\right.$

b) $x + y + z \ge 3\sqrt[3]{xyz}$ nếu $x, y, z$ là các số không âm.

Sau đây ta xét một số bài toán vận dụng hằng đẳng thức này.

## Bài 1

Trục căn thức ở mẫu số của biểu thức:
$$A = \frac{1}{\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}}.$$

**Hướng dẫn.** Áp dụng hằng đẳng thức, chỉ cần nhân cả tử và mẫu của biểu thức với
$$\sqrt[3]{a^2} + \sqrt[3]{b^2} + \sqrt[3]{c^2} - \sqrt[3]{ab} - \sqrt[3]{bc} - \sqrt[3]{ca},$$
ta được mẫu thức là $(a + b + c)^3 - 27abc$ (bằng cách tiếp tục nhân liên hợp với $(a+b+c)^2 + 3(a+b+c)\sqrt[3]{abc} + 9\sqrt[3]{a^2b^2c^2}$ sau khi thu được mẫu là $a + b + c - 3\sqrt[3]{abc}$).

## Bài 2

Chứng minh rằng nếu $x + y + z = 0$ thì
$$2(x^5 + y^5 + z^5) = 5xyz(x^2 + y^2 + z^2).$$

**Giải.**
$$\begin{aligned}
x + y + z = 0 &\implies x^3 + y^3 + z^3 = 3xyz \\
&\implies (x^3 + y^3 + z^3)(x^2 + y^2 + z^2) = 3xyz(x^2 + y^2 + z^2) \\
&\iff x^5 + y^5 + z^5 + x^2y^2(x + y) + y^2z^2(y + z) + z^2y^2(z + x) = 3xyz(x^2 + y^2 + z^2) \\
&\iff x^5 + y^5 + z^5 - xyz(xy + yz + xz) = 3xyz(x^2 + y^2 + z^2) \\
&\iff x^5 + y^5 + z^5 + xyz \cdot \frac{x^2 + y^2 + z^2}{2} = 3xyz(x^2 + y^2 + z^2) \\
&\iff 2(x^5 + y^5 + z^5) = 5xyz(x^2 + y^2 + z^2).
\end{aligned}$$
*(Ghi chú: trong bản in có lỗi đánh máy $z^2y^2(z+x)$ thay cho $z^2x^2(z+x)$.)*

## Bài 3

Giải phương trình
$$(x - 3)^3 + (x + 1)^3 = 8(x - 1)^3 \quad (*)$$

**Giải.** Vì $(a - b) + (b - c) + (c - a) = 0$ nên
$$(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a).$$
$$\begin{aligned}
(*) &\iff \big[(3x + 3) - (2x + 6)\big]^3 + \big[(2x + 6) - (x + 5)\big]^3 + \big[(x + 5) - (3x + 3)\big]^3 = 0 \\
&\iff 3(x - 3)(x + 1)(-2x + 2) = 0 \\
&\iff \left[\begin{array}{l} x = 3 \\ x = -1 \\ x = 1. \end{array}\right.
\end{aligned}$$
Tập nghiệm $S = \{3; -1; 1\}$.

## Bài 4

Giải và biện luận phương trình $ax^3 + bx + c = 0$ với điều kiện $\dfrac{c^2}{a^2} + \dfrac{4b^3}{27a^3} \ge 0$ ($a \ne 0$).

**Giải.**
$$\begin{aligned}
ax^3 + bx + c = 0 &\iff x^3 + \frac{b}{a}x + \frac{c}{a} = 0 \\
&\iff x^3 + \frac{c}{a} - 3x \cdot \frac{-b}{3a} = 0 \\
&\iff x^3 + d^3 + e^3 - 3xde = 0
\end{aligned}$$
(với $d^3, e^3$ là $2$ nghiệm của phương trình $X^2 - \dfrac{c}{a}X - \dfrac{b^3}{27a^3} = 0$).
$$\iff \left[\begin{array}{l} x + d + e = 0 \\ x = d = e. \end{array}\right.$$

- Nếu $\dfrac{c^2}{a^2} + \dfrac{4b^3}{27a^3} = 0 \iff d = e$ thì tập nghiệm $S = \{-2d;\, d\}$.
- Nếu $\dfrac{c^2}{a^2} + \dfrac{4b^3}{27a^3} > 0 \iff d \ne e$ thì tập nghiệm $S = \{-d - e\}$.

## Bài 5

Chứng minh rằng nếu $x^n + y^n + z^n = a^n + b^n + c^n$ đúng với $n = 1, 2, 3$ thì nó cũng đúng với mọi số tự nhiên $n$.

**Giải.** Với $n = 1, 2$ ta có:
$$\begin{cases} x + y + z = a + b + c \\ x^2 + y^2 + z^2 = a^2 + b^2 + c^2 \end{cases}$$
$$\implies (x + y + z)^2 = (a + b + c)^2$$
$$\implies x^2 + y^2 + z^2 + 2(xy + yz + zx) = a^2 + b^2 + c^2 + 2(ab + bc + ca)$$
$$\implies xy + yz + zx = ab + bc + ca.$$

Với $n = 3$ ta có $x^3 + y^3 + z^3 = a^3 + b^3 + c^3$
$$\implies (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) + 3xyz = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + 3abc$$
$$\implies xyz = abc.$$

Do đó $x, y, z$ là nghiệm của phương trình:
$$X^3 - (a + b + c)X^2 + (ab + bc + ca)X - abc = 0$$
$$\iff (X - a)(X - b)(X - c) = 0 \iff \left[\begin{array}{l} X = a \\ X = b \\ X = c. \end{array}\right.$$

Vậy $(x, y, z)$ là hoán vị của $(a, b, c) \iff x^n + y^n + z^n = a^n + b^n + c^n$ với $\forall n \in \mathbb{N}$.

---

Sau đây là một số bài tập mời các bạn cùng giải:

1. Trong mặt phẳng tọa độ vuông góc $Oxy$, hãy tìm quỹ tích những điểm $A(x, y)$ sao cho $x^3 - y^3 = 3xy + 1$.
2. Cho $x, y, z$ là các số thực đôi một khác nhau thỏa mãn
$$(x - y)\sqrt[3]{1 - x^3} + (z - x)\sqrt[3]{1 - y^3} + (x - y)\sqrt[3]{1 - z^3} = 0$$
*(bản in ghi nhầm hệ số đầu/cuối; dạng đối xứng là $(y - z)\sqrt[3]{1 - x^3} + (z - x)\sqrt[3]{1 - y^3} + (x - y)\sqrt[3]{1 - z^3} = 0$)*. Chứng minh rằng:
$$(1 - x^3)(1 - y^3)(1 - z^3) = (1 - xyz)^3.$$
3. Cho $a, b, c$ là các số thực khác $0$ sao cho $a^3b^3 + b^3c^3 + c^3a^3 = 3a^2b^2c^2$. Tính giá trị của biểu thức
$$A = \left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right).$$
