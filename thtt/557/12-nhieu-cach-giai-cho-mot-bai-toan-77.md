---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 77 & Đề bài toán 79"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-77"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái, Lê Mai & Lê Quốc Hán"
issue: 557
month: 11
year: 2023
magazine_pages: "44–45"
lang: vi
permalink: /thtt/557/12-nhieu-cach-giai-cho-mot-bai-toan-77/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## GIẢI BÀI TOÁN 77

**BÀI TOÁN 77.** *Cho ba số thực dương $a, b, c$ và $\alpha, \beta \in \mathbb{R}, \alpha, \beta \ge 0$. Chứng minh rằng:*
$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

**Lời giải.** Đặt $T = \dfrac{a^\alpha}{b^\beta + c^\beta} + \dfrac{b^\alpha}{c^\beta + a^\beta} + \dfrac{c^\alpha}{a^\beta + b^\beta}$.

### Cách 1

Dễ thấy
$$T = \frac{a^{2\alpha}}{a^\alpha b^\beta + a^\alpha c^\beta} + \frac{b^{2\alpha}}{b^\alpha c^\beta + b^\alpha a^\beta} + \frac{c^{2\alpha}}{c^\alpha a^\beta + c^\alpha b^\beta}.$$

Theo BĐT Schwarz ta có:
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}.$$

Với $a, b, c > 0; \alpha, \beta \ge 0$ thì $(a^\alpha - b^\alpha), (a^\beta - b^\beta)$ không thể trái dấu nên $(a^\alpha - b^\alpha)(a^\beta - b^\beta) \ge 0$ hay $a^{\alpha + \beta} + b^{\alpha + \beta} \ge a^\alpha b^\beta + a^\beta b^\alpha$.

Tương tự: $b^{\alpha + \beta} + c^{\alpha + \beta} \ge b^\alpha c^\beta + b^\beta c^\alpha$; $c^{\alpha + \beta} + a^{\alpha + \beta} \ge c^\alpha a^\beta + c^\beta a^\alpha$. Vậy:
$$2(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$$
$$\Leftrightarrow 2(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) + 2(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta) \ge 3(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta)$$
$$\Leftrightarrow \frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$

Do đó:
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{\dfrac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)} \Leftrightarrow T \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

Dấu đẳng thức xảy ra $\Leftrightarrow a = b = c$ hoặc $\beta = 0$.

### Cách 2

Dễ thấy
$$T = \frac{a^{2\alpha}}{a^\alpha b^\beta + a^\alpha c^\beta} + \frac{b^{2\alpha}}{b^\alpha c^\beta + b^\alpha a^\beta} + \frac{c^{2\alpha}}{c^\alpha a^\beta + c^\alpha b^\beta}.$$

Theo BĐT Schwarz ta có:
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}.$$

Không mất tính tổng quát giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0; a^\beta \ge b^\beta \ge c^\beta > 0$.

Theo BĐT Chebyshev thì:
$$3(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge (a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)$$
$$\Leftrightarrow 2(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$$
$$\Leftrightarrow \frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$

Vậy $T \ge \dfrac{(a^\alpha + b^\alpha + c^\alpha)^2}{\dfrac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)} = \dfrac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}$.

### Cách 3

Để chứng minh bài toán đề ra ta chứng minh bài toán tương đương sau:
$$(a^\beta + b^\beta + c^\beta)\left(\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta}\right) \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2}$$
hay
$$\frac{a^{\alpha + \beta}}{b^\beta + c^\beta} + \frac{b^{\alpha + \beta}}{c^\beta + a^\beta} + \frac{c^{\alpha + \beta}}{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$

Không mất tính tổng quát giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha$; $\dfrac{a^\beta}{b^\beta + c^\beta} \ge \dfrac{b^\beta}{c^\beta + a^\beta} \ge \dfrac{c^\beta}{a^\beta + b^\beta}$.

Theo BĐT Chebyshev thì:
$$\frac{a^{\alpha + \beta}}{b^\beta + c^\beta} + \frac{b^{\alpha + \beta}}{c^\beta + a^\beta} + \frac{c^{\alpha + \beta}}{a^\beta + b^\beta} \ge \frac{1}{3}\left(\frac{a^\beta}{b^\beta + c^\beta} + \frac{b^\beta}{c^\beta + a^\beta} + \frac{c^\beta}{a^\beta + b^\beta}\right)(a^\alpha + b^\alpha + c^\alpha).$$

Mặt khác, theo BĐT Nesbitt ta có $\dfrac{a^\beta}{b^\beta + c^\beta} + \dfrac{b^\beta}{c^\beta + a^\beta} + \dfrac{c^\beta}{a^\beta + b^\beta} \ge \dfrac{3}{2}$. Suy ra:
$$\frac{a^{\alpha + \beta}}{b^\beta + c^\beta} + \frac{b^{\alpha + \beta}}{c^\beta + a^\beta} + \frac{c^{\alpha + \beta}}{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$

### Cách 4

Đặt $S = a^\beta + b^\beta + c^\beta$. Để chứng minh đề ra ta chứng minh bài toán tương đương
$$\frac{2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta}{2(b^\beta + c^\beta)S} + \frac{2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta}{2(c^\beta + a^\beta)S} + \frac{2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta}{2(a^\beta + b^\beta)S} \ge 0$$
hay
$$\frac{2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} + \frac{2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} + \frac{2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge 0 \quad (1).$$

Bài toán đã cho và (1) đều là BĐT đối xứng nên không mất tính tổng quát giả sử $a \ge b \ge c > 0$, khi đó:
$$\begin{cases} 2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta \ge 0 \ge 2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta \\ 0 < b^\beta + c^\beta \le c^\beta + a^\beta \le a^\beta + b^\beta. \end{cases}$$

Suy ra:
$$\frac{2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} \ge \frac{2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta}{c^\beta + a^\beta};$$
$$\frac{2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} = \frac{2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta};$$
$$\frac{2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge \frac{2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta}{c^\beta + a^\beta}.$$

Cộng theo vế ba BĐT trên thì
$$\text{VT}(1) \ge \frac{(2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta) + (2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta) + (2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta)}{c^\beta + a^\beta}.$$

BĐT(1) được chứng minh nếu chứng minh được:
$$(2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta) + (2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta) + (2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta) \ge 0 \quad (2)$$
hay
$$(a^{\alpha + \beta} + b^{\alpha + \beta} - a^\alpha b^\beta - a^\beta b^\alpha) + (b^{\alpha + \beta} + c^{\alpha + \beta} - b^\alpha c^\beta - b^\beta c^\alpha) + (c^{\alpha + \beta} + a^{\alpha + \beta} - c^\alpha a^\beta - c^\beta a^\alpha) \ge 0.$$

Nhận thấy $(a^{\alpha + \beta} + b^{\alpha + \beta} - a^\alpha b^\beta - a^\beta b^\alpha) = a^\alpha(a^\beta - b^\beta) - b^\alpha(a^\beta - b^\beta) = (a^\beta - b^\beta)(a^\alpha - b^\alpha) \ge 0$.

Chứng minh tương tự với hai biểu thức còn lại thì (2) đúng. Vậy (1) được chứng minh, do đó bài toán đề ra cũng được chứng minh.

**Bài toán tổng quát** *(dành cho bạn đọc)*: Cho $n \in \mathbb{N}, n > 1$; $a_i > 0$, $S = \sum_{i = 1}^{n} a_i^\beta$ và $\alpha, \beta \in \mathbb{R}, \alpha, \beta \ge 0$. Chứng minh:
$$\sum_{i = 1}^{n} \frac{a_i^\alpha}{S - a_i^\beta} \ge \frac{n\sum_{i = 1}^{n} a_i^\alpha}{(n - 1)S}.$$

*Ngô Văn Thái (Tổ 34, phường Hoàng Diệu, Thái Bình)*

*Nhận xét (Lê Mai, Hà Nội):* Kỳ này bạn Trần Vĩnh Phú (TP. Hồ Chí Minh) đóng góp 2 cách giải tương tự cách 2 và cách 3 của bạn Ngô Văn Thái.

---

## ĐỀ BÀI TOÁN 79

*Mời các bạn gửi lời giải BÀI TOÁN 79 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/12/2023.*

**BÀI TOÁN 79.** *Cho hình chóp tứ giác đều $S.ABCD$ và một điểm $I$ trên đường cao $SO$ của hình chóp. Mặt phẳng $(\pi)$ qua $I$ cắt các cạnh bên $SA, SB, SC, SD$ của hình chóp tương ứng tại các điểm $M, N, P, Q$. Chứng minh hệ thức:*
$$\frac{1}{SM} + \frac{1}{SP} = \frac{1}{SN} + \frac{1}{SQ}.$$

- *a) Hãy tìm các cách giải của bài toán.*
- *b) Hãy tổng quát bài toán.*
- *c) Nêu và giải bài toán tương tự.*

*Lê Quốc Hán (Trường Đại học Vinh, Nghệ An)*
