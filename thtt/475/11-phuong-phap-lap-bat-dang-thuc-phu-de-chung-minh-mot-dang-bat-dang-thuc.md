---
layout: thtt_article
title: "Phương pháp lập bất đẳng thức phụ để chứng minh một dạng bất đẳng thức"
slug: "11-phuong-phap-lap-bat-dang-thuc-phu-de-chung-minh-mot-dang-bat-dang-thuc"
section: "Diễn đàn Dạy học toán"
author: "Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên)"
issue: 475
month: 1
year: 2017
magazine_pages: "28–31"
lang: vi
permalink: /thtt/475/11-phuong-phap-lap-bat-dang-thuc-phu-de-chung-minh-mot-dang-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học toán">
</figure>

Xét dạng bất đẳng thức quen thuộc: cho $a_1, a_2, \dots, a_n \in D$ thỏa mãn $g(a_1) + g(a_2) + \dots + g(a_n) \ge k$ (hoặc $\le k$), chứng minh $f(a_1) + f(a_2) + \dots + f(a_n) \ge M$ (hoặc $\le M$). Phương pháp cơ bản là xây dựng một bất đẳng thức phụ dạng
$$f(x) \ge f(x_0) + m[g(x) - g(x_0)], \quad \forall x \in D$$
với điểm rơi $x_0$, chọn hằng số $m$ sao cho $F(x) = f(x) - f(x_0) - m[g(x) - g(x_0)]$ có nghiệm kép tại $x = x_0$ (tức là $F'(x_0) = 0$).

## Các bài toán minh họa

### Bài toán 1
*Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca \le 3abc$. Chứng minh $\dfrac{a^2}{a + 1} + \dfrac{b^2}{b + 1} + \dfrac{c^2}{c + 1} \ge \dfrac{3}{2}$.*

**Lời giải.** Ta chứng minh bất đẳng thức phụ:
$$\frac{x^2}{x + 1} \ge \frac{1}{2} - \frac{3}{4}\left(\frac{1}{x} - 1\right), \quad \forall x > 0. \quad (1)$$
Xét $F(x) = \dfrac{x^2}{x + 1} - \dfrac{1}{2} + \dfrac{3}{4}\left(\dfrac{1}{x} - 1\right)$, ta có:
$$F'(x) = \frac{(x - 1)(4x^3 + 12x^2 + 9x + 3)}{4x^2(x + 1)^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/bdt-phu-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số F(x) trong Bài toán 1">
</figure>

Từ bảng biến thiên suy ra $F(x) \ge F(1) = 0$, $\forall x > 0$. Thay $x$ lần lượt bởi $a, b, c$ vào $(1)$ rồi cộng lại (với $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 3$), ta được đpcm. Đẳng thức khi $a = b = c = 1$.

### Bài toán 2
*Cho $a, b, c > 0$. Chứng minh $\displaystyle\sum_{\text{cyc}} \dfrac{a^2}{a^2 + b^2 + c^2 + 3bc} \ge \dfrac{1}{2}$.*

**Lời giải.** Chuẩn hóa $a^2 + b^2 + c^2 = 3 \Rightarrow abc \le 1$, suy ra $\sum \dfrac{a^2}{1 + bc} \ge \sum \dfrac{a^3}{1 + a}$. Chứng minh BĐT phụ:
$$\frac{x^3}{1 + x} \ge \frac{5x^2 - 1}{8}, \quad \forall x \in (0; \sqrt{3}) \iff (x - 1)^2(3x + 1) \ge 0.$$
Cộng ba bất đẳng thức cho $a, b, c$ ta được $\sum \dfrac{a^3}{1 + a} \ge \dfrac{1}{8}[5(a^2 + b^2 + c^2) - 3] = \dfrac{3}{2}$, đpcm. Đẳng thức khi $a = b = c$.

### Bài toán 3
*Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $\dfrac{a}{\sqrt{1 + a}} + \dfrac{b}{\sqrt{1 + b}} + \dfrac{c}{\sqrt{1 + c}} \ge \dfrac{3\sqrt{2}}{2}$.*

**Lời giải.** Từ $\ln a + \ln b + \ln c = 0$, ta chứng minh BĐT phụ:
$$\frac{x}{\sqrt{1 + x}} \ge \frac{1}{\sqrt{2}} + \frac{3}{4\sqrt{2}}\ln x, \quad \forall x > 0.$$
Xét $F(x) = \dfrac{x}{\sqrt{1 + x}} - \dfrac{1}{\sqrt{2}} - \dfrac{3}{4\sqrt{2}}\ln x$ có $F'(x) = 0 \Leftrightarrow (x - 1)(8x^3 + 31x^2 + 36x + 9) = 0$, suy ra $F(x) \ge F(1) = 0$. Cộng lại theo $a, b, c$ thu được đpcm.

### Bài toán 4
*Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 3$. Chứng minh $(a^2 + a + 1)(b^2 + b + 1)(c^2 + c + 1) \le 27$.*

**Lời giải.** Lấy logarit tự nhiên hai vế và dùng BĐT phụ $\ln(x^2 + x + 1) \le \ln 3 - 1 + x$ trên $[0; 3]$ (do $F'(x) = \dfrac{x - x^2}{x^2 + x + 1}$ đổi dấu tại $x = 1$, đạt GTLN $F(1) = 0$). Cộng ba bất đẳng thức suy ra đpcm.

### Bài toán 5
*Cho $a, b, c \ge 0$ thỏa mãn $5(ab + bc + ca) = 3(a + b + c) + 6$. Tìm GTNN của $S = ab^2(b + 1) + bc^2(c + 1) + ca^2(a + 1)$.*

**Lời giải.** Chứng minh BĐT phụ $x^3 + x^2 \ge 5x - 3$, $\forall x \ge 0$ (khảo sát $F(x) = x^3 + x^2 - 5x + 3 \ge F(1) = 0$). Khi đó $ca^2(a + 1) \ge 5ac - 3c$; cộng ba bất đẳng thức tương tự được $S \ge 5(ab + bc + ca) - 3(a + b + c) = 6$. Vậy $\min S = 6$ khi $a = b = c = 1$.

### Bài toán 6
*Cho $a, b, c > 0$. Tìm GTNN của $S = \dfrac{a}{b + 2c} + \dfrac{b}{c + 2a} + \dfrac{c}{a + 2b}$.*

**Lời giải.** Chuẩn hóa $a + b + c = 1$, viết $S = \dfrac{a}{1 + c - a} + \dfrac{b}{1 + a - b} + \dfrac{c}{1 + b - c}$. Với BĐT phụ $\dfrac{a}{1 + x - a} \ge a - a(x - a)$, $\forall x \in (0; 1)$, thay $x = c$ và làm tương tự rồi cộng lại ta có $S \ge (a + b + c) + (a^2 + b^2 + c^2 - ab - bc - ca) \ge 1$. Vậy $\min S = 1$ khi $a = b = c$.

### Bài toán 7
*Cho $a, b, c > 0$ có $a + b + c = 9$. Chứng minh $\dfrac{a^3 + b^3}{ab + 9} + \dfrac{b^3 + c^3}{bc + 9} + \dfrac{c^3 + a^3}{ca + 9} \ge 9$.*

**Lời giải.** Sử dụng $\dfrac{a^3 + b^3}{ab + 9} \ge \dfrac{(a + b)^3}{(a + b)^2 + 36}$ và BĐT phụ $\dfrac{x^3}{x^2 + 36} \ge x - 3$ ($\forall x \in (0; 18)$, tương đương $(x - 6)^2 \ge 0$). Thay $x$ lần lượt bởi $a + b, b + c, c + a$ rồi cộng lại được $\text{VT} \ge 2(a + b + c) - 9 = 9$. Đẳng thức khi $a = b = c = 3$.

### Bài toán 8
*Cho $a, b, c \ge 0$, có tối đa một số bằng $0$. Chứng minh $\sqrt{\dfrac{a}{b + c}} + \sqrt{\dfrac{b}{c + a}} + \sqrt{\dfrac{c}{a + b}} \ge 2$.*

**Lời giải.** Chuẩn hóa $a + b + c = 2$ và dùng BĐT phụ $\sqrt{\dfrac{x}{2 - x}} \ge x$, $\forall x \in [0; 2)$ (tương đương $\dfrac{x(x - 1)^2}{2 - x} \ge 0$). Cộng ba bất đẳng thức cho $a, b, c$ thu được đpcm. Đẳng thức khi $(a, b, c)$ là hoán vị của $(0, 1, 1)$.

## Bài tập tự luyện

1. Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{(b + c)^2} + \dfrac{b}{(c + a)^2} + \dfrac{c}{(a + b)^2} \ge \dfrac{9}{4(a + b + c)}$.
2. Cho $x, y, z \ge 0$ thỏa mãn $x^2 + y^2 + z^2 = 1$. Chứng minh $\dfrac{x}{1 - yz} + \dfrac{y}{1 - zx} + \dfrac{z}{1 - xy} \le \dfrac{3\sqrt{3}}{2}$.
3. Cho $a, b, c > 0$. Chứng minh $\dfrac{a^3}{a^2 + ab + 2b^2} + \dfrac{b^3}{b^2 + bc + 2c^2} + \dfrac{c^3}{c^2 + ca + 2a^2} \ge \dfrac{a + b + c}{4}$.
4. Cho $a, b, c > 0$ thỏa mãn $3(a + b + c) + 6abc \ge 12 + ab + bc + ca$. Tìm GTNN của $S = a^3 + b^3 + c^3 + abc(a + b + c)$.
5. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm GTNN của $S = \dfrac{a^3 + b^3}{a + 2b} + \dfrac{b^3 + c^3}{b + 2c} + \dfrac{c^3 + a^3}{c + 2a}$.
6. Cho $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $\dfrac{1}{a^3 + 2} + \dfrac{1}{b^3 + 2} + \dfrac{1}{c^3 + 2} \ge \dfrac{4}{3}$.
7. Cho $x, y, z \ge 0$ thỏa mãn $x + y + z = 1$. Tìm GTNN của $P = \sqrt{\dfrac{1 - x}{1 + x}} + \sqrt{\dfrac{1 - y}{1 + y}} + \sqrt{\dfrac{1 - z}{1 + z}}$.
