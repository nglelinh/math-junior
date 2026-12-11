---
layout: thtt_article
title: "Phương pháp nội suy và các bài toán về xác định đa thức"
slug: "01-phuong-phap-noi-suy-xac-dinh-da-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Văn Vĩnh (TP Hồ Chí Minh)"
issue: 229
month: "07"
year: 1996
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/229/01-phuong-phap-noi-suy-xac-dinh-da-thuc/
---

Các bài toán tìm đa thức thường xuyên xuất hiện trong các kì thi học sinh giỏi. Thay vì giải hệ phương trình bằng hệ số bất định hay chia đa thức, phương pháp nội suy Newton giúp xác định nhanh các hệ số của đa thức từ các giá trị đã biết.

### Cơ sở lí thuyết

1. **Định lí Bézout:** Số dư khi chia đa thức $P(x)$ cho nhị thức bậc nhất $x - a$ bằng $P(a)$.
2. **Công thức nội suy Newton:** Nếu đa thức $P(x)$ có bậc không vượt quá $n$ và biết giá trị tại $n + 1$ điểm $C_1, C_2, \dots, C_{n+1}$, ta biểu diễn $P(x)$ dưới dạng:
$$P(x) = b_0 + b_1(x - C_1) + b_2(x - C_1)(x - C_2) + \dots + b_n(x - C_1)\cdots(x - C_n).$$
Thay lần lượt $x = C_1, C_2, \dots, C_{n+1}$ vào biểu thức trên, ta tính được lần lượt $b_0, b_1, \dots, b_n$.

### Các bài toán áp dụng

#### Bài 1
Xác định đa thức bậc hai $P(x)$ thỏa mãn $P(0) = 19$, $P(1) = 5$, $P(2) = 1995$.

**Lời giải.** Đặt $P(x) = c + bx + ax(x - 1)$.

- Với $x = 0$: $P(0) = c \Rightarrow c = 19$.
- Với $x = 1$: $P(1) = 19 + b = 5 \Rightarrow b = -14$, do đó $P(x) = 19 - 14x + ax(x - 1)$.
- Với $x = 2$: $P(2) = 19 - 28 + 2a = 1995 \Rightarrow a = 1002$.

Suy ra $P(x) = 19 - 14x + 1002x(x - 1) = 1002x^2 - 1016x + 19$.

#### Bài 2
Xác định đa thức bậc $3$, $P(x)$, biết $P(0) = 10$, $P(1) = 12$, $P(2) = 4$, $P(3) = 1$.
*(Đề thi HSG CHDC Đức 1979)*

**Lời giải.** Đặt $P(x) = d + cx + bx(x - 1) + ax(x - 1)(x - 2)$.

- $x = 0 \Rightarrow d = 10$.
- $x = 1 \Rightarrow 10 + c = 12 \Rightarrow c = 2$.
- $x = 2 \Rightarrow 10 + 4 + 2b = 4 \Rightarrow b = -5$.
- $x = 3 \Rightarrow 10 + 6 - 30 + 6a = 1 \Rightarrow a = \dfrac{5}{2}$.

Do đó:
$$P(x) = 10 + 2x - 5x(x - 1) + \frac{5}{2}x(x - 1)(x - 2) = \frac{5}{2}x^3 - \frac{25}{2}x^2 + 12x + 10.$$

#### Bài 3
Tìm đa thức bậc $3$, $P(x)$, biết khi chia $P(x)$ cho $(x - 1)$, $(x - 2)$, $(x - 3)$ đều có số dư là $6$ và $P(-1) = -18$.
*(Đề thi HSG Quận I, lớp 8, 1994–1995)*

**Lời giải.** Theo định lí Bézout, $P(1) = P(2) = P(3) = 6$.

Đặt $P(x) = d + c(x - 1) + b(x - 1)(x - 2) + a(x - 1)(x - 2)(x - 3)$.

- $x = 1 \Rightarrow d = 6$.
- $x = 2 \Rightarrow 6 + c = 6 \Rightarrow c = 0$.
- $x = 3 \Rightarrow 6 + 2b = 6 \Rightarrow b = 0$.
- $x = -1 \Rightarrow 6 - 24a = -18 \Rightarrow a = 1$.

Vậy $P(x) = 6 + (x - 1)(x - 2)(x - 3) = x^3 - 6x^2 + 11x$.

#### Bài 4
Cho đa thức bậc $4$, $P(x)$, thỏa mãn $P(-1) = 0$ và $P(x) - P(x - 1) = x(x + 1)(2x + 1)$.

1. Tìm $P(x)$.
2. Tính tổng ($n \in \mathbb{N}^*$):
$$S = 1\cdot 2\cdot 3 + 2\cdot 3\cdot 5 + \dots + n(n + 1)(2n + 1).$$
*(Đề thi HSG TP Hồ Chí Minh, lớp 9, 1992)*

**Lời giải.**

1. Từ $P(0) - P(-1) = 0$ và $P(-1) = 0$ suy ra $P(0) = 0$. Lần lượt thay $x = -1, 1, 2$ thu được $P(-2) = 0$, $P(1) = 6$, $P(2) = 36$.

Đặt:
$$P(x) = e + d(x + 2) + c(x + 2)(x + 1) + b(x + 2)(x + 1)x + a(x + 2)(x + 1)x(x - 1).$$

- Thay $x = -2, -1, 0$ ta lần lượt được $e = 0$, $d = 0$, $c = 0$.
- Thay $x = 1 \Rightarrow 6b = 6 \Rightarrow b = 1$.
- Thay $x = 2 \Rightarrow 24 + 24a = 36 \Rightarrow a = \dfrac{1}{2}$.

Do đó:
$$P(x) = (x + 2)(x + 1)x + \frac{1}{2}(x + 2)(x + 1)x(x - 1) = \frac{1}{2}x(x + 1)^2(x + 2).$$

2. Cho $x = 1, 2, \dots, n$ vào đẳng thức $P(x) - P(x - 1) = x(x + 1)(2x + 1)$ rồi cộng vế theo vế:
$$S = P(n) - P(0) = P(n) = \frac{1}{2}n(n + 1)^2(n + 2).$$

#### Bài 5
Cho đa thức bậc hai $P(x)$ có $3$ nghiệm phân biệt $\alpha, \beta, \gamma$. Chứng minh rằng $P(x) = 0$ với mọi $x$.

**Lời giải.** Ta có $P(\alpha) = P(\beta) = P(\gamma) = 0$. Đặt $P(x) = c + b(x - \alpha) + a(x - \alpha)(x - \beta)$.

- $x = \alpha \Rightarrow c = 0$.
- $x = \beta \Rightarrow b(\beta - \alpha) = 0 \Rightarrow b = 0$ (do $\beta \ne \alpha$).
- $x = \gamma \Rightarrow a(\gamma - \alpha)(\gamma - \beta) = 0 \Rightarrow a = 0$ (do $\gamma \ne \alpha, \gamma \ne \beta$).

Vậy $P(x) = 0$ với mọi $x$.

### Bài tập tự luyện

1. Tính các tổng sau:
$$A = \frac{(x - a)(x - b)}{(c - a)(c - b)} + \frac{(x - b)(x - c)}{(a - b)(a - c)} + \frac{(x - c)(x - a)}{(b - c)(b - a)}$$
$$B = \frac{(x - a)(x - b)(x - c)}{(d - a)(d - b)(d - c)} + \frac{(x - b)(x - c)(x - d)}{(a - b)(a - c)(a - d)} + \frac{(x - d)(x - a)(x - b)}{(c - d)(c - a)(c - b)} + \frac{(x - c)(x - d)(x - a)}{(b - c)(b - d)(b - a)}.$$
*(Ghi chú: bản in gốc in thiếu phân thức thứ tư của $B$; đáp số trong báo là $A = 1$, $B = 1$.)*

2. Xác định đa thức bậc $3$ thỏa mãn $P(0) = 2$, $P(1) = 9$, $P(2) = 19$, $P(3) = 95$.
