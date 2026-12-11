---
layout: thtt_article
title: "Suy nghĩ sâu thêm về phương trình đẳng cấp đối với cos x và sin x"
slug: "08-suy-nghi-sau-them-ve-phuong-trinh-dang-cap-doi-voi-cosx-va-sinx"
section: "Diễn đàn dạy học toán"
author: "Lê Quốc Hán (GV khoa Toán, Đại học Vinh, Nghệ An)"
issue: 409
month: "07"
year: 2011
magazine_pages: "14–15, 30"
pages: "14–15, 30"
lang: vi
permalink: /thtt/409/08-suy-nghi-sau-them-ve-phuong-trinh-dang-cap-doi-voi-cosx-va-sinx/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Sách giáo khoa Toán bậc THPT đã trình bày cách giải một số phương trình đẳng cấp đối với $\cos x$ và $\sin x$ qua các thí dụ bằng số và khá đơn giản. Trong bài viết này chúng tôi xin trình bày những suy nghĩ xung quanh lớp phương trình lượng giác đó thông qua việc xét các dạng tổng quát hoặc những thí dụ tương đối phức tạp.

### 1. Phương trình $a\cos x + b\sin x = c \quad (a^2 + b^2 \ne 0) \quad (*)$

Biến đổi PT $(*)$ về dạng $\sqrt{a^2 + b^2}\cos(x - \varphi) = c$ với $\cos\varphi = \dfrac{a}{\sqrt{a^2 + b^2}}$, $\sin\varphi = \dfrac{b}{\sqrt{a^2 + b^2}}$, $0 \le \varphi < 2\pi$.

- Nếu $c^2 > a^2 + b^2$ thì PT $(*)$ vô nghiệm.
- Nếu $c^2 \le a^2 + b^2$: Chọn được $\alpha$ sao cho $\cos\alpha = \dfrac{c}{\sqrt{a^2 + b^2}}$, $0 \le \alpha \le \pi$.

Dẫn đến $\cos(x - \varphi) = \cos\alpha \Leftrightarrow \left[\begin{aligned} x_1 &= \varphi + \alpha + k\cdot 2\pi \\ x_2 &= \varphi - \alpha + l\cdot 2\pi \end{aligned}\right. \; (k, l \in \mathbb{Z})$.

Từ đó

$$\cos(x_1 + x_2) = \cos 2\varphi = 2\cos^2\varphi - 1 = \frac{2a^2}{a^2 + b^2} - 1 = \frac{a^2 - b^2}{a^2 + b^2}$$

và

$$\cos(x_1 - x_2) = \cos 2\alpha = 2\cos^2\alpha - 1 = \frac{2c^2}{a^2 + b^2} - 1.$$

Suy ra $\cos^2\dfrac{x_1 - x_2}{2} = \dfrac{c^2}{a^2 + b^2}$.

Hơn nữa, $y = a\cos x + b\sin x + c = \sqrt{a^2 + b^2}\cos(x - \varphi) + c$. Chú ý rằng $-1 \le \cos(x - \varphi) \le 1$ nên

$$-\sqrt{a^2 + b^2} + c \le y \le \sqrt{a^2 + b^2} + c.$$

**Kết quả 1.** *Điều kiện để phương trình $(*)$ có nghiệm là $a^2 + b^2 \ge c^2$. Giả sử $x_1, x_2$ (với $x_1 - x_2 \ne 2k\pi, k \in \mathbb{Z}$) là hai nghiệm của PT $(*)$, thì*

$$\cos(x_1 + x_2) = \frac{a^2 - b^2}{a^2 + b^2} \quad \text{và} \quad \cos^2\frac{x_1 - x_2}{2} = \frac{c^2}{a^2 + b^2}.$$

**Kết quả 2.** *Cho hàm số $y = a\cos x + b\sin x + c$ với $a^2 + b^2 \ne 0$. Khi đó*

$$y_{\min} = -\sqrt{a^2 + b^2} + c, \quad y_{\max} = \sqrt{a^2 + b^2} + c.$$

**Thí dụ 1.** *Giả sử hàm số $f(x) = a\cos x + b\sin x$ triệt tiêu tại $x_1, x_2$ sao cho $x_1 - x_2 \ne k\pi$ với mọi $k \in \mathbb{Z}$. Chứng minh rằng $f(x) \equiv 0$.* *(Tuyển sinh Đại học năm 1970).*

**Lời giải.** Giả sử $a^2 + b^2 \ne 0$. Khi đó theo Kết quả 1, có $\cos^2\dfrac{x_1 - x_2}{2} = 0$ nên $\dfrac{x_1 - x_2}{2} = \dfrac{\pi}{2} + k\pi$ hay $x_1 - x_2 = (1 + 2k)\pi$ với $1 + 2k \in \mathbb{Z}$: trái giả thiết. Do đó $a^2 + b^2 = 0$ hay $a = b = 0$. Từ đó $f(x) = 0$ với mọi $x$ hay $f(x) \equiv 0$. $\square$

**Thí dụ 2.** *Chứng minh rằng với mọi số thực $x$ luôn có*

$$\left|\frac{\cos x + a\sin x + 1}{\cos x + 2}\right| \le \frac{1 + \sqrt{1 + 3a^2}}{3}.$$

**Lời giải.** Miền giá trị của hàm số $y = \dfrac{\cos x + a\sin x + 1}{\cos x + 2}$ là tập hợp tất cả các giá trị của $y$ để phương trình (ẩn $x$) $\dfrac{\cos x + a\sin x + 1}{\cos x + 2} = y$ $(1)$ có nghiệm.

Vì $\cos x + 2 \ne 0$ với mọi $x$ nên PT $(1)$ có nghiệm tương đương với $\cos x + a\sin x + 1 = y\cos x + 2y$ hay $(1 - y)\cos x + a\sin x = 2y - 1$ $(2)$ có nghiệm. Theo Kết quả 1, điều kiện để PT $(2)$ có nghiệm là $(2y - 1)^2 \le (1 - y)^2 + a^2$ hay $3y^2 - 2y - a^2 \le 0$.

Do đó $\dfrac{1 - \sqrt{1 + 3a^2}}{3} \le y \le \dfrac{1 + \sqrt{1 + 3a^2}}{3}$. Từ đó $|y| \le \dfrac{1 + \sqrt{1 + 3a^2}}{3}$. $\square$

### 2. Phương trình $a\cos^2 x + b\cos x \sin x + c\sin^2 x = d \quad ((a - c)^2 + b^2 \ne 0) \quad (**)$

Sử dụng công thức hạ bậc đưa PT $(**)$ về dạng

$$(a - c)\cos 2x + b\sin 2x = 2d - (a + c),$$

và

$$a\cos^2 x + b\cos x\sin x + c\sin^2 x + d = \frac{a - c}{2}\cos 2x + \frac{b}{2}\sin 2x + \left(\frac{a + c}{2} + d\right).$$

Áp dụng các Kết quả 1 và 2, ta có:

**Kết quả 3.** *Điều kiện để PT $(**)$ có nghiệm là $(a - c)^2 + b^2 \ge (2d - (a + c))^2$. Gọi $x_1, x_2$ (với $x_1 - x_2 \ne k\pi, k \in \mathbb{Z}$) là hai nghiệm của PT $(**)$, thì*

$$\cos(2x_1 + 2x_2) = \frac{(a - c)^2 - b^2}{(a - c)^2 + b^2} \quad \text{và} \quad \cos^2(x_1 - x_2) = \frac{(2d - (a + c))^2}{(a - c)^2 + b^2}.$$

**Kết quả 4.** *Cho hàm số $y = a\cos^2 x + b\cos x\sin x + c\sin^2 x + d$ (với $(a - c)^2 + b^2 \ne 0$). Khi đó*

$$y_{\min} = -\sqrt{A^2 + B^2} + C, \quad y_{\max} = \sqrt{A^2 + B^2} + C$$

*với $A = \dfrac{a - c}{2}$; $B = \dfrac{b}{2}$; $C = \dfrac{a + c}{2} + d$.*

**Thí dụ 3.** *Cho phương trình $x^2 - (3\sin\alpha - \cos\alpha)x - 4 - 4\cos 2\alpha = 0$.*
*a) Chứng minh phương trình có nghiệm với mọi $\alpha$.*
*b) Gọi $x_1$ và $x_2$ là hai nghiệm của phương trình. Tìm giá trị lớn nhất và nhỏ nhất của $x_1^2 + x_2^2$ khi $\alpha$ thay đổi.*

**Lời giải.** a) Vì $ac = -4 - 4\cos 2\alpha = -8\cos^2\alpha \le 0$ với mọi $\alpha$ *(bản in ghi nhầm là $4.2\cos^2\alpha \le 0$)* nên phương trình luôn có hai nghiệm (khác dấu) với mọi $\alpha$.

b) Theo định lí Viète ta có

$$y = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1x_2 = (3\sin\alpha - \cos\alpha)^2 + 8 + 8\cos 2\alpha = 4\cos 2\alpha - 3\sin 2\alpha + 13.$$

Theo Kết quả 4, ta có $y_{\min} = -\sqrt{4^2 + 3^2} + 13 = 8$; $y_{\max} = \sqrt{4^2 + 3^2} + 13 = 18$. $\square$

### 3. Phương trình $a_0\cos^n x + a_1\cos^{n-1}x\sin x + \dots + a_{n-1}\cos x\sin^{n-1}x + a_n\sin^n x = b \quad (***)$

**Trường hợp 1.** $n$ chẵn ($n = 2m, m \in \mathbb{N}^*$).
- Kiểm tra $x = \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$) có phải là nghiệm của PT $(***)$ không.
- Tìm những nghiệm $x \ne \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$) bằng cách chia hai vế của PT $(***)$ cho $\cos^n x \ne 0$, với chú ý

$$\frac{b}{\cos^n x} = b\left(\frac{1}{\cos^2 x}\right)^m = b(1 + \tan^2 x)^m = b(1 + t^2)^m$$

với $t = \tan x$, ta được phương trình đại số ẩn $t$:

$$a_0 + a_1 t + \dots + a_{n-1}t^{n-1} + a_n t^n = b(1 + t^2)^m.$$

Giải tìm $t$, rồi tìm $x$.

**Trường hợp 2.** $n$ lẻ, $b = 0$: Giải như trường hợp 1.

**Trường hợp 3.** $n$ lẻ, $b \ne 0$:
- Kiểm tra $x = \pi + k2\pi$ ($k \in \mathbb{Z}$) có phải là nghiệm của PT $(***)$ không.
- Tìm những nghiệm $x \ne \pi + k2\pi$ ($k \in \mathbb{Z}$) bằng cách đặt $t = \tan\dfrac{x}{2}$ thì $\sin x = \dfrac{2t}{1 + t^2}$, $\cos x = \dfrac{1 - t^2}{1 + t^2}$ để đưa phương trình đã cho về phương trình đại số ẩn $t$.

**Thí dụ 4.** *Giải phương trình*

$$8\sin x = \frac{\sqrt{3}}{\cos x} + \frac{1}{\sin x}. \tag{1}$$

**Lời giải.** Điều kiện $\cos x \ne 0, \sin x \ne 0$. Khi đó

$$(1) \Leftrightarrow 8\sin^2 x \cos x = \sqrt{3}\sin x + \cos x. \tag{2}$$

Chú ý rằng $\sqrt{3}\sin x + \cos x = (\sqrt{3}\sin x + \cos x)(\sin^2 x + \cos^2 x)$ nên PT $(2)$ thuộc trường hợp 2. Chia hai vế phương trình đó cho $\cos^3 x \ne 0$ ta được

$$8\tan^2 x = (\sqrt{3}\tan x + 1)(\tan^2 x + 1) \quad \text{hay} \quad \sqrt{3}\tan^3 x - 7\tan^2 x + \sqrt{3}\tan x + 1 = 0.$$

Xảy ra 3 khả năng:
- $\tan x = \dfrac{1}{\sqrt{3}} \Leftrightarrow x = \dfrac{\pi}{6} + k\pi$.
- $\tan x = \sqrt{3} + 2 \Leftrightarrow x = \dfrac{5\pi}{12} + k\pi$.
- $\tan x = \sqrt{3} - 2 \Leftrightarrow x = -\dfrac{\pi}{12} + k\pi$ ($k \in \mathbb{Z}$). $\square$

**Thí dụ 5.** *Giả sử $0 \le x \le \dfrac{\pi}{4}$. Chứng minh rằng*

$$\sin x(\cos^2 x + \sin 2x) + \sin 3x < 9\cos^3 x.$$

**Lời giải.** Vì $0 \le x \le \dfrac{\pi}{4}$ nên $\cos x > 0$. Chia hai vế bất đẳng thức phải chứng minh cho $\cos^3 x > 0$ với chú ý $\sin 2x = 2\sin x\cos x$, $\sin 3x = 3\sin x - 4\sin^3 x$ rồi đặt $t = \tan x$ ($0 \le t \le 1$), ta có

$$t(1 + 2t) + 3t(1 + t^2) - 4t^3 < 9 \quad \text{hay} \quad t^3 - 2t^2 - 4t + 9 > 0.$$

Xét hàm số $y = t^3 - 2t^2 - 4t + 9$, $t \in [0; 1]$, có $y' = 0 \Leftrightarrow 3t^2 - 4t - 4 = 0$. Tìm ra $t_1 = 2$, $t_2 = -\dfrac{2}{3}$. Lập bảng biến thiên của hàm $y$ trên $[0; 1]$ ta nhận được $y_{\min} = 4$, $y_{\max} = 9$ nên $y > 0$ với mọi $t \in [0; 1]$, suy ra điều phải chứng minh. $\square$

### Bài tập

1. Cho phương trình $m\cos x + \sin x = -1$.
   a) Tìm điều kiện của $m$ để phương trình có nghiệm.
   b) Tìm giá trị của $m$ để phương trình có nghiệm chung với phương trình $m\sin x + \cos x = m^2$.
2. Cho phương trình $(m + 1)\cos x + m\sin x = \dfrac{m}{\cos x}$.
   a) Tìm điều kiện của $m$ để phương trình có nghiệm.
   b) Tìm giá trị của $m$ để phương trình có hai nghiệm $x_1, x_2$ thỏa mãn $|x_1 - x_2| = \dfrac{\pi}{3}$.
3. Giải các phương trình:
   a) $\cos^3 x + \sin x - 3\sin^2 x\cos x = 0$;
   b) $5\cos^4 x + 3\cos^3 x\sin x + 6\cos^2 x\sin^2 x - \cos x\sin^3 x + \sin^4 x = 2$.
4. Tìm giá trị lớn nhất và nhỏ nhất của các hàm số:
   a) $y = (3\cos x + 4\sin x)^2 + 2(3\cos x + 4\sin x) + 5$;
   b) $y = \dfrac{3\cos x + 2\sin x + 5}{3\sin x + 2\cos x + 5}$.
5. Giả sử $0 < x < \dfrac{\pi}{4}$. Chứng minh rằng $\dfrac{\cos x}{\sin^2 x(\cos x - \sin x)} > 8$.
