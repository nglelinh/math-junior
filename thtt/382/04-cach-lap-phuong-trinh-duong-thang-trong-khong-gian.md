---
layout: thtt_article
title: "Cách lập phương trình đường thẳng trong không gian"
slug: "04-cach-lap-phuong-trinh-duong-thang-trong-khong-gian"
section: "Chuẩn bị thi vào Đại học"
author: "Trần Văn Xuân (GV trường Đại học Bạc Liêu)"
issue: 382
month: "04"
year: 2009
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/382/04-cach-lap-phuong-trinh-duong-thang-trong-khong-gian/
---

Để lập được phương trình (PT) đường thẳng trong không gian, ta cần nắm được các yếu tố xác định đường thẳng như điểm, vectơ chỉ phương hoặc cặp mặt phẳng chứa nó. Ta biết PT tổng quát của đường thẳng có dạng

$$\begin{cases} Ax + By + Cz + D = 0 \\ A'x + B'y + C'z + D' = 0 \end{cases}$$

với $A^2 + B^2 + C^2 \neq 0$, $A'^2 + B'^2 + C'^2 \neq 0$ và $A : B : C \neq A' : B' : C'$. Do đó bài toán viết PT tổng quát của đường thẳng quy về viết PT tổng quát của các mặt phẳng.

### I. Phương trình tổng quát của mặt phẳng

Viết phương trình tổng quát của mặt phẳng $ax + by + cz + d = 0$ ($a^2 + b^2 + c^2 \neq 0$) thực chất là xác định các hệ số $a, b, c, d$.

**Hướng 1.** Coi $a, b, c, d$ là ẩn số để tạo ra một hệ PT (xác định một ẩn khác $0$ rồi gán bằng $1$, hoặc biểu thị các ẩn còn lại qua nó).

#### Thí dụ 1

*Viết phương trình mặt phẳng cách đều bốn điểm $A(3; 5; -1), B(7; 5; 3), C(9; -1; 5), D(5; 3; -3)$.*

**Lời giải.** Ta thiết lập hệ:

$$\begin{cases}
|3a + 5b - c + d| = |7a + 5b + 3c + d| \\
|7a + 5b + 3c + d| = |9a - b + 5c + d| \\
|9a - b + 5c + d| = |5a + 3b - 3c + d| \\
a^2 + b^2 + c^2 \neq 0.
\end{cases}$$

Khử trị tuyệt đối ta được tám hệ, chẳng hạn $\begin{cases} a + c = 0 \\ b = 0 \\ d \text{ tùy ý} \end{cases}$, cho họ mặt phẳng $x - z + m = 0$ ($m \in \mathbb{R}$). $\square$

#### Thí dụ 2

*Cho $A(0; 0; 1), B(1; 1; 0)$. Viết phương trình mặt phẳng $(\alpha)$ chứa $AB$ và tạo với $(Oxy)$ một góc $\varphi$ sao cho $\cos\varphi = \dfrac{1}{\sqrt{6}}$.*

**Lời giải.** Giả sử $(\alpha): ax + by + cz + d = 0$. Từ các điều kiện lập được hệ:

$$\begin{cases} c + d = 0 \\ a + b + d = 0 \\ \sqrt{6}\,|c| = \sqrt{a^2 + b^2 + c^2} \\ a^2 + b^2 + c^2 \neq 0 \end{cases} \iff \begin{cases} c = -d \neq 0 \\ a = -2d, \; b = d \quad (\text{hoặc } a = d, \; b = -2d). \end{cases}$$

PT mặt phẳng là $-2x + y - z + 1 = 0$ (hoặc $x - 2y - z + 1 = 0$). $\square$

**Hướng 2.** Xác định vectơ pháp tuyến (VTPT) $(a; b; c)$ bằng tích có hướng của cặp vectơ chỉ phương (VTCP) của mặt phẳng, hoặc qua các bài toán quỹ tích (mặt phẳng cách $(\alpha)$ một khoảng $h$; mặt phẳng qua $A$ song song $(\alpha)$; mặt phẳng qua $A$ vuông góc $\Delta$).

### II. Phương trình tổng quát của đường thẳng

#### Dạng 1. Biết sẵn một mặt phẳng $(\alpha)$, tìm mặt phẳng $(\beta)$ còn lại

- **Bài toán 1.** *Viết PT hình chiếu vuông góc $d$ của $\Delta$ trên $(P)$.* — $d = (P) \cap (Q)$ với $(Q)$ chứa $\Delta$ và vuông góc $(P)$.
- **Bài toán 2.** *Viết PT đường thẳng $d$ qua $A$, vuông góc $\Delta$ và nằm trong $(P)$.* — $d = (P) \cap (Q)$ với $(Q)$ qua $A$ và vuông góc $\Delta$.

#### Dạng 2. Cả hai mặt phẳng $(\alpha)$ và $(\beta)$ đều cần xác định

*(Giả sử $d_i$ đi qua $M_i$ có VTCP $\vec{u}_i$, mặt phẳng $(\alpha_i)$ có VTPT $\vec{n}_i$).*

- **Bài toán 3.** *$d$ qua $A$, cắt $d_1$ và $d_2$.* — $(P)$ qua $A$ có cặp VTCP $\vec{u}_1, \overrightarrow{AM_1}$; $(Q)$ qua $A$ có cặp VTCP $\vec{u}_2, \overrightarrow{AM_2}$.
- **Bài toán 4.** *$d$ qua $A$, cắt $d_1$ và song song $d_2$.* — $(P)$ như Bài toán 3; $(Q)$ qua $A$ có cặp VTCP $\vec{u}_2, \overrightarrow{AM_2}$.
- **Bài toán 5.** *$d$ qua $A$, cắt $d_1$ và vuông góc $d_2$.* — $(P)$ như Bài toán 3; $(Q)$ qua $A$ có VTPT $\vec{u}_2$.
- **Bài toán 6.** *$d$ song song $d_1$, cắt $d_2$ và $d_3$.* — $(P)$ qua $M_2$ có cặp VTCP $\vec{u}_1, \vec{u}_2$; $(Q)$ qua $M_3$ có cặp VTCP $\vec{u}_1, \vec{u}_3$.
- **Bài toán 7.** *$d$ qua $A$, cắt $d_1$ và song song $(\alpha)$.* — $(P)$ xác định bởi $A$ và $d_1$; $(Q)$ qua $A$ và song song $(\alpha)$.

#### Thí dụ 3

*Cho hai đường thẳng $d_1: \dfrac{x - 2}{2} = \dfrac{y - 3}{3} = \dfrac{z + 4}{-5}$ và $d_2: \dfrac{x + 1}{3} = \dfrac{y - 4}{-2} = \dfrac{z - 4}{-1}$. Viết phương trình đường vuông góc chung của $d_1$ và $d_2$.*

**Lời giải.** $d_1$ qua $M_1(2; 3; -4)$, VTCP $\vec{u}_1(2; 3; -5)$; $d_2$ qua $M_2(-1; 4; 4)$, VTCP $\vec{u}_2(3; -2; -1)$. Ta có $[\vec{u}_1, \vec{u}_2] = (-13; -13; -13)$ nên $d$ có VTCP $\vec{u}(1; 1; 1)$.

- Mặt phẳng $(\alpha)$ chứa $d, d_1$ có VTPT $\vec{n} = [\vec{u}, \vec{u}_1] = (8; -7; -1)$ và qua $M_1$: $8x - 7y - z + 9 = 0$.
- Tương tự mặt phẳng $(\beta)$ chứa $d, d_2$: $x + 4y - 5z + 5 = 0$.

Vậy PT đường thẳng $d$ là $\begin{cases} 8x - 7y - z + 9 = 0 \\ x + 4y - 5z + 5 = 0. \end{cases}$ $\square$

#### Thí dụ 4

*Cho mặt cầu $(S): (x + 1)^2 + (y - 1)^2 + (z + 1)^2 = \dfrac{16}{9}$. Viết phương trình tiếp tuyến của $(S)$ đi qua $A\!\left(0; 0; \dfrac{1}{3}\right)$ và vuông góc với trục $Oz$.*

**Lời giải.** $(S)$ có tâm $I(-1; 1; -1)$, bán kính $R = \dfrac{4}{3}$. Gọi $(\alpha)$ là mặt phẳng qua $A$ vuông góc $Oz$, có PT $3z - 1 = 0$. Khoảng cách $d(I, (\alpha)) = \dfrac{|3(-1) - 1|}{3} = \dfrac{4}{3} = R$, nên $(\alpha)$ tiếp xúc $(S)$ tại $M$.

Tiếp tuyến $d = AM$ nằm trong $(\alpha)$ và mặt phẳng $(\beta)$ đi qua $A, I$ vuông góc $(\alpha)$. $(\beta)$ có cặp VTCP $\overrightarrow{AI}\!\left(-1; 1; -\dfrac{4}{3}\right)$ và $\vec{n}_\alpha(0; 0; 3)$, suy ra VTPT $\vec{n} = [\overrightarrow{AI}, \vec{n}_\alpha] = (3; 3; 0)$, hay $(\beta): x + y = 0$. Vậy $d: \begin{cases} 3z - 1 = 0 \\ x + y = 0. \end{cases}$ $\square$

### Bài tập tự luyện

1. Viết PT đường thẳng $d$ đi qua $A(3; 2; 1)$, cắt và vuông góc với $d': \dfrac{x}{2} = \dfrac{y}{4} = \dfrac{z + 3}{1}$.
2. Viết PT đường thẳng $d$ vuông góc với $(\alpha): 2x - y - 2z + 1 = 0$, đồng thời cắt hai đường thẳng $d_1: \dfrac{x - 1}{3} = \dfrac{y + 2}{1} = \dfrac{z}{1}$ và $d_2: \begin{cases} x + y - z + 2 = 0 \\ x + 1 = 0. \end{cases}$
3. Cho mặt cầu $(S): x^2 + y^2 + z^2 - 6x + 2y - 2z + 2 = 0$. Viết PT tiếp tuyến với $(S)$ đi qua $A(1; 1; -2)$ và song song với mặt phẳng $(\alpha): x + 2y - 2z + 1 = 0$.
