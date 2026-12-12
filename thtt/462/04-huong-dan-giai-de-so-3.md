---
layout: thtt_article
title: "Hướng dẫn giải — Đề số 3"
slug: "04-huong-dan-giai-de-so-3"
section: "Thử sức trước kì thi"
author: "Nguyễn Quang Thi (GV THPT Bảo Lộc, Lâm Đồng)"
issue: 462
month: "12"
year: 2015
magazine_pages: "7–8, tiếp tr. 9"
pages: "7–8, tiếp tr. 9"
lang: vi
permalink: /thtt/462/04-huong-dan-giai-de-so-3/
---

**Câu 1.** Bạn đọc tự giải.

**Câu 2.** ĐK: $-1 \le x \le 7$. Đặt $t = \sqrt{x+1} + \sqrt{7-x}$, vì $x \in [-1; 7] \Rightarrow t \in [2\sqrt{2}; 4]$, ta có

$$\sqrt{(x+1)(7-x)} = \frac{t^2 - 8}{2}.$$

Ta tìm GTLN, GTNN của hàm số $y = -\dfrac{t^2}{2} + 3t + 4$ trên đoạn $[2\sqrt{2}; 4]$. Ta có $y' = -t + 3$, $y' = 0 \Leftrightarrow t = 3$.

Tính $y(3) = \dfrac{17}{2}$, $y(2\sqrt{2}) = 6\sqrt{2}$, $y(4) = 8$.

Vậy $\max\limits_{[-1; 7]} y(x) = \max\limits_{[2\sqrt{2}; 4]} y(t) = \dfrac{17}{2}$ khi $t = 3 \Leftrightarrow x = \dfrac{6 \pm 3\sqrt{7}}{2}$.

$\min\limits_{[-1; 7]} y(x) = \min\limits_{[2\sqrt{2}; 4]} y(t) = 8$ khi $t = 4 \Leftrightarrow x = 3$.

**Câu 3.**

1) Đặt $z = x + yi$ ($x, y \in \mathbb{R}$) $\Rightarrow \bar{z} = x - yi$.

$$|z| = |\bar{z} - 3 + 4i| \Leftrightarrow |x + yi| = |(x - 3) + (4 - y)i|$$

$$\Leftrightarrow \sqrt{x^2 + y^2} = \sqrt{(x - 3)^2 + (4 - y)^2} \Leftrightarrow 6x + 8y - 25 = 0.$$

Tập hợp những điểm biểu diễn số phức $z$ là đường thẳng có PT $6x + 8y - 25 = 0$.

2) ĐK: $x \ne -1$. Ta có $(\sqrt{5} - 2) = (\sqrt{5} + 2)^{-1}$.

$$\text{PT} \Leftrightarrow (\sqrt{5} + 2)^{x - 1} = (\sqrt{5} + 2)^{-\frac{x - 1}{x + 1}} \Leftrightarrow x - 1 = -\frac{x - 1}{x + 1}$$

$$\Leftrightarrow x - 1 + \frac{x - 1}{x + 1} = 0 \Leftrightarrow x = -2; \; x = 1.$$

**Câu 4.** Đặt $x = \sin t \Rightarrow \mathrm{d}x = \cos t\,\mathrm{d}t$, $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$. Suy ra

$$I = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\sqrt{1 - \sin^2 t}}{\sin^2 t}\cos t\,\mathrm{d}t = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \cot^2 t\,\mathrm{d}t = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \left(\frac{1}{\sin^2 t} - 1\right)\mathrm{d}t = (-\cot t - t)\Big|_{\frac{\pi}{4}}^{\frac{\pi}{2}} = 1 - \frac{\pi}{4}.$$

**Câu 5.** Mặt cầu $(S)$ có tâm $I(3; -2; 1)$, bán kính $R = 10$. Vì $h = d(I, (P)) = 0$, nên $(P)$ cắt $(S)$ và $(P)$ đi qua tâm $I$ của $(S)$. Vậy thiết diện có tâm $I(3; -2; 1)$ và bán kính $R = 10$.

**Câu 6.**

1) Ta có $\tan a = \dfrac{\sin a}{\cos a} = 3 \Rightarrow \cos a \ne 0$. Khi đó,

$$B = \frac{8 + 4\tan^3 a + 3(1 + \tan^2 a)}{2(1 + \tan^2 a) - 5\tan^3 a} = -\frac{146}{115}.$$

2) Ta có $C_{2n+1}^1 = C_{2n+1}^{2n}$, $C_{2n+1}^2 = C_{2n+1}^{2n-1}$, $\dots$, $C_{2n+1}^n = C_{2n+1}^{n+1}$. Từ giả thiết:

$$C_{2n+1}^1 + C_{2n+1}^2 + \dots + C_{2n+1}^n = 2^{20} - 1 \Leftrightarrow C_{2n+1}^0 + C_{2n+1}^1 + C_{2n+1}^2 + \dots + C_{2n+1}^n = 2^{20} \quad (\text{vì } C_{2n+1}^0 = 1)$$

$$\Leftrightarrow \frac{1}{2}\Big[\big(C_{2n+1}^0 + C_{2n+1}^1 + C_{2n+1}^2 + \dots + C_{2n+1}^n\big) + \big(C_{2n+1}^{n+1} + \dots + C_{2n+1}^{2n+1}\big)\Big] = 2^{20}$$

$$\Leftrightarrow \frac{1}{2}\cdot 2^{2n+1} = 2^{20} \Leftrightarrow n = 10.$$

Với $n = 10$, nhị thức trên có $11$ số hạng, số hạng đứng chính giữa là số hạng thứ $6$ ứng với $k = 5$. Vậy $T_6 = C_{10}^5 (x^3)^{10-5}\left(\dfrac{1}{x^2}\right)^5 = C_{10}^5 x^5$.

**Câu 7.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-04-de3-c7.svg' | relative_url }}" alt="Hình vẽ Câu 7 Đề số 3">
</figure>

Gọi $M$ là trung điểm $BC$, ta thấy $A'G \perp (ABC)$ và $\widehat{AA'G} = 30^\circ$.

Ta có $S_{ABC} = \dfrac{1}{2}AB\cdot AC\cdot \sin 60^\circ = \dfrac{1}{2}a\cdot 2a\cdot \dfrac{\sqrt{3}}{2} = \dfrac{a^2\sqrt{3}}{2}$.

Theo định lý côsin ta có

$$BC^2 = AB^2 + AC^2 - 2AB\cdot AC\cdot \cos 60^\circ = 3a^2.$$

Vì $AM^2 = \dfrac{AB^2 + AC^2}{2} - \dfrac{BC^2}{4} = \dfrac{7a^2}{4} \Rightarrow AM = \dfrac{a\sqrt{7}}{2} \Rightarrow AG = \dfrac{a\sqrt{7}}{3}$; $A'G = \dfrac{AG}{\tan 30^\circ} = \dfrac{a\sqrt{7}}{\sqrt{3}}$.

Suy ra $V_{ABC.A'B'C'} = S_{ABC}\cdot A'G = \dfrac{a^2\sqrt{3}}{2}\cdot \dfrac{a\sqrt{7}}{\sqrt{3}} = \dfrac{a^3\sqrt{7}}{2}$.

Gọi $I = AC' \cap A'C \Rightarrow I$ là trung điểm của $AC'$. Từ đó $d(C', (A'BC)) = d(A, (A'BC)) = 3d(G, (A'BC))$ (do $AM = 3GM$). Trong mp $(ABC)$, kẻ $GH \perp BC$ tại $H$. Trong mp $(A'GH)$, kẻ $GK \perp A'H$ tại $K$ $(1)$.

Ta có $\begin{cases} BC \perp A'G \\ BC \perp GH \end{cases} \Rightarrow BC \perp (A'GH) \Rightarrow BC \perp GK$ $(2)$.

Từ $(1)$ và $(2)$ $\Rightarrow GK \perp (A'BC)$, hay $GK = d(G, (A'BC))$. Ta có

$$S_{GBC} = \frac{1}{3}S_{ABC} = \frac{a^2\sqrt{3}}{6} \quad \text{và} \quad S_{GBC} = \frac{1}{2}GH\cdot BC \Rightarrow GH = \frac{2S_{GBC}}{BC} = \frac{2\cdot \frac{a^2\sqrt{3}}{6}}{a\sqrt{3}} = \frac{a}{3};$$

$$\frac{1}{GK^2} = \frac{1}{A'G^2} + \frac{1}{GH^2} = \frac{3}{7a^2} + \frac{9}{a^2} = \frac{66}{7a^2} \Rightarrow GK = \frac{a\sqrt{7}}{\sqrt{66}}.$$

Vậy $d(C', (A'BC)) = 3GK = \dfrac{3a\sqrt{7}}{\sqrt{66}}$.

**Câu 8.** Tọa độ đỉnh $B$ là nghiệm của hệ

$$\begin{cases} 2x - y + 1 = 0 \\ x + 3y - 4 = 0 \end{cases} \Rightarrow B\left(\frac{1}{7}; \frac{9}{7}\right).$$

Gọi $\Delta$ là đường thẳng qua $H$ và song song với $BC \Rightarrow \Delta: 2x - y + m = 0$ ($m \ne 1$). Do $H \in \Delta$ nên $\Delta: 2x - y + 2 = 0$. Gọi $K$ là giao của $\Delta$ với đường cao hạ từ đỉnh $B$, suy ra tọa độ điểm $K$ là nghiệm của hệ

$$\begin{cases} 2x - y + 2 = 0 \\ x + 3y - 4 = 0 \end{cases} \Rightarrow K\left(-\frac{2}{7}; -\frac{10}{7}\right).$$

Gọi $I$ là trung điểm $HK \Rightarrow I\left(\dfrac{5}{14}; \dfrac{19}{7}\right)$ và $I$ nằm trên đường cao $AM$. Từ $AM \perp BC \Rightarrow AM: x + 2y + c = 0$ và $I \in AM \Rightarrow c = -\dfrac{81}{14} \Rightarrow AM: 14x + 28y - 81 = 0$.

Ta có $M = AM \cap BC$, tọa độ điểm $M$ là nghiệm của hệ

$$\begin{cases} 2x - y + 1 = 0 \\ 14x + 28y - 81 = 0 \end{cases} \Rightarrow M\left(\frac{53}{70}; \frac{88}{35}\right).$$

Từ $M$ là trung điểm $BC \Rightarrow C\left(\dfrac{48}{35}; \dfrac{131}{35}\right)$. Do $A \in AM \Rightarrow A\left(a; \dfrac{81 - 14a}{28}\right)$,

$$\overrightarrow{AB} = \left(\frac{1}{7} - a; \frac{14a - 45}{28}\right); \quad \overrightarrow{CH} = \left(-\frac{13}{35}; \frac{9}{35}\right).$$

Ta có $\overrightarrow{AB} \perp \overrightarrow{CH} \Leftrightarrow \overrightarrow{AB}\cdot \overrightarrow{CH} = 0 \Leftrightarrow a = \dfrac{457}{490} \Rightarrow A\left(\dfrac{457}{490}; \dfrac{1189}{490}\right)$.

Vậy $A\left(\dfrac{457}{490}; \dfrac{1189}{490}\right)$, $B\left(\dfrac{1}{7}; \dfrac{9}{7}\right)$ và $C\left(\dfrac{48}{35}; \dfrac{131}{35}\right)$.

**Câu 9.** ĐK: $-1 \le x \le 4$.

$$\text{BPT} \Leftrightarrow x(x+1)(x-3) \ge \left[\sqrt{4-x} - \left(2 - \frac{1}{3}x\right)\right] + \left[\sqrt{1+x} - \left(1 + \frac{1}{3}x\right)\right]$$

$$\Leftrightarrow 3x(x-3)(x+1) \ge \big[3\sqrt{4-x} - (6 - x)\big] + \big[3\sqrt{1+x} - (3 + x)\big]$$

$$\Leftrightarrow 3x(x-3)(x+1) \ge \left[\frac{9(4-x) - (6-x)^2}{3\sqrt{4-x} + (6-x)}\right] + \left[\frac{9(1+x) - (3+x)^2}{3\sqrt{1+x} + (3+x)}\right]$$

$$\Leftrightarrow x(x-3)\left[3(x+1) + \frac{1}{3\sqrt{4-x} + (6-x)} + \frac{1}{3\sqrt{1+x} + (3+x)}\right] \ge 0 \quad (*).$$

Vì $x \in [-1; 4]$ thì biểu thức trong móc vuông dương nên

$$(*) \Leftrightarrow x(x - 3) \ge 0 \Leftrightarrow \left[\begin{array}{l} x \le 0 \\ x \ge 3. \end{array}\right.$$

Kết hợp với ĐK, suy ra $-1 \le x \le 0$ hoặc $3 \le x \le 4$. Vậy tập nghiệm của BPT đã cho là $S = [-1; 0] \cup [3; 4]$.

**Câu 10.** Áp dụng BĐT Cauchy ta được

$$\frac{4x^3}{(z+x)y} + (z+x) + 2y \ge 3\sqrt[3]{\frac{4x^3}{(z+x)y}(z+x)2y} = 6x,$$

cùng với hai BĐT tương tự ta thấy

$$8P + 4x + 4y + 4z \ge 6x + 6y + 6z \Leftrightarrow P \ge \frac{x + y + z}{4}.$$

Áp dụng bất đẳng thức Cauchy cho hai số ta có: $x + y + z \ge \sqrt{xy} + \sqrt{yz} + \sqrt{zx} = 1$, nên $P \ge \dfrac{1}{4}$.

Khi $x = y = z = \dfrac{1}{3}$ thì $P = \dfrac{1}{4}$. Vậy $\min P = \dfrac{1}{4}$.
