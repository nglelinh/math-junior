---
layout: thtt_article
title: "Một số bài toán về tập hợp điểm thỏa mãn bất đẳng thức"
slug: "02-mot-so-bai-toan-ve-tap-hop-diem-thoa-man-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 338
month: "08"
year: 2005
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/338/02-mot-so-bai-toan-ve-tap-hop-diem-thoa-man-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong hình học phẳng ta đã biết nhiều bài toán tìm tập hợp điểm thỏa mãn một đẳng thức nào đó, tập hợp điểm như thế thường là một đường thẳng, đường cong (hoặc một phần của chúng). Trên cơ sở các bài toán đó ta có thể mở rộng ra xét các bài toán tìm tập hợp điểm thỏa mãn một bất đẳng thức (BĐT) tương ứng với đẳng thức nói trên, khi đó tập hợp điểm thường là một miền mặt phẳng bị giới hạn bởi các đường thẳng, đường cong (hoặc một phần của chúng) mà các đường này thỏa mãn các đẳng thức tương ứng.

## Các bài toán cơ bản

### Bài toán 1

*Cho đoạn thẳng $AB$. Tìm tập hợp điểm $M$ trên mặt phẳng thỏa mãn $MA > MB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Nửa mặt phẳng bờ trung trực xx' chứa điểm B">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Dựng đường trung trực $xx'$ của $AB$, cắt $AB$ tại $N$ (h. 1). Gọi $H$ là hình chiếu của $M$ trên đường thẳng $AB$. Ta có $MA > MB \Leftrightarrow HA > HB \Leftrightarrow H$ thuộc tia $NB$ (khác $N$) $\Leftrightarrow M$ thuộc nửa mặt phẳng chứa $B$ bờ $xx'$ (không kể $xx'$).

Vậy tập hợp điểm $M$ thỏa mãn $MA > MB$ (hoặc là $MA < MB$) là nửa mặt phẳng chứa điểm $B$ (hoặc là chứa điểm $A$) bờ $xx'$, không kể $xx'$.

### Bài toán 2

*Cho hai đường thẳng $xx'$ và $yy'$ cắt nhau tại điểm $A$. Tìm tập hợp điểm $M$ sao cho khoảng cách $MH, MK$ từ điểm $M$ theo thứ tự đến $xx', yy'$ thỏa mãn $MH > MK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Miền góc zAt và z'At' thỏa mãn MH > MK">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $Az, Az'$ là hai tia phân giác của hai góc đối đỉnh $xAy$ và $x'Ay'$. Gọi $At, At'$ là hai tia phân giác của hai góc đối đỉnh $x'Ay$ và $xAy'$ (h. 2).

Xét điểm $M$ thuộc góc $yAz$. Kẻ $MH \perp xx'$ tại $H$. Kẻ $MK \perp yy'$ tại $K$. Nếu $K$ trùng $M$ thì có ngay $MH > MK$. Nếu $K$ khác $M$ thì tia $KM$ cắt tia phân giác $Az$ tại $B$. Từ $M$ trên đoạn $KB$ kẻ $MC \parallel zz'$ thì $MC$ cắt đoạn $AK$ của $\triangle ABK$ tại $N$ và cắt tia $Ax'$ tại $C$. Từ $N$ trên đoạn $MC$ kẻ $ND \parallel xx'$ thì $ND$ cắt đoạn $MH$ của $\triangle MCH$ tại $D$. Ta có:

$$MH > MD = MK. \qquad (1)$$

Nếu $M$ thuộc góc $xAz$, kẻ $MH \perp xx'$ thì tia $HM$ cắt tia phân giác $Az$ tại $B$, rồi làm tương tự như trên ta có $MH < MK$ $(2)$.

Từ $(1)$ và $(2)$ suy ra: Điểm $M$ thuộc góc $xAy$ thỏa mãn $MH > MK \Leftrightarrow M$ thuộc góc $yAz$, không kể $Az$.

Lập luận tương tự khi $M$ thuộc các góc $x'Ay'$, $x'Ay$, $xAy'$ dẫn đến kết luận: Tập hợp điểm $M$ sao cho khoảng cách $MH, MK$ từ điểm $M$ theo thứ tự đến $xx', yy'$ thỏa mãn $MH > MK$ (hoặc là $MH < MK$) là miền góc $zAt$ và $z'At'$ theo thứ tự (hoặc là miền góc $zAt'$ và $tAz'$), không kể các cạnh của góc.

### Bài toán 3

*Cho đường thẳng $xx'$ và độ dài $r$ không đổi. Tìm tập hợp điểm $M$ sao cho khoảng cách $MH$ từ $M$ đến đường thẳng $xx'$ thỏa mãn $MH < r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Dải mặt phẳng giữa hai đường thẳng song song yy' và zz'">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Dựng đoạn thẳng $AB \perp xx'$ tại $N$ sao cho $N$ là trung điểm của $AB$ và $AN = NB = r$ (h. 3). Qua $A$ dựng đường thẳng $yy' \parallel xx'$. Qua $B$ dựng đường thẳng $zz' \parallel xx'$. Dễ dàng thấy rằng $MH < AN = BN \Leftrightarrow M$ thuộc miền mặt phẳng nằm giữa $yy'$ và $zz'$.

Ta có: Tập hợp điểm $M$ sao cho khoảng cách $MH$ từ $M$ đến $xx'$ thỏa mãn $MH < r$ (hoặc là $MH > r$) là miền mặt phẳng nằm giữa $yy'$ và $zz'$ (hoặc là hai nửa mặt phẳng bờ $yy'$ và $zz'$ mà không chứa điểm $N$), không kể $yy'$ và $zz'$.

### Bài toán 4

*Cho điểm $O$ và độ dài $r$ không đổi. Tìm tập hợp điểm $M$ sao cho khoảng cách $MO < r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Miền trong đường tròn tâm O bán kính r">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Dễ thấy rằng: Tập hợp điểm $M$ sao cho $MO < r$ (hoặc là $ON > r$) là miền mặt phẳng nằm bên trong (hoặc là nằm bên ngoài) đường tròn tâm $O$ bán kính $OA = r$, không kể đường tròn đó (h. 4).

### Bài toán 5

*Cho đoạn thẳng $AB$ và số đo góc $\alpha$ không đổi với $0^\circ < \alpha < 180^\circ$. Tìm tập hợp điểm $M$ sao cho $\widehat{AMB} > \alpha$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Phần mặt phẳng nằm trong hai cung chứa góc alpha dựng trên đoạn AB">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Giả sử $\widehat{APB} = \alpha$. Trên nửa mặt phẳng chứa $P$ bờ $AB$ dựng cung chứa góc $\overset{\frown}{ApB}$ đi qua điểm $P$ (h. 5). Trên tia $AP$ lấy các điểm $M, N$ nào đó $M \ne A$ thì ta có $AM < AP < AN \Leftrightarrow \widehat{AMB} > \widehat{APB} > \widehat{ANB}$.

Như thế, tập hợp điểm $M$ thuộc nửa mặt phẳng chứa điểm $P$ bờ $AB$ thỏa mãn $\widehat{AMB} > \alpha$ (hoặc là $\widehat{AMB} < \alpha$) là miền mặt phẳng nằm bên trong (hoặc là nằm bên ngoài) cung tròn $\overset{\frown}{ApB}$ và đường thẳng $AB$, không kể đường thẳng $AB$. Xét tương tự với nửa mặt phẳng bờ $AB$ chứa điểm $Q$ ($P, Q$ nằm về hai phía của đường thẳng $AB$) mà $\widehat{AQB} = \alpha$, ta dẫn đến kết luận:

Tập hợp điểm $M$ thỏa mãn $\widehat{AMB} > \alpha$ (hoặc là $\widehat{AMB} < \alpha$) là phần mặt phẳng nằm bên trong (hoặc là bên ngoài) hai cung tròn $\overset{\frown}{ApB}$ và $\overset{\frown}{AqB}$, không kể đường thẳng $AB$.

Từ các bài toán cơ bản này có thể phát triển thành các bài toán với các BĐT phức tạp hơn.

## Một số bài toán khác

### Bài toán 6

*Cho tam giác $ABC$. Tìm tập hợp điểm $M$ thỏa mãn bất đẳng thức diện tích $S(MAB) > S(MAC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6 — Miền góc NAD và N'AE thỏa mãn S(MAB) > S(MAC)">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Giả sử đường thẳng $AM$ cắt đường thẳng $BC$ tại $P$. Dựng hình bình hành $ABCD$ và $ACBE$. Gọi $N$ là trung điểm của $BC$, $AN'$ là tia đối của tia $AN$. Kẻ $BH \perp AM$ tại $H$. Kẻ $CK \perp AM$ tại $K$ (h. 6). Ta có:

$$S(MAB) > S(MAC) \Leftrightarrow MA \cdot BH > MA \cdot CK \Leftrightarrow BH > CK \Leftrightarrow BP > CP \Leftrightarrow P \text{ thuộc tia } NC\ (P \ne N)$$

$\Leftrightarrow M$ thuộc miền góc $NAD$ và $N'AE$, không kể các đường thẳng $DE$ và $NN'$.

### Bài toán 7

*Cho tam giác $ABC$. Lấy điểm $M$ nào đó nằm trong $\triangle ABC$. Gọi $H, K, G$ là hình chiếu của điểm $M$ trên các cạnh $BC, CA, AB$.*
*a) Tìm tập hợp điểm $M$ sao cho $MK < MH < MG$.*
*b) Tìm tập hợp điểm $M$ thỏa mãn điều kiện $MH < MK + MG$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/thcs-hinh-7.svg' | relative_url }}" alt="Hình 7 — Phân giác AD, BE, CF của tam giác ABC và các hình chiếu của M, N">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.** Giả sử ba đường phân giác $AD, BE, CF$ của $\triangle ABC$ cắt nhau tại điểm $I$ ($D, E, F$ lần lượt thuộc $BC, CA, AB$, xem hình 7).

**a)** Theo bài toán 2 ta có:
- $MK < MH \Leftrightarrow M$ thuộc miền trong $\triangle ACF$ (không kể $CF$);
- $MH < MG \Leftrightarrow M$ thuộc miền trong $\triangle CBE$ (không kể $BE$).

Vì vậy $MK < MH < MG \Leftrightarrow M$ thuộc miền trong tam giác $CEI$ (không kể $CI$ và $IE$).

**b)** Giả sử tia $AM$ cắt $EF$ ở $N$. Gọi $P, Q, T$ lần lượt là hình chiếu của $N$ trên $BC, CA, AB$. Ta có $NQ + NT = NP$ *(bạn đọc tự chứng minh, hoặc xem lời giải bài T4/261 trong THTT số 265 tháng 7.1999)*.

Từ đó nếu $M_1$ trên tia $AN$ trong miền tam giác $AEF$ mà $AM_1 < AN$ thì:

$$M_1K_1 + M_1G_1 < NQ + NT = NP < M_1H_1. \qquad (3)$$

Nếu $M$ trên tia $AN$ trong miền tứ giác $BFEC$ mà $AM > AN$ thì:

$$MK + MG > NQ + NT = NP > MH. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra: Tập hợp điểm $M$ trong $\triangle ABC$ thỏa mãn $MH < MK + MG$ là miền tứ giác $BFEC$, không kể $EF$.

Từ các bài toán về tìm tập hợp điểm thỏa mãn một đẳng thức, các bạn hãy sáng tạo ra các bài toán tìm tập hợp điểm thỏa mãn một bất đẳng thức tương ứng với đẳng thức trên.

### Bài tập

**Bài 1.** Cho đường tròn tâm $O$ bán kính $R$.
a) Tìm tập hợp điểm $M$ nằm trong đường tròn trên sao cho $MO > 2MP$, trong đó $P$ là giao điểm của tia $OM$ với đường tròn.
b) Tìm tập hợp điểm $M$ nằm trong đường tròn trên sao cho có thể kẻ dây $AB$ đi qua $M$ thỏa mãn $MA = 2MB$.

**Bài 2.** Cho tam giác $ABC$ có $AB = AC$. Lấy điểm $M$ nào đó nằm trong tam giác $ABC$. Gọi $H, K, G$ lần lượt là hình chiếu của điểm $M$ trên các cạnh $BC, CA, AB$. Tìm tập hợp điểm $M$ sao cho $MH^2 < MK \cdot MG$.
