---
layout: thtt_article
title: "Một số phương pháp tìm hàm liên tục trong phương trình hàm"
slug: "12-mot-so-phuong-phap-tim-ham-lien-tuc-trong-phuong-trinh-ham"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 475
month: 1
year: 2017
magazine_pages: "32–37"
lang: vi
permalink: /thtt/475/12-mot-so-phuong-phap-tim-ham-lien-tuc-trong-phuong-trinh-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết trình bày bốn kỹ thuật thường dùng khi giải phương trình hàm có giả thiết hàm liên tục: xét dãy số hội tụ, dùng tính đơn điệu của hàm liên tục đơn ánh, đưa về phương trình hàm Cauchy cộng tính và áp dụng định lý giá trị trung gian.

## 1. Xét một dãy số hội tụ

### Bài toán 1 (TST Việt Nam 2007)
*Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho $f\left(x^2 + \dfrac{1}{3}x + \dfrac{1}{9}\right) = f(x)$, $\forall x \in \mathbb{R}$.*

**Lời giải.**
- Với $0 < x < \dfrac{1}{3}$, xét $u_1 = x$, $u_{n+1} = u_n^2 + \dfrac{1}{3}u_n + \dfrac{1}{9}$. Ta có $0 < u_n < \dfrac{1}{3}$ và $u_{n+1} - u_n = \left(u_n - \dfrac{1}{3}\right)^2 > 0$, nên $(u_n)$ tăng và hội tụ về $\dfrac{1}{3}$. Do $f(u_n) = f(x)$ và $f$ liên tục nên $f(x) = f\left(\dfrac{1}{3}\right)$.
- Với $x > \dfrac{1}{3}$, xét $v_1 = x$, $v_{n+1} = -\dfrac{1}{6} + \dfrac{1}{2}\sqrt{4v_n - \dfrac{1}{3}}$. Khi đó $(v_n)$ giảm về $\dfrac{1}{3}$ và $f(v_n) = f(x)$, suy ra $f(x) = f\left(\dfrac{1}{3}\right)$.
- Với mọi $x \in \mathbb{R}$, ta có $x^2 + \dfrac{1}{3}x + \dfrac{1}{9} > 0$, suy ra $f(x) = f\left(\dfrac{1}{3}\right) = k$ (hằng số). Thử lại thỏa mãn.

### Bài toán 2 (VMO 2001 – Bảng A)
*Cho $g(x) = \dfrac{2x}{1 + x^2}$. Tìm tất cả các hàm $f$ liên tục trên $(-1; 1)$ thỏa mãn $(1 - x^2)f(g(x)) = (1 + x^2)^2 f(x)$, $\forall x \in (-1; 1)$.*

**Lời giải.** Đặt $h(x) = (1 - x^2)f(x)$, ta có $h(g(x)) = h(x)$ trên $(-1; 1)$. Với $x \in (0; 1)$, xét dãy $u_1 = x$, $u_{n+1} = \dfrac{1 - \sqrt{1 - u_n^2}}{u_n}$; khi đó $0 < u_{n+1} < u_n < 1$, $\lim u_n = 0$ và $u_n = g(u_{n+1})$, suy ra $h(x) = h(0)$. Tương tự trên $(-1; 0)$, do đó $h(x) = c$, hay $f(x) = \dfrac{c}{1 - x^2}$ với $c$ là hằng số.

## 2. Hàm liên tục và đơn ánh

**Định lí 1.** Nếu $f: \mathbb{R} \to \mathbb{R}$ liên tục và đơn ánh trên $\mathbb{R}$ thì $f$ đồng biến hoặc nghịch biến trên $\mathbb{R}$.

### Bài toán 3
*Tìm tất cả các số thực $k$ để tồn tại hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = kx^{25}$, $\forall x \in \mathbb{R}$.*

**Lời giải.** Với $k = 0$, chọn $f(x) \equiv 0$. Với $k > 0$, chọn $f(x) = \sqrt[6]{k} x^5$. Với $k < 0$, $f$ đơn ánh nên đơn điệu trên $\mathbb{R}$, kéo theo $f(f(x))$ luôn đồng biến, mâu thuẫn với $kx^{25}$ nghịch biến. Vậy $k \ge 0$.

### Bài toán 4 (Kvant, 11/1986)
*Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = f(x) + x$, $\forall x \in \mathbb{R}$.*

**Lời giải.** Dễ thấy $f$ đơn ánh, $f(0) = 0$, nên $f$ đồng biến hoặc nghịch biến trên $\mathbb{R}$.
- **Trường hợp 1 ($f$ nghịch biến):** Đặt $u_0 = x$, $u_{n+1} = f(u_n)$, ta có $u_{n+2} = u_{n+1} + u_n$, suy ra $u_n = \dfrac{f(x) - \alpha_2 x}{\sqrt{5}}\alpha_1^n + \dfrac{\alpha_1 x - f(x)}{\sqrt{5}}\alpha_2^n$ với $\alpha_{1,2} = \dfrac{1 \pm \sqrt{5}}{2}$. Với $x > 0$, $u_{2k} > 0$ và $u_{2k+1} < 0$; chia cho $\alpha_1^n$ và cho $k \to +\infty$ được $f(x) = \alpha_2 x$. Tương tự cho $x < 0$, suy ra $f(x) = \dfrac{1 - \sqrt{5}}{2}x$.
- **Trường hợp 2 ($f$ đồng biến):** Suy ra $\operatorname{Im} f = \mathbb{R}$ nên tồn tại hàm ngược $g$ đồng biến với $g(0) = 0$ và $g(g(x)) = x - g(x)$. Xét dãy $v_0 = x$, $v_{n+1} = g(v_n)$ với $v_{n+2} = v_n - v_{n+1}$ và nghiệm đặc trưng $\lambda_{1,2} = \dfrac{-1 \pm \sqrt{5}}{2}$; dùng dấu $v_n > 0$ ($x > 0$) suy ra $g(x) = \lambda_1 x \Rightarrow f(x) = \dfrac{1 + \sqrt{5}}{2}x$.

### Bài toán 5 (VMO 2012 – Bài 7)
*Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ toàn ánh, tăng trên $\mathbb{R}$ thỏa mãn $f(f(x)) = f(x) + 12x$, $\forall x \in \mathbb{R}$.*

**Lời giải.** Tồn tại hàm ngược $g$ tăng trên $\mathbb{R}$ với $g(0) = 0$ và $g(g(t)) = \dfrac{1}{12}t - \dfrac{1}{12}g(t)$. Xét dãy $u_0 = t$, $u_{n+1} = g(u_n)$ ta có công thức tổng quát:
$$u_n = \left(\frac{1}{4}\right)^n\left(\frac{4}{7}t + \frac{12}{7}g(t)\right) + \left(-\frac{1}{3}\right)^n\left(\frac{3}{7}t - \frac{12}{7}g(t)\right).$$
Với $t > 0$ có $u_{2k} > 0$ và $u_{2k+1} > 0$; nhân hai vế với $3^n$ rồi cho $k \to +\infty$ suy ra $g(t) = \dfrac{1}{4}t$. Tương tự cho $t < 0$, dẫn đến $f(x) = 4x$, $\forall x \in \mathbb{R}$.

## 3. Hàm số liên tục và cộng tính

**Định lí 2 (Cauchy).** Nếu $f: \mathbb{R} \to \mathbb{R}$ liên tục và cộng tính ($f(x + y) = f(x) + f(y)$) thì $f(x) = ax$ với hằng số $a$.

### Bài toán 6 (Phương trình hàm Jensen)
*Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\left(\dfrac{x + y}{2}\right) = \dfrac{f(x) + f(y)}{2}$, $\forall x, y \in \mathbb{R}$.*

**Lời giải.** Đặt $g(x) = f(x) - f(0)$, ta có $g(0) = 0$, $g$ liên tục và $g(x) = 2g\left(\dfrac{x}{2}\right)$, suy ra $g(x + y) = g(x) + g(y)$. Theo Định lí 2, $g(x) = ax$, do đó $f(x) = ax + b$ ($a, b$ là hằng số).

## 4. Định lý giá trị trung gian của hàm liên tục

### Bài toán 7
*Tìm tất cả các cặp số thực không âm $(a, b)$ sao cho tồn tại duy nhất hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) + f(x) = ax + b$, $\forall x \in \mathbb{R}$.*

**Lời giải.** Thử hàm bậc nhất $f(x) = mx + p$ dẫn tới $m^2 + m - a = 0$ và $(m + 2)p = b$. Nếu $a \ne 2$ phương trình bậc hai có hai nghiệm phân biệt khác $-2$, cho ít nhất hai nghiệm hàm (loại). Vậy $a = 2$; khi đó nếu $b = 0$ thì mọi $f(x) = -2x + p$ đều thỏa mãn (loại), suy ra $b > 0$.

Ngược lại, với $a = 2, b > 0$, phương trình $f(x) = x$ vô nghiệm nên $f(x) > x$ ($\forall x$) hoặc $f(x) < x$ ($\forall x$). Đặt $g(x) = f(x) - x - \dfrac{b}{3}$, ta có $g(f(x)) = -2g(x)$ và $g$ bị chặn một phía; xét dãy $u_0 = x, u_{n+1} = f(u_n)$ có $g(u_n) = (-2)^n g(x)$, suy ra $g(x) \equiv 0$, tức là duy nhất hàm $f(x) = x + \dfrac{b}{3}$. Kết luận: $a = 2, b > 0$.

## Bài tập tự luyện

1. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\left(x^2 + \dfrac{1}{4}\right) = f(x)$, $\forall x \in \mathbb{R}$.
2. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\left(x^2 + \dfrac{5}{36}\right) = f(x)$, $\forall x \in \mathbb{R}$.
3. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x^2 - 6) = f(x)$, $\forall x \in \mathbb{R}$.
4. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(f(x))) + f(x) = 2x$, $\forall x \in \mathbb{R}$.
5. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(f(x + y + xy))) = f(x) + f(y) + f(xy)$, $\forall x, y \in \mathbb{R}$.
6. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = 2y + f(x)$, $\forall x, y \in \mathbb{R}$.
7. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y)f(x - y) = (f(x)f(y))^2$, $\forall x, y \in \mathbb{R}$.
8. Tìm hàm liên tục $f: [-1; 1] \to \mathbb{R}$ thỏa mãn $f(2x^2 - 1) = 2xf(x)$, $\forall x \in [-1; 1]$.
9. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = y + f(x + 1)$, $\forall x, y \in \mathbb{R}$.
10. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x - y)f(y - z)f(z - x) + 8 = 0$, $\forall x, y, z \in \mathbb{R}$ (VMO 2006).
11. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $xf(y) + f(x) - xy - 1 = f(xy - f(x) - yf(x) + 1)$, $\forall x, y \in \mathbb{R}$.
12. Tìm hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = f(x) + 6x$, $\forall x \in \mathbb{R}$.
