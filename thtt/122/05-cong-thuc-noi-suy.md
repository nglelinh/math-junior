---
layout: thtt_article
title: "Công thức nội suy"
slug: "05-cong-thuc-noi-suy"
section: "Tìm hiểu sâu hơn toán học phổ thông"
category: "Tìm hiểu sâu hơn toán học phổ thông"
author: "Phan Đức Chính"
issue: 122
month: "11–12"
year: 1981
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/122/05-cong-thuc-noi-suy/
prev_url: /thtt/122/04-ve-bai-bao-ve-cac-duong-thang-dong-quy/
next_url: /thtt/122/06-khai-niem-trong-tam-va-ung-dung-trong-hinh-hoc/
---

Trong phần lý thuyết đa thức học ở phổ thông, có một vấn đề không được đề cập đến, nhưng rất có hiệu lực để giải quyết một loạt bài toán xung quanh đa thức, đó là *công thức nội suy*, hay *công thức La-grăng-giơ*.

Lý do đơn giản của việc không đề cập đến, là công thức ấy vẫn thường được quan niệm là phức tạp. Nhưng xét cho cùng, sự phức tạp chỉ là về mặt hình thức, còn bản chất công thức thật ra cũng đơn giản.

Mục đích bài này trước hết là giới thiệu với các bạn công thức ấy, và sau đó, quan trọng hơn, minh họa cách vận dụng công thức qua phép giải vài bài toán hay và khó.

Để thấy nguồn gốc của công thức nội suy, ta hãy để ý đến hai mệnh đề sau:

**Mệnh đề 1.** *Một đa thức bậc $n$ ($n \ge 1$) không thể có hơn $n$ nghiệm phân biệt.*

Bạn đọc tự chứng minh mệnh đề này, hoặc xem cách chứng minh trong cuốn *Tài liệu đại số chuyên toán lớp 10 (cũ)*.

**Mệnh đề 2.** *Nếu hai đa thức bậc $\le n$, có giá trị trùng nhau tại $n + 1$ điểm phân biệt, thì hai đa thức ấy trùng với nhau.*

*Chứng minh.* Giả sử $f(x)$ và $g(x)$ là hai đa thức bậc $\le n$, và $x_1, x_2, \dots, x_{n+1}$ là $n + 1$ điểm khác nhau tại đó $f(x_i) = g(x_i)$ ($i = 1, 2, \dots, n + 1$). Khi đó $h(x) = f(x) - g(x)$ là một đa thức bậc $\le n$, và $h(x_i) = 0$ ($i = 1, 2, \dots, n + 1$). Nếu $h(x)$ có bậc $m \ge 1$, thì nó có $n + 1$ nghiệm phân biệt $x_1, x_2, \dots, x_{n+1}$, với $n + 1 > m$, điều này mâu thuẫn với mệnh đề 1. Vậy $h(x)$ có bậc $0$, tức là $h(x)$ là một hằng số, mà $h(x_i) = 0$, do đó $h(x) = 0$, thành thử $f(x) = g(x)$.

Từ mệnh đề 2 ta rút ra kết luận: *một đa thức bậc $n$ được hoàn toàn xác định bởi các giá trị của nó tại $n + 1$ điểm phân biệt.*

Tự nhiên nảy ra câu hỏi: biết $n + 1$ giá trị $f(x_i)$ ($i = 1, 2, \dots, n + 1$) của đa thức $f(x)$ bậc $n$ tại $n + 1$ điểm phân biệt $x_1, x_2, \dots, x_{n+1}$, làm thế nào xác định $f(x)$? Công thức nội suy trả lời cho câu hỏi đó.

Với mỗi $i = 1, 2, \dots, n + 1$, ta hãy xem đa thức bậc $n$:

$$g_i(x) = \frac{(x - x_1)\dots(x - x_{i-1})(x - x_{i+1})\dots(x - x_{n+1})}{(x_i - x_1)\dots(x_i - x_{i-1})(x_i - x_{i+1})\dots(x_i - x_{n+1})}.$$

Hiển nhiên rằng

$$g_i(x_k) = \begin{cases} 0 & \text{nếu } k \ne i, \\ 1 & \text{nếu } k = i. \end{cases}$$

Khi đó,

$$F(x) = f(x_1)g_1(x) + f(x_2)g_2(x) + \dots + f(x_{n+1})g_{n+1}(x)$$

là một đa thức bậc $\le n$, và đồng thời

$$F(x_i) = f(x_i) \quad (1 \le i \le n + 1).$$

Theo mệnh đề 2, ta có $F(x) = f(x)$, tức là

$$f(x) = \sum_{i=1}^{n+1} f(x_i)\frac{(x - x_1)\dots(x - x_{i-1})(x - x_{i+1})\dots(x - x_{n+1})}{(x_i - x_1)\dots(x_i - x_{i-1})(x_i - x_{i+1})\dots(x_i - x_{n+1})}, \tag{*}$$

hệ thức này là *công thức nội suy*.

Bây giờ ta hãy nêu vài bài toán minh họa công thức nội suy.

## Bài toán 1

**Đề bài.** Cho $a, b, c$ là ba số khác nhau. Hãy tính $A_k(x)$ ($k = 0, 1, 2, 3, 4$), với $A_k(x)$ là biểu thức xác định bởi

$$A_k(x) = a^k\frac{(x - b)(x - c)}{(a - b)(a - c)} + b^k\frac{(x - a)(x - c)}{(b - a)(b - c)} + c^k\frac{(x - a)(x - b)}{(c - a)(c - b)}. \tag{1}$$

*Giải.* Với $k = 0, 1, 2$, thì $A_k(x)$ là một đa thức bậc $\le 2$ của $x$. Lấy $f(x) = x^k$, thì ta có $f(a) = a^k = A_k(a)$, $f(b) = b^k = A_k(b)$, $f(c) = c^k = A_k(c)$, vậy theo mệnh đề 2, $f(x) = A_k(x)$, nói cách khác:

$$A_0(x) = 1, \qquad A_1(x) = x, \qquad A_2(x) = x^2.$$

Hơn nữa trong trường hợp này, ta thấy rằng vế phải của (1) chính là công thức nội suy cho các đa thức $f(x) = x^k$ ($k = 0, 1, 2$) tại $3$ điểm $a, b, c$.

Với $k = 3$, $A_3(x)$ vẫn là một đa thức bậc $\le 2$ của $x$, còn $f(x) = x^3$ là một đa thức bậc $3$, do đó không thể lập luận như trên. Nhưng nếu lấy

$$g(x) = x^3 - (x - a)(x - b)(x - c)$$

thì $g(x)$ là một đa thức bậc $\le 2$ của $x$, và ta có $g(a) = a^3 = A_3(a)$, $g(b) = b^3 = A_3(b)$, $g(c) = c^3 = A_3(c)$, vậy theo mệnh đề 2, hoặc theo công thức nội suy cho $g(x)$ tại ba điểm $a, b, c$, ta được:

$$A_3(x) = x^3 - (x - a)(x - b)(x - c) = (a + b + c)x^2 - (ab + bc + ca)x + abc.$$

Với $k = 4$, không thể xét $g(x) = x^4 - (x - a)(x - b)(x - c)$ vì đây là một đa thức bậc $4$, hoặc không thể xét $h(x) = x^4 - x(x - a)(x - b)(x - c)$ vì nói chung $h(x)$ là một đa thức bậc $3$, mặc dù cả hai đa thức này đều thỏa mãn điều kiện $g(a) = h(a) = a^4 = A_4(a)$, v.v...

Xét kỹ hơn, ta thấy $h(x) = (a + b + c)x^3 - \dots$, do đó nếu lấy

$$k(x) = h(x) - (a + b + c)(x - a)(x - b)(x - c),$$

thì $k(x)$ là một đa thức bậc $\le 2$, đồng thời

$$k(a) = h(a) = a^4 = A_4(a), \qquad k(b) = h(b) = b^4 = A_4(b), \qquad k(c) = h(c) = c^4 = A_4(c),$$

như vậy có thể kết luận:

$$A_4(x) = k(x) = x^4 - (x + a + b + c)(x - a)(x - b)(x - c).$$

## Bài toán 2

**Đề bài.** Biết rằng nếu $x$ hữu tỷ thì đa thức

$$f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n \tag{2}$$

có giá trị hữu tỷ, chứng minh rằng các hệ số $a_0, a_1, \dots, a_{n-1}, a_n$ của đa thức ấy là những số hữu tỷ.

*Giải.* Ta hãy lấy $n + 1$ số hữu tỷ tùy ý, khác nhau $x_1, x_2, \dots, x_{n+1}$. Theo giả thiết, các giá trị $f(x_i)$ ($i = 1, 2, \dots, n + 1$) là những số hữu tỷ, vì vậy trong công thức nội suy (*) biểu diễn $f(x)$, ta chỉ dùng những số hữu tỷ (ngoài biến số $x$). Khai triển vế phải của (*), rồi so sánh với vế phải của (2), ta suy ra rằng các hệ số $a_i$ ($0 \le i \le n$) là những số hữu tỷ.

Lập luận trên còn cho ta kết quả tổng quát hơn, đó là:

*Nếu một đa thức bậc $n$ có giá trị hữu tỷ tại $n + 1$ điểm hữu tỷ nào đó (chứ không cần tại mọi điểm hữu tỷ), thì các hệ số của nó là những số hữu tỷ (và do đó có giá trị hữu tỷ tại mọi điểm hữu tỷ).*

Theo dòng suy nghĩ ấy, ta hãy giải bài toán sau đây:

## Bài toán 3

**Đề bài.** Giả sử đa thức

$$f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n \tag{3}$$

có giá trị nguyên tại $n + 1$ giá trị nguyên liên tiếp nào đó của $x$. Chứng minh rằng $f(x)$ có giá trị nguyên với mọi $x$ nguyên.

*Giải.* Để việc trình bày đỡ nặng nề, ta hãy giải bài toán cho đa thức bậc hai

$$f(x) = ax^2 + bx + c.$$

Giả sử đa thức này có giá trị nguyên tại ba giá trị nguyên liên tiếp của $x$. Ký hiệu ba giá trị ấy của $x$ bởi $k - 1,\; k,\; k + 1$, với $k$ nguyên.

Áp dụng công thức nội suy cho $f(x)$ tại ba giá trị này, ta được:

$$\begin{aligned}
f(x) &= f(k - 1)\frac{(x - k)(x - k - 1)}{(k - 1 - k)(k - 1 - k - 1)} + f(k)\frac{(x - k + 1)(x - k - 1)}{(k - k + 1)(k - k - 1)} \\
     &\quad + f(k + 1)\frac{(x - k + 1)(x - k)}{(k + 1 - k + 1)(k + 1 - k)} \\
     &= f(k - 1)\frac{(x - k)(x - k - 1)}{2} - f(k)(x - k + 1)(x - k - 1) + f(k + 1)\frac{(x - k)(x - k + 1)}{2} \\
     &= f(k - 1)\frac{u(u - 1)}{2} - f(k)(u^2 - 1) + f(k + 1)\frac{u(u + 1)}{2}
\end{aligned}$$

với $u = x - k$. Nếu $x$ nguyên thì $u$ nguyên, và $u - 1, u$, cũng như $u, u + 1$ là những cặp số nguyên liên tiếp, do đó $\frac{1}{2}u(u - 1)$ và $\frac{1}{2}u(u + 1)$ là những số nguyên, mà $f(k - 1), f(k), f(k + 1)$ là những số nguyên, vậy $f(x)$ nguyên khi $x$ nguyên.

*Chú ý.* Không nên kết luận sai lầm rằng nếu $f(x)$ nguyên khi $x$ nguyên, thì ở vế phải của (3), các hệ số $a_0, a_1, \dots, a_n$ là những số nguyên.

Để kết thúc, ta hãy xem bài toán sau, phần b) bài toán này đã là đề toán thi trong số 3/1980 báo THTT.

## Bài toán 4

**Đề bài.** Cho đa thức bậc ba $f(x) = ax^3 + bx^2 + cx + d$. Biết rằng $|f(x)| \le 1$ khi $|x| \le 1$, hãy chứng minh rằng với mọi $|x| \le 1$:

- a) $|dx^3 + cx^2 + bx + a| \le 4$,
- b) $|3ax^2 + 2bx + c| \le 9$.

*Giải.* Ta giải bài toán với giả thiết nhẹ hơn, tức là không cần giả thiết $|f(x)| \le 1$ khi $|x| \le 1$ mà chỉ giả thiết:

$$|f(\pm 1)| \le 1, \qquad \left|f\left(\pm \frac{1}{2}\right)\right| \le 1$$

thì vẫn có các kết luận a) và b).

Đặt

$$A = f(-1), \quad B = f\left(-\frac{1}{2}\right), \quad C = f\left(\frac{1}{2}\right), \quad D = f(1),$$

và sử dụng công thức nội suy, ta được:

$$\begin{aligned}
f(x) &= -\frac{2}{3}A\left(x^2 - \frac{1}{4}\right)(x - 1) + \frac{4}{3}B(x^2 - 1)\left(x - \frac{1}{2}\right) \\
     &\quad - \frac{4}{3}C(x^2 - 1)\left(x + \frac{1}{2}\right) + \frac{2}{3}D\left(x^2 - \frac{1}{4}\right)(x + 1). \tag{4}
\end{aligned}$$

Đặt $f^*(x) = dx^3 + cx^2 + bx + a$, thì

$$f^*(x) = x^3 f\left(\frac{1}{x}\right),$$

vì vậy từ (4) và sử dụng hệ thức trên, ta được:

$$\begin{aligned}
f^*(x) &= -\frac{2}{3}A\left(1 - \frac{x^2}{4}\right)(1 - x) + \frac{4}{3}B(1 - x^2)\left(1 - \frac{x}{2}\right) \\
       &\quad - \frac{4}{3}C(1 - x^2)\left(1 + \frac{x}{2}\right) + \frac{2}{3}D\left(1 - \frac{x^2}{4}\right)(1 + x).
\end{aligned}$$

Từ biểu thức này, ta suy ra rằng khi $|x| \le 1$ (nhớ rằng $A, B, C, D$ có giá trị tuyệt đối không vượt quá $1$):

$$\begin{aligned}
|f^*(x)| &\le \frac{2}{3}\left(1 - \frac{x^2}{4}\right)(1 - x) + \frac{4}{3}(1 - x^2)\left(1 - \frac{x}{2}\right) \\
         &\quad + \frac{4}{3}(1 - x^2)\left(1 + \frac{x}{2}\right) + \frac{2}{3}\left(1 - \frac{x^2}{4}\right)(1 + x) \\
         &= 4 - 3x^2 \le 4.
\end{aligned}$$

Lời giải phần b) của bài toán đã được đăng trong báo *Toán học và Tuổi trẻ* số 2/1981.

Bài toán 4 là một trường hợp riêng của bài toán tổng quát:

> *Cho đa thức $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$. Biết rằng $|f(x)| \le 1$ khi $|x| \le 1$, hãy chứng minh rằng khi $|x| \le 1$:*
>
> *a) $|a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0| \le 2^{n-1}$.*
>
> *b) $|f'(x)| = |na_0 x^{n-1} + (n - 1)a_1 x^{n-2} + \dots + 2a_{n-2}x + a_{n-1}| \le n^2$.*

Thật ra các kết luận a) và b) của bài toán vẫn đúng với giả thiết nhẹ hơn: đó là

$$\left|f\left(\cos\frac{k\pi}{n}\right)\right| \le 1 \quad (k = 0, 1, 2, \dots, n).$$

Phép giải bài toán tổng quát vừa vận dụng đến công thức nội suy tổng quát (*), và vận dụng đến *đa thức Trê-bư-sép* $T_n(x)$ (xác định bởi hệ thức $T_n(\cos x) = \cos nx$).

<p style="text-align:right"><strong>PHAN ĐỨC CHÍNH</strong></p>
