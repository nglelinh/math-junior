---
layout: thtt_article
title: "Xung quanh bài toán Ecdôs trong tam giác"
slug: "10-xung-quanh-bai-toan-ecdos-trong-tam-giac"
section: "Chuyên đề toán học"
author: "Nguyễn Văn Hiển (Thái Bình)"
issue: 255
month: "09"
year: 1998
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/255/10-xung-quanh-bai-toan-ecdos-trong-tam-giac/
---

Bất đẳng thức trong tam giác luôn là một đề tài hấp dẫn. Bài viết này bàn về bất đẳng thức quen thuộc **Ecdôs** (Erdős–Mordell) và một số mở rộng của nó.

## Bài toán 1

Cho một điểm $M$ nằm trong tam giác $ABC$. Gọi $R_a, R_b, R_c$ là khoảng cách từ $M$ đến $A, B, C$ và $d_a, d_b, d_c$ là khoảng cách từ $M$ đến $BC, AC, AB$. Chứng minh rằng:
$$R_a + R_b + R_c \ge 2(d_a + d_b + d_c) \quad (E)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-10-hinh-1.svg' | relative_url }}" alt="Tam giác ABC với điểm M bên trong và các khoảng cách Ra, Rb, Rc, da, db, dc">
  <figcaption>Hình 1: Tam giác $ABC$ và các khoảng cách từ điểm $M$</figcaption>
</figure>

**Lời giải.** Ta có:
$$R_a \ge h_a - d_a = \frac{2S_{ABC} - 2S_{BMC}}{a} = \frac{2S_{AMB} + 2S_{AMC}}{a} = \frac{c d_c + b d_b}{a}.$$

Bằng cách lấy đối xứng $M$ qua phân giác góc $A$, ta được:
$$R_a \ge \frac{b d_c + c d_b}{a}.$$
Tương tự:
$$\begin{cases} R_a \ge \dfrac{b d_c + c d_b}{a} \\ R_b \ge \dfrac{a d_c + c d_a}{b} \\ R_c \ge \dfrac{a d_b + b d_a}{c} \end{cases} \quad (1)$$

Cộng vế theo vế ba bất đẳng thức của (1):
$$R_a + R_b + R_c \ge d_a\left(\frac{b}{c} + \frac{c}{b}\right) + d_b\left(\frac{a}{c} + \frac{c}{a}\right) + d_c\left(\frac{a}{b} + \frac{b}{a}\right) \ge 2(d_a + d_b + d_c) \quad (\text{đpcm}).$$

Thực ra $(E)$ chỉ là trường hợp riêng của kết quả tổng quát sau:

## Bài toán 2

Chứng minh rằng với $1 \ge \alpha > 0$:
$$R_a^\alpha + R_b^\alpha + R_c^\alpha \ge 2^\alpha (d_a^\alpha + d_b^\alpha + d_c^\alpha) \quad (2)$$

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

> **Bổ đề 1.** Với mọi $x, y > 0$ và $1 \ge \alpha > 0$ thì:
> $$(x + y)^\alpha \ge 2^{\alpha - 1}(x^\alpha + y^\alpha) \quad (I)$$

*Chứng minh.* Bất đẳng thức $(I)$ tương đương với $\left(\dfrac{x}{y} + 1\right)^\alpha \ge 2^{\alpha - 1}\left(\dfrac{x^\alpha}{y^\alpha} + 1\right)$. Đặt $a = \dfrac{x}{y} > 0$, xét $f(a) = (a + 1)^\alpha - 2^{\alpha - 1}(a^\alpha + 1)$.

Ta có $f'(a) = \alpha\left[(a + 1)^{\alpha - 1} - (2a)^{\alpha - 1}\right] = 0 \Leftrightarrow a = 1$ hoặc $\alpha = 1$. Với $\alpha = 1$ thì $(I)$ là đẳng thức đúng. Với $0 < \alpha < 1$ và $a > 0$:
- Trên $(0; 1)$: $f'(a) < 0$, hàm $f(a)$ nghịch biến;
- Trên $(1; +\infty)$: $f'(a) > 0$, hàm $f(a)$ đồng biến;
- Tại $a = 1$: $f(1) = 0$.

Suy ra $f(a) \ge 0$ với mọi $a > 0$ và $0 < \alpha < 1$, nên $(I)$ được chứng minh.

Trở lại Bài toán 2, từ hệ (1) và áp dụng Bổ đề 1 cho $x = \dfrac{b d_c}{a}, y = \dfrac{c d_b}{a}$:
$$R_a^\alpha \ge \left(\frac{b d_c}{a} + \frac{c d_b}{a}\right)^\alpha \ge 2^{\alpha - 1}\left[\left(\frac{b d_c}{a}\right)^\alpha + \left(\frac{c d_b}{a}\right)^\alpha\right].$$
Tương tự:
$$R_b^\alpha \ge 2^{\alpha - 1}\left[\left(\frac{a d_c}{b}\right)^\alpha + \left(\frac{c d_a}{b}\right)^\alpha\right], \quad R_c^\alpha \ge 2^{\alpha - 1}\left[\left(\frac{a d_b}{c}\right)^\alpha + \left(\frac{b d_a}{c}\right)^\alpha\right].$$
Cộng vế theo vế:
$$R_a^\alpha + R_b^\alpha + R_c^\alpha \ge 2^{\alpha - 1} d_a^\alpha\left[\left(\frac{b}{c}\right)^\alpha + \left(\frac{c}{b}\right)^\alpha\right] + 2^{\alpha - 1} d_b^\alpha\left[\left(\frac{a}{c}\right)^\alpha + \left(\frac{c}{a}\right)^\alpha\right] + 2^{\alpha - 1} d_c^\alpha\left[\left(\frac{a}{b}\right)^\alpha + \left(\frac{b}{a}\right)^\alpha\right] \ge 2^\alpha(d_a^\alpha + d_b^\alpha + d_c^\alpha).$$

Đẳng thức xảy ra khi $\triangle ABC$ đều và $M$ là tâm tam giác.

## Bài toán 3

Chứng minh rằng:
$$\frac{1}{d_a} + \frac{1}{d_b} + \frac{1}{d_c} \ge 2\left(\frac{1}{R_a} + \frac{1}{R_b} + \frac{1}{R_c}\right) \quad (3)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-10-hinh-2.svg' | relative_url }}" alt="Phép nghịch đảo tâm M phương tích đơn vị biến tam giác ABC thành tam giác A1'B1'C1'">
  <figcaption>Hình 2: Phép nghịch đảo tâm $M$, phương tích đơn vị</figcaption>
</figure>

**Lời giải.** Thực hiện phép nghịch đảo tâm $M$, phương tích đơn vị ta được các điểm ảnh $A_1, B_1, C_1$ của $A, B, C$ và $A'_1, B'_1, C'_1$ của chân đường vuông góc $A', B', C'$ thỏa mãn:
$$MA_1 = \frac{1}{R_a}, \; MB_1 = \frac{1}{R_b}, \; MC_1 = \frac{1}{R_c} \quad \text{và} \quad MA'_1 = \frac{1}{d_a}, \; MB'_1 = \frac{1}{d_b}, \; MC'_1 = \frac{1}{d_c}.$$

Áp dụng $(E)$ trong tam giác $A'_1 B'_1 C'_1$:
$$MA'_1 + MB'_1 + MC'_1 \ge 2(MA_1 + MB_1 + MC_1) \Leftrightarrow \frac{1}{d_a} + \frac{1}{d_b} + \frac{1}{d_c} \ge 2\left(\frac{1}{R_a} + \frac{1}{R_b} + \frac{1}{R_c}\right) \quad (\text{đpcm}).$$

## Bài toán 4

Chứng minh rằng với $0 > \alpha \ge -1$:
$$2^\alpha (d_a^\alpha + d_b^\alpha + d_c^\alpha) \ge R_a^\alpha + R_b^\alpha + R_c^\alpha \quad (4)$$

*Hướng dẫn:* Áp dụng (2) qua phép nghịch đảo tâm $M$, phương tích đơn vị. Đẳng thức xảy ra khi $\triangle ABC$ đều và $M$ là tâm tam giác.

## Bài toán 5 và Bài toán 6

Với $\alpha > 1$, từ hệ (1) ta thu được ngay **Bài toán 5**:
$$R_a^2 + R_b^2 + R_c^2 > 2(d_a^2 + d_b^2 + d_c^2) \quad (5)$$
và tổng quát là **Bài toán 6**: Chứng minh rằng với $\alpha > 1$:
$$R_a^\alpha + R_b^\alpha + R_c^\alpha > 2(d_a^\alpha + d_b^\alpha + d_c^\alpha) \quad (6)$$

**Lời giải.** Ta chứng minh bổ đề:

> **Bổ đề 2.** Với mọi $x, y > 0$ và $\alpha > 1$ thì $(x + y)^\alpha > x^\alpha + y^\alpha$ (II).

*Chứng minh.* Đặt $a = \dfrac{x}{y} > 0$, xét $g(a) = (a + 1)^\alpha - a^\alpha - 1$. Ta có $g'(a) = \alpha[(a + 1)^{\alpha - 1} - a^{\alpha - 1}] > 0$ với mọi $a > 0, \alpha > 1$. Vì $g(0) = 0$ nên $g(a) > 0$ với mọi $a > 0$, tức (II) đúng.

Áp dụng Bổ đề 2 vào hệ (1):
$$R_a^\alpha \ge \left(\frac{b d_c}{a} + \frac{c d_b}{a}\right)^\alpha > \left(\frac{b d_c}{a}\right)^\alpha + \left(\frac{c d_b}{a}\right)^\alpha,$$
tương tự cho $R_b^\alpha, R_c^\alpha$. Cộng lại ta được:
$$R_a^\alpha + R_b^\alpha + R_c^\alpha > d_a^\alpha\left[\left(\frac{b}{c}\right)^\alpha + \left(\frac{c}{b}\right)^\alpha\right] + d_b^\alpha\left[\left(\frac{a}{c}\right)^\alpha + \left(\frac{c}{a}\right)^\alpha\right] + d_c^\alpha\left[\left(\frac{a}{b}\right)^\alpha + \left(\frac{b}{a}\right)^\alpha\right] \ge 2(d_a^\alpha + d_b^\alpha + d_c^\alpha).$$

## Bài toán 7

Chứng minh rằng với $\alpha < -1$:
$$d_a^\alpha + d_b^\alpha + d_c^\alpha > 2(R_a^\alpha + R_b^\alpha + R_c^\alpha) \quad (7)$$

*Hướng dẫn:* Áp dụng (6) trong phép nghịch đảo tâm $M$, phương tích đơn vị. Đẳng thức không thể xảy ra trong (6) và (7).

## Một số bất đẳng thức dành cho bạn đọc

1. $R_a R_b R_c \ge 8 d_a d_b d_c$.
2. $\dfrac{d_b + d_c}{R_a} + \dfrac{d_a + d_c}{R_b} + \dfrac{d_a + d_b}{R_c} \le 3$.
3. $R_a R_b R_c \ge (d_a + d_b)(d_a + d_c)(d_b + d_c)$.
4. $R_a^2 R_b^2 R_c^2 \ge (R_a d_a + R_b d_b)(R_a d_a + R_c d_c)(R_b d_b + R_c d_c)$.
