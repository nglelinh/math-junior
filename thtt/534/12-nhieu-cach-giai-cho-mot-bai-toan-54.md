---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 54 & Bài toán 56)"
slug: nhieu-cach-giai-cho-mot-bai-toan-54
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh, Lê Mai, Đào Văn Nam"
issue: 534
month: 12
year: 2021
magazine_pages: "43–44"
pages: "43–44"
lang: vi
permalink: /thtt/534/nhieu-cach-giai-cho-mot-bai-toan-54/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 54

*Cho $x$ là số thực thay đổi thỏa mãn $|x| < 1$ và $n \in \mathbb{N}, \; n \ge 2$. Chứng minh bất đẳng thức $(1 + x)^n + (1 - x)^n < 2^n$.*

### Cách 1. Sử dụng phương pháp đánh giá

Ta có: $|x| < 1 \Leftrightarrow -1 < x < 1 \Leftrightarrow 0 < x + 1 < 2 \Leftrightarrow 0 < \dfrac{x + 1}{2} < 1$, và tương tự $0 < \dfrac{1 - x}{2} < 1$.

Do $n \in \mathbb{N}, \; n \ge 2$ nên

$$\left(\frac{1 + x}{2}\right)^n < \frac{1 + x}{2} \quad \text{và} \quad \left(\frac{1 - x}{2}\right)^n < \frac{1 - x}{2}.$$

Suy ra: $\left(\dfrac{1 + x}{2}\right)^n + \left(\dfrac{1 - x}{2}\right)^n < \dfrac{1 + x}{2} + \dfrac{1 - x}{2} = 1$. Vậy $(1 + x)^n + (1 - x)^n < 2^n$.

### Cách 2. Sử dụng phương pháp lượng giác hóa

Do $|x| < 1$ nên đặt $x = \cos\alpha, \; 0 < \alpha < \pi$. Khi đó

$$(1 + x)^n + (1 - x)^n = (1 + \cos\alpha)^n + (1 - \cos\alpha)^n = \left(2\cos^2\frac{\alpha}{2}\right)^n + \left(2\sin^2\frac{\alpha}{2}\right)^n$$

$$= 2^n\left(\cos\frac{\alpha}{2}\right)^{2n} + 2^n\left(\sin\frac{\alpha}{2}\right)^{2n} < 2^n\left(\cos^2\frac{\alpha}{2} + \sin^2\frac{\alpha}{2}\right) = 2^n.$$

Vậy $(1 + x)^n + (1 - x)^n < 2^n$.

### Cách 3. Sử dụng phương pháp khai triển nhị thức Newton

Ta có:

$$2^n = (1 + x + 1 - x)^n = (1 + x)^n + C_n^1(1 + x)^{n-1}(1 - x) + \dots + C_n^{n-1}(1 + x)(1 - x)^{n-1} + (1 - x)^n.$$

Do $|x| < 1$ nên $1 + x > 0$ và $1 - x > 0$, suy ra $C_n^1(1 + x)^{n-1}(1 - x) + \dots + C_n^{n-1}(1 + x)(1 - x)^{n-1} > 0$. Do đó $2^n > (1 + x)^n + (1 - x)^n$.

### Cách 4. Sử dụng phương pháp quy nạp

Đặt $A_n = (1 + x)^n + (1 - x)^n$. Khi $n = 2$ thì $A_2 = (1 + x)^2 + (1 - x)^2 = 2 + 2x^2 < 2 + 2 = 2^2$. Suy ra bất đẳng thức đúng với $n = 2$.

Giả sử với $|x| < 1$ thì bất đẳng thức đúng với $n = k \ge 2$: $A_k < 2^k$. Ta chứng minh đúng với $n = k + 1$:

$$2^{k+1} = 2 \cdot 2^k > 2 A_k = \big[(1 + x) + (1 - x)\big]\big[(1 + x)^k + (1 - x)^k\big]$$

$$= (1 + x)^{k+1} + (1 - x)^{k+1} + (1 + x)^k(1 - x) + (1 - x)^k(1 + x) > (1 + x)^{k+1} + (1 - x)^{k+1}$$

(vì $1 + x > 0$ và $1 - x > 0$). Vậy $(1 + x)^n + (1 - x)^n < 2^n, \; \forall n \in \mathbb{N}, \; n \ge 2$.

### Cách 5. Sử dụng phương pháp đạo hàm

Xét hàm số $f(x) = (1 + x)^n + (1 - x)^n, \; |x| < 1$. Ta có:

$$f'(x) = n(1 + x)^{n-1} - n(1 - x)^{n-1} = n\big[(1 + x)^{n-1} - (1 - x)^{n-1}\big];$$

$$f'(x) = 0 \Leftrightarrow (1 + x)^{n-1} = (1 - x)^{n-1} \Rightarrow 1 + x = 1 - x \Rightarrow x = 0 \text{ (vì } 1 + x > 0 \text{ và } 1 - x > 0\text{)}.$$

Bảng biến thiên:

| $x$ | $-1$ | | $0$ | | $1$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $2^n$ | $\searrow$ | $2$ | $\nearrow$ | $2^n$ |

Từ bảng biến thiên suy ra $f(x) < 2^n, \; \forall x \in (-1; 1)$. Vậy $(1 + x)^n + (1 - x)^n < 2^n$.

*Trần Văn Hạnh (GV ĐH Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét.* Kỳ này Tạp chí xin hoan nghênh các bạn: Trần Văn Quân (Hưng Yên); Nguyễn Văn Lương (Quảng Trị); Trần Thị Thanh Thư, Trần Trọng Nghĩa (Thừa Thiên Huế); Nguyễn Hùng Cường (Bình Định) cũng đã đưa ra được nhiều cách giải tương tự cho bài toán 54 này. — *Lê Mai (Hà Nội)*

## Bài toán 56 (Đề nghị)

*Mời các bạn gửi lời giải Bài toán 56 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.1.2022.*

**Bài toán 56.** Cho ba số thực dương $a, b, c$. Chứng minh rằng

$$\frac{a^2}{\sqrt{b^2 + c^2}} + \frac{b^2}{\sqrt{c^2 + a^2}} + \frac{c^2}{\sqrt{a^2 + b^2}} \ge \frac{a + b + c}{\sqrt{2}}.$$

*Đào Văn Nam (GV TH, THCS&THPT Everest, Bắc Từ Liêm, Hà Nội)*
