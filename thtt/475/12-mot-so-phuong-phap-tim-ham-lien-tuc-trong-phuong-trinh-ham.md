---
layout: thtt_article
title: "Một số phương pháp tìm hàm liên tục trong phương trình hàm"
slug: 12-mot-so-phuong-phap-tim-ham-lien-tuc-trong-phuong-trinh-ham
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 475
month: "01"
year: 2017
magazine_pages: "32–37"
pages: [34, 35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/475/12-mot-so-phuong-phap-tim-ham-lien-tuc-trong-phuong-trinh-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết giới thiệu bốn kỹ thuật trọng tâm để tìm hàm liên tục thỏa mãn phương trình hàm: xây dựng dãy số hội tụ, dùng tính đơn điệu của hàm liên tục đơn ánh, tính cộng tính (phương trình Cauchy) và định lí giá trị trung gian.

## 1. Xét một dãy số hội tụ

### Bài toán 1 *(TST Việt Nam 2007)*
Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho $f\!\left(x^2 + \dfrac{1}{3}x + \dfrac{1}{9}\right) = f(x),\; \forall x \in \mathbb{R}$.

**Lời giải.**
- Với $0 < x < \dfrac{1}{3}$: xét dãy $(u_n)$ với $u_1 = x$, $u_{n+1} = u_n^2 + \dfrac{1}{3}u_n + \dfrac{1}{9}$. Bằng quy nạp chứng minh $0 < u_n < \dfrac{1}{3}$ và $u_{n+1} - u_n = \left(u_n - \dfrac{1}{3}\right)^2 > 0$, nên $(u_n)$ tăng bị chặn trên, hội tụ về $a = \dfrac{1}{3}$. Do $f(u_{n+1}) = f(u_n) = f(x)$ và $f$ liên tục nên $f(x) = \lim f(u_n) = f\!\left(\dfrac{1}{3}\right)$.
- Với $x > \dfrac{1}{3}$: xét dãy $(v_n)$ với $v_1 = x$, $v_{n+1} = -\dfrac{1}{6} + \dfrac{1}{2}\sqrt{4v_n - \dfrac{1}{3}}$. Quy nạp được $v_n > \dfrac{1}{3}$ và $v_n = v_{n+1}^2 + \dfrac{1}{3}v_{n+1} + \dfrac{1}{9} \Rightarrow v_n - v_{n+1} = \left(v_{n+1} - \dfrac{1}{3}\right)^2 > 0$, nên $(v_n)$ giảm về $\dfrac{1}{3}$. Suy ra $f(x) = \lim f(v_n) = f\!\left(\dfrac{1}{3}\right)$.
- Do đó $f(x) = f\!\left(\dfrac{1}{3}\right),\; \forall x > 0$. Với mọi $x \in \mathbb{R}$, vì $x^2 + \dfrac{1}{3}x + \dfrac{1}{9} = \left(x + \dfrac{1}{6}\right)^2 + \dfrac{1}{12} > 0$ nên $f(x) = f\!\left(\dfrac{1}{3}\right) = k$ (hằng số). Thử lại thỏa mãn.

### Bài toán 2 *(VMO 2001 – Bảng A)*
Cho $g(x) = \dfrac{2x}{1 + x^2}$. Tìm mọi hàm $f$ liên tục trên $(-1; 1)$ thỏa mãn $(1 - x^2)f(g(x)) = (1 + x^2)^2 f(x),\; \forall x \in (-1; 1)$.

**Lời giải.** Đặt $h(x) = (1 - x^2)f(x)$ trên $(-1; 1)$, ta có $h(g(x)) = h(x),\; \forall x \in (-1; 1)$.
Với $x \in (0; 1)$, xét dãy $(u_n)$ với $u_1 = x$, $u_{n+1} = \dfrac{1 - \sqrt{1 - u_n^2}}{u_n}$. Quy nạp được $0 < u_{n+1} < u_n < 1$ và $\lim u_n = 0$. Do $u_n = g(u_{n+1})$ nên $h(u_{n+1}) = h(u_n) = h(x)$; cho $n \to +\infty$ và dùng tính liên tục được $h(x) = h(0)$. Tương tự trên $(-1; 0)$. Vậy $h(x) = c$, suy ra $f(x) = \dfrac{c}{1 - x^2},\; \forall x \in (-1; 1)$ ($c$ là hằng số). Thử lại thỏa mãn.

## 2. Hàm liên tục và đơn ánh

**Định lí 1.** Nếu $f: \mathbb{R} \to \mathbb{R}$ liên tục và đơn ánh thì $f$ đồng biến trên $\mathbb{R}$ hoặc nghịch biến trên $\mathbb{R}$.

### Bài toán 3
Tìm tất cả số thực $k$ sao cho tồn tại hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = kx^{25},\; \forall x \in \mathbb{R}$.

**Lời giải.**
- Với $k = 0$: chọn $f(x) = 0,\; \forall x \in \mathbb{R}$ thỏa mãn.
- Với $k \neq 0$: $f$ đơn ánh nên $f$ đồng biến hoặc nghịch biến trên $\mathbb{R}$. Nếu $k < 0$, dù $f$ đồng biến hay nghịch biến, từ $-1 < 0$ ta đều suy ra $f(f(-1)) < f(f(0)) \Rightarrow -k < 0 \Rightarrow k > 0$ (vô lí).
- Với $k > 0$: chọn $f(x) = \sqrt[6]{k}\,x^5$ thỏa mãn $f(f(x)) = kx^{25}$.

Vậy $k \ge 0$.

### Bài toán 4 *(Tạp chí Kvant, 11/1986)*
Tìm mọi hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = f(x) + x,\; \forall x \in \mathbb{R}$.

**Lời giải.** Dễ thấy $f$ đơn ánh và $f(0) = 0$, nên $f$ đồng biến hoặc nghịch biến trên $\mathbb{R}$.
- **Trường hợp 1 ($f$ nghịch biến):** Với $x \in \mathbb{R}$, đặt $u_0 = x,\; u_1 = f(x),\; u_{n+1} = f(u_n)$ thì $u_{n+2} = u_{n+1} + u_n$, suy ra:
  $$u_n = \frac{f(x) - \alpha_2 x}{\sqrt{5}}\alpha_1^n + \frac{\alpha_1 x - f(x)}{\sqrt{5}}\alpha_2^n, \quad \alpha_1 = \frac{1 + \sqrt{5}}{2},\; \alpha_2 = \frac{1 - \sqrt{5}}{2}.$$
  Với $x > 0$, quy nạp có $u_{2k} > 0$ và $u_{2k+1} < 0$. Chia cho $\alpha_1^{2k}$ và $\alpha_1^{2k+1}$ rồi cho $k \to +\infty$ (vì $|\alpha_2/\alpha_1| < 1$) thu được $f(x) - \alpha_2 x \ge 0$ và $f(x) - \alpha_2 x \le 0$, nên $f(x) = \alpha_2 x$. Tương tự cho $x < 0$. Vậy $f(x) = \dfrac{1 - \sqrt{5}}{2}x$.
- **Trường hợp 2 ($f$ đồng biến):** Với $x > 0$ có $f(f(x)) > x$, với $x < 0$ có $f(f(x)) < x$, kết hợp liên tục suy ra $\operatorname{Im} f = \mathbb{R}$. Do đó tồn tại hàm ngược $g: \mathbb{R} \to \mathbb{R}$ đồng biến với $g(0) = 0$ và $g(g(x)) = x - g(x)$.
  Đặt $v_0 = x,\; v_1 = g(x),\; v_{n+1} = g(v_n)$ thì $v_{n+2} = v_n - v_{n+1}$, suy ra:
  $$v_n = \frac{g(x) - \lambda_2 x}{\sqrt{5}}\lambda_1^n + \frac{\lambda_1 x - g(x)}{\sqrt{5}}\lambda_2^n, \quad \lambda_1 = \frac{-1 + \sqrt{5}}{2},\; \lambda_2 = \frac{-1 - \sqrt{5}}{2}.$$
  Với $x > 0$ thì $v_n > 0,\; \forall n$. Chia $v_{2k} > 0$ và $v_{2k+1} > 0$ cho $\lambda_2^{2k} > 0$ và $\lambda_2^{2k+1} < 0$ rồi cho $k \to +\infty$ (vì $|\lambda_1/\lambda_2| = \dfrac{\sqrt{5}-1}{\sqrt{5}+1} < 1$) suy ra $\lambda_1 x - g(x) = 0 \Rightarrow g(x) = \dfrac{\sqrt{5} - 1}{2}x$. Tương tự cho $x < 0$. Vậy $f(x) = \dfrac{\sqrt{5} + 1}{2}x$.

### Bài toán 5 *(VMO 2012 – Bài 7)*
Tìm mọi hàm $f: \mathbb{R} \to \mathbb{R}$ toàn ánh, tăng trên $\mathbb{R}$ và thỏa mãn $f(f(x)) = f(x) + 12x,\; \forall x \in \mathbb{R}$.

**Lời giải.** Hàm ngược $g$ tăng trên $\mathbb{R}$, $g(0) = 0$, và thỏa mãn $g(g(t)) = \dfrac{1}{12}t - \dfrac{1}{12}g(t)$. Với dãy $u_0 = t,\; u_{n+1} = g(u_n)$ có $u_{n+2} = \dfrac{1}{12}u_n - \dfrac{1}{12}u_{n+1}$, suy ra:
$$u_n = \left(\frac{1}{4}\right)^n\left(\frac{4}{7}t + \frac{12}{7}g(t)\right) + \left(-\frac{1}{3}\right)^n\left(\frac{3}{7}t - \frac{12}{7}g(t)\right).$$
Với $t > 0$ thì $u_n > 0,\; \forall n$. Chia $u_{2k} > 0$ và $u_{2k+1} > 0$ cho $(1/3)^{2k}$ và $(1/3)^{2k+1}$ rồi cho $k \to +\infty$ suy ra $\dfrac{3}{7}t - \dfrac{12}{7}g(t) = 0 \Rightarrow g(t) = \dfrac{1}{4}t$. Tương tự cho $t < 0$. Vậy $f(x) = 4x,\; \forall x \in \mathbb{R}$.

## 3. Hàm số liên tục và cộng tính

**Định lí 2 (Cauchy).** Nếu $f: \mathbb{R} \to \mathbb{R}$ liên tục và cộng tính ($f(x + y) = f(x) + f(y)$) thì $f(x) = ax,\; \forall x \in \mathbb{R}$ ($a$ hằng số).

### Bài toán 6
Tìm mọi hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\!\left(\dfrac{x + y}{2}\right) = \dfrac{f(x) + f(y)}{2},\; \forall x, y \in \mathbb{R}$.

**Lời giải.** Đặt $g(x) = f(x) - f(0)$ thì $g$ liên tục, $g(0) = 0$ và $g\!\left(\dfrac{x + y}{2}\right) = \dfrac{g(x) + g(y)}{2}$. Thay $y = 0$ được $g(x) = 2g\!\left(\dfrac{x}{2}\right)$, suy ra $g(x + y) = 2g\!\left(\dfrac{x + y}{2}\right) = g(x) + g(y)$. Theo Định lí 2, $g(x) = ax \Rightarrow f(x) = ax + b$ ($a, b$ là hằng số).

## 4. Sử dụng định lí về giá trị trung gian

**Định lí 3.** Nếu $f$ liên tục trên $[a; b]$ và $f(a)f(b) < 0$ thì tồn tại $c \in (a; b)$ sao cho $f(c) = 0$.

### Bài toán 7
Tìm tất cả cặp số thực không âm $(a, b)$ sao cho tồn tại duy nhất một hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) + f(x) = ax + b,\; \forall x \in \mathbb{R}$.

**Lời giải.** Thử hàm bậc nhất $f(x) = mx + p$: thỏa mãn $\iff m^2 + m - a = 0$ (1) và $(m + 2)p = b$.
- Nếu $a \neq 2$ thì (1) có hai nghiệm phân biệt khác $-2$, sinh ra ít nhất hai hàm bậc nhất thỏa mãn (loại). Vậy $a = 2$.
- Nếu $b = 0$ thì mọi hàm $f(x) = -2x + p$ đều thỏa mãn (loại). Vậy $b > 0$.
- Ngược lại, với $a = 2,\; b > 0$: nếu có $x_0$ sao cho $f(x_0) = x_0$ thì $2x_0 + b = 2x_0$ (vô lí). Do $f$ liên tục nên $f(x) > x,\; \forall x$ hoặc $f(x) < x,\; \forall x$. Đặt $g(x) = f(x) - x - \dfrac{b}{3}$ thì $g(f(x)) = -2g(x)$. Xét $u_0 = x,\; u_{n+1} = f(u_n)$ có $g(u_n) = (-2)^n g(x)$. Nếu $f(x) > x$ thì $g(x) > -\dfrac{b}{3}$ bị chặn dưới, nhưng nếu $g(x) \neq 0$ thì dãy $(-2)^n g(x)$ có dãy con tiến ra $-\infty$ (vô lí). Suy ra $g(x) = 0,\; \forall x$. Tương tự khi $f(x) < x$.

Vậy $f(x) = x + \dfrac{b}{3}$ là nghiệm duy nhất khi và chỉ khi $a = 2,\; b > 0$.

## Bài tập

Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ (riêng bài 8 trên $[-1; 1]$) thỏa mãn:
1. $f\!\left(x^2 + \dfrac{1}{4}\right) = f(x),\; \forall x \in \mathbb{R}$.
2. $f\!\left(x^2 + \dfrac{5}{36}\right) = f(x),\; \forall x \in \mathbb{R}$.
3. $f(x^2 - 6) = f(x),\; \forall x \in \mathbb{R}$.
4. $f(f(f(x))) + f(x) = 2x,\; \forall x \in \mathbb{R}$.
5. $f(f(f(x + y + xy))) = f(x) + f(y) + f(xy),\; \forall x, y \in \mathbb{R}$.
6. $f(x + f(y)) = 2y + f(x),\; \forall x, y \in \mathbb{R}$.
7. $f(x + y)f(x - y) = \big(f(x)f(y)\big)^2,\; \forall x, y \in \mathbb{R}$.
8. $f(2x^2 - 1) = 2xf(x),\; \forall x \in [-1; 1]$.
9. $f(x + f(y)) = y + f(x + 1),\; \forall x, y \in \mathbb{R}$.
10. $f(x - y)f(y - z)f(z - x) + 8 = 0,\; \forall x, y, z \in \mathbb{R}$ *(VMO 2006)*.
11. $xf(y) + f(x) - xy - 1 = f\big(xy - f(x) - yf(x) + 1\big),\; \forall x, y \in \mathbb{R}$.
12. $f(f(x)) = f(x) + 6x,\; \forall x \in \mathbb{R}$.
