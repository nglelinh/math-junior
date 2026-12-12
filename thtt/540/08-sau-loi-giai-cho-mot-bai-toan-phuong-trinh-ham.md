---
layout: thtt_article
title: "Sáu lời giải cho một bài toán phương trình hàm"
slug: "08-sau-loi-giai-cho-mot-bai-toan-phuong-trinh-ham"
section: "Phương pháp giải toán"
author: "Nguyễn Tài Chung"
issue: 540
month: 6
year: 2022
magazine_pages: "34–40"
pages: "34–40"
lang: vi
permalink: /thtt/540/08-sau-loi-giai-cho-mot-bai-toan-phuong-trinh-ham/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

*NGUYỄN TÀI CHUNG (GV THPT chuyên Trần Phú, Hải Phòng)*

Trong đề thi *Spain Mathematical Olympiad 2018* có bài toán phương trình hàm sau đây:

**Bài toán.** Tìm tất cả các hàm số $f : (0; +\infty) \to (0; +\infty)$ thỏa mãn:

$$f\bigl(f(x) + y\bigr) = xf(1 + xy), \qquad \forall x, y \in (0; +\infty). \quad (1)$$

Bài viết trình bày sáu lời giải khác nhau cho bài toán trên nhằm minh họa các kỹ năng cốt lõi khi giải phương trình hàm: phép thế tinh tế, chứng minh hàm tuần hoàn, đơn điệu, đơn ánh, toàn ánh, tạo dãy số dùng giới hạn và mối liên hệ giữa tính đơn điệu với tính liên tục.

## Lời giải 1 (Chứng minh hàm không tăng và xét tính tuần hoàn)

Ta chứng minh $f$ là hàm không tăng. Giả sử tồn tại $0 < u < v$ sao cho $f(u) < f(v)$. Đặt $d = \frac{vf(v) - uf(u)}{v - u}$. Khi đó:

$$d - f(v) = \frac{u[f(v) - f(u)]}{v - u} > 0 \Rightarrow d > f(v) > f(u).$$

Ta có:

$$f(d) = f\bigl(f(u) + [d - f(u)]\bigr) = uf\bigl(1 + u[d - f(u)]\bigr) = uf\left(1 + \frac{uv[f(v) - f(u)]}{v - u}\right).$$

Tương tự, $f(d) = vf\left(1 + \frac{uv[f(v) - f(u)]}{v - u}\right)$. Vì $f$ nhận giá trị dương nên suy ra $u = v$, mâu thuẫn. Vậy $f$ không tăng trên $(0; +\infty)$.

Tiếp theo ta tính $f(1)$. Giả sử $f(1) \ne 1$. Thay $x = 1$ vào $(1)$ được:

$$f\bigl(f(1) + y\bigr) = f(1 + y), \qquad \forall y > 0. \quad (2)$$

Từ $(2)$ suy ra $f(u + |f(1) - 1|) = f(u)$ với mọi $u > x_0 = \max\{1, f(1)\}$. Đặt $T = |f(1) - 1| > 0$, quy nạp cho ta $f(x) = f(x + nT)$ với mọi $x > x_0$, $n \in \mathbb{N}^*$.

Vì $f$ không tăng trên $(x_0; +\infty)$: với mọi $a > b > x_0$, chọn $n$ đủ lớn để $x_0 < b < a < b + nT$, ta có $f(b) \ge f(a) \ge f(b + nT) = f(b)$, nên $f$ là hàm hằng trên $(x_0; +\infty)$. Khi đó với $x, y > x_0$, vế trái của $(1)$ là hằng số còn vế phải $xf(1 + xy)$ không thể là hằng số, mâu thuẫn. Vậy $f(1) = 1$.

Với $x > 1$, thay $y = 1 - \frac{1}{x} > 0$ vào $(1)$ được:

$$f\left(f(x) + 1 - \frac{1}{x}\right) = xf(x), \qquad \forall x > 1. \quad (6)$$

Nếu $f(x) > \frac{1}{x}$ thì $f(x) + 1 - \frac{1}{x} > 1 \Rightarrow f\left(f(x) + 1 - \frac{1}{x}\right) \le f(1) = 1$, mâu thuẫn với vế phải $xf(x) > 1$. Tương tự, $f(x) < \frac{1}{x}$ cũng dẫn đến mâu thuẫn. Do đó $f(x) = \frac{1}{x}$ với mọi $x > 1$.

Cuối cùng, từ $(1)$ cho $y = 1$ ta được $f(f(x) + 1) = xf(1 + x)$ với mọi $x > 0$. Vì $f(x) + 1 > 1$ và $1 + x > 1$ nên:

$$\frac{1}{f(x) + 1} = \frac{x}{1 + x} \Rightarrow f(x) + 1 = 1 + \frac{1}{x} \Rightarrow f(x) = \frac{1}{x}, \qquad \forall x > 0.$$

Thử lại thấy $f(x) = \frac{1}{x}$ thỏa mãn $(1)$.

## Lời giải 2 (Chọn ẩn phụ cân bằng hai vế để chứng minh không tăng)

Với hai số $a > b > 0$, từ $(1)$ ta có $f(x + f(a)) = af(ax + 1)$ và $f(y + f(b)) = bf(by + 1)$. Giả sử $f(a) > f(b)$, ta chọn $x, y > 0$ thỏa mãn hệ:

$$\begin{cases} x + f(a) = y + f(b) \\ 1 + ax = 1 + by \end{cases} \iff \begin{cases} x = \dfrac{b(f(a) - f(b))}{a - b} > 0 \\ y = \dfrac{a(f(a) - f(b))}{a - b} > 0. \end{cases}$$

Khi đó $af(1 + ax) = f(x + f(a)) = f(y + f(b)) = bf(1 + by)$ và $f(1 + ax) = f(1 + by) > 0$, suy ra $a = b$, vô lý. Vậy $f$ là hàm không tăng, từ đó giải tiếp như Lời giải 1.

*(Chú ý: cũng có thể chứng minh $f$ không tăng bằng cách chọn $y = \frac{zx(f(x) - f(z))}{x - z} > 0$ khi $x > z > 0$ và $f(x) > f(z)$, đưa về $f\left(f(z) + \frac{y}{z}\right) = f\left(f(x) + \frac{y}{x}\right) \Rightarrow zf(1 + y) = xf(1 + y) \Rightarrow z = x$, mâu thuẫn.)*

## Lời giải 3 (Chứng minh đơn điệu giảm và đơn ánh nhờ dãy giới hạn)

Giả sử tồn tại $x > y > 0$ sao cho $f(x) > f(y)$. Đặt $z = \frac{f(x) - f(y)}{x - y} > 0$, ta có $f(x) + yz = f(y) + xz$, nên:

$$xf(1 + xyz) = f(f(x) + yz) = f(f(y) + xz) = yf(1 + xyz) \Rightarrow x = y,$$

mâu thuẫn. Vậy $f$ không tăng.

Ta chứng minh $f$ đơn ánh. Giả sử tồn tại $b > a > 0$ sao cho $f(a) = f(b)$. Từ $(1)$ với $x = a$ và $x = b$:

$$af(ay + 1) = f(y + f(a)) = f(y + f(b)) = bf(by + 1), \qquad \forall y > 0. \quad (8)$$

Đặt $\delta = \frac{a}{b} \in (0; 1)$, thay biến $x \mapsto \frac{x}{b}$ ta được $f(1 + x) = \delta f(1 + \delta x)$ với mọi $x > 0$. Lặp lại $n$ lần và cho $x = 1$:

$$f(2) = \delta^n f(1 + \delta^n) \le \delta^n f(1), \qquad \forall n \in \mathbb{N}^*.$$

Vì $\lim_{n \to \infty} \delta^n f(1) = 0$ nên với $n$ đủ lớn ta có $\delta^n f(1) < f(2)$, mâu thuẫn. Vậy $f$ đơn ánh.

Khi đó, với mọi $x, z > 0$:

$$f\left(f(x) + \frac{f(z)}{x}\right) = xf(1 + f(z)) = xzf(1 + z).$$

Thay $x$ bởi $\frac{x}{z}$ ta được:

$$f\left(f\left(\frac{x}{z}\right) + \frac{zf(z)}{x}\right) = xf(1 + z) = xf\left(1 + x \cdot \frac{z}{x}\right) = f\left(f(x) + \frac{z}{x}\right).$$

Vì $f$ đơn ánh nên:

$$f\left(\frac{x}{z}\right) + \frac{zf(z)}{x} = f(x) + \frac{z}{x}, \qquad \forall x, z > 0. \quad (10)$$

Thay $x$ bởi $zx$ trong $(10)$ được $f(x) + \frac{f(z)}{x} - \frac{1}{x} = f(zx)$. Vế phải đối xứng theo $x, z$ nên:

$$f(x) + \frac{f(z)}{x} - \frac{1}{x} = f(z) + \frac{f(x)}{z} - \frac{1}{z}, \qquad \forall x, z > 0.$$

Cho $z = 2$ ta tìm được $f(x) = \frac{\beta}{x} + 1 - \beta$ với $\beta = 2 - 2f(2)$. Thay lại vào $(1)$ thu được $\beta = 1$, hay $f(x) = \frac{1}{x}$ với mọi $x > 0$.

*(Chú ý: cũng có thể chứng minh $f$ đơn ánh bằng cách đặt $\alpha = \frac{b}{a} > 1$ để suy ra $f(1) \ge f\left(1 + \frac{1}{\alpha^n}\right) = \alpha^n f(2) \to +\infty$, mâu thuẫn; hoặc sau khi có $f$ đơn ánh, đặt $g(x) = xf(x) - 1$ để dẫn về $yg(x) + g(y) = g(xy) \Rightarrow g(x) = C(x - 1)$.)*

## Lời giải 4 (Đánh giá chặn qua điểm $x = 1$)

Giả sử tồn tại $x \in (0; +\infty) \setminus \{1\}$ sao cho $\frac{f(x) - 1}{x - 1} > 0$. Thay $y = \frac{f(x) - 1}{x - 1}$ vào $(1)$ ta được:

$$f\left(\frac{xf(x) - 1}{x - 1}\right) = xf\left(\frac{xf(x) - 1}{x - 1}\right) \Rightarrow x = 1,$$

mâu thuẫn. Vậy $\frac{f(x) - 1}{x - 1} \le 0$ với mọi $x \ne 1$, tức là:

$$\text{nếu } x > 1 \text{ thì } f(x) \le 1; \qquad \text{nếu } 0 < x < 1 \text{ thì } f(x) \ge 1. \quad (i)$$

Với $x > 1$, thay $y = \frac{x - 1}{x} > 0$ vào $(1)$ ta có $f\left(1 - \frac{1}{x} + f(x)\right) = xf(x)$.

- Nếu $f(x) > \frac{1}{x}$ thì $1 + f(x) - \frac{1}{x} > 1$, nên vế trái $\le 1$ theo $(i)$ còn vế phải $xf(x) > 1$, mâu thuẫn.
- Nếu $f(x) < \frac{1}{x}$ thì $0 < 1 + f(x) - \frac{1}{x} < 1$, nên vế trái $\ge 1$ theo $(i)$ còn vế phải $xf(x) < 1$, mâu thuẫn.

Suy ra $f(x) = \frac{1}{x}$ với mọi $x > 1$. Với $x > 0$ bất kỳ, vì $1 + f(x) > 1$ và $x + 1 > 1$:

$$\frac{1}{1 + f(x)} = f(1 + f(x)) = xf(x + 1) = \frac{x}{x + 1} \Rightarrow f(x) = \frac{1}{x}.$$

## Lời giải 5 (Phép thế trực tiếp siêu gọn)

Với $x > 1$, thay $y = \frac{x - 1}{x} > 0$ vào $(1)$ (sao cho $xy + 1 = x$):

$$f\left(\frac{x - 1}{x} + f(x)\right) = xf(x), \qquad \forall x > 1. \quad (2t)$$

Lại thay $x$ bởi $\frac{x - 1}{x} + f(x)$ và $y$ bởi $x$ vào $(1)$:

$$f\left(f\left(\frac{x - 1}{x} + f(x)\right) + x\right) = \left(\frac{x - 1}{x} + f(x)\right) f\bigl(x + xf(x)\bigr). \quad (3t)$$

Thay $(2t)$ vào vế trái của $(3t)$ ta được $f(xf(x) + x)$, giản ước cho $f(x + xf(x)) > 0$ suy ra:

$$\frac{x - 1}{x} + f(x) = 1 \Rightarrow f(x) = \frac{1}{x}, \qquad \forall x > 1.$$

Sau đó thay $y = 1$ vào $(1)$ như Lời giải 1 để suy ra $f(x) = \frac{1}{x}$ với mọi $x > 0$.

## Lời giải 6 (Dùng tính toàn ánh, đơn điệu giảm ngặt và tính liên tục)

Từ $(1)$ cho $y = \frac{1}{x}$ được $f\left(f(x) + \frac{1}{x}\right) = xf(2)$ với mọi $x > 0$, suy ra $f$ là **toàn ánh**. Tương tự Lời giải 4 ta có $f(x) \le 1$ khi $x > 1$, $f(x) \ge 1$ khi $0 < x < 1$, hơn nữa $f$ đơn ánh và $f(1) = 1$, nên $f(x) < 1$ khi $x > 1$ và $f(x) > 1$ khi $0 < x < 1$.

Nếu tồn tại $x > 0$ sao cho $f(f(x)) < x$, thay $x \mapsto f(x)$ và $y \mapsto x - f(f(x)) > 0$ vào $(1)$:

$$f(x) = f(x) f\bigl(1 + f(x)(x - f(f(x)))\bigr) \Rightarrow f\bigl(1 + f(x)(x - f(f(x)))\bigr) = 1,$$

vô lý vì đối số $> 1$. Do đó $f(f(x)) \ge x$ với mọi $x > 0$.

Với mọi $x, y > 0$, do $1 + xy > 1$ nên $f(1 + xy) < 1$, suy ra $f(f(x) + y) = xf(1 + xy) < x \le f(f(x))$. Vì $f$ toàn ánh nên $f(u + y) < f(u)$ với mọi $u, y > 0$, tức là $f$ **giảm nghiêm ngặt**.

**Bổ đề.** Nếu $f : \mathbb{R}^+ \to \mathbb{R}^+$ là toàn ánh và giảm nghiêm ngặt trên $\mathbb{R}^+$ thì $f$ liên tục trên $\mathbb{R}^+$.

*Chứng minh.* Lấy $a > 0$ và dãy $(x_n) \subset \mathbb{R}^+$ hội tụ về $a$. Đặt $u_n = \sup\{x_n, x_{n+1}, \dots\}$ và $v_n = \inf\{x_n, x_{n+1}, \dots\}$. Khi đó $(u_n)$ giảm, $(v_n)$ tăng, $v_n \le x_n \le u_n$ và $\lim u_n = \lim v_n = a$. Vì $f$ giảm nên $f(v_n) \ge f(x_n) \ge f(u_n)$. Dãy $(f(u_n))$ tăng bị chặn trên nên hội tụ về $b = f(z)$ (do $f$ toàn ánh), suy ra $u_n \ge z$; dãy $(f(v_n))$ giảm bị chặn dưới nên hội tụ về $c = f(t)$, suy ra $v_n \le t$. Lại có $f(t) \ge f(z) \Rightarrow t \le z$, nên $v_n \le t \le z \le u_n$. Chuyển qua giới hạn được $z = t = a$, do đó $\lim f(x_n) = f(a)$.

Vì $f$ liên tục trên $(0; +\infty)$, cho $y \to 0^+$ trong bất đẳng thức $f(f(x) + y) < x$ ta được $f(f(x)) \le x$. Kết hợp với $f(f(x)) \ge x$ suy ra $f(f(x)) = x$ với mọi $x > 0$.

Thay $x \mapsto f(x)$ và $y \mapsto \frac{y - 1}{f(x)}$ ($x, y > 1$) vào $(1)$ được $f\left(x + \frac{y - 1}{f(x)}\right) = f(x)f(y)$. Do tính đối xứng của vế phải và tính giảm ngặt của $f$:

$$x + \frac{y - 1}{f(x)} = y + \frac{x - 1}{f(y)}, \qquad \forall x, y > 1.$$

Cho $y = 2$ ta suy ra $\frac{1}{f(x)} = dx + e$ với mọi $x > 1$ (trong đó $d = \frac{1 - f(2)}{f(2)} \ne 0$, $e = \frac{2f(2) - 1}{f(2)}$). Thay vào $(1)$ và đồng nhất hệ số thu được $e = 0$ và $d = 1$, tức là $f(x) = \frac{1}{x}$ với mọi $x > 1$, và cuối cùng $f(x) = \frac{1}{x}$ với mọi $x > 0$.
