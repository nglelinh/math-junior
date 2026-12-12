---
layout: thtt_article
title: "Hướng dẫn giải Đề số 7"
slug: "05-huong-dan-giai-de-so-7"
section: "Thử sức trước kì thi"
author: "Nguyễn Văn Thông (GV THPT chuyên Lê Quý Đôn, Đà Nẵng)"
issue: 455
month: "05"
year: 2015
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/455/05-huong-dan-giai-de-so-7/
---

**Câu 1.**
a) Bạn đọc tự giải.
b) Gọi $M(x_0, y_0) \in (H)$ là tiếp điểm, khi đó $y'(x_0) = -\dfrac{3}{(x_0 - 2)^2}$. Từ giả thiết suy ra:

$$\frac{-3}{(x_0 - 2)^2} = -3 \Leftrightarrow x_0 \in \{1; 3\}.$$

Có hai tiếp tuyến cần tìm với phương trình lần lượt là: $y = -3x + 1$ và $y = -3x + 13$.

**Câu 2.** ĐK: $x \in \mathbb{R} \setminus \{0; 1\}$. Phương trình đã cho tương đương với:

$$\log_5 |x| + \log_5 |x - 1| = \log_5 2 \Leftrightarrow \log_5 |x^2 - x| = \log_5 2 \Leftrightarrow |x^2 - x| = 2.$$

- TH1: $x^2 - x = 2 \Leftrightarrow x \in \{-1; 2\}$.
- TH2: $x^2 - x = -2$ (vô nghiệm).

**Câu 3.** Đặt $t = \ln x \Rightarrow dt = \dfrac{dx}{x}$; với $x = e^2 \Rightarrow t = 2$, $x = e^3 \Rightarrow t = 3$.

$$I = \int_2^3 \frac{t - 4}{1 - t^2}\,dt = -\frac{3}{2}\int_2^3 \frac{dt}{1 - t} - \frac{5}{2}\int_2^3 \frac{dt}{1 + t} = \left.-\frac{3}{2}\ln|1 - t|\right|_2^3 - \left.\frac{5}{2}\ln|1 + t|\right|_2^3 = -\frac{13}{2}\ln 2 + \frac{5}{2}\ln 3.$$

**Câu 4.** Số cách chọn $6$ quả cầu bất kì trong hộp là $C_{12}^6$. Chọn $3$ quả cầu trắng trong $6$ quả có $C_6^3$ cách; chọn $2$ quả đỏ trong $4$ quả có $C_4^2$ cách; chọn $1$ quả đen trong $2$ quả có $C_2^1$ cách. Xác suất cần tìm là:

$$\frac{C_6^3 \cdot C_4^2 \cdot C_2^1}{C_{12}^6} = \frac{20}{77}.$$

**Câu 5.** Ta có $\overrightarrow{AB} = (2; -2; -3)$, $\overrightarrow{AC} = (4; 0; 6)$, $\overrightarrow{AD} = (-1; -5; 1)$, $[\overrightarrow{AB}, \overrightarrow{AC}] = (-12; -24; 8) \Rightarrow [\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD} = 140 \neq 0$. Vậy $A, B, C, D$ là bốn đỉnh của một khối tứ diện và $V_{ABCD} = \dfrac{1}{6}\left|[\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD}\right| = \dfrac{70}{3}$ (đvtt).

**Câu 6.** Gọi $K$ là trung điểm $A'B'$, vì $\triangle C'A'B'$ cân tại $C'$ nên $C'K \perp (ABB'A')$ và $\widehat{C'BK} = 60^\circ$. Ta có $BK = \sqrt{B'K^2 + BB'^2} = \sqrt{\dfrac{a^2}{4} + a^2} = \dfrac{a\sqrt{5}}{2} \Rightarrow C'K = \dfrac{a\sqrt{15}}{2}$. Vậy $S_{C'A'B'} = \dfrac{1}{2}C'K \cdot A'B' = \dfrac{a^2\sqrt{15}}{4}$, do đó $V_{ABC.A'B'C'} = \dfrac{a^3\sqrt{15}}{4}$.

Gọi $S$ là giao điểm của $NP$ và $BB'$; qua $S$ vẽ đường thẳng song song với $BK$ cắt $AB$ tại $T$, $AM$ tại $R$ và $A'B'$ tại $U$; gọi $I$ là giao điểm của $AM$ và $A'B'$. Hai tam giác $ABM$ và $BB'K$ bằng nhau nên $\widehat{BAM} = \widehat{KBB'} \Rightarrow AM \perp BK \Rightarrow AM \perp (BC'K) \Rightarrow AM \perp (NSR) \Rightarrow d(AM, NP) = d(R, NS)$.

Ta có $\dfrac{BT}{B'U} = \dfrac{SB}{SB'} = \dfrac{1}{3} \Rightarrow BT = KU = \dfrac{1}{4}BA \Rightarrow PT = \dfrac{1}{2}C'K = \dfrac{a\sqrt{15}}{4}$; $\dfrac{RT}{RU} = \dfrac{TA}{UI} = \dfrac{TA}{B'I + UB'} = \dfrac{3}{7} \Rightarrow \dfrac{SR}{ST} = 1 + \dfrac{TR}{ST} = \dfrac{8}{5}$; $TS = \dfrac{1}{2}BK = \dfrac{a\sqrt{5}}{4}$. Kẻ $TH \perp NS$, vì $TP \parallel C'K \Rightarrow TP \perp (ABA'B') \Rightarrow TP \perp ST$, nên $\dfrac{1}{TH^2} = \dfrac{1}{TP^2} + \dfrac{1}{TS^2} \Rightarrow d(T, SN) = TH = \dfrac{a\sqrt{15}}{8} \Rightarrow d(R, NS) = \dfrac{SR}{ST}d(T, NS) = \dfrac{a\sqrt{15}}{5}$.

*Cách giải tọa độ cho Câu 6:* Vẽ tia $Kt \perp A'B'$ cùng chiều với $\overrightarrow{A'A}$. Chọn hệ trục tọa độ $(K; \overrightarrow{KC'}, \overrightarrow{KA'}, \overrightarrow{Kt})$ thì $B'\left(0; -\dfrac{a}{2}; 0\right)$, $B\left(0; -\dfrac{a}{2}; a\right)$, $C\left(\dfrac{a\sqrt{15}}{2}; 0; a\right)$, $C'\left(\dfrac{a\sqrt{15}}{2}; 0; 0\right)$, $A\left(0; \dfrac{a}{2}; a\right) \Rightarrow M\left(0; -\dfrac{a}{2}; \dfrac{a}{2}\right)$, $N\left(\dfrac{a\sqrt{15}}{2}; 0; \dfrac{a}{2}\right)$, $P\left(\dfrac{a\sqrt{15}}{4}; -\dfrac{a}{4}; a\right)$. Suy ra $\overrightarrow{C'B} = \left(-\dfrac{a\sqrt{15}}{2}; -\dfrac{a}{2}; a\right)$, $\overrightarrow{AM} = \left(0; -a; -\dfrac{a}{2}\right)$, $\overrightarrow{MN} = \left(\dfrac{a\sqrt{15}}{2}; \dfrac{a}{2}; 0\right)$. Vậy:

$$d(AM, NP) = \frac{\left|[\overrightarrow{AM}, \overrightarrow{C'B}] \cdot \overrightarrow{MN}\right|}{\left|[\overrightarrow{AM}, \overrightarrow{C'B}]\right|} = \frac{a\sqrt{15}}{5}.$$

**Câu 7.** Gọi $d$ là đường thẳng qua $M$ song song với $AB$; $N = d \cap BD$, $H$ là trung điểm $MN$, $I$ là tâm hình chữ nhật $ABCD$ và $P = IH \cap AB$. Tọa độ $B$ thỏa mãn $\begin{cases} x - y - 1 = 0 \\ x - 3y + 5 = 0 \end{cases} \Leftrightarrow B(4; 3)$. Phương trình $MN$: $x - 3y + 15 = 0 \Rightarrow N(9; 8)$, suy ra $H(0; 5) \Rightarrow$ PT $HI$: $3x + y - 5 = 0 \Rightarrow I\left(\dfrac{3}{2}; \dfrac{1}{2}\right)$. Do $B, D$ đối xứng qua $I$ nên $D(-1; -2)$. Ta có $P(1; 2)$ là trung điểm $AB$ nên $A(-2; 1)$, suy ra $C(5; 0)$.

**Câu 8.** ĐK: $x + y \ge 0, y \ge 0$.
- TH1: $y = 0$ không thỏa mãn hệ.
- TH2: $y > 0$: phương trình đầu tương đương với

$$x^2 + xy - 2y^2 + \sqrt{x + y} - \sqrt{2y} = 0 \Leftrightarrow (x - y)\left(x + 2y + \frac{1}{\sqrt{x + y} + \sqrt{2y}}\right) = 0 \Rightarrow x = y.$$

Thay vào phương trình thứ hai ta được:

$$x^3 - 5x^2 + 14x - 4 = 6\sqrt[3]{x^2 - x + 1} \Leftrightarrow (x + 1)^3 + 3(x + 1) = (8x^2 - 8x + 8) + 3\sqrt[3]{8x^2 - 8x + 8}. \tag{*}$$

Đặt $f(t) = t^3 + 3t$ có $f'(t) = 3t^2 + 3 > 0, \forall t \in \mathbb{R}$. Phương trình $(*)$ có dạng $f(x + 1) = f\left(\sqrt[3]{8x^2 - 8x + 8}\right) \Rightarrow x + 1 = \sqrt[3]{8x^2 - 8x + 8} \Rightarrow x = 1$. Hệ có nghiệm $(x; y) = (1; 1)$.

**Câu 9.** Vì $b = \dfrac{a + c}{1 - ac}$ nên:

$$\frac{2}{a^2 + 1} - \frac{2}{b^2 + 1} = 2\left[\frac{1}{a^2 + 1} - \frac{(1 - ac)^2}{(a^2 + 1)(c^2 + 1)}\right] = \frac{2c[c(1 - a^2) + 2a]}{(a^2 + 1)(c^2 + 1)} \le \frac{2c\sqrt{(1 - a^2)^2 + 4a^2}}{(a^2 + 1)\sqrt{c^2 + 1}} = \frac{2c}{\sqrt{c^2 + 1}}.$$

Đặt $t = \dfrac{c}{\sqrt{c^2 + 1}} \in (0; 1) \Rightarrow c^2 = \dfrac{t^2}{1 - t^2}$. Khi đó:

$$P \le -2t + \frac{3t}{\dfrac{t^2}{1 - t^2} + 1} = -2t + 3t(1 - t^2) = -3t^3 + t = f(t).$$

Khảo sát $f(t)$ suy ra $\max P = \max f(t) = f\left(\dfrac{1}{3}\right) = \dfrac{2}{9}$, đạt được khi $t = \dfrac{1}{3}$, tức $c = \dfrac{\sqrt{2}}{4}, a = \dfrac{\sqrt{2}}{2}, b = \sqrt{2}$.
