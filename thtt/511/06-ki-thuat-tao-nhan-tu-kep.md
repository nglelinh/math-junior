---
layout: thtt_article
title: "Kĩ thuật tạo nhân tử kép"
slug: 06-ki-thuat-tao-nhan-tu-kep
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Quang Nam (GV THPT Quỳ Hợp 2, Nghệ An)"
issue: 511
month: "01"
year: 2020
magazine_pages: "18–19"
pages: [20, 21]
lang: vi
permalink: /thtt/511/06-ki-thuat-tao-nhan-tu-kep/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-dien-dan-toan-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học Toán">
</figure>

Trong giải PT, BPT vô tỷ có chứa nhân tử kép thì việc phát hiện ra nó có nhân tử kép và phân tích phù hợp để tạo ra nhân tử đó điều rất quan trọng trong giải toán. Để làm được điều đó chúng ta sẽ xem xét một số nhận xét sau:

**Nhận xét 1:** *PT $f(x) = 0$ có nghiệm kép $x_0$ thì tồn tại khoảng $(a; b)$ chứa $x_0$ sao cho $f(x) > 0, \forall x \in (a; b)$ và $x \ne x_0$ hoặc $f(x) < 0, \forall x \in (a; b)$ và $x \ne x_0$.*

Nhận xét trên giúp chúng ta dùng máy tính cầm tay dự đoán được nghiệm tìm được của PT có phải là nghiệm kép hay không. Chẳng hạn, xét phương trình sau: $x^3 + x^2 - 5x + 3 = 0$ (1). Bấm máy tính ta thấy $x = 1$ và $x = -3$ là nghiệm PT. Ta sẽ xét xem 2 nghiệm vừa tìm nghiệm nào là nghiệm kép bằng cách xét bảng giá trị sau:

| $x$ | $-4$ | $-3$ | $-2$ | $0$ | $1$ | $2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $f(x) = x^3 + x^2 - 5x + 3$ | $-25$ | $0$ | $9$ | $3$ | $0$ | $5$ |

Từ bảng trên ta dự đoán $x = 1$ là nghiệm kép của phương trình. Dự đoán trên là đúng vì PT (1) $\Leftrightarrow (x - 1)^2(x + 3) = 0$.

**Nhận xét 2.** *Nếu phương trình $f(x) - (ax + b) = 0$ có nghiệm kép $x_0$ thì*

$$\begin{cases} f(x_0) = ax_0 + b \\ f'(x_0) = a \end{cases} \quad \text{hay} \quad \begin{cases} b = f(x_0) - x_0 f'(x_0) \\ a = f'(x_0) \end{cases}$$

$\Rightarrow y = ax + b$ là phương trình tiếp tuyến của đồ thị hàm số $y = f(x)$.

Áp dụng các nhận xét trên để giải các bài toán sau:

**Bài toán 1.** *Giải phương trình:*

$$4\sqrt{x + 1} = x^2 - 5x + 14 \quad (1)$$

*Phân tích:* ĐK: $x \ge -1$. Khi đó $(1) \Leftrightarrow x^2 - 5x + 14 - 4\sqrt{x + 1} = 0$. Sử dụng máy tính ta tìm được nghiệm $x = 3$. Đặt $f(x) = x^2 - 5x + 14 - 4\sqrt{x + 1}$. Xét bảng giá trị sau:

| $x$ | $2$ | $2{,}5$ | $3$ | $3{,}5$ | $4$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | $8 - 4\sqrt{3}$ | $\dfrac{31 - 8\sqrt{14}}{4}$ | $0$ | $\dfrac{35 - 24\sqrt{2}}{4}$ | $10 - 4\sqrt{5}$ |

Ta thấy $f(2) > 0, f(2{,}5) > 0, f(3{,}5) > 0, f(4) > 0 \Rightarrow$ dự đoán $x = 3$ là nghiệm kép của PT. Tạo nhân tử kép $(x - 3)^2$ cho PT: PT tiếp tuyến của đồ thị hàm số $y = 4\sqrt{x + 1}$ tại $x = 3$ là $y = x + 5$.

**Lời giải.** ĐK: $x \ge -1$. Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow x^2 - 5x + 14 - 4\sqrt{x + 1} = 0 \\
&\Leftrightarrow x^2 - 6x + 9 + (x + 5 - 4\sqrt{x + 1}) = 0 \\
&\Leftrightarrow (x - 3)^2 + \frac{(x - 3)^2}{x + 5 + 4\sqrt{x + 1}} = 0 \\
&\Leftrightarrow (x - 3)^2 \underbrace{\left(1 + \frac{1}{x + 5 + 4\sqrt{x + 1}}\right)}_{(*)} = 0 \Leftrightarrow x = 3
\end{aligned}$$

(vì $(*) > 0, \forall x \ge -1$). Nghiệm PT là $x = 3$.

**Bài toán 2.** *Giải phương trình:*

$$\sqrt{2x - 1} + \sqrt[3]{3x - 2} = 2x \quad (2).$$

*Phân tích:* ĐK: $x \ge \dfrac{1}{2}$. Sử dụng máy tính dự đoán $(x - 1)^2$ là nhân tử kép của PT. PT tiếp tuyến của đồ thị hàm số $y = \sqrt{2x - 1}$ tại $x = 1$ là $y = x$. PT tiếp tuyến của đồ thị hàm số $y = \sqrt[3]{3x - 2}$ tại $x = 1$ là $y = x$.

**Lời giải.** ĐK: $x \ge \dfrac{1}{2}$. Khi đó:

$$\begin{aligned}
(2) &\Leftrightarrow (x - \sqrt{2x - 1}) + (x - \sqrt[3]{3x - 2}) = 0 \\
&\Leftrightarrow \frac{(x - 1)^2}{x + \sqrt{2x - 1}} + \frac{x^3 - 3x + 2}{x^2 + x\sqrt[3]{3x - 2} + \sqrt[3]{(3x - 2)^2}} = 0 \\
&\Leftrightarrow \frac{(x - 1)^2}{x + \sqrt{2x - 1}} + \frac{(x - 1)^2(x + 2)}{x^2 + x\sqrt[3]{3x - 2} + \sqrt[3]{(3x - 2)^2}} = 0 \\
&\Leftrightarrow (x - 1)^2 \underbrace{\left(\frac{1}{x + \sqrt{2x - 1}} + \frac{x + 2}{x^2 + x\sqrt[3]{3x - 2} + \sqrt[3]{(3x - 2)^2}}\right)}_{(*)} = 0 \\
&\Leftrightarrow x = 1 \quad \left(\text{vì } (*) > 0, \forall x \ge \frac{1}{2}\right).
\end{aligned}$$

Nghiệm PT là $x = 1$.

**Bài toán 3.** *Giải bất phương trình:*

$$\sqrt{2x^2 - 10x + 16} - \sqrt{x - 1} \le x - 3 \quad (3).$$

*Phân tích:* ĐK: $x \ge 1$. Sử dụng máy tính dự đoán $(x - 5)^2$ là nhân tử kép của BPT. PT tiếp tuyến của đồ thị hàm số $y = \sqrt{2x^2 - 10x + 16}$ tại $x = 5$ là $y = \dfrac{5}{4}x - \dfrac{9}{4}$. PT tiếp tuyến của đồ thị hàm số $y = \sqrt{x - 1}$ tại $x = 5$ là $y = \dfrac{1}{4}x + \dfrac{3}{4}$.

**Lời giải.** ĐK: $x \ge 1$. Khi đó từ BPT (3) ta có:

$$\begin{aligned}
&\left(\sqrt{2x^2 - 10x + 16} - \frac{5}{4}x + \frac{9}{4}\right) + \left(\frac{1}{4}x + \frac{3}{4} - \sqrt{x - 1}\right) \le 0 \\
&\Leftrightarrow (4\sqrt{2x^2 - 10x + 16} - 5x + 9) + (x + 3 - 4\sqrt{x - 1}) \le 0 \\
&\Leftrightarrow \frac{7(x^2 - 10x + 25)}{4\sqrt{2x^2 - 10x + 16} + 5x - 9} + \frac{x^2 - 10x + 25}{x + 3 + 4\sqrt{x - 1}} \le 0 \\
&\Leftrightarrow (x - 5)^2 \underbrace{\left(\frac{7}{4\sqrt{2x^2 - 10x + 16} + 5x - 9} + \frac{1}{x + 3 + 4\sqrt{x - 1}}\right)}_{(*)} \le 0 \quad (**)
\end{aligned}$$

Vì $x \ge 1 \Rightarrow 5x - 9 \ge -4$ và $4\sqrt{2x^2 - 10x + 16} = 4\sqrt{2\left(x - \dfrac{5}{2}\right)^2 + \dfrac{7}{2}} \ge 4\sqrt{\dfrac{7}{2}} > 4$ nên $4\sqrt{2x^2 - 10x + 16} + 5x - 9 > 0$. Do đó $(*) > 0$ và $(x - 5)^2 \ge 0$. Vậy $(**) \Leftrightarrow x = 5$. Nghiệm (3) là $x = 5$.

**Bài toán 4.** *Giải bất phương trình:*

$$(4x - 14)\sqrt{2 - x} + (x + 1)\sqrt{2x - 1} - 6x^2 + 14 \le 0 \quad (4)$$

*Phân tích:* ĐK: $\dfrac{1}{2} \le x \le 2$. Sử dụng máy tính dự đoán $(x - 1)^2$ là nhân tử kép của bất PT. PT tiếp tuyến của đồ thị hàm số $y = \sqrt{2 - x}$ tại $x = 1$ là $y = -\dfrac{1}{2}x + \dfrac{3}{2}$. PT tiếp tuyến của đồ thị hàm số $y = \sqrt{2x - 1}$ tại $x = 1$ là $y = x$.

**Lời giải.** ĐK: $\dfrac{1}{2} \le x \le 2$. Khi đó:

$$\begin{aligned}
(4) &\Leftrightarrow (4x - 14)\left(\sqrt{2 - x} + \frac{1}{2}x - \frac{3}{2}\right) + (x + 1)(\sqrt{2x - 1} - x) - 7x^2 + 14x - 7 \le 0 \\
&\Leftrightarrow (2x - 7)(2\sqrt{2 - x} + x - 3) + (x + 1)(\sqrt{2x - 1} - x) - 7x^2 + 14x - 7 \le 0 \\
&\Leftrightarrow \frac{(2x - 7)(x - 1)^2}{x - 3 - 2\sqrt{2 - x}} - \frac{(x + 1)(x - 1)^2}{\sqrt{2x - 1} + x} - 7(x - 1)^2 \le 0 \\
&\Leftrightarrow (x - 1)^2 \underbrace{\left(\frac{2x - 7}{x - 3 - 2\sqrt{2 - x}} - \frac{x + 1}{\sqrt{2x - 1} + x} - 7\right)}_{(*)} \le 0 \quad (**)
\end{aligned}$$

Ta thấy: $\forall x \in \left[\dfrac{1}{2}; 2\right]$ thì $3 \le 7 - 2x \le 6$, $1 \le 2\sqrt{2 - x} + 3 - x \le 2\sqrt{\dfrac{3}{2}} + \dfrac{5}{2} \Rightarrow \dfrac{7 - 2x}{2\sqrt{2 - x} + 3 - x} < 6$, suy ra $\dfrac{2x - 7}{x - 3 - 2\sqrt{2 - x}} - 7 < 0$, do đó $(*) < 0$.

$\Rightarrow$ BPT $(**)$ đúng $\forall x \in \left[\dfrac{1}{2}; 2\right]$. Tập nghiệm BPT $(**)$ là $\left[\dfrac{1}{2}; 2\right]$.

## Bài tập

1. *(TH&TT T4/364)* Giải phương trình:
   a) $x^4 - 2x^2\sqrt{x^2 - 2x + 16} + 2x^2 - 6x + 20 = 0$;
   b) $x^2 - 2(x + 1)\sqrt{3x + 1} = 2\sqrt{2x^2 + 5x + 2} - 8x - 5$;
   c) $\sqrt{7x^2 - 22x + 8} + \sqrt{7x^2 + 8x + 13} + \sqrt{31x^2 + 14x + 4} = 3\sqrt{3}(x + 2)$.

2. *(Chuyên Phú Yên – 2015)* Giải hệ phương trình:

$$\begin{cases} 4x^3 - 12x^2 + 15x = (y + 1)\sqrt{2y - 1} + 7 \\ 6(x - 2)y - x + 26 = 6\sqrt[3]{16x + 24y - 28} \end{cases}$$
