---
layout: thtt_article
title: "Tìm giá trị lớn nhất và giá trị nhỏ nhất của đa thức bậc hai"
slug: "01-tim-gtln-va-gtnn-cua-da-thuc-bac-hai"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Đức Cảnh (Hà Nội)"
issue: 256
month: "10"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/256/01-tim-gtln-va-gtnn-cua-da-thuc-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Các bạn thân mến! Trong chương trình toán lớp 8, lớp 9, các bạn có thể gặp bài toán tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của đa thức bậc hai, chẳng hạn như:

"Tìm GTNN của biểu thức $M = x^2 + 2y^2 - 2xy + 2x - 10y$". Có thể giải bài toán này như sau:

Ta có:
$$\begin{aligned}
M &= (x^2 - 2xy + y^2) + (2x - 2y) + 1 + (y^2 - 8y + 16) - 17 \\
  &= \bigl[(x - y)^2 + 2(x - y) + 1\bigr] + (y - 4)^2 - 17 \\
  &= (x - y + 1)^2 + (y - 4)^2 - 17 \ge -17.
\end{aligned}$$

Khi $x = 3$ và $y = 4$ thì $M = -17$. Vậy GTNN của $M$ bằng $-17$.

Tuy nhiên, lời giải trên có vẻ thiếu tự nhiên, thiếu một đường lối chung. Đối với đa thức hai biến, để đưa các biến vào các bình phương của tổng, có thể dựa vào hằng đẳng thức: $(a+b+c)^2 = a^2 + b^2 + c^2 + 2ab + 2bc + 2ca$, nhưng khi số biến càng nhiều thì việc này càng khó khăn.

Các ví dụ dưới đây sẽ nêu ra một phương pháp tìm GTLN, GTNN của đa thức bậc hai bằng cách "đưa dần" các biến vào trong các bình phương của tổng theo dạng của hằng đẳng thức: $a^2 + 2ab + b^2 = (a+b)^2$.

## Các ví dụ

### Ví dụ 1
Tìm GTNN của biểu thức:
$$A = (x + 1)^2 + (x - 3)^2.$$

**Giải.** Ta có:
$$A = (x^2 + 2x + 1) + (x^2 - 6x + 9) = 2x^2 - 4x + 10 = 2(x^2 - 2x + 1) + 8 = 2(x - 1)^2 + 8 \ge 8.$$

Dấu bằng xảy ra $\iff x - 1 = 0 \iff x = 1$.

Vậy $\min A = 8$.

### Ví dụ 2
Cho $x, y$ là hai số thay đổi nhưng luôn thỏa mãn $x + y = 1$. Tìm GTNN của biểu thức $B = x^3 + y^3 + x^2 + y^2$.

**Giải.** Do $(x+y)^3 = x^3 + y^3 + 3xy(x+y)$ và $(x+y)^2 = x^2 + y^2 + 2xy$ nên ta có:
$$\begin{aligned}
B &= (x + y)^3 - 3xy(x + y) + (x + y)^2 - 2xy \\
  &= 2 - 5xy = 2 - 5x(1 - x) = 5x^2 - 5x + 2 \\
  &= 5\left(x^2 - x + \frac{1}{4}\right) + \frac{3}{4} = 5\left(x - \frac{1}{2}\right)^2 + \frac{3}{4} \ge \frac{3}{4}.
\end{aligned}$$

Khi $x = y = \dfrac{1}{2}$ thì $B = \dfrac{3}{4}$.

Vậy $\min B = \dfrac{3}{4}$.

### Ví dụ 3
Biết rằng $x + y + z = 3$. Tìm GTLN của biểu thức:
$$C = xy + yz + zx.$$

**Giải.** Ta có:
$$\begin{aligned}
C &= xy + z(x + y) = xy + \bigl[3 - (x + y)\bigr](x + y) \\
  &= xy + 3(x + y) - (x + y)^2 \\
  &= -x^2 - y^2 - xy + 3x + 3y \\
  &= -x^2 - (y - 3)x + 3y - y^2 \\
  &= -\left[x^2 + x(y - 3) + \left(\frac{y - 3}{2}\right)^2\right] + 3y - y^2 + \left(\frac{y - 3}{2}\right)^2 \\
  &= -\left(x + \frac{y - 3}{2}\right)^2 + \frac{-3y^2 + 6y + 9}{4} \\
  &= -\left(x + \frac{y - 3}{2}\right)^2 + \frac{-3(y^2 - 2y + 1) + 12}{4} \\
  &= -\left(x + \frac{y - 3}{2}\right)^2 - \frac{3}{4}(y - 1)^2 + 3 \le 3.
\end{aligned}$$

Khi $x = y = z = 1$ thì $C = 3$.

Vậy $\max C$ bằng $3$.

### Ví dụ 4
Tìm GTNN của biểu thức:
$$D = x^2 + 6y^2 + 14z^2 - 8yz + 6zx - 4xy.$$

**Giải.** Ta có:
$$\begin{aligned}
D &= x^2 + 2(3z - 2y)x + 6y^2 + 14z^2 - 8yz \\
  &= \bigl[x^2 + 2(3z - 2y)x + (3z - 2y)^2\bigr] + 6y^2 + 14z^2 - 8yz - (3z - 2y)^2 \\
  &= (x + 3z - 2y)^2 + 2y^2 + 4yz + 5z^2 \\
  &= (x - 2y + 3z)^2 + 2(y^2 + 2yz + z^2) + 3z^2 \\
  &= (x - 2y + 3z)^2 + 2(y + z)^2 + 3z^2 \ge 0.
\end{aligned}$$

Khi $x = y = z = 0$ thì $D = 0$.

Vậy $\min D = 0$.

### Ví dụ 5
Tìm GTNN của biểu thức:
$$E = x^2 + 2y^2 + 3z^2 - 2xy + 2xz - 2x - 2y - 8z + 1998.$$

**Giải.** Ta có:
$$\begin{aligned}
E &= x^2 - 2x(y - z + 1) + 2y^2 + 3z^2 - 2y - 8z + 1998 \\
  &= \bigl[x^2 - 2x(y - z + 1) + (y - z + 1)^2\bigr] + 2y^2 + 3z^2 - 2y - 8z + 1998 - (y - z + 1)^2 \\
  &= \bigl[x - (y - z + 1)\bigr]^2 + y^2 + 2z^2 + 2yz - 4y - 6z + 1997 \\
  &= (x - y + z - 1)^2 + y^2 + 2y(z - 2) + 2z^2 - 6z + 1997 \\
  &= (x - y + z - 1)^2 + \bigl[y^2 + 2y(z - 2) + (z - 2)^2\bigr] + 2z^2 - 6z + 1997 - (z - 2)^2 \\
  &= (x - y + z - 1)^2 + (y + z - 2)^2 + z^2 - 2z + 1993 \\
  &= (x - y + z - 1)^2 + (y + z - 2)^2 + (z^2 - 2z + 1) + 1992 \\
  &= (x - y + z - 1)^2 + (y + z - 2)^2 + (z - 1)^2 + 1992 \ge 1992.
\end{aligned}$$

Khi $x = y = z = 1$ thì $E = 1992$.

Vậy $\min E = 1992$.

## Bài tập luyện tập

Cuối cùng, mời các bạn luyện tập với một số bài tập sau:

- **Bài tập 1:** Cho $x + 2y = 3$. Tìm GTNN của biểu thức $M = x^2 + 2y^2$.
- **Bài tập 2:** Cho $a, b, c, d$ là $4$ số thực thỏa mãn $a + b = c + d$. Tìm GTNN của biểu thức $N = (x + a)(x + b)(x + c)(x + d)$.
- **Bài tập 3:** Cho $x + y + z = 3$. Tìm GTNN của biểu thức:
  $$P = x^2 + y^2 + z^2 + xy + yz + zx.$$
- **Bài tập 4:** Biết rằng $x \ne 0$. Tìm GTLN của biểu thức:
  $$Q = \frac{x^2 - 2x - 1}{x^2}.$$
- **Bài tập 5:** Tìm GTNN của biểu thức:
  $$R = x^2 + y^2 + xy + x + y.$$
