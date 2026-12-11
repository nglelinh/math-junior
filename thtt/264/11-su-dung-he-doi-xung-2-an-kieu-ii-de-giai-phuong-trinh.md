---
layout: thtt_article
title: "Sử dụng hệ đối xứng 2 ẩn kiểu II để giải phương trình"
slug: "11-su-dung-he-doi-xung-2-an-kieu-ii-de-giai-phuong-trinh"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Nguyễn Lưu"
issue: 264
month: "06"
year: 1999
magazine_pages: "20, 22"
pages: "20, 22"
lang: vi
permalink: /thtt/264/11-su-dung-he-doi-xung-2-an-kieu-ii-de-giai-phuong-trinh/
---

*Nguyễn Lưu (Trường PTTH năng khiếu Hà Tĩnh)*

Bài viết này trình bày một số phương trình ở bậc phổ thông trung học mà cách giải trực tiếp chúng phức tạp. Nếu biết dựa vào tính chất của các hàm số ngược, sử dụng các phép đặt ẩn phụ thích hợp ta có thể đưa về một hệ đối xứng kiểu II với cách giải quen thuộc.

### Ví dụ 1

*Giải phương trình $(8\cos^3 x + 1)^3 = 162\cos x - 27$.*

**Giải.** Đặt $2\cos x = X$ $(*)$, $|X| \le 2$, có:
$$(X^3 + 1)^3 = 81X - 27.$$

Tiếp tục đặt $X^3 + 1 = 3Y$. Khi đó có hệ:
$$\begin{cases} X^3 + 1 = 3Y & (1) \\ Y^3 + 1 = 3X & (2) \end{cases}$$

Nếu $X > Y$ thì $X^3 + 1 > Y^3 + 1$ nên từ $(1)$ và $(2)$ ta có $3Y > 3X$ hay $Y > X$, mâu thuẫn. Nếu $X < Y$ thì các bất đẳng thức trên cùng đổi chiều nên cũng không thỏa mãn. Do đó $X = Y$. Từ đó ta có:
$$X^3 - 3X + 1 = 0 \iff 8\cos^3 x - 6\cos x + 1 = 0 \iff 2\cos 3x + 1 = 0 \iff \cos 3x = -\frac{1}{2}$$
$$\iff x = \pm\frac{2\pi}{9} + \frac{2k\pi}{3} \quad (k \in \mathbb{Z}).$$

Từ cách giải bài toán trên ta có thể giải lớp phương trình dạng:
$$\bigl[(f(x))^3 + 1\bigr]^3 = 81 f(x) - 27.$$

### Ví dụ 2

*Chứng minh rằng với mọi $a$, phương trình $a^3 \cos^4 x + \sin x - a = 0$ luôn có nghiệm.*

**Giải.** Phương trình đã cho tương đương với:
$$\begin{aligned}
a^3(1 - \sin^2 x)^2 + \sin x - a = 0
&\iff a(a - a\sin^2 x)^2 + \sin x - a = 0 \\
&\iff \sin x = a - a(a - a\sin^2 x)^2.
\end{aligned}$$

Đặt $\sin x = t$ với $t \in [-1;\, 1]$ ta có $t = a - a(a - at^2)^2$.

Tiếp tục đặt $u = a - at^2$. Khi đó ta có hệ:
$$\begin{cases} u = a - at^2 \\ t = a - au^2 \end{cases} \iff \begin{cases} (u - t)\bigl[(u + t)a - 1\bigr] = 0 \\ u = a - at^2. \end{cases}$$

Hệ tương đương với tuyển 2 hệ sau:
$$(\text{I})\;\begin{cases} u = t \\ at^2 + t - a = 0 \quad (*) \end{cases} \qquad (\text{II})\;\begin{cases} (u + t)a - 1 = 0 \\ u = a - at^2. \end{cases}$$

Xét $(\text{I})$: Gọi vế trái của $(*)$ là $f(t)$ thì $f(-1) \cdot f(1) = -1 < 0$ với mọi $a$. Do tính chất liên tục của $f(t)$ nên $(*)$ luôn có nghiệm $t \in (-1;\, 1)$. Suy ra với $u = t$, phương trình đã cho có nghiệm với mọi $a$ (do đó không cần xét $(\text{II})$ nữa).

### Ví dụ 3

*Giải phương trình $\sin x = \arcsin x$.*

**Giải.** Đặt $\arcsin x = y$. Điều kiện: $|x| \le 1;\; |y| \le 1$, ta có hệ:
$$\begin{cases} \sin x = y \\ \sin y = x \end{cases} \iff \begin{cases} \sin x = y \\ \sin x - \sin y = y - x. \end{cases}$$

Vì $x, y \in [-1;\, 1]$ nên:
- Nếu $x > y$ thì $\sin x - \sin y > 0 > y - x$.
- Nếu $x < y$ thì $\sin x - \sin y < 0 < y - x$.

Vậy hệ đã cho tương đương với hệ:
$$\begin{cases} y = x \\ \sin x = x \quad (*) \\ |x| \le 1;\; |y| \le 1. \end{cases}$$

Xét hàm số $f(x) = \sin x - x$ với $x \in [-1;\, 1]$. Ta có $f'(x) = \cos x - 1 \le 0 \implies$ hàm số luôn nghịch biến trên $\mathbb{R}$, nên $(*) \iff f(x) = f(0) \iff x = 0$.

Vậy phương trình đã cho có nghiệm duy nhất $x = 0$.

### Ví dụ 4

*Giải phương trình $\ln(\sin x + 1) = e^{\sin x} - 1$.*

**Giải.** Điều kiện: $\sin x \ne -1 \iff x \ne -\dfrac{\pi}{2} + 2k\pi$.

Đặt $\sin x = t$ với $-1 < t \le 1$, ta có phương trình $\ln(t + 1) = e^t - 1$. Lại đặt $\ln(t + 1) = y \implies t + 1 = e^y$, ta được hệ:
$$\begin{cases} e^t = y + 1 \\ e^y = t + 1 \end{cases} \iff \begin{cases} e^t = y + 1 \\ e^t - e^y = y - t. \quad (*) \end{cases}$$

- Nếu $t > y$ thì $e^t - e^y > 0 > y - t$.
- Nếu $t < y$ thì $e^t - e^y < 0 < y - t$.

Vậy $(*) \iff \begin{cases} y = t \\ e^t = t + 1. \quad (**) \end{cases}$

Xét hàm số $f(t) = e^t - t - 1$ với $t \ne -1$. Ta có $f'(t) = e^t - 1 = 0 \iff t = 0$.

Lập bảng biến thiên:

| $t$ | $-\infty$ | | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(t)$ | | $-$ | $\| $ | $-$ | $0$ | $+$ | |
| $f(t)$ | | $\searrow$ | $\| $ | $\searrow$ | $0$ | $\nearrow$ | |

Từ đó $t = 0$ là nghiệm duy nhất của phương trình $(**) \implies \sin x = 0 \iff x = k\pi$ ($k \in \mathbb{Z}$).

Tương tự như ví dụ 1 ta có thể giải lớp phương trình dạng:
$$\ln\bigl[f(x) + 1\bigr] = e^{f(x)} - 1.$$

### Ví dụ 5

*Cho $f(x) = x^2 + 2x + m$. Biện luận số nghiệm của phương trình $f(f(x)) = x$.*

**Giải.** Đặt $y = f(x)$ ta có hệ:
$$\begin{aligned}
\begin{cases} f(y) = x \\ f(x) = y \end{cases}
&\iff \begin{cases} y^2 + 2y + m = x \\ x^2 + 2x + m = y \end{cases} \\
&\iff \begin{cases} x^2 + 2x + m = y \\ y^2 - x^2 + 3y - 3x = 0 \end{cases} \\
&\iff \begin{cases} x^2 + 2x + m = y & (1) \\ (y - x)(y + x + 3) = 0. & (2) \end{cases}
\end{aligned}$$

Thế $(1)$ vào $(2)$ ta có phương trình đã cho tương đương với:
$$(x^2 + x + m)(x^2 + 3x + m + 3) = 0 \iff \left[\begin{aligned} m &= -x^2 - x \\ m &= -x^2 - 3x - 3. \end{aligned}\right.$$

Số nghiệm của phương trình ban đầu đúng bằng số điểm chung của đường thẳng $y = m$ với hợp của 2 đồ thị $y = -x^2 - x$ và $y = -x^2 - 3x - 3$. Các bạn có thể giải tiếp tương tự trong bài "Trả lời bạn đọc" số tạp chí 263 (tháng 5–1999).

### Bài tập đề nghị

Giải các phương trình sau:
1) $\sqrt[3]{x - 9} = (x - 3)^3 + 6$
2) $\operatorname{tg}^2 x - 2\operatorname{tg} x - 3 = \sqrt{\operatorname{tg} x + 3}$
3) $\operatorname{tg} x = \operatorname{arctg} x$
4) $x^3 + 1 = 2\sqrt[3]{2x - 1}$

*LTS. Các bạn có thể đọc bài "Thêm một ứng dụng của hàm số ngược" đăng trong tạp chí số 249 (3/98) để có cách nhìn khác về các phương trình này.*
