---
layout: thtt_article
title: "Định lí Rolle và những áp dụng"
slug: "01-dinh-li-rolle-va-nhung-ap-dung"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đàm Văn Nhỉ (Thái Bình)"
issue: 224
month: "02"
year: 1996
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/224/01-dinh-li-rolle-va-nhung-ap-dung/
---

Trong sách "Giải tích 12" chúng ta đã được học định lí Lagrange:

> Cho hàm số $y = f(x)$ xác định và liên tục trên $[a, b]$, có $f'(x) < +\infty$ trong $(a, b)$. Khi đó có $c \in (a, b)$ để:
> $$f(b) - f(a) = f'(c)(b - a). \tag{1}$$

Trong bộ đề thi vào ĐH và CĐ cũng đã có một số bài tập mà khi giải nó ta chỉ cần vận dụng định lí trên cùng với việc đánh giá $f'(c)$. Ở đây tôi muốn cùng các bạn khai thác thêm định lí đó.

Nếu trong $(1)$ các bạn cho $f(a) = f(b)$ thì $f'(c) = 0$. Đây chính là nội dung định lí Rolle, được phát biểu như sau:

> Nếu $y = f(x)$ xác định và liên tục trên $[a, b]$, có $f'(x) < +\infty$ trong $(a, b)$, $f(a) = f(b)$ thì có $c \in (a, b)$ để $f'(c) = 0$.

Như vậy định lí Rolle là trường hợp đặc biệt của định lí Lagrange.

Định lí Rolle được vận dụng rất nhiều trong các bài toán có liên quan đến nghiệm của phương trình. Sau đây chúng ta cùng xét một số thí dụ.

### Thí dụ 1

Cho $c_0, c_1, \dots, c_n \in \mathbb{R}$ và
$$c_0 + \frac{c_1}{2} + \frac{c_2}{3} + \dots + \frac{c_n}{n+1} = c_0 + c_1 + \frac{c_2 \cdot 2^2}{3} + \dots + \frac{c_n \cdot 2^n}{n+1} = 0.$$
Chứng minh rằng phương trình $c_1 + 2c_2 x + \dots + n c_n x^{n-1} = 0$ có ít nhất một nghiệm thuộc $(0, 2)$.

**Chứng minh.** Xét đa thức
$$P(x) = c_0 x + \frac{1}{2} c_1 x^2 + \frac{1}{3} c_2 x^3 + \dots + \frac{1}{n+1} c_n x^{n+1}$$
có $P(0) = P(1) = P(2) = 0$, nên theo định lí Rolle,
$$P'(x) = c_0 + c_1 x + c_2 x^2 + \dots + c_n x^n$$
có ít nhất hai nghiệm $x_1, x_2$ với $0 < x_1 < 1 < x_2 < 2$. Từ $P'(x_1) = P'(x_2) = 0$ suy ra
$$P''(x) = c_1 + 2c_2 x + \dots + n c_n x^{n-1} = 0$$
có nghiệm $x = \alpha \in (x_1, x_2) \subset (0, 2)$.

### Thí dụ 2

Cho $P(x)$ là đa thức bậc $n$ có $n$ nghiệm thực phân biệt $x_1, x_2, \dots, x_n$. Chứng minh rằng:
$$\sum_{k=1}^{n} \frac{P''(x_k)}{P'(x_k)} = 0.$$

**Chứng minh.** Viết $P(x) = a(x - x_1)(x - x_2)\cdots(x - x_n)$, ta có:
$$P'(x) = P(x)\left(\frac{1}{x - x_1} + \frac{1}{x - x_2} + \dots + \frac{1}{x - x_n}\right).$$

Từ $P(x_1) = P(x_2) = \dots = P(x_n) = 0$, theo định lí Rolle, $P'(x) = 0$ có $n - 1$ nghiệm phân biệt $y_1, y_2, \dots, y_{n-1}$ với $x_1 < y_1 < x_2 < y_2 < x_3 < \dots < x_{n-1} < y_{n-1} < x_n$. Khi đó:
$$P''(x) = P'(x)\left(\frac{1}{x - y_1} + \frac{1}{x - y_2} + \dots + \frac{1}{x - y_{n-1}}\right).$$

Từ $0 = P'(y_j) = P(y_j)\left(\dfrac{1}{y_j - x_1} + \dfrac{1}{y_j - x_2} + \dots + \dfrac{1}{y_j - x_n}\right)$ và $P(y_j) \ne 0$, suy ra:
$$\frac{1}{y_j - x_1} + \frac{1}{y_j - x_2} + \dots + \frac{1}{y_j - x_n} = 0, \quad \forall j = 1, \dots, n-1.$$

Do đó:
$$\sum_{k=1}^{n} \frac{P''(x_k)}{P'(x_k)} = \sum_{k=1}^{n} \left(\frac{1}{x_k - y_1} + \frac{1}{x_k - y_2} + \dots + \frac{1}{x_k - y_{n-1}}\right) = \sum_{j=1}^{n-1} \left(\sum_{k=1}^{n} \frac{1}{x_k - y_j}\right) = 0.$$

### Thí dụ 3

Cho $x_1, x_2, \dots, x_n > 0$ và đặt
$$s_1 = \sum_{i=1}^{n} x_i, \quad s_2 = \sum_{1 \le i < j \le n} x_i x_j, \quad s_3 = \sum_{1 \le i < j < k \le n} x_i x_j x_k, \quad \dots, \quad s_n = x_1 x_2 \cdots x_n$$
là các hàm đối xứng cơ bản của $x_1, x_2, \dots, x_n$. Chứng minh rằng:
$$\frac{s_1}{C_n^1} \ge \sqrt{\frac{s_2}{C_n^2}} \ge \sqrt[3]{\frac{s_3}{C_n^3}} \ge \dots \ge \sqrt[n]{\frac{s_n}{C_n^n}}.$$

**Chứng minh.** Ta chứng minh bằng phương pháp quy nạp theo $n$.

Với $n = 1$, bất đẳng thức đúng.

Giả sử bất đẳng thức đúng cho $n - 1$. Ta giả thiết $0 < x_1 < x_2 < \dots < x_n$ (trường hợp có các số bằng nhau suy ra nhờ tính liên tục hoặc quy nạp tương tự). Xét đa thức:
$$P(x) = (x - x_1)(x - x_2)\cdots(x - x_n) = x^n - s_1 x^{n-1} + s_2 x^{n-2} - \dots + (-1)^n s_n$$
có $n$ nghiệm $x_1, x_2, \dots, x_n$. Theo định lí Rolle,
$$P'(x) = n x^{n-1} - (n-1) s_1 x^{n-2} + (n-2) s_2 x^{n-3} - (n-3) s_3 x^{n-4} + \dots + (-1)^{n-1} s_{n-1}$$
có $n - 1$ nghiệm $y_1, y_2, \dots, y_{n-1}$ với $x_1 < y_1 < x_2 < y_2 < \dots < x_{n-1} < y_{n-1} < x_n$.

Khi đó $\dfrac{n-1}{n} s_1, \, \dfrac{n-2}{n} s_2, \, \dots, \, \dfrac{s_{n-1}}{n}$ là các hàm cơ bản của $y_1, y_2, \dots, y_{n-1}$. Theo giả thiết quy nạp, ta có:
$$\frac{(n-1)s_1}{n C_{n-1}^1} \ge \sqrt{\frac{(n-2)s_2}{n C_{n-1}^2}} \ge \dots \ge \sqrt[n-1]{\frac{s_{n-1}}{n C_{n-1}^{n-1}}}$$
hay
$$\frac{s_1}{C_n^1} \ge \sqrt{\frac{s_2}{C_n^2}} \ge \dots \ge \sqrt[n-1]{\frac{s_{n-1}}{C_n^{n-1}}}.$$

Mặt khác, theo bất đẳng thức Côsi cho $\dfrac{1}{x_1}, \dfrac{1}{x_2}, \dots, \dfrac{1}{x_n}$:
$$\frac{\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_n}}{n} \ge \frac{1}{\sqrt[n]{x_1 x_2 \cdots x_n}} \Rightarrow \frac{(x_1 x_2 \cdots x_n)\left(\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_n}\right)}{n} \ge \sqrt[n]{(x_1 x_2 \cdots x_n)^{n-1}}$$
$$\Rightarrow \sqrt[n-1]{\frac{s_{n-1}}{C_n^{n-1}}} \ge \sqrt[n]{\frac{s_n}{C_n^n}} \quad (\text{đpcm}).$$

### Thí dụ 4

Cho $f(x) = (r_1 - x)(r_2 - x)(r_3 - x)$. Chứng minh rằng với mọi $0 < a < b$ có $c \in (a, b)$ để:
$$\begin{vmatrix} r_1 & a & a \\ b & r_2 & a \\ b & b & r_3 \end{vmatrix} = f(c) - c f'(c).$$

**Chứng minh.** Xét định thức
$$D(x) = \begin{vmatrix} r_1 + x & a + x & a + x \\ b + x & r_2 + x & a + x \\ b + x & b + x & r_3 + x \end{vmatrix} = \begin{vmatrix} r_1 + x & a - r_1 & a - r_1 \\ b + x & r_2 - b & a - b \\ b + x & 0 & r_3 - b \end{vmatrix}$$
là hàm bậc nhất của $x$, nên $D(x) = D(0) + xA$.

Khi $x = -a$ và $x = -b$, ta có:
$$\begin{cases} D(0) - aA = D(-a) = (r_1 - a)(r_2 - a)(r_3 - a) = f(a) \\ D(0) - bA = D(-b) = (r_1 - b)(r_2 - b)(r_3 - b) = f(b) \end{cases} \Rightarrow D(0) = \frac{b f(a) - a f(b)}{b - a}.$$

Xét hàm số
$$F(x) = \frac{f(x)}{x} - \frac{f(a)}{a} - \frac{\dfrac{f(b)}{b} - \dfrac{f(a)}{a}}{\dfrac{1}{b} - \dfrac{1}{a}}\left(\frac{1}{x} - \frac{1}{a}\right).$$
Khi đó $F(a) = F(b) = 0$. Theo định lí Rolle, có $c \in (a, b)$ để $F'(c) = 0$, hay:
$$\frac{c f'(c) - f(c)}{c^2} - \frac{a f(b) - b f(a)}{a - b}\left(-\frac{1}{c^2}\right) = 0 \Rightarrow \frac{b f(a) - a f(b)}{b - a} = f(c) - c f'(c) \quad (\text{đpcm}).$$

### Bài tập tự luyện

Cho $P(x)$ là đa thức bậc $n$ có $n$ nghiệm thực phân biệt, $c$ là số dương và tập tất cả các số $x$ để $\dfrac{P'(x)}{P(x)} > c$ là hợp của một số hữu hạn khoảng không giao nhau. Chứng minh rằng tổng độ dài $l$ các khoảng ấy bằng $\dfrac{n}{c}$.
