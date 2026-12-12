---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 102 — Đề bài toán 104)"
issue: 582
month: 12
year: 2025
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái · Như Hoàng · Nguyễn Đôn"
pages: "44–45"
permalink: /thtt/582/nhieu-cach-giai-cho-mot-bai-toan-102-104/
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/582/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán — THTT số 582">
</figure>

## Giải bài toán 102

**BÀI TOÁN 102.** *Cho ba số thực dương $$a, b, c$$ và $$\alpha, \beta \in \mathbb{R}, \, \alpha, \beta \ge 0$$. Chứng minh rằng*

$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

**Lời giải.** Đặt $$T = \dfrac{a^\alpha}{b^\beta + c^\beta} + \dfrac{b^\alpha}{c^\beta + a^\beta} + \dfrac{c^\alpha}{a^\beta + b^\beta}$$.

### Cách 1

Dễ thấy $$T = \dfrac{a^{2\alpha}}{a^\alpha b^\beta + a^\alpha c^\beta} + \dfrac{b^{2\alpha}}{b^\alpha c^\beta + b^\alpha a^\beta} + \dfrac{c^{2\alpha}}{c^\alpha a^\beta + c^\alpha b^\beta}$$. Theo bất đẳng thức Schwarz ta có:

$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}.$$

Với $$a, b, c > 0$$; $$\alpha, \beta \ge 0$$ thì $$(a^\alpha - b^\alpha), (a^\beta - b^\beta)$$ không thể trái dấu nên $$(a^\alpha - b^\alpha)(a^\beta - b^\beta) \ge 0$$, hay $$a^{\alpha+\beta} + b^{\alpha+\beta} \ge a^\alpha b^\beta + a^\beta b^\alpha$$.

Tương tự: $$b^{\alpha+\beta} + c^{\alpha+\beta} \ge b^\alpha c^\beta + b^\beta c^\alpha$$; $$c^{\alpha+\beta} + a^{\alpha+\beta} \ge c^\alpha a^\beta + c^\beta a^\alpha$$.

Vậy:

$$2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$$

$$\Leftrightarrow 2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) + 2(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta) \ge 3(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta)$$

$$\Leftrightarrow \frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$

Do đó:

$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{\dfrac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)} = \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

Dấu đẳng thức xảy ra khi và chỉ khi hoặc $$a = b = c$$, hoặc $$\beta = 0$$. Bài toán được chứng minh.

### Cách 2

Dễ thấy $$T \ge \dfrac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}$$ theo bất đẳng thức Schwarz.

Không mất tính tổng quát giả sử $$a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0; \, a^\beta \ge b^\beta \ge c^\beta > 0$$. Theo bất đẳng thức Chebyshev thì:

$$3(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge (a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)$$

$$\Leftrightarrow 2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$$

$$\Leftrightarrow \frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$

Vậy $$T \ge \dfrac{(a^\alpha + b^\alpha + c^\alpha)^2}{\frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)} = \dfrac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}$$.

### Cách 3

Để chứng minh bài toán đề ra ta chứng minh bài toán tương đương sau:

$$(a^\beta + b^\beta + c^\beta)\left(\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta}\right) \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2}$$

hay

$$\frac{a^{\alpha+\beta}}{b^\beta + c^\beta} + \frac{b^{\alpha+\beta}}{c^\beta + a^\beta} + \frac{c^{\alpha+\beta}}{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$

Không mất tính tổng quát giả sử $$a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha; \, \dfrac{a^\beta}{b^\beta + c^\beta} \ge \dfrac{b^\beta}{c^\beta + a^\beta} \ge \dfrac{c^\beta}{a^\beta + b^\beta}$$. Theo bất đẳng thức Chebyshev thì:

$$\frac{a^{\alpha+\beta}}{b^\beta + c^\beta} + \frac{b^{\alpha+\beta}}{c^\beta + a^\beta} + \frac{c^{\alpha+\beta}}{a^\beta + b^\beta} \ge \frac{1}{3}\left(\frac{a^\beta}{b^\beta + c^\beta} + \frac{b^\beta}{c^\beta + a^\beta} + \frac{c^\beta}{a^\beta + b^\beta}\right)(a^\alpha + b^\alpha + c^\alpha).$$

Mặt khác, theo bất đẳng thức Nesbitt ta được: $$\dfrac{a^\beta}{b^\beta + c^\beta} + \dfrac{b^\beta}{c^\beta + a^\beta} + \dfrac{c^\beta}{a^\beta + b^\beta} \ge \dfrac{3}{2}$$. Suy ra:

$$\frac{a^{\alpha+\beta}}{b^\beta + c^\beta} + \frac{b^{\alpha+\beta}}{c^\beta + a^\beta} + \frac{c^{\alpha+\beta}}{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$

### Cách 4

Đặt $$S = a^\beta + b^\beta + c^\beta$$. Để chứng minh đề ra ta chứng minh bài toán tương đương:

$$\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{2(b^\beta + c^\beta)S} + \frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{2(c^\beta + a^\beta)S} + \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{2(a^\beta + b^\beta)S} \ge 0$$

hay

$$\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} + \frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} + \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge 0 \quad (1).$$

Bài toán đề ra và $$(1)$$ đều là bất đẳng thức đối xứng. Không mất tính tổng quát giả sử $$a \ge b \ge c > 0$$. Khi đó:

$$\begin{cases} 2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta \ge 0 \ge 2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta \\ 0 < b^\beta + c^\beta \le c^\beta + a^\beta \le a^\beta + b^\beta. \end{cases}$$

Suy ra:

$$\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} \ge \frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{c^\beta + a^\beta}; \qquad \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{c^\beta + a^\beta}.$$

Cộng theo vế ba bất đẳng thức trên sẽ được:

$$\text{VT}(1) \ge \frac{(2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta) + (2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta) + (2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta)}{c^\beta + a^\beta}.$$

Bất đẳng thức $$(1)$$ sẽ được chứng minh nếu chứng minh được:

$$(a^{\alpha+\beta} + b^{\alpha+\beta} - a^\alpha b^\beta - a^\beta b^\alpha) + (b^{\alpha+\beta} + c^{\alpha+\beta} - b^\alpha c^\beta - b^\beta c^\alpha) + (c^{\alpha+\beta} + a^{\alpha+\beta} - c^\alpha a^\beta - c^\beta a^\alpha) \ge 0 \quad (2).$$

Nhận thấy $$a^{\alpha+\beta} + b^{\alpha+\beta} - a^\alpha b^\beta - a^\beta b^\alpha = (a^\beta - b^\beta)(a^\alpha - b^\alpha) \ge 0$$. Chứng minh tương tự với hai biểu thức còn lại sẽ được $$(2)$$ đúng. Vậy $$(1)$$ được chứng minh, do đó bài toán đề ra cũng được chứng minh.

*NGÔ VĂN THÁI (Hưng Yên)*

**Nhận xét.** Hoan nghênh bạn Nguyễn Hùng Cường (phường An Nhơn, Gia Lai) đóng góp $$4$$ cách giải, tương tự như những cách giải trên của bạn Ngô Văn Thái, người giới thiệu bài toán.

*NHƯ HOÀNG (Hà Nội)*

## Đề bài toán 104

*Mời các bạn gửi lời giải BÀI TOÁN 104 dưới đây về Tòa soạn Tạp chí TH&TT.*

**BÀI TOÁN 104.** *Trong lễ kỷ niệm 60 năm thành lập trường THPT Đô Lương 2, nhà trường tổ chức cho các khối lớp cắm trại. Các trại có dạng hình chóp $$S.ABCD$$ trong đó đáy $$ABCD$$ là hình thang cân, đường chéo $$BD = 8\ \text{m}$$, $$BC = 2AD$$, $$\triangle SBC$$ cân tại $$S$$ và nằm trong mặt phẳng vuông góc với đáy, cạnh $$SB$$ tạo với mặt đáy góc $$45^\circ$$. Tính độ dài cạnh đáy $$AD$$ để phần không gian bên trong trại lớn nhất, lúc đó tính thể tích phần không gian trong trại (tham khảo hình vẽ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art10-fig01.svg' | relative_url }}" alt="Hình chóp S.ABCD mô phỏng lều trại trong Bài toán 104">
</figure>

*NGUYỄN ĐÔN (GV THPT Đô Lương 2, Nghệ An)*
