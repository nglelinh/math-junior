---
layout: thtt_article
title: "Hướng dẫn giải Đề số 1"
slug: 10-huong-dan-giai-de-so-1
section: "Thử sức trước kì thi"
author: "Nguyễn Văn Thông (GV THPT chuyên Lê Quý Đôn, Đà Nẵng)"
issue: 472
month: "10"
year: 2016
magazine_pages: "27–28"
pages: [29, 30]
lang: vi
permalink: /thtt/472/10-huong-dan-giai-de-so-1/
---

### Câu 1
Bạn đọc tự giải.

### Câu 2
- **a)** Tập xác định $D = \mathbb{R}$. Đạo hàm:

$$f'(x) = \frac{e^x}{2\sqrt{2e^x + 2}} - e^x + \frac{3}{4}.$$

- **b)** Ta có:

$$f'(x) = \frac{\left(2 - \sqrt{2e^x + 2}\right)\left(3 + 4e^x + 3\sqrt{2e^x + 2}\right)}{4\sqrt{2e^x + 2}}.$$

Lập bảng biến thiên, ta được $f'(x) = 0 \Leftrightarrow x = 0$; $f'(x) < 0, \forall x \in (0; 1)$; do đó:

$$\max_{x \in [-1; 1]} f(x) = f(0) = 0, \qquad \min_{x \in [-1; 1]} f(x) = f(1) = \sqrt{\frac{1 + e}{2}} - e + \frac{3}{4}.$$

### Câu 3
Biến đổi PT như sau:

$$4\sin 3x + \sin 5x - (\sin 3x - \sin x) = 0 \Leftrightarrow 3\sin 3x + (\sin 5x + \sin x) = 0 \Leftrightarrow \sin 3x(3 + 2\cos 2x) = 0.$$

Do $3 + 2\cos 2x > 0$ nên $\sin 3x = 0 \Leftrightarrow x = \dfrac{k\pi}{3}$ ($k \in \mathbb{Z}$).

### Câu 4
Đặt $t = (2 + \sqrt{3})^x$, $t > 0 \Rightarrow$ ta có PT:

$$t^2 + t - 6 = 0 \Rightarrow t = 2 \Rightarrow x = \log_{2+\sqrt{3}} 2.$$

### Câu 5
Ta có $\displaystyle\int f'(x)\,dx = \frac{a}{2}x^2 - \frac{b}{x} + c$ nên $f(x) = \dfrac{a}{2}x^2 - \dfrac{b}{x} + c$.

Từ $a + b = 0$, $\dfrac{a}{2} - b + c = 4$, $\dfrac{a}{2} + b + c = 2$, suy ra $a = 1$, $b = -1$, $c = \dfrac{5}{2}$.

Vậy $f(x) = \dfrac{x^2}{2} + \dfrac{1}{x} + \dfrac{5}{2}$.

### Câu 6
- Mỗi người chọn một toa ngẫu nhiên để lên có $7^7$ cách.
- Một người trong $7$ người lên một toa trong $7$ toa có $C_7^1 \cdot C_7^1$ cách; hai người trong $6$ người còn lại lên cùng một toa trong $6$ toa còn lại có $C_6^2 \cdot C_6^1$ cách; bốn người còn lại lên cùng một toa trong $5$ toa còn lại có $C_4^4 \cdot C_5^1$ cách.
- Vậy có $C_7^1 C_7^1 \cdot C_6^2 C_6^1 \cdot C_4^4 C_5^1 = 22050$ cách chọn thỏa mãn yêu cầu.

Xác suất theo yêu cầu bài toán:

$$P = \frac{22050}{7^7} = \frac{450}{16807}.$$

### Câu 7
Theo giả thiết $SH \perp (ABCD)$, vẽ $HK \perp AC \Rightarrow AC \perp (SHK) \Rightarrow \widehat{SKH} = 60^\circ$.

$\triangle AHK \sim \triangle ACB \Rightarrow HK = \dfrac{CB \cdot AH}{AC} = \dfrac{a}{\sqrt{6}}$.

Do đó $SH = HK \cdot \tan 60^\circ = \dfrac{a}{\sqrt{2}} \Rightarrow V_{S.ABCD} = \dfrac{1}{3} SH \cdot S_{ABCD} = \dfrac{a^3}{3}$.

Gọi $M$ là điểm đối xứng của $D$ qua $A$; dựng $DP \perp AC$; đường thẳng $\Delta$ qua $D$ song song với $HC$; dựng $HN \perp \Delta$, $HI \perp SN$. Khi đó $HC \parallel (SND)$ và $HI \perp (SND)$.

Vậy $d(HC, SD) = d(HC, (SND)) = d(H, (SND)) = HI$.

Ta có:

$$\frac{1}{HI^2} = \frac{1}{SH^2} + \frac{1}{HN^2} = \frac{1}{SH^2} + \frac{1}{DP^2} = \frac{1}{SH^2} + \frac{1}{DM^2} + \frac{1}{DC^2} = \frac{25}{8a^2}.$$

Vậy $d(HC, SD) = HI = \dfrac{2\sqrt{2}a}{5}$.

### Câu 8
$d_1$ cắt $d_2$ tại $O(0; 0)$; $d_1$ có VTPT $\vec{n}_1 = (1; \sqrt{3})$; $d_2$ có VTPT $\vec{n}_2 = (1; -\sqrt{3})$.

Khi đó $\cos(\vec{n}_1, \vec{n}_2) = \dfrac{\vec{n}_1 \cdot \vec{n}_2}{|\vec{n}_1| \cdot |\vec{n}_2|} = -\dfrac{1}{2} \Rightarrow (\widehat{d_1, d_2}) = 60^\circ$.

Tam giác $OAC$ vuông tại $A$ có đường cao $AB$ nên $BC = AB\sqrt{3}$. Do đó $S_{ABC} = \dfrac{AB^2\sqrt{3}}{2} = \dfrac{3\sqrt{3}}{2} \Rightarrow AB = \sqrt{3}$.

Gọi $A(-\sqrt{3}t; t)$ với $t < 0$ thì $d(A, d_2) = AB \Rightarrow t = -1 \Rightarrow A(\sqrt{3}; -1)$.

Gọi $C(\sqrt{3}t'; t') \Rightarrow \overrightarrow{AC} = (\sqrt{3}(t' - 1); t' + 1)$. Vì $\overrightarrow{AC} \parallel \vec{n}_1 \Rightarrow t' = 2 \Rightarrow C(2\sqrt{3}; 2)$.

Vậy tâm của đường tròn $(C)$ là $I\left(\dfrac{3\sqrt{3}}{2}; \dfrac{1}{2}\right) \Rightarrow (C) : \left(x - \dfrac{3\sqrt{3}}{2}\right)^2 + \left(y - \dfrac{1}{2}\right)^2 = 3$.

### Câu 9
ĐK: $x \ge -2$. Biến đổi BPT:

$$2(4x^2 - x - 7) + (4x^2 - x - 7)\sqrt{x + 2} + 2\left[4 - (x + 2)\right] > 0$$

$$\Leftrightarrow (2 + \sqrt{x + 2})(4x^2 - x - 3 - 2\sqrt{x + 2}) > 0.$$

Vì $2 + \sqrt{x + 2} > 0$ nên $4x^2 - x - 3 - 2\sqrt{x + 2} > 0 \Leftrightarrow (2x)^2 - (1 + \sqrt{x + 2})^2 > 0$

$$\Leftrightarrow (2x - 1 - \sqrt{x + 2})(2x + 1 + \sqrt{x + 2}) > 0 \Leftrightarrow (2x - 1 - \sqrt{x + 2})(\sqrt{x + 2} - 1)(2\sqrt{x + 2} + 3) > 0 \quad (1).$$

Đặt $t = \sqrt{x + 2} \Rightarrow t \ge 0$, $x = t^2 - 2$ và $2t + 3 > 0$. BPT $(1)$ trở thành $(2t^2 - t - 5)(t - 1) > 0$.

Lập bảng xét dấu, suy ra $0 \le t < 1$ hoặc $\dfrac{1 + \sqrt{41}}{4} < t$.

Từ đó suy ra tập nghiệm BPT đã cho là $S = [-2; -1) \cup \left(\dfrac{5 + \sqrt{41}}{8}; +\infty\right)$.

### Câu 10
Vì $P(ta, tb, tc) = P(a, b, c)$, $\forall a, b, c, t > 0$ nên có thể đặt $a + b + c = 3$.

Khi đó $P = \dfrac{9(3 - b)(b + 1)}{abc(b^2 - 3b + 5 - ac)}$. Đặt $k = b^2 - 3b + 5$. Ta có:

$$ac(k - ac) - \frac{(a + c)^2}{4}\left[k - \frac{(a + c)^2}{4}\right] = -\frac{(a - c)^2}{4}\left[k - \frac{(a + c)^2}{4} - ac\right] \le -\frac{(a - c)^2}{4}\left[k - \frac{(a + c)^2}{2}\right] = -\frac{(a - c)^2}{8}(b^2 + 1) \le 0.$$

$$\Rightarrow ac(k - ac) \le \frac{(a + c)^2}{4}\left[k - \frac{(a + c)^2}{4}\right] = \frac{1}{16}(3 - b)^2(3b^2 - 6b + 11).$$

Vậy $P \ge \dfrac{144(b + 1)}{b(3 - b)(3b^2 - 6b + 11)}$.

Xét $f(x) = \dfrac{x + 1}{x(3 - x)(3x^2 - 6x + 11)}$, $x \in (0; 3)$. Khi đó $f(x) > 0$, và

$$\ln f(x) = \ln(x + 1) - \ln x - \ln(3 - x) - \ln(3x^2 - 6x + 11).$$

Đạo hàm hai vế ta được:

$$\frac{f'(x)}{f(x)} = \frac{1}{x + 1} - \frac{1}{x} + \frac{1}{3 - x} - \frac{6(x - 1)}{3x^2 - 6x + 11} = \frac{(x - 1)(9x^3 - 9x^2 - 25x + 33)}{x(x + 1)(3 - x)(3x^2 - 6x + 11)}.$$

Do $9x^3 - 9x^2 - 25x + 33 = 9x(x - 1)^2 + (3x - \sqrt{33})^2 + 2(3\sqrt{33} - 17)x > 0$ nên $f'(x) > 0, \forall x \in (1; 3)$ và $f'(x) < 0, \forall x \in (0; 1)$.

Suy ra $\min_{x \in (0; 3)} f(x) = f(1) = \dfrac{1}{8} \Rightarrow \min P = 18$, đạt được khi $a = b = c$.
