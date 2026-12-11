---
layout: thtt_article
title: "Mở rộng khái niệm đạo hàm"
slug: "05-mo-rong-khai-niem-dao-ham"
section: "Giới thiệu về Toán học cao cấp"
author: "Phan Đức Thành (Đại học Vinh)"
issue: 313
month: "07"
year: 2003
magazine_pages: "7, tiếp tr. 2"
pages: "7, tiếp tr. 2"
lang: vi
permalink: /thtt/313/05-mo-rong-khai-niem-dao-ham/
---

Vấn đề mở rộng khái niệm đạo hàm bậc $s$ nguyên dương cho giá trị $s$ bất kì từ lâu đã được nhiều nhà toán học xuất sắc quan tâm nghiên cứu, trong đó có Leibniz, J. Bernoulli, Euler, Fourier, Liouville và Riemann.

Xin giới thiệu một cách tiếp cận sơ cấp khái niệm đạo hàm bậc $s$ không nguyên dương sau đây, từ đó cho ta một cách nhìn thống nhất 2 khái niệm đạo hàm và tích phân xác định.

### 1. Từ xuất phát điểm đơn giản

Ta đã biết:
$$f'(x) = \lim_{h \to 0} \frac{f(x) - f(x - h)}{h}$$
$$f^{(2)}(x) = f''(x) = \lim_{h \to 0} \frac{f'(x) - f'(x - h)}{h} = \lim_{h \to 0} \frac{f(x) - 2f(x - h) + f(x - 2h)}{h^2}.$$
Bằng quy nạp dễ dàng nhận thấy:
$$f^{(n)}(x) = \lim_{h \to 0} \frac{1}{h^n} \sum_{k=0}^{n} (-1)^k C_n^k f(x - kh) \qquad (1)$$
ở đây $C_n^k = \dfrac{n(n-1)\cdots(n-k+1)}{k!}$.

### 2. Tổ hợp suy rộng

Khái niệm tổ hợp $C_n^k$ có thể định nghĩa đối với mọi $s$ nguyên tùy ý nhờ các tổ hợp suy rộng:
$$C_s^k = \frac{s(s-1)\cdots(s-k+1)}{k!}$$
chẳng hạn:
$$C_{-1}^k = \frac{(-1)(-2)\cdots(-k)}{k!} = (-1)^k.$$
Các tổ hợp suy rộng $C_s^k$ có một số tính chất tương tự như tổ hợp thông thường. Chẳng hạn:
$$C_s^k + C_s^{k+1} = C_{s+1}^{k+1}; \qquad \sum_{k_1 + k_2 = m} C_s^{k_1} C_s^{k_2} = C_{2s}^m.$$

Nhờ các tổ hợp suy rộng ta định nghĩa đạo hàm bậc $s = -1$ tương tự công thức $(1)$ như sau:
$$f^{(-1)}(x) = \lim_{h \to 0} h \sum_{k=0}^{\infty} (-1)^k C_{-1}^k f(x - kh) = \lim_{h \to 0} h \sum_{k=0}^{\infty} f(x - kh)$$
(ở đây $C_n^k = 0$ với $k > n$).

Theo định nghĩa của tích phân xác định thì vế phải của công thức trên là:
$$f^{(-1)}(x) = \int_0^x f(t)\,dt \qquad (2)$$

### 3. Đạo hàm bậc nguyên

Với $s$ nguyên bất kì ta phân hoạch đoạn $[0, x]$ thành $m$ phần bằng nhau $\Delta x_m = \dfrac{x}{m}$ và ta định nghĩa đạo hàm bậc $s$ nguyên là:
$$f^{(s)}(x) = \lim_{m \to \infty} \left(\frac{x}{m}\right)^{-s} \sum_{k=0}^{m} (-1)^k C_s^k f\left(x - k\frac{x}{m}\right) \qquad (3)$$

Chú ý rằng khi $s = n$ nguyên dương thì $(3)$ trùng với $(1)$, khi $s = -1$ thì có $(2)$.

Từ định nghĩa $(3)$ ta suy ra được các tính chất sau của đạo hàm bậc $s$ nguyên:
1. Nếu $f(x) = 0$ với $x \le 0$ thì:
   $$\left(f^{(s_1)}\right)^{(s_2)}(x) = f^{(s_1 + s_2)}(x) \qquad (4)$$
2. $(\alpha f + \beta g)^{(s)}(x) = \alpha f^{(s)}(x) + \beta f^{(s)}(x)$ ($\alpha, \beta$ là hằng số). Từ $(2)$ và $(4)$ ta có:
   $$f^{(-2)}(x) = \int_0^x \left(\int_0^{x_1} f(t)\,dt\right) dx_1$$
   $$f^{(-3)}(x) = \int_0^x \left(\int_0^{x_2} \left(\int_0^{x_1} f(t)\,dt\right) dx_1\right) dx_2 \text{ v.v...}$$
3. Với số tự nhiên $n \ge 1$ ta có:
   $$f^{(-n)}(x) = \frac{1}{(n-1)!} \int_0^x (x - t)^{n-1} f(t)\,dt.$$
4. Người ta đã chứng minh được một số tính chất sau của đạo hàm bậc $s$ với $s \in \mathbb{R}$:

   Với $s > 1$ bất kì và $f(x) \equiv 1$ ta có $f^{(1-s)}(x) = \dfrac{x^{s-1}}{\Gamma(s)}$, trong đó $\Gamma(s)$ là hàm Gamma của Euler được xác định như sau:
   $$\Gamma(x) = \lim_{n \to \infty} \frac{n!\,n^{x-1}}{x(x+1)(x+2)\cdots(x+n-1)}, \quad x \in \mathbb{R}$$
   $$\Gamma(x) = \int_0^{\infty} e^{-t} t^{x-1}\,dt \quad \text{với } x \text{ là số thực dương.}$$
5. **Công thức Riemann – Liouville:** với $s > 0$ tùy ý ta có:
   $$f^{(-s)}(x) = \frac{1}{\Gamma(s)} \int_0^x (x - t)^{s-1} f(t)\,dt.$$
