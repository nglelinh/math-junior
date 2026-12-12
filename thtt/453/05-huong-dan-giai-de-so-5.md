---
layout: thtt_article
title: "Hướng dẫn giải Đề số 5"
slug: "05-huong-dan-giai-de-so-5"
section: "Thử sức trước kì thi"
author: "Nguyễn Quang Thi (GV THPT Bảo Lộc, Lâm Đồng)"
issue: 453
month: "03"
year: 2015
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/453/05-huong-dan-giai-de-so-5/
---

**Câu 1.**  
1) Bạn đọc tự giải.

2) TXĐ: $D = \mathbb{R}$, ta có

$$y' = 4x^3 - 4mx, \quad y' = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \\ x^2 - m &= 0 \quad (*) \end{aligned}\right.$$

Hàm số có 3 cực trị $\Leftrightarrow y' = 0$ có 3 nghiệm phân biệt $\Leftrightarrow (*)$ có 2 nghiệm phân biệt khác $0 \Leftrightarrow m > 0$. Khi đó nghiệm của $(*)$ là: $x = \pm \sqrt{m}$.

Gọi $A(0; 1), B(-\sqrt{m}; 1 - m^2), C(\sqrt{m}; 1 - m^2)$ là ba điểm cực trị của đồ thị hàm số. Do tính đối xứng của đồ thị suy ra $AB = AC$. Gọi $M$ là trung điểm của $BC \Rightarrow AM \perp BC$ và $M(0; 1 - m^2)$.

Ta có $AM^2 = m^4$, $BC^2 = 4m$. Theo giả thiết

$$S_{ABC} = 4\sqrt{2} \Leftrightarrow \frac{1}{2}AM \cdot BC = 4\sqrt{2} \Leftrightarrow AM^2 \cdot BC^2 = 128 \Leftrightarrow 4m^5 = 128 \Leftrightarrow m^5 = 32 \Leftrightarrow m = 2.$$

Vậy $m = 2$.

**Câu 2.** Đặt $t = \sqrt{2x + 1} \Rightarrow t^2 = 2x + 1 \Rightarrow x = \dfrac{1}{2}(t^2 - 1) \Rightarrow \mathrm{d}x = t\,\mathrm{d}t$.

Đổi cận: $\begin{cases} x = 0 \Rightarrow t = 1 \\ x = 1 \Rightarrow t = \sqrt{3}. \end{cases}$ Suy ra

$$I = \int_0^1 \frac{x}{\sqrt{2x + 1}}\,\mathrm{d}x = \int_1^{\sqrt{3}} \left(\frac{t^2 - 1}{2}\right)\mathrm{d}t = \frac{1}{3}.$$

**Câu 3.** Đặt $z_1 = a + bi$, $z_2 = c + di \Rightarrow z_1 - z_2 = (a - c) + (b - d)i$, $z_1 + z_2 = (a + c) + (b + d)i$; $(a, b, c, d \in \mathbb{R})$.

Khi đó

$$\begin{cases} \sqrt{a^2 + b^2} = 2 \\ \sqrt{c^2 + d^2} = 5 \\ \sqrt{(a - c)^2 + (b - d)^2} = 4 \end{cases} \Rightarrow ac + bd = \frac{13}{2}.$$

Vậy $|z_1 + z_2| = \sqrt{(a + c)^2 + (b + d)^2} = \sqrt{(a^2 + b^2) + 2(ac + bd) + (c^2 + d^2)} = \sqrt{42}$.

**Câu 4.**
- Ta có: $\overrightarrow{AB} = (1; -1; -1)$, $\overrightarrow{n_P} = (2; 2; -1)$, suy ra $\overrightarrow{n_Q} = [\overrightarrow{AB}, \overrightarrow{n_P}] = (3; -1; 4)$ và $(Q)$ đi qua điểm $B(-1; 1; -1)$. Vậy:
  $$(Q): 3(x + 1) - 1(y - 1) + 4(z + 1) = 0 \Leftrightarrow 3x - y + 4z + 8 = 0.$$
- Ta có: $R = d(B; (P)) = \dfrac{|2(-1) + 2 \cdot 1 - 1(-1) + 2|}{\sqrt{2^2 + 2^2 + (-1)^2}} = 1$. Vậy PT $(S): (x + 1)^2 + (y - 1)^2 + (z + 1)^2 = 1$.

**Câu 5.** ĐK: $3^x - 5 > 0 \Leftrightarrow x > \log_3 5$. Khi đó PT đã cho tương đương với:

$$\left(\sqrt{3}\sqrt[4]{3^x - 5}\right)^2 - 2\sqrt{3}\sqrt[4]{(3^x - 5)(3^x + 5)} + \left(\sqrt[4]{3^x + 5}\right)^2 = 0$$

$$\Leftrightarrow \left(\sqrt{3}\sqrt[4]{3^x - 5} - \sqrt[4]{3^x + 5}\right)^2 = 0 \Leftrightarrow \sqrt{3}\sqrt[4]{3^x - 5} = \sqrt[4]{3^x + 5}$$

$$\Leftrightarrow 9(3^x - 5) = 3^x + 5 \Leftrightarrow x = \log_3 \frac{25}{4} \quad (\text{thỏa mãn ĐK}).$$

**Câu 6.** Trong mặt phẳng $(ABCD)$, kẻ $IH \perp CD$ thì $CD \perp SH$, nên $\widehat{SHI} = 60^\circ$ là góc giữa hai mặt phẳng $(SCD)$ và $(ABCD)$.
- Ta có $S_{ABCD} = a^2$; $SI = IH \tan 60^\circ = a\sqrt{3}$. Vậy $V_{S.ABCD} = \dfrac{1}{3}S_{ABCD} \cdot SI = \dfrac{a^3\sqrt{3}}{3}$ (đvtt).
- Ta có $AD \parallel (SBC) \Rightarrow d(AD, SC) = d(AD, (SBC)) = d(A, (SBC))$. Trong mặt phẳng $(SAB)$, kẻ $AK \perp SB$ thì $AK \perp (SBC) \Rightarrow AK = d(AD, SC)$.

$$SB = \sqrt{SI^2 + IB^2} = \sqrt{3a^2 + \frac{4a^2}{9}} = \frac{a\sqrt{31}}{3}.$$

Từ $SB \cdot AK = AB \cdot SI \Rightarrow AK = \dfrac{AB \cdot SI}{SB} = \dfrac{a \cdot a\sqrt{3}}{\dfrac{a\sqrt{31}}{3}} = \dfrac{3a\sqrt{3}}{\sqrt{31}}$.

**Câu 7.** Đường thẳng $AB$ đi qua điểm $I(3; 1)$ có VTPT $\overrightarrow{n} = (a; b)$, $(a^2 + b^2 \neq 0)$ nên có PT là $(AB): ax + by - 3a - b = 0$. Từ giả thiết có

$$\cos 45^\circ = \frac{|a + 3b|}{\sqrt{1^2 + 3^2}\sqrt{a^2 + b^2}} \Leftrightarrow 2a^2 - 3ab - 2b^2 = 0.$$

Chọn $b = 1 \Rightarrow 2a^2 - 3a - 2 = 0 \Leftrightarrow \left[\begin{aligned} a &= 2 \\ a &= -\frac{1}{2}. \end{aligned}\right.$

- Với $a = 2$ và $b = 1$ thì $(AB): 2x + y - 7 = 0$, $(AC): x - 2y + 2 = 0$. Ta tìm được $A\left(\dfrac{12}{5}; \dfrac{11}{5}\right)$ (thỏa mãn ĐK $x_A < 3$). Suy ra $B\left(\dfrac{18}{5}; -\dfrac{1}{5}\right)$, $C(0; 1)$.
- Với $a = -\dfrac{1}{2}$ và $b = 1$: $(AB): x - 2y - 1 = 0$, $(AC): 2x + y - 11 = 0$. Ta tìm được $A\left(\dfrac{23}{5}; \dfrac{9}{5}\right)$ (loại).

Vậy $A\left(\dfrac{12}{5}; \dfrac{11}{5}\right)$, $B\left(\dfrac{18}{5}; -\dfrac{1}{5}\right)$, $C(0; 1)$.

**Câu 8.** ĐK: $y + 5x + 2 \ge 0$. PT thứ hai của hệ tương đương với

$$3x + \sqrt{1 + 9x^2} = \frac{1}{y + \sqrt{1 + y^2}} = (-y) + \sqrt{1 + (-y)^2} \quad (*)$$

Xét hàm số $f(t) = t + \sqrt{1 + t^2}$ xác định trên $\mathbb{R}$. Ta có $f'(t) = 1 + \dfrac{t}{\sqrt{1 + t^2}} = \dfrac{t + \sqrt{1 + t^2}}{\sqrt{1 + t^2}} > 0, \forall t \in \mathbb{R}$ (vì $\sqrt{1 + t^2} > |t|$). Suy ra hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Nên từ $(*)$ có $3x = -y$, thay vào PT $8x^3 + 2y = \sqrt{y + 5x + 2}$ ta được

$$(2x)^3 - 3(2x) = \sqrt{(2x) + 2}.$$

ĐK: $x \ge -1$, đặt $t = 2x \Rightarrow t \ge -2$, ta được $t^3 - 3t = \sqrt{t + 2}$.

- Nếu $t > 2$ thì $t^3 - 3t = t + t(t^2 - 4) = t + t(t - 2)(t + 2) > t > \sqrt{t + 2}$, PT vô nghiệm.
- Nếu $-2 \le t \le 2$ thì đặt $t = 2\cos a$, $a \in [0; \pi]$, ta được PT:

$$8\cos^3 a - 6\cos a = \sqrt{2\cos a + 2} \Leftrightarrow 2\cos 3a = 2\left|\cos \frac{a}{2}\right| \Leftrightarrow \cos 3a = \cos \frac{a}{2}$$

$$\Leftrightarrow a = 0 \quad \text{hoặc} \quad a = \frac{4\pi}{5} \quad \text{hoặc} \quad a = \frac{4\pi}{7}.$$

Vậy hệ PT đã cho có ba nghiệm: $(1; -3)$, $\left(\cos\dfrac{4\pi}{5}; -3\cos\dfrac{4\pi}{5}\right)$, $\left(\cos\dfrac{4\pi}{7}; -3\cos\dfrac{4\pi}{7}\right)$.

**Câu 9.** Theo giả thiết có $xy \ge 1$.

*Nhận xét:* Với $x > 0, y > 0$ và $xy \ge 1$ thì:

$$\frac{1}{1 + x} + \frac{1}{1 + y} \ge \frac{2}{1 + \sqrt{xy}}.$$

Thật vậy:

$$\frac{1}{1 + x} + \frac{1}{1 + y} \ge \frac{2}{1 + \sqrt{xy}} \Leftrightarrow (2 + x + y)(1 + \sqrt{xy}) \ge 2(1 + x + y + xy)$$

$$\Leftrightarrow 2\sqrt{xy} + (x + y)\sqrt{xy} \ge x + y + 2xy \Leftrightarrow (\sqrt{x} - \sqrt{y})^2(\sqrt{xy} - 1) \ge 0,$$

BĐT đúng với mọi $xy \ge 1$. Với $z \le 1$ suy ra

$$M \ge \frac{x}{1 + y} + \frac{y}{1 + x} + \frac{4 - 1}{3(1 + xy)} = \left(\frac{x}{1 + y} + 1\right) + \left(\frac{y}{1 + x} + 1\right) + \frac{1}{1 + xy} - 2$$

$$= (1 + x + y)\left(\frac{1}{1 + x} + \frac{1}{1 + y}\right) + \frac{1}{1 + xy} - 2 \ge (1 + 2\sqrt{xy})\left(\frac{2}{\sqrt{xy} + 1}\right) + \frac{1}{1 + xy} - 2.$$

Đặt $t = \sqrt{xy} \Rightarrow M \ge (1 + 2t)\left(\dfrac{2}{1 + t}\right) + \dfrac{1}{t^2 + 1} - 2 = \dfrac{2t}{1 + t} + \dfrac{1}{1 + t^2}$.

Xét hàm số $f(t) = \dfrac{2t}{1 + t} + \dfrac{1}{1 + t^2}$ xác định trên $[1; +\infty)$, ta có

$$f'(t) = \frac{2}{(t + 1)^2} - \frac{2t}{(t^2 + 1)^2} = \frac{2(t - 1)^2(t^2 + t + 1)}{(t + 1)^2(t^2 + 1)^2} \ge 0, \quad \forall t \in [1; +\infty).$$

Suy ra hàm số đồng biến trên $[1; +\infty)$, với $t \ge 1 \Rightarrow f(t) \ge f(1) = \dfrac{3}{2}$. Vậy $\min M = \dfrac{3}{2}$ khi $x = y = z = 1$.
