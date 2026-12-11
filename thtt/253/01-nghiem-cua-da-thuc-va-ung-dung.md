---
layout: thtt_article
title: "Nghiệm của đa thức và ứng dụng"
slug: "01-nghiem-cua-da-thuc-va-ung-dung"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quang Trung (CĐSP Bạc Liêu)"
issue: 253
month: "07"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/253/01-nghiem-cua-da-thuc-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

## I. Kiến thức cơ bản

Giả sử:
$$f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0.$$

Ta biết rằng:

1. $f(c) = a_n c^n + a_{n-1} c^{n-1} + \dots + a_1 c + a_0$ là giá trị của đa thức tại $x = c$.
2. Nếu $f(c) = 0$ thì $x = c$ gọi là một nghiệm của $f(x)$.
3. Số nghiệm của đa thức $f(x)$ không vượt quá $n$, nghĩa là nếu $f(x)$ có $(n+1)$ nghiệm khác nhau thì $f(x) \equiv 0$ hay tất cả các hệ số của $f(x)$ phải bằng $0$.

**Thật vậy:** giả sử $f(x)$ có $n+1$ nghiệm khác nhau $c_1, c_2, \dots, c_n, c_{n+1}$. Với $n$ nghiệm đầu tiên ta có:
$$f(x) = a_n(x - c_1)(x - c_2)\dots(x - c_n).$$

Vì $x = c_{n+1}$ cũng là nghiệm của $f(x)$ nên $f(c_{n+1}) = 0$, hay:
$$a_n(c_{n+1} - c_1)(c_{n+1} - c_2)\dots(c_{n+1} - c_n) = 0.$$

Do các nghiệm đều khác nhau nên $a_n = 0$, vậy $f(x) \equiv 0$.

Vận dụng tính chất này chúng ta sẽ giải quyết một số bài toán như phân tích đa thức thành nhân tử, rút gọn các phân thức hữu tỉ mà trong tạp chí THTT số 7 (193) năm 1993 đã trình bày. Trong bài này tôi xin nêu thêm một số ứng dụng khác của nó.

## II. Các ví dụ minh họa

### Ví dụ 1
Giải hệ phương trình:
$$\begin{cases} a^2 x + ay + z = a^2 \\ b^2 x + by + z = b^2 \\ c^2 x + cy + z = c^2 \end{cases}$$
với $a, b, c$ khác nhau đôi một.

**Giải.** Hệ trên tương đương với:
$$\begin{cases} (x - 1)a^2 + ya + z = 0 \\ (x - 1)b^2 + yb + z = 0 \\ (x - 1)c^2 + yc + z = 0 \end{cases}$$

Đặt $f(t) = (x - 1)t^2 + yt + z$. Ta có $f(a) = f(b) = f(c) = 0$.

Như vậy $f(t)$ là đa thức bậc $2$ có $3$ nghiệm khác nhau $a, b, c$ nên $f(t) \equiv 0$, hay:
$$\begin{cases} x - 1 = 0 \\ y = 0 \\ z = 0 \end{cases} \iff \begin{cases} x = 1 \\ y = 0 \\ z = 0. \end{cases}$$

Vậy hệ có $1$ nghiệm duy nhất $(1, 0, 0)$.

### Ví dụ 2
Giải hệ phương trình:
$$\begin{cases} a^2 x + ay + z + a^3 = 0 \\ b^2 x + by + z + b^3 = 0 \\ c^2 x + cy + z + c^3 = 0 \end{cases}$$
với $a, b, c$ khác nhau đôi một.

**Giải.** Đặt $f(t) = t^3 + t^2 x + ty + z$, ta có $f(a) = f(b) = f(c) = 0$.

Mặt khác đa thức $g(t) = f(t) - (t - a)(t - b)(t - c)$ cũng thỏa mãn $g(a) = g(b) = g(c) = 0$. Nhưng:
$$g(t) = (x + a + b + c)t^2 + (y - ab - ac - bc)t + z + abc$$
là một đa thức bậc $2$. Vậy $g(t) \equiv 0$, hay:
$$\begin{cases} x + a + b + c = 0 \\ y - ab - ac - bc = 0 \\ z + abc = 0 \end{cases} \iff \begin{cases} x = -(a + b + c) \\ y = ab + ac + bc \\ z = -abc. \end{cases}$$

### Ví dụ 3
Cho $f(x)$ là đa thức bậc $4$ thỏa mãn $f(1) = f(-1)$ và $f(2) = f(-2)$. Chứng minh rằng $f(x) = f(-x)$ với mọi $x$.

**Giải.** Đặt $g(x) = f(x) - f(-x)$, thế thì $g(x)$ là đa thức bậc không quá $3$, mặt khác ta có:
$$\begin{aligned} g(1) &= f(1) - f(-1) = 0, \\ g(-1) &= f(-1) - f(1) = 0, \\ g(2) &= f(2) - f(-2) = 0, \\ g(-2) &= f(-2) - f(2) = 0. \end{aligned}$$

Đa thức bậc không quá ba $g(x)$ có $4$ nghiệm khác nhau $1, -1, 2, -2$ nên $g(x) \equiv 0$ với mọi $x$, hay $f(x) \equiv f(-x)$ với mọi $x$.

### Ví dụ 4
Xác định đa thức bậc $3$ dạng $f(x) = x^3 + ax^2 + bx + c$ biết rằng khi chia $f(x)$ cho $x - 1, x - 2, x - 3$ đều được dư là $6$.

**Giải.** Ta có $f(1) = f(2) = f(3) = 6$.

Xét đa thức $g(x) = f(x) - 6$, ta có $g(1) = g(2) = g(3) = 0$. Mặt khác đa thức:
$$h(x) = g(x) - (x - 1)(x - 2)(x - 3) = (a + 6)x^2 + (b - 11)x + c$$
là đa thức bậc không quá $2$ cũng có $3$ nghiệm $1, 2, 3$.

Vậy $h(x) \equiv 0$, hay:
$$\begin{cases} a + 6 = 0 \\ b - 11 = 0 \\ c = 0 \end{cases} \iff \begin{cases} a = -6 \\ b = 11 \\ c = 0. \end{cases}$$

Do đó: $f(x) = x^3 - 6x^2 + 11x$.

### Ví dụ 5
Giả sử $f(x)$ và $g(x)$ là $2$ đa thức có bậc không quá $n$ và có giá trị trùng nhau tại $n + 1$ điểm khác nhau. Chứng minh $f(x) = g(x)$ với mọi $x$.

**Giải.** Đặt $h(x) = f(x) - g(x)$.

Vì $f(c_i) = g(c_i)$ (với $i = 1, 2, \dots, n+1$) nên $h(c_i) = f(c_i) - g(c_i) = 0$ ($i = 1, 2, \dots, n+1$).

Đa thức $h(x)$ có bậc không quá $n$ lại có $(n+1)$ nghiệm khác nhau $c_1, c_2, \dots, c_{n+1}$ nên $h(x) \equiv 0$ với mọi $x$, hay $f(x) = g(x)$ với mọi $x$.

## III. Bài tập tự luyện

**Bài 1.** Giải hệ phương trình:
$$\begin{cases} a^3 x + a^2 y + az + t + a^4 = 0 \\ b^3 x + b^2 y + bz + t + b^4 = 0 \\ c^3 x + c^2 y + cz + t + c^4 = 0 \\ d^3 x + d^2 y + dz + t + d^4 = 0 \end{cases}$$
với $a, b, c, d$ khác nhau đôi một.

**Bài 2.** Giả sử $a, b, c$ không đồng thời bằng nhau *(bản gốc in "không đồng thời bằng nhau", cần hiểu là $a, b, c$ đôi một khác nhau)*. Chứng minh rằng từ các đẳng thức $x + ay + a^2 z = 0$, $x + by + b^2 z = 0$, $x + cy + c^2 z = 0$ suy ra $x = y = z = 0$.

**Bài 3.** Cho $f(x)$ là đa thức bậc $6$ thỏa mãn $f(1) = f(-1)$, $f(2) = f(-2)$, $f(3) = f(-3)$. Chứng minh rằng $f(x) = f(-x)$ với mọi $x$.
