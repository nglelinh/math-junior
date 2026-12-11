---
layout: thtt_article
title: "Sử dụng tính lồi, lõm của đồ thị hàm số vào chứng minh bất đẳng thức"
slug: "08-su-dung-tinh-loi-lom-cua-do-thi-ham-so-vao-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Lê Văn Lục (GV THPT Đoàn Thượng, Gia Lộc, Hải Dương)"
issue: 382
month: "04"
year: 2009
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/382/08-su-dung-tinh-loi-lom-cua-do-thi-ham-so-vao-chung-minh-bat-dang-thuc/
---

Bài viết trình bày kĩ thuật sử dụng tính lồi, lõm (tiếp tuyến) của đồ thị hàm số để chứng minh một lớp bài toán bất đẳng thức và tìm cực trị.

### I. Cơ sở lí thuyết

Nếu đồ thị hàm số $y = f(x)$ lồi trên khoảng $(a; b)$ (tức $f''(x) < 0$) và $y = f'(c)(x - c) + f(c)$ là tiếp tuyến tại $M(c; f(c))$ với $c \in (a; b)$ thì

$$f(x) \le f'(c)(x - c) + f(c), \qquad \forall x \in (a; b). \qquad (1)$$

Đối với đồ thị hàm số lõm ($f''(x) > 0$) ta có BĐT với dấu ngược lại.

### II. Áp dụng

#### Bài toán 1 (BĐT Cauchy)

*Cho $a_1, a_2, \dots, a_n \ge 0$. Chứng minh rằng $\dfrac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}$.*

**Lời giải.** Nếu có $a_i = 0$ thì BĐT đúng. Với $a_i > 0$, đặt $x_i = \dfrac{a_i}{a_1 + \dots + a_n}$ thì $x_i > 0$ và $\sum_{i=1}^n x_i = 1$. Cần chứng minh $\sum_{i=1}^n \ln x_i \le n\ln\dfrac{1}{n}$ $(*)$.

Xét $f(x) = \ln x$ trên $(0; +\infty)$, có $f'(x) = \dfrac{1}{x}$, $f''(x) = -\dfrac{1}{x^2} < 0$ nên đồ thị lồi. Tiếp tuyến tại $\left(\dfrac{1}{n}; \ln\dfrac{1}{n}\right)$ là $y = nx - 1 + \ln\dfrac{1}{n}$, suy ra

$$\ln x \le nx - 1 + \ln\frac{1}{n}, \qquad \forall x > 0.$$

Áp dụng cho $x_1, \dots, x_n$ và cộng theo vế: $\sum \ln x_i \le n\sum x_i - n + n\ln\dfrac{1}{n} = n\ln\dfrac{1}{n}$. Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n$. $\square$

#### Bài toán 2 (BĐT Jensen)

*Cho $y = f(x)$ có đạo hàm cấp hai trên $(a; b)$.*
a) *Nếu $f''(x) > 0$ trên $(a; b)$ thì với mọi $x_1, \dots, x_n \in (a; b)$ và $\alpha_1, \dots, \alpha_n \in [0; 1]$ có $\sum \alpha_i = 1$, ta có*

$$f(\alpha_1 x_1 + \dots + \alpha_n x_n) \le \alpha_1 f(x_1) + \dots + \alpha_n f(x_n).$$

b) *Nếu $f''(x) < 0$ trên $(a; b)$ thì BĐT đổi chiều.*

**Lời giải.** Đặt $\bar{x} = \sum_{i=1}^n \alpha_i x_i \in (a; b)$. Do $f''(x) > 0$ nên $f(x_i) \ge f'(\bar{x})(x_i - \bar{x}) + f(\bar{x})$. Nhân với $\alpha_i \ge 0$ rồi cộng theo $i = 1, \dots, n$ thu được $\sum \alpha_i f(x_i) \ge f(\bar{x})$. Đẳng thức xảy ra khi $x_1 = \dots = x_n$. $\square$

#### Bài toán 3 (BĐT Bernoulli)

*Cho $x > -1$ và $\alpha \in \mathbb{R}$. Chứng minh:*
a) $(1 + x)^\alpha \ge 1 + \alpha x$, $\forall \alpha \in (-\infty; 0) \cup (1; +\infty)$;
b) $(1 + x)^\alpha \le 1 + \alpha x$, $\forall \alpha \in (0; 1)$.

**Lời giải.** Xét $f(x) = (1 + x)^\alpha$, có $f'(x) = \alpha(1 + x)^{\alpha - 1}$, $f''(x) = \alpha(\alpha - 1)(1 + x)^{\alpha - 2}$. Tiếp tuyến tại $(0; 1)$ là $y = \alpha x + 1$. Xét dấu $f''(x)$ trên $(-1; +\infty)$ suy ra ngay a) và b). $\square$

#### Bài toán 4 (T7/374)

*Cho các số dương $a, b, c$ thỏa mãn $4(a + b + c) - 9 = 0$. Tìm giá trị lớn nhất của biểu thức*

$$S = \left(a + \sqrt{a^2 + 1}\right)^b \left(b + \sqrt{b^2 + 1}\right)^c \left(c + \sqrt{c^2 + 1}\right)^a.$$

**Lời giải.** Ta có $\ln S = b\ln(a + \sqrt{a^2 + 1}) + c\ln(b + \sqrt{b^2 + 1}) + a\ln(c + \sqrt{c^2 + 1})$. Xét $f(x) = \ln(x + \sqrt{x^2 + 1})$ ($x > 0$), có $f'(x) = \dfrac{1}{\sqrt{x^2 + 1}}$ và $f''(x) = \dfrac{-x}{(x^2 + 1)\sqrt{x^2 + 1}} < 0$ (đồ thị lồi).

Tiếp tuyến tại $\left(\dfrac{3}{4}; \ln 2\right)$ là $y = \dfrac{4}{5}x + \ln 2 - \dfrac{3}{5}$, nên

$$\ln\bigl(x + \sqrt{x^2 + 1}\bigr) \le \frac{4}{5}x + \ln 2 - \frac{3}{5}, \qquad \forall x > 0.$$

Áp dụng cho $a, b, c$, nhân lần lượt với $b, c, a$ rồi cộng lại:

$$\ln S \le \frac{4}{5}(ab + bc + ca) + \left(\ln 2 - \frac{3}{5}\right)(a + b + c) \le \frac{4}{15}(a + b + c)^2 + \left(\ln 2 - \frac{3}{5}\right)(a + b + c) = \frac{9}{4}\ln 2.$$

Từ đó $S \le 4\sqrt[4]{2}$, đạt được khi và chỉ khi $a = b = c = \dfrac{3}{4}$. $\square$

### Bài tập tự luyện

1. Chứng minh với mọi tam giác nhọn $ABC$: $2(\sin A + \sin B + \sin C) + (\tan A + \tan B + \tan C) \ge 6\sqrt{3}$.
2. Cho $x, y, z > 0$ thỏa mãn $x + y + z = 9$, $x \ge 5$, $x + y \ge 8$. Chứng minh $xyz \le 15$.
3. *(JMO 1997)* Cho $a, b, c > 0$. Chứng minh $\dfrac{(b + c - a)^2}{a^2 + (b + c)^2} + \dfrac{(c + a - b)^2}{b^2 + (c + a)^2} + \dfrac{(a + b - c)^2}{c^2 + (a + b)^2} \ge \dfrac{3}{5}$.
4. Chứng minh với mọi tam giác $ABC$ và số $a \ge 2$: $\dfrac{\sin A}{a + \cos A} + \dfrac{\sin B}{a + \cos B} + \dfrac{\sin C}{a + \cos C} \le \dfrac{3\sqrt{3}}{2a + 1}$.
5. *(USAMO 2003)* Cho $a, b, c > 0$. Chứng minh $\dfrac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \dfrac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \dfrac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8$.
