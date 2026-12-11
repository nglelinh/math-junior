---
layout: thtt_article
title: "Một phương pháp chứng minh các bất đẳng thức đại số"
slug: "07-mot-phuong-phap-chung-minh-bat-dang-thuc-dai-so"
section: "Học sinh tìm tòi"
author: "Lê Hoàng Anh, Bùi Đức Hoàng, Trần Vĩnh Linh, Đặng Hữu Minh, Nguyễn Quốc Tuấn (Lớp 9A1, Trường PTCS Giảng Võ, Ba Đình, Hà Nội)"
issue: 229
month: "07"
year: 1996
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/229/07-mot-phuong-phap-chung-minh-bat-dang-thuc-dai-so/
---

Bên cạnh bất đẳng thức Cô-si quen thuộc, ta có thể chứng minh một lớp rộng các bất đẳng thức đại số chỉ bằng phép biến đổi hằng đẳng thức và hai nhận xét cơ bản:
- $a^2 \ge 0$ (đẳng thức khi $a = 0$);
- $ab \ge 0$ khi $a, b$ cùng dấu (hoặc một trong hai số bằng $0$).

Trong bài viết này, ta xét các số không âm $a, b, c$ và giả sử $a = \max(a, b, c)$.

### BĐT 1
$$a^2 + b^2 + c^2 \ge ab + bc + ca.$$

**Chứng minh.** Không mất tính tổng quát, giả sử $a \ge b \ge c$. Xét hiệu:
$$\begin{aligned}
A_1 &= (a^2 + b^2 + c^2) - (ab + bc + ca) \\
&= a(a - b) + b(b - c) - c(a - b + b - c) \\
&= (a - b)(a - c) + (b - c)^2 \ge 0.
\end{aligned}$$
Suy ra điều phải chứng minh.

### BĐT 2
$$a^3 + b^3 + c^3 \ge ab^2 + bc^2 + ca^2.$$

**Chứng minh.**
- *Trường hợp a)* $a \ge b \ge c \ge 0$ (nên $a^2 \ge b^2 \ge c^2 \ge 0$). Xét hiệu:
$$\begin{aligned}
A_2 &= (a^3 + b^3 + c^3) - (ab^2 + bc^2 + ca^2) \\
&= a(a^2 - b^2) + b(b^2 - c^2) - c(a^2 - b^2 + b^2 - c^2) \\
&= (a^2 - b^2)(a - c) + (b^2 - c^2)(b - c) \ge 0.
\end{aligned}$$
- *Trường hợp b)* $a \ge c \ge b \ge 0$ (nên $a^2 \ge c^2 \ge b^2 \ge 0$). Khi đó:
$$A_2 = (b - a)(b^2 - c^2) + (c - a)(c^2 - a^2) \ge 0.$$
Từ đó suy ra điều phải chứng minh.

### BĐT 3
$$a^4 + b^4 + c^4 \ge ab^3 + bc^3 + ca^3.$$

**Chứng minh.**
- *Trường hợp a)* $a \ge b \ge c \ge 0$ (nên $a^3 \ge b^3 \ge c^3 \ge 0$):
$$A_3 = a(a^3 - b^3) + b(b^3 - c^3) - c(a^3 - b^3 + b^3 - c^3) = (a^3 - b^3)(a - c) + (b^3 - c^3)(b - c) \ge 0.$$
- *Trường hợp b)* $a \ge c \ge b \ge 0$ (nên $a^3 \ge c^3 \ge b^3 \ge 0$):
$$A_3 = (b - a)(b^3 - c^3) + (c - a)(c^3 - a^3) \ge 0.$$

### BĐT 4
$$a^4 + b^4 + c^4 \ge a^2b^2 + b^2c^2 + c^2a^2.$$

**Chứng minh.** Giả sử $a^2 \ge b^2 \ge c^2 \ge 0$. Xét hiệu:
$$\begin{aligned}
A_4 &= (a^4 + b^4 + c^4) - (a^2b^2 + b^2c^2 + c^2a^2) \\
&= a^2(a^2 - b^2) + b^2(b^2 - c^2) - c^2(a^2 - b^2 + b^2 - c^2) \\
&= (a^2 - b^2)(a^2 - c^2) + (b^2 - c^2)^2 \ge 0.
\end{aligned}$$

### BĐT 5 (Tổng quát cho 3 số)
$$a^n + b^n + c^n \ge a^k b^{n-k} + b^k c^{n-k} + c^k a^{n-k} \qquad (n, k \in \mathbb{N},\; 0 \le k \le n).$$

**Chứng minh.**
- *Trường hợp a)* $a^k \ge b^k \ge c^k \ge 0$ và $a^{n-k} \ge b^{n-k} \ge c^{n-k} \ge 0$:
$$\begin{aligned}
A_5 &= (a^n + b^n + c^n) - (a^k b^{n-k} + b^k c^{n-k} + c^k a^{n-k}) \\
&= a^k(a^{n-k} - b^{n-k}) + b^k(b^{n-k} - c^{n-k}) - c^k(a^{n-k} - b^{n-k} + b^{n-k} - c^{n-k}) \\
&= (a^k - c^k)(a^{n-k} - b^{n-k}) + (b^k - c^k)(b^{n-k} - c^{n-k}) \ge 0.
\end{aligned}$$
- *Trường hợp b)* $a^k \ge c^k \ge b^k \ge 0$ và $a^{n-k} \ge c^{n-k} \ge b^{n-k} \ge 0$:
$$A_5 = (b^k - a^k)(b^{n-k} - c^{n-k}) + (c^k - a^k)(c^{n-k} - a^{n-k}) \ge 0.$$

### BĐT 6 (Tổng quát cho $n$ số đơn điệu)
Cho $a_1 \ge a_2 \ge \dots \ge a_n \ge 0$ (quy ước $a_{n+1} = a_1$) và $m, k \in \mathbb{N}$, $0 \le k \le m$. Khi đó:
$$\sum_{i=1}^{n} a_i^m \ge \sum_{i=1}^{n} a_i^k a_{i+1}^{m-k}.$$

**Chứng minh.** Theo giả thiết ta có $a_1^k \ge a_2^k \ge \dots \ge a_n^k \ge 0$ và $a_1^{m-k} \ge a_2^{m-k} \ge \dots \ge a_n^{m-k} \ge 0$. Xét hiệu:
$$\begin{aligned}
A_6 &= \sum_{i=1}^{n} a_i^m - \sum_{i=1}^{n} a_i^k a_{i+1}^{m-k} \\
&= \sum_{i=1}^{n-1} a_i^k(a_i^{m-k} - a_{i+1}^{m-k}) - a_n^k(a_1^{m-k} - a_n^{m-k}) \\
&= \sum_{i=1}^{n-1} (a_i^k - a_n^k)(a_i^{m-k} - a_{i+1}^{m-k}) \ge 0.
\end{aligned}$$
Từ đó suy ra điều phải chứng minh.

### Các bất đẳng thức tương tự với căn thức
Bằng phương pháp hoàn toàn tương tự, với các số không âm ta cũng chứng minh được:
- **BĐT 7:** $a^2 + b^2 + c^2 \ge \sqrt{a^3 b} + \sqrt{b^3 c} + \sqrt{c^3 a}$.
- **BĐT 8:** $a^3 + b^3 + c^3 \ge a^2\sqrt{ab} + b^2\sqrt{bc} + c^2\sqrt{ca}$.
- **BĐT 9:** $a^4 + b^4 + c^4 \ge a^3\sqrt{ab} + b^3\sqrt{bc} + c^3\sqrt{ca}$.
- **BĐT 10:** Với $a_1 \ge a_2 \ge \dots \ge a_n \ge 0$ ($a_{n+1} = a_1$):
$$\sum_{i=1}^{n} a_i^k \ge \sum_{i=1}^{n} a_i^{k-1}\sqrt{a_i a_{i+1}}.$$

Các bất đẳng thức trên vẫn đúng khi mở rộng cho lũy thừa với số mũ thực bất kì.
