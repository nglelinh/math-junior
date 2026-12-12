---
layout: thtt_article
title: "Giải bài kỳ trước (Số 547)"
slug: "07-giai-bai-ky-truoc-547"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 551
month: 5
year: 2023
magazine_pages: "24–32"
pages: "24–32"
lang: vi
permalink: /thtt/551/07-giai-bai-ky-truoc-547/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/547
*Tìm tất cả các cặp số nguyên dương $(a; b)$ sao cho $\dfrac{a^2 - 3}{ab + 3}$ cũng là số nguyên dương.*

**Lời giải.** Giả sử $a^2 - 3 = (ab + 3)k$ với các số nguyên dương $a, b, k$. Do $a^2 - 3 \ge ab + 3 \ge 4$ nên $a \ge 3$ và $a > b > 0$.
Xét tích: $bk(ab + 3) = b(a^2 - 3) = ba^2 - 3b + 3a - 3a = a(ab + 3) - 3(a + b)$, hay $3(a + b) = (ab + 3)(a - bk)$.
Từ $(a - 1)(b - 1) = ab + 1 - a - b \ge 0$ suy ra $a + b \le ab + 1 < ab + 3$, nên $3(a + b) < 3(ab + 3)$. Như thế chỉ xảy ra $3(a + b) = ab + 3$ hoặc $3(a + b) = 2(ab + 3)$.
- Nếu $3(a + b) = ab + 3$ thì $(a - 3)(b - 3) = 6$; với $a \ge 3,\ a > b > 0$ ta được $(a; b) \in \{ (9; 4), (6; 5) \}$.
- Nếu $3(a + b) = 2(ab + 3)$ thì $(2a - 3)(2b - 3) = -3$; suy ra $a = 3, b = 1$.

Thử lại đều thỏa mãn. Vậy $(a; b) \in \{ (9; 4), (6; 5), (3; 1) \}$.
*(Nguyễn Việt Hải — Ghi nhận lời giải tốt của các bạn học sinh Nghệ An, Quảng Ngãi)*

## Bài T2/547
*Cho tam giác $ABC$ với $\widehat{BAC} = 30^\circ,\ \widehat{ABC} = 80^\circ$. Trên nửa mặt phẳng không chứa điểm $B$ với bờ là đường thẳng $AC$, lấy điểm $D$ sao cho tam giác $DAC$ cân tại $D$ và $\widehat{ADC} = 160^\circ$. Tính số đo của góc $\widehat{DBC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T2/547">
</figure>

Tam giác $ABC$ có $\widehat{BAC} = 30^\circ,\ \widehat{ABC} = 80^\circ$ nên $\widehat{ACB} = 70^\circ$. Vì $\triangle DAC$ cân tại $D$ và $\widehat{ADC} = 160^\circ$ nên $\widehat{DAC} = \widehat{DCA} = 10^\circ$, do đó $\widehat{DCB} = 80^\circ$.
Gọi $E$ là giao điểm của $DC$ với $BA$, ta có $\triangle EBC$ cân tại $E$. Vì $\widehat{EDA} = 20^\circ = \widehat{CEA}$ nên $\triangle AED$ cân tại $A$, suy ra $AE = AD = DC$.
Lấy $I$ đối xứng với $D$ qua $AC$. Ta có $\widehat{ICE} = 20^\circ$, $IC = CD = AE$. Suy ra $\triangle AEC = \triangle ICE$ (c.g.c), nên $\widehat{IEC} = \widehat{ACE} = 10^\circ$. Do $\widehat{CEA} = 20^\circ$ nên $EI$ là phân giác góc $\widehat{CEA}$, do đó $\triangle IBC$ cân tại $I$.
Vì $\widehat{ICB} = \widehat{ACB} - \widehat{ICA} = 70^\circ - 10^\circ = 60^\circ$ nên $\triangle IBC$ đều. Suy ra $DC = BC$, nên $\triangle DBC$ cân tại $C$. Từ đó $\widehat{DBC} = \dfrac{1}{2}(180^\circ - \widehat{DCB}) = 50^\circ$.
*(Vũ Đình Hòa — Ghi nhận đáp số đúng của các bạn học sinh Nghệ An, Hà Tĩnh)*

## Bài T3/547
*$x, y$ là hai số thực thỏa mãn $x \ge 2,\ 0 < y \le 1$. Chứng minh rằng:*
$$\frac{x}{x^2 + y} + \frac{y}{y^2 + x} \le 2\left(\frac{1}{x + 4} + \frac{1}{y + 4}\right).$$

**Lời giải.** Ta chứng minh $\dfrac{x}{x^2 + y} \le \dfrac{2}{y + 4}$ (1) và $\dfrac{y}{y^2 + x} \le \dfrac{2}{x + 4}$ (2).
- $(1) \Leftrightarrow x(y + 4) - 2(x^2 + y) \le 0 \Leftrightarrow (x - 2)(2x - y) \ge 0$, đúng vì $x \ge 2,\ 0 < y \le 1$.
- $(2) \Leftrightarrow y(x + 4) - 2(y^2 + x) \le 0 \Leftrightarrow (y - 2)(2y - x) \ge 0$, đúng vì cả hai thừa số đều không dương.

Cộng (1) và (2) theo vế được đpcm. Dấu đẳng thức xảy ra khi và chỉ khi $x = 2,\ y = 1$.
*(Nguyễn Anh Dũng — Ghi nhận lời giải tốt của học sinh Hà Tĩnh, Nghệ An, Phú Thọ, TP. Hồ Chí Minh, Sơn La)*

## Bài T4/547
*Cho tam giác $ABC$ cân tại $C$, có $\widehat{C} = 30^\circ$, đường cao $AH$. Từ trung điểm $M$ của cạnh $BC$ dựng đường vuông góc với $BC$ cắt cạnh $AC$ tại $N$. Phân giác của góc $\widehat{NBC}$ cắt $MN$ tại $P$. Phân giác của góc $\widehat{NAH}$ cắt $BC$ tại $Q$. Chứng minh $PN = PQ$ và $\triangle ANP = \triangle BQP$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/547">
</figure>

- *Cách 1.* Tam giác $BNC$ cân tại $N$ và có $\widehat{NCB} = 30^\circ$, suy ra $\widehat{ANB} = \widehat{BNM} = \widehat{MNC} = 60^\circ$. Lại có $\widehat{ABC} = 75^\circ,\ \widehat{NBP} = \dfrac{1}{2}\widehat{NBC} = 15^\circ$, suy ra $\widehat{ABP} = 60^\circ$. Do đó tứ giác $ABPN$ nội tiếp, suy ra $\widehat{APB} = \widehat{ANB} = 60^\circ$, $\widehat{NAP} = \widehat{NBP} = \widehat{PBM}$, nên $\triangle ABP$ đều.
Vì $AQ$ là phân giác góc $\widehat{CAH}$ và $\widehat{ACQ} = 30^\circ$ nên $\triangle AQC$ cân tại $Q$. Hơn nữa $\triangle BNC = \triangle AQC$ (g.c.g) nên $CN = CQ \Rightarrow AN = BQ$. Xét $\triangle ANP$ và $\triangle BQP$ có $AN = BQ,\ \widehat{NAP} = \widehat{QBP},\ AP = BP$, suy ra $\triangle ANP = \triangle BQP$ (c.g.c), do đó $PN = PQ$.
- *Cách 2.* Trong $\triangle BNC$, $NP, BP$ là các phân giác nên $CP$ là phân giác $\widehat{NCB}$, suy ra $CP$ là trung trực $AB \Rightarrow AP = BP$, lại có $PB = PC \Rightarrow PA = PC$. Do $\triangle AQC = \triangle BNC$ và $P$ là giao các đường phân giác trong nên $QP = NP$, từ đó $\triangle ANP = \triangle BQP$.
*(Nguyễn Thanh Hồng — Ghi nhận lời giải tốt của học sinh Sơn La, Nghệ An, Hà Tĩnh, Phú Thọ)*

## Bài T5/547
*Cho các số thực $a, b, c$ thỏa mãn $a \neq 0,\ 2a - b + c = 0$. Xét phương trình bậc hai $ax^2 + bx + c = 0$ (1).*
- a) *Chứng minh rằng hai số nguyên liên tiếp bất kỳ không thể đồng thời là nghiệm của (1).*
- b) *Chứng minh rằng nghịch đảo của căn bậc hai của hai số nguyên dương phân biệt không thể đồng thời là nghiệm của (1).*

**Lời giải.** Ta có $\Delta = (2a - b)^2 + 4a^2 > 0,\ \forall a \neq 0$ nên (1) có hai nghiệm phân biệt $x_1, x_2$. Theo định lý Viète và giả thiết $2a = b - c \Rightarrow \dfrac{b}{a} - \dfrac{c}{a} = 2$, ta có $-(x_1 + x_2) - x_1x_2 = 2 \Leftrightarrow (x_1 + 1)(x_2 + 1) = -1$ (*).
- a) Nếu $x_1, x_2$ là hai số nguyên liên tiếp thì $(x_1 + 1)(x_2 + 1)$ chia hết cho $2$, mâu thuẫn với (*).
- b) Nếu $x_1 = \dfrac{1}{\sqrt{m} }, x_2 = \dfrac{1}{\sqrt{n} }$ thì $(x_1 + 1)(x_2 + 1) > 0$, mâu thuẫn với (*).
*(Nguyễn Tiến Lâm — Ghi nhận lời giải đúng của học sinh Hà Nội, Phú Thọ, Sơn La, TP. Hồ Chí Minh, Nghệ An)*

## Bài T6/547
*Giải hệ phương trình:* $\begin{cases} x > 0, y > 0, z > 0 \\ x + y + z = 3 \\ x^2y + y^2z + z^2x = 4. \end{cases}$

**Lời giải.** Đặt $S = x^2y + y^2z + z^2x$. Không mất tổng quát giả sử $x = \max(x, y, z)$. Suy ra $y^2z \le xyz$ và $xz^2 \le x^2z$, nên:
$$S \le x^2y + xyz + \frac{1}{2}z^2x + \frac{1}{2}x^2z = x(x + z)\left(y + \frac{z}{2}\right) = 4\cdot\frac{x}{2}\cdot\frac{x + z}{2}\left(y + \frac{z}{2}\right).$$
Áp dụng BĐT Cauchy cho ba số dương $\dfrac{x}{2}, \dfrac{x + z}{2}, y + \dfrac{z}{2}$ (lưu ý $\dfrac{x}{2} < \dfrac{x + z}{2}$ do $z > 0$), ta có:
$$S < \frac{4}{27}\left(\frac{x}{2} + \frac{x + z}{2} + y + \frac{z}{2}\right)^3 = \frac{4}{27}(x + y + z)^3 = 4.$$
Suy ra $4 < 4$ (vô lí). Vậy hệ phương trình vô nghiệm.
*(Phạm Thị Bạch Ngọc — Tuyên dương lời giải của học sinh Hà Nội, Bình Định)*

## Bài T7/547
*Cho $0 \le x, y \le 1$. Chứng minh rằng $8(x + y - 1)^2 - 9xy(x + y - 1) + xy \ge 0$.*

**Lời giải.** Nếu $x + y - 1 < 0$, BĐT hiển nhiên đúng. Xét $x + y - 1 \ge 0$, BĐT tương đương $-8(x + y - 1)(1 - x)(1 - y) + xy(2 - x - y) \ge 0$ (*).
Đặt $a = x + y - 1,\ b = 1 - x,\ c = 1 - y \ge 0$ thì $x = a + c,\ y = a + b,\ 2 - x - y = b + c$. Khi đó (*) trở thành $(a + b)(b + c)(c + a) \ge 8abc$, đúng theo BĐT Cauchy. Dấu "=" xảy ra khi $x = y = \dfrac{2}{3}$.
*(Trần Hữu Nam — Ghi nhận lời giải tốt của học sinh Hà Nội, Nghệ An, Quảng Bình, Đà Nẵng, Quảng Nam, Sóc Trăng, TP. Hồ Chí Minh)*

## Bài T8/547
*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi cạnh bằng $a$, $SA = SC = a\sqrt{3}$, $SB = SD$. Gọi $\varphi$ là góc tạo bởi mặt phẳng $(SAB)$ và mặt phẳng $(SCD)$. Chứng minh rằng $\cos\varphi \ge \dfrac{\sqrt{6} }{3}$.*

**Lời giải.** *(Dựa theo lời giải của Phạm Thị Mỹ Hạnh, 11 Toán 2, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/547">
</figure>

Giao tuyến của $(SAB)$ và $(SCD)$ là đường thẳng $x$ qua $S$ và $x \parallel AB \parallel CD$. Kẻ $SI \perp AB,\ SJ \perp CD$ thì $((SAB); (SCD)) = (SI; SJ)$.
Gọi $O = AC \cap BD$. Do $SA = SC,\ SB = SD$ nên $SO \perp (ABCD)$, suy ra $O, I, J$ thẳng hàng. Đặt $OA = m\ (0 < m < a) \Rightarrow OB^2 = a^2 - m^2$.
Trong $\triangle AOB$ vuông tại $O$: $OI = \dfrac{m\sqrt{a^2 - m^2} }{a}$. Ta có $SO = \sqrt{3a^2 - m^2}$, suy ra:
$$SI = SJ = \sqrt{SO^2 + OI^2} = \frac{\sqrt{3a^4 - m^4} }{a}, \qquad IJ = 2OI = \frac{2m\sqrt{a^2 - m^2} }{a}.$$
Vì $IJ < SI \Leftrightarrow 2(a^2 - m^2)^2 + a^4 + m^4 > 0$ nên $\widehat{ISJ}$ nhọn, do đó $\varphi = \widehat{ISJ}$. Theo định lý côsin:
$$\cos\varphi = \frac{SI^2 + SJ^2 - IJ^2}{2SI\cdot SJ} = \frac{3a^4 + m^4 - 2a^2m^2}{3a^4 - m^4}.$$
Bất đẳng thức $\cos\varphi \ge \dfrac{\sqrt{6} }{3}$ tương đương $\left(a^2 - \dfrac{1}{3 - \sqrt{6} }m^2\right)^2 \ge 0$, luôn đúng. Đẳng thức xảy ra khi $m = a\sqrt{3 - \sqrt{6} }$.
*(Hồ Quang Vinh — Ghi nhận lời giải đúng của học sinh Nghệ An, Quảng Bình, Bình Định)*

## Bài T9/547
*Chứng minh rằng trong tam giác $ABC$ bất kỳ ta luôn có:*
$$1 + \frac{r}{R} \le \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \le \sqrt{2 + \frac{r}{2R} } \quad (1)$$
*trong đó $r, R$ lần lượt là bán kính đường tròn nội tiếp và ngoại tiếp $\triangle ABC$.*

**Lời giải.** *(của Lê Gia Quang)* Ta có $1 + \dfrac{r}{R} = \cos A + \cos B + \cos C$.
Vì $\cos A + \cos B = 2\sin\dfrac{C}{2}\cos\dfrac{A - B}{2} \le 2\sin\dfrac{C}{2}$ và hai bất đẳng thức tương tự, cộng lại suy ra vế trái của (1).
Mặt khác, bằng cách biến đổi $\tan\dfrac{A}{2}\sin B + \tan\dfrac{B}{2}\sin A \ge 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}$ và hai bất đẳng thức tương tự, ta thu được:
$$2(\cos A + \cos B + \cos C) \ge 4\left(\sin\frac{A}{2}\sin\frac{B}{2} + \sin\frac{B}{2}\sin\frac{C}{2} + \sin\frac{C}{2}\sin\frac{A}{2}\right)$$
$$\Leftrightarrow \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2} \ge \left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)^2.$$
Mà $\cos^2\dfrac{A}{2} + \cos^2\dfrac{B}{2} + \cos^2\dfrac{C}{2} = \dfrac{3}{2} + \dfrac{\cos A + \cos B + \cos C}{2} = 2 + \dfrac{r}{2R}$, suy ra vế phải của (1).
*(Tạ Duy Phượng — Ghi nhận lời giải đúng của học sinh Bình Định, Hà Nội, Quảng Bình)*

## Bài T10/547
*Cho $P(x) \in \mathbb{Z}[x]$. Xét dãy $(x_k)_{k \ge 0}$ xác định bởi $x_0 = c \in \mathbb{Z}; x_{k+1} = P(x_k),\ \forall k \ge 0$. Biết mỗi số nguyên dương $m$ đều là ước của một số $x_k\ (x_k \neq 0)$ nào đó của dãy. Chứng minh $\deg P = 1$.*

**Lời giải.** *(Dựa theo lời giải của Nguyễn Trần Hoàng, 12 Toán, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*
Rõ ràng đa thức hằng không thỏa mãn. Giả sử $\deg P > 1$, khi đó $\lim_{\lvert x \rvert \to +\infty} \dfrac{\lvert P(x) \rvert}{\lvert x \rvert} = +\infty$, nên tồn tại $M > 0$ sao cho $\lvert P(x) \rvert > 2\lvert x \rvert$ với mọi $\lvert x \rvert > M$.
Đặt $M_n = \max\{ \lvert x_k \rvert : 0 \le k \le n \}$, ta có $\lim M_n = +\infty$, nên tồn tại chỉ số nhỏ nhất $n_0$ sao cho $\lvert x_{n_0} \rvert > M$ và $\lvert x_{n_0} \rvert > \max\{ \lvert x_0 \rvert, \dots, \lvert x_{n_0 - 1} \rvert \}$.
Đặt $m = \lvert x_{n_0 + 1} - x_{n_0} \rvert = \lvert P(x_{n_0}) - x_{n_0} \rvert > \lvert x_{n_0} \rvert$, suy ra $m$ không là ước của mọi số hạng khác $0$ trong $x_0, \dots, x_{n_0}$.
Mặt khác với mọi $n > n_0$, $x_n - x_{n_0}$ chia hết cho $x_{n_0 + 1} - x_{n_0}$, tức là chia hết cho $m$. Vì $m \nmid x_{n_0}$ nên $m \nmid x_n$ với mọi $n > n_0$. Mâu thuẫn với giả thiết. Vậy $\deg P = 1$.
*(Đặng Hùng Thắng — Ghi nhận lời giải đúng của học sinh Quảng Bình, Quảng Nam, Bình Định)*

## Bài T11/547
*Tìm tất cả các hàm $f : (0; +\infty) \to (0; +\infty)$ sao cho với mọi $x, y > 0$ ta luôn có $f^2(x) \ge f(x + y)(f(x) + y)$ (1).*

**Lời giải.** Giả sử tồn tại $f$ thỏa mãn. Ta có $(1) \Leftrightarrow f(x) - f(x + y) \ge \dfrac{yf(x)}{f(x) + y} > 0$, suy ra $f$ nghịch biến trên $(0; +\infty)$.
Ứng với $x > 0$ chọn $n \in \mathbb{N}^*$ sao cho $f(x) > \dfrac{1}{n}$. Với mọi $k \in \{ 0, 1, \dots, n - 1 \}$ ta có $f\left(x + \dfrac{k}{n}\right) - f\left(x + \dfrac{k + 1}{n}\right) \ge \dfrac{1}{2n}$. Lấy tổng theo $k$ được $f(x) - f(x + 1) \ge \dfrac{1}{2}$.
Tương tự cộng $2m$ bất đẳng thức liên tiếp được $f(x + 2m) \le f(x) - m$. Chọn $m > f(x)$ thì $f(x + 2m) < 0$ (vô lý). Vậy không tồn tại hàm $f$ thỏa mãn.
*(Nguyễn Văn Mậu — Ghi nhận lời giải đúng của học sinh Bình Định, Hưng Yên, Quảng Bình, Thừa Thiên Huế, Quảng Nam)*

## Bài T12/547
*Cho tam giác nhọn $ABC$, không cân tại $A$ và nội tiếp $(O)$ với $AB < AC$. Các tiếp tuyến tại $B, C$ của $(O)$ cắt nhau ở $D$. Gọi $M, N$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $ACD, ABD$. Gọi $K = BM \cap CN$; $E$ là trung điểm của $BC$. Đường thẳng qua $E$ và vuông góc với $AE$ cắt các đường thẳng $OM, ON$ lần lượt tại $X, Y$. Giả sử $BC$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $MEN$. Chứng minh rằng các đường tròn ngoại tiếp hai tam giác $DBC, DXY$ tiếp xúc với nhau.*

**Lời giải.** *(Theo Trần Phạm Minh Đạt, 10/1, THPT chuyên Lê Thánh Tông, Quảng Nam)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T12/547">
</figure>

Sử dụng hai bổ đề: (1) $AD$ là đường đối trung của $\triangle ABC$; (2) Với trung tuyến $AM$ của $\triangle ABC$, $(AC, AM) + (BC, BA) \equiv \dfrac{\pi}{2} \pmod\pi \Leftrightarrow \widehat{BAC} = \dfrac{\pi}{2}$.
Gọi $U, V$ là trung điểm $AC, AB$; $T$ là giao điểm thứ hai của $DM$ và $(ACD)$. Các bộ bốn điểm $(A, E, X, U)$ và $(A, E, Y, V)$ đồng viên; kết hợp $UE \parallel AB,\ VE \parallel AC$ và $EXY \perp AE$ suy ra $EX = EY$ (1).
Bằng biến đổi góc định hướng chứng minh được $(D, M, E, X)$ và $(D, N, E, Y)$ đồng viên, từ đó $(M, N, X, Y)$ đồng viên. Kết hợp $BC$ tiếp xúc $(MEN)$ suy ra $(DY, DE) + (XY, XD) \equiv \dfrac{\pi}{2} \pmod\pi$ (2).
Từ (1) và (2) theo bổ đề 2 suy ra $\widehat{XDY} = \dfrac{\pi}{2}$, nên $E$ là tâm đường tròn $(DXY)$. Do $D, O, E$ thẳng hàng và $E$ thuộc trục đối xứng của $(DBC)$ nên hai đường tròn $(DBC)$ và $(DXY)$ tiếp xúc nhau tại $D$.
*(Nguyễn Minh Hà)*

## Bài L1/547
*Một lò xo nhẹ có độ cứng $k = 100\text{ N/m}$ và chiều dài tự nhiên $l_0 = 0{,}3\text{ m}$, gắn với khối gỗ $m = 1\text{ kg}$ đặt trên mặt bàn nằm ngang, hệ số ma sát $\mu = 0{,}1$, $g = 10\text{ m/s}^2$. Kéo khúc gỗ để lò xo dãn thêm $0{,}1\text{ m}$ rồi thả nhẹ. Xác định chiều dài ngắn nhất của lò xo trong quá trình dao động.*

**Lời giải.** Biên độ ban đầu $A = 0{,}1\text{ m}$. Độ giảm biên độ sau mỗi nửa chu kì: $\Delta A = \dfrac{2\mu mg}{k} = \dfrac{2\cdot 0{,}1\cdot 1\cdot 10}{100} = 0{,}02\text{ m}$.
Li độ cực đại sau khi qua VTCB lần 1 là $A_1 = A - \Delta A = 0{,}08\text{ m}$. Suy ra chiều dài cực tiểu của lò xo: $l_{\min} = l_0 - A_1 = 0{,}3 - 0{,}08 = 0{,}22\text{ m}$.
*(Đinh Thị Thái Quỳnh — Chúc mừng các bạn học sinh Bình Định, Cần Thơ, Thừa Thiên Huế, Tiền Giang)*

## Bài L2/547
*Một máy biến áp lí tưởng mắc vào điện áp xoay chiều không đổi. Khi đồng thời giảm $2a$ vòng cuộn sơ cấp và $3a$ vòng cuộn thứ cấp thì tỉ số điện áp hiệu dụng hai đầu cuộn thứ cấp để hở không đổi. Khi đồng thời tăng $b$ vòng hoặc đồng thời giảm $c$ vòng ở cả hai cuộn thì điện áp hiệu dụng thứ cấp đều thay đổi $10\%$ điện áp hiệu dụng sơ cấp. Tính tỉ số $\dfrac{b}{c}$.*

**Lời giải.** Ta có:
$$\frac{U_1}{U_2} = \frac{N_1}{N_2} = \frac{N_1 - 2a}{N_2 - 3a} \Rightarrow N_2 = 1{,}5N_1.$$
Khi tăng $b$ vòng: $\dfrac{1{,}5N_1 + b}{N_1 + b} = 1{,}1 \Rightarrow b = 4N_1$. Khi giảm $c$ vòng: $\dfrac{1{,}5N_1 - c}{N_1 - c} = 0{,}9 \Rightarrow c = 6N_1$.
Suy ra $\dfrac{b}{c} = \dfrac{2}{3}$.
*(Nguyễn Xuân Quang — Chúc mừng bạn Ngô Huỳnh Thiên Vinh, 11 Lý, THPT chuyên Tiền Giang)*
