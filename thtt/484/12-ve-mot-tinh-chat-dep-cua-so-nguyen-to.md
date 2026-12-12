---
layout: thtt_article
title: "Về một tính chất đẹp của số nguyên tố"
slug: 12-ve-mot-tinh-chat-dep-cua-so-nguyen-to
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) – Nguyễn Hữu Nghĩa (GV ĐH Xây Dựng Miền Tây, Vĩnh Long)"
issue: 484
month: "10"
year: 2017
magazine_pages: "38–41"
pages: [40, 41, 42, 43]
lang: vi
permalink: /thtt/484/12-ve-mot-tinh-chat-dep-cua-so-nguyen-to/
---

## 1. Một số tính chất của số nguyên tố dạng $4k + 3$

**Tính chất 1.** *Cho $p$ là số nguyên tố dạng $4k + 3$ và $a, b \in \mathbb{N}^*$. Nếu $a^2 + b^2 \;\vdots\; p$ thì $a \;\vdots\; p$ và $b \;\vdots\; p$.*

*Chứng minh.* Nếu một trong hai số chia hết cho $p$ thì số kia cũng chia hết cho $p$. Giả sử cả $a, b$ đều không chia hết cho $p$. Theo định lý Fermat nhỏ:
$$a^{4k+2} \equiv 1 \pmod p, \qquad b^{4k+2} \equiv 1 \pmod p \Rightarrow a^{4k+2} + b^{4k+2} \equiv 2 \pmod p.$$
Mặt khác $a^{4k+2} + b^{4k+2} = (a^2)^{2k+1} + (b^2)^{2k+1} \;\vdots\; (a^2 + b^2) \;\vdots\; p$, mâu thuẫn.

**Tính chất 2.** *Mọi số nguyên dương dạng $4m + 3$ đều có ít nhất một ước nguyên tố dạng $4k + 3$.*

*Chứng minh.* Mọi ước lẻ của $4m + 3$ có dạng $4k + 1$ hoặc $4k + 3$; nếu tất cả đều có dạng $4k + 1$ thì tích của chúng đồng dư $1 \pmod 4$, vô lý.

## 2. Một số bài toán

**Bài toán 1 (HOMC 2008, Junior).** Giải phương trình $x^2 + y^2 = 3(x + y)$ trên $\mathbb{N}^*$.

*Lời giải.* Vì $3 \mid (x^2 + y^2)$ nên $3 \mid x$ và $3 \mid y$. Đặt $x = 3m, y = 3n$ ($m, n \in \mathbb{N}^*$) được $m^2 + n^2 = m + n$. Do $m, n \ge 1$ nên $m^2 + n^2 \ge m + n$; dấu bằng khi $m = n = 1$, tức nghiệm duy nhất $(x; y) = (3; 3)$.

**Bài toán 2.** Cho $n \in \mathbb{N}^*$ với $n \not\equiv 4 \pmod{11}$. Chứng minh $n^2 + 3n + 5$ không chia hết cho $11$.

*Lời giải.* Giả sử $11 \mid A = n^2 + 3n + 5$, suy ra $11 \mid 2A = (n + 7)^2 + (n - 4)^2 - 55$. Vì $11 = 4 \cdot 2 + 3$ là số nguyên tố nên $11 \mid (n + 7)$ và $11 \mid (n - 4)$, mâu thuẫn giả thiết $n \not\equiv 4 \pmod{11}$.

**Bài toán 3 (HSG Đồng Tháp, 2013).** Giải phương trình nghiệm nguyên $(x + y)^2 + 2 = 2x + 2013y$.

*Lời giải.* Viết lại thành $(x + y - 1)^2 + 1 = 2011y$, suy ra $2011 \mid [(x + y - 1)^2 + 1]$. Vì $2011$ là số nguyên tố dạng $4k + 3$, phương trình vô nghiệm.

**Bài toán 4 (Phương trình Euler).** Chứng minh $4xy - x - y = z^2$ không có nghiệm nguyên dương.

*Lời giải.* Biến đổi thành $(4x - 1)(4y - 1) = (2z)^2 + 1^2$. Vế trái có thừa số dạng $4m + 3$ nên có ước nguyên tố $p = 4k + 3$, suy ra $p \mid 1$, vô lý.

**Bài toán 5 (Phương trình Lebesgue).** Giải phương trình $x^2 - y^3 = 7$ trên $\mathbb{N}$.

*Lời giải.* Nếu $y = 2k$ thì $x^2 \equiv 7 \pmod 8$, vô lý; nên $y$ lẻ. Ta có $x^2 + 1 = y^3 + 8 = (y + 2)(y^2 - 2y + 4)$. Nếu $y \equiv 1 \pmod 4$ thì $y + 2 \equiv 3 \pmod 4$; nếu $y \equiv 3 \pmod 4$ thì $y^2 - 2y + 4 \equiv 3 \pmod 4$. Mọi trường hợp vế phải đều có ước nguyên tố dạng $4k + 3$, vô lý. Vậy phương trình vô nghiệm tự nhiên.

**Bài toán 6 (Problem 464, Mathematical Excalibur).** Tìm $n \in \mathbb{N}^*$ sao cho tồn tại $m \in \mathbb{Z}$ để $(2^n - 1) \mid (m^2 + 289)$.

*Lời giải.* $n = 1$ thỏa mãn. Với $n > 1$: $2^n - 1 \equiv 3 \pmod 4$ nên có ước nguyên tố $p = 4k + 3$, suy ra $p \mid (m^2 + 17^2) \Rightarrow p \mid 17$, vô lý (vì $17 \equiv 1 \pmod 4$). Vậy duy nhất $n = 1$.

**Bài toán 7.** Tồn tại hay không số nguyên tố $p$ để $3^p + 19(p - 1)$ là số chính phương?

*Lời giải.* Giả sử $3^p + 19(p - 1) = n^2$. Với $p = 2$: $n^2 = 28$ (loại). Với $p = 4k + 1$: $n^2 \equiv 3 \pmod 4$ (loại). Với $p = 4k + 3$: $3^p + 19(p - 1) \equiv 3 - 19 = -16 \pmod p \Rightarrow n^2 + 4^2 \equiv 0 \pmod p \Rightarrow p \mid 4$ (loại). Vậy không tồn tại $p$.

**Bài toán 8 (HSG Hà Tĩnh, 2013).** Chứng minh với mọi số nguyên tố $p$, $p^3 + \dfrac{p - 1}{2}$ không là tích hai số tự nhiên liên tiếp.

*Lời giải.* Với $p = 2$: không nguyên. Với $p = 4k + 1$: biểu thức là số lẻ nên không là tích hai số liên tiếp. Với $p = 4k + 3$: giả sử $p^3 + \dfrac{p - 1}{2} = x(x + 1) \Leftrightarrow 2p(2p^2 + 1) = (2x + 1)^2 + 1 \Rightarrow p \mid [(2x + 1)^2 + 1]$, vô lý.

**Bài toán 9.** Cho $n$ nguyên dương chẵn và $M \in \mathbb{N}^*$ có đúng $n^2$ ước dương lớn hơn $1$. Chứng minh $M$ là lũy thừa bậc 4 của một số nguyên.

*Lời giải.* Viết $M = p_1^{n_1} p_2^{n_2} \cdots p_i^{n_i}$; số ước dương là $(n_1 + 1)\cdots(n_i + 1) = n^2 + 1$. Vì $n$ chẵn nên $n^2 + 1$ lẻ, suy ra mọi $n_j$ chẵn. Nếu có $n_t = 4k_t + 2$ thì $n_t + 1 = 4k_t + 3$ có ước nguyên tố $p = 4k + 3$, suy ra $p \mid (n^2 + 1)$, vô lý. Vậy mọi $n_j = 4k_j$, tức $M$ là lũy thừa bậc 4.

**Bài toán 10.** Tìm giá trị nhỏ nhất của $A = x^2 + y^2$ ($x, y \in \mathbb{N}^*$) sao cho $2010 \mid A$.

*Lời giải.* Vì $2010 = 10 \cdot 3 \cdot 67$ với $3, 67$ là các số nguyên tố dạng $4k + 3$, ta có $3 \mid x, y$ và $67 \mid x, y \Rightarrow 201 \mid x, y \Rightarrow 40401 \mid A$. Kết hợp $10 \mid A$ suy ra $404010 \mid A \Rightarrow A \ge 404010$. Dấu bằng đạt tại $x = 201, y = 603$ (do $10 = 1^2 + 3^2$).

**Bài toán 11 (Chọn ĐT PTNK, 2013).** Cho $u_1 = 2013$, $u_{n+1} = u_n^3 - 4u_n^2 + 5u_n$ ($n \in \mathbb{N}^*$). Tìm tất cả số nguyên tố $p \equiv 3 \pmod 4$ sao cho $p \mid (u_{2014} + 2009)$.

*Lời giải.* Do $u_{n+1} - 2 = (u_n - 1)^2(u_n - 2)$, nhân liên tiếp thu được:
$$u_{2014} + 2009 = (u_1 - 2)\prod_{k=1}^{2013}(u_k - 1)^2 + 2011 = 2011\left[\prod_{k=1}^{2013}(u_k - 1)^2 + 1\right].$$
Vì $p \equiv 3 \pmod 4$, $p$ không thể chia hết biểu thức dạng $N^2 + 1$ trong ngoặc, nên $p \mid 2011 \Rightarrow p = 2011$.

**Bài toán 12.** Tìm các số nguyên $x, y$ để $\dfrac{x^2 + 1}{y^2 - 5}$ là số nguyên dương.

*Lời giải.* Giả sử $(y^2 - 5) \mid (x^2 + 1)$ với $y^2 - 5 > 0$. Vì $y^2 \equiv 0, 1 \pmod 4$ nên $y^2 - 5 \equiv 3$ hoặc $0 \pmod 4$. Nếu $y^2 - 5 \equiv 0 \pmod 4$ thì $x^2 \equiv 3 \pmod 4$ (loại); nếu $y^2 - 5 \equiv 3 \pmod 4$ thì $y^2 - 5$ có ước nguyên tố $p = 4k + 3$, suy ra $p \mid (x^2 + 1)$ (loại). Vậy không tồn tại $(x, y)$.

**Bài toán 13.** Giải phương trình nghiệm nguyên $x^{2002} + y^{2002} = 2003^{2001}(x^3 + y^3)$.

*Lời giải.* Vì $2003$ là số nguyên tố dạng $4k + 3$ và $2003 \mid \left[(x^{1001})^2 + (y^{1001})^2\right]$ nên $2003 \mid x, y$. Đặt $x = 2003x_1, y = 2003y_1$ thu được $x_1^{2002} + y_1^{2002} = 2003^2(x_1^3 + y_1^3)$. Lặp lại một bước nữa với $x_1 = 2003x_2, y_1 = 2003y_2$: $2003^{1997}(x_2^{2002} + y_2^{2002}) = x_2^3 + y_2^3$. Vì $x_2, y_2 \in \mathbb{Z}$, vế trái $\ge x_2^3 + y_2^3$, dấu bằng chỉ khi $x_2 = y_2 = 0$. Vậy nghiệm duy nhất là $(0, 0)$.

**Bài toán 14 (Ion Cucurezeanu).** Cho $n > 1$ lẻ. Chứng minh $x^n + 2^{n-1} = y^2$ không có nghiệm $x, y$ nguyên dương lẻ.

*Lời giải.* Viết lại $x^n + 2^n = y^2 + 2^{n-1}$. Nếu $x = 4m + 3$ thì $x^n + 2^n \equiv 3 \pmod 4$; nếu $x = 4m + 1$ thì $(x + 2) \mid (x^n + 2^n)$ với $x + 2 = 4m + 3$. Mọi trường hợp $x^n + 2^n$ đều có ước nguyên tố $p = 4k + 3$, suy ra $p \mid (y^2 + (2^{(n-1)/2})^2) \Rightarrow p \mid 2^{(n-1)/2}$, vô lý.

**Bài toán 15 (Ion Cucurezeanu).** Chứng minh $x^3 - x^2 + 8 = y^2$ không có nghiệm nguyên.

*Lời giải.* Rõ ràng $y$ chẵn.
- Nếu $x$ lẻ: đặt $d = (x, y)$, suy ra $d \mid 8$ và $d$ lẻ $\Rightarrow d = 1$. Viết lại $(x + 2)(x^2 - 2x + 4) = x^2 + y^2$. Cả hai trường hợp $x \equiv 1, 3 \pmod 4$ đều tạo ước nguyên tố $p = 4k + 3$ của vế trái, suy ra $p \mid x, y$, trái với $(x, y) = 1$.
- Nếu $x = 2u, y = 2v$: thu được $2u^3 - u^2 + 2 = v^2$. Dù $u$ chẵn hay lẻ, vế trái đều $\equiv 2$ hoặc $3 \pmod 4$, không thể bằng $v^2$.

**Bài toán 16.** Cho $p$ nguyên tố dạng $4k + 3$. Chứng minh không tồn tại tập $X$ gồm $p - 1$ số nguyên dương liên tiếp phân hoạch được thành hai tập con có tích các phần tử bằng nhau.

*Lời giải.* Nếu tồn tại, các phần tử $x + 1, \dots, x + p - 1$ đều không chia hết cho $p$ và tích của chúng là số chính phương $n^2$. Theo định lý Wilson, $(x + 1)\cdots(x + p - 1) \equiv (p - 1)! \equiv -1 \pmod p \Rightarrow p \mid (n^2 + 1)$, vô lý vì $p = 4k + 3$.

## Bài tập

1. Giải phương trình nghiệm nguyên dương $x^2 + y^2 = 2003(x + y)$.
2. Chứng minh $x^2 + 5 = y^3$ không có nghiệm nguyên.
3. Giải phương trình nghiệm nguyên dương $a^2 = b^c - 5$.
4. Chứng minh với mọi số nguyên tố $p$, $7p + 3^p - 4$ không thể là số chính phương.
5. Cho $T = \{(x, y) \mid x, y \in \mathbb{N},\; 0 \le 2x < y \le 100,\; 49 \mid (x^4 + y^4)\}$. Tính $|T|$.
6. Cho $p$ nguyên tố dạng $4k + 3$ và $x, y, z, t \in \mathbb{N}^*$ thỏa $x^{2p} + y^{2p} + z^{2p} = t^{2p}$. Chứng minh ít nhất một trong bốn số $x, y, z, t$ chia hết cho $p$.
7. Cho $p$ nguyên tố dạng $4k + 3$. Tìm tất cả $x, y \in \mathbb{N}^*$ sao cho $y^2 = x^3 - p^2 x$.
8. Cho $p$ nguyên tố, $n \in \mathbb{N}^*$. Chứng minh $x(x + 1) = p^{2n} y(y + 1)$ không có nghiệm nguyên dương.
9. Tìm tất cả nghiệm nguyên của $y^2 = x^3 + (x + 4)^2$.
10. Chứng minh nếu $c \in \mathbb{N}^*$ lẻ thì $x^2 - y^3 = (2c)^3 - 1$ không có nghiệm nguyên dương.
11. Cho $a_1 = 5$, $a_{n+1} = a_n^3 - 2a_n^2 + 2$ ($n \in \mathbb{N}^*$). Giả sử $p$ nguyên tố thỏa $p \equiv 3 \pmod 4$ và $p \mid (a_{2011} + 1)$. Chứng minh $p = 3$.
12. *(Titu Andreescu)* Chứng minh không tồn tại $n \in \mathbb{Z}$ để $n^7 + 7$ là số chính phương.
13. *(Balkan MO, 1998)* Giải phương trình nghiệm nguyên $x^5 - 4 = y^2$.
