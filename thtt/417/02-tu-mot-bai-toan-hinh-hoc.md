---
layout: thtt_article
title: "Từ một bài toán hình học"
slug: "02-tu-mot-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thanh Toàn (GV THCS Vũ Vân, Vũ Thư, Thái Bình)"
issue: 417
month: "03"
year: 2012
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/417/02-tu-mot-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Mỗi bài toán đều chứa đựng rất nhiều điều lí thú và bổ ích, với một vài thao tác và suy luận đơn giản sau khi giải xong nó các bạn có thể tìm thấy những điều này. Thiết nghĩ đó là cách học vô cùng hiệu quả. Bài viết này như một minh chứng cho điều đó. Ta cùng bắt đầu từ một bài toán sau.*

---

**Bài toán 1.** *Cho hai đường tròn $(O; R)$ và $(O'; R')$ ($R > R'$) cắt nhau tại hai điểm $A, B$. Một tiếp tuyến chung tiếp xúc với đường tròn $(O)$ tại $C$, với đường tròn $(O')$ tại $D$. Gọi $I$ là giao điểm của $AB$ với $CD$. Chứng minh rằng $I$ là trung điểm của $CD$.*

**Lời giải** *(h. 1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/h1-bai-toan-hinh-hoc.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 và 2">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $\widehat{CAI} = \widehat{BCI} = \dfrac{1}{2}\operatorname{sđ}\overset{\frown}{BC} \Rightarrow \triangle ACI \backsim \triangle CBI$ (g, g) $\Rightarrow CI^2 = AI \cdot BI$.

Tương tự ta có $ID^2 = AI \cdot BI$. Do đó $IC = ID$ hay $I$ là trung điểm $CD$. $\blacksquare$

**Suy luận 1.** Nếu lấy $B'$ đối xứng với $B$ qua điểm $I$ thì $IB = IB'$, mà $IC = ID$ suy ra tứ giác $BCB'D$ là hình bình hành. Do đó ta có bài toán sau.

**Bài toán 2.** *Với giả thiết như Bài toán 1. Gọi $B'$ là điểm đối xứng của $B$ qua điểm $I$. Chứng minh rằng tứ giác $BCB'D$ là hình bình hành.*

**Suy luận 2.** Vì $BCB'D$ là hình bình hành nên $\widehat{CBD} = \widehat{CB'D}$. Mặt khác $\widehat{CAD} = \widehat{BCD} + \widehat{CDB}$, suy ra

$$\widehat{CAD} + \widehat{CB'D} = \widehat{CAD} + \widehat{CBD} = \widehat{BCD} + \widehat{CDB} + \widehat{CBD} = 180^\circ \quad (1)$$

Do đó tứ giác $ACB'D$ nội tiếp $(2)$. Lại có $\triangle CBD = \triangle DB'C$ (c.c.c) nên nếu kí hiệu $(MNP)$ là đường tròn đi qua ba điểm $M, N, P$ thì $(CB'D) = (CBD) = (ACD) = (ACB'D)$ *(cùng bán kính)*. Ta có các bài toán sau đây.

**Bài toán 3.** *Với giả thiết của Bài toán 2. Chứng minh rằng hai đường tròn ngoại tiếp tam giác $ACD$ và tam giác $BCD$ có bán kính bằng nhau.*

**Bài toán 4.** *Với giả thiết của Bài toán 1. Vẽ đường tròn ngoại tiếp tam giác $ACD$ cắt $AB$ tại $B'$. Chứng minh rằng $B$ và $B'$ đối xứng nhau qua điểm $I$.*

**Suy luận 3.** Tương tự Bài toán 2 nếu gọi $C'$ là điểm đối xứng của $B$ qua $CD$ *(h. 2)* thì $CD$ là đường trung trực của $BC'$. Do đó $\triangle CBD = \triangle CC'D$ suy ra $\widehat{CBD} = \widehat{CC'D}$ $(3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/h2-bai-toan-hinh-hoc.svg' | relative_url }}" alt="Hình 2 — Bài toán 5">
  <figcaption>Hình 2</figcaption>
</figure>

Từ $(1)$ và $(3)$ suy ra $\widehat{CAD} + \widehat{CC'D} = 180^\circ$, do đó tứ giác $ACC'D$ nội tiếp. Kết hợp với $(2)$ ta nhận được bài toán sau.

**Bài toán 5.** *Với giả thiết của Bài toán 2. Gọi $C'$ là điểm đối xứng với $B$ qua $CD$. Chứng minh rằng năm điểm $A, C, B', C', D$ cùng thuộc một đường tròn.*

**Suy luận 4.** Từ Bài toán 1, qua $A$ vẽ cát tuyến song song với $CD$ *(h. 3)* cắt các đường tròn $(O)$ và $(O')$ lần lượt tại điểm thứ hai là $P$ và $Q$. Gọi $K$ là giao điểm của $PC$ và $QD$, ta có $\widehat{APC} = \widehat{CBI}$ (cùng bù với $\widehat{ABC}$); $\widehat{AQD} = \widehat{DBI}$ (cùng bù với $\widehat{ABD}$). Suy ra

$$\widehat{CBD} + \widehat{CKD} = \widehat{CBI} + \widehat{DBI} + \widehat{CKD} = \widehat{APC} + \widehat{AQD} + \widehat{CKD} = 180^\circ$$

(tổng ba góc của tam giác $KPQ$), do đó tứ giác $BCKD$ nội tiếp. Từ đó ta có bài toán sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/h3-bai-toan-hinh-hoc.svg' | relative_url }}" alt="Hình 3 — Bài toán 6, 7, 8">
  <figcaption>Hình 3</figcaption>
</figure>

**Bài toán 6.** *Với giả thiết của Bài toán 1. Qua $A$ vẽ cát tuyến song song với $CD$ cắt $(O)$ tại $P$, cắt $(O')$ tại $Q$. Gọi $K$ là giao điểm của $PC$ và $QD$. Chứng minh rằng tứ giác $BCKD$ nội tiếp.*

**Suy luận 5.** Dễ thấy $\widehat{APC} = \widehat{ACI} = \dfrac{1}{2}\operatorname{sđ}\overset{\frown}{AC}$ $(4)$ mà $\widehat{APC} = \widehat{KCD}$ (đồng vị) nên $\widehat{ACD} = \widehat{KCD}$. Tương tự $\widehat{ADC} = \widehat{KDC}$, suy ra $\triangle ACD = \triangle KCD$ (g.c.g) $\Rightarrow CA = CK$ $(5)$, $DA = DK$. Do vậy $CD$ là đường trung trực của $AK$ hay $A, K$ đối xứng với nhau qua $CD$. Từ đó ta có bài toán sau.

**Bài toán 7** *(bản in ghi nhầm là Bài toán 6)*. *Với giả thiết của Bài toán 6, chứng minh rằng hai điểm $A$ và $K$ đối xứng nhau qua $CD$.*

**Suy luận 6.** Ta có $\widehat{PAC} = \widehat{ACD}$ (cặp góc so le trong), kết hợp với $(4)$ ta được tam giác $ACP$ cân tại $C$ nên $CA = CP$ $(6)$. Từ $(5)$ và $(6)$ suy ra $CP = CK$. Tương tự cũng có $DQ = DK$, nên có bài toán sau.

**Bài toán 8.** *Với giả thiết của Bài toán 6, chứng minh rằng $CD$ là đường trung bình của tam giác $KPQ$.*

**Bài toán 9.** *Với giả thiết của Bài toán 6, gọi $M, N$ lần lượt là giao điểm của $DB, CB$ với $PQ$. Chứng minh rằng $A$ là trung điểm của $MN$.*

**Lời giải** *(h. 4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/h4-bai-toan-hinh-hoc.svg' | relative_url }}" alt="Hình 4 — Bài toán 9 và 10">
  <figcaption>Hình 4</figcaption>
</figure>

Vì $CD \parallel PQ$ nên theo hệ quả của định lí Thales ta có

$$\frac{CI}{AN} = \frac{BI}{BA} \quad \text{và} \quad \frac{DI}{AM} = \frac{BI}{BA},$$

suy ra $\dfrac{CI}{AN} = \dfrac{DI}{AM}$ mà $CI = DI$ nên $AM = AN$ (đpcm). $\blacksquare$

**Suy luận 7.** Từ Suy luận 5, ta có $AK \perp CD$ mà $CD \parallel PQ$ ($CD \parallel MN$) suy ra $AK \perp MN$, kết hợp với kết quả Bài toán 9 thu được $AK$ là trung trực của $MN$, ta có thêm bài toán sau.

**Bài toán 10.** *Với giả thiết của Bài toán 9. Chứng minh rằng $AK$ là trung trực của $MN$.*

---

Cứ tiếp tục như vậy ta sẽ tìm thấy rất nhiều bài toán mới từ một bài toán quen thuộc. Cuối cùng mời các bạn cùng thử sức với hai bài tập sau:

**1.** Cho tam giác đều $ABC$ nội tiếp đường tròn tâm $O$. Một đường thẳng $d$ thay đổi luôn đi qua $A$ cắt hai tiếp tuyến tại $B$ và $C$ của đường tròn $(O)$ ở $M$ và $N$. Giả sử $d$ cắt $(O)$ tại điểm thứ hai $E$, $MC$ cắt $BN$ tại $F$. Chứng minh rằng đường thẳng $EF$ luôn đi qua một điểm cố định.

**2.** Từ một điểm $A$ ở bên ngoài đường tròn $(O)$ kẻ các tiếp tuyến $AB, AC$ với $(O)$ ($B, C$ là hai tiếp điểm). Điểm $M$ thuộc cung nhỏ $BC$ ($M$ khác $B$, $M$ khác $C$). Gọi $I, K, H$ lần lượt là hình chiếu của $M$ trên $CB, BA, AC$. Biết $MB$ cắt $IH$ tại $E$; $MC$ cắt $IK$ tại $F$; đường tròn ngoại tiếp các tam giác $MFK$ và $MEH$ cắt nhau tại điểm thứ hai là $N$. Chứng tỏ rằng đường thẳng $MN$ luôn đi qua một điểm cố định khi $M$ di động trên cung nhỏ $BC$.
