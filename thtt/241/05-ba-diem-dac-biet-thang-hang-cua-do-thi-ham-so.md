---
layout: thtt_article
title: "Ba điểm đặc biệt thẳng hàng của đồ thị hàm số"
slug: "05-ba-diem-dac-biet-thang-hang-cua-do-thi-ham-so"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Hữu Hoài (TP Hồ Chí Minh)"
issue: 241
month: "07"
year: 1997
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/241/05-ba-diem-dac-biet-thang-hang-cua-do-thi-ham-so/
---

Ở tạp chí số 236 (2/1997), tác giả My Duy Thọ đã giúp các bạn một phương pháp để chứng minh 3 điểm uốn của đồ thị thẳng hàng và chứng minh 3 điểm cực trị nằm trên một parabol. Tất nhiên, phương pháp này không nhấn mạnh là dùng cho 3 điểm đặc biệt nào mà khái quát chung cho 3 điểm đặc biệt nào đó.

Bài báo này giúp thêm các bạn một số thí dụ luyện tập và sử dụng thêm phương pháp vectơ.

## I. Ví dụ 1

Chứng minh rằng họ các đồ thị sau luôn qua 3 điểm cố định thẳng hàng:

a) $(C_m): y = (m + 2)x^3 + 2(m + 2)x^2 - (m + 3)x - 2m + 1$

b) $(C_m): y = (m + 1)x^3 - (2m - 1)x - m + 1$

c) $(C_m): y = (m - 3)x^3 - 4(m - 3)x^2 - (m + 1)x + m$.

### Bài giải

**a)** Tọa độ 3 điểm cố định là nghiệm hệ phương trình:
$$\begin{cases} x^3 + 2x^2 - x - 2 = 0 \\ y = 2x^3 + 4x^2 - 3x + 1 \end{cases} \Leftrightarrow \begin{cases} (x + 2)(x^2 - 1) = 0 \\ y = 2x^3 + 4x^2 - 3x + 1 \end{cases}$$
$$\Leftrightarrow \begin{cases} x = -2 \\ y = 7 \end{cases} \;\lor\; \begin{cases} x = 1 \\ y = 4 \end{cases} \;\lor\; \begin{cases} x = -1 \\ y = 6. \end{cases}$$

Suy ra họ $(C_m)$ qua $A(-2; 7)$, $B(1; 4)$, $C(-1; 6)$ cố định, có $\overrightarrow{AB} = (3; -3)$, $\overrightarrow{AC} = (1; -1) \Rightarrow \overrightarrow{AB} = 3\overrightarrow{AC}$. Tức $A, B, C$ thẳng hàng.

**b)** Tương tự dẫn đến hệ:
$$\begin{cases} x^3 - 2x - 1 = 0 & (1) \\ y = x^3 - x + 1. & (2) \end{cases}$$

Ta khử $x^3$ từ $(1), (2)$ được hệ mới:
$$\begin{cases} x^3 - 2x - 1 = 0 \\ y = (2x + 1) - x + 1 \end{cases} \Leftrightarrow \begin{cases} (x + 1)(x^2 - x - 1) = 0 \\ y = x + 2. \end{cases}$$

Hệ này có 3 nghiệm: $(-1; 1)$, $\left(\dfrac{1 - \sqrt{5}}{2}; \dfrac{5 - \sqrt{5}}{2}\right)$, $\left(\dfrac{1 + \sqrt{5}}{2}; \dfrac{5 + \sqrt{5}}{2}\right)$ nghiệm đúng phương trình đường thẳng $y = x + 2$. Vậy $(C_m)$ qua 3 điểm cố định thẳng hàng.

**c)** Xét hệ:
$$\begin{cases} x^3 - 4x^2 - x + 1 = 0 & (1) \\ y = -3x^3 + 12x^2 - x. & (2) \end{cases}$$

Xét hàm $f(x) = x^3 - 4x^2 - x + 1$ liên tục trên các đoạn $[-1; 0]$, $[0; 1]$, $[1; 5]$ và có $f(-1) = -3 < 0$, $f(0) = 1 > 0$, $f(1) = -3 < 0$, $f(5) = 21 > 0$ nên phương trình $(1)$ có 3 nghiệm $x_1 \in (-1; 0)$, $x_2 \in (0; 1)$, $x_3 \in (1; 5)$.

Bây giờ ta chia đa thức $y$ cho $f(x)$ được $y = -3f(x) - 4x + 3$. Như vậy hệ trên tương đương với:
$$\begin{cases} x^3 - 4x^2 - x + 1 = 0 \\ y = -4x + 3. \end{cases}$$

Hệ này có 3 nghiệm $(x_i; y_i)$ nghiệm đúng phương trình đường thẳng $y = -4x + 3$. Vậy $(C_m)$ luôn qua 3 điểm cố định thẳng hàng.

## II. Ví dụ 2

Chứng minh rằng mỗi đồ thị sau có 3 điểm uốn thẳng hàng:

a) $(C): y = \dfrac{2x - 1}{x^2 - x + 1}$

b) $(C): y = \dfrac{x - 1}{x^2 - 2x + 2}$

c) $(C): y = \dfrac{x - 1}{x^2 - 3x + 3}$.

### Bài giải

**a)** Ta có:
$$y'' = \frac{2(2x - 1)(x^2 - x - 2)}{(x^2 - x + 1)^3}.$$

Bảng xét dấu $y''$:

| $x$ | $-\infty$ | | $-1$ | | $\frac{1}{2}$ | | $2$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y''$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |

Đồ thị đi qua 3 điểm uốn $A(-1; -1)$, $B\left(\dfrac{1}{2}; 0\right)$, $C(2; 1)$.

Ta có $\overrightarrow{AB} = \left(\dfrac{3}{2}; 1\right)$, $\overrightarrow{BC} = \left(\dfrac{3}{2}; 1\right) \Rightarrow \overrightarrow{AB} = \overrightarrow{BC}$. Vậy 3 điểm uốn thẳng hàng.

**b)** Ta có:
$$y'' = \frac{2(x - 1)(x^2 - 2x - 2)}{(x^2 - 2x + 2)^3}.$$

Bảng xét dấu $y''$:

| $x$ | $-\infty$ | | $1 - \sqrt{3}$ | | $1$ | | $1 + \sqrt{3}$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y''$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |

Điểm uốn có tọa độ là nghiệm hệ:
$$\begin{cases} (x - 1)(x^2 - 2x - 2) = 0 \\ y = \dfrac{x - 1}{x^2 - 2x + 2} \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 0 \end{cases} \;\lor\; \begin{cases} x^2 - 2x - 2 = 0 \\ y = \dfrac{x - 1}{(x^2 - 2x - 2) + 4} \end{cases} \Leftrightarrow \begin{cases} x = 1 \lor x = 1 \pm \sqrt{3} \\ y = \dfrac{x - 1}{4}. \end{cases}$$

Suy ra 3 điểm uốn cùng thuộc đường thẳng $y = \dfrac{x - 1}{4}$.

**c)** Tập xác định: $\mathbb{R}$. Ta có:
$$y'' = \frac{2(x^3 - 3x^2 + 3)}{(x^2 - 3x + 3)^3}.$$

Đặt $g(x) = x^3 - 3x^2 + 3$. Hàm $g(x)$ liên tục trên các đoạn $[-1; 0]$, $[0; 2]$, $[2; 3]$ và có $g(-1) = -1 < 0$, $g(0) = 3 > 0$, $g(2) = -1 < 0$, $g(3) = 3 > 0 \Rightarrow g(x) = 0$ có 3 nghiệm $-1 < x_1 < 0 < x_2 < 2 < x_3 < 3$.

Bảng xét dấu $y''$:

| $x$ | $-\infty$ | | $x_1$ | | $x_2$ | | $x_3$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y''$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |

Tọa độ điểm uốn là nghiệm hệ:
$$\begin{cases} x^3 - 3x^2 + 3 = 0 \\ y = \dfrac{x - 1}{x^2 - 3x + 3} \end{cases} \Leftrightarrow \begin{cases} x(x^2 - 3x + 3) = 3x - 3 \\ y = \dfrac{x - 1}{x^2 - 3x + 3} \end{cases} \Leftrightarrow \begin{cases} \dfrac{x}{3} = \dfrac{x - 1}{x^2 - 3x + 3} \\ y = \dfrac{x}{3}. \end{cases}$$

Tọa độ 3 điểm uốn nghiệm đúng phương trình đường thẳng $y = \dfrac{x}{3}$ nên 3 điểm uốn thẳng hàng.

## Bài tập đề nghị

1. Chứng minh rằng đồ thị $(C)$ của hàm số
$$y = \frac{x^2\cos\alpha - 2x + \cos\alpha}{x^2 - 2x\cos\alpha + 1} \qquad (\alpha \in (0; \pi))$$
có 3 điểm uốn thẳng hàng.

2. Chứng minh rằng họ $(C_m): y = (m - 2)x^3 - 3mx + 2m\cos\alpha$ với $\alpha \in (0; \pi)$ qua 3 điểm cố định thẳng hàng.
*(Chú thích: bản in gốc in nhầm $(m-2)x^2$; đúng là $(m-2)x^3$ để có 3 điểm cố định.)*
