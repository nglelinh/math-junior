---
layout: thtt_article
title: "Đề thi tuyển sinh vào Đại học Tổng hợp Hà Nội năm 1993 (Khối A)"
slug: "06-de-thi-tuyen-sinh-dai-hoc-tong-hop-ha-noi-1993-khoi-a"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Nguyễn Văn Mậu"
issue: 202
month: "4"
year: 1994
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/202/06-de-thi-tuyen-sinh-dai-hoc-tong-hop-ha-noi-1993-khoi-a/
---

## Đề thi

### A – Phần bắt buộc

**Câu I.** Xét hàm số:
$$y = (x - 1)^2(x - a)^2 \tag{1}$$
1) Khảo sát sự biến thiên và vẽ đồ thị của hàm số $(1)$ ứng với $a = 0$.
2) Xác định $a$ để đồ thị của hàm số $(1)$ có điểm cực đại.
3) Chứng minh rằng với mọi $a$, đồ thị hàm số $(1)$ luôn luôn có trục đối xứng song song với trục tung.

**Câu II.**
1) Xác định $m$ để các bất phương trình sau có nghiệm chung:
$$\begin{cases} x^2 - 2x + m - 1 \le 0 \\ x^2 + 4x + 2m - 3 \le 0 \end{cases}$$
2) Giải hệ bất phương trình:
$$\begin{cases} \sqrt{4x - 7} < x \\ \sqrt{x + 5} + \sqrt{5 - x} > 4 \end{cases}$$

**Câu III.**
1) Giải phương trình:
$$3\tan 2x - 4\tan 3x = \tan^2 3x\tan 2x.$$
2) Chứng minh rằng trong mọi tam giác $ABC$ ta đều có:
$$\frac{\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2}}{\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}} < 2.$$

### B – Phần tự chọn
*Thí sinh chọn một (và chỉ một) trong hai câu IV (a) và IV (b).*

**Câu IV (a).**
1) Tính diện tích hình phẳng giới hạn bởi các đường:
$$y = |\lg x|; \quad y = 0; \quad x = \frac{1}{10}; \quad x = 10.$$
2) Cho hình lập phương $ABCDA'B'C'D'$ có các cạnh bằng $1$. Trên các cạnh $BB', CD, A'D'$ lần lượt lấy các điểm $M, N, P$ sao cho $B'M = CN = D'P = a$ ($0 < a < 1$).
   a) Chứng minh $\overrightarrow{MN} = -a\overrightarrow{AB} + \overrightarrow{AD} + (a - 1)\overrightarrow{AA'}$.
   b) Tính các tích vô hướng $\overrightarrow{MN}\cdot\overrightarrow{AC'}$ và $\overrightarrow{MP}\cdot\overrightarrow{AC'}$. Từ đó có thể nói gì về vị trí của $AC'$ đối với mặt phẳng $(MNP)$?

**Câu IV (b).** Cho tứ diện $ABCD$ có $AB = x$, $CD = b$, các cạnh còn lại bằng nhau và bằng $a$. Gọi $E, F$ lần lượt là trung điểm của $AB$ và $CD$.
1) Chứng minh rằng $AB \perp CD$ và $EF$ là đường vuông góc chung của $AB$ và $CD$. Tính $EF$ theo $x, a, b$.
2) Tìm $x$ để hai mặt phẳng $(ACD)$ và $(BCD)$ vuông góc với nhau. Chứng minh rằng khi đó tứ diện $ABCD$ có thể tích lớn nhất.

## Bài giải

### Câu I

1) Khi $a = 0$ thì $y = (x^2 - x)^2$.

Ta có $y' = 2(x^2 - x)(2x - 1)$;
$$y' = 0 \Rightarrow \begin{cases} x_1 = 0,\; y_1 = 0 \\ x_2 = \dfrac{1}{2},\; y_2 = \dfrac{1}{16} \\ x_3 = 1,\; y_3 = 0. \end{cases}$$

$$y'' = 12\!\left(x^2 - x + \frac{1}{6}\right); \quad y'' = 0 \Rightarrow x_{4,5} = \frac{1}{2}\!\left(1 \mp \frac{1}{\sqrt{3}}\right), \quad y_{4,5} = \frac{1}{36}.$$

**Bảng biến thiên:**

| $x$ | $-\infty$ | | $0$ | | $x_4$ | | $\dfrac{1}{2}$ | | $x_5$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $y''$ | | $+$ | | $+$ | $0$ | $-$ | | $-$ | $0$ | $+$ | | $+$ | |
| $y'$ | | $-$ | $0$ | $+$ | | $+$ | $0$ | $-$ | | $-$ | $0$ | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | $0$ | $\nearrow$ | $\dfrac{1}{36}$ | $\nearrow$ | $\dfrac{1}{16}$ | $\searrow$ | $\dfrac{1}{36}$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

**Đồ thị:** Giao với trục $Oy$ tại $(0, 0)$; giao với trục $Ox$ tại $x = 0, x = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-10-dh-dothi-cau1.svg' | relative_url }}" alt="Đồ thị hàm số y = (x^2 - x)^2">
  <figcaption>Đồ thị hàm số $y = (x^2 - x)^2$</figcaption>
</figure>

2) Vì hệ số của $x^4$ dương nên đồ thị hàm số có điểm cực đại khi và chỉ khi phương trình $y' = 0$ có 3 nghiệm phân biệt.

$$y' = 2(x - 1)(x - a)(2x - a - 1).$$

$y' = 0$ có 3 nghiệm phân biệt khi và chỉ khi:
$$\begin{cases} \dfrac{a + 1}{2} \ne a \\ a \ne 1 \\ \dfrac{a + 1}{2} \ne 1 \end{cases} \Leftrightarrow a \ne 1.$$

3) Đặt $x = X + \dfrac{a + 1}{2}$, $y = Y$ thì:
$$Y = \left[X^2 - \left(\frac{1 - a}{2}\right)^2\right]^2.$$
Đây là hàm số chẵn theo $X$ nên $X = 0$ là trục đối xứng, hay đường thẳng $x = \dfrac{a + 1}{2}$ là trục đối xứng của đồ thị hàm số $(1)$ (song song với trục tung, hoặc trùng với trục tung khi $a = -1$).

### Câu II

1) Điều kiện để các bất phương trình có nghiệm là:
$$\begin{cases} \Delta'_1 = 2 - m \ge 0 \\ \Delta'_2 = 7 - 2m \ge 0 \end{cases} \Leftrightarrow m \le 2.$$

Khi đó:
- $x^2 - 2x + m - 1 \le 0 \Leftrightarrow x_1 \le x \le x_2$, với $x_{1,2} = 1 \mp \sqrt{2 - m}$.
- $x^2 + 4x + 2m - 3 \le 0 \Leftrightarrow x_3 \le x \le x_4$, với $x_{3,4} = -2 \mp \sqrt{7 - 2m}$.

Các bất phương trình có nghiệm chung khi và chỉ khi:
$$\begin{cases} x_1 \le x_4 \\ x_3 \le x_2 \end{cases} \Leftrightarrow \begin{cases} 1 - \sqrt{2 - m} \le -2 + \sqrt{7 - 2m} \\ -2 - \sqrt{7 - 2m} \le 1 + \sqrt{2 - m} \end{cases} \Leftrightarrow \begin{cases} 3 \le \sqrt{2 - m} + \sqrt{7 - 2m} \quad (1) \\ -3 \le \sqrt{2 - m} + \sqrt{7 - 2m} \quad (2) \end{cases}$$

Điều kiện $(2)$ luôn luôn thỏa mãn với mọi $m \le 2$. Vậy các bất phương trình có nghiệm chung khi:
$$3 \le \sqrt{2 - m} + \sqrt{7 - 2m} \Leftrightarrow 9 \le 9 - 3m + 2\sqrt{(2 - m)(7 - 2m)}$$
$$\Leftrightarrow \left[\begin{array}{l} m \le 0 \\ \begin{cases} m > 0 \\ m^2 + 44m - 56 \le 0 \end{cases} \end{array}\right. \Leftrightarrow m \le -22 + \sqrt{540}$$
(thỏa mãn điều kiện $m \le 2$).

2) Điều kiện: $\dfrac{7}{4} \le x \le 5$.

Bình phương các vế của từng bất phương trình, ta được hệ tương đương:
$$\begin{cases} \dfrac{7}{4} \le x \le 5 \\ x^2 - 4x + 7 > 0 \\ \sqrt{25 - x^2} > 3 \end{cases} \Leftrightarrow \begin{cases} \dfrac{7}{4} \le x \le 5 \\ x^2 < 16 \end{cases} \Leftrightarrow \frac{7}{4} \le x < 4.$$

### Câu III

1) Điều kiện: $\cos 2x \ne 0,\; \cos 3x \ne 0 \;(*)$.

Ta có:
$$3\tan 2x - 4\tan 3x = \tan^2 3x\tan 2x \Leftrightarrow 3(\tan 2x - \tan 3x) = \tan 3x(1 + \tan 3x\tan 2x) \tag{1}$$

Nhận xét rằng mọi nghiệm của phương trình luôn luôn thỏa mãn hệ thức $1 + \tan 3x\tan 2x \ne 0$ ($\Leftrightarrow \cos x \ne 0$) vì nếu ngược lại thì từ phương trình $(1)$ ta suy ra $\tan 2x = \tan 3x \Rightarrow 1 + \tan^2 3x = 0$ (vô lí). Ta có:
$$(1) \Leftrightarrow 3\cdot\frac{\tan 2x - \tan 3x}{1 + \tan 3x\tan 2x} = \tan 3x \Leftrightarrow -3\tan x = \tan 3x$$
$$\Leftrightarrow -3\tan x = \frac{3\tan x - \tan^3 x}{1 - 3\tan^2 x} \Leftrightarrow 2\tan x\,(5\tan^2 x - 3) = 0$$
$$\Leftrightarrow \left[\begin{array}{l} \tan x = 0 \\ \tan x = \pm\sqrt{\dfrac{3}{5}} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = k\pi \;\; (k \in \mathbb{Z}) \\ x = \pm\arctan\sqrt{\dfrac{3}{5}} + k\pi \;\; (k \in \mathbb{Z}). \end{array}\right.$$
Cả hai họ nghiệm này đều thỏa mãn điều kiện $(*)$.

2) Vì $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} > 0$ nên:
$$\frac{\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2}}{\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}} < 2 \Leftrightarrow \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} < 2\!\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)$$
$$\Leftrightarrow \left(\sin\frac{A}{2} + \sin\frac{B}{2} - \cos\frac{C}{2}\right) + \left(\sin\frac{B}{2} + \sin\frac{C}{2} - \cos\frac{A}{2}\right) + \left(\sin\frac{C}{2} + \sin\frac{A}{2} - \cos\frac{B}{2}\right) > 0.$$

Điều này đúng vì mỗi biểu thức trong ngoặc đều dương:
$$\cos\frac{C}{2} = \sin\frac{A + B}{2} = \sin\frac{A}{2}\cos\frac{B}{2} + \sin\frac{B}{2}\cos\frac{A}{2} < \sin\frac{A}{2} + \sin\frac{B}{2}.$$
Tương tự: $\cos\dfrac{A}{2} < \sin\dfrac{B}{2} + \sin\dfrac{C}{2}$; $\cos\dfrac{B}{2} < \sin\dfrac{C}{2} + \sin\dfrac{A}{2}$.

### Câu IV (a)

1) Ta có:
$$S = \int_{0{,}1}^{10} |\lg x|\,dx = -\int_{0{,}1}^{1} \lg x\,dx + \int_{1}^{10} \lg x\,dx.$$

Vì $\lg x = \lg e \cdot \ln x$, ta chỉ cần tính nguyên hàm của hàm số $f(x) = \ln x$. Ta có $(x\ln x)' = \ln x + 1$, vậy $\ln x = (x\ln x - x)'$. Suy ra:
$$S = \lg e \left[-\left.(x\ln x - x)\right|_{0{,}1}^{1} + \left.(x\ln x - x)\right|_{1}^{10}\right] = 9{,}9 - 8{,}1\lg e.$$

2) a) Đặt $\overrightarrow{AB} = \overrightarrow{e_1}$, $\overrightarrow{AD} = \overrightarrow{e_2}$, $\overrightarrow{AA'} = \overrightarrow{e_3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-11-dh-lap-phuong-cau4a.svg' | relative_url }}" alt="Hình lập phương ABCDA'B'C'D' và mặt phẳng (MNP)">
  <figcaption>Hình lập phương $ABCDA'B'C'D'$ với $B'M = CN = D'P = a$</figcaption>
</figure>

Ta có $\overrightarrow{MN} = \overrightarrow{MB} + \overrightarrow{BC} + \overrightarrow{CN}$, với:
- $\overrightarrow{MB} = (1 - a)\overrightarrow{B'B} = (a - 1)\overrightarrow{e_3}$,
- $\overrightarrow{BC} = \overrightarrow{AD} = \overrightarrow{e_2}$,
- $\overrightarrow{CN} = a\overrightarrow{CD} = -a\overrightarrow{e_1}$.

Suy ra $\overrightarrow{MN} = -a\overrightarrow{e_1} + \overrightarrow{e_2} + (a - 1)\overrightarrow{e_3}$, hay:
$$\overrightarrow{MN} = -a\overrightarrow{AB} + \overrightarrow{AD} + (a - 1)\overrightarrow{AA'}.$$

b) Theo câu a) thì $\overrightarrow{MN} = -a\overrightarrow{e_1} + \overrightarrow{e_2} + (a - 1)\overrightarrow{e_3}$, mà $\overrightarrow{AC'} = \overrightarrow{e_1} + \overrightarrow{e_2} + \overrightarrow{e_3}$ (với các vectơ $\overrightarrow{e_1}, \overrightarrow{e_2}, \overrightarrow{e_3}$ đôi một vuông góc và có độ dài bằng $1$), nên:
$$\overrightarrow{MN}\cdot\overrightarrow{AC'} = \left(-a\overrightarrow{e_1} + \overrightarrow{e_2} + (a - 1)\overrightarrow{e_3}\right)\cdot\left(\overrightarrow{e_1} + \overrightarrow{e_2} + \overrightarrow{e_3}\right) = -a + 1 + a - 1 = 0 \Rightarrow \overrightarrow{AC'} \perp \overrightarrow{MN}.$$

Tương tự, $\overrightarrow{MP} = \overrightarrow{MB'} + \overrightarrow{B'A'} + \overrightarrow{A'P}$, mà $\overrightarrow{MB'} = a\overrightarrow{BB'} = a\overrightarrow{e_3}$, $\overrightarrow{B'A'} = \overrightarrow{BA} = -\overrightarrow{e_1}$, $\overrightarrow{A'P} = (1 - a)\overrightarrow{A'D'} = (1 - a)\overrightarrow{e_2}$, nên:
$$\overrightarrow{MP} = -\overrightarrow{e_1} + (1 - a)\overrightarrow{e_2} + a\overrightarrow{e_3}.$$
Do đó:
$$\overrightarrow{MP}\cdot\overrightarrow{AC'} = \left(-\overrightarrow{e_1} + (1 - a)\overrightarrow{e_2} + a\overrightarrow{e_3}\right)\cdot\left(\overrightarrow{e_1} + \overrightarrow{e_2} + \overrightarrow{e_3}\right) = -1 + (1 - a) + a = 0 \Rightarrow \overrightarrow{AC'} \perp \overrightarrow{MP}.$$

Từ đó suy ra $AC' \perp (MNP)$.

### Câu IV (b)

1) Do $AC = AD$ nên $AF \perp CD$; do $BC = BD$ nên $BF \perp CD$.

Vậy $CD \perp (ABF) \Rightarrow CD \perp AB$ và $CD \perp EF$.

Do $BC = AC$ nên $CE \perp AB$, mà $AB \perp CD \Rightarrow AB \perp (CDE) \Rightarrow AB \perp EF$.

Vậy $EF$ là đường vuông góc chung của $AB$ và $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-12-dh-tu-dien-cau4b.svg' | relative_url }}" alt="Tứ diện ABCD với đường vuông góc chung EF của AB và CD">
  <figcaption>Tứ diện $ABCD$ có $AB = x$, $CD = b$ và các cạnh còn lại bằng $a$</figcaption>
</figure>

**Tính $EF$:** $EF^2 = AF^2 - AE^2$, mà $AF^2 = a^2 - \dfrac{b^2}{4}$, $AE^2 = \dfrac{x^2}{4}$, suy ra:
$$EF^2 = a^2 - \frac{b^2}{4} - \frac{x^2}{4} \Rightarrow EF = \frac{1}{2}\sqrt{4a^2 - b^2 - x^2} \quad \left(0 < x < \sqrt{4a^2 - b^2}\right).$$

2) Theo 1), do $CD \perp (ABF)$ nên $\widehat{AFB}$ là góc phẳng nhị diện cạnh $CD$. Góc nhị diện đó vuông khi $EF = \dfrac{AB}{2}$, tức là:
$$\frac{1}{2}\sqrt{4a^2 - b^2 - x^2} = \frac{x}{2} \Leftrightarrow x = \sqrt{\frac{4a^2 - b^2}{2}}.$$

Khi đó:
$$V_{ABCD} = V_{CABF} + V_{DABF} = \frac{1}{3}CF\cdot S_{ABF} + \frac{1}{3}DF\cdot S_{ABF} = \frac{1}{3}S_{ABF}(CF + DF) = \frac{1}{3}S_{ABF}\cdot CD.$$

Mà $CD = b$ không đổi nên $V_{ABCD}$ lớn nhất khi $S_{ABF}$ lớn nhất $\Leftrightarrow \dfrac{1}{2}FA\cdot FB\cdot\sin\widehat{AFB}$ lớn nhất. Do $FA = FB = \dfrac{1}{2}\sqrt{4a^2 - b^2}$ không đổi nên $V_{ABCD}$ lớn nhất $\Leftrightarrow \sin\widehat{AFB} = 1 \Leftrightarrow \widehat{AFB} = 90^\circ$.
