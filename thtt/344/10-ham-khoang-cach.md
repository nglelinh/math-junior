---
layout: thtt_article
title: "Hàm khoảng cách"
slug: "10-ham-khoang-cach"
section: "Giới thiệu về Toán học cao cấp"
author: "Nguyễn Văn Mậu (ĐHKHTN – ĐHQG Hà Nội)"
issue: 344
month: "02"
year: 2006
magazine_pages: "14–15, tiếp tr. 28–29"
pages: "14–15, tiếp tr. 28–29"
lang: vi
permalink: /thtt/344/10-ham-khoang-cach/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/photos/banner-toan-cao-cap.webp' | relative_url }}" alt="Chuyên mục Giới thiệu về Toán học cao cấp">
</figure>

Nội dung của các bài toán liên quan đến *bất đẳng thức hàm* rất phong phú. Chẳng hạn, khi xét cặp số không âm $x, y$ thỏa mãn $x + y = 1$, ta có hàng loạt bất đẳng thức như $2(x^2 + y^2) \ge 1$; $4(x^3 + y^3) \ge 1$; $\sqrt{x} + \sqrt{y} \ge 1$;... Từ đây nảy sinh câu hỏi: *Với những hàm số $f(x)$ nào xác định trên $[0, 1]$ có tính chất $f(x) + f(y) \ge 1$ với mọi $x, y \ge 0$, $x + y = 1$?* Trong bài này, chúng tôi giới thiệu ngắn gọn một vài lớp hàm số có tính chất tương tự như khoảng cách trong đo lường.

### 1. Hàm khoảng cách một biến

Với mỗi $x \in \mathbb{R}$ tương ứng điểm $A(x, 0)$ trên trục hoành, khoảng cách $\rho(OA) = \rho(x) = |x|$ thỏa mãn:
(i) $\rho(x) \ge 0, \forall x \in \mathbb{R}$; $\rho(x) = 0 \iff x = 0$;
(ii) $\rho(x + y) \le \rho(x) + \rho(y), \forall x, y \in \mathbb{R}$.

**Định nghĩa 1.** *Hàm số $f(x)$ xác định và liên tục trên $\mathbb{R}$ được gọi là **hàm khoảng cách** nếu nó thỏa mãn đồng thời:*
(i) $f(x) \ge 0, \forall x \in \mathbb{R}$; $f(x) = 0 \iff x = 0$ (1);
(ii) $f(x + y) \le f(x) + f(y), \forall x, y \in \mathbb{R}$ (2).

**Thí dụ 1.** *Chứng minh rằng hàm số $f(x) = |x|^\alpha$ là hàm khoảng cách khi và chỉ khi $\alpha \in (0; 1]$.*

**Lời giải.** Điều kiện (1) thỏa mãn khi và chỉ khi $\alpha > 0$. Với $x + y = 0$ thì (2) hiển nhiên đúng.
- Nếu $x > 0, y > 0$: $\left|\dfrac{x}{x+y}\right| + \left|\dfrac{y}{x+y}\right| = 1$, nên $\left|\dfrac{x}{x+y}\right|^\alpha + \left|\dfrac{y}{x+y}\right|^\alpha \ge 1$ với $\forall \alpha \in (0; 1]$ và $< 1$ với $\forall \alpha > 1$. Do đó khi $\alpha > 1$, $f$ không thỏa mãn (2).
- Nếu $x \ge 0 > y$ và $x + y > 0$: $\max\left\{\left|\dfrac{x}{x+y}\right|, \left|\dfrac{y}{x+y}\right|\right\} > 1$ nên $\left|\dfrac{x}{x+y}\right|^\alpha + \left|\dfrac{y}{x+y}\right|^\alpha \ge 1, \forall \alpha > 0$.
- Nếu $x + y < 0$: $|x + y| \le \max\{|x|, |y|\}$ nên $|x + y|^\alpha \le |x|^\alpha + |y|^\alpha, \forall \alpha > 0$.

Vậy $f(x) = |x|^\alpha$ là hàm khoảng cách khi và chỉ khi $\alpha \in (0; 1]$.

### 2. Hàm khoảng cách hai biến

Trên mặt phẳng tọa độ, khoảng cách $\rho(AB) = \rho(x - x_1, y - y_1) = \sqrt{(x - x_1)^2 + (y - y_1)^2}$ thỏa mãn tính không âm và bất đẳng thức tam giác $\rho(AC) \le \rho(AB) + \rho(BC)$.

**Định nghĩa 2.** *Hàm số $f(x, y)$ xác định và liên tục trên $\mathbb{R} \times \mathbb{R}$ được gọi là **hàm khoảng cách** nếu thỏa mãn:*
i) $f(x, y) \ge 0, \forall x, y \in \mathbb{R}$; $f(x, y) = 0 \iff (x, y) = (0, 0)$ (3);
ii) $f(x, y) = f(y, x), \forall x, y \in \mathbb{R}$;
iii) $f(x_1 - x_3, y_1 - y_3) \le f(x_1 - x_2, y_1 - y_2) + f(x_2 - x_3, y_2 - y_3)$ (4).

**Thí dụ 2.** *Chứng minh rằng hàm số $f(x, y) = (|x|^p + |y|^p)^{1/p}$ là hàm khoảng cách khi và chỉ khi $p \ge 1$.*

**Lời giải.** Điều kiện (3) đúng khi và chỉ khi $p > 0$. Với $p = 1$, (4) hiển nhiên đúng. Với $p > 1$, áp dụng bất đẳng thức Minkowski (suy ra từ bất đẳng thức Hölder):

$$f(x_1 - x_3, y_1 - y_3) = \left(|x_1 - x_3|^p + |y_1 - y_3|^p\right)^{1/p} \le \left(|x_1 - x_2|^p + |y_1 - y_2|^p\right)^{1/p} + \left(|x_2 - x_3|^p + |y_2 - y_3|^p\right)^{1/p}$$

$$= f(x_1 - x_2, y_1 - y_2) + f(x_2 - x_3, y_2 - y_3).$$

Vậy $f(x, y)$ là hàm khoảng cách khi và chỉ khi $p \ge 1$.

### 3. Hàm khoảng cách nhiều biến

Trong $\mathbb{R}^n$, tích vô hướng của $a = (a_1, \ldots, a_n)$ và $b = (b_1, \ldots, b_n)$ được định nghĩa là $(a, b) = \sum_{j=1}^n a_j b_j$ (5), thỏa mãn 5 tính chất: (i) $(a, a) \ge 0$; (ii) $(a, a) = 0 \iff a = 0$; (iii) $(a, b) = (b, a)$; (iv) $(\alpha a, b) = \alpha(a, b)$; (v) $(a, b + c) = (a, b) + (a, c)$.

**Định nghĩa 3.** *Không gian vectơ với tích $(a, b)$ có các tính chất (i)–(v) gọi là **không gian với tích trong**.*

**Thí dụ 3.** Với bộ số dương $(\gamma_j)_{j=1}^n$, tích vô hướng có trọng $(a, b) = \sum_{j=1}^n \gamma_j a_j b_j$ (6) là một tích trong.

**Định lí 1 (Bất đẳng thức Cauchy–Schwarz).** *Đối với mọi không gian với tích trong, ta có*

$$(a, b) \le (a, a)^{1/2}(b, b)^{1/2} \qquad (7).$$

*Đẳng thức xảy ra đối với cặp vectơ khác $0$ khi và chỉ khi $b = \lambda a$ ($\lambda > 0$, hoặc đối với $|(a, b)|$ khi $b = \lambda a, \lambda \ne 0$).*

**Chứng minh.** Từ $(v - w, v - w) \ge 0$ suy ra $(v, w) \le \dfrac{1}{2}(v, v) + \dfrac{1}{2}(w, w)$ (8). Với $v, w \ne 0$, đặt $\hat{v} = \dfrac{v}{(v,v)^{1/2}}$, $\hat{w} = \dfrac{w}{(w,w)^{1/2}}$ thì $(\hat{v}, \hat{w}) \le 1$, suy ra (7).

**Định lí 2 (Bất đẳng thức Bunhiacovski dạng tích phân).** *Với mọi cặp hàm số $f(t), g(t)$ liên tục trên $[\alpha, \beta]$, ta có*

$$\left(\int_\alpha^\beta f(t)g(t)\,dt\right)^2 \le \int_\alpha^\beta (f(t))^2\,dt \cdot \int_\alpha^\beta (g(t))^2\,dt.$$

**Chứng minh.** Từ $\int_\alpha^\beta (f(t) + \lambda g(t))^2\,dt \ge 0, \forall \lambda \in \mathbb{R}$, suy ra $A\lambda^2 + 2B\lambda + C \ge 0, \forall \lambda \in \mathbb{R}$ với $A = \int_\alpha^\beta g^2\,dt$, $B = \int_\alpha^\beta fg\,dt$, $C = \int_\alpha^\beta f^2\,dt$. Áp dụng định lí dấu tam thức bậc hai ta có $B^2 - AC \le 0$ (đpcm).

**Thí dụ 4 & 5.** Trên không gian $V = C[\alpha, \beta]$, các tích $(f, g) = \int_\alpha^\beta f(t)g(t)\,dt$ (9) và tích có trọng $(f, g) = \int_\alpha^\beta \omega(t)f(t)g(t)\,dt$ (với $\omega(t) > 0$ liên tục trên $[\alpha, \beta]$) đều là các tích trong.

Tổng quát hơn, ta xét lớp hàm nhiều biến $F(\bar{x}) = F(x_1, \ldots, x_n)$ thỏa mãn: $F(\bar{x}) > 0$ ($\forall \bar{x} \ne \bar{0}$); $F(t\bar{x}) = tF(\bar{x})$ ($\forall t \ge 0$); và $F(\bar{x}) + F(\bar{y}) \ge F(\bar{x} + \bar{y})$.

### 4. Một số hàm số liên quan

**Thí dụ 6.** *Cho $f: \mathbb{R}^2 \to \mathbb{R}$ thỏa mãn: (i) $f(x, x) \ge 0$ và $f(x, x) = 0 \iff x = 0$; (ii) $f(x, ky_1 + y_2) = kf(x, y_1) + f(x, y_2)$; (iii) $f(x, y) = f(y, x)$. Chứng minh:*
a) $|f(x, y)|^2 = f(x, x)f(y, y)$ với mọi $x, y \in \mathbb{R}$;
b) $\sqrt{f(x + y, x + y)} \le \sqrt{f(x, x)} + \sqrt{f(y, y)}$ với mọi $x, y \in \mathbb{R}$.

**Lời giải.** Từ (ii) với $y_1 = y_2 = y$ được $f(x, ky) = kf(x, y)$. Do đó $f(x, y) = f(x, y \cdot 1) = yf(x, 1) = xyf(1, 1)$ (10). Suy ra $f(x, x) = x^2 f(1, 1)$, $f(y, y) = y^2 f(1, 1)$ (11) và $f(x + y, x + y) = (x + y)^2 f(1, 1)$ (12). Từ (10), (11), (12) có ngay đpcm.

**Thí dụ 7.** *Cho $p > 1$. Chứng minh rằng hàm số $f(x) = f(x_1, \ldots, x_n) = \left(\sum_{i=1}^n |x_i|^p\right)^{1/p}$ thỏa mãn $f(x + y) \le f(x) + f(y)$ (13).*

**Lời giải.** Là hệ quả trực tiếp của bất đẳng thức Minkowski:

$$f(x + y) = \left(\sum_{i=1}^n |x_i + y_i|^p\right)^{1/p} \le \left(\sum_{i=1}^n (|x_i| + |y_i|)^p\right)^{1/p} \le \left(\sum_{i=1}^n |x_i|^p\right)^{1/p} + \left(\sum_{i=1}^n |y_i|^p\right)^{1/p} = f(x) + f(y).$$

### Bài tập

Kí hiệu $(\bar{x}, \bar{y}) = \sum_{j=1}^n x_j y_j$. Đặt $G(\bar{y}) = \max_{\bar{x}} \dfrac{(\bar{x}, \bar{y})}{F(\bar{x})}$ (gọi $G(\bar{y})$ là *hàm tựa*). Chứng minh rằng ta luôn có:

$$F(\bar{y}) = \max_{\bar{x}} \frac{(\bar{x}, \bar{y})}{G(\bar{x})} \qquad \text{và} \qquad (\bar{x}, \bar{y}) \le F(\bar{x})G(\bar{y}).$$
