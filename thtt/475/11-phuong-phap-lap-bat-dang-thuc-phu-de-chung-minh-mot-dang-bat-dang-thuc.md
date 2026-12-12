---
layout: thtt_article
title: "Phương pháp lập bất đẳng thức phụ để chứng minh một dạng bất đẳng thức"
slug: 11-phuong-phap-lap-bat-dang-thuc-phu-de-chung-minh-mot-dang-bat-dang-thuc
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên)"
issue: 475
month: "01"
year: 2017
magazine_pages: "28–31"
pages: [30, 31, 32, 33]
lang: vi
permalink: /thtt/475/11-phuong-phap-lap-bat-dang-thuc-phu-de-chung-minh-mot-dang-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

## Nguyên tắc chung

Xét dạng bất đẳng thức quen thuộc: *Cho các số thực $a_1, a_2, \dots, a_n \in D$ thỏa mãn $g(a_1) + g(a_2) + \dots + g(a_n) \ge k$ (hoặc $\le k$). Chứng minh $f(a_1) + f(a_2) + \dots + f(a_n) \ge M$ (hoặc $\le M$).*

Ta xây dựng bất đẳng thức phụ dạng tiếp tuyến:
$$f(x) \ge f(x_0) + m\big[g(x) - g(x_0)\big], \quad \forall x \in D$$
với $x_0$ là điểm rơi của đẳng thức. Hai cách xác định tham số $m$:
- **Cách 1 (phân tích nhân tử):** Viết $f(x) - f(x_0) - m[g(x) - g(x_0)] = (x - x_0)[h(x) - mk(x)] \ge 0$. Chọn $m$ sao cho $h(x_0) - mk(x_0) = 0$ để xuất hiện nhân tử kép $(x - x_0)^2 P(x) \ge 0$, rồi kiểm tra $P(x) \ge 0,\; \forall x \in D$.
- **Cách 2 (đạo hàm):** Đặt $F(x) = f(x) - f(x_0) - m[g(x) - g(x_0)]$. Điều kiện tiếp xúc tại $x_0$ là $F'(x_0) = 0$, sau đó khảo sát $F(x)$ bằng bảng biến thiên để chứng minh BĐT phụ.

## Các bài toán minh họa

### Bài toán 1
Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca \le 3abc$. Chứng minh:
$$\frac{a^2}{a + 1} + \frac{b^2}{b + 1} + \frac{c^2}{c + 1} \ge \frac{3}{2}.$$

**Phân tích.** Điều kiện tương đương $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 3$. Chọn $f(x) = \dfrac{x^2}{x + 1}$, $g(x) = \dfrac{1}{x}$, điểm rơi $x_0 = 1$. Với $F(x) = \dfrac{x^2}{x + 1} - \dfrac{1}{2} - m\left(\dfrac{1}{x} - 1\right)$, giải $F'(1) = 0 \iff m = -\dfrac{3}{4}$.

**Lời giải.** Chứng minh BĐT phụ:
$$\frac{x^2}{x + 1} \ge \frac{1}{2} - \frac{3}{4}\left(\frac{1}{x} - 1\right), \quad \forall x > 0. \qquad (1)$$
Xét $F(x) = \dfrac{x^2}{x + 1} - \dfrac{1}{2} + \dfrac{3}{4}\left(\dfrac{1}{x} - 1\right)$ trên $(0; +\infty)$:
$$F'(x) = \frac{x^2 + 2x}{(x + 1)^2} - \frac{3}{4x^2} = \frac{(x - 1)(4x^3 + 12x^2 + 9x + 3)}{4x^2(x + 1)^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-12-bbt-bai-toan-1.svg' | relative_url }}" alt="Bảng biến thiên của F(x) trong Bài toán 1">
  <figcaption>Bảng biến thiên của hàm số $F(x)$ trên $(0; +\infty)$</figcaption>
</figure>

Từ bảng biến thiên suy ra $F(x) \ge F(1) = 0,\; \forall x > 0$, nên (1) đúng. Cộng (1) cho $x = a, b, c$:
$$\frac{a^2}{a + 1} + \frac{b^2}{b + 1} + \frac{c^2}{c + 1} \ge \frac{3}{2} - \frac{3}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{9}{4} \ge \frac{3}{2}.$$
Đẳng thức xảy ra $\iff a = b = c = 1$.

### Bài toán 2
Cho $a, b, c > 0$. Chứng minh:
$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} + \frac{b^2}{a^2 + b^2 + c^2 + 3ac} + \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{1}{2}.$$

**Lời giải.** Do BĐT thuần nhất, chuẩn hóa $a^2 + b^2 + c^2 = 3 \Rightarrow abc \le 1$. Khi đó:
$$\sum_{\text{cyc}} \frac{a^2}{3 + 3bc} \ge \frac{1}{2} \iff \sum_{\text{cyc}} \frac{a^2}{1 + bc} \ge \frac{3}{2}.$$
Lại có $\dfrac{a^2}{1 + bc} = \dfrac{a^3}{a + abc} \ge \dfrac{a^3}{1 + a}$. Ta chứng minh BĐT phụ:
$$\frac{x^3}{1 + x} \ge \frac{5x^2 - 1}{8}, \quad \forall x \in (0; \sqrt{3}). \qquad (2)$$
Thật vậy, $(2) \iff (x - 1)^2(3x + 1) \ge 0$, đúng với mọi $x > 0$. Thay $x = a, b, c$ vào (2) rồi cộng lại:
$$\sum_{\text{cyc}} \frac{a^3}{1 + a} \ge \frac{1}{8}\big[5(a^2 + b^2 + c^2) - 3\big] = \frac{3}{2}.$$
Đẳng thức xảy ra $\iff a = b = c$.

### Bài toán 3
Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh:
$$\frac{a}{\sqrt{1 + a}} + \frac{b}{\sqrt{1 + b}} + \frac{c}{\sqrt{1 + c}} \ge \frac{3\sqrt{2}}{2}.$$

**Lời giải.** Từ $abc = 1 \Rightarrow \ln a + \ln b + \ln c = 0$, chọn $g(x) = \ln x$, điểm rơi $x_0 = 1$, tìm được $m = \dfrac{3}{4\sqrt{2}}$. Chứng minh BĐT phụ:
$$\frac{x}{\sqrt{1 + x}} \ge \frac{1}{\sqrt{2}} + \frac{3}{4\sqrt{2}}\ln x, \quad \forall x > 0. \qquad (3)$$
Xét $F(x) = \dfrac{x}{\sqrt{1 + x}} - \dfrac{1}{\sqrt{2}} - \dfrac{3}{4\sqrt{2}}\ln x$ có $F'(x) = \dfrac{2 + x}{2\sqrt{(x + 1)^3}} - \dfrac{3}{4\sqrt{2}x}$. Giải $F'(x) = 0 \iff (x - 1)(8x^3 + 31x^2 + 36x + 9) = 0 \iff x = 1$. Lập bảng xét dấu suy ra $F(x) \ge F(1) = 0$. Cộng (3) cho $a, b, c$ thu được đpcm. Đẳng thức xảy ra $\iff a = b = c = 1$.

*Nhận xét:* Có thể dùng $a^3 + b^3 + c^3 \ge 3$ với $g(x) = x^3$ để có lời giải sơ cấp hơn.

### Bài toán 4
Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 3$. Chứng minh $(a^2 + a + 1)(b^2 + b + 1)(c^2 + c + 1) \le 27$.

**Lời giải.** Lấy lôgarit hai vế, cần chứng minh $\sum \ln(a^2 + a + 1) \le \ln 27$. Chứng minh BĐT phụ:
$$\ln(x^2 + x + 1) \le \ln 3 - 1 + x, \quad \forall x \in [0; 3]. \qquad (4)$$
Xét $F(x) = \ln(x^2 + x + 1) - \ln 3 + 1 - x$, có $F'(x) = \dfrac{2x + 1}{x^2 + x + 1} - 1 = \dfrac{-x^2 + x}{x^2 + x + 1}$. Bảng biến thiên trên $[0; 3]$ cho $F(x) \le F(1) = 0$. Cộng (4) cho $a, b, c$ suy ra đpcm. Đẳng thức khi $a = b = c = 1$.

### Bài toán 5
Cho $a, b, c \ge 0$ thỏa mãn $5(ab + bc + ca) = 3(a + b + c) + 6$. Tìm GTNN của $S = ab^2(b + 1) + bc^2(c + 1) + ca^2(a + 1)$.

**Lời giải.** Xét $F(x) = x^3 + x^2 - 5x + 3$ ($x \ge 0$) có $F'(x) = 3x^2 + 2x - 5 \Rightarrow F(x) \ge F(1) = 0$, hay $x^3 + x^2 \ge 5x - 3$ (5).

Nhân hai vế của (5) với $c \ge 0$ tại $x = a$ được $ca^2(a + 1) \ge 5ac - 3c$. Tương tự cho hai số hạng còn lại rồi cộng vế theo vế:
$$S \ge 5(ab + bc + ca) - 3(a + b + c) = 6.$$
Vậy $\min S = 6 \iff a = b = c = 1$.

### Bài toán 6
Cho $a, b, c > 0$. Tìm GTNN của $S = \dfrac{a}{b + 2c} + \dfrac{b}{c + 2a} + \dfrac{c}{a + 2b}$.

**Lời giải.** Chuẩn hóa $a + b + c = 1$, viết lại $S = \dfrac{a}{1 + c - a} + \dfrac{b}{1 + a - b} + \dfrac{c}{1 + b - c}$. Ta chứng minh:
$$\frac{a}{1 + x - a} \ge a - a(x - a), \quad \forall a, x \in (0; 1). \qquad (6)$$
Xét $F(x) = \dfrac{a}{1 + x - a} - a + a(x - a)$ có $F'(x) = -\dfrac{a}{(1 + x - a)^2} + a = \dfrac{a(x - a)(x - a + 2)}{(1 + x - a)^2}$. Từ bảng biến thiên suy ra $F(x) \ge F(a) = 0$. Áp dụng (6) cho $(a, c)$, $(b, a)$, $(c, b)$ rồi cộng lại:
$$S \ge a + b + c + a^2 + b^2 + c^2 - (ab + bc + ca) \ge 1.$$
Vậy $\min S = 1 \iff a = b = c$. *(Cũng có thể dùng BĐT Cauchy–Schwarz).*

### Bài toán 7
Cho $a, b, c > 0$ có $a + b + c = 9$. Chứng minh:
$$\frac{a^3 + b^3}{ab + 9} + \frac{b^3 + c^3}{bc + 9} + \frac{c^3 + a^3}{ca + 9} \ge 9.$$

**Lời giải.** Dùng $a^3 + b^3 \ge \dfrac{(a + b)^3}{4}$ và $ab \le \dfrac{(a + b)^2}{4}$, ta có:
$$\frac{a^3 + b^3}{ab + 9} \ge \frac{4(a^3 + b^3)}{(a + b)^2 + 36} \ge \frac{(a + b)^3}{(a + b)^2 + 36}.$$
Chứng minh BĐT phụ $\dfrac{x^3}{x^2 + 36} \ge x - 3,\; \forall x \in (0; 18)$ (8), tương đương $(x - 6)^2 \ge 0$ (đúng). Thay $x = a + b,\; b + c,\; c + a$ rồi cộng lại:
$$\text{VT} \ge 2(a + b + c) - 9 = 9.$$
Đẳng thức xảy ra $\iff a = b = c = 3$.

### Bài toán 8
Cho $a, b, c \ge 0$ có tối đa một số bằng $0$. Chứng minh:
$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} \ge 2.$$

**Lời giải.** Điểm rơi ở biên $a = 0,\; b = c$ và các hoán vị. Chuẩn hóa $a + b + c = 2$, cần chứng minh $\sum \sqrt{\dfrac{a}{2 - a}} \ge 2$.
Chứng minh BĐT phụ $\sqrt{\dfrac{x}{2 - x}} \ge x,\; \forall x \in [0; 2)$ (9), tương đương $\dfrac{x(x - 1)^2}{2 - x} \ge 0$ (đúng; đẳng thức khi $x = 0$ hoặc $x = 1$). Cộng (9) cho $a, b, c$ thu được đpcm. Đẳng thức xảy ra $\iff a = 0,\; b = c = 1$ và các hoán vị.

## Bài tập tự luyện

1. Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{(b + c)^2} + \dfrac{b}{(c + a)^2} + \dfrac{c}{(a + b)^2} \ge \dfrac{9}{4(a + b + c)}$.
2. Cho $x, y, z \ge 0$ thỏa mãn $x^2 + y^2 + z^2 = 1$. Chứng minh $\dfrac{x}{1 - yz} + \dfrac{y}{1 - zx} + \dfrac{z}{1 - xy} \le \dfrac{3\sqrt{3}}{2}$.
3. Cho $a, b, c > 0$. Chứng minh $\dfrac{a^3}{a^2 + ab + 2b^2} + \dfrac{b^3}{b^2 + bc + 2c^2} + \dfrac{c^3}{c^2 + ca + 2a^2} \ge \dfrac{a + b + c}{4}$.
4. Cho $a, b, c > 0$ thỏa mãn $3(a + b + c) + 6abc \ge 12 + ab + bc + ca$. Tìm GTNN của $S = a^3 + b^3 + c^3 + abc(a + b + c)$.
5. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm GTNN của $S = \dfrac{a^3 + b^3}{a + 2b} + \dfrac{b^3 + c^3}{b + 2c} + \dfrac{c^3 + a^3}{c + 2a}$.
6. Cho $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $S = \dfrac{1}{a^3 + 2} + \dfrac{1}{b^3 + 2} + \dfrac{1}{c^3 + 2} \ge \dfrac{4}{3}$.
7. Cho $x, y, z \ge 0$ thỏa mãn $x + y + z = 1$. Tìm GTNN của $P = \sqrt{\dfrac{1 - x}{1 + x}} + \sqrt{\dfrac{1 - y}{1 + y}} + \sqrt{\dfrac{1 - z}{1 + z}}$.
