---
layout: thtt_article
title: "Chứng minh hai đường thẳng vuông góc"
slug: "01-chung-minh-hai-duong-thang-vuong-goc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 553
month: 7
year: 2023
magazine_pages: "1–3, 26"
pages: "1–3, 26"
lang: vi
permalink: /thtt/553/01-chung-minh-hai-duong-thang-vuong-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Có nhiều dấu hiệu nhận biết hai đường thẳng vuông góc, trong khuôn khổ bài viết này tác giả xin phép nêu ứng dụng của hai định lí cơ bản trong sách giáo khoa môn Toán lớp 8 vào việc chứng minh hai đường thẳng vuông góc như sau:

1. Trong tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.
2. Nếu một tam giác có đường trung tuyến ứng với một cạnh bằng nửa cạnh ấy thì tam giác đó là tam giác vuông.

**Bài 1.** *Cho hình vuông $ABCD$, lấy $E, F$ lần lượt thuộc các cạnh $AD, AB$ sao cho $AE = AF$. Gọi $H$ là hình chiếu vuông góc của điểm $A$ trên đường thẳng $BE$. Chứng minh $\widehat{CHF} = 90^\circ$.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1: Hình vuông ABCD với điểm H trên BE">
  <figcaption>Hình 1</figcaption>
</figure>

Kéo dài $AH$ cắt $CD$ tại $M$, ta có $\triangle BAE = \triangle ADM$ (g.c.g) $\Rightarrow DM = AE = AF \Rightarrow CM = BF$ nên $BFMC$ là hình chữ nhật. Gọi $I$ là giao điểm của $CF$ và $BM \Rightarrow IF = IC = IM = IB$.

Xét $\triangle MHB$ vuông tại $H$ có $HI$ là đường trung tuyến ứng với cạnh huyền $BM$ suy ra $HI = \dfrac{BM}{2} = \dfrac{FC}{2} \Rightarrow \triangle FHC$ vuông tại $H \Rightarrow \widehat{CHF} = 90^\circ$.

**Bài 2.** *Cho hình chữ nhật $ABCD$ ($AB > AD$) có $O$ là giao điểm hai đường chéo. Đường thẳng qua $O$ và vuông góc với $BD$ cắt $CD, AD, AB$ lần lượt tại $E, F, G$. Đường thẳng qua $F$ song song với $AC$ cắt $BC$ tại $H$. Chứng minh $\widehat{FHE} = 90^\circ$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2: Hình chữ nhật ABCD với đường thẳng qua O vuông góc BD">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $AF \parallel HC$ và $AC \parallel FH$ nên tứ giác $ACHF$ là hình bình hành $\Rightarrow AF = HC \Rightarrow \triangle BAF = \triangle DCH$ (c.g.c) $\Rightarrow \widehat{DHC} = \widehat{BFA}$. Mà $\widehat{DHC} = \widehat{HDF}$ (so le trong) nên $\widehat{HDF} = \widehat{BFA}$. Do đó tứ giác $BHDF$ là hình thang cân.

Gọi $M$ là trung điểm của $EF$, vì $MO$ vừa là đường cao vừa là đường trung tuyến của $\triangle MDB$ nên $MB = MD$. Tam giác $DEF$ có $DM$ là đường trung tuyến ứng với cạnh huyền $EF \Rightarrow MD = \dfrac{EF}{2} \Rightarrow MD = MF \Rightarrow M$ thuộc đường trung trực của $FD$ nên $M$ cũng thuộc đường trung trực của $BH$ (do $BHDF$ là hình thang cân) $\Rightarrow MH = MB \Rightarrow MH = MD = \dfrac{EF}{2} \Rightarrow \triangle HEF$ vuông tại $H \Rightarrow \widehat{FHE} = 90^\circ$.

**Bài 3.** *Cho hình chữ nhật $ABCD$, lấy $M$ và $N$ trên $CD$ sao cho $DM = CN$. Đường thẳng qua $M$ vuông góc với $AM$ cắt $BC$ tại $K$. Chứng minh $AN \perp NK$.*

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3: Hình chữ nhật ABCD với M, N trên CD và MK vuông góc AM">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $\triangle DMA = \triangle CNB$ (c.g.c) $\Rightarrow \widehat{DAM} = \widehat{CBN} \Rightarrow \widehat{MAB} = \widehat{NBA}$ nên tứ giác $ABNM$ là hình thang cân. Gọi $I$ là trung điểm của $AK$, ta có $IB = \dfrac{AK}{2} \Rightarrow IA = IB$ nên $I$ nằm trên đường trung trực $AB$, cạnh đáy của hình thang cân $ABNM$ nên $I$ thuộc đường trung trực $MN$, suy ra $IM = IN$.

Mặt khác, tam giác $MAK$ vuông tại $M$ có $MI$ là đường trung tuyến ứng với cạnh huyền nên $MI = \dfrac{AK}{2}$. Từ đó suy ra $IN = \dfrac{AK}{2}$ nên tam giác $ANK$ vuông tại $N \Rightarrow AN \perp NK$.

**Bài 4.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AD, DC$. Gọi $E$ là trung điểm của $DN$ và $I$ là giao điểm của $AN$ và $BE$. Chứng minh $MI \perp BE$.*

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4: Hình vuông ABCD với M, N, E và giao điểm I">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có $\triangle ABM = \triangle DAN$ (c.g.c) suy ra $AN \perp BM$. Mà $ME \parallel AN$ nên $ME \perp MB$. Kéo dài $EM$ cắt $AB$ tại $F$. Ta có $\triangle AMF = \triangle DME$ (g.c.g) $\Rightarrow ME = MF$.

Xét $\triangle BEF$ có $BM$ vừa là đường cao vừa là đường trung tuyến nên $\triangle BEF$ cân tại $B$, suy ra $BM$ là đường phân giác của $\triangle BEF$.

Gọi $K$ là trung điểm của $BM \Rightarrow AK = \dfrac{BM}{2}$ (1).

Vì $AI \parallel ME$ và $BM \perp ME$ nên $BM \perp AI$. Xét $\triangle BAI$ có $BM$ vừa là đường cao vừa là đường phân giác nên $\triangle BAI$ cân tại $B$, suy ra $BM$ là đường trung trực của $\triangle BAI \Rightarrow KI = AK$ (2).

Từ (1) và (2) suy ra $IK = \dfrac{BM}{2}$ nên tam giác $MIB$ vuông tại $I \Rightarrow MI \perp BE$.

**Bài 5.** *Cho hình vuông $ABCD$. Lấy $E, F$ lần lượt trên cạnh $AD$ và tia đối của tia $CD$ sao cho $AE = CF$. Gọi $M$ là giao điểm của $AC$ và $EF$. Chứng minh $BM \perp EF$.*

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5: Hình vuông ABCD với E trên AD, F trên tia đối tia CD">
  <figcaption>Hình 5</figcaption>
</figure>

Ta có $\triangle ABE = \triangle CBF$ (c.g.c) suy ra $BE = BF$ và $\widehat{ABE} = \widehat{CBF} \Rightarrow BE \perp BF$. Gọi $M'$ là trung điểm của $EF$. Các tam giác vuông $DEF$ và $BEF$ có $DM'$ và $BM'$ lần lượt là các đường trung tuyến ứng với cạnh huyền $EF \Rightarrow DM' = BM' = \dfrac{EF}{2}$ nên $M'$ thuộc đường trung trực của $BD \Rightarrow M' \in AC \Rightarrow M \equiv M'$ nên $BM \perp EF$ (do tam giác $BEF$ vuông cân tại $B$).

**Bài 6.** *Cho hình vuông $ABCD$. Lấy hai điểm $M, N$ bất kì lần lượt trên các cạnh $BC, CD$ sao cho $\widehat{MAN} = 45^\circ$.*
- a) *Chứng minh $MN = BM + DN$.*
- b) *Hạ $AH$ vuông góc với $MN$ tại $H$. $BD$ cắt $AM, AN$ lần lượt tại $P, Q$. Chứng minh $AH, MQ, PN$ đồng quy.*

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6: Hình vuông ABCD với góc MAN bằng 45 độ">
  <figcaption>Hình 6</figcaption>
</figure>

a) Lấy điểm $I$ trên tia đối của tia $DC$ sao cho $DI = BM \Rightarrow \triangle ABM = \triangle ADI$ (c.g.c) $\Rightarrow AI = AM$ và $\widehat{DAI} = \widehat{BAM}$. Mặt khác $\widehat{DAN} + \widehat{BAM} = 90^\circ - \widehat{MAN} = 90^\circ - 45^\circ = 45^\circ$, từ đó suy ra $\widehat{DAN} + \widehat{DAI} = \widehat{BAM} + \widehat{DAN} = 45^\circ$.

Xét $\triangle IAN$ và $\triangle MAN$ có $AI = AM$; $\widehat{IAN} = \widehat{MAN} = 45^\circ$ và cạnh $AN$ chung $\Rightarrow \triangle IAN = \triangle MAN$ (c.g.c) $\Rightarrow MN = NI = ND + DI = ND + BM$ (do $DI = BM$).

b) Vì $AI = AM$ và $\widehat{IAN} + \widehat{MAN} = 45^\circ + 45^\circ = 90^\circ$ nên $\triangle AMI$ vuông cân tại $A$.

Gọi $Q'$ là giao điểm của $AN$ và $IM$, vì tam giác $AIM$ vuông cân tại $A$ có $AN$ là đường phân giác nên $AN$ cũng là đường trung tuyến $\Rightarrow IQ' = MQ'$. Xét tam giác $AMI$ vuông cân tại $A$ có $AQ'$ là đường trung tuyến ứng với cạnh huyền $IM$ nên $AQ' = \dfrac{IM}{2}$. Mà $CQ'$ là đường trung tuyến ứng với cạnh huyền $IM$ của tam giác vuông $CIM$ nên $CQ' = \dfrac{IM}{2}$.

Do đó $AQ' = CQ'$, nên $Q'$ thuộc đường trung trực của $AC \Rightarrow Q' \in BD \Rightarrow Q' \equiv Q \Rightarrow MQ \perp AN$.

Tương tự $NP \perp AM$. Vậy $AH, MQ, PN$ lần lượt là các đường cao của tam giác $AMN$ nên chúng đồng quy.

**Bài 7.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $BC$ và $CD$. Gọi $I$ là giao điểm của $AC$ và $MN$, $F$ là trung điểm của $AI$. Kẻ $IK$ vuông góc với $NF$ tại $K$. Chứng minh $\widehat{AKM} = 90^\circ$.*

**Lời giải.**

*Cách 1* (h.7):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7: Cách 1 bài 7 — Hình vuông ABCD với điểm K trên NF">
  <figcaption>Hình 7</figcaption>
</figure>

Vì $M, N$ lần lượt là trung điểm của $BC$ và $CD$ nên $AC$ vuông góc với $MN$ tại $I$.

Gọi $E$ là trung điểm của $AM$, $P$ là điểm đối xứng với $F$ qua điểm $E$. Ta có $EF$ là đường trung bình của tam giác $AMI$ nên $FP = MI$ và $FP \parallel MI$. Do đó tứ giác $FPIN$ là hình bình hành $\Rightarrow NF \parallel PI$. Gọi $J$ là trung điểm của $KI$, ta có $EJ$ là đường trung bình của hình thang $PFKI \Rightarrow EJ \parallel FK \Rightarrow EJ \perp KI$. Tam giác $EKI$ có $EJ$ vừa là đường cao vừa là đường trung tuyến nên tam giác $EKI$ cân tại $E \Rightarrow EK = EI$. Mà $EI$ là đường trung tuyến ứng với cạnh huyền $AM$ của tam giác vuông $IAM$ nên $EI = \dfrac{AM}{2} \Rightarrow EK = \dfrac{AM}{2} \Rightarrow \triangle KAM$ vuông tại $K \Rightarrow \widehat{AKM} = 90^\circ$.

*Cách 2* (h.8):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-01-8.svg' | relative_url }}" alt="Hình 8: Cách 2 bài 7 — Tam giác đồng dạng AFN và KIM">
  <figcaption>Hình 8</figcaption>
</figure>

Vì $M, N$ lần lượt là trung điểm của $BC$ và $CD$ nên $AC$ vuông góc với $MN$ tại $I$.

Ta có $AF^2 = FI^2 = FK \cdot FN \Rightarrow \dfrac{AF}{FK} = \dfrac{FN}{AF} \Rightarrow \triangle AFN \sim \triangle KFA$ (c.g.c) $\Rightarrow \widehat{FAN} = \widehat{FKA}$ (1).

Mặt khác: $\dfrac{IK}{IM} = \dfrac{IK}{IN} = \dfrac{FI}{FN} = \dfrac{FA}{FN} \Rightarrow \triangle KIM \sim \triangle AFN$ (c.g.c) (do $\widehat{NFI} = \widehat{NIK} \Rightarrow \widehat{AFN} = \widehat{KIM}$) $\Rightarrow \widehat{IKM} = \widehat{FAN}$ (2).

Từ (1) và (2) suy ra $\widehat{IKM} = \widehat{FKA} \Rightarrow \widehat{AKM} = 90^\circ$.
