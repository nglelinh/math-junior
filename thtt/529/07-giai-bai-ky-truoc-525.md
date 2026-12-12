---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/525 – T12/525, L1/525 – L2/525)"
slug: "07-giai-bai-ky-truoc-525"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 529
month: 7
year: 2021
magazine_pages: "21–30"
pages: "21–30"
lang: vi
permalink: /thtt/529/07-giai-bai-ky-truoc-525/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/525

*Tìm bốn số nguyên tố $a, b, c, d$ thỏa mãn $a > 3b > 6c > 12d$ và $a^2 - b^2 + c^2 - d^2 = 1749$.*

**Lời giải.** Từ giả thiết có $a > 3b,\ b > 2c,\ c > 2d$. Trong bốn số $a, b, c, d$ thỏa mãn $a^2 - b^2 + c^2 - d^2 = 1749$ thì phải có ít nhất một số chẵn, số nguyên tố chẵn duy nhất là $2$, mà $a > b > c > d$ nên chỉ xảy ra $d = 2$, dẫn đến $c > 2d = 4$ nên $c \ge 5$.

Thay $d = 2$ vào đẳng thức trên được $a^2 - b^2 + c^2 = 1749 + 2^2 = 1753$. Ta có
$$1753 = a^2 - b^2 + c^2 > 9b^2 - b^2 + 25 = 8b^2 + 25,$$
hay $8b^2 < 1728$, suy ra $b^2 < 216$. Do $b$ là số nguyên tố thì $b \le 13$ vì $17^2 = 289$. Từ $2c < b \le 13$ và $c \ge 5$ nên $c = 5$. Vì $b > 2c = 10$ nên chỉ xảy ra $b = 11$ hoặc $b = 13$.

- Với $b = 11$ thì $1753 = a^2 - 121 + 25 \Rightarrow a^2 = 1849 \Rightarrow a = 43$ là số nguyên tố.
- Với $b = 13$ thì $1753 = a^2 - 169 + 25 \Rightarrow a^2 = 1897$ nên $a$ không là số nguyên.

Vậy bốn số nguyên tố cần tìm là $a = 43,\ b = 11,\ c = 5,\ d = 2$.

*Nhận xét (Nguyễn Việt Hải):* Có thể đánh giá trực tiếp $1749 = a^2 - b^2 + c^2 - d^2 > 9b^2 - b^2 + 3d^2 = 8b^2 + 12 \Rightarrow b^2 < 218 \Rightarrow b \le 13$. Các bạn có lời giải đúng đến từ Hà Nội, Nghệ An, Sóc Trăng.

## Bài T2/525

*Cho tam giác $ABC$ cân tại $A$ ($\widehat{A} = 20^\circ$). Gọi $D, E$ là hai điểm thuộc $AC$ sao cho $D$ nằm giữa $A$ và $E$, $AD = CE = BC$. Tính số đo góc $\widehat{DBE}$.*

**Lời giải.** *(Dựa trên ý tưởng của lời giải các bạn gửi)* Ta dựng tam giác đều $BCK$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/525">
</figure>

Do tam giác cân $ABC$ có góc $\widehat{A} = 20^\circ$ cho nên $\widehat{B} = 80^\circ$. Ta có $\widehat{CBE} = \dfrac{180^\circ - 80^\circ}{2} = 50^\circ$ vì tam giác $CEB$ cân tại $C$. Vì $\widehat{B} = 80^\circ$ và $\widehat{KBC} = 60^\circ$, cho nên $\widehat{ABK} = 80^\circ - 60^\circ = 20^\circ$.

Dễ thấy hai tam giác $ABK$ và $BAD$ bằng nhau (c.g.c) cho ta $BD = AK$, và do đó hai tam giác $AKD$ và $BDK$ bằng nhau (c.c.c). Hai cặp tam giác bằng nhau này cho ta $2$ cặp góc tương ứng bằng nhau $\widehat{ABD} = \widehat{BAK} = 10^\circ$ và $\widehat{DBK} = \widehat{KAD} = 10^\circ$. Mặt khác ta có:
$$\widehat{EBK} = \widehat{CBK} - \widehat{EBC} = 60^\circ - 50^\circ = 10^\circ.$$
Vậy $\widehat{DBE} = \widehat{EBK} + \widehat{DBK} = 20^\circ$.

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn đọc ở Nghệ An, Vĩnh Phúc, Quảng Trị, Sóc Trăng, Điện Biên có đáp số đúng.

## Bài T3/525

*Cho đa thức $f(x) = x^2 + ax + b$ trong đó $a, b$ là các số nguyên. Chứng minh rằng luôn tồn tại số nguyên $m$ để $f(m) = f(2021)\cdot f(2022)$.*

**Lời giải.** Trước hết ta chứng minh rằng:
$$f(f(x) + x) = f(x)\cdot f(x + 1),\ \forall x \quad (1).$$

Thật vậy, ta có vế trái
$$\begin{aligned}
f(f(x) + x) &= (f(x) + x)^2 + a(f(x) + x) + b \\
&= f^2(x) + 2f(x)\cdot x + x^2 + af(x) + ax + b \\
&= f^2(x) + 2f(x)\cdot x + af(x) + f(x) \\
&= f(x)[f(x) + 2x + a + 1] \\
&= f(x)[x^2 + ax + b + 2x + a + 1] \\
&= f(x)[(x + 1)^2 + a(x + 1) + b] = f(x)\cdot f(x + 1).
\end{aligned}$$

Hệ thức $(1)$ được chứng minh. Với $x = 2021$ và đặt $m = f(2021) + 2021$ ta có $m$ là số nguyên thỏa mãn $f(m) = f(2021)\cdot f(2022)$. Bài toán được chứng minh.

*Nhận xét (Nguyễn Anh Dũng):* Điều then chốt của bài toán là chứng minh hệ thức $(1)$. Nhiều bạn ở Thanh Hóa, Hà Tĩnh, Phú Thọ, Nghệ An, Hà Nội, Hưng Yên, Sóc Trăng có lời giải tốt.

## Bài T4/525

*Cho $M$ là một điểm nằm bên trong tam giác $ABC$ sao cho $\widehat{MBA} = \widehat{MCA}$. Dựng hình bình hành $BMCD$. Chứng minh rằng đường phân giác của góc $\widehat{BAC}$ và đường phân giác của góc $\widehat{MCD}$ vuông góc với nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/525">
</figure>

**Lời giải.**

*Cách 1.* Gọi $P$ là giao điểm của phân giác các góc $\widehat{BAC}$ và $\widehat{MCD}$. Ta có:
$$\begin{aligned}
\widehat{PAC} + \widehat{ACP} &= \frac{\widehat{BAC}}{2} + \widehat{ACM} + \widehat{MCP} \\
&= \frac{\widehat{BAC}}{2} + \frac{\widehat{ACM}}{2} + \frac{\widehat{ABM}}{2} + \frac{\widehat{MCB} + \widehat{BCD}}{2} \\
&= \frac{\widehat{BAC}}{2} + \frac{\widehat{ACM} + \widehat{MCB}}{2} + \frac{\widehat{ABM} + \widehat{MBC}}{2} \\
&= \frac{\widehat{BAC}}{2} + \frac{\widehat{ACB}}{2} + \frac{\widehat{CBA}}{2} = 90^\circ.
\end{aligned}$$
Suy ra $\widehat{APC} = 90^\circ$, hay $AP \perp CP$. Ta có điều phải chứng minh.

*Cách 2 (Theo bạn Ngô Thị An Bình, 9E, THCS Đặng Thai Mai, TP. Vinh, Nghệ An).* Gọi $P$ là giao điểm của phân giác các góc $\widehat{BAC}$ và $\widehat{MCD}$. Vẽ tia $Cx \parallel AB$ và $Cx$ thuộc nửa mặt phẳng bờ $BC$ không chứa $A$. Dễ thấy $\widehat{MBA} = \widehat{DCx}$ (vì $BM \parallel CD,\ BA \parallel Cx$). Mà $\widehat{MBA} = \widehat{MCA}$ nên $\widehat{MCA} = \widehat{DCx}$. Suy ra $CP$ là phân giác trong của góc $\widehat{ACx}$. Lại có $\widehat{BAC} + \widehat{ACx} = 180^\circ$ (trong cùng phía), suy ra $\widehat{PAC} + \widehat{ACP} = 90^\circ$. Vậy $AP \perp CP$.

*Nhận xét (Nguyễn Thanh Hồng):* Nhiều bạn ở Nghệ An, Hà Nội, Phú Thọ, Hưng Yên, Hà Tĩnh có lời giải tốt.

## Bài T5/525

*Giải hệ phương trình:*
$$\begin{cases} xyz + x + y + z = xy + yz + zx + 2 & (1) \\ \dfrac{1}{x^2 - x + 1} + \dfrac{1}{y^2 - y + 1} + \dfrac{1}{z^2 - z + 1} = 1 & (2) \end{cases}$$

**Lời giải.** Biến đổi phương trình $(1)$, ta có:
$$(1) \Leftrightarrow xy(z - 1) - y(z - 1) - x(z - 1) + (z - 1) = 1 \Leftrightarrow (x - 1)(y - 1)(z - 1) = 1 \quad (3).$$

Theo $(3)$, ta có thể đặt:
$$x - 1 = \frac{bc}{a^2};\quad y - 1 = \frac{ca}{b^2};\quad z - 1 = \frac{ab}{c^2} \quad (abc \ne 0).$$

Suy ra $x^2 - x + 1 = \left(\dfrac{bc}{a^2} + 1\right)^2 - \dfrac{bc}{a^2} = \dfrac{a^4 + a^2 bc + b^2 c^2}{a^4}$. Tương tự cho $y^2 - y + 1$ và $z^2 - z + 1$.

Gọi vế trái của $(2)$ là $Q$ và áp dụng bất đẳng thức Schwarz, ta có (vì $a^4 + a^2 bc + b^2 c^2 = \left(a^2 + \dfrac{1}{2}bc\right)^2 + \dfrac{3}{4}b^2 c^2 > 0$):
$$Q = \frac{a^4}{a^4 + a^2 bc + b^2 c^2} + \frac{b^4}{b^4 + ab^2 c + c^2 a^2} + \frac{c^4}{c^4 + abc^2 + a^2 b^2} \ge \frac{(a^2 + b^2 + c^2)^2}{a^4 + b^4 + c^4 + abc(a + b + c) + a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

Mặt khác $abc(a + b + c) = ab\cdot ca + ab\cdot bc + ca\cdot bc \le a^2 b^2 + b^2 c^2 + c^2 a^2$. Dấu bằng xảy ra khi và chỉ khi $a = b = c$. Do đó:
$$Q \ge \frac{(a^2 + b^2 + c^2)^2}{a^4 + b^4 + c^4 + 2(a^2 b^2 + b^2 c^2 + c^2 a^2)} = \frac{(a^2 + b^2 + c^2)^2}{(a^2 + b^2 + c^2)^2} = 1.$$

$Q = 1$ khi và chỉ khi $a = b = c$. Từ đó $x = y = z = 2$. Vậy hệ phương trình có nghiệm duy nhất $(x; y; z) = (2; 2; 2)$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Có thể đặt trực tiếp $x - 1 = a,\ y - 1 = b,\ z - 1 = c$ với $abc = 1$. Tuyên dương các bạn ở Phú Thọ, Hà Nội, Hưng Yên, Nghệ An, Sóc Trăng có lời giải tốt.

## Bài T6/525

*Cho các số thực $x, y, z$ lớn hơn $1$ thỏa mãn $x + y + z + 2 = xyz$. Chứng minh rằng*
$$\sqrt{x^2 - 1} + \sqrt{y^2 - 1} + \sqrt{z^2 - 1} \ge 3\sqrt{3}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** Nhận xét:
$$x + y + z + 2 = xyz \Leftrightarrow (x + 1)(y + 1) + (y + 1)(z + 1) + (z + 1)(x + 1) = (x + 1)(y + 1)(z + 1) \Leftrightarrow a + b + c = 1,$$
trong đó kí hiệu $a = \dfrac{1}{x + 1},\ b = \dfrac{1}{y + 1},\ c = \dfrac{1}{z + 1}$. Chú ý $x, y, z > 1 \Rightarrow \dfrac{1}{2} > a, b, c > 0$.

Ta có $a = \dfrac{1}{x + 1} \Rightarrow x = \dfrac{1 - a}{a}$, suy ra:
$$\sqrt{x^2 - 1} = \sqrt{\frac{(1 - a)^2}{a^2} - 1} = \frac{\sqrt{1 - 2a}}{a} = \frac{1 - 2a}{\sqrt{a\cdot a\cdot (1 - 2a)}} \ge 3\sqrt{3}(1 - 2a),$$
vì theo bất đẳng thức Cauchy cho ba số thực dương thì $a\cdot a\cdot (1 - 2a) \le \left(\dfrac{a + a + (1 - 2a)}{3}\right)^3 = \dfrac{1}{27}$.

Tương tự: $\sqrt{y^2 - 1} \ge 3\sqrt{3}(1 - 2b),\ \sqrt{z^2 - 1} \ge 3\sqrt{3}(1 - 2c)$. Do đó:
$$\sqrt{x^2 - 1} + \sqrt{y^2 - 1} + \sqrt{z^2 - 1} \ge 3\sqrt{3}[3 - 2(a + b + c)] = 3\sqrt{3}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3} \Leftrightarrow x = y = z = 2$. Bất đẳng thức đã được chứng minh.

*Nhận xét (Nguyễn Minh Đức):* Nhiều bạn ở Phú Thọ, Hà Nội, Hà Tĩnh, Quảng Bình, Lâm Đồng, Bình Định, Bà Rịa – Vũng Tàu, Đồng Tháp, Tiền Giang, Sóc Trăng có lời giải tốt.

## Bài T7/525

*Tìm tất cả các tam giác $ABC$ có độ dài các cạnh là các số nguyên dương thỏa mãn độ dài cạnh $AC$ bằng độ dài phân giác trong góc $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t7.svg' | relative_url }}" alt="Hình vẽ giải Bài T7/525">
</figure>

**Lời giải.** Kí hiệu $AD = l_A$ là độ dài đường phân giác trong của góc $A$. Từ $C$ kẻ đường thẳng song song với $AD$ cắt $BA$ kéo dài tại $E$. Ta có các tính chất quen thuộc của đường phân giác:
1. $\dfrac{AB}{AC} = \dfrac{BD}{DC}$;
2. $l_A = \dfrac{2bc\cos\frac{A}{2}}{b + c}$;
3. $l_A^2 = bc - \dfrac{a^2 bc}{(b + c)^2}$.

*Cách giải 1 (của người ra đề).* Từ giả thiết và tính chất 3 ta có $b^2 = l_A^2 = bc - \dfrac{a^2 bc}{(b + c)^2}$. Suy ra:
$$a^2 c = (c - b)(b + c)^2 \Leftrightarrow \frac{a^2}{c^2} = \left(1 - \frac{b}{c}\right)\left(1 + \frac{b}{c}\right)^2 \quad (1).$$

Đặt $\dfrac{a}{c} = \dfrac{m}{n}$ và $\dfrac{b}{c} = \dfrac{r}{s}$ với $(m, n) = 1$ và $(r, s) = 1$. Khi ấy $(1)$ trở thành $\dfrac{m^2}{n^2} = \dfrac{(s - r)(s + r)^2}{s^3}$ $(2)$. Từ $(2)$ ta có $m^2 = (s - r)(s + r)^2$ và $n^2 = s^3$. Chứng tỏ $s - r$ và $s$ là số chính phương. Đặt $s = t^2$ và $s - r = k^2$. Khi ấy $r = t^2 - k^2,\ m = k(2t^2 - k^2)$ và $n = t^3$. Đặt $a = mx,\ c = nx,\ b = ry,\ c = sy$, ta có $y = tx$, do đó:
$$a = xk(2t^2 - k^2),\quad b = xt(t^2 - k^2),\quad c = xt^3 \quad (3)$$
với $x, t, k \in \mathbb{N}^*,\ t > k$ và $(t, k) = 1$. Dễ kiểm tra $(3)$ thỏa mãn bất đẳng thức tam giác và điều kiện $l_A = b$.

*Cách giải 2 (của bạn Phạm Gia Hưng, 10 Toán 1, THPT chuyên Võ Nguyên Giáp, Quảng Bình).* Gọi $H$ là trung điểm $CD$. Do $AD = AC = b$ nên tam giác $ACD$ cân với $AH$ vừa là đường cao vừa là đường phân giác. Đặt $CD = n\ (n \in \mathbb{Z}^+)$. Ta có $\sin\dfrac{A}{4} = \sin\widehat{HAC} = \dfrac{HC}{AC} = \dfrac{n}{2b}$, suy ra:
$$\cos\frac{A}{2} = 1 - 2\sin^2\frac{A}{4} = \frac{2b^2 - n^2}{2b^2}.$$
Từ $l_A = \dfrac{2bc\cos\frac{A}{2}}{b + c} = b$ suy ra $c = \dfrac{b}{2\cos\frac{A}{2} - 1} = \dfrac{b^3}{b^2 - n^2}$. Theo tính chất 1 ta có $BD = \dfrac{DC\cdot AB}{AC} = \dfrac{b^2 n}{b^2 - n^2}$, nên $a = BD + DC = \dfrac{2b^2 n - n^3}{b^2 - n^2}$. Bằng phép đồng dạng, tất cả các tam giác cần tìm có độ dài các cạnh tỉ lệ với $c = t^3,\ b = t^3 - tk^2,\ a = 2t^2 k - k^3\ (t, k \in \mathbb{N}^*,\ t > k)$ (tức là nhân thêm hệ số tỉ lệ thích hợp).

*Gợi ý cách giải 3 (Tạ Duy Phượng):* Đặt $BD = x,\ DC = y$, dùng $BH = c\sin\dfrac{3A}{4}$ để suy ra trực tiếp hệ thức $ca^2 = (b + c)^2(c - b)$.

## Bài T8/525

*Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại hai điểm $A, B$. Qua điểm $C$ nằm trên tia đối của tia $BA$ dựng các tiếp tuyến $CD, CE$ của $(O)$. Đoạn thẳng $DE$ cắt $(O')$ tại $F$. Tiếp tuyến của $(O')$ tại $F$ cắt $CD, CE$ lần lượt tại $M$ và $N$. Chứng minh rằng tứ giác $ABMN$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/525">
</figure>

**Lời giải.** Ta giải bài toán trong trường hợp điểm $D$ nằm trong đường tròn $(O')$, trường hợp điểm $E$ nằm trong đường tròn $(O')$ chứng minh tương tự. Giả sử $DE$ cắt đường tròn $(O')$ tại $P$ khác $F$, $CP$ cắt đường tròn $(O')$ tại $Q$ khác $P$.

Từ $\overline{CQ}\cdot\overline{CP} = \overline{CB}\cdot\overline{CA} = CE^2 \Rightarrow \triangle CQE \sim \triangle CEP$ (c.g.c) $\Rightarrow \widehat{CEQ} = \widehat{CPE}$ $(1)$.

Cũng từ $CD^2 = CE^2 = \overline{CQ}\cdot\overline{CP} \Rightarrow \triangle CQD \sim \triangle CDP$ (c.g.c) $\Rightarrow \widehat{CDQ} = \widehat{CPE}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{CEQ} = \widehat{CDQ} \Rightarrow$ tứ giác $DECQ$ nội tiếp đường tròn đường kính $OC$. Gọi $K$ là giao điểm của $AB$ và tiếp tuyến tại $F$ của đường tròn $(O')$; $H$ là trung điểm của $AB$. Khi đó, chú ý rằng $KF$ là tiếp tuyến của đường tròn $(O')$ nên:
$$\widehat{QHK} = \widehat{QEC} = \widehat{QPE} = \widehat{QFK}.$$

Do đó tứ giác $FHQK$ nội tiếp đường tròn đường kính $KO'$, suy ra $\widehat{KQO'} = 90^\circ$ hay $KQ$ là tiếp tuyến của đường tròn $(O')$ $(3)$.

Mặt khác vì $\widehat{QFM} = \widehat{QHC} = \widehat{QDM}$ nên tứ giác $DFMQ$ nội tiếp. Từ đó $\widehat{NCQ} = \widehat{FDQ} = \widehat{NMQ} \Rightarrow$ tứ giác $CMQN$ nội tiếp và do $KQ$ là tiếp tuyến của đường tròn $(O')$ nên $\widehat{DMQ} = \widehat{QFP} = \widehat{KQC}$, dẫn đến $KQ$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $CMQ$, hay $KQ$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $CMN$. Từ $(3)$ suy ra $KB\cdot KA = KQ^2 = KM\cdot KN$. Điều này chứng tỏ tứ giác $ABMN$ nội tiếp (đpcm).

*Nhận xét (Hồ Quang Vinh):* Các bạn Phạm Gia Hưng (Quảng Bình), Nguyễn Huy Hoàng (Bình Định), Phạm Hồng Đăng Khoa (Tây Ninh), Thái Quang Phát (TP. Hồ Chí Minh) có lời giải tốt (chủ yếu dùng bổ đề đường tròn đồng trục).

## Bài T9/525

*Chứng minh rằng với mọi số nguyên dương $n$ ta có:*
$$\frac{1}{1}C_{8n-1}^1 - \frac{1}{2}C_{8n-1}^3 + \frac{1}{3}C_{8n-1}^5 - \dots - \frac{1}{2n-2}C_{8n-1}^{4n-5} + \frac{1}{2n-1}C_{8n-1}^{4n-3} \le \frac{(8n-1)!}{((4n)!)^2} - \frac{7}{4} \quad (1).$$

**Lời giải.** Với $i$ là đơn vị ảo ta có:
$$(1 + i)^{8n} = (2i)^{4n} = 2^{4n}\cdot i^{4n} = 2^{4n}\cdot (i^2)^{2n} = 16^n.$$

Đồng thời:
$$(1 + i)^{8n} = \left(C_{8n}^0 - C_{8n}^2 + C_{8n}^4 - \dots - C_{8n}^{8n-2} + C_{8n}^{8n}\right) + \left(C_{8n}^1 - C_{8n}^3 + \dots - C_{8n}^{8n-1}\right)i.$$

Do đó $C_{8n}^0 - C_{8n}^2 + C_{8n}^4 - \dots - C_{8n}^{4n-2} + C_{8n}^{4n} - C_{8n}^{4n+2} + \dots + C_{8n}^{8n} = 16^n$, hay $2C_{8n}^0 - 2C_{8n}^2 + 2C_{8n}^4 - \dots - 2C_{8n}^{4n-2} + C_{8n}^{4n} = 16^n$. Dẫn tới:
$$C_{8n}^0 - C_{8n}^2 + C_{8n}^4 - \dots + C_{8n}^{4n-4} - C_{8n}^{4n-2} = \frac{1}{2}(16^n - C_{8n}^{4n}) \quad (2).$$

Áp dụng công thức $C_{m+1}^{k+1} = \dfrac{m+1}{k+1}C_m^k$, từ $(2)$ ta có:
$$1 - \frac{8n}{2}C_{8n-1}^1 + \frac{8n}{4}C_{8n-1}^3 - \dots + \frac{8n}{4n-4}C_{8n-1}^{4n-5} - \frac{8n}{4n-2}C_{8n-1}^{4n-3} = \frac{1}{2}(16^n - C_{8n}^{4n})$$
$$\Leftrightarrow \frac{1}{1}C_{8n-1}^1 - \frac{1}{2}C_{8n-1}^3 + \dots - \frac{1}{2n-2}C_{8n-1}^{4n-5} + \frac{1}{2n-1}C_{8n-1}^{4n-3} = \frac{C_{8n}^{4n} + 2 - 16^n}{8n} \quad (3).$$

Nhận thấy $16^n = (1 + 15)^n \ge C_n^0 + 15C_n^1 = 1 + 15n \ge 2 + 14n \Rightarrow \dfrac{2 - 16^n}{8n} \le -\dfrac{7}{4}$ $(4)$.

Hơn nữa: $\dfrac{1}{8n}C_{8n}^{4n} = \dfrac{1}{8n}\cdot\dfrac{(8n)!}{((4n)!)^2} = \dfrac{(8n-1)!}{((4n)!)^2}$ $(5)$. Từ $(3), (4), (5)$ suy ra đpcm. Đẳng thức xảy ra khi $n = 1$.

*Nhận xét (Trần Hữu Nam):* Đây là bài toán khó về bất đẳng thức tổ hợp. Chỉ có bạn Trần Văn Quân (11 Toán 1, THPT chuyên Hưng Yên) giải đúng bài này.

## Bài T10/525

*Cho dãy số $(a_n)$ xác định bởi*
$$\begin{cases} a_1 = 1,\ a_2 = 3 \\ \log_2 a_{n+2} = \log_3(a_n + 1),\ \forall n = 1, 2, \dots \end{cases}$$
*Chứng minh rằng dãy số $(a_n)$ hội tụ và tìm giới hạn ấy.*

**Lời giải.** *(Của bạn Phạm Gia Hưng, 10 Toán 1, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới, Quảng Bình).* Xét hàm số $f(x) = \log_2 x - \log_3(x + 1)$ ($x > 0$). Ta có:
$$f'(x) = \frac{1}{x\ln 2} - \frac{1}{(x + 1)\ln 3} > 0,\ \forall x \in \mathbb{R}^+.$$
Vì $f(2) = 0$ nên $x = 2$ là nghiệm duy nhất của phương trình $\log_2 x = \log_3(x + 1)$ $(1)$, đồng thời $\log_2 x < \log_3(x + 1)$ với mọi $x \in (0; 2)$ và $\log_2 x > \log_3(x + 1)$ với mọi $x > 2$.

Xét hai dãy con $(a_{2k})$ và $(a_{2k-1})$.
- Bằng quy nạp ta chứng minh $a_{2k} > 2,\ \forall k \in \mathbb{N}^*$: Với $k = 1$, $a_2 = 3 > 2$. Giả sử $a_{2k} > 2$, khi đó $\log_2(a_{2k+2}) = \log_3(a_{2k} + 1) > \log_3(2 + 1) = 1 \Rightarrow a_{2k+2} > 2$.
- Chứng minh $(a_{2k})$ là dãy giảm: Do $\log_2 x > \log_3(x + 1),\ \forall x > 2$ nên $\log_2(a_{2k+2}) = \log_3(a_{2k} + 1) < \log_2(a_{2k}) \Rightarrow a_{2k+2} < a_{2k}$. Do đó tồn tại $\lim a_{2k} = L_1$. Chuyển qua giới hạn được $\log_2(L_1) = \log_3(L_1 + 1) \Rightarrow L_1 = 2$.
- Tương tự ta chứng minh được $(a_{2k-1})$ là dãy tăng và bị chặn trên bởi $2$, có giới hạn $L_2 = 2$.

Vậy dãy $(a_n)$ hội tụ và $\lim a_n = 2$.

*Nhận xét (Đặng Hùng Thắng):* Ngoài bạn Hưng, nhiều bạn ở Phú Thọ, Quảng Bình, Lâm Đồng, TP. Hồ Chí Minh, Tiền Giang cũng có lời giải tốt.

## Bài T11/525

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ sao cho $f(x + y^4) = f(x) + yf(y^3),\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** *(Theo đa số các bạn).* Kí hiệu phương trình đã cho là $(1)$. Với $x = 0,\ y = 1$ ta được $f(0) = 0$. Với $x = 0$ và sử dụng $f(0) = 0$, ta được:
$$f(y^4) = yf(y^3),\ \forall y \in \mathbb{R} \quad (2).$$

Thay $y$ bởi $-y$ trong $(2)$ thì $f(y^4) = -yf(-y^3),\ \forall y \in \mathbb{R}$ $(3)$. Từ $(2)$ và $(3)$ suy ra $f(y^3) = -f(-y^3)$, tức $f$ là hàm lẻ. Tiếp theo, thế $(2)$ vào $(1)$ ta được:
$$f(x + y^4) = f(x) + f(y^4),\ \forall x, y \in \mathbb{R} \Leftrightarrow f(x + y) = f(x) + f(y),\ \forall x \in \mathbb{R},\ y \ge 0 \quad (4).$$

Với $x < 0,\ y < 0$, ta có $-x > 0,\ -y > 0$ và $f(x + y) = -f(-x - y) = -[-f(x) - f(y)] = f(x) + f(y)$. Kết hợp với $(4)$ suy ra $f$ là hàm cộng tính trên $\mathbb{R}$.

Trong $(2)$, lần lượt thay $y$ bởi $x + 1$ và $x - 1$ và sử dụng tính cộng tính của $f$, ta có:
$$f(x^4) + 4f(x^3) + 6f(x^2) + 4f(x) + f(1) = (x + 1)[f(x^3) + 3f(x^2) + 3f(x) + f(1)],\ \forall x \in \mathbb{R} \quad (5);$$
$$f(x^4) - 4f(x^3) + 6f(x^2) - 4f(x) + f(1) = (x - 1)[f(x^3) - 3f(x^2) + 3f(x) - f(1)],\ \forall x \in \mathbb{R} \quad (6).$$

Cộng $(5)$ và $(6)$ và để ý $f(x^4) = xf(x^3)$ ta thu được $f(x^2) = xf(x),\ \forall x \in \mathbb{R}$ $(7)$. Trong $(7)$ thay $x$ bởi $x + 1$:
$$f(x^2) + 2f(x) + f(1) = (x + 1)[f(x) + f(1)] \Leftrightarrow xf(x) + 2f(x) + f(1) = (x + 1)[f(x) + f(1)] \Leftrightarrow f(x) = cx,\ \forall x \in \mathbb{R},$$
trong đó $c = f(1)$. Thử lại thấy $f(x) = cx$ thỏa mãn bài toán.

*Nhận xét (Nguyễn Văn Mậu):* Lưu ý không được suy trực tiếp hàm cộng tính là tuyến tính mà không chứng minh. Các bạn ở Bà Rịa – Vũng Tàu, Bình Định, Hưng Yên, Sóc Trăng, Vĩnh Phúc có lời giải đúng.

## Bài T12/525

*Cho tứ giác $ABCD$. Điểm $E$ thuộc $AB$. Điểm $F$ thay đổi trên $CD$. Các điểm $M, N$ theo thứ tự là hình chiếu của $C, D$ trên $EF$. $P$ là giao điểm của đường thẳng qua $M$ vuông góc với $AD$ và đường thẳng qua $N$ vuông góc với $BC$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $MNP$ chạy trên một đường tròn cố định.*

**Lời giải 1** *(của bạn Phùng Thu Thảo, 12T, THPT chuyên ĐHSP Hà Nội, Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t12-1.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/525 — Lời giải 1">
</figure>

Gọi $S$ là tâm của đường tròn $(MNP)$; $H$ là hình chiếu của $E$ trên $CD$; $(I), (J)$ là các đường tròn đường kính $EC, ED$. Dễ thấy $M, H$ thuộc $(I)$ và $N, H$ thuộc $(J)$. Gọi $X, Y$ theo thứ tự là giao điểm thứ hai của $SM, SN$ với $(I), (J)$. Dễ thấy:
$$(MX, ME) \equiv (MS, MN) \equiv \frac{1}{2}(\overrightarrow{MS}, \overrightarrow{SN}) \equiv \frac{\pi}{2} + (PM, PN) \equiv \frac{\pi}{2} + (AD, BC) \pmod{\pi}.$$

Từ đó, chú ý rằng $AD, BC, (I)$ và $E$ cố định, suy ra $X$ cố định $(1)$. Tương tự $Y$ cố định $(2)$. Lại có:
$$(SX, SY) \equiv (SM, SN) \equiv (SM, NM) + (MN, SN) \equiv (XM, EM) + (EN, YN) \equiv (XH, EH) + (EH, YH) \equiv (HX, HY) \pmod{\pi} \quad (3).$$

Từ $(1), (2)$ và $(3)$, chú ý rằng $H$ cố định, suy ra $S$ chạy trên một đường tròn cố định $(XYH)$.

**Lời giải 2.** Ta cần có một bổ đề quen thuộc: *Cho hai đường tròn $(O), (O')$ cắt nhau tại $A, B$. Một đường thẳng bất kì đi qua $B$ và theo thứ tự cắt $(O), (O')$ tại $M, M'$. Khi đó tam giác $AMM'$ đồng dạng cùng hướng với tam giác $AOO'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-07-t12-2.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/525 — Lời giải 2">
</figure>

Gọi $S$ là tâm đường tròn ngoại tiếp tam giác $(MNP)$; $H$ là hình chiếu của $E$ trên $CD$; $K, L$ theo thứ tự là trung điểm của $CD, MN$; $(U), (V)$ theo thứ tự là các đường tròn đường kính $EC, EK$. Vì $CM \perp EM$ nên $M \in (U)$. Vì $CM \parallel DN$ (cùng vuông góc $MN$) và $K, L$ là trung điểm $CD, MN$ nên $KL \perp MN \equiv EL$, do đó $L \in (V)$ $(1)$.

Dễ thấy $E, H$ là giao điểm của $(U)$ và $(V)$. Theo bổ đề trên, $\triangle HML$ đồng dạng cùng hướng với $\triangle HUV$, tức $\triangle HML$ có hình dạng không đổi $(2)$. Vì $S$ là tâm $(MNP)$ và $L$ là trung điểm $MN$ nên $SL \perp ML$ và $(SL, SM) \equiv (PM, PN) \equiv (AD, BC) \pmod{\pi}$, suy ra $\triangle SML$ có hình dạng không đổi $(3)$. Từ $(2)$ và $(3)$ suy ra $\triangle HLS$ luôn đồng dạng cùng hướng với chính nó. Do đó tồn tại phép vị tự quay tâm $H$ biến $L$ thành $S$, nên $S$ luôn thuộc một đường tròn cố định (ảnh của $(V)$ qua phép vị tự quay đó).

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó; ngoài bạn Thảo còn bốn bạn ở Hưng Yên, Hà Nội, Quảng Bình, TP. Hồ Chí Minh tham gia giải.

## Bài L1/525

*Sóng dọc truyền trong một môi trường với bước sóng $\lambda = 15\text{ cm}$ và biên độ không đổi $A = 5\sqrt{3}\text{ cm}$. Gọi $M$ và $N$ là hai điểm cùng nằm trên một phương truyền sóng mà khi chưa có sóng truyền đến lần lượt cách nguồn những khoảng $20\text{ cm}$ và $30\text{ cm}$. Xác định khoảng cách gần nhất và xa nhất giữa hai phần tử môi trường tại $M$ và $N$ khi có sóng truyền qua.*

**Lời giải.** Giả sử sóng truyền qua $M$ rồi đến $N$, thì dao động tại $M$ sớm pha hơn dao động tại $N$ là:
$$\Delta\varphi = \frac{2\pi(MN)}{\lambda} = \frac{4\pi}{3}.$$

Chọn gốc thời gian là thời điểm sóng truyền qua điểm $M$, ta có $u_1 = 5\sqrt{3}\cos\omega t\text{ (cm)}$ và $u_2 = 5\sqrt{3}\cos\left(\omega t - \dfrac{4\pi}{3}\right)\text{ (cm)}$. Độ lệch li độ của hai phần tử tại $M$ và $N$:
$$\Delta u = u_2 - u_1 = 5\sqrt{3}\left[\cos\left(\omega t - \frac{4\pi}{3}\right) - \cos(\omega t)\right] = 15\cos\left(\omega t + \frac{5\pi}{6}\right)\text{ (cm)} \Rightarrow \Delta u_{\max} = 15\text{ cm}.$$

Khoảng cách gần nhất và xa nhất giữa hai phần tử tại $M$ và $N$:
$$\begin{cases} l_{\max} = MN + \Delta u_{\max} = 10 + 15 = 25\text{ (cm)} \\ l_{\min} = |MN - \Delta u_{\max}| = |10 - 15| = 5\text{ (cm)} \end{cases}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Rất tiếc không có bạn nào giải được trọn vẹn bài toán; ba bạn ở THPT chuyên Nguyễn Quang Diêu (Đồng Tháp) tham gia được $50\%$ bài toán.

## Bài L2/525

*Đoạn mạch $AB$ gồm biến trở, cuộn cảm thuần và tụ điện mắc nối tiếp. Đặt vào hai đầu đoạn mạch điện áp $u = U\sqrt{2}\cos(\omega t)\text{ (V)}$. Khi $R = R_0$ thì công suất tiêu thụ trên đoạn mạch $AB$ đạt cực đại bằng $P_m$. Khi $R = R_1$ hoặc $R = R_2$ thì công suất tiêu thụ trên đoạn mạch $AB$ bằng nhau bằng $120\text{ W}$ và có hệ số công suất tương ứng là $k_1 = 0{,}6$ và $k_2 = 0{,}8$. Xác định giá trị của $P_m$.*

**Lời giải.** Khi $R = R_0 = |Z_L - Z_C|$ thì công suất đạt cực đại $P_m = \dfrac{U^2}{2R_0}$ $(1)$. Khi $R$ thay đổi có hai giá trị cho cùng công suất $P$ nên $R_1, R_2$ là hai nghiệm của phương trình $R^2 - \dfrac{U^2}{P}R + (Z_L - Z_C)^2 = 0$, suy ra $R_1 + R_2 = \dfrac{U^2}{P}$ $(2)$. Từ $(1)$ và $(2)$ ta có $\dfrac{P_m}{P} = \dfrac{R_1 + R_2}{2R_0}$ $(3)$.

Hệ số công suất của mạch là $k = \dfrac{R}{Z} = \dfrac{1}{\sqrt{1 + \frac{R_0^2}{R^2}}}$, suy ra:
$$k_1 = \frac{1}{\sqrt{1 + \frac{R_0^2}{R_1^2}}},\quad k_2 = \frac{1}{\sqrt{1 + \frac{R_0^2}{R_2^2}}} \quad (4).$$

Từ $(3)$ và $(4)$ ta tìm được:
$$P_m = \frac{P}{2}\left[\frac{k_1}{\sqrt{1 - k_1^2}} + \frac{k_2}{\sqrt{1 - k_2^2}}\right].$$

Thay số $P = 120\text{ W},\ k_1 = 0{,}6,\ k_2 = 0{,}8$ ta tính được $P_m = 125\text{ W}$.

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc không có bạn nào giải đúng bài này.
