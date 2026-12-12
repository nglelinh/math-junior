---
layout: thtt_article
title: "Ứng dụng của định lý Lagrange vào việc giải một số dạng toán"
slug: "10-ung-dung-cua-dinh-ly-lagrange"
section: "Phương pháp giải toán"
author: "Phạm Trọng Thư (GV Trung tâm Gia sư toantuhoc.vn, Đồng Tháp)"
issue: 523
month: 1
year: 2021
magazine_pages: "37–41"
pages: "37–41"
lang: vi
permalink: /thtt/523/10-ung-dung-cua-dinh-ly-lagrange/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Những năm gần đây, hầu như các đề thi học sinh giỏi Toán cấp THPT thường có bài toán liên quan đến tính liên tục và đạo hàm của hàm số dưới dạng toán không mẫu mực nhất là lớp bài toán chứng minh sự tồn tại nghiệm của phương trình, giải phương trình, giải bất phương trình, chứng minh bất đẳng thức và tìm giới hạn của dãy số. Trong phạm vi bài báo này chúng ta tập trung nghiên cứu ứng dụng của định lí Lagrange vào việc giải một số dạng toán vừa nêu.

## I. Kiến thức cần nhớ

**Định lí Lagrange.** *Nếu hàm số $y = f(x)$ liên tục trên đoạn $[a; b]$ ($a < b$) và có đạo hàm trên khoảng $(a; b)$ thì tồn tại $c \in (a; b)$ sao cho*
$$f(b) - f(a) = f'(c)(b - a) \quad \text{hay là} \quad f'(c) = \frac{f(b) - f(a)}{b - a}.$$

## II. Một số ứng dụng

### 1. Ứng dụng định lí Lagrange vào bài toán chứng minh sự tồn tại nghiệm của phương trình

**Bài toán 1.** *Chứng minh rằng phương trình $2(x^2 - x - 2)\cos^2 x - (1 - 2x)\sin x \cos x = (x + 1)(x - 2)$ luôn có ít nhất ba nghiệm phân biệt trên khoảng $(-1; 2)$.*

**Lời giải.** PT đã cho tương đương với:
$$(x^2 - x - 2)(2\cos^2 x - 1) - (1 - 2x)\sin x \cos x = 0 \Leftrightarrow 2(x^2 - x - 2)\cos 2x - (1 - 2x)\sin 2x = 0 \quad (*).$$

Đặt $f(x) = \text{VT}(*)$. Xét hàm số: $F(x) = (x^2 - x - 2)\sin 2x$.

Hàm số $F(x)$ xác định, liên tục trên $[-1; 2]$ và có đạo hàm bậc nhất $F'(x) = f(x)$;
$$F(-1) = F(0) = F\left(\frac{\pi}{2}\right) = F(2) = 0.$$

Theo định lí Lagrange, tồn tại $x_0 \in (-1; 0)$ sao cho $F'(x_0) = \dfrac{F(0) - F(-1)}{0 - (-1)} = 0 \Rightarrow f(x_0) = 0$.

Tương tự, tồn tại $x_1 \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $f(x_1) = 0$, tồn tại $x_2 \in \left(\dfrac{\pi}{2}; 2\right)$ sao cho $f(x_2) = 0$. Mà các khoảng $(-1; 0)$; $\left(0; \dfrac{\pi}{2}\right)$; $\left(\dfrac{\pi}{2}; 2\right)$ đôi một không giao nhau nên các nghiệm $x_0; x_1; x_2$ cũng đôi một khác nhau.

Vậy PT đã cho có ít nhất ba nghiệm phân biệt trên khoảng $(-1; 2)$.

**Bài toán 2.** *Chứng minh rằng phương trình $2(3x - 2)\log_3 x + \dfrac{3x^2 - 4x + 1}{x\ln 3} = 0 \quad (*)$ luôn có nghiệm trên khoảng $\left(\dfrac{1}{3}; 1\right)$.*

**Lời giải.** Đặt $f(x) = \text{VT}(*)$. Xét hàm số: $F(x) = (3x^2 - 4x + 1)\log_3 x$.

Hàm số $F(x)$ xác định, liên tục trên $\left[\dfrac{1}{3}; 1\right]$ và có đạo hàm bậc nhất $F'(x) = f(x)$; $F\left(\dfrac{1}{3}\right) = F(1) = 0$.

Theo định lí Lagrange, tồn tại $x_0 \in \left(\dfrac{1}{3}; 1\right)$ sao cho $F'(x_0) = \dfrac{F(1) - F\left(\frac{1}{3}\right)}{1 - \frac{1}{3}} = 0 \Rightarrow f(x_0) = 0$.

Vậy PT đã cho luôn có nghiệm trên khoảng $\left(\dfrac{1}{3}; 1\right)$.

### 2. Ứng dụng định lí Lagrange vào bài toán giải phương trình, hệ phương trình, bất phương trình

**Bài toán 3.** *Giải phương trình* $4^x(3^x + 5^x) + 29^x = 2^x(8^x + 9^x) + 27^x.$

**Lời giải.** PT đã cho tương đương với
$$12^x + 14^x - 18^x - 27^x = 14^x + 16^x - 20^x - 29^x \quad (*).$$
Giả sử PT có nghiệm $x_0$. Ta xét hàm số: $f(t) = t^{x_0} + (t + 2)^{x_0} - (t + 6)^{x_0} - (t + 15)^{x_0}$, $t > 0$.

PT đã cho chính là $f(12) = f(14)$. Hàm số $f(t)$ liên tục trên $[12; 14]$ và có đạo hàm trên $(12; 14)$ nên theo định lí Lagrange thì tồn tại $c \in (12; 14)$ thỏa mãn $f'(c) = \dfrac{f(14) - f(12)}{14 - 12} = 0$
$$\Leftrightarrow x_0\left[c^{x_0 - 1} + (c + 2)^{x_0 - 1} - (c + 6)^{x_0 - 1} - (c + 15)^{x_0 - 1}\right] = 0$$
$$\Leftrightarrow \left[\begin{array}{l} x_0 = 0 \\ c^{x_0 - 1} + (c + 2)^{x_0 - 1} = (c + 6)^{x_0 - 1} + (c + 15)^{x_0 - 1} \quad (**). \end{array}\right.$$

Xét PT $(**)$. Ta có:
- Nếu $x_0 > 1$ thì $x_0 - 1 > 0$, suy ra $\text{VT}(**) < \text{VP}(**)$.
- Nếu $x_0 < 1$ thì $x_0 - 1 < 0$, suy ra $\text{VT}(**) > \text{VP}(**)$.
- Nếu $x_0 = 1$ thì $x_0 - 1 = 0$, suy ra $\text{VT}(**) = \text{VP}(**) = 2$.

Từ đó PT $(**)$ có nghiệm $x_0 = 1$. Thử lại trực tiếp, ta thấy hai giá trị $x = 0, x = 1$ thỏa mãn PT đã cho. Vậy PT đã cho có hai nghiệm là $x = 0, x = 1$.

**Bài toán 4.** *Giải bất phương trình* $2^x - 2^{2x + 1} < 2021(x + 1)3^x.$

**Lời giải.** Xét hàm số $f(t) = 2^t$ xác định, liên tục trên $\mathbb{R}$, có $f'(t) = 2^t \ln 2$, $\forall t \in \mathbb{R}$. Theo định lí Lagrange, tồn tại $c$ nằm giữa $x$ và $2x + 1$ sao cho
$$2^x - 2^{2x + 1} = f'(c)(x - (2x + 1)) = -(x + 1)2^c \ln 2.$$

BPT đã cho trở thành:
$$-(x + 1)2^c \ln 2 < 2021(x + 1)3^x \Leftrightarrow (x + 1)(2^c \ln 2 + 2021 \cdot 3^x) > 0 \Leftrightarrow x > -1$$
(do $2^c \ln 2 + 2021 \cdot 3^x > 0$, $\forall x \in \mathbb{R}$). Vậy BPT đã cho có tập nghiệm là $S = (-1; +\infty)$.

**Bài toán 5.** *Giải hệ phương trình*
$$\begin{cases} (x - y)(x^2 + xy + y^2 - 2) = 6\ln\left(\dfrac{y + \sqrt{y^2 + 9}}{x + \sqrt{x^2 + 9}}\right) \\ 3^x = 2^y + x. \end{cases}$$

**Lời giải.** PT thứ nhất của HPT có thể viết lại dưới dạng:
$$x^3 - 2x + 6\ln\left(x + \sqrt{x^2 + 9}\right) = y^3 - 2y + 6\ln\left(y + \sqrt{y^2 + 9}\right) \quad (1).$$

Xét hàm số $f(t) = t^3 - 2t + 6\ln\left(t + \sqrt{t^2 + 9}\right)$, $t \in \mathbb{R}$, có: $f'(t) = 3\left(t^2 + \dfrac{2}{\sqrt{t^2 + 9}} - \dfrac{2}{3}\right)$.

Áp dụng BĐT Cauchy, ta có:
$$\frac{t^2 + 9}{27} + \frac{1}{\sqrt{t^2 + 9}} + \frac{1}{\sqrt{t^2 + 9}} + \frac{26}{27}(t^2 + 9) \ge 1 + \frac{26}{27}(t^2 + 9) \ge 1 + \frac{26}{27} \cdot 9 = \frac{29}{3}$$
$$\Leftrightarrow t^2 + \frac{2}{\sqrt{t^2 + 9}} - \frac{2}{3} \ge 0 \Rightarrow f'(t) \ge 0,\; \forall t \in \mathbb{R}$$
(dấu đẳng thức xảy ra khi $t = 0$). Suy ra hàm số đồng biến trên $\mathbb{R}$. Từ (1) có $f(x) = f(y)$, suy ra $y = x$.

Thay $y = x$ vào PT thứ hai của HPT ta được:
$$3^x = 2^x + x \Leftrightarrow 3^x - 3x = 2^x - 2x \quad (2).$$

Giả sử PT (2) có nghiệm $x_0$. Ta xét hàm số: $g(u) = u^{x_0} - ux_0$, $u > 0$.

PT (2) chính là $g(2) = g(3)$. Hàm số $g(u)$ liên tục trên $[2; 3]$ và có đạo hàm trên $(2; 3)$ nên theo định lí Lagrange thì tồn tại $c \in (2; 3)$ thỏa mãn:
$$g'(c) = \frac{g(3) - g(2)}{3 - 2} = 0 \Leftrightarrow x_0(c^{x_0 - 1} - 1) = 0 \Leftrightarrow \left[\begin{array}{l} x_0 = 0 \\ x_0 = 1. \end{array}\right.$$

Thử lại trực tiếp, ta thấy hai giá trị $x = 0, x = 1$ thỏa mãn PT (2). Vậy HPT đã cho có hai nghiệm $(x; y)$ là $(0; 0)$, $(1; 1)$.

### 3. Ứng dụng định lí Lagrange vào các bài toán chứng minh bất đẳng thức

**Bài toán 6.** *Cho $0 < y < x < \dfrac{1}{2}$. Chứng minh rằng:*
$$\frac{x}{\sqrt{1 - 4x^2}} + \frac{\sqrt{1 - 4y^2}}{4y} \ge \frac{25\sqrt{15}}{18}(x - y) + \frac{\sqrt{1 - 4x^2}}{4x} + \frac{y}{\sqrt{1 - 4y^2}}.$$

**Lời giải.** Đặt $a = 2x$ và $b = 2y$ thì bài toán đã cho trở thành bài toán: Cho $0 < b < a < 1$. Chứng minh rằng:
$$\frac{a}{\sqrt{1 - a^2}} + \frac{\sqrt{1 - b^2}}{b} \ge \frac{25\sqrt{15}}{18}(a - b) + \frac{\sqrt{1 - a^2}}{a} + \frac{b}{\sqrt{1 - b^2}} \quad (*).$$

Xét hàm số $f(t) = \dfrac{t}{\sqrt{1 - t^2}} - \dfrac{\sqrt{1 - t^2}}{t}$ với $t \in (0; 1)$. Khi đó BĐT $(*)$ tương đương với
$$\frac{f(a) - f(b)}{a - b} \ge \frac{25\sqrt{15}}{18}.$$

Ta thấy hàm số $f(t)$ xác định, liên tục trên $(0; 1)$, có:
$$f'(t) = \frac{1}{(1 - t^2)\sqrt{1 - t^2}} + \frac{1}{t^2\sqrt{1 - t^2}} = \frac{1}{t^2(1 - t^2)\sqrt{1 - t^2}}.$$

Theo định lí Lagrange, tồn tại $c \in (b; a) \subset (0; 1)$ sao cho:
$$f'(c) = \frac{f(a) - f(b)}{a - b} \Leftrightarrow \frac{1}{c^2(1 - c^2)\sqrt{1 - c^2}} = \frac{f(a) - f(b)}{a - b}.$$

Đặt $M = c^2(1 - c^2)\sqrt{1 - c^2}$, $M > 0$. Áp dụng BĐT Cauchy cho $5$ số dương gồm $2$ số $\dfrac{3}{2}c^2$ và $3$ số $1 - c^2$, ta có:
$$M^2 = \frac{4}{9}\left(\frac{3}{2}c^2\right)\left(\frac{3}{2}c^2\right)(1 - c^2)(1 - c^2)(1 - c^2) \le \frac{4}{9}\left(\frac{3}{5}\right)^5 = \frac{108}{5^5}$$
$$\Rightarrow 0 < M \le \frac{6\sqrt{15}}{125} \Rightarrow f'(c) = \frac{1}{M} \ge \frac{125}{6\sqrt{15}} = \frac{25\sqrt{15}}{18} \Rightarrow \text{đpcm}.$$

**Bài toán 7.** *Chứng minh rằng: với mọi $a < b < c$, ta có:*
$$3a < a + b + c - \sqrt{a^2 + b^2 + c^2 - ab - bc - ca} < a + b + c + \sqrt{a^2 + b^2 + c^2 - ab - bc - ca} < 3c.$$

**Lời giải.** Xét hàm số $f(x) = (x - a)(x - b)(x - c) \Rightarrow f(a) = f(b) = f(c) = 0 \quad (*)$;
$$f(x) = x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc.$$

Ta thấy hàm số $f(x)$ xác định, liên tục trên $\mathbb{R}$, có: $f'(x) = 3x^2 - 2(a + b + c)x + (ab + bc + ca)$.

Theo định lí Lagrange, tồn tại $x_1 \in (a; b)$ và $x_2 \in (b; c)$ sao cho:
$$f'(x_1) = \frac{f(b) - f(a)}{b - a}; \qquad f'(x_2) = \frac{f(c) - f(b)}{c - b}.$$

Do $(*)$ suy ra $f'(x_1) = f'(x_2) = 0 \Rightarrow \left[\begin{array}{l} x_1 = \dfrac{a + b + c - \sqrt{a^2 + b^2 + c^2 - ab - bc - ca}}{3} \\ x_2 = \dfrac{a + b + c + \sqrt{a^2 + b^2 + c^2 - ab - bc - ca}}{3}. \end{array}\right.$

Ta lại có $a < x_1 < b < x_2 < c \Rightarrow 3a < 3x_1 < 3b < 3x_2 < 3c \Rightarrow \text{đpcm}.$

### 4. Ứng dụng định lí Lagrange vào bài toán tìm giới hạn dãy số

**Bài toán 8 (Olympic 30/4 lần XIV – Năm 2008).** *Cho phương trình $x + 2x^2 + \dots + nx^n = \dfrac{3}{4}$, với $n$ nguyên dương.*
- *1) Chứng minh rằng với mọi $n$ nguyên dương, trên khoảng $(0; +\infty)$ phương trình trên có nghiệm duy nhất, kí hiệu là $x_n$.*
- *2) Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn khi $n$ tiến dần đến dương vô cùng. Tính giới hạn đó.*

**Lời giải.**
1) Xét hàm số $f_n(x) = x + 2x^2 + \dots + nx^n - \dfrac{3}{4}$ liên tục trên $\mathbb{R}$, có $f'_n(x) = 1 + 2^2 x + \dots + n^2 x^{n - 1}$.

Ta có $f'_n(x) > 0\;\forall x \in (0; +\infty)$ nên hàm số $f_n(x)$ tăng trên $(0; +\infty)$ (1). Mà $f_n(0) = -\dfrac{3}{4} < 0$, $f_n(1) > 0 \Rightarrow$ PT $f_n(x) = 0$ có nghiệm trong khoảng $(0; +\infty)$ (2). Từ (1) và (2) suy ra đpcm.

2) Ta có:
$$3f_n\left(\frac{1}{3}\right) = 1 + 2 \cdot \frac{1}{3} + \dots + n\left(\frac{1}{3}\right)^{n - 1} - \frac{9}{4}; \qquad f_n\left(\frac{1}{3}\right) = \frac{1}{3} + 2\left(\frac{1}{3}\right)^2 + \dots + n\left(\frac{1}{3}\right)^n - \frac{3}{4}.$$

Trừ theo vế được:
$$2f_n\left(\frac{1}{3}\right) = 1 + \frac{1}{3} + \dots + \left(\frac{1}{3}\right)^{n - 1} - \frac{n}{3^n} - \frac{3}{2} = \frac{3}{2}\left(1 - \frac{1}{3^n}\right) - \frac{n}{3^n} - \frac{3}{2} = -\frac{2n + 3}{2 \cdot 3^n} < 0.$$

Do đó $x_n > \dfrac{1}{3}$, $\forall n \in \mathbb{Z}^+$. Áp dụng định lí Lagrange, tồn tại $y_n \in \left(\dfrac{1}{3}; x_n\right)$ sao cho:
$$\frac{2n + 3}{4 \cdot 3^n} = \left|f_n(x_n) - f_n\left(\frac{1}{3}\right)\right| = \left|x_n - \frac{1}{3}\right|\left|f'_n(y_n)\right| > \left|x_n - \frac{1}{3}\right| \quad (\text{do } f'_n(y_n) > 1 \text{ với } y_n > 0).$$

Mặt khác $\lim \dfrac{2n + 3}{4 \cdot 3^n} = 0 \Rightarrow \lim x_n = \dfrac{1}{3}$. *(Chú ý: bản in ghi nhầm $\lim x_n = 0$.)*

**Bài toán 9.** *Cho hàm số $f(x)$ có đạo hàm trên $[a; b]$ ($a < b$) và thỏa mãn các điều kiện $f(a) = f(b)$, $f'(x) \ne 0$, $\forall x \in [a; b]$. Chứng minh tồn tại dãy $(x_n)$ với $x_n \in (a; b)$ sao cho*
$$\lim \frac{f'(x_n)}{(\sqrt[n]{e} - 1)f(x_n)} = 2021.$$

**Lời giải.** Với mỗi $n = 1, 2, \dots$ ta xét hàm số: $G_n(x) = \left(e^{-\frac{2021x}{n}}\right) \cdot f(x)$ với $x \in [a; b]$.

Hiển nhiên, hàm số $G_n(x)$ liên tục trên $[a; b]$ và có đạo hàm trên khoảng $(a; b)$. Theo định lí Lagrange, tồn tại $x_n \in (a; b)$ sao cho:
$$G'_n(x_n) = -\frac{2021}{n}f(x_n)e^{-\frac{2021}{n}x_n} + f'(x_n)e^{-\frac{2021}{n}x_n} = \frac{G_n(b) - G_n(a)}{b - a} = 0 \Rightarrow \frac{f'(x_n)}{f(x_n)} = \frac{2021}{n}.$$
*(Lưu ý: đẳng thức $G_n(b) = G_n(a)$ đúng khi $f(a) = f(b) = 0$.)*

Do đó:
$$\lim \frac{f'(x_n)}{(\sqrt[n]{e} - 1)f(x_n)} = \lim \frac{2021}{n(\sqrt[n]{e} - 1)} = \lim \frac{2021}{\dfrac{e^{\frac{1}{n}} - 1}{\dfrac{1}{n}}} = 2021.$$

## Bài tập tự luyện

1. Cho bốn số thực $a, b, c, d$ và $m \in \mathbb{N}^*$ thỏa mãn $\dfrac{a}{m + 3} + \dfrac{b}{m + 2} + \dfrac{c}{m + 1} + \dfrac{d}{m} = 0$. Chứng minh rằng phương trình $ax^3 + bx^2 + cx + d = 0$ có ít nhất một nghiệm thuộc khoảng $(0; 1)$.
2. Chứng minh rằng PT $\sqrt{2}(2x - 1)\sin 2x - 2\sin\left(2x + \dfrac{\pi}{4}\right) + 1 = 0$ luôn có nghiệm thuộc khoảng $\left(\dfrac{\pi}{8}; 1\right)$.
3. Giải phương trình $(a + c)^x + b^x = a^x + (b + c)^x$ với $a, b, c > 0$ và $a < b$.
4. Giải phương trình $5^{\cos x} - 4^{\cos x} = \cos x$.
5. Giải phương trình $x^{\log_6 2} + 10^{\log_6 x} = 2x$.
6. Giải bất phương trình $3^{x^2 - 4} + (x^2 - 4) \cdot 3^{x - 2} \ge 1$.
7. Giải hệ phương trình
$$\begin{cases} \left(3x + \sqrt{1 + 9x^2}\right)\left(y + \sqrt{1 + y^2}\right) = 1 \\ x + y = 4^x - 9^x. \end{cases}$$
8. Cho $x \in (0; 1)$, $n \in \mathbb{N}^*$. Chứng minh rằng $x^n\sqrt{1 - x} < \dfrac{1}{\sqrt{2ne}}$.
9. Cho $n$ và $k$ là các số nguyên với $n, k \ge 2$. Chứng minh rằng $\sqrt[n]{1 + \dfrac{n}{k}} \le 1 + \dfrac{1}{n}\ln\left(1 + \dfrac{n}{k - 1}\right)$.
10. Cho năm số thực dương $x, y, z, a, b$ thỏa mãn $\begin{cases} x \ge y \ge z > 0 \\ a \ge b > 0. \end{cases}$ Chứng minh rằng
$$x^a(y^b - z^b) + y^a(z^b - x^b) + z^a(x^b - y^b) \ge 0.$$
11. *(Dự bị VMO 2008)* Cho số thực $a$ và dãy số thực $(x_n)$ xác định bởi:
$$\begin{cases} x_1 = a \\ x_{n + 1} = \ln(3 + \cos x_n + \sin x_n) - 2008,\; \forall n = 1, 2, \dots \end{cases}$$
Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn khi $n$ tiến dần tới dương vô cùng.
12. Cho dãy số thực $(x_n)$ xác định bởi:
$$\begin{cases} x_1 = 2021 \\ x_{n + 1} = \sqrt{3} + \dfrac{x_n}{\sqrt{x_n^2 - 1}},\; \forall n = 1, 2, \dots \end{cases}$$
Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn khi $n$ tiến dần tới dương vô cùng.
