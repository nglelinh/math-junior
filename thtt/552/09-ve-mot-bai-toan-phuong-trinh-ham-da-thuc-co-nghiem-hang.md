---
layout: thtt_article
title: "Về một bài toán phương trình hàm đa thức có nghiệm hằng"
slug: "09-ve-mot-bai-toan-phuong-trinh-ham-da-thuc-co-nghiem-hang"
section: "Bạn đọc tìm tòi"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 552
month: 6
year: 2023
magazine_pages: "39–41"
pages: "39–41"
lang: vi
permalink: /thtt/552/09-ve-mot-bai-toan-phuong-trinh-ham-da-thuc-co-nghiem-hang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kỳ thi **Austrian – Polish – Competition 1996**, có bài toán phương trình hàm đa thức khá thú vị sau:

> *Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn*
> $$P(x^2 + 1) = P^2(x) - 1, \quad \forall x \in \mathbb{R},$$
> *trong đó $P^2(x) = (P(x))^2$.*

Bài toán này có thể được giải bằng cách xây dựng dãy nghiệm của đa thức. Ở đây, chúng tôi xin đưa ra lời giải cho bài toán này như sau.

**Lời giải.** Giả sử tồn tại đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn phương trình đã cho. Ta xét hai trường hợp:

1) Nếu $\deg P = 0$ thì $P(x) = c$, suy ra:
$$c = c^2 - 1 \iff c^2 - c - 1 = 0 \iff c = \frac{1 \pm \sqrt{5} }{2}.$$

2) Nếu $\deg P \ge 1$. Xét phương trình:
$$x^2 + 1 = x \iff x^2 - x + 1 = 0 \iff x = x_0 = \frac{1 \pm i\sqrt{3} }{2}.$$
Thay $x = x_0$ vào phương trình đã cho thì $P(x_0) = c$. Đặt $P(x) = (x - x_0)^n Q(x) + c$ với $Q(x_0) \neq 0$, $n \in \mathbb{N}^*$. Thay vào phương trình đã cho, ta được:
$$\begin{aligned}
(x^2 + 1 - x_0)^n Q(x^2 + 1) + c &= \left[(x - x_0)^n Q(x) + c\right]^2 - 1, \quad \forall x \in \mathbb{R} \\
\iff \left[x^2 + 1 - (x_0^2 + 1)\right]^n Q(x^2 + 1) + c &= (x - x_0)^{2n} Q^2(x) + 2c(x - x_0)^n Q(x) + c^2 - 1, \quad \forall x \in \mathbb{R} \\
\iff (x - x_0)^n (x + x_0)^n Q(x^2 + 1) &= (x - x_0)^{2n} Q^2(x) + 2c(x - x_0)^n Q(x) + c^2 - c - 1, \quad \forall x \in \mathbb{R} \\
\iff (x - x_0)^n (x + x_0)^n Q(x^2 + 1) &= (x - x_0)^{2n} Q^2(x) + 2c(x - x_0)^n Q(x), \quad \forall x \in \mathbb{R} \\
\implies (x + x_0)^n Q(x^2 + 1) &= (x - x_0)^n Q^2(x) + 2cQ(x), \quad \forall x \in \mathbb{R},\ x \neq x_0 \\
\implies (x + x_0)^n Q(x^2 + 1) &= (x - x_0)^n Q^2(x) + 2cQ(x), \quad \forall x \in \mathbb{R}.
\end{aligned}$$
Cho $x = x_0$, ta có:
$$(2x_0)^n Q(x_0^2 + 1) = 2c Q(x_0) \iff 2^n x_0^n Q(x_0) = 2c Q(x_0) \iff (1 \pm i\sqrt{3})^n = 1 \pm \sqrt{5}$$
(do $Q(x_0) \neq 0$). Đẳng thức cuối cùng cho thấy không tồn tại số $n \in \mathbb{N}^*$ nào thỏa mãn.

**Kết luận:** Tất cả các đa thức cần tìm là:
$$P(x) = \frac{1 + \sqrt{5} }{2}; \qquad P(x) = \frac{1 - \sqrt{5} }{2}.$$

*Nhận xét.* Mấu chốt của cách giải này là đẳng thức $(1 \pm i\sqrt{3})^n = 1 \pm \sqrt{5}$ không có nghiệm $n \in \mathbb{N}^*$ và do đó bài toán chỉ có nghiệm là các đa thức hằng.

Trong quá trình giảng dạy và tìm tòi, suy nghĩ, chúng tôi nhận thấy có thể mở rộng bài toán trên theo các hướng sau:

## Hướng thứ nhất. Thay $x^2 + 1$ bởi một tam thức bậc hai đầy đủ $ax^2 + bx + c$

**Bài toán 1.** Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn:
$$P^2(x) = P(x^2 + 2x - 3) + 1, \quad \forall x \in \mathbb{R}.$$

**Lời giải.** Ta xét hai trường hợp sau:

1) Nếu $\deg P = 0$ thì $P(x) = c$, suy ra:
$$c = c^2 - 1 \iff c^2 - c - 1 = 0 \iff c = \frac{1 \pm \sqrt{5} }{2}.$$

2) Nếu $\deg P \ge 1$. Xét phương trình:
$$x = x^2 + 2x - 3 \iff x^2 + x - 3 = 0 \iff x = x_0 = \frac{-1 \pm \sqrt{13} }{2}.$$
Suy ra $P(x_0) = c$. Đặt $P(x) = (x - x_0)^n Q(x) + c$ với $Q(x_0) \neq 0$, $n \in \mathbb{N}^*$. Thay vào phương trình đã cho, làm tương tự như bài toán trên, ta được:
$$\begin{aligned}
\left[(x - x_0)^n Q(x) + c\right]^2 &= (x^2 + 2x - 3 - x_0)^n Q(x^2 + 2x - 3) + c + 1, \quad \forall x \in \mathbb{R} \\
\implies (x - x_0)^n Q^2(x) + 2cQ(x) &= (x + x_0 + 2)^n Q(x^2 + 2x - 3), \quad \forall x \in \mathbb{R}.
\end{aligned}$$
Cho $x = x_0$, ta có:
$$2cQ(x_0) = 2^n (x_0 + 1)^n Q(x_0^2 + 2x_0 - 3) \iff 2cQ(x_0) = 2^n (x_0 + 1)^n Q(x_0) \iff 2c = 2^n (x_0 + 1)^n. \tag{*}$$
Với $c = \dfrac{1 \pm \sqrt{5} }{2}$ và $x_0 = \dfrac{-1 \pm \sqrt{13} }{2}$ ta thấy $(*)$ không xảy ra.

**Kết luận:** Tất cả các đa thức cần tìm là:
$$P(x) = \frac{1 + \sqrt{5} }{2}; \qquad P(x) = \frac{1 - \sqrt{5} }{2}.$$

## Hướng thứ hai. Nâng bậc của phương trình

**Bài toán 2.** Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
$$(P(x) - 6)^3 = P(x^3 + x - 1), \quad \forall x \in \mathbb{R}.$$

**Lời giải.**

1) Nếu $P(x) = c$ thì
$$(c - 6)^3 = c \iff (c - 8)\left[(c - 5)^2 + 2\right] = 0 \iff c = 8.$$

2) Nếu $\deg P(x) \ge 1$, xét phương trình:
$$x = x^3 + x - 1 \iff x = x_0 = 1.$$
Suy ra $P(x_0) = c$. Đặt $P(x) = (x - x_0)^n Q(x) + c$, với $Q(x_0) \neq 0$, $n \in \mathbb{N}^*$. Thay vào phương trình đã cho và biến đổi như các bài toán trên, ta được:
$$(x - x_0)^{2n} Q^3(x) + 3(c - 6)(x - x_0)^n Q^2(x) + 3(c - 6)^2 Q(x) = (x^2 + xx_0 + x_0^2 + 1)^n Q(x^3 + x - 1), \quad \forall x \in \mathbb{R}.$$
Thay $x$ bởi $x_0$, ta được:
$$3(c - 6)^2 Q(x_0) = (3x_0^2 + 1)^n Q(x_0^3 + x_0 - 1) \implies 3(c - 6)^2 = (3x_0^2 + 1)^n \implies 12 = 4^n.$$
Đẳng thức cuối cùng là vô lý với $n \in \mathbb{N}^*$.

**Kết luận:** Đa thức cần tìm là $P(x) = 8$, $\forall x \in \mathbb{R}$.

## Hướng thứ ba. Nâng bậc của phương trình và thay $x$ bởi các đa thức bậc cao khác nhau

**Bài toán 3.** Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
$$P^3(x) - \frac{3}{2} P^2(2x - 1) = P(x^3 + x - 1), \quad \forall x \in \mathbb{R}.$$

**Lời giải.**

1) Nếu $P(x) = c$ thì
$$c^3 - \frac{3}{2}c^2 = c \iff c(c - 2)(2c + 1) = 0 \iff c = 0,\ c = 2,\ c = -\frac{1}{2}.$$

2) Nếu $\deg P(x) \ge 1$, xét hệ phương trình
$$\begin{cases} x = 2x - 1 \\ x = x^3 + x - 1 \end{cases} \iff x = x_0 = 1.$$
Suy ra $P(x_0) = c$. Đặt $P(x) = (x - x_0)^n Q(x) + c$, với $Q(x_0) \neq 0$, $n \in \mathbb{N}^*$. Thay vào phương trình đã cho, ta được:
$$\begin{aligned}
2\left[(x - x_0)^n Q(x) + c\right]^3 - 3\left[(2x - 1 - x_0)^n Q(2x - 1) + c\right]^2 &= 2\left[(x^3 + x - 1 - x_0)^n Q(x^3 + x - 1) + c\right], \quad \forall x \in \mathbb{R} \\
\implies 2(x - x_0)^{2n} Q^3(x) + 6c(x - x_0)^n Q^2(x) + 6c^2 Q(x) &- 3 \cdot 4^n (x - x_0)^n Q^2(2x - 1) - 6c \cdot 2^n Q(2x - 1) \\
&= 2(x^2 + xx_0 + x_0^2 + 1)^n Q(x^3 + x - 1), \quad \forall x \in \mathbb{R}.
\end{aligned}$$
Thay $x$ bởi $x_0$, ta được:
$$6c^2 Q(x_0) - 6c \cdot 2^n Q(2x_0 - 1) = 2(3x_0^2 + 1) Q(x_0^3 + x_0 - 1) \implies 3c^2 - 3c \cdot 2^n = 3x_0^2 + 1. \tag{*}$$
Với $c = 0$, $c = 2$, $c = -\dfrac{1}{2}$ và $x_0 = 1$ thì đẳng thức $(*)$ không tồn tại $n \in \mathbb{N}^*$.

**Kết luận:** Tất cả các đa thức cần tìm là:
$$P(x) = 0, \quad P(x) = 2, \quad P(x) = -\frac{1}{2}.$$

Như vậy, bằng cách làm tương tự, bạn đọc có thể tự sáng tác cho mình những bài toán hay để phục vụ công tác giảng dạy, bồi dưỡng học sinh giỏi hiệu quả. Chúc các bạn thành công. Cuối cùng là một số bài tập tự luyện.

## BÀI TẬP LUYỆN TẬP

1. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
   $$2P^2(x) - 3 = -P(x^2 - 1), \quad \forall x \in \mathbb{R}.$$
2. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
   $$P(2x^2 - 1) = \frac{P^2(x)}{2} - 1, \quad \forall x \in \mathbb{R}.$$
3. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
   $$P^2(x) - 1 = 2P(x^2 - 3), \quad \forall x \in \mathbb{R}.$$
4. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
   $$P(x^2 + 2x - 3) = 4P^2(x) - 3, \quad \forall x \in \mathbb{R}.$$
5. Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn
   $$(P(x) + 24)^3 = P(x^3 - x + 1), \quad \forall x \in \mathbb{R}.$$
