---
layout: thtt_article
title: "Phương pháp chứng minh bất đẳng thức bằng định lý Viète"
slug: "01-phuong-phap-chung-minh-bat-dang-thuc-bang-dinh-ly-viete"
section: "Dành cho Trung học cơ sở"
author: "Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)"
issue: 502
month: "04"
year: 2019
magazine_pages: "1–2, 5"
lang: vi
permalink: /thtt/502/01-phuong-phap-chung-minh-bat-dang-thuc-bang-dinh-ly-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong nhiều trường hợp ta sẽ gặp khó khăn nếu cố gắng tìm cách chứng minh các bất đẳng thức một cách trực tiếp với các biến ban đầu. Trong bài viết này, chúng tôi xin giới thiệu phương pháp sử dụng định lý Viète để chứng minh lớp các bài toán nêu trên:

- **Bước 1.** Sử dụng định lý Viète chuyển bất đẳng thức cần chứng minh thành bất đẳng thức giữa các nghiệm của đa thức $f(x) = ax^2 + bx + c$ ($a \ne 0$).
- **Bước 2.** Sử dụng các bất đẳng thức đại số để chứng minh bất đẳng thức giữa các nghiệm. Từ đó suy ra điều phải chứng minh.

---

### Bài 1
*Xét các số thực $a, b, c$ sao cho phương trình $ax^2 + bx + c = 0$ có hai nghiệm thuộc đoạn $[0; 1]$. Hãy tìm giá trị lớn nhất của biểu thức*
$$P = \frac{(a - b)(2a - b)}{a(a - b + c)}.$$

**Lời giải.** Giả sử hai nghiệm của phương trình đã cho là $x_1, x_2$. Theo định lí Viète ta có:
$$x_1 + x_2 = -\frac{b}{a} \quad \text{và} \quad x_1 x_2 = \frac{c}{a}.$$

Chia cả tử và mẫu của $P$ cho $a^2 \ne 0$ ta được:
$$P = \frac{\left(1 - \dfrac{b}{a}\right)\left(2 - \dfrac{b}{a}\right)}{1 - \dfrac{b}{a} + \dfrac{c}{a}} = \frac{(1 + x_1 + x_2)(2 + x_1 + x_2)}{1 + x_1 + x_2 + x_1 x_2} = 2 + \frac{x_1^2 + x_2^2 + x_1 + x_2}{1 + x_1 + x_2 + x_1 x_2}. \quad (1)$$

Mặt khác, $x_1, x_2 \in [0; 1] \Rightarrow x_1^2 + x_2^2 \le x_1 + x_2 \le 1 + x_1 x_2$, nên từ $(1)$ suy ra:
$$P \le 2 + \frac{1 + x_1 + x_2 + x_1 x_2}{1 + x_1 + x_2 + x_1 x_2} = 3.$$

Đẳng thức xảy ra khi:
$$\begin{cases} x_1 = x_2 = 1 \\ \text{hoặc } x_1 = 0;\; x_2 = 1 \end{cases} \Rightarrow \begin{cases} 2a = 2c = -b \ne 0 \\ \text{hoặc } c = 0;\; a = -b \ne 0. \end{cases}$$

---

### Bài 2
*Cho phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm thuộc đoạn $[0; 1]$. Hãy tìm giá trị lớn nhất của biểu thức*
$$P = \frac{5a^2 - 6ab + b^2}{2a^2 - 2ab + ac}.$$

**Lời giải.** Giả sử hai nghiệm của phương trình đã cho là $x_1, x_2$. Theo định lí Viète ta có:
$$x_1 + x_2 = -\frac{b}{a} \quad \text{và} \quad x_1 x_2 = \frac{c}{a}.$$

Chia cả tử và mẫu của $P$ cho $a^2 \ne 0$ ta được:
$$P = \frac{5 - 6\dfrac{b}{a} + \left(\dfrac{b}{a}\right)^2}{2 - 2\dfrac{b}{a} + \dfrac{c}{a}} = \frac{5 + 6(x_1 + x_2) + (x_1 + x_2)^2}{2 + 2(x_1 + x_2) + x_1 x_2}. \quad (1)$$

Không mất tính tổng quát, giả sử $0 \le x_1 \le x_2 \le 1 \Rightarrow \begin{cases} x_1^2 \le x_1 x_2 \\ x_2^2 \le 1 \end{cases} \Rightarrow (x_1 + x_2)^2 = x_1^2 + x_2^2 + 2x_1 x_2 \le 3x_1 x_2 + 1$.

Từ $(1)$ suy ra:
$$P \le \frac{5 + 6(x_1 + x_2) + 3x_1 x_2 + 1}{2 + 2(x_1 + x_2) + x_1 x_2} = \frac{3\bigl[2 + 2(x_1 + x_2) + x_1 x_2\bigr]}{2 + 2(x_1 + x_2) + x_1 x_2} = 3.$$

Đẳng thức xảy ra khi:
$$\begin{cases} x_1 = x_2 = 1 \\ \text{hoặc } x_1 = 0;\; x_2 = 1 \end{cases} \Rightarrow \begin{cases} 2a = 2c = -b \ne 0 \\ \text{hoặc } c = 0;\; a = -b \ne 0. \end{cases}$$

---

### Bài 3
*Cho phương trình $ax^2 + bx + c = 0$ ($a > 0$) có hai nghiệm không nhỏ hơn $2$. Chứng minh*
$$(4a - b)\left(2 + \sqrt{\frac{c}{a}}\right) \ge 2(4a - 2b + c).$$

**Lời giải.** Giả sử hai nghiệm của phương trình đã cho là $x_1, x_2$. Theo định lí Viète ta có $x_1 + x_2 = -\frac{b}{a}$ và $x_1 x_2 = \frac{c}{a}$. Do đó:
$$\begin{aligned}
(4a - b)\left(2 + \sqrt{\frac{c}{a}}\right) \ge 2(4a - 2b + c)
&\Leftrightarrow \left(4 - \frac{b}{a}\right)\left(2 + \sqrt{\frac{c}{a}}\right) \ge 2\left(4 - 2\frac{b}{a} + \frac{c}{a}\right) \\
&\Leftrightarrow (4 + x_1 + x_2)\bigl(2 + \sqrt{x_1 x_2}\bigr) \ge 2\bigl[4 + 2(x_1 + x_2) + x_1 x_2\bigr] \\
&\Leftrightarrow \frac{4 + x_1 + x_2}{4 + 2(x_1 + x_2) + x_1 x_2} \ge \frac{2}{2 + \sqrt{x_1 x_2}} \\
&\Leftrightarrow \frac{4 + x_1 + x_2}{(2 + x_1)(2 + x_2)} \ge \frac{2}{2 + \sqrt{x_1 x_2}} \\
&\Leftrightarrow \frac{1}{2 + x_1} + \frac{1}{2 + x_2} \ge \frac{2}{2 + \sqrt{x_1 x_2}} \\
&\Leftrightarrow \frac{1}{1 + \dfrac{x_1}{2}} + \frac{1}{1 + \dfrac{x_2}{2}} \ge \frac{2}{1 + \sqrt{\dfrac{x_1}{2} \cdot \dfrac{x_2}{2}}}. \quad (1)
\end{aligned}$$

Đặt $u = \sqrt{\dfrac{x_1}{2}}$, $v = \sqrt{\dfrac{x_2}{2}}$ ($u, v > 0$), ta có $uv = \sqrt{\dfrac{x_1}{2}\cdot\dfrac{x_2}{2}} \ge \sqrt{\dfrac{2 \cdot 2}{4}} = 1$. Bất đẳng thức trên tương ứng với:
$$\frac{1}{1 + u^2} + \frac{1}{1 + v^2} \ge \frac{2}{1 + uv}.$$

Bất đẳng thức này đúng với mọi $uv \ge 1$ (bạn đọc tự chứng minh BĐT cơ bản này). Vậy bất đẳng thức $(1)$ cũng đúng, ta có điều cần chứng minh.

---

### Bài 4
*Cho phương trình $ax^3 + (b - a)x^2 + (c - b)x - c = 0$ $(1)$ ($a \ne 0$) có ba nghiệm là độ dài ba cạnh của một tam giác. Chứng minh rằng*
$$\frac{2a - b}{a + c - b} + \frac{a}{b} > 0.$$

**Lời giải.** Ta có:
$$(1) \Leftrightarrow (x - 1)(ax^2 + bx + c) = 0 \Leftrightarrow \left[\begin{aligned} &x_1 = 1 \\ &ax^2 + bx + c = 0 \quad (2). \end{aligned}\right.$$

Gọi hai nghiệm của phương trình $(2)$ là $x_2, x_3$. Theo định lí Viète ta có $x_2 + x_3 = -\frac{b}{a}$ và $x_2 x_3 = \frac{c}{a}$. Ta có:
$$\begin{aligned}
\frac{2a - b}{a + c - b} + \frac{a}{b} > 0
&\Leftrightarrow \frac{2 - \dfrac{b}{a}}{1 + \dfrac{c}{a} - \dfrac{b}{a}} + \frac{a}{b} > 0 \\
&\Leftrightarrow \frac{2 + x_2 + x_3}{1 + x_2 x_3 + x_2 + x_3} - \frac{1}{x_2 + x_3} > 0 \\
&\Leftrightarrow (2 + x_2 + x_3)(x_2 + x_3) - (1 + x_2 x_3 + x_2 + x_3) > 0 \\
&\Leftrightarrow x_2 + x_3 - 1 + x_2^2 + x_3^2 + x_2 x_3 > 0. \quad (*)
\end{aligned}$$

Vì $x_1 = 1$, $x_2$, $x_3$ là độ dài ba cạnh của một tam giác nên $x_2 + x_3 - 1 > 0$. Suy ra bất đẳng thức $(*)$ đúng. Vậy ta có điều phải chứng minh.

---

### Bài 5
*Cho $a, b, c$ là các số thực thỏa mãn $a > 0$; $bc = 3a^2$; $a + b + c = abc$. Chứng minh rằng*
$$a \ge \sqrt{\frac{1 + 2\sqrt{3}}{3}}.$$

**Lời giải.** Từ giả thiết ta có:
$$\begin{cases} bc = 3a^2 \\ b + c = abc - a = 3a^3 - a. \end{cases}$$

Theo định lí Viète đảo suy ra $b, c$ là hai nghiệm của phương trình $X^2 - (3a^3 - a)X + 3a^2 = 0$ $(1)$. Phương trình $(1)$ có nghiệm khi:
$$\Delta = (3a^3 - a)^2 - 12a^2 \ge 0 \Leftrightarrow a^2(9a^4 - 6a^2 - 11) \ge 0 \Leftrightarrow (3a^2 - 1)^2 - 12 \ge 0 \Leftrightarrow a^2 \ge \frac{1 + 2\sqrt{3}}{3}.$$

Vì $a > 0$ nên $a \ge \sqrt{\dfrac{1 + 2\sqrt{3}}{3}}$.

---

### Bài 6
*Cho $a, b, c$ là các số thực thỏa mãn $a + b + c = 5$ và $ab + bc + ca = 8$. Chứng minh rằng*
$$1 \le a \le \frac{7}{3};\quad 1 \le b \le \frac{7}{3};\quad 1 \le c \le \frac{7}{3}.$$

**Lời giải.** Từ giả thiết ta có:
$$\begin{cases} a + b = 5 - c \\ ab = 8 - c(a + b) = c^2 - 5c + 8. \end{cases}$$

Theo định lí Viète đảo thì $a, b$ là hai nghiệm của phương trình $X^2 + (c - 5)X + c^2 - 5c + 8 = 0$ $(1)$. Phương trình $(1)$ có nghiệm khi:
$$\Delta = (c - 5)^2 - 4(c^2 - 5c + 8) \ge 0 \Leftrightarrow 3c^2 - 10c + 7 \le 0 \Leftrightarrow (c - 1)(3c - 7) \le 0 \Leftrightarrow 1 \le c \le \frac{7}{3}.$$

Do $a, b, c$ có vai trò như nhau nên ta cũng có $1 \le a \le \frac{7}{3}$ và $1 \le b \le \frac{7}{3}$. Bài toán đã được chứng minh.

---

### Bài 7
*Cho phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm thuộc đoạn $[0; 2]$. Hãy tìm giá trị lớn nhất của biểu thức*
$$P = \frac{8a^2 - 6ab + b^2}{4a^2 - 2ab + ac}.$$

**Lời giải.** Gọi hai nghiệm của phương trình đã cho là $x_1, x_2$. Theo định lí Viète ta có $x_1 + x_2 = -\frac{b}{a}$ và $x_1 x_2 = \frac{c}{a}$.

Chia cả tử và mẫu của $P$ cho $a^2 \ne 0$ ta được:
$$P = \frac{8 - 6\dfrac{b}{a} + \left(\dfrac{b}{a}\right)^2}{4 - 2\dfrac{b}{a} + \dfrac{c}{a}} = \frac{8 + 6(x_1 + x_2) + (x_1 + x_2)^2}{4 + 2(x_1 + x_2) + x_1 x_2}. \quad (1)$$

Không mất tính tổng quát, giả sử $0 \le x_1 \le x_2 \le 2 \Rightarrow \begin{cases} x_1^2 \le x_1 x_2 \\ x_2^2 \le 4 \end{cases} \Rightarrow (x_1 + x_2)^2 = x_1^2 + x_2^2 + 2x_1 x_2 \le 3x_1 x_2 + 4$.

Từ $(1)$ suy ra:
$$P \le \frac{8 + 6(x_1 + x_2) + 3x_1 x_2 + 4}{4 + 2(x_1 + x_2) + x_1 x_2} = \frac{3\bigl[4 + 2(x_1 + x_2) + x_1 x_2\bigr]}{4 + 2(x_1 + x_2) + x_1 x_2} = 3.$$

Đẳng thức xảy ra khi:
$$\begin{cases} x_1 = x_2 = 2 \\ \text{hoặc } x_1 = 0;\; x_2 = 2 \end{cases} \Rightarrow \begin{cases} 4a = c = -b \ne 0 \\ \text{hoặc } c = 0;\; b = -2a \ne 0. \end{cases}$$

---

### Bài 8
*Giả sử phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm $x_1, x_2$ thỏa mãn $ax_1 + bx_2 + c = 0$. Tính giá trị của biểu thức $M = a^2 c + ac^2 + b^3 - 3abc$.*

**Lời giải.** Gọi hai nghiệm của phương trình đã cho là $x_1, x_2$. Theo định lí Viète ta có $x_1 + x_2 = -\frac{b}{a}$ và $x_1 x_2 = \frac{c}{a}$.

Ta có:
$$ax_1 + bx_2 + c = 0 \Rightarrow x_1 + \frac{b}{a}x_2 + \frac{c}{a} = 0 \Rightarrow x_1 - (x_1 + x_2)x_2 + x_1 x_2 = 0 \Rightarrow x_1 - x_2^2 = 0 \Rightarrow x_1 = x_2^2.$$

Suy ra $\begin{cases} x_2^2 + x_2 = -\dfrac{b}{a} \\ x_2^3 = \dfrac{c}{a}. \end{cases}$ Khi đó:
$$\begin{aligned}
M &= a^3\left[\frac{c}{a} + \left(\frac{c}{a}\right)^2 + \left(\frac{b}{a}\right)^3 - 3\cdot\frac{b}{a}\cdot\frac{c}{a}\right] \\
&= a^3\left[x_2^3 + x_2^6 - (x_2^2 + x_2)^3 + 3(x_2^2 + x_2)x_2^3\right] \\
&= a^3 x_2^3\left[1 + x_2^3 - (x_2 + 1)^3 + 3(x_2^2 + x_2)\right] \\
&= a^3 x_2^3\left[1 + x_2^3 - x_2^3 - 3x_2^2 - 3x_2 - 1 + 3x_2^2 + 3x_2\right] = 0.
\end{aligned}$$

Vậy $M = 0$.
