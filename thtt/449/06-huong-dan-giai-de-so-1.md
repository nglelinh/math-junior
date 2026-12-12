---
layout: thtt_article
title: "Hướng dẫn giải Đề số 1"
slug: "06-huong-dan-giai-de-so-1"
section: "Thử sức trước kì thi"
author: "Trần Quốc Luật (GV THPT chuyên Hà Tĩnh)"
issue: 449
month: "11"
year: 2014
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/449/06-huong-dan-giai-de-so-1/
---

**Câu 1.** b) Ta có $d: y = -x + m$ ($m \ne 2$) và $I(-1; 1)$.
PT hoành độ giao điểm của $(H)$ và $d$ là
$$\frac{x - 1}{x + 1} = -x + m \Leftrightarrow x^2 + (2 - m)x - (m + 1) = 0 \tag{1}$$
(do $x = -1$ không thỏa mãn).
Ta có $\Delta = m^2 + 8 > 0,\,\forall m$ nên $(H)$ và $d$ luôn cắt nhau tại 2 điểm $A, B$ với $A(x_1; -x_1 + m)$, $B(x_2; -x_2 + m)$ trong đó $x_1, x_2$ là 2 nghiệm của PT (1) thỏa mãn $x_1 + x_2 = m - 2;\, x_1 x_2 = -m - 1$.
Từ $S_{IAB} = 2\sqrt{3} \Rightarrow d(I; d)\cdot AB = 4\sqrt{3}$
$$\Leftrightarrow \frac{|m|}{\sqrt{2}}\sqrt{2(x_1 - x_2)^2} = 4\sqrt{3} \Leftrightarrow m^2(m^2 + 8) = 48 \Leftrightarrow m = -2 \text{ (do } m \ne 2\text{)}.$$

**Câu 2.** ĐK: $\cos x \cdot \cos\dfrac{x}{2} \ne 0$. PT đã cho tương đương với
$$\frac{\cos 2x}{\cos x} + \frac{\sin x}{\cos x} = 2\sin x + 1 \Leftrightarrow \cos 2x - \sin 2x = \cos x - \sin x \Leftrightarrow \cos\left(2x + \frac{\pi}{4}\right) = \cos\left(x + \frac{\pi}{4}\right).$$
*Đáp số:* $x = k2\pi;\, x = -\dfrac{\pi}{6} + k\dfrac{2\pi}{3},\, k \in \mathbb{Z}$.

**Câu 3.** Ta có
$$L = \lim_{x \to 0} \frac{\sqrt[3]{1 + 3x} - (1 + x) + x(1 - \sqrt{1 - x})}{x^3 + x^2}$$
$$= \lim_{x \to 0} \left[\frac{-x - 3}{(x + 1)\left(\sqrt[3]{(1 + 3x)^2} + (1 + x)\sqrt[3]{1 + 3x} + (1 + x)^2\right)} + \frac{1}{(x + 1)(1 + \sqrt{1 - x})}\right] = \frac{-1}{2}.$$

**Câu 4.** a) Gọi số cặp vợ chồng là $n$ ($n \ge 2$). Ta có số lượng cái bắt tay là $C_{2n}^2 - n = 2n(n - 1)$ (do mỗi cách chọn 2 người trong $2n$ người thì có 1 cặp bắt tay và mỗi người không bắt tay vợ/chồng mình). Ta có $2n(n - 1) = 40 \Leftrightarrow n = 5$.

b) Ta có $P(x) = \displaystyle\sum_{k=0}^n C_n^k (-1)^{n-k} 2^k x^{\frac{5n - 11k}{2}}$. Theo bài ra $2C_n^1(-1)^{n-1} + 4C_n^2(-1)^{n-2} = 2^n$. Do $2^n > 0$ và $4C_n^2 > 2C_n^1$ nên $n$ chẵn. Khi đó $n = 2k$ ($k \in \mathbb{N}^*$). Thay vào được $\dfrac{k(k - 1)}{2} = 2^{2k - 4}$.
Suy ra $k = 2 \Leftrightarrow n = 4$. Hệ số của số hạng thứ 4 cần tìm là $-32$.

**Câu 5.** Ta có $C(0; 0; c)$ với $c > 0$. Do $BC = CA = AB$ nên $c^2 + 9 = 18 \Leftrightarrow c = 3$. Gọi $G$ là tâm $\triangle ABC$ ta có $G(1; 1; 1)$. PT đường thẳng $\Delta$ đi qua $G$ và vuông góc với $(ABC)$ là $\dfrac{x - 1}{1} = \dfrac{y - 1}{1} = \dfrac{z - 1}{1}$. Vì $S \in \Delta$ nên $S(s; s; s)$.
Ta có $\dfrac{1}{3}SG \cdot S(ABC) = 9 \Leftrightarrow SG = 2\sqrt{3} \Leftrightarrow s = 3$ hoặc $s = -1$. Do vậy $S(3; 3; 3);\, S(-1; -1; -1)$.

**Câu 6.** Ta có $0 < SB^2 - SA^2 = HB^2 - HA^2 < AB^2$ nên tam giác $SAB$ vuông tại $S$. Đặt $HA = HO = x$ ta có $OB = 2x$. Theo định lí côsin ta có $BH = x\sqrt{7};\, BC = 2x\sqrt{3}$. Ta có
$$SA^2 + SB^2 = AB^2 \Leftrightarrow a^2 + a^2 - x^2 + 7x^2 = 12x^2 \Leftrightarrow x = \frac{a}{\sqrt{3}}.$$
Khi đó $V_{S.ABC} = \dfrac{1}{3} \cdot \dfrac{\sqrt{2}}{\sqrt{3}}a \cdot \dfrac{\sqrt{3}}{4}\cdot 4a^2 = \dfrac{\sqrt{2}}{3}a^3$.

Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $SAC$ thì $I$ là trung điểm của $AC$. Do $HI \parallel OC$ nên $d_{(I; (SCO))} = d_{(H; (SCO))} = HL$ trong đó $K, L$ lần lượt là hình chiếu của $H$ trên các đường thẳng $CO$ và $SK$. Ta có $HK = \dfrac{a}{\sqrt{3}}\cdot\dfrac{\sqrt{3}}{2} = \dfrac{a}{2}$;
$$d_{(I; (SCO))} = HL = \frac{HK \cdot HS}{\sqrt{HK^2 + HS^2}} = \frac{\sqrt{22}}{11}a.$$

**Câu 7.** Do tam giác $ABC$ vuông tại $A$ có $H \in (C)$ và $CA$ là tiếp tuyến của $(C)$ nên $B \in (C)$. Ta có
$$AC = \frac{2S_{ABC}}{AB} = \frac{2}{\sqrt{3}} \text{ nên } BH = \frac{BA^2}{\sqrt{AB^2 + AC^2}} = \sqrt{3}.$$
Giả sử $B(a; b)$ ($b > 0$). Khi đó $\begin{cases} BI = 1 \\ BH = \sqrt{3} \end{cases} \Leftrightarrow \begin{cases} (a - 1)^2 + b^2 = 1 \\ (a - 2)^2 + b^2 = 3 \end{cases} \Leftrightarrow a = \dfrac{1}{2};\, b = \dfrac{\sqrt{3}}{2}$. Vậy $B\left(\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$.

**Câu 8.** ĐK: $y \ge 1;\, x^3 - x^2 + 1 \ge 0$. PT thứ nhất của hệ tương đương với
$$(x + \sqrt[3]{x})^2 + (y\sqrt{y - 1})^2 = 2(x + \sqrt[3]{x})y\sqrt{y - 1} \Leftrightarrow x + \sqrt[3]{x} = \sqrt{(y - 1)^3} + \sqrt{y - 1}$$
$$\Leftrightarrow \sqrt[3]{x} = \sqrt{y - 1} \Leftrightarrow \begin{cases} x \ge 0 \\ x^2 = (y - 1)^3. \end{cases}$$
PT thứ hai của hệ trở thành
$$x^4 + \sqrt{x^3 - x^2 + 1} = x^3 + 1 \Leftrightarrow x^4 - x^3 + x^2 - 1 + \sqrt{x^3 - x^2 + 1} - x^2 = 0$$
$$\Leftrightarrow (x^4 - x^3 + x^2 - 1)\left(1 - \frac{1}{\sqrt{x^3 - x^2 + 1} + x^2}\right) = 0 \Leftrightarrow \left[\begin{array}{l} (x - 1)(x^3 + x + 1) = 0 \\ \sqrt{x^3 - x^2 + 1} = 1 - x^2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 0 \end{array}\right. \text{ (do } x \ge 0\text{)}.$$
*Đáp số:* $(x; y) = (0; 1);\, (x; y) = (1; 2)$.

**Câu 9.** Ta có
$$\frac{a^2}{\frac{1}{2}} + \frac{b^2}{\frac{1}{3}} + \frac{c^2}{\frac{1}{6}} \ge \frac{(a + b + c)^2}{\frac{1}{2} + \frac{1}{3} + \frac{1}{6}} \Rightarrow a^2 + 3c^2 + 28 = 3a^2 + 2b^2 + 5c^2 \ge 2(a + b)(a + c).$$
Mặt khác
$$\frac{4a}{a^2 + bc + 7} = \frac{8a}{2a^2 + a^2 + (b + c)^2} \le \frac{8a}{2a^2 + 2a(b + c)} = \frac{4}{a + b + c} \le \frac{2}{\sqrt{a(b + c)}}.$$
Do vậy
$$P \le \frac{2}{a + b} - \frac{5}{(a + b)^2} + \frac{2}{\sqrt{a(b + c)}} - \frac{3}{a(b + c)} = \frac{1}{5} - 5\left(\frac{1}{a + b} - \frac{1}{5}\right)^2 + \frac{1}{3} - 3\left(\frac{1}{\sqrt{a(b + c)}} - \frac{1}{3}\right)^2 \le \frac{8}{15}.$$
Khi $a = 3;\, b = 2;\, c = 1$ thì $P = \dfrac{8}{15}$. Vậy $\max P = \dfrac{8}{15}$.
