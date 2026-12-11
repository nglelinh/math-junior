---
layout: thtt_article
title: "Suy nghĩ về một bài toán hàm số"
slug: "07-suy-nghi-ve-mot-bai-toan-ham-so"
section: "Học sinh tìm tòi"
author: "Lê Quang Nẫm (Lớp 11 CT, PT Năng Khiếu, ĐH Quốc gia TP. Hồ Chí Minh)"
issue: 234
month: "12"
year: 1996
magazine_pages: "16, Bìa 3"
pages: "16, Bìa 3"
lang: vi
permalink: /thtt/234/07-suy-nghi-ve-mot-bai-toan-ham-so/
---

Trong quyển *"Tuyển tập các bài toán từ các kì thi Olympic toán quốc tế"* (ĐH Tổng hợp Hà Nội) có một bài toán sau:

**Bài toán (bài số 15):** *Cho $a,\ 0 < a < 1$ là một số thực và $f$ là một hàm số liên tục trên $[0, 1]$ thỏa mãn $f(0) = 0$, $f(1) = 1$ và*
$$f\left(\frac{x + y}{2}\right) = (1 - a)f(x) + af(y)$$
*với mọi $x, y \in [0, 1]$ và $x \le y$. Hãy xác định $f\left(\dfrac{1}{7}\right)$.*

Quyển sách trên đã trình bày lời giải như sau:

**Lời giải.** Trước hết chúng ta để ý rằng chỉ có duy nhất một hàm số thỏa mãn các điều kiện của bài ra. Thật vậy, giá trị của $f$ cố định tại $0, 1, \dfrac{1}{2}, \dfrac{1}{4}, \dfrac{3}{4}, \dots$ v.v... nghĩa là tại mọi điểm $\dfrac{k}{2^n}$. Do $f$ liên tục, nên nó phải là duy nhất trên cả đoạn $[0, 1]$. Ngoài ra, $f(x) = f(y)$ chỉ khi $x = y$ vì nếu $f(x) = f(y)$ với $x < y$ thì ta sẽ có $f(z) = f(x)$ với mọi $z \in [x, y]$ và cuối cùng là mọi $z \in [0, 1]$.

Đặt:
$$g(x) = \frac{f\left(\dfrac{1}{8} + \dfrac{x}{8}\right) - f\left(\dfrac{1}{8}\right)}{f\left(\dfrac{1}{4}\right) - f\left(\dfrac{1}{8}\right)} \equiv Af(Bx + C) + D.$$

Ta thấy rằng $g(0) = 0;\ g(1) = 1$ và:
$$g\left(\frac{x + y}{2}\right) = Af\left(B\frac{x + y}{2} + C\right) + D = Af\left(\frac{Bx + C}{2} + \frac{By + C}{2}\right) + D$$
$$= (1 - a)Af(Bx + C) + (1 - a)D + aAf(By + C) + aD = (1 - a)g(x) + ag(y).$$

Điều này cho ta $g = f$. Vì thế:
$$f\left(\frac{1}{7}\right) = g\left(\frac{1}{7}\right) = \frac{f\left(\dfrac{1}{7}\right) - f\left(\dfrac{1}{8}\right)}{f\left(\dfrac{1}{4}\right) - f\left(\dfrac{1}{8}\right)} \quad \text{hay} \quad f\left(\frac{1}{7}\right) = \frac{f\left(\dfrac{1}{8}\right)}{1 - f\left(\dfrac{1}{4}\right) + f\left(\dfrac{1}{8}\right)}.$$

Ta chú ý rằng $f\left(\dfrac{1}{2}\right) = a$, $f\left(\dfrac{1}{4}\right) = a^2$, $f\left(\dfrac{1}{8}\right) = a^3$. Vậy:
$$f\left(\frac{1}{7}\right) = \frac{a^3}{a^3 - a^2 + 1}.$$

Lời giải này rất hay. Tuy nhiên, việc tìm ra hàm số $g$ không phải tất cả mọi người đều làm được. Phải chăng, có cách giải khác đơn giản hơn? Trong bài viết này, tôi sẽ trình bày các lời giải khác của bài toán cùng một số suy nghĩ về bài toán này. Trong đẳng thức:
$$f\left(\frac{x + y}{2}\right) = (1 - a)f(x) + af(y) \qquad (*)$$

Cho $x = 0$, ta có:
$$f\left(\frac{y}{2}\right) = af(y); \quad \forall y \in [0, 1] \qquad (1)$$

Trong $(*)$ cho $y = 1$, ta có:
$$f\left(\frac{x + 1}{2}\right) = (1 - a)f(x) + a, \quad \forall x \in [0, 1] \qquad (2)$$

### Lời giải 2
Ta có $f\left(\dfrac{y}{4}\right) \underset{\text{(theo (1))}}{=} af\left(\dfrac{y}{2}\right) \underset{\text{(theo (1))}}{=} a^2 f(y)$, $\forall y \in [0, 1]\ (3)$.

Trong $(*)$, xét $0 \le x \le \dfrac{1}{7}$ và cho $y = 7x$ ta có:
$$f(4x) = (1 - a)f(x) + af(7x). \qquad (4)$$

Từ $(3)$ và $(4)$ ta có:
$$af(7x) = f(4x) - (1 - a)f(x) = \frac{f(x)}{a^2} - (1 - a)f(x)$$
hay $f(x) = \dfrac{a^3}{a^3 - a^2 + 1}f(7x),\ \forall x \in \left[0, \dfrac{1}{7}\right]$.

Vậy $f\left(\dfrac{1}{7}\right) = \dfrac{a^3}{a^3 - a^2 + 1}f(1) = \dfrac{a^3}{a^3 - a^2 + 1}$.

### Lời giải 3
Ta có:
$$f\left(\frac{1}{7}\right) = a^2 f\left(\frac{4}{7}\right) = a^2 f\left(\frac{\dfrac{1}{7} + 1}{2}\right) \underset{\text{(theo (2))}}{=} a^2\left[(1 - a)f\left(\frac{1}{7}\right) + a\right].$$

Suy ra $f\left(\dfrac{1}{7}\right) = \dfrac{a^3}{a^3 - a^2 + 1}$.

---

Hai lời giải trên cùng cho một kết quả, hơn thế nữa tính liên tục của $f$ không được sử dụng. Vậy điều kiện $f$ liên tục là thừa chăng, hay tác giả bài toán có dụng ý gì? Sau khi suy ngẫm kĩ hai lời giải trên, tôi thu được một kết quả hết sức bất ngờ, đó là **$a$ phải bằng $\dfrac{1}{2}$**!

Thật vậy:

Trong $(*)$, xét $0 \le x \le \dfrac{1}{3}$ và cho $y = 3x$ ta có:
$$f(2x) = (1 - a)f(x) + af(3x),$$
do $af(2x) = f(x)$ nên ta có $af(3x) = \dfrac{a^2 - a + 1}{a}f(x)$ hay:
$$f(x) = \frac{a^2}{a^2 - a + 1}f(3x), \quad \forall x \in \left[0, \frac{1}{3}\right]. \qquad (5)$$

Trong $(*)$, xét $0 \le x \le \dfrac{1}{5}$ và cho $y = 5x$ ta có:
$$f(3x) = (1 - a)f(x) + af(5x). \qquad (6)$$

Từ $(5)$ và $(6)$ ta có $f(x) = \dfrac{a^3}{a^3 - a + 1}f(5x),\ \forall x \in \left[0; \dfrac{1}{5}\right]$. Suy ra:
$$f\left(\frac{1}{5}\right) = \frac{a^3}{a^3 - a + 1}. \qquad (7)$$

Bây giờ, ta sử dụng $(2)$ để tính $f\left(\dfrac{1}{5}\right)$. Ta có $f\left(\dfrac{1}{5}\right) = a^2 f\left(\dfrac{4}{5}\right)$ mà:
$$f\left(\frac{4}{5}\right) = f\left(\frac{\dfrac{3}{5} + 1}{2}\right) = (1 - a)f\left(\frac{3}{5}\right) + a,$$
$$f\left(\frac{3}{5}\right) = f\left(\frac{\dfrac{1}{5} + 1}{2}\right) = (1 - a)f\left(\frac{1}{5}\right) + a.$$

Suy ra:
$$f\left(\frac{1}{5}\right) = \frac{a^3(2 - a)}{1 - a^2(1 - a)^2}. \qquad (8)$$

Từ $(7)$ và $(8)$ ta có:
$$\frac{a^3}{a^3 - a + 1} = \frac{a^3(2 - a)}{1 - a^2(1 - a)^2}. \qquad (**)$$

Do $0 < a < 1$ nên:
$$(**) \Leftrightarrow 1 - a^2(1 - a)^2 = (2 - a)(a^3 - a + 1) \Leftrightarrow 2a^3 - 3a + 1 = 0 \Leftrightarrow a = \frac{1}{2} \quad (0 < a < 1).$$

Như vậy là chúng ta phải có $a = \dfrac{1}{2}$.

Thích thú với kết quả vừa tìm ra, tôi thử thế $a = \dfrac{1}{2}$ vào các kết quả vừa tìm và thấy $f\left(\dfrac{1}{2}\right) = \dfrac{1}{2}$, $f\left(\dfrac{1}{5}\right) = \dfrac{1}{5}$, $f\left(\dfrac{1}{7}\right) = \dfrac{1}{7}$. Vậy phải chăng $f(x) = x$ với mọi $x \in [0, 1]$?

Chú ý là chúng ta thu được các kết quả trên không sử dụng đến tính liên tục của $f$. Vậy chăng lúc này "thời cơ" đã đến?

Chúng ta hãy cùng nhau giải bài toán:

### Bài toán 1
*Cho $a,\ 0 < a < 1$ là một số thực. Tìm tất cả các hàm số $f$ liên tục trên $[0, 1]$ thỏa mãn điều kiện:*
$$\begin{cases} f\left(\dfrac{x + y}{2}\right) = (1 - a)f(x) + af(y) \\ f(0) = 0,\ f(1) = 1 \\ \text{với mọi } x, y \in [0, 1] \text{ và } x \le y. \end{cases}$$

**Lời giải.** Nếu $a \ne \dfrac{1}{2}$ thì từ những điều vừa chứng minh trên, ta thấy không tồn tại hàm $f$.

Xét $a = \dfrac{1}{2}$. Trong $(*)$ ta có $f\left(\dfrac{x + y}{2}\right) = \dfrac{1}{2}f(x) + \dfrac{1}{2}f(y),\ \forall x, y \in [0, 1]$ và do $f\left(\dfrac{y}{2}\right) = \dfrac{1}{2}f(y)\ \forall y \in [0, 1]$ nên ta có:
$$f(x + y) = f(x) + f(y) \quad \forall x, y \in [0, 1] \text{ và } x + y \le 1.$$

Xét $p$ là một số nguyên dương lớn hơn $1$. Ta có:
$$f\left(\frac{1}{p}\right) + f\left(\frac{1}{p}\right) = f\left(\frac{2}{p}\right); \qquad f\left(\frac{2}{p}\right) + f\left(\frac{1}{p}\right) = f\left(\frac{3}{p}\right)$$
và bằng quy nạp, ta thu được $f\left(\dfrac{k}{p}\right) = kf\left(\dfrac{1}{p}\right)\ \forall k : 1 \le k \le p$.

Do đó $f\left(\dfrac{1}{p}\right) = \dfrac{1}{p}f(1) = \dfrac{1}{p}\ \forall p : 2 \le p \in \mathbb{N}$.

Suy ra $\forall 1 \le q \le p,\ q \in \mathbb{N}$, ta có $f\left(\dfrac{q}{p}\right) = qf\left(\dfrac{1}{p}\right) = \dfrac{q}{p}$.

Vậy $f(x) = x$ với mọi $x$ hữu tỉ thuộc đoạn $[0, 1]$. Bây giờ xét một số thực $x_0 \in (0, 1)$. Tồn tại dãy số hữu tỉ $\{x_n\}_{n=1}^{\infty}$ sao cho $\lim\limits_{n \to \infty} x_n = x_0$. Do tính liên tục của hàm $f$ trên $[0, 1]$ nên ta có:
$$f(x_0) = f\left(\lim_{n \to \infty} x_n\right) = \lim_{n \to \infty} f(x_n) = \lim_{n \to \infty} x_n = x_0.$$

Vậy $f(x) = x,\ \forall x \in [0, 1]$.

---

Kết quả của bài toán không thay đổi nếu ta thay điều kiện $f$ liên tục bởi $f$ đơn điệu. Đó là nội dung của bài toán:

### Bài toán 2
*Cho $a,\ 0 < a < 1$ là một số thực. Tìm tất cả các hàm số đơn điệu $f$ xác định trên $[0, 1]$ sao cho $f(0) = 0, f(1) = 1$ và thỏa mãn điều kiện:*
$$f\left(\frac{x + y}{2}\right) = (1 - a)f(x) + af(y) \quad \text{với mọi } x, y \in [0, 1] \text{ và } x \le y.$$

Chúng ta còn thay điều kiện gì nữa để kết quả không thay đổi? Rất mong nhận được sự trao đổi của các bạn.
