---
layout: thtt_article
title: "Dùng tính đơn điệu của hàm số dạng y = ax + b để chứng minh bất đẳng thức"
slug: "02-dung-tinh-don-dieu-cua-ham-so-bac-nhat-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Phan Văn Anh (GV THPT Số 1 Quảng Trạch, Quảng Bình)"
issue: 414
month: "12"
year: 2011
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/414/02-dung-tinh-don-dieu-cua-ham-so-bac-nhat-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

> **Nhắc lại.** Xét hàm số $y = ax + b$.
> - Khi $a > 0$ thì hàm số đồng biến trên $\mathbb{R}$.
> - Khi $a < 0$ thì hàm số nghịch biến trên $\mathbb{R}$.
> - Khi $a = 0$ thì hàm số không đổi trên $\mathbb{R}$.

---

**Bài toán 1.** *Cho $x, y, z \in [0; 1]$. Chứng minh rằng*

$$x + y + z - (xy + yz + xz) \le 1.$$

**Lời giải.** Bất đẳng thức tương đương $(1 - y - z)x + y + z - yz - 1 \le 0$.

Xét hàm số $f(x) = (1 - y - z)x + y + z - yz - 1$, có $f(0) = y + z - yz - 1 = -(1 - y)(1 - z) \le 0$ và $f(1) = -yz \le 0$.

- Nếu $1 - y - z > 0$ thì $f(x)$ đồng biến trên $[0; 1]$. Do $x \le 1 \Rightarrow f(x) \le f(1) \le 0$.
- Nếu $1 - y - z < 0$ thì $f(x)$ nghịch biến trên $[0; 1]$. Do $x \ge 0 \Rightarrow f(x) \le f(0) \le 0$.
- Nếu $1 - y - z = 0$ thì $f(x) = y + z - yz - 1 = -yz \le 0$.

Vậy $f(x) \le 0 \; \forall x, y, z \in [0; 1]$. Dấu bằng xảy ra khi $(x; y; z) = (0; 0; 1)$ và các hoán vị của nó. $\blacksquare$

**Chú ý.** Từ bài toán trên ta nhận thấy, với hàm số bậc nhất $f(x) = ax + b$ trên $[\alpha; \beta]$:
- Nếu $f(\alpha) \le 0, f(\beta) \le 0$ thì $f(x) \le 0, \; \forall x \in [\alpha; \beta]$.
- Nếu $f(\alpha) \ge 0, f(\beta) \ge 0$ thì $f(x) \ge 0, \; \forall x \in [\alpha; \beta]$.
- $\min\{f(\alpha); f(\beta)\} \le f(x) \le \max\{f(\alpha); f(\beta)\}$ với $\forall x \in [\alpha; \beta]$.

**Tổng quát.** *Cho $x, y, z \in [0; 1]$. Tìm giá trị lớn nhất của biểu thức $A = x + y + z - m(xy + yz + xz)$ với $m \ge 1$.*

**Lời giải.** $A = (1 - my - mz)x + y + z - myz$. Xét $f(x) = (1 - my - mz)x + y + z - myz$ trên $[0; 1]$, có:
- $f(0) = y + z - myz = 1 - (1 - y)(1 - z) + yz - myz = 1 - (1 - y)(1 - z) - yz(m - 1) \le 1$.
- $f(1) = 1 - my - mz + y + z - myz = 1 - (m - 1)(y + z) - myz \le 1$.

Khi đó $f(x) \le \max\{f(1); f(0)\} = 1$ nên $\max A = 1$ khi $(x; y; z) = (0; 0; 1)$ và các hoán vị của nó. $\blacksquare$

*Nhận xét.* Từ Bài toán 1 ta cũng có cách giải ngắn hơn: $A = x + y + z - (xy + yz + xz) - (m - 1)(xy + yz + xz) \le 1 - (m - 1)(xy + yz + xz) \le 1$.

---

**Bài toán 2.** *Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng*

$$4(xy + yz + xz) \le 9xyz + 1.$$

**Lời giải.** Không giảm tổng quát, giả sử $x \ge y \ge z \Rightarrow \dfrac{1}{3} \le x \le 1$. Ta có

$$4(xy + yz + xz) \le 9xyz + 1 \Leftrightarrow (9yz - 4y - 4z)x + 1 - 4yz \ge 0.$$

Xét hàm số $f(x) = (9yz - 4y - 4z)x + 1 - 4yz$ trên $\left[\dfrac{1}{3}; 1\right]$, để ý rằng khi $x = 1$ thì $y = z = 0$, khi $x = \dfrac{1}{3}$ thì $y = z = \dfrac{1}{3}$. Ta có $f(1) = 1$; $f\!\left(\dfrac{1}{3}\right) = 0$. Do đó $f(x) \ge \min\left\{f(1); f\!\left(\dfrac{1}{3}\right)\right\} = 0$, dấu bằng xảy ra khi $x = y = z = \dfrac{1}{3}$ (và cả tại các hoán vị của $\left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$). $\blacksquare$

**Tổng quát.** *Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm giá trị lớn nhất của $A = xy + yz + xz + mxyz$.*

**Lời giải.** Theo Bài toán 2, ta có

$$A = xy + yz + xz - \frac{9}{4}xyz + \left(m + \frac{9}{4}\right)xyz \le \frac{1}{4} + \left(m + \frac{9}{4}\right)xyz.$$

- Nếu $m < -\dfrac{9}{4}$ thì $A \le \dfrac{1}{4}$, nên $\max A = \dfrac{1}{4}$, đạt được khi $(x; y; z) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$ và các hoán vị của nó.
- Nếu $m \ge -\dfrac{9}{4}$ thì

$$A \le \frac{1}{4} + \left(m + \frac{9}{4}\right)\left(\frac{x + y + z}{3}\right)^3 = \frac{1}{4} + \left(m + \frac{9}{4}\right)\frac{1}{27} = \frac{m + 9}{27},$$

nên $\max A = \dfrac{m + 9}{27}$, đạt được khi $x = y = z = \dfrac{1}{3}$.

---

**Bài toán 3.** *Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng*

$$x^2 + y^2 + z^2 + \frac{9}{2}xyz \ge \frac{1}{2}.$$

**Lời giải.** Do $x + y + z = 1$ nên

$$x^2 + y^2 + z^2 + \frac{9}{2}xyz \ge \frac{1}{2} \Leftrightarrow 1 - 2(xy + yz + xz) + \frac{9}{2}xyz \ge \frac{1}{2} \Leftrightarrow 4(xy + yz + xz) \le 9xyz + 1.$$

Theo Bài toán 2, BĐT này luôn đúng, suy ra đpcm. $\blacksquare$

---

**Bài toán 4.** *Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng*

$$x^2 + y^2 + z^2 + xyz \ge \frac{10}{27}.$$

**Lời giải.** Ta có $x^2 + y^2 + z^2 + xyz \ge \dfrac{10}{27} \Leftrightarrow 1 - 2(xy + yz + xz) + xyz \ge \dfrac{10}{27} \Leftrightarrow (2y + 2z - yz)x + 2yz \le \dfrac{17}{27}$.

Không giảm tổng quát, giả sử $x \ge y \ge z \Rightarrow \dfrac{1}{3} \le x \le 1$. Xét $f(x) = (2y + 2z - yz)x + 2yz$ trên $\left[\dfrac{1}{3}; 1\right]$ có $f(1) = 0$; $f\!\left(\dfrac{1}{3}\right) = \dfrac{17}{27}$. Khi đó $f(x) \le \max\left\{f(1); f\!\left(\dfrac{1}{3}\right)\right\} = \dfrac{17}{27}$, suy ra đpcm. Dấu bằng xảy ra khi $x = y = z = \dfrac{1}{3}$. $\blacksquare$

**Tổng quát.** *Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm giá trị nhỏ nhất của $A = x^2 + y^2 + z^2 + mxyz$.*

**Lời giải.** Áp dụng Bài toán 3, ta có $A = x^2 + y^2 + z^2 + \dfrac{9}{2}xyz + \left(m - \dfrac{9}{2}\right)xyz \ge \dfrac{1}{2} + \left(m - \dfrac{9}{2}\right)xyz$.

- Nếu $m \ge \dfrac{9}{2}$ thì $\min A = \dfrac{1}{2}$, đạt được khi $(x; y; z) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$ và các hoán vị của nó.
- Nếu $m < \dfrac{9}{2}$ thì $A \ge \dfrac{1}{2} + \left(m - \dfrac{9}{2}\right)\left(\dfrac{x + y + z}{3}\right)^3 = \dfrac{m + 9}{27}$, đạt được khi $x = y = z = \dfrac{1}{3}$. $\blacksquare$

---

### Bài tập tự luyện

1. Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng $2(xy + yz + xz) - xyz \le \dfrac{17}{27}$.
2. Cho ba số không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Chứng minh rằng $2(x^2 + y^2 + z^2) + xyz \ge 7$.
3. Cho $x, y, z \in [0; 2]$. Chứng minh rằng $2(x + y + z) - (xy + yz + xz) \le 4$.
