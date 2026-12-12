---
layout: thtt_article
title: "Vận dụng định lí Viète vào việc giải các dạng toán thường gặp có liên quan đến phương trình bậc hai"
slug: 01-van-dung-dinh-li-viete-vao-viec-giai-cac-dang-toan-thuong-gap-co-lien-quan-den-phuong-trinh-bac-hai
section: "Dành cho Trung học cơ sở"
author: "Phạm Trọng Thư (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 481
month: "07"
year: 2017
magazine_pages: "1–5"
pages: [3, 4, 5, 6, 7]
lang: vi
permalink: /thtt/481/01-van-dung-dinh-li-viete-vao-viec-giai-cac-dang-toan-thuong-gap-co-lien-quan-den-phuong-trinh-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong các kì thi tuyển sinh lớp 10 THPT, lớp 10 chuyên và kì thi chọn học sinh giỏi toán bậc THCS, những bài toán liên quan đến phương trình bậc hai vận dụng định lí Viète xuất hiện rất phổ biến: tính giá trị biểu thức, tìm tham số theo hệ thức nghiệm, chứng minh bất đẳng thức, tìm GTLN–GTNN, toán số học, giao điểm đồ thị và hệ phương trình hai ẩn. Bài viết hệ thống lại kiến thức trọng tâm và sáu dạng toán tiêu biểu.

## A. Kiến thức cần nhớ

**Định lí Viète.** Nếu phương trình $ax^2 + bx + c = 0$ ($a \neq 0$) có hai nghiệm $x_1, x_2$ thì
$$x_1 + x_2 = -\frac{b}{a}, \quad x_1 x_2 = \frac{c}{a}.$$

Ngược lại, nếu hai số $u, v$ có tổng $u + v = S$, tích $uv = P$ và $S^2 \ge 4P$ thì $u$ và $v$ là hai nghiệm của phương trình $X^2 - SX + P = 0$.

**Ý nghĩa:**
- Nhẩm nghiệm nhanh trong các trường hợp đặc biệt.
- Tính giá trị các biểu thức đối xứng của nghiệm và xét dấu nghiệm mà không cần giải trực tiếp phương trình.

## B. Một số dạng toán liên quan

### Dạng 1. Vận dụng định lí Viète vào bài toán tính giá trị của biểu thức

**Thí dụ 1.** Cho $x_1, x_2$ là các nghiệm của phương trình $x^2 + 2017x + 1 = 0$ và $x_3, x_4$ là các nghiệm của phương trình $x^2 + 2018x + 1 = 0$. Tính giá trị biểu thức $M = (x_1 + x_3)(x_2 + x_3)(x_1 - x_4)(x_2 - x_4)$.

**Lời giải.** Hai phương trình đều có hai nghiệm phân biệt; theo định lí Viète:
$$x_1 + x_2 = -2017, \quad x_3 + x_4 = -2018, \quad x_1 x_2 = x_3 x_4 = 1.$$
Suy ra:
$$\begin{aligned}
M &= \bigl(x_1 x_2 + (x_1 + x_2)x_3 + x_3^2\bigr)\bigl(x_1 x_2 - (x_1 + x_2)x_4 + x_4^2\bigr) \\
  &= \bigl(1 - 2017x_3 + x_3^2\bigr)\bigl(1 + 2017x_4 + x_4^2\bigr) \\
  &= \bigl(x_3^2 + 2018x_3 + 1 - 4035x_3\bigr)\bigl(x_4^2 + 2018x_4 + 1 - x_4\bigr) \\
  &= (-4035x_3)(-x_4) = 4035 x_3 x_4 = 4035.
\end{aligned}$$

**Thí dụ 2.** Giả sử phương trình $ax^2 + bx + c = 0$ ($a \neq 0$) có hai nghiệm $x_1, x_2$ thỏa mãn $ax_1 + bx_2 + c = 0$. Tính $M = a^2 c + ac^2 + b^3 - 3abc$. *(Đề thi TS vào lớp 10 THPT chuyên Nguyễn Trãi, Hải Dương năm học 2005–2006).*

**Lời giải.** Chia hai vế hệ thức giả thiết cho $a \neq 0$ ta được $x_1 + \dfrac{b}{a}x_2 + \dfrac{c}{a} = 0$ $(*)$. Áp dụng định lí Viète $x_1 + x_2 = -\dfrac{b}{a}$, $x_1 x_2 = \dfrac{c}{a}$, thay vào $(*)$:
$$x_1 - x_2(x_1 + x_2) + x_1 x_2 = 0 \Leftrightarrow x_1 = x_2^2.$$
Khi đó:
$$M = a^3\left(\frac{c}{a} + \left(\frac{c}{a}\right)^2 + \left(\frac{b}{a}\right)^3 - 3\cdot\frac{b}{a}\cdot\frac{c}{a}\right) = a^3\bigl[x_2^3 + x_2^6 - (x_2^2 + x_2)^3 + 3(x_2^2 + x_2)x_2^3\bigr] = 0.$$

### Dạng 2. Tìm tham số để các nghiệm thỏa mãn một hệ thức

**Thí dụ 3.** Tìm $m$ để phương trình $(x^2 - 1)(x + 4)(x + 6) = m$ có bốn nghiệm phân biệt $x_1, x_2, x_3, x_4$ thỏa mãn
$$\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4} = -\frac{2}{5}.$$

**Lời giải.** Viết lại phương trình thành $(x^2 + 5x + 4)(x^2 + 5x - 6) = m$ $(1)$. Đặt $t = x^2 + 5x + \dfrac{25}{4} = \left(x + \dfrac{5}{2}\right)^2 \ge 0$, $(1)$ trở thành $(4t - 9)(4t - 49) = 16m$, tức là
$$16t^2 - 232t + 441 - 16m = 0. \quad (2)$$
Phương trình đầu có bốn nghiệm phân biệt khi và chỉ khi $(2)$ có hai nghiệm dương phân biệt $t_1, t_2$:
$$\begin{cases} \Delta' = 256m + 6400 > 0 \\ S = \dfrac{29}{2} > 0 \\ P = \dfrac{441 - 16m}{16} > 0 \end{cases} \Leftrightarrow -25 < m < \frac{441}{16}. \quad (3)$$
Gọi $x_1, x_2$ là nghiệm của $4x^2 + 20x + 25 - 4t_1 = 0$ $(4)$ và $x_3, x_4$ là nghiệm của $4x^2 + 20x + 25 - 4t_2 = 0$ $(5)$. Theo định lí Viète:
$$x_1 + x_2 = x_3 + x_4 = -5, \quad x_1 x_2 = \frac{25 - 4t_1}{4}, \quad x_3 x_4 = \frac{25 - 4t_2}{4}, \quad t_1 + t_2 = \frac{29}{2}, \quad t_1 t_2 = \frac{441 - 16m}{16}.$$
Do đó
$$-\frac{2}{5} = \frac{x_1 + x_2}{x_1 x_2} + \frac{x_3 + x_4}{x_3 x_4} = -\frac{20}{25 - 4t_1} - \frac{20}{25 - 4t_2} = -20\cdot\frac{50 - 4(t_1 + t_2)}{625 - 100(t_1 + t_2) + 16t_1 t_2} = \frac{10}{-24 - m},$$
suy ra $m = 1$ (thỏa mãn $(3)$).

*Các biểu thức đối xứng thường dùng:*
$$\begin{aligned}
(x_1 - x_2)^2 &= (x_1 + x_2)^2 - 4x_1 x_2; \\
x_1^2 + x_2^2 &= (x_1 + x_2)^2 - 2x_1 x_2; \\
x_1^3 + x_2^3 &= (x_1 + x_2)^3 - 3x_1 x_2(x_1 + x_2); \\
x_1^4 + x_2^4 &= \bigl((x_1 + x_2)^2 - 2x_1 x_2\bigr)^2 - 2x_1^2 x_2^2.
\end{aligned}$$

### Dạng 3. Chứng minh bất đẳng thức, tìm GTLN và GTNN

**Thí dụ 4.** Cho ba số thực $a, b, c$ thỏa mãn $a > 0$, $bc = 3a^2$, $a + b + c = abc$. Chứng minh rằng $a \ge \sqrt{\dfrac{1 + 2\sqrt{3}}{3}}$.

**Lời giải.** Ta có $bc = 3a^2$ và $b + c = abc - a = 3a^3 - a$. Theo định lí Viète đảo, $b, c$ là nghiệm của phương trình $x^2 - (3a^3 - a)x + 3a^2 = 0$ $(*)$. Điều kiện có nghiệm là
$$\Delta = a^2(9a^4 - 6a^2 - 11) \ge 0 \Rightarrow a^2 \ge \frac{1 + 2\sqrt{3}}{3}.$$
Vì $a > 0$ nên $a \ge \sqrt{\dfrac{1 + 2\sqrt{3}}{3}}$.

**Thí dụ 5.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a \neq 0$ và $4a + 9b + 24c = 0$. Tính khoảng cách nhỏ nhất giữa hai nghiệm của phương trình $2ax^2 + 3bx + 4c = 0$.

**Lời giải.** Từ giả thiết có $c = -\dfrac{4a + 9b}{24}$. Biệt thức thu gọn:
$$\Delta' = 9b^2 - 32ac = 9b^2 + 32a\left(\frac{4a + 9b}{24}\right) = 9\left(b + \frac{2a}{3}\right)^2 + \frac{4a^2}{3} > 0,$$
nên phương trình luôn có hai nghiệm phân biệt $x_1, x_2$ với $x_1 + x_2 = -\dfrac{3b}{2a}$ và $x_1 x_2 = \dfrac{2c}{a} = -\dfrac{4a + 9b}{12a}$. Khoảng cách giữa hai nghiệm là
$$|x_1 - x_2| = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \sqrt{\left(\frac{3b}{2a}\right)^2 + 4\left(\frac{4a + 9b}{12a}\right)} = \sqrt{\left(\frac{3b + 2a}{2a}\right)^2 + \frac{1}{3}} \ge \frac{\sqrt{3}}{3}.$$
Giá trị nhỏ nhất là $\dfrac{\sqrt{3}}{3}$, đạt được khi $2a = -3b = -24c$ (khi đó phương trình là $6ax^2 - 6ax - a = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{15}}{6}$).

**Thí dụ 6.** Cho phương trình $ax^2 + bx + c = 0$ ($a \neq 0$) có hai nghiệm $m, n$ thỏa mãn $0 \le m \le n \le 1$. Tìm GTLN của $P = \dfrac{5a^2 - 6ab + b^2}{2a^2 - 2ab + ac}$.

**Lời giải.** Từ $0 \le m \le n \le 1$ suy ra $m^2 \le mn$ và $n^2 \le 1$, do đó $(m + n)^2 - 2mn \le mn + 1 \Rightarrow (m + n)^2 \le 3mn + 1$. Với $m + n = -\dfrac{b}{a}$ và $mn = \dfrac{c}{a}$, ta có
$$P = \frac{5 - \dfrac{6b}{a} + \left(\dfrac{b}{a}\right)^2}{2 - \dfrac{2b}{a} + \dfrac{c}{a}} = \frac{5 + 6(m + n) + (m + n)^2}{2 + 2(m + n) + mn} \le \frac{5 + 6(m + n) + 3mn + 1}{2 + 2(m + n) + mn} = 3.$$
Dấu bằng xảy ra khi $m = n = 1$ (tức $2c = -b = 2a$) hoặc $m = 0, n = 1$ (tức $b = -a, c = 0$). Vậy $\max P = 3$.

### Dạng 4. Một số bài toán số học

**Thí dụ 7.** Cho phương trình $2x^2 + mx + 2n + 8 = 0$ ($m, n \in \mathbb{Z}$) có các nghiệm đều là số nguyên. Chứng minh $m^2 + n^2$ là hợp số *(TS lớp 10 chuyên TP. HCM, 2010–2011)*.

**Lời giải.** Gọi $x_1, x_2 \in \mathbb{Z}$ là hai nghiệm. Theo Viète: $x_1 + x_2 = -\dfrac{m}{2}$, $x_1 x_2 = n + 4$. Do đó
$$m^2 + n^2 = (2x_1 + 2x_2)^2 + (x_1 x_2 - 4)^2 = (x_1^2 + 4)(x_2^2 + 4),$$
là tích của hai số nguyên lớn hơn $1$ nên là hợp số.

**Thí dụ 8.** Cho phương trình $x^2 - 2(m - 1)x + 2m - 6 = 0$ có hai nghiệm $x_1, x_2$. Tìm $m \in \mathbb{Z}^+$ để $A = \left(\dfrac{x_1}{x_2}\right)^2 + \left(\dfrac{x_2}{x_1}\right)^2 \in \mathbb{Z}$.

**Lời giải.** Vì $\Delta' = (m - 2)^2 + 3 > 0 \; \forall m$, phương trình luôn có hai nghiệm phân biệt thỏa $x_1 + x_2 = 2(m - 1)$, $x_1 x_2 = 2m - 6$. Ta có
$$A = \frac{\bigl((x_1 + x_2)^2 - 2x_1 x_2\bigr)^2}{(x_1 x_2)^2} - 2 = \left(2m + \frac{16}{2m - 6}\right)^2 - 2.$$
Với $m \in \mathbb{Z}^+$, điều kiện $A \in \mathbb{Z}$ kéo theo $(2m - 6) \mid 16$, tức $2m - 6 \in \{\pm 1; \pm 2; \pm 4; \pm 8; \pm 16\}$, cho $m \in \{1; 2; 4; 5; 7; 11\}$.

### Dạng 5. Bài toán liên quan đến parabol $y = ax^2$ ($a \neq 0$)

**Thí dụ 9.** Cho $(P): y = 2x^2$ và $(d): y = 2ax + 1$ ($a \neq 0$). Tìm $a \in \mathbb{N}$ để $(d)$ cắt $(P)$ tại hai điểm $M, N$ với $MN = \sqrt{15}$.

**Lời giải.** Xét $2x^2 - 2ax - 1 = 0$, có $\Delta' = a^2 + 2 > 0$, $x_1 + x_2 = a$, $x_1 x_2 = -\dfrac{1}{2}$. Từ $MN^2 = (x_2 - x_1)^2\bigl(1 + 4(x_1 + x_2)^2\bigr) = 15$ ta thu được $(a^2 + 2)(1 + 4a^2) = 15 \Leftrightarrow 4a^4 + 9a^2 - 13 = 0 \Leftrightarrow a^2 = 1$. Vì $a \in \mathbb{N}$ nên $a = 1$.

**Thí dụ 10.** Cho $(P): y = 2ax^2$ ($a > 0$) và $(d): 4x - y - 2a^2 = 0$. Tìm $a$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $M, N$ sao cho $T = \dfrac{8}{x_M + x_N} + \dfrac{1}{2x_M x_N}$ nhỏ nhất.

**Lời giải.** Phương trình hoành độ giao điểm $ax^2 - 2x + a^2 = 0$ có hai nghiệm phân biệt khi $1 - a^3 > 0 \Leftrightarrow 0 < a < 1$. Với $x_M + x_N = \dfrac{2}{a}$ và $x_M x_N = a$, ta có
$$T = 4a + \frac{1}{2a} \ge 2\sqrt{4a \cdot \frac{1}{2a}} = 2\sqrt{2}.$$
Đẳng thức đạt được tại $a = \dfrac{1}{2\sqrt{2}} \in (0; 1)$.

### Dạng 6. Giải hệ phương trình hai ẩn

**Thí dụ 11.** Giải hệ phương trình $\begin{cases} 54x^2 - 78xy + 24y^2 = 0 \\ 3x + y + \dfrac{1}{3x - y} = 3. \end{cases}$

**Lời giải.** Điều kiện $3x - y \neq 0$. Phương trình đầu tương đương $\left(\dfrac{3x + y}{3x - y}\right)^2 - 9\left(\dfrac{3x + y}{3x - y}\right) + 14 = 0$, suy ra $\dfrac{3x + y}{3x - y} \in \{2; 7\}$.
- Nếu $\dfrac{3x + y}{3x - y} = 7$: kết hợp $3x + y + \dfrac{1}{3x - y} = 3$, ta thấy $3^2 - 4 \cdot 7 = -19 < 0$ nên vô nghiệm.
- Nếu $\dfrac{3x + y}{3x - y} = 2$: thì $3x + y$ và $\dfrac{1}{3x - y}$ là nghiệm của $X^2 - 3X + 2 = 0 \Leftrightarrow X \in \{1; 2\}$, cho hai nghiệm $(x; y) = \left(\dfrac{1}{4}; \dfrac{1}{4}\right)$ và $(x; y) = \left(\dfrac{1}{2}; \dfrac{1}{2}\right)$ (đều thỏa mãn điều kiện).

## Bài tập tự luyện

- **Bài 1.** Với $x_1 > x_2$ là hai nghiệm của $x^2 - \dfrac{\sqrt{83}}{4}x + \dfrac{19}{16} = 0$, hãy tính $x_1^3 - x_2^3$ mà không giải phương trình.
- **Bài 2.** Cho $x_1, x_2, x_3, x_4$ là bốn nghiệm của $(x + 2)(x + 4)(x + 6)(x + 8) = 1$. Tính tích $x_1 x_2 x_3 x_4$.
- **Bài 3.** Giả sử $(x - 1)(x - 2)(x - 4)(x - 8) = m$ có bốn nghiệm khác $0$ là $x_1, x_2, x_3, x_4$. Chứng minh tổng $\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dfrac{1}{x_3} + \dfrac{1}{x_4}$ không phụ thuộc $m$.
- **Bài 4.** Tìm $m$ sao cho $x^2 - 2(m - 1)x + 2m + 1 = 0$ có hai nghiệm $x_1, x_2$ thỏa mãn $2x_2 - x_1 = 8$.
- **Bài 5.** Tìm $m$ để $2x^2 - (3m - 2)x - 2 = 0$ có hai nghiệm phân biệt $x_1, x_2$ sao cho $\dfrac{3}{2}(x_1 - x_2)^2 + 2\left(\dfrac{x_1 - x_2}{2} + \dfrac{1}{x_1} - \dfrac{1}{x_2}\right)^2$ nhỏ nhất.
- **Bài 6.** Tìm $a, b$ để $x^2 + 2ax + 1 = 0$ và $x^2 + 2bx + 31 = 0$ có nghiệm chung và $|a| + |b|$ đạt GTNN.
- **Bài 7.** Cho $x^2 - 4mx - 2m = 0$ có hai nghiệm phân biệt $x_1, x_2$. Tìm GTNN của $P = \dfrac{m^2}{x_2^2 + 4mx_1 + 6m} + \dfrac{x_1^2 + 4mx_2 + 6m}{m^2}$.
- **Bài 8.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $|a(b - c)| > |b^2 - ac| + |c^2 - ab|$ và $ax^2 + bx + c = 0$ có nghiệm thực. Chứng minh phương trình có nghiệm thực dương nhỏ hơn $\sqrt{3} - 1$.
- **Bài 9.** Tìm $k$ để hai nghiệm $x_1, x_2$ của $x^2 + 2kx + 6 = 0$ thỏa $\left(\dfrac{x_1}{x_2}\right)^2 + \left(\dfrac{x_2}{x_1}\right)^2 \ge 5$.
- **Bài 10.** Cho các số thực $x, y, z$ thỏa mãn $x + y + z = 5$ và $xy + yz + zx = 8$. Chứng minh $1 \le x, y, z \le \dfrac{7}{3}$.
- **Bài 11.** Tìm mọi $a \in \mathbb{N}$ để $x^2 - a^2 x + a + 1 = 0$ có nghiệm nguyên.
- **Bài 12.** Tìm mọi $a \in \mathbb{R}$ để $2x^2 - \left(4a + \dfrac{11}{2}\right)x + 4a^2 + 7 = 0$ có nghiệm nguyên.
- **Bài 13.** Tìm số nguyên lớn nhất không vượt quá $(4 + \sqrt{15})^7$.
- **Bài 14.** Cho $(P): y = x^2$ và $(d): y = -mx + m + 2$ ($m \neq 0$). Tìm $m$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $A, B$ thỏa $|x_A - x_B| = \sqrt{29}$.
- **Bài 15.** Cho $(P): y = \dfrac{1}{2}x^2$ và $(d): y = -\dfrac{3}{m}x + 3$ ($m \neq 0$). Chứng minh $(d)$ cắt $(P)$ tại hai điểm phân biệt $A, B$ với $AB > 2\sqrt{6}$.
- **Bài 16.** Giải hệ phương trình $\begin{cases} (x^2 - 2x)(3x + 4y) = 6 \\ x^2 + x + 4y = 5. \end{cases}$
- **Bài 17.** Cho hệ $\begin{cases} x - 4y - 4 = 0 \\ x^2 + y^2 - 3x - 3y - 22 + m = 0. \end{cases}$ Khi hệ có hai nghiệm $(x_1; y_1)$ và $(x_2; y_2)$, tìm $m$ sao cho $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = 7$.
