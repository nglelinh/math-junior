---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 80 & Đề bài toán 82"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-80"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá, Lê Mai & Trần Văn Hạnh"
issue: 560
month: 2
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/560/10-nhieu-cach-giai-cho-mot-bai-toan-80/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 80

**BÀI TOÁN 80.** *Giải phương trình*

$$x + \frac{x}{\sqrt{x^2 - 1}} = 2\sqrt{2} \qquad (1).$$

**Lời giải.** Điều kiện: $x^2 - 1 > 0 \Leftrightarrow \left[\begin{array}{l} x > 1 \\ x < -1 \end{array}\right.$.

### Cách 1

Nếu $x < -1$ thì $x + \dfrac{x}{\sqrt{x^2 - 1}} < 0 < 2\sqrt{2}$ nên $x < -1$ không là nghiệm của $(1)$.

Ta xét trường hợp $x > 1$. Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow x^2 + \frac{2x^2}{\sqrt{x^2 - 1}} + \frac{x^2}{x^2 - 1} = 8 \\
&\Leftrightarrow \frac{x^4}{x^2 - 1} + \frac{2x^2}{\sqrt{x^2 - 1}} + 1 = 9 \Leftrightarrow \left(\frac{x^2}{\sqrt{x^2 - 1}} + 1\right)^2 = 9 \\
&\Leftrightarrow \frac{x^2}{\sqrt{x^2 - 1}} + 1 = 3 \Leftrightarrow x^2 = 2\sqrt{x^2 - 1} \Leftrightarrow x^4 = 4(x^2 - 1) \\
&\Leftrightarrow (x^2 - 2)^2 = 0 \Leftrightarrow x = \sqrt{2} \quad (\text{do } x > 1).
\end{aligned}$$

Vậy $(1)$ có tập nghiệm là $S = \{\sqrt{2}\}$.

### Cách 2

Nếu $x < -1$ thì $x + \dfrac{x}{\sqrt{x^2 - 1}} < 0 < 2\sqrt{2}$ nên $x < -1$ không là nghiệm của $(1)$.

Ta xét trường hợp $x > 1$. Khi đó $(1) \Leftrightarrow x = (2\sqrt{2} - x)\sqrt{x^2 - 1}$. Rõ ràng $x \ge 2\sqrt{2}$ không là nghiệm của $(1)$. Với $1 < x < 2\sqrt{2}$ thì

$$\begin{aligned}
(1) &\Leftrightarrow x^2 = (2\sqrt{2} - x)^2(x^2 - 1) \\
&\Leftrightarrow x^4 - 4\sqrt{2}x^3 + 6x^2 + 4\sqrt{2}x - 8 = 0 \\
&\Leftrightarrow (x - \sqrt{2})^2(x^2 - 2\sqrt{2}x - 4) = 0 \Leftrightarrow x = \sqrt{2}
\end{aligned}$$

(do $x^2 - 2\sqrt{2}x - 4 < 0,\; \forall x \in (1; 2\sqrt{2})$). Vậy $(1)$ có tập nghiệm là $S = \{\sqrt{2}\}$.

### Cách 3

Xét hàm số $f(x) = x + \dfrac{x}{\sqrt{x^2 - 1}}$ có tập xác định $D = (-\infty; -1) \cup (1; +\infty)$ và đạo hàm

$$f'(x) = 1 - \frac{1}{(x^2 - 1)\sqrt{x^2 - 1}}.$$

Nhận thấy $f'(x) = 0 \Leftrightarrow \left(\sqrt{x^2 - 1}\right)^3 = 1 \Leftrightarrow x = \pm \sqrt{2}$.

Ta có bảng biến thiên của $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-10-1.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x)">
  <figcaption>Bảng biến thiên của $f(x)$</figcaption>
</figure>

Chứng tỏ phương trình $x + \dfrac{x}{\sqrt{x^2 - 1}} = m$:

- Vô nghiệm khi $-2\sqrt{2} < m < 2\sqrt{2}$;
- Có nghiệm duy nhất khi $m = \pm 2\sqrt{2}$, cụ thể, nếu $m = 2\sqrt{2}$ thì phương trình có nghiệm duy nhất $x = \sqrt{2}$, nếu $m = -2\sqrt{2}$ thì phương trình có nghiệm duy nhất $x = -\sqrt{2}$;
- Có hai nghiệm phân biệt khi $|m| > 2\sqrt{2}$, cụ thể, nếu $m > 2\sqrt{2}$ thì phương trình có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $1 < x_1 < \sqrt{2} < x_2$, nếu $m < -2\sqrt{2}$ thì phương trình có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $-1 > x_1 > -\sqrt{2} > x_2$.

Như vậy phương trình $x + \dfrac{x}{\sqrt{x^2 - 1}} = 2\sqrt{2}$ có tập nghiệm là $S = \{\sqrt{2}\}$.

### Cách 4

Nếu $x < -1$ thì $x + \dfrac{x}{\sqrt{x^2 - 1}} < 0 < 2\sqrt{2}$ nên $x < -1$ không là nghiệm của $(1)$.

Ta xét trường hợp $x > 1$. Biến đổi:

$$(1) \Leftrightarrow 1 + \frac{1}{\sqrt{x^2 - 1}} = \frac{2\sqrt{2}}{x} \qquad (2).$$

Đặt $\begin{cases} u = \dfrac{\sqrt{2}}{x} < \sqrt{2} \\[6pt] v = \dfrac{1}{\sqrt{x^2 - 1}} > 0 \end{cases}$ thì $\begin{cases} x^2 = \dfrac{2}{u^2} \\[6pt] x^2 - 1 = \dfrac{1}{v^2} \end{cases} \Rightarrow \dfrac{2}{u^2} - \dfrac{1}{v^2} = 1 \Rightarrow 2v^2 - u^2 = u^2 v^2 \qquad (3)$.

Từ $(2)$ ta có $1 + v = 2u \Leftrightarrow v = 2u - 1 \qquad (4)$. Từ $\begin{cases} u < \sqrt{2} \\ v > 0 \\ v = 2u - 1 \end{cases}$ ta có $\dfrac{1}{2} < u < \sqrt{2}$.

Thế $(4)$ vào $(3)$ ta được:

$$\begin{aligned}
2(2u - 1)^2 - u^2 &= u^2(2u - 1)^2 \\
\Leftrightarrow 2u^4 - 2u^3 - 3u^2 + 4u - 1 &= 0 \\
\Leftrightarrow (u - 1)^2(2u^2 + 2u - 1) &= 0 \Leftrightarrow u = 1
\end{aligned}$$

(do $2u^2 + 2u - 1 > 0,\; \forall u \in \left(\dfrac{1}{2}; \sqrt{2}\right)$). Với $u = 1$ thì $x = \sqrt{2}$. Thử lại thấy $x = \sqrt{2}$ thỏa mãn $(1)$. Vậy $(1)$ có tập nghiệm là $S = \{\sqrt{2}\}$.

### Cách 5

Nếu $x < -1$ thì $x + \dfrac{x}{\sqrt{x^2 - 1}} < 0 < 2\sqrt{2}$ nên $x < -1$ không là nghiệm của $(1)$.

Ta xét trường hợp $x > 1$. Biến đổi $(1) \Leftrightarrow 1 + \dfrac{1}{\sqrt{x^2 - 1}} = \dfrac{2\sqrt{2}}{x} \qquad (2)$.

Đặt $x = \dfrac{1}{\sin t}$ với $0 < t < \dfrac{\pi}{2}$ thì $(2)$ trở thành:

$$\begin{aligned}
1 + \frac{\sin t}{\cos t} = 2\sqrt{2}\sin t &\Leftrightarrow \sin t + \cos t = \sqrt{2}\sin 2t \\
&\Leftrightarrow 1 + \sin 2t = 2\sin^2 2t \quad \left(\text{do } t \in \left(0; \frac{\pi}{2}\right)\right) \\
&\Leftrightarrow (\sin 2t - 1)(2\sin 2t + 1) = 0 \Leftrightarrow \sin 2t = 1 \\
&\Leftrightarrow t = \frac{\pi}{4} \quad \left(\text{do } 2\sin 2t + 1 > 0,\; t \in \left(0; \frac{\pi}{2}\right)\right).
\end{aligned}$$

Với $t = \dfrac{\pi}{4}$ thì $x = \sqrt{2}$. Thử lại thấy $x = \sqrt{2}$ thỏa mãn $(1)$. Vậy $(1)$ có tập nghiệm là $S = \{\sqrt{2}\}$.

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*

*Nhận xét.* Ngoài lời giải của bạn Nguyễn Văn Xá và Trần Đức Phương (TH&TT số 548), các bạn sau cũng đóng góp cách giải tương tự: Nguyễn Tiến Mạnh, Nguyễn Xuân Hồng, Hà Phương Anh, Trương Nhật Nam (Phú Thọ); Phạm Xuân Hoàng, Nguyễn Văn Đức Thắng (Nghệ An); Trần Anh Thư (TP. Hồ Chí Minh).

*Lê Mai (Hà Nội)*

## Đề bài toán 82

*Mời các bạn gửi lời giải bài toán 82 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/3/2024.*

**BÀI TOÁN 82.** *Giải phương trình*

$$\frac{1}{3x^2} + \frac{1}{x^2 - 12x + 2024} = \frac{1}{x^2 - 3x + 506}.$$

*Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)*
