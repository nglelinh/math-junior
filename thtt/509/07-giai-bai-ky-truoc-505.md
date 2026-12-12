---
layout: thtt_article
title: "Giải bài kỳ trước (T1/505 – T12/505, L1/505 – L2/505)"
slug: 07-giai-bai-ky-truoc-505
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 509
month: "11"
year: 2019
magazine_pages: "23–31"
pages: [25, 26, 27, 28, 29, 30, 31, 32, 33]
lang: vi
permalink: /thtt/509/07-giai-bai-ky-truoc-505/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

**Bài T1/505.** *Tìm số nguyên dương $a$ nhỏ nhất sao cho $2a$ là số chính phương và $3a$ là số lập phương.*

**Lời giải.** Theo giả thiết $2a = b^2\; (1)$ và $3a = c^3\; (2)$ với $b, c$ là các số nguyên dương.

Từ (1) suy ra $b^2$ chia hết cho 2, mà 2 là số nguyên tố nên $b$ chia hết cho 2. Đặt $b = 2d$, thay vào (1) được $2a = 4d^2$, hay là $a = 2d^2\; (3)$. Từ (2) suy ra $c^3$ chia hết cho 3, mà 3 là số nguyên tố nên $c$ chia hết cho 3. Đặt $c = 3e$, thay vào (2) được $3a = 27e^3$, hay là $a = 9e^3\; (4)$. Từ (3) và (4) có $a = 2d^2 = 9e^3\; (5)$ với $d, e$ là các số nguyên dương. Do 2 và 9 là hai số nguyên tố cùng nhau nên từ (5) thì $e^3$ chia hết cho 2, suy ra $e$ chia hết cho 2. Đặt $e = 2k$, thay vào (5) được $a = 2d^2 = 72k^3$ với $k$ là số nguyên dương. Từ đó $d^2 = 36k^3 = 6^2 k^3$. Điều này xảy ra với số $k$ nhỏ nhất là $k = 1,\; d = 6$ và $a = 72$. Lúc đó $2a = 144 = 12^2$ và $3a = 216 = 6^3$. Vậy số nguyên dương $a$ nhỏ nhất thỏa mãn đề bài là $a = 72$. $\square$

*Nhận xét.* Một số bạn rút ra kết luận $a = 72$ mà không chỉ ra $2a = 12^2$ và $3a = 6^3$. (*Nguyễn Việt Hải*)

**Bài T2/505.** *Tìm các chữ số $a, b, c, d$ khác 0 và từng đôi một khác nhau sao cho số tự nhiên $\overline{abcda1}$ (chữ số tận cùng là 1) thỏa mãn $\overline{abcda1} - 4n = n^2$, trong đó $n$ là số nguyên dương.*

**Lời giải** *(Dựa theo lời giải của bạn Lê Tuấn Nghĩa, 7C, THCS Đoàn Thị Điểm, Yên Mỹ, Hưng Yên và bạn Nguyễn Anh Thư, 6A3, THCS Kế An, Kế Sách, Sóc Trăng)*. Ta có:

$$\overline{abcda1} - 4n = n^2 \Leftrightarrow \overline{abcda1} + 4 = n^2 + 4n + 4 \Leftrightarrow \overline{abcda5} = (n + 2)^2.$$

Do đó $\overline{abcda5}$ là số chính phương có chữ số tận cùng là 5 nên $\overline{abcda5}$ có hai chữ số tận cùng là 25 và $n + 2$ có chữ số tận cùng là 5. Suy ra: $a = 2 \Rightarrow \overline{2bcd25} = (n + 2)^2 \Rightarrow 213425 \le (n + 2)^2 \le 298725 \Rightarrow 465 \le n + 2 \le 545 \Rightarrow n + 2 \in \{465; 475; \dots; 545\}$.

Thử lại ta thấy chỉ có $n + 2 = 525$ thỏa mãn yêu cầu bài toán. Khi đó $\overline{abcda5} = 525^2 = 275625$. Vậy $a = 2,\; b = 7,\; c = 5,\; d = 6$. $\square$

*Nhận xét.* Hầu hết các bạn đều biết cách đưa $\overline{abcda5} = (n + 2)^2$ để suy ra $a = 2$ và $n + 2$ có chữ số tận cùng là 5. (*Nguyễn Hiệp*)

**Bài T3/505.** *Tìm tất cả các đa thức $P(x)$ bậc $n$ với các hệ số nguyên không âm không lớn hơn 8 và $P(9) = 32078$.*

**Lời giải.** Xét đa thức $P(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ với $a_k \in \mathbb{N},\; k = \overline{0, n},\; a_k \le 8,\; a_n \ne 0$.

*Cách 1.* Ta có $P(9) = a_n \cdot 9^n + a_{n-1} \cdot 9^{n-1} + \dots + a_1 \cdot 9 + a_0 \ge 9^n$; mà $P(9) = 32078 < 9^5$, nên $9^n < 9^5 \Rightarrow n < 5$ mà $n$ là số tự nhiên nên $n \le 4$. Vậy $P(x)$ là đa thức có bậc không quá 4 và có dạng $P(x) = a_4 x^4 + a_3 x^3 + a_2 x^2 + a_1 x + a_0\; (a_k \in \mathbb{N},\; a_k \le 8,\; k = 0; 1; 2; 3; 4)$.

Ta có: $P(9) = 9(a_4 \cdot 9^3 + a_3 \cdot 9^2 + a_2 \cdot 9 + a_1) + a_0 = 32078$ nên $a_0$ là số dư trong phép chia 32078 cho 9, tức là $a_0 = 2$. Suy ra $a_4 \cdot 9^3 + a_3 \cdot 9^2 + a_2 \cdot 9 + a_1 = 3564 \Leftrightarrow 9(a_4 \cdot 9^2 + a_3 \cdot 9 + a_2) + a_1 = 3564$ nên $a_1 = 0$. Suy ra $a_4 \cdot 9^2 + a_3 \cdot 9 + a_2 = 396$ nên $a_2 = 0$. Suy ra $a_4 \cdot 9 + a_3 = 44$ nên $a_3 = 8$ và $a_4 = 4$. Vậy đa thức $P(x) = 4x^4 + 8x^3 + 2$.

*Cách 2.* Vì $P(9) = 32078$ nên $a_n \cdot 9^n + a_{n-1} \cdot 9^{n-1} + \dots + a_1 \cdot 9 + a_0 = 32078$ với $a_n, \dots, a_0$ là các số tự nhiên không lớn hơn 8. Do đó $a_n, \dots, a_0$ chính là các chữ số của số 32078 được viết trong hệ cơ số 9. Ta có $32078 : 9 = 3564$ dư 2; $3564 : 9 = 396$ dư 0; $396 : 9 = 44$ dư 0; $44 : 9 = 4$ dư 8 nên $32078 = \overline{48002}_{(9)}$. Vậy $a_0 = 2,\; a_1 = a_2 = 0,\; a_3 = 8,\; a_4 = 4,\; a_k = 0$ với $k \ge 5$. Từ đó ta tìm được đa thức $P(x) = 4x^4 + 8x^3 + 2$. $\square$

*Nhận xét.* Đa số các bạn gửi bài đều cho kết quả đúng và theo một trong hai cách trên. (*Phạm Thị Bạch Ngọc*)

**Bài T4/505.** *Cho tứ giác lồi $ABCD$. Trung điểm bốn đoạn thẳng $AB, AC, CD, DB$ thứ tự là $M, N, P, Q$. Độ dài bốn cạnh $AB, BC, CD, DA$ thứ tự là $a, b, c, d$. Diện tích của tứ giác $MNPQ$ là $S$. Giả sử hai cạnh đối $AD$ và $BC$ vuông góc với nhau. Chứng minh*

$$\frac{(c - a)^2 - (b - d)^2}{8} \le S \le \frac{(b + d)^2 - (c - a)^2}{8}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-07-t4-505.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/505 với tứ giác lồi ABCD có AD vuông góc BC tại I">
<figcaption>Hình vẽ Bài T4/505.</figcaption>
</figure>

**Lời giải** *(Theo bạn Lê Hồ Trọng Tín, 7A8, THCS Kế Sách, Sóc Trăng)*. Theo tính chất đường trung bình, ta có: $MN \parallel = PQ\; \left(\parallel = \dfrac{1}{2}BC\right)$. Suy ra $MNPQ$ là hình bình hành. Hơn nữa, từ $MN \parallel BC,\; MQ \parallel AD$ và $BC \perp AD$, suy ra $MN \perp MQ$. Do đó $MNPQ$ là hình chữ nhật, nên

$$S = MN \cdot MQ = \frac{1}{4}BC \cdot AD = \frac{1}{4}bd.$$

Điều phải chứng minh tương đương với

$$(a - c)^2 - (b - d)^2 \le 2bd \le (b + d)^2 - (c - a)^2 \Leftrightarrow (a - c)^2 - (b^2 + d^2) \le 0 \le (b^2 + d^2) - (a - c)^2 \Leftrightarrow (a - c)^2 \le b^2 + d^2.$$

Mặt khác, theo tính chất hình chữ nhật ta có: $b^2 + d^2 = 4(MN^2 + MQ^2) = 4MP^2\; (1)$. Giả sử $AD$ cắt $BC$ tại $I$, theo giả thiết $\widehat{I} = 90^\circ$, suy ra $2IM = AB = a,\; 2IP = CD = c$, do đó $|a - c| = 2|IM - IP|\; (2)$. Từ (1) và (2), điều phải chứng minh tương đương với $|IM - IP| \le MP$ (đúng theo BĐT tam giác). Đẳng thức xảy ra khi và chỉ khi $M$ thuộc đoạn $IP$, khi đó $ABCD$ là hình thang và $AD \perp BC$. $\square$ (*Nguyễn Thanh Hồng*)

**Bài T5/505.** *Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 3$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = x^5 + y^5 + z^5 + \frac{2}{x + y} + \frac{2}{y + z} + \frac{2}{z + x} + \frac{10}{xyz}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho 5 số dương, ta có: $x^5 + 1 + 1 + 1 + 1 \ge 5\sqrt[5]{x^5 \cdot 1 \cdot 1 \cdot 1 \cdot 1} \Rightarrow x^5 \ge 5x - 4$. Tương tự: $y^5 \ge 5y - 4;\; z^5 \ge 5z - 4$. Cộng theo vế ba BĐT trên, ta có $x^5 + y^5 + z^5 \ge 5(x + y + z) - 12$. Vì $x + y + z = 3$ nên $x^5 + y^5 + z^5 \ge 3\; (1)$. Dấu đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$.

Áp dụng BĐT Cauchy cho 2 số dương, ta có: $\dfrac{x + y}{2} + \dfrac{2}{x + y} \ge 2;\; \dfrac{y + z}{2} + \dfrac{2}{y + z} \ge 2;\; \dfrac{z + x}{2} + \dfrac{2}{z + x} \ge 2$. Cộng theo vế ba bất đẳng thức trên và lưu ý $x + y + z = 3$, ta có: $x + y + z + \dfrac{2}{x + y} + \dfrac{2}{y + z} + \dfrac{2}{z + x} \ge 6$, suy ra $\dfrac{2}{x + y} + \dfrac{2}{y + z} + \dfrac{2}{z + x} \ge 3\; (2)$.

Áp dụng BĐT Cauchy cho 3 số dương, ta có: $3 = x + y + z \ge 3\sqrt[3]{xyz} \Rightarrow xyz \le 1 \Rightarrow \dfrac{10}{xyz} \ge 10\; (3)$. Dấu đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$.

Cộng theo vế các BĐT (1), (2), (3), ta được $P \ge 16$. Vậy $\min P = 16$, đạt được khi $x = y = z = 1$. $\square$

*Nhận xét.* Sử dụng phân tích $x^5 - 5x + 4 = (x - 1)^2(x^3 + 2x^2 + 3x + 4) \ge 0,\; \forall x > 0$, ta cũng suy ra $x^5 \ge 5x - 4$. (*Nguyễn Anh Dũng*)

**Bài T6/505.** *Tìm tất cả các nghiệm thực của phương trình*

$$\sqrt[3]{\frac{x^3 - 3x + (x^2 - 1)\sqrt{x^2 - 4}}{2}} + \sqrt[3]{\frac{x^3 - 3x - (x^2 - 1)\sqrt{x^2 - 4}}{2}} = x^2 - 2 \quad (1).$$

**Lời giải.** ĐK: $\left[\begin{array}{l} x \ge 2 \\ x \le -2 \end{array}\right.\; (*)$. Đặt $a = \sqrt[3]{\dfrac{x^3 - 3x + (x^2 - 1)\sqrt{x^2 - 4}}{2}};\; b = \sqrt[3]{\dfrac{x^3 - 3x - (x^2 - 1)\sqrt{x^2 - 4}}{2}}$. Khi đó $\begin{cases} a + b = x^2 - 2 \\ a^3 + b^3 = x^3 - 3x \\ ab = 1. \end{cases}$

Từ $(a + b)^3 - 3ab(a + b) = a^3 + b^3$ nên $(x^2 - 2)^3 - 3(x^2 - 2) = x^3 - 3x \Leftrightarrow x^6 - 6x^4 - x^3 + 9x^2 + 3x - 2 = 0 \Leftrightarrow (x + 1)^2(x - 2)(x^3 - 3x + 1) = 0\; (2)$.

- TH1: $x + 1 = 0 \Leftrightarrow x = -1$: không thỏa mãn ĐK$(*)$.
- TH2: $x - 2 = 0 \Leftrightarrow x = 2$: thỏa mãn ĐK$(*)$.
- TH3: $x^3 - 3x + 1 = 0\; (3)$. Xét $f(t) = t^3 - 3t + 1$, có $f'(t) = 3t^2 - 3 = 0 \Leftrightarrow t = \pm 1$. Lập bảng biến thiên ta thấy $f(t) \le -1,\; \forall t \le -2$ và $f(t) \ge 3,\; \forall t \ge 2$. Do đó (3) không có nghiệm $x \in (-\infty; -2] \cup [2; +\infty)$.

Vậy PT(1) có nghiệm duy nhất $x = 2$. $\square$ (*Trần Hữu Nam*)

**Bài T7/505.** *Cho phương trình $\dfrac{1}{3}x^5 + 2x^4 - 5x^3 - 7x^2 + 12x - 1 = 0\; (1)$.*  
*a) Chứng minh (1) luôn có 5 nghiệm phân biệt.*  
*b) Giả sử $x_i\; (i = \overline{1, 5})$ là các nghiệm của (1). Tính tổng $S = \sum_{i=1}^5 \dfrac{x_i - 1}{x_i^5 + 6x_i^4 - 3}$.*

**Lời giải** *(Của bạn Lê Ngô Nhật Huy, 12A1, THPT Lạc Long Quân, TP. Bến Tre, Bến Tre)*. a) Xét hàm số $f(x) = \dfrac{1}{3}x^5 + 2x^4 - 5x^3 - 7x^2 + 12x - 1$. Ta có $f(-8)f(-7) < 0,\; f(-2)f(-1) < 0,\; f(0)f(1) < 0,\; f(1)f(2) < 0,\; f(2)f(3) < 0$. Do $f(x)$ là hàm liên tục và là đa thức bậc 5 nên (1) có đúng 5 nghiệm phân biệt thuộc vào 5 khoảng $(-8; -7),\; (-2; -1),\; (0; 1),\; (1; 2),\; (2; 3)$.

b) Gọi 5 nghiệm đó là $x_1, x_2, x_3, x_4, x_5$. Khi đó $f(x) = \dfrac{1}{3}(x - x_1)(x - x_2)(x - x_3)(x - x_4)(x - x_5)$, suy ra $\dfrac{f'(x)}{f(x)} = \sum_{i=1}^5 \dfrac{1}{x - x_i}\; (2)$.

Do $x_i$ là nghiệm của (1) nên $x_i^5 + 6x_i^4 - 3 = 3x_i(5x_i^2 + 7x_i - 12) = 15x_i(x_i - 1)\left(x_i + \dfrac{12}{5}\right)$. Do đó

$$S = \sum_{i=1}^5 \frac{x_i - 1}{x_i^5 + 6x_i^4 - 3} = \sum_{i=1}^5 \frac{1}{15x_i\left(x_i + \dfrac{12}{5}\right)} = \frac{1}{36}\sum_{i=1}^5 \left(\frac{1}{x_i} - \frac{1}{x_i + \dfrac{12}{5}}\right) = \frac{1}{36}\sum_{i=1}^5 \left(\frac{1}{-\dfrac{12}{5} - x_i} - \frac{1}{-x_i}\right) \quad (3).$$

Từ (2) và (3) suy ra $S = \dfrac{1}{36}\left(\dfrac{f'\left(-\dfrac{12}{5}\right)}{f\left(-\dfrac{12}{5}\right)} - \dfrac{f'(0)}{f(0)}\right)$ với $f'(x) = \dfrac{5}{3}x^4 + 8x^3 - 15x^2 - 14x + 12$. Từ đó

$$S = \frac{1}{36}\left(\frac{-\dfrac{12012}{125}}{\dfrac{121291}{3125}} - \frac{12}{-1}\right) = \frac{96266}{363873}. \quad \square$$

*Nhận xét.* Kết quả câu b) có thể phát biểu tổng quát: Nếu đa thức $f(x)$ có $n$ nghiệm $x_1, \dots, x_n$ thì $\sum_{i=1}^n \dfrac{1}{x_i - a} = -\dfrac{f'(a)}{f(a)}$. (*Đặng Hùng Thắng*)

**Bài T8/505.** *Chứng minh rằng với mọi tam giác $ABC$ ta có bất đẳng thức sau*

$$\left(1 + \sin^2 \frac{A}{2}\right)\left(1 + \sin^2 \frac{B}{2}\right)\left(1 + \sin^2 \frac{C}{2}\right) \ge \frac{125}{64}.$$

**Lời giải.** Lưu ý rằng $\cos A + \cos B + \cos C = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \Rightarrow \sin^2\dfrac{A}{2} + \sin^2\dfrac{B}{2} + \sin^2\dfrac{C}{2} + 2\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = 1$.

Đặt $x = 2\sin\dfrac{A}{2},\; y = 2\sin\dfrac{B}{2},\; z = 2\sin\dfrac{C}{2}$ thì $x, y, z > 0$ và $x^2 + y^2 + z^2 + xyz = 4$. BĐT cần chứng minh trở thành

$$(4 + x^2)(4 + y^2)(4 + z^2) \ge 125 \Leftrightarrow 16(x^2 + y^2 + z^2) + 4(x^2 y^2 + y^2 z^2 + z^2 x^2) + x^2 y^2 z^2 \ge 61$$

$$\Leftrightarrow 3 + 4(x^2 y^2 + y^2 z^2 + z^2 x^2) + x^2 y^2 z^2 \ge 16xyz \Leftrightarrow \frac{3}{xyz} + 4\left(\frac{xy}{z} + \frac{yz}{x} + \frac{zx}{y}\right) + xyz \ge 16 \quad (*).$$

Dễ thấy $xyz + \dfrac{1}{xyz} \ge 2$. Ta chứng minh $\dfrac{2}{xyz} + 4\left(\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y}\right) \ge 14\; (1)$.

Thật vậy, do $\sin^2\dfrac{A}{2} + \sin^2\dfrac{B}{2} + \sin^2\dfrac{C}{2} = \dfrac{3 - (\cos A + \cos B + \cos C)}{2} \ge \dfrac{3}{4}$ nên $x^2 + y^2 + z^2 \ge 3$. Từ $x^2 + y^2 + z^2 + xyz = 4$ suy ra $xyz \le 1 \Rightarrow \dfrac{2}{xyz} \ge 2\; (2)$.

Mặt khác $\left(\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y}\right)^2 = \left(\dfrac{xy}{z}\right)^2 + \left(\dfrac{yz}{x}\right)^2 + \left(\dfrac{zx}{y}\right)^2 + 2(x^2 + y^2 + z^2) \ge 3(x^2 + y^2 + z^2) \ge 9$, suy ra $\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} \ge 3\; (3)$. Từ (2) và (3) ta thấy (1) được chứng minh và do đó BĐT$(*)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$ (*Hồ Quang Vinh*)

**Bài T9/505.** *Cho các số thực dương $a, b, c$ và $-2 < k < 2$. Chứng minh rằng*

$$27(a^2 + kab + b^2)(b^2 + kbc + c^2)(c^2 + kca + a^2) \ge (k + 2)^3 (ab + bc + ca)^3.$$

**Lời giải.** Ta có: $4(a^2 + kab + b^2) = (k + 2)(a + b)^2 + (2 - k)(a - b)^2 \ge (k + 2)(a + b)^2$ (do $|k| < 2$). Do đó $a^2 + kab + b^2 \ge \dfrac{k + 2}{4}(a + b)^2$. Tương tự với hai nhân tử còn lại, suy ra:

$$(a^2 + kab + b^2)(b^2 + kbc + c^2)(c^2 + kca + a^2) \ge \frac{(k + 2)^3}{64}[(a + b)(b + c)(c + a)]^2 \quad (1).$$

Mặt khác, từ $(a + b)(b + c)(c + a) + abc = (a + b + c)(ab + bc + ca)$, $(a + b)(b + c)(c + a) \ge 8abc$ và $(a + b + c)^2 \ge 3(ab + bc + ca)$, ta có:

$$\frac{9}{8}(a + b)(b + c)(c + a) \ge (a + b + c)(ab + bc + ca) \ge \sqrt{3(ab + bc + ca)}(ab + bc + ca).$$

Suy ra $\dfrac{[(a + b)(b + c)(c + a)]^2}{64} \ge \dfrac{1}{27}(ab + bc + ca)^3\; (2)$. Từ (1) và (2) ta nhận được đpcm. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\square$ (*Nguyễn Minh Đức*)

**Bài T10/505.** *Có một người sử dụng bản đồ trên điện thoại di động để đi từ một điểm $A$ đến một điểm $B$. Anh ta đã đến được điểm $B$ sau một số lần cứ đi một đoạn thẳng lại phải chỉnh lại hướng bằng cách quay một góc nhọn theo chiều kim đồng hồ. Biết rằng tổng các góc phải điều chỉnh này bằng $\alpha < 180^\circ$. Chứng minh rằng độ dài đoạn đường anh ta đã đi không vượt quá $\dfrac{AB}{\cos\frac{\alpha}{2}}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-08-t10-505.svg' | relative_url }}" alt="Ba hình minh họa chứng minh Bài T10/505 với đa giác lồi AP1...PkB và tam giác ADB">
<figcaption>Hình vẽ Bài T10/505.</figcaption>
</figure>

**Lời giải.** Giả sử có tất cả $k$ lần quay tại các điểm $P_1, \dots, P_i, \dots, P_k$ với các góc tương ứng tại điểm $P_i$ là $\alpha_i$, với $\sum_{i=1}^k \alpha_i = \alpha$. Vì $\alpha_i < 90^\circ$ và $\alpha < 180^\circ$ cho nên đa giác $AP_1 \dots P_i \dots P_k B$ là đa giác lồi. Tổng các góc trong của đa giác này là $k \cdot 180^\circ$, cho nên: $\widehat{A} + (180^\circ - \alpha_1) + \dots + (180^\circ - \alpha_k) + \widehat{B} = k \cdot 180^\circ \Rightarrow \widehat{A} + \widehat{B} = \alpha < 180^\circ$.

Suy ra $AP_1$ và $BP_k$ cắt nhau tại $C$ về phía $P_1$ và $P_k$ như hình vẽ. Ký hiệu $M_i$ và $N_i$ tương ứng là giao điểm của đường thẳng vuông góc với đoạn thẳng $P_i P_{i+1}$ tại $P_i$ và $P_{i+1}$ với đường gấp khúc $ACB\; (i = 1, 2, \dots, k)$, thì ta có $P_i P_{i+1} \le M_i N_i \le$ độ dài $M_i$ tới $N_i$ dọc theo hai cạnh $AC$ và $CB$. Trên tia $AC$ lấy đoạn $CD = CB$. Do đó, nếu gọi tổng độ dài đường đi là $\ell$ thì $\ell \le AC + CB = AD$.

Vì $\widehat{D} = \dfrac{\widehat{C}}{2} = \dfrac{180^\circ - \alpha}{2} = 90^\circ - \dfrac{\alpha}{2}$. Từ đó, ta có đường kính của đường tròn ngoại tiếp tam giác $ADB$ là $2R = \dfrac{AB}{\sin\widehat{D}} = \dfrac{AB}{\cos\frac{\alpha}{2}} \ge AD \ge \ell$. $\square$ (*Vũ Đình Hòa*)

**Bài T11/505.** *Cho dãy số thực $(a_n)$ xác định bởi $a_1 = 2020$ và $a_{n+1} = 1 + \dfrac{2}{a_n},\; n = 1, 2, \dots$*  
*a) Chứng minh rằng $2n < a_1 + a_2 + \dots + a_n < 2n + 2018,\; n = 2, 3, \dots$*  
*b) Tìm số thực $a$ lớn nhất thỏa mãn điều kiện*

$$\sqrt{x^2 + a_1^2} + \sqrt{x^2 + a_2^2} + \dots + \sqrt{x^2 + a_n^2} \ge n\sqrt{x^2 + a^2},\quad \forall x \in \mathbb{R},\; \forall n \in \mathbb{N}^* \quad (1).$$

**Lời giải** *(Theo đa số các bạn)*. a) Từ giả thiết $a_{n+1} = 1 + \dfrac{2}{a_n}$ thì $a_n > 1$ với mọi $n \in \mathbb{N}^*$. Bằng quy nạp dễ chứng minh $a_{2k+1} > 2$ và $a_{2k+2} < 2$ ứng với mọi $k \in \mathbb{N}$. Mặt khác $(a_{2k+1} - 1)(a_{2k+1} - 2) > 0 \Leftrightarrow a_{2k+1} + a_{2k+2} > 4$, và tương tự $a_{2k+2} + a_{2k+3} < 4$.

- Với $n$ lẻ: $a_1 + \dots + a_n = (a_1 + a_2) + \dots + (a_{n-2} + a_{n-1}) + a_n > 4 \cdot \dfrac{n-1}{2} + 2 = 2n$, và $a_1 + \dots + a_n \le 2020 + 4 \cdot \dfrac{n-1}{2} = 2n + 2018$.
- Với $n$ chẵn: $a_1 + \dots + a_n > 4 \cdot \dfrac{n}{2} = 2n$, và $a_1 + \dots + a_n < 2020 + 4 \cdot \dfrac{n-2}{2} + 2 = 2n + 2018$.

b) Từ định lý kẹp suy ra $\lim_{n \to +\infty} \dfrac{a_1 + \dots + a_n}{n} = 2$. Với $x = 0$ thì (1) cho $a \le \dfrac{a_1 + \dots + a_n}{n}$, chuyển qua giới hạn thu được $a \le 2$.

Với $a = 2$, theo BĐT Minkowski:

$$\sqrt{x^2 + a_1^2} + \dots + \sqrt{x^2 + a_n^2} \ge \sqrt{(nx)^2 + (a_1 + \dots + a_n)^2} > \sqrt{n^2 x^2 + 4n^2} = n\sqrt{x^2 + 2^2}.$$

Vậy $a = 2$ là số thực lớn nhất để (1) đúng. $\square$ (*Nguyễn Văn Mậu*)

**Bài T12/505.** *Cho tam giác $ABC$ không cân tại $A$. Điểm $M$ thuộc đoạn $BC$. $I_1, I_2$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $ABM, ACM$. $N, P, Q$ theo thứ tự là giao điểm thứ hai của $AM, AB, AC$ và đường tròn ngoại tiếp tam giác $AI_1 I_2$. $J_1, J_2$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $APN, AQN$. Chứng minh rằng tâm đẳng phương của đường tròn ngoại tiếp các tam giác $AI_1 I_2,\; AJ_1 J_2,\; MI_1 I_2$ thuộc $BC$.*

**Lời giải.** Ta cần có hai bổ đề.

*Bổ đề 1.* Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $M$ là giao điểm thứ hai của $AI$ và $(O)$. Khi đó $MB = MC = MI$.

*Bổ đề 2.* Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$ và các đường thẳng $m, n$ cùng đi qua $B$. $M_1, M_2$ theo thứ tự là giao điểm thứ hai của $(O_1), (O_2)$ và $m$. $N_1, N_2$ theo thứ tự là giao điểm thứ hai của $n$ và $(O_1), (O_2)$. Khi đó các tam giác $AM_1 M_2,\; AN_1 N_2$ đồng dạng (cùng hướng).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-09-t12-505.svg' | relative_url }}" alt="Hình vẽ chứng minh Bài T12/505 với các đường tròn (AI1I2), (AJ1J2), (MI1I2) và tâm đẳng phương V1 trên BC">
<figcaption>Hình vẽ Bài T12/505.</figcaption>
</figure>

Trở lại giải bài toán trên. Gọi $X$ là giao điểm thứ hai của đường tròn ngoại tiếp các tam giác $AI_1 I_2,\; AJ_1 J_2$; $V_1, V_2$ theo thứ tự là giao điểm của $I_1 I_2$ và các đường thẳng $AX, AM$. Áp dụng bổ đề 1 cho các tam giác $APN, AQN$ và đường tròn $(AI_1 I_2)$, ta có: $J_1 I_1 = NI_1,\; J_2 I_2 = NI_2$. Theo bổ đề 2, các tam giác $XI_1 J_1$ và $XI_2 J_2$ đồng dạng (cùng hướng). Vậy

$$\frac{XI_1}{XI_2} = \frac{J_1 I_1}{J_2 I_2} = \frac{NI_1}{NI_2}.$$

Điều đó có nghĩa là tứ giác $XI_1 N I_2$ điều hòa. Do đó $(V_1 V_2 I_1 I_2) = A(X N I_1 I_2) = -1$. Từ đó, chú ý rằng $V_2$ là tâm vị tự trong của $(I_1), (I_2)$, suy ra $V_1$ là tâm vị tự ngoài của $(I_1), (I_2)$. Kết hợp với $BC$ là tiếp tuyến chung ngoài của $(I_1), (I_2)$, suy ra $BC$ đi qua $V_1$. Từ đó, chú ý rằng $V_1$ chính là tâm đẳng phương của ba đường tròn $(MI_1 I_2),\; (AI_1 I_2),\; (AJ_1 J_2)$, suy ra điều phải chứng minh. $\square$ (*Nguyễn Minh Hà*)

**Bài L1/505.** *Ba điểm $O, A, B$ cùng nằm trên một nửa đường thẳng xuất phát từ $O$. Tại $O$ đặt một nguồn điểm phát sóng âm đẳng hướng ra không gian, môi trường không hấp thụ âm. Mức cường độ âm tại $A$ là $60\text{ dB}$, tại $B$ là $40\text{ dB}$. Xác định mức cường độ âm tại điểm $M$ trong đoạn $AB$ có $MB = 2MA$.*

**Lời giải.** Ta có: $I_A = \dfrac{P}{4\pi R_A^2} \Leftrightarrow R_A = \dfrac{\alpha}{\sqrt{I_A}}$, tương tự $R_B = \dfrac{\alpha}{\sqrt{I_B}},\; R_M = \dfrac{\alpha}{\sqrt{I_M}}$.

Từ $MB = 2MA \Leftrightarrow R_B - R_M = 2(R_M - R_A) \Leftrightarrow 3R_M = 2R_A + R_B \Leftrightarrow \dfrac{3}{\sqrt{I_M}} = \dfrac{2}{\sqrt{I_A}} + \dfrac{1}{\sqrt{I_B}}\; (*)$.

Có $L_A = 10\lg\dfrac{I_A}{I_0} = 60 \Leftrightarrow I_A = 10^{-6}\text{ (W/m}^2\text{)}$; $L_B = 40 \Leftrightarrow I_B = 10^{-8}\text{ (W/m}^2\text{)}$.

Từ $(*)$ suy ra $\dfrac{3}{\sqrt{I_M}} = \dfrac{2}{\sqrt{10^{-6}}} + \dfrac{1}{\sqrt{10^{-8}}} \Leftrightarrow I_M = 6{,}25 \cdot 10^{-8}\text{ (W/m}^2\text{)}$. Do đó $L_M = 10\lg\dfrac{6{,}25 \cdot 10^{-8}}{10^{-12}} \approx 48\text{ (dB)}$. $\square$ (*Đinh Thị Thái Quỳnh*)

**Bài L2/505.** *Đoạn mạch điện $AB$ mắc nối tiếp theo thứ tự lần lượt gồm cuộn dây thuần cảm, biến trở và tụ điện. Đặt vào hai đầu đoạn mạch điện áp xoay chiều có giá trị hiệu dụng không đổi và tần số góc $\omega$ (với $5\omega^2 LC = 3$). Khi $R = R_0$ thì công suất tiêu thụ trên đoạn mạch đạt cực đại. Gọi $M$ và $N$ lần lượt là điểm nối giữa cuộn cảm thuần với biến trở và biến trở với tụ điện. Biết điện áp ở hai đầu $MB$ có biểu thức là $u_{MB} = 290\sqrt{2}\cos\left(\omega t - \dfrac{\pi}{4}\right)\text{ (V)}$, viết biểu thức điện áp ở hai đầu đoạn mạch $AN$.*

**Lời giải.** Theo bài ra: $5\omega^2 LC = 3 \Rightarrow Z_L = \dfrac{3}{5}Z_C\; (1)$. Khi công suất mạch $AB$ cực đại thì $R = R_0 = Z_C - Z_L\; (2)$. Từ (1) và (2) suy ra $Z_C = 2{,}5 R_0;\; Z_L = 1{,}5 R_0$.

Độ lệch pha giữa $u_{AN}$ và $u_R$: $\tan\varphi_{AN} = \dfrac{Z_L}{R} = 1{,}5 \Rightarrow \varphi_{AN} = 56{,}3^\circ$. Độ lệch pha giữa $u_{MB}$ và $u_R$: $\tan\varphi_{MB} = \dfrac{-Z_C}{R} = -2{,}5 \Rightarrow \varphi_{MB} = -68{,}2^\circ$. Do đó $\varphi_{AN} = \varphi_{MB} + 124{,}5^\circ \approx 0{,}44\pi$.

Lại có: $U_{0AN} = U_{0MB}\dfrac{\sqrt{R^2 + Z_L^2}}{\sqrt{R^2 + Z_C^2}} \approx 274{,}6\text{ (V)}$. Biểu thức hiệu điện thế tức thời giữa 2 điểm $A$ và $N$ là: $u_{AN} = 274{,}6\cos(\omega t + 0{,}44\pi)\text{ (V)}$. $\square$ (*Nguyễn Xuân Quang*)
