---
layout: thtt_article
title: "Giải các bài toán số 139 (Bài 1/139 – Bài 10/139)"
slug: "03-giai-bai-ky-truoc-139"
section: "Giải bài kỳ trước"
issue: 142
month: "3–4"
year: 1985
magazine_pages: "7–11"
lang: vi
permalink: /thtt/142/03-giai-bai-ky-truoc-139/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 142, tr. 7)</figcaption>
</figure>

## Bài 1/139

**Đề bài.** *Tìm số tự nhiên $n$ nhỏ nhất sao cho $1984$ phân số sau đây là tối giản:*

$$\frac{1}{n^{1984} + 1984n + 3};\; \frac{2}{n^{1984} + 1984n + 4};\; \dots;\; \frac{1984}{n^{1984} + 1984n + 1986}.$$

**Lời giải.** Các phân số đã cho có dạng:

$$\frac{k}{n^{1984} + 1984n + k + 2} \qquad \text{với } k = \overline{1, 1984}.$$

Các phân số đó là tối giản khi và chỉ khi:

$$(k,\; n^{1984} + 1984n + k + 2) = 1 \qquad \forall k = \overline{1, 1984}$$

tương đương với

$$(k,\; n^{1984} + 1984n + 2) = 1 \qquad \forall k = \overline{1, 1984}.$$

Ta nhận thấy ngay rằng, với $n = 1$ thì $n^{1984} + 1984n + 2 = 1987$ là số nguyên tố, nên $(k, 1987) = 1\;\forall k = \overline{1, 1984}$. Như vậy giá trị $n = 1$ làm cho các phân số đã cho là tối giản và hơn nữa do $1$ là số tự nhiên nhỏ nhất trong tập số tự nhiên nên $n = 1$ chính là giá trị cần tìm.

**Nhận xét.** Các bạn Cao Vi Ba, Đặng Vũ Sơn (11 CT, ĐHTH Hà Nội); Đỗ Duy Khánh (11 CT, Nguyễn Văn Trỗi, Nha Trang); Lâm Tùng Giang, Nguyễn Hồ Anh Nguyên, Trần Quân, Nguyễn Hùng Sơn (11 CT, Phan Châu Trinh, Đà Nẵng); Hải Vinh (10A, Tây Sơn – Hà Nội); Nguyễn Hoài Vũ, Trần Duy Hinh (11B, 12G Trưng Vương, Qui Nhơn) và Phùng Xuân Anh (11 CT, Lam Sơn, Thanh Hóa) có lời giải tốt. Bạn Nguyễn Văn Quang (10CT, Lam Sơn, Thanh Hóa) còn chứng minh được điều khẳng định mạnh hơn: «$n = 1$ là số tự nhiên nhỏ nhất làm cho $m$ phân số sau là tối giản:

$$\frac{t}{n^m + m\cdot n + (t - 1) + k}, \qquad t = \overline{1, m},$$

với $p = m + k$ là số nguyên tố».

*N.K.M.*

## Bài 2/139

**Đề bài.** *Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $x + y + z$, biết rằng $x, y, z$ thỏa mãn phương trình:*

$$y^2 + yz + z^2 = 1 - \frac{3x^2}{2}.$$

**Lời giải** *(Hải Vinh, 10A, PTTH Tây Sơn, Hà Nội).*

$$\begin{aligned}
y^2 + yz + z^2 = 1 - \frac{3x^2}{2} &\iff 2y^2 + 2yz + 2z^2 + 3x^2 = 2 \\
&\iff (x + y + z)^2 + (x - z)^2 + (x - y)^2 = 2.
\end{aligned}$$

Bởi vậy $(x + y + z)^2 \le 2$ và đạt giá trị $(x + y + z)^2 = 2$ khi $x - z = 0$ và $x - y = 0$.

Vậy $x + y + z$ có giá trị lớn nhất là $\sqrt{2}$ khi $x = y = z = \sqrt{2/3}$ và có giá trị nhỏ nhất là $-\sqrt{2}$ khi $x = y = z = -\sqrt{2/3}$.

**Nhận xét.** Tất cả các lời giải gửi về đều đúng.

*N.Q.T.*

## Bài 3/139

**Đề bài.** *Chứng minh rằng trong $\triangle ABC$ giao điểm của đường phân giác $\widehat{ABC}$ với đường trung bình song song với $AB$, và các điểm tiếp xúc của đường tròn nội tiếp $\triangle ABC$ với $AB$ và $AC$ nằm trên một đường thẳng.*

**Lời giải** *(của Lâm Tùng Giang, 11CT, Phan Châu Trinh, Đà Nẵng).* Ta phân thành $2$ trường hợp:

**1)** Phân giác của $\widehat{B}$ cắt đường trung bình $MN$ tại $D$ ngoài đoạn $MN$. Gọi $I$ là tâm đường tròn nội tiếp, $H$ và $K$ là các điểm tiếp xúc của đường tròn nội tiếp với $AC$ và $AB$. Khi đó $IH \perp AC$, $IK \perp AB$. Ta có: $\widehat{MDB} = \widehat{DBA} = \widehat{DBC} \implies MD = BC/2$. Vậy $\triangle BDC$ vuông tại $D \implies$ tứ giác $IHDC$ nội tiếp. Từ đó

$$\widehat{DHC} = \widehat{DIC} = \frac{\widehat{B} + \widehat{C}}{2}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai3-h1.svg' | relative_url }}" alt="Bài 3/139 Trường hợp 1: D nằm ngoài đoạn MN, ba điểm D, H, K thẳng hàng">
  <figcaption>Bài 3/139 — Trường hợp 1 ($D$ ngoài đoạn $MN$)</figcaption>
</figure>

Ta cũng có $AH = AK \implies \widehat{AHK} = \frac{\widehat{B} + \widehat{C}}{2}$ $(2)$.

$(1)$ và $(2)$ cho ta thấy $\widehat{DHC} = \widehat{AHK}$. Vậy $D, H, K$ thẳng hàng.

**2)** Điểm cắt $D$ nằm trong đoạn $MN$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai3-h2.svg' | relative_url }}" alt="Bài 3/139 Trường hợp 2: D nằm trong đoạn MN, ba điểm D, H, K thẳng hàng">
  <figcaption>Bài 3/139 — Trường hợp 2 ($D$ nằm trong đoạn $MN$)</figcaption>
</figure>

Ta cũng có tam giác $BDC$ vuông góc tại $D \implies IHDC$ là tứ giác nội tiếp. Từ đó

$$\widehat{AHD} = \widehat{CID} = \frac{\widehat{B} + \widehat{C}}{2} = \widehat{AHK}.$$

Vậy $D, H, K$ thẳng hàng.

**Nhận xét.** Bạn Trần An Việt, 11CT, Phan Bội Châu, Nghệ Tĩnh có lời giải tốt. Nhiều bài xét thiếu trường hợp. Đặc biệt hai bạn Phan Phương Đạt, 8H, PTCS Trưng Vương, Hà Nội và Đỗ Thanh Sơn, 8A, PTCS Bế Văn Đàn, Hà Nội có gửi lời giải.

*N.Q.T.*

## Bài 4/139

**Đề bài.** *Cho $\triangle ABC$. Gọi $M, N, P$ là các tiếp điểm của đường tròn nội tiếp với các cạnh $BC, CA, AB$. Giả sử: $d_a$ là đường thẳng qua điểm giữa của $PN$ và vuông góc với $BC$, $d_b$ là đường thẳng qua điểm giữa của $PM$ và vuông góc với $CA$, $d_c$ là đường thẳng qua điểm giữa của $MN$ và vuông góc với $AB$. Chứng minh rằng $d_a, d_b, d_c$ đồng qui.*

**Lời giải.**

*Cách 1* *(của Nguyễn Hồ Anh Nguyên, 11 Phan Châu Trinh Đà Nẵng).* Gọi $D, E, F$ lần lượt là điểm giữa của $NP, PM$ và $MN$. Dễ dàng chứng minh được $\triangle MNP \sim \triangle DEF$.

Từ đó

$$\frac{DE}{MN} = \frac{FD}{PM}, \qquad \widehat{EDF} = \widehat{NMP}. \tag{1}$$

Gọi $O$ là tâm đường tròn nội tiếp $\triangle ABC$. Khi đó:

$$OM \perp BC, \qquad ON \perp CA \quad \text{và} \quad OP \perp AB.$$

Đồng thời do $d_a \perp BC$, $d_b \perp CA$ và $d_c \perp AB$ nên suy ra $OM \parallel d_a$, $ON \parallel d_b$ và $OP \parallel d_c$.

Gọi $K$ là giao điểm của $d_a$ và $d_b$. Xét hai tam giác $KDE$ và $OMN$ ta thấy:

- $DE \parallel MN$,
- $EK \parallel NO$ (do $EK$ nằm trên $d_b$),
- $KD \parallel OM$ (do $KD$ nằm trên $d_a$).

Suy ra $\triangle KDE \sim \triangle OMN \implies \frac{DE}{MN} = \frac{KD}{OM}$, $\widehat{KDE} = \widehat{OMN}$ $(2)$.

Từ $(1)$ và $(2)$ ta được: $\frac{FD}{PM} = \frac{KD}{OM}$; $\widehat{KDF} = \widehat{OMP} \implies \triangle KDF \sim \triangle OMP$ $(3)$.

Mặt khác, do $DF \parallel MP$ và $KD \parallel OM$ nên từ $(3)$ suy ra $FK \parallel PO$. Mà $d_c$ là đường thẳng đi qua $F$ và song song với $OP$ nên suy ra $FK$ nằm trên $d_c$. Điều này chứng tỏ $d_a, d_b, d_c$ đồng qui (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai4.svg' | relative_url }}" alt="Bài 4/139: Ba đường thẳng da, db, dc đồng quy tại K">
  <figcaption>Bài 4/139 — Ba đường thẳng $d_a, d_b, d_c$ đồng qui tại $K$</figcaption>
</figure>

*Cách 2* *(của Nguyễn Huy Toàn, Nguyễn Hoài Vũ, 10A và 11B Trưng Vương Quy Nhơn, Lâm Tùng Giang, 11CT Phan Chu Trinh Đà Nẵng).*

Gọi $O, G, Q$ lần lượt là tâm đường tròn nội tiếp $\triangle ABC$, trọng tâm $\triangle MNP$ và điểm giữa của $NP$. Dễ thấy $Q$ là ảnh của $M$ qua phép vị tự tâm $G$, tỉ số $\left(-\frac{1}{2}\right)$. Đồng thời do $Q$ nằm trên $d_a$ và $d_a \parallel OM$ (vì cùng vuông góc với $BC$) nên suy ra $d_a$ chính là ảnh của đường thẳng $OM$ qua phép vị tự vừa nêu. Hoàn toàn tương tự ta cũng có $d_b$ và $d_c$ lần lượt là ảnh của các đường thẳng $ON$ và $OP$ qua phép vị tự tâm $G$ tỉ số $(-1/2)$. Mà các đường thẳng $OM, ON, OP$ đồng quy tại $O$ nên suy ra các đường thẳng $d_a, d_b, d_c$ cũng đồng qui tại $O'$ — ảnh của $O$ qua phép vị tự tâm $G$ tỉ số $(-1/2)$ (đpcm).

**Nhận xét.** Các bạn Nguyễn Bình An, Trần Quân (10CT, 11CT Phan Châu Trinh, Đà Nẵng), Phạm Xuân Lộc ($11B_{10}$, Nguyễn Văn Trỗi, Nha Trang), Đỗ Ngọc Minh Châu (10A, PTTH Pleiku I, Gia Lai–KonTum) cũng có lời giải tốt. Nhiều bạn khác có lời giải đúng nhưng rườm rà, phức tạp. Bạn Đỗ Duy Khánh (11CT, Nguyễn Văn Trỗi, Nha Trang) có ý hay nhưng do vội vã nên lời giải thiếu chính xác.

*N.K.M.*

## Bài 5/139

**Đề bài.** *a) Tìm phương trình bậc $3$ có nghiệm là $\cos(\pi/7)$, $\cos(3\pi/7)$ và $\cos(5\pi/7)$.*

*b) Từ đó hãy tính tổng $\dfrac{1}{\cos(\pi/7)} + \dfrac{1}{\cos(3\pi/7)} + \dfrac{1}{\cos(5\pi/7)}$.*

**Lời giải.**

**a)** *Cách 1* *(của bạn Đỗ Duy Khánh, 11CT, Nguyễn Văn Trỗi, Nha Trang).* Ta thấy $\pi/7, 3\pi/7, 5\pi/7$ là các nghiệm của phương trình $3x + 4x = (2k + 1)\pi$ ($k$ nguyên) nên $\cos 3x + \cos 4x = 0$. Mà ta có

$$\begin{aligned}
\cos 3x &= 4\cos^3 x - 3\cos x \\
\cos 4x &= 2(2\cos^2 x - 1)^2 - 1 = 8\cos^4 x - 8\cos^2 x + 1
\end{aligned}$$

Suy ra $8\cos^4 x + 4\cos^3 x - 8\cos^2 x - 3\cos x + 1 = 0$, hay

$$(\cos x + 1)(8\cos^3 x - 4\cos^2 x - 4\cos x + 1) = 0.$$

Nhưng $\cos x + 1 \ne 0$ nên $\cos(\pi/7)$, $\cos(3\pi/7)$, $\cos(5\pi/7)$ là $3$ nghiệm của phương trình $8y^3 - 4y^2 - 4y + 1 = 0$.

*Cách 2* *(của nhiều bạn).* Ta có:

$$\begin{aligned}
\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} &= \frac{\sin\frac{2\pi}{7} - \sin 0 + \sin\frac{4\pi}{7} - \sin\frac{2\pi}{7} + \sin\frac{6\pi}{7} - \sin\frac{4\pi}{7}}{2\sin\frac{\pi}{7}} \\
&= \frac{\sin\frac{6\pi}{7}}{2\sin\frac{\pi}{7}} = \frac{1}{2}.
\end{aligned}$$

$$\begin{aligned}
&\cos\frac{\pi}{7}\cos\frac{3\pi}{7} + \cos\frac{3\pi}{7}\cos\frac{5\pi}{7} + \cos\frac{5\pi}{7}\cos\frac{\pi}{7} \\
&= \frac{\left(\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7}\right)^2 - \cos^2\frac{\pi}{7} - \cos^2\frac{3\pi}{7} - \cos^2\frac{5\pi}{7}}{2} \\
&= \frac{1}{8} - \frac{\cos\frac{2\pi}{7} + 1 + \cos\frac{6\pi}{7} + 1 + \cos\frac{10\pi}{7} + 1}{4} \\
&= \frac{1}{8} - \frac{3 - \cos\frac{\pi}{7} - \cos\frac{3\pi}{7} - \cos\frac{5\pi}{7}}{4} = -\frac{1}{2}.
\end{aligned}$$

$$\begin{aligned}
\cos\frac{\pi}{7}\cos\frac{3\pi}{7}\cos\frac{5\pi}{7} &= \frac{\cos\frac{\pi}{7}\left(\cos\frac{8\pi}{7} + \cos\frac{2\pi}{7}\right)}{2} \\
&= \frac{\cos\frac{\pi}{7} - \cos\frac{2\pi}{7} + \cos\frac{3\pi}{7}}{4} = \frac{\frac{1}{2} - 1}{4} = -\frac{1}{8}.
\end{aligned}$$

Vậy $\cos(\pi/7)$, $\cos(3\pi/7)$, $\cos(5\pi/7)$ là ba nghiệm của phương trình:

$$x^3 - \frac{x^2}{2} - \frac{x}{2} + \frac{1}{8} = 0.$$

**b)** Ta có theo định lý Viét:

$$\begin{aligned}
\frac{1}{\cos\frac{\pi}{7}} + \frac{1}{\cos\frac{3\pi}{7}} + \frac{1}{\cos\frac{5\pi}{7}} &= \frac{\cos\frac{\pi}{7}\cos\frac{3\pi}{7} + \cos\frac{3\pi}{7}\cos\frac{5\pi}{7} + \cos\frac{5\pi}{7}\cos\frac{\pi}{7}}{\cos\frac{\pi}{7}\cos\frac{3\pi}{7}\cos\frac{5\pi}{7}} \\
&= \frac{-1/2}{-1/8} = 4.
\end{aligned}$$

*Đ.B.K.*

## Bài 6/139

**Đề bài.** *Một tứ giác ghềnh có các góc đối diện bằng nhau. Chứng minh rằng các cạnh đối của tứ giác bằng nhau.*

**Giải.**

*Cách 1* *(của Đặng Vũ Sơn, 11CT, ĐHTH Hà Nội, Trần Duy Hinh, 12G, Trưng Vương, Quy Nhơn và một số bạn khác).*

Xét tứ giác ghềnh $ABCD$ có $\widehat{DAB} = \widehat{DCB}$ và $\widehat{ADC} = \widehat{ABC}$.

Giả sử $AB < CD$. Vì $2$ đường tròn ngoại tiếp các tam giác $ABD$ và $BCD$ bằng nhau (do $BD$ chung và $\widehat{BAD} = \widehat{BCD}$) nên từ $AB < CD$ ta suy ra $AD > BC$. Lại xét $2$ đường tròn ngoại tiếp tam giác $ACD$ và $ABC$, chúng cũng bằng nhau (do $AC$ chung và $\widehat{ABC} = \widehat{ADC}$), từ $AD > BC$ ta suy ra $CD < AB$, vô lý. Tương tự nếu $AB > CD$ ta cũng suy ra mâu thuẫn. Vậy $AB = CD$, tương tự ta cũng có $AD = BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai6-h1.svg' | relative_url }}" alt="Bài 6/139 Cách 1: Tứ giác ghềnh ABCD">
  <figcaption>Bài 6/139 — Cách 1: Tứ giác ghềnh $ABCD$</figcaption>
</figure>

*Cách 2* *(của Phạm Hải 11/2 Phan Châu Trinh, Đà Nẵng).*

Dựng $\overrightarrow{CB_1} = \overrightarrow{AB}$, $\overrightarrow{CD_1} = \overrightarrow{AD}$. Khi đó $\widehat{B_1 C D_1} = \widehat{BAD} = \widehat{BCD}$ và $\widehat{DCD_1} = \widehat{CDA} = \widehat{CBA} = \widehat{BCB_1}$.

Trên các đường thẳng $CD$ và $CD_1$ đặt các đoạn $CM = AB$, $CN = CB$. Ta suy ra

$$\begin{aligned}
\triangle CMN &= \triangle CB_1 B \quad (\text{c.g.c}) \implies MN = BB_1 \\
\triangle CBM &= \triangle CNB_1 \quad (\text{c.g.c}) \implies BM = B_1 N.
\end{aligned}$$

Vậy $BMNB_1$ là hình bình hành $\implies \overrightarrow{MN} = \overrightarrow{BB_1} = \overrightarrow{AC} = \overrightarrow{DD_1} \implies M \equiv D,\; N \equiv D_1 \implies AB = CD,\; AD = CD_1 = CB$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai6-h2.svg' | relative_url }}" alt="Bài 6/139 Cách 2: Dựng vectơ CB1 = AB, CD1 = AD và hình bình hành BMNB1">
  <figcaption>Bài 6/139 — Cách 2: Dựng $\overrightarrow{CB_1} = \overrightarrow{AB}$, $\overrightarrow{CD_1} = \overrightarrow{AD}$</figcaption>
</figure>

*Đ.B.K.*

## Bài 7/139

**Đề bài.** *Cho tam thức bậc hai $f(x) = x^2 + bx + c$. Chứng minh rằng nếu $m, n, k$ là ba số nguyên đôi một khác nhau thì*

$$\max\big\{|f(m)|,\; |f(n)|,\; |f(k)|\big\} \ge \frac{1}{2}. \tag{1}$$

**Lời giải.**

*Cách 1* *(của Đặng Vũ Sơn, Cao Vi Ba, Đỗ Duy Khánh, Nguyễn Hoài Vũ, Lâm Tùng Giang).*

Giả sử $m < n < k$ thì $k - m \ge 2$ $(2)$.

Nếu $|f(m)| < 1/2$; $|f(n)| < 1/2$; $|f(k)| < 1/2$ thì $|f(k) - f(n)| \le |f(k)| + |f(n)| < 1$, hay $|(k - n)(k + n + b)| < 1$.

Suy ra $|k + n + b| < 1$ (vì $k - n \ge 1$).

Tương tự, ta có $|m + n + b| < 1$. Do đó,

$$k - m = (k + n + b) - (m + n + b) < 1 + 1 = 2,$$

mâu thuẫn với $(2)$. Vậy $(1)$ đúng.

*Cách 2* *(của Hoàng Văn Ngôn, Nguyễn Văn Hà,...).*

Giả sử $m < n < k$. Xét hàm

$$g(x) = \frac{(x - n)(x - k)}{2} + \frac{(x - m)(x - n)}{2} - \frac{1}{2}$$

thì $g(m) = \frac{(m - n)(m - k)}{2} - \frac{1}{2} \ge \frac{1}{2}$; $g(n) = -\frac{1}{2}$; $g(k) = \frac{(k - m)(k - n)}{2} - \frac{1}{2} \ge \frac{1}{2}$.

Giả sử $\max\{|f(m)|, |f(n)|, |f(k)|\} < 1/2$. Xét hàm bậc nhất $h(x) = f(x) - g(x)$ thì:

$$\begin{aligned}
h(m) &= f(m) - g(m) \le f(m) - \frac{1}{2} < 0, \\
h(n) &= f(n) - g(n) = f(n) + \frac{1}{2} > 0, \\
h(k) &= f(k) - g(k) \le f(k) - \frac{1}{2} < 0.
\end{aligned}$$

Từ đó suy ra $h(x)$ có ít nhất hai nghiệm, do vậy $h(x) \equiv 0$ hay $f(x) \equiv g(x)$, mâu thuẫn với giả thiết. Ta được đpcm.

**Tổng quát hóa bài toán** *(của các bạn Đặng Vũ Sơn, Cao Vi Ba, Đỗ Duy Khánh).* Cho đa thức bậc $n$: $f(x) = x^n + a_1 x^{n-1} + \dots + a_n$. Chứng minh rằng nếu $x_0, x_1, x_2, \dots, x_n$ là $n + 1$ số nguyên đôi một khác nhau thì

$$\max\big\{|f(x_0)|, |f(x_1)|, \dots, |f(x_n)|\big\} \ge \frac{n!}{2^n}.$$

Các bạn đều chứng minh được dựa vào công thức nội suy Lagrăngiơ.

**Nhận xét.** Do sơ suất nên trong đề ra thiếu dấu trị tuyệt đối, tuy vậy, tất cả các bạn gửi bài giải đều phát hiện ra điều đó và giải theo các phương pháp đã trình bày ở trên.

## Bài 8/139

**Đề bài.** *Cho $p = \overline{a_0 a_1 a_2 \dots a_k}$ ($k \ge 3$) là một số nguyên tố. Chứng minh rằng phương trình*

$$a_0 x^k + a_1 x^{k-1} + a_2 x^{k-2} + \dots + a_k = 0 \tag{1}$$

*không có nghiệm hữu tỷ.*

**Lời giải** *(của các bạn Trần Quân, Phạm Hải, Nguyễn Bình An, Trần Duy Hinh, Đỗ Duy Khánh, Đặng Vũ Sơn, Nguyễn Quảng Cường,...).*

Nếu $x_0$ là nghiệm của $(1)$ thì $x_0 < 0$. Giả sử $x = -m/n$ là nghiệm của $(1)$ ($m, n \in \mathbb{N}$, $(m, n) = 1$) thì ta có

$$n^k \left[a_0 \left(-\frac{m}{n}\right)^k + a_1 \left(-\frac{m}{n}\right)^{k-1} + \dots + a_k\right] = 0$$

hay

$$a_0 (-m)^k + a_1 (-m)^{k-1} n + \dots + a_k n^k = 0.$$

Từ đây suy ra $a_0 \;\vdots\; n$; $a_k \;\vdots\; m$, do vậy $1 \le m \le 9$; $1 \le n \le 9$.

Ký hiệu vế trái của $(1)$ là $P(x)$ thì $p = P(10)$ và:

$$n^k P(x) = n^k \big[P(x) - P(-m/n)\big] = (nx + m) g(x)$$

trong đó $g(x)$ là đa thức với hệ số nguyên. Thay $x = 10$ vào hệ thức này, ta được

$$n^k p = (10n + m) g(10).$$

Để ý rằng $(n^k,\; 10n + m) = 1$ nên $p \;\vdots\; 10n + m$ $(2)$. Theo giả thiết thì $p > 1000$, do vậy

$$1 < 10n + m < p.$$

Vậy $(2)$ mâu thuẫn với giả thiết $p$ là số nguyên tố. Bài toán được chứng minh.

*N.V.M.*

## Bài 9/139

**Đề bài.** *Gọi $R_1$ là bán kính đường tròn ngoại tiếp tam giác có $3$ cạnh là $3$ đường trung tuyến của $\triangle ABC$; $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$. Chứng minh rằng:*

$$\frac{R_1}{R} \ge \frac{4}{3} \cos\frac{A}{2} \cos\frac{B}{2} \cos\frac{C}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-03-bai9.svg' | relative_url }}" alt="Bài 9/139: Dựng tam giác BNK có ba cạnh bằng ba đường trung tuyến của tam giác ABC">
  <figcaption>Bài 9/139 — Dựng $\triangle BNK$ có $3$ cạnh là $3$ đường trung tuyến</figcaption>
</figure>

**Lời giải.** Gọi $AM, BN, CP$ là các đường trung tuyến của $\triangle ABC$. Vẽ $MK \parallel AC$ và lấy $MK = AN = NC$ (hình vẽ) thì có $ANKM$ là hình bình hành, suy ra $NK = AM$. Ta lại có $\triangle PNC = \triangle BMK$ (c.g.c) suy ra $BK = CP$. Vậy có $\triangle BNK$ là tam giác có $3$ cạnh là $3$ đường trung tuyến của $\triangle ABC$. Từ cách dựng ta có:

$$S_{\triangle BNK} = S_{\triangle BMK} + S_{\triangle MKN} + S_{\triangle BMN} = 3 S_{\triangle BMN} = \frac{3}{4} S_{\triangle ABC}.$$

Gọi $a, b, c$ là $3$ cạnh tương ứng đỉnh $A, B, C$ của $\triangle ABC$. Ta có:

$$\begin{aligned}
AM &= \frac{\sqrt{2b^2 + 2c^2 - a^2}}{2} = \frac{\sqrt{b^2 + c^2 + 2bc\cos A}}{2} \quad \text{(định lý hàm cosin)} \\
&\ge \frac{\sqrt{2bc(1 + \cos A)}}{2} = \cos\frac{A}{2} \cdot \sqrt{bc}.
\end{aligned}$$

Tương tự ta cũng có $BN \ge \cos\frac{B}{2} \cdot \sqrt{ac}$; $CP \ge \cos\frac{C}{2} \cdot \sqrt{ab}$.

Vậy có

$$\begin{aligned}
R_1 &= \frac{AM \cdot BN \cdot CP}{4 S_{\triangle BNK}} = \frac{AM \cdot BN \cdot CP}{3 S_{\triangle ABC}} \\
&\ge \frac{4}{3} R \cdot \frac{\cos\frac{A}{2}\sqrt{bc} \cdot \cos\frac{B}{2}\sqrt{ac} \cdot \cos\frac{C}{2}\sqrt{ab}}{abc} \\
&= \frac{4}{3} R \cos\frac{A}{2} \cos\frac{B}{2} \cos\frac{C}{2} \quad \text{(đpcm)}.
\end{aligned}$$

**Nhận xét.** Các bạn Nguyễn Hồ Anh Nguyên (11CT, Phan Châu Trinh, Đà Nẵng), Nguyễn Hoài Vũ (11B, Trưng Vương, Quy Nhơn) có lời giải gần giống ở trên. Ngoài ra các bạn Lâm Tùng Giang, Trần Quân, Nguyễn Hùng Sơn (11CT, Phan Châu Trinh, Đà Nẵng); Lã Hồng Hạnh (PTTH Nguyễn Trãi, Hà Nội) cũng có lời giải tương đối tốt.

*T.V.T.*

## Bài 10/139

**Đề bài.** *Cho hàm số $f: (0, \infty) \to (0, \infty)$. Chứng minh rằng hai khẳng định sau tương đương:*

*a) $f\big(x f(y)\big) = y f(x) \qquad \forall x, y > 0$*

*b) $f(xy) = f(x) \cdot f(y)$ và $f\big(f(x)\big) = x \qquad \forall x, y > 0$.*

**Lời giải.**

*Từ a) $\implies$ b):* Thay $x$ và $y$ bằng $1$ thì $f\big(f(1)\big) = f(1)$ $(1)$.

Thay $y = 1$ thì $f\big(x f(1)\big) = f(x)$ $(2)$.

Thay $y = f(1)$ thì $f\big(x f(f(1))\big) = f(1) \cdot f(x)$ $(3)$.

Từ $(1), (2), (3)$ ta có $f(x) = f(1) \cdot f(x)$ mà $f(x) > 0$ nên $f(1) = 1$. Thành thử $f\big(f(x)\big) = f\big(1 \cdot f(x)\big) = x \cdot f(1) = x$. Từ đó

$$f(x) f(y) = f\big(y f(f(x))\big) = f(xy) \qquad \forall x, y > 0.$$

*Từ b) $\implies$ a):* Có $f\big(x \cdot f(y)\big) = f(x) f\big(f(y)\big) = y f(x) \qquad \forall x, y > 0$.

Tóm lại có a) và b) là tương đương.

**Nhận xét.** Các bạn Trần Quân, Nguyễn Hồ Anh Nguyên, Lâm Tùng Giang, Nguyễn Hùng Sơn, Nguyễn Bình An (Phan Châu Trinh, Đà Nẵng); Trần Duy Hinh (12G, Trưng Vương, Quy Nhơn), Đặng Vũ Sơn, Cao Vi Ba (lớp 11 $A_0$, ĐHTH Hà Nội) có lời giải tốt.

*T.V.T.*
