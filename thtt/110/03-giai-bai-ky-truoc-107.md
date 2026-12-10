---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/107 – Bài 10/107)"
slug: "03-giai-bai-ky-truoc-107"
section: "Giải bài kỳ trước"
category: "Giải bài kỳ trước"
author: "Tòa soạn & Bạn đọc"
issue: 110
month: 5
year: 1979
magazine_pages: "7–11"
pages: "Tr. 7–11"
lang: vi
permalink: /thtt/110/03-giai-bai-ky-truoc-107/
prev_url: /thtt/110/02-dung-he-thuc-vecto-xac-dinh-diem-dac-biet/
next_url: /thtt/110/04-de-ra-ky-nay-110/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 110, tr. 7)</figcaption>
</figure>

## Bài 1/107

*Chứng minh rằng tích của $8$ số tự nhiên liên tiếp không thể là bình phương của một số tự nhiên.*

**Lời giải** *(của bạn Nguyễn Anh Tuấn, 12C trường Lê Quý Đôn, T.P. Hồ Chí Minh).*

Giả sử $N = n(n + 1)(n + 2)(n + 3)(n + 4)(n + 5)(n + 6)(n + 7)$, trong đó $n$ là một số tự nhiên bất kỳ. Chúng ta sẽ chứng minh $N$ không phải là số chính phương.

Ta có:

$$\begin{aligned}
N &= [n(n + 7)][(n + 1)(n + 6)][(n + 2)(n + 5)][(n + 3)(n + 4)] \\
  &= (n^2 + 7n)(n^2 + 7n + 6)(n^2 + 7n + 10)(n^2 + 7n + 12).
\end{aligned}$$

Đặt $m = n^2 + 7n$, $m$ nguyên dương, ta được:

$$N = m(m + 6)(m + 10)(m + 12) = (m^2 + 14m)^2 + 56m^2 + 720m.$$

Đặt $K = (m^2 + 14m)^2 + 2k(m^2 + 14m) + k^2 = (m^2 + 14m + k)^2$.

Xét hiệu $N - K = 2m^2(28 - k) + 4m(180 - 7k) - k^2$, ta được:

1) Khi $6 < m \le 8$, hay $n = 1$ (do $m = n^2 + 7n$), ta có $N - K > 0$ với $k = 24$, và $N - K < 0$ với $k = 25$; tức là khi $n = 1$ ta có

$$[(n^2 + 7n)^2 + 14(n^2 + 7n) + 24]^2 < N < [(n^2 + 7n)^2 + 14(n^2 + 7n) + 25]^2.$$

2) Khi $14 < m \le 30$, hay $n = 2, 3$ ta có $N - K > 0$ với $k = 26$, và $N - K < 0$ với $k = 27$; tức là khi $n = 2, 3$, ta có

$$[(n^2 + 7n)^2 + 14(n^2 + 7n) + 26]^2 < N < [(n^2 + 7n)^2 + 14(n^2 + 7n) + 27]^2.$$

3) Khi $m > 30$, hay $n > 3$, ta có $N - K > 0$ với $k = 27$, và $N - K < 0$ với $k = 28$; tức là khi $n > 3$ thì

$$[(n^2 + 7n)^2 + 14(n^2 + 7n) + 27]^2 < N < [(n^2 + 7n)^2 + 14(n^2 + 7n) + 28]^2.$$

Vậy $N$ không phải là một số chính phương với mọi số tự nhiên $n$.

**Nhận xét.** Bài này ít bạn có lời giải tốt. Một vài bạn do có những nhận xét sai nên lời giải thiếu chính xác. Chẳng hạn, có bạn nhận xét rằng: tích của $8$ số nguyên liên tiếp chỉ chia hết cho $2^7$ (mà không chia hết cho $2^8$). Điều này không phải bao giờ cũng đúng. Chúng ta có thể lấy rất nhiều phản ví dụ như: khi trong $8$ số nguyên liên tiếp có $1$ số chia hết cho $2^k$, $k \ge 4$, thì nhận xét trên là sai. Hoặc có bạn lại nói rằng: «tích của hai số chẵn liên tiếp phải chứa một số lẻ số thừa số $2$». Điều này cũng không đúng, ví dụ hai số $8$ và $10$.

*C. T.*

## Bài 2/107

*Tìm một số nguyên tố có $4$ chữ số $N = \overline{abcd}$ sao cho các số $\overline{ab}, \overline{ac}$ cũng là các số nguyên tố và $a, b, c, d$ liên hệ với nhau bởi đẳng thức*

$$b^2 = \overline{cd} + b - c. \tag{*}$$

**Lời giải.** Theo đề bài thì $b, c, d$ chỉ có thể là các số $1, 3, 7, 9$. Đẳng thức $(*)$ có thể viết lại dưới dạng:

$$b(b - 1) = \overline{cd} - c \quad \text{hay} \quad b(b - 1) = 9c + d.$$

Từ nhận xét trên ta có $9c + d \ge 10$, và do đó $b \ge 4$.

Vậy $b$ chỉ có thể là $7$ hoặc $9$.

Nếu $b = 7$ thì từ đẳng thức $42 = 9c + d$ suy ra $42 - d$ chia hết cho $9$, và do đó $d = 6$. Điều này không phù hợp với nhận xét đầu tiên trong lời giải.

Khi $b = 9$. Từ đẳng thức $72 = 9c + d$ suy ra $d$ chia hết cho $9$. Vì vậy $d = 9$, và tiếp theo đó ta được $c = 7$.

Như vậy $b = d = 9$ và $c = 7$ thỏa mãn các điều kiện của đề ra. Chúng ta còn phải tìm giá trị của $a$.

Theo đề bài, $\overline{ab}$ và $\overline{ac}$, tức là $\overline{a9}$ và $\overline{a7}$ là hai số nguyên tố. Ta có:

- Để $\overline{a9}$ là một số nguyên tố thì $a$ chỉ có thể là $1, 2, 5, 7, 8$.
- Để $\overline{a7}$ là một số nguyên tố thì $a$ chỉ có thể là $1, 3, 4, 6, 9$.

Do đó, để $\overline{a9}$ và $\overline{a7}$ là hai số nguyên tố thì $a$ chỉ có thể là $1$.

Vậy số nguyên tố phải tìm là $1979$.

*C. T.*

## Bài 3/107

*Tìm hai chữ số cuối cùng của số*

$$T = 1979^{1978^{1977^{\cdot^{\cdot^{\cdot^{1964}}}}}}.$$

**Lời giải.** Sau đây các chữ $a, b, c, \dots$ sẽ được ký hiệu là các số tự nhiên.

Nhận thấy rằng $1977 \equiv 1 \pmod{4}$. Vì vậy

$$D = 1977^{1976^{\cdot^{\cdot^{\cdot^{1964}}}}} \equiv 1 \pmod{4},$$

hay $D = 4a + 1$.

Ta có:

$$N = 1978^{4a+1} = (1978^4)^a \cdot 1978 = (10b + 6)^a \cdot 1978 = (10c + 6) \cdot 1978 = 10d + 8.$$

Do đó

$$\begin{aligned}
T &= 1979^N = (1980 - 1)^N \\
  &= 1980^N - C_N^1 1980^{N-1} + \dots + C_N^{N-2} 1980^2 - C_N^{N-1} 1980^1 + 1 \\
  &= 100n - N \cdot 1980 + 1 \\
  &= 100n - (10d + 8) \cdot 1980 + 1 \\
  &= 100m - 15840 + 1 \\
  &= 100m - 15839 \\
  &= 100k - 39 \\
  &= 100l + 61.
\end{aligned}$$

(Các $C_N^i$ là hệ số của nhị thức Niu-tơn).

Vậy $T$ có tận cùng là $61$.

## Bài 4/107

*Cho hình bình hành $ABCD$ và một điểm $O$ nằm trong hình bình hành đó. Các đường thẳng qua $O$ và song song với các cạnh của hình bình hành cắt $AB, BC, CD, DA$ theo thứ tự tại $M, N, P, Q$. Gọi $E$ là giao điểm của $BQ$ với $DM$, $F$ là giao điểm của $BP$ với $DN$. Tìm điều kiện ắt có và đủ để các điểm $E, O, F$ thẳng hàng.*

**Lời giải** *(của nhiều bạn).* Ta chứng minh các điểm $E, O, C$ thẳng hàng:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-03-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4/107: Hình bình hành ABCD, điểm O và các giao điểm E, F">
  <figcaption>Hình vẽ Bài 4/107</figcaption>
</figure>

Thật vậy, áp dụng định lý Mênêlauýt đối với tam giác $ABQ$ (cát tuyến $MED$), ta có

$$\frac{MA}{MB} \cdot \frac{EB}{EQ} \cdot \frac{DQ}{DA} = 1.$$

Nhưng $\dfrac{MA}{MB} = \dfrac{OQ}{ON}$ và $\dfrac{DQ}{DA} = \dfrac{CN}{CB}$, nên

$$\frac{OQ}{ON} \cdot \frac{EB}{EQ} \cdot \frac{CN}{CB} = 1.$$

Áp dụng định lý Mênêlauýt đảo đối với tam giác $BQN$ ta có $E, O, C$ thẳng hàng.

Chứng minh tương tự ta có $F, O, A$ thẳng hàng.

Vậy điều kiện ắt có và đủ để $E, O, F$ thẳng hàng là $A, O, C$ thẳng hàng, tức là $O$ nằm trên đường chéo $AC$ của hình bình hành.

## Bài 5/107

*Chứng minh rằng với mọi số tự nhiên $n$ ta có bất đẳng thức:*

$$\sqrt[n+1]{\frac{n + 1}{2}} \le \frac{1}{1^2} + \frac{1}{2^2} + \dots + \frac{1}{n^2} < 2.$$

**Lời giải** *(của bạn Phạm Hữu Đức, lớp 12C trường Bùi Thị Xuân, Nguyễn Anh Tuấn lớp 12 trường Lê Quí Đôn, thành phố Hồ Chí Minh; Nguyễn Trọng Thăng, lớp 9k trường cấp III Lê Quí Đôn, Hà Nội).*

Ta có:

$$\begin{aligned}
\frac{1}{1^2} + \frac{1}{2^2} + \dots + \frac{1}{n^2}
&\le 1 + \frac{1}{2 \cdot 1} + \dots + \frac{1}{n(n - 1)} \\
&= 1 + \left(\frac{1}{1} - \frac{1}{2}\right) + \dots + \left(\frac{1}{n - 1} - \frac{1}{n}\right) \\
&= 2 - \frac{1}{n} < 2.
\end{aligned}$$

Mặt khác

$$\begin{aligned}
\frac{1}{1^2} + \frac{1}{2^2} + \dots + \frac{1}{n^2}
&\ge 1 + \frac{1}{2 \cdot 3} + \dots + \frac{1}{n(n + 1)} \\
&= 1 + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{n} - \frac{1}{n + 1}\right) \\
&= 1 + \frac{1}{2} - \frac{1}{n + 1} = \frac{3n + 1}{2n + 2}.
\end{aligned}$$

Áp dụng bất đẳng thức Cô-si cho $n + 1$ số dương, trong đó $n$ số bằng $1$ và một số bằng $\dfrac{n + 1}{2}$, ta có

$$\sqrt[n+1]{\frac{n + 1}{2}} \le \frac{n + (n + 1)/2}{n + 1} = \frac{3n + 1}{2n + 2}.$$

(Dấu đẳng thức xảy ra khi và chỉ khi $n = 1$).

Vậy

$$\sqrt[n+1]{\frac{n + 1}{2}} \le \frac{3n + 1}{2n + 2} \le \frac{1}{1^2} + \frac{1}{2^2} + \dots + \frac{1}{n^2} < 2.$$

Bất đẳng thức ở đầu bài được chứng minh.

*T. T.*

## Bài 6/107

*Cho $a_1, a_2, \dots, a_n$ là các số thực dương. Chứng minh rằng*

$$a_1^{na_1} a_2^{na_2} \dots a_n^{na_n} \ge (a_1 a_2 \dots a_n)^{a_1 + a_2 + \dots + a_n}.$$

**Lời giải.** Bài này có nhiều cách giải. Dưới đây nêu hai cách giải tương đối gọn.

**Cách 1** *(của bạn Vũ Trọng Chính, Thuận Thành, Hà Bắc).*

Vì $a_1, a_2, \dots, a_n$ có vai trò như nhau nên ta có thể giả thiết rằng $a_1 \ge a_2 \ge \dots \ge a_n > 0$. Ta có

$$a_1^{a_1 - a_2} \ge a_2^{a_1 - a_2}$$

hay

$$a_1^{a_1} a_2^{a_2} \ge a_1^{a_2} a_2^{a_1}.$$

Tương tự ta có

$$\begin{aligned}
&a_1^{a_1} a_3^{a_3} \ge a_1^{a_3} a_3^{a_1}, \quad a_2^{a_2} a_3^{a_3} \ge a_2^{a_3} a_3^{a_2}, \dots, \\
&a_1^{a_1} a_n^{a_n} \ge a_1^{a_n} a_n^{a_1}, \quad a_2^{a_2} a_n^{a_n} \ge a_2^{a_n} a_n^{a_2}, \dots, \\
&a_{n-1}^{a_{n-1}} a_n^{a_n} \ge a_{n-1}^{a_n} a_n^{a_{n-1}}.
\end{aligned}$$

Nhân vế với vế các bất đẳng thức trên và đẳng thức

$$a_1^{a_1} a_2^{a_2} \dots a_n^{a_n} = a_1^{a_1} a_2^{a_2} \dots a_n^{a_n}$$

ta sẽ được bất đẳng thức cần chứng minh. (Dấu bằng chỉ xảy ra khi $a_1 = a_2 = \dots = a_n$).

**Cách 2** *(của bạn Nguyễn Đức Học, lớp 9c trường cấp 3 Lê Hồng Phong, Hà Nam Ninh và Dương Ngọc Tuấn, lớp 9T Thái Phiên, Hải Phòng).*

Giả sử $a_1 \ge a_2 \ge \dots \ge a_n > 0$.

Bất đẳng thức cần chứng minh tương đương với bất đẳng thức

$$\lg\left(a_1^{na_1} a_2^{na_2} \dots a_n^{na_n}\right) \ge \lg\left(a_1 a_2 \dots a_n\right)^{a_1 + \dots + a_n}$$

hay

$$\begin{aligned}
&n(a_1 \lg a_1 + a_2 \lg a_2 + \dots + a_n \lg a_n) \ge (a_1 + a_2 + \dots + a_n)(\lg a_1 + \lg a_2 + \dots + \lg a_n) \\
&\iff n(a_1 \lg a_1 + \dots + a_n \lg a_n) - (a_1 + \dots + a_n)(\lg a_1 + \dots + \lg a_n) \ge 0 \\
&\iff (a_1 - a_2)(\lg a_1 - \lg a_2) + \dots + (a_1 - a_n)(\lg a_1 - \lg a_n) \\
&\qquad + (a_2 - a_3)(\lg a_2 - \lg a_3) + \dots + (a_{n-1} - a_n)(\lg a_{n-1} - \lg a_n) \ge 0.
\end{aligned}$$

Từ giả thiết ở trên ta có

$$\lg a_1 \ge \lg a_2 \ge \dots \ge \lg a_n.$$

Vì vậy $(a_i - a_j)(\lg a_i - \lg a_j) \ge 0$ với mọi $i, j = 1, 2, \dots, n$.

Từ đó suy ra điều cần chứng minh.

*T. T.*

## Bài 7/107

*Giải phương trình*

$$\log_3(\sqrt[3]{x} + 5) = \log_2(\sqrt{x} - 4). \tag{1}$$

**Lời giải** *(của bạn Nguyễn Nam, 9D Hoàn Kiếm, Hà Nội).*

Đặt $\log_2(\sqrt{x} - 4) = y \Rightarrow x = (2^y + 4)^2$ $(*)$, phương trình trở thành

$$\begin{aligned}
&\log_3(\sqrt[3]{x} + 5) = y \\
\Rightarrow\;& 3^y = \sqrt[3]{x} + 5 = \sqrt[3]{(2^y + 4)^2} + 5 = \sqrt[3]{2^{2y} + 8 \cdot 2^y + 16} + 5 \\
\iff\;& 1 = \sqrt[3]{\left(\frac{2^2}{3^3}\right)^y + 8\left(\frac{2}{3^3}\right)^y + 16\left(\frac{1}{3^3}\right)^y} + 5\left(\frac{1}{3}\right)^y. \tag{2}
\end{aligned}$$

Ta thấy $y = 2$ là nghiệm của phương trình $(2)$. Đó là nghiệm duy nhất vì vế phải của $(2)$ là một hàm nghịch biến.

Thay vào $(*)$ ta được $x = 64$, thử lại thấy $x = 64$ là nghiệm của phương trình $(1)$.

Phương trình $(2)$ có nghiệm duy nhất nên $x = 64$ là nghiệm duy nhất của phương trình $(1)$.

## Bài 8/107

*Tìm nghiệm nguyên dương của hệ phương trình*

$$\begin{cases}
xy - x! + y = 1 \\
yz - y! + z = 1 \\
x^2 - 2y^2 + 2x - 4y = 2.
\end{cases}$$

**Lời giải** *(của bạn Vũ Đức Vinh, lớp 11C Lê Quí Đôn, thành phố Hồ Chí Minh và một số bạn khác).*

Vì $x$ nguyên dương nên phương trình thứ nhất tương đương với $y = \dfrac{x! + 1}{x + 1}$. Từ đây suy ra hoặc $x = 1$ hoặc $x$ chẵn, vì nếu $x$ lẻ $\ge 3$ thì $(x! + 1)$ là một số lẻ, còn $x + 1$ là một số chẵn nên $y$ không thể nguyên.

Tương tự, từ phương trình thứ hai suy ra hoặc $y = 1$ hoặc $y$ chẵn.

Nếu $x$ và $y$ đều chẵn thì vế trái của phương trình thứ ba sẽ là một bội số của $4$, nên không thể bằng $2$ được. Vậy chỉ còn phải xét hai khả năng: $x = 1, y$ chẵn, hoặc $y = 1, x$ chẵn.

Nếu $x = 1$ thì phương trình thứ ba trở thành $2y^2 + 4y - 1 = 0$, phương trình này không có nghiệm nguyên.

Nếu $y = 1$ thì phương trình thứ ba trở thành $x^2 + 2x - 8 = 0$, phương trình này có nghiệm $x = 2$ (không kể nghiệm âm). Thay $y = 1$ vào phương trình thứ hai ta được $z = 1$. Giá trị $x = 2, y = 1$ đúng là nghiệm của phương trình thứ nhất.

Tóm lại, hệ phương trình đã cho có một cặp nghiệm (nguyên dương) duy nhất là $x = 2$, $y = z = 1$.

*T. T.*

## Bài 9/107

*Qua đỉnh $D$ của một tứ giác phẳng $ABCD$ ta kẻ các đường thẳng $a \perp DA, b \perp DB, c \perp DC$. Các đường thẳng $a, b, c$ theo thứ tự cắt các đường thẳng $BC, CA, AB$ ở $A', B', C'$. Chứng minh rằng các điểm $A', B', C'$ nằm trên một đường thẳng.*

**Lời giải** *(của Nguyễn Thu Hương, 8I Chu Văn An, Hà Nội).* Ta tính tích:

$$P = \frac{A'B}{A'C} \cdot \frac{B'C}{B'A} \cdot \frac{C'A}{C'B}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-03-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9/107: Tứ giác ABCD và ba điểm thẳng hàng A', B', C'">
  <figcaption>Hình vẽ Bài 9/107</figcaption>
</figure>

Ta dễ chứng minh được:

$$\frac{A'B}{A'C} = \frac{\sin\widehat{BDA'}}{\sin\widehat{CDA'}} \cdot \frac{DB}{DC} \tag{1}$$

(hai vế đều bằng tỉ số diện tích hai tam giác $DBA'$ và $DCA'$). Và:

$$\frac{B'C}{B'A} = \frac{\sin\widehat{CDB'}}{\sin\widehat{ADB'}} \cdot \frac{DC}{DA}; \tag{2}$$

$$\frac{C'A}{C'B} = \frac{\sin\widehat{ADC'}}{\sin\widehat{BDC'}} \cdot \frac{DA}{DB}. \tag{3}$$

Từ $(1), (2), (3)$ suy ra

$$P = \frac{\sin\widehat{BDA'} \cdot \sin\widehat{CDB'} \cdot \sin\widehat{ADC'}}{\sin\widehat{CDA'} \cdot \sin\widehat{ADB'} \cdot \sin\widehat{BDC'}}.$$

Từ tính chất của các góc có các cạnh đôi một vuông góc suy ra:

$$\sin\widehat{BDA'} = \sin\widehat{ADB'}, \qquad \sin\widehat{CDB'} = \sin\widehat{BDC'}, \qquad \sin\widehat{ADC'} = \sin\widehat{CDA'}.$$

Vậy $P = 1$. Theo định lý Mênêlauýt đảo ta có $A', B', C'$ thẳng hàng.

## Bài 10/107

*Cho đa giác lồi $n$ cạnh nằm trong đường tròn bán kính $1$. Chứng minh rằng tồn tại ba điểm $A, B, C$ là đỉnh của đa giác sao cho diện tích tam giác $ABC$ không vượt quá $4\pi^3 / n^3$.*

**Lời giải** *(của bạn Quỳnh Nguyên, 88 Cầu Đất, Hải Phòng).*

Giả sử đa giác $A_1A_2\dots A_n$ đã cho có các cạnh là $a_1, a_2, \dots, a_n$; còn $\alpha_1, \alpha_2, \dots, \alpha_n$ là các góc ngoài tương ứng. Giả sử $S_i$ là diện tích tam giác có hai cạnh $a_i, a_{i+1}$ ($i = 1, 2, \dots, n - 1$). Và $S_n$ là diện tích tam giác có hai cạnh $a_n, a_1$.

Ta có

$$\begin{aligned}
2S_i &= a_i a_{i+1} \sin\alpha_i, \quad (i = 1, 2, \dots, n - 1), \\
2S_n &= a_n a_1 \sin\alpha_n.
\end{aligned}$$

Giả sử $S$ là diện tích nhỏ nhất trong các tam giác nói trên, khi đó với mọi $i = 1, 2, \dots, n - 1$ thì $2S \le a_i a_{i+1} \sin\alpha_i$ và $2S \le a_n a_1 \sin\alpha_n$. Vậy

$$(2S)^n \le \prod_{i=1}^n a_i^2 \prod_{i=1}^n \sin\alpha_i$$

$$\Rightarrow 2S \le \left(\prod_{i=1}^n a_i\right)^{2/n} \left(\prod_{i=1}^n \sin\alpha_i\right)^{1/n}. \tag{1}$$

Nhưng theo bất đẳng thức Cô-si:

$$\left(\prod_{i=1}^n a_i\right)^{1/n} \le \frac{1}{n}\sum_{i=1}^n a_i, \qquad \left(\prod_{i=1}^n \sin\alpha_i\right)^{1/n} \le \frac{1}{n}\sum_{i=1}^n \sin\alpha_i,$$

nên từ $(1)$ suy ra

$$2S \le \left(\frac{1}{n}\sum_{i=1}^n a_i\right)^2 \cdot \frac{1}{n}\sum_{i=1}^n \sin\alpha_i. \tag{2}$$

Gọi $(c)$ là đường tròn cùng tâm với đường tròn bán kính $1$ nhỏ nhất mà có thể chứa trọn đa giác đã cho. Các đường thẳng kẻ qua tâm $O$ và các đỉnh $A_i$ cắt $(c)$ tương ứng tại $A'_i$ (có ít nhất một $A'_i$ trùng với $A_i$) (hình vẽ). Ta có:

$$\text{Chu vi } A_1A_2\dots A_n < \text{chu vi đường tròn } (c) \le 2\pi$$

tức là

$$\sum_{i=1}^n a_i < 2\pi. \tag{3}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-03-bai10.svg' | relative_url }}" alt="Hình vẽ Bài 10/107: Đa giác lồi A1A2...An nằm trong đường tròn (c) tâm O">
  <figcaption>Hình vẽ Bài 10/107</figcaption>
</figure>

Mặt khác

$$\sum_{i=1}^n \sin\alpha_i < \sum_{i=1}^n \alpha_i = 2\pi. \tag{4}$$

Từ $(2), (3), (4)$ ta có

$$2S < \left(\frac{2\pi}{n}\right)^2 \left(\frac{2\pi}{n}\right) = \frac{8\pi^3}{n^3}.$$

Vậy $S < \dfrac{4\pi^3}{n^3}$ (đ.p.c.m).
