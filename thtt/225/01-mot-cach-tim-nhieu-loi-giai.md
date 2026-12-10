---
layout: thtt_article
title: "Một cách tìm nhiều lời giải của một bài toán"
slug: "01-mot-cach-tim-nhieu-loi-giai"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quang Trung (Minh Hải)"
issue: 225
month: 3
year: 1996
magazine_pages: "1"
lang: vi
permalink: /thtt/225/01-mot-cach-tim-nhieu-loi-giai/
---

Sau khi tìm được lời giải của một bài toán, trong nhiều trường hợp, ta có thể từ kết quả hoặc cách giải đó mà suy ra những cách giải khác (hoặc hiểu được vì sao có các cách giải khác). Sau đây xin nêu một vài ví dụ minh họa.

## Bài toán 1

**Đề bài.** Phân tích đa thức $x^3 - 7x + 6$ thành nhân tử.

*Giải.*

$$f(x) = x^3 - x - 6x + 6 = x(x^2 - 1) - 6(x - 1) = (x - 1)(x^2 + x - 6) = (x - 1)(x - 2)(x + 3).$$

Từ kết quả tìm được, ta dễ dàng thấy có nhiều cách giải khác như sau:

1. Nhóm các hạng tử của $f(x)$ sao cho xuất hiện nhân tử chung là $x - 1$ hoặc $x - 2$ hoặc $x + 3$. Chẳng hạn:

$$\begin{aligned}
f(x) &= x^3 - x^2 + x^2 - x - 6x + 6 = x^3 - 1 - 7x + 7 \\
     &= x^3 - 4x - 3x + 6 = x^3 - 8 - 7x + 14 \\
     &= x^3 + 3x^2 - 3x^2 - 9x + 2x + 6 = x^3 + 27 - 7x - 21 \\
     &= x^3 - 9x + 2x + 6; \quad \dots
\end{aligned}$$

2. Chia $f(x)$ cho $x - 1$, chia thương tìm được cho $x - 2$.

## Bài toán 2

**Đề bài.** Giải hệ phương trình:

$$\begin{cases}
x + y + z = 1 & (1) \\
x^2 + y^2 + z^2 = 1 & (2) \\
x^3 + y^3 + z^3 = 1 & (3)
\end{cases}$$

*Giải.* Từ (1) và (3), suy ra:

$$(x + y + z)^3 - (x^3 + y^3 + z^3) = 0 \iff 3(x + y)(x + z)(y + z) = 0 \iff x + y = 0 \text{ hay } x + z = 0 \text{ hay } y + z = 0.$$

- Với $x + y = 0$, hệ có nghiệm là $(0, 0, 1)$.
- Với $x + z = 0$, hệ có nghiệm là $(1, 0, 0)$.
- Với $y + z = 0$, hệ có nghiệm là $(0, 1, 0)$.

Từ nghiệm tìm được, ta thấy $x - 1 = 0$ hoặc $y - 1 = 0$ hoặc $z - 1 = 0$. Do đó, có cách giải khác:

*Cách giải 2.* Từ (2) và (3), ta có:

$$x^2(1 - x) + y^2(1 - y) + z^2(1 - z) = 0. \tag{4}$$

Phải có $1 - x \ge 0$, vì nếu $1 - x < 0$ tức $x > 1$ thì $x^2 + y^2 + z^2 > 1$, trái với (2). Tương tự: $1 - y \ge 0$ và $1 - z \ge 0$. Do đó (4) xảy ra khi và chỉ khi

$$x^2(1 - x) = y^2(1 - y) = z^2(1 - z) = 0.$$

Suy ra mỗi số $x, y, z$ bằng $0$ hoặc $1$, từ đó có các nghiệm của hệ.

## Bài toán 3

**Đề bài.** Giải phương trình:

$$\frac{x + 1}{58} + \frac{x + 2}{57} = \frac{x + 3}{56} + \frac{x + 4}{55}. \tag{1}$$

*Giải.*

$$(1) \iff \frac{x + 1}{58} + 1 + \frac{x + 2}{57} + 1 = \frac{x + 3}{56} + 1 + \frac{x + 4}{55} + 1$$

$$\iff (x + 59)\left(\frac{1}{58} + \frac{1}{57} - \frac{1}{56} - \frac{1}{55}\right) = 0.$$

Vậy $x = -59$.

Biết nghiệm của phương trình, ta có cách giải khác bằng cách làm xuất hiện $+59$ ở tử của mỗi phân thức.

*Cách giải 2.*

$$\begin{aligned}
(1) &\iff \frac{x + 59 - 58}{58} + \frac{x + 59 - 57}{57} = \frac{x + 59 - 56}{56} + \frac{x + 59 - 55}{55} \\
    &\iff \frac{x + 59}{58} - 1 + \frac{x + 59}{57} - 1 = \frac{x + 59}{56} - 1 + \frac{x + 59}{55} - 1.
\end{aligned}$$

Từ đó có nghiệm là $x = -59$.

---

Sau đây là một vài bài toán khác để các bạn vận dụng.

**Bài toán 4.** Phân tích đa thức $2x^3 + 5x^2 + x - 2$ thành nhân tử.

**Bài toán 5.** Giải phương trình:

$$\frac{x - 5}{1980} + \frac{x - 15}{1970} = \frac{x - 1970}{15} + \frac{x - 1980}{5}.$$

**Bài toán 6.** Giải hệ phương trình:

$$\begin{cases}
x + y + z = 6 \\
x^2 + y^2 + z^2 = 12.
\end{cases}$$

*LÊ QUANG TRUNG (Minh Hải)*
