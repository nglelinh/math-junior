---
layout: thtt_article
title: "Đề thi tuyển sinh môn toán khối A năm 1996 trường Đại học Quốc gia Hà Nội"
slug: "06-de-thi-tuyen-sinh-mon-toan-khoi-a-1996-dhqg-ha-noi"
section: "Các kì thi toán"
author: "Trần Huy Hổ"
issue: 238
month: "04"
year: 1997
magazine_pages: "14–15, Bìa 3"
pages: "14–15, Bìa 3"
lang: vi
permalink: /thtt/238/06-de-thi-tuyen-sinh-mon-toan-khoi-a-1996-dhqg-ha-noi/
---

*(Thời gian làm bài: $180$ phút)*

## Đề thi

### Phần I (Cho tất cả các thí sinh)

**Câu I.**
1. Khảo sát sự biến thiên và vẽ đồ thị của hàm số:
$$y = \frac{(x + 1)^3}{(x - 1)^2}.$$
2. Biện luận theo tham số $k$ số nghiệm của phương trình sau:
$$(x + 1)^3 - k \cdot (x - 1)^2 = 0.$$

**Câu II.**
1. Giải và biện luận theo tham số $m$ bất phương trình sau:
$$\sqrt{x^2 - 4} \ge m(x - 2).$$
2. Giải hệ phương trình:
$$\begin{cases} \sqrt{x} + \sqrt{2 - y} = \sqrt{2} \\ \sqrt{2 - x} + \sqrt{y} = \sqrt{2}. \end{cases}$$

**Câu III.**
1. Cho tam giác $ABC$ có $\sin^2 A + \sin^2 B + \sin^2 C < 2$. Chứng minh rằng $\operatorname{tg} A \cdot \operatorname{tg} B < 1$.
2. Giải phương trình:
$$\operatorname{tg}^2 x - \operatorname{tg} x \cdot \operatorname{tg} 3x = 2.$$

**Câu IV.** Trong mặt phẳng tọa độ hãy lập phương trình đường tròn ngoại tiếp tam giác có ba cạnh nằm trên ba đường thẳng sau:
$$y = \frac{x}{5} - \frac{2}{5}; \qquad y = x + 2; \qquad y = 8 - x.$$

**Câu V.** Tìm tất cả các cặp số $(x, y)$ thỏa mãn phương trình:
$$8^{\sin^2 x} + 8^{\cos^2 x} = 10 + \cos 2y.$$

### Phần II

**Câu VIa** *(Dành cho thí sinh không chuyên ban).*
1. Chứng minh rằng:
$$\int_0^1 \frac{dx}{2 + x + x^2} < \frac{\pi}{8}.$$
2. Chứng minh rằng tồn tại các số thực $a, b, c, d$ sao cho đẳng thức sau đúng với mọi $x$:
$$x^4 + 2 = (x^2 + ax + b)(x^2 + cx + d).$$

**Câu VIb** *(Dành cho thí sinh chuyên ban).*
1. Tìm nguyên hàm của hàm số:
$$f(x) = \sin\left(x - \frac{\pi}{4}\right)(2 + \sin 2x).$$
2. Cho số $p$ thỏa mãn $-2 \le p \le 2$. Chứng minh rằng tồn tại các số thực $a, b, c, d$ sao cho đẳng thức sau đúng với mọi $x$:
$$x^4 + px^2 + 1 = (x^2 + ax + b)(x^2 + cx + d).$$

## Đáp án và thang điểm

### Câu I *(2 điểm: 1) 1,5; 2) 0,5)*

1. Hàm số $y = \dfrac{(x + 1)^3}{(x - 1)^2}$, tập xác định $\forall x \ne 1$.

Đạo hàm:
$$y' = \frac{(x + 1)^2(x - 5)}{(x - 1)^3}; \qquad y' = 0 \iff x = -1 \text{ hoặc } x = 5.$$

**Bảng biến thiên:**

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $5$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $+$ | $\parallel$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $+\infty \parallel +\infty$ | $\searrow$ | $\dfrac{27}{2}$ | $\nearrow$ | $+\infty$ |

Giá trị cực tiểu: $y_{\text{ct}} = y(5) = \dfrac{27}{2}$.

- Tiệm cận đứng: $x = 1$ vì $\lim\limits_{x \to 1} \dfrac{(x + 1)^3}{(x - 1)^2} = +\infty$.
- Tiệm cận xiên:
$$\frac{(x + 1)^3}{(x - 1)^2} = x + 5 + \frac{12x - 4}{(x - 1)^2}.$$
Đồ thị có tiệm cận xiên là $y = x + 5$ vì $\lim\limits_{x \to \infty} \left[\dfrac{(x + 1)^3}{(x - 1)^2} - (x + 5)\right] = 0$.
- Đồ thị tiếp xúc trục hoành tại điểm $(-1, 0)$ và cắt trục tung tại điểm $(0, 1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/figures/fig-06-do-thi-cau-1.svg' | relative_url }}" alt="Đồ thị hàm số y = (x+1)^3 / (x-1)^2">
  <figcaption>Đồ thị hàm số $y = \dfrac{(x + 1)^3}{(x - 1)^2}$</figcaption>
</figure>

2. Vì $x = 1$ không là nghiệm của phương trình đã cho, nghiệm của phương trình là hoành độ giao điểm của đồ thị hàm số đã khảo sát với đường thẳng $y = k$. Từ đồ thị ta có:
- $k > \dfrac{27}{2}$: phương trình có $3$ nghiệm.
- $k < \dfrac{27}{2}$: phương trình có $1$ nghiệm.
- $k = \dfrac{27}{2}$: phương trình có $2$ nghiệm ($1$ nghiệm là nghiệm kép).

### Câu II *(2 điểm: 1) 1,5; 2) 0,5)*

1. Giải bất phương trình $\sqrt{x^2 - 4} \ge m(x - 2)$ $(1)$.

Điều kiện: $\left[\begin{array}{l} x \ge 2 \\ x \le -2 \end{array}\right.$.

- **a) $m = 0$:** Bất phương trình có nghiệm $x \in (-\infty, -2] \cup [2, +\infty)$.
- **b) $m > 0$:**
$$(1) \iff \left[\begin{array}{l} x \le -2 \\ \begin{cases} x^2 - 4 \ge m^2(x - 2)^2 \\ x \ge 2 \end{cases} \end{array}\right. \iff \left[\begin{array}{l} x \le -2 \\ \begin{cases} x + 2 \ge m^2(x - 2) \\ x \ge 2 \end{cases} \end{array}\right. \iff \left[\begin{array}{l} x \le -2 \\ \begin{cases} (m^2 - 1)x \le 2(m^2 + 1) \\ x \ge 2 \end{cases} \end{array}\right.$$
  - Nếu $0 < m \le 1$ thì $(1) \iff x \le -2$ hoặc $x \ge 2$.
  - Nếu $m > 1$ thì $(1) \iff x \le -2$ hoặc $2 \le x \le \dfrac{2(m^2 + 1)}{m^2 - 1}$.
- **c) $m < 0$:**
$$(1) \iff \left[\begin{array}{l} x \ge 2 \\ \begin{cases} x \le -2 \\ x^2 - 4 \ge m^2(x - 2)^2 \end{cases} \end{array}\right. \iff \left[\begin{array}{l} x \ge 2 \\ \begin{cases} x \le -2 \\ x + 2 \le m^2(x - 2) \end{cases} \end{array}\right. \iff \left[\begin{array}{l} x \ge 2 \\ \begin{cases} x \le -2 \\ (m^2 - 1)x \ge 2(m^2 + 1) \end{cases} \end{array}\right.$$
  - Nếu $-1 < m < 0$ thì $(1) \iff x \ge 2$ hoặc $x \le \dfrac{2(m^2 + 1)}{m^2 - 1}$.
  - Nếu $m \le -1$ thì $(1) \iff x \ge 2$.

**Tóm lại:**
- $m \le -1$: $x \in [2, +\infty)$.
- $-1 < m < 0$: $x \in \left(-\infty, \dfrac{2(m^2 + 1)}{m^2 - 1}\right] \cup [2, +\infty)$.
- $0 \le m \le 1$: $x \in (-\infty, -2] \cup [2, +\infty)$.
- $m > 1$: $x \in (-\infty, -2] \cup \left[2, \dfrac{2(m^2 + 1)}{m^2 - 1}\right]$.

2. Giải hệ $\begin{cases} \sqrt{x} + \sqrt{2 - y} = \sqrt{2} \\ \sqrt{2 - x} + \sqrt{y} = \sqrt{2}. \end{cases}$

Điều kiện: $0 \le x \le 2$, $0 \le y \le 2$.
- Nếu $x > y$ thì $\sqrt{x} + \sqrt{2 - y} > \sqrt{y} + \sqrt{2 - x}$, nên $(x, y)$ không là nghiệm.
- Nếu $x < y$ thì $\sqrt{x} + \sqrt{2 - y} < \sqrt{y} + \sqrt{2 - x}$, nên $(x, y)$ cũng không là nghiệm.
- Khi $x = y$, ta được $\sqrt{x} + \sqrt{2 - x} = \sqrt{2} \iff 2\sqrt{x(2 - x)} = 0 \iff x = 0$ hoặc $x = 2$.

Vậy hệ có nghiệm $(x, y) = (0, 0)$ hoặc $(x, y) = (2, 2)$.

### Câu III *(2,5 điểm: 1) 1,5; 2) 1)*

1. Ta có:
$$\sin^2 A + \sin^2 B + \sin^2 C = \frac{1 - \cos 2A}{2} + \frac{1 - \cos 2B}{2} + \frac{1 - \cos 2C}{2}$$
$$= \frac{3}{2} - \frac{1}{2}(\cos 2A + \cos 2B + \cos 2C) = \frac{3}{2} - \frac{1}{2}\left[2\cos(A + B)\cos(A - B) + 2\cos^2 C - 1\right]$$
$$= \frac{3}{2} - \frac{1}{2}\left[-2\cos C\cos(A - B) + 2\cos^2 C - 1\right] = 2 + 2\cos C\left[\cos(A - B) + \cos(A + B)\right]$$
$$= 2 + 2\cos A\cos B\cos C.$$

Vậy $\sin^2 A + \sin^2 B + \sin^2 C < 2 \iff \cos A\cos B\cos C < 0$.
- a) Nếu $\cos A < 0$ thì $\dfrac{\pi}{2} < A < \pi \Rightarrow \operatorname{tg} A < 0, \operatorname{tg} B > 0 \Rightarrow \operatorname{tg} A\operatorname{tg} B < 1$.
- b) Nếu $\cos B < 0$ thì $\dfrac{\pi}{2} < B < \pi \Rightarrow \operatorname{tg} B < 0, \operatorname{tg} A > 0 \Rightarrow \operatorname{tg} A\operatorname{tg} B < 1$.
- c) Nếu $\cos C < 0$ thì $\dfrac{\pi}{2} < C < \pi \Rightarrow 0 < A + B < \dfrac{\pi}{2} \Rightarrow \cos(A + B) > 0 \Rightarrow \cos A\cos B > \sin A\sin B \Rightarrow \operatorname{tg} A\operatorname{tg} B < 1$ (vì $\cos A > 0, \cos B > 0$).

2. Giải phương trình $\operatorname{tg}^2 x - \operatorname{tg} x\operatorname{tg} 3x = 2$. Điều kiện: $\cos x \ne 0$, $\cos 3x \ne 0$ $(*)$.

**Cách 1:** Phương trình tương đương với:
$$(1 - \operatorname{tg}^2 x) + (1 + \operatorname{tg} x\operatorname{tg} 3x) = 0 \iff \frac{\cos 2x}{\cos^2 x} + \frac{\cos 2x}{\cos x\cos 3x} = 0$$
$$\iff \frac{\cos 2x}{\cos x}\left(\frac{1}{\cos x} + \frac{1}{\cos 3x}\right) = 0 \iff \left[\begin{array}{l} \cos 2x = 0 \\ \cos 3x = -\cos x = \cos(\pi - x) \end{array}\right.$$
$$\iff \left[\begin{array}{l} 2x = \dfrac{\pi}{2} + n\pi \\ 3x = \pm(\pi - x) + 2m\pi \end{array}\right. \quad (m, n \in \mathbb{Z})$$
$$\iff \left[\begin{array}{l} x = \dfrac{\pi}{4} + n\dfrac{\pi}{2} \\ x = (2m + 1)\dfrac{\pi}{4} \\ x = (2m - 1)\dfrac{\pi}{2} \quad (\text{loại do điều kiện } (*)). \end{array}\right.$$

Vậy nghiệm của phương trình là $x = \dfrac{\pi}{4} + n\dfrac{\pi}{2}$ ($n \in \mathbb{Z}$).

**Cách 2:** Với điều kiện $(*)$, phương trình tương đương với:
$$\frac{\sin x}{\cos x}\left(\frac{\sin x}{\cos x} - \frac{\sin 3x}{\cos 3x}\right) = 2 \iff -\frac{\sin x\sin 2x}{\cos x\cos 3x} = 2$$
*(hoặc biến đổi trực tiếp ra $\dfrac{\sin^2 x}{\cos x\cos 3x} = 1 \iff 1 - \cos^2 x = \cos x(3\cos x - 4\cos^3 x) \iff 4\left(\cos^4 x - \cos^2 x + \dfrac{1}{4}\right) = 0 \iff \cos^2 x = \dfrac{1}{2}$).*

### Câu IV *(1 điểm)*

Để ý rằng hai đường thẳng $y = x + 2$ và $y = 8 - x$ vuông góc với nhau.
- Giao điểm của $y = x + 2$ và $y = 8 - x$ là $A(3, 5)$ (đỉnh góc vuông).
- Giao điểm của $y = x + 2$ và $y = \dfrac{x}{5} - \dfrac{2}{5}$ là $B(-3, -1)$.
- Giao điểm của $y = 8 - x$ và $y = \dfrac{x}{5} - \dfrac{2}{5}$ là $C(7, 1)$.

Tâm $O$ của đường tròn ngoại tiếp là trung điểm $BC$, nên $O(2, 0)$ và bán kính là:
$$R = \frac{1}{2}|\overrightarrow{BC}| = \frac{1}{2}\sqrt{10^2 + 2^2} = \sqrt{26}.$$
Vậy phương trình đường tròn cần tìm là $(x - 2)^2 + y^2 = 26$.

### Câu V *(1 điểm)*

$$8^{\sin^2 x} + 8^{\cos^2 x} = 10 + \cos 2y \iff 8^{\sin^2 x} + 8^{1 - \sin^2 x} - 9 = 1 + \cos 2y.$$
Đặt $t = 8^{\sin^2 x}$ ($1 \le t \le 8$), phương trình trở thành:
$$t + \frac{8}{t} - 9 = 2\cos^2 y \iff \frac{(t - 1)(t - 8)}{t} = 2\cos^2 y.$$
Vì vế trái $\le 0$ (do $1 \le t \le 8$) còn vế phải $\ge 0$, phương trình tương đương với:
$$\begin{cases} \left[\begin{array}{l} t = 1 \\ t = 8 \end{array}\right. \\ \cos^2 y = 0 \end{cases} \iff \begin{cases} \left[\begin{array}{l} 8^{\sin^2 x} = 1 \\ 8^{\sin^2 x} = 8 \end{array}\right. \\ \cos^2 y = 0 \end{cases} \iff \begin{cases} \sin 2x = 0 \\ \cos y = 0 \end{cases} \iff \begin{cases} x = \dfrac{k\pi}{2} \\ y = \dfrac{\pi}{2} + l\pi \end{cases} \quad (k, l \in \mathbb{Z}).$$

### Câu VIa *(1,5 điểm: 1) 0,75; 2) 0,75)*

1. Với $x \in (0, 1)$, ta có $x > x^2$, nên:
$$\frac{1}{2 + x + x^2} < \frac{1}{2 + x^2 + x^2} = \frac{1}{2(1 + x^2)}.$$
Do đó:
$$\int_0^1 \frac{dx}{2 + x + x^2} < \int_0^1 \frac{dx}{2(1 + x^2)} = \frac{1}{2}\int_0^1 \frac{dx}{1 + x^2} = \left.\frac{1}{2}\operatorname{arctg} x\right|_0^1 = \frac{\pi}{8}.$$

2. Ta có:
$$x^4 + 2 = (x^2 + \sqrt{2})^2 - 2\sqrt{2}x^2 = (x^2 + \sqrt{2})^2 - (\sqrt[4]{8}x)^2 = (x^2 + \sqrt[4]{8}x + \sqrt{2})(x^2 - \sqrt[4]{8}x + \sqrt{2}).$$
Vậy $a = \sqrt[4]{8}$, $b = \sqrt{2}$, $c = -\sqrt[4]{8}$, $d = \sqrt{2}$ thỏa mãn bài ra.

### Câu VIb *(1,5 điểm: 1) 0,75; 2) 0,75)*

1. Ta biến đổi:
$$f(x) = \sin\left(x - \frac{\pi}{4}\right)(2 + \sin 2x) = 2\sin\left(x - \frac{\pi}{4}\right) + \sin\left(x - \frac{\pi}{4}\right)\sin 2x$$
$$= 2\sin\left(x - \frac{\pi}{4}\right) + \frac{1}{2}\cos\left(x + \frac{\pi}{4}\right) - \frac{1}{2}\cos\left(3x - \frac{\pi}{4}\right).$$
Vậy nguyên hàm $F(x)$ của $f(x)$ có dạng:
$$F(x) = -2\cos\left(x - \frac{\pi}{4}\right) + \frac{1}{2}\sin\left(x + \frac{\pi}{4}\right) - \frac{1}{6}\sin\left(3x - \frac{\pi}{4}\right) + C,$$
trong đó $C$ là hằng số tùy ý.

2. Với $-2 \le p \le 2$ ta có $2 - p \ge 0$, nên:
$$x^4 + px^2 + 1 = (x^2 + 1)^2 - (2 - p)x^2 = (x^2 + 1)^2 - (\sqrt{2 - p}\,x)^2 = (x^2 + \sqrt{2 - p}\,x + 1)(x^2 - \sqrt{2 - p}\,x + 1).$$
Vậy $a = \sqrt{2 - p}$, $b = 1$, $c = -\sqrt{2 - p}$, $d = 1$ thỏa mãn đề bài.
