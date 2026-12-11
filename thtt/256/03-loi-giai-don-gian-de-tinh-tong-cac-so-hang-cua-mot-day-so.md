---
layout: thtt_article
title: "Lời giải đơn giản để tính tổng các số hạng của một dãy số"
slug: "03-loi-giai-don-gian-de-tinh-tong-cac-so-hang-cua-mot-day-so"
section: "Học sinh tìm tòi"
author: "Hoàng Hà (9A THCS Vĩnh Yên – Vĩnh Phúc) & Lời Tòa soạn"
issue: 256
month: "10"
year: 1998
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/256/03-loi-giai-don-gian-de-tinh-tong-cac-so-hang-cua-mot-day-so/
---

## Bài toán và lời giải của bạn Hoàng Hà

**Bài toán:** Tính tổng:
$$A = 1\cdot 2 + 2\cdot 3 + 3\cdot 4 + \dots + n(n + 1).$$

Với bài toán này, các bạn học sinh THCS cũng như ở một số tài liệu thường đưa cách giải sau:

Ta có:
$$\begin{aligned}
A &= 1(1 + 1) + 2(2 + 1) + 3(3 + 1) + \dots + n(n + 1) \\
  &= 1^2 + 1 + 2^2 + 2 + 3^2 + 3 + \dots + n^2 + n \\
  &= (1 + 2 + 3 + \dots + n) + (1^2 + 2^2 + 3^2 + \dots + n^2).
\end{aligned}$$

Ta biết rằng:
$$S_1 = 1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2} \tag{1}$$
$$S_2 = 1^2 + 2^2 + 3^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}. \tag{2}$$

Do đó:
$$A = S_1 + S_2 = \frac{n(n + 1)}{2} + \frac{n(n + 1)(2n + 1)}{6} = \frac{n(n + 1)(2n + 1 + 3)}{6} = \frac{n(n + 1)(n + 2)}{3}.$$

Ở cách giải trên đã phải sử dụng đến $2$ công thức $(1)$ và $(2)$ mà chưa được chứng minh qua các tài liệu sách giáo khoa phổ thông. Chính vì vậy mà việc chứng minh $2$ công thức $(1)$ và $(2)$ tạo cho lời giải trên khá dài.

Sau đây là lời giải khá đơn giản mà không cần sử dụng đến công thức $(1)$ và $(2)$:

Ta có:
$$\begin{aligned}
A &= 1\cdot 2 + 2\cdot 3 + \dots + n(n + 1) \\
\implies A\cdot 3 &= 1\cdot 2\cdot 3 + 2\cdot 3\cdot 3 + \dots + n(n + 1)\cdot 3 \\
&= 1\cdot 2(3 - 0) + 2\cdot 3(4 - 1) + \dots + n(n + 1)\bigl[(n + 2) - (n - 1)\bigr] \\
&= 1\cdot 2\cdot 3 - 0\cdot 1\cdot 2 + 2\cdot 3\cdot 4 - 1\cdot 2\cdot 3 + \dots + n(n + 1)(n + 2) - (n - 1)n(n + 1) \\
&= n(n + 1)(n + 2) \\
\implies A &= \frac{n(n + 1)(n + 2)}{3}.
\end{aligned}$$

*— Hoàng Hà (9A THCS Vĩnh Yên – Vĩnh Phúc)*

## Lời Tòa soạn

Để tìm công thức của tổng các số hạng một dãy số sắp xếp theo một quy luật tương đối đơn giản, bạn Hoàng Hà đã sử dụng *phương pháp thay thế mỗi số hạng của tổng bằng hiệu $2$ số hạng của một dãy số khác* (nếu mỗi số hạng là một tích thì thay thế một thừa số bằng hiệu $2$ số rồi biến đổi số hạng chứa tích thành hiệu $2$ số hạng của dãy số khác). Phương pháp đó có dạng tổng quát như sau:

Cho dãy số $u_1 = f(1),\; u_2 = f(2),\; \dots,\; u_k = f(k),\; \dots$ ($k \in \mathbb{N}^*$). Cần tính $S_n = f(1) + f(2) + \dots + f(n)$. Nếu có thể biến đổi $f(k)$ thành hiệu của $2$ số hạng liên tiếp của một dãy số mới, nghĩa là $f(k) = g(k + 1) - g(k)$ ($k = 1, 2, \dots, n$) thì có thể tìm được công thức tính tổng của dãy $f(k)$ như sau:
$$\begin{aligned}
S_n &= f(1) + f(2) + \dots + f(n - 1) + f(n) \\
    &= \bigl(g(2) - g(1)\bigr) + \bigl(g(3) - g(2)\bigr) + \dots + \bigl(g(n) - g(n - 1)\bigr) + \bigl(g(n + 1) - g(n)\bigr) \\
    &= g(n + 1) - g(1).
\end{aligned}$$

Có thể áp dụng phương pháp này để tính một số tổng dưới đây:

### Ví dụ 1
$S_1 = 1 + 2 + 3 + \dots + (n - 1) + n$, suy ra:
$$\begin{aligned}
2S_1 &= 1\cdot 2 + 2\cdot 2 + 3\cdot 2 + \dots + (n - 1)\cdot 2 + n\cdot 2 \\
     &= 1\cdot(2 - 0) + 2\cdot(3 - 1) + 3\cdot(4 - 2) + \dots + (n - 1)\bigl(n - (n - 2)\bigr) + n\bigl((n + 1) - (n - 1)\bigr) \\
     &= n(n + 1)
\end{aligned}$$
suy ra $S_1 = \dfrac{n(n + 1)}{2}$.

### Ví dụ 2
$$\begin{aligned}
S_2 &= 1^2 + 2^2 + 3^2 + \dots + (n - 1)^2 + n^2 \\
    &= 1(2 - 1) + 2(3 - 1) + 3(4 - 1) + \dots + (n - 1)(n - 1) + n\bigl((n + 1) - 1\bigr) \\
    &= \bigl(1\cdot 2 + 2\cdot 3 + 3\cdot 4 + \dots + (n - 1)n + n(n + 1)\bigr) - (1 + 2 + 3 + \dots + n) \\
    &= A - S_1 = \frac{n(n + 1)(n + 2)}{3} - \frac{n(n + 1)}{2} \\
    &= n(n + 1)\left(\frac{n + 2}{3} - \frac{1}{2}\right) = \frac{n(n + 1)(2n + 1)}{6}.
\end{aligned}$$

Mặt khác nhờ mối liên hệ giữa hai dãy số $f(k) = g(k + 1) - g(k)$ ($k = 1, 2, \dots, n$) có thể biểu diễn công thức $g(n)$ bằng một tổng các số hạng của dãy số $f(k)$ như sau:
$$\begin{aligned}
T &= g(1) + g(2) + g(3) + \dots + g(n) \\
T &= \phantom{g(1) + {}} g(1) + g(2) + \dots + g(n - 1) + g(n).
\end{aligned}$$

Trừ từng vế hai đẳng thức trên theo từng cột được:
$$0 = g(1) + \bigl(g(2) - g(1)\bigr) + \bigl(g(3) - g(2)\bigr) + \dots + \bigl(g(n) - g(n - 1)\bigr) - g(n)$$
hay $S_{n-1} = f(1) + f(2) + \dots + f(n - 1) = g(n) - g(1)$.

Chú ý rằng ở đây không cần biết công thức của tổng $T$ mà điều mới là biết được công thức của tổng $S_n$.

### Ví dụ 3
$$\begin{aligned}
T &= 1\cdot 2 + 2\cdot 3 + 3\cdot 4 + \dots + n(n + 1) \\
T &= \phantom{1\cdot 2 + {}} 1\cdot 2 + 2\cdot 3 + \dots + (n - 1)n + n(n + 1).
\end{aligned}$$

Trừ từng vế hai đẳng thức trên theo từng cột được:
$$0 = 1\cdot 2 + 2\cdot 2 + 3\cdot 2 + \dots + n\cdot 2 - n(n + 1) \implies n(n + 1) = 2(1 + 2 + 3 + \dots + n)$$
hay $S_1 = 1 + 2 + 3 + \dots + n = \dfrac{n(n + 1)}{2}$.

### Ví dụ 4
$$\begin{aligned}
S_2 &= 1^2 + 2^2 + 3^2 + \dots + n^2 \\
S_2 &= \phantom{1^2 + {}} 1^2 + 2^2 + \dots + (n - 1)^2 + n^2.
\end{aligned}$$

Trừ từng vế hai đẳng thức trên theo từng cột được:
$$\begin{aligned}
0 &= 1 + (2^2 - 1^2) + (3^2 - 2^2) + \dots + \bigl(n^2 - (n - 1)^2\bigr) - n^2 \\
\implies n^2 &= 1 + (2 - 1)(2 + 1) + (3 - 2)(3 + 2) + \dots + 1\cdot\bigl(n + (n - 1)\bigr)
\end{aligned}$$
hay $1 + 3 + 5 + \dots + (2n - 1) = n^2$.

Bạn đọc hãy thử áp dụng hai phương pháp trên để tìm ra các công thức của tổng các số hạng của dãy số khác.
