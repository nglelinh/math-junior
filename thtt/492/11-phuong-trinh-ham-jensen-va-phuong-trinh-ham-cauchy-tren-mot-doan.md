---
layout: thtt_article
title: "Phương trình hàm Jensen và phương trình hàm Cauchy trên một đoạn"
slug: 11-phuong-trinh-ham-jensen-va-phuong-trinh-ham-cauchy-tren-mot-doan
section: "Phương pháp giải toán"
author: "Lê Quang Khanh"
issue: 492
month: "06"
year: 2018
magazine_pages: "35-41"
pages: [37, 38, 39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/492/11-phuong-trinh-ham-jensen-va-phuong-trinh-ham-cauchy-tren-mot-doan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Lê Quang Khanh (GV THPT chuyên Trần Quang Diệu, Hoài Ân, Bình Định)*

Chúng ta đã biết đến phương trình hàm Jensen và phương trình hàm Cauchy trên tập số thực. Bài viết này, chúng tôi trình bày một số vấn đề về phương trình hàm Jensen và phương trình hàm Cauchy trên một đoạn.

## I. Phương trình hàm Jensen trên một đoạn

### 1. Định nghĩa

Phương trình hàm Jensen trên một đoạn là phương trình hàm có dạng

$$f\left(\frac{x+y}{2}\right) = \frac{f(x) + f(y)}{2}, \quad \forall x, y \in [\alpha; \beta] \qquad (\mathrm{I}),$$

ở đây $f: [\alpha; \beta] \to \mathbb{R}$ là hàm số liên tục.

### 2. Tính chất

**Định lí 1.** *Nghiệm của phương trình $(\mathrm{I})$ là $f(x) = ax + b$ ($a, b$ là các hằng số).*

**Chứng minh.** Xét hàm số $\varphi: [0; 1] \to [\alpha; \beta]$ xác định bởi $\varphi(t) = (1 - t)\alpha + t\beta$, $\forall t \in [0; 1]$.

Ta có $\varphi(t)$ liên tục trên đoạn $[0; 1]$ và $\alpha \le \varphi(t) \le \beta$, $\forall t \in [0; 1]$. Khi đó nếu $f$ là nghiệm phương trình $(\mathrm{I})$ thì hàm $g(t) = f(\varphi(t))$, $\forall t \in [0; 1]$ là nghiệm của phương trình hàm

$$g\left(\frac{u+v}{2}\right) = \frac{g(u) + g(v)}{2}, \quad \forall u, v \in [0; 1]. \qquad (1)$$

Thật vậy, ta có

$$\begin{aligned}
g\left(\frac{u+v}{2}\right) &= f\left(\varphi\left(\frac{u+v}{2}\right)\right) = f\left(\left(1 - \frac{u+v}{2}\right)\alpha + \frac{u+v}{2}\beta\right) \\
&= f\left(\frac{((1-u)\alpha + u\beta) + ((1-v)\alpha + v\beta)}{2}\right) \\
&= \frac{f((1-u)\alpha + u\beta) + f((1-v)\alpha + v\beta)}{2} = \frac{f(\varphi(u)) + f(\varphi(v))}{2} = \frac{g(u) + g(v)}{2}.
\end{aligned}$$

Vì $f$ liên tục trên đoạn $[\alpha; \beta]$ và $\varphi$ liên tục trên đoạn $[0; 1]$ nên $g(t) = f(\varphi(t))$ liên tục trên đoạn $[0; 1]$. Để tìm hàm $f$, ta cần tìm hàm $g$ liên tục trên đoạn $[0; 1]$ và thỏa mãn $(1)$.

Đặt $g(0) = c$, $g(1) = d$ và $e = d - c$. Ta có:

$$g\left(\frac{1}{2}\right) = g\left(\frac{0+1}{2}\right) = \frac{g(0) + g(1)}{2} = \frac{c + c + (d - c)}{2} = c + \frac{1}{2}(d - c),$$

$$g\left(\frac{1}{2^2}\right) = g\left(\frac{0 + \frac{1}{2}}{2}\right) = \frac{g(0) + g\left(\frac{1}{2}\right)}{2} = \frac{c + c + \frac{1}{2}(d - c)}{2} = c + \frac{1}{2^2}(d - c).$$

Giả sử $g\left(\dfrac{1}{2^k}\right) = c + \dfrac{1}{2^k}(d - c)$, với $k \in \mathbb{N}^*$. Khi đó, ta có

$$g\left(\frac{1}{2^{k+1}}\right) = g\left(\frac{0 + \frac{1}{2^k}}{2}\right) = \frac{g(0) + g\left(\frac{1}{2^k}\right)}{2} = \frac{c + c + \frac{1}{2^k}(d - c)}{2} = c + \frac{1}{2^{k+1}}(d - c).$$

Vậy $g\left(\dfrac{1}{2^n}\right) = c + \dfrac{1}{2^n}(d - c) = c + \dfrac{1}{2^n}e$, $\forall n \in \mathbb{N}^*$ $(2)$.

Với mỗi $n \in \mathbb{N}$, ta chứng minh:

$$g\left(\frac{2m}{2^{n+1}}\right) = e\frac{2m}{2^{n+1}} + c, \quad g\left(\frac{2m+1}{2^{n+1}}\right) = e\frac{2m+1}{2^{n+1}} + c, \quad \forall m \in \mathbb{N},\ 2m < 2m+1 \le 2^{n+1}. \qquad (3)$$

Với $n = 0$ thì $(3)$ đúng vì $g(0) = c$, $g\left(\frac{1}{2}\right) = \frac{1}{2}e + c$ (theo $(2)$) và $g\left(\frac{2}{2}\right) = g(1) = d = e + c = e\frac{2}{2} + c$.

Giả sử $(3)$ đúng với $n = k \ge 0$, ta chứng minh $(3)$ đúng với $n = k + 1$, tức là:

$$g\left(\frac{2m'}{2^{k+2}}\right) = e\frac{2m'}{2^{k+2}} + c, \quad g\left(\frac{2m'+1}{2^{k+2}}\right) = e\frac{2m'+1}{2^{k+2}} + c, \quad \forall m' \in \mathbb{N},\ 2m' < 2m'+1 \le 2^{k+2}. \qquad (4)$$

Vì $2m' < 2m' + 1 \le 2^{k+2}$ nên $m' < 2^{k+1}$ và $m' + 1 \le 2^{k+1}$. Do đó, theo giả thiết quy nạp ta có

$$g\left(\frac{m'}{2^{k+1}}\right) = e\frac{m'}{2^{k+1}} + c, \qquad g\left(\frac{m'+1}{2^{k+1}}\right) = e\frac{m'+1}{2^{k+1}} + c.$$

Khi đó, ta có $g\left(\dfrac{2m'}{2^{k+2}}\right) = g\left(\dfrac{m'}{2^{k+1}}\right) = e\dfrac{2m'}{2^{k+2}} + c$ và

$$g\left(\frac{2m'+1}{2^{k+2}}\right) = g\left(\frac{\frac{m'+1}{2^{k+1}} + \frac{m'}{2^{k+1}}}{2}\right) = \frac{g\left(\frac{m'+1}{2^{k+1}}\right) + g\left(\frac{m'}{2^{k+1}}\right)}{2} = \frac{1}{2}\left(e\frac{2m'+1}{2^{k+1}} + 2c\right) = e\frac{2m'+1}{2^{k+2}} + c.$$

Suy ra $(4)$ đúng. Vậy $(3)$ đúng, hay với mỗi $n \in \mathbb{N}$, ta có

$$g\left(\frac{k}{2^{n+1}}\right) = e\frac{k}{2^{n+1}} + c, \quad \forall k \in \mathbb{N},\ k \le 2^{n+1}. \qquad (3')$$

Với $t \in [0; 1]$, $n \in \mathbb{N}$, ta có

$$[2^{n+1}t] \le 2^{n+1}t < [2^{n+1}t] + 1 \Rightarrow 0 \le t - \frac{[2^{n+1}t]}{2^{n+1}} < \frac{1}{2^{n+1}}, \quad 0 \le \frac{[2^{n+1}t]}{2^{n+1}} \le 1.$$

Hơn nữa $\lim_{n\to+\infty}\frac{1}{2^{n+1}} = 0$, suy ra $t = \lim_{n\to+\infty}\frac{[2^{n+1}t]}{2^{n+1}}$. Mà $g$ liên tục nên

$$g(t) = \lim_{n\to+\infty} g\left(\frac{[2^{n+1}t]}{2^{n+1}}\right) = \lim_{n\to+\infty} \left(e\frac{[2^{n+1}t]}{2^{n+1}} + c\right) = et + c, \quad \forall t \in [0; 1].$$

Thử lại ta thấy $g$ thỏa mãn $(1)$. Đặt $z = \varphi(t) \Rightarrow t = \dfrac{z - \alpha}{\beta - \alpha} \in [0; 1]$. Từ $g(t) = f(\varphi(t))$ ta có

$$f(z) = g\left(\frac{z - \alpha}{\beta - \alpha}\right) = e\frac{z - \alpha}{\beta - \alpha} + c = az + b, \quad \forall z \in [\alpha; \beta],$$

với $a = \dfrac{e}{\beta - \alpha}$, $b = -\dfrac{e\alpha}{\beta - \alpha} + c$. Thử lại ta thấy $f(x) = ax + b$ ($\forall x \in [\alpha; \beta]$, $a, b$ là hằng số) thỏa mãn $(\mathrm{I})$. $\square$

---

**Thí dụ 1.** *Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[1; 2]$ và thỏa mãn điều kiện:*

$$(x + y)f\left(\frac{x+y}{2}\right) = xf(x) + yf(y), \quad \forall x, y \in [1; 2]. \qquad (1)$$

**Lời giải.** Viết phương trình $(1)$ dưới dạng

$$\frac{x+y}{2}f\left(\frac{x+y}{2}\right) = \frac{xf(x) + yf(y)}{2}, \quad \forall x, y \in [1; 2].$$

Đặt $g(x) = xf(x)$, $\forall x \in [1; 2]$. Khi đó $g$ liên tục trên đoạn $[1; 2]$ và thỏa mãn $g\left(\frac{x+y}{2}\right) = \frac{g(x) + g(y)}{2}$, $\forall x, y \in [1; 2]$. Theo Định lí 1, $g(x) = ax + b$, $\forall x \in [1; 2]$ với $a, b$ là hằng số tùy ý. Do đó $f(x) = a + \dfrac{b}{x}$, $\forall x \in [1; 2]$ ($a, b$ là các hằng số tùy ý).

**Thí dụ 2.** *Tìm tất cả các hàm số $f(x)$ dương, liên tục trên đoạn $[-3; 4]$ và thỏa mãn điều kiện:*

$$f\left(\frac{x+y}{2}\right) = \sqrt{f(x)f(y)}, \quad \forall x, y \in [-3; 4]. \qquad (1)$$

**Lời giải.** Ta viết phương trình $(1)$ dưới dạng

$$\ln f\left(\frac{x+y}{2}\right) = \frac{\ln f(x) + \ln f(y)}{2}, \quad \forall x, y \in [-3; 4].$$

Đặt $g(x) = \ln f(x)$, $\forall x \in [-3; 4]$. Khi đó $g$ liên tục trên đoạn $[-3; 4]$ và thỏa mãn phương trình hàm Jensen trên $[-3; 4]$. Theo Định lí 1, $g(x) = ax + b$, $\forall x \in [-3; 4]$ ($a, b$ là hằng số). Vậy nghiệm của bài toán là $f(x) = e^{ax+b}$, $\forall x \in [-3; 4]$, với $a, b$ là các hằng số.

---

## II. Phương trình hàm Cauchy trên một đoạn

### 1. Định nghĩa

Phương trình hàm Cauchy trên một đoạn là phương trình hàm có dạng

$$f(x + y) = f(x) + f(y), \quad \forall x, y, x+y \in [\alpha; \beta] \qquad (\mathrm{II}),$$

ở đây $f: [\alpha; \beta] \to \mathbb{R}$ là hàm số liên tục.

Để tìm hàm $f$, ta xét các trường hợp sau:

- **TH1:** $[\alpha; \beta] \cap [2\alpha; 2\beta] = \varnothing$. Khi đó $\forall x, y \in [\alpha; \beta]$, ta có $2\alpha \le x + y \le 2\beta \Rightarrow x + y \in [2\alpha; 2\beta] \Rightarrow x + y \notin [\alpha; \beta]$. Như vậy, mọi hàm số liên tục $f: [\alpha; \beta] \to \mathbb{R}$ đều là nghiệm của phương trình $(\mathrm{II})$.

- **TH2:** $[\alpha; \beta] \cap [2\alpha; 2\beta] = [\alpha_1; \beta_1] \ne \varnothing$.
  Với mọi $x \in [\alpha_1; \beta_1]$, ta có $x \in [2\alpha; 2\beta] \Rightarrow \frac{x}{2} \in [\alpha; \beta]$. Khi đó:

  $$f(x) = f\left(\frac{x}{2} + \frac{x}{2}\right) = 2f\left(\frac{x}{2}\right) \Rightarrow f\left(\frac{x}{2}\right) = \frac{f(x)}{2}, \quad \forall x \in [\alpha_1; \beta_1].$$

  Do đó $\forall x, y \in [\alpha_1; \beta_1]$, ta có

  $$f\left(\frac{x+y}{2}\right) = f\left(\frac{x}{2} + \frac{y}{2}\right) = f\left(\frac{x}{2}\right) + f\left(\frac{y}{2}\right) = \frac{f(x) + f(y)}{2}.$$

  Như vậy, $f$ là nghiệm phương trình hàm Jensen trên đoạn $[\alpha_1; \beta_1]$. Theo Định lí 1, ta có

  $$f(x) = ax + b, \quad \forall x \in [\alpha_1; \beta_1] \quad (a, b \text{ là hằng số}). \qquad (1)$$

  Trong trường hợp 2, ta xét các trường hợp con sau:

  - **TH2.1:** $\alpha > 0$. Khi đó $2\alpha \le \beta$ hay $\alpha \le \frac{1}{2}\beta$ $(2)$, và $\alpha_1 = 2\alpha$, $\beta_1 = \beta$.
    Vì $\alpha_1 = 2\alpha \in [\alpha_1; \beta_1]$ nên theo $(1)$:
    $$a(2\alpha) + b = f(2\alpha) = 2f(\alpha) \Rightarrow f(\alpha) = a\alpha + \frac{b}{2}.$$
    Với $x \in [\alpha; \beta - \alpha] \Rightarrow x + \alpha \in [2\alpha; \beta] = [\alpha_1; \beta_1]$. Theo $(1)$:
    $$a(x+\alpha) + b = f(x+\alpha) = f(x) + f(\alpha) = f(x) + a\alpha + \frac{b}{2} \Rightarrow f(x) = ax + \frac{b}{2}, \quad \forall x \in [\alpha; \beta - \alpha]. \qquad (3)$$
    - Nếu $\alpha \le \frac{1}{3}\beta$: ta có $\alpha < 2\alpha = \alpha_1 \le \beta - \alpha < \beta = \beta_1$, nên $\alpha_1 \in [\alpha; \beta - \alpha] \cap [\alpha_1; \beta_1]$. So sánh $(1)$ và $(3)$ tại $\alpha_1 = 2\alpha$ cho $2a\alpha + b = 2a\alpha + \frac{b}{2} \Rightarrow b = 0$. Vậy $f(x) = ax$, $\forall x \in [\alpha; \beta]$.
    - Nếu $\frac{1}{3}\beta < \alpha \le \frac{1}{2}\beta$: ta có $\alpha \le \beta - \alpha < 2\alpha \le \beta$. Hàm $f$ có dạng
      $$f(x) = \begin{cases} ax + \dfrac{b}{2}, & x \in [\alpha; \beta - \alpha] \\ g(x), & x \in [\beta - \alpha; 2\alpha] \\ ax + b, & x \in [2\alpha; \beta] = [\alpha_1; \beta_1] \end{cases} \qquad (4)$$
      trong đó $g$ liên tục trên $[\beta - \alpha; 2\alpha]$ sao cho $g(\beta - \alpha) = a(\beta - \alpha) + \frac{b}{2}$ và $g(2\alpha) = 2a\alpha + b$. Thử lại: nếu $x \notin [\alpha; \beta - \alpha]$ hoặc $y \notin [\alpha; \beta - \alpha]$ thì $x + y > \beta \notin [\alpha; \beta]$; nếu $x, y \in [\alpha; \beta - \alpha]$ và $x + y \in [2\alpha; \beta]$ thì $f(x) + f(y) = (ax + \frac{b}{2}) + (ay + \frac{b}{2}) = a(x+y) + b = f(x+y)$.

  - **TH2.2:** $\beta < 0$. Khi đó $\alpha \le 2\beta$ $(5)$ và $\alpha_1 = \alpha$, $\beta_1 = 2\beta$.
    Tương tự, $f(\beta) = a\beta + \frac{b}{2}$ và
    $$f(x) = ax + \frac{b}{2}, \quad \forall x \in [\alpha - \beta; \beta]. \qquad (6)$$
    - Nếu $\alpha \le 3\beta$: so sánh $(1)$ và $(6)$ tại $\beta_1 = 2\beta$ cho $b = 0$, suy ra $f(x) = ax$, $\forall x \in [\alpha; \beta]$.
    - Nếu $3\beta < \alpha \le 2\beta < 0$: ta có $\alpha \le 2\beta < \alpha - \beta \le \beta$, và nghiệm là
      $$f(x) = \begin{cases} ax + b, & x \in [\alpha; 2\beta] = [\alpha_1; \beta_1] \\ h(x), & x \in [2\beta; \alpha - \beta] \\ ax + \dfrac{b}{2}, & x \in [\alpha - \beta; \beta] \end{cases} \qquad (7)$$
      trong đó $h$ liên tục trên $[2\beta; \alpha - \beta]$ sao cho $h(2\beta) = 2a\beta + b$ và $h(\alpha - \beta) = a(\alpha - \beta) + \frac{b}{2}$.

  - **TH3:** $\alpha \le 0 \le \beta$. Khi đó $[\alpha; \beta] \cap [2\alpha; 2\beta] = [\alpha; \beta]$, nên $f(x) = ax + b$, $\forall x \in [\alpha; \beta]$. Vì $0 \in [\alpha; \beta]$ nên $f(0) = f(0+0) = 2f(0) \Rightarrow b = 0$. Vậy $f(x) = ax$, $\forall x \in [\alpha; \beta]$.

### 2. Tính chất

**Định lí 2.** *Cho phương trình hàm Cauchy $f(x + y) = f(x) + f(y)$, $\forall x, y, x+y \in [\alpha; \beta]$ $(\mathrm{II})$, trong đó $f: [\alpha; \beta] \to \mathbb{R}$ là hàm số liên tục.*

1. *Nếu $[\alpha; \beta] \cap [2\alpha; 2\beta] = \varnothing$ thì mọi hàm số liên tục $f: [\alpha; \beta] \to \mathbb{R}$ là nghiệm của $(\mathrm{II})$.*
2. *Nếu $[\alpha; \beta] \cap [2\alpha; 2\beta] \ne \varnothing$ ta có các trường hợp sau:*
   - *i) Nếu $\alpha \le 0 \le \beta$ hoặc $0 < \alpha \le \frac{1}{3}\beta$ hoặc $\alpha \le 3\beta < 0$ thì nghiệm tổng quát của $(\mathrm{II})$ là $f(x) = ax$, $\forall x \in [\alpha; \beta]$, với $a$ là hằng số.*
   - *ii) Nếu $0 < \frac{1}{3}\beta < \alpha \le \frac{1}{2}\beta$ thì nghiệm tổng quát của $(\mathrm{II})$ được xác định bởi công thức $(4)$.*
   - *iii) Nếu $3\beta < \alpha \le 2\beta < 0$ thì nghiệm tổng quát của $(\mathrm{II})$ được xác định bởi công thức $(7)$.*

---

### Các thí dụ áp dụng Định lí 2

**Thí dụ 1.** *Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[1; 3]$ và thỏa mãn $f(x + y) = f(x) + f(y)$, $\forall x, y, x+y \in [1; 3]$.*

**Lời giải.** Với $\alpha = 1, \beta = 3$, ta có $0 < \alpha \le \frac{1}{3}\beta$, nên theo Định lí 2, $f(x) = ax$, $\forall x \in [1; 3]$ ($a$ là hằng số).

**Thí dụ 2.** *Tìm tất cả các hàm số $f(x)$ dương, liên tục trên đoạn $[2; 5]$ và thỏa mãn $f(x + y) = f(x)f(y)$, $\forall x, y, x+y \in [2; 5]$.*

**Lời giải.** Đặt $g(x) = \ln f(x)$, $\forall x \in [2; 5]$, ta được $g(x + y) = g(x) + g(y)$, $\forall x, y, x+y \in [2; 5]$. Với $\alpha = 2, \beta = 5$, ta có $0 < \frac{1}{3}\beta < \alpha < \frac{1}{2}\beta$, nên theo Định lí 2:

$$g(x) = \begin{cases} ax + \dfrac{b}{2}, & x \in [2; 3] \\ h(x), & x \in [3; 4] \\ ax + b, & x \in [4; 5] \end{cases}$$

trong đó $a, b$ là hằng số và $h$ liên tục trên $[3; 4]$ thỏa $h(3) = 3a + \frac{b}{2}$, $h(4) = 4a + b$. Vậy $f(x) = e^{g(x)}$, $\forall x \in [2; 5]$.

**Thí dụ 3.** *Tìm tất cả các hàm số $f(x)$ xác định, liên tục trên đoạn $[1; 4]$ và thỏa mãn $f(xy) = f(x) + f(y)$, $\forall x, y, xy \in [1; 4]$.*

**Lời giải.** Đặt $t = \log_2 x \in [0; 2]$ và $g(t) = f(2^t)$, $\forall t \in [0; 2]$. Khi đó $g$ liên tục trên $[0; 2]$ và $g(t + u) = g(t) + g(u)$, $\forall t, u, t+u \in [0; 2]$. Vì $0 \in [0; 2]$, theo Định lí 2 ta có $g(t) = at$, $\forall t \in [0; 2]$. Suy ra $f(x) = a\log_2 x$, $\forall x \in [1; 4]$ ($a$ là hằng số tùy ý).

**Thí dụ 4.** *Tìm tất cả các hàm số $f(x)$ xác định, liên tục trên đoạn $[-5; -2]$ và thỏa mãn $f(x + y) = f(x) + f(y) + 2xy$, $\forall x, y, x+y \in [-5; -2]$.*

**Lời giải.** Đặt $g(x) = f(x) - x^2$, $\forall x \in [-5; -2]$. Phương trình trở thành $g(x + y) = g(x) + g(y)$, $\forall x, y, x+y \in [-5; -2]$. Với $\alpha = -5, \beta = -2$, ta có $3\beta < \alpha \le 2\beta < 0$, nên theo Định lí 2:

$$g(x) = \begin{cases} ax + b, & x \in [-5; -4] \\ h(x), & x \in [-4; -3] \\ ax + \dfrac{b}{2}, & x \in [-3; -2] \end{cases}$$

trong đó $a, b$ là các hằng số và $h$ liên tục trên $[-4; -3]$ sao cho $h(-4) = -4a + b$ và $h(-3) = -3a + \frac{b}{2}$. Vậy $f(x) = g(x) + x^2$, $\forall x \in [-5; -2]$.

**Thí dụ 5.** *Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[-3; -1]$, $f(x) > -1$ ($\forall x \in [-3; -1]$) và thỏa mãn $f(x + y) = f(x) + f(y) + f(x)f(y)$, $\forall x, y, x+y \in [-3; -1]$.*

**Lời giải.** Phương trình tương đương với $f(x+y) + 1 = (f(x) + 1)(f(y) + 1)$. Đặt $g(x) = f(x) + 1 > 0$ và $h(x) = \ln g(x)$, ta có $h(x+y) = h(x) + h(y)$, $\forall x, y, x+y \in [-3; -1]$. Với $\alpha = -3, \beta = -1$, ta có $\alpha \le 3\beta < 0$, nên theo Định lí 2, $h(x) = ax$. Vậy $f(x) = e^{ax} - 1$, $\forall x \in [-3; -1]$ ($a$ là hằng số).

**Thí dụ 6.** *Tìm tất cả các hàm số $g(x)$ liên tục trên đoạn $[-1; 1]$ và thỏa mãn $g(x) + g(y) = g(x + y) - xy - 1$, $\forall x, y, x+y \in [-1; 1]$.*

**Lời giải.** Đặt $f(x) = g(x) + 1 - \dfrac{x^2}{2}$, $\forall x \in [-1; 1]$. Khi đó $f(x) + f(y) = f(x+y)$, $\forall x, y, x+y \in [-1; 1]$. Vì $0 \in [-1; 1]$, theo Định lí 2 ta có $f(x) = ax$. Vậy $g(x) = \dfrac{x^2}{2} - 1 + ax$, $\forall x \in [-1; 1]$ ($a$ là hằng số).

**Thí dụ 7.** *Tìm tất cả các hàm số $f(x), g(x), h(x)$ dương, liên tục trên đoạn $[-1; 1]$ và thỏa mãn $f(x + y) = g(x)h(y)$, $\forall x, y, x+y \in [-1; 1]$.*

**Lời giải.** Lần lượt thay $x = 0, y = t$ và $y = 0, x = t$ ta được $h(t) = \frac{f(t)}{a}$ và $g(t) = \frac{f(t)}{b}$ với $a = g(0) > 0, b = h(0) > 0$. Phương trình trở thành $\frac{f(x+y)}{ab} = \frac{f(x)}{ab} \cdot \frac{f(y)}{ab}$. Đặt $\Phi(x) = \ln\frac{f(x)}{ab}$, ta có $\Phi(x+y) = \Phi(x) + \Phi(y)$ trên $[-1; 1]$. Vì $0 \in [-1; 1]$ nên $\Phi(x) = cx$. Vậy $f(x) = bae^{cx}$, $h(x) = be^{cx}$, $g(x) = ae^{cx}$, $\forall x \in [-1; 1]$, với $a, b, c$ là các hằng số ($a > 0, b > 0$).

**Thí dụ 8.** *Tìm tất cả các hàm số $f(x), g(x), h(x)$ liên tục trên đoạn $[-1; 1]$ và thỏa mãn $f(x + y) = g(x) + h(y)$, $\forall x, y, x+y \in [-1; 1]$.*

**Lời giải.** Đặt $a = g(0), b = h(0)$, thay $x = 0, y = t$ và $y = 0, x = t$ cho $h(t) = f(t) - a$ và $g(t) = f(t) - b$. Phương trình trở thành $f(x+y) = f(x) + f(y) - a - b$. Đặt $F(x) = f(x) - a - b$, ta có $F(x+y) = F(x) + F(y)$ trên $[-1; 1]$, suy ra $F(x) = cx$. Vậy $f(x) = cx + a + b$, $g(x) = cx + a$, $h(x) = cx + b$, $\forall x \in [-1; 1]$, với $a, b, c$ là các hằng số.

**Thí dụ 9.** *Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[-1; 1]$ và thỏa mãn $f(x + y) - f(x) = f(y + z) - f(z)$, $\forall x, y, z, x+y, y+z \in [-1; 1]$.*

**Lời giải.** Phương trình tương đương với $f(x+y) + f(z) = f(x) + f(y+z)$. Thế $z = 0$ ta được $f(x+y) + a = f(x) + f(y)$ với $a = f(0)$. Đặt $g(x) = f(x) - a$, ta được $g(x+y) = g(x) + g(y)$ trên $[-1; 1] \Rightarrow g(x) = cx$. Vậy $f(x) = cx + a$, $\forall x \in [-1; 1]$, với $a, c$ là các hằng số.

**Thí dụ 10.** *Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[1; 2018]$ và thỏa mãn $f(x + y) = 2018^x f(y) + 2018^y f(x)$, $\forall x, y, x+y \in [1; 2018]$.*

**Lời giải.** Đặt $g(x) = 2018^{-x} f(x)$, $\forall x \in [1; 2018]$. Khi đó $g(x)$ liên tục trên $[1; 2018]$ và thỏa mãn $g(x+y) = g(x) + g(y)$, $\forall x, y, x+y \in [1; 2018]$. Với $\alpha = 1, \beta = 2018$, ta có $0 < \alpha \le \frac{1}{3}\beta$, nên theo Định lí 2 ta có $g(x) = ax$, $\forall x \in [1; 2018]$. Vậy $f(x) = ax \cdot 2018^x$, $\forall x \in [1; 2018]$ ($a$ là hằng số).
