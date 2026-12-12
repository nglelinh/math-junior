---
layout: thtt_article
title: "Phương pháp tách giá trị nguyên để giải phương trình nghiệm nguyên"
slug: 01-phuong-phap-tach-gia-tri-nguyen-de-giai-phuong-trinh-nghiem-nguyen
section: "Dành cho THCS"
author: "Trần Văn Thương (GV THPT Phú Mỹ, Bà Rịa - Vũng Tàu)"
issue: 498
month: "12"
year: 2018
magazine_pages: "1–3, 7"
pages: [3, 4, 5, 9]
lang: vi
permalink: /thtt/498/01-phuong-phap-tach-gia-tri-nguyen-de-giai-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Phương trình nghiệm nguyên là một dạng toán khó trong số học. Có nhiều phương pháp để giải bài toán dạng này, như phương pháp sử dụng miền giá trị, phương pháp sử dụng các tính chất số học, phương pháp kẹp, ... Trong bài viết này chúng tôi giới thiệu phương pháp tách ra giá trị nguyên để giải một số dạng phương trình nghiệm nguyên có hai ẩn số.

## I. Phương trình nghiệm nguyên có một ẩn bậc nhất

**Phương pháp.** Giả sử phương trình nghiệm nguyên $F(x, y) = 0$ có $y$ là bậc nhất. Khi đó ta đưa phương trình về dạng $y = f(x)$ và sử dụng tính chất $x, y$ nguyên để giải.

**Thí dụ 1.** *Tìm tất cả các số nguyên $x, y$ thoả mãn phương trình: $x^2 + xy = 6x + 5y + 8$.*

**Lời giải.** Ta có $x^2 + xy = 6x + 5y + 8 \Leftrightarrow (x-5)y = -x^2 + 6x + 8 \Leftrightarrow y = \dfrac{-x^2+6x+8}{x-5}$ (do $x = 5$ không là nghiệm PT) $\Leftrightarrow y = -x + 1 + \dfrac{13}{x-5}$.
Do $x, y$ là các số nguyên nên $x - 5$ là ước của $13$. Từ đây tìm được nghiệm nguyên của phương trình là: $(18; -16), (-8; 8), (6; 8), (4; 16)$.

**Thí dụ 2** *(Trích đề tuyển sinh vào lớp 10 THPT chuyên Phú Thọ, năm học 2016 – 2017)*. *Tìm tất cả các số nguyên $x, y$ thoả mãn phương trình: $2x^3 + 2x^2 y + x^2 + 2xy = x + 10$.*

**Lời giải.** Ta có $2x^3 + 2x^2y + x^2 + 2xy = x + 10 \Leftrightarrow 2y(x^2+x) = -2x^3 - x^2 + x + 10 \Leftrightarrow 2y = \dfrac{-2x^3-x^2+x+10}{x^2+x}$ (do $x = 0, x = -1$ không là nghiệm PT) $\Leftrightarrow 2y = -2x + 1 + \dfrac{10}{x^2+x}$.
Vì $x, y$ là các số nguyên nên $x^2+x$ là ước của $10$. Mặt khác $x^2+x = x(x+1)$ là tích hai số nguyên liên tiếp nên $x^2+x$ chẵn. Do đó $x^2+x \in \{\pm 2; \pm 10\}$. Từ đây ta tìm được nghiệm của phương trình là $(1; 2)$ và $(-2; 5)$.

**Thí dụ 3.** *Tìm tất cả các số nguyên $x, y$ thoả mãn phương trình $x^3 - x^2y + 3x - 2y - 5 = 0$.*

**Lời giải.** Ta có $x^3 - x^2y + 3x - 2y - 5 = 0 \Leftrightarrow (x^2+2)y = x^3 + 3x - 5 \Leftrightarrow y = \dfrac{x^3+3x-5}{x^2+2} = x + \dfrac{x-5}{x^2+2}$ $(1)$.
Do $x, y$ nguyên nên $\dfrac{x-5}{x^2+2}$ nguyên. Đặt $m = \dfrac{x-5}{x^2+2} \Leftrightarrow mx^2 - x + 2m + 5 = 0$ $(2)$.
- Nếu $m = 0$ thì $x = 5 \Rightarrow y = 5$.
- Nếu $m \neq 0$ thì phương trình $(2)$ có nghiệm khi $\Delta = -8m^2 - 20m + 1 \ge 0 \Leftrightarrow \dfrac{-5-3\sqrt{3}}{4} \le m \le \dfrac{-5+3\sqrt{3}}{4}$. Mà $m$ nguyên nên $m = -2, m = -1$.
  - Với $m = -2 \Rightarrow \dfrac{x-5}{x^2+2} = -2 \Leftrightarrow 2x^2 + x - 1 = 0 \Leftrightarrow x = -1$ (loại $x = 1/2$). Từ $(1)$ suy ra $y = -3$.
  - Với $m = -1 \Rightarrow \dfrac{x-5}{x^2+2} = -1 \Leftrightarrow x^2 + x - 3 = 0$ (không có nghiệm nguyên).

Vậy nghiệm nguyên của phương trình là $(5; 5), (-1; -3)$.

## II. Phương trình nghiệm nguyên chứa các đại lượng $xy$ và $x+y$ hoặc $x-y$

**Phương pháp.** Để giải phương trình dạng này ta biến đổi phương trình đã cho về một trong các dạng $xy = f(x+y)$, $xy = f(x-y)$, $x+y = f(xy)$, $x-y = f(xy)$ trong đó $f(t)$ là một hàm phân thức hữu tỉ và đưa về dạng trên để giải.

**Thí dụ 4** *(Trích đề tuyển sinh lớp 10 THPT chuyên Lê Hồng Phong Nam Định, năm học 2014 – 2015)*. *Tìm tất cả các số nguyên $x, y$ thoả mãn phương trình: $x^3 + y^3 - 3xy = 1$.*

**Lời giải.** Ta có $x^3 + y^3 - 3xy = 1 \Leftrightarrow (x+y)^3 - 3xy(x+y) - 3xy = 1$. Đặt $a = x+y, \; b = xy$ ta có $a, b$ nguyên và $a^3 - 3ab - 3b = 1 \Leftrightarrow 3b(a+1) = a^3 - 1 \Leftrightarrow 3b = \dfrac{a^3-1}{a+1} = a^2 - a + 1 - \dfrac{2}{a+1}$.
Vì $a, b$ nguyên nên $a+1$ là ước của $2$, do đó $a+1 \in \{\pm 1; \pm 2\}$. Tìm được $(a; b) \in \{(-2; 3), (1; 0)\}$.
- Với $a = -2, b = 3$: vô nghiệm.
- Với $a = 1, b = 0 \Rightarrow (x; y) = (0; 1); (1; 0)$.

Vậy phương trình đã cho có hai nghiệm nguyên $(0; 1); (1; 0)$.

**Thí dụ 5** *(Trích TH&TT bài T9/464, tháng 2 năm 2016)*. *Tìm tất cả các số nguyên dương $x, y$ thỏa mãn phương trình: $x^3 + y^3 = x^2 + 12xy + y^2$.*

**Lời giải.** Đặt $a = x+y, \; b = xy$ ($a, b \in \mathbb{N}^*$) ta có $a^3 - 3ab = a^2 + 10b \Leftrightarrow 27b = 9a^2 - 30a + 100 - 3(3a-10) - \dfrac{1300}{3a+10}$.
Do $3a+10$ là ước của $1300$ và $3a+10 \ge 16$, thử trực tiếp được $a \in \{5; 14; 30; 40; 105; 430\}$ và điều kiện $a^2 \ge 4b$ cho $(a; b) \in \{(5; 4), (14; 49)\}$.
Vậy nghiệm nguyên dương của PT là $(1; 4); (4; 1); (7; 7)$.

**Thí dụ 6** *(Trích đề tuyển sinh vào lớp 10 THPT chuyên ĐHSP Hà Nội 2016 – 2017)*. *Tìm tất cả các số nguyên dương $x, y$ thoả mãn phương trình $x^3 - y^3 = 95(x^2 + y^2)$.*

**Lời giải.** Đặt $a = x-y, \; b = xy$ ta có $a^3 + 3ab = 95(a^2 + 2b) \Leftrightarrow b = \dfrac{a^2(95-a)}{3a-190} \Leftrightarrow 27b = -9a^2 + 285a + 18050 + \dfrac{3429500}{3a-190}$.
Do $b > 0$ nên $\dfrac{190}{3} < a < 95 \Rightarrow 64 \le a \le 94 \Rightarrow 2 \le 3a-190 \le 92$.
Mà $3429500 = 2^2 \cdot 5^3 \cdot 19^3$ nên các ước thuộc $[2; 92]$ là $\{2, 4, 5, 10, 19, 20, 25, 38, 50, 76\}$. Thử các cặp $(a; b)$, chỉ có hệ $\begin{cases} x-y = 65 \\ xy = 25350 \end{cases}$ cho nghiệm nguyên dương $(x; y) = (195; 130)$.

**Thí dụ 7** *(Trích đề tập huấn đội tuyển Singapore 2003)*. *Tìm nghiệm nguyên của phương trình $x^3 + 27xy + 2009 = y^3$.*

**Lời giải.** Viết lại $(x-y)^3 + 3xy(x-y) + 27xy + 2009 = 0$. Đặt $a = x-y, \; b = xy$ ta có $3b = -a^2 + 9a - 81 - \dfrac{1280}{a+9}$.
Với $a+9 \mid 1280$ và điều kiện tồn tại $x, y$ là $a^2 \ge -4b$, chỉ có duy nhất cặp $(a; b) = (-14; -49)$ thỏa mãn, cho nghiệm $(x; y) = (-7; 7)$.

**Thí dụ 8.** *Tìm nghiệm nguyên của phương trình: $x^3 - y^3 = x^2 - 6xy + y^2 - 3(x-y)$.*

**Lời giải.** Đặt $a = x-y, \; b = xy$ ta có $a^3 + 3ab = a^2 - 4b - 3a \Leftrightarrow 81b = -27a^2 + 63a - 165 + \dfrac{660}{3a+4}$.
Do $3a+4$ là ước của $660$ và điều kiện $a^2 \ge -4b$, ta tìm được các cặp $(a; b)$ thỏa mãn là $(-1; 5), (0; 0), (2; -1), (6; -9)$. Từ đó các nghiệm nguyên $(x; y)$ của phương trình là $(0; 0), (1; -1), (3; -3)$.

## Bài tập

Tìm nghiệm nguyên của các phương trình sau:
1. $x^2y - 5x^2 - xy - x + y - 1 = 0$.
2. $2(x^3 + y^3) + 1 = 19xy$.
3. $x^3 - y^3 + 3xy = 3$.
4. $8x^3 - y^3 = 2xy + 61$.
5. $x^3 - x^2 - 2xy = y^3 + y^2 + 100$.
6. $x^3 + y^3 + 6xy = x^2 + y^2 - 3(x+y)$.
