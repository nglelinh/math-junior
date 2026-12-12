---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 45 & Đề bài toán 47"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-45"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái, Lê Mai & Đoàn Cát Nhơn"
issue: 524
month: 2
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/524/11-nhieu-cach-giai-cho-mot-bai-toan-45/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 45

**Bài toán 45.** *Cho $n$ số thực dương $x_1, x_2, \dots, x_n,\ n \in \mathbb{N},\ n \ge 1$. Chứng minh rằng bất đẳng thức*
$$(x_1 + x_2 + \dots + x_n)\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) \ge n^2.$$

**Lời giải.**

**Cách 1.** Từ giả thiết đã cho, theo bất đẳng thức (BĐT) AM-GM ta được:
$$x_1 + x_2 + \dots + x_n \ge n\sqrt[n]{x_1 x_2 \cdots x_n}$$
$$\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n} \ge n\sqrt[n]{\frac{1}{x_1 x_2 \cdots x_n}}.$$
Nhân theo vế hai BĐT trên và rút gọn sẽ được điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$.

**Cách 2.** Với giả thiết đã cho, theo BĐT CBS sẽ được:
$$(x_1 + x_2 + \dots + x_n)\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) = \left[(\sqrt{x_1})^2 + (\sqrt{x_2})^2 + \dots + (\sqrt{x_n})^2\right]\left[\left(\frac{1}{\sqrt{x_1}}\right)^2 + \left(\frac{1}{\sqrt{x_2}}\right)^2 + \dots + \left(\frac{1}{\sqrt{x_n}}\right)^2\right] \ge n^2.$$
Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$.

**Cách 3.** Theo BĐT Cauchy-Schwarz dạng Engel:
$$\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n} \ge \frac{(\underbrace{1 + 1 + \dots + 1}_{n})^2}{x_1 + x_2 + \dots + x_n} = \frac{n^2}{x_1 + x_2 + \dots + x_n}$$
$$\Leftrightarrow (x_1 + x_2 + \dots + x_n)\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) \ge n^2.$$
Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$. Bài toán được chứng minh.

**Cách 4.** Bài toán đã cho là một BĐT đối xứng, không mất tính tổng quát giả sử $x_1 \ge x_2 \ge \dots \ge x_n > 0 \Rightarrow 0 < \dfrac{1}{x_1} \le \dfrac{1}{x_2} \le \dots \le \dfrac{1}{x_n}$.

Theo BĐT Chebyshev thì:
$$(x_1 + x_2 + \dots + x_n)\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) \ge n\left(\frac{x_1}{x_1} + \frac{x_2}{x_2} + \dots + \frac{x_n}{x_n}\right) = n^2.$$
Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$. Bài toán được chứng minh.

**Cách 5.**
- Với $n = 1$ BĐT trở thành đẳng thức, cũng dễ dàng chứng minh BĐT đúng với $n = 2$.
- Giả sử BĐT đúng với $n = k,\ k \in \mathbb{N},\ k \ge 2$ tức là $(x_1 + x_2 + \dots + x_k)\left(\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_k}\right) \ge k^2$.

Ta chứng minh BĐT cũng đúng với $n = k + 1$. Đặt $P = x_1 + x_2 + \dots + x_k,\ Q = \dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_k}$.

Vì
$$(P + x_{k+1})\left(Q + \frac{1}{x_{k+1}}\right) \ge PQ + 2\sqrt{PQ} + 1 \ge k^2 + 2k + 1 = (k + 1)^2.$$
Theo nguyên lý quy nạp toán học bài toán được chứng minh. Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$.

**Cách 6.** Đặt $S = x_1 + x_2 + \dots + x_n$. Bài toán cần chứng minh tương đương BĐT:
$$\frac{S - n x_1}{x_1} + \frac{S - n x_2}{x_2} + \dots + \frac{S - n x_n}{x_n} \ge 0.$$

Bài toán đã cho là một BĐT đối xứng, không mất tính tổng quát giả sử $0 < x_1 \le x_2 \le \dots \le x_n \Rightarrow S - n x_1 \ge S - n x_2 \ge \dots \ge S - n x_n$.

Dễ thấy trong dãy các biểu thức $S - n x_1,\ S - n x_2, \dots,\ S - n x_n$, sẽ tồn tại biểu thức thứ $J\ (1 < J \le n)$ để $0 \ge S - n x_J$, khi đó $S - n x_1 \ge 0 \ge \dots \ge S - n x_J \ge \dots \ge S - n x_n$.

Nên $\dfrac{S - n x_i}{x_i} \ge \dfrac{S - n x_i}{x_J},\ \forall i = \overline{1, n}$
$$\Rightarrow \sum_{i=1}^n \frac{S - n x_i}{x_i} \ge \sum_{i=1}^n \frac{S - n x_i}{x_J} = \frac{nS - nS}{x_J} = 0.$$
Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$. Bài toán được chứng minh.

**Cách 7.** Đặt $S = x_1 + x_2 + \dots + x_n$, ta chứng minh BĐT tương đương:
$$\left(\frac{S}{x_1} + \frac{S}{x_2} + \dots + \frac{S}{x_n}\right) \ge n^2 \Leftrightarrow \left(\frac{S - x_1}{x_1} + \frac{S - x_2}{x_2} + \dots + \frac{S - x_n}{x_n}\right) \ge n^2 - n.$$

Hiển nhiên $\left[\dfrac{S - x_i}{x_i} - (n - 1)\right]^2 \ge 0,\ \forall i = \overline{1, n}$
$$\Leftrightarrow \frac{S - x_i}{x_i} \ge \frac{[2(n - 1) + 1]\left(\dfrac{S - x_i}{x_i}\right) - (n - 1)^2}{\dfrac{S - x_i}{x_i} + 1},\ \forall i = \overline{1, n} \Leftrightarrow \frac{S - x_i}{x_i} \ge \frac{(2n - 1)(S - x_i) - (n - 1)^2 x_i}{S},\ \forall i = \overline{1, n}.$$

Cộng theo $i$ từ $1$ đến $n$:
$$\sum_{i=1}^n \frac{S - x_i}{x_i} \ge \sum_{i=1}^n \frac{(2n - 1)(S - x_i) - (n - 1)^2 x_i}{S} = \frac{(2n - 1)(n - 1)S - (n - 1)^2 S}{S} = n^2 - n.$$
Đẳng thức xảy ra khi và chỉ khi hoặc $n = 1$ hoặc $x_1 = x_2 = \dots = x_n$.

*Lời bình.* Bài toán trên là một BĐT cơ bản có tính ứng dụng mạnh để chứng minh nhiều bài toán BĐT đại số và BĐT hình học. Có thể coi BĐT đề ra là hệ quả của cả bốn BĐT kinh điển (AM-GM, CBS, Cauchy-Schwarz dạng Engel, Chebyshev). Cách 5 nhắc ta nghĩ tới phương pháp quy nạp toán học. Cách 6, 7 là hai cách giải thuần túy mang tính độc lập, sáng tạo, dành cho các bạn chưa học về các BĐT kinh điển.

*NGÔ VĂN THÁI (Thái Bình)*

*Nhận xét.* Ngoài 7 cách giải của bạn Ngô Văn Thái, Tòa soạn còn nhận được một số cách giải đúng từ các bạn tại Thừa Thiên Huế và Đồng Tháp.

*LÊ MAI (Hà Nội)*

## Đề bài mới — Bài toán 47

Mời các bạn gửi lời giải Bài toán 47 về Tòa soạn Tạp chí TH&TT trước ngày 31.3.2021.

**Bài toán 47.** *Cho tam giác $ABC$, $M$ và $N$ là hai điểm nằm trên đường phân giác trong $AD$ thoả mãn $\widehat{ABN} = \widehat{CBM}$. Chứng minh rằng $\widehat{ACN} = \widehat{BCM}$.*

*ĐOÀN CÁT NHƠN (GV THCS P. Bình Định, tỉnh Bình Định) giới thiệu*
