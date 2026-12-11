---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 262)"
slug: "11-giai-bai-ky-truoc-262"
section: "Giải bài kì trước"
author: "Tố Nguyên, Đặng Viễn, Lê Thống Nhất, Việt Hải, Vũ Kim Thủy, Nguyễn Văn Mậu, Nguyễn Minh Đức, Phi Phi, Nguyễn Minh Hà, Mai Anh"
issue: 266
month: "08"
year: 1999
magazine_pages: "15–24"
pages: "15–24"
lang: vi
permalink: /thtt/266/11-giai-bai-ky-truoc-262/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/262

**Đề bài.** Tìm các số tự nhiên $\overline{abcdef}$ sao cho các số $\overline{abcdef}$, $\overline{bcdef}$, $\overline{cdef}$, $\overline{def}$, $\overline{ef}$ đều là số chính phương.

**Lời giải** *(của Nguyễn Hoa Cương, lớp $9^{14}$, THCS Thái Nguyên, Nha Trang, Khánh Hòa).*

1. *Ta chứng minh $\overline{ef} = 25$.*

Thật vậy, đặt $\overline{ef} = m^2$ ($4 \le m \le 9$) và $\overline{def} = n^2$ ($11 \le n \le 31$), ta có:
$$\overline{def} - \overline{ef} = n^2 - m^2 = (n - m)(n + m) = 100d \;\vdots\; 100. \tag{1}$$
Vì $(n - m), (n + m)$ cùng tính chẵn lẻ nên từ $(1)$ suy ra $(n - m), (n + m)$ đều là bội của $2$ $(2)$.

Mà $n - m \le n + m \le 40$ nên từ $(1)$ và $(2)$ suy ra $(n - m), (n + m)$ đều là bội của $5$.

Từ đó $(n + m) - (n - m) = 2m \;\vdots\; 10$, suy ra $m = 5$ và $\overline{ef} = 25$ (đpcm).

2. *Nhận xét.* Một số chính phương có dạng $100A + 25$ thì $A$ là tích của hai số tự nhiên liên tiếp.

Thật vậy:
$$100A + 25 = (10k + 5)^2 = 100k(k + 1) + 25 \iff A = k(k + 1).$$

3. *Tìm $\overline{abcdef}$.*

Theo giả thiết và nhận xét trên thì $d$, $\overline{cd}$, $\overline{bcd}$, $\overline{abcd}$ đều là tích của hai số tự nhiên liên tiếp và không chứa chữ số $0$. Vậy chỉ có thể:
- $d \in \{2\, (= 1\cdot 2),\; 6\, (= 2\cdot 3)\}$ ($0 < d < 10$);
- $\overline{cd} \in \{12\, (= 3\cdot 4),\; 42\, (= 6\cdot 7),\; 72\, (= 8\cdot 9),\; 56\, (= 7\cdot 8)\}$ ($9 < \overline{cd} < 100$);
- $\overline{bcd} \in \{812\, (= 28\cdot 29),\; 342\, (= 18\cdot 19),\; 272\, (= 16\cdot 17),\; 156\, (= 12\cdot 13),\; 756\, (= 27\cdot 28)\}$ ($99 < \overline{bcd} < 1000$);
- $\overline{abcd} \in \{2756\, (= 52\cdot 53)\}$ ($999 < \overline{abcd} < 10000$).

Suy ra $\overline{abcdef} = 275625 = 525^2$. Thử lại ta thấy số này thỏa mãn yêu cầu của đầu bài.

**Nhận xét.** Có rất nhiều bạn có lời giải đúng, trong đó có bạn Nguyễn Thị Ánh Nguyệt (6A1, THCS Lê Thanh Nghị, Gia Lộc, Hải Dương) cùng các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hải Phòng, Thái Bình, Khánh Hòa. — *Tố Nguyên*

---

## Bài T2/262

**Đề bài.** Giải phương trình:
$$\sqrt{x^2 + 2x} + \sqrt{2x - 1} = \sqrt{3x^2 + 4x + 1}.$$

**Lời giải.** Trước hết, tìm tập xác định:
$$x^2 + 2x \ge 0 \iff \left[\begin{array}{l} x \ge 0 \\ x \le -2 \end{array}\right.; \qquad 2x - 1 \ge 0 \iff x \ge \frac{1}{2}; \qquad 3x^2 + 4x + 1 \ge 0 \iff \left[\begin{array}{l} x \le -1 \\ x \ge -\frac{1}{3} \end{array}\right..$$
Vậy tập xác định là $\left\{x \in \mathbb{R} \;\middle|\; x \ge \dfrac{1}{2}\right\}$ $(1)$.

Theo bất đẳng thức Bunhiacôpxki thì:
$$\begin{aligned}
\sqrt{x}\cdot\sqrt{x + 2} + 1\cdot\sqrt{2x - 1}
&\le \sqrt{(\sqrt{x})^2 + 1^2}\cdot\sqrt{(\sqrt{x + 2})^2 + (\sqrt{2x - 1})^2} \\
&= \sqrt{(x + 1)(x + 2 + 2x - 1)} \\
&= \sqrt{3x^2 + 4x + 1}.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi
$$\frac{\sqrt{x}}{\sqrt{x + 2}} = \frac{1}{\sqrt{2x - 1}} \iff \sqrt{2x^2 - x} = \sqrt{x + 2} \iff x^2 - x - 1 = 0.$$
Tính ra $x_1 = \dfrac{1 + \sqrt{5}}{2}$; $x_2 = \dfrac{1 - \sqrt{5}}{2}$ (loại do $(1)$).

Vậy phương trình có nghiệm là $x = \dfrac{1 + \sqrt{5}}{2}$. Thử lại đúng.

**Nhận xét.** Phương pháp nêu trên tỏ ra thuận tiện hơn phương pháp nâng lên lũy thừa cả hai vế khi giải phương trình dạng $\sqrt{3x^2 - 1} + \sqrt{x^2 - x} - x\sqrt{x^2 + 1} = \sqrt{x(x^2 + 2)(5x - 1)}$. Tuy nhiên phương pháp nâng lũy thừa rồi loại nghiệm ngoại lai vẫn là cơ bản; ngoài ra bạn Trương Minh Đoan (9A6, THCS Vũng Tàu) dùng ẩn phụ $a = x^2 + 2x$, $b = 2x - 1$ đưa về phương trình bậc hai đối với $a : b$ cũng cho lời giải ngắn gọn. Trong 434 bài gửi về có 82 bài giải sai, nhiều bạn ở Bình Định, TP Hồ Chí Minh, Hà Nội, Nghệ An, Vĩnh Phúc, Khánh Hòa, Hải Phòng, Bà Rịa – Vũng Tàu... có lời giải tốt. — *Đặng Viễn*

---

## Bài T3/262

**Đề bài.** Tính giá trị nhỏ nhất của biểu thức sau với $x$ là số thực:
$$A = |x| + |2x + 1| + |3x + 2| + \dots + |99x + 98|.$$

**Lời giải.** Ta có:
$$|70x + 69| = \left|70\left(x + \frac{69}{70}\right)\right| \ge \left|50\left(x + \frac{69}{70}\right)\right| \quad \text{với mọi } x.$$
Do đó:
$$\begin{aligned}
A &= |x| + |2x + 1| + \dots + |70x + 69| + |-71x - 70| + |-72x - 71| + \dots + |-99x - 98| \\
&\ge |x| + |2x + 1| + \dots + |69x + 68| + \left|50\left(x + \frac{69}{70}\right)\right| + |-71x - 70| + |-72x - 71| + \dots + |-99x - 98| \\
&\ge \left|x + (2x + 1) + \dots + (69x + 68) + 50\left(x + \frac{69}{70}\right) + (-71x - 70) + (-72x - 71) + \dots + (-99x - 98)\right| \\
&= \frac{285}{7} = 40\frac{5}{7}.
\end{aligned}$$
Với $x = -\dfrac{69}{70}$ thì $A = 40\dfrac{5}{7}$ nên $A$ nhỏ nhất là $40\dfrac{5}{7}$.

**Nhận xét.** Bạn Đặng Ngọc Dương (9A, THCS thị trấn Hiệp Hòa, Bắc Giang) còn xét tính đơn điệu của $A$ trên hai khoảng $x < -\dfrac{69}{70}$ (nghịch biến) và $x > -\dfrac{69}{70}$ (đồng biến) để dẫn đến GTNN tại $x = -\dfrac{69}{70}$. Các sai lầm phổ biến là ngộ nhận $|ax + b| \ge b$ với mọi $x$, hoặc từ $f(x) \ge g(x)$ vội kết luận $f(x)$ nhỏ nhất khi dấu bằng xảy ra. Nhiều bạn ở Đắc Lắc, Khánh Hòa, Hải Dương, Hải Phòng, Nam Định, Bắc Giang, Vĩnh Phúc, Phú Thọ, Hà Nội có lời giải tốt. — *Lê Thống Nhất*

---

## Bài T4/262

**Đề bài.** Cho tam giác đều $ABC$ cạnh bằng $a$. Với mỗi điểm $M$ nằm trong $\triangle ABC$ hãy tìm ba điểm $D, E, F$ lần lượt thuộc các cạnh $CA, AB, BC$ sao cho $DE = MA$, $EF = MB$, $FD = MC$. Hãy xác định vị trí của $M$ để diện tích $\triangle DEF$ đạt giá trị lớn nhất và tính giá trị đó theo $a$.

**Lời giải.** Đường thẳng qua $M$ song song với $BC$ cắt $AB$ ở $E$ và cắt $AC$ ở $D'$. Đường thẳng qua $M$ song song với $AB$ cắt $AC$ tại $D$ và cắt $BC$ tại $F'$. Đường thẳng qua $M$ song song với $AC$ cắt $BC$ tại $F$ và cắt $AB$ tại $E'$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-t4-262-1.svg' | relative_url }}" alt="Hình 1 — Bài T4/262">
  <figcaption>Hình 1</figcaption>
</figure>

Do tính chất hình thang cân ta có:
$$DE = MA = D'E', \qquad EF = MB = E'F', \qquad FD = MC = F'D'.$$
Như vậy ta dựng được hai tam giác $DEF$ và $D'E'F'$ thỏa mãn đề bài.

Đặt $MD = x$, $ME = y$, $MF = z$. Do tính chất tam giác đều có $x + y + z = DD' + DA + D'C = AC = a$. Sử dụng công thức tính diện tích tam giác:
$$S_{DEF} = S_{MDE} + S_{MEF} + S_{MFD} = \frac{1}{2}xy\sin 60^\circ + \frac{1}{2}yz\sin 60^\circ + \frac{1}{2}zx\sin 60^\circ = \frac{\sqrt{3}}{4}(xy + yz + zx).$$
Áp dụng bất đẳng thức quen thuộc ta được:
$$3(xy + yz + zx) \le 2(xy + yz + zx) + x^2 + y^2 + z^2 = (x + y + z)^2 = a^2 \implies S_{DEF} \le \frac{\sqrt{3}}{12}a^2.$$
Đẳng thức xảy ra khi $x = y = z \iff M$ là tâm của tam giác đều $ABC$.

**Nhận xét.**

1. Các bạn đã đưa ra nhiều cách tính giá trị lớn nhất của $S_{DEF}$, chẳng hạn:
   - *Cách 1:* $S_{DEF} = S_{ABC} - (S_{ADE} + S_{BEF} + S_{CFD})$, từ đó
     $$\frac{S_{DEF}}{S_{ABC}} = 1 - \left(\frac{AD\cdot AE}{a^2} + \frac{BE\cdot BF}{a^2} + \frac{CF\cdot CD}{a^2}\right) = \frac{a^2 - (a-z)x - (a-x)y - (a-y)z}{a^2} = \frac{xy + yz + zx}{(x + y + z)^2} \le \frac{1}{3} \implies S_{DEF} \le \frac{1}{3}S_{ABC} = \frac{\sqrt{3}}{12}a^2.$$
   - *Cách 2:*
     $$S_{DEF} = \frac{1}{2}\big(S_{ABC} - S_{MDD'} - S_{MEE'} - S_{MFF'}\big) = \frac{1}{2}\left(\frac{a^2\sqrt{3}}{4} - \frac{x^2\sqrt{3}}{4} - \frac{y^2\sqrt{3}}{4} - \frac{z^2\sqrt{3}}{4}\right) = \frac{\sqrt{3}}{8}\big[(x+y+z)^2 - (x^2+y^2+z^2)\big] \le \frac{\sqrt{3}}{12}a^2.$$

2. Hai bạn Đặng Duy Hưng (9B, THCS Trương Hán Siêu, Ninh Bình) và Nguyễn Đình Hòa (9B, THCS Việt Trì, Phú Thọ) đã chứng minh được: *"Chỉ tồn tại $2$ bộ $3$ điểm $D, E, F$ thỏa mãn đề bài"* như sau (Hình 2):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-t4-262-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh chỉ có 2 bộ điểm D, E, F">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử tồn tại $3$ điểm $D, E, F$ thuộc $CA, AB, BC$ tương ứng thỏa mãn $DE = MA$, $EF = MB$, $FD = MC$ $(1)$. Dựng $\triangle AMN$ đều ($MN$ cắt $AC$) $(2)$. Từ $AC = AB$, $AN = AM$, $\angle NAC = \angle MAB$ có $\triangle ANC = \triangle AMB \implies NC = MB = EF$. Từ đó và $(1), (2)$ có $\triangle DEF = \triangle MNC$ (c.c.c) $(3) \implies \angle EDF = \angle NMC$ $(4)$.

Dựng $\triangle DFK$ đều ($EK$ cắt $DF$) $(5)$. Từ $(4), (5)$ có $\angle EDK = \angle EDF + \angle FDK = \angle EDF + 60^\circ = \angle NMC + \angle AMN = \angle AMC$. Từ đó và $(1), (3), (5)$ có $\triangle EDK = \triangle AMC$ (c.g.c), suy ra $\angle EKD = \angle ACM$ $(6)$ và $\angle DEK = \angle MAC$ $(7)$. Giả sử $EK$ cắt tia $AM$ tại $P$ và cắt tia $CM$ tại $Q$. Từ $(6)$ suy ra điểm $Q$ nằm trên đường tròn đi qua $4$ điểm $D, K, C, F \implies \angle DQK = \angle DFK = 60^\circ$ $(8)$. Từ $(7)$ suy ra điểm $P$ nằm trên đường tròn đi qua $3$ điểm $D, A, E \implies \angle DPK = \angle DAE = 60^\circ$ $(9)$. Từ $(8), (9)$ rút ra các điểm $P, Q, M$ trùng nhau. Vậy tứ giác $ADME$ nội tiếp mà $AM = DE$ nên $ADME$ là hình thang cân, lúc đó $AE \parallel MD$ hoặc $AD \parallel ME$, nghĩa là bài toán có $2$ nghiệm. — *Việt Hải*

---

## Bài T5/262

**Đề bài.** Xét tam giác $ABC$ có ba góc nhọn với đường cao $AH$. Trên đoạn thẳng $AH$ lấy điểm $D$ sao cho $D$ không trùng với $A, H$ và trực tâm tam giác. Tia $BD$ cắt $AC$ tại $M$, tia $CD$ cắt $AB$ tại $N$. Đường thẳng vuông góc với $BM$ tại $M$ và đường thẳng vuông góc với $CN$ tại $N$ cắt nhau ở $S$. Chứng minh rằng $\triangle ABC$ cân tại $A$ khi và chỉ khi $S$ nằm trên đường thẳng $AH$.

**Lời giải.**

*Điều kiện cần.* Dễ dàng ta thấy $\triangle AMN$ cân tại $A$ và do đó $AH$ là trục đối xứng của $\triangle AMN$. Ta có $\angle CNM = \angle BMN$. Lại có $\angle SND = \angle SMD = 90^\circ$, nên $\angle SMN = \angle SNM$. Suy ra $S$ nằm trên $AH$.

*Điều kiện đủ.* Không mất tổng quát, giả sử $AC > AB$. Gọi $K$ là điểm đối xứng với $C$ qua $H$. Ta có $AK = AC$ và $\angle AKD = \angle ACD$ $(1)$. Vì $\angle SNC = \angle SMB = 90^\circ = \angle SHC$ nên tứ giác $SNDM$ và $SCHN$ nội tiếp được. Do đó $\angle NSD = \angle NMD = \angle NCH$. Từ đó tứ giác $NMCB$ nội tiếp, suy ra $\angle ABM = \angle ACN$ $(2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-t5-262.svg' | relative_url }}" alt="Hình vẽ Bài T5/262">
  <figcaption>Hình vẽ Bài T5/262</figcaption>
</figure>

Từ $(1)$ và $(2)$ ta có $\angle ABM = \angle AKD$, suy ra $AKBD$ nội tiếp. Do đó $\angle ADM = \angle AKC = \angle ACB$. Mà $\angle BDH + \angle DBC = 90^\circ \implies \angle ACB + \angle MBC = 90^\circ$ hay $BM \perp AC$, mâu thuẫn (vì $D$ không trùng trực tâm).

Vậy $\triangle ABC$ cân tại $A$ khi và chỉ khi $S$ nằm trên đường thẳng $AH$. — *Vũ Kim Thủy*

---

## Bài T6/262

**Đề bài.** Cho dãy $(a_n)$, $n \in \mathbb{N}$ được xác định bởi:
$$a_0 = 2; \qquad a_{n+1} = 4a_n + \sqrt{15a_n^2 - 60}.$$
Hãy xác định số hạng tổng quát của $a_n$. Chứng minh rằng số $\dfrac{1}{5}(a_{2n} + 8)$ có thể biểu diễn thành tổng bình phương $3$ số nguyên liên tiếp với mọi $n \ge 1$.

**Lời giải.** Theo bài ra ta có:
$$a_{n+1}^2 - 8a_n a_{n+1} + a_n^2 + 60 = 0. \tag{1}$$
Thay $n$ bởi $n - 1$ ta được:
$$a_n^2 - 8a_{n-1} a_n + a_{n-1}^2 + 60 = 0. \tag{2}$$
Trừ $(1)$ cho $(2)$ được:
$$a_{n+1}^2 - a_{n-1}^2 + 8a_{n-1} a_n - 8a_n a_{n+1} = 0 \iff (a_{n+1} - a_{n-1})(a_{n+1} - 8a_n + a_{n-1}) = 0.$$
Dễ thấy từ $a_{n+1} > 4a_n > 16a_{n-1}$ suy ra $a_{n+1} - a_{n-1} > 0$. Do đó:
$$a_{n+1} - 8a_n + a_{n-1} = 0.$$
Phương trình đặc trưng có dạng $t^2 - 8t + 1 = 0$ với hai nghiệm $t_{1,2} = 4 \pm \sqrt{15}$. Ta xác định được công thức tổng quát của dãy $\{a_n\}$ là:
$$a_n = (4 + \sqrt{15})^n + (4 - \sqrt{15})^n.$$

Bây giờ ta chứng minh $\dfrac{1}{5}(a_{2n} + 8)$ luôn được biểu diễn dưới dạng tổng bình phương của $3$ số nguyên liên tiếp. Thật vậy, với mỗi $n \ge 1$, tồn tại $k \in \mathbb{N}$ để
$$(4 + \sqrt{15})^n - (4 - \sqrt{15})^n = \sqrt{15}\,k.$$
Suy ra:
$$\big((4 + \sqrt{15})^n - (4 - \sqrt{15})^n\big)^2 = 15k^2 \iff (4 + \sqrt{15})^{2n} + (4 - \sqrt{15})^{2n} = 15k^2 + 2.$$
Do vậy:
$$\frac{1}{5}(a_{2n} + 8) = \frac{1}{5}\big((4 + \sqrt{15})^{2n} + (4 - \sqrt{15})^{2n} + 8\big) = 3k^2 + 2 = (k - 1)^2 + k^2 + (k + 1)^2.$$
— *Nguyễn Văn Mậu*

---

## Bài T7/262

**Đề bài.** Cho số nguyên tố $p$ và $n, k$ là các số nguyên dương, $k > 1$. Giả sử $b_i$ ($i = 1, 2, \dots, k$) là các số nguyên thỏa mãn:
1. $0 \le b_i \le k - 1$ với mọi $i$;
2. $p^{nk} - 1$ là ước số của số
$$A = \left(\sum_{i=1}^k p^{nb_i}\right) - p^{n(k-1)} - p^{n(k-2)} - \dots - p^n - 1.$$
Hãy chứng tỏ rằng dãy số $(b_1, b_2, \dots, b_k)$ là một hoán vị của dãy số $(0, 1, \dots, k - 1)$.

**Lời giải.** Kí hiệu $q = p^n$. Ta có $q \in \mathbb{N}$, $q \ge 2$. Trước hết ta có nhận xét sau: nếu $u, v \in \mathbb{N}$ và $(u - v) \;\vdots\; k$ thì
$$q^u - q^v \;\vdots\; (q^{k-1} + q^{k-2} + \dots + q + 1). \tag{1}$$
Thật vậy, giả sử $u = v + tk$ với $t \in \mathbb{N}$, khi đó $(q^u - q^v) \;\vdots\; (q^k - 1)$, mà $q^k - 1 = (q - 1)(q^{k-1} + q^{k-2} + \dots + q + 1)$.

Áp dụng vào bài toán: từ giả thiết ta suy ra
$$(q^{b_k} + q^{b_{k-1}} + \dots + q^{b_1}) \;\vdots\; (q^{k-1} + q^{k-2} + \dots + q + 1).$$
Do đó với mọi $j \in \{0, 1, \dots, k - 1\}$ thì
$$(q^{b_k + j} + q^{b_{k-1} + j} + \dots + q^{b_1 + j}) \;\vdots\; (q^{k-1} + q^{k-2} + \dots + q + 1).$$
Kí hiệu $b_{i,j}$ là phần dư khi ta lấy $(b_i + j)$ chia cho $k$. Theo nhận xét $(1)$ ta có:
$$(q^{b_{k,j}} + q^{b_{k-1,j}} + \dots + q^{b_{1,j}}) \;\vdots\; (q^{k-1} + q^{k-2} + \dots + q + 1). \tag{2}$$

Mặt khác ta thấy rằng với mọi $i \in \{1, \dots, k\}$, $(b_{i,0}, b_{i,1}, \dots, b_{i,k-1})$ là một hoán vị của $(0, 1, \dots, k - 1)$. Bởi vậy:
$$\sum_{j=0}^{k-1} \left(q^{b_{k,j}} + q^{b_{k-1,j}} + \dots + q^{b_{1,j}}\right) = k\left(q^{k-1} + q^{k-2} + \dots + q + 1\right).$$
Nhưng từ $(2)$ ta suy ra mỗi tổng ứng với $j$ đều lớn hơn hoặc bằng $q^{k-1} + q^{k-2} + \dots + q + 1$, nên
$$\sum_{j=0}^{k-1} \left(q^{b_{k,j}} + q^{b_{k-1,j}} + \dots + q^{b_{1,j}}\right) \ge k\left(q^{k-1} + q^{k-2} + \dots + q + 1\right).$$
Do đó đẳng thức xảy ra với mọi $j \in \{0, 1, \dots, k - 1\}$:
$$q^{b_{k,j}} + q^{b_{k-1,j}} + \dots + q^{b_{1,j}} = q^{k-1} + q^{k-2} + \dots + q + 1.$$

Hệ quả: với mọi $j \in \{0, 1, \dots, k - 1\}$ tồn tại $i \in \{1, \dots, k\}$ mà $b_{i,j} = 0$ (vì $q^{k-1} + q^{k-2} + \dots + q + 1 \not\vdots q$), tức là
$$b_i + j = \begin{cases} k & \text{nếu } 1 \le j \le k - 1 \\ 0 & \text{nếu } j = 0 \end{cases} \tag{3}$$
(vì theo giả thiết $0 \le b_i \le k - 1$ nên $1 \le b_i + j \le 2k - 2$ nếu $1 \le j \le k - 1$).

Từ $(3)$ ta suy ra trong các số $\{b_k, b_{k-1}, \dots, b_1\}$ có số bằng $0$, có số bằng $1$, $\dots$, có số bằng $k - 1$, tức là $(b_1, b_2, \dots, b_k)$ là một hoán vị của $(0, 1, \dots, k - 1)$.

**Nhận xét.** Lời giải trên chỉ sử dụng các giả thiết $q \in \mathbb{N}, q \ge 2$ và $(q^{b_k} + \dots + q^{b_1}) \;\vdots\; (q^{k-1} + \dots + q + 1)$, yếu hơn rất nhiều so với các giả thiết của đề bài. — *Nguyễn Minh Đức*

---

## Bài T8/262

**Đề bài.** Không dùng bảng số, máy tính, hãy tính giá trị biểu thức:
$$A = \sin\frac{\pi}{14} + 6\sin^2\frac{\pi}{14} - 8\sin^4\frac{\pi}{14}.$$

**Lời giải** *(của đa số các bạn).* Đặt $\dfrac{\pi}{14} = x \iff 14x = \pi$. Biến đổi biểu thức $A$ như sau:
$$\begin{aligned}
A &= \sin x + 6\sin^2 x - 8\sin^4 x \\
&= \sin\left(\frac{\pi}{2} - 6x\right) + 3(1 - \cos 2x) - 2(1 - \cos 2x)^2 \\
&= \cos 6x + 3 - 3\cos 2x - 2 + 4\cos 2x - 2\cos^2 2x \\
&= \cos 6x + \cos 2x - \cos 4x \\
&= \cos 2x + \cos 6x + \cos 10x. \quad (*)
\end{aligned}$$
Từ đó:
$$\begin{aligned}
2A\sin 2x &= 2\cos 2x\sin 2x + 2\cos 6x\sin 2x + 2\cos 10x\sin 2x \\
&= \sin 4x + \sin 8x - \sin 4x + \sin 12x - \sin 8x \\
&= \sin 12x = \sin 2x.
\end{aligned}$$
Vì $\sin 2x \ne 0$ nên $A = \dfrac{1}{2}$.

**Nhận xét.** Có 347 bạn gửi bài về Tòa soạn đã đưa ra lời giải đúng; một số bạn còn tổng quát hóa biểu thức $(*)$ thành $S = \cos y + \cos 3y + \dots + \cos(2k+1)y$, hoặc đặt $t = \dfrac{\pi}{7}$ để đưa về đa thức lượng giác và áp dụng định lí Viét. — *Phi Phi*

---

## Bài T9/262

**Đề bài.** Cho một họ các Parabol $(P_i)$ có phương trình $y = 2p_i x^2$ với $p_i > 0$ ($i = 1, 2, \dots, n$). Đường thẳng $d_i$ đi qua điểm $F_i\left(0,\, \dfrac{1}{8p_i}\right)$ và cắt $(P_i)$ ở $A_i, B_i$ với mọi $i$. Chứng minh rằng:
$$\frac{1}{\sqrt[n]{F_1 A_1 \cdot F_2 A_2 \cdots F_n A_n}} + \frac{1}{\sqrt[n]{F_1 B_1 \cdot F_2 B_2 \cdots F_n B_n}} \le 8\sqrt[n]{p_1 p_2 \cdots p_n}.$$

**Lời giải** *(của bạn Nguyễn Dư Thái, 10T, Khối PTCT, ĐHKH Huế).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-t9-262.svg' | relative_url }}" alt="Hình vẽ Bài T9/262 — Parabol và tiêu điểm">
  <figcaption>Hình vẽ Bài T9/262</figcaption>
</figure>

Trước hết ta chứng minh:
$$\frac{1}{F_i A_i} + \frac{1}{F_i B_i} = 8p_i \quad \forall i.$$

Dễ thấy $F_i$ là tiêu điểm của $(P_i)$. Gọi $\Delta_i$ là đường chuẩn của $(P_i)$. Giả sử $H_i, K_i, L_i$ là hình chiếu tương ứng của $A_i, B_i, F_i$ trên $\Delta_i$ (xem hình vẽ). Theo định nghĩa của Parabol ta có:
$$\begin{cases} A_i F_i = A_i H_i \\ B_i F_i = B_i K_i \end{cases} \iff \begin{cases} \angle A_i F_i H_i = \angle A_i H_i F_i \\ \angle B_i F_i K_i = \angle B_i K_i F_i. \end{cases} \tag{1}$$
Vì $A_i H_i \parallel F_i L_i \parallel B_i K_i$ nên:
$$\begin{cases} \angle A_i H_i F_i = \angle H_i F_i L_i \\ \angle B_i K_i F_i = \angle K_i F_i L_i. \end{cases} \tag{2}$$
Từ $(1), (2)$ dễ thấy $\angle H_i F_i L_i + \angle K_i F_i L_i = 90^\circ$. Đặt $\angle H_i F_i L_i = \alpha_i$, ta có $\angle K_i F_i L_i = 90^\circ - \alpha_i$. Dễ thấy:
$$\begin{cases} F_i A_i = \dfrac{F_i H_i}{2\cos\alpha_i} = \dfrac{F_i L_i}{2\cos^2\alpha_i} \\ F_i B_i = \dfrac{F_i K_i}{2\sin\alpha_i} = \dfrac{F_i L_i}{2\sin^2\alpha_i} \end{cases} \implies \frac{1}{F_i A_i} + \frac{1}{F_i B_i} = \frac{2}{F_i L_i}(\cos^2\alpha_i + \sin^2\alpha_i) = \frac{2}{F_i L_i}.$$
Mặt khác $OF_i = OL_i = \dfrac{1}{8p_i} \implies F_i L_i = \dfrac{1}{4p_i}$. Vậy:
$$\frac{1}{F_i A_i} + \frac{1}{F_i B_i} = 8p_i.$$

Áp dụng bất đẳng thức Bunhiacôpxki mở rộng (Holder) ta có:
$$\frac{1}{\sqrt[n]{F_1 A_1 \cdot F_2 A_2 \cdots F_n A_n}} + \frac{1}{\sqrt[n]{F_1 B_1 \cdot F_2 B_2 \cdots F_n B_n}} \le \sqrt[n]{\left(\frac{1}{F_1 A_1} + \frac{1}{F_1 B_1}\right)\left(\frac{1}{F_2 A_2} + \frac{1}{F_2 B_2}\right)\cdots\left(\frac{1}{F_n A_n} + \frac{1}{F_n B_n}\right)} = \sqrt[n]{8^n p_1 p_2 \cdots p_n} = 8\sqrt[n]{p_1 p_2 \cdots p_n} \quad (\text{đpcm}).$$

**Nhận xét.** Có 86 bạn tham gia giải (6 bạn giải sai). Để chứng minh $\dfrac{1}{F_i A_i} + \dfrac{1}{F_i B_i} = 8p_i$ ta cũng có thể dùng các biến đổi đại số thông qua định lí Viét. — *Nguyễn Minh Hà*

---

## Bài T10/262

**Đề bài.** Cho tứ diện $ABCD$. Hãy tìm các điểm $X, Y, Z, T$ theo thứ tự thuộc các mặt phẳng $(BCD)$; $(CDA)$; $(DAB)$; $(ABC)$ sao cho tổng sau nhỏ nhất:
$$XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2.$$

**Lời giải.** Trước hết xin nêu ra những khái niệm và kết quả liên quan đến bài toán của ta.

- **Định nghĩa 1.** Cho tứ diện $ABCD$. $M$ là trung điểm của $CD$. Mặt phẳng $(MAB)$ được gọi là *mặt trung diện* xuất phát từ cạnh $AB$ của tứ diện. Một tứ diện có sáu mặt trung diện; dễ thấy sáu mặt trung diện của tứ diện đồng quy tại trọng tâm của tứ diện.
- **Định nghĩa 2.** Cho tứ diện $ABCD$. Giả sử $(\alpha), (\beta)$ lần lượt là mặt phân giác, mặt trung diện xuất phát từ cạnh $AB$ của tứ diện. Giả sử $(\gamma)$ là ảnh của $(\beta)$ qua phép đối xứng mặt $(\alpha)$ thì $(\gamma)$ được gọi là *mặt đối trung* xuất phát từ cạnh $AB$ của tứ diện. Một tứ diện có sáu mặt đối trung; người ta đã chứng minh được rằng sáu mặt đối trung của tứ diện đồng quy tại một điểm. Điểm này được gọi là *đối trọng tâm* của tứ diện.
- **Định lí.** Cho tứ diện $ABCD$. $M$ là một điểm nằm trong tứ diện. $H, I, J, K$ là hình chiếu của $M$ xuống các mặt phẳng $(BCD); (CDA); (DAB); (ABC)$. Khi đó các điều kiện sau là tương đương:
  1. $M$ là đối trọng tâm của tứ diện $ABCD$.
  2. $\dfrac{V_{(MBCD)}}{S_A^2} = \dfrac{V_{(MCDA)}}{S_B^2} = \dfrac{V_{(MDAB)}}{S_C^2} = \dfrac{V_{(MABC)}}{S_D^2}$.
  3. $M$ là trọng tâm của tứ diện $HIJK$.

Ở đây $S_A, S_B, S_C, S_D$ theo thứ tự là diện tích của các mặt $(BCD), (CDA), (DAB), (ABC)$ của tứ diện. Việc chứng minh định lí trên là dễ dàng, xin dành cho bạn đọc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-t10-262.svg' | relative_url }}" alt="Hình vẽ Bài T10/262 — Tứ diện ABCD và trọng tâm G của XYZT">
  <figcaption>Hình vẽ Bài T10/262</figcaption>
</figure>

Trở lại bài toán của ta. Gọi $G$ là trọng tâm của tứ diện $XYZT$ (xem hình vẽ). Ta có:
$$GX\cdot S_A + GY\cdot S_B + GZ\cdot S_C + GT\cdot S_D \ge 3V(ABCD).$$
Theo bất đẳng thức Bunhiacôpxki ta có:
$$\left(GX^2 + GY^2 + GZ^2 + GT^2\right)\left(S_A^2 + S_B^2 + S_C^2 + S_D^2\right) \ge 9\big[V(ABCD)\big]^2.$$
Chú ý rằng:
$$XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2 = 4\left(GX^2 + GY^2 + GZ^2 + GT^2\right).$$
Ta có:
$$XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2 \ge \frac{36\big[V(ABCD)\big]^2}{S_A^2 + S_B^2 + S_C^2 + S_D^2}. \quad (*)$$

Đẳng thức xảy ra khi và chỉ khi:
$$\begin{aligned}
&\left[G \text{ nằm trong tứ diện } ABCD;\; GX \perp (BCD);\; GY \perp (CDA);\; GZ \perp (DAB);\; GT \perp (ABC);\; \frac{GX}{S_A} = \frac{GY}{S_B} = \frac{GZ}{S_C} = \frac{GT}{S_D}\right] \quad (**) \\
&\iff \left[G \text{ nằm trong tứ diện } ABCD;\; GX \perp (BCD);\; GY \perp (CDA);\; GZ \perp (DAB);\; GT \perp (ABC);\; \frac{V_{(GBCD)}}{S_A^2} = \frac{V_{(GCDA)}}{S_B^2} = \frac{V_{(GDAB)}}{S_C^2} = \frac{V_{(GABC)}}{S_D^2}\right] \\
&\iff \left[GX \perp (BCD);\; GY \perp (CDA);\; GZ \perp (DAB);\; GT \perp (ABC);\; G \text{ là đối trọng tâm của tứ diện } ABCD\right] \\
&\iff X, Y, Z, T \text{ theo thứ tự là hình chiếu của đối trọng tâm của tứ diện } ABCD \text{ lên các mặt phẳng } (BCD); (CDA); (DAB); (ABC). \quad (***)
\end{aligned}$$

*Chú ý:* Các điểm $X, Y, Z, T$ có thể không thuộc các mặt của tứ diện.

**Tóm lại:** Tổng $XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2$ nhỏ nhất khi $X, Y, Z, T$ thỏa mãn $(***)$ và giá trị nhỏ nhất đó bằng
$$\frac{36\big[V(ABCD)\big]^2}{S_A^2 + S_B^2 + S_C^2 + S_D^2}.$$

**Nhận xét.** Có 22 bạn tham gia giải (4 bạn giải sai). Nhiều bạn chỉ dừng ở điều kiện $(**)$ mà không chứng minh sự tồn tại và ý nghĩa hình học của bộ điểm $X, Y, Z, T$. — *Nguyễn Minh Hà*

---

## Bài L1/262

**Đề bài.** Cho mạch điện xoay chiều có sơ đồ như trên hình vẽ. $L$ là cuộn dây thuần cảm có $L = \dfrac{2}{\pi}\text{ H}$. Đặt vào mạch hiệu điện thế $u_{AB} = u = 100\sqrt{2}\sin(100\pi t)\text{ (V)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-l1-262-circuit.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/262">
  <figcaption>Sơ đồ mạch điện Bài L1/262</figcaption>
</figure>

1. Điều chỉnh $C$, người ta thấy khi $C = \dfrac{10^{-4}}{4\pi}\text{ F}$ thì cường độ dòng điện mạch chính cùng pha với $u_{AB}$. Tính $R$. Lập các biểu thức của các cường độ dòng điện và hiệu điện thế trên mạch. Tính tổng trở và công suất tiêu thụ của mạch.
2. Bây giờ người ta mắc tụ điện $C$ nối tiếp với $R$ và với $L$. Điều chỉnh $C$ để hiệu điện thế hiệu dụng giữa hai bản tụ điện đạt giá trị cực đại. Tìm giá trị của $C$ khi đó.

**Hướng dẫn giải.**

1. $Z_L = 200\,\Omega$; $Z_C = 400\,\Omega$. Đặt $U_{AD} = U_1$, $U_{DB} = U_2$. Xét đoạn mạch $DB$: $I_C = \dfrac{U_2}{400}$, $I_R = \dfrac{U_2}{R}$.

Vẽ giản đồ vectơ, chọn $\overrightarrow{U_{DB}}$ làm trục pha, vẽ $\overrightarrow{I_C}, \overrightarrow{I_R}$ và $\overrightarrow{I} = \overrightarrow{I_C} + \overrightarrow{I_R}$. Suy ra $U_2$ trễ pha so với $i$ một góc $\varphi_1$ mà
$$\tan\varphi_1 = \frac{I_C}{I_R} = \frac{R}{Z_C} \tag{1}$$
và $I = \sqrt{I_C^2 + I_R^2} \implies U_2 = \dfrac{I R Z_C}{\sqrt{R^2 + Z_C^2}}$.

$U_1$ sớm pha góc $\dfrac{\pi}{2}$ so với $i$ và $U_1 = Z_L I$. Vẽ giản đồ vectơ như hình bên, chọn $\overrightarrow{I}$ làm trục pha, vẽ $\overrightarrow{U_1}, \overrightarrow{U_2}$ và $\overrightarrow{U} = \overrightarrow{U_1} + \overrightarrow{U_2}$ với chú ý rằng $\overrightarrow{U}$ và $\overrightarrow{I}$ cùng hướng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-11-l1-262-phasor.svg' | relative_url }}" alt="Giản đồ vectơ Bài L1/262">
  <figcaption>Giản đồ vectơ Bài L1/262</figcaption>
</figure>

Từ hình vẽ có $U = \sqrt{U_2^2 - U_1^2}$ và
$$\sin\varphi_1 = \frac{U_1}{U_2} = \frac{Z_L\sqrt{R^2 + Z_C^2}}{R Z_C}. \tag{2}$$
Từ $(1)$ và $(2)$, thay số tìm được $R = 400\,\Omega$; $\tan\varphi_1 = 1$ hay $\varphi_1 = \dfrac{\pi}{4}$; $U_2 = \dfrac{U_1}{\sin\varphi_1} = U_1\sqrt{2}$; $U = U_1\tan\varphi_1 = U_1$. Suy ra $U_1 = 100\text{ V}$; $U_2 = 100\sqrt{2}\text{ V}$; $I_C = I_R = \dfrac{\sqrt{2}}{4}\text{ A}$; $I_L = I = 0{,}5\text{ A}$.

Từ đó:
- $i = 0{,}5\sqrt{2}\sin 100\pi t \text{ (A)}$;
- $i_R = 0{,}5\sin\left(100\pi t - \dfrac{\pi}{4}\right)\text{ (A)}$;
- $u_R = u_C = 200\sin\left(100\pi t - \dfrac{\pi}{4}\right)\text{ (V)}$;
- $Z = \dfrac{U}{I} = 200\,\Omega$; $P = 50\text{ W}$.

2. Ta có $U_C = Z_C I = \dfrac{U Z_C}{\sqrt{R^2 + (Z_L - Z_C)^2}}$. $U_C$ đạt cực đại khi $Z_C Z_L = R^2 + Z_L^2$. Suy ra $Z_C = 1000\,\Omega$ và $C = \dfrac{10^{-5}}{\pi}\text{ F}$.

*Nhận xét:* Nhiều bạn ở Yên Bái, Thanh Hóa, Hà Nội, Ninh Thuận, Sơn La, Tây Ninh, Bắc Ninh, Cà Mau, Bà Rịa – Vũng Tàu, Nghệ An, Phú Yên, Quảng Ngãi, Quảng Trị, Bình Thuận, Đồng Tháp, TP Hồ Chí Minh, Nam Định, Đà Nẵng, Trà Vinh, Hà Tĩnh, Bình Định, Thái Bình, Hải Phòng, Bắc Giang, Phú Thọ, Vĩnh Phúc có lời giải đầy đủ và đúng. — *Mai Anh*

---

## Bài L2/262

**Đề bài.** Trong thí nghiệm giao thoa ánh sáng của Iâng, khoảng cách giữa hai khe sáng bằng $2\text{ mm}$, khoảng cách từ hai khe sáng đến màn quan sát bằng $3\text{ m}$.

1. Khi chiếu sáng các khe bằng một nguồn sáng đơn sắc người ta đo được khoảng cách từ vân sáng bậc $5$ đến vân sáng chính giữa bằng $4{,}5\text{ mm}$. Tính bước sóng ánh sáng.
2. Ở phía trước một trong hai khe đặt một bản mỏng phẳng trong suốt có hai mặt song song, dày $e = 8\,\mu\text{m}$ và có chiết suất $n = 1{,}5$. Khi đó hệ vân giao thoa ở câu 1 có gì thay đổi? Xác định độ dịch chuyển của hệ vân.
3. Bỏ bản mỏng đi và chiếu sáng các khe bằng nguồn ánh sáng trắng có bước sóng từ $0{,}4\,\mu\text{m}$ đến $0{,}75\,\mu\text{m}$. Tại điểm $M$ cách vân sáng chính giữa $0{,}5\text{ cm}$ có những bức xạ nào của nguồn cho vân sáng, những bức xạ nào cho vân tối?

**Hướng dẫn giải.**

1. Ta có $\lambda = \dfrac{ax}{kD}$, với $x = 4{,}5\text{ mm}$; $k = 5$. Suy ra $\lambda = 0{,}5\,\mu\text{m}$.
2. Khoảng vân không thay đổi, nhưng hiệu đường đi bây giờ bằng $d_2 - d'_1 = \dfrac{ax}{D} - (n - 1)e$. Vị trí vân sáng trung tâm bây giờ ứng với $k = 0$, hay $d_2 - d'_1 = 0$, suy ra $x_0 = \dfrac{(n - 1)eD}{a} = 6\text{ mm}$. Hệ vân dịch chuyển một đoạn $x_0 = 6\text{ mm}$ về phía khe có đặt bản mỏng.
3. Nếu tại $M$ có vân sáng thì $x_M = k\dfrac{\lambda D}{a} \implies \lambda = \dfrac{10}{3k}\;(\mu\text{m})$. Vì $0{,}4\,\mu\text{m} \le \lambda \le 0{,}75\,\mu\text{m}$ nên suy ra $4{,}4 \le k \le 8{,}3$, nghĩa là $k \in \{5, 6, 7, 8\}$. Như vậy có $4$ bức xạ cho vân sáng tại $M$, có bước sóng:
$$\lambda_5 = 0{,}67\,\mu\text{m}; \quad \lambda_6 = 0{,}56\,\mu\text{m}; \quad \lambda_7 = 0{,}48\,\mu\text{m}; \quad \lambda_8 = 0{,}42\,\mu\text{m}.$$
Nếu tại $M$ có vân tối thì tương tự như trên $\lambda = \dfrac{1}{2k + 1}\cdot\dfrac{20}{3}\;(\mu\text{m})$. Suy ra $k \in \{4, 5, 6, 7\}$; có $4$ bức xạ cho vân tối tại $M$:
$$\lambda'_4 = 0{,}74\,\mu\text{m}; \quad \lambda'_5 = 0{,}61\,\mu\text{m}; \quad \lambda'_6 = 0{,}51\,\mu\text{m}; \quad \lambda'_7 = 0{,}44\,\mu\text{m}.$$

*Nhận xét:* Nhiều bạn ở Thanh Hóa, Hà Nội, Nghệ An, Hà Tĩnh, Bắc Ninh, Phú Yên, Quảng Bình, An Giang, Cà Mau, Hưng Yên, Vĩnh Phúc có lời giải đúng và gọn. — *Mai Anh*

## Thông báo về việc tăng trang của Tạp chí Toán học và Tuổi trẻ

Với tinh thần không ngừng đổi mới, theo yêu cầu của nhiều bạn đọc và được phép của Vụ Báo chí, Bộ Văn hóa và Thông tin, từ số 268 (tháng 10 năm 1999) Tạp chí *Toán học và Tuổi trẻ* sẽ tăng thêm 4 trang. Đặc biệt, tạp chí sẽ dành trang phục vụ việc dạy và học chương trình Toán cấp Tiểu học. Rất mong các thầy giáo, cô giáo và các vị phụ huynh gửi bài, đồng thời động viên các em học sinh đến với Tạp chí. Từ số 268 (tháng 10/1999) giá của Tạp chí là 3.300đ. — *TH&TT*
