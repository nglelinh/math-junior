---
layout: thtt_article
title: "Một vài ứng dụng của nguyên hàm và tích phân"
slug: "05-mot-vai-ung-dung-cua-nguyen-ham-va-tich-phan"
section: "Dành cho các bạn thi vào đại học"
author: "Nguyễn Lưu (GV trường THPT Năng khiếu Hà Tĩnh)"
issue: 276
month: "06"
year: 2000
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/276/05-mot-vai-ung-dung-cua-nguyen-ham-va-tich-phan/
---

Bài báo này đề cập đến hai ứng dụng của nguyên hàm và tích phân đã từng xuất hiện trong các đề thi vào đại học và một số kì thi học sinh giỏi.

## I. Sử dụng nguyên hàm để chứng minh một phương trình có nghiệm

Trước hết ta nhớ lại định lí Lagrange: *Nếu $F(x)$ liên tục trên $[a; b]$ và khả vi trong $(a; b)$ thì tồn tại $c \in (a; b)$ sao cho $F'(c) = \dfrac{F(b) - F(a)}{b - a}$.*

Như vậy nếu $F(b) = F(a)$ thì phương trình $F'(x) = 0$ có nghiệm $x = c \in (a; b)$.

**Ví dụ 1.** *Chứng minh rằng phương trình $5x^4 + 40x^3 + 105x^2 + 100x + 24 = 0$ có $4$ nghiệm phân biệt.*

*Giải.* Đặt $f(x) = 5x^4 + 40x^3 + 105x^2 + 100x + 24$.
Ta có: $\displaystyle\int f(x)\,dx = x^5 + 10x^4 + 35x^3 + 50x^2 + 24x + C$.
Chọn $C = 0$. Xét hàm số $F(x) = x^5 + 10x^4 + 35x^3 + 50x^2 + 24x$ liên tục và khả vi trên $\mathbb{R}$.
$$F(x) = x(x + 1)(x + 2)(x + 3)(x + 4).$$
Áp dụng định lí Lagrange lần lượt trên các đoạn $[-4; -3]$, $[-3; -2]$, $[-2; -1]$ và $[-1; 0]$ ta dễ dàng suy ra phương trình $f(x) = 0$ có $4$ nghiệm phân biệt.

Qua ví dụ trên ta thấy mặc dầu $F(x)$ có bậc cao hơn $f(x)$ song việc phân tích $F(x)$ thành nhân tử dễ dàng hơn việc chọn và phân khoảng rồi áp dụng định lí về hàm số liên tục đối với hàm $f(x)$ hoặc tiện lợi hơn việc khảo sát hàm số $f(x)$.

**Ví dụ 2.** *Chứng minh rằng với $a, b, c$ tùy ý cho trước, phương trình $a\cos 3x + b\cos 2x + c\cos x + \sin x = 0$ luôn có nghiệm thuộc $[0, 2\pi]$.* *(Đề thi khối A – Đại học Quốc gia 1999)*

*Giải.* Đặt $f(x) = a\cos 3x + b\cos 2x + c\cos x + \sin x$.
Ta có: $\displaystyle\int f(x)\,dx = \frac{1}{3}a\sin 3x + \frac{1}{2}b\sin 2x + c\sin x - \cos x + C$.
Chọn $C = 0$. Xét hàm số $F(x) = \dfrac{1}{3}a\sin 3x + \dfrac{1}{2}b\sin 2x + c\sin x - \cos x$ liên tục và khả vi trên $[0, 2\pi]$. Áp dụng định lí Lagrange thì tồn tại $x_0 \in (0; 2\pi)$ sao cho:
$$\frac{F(2\pi) - F(0)}{2\pi - 0} = F'(x_0) \iff 0 = f(x_0)$$
hay phương trình $f(x) = 0$ có nghiệm $x_0 \in (0, 2\pi)$.

**Ví dụ 3.** *Cho $f(x) = a_n x^n + a_{n - 1} x^{n - 1} + \dots + a_1 x + a_0$ thỏa mãn $\dfrac{a_n}{n + 1} + \dfrac{a_{n - 1}}{n} + \dots + \dfrac{a_1}{2} + a_0 = 0$. Chứng minh rằng phương trình $f(x) = 0$ có ít nhất một nghiệm thuộc $(0, 1)$.*

*Giải.* Ta có: $\displaystyle\int f(x)\,dx = \frac{a_n}{n + 1}x^{n + 1} + \frac{a_{n - 1}}{n}x^n + \dots + \frac{a_1}{2}x^2 + a_0 x + C$.
Chọn $C = 0$. Xét hàm số $F(x) = \dfrac{a_n}{n + 1}x^{n + 1} + \dfrac{a_{n - 1}}{n}x^n + \dots + \dfrac{a_1}{2}x^2 + a_0 x$ liên tục và khả vi trên $[0, 1]$. Áp dụng định lí Lagrange thì tồn tại $x_0 \in (0, 1)$ sao cho $F'(x_0) = \dfrac{F(1) - F(0)}{1 - 0} \iff f(x_0) = 0$, suy ra phương trình $f(x) = 0$ có nghiệm $x_0 \in (0, 1)$.

## II. Sử dụng tích phân xác định để phát biểu và chứng minh các bất đẳng thức

Ta bắt đầu từ một bất đẳng thức hiển nhiên:
$$\cos t \le 1 \quad \text{với mọi } t. \qquad (1)$$
Từ đó với $x > 0$ thì:
$$\int_0^x \cos t\,dt < \int_0^x dt \implies \left.\sin t\right|_0^x < x \implies \sin x < x. \qquad (2)$$
Từ $(2)$ với mọi $x > 0$ thì:
$$\int_0^x \sin t\,dt < \int_0^x t\,dt \implies \left.-\cos t\right|_0^x < \left.\frac{t^2}{2}\right|_0^x \iff \cos x > 1 - \frac{x^2}{2} \quad \text{với } x > 0. \qquad (3)$$
Tiếp tục từ $(3)$ với $x > 0$ thì:
$$\int_0^x \cos t\,dt > \int_0^x \left(1 - \frac{t^2}{2}\right)dt \implies \left.\sin t\right|_0^x > \left.\left(t - \frac{t^3}{3!}\right)\right|_0^x \quad \text{hay} \quad \sin x > x - \frac{x^3}{3!} \quad \text{với } x > 0. \qquad (4)$$
Tiếp tục với cách làm như trên ta chứng minh được các bất đẳng thức sau:
$$\cos x < 1 - \frac{x^2}{2!} + \frac{x^4}{4!} \quad \text{với } x > 0, \qquad (5)$$
$$\sin x < x - \frac{x^3}{3!} + \frac{x^5}{5!} \quad \text{với } x > 0. \qquad (6)$$
Sử dụng lập luận như trên và chứng minh bằng phương pháp quy nạp các bạn có thể nhận được bất đẳng thức tổng quát.

Từ $(4)$ có: $\left(\dfrac{\sin x}{x}\right)^3 > \left(1 - \dfrac{x^2}{6}\right)^3 = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{12} - \dfrac{x^6}{216}$ với $x \in \left(0, \frac{\pi}{2}\right)$. Từ $(5)$ với $x \in \left(0; \frac{\pi}{2}\right)$ ta có:
$$1 - \frac{x^2}{2} + \frac{x^4}{12} - \frac{x^6}{216} > 1 - \frac{x^2}{2} + \frac{x^4}{24} > \cos x.$$
Dẫn đến một bất đẳng thức mới:
$$\left(\frac{\sin x}{x}\right)^3 > \cos x \quad \text{với } x \in \left(0; \frac{\pi}{2}\right). \qquad (7)$$
*(Đề thi Olympic 30-4 Đà Nẵng 1999)*

Từ $(7)$ có: với $x \in \left(0, \frac{\pi}{2}\right)$ thì
$$\frac{1}{x^3} > \frac{\cos x}{\sin^3 x} \implies \int_x^{\pi/2} \frac{1}{t^3}\,dt > \int_x^{\pi/2} \frac{\cos t}{\sin^3 t}\,dt \implies \frac{1}{\sin^2 x} - \frac{1}{x^2} \le 1 - \frac{4}{\pi^2} \quad \text{với } x \in \left(0, \frac{\pi}{2}\right].$$
Đến đây ta có một bất đẳng thức khá đẹp:
$$\frac{1}{\sin^2 x} + \frac{1}{\sin^2 y} + \frac{1}{\sin^2 z} - \frac{1}{x^2} - \frac{1}{y^2} - \frac{1}{z^2} \le 3 - \frac{12}{\pi^2} \quad \text{với } x, y, z \in \left(0, \frac{\pi}{2}\right].$$
*(Đề thi chọn học sinh giỏi lớp 12 – Hà Tĩnh 1999)*

## Một số bài tập

1. Chứng minh rằng nếu $2a + 3b + 6c = 0$ thì phương trình $ax^2 + bx + c = 0$ có nghiệm thuộc $(0, 1)$.
2. Chứng minh rằng phương trình $a_1\cos x + a_2\cos 2x + a_3\cos 3x + \dots + a_n\cos nx = 0$ luôn có nghiệm với $a_i \in \mathbb{R}$ ($i = 1, 2, \dots, n$).
3. Chứng minh các bất đẳng thức sau:
   - a) $x - 1 > \ln x > 1 - \dfrac{1}{x}$ với $x > 1$.
   - b) $1 - \cos x \ge \dfrac{x^2}{\pi}$ với $x \in \left[0, \frac{\pi}{2}\right]$.
   - c) $e^x > 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots + \dfrac{x^n}{n!}$ với $x > 0$.
4. Chứng minh rằng nếu phương trình $a_n x^n + a_{n - 1} x^{n - 1} + \dots + a_1 x = 0$ có nghiệm dương thì phương trình $n a_n x^{n - 1} + (n - 1)a_{n - 1} x^{n - 2} + \dots + a_1 = 0$ cũng có nghiệm dương.
