---
layout: thtt_article
title: "Một số ứng dụng từ một hằng đẳng thức đẹp"
slug: "08-mot-so-ung-dung-tu-mot-hang-dang-thuc-dep"
section: "Phương pháp giải toán"
author: "Lê Anh Tuấn (GV Đại học Đồng Nai)"
issue: 529
month: 7
year: 2021
magazine_pages: "31–33"
pages: "31–33"
lang: vi
permalink: /thtt/529/08-mot-so-ung-dung-tu-mot-hang-dang-thuc-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết đề cập đến một số ứng dụng từ hằng đẳng thức:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) = \frac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \quad (*).$$

Hằng đẳng thức này được chứng minh đơn giản như sau:
$$\begin{aligned}
a^3 + b^3 + c^3 - 3abc &= (a + b)^3 - 3a^2 b - 3ab^2 + c^3 - 3abc \\
&= \left[(a + b)^3 + c^3\right] - 3ab(a + b + c) \\
&= (a + b + c)\left[(a + b)^2 - (a + b)c + c^2 - 3ab\right] \\
&= (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc) \\
&= \frac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right].
\end{aligned}$$

Từ hằng đẳng thức $(*)$ ta có: *Nếu $a + b + c = 0$ thì $a^3 + b^3 + c^3 = 3abc$.*

## Ứng dụng 1. Chứng minh đẳng thức, bất đẳng thức

**Thí dụ 1.** *Chứng minh rằng, nếu $a^3 + b^3 + c^3 = 3abc$ thì $a = b = c$ hoặc $a + b + c = 0$.*

**Lời giải.** Ta có $a^3 + b^3 + c^3 - 3abc = 0 \Leftrightarrow \dfrac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] = 0 \Rightarrow a + b + c = 0$ hoặc $(a - b)^2 + (b - c)^2 + (c - a)^2 = 0 \Leftrightarrow a = b = c$ (đpcm).

**Thí dụ 2.** *Chứng minh rằng $(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a)$.*

**Lời giải.** Đặt $x = a - b,\ y = b - c,\ z = c - a$. Ta có $x + y + z = 0$ nên $x^3 + y^3 + z^3 = 3xyz \Rightarrow (a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a)$ (đpcm).

**Thí dụ 3.** *Chứng minh rằng nếu $x + y + z = 0$ thì $2(x^5 + y^5 + z^5) = 5xyz(x^2 + y^2 + z^2)$.*

**Lời giải.** Vì $x + y + z = 0$ suy ra $x^3 + y^3 + z^3 = 3xyz$. Từ đó:
$$(x^3 + y^3 + z^3)(x^2 + y^2 + z^2) = 3xyz(x^2 + y^2 + z^2)$$
$$\Leftrightarrow x^5 + y^5 + z^5 + x^2 y^2(x + y) + y^2 z^2(y + z) + z^2 x^2(z + x) = 3xyz(x^2 + y^2 + z^2)$$
$$\Leftrightarrow x^5 + y^5 + z^5 - xyz(xy + yz + zx) = 3xyz(x^2 + y^2 + z^2)$$
$$\Leftrightarrow x^5 + y^5 + z^5 + xyz\cdot\frac{x^2 + y^2 + z^2}{2} = 3xyz(x^2 + y^2 + z^2) \Leftrightarrow 2(x^5 + y^5 + z^5) = 5xyz(x^2 + y^2 + z^2) \text{ (đpcm)}.$$

**Thí dụ 4.** *Cho $x, y, z$ đôi một khác nhau thỏa mãn điều kiện $(y - z)\sqrt[3]{1 - x^3} + (z - x)\sqrt[3]{1 - y^3} + (x - y)\sqrt[3]{1 - z^3} = 0$. Chứng minh rằng $(1 - x^3)(1 - y^3)(1 - z^3) = (1 - xyz)^3$.*

**Lời giải.** Đặt $a = (y - z)\sqrt[3]{1 - x^3};\ b = (z - x)\sqrt[3]{1 - y^3};\ c = (x - y)\sqrt[3]{1 - z^3}$. Ta có $a + b + c = 0$, suy ra $a^3 + b^3 + c^3 = 3abc$. Do đó:
$$(y - z)^3(1 - x^3) + (z - x)^3(1 - y^3) + (x - y)^3(1 - z^3) = 3(y - z)(z - x)(x - y)\sqrt[3]{(1 - x^3)(1 - y^3)(1 - z^3)} \quad (1).$$

Biến đổi vế trái của $(1)$:
$$\begin{aligned}
\text{VT}(1) &= (y - z)^3 + (z - x)^3 + (x - y)^3 - (yx - zx)^3 - (yz - yx)^3 - (zx - zy)^3 \\
&= 3(y - z)(z - x)(x - y) - 3xyz(y - z)(z - x)(x - y) \\
&= 3(y - z)(z - x)(x - y)(1 - xyz).
\end{aligned}$$

Vì $x, y, z$ đôi một khác nhau nên rút gọn được $1 - xyz = \sqrt[3]{(1 - x^3)(1 - y^3)(1 - z^3)} \Leftrightarrow (1 - xyz)^3 = (1 - x^3)(1 - y^3)(1 - z^3)$ (đpcm).

**Thí dụ 5.** *Chứng minh bất đẳng thức Cauchy cho ba số dương $x, y, z$: $x + y + z \ge 3\sqrt[3]{xyz}$.*

**Lời giải.** Áp dụng $(*)$ ta có:
$$x + y + z - 3\sqrt[3]{xyz} = \frac{1}{2}(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z})\left[(\sqrt[3]{x} - \sqrt[3]{y})^2 + (\sqrt[3]{y} - \sqrt[3]{z})^2 + (\sqrt[3]{z} - \sqrt[3]{x})^2\right] \ge 0.$$
Suy ra $x + y + z \ge 3\sqrt[3]{xyz}$ (đpcm).

## Ứng dụng 2. Giải phương trình, hệ phương trình

**Thí dụ 6.** *Giải phương trình $(3x - 2)^3 - (x - 3)^3 = (2x + 1)^3$.*

**Lời giải.** Phương trình tương đương $(3x - 2)^3 + (-x + 3)^3 + (-2x - 1)^3 = 0$. Vì $(3x - 2) + (-x + 3) + (-2x - 1) = 0$ nên $3(3x - 2)(-x + 3)(-2x - 1) = 0$, cho nghiệm $x = \dfrac{2}{3};\ x = 3;\ x = -\dfrac{1}{2}$.

**Thí dụ 7.** *Giải phương trình $(x^2 - 3)^3 - (4x + 6)^3 + 216 = 18(4x + 6)(3 - x^2)$.*

**Lời giải.** Đặt $a = x^2 - 3;\ b = -4x - 6;\ c = 6$. Khi đó $a^3 + b^3 + c^3 - 3abc = 0 \Leftrightarrow \left[\begin{array}{l} a + b + c = 0 \\ a = b = c \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 - 4x - 3 = 0 \\ x^2 - 3 = -4x - 6 = 6 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 2 \pm \sqrt{7} \\ x = -3 \end{array}\right.$.

Vậy nghiệm của phương trình là $x = 2 \pm \sqrt{7},\ x = -3$.

**Thí dụ 8.** *Tìm các nghiệm nguyên của phương trình $x^3 + y^3 + z^3 - 3xyz = 1$.*

**Lời giải.** Ta có $(x + y + z)(x^2 + y^2 + z^2 - xy - xz - yz) = 1$. Do $x^2 + y^2 + z^2 - xy - xz - yz \ge 0$ nên chỉ xảy ra
$$\begin{cases} x + y + z = 1 & (1) \\ x^2 + y^2 + z^2 - xy - yz - zx = 1 & (2) \end{cases}.$$

Từ $(1)$ bình phương hai vế rồi trừ $(2)$ được $xy + yz + zx = 0$, suy ra $x^2 + y^2 + z^2 = 1$. Giả sử $x^2 \ge y^2 \ge z^2$, suy ra $z = 0;\ y = 0;\ x = \pm 1$. Thử lại $x = -1$ không thỏa mãn, chỉ nhận $(1; 0; 0)$ và các hoán vị. Vậy phương trình có $3$ nghiệm $(1; 0; 0),\ (0; 1; 0),\ (0; 0; 1)$.

**Thí dụ 9.** *Tìm các nghiệm nguyên dương của hệ phương trình $\begin{cases} x^3 + y^3 + 3xyz = z^3 \\ (2x + 2y)^2 = z^3 \end{cases}$.*

**Lời giải.** Đặt $t = -z$, phương trình thứ nhất trở thành $x^3 + y^3 + t^3 - 3xyt = 0 \Leftrightarrow \left[\begin{array}{l} x + y + t = 0 \\ x = y = t = -z < 0 \text{ (loại)} \end{array}\right.$. Với $x + y = z$, thay vào phương trình thứ hai được $4z^2 = z^3 \Rightarrow z = 4$, suy ra $x + y = 4$. Vậy nghiệm nguyên dương của hệ là $(1; 3; 4),\ (3; 1; 4),\ (2; 2; 4)$.

## Ứng dụng 3. Tính giá trị biểu thức

**Thí dụ 10.** *Cho $a^3 + b^3 + c^3 = 3abc$ và $a + b + c \ne 0$. Tính giá trị biểu thức $M = \dfrac{a^2 + b^2 + c^2}{(a + b + c)^2}$.*

**Lời giải.** Vì $a + b + c \ne 0$ nên $a = b = c$. Vậy $M = \dfrac{3a^2}{9a^2} = \dfrac{1}{3}$.

**Thí dụ 11.** *Cho $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0$. Tính $N = \dfrac{xy}{z^2} + \dfrac{yz}{x^2} + \dfrac{zx}{y^2}$.*

**Lời giải.** Từ $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0 \Rightarrow \dfrac{1}{x^3} + \dfrac{1}{y^3} + \dfrac{1}{z^3} = \dfrac{3}{xyz}$. Do đó $N = xyz\left(\dfrac{1}{x^3} + \dfrac{1}{y^3} + \dfrac{1}{z^3}\right) = 3$.

**Thí dụ 12.** *Cho $xyz \ne 0$ thỏa mãn $x^3 y^3 + y^3 z^3 + x^3 z^3 = 3x^2 y^2 z^2$. Tính $P = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right)$.*

**Lời giải.** Đặt $a = xy,\ b = yz,\ c = zx$, ta có $a^3 + b^3 + c^3 = 3abc \Leftrightarrow a + b + c = 0$ hoặc $a = b = c$.
- Nếu $xy + yz + zx = 0$ thì $(x + y)z = -xy,\ (y + z)x = -yz,\ (z + x)y = -zx$, suy ra $P = \dfrac{(x + y)z}{yz}\cdot\dfrac{(y + z)x}{zx}\cdot\dfrac{(z + x)y}{xy} = -1$.
- Nếu $a = b = c \Rightarrow x = y = z \Rightarrow P = 8$.

## Bài tập đề nghị

1. Cho $x + y + z = 0$. Tính giá trị biểu thức $A = \dfrac{x^3 + y^3 + z^3}{-xyz}$.
2. Cho $xy + yz + zx = 0$ và $xyz \ne 0$. Tính $B = \dfrac{yz}{x^2} + \dfrac{zx}{y^2} + \dfrac{xy}{z^2}$.
3. Rút gọn biểu thức:
   $$C = \frac{x^3 + y^3 + z^3 - 3xyz}{xy^2 + xz(2y + z)}\cdot\frac{x(y^2 + z) + y + (x - xy)}{(x - y)^2 + (y - z)^2 + (z - x)^2}.$$
4. Giải phương trình: $(x - 3)^3 + (x + 1)^3 = 8(x - 1)^3$.
5. Giải phương trình: $\sqrt[3]{x + 1} + \sqrt[3]{x + 2} + \sqrt[3]{x + 3} = 0$.
6. Tìm nghiệm nguyên của hệ phương trình: $\begin{cases} x + 2y + 3z = 6 \\ (x - 1)^3 + (2y - 3)^3 - (3z - 2)^3 = 18 \end{cases}$.
7. Chứng minh rằng nếu $a^3 + b^3 + c^3 \ne 3abc$ thì hệ phương trình sau có nghiệm duy nhất:
   $$\begin{cases} ax + by + cz = 0 \\ bx + cy + az = 0 \\ cx + ay + bz = 0 \end{cases}.$$
