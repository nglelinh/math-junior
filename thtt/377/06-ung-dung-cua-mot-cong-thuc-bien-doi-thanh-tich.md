---
layout: thtt_article
title: "Ứng dụng của một công thức biến đổi thành tích"
slug: "06-ung-dung-cua-mot-cong-thuc-bien-doi-thanh-tich"
section: "Diễn đàn dạy học toán"
author: "Tô Mạnh Hoan (GV trường THPT chuyên Thái Bình)"
issue: 377
month: "11"
year: 2008
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/377/06-ung-dung-cua-mot-cong-thuc-bien-doi-thanh-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-dddh.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong những bài toán liên quan đến phương trình bậc cao hơn hai, ta thường sử dụng phép phân tích đa thức thành nhân tử để chuyển về dạng phương trình tích, trong đó mỗi nhân tử của tích là đa thức có bậc không quá hai. Bài viết này giới thiệu một công thức biến đổi thành tích và một vài ứng dụng của nó.

## I. Nhận xét

*Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \ne 0$). Khi đó*
$$f(f(x)) - x = (f(x) - x)(a(f(x) + x) + b + 1).$$

**Thật vậy:**
$$\begin{aligned}
f(f(x)) - x &= af^2(x) + bf(x) + (f(x) - ax^2 - bx) - x \\
&= a(f^2(x) - x^2) + b(f(x) - x) + (f(x) - x) \\
&= (f(x) - x)(a(f(x) + x) + b + 1). \quad \square
\end{aligned}$$

## II. Ứng dụng

### Bài toán 1

*Giải và biện luận theo tham số $a, b$ phương trình*
$$x = a - b(a - bx^2)^2.$$

**Lời giải.**

- Với $b = 0$, phương trình (PT) trở thành $x = a$ (duy nhất) $\forall a \in \mathbb{R}$.
- Với $b \ne 0$, kí hiệu tam thức bậc hai $a - bx^2 = f(x)$. Phương trình đã cho có dạng $x = f(f(x))$
$$\Leftrightarrow (f(x) - x)(b(f(x) + x) - 1) = 0 \quad (\text{theo nhận xét})$$
$$\Leftrightarrow (bx^2 + x - a)(b^2 x^2 - bx + 1 - ab) = 0.$$

Đặt $f_1(x) = bx^2 + x - a$ với $\Delta_1 = 4ab + 1$, và $f_2(x) = b^2 x^2 - bx + 1 - ab$ với $\Delta_2 = b^2(4ab - 3)$.

**Bảng xét dấu của $\Delta_1, \Delta_2$:**

| $ab$ | $-\infty$ | $-\dfrac{1}{4}$ | | $\dfrac{3}{4}$ | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\Delta_1 = 4ab + 1$ | $-$ | $0$ | $+$ | $\mid$ | $+$ |
| $\Delta_2 = b^2(4ab - 3)$ | $-$ | $\mid$ | $-$ | $0$ | $+$ |

- Nếu $ab < -\dfrac{1}{4}$ thì PT vô nghiệm.
- Nếu $-\dfrac{1}{4} \le ab < \dfrac{3}{4}$ ($b \ne 0$) thì PT có các nghiệm là
$$x_{1,2} = \frac{-1 \pm \sqrt{4ab + 1}}{2b}.$$
- Nếu $\dfrac{3}{4} \le ab$ thì PT có các nghiệm là
$$x_{1,2} = \frac{-1 \pm \sqrt{4ab + 1}}{2b}; \qquad x_{3,4} = \frac{1 \pm \sqrt{4ab - 3}}{2b}. \quad \square$$

### Bài toán 2

*Cho $f(x) = x^2 + bx + 1$ với $b \in \left(3 ; \dfrac{7}{2}\right)$. Giải bất phương trình $f(f(x)) > x$.*

**Lời giải.** Áp dụng nhận xét, ta có
$$f(f(x)) > x \Leftrightarrow (f(x) - x)(f(x) + x + b + 1) > 0$$
$$\Leftrightarrow (x^2 + (b - 1)x + 1)(x^2 + (b + 1)x + b + 2) > 0. \qquad (1)$$

Đặt $f_1(x) = x^2 + (b - 1)x + 1$ với $\Delta_1 = (b + 1)(b - 3)$, và $f_2(x) = x^2 + (b + 1)x + b + 2$ với $\Delta_2 = b^2 - 2b - 7$.

Với $b \in \left(3 ; \dfrac{7}{2}\right)$ thì $\Delta_2 < 0$ nên $f_2(x) > 0$ với mọi $x \in \mathbb{R}$.

Do đó $(1) \Leftrightarrow f_1(x) = x^2 + (b - 1)x + 1 > 0. \qquad (2)$

Lại có, khi $b \in \left(3 ; \dfrac{7}{2}\right)$ thì $\Delta_1 > 0$. Vậy tập nghiệm của BPT đã cho là tập nghiệm của BPT $(2)$ và bằng
$$\left(-\infty ; \frac{1 - b - \sqrt{\Delta_1}}{2}\right) \cup \left(\frac{1 - b + \sqrt{\Delta_1}}{2} ; +\infty\right). \quad \square$$

### Bài toán 3

*Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \ne 0$). Biết rằng phương trình $f(x) = x$ vô nghiệm. Chứng minh rằng phương trình $f(f(x)) = x$ cũng vô nghiệm.*

**Lời giải.** Theo nhận xét, ta có
$$f(f(x)) = x \Leftrightarrow (f(x) - x)(a(f(x) + x) + b + 1) = 0 \Leftrightarrow f_1(x) \cdot f_2(x) = 0,$$
với $f_1(x) = ax^2 + (b - 1)x + c$ và $f_2(x) = a^2 x^2 + a(b + 1)x + ac + b + 1$.

Do PT $f(x) - x = 0$ vô nghiệm nên $\Delta_1 = (b - 1)^2 - 4ac < 0$ và $f_1(x) = 0$ vô nghiệm.

Suy ra $\Delta_2 = a^2(\Delta_1 - 4) < 0$ nên $f_2(x) = 0$ vô nghiệm. Vậy phương trình $f(f(x)) = x$ vô nghiệm. $\square$

Bạn có thể chứng minh điều ngược lại: Nếu phương trình $f(f(x)) = x$ vô nghiệm thì phương trình $f(x) = x$ cũng vô nghiệm.

Nếu suy nghĩ, tìm tòi sâu hơn một chút, ta có thể nêu ra và giải quyết được bài toán sau đây.

### Bài toán 4

*Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \ne 0$). Chứng minh rằng hai phương trình $f(x) = x$ và $f(f(x)) = x$ tương đương với nhau khi và chỉ khi $(b - 1)^2 \le 4(ac + 1)$.*

**Lời giải.** Biến đổi như bài toán 3 ta dẫn đến:

- Với $\Delta_1 < 4$ thì $\Delta_2 < 0 \Leftrightarrow f_2(x) = 0$ vô nghiệm. Suy ra $f(f(x)) = x \Leftrightarrow f_1(x) = 0 \Leftrightarrow f(x) = x$.
- Với $\Delta_1 = 4$ thì $\Delta_2 = 0$, PT $f_2(x) = 0$ có nghiệm kép $x_0 = -\dfrac{b + 1}{2a}$ và PT $f_1(x) = 0$ có hai nghiệm phân biệt $x_1, x_2$. Ta có $f_2(x) = a f_1(x) + (2ax + b + 1)$ (chú ý tại $x_0$: $2ax_0 + b + 1 = 0$) nên $f_2(x_0) = a f_1(x_0) + 0 = 0 \Leftrightarrow f_1(x_0) = 0$. Chứng tỏ $x_0 = x_1$ hoặc $x_0 = x_2$. Vì vậy $f(f(x)) = x \Leftrightarrow f(x) = x$.
- Khi $\Delta_1 > 4$ thì hai nghiệm $x_1, x_2$ của PT $f_1(x) = 0$ không có nghiệm nào trùng với nghiệm của $f_2(x) = 0$, tức là PT $f(f(x)) = x$ và PT $f(x) = x$ không tương đương.

Vậy PT $f(x) = x$ và PT $f(f(x)) = x$ tương đương với nhau khi và chỉ khi $\Delta_1 \le 4$ hay là $(b - 1)^2 \le 4(ac + 1)$. $\square$
