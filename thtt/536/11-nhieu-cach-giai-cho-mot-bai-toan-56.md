---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 56 & Đề bài toán 58"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-56"
section: "Nhiều cách giải cho một bài toán"
author: "Đào Văn Nam – Lê Mai – Ngô Văn Thái"
issue: 536
month: 2
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/536/11-nhieu-cach-giai-cho-mot-bai-toan-56/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán — Số 536">
</figure>

## Bài toán 56

*Cho ba số thực dương $a, b, c$. Chứng minh rằng*

$$\frac{a^2}{\sqrt{b^2+c^2}} + \frac{b^2}{\sqrt{c^2+a^2}} + \frac{c^2}{\sqrt{a^2+b^2}} \ge \frac{a+b+c}{\sqrt{2}}.$$

### Lời giải

**Cách 1.** Đặt

$$\begin{cases} x = \sqrt{a^2+b^2} \ge \dfrac{a+b}{\sqrt{2}} \\ y = \sqrt{b^2+c^2} \ge \dfrac{b+c}{\sqrt{2}} \\ z = \sqrt{c^2+a^2} \ge \dfrac{c+a}{\sqrt{2}} \end{cases} \implies \begin{cases} a^2 = \dfrac{x^2 - y^2 + z^2}{2} \\ b^2 = \dfrac{x^2 + y^2 - z^2}{2} \\ c^2 = \dfrac{-x^2 + y^2 + z^2}{2} \end{cases}$$

Do đó:

$$\frac{2a^2}{\sqrt{b^2+c^2}} = \frac{x^2 - y^2 + z^2}{y} = \frac{(x^2+y^2) + (z^2+y^2) - 3y^2}{y} \ge \frac{2xy + 2yz - 3y^2}{y} = 2x + 2z - 3y.$$

Tương tự: $\dfrac{2b^2}{\sqrt{c^2+a^2}} \ge 2x + 2y - 3z$ và $\dfrac{2c^2}{\sqrt{a^2+b^2}} \ge 2y + 2z - 3x$. Cộng vế với vế ba bất đẳng thức trên ta được:

$$\frac{2a^2}{\sqrt{b^2+c^2}} + \frac{2b^2}{\sqrt{c^2+a^2}} + \frac{2c^2}{\sqrt{a^2+b^2}} \ge x + y + z \ge \frac{2(a+b+c)}{\sqrt{2}}.$$

Vậy $\dfrac{a^2}{\sqrt{b^2+c^2}} + \dfrac{b^2}{\sqrt{c^2+a^2}} + \dfrac{c^2}{\sqrt{a^2+b^2}} \ge \dfrac{a+b+c}{\sqrt{2}}$. Dấu đẳng thức xảy ra $\iff a = b = c$.

**Cách 2.** Gọi vế trái là $P$. Theo bất đẳng thức Schwarz:

$$P = \frac{a^4}{a^2\sqrt{b^2+c^2}} + \frac{b^4}{b^2\sqrt{c^2+a^2}} + \frac{c^4}{c^2\sqrt{a^2+b^2}} \ge \frac{(a^2+b^2+c^2)^2}{a^2\sqrt{b^2+c^2} + b^2\sqrt{c^2+a^2} + c^2\sqrt{a^2+b^2}}.$$

Lại có theo bất đẳng thức Bunyakovsky:

$$\begin{aligned}
\left(a^2\sqrt{b^2+c^2} + b^2\sqrt{c^2+a^2} + c^2\sqrt{a^2+b^2}\right)^2 &\le (a^2+b^2+c^2)\big[a^2(b^2+c^2)+b^2(c^2+a^2)+c^2(a^2+b^2)\big] \\
&= 2(a^2+b^2+c^2)(a^2b^2+b^2c^2+c^2a^2) \le \frac{2}{3}(a^2+b^2+c^2)^3.
\end{aligned}$$

Suy ra $P \ge \dfrac{(a^2+b^2+c^2)^2}{\sqrt{\frac{2}{3}(a^2+b^2+c^2)^3}} = \dfrac{\sqrt{3(a^2+b^2+c^2)}}{\sqrt{2}} \ge \dfrac{a+b+c}{\sqrt{2}}$.

**Cách 3.** Bất đẳng thức tương đương với:

$$\frac{\sqrt{2}a^2 - b\sqrt{b^2+c^2}}{\sqrt{b^2+c^2}} + \frac{\sqrt{2}b^2 - c\sqrt{c^2+a^2}}{\sqrt{c^2+a^2}} + \frac{\sqrt{2}c^2 - a\sqrt{a^2+b^2}}{\sqrt{a^2+b^2}} \ge 0 \quad (*).$$

Không mất tính tổng quát giả sử $a \ge b \ge c > 0$. Khi đó $\sqrt{2}a^2 - b\sqrt{b^2+c^2} \ge 0 \ge \sqrt{2}c^2 - a\sqrt{a^2+b^2}$ và $0 < \sqrt{b^2+c^2} \le \sqrt{c^2+a^2} \le \sqrt{a^2+b^2}$, nên:

$$\frac{\sqrt{2}a^2 - b\sqrt{b^2+c^2}}{\sqrt{b^2+c^2}} \ge \frac{\sqrt{2}a^2 - b\sqrt{b^2+c^2}}{\sqrt{c^2+a^2}}, \qquad \frac{\sqrt{2}c^2 - a\sqrt{a^2+b^2}}{\sqrt{a^2+b^2}} \ge \frac{\sqrt{2}c^2 - a\sqrt{a^2+b^2}}{\sqrt{c^2+a^2}}.$$

Cộng vế với vế, vế trái $Q$ của $(*)$ thỏa:

$$Q \ge \frac{\sqrt{2}(a^2+b^2+c^2) - \left(b\sqrt{b^2+c^2} + c\sqrt{c^2+a^2} + a\sqrt{a^2+b^2}\right)}{\sqrt{c^2+a^2}}.$$

Theo bất đẳng thức Bunyakovsky:

$$\left(b\sqrt{b^2+c^2} + c\sqrt{c^2+a^2} + a\sqrt{a^2+b^2}\right)^2 \le (b^2+c^2+a^2)\big[(b^2+c^2)+(c^2+a^2)+(a^2+b^2)\big] = 2(a^2+b^2+c^2)^2,$$

suy ra $\sqrt{2}(a^2+b^2+c^2) \ge b\sqrt{b^2+c^2} + c\sqrt{c^2+a^2} + a\sqrt{a^2+b^2}$, tức $Q \ge 0$.

**Cách 4.** Giả sử $a \ge b \ge c \implies \dfrac{1}{\sqrt{b^2+c^2}} \ge \dfrac{1}{\sqrt{c^2+a^2}} \ge \dfrac{1}{\sqrt{a^2+b^2}}$. Áp dụng bất đẳng thức Chebyshev rồi bất đẳng thức Cauchy–Schwarz:

$$\frac{a^2}{\sqrt{b^2+c^2}} + \frac{b^2}{\sqrt{c^2+a^2}} + \frac{c^2}{\sqrt{a^2+b^2}} \ge \frac{1}{3}(a^2+b^2+c^2)\left(\frac{1}{\sqrt{b^2+c^2}} + \frac{1}{\sqrt{c^2+a^2}} + \frac{1}{\sqrt{a^2+b^2}}\right).$$

Lại có $\dfrac{1}{\sqrt{b^2+c^2}} + \dfrac{1}{\sqrt{c^2+a^2}} + \dfrac{1}{\sqrt{a^2+b^2}} \ge \dfrac{9}{\sqrt{b^2+c^2} + \sqrt{c^2+a^2} + \sqrt{a^2+b^2}} \ge \dfrac{9}{\sqrt{6(a^2+b^2+c^2)}}$, do đó:

$$\text{VT} \ge \frac{3(a^2+b^2+c^2)}{\sqrt{6(a^2+b^2+c^2)}} = \frac{3}{\sqrt{6}}\sqrt{a^2+b^2+c^2} \ge \frac{3}{\sqrt{6}}\cdot\frac{a+b+c}{\sqrt{3}} = \frac{a+b+c}{\sqrt{2}}.$$

*Đào Văn Nam (GV Trường TH, THCS & THPT Archimedes Đông Anh, Hà Nội).*

*Nhận xét (Lê Mai, Hà Nội):* Ngoài 4 cách giải trên, Tòa soạn còn nhận được lời giải tương tự từ các bạn Nguyễn Hùng Cường (Bình Định), Hoàng Minh Dũng (Quảng Bình), Nguyễn Hoàng Ngọc (Thừa Thiên Huế).

---

## Đề bài toán 58

*Mời các bạn gửi lời giải Bài toán 58 về Tòa soạn Tạp chí TH&TT trước ngày 31/3/2022.*

**Bài toán 58.** *Cho $x, y, z$ là các số thực dương. Chứng minh rằng*

$$\frac{x^3}{x^2+xy+y^2} + \frac{y^3}{y^2+yz+z^2} + \frac{z^3}{z^2+zx+x^2} \ge \frac{x+y+z}{3}.$$

*Ngô Văn Thái (Tổ 9, phường Hoàng Diệu, TP. Thái Bình).*
