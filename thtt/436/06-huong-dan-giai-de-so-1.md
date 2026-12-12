---
layout: thtt_article
title: "Hướng dẫn giải Đề số 1"
slug: "06-huong-dan-giai-de-so-1"
section: "Thử sức trước kì thi"
author: "Trần Quốc Luật (GV THPT chuyên Hà Tĩnh)"
issue: 436
month: "10"
year: 2013
magazine_pages: "10, tiếp tr. 30"
pages: "10, 30"
lang: vi
permalink: /thtt/436/06-huong-dan-giai-de-so-1/
---

**Câu 1.**

1) Bạn đọc tự giải.
2) Giả sử $M\left(m; \dfrac{m}{1 - m}\right)$ ($m \ne 1$). PT tiếp tuyến $\Delta$ tại $M$ là $x - (1 - m)^2 y - m^2 = 0$. Khi đó $A(m^2; 0); \; B\left(0; \dfrac{-m^2}{(1 - m)^2}\right)$. Để $M$ là trung điểm của đoạn thẳng $AB$ thì $m \ne 0, \; m^2 = 2m, \; \dfrac{-m^2}{(1 - m)^2} = \dfrac{2m}{1 - m}$. Do đó $m = 2$. Vậy PT $\Delta : x - y - 4 = 0$.

**Câu 2.** ĐK $\sin x \ne 0$. Nhân cả hai vế với $\sin^2 x$, ta được PT

$$\cos x\left(\sin x \cos x + \frac{\sin^2 x}{1 - \cos x} - \sin x\right) = 0 \Leftrightarrow \cos x(\sin x \cos x + 1 + \cos x - \sin x) = 0.$$

*Đáp số.* $x = \dfrac{\pi}{2} + k\pi, \; k \in \mathbb{Z}$.

**Câu 3.** ĐK $y \ge 0; \; 0 \le x \le 2$. Viết lại PT thứ hai của hệ dưới dạng $(x^3 - 2\sqrt{y})(3x - 2\sqrt{y}) = 0$.

Với $x^3 = 2\sqrt{y}$ thì $x = 2$. Với $3x = 2\sqrt{y}$ ta có $x^3 - 3x = \sqrt{4 - x^2}$. Đặt $x = 2\cos t, \; t \in \left[0; \dfrac{\pi}{2}\right]$ ta được PT $2\cos 3t = 2\sin t \Rightarrow t = \dfrac{\pi}{8} \in \left[0; \dfrac{\pi}{2}\right]$.

Vậy $(x; y) \in \left\{(2; 16); \; \left(2\cos\dfrac{\pi}{8}; \; 9\cos^2\dfrac{\pi}{8}\right)\right\}$.

**Câu 4.** Ta có

$$L_1 = \lim_{x \to 0} \frac{\ln(2 - \cos^2 x)}{\sin^2 x} = \lim_{x \to 0} \frac{\ln(1 + \sin^2 x)}{\sin^2 x} = 1 \quad (\text{do } \sin x \to 0);$$

$$L_2 = \lim_{x \to 0} \frac{\sin^2 x}{x^2} = 1 \quad \text{và} \quad L_3 = \lim_{x \to 0} \frac{x^2}{x(e^x - 1)} = \lim_{x \to 0} \frac{x}{e^x - 1} = 1$$

đều là các giới hạn hữu hạn. Vậy $L = L_1 \cdot L_2 \cdot L_3 = 1$.

**Câu 5.** Tam giác $C'CA$ cân ($\widehat{BAC} = 30^\circ$) nên $B'C = a\sqrt{3}; \; CC' = 2a$. Chú ý $BB' \perp CC'$, từ đó $BC = a\sqrt{3}; \; BC' = a, \; AB = 3a$. Gọi $I$ là giao điểm của $BB'$ và $CC'$; $J$ là hình chiếu của $I$ trên $B'C'$; $G, G'$ lần lượt là trọng tâm các tam giác $SBC, IBC$. Ta tính được $IJ = \dfrac{a\sqrt{3}}{4}$. Mặt khác $(SIJ) \perp B'C'$ nên $\widehat{SJI} = 60^\circ \Rightarrow SI = \dfrac{3a}{4}$. Do vậy

$$V_{S.ABC} = \frac{1}{3} SI \cdot S_{ABC} = \frac{3\sqrt{3}a^3}{8}.$$

Từ định lí Thales có $GG' = \dfrac{a}{4}$. Chú ý $IG' \parallel B'C$ nên ba điểm $I, J, G'$ thẳng hàng. Do đó $G'J = G'I + IJ = \dfrac{7\sqrt{3}a}{12}$. Mặt khác $(GG'J) \perp B'C'$ nên

$$d(G; B'C') = GJ = \sqrt{GG'^2 + G'J^2} = \frac{\sqrt{39}a}{6}.$$

**Câu 6.** Với $x^2 + y^2 + z^2 = 3$, ta có

$$Q = \frac{32}{\sqrt{2\bigl(9 - (x^4 + y^4 + z^4)\bigr) + 4}} + \frac{(x + y + z)^2 - 1}{2(x + y + z)}.$$

Áp dụng bất đẳng thức Cauchy ta có $x^4 + x + x \ge 3x^2$. Tương tự đi đến $x^4 + y^4 + z^4 \ge 9 - 2(x + y + z)$.

Suy ra $Q \ge \dfrac{32}{\sqrt{4(x + y + z) + 4}} + \dfrac{(x + y + z)^2 - 1}{2(x + y + z)}$.

Đặt $x + y + z = t \in [\sqrt{3}; 3]$ thì $Q \ge f(t)$, trong đó $f(t) = \dfrac{16}{\sqrt{t + 1}} + \dfrac{t^2 - 1}{2t}, \; t \in [\sqrt{3}; 3]$.

Ta có $f'(t) = \dfrac{1}{2t^2} + \dfrac{1}{2} - \dfrac{8}{\sqrt{(t + 1)^3}} \le \dfrac{1}{6} + \dfrac{1}{2} - \dfrac{8}{\sqrt{4^3}} < 0, \; \forall t \in [\sqrt{3}; 3]$. Do đó $Q \ge f(t) \ge f(3) = \dfrac{28}{3}$.

Khi $x = y = z = 1$ thì $Q = \dfrac{28}{3}$. Vậy GTNN của $Q$ là $\dfrac{28}{3}$.

**Câu 7a.** *Đáp số.* Bài toán có hai nghiệm hình $B(5; 25); \; C(17; 41); \; D(5; 5)$ hoặc $B(5; 25); \; C(5; 5); \; D(17; 41)$.

**Câu 8a.** *Đáp số.* $C(-4; -3; 0)$ hoặc $C(-7; -3; -3)$.

**Câu 9a.** Gọi $A_i$ là biến cố: "Bắn trúng ở lần thứ $i$". Ta có xác suất cần tìm là

$$P = P(A_1 \overline{A_2} \overline{A_3}) + P(\overline{A_1} A_2 \overline{A_3}) + P(\overline{A_1} \overline{A_2} A_3) = 3 \cdot 0,2 \cdot 0,8^2 = \frac{48}{125}.$$

**Câu 7b.** Ta thấy $A \in (C)$ và $AB = AC$. Kẻ đường kính $AA'$ của $(C)$, gọi $H = AA' \cap BC$ thì $AH = \dfrac{R'^2}{4}$, với $R' \in (0; 4)$ là bán kính của $(C')$. Do đó $HC = \sqrt{R'^2 - \dfrac{R'^4}{16}}$ nên $S_{ABC} = \dfrac{R'^2}{4}\sqrt{R'^2 - \dfrac{R'^4}{16}}$. Đặt $x = \dfrac{R'^2}{4} \in (0; 4)$ thì

$$S_{ABC} = 3\sqrt{3}\sqrt{\frac{x}{3}\cdot\frac{x}{3}\cdot\frac{x}{3}(4 - x)} \le 3\sqrt{3}$$

(theo BĐT Cauchy cho 4 số dương). $\max S = 3\sqrt{3}$ khi $R' = 2\sqrt{3}$. Vậy PT đường tròn $(C')$ là $(x - 1)^2 + (y - 2)^2 = 12$.

**Câu 8b.** *Đáp số.* $C\left(\dfrac{1}{2}; 0; -3\right); \; C\left(\dfrac{5}{3}; \dfrac{7}{6}; \dfrac{-11}{6}\right)$.

**Câu 9b.** Đặt $n^2 = t$ ($t > 0$) theo bài ra ta có $\dfrac{120}{(t - 4)(t - 1)} - \dfrac{8}{t - 1} = 2 \Rightarrow t = 9$, nên $n = 3$. Khi đó

$$P(x) = \left(x^{\frac{2}{3}} + (-1)x^{-1}\right)^6 = \sum_{i=0}^6 C_6^i (-1)^i x^{\frac{2(6 - i)}{3} - i}.$$

Số hạng chứa $x^4$ là $C_6^0 (-1)^0 x^4 = x^4$.
