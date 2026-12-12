---
layout: thtt_article
title: "Phương pháp hệ số bất định giải bài toán bất đẳng thức, giá trị lớn nhất – giá trị nhỏ nhất của hàm số"
slug: 09-phuong-phap-he-so-bat-dinh-giai-bai-toan-bat-dang-thuc-gtln-gtnn
section: "Phương pháp giải toán"
author: "Trịnh Ba (GV THPT chuyên Hoàng Lê Kha, Tây Ninh)"
issue: 499
month: "01"
year: 2019
magazine_pages: "27–33, 39"
pages: [60, 61, 62, 63, 64, 65, 66, 44]
lang: vi
permalink: /thtt/499/09-phuong-phap-he-so-bat-dinh-giai-bai-toan-bat-dang-thuc-gtln-gtnn/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Phương pháp hệ số bất định rất hiệu quả khi chứng minh bất đẳng thức và tìm GTLN, GTNN — đặc biệt hữu ích với học sinh chưa học đạo hàm hay phương pháp tiếp tuyến, hàm lồi. Bài viết giới thiệu hai hướng tiếp cận chính:
1. Dùng hệ số bất định kết hợp dự đoán dấu đẳng thức, biến đổi tương đương và sơ đồ Hoocne để phân tích nhân tử, tìm bất đẳng thức phụ đánh giá biểu thức đại diện.
2. Thêm hệ số bất định khi áp dụng bất đẳng thức Cauchy, Schwarz để đảm bảo dấu "=" xảy ra đúng tại điểm cực trị.

### 1. Sử dụng hệ số bất định để tìm bất đẳng thức đúng

Nhắc lại sơ đồ Hoocne (Horner, 1786 – 1837) chia đa thức $f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ cho $(x - a)$: $b_n = a_n$, $b_{k-1} = a \cdot b_k + a_{k-1}$, thương $g(x) = \sum_{k=1}^n b_k x^{k-1}$, dư $r = b_0$.

**Thí dụ 1** *(HOMC 2015)*. *Cho $a, b, c, d \in \mathbb{R}$ thỏa mãn $a^2 + b^2 + c^2 + d^2 \le 12$. Tìm GTLN của*

$$M = 4(a^3 + b^3 + c^3 + d^3) - (a^4 + b^4 + c^4 + d^4).$$

**Lời giải.** Ta có $x^2(x-2)^2 \ge 0 \Leftrightarrow 4x^3 - x^4 \le 4x^2, \, \forall x \in \mathbb{R}$. Cộng theo bốn biến $a, b, c, d$ thu được

$$M \le 4(a^2 + b^2 + c^2 + d^2) \le 48.$$

Đẳng thức xảy ra khi $(a, b, c, d)$ là một hoán vị của $(2, 2, 2, 0)$. Vậy $\max M = 48$.

*Bình luận.* Tìm $k$ sao cho $4x^3 - x^4 \le kx^2 \Leftrightarrow x^2(x^2 - 4x + k) \ge 0, \, \forall x \in \mathbb{R}$. Để có dấu bằng tại $x \ne 0$ ta chọn $k = 4$.

**Thí dụ 2** *(HOMC 2014)*. *Cho $a_1, a_2, \dots, a_9 \ge -1$ và $a_1^3 + a_2^3 + \dots + a_9^3 = 0$. Tìm GTLN của $M = a_1 + a_2 + \dots + a_9$.*

**Lời giải.** Với mọi $a \ge -1$, ta có $(a+1)\left(a - \dfrac{1}{2}\right)^2 \ge 0 \Leftrightarrow 3a \le 4a^3 + 1$.

Cộng $9$ bất đẳng thức tương ứng cho $a_1, \dots, a_9$:

$$3M \le 4(a_1^3 + \dots + a_9^3) + 9 = 9 \Rightarrow M \le 3.$$

Đẳng thức xảy ra chẳng hạn khi $a_1 = -1$ và $a_2 = \dots = a_9 = \dfrac{1}{2}$. Vậy $\max M = 3$.

*Bình luận.* Tìm $m, n$ sao cho $a \le ma^3 + n \Leftrightarrow ma^3 - a + n \ge 0, \, \forall a \ge -1$. Dự đoán dấu bằng tại $a = -1$, dùng sơ đồ Hoocne phân tích $ma^3 - a + n = (a+1)(ma^2 - ma + m - 1)$ với dư $-m + n + 1 = 0$. Để $a^2 - a + \dfrac{m-1}{m}$ là bình phương đúng ta chọn $\dfrac{m-1}{m} = \dfrac{1}{4} \Rightarrow m = \dfrac{4}{3}, n = \dfrac{1}{3}$.

**Thí dụ 3.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$\frac{1}{2 - a} + \frac{1}{2 - b} + \frac{1}{2 - c} \ge 3.$$

**Phân tích và lời giải.** Tìm $m, n$ sao cho $\dfrac{1}{2-x} \ge mx^2 + n \Leftrightarrow mx^3 - 2mx^2 + nx - 2n + 1 \ge 0$ với $0 < x < 2$. Dấu bằng tại $x = 1$, dùng sơ đồ Hoocne chia hai lần cho $(x-1)$ thu được hệ $\begin{cases} -m - n + 1 = 0 \\ 1 - 2m = 0 \end{cases} \Leftrightarrow m = n = \dfrac{1}{2}$.

Ta chứng minh được $\dfrac{1}{2-x} \ge \dfrac{1}{2}x^2 + \dfrac{1}{2} \Leftrightarrow (x-1)^2 x \ge 0$ (đúng với mọi $0 < x < 2$). Áp dụng cho $a, b, c \in (0; \sqrt{3}]$ rồi cộng lại ta có đpcm.

**Thí dụ 4.** *Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x + y + z = 3$. Tìm GTNN của*

$$P = \sqrt{2 + x^4} + \sqrt{2 + y^4} + \sqrt{2 + z^4}.$$

**Phân tích và lời giải.** Tìm $m, n$ sao cho $\sqrt{2 + x^4} \ge mx + n, \, \forall x \in \mathbb{R}$. Bình phương hai vế khi $mx + n \ge 0$ được $x^4 - m^2 x^2 - 2mnx + 2 - n^2 \ge 0$. Dùng sơ đồ Hoocne để phân tích nhân tử $(x-1)^2$, giải hệ $\begin{cases} 3 - m^2 - n^2 - 2mn = 0 \\ 4 - 2m^2 - 2mn = 0 \end{cases}$ chọn $m = \dfrac{2}{\sqrt{3}}, n = \dfrac{1}{\sqrt{3}}$.

Thật vậy, $\sqrt{2+x^4} \ge \dfrac{2}{\sqrt{3}}x + \dfrac{1}{\sqrt{3}}$ hiển nhiên đúng nếu vế phải âm; khi vế phải không âm, bình phương hai vế tương đương $(x-1)^2\left(x^2 + 2x + \dfrac{5}{3}\right) \ge 0$ (luôn đúng). Cộng theo $x, y, z$ được $P \ge \dfrac{2}{\sqrt{3}}(x+y+z) + \dfrac{3}{\sqrt{3}} = 3\sqrt{3}$. Vậy $\min P = 3\sqrt{3}$ khi $x = y = z = 1$.

**Thí dụ 5.** *Chứng minh rằng với mọi $a, b, c \ge 0$ ta có*

$$\frac{(b+c+2a)^2}{(b+c)^2 + 2a^2} + \frac{(c+a+2b)^2}{(c+a)^2 + 2b^2} + \frac{(a+b+2c)^2}{(a+b)^2 + 2c^2} \le 8.$$

**Phân tích và lời giải.** Bất đẳng thức thuần nhất nên chuẩn hóa $a + b + c = 3$. Bất đẳng thức trở thành $\sum \dfrac{(3+a)^2}{3a^2 - 6a + 9} \le 8$. Dùng sơ đồ Hoocne tìm tiếp tuyến tại $x = 1$: $\dfrac{(3+x)^2}{3x^2 - 6x + 9} \le \dfrac{4}{3}x + \dfrac{4}{3}$ với $0 \le x \le 3$, tương đương $(x-1)^2(4x + 3) \ge 0$ (đúng). Cộng ba bất đẳng thức cho $a, b, c$ được $\text{VT} \le \dfrac{4}{3}(a+b+c) + 4 = 8$. Dấu bằng khi $a = b = c$.

**Thí dụ 6** *(Japan 1997 – Olympic 30/4 lớp 11 năm 2006)*. *Với $a, b, c > 0$, chứng minh*

$$\frac{a(b+c)}{a^2 + (b+c)^2} + \frac{b(c+a)}{b^2 + (c+a)^2} + \frac{c(a+b)}{c^2 + (a+b)^2} \le \frac{6}{5}.$$

**Phân tích và lời giải.** Chuẩn hóa $a + b + c = 3$, bất đẳng thức trở thành $\sum \dfrac{a(3-a)}{a^2 + (3-a)^2} \le \dfrac{6}{5}$. Dùng sơ đồ Hoocne tại $x = 1$ tìm được $m = \dfrac{9}{25}, n = \dfrac{1}{25}$. Thật vậy, với $0 < x < 3$:

$$\frac{x(3-x)}{x^2 + (3-x)^2} \le \frac{9}{25}x + \frac{1}{25} \Leftrightarrow (x-1)^2(2x + 1) \ge 0 \quad (\text{đúng}).$$

Cộng ba bất đẳng thức cho $a, b, c$ suy ra đpcm.

### 2. Sử dụng hệ số bất định trong việc áp dụng các bất đẳng thức thông dụng

**Thí dụ 7.** *Tìm giá trị nhỏ nhất của $A = 2x + \dfrac{1}{xy(x-y)}$ với $x > y > 0$.*

**Lời giải.** Nếu tách trực tiếp $x + (x-y) + y + \dfrac{1}{xy(x-y)} \ge 4$ thì dấu bằng không xảy ra. Ta tách với tham số $k \in (0; 2)$:

$$A = kx + (2-k)(x-y) + (2-k)y + \frac{1}{xy(x-y)}.$$

Điều kiện dấu bằng $kx = (2-k)(x-y) = (2-k)y = \dfrac{1}{xy(x-y)}$ cho $x = 2y$, $2k = 2 - k \Rightarrow k = \dfrac{2}{3}$, $x = \sqrt[4]{6}, y = \dfrac{\sqrt[4]{6}}{2}$. Áp dụng BĐT Cauchy cho bốn số dương:

$$A = \frac{2}{3}x + \frac{4}{3}(x-y) + \frac{4}{3}y + \frac{1}{xy(x-y)} \ge 4\sqrt[4]{\frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{3}} = \frac{8}{3}\sqrt[4]{6}.$$

Vậy $\min A = \dfrac{8}{3}\sqrt[4]{6}$ khi $x = \sqrt[4]{6}, \, y = \dfrac{\sqrt[4]{6}}{2}$.

**Bài toán 8** *(Olympic 30/4, 1996, lớp 10)*. *Chứng minh rằng với $0 \le x \le 1$ ta có $x\left(9\sqrt{1+x^2} + 13\sqrt{1-x^2}\right) \le 16$.*

**Phân tích và lời giải.** Đưa vào hai hệ số dương $m, n$ sao cho áp dụng Cauchy cho $\dfrac{9}{m}(mx)\sqrt{1+x^2}$ và $\dfrac{13}{n}(nx)\sqrt{1-x^2}$ triệt tiêu $x^2$, có dấu bằng đồng thời và vế phải bằng $16$:

$$\begin{cases} 9\left(m + \dfrac{1}{m}\right) + 13\left(n - \dfrac{1}{n}\right) = 0 \\ (m^2 - 1)x^2 = 1, \quad (n^2 + 1)x^2 = 1 \\ \dfrac{9}{2m} + \dfrac{13}{2n} = 16. \end{cases}$$

Giải hệ được $n = \dfrac{1}{2}, m = \dfrac{3}{2}, x = \dfrac{2\sqrt{5}}{5}$. Do đó:

$$9x\sqrt{1+x^2} + 13x\sqrt{1-x^2} = 6 \cdot \frac{3x}{2}\sqrt{1+x^2} + 26 \cdot \frac{x}{2}\sqrt{1-x^2} \le 3\left(\frac{9}{4}x^2 + 1 + x^2\right) + 13\left(\frac{x^2}{4} + 1 - x^2\right) = 16.$$

Dấu bằng xảy ra khi $x = \dfrac{2\sqrt{5}}{5}$.

**Thí dụ 9.** *Cho $x, y, z > 0$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \le 1$. Tìm GTLN của*

$$P = \frac{1}{\sqrt{2}x + y + z} + \frac{1}{x + \sqrt{2}y + z} + \frac{1}{x + y + \sqrt{2}z}.$$

**Lời giải.** Dự đoán dấu bằng tại $x = y = z = 3$. Chọn hệ số $k = \sqrt{2}$ và áp dụng BĐT Schwarz:

$$\frac{(\sqrt{2})^2}{\sqrt{2}x} + \frac{1}{y} + \frac{1}{z} \ge \frac{(\sqrt{2} + 2)^2}{\sqrt{2}x + y + z}.$$

Viết hai bất đẳng thức tương tự rồi cộng lại:

$$(\sqrt{2} + 2)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge (\sqrt{2} + 2)^2 P \Rightarrow P \le \frac{1}{\sqrt{2} + 2}.$$

Vậy $\max P = \dfrac{1}{\sqrt{2} + 2}$ khi $x = y = z = 3$.

**Thí dụ 10.** *Cho $x, y, z > 0$ thỏa mãn $x + y + 1 = z$. Tìm GTLN của*

$$P = \frac{x^3 y^3}{(x+yz)(y+zx)(z+xy)^2}.$$

**Lời giải.** Biến đổi theo $z = x + y + 1$: $x + yz = (z-1)(1+y)$, $y + zx = (z-1)(1+x)$, $z + xy = (x+1)(y+1)$. Do $z - 1 = x + y$:

$$P = \frac{x^3 y^3}{(x+1)^3(y+1)^3(x+y)^2} \le \frac{x^3 y^3}{(x+1)^3(y+1)^3 \cdot 4xy} = \frac{x^2 y^2}{4(x+1)^3(y+1)^3}.$$

Áp dụng BĐT Cauchy với điểm rơi $x = y = 2$:

$$(x+1)^3 = \left(\frac{x}{2} + \frac{x}{2} + 1\right)^3 \ge \left(3\sqrt[3]{\frac{x}{2} \cdot \frac{x}{2} \cdot 1}\right)^3 = \frac{27}{4}x^2; \qquad (y+1)^3 \ge \frac{27}{4}y^2.$$

Suy ra $P \le \dfrac{x^2 y^2}{4 \cdot \dfrac{27}{4}x^2 \cdot \dfrac{27}{4}y^2} = \dfrac{4}{729}$. Vậy $\max P = \dfrac{4}{729}$ khi $x = y = 2, z = 5$.

### Một số bài luyện tập

1. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $\dfrac{a}{b^2+c^2} + \dfrac{b}{c^2+a^2} + \dfrac{c}{a^2+b^2} \ge \dfrac{3\sqrt{3}}{2}$.
2. *(Poland 1996)* Cho $x, y, z \ge -\dfrac{3}{4}$ và $x + y + z = 1$. Chứng minh $\dfrac{x}{x^2+1} + \dfrac{y}{y^2+1} + \dfrac{z}{z^2+1} \le \dfrac{9}{10}$.
3. *(Russia 2002)* Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh $\sqrt{a} + \sqrt{b} + \sqrt{c} \ge ab + bc + ca$.
4. Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh $\dfrac{a}{1+bc} + \dfrac{b}{1+ca} + \dfrac{c}{1+ab} \ge \dfrac{9}{10}$.
5. Cho $a, b, c$ là độ dài ba cạnh tam giác. Chứng minh $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{9}{a+b+c} \ge 4\left(\dfrac{1}{a+b} + \dfrac{1}{b+c} + \dfrac{1}{c+a}\right)$.
6. Cho $a, b, c$ là độ dài ba cạnh tam giác. Chứng minh $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le \dfrac{1}{a+b-c} + \dfrac{1}{b+c-a} + \dfrac{1}{c+a-b}$.
7. *(Hồng Kông 1997)* Cho $x, y, z > 0$. Chứng minh $\dfrac{xyz\left(x+y+z+\sqrt{x^2+y^2+z^2}\right)}{(x^2+y^2+z^2)(xy+yz+zx)} \le \dfrac{3+\sqrt{3}}{9}$.
8. Cho $a, b, c, d > 0$ có $ab + bc + cd + da = 1$. Chứng minh $\dfrac{a^3}{b+c+d} + \dfrac{b^3}{c+d+a} + \dfrac{c^3}{d+a+b} + \dfrac{d^3}{a+b+c} \ge \dfrac{1}{3}$.
9. Tìm diện tích lớn nhất của tam giác $ABC$ nội tiếp trong đường tròn bán kính $R$.
10. a) Tìm tất cả các giá trị của $p$ sao cho $\dfrac{a}{\sqrt{a^2+8bc}} \ge \dfrac{a^p}{a^p+b^p+c^p}$ đúng với mọi $a, b, c > 0$.
    b) *(IMO 2001)* Chứng minh với $a, b, c > 0$: $\dfrac{a}{\sqrt{a^2+8bc}} + \dfrac{b}{\sqrt{b^2+8ca}} + \dfrac{c}{\sqrt{c^2+8ab}} \ge 1$.
