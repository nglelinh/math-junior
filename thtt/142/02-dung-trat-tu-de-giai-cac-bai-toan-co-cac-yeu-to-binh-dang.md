---
layout: thtt_article
title: "Dùng trật tự để giải các bài toán có các yếu tố bình đẳng"
slug: "02-dung-trat-tu-de-giai-cac-bai-toan-co-cac-yeu-to-binh-dang"
section: "Phương pháp giải toán"
author: "Vũ Quang Sửu"
issue: 142
month: "3–4"
year: 1985
magazine_pages: "4–7"
lang: vi
permalink: /thtt/142/02-dung-trat-tu-de-giai-cac-bai-toan-co-cac-yeu-to-binh-dang/
---

Khi làm toán, chắc các bạn gặp không ít những bài toán mà các yếu tố tham gia trong đó bình đẳng với nhau, nghĩa là nếu ta trao đổi các yếu tố đó cho nhau thì không làm thay đổi bài toán. Chẳng hạn các bài toán: «Tìm tất cả các số nguyên tố $a, b, c$ sao cho $abc < ab + bc + ca$», hay là «Tìm các số nguyên dương $x, y, z$ sao cho $xyz = 9 + x + y + z$»... là những bài toán có tính chất vừa nêu.

Để giải những bài toán dạng như thế có thể có nhiều cách khác nhau, tùy thuộc vào từng bài cụ thể. Trong bài báo nhỏ này tôi muốn giới thiệu với các bạn một phương pháp giải các bài toán trên.

Ta biết rằng, nếu cho $n$ số thực $a_1, a_2, \dots, a_n$, thì bao giờ ta cũng có thể sắp chúng theo thứ tự tăng dần hoặc giảm dần. Cho nên nếu $a_1, a_2, \dots, a_n$ tham gia vào một bài toán bình đẳng với nhau, thì bao giờ ta cũng có thể giải bài toán với giả thiết $a_1 \le a_2 \le \dots \le a_n$ hoặc $a_1 \ge a_2 \ge \dots \ge a_n$.

Trước hết ta giải hai bài toán vừa nêu ở trên.

## Bài toán 1

**Đề bài.** *Tìm tất cả các số nguyên tố $a, b, c$ sao cho $abc < ab + bc + ca$.*

**Giải.** Vì các số $a, b, c$ bình đẳng với nhau nên không mất tính tổng quát ta giả thiết $a \le b \le c$.

Suy ra $ab + bc + ca \le 3bc$.

Nếu $a \ge 3 \implies 3bc \le abc \implies ab + bc + ca \le abc$, mâu thuẫn với bài ra. Vậy $a = 2$ (vì $a$ nguyên tố). Do đó:

$$2bc < 2b + bc + 2c \iff \frac{1}{c} + \frac{1}{b} > \frac{1}{2} \implies b < 4.$$

- $b = 2 \implies c$ nguyên tố bất kỳ.
- $b = 3 \implies c = 3$ hoặc $c = 5$.

Tóm lại nghiệm của bài toán là: $a = 2$, $b = 2$, $c = p$ nguyên tố và các hoán vị; hoặc $a = 2$, $b = 3$, $c = 3$; hoặc $a = 2$, $b = 3$, $c = 5$ và các hoán vị.

## Bài toán 2

**Đề bài.** *Tìm tất cả các số nguyên dương $x, y, z$ sao cho $xyz = 9 + x + y + z$.*

**Giải.** Do $x, y, z$ tham gia vào bài toán bình đẳng với nhau nên, không mất tính tổng quát ta giả thiết $x \ge y \ge z \ge 1$. Ta có các khả năng sau:

1. Cả ba số bằng $1$: không thỏa mãn phương trình.
2. $x > 1, y = z = 1 \implies x = 11 + x$: vô lý.
3. $x \ge y > 1, z = 1 \implies xy = 10 + x + y$ hay $11 = (x - 1)(y - 1)$. Vì $x - 1 \ge y - 1$ nên $x - 1 = 11$, $y - 1 = 1$ và $x = 12, y = 2, z = 1$.
4. $x \ge y \ge z > 1$.

Đặt $u = x - 2$, $v = y - 2$, $w = z - 2 \implies u \ge v \ge w \ge 0$ và ta có:

$$\begin{aligned}
15 + u + v + w &= (u + 2)(v + 2)(w + 2) \\
&= uvw + 2(uv + vw + wu) + 4(u + v + w) + 8.
\end{aligned}$$

Suy ra:

$$7 = uvw + 2(uv + vw + wu) + 3(u + v + w). \tag{*}$$

Nếu $w > 0$ thì vế phải của $(*)$ lớn hơn hoặc bằng $16$, nên đẳng thức $(*)$ không xảy ra. Nếu $w = 0 \implies 7 = 2uv + 3(u + v)$ và ta lại xét $2$ trường hợp:

- $v = 0 \implies 7 = 3u$: không thể xảy ra.
- $v > 0 \implies u \ge v \ge 1 \implies 2uv + 3(u + v) \ge 8$: vô lý.

Tóm lại nghiệm của phương trình là: $x = 12$, $y = 2$, $z = 1$ và các hoán vị.

## Bài toán 3

**Đề bài.** *Tìm $12$ số nguyên dương, sao cho tổng của chúng bằng tích của chúng.*

**Giải.** Gọi các số phải tìm là $x_1, x_2, \dots, x_{12}$. Rõ ràng $x_1, x_2, \dots, x_{12}$ bình đẳng với nhau nên ta giả thiết

$$x_1 \ge x_2 \ge \dots \ge x_{12} \ge 1. \tag{1}$$

Ta giải phương trình

$$x_1 x_2 \dots x_{12} = x_1 + x_2 + \dots + x_{12}. \tag{2}$$

Từ $(1) \implies x_1 x_2 \dots x_{12} \le 12 x_1$ hay

$$x_2 \dots x_{12} \le 12. \tag{3}$$

Vì $2^4 = 16 > 12$ nên từ $(3)$ ta thấy trong $11$ số $x_2, x_3, \dots, x_{12}$ không thể có hơn $3$ số lớn hơn $1$. Vậy trong $12$ số $x_1, x_2, \dots, x_{12}$ không thể có hơn $4$ số lớn hơn $1$. Do đó chỉ có thể xảy ra $5$ trường hợp:

1. $x_1 = x_2 = \dots = x_{12} = 1$: không thỏa mãn phương trình $(2)$.
2. $x_1 > x_2 = x_3 = \dots = x_{12} = 1$: từ $(2)$ suy ra $x_1 = 11 + x_1 \implies 11 = 0$ nên chúng không thể thỏa mãn $(2)$.
3. $x_1 \ge x_2 \ge x_3 = x_4 = \dots = x_{12} = 1$: suy ra $x_1 x_2 = 10 + x_1 + x_2 \iff (x_1 - 1)(x_2 - 1) = 11 = 11 \cdot 1$. Vì $x_1 - 1 \ge x_2 - 1 \implies x_1 - 1 = 11$, $x_2 - 1 = 1$. Từ đó suy ra $x_1 = 12$, $x_2 = 2$ và $x_3 = x_4 = \dots = x_{12} = 1$.
4. $x_1 \ge x_2 \ge x_3 > x_4 = \dots = x_{12} = 1$: từ $(2)$ suy ra $x_1 x_2 x_3 = 9 + x_1 + x_2 + x_3$. Theo bài toán $2$, ta có $x_1 = 12, x_2 = 2, x_3 = 1$: không thỏa mãn vì $x_3 > 1$.
5. $x_1 \ge x_2 \ge x_3 \ge x_4 > x_5 = \dots = x_{12} = 1$: từ $(2)$ suy ra

$$x_1 x_2 x_3 x_4 = 8 + x_1 + x_2 + x_3 + x_4. \tag{4}$$

Đặt $y_1 = x_1 - 2$, $y_2 = x_2 - 2$, $y_3 = x_3 - 2$, $y_4 = x_4 - 2$, suy ra $y_i \ge 0\;\forall i = 1, 2, 3, 4$ và ta có $(4)$ tương đương với

$$\begin{aligned}
16 + y_1 + y_2 + y_3 + y_4 &= (y_1 + 2)(y_2 + 2)(y_3 + 2)(y_4 + 2) \\
&= 16 + 8(y_1 + y_2 + y_3 + y_4) + \dots
\end{aligned}$$

hay

$$0 = 7(y_1 + y_2 + y_3 + y_4) + \dots$$

Suy ra $y_1 = y_2 = y_3 = y_4 = 0 \implies x_1 = x_2 = x_3 = x_4 = 2$.

Tóm lại các số cần tìm là:

$$x_1 = 12,\; x_2 = 2,\; x_3 = x_4 = x_5 = \dots = x_{12} = 1$$

hoặc

$$x_1 = x_2 = x_3 = x_4 = 2;\; x_5 = x_6 = \dots = x_{12} = 1.$$

## Bài toán 4

**Đề bài.** *Cho $a_1, a_2, a_3, a_4$ là $4$ số thực đôi một khác nhau. Giải hệ phương trình sau:*

$$\left\{\begin{aligned}
|a_1 - a_2| x_2 + |a_1 - a_3| x_3 + |a_1 - a_4| x_4 &= 1 \\
|a_2 - a_1| x_1 + |a_2 - a_3| x_3 + |a_2 - a_4| x_4 &= 1 \\
|a_3 - a_1| x_1 + |a_3 - a_2| x_2 + |a_3 - a_4| x_4 &= 1 \\
|a_4 - a_1| x_1 + |a_4 - a_2| x_2 + |a_4 - a_3| x_3 &= 1
\end{aligned}\right. \tag{1}$$

**Giải.** Ta thấy rằng $4$ số đôi một khác nhau $a_1, a_2, a_3, a_4$ tham gia vào bài toán bình đẳng với nhau, nên không mất tính tổng quát, ta giả thiết

$$a_1 > a_2 > a_3 > a_4.$$

Khi đó hệ $(1)$ tương đương với:

$$\left\{\begin{aligned}
(a_1 - a_2) x_2 + (a_1 - a_3) x_3 + (a_1 - a_4) x_4 &= 1 \quad (a) \\
(a_1 - a_2) x_1 + (a_2 - a_3) x_3 + (a_2 - a_4) x_4 &= 1 \quad (b) \\
(a_1 - a_3) x_1 + (a_2 - a_3) x_2 + (a_3 - a_4) x_4 &= 1 \quad (c) \\
(a_1 - a_4) x_1 + (a_2 - a_4) x_2 + (a_3 - a_4) x_3 &= 1 \quad (d)
\end{aligned}\right. \tag{2}$$

Từ hệ $(2)$, thực hiện các phép tính $(a) - (b)$; $(b) - (c)$; $(c) - (d)$ ta được hệ tương đương:

$$\begin{aligned}
&\left\{\begin{aligned}
(a_1 - a_2)(-x_1 + x_2 + x_3 + x_4) &= 0 \\
(a_2 - a_3)(-x_1 - x_2 + x_3 + x_4) &= 0 \\
(a_3 - a_4)(-x_1 - x_2 - x_3 + x_4) &= 0 \\
(a_1 - a_4) x_1 + (a_2 - a_4) x_2 + (a_3 - a_4) x_3 &= 1
\end{aligned}\right. \\
\iff &\left\{\begin{aligned}
-x_1 + x_2 + x_3 + x_4 &= 0 \quad (a') \\
-x_1 - x_2 + x_3 + x_4 &= 0 \quad (b') \\
-x_1 - x_2 - x_3 + x_4 &= 0 \quad (c') \\
(a_1 - a_4) x_1 + (a_2 - a_4) x_2 + (a_3 - a_4) x_3 &= 1 \quad (d')
\end{aligned}\right.
\end{aligned}$$

Lấy $(a') + (c')$ được $x_1 = x_4$; $(a') + (b')$ được $x_1 = x_3 + x_4$ suy ra $x_3 = 0$; $(b') + (c')$ được $x_1 + x_2 = x_4$ suy ra $x_2 = 0$.

Thay $x_2 = x_3 = 0$ vào phương trình $(d')$ suy ra $x_1 = x_4 = 1/(a_1 - a_4)$.

Vậy với $a_1 > a_2 > a_3 > a_4$ thì nghiệm của hệ là:

$$x_2 = x_3 = 0, \qquad x_1 = x_4 = \frac{1}{a_1 - a_4}.$$

Chú ý rằng nếu $a_1, a_2, a_3, a_4$ có một thứ tự khác thì nghiệm cũng có một thứ tự tương ứng. Chẳng hạn nếu $a_2 > a_4 > a_1 > a_3$ thì: $x_1 = x_4 = 0$ và $x_2 = x_3 = 1/(a_2 - a_3)$.

Trên đây, ta đã xét một số bài toán về giải phương trình. Bây giờ ta xét một số bài toán loại khác.

## Bài toán 5

**Đề bài.** *Các số dương $a, b, c$ thỏa mãn điều kiện gì, để với mọi số tự nhiên $n$, các số $a^n, b^n, c^n$ là độ dài các cạnh của một tam giác?*

**Giải.** Không mất tính tổng quát, ta giả thiết rằng $a \ge b \ge c > 0$.

1. Nếu $a > b \ge c > 0$ thì $1 > b/a \ge c/a$. Vì các số $b/a, c/a$ đều nhỏ hơn $1$ nên tồn tại số tự nhiên $n$ đủ lớn sao cho $(b/a)^n + (c/a)^n < 1$, khi đó $b^n + c^n < a^n$ nên với $n$ đó, $a^n, b^n, c^n$ không phải là $3$ cạnh của một tam giác.
2. Nếu $a = b \ge c > 0$ thì $a^n = b^n \ge c^n > 0$ với mọi $n$ số tự nhiên và rõ ràng chúng là độ dài $3$ cạnh của một tam giác.

Vì vậy điều kiện cần tìm của $a, b, c$ là hai số lớn nhất phải bằng nhau.

## Bài toán 6

**Đề bài.** *Chứng minh rằng trong $7$ đoạn thẳng, mỗi đoạn có độ dài $l$ tùy ý, với $1 \le l < 13$, có thể chọn ra $3$ đoạn để làm $3$ cạnh của một tam giác. Chứng tỏ rằng bài toán không đúng nếu chỉ dùng $6$ đoạn thẳng.*

**Giải.** Dễ chứng minh tính chất sau đây: nếu các số dương $a, b, c$ thỏa mãn $a \ge b \ge c$ thì chúng là độ dài $3$ cạnh của tam giác khi và chỉ khi $a < b + c$.

Ta áp dụng tính chất trên để giải bài toán 6. Giả sử $7$ đoạn đã cho có độ dài tương ứng là $l_1, l_2, \dots, l_7$. Không mất tính tổng quát ta giả thiết

$$1 \le l_1 \le l_2 \le \dots \le l_7 < 13.$$

Nếu không chọn ra được $3$ đoạn nào làm $3$ cạnh của một tam giác thì:

$$\begin{aligned}
l_3 &\ge l_1 + l_2 \ge 1 + 1 = 2; & l_4 &\ge l_2 + l_3 \ge 1 + 2 = 3; \\
l_5 &\ge l_3 + l_4 \ge 2 + 3 = 5; & l_6 &\ge l_4 + l_5 \ge 3 + 5 = 8; \\
l_7 &\ge l_5 + l_6 \ge 5 + 8 = 13.
\end{aligned}$$

Điều này mâu thuẫn với giả thiết $l_7 < 13$.

Nếu chỉ dùng $6$ đoạn thẳng thì bài toán không đúng, ví dụ lấy $6$ đoạn có độ dài tương ứng là $l_1 = 1, l_2 = 1, l_3 = 2, l_4 = 3, l_5 = 5, l_6 = 8$.

## Bài toán 7

**Đề bài.** *Biết rằng $a_1^2 + a_2^2 + a_3^2 + a_4^2 + a_5^2 = 1$. Chứng minh rằng, giá trị nhỏ nhất của $(a_i - a_j)^2$ ($1 \le i \ne j \le 5$) không thể vượt quá $1/10$.*

**Giải.** Không mất tính tổng quát, ta giả thiết rằng $a_1 \le a_2 \le \dots \le a_5$.

Ta ký hiệu $\displaystyle \min_{1 \le i \ne j \le 5} |a_i - a_j| = x$, rõ ràng khi đó $\displaystyle \min_{1 \le i \ne j \le 5} (a_i - a_j)^2 = x^2$.

Ta suy ra $a_{i+1} - a_i \ge x > 0$ (vì nếu $x = 0$ thì bài toán hiển nhiên đúng) với $i = 1, 2, 3, 4$.

Ta có $(a_j - a_i) = (a_j - a_{j-1}) + (a_{j-1} - a_{j-2}) + \dots + (a_{i+1} - a_i) \ge (j - i)x$ với $j > i$, từ đó suy ra

$$(a_j - a_i)^2 \ge (j - i)^2 x^2.$$

Lấy tổng cả hai vế theo $i, j$ ta có

$$\sum_{1 \le i < j \le 5} (j - i)^2 x^2 \le \sum_{1 \le i < j \le 5} (a_j - a_i)^2.$$

Nhưng

$$\sum_{1 \le i < j \le 5} (j - i)^2 x^2 = x^2 \sum_{1 \le i < j \le 5} (j - i)^2 = 50 x^2$$

và

$$\sum_{1 \le i < j \le 5} (a_j - a_i)^2 = 5 \sum_{i=1}^5 a_i^2 - \left(\sum_{i=1}^5 a_i\right)^2 = 5 - \left(\sum_{i=1}^5 a_i\right)^2 \le 5.$$

Vậy $50 x^2 \le 5$. Suy ra $x^2 \le 1/10$ (đpcm).

## Bài toán 8

**Đề bài.** *Cho $4$ số thực khác nhau $a, b, c, d$. Biểu thức $n(x, y, z, t) = (x - y)^2 + (y - z)^2 + (z - t)^2 + (t - x)^2$ có thể nhận bao nhiêu giá trị khác nhau, nếu các biến số $x, y, z, t$ biến thiên và là hoán vị của các số $a, b, c, d$? Với giá trị nào của $x, y, z, t$ thì $n$ nhận giá trị lớn nhất, nhỏ nhất?*

**Giải.** Các số $a, b, c, d$ ở đây có vai trò bình đẳng nên ta giả thiết $a < b < c < d$.

Xét $n(x, y, z, t) + (x - z)^2 + (y - t)^2 = (x - y)^2 + (y - z)^2 + (z - t)^2 + (t - x)^2 + (x - z)^2 + (y - t)^2$, biểu thức này bình đẳng đối với $x, y, z, t$ nên nó là hằng số và bằng tổng bình phương tất cả các hiệu trong $4$ số $a, b, c, d$. Cho nên $n(x, y, z, t) + (x - z)^2 + (y - t)^2 = k$ (không đổi), hay

$$n(x, y, z, t) + (x^2 + y^2 + z^2 + t^2) - 2(xz + yt) = k.$$

Mà $x^2 + y^2 + z^2 + t^2 = a^2 + b^2 + c^2 + d^2$ nên giá trị của $n(x, y, z, t)$ phụ thuộc vào giá trị của $xz + yt$. Giá trị $V = xz + yt$ phụ thuộc vào sự phân chia thành các cặp của $4$ số $a, b, c, d$. Rõ ràng chỉ có $3$ cách sau:

$$V_1 = ab + cd, \qquad V_2 = ac + bd, \qquad V_3 = ad + bc.$$

Ta có:

$$\begin{aligned}
V_1 - V_2 &= ab + cd - ac - bd = (b - c)(a - d) > 0, \\
V_2 - V_3 &= ac + bd - ad - bc = (a - b)(c - d) > 0.
\end{aligned}$$

Vậy $V_1 > V_2 > V_3$.

Cho nên $n(x, y, z, t)$ chỉ nhận $3$ giá trị khác nhau.

$n(x, y, z, t)$ nhận giá trị lớn nhất khi $V = xz + yt$ nhận giá trị lớn nhất, mà $V$ lớn nhất là $V_1 = ab + cd$.

Khi đó:

- $x = a,\; z = b,\; y = c,\; t = d$;
- hoặc $x = c,\; z = d,\; y = a,\; t = b$;
- hoặc $x = a,\; z = b,\; y = d,\; t = c$;
- hoặc $x = d,\; z = c,\; y = a,\; t = b$;
- hoặc $x = b,\; z = a,\; y = c,\; t = d$;
- hoặc $x = c,\; z = d,\; y = b,\; t = a$;
- hoặc $x = b,\; z = a,\; y = d,\; t = c$;
- hoặc $x = d,\; z = c,\; y = b,\; t = a$.

Tóm lại có $8$ hoán vị khác nhau làm cho $n(x, y, z, t)$ đạt giá trị lớn nhất. Với giá trị nhỏ nhất xét tương tự.

## Một số bài toán tự luyện

Cuối cùng xin gửi tới các bạn một số bài toán sau đây:

**9.** a) Tìm các số nguyên dương $x, y, z$ sao cho $x + y + z = xyz$.

b) Tìm các số nguyên dương $x, y, z, t$ sao cho $x + y + z + t = xyzt$.

**10.** Ba số dương $x_1, x_2, x_3$ thỏa mãn $x_1 x_2 x_3 > 1$ và $x_1 + x_2 + x_3 < \frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3}$. Chứng minh rằng:

a) $x_i \ne 1$ với mọi $i = 1, 2, 3$.

b) Trong $3$ số $x_1, x_2, x_3$ có đúng $1$ số bé hơn $1$.

**11.** a) Với giá trị nguyên nào của $k$ thì tồn tại các số nguyên dương $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = kxyz$.

b) Tìm trong $1000$ số đầu tiên tất cả các bộ ba số sao cho tổng các bình phương của chúng chia hết cho tích của chúng.

**12.** Chứng minh rằng, từ $25$ số dương khác nhau có thể chọn ra hai số, sao cho các số còn lại không thể bằng tổng hoặc hiệu của hai số vừa chọn.

**13.** Chứng minh bất đẳng thức sau:

$$(a_1 - a_2)(a_1 - a_3)\dots(a_1 - a_5) + (a_2 - a_1)(a_2 - a_3)\dots(a_2 - a_5) + \dots + (a_5 - a_1)(a_5 - a_2)\dots(a_5 - a_4) \ge 0.$$

Trong đó $a_1, a_2, \dots, a_5$ là các số thực bất kỳ.
