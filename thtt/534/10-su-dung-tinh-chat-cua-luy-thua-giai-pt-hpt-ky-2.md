---
layout: thtt_article
title: "Sử dụng tính chất của lũy thừa để giải phương trình, hệ phương trình (Kỳ 2)"
slug: su-dung-tinh-chat-cua-luy-thua-giai-pt-hpt-ky-2
section: "Phương pháp giải toán"
author: "Vũ Hồng Phong (GV THPT Tiên Du số 1, Tiên Du, Bắc Ninh)"
issue: 534
month: 12
year: 2021
magazine_pages: "38–41"
pages: "38–41"
lang: vi
permalink: /thtt/534/su-dung-tinh-chat-cua-luy-thua-giai-pt-hpt-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

*(Tiếp theo kỳ trước)*

**Tính chất 3.** *Với $n$ là số nguyên dương và $a, b$ là các số thực ta có:*

$$a^{2n} + b^{2n} \ge 2\left(\frac{a + b}{2}\right)^{2n}.$$

*Đẳng thức xảy ra khi và chỉ khi $a = b$.*

**Chứng minh.**

- Ta có $(a - b)^2 \ge 0$, suy ra $a^2 + b^2 \ge 2ab \Rightarrow 2a^2 + 2b^2 \ge (a + b)^2 \Rightarrow a^2 + b^2 \ge 2\left(\dfrac{a + b}{2}\right)^2 \;(1)$. Vậy BĐT đúng với $n = 1$.
- Với $n \ge 2$, xét hàm $f(x) = x^n + (a^2 + b^2 - x)^n$; $f'(x) = nx^{n-1} - n(a^2 + b^2 - x)^{n-1}$; $f'(x) = 0 \Leftrightarrow x^{n-1} = (a^2 + b^2 - x)^{n-1} \Leftrightarrow x = \dfrac{a^2 + b^2}{2}$.

Do $a^2 + b^2 \ge 0$ nên $a^2 + b^2 - x \ge -x$. Từ đó xét $n$ chẵn hay lẻ ta đều có bảng biến thiên:

| $x$ | $-\infty$ | | $\dfrac{a^2 + b^2}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $2\left(\dfrac{a^2 + b^2}{2}\right)^n$ | $\nearrow$ | $+\infty$ |

Suy ra $x^n + (a^2 + b^2 - x)^n \ge 2\left(\dfrac{a^2 + b^2}{2}\right)^n \;(2)$. Áp dụng $(2)$ với $x = a^2$ ta được:

$$a^{2n} + b^{2n} \ge 2\left(\frac{a^2 + b^2}{2}\right)^n \quad (3).$$

Từ $(1)$ và $(3)$ suy ra:

$$a^{2n} + b^{2n} \ge 2\left(\frac{2\left(\dfrac{a + b}{2}\right)^2}{2}\right)^n = 2\left(\frac{a + b}{2}\right)^{2n}.$$

Đẳng thức xảy ra $\Leftrightarrow \begin{cases} a^2 = \dfrac{a^2 + b^2}{2} \\ a^2 + b^2 = 2\left(\dfrac{a + b}{2}\right)^2 \end{cases} \Leftrightarrow a = b$.

**Tính chất 4.** *Với $n$ là số nguyên dương và $a, b$ là số thực ta có:*
1. $(a + b)^{2n} = a^{2n} + b^{2n} \Leftrightarrow a = 0$ hoặc $b = 0$.
2. $(a + b)^{2n+1} = a^{2n+1} + b^{2n+1} \Leftrightarrow a = 0$ hoặc $b = 0$ hoặc $a + b = 0$.

**Chứng minh.**

1) Khi $b = 0$ thì $(a + b)^{2n} = a^{2n} + b^{2n}$. Xét $b \neq 0$ ta có:

$$(a + b)^{2n} = a^{2n} + b^{2n} \Leftrightarrow \left(\frac{a}{b} + 1\right)^{2n} - \left(\frac{a}{b}\right)^{2n} - 1 = 0 \quad (1).$$

Đặt $\dfrac{a}{b} = x$ thì $(1)$ trở thành $f(x) = 0$ với $f(x) = (x + 1)^{2n} - x^{2n} - 1$. Ta có $f'(x) = 2n(x + 1)^{2n-1} - 2nx^{2n-1}$. Do $x + 1 > x$ nên $(x + 1)^{2n-1} > x^{2n-1}$, suy ra $f'(x) > 0, \; \forall x \in \mathbb{R}$. Do đó $f(x)$ đồng biến trên $\mathbb{R}$, vì vậy $x = 0$ là nghiệm duy nhất của $f(x) = 0$, suy ra $a = 0$.

2) Khi $b = 0$ thì $(a + b)^{2n+1} = a^{2n+1} + b^{2n+1}$. Xét $b \neq 0$, đặt $\dfrac{a}{b} = x$, ta xét $f(x) = (x + 1)^{2n+1} - x^{2n+1} - 1$. Ta có $f'(x) = (2n + 1)(x + 1)^{2n} - (2n + 1)x^{2n} = 0 \Leftrightarrow x = -\dfrac{1}{2}$. Do $f'(x) < 0$ trên $(-\infty; -\tfrac{1}{2})$ và $f'(x) > 0$ trên $(-\tfrac{1}{2}; +\infty)$ nên $f(x) = 0$ có đúng hai nghiệm là $x = 0$ và $x = -1$, tức $a = 0$ hoặc $a + b = 0$.

Sau đây là một số thí dụ vận dụng các tính chất này.

### Thí dụ 1

*Giải phương trình:*

$$\left(\sqrt{12 + x^2} + \sqrt{2 + x}\right)^8 + \left(\sqrt{2 - x} + x + 4\right)^8 = 2^{17} \quad (1).$$

**Lời giải.** ĐK: $-2 \le x \le 2$. Áp dụng tính chất 3 ta có:

$$\text{VT}(1) \ge 2\left(\frac{\sqrt{12 + x^2} + \sqrt{2 + x} + \sqrt{2 - x} + x + 4}{2}\right)^8 \quad (2).$$

Mặt khác $\left(\sqrt{2 + x} + \sqrt{2 - x}\right)^2 = 4 + 2\sqrt{4 - x^2} \ge 4$, suy ra $\sqrt{2 + x} + \sqrt{2 - x} \ge 2 \;(3)$.

Ta có $\sqrt{12 + x^2} \ge 2 - x \;(4)$ vì $\sqrt{(2 - x)^2 + 4(2 + x)} \ge \sqrt{(2 - x)^2} = 2 - x$.

Từ $(3)$ và $(4)$ suy ra $\dfrac{\sqrt{12 + x^2} + \sqrt{2 + x} + \sqrt{2 - x} + x + 4}{2} \ge \dfrac{2 - x + 2 + x + 4}{2} = 4$. Theo tính chất 1 có $\text{VT}(1) \ge 2 \cdot 4^8 = 2^{17} = \text{VP}(1)$. Đẳng thức xảy ra $\Leftrightarrow x = -2$. Vậy phương trình có đúng $1$ nghiệm $x = -2$.

### Thí dụ 2

*Giải hệ phương trình:*

$$\begin{cases} \dfrac{(4x^2 + 4y + 1)^{14} + (4y^2 + 4x + 1)^{14}}{(x + y + 1)^{28}} = 2 & (1) \\ \left(x^2 + \dfrac{4}{x} - 4\right)^{22} + (y^2 - y - 4)^{22} = 2^{23} & (2). \end{cases}$$

**Lời giải.** ĐK: $x + y + 1 \neq 0, \; x \neq 0$. Phương trình $(1)$ tương đương với

$$(4x^2 + 4y + 1)^{14} + (4y^2 + 4x + 1)^{14} = 2(x + y + 1)^{28} \quad (3).$$

Áp dụng tính chất 3 ta có:

$$\text{VT}(3) \ge 2\left(\frac{4x^2 + 4y + 1 + 4y^2 + 4x + 1}{2}\right)^{14} = 2(2x^2 + 2y^2 + 2x + 2y + 1)^{14} \quad (4).$$

Mặt khác $2x^2 + 2y^2 \ge (x + y)^2 \Rightarrow 2x^2 + 2y^2 + 2x + 2y + 1 \ge (x + y + 1)^2$, suy ra $(2x^2 + 2y^2 + 2x + 2y + 1)^{14} \ge (x + y + 1)^{28} \;(5)$.

Từ $(4), (5)$ suy ra $\text{VT}(3) \ge \text{VP}(3)$, đẳng thức xảy ra $\Leftrightarrow x = y$. Thay $x = y$ vào $(2)$ được:

$$\left(x^2 + \frac{4}{x} - 4\right)^{22} + (-x^2 + x + 4)^{22} = 2^{23} \quad (6).$$

Áp dụng tính chất 3:

$$\text{VT}(6) \ge 2\left(\frac{x^2 + \dfrac{4}{x} - 4 - x^2 + x + 4}{2}\right)^{22} = 2\left(\frac{\dfrac{4}{x} + x}{2}\right)^{22} \quad (7).$$

Theo BĐT Cauchy, $\left|x + \dfrac{4}{x}\right| = |x| + \dfrac{4}{|x|} \ge 4 \Rightarrow \dfrac{\left|x + \dfrac{4}{x}\right|}{2} \ge 2$, suy ra $\text{VT}(6) \ge 2 \cdot 2^{22} = 2^{23} = \text{VP}(6)$. Đẳng thức xảy ra $\Leftrightarrow x^2 = 4 \Leftrightarrow x = \pm 2$. Vậy hệ có $2$ nghiệm $(x; y)$ là $(2; 2)$ và $(-2; -2)$.

### Thí dụ 3

*Cho phương trình $(x^3 - 3x - m)^7 + (-x^3 + 6x^2 + m)^7 = (6x^2 - 3x)^7 \;(1)$. Tìm tập hợp $S$ gồm tất cả các số thực $m$ để phương trình $(1)$ có đúng $8$ nghiệm phân biệt. Biết $S = (p; q) \setminus \{r\}$, hãy tính $P = (p - q)r$.*

**Lời giải.** Đặt $a = x^3 - 3x - m, \; b = -x^3 + 6x^2 + m \Rightarrow a + b = 6x^2 - 3x$. Phương trình $(1)$ trở thành $a^7 + b^7 = (a + b)^7$. Theo tính chất 4 thì $a = 0$ hoặc $b = 0$ hoặc $a + b = 0$:

$$(1) \Leftrightarrow \left[\begin{array}{ll} x^3 - 3x = m & (3) \\ x^3 - 6x^2 = m & (4) \\ x = 0 \\ x = \dfrac{1}{2}. \end{array}\right.$$

Nếu $(3)$ và $(4)$ có nghiệm chung thì $6x^2 - 3x = 0 \Leftrightarrow x = 0$ (ứng với $m = 0$) hoặc $x = \dfrac{1}{2}$ (ứng với $m = -\dfrac{11}{8}$).

- Xét $y = x^3 - 3x$: $y' = 3x^2 - 3 = 0 \Leftrightarrow x = \pm 1$, $y(-1) = 2, \; y(1) = -2$. Từ bảng biến thiên suy ra PT $(3)$ có $3$ nghiệm phân biệt khác $0$ và $\dfrac{1}{2} \Leftrightarrow m \in (-2; 2) \setminus \left\{-\dfrac{11}{8}; 0\right\}$.
- Xét $y = x^3 - 6x^2$: $y' = 3x^2 - 12x = 0 \Leftrightarrow x = 0; x = 4$, $y(0) = 0, \; y(4) = -32$. Từ BBT suy ra PT $(4)$ có $3$ nghiệm phân biệt khác $0$ và $\dfrac{1}{2} \Leftrightarrow m \in (-32; 0) \setminus \left\{-\dfrac{11}{8}\right\}$.

Do đó PT $(1)$ có đúng $8$ nghiệm phân biệt $\Leftrightarrow m \in (-2; 0) \setminus \left\{-\dfrac{11}{8}\right\}$. Vậy $S = (-2; 0) \setminus \left\{-\dfrac{11}{8}\right\}$ và $P = (-2 - 0)\left(-\dfrac{11}{8}\right) = \dfrac{11}{4}$.

### Thí dụ 4

*Cho phương trình $(x^2 - 3x + m)^8 + (x^2 - (2m + 1)x + m^2)^8 = ((2m - 2)x + m - m^2)^8 \;(1)$. Tìm $m$ để PT $(1)$ có đúng $4$ nghiệm phân biệt.*

**Lời giải.** PT $(1)$ tương đương với $(x^2 - 3x + m)^8 + (-x^2 + (2m + 1)x - m^2)^8 = ((2m - 2)x + m - m^2)^8$. Đặt $a = x^2 - 3x + m, \; b = -x^2 + (2m + 1)x - m^2 \Rightarrow a + b = (2m - 2)x + m - m^2$. Theo tính chất 4 thì $a = 0$ hoặc $b = 0$:

$$\left[\begin{array}{ll} x^2 - 3x + m = 0 & (4) \\ -x^2 + (2m + 1)x - m^2 = 0 & (5). \end{array}\right.$$

Cộng vế theo vế $(4)$ và $(5)$ được $(m - 1)(2x - m) = 0 \Leftrightarrow m = 1$ hoặc $x = \dfrac{m}{2}$ (thay vào $(4)$ được $m = 0$ hoặc $m = 2$).

PT $(4)$ có $2$ nghiệm phân biệt $\Leftrightarrow 9 - 4m > 0 \Leftrightarrow m < \dfrac{9}{4}$; PT $(5)$ có $2$ nghiệm phân biệt $\Leftrightarrow 4m + 1 > 0 \Leftrightarrow m > -\dfrac{1}{4}$.

Vậy PT $(1)$ có đúng $4$ nghiệm phân biệt $\Leftrightarrow m \in \left(-\dfrac{1}{4}; \dfrac{9}{4}\right) \setminus \{0; 1; 2\}$.

## Bài tập

**1. Giải các phương trình:**

a) $\dfrac{(4x^2 + 5x + 1)^{10} + \left(4x^2 + 3x + \dfrac{4}{4x^2 + 1}\right)^{10}}{2^{11}(x + 1)^{20}} = 1$.

b) $(x + 2)^6 = \dfrac{128\big[2x^6 - (3x + 2)^6\big]}{(x - 1)^6 + (x + 3)^6}$.

c) $\dfrac{(8x^4 + 8x^2 - 2)^{10} + (5 + 2x\sqrt{1 - x^2})^{10}}{(2x^2 + 1)^{20}} = 2$.

d) $(x + \sqrt{2 + x})^8 + (\sqrt{12 + x^2} + \sqrt{2 - x} - 2x)^8 = 2^9$.

**2. Giải các hệ phương trình:**

a) $\begin{cases} x^2 + y^2 = 1 \\ x^{80} + y^{80} = \dfrac{1}{2^{15}}(x^8 + y^8)^8. \end{cases}$

b) $\begin{cases} (x^3 + y^3 + 1 - \sqrt{2})^5 + (x + y + 1 + \sqrt{2})^5 = 82 \\ \sqrt{5 + 4x - y^2} - x\sqrt[3]{\dfrac{x^2 + y^2 + 2}{3}} = 2. \end{cases}$

c) $\begin{cases} \left(\dfrac{2x^2 - x + y + 2}{x^2 - x + 1}\right)^5 + (x^3 + y^3 + 1)^5 = 33 \\ \left(\dfrac{2y}{x^2 + 1}\right)^{28} + \left(\dfrac{xy + 1}{y^2 + 1}\right)^{28} = \dfrac{1}{2^{13}}. \end{cases}$

d) $\begin{cases} \dfrac{1}{x^2} + \dfrac{1}{1 + y^2} = \dfrac{17}{2} \\ \dfrac{\left(x + \sqrt{y^2 + 1}\right)^8 + \left(2x^2 + 2y^2 + 2x\sqrt{y^2 + 1} + 1\right)^4}{17(x^2 + y^2)^4} = 1. \end{cases}$

**3.** Tìm $m$ để phương trình $(x^2 + mx + 2)^8 + (2x^2 + 4x + 2m)^8 = (x^2 - (m - 4)x + 2m - 2)^8$ có đúng $4$ nghiệm phân biệt.

**4.** Tìm $m$ để phương trình $(x^2 - 4x + m)^8 + (x^2 - (3m + 1)x + m^2)^8 = ((3m - 3)x + m - m^2)^8$ có số nghiệm nhiều nhất.

**5.** Tìm $m$ để phương trình $(x^3 - 3x - m)^7 + (x^2 + 3x + m)^7 = (x^3 + x^2)^7$ có đúng $7$ nghiệm phân biệt.

**6.** Cho phương trình $(x^3 - 3x + m)^7 - (3x - 5)^7 = (x^3 - 6x + m + 5)^7$.
a) Giải phương trình với $m = 0$. &emsp; b) Tìm $m$ để phương trình có đúng $7$ nghiệm phân biệt.

**7.** Cho phương trình $(x^4 - 3x^2 - m)^7 + (-x^3 + 3x^2 + m)^7 = (x^4 - x^3)^7$.
a) Giải phương trình với $m = -\dfrac{5}{8}$. &emsp; b) Tìm $m$ để phương trình có đúng $9$ nghiệm phân biệt.

**8.** Cho phương trình $(x^3 + 2x^2 - m)^9 - (x^3 - 3x - m)^9 = (2x^2 + 3x)^9$.
a) Giải phương trình với $m = 1$. &emsp; b) Tìm $m$ để phương trình có đúng $8$ nghiệm phân biệt.
