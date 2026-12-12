---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 77 – Đề bài toán 79)"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-77"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái – Lê Mai – Lê Quốc Hán"
issue: 557
month: 11
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/557/12-nhieu-cach-giai-cho-mot-bai-toan-77/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 77

**Đề bài.** *Cho ba số thực dương $a, b, c$ và $\alpha, \beta \in \mathbb{R},\ \alpha, \beta \ge 0$. Chứng minh rằng:*
$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

**Lời giải.** Đặt $T = \dfrac{a^\alpha}{b^\beta + c^\beta} + \dfrac{b^\alpha}{c^\beta + a^\beta} + \dfrac{c^\alpha}{a^\beta + b^\beta}$.

### Cách 1
Dễ thấy $T = \dfrac{a^{2\alpha} }{a^\alpha b^\beta + a^\alpha c^\beta} + \dfrac{b^{2\alpha} }{b^\alpha c^\beta + b^\alpha a^\beta} + \dfrac{c^{2\alpha} }{c^\alpha a^\beta + c^\alpha b^\beta}$. Theo BĐT Schwarz ta có:
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}.$$
Với $a, b, c > 0;\ \alpha, \beta \ge 0$ thì $(a^\alpha - b^\alpha)(a^\beta - b^\beta) \ge 0$ hay $a^{\alpha + \beta} + b^{\alpha + \beta} \ge a^\alpha b^\beta + a^\beta b^\alpha$. Cộng ba bất đẳng thức tương tự:
$$2(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$
Cộng hai vế với $2(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta)$ thu được:
$$\frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$
Do đó $T \ge \dfrac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}$. Dấu đẳng thức xảy ra $\Leftrightarrow a = b = c$ hoặc $\beta = 0$.

### Cách 2
Dùng BĐT Schwarz như Cách 1. Không mất tính tổng quát giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0;\ a^\beta \ge b^\beta \ge c^\beta > 0$. Theo BĐT Chebyshev:
$$3(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge (a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)$$
$$\Leftrightarrow 2(a^{\alpha + \beta} + b^{\alpha + \beta} + c^{\alpha + \beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta,$$
từ đó suy ra $\dfrac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge \sum_{\text{sym} } a^\alpha b^\beta$ và kết luận như Cách 1.

### Cách 3
Bất đẳng thức cần chứng minh tương đương với:
$$(a^\beta + b^\beta + c^\beta)\left(\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta}\right) \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2}$$
$$\Leftrightarrow \frac{a^{\alpha + \beta} }{b^\beta + c^\beta} + \frac{b^{\alpha + \beta} }{c^\beta + a^\beta} + \frac{c^{\alpha + \beta} }{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$
Giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha$ và $\dfrac{a^\beta}{b^\beta + c^\beta} \ge \dfrac{b^\beta}{c^\beta + a^\beta} \ge \dfrac{c^\beta}{a^\beta + b^\beta}$. Theo BĐT Chebyshev và BĐT Nesbitt:
$$\frac{a^{\alpha + \beta} }{b^\beta + c^\beta} + \frac{b^{\alpha + \beta} }{c^\beta + a^\beta} + \frac{c^{\alpha + \beta} }{a^\beta + b^\beta} \ge \frac{1}{3}\left(\frac{a^\beta}{b^\beta + c^\beta} + \frac{b^\beta}{c^\beta + a^\beta} + \frac{c^\beta}{a^\beta + b^\beta}\right)(a^\alpha + b^\alpha + c^\alpha) \ge \frac{1}{3}\cdot\frac{3}{2}(a^\alpha + b^\alpha + c^\alpha) = \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$

### Cách 4
Đặt $S = a^\beta + b^\beta + c^\beta$. BĐT tương đương với:
$$\frac{2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} + \frac{2b^{\alpha + \beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} + \frac{2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge 0 \qquad (1).$$
Giả sử $a \ge b \ge c > 0$, khi đó $2a^{\alpha + \beta} - a^\alpha b^\beta - a^\alpha c^\beta \ge 0 \ge 2c^{\alpha + \beta} - c^\alpha a^\beta - c^\alpha b^\beta$ và $0 < b^\beta + c^\beta \le c^\beta + a^\beta \le a^\beta + b^\beta$. Suy ra mỗi phân thức của vế trái (1) đều lớn hơn hoặc bằng phân thức có mẫu là $c^\beta + a^\beta$. Cộng lại, ta chỉ cần chứng minh tử số tổng không âm:
$$(a^{\alpha + \beta} + b^{\alpha + \beta} - a^\alpha b^\beta - a^\beta b^\alpha) + (b^{\alpha + \beta} + c^{\alpha + \beta} - b^\alpha c^\beta - b^\beta c^\alpha) + (c^{\alpha + \beta} + a^{\alpha + \beta} - c^\alpha a^\beta - c^\beta a^\alpha) \ge 0,$$
đúng vì $a^{\alpha + \beta} + b^{\alpha + \beta} - a^\alpha b^\beta - a^\beta b^\alpha = (a^\beta - b^\beta)(a^\alpha - b^\alpha) \ge 0$.

*Bài toán tổng quát:* Cho $n \in \mathbb{N},\ n > 1;\ a_i > 0,\ S = \sum_{i=1}^n a_i^\beta$ và $\alpha, \beta \ge 0$. Chứng minh $\displaystyle\sum_{i=1}^n \frac{a_i^\alpha}{S - a_i^\beta} \ge \frac{n\sum_{i=1}^n a_i^\alpha}{(n - 1)S}$.

*Ngô Văn Thái (Thái Bình) · Nhận xét: Lê Mai (Hà Nội) — hoan nghênh bạn Trần Vĩnh Phú (TP. Hồ Chí Minh) đóng góp 2 cách giải.*

---

## ĐỀ BÀI TOÁN 79

**BÀI TOÁN 79.** *Cho hình chóp tứ giác đều $S.ABCD$ và một điểm $I$ trên đường cao $SO$ của hình chóp. Mặt phẳng $(\pi)$ qua $I$ cắt các cạnh bên $SA, SB, SC, SD$ của hình chóp tương ứng tại các điểm $M, N, P, Q$. Chứng minh hệ thức:*
$$\frac{1}{SM} + \frac{1}{SP} = \frac{1}{SN} + \frac{1}{SQ}.$$
- a) Hãy tìm các cách giải của bài toán.
- b) Hãy tổng quát bài toán.
- c) Nêu và giải bài toán tương tự.

*Lê Quốc Hán (Trường Đại học Vinh, Nghệ An)*
