---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/529 – T12/529, L1/529 – L2/529)"
slug: "07-giai-bai-ky-truoc-529"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 533
month: 11
year: 2021
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/533/07-giai-bai-ky-truoc-529/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước — Số 533">
</figure>

## Bài T1/529

*Cho $A = \dfrac{1 \cdot 2022 + 2 \cdot 2021 + 3 \cdot 2020 + \dots + 2022 \cdot 1}{2^2 + 6^3 + 12^4 + \dots + (k(k + 1))^{k+1} + \dots + 4090506^{2023}}$. Hãy so sánh $A$ với $\dfrac{1}{2}$.*

**Lời giải.** Đặt tử số của phân số đã cho là $B$ và mẫu số của nó là $C$. Ta sẽ chứng tỏ rằng: $A = \dfrac{B}{C} < \dfrac{1}{2}$, tức là $2B < C$.

**Cách 1.** Tổng $B = 1 \cdot 2022 + 2 \cdot 2021 + \dots + 1011 \cdot 1012 + 1012 \cdot 1011 + \dots + 2022 \cdot 1$ có tất cả $2022$ số hạng, mỗi số hạng là tích hai số nguyên $x \cdot y = y \cdot x$ với $1 \le x \le 1011$ và $1012 \le y \le 2022$, và có số hạng nhỏ hơn $1011 \cdot 2022$, nên $B < 2022(1011 \cdot 2022) = 1011 \cdot 2022^2$, hay là $2B < 2022 \cdot 2022^2 = 2022^3\ (*)$. Dễ thấy mẫu số $C > 4090506^{2023} = (2022 \cdot 2023)^{2023} = 2022^{2023} \cdot 2023^{2023}\ (**)$.

Từ $(*)$ và $(**)$ có $2B < C$. Chính xác hơn có:
$$A = \frac{B}{C} < \frac{2022^3}{2 \cdot 2022^{2023} \cdot 2023^{2023}} = \frac{1}{2} \cdot \frac{1}{2022^{2020} \cdot 2023^{2023}} < \frac{1}{2}.$$

**Cách 2.** Xét trường hợp tất cả các số mũ ở mỗi số hạng của mẫu số đều bằng $1$ thì
$$C > D = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + k(k + 1) + \dots + 2022 \cdot 2023.$$
Coi mỗi số hạng $x \cdot y$ trong tổng $B$ là tổng của $x$ số đều bằng $y$, chẳng hạn
$$1 \cdot 2022 + 2 \cdot 2021 + 3 \cdot 2020 = 2022 + 2021 + 2021 + 2020 + 2020 + 2020$$
thì
$$B = 1 \cdot 2022 + 2 \cdot 2021 + \dots + 1011 \cdot 1012 + 1012 \cdot 1011 + \dots + 2022 \cdot 1 = 1 + (1 + 2) + (1 + 2 + 3) + \dots + (1 + 2 + 3 + \dots + 2021 + 2022)$$
và sử dụng công thức tính tổng các số tự nhiên từ $1$ đến $n$ là $1 + 2 + 3 + \dots + n = \dfrac{n(n + 1)}{2}$, ta có:
$$2B = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + k(k + 1) + \dots + 2022 \cdot 2023 = D < C \quad (\text{đpcm}).$$

*Nhận xét.* Một số bạn viết nhầm dấu lớn hơn, nhỏ hơn; một số bạn tính nhầm số các số hạng của tổng. Biểu dương các bạn có lời giải đúng đến từ Hà Nội, Hưng Yên, Nghệ An. — *Nguyễn Việt Hải*

## Bài T2/529

*Cho tam giác $ABC$ cân tại $A$. Lấy hai điểm phân biệt $M, N$ bên trong tam giác sao cho $AM = CN,\ BM = AN$. Đường thẳng $BM$ cắt $AN$ tại $E$, $CN$ cắt $AM$ tại $F$. Chứng minh $AE = AF$.*

**Lời giải** *(của bạn Nguyễn Ngọc Diệp và bạn Nguyễn Thái Hoàng Anh)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/529: Tam giác ABC cân tại A với hai điểm M, N bên trong">
</figure>

Các bạn nhận xét là đầu bài ra sai. Trong trường hợp tổng quát, có thể thấy nói chung rằng $AE \ne AF$. Khẳng định bài toán đúng khi cho $AM = CN = BM = AN$ do tính đối xứng qua trục đối xứng (qua $A$) của tam giác.

*Nhận xét.* Chỉ hai bạn gửi lời giải và có lời giải đúng: Nguyễn Thái Hoàng Anh (7B, THCS Lý Nhật Quang, Đô Lương, Nghệ An) và Nguyễn Ngọc Diệp (7B3, THCS xã Pom Lót, huyện Điện Biên, Điện Biên). — *Vũ Đình Hòa*

## Bài T3/529

*Cho các số thực $x, y, z$ thỏa mãn $x \ge 1,\ y \ge 2,\ z \ge 3$. Chứng minh rằng:*
$$x^2 + y^2 + z^2 + xy + yz + zx + 25 \ge 7x + 8y + 9z.$$

**Lời giải.** Đặt $x = 1 + a;\ y = 2 + b;\ z = 3 + c$, trong đó $a, b, c$ là các số thực không âm (do $x \ge 1,\ y \ge 2,\ z \ge 3$). Ta có:
$$\begin{aligned}
x^2 + y^2 + z^2 + xy + yz + zx + 25 - 7x - 8y - 9z &= (1 + a)^2 + (2 + b)^2 + (3 + c)^2 + (1 + a)(2 + b) \\
&\quad + (2 + b)(3 + c) + (3 + c)(1 + a) + 25 - 7(1 + a) - 8(2 + b) - 9(3 + c) \\
&= a^2 + b^2 + c^2 + ab + bc + ca \ge 0.
\end{aligned}$$
Suy ra: $x^2 + y^2 + z^2 + xy + yz + zx + 25 \ge 7x + 8y + 9z$.

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 0 \Leftrightarrow x = 1,\ y = 2,\ z = 3$. Khẳng định của bài toán đã được chứng minh.

*Nhận xét.* Bản chất của bài toán được lộ ra khi ta đổi tham số từ $x, y, z$ sang $a, b, c$. Hoan nghênh các bạn học sinh có lời giải đúng đến từ Phú Thọ, Điện Biên, Hà Nội, Hưng Yên, Thanh Hóa, Hà Tĩnh, Vĩnh Long. — *Nguyễn Minh Đức*

## Bài T4/529

*Cho tam giác $ABC$ vuông tại $A$ và đường cao $AH$. Trên tia $HC$ lấy điểm $D$ sao cho $HD = HA$. Trên tia $AB$ lấy điểm $E$ sao cho $AE = AC$. Chứng minh khoảng cách từ $E$ đến $BC$ thì bằng $DC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/529: Tam giác ABC vuông tại A, đường cao AH">
</figure>

Hạ $EF \perp BC$ tại $F$. Ta cần chứng minh $EF = CD$. Theo giả thiết $HD = HA$ và $AE = AC$ nên các tam giác $HAD, AEC$ vuông cân, do đó $\widehat{AEC} = \widehat{ADH} = 45^\circ$.

**Cách 1.** Ta có $\widehat{CAE} = \widehat{CFE} = 90^\circ$ nên tứ giác $ACEF$ nội tiếp. Suy ra:
$$\widehat{AFC} = \widehat{AEC} = 45^\circ \Rightarrow \widehat{ADH} = \widehat{AFH} = 45^\circ.$$
Vậy tam giác $ADF$ vuông cân tại $A$, suy ra $AF = AD$ và $\widehat{FAE} = \widehat{DAC} = 90^\circ - \widehat{BAD}$. Từ đó suy ra $\triangle FAE = \triangle DAC$ (c.g.c). Do đó $EF = CD$.

**Cách 2.** Giả sử $AB < AC$. Trường hợp $AB > AC$ làm tương tự. Dễ thấy $\triangle FEB \sim \triangle HAB$, ta có: $\dfrac{EF}{AH} = \dfrac{EB}{AB}\ (1)$;
$\triangle HCA \sim \triangle HAB$, ta có: $\dfrac{AC}{AB} = \dfrac{HC}{HA}$. Suy ra:
$$\frac{AB + EB}{AB} = \frac{HD + CD}{AH} \Leftrightarrow \frac{EB}{AB} = \frac{CD}{AH} \quad (2).$$
Từ $(1), (2)$ suy ra $\dfrac{EF}{AH} = \dfrac{CD}{AH}$ hay $EF = CD$.

*Nhận xét.* Các bạn tham gia đều cho lời giải đúng (Thanh Hóa, Nghệ An, Điện Biên, Phú Thọ, Vĩnh Long). — *Nguyễn Thanh Hồng*

## Bài T5/529

*Giải phương trình $8x^4 + 32x^3 + 32x^2 - x - 3 = 0$.*

**Lời giải.** Phương trình đã cho tương đương với:
$$4x^2(2x^2 + 3x - 1) + 10x(2x^2 + 3x - 1) + 3(2x^2 + 3x - 1) = 0$$
$$\Leftrightarrow (2x^2 + 3x - 1)(4x^2 + 10x + 3) = 0 \Leftrightarrow \left[\begin{array}{l} 2x^2 + 3x - 1 = 0 \\ 4x^2 + 10x + 3 = 0 \end{array}\right.$$
Ta có: $2x^2 + 3x - 1 = 0 \Leftrightarrow x = \dfrac{-3 \pm \sqrt{17}}{4}$; $4x^2 + 10x + 3 = 0 \Leftrightarrow x = \dfrac{-5 \pm \sqrt{13}}{4}$.

Vậy phương trình có tập hợp nghiệm là $\left\{\dfrac{-3 - \sqrt{17}}{4};\ \dfrac{-3 + \sqrt{17}}{4};\ \dfrac{-5 - \sqrt{13}}{4};\ \dfrac{-5 + \sqrt{13}}{4}\right\}$.

*Nhận xét.* Điều then chốt của lời giải là biến đổi phương trình về dạng tích $(2x^2 + 3x - 1)(4x^2 + 10x + 3) = 0$. Tuyên dương các bạn có bài giải tốt đến từ Nghệ An, Phú Thọ, Hà Nội, Hưng Yên, Điện Biên, Thanh Hóa, Hà Tĩnh. — *Nguyễn Anh Dũng*

## Bài T6/529

*Cho tam giác $ABC$ có $BC = a,\ CA = b,\ AB = c$. Chứng minh rằng*
$$3(a^3 + b^3 + c^3) + 4abc \ge \frac{13}{27}(a + b + c)^3.$$

**Lời giải.**

**Cách 1.** Ta có:
$$\begin{aligned}
3(a^3 + b^3 + c^3) + 4abc \ge \frac{13}{27}(a + b + c)^3 \quad (1) &\Leftrightarrow 81(a^3 + b^3 + c^3) + 108abc \ge 13(a + b + c)^3 \\
&\Leftrightarrow 68(a^3 + b^3 + c^3) + 30abc \ge 39(a^2 b + ab^2 + a^2 c + ac^2 + b^2 c + bc^2) \\
&\Leftrightarrow (34a + 34b - 5c)(a - b)^2 + (34b + 34c - 5a)(b - c)^2 + (34c + 34a - 5b)(c - a)^2 \ge 0 \quad (2).
\end{aligned}$$
Vì $a, b, c$ là ba cạnh của tam giác nên $a, b, c > 0$ và $a + b > c,\ b + c > a,\ c + a > b$, do đó:
$$34a + 34b - 5c > 5(a + b - c) > 0;\quad 34b + 34c - 5a > 5(b + c - a) > 0;\quad 34c + 34a - 5b > 5(c + a - b) > 0.$$
Do đó bất đẳng thức $(2)$ luôn đúng. Đẳng thức xảy ra khi $a = b = c$, tức là tam giác $ABC$ đều.

**Cách 2.** Theo bất đẳng thức Cauchy, ta có:
$$(b + c - a)(c + a - b) \le \left(\frac{b + c - a + c + a - b}{2}\right)^2 = c^2 \quad (1).$$
Tương tự: $(c + a - b)(a + b - c) \le a^2\ (2)$; $(a + b - c)(b + c - a) \le b^2\ (3)$.
Nhân theo vế $(1), (2), (3)$ suy ra $(b + c - a)(c + a - b)(a + b - c) \le abc$
$$\Leftrightarrow a^3 + b^3 + c^3 + 5abc \ge (a + b)(b + c)(c + a) \Leftrightarrow 4(a^3 + b^3 + c^3) + 15abc \ge (a + b + c)^3$$
$$\Leftrightarrow 3(a^3 + b^3 + c^3) + \frac{45}{4}abc \ge \frac{3}{4}(a + b + c)^3 \quad (4).$$
Áp dụng bất đẳng thức Cauchy: $a + b + c \ge 3\sqrt[3]{abc} \Leftrightarrow (a + b + c)^3 \ge 27abc$. Suy ra:
$$\frac{3}{4}(a + b + c)^3 = \frac{13}{27}(a + b + c)^3 + \frac{29}{108}(a + b + c)^3 \ge \frac{13}{27}(a + b + c)^3 + \frac{29}{4}abc \quad (5).$$
Từ $(4)$ và $(5)$ suy ra $3(a^3 + b^3 + c^3) + 4abc \ge \dfrac{13}{27}(a + b + c)^3$ (đpcm). Đẳng thức xảy ra khi tam giác $ABC$ đều.

*Nhận xét.* Nhiều bạn đã sử dụng BĐT Schur cho ba cạnh tam giác nhưng cần chứng minh trước khi dùng. Tuyên dương các bạn có lời giải tốt (Hà Tĩnh, Hà Nội, Hưng Yên, Quảng Bình, Nghệ An, Thừa Thiên - Huế). — *Phạm Thị Bạch Ngọc*

## Bài T7/529

*Chứng minh rằng tồn tại vô số cặp số nguyên dương $(x; y)$ sao cho $(x + 1)(x^4 + 1) \vdots y$ và $(y + 1)(y^4 + 1) \vdots x\ (*)$.*

**Lời giải.**

**Cách 1.** Nhận thấy rằng nếu cặp $(x; y)$ thỏa mãn $(*)$ thì $(x; y) = 1$. Thật vậy, đặt $(x; y) = d$ thì $d \mid x^5 + x^4 + x$ và $d \mid y$, mà $y \mid x^5 + x^4 + x + 1$ nên $d \mid 1$. Vậy $d = 1$.

Dễ thấy cặp $(x_1; y_1) = (3; 2)$ thỏa mãn $(*)$. Ta xây dựng cặp $(x_{n+1}; y_{n+1})$ thỏa mãn $x_{n+1} + y_{n+1} > x_n + y_n$. Xét cặp $(x; y) = (x_n; y_n)$ thỏa mãn $(*)$ với $x_n > y_n$. Ta chứng minh cặp $(x_{n+1}; y_{n+1})$ với $x_{n+1} = x_n,\ y_{n+1} = \dfrac{(x_n + 1)(x_n^4 + 1)}{y_n} > y_n$ cũng thỏa mãn $(*)$. Thật vậy:
- $(x_{n+1} + 1)(x_{n+1}^4 + 1) = (x_n + 1)(x_n^4 + 1) \vdots y_{n+1}$.
- $(y_{n+1} + 1)(y_{n+1}^4 + 1) = \dfrac{\bigl[(x_n + 1)(x_n^4 + 1) + y_n\bigr]\bigl[(x_n + 1)^4(x_n^4 + 1)^4 + y_n^4\bigr]}{y_n^5}$.
  Ta có tử số $\equiv (y_n + 1)(y_n^4 + 1) \equiv 0 \pmod{x_n}$. Mà $(x_n; y_n) = 1$ nên $(y_{n+1} + 1)(y_{n+1}^4 + 1) \vdots x_{n+1}$. Do đó tồn tại vô hạn các cặp $(x; y)$ thỏa mãn $(*)$.

**Cách 2.** Xét bài toán tổng quát: *Cho $P(x) = x^n + a_{n-1}x^{n-1} + \dots + a_1 x + 1\ (n \ge 2)$ là đa thức với hệ số nguyên dương và $a_k = a_{n-k}$ với $k = 1, 2, \dots, n - 1$. Chứng minh rằng tồn tại vô số cặp số $(x; y)$ sao cho $P(x) \vdots y$ và $P(y) \vdots x\ (**)$.*

Dễ thấy cặp $(1; P(1))$ thỏa mãn $(**)$. Xét cặp $(x; y)$ thỏa mãn $(**)$ mà $x < y$ và $(x; y) = 1$. Ta chứng minh cặp $\left(y; \dfrac{P(y)}{x}\right)$ cũng thỏa mãn $(**)$. Vì $P(y)$ dương và $P(y) \vdots \dfrac{P(y)}{x}$ nên ta cần chứng minh $P\left(\dfrac{P(y)}{x}\right) \vdots y$. Ta có:
$$P\left(\frac{P(y)}{x}\right) = \frac{1}{x^n}\Bigl[(P(y))^n + a_{n-1}(P(y))^{n-1}x + \dots + a_1 P(y)x^{n-1} + x^n\Bigr].$$
Do $a_k = a_{n-k}$ và $P(y) \equiv 1 \pmod y$ nên $x^n P\left(\dfrac{P(y)}{x}\right) \equiv P(x) \equiv 0 \pmod y \Rightarrow P\left(\dfrac{P(y)}{x}\right) \equiv 0 \pmod y$ (vì $(x; y) = 1$). Mặt khác $\dfrac{P(y)}{x} > \dfrac{y^2}{x} > y$, suy ra tồn tại vô số cặp $(x; y)$ thỏa mãn $(**)$. Chọn $P(x) = x^5 + x^4 + x + 1 = (x + 1)(x^4 + 1)$ ta có điều phải chứng minh.

*Nhận xét.* Lời giải 1 là của bạn Trần Văn Quân (12 Toán 1, THPT chuyên Hưng Yên); lời giải 2 của bạn Hoàng Đức Nguyên (GV THPT chuyên ĐHSP Hà Nội, tác giả đề toán). Bạn Phạm Ngọc Long (THPT chuyên Quốc học Huế) cũng có lời giải đúng. — *Trần Hữu Nam*

## Bài T8/529

*Cho tam giác đều $ABC$ cạnh $a$, nội tiếp đường tròn $(O)$. Một điểm $M$ di động trên đường tròn $(O)$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{16}MA^8 + MB^8 + MC^8$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/529: Tam giác đều ABC nội tiếp (O) và điểm M, M1 đối xứng qua OC">
</figure>

- Với $M$ thuộc cung $\stackrel{\frown}{AC}$ không chứa $B$ ($M$ khác $A, C$). Gọi $M_1$ là điểm đối xứng của $M$ qua $OC$ thì $M_1$ thuộc cung $\stackrel{\frown}{BC}$ không chứa $A$. Khi đó $M_1 B = MA;\ M_1 A = MB;\ M_1 C = MC$. Ta thấy $M_1 A > M_1 B$, do đó
$$\left(\frac{1}{16}MA^8 + MB^8 + MC^8\right) - \left(\frac{1}{16}M_1 A^8 + M_1 B^8 + M_1 C^8\right) = \frac{15}{16}(M_1 A^8 - M_1 B^8) > 0.$$
Từ đó $P$ không đạt giá trị nhỏ nhất khi $M$ thuộc cung $\stackrel{\frown}{AC}$ không chứa $B$. Lập luận tương tự ta thấy $P$ cũng không đạt GTNN khi $M$ thuộc cung $\stackrel{\frown}{AB}$ không chứa $C$.

- Với $M$ thuộc cung $\stackrel{\frown}{BC}$ không chứa $A$ ($M$ khác $B, C$). Áp dụng định lý Ptolemy cho tứ giác nội tiếp $ABMC$ ta có $MA \cdot BC = MB \cdot CA + MC \cdot AB \Rightarrow MA = MB + MC$.
Sử dụng định lý hàm số côsin cho tam giác $MBC$ ta được $MB^2 + MC^2 - 2MB \cdot MC \cos\widehat{BMC} = BC^2 \Rightarrow MB^2 + MC^2 + MB \cdot MC = a^2$.
$$\Rightarrow MA^4 + MB^4 + MC^4 = (MB + MC)^4 + MB^4 + MC^4 = 2(MB^2 + MB \cdot MC + MC^2)^2 = 2a^4.$$
Áp dụng bất đẳng thức Schwarz ta có:
$$P = \frac{1}{16}MA^8 + MB^8 + MC^8 \ge \frac{(MA^4 + MB^4 + MC^4)^2}{16 + 1 + 1} = \frac{2}{9}a^8.$$
Đẳng thức xảy ra khi và chỉ khi $MA = MB + MC$ và $\dfrac{MA}{2} = MB = MC$, lúc này $M$ là điểm chính giữa của cung $\stackrel{\frown}{BC}$ không chứa $A$.

- Với $M \equiv A$ thì $P = 2a^8$; $M \equiv B$ hoặc $M \equiv C$ thì $P = \dfrac{17}{16}a^8$.

Vậy giá trị nhỏ nhất của biểu thức $P$ là $\dfrac{2}{9}a^8$.

*Nhận xét.* Một số bạn chưa chỉ ra được khi $M$ thuộc cung $\stackrel{\frown}{AC}$ không chứa $B$ hay cung $\stackrel{\frown}{AB}$ không chứa $C$ thì $P$ không đạt GTNN. Biểu dương các bạn có lời giải tốt (Hà Nội, Hưng Yên, Hà Tĩnh, Thừa Thiên - Huế). — *Hồ Quang Vinh*

## Bài T9/529

*Cho tam giác $ABC$ có số đo các góc $A, B, C$ lập thành cấp số nhân công bội $q = 2$; $R$ là bán kính đường tròn ngoại tiếp tam giác; số đo độ dài các trung tuyến $m_a, m_b, m_c$ của tam giác là các hệ số của phương trình $x^3 + m_a x^2 + m_b x + m_c = 0\ (1)$. Chứng minh rằng nếu $x_0$ là nghiệm của phương trình $(1)$ thì $x_0^2 < \dfrac{21R^2 + 4}{4}$.*

**Lời giải.** Trước tiên ta chứng minh bổ đề sau.

**Bổ đề.** $\sin^2 \dfrac{\pi}{7} + \sin^2 \dfrac{2\pi}{7} + \sin^2 \dfrac{4\pi}{7} = \dfrac{7}{4}$.

*Chứng minh.* Ta có:
$$\sin^2 \frac{\pi}{7} + \sin^2 \frac{2\pi}{7} + \sin^2 \frac{4\pi}{7} = \frac{3}{2} - \frac{\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{8\pi}{7}}{2}.$$
Do $\sin\dfrac{9\pi}{7} = \sin\left(2\pi - \dfrac{5\pi}{7}\right) = -\sin\dfrac{5\pi}{7}$ nên
$$\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{8\pi}{7} = \frac{\left(\sin\frac{3\pi}{7} - \sin\frac{\pi}{7}\right) + \left(\sin\frac{5\pi}{7} - \sin\frac{3\pi}{7}\right) + \left(\sin\frac{9\pi}{7} - \sin\frac{7\pi}{7}\right)}{2\sin\frac{\pi}{7}} = -\frac{1}{2}.$$
Suy ra $\sin^2\dfrac{\pi}{7} + \sin^2\dfrac{2\pi}{7} + \sin^2\dfrac{4\pi}{7} = \dfrac{3}{2} - \dfrac{-1/2}{2} = \dfrac{7}{4}$.

Gọi $A$ là góc nhỏ nhất. Vì $A, B, C$ lập thành cấp số nhân công bội $q = 2$ nên $B = 2A,\ C = 4A \Rightarrow 7A = \pi \Rightarrow A = \dfrac{\pi}{7},\ B = \dfrac{2\pi}{7},\ C = \dfrac{4\pi}{7}$.

Theo công thức đường trung tuyến, cộng vế với vế ba đẳng thức ta được:
$$m_a^2 + m_b^2 + m_c^2 = \frac{3}{4}(a^2 + b^2 + c^2) = 3R^2(\sin^2 A + \sin^2 B + \sin^2 C) = 3R^2\left(\sin^2\frac{\pi}{7} + \sin^2\frac{2\pi}{7} + \sin^2\frac{4\pi}{7}\right) = \frac{21}{4}R^2.$$
Vì $x_0$ là nghiệm của phương trình $(1)$ nên $x_0^3 = -(m_a x_0^2 + m_b x_0 + m_c) \Rightarrow x_0^6 = (m_a x_0^2 + m_b x_0 + m_c)^2$. Áp dụng bất đẳng thức Bunyakovsky:
$$x_0^6 \le (m_a^2 + m_b^2 + m_c^2)(x_0^4 + x_0^2 + 1).$$
Suy ra $\dfrac{21R^2}{4} = m_a^2 + m_b^2 + m_c^2 \ge \dfrac{x_0^6}{x_0^4 + x_0^2 + 1} = x_0^2 - 1 + \dfrac{1}{x_0^4 + x_0^2 + 1} > x_0^2 - 1$, hay $x_0^2 < \dfrac{21R^2 + 4}{4}$.

*Nhận xét.* Chỉ có 4 bạn nộp bài và cơ bản làm đúng (Bình Định, Hà Nội, Hưng Yên, Thừa Thiên - Huế). — *Tạ Duy Phượng*

## Bài T10/529

*Giải phương trình nghiệm nguyên dương $x^2 + y^2 = 19^{5^{1980^4} + 2021}(6 - z)$.*

**Lời giải** *(của bạn Phan Vĩnh Tiến, 11QT3, THPT Duy Tân, Phú Yên)*.

**Bổ đề.** Cho hai số nguyên dương $x, y$ và $p$ là số nguyên tố $p = 4k + 3$. Khi đó nếu $p \mid x^2 + y^2$ thì $p \mid x$ và $p \mid y$.

*Chứng minh.* Phản chứng. Giả sử trái lại, cả $x$ và $y$ không chia hết cho $p$. Theo định lý Fermat nhỏ theo modulo $p$:
$$x^{p-1} \equiv y^{p-1} \equiv 1 \Rightarrow x^{4k+2} \equiv y^{4k+2} \equiv 1 \Rightarrow (x^2)^{2k+1} + (y^2)^{2k+1} \equiv 2.$$
Mà $p \mid x^2 + y^2 \mid (x^2)^{2k+1} + (y^2)^{2k+1} \equiv 2 \Rightarrow p = 2$, mâu thuẫn. Bổ đề được chứng minh.

Trở lại bài toán. Ta có $19 \mid x^2 + y^2$, vì $19$ là số nguyên tố dạng $4k + 3$ nên theo bổ đề: $19 \mid x,\ 19 \mid y$.

Đặt $x = 19x_1,\ y = 19y_1,\ n = \dfrac{5^{1980^4} + 2021}{2} \Rightarrow x_1^2 + y_1^2 = 19^{2n-2}(6 - z)$. Tiếp tục như vậy sau $n$ bước dẫn đến $x_n^2 + y_n^2 = 6 - z$ với $x = 19^n x_n,\ y = 19^n y_n$. Bằng cách thử trực tiếp ta được:
- $x_n = 1,\ y_n = 1,\ z = 4$;
- $x_n = 2,\ y_n = 1,\ z = 1$;
- $x_n = 1,\ y_n = 2,\ z = 1$.

Từ đó phương trình đã cho có $3$ nghiệm nguyên dương $(x, y, z)$ là $(19^n, 19^n, 4);\ (2 \cdot 19^n, 19^n, 1);\ (19^n, 2 \cdot 19^n, 1)$ ở đó $n = \dfrac{5^{1980^4} + 2021}{2}$.

*Nhận xét.* Ngoài bạn Tiến, có 8 bạn tham gia giải bài toán này, 1 bạn có lời giải chưa hoàn chỉnh, 7 bạn kết luận phương trình không có nghiệm nguyên dương. — *Đặng Hùng Thắng*

## Bài T11/529

*Cho hàm số $f : \mathbb{R} \to S$ với $S$ là một tập bị chặn thỏa mãn $f^2(0) + f(0) = 0$ và*
$$|f(x + y^2 + z^3) - f(x) - f^2(y) - f^3(z)| \le \frac{1}{2} \quad (1)$$
*với mọi $x, y, z \in \mathbb{R}$. Chứng minh $|f(x) - f(-x)| \le 2$ với mọi $x \in \mathbb{R}$.*

**Lời giải.** Thay $x = y = 0$ vào $(1)$ ta được $|f(z^3) - f^3(z)| \le \dfrac{1}{2},\ \forall z \in \mathbb{R}\ (2)$. Từ giả thiết $f^2(0) + f(0) = 0$, suy ra $f(0) = -1$ hoặc $f(0) = 0$.

- **Trường hợp khi $f(0) = -1$.** Thay $x = z = 0$ vào $(1)$, ta được $|f(y^2) - f^2(y) + 2| \le \dfrac{1}{2},\ \forall y \in \mathbb{R}$. Suy ra $|f^2(y) - f^2(-y)| \le 1,\ \forall y \in \mathbb{R}\ (3)$.
  Thay $y = 0$ vào $(1)$: $|f(x + z^3) - f(x) - f^3(z) - 1| \le \dfrac{1}{2},\ \forall x, z \in \mathbb{R}\ (4)$.
  Cộng theo vế $(2)$ và $(4)$ ta được $|f(x + z^3) - f(x) - f(z^3) - 1| \le 1,\ \forall x, z \in \mathbb{R}$, hay $|f(x + z) - f(x) - f(z) - 1| \le 1,\ \forall x, z \in \mathbb{R}$.
  Vậy nên $|-f(x) - f(-x) - 2| \le 1,\ \forall x \in \mathbb{R}$. Suy ra $|f(x) + f(-x)| \ge 2 - |-f(x) - f(-x) - 2| \ge 1,\ \forall x \in \mathbb{R}$. Kết hợp với $(3)$ ta thu được $|f(x) - f(-x)| \le 1,\ \forall x \in \mathbb{R}$.

- **Trường hợp khi $f(0) = 0$.** Thay $y = 0$ vào $(1)$ ta được $|f(x + z^3) - f(x) - f^3(z)| \le \dfrac{1}{2},\ \forall x, z \in \mathbb{R}$. Suy ra $|f(x + z^3) - f(x) - f(z^3)| \le 1 \Rightarrow |f(x + y) - f(x) - f(y)| \le 1,\ \forall x, y \in \mathbb{R}$.
  Cho $y = x$: $|f(2x) - 2f(x)| \le 1 \Leftrightarrow \left|\dfrac{1}{2}f(2x) - f(x)\right| \le \dfrac{1}{2},\ \forall x \in \mathbb{R}$.
  Thay $x$ bởi $2x$ và chia cho $2$: $\left|\dfrac{1}{4}f(2^2 x) - \dfrac{1}{2}f(2x)\right| \le \dfrac{1}{2^2}$, suy ra $\left|\dfrac{1}{4}f(2^2 x) - f(x)\right| \le 1 - 2^{-2}$.
  Bằng quy nạp theo $l \in \mathbb{N}$: $\left|\dfrac{1}{2^l}f(2^l x) - f(x)\right| \le 1 - 2^{-l},\ \forall x \in \mathbb{R}$.
  Cho $l \to +\infty$ ta được $|f(x)| \le 1,\ \forall x \in \mathbb{R}$ (do $f$ bị chặn và $2^l \to +\infty$). Suy ra $|f(x) - f(-x)| \le 2,\ \forall x \in \mathbb{R}$.

Kết hợp $2$ trường hợp, ta thu được điều phải chứng minh.

*Nhận xét.* Chỉ có một bạn tham gia giải là Trần Văn Quân (12T1, THPT chuyên Hưng Yên, Hưng Yên). — *Nguyễn Văn Mậu*

## Bài T12/529

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các điểm $X, Y$ thuộc $(O)$ sao cho $AX \parallel BC,\ BY \parallel AC$. Gọi $Z, T$ theo thứ tự là giao điểm của $XY$ với $AC, BC$. $O_1, O_2, O_3, O_4$ theo thứ tự là tâm đường tròn ngoại tiếp các tam giác $AXZ, BYT, CYT, CXZ$. Chứng minh $O_1O_2O_3O_4$ là hình bình hành.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/529: Tam giác ABC nội tiếp (O) và hình bình hành O1O2O3O4">
</figure>

Gọi $R$ là giao điểm thứ hai của $(O)$ và đường thẳng qua $C$ song song với $AB$; $U = BY \cap CR;\ V = CR \cap AX;\ W = AX \cap BY$.

Dễ thấy $O_1O_4 \perp XZ \equiv YT \perp O_3O_2$. Do đó $O_1O_4 \parallel O_3O_2\ (1)$.

Dễ thấy $P_{W/(O_1)} = \overline{WA} \cdot \overline{WX} = \overline{WB} \cdot \overline{WY} = P_{W/(O_2)}$. Vì $AZ \parallel BY;\ XA \parallel TB$ và $A, B, X, Y$ cùng thuộc $(O)$ nên
$$(AZ, AB) \equiv (BY, BA) \equiv (XY, XA) \equiv (TZ, TB) \pmod{\pi}.$$
Điều đó có nghĩa là $A, B, Z, T$ cùng thuộc một đường tròn. Do đó $P_{C/(O_1)} = \overline{CA} \cdot \overline{CZ} = \overline{CB} \cdot \overline{CT} = P_{C/(O_2)}$. Vậy $WC \perp O_1O_2\ (2)$.

Vì $VX \parallel BC;\ VC \parallel BA$ và $A, B, Z, T$ cùng thuộc một đường tròn nên
$$(VX, VC) \equiv (BC, BA) \equiv (BT, BA) \equiv (ZT, ZA) \equiv (ZX, ZC) \pmod{\pi}.$$
Điều đó có nghĩa là $C, X, Z, V$ cùng thuộc một đường tròn. Tương tự $C, Y, T, U$ cùng thuộc một đường tròn.

Vì $YU \parallel ZC$ và $C, X, Z, V$ cùng thuộc một đường tròn nên $X, Y, U, V$ cùng thuộc một đường tròn. Vậy $P_{W/(O_3)} = \overline{WY} \cdot \overline{WU} = \overline{WX} \cdot \overline{WV} = P_{W/(O_4)}$. Kết hợp với $P_{C/(O_3)} = 0 = P_{C/(O_4)}$, suy ra $WC \perp O_3O_4\ (3)$.

Từ $(2)$ và $(3)$ suy ra $O_1O_2 \parallel O_3O_4\ (4)$. Từ $(1)$ và $(4)$ suy ra $O_1O_2O_3O_4$ là hình bình hành.

*Nhận xét.* Nhiều bạn không biết sử dụng góc định hướng để khắc phục tình trạng phép chứng minh phụ thuộc hình vẽ. Tuyên dương các bạn có lời giải đúng (Hưng Yên, Quảng Bình, Thừa Thiên - Huế, Bình Định, Lâm Đồng, Bà Rịa - Vũng Tàu, Tiền Giang, Sóc Trăng). — *Nguyễn Minh Hà*

## Bài L1/529

*Một con lắc lò xo treo thẳng đứng, điểm treo cố định dao động với tần số $5\text{ Hz}$. Trong một chu kì thời gian lò xo bị giãn bằng $2$ lần thời gian lò xo bị nén. Lấy $\pi^2 = 10,\ g = 10\text{ m/s}^2$. Tính gia tốc cực đại của vật.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/529: Con lắc lò xo treo thẳng đứng và đường tròn lượng giác dao động điều hòa">
</figure>

Hình vẽ trên mô tả dao động điều hòa của con lắc lò xo và có xác định rõ các vị trí đặc biệt: Với $M$ là vị trí lò xo không biến dạng; $O$ là vị trí cân bằng của con lắc lò xo; $-A$ và $+A$ lần lượt là các vị trí tương ứng biên trên và biên dưới.

Theo đề bài, thời gian lò xo bị giãn bằng $2$ lần thời gian lò xo bị nén. Kết hợp với hình vẽ ta có: $M$ ứng với vị trí vật nặng của con lắc lò xo có li độ
$$x = -\frac{A}{2} \Rightarrow \Delta l_0 = \frac{A}{2} \quad \text{hay} \quad A = 2\Delta l_0 = \frac{2g}{\omega^2}.$$
Với $\omega = \sqrt{\dfrac{g}{\Delta l_0}} = 2\pi f = 10\pi\text{ rad/s}$, suy ra $A = \dfrac{2 \cdot 10}{(10\pi)^2} = 0,02\text{ m} = 2\text{ cm}$.
Suy ra gia tốc cực đại của vật là $a_{\max} = \omega^2 A = (10\pi)^2 \cdot 0,02 = 20\text{ m/s}^2$.

*Nhận xét.* Chúc mừng các bạn có lời giải đúng đến từ Đồng Tháp, Hà Tĩnh, Thừa Thiên - Huế, Hưng Yên. — *Đinh Thị Thái Quỳnh*

## Bài L2/529

*Một đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ mắc nối tiếp. Mạch $AM$ chỉ chứa biến trở $R$, đoạn mạch $MB$ chứa điện trở thuần $r$ mắc nối tiếp với cuộn cảm thuần có độ tự cảm $L$. Đặt vào $AB$ một điện áp xoay chiều có giá trị hiệu dụng và tần số không đổi. Điều chỉnh $R$ đến giá trị $80\,\Omega$ thì công suất tiêu thụ trên biến trở đạt cực đại và tổng trở của đoạn mạch $AB$ chia hết cho $40$. Tính hệ số công suất của đoạn mạch $MB$ và $AB$.*

**Lời giải.** Công suất tỏa nhiệt trên $R$:
$$P = I^2 R = \frac{U^2}{(R + r)^2 + Z_L^2} R = \frac{U^2}{R + \dfrac{r^2 + Z_L^2}{R} + 2r}.$$
$P$ cực đại khi $R = R_0 = \sqrt{r^2 + Z_L^2} = 80\,\Omega$ (hay $r^2 + Z_L^2 = 80^2$). Khi đó tổng trở của đoạn mạch $AB$ là:
$$Z = \sqrt{(80 + r)^2 + Z_L^2} = \sqrt{2 \cdot 80 \cdot (80 + r)}.$$
Theo đề bài $Z$ chia hết cho $40$ (với $r < 80$) nên ta dễ dàng tìm được $r = 10\,\Omega$. Do đó:
$$\cos\varphi_{MB} = \frac{r}{\sqrt{r^2 + Z_L^2}} = \frac{10}{80} = \frac{1}{8};\qquad \cos\varphi = \frac{80 + r}{\sqrt{(r + 80)^2 + Z_L^2}} = \frac{3}{4}.$$

*Nhận xét.* Biểu dương các bạn có lời giải đúng đến từ Hưng Yên, Hà Tĩnh, Đồng Tháp. — *Nguyễn Xuân Quang*
