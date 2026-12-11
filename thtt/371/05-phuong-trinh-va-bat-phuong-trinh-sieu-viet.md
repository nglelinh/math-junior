---
layout: thtt_article
title: "Phương trình và bất phương trình siêu việt"
slug: "05-phuong-trinh-va-bat-phuong-trinh-sieu-viet"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Phạm Gia Linh (Hà Nội)"
issue: 371
month: "05"
year: 2008
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/371/05-phuong-trinh-va-bat-phuong-trinh-sieu-viet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Để giải phương trình (PT) và bất phương trình (BPT) siêu việt (mũ, lôgarit, lượng giác) ta cần nắm vững các kiến thức cơ bản và các phương pháp giải của nó.

## A. PT và BPT mũ, lôgarit

### I. Các kiến thức cơ bản
1. Định nghĩa và các tính chất của lũy thừa (với số mũ nguyên, số mũ hữu tỉ, số mũ thực) và lôgarit.
2. Tính chất của hàm số mũ và hàm số lôgarit.
3. Các PT và BPT cơ bản:
   - Với mọi số dương $m$ và $0 < a \ne 1$:
     $$a^x = m \Leftrightarrow x = \log_a m; \qquad a^x > m \Leftrightarrow \left[\begin{aligned} &x > \log_a m \text{ khi } a > 1, \\ &x < \log_a m \text{ khi } 0 < a < 1. \end{aligned}\right.$$
   - Với mọi số thực $m$:
     $$\log_a x = m \Leftrightarrow x = a^m; \qquad \log_a x > m \Leftrightarrow \left[\begin{aligned} &x > a^m \text{ khi } a > 1, \\ &x < a^m \text{ khi } 0 < a < 1. \end{aligned}\right.$$
   Trường hợp $a^x < m$, $\log_a x < m$ xét tương tự.

### II. Một số phương pháp giải

#### 1) Phương pháp đưa về cùng cơ số

**Thí dụ 1.** *Giải PT* $2^{x+1} \cdot 5^x = 2 \cdot 10^{2x+5}$ *(1).*

**Lời giải.** $(1) \Leftrightarrow 10^x = 10^{2x+5} \Leftrightarrow x = 2x + 5$. Vậy $x = -5$. $\square$

**Thí dụ 2.** *Giải PT* $\log_3(2x + 1) - \log_{\frac{1}{3}}(3 - x) = 0$ *(2).*

**Lời giải.** Biến đổi $(2) \Leftrightarrow \log_3(2x + 1) = \log_3 \dfrac{1}{3 - x} \Leftrightarrow 2x + 1 = \dfrac{1}{3 - x} > 0 \Leftrightarrow \begin{cases} 2x^2 - 5x - 2 = 0 \\ x < 3. \end{cases}$

*ĐS:* $x = \dfrac{5 \pm \sqrt{41}}{4}$. $\square$

**Thí dụ 3.** *Giải BPT* $\log_5(4^x + 144) - 4\log_5 2 < 1 + \log_5(2^{x-2} + 1)$ *(3).*

**Lời giải.** $(3) \Leftrightarrow \log_5(4^x + 144) < \log_5\big(80(2^{x-2} + 1)\big) \Leftrightarrow 4^x + 144 < 80(2^{x-2} + 1) \Leftrightarrow 4^x - 20 \cdot 2^x + 64 < 0 \Leftrightarrow 4 < 2^x < 16 \Leftrightarrow 2 < x < 4$. $\square$

**Thí dụ 4.** *Giải BPT* $(\sqrt{5} - 2)^{\frac{x-1}{x+1}} \le (\sqrt{5} + 2)^{x-1}$ *(4).*

**Lời giải.** Do $\sqrt{5} + 2 = (\sqrt{5} - 2)^{-1}$ và $\sqrt{5} - 2 < 1$ nên $(\sqrt{5} - 2)^{\frac{x-1}{x+1}} \le (\sqrt{5} - 2)^{1-x} \Leftrightarrow \dfrac{x - 1}{x + 1} \ge 1 - x$.

*ĐS:* $x \ge 1$ hoặc $-2 \le x < -1$. $\square$

*Lưu ý 1.* Cần nhớ:
- $a^{f(x)} = a^{g(x)} \Leftrightarrow f(x) = g(x)$; $\log_a f(x) = \log_a g(x) \Leftrightarrow f(x) = g(x) > 0$.
- $a^{f(x)} > a^{g(x)} \Leftrightarrow \left[\begin{aligned} &f(x) > g(x) \text{ khi } a > 1, \\ &f(x) < g(x) \text{ khi } 0 < a < 1. \end{aligned}\right.$
- $\log_a f(x) > \log_a g(x) \Leftrightarrow \left[\begin{aligned} &f(x) > g(x) > 0 \text{ khi } a > 1, \\ &0 < f(x) < g(x) \text{ khi } 0 < a < 1. \end{aligned}\right.$

#### 2) Phương pháp đặt ẩn phụ

**Thí dụ 5.** *Giải PT* $(4 + \sqrt{15})^x + (4 - \sqrt{15})^x = 62$ *(5).*

**Lời giải.** Nhận xét $(4 - \sqrt{15})(4 + \sqrt{15}) = 1$. Đặt $t = (4 + \sqrt{15})^x$ ($t > 0$) thì PT (5) có dạng $t + \dfrac{1}{t} = 62 \Leftrightarrow t^2 - 62t + 1 = 0$, PT có hai nghiệm $t = 31 \pm 8\sqrt{15} = (4 \pm \sqrt{15})^2$.
- Với $t = (4 + \sqrt{15})^2$ thì $(4 + \sqrt{15})^x = (4 + \sqrt{15})^2 \Leftrightarrow x = 2$.
- Với $t = (4 - \sqrt{15})^2$ thì $x = -2$.

Vậy PT (5) có tập nghiệm là $\{-2; 2\}$. $\square$

**Thí dụ 6.** *Giải BPT* $\dfrac{6}{\log_2 2x} + \dfrac{4}{\log_2 x^2} > 3$ *(6).*

**Lời giải.** Đặt $t = \log_2 x$ ($t \ne 0$) thì (6) có dạng

$$\frac{6}{1 + t} + \frac{2}{t} > 3 \Leftrightarrow \frac{-3t^2 + 5t + 2}{(1 + t)t} > 0 \Leftrightarrow -1 < t < -\frac{1}{3} \text{ hoặc } 0 < t < 2.$$

Khi đó $-1 < \log_2 x < -\dfrac{1}{3}$ hoặc $0 < \log_2 x < 2$. Vậy tập nghiệm của (6) là $\left(\dfrac{1}{2}; \dfrac{1}{\sqrt[3]{2}}\right) \cup (1; 4)$. $\square$

**Thí dụ 7.** *Giải PT* $3 \cdot 49^x + 2 \cdot 14^x - 4^x = 0$ *(7).*

*Hướng dẫn.* Chia hai vế của PT cho $4^x$ rồi đặt $t = \left(\dfrac{7}{2}\right)^x$. *ĐS:* $x = -\log_{\frac{7}{2}} 3$.

*Lưu ý 2.* Mục đích của phương pháp đặt ẩn phụ là chuyển các bài toán đã cho về PT (hoặc BPT) hữu tỉ đã biết cách giải:
- Dạng $(a + \sqrt{b})^{f(x)} \pm (a - \sqrt{b})^{f(x)} = c$ (hoặc $> c$) với $(a + \sqrt{b})(a - \sqrt{b}) = 1$ nên đặt $t = (a + \sqrt{b})^{f(x)}$.
- Dạng $a u^{2f(x)} + b(uv)^{f(x)} + c v^{2f(x)} = 0$ thì chia cho $v^{2f(x)}$ rồi đặt $t = \left(\dfrac{u}{v}\right)^{f(x)}$.
- Khi biến đổi PT về dạng $af(x)^2 + bf(x) + c = 0$ (hoặc $> 0$) với $f(x) = m^{g(x)}$ hoặc $f(x) = \log_m g(x)$, đặt $t = f(x)$ để đưa về PT (BPT) bậc hai ẩn $t$.

#### 3) Phương pháp lôgarit hóa

**Thí dụ 8.** *Giải PT* $3^x \cdot 8^{\frac{x}{x+2}} = 6$ *(8).*

**Lời giải.** ĐK $x \ne -2$. Lôgarit cơ số 3 hai vế có

$$x + \frac{3x}{x + 2}\log_3 2 = 1 + \log_3 2 \Leftrightarrow (x - 1)\left(1 + \frac{2\log_3 2}{x + 2}\right) = 0 \Leftrightarrow x = 1 \text{ hoặc } x = -2(1 + \log_3 2). \quad \square$$

**Thí dụ 9.** *Giải PT* $2^{x^2 + 4} = 3^{x - 2}$ *(9).*

*Hướng dẫn.* Lôgarit cơ số 2 hai vế. *ĐS:* Tập nghiệm của PT (9) là $\{2; \log_2 3 - 2\}$.

*Lưu ý 3.* Phương pháp lôgarit hóa rất hiệu lực khi hai vế của PT có dạng tích các lũy thừa nhằm chuyển ẩn số khỏi số mũ. Cần nhớ:
- $a^{f(x)} = b \Leftrightarrow f(x) = \log_a b$ ($0 < a \ne 1, b > 0$);
- $a^{f(x)} = b^{g(x)} \Leftrightarrow \log_a a^{f(x)} = \log_a b^{g(x)} \Leftrightarrow f(x) = g(x)\log_a b$, hoặc $\log_b a^{f(x)} = \log_b b^{g(x)} \Leftrightarrow f(x)\log_b a = g(x)$.

#### 4) Phương pháp sử dụng tính chất của hàm số

**Thí dụ 10.** *Giải PT* $3^x = 3 - \log_5 x$ *(10).*

**Lời giải.** Dễ thấy $x = 1$ là nghiệm của (10).
- Với $x > 1$ thì $3^x > 3^1 = 3 - \log_5 1 > 3 - \log_5 x$.
- Với $x < 1$ thì $3^x < 3^1 = 3 - \log_5 1 < 3 - \log_5 x$.

Vậy $x = 1$ là nghiệm duy nhất của (10). $\square$

**Thí dụ 11.** *Giải PT* $2^x = 3^{\frac{x}{2}} + 1$ *(11).*

**Lời giải.** $(11) \Leftrightarrow 1 = \left(\dfrac{\sqrt{3}}{2}\right)^x + \left(\dfrac{1}{2}\right)^x$. Dễ thấy $x = 2$ là một nghiệm của (11).
- Với $x > 2$ thì $\left(\dfrac{\sqrt{3}}{2}\right)^x + \left(\dfrac{1}{2}\right)^x < \left(\dfrac{\sqrt{3}}{2}\right)^2 + \left(\dfrac{1}{2}\right)^2 = 1$.
- Với $x < 2$ thì $\left(\dfrac{\sqrt{3}}{2}\right)^x + \left(\dfrac{1}{2}\right)^x > \left(\dfrac{\sqrt{3}}{2}\right)^2 + \left(\dfrac{1}{2}\right)^2 = 1$.

Vậy $x = 2$ là nghiệm duy nhất của PT (11). $\square$

**Thí dụ 12.** *Giải PT* $\log_3(x + 1) = \dfrac{4}{x + 2}$ *(12).*

*Hướng dẫn.* Vế trái là HS đồng biến, vế phải là HS nghịch biến. *ĐS:* $x = 2$.

*Lưu ý 4.* Nếu PT có nghiệm $x_0$, một vế của PT là HS đồng biến, vế kia là HS nghịch biến (hoặc là HS hằng) thì nghiệm $x_0$ là duy nhất.

#### 5) Hệ phương trình mũ và lôgarit

**Thí dụ 13.** *Giải HPT* $\begin{cases} 2^x \cdot 3^y = 12 \\ 3^x \cdot 2^y = 18. \end{cases}$

**Lời giải.** Lôgarit cơ số 2 cả hai vế của hai PT: $\begin{cases} x + y\log_2 3 = 2 + \log_2 3 \\ x\log_2 3 + y = 1 + 2\log_2 3, \end{cases}$ đây là HPT bậc nhất hai ẩn. Giải tìm được $(x; y) = (2; 1)$. $\square$

**Thí dụ 14.** *Giải HPT* $\begin{cases} \sqrt{x - 1} + \sqrt{2 - y} = 1 & \text{(i)} \\ 3\log_9(9x^2) - \log_3 y^3 = 3 & \text{(ii)} \end{cases}$

**Lời giải.** ĐK $x \ge 1$, $0 < y \le 2$.

$(\text{ii}) \Leftrightarrow 3(1 + \log_3 x) - 3\log_3 y = 3 \Leftrightarrow \log_3 x = \log_3 y \Leftrightarrow x = y$. Thay $y = x$ vào (i) dẫn đến $(x - 1)(2 - x) = 0 \Leftrightarrow x = 1$ hoặc $x = 2$. Vậy HPT có hai nghiệm $(x; y)$ là $(1; 1)$ và $(2; 2)$. $\square$

**Thí dụ 15.** *Giải HPT* $\begin{cases} \log_x(3x + 2y) = 2 \\ \log_y(3y + 2x) = 2. \end{cases}$

*Hướng dẫn.* Đưa về HPT đối xứng loại II, từ đó tìm được nghiệm $(x; y) = (5; 5)$.

**Thí dụ 16.** *Giải HPT* $\begin{cases} 5\log_2 x - 3\log_4 y = -8 \\ 10\log_2 x^2 - \log_4 y = -9. \end{cases}$

*Hướng dẫn.* Đặt $u = \log_2 x$, $v = \log_4 y$.

*Lưu ý 5.* Ta cũng dùng các phương pháp thế, phương pháp cộng đại số, phương pháp đặt ẩn phụ, ... như HPT hữu tỉ đã biết.

## B. Phương trình lượng giác

### I. Các kiến thức cơ bản
1. Các công thức lượng giác.
2. Các phương trình lượng giác cơ bản: $\sin x = m$, $\cos x = m$, $\tan x = m$, $\cot x = m$.
3. Phương trình dạng $a\sin x + b\cos x = c$, $a\sin^2 x + b\sin x\cos x + c\cos^2 x = d$.
4. PT đưa về PT đa thức của một hàm số lượng giác.

### II. Một số thí dụ

**Thí dụ 17.** *Giải PT* $\cot x + \sin x\left(1 + \tan x \tan \dfrac{x}{2}\right) = 4$ *(13).*

**Lời giải.** ĐK $\sin x \ne 0, \cos x \ne 0 \Leftrightarrow \sin 2x \ne 0$. Biến đổi vế trái của (13) ta có

$$\frac{\cos x}{\sin x} + \sin x \frac{\cos x \cos \dfrac{x}{2} + \sin x \sin \dfrac{x}{2}}{\cos x \cos \dfrac{x}{2}} = \frac{\cos x}{\sin x} + \frac{\sin x}{\cos x} = \frac{2}{\sin 2x}.$$

Suy ra $\sin 2x = \dfrac{1}{2}$. Vậy $x = \dfrac{\pi}{12} + k\pi$; $x = \dfrac{5\pi}{12} + k\pi$ ($k \in \mathbb{Z}$). $\square$

**Thí dụ 18.** *Giải PT* $\cos^4 x + \sin^4 x + \cos\left(x - \dfrac{\pi}{4}\right)\sin\left(3x - \dfrac{\pi}{4}\right) - \dfrac{3}{2} = 0$ *(14).*

**Lời giải.** Dùng biến đổi tích thành tổng, ta có

$$1 - 2\sin^2 x \cos^2 x + \frac{1}{2}\left[\sin\left(4x - \frac{\pi}{2}\right) + \sin 2x\right] - \frac{3}{2} = 0$$

$$\Leftrightarrow 2 - \sin^2 2x - \cos 4x + \sin 2x - 3 = 0 \Leftrightarrow \sin^2 2x + \sin 2x - 2 = 0 \Leftrightarrow \sin 2x = 1 \quad (\text{do } |\sin 2x| \le 1)$$

$$\Leftrightarrow x = \frac{\pi}{4} + k\pi \quad (k \in \mathbb{Z}). \quad \square$$

**Thí dụ 19.** *Giải PT* $\tan x + \tan^2 x + \tan^3 x + \cot x + \cot^2 x + \cot^3 x = 6$ *(15).*

**Lời giải.** ĐK $x \ne \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$). Ta có $\tan^2 x + \cot^2 x = (\tan x + \cot x)^2 - 2$ và $\tan^3 x + \cot^3 x = (\tan x + \cot x)^3 - 3(\tan x + \cot x)$. Đặt $t = \tan x + \cot x$ ($|t| \ge 2$) thì PT (15) có dạng $t^3 + t^2 - 2t - 8 = 0 \Leftrightarrow t = 2$. Do đó $\tan x + \cot x = 2 \Leftrightarrow \tan x = 1 \Leftrightarrow x = \dfrac{\pi}{4} + k\pi$. $\square$

**Thí dụ 20.** *Giải PT* $\sin^3 x - \cos^3 x = \cos 2x \tan\left(x + \dfrac{\pi}{4}\right)\tan\left(x - \dfrac{\pi}{4}\right)$ *(16).*

*Hướng dẫn.* ĐK: $x \ne \dfrac{\pi}{4} + k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$). Do $\tan\left(x + \dfrac{\pi}{4}\right)\tan\left(x - \dfrac{\pi}{4}\right) = -1$ nên (16) biến đổi thành $(\sin x - \cos x)(1 - \sin x)(1 - \cos x) = 0$.

*ĐS:* $x = \dfrac{\pi}{2} + 2k\pi$; $x = 2k\pi$ ($k \in \mathbb{Z}$) *(lưu ý $\sin x = \cos x$ bị loại bởi ĐK)*. $\square$

### Bài tập

Giải các PT, BPT sau:
1. $3\sin^2 x - \cos 2x - \sin 2x + \cos^2 x = 1$;
2. $\tan 2x + \cot x = 8\cos^2 x$;
3. $2^{x^2 + x} - 4 \cdot 2^{x^2 - x} - 2^{2x} + 4 > 0$;
4. $(\sqrt{2} - 1)^x + (\sqrt{2} + 1)^x - 2\sqrt{2} = 0$;
5. $\log_2(4^x + 15 \cdot 2^x + 27) - 2\log_{\frac{1}{2}}\dfrac{1}{4 \cdot 2^x - 3} = 0$;
6. $1 + 8^{\frac{x}{2}} = 3^x$.
