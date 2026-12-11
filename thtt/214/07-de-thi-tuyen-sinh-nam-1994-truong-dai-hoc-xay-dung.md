---
layout: thtt_article
title: "Đề thi tuyển sinh năm 1994 trường Đại học Xây dựng"
slug: "07-de-thi-tuyen-sinh-nam-1994-truong-dai-hoc-xay-dung"
section: "Đề thi tuyển sinh đại học"
author: "Bùi Quang Trường"
issue: 214
month: "4"
year: 1995
magazine_pages: "14–15, Bìa 3"
pages: "14–15, Bìa 3"
lang: vi
permalink: /thtt/214/07-de-thi-tuyen-sinh-nam-1994-truong-dai-hoc-xay-dung/
---

*Môn thi: Toán (thời gian làm bài: 180 phút)*

## Đề thi

### Câu I

1) Khảo sát sự biến thiên và vẽ đồ thị của hàm số $y = \dfrac{x^2 - x + 1}{x^2 - 1}$.
2) Chứng minh: $\cos x > 1 - \dfrac{x^2}{2}$, với mọi $x \ne 0$.
3) Tìm giá trị nhỏ nhất của hàm số: $y = |x - 1| + |x - 2| + |x - a|$, với $a$ là tham số.

### Câu II

1) Giải bất phương trình:
$$\frac{\operatorname{tg}\dfrac{\pi x}{4} + 2x + 3}{\sqrt{4 - x^2} - x} > 0.$$
2) Giải và biện luận hệ phương trình:
$$\begin{cases} 2^x + 4^y = 1 \\ x + 2y = a \end{cases} \quad \text{với } a \text{ là tham số.}$$

### Câu III

1) Cho phương trình $\sin^6 x + \cos^6 x = a\sin 2x$.
   a) Tìm nghiệm khi $a = 1$;
   b) Tìm $a$ để phương trình có nghiệm.
2) Chứng minh rằng một tam giác là đều nếu ba cạnh $a, b, c$ và bán kính đường tròn nội tiếp $r$ thỏa mãn $a^2 + b^2 + c^2 = 36r^2$.

### Câu IV *(Thí sinh chỉ làm một trong hai phần A, B sau đây)*

**Phần A**
1) Tính thể tích của hình xuyến tạo nên do quay hình tròn $x^2 + (y - 2)^2 \le 1$ quanh trục $Ox$.
2) Viết phương trình chính tắc của đường thẳng qua điểm $M(1; 5; 0)$ và cắt cả hai đường thẳng:
$$(d_1): \begin{cases} 2x - z - 1 = 0 \\ x + y - 4 = 0 \end{cases}; \qquad (d_2): \begin{cases} 3x + y - 2 = 0 \\ y - z - 2 = 0 \end{cases}.$$

**Phần B**
Cho hình chóp $SABCD$, $B$ và $D$ luôn nhìn $AC$ dưới một góc vuông; $SA = a$ và $SA$ vuông góc với đáy $ABCD$. Mặt phẳng $(Q)$ qua $A$, vuông góc với $SC$ và cắt $SB, SC, SD$ tại $B', C', D'$.
1) Chứng minh rằng tứ giác $AB'C'D'$ nội tiếp được trong một đường tròn.
2) Cho $AC = b$, $AB = AD = x$ ($x$ thay đổi).
   a) Tìm diện tích của tứ giác $AB'C'D'$ theo $a, b, x$.
   b) Tìm $x$ để tứ giác $AB'C'D'$ là hình vuông.

## Đáp án

### Câu I (3 điểm)

**1) (1,5 điểm)**

a) *(0,5 điểm)* Hàm xác định với mọi $x \ne \pm 1$.
$$y' = \frac{x^2 - 4x + 1}{(x^2 - 1)^2} = 0 \quad \text{khi } x = 2 \pm \sqrt{3}.$$

b) *(0,5 điểm)* Bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $2 - \sqrt{3}$ | | $1$ | | $2 + \sqrt{3}$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $\parallel$ | $+$ | $0$ | $-$ | $\parallel$ | $-$ | $0$ | $+$ | |
| $y$ | $1$ | $\nearrow$ | $+\infty \;\parallel\; -\infty$ | $\nearrow$ | $y_{\text{CĐ}}$ | $\searrow$ | $-\infty \;\parallel\; +\infty$ | $\searrow$ | $y_{\text{CT}}$ | $\nearrow$ | $1$ |

$$y_{\text{CĐ}} = y(2 - \sqrt{3}) = -\frac{\sqrt{3}}{2}; \qquad y_{\text{CT}} = y(2 + \sqrt{3}) = \frac{\sqrt{3}}{2}.$$

c) *(Tiệm cận và đồ thị 0,5 điểm)* Tiệm cận đứng $x = \pm 1$; tiệm cận ngang $y = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-12-dhxd-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số y = (x^2 - x + 1)/(x^2 - 1)">
  <figcaption>Đồ thị hàm số $y = \dfrac{x^2 - x + 1}{x^2 - 1}$</figcaption>
</figure>

**2) (0,75 điểm)** Với $x \ne 0$, $\cos x > 1 - \dfrac{x^2}{2} \iff f(x) = \cos x - 1 + \dfrac{x^2}{2} > 0$.

Ta có $f'(x) = x - \sin x$; $f''(x) = 1 - \cos x > 0$, khi $x \in (0, \pi/2)$ nên $f'(x)$ tăng và $f'(x) > f'(0) = 0$. Còn với $x \ge \pi/2$ thì $f'(x) \ge \dfrac{\pi}{2} - \sin x > 0$. Vậy $f'(x) > 0$ với mọi $x > 0$. Do $f'(x)$ lẻ nên $f'(x) < 0$, $\forall x < 0$, suy ra với mọi $x \ne 0$ có $f(x) > f(0) = 0$.

**3) (0,75 điểm)** Xét hàm $y = |x - m| + |x - n| + |x - p|$ (với $m, n, p$ là ba số thực mà $m \le n \le p$). Ta có:
$$y = \begin{cases} m + n + p - 3x & \text{nếu } x < m, \\ n + p - m - x & \text{nếu } m \le x < n, \\ p - m - n + x & \text{nếu } n \le x < p, \\ 3x - m - n - p & \text{nếu } p \le x. \end{cases}$$

Vậy $y$ đạt giá trị nhỏ nhất tại $n$; $y_{\min} = p - m$.

Áp dụng vào hàm đã cho, ta có:
- Nếu $a < 1$, thì $y_{\min} = y(1) = 2 - a$;
- Nếu $1 \le a < 2$, thì $y_{\min} = y(a) = 1$;
- Nếu $2 \le a$, thì $y_{\min} = y(2) = a - 1$.

### Câu II (2 điểm)

**1) (1 điểm)** Điều kiện: $-2 < x < 2$ và $x \ne \sqrt{2}$.

Tử thức bằng $0$ khi $x = -1$ và đồng biến, nên tử thức đổi dấu từ âm sang dương. Mẫu thức có nghiệm $x = \sqrt{2}$ và đổi dấu từ dương sang âm. Ta có bảng dấu sau:

| $x$ | $-2$ | | $-1$ | | $\sqrt{2}$ | | $2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\operatorname{tg}\dfrac{\pi x}{4} + 2x + 3$ | | $-$ | $0$ | $+$ | | $+$ | |
| $\sqrt{4 - x^2} - x$ | | $+$ | | $+$ | $0$ | $-$ | |
| Vế trái | | $-$ | $0$ | $+$ | $\parallel$ | $-$ | |

Nghiệm của bất phương trình là $-1 < x < \sqrt{2}$.

**2) (1 điểm)** Thay $2y = a - x$ vào phương trình đầu được:
$$2^x + 2^{a - x} = 1 \iff (2^x)^2 - 2^x + 2^a = 0.$$
$$\Delta = 1 - 4 \cdot 2^a \ge 0 \iff a \le -2.$$

Khi đó $2^x = \dfrac{1 \pm \sqrt{1 - 4 \cdot 2^a}}{2}$, cả hai nghiệm đều dương, nên hệ phương trình có hai nghiệm là:
$$\begin{cases} x_1 = \log_2\left(1 + \sqrt{1 - 4 \cdot 2^a}\right) - 1, \\ y_1 = \dfrac{1}{2}\left(a + 1 - \log_2\left(1 + \sqrt{1 - 4 \cdot 2^a}\right)\right) = \dfrac{1}{2}\left[\log_2\left(1 - \sqrt{1 - 4 \cdot 2^a}\right) - 1\right] \end{cases}$$
và
$$\begin{cases} x_2 = \log_2\left(1 - \sqrt{1 - 4 \cdot 2^a}\right) - 1, \\ y_2 = \dfrac{1}{2}\left[\log_2\left(1 + \sqrt{1 - 4 \cdot 2^a}\right) - 1\right]. \end{cases}$$

Nếu $a > -2$ thì hệ vô nghiệm.

### Câu III (2 điểm)

**1) (1 điểm)**

a) *(0,25 điểm)* $\sin^6 x + \cos^6 x = 1 - 3\sin^2 x \cos^2 x = 1 - \dfrac{3}{4}\sin^2 2x$, phương trình đưa về:
$$3t^2 + 4at - 4 = 0 \quad \text{với } t = \sin 2x. \tag{1}$$
*(0,25 điểm)* Khi $a = 1$ có $t = \dfrac{2}{3}$ và $t = -2$ (loại).
$$x = \frac{(-1)^k}{2}\arcsin\frac{2}{3} + \frac{k\pi}{2} \quad (k \in \mathbb{Z}).$$

b) *(0,5 điểm)* Để phương trình đã cho có nghiệm thì (1) phải có nghiệm thuộc $[-1, 1]$. Đặt $f(t) = 3t^2 + 4at - 4$. Điều trên xảy ra khi:
$$f(-1) \cdot f(1) \le 0 \quad (2) \qquad \text{hoặc} \qquad \begin{cases} f(1) > 0 \\ f(-1) > 0 \\ \left|-\dfrac{2a}{3}\right| < 1 \end{cases} \quad (3).$$

$$(2) \iff (-1 - 4a)(-1 + 4a) \le 0 \iff |a| \ge \frac{1}{4};$$
còn (3) vô nghiệm.

**2) (1 điểm)** Ta có:
$$a^2 + b^2 + c^2 = \frac{1}{2}(a^2 + b^2) + \frac{1}{2}(b^2 + c^2) + \frac{1}{2}(c^2 + a^2) \ge ab + bc + ca.$$

Mặt khác:
$$\begin{aligned}
36r^2 &= 36 \cdot \frac{S^2}{p^2} = \frac{72}{2p}(p - a)(p - b)(p - c) = \frac{9}{a + b + c} \cdot 8(p - a)(p - b)(p - c) \\
      &= \frac{9}{a + b + c} \cdot 2\sqrt{(p - a)(p - b)} \cdot 2\sqrt{(p - b)(p - c)} \cdot 2\sqrt{(p - c)(p - a)} \\
      &\le \frac{9}{a + b + c}(2p - a - b)(2p - b - c)(2p - c - a) = \frac{9abc}{a + b + c}.
\end{aligned}$$

Vậy ta có $ab + bc + ca \le \dfrac{9abc}{a + b + c} \iff a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \le 0$. Do đó $a = b = c$.

### Câu IV (3 điểm)

**Phần A**

**1) (1,5 điểm)**
$$V = \pi \int_{-1}^{1} \left(\left(2 + \sqrt{1 - x^2}\right)^2 - \left(2 - \sqrt{1 - x^2}\right)^2\right) dx = 16\pi \int_{0}^{1} \sqrt{1 - x^2}\, dx = 16\pi \int_{0}^{\pi/2} \cos^2 t\, dt = 4\pi^2.$$

**2) (1,5 điểm)** Mặt phẳng $(P)$ chứa $(d_1)$ có dạng $A(2x - z - 1) + B(x + y - 4) = 0$.

Để $(P)$ chứa $M(1; 5; 0)$ thì $A + 2B = 0$. Vậy $(P)$ chứa $M$ và $(d_1)$ có phương trình $(P): 3x - y - 2z + 2 = 0$.

Giao của $(P)$ với $(d_2)$ là nghiệm của hệ:
$$\begin{cases} 3x - y - 2z + 2 = 0 \\ 3x + y - 2 = 0 \\ y - z - 2 = 0. \end{cases}$$

Giao điểm đó là $N(0; 2; 0)$. Phương trình đường thẳng $MN$ là phương trình đường thẳng phải tìm:
$$\frac{x - 1}{1} = \frac{y - 5}{3}; \qquad z = 0.$$

**Phần B** *(Hình vẽ 0,25 điểm)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-13-dhxd-hinh-chop.svg' | relative_url }}" alt="Hình vẽ hình chóp SABCD và thiết diện AB'C'D'">
  <figcaption>Hình chóp $SABCD$ và thiết diện $AB'C'D'$</figcaption>
</figure>

**1) (1 điểm)**

a) *(0,75 điểm)* $(Q) \perp SC$ nên $SC \perp AB'$ (1). Theo giả thiết $BC \perp AB$, $SA \perp BC \implies BC \perp (SAB) \implies BC \perp AB'$ (2). Từ (1), (2) suy ra $AB' \perp (SBC)$. Vậy $AB' \perp B'C'$.

b) *(0,25 điểm)* Tương tự ta có $\widehat{AD'C'} = 1\text{v}$. $B'$ và $D'$ nhìn $AC'$ dưới một góc vuông nên tứ giác $AB'C'D'$ nội tiếp được trong một đường tròn.

**2) (1,75 điểm)**

a) *(1 điểm)* Diện tích $AB'C'D'$ khi $AB = AD = x$ là $S = AB' \cdot B'C'$.
$$AB' = \frac{ax}{\sqrt{a^2 + x^2}}; \qquad AC' = \frac{ab}{\sqrt{a^2 + b^2}};$$
$$B'C' = \sqrt{AC'^2 - AB'^2}, \qquad S = \frac{a^3 x \sqrt{b^2 - x^2}}{\sqrt{a^2 + b^2}\,(a^2 + x^2)}.$$

b) *(0,75 điểm)* Tứ giác $AB'C'D'$ là hình vuông khi $AB' = B'C'$, tức là:
$$\frac{ax}{\sqrt{a^2 + x^2}} = \frac{a^2 \sqrt{b^2 - x^2}}{\sqrt{a^2 + b^2}\sqrt{a^2 + x^2}} \iff x\sqrt{a^2 + b^2} = a\sqrt{b^2 - x^2} \iff x = \frac{ab}{\sqrt{2a^2 + b^2}}.$$
