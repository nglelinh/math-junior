---
layout: thtt_article
title: "Chuỗi và ứng dụng để nghiên cứu dãy số (tiếp theo)"
slug: "04-chuoi-va-ung-dung-de-nghien-cuu-day-so"
section: "Giới thiệu về Toán học cao cấp"
author: "Đàm Văn Nhỉ"
issue: 325
month: "07"
year: 2004
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/325/04-chuoi-va-ung-dung-de-nghien-cuu-day-so/
---

*(Tiếp theo THTT số 323 tháng 5.2004)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/photos/banner-thcc.webp' | relative_url }}" alt="Chuyên mục Giới thiệu về Toán học cao cấp">
</figure>

**d)** Ta xét dãy:
$$\begin{cases} a_1 = 1,\; a_2 = -1, \\ a_n = -\left(\dfrac{a_{n-1}}{1!} + \dfrac{a_{n-2}}{2!} + \dots + \dfrac{a_1}{(n-1)!}\right),\; n \ge 3. \end{cases}$$

Tìm công thức tổng quát của $a_n$.

Ta có $a_n = 2a_n + \dfrac{a_{n-1}}{1!} + \dfrac{a_{n-2}}{2!} + \dots + \dfrac{a_1}{(n-1)!}$, $n \ge 3$.

Xét chuỗi $f(x) = a_1 x + a_2 x^2 + a_3 x^3 + \dots$. Khi đó:
$$f(x)\left[2 + \frac{x}{1!} + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots\right] = 2a_1 x + \left(2a_2 + \frac{a_1}{1!}\right)x^2 + \left(2a_3 + \frac{a_2}{1!} + \frac{a_1}{2!}\right)x^3 + \dots$$
$$= 2a_1 x + a_2 x^2 + a_3 x^3 + \dots = f(x) + x.$$

Vậy $f(x)\left(1 + \dfrac{x}{1!} + \dfrac{x^2}{2!} + \dots\right) = x$ hay $f(x) e^x = x$.
$$\Rightarrow f(x) = x e^{-x} = x\left(1 - \frac{x}{1!} + \frac{x^2}{2!} - \frac{x^3}{3!} + \dots\right)$$
$$\Rightarrow a_n = \frac{(-1)^{n-1}}{(n - 1)!},\; n \ge 2.$$

### 3. Tổng và bất đẳng thức liên quan đến dãy số

Giả sử cho dãy số $a_0, a_1, a_2, \dots$ theo một quy luật nào đấy. Vấn đề đặt ra là tổng
$$a_0 + a_1 x + a_2 x^2 + \dots$$
là hữu hạn hay vô hạn hoặc có số $\alpha$ để $a_0 + a_1 x + \dots + a_n x^n \le \alpha$ khi $|x| \le \beta$ với mọi $n$ hay không? Đây là một vấn đề khó. Khi ta có công thức tường minh tính $a_n$ thì
$$a_0 + a_1 x + a_2 x^2 + \dots$$
là hữu hạn hay vô hạn đã được xét đến trong nhiều tài liệu về giải tích. Nhưng đối với dãy mà $a_n$ chỉ biết dưới dạng truy hồi thì riêng việc tính toán cũng đã quá phức tạp. Chẳng hạn xét dãy:
$$a_1 = 1,\; a_2 = 2 \cdot 1 \cdot a_1,\; a_n = 2 \cdot 1 \cdot a_{n-1} + 3 \cdot 2 \cdot a_{n-2} + \dots + n(n - 1)a_1 \quad \text{với mọi } n \ge 3.$$

Xét chuỗi $f(x) = a_1 x + a_2 x^2 + a_3 x^3 + \dots$. Khi đó:
$$f(x)(2 \cdot 1 + 3 \cdot 2 x + 4 \cdot 3 x^2 + \dots) = (2 \cdot 1 \cdot a_1)x + (2 \cdot 1 \cdot a_2 + 3 \cdot 2 \cdot a_1)x^2 + \dots$$
$$= a_2 x + a_3 x^2 + \dots = \frac{f(x) - x}{x}.$$

Với $|x| < 1$, từ $\dfrac{1}{1 - x} = 1 + x + x^2 + \dots$ ta suy ra:
$$\frac{2}{(1 - x)^3} = 2 \cdot 1 + 3 \cdot 2 x + 4 \cdot 3 x^2 + \dots$$

Vậy:
$$f(x) \cdot \frac{2x}{(1 - x)^3} = f(x) - x \Rightarrow f(x) = \frac{x(x - 1)^3}{(x - 1)^3 + 2x}.$$

Như đã nói ở trên việc tính toán ở đây rất phức tạp.

**Các bạn hãy thử làm bài tập sau:**

Cho $a_1 = a_2 = 1$, $a_n = 1^2 a_{n-1} + 2^2 a_{n-2} + \dots + (n - 1)^2 a_1$ với mọi $n \ge 3$. Đặt $f(x) = a_1 x + a_2 x^2 + \dots$. Xét tính hữu tỉ của $f(x)$ và chỉ ra $f\left(\dfrac{1}{4}\right) = \dfrac{27}{28}$.
