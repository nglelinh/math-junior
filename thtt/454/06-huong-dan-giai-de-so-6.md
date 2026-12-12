---
layout: thtt_article
title: "Hướng dẫn giải Đề số 6"
slug: "06-huong-dan-giai-de-so-6"
section: "Thử sức trước kì thi"
author: "Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên)"
issue: 454
month: "04"
year: 2015
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/454/06-huong-dan-giai-de-so-6/
---

**Câu 1.**  
a) Bạn đọc tự giải.

b) Tọa độ điểm uốn của đồ thị $(C_m)$ là $I(0; m)$ nên đường thẳng $(d)$ có dạng $y = kx + m$. PT hoành độ giao điểm của $(C_m)$ và $(d)$ là:

$$x^3 - 3x + m = kx + m \Leftrightarrow x^3 - (k + 3)x = 0 \tag{1}$$

Để $(d)$ tạo với đồ thị $(C_m)$ một hình phẳng thì PT (1) phải có 3 nghiệm $\Rightarrow k > -3$, lúc đó 3 nghiệm của PT (1) là $x = 0, x = -\sqrt{k + 3}, x = \sqrt{k + 3}$.

Vì $I$ là tâm đối xứng của $(C_m)$ nên diện tích của hình phẳng $(H)$ là:

$$S = 2\int_0^{\sqrt{k + 3}} [kx + m - x^3 + 3x - m]\,\mathrm{d}x = \frac{1}{2}(k + 3)^2$$

$$\Rightarrow S = 2 \Leftrightarrow \frac{1}{2}(k + 3)^2 = 2 \Rightarrow k = -1 \quad (\text{vì } k > -3).$$

Lúc này PT $(d)$ viết lại $y = -x + m$, $(d)$ cắt hai trục tọa độ tại hai điểm $A(0; m), B(m; 0)$. Vì $(T)$ là tam giác vuông cân, nên diện tích của $(T)$ là $S = \dfrac{1}{2}m^2$. Từ giả thiết $S = 2 \Rightarrow m = 2$, hoặc $m = -2$.

**Câu 2.** ĐK: $x \neq \dfrac{k\pi}{2}$. Ta có

$$\tan x \cdot \cot 2x = (1 + \sin x)(4\cos^2 x + 4\sin x - 5) \Leftrightarrow \tan x \cdot \cot 2x = 3\sin x - 4\sin^3 x - 1$$

$$\Leftrightarrow 1 + \tan x \cdot \cot 2x = \sin 3x \Leftrightarrow \frac{\sin 3x}{\cos x \cdot \sin 2x} = \sin 3x \Leftrightarrow \sin 3x \left(\frac{1}{\cos x \cdot \sin 2x} - 1\right) = 0.$$

- $\sin 3x = 0 \Leftrightarrow x = \dfrac{n\pi}{3}$, đối chiếu với ĐK, ta thấy PT này có nghiệm là $x = \dfrac{\pi}{3} + m\pi, \; x = \dfrac{2\pi}{3} + m\pi$.
- $\sin 2x \cdot \cos x = 1$, phương trình này vô nghiệm.

Vậy nghiệm của PT đã cho là $x = \dfrac{\pi}{3} + m\pi, \; x = \dfrac{2\pi}{3} + m\pi, \; (m \in \mathbb{Z})$.

**Câu 3.** Ta có:

$$I = \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\ln 2 + \ln(2\tan x)}{\sin 2x \cdot \ln(2\tan x)}\,\mathrm{d}x = \ln 2 \cdot \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sin 2x \cdot \ln(2\tan x)} + \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sin 2x}.$$

Tính:

$$\ln 2 \cdot \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sin 2x \cdot \ln(2\tan x)} = \frac{\ln 2}{2} \cdot \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}[\ln(2\tan x)]}{\ln(2\tan x)} = \frac{\ln 2}{2}\Big[\ln(\ln(2\tan x))\Big]_{\frac{\pi}{4}}^{\frac{\pi}{3}} = \frac{\ln 2}{2} \cdot \ln\left(\frac{\ln 2\sqrt{3}}{\ln 2}\right).$$

$$\int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sin 2x} = \frac{1}{2}\ln(\tan x)\Big|_{\frac{\pi}{4}}^{\frac{\pi}{3}} = \frac{1}{2}\ln\sqrt{3}.$$

Vậy $I = \dfrac{\ln 2}{2} \cdot \ln\left(\dfrac{\ln 2\sqrt{3}}{\ln 2}\right) + \dfrac{1}{2}\ln\sqrt{3}$.

**Câu 4.**  
a) Khai triển biểu thức trên có số hạng thứ $(k + 1)$ là $C_n^k x^{2k}$, $(k \le n)$. Từ giả thiết có $\begin{cases} 2k = 8 \\ C_n^k = 210 \end{cases} \Rightarrow k = 4, C_n^4 = 210 \Rightarrow \dfrac{n!}{4!(n - 4)!} = 210 \Leftrightarrow (n - 3)(n - 2)(n - 1)n = 5040 \Leftrightarrow (n^2 - 3n)(n^2 - 3n + 2) = 5040$.

Đặt ẩn phụ và giải PT này ta được $n = 10$. Ta có $(1 + x^2)^{10} = C_{10}^0 + x^2 C_{10}^1 + x^4 C_{10}^2 + \dots + x^{2 \cdot 10} C_{10}^{10}$. Do đó tổng các hệ số: $C_{10}^0 + C_{10}^1 + C_{10}^2 + \dots + C_{10}^{10} = (1 + 1)^{10} = 2^{10}$.

b) Giả sử $M(a; b)$ là điểm biểu diễn số phức $z = a + bi, (a, b \in \mathbb{R})$, vì $|z - 1| = \sqrt{34} \Rightarrow (a - 1)^2 + b^2 = 34 \Rightarrow M$ thuộc đường tròn $(C): (x - 1)^2 + y^2 = 34$.

Vì $|z + 1 + mi| = |z + m + 2i| \Rightarrow (a + 1)^2 + (b + m)^2 = (a + m)^2 + (b + 2)^2 \Rightarrow 2(1 - m)a + 2(m - 2)b - 3 = 0$. Do đó $M$ nằm trên đường thẳng $(d): 2(1 - m)x + 2(m - 2)y - 3 = 0$.

Để có hai số phức $z_1, z_2$ đồng thời thỏa mãn hai ĐK đã cho nghĩa là có hai điểm biểu diễn $M_1, M_2$ của hai số phức lần lượt nằm trên hai giao điểm của $(C)$ và $(d)$, $|z_1 - z_2|$ lớn nhất $\Leftrightarrow M_1M_2$ là đường kính của $(C)$ hay $(d)$ qua tâm $I(1; 0)$ của $(C) \Rightarrow 2(1 - m) \cdot 1 + 2(m - 2) \cdot 0 - 3 = 0 \Rightarrow m = -\dfrac{1}{2}$.

Lúc này đường thẳng $(d)$ có PT $3x - 5y - 3 = 0$. Tọa độ của $M_1, M_2$ là nghiệm của hệ $\begin{cases} (x - 1)^2 + y^2 = 34 \\ 3x - 5y - 3 = 0 \end{cases} \Rightarrow M_1(6; 3), M_2(-4; -3)$. Vậy hai số phức cần tìm là $z_1 = 6 + 3i, z_2 = -4 - 3i$.

**Câu 5.** Mặt cầu $(S)$ có tâm $I(-2; -1; 1)$ và bán kính $R = \sqrt{5}$. Gọi $r$ là bán kính đường tròn thiết diện, từ giả thiết có $S = \pi \Leftrightarrow r^2 \pi = \pi \Rightarrow r = 1$.

Gọi $d$ là khoảng cách từ $I$ đến mặt phẳng $(\alpha)$ ta có $d^2 = R^2 - r^2 = 4 \Rightarrow d = 2$. Mặt phẳng $(\alpha)$ qua $N(0; -1; 0)$ có dạng $Ax + B(y + 1) + Cz = 0 \Leftrightarrow Ax + By + Cz + B = 0$ ($A^2 + B^2 + C^2 \neq 0$). Vì $(\alpha)$ qua $M(1; -1; 1)$ nên $A + C = 0 \Rightarrow$ PT $(\alpha): Ax + By - Az + B = 0$.

Vì $d(I, \alpha) = \dfrac{|-3A|}{\sqrt{2A^2 + B^2}} = 2 \Leftrightarrow A^2 = 4B^2 \Rightarrow \dfrac{A}{B} = \pm 2$.

Có hai mặt phẳng $(\alpha)$ cần tìm với PT là: $2x + y - 2z + 1 = 0$; $2x - y - 2z - 1 = 0$.

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-06-c6.svg' | relative_url }}" alt="Hình vẽ Câu 6 — Đề số 6">
  <figcaption>Hình vẽ Câu 6</figcaption>
</figure>

Ta chứng minh được $\triangle AMG$ vuông tại $M$, $\triangle ANG$ vuông tại $N$, nên đường tròn đáy của $(H)$ có tâm $H$ là trung điểm $AG$, có bán kính $R = \dfrac{AG}{2}$. Ta có $AG = \dfrac{SA \cdot AC}{SC} = \dfrac{\sqrt{6}}{3}a \Rightarrow R = \dfrac{\sqrt{6}}{6}a$.

Vì $OH$ là đường cao $(H)$ nên $OH \perp (\alpha) \Rightarrow OH \parallel SC \Rightarrow O$ là giao điểm của $AC, BD \Rightarrow OH = \dfrac{1}{2}CG$; $CG = \dfrac{AC^2}{SC} = \dfrac{2}{\sqrt{3}}a \Rightarrow OH = \dfrac{\sqrt{3}}{3}a$.

Vậy thể tích hình nón là $V_{(H)} = \dfrac{1}{3}\pi R^2 \cdot OH = \dfrac{\sqrt{3}}{54}\pi a^3$.

**Câu 7.** Giả sử $AH$ lần lượt cắt $BC$ và đường tròn ngoại tiếp tam giác $ABC$ tại hai điểm $E$ và $K$, ta chứng minh được $E$ là trung điểm $HK$.

Vì $AH \perp BC$ nên $AH: x - y = 0$, $E = BC \cap AH \Rightarrow E(4; 4)$ và $E$ là trung điểm $HK \Rightarrow K(3; 3)$. Bán kính đường tròn ngoại tiếp tam giác $ABC$ là $R = IK = \sqrt{5}$.

Vậy đường tròn này là $(x - 5)^2 + (y - 4)^2 = 5$. Từ đó tìm được $B(3; 5), C(6; 2)$ hoặc $B(6; 2), C(3; 5)$ và $A(6; 6)$. Vậy

$$S_{ABC} = \frac{1}{2} d(A, BC) \cdot BC = \frac{1}{2} \frac{|6 + 6 - 8|}{\sqrt{2}} \cdot 3\sqrt{2} = 6 \text{ (đvdt)}.$$

**Câu 8.** ĐK: $x > 0$, ta có:

$$(x - \ln x)\sqrt{2x^2 + 2} = x + 1 \Leftrightarrow (x - \ln x) = \frac{x + 1}{\sqrt{2x^2 + 2}}.$$

Xét hàm số $f(x) = \dfrac{x + 1}{\sqrt{2x^2 + 2}}$, khi đó $f'(x) = \dfrac{1 - x}{(x^2 + 1)\sqrt{2x^2 + 2}} \Rightarrow f'(x) = 0 \Leftrightarrow x = 1$. Lập bảng biến thiên ta có $f(x) \le 1, \forall x > 0$, đẳng thức xảy ra khi $x = 1$.

Xét hàm số $g(x) = x - \ln x$, khi đó $g'(x) = 1 - \dfrac{1}{x} \Rightarrow g'(x) = 0 \Leftrightarrow x = 1$. Lập bảng biến thiên có $g(x) \ge 1, \forall x > 0$, đẳng thức xảy ra khi $x = 1$.

Vậy PT có đúng một nghiệm $x = 1$.

**Câu 9.** Ta có

$$P = \frac{\left(\dfrac{x}{y}\right)^3}{\dfrac{x}{y} + \dfrac{y}{z}} + \frac{\left(\dfrac{y}{z}\right)^3}{\dfrac{x}{y} + \dfrac{y}{z}} + \left(\frac{z}{x}\right)^2 + \frac{15}{\dfrac{z}{x}}.$$

Đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x} \Rightarrow abc = 1, c > 1$. Khi đó $P = \dfrac{a^3}{a + b} + \dfrac{b^3}{a + b} + c^2 + \dfrac{15}{c}$.

Ta có $a^3 + b^3 \ge ab(a + b) \Rightarrow \dfrac{a^3}{a + b} + \dfrac{b^3}{a + b} \ge ab = \dfrac{1}{c}$ (vì $a > 0, b > 0$). Vậy

$$P \ge \frac{1}{c} + c^2 + \frac{15}{c} = c^2 + \frac{16}{c} = f(c), \quad \forall c \in (1; +\infty).$$

Ta có $f'(c) = 2c - \dfrac{16}{c^2} \Rightarrow f'(c) = 0 \Leftrightarrow c = 2$. Lập bảng biến thiên ta có $f(c) \ge f(2) = 12$. Từ đó $\min P = 12 \Leftrightarrow z = \sqrt{2}y = 2x$.
