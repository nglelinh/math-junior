---
layout: thtt_article
title: "Tính giá trị biểu thức hữu tỉ bằng cách xét nghiệm đa thức"
slug: "01-thcs-da-thuc"
section: "Dành cho các bạn THCS"
author: "Lê Quang Trung (CĐSP Minh Hải)"
issue: 259
month: 1
year: 1999
magazine_pages: "2"
lang: vi
permalink: /thtt/259/01-thcs-da-thuc/
---

## 1. Cơ sở phương pháp

Khi giải một số bài toán gồm các phân thức hữu tỉ, nếu khai triển các phép tính trên các phân thức đại số thường gặp những biến đổi rất phức tạp. Song nếu ta biểu thị nó dưới dạng đa thức thì nhiều khi công việc trở nên dễ dàng.

Cơ sở của cách làm này dựa vào các mệnh đề dưới đây:

**Mệnh đề 1:** "Nếu đa thức $f(x) = Ax + B$ triệt tiêu tại hai giá trị khác nhau của $x$ thì $A = B = 0$ hay $f(x)$ đồng nhất bằng không".

*Chứng minh:* Giả sử với $x_1 = a$, $x_2 = b$ ($a \neq b$) mà $f(a) = f(b) = 0$, hay $Aa + B = 0$ và $Ab + B = 0$, từ đó $A(a - b) = 0$. Vì $a - b \neq 0$ nên $A = 0$ suy ra $B = 0$.

**Mệnh đề 2:** "Nếu đa thức $f(x) = Ax^2 + Bx + C$ triệt tiêu tại $3$ giá trị khác nhau của $x$ thì $A = B = C = 0$ hay $f(x)$ đồng nhất bằng không".

*Chứng minh:* Giả sử với $x_1 = a$, $x_2 = b$, $x_3 = d$ (đôi một khác nhau) mà $f(a) = f(b) = f(d) = 0$ hay $Aa^2 + Ba + C = 0$, $Ab^2 + Bb + C = 0$, $Ad^2 + Bd + C = 0$. Từ các đẳng thức trên suy ra:

$$A(a^2 - b^2) + B(a - b) = 0, \qquad A(a^2 - d^2) + B(a - d) = 0.$$

Vì $a - b \neq 0$, $a - d \neq 0$ nên $A(a + b) + B = 0$; $A(a + d) + B = 0$, suy ra $A(b - d) = 0$, vì $b - d \neq 0$ nên $A = 0$. Từ đó ta suy ra $B = 0$, $C = 0$.

Tổng quát ta có **mệnh đề**: "Nếu đa thức bậc không quá $n$ triệt tiêu tại $n + 1$ giá trị khác nhau của $x$ thì tất cả các hệ số của nó bằng không hay đa thức ấy đồng nhất bằng không".

## 2. Một số ví dụ

### Ví dụ 1
Tính tổng sau:

$$\frac{(d - b)(d - c)}{(a - b)(a - c)} + \frac{(d - c)(d - a)}{(b - c)(b - a)} + \frac{(d - a)(d - b)}{(c - a)(c - b)}.$$

*Giải.* Tổng trên chỉ xác định khi $a, b, c$ đôi một khác nhau.

Nếu thay $d$ bằng $x$ và đặt tổng trên bằng $f(x)$ thì $f(x)$ là một đa thức bậc không quá $2$ đối với $x$. Ta nhận thấy: $f(a) = f(b) = f(c) = 1$. Như vậy $f(x) - 1$ là một đa thức bậc không quá $2$ nhận $3$ số khác nhau $a, b, c$ làm nghiệm. Vậy $f(x) - 1 \equiv 0$ hay $f(x) \equiv 1 \Rightarrow f(d) = 1$.

### Ví dụ 2
Chứng minh rằng (với $a, b, c$ đôi một khác nhau):

$$\frac{a^2(x - b)(x - c)}{(a - b)(a - c)} + \frac{b^2(x - c)(x - a)}{(b - c)(b - a)} + \frac{c^2(x - a)(x - b)}{(c - a)(c - b)} = x^2.$$

*Giải.* Xét đa thức

$$f(x) = \frac{a^2(x - b)(x - c)}{(a - b)(a - c)} + \frac{b^2(x - c)(x - a)}{(b - c)(b - a)} + \frac{c^2(x - a)(x - b)}{(c - a)(c - b)} - x^2.$$

Ta thấy $f(x)$ là một đa thức bậc không quá $2$ nhận $3$ số khác nhau $a, b, c$ làm nghiệm vậy $f(x) \equiv 0$ và bài toán được chứng minh.

### Ví dụ 3
Đơn giản biểu thức

$$P = \frac{a - b}{a + b} + \frac{b - c}{b + c} + \frac{c - a}{c + a} + \frac{(a - b)(b - c)(c - a)}{(a + b)(b + c)(c + a)}.$$

*Giải.* Sau khi quy đồng mẫu số ta được tử số là:

$$f(a) = (a - b)(b + c)(c + a) + (b - c)(a + b)(c + a) + (c - a)(a + b)(b + c) + (a - b)(b - c)(c - a).$$

Ta thấy $f(a)$ là một đa thức bậc không quá $2$ đối với $a$ có $3$ nghiệm: $a = b$, $a = c$, $a = 0$.

Nếu $b, c$ khác nhau và đều khác $0$ thì $3$ nghiệm này đôi một khác nhau nên $f(a) \equiv 0$ và ta có $P = 0$.

Nếu $b = 0$ hoặc $c = 0$ hoặc $b = c$ thì ta đều có $f(a) \equiv 0$ suy ra $P = 0$.

## 4. Một số bài tập áp dụng

**Bài 1.** Đơn giản biểu thức

$$\frac{a^2 - bc}{(a + b)(a + c)} + \frac{b^2 - ac}{(b + c)(b + a)} + \frac{c^2 - ab}{(c + a)(c + b)}.$$

**Bài 2.** Chứng minh rằng:

$$\frac{b + c + d}{(b - a)(c - a)(d - a)(x - a)} + \frac{c + d + a}{(c - b)(d - b)(a - b)(x - b)} + \frac{d + a + b}{(d - c)(a - c)(b - c)(x - c)} + \frac{a + b + c}{(a - d)(b - d)(c - d)(x - d)} = \frac{x - a - b - c - d}{(x - a)(x - b)(x - c)(x - d)}.$$
