---
layout: thtt_article
title: "Cách giải một dạng phương trình hàm đa thức đặc biệt"
slug: "07-phuong-trinh-ham-da-thuc-dac-biet"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 524
month: 2
year: 2021
magazine_pages: "32–36"
pages: "32–36"
lang: vi
permalink: /thtt/524/07-phuong-trinh-ham-da-thuc-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Đa thức đóng vai trò rất quan trọng trong toán học và bài toán đa thức thường xuất hiện trong các cuộc thi Olympic. Bài báo này sẽ nói về một phương trình hàm đa thức đặc biệt, có dạng như sau:

**Bài toán.** *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn*
$$F(x)P(x) = G(x)P(ax + b),\quad \deg F = \deg G \quad (*).$$

Để giải bài toán trên, ta làm như sau: Biến đổi phương trình $(*)$ về dạng
$$Q(ax + b) = k Q(x),\ \forall x \in \mathbb{R} \quad (**),\quad \text{với } P(x) = R(x)Q(x).$$

- Nếu $k = 1$ thì $Q(x) = c,\ \forall x \in \mathbb{R} \Rightarrow P(x) = c R(x),\ \forall x \in \mathbb{R}$.
- Nếu $k \ne 1;\ a = 1$ thì $Q(x) = 0,\ \forall x \in \mathbb{R} \Rightarrow P(x) = 0,\ \forall x \in \mathbb{R}$.
- Nếu $k \ne 1;\ a \ne 1$ thì ta làm tiếp tục như sau: Thay $x$ bởi $x + \dfrac{b}{1 - a}\ (b \ne 0)$ và đặt $T(x) = Q\left(x + \dfrac{b}{1 - a}\right)$ thì ta được phương trình:
$$T(ax) = k T(x),\ \forall x \in \mathbb{R} \quad (***).$$
Giả sử $T(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0\ (a_n \ne 0)$. So sánh hệ số tương ứng của $(***)$ suy ra $n$ và các $a_i,\ i = 0, 1, \dots, n - 1$. Từ đó tìm được $T(x) \Rightarrow Q(x) \Rightarrow P(x)$.

Để minh họa cho phương pháp, xin mời bạn đọc cùng theo dõi qua các thí dụ sau đây.

**Thí dụ 1** *(New York 1976).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn*
$$(x - 1)P(x + 1) = (x + 2)P(x),\ \forall x \in \mathbb{R} \quad (1).$$

**Lời giải.**
- Cho $x = 1$, từ $(1) \Rightarrow 0\cdot P(2) = 3\cdot P(1) \Rightarrow P(1) = 0$.
- Cho $x = 0$, từ $(1) \Rightarrow -P(1) = 2\cdot P(0) \Rightarrow P(0) = 0$.
- Cho $x = -2$, từ $(1) \Rightarrow -3\cdot P(-1) = 0 \Rightarrow P(-1) = 0$.

Vậy $P(x) = x(x - 1)(x + 1)Q(x)$ với $Q(x) \in \mathbb{R}[x]$. Thay vào phương trình $(1)$ ta được:
$$(x - 1)(x + 1)x(x + 2)Q(x + 1) = (x + 2)x(x - 1)(x + 1)Q(x),\ \forall x \in \mathbb{R}$$
$$\Rightarrow Q(x + 1) = Q(x),\ \forall x \ne 0; \pm 1; -2 \Rightarrow Q(x + 1) = Q(x),\ \forall x \in \mathbb{R} \Rightarrow Q(x) = c,\ \forall x \in \mathbb{R}.$$

Suy ra $P(x) = c(x - 1)(x)(x + 1) = c(x^3 - x)$, $c$ là hằng số. Thử lại thoả mãn.

**Thí dụ 2** *(VMC 2000).* *Cho $a, b \in \mathbb{R}$. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn*
$$x P(x - a) = (x - b)P(x),\ \forall x \in \mathbb{R} \quad (2).$$

**Lời giải.**
- Với $a = 0, b = 0$ thì $P(x)$ tuỳ ý.
- Với $a = 0, b \ne 0$ thì $P(x) = 0,\ \forall x \in \mathbb{R}$.
- Với $a \ne 0, b = 0$ thì $P(x) = c,\ \forall x \in \mathbb{R}$.
- Với $a \ne 0, b \ne 0$ thì xảy ra hai trường hợp:
  - Nếu $\dfrac{b}{a} \notin \mathbb{N}$ thì khi thay $x = b$ vào phương trình ta có $x = b - a$ là nghiệm. Tương tự khi thay $x = b - a$ thì sẽ có $x = b - 2a$ là nghiệm... Suy ra $P(x) = 0,\ \forall x \in \mathbb{R}$.
  - Nếu $\dfrac{b}{a} = n \in \mathbb{N}$ thì $P(x)$ có $x = 0,\ x = a,\ x = 2a, \dots,\ x = (n - 1)a$ là nghiệm, suy ra
  $$P(x) = x(x - a)(x - 2a)\cdots[x - (n - 1)a]Q(x).$$
  Thay vào phương trình $(2)$ ta được: $Q(x - a) = Q(x),\ \forall x \in \mathbb{R} \Rightarrow Q(x) = c,\ \forall x \in \mathbb{R}$.
  Vậy $P(x) = c x(x - a)(x - 2a)\cdots[x - (n - 1)a],\ \forall x \in \mathbb{R}$. Thử lại thoả mãn.

**Thí dụ 3** *(IberoAmerican 2014).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho $P(2014) = 1$ và*
$$x P(x - c) = (x - 2014)P(x),\ \forall x \in \mathbb{R};\ c \in \mathbb{Z} \quad (3).$$

**Lời giải.** Theo thí dụ 2 thì xảy ra các trường hợp sau:
- Nếu $c = 0$ thì $P(x) = 0,\ \forall x \in \mathbb{R}$, trường hợp này loại do $P(2014) = 1$.
- Nếu $\dfrac{2014}{c} \notin \mathbb{N}$ thì $P(x) = 0,\ \forall x \in \mathbb{R}$, trường hợp này loại do $P(2014) = 1$.
- Nếu $\dfrac{2014}{c} = n \in \mathbb{N}$ thì $P(x) = k x(x - c)(x - 2c)\cdots[x - (n - 1)c]$.
  Với $P(2014) = 1 \Rightarrow k\cdot nc(nc - c)(nc - 2c)\cdots[nc - (n - 1)c] = 1$.
  Suy ra $k\cdot c^n\cdot (n!) = 1 \Rightarrow k = \dfrac{1}{c^n\cdot (n!)}$. Vậy
  $$P(x) = \frac{1}{c^n\cdot (n!)} x(x - c)(x - 2c)\cdots[x - (n - 1)c],\ \forall x \in \mathbb{R}.$$
  Thử lại thoả mãn.

**Thí dụ 4** *(Greece 2014).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn*
$$(x^2 - 6x + 8)P(x) = (x^2 + 2x)P(x - 2),\ \forall x \in \mathbb{R} \quad (4).$$

**Lời giải.** Viết lại phương trình: $(x - 4)(x - 2)P(x) = x(x + 2)P(x - 2),\ \forall x \in \mathbb{R}\ (4')$.
- Cho $x = 0$, $(4') \Rightarrow P(0) = 0$.
- Cho $x = -2$, $(4') \Rightarrow P(-2) = 0$.
- Cho $x = 4$, $(4') \Rightarrow P(2) = 0$.

Suy ra $P(x) = (x - 2)x(x + 2)Q(x)$. Thay vào phương trình $(4')$ ta được:
$$(x - 4)(x - 2)^2 x(x + 2)Q(x) = x^2(x + 2)(x - 4)(x - 2)Q(x - 2),\ \forall x \in \mathbb{R}$$
$$\Rightarrow (x - 2)Q(x) = x Q(x - 2),\ \forall x \ne 0; \pm 2; 4 \Rightarrow (x - 2)Q(x) = x Q(x - 2),\ \forall x \in \mathbb{R} \quad (4'').$$

Cho $x = 0$, $(4'') \Rightarrow Q(0) = 0 \Rightarrow Q(x) = x R(x)$. Thay vào $(4'')$, ta được:
$$(x - 2)x R(x) = x(x - 2)R(x - 2),\ \forall x \in \mathbb{R} \Rightarrow R(x) = R(x - 2) = c,\ \forall x \in \mathbb{R}.$$

Do đó $P(x) = c x^2(x^2 - 4) = c(x^4 - 4x^2)$. Thử lại thoả mãn.

**Thí dụ 5** *(Vietnam 2003).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho*
$$(x^3 + 3x^2 + 3x + 2)P(x - 1) = (x^3 - 3x^2 + 3x - 2)P(x),\ \forall x \in \mathbb{R} \quad (5).$$

**Lời giải.** Phương trình đã cho được viết lại như sau:
$$(x + 2)(x^2 + x + 1)P(x - 1) = (x - 2)(x^2 - x + 1)P(x),\ \forall x \in \mathbb{R} \quad (5').$$

- Cho $x = -2$, $(5') \Rightarrow P(-2) = 0$.
- Cho $x = 2$, $(5') \Rightarrow P(1) = 0$.
- Cho $x = -1$, $(5') \Rightarrow P(-1) = 0$.
- Cho $x = 1$, $(5') \Rightarrow P(0) = 0$.

Suy ra $P(x) = (x - 1)x(x + 1)(x + 2)Q(x),\ \forall x \in \mathbb{R}$. Thay vào $(5')$, ta được:
$$(x^2 + x + 1)Q(x - 1) = (x^2 - x + 1)Q(x),\ \forall x \ne 0; \pm 1; \pm 2 \Rightarrow (x^2 + x + 1)Q(x - 1) = (x^2 - x + 1)Q(x),\ \forall x \in \mathbb{R}.$$

Do $(x^2 + x + 1, x^2 - x + 1) = 1$ nên $Q(x) = (x^2 + x + 1)R(x),\ \forall x \in \mathbb{R} \Rightarrow Q(x - 1) = (x^2 - x + 1)R(x - 1) \Rightarrow R(x - 1) = R(x),\ \forall x \in \mathbb{R} \Rightarrow R(x) = c$.

Do đó: $P(x) = c(x - 1)x(x + 1)(x + 2)(x^2 + x + 1),\ \forall x \in \mathbb{R}$. Thử lại thoả mãn.

**Thí dụ 6.** *Cho $k \in \mathbb{N}^*$. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho*
$$(x - 2001)^k P(x) = (x - 2002)^k P(x + 1),\ \forall x \in \mathbb{R} \quad (6).$$

**Lời giải.** Từ phương trình suy ra $x = 2002$ là nghiệm bội bậc $\ge k$ của $P(x)$, do đó $P(x) = (x - 2002)^k Q(x),\ \forall x \in \mathbb{R}$. Thay vào phương trình $(6)$, ta được:
$$(x - 2001)^k \cdot (x - 2002)^k Q(x) = (x - 2002)^k \cdot (x - 2001)^k Q(x + 1),\ \forall x \in \mathbb{R}$$
$$\Rightarrow Q(x) = Q(x + 1),\ \forall x \ne 2001, 2002 \Rightarrow Q(x) = Q(x + 1),\ \forall x \in \mathbb{R} \Rightarrow Q(x) = c,\ \forall x \in \mathbb{R}.$$

Do đó $P(x) = c(x - 2002)^k,\ \forall x \in \mathbb{R}$. Thử lại thoả mãn phương trình đã cho.

**Thí dụ 7** *(Canada 2013).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho $(x + 1)P(x - 1) - (x - 1)P(x)$ là một đa thức hằng $(7)$.*

**Lời giải.** Phương trình đã cho tương đương với $(x + 1)P(x - 1) - (x - 1)P(x) = k,\ \forall x \in \mathbb{R}$
$$\Leftrightarrow (x + 1)\left[P(x - 1) - \frac{k}{2}\right] = (x - 1)\left[P(x) - \frac{k}{2}\right],\ \forall x \in \mathbb{R}.$$

Đặt $Q(x) = P(x) - \dfrac{k}{2}$, ta có: $(x + 1)Q(x - 1) = (x - 1)Q(x),\ \forall x \in \mathbb{R}\ (7')$.
- Cho $x = 1$, $(7') \Rightarrow Q(0) = 0$.
- Cho $x = -1$, $(7') \Rightarrow Q(-1) = 0$.

Suy ra $Q(x) = x(x + 1)R(x)$. Thay vào phương trình $(7')$, ta được:
$$(x + 1)(x - 1)x R(x - 1) = (x - 1)x(x + 1)R(x),\ \forall x \in \mathbb{R} \Rightarrow R(x - 1) = R(x),\ \forall x \ne 0; \pm 1 \Rightarrow R(x) = c,\ \forall x \in \mathbb{R}.$$

Do đó $Q(x) = c x(x + 1) \Rightarrow P(x) = c x(x + 1) + \dfrac{k}{2},\ \forall x \in \mathbb{R}$. Thử lại thoả mãn phương trình.

**Thí dụ 8.** *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho*
$$(x^2 - x)P(x + 2) - (x^2 + 5x + 6)P(x) = 4(x^2 + 2x),\ \forall x \in \mathbb{R} \quad (8).$$

**Lời giải.** Phương trình đã cho viết lại như sau:
$$(x^2 - x)[P(x + 2) + x + 2] = (x^2 + 5x + 6)[P(x) + x],\ \forall x \in \mathbb{R}.$$

Đặt $Q(x) = P(x) + x$, ta có $x(x - 1)Q(x + 2) = (x + 2)(x + 3)Q(x),\ \forall x \in \mathbb{R}$.

Giải tương tự như các thí dụ trên ta được $Q(x) = c(x - 1)x(x + 1) = c(x^3 - x),\ \forall x \in \mathbb{R} \Rightarrow P(x) = c x^3 - (c + 1)x,\ \forall x \in \mathbb{R}$. Thử lại thoả mãn.

**Thí dụ 9** *(CentroAmerican 2008).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho*
$$(x + 10)P(2x) = (8x - 32)P(x + 6),\ \forall x \in \mathbb{R} \quad (9) \quad \text{và } P(1) = 210.$$

**Lời giải.** Giả sử $P(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0\ (a_n \ne 0)$ thì $P(2x) = a_n 2^n x^n + a_{n-1} 2^{n-1} x^{n-1} + \dots + a_0$, $P(x + 6) = a_n x^n + \dots$.

So sánh hệ số của $x^{n+1}$ trong hai vế của phương trình $(9)$, ta được $a_n 2^n = 8a_n \Rightarrow n = 3$.
- Cho $x = -10$, $(9) \Rightarrow P(-4) = 0$.
- Cho $x = -2$, $(9) \Rightarrow -48 P(4) = 8 P(-4) = 0 \Rightarrow P(4) = 0$.
- Cho $x = 4$, $(9) \Rightarrow 14 P(8) = 0\cdot P(10) = 0 \Rightarrow P(8) = 0$.

Vậy $P(x) = a(x - 4)(x + 4)(x - 8),\ a \in \mathbb{R}$. Do $P(1) = 210 \Rightarrow a = 2$. Do đó $P(x) = 2(x - 8)(x^2 - 16),\ \forall x \in \mathbb{R}$. Thử lại thoả mãn.

*Nhận xét.* Thay $x$ bởi $x - 6$ thì $(9)$ trở thành $(x + 4)P(2x - 12) = (8x - 80)P(x),\ \forall x \in \mathbb{R}$. Suy ra $P(x) = (x + 4)(x - 8)Q(x)$ và $(x - 4)Q(2x - 12) = 2(x - 8)Q(x)$. Đặt $Q(x) = (x - 4)R(x)$, suy ra $R(x) = c \Rightarrow Q(x) = c(x - 4) \Rightarrow P(x) = c(x - 8)(x^2 - 16)$.

**Thí dụ 10** *(KHTN 2014).* *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ sao cho*
$$(x - 2)P(3x + 2) = 3^{2015} x P(x) + 3^{2016} x - 3x + 6,\ \forall x \in \mathbb{R} \quad (10).$$

**Lời giải.** Xét $P(x) = c$ thì $P(x) = -3$.

Xét $P(x)$ không là hằng số. Phương trình đã cho tương đương với:
$$(x - 2)[P(3x + 2) + 3] = 3^{2015} x [P(x) + 3],\ \forall x \in \mathbb{R}.$$

Đặt $Q(x) = P(x) + 3$ thì ta được $(x - 2)Q(3x + 2) = 3^{2015} x Q(x),\ \forall x \in \mathbb{R}$.

Cho $x = 2 \Rightarrow Q(2) = 0$. Đặt $Q(x) = (x - 2)R(x)$, ta được:
$$R(3x + 2) = 3^{2014} R(x),\ \forall x \in \mathbb{R} \Leftrightarrow R(3x - 1) = 3^{2014} R(x - 1),\ \forall x \in \mathbb{R}.$$

Lại đặt $S(x) = R(x - 1)$ thì ta có: $S(3x) = 3^{2014} S(x),\ \forall x \in \mathbb{R}\ (10')$.

Giả sử $S(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0\ (a_n \ne 0)$, thay vào phương trình $(10')$ và so sánh hệ số của $x^n$ có: $3^n a_n = 3^{2014} a_n \Rightarrow n = 2014$. Tiếp tục so sánh hệ số của $x^i,\ i = 0, 1, \dots, 2013$ ta được $3^i a_i = 3^{2014} a_i \Rightarrow a_i = 0,\ i = 0, 1, \dots, 2013$.

Vậy $S(x) = c x^{2014},\ \forall x \in \mathbb{R}\ (c \ne 0)$, từ đó suy ra:
$$R(x) = c(x + 1)^{2014} \Rightarrow Q(x) = (x - 2)c(x + 1)^{2014} \Rightarrow P(x) = c(x - 2)(x + 1)^{2014} - 3,\ \forall x \in \mathbb{R}\ (c \ne 0).$$

Tóm lại $P(x) = c(x - 2)(x + 1)^{2014} - 3,\ \forall x \in \mathbb{R}$. Thử lại thoả mãn phương trình đã cho.

*Nhận xét.* Qua các thí dụ trên bạn đọc có thể tự sáng tác các phương trình hàm đa thức dạng này theo mong muốn của mình để phục vụ công tác bồi dưỡng học sinh giỏi có hiệu quả, chẳng hạn xuất phát từ $Q(x + 1) = Q(x),\ \forall x \in \mathbb{R} \Rightarrow Q(x) = c$, ta suy ra $x(x - 2)Q(x + 1) = x(x - 2)Q(x)\ (*)$. Đặt $P(x) = x(x - 2)Q(x) \Rightarrow P(x + 1) = (x + 1)(x - 1)Q(x + 1)$. Do đó $(*) \Rightarrow (x^2 - 2x)P(x + 1) = (x^2 - 1)P(x)$. Bằng cách đặt $R(x) = P(x) - x$ ta có bài toán mới: tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(x^2 - 2x)P(x + 1) - (x^2 - 1)P(x) = x^2 + x,\ \forall x \in \mathbb{R}$.

## Bài tập

1. *(Baltic Way 2010)* Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(x - 2010)P(x + 67) = x P(x),\ \forall x \in \mathbb{Z}$.
2. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $x P(x - 1) = (x - 15)P(x),\ \forall x \in \mathbb{R}$.
3. *(Croatian 1994)* Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $x P(x - n) = (x - 1)P(x),\ \forall x \in \mathbb{R}$ với $n \in \mathbb{N}$.
4. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $x P(x - 1) = (x - 2014)P(x) - 2014,\ \forall x \in \mathbb{R}$.
5. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(x + 4)P(x) + 2x = x P(x + 2),\ \forall x \in \mathbb{R}$.
6. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $x P(x) + P(1 - x) = 2x^2 - x + 3,\ \forall x \in \mathbb{R}$.
7. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(x - 1)^2 P(x) = (x - 3)^2 P(x + 2),\ \forall x \in \mathbb{R}$.
8. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $x(x - 1)^2 P(x) = (x + 1)^3 P(x - 1),\ \forall x \in \mathbb{R}$.
9. *(Irish 1997)* Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(x - 16)P(2x) = 16(x - 1)P(x),\ \forall x \in \mathbb{R}$.
10. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(4x^2 + 4x + 2)(4x^2 - 2x)P(x) = (x^2 + 1)(x^2 - 3x + 2)P(2x + 1),\ \forall x \in \mathbb{R}$.
11. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thoả mãn $(4x^2 + 6x)P(x) - (x^2 + x - 2)P(2x + 1) = 2x^3 + 3x^2 + 3x + 2,\ \forall x \in \mathbb{R}$.
12. Chứng minh rằng với mọi số tự nhiên $k$ tồn tại duy nhất đa thức $P_k(x) \in \mathbb{R}[x]$ bậc $k + 1$ sao cho $P_k(0) = 0$ và $P_k(x + 1) - P_k(x) = x^k,\ \forall x \in \mathbb{R}$.
13. *(Bulgaria 2004)* Tìm tất cả các cặp đa thức $P(x), Q(x) \in \mathbb{R}[x]$ không phải đa thức hằng thoả mãn $P(x)Q(x + 1) = P(x + 2004)Q(x),\ \forall x \in \mathbb{R}$.
14. *(Putnam 2010)* Tìm tất cả các cặp đa thức $P(x), Q(x) \in \mathbb{R}[x]$ sao cho $P(x)Q(x + 1) - P(x + 1)Q(x) = 1,\ \forall x \in \mathbb{R}$.

*(Cuối trang 36 có bài thơ họa "Mừng Xuân Tân Sửu nhớ cảnh đồng quê" của tác giả Đào Tam ở số 523: "Đón Xuân Tân Sửu mẹ khuyên con" — Nguyễn Hữu Dự, Đại Đồng, Quỳnh Liên, Hoàng Mai, Nghệ An.)*
