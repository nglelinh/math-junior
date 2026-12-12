---
layout: thtt_article
title: "Sử dụng bài toán quen thuộc để giải các bài toán mới"
slug: "02-su-dung-bai-toan-quen-thuoc-de-giai-cac-bai-toan-moi"
section: "Dành cho Trung học cơ sở"
author: "Đinh Xuân Hùng (THCS Gia Hanh, Can Lộc, Hà Tĩnh)"
issue: 439
month: "01"
year: 2014
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/439/02-su-dung-bai-toan-quen-thuoc-de-giai-cac-bai-toan-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong tác phẩm nổi tiếng *"Giải bài toán như thế nào?"*, tác giả Polya cho rằng: *"Ví như dòng sông nào cũng bắt nguồn từ những con suối nhỏ, mỗi bài toán dù khó đến đâu cũng có nguồn gốc từ những bài toán đơn giản, có khi rất quen thuộc đối với chúng ta"*.

Hãy vận dụng quy luật này của dòng sông để học tốt môn Toán, để giải được nhiều bài toán khó. Hãy *"tích lũy"* thật nhiều những *"bài toán nhỏ"*, rèn kĩ năng vận dụng chúng trong việc giải toán.

Bài toán A sau đây là một bài toán như vậy.

**Bài toán A.** *Cho hai đường thẳng $d$ và $d'$ cắt nhau tại $E$. Trên đường thẳng $d$ lấy hai điểm $A$ và $B$, trên đường thẳng $d'$ lấy hai điểm $C$ và $D$ sao cho điểm $E$ cùng hoặc không cùng nằm trên hai đoạn thẳng $AB$ và $CD$. Chứng minh rằng bốn điểm $A, B, C, D$ cùng nằm trên một đường tròn khi và chỉ khi $EA \cdot EB = EC \cdot ED$.*

**Hướng dẫn.** Việc chứng minh bài toán không khó. Ở cả hai chiều thuận và đảo, hãy chứng minh hai tam giác $EAD$, $ECB$ đồng dạng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-02-bai-toan-a.svg' | relative_url }}" alt="Hình minh họa Bài toán A">
  <figcaption>Minh họa hai trường hợp của Bài toán A</figcaption>
</figure>

Khi Bài toán A đã thuộc *"vốn liếng"* của mình, các bạn có nghĩ rằng các bài toán sau là các bài toán khó không?

**Bài toán 1.** *Từ một điểm $M$ nằm ngoài $(O)$, kẻ hai tiếp tuyến $MA, MB$ và cát tuyến $MCD$ không đi qua $O$. Gọi $I$ là trung điểm $CD$; $E, F$ lần lượt là giao điểm của đường thẳng $AB$ với các đường thẳng $OM, OI$; $H$ là giao điểm của đoạn thẳng $OM$ và $(O)$. Chứng minh rằng*

*a) $\widehat{DEC} = 2\widehat{DBC}$, biết rằng $\widehat{CAD} < \widehat{CBD}$.*

*b) $CH$ là tia phân giác của góc $MCK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-02-bai-toan-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

a) Ta có $\triangle MAC \backsim \triangle MDA$ (g.g) vì có $\widehat{AMC}$ chung, $\widehat{MAC} = \widehat{ADC}$. Suy ra $MC \cdot MD = MA^2$. Mặt khác, tam giác $MAO$ vuông tại $A$, có đường cao $AE$ nên $MA^2 = ME \cdot MO$. Suy ra $MC \cdot MD = ME \cdot MO$.

Áp dụng Bài toán A ta có $CEOD$ là tứ giác nội tiếp, suy ra $\widehat{DEC} = \widehat{DOC}$. Do $\widehat{CAD} < \widehat{CBD}$ nên ta lại có $\widehat{DOC} = 2\widehat{DBC}$, suy ra đpcm.

b) Kẻ đường kính $HK$. Ta có $\widehat{HCK} = 90^\circ$ (1).

Tứ giác $CEOD$ là tứ giác nội tiếp, suy ra

$$\widehat{CEH} = \widehat{CDO} = \widehat{DCO} = \widehat{DCK} + \widehat{KCO}.$$

Ta lại có $\widehat{CEH} = \widehat{ECK} + \widehat{CKO} = \widehat{ECK} + \widehat{KCO}$.

Suy ra

$$\widehat{DCK} = \widehat{ECK}. \tag{2}$$

Từ (1) và (2) suy ra đpcm. $\blacksquare$

**Bài toán 2.** *Cho điểm $A$ nằm ngoài đường tròn $(O)$. Từ $A$ kẻ đường thẳng $d$ không đi qua tâm $O$, cắt $(O)$ tại $B$ và $C$ ($B$ nằm giữa $A$ và $C$). Các tiếp tuyến với $(O)$ tại $B$ và $C$ cắt nhau tại $D$. Từ $D$ kẻ $DH$ vuông góc với $AO$ ($H$ nằm trên $AO$) cắt cung nhỏ $BC$ tại $M$. Gọi $E$ là giao điểm của $DO$ và $BC$. Chứng minh rằng $AM$ là tiếp tuyến của $(O)$.*

**Lời giải.** Gọi $N$ là giao điểm thứ hai của $DH$ và $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-02-bai-toan-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Với $DMN$ là cát tuyến của $(O)$ và tam giác $DBO$ vuông tại $B$ có đường cao $BE$, tương tự Bài toán 1a) ta có $DM \cdot DN = DE \cdot DO$ ($= DB^2$). Theo Bài toán A thì $MNOE$ là tứ giác nội tiếp, suy ra $\widehat{MED} = \widehat{MNO} = \widehat{NMO}$. Ta lại có $\widehat{MED} + \widehat{MDE} = \widehat{EMN} = \widehat{NMO} + \widehat{EMO}$, suy ra $\widehat{MDE} = \widehat{EMO}$.

Ta nhận thấy $\triangle AOE \backsim \triangle DOH$ (g.g) nên $\widehat{EAO} = \widehat{MDE} = \widehat{EMO} \Rightarrow$ tứ giác $AMEO$ nội tiếp $\Rightarrow \widehat{AMO} = \widehat{AEO} = 90^\circ \Rightarrow$ đpcm. $\blacksquare$

**Bài toán 3.** *Cho tam giác $ABC$ không cân, ngoại tiếp đường tròn $(O)$. Gọi $M, N, P$ lần lượt là các tiếp điểm của $BC, CA, AB$ với $(O)$; $I$ là giao điểm của $MN$ và $OC$; $K$ là giao điểm của $PI$ và $(O)$. Chứng minh rằng*

*a) Tứ giác $OMCN$ nội tiếp một đường tròn.*

*b) $IP \cdot IK = IM \cdot IN = IO \cdot IC$.*

*c) $CO$ là tia phân giác của góc $PCK$.*

*(Trích đề thi KSCL GV THCS tỉnh Hà Tĩnh 2012–2013)*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-02-bai-toan-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

a) Do $\widehat{OMC} = \widehat{ONC} = 90^\circ$ nên tứ giác $OMCN$ nội tiếp.

b) Ta có hai tứ giác nội tiếp là $MKNP$ và $OMCN$. Áp dụng Bài toán A suy ra đpcm.

c) Do $IO \cdot IC = IP \cdot IK$ theo Bài toán A ta có $CKOP$ là tứ giác nội tiếp, suy ra

$$\widehat{OCK} = \widehat{OPK}; \quad \widehat{OCP} = \widehat{OKP},$$

mà $\widehat{OPK} = \widehat{OKP} \Rightarrow \widehat{OCK} = \widehat{OCP} \Rightarrow$ đpcm. $\blacksquare$

**Bài toán 4.** *Từ một điểm $M$ nằm ngoài đường tròn $(O)$, vẽ hai tiếp tuyến $MA, MB$ và cát tuyến $MCD$ không đi qua $O$. Gọi $E$ là giao điểm của $MO$ và $AB$; $F$ là giao điểm của $CE$ và $(O)$. Chứng minh rằng $AB \parallel DF$.*

**Lời giải.** Kẻ đường kính $DK$, ta có $KF \perp DF$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-02-bai-toan-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

Ta dễ chứng minh được $MC \cdot MD = ME \cdot MO$ nên theo Bài toán A thì $CEOD$ là tứ giác nội tiếp, suy ra $\widehat{DCF} = \widehat{EOK}$. Mà $\widehat{DCF} = \widehat{DKF} \Rightarrow \widehat{DKF} = \widehat{EOK} \Rightarrow OE \parallel KF$ (2).

Theo tính chất của tiếp tuyến, $OM$ vuông góc với $AB$ tại $E$ hay $OE \perp AB$ (3).

Từ (1), (2), (3) suy ra $AB \parallel DF$. $\blacksquare$

Những *"bài toán nhỏ"* như Bài toán A còn rất nhiều. Các bạn hãy tìm tòi và phát huy kĩ năng vận dụng chúng trong việc giải toán nhé. Sau đây cũng là một bài toán như vậy.

**Bài toán B.** *Cho tam giác $ABC$ có góc $A$ nhọn, nội tiếp đường tròn $(O; R)$. Vẽ đường kính $BD$ của $(O; R)$. Chứng minh rằng $BC = BD \cdot \sin A$, từ đó suy ra $BC = 2R\sin A$.*

Đề nghị các bạn áp dụng Bài toán B để giải một số bài tập sau.

1. Cho tam giác $ABC$ nhọn có điểm $M$ di động trên cạnh $BC$. Từ $M$ hạ $MH, MK$ lần lượt vuông góc với $AB, AC$. Tìm vị trí của $M$ trên cạnh $BC$ để $HK$ đạt giá trị nhỏ nhất.
2. Cho tam giác $ABC$ nhọn, nội tiếp đường tròn $(O; R)$. Một điểm $M$ di động trên cung nhỏ $BC$ của $(O; R)$. Hạ $MH, MK$ lần lượt vuông góc với $AB, AC$. Tìm vị trí của $M$ trên cung nhỏ $BC$ để $HK$ đạt giá trị lớn nhất.
3. Cho hình vuông $ABCD$. Vẽ tia $Ax$ cắt cạnh $BC$ tại $H$ và tia $Ay$ cắt cạnh $DC$ tại $K$. Gọi $E$ và $F$ lần lượt là hình chiếu của $B$; $P$ và $Q$ lần lượt là hình chiếu của $D$ trên $Ax$ và $Ay$. Chứng minh rằng $EF = PQ$.
4. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ và có các đường chéo cắt nhau tại $M$. Từ $M$ hạ các đường vuông góc $MA', MB', MC', MD'$ lần lượt đến các cạnh $AB, BC, CD, DA$. Chứng minh rằng $A'B' + C'D' = A'D' + B'C'$. *(Vô địch Toán Canada 1990)*
