---
layout: thtt_article
title: "Tiếp cận một số bài toán đại số, giải tích theo hướng hình học"
slug: "tiep-can-mot-so-bai-toan-dai-so-giai-tich-theo-huong-hinh-hoc"
section: "Phương pháp giải toán"
author: "Nguyễn Thanh Hải (GV THPT Bắc Sơn, Thanh Hóa)"
issue: 564
month: 6
year: 2024
magazine_pages: "31–36"
pages: [33, 34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/564/tiep-can-mot-so-bai-toan-dai-so-giai-tich-theo-huong-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trong phạm vi bài viết này, chúng tôi xin giới thiệu tới bạn đọc cách giải một số bài toán Đại số – Giải tích theo hướng hình học, cụ thể bài viết sử dụng các kiến thức liên quan tới đường thẳng, đường tròn trong mặt phẳng tọa độ Descartes để nhìn nhận bài toán một cách trực quan, mạch lạc. Hy vọng qua bài viết, chúng ta có thể ít nhiều trang bị thêm cho mình những kinh nghiệm để giải các bài toán tương tự.

---

### Thí dụ 1

Tìm tất cả các giá trị thực của tham số $m$ sao cho phương trình

$$\sqrt{m + x} + \sqrt{m - x} = m$$

có nghiệm.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ thí dụ 1">
  <figcaption>Hình vẽ Thí dụ 1.</figcaption>
</figure>

- Xét $m < 0$: Phương trình vô nghiệm.
- Xét $m = 0$: Phương trình thành $\sqrt{x} + \sqrt{-x} = 0 \Leftrightarrow x = 0$.
- Xét $m > 0$: Đặt

$$\begin{cases} \sqrt{m + x} = X \ge 0 \\ \sqrt{m - x} = Y \ge 0 \end{cases} \Rightarrow \begin{cases} m + x = X^2 \\ m - x = Y^2 \end{cases} \Rightarrow X^2 + Y^2 = 2m.$$

Từ phương trình đã cho ta có $X + Y = m$. Xem $X + Y = m$ là phương trình đường thẳng $\Delta$, $X^2 + Y^2 = 2m$ là phương trình đường tròn $(C)$ trong mặt phẳng tọa độ $OXY$. Giả sử đường tròn $(C)$ cắt chiều dương của các trục $OX, OY$ lần lượt tại $A, B$. Kẻ $OK \perp AB$ ($K \in AB$), gọi $H$ là giao điểm của $OK$ với cung $\widehat{AB}$ (hình vẽ).

Tính được:

$$d(O; \Delta) = \frac{m}{\sqrt{2}}, \qquad OH = \sqrt{2m}, \qquad OK = \sqrt{m}.$$

Phương trình có nghiệm khi và chỉ khi $\Delta$ có điểm chung với cung $\widehat{AB}$. Dẫn đến:

$$OK \le d(O; \Delta) \le OH \Leftrightarrow \sqrt{m} \le \frac{m}{\sqrt{2}} \le \sqrt{2m} \Leftrightarrow 2 \le m \le 4.$$

Vậy để phương trình có nghiệm thì $2 \le m \le 4$ hoặc $m = 0$.

---

### Thí dụ 2

Tìm tất cả các giá trị thực của tham số $m$ sao cho phương trình

$$4\sqrt{-x^2 + 6x - 5} = m - 3x$$

có nghiệm duy nhất.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ thí dụ 2">
  <figcaption>Hình vẽ Thí dụ 2.</figcaption>
</figure>

Đặt $y = \sqrt{-x^2 + 6x - 5} \Rightarrow y^2 = -x^2 + 6x - 5 \Leftrightarrow (x - 3)^2 + y^2 = 4$ ($y \ge 0$).

Phương trình đã cho trở thành $3x + 4y - m = 0$. Phương trình đã cho có nghiệm duy nhất khi và chỉ khi đường thẳng $d : 3x + 4y - m = 0$ và nửa đường tròn $(C) : (x - 3)^2 + y^2 = 4$ ($y \ge 0$) có duy nhất một điểm chung trong mặt phẳng tọa độ $Oxy$.

Suy ra đường thẳng $d$ nằm giữa hai đường thẳng $a$ và $b$ ($d$ có thể trùng $a$, không trùng $b$) hoặc $d$ trùng với đường thẳng $c$, trong đó:

- Đường thẳng $a : 3x + 4y - m = 0$ đi qua điểm $(1; 0)$ nên tìm được $m_a = 3$.
- Đường thẳng $b : 3x + 4y - m = 0$ đi qua điểm $(5; 0)$ nên tìm được $m_b = 15$.
- Đường thẳng $c : 3x + 4y - m = 0$ tiếp xúc với nửa đường tròn nên tìm được $m_c = 19$.

Vậy $3 \le m < 15$ hoặc $m = 19$ thỏa mãn yêu cầu bài toán.

---

### Thí dụ 3

Tìm tất cả các giá trị thực của tham số $m$ sao cho phương trình

$$2\sin x + (m - 1)\cos x + m = 0$$

có nghiệm $x \in \left[0; \frac{\pi}{2}\right]$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ thí dụ 3">
  <figcaption>Hình vẽ Thí dụ 3.</figcaption>
</figure>

Đặt $X = \sin x$, $Y = \cos x$. Do $x \in \left[0; \frac{\pi}{2}\right] \Rightarrow X, Y \ge 0$ và $X^2 + Y^2 = 1$ $(C)$.

Phương trình đã cho trở thành:

$$2X + (m - 1)Y + m = 0 \quad (d).$$

Xét trong mặt phẳng tọa độ $OXY$, ta có đường thẳng $d$ và một phần tư đường tròn $(C)$ nằm ở góc phần tư thứ nhất. Nhận thấy $d$ đi qua điểm cố định $\left(-\frac{1}{2}; -1\right)$ và $d$ phải nằm giữa hai đường thẳng $a$ và $b$ ($d$ có thể trùng với $a$ hoặc $b$).

- Đường thẳng $b : 2X + (m - 1)Y + m = 0$ đi qua điểm $(0; 1)$ nên tìm được $m_b = \frac{1}{2}$.
- Đường thẳng $a : 2X + (m - 1)Y + m = 0$ đi qua điểm $(1; 0)$ nên tìm được $m_a = -2$.

Vậy $-2 \le m \le \frac{1}{2}$ thỏa mãn yêu cầu bài toán.

---

### Thí dụ 4

Tìm tất cả các giá trị thực của tham số $m$ sao cho hệ bất phương trình

$$\begin{cases} 0 < x + y \le 1 \\ x + y + \sqrt{2xy + m} \ge 1 \end{cases}$$

có nghiệm duy nhất.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ thí dụ 4">
  <figcaption>Hình vẽ Thí dụ 4.</figcaption>
</figure>

Ta có:

$$\text{HPT} \Leftrightarrow \begin{cases} 0 < x + y \le 1 \\ \sqrt{2xy + m} \ge 1 - (x + y) \end{cases} \Leftrightarrow \begin{cases} 0 < x + y \le 1 & (1) \\ (x - 1)^2 + (y - 1)^2 \le m + 1 & (2) \end{cases}$$

Miền nghiệm của $(1)$ là phần nằm giữa hai đường thẳng $a : y = -x$; $b : y = -x + 1$, lấy cả đường thẳng $b$ và không lấy đường thẳng $a$.

- Nếu $m \le -1$ thì hệ vô nghiệm.
- Nếu $m > -1$ thì miền nghiệm của $(2)$ là hình tròn $(C)$ có tâm $I(1; 1)$, bán kính $R = \sqrt{m + 1}$ (kể cả biên).

Hệ đã cho có nghiệm duy nhất khi hai miền nghiệm có điểm chung duy nhất, dẫn đến $b$ và $(C)$ tiếp xúc với nhau. Suy ra:

$$d(I; b) = R \Leftrightarrow \sqrt{m + 1} = \frac{\sqrt{2}}{2} \Leftrightarrow m = -\frac{1}{2}.$$

Vậy $m = -\frac{1}{2}$ thỏa mãn yêu cầu bài toán.

---

### Thí dụ 5

Xét các số thực $a, b, c, d$ thỏa mãn $a^2 + b^2 - 2a - 4b + 4 = 0$ và $2c - d = 3$. Tìm giá trị nhỏ nhất của biểu thức

$$T = \sqrt{(a - c)^2 + (b - d)^2} + \sqrt{(c + 2)^2 + (d + 2)^2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ thí dụ 5">
  <figcaption>Hình vẽ Thí dụ 5.</figcaption>
</figure>

Xét trong mặt phẳng tọa độ $Oxy$, ta xem điểm $B(a; b)$ thuộc đường tròn $(C) : x^2 + y^2 - 2x - 4y + 4 = 0$ có tâm $I(1; 2)$, bán kính $R = 1$ và điểm $M(c; d)$ thuộc đường thẳng $d : 2x - y - 3 = 0$. Gọi $A(-2; -2)$ thì $T = MA + MB$.

Nhận thấy điểm $A$ và đường tròn $(C)$ nằm cùng phía so với đường thẳng $d$. Lấy đối xứng $A$ qua $d$ được điểm $A'(2; -4)$, suy ra với $M \in d$ ta luôn có $MA = MA'$. Dẫn đến:

$$T = MA + MB = MA' + MB \ge MA' + MI - R \ge A'I - 1 = \sqrt{37} - 1.$$

Dấu bằng xảy ra khi $A', M, B, I$ thẳng hàng. Vậy $\min T = \sqrt{37} - 1$.

---

### Thí dụ 6 *(THPT 2020)*

Xét tất cả các số thực $x, y$ thỏa mãn $2^{x^2 + y^2 + 1} \le (x^2 + y^2 - 2x + 2)4^x$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{8x + 4}{2x - y + 1}.$$

**Lời giải.** Từ giả thiết, chia hai vế cho $4^x$ và biến đổi ta được:

$$2^{x^2 + y^2 + 1} \le (x^2 + y^2 - 2x + 2)4^x \Leftrightarrow 2^{(x - 1)^2 + y^2} - \left[(x - 1)^2 + y^2\right] - 1 \le 0.$$

Đặt $t = (x - 1)^2 + y^2$, ta có:

$$2^t - t - 1 \le 0 \Leftrightarrow 0 \le t \le 1 \Rightarrow (x - 1)^2 + y^2 \le 1. \tag{1}$$

Từ $P = \frac{8x + 4}{2x - y + 1} \Rightarrow (2P - 8)x - Py + P - 4 = 0$ $(2)$.

Trong mặt phẳng tọa độ $Oxy$, miền nghiệm của $(1)$ là hình tròn $(C)$ tâm $I(1; 0)$, bán kính $R = 1$ kể cả biên. Xem $(2)$ là phương trình đường thẳng $\Delta : (2P - 8)x - Py + (P - 4) = 0$.

Điều kiện để đường thẳng và hình tròn có điểm chung là:

$$d(I; \Delta) \le R \Leftrightarrow \frac{\lvert 2P - 8 + P - 4 \rvert}{\sqrt{(2P - 8)^2 + P^2}} \le 1 \Leftrightarrow \lvert 3P - 12 \rvert \le \sqrt{(2P - 8)^2 + P^2} \Leftrightarrow 5 - \sqrt{5} \le P \le 5 + \sqrt{5}.$$

Vậy $\max P = 5 + \sqrt{5}$.

---

### Thí dụ 7 *(THPT 2022)*

Xét tất cả các số thực $x, y$ sao cho $a^{4x - \log_5 a^2} \le 25^{40 - y^2}$ với mọi số thực dương $a$. Tìm giá trị lớn nhất của biểu thức

$$P = x^2 + y^2 + x - 3y.$$

**Lời giải.** Ta có:

$$a^{4x - \log_5 a^2} \le 25^{40 - y^2} \Leftrightarrow (4x - \log_5 a^2)\log_5 a \le 2(40 - y^2) \Leftrightarrow \log_5^2 a - 2x\log_5 a + 40 - y^2 \ge 0.$$

Đặt $t = \log_5 a$, ta có $t^2 - 2xt + 40 - y^2 \ge 0$ nghiệm đúng với mọi $t \in \mathbb{R}$, suy ra $\Delta' \le 0 \Leftrightarrow x^2 + y^2 \le 40$ $(C)$.

Từ $P = x^2 + y^2 + x - 3y$ suy ra:

$$\left(x + \frac{1}{2}\right)^2 + \left(y - \frac{3}{2}\right)^2 = P + \frac{5}{2} \quad (C').$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-6.svg' | relative_url }}" alt="Hình vẽ thí dụ 7">
  <figcaption>Hình vẽ Thí dụ 7.</figcaption>
</figure>

- Xét $P = -\frac{5}{2} \Rightarrow x = -\frac{1}{2}, y = \frac{3}{2}$.
- Xét $P > -\frac{5}{2}$: trong mặt phẳng tọa độ $Oxy$ thì $(C')$ là phương trình đường tròn tâm $I\left(-\frac{1}{2}; \frac{3}{2}\right)$, bán kính $R' = \sqrt{P + \frac{5}{2}}$.

Để hình tròn $(C)$ và đường tròn $(C')$ có điểm chung thì:

$$R' \le R + OI \Leftrightarrow \sqrt{P + \frac{5}{2}} \le \sqrt{40} + \sqrt{\frac{5}{2}} \Leftrightarrow P \le 60.$$

Vậy $\max P = 60$.

---

### Thí dụ 8

Tìm tất cả các giá trị thực của tham số $m$ để tồn tại duy nhất cặp $(x; y)$ thỏa mãn đồng thời

$$\log_3\left(x^2 + y^2 + \sqrt{x^2 + y^2} + 1\right)^2 + 2(x^2 + y^2) \le \log_3(x^2 + y^2) + 4\sqrt{x^2 + y^2}$$

và $x^2 + y^2 - 4x + 4 - m = 0$.

**Lời giải.** Đặt $t = \sqrt{x^2 + y^2}$ ($t > 0$) và biến đổi ta được:

$$2\log_3(t^2 + t + 1) + 2t^2 \le 2\log_3 t + 4t \Leftrightarrow \log_3(t^2 + t + 1) - \log_3 t \le 2t - t^2$$

$$\Leftrightarrow \log_3\left(t + \frac{1}{t} + 1\right) \le 1 - (t - 1)^2. \tag{*}$$

Ta có $\text{VP}(*) = 1 - (t - 1)^2 \le 1$. Lại có $t + \frac{1}{t} + 1 \ge 2\sqrt{t \cdot \frac{1}{t}} + 1 = 3 \Rightarrow \text{VT}(*) = \log_3\left(t + \frac{1}{t} + 1\right) \ge 1$. Do đó:

$$(*) \Leftrightarrow t = 1 \Rightarrow x^2 + y^2 = 1. \tag{1}$$

Ta có $x^2 + y^2 - 4x + 4 - m = 0 \Leftrightarrow (x - 2)^2 + y^2 = m$ $(2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-7.svg' | relative_url }}" alt="Hình vẽ thí dụ 8">
  <figcaption>Hình vẽ Thí dụ 8.</figcaption>
</figure>

- Khi $m \le 0$ suy ra không tồn tại cặp $(x; y)$ nào thỏa mãn bài toán.
- Khi $m > 0$, xét trong mặt phẳng tọa độ $Oxy$, ta có $(1)$ là phương trình đường tròn tâm $O(0; 0)$, bán kính $R = 1$; $(2)$ là phương trình đường tròn tâm $I(2; 0)$, bán kính $R' = \sqrt{m}$.

Bài toán trở thành tìm điều kiện để hai đường tròn tiếp xúc với nhau:

- Hai đường tròn tiếp xúc ngoài khi $OI = R + R' \Leftrightarrow 2 = 1 + \sqrt{m} \Leftrightarrow m = 1$.
- Hai đường tròn tiếp xúc trong khi $OI = R' - R \Leftrightarrow 2 = \sqrt{m} - 1 \Leftrightarrow m = 9$.

Vậy $m = 1$ hoặc $m = 9$.

---

### Thí dụ 9

Xét tất cả các số thực $x$ và $y$ thỏa mãn

$$\log_{\sqrt{3}}\frac{x + y}{x^2 + y^2 + xy + 2} = x(x - 3) + y(y - 3) + xy.$$

Tìm giá trị lớn nhất của biểu thức $P = \frac{4x + 5y - 3}{x + 2y + 1}$.

**Lời giải.** Điều kiện: $\frac{x + y}{x^2 + y^2 + xy + 2} > 0 \Leftrightarrow x + y > 0$. Ta có:

$$\log_{\sqrt{3}}\frac{x + y}{x^2 + y^2 + xy + 2} = x(x - 3) + y(y - 3) + xy$$

$$\Leftrightarrow 2\log_3(x + y) + 3x + 3y = 2\log_3(x^2 + y^2 + xy + 2) + x^2 + y^2 + xy$$

$$\Leftrightarrow 2\log_3(3x + 3y) + 3x + 3y = 2\log_3(x^2 + y^2 + xy + 2) + x^2 + y^2 + xy + 2. \tag{1}$$

Xét hàm số $f(t) = 2\log_3 t + t$ với $t > 0$ có $f'(t) = \frac{2}{t\ln 3} + 1 > 0, \forall t > 0$; dẫn đến hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó:

$$(1) \Leftrightarrow f(3x + 3y) = f(x^2 + y^2 + xy + 2) \Leftrightarrow 3x + 3y = x^2 + y^2 + xy + 2. \tag{2}$$

Ta có:

$$(2) \Leftrightarrow \left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4} - 3\left(x + \frac{y}{2}\right) - \frac{3y}{2} + 2 = 0 \Leftrightarrow \left(x + \frac{y}{2} - \frac{3}{2}\right)^2 + \left(\frac{y\sqrt{3}}{2} - \frac{\sqrt{3}}{2}\right)^2 = 1. \tag{*}$$

Đặt

$$\begin{cases} a = x + \frac{y}{2} - \frac{3}{2} \\ b = \frac{y\sqrt{3}}{2} - \frac{\sqrt{3}}{2} \end{cases} \Leftrightarrow \begin{cases} x = a - \frac{b}{\sqrt{3}} + 1 \\ y = \frac{2b}{\sqrt{3}} + 1. \end{cases} \tag{**}$$

Khi đó $(*)$ trở thành $a^2 + b^2 = 1$ $(C)$. Từ $P = \frac{4x + 5y - 3}{x + 2y + 1} \Leftrightarrow P(x + 2y + 1) = 4x + 5y - 3$, thay $(**)$ vào ta được:

$$(P - 4)a + \sqrt{3}(P - 2)b + 4P - 6 = 0 \quad (\Delta).$$

Trong mặt phẳng tọa độ $Oab$, ta được đường thẳng $\Delta$ và đường tròn $(C)$ có tâm $O(0; 0)$, bán kính $R = 1$. Điều kiện để $\Delta$ và $(C)$ có điểm chung là:

$$d(O; \Delta) \le R \Leftrightarrow -12P^2 + 28P - 8 \ge 0 \Leftrightarrow \frac{1}{3} \le P \le 2.$$

Vậy $\max P = 2$, đạt được khi $x = 2, y = 1$ (ứng với $a = 1, b = 0$).

---

### Thí dụ 10

Xét các số phức $z$ thỏa mãn $\lvert z - 3 - 2i \rvert = 2$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \lvert z + 1 - 2i \rvert + 2\lvert z - 2 - 5i \rvert.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-8.svg' | relative_url }}" alt="Hình vẽ thí dụ 10">
  <figcaption>Hình vẽ Thí dụ 10.</figcaption>
</figure>

Gọi $M$ là điểm biểu diễn cho số phức $z$ trong mặt phẳng tọa độ $Oxy$. Từ giả thiết $\lvert z - 3 - 2i \rvert = 2$ suy ra $M$ thuộc đường tròn $(C)$ tâm $I(3; 2)$, bán kính $R = 2$; $P = \lvert z + 1 - 2i \rvert + 2\lvert z - 2 - 5i \rvert = MA + 2MB$ với $A(-1; 2)$, $B(2; 5)$.

Nhận thấy $IM = \frac{1}{2}IA = 2$ nên lấy điểm $K$ thuộc đoạn $IA$ sao cho $IK = \frac{1}{2}IM$, từ đó tìm được tọa độ $K(2; 2)$. Vì $\frac{IK}{IM} = \frac{IM}{IA} = \frac{1}{2}$ nên $\triangle IAM \sim \triangle IMK \Rightarrow \frac{AM}{MK} = \frac{IM}{IK} = 2 \Rightarrow AM = 2MK$.

Dẫn đến:

$$P = MA + 2MB = 2(MK + MB) \ge 2BK = 6.$$

Vậy $\min P = 6$ khi $B, M, K$ thẳng hàng.

---

### Thí dụ 11

Biết hai số phức $z, w$ thỏa mãn $\lvert z - 1 - 2i \rvert = 1$, $\lvert w - i \rvert = \lvert w + 2 + i \rvert$ và $\frac{z - w}{2 + i}$ là số thuần ảo. Tìm giá trị lớn nhất và nhỏ nhất của $\lvert z - w \rvert$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-9.svg' | relative_url }}" alt="Hình vẽ thí dụ 11">
  <figcaption>Hình vẽ Thí dụ 11.</figcaption>
</figure>

Gọi $M, N$ lần lượt là điểm biểu diễn cho số phức $z$ và $w$, suy ra $M$ thuộc đường tròn $(C)$ có tâm $I(1; 2)$, bán kính $R = 1$; $N$ thuộc đường thẳng $d : x + y + 1 = 0$.

Từ $\frac{z - w}{2 + i}$ là số thuần ảo, suy ra tồn tại số $k \in \mathbb{R}$ để $\frac{z - w}{2 + i} = ki \Rightarrow z - w = k(-1 + 2i)$. Dẫn đến $\overrightarrow{MN}$ cùng phương với $\vec{u} = (-1; 2)$.

Gọi $\alpha$ là góc tạo bởi vectơ $\vec{u} = (-1; 2)$ và vectơ chỉ phương $\vec{u}_d = (-1; 1)$ của đường thẳng $d$, ta tìm được $\sin\alpha = \frac{1}{\sqrt{10}}$. Gọi $H$ là hình chiếu vuông góc của $M$ trên $d$, khi đó $MN = \frac{MH}{\sin\alpha} = \sqrt{10}\,MH$.

Suy ra:

$$\max \lvert z - w \rvert = \max MN = \sqrt{10}\max MH = \sqrt{10}\left[d(I; d) + R\right] = 4\sqrt{5} + \sqrt{10};$$

$$\min \lvert z - w \rvert = \min MN = \sqrt{10}\min MH = \sqrt{10}\left[d(I; d) - R\right] = 4\sqrt{5} - \sqrt{10}.$$

---

### Thí dụ 12

Biết hai số phức phân biệt $z, w$ thỏa mãn $\lvert z \rvert = \lvert w \rvert = 2$ và $(z - 1 - i)(\overline{w} - 1 + i)$ là số thực. Tìm giá trị lớn nhất và nhỏ nhất của $\lvert z - w \rvert$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-07-10.svg' | relative_url }}" alt="Hình vẽ thí dụ 12">
  <figcaption>Hình vẽ Thí dụ 12.</figcaption>
</figure>

Gọi $M, N$ lần lượt là điểm biểu diễn cho số phức $z$ và $w$; suy ra $M, N$ cùng thuộc đường tròn $(C)$ có tâm $O(0; 0)$, bán kính $R = 2$.

Do $(z - 1 - i)(\overline{w} - 1 + i) \in \mathbb{R} \Rightarrow \frac{z - 1 - i}{w - 1 - i} \in \mathbb{R}$, nên tồn tại số $k \in \mathbb{R}$ để $z - 1 - i = k(w - 1 - i)$ $(*)$.

Gọi $H(1; 1)$, từ $(*)$ suy ra $\overrightarrow{MH}$ và $\overrightarrow{NH}$ cùng phương, nên ba điểm $M, H, N$ thẳng hàng. Suy ra:

- $\max \lvert z - w \rvert = \max MN = AB = 4$ (khi đó $MN$ là đường kính của đường tròn $(C)$).
- $\min \lvert z - w \rvert = \min MN = CD = 2\sqrt{R^2 - OH^2} = 2\sqrt{2}$ (khi đó $MN \perp OH$).

---

## Bài tập vận dụng

**Bài 1.** Tìm tất cả các giá trị thực của tham số $m$ sao cho phương trình $\sqrt{4m + 4x} + \sqrt{m - x} - 1 = m$ có nghiệm duy nhất.

**Bài 2.** Tìm tất cả các giá trị thực của tham số $m$ sao cho phương trình

$$(m - 2)\sqrt{x + 3} + (2m - 1)\sqrt{1 - x} + m - 1 = 0$$

có nghiệm.

**Bài 3.** Xét tất cả các số thực $a, b$ thỏa mãn $a^2 + b^2 - 2a - 6b + 9 \le 0$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $T = a^2 + b^2 + 4a - 2b$.

**Bài 4.** Xét tất cả các số thực $a, b$ thỏa mãn $a^2 + 5b^2 + 4ab + 2a - 4 = 0$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $T = \frac{2a - b + 1}{a + b - 2}$.

**Bài 5.** Xét tất cả các số thực không âm $x$ và $y$ thỏa mãn $2x + y\cdot 4^{x + y - 1} \ge 3$. Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 + 6x + 4y$.

**Bài 6.** Xét tất cả các số thực $x, y$ thỏa mãn $\log_{x^2 + 2y^2}(2x + y) \ge 1$. Tìm giá trị lớn nhất của biểu thức $T = 2x + y$.

**Bài 7.** Tìm tập $S$ tất cả các giá trị thực của tham số $m$ để tồn tại duy nhất cặp số $(x; y)$ thỏa mãn

$$\log_{x^2 + y^2 + 2}(4x + 4y - 6 + m^2) \ge 1 \quad \text{và} \quad x^2 + y^2 + 2x - 4y + 1 = 0.$$

**Bài 8.** Xét tất cả các số thực $x, y$ sao cho $8^{9 - y^2} \ge a^{6x - \log_2 a^3}$ với mọi số thực dương $a$. Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 - 6x - 8y$.

**Bài 9.** Xét tất cả các số thực không âm $x$ và $y$ thỏa mãn $2x + y\log_2(x + y + 1) \ge 6$. Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 + 2x + 8y$.

**Bài 10.** Xét các số phức $z$ thỏa mãn $\lvert z - 1 + 2i \rvert = 2\sqrt{2}$. Tìm giá trị nhỏ nhất của biểu thức $T = \lvert z - 5 + 6i \rvert + 2\lvert z + 4 + 5i \rvert$.

**Bài 11.** Xét các số phức $z$ thỏa mãn $3\lvert z + \overline{z} \rvert + 2\lvert z - \overline{z} \rvert \le 12$. Tìm giá trị lớn nhất, nhỏ nhất của $\lvert z - 4 + 3i \rvert$.

**Bài 12.** Giả sử $z_1, z_2$ là hai trong các số phức thỏa mãn $(z - 6)(8 + \overline{z}i)$ là số thực. Biết rằng $\lvert z_1 - z_2 \rvert = 4$. Tìm giá trị nhỏ nhất của $\lvert z_1 + 3z_2 \rvert$.
