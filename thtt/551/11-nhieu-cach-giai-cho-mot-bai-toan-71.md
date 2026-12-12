---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 71 & Đề bài toán 73)"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-71"
section: "Nhiều cách giải cho một bài toán"
author: "Đào Văn Nam – Lê Mai – Đào Quốc Chung"
issue: 551
month: 5
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/551/11-nhieu-cach-giai-cho-mot-bai-toan-71/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 71

**BÀI TOÁN 71.** *Cho $m$ số thực dương $a_1, a_2, \dots, a_m\ (m \in \mathbb{N},\ m \ge 2)$ và $S = a_1 + a_2 + \dots + a_m$. Chứng minh rằng:*
$$\frac{a_1}{S - a_1} + \frac{a_2}{S - a_2} + \dots + \frac{a_m}{S - a_m} \ge \frac{m}{m - 1}.$$

**Lời giải.**

- **Cách 1.** Đặt $P = \sum_{i=1}^m \dfrac{a_i}{S - a_i}$. Ta có $SP = \sum_{i=1}^m \dfrac{a_i^2}{S - a_i} + S$. Theo BĐT Schwarz:
$$SP \ge \frac{(a_1 + \dots + a_m)^2}{mS - (a_1 + \dots + a_m)} + S = \frac{S^2}{(m - 1)S} + S = \frac{mS}{m - 1} \Rightarrow P \ge \frac{m}{m - 1}.$$
Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_m$.

- **Cách 2.** Đặt $T = \sum_{i=1}^m \dfrac{S - a_i}{S} = m - 1$ và $Q = \sum_{i=1}^m \dfrac{S}{S - a_i} = P + m$. Theo BĐT Schwarz: $TQ \ge m^2 \Rightarrow (m - 1)(P + m) \ge m^2 \Leftrightarrow P \ge \dfrac{m}{m - 1}$.

- **Cách 3.** Tương tự cách 2 nhưng áp dụng BĐT Cauchy cho $T$ và $Q$:
$$T \ge m\sqrt[m]{\prod_{i=1}^m \frac{S - a_i}{S} }, \qquad Q \ge m\sqrt[m]{\prod_{i=1}^m \frac{S}{S - a_i} } \Rightarrow TQ \ge m^2 \Leftrightarrow P \ge \frac{m}{m - 1}.$$

- **Cách 4.** Viết $P = \sum_{i=1}^m \dfrac{1}{1 - a_i/S} - m$. Theo BĐT Schwarz:
$$\sum_{i=1}^m \frac{1}{1 - a_i/S} \ge \frac{m^2}{m - \sum_{i=1}^m (a_i/S)} = \frac{m^2}{m - 1} \Rightarrow P \ge \frac{m^2}{m - 1} - m = \frac{m}{m - 1}.$$

- **Cách 5.** BĐT tương đương $\sum_{i=1}^m \dfrac{ma_i - S}{S - a_i} \ge 0$ (*). Giả sử $a_1 \ge a_2 \ge \dots \ge a_m > 0$, khi đó hai dãy $(ma_i - S)$ và $\left(\dfrac{1}{S - a_i}\right)$ cùng đơn điệu giảm. Theo BĐT Chebyshev:
$$\text{VT}(*) \ge \frac{1}{m}\left(\sum_{i=1}^m (ma_i - S)\right)\left(\sum_{i=1}^m \frac{1}{S - a_i}\right) = 0.$$

- **Cách 6.** Với $X > -1$ ta có $X \ge \dfrac{(2\alpha + 1)X - \alpha^2}{X + 1}$. Áp dụng với $X = \dfrac{a_i}{S - a_i}$ và $\alpha = \dfrac{1}{m - 1}$ được $\dfrac{a_i}{S - a_i} \ge \dfrac{m^2a_i - S}{(m - 1)^2 S}$. Cộng $m$ bất đẳng thức lại được $P \ge \dfrac{(m^2 - m)S}{(m - 1)^2 S} = \dfrac{m}{m - 1}$.

- **Cách 7.** Với $m$ số dương $x_1, \dots, x_m$, theo BĐT Cauchy $x_1^m + (m - 1)x_j^m \ge mx_1x_j^{m-1}$ ($j = 2, \dots, m$). Cộng lại suy ra $\dfrac{x_1^{m-1} }{x_2^{m-1} + \dots + x_m^{m-1} } \ge \dfrac{mx_1^m}{(m - 1)(x_1^m + \dots + x_m^m)}$. Thiết lập tương tự cho các chỉ số rồi cộng theo vế và đặt $a_i = x_i^{m-1}$ thu được đpcm.

*(Đào Văn Nam, GV TH&THCS May Academy Hoàng Mai, Hà Nội — Nhận xét của Lê Mai, Hà Nội: Hoan nghênh Nguyễn Hùng Cường ở Bình Định đóng góp 6 cách giải và Nguyễn Văn Cảnh ở Long An đóng góp 2 cách giải, trong đó có cách dùng BĐT Jensen)*

## Bài tập đề nghị (Bài toán 73)

**BÀI TOÁN 73.** *Cho hình vuông $ABCD$. Gọi $E$ là điểm nằm giữa hai điểm $D$ và $C$. Tia phân giác của góc $\widehat{ABE}$ cắt $AD$ tại $K$. Chứng minh rằng $BE = AK + CE$.*

*(Đào Quốc Chung, GV THCS Vạn Phong, Diễn Châu, Nghệ An — Hạn gửi lời giải: trước ngày 30/6/2023)*
