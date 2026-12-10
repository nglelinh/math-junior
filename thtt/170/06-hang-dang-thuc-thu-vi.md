---
layout: thtt_article
title: "Hằng đẳng thức thú vị: X² + (P + Q)X + PQ = (X + P)(X + Q)"
slug: "06-hang-dang-thuc-thu-vi"
section: "Dành cho các bạn học sinh PTCS"
author: "Phương Thảo"
issue: 170
month: "11–12"
year: 1989
magazine_pages: "13–14"
lang: vi
permalink: /thtt/170/06-hang-dang-thuc-thu-vi/
---

Chúng ta dễ dàng chứng minh được rằng hằng đẳng thức:

$$x^2 + (p + q)x + pq = (x + p)(x + q) \tag{*}$$

đúng với mọi $x, p, q$. Hằng đẳng thức này tuy đơn giản nhưng ứng dụng của nó trong việc giải các bài toán hết sức phong phú và có hiệu quả. Bài này giới thiệu với các bạn trẻ yêu toán một vài ứng dụng của hằng đẳng thức đó.

Để ý một chút chúng ta thấy ngay rằng các hằng đẳng thức đáng nhớ sau:

$$\begin{aligned}
x^2 + 2ax + a^2 &= (x + a)^2, \\
x^2 - 2ax + a^2 &= (x - a)^2, \\
x^2 - a^2 &= (x - a)(x + a)
\end{aligned}$$

là các trường hợp đặc biệt của hằng đẳng thức $(*)$.

## A. Phân tích tam thức bậc hai thành nhân tử

Giả sử ta cần phân tích một tam thức bậc hai dạng $S = x^2 + ax + b$ thành nhân tử mà ta nhẩm được $a = p + q,\; b = pq$, với $p, q$ là hai số nào đó thì ta có ngay $S = (x + p)(x + q)$.

**Thí dụ 1.** Phân tích $S = x^2 - 5x + 6$ thành nhân tử.

Vì $-5 = (-2) + (-3)$ và $6 = (-2)(-3)$ nên

$$S = (x - 2)(x - 3).$$

**Thí dụ 2.** Phân tích $S = x^2 + 100\dfrac{3}{100}\,x + 3$ thành nhân tử.

Ta nhẩm thấy ngay $100\dfrac{3}{100} = 100 + \dfrac{3}{100}$, và $3 = 100 \cdot \dfrac{3}{100}$. Do đó

$$S = (x + 100)\left(x + \frac{3}{100}\right).$$

**Thí dụ 3.** Phân tích $S = 1 + x - 42x^2$ thành nhân tử.

Ta viết lại biểu thức trên như sau:

$$S = 1^2 + (7x - 6x)\cdot 1 + (7x)(-6x)$$

khi đó theo $(*)$ ta có ngay $S = (1 + 7x)(1 - 6x)$.

## B. Phân tích các đa thức bậc cao thành nhân tử

**Thí dụ 4.** Phân tích $S = (x^2 + x + 1)^2 + (x^2 + x + 2)(x^2 + x + 1) + (x^2 + 1)(x + 1)$ thành nhân tử.

Đặt $y = x^2 + x + 1,\; p = x^2 + 1,\; q = x + 1$. Khi đó:

$$S = y^2 + (p + q)y + pq = (y + p)(y + q) = (2x^2 + x + 2)(x^2 + 2x + 2).$$

**Thí dụ 5.** Phân tích $S = (a + b)^8 + (a + b)^5 + ab$ thành nhân tử.

Đặt $x = (a + b)^4$ ta có:

$$S = x^2 + (a + b)x + ab = (x + a)(x + b).$$

Từ đó thấy ngay: $S = \bigl((a + b)^4 + a\bigr)\bigl((a + b)^4 + b\bigr)$.

## C. Giải các phương trình nghiệm nguyên

**Thí dụ 6.** Tìm tất cả các số nguyên dương $x, y$ thỏa mãn $x^2 + (3 - y)x - 3y = 17$.

*Giải.* Theo đẳng thức $(*)$ vế trái của phương trình bằng $(x + 3)(x - y)$. Vì $17$ là số nguyên tố nên từ phương trình

$$(x + 3)(x - y) = 17$$

ta rút ra ngay $x + 3 = 17,\; x - y = 1$ hay $x = 14,\; y = 13$.

**Thí dụ 7.** Tìm tất cả các số nguyên không âm $n$ để biểu thức

$$P = (n^3 + 1)^2 + (1989n + 1)(n^3 + 1) + 1989n$$

nhận giá trị nguyên tố.

*Giải.* Đặt $x = n^3 + 1$ khi đó

$$\begin{aligned}
P &= x^2 + (1989n + 1)x + 1989n \cdot 1 \\
&= (x + 1989n)(x + 1) \\
&= (n^3 + 1989n + 1)(n^3 + 2).
\end{aligned}$$

Từ đây rút ra ngay $n = 0$ là giá trị duy nhất để biểu thức $P$ là số nguyên tố.

---

Bây giờ đề nghị các bạn tự giải bài toán sau đây:

Phân tích đa thức sau thành nhân tử:

$$S = 1 + x + x^4 + (x^4 + x^2)(x - x^2).$$

*(Đáp số: $S = (1 + x + x^2)(1 - x + x^2)(1 + x - x^2)$).*
