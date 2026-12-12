---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán: Giải bài toán 62 – Đề bài toán 64"
slug: nhieu-cach-giai-cho-mot-bai-toan-62
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái, Lê Mai, Đào Văn Nam"
issue: 542
month: 8
year: 2022
magazine_pages: "44–45"
pages: "46–47"
lang: vi
permalink: /thtt/542/nhieu-cach-giai-cho-mot-bai-toan-62/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 62
*Cho ba số thực dương $a, b, c$ và $\alpha, \beta \in \mathbb{R}, \alpha, \beta \ge 0$. Chứng minh rằng*
$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

**Lời giải.** Đặt $T = \dfrac{a^\alpha}{b^\beta + c^\beta} + \dfrac{b^\alpha}{c^\beta + a^\beta} + \dfrac{c^\alpha}{a^\beta + b^\beta}$.

### Cách 1
Dễ thấy
$$T = \frac{a^{2\alpha}}{a^\alpha b^\beta + a^\alpha c^\beta} + \frac{b^{2\alpha}}{b^\alpha c^\beta + b^\alpha a^\beta} + \frac{c^{2\alpha}}{c^\alpha a^\beta + c^\alpha b^\beta}.$$
Theo BĐT Schwarz ta có:
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta}.$$
Với $a, b, c > 0; \alpha, \beta \ge 0$ thì $(a^\alpha - b^\alpha), (a^\beta - b^\beta)$ không thể trái dấu nên $(a^\alpha - b^\alpha)(a^\beta - b^\beta) \ge 0$ hay $a^{\alpha+\beta} + b^{\alpha+\beta} \ge a^\alpha b^\beta + a^\beta b^\alpha$.

Tương tự: $b^{\alpha+\beta} + c^{\alpha+\beta} \ge b^\alpha c^\beta + b^\beta c^\alpha$; $c^{\alpha+\beta} + a^{\alpha+\beta} \ge c^\alpha a^\beta + c^\beta a^\alpha$.

Vậy
$$2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$$
$$\Leftrightarrow 2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) + 2(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta) \ge 3(a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta)$$
$$\Leftrightarrow \frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$
Do đó
$$T \ge \frac{(a^\alpha + b^\alpha + c^\alpha)^2}{\frac{2}{3}(a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)} = \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$
Dấu đẳng thức xảy ra $\Leftrightarrow a = b = c$ hoặc $\beta = 0$. Bài toán được chứng minh.

### Cách 2
Tương tự Cách 1, áp dụng BĐT Schwarz để được mẫu là $a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta$. Không mất tính tổng quát giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0; a^\beta \ge b^\beta \ge c^\beta > 0$. Theo bất đẳng thức Chebyshev thì:
$$3(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge (a^\alpha + b^\alpha + c^\alpha)(a^\beta + b^\beta + c^\beta)$$
$$\Leftrightarrow 2(a^{\alpha+\beta} + b^{\alpha+\beta} + c^{\alpha+\beta}) \ge a^\alpha b^\beta + a^\alpha c^\beta + b^\alpha c^\beta + b^\alpha a^\beta + c^\alpha a^\beta + c^\alpha b^\beta.$$
Từ đây cộng hai vế với $2(a^\alpha b^\beta + \dots + c^\alpha b^\beta)$ và suy ra điều phải chứng minh giống Cách 1.

### Cách 3
Để chứng minh BĐT ở đề ra ta chứng minh:
$$(a^\beta + b^\beta + c^\beta)\left(\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta}\right) \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2}$$
hay
$$\frac{a^{\alpha+\beta}}{b^\beta + c^\beta} + \frac{b^{\alpha+\beta}}{c^\beta + a^\beta} + \frac{c^{\alpha+\beta}}{a^\beta + b^\beta} \ge \frac{a^\alpha + b^\alpha + c^\alpha}{2}.$$
Không mất tính tổng quát giả sử $a \ge b \ge c > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha; \dfrac{a^\beta}{b^\beta + c^\beta} \ge \dfrac{b^\beta}{c^\beta + a^\beta} \ge \dfrac{c^\beta}{a^\beta + b^\beta}$.

Theo BĐT Chebyshev thì
$$\frac{a^{\alpha+\beta}}{b^\beta + c^\beta} + \frac{b^{\alpha+\beta}}{c^\beta + a^\beta} + \frac{c^{\alpha+\beta}}{a^\beta + b^\beta} \ge \frac{1}{3}\left(\frac{a^\beta}{b^\beta + c^\beta} + \frac{b^\beta}{c^\beta + a^\beta} + \frac{c^\beta}{a^\beta + b^\beta}\right)(a^\alpha + b^\alpha + c^\alpha).$$
Mặt khác, theo bất đẳng thức Nesbitt ta được $\dfrac{a^\beta}{b^\beta + c^\beta} + \dfrac{b^\beta}{c^\beta + a^\beta} + \dfrac{c^\beta}{a^\beta + b^\beta} \ge \dfrac{3}{2}$. Suy ra đpcm.

### Cách 4
Đặt $S = a^\beta + b^\beta + c^\beta$. Để chứng minh BĐT ở đề ra ta chứng minh
$$\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{2(b^\beta + c^\beta)S} + \frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{2(c^\beta + a^\beta)S} + \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{2(a^\beta + b^\beta)S} \ge 0$$
hay
$$\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} + \frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} + \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} \ge 0 \quad (1).$$
Không mất tính tổng quát giả sử $a \ge b \ge c > 0$, khi đó:
$$\begin{cases} 2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta \ge 0 \ge 2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta \\ 0 < b^\beta + c^\beta \le c^\beta + a^\beta \le a^\beta + b^\beta. \end{cases}$$
Suy ra:
$$\begin{aligned}
\frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{b^\beta + c^\beta} &\ge \frac{2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta}{c^\beta + a^\beta}; \\
\frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta} &= \frac{2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta}{c^\beta + a^\beta}; \\
\frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{a^\beta + b^\beta} &\ge \frac{2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta}{c^\beta + a^\beta}.
\end{aligned}$$
Cộng theo vế ba BĐT trên sẽ được:
$$\text{VT}(1) \ge \frac{(2a^{\alpha+\beta} - a^\alpha b^\beta - a^\alpha c^\beta) + (2b^{\alpha+\beta} - b^\alpha c^\beta - b^\alpha a^\beta) + (2c^{\alpha+\beta} - c^\alpha a^\beta - c^\alpha b^\beta)}{c^\beta + a^\beta}.$$
Ta chỉ cần chứng minh tử số $\ge 0$, tức là:
$$(a^{\alpha+\beta} + b^{\alpha+\beta} - a^\alpha b^\beta - a^\beta b^\alpha) + (b^{\alpha+\beta} + c^{\alpha+\beta} - b^\alpha c^\beta - b^\beta c^\alpha) + (c^{\alpha+\beta} + a^{\alpha+\beta} - c^\alpha a^\beta - c^\beta a^\alpha) \ge 0.$$
Nhận thấy $a^{\alpha+\beta} + b^{\alpha+\beta} - a^\alpha b^\beta - a^\beta b^\alpha = (a^\beta - b^\beta)(a^\alpha - b^\alpha) \ge 0$. Tương tự với hai biểu thức còn lại, suy ra (1) đúng.

*NGÔ VĂN THÁI (Tổ 9, phường Hoàng Diệu, TP. Thái Bình)*

**Nhận xét.** Ngoài 4 cách giải trên của bạn Ngô Văn Thái, người giới thiệu bài toán 62, Tòa soạn không nhận được thêm cách giải nào khác từ các bạn đọc gửi về.

*LÊ MAI (Hà Nội)*

---

## ĐỀ BÀI TOÁN 64
*(Mời các bạn gửi lời giải về Tòa soạn Tạp chí TH&TT trước ngày 30.9.2022)*

**BÀI TOÁN 64.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} + \frac{b^2}{a^2 + b^2 + c^2 + 3ca} + \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{1}{2}.$$
*ĐÀO VĂN NAM (GV THPT Phương Nam, Q. Hoàng Mai, Hà Nội)*
