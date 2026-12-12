---
layout: thtt_article
title: "Hướng dẫn giải Đề số 4"
slug: "06-huong-dan-giai-de-so-4"
section: "Thử sức trước kì thi"
author: "Trần Quốc Luật (GV THPT chuyên Hà Tĩnh)"
issue: 463
month: "01"
year: 2016
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/463/06-huong-dan-giai-de-so-4/
---

**Câu 1.** Bạn đọc tự giải.

**Câu 2.** Ta có $A(0; 2)$; $B(b; b^3 - 2b^2 - b + 2)$ với $b \ne 0$. Yêu cầu bài toán tương đương với:

$$\begin{aligned}
b^2 + (b^3 - 2b^2 - b)^2 = 5 &\Leftrightarrow b^6 - 4b^5 + 2b^4 + 4b^3 + 2b^2 - 5 = 0 \\
&\Leftrightarrow (b^2 - 1)(b^4 - 4b^3 + 3b^2 + 5) = 0.
\end{aligned}$$

Do $b^4 - 4b^3 + 3b^2 + 5 = (b^2 - 2b)^2 + 5 - b^2 > 0$ vì $b^2 \le 5$, nên $b = \pm 1$. Khi đó $AB: y = 2x + 2$ hoặc $AB: y = -2x + 2$.

**Câu 3.**

a) Đặt $P(x) = \left(\dfrac{1}{\sqrt{x}} - n\sqrt[3]{x}\right)^{15}$ thì tổng các hệ số trong khai triển bằng $P(1) = (1 - n)^{15}$.

Theo bài ra $(1 - n)^{15} = 0 \Leftrightarrow n = 1$. Khi đó

$$P(x) = \left(\frac{1}{\sqrt{x}} - \sqrt[3]{x}\right)^{15} = \sum_{k=0}^{15} C_{15}^k (-1)^{15-k} x^{\frac{-k}{2} + \frac{15-k}{3}}.$$

Số hạng không chứa $x$ tương đương với $\dfrac{-k}{2} + \dfrac{15 - k}{3} = 0 \Leftrightarrow k = 6$.

Do vậy số hạng không chứa $x$ trong $P(x)$ là $C_{15}^6 (-1)^{15-6} = -5005$.

b) ĐK: $x > 0$. Phương trình tương đương với:

$$3^{\log_2 x} + \frac{9}{3^{\log_2 x}} = 10 \Leftrightarrow (3^{\log_2 x} - 9)(3^{\log_2 x} - 1) = 0 \Leftrightarrow \left[\begin{aligned} x &= 1 \\ x &= 4. \end{aligned}\right.$$

**Câu 4.** Ta có:

$$I = \lim_{x \to 0} \frac{e^x - \cos x}{x} = \lim_{x \to 0} \frac{e^x - 1 + 2\sin^2 \dfrac{x}{2}}{x} = 1,$$

do $\lim_{x \to 0} \dfrac{x}{4} \cdot \left(\dfrac{\sin \frac{x}{2}}{\frac{x}{2}}\right)^2 = 0$.

**Câu 5.**

a) Ta có $\sin 2\alpha \ne 0$ và

$$A = \frac{\sin \alpha}{\cos \alpha} + \frac{\cos 2\alpha}{\sin 2\alpha} = \frac{\cos(2\alpha - \alpha)}{\cos \alpha \sin 2\alpha} = \frac{1}{1 - (\cos \alpha - \sin \alpha)^2} = \frac{5}{4}.$$

b) Từ bài ra, xác suất hoàng tử bắn trúng thỏ ở $20, 30$ và $50$ mét lần lượt là $\dfrac{1}{2}, \dfrac{1}{3}$ và $\dfrac{1}{5}$. Do đó xác suất cần tìm là:

$$P = \frac{1}{2} + \frac{1}{2}\cdot\frac{1}{3} + \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{1}{5} = \frac{11}{15}.$$

**Câu 6.** Mặt cầu $(S_1)$ có tâm $I_1(0; 0; 0)$, bán kính $R_1 = \sqrt{5}$; mặt cầu $(S_2)$ có tâm $I_2(0; 3; 4)$, bán kính $R_2 = 2\sqrt{10}$. Do đó $\overrightarrow{I_1 I_2} = (0; 3; 4)$.

Ta thấy $A(0; 1; -2)$ là một điểm chung của $(S_1)$ và $(S_2)$. Gọi $(Q)$ là mặt phẳng qua $A$ và vuông góc với $I_1 I_2$, ta có $(Q): 3y + 4z + 5 = 0$. Gọi $T$ là giao điểm của $I_1 I_2$ với $(Q)$, ta tìm được $T\left(0; \dfrac{-3}{5}; \dfrac{-4}{5}\right)$. Gọi $B$ là một điểm chung bất kỳ của $(S_1)$ và $(S_2)$. Ta có $\triangle I_1 I_2 A = \triangle I_1 I_2 B$ (c.c.c) nên $TB \perp I_1 I_2$, $B \in (Q)$ và $TB = TA = 2$. Vậy $B \in (C)$ trong đó $(C)$ là đường tròn tâm $T$, bán kính $TA$ và nằm trong $(Q)$. Vậy giao tuyến của $(S_1)$ và $(S_2)$ là $(C)$. Rõ ràng $(C)$ có tâm $T\left(0; \dfrac{-3}{5}; \dfrac{-4}{5}\right)$, bán kính $R = 2$.

**Câu 7.** Đặt $H = AC \cap BD$ thì $SH \perp (ABCD)$. Dễ thấy $HB \perp BC$ và $\dfrac{HB}{HB + HD} = \dfrac{a}{a + 2a} = \dfrac{1}{3}$ nên $HB = \dfrac{a\sqrt{2}}{3}$. Do $BC \perp (SBD)$ nên từ giả thiết ta có $\widehat{SBH} = 45^\circ$. Do đó $SH = \dfrac{a\sqrt{2}}{3}$ và

$$V_{S.ABCD} = \frac{1}{3} SH \cdot S_{ABCD} = \frac{1}{3} \cdot \frac{a\sqrt{2}}{3} \cdot \frac{a(a + 2a)}{2} = \frac{a^3\sqrt{2}}{6}.$$

Do $SD \perp BC$ nên

$$d(SD; BC) = d(B; SD) = \frac{3}{2} d(H; SD) = \frac{3}{2} \cdot \frac{HS \cdot HD}{\sqrt{HS^2 + HD^2}} = \frac{a\sqrt{10}}{5}.$$

**Câu 8.** Ta có $\overrightarrow{GK} = (-3; 4)$; $\overrightarrow{GF} = (-4; -3)$ nên $\overrightarrow{GK} \cdot \overrightarrow{GF} = 0$ và $|\overrightarrow{GK}| = |\overrightarrow{GF}| = 5$. Vì vậy tam giác $KGF$ vuông cân tại $G$. Do đó $G$ là tiếp điểm của $(C)$ trên cạnh $BC$. Do $DG$ cùng vuông góc với $CK$ và $CE$ nên $C, K, E$ thẳng hàng. Ta có $EG = ED = EB$ và $\widehat{EFC} = \widehat{EAC} = 90^\circ$ nên $F$ là trung điểm của $BG$. Do vậy $B(-7; -7)$. Gọi $G'$ là điểm đối xứng với $G$ qua đường thẳng $BK$ ta có $G'(-7; 3)$ và $G' \in AB$. Chú ý $\overrightarrow{BG'} = 2\overrightarrow{G'A}$ ta có $A(-7; 8)$. Ta có $AC: y - 8 = 0$ và $BC: 3x - 4y - 7 = 0$. Vậy $B(-7; -7)$; $A(-7; 8)$; $C(13; 8)$.

**Câu 9.** Điều kiện: $-\sqrt{5} \le x \le \sqrt{5}$. Khi đó

$$\begin{aligned}
\text{BPT} &\Leftrightarrow 2(x - 2)\left[3\sqrt{5 - x^2} - (5 - x)\right] + (x + 1)\left[3\sqrt{5 + x^2} - (2x + 5)\right] < 0 \\
&\Leftrightarrow (x - 2)^2(x + 1)\left[\frac{-20}{3\sqrt{5 - x^2} + (5 - x)} + \frac{5}{3\sqrt{5 + x^2} + (2x + 5)}\right] < 0 \\
&\Leftrightarrow (x - 2)^2(x + 1)\left(3\sqrt{5 - x^2} - 12\sqrt{5 + x^2} - 9x - 15\right) < 0 \\
&\Leftrightarrow \begin{cases} x > -1 \\ x \ne 2 \end{cases} \quad \left(\text{do } 3\sqrt{5 - x^2} - 12\sqrt{5 + x^2} - 9x - 15 < 3\sqrt{5} - 12\sqrt{5} + 9\sqrt{5} - 15 < 0,\; \forall x \in [-\sqrt{5}; \sqrt{5}]\right).
\end{aligned}$$

Vậy tập nghiệm của BPT đã cho là $S = (-1; 2) \cup (2; \sqrt{5}]$.

**Câu 10.** Giả sử $x \le y \le z$. Đặt $t = x + y + z > 0$. Từ giả thiết, kết hợp BĐT Cauchy, ta có:

$$7 = \frac{x + y}{z} + z\left(\frac{1}{x} + \frac{1}{y}\right) + \frac{x}{y} + \frac{y}{x} \ge \frac{2\sqrt{xy}}{z} + \frac{2z}{\sqrt{xy}} + 2.$$

Do đó $2\sqrt{xy} \ge z$ nên $x + y \ge z$. Suy ra $(x + y - z)(y + z - x)(z + x - y) \ge 0$ hay

$$x^3 + y^3 + z^3 \le xy(x + y) + yz(y + z) + zx(z + x) - 2xyz.$$

Viết lại giả thiết dưới dạng $(x + y + z)(xy + yz + zx) = 10xyz$. Từ đây ta có $xy(x + y) + yz(y + z) + zx(z + x) = 7xyz$ và $(x + y)(y + z)(z + x) = 9xyz$.

Do đó $x^3 + y^3 + z^3 \le xy(x + y) + yz(y + z) + zx(z + x) - 2xyz = 5xyz$.

Vì vậy, chú ý rằng $(x + y + z)^3 = x^3 + y^3 + z^3 + 3(x + y)(y + z)(z + x)$ ta có:

$$x^3 + y^3 + z^3 \le \frac{5}{9}(x + y)(y + z)(z + x) \Leftrightarrow x^3 + y^3 + z^3 \le \frac{5}{32} t^3$$

và

$$xy + yz + zx = \frac{10xyz}{x + y + z} \ge \frac{5}{16} \cdot \frac{x^3 + y^3 + z^3 + 3(x + y)(y + z)(z + x)}{x + y + z} = \frac{5}{16} t^2.$$

Do vậy

$$P = \frac{3}{xy + yz + zx} - \frac{4}{x^3 + y^3 + z^3} \le \frac{48}{5t^2} - \frac{128}{5t^3} = f(t).$$

Ta có $f'(t) = \dfrac{96(4 - t)}{5t^4} = 0 \Leftrightarrow t = 4$. Lập bảng biến thiên của $f(t)$ ta thấy $f(t) \le f(4) = \dfrac{1}{5}$.

Do đó $P \le \dfrac{1}{5}$. Khi $x = y = 1;\; z = 2$ thì $P = \dfrac{1}{5}$.

Vậy $\max P = \dfrac{1}{5}$.
