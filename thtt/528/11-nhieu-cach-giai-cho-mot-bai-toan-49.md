---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Bài toán 49 & Bài toán 51"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-49"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Trung – Lê Mai – Ngô Văn Thái"
issue: 528
month: 6
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/528/11-nhieu-cach-giai-cho-mot-bai-toan-49/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/528/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 49.** Giải phương trình

$$2x^2 - 14x - 5(x-4)\sqrt{x-1} + 30 = 0 \quad (1).$$

*Lời giải.* ĐK: $x \ge 1$ $(*)$.

**Cách 1.** *Đặt ẩn phụ không hoàn toàn.*

Với điều kiện $(*)$, ta có:

$$(1) \iff 3(x-1) - 5(x-4)\sqrt{x-1} + 2x^2 - 17x + 33 = 0 \quad (2).$$

Đặt $t = \sqrt{x-1}$, khi đó PT $(2)$ trở thành:

$$3t^2 - 5(x-4)t + 2x^2 - 17x + 33 = 0 \quad \left(\Delta = (x+2)^2 > 0\right)$$

$$\iff \left[\begin{aligned} \sqrt{x-1} &= x - 3 \\ \sqrt{x-1} &= \frac{2x-11}{3} \end{aligned}\right. \iff \left[\begin{aligned} x &= 5 \\ x &= 10 \end{aligned}\right. \quad (\text{thỏa mãn } (*)).$$

Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 2.** *Đặt ẩn phụ đưa về phương trình bậc bốn.*

Đặt $t = \sqrt{x-1}$ ($t \ge 0$), khi đó PT $(1)$ trở thành:

$$(t-2)(t-3)(2t^2+5t+3) = 0 \iff \left[\begin{aligned} t &= 2 \\ t &= 3 \\ 2t^2+5t+3 &= 0 \end{aligned}\right. \iff \left[\begin{aligned} t &= 2 \\ t &= 3 \end{aligned}\right. \quad (\text{do } t \ge 0).$$

- Với $t = 2$ ta có: $\sqrt{x-1} = 2 \iff x - 1 = 4 \iff x = 5$ (thỏa mãn $(*)$).
- Với $t = 3$ ta có: $\sqrt{x-1} = 3 \iff x - 1 = 9 \iff x = 10$ (thỏa mãn $(*)$).

Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 3.** *Đặt ẩn phụ đưa về phương trình đẳng cấp bậc hai.*

Ta có: $(1) \iff 2(x-4)^2 + 2(x-1) - 5(x-4)\sqrt{x-1} = 0$ $(2)$.

Đặt $\begin{cases} a = x - 4 \\ b = \sqrt{x-1} \end{cases}$ ($a \ge -3, b \ge 0$), khi đó PT $(2)$ trở thành:

$$2a^2 + 2b^2 - 5ab = 0 \iff 2a^2 - 5ab + 2b^2 = 0 \iff \left[\begin{aligned} a &= 2b \\ a &= \frac{b}{2}. \end{aligned}\right.$$

- Với $a = 2b$ ta có: $x - 4 = 2\sqrt{x-1} \iff \begin{cases} x \ge 4 \\ x^2 - 12x + 20 = 0 \end{cases} \iff \begin{cases} x \ge 4 \\ \left[\begin{aligned} x &= 10 \\ x &= 2 \end{aligned}\right. \end{cases} \iff x = 10$ (thỏa mãn $(*)$).
- Với $a = \frac{b}{2}$ ta có: $2(x-4) = \sqrt{x-1} \iff \begin{cases} x \ge 4 \\ 4x^2 - 33x + 65 = 0 \end{cases} \iff \begin{cases} x \ge 4 \\ \left[\begin{aligned} x &= 5 \\ x &= \frac{13}{4} \end{aligned}\right. \end{cases} \iff x = 5$ (thỏa mãn $(*)$).

Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 4.** *Nhân lượng liên hợp đơn khi biết trước một nghiệm $x = 5$ (Bấm máy tính Casio).*

Ta có:

$$\begin{aligned}
(1) &\iff 5(x-4)\left[\sqrt{x-1} - 2\right] = 2x^2 - 14x + 30 - 10(x-4) \\
&\iff \frac{5(x-4)(x-5)}{\sqrt{x-1}+2} = 2x^2 - 24x + 70 \\
&\iff (x-5)\left[\frac{5(x-4)}{\sqrt{x-1}+2} - 2(x-7)\right] = 0 \\
&\iff \left[\begin{aligned} x - 5 &= 0 \\ \frac{5(x-4)}{\sqrt{x-1}+2} - 2(x-7) &= 0 \end{aligned}\right. \iff \left[\begin{aligned} x &= 5 \quad (\text{thỏa mãn } (*)) \\ \frac{5(x-4)}{\sqrt{x-1}+2} &= 2(x-7) \quad (2). \end{aligned}\right.
\end{aligned}$$

Đặt $t = \sqrt{x-1}$ ($t \ge 0$), PT $(2)$ trở thành:

$$\frac{5(t^2-3)}{t+2} = 2(t^2-6) \iff (t-3)(2t^2+5t+3) = 0 \iff t = 3 \quad (\text{do } t \ge 0).$$

Với $t = 3$ ta có $\sqrt{x-1} = 3 \iff x - 1 = 9 \iff x = 10$ (thỏa mãn $(*)$). Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 5.** *Nhân lượng liên hợp đơn khi biết trước một nghiệm $x = 10$ (Bấm máy tính Casio).*

Ta có:

$$\begin{aligned}
(1) &\iff 5(x-4)\left[\sqrt{x-1} - 3\right] = 2x^2 - 14x + 30 - 15(x-4) \\
&\iff \frac{5(x-4)(x-10)}{\sqrt{x-1}+3} = 2x^2 - 29x + 90 \\
&\iff (x-10)\left[\frac{5(x-4)}{\sqrt{x-1}+3} - 2\left(x - \frac{9}{2}\right)\right] = 0 \\
&\iff \left[\begin{aligned} x &= 10 \\ \frac{5(x-4)}{\sqrt{x-1}+3} &= 2x - 9 \quad (2). \end{aligned}\right.
\end{aligned}$$

Đặt $t = \sqrt{x-1}$ ($t \ge 0$), PT $(2)$ trở thành:

$$\frac{5(t^2-3)}{t+3} = 2t^2 - 7 \iff (t-2)(2t^2+5t+3) = 0 \iff t = 2 \quad (\text{do } t \ge 0).$$

Với $t = 2$ ta có $\sqrt{x-1} = 2 \iff x - 1 = 4 \iff x = 5$ (thỏa mãn $(*)$). Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 6.** *Nhân lượng liên hợp đôi khi biết trước $2$ nghiệm $x = 5, x = 10$ (Bấm máy tính Casio).*

Ta có:

$$\begin{aligned}
(1) &\iff (x-4)\left[(x+5) - 5\sqrt{x-1}\right] + x^2 - 15x + 50 = 0 \\
&\iff \frac{(x-4)(x^2 - 15x + 50)}{(x+5) + 5\sqrt{x-1}} + x^2 - 15x + 50 = 0 \\
&\iff (x^2 - 15x + 50)\left[\frac{x-4}{(x+5) + 5\sqrt{x-1}} + 1\right] = 0 \\
&\iff \left[\begin{aligned} x^2 - 15x + 50 &= 0 \\ \frac{x-4}{x+5+5\sqrt{x-1}} + 1 &= 0 \end{aligned}\right. \iff \left[\begin{aligned} x &= 5 \\ x &= 10 \\ 5\sqrt{x-1} &= -2x - 1 \end{aligned}\right. \iff \left[\begin{aligned} x &= 5 \\ x &= 10. \end{aligned}\right.
\end{aligned}$$

Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

---

**Cách 7.** *Bình phương hai vế đưa về phương trình bậc bốn.*

Ta có: $(1) \iff 2x^2 - 14x + 30 = 5(x-4)\sqrt{x-1}$ $(2)$. Bình phương hai vế PT $(2)$ ta được PT:

$$4(x^2 - 7x + 15)^2 = 25(x-4)^2(x-1) \iff 4x^4 - 81x^3 + 541x^2 - 1440x + 1300 = 0$$

$$\iff (x-5)(x-10)(2x^2 - 21x + 26) = 0 \iff x = 5,\; x = 10,\; x = \frac{13}{4},\; x = 2.$$

Thử lại, chỉ có $x = 5$ và $x = 10$ là các nghiệm của PT đã cho.

---

**Cách 8.** *Đưa về PT tích khi biết trước hai nghiệm $x = 5, x = 10$ (Bấm máy tính Casio).*

Ta có:

$$\begin{aligned}
(1) &\iff 2(x-4)^2 + 2(\sqrt{x-1})^2 - 5(x-4)\sqrt{x-1} = 0 \\
&\iff \left[2(x-4)^2 - (x-4)\sqrt{x-1}\right] + \left[2(\sqrt{x-1})^2 - 4(x-4)\sqrt{x-1}\right] = 0 \\
&\iff (x-4)\left[2(x-4) - \sqrt{x-1}\right] + 2\sqrt{x-1}\left[\sqrt{x-1} - 2(x-4)\right] = 0 \\
&\iff \left[2(x-4) - \sqrt{x-1}\right]\left[x - 4 - 2\sqrt{x-1}\right] = 0 \\
&\iff \left[\begin{aligned} 2(x-4) - \sqrt{x-1} &= 0 \\ x - 4 - 2\sqrt{x-1} &= 0 \end{aligned}\right. \iff \left[\begin{aligned} x &= 5 \\ x &= 10. \end{aligned}\right.
\end{aligned}$$

Vậy tập nghiệm của PT đã cho là $S = \{5; 10\}$.

*NGUYỄN ĐỨC TRUNG (GV THPT Núi Thành, Núi Thành, Quảng Nam)*

**Nhận xét.** Hai bạn *Trương Quang An* (Quảng Ngãi), *Phạm Duy Tùng* (TP. Hồ Chí Minh) cũng đưa ra một số lời giải tương tự như những cách của bạn Nguyễn Đức Trung, người giới thiệu đề toán. Xin hoan nghênh các bạn.

*LÊ MAI (Hà Nội)*

---

Mời các bạn gửi lời giải **BÀI TOÁN 51** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.7.2021.

**BÀI TOÁN 51.** Cho bốn số thực dương $a, b, c, d$. Chứng minh rằng

$$\frac{a}{b+c} + \frac{b}{c+d} + \frac{c}{d+a} + \frac{d}{a+b} \ge 2.$$

*NGÔ VĂN THÁI (Tổ 9, phường Hoàng Diệu, TP. Thái Bình)*
