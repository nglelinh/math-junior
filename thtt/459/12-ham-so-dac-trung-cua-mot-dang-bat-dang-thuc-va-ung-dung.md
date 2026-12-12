---
layout: thtt_article
title: "Hàm số đặc trưng của một dạng bất đẳng thức và ứng dụng"
slug: "12-ham-so-dac-trung-cua-mot-dang-bat-dang-thuc-va-ung-dung"
section: "Diễn đàn phương pháp giải toán"
author: "Đặng Thanh Hải"
issue: 459
month: "09"
year: 2015
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/459/12-ham-so-dac-trung-cua-mot-dang-bat-dang-thuc-va-ung-dung/
---

*ĐẶNG THANH HẢI (GV THPT Triệu Quang Phục, Yên Mỹ, Hưng Yên)*

Trong quá trình giải toán về bất đẳng thức (BĐT), ta thường gặp lớp bài toán: *Cho các số thực $a_1, a_2, \dots, a_n \in D$ thỏa mãn $g(a_1) + g(a_2) + \dots + g(a_n) \ge (\le)\, n \cdot g(\alpha)$ với $\alpha \in D$. Chứng minh rằng:*

$$f(a_1) + f(a_2) + \dots + f(a_n) \ge (\le)\, n \cdot f(\alpha).$$

Bên cạnh các phương pháp quen thuộc như phương pháp tiếp tuyến, hệ phương trình đặc trưng hay nghiệm bội, bài viết trình bày **phương pháp dùng hàm số đặc trưng** phân theo $3$ dạng:
1. Dạng bài toán thể hiện sẵn các hàm $f(t)$ và $g(t)$.
2. Dạng BĐT phải biến đổi để xuất hiện hàm $f(t)$ và $g(t)$.
3. Dạng toán với BĐT thuần nhất đồng bậc.

### Quy trình giải gồm 3 bước

- **Bước 1 (Xác định điểm rơi):** Dấu bằng thường đạt tại $a_1 = a_2 = \dots = a_n = \alpha$ (hoặc tại biên khi cực trị xảy ra ở biên).
- **Bước 2 (Khảo sát hàm số đặc trưng):** Xét hàm $h(t) = f(t) - m g(t)$ trên $D$, chọn hằng số $m = \dfrac{f'(\alpha)}{g'(\alpha)}$ để $h'(\alpha) = 0$ nhằm đánh giá $f(t)$ thông qua $g(t)$.
- **Bước 3 (Khảo sát biến thiên):** Lập bảng biến thiên của $h(t)$ trên $D$ để suy ra bất đẳng thức cần chứng minh.

## 1. Dạng bài toán thể hiện sẵn các hàm $f(t)$ và $g(t)$

### Bài toán 1.1 (MO Hong Kong – 2005)

*Cho các số dương $a, b, c, d$ có tổng bằng $1$. Chứng minh:*

$$6(a^3 + b^3 + c^3 + d^3) \ge (a^2 + b^2 + c^2 + d^2) + \frac{1}{8}.$$

**Phân tích.** Dấu bằng xảy ra tại $a = b = c = d = \dfrac{1}{4}$. Chọn $f(x) = 6x^3 - x^2$, $g(x) = x$, $\alpha = \dfrac{1}{4}$. Ta có $f'\left(\dfrac{1}{4}\right) = \dfrac{5}{8}$, $g'\left(\dfrac{1}{4}\right) = 1 \Rightarrow m = \dfrac{5}{8}$.

**Lời giải.** Xét hàm $h(t) = 6t^3 - t^2 - \dfrac{5}{8}t$ trên $(0; 1)$.

Ta có $h'(t) = 18t^2 - 2t - \dfrac{5}{8} = 0 \Leftrightarrow t = -\dfrac{5}{36}$ (loại) hoặc $t = \dfrac{1}{4}$.

| $t$ | $0$ | | $\dfrac{1}{4}$ | | $1$ |
|---|---|---|---|---|---|
| $h'(t)$ | | $-$ | $0$ | $+$ | |
| $h(t)$ | | $\searrow$ | $-\dfrac{1}{8}$ | $\nearrow$ | |

Từ bảng biến thiên, $h(t) \ge -\dfrac{1}{8},\; \forall t \in (0; 1)$, tức là $6t^3 \ge t^2 + \dfrac{5}{8}t - \dfrac{1}{8}$. Thay $t$ lần lượt bởi $a, b, c, d$ rồi cộng vế theo vế:

$$6(a^3 + b^3 + c^3 + d^3) \ge (a^2 + b^2 + c^2 + d^2) + \frac{5}{8}(a + b + c + d) - \frac{4}{8} = (a^2 + b^2 + c^2 + d^2) + \frac{1}{8}. \quad \blacksquare$$

### Bài toán 1.2 (ĐH Khối A – 2003)

*Cho $x, y, z > 0$ thỏa mãn $x + y + z \le 1$. Chứng minh:*

$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}. \tag{1}$$

**Phân tích.** Dấu bằng tại $x = y = z = \dfrac{1}{3}$. Với $g(t) = t$, $f(t) = \sqrt{t^2 + \dfrac{1}{t^2}}$, ta có $f'\left(\dfrac{1}{3}\right) = -\dfrac{40\sqrt{82}}{41}$, $g'\left(\dfrac{1}{3}\right) = 1 \Rightarrow m = -\dfrac{40\sqrt{82}}{41}$.

**Lời giải.** Xét $h(t) = \sqrt{t^2 + \dfrac{1}{t^2}} + \dfrac{40\sqrt{82}}{41}t$ trên $(0; 1)$.

Đạo hàm $h'(t) = \dfrac{t^4 - 1}{t^2\sqrt{t^4 + 1}} + \dfrac{40\sqrt{82}}{41} = 0 \Leftrightarrow t = \dfrac{1}{3} \in (0; 1)$.

| $t$ | $0$ | | $\dfrac{1}{3}$ | | $1$ |
|---|---|---|---|---|---|
| $h'(t)$ | | $-$ | $0$ | $+$ | |
| $h(t)$ | | $\searrow$ | $\dfrac{27\sqrt{82}}{41}$ | $\nearrow$ | |

Suy ra $h(t) \ge \dfrac{27\sqrt{82}}{41},\; \forall t \in (0; 1)$, hay $\sqrt{t^2 + \dfrac{1}{t^2}} \ge -\dfrac{40\sqrt{82}}{41}t + \dfrac{27\sqrt{82}}{41}$. Cộng theo $x, y, z$:

$$\text{VT}(1) \ge -\frac{40\sqrt{82}}{41}(x + y + z) + \frac{81\sqrt{82}}{41} \ge \sqrt{82}. \quad \blacksquare$$

### Bài toán 1.3

*Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm giá trị nhỏ nhất của $P = \sqrt{3 + a} + \sqrt{3 + b} + \sqrt{3 + c} - (a + b + c)$.*

**Phân tích.** Dấu bằng tại $a = b = c = 1$. Chọn $g(t) = t^2$, $f(t) = \sqrt{3 + t} - t$, có $m = \dfrac{f'(1)}{g'(1)} = -\dfrac{3}{8}$.

**Lời giải.** Xét $h(t) = \sqrt{3 + t} - t + \dfrac{3}{8}t^2$ trên $(0; 3)$. Ta có $h'(t) = \dfrac{1}{2\sqrt{3 + t}} + \dfrac{3}{4}t - 1 = 0 \Leftrightarrow t = 1$.

| $t$ | $0$ | | $1$ | | $3$ |
|---|---|---|---|---|---|
| $h'(t)$ | | $-$ | $0$ | $+$ | |
| $h(t)$ | | $\searrow$ | $\dfrac{11}{8}$ | $\nearrow$ | |

Do đó $h(t) \ge \dfrac{11}{8},\; \forall t \in (0; 3)$, suy ra $P \ge 3 \cdot \dfrac{11}{8} - \dfrac{3}{8}(a^2 + b^2 + c^2) = 3$. Vậy $\min P = 3$ tại $a = b = c = 1$. $\blacksquare$

### Bài toán 1.4

*Với $x, y, z > 0$ thỏa mãn $x + y + z \le 12$, tìm GTLN của $P = \dfrac{1}{8 - \sqrt{x}} + \dfrac{1}{8 - \sqrt{y}} + \dfrac{1}{8 - \sqrt{z}}$.*

**Hướng dẫn.** Xét $h(t) = \dfrac{1}{8 - \sqrt{t}} - \dfrac{1}{144}t$ trên $(0; 12)$. Lập bảng biến thiên suy ra $h(t) \le \dfrac{5}{36}$. Khi đó

$$P \le \frac{1}{144}(x + y + z) + \frac{3 \cdot 5}{36} \le \frac{1}{12} + \frac{15}{36} = \frac{1}{2}.$$

Vậy $\max P = \dfrac{1}{2}$, dấu bằng khi $x = y = z = 4$. $\blacksquare$

**Bài tập cùng dạng:**
1. Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$. Chứng minh $\dfrac{2a + 1}{\sqrt{3a + 1}} + \dfrac{2b + 1}{\sqrt{3b + 1}} + \dfrac{2c + 1}{\sqrt{3c + 1}} \ge \dfrac{9}{2}$.
2. *(Học viện BCVT – 2001)* Chứng minh rằng với mọi $a, b, c$ thỏa mãn $a + b + c = 1$ thì $\dfrac{1}{3^a} + \dfrac{1}{3^b} + \dfrac{1}{3^c} \ge 3\left(\dfrac{a}{3^a} + \dfrac{b}{3^b} + \dfrac{c}{3^c}\right)$.
3. *(MO Rumania – 2005)* Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge a^2 + b^2 + c^2$.
4. Cho $a, b, c > 0$ có tích bằng $1$. Chứng minh $\dfrac{1}{a^2 - a + 1} + \dfrac{1}{b^2 - b + 1} + \dfrac{1}{c^2 - c + 1} \ge 1$.

## 2. Dạng bài toán phải biến đổi để xuất hiện hàm $f(t)$ và $g(t)$

### Bài toán 2.1

*Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh:*

$$\frac{a}{\sqrt{1 + a}} + \frac{b}{\sqrt{1 + b}} + \frac{c}{\sqrt{1 + c}} \ge \frac{3\sqrt{2}}{2}.$$

**Lời giải.** Lấy logarit tự nhiên hai vế của $abc = 1$, đặt $x = \ln a,\; y = \ln b,\; z = \ln c$ ta có $x, y, z \in \mathbb{R}$ và $x + y + z = 0$. BĐT trở thành:

$$\frac{e^x}{\sqrt{1 + e^x}} + \frac{e^y}{\sqrt{1 + e^y}} + \frac{e^z}{\sqrt{1 + e^z}} \ge \frac{3\sqrt{2}}{2}.$$

Xét hàm $h(t) = \dfrac{e^t}{\sqrt{1 + e^t}} - \dfrac{3\sqrt{2}}{8}t$ trên $\mathbb{R}$. Đạo hàm $h'(t) = \dfrac{e^{2t} + 2e^t}{2\sqrt{(1 + e^t)^3}} - \dfrac{3\sqrt{2}}{8} = 0 \Leftrightarrow t = 0$.

| $t$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h'(t)$ | | $-$ | $0$ | $+$ | |
| $h(t)$ | | $\searrow$ | $\dfrac{\sqrt{2}}{2}$ | $\nearrow$ | |

Từ bảng biến thiên, $\dfrac{e^t}{\sqrt{1 + e^t}} \ge \dfrac{3\sqrt{2}}{8}t + \dfrac{\sqrt{2}}{2},\; \forall t \in \mathbb{R}$. Thay $t = x, y, z$ và cộng vế theo vế thu được điều phải chứng minh. Dấu bằng tại $a = b = c = 1$. $\blacksquare$

### Bài toán 2.2

*Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh:*

$$\frac{a}{1 + bc} + \frac{b}{1 + ca} + \frac{c}{1 + ab} \ge \frac{9}{10}. \tag{1}$$

**Phân tích.** Dùng $xy \le \dfrac{(x + y)^2}{4}$, ta có:

$$\text{VT}(1) \ge \frac{a}{1 + \dfrac{(b + c)^2}{4}} + \frac{b}{1 + \dfrac{(c + a)^2}{4}} + \frac{c}{1 + \dfrac{(a + b)^2}{4}} = \frac{4a}{a^2 - 2a + 5} + \frac{4b}{b^2 - 2b + 5} + \frac{4c}{c^2 - 2c + 5}.$$

Bài toán quy về chứng minh $\sum \dfrac{4a}{a^2 - 2a + 5} \ge \dfrac{9}{10}$ với $a + b + c = 1$, giải trực tiếp bằng phương pháp hàm đặc trưng ở mục 1. $\blacksquare$

**Bài tập cùng dạng:**
1. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $\dfrac{a}{b^2 + c^2} + \dfrac{b}{c^2 + a^2} + \dfrac{c}{a^2 + b^2} \ge \dfrac{3\sqrt{3}}{2}$.
2. Cho $a, b, c > 0$ thỏa mãn $a + b + c = 9$. Tìm GTNN của $P = \dfrac{a^3 + b^3}{ab + 9} + \dfrac{b^3 + c^3}{bc + 9} + \dfrac{c^3 + a^3}{ca + 9}$.
3. Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{(b + c)^2} + \dfrac{b}{(c + a)^2} + \dfrac{c}{(a + b)^2} \ge \dfrac{9}{4(a + b + c)}$.
4. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh $\dfrac{1}{4 - ab} + \dfrac{1}{4 - bc} + \dfrac{1}{4 - ca} \le 1$.

## 3. Dạng toán với BĐT thuần nhất đồng bậc

### Bài toán 3.1 (MO USA – 2003)

*Cho các số dương $a, b, c$. Chứng minh:*

$$\frac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \frac{(2b + a + c)^2}{2b^2 + (a + c)^2} + \frac{(2c + b + a)^2}{2c^2 + (b + a)^2} \le 8. \tag{1}$$

**Phân tích.** Do BĐT thuần nhất bậc $0$, chuẩn hóa $a + b + c = 1$ ($a, b, c \in (0; 1)$). Khi đó (1) trở thành:

$$\sum \frac{(a + 1)^2}{3a^2 - 2a + 1} \le 8 \Leftrightarrow \sum \frac{4a + 1}{3a^2 - 2a + 1} \le \frac{21}{2}. \tag{2}$$

Đặt $f(t) = \dfrac{4t + 1}{3t^2 - 2t + 1}$, $g(t) = t$, $\alpha = \dfrac{1}{3}$ cho $m = f'\left(\dfrac{1}{3}\right) = 6$.

**Lời giải.** Xét $h(t) = \dfrac{4t + 1}{3t^2 - 2t + 1} - 6t$ trên $(0; 1)$.

Ta có $h'(t) = \dfrac{-12t^2 - 6t + 6}{(3t^2 - 2t + 1)^2} - 6 = 0 \Leftrightarrow 3t^4 - 4t^3 + 4t^2 - t = 0 \Leftrightarrow t = \dfrac{1}{3} \in (0; 1)$.

| $t$ | $0$ | | $\dfrac{1}{3}$ | | $1$ |
|---|---|---|---|---|---|
| $h'(t)$ | | $+$ | $0$ | $-$ | |
| $h(t)$ | | $\nearrow$ | $\dfrac{3}{2}$ | $\searrow$ | |

Do đó $h(t) \le \dfrac{3}{2},\; \forall t \in (0; 1)$, suy ra $\dfrac{4t + 1}{3t^2 - 2t + 1} \le 6t + \dfrac{3}{2}$. Cộng theo $a, b, c$ thu được $\text{VT}(2) \le 6(a + b + c) + \dfrac{9}{2} = \dfrac{21}{2}$. $\blacksquare$

### Bài toán 3.2 (MO Japan – 1997)

*Cho các số dương $a, b, c$. Chứng minh:*

$$\frac{(-a + b + c)^2}{a^2 + (b + c)^2} + \frac{(-b + a + c)^2}{b^2 + (a + c)^2} + \frac{(-c + b + a)^2}{c^2 + (b + a)^2} \ge \frac{3}{5}.$$

**Phân tích.** Chuẩn hóa $a + b + c = 1$ ($a, b, c \in (0; 1)$), BĐT tương đương $\sum \dfrac{1}{2a^2 - 2a + 1} \le \dfrac{27}{5}$. Với $f(t) = \dfrac{1}{2t^2 - 2t + 1}$, $g(t) = t$, $\alpha = \dfrac{1}{3}$, ta có $f'\left(\dfrac{1}{3}\right) = \dfrac{54}{25}$. Khảo sát $h(t) = \dfrac{1}{2t^2 - 2t + 1} - \dfrac{54}{25}t$ trên $(0; 1)$ được $h(t) \le \dfrac{27}{25}$, suy ra $f(a) + f(b) + f(c) \le \dfrac{54}{25}(a + b + c) + \dfrac{81}{25} = \dfrac{27}{5}$.

### Bài toán 3.3

*Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{(c + b)^2} + \dfrac{b}{(a + c)^2} + \dfrac{c}{(a + b)^2} \ge \dfrac{9}{4(a + b + c)}$.*

**Phân tích.** Chuẩn hóa $a + b + c = 1$, BĐT trở thành $\sum \dfrac{a}{(1 - a)^2} \ge \dfrac{9}{4}$. Với $f(t) = \dfrac{t}{(1 - t)^2}$, $g(t) = t$, $\alpha = \dfrac{1}{3}$, có $m = f'\left(\dfrac{1}{3}\right) = \dfrac{9}{2}$. Khảo sát $h(t) = \dfrac{t}{(1 - t)^2} - \dfrac{9}{2}t$ trên $(0; 1)$ được $h(t) \ge -\dfrac{3}{4}$, suy ra điều phải chứng minh.

**Bài tập cùng dạng:**
1. Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{b^2 + c^2} + \dfrac{b}{c^2 + a^2} + \dfrac{c}{a^2 + b^2} \ge \dfrac{1}{2}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$.
2. Cho $a, b, c > 0$. Chứng minh $\dfrac{ab}{b + c} + \dfrac{bc}{c + a} + \dfrac{ca}{a + b} \ge \dfrac{a + b + c}{2}$.
3. Cho $a, b, c > 0$. Chứng minh $\dfrac{a^4}{b^3 + c^3} + \dfrac{b^4}{c^3 + a^3} + \dfrac{c^4}{a^3 + b^3} \ge \dfrac{a + b + c}{2}$.
