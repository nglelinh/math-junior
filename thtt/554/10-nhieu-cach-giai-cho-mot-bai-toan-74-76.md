---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Giải bài toán 74 & Đề bài toán 76"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-74-76"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá, Lê Mai, Hoàng Ngọc Hùng"
issue: 554
month: 8
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/554/10-nhieu-cach-giai-cho-mot-bai-toan-74-76/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 74

**Đề bài.** Giải phương trình:

$$
3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5.
$$

Điều kiện xác định chung cho cả $8$ cách giải: $x \ge \dfrac{2}{3}$.

### Cách 1 (Nhân liên hợp trực tiếp)

Với $x \ge \dfrac{2}{3}$, đặt $A = 3\sqrt{4x + 1} + (2x + 5) > 0$ và $B = 4\sqrt{3x - 2} + (3x + 2) > 0$, khi đó $\dfrac{4}{A} + \dfrac{9x}{B} > 0$. Phương trình tương đương với:

$$
\big[3\sqrt{4x + 1} - (2x + 5)\big] + x\big[4\sqrt{3x - 2} - (3x + 2)\big] = 0
$$

$$
\iff \dfrac{9(4x + 1) - (2x + 5)^2}{A} + \dfrac{x\big[16(3x - 2) - (3x + 2)^2\big]}{B} = 0
$$

$$
\iff \dfrac{-4x^2 + 16x - 16}{A} + \dfrac{x(-9x^2 + 36x - 36)}{B} = 0 \iff -(x - 2)^2\left(\dfrac{4}{A} + \dfrac{9x}{B}\right) = 0 \iff x = 2.
$$

Vậy phương trình có nghiệm duy nhất $x = 2$.

### Cách 2 (Tách nhân tử $x - 2$ và đánh giá)

Biến đổi phương trình về dạng:

$$
(x - 2)\left(\dfrac{12}{\sqrt{4x + 1} + 3} + \dfrac{12x}{\sqrt{3x - 2} + 2} - 3x - 2\right) = 0.
$$

- Trường hợp $x - 2 = 0 \iff x = 2$.
- Trường hợp phương trình thứ hai: biến đổi thành

$$
\dfrac{6 - 2\sqrt{4x + 1} }{\sqrt{4x + 1} + 3} + 3x \cdot \dfrac{2 - \sqrt{3x - 2} }{\sqrt{3x - 2} + 2} = 0 \quad (1).
$$

Dễ thấy $x = 2$ là nghiệm của $(1)$. Nếu $x > 2$ thì $\sqrt{4x + 1} > 3,\; \sqrt{3x - 2} > 2 \implies \text{VT}(1) < 0$. Nếu $\dfrac{2}{3} \le x < 2$ thì $0 < \sqrt{4x + 1} < 3,\; 0 \le \sqrt{3x - 2} < 2 \implies \text{VT}(1) > 0$. Do đó $(1)$ có nghiệm duy nhất $x = 2$.

Vậy phương trình có nghiệm duy nhất $x = 2$.

### Cách 3 (Đưa về tổng các bình phương)

Nhân hai vế phương trình với $2$ rồi chuyển vế:

$$
6\sqrt{4x + 1} + 8x\sqrt{3x - 2} = 6x^2 + 8x + 10 \iff \left(3 - \sqrt{4x + 1}\right)^2 + 2x\left(2 - \sqrt{3x - 2}\right)^2 = 0
$$

$$
\iff \begin{cases} 3 - \sqrt{4x + 1} = 0 \\ 2 - \sqrt{3x - 2} = 0 \end{cases} \iff x = 2.
$$

### Cách 4 (Áp dụng bất đẳng thức Cauchy lần 1)

Với $x \ge \dfrac{2}{3}$, áp dụng bất đẳng thức AM–GM (Cauchy):

$$
3\sqrt{4x + 1} = \sqrt{9(4x + 1)} \le \dfrac{9 + (4x + 1)}{2} = 2x + 5, \qquad 2\sqrt{3x - 2} = \sqrt{4(3x - 2)} \le \dfrac{4 + (3x - 2)}{2} = \dfrac{3x + 2}{2}.
$$

Suy ra $3\sqrt{4x + 1} + 4x\sqrt{3x - 2} \le 2x + 5 + 2x \cdot \dfrac{3x + 2}{2} = 3x^2 + 4x + 5$. Dấu bằng xảy ra khi $4x + 1 = 9$ và $3x - 2 = 4 \iff x = 2$.

### Cách 5 (Áp dụng bất đẳng thức Cauchy lần 2)

Giả sử $x_0 \ge \dfrac{2}{3}$ là nghiệm của phương trình. Áp dụng bất đẳng thức Cauchy:

$$
3\sqrt{4x_0 + 1} \le 2x_0 + 5, \qquad x_0\sqrt{3x_0 - 2} = \sqrt{x_0^2(3x_0 - 2)} \le \dfrac{x_0^2 + (3x_0 - 2)}{2}.
$$

Suy ra $3x_0^2 + 4x_0 + 5 = 3\sqrt{4x_0 + 1} + 4x_0\sqrt{3x_0 - 2} \le (2x_0 + 5) + 2(x_0^2 + 3x_0 - 2) = 2x_0^2 + 8x_0 + 1 \iff (x_0 - 2)^2 \le 0 \iff x_0 = 2$. Thử lại thấy $x = 2$ thỏa mãn.

### Cách 6 (Áp dụng bất đẳng thức Bunyakovsky)

Giả sử $x_0 \ge \dfrac{2}{3}$ là nghiệm của phương trình. Áp dụng bất đẳng thức Bunyakovsky:

$$
\left(3\sqrt{4x_0 + 1} + 2x_0 \cdot 2\sqrt{3x_0 - 2}\right)^2 \le (9 + 4x_0^2)\big((4x_0 + 1) + 4(3x_0 - 2)\big) = 64x_0^3 - 28x_0^2 + 144x_0 - 63.
$$

Do đó $(3x_0^2 + 4x_0 + 5)^2 \le 64x_0^3 - 28x_0^2 + 144x_0 - 63 \iff 9x_0^4 - 40x_0^3 + 74x_0^2 - 144x_0 + 88 \le 0 \iff (x_0 - 2)^2\left[5x_0^2 + (2x_0 - 1)^2 + 21\right] \le 0 \iff x_0 = 2$. Thử lại $x = 2$ thỏa mãn.

### Cách 7 (Đặt ẩn phụ đưa về tổng bình phương)

Đặt $t = \sqrt{3x - 2} \ge 0 \implies x = \dfrac{t^2 + 2}{3}$. Phương trình trở thành:

$$
t^4 - 4t^3 + 8t^2 - 8t + 27 - 3\sqrt{12t^2 + 33} = 0 \iff (6t^2 + 12)(t - 2)^2 + \left(9 - \sqrt{12t^2 + 33}\right)^2 = 0
$$

$$
\iff \begin{cases} t - 2 = 0 \\ 9 - \sqrt{12t^2 + 33} = 0 \end{cases} \iff t = 2 \implies x = 2.
$$

### Cách 8 (Đặt ẩn phụ kết hợp bất đẳng thức Cauchy)

Đặt $t = \sqrt{3x - 2} \ge 0 \implies x = \dfrac{t^2 + 2}{3}$, ta được $t^4 - 4t^3 + 8t^2 - 8t + 27 = 3\sqrt{12t^2 + 33}$ $(1)$.

Áp dụng bất đẳng thức Cauchy: $\sqrt{81(12t^2 + 33)} \le \dfrac{81 + 12t^2 + 33}{2} = 6t^2 + 57 \implies 3\sqrt{12t^2 + 33} \le 2t^2 + 19$.

Mặt khác $t^4 - 4t^3 + 8t^2 - 8t + 27 - (2t^2 + 19) = t^4 - 4t^3 + 6t^2 - 8t + 8 = (t^2 + 2)(t - 2)^2 \ge 0$. Do đó dấu bằng xảy ra $\iff t = 2 \implies x = 2$.

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*

*Nhận xét:* Ghi nhận các đóng góp nhiều cách giải của bạn Nguyễn Văn Cảnh (Long An), Nguyễn Minh Thọ (TP. Hồ Chí Minh) và Nguyễn Hùng Cường (Bình Định).

*Lê Mai (Hà Nội)*

## Đề Bài toán 76

Mời các bạn gửi lời giải Bài toán 76 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/9/2023.

**BÀI TOÁN 76.** Cho lăng trụ đều $ABC.A'B'C'$ có cạnh đáy bằng $a$ và $AB' \perp BC'$. Tính thể tích khối lăng trụ $ABC.A'B'C'$.

*Hoàng Ngọc Hùng (GV THPT Kỳ Anh, Hà Tĩnh)*
