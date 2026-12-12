---
layout: thtt_article
title: "Phương pháp lượng giác hóa trong chứng minh"
slug: 07-phuong-phap-luong-giac-hoa-trong-chung-minh
section: "Phương pháp giải toán"
author: "Lương Xuân Vinh (GV Đại học Kinh Tế - Tài Chính, TP. Hồ Chí Minh)"
issue: 493
month: "07"
year: 2018
magazine_pages: "15–19"
pages: [17, 18, 19, 20, 21]
lang: vi
permalink: /thtt/493/07-phuong-phap-luong-giac-hoa-trong-chung-minh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*"Chúng ta muốn hiểu mọi điều phức tạp, còn toán học là biến những điều phức tạp thành các công thức đơn giản."*

Ta xét bài toán sau: *Cho hai dãy số $\{x_n\}$ và $\{y_n\}$ được xác định theo công thức:*

$$x_1 = y_1 = \sqrt{3}, \quad x_{n+1} = x_n + \sqrt{1 + x_n^2}, \quad y_{n+1} = \frac{y_n}{1 + \sqrt{1 + y_n^2}}$$

*với $n \ge 2$. Chứng minh rằng: $x_n y_n \in (2; 3)$ với mọi $n$ và $\lim\limits_{n \to +\infty} y_n = 0$.* **(Olympic sinh viên – 2009).**

**Lời giải.** $x_n y_n \in (2; 3)$ (bạn thử giải xem tại sao?). Đặt: $y_n = \tan\varphi_n \left(0 < \varphi_n < \dfrac{\pi}{2}, \varphi_1 = \dfrac{\pi}{3}\right)$.

Khi đó:

$$y_{n+1} = \frac{\sin\varphi_n}{1 + \cos\varphi_n} = \tan\frac{\varphi_n}{2} = \tan\varphi_{n+1}.$$

Như vậy: $\varphi_{n+1} = \dfrac{1}{2}\varphi_n, \varphi_1 = \dfrac{\pi}{3}$. Dãy số $\{\varphi_n\}$ là một cấp số nhân, với công bội $q = \dfrac{1}{2}$. Vậy:

$$\varphi_n = \frac{\pi}{3}\left(\frac{1}{2}\right)^{n-1}, \quad y_n = \tan\left[\frac{\pi}{3}\left(\frac{1}{2}\right)^{n-1}\right].$$

Từ đó ta có: $\lim\limits_{n \to +\infty} y_n = 0$.

Lời giải của bài toán trở thành hiển nhiên khi ta sử dụng được phép thế lượng giác thích hợp. Ý tưởng ban đầu của phương pháp lượng giác hóa chính là ở chỗ tất cả mọi số đều có một hàm số lượng giác tương ứng. Các công thức của những hàm số lượng giác này sẽ giúp chúng ta biến đổi bài toán trở thành đơn giản hơn.

## Các phép biến đổi lượng giác

1. Nếu như trong bài toán có điều kiện $x^2 + y^2 = 1$ thì ta sử dụng phép thế $x = \sin\alpha, y = \cos\alpha$. Phép thế này tỏ ra khá hiệu quả trong nhiều trường hợp.
2. Khi $a, b, c \in \mathbb{R}^+, ab + bc + ca = 1$. Khi đó ta có thể đặt $a = \tan\dfrac{A}{2}, b = \tan\dfrac{B}{2}, c = \tan\dfrac{C}{2}$, với $A, B, C$ là ba góc của một tam giác.
3. Khi $a, b, c \in \mathbb{R}^+, a + b + c = abc$. Khi đó ta có thể đặt $a = \tan A, b = \tan B, c = \tan C$, với $A, B, C$ là ba góc của một tam giác.
4. Từ điều kiện $a, b, c \in [-1, 1]$ và $a^2 + b^2 + c^2 + 2abc = 1$. Khi đó ta có thể đặt $a = \cos A, b = \cos B, c = \cos C$ hoặc $a = \sin\dfrac{A}{2}, b = \sin\dfrac{B}{2}, c = \sin\dfrac{C}{2}$, với $A, B, C$ là ba góc của một tam giác.
5. Với những bài toán xuất hiện cùng lúc các đại lượng $y + z, z + x, x + y$, thì tồn tại một tam giác $ABC$ có độ dài ba cạnh là $a = y + z, b = z + x, c = x + y$. Khi đó ta có một số dạng biến đổi như sau:

$$\sqrt{\frac{yz}{(x + y)(x + z)}} = \sqrt{\frac{(p - b)(p - c)}{bc}} = \sin\frac{A}{2};$$

$$\sqrt{\frac{x(x + y + z)}{(x + y)(x + z)}} = \sqrt{\frac{p(p - a)}{bc}} = \cos\frac{A}{2}$$

$\left(\text{trong đó } p = \dfrac{a + b + c}{2} = x + y + z\right)$.

## Các áp dụng cơ bản

### I. Áp dụng trong bất đẳng thức

**Thí dụ 1.** *Cho $a, b, c \in \mathbb{R}^+, ab + bc + ca = 1$. Chứng minh rằng:*

$$\frac{a}{1 + a^2} + \frac{b}{1 + b^2} \le \frac{1}{\sqrt{1 + c^2}}.$$

**Lời giải.** Từ điều kiện đề bài ta có thể đặt $a = \tan\dfrac{A}{2}, b = \tan\dfrac{B}{2}, c = \tan\dfrac{C}{2}$, với $A, B, C$ là ba góc của một tam giác. Dễ thấy bài toán có thể đưa về chứng minh BĐT:

$$\sin A + \sin B \le 2\cos\frac{C}{2}.$$

Thật vậy, ta có:

$$\sin A + \sin B = 2\sin\frac{A + B}{2}\cos\frac{A - B}{2} \le 2\cos\frac{C}{2}.$$

**Thí dụ 2.** *Cho các số dương $x, y, z$ thỏa mãn: $xyz + x + y = z$. Tìm giá trị lớn nhất của biểu thức:*

$$P = \frac{2}{x^2 + 1} + \frac{3}{y^2 + 1} - \frac{2}{z^2 + 1}.$$

**Lời giải.** Từ giả thiết ta có: $xy + \dfrac{x}{z} + \dfrac{y}{z} = 1$. Như vậy ta có thể đặt:

$$x = \tan\frac{A}{2}, \quad y = \tan\frac{B}{2}, \quad \frac{1}{z} = \tan\frac{C}{2},$$

với $A, B, C$ là 3 góc trong một tam giác. Khi đó bài toán trở thành tìm giá trị lớn nhất của biểu thức:

$$P = 2\cos^2\frac{A}{2} + 3\cos^2\frac{B}{2} - 2\sin^2\frac{C}{2} = \cos A + \cos C - 3\sin^2\frac{B}{2} + 3.$$

Ta có

$$P = 2\cos\frac{A + C}{2}\cos\frac{A - C}{2} - 3\sin^2\frac{B}{2} + 3 \le -3\sin^2\frac{B}{2} + 2\sin\frac{B}{2} + 3 = -3\left(\sin\frac{B}{2} - \frac{1}{3}\right)^2 + \frac{10}{3} \le \frac{10}{3}.$$

Như vậy giá trị lớn nhất của biểu thức $P$ là $\dfrac{10}{3}$. Đẳng thức xảy ra tại điểm: $x = \dfrac{1}{\sqrt{2}}, y = \dfrac{\sqrt{2}}{4}, z = \sqrt{2}$.

**Thí dụ 3 (USAMO, 2001).** *Cho $a, b, c \ge 0$, thỏa mãn: $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng:*

$$ab + bc + ca - abc \le 2.$$

**Lời giải.** *Cách 1.* Bài toán này có một lời giải đại số khá đẹp như sau:

Nếu $a, b, c \ge 1$ khi đó ta có: $a^2 + b^2 + c^2 + abc \ge 4$.

Nếu $a, b, c \le 1$ khi đó ta có: $a^2 + b^2 + c^2 + abc \le 4$.

Do đó trong ba số $a, b, c$ phải có hai số nằm về cùng một phía so với số 1, và số còn lại nằm khác phía đối với $a, b, c$ so với số 1. Giả sử hai số đó là $a, b$. Khi đó ta có: $(a - 1)(b - 1) \ge 0 \Leftrightarrow 1 \ge a + b - ab$. Từ giả thiết ta có

$$c = \frac{-ab + \sqrt{(4 - a^2)(4 - b^2)}}{2}, \quad (\text{do } c \ge 0).$$

Mà

$$c = \frac{-ab + \sqrt{(4 - a^2)(4 - b^2)}}{2} \le \frac{-ab + \dfrac{8 - a^2 - b^2}{2}}{2} = \frac{8 - (a + b)^2}{4} \le 2 - ab.$$

Do đó ta có: $c(a + b - ab) \le (2 - ab)\cdot 1 = 2 - ab$, suy ra: $ab + bc + ca - abc \le 2$.

Trở lại với cách giải theo hướng lượng giác hóa:

*Cách 2.* Từ giả thiết và phép đổi biến 4 đã trình bày ở trên ta có thể đặt:

$$a = 2\cos A, \quad b = 2\cos B, \quad c = 2\cos C,$$

với $A, B, C$ là ba góc trong tam giác. Ta viết lại điều phải chứng minh như sau:

$$\sum 4\cos A\cos B \le 8\prod\cos A + 2 \Leftrightarrow 2\sum\cos A\cos B \le 1 + 4\prod\cos A.$$

Hay: $2\sum\cos A\cos B + 2\sum\cos^2 A \le 3$.

Ta có: $2\cos A\cos B = \sqrt{\sin 2A\cot A\sin 2B\cot B} \le \dfrac{\sin 2A\cot B + \sin 2B\cot A}{2}$.

Do đó:

$$2\sum\cos A\cos B \le \frac{1}{2}\Big[\cot B(\sin 2A + \sin 2C) + \cot A(\sin 2B + \sin 2C) + \cot C(\sin 2A + \sin 2B)\Big]$$

$$\Leftrightarrow 2\sum\cos A\cos B \le \cos B\cos(A - C) + \cos A\cos(B - C) + \cos C\cos(A - B)$$

$$\Rightarrow 2\sum\cos A\cos B \le -(\cos 2A + \cos 2B + \cos 2C) = 1 + 4\cos A\cos B\cos C. \quad \square$$

**Thí dụ 4.** *Cho các số thực $x_1, x_2, \dots, x_n$ thỏa mãn: $-1 \le x_1, x_2, \dots, x_n \le 1$ và $x_1^3 + x_2^3 + \dots + x_n^3 = 0$. Chứng minh rằng: $x_1 + x_2 + \dots + x_n \le \dfrac{n}{3}$.*

**Lời giải.** Đặt: $x_i = \sin\alpha_i$. Sử dụng công thức góc nhân ba: $\sin^3\alpha_i = \dfrac{1}{4}(3\sin\alpha_i - \sin(3\alpha_i))$ và điều kiện $x_1^3 + x_2^3 + \dots + x_n^3 = 0$, ta có:

$$\sum_{i=1}^n \sin\alpha_i = \frac{1}{3}\sum_{i=1}^n \sin(3\alpha_i) \le \frac{n}{3}. \quad \square$$

**Thí dụ 5.** *Chứng minh rằng với mọi $x, y, z > 1$ sao cho $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2$ thì ta có:*

$$\sqrt{x + y + z} \ge \sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1}.$$

**Lời giải.** Ta đặt: $a = \sqrt{x - 1}, b = \sqrt{y - 1}, c = \sqrt{z - 1}$, khi đó $a, b, c > 0$. Từ điều kiện đã cho ta có thể biến đổi thành: $a^2b^2 + b^2c^2 + c^2a^2 + 2a^2b^2c^2 = 1$. Bất đẳng thức cần chứng minh tương đương với:

$$\sqrt{a^2 + b^2 + c^2 + 3} \ge a + b + c \Leftrightarrow ab + bc + ca \le \frac{3}{2}.$$

Rõ ràng điều này làm ta liên tưởng đến một bất đẳng thức lượng giác quen thuộc: *Cho tam giác $ABC$, khi đó: $\cos A + \cos B + \cos C \le \dfrac{3}{2}$.*

Thật vậy từ điều kiện $a^2b^2 + b^2c^2 + c^2a^2 + 2a^2b^2c^2 = 1$ sẽ tồn tại một tam giác $ABC$ sao cho: $ab = \cos A, bc = \cos B, ca = \cos C$. $\square$

**Thí dụ 6.** *Cho các số thực $a, b, c \ge 1$ thỏa mãn: $a + b + c + 2 = abc$. Chứng minh rằng:*

$$bc\sqrt{a^2 - 1} + ca\sqrt{b^2 - 1} + ab\sqrt{c^2 - 1} \le \frac{3\sqrt{3}}{2}abc.$$

**Lời giải.** Giả thiết đã cho tương đương với:

$$\left(\frac{1}{\sqrt{bc}}\right)^2 + \left(\frac{1}{\sqrt{ca}}\right)^2 + \left(\frac{1}{\sqrt{ab}}\right)^2 + 2\cdot\frac{1}{\sqrt{bc}}\cdot\frac{1}{\sqrt{ca}}\cdot\frac{1}{\sqrt{ab}} = 1.$$

Do $0 < \dfrac{1}{\sqrt{ab}}, \dfrac{1}{\sqrt{bc}}, \dfrac{1}{\sqrt{ca}} \le 1$ nên ta đặt:

$$\frac{1}{\sqrt{bc}} = \cos A, \quad \frac{1}{\sqrt{ca}} = \cos B, \quad \frac{1}{\sqrt{ab}} = \cos C$$

($A, B, C$ là ba góc của $\triangle ABC$ không vuông). BĐT cần chứng minh tương đương với:

$$\sqrt{1 - \frac{1}{a^2}} + \sqrt{1 - \frac{1}{b^2}} + \sqrt{1 - \frac{1}{c^2}} \le \frac{3\sqrt{3}}{2} \Leftrightarrow \sum\sqrt{1 - \left(\frac{\cos A\cos B}{\cos C}\right)^2} \le \frac{3\sqrt{3}}{2}.$$

Áp dụng BĐT Bunyakovsky ta có:

$$\sum\sqrt{1 - \left(\frac{\cos A\cos B}{\cos C}\right)^2} \le \sqrt{3\left(3 - \sum\left(\frac{\cos A\cos B}{\cos C}\right)^2\right)}.$$

Áp dụng BĐT $X^2 + Y^2 + Z^2 \ge XY + YZ + ZX$ có:

$$\sum\left(\frac{\cos A\cos B}{\cos C}\right)^2 \ge \cos^2 A + \cos^2 B + \cos^2 C \ge \frac{3}{4}.$$

Từ đó:

$$\sum\sqrt{1 - \left(\frac{\cos A\cos B}{\cos C}\right)^2} \le \sqrt{3\left(3 - \sum\left(\frac{\cos A\cos B}{\cos C}\right)^2\right)} \le \sqrt{3\left(3 - \frac{3}{4}\right)} = \frac{3\sqrt{3}}{2}.$$

### II. Áp dụng trong giải phương trình

**Thí dụ 7.** *Giải phương trình:*

$$16x^5 - 20x^3 + 5x + 2 = 0.$$

**Lời giải.**

- Nếu $|x| \le 1$ thì có duy nhất một số $\alpha \in [0; \pi]$ sao cho $x = \cos\alpha$, phương trình đã cho trở thành $\cos 5\alpha + 2 = 0$ (phương trình này vô nghiệm).
- Nếu $|x| > 1$ thì xét phương trình: $x = \dfrac{1}{2}\left(t + \dfrac{1}{t}\right)$. Ta có: $f(t) = t^2 - 2xt + 1 = 0$ có $\Delta' = x^2 - 1 > 0$ nên PT này có hai nghiệm phân biệt $t_1, t_2$.
  + Nếu $x > 1$: $f(1) = 2 - 2x = 2(1 - x) < 0$ và $f(0) = 1 > 0$ nên $0 < t_1 < 1 < t_2$.
  + Nếu $x < -1$: $f(-1) = 2 + 2x = 2(x + 1) < 0$ và $f(0) = 1 > 0$ nên $t_1 < -1 < t_2 < 0$.

Tóm lại nếu $|x| > 1$ thì chỉ có duy nhất một số thực $t$ thỏa mãn $|t| > 1$ và $x = \dfrac{1}{2}\left(t + \dfrac{1}{t}\right)$. Từ $x = \dfrac{1}{2}\left(t + \dfrac{1}{t}\right)$ ta dễ dàng chứng minh được $t^5 + \dfrac{1}{t^5} = 2(16x^5 - 20x^3 + 5x)$. Do đó phương trình đã cho trở thành: $\dfrac{1}{2}\left(t^5 + \dfrac{1}{t^5}\right) + 2 = 0$ và $|t| > 1$. Giải phương trình này ta thu được:

$$x = \frac{1}{2}\left(\sqrt[5]{-2 - \sqrt{3}} + \frac{1}{\sqrt[5]{-2 - \sqrt{3}}}\right) = \frac{1}{2}\left(\sqrt[5]{-2 - \sqrt{3}} + \sqrt[5]{-2 + \sqrt{3}}\right).$$

Vậy nghiệm duy nhất của phương trình đã cho là: $x = \dfrac{1}{2}\left(\sqrt[5]{-2 - \sqrt{3}} + \sqrt[5]{-2 + \sqrt{3}}\right)$.

**Thí dụ 8.** *Giải phương trình:*

$$x + \frac{x}{\sqrt{x^2 - 1}} = \frac{35}{12}.$$

**Hướng dẫn.** Ta thấy rằng: $x > 1$ (các bạn nghĩ xem tại sao?). Từ đó đặt: $x = \dfrac{1}{\sin\alpha}, 0 < \alpha < \dfrac{\pi}{2}$. PT có thể viết lại thành: $\dfrac{1}{\sin\alpha} + \dfrac{1}{\cos\alpha} = \dfrac{35}{12}$. Đây là một PT lượng giác cơ bản có thể giải bằng cách đặt: $t = \sin\alpha + \cos\alpha$ với $t > 0$. Tập nghiệm của PT này là: $S = \left\{\dfrac{5}{3}; \dfrac{5}{4}\right\}$.

### III. Áp dụng trong các dãy truy hồi

**Thí dụ 9.** *Cho dãy số $\{x_n\}$ được cho bởi điều kiện: $x_1 = \dfrac{1}{2}, x_{n+1} = \sqrt{\dfrac{1 - \sqrt{1 - x_n^2}}{2}}, \forall n \ge 1$. Đặt $S_n = \sum\limits_{i=1}^n x_i$. Chứng minh rằng: $\lim\limits_{n \to +\infty} S_n \le \dfrac{1}{2} + \dfrac{\pi}{6}$.*

**Hướng dẫn.** Ta có: $x_2 = \sin\dfrac{\pi}{12} = \sin\dfrac{\pi}{3\cdot 2^2}$. Ta chứng minh bằng quy nạp rằng: $x_n = \sin\dfrac{\pi}{3\cdot 2^n}$ (phần này dành cho các bạn tự chứng minh). Lại có: $\sin x < x, \forall x \in \left(0; \dfrac{\pi}{2}\right)$. Khi đó:

$$S_n = \sum_{i=1}^n x_i = \frac{1}{2} + \sin\frac{\pi}{3\cdot 2} + \dots + \sin\frac{\pi}{3\cdot 2^n} < \frac{1}{2} + \frac{\pi}{6}.$$

Do đó: $\lim\limits_{n \to +\infty} S_n \le \dfrac{1}{2} + \dfrac{\pi}{6}$. $\square$

**Thí dụ 10.** *Cho hai dãy số $\{u_n\}, \{v_n\}$ được xác định như sau:*

$$\begin{cases} u_0 = \dfrac{\sqrt{2}}{2} \\[4pt] u_{n+1} = \dfrac{\sqrt{2}}{2}\sqrt{1 - \sqrt{1 - u_n^2}}, \end{cases} \qquad \begin{cases} v_0 = 1 \\[4pt] v_{n+1} = \dfrac{\sqrt{1 + v_n^2} - 1}{v_n}. \end{cases}$$

*Chứng minh rằng: $2^{n+2}u_n < \pi < 2^{n+2}v_n$.*

**Lời giải.** Bằng quy nạp dễ dàng chứng minh được rằng: $u_n = \sin\dfrac{\pi}{2^{n+2}}, v_n = \tan\dfrac{\pi}{2^{n+2}}$. Khảo sát hai hàm số $f(x) = \sin x - x$, $g(x) = \tan x - x$ trên $\left(0; \dfrac{\pi}{2}\right)$ thu được các bất đẳng thức: $\sin x < x < \tan x; \forall x \in \left(0; \dfrac{\pi}{2}\right)$. $\square$

## Bài tập

1. Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Chứng minh rằng:
   $$\frac{a}{a + bc} + \frac{b}{b + ca} + \frac{\sqrt{abc}}{c + ab} \le 1 + \frac{3\sqrt{3}}{4}.$$
2. Cho $x, y, z \in (0, 1)$, $xy + yz + zx = 1$. Chứng minh rằng:
   $$\frac{x}{1 - x^2} + \frac{y}{1 - y^2} + \frac{z}{1 - z^2} \ge \frac{3\sqrt{3}}{2}.$$
3. Cho $a, b, c$ là ba cạnh của một tam giác. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức:
   $$P = \frac{a}{2b^2 + 2c^2 - a^2} + \frac{b}{2c^2 + 2a^2 - b^2} + \frac{c}{2a^2 + 2b^2 - c^2}.$$
4. Cho ba số thực dương $x, y, z$ thỏa $x(x + y + z) = 3yz$. Chứng minh rằng:
   $$(x + y)^3 + (x + z)^3 + 3(x + y)(y + z)(z + x) \le 5(y + z)^3.$$
5. Trong các nghiệm của hệ phương trình:
   $$\begin{cases} x^2 + y^2 = 1 \\ z^2 + t^2 = 2 \\ xt + yz \ge \sqrt{2}, \end{cases}$$
   hãy tìm nghiệm sao cho $y + t$ nhỏ nhất.
6. Cho các số dương $x, y, z$ thỏa mãn $xy = 1 + z(x + y)$. Tìm giá trị lớn nhất của biểu thức:
   $$P = \frac{2xy(1 + xy)}{(1 + x^2)(1 + y^2)} + \frac{z}{1 + z^2}.$$
7. Cho các số dương $a, b, c$ thỏa mãn $a + b + c = abc$. Chứng minh rằng:
   $$(a^2 - 1)(b^2 - 1)(c^2 - 1) \le \sqrt{(a^2 + 1)(b^2 + 1)(c^2 + 1)}.$$
8. Dãy số $\{x_n\}$ được xác định bởi công thức: $x_1 = 2, x_{n+1} = \dfrac{2 + x_n}{1 - 2x_n}, n = 1, 2, \dots$. Chứng minh rằng:
   a) $x_n \neq 0$ với mọi $n$.
   b) Dãy số này không tuần hoàn.
9. Cho các số thực $x, y, z$ thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:
   $$\frac{x}{1 - x^2} + \frac{y}{1 - y^2} + \frac{z}{1 - z^2} = \frac{4xyz}{(1 - x^2)(1 - y^2)(1 - z^2)}.$$
10. Giải hệ phương trình:
    $$\begin{cases} x + 3y = 4y^3 \\ y + 3z = 4z^3 \\ z + 3x = 4x^3. \end{cases}$$
