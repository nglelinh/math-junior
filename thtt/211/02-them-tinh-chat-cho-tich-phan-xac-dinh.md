---
layout: thtt_article
title: "Thêm tính chất cho tích phân xác định"
slug: "02-them-tinh-chat-cho-tich-phan-xac-dinh"
section: "Dành cho các bạn Chuẩn bị thi vào Đại học"
author: "Đàm Văn Nhỉ (Thái Bình)"
issue: 211
month: 1
year: 1995
magazine_pages: "2, 14–15"
lang: vi
permalink: /thtt/211/02-them-tinh-chat-cho-tich-phan-xac-dinh/
---

Sách Giải tích 12 đã giới thiệu khái niệm tích phân xác định, các phương pháp tính, những ứng dụng để tính diện tích, thể tích. Tôi muốn giới thiệu thêm một số tính chất và ứng dụng để các bạn tham khảo; với hi vọng nó có ích cho các đợt thi đại học sắp tới.

## Tính chất 1

Nếu $f(x), g(x)$ khả tích trên $[a, b]$ và $f(x) \le g(x)$ (hoặc $f(x) < g(x)$) thì

$$\int_a^b f(x)\,dx \le \int_a^b g(x)\,dx \quad \left(\text{hoặc } \int_a^b f(x)\,dx < \int_a^b g(x)\,dx\right).$$

Việc chứng minh tính chất này không khó (các bạn dựa vào định nghĩa).

Tính chất này được vận dụng để chứng minh bất đẳng thức.

### Thí dụ 1
Cho $x > 0$, hãy chỉ ra

$$e^x > 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!}, \quad \forall n \ge 1.$$

**Chứng minh:** Quy nạp theo $n$.

Với $n = 1$: Từ $e^t > 1$ với $t > 0$ suy ra

$$\int_0^x e^t\,dt > \int_0^x dt \text{ hay } e^x - 1 > x \Rightarrow e^x > 1 + x.$$

Giả sử với $n = k$ có:

$$e^x > 1 + x + \frac{x^2}{2!} + \dots + \frac{x^k}{k!}, \quad x > 0$$

$$\Rightarrow \int_0^t e^x\,dx > \int_0^t \left(1 + x + \frac{x^2}{2!} + \dots + \frac{x^k}{k!}\right)dx \quad \text{với } t > 0$$

$$\Rightarrow e^t - 1 > t + \frac{t^2}{2!} + \frac{t^3}{3!} + \dots + \frac{t^{k+1}}{(k + 1)!}.$$

Thay $t$ bởi $x$ ta có

$$e^x > 1 + x + \frac{x^2}{2!} + \dots + \frac{x^{k+1}}{(k + 1)!} \Rightarrow \text{đpcm.}$$

### Thí dụ 2
Chứng minh rằng

$$\left[\frac{(2n)!!}{(2n - 1)!!}\right]^2 \cdot \frac{1}{2n + 1} < \frac{\pi}{2} < \left[\frac{(2n)!!}{(2n - 1)!!}\right]^2 \cdot \frac{1}{2n}.$$

**Chứng minh:**

$$\begin{aligned}
I_n = \int_0^{\pi/2} \sin^n x\,dx &= -\sin^{n-1}x\cos x\Big|_0^{\pi/2} + (n - 1)\int_0^{\pi/2} \sin^{n-2}x\cos^2 x\,dx \\
&= (n - 1)\int_0^{\pi/2} \sin^{n-2}x(1 - \sin^2 x)\,dx \Rightarrow I_n = \frac{n - 1}{n} I_{n-2}. \tag{1}
\end{aligned}$$

Qua công thức truy hồi này, ta có:

$$I_{2m} = \int_0^{\pi/2} \sin^{2m}x\,dx = \frac{(2m - 1)(2m - 3)\dots 3 \cdot 1}{2m(2m - 2)\dots 2} \cdot \frac{\pi}{2}, \tag{2}$$

$$I_{2m+1} = \int_0^{\pi/2} \sin^{2m+1}x\,dx = \frac{2m(2m - 2)\dots 4 \cdot 2}{(2m + 1)(2m - 1)\dots 5 \cdot 3}. \tag{3}$$

Với $0 < x < \dfrac{\pi}{2}$ có $\sin^{2n+1}x < \sin^{2n}x < \sin^{2n-1}x$, suy ra

$$\int_0^{\pi/2} \sin^{2n+1}x\,dx < \int_0^{\pi/2} \sin^{2n}x\,dx < \int_0^{\pi/2} \sin^{2n-1}x\,dx.$$

Áp dụng $(2)$ và $(3)$ có:

$$\frac{(2n)!!}{(2n + 1)!!} < \frac{(2n - 1)!!}{(2n)!!} \cdot \frac{\pi}{2} < \frac{(2n - 2)!!}{(2n - 1)!!}$$

$$\Rightarrow \left[\frac{(2n)!!}{(2n - 1)!!}\right]^2 \cdot \frac{1}{2n + 1} < \frac{\pi}{2} < \left[\frac{(2n)!!}{(2n - 1)!!}\right]^2 \cdot \frac{1}{2n}. \tag{4}$$

Ta có đpcm.

Từ $(4)$ ta còn có:

$$\frac{\pi}{2} = \lim_{n \to +\infty} \frac{2 \cdot 2 \cdot 4 \cdot 4 \dots 2n \cdot 2n}{1 \cdot 3 \cdot 3 \cdot 5 \cdot 5 \dots (2n - 1)(2n - 1)(2n + 1)}$$

là công thức Wallis, do nhà toán học John Wallis (người Anh) tìm ra. Và công thức này thường được sử dụng để tính gần đúng $\pi$.

### Thí dụ 3
Chứng minh rằng

$$\int_{100\pi}^{200\pi} \frac{\cos x}{x}\,dx \le \frac{1}{200\pi}.$$

**Chứng minh:**

$$\begin{aligned}
I = \int_{100\pi}^{200\pi} \frac{\cos x}{x}\,dx &= \int_{100\pi}^{200\pi} \frac{d(\sin x)}{x} = \left.\frac{\sin x}{x}\right|_{100\pi}^{200\pi} + \int_{100\pi}^{200\pi} \frac{\sin x}{x^2}\,dx \\
&\le \int_{100\pi}^{200\pi} \frac{dx}{x^2} = \left.-\frac{1}{x}\right|_{100\pi}^{200\pi} = \frac{1}{100\pi} - \frac{1}{200\pi} = \frac{1}{200\pi}.
\end{aligned}$$

## Tính chất 2

Nếu $f(x) \equiv g(x)$ với $\forall x \in [a, b]$ thì

$$\int_a^b f(x)\,dx = \int_a^b g(x)\,dx.$$

### Thí dụ 4
Chứng minh rằng

$$\sum_{i=0}^n \frac{1}{i + 1} C_n^i = \frac{2^{n+1} - 1}{n + 1}.$$

**Chứng minh:**

$$(1 + x)^n = C_n^0 + C_n^1 x + C_n^2 x^2 + \dots + C_n^n x^n$$

$$\Rightarrow \int_0^1 (1 + x)^n\,dx = \int_0^1 \left(C_n^0 + C_n^1 x + C_n^2 x^2 + \dots + C_n^n x^n\right)dx$$

$$\Rightarrow \left.\frac{(1 + x)^{n+1}}{n + 1}\right|_0^1 = \left.\left(C_n^0 x + \frac{1}{2} C_n^1 x^2 + \dots + \frac{1}{n + 1} C_n^n x^{n+1}\right)\right|_0^1$$

hay $\displaystyle \sum_{i=0}^n \frac{1}{i + 1} C_n^i = \frac{2^{n+1} - 1}{n + 1}$.

### Thí dụ 5
Chứng minh rằng

$$C_{2n}^0 - \frac{1}{2} C_{2n}^1 + \frac{1}{3} C_{2n}^2 - \frac{1}{4} C_{2n}^3 + \dots - \frac{1}{2n} C_{2n}^{2n-1} + \frac{1}{2n + 1} C_{2n}^{2n} = \frac{1}{2n + 1}.$$

**Chứng minh:**

$$(1 - x)^{2n} = C_{2n}^0 - C_{2n}^1 x + C_{2n}^2 x^2 - C_{2n}^3 x^3 + \dots - C_{2n}^{2n-1} x^{2n-1} + C_{2n}^{2n} x^{2n}$$

$$\Rightarrow \int_0^1 (1 - x)^{2n}\,dx = \int_0^1 \left(C_{2n}^0 - C_{2n}^1 x + C_{2n}^2 x^2 - C_{2n}^3 x^3 + \dots - C_{2n}^{2n-1} x^{2n-1} + C_{2n}^{2n} x^{2n}\right)dx.$$

Ta có:

$$\left.-\frac{(1 - x)^{2n+1}}{2n + 1}\right|_0^1 = \left.\left(C_{2n}^0 x - \frac{1}{2} C_{2n}^1 x^2 + \frac{1}{3} C_{2n}^2 x^3 - \dots - \frac{1}{2n} C_{2n}^{2n-1} x^{2n} + \frac{1}{2n + 1} C_{2n}^{2n} x^{2n+1}\right)\right|_0^1$$

$$\Rightarrow \frac{1}{2n + 1} = C_{2n}^0 - \frac{1}{2} C_{2n}^1 + \frac{1}{3} C_{2n}^2 - \frac{1}{4} C_{2n}^3 + \dots - \frac{1}{2n} C_{2n}^{2n-1} + \frac{1}{2n + 1} C_{2n}^{2n}.$$

*(Chú thích: trong bản in gốc thiếu dấu trừ khi lấy nguyên hàm của $(1-x)^{2n}$, dẫn đến vế phải in là $-\dfrac{1}{2n+1}$; giá trị đúng bằng $+\dfrac{1}{2n+1}$.)*

## Tính chất 3

$$\int_a^b f(x) g^{(n+1)}(x)\,dx = \left.\left[f g^{(n)} - f' g^{(n-1)} + f'' g^{(n-2)} - f^{(3)} g^{(n-3)} + \dots + (-1)^n f^{(n)} g\right]\right|_a^b + (-1)^{n+1} \int_a^b f^{(n+1)} g\,dx,$$

ở đó $f(x), g(x)$ và tất cả các đạo hàm của chúng là liên tục trên $[a, b]$.

Vận dụng tính chất này, ta đưa ra công thức khai triển Taylor của một hàm số!

Trong tính chất 3, khi ta lấy $g(x) = (b - x)^n$ thì $g' = -n(b - x)^{n-1}$, $g'' = n(n - 1)(b - x)^{n-2}$, ..., $g^{(n)} = (-1)^n n!$, $g^{(n+1)} = 0$. Khi $f(x)$ có $f'(x), f''(x), \dots, f^{(n+1)}(x)$ liên tục trên $[a, b]$:

$$\begin{aligned}
0 &= \left.\left[f(x)(-1)^n n! - f'(x)(-1)^{n-1} n!(b - x) + f''(x)(-1)^{n-2}\frac{n!}{2!}(b - x)^2 + \dots + (-1)^n f^{(n)}(x)\frac{n!}{n!}(b - x)^n\right]\right|_a^b \\
&\quad + (-1)^{n+1}\int_a^b f^{(n+1)}(x)(b - x)^n\,dx \\
&= (-1)^n \left[n!f(b) - n!f(a) - n!f'(a)(b - a) - \frac{n!}{2!}f''(a)(b - a)^2 - \dots - f^{(n)}(a)(b - a)^n\right] \\
&\quad + (-1)^{n+1}\int_a^b f^{(n+1)}(x)(b - x)^n\,dx
\end{aligned}$$

$$\Rightarrow f(b) = f(a) + \frac{f'(a)}{1!}(b - a) + \frac{f''(a)}{2!}(b - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(b - a)^n + \frac{1}{n!}\int_a^b f^{(n+1)}(x)(b - x)^n\,dx.$$

Thay $b$ bởi $x$, $x$ bởi $t$, ta có:

$$f(x) = f(a) + \frac{f'(a)}{1!}(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x - a)^n + \frac{1}{n!}\int_a^x f^{(n+1)}(t)(x - t)^n\,dt.$$

Khi $x > a$: Kí hiệu $m = \min_{a \le t \le x}\{f^{(n+1)}(t)\}$, $M = \max_{a \le t \le x}\{f^{(n+1)}(t)\}$.

Từ $m(x - t)^n \le f^{(n+1)}(t)(x - t)^n \le M(x - t)^n$ ($a \le t \le x$), suy ra

$$m\int_a^x (x - t)^n\,dt \le \int_a^x f^{(n+1)}(t)(x - t)^n\,dt \le M\int_a^x (x - t)^n\,dt$$

$$\Rightarrow m \le \frac{\displaystyle\int_a^x f^{(n+1)}(t)(x - t)^n\,dt}{\dfrac{1}{n + 1}(x - a)^{n+1}} \le M.$$

Vậy có $c \in (a, x)$ để

$$f^{(n+1)}(c) = \frac{\displaystyle\int_a^x f^{(n+1)}(t)(x - t)^n\,dt}{\dfrac{1}{n + 1}(x - a)^{n+1}}.$$

Từ đó có công thức khai triển Taylor của $y = f(x)$ quanh $x = a$:

$$f(x) = f(a) + \frac{f'(a)}{1!}(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x - a)^n + \frac{f^{(n+1)}(c)}{(n + 1)!}(x - a)^{n+1}$$

cho mọi $x > a$ với $f(x)$ có nghĩa và $a < c < x$. Tương tự cho $x < a$. Đặc biệt, khi $a = 0$ và ta cho $n$ chạy ra vô tận, ta có:

$$f(x) = f(0) + \frac{f'(0)}{1!}x + \frac{f''(0)}{2!}x^2 + \dots + \frac{f^{(n)}(0)}{n!}x^n + \dots$$

### Thí dụ 6
Cho $p(1) = 1$, $p(n) = p(1)p(n - 1) + p(2)p(n - 2) + \dots + p(n - 1)p(1)$, $\forall n \ge 2$. Tính $p(n)$ theo $n$ và chỉ ra:

$$\frac{p(1)}{4} + \frac{p(2)}{4^2} + \dots + \frac{p(n)}{4^n} < \frac{1}{2}, \quad \forall n \ge 1.$$

**Bài giải:** Xét $f(x) = p(1)x + p(2)x^2 + \dots + p(n)x^n + \dots$. Khi đó

$$f^2(x) = [p(1)p(1)]x^2 + [p(1)p(2) + p(2)p(1)]x^3 + \dots = f(x) - x$$

$$\Rightarrow f^2(x) - f(x) + x = 0 \Rightarrow f(x) = \frac{1 \pm \sqrt{1 - 4x}}{2}.$$

Vì $f(0) = 0$, nên $f(x) = \dfrac{1 - \sqrt{1 - 4x}}{2}$ với $x \le \dfrac{1}{4}$.

Từ $f(x) = \dfrac{1}{2} - \dfrac{1}{2}(1 - 4x)^{1/2}$ suy ra:

$$f'(x) = (1 - 4x)^{-1/2}, \qquad f''(x) = (-4)\cdot\left(-\frac{1}{2}\right)(1 - 4x)^{-3/2}, \dots$$

$$\Rightarrow f(0) = 0, \quad f'(0) = 1, \quad f''(0) = 2, \dots, \quad f^{(n)}(0) = 1 \cdot 3 \cdot 5 \dots (2n - 3)\cdot 2^{n-1}, \dots$$

Vậy ta có:

$$p(1)x + p(2)x^2 + p(3)x^3 + \dots + p(n)x^n + \dots = f(x) = 1\cdot x + \frac{2}{2!}x^2 + \frac{1\cdot 3}{3!}2^2 x^3 + \dots + \frac{1\cdot 3\cdot 5\dots (2n - 3)}{n!}2^{n-1} x^n + \dots$$

$$\Rightarrow p(n) = \frac{1\cdot 3\cdot 5\dots (2n - 3)}{n!}\cdot 2^{n-1} = \frac{1}{n - 1} C_{2n-2}^{n-2} \quad (n \ge 2).$$

Từ $\dfrac{1}{2} = f\!\left(\dfrac{1}{4}\right) = \dfrac{p(1)}{4} + \dfrac{p(2)}{4^2} + \dots + \dfrac{p(n)}{4^n} + \dots > \dfrac{p(1)}{4} + \dfrac{p(2)}{4^2} + \dots + \dfrac{p(n)}{4^n}$.

## Bài tập tự luyện

Sau đây là một số bài tập để các bạn tự luyện:

1. Chứng minh rằng, nếu $0 < x \le \dfrac{\pi}{2}$ thì $\cos x < 1 - \dfrac{x^2}{\pi}$.
2. Chứng minh rằng:

$$e^x = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!} + \dots$$

3. Chứng minh rằng:

$$\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} < \ln n < 1 + \frac{1}{2} + \dots + \frac{1}{n - 1}, \quad \forall n \ge 2.$$
