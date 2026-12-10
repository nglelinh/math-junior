---
layout: thtt_article
title: "Sử dụng yếu tố phụ trong việc giải bài toán đại số"
slug: "01-su-dung-yeu-to-phu-dai-so"
section: "Dành cho các bạn Trung học Cơ sở"
author: "Lê Quốc Hán (Nghệ An)"
issue: 211
month: 1
year: 1995
magazine_pages: "1"
lang: vi
permalink: /thtt/211/01-su-dung-yeu-to-phu-dai-so/
---

Trong tác phẩm *«Giải bài toán như thế nào»*, Pô-li-a cho rằng: yếu tố phụ như một *nhịp cầu* để nối *bài toán cần tìm ra cách giải* với *bài toán đã biết cách giải*.

Ta hãy xét thí dụ sau đây.

### Thí dụ 1
Đơn giản biểu thức:

$$(a + b + c)^3 + (a - b - c)^3 + (b - c - a)^3 + (c - a - b)^3.$$

Giải bài toán này bằng cách khai triển và ước lược các số hạng là một phương pháp thủ công và kém hấp dẫn. Tuy nhiên, nếu để ý tổng các biểu thức dưới dấu lũy thừa bằng $0$, ta đưa vào *ba biến phụ*:

$$a - b - c = x, \qquad b - c - a = y, \qquad c - a - b = z$$

thì $a + b + c = -(x + y + z)$ và sử dụng hằng đẳng thức quen thuộc:

$$-(x + y + z)^3 + x^3 + y^3 + z^3 = -3(x + y)(y + z)(z + x)$$

ta có kết quả biểu thức là $24abc$.

Từ phương pháp trên, bạn hãy giải các bài tập sau:

- **Bài tập 1:** Chứng minh $(a + b + c)^p + (a - b - c)^p + (b - c - a)^p + (c - a - b)^p$ chia hết cho $8pabc$ với $p$ là số nguyên tố lẻ.
- **Bài tập 2(a):** Chứng minh $(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a)$.
  *Chỉ dẫn:* Đặt $a - b = x$, $b - c = y \Rightarrow c - a = -(x + y)$.
- **Bài tập 2(b):** Chứng minh $(a - b)^p + (b - c)^p + (c - a)^p$ chia hết cho $p(a - b)(b - c)(c - a)$ với $p$ là số nguyên tố lẻ.

---

Trong nhiều bài toán đại số, việc đưa yếu tố phụ còn có tác dụng như một chiếc đòn bẩy, giúp ta giải bài toán nhẹ nhàng hơn.

### Thí dụ 2
Giải hệ phương trình:

$$\begin{cases} \dfrac{x_1 - a_1}{b_1} = \dfrac{x_2 - a_2}{b_2} = \dfrac{x_3 - a_3}{b_3} = \dots = \dfrac{x_n - a_n}{b_n} \\ x_1 + x_2 + \dots + x_n = c \end{cases}$$

với $b_1, b_2, \dots, b_n$ là các tham số khác không và $b_1 + b_2 + \dots + b_n \neq 0$.

**Giải:** Đặt thêm biến phụ:

$$\frac{x_1 - a_1}{b_1} = \frac{x_2 - a_2}{b_2} = \dots = \frac{x_n - a_n}{b_n} = t$$

thì $x_i = tb_i + a_i \Rightarrow \sum_{i=1}^n x_i = \sum_{i=1}^n a_i + t\sum_{i=1}^n b_i$

$$\Rightarrow c = \sum_{i=1}^n a_i + t\sum_{i=1}^n b_i \Rightarrow t = \left(c - \sum_{i=1}^n a_i\right) \Big/ \sum_{i=1}^n b_i$$

$$\Rightarrow x_i = a_i + b_i \left(c - \sum_{i=1}^n a_i\right) \Big/ \sum_{i=1}^n b_i.$$

Bạn hãy sử dụng phương pháp trên để giải các bài tập sau:

- **Bài tập 3:** Cho $a, b, c, d$ là các số dương và $\dfrac{a}{b} = \dfrac{c}{d}$. Hãy trục căn khỏi mẫu thức của biểu thức sau:

$$\frac{1}{\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{d}}.$$

- **Bài tập 4:** Cho $\dfrac{a}{A} = \dfrac{b}{B} = \dfrac{c}{C} = \dfrac{d}{D}$ (các số dương). Chứng minh:

$$\sqrt{aA} + \sqrt{bB} + \sqrt{cC} + \sqrt{dD} = \sqrt{(a + b + c + d)(A + B + C + D)}.$$

---

Đối với những bài toán phức tạp, nhiều khi ta không chỉ phải đưa vào các biến phụ mà còn phải đưa vào các *hàm phụ*.

Xét thí dụ phức tạp sau:

### Thí dụ 3
Giải hệ phương trình:

$$\begin{cases}
\dfrac{x}{a - p} + \dfrac{y}{b - p} + \dfrac{z}{c - p} = 1 \\[8pt]
\dfrac{x}{a - q} + \dfrac{y}{b - q} + \dfrac{z}{c - q} = 1 \\[8pt]
\dfrac{x}{a - r} + \dfrac{y}{b - r} + \dfrac{z}{c - r} = 1
\end{cases}$$

trong đó $a, b, c, p, q, r$ đôi một khác nhau.

Chắc chắn các bạn sẽ không thú vị gì khi giải hệ trên bằng các phương pháp thông thường (phương pháp thế, phương pháp cộng đại số...). Ta hãy xét hàm phụ sau:

$$f(X) = \frac{x}{a - X} + \frac{y}{b - X} + \frac{z}{c - X} - 1 = \frac{g(X)}{(a - X)(b - X)(c - X)}$$

trong đó $g(X)$ là hàm đa thức bậc ba của $X$ với hệ số bậc cao nhất bằng $1$ (hoặc xét $g(X)$ bậc ba với hệ số của $X^3$ bằng $1$ vì $(a-X)(b-X)(c-X) = -X^3 + \dots$, nên $-1 \cdot (a-X)(b-X)(c-X) = X^3 + \dots$).

Theo giả thiết: $f(p) = f(q) = f(r) = 0$ nên $g(p) = g(q) = g(r) = 0$. Suy ra:

$$g(X) = (X - p)(X - q)(X - r)$$

tức là:

$$f(X) = \frac{(X - p)(X - q)(X - r)}{(a - X)(b - X)(c - X)}. \tag{1}$$

Nhân hai vế của $(1)$ với $a - X$, ta được:

$$x + (a - X)\left(\frac{y}{b - X} + \frac{z}{c - X} - 1\right) = \frac{(X - p)(X - q)(X - r)}{(b - X)(c - X)}$$

rồi cho $X = a$, ta có:

$$x = \frac{(a - p)(a - q)(a - r)}{(b - a)(c - a)} = \frac{(a - p)(a - q)(a - r)}{(a - b)(a - c)}.$$

*(Chú thích: trong bản in gốc viết $g(X) = -(X - p)(X - q)(X - r)$ do lấy dấu âm phía trước, dẫn đến dấu «$-$» ở các biểu thức $x, y, z$; khi rút gọn đúng dấu ta thu được biểu thức dương như trên.)*

Tương tự:

$$y = \frac{(b - p)(b - q)(b - r)}{(b - a)(b - c)}, \qquad z = \frac{(c - p)(c - q)(c - r)}{(c - a)(c - b)}.$$

Mời bạn hãy giải tiếp bài tập sau theo phương pháp trên:

- **Bài tập 5:** Cho $a, b, p, q$ đôi một khác nhau. Giải hệ:

$$\begin{cases}
\dfrac{x}{a - p} + \dfrac{y}{b - p} = 1 \\[8pt]
\dfrac{x}{a - q} + \dfrac{y}{b - q} = 1.
\end{cases}$$

Tổng quát hóa cho trường hợp hệ có $n$ ẩn.
