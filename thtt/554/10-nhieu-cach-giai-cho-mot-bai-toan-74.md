---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 74 & Đề bài toán 76"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-74"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá, Lê Mai & Hoàng Ngọc Hùng"
issue: 554
month: 8
year: 2023
magazine_pages: "44–45"
lang: vi
permalink: /thtt/554/10-nhieu-cach-giai-cho-mot-bai-toan-74/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 74
*Giải phương trình*
$$3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5.$$

#### Cách 1
Điều kiện: $x \ge \dfrac{2}{3}$. Với $x \ge \dfrac{2}{3}$ thì
$$A = 3\sqrt{4x + 1} + (2x + 5) > 0, \quad B = 4\sqrt{3x - 2} + (3x + 2) > 0, \quad \frac{4}{A} + \frac{9x}{B} > 0.$$
Lúc này:
$$\begin{aligned}
3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5 &\Leftrightarrow \left[3\sqrt{4x + 1} - (2x + 5)\right] + x\left[4\sqrt{3x - 2} - (3x + 2)\right] = 0 \\
&\Leftrightarrow \frac{9(4x + 1) - (2x + 5)^2}{A} + \frac{x\left[16(3x - 2) - (3x + 2)^2\right]}{B} = 0 \\
&\Leftrightarrow \frac{-4x^2 + 16x - 16}{A} + \frac{x(-9x^2 + 36x - 36)}{B} = 0 \\
&\Leftrightarrow -(x - 2)^2\left(\frac{4}{A} + \frac{9x}{B}\right) = 0 \Leftrightarrow x = 2.
\end{aligned}$$
Do đó PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 2
Điều kiện: $x \ge \dfrac{2}{3}$. Với $x \ge \dfrac{2}{3}$ thì
$$3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5 \Leftrightarrow (x - 2)\left(\frac{12}{\sqrt{4x + 1} + 3} + \frac{12x}{\sqrt{3x - 2} + 2} - 3x - 2\right) = 0.$$
- $(x - 2) = 0 \Leftrightarrow x = 2$.
- $\dfrac{12}{\sqrt{4x + 1} + 3} + \dfrac{12x}{\sqrt{3x - 2} + 2} - 3x - 2 = 0 \Leftrightarrow \dfrac{6 - 2\sqrt{4x + 1}}{\sqrt{4x + 1} + 3} + 3x \cdot \dfrac{2 - \sqrt{3x - 2}}{\sqrt{3x - 2} + 2} = 0 \ (1)$.

Dễ thấy $x = 2$ là nghiệm của $(1)$.
- Nếu $x > 2$ thì $\sqrt{4x + 1} > 3, \sqrt{3x - 2} > 2 \Rightarrow \dfrac{6 - 2\sqrt{4x + 1}}{\sqrt{4x + 1} + 3} + 3x \cdot \dfrac{2 - \sqrt{3x - 2}}{\sqrt{3x - 2} + 2} < 0$.
- Nếu $\dfrac{2}{3} \le x < 2$ thì $0 < \sqrt{4x + 1} < 3, 0 \le \sqrt{3x - 2} < 2 \Rightarrow \dfrac{6 - 2\sqrt{4x + 1}}{\sqrt{4x + 1} + 3} + 3x \cdot \dfrac{2 - \sqrt{3x - 2}}{\sqrt{3x - 2} + 2} > 0$.

Do đó $(1)$ có nghiệm duy nhất $x = 2$. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 3
Điều kiện: $x \ge \dfrac{2}{3}$. Với $x \ge \dfrac{2}{3}$ ta có:
$$\begin{aligned}
3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5 &\Leftrightarrow 6\sqrt{4x + 1} + 8x\sqrt{3x - 2} = 6x^2 + 8x + 10 \\
&\Leftrightarrow (3 - \sqrt{4x + 1})^2 + 2x(2 - \sqrt{3x - 2})^2 = 0 \\
&\Leftrightarrow \begin{cases} 3 - \sqrt{4x + 1} = 0 \\ 2 - \sqrt{3x - 2} = 0 \end{cases} \Leftrightarrow x = 2.
\end{aligned}$$
Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 4
Điều kiện: $x \ge \dfrac{2}{3}$. Với $x \ge \dfrac{2}{3}$ áp dụng bất đẳng thức Cauchy ta có:
$$3\sqrt{4x + 1} = \sqrt{9(4x + 1)} \le \frac{9 + (4x + 1)}{2} = 2x + 5;$$
$$2\sqrt{3x - 2} = \sqrt{4(3x - 2)} \le \frac{4 + (3x - 2)}{2} = \frac{3x + 2}{2}.$$
$$\Rightarrow 3\sqrt{4x + 1} + 4x\sqrt{3x - 2} \le 2x + 5 + 2x \cdot \frac{3x + 2}{2} = 3x^2 + 4x + 5. \quad (1)$$
Dấu "$=$" ở $(1)$ xảy ra khi $\begin{cases} x \ge \dfrac{2}{3} \\ 9 = 4x + 1 \\ 4 = 3x - 2 \end{cases} \Leftrightarrow x = 2$.

Suy ra $3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5 \Leftrightarrow x = 2$. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 5
Điều kiện: $x \ge \dfrac{2}{3}$. Giả sử $x_0 \ge \dfrac{2}{3}$ là nghiệm của PT: $3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5$. Khi đó
$$3\sqrt{4x_0 + 1} + 4x_0\sqrt{3x_0 - 2} = 3x_0^2 + 4x_0 + 5. \quad (1)$$
Áp dụng bất đẳng thức Cauchy ta có:
$$3\sqrt{4x_0 + 1} = \sqrt{9(4x_0 + 1)} \le \frac{9 + (4x_0 + 1)}{2} = 2x_0 + 5;$$
$$x_0\sqrt{3x_0 - 2} = \sqrt{x_0^2(3x_0 - 2)} \le \frac{x_0^2 + (3x_0 - 2)}{2}$$
$$\Rightarrow 3\sqrt{4x_0 + 1} + 4x_0\sqrt{3x_0 - 2} \le 2x_0 + 5 + 4 \cdot \frac{x_0^2 + (3x_0 - 2)}{2} = 2x_0^2 + 8x_0 + 1. \quad (2)$$
Từ $(1)$ và $(2)$ suy ra: $3x_0^2 + 4x_0 + 5 \le 2x_0^2 + 8x_0 + 1 \Leftrightarrow x_0^2 - 4x_0 + 4 \le 0 \Leftrightarrow (x_0 - 2)^2 \le 0 \Leftrightarrow x_0 = 2$.

Thử lại thấy $x = 2$ thỏa mãn phương trình đã cho. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 6
Điều kiện: $x \ge \dfrac{2}{3}$. Giả sử $x_0 \ge \dfrac{2}{3}$ là nghiệm của PT. Ta có:
$$3\sqrt{4x_0 + 1} + 4x_0\sqrt{3x_0 - 2} = 3x_0^2 + 4x_0 + 5. \quad (1)$$
Áp dụng bất đẳng thức Bunyakovsky ta có:
$$\left(3\sqrt{4x_0 + 1} + 2x_0 \cdot 2\sqrt{3x_0 - 2}\right)^2 \le (9 + 4x_0^2)(4x_0 + 1 + 12x_0 - 8) = 64x_0^3 - 28x_0^2 + 144x_0 - 63. \quad (2)$$
Từ $(1)$ và $(2)$ suy ra:
$$\begin{aligned}
(3x_0^2 + 4x_0 + 5)^2 \le 64x_0^3 - 28x_0^2 + 144x_0 - 63 &\Leftrightarrow 9x_0^4 + 16x_0^2 + 25 + 24x_0^3 + 30x_0^2 + 40x_0 \le 64x_0^3 - 28x_0^2 + 144x_0 - 63 \\
&\Leftrightarrow 9x_0^4 - 40x_0^3 + 74x_0^2 - 144x_0 + 88 \le 0 \\
&\Leftrightarrow (x_0 - 2)^2\left[5x_0^2 + (2x_0 - 1)^2 + 21\right] \le 0 \\
&\Leftrightarrow x_0 = 2.
\end{aligned}$$
Thử lại thấy $x = 2$ thỏa mãn PT đã cho. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 7
Điều kiện: $x \ge \dfrac{2}{3}$. Ta đặt $t = \sqrt{3x - 2}$ thì $t \ge 0$ và $x = \dfrac{t^2 + 2}{3}$. PT đã cho trở thành:
$$\begin{aligned}
3\sqrt{4 \cdot \frac{t^2 + 2}{3} + 1} + 4 \cdot \frac{t^2 + 2}{3} \cdot t = 3\left(\frac{t^2 + 2}{3}\right)^2 + 4 \cdot \frac{t^2 + 2}{3} + 5 &\Leftrightarrow t^4 - 4t^3 + 8t^2 - 8t + 27 - 3\sqrt{12t^2 + 33} = 0 \\
&\Leftrightarrow (6t^2 + 12)(t - 2)^2 + \left(9 - \sqrt{12t^2 + 33}\right)^2 = 0 \\
&\Leftrightarrow \begin{cases} t - 2 = 0 \\ 9 - \sqrt{12t^2 + 33} = 0 \end{cases} \Leftrightarrow t = 2.
\end{aligned}$$
Với $t = 2$ thì $x = 2$. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

#### Cách 8
Điều kiện: $x \ge \dfrac{2}{3}$. Ta đặt $t = \sqrt{3x - 2}$ thì $t \ge 0$ và $x = \dfrac{t^2 + 2}{3}$. PT đã cho trở thành:
$$3\sqrt{4 \cdot \frac{t^2 + 2}{3} + 1} + 4 \cdot \frac{t^2 + 2}{3} \cdot t = 3\left(\frac{t^2 + 2}{3}\right)^2 + 4 \cdot \frac{t^2 + 2}{3} + 5 \Leftrightarrow t^4 - 4t^3 + 8t^2 - 8t + 27 = 3\sqrt{12t^2 + 33}. \quad (1)$$
Do $t \ge 0$, áp dụng bất đẳng thức Cauchy ta có:
$$\sqrt{81(12t^2 + 33)} \le \frac{81 + 12t^2 + 33}{2} = 6t^2 + 57 \Rightarrow 3\sqrt{12t^2 + 33} \le 2t^2 + 19. \quad (2)$$
Ta lại có:
$$t^4 - 4t^3 + 8t^2 - 8t + 27 \ge 2t^2 + 19 \quad (3) \Leftrightarrow t^4 - 4t^3 + 6t^2 - 8t + 8 \ge 0 \Leftrightarrow (t^2 + 2)(t - 2)^2 \ge 0. \quad (4)$$
Vì $(4)$ luôn đúng nên $(3)$ luôn đúng. Từ $(2)$ và $(3)$ suy ra:
$$t^4 - 4t^3 + 8t^2 - 8t + 27 \ge 3\sqrt{12t^2 + 33} \quad (5), \quad \forall t \ge 0.$$
Dấu "$=$" ở $(5)$ xảy ra khi $\begin{cases} 81 = 12t^2 + 33 \\ t - 2 = 0 \end{cases} \Leftrightarrow t = 2$.

Do vậy $(1) \Leftrightarrow t = 2$. Với $t = 2$ thì $x = 2$. Vậy PT đã cho có nghiệm duy nhất $x = 2$.

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*

*Nhận xét.* Nhiều bạn đọc từ Long An, TP. Hồ Chí Minh và Bình Định cũng đóng góp từ 2 đến 3 cách giải tương tự. — *Lê Mai (Hà Nội)*

### Bài toán 76 (Đề ra)
*Mời các bạn gửi lời giải Bài toán 76 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/9/2023.*

**Bài toán 76.** Cho lăng trụ đều $ABC.A'B'C'$ có cạnh đáy bằng $a$ và $AB' \perp BC'$. Tính thể tích khối lăng trụ $ABC.A'B'C'$.
*Hoàng Ngọc Hùng (GV THPT Kỳ Anh, Hà Tĩnh)*
