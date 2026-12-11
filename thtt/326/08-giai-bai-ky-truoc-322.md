---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 322 & Cuộc thi kỉ niệm 40 năm THTT)"
slug: "08-giai-bai-ky-truoc-322"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 326
month: "08"
year: 2004
magazine_pages: "14–20, 23"
pages: "14–20, 23"
lang: vi
permalink: /thtt/326/08-giai-bai-ky-truoc-322/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## I. Giải các bài của số 322

### Bài T1/322 (Lớp 6)

*Tìm tất cả các số nguyên $x$ thỏa mãn:*
$$|x - 3| + |x - 10| + |x + 101| + |x + 990| + |x + 1000| = 2004. \tag{1}$$

**Lời giải.** Trước hết lưu ý rằng, với bất kì $a$, ta có $|a| = |-a|$. Do đó $|x - 3| = |3 - x|$ và $|x - 10| = |10 - x|$.

Phương trình trong đầu bài tương đương với:
$$|3 - x| + |10 - x| + |x + 101| + |x + 990| + |x + 1000| = 2004.$$

Mặt khác, ta cũng luôn có $|a| \ge a$, nên:
$$\begin{cases} |3 - x| \ge 3 - x \\ |10 - x| \ge 10 - x \\ |x + 990| \ge x + 990 \\ |x + 1000| \ge x + 1000. \end{cases}$$

Từ $(1)$ và các BĐT trên, ta được:
$$2004 \ge (3 - x) + (10 - x) + |x + 101| + (x + 990) + (x + 1000) = |x + 101| + 2003.$$

Vậy nếu $x$ là nghiệm của phương trình đã cho thì nó phải thỏa mãn bất đẳng thức $|x + 101| \le 1$. Vì $x$ là một số nguyên nên $(x + 101)$ chỉ có thể nhận các giá trị $-1; 0; 1$. Do đó $x = -102$; $x = -101$; $x = -100$.

Bằng cách thử trực tiếp từng giá trị trên vào phương trình trong đầu bài, ta được các nghiệm: $x = -102$; $x = -100$.

*(Nguyễn Anh Dũng — Bảng vàng khen ngợi các bạn ở Nghệ An, Gia Lai, Thanh Hóa.)*

### Bài T2/322 (Lớp 7)

*Cho tam giác $ABC$ với đường trung tuyến $AM$. Gọi $O_1$ và $O_2$ theo thứ tự là giao điểm của các đường phân giác trong của các tam giác $ABM$ và $ACM$. Chứng minh rằng $MO_1 = MO_2$ khi và chỉ khi $AB = AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-t2-322.svg' | relative_url }}" alt="Hình vẽ giải bài T2/322">
  <figcaption>Hình vẽ giải bài T2/322</figcaption>
</figure>

**Lời giải.**

a) Giả sử tam giác $ABC$ cân tại $A$. Khi đó dễ dàng suy ra $\triangle ABM = \triangle ACM$ (c.c.c) $\Rightarrow \triangle O_1KM = \triangle O_2HM$ (g.c.g) $\Rightarrow MO_1 = MO_2$.

b) Ngược lại, giả sử $MO_1 = MO_2$, ta phải chứng minh $AB = AC$.

Giả sử $AB < AC$. Gọi $r_1, r_2$; $p_1, p_2$ lần lượt là bán kính đường tròn nội tiếp và nửa chu vi của các tam giác $ABM$ và $ACM$. Do $AB < AC$ nên $p_1 < p_2$. Mặt khác, $S_{ABM} = S_{ACM}$ (hai tam giác có cùng đường cao hạ từ đỉnh $A$ và hai đáy $BM = CM$), suy ra $p_1 r_1 = p_2 r_2 \Rightarrow r_1 > r_2$ $(1)$.

Vì tam giác $O_1 M O_2$ vuông cân tại $M$ $\Rightarrow \triangle O_1KM = \triangle MHO_2$ (cạnh huyền, góc nhọn) $\Rightarrow KM = O_2H = r_2$.

Trên $AC$ lấy $AD = AB$. Có $\triangle ABM = \triangle ADM$ (c.g.c) $\Rightarrow \widehat{AMB} = \widehat{AMD} < \widehat{AMC} \Rightarrow \widehat{AMB} < 90^\circ \Rightarrow \widehat{O_1MK} < 45^\circ \Rightarrow O_1K < KM \Rightarrow r_1 < r_2$ $(2)$.

Rõ ràng $(1)$ và $(2)$ mâu thuẫn. Vậy không thể xảy ra $AB < AC$. Hoàn toàn tương tự, ta cũng chứng minh được không thể xảy ra $AC < AB$. Vậy $AB = AC$ (đpcm).

*(Nguyễn Xuân Bình — Bảng vàng khen ngợi các bạn ở Hưng Yên, Thanh Hóa, Đắk Lắk, Hải Phòng.)*

### Bài T3/322

*Có bốn viên bi mà tổng khối lượng của từng cặp viên bi là $a, b, c, d, e, f$ và thỏa mãn $a + b + c + d + e + f = a^3 + b^3 + c^3 + d^3 + e^3 + f^3 = 6$ (đvkl). Tìm khối lượng của các viên bi đó.*

**Lời giải.** Kí hiệu $x, y, z, t$ là khối lượng của bốn viên bi.

*Cách 1.* Rõ ràng $a, b, c, d, e, f$ là các số dương. Áp dụng bất đẳng thức Cô-si, ta có $a^3 + 2 = a^3 + 1 + 1 \ge 3\sqrt[3]{a^3 \cdot 1 \cdot 1} = 3a$. Tương tự cho $b, c, d, e, f$. Cộng từng vế các BĐT trên, ta được:
$$a^3 + b^3 + c^3 + d^3 + e^3 + f^3 + 12 \ge 3(a + b + c + d + e + f). \tag{1}$$

Theo đầu bài thì $a + b + c + d + e + f = a^3 + b^3 + c^3 + d^3 + e^3 + f^3 = 6$, nên đẳng thức ở $(1)$ phải xảy ra, điều này tương đương với $a = b = c = d = e = f = 1$. Do đó $x + y = x + z = x + t = y + z = y + t = z + t = 1$. Suy ra $x = y = z = t = \dfrac{1}{2}$ (đvkl).

*Cách 2.* Theo bài ra ta có $a + b + c + d + e + f = 3(x + y + z + t) = 6$; do đó $x + y + z + t = 2$. Mặt khác:
$$6 = a^3 + b^3 + c^3 + d^3 + e^3 + f^3 = [(x + y)^3 + (z + t)^3] + [(x + z)^3 + (y + t)^3] + [(x + t)^3 + (y + z)^3]$$
$$= (x + y + z + t)(3x^2 + 3y^2 + 3z^2 + 3t^2) = 6(x^2 + y^2 + z^2 + t^2),$$
nên $x^2 + y^2 + z^2 + t^2 = 1$. Do đó $4 = 2^2 = (x + y + z + t)^2 \le 4(x^2 + y^2 + z^2 + t^2) = 4$. Suy ra $x = y = z = t = \dfrac{1}{2}$ (đvkl).

*(Trần Hữu Nam — Bạn Đỗ Tuấn Hoàng Anh ở TP. Hồ Chí Minh đã khái quát hóa cho $n$ viên bi, nhóm $k$ viên, mũ $p \in \mathbb{Z}^+, p \ne 1$. Bảng vàng khen ngợi các bạn trên toàn quốc.)*

### Bài T4/322

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{a^6}{b^3 + c^3} + \dfrac{b^6}{c^3 + a^3} + \dfrac{c^6}{a^3 + b^3}$, trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 1$.*

**Lời giải.** Đặt $M$ là biểu thức đã cho, $N = a^3 + b^3 + c^3$, $P = a^2 + b^2 + c^2$. Sử dụng bất đẳng thức Bu-nhi-a-cốp-xki cho những bộ ba số thực dương thích hợp, ta có:
$$M \cdot 2N = \left(\frac{a^6}{b^3 + c^3} + \frac{b^6}{c^3 + a^3} + \frac{c^6}{a^3 + b^3}\right)(b^3 + c^3 + c^3 + a^3 + a^3 + b^3) \ge (a^3 + b^3 + c^3)^2 = N^2,$$
$$N = (a^3 + b^3 + c^3)(a + b + c) \ge (a^2 + b^2 + c^2)^2 = P^2,$$
$$9P^2 = (1 + 1 + 1)^2(a^2 + b^2 + c^2)^2 \ge (a + b + c)^4 = 1.$$

Nhân theo từng vế của ba bất đẳng thức trên ta được $18M \ge 1$ hay $M \ge \dfrac{1}{18}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. Vậy giá trị nhỏ nhất của $M$ là $\dfrac{1}{18}$ đạt được tại $a = b = c = \dfrac{1}{3}$.

*(Phan Doãn Thoại — Tòa soạn nhận được 270 bài dự thi, trong đó 265 bài giải đúng. Khen ngợi các bạn lớp 7, 8, 9 có lời giải gọn.)*

### Bài T5/322

*Cho đường tròn tâm $O$ ngoại tiếp tam giác $ABC$ với đường kính $AD$. Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Các đường thẳng $AI$ và $DI$ cắt đường tròn tâm $O$ lần nữa tại $H$ và $K$ theo thứ tự. Kẻ $IJ \perp BC$ tại $J$. Chứng minh rằng ba điểm $H, K, J$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-t5-322.svg' | relative_url }}" alt="Hình vẽ giải bài T5/322">
  <figcaption>Hình vẽ giải bài T5/322</figcaption>
</figure>

**Lời giải.** *(Dựa theo chứng minh của Nguyễn Mạnh An, 9B, THCS Trần Phú, Hà Nam).*

Kẻ đường kính $HP$. Hạ $IQ \perp AB$. Dễ thấy $\triangle AQI \sim \triangle PBH$. Suy ra $\dfrac{AI}{HP} = \dfrac{IQ}{BH}$, từ đó $\dfrac{AI}{AD} = \dfrac{IJ}{BH}$ $(1)$.

Mặt khác $\widehat{HBI} = \dfrac{1}{2}(\widehat{ABC} + \widehat{BAC}) = \widehat{HIB}$. Nên $\triangle HBI$ cân tại $H$, hay $HB = HI$. Cùng với $(1)$ suy ra:
$$\frac{AI}{AD} = \frac{IJ}{IH}. \tag{2}$$

Do phân giác $AI$ cắt đường tròn tại $H$ nên $\widehat{HB} = \widehat{HC}$. Suy ra $OH \perp BC$. Nên $IJ \parallel OH$. Suy tiếp ra $\widehat{JIH} = \widehat{IHO} = \widehat{HAO}$ (do $\triangle OAH$ cân). Từ đó $\widehat{JIH} = \widehat{HAD}$ $(3)$.

Từ $(2)$ và $(3)$ suy ra $\triangle IJH \sim \triangle AID$. Do đó $\widehat{IHJ} = \widehat{ADI}$ $(*)$.

Mặt khác $\widehat{ADK} = \widehat{AHK}$ ($= \dfrac{1}{2}\text{sđ}\widehat{AH}$) $(**)$.

Từ $(*)$ và $(**)$ có $\widehat{IHJ} = \widehat{AHK}$. Vì $K, J$ nằm cùng phía đối với đường thẳng $AH$ nên $H, K, J$ thẳng hàng.

*(Vũ Kim Thủy — Bảng vàng khen ngợi các bạn ở Vĩnh Phúc, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Khánh Hòa, Đắk Lắk, TP. Hồ Chí Minh.)*

### Bài T6/322

*Chứng minh bất đẳng thức:*
$$\frac{1}{2}\left(\sum_{i=1}^n x_i + \sum_{i=1}^n \frac{1}{x_i}\right) \ge n - 1 + \frac{n}{\sum_{i=1}^n x_i} \tag{*}$$
*trong đó $x_i$ ($i = 1, 2, \dots, n$) là các số thực dương thỏa mãn $\sum_{i=1}^n x_i^2 = n$, còn $n$ là số nguyên lớn hơn $1$.*

**Lời giải.** *(Của nhiều bạn).* Ta có:
$$\left(\sum_{i=1}^n x_i + \sum_{i=1}^n \frac{1}{x_i}\right)\left(\sum_{i=1}^n x_i\right) - 2(n - 1)\left(\sum_{i=1}^n x_i\right) - 2n$$
$$= \left(\sum_{i=1}^n x_i\right)^2 + \left(\sum_{i=1}^n \frac{1}{x_i}\right)\left(\sum_{i=1}^n x_i\right) - 2(n - 1)\left(\sum_{i=1}^n x_i\right) - 2n$$
$$= \sum_{i=1}^n x_i^2 + \sum_{i \ne j} x_i x_j + n + \sum_{i \ne j} \frac{x_i}{x_j} - 2(n - 1)\left(\sum_{i=1}^n x_i\right) - 2n$$
$$= \sum_{i \ne j}\left(x_i x_j + \frac{x_i}{x_j}\right) - 2(n - 1)\left(\sum_{i=1}^n x_i\right) = \sum_{i \ne j}\left(x_i x_j + \frac{x_i}{x_j} - 2x_i\right) = \sum_{i \ne j} x_i \frac{(x_j - 1)^2}{x_j} \ge 0.$$

Chia hai vế cho $2\left(\sum_{i=1}^n x_i\right)$ ta suy ra bất đẳng thức $(*)$. Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \dots = x_n = 1$.

*(Nguyễn Minh Đức — Bảng vàng khen ngợi các bạn lớp 9, 10 trên toàn quốc.)*

### Bài T7/322

*Dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $u_n = \displaystyle\sum_{k=1}^n \frac{1}{(k!)^2}$ với $n = 1, 2, 3, \dots$. Chứng minh rằng dãy số này có giới hạn và giới hạn đó là số vô tỉ.*

**Lời giải.** *(Của đa số các bạn).*

a) *Chứng minh dãy $(u_n)$ là một dãy có giới hạn:* Ta có $\dfrac{1}{(k!)^2} > 0$ nên $(u_n)$ là một dãy tăng và $u_n > 1 + \dfrac{1}{4}$ với $n > 2$. Mặt khác $(u_n)$ bị chặn trên. Thật vậy, ta có $\dfrac{1}{(k!)^2} < \dfrac{1}{(k - 1)k}$, $\forall k > 1$ nên:
$$u_n = \sum_{k=1}^n \frac{1}{(k!)^2} < 1 + \frac{1}{4} + \sum_{k=3}^n \frac{1}{(k - 1)k} = 1 + \frac{1}{4} + \frac{1}{2} - \frac{1}{n} < 1 + \frac{3}{4} < 2.$$
Từ đó suy ra dãy $(u_n)$ có giới hạn hữu hạn $a$ với $1 < a < 2$.

b) *Chứng minh $a$ là một số vô tỉ:* Giả sử $a$ hữu tỉ, tức $a = \dfrac{p}{q}$ với $(p, q) = 1$ và $q > 1$ (do $1 < a < 2$). Khi đó, ta có $(q!)^2 a = p(q - 1)! q!$ là một số nguyên dương. Nhận xét rằng:
$$(q!)^2 a = (q!)^2 \lim_{n \to \infty} \sum_{k=1}^n \frac{1}{(k!)^2} = \sum_{k=1}^q \frac{(q!)^2}{(k!)^2} + \lim_{n \to \infty} \sum_{k=q+1}^n \frac{(q!)^2}{(k!)^2}. \tag{1}$$

Do $\sum_{k=1}^q \dfrac{(q!)^2}{(k!)^2}$ là một số nguyên dương nên từ $(1)$ suy ra $\lim_{n \to \infty} \sum_{k=q+1}^n \dfrac{(q!)^2}{(k!)^2}$ cũng là một số nguyên $(2)$.

Mặt khác ta lại có:
$$0 < \sum_{k=q+1}^n \frac{(q!)^2}{(k!)^2} < \sum_{j=1}^{n-q} \frac{1}{(q + 1)^{2j}},$$
và $0 < \lim_{n \to \infty} \sum_{j=1}^{n-q} \dfrac{1}{(q + 1)^{2j}} = \dfrac{1}{q(q + 2)} < \dfrac{1}{3}$. Suy ra $0 < \lim_{n \to \infty} \sum_{k=q+1}^n \dfrac{(q!)^2}{(k!)^2} < 1$, mâu thuẫn với $(2)$. Từ đây ta thu được đpcm.

*(Nguyễn Văn Mậu — Bảng vàng khen ngợi các bạn trên toàn quốc.)*

### Bài T8/322

*Cho hình tứ diện $SABC$. Các điểm $M, N, P$ theo thứ tự nằm trên các cạnh $SA, SB, SC$ và thỏa mãn $AM = BN = CP$ ($M, N, P$ không trùng các đỉnh $S, A, B, C$). Gọi $G$ là trọng tâm của $\triangle MNP$. Chứng minh rằng điểm $G$ luôn nằm trên một đường thẳng cố định khi $M, N, P$ di động trên $SA, SB, SC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-t8-322.svg' | relative_url }}" alt="Hình vẽ giải bài T8/322">
  <figcaption>Hình vẽ giải bài T8/322</figcaption>
</figure>

**Lời giải.** *(Của bạn Lê Nam Trường, 10T, THPT chuyên Hà Tĩnh, Hà Tĩnh).*

Gọi $\vec{e}_1, \vec{e}_2, \vec{e}_3$ là các véctơ đơn vị, theo thứ tự cùng hướng với các tia $SA, SB, SC$. Đặt $\vec{u} = \vec{e}_1 + \vec{e}_2 + \vec{e}_3$ và $k = AM = BN = CP$ ($k$ thay đổi).

Gọi $G_0$ là trọng tâm $\triangle ABC$. Vì $G$ là trọng tâm $\triangle MNP$ nên ta có:
$$3\overrightarrow{G_0G} = \overrightarrow{AM} + \overrightarrow{BN} + \overrightarrow{CP} = k(-\vec{e}_1 - \vec{e}_2 - \vec{e}_3) = -k\vec{u}.$$

Suy ra $G$ thuộc đường thẳng cố định $d$ qua $G_0$ và song song với $\vec{u}$ khi $M, N, P$ thay đổi và thỏa mãn điều kiện đề bài.

*(Nguyễn Minh Hà — Bạn Nguyễn Hoàng Việt ở TP. Hồ Chí Minh đã mở rộng bài toán cho hình chóp $SA_1A_2\dots A_n$. Bảng vàng khen ngợi các bạn ở Đà Nẵng, Thái Bình, Hải Dương, Hà Nam, Thanh Hóa, Quảng Ngãi, Hà Nội.)*

### Bài L1/322

*Trên mặt bàn nằm ngang nhẵn $P$ có một quả cầu nhỏ khối lượng $m$ được buộc vào một sợi dây không dãn $MOA$. Sợi dây xuyên qua lỗ $O$ (hình vẽ). Đầu $A$ của dây chịu tác dụng lực $\vec{F}$ sao cho $A$ chuyển động thẳng đứng đi xuống với vận tốc không đổi. Hãy tìm biểu thức của lực căng của sợi dây phụ thuộc vào khoảng cách $OM = r$, biết rằng lúc đầu quả cầu cách $O$ một đoạn $OM = r_0$ và đoạn dây $OM$ có vận tốc góc là $\omega_0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-l1-322.svg' | relative_url }}" alt="Hình vẽ giải bài L1/322">
  <figcaption>Hình vẽ bài L1/322</figcaption>
</figure>

**Lời giải.** Quả cầu $m$ chịu tác dụng của trọng lực $\vec{P}$, phản lực vuông góc $\vec{N}$ của mặt bàn và lực căng $\vec{T}$ của sợi dây (có cường độ bằng $F$). Tổng mômen các lực đó đối với trục $Oz$ bằng không nên mômen động lượng của quả cầu (đối với $Oz$) được bảo toàn. Ta có:
$$m r_0^2 \omega_0 = m r^2 \omega. \tag{1}$$

Từ đó:
$$T = F = m \omega^2 r = \frac{m \omega_0^2 r_0^4}{r^3}.$$

*(Mai Anh — Bảng vàng khen ngợi các bạn ở Bắc Ninh, Vĩnh Phúc, Bắc Giang, Đồng Nai, Hưng Yên, Hải Dương, Thái Nguyên, Nghệ An.)*

### Bài L2/322

*Một lực không đổi $\vec{F}$ bắt đầu tác dụng lên một vật đang chuyển động với vận tốc $\vec{v}$. Sau khoảng thời gian $\Delta t$ độ lớn vận tốc của vật giảm 2 lần. Cũng sau khoảng thời gian $\Delta t$ tiếp theo, độ lớn vận tốc lại giảm 2 lần. Hãy xác định độ lớn vận tốc của vật sau khoảng thời gian $3\Delta t$ kể từ khi lực $\vec{F}$ bắt đầu tác dụng lên vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-l2-322.svg' | relative_url }}" alt="Giản đồ véctơ vận tốc bài L2/322">
  <figcaption>Giản đồ véctơ bài L2/322</figcaption>
</figure>

**Lời giải.** Kí hiệu $\vec{V}_1, \vec{V}_2, \vec{V}_3$ lần lượt là vận tốc của vật sau các khoảng thời gian $\Delta t, 2\Delta t, 3\Delta t$ kể từ khi tác dụng lực. Áp dụng định luật II Niutơn ta có $\Delta\vec{V} = \dfrac{\vec{F}\cdot\Delta t}{m}$. Ta có giản đồ véctơ như hình trên. Áp dụng định lí về trung tuyến ta có:
$$V_1^2 = \frac{V^2 + V_2^2}{2} - \left(\frac{2\vec{F}\cdot\Delta t}{m}\right)^2 \cdot \frac{1}{4}, \tag{1}$$
$$V_2^2 = \frac{V_1^2 + V_3^2}{2} - \left(\frac{2\vec{F}\cdot\Delta t}{m}\right)^2 \cdot \frac{1}{4}. \tag{2}$$

Biết $V_1 = \dfrac{V}{2}$, $V_2 = \dfrac{V}{4}$, từ $(1)$ và $(2)$ tìm được:
$$V_3 = \frac{\sqrt{7}}{4}V.$$

*(Mai Anh — Bảng vàng khen ngợi các bạn trên toàn quốc.)*

## II. Lời giải Cuộc thi kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ

### Bài T3/THCS

*Gọi $x, y$ là hai số nguyên khác $-1$ sao cho $\dfrac{x^3 + 1}{y + 1} + \dfrac{y^3 + 1}{x + 1}$ là một số nguyên. Chứng minh rằng $x^{2004} - 1$ chia hết cho $y + 1$.*

**Lời giải.** Đặt $\dfrac{x^3 + 1}{y + 1} = \dfrac{a}{b}$ và $\dfrac{y^3 + 1}{x + 1} = \dfrac{c}{d}$ trong đó $a, b, c, d$ là các số nguyên và $b > 0, d > 0$, $(a, b) = 1$, $(c, d) = 1$.

Từ giả thiết có $\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{ad + bc}{bd}$ là số nguyên nên $(ad + bc) \;\vdots\; bd \Rightarrow ad \;\vdots\; b$. Vì $(a, b) = 1$ nên $d \;\vdots\; b$ $(1)$.

Mặt khác $\dfrac{a}{b}\cdot\dfrac{c}{d} = \dfrac{x^3 + 1}{y + 1}\cdot\dfrac{y^3 + 1}{x + 1} = (x^2 - x + 1)(y^2 - y + 1)$ là số nguyên nên $ac \;\vdots\; d$. Vì $(c, d) = 1$ nên $a \;\vdots\; d$ $(2)$.

Từ $(1)$ và $(2)$ có $a \;\vdots\; b$, nhưng $(a, b) = 1$ nên chỉ có thể $b = 1$. Do đó $x^3 + 1 = a(y + 1)$ hay $(x^3 + 1) \;\vdots\; (y + 1)$ $(3)$.

Ta có $x^{2004} - 1 = (x^6)^{334} - 1$ chia hết cho $x^6 - 1 = (x^3 + 1)(x^3 - 1)$. Từ đó và $(3)$ suy ra $x^{2004} - 1$ chia hết cho $y + 1$.

*Nhận xét (Việt Hải):* Cách giải khác: Coi $\dfrac{a}{b}$ và $\dfrac{c}{d}$ là hai nghiệm hữu tỉ của phương trình bậc hai $x^2 - mx + n = 0$ với hệ số $m, n$ nguyên; do hệ số của $x^2$ bằng $1$ nên suy ra $b = d = 1 \Rightarrow$ có $(3)$.

### Bài T4/THCS

*Gọi $H$ là trực tâm của một tam giác $ABC$ không vuông. Gọi $D$ và $E$ lần lượt là trung điểm của $BC$ và $AH$. Gọi $F$ là hình chiếu vuông góc của $H$ trên đường phân giác trong của góc $\widehat{BAC}$. Chứng minh rằng ba điểm $D, E, F$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-40nam-t4-thcs.svg' | relative_url }}" alt="Hình vẽ giải bài T4/THCS">
  <figcaption>Hình vẽ giải bài T4/THCS</figcaption>
</figure>

**Lời giải 1.** Gọi $B'$ và $C'$ lần lượt là chân các đường cao hạ từ các đỉnh $B$ và $C$, thế thì $B', C'$ và $F$ nằm trên đường tròn tâm $E$ đường kính $AH$. Ta có $EB' = EC'$. Vì $B'$ và $C'$ nằm trên đường tròn đường kính $BC$ nên ta có $DB' = DC'$. Vậy đường thẳng $DE$ là đường trung trực của $B'C'$. Mặt khác vì $HF \perp AP$ tại $F$ thuộc tia phân giác $AP$ của góc $BAC$ nếu góc $A$ nhọn, hoặc $F$ thuộc tia phân giác $AP'$ của góc đối đỉnh của góc $BAC$ nếu góc $A$ tù nên trong cả hai trường hợp, $F$ đều là trung điểm của cung nhỏ $\widehat{B'C'}$ của đường tròn tâm $E$, do đó $FB' = FC'$ suy ra $F$ thuộc đường thẳng $DE$. Vậy ba điểm $D, E$ và $F$ thẳng hàng trên trung trực của đoạn thẳng $B'C'$.

**Lời giải 2.** Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$ và $Q$ là giao điểm của tia phân giác $AP$ của góc $BAC$ với đường thẳng $OD$. Dễ dàng chứng minh rằng $AH$ và $AO$ đối xứng với nhau qua phân giác $AP$ của góc $ABC$, đồng thời $\triangle EAF$ cân ở $E$; suy ra $\widehat{EFA} = \widehat{EAF} = \widehat{OAF}$ và do đó $EF \parallel OA$ $(1)$.

Mặt khác, ta có (một tính chất quen thuộc của trực tâm tam giác) $OD = AE = EH$ và $AH \parallel OD$ nên $OAED$ là một hình bình hành, và vì vậy $ED \parallel OA$ $(2)$.

Từ $(1)$ và $(2)$ suy ra hai đường thẳng $EF$ và $ED$ trùng nhau hay $D, E, F$ thẳng hàng.

*(Nguyễn Đăng Phất — Chú ý hình chiếu vuông góc $G$ của $H$ trên phân giác ngoài góc $BAC$ cũng nằm trên đường thẳng $DE$.)*

### Bài T3/THPT

*Tìm tất cả các số nguyên dương $a, m, n$ thỏa mãn điều kiện:*
$$(a - 1)^m = a^n - 1.$$

**Lời giải.** Dễ thấy các bộ ba $(1; m; n)$, $(a; 1; 1)$, $(2; m; 1)$ với các số nguyên dương $a, m$ và $n$ tùy ý đều nghiệm đúng phương trình đã cho.

Sau đây, ta sẽ tìm các nghiệm $(a; m; n)$ của phương trình với giả thiết rằng $a, m, n$ là các số nguyên thỏa mãn $a \ge 3, m > 1$ và $n > 1$.

Gọi $p$ là một ước nguyên tố bất kì của $n$. Khi đó $(a^p - 1) \mid (a^n - 1) \Rightarrow (a^p - 1) \mid (a - 1)^m$. Gọi $q$ là một ước nguyên tố bất kì của $A = (a^p - 1) : (a - 1) = a^{p-1} + a^{p-2} + \dots + a + 1$ $(1)$.

Theo $(1)$ ta có $q \mid (a^p - 1) \Rightarrow q \mid (a - 1)^m \Rightarrow a \equiv 1 \pmod{q} \Rightarrow A \equiv p \pmod{q} \Rightarrow 0 \equiv p \pmod{q} \Rightarrow p = q$.

Điều đó chứng tỏ $A$ có dạng $A = p^s$ (với $s$ nguyên dương). Nếu như $p \ge 3$ thì bằng cách đặt $a = kp + 1$, ta có:
$$p^s = A = \frac{a^p - 1}{a - 1} = \frac{(kp + 1)^p - 1}{kp} = Bp^2 + p \quad (\text{với } B \in \mathbb{N}^*) \Rightarrow A = p.$$

Nhưng đó là điều vô lí vì $A = a^{p-1} + a^{p-2} + \dots + a + 1 > 2^p - 1 > p$. Vậy, $p = 2$ và $n$ phải là một lũy thừa của $2$. Giả sử $n = 2^s$.

Giả sử $p$ là một ước nguyên tố bất kì của $a - 1$, tức là $a \equiv 1 \pmod{p}$. Chia hai vế của phương trình cho $a - 1$, ta được $(a - 1)^{m-1} = a^{n-1} + a^{n-2} + \dots + a + 1$ $(2)$.

Từ $(2)$ ta có $(a - 1)^{m-1} \equiv n \pmod{p}$, kéo theo $n = 2^s \equiv 0 \pmod{p}$, tức là $p = 2$. Vậy $a - 1$ cũng không có ước nguyên tố lẻ. Đặt $a - 1 = 2^t$, phương trình trở thành:
$$2^{tm} = (2^t + 1)^{2^s} - 1. \tag{3}$$

Vì $n > 1$ nên $s \ge 1$ và vế phải của $(3)$ luôn chia hết cho $(2^t + 1)^2 - 1 = 2^{t+1}(2^{t-1} + 1)$, suy ra $t = 1$, nghĩa là $a = 3$.

Nếu như $s > 1$ thì vế phải của $(3)$ luôn chia hết cho $(2^1 + 1)^2 + 1 = 10$, mâu thuẫn với $(3)$. Điều đó chứng tỏ $s = 1$ và $n = 2$. Từ đó suy ra $m = 3$. Thử lại ta thấy bộ ba $(a; m; n) = (3; 3; 2)$ nghiệm đúng phương trình.

Tóm lại, phương trình đã cho có các nghiệm: $(3; 3; 2)$, $(1; m; n)$, $(a; 1; 1)$, $(2; m; 1)$ với $a, m, n$ nguyên dương tùy ý.

*NGUYỄN HUY ĐOAN*

### Bài T4/THPT

*Cho bốn điểm $A, B, C, D$ cùng nằm trên một đường tròn. Chứng minh rằng ba trục đẳng phương của các cặp đường tròn với các đường kính $AB$ và $CD$, $BC$ và $DA$, $AC$ và $BD$ là đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/giai-40nam-t4-thpt.svg' | relative_url }}" alt="Hình vẽ giải bài T4/THPT">
  <figcaption>Hình vẽ giải bài T4/THPT</figcaption>
</figure>

**Lời giải.** Giả sử $A, B, C, D$ được sắp xếp trên đường tròn tâm $O$ theo chiều kim đồng hồ. Kí hiệu $\mathscr{C}_i$ ($i = 1, 2, \dots, 6$) là các đường tròn đường kính $AB, CD, BC, DA, AC, BD$. Gọi $M, N$ lần lượt là trung điểm của $AB, CD$; $G$ là trung điểm của $MN$; $H$ là điểm đối xứng của $O$ qua $G$.

Nếu $A, B, C, D$ là bốn đỉnh của một hình thang cân (hình chữ nhật, hình vuông) thì kết quả là hiển nhiên (bạn đọc tự kiểm tra). Bây giờ ta giả sử $E$ là giao điểm của $AB$ và $CD$. Nhận thấy tứ giác $MONH$ là hình bình hành, suy ra:
$$\begin{cases} OM \parallel NH \\ ON \parallel MH \end{cases} \quad \text{mà} \quad \begin{cases} OM \perp AB \\ ON \perp CD \end{cases} \Rightarrow MH \perp CD \text{ và } NH \perp AB.$$

Từ đó $H$ là trực tâm $\triangle EMN$, do đó $EH \perp MN$ $(1)$. Vì $AB$ là trục đẳng phương của hai đường tròn $\mathscr{C}_1$ và $(O)$; $CD$ là trục đẳng phương của hai đường tròn $\mathscr{C}_2$ và $(O)$ nên $E$ là tâm đẳng phương của ba đường tròn $\mathscr{C}_1, \mathscr{C}_2, (O)$. Từ $(1)$ suy ra $EH$ là trục đẳng phương của hai đường tròn $\mathscr{C}_1, \mathscr{C}_2$. Nói cách khác trục đẳng phương của $\mathscr{C}_1$ và $\mathscr{C}_2$ đi qua $H$. Chứng minh tương tự ta cũng thấy các trục đẳng phương của các cặp đường tròn $(\mathscr{C}_3, \mathscr{C}_4)$, $(\mathscr{C}_5, \mathscr{C}_6)$ đi qua $H$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Điểm đồng quy của ba trục đẳng phương cũng chính là điểm đồng quy của các đường thẳng đi qua trung điểm một cạnh và vuông góc với cạnh đối diện của tứ giác nội tiếp $ABCD$, đồng thời là điểm đồng quy của bốn đường thẳng R. Simson của các điểm $A, B, C, D$ ứng với các tam giác $BCD, ACD, ABD, ABC$ (xem bài T9/232, THTT tháng 10 năm 1996).
