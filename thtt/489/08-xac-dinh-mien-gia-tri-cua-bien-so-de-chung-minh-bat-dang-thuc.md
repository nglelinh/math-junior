---
layout: thtt_article
title: "Xác định miền giá trị của biến số để chứng minh bất đẳng thức"
slug: 08-xac-dinh-mien-gia-tri-cua-bien-so-de-chung-minh-bat-dang-thuc
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)"
issue: 489
month: "03"
year: 2018
magazine_pages: "22–23, tiếp tr. 42"
pages: [24, 25, 44]
lang: vi
permalink: /thtt/489/08-xac-dinh-mien-gia-tri-cua-bien-so-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Bài viết giới thiệu cách chứng minh bất đẳng thức (BĐT) hoặc tìm GTLN, GTNN của các biểu thức dựa vào việc xác định miền giá trị của biến số.

## I. Tính chất
1. $x \in [a; b] \Rightarrow (x - a)(x - b) \le 0$;
2. $x \ge a \Rightarrow m^2(x - a) \ge 0, \forall m$;
3. $x \le a \Rightarrow m^2(x - a) \le 0, \forall m$;
4. $x, y \in [a; b] \Rightarrow |x - y| \le b - a$;
5. $a \le x \le y \le b \Rightarrow a - b \le x - y \le 0$, $0 \le y - x \le b - a$;
6. $0 < a \le x \le y \le b \Rightarrow \dfrac{a}{b} \le \dfrac{x}{y} \le 1$, $1 \le \dfrac{y}{x} \le \dfrac{b}{a}$;
7. $\begin{cases} 0 < x \le a \\ m \ge n \end{cases} \Rightarrow \left(\dfrac{x}{a}\right)^m \le \left(\dfrac{x}{a}\right)^n$;
8. $x, y, z \in [a; b] \Rightarrow (x - a)(y - a)(z - a) \ge 0$, $(x - b)(y - b)(z - b) \le 0$; ...

## II. Một số thí dụ

**Thí dụ 1.** Cho các số không âm $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh $a^2 + b^2 + c^2 \le 1$.  
*Lời giải.* Vì $0 \le a, b, c \le 1$ nên $a^2 \le a, b^2 \le b, c^2 \le c \Rightarrow a^2 + b^2 + c^2 \le a + b + c = 1$. Dấu bằng khi $(a, b, c) = (1, 0, 0)$ và các hoán vị.

**Thí dụ 2.** Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Chứng minh $a^2 + b^2 + c^2 \le 5$.  
*Lời giải.* Từ $(2 - a)(2 - b)(2 - c) \ge 0 \Leftrightarrow 8 + 2(ab + bc + ca) - 4(a + b + c) - abc \ge 0$. Cộng hai vế với $a^2 + b^2 + c^2$ và thay $a + b + c = 3$: $8 + 9 - 12 - abc \ge a^2 + b^2 + c^2 \Rightarrow a^2 + b^2 + c^2 \le 5 - abc \le 5$. Dấu bằng khi $(a, b, c)$ là hoán vị của $(0, 1, 2)$.

**Thí dụ 3.** Với $a, b \ge 0$ mà $a + b = 3$, tìm GTLN của $P = a^3 + b^3$.  
*Hướng dẫn.* $0 \le a, b \le 3 \Rightarrow a^3 \le 9a, b^3 \le 9b \Rightarrow P \le 9(a + b) = 27$. Vậy $\max P = 27$ khi $(a, b) \in \{(0; 3), (3; 0)\}$.

**Thí dụ 4.** Với $n$ số không âm $x_1, \dots, x_n$ ($n > 1$) có tổng bằng $1$, tìm GTLN của $P = x_1^{100} + \dots + x_n^{100}$.  
*Lời giải.* Do $0 \le x_i \le 1$ nên $x_i^{100} \le x_i \Rightarrow P \le \sum x_i = 1$. Vậy $\max P = 1$ khi một số bằng $1$ và $n - 1$ số bằng $0$.

**Thí dụ 5.** Cho $1 \le x \le y \le 4$. Tìm GTLN của $P = \dfrac{6x + y}{x + y} + \dfrac{7x - y}{2x + 3y}$.  
*Lời giải.* Đặt $t = \dfrac{x}{y} \in \left[\dfrac{1}{4}; 1\right]$. Ta có $f(t) = \dfrac{6t + 1}{t + 1} + \dfrac{7t - 1}{2t + 3}$ có $f'(t) = \dfrac{5}{(t + 1)^2} + \dfrac{23}{(2t + 3)^2} > 0$, nên $\max P = f(1) = \dfrac{47}{10}$ khi $x = y \in [1; 4]$.

**Thí dụ 6.** Cho các số nguyên $1 \le x \le y \le 30$. Tìm GTNN của $P = \dfrac{(2x - y)\sqrt{x}}{y\sqrt{y}}$.  
*Lời giải.* Đặt $t = \dfrac{x}{y} \in \left[\dfrac{1}{30}; 1\right]$, ta có $P = f(t) = (2t - 1)\sqrt{t}$, $f'(t) = \dfrac{6t - 1}{2\sqrt{t}} = 0 \Leftrightarrow t = \dfrac{1}{6}$. Lập bảng biến thiên trên $\left[\dfrac{1}{30}; 1\right]$ suy ra $\min P = f\left(\dfrac{1}{6}\right) = -\dfrac{\sqrt{6}}{9}$, đạt được khi $y = 6x$, tức $(x; y) \in \{(1; 6), (2; 12), (3; 18), (4; 24), (5; 30)\}$.

**Thí dụ 7.** Với $1 \le x \le y \le 5$, tìm GTNN của $P = 2(x^2 + y^2) + 4(x - y - xy) + 7$.  
*Lời giải.* Đặt $t = x - y \in [-4; 0]$, ta có $P = 2t^2 + 4t + 7 \ge 5$, đạt được tại $t = -1$, tức $x = \alpha, y = \alpha + 1$ với $\alpha \in [1; 4]$.

**Thí dụ 8.** Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$. Tìm GTNN của:
$$P = 2(a^4 + b^3 + c) + 4(a^2 b^2 + b^2 c^2 + c^2 a^2) + \frac{4}{a^2 + b^2 + c^2}.$$
*Lời giải.* Vì $a, b, c \in [0; 1]$ nên $b^3 \ge b^4, c \ge c^4$, suy ra $P \ge 2(a^2 + b^2 + c^2)^2 + \dfrac{4}{a^2 + b^2 + c^2}$. Đặt $t = a^2 + b^2 + c^2 \in (0; 1]$, hàm $f(t) = 2t^2 + \dfrac{4}{t}$ có $f'(t) = \dfrac{4(t^3 - 1)}{t^2} \le 0$ trên $(0; 1]$, nên $\min_{t \in (0; 1]} f(t) = f(1) = 6$. Vậy $\min P = 6$ khi $(a, b, c) = (1, 0, 0)$ và các hoán vị.

## III. Bài tập
1. Cho $a, b \ge 0$ thỏa mãn $a^3 + b^3 = 1$. Tìm GTNN của $P = a + b$.
2. Cho $x, y \ge 0$ thỏa mãn $x^4 + y^4 = 1$. Tìm GTNN của $P = x^3 + y^3 + 3(x + y)(xy - 1) + 1$.
3. Cho $1 \le x \le y \le 4$. Tìm GTLN và GTNN của $P = \dfrac{x\sqrt{x^2 + y^2}}{y^2}$.
4. Cho $0 \le x \le y \le 5$. Tìm GTLN và GTNN của $P = x^2 + y^2 - 2(x - y + xy) + 8$.
5. Cho $x, y > 0$ thỏa mãn $x^2 + y^2 \le 3xy$. Tìm GTNN của $P = \dfrac{x^3}{y^3} + \dfrac{y^3}{x^3} - \dfrac{15}{4}\left(\dfrac{x^2}{y^2} + \dfrac{y^2}{x^2}\right) + 3\left(\dfrac{x}{y} + \dfrac{y}{x}\right)$.
