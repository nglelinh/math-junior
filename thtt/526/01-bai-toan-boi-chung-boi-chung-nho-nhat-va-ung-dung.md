---
layout: thtt_article
title: "Bài toán bội chung, bội chung nhỏ nhất và ứng dụng"
slug: "01-bai-toan-boi-chung-boi-chung-nho-nhat-va-ung-dung"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Q. Hồng Bàng, Hải Phòng)"
issue: 526
month: 4
year: 2021
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/526/01-bai-toan-boi-chung-boi-chung-nho-nhat-va-ung-dung/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bài toán bội chung (BC), bội chung nhỏ nhất (BCNN) của các số tự nhiên được học sinh học ở lớp 6, nhưng được ứng dụng rất nhiều trong thực tế về quy luật các số tự nhiên. Để bắt đầu chúng ta nhắc lại một vài kiến thức cơ bản:

1. Với $x, a, b, c \in \mathbb{N}^*$ thỏa mãn $x \mathrel{\vdots} a,\ x \mathrel{\vdots} b,\ x \mathrel{\vdots} c$ thì $x \mathrel{\vdots} \text{BCNN}(a, b, c)$, kí hiệu $\text{BCNN}(a, b)$ là $[a, b]$.
2. Với $a, b \in \mathbb{N}^*$ thì $a \cdot b = (a, b) \cdot [a, b]$, kí hiệu $\text{ƯCLN}(a, b)$ là $(a, b)$.
3. Với $a, b, m \in \mathbb{N}^*$ thì $[am, bm] = m \cdot [a, b]$.

## I. Vận dụng bội chung, bội chung nhỏ nhất để tìm các số

**Bài 1.1.** *Một số tự nhiên chia cho $4$ dư $3$, chia cho $17$ dư $9$, chia cho $19$ dư $13$. Hỏi số đó chia cho $1292$ dư bao nhiêu?*

**Lời giải.**
- *Cách 1 (Phương trình nghiệm nguyên):* Đặt $x = 4a + 3 = 17b + 9 = 19c + 13\ (a, b, c \in \mathbb{N}^*)$. Từ $4a + 3 = 17b + 9 \Rightarrow b = 4k - 2,\ a = 17k - 7$; từ $4a + 3 = 19c + 13 \Rightarrow c = 4t - 2,\ a = 19t - 7$. Do đó $17k = 19t \Rightarrow k = 19n$, suy ra $x = 68k - 25 = 1292n - 25 = 1292(n - 1) + 1267$. Vậy $x$ chia cho $1292$ dư $1267$.
- *Cách 2 (Dùng BCNN):* Ta có $x + 25 = (x - 3) + 28 \mathrel{\vdots} 4$, $x + 25 = (x - 9) + 34 \mathrel{\vdots} 17$, $x + 25 = (x - 13) + 38 \mathrel{\vdots} 19$. Do đó $x + 25 \mathrel{\vdots} \text{BCNN}(4, 17, 19) = 1292 \Rightarrow x = 1292(k - 1) + 1267$. Vậy số dư là $1267$.
- *Cách 3:* Nhân các phương trình với $323, 76, 68$ rồi tổ hợp $76x \cdot 15 - 68x \cdot 12 - 323x = 1292k - 1317 \Rightarrow x = 1292(k - 2) + 1267$.

**Bài 1.2.**
a) *Tìm số tự nhiên lớn nhất có ba chữ số chia cho $3$ dư $1$, chia cho $4$ dư $2$, chia cho $6$ dư $4$, chia cho $7$ dư $5$, chia cho $8$ dư $6$.*
b) *Tìm số tự nhiên khác $0$ nhỏ nhất, lớn nhất có $4$ chữ số chia cho $30$ dư $17$, chia cho $40$ dư $27$, chia cho $50$ dư $37$.*

**Lời giải.**
a) $x + 2 \mathrel{\vdots} \text{BCNN}(3, 4, 6, 7, 8) = 168 \Rightarrow x = 168k - 2$. Với $100 \le x < 1000 \Rightarrow k \in \{1; 2; 3; 4; 5\}$. Chọn $k = 5$ được $x = 838$.
b) $x + 13 \mathrel{\vdots} \text{BCNN}(30, 40, 50) = 600 \Rightarrow x = 600k - 13$. Với $1000 \le x < 10000 \Rightarrow k \in \{2; \dots; 16\}$. Nhỏ nhất ứng với $k = 2$: $x = 1187$; lớn nhất ứng với $k = 16$: $x = 9587$.

**Bài 1.3.**
a) *Tìm số tự nhiên nhỏ nhất, lớn nhất trong khoảng từ $1000$ đến $2000$ chia hết cho $3$, chia cho $5$ dư $1$, chia cho $7$ dư $5$.*
b) *Tìm số tự nhiên nhỏ nhất, lớn nhất có $4$ chữ số chia cho $30, 36, 40$ có số dư thứ tự là $7, 13, 17$.*

**Lời giải.**
a) $x + 9 \mathrel{\vdots} \text{BCNN}(3, 5, 7) = 105 \Rightarrow x = 105k - 9$. Với $1000 < x < 2000 \Rightarrow k \in \{10; \dots; 19\}$. Nhỏ nhất là $1041$ ($k = 10$), lớn nhất là $1986$ ($k = 19$).
b) $x + 23 \mathrel{\vdots} \text{BCNN}(30, 36, 40) = 360 \Rightarrow x = 360k - 23$. Với $1000 \le x < 10000 \Rightarrow k \in \{3; \dots; 27\}$. Nhỏ nhất là $1057$ ($k = 3$), lớn nhất là $9697$ ($k = 27$).

**Bài 1.4.** *Tìm số tự nhiên nhỏ nhất, lớn nhất có $3$ chữ số chia cho $3, 5, 7$ dư thứ tự là $2, 3, 4$.*

**Lời giải.** Ta có $2x - 1 \mathrel{\vdots} \text{BCNN}(3, 5, 7) = 105 \Rightarrow 2x = 105k + 1$ ($k$ lẻ), hoặc $x + 52 \mathrel{\vdots} 105 \Rightarrow x = 105m - 52\ (m \in \{2; \dots; 10\})$. Nhỏ nhất là $158$, lớn nhất là $998$.

**Bài 1.5.** *Tìm $4$ số tự nhiên liên tiếp $x, x + 1, x + 2, x + 3$ trong khoảng từ $8000$ đến $10000$ thỏa mãn $x \mathrel{\vdots} 5,\ x + 1 \mathrel{\vdots} 7,\ x + 2 \mathrel{\vdots} 9,\ x + 3 \mathrel{\vdots} 11$.*

**Lời giải.** Ta thấy $2x - 5$ chia hết cho $5, 7, 9, 11$ nên $2x - 5 \mathrel{\vdots} \text{BCNN}(5, 7, 9, 11) = 3465 \Rightarrow 2x = 3465k + 5$ ($k$ lẻ). Với $16000 < 2x < 20000 \Rightarrow k = 5 \Rightarrow x = 8665$. Bốn số cần tìm là $8665; 8666; 8667; 8668$.

**Bài 1.6.** *Tìm số tự nhiên nhỏ nhất có $4$ chữ số đầu tiên là $2003$ và đồng thời chia hết cho $18; 24; 42$.*

**Lời giải.** $x \mathrel{\vdots} \text{BCNN}(18, 24, 42) = 504$. Thử với 5 chữ số ($\overline{2003a}$) và 6 chữ số ($\overline{2003ab}$) đều không tồn tại. Với 7 chữ số $x = \overline{2003abc} = 3974 \cdot 504 + 104 + \overline{abc} \mathrel{\vdots} 504 \Rightarrow 104 + \overline{abc} \in \{504; 1008\} \Rightarrow \overline{abc} \in \{400; 904\}$. Số nhỏ nhất là $2003400$.

**Bài 1.7.** *Tìm số tự nhiên nhỏ nhất chia hết cho $41$ và chia cho $8, 10, 15, 20$ dư thứ tự là $5, 7, 12, 17$.*

**Lời giải.** $x + 3 \mathrel{\vdots} \text{BCNN}(8, 10, 15, 20) = 120 \Rightarrow x = 120k - 3$. Vì $x \mathrel{\vdots} 41 \Rightarrow 120k - 3 = 41t \Rightarrow k + 1 \mathrel{\vdots} 41 \Rightarrow k = 41m - 1$. Chọn $m = 1$ được $k = 40 \Rightarrow x = 4797$.

**Bài 1.8.** *Cho $A = \{1; 4; 7; \dots; 2023\},\ B = \{1; 5; 9; \dots; 2021\},\ C = \{1; 6; 11; \dots; 2021\}$. Tìm tập $X = A \cap B \cap C$ và tính tổng các phần tử của $X$.*

**Lời giải.** $x \in X \Leftrightarrow x - 1 \mathrel{\vdots} \text{BCNN}(3, 4, 5) = 60$ và $1 \le x \le 2021 \Rightarrow x = 60k + 1$ với $0 \le k \le 33$. Vậy $X = \{1; 61; 121; \dots; 1981\}$ gồm $34$ phần tử, có tổng bằng $\dfrac{(1981 + 1)\cdot 34}{2} = 33694$.

## II. Quan hệ giữa bội chung nhỏ nhất và ước chung lớn nhất

**Bài 2.1.**
a) *Tìm $\text{BCNN}(n, n + 1, n + 2)$ với $n \in \mathbb{N}^*$.*
b) *Tìm $\text{BCNN}(2020, 2021, 2022)$ và $\text{BCNN}(2021, 2022, 2023)$.*

**Lời giải.**
a) Do $(n, n + 1) = 1$ nên $[n, n + 1, n + 2] = [n(n + 1), n + 2] = \dfrac{n(n + 1)(n + 2)}{(n(n + 1), n + 2)}$. Gọi $d = (n(n + 1), n + 2)$, ta có $d \mid (n^2 + 2n) - (n^2 + n) = n \Rightarrow d \mid 2 \Rightarrow d \in \{1; 2\}$.
- Nếu $n$ lẻ: $d = 1 \Rightarrow \text{BCNN} = n(n + 1)(n + 2)$.
- Nếu $n$ chẵn: $d = 2 \Rightarrow \text{BCNN} = \dfrac{n(n + 1)(n + 2)}{2}$.

b) $\text{BCNN}(2020, 2021, 2022) = \dfrac{2020 \cdot 2021 \cdot 2022}{2} = 4\,127\,326\,620$; $\text{BCNN}(2021, 2022, 2023) = 2021 \cdot 2022 \cdot 2023 = 8\,266\,912\,626$.

**Bài 2.2.** *Tìm $\text{BCNN}(A, B, C)$ với:*
a) $A = 11994;\ B = 153923;\ C = 129935$.
b) $A = 118932;\ B = 157993;\ C = 38743$.

**Lời giải.**
a) $A = 1999\cdot 2\cdot 3;\ B = 1999\cdot 7\cdot 11;\ C = 1999\cdot 5\cdot 13 \Rightarrow \text{BCNN}(A, B, C) = 1999\cdot 2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 = 60\,029\,970$.
b) $A = 2^2\cdot 3\cdot 11\cdot 17\cdot 53;\ B = 11\cdot 53\cdot 271;\ C = 53\cdot 17\cdot 43 \Rightarrow \text{BCNN}(A, B, C) = 138\,591\,459\,6$ (tức $1\,385\,914\,596$). *(Có thể tính qua ƯCLN và BCNN từng cặp $E = [A, B]$ rồi $[E, C]$.)*

**Bài 2.3.** *Cho $a = 123456789,\ b = 987654321$. Tìm số dư của phép chia $[a, b]$ cho $11$.*

**Lời giải.** Ta có $b = 8a + 9 \Rightarrow (a, b) = (a, 9) = 9$ (vì $a \mathrel{\vdots} 9$). Do đó $[a, b] = \dfrac{a}{9}\cdot b = 13717421 \cdot b$.
Vì $13717421 \equiv 3 \pmod{11}$ và $b \equiv 5 \pmod{11}$ nên $[a, b] \equiv 3 \cdot 5 = 15 \equiv 4 \pmod{11}$. Vậy số dư là $4$.

**Bài 2.4.** *Tìm $2$ số tự nhiên $a, b$ biết:*
a) $ab = 51840$ và $[a, b] = 1440$.
b) $[a, b] + (a, b) = 22$.
c) $(a, b) = 10$ và $[a, b] = 600$.

**Lời giải.**
a) $(a, b) = \dfrac{51840}{1440} = 36$. Đặt $a = 36a', b = 36b'$ với $(a', b') = 1 \Rightarrow a'b' = 40$. Ta được $(a, b) \in \{(36; 1440), (180; 288)\}$ và các hoán vị.
b) Đặt $d = (a, b),\ a = da',\ b = db'$ với $(a', b') = 1 \Rightarrow d(a'b' + 1) = 22 \Rightarrow d \in \{1; 2; 11; 22\}$. Các cặp $(a, b)$ là $(1; 21), (3; 7), (2; 20), (4; 10), (11; 11)$ và các hoán vị.
c) Đặt $a = 10a', b = 10b'$ với $(a', b') = 1 \Rightarrow a'b' = 60$. Các cặp $(a, b)$ là $(10; 600), (30; 200), (40; 150), (50; 120)$ và các hoán vị.

**Bài 2.5.** *Cho $a, b, c$ là các số nguyên tố lẻ khác nhau từng đôi một. Chứng minh: $\dfrac{1}{[a, b]} + \dfrac{1}{[b, c]} + \dfrac{1}{[c, a]} \le \dfrac{1}{7}$.*

**Lời giải.** Giả sử $3 \le a < b < c$. Do $[a, b] = ab \ge 3\cdot 5,\ [b, c] \ge 5\cdot 7,\ [c, a] \ge 7\cdot 3$, ta có:
$$\frac{1}{[a, b]} + \frac{1}{[b, c]} + \frac{1}{[c, a]} \le \frac{1}{15} + \frac{1}{35} + \frac{1}{21} = \frac{7 + 3 + 5}{105} = \frac{1}{7}.$$

**Bài 2.6.** *Viết số $72$ thành tổng hai số mà BCNN của chúng có giá trị lớn nhất.*

**Lời giải.** Với $b > a \ge 1$ thì $(a - 1)(b + 1) = ab - (b - a + 1) < ab$. Do đó trong các cặp tổng bằng $72$: $[36, 36] = 36$; $[35, 37] = 35 \cdot 37 = 1295$; với $a \le 34$ thì $[a, 72 - a] \le a(72 - a) < 35 \cdot 37$. Vậy $72 = 35 + 37$ cho BCNN lớn nhất bằng $1295$.

## III. Ứng dụng bội chung nhỏ nhất giải bài toán phân số

**Bài 3.1.** *Tìm số tự nhiên lớn nhất có ba chữ số bằng mỗi tổng $a + b, c + d, e + g$ với $\dfrac{a}{b} = \dfrac{35}{49},\ \dfrac{c}{d} = \dfrac{130}{143},\ \dfrac{e}{g} = \dfrac{7}{13}$.*

**Lời giải.** Rút gọn các phân số được $\dfrac{5}{7}, \dfrac{10}{11}, \dfrac{7}{13}$ nên số cần tìm chia hết cho $5 + 7 = 12$, $10 + 11 = 21$ và $7 + 13 = 20$. Do đó số đó chia hết cho $\text{BCNN}(12, 21, 20) = 420$. Số lớn nhất có 3 chữ số là $840$.

**Bài 3.2.** *Tìm ba phân số bằng $\dfrac{5}{8}, \dfrac{11}{20}, \dfrac{4}{15}$ sao cho hiệu của mẫu và tử của mỗi phân số đều bằng nhau và nhỏ nhất.*

**Lời giải.** Hiệu mẫu và tử là $x = 3k = 9t = 11n \Rightarrow x = \text{BCNN}(3, 9, 11) = 99 \Rightarrow k = 33, t = 11, n = 9$. Ba phân số là $\dfrac{165}{264}, \dfrac{121}{220}, \dfrac{36}{135}$.

**Bài 3.3.** *Tìm số tự nhiên $a \ne 0$ nhỏ nhất để khi nhân $a$ với $\dfrac{5}{12}, \dfrac{10}{21}, \dfrac{24}{90}$ đều được số tự nhiên.*

**Lời giải.** Sau khi rút gọn $\dfrac{24}{90} = \dfrac{4}{15}$, cần $a$ chia hết cho $12, 21, 15$. Vậy $a = \text{BCNN}(12, 21, 15) = 420$.

**Bài 3.4.** *Tìm phân số lớn nhất sao cho khi chia $\dfrac{28}{15}, \dfrac{21}{10}, \dfrac{49}{84}$ cho nó đều được thương là số tự nhiên.*

**Lời giải.** Rút gọn $\dfrac{49}{84} = \dfrac{7}{12}$. Gọi phân số tối giản là $\dfrac{x}{y}$. Cần $x \mid \text{ƯCLN}(28, 21, 7) = 7$ và $y \mathrel{\vdots} \text{BCNN}(15, 10, 12) = 60$. Phân số lớn nhất là $\dfrac{7}{60}$.

**Bài 3.5.** *Tìm các số tự nhiên nhỏ nhất $a, b, c, d \ne 0$ sao cho $\dfrac{a}{b} = \dfrac{3}{5},\ \dfrac{b}{c} = \dfrac{12}{21},\ \dfrac{c}{d} = \dfrac{6}{11}$.*

**Lời giải.** Từ $\dfrac{b}{c} = \dfrac{4}{7}$ đặt $b = 4n, c = 7n$. Do $b \mathrel{\vdots} 5$ và $c \mathrel{\vdots} 6$ nên $n \mathrel{\vdots} \text{BCNN}(5, 6) = 30$. Chọn $n = 30$ được $a = 72,\ b = 120,\ c = 210,\ d = 385$.

## IV. Ứng dụng bội chung nhỏ nhất giải bài toán thực tế

**Bài 4.1.** *Số học sinh của một trường từ $2400$ đến $2500$, xếp hàng $3$ dư $2$, hàng $5$ dư $1$, hàng $7$ dư $3$. Tính số học sinh.*

**Lời giải.** Ta có $n + 4 \mathrel{\vdots} \text{BCNN}(3, 5, 7) = 105 \Rightarrow n = 105k - 4$. Với $2400 < n < 2500 \Rightarrow k = 23 \Rightarrow n = 2411$ (học sinh).

**Bài 4.2.** *Tuổi người bố là $A$ ($10 < A < 100$) thỏa mãn: $A - 2 \mathrel{\vdots} 3,\ A - 3 \mathrel{\vdots} 2,\ A - 6 \mathrel{\vdots} 5,\ A + 7 \mathrel{\vdots} 8,\ A + 8 \mathrel{\vdots} 7,\ A - 5 \mathrel{\vdots} 4,\ A - 5 \mathrel{\vdots} 6$. Hỏi tuổi người bố?*

**Lời giải.** Suy ra $A + 1 \mathrel{\vdots} \text{BCNN}(3, 6, 7) = 42$ và $A - 1 \mathrel{\vdots} \text{BCNN}(2, 4, 5, 8) = 40$. Đối chiếu hai dãy $A \in \{41; 83; \dots\}$ và $A \in \{41; 81; \dots\}$ ta được $A = 41$ tuổi.

**Bài 4.3.** *Đến năm $1984$, tuổi của thầy giáo và năm sinh của ông có tỉ số giữa BCNN và ƯCLN là $63$. Tính năm sinh của thầy.*

**Lời giải.** Đặt năm sinh là $a$, tuổi là $b$ ($a + b = 1984,\ a > b$). Đặt $d = (a, b),\ a = da',\ b = db'$ với $(a', b') = 1 \Rightarrow a'b' = 63$ và $d(a' + b') = 1984$. Thử các cặp $(a', b') \in \{(9, 7), (21, 3), (63, 1)\}$, chỉ có $(63, 1)$ cho $d = 31,\ a = 1953,\ b = 31$ thỏa mãn. Vậy thầy giáo sinh năm $1953$.

**Bài 4.4.** *Bốn con tàu cập bến theo chu kỳ $15, 20, 12, 28$ ngày. Lần đầu cùng cập bến vào Chủ nhật. Hỏi ít nhất bao lâu cả bốn tàu lại cùng cập bến vào Chủ nhật?*

**Lời giải.** $x = \text{BCNN}(15, 20, 12, 28) = 420$ ngày (chia hết cho $7$ nên rơi đúng Chủ nhật).

**Bài 4.5.** *Ba ô tô đi và về mất $30, 40, 50$ phút, mỗi lần về bến nghỉ $10$ phút. Hỏi sau ít nhất bao lâu ba xe lại cùng rời bến?*

**Lời giải.** Chu kỳ của ba xe là $40, 50, 60$ phút. $x = \text{BCNN}(40, 50, 60) = 600$ phút $= 10$ giờ.

## Một số bài toán tương tự

1. a) Tìm số tự nhiên trong khoảng $1200$ đến $1500$ chia cho $4, 5, 6, 7$ đều dư $3$. b) Tìm tất cả các số tự nhiên từ $10000$ đến $15000$ chia cho $2015$ và $775$ đều dư $10$.
2. a) Tìm chữ số $x, y, z$ để $\overline{523xyz}$ chia hết cho $6, 7, 8, 9$. b) Tìm $x, y, z$ để $\overline{579xyz}$ chia hết cho $5, 7, 9$.
3. Cho $A = \overline{155*710*4*16}$ (12 chữ số). Chứng minh khi thay $(*)$ bởi các chữ số khác nhau từ $\{1; 2; 3\}$ thì $A$ luôn chia hết cho $396$.
4. Tìm hai số tự nhiên $a, b$ biết: a) $[a, b] - (a, b) = 18$; b) $(a, b) = 10$ và $[a, b] = 900$; c) $[a, b] + (a, b) = 19$.
5. Tìm số tự nhiên $N$ nhỏ nhất chia hết cho $7, 8$ mà các chữ số chỉ gồm $7$ và $8$ (có ít nhất một chữ số $7$ và một chữ số $8$).
6. Một số tự nhiên $N$ chia $3$ dư $1$, chia $4$ dư $2$, chia $5$ dư $3$, chia $6$ dư $4$ và chia hết cho $19$. Tìm số $N$ nhỏ nhất, lớn nhất có $4$ chữ số.
7. Viết số $83$ thành tổng hai số mà BCNN của chúng có giá trị lớn nhất.
8. Biến đổi ba phân số $\dfrac{15}{42}, \dfrac{49}{56}, \dfrac{36}{51}$ sao cho mẫu phân số thứ nhất bằng tử phân số thứ hai, mẫu phân số thứ hai bằng tử phân số thứ ba.
9. *Bài toán Hàn Tín điểm binh:* Nếu xếp hàng $3, 5, 7$ có số dư lần lượt là $a, b, c$ thì số quân bằng $70a + 21b + 15c \pm \text{bội } 105$. a) Tính số quân trong khoảng $2200\text{–}2400$ nếu dư lần lượt là $1, 2, 6$. b) Giải thích cách làm trên.
10. Trên đoạn đường dài $4{,}8\text{ km}$ có các cột điện cách nhau $40\text{ m}$, nay trồng lại cách nhau $60\text{ m}$ (cả hai đầu đường đều có cột). Hỏi có bao nhiêu cột không phải trồng lại?
