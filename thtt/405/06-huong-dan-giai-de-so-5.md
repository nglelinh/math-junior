---
layout: thtt_article
title: "Hướng dẫn giải Đề số 5"
slug: "06-huong-dan-giai-de-so-5"
section: "Thử sức trước kì thi"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 405
month: "03"
year: 2011
magazine_pages: "9, 29"
pages: "9, 29"
lang: vi
permalink: /thtt/405/06-huong-dan-giai-de-so-5/
---

**Câu I.** 1) Bạn đọc tự giải.

2) PT $x^3 - 3mx^2 - 1 = 0 \Leftrightarrow 3m = x - \dfrac{1}{x^2} \; (x \ne 0)$.

Xét hàm số $f(x) = x - \dfrac{1}{x^2}$. Có $f'(x) = 1 + \dfrac{2}{x^3}$; $f'(x) = 0 \Leftrightarrow x = -\sqrt[3]{2}$.

Lập bảng biến thiên hàm số $f(x)$, ta thấy PT có ba nghiệm phân biệt khi $m < -\dfrac{1}{\sqrt[3]{4}}$. $\square$

**Câu II.** 1) PT đã cho tương đương với $4(\cos^3 x - \sin^3 x) - 5(\cos x - \sin x) + 1 = 0$.

Đặt $t = \cos x - \sin x \; (|t| \le \sqrt{2})$, ta được PT $(t - 1)(2t^2 + 2t + 1) = 0 \Leftrightarrow t = 1$.

*Đáp số:* $x = 2k\pi$; $x = -\dfrac{\pi}{2} + 2k\pi \; (k \in \mathbb{Z})$.

2) ĐK $-1 \le x; y \le 3$. Trừ theo vế PT thứ nhất cho PT thứ hai:

$$(x - y)\left(\frac{1}{\sqrt{x + 1} + \sqrt{y + 1}} + \frac{1}{\sqrt{3 - x} + \sqrt{3 - y}}\right) = 0 \Leftrightarrow x = y.$$

Thay vào PT thứ nhất trong hệ ta được $\sqrt{x + 1} + \sqrt{3 - x} = m$. Khảo sát $f(x) = \sqrt{x + 1} + \sqrt{3 - x}$ suy ra $2 \le m \le 2\sqrt{2}$. $\square$

**Câu III.** $I = \displaystyle\int_{0}^{1} \frac{\mathrm{d}x}{(x + 1)^2\sqrt{\dfrac{3x + 1}{x + 1}}}$.

Đặt $t = \sqrt{\dfrac{3x + 1}{x + 1}} \Rightarrow \dfrac{\mathrm{d}x}{(x + 1)^2} = t\,\mathrm{d}t$; $I = \displaystyle\int_{1}^{\sqrt{2}} \mathrm{d}t = \sqrt{2} - 1$. $\square$

**Câu IV.** Ta có $SC \perp \text{mp}(AMN)$ nên $\widehat{ANM} = 60^\circ$. Từ các kết quả

$$\frac{1}{AM^2} = \frac{1}{SA^2} + \frac{1}{AB^2}; \quad \frac{1}{AN^2} = \frac{1}{SA^2} + \frac{1}{AC^2}; \quad AB = a; \quad AC = a\sqrt{2}; \quad AM = AN \cdot \frac{\sqrt{3}}{2},$$

tìm được $SA = a$; $S_{AMN} = \dfrac{a^2}{4\sqrt{3}}$; $SN = \dfrac{a}{\sqrt{3}}$; $V_{SAMN} = \dfrac{1}{3}SN \cdot S_{AMN} = \dfrac{a^3}{36}$. $\square$

**Câu V.** Ta có $2 \ge \dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y} \Rightarrow x + y \ge 2$, suy ra $x^3 + y^3 \ge 2$; $x^2 + y^2 \ge 2$.

Chứng minh BĐT $\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} \ge \sqrt{(a_1 + a_2)^2 + (b_1 + b_2)^2}$, từ đó suy ra

$$P = \sqrt{x^6 + 3y^4} + \sqrt{y^6 + 3x^4} \ge \sqrt{(x^3 + y^3)^2 + 3(x^2 + y^2)^2} \ge 4.$$

Ta được $\min P = 4$ khi $x = y = 1$. $\square$

**Câu VIa.** 1) Giả sử $A(a; 0)$, $B(0; b)$ ($a > 0, b > 0$). PT đường thẳng $AB$: $\dfrac{x}{a} + \dfrac{y}{b} = 1$. Điểm $M(1; 2) \in AB \Rightarrow \dfrac{1}{a} + \dfrac{2}{b} = 1$.

Áp dụng BĐT Cauchy có $1 = \dfrac{1}{a} + \dfrac{2}{b} \ge \dfrac{2\sqrt{2}}{\sqrt{ab}}$, suy ra $S_{OAB} = \dfrac{1}{2}ab \ge 4$. PT đường thẳng phải tìm là $\dfrac{x}{2} + \dfrac{y}{4} = 1$. $\square$

2) PT đường thẳng $(d): \begin{cases} x = 3 + t \\ y = 1 + 2t \\ z = -t \end{cases} \; (t \in \mathbb{R})$.

Vì $M \in (d)$ nên $M(3 + t; 1 + 2t; -t)$. Ta có $MA^2 + MB^2 = 12t^2 + 24t + 74 = 12(t + 1)^2 + 62 \ge 62$. $\min Q = 62$ khi $t = -1$. *Đáp số:* $M(2; -1; 1)$. $\square$

**Câu VIIa.** BĐT đã cho tương đương với $\ln x - \ln(4 - x) - x < \ln y - \ln(4 - y) - y$ $(1)$.

Xét hàm số $f(t) = \ln t - \ln(4 - t) - t \; (0 < t < 4)$, có $f'(t) = \dfrac{1}{t} + \dfrac{1}{4 - t} - 1 = \dfrac{(t - 2)^2}{t(4 - t)} \ge 0 \; (0 < t < 4)$.

Hàm số $f(t)$ đồng biến trên $(0; 4)$, suy ra BĐT $(1)$. $\square$

**Câu VIb.** 1) Giả sử vectơ pháp tuyến của $AC$ là $\overrightarrow{n_{AC}} = (a; b)$. Có $\overrightarrow{n_{AB}} = (2; 1)$, $\overrightarrow{n_{BC}} = (1; 4)$; $B(1; -1)$.

$$\cos B = \cos C \Rightarrow \frac{|\overrightarrow{n_{AB}} \cdot \overrightarrow{n_{BC}}|}{|\overrightarrow{n_{AB}}| \cdot |\overrightarrow{n_{BC}}|} = \frac{|\overrightarrow{n_{AC}} \cdot \overrightarrow{n_{BC}}|}{|\overrightarrow{n_{AC}}| \cdot |\overrightarrow{n_{BC}}|},$$

suy ra $31a^2 - 40ab - 44b^2 = 0$. Tìm được $\overrightarrow{n_{AC}} = (-22; 31)$. PT đường cao qua đỉnh $B$ là $31x + 22y - 9 = 0$. $\square$

2) Mặt cầu $(C)$ có tâm $I(4; 2; 1)$, bán kính $R = 3$; $\overrightarrow{u_d} = (2; -2; 1)$. Giả sử $\overrightarrow{n_P} = (a; b; c)$; $\overrightarrow{n_P} \perp \overrightarrow{u_d} \Rightarrow 2a - 2b + c = 0$ $(1)$.

Điểm $A(1; -1; 1) \in d \Rightarrow A \in (P)$, ta được PT $a(x - 1) + b(y + 1) + c(z - 1) = 0$; $(P)$ tiếp xúc $(C)$ khi $d(I; P) = 3 \Leftrightarrow 2ab = c^2$ $(2)$.

Từ $(1)$ và $(2)$ tìm được $(P_1): 2x + y - 2z + 1 = 0$; $(P_2): x + 2y + 2z - 1 = 0$.

**Câu VIIb.** Giả sử $z = x + yi$. Từ giả thiết có

$$|x + 1 + (y - 5)i| = |x + 3 - (y + 1)i| \Leftrightarrow (x + 1)^2 + (y - 5)^2 = (x + 3)^2 + (y + 1)^2 \Leftrightarrow x + 3y = 4;$$

ta có $16 = (x + 3y)^2 \le 10(x^2 + y^2) = 10|z|^2$. Số phức có môđun nhỏ nhất là $z = \dfrac{2}{5} + \dfrac{6}{5}i$. $\square$
