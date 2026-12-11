---
layout: thtt_article
title: "Một phương pháp chứng minh bất đẳng thức"
slug: "02-mot-phuong-phap-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Toàn (GV THCS Bắc Hải, Tiền Hải, Thái Bình)"
issue: 403
month: "01"
year: 2011
magazine_pages: "1–2, 10"
pages: "1–2, 10"
lang: vi
permalink: /thtt/403/02-mot-phuong-phap-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong quá trình chứng minh bất đẳng thức (BĐT), chúng ta gặp những BĐT mà ở đó các biến được hoán vị vòng quanh hay các biến có vai trò như nhau và đẳng thức xảy ra khi các biến bằng nhau. Bài viết này, xin giới thiệu với bạn đọc một phương pháp khá hiệu quả để giải quyết một số bài toán thuộc dạng này thông qua các thí dụ sau.

### Thí dụ 1

*Cho $x, y, z > 0$. Chứng minh rằng*

$$\sqrt{x^2 + xy + 2y^2} + \sqrt{y^2 + yz + 2z^2} + \sqrt{z^2 + zx + 2x^2} \ge 2(x + y + z). \qquad (1)$$

**Phân tích.** Trong BĐT (1) các biến được hoán vị vòng quanh và đẳng thức xảy ra khi $x = y = z$. Do vậy, nếu ta chọn được các số $a, b$ để có BĐT

$$\sqrt{x^2 + xy + 2y^2} \ge a(x + by) \qquad (1^*)$$

thì nó là cơ sở để suy ra BĐT (1).

Với $x = y$ thì BĐT $(1^*)$ trở thành

$$\sqrt{x^2 + x^2 + 2x^2} \ge a(x + bx) \Leftrightarrow 2 \ge a(b + 1).$$

Từ đó có thể chọn $a = \dfrac{2}{b + 1}$, $b \ne -1$, khi đó BĐT $(1^*)$ có dạng

$$\sqrt{x^2 + xy + 2y^2} \ge \frac{2}{b + 1}(x + by)$$

$$\Leftrightarrow (b^2 + 2b - 3)x^2 + (b^2 - 6b + 1)xy + (-2b^2 + 4b + 2)y^2 \ge 0.$$

Đặt $t = \dfrac{x}{y} > 0$, BĐT trên trở thành

$$(b^2 + 2b - 3)t^2 + (b^2 - 6b + 1)t + (-2b^2 + 4b + 2) \ge 0$$

$$\Leftrightarrow (b^2 + 2b - 3)(t - 1)\left(t - \frac{-2b^2 + 4b + 2}{b^2 + 2b - 3}\right) \ge 0.$$

Để BĐT $(1^*)$ đúng, ta chọn $b$ sao cho

$$\begin{cases} b^2 + 2b - 3 > 0 \\ \dfrac{-2b^2 + 4b + 2}{b^2 + 2b - 3} = 1 \end{cases} \Leftrightarrow b = \frac{5}{3} \Rightarrow a = \frac{3}{4}.$$

**Lời giải.** Với $x, y > 0$, ta có

$$\sqrt{x^2 + xy + 2y^2} \ge \frac{3x + 5y}{4} \qquad (a)$$

$$\Leftrightarrow (x - y)^2 \ge 0 \quad (\text{luôn đúng}).$$

Tương tự, với mọi $x, y, z > 0$, ta có

$$\sqrt{y^2 + yz + 2z^2} \ge \frac{3y + 5z}{4} \quad (b); \qquad \sqrt{z^2 + zx + 2x^2} \ge \frac{3z + 5x}{4} \quad (c).$$

Cộng theo vế ba BĐT $(a)$, $(b)$, $(c)$ ta thu được BĐT (1). Đẳng thức xảy ra khi $x = y = z$. $\blacksquare$

### Thí dụ 2

*Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng*

$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{3}{2}. \qquad (2)$$

**Phân tích.** Trong BĐT (2) các biến có vai trò như nhau và đẳng thức xảy ra khi $a = b = c$. Do vậy, nếu ta chọn được các số $\alpha, \beta$ để có BĐT

$$\frac{a^2}{a + b} \ge \alpha a + \beta b \qquad (2^*)$$

thì nó là cơ sở để suy ra BĐT (2).

Với $a = b$ thì BĐT $(2^*)$ trở thành $\dfrac{a^2}{2a} \ge (\alpha + \beta)a$. Từ đây có thể chọn $\beta = \dfrac{1}{2} - \alpha$, khi đó BĐT $(2^*)$ có dạng

$$\frac{a^2}{a + b} \ge \alpha a + \left(\frac{1}{2} - \alpha\right)b \Leftrightarrow (1 - \alpha)a^2 - \frac{1}{2}ab + \left(\alpha - \frac{1}{2}\right)b^2 \ge 0.$$

Đặt $t = \dfrac{a}{b} > 0$ thì BĐT trên trở thành

$$(1 - \alpha)t^2 - \frac{1}{2}t + \alpha - \frac{1}{2} \ge 0 \Leftrightarrow (1 - \alpha)(t - 1)\left(t - \frac{\alpha - \frac{1}{2}}{1 - \alpha}\right) \ge 0.$$

Để chứng tỏ BĐT $(2^*)$ đúng, ta chọn $\alpha$ sao cho

$$\begin{cases} 1 - \alpha > 0 \\ \dfrac{\alpha - \frac{1}{2}}{1 - \alpha} = 1 \end{cases} \Leftrightarrow \alpha = \frac{3}{4} \Rightarrow \beta = \frac{1}{4}.$$

**Lời giải.** Với $a, b > 0$, ta có

$$\frac{a^2}{a + b} \ge \frac{3a - b}{4} \Leftrightarrow (a - b)^2 \ge 0 \quad (\text{luôn đúng}).$$

Tương tự, với mọi $a, b, c > 0$, ta cũng có

$$\frac{b^2}{b + c} \ge \frac{3b - c}{4} \quad \text{và} \quad \frac{c^2}{c + a} \ge \frac{3c - a}{4}.$$

Cộng theo vế ba BĐT trên và thu gọn ta được BĐT (2). Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

### Thí dụ 3

*Cho $a, b, c > 0$. Chứng minh rằng*

$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{a + b + c}{3}. \qquad (3)$$

**Phân tích.** Trong BĐT (3) các biến được hoán vị vòng quanh và đẳng thức xảy ra khi $a = b = c$. Như vậy, nếu ta chọn được các số $\alpha, \beta$ để có BĐT

$$\frac{a^3}{a^2 + ab + b^2} \ge \alpha a + \beta b \qquad (3^*)$$

thì nó là cơ sở để suy ra BĐT (3).

Theo BĐT $(3^*)$ ta có

$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge (\alpha + \beta)(a + b + c).$$

Để có BĐT (3) chọn $\alpha, \beta$ sao cho $\alpha + \beta = \dfrac{1}{3} \Leftrightarrow \alpha = \dfrac{1}{3} - \beta$. Như vậy cần tìm $\beta$ để có BĐT sau

$$\frac{a^3}{a^2 + ab + b^2} \ge \left(\frac{1}{3} - \beta\right)a + \beta b$$

$$\Leftrightarrow \left(\frac{2}{3} + \beta\right)a^3 - \frac{1}{3}a^2b - \frac{1}{3}ab^2 - \beta b^3 \ge 0$$

$$\Leftrightarrow \left(\frac{2}{3} + \beta\right)X^3 - \frac{1}{3}X^2 - \frac{1}{3}X - \beta \ge 0, \quad \left(X = \frac{a}{b} > 0\right)$$

$$\Leftrightarrow (X - 1)\left[\left(\frac{2}{3} + \beta\right)X^2 + \left(\frac{1}{3} + \beta\right)X + \beta\right] \ge 0.$$

Khi tam thức bậc hai $\left(\dfrac{2}{3} + \beta\right)X^2 + \left(\dfrac{1}{3} + \beta\right)X + \beta$ có nghiệm $X = 1$ thì BĐT $(3^*)$ đúng. Từ đó tìm được $\beta = -\dfrac{1}{3}$ và $\alpha = \dfrac{2}{3}$.

**Lời giải.** Với $a, b > 0$ ta có

$$\frac{a^3}{a^2 + ab + b^2} \ge \frac{2a - b}{3} \Leftrightarrow (a - b)^2 \ge 0 \quad (\text{luôn đúng}).$$

Tương tự, với $a, b, c > 0$ ta có

$$\frac{b^3}{b^2 + bc + c^2} \ge \frac{2b - c}{3}; \qquad \frac{c^3}{c^2 + ca + a^2} \ge \frac{2c - a}{3}.$$

Cộng theo vế ba BĐT trên và thu gọn ta được BĐT (3). Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

### Thí dụ 4

*Cho $a, b, c > 0$. Chứng minh rằng*

$$\frac{a^4}{a^3 + 2b^3} + \frac{b^4}{b^3 + 2c^3} + \frac{c^4}{c^3 + 2a^3} \ge \frac{a + b + c}{3}. \qquad (4)$$

**Phân tích.** Trong BĐT (4) các biến được hoán vị vòng quanh và đẳng thức xảy ra khi $a = b = c$. Do vậy, nếu ta chọn được các số $\alpha, \beta$ để có BĐT

$$\frac{a^4}{a^3 + 2b^3} \ge \alpha a + \beta b \qquad (4^*)$$

thì nó là cơ sở để suy ra BĐT (4).

Theo BĐT $(4^*)$ ta có

$$\frac{a^4}{a^3 + 2b^3} + \frac{b^4}{b^3 + 2c^3} + \frac{c^4}{c^3 + 2a^3} \ge (\alpha + \beta)(a + b + c).$$

Để có BĐT (4) chọn $\alpha, \beta$ sao cho $\alpha + \beta = \dfrac{1}{3} \Leftrightarrow \alpha = \dfrac{1}{3} - \beta$. Như vậy cần tìm $\beta$ để có BĐT sau

$$\frac{a^4}{a^3 + 2b^3} \ge \left(\frac{1}{3} - \beta\right)a + \beta b$$

$$\Leftrightarrow \left(\frac{2}{3} + \beta\right)a^4 - \beta a^3b + \left(2\beta - \frac{2}{3}\right)ab^3 - 2\beta b^4 \ge 0$$

$$\Leftrightarrow \left(\frac{2}{3} + \beta\right)X^4 - \beta X^3 + \left(2\beta - \frac{2}{3}\right)X - 2\beta \ge 0, \quad \left(X = \frac{a}{b} > 0\right)$$

$$\Leftrightarrow (X - 1)\left(\left(\frac{2}{3} + \beta\right)X^3 + \frac{2}{3}X^2 + \frac{2}{3}X + 2\beta\right) \ge 0.$$

Nhận thấy khi đa thức $\left(\dfrac{2}{3} + \beta\right)X^3 + \dfrac{2}{3}X^2 + \dfrac{2}{3}X + 2\beta$ có nghiệm $X = 1$ thì BĐT $(4^*)$ luôn đúng. Từ đó tìm được $\beta = -\dfrac{2}{3}$ và $\alpha = 1$.

**Lời giải.** Áp dụng BĐT Cauchy, ta có

$$\frac{a^4}{a^3 + 2b^3} = a - \frac{2ab^3}{a^3 + b^3 + b^3} \ge a - \frac{2ab^3}{3ab^2} = a - \frac{2}{3}b. \qquad (d)$$

Tương tự với mọi $a, b, c > 0$ ta luôn có

$$\frac{b^4}{b^3 + 2c^3} \ge b - \frac{2}{3}c \quad (e); \qquad \frac{c^4}{c^3 + 2a^3} \ge c - \frac{2}{3}a \quad (f).$$

Cộng theo vế ba BĐT $(d)$, $(e)$, $(f)$ và rút gọn thu được BĐT (4). Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

### Thí dụ 5

*Cho $a, b, c > 0$, $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$\frac{a}{b^2 + c^2} + \frac{b}{c^2 + a^2} + \frac{c}{a^2 + b^2} \ge \frac{3\sqrt{3}}{2}. \qquad (5)$$

**Hướng dẫn.** Dễ thấy BĐT (5) là hệ quả của BĐT

$$\frac{a}{b^2 + c^2} + \frac{b}{c^2 + a^2} + \frac{c}{a^2 + b^2} \ge \frac{3\sqrt{3}}{2}(a^2 + b^2 + c^2).$$

Do đó, ta chứng minh BĐT

$$\frac{a}{b^2 + c^2} \ge \frac{3\sqrt{3}}{2}a^2. \qquad (5^*)$$

Chứng minh BĐT $(5^*)$. Xét hiệu

$$H = \frac{a}{b^2 + c^2} - \frac{3\sqrt{3}}{2}a^2 = \frac{a}{1 - a^2} - \frac{3\sqrt{3}}{2}a^2 = \frac{a(\sqrt{3}a - 1)^2(\sqrt{3}a + 2)}{2(1 - a^2)}.$$

Vì $a \in (0; 1)$ nên $H \ge 0$, do vậy BĐT $(5^*)$ luôn đúng. Từ đó suy ra BĐT (5). $\blacksquare$

---

### BÀI TẬP

1. Cho $x, y, z > 0$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1$. Chứng minh rằng
   $$\frac{\sqrt{x^2 + 2y^2}}{xy} + \frac{\sqrt{y^2 + 2z^2}}{yz} + \frac{\sqrt{z^2 + 2x^2}}{zx} \ge \sqrt{3}.$$
2. Cho $x, y, z > 0$ và $xy + yz + zx = 1$. Chứng minh rằng
   $$x\sqrt{2y^2 + 3z^2} + y\sqrt{2z^2 + 3x^2} + z\sqrt{2x^2 + 3y^2} \ge \sqrt{5}.$$
3. Cho $x, y, z > 0$ và $xyz = 1$. Chứng minh rằng
   $$x\sqrt{y^2 + 2z^2} + y\sqrt{z^2 + 2x^2} + z\sqrt{x^2 + 2y^2} \ge 3\sqrt{3}.$$
4. Cho $x, y, z > 0$. Chứng minh rằng
   $$\frac{\sqrt{x^2 + 2y^2}}{z} + \frac{\sqrt{y^2 + 2z^2}}{x} + \frac{\sqrt{z^2 + 2x^2}}{y} \ge \sqrt{3}.$$
5. Cho $a, b, c > 0$. Chứng minh rằng:
   a) $\dfrac{a^2 - bc}{b + c} + \dfrac{b^2 - ca}{c + a} + \dfrac{c^2 - ab}{a + b} \ge 0$.
   b) $\dfrac{a^2 + b^2}{b + c} + \dfrac{b^2 + c^2}{c + a} + \dfrac{c^2 + a^2}{a + b} \ge a + b + c$.
6. Cho $a, b, c > 0$. Chứng minh rằng:
   a) $\dfrac{a^3}{(a + b)^2} + \dfrac{b^3}{(b + c)^2} + \dfrac{c^3}{(c + a)^2} \ge \dfrac{a + b + c}{4}$.
   b) $\dfrac{a^3}{a^2 + b^2} + \dfrac{b^3}{b^2 + c^2} + \dfrac{c^3}{c^2 + a^2} \ge \dfrac{a + b + c}{2}$.
7. Cho $a, b, c > 0$. Chứng minh rằng
   $$\frac{a^3}{a^2 + 3ab + b^2} + \frac{b^3}{b^2 + 3bc + c^2} + \frac{c^3}{c^2 + 3ca + a^2} \ge \frac{a + b + c}{5}.$$
8. Cho $a, b, c \ge 1$. Chứng minh rằng:
   a) $\dfrac{a^3}{a^2 + 1} + \dfrac{b^3}{b^2 + 1} + \dfrac{c^3}{c^2 + 1} \ge \dfrac{3}{2}$.
   b) $\dfrac{a^4}{a^2 + 2} + \dfrac{b^4}{b^2 + 2} + \dfrac{c^4}{c^2 + 2} \ge 1$.
9. Cho $a, b, c, d > 0$ và $ab + bc + cd + da = 4$. Chứng minh rằng
   $$\frac{a^4}{a^3 + 2b^3} + \frac{b^4}{b^3 + 2c^3} + \frac{c^4}{c^3 + 2d^3} + \frac{d^4}{d^3 + 2a^3} \ge \frac{4}{3}.$$
