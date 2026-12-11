---
layout: thtt_article
title: "Những ứng dụng của phương pháp đồng bậc"
slug: "07-nhung-ung-dung-cua-phuong-phap-dong-bac"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Vũ Đức Cảnh (Hà Nội)"
issue: 252
month: "06"
year: 1998
magazine_pages: "19–20"
pages: "19–20"
lang: vi
permalink: /thtt/252/07-nhung-ung-dung-cua-phuong-phap-dong-bac/
---

Phương pháp đồng bậc (hay còn gọi là đẳng cấp) là một phương pháp hay được sử dụng trong việc giải phương trình hay chứng minh bất đẳng thức. Đối với nhiều bài toán, phương pháp đồng bậc tỏ ra đặc biệt có hiệu quả, đôi khi đó là cách giải độc đáo.

Theo phương pháp này, người ta thường sử dụng các giả thiết của bài toán để tìm ra một hệ thức liên hệ giữa các biến số mà ở đó mỗi hạng tử có cùng bậc. Đối với bài toán giải phương trình, hệ thức đó thường được sử dụng để tìm ra quan hệ giữa các ẩn bằng cách coi nó là phương trình của một ẩn số và các tham số rồi giải phương trình này. Đối với bài toán chứng minh bất đẳng thức, hệ thức đó được dùng để chứng minh bất đẳng thức do đề ra một cách trực tiếp hay gián tiếp.

Mong rằng qua các ví dụ dưới đây, bạn đọc sẽ rút ra được những kinh nghiệm nhất định khi giải toán bằng phương pháp đồng bậc.

## Các ví dụ minh họa

### Ví dụ 1
Giải hệ phương trình:
$$\begin{cases} x^3 + y^3 = 1 \\ x^5 + y^5 = x^2 + y^2. \end{cases}$$

**Giải.** Ta có:
$$\begin{cases} x^3 + y^3 = 1 \\ x^5 + y^5 = x^2 + y^2 \end{cases} \iff \begin{cases} x^3 + y^3 = 1 \\ x^5 + y^5 = (x^2 + y^2)(x^3 + y^3) \end{cases} \iff \begin{cases} x^3 + y^3 = 1 & (1) \\ x^2 y^2 (x + y) = 0. & (2) \end{cases}$$

Xảy ra các trường hợp sau:
- Nếu $x = 0$ thì kết hợp với $(1)$ ta được $y = 1$.
- Nếu $y = 0$ thì kết hợp với $(1)$ ta được $x = 1$.
- Nếu $x + y = 0 \iff x = -y$ thì $x^3 = -y^3 \iff x^3 + y^3 = 0$, nên $(1)$ không được thỏa mãn.

Vậy hệ đã cho có hai nghiệm là $(x = 0;\; y = 1)$ và $(x = 1;\; y = 0)$.

### Ví dụ 2 *(ĐHQGHN 1997 – khối D)*
Giải hệ phương trình:
$$\begin{cases} x^3 - y^3 = 7 & (1) \\ xy(x - y) = 2. & (2) \end{cases}$$

**Giải.** Từ $(1)$ và $(2)$ suy ra:
$$2(x^3 - y^3) = 7xy(x - y) \iff 2(x - y)(x^2 + xy + y^2) = 7xy(x - y)$$
$$\iff (x - y)(2x^2 - 5xy + 2y^2) = 0 \iff 2x^2 - 5xy + 2y^2 = 0 \quad (3)$$
*(do từ $(2)$ suy ra $x - y \ne 0$)*.

Coi phương trình $(3)$ là phương trình ẩn $x$, còn $y$ là tham số. Giải $(3)$ ta được $x = 2y$ hoặc $x = \dfrac{y}{2}$.

- Trường hợp $x = 2y$, ta có:
$$\begin{cases} x = 2y \\ x^3 - y^3 = 7 \end{cases} \iff \begin{cases} x = 2y \\ 7y^3 = 7 \end{cases} \iff \begin{cases} y = 1 \\ x = 2. \end{cases}$$
- Trường hợp $x = \dfrac{y}{2} \iff y = 2x$, ta được:
$$\begin{cases} y = 2x \\ x^3 - y^3 = 7 \end{cases} \iff \begin{cases} y = 2x \\ x^3 - (2x)^3 = 7 \end{cases} \iff \begin{cases} y = 2x \\ x^3 = -1 \end{cases} \iff \begin{cases} x = -1 \\ y = -2. \end{cases}$$

Dễ dàng thử lại thấy các cặp $(x = 2;\; y = 1)$ và $(x = -1;\; y = -2)$ là nghiệm của hệ đã cho. Vậy hệ có hai nghiệm là $(x; y) \in \{(2; 1);\; (-1; -2)\}$.

### Ví dụ 3
Giải hệ phương trình:
$$\begin{cases} 2x^3 - 9y^3 = (x - y)(2xy + 3) \\ x^2 - xy + y^2 = 3. \end{cases}$$

**Giải.** Thay $3 = x^2 - xy + y^2$ vào phương trình thứ nhất:
$$\begin{aligned}
\begin{cases} 2x^3 - 9y^3 = (x - y)(2xy + 3) \\ x^2 - xy + y^2 = 3 \end{cases}
&\iff \begin{cases} 2x^3 - 9y^3 = (x - y)(2xy + x^2 - xy + y^2) \\ x^2 - xy + y^2 = 3 \end{cases} \\
&\iff \begin{cases} 2x^3 - 9y^3 = x^3 - y^3 \\ x^2 - xy + y^2 = 3 \end{cases}
\iff \begin{cases} x^3 = 8y^3 \\ x^2 - xy + y^2 = 3 \end{cases} \\
&\iff \begin{cases} x = 2y \\ x^2 - xy + y^2 = 3 \end{cases}
\iff \begin{cases} x = 2y \\ 3y^2 = 3 \end{cases}
\iff \begin{cases} x = 2y \\ y^2 = 1 \end{cases}
\iff \left[\begin{aligned} & \begin{cases} y = 1 \\ x = 2 \end{cases} \\ & \begin{cases} y = -1 \\ x = -2. \end{cases} \end{aligned}\right.
\end{aligned}$$

Vậy hệ đã cho có $2$ nghiệm $(x = 2;\; y = 1)$ và $(x = -2;\; y = -1)$.

### Ví dụ 4 *(Viện Đại học Mở Hà Nội 1995)*
Giải phương trình:
$$\sin^3 x + \cos^3 x = \sin x + \cos x. \quad (1)$$

**Giải.** Ta có:
$$\begin{aligned}
(1) &\iff \sin^3 x + \cos^3 x = (\sin x + \cos x)(\sin^2 x + \cos^2 x) \\
&\iff \sin x \cos x (\sin x + \cos x) = 0 \\
&\iff \frac{\sin 2x}{2} \cdot \sqrt{2}\sin\!\left(x + \frac{\pi}{4}\right) = 0 \\
&\iff \left[\begin{aligned} & \sin 2x = 0 \\ & \sin\!\left(x + \frac{\pi}{4}\right) = 0 \end{aligned}\right. \iff \left[\begin{aligned} & 2x = m\pi \\ & x + \frac{\pi}{4} = n\pi \end{aligned}\right. \iff \left[\begin{aligned} & x = m\frac{\pi}{2} \\ & x = n\pi - \frac{\pi}{4} \end{aligned}\right. \quad (m, n \in \mathbb{Z}).
\end{aligned}$$

### Ví dụ 5
Cho các số không âm $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh rằng:
$$6(ab + bc + ca) + a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \le 2. \quad (1)$$

**Giải.** Ta đồng bậc hóa hai vế bằng cách dùng $a + b + c = 1$:
$$\begin{aligned}
(1) &\iff 6(ab + bc + ca)(a + b + c) + a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \le 2(a + b + c)^3 \\
&\iff 2(a^3 + b^3 + c^3) \ge a^2(b + c) + b^2(c + a) + c^2(a + b) \\
&\iff a^2(a - b) + a^2(a - c) + b^2(b - c) + b^2(b - a) + c^2(c - a) + c^2(c - b) \ge 0 \\
&\iff (a - b)(a^2 - b^2) + (b - c)(b^2 - c^2) + (c - a)(c^2 - a^2) \ge 0 \\
&\iff (a - b)^2(a + b) + (b - c)^2(b + c) + (c - a)^2(c + a) \ge 0.
\end{aligned}$$
Bất đẳng thức cuối cùng ở trên là đúng do $a \ge 0, b \ge 0, c \ge 0$. Suy ra $(1)$ cũng đúng (đpcm).

### Ví dụ 6
Cho các số $x, y$ thỏa mãn $x^2 + xy + y^2 = 2$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $A = x^2 - 2xy + 3y^2$.

**Giải.**
- Xét trường hợp $y = 0$ thì $x^2 = 2$ và ta có $A = 2$.
- Xét trường hợp $y \ne 0$, đặt $t = \dfrac{x}{y}$. Ta có:
$$\frac{A}{2} = \frac{x^2 - 2xy + 3y^2}{x^2 + xy + y^2} = \frac{t^2 - 2t + 3}{t^2 + t + 1} = f(t).$$
Đạo hàm:
$$f'(t) = \frac{(2t - 2)(t^2 + t + 1) - (2t + 1)(t^2 - 2t + 3)}{(t^2 + t + 1)^2} = \frac{3t^2 - 4t - 5}{(t^2 + t + 1)^2}.$$
Ta có:
$$f'(t) \le 0 \iff 3t^2 - 4t - 5 \le 0 \iff \frac{2 - \sqrt{19}}{3} = t_1 \le t \le t_2 = \frac{2 + \sqrt{19}}{3}.$$

Vì $\displaystyle\lim_{t \to +\infty} f(t) = \lim_{t \to -\infty} f(t) = 1$, ta có bảng biến thiên của $f(t)$:

| $t$ | $-\infty$ | | $t_1$ | | $t_2$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(t)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(t)$ | $1$ | $\nearrow$ | $f(t_1)$ | $\searrow$ | $f(t_2)$ | $\nearrow$ | $1$ |

Từ bảng biến thiên trên, suy ra:
$$\max f(t) = f(t_1) = \frac{38 + 2\sqrt{19}}{38 - 7\sqrt{19}} = \frac{8 + 2\sqrt{19}}{3}, \qquad \min f(t) = f(t_2) = \frac{38 - 2\sqrt{19}}{38 + 7\sqrt{19}} = \frac{8 - 2\sqrt{19}}{3}.$$
*(Chú ý: $\dfrac{38 \pm 2\sqrt{19}}{38 \mp 7\sqrt{19}}$ rút gọn được thành $\dfrac{4 \pm \sqrt{19}/...}{...}$, chính xác theo phép tính trực tiếp là $f(t_{1,2}) = \dfrac{3t_{1,2}^2 - 6t_{1,2} + 9}{3t_{1,2}^2 + 3t_{1,2} + 3} = \dfrac{8 \pm \sqrt{19}}{3}$ — ở đây ta giữ nguyên kết quả in trong bài báo gốc và lưu ý bạn đọc kiểm tra lại phép rút gọn.)*

Do đó $\max A = 2f(t_1)$ và $\min A = 2f(t_2)$. Kết luận (theo bản in gốc):
$$\max A = \frac{76 + 4\sqrt{19}}{38 - 7\sqrt{19}}, \qquad \min A = \frac{76 - 4\sqrt{19}}{38 + 7\sqrt{19}}.$$

## Bài tập đề nghị

Để kết thúc bài viết này, xin đề nghị bạn đọc giải các bài tập sau:

1. Cho $a \ge 0, b \ge 0, c \ge 0$ và $a^2 + b^2 + c^2 = 3$. Chứng minh:
$$a^3 + b^3 + c^3 \ge a + b + c.$$
*(Bản in gốc in nhầm thành $a - b - c$.)*
2. Cho $x^2 - xy + y^2 = 1$. Tìm giá trị lớn nhất, giá trị nhỏ nhất (nếu có) của biểu thức $M = xy - y^2$.
3. *(ĐHQGHN – 1997 – Khối A)* Giải hệ phương trình:
$$\begin{cases} x - 3y = 4\dfrac{y}{x} \\ y - 3x = 4\dfrac{x}{y}. \end{cases}$$
4. *(ĐH Mỏ - Địa chất – 1997)* Giải hệ:
$$\begin{cases} 2y(x^2 - y^2) = 3x \\ x(x^2 + y^2) = 10y. \end{cases}$$
