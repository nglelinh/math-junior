---
layout: thtt_article
title: "Giải bài kỳ trước (T1/511 – T12/511, L1/511 – L2/511)"
slug: "07-giai-bai-ky-truoc-511"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 515
month: 5
year: 2020
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/515/07-giai-bai-ky-truoc-511/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/511
*Tìm tất cả các số tự nhiên có $6$ chữ số sao cho nó là bình phương của một số nguyên đồng thời là lập phương của một số nguyên khác.*

**Lời giải.** Gọi số cần tìm là $n$, ta có $n = x^2 = y^3$ ($x, y \in \mathbb{Z}$), suy ra $y = \left(\frac{x}{y}\right)^2$. Đặt $t = \frac{x}{y} = \frac{r}{s}$ tối giản ($(r, s) = 1$). Khi đó $(r^2, s^2) = 1$, mà $r = st \Rightarrow r^2 = s^2 t^2$ kéo theo $s^2 \mid r^2$, nên $s^2 = 1 \Rightarrow s = 1$. Do đó $t \in \mathbb{Z}$, $y = t^2$, $x = t^3$ và $n = t^6$.

Vì $n$ có $6$ chữ số nên $100000 \le y^3 < 1000000 \Rightarrow 46 < y < 100$. Do $y = t^2$, chỉ có $y \in \{49, 64, 81\}$, tương ứng ba giá trị:
$$7^6 = 117649; \qquad 8^6 = 262144; \qquad 9^6 = 531441.$$

*Nhận xét (Nguyễn Việt Hải):* Nhiều bạn chưa chứng minh chặt chẽ $t \in \mathbb{Z}$ hoặc chưa chỉ ra đủ $3$ số có $6$ chữ số. Tòa soạn biểu dương 16 bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Trị, Quảng Ngãi và Sóc Trăng có đáp số đúng.

---

## Bài T2/511
*Cho tam giác $ABC$ có $\widehat{A} = 30^\circ,\; \widehat{B} = 20^\circ$. Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = BC$. Tính số đo góc $\widehat{BCD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ giải bài T2/511">
  <figcaption>Hình vẽ minh họa bài T2/511</figcaption>
</figure>

**Lời giải.** Gọi $E$ là giao điểm đường trung trực $BC$ với $AB$. Khi đó $\widehat{AEC} = 2\widehat{EBC} = 40^\circ$ và $\widehat{BEC} = 180^\circ - 20^\circ - 20^\circ = 140^\circ$. Trên nửa mặt phẳng bờ $CE$ không chứa $A$ dựng tam giác đều $CEM$. Ta có $\widehat{BEM} = 140^\circ - 60^\circ = 80^\circ$.

Vì $EB = EC = EM = CM$, tam giác $EBM$ cân tại $E$ nên $\widehat{EBM} = \widehat{EMB} = \frac{180^\circ - 80^\circ}{2} = 50^\circ$, suy ra $\widehat{CBM} = 50^\circ - 20^\circ = 30^\circ$. Hai tam giác $CBM$ và $EAC$ bằng nhau (g.c.g) do $CM = CE$ và các góc tương ứng bằng nhau ($30^\circ, 40^\circ, 110^\circ$). Suy ra $AE = BC = AD$, nên $D \equiv E$ và $\widehat{BCD} = \widehat{BCE} = 20^\circ$.

*Nhận xét (Vũ Đình Hòa):* Tuyên dương 9 bạn ở Hà Nội, Hưng Yên, Phú Thọ, Thái Nguyên, Sóc Trăng và Thanh Hóa có đáp số đúng.

---

## Bài T3/511
*Cho $a^2 + b^2 + 16 = 8a + 6b\; (a, b \in \mathbb{R})$. Chứng minh: a) $10 \le 4a + 3b \le 40$; b) $7b \le 24a$.*

**Lời giải.**

*Cách 1.* Viết lại giả thiết: $(a - 4)^2 + (b - 3)^2 = 9$.

a) Theo bất đẳng thức Bunyakovsky:
$$(4^2 + 3^2)[(a - 4)^2 + (b - 3)^2] \ge [4(a - 4) + 3(b - 3)]^2 = (4a + 3b - 25)^2.$$
Suy ra $225 \ge (4a + 3b - 25)^2 \iff -15 \le 4a + 3b - 25 \le 15 \iff 10 \le 4a + 3b \le 40$.
Đẳng thức $4a + 3b = 10$ khi $a = \frac{8}{5},\; b = \frac{6}{5}$; đẳng thức $4a + 3b = 40$ khi $a = \frac{32}{5},\; b = \frac{24}{5}$.

b) Áp dụng Bunyakovsky:
$$[(-24)^2 + 7^2][(a - 4)^2 + (b - 3)^2] \ge [-24(a - 4) + 7(b - 3)]^2 = (-24a + 7b + 75)^2.$$
Suy ra $625 \cdot 9 \ge (-24a + 7b + 75)^2 \Rightarrow -24a + 7b + 75 \le 75 \iff 7b \le 24a$. Đẳng thức khi $a = \frac{28}{5},\; b = \frac{96}{5}$.

*Cách 2.* a) Từ $(4a + 3b)^2 \le (4^2 + 3^2)(a^2 + b^2) = 25[2(4a + 3b) - 16]$ suy ra $(4a + 3b - 10)(4a + 3b - 40) \le 0 \iff 10 \le 4a + 3b \le 40$.

b) Áp dụng Cauchy:
$$8a + 6b = a^2 + b^2 + 16 = \left(a^2 + \frac{28^2}{25^2}\right) + \left(b^2 + \frac{96^2}{25^2}\right) \ge \frac{56a}{25} + \frac{192b}{25} \iff 24a \ge 7b.$$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương 11 bạn ở Hà Nội, Hưng Yên, Phú Thọ, Hải Phòng, Quảng Trị và Sóc Trăng có lời giải tốt.

---

## Bài T4/511
*Cho nửa đường tròn tâm $O$, đường kính $BC$ và điểm $G$ nằm trong nửa đường tròn sao cho $\widehat{BGO} = 135^\circ$. Đường vuông góc với $GB$ tại $G$ cắt nửa đường tròn tại $A$. Đường tròn tâm $I$ nội tiếp tam giác $ABC$ tiếp xúc với $BC, CA$ lần lượt tại $D, E$. Chứng minh $G$ nằm trên $ED$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ giải bài T4/511">
  <figcaption>Hình vẽ minh họa bài T4/511</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{AGO} = 360^\circ - \widehat{BGO} - \widehat{BGA} = 135^\circ$. Trên tia $GA$ lấy $A'$ sao cho $GB = GA'$. Khi đó $\triangle OGA' = \triangle OGB$ (c.g.c) nên $OA' = OB = OA$, suy ra $A' \equiv A$. Do đó $\triangle AGB$ vuông cân tại $G$, suy ra $\widehat{GAB} = 45^\circ$, nên $AG$ là phân giác của $\widehat{BAC}$; vậy $A, I, G$ thẳng hàng.

Gọi $F$ là tiếp điểm của $(I)$ với $AB$, có $AE = AF \Rightarrow \triangle AGE = \triangle AGF$ (c.g.c) $\Rightarrow \widehat{AGF} = \widehat{AGE}$. Bốn điểm $B, D, G, I, F$ cùng thuộc đường tròn đường kính $BI$, suy ra:
$$\widehat{IGD} = 180^\circ - \widehat{IBD} = 180^\circ - \frac{\widehat{B}}{2} \quad (1); \qquad \widehat{IGE} = \widehat{IGF} = \widehat{IBF} = \frac{\widehat{B}}{2} \quad (2).$$
Cộng (1) và (2) được $\widehat{IGE} + \widehat{IGD} = 180^\circ$, vậy $D, G, E$ thẳng hàng.

*Nhận xét (Nguyễn Thanh Hồng):* Hai bạn có lời giải tốt là Trần Thị Yến Khanh (Phú Thọ) và Nguyễn Gia Khánh (Hưng Yên).

---

## Bài T5/511
*Cho các số thực dương $x, y, z$ thỏa mãn $x + y \le 2z$. Tìm giá trị nhỏ nhất của biểu thức $P = \frac{x}{y + z} + \frac{y}{x + z} - \frac{x + y}{2z}$.*

**Lời giải.**

*Cách 1.* Theo Cauchy, $z \ge \frac{x + y}{2} \ge \sqrt{xy} \Rightarrow z^2 \ge xy$ (dấu bằng khi $x = y = z$). Quy đồng:
$$P = \frac{2xz(x + z) + 2yz(y + z) - (x + y)(y + z)(x + z)}{2z(y + z)(x + z)} = \frac{z(x - y)^2 + (x + y)(z^2 - xy)}{2z(y + z)(x + z)} \ge 0.$$
Vậy $\min P = 0$, đạt khi và chỉ khi $x = y = z$.

*Cách 2.* Dùng $(x + y)^2 \ge 4xy$ và $\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a + b)^2}{x + y}$:
$$\frac{x}{y + z} + \frac{y}{x + z} = \frac{x^2}{xy + xz} + \frac{y^2}{xy + yz} \ge \frac{(x + y)^2}{2xy + (x + y)z} \ge \frac{(x + y)^2}{\frac{(x + y)^2}{2} + (x + y)z} = \frac{2(x + y)}{x + y + 2z} \ge \frac{2(x + y)}{2z + 2z} = \frac{x + y}{2z},$$
suy ra $P \ge 0$.

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương 11 bạn ở Hà Nội, Vĩnh Phúc, Sóc Trăng, Thanh Hóa, Nghệ An, Quảng Trị và Phú Thọ có bài giải tốt.

---

## Bài T6/511
*Chứng minh bất đẳng thức với $x, y, z$ đôi một khác nhau:*
$$\left(\frac{x + y}{x - y}\right)^{2020} + \left(\frac{y + z}{y - z}\right)^{2020} + \left(\frac{z + x}{z - x}\right)^{2020} > \frac{2^{2010}}{3^{1009}} \quad (1).$$

**Lời giải (của Phan Trung Đức và Phan Trung Kiên).** Ta có:
$$\frac{2^{2010}}{3^{1009}} \text{ (bản in ghi } \frac{2^{1010}}{3^{1009}} = \frac{8}{9}\left(\frac{2}{3}\right)^{1007} < 1\text{).}$$
*(Ghi chú: Bản in đề ghi $\frac{2^{2010}}{3^{1009}}$, trong khi phần đầu lời giải viết $\frac{2^{1010}}{3^{1009}} < 1$ do lỗi in số mũ $1010$ thay vì $2010$; thực tế $(2^2/3)^{1005} > 1$, nên với đề gốc $2^{1010}/3^{1009} < 1$ lập luận dưới đây hoàn toàn chặt chẽ.)*

Nếu có một số bằng $0$, chẳng hạn $x = 0$, thì vế trái (1) bằng $(-1)^{2020} + \left(\frac{y + z}{y - z}\right)^{2020} + 1^{2020} \ge 2 > \frac{2^{1010}}{3^{1009}}$.

Nếu $xyz \ne 0$, theo nguyên lí Dirichlet tồn tại hai số cùng dấu, giả sử $xy > 0$. Khi đó:
$$\left(\frac{x + y}{x - y}\right)^2 = 1 + \frac{4xy}{(x - y)^2} > 1 \implies \left(\frac{x + y}{x - y}\right)^{2020} > 1,$$
nên vế trái lớn hơn $1 > \frac{2^{1010}}{3^{1009}}$. Dấu bằng không xảy ra.

*Nhận xét (Tạ Duy Phượng):* Biểu dương 16 bạn ở Vĩnh Phúc, Hà Tĩnh, Cần Thơ, Quảng Bình, Bình Định, Bà Rịa – Vũng Tàu, Đồng Tháp, Quảng Trị, Sóc Trăng và Hà Nội có lời giải đúng.

---

## Bài T7/511
*Giải hệ phương trình:*
$$\begin{cases} x_2 = x_1^3 - 3x_1 \\ x_3 = x_2^3 - 3x_2 \\ \dots \\ x_{2020} = x_{2019}^3 - 3x_{2019} \\ x_1 = x_{2020}^3 - 3x_{2020}. \end{cases}$$

**Lời giải.** Nếu $|x_1| > 2$ thì $|x_2| = |x_1|\cdot|x_1^2 - 3| > 2$, tương tự $|x_i| > 2\; (\forall i = \overline{1, 2020})$. Nhân các vế thu được $|x_1 x_2 \dots x_{2020}| = |x_1 x_2 \dots x_{2020}| \prod_{i=1}^{2020} (|x_i|^2 - 3)$, vô lý vì mỗi thừa số $|x_i|^2 - 3 > 1$. Vậy $|x_1| \le 2$.

Đặt $x_1 = 2\cos\alpha$ với $\alpha \in [0; \pi]$. Khi đó $x_2 = 8\cos^3\alpha - 6\cos\alpha = 2\cos 3\alpha$, ..., $x_{2020} = 2\cos(3^{2019}\alpha)$. Phương trình cuối cho:
$$\cos(3^{2020}\alpha) = \cos\alpha \iff 3^{2020}\alpha = \pm\alpha + k2\pi \iff \left[\begin{aligned} \alpha &= \frac{k2\pi}{3^{2020} + 1} \\ \alpha &= \frac{k2\pi}{3^{2020} - 1} \end{aligned}\right.\quad (k \in \mathbb{Z}).$$
Vì $\alpha \in [0; \pi]$ nên nghiệm $(x_1; x_2; \dots; x_{2020}) = (2\cos\alpha;\; 2\cos 3\alpha;\; \dots;\; 2\cos(3^{2019}\alpha))$ với:
- $\alpha = \frac{k2\pi}{3^{2020} + 1},\; k \in \left\{0, 1, \dots, \frac{3^{2020} + 1}{2}\right\}$; hoặc
- $\alpha = \frac{k2\pi}{3^{2020} - 1},\; k \in \left\{0, 1, \dots, \frac{3^{2020} - 1}{2}\right\}$.

*Nhận xét (Trần Hữu Nam):* 4 bạn có lời giải đúng ở Hưng Yên, Đồng Tháp, Cần Thơ và Hà Nội.

---

## Bài T8/511
*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Trên $AH$ lấy điểm $I$, đường thẳng $CI$ cắt $AB$ tại $E$. Trên $AC$ lấy $F$ sao cho $EF \parallel BC$. Đường thẳng qua $F$ vuông góc $CE$ tại $N$ và cắt $BI$ tại $M$. Gọi $D = AN \cap BC$. Chứng minh bốn điểm $M, N, D, C$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ giải bài T8/511">
  <figcaption>Hình vẽ minh họa bài T8/511</figcaption>
</figure>

**Lời giải.** Gọi $T = MN \cap AB$. Dễ thấy $F$ là trực tâm $\triangle CET$ nên $EF \perp CT$; vì $EF \parallel BC$ nên $BC \perp CT$, tức $\triangle BCT$ vuông tại $C$.

Gọi $L = BM \cap AC$. Theo định lý Ceva cho $\triangle ABC$ với ba đường đồng quy $AH, BL, CE$:
$$\frac{BE}{EA} \cdot \frac{AL}{LC} \cdot \frac{CH}{HB} = 1 \implies \frac{AE}{BE} = \frac{AL}{LC} \cdot \frac{CH}{HB} = \frac{AL}{LC} \cdot \frac{AT}{AB} \quad (1).$$
Gọi $K = CM \cap AB$. Áp dụng định lý Menelaus cho $\triangle ACK$ với các cát tuyến $TMF$ và $BLM$:
$$\frac{CM}{MK} \cdot \frac{KT}{TA} \cdot \frac{FA}{FC} = 1; \qquad \frac{CM}{MK} \cdot \frac{KB}{BA} \cdot \frac{AL}{LC} = 1 \implies \frac{KB}{BA} \cdot \frac{AL}{LC} = \frac{KT}{TA} \cdot \frac{FA}{FC} \quad (2).$$
Mặt khác $\frac{FA}{FC} = \frac{AE}{BE} = \frac{AL}{LC} \cdot \frac{AT}{AB}$ (theo (1)), thay vào (2) suy ra $KB = KT$. Vì $\triangle BCT$ vuông tại $C$ nên $KB = KC$, tức $\triangle KBC$ cân tại $K$. Do bốn điểm $A, N, C, T$ đồng viên, biến đổi góc định hướng:
$$(CB, CK) \equiv (BC, BK) \equiv (CA, CT) \equiv (NA, NT) \pmod{\pi}.$$
Suy ra bốn điểm $M, N, D, C$ cùng thuộc một đường tròn.

*Nhận xét (Hồ Quang Vinh):* Tuyên dương 11 bạn ở Vĩnh Phúc, Bắc Ninh, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Bình Định, Bà Rịa – Vũng Tàu, Cần Thơ và TP. Hồ Chí Minh có lời giải tốt.

---

## Bài T9/511
*Cho các số thực $x, y$. Tìm giá trị nhỏ nhất của biểu thức:*
$$P = \sin^4 x\left(\sin^4 y + \cos^4 y + \frac{9}{8}\cos^2 x \sin^2 2y\right) + \cos^4 x.$$

**Lời giải.** Đặt $a = \sin^2 x,\; b = \cos^2 x,\; c = \sin^2 y,\; d = \cos^2 y$. Ta có $0 \le a, b, c, d \le 1$, $a + b = c + d = 1$ và $\sin^2 2y = 4cd$. Do đó:
$$P = a^2\left(c^2 + d^2 + \frac{9}{2}bcd\right) + b^2 = a^2\left((c + d)^2 - 2cd + \frac{9}{2}bcd\right) + b^2 = a^2 + b^2 + \frac{a^2 cd}{2}(9b - 4) = \frac{1}{2} + \frac{1}{2}(a - b)^2 + \frac{a^2 cd}{2}(9b - 4).$$
- Nếu $9b - 4 \ge 0$ thì $P \ge \frac{1}{2}$ (1).
- Nếu $9b - 4 < 0$: do $cd \le \frac{1}{4}(c + d)^2 = \frac{1}{4}$ nên
$$P \ge a^2 + (1 - a)^2 + \frac{a^2}{8}[9(1 - a) - 4] = \frac{1}{8}(-9a^3 + 21a^2 - 16a + 4) + \frac{1}{2} = \frac{1}{8}(1 - a)(2 - 3a)^2 + \frac{1}{2} \ge \frac{1}{2} \quad (2).$$

Trong mọi trường hợp $P \ge \frac{1}{2}$, dấu bằng đạt tại $a = b = \frac{1}{2},\; cd = 0$ (chẳng hạn $x = \frac{\pi}{4},\; y = 0$). Vậy $\min P = \frac{1}{2}$.

*Nhận xét (Nguyễn Minh Đức):* Tuyên dương 5 bạn ở Hà Nội, Hà Tĩnh và Quảng Bình có lời giải đúng.

---

## Bài T10/511
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
$$f(2f(x) + 2y) = x + f(2f(y) + x), \quad \forall x, y \in \mathbb{R} \quad (1).$$

**Lời giải.** Thay $y = -f(x)$ vào (1): $f(0) = x + f(2f(-f(x)) + x) \iff f(2f(-f(x)) + x) = f(0) - x$, suy ra $f$ toàn ánh. Do đó tồn tại $a \in \mathbb{R}$ để $f(a) = 0$. Thế $y = a$ vào (1):
$$f(2f(x) + 2a) = x + f(x), \quad \forall x \in \mathbb{R} \quad (2).$$
Nếu $f(x_1) = f(x_2)$ thì từ (2) có $x_1 + f(x_1) = x_2 + f(x_2) \implies x_1 = x_2$, nên $f$ đơn ánh. Thay $x = 0$ vào (2): $f(2f(0) + 2a) = f(0) \implies 2f(0) + 2a = 0 \iff f(0) = -a$. Thay $x = 0$ vào (1):
$$f(2f(0) + 2y) = f(2f(y)) \implies 2f(y) = 2y + 2f(0) \implies f(y) = y - a, \quad \forall y \in \mathbb{R}.$$
Thử lại, mọi hàm $f(t) = t + c$ ($c \in \mathbb{R}$ tùy ý) đều thỏa mãn.

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương 19 bạn ở Hà Nội, Hà Nam, Bà Rịa – Vũng Tàu, Bình Định, Đồng Tháp, Hà Tĩnh, Thừa Thiên Huế, Nghệ An, Quảng Bình, Sóc Trăng và Vĩnh Phúc giải đúng.

---

## Bài T11/511
*Có $n \ge 2$ đội bóng đá vòng tròn (thắng $3$, hòa $1$, thua $0$). Sau giải không có hai đội nào bằng điểm nhau. Hỏi khoảng cách điểm tối thiểu $d(n)$ giữa đội nhất và đội cuối là bao nhiêu?*

**Lời giải (của Đặng Hoàng Huy, 10T1, THPT chuyên Võ Nguyên Giáp, Quảng Bình).**
- Với $n = 2$: $d(2) = 3$.
- Với $n = 3$: Xét trực tiếp các khả năng điểm của đội dẫn đầu $A$ ($6, 4, 3$ điểm), tìm được cấu hình điểm $(4, 2, 1)$ hoặc $(4, 3, 1)$ cho khoảng cách nhỏ nhất $d(3) = 3$.
- Với $n \ge 4$: Vì điểm các đội đôi một khác nhau nên $d(n) \ge n - 1$. Ta chứng minh bằng quy nạp tồn tại giải đấu có tập điểm là dãy liên tiếp $\{n - 2,\; n - 1,\; \dots,\; 2n - 3\}$, từ đó $d(n) = n - 1$:
  - $n = 4$: Cho $A$ thắng $B$, hòa $C, D$; $B$ thắng $D$, hòa $C$; $C$ hòa $D$. Điểm của $D, C, B, A$ là $2, 3, 4, 5$.
  - Giả sử đúng với $n = m$: tồn tại $m$ đội $A(1), \dots, A(m)$ có điểm $m - 2, m - 1, \dots, 2m - 3$. Thêm đội $A(m + 1)$:
    - *TH1 ($m = 3k$):* $A(m+1)$ hòa $A(1)$, thua $k$ đội $A(2), A(5), \dots, A(3k-1)$ và thắng $2k - 1$ đội còn lại. Điểm $A(m+1)$ là $3(2k-1) + 1 = 2m - 2$; tập điểm mới là $\{m - 1, m, \dots, 2m - 1\}$.
    - *TH2 ($m = 3k + 1$):* $A(m+1)$ hòa $A(1)$, thua $k$ đội $A(2), A(5), \dots, A(3k-1)$ và thắng $2k$ đội còn lại. Điểm $A(m+1)$ là $6k + 1 = 2m - 1$; tập điểm mới là $\{m - 1, m, \dots, 2m - 1\}$.
    - *TH3 ($m = 3k + 2$):* Sắp lại điểm $A(1), \dots, A(m)$ giảm dần $2m - 3, \dots, m - 2$; cho $A(m+1)$ hòa $A(1)$, thua $k + 1$ đội $A(2), A(5), \dots, A(3k+2)$ và thắng $2k$ đội còn lại. Điểm $A(m+1)$ là $6k + 1 = 2m - 3$; tập điểm mới vẫn là $\{m - 1, m, \dots, 2m - 1\}$.

*Nhận xét (Đặng Hùng Thắng):* Bài toán khó, duy nhất bạn Huy có lời giải hoàn chỉnh.

---

## Bài T12/511
*Cho $\triangle ABC$ có đường tròn bàng tiếp góc $A$ tâm $I$ tiếp xúc với $BC, CA, AB$ tại $M, N, P$. Gọi $E = MN \cap BI,\; F = MP \cap CI$; $BC$ cắt $AE, AF$ tại $G, D$. Chứng minh $AI$ song song đường thẳng qua $M$ và tâm đường tròn Euler của $\triangle AGD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ giải bài T12/511">
  <figcaption>Hình vẽ minh họa bài T12/511</figcaption>
</figure>

**Lời giải (theo Vũ Đức Huy, 10T1, THPT chuyên Vĩnh Phúc).** Gọi $(S)$ là đường tròn Euler của $\triangle AGD$ và $Q = AI \cap BC$. Ta có:
$$\widehat{PFI} = \widehat{MFC} = 180^\circ - \widehat{FMC} - \widehat{FCM} = 180^\circ - \frac{\widehat{B}}{2} - \frac{180^\circ - \widehat{C}}{2} - \widehat{C} = 90^\circ - \frac{\widehat{B} + \widehat{C}}{2} = \frac{\widehat{A}}{2} = \widehat{PAI}.$$
Do đó $APIF$ nội tiếp, suy ra $\widehat{IFA} = 180^\circ - \widehat{IPA} = 90^\circ$, tức $CF \equiv IF \perp AD$. Vì $\widehat{FCA} = \widehat{FCD}$ nên $FA = FD$ (1). Tương tự $EA = EG$ (2). Hơn nữa $ME \equiv MN \perp CI \equiv CF \perp AD \Rightarrow ME \parallel AD$, kết hợp (2) cho $MG = MD$ (3).

Từ (1), (2), (3) suy ra $(S)$ chính là đường tròn ngoại tiếp $\triangle MEF$. Dùng $SM = SF,\; EF \parallel GD,\; BM = BP,\; CM = CN$:
$$\widehat{SMC} = \widehat{SMF} + \widehat{FMC} = 90^\circ - \frac{1}{2}\widehat{MSF} + \widehat{PMB} = 90^\circ - \widehat{CMN} + \widehat{PMB} = 90^\circ - \frac{\widehat{C}}{2} + \frac{\widehat{B}}{2} = \frac{\widehat{A}}{2} + \widehat{B} = \widehat{AQC}.$$
Vậy $MS \parallel AQ \equiv AI$ (đpcm).

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương 8 bạn ở Bắc Ninh, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Bình Định, TP. Hồ Chí Minh, Sóc Trăng và Cần Thơ.

---

## Bài L1/511
*Một con lắc đơn dao động điều hòa trong không khí với chu kì $T_0 = 2{,}0000\text{ s}$. Tích điện cho con lắc rồi đặt trong điện trường đều nằm ngang. Khi cân bằng dây treo lệch góc $\alpha = 3^\circ$ so với phương thẳng đứng. Xác định chu kì dao động mới.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ giải bài L1/511">
  <figcaption>Con lắc đơn trong điện trường đều nằm ngang</figcaption>
</figure>

**Lời giải.** Trong không khí $T_0 = 2\pi\sqrt{\frac{l}{g}}$. Trong điện trường ngang, gia tốc hiệu dụng là $g' = \sqrt{g^2 + \left(\frac{qE}{m}\right)^2}$, với $\frac{qE}{m} = g\tan 3^\circ$. Do đó:
$$T = T_0 \sqrt{\frac{g}{g'}} = 2\sqrt{\frac{1}{\sqrt{1 + \tan^2 3^\circ}}} = 2\sqrt{\cos 3^\circ} \approx 1{,}9986\text{ s}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng hai bạn Ngô Văn Minh Thắng (Hà Nội) và Cao Trung Hiếu (Hưng Yên).

---

## Bài L2/511
*Đặt điện áp xoay chiều $u = U_0\cos\omega t$ vào hai đầu tụ điện. Tại $t_1, t_2$ có $u_1 = 60\text{ V},\; i_1 = \sqrt{3}\text{ A}$ và $u_2 = 60\sqrt{2}\text{ V},\; i_2 = \sqrt{2}\text{ A}$. Tính $U_0, I_0$.*

**Lời giải.** Do $u$ và $i$ vuông pha nên $\left(\frac{i}{I_0}\right)^2 + \left(\frac{u}{U_0}\right)^2 = 1$. Thay hai cặp số liệu:
$$\begin{cases} \frac{3}{I_0^2} + \frac{3600}{U_0^2} = 1 \\ \frac{2}{I_0^2} + \frac{7200}{U_0^2} = 1 \end{cases} \iff U_0 = 120\text{ V},\quad I_0 = 2\text{ A}.$$

*Nhận xét (Nguyễn Xuân Quang):* Biểu dương 3 bạn ở Cần Thơ, Bạc Liêu và Hà Nội có lời giải đúng.
