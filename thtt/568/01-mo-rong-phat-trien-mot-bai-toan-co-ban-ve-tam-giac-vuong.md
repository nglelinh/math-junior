---
layout: thtt_article
title: "Mở rộng, phát triển một bài toán cơ bản về tam giác vuông"
slug: "mo-rong-phat-trien-mot-bai-toan-co-ban-ve-tam-giac-vuong"
section: "Dành cho Trung học Cơ sở"
author: "Đào Quốc Chung (Trường THCS Vạn Phong, Diễn Châu, Nghệ An)"
issue: 568
month: 10
year: 2024
magazine_pages: "1–4, 18"
pages: "1–4, 18"
lang: vi
permalink: /thtt/568/mo-rong-phat-trien-mot-bai-toan-co-ban-ve-tam-giac-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong quá trình dạy đối tượng học sinh khá, giỏi chúng tôi muốn cho học sinh thấy được tất cả các bài toán đều có điểm xuất phát của nó. Điều đó giúp học sinh biết được nguồn gốc của các bài toán. Do vậy việc giải bài toán không phải vấn đề vượt quá khả năng của các em. Chính điều này giúp các em tự tin và đam mê toán học hơn. Mỗi bài toán cơ bản có thể có nhiều hướng mở rộng khác nhau, trong bài viết này chúng tôi xin giới thiệu với bạn đọc về cách mở rộng và phát triển một bài toán cơ bản về tam giác vuông.

**Bài toán 1.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $M$ là trung điểm của $BC$. Chứng minh $EF \perp AM$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1">
</figure>

**Lời giải.** Gọi $O$ và $I$ lần lượt là giao điểm của $EF$ với các đường thẳng $AH$ và $AM$.

Dễ dàng chứng minh được $AEHF$ là hình chữ nhật. Suy ra:
$$OA = OF \Rightarrow \triangle AOF \text{ cân tại } O \Rightarrow \widehat{OAF} = \widehat{OFA} \text{ hay } \widehat{HAC} = \widehat{OFA} \quad (1).$$

Mặt khác, tam giác $ABC$ vuông tại $A$, trung tuyến $AM$ ứng với cạnh huyền $BC$ nên $AM = MC \Rightarrow \triangle AMC$ cân tại $M \Rightarrow \widehat{MAC} = \widehat{MCA}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$\widehat{MAC} + \widehat{OFA} = \widehat{HAC} + \widehat{MCA} = 90^\circ$$
(vì tam giác $HAC$ vuông tại $H$).

Suy ra: $\widehat{AIF} = 90^\circ \Rightarrow AM \perp EF$ (đpcm).

Từ $O$ vẽ đường thẳng vuông góc với $FE$ cắt $BC$ tại $N$ thì $AM = 2ON$. Do vậy ta có bài toán sau:

**Bài toán 1.1.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt $BC$ tại $N$. Chứng minh $BC = 4ON$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.1">
</figure>

**Sơ lược giải.** Vẽ đường trung tuyến $AM$ của tam giác $ABC$.

Theo Bài toán 1 ta có $EF \perp AM$, mà $EF \perp ON$ nên $ON \parallel AM$.

Trong tam giác $AHM$ có $OH = OA$, $ON \parallel AM$, suy ra $N$ là trung điểm của $HM \Rightarrow AM = 2ON$.

Mà $BC = 2AM$ nên $BC = 4ON$ (đpcm).

Ngoài cách giải này ta có thể có cách giải khác thông qua đường trung bình của hình thang vuông có bốn đỉnh là $E, F$, trung điểm của các đoạn thẳng $BH$ và $CH$.

Từ $M$ vẽ đường thẳng vuông góc với $BC$ cắt $ON$ tại $K$, khi đó tứ giác $AOKM$ là hình bình hành $\Rightarrow OA = MK$ nên ta có bài toán sau:

**Bài toán 1.2.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$. Chứng minh $FE = 2MK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.2 và 1.3">
</figure>

**Sơ lược giải.** Vẽ đường trung tuyến $AM$ của tam giác $ABC$.

Theo Bài toán 1 ta có $EF \perp AM$, mà $EF \perp OK$ nên $OK \parallel AM$. Ta lại có $AO \parallel MK$ (vì cùng vuông góc với $BC$). Do đó tứ giác $AOKM$ là hình bình hành, suy ra $AO = MK$. Mà $AEHF$ là hình chữ nhật nên $FE = 2AO \Rightarrow FE = 2MK$ (đpcm).

Nếu gọi $N$ là giao điểm của $OK$ với $BC$, khi đó ta có $NH = NM \Rightarrow$ hai tam giác $OHN$ và $KMN$ có diện tích bằng nhau. Dẫn đến tứ giác $AOKM$ có diện tích bằng diện tích tam giác $AHM$. Với ý tưởng đó ta có bài toán sau:

**Bài toán 1.3.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$. Tính diện tích tứ giác $AOKM$, biết $AB = 6\text{ cm}$, $AC = 8\text{ cm}$?*

**Sơ lược giải.** Theo Bài toán 1.2 ta có tứ giác $AOKM$ là hình bình hành $\Rightarrow MK = AO$.

Mà $AO = OH \Rightarrow MK = OH$.

Gọi $N$ là giao điểm của $OK$ và $HM$. Dễ dàng chứng minh được: $NH = NM$
$$\Rightarrow \triangle OHN = \triangle KMN \text{ (c.g.c)} \Rightarrow S_{OHN} = S_{KMN}$$
$$\Rightarrow S_{OHN} + S_{AONM} = S_{KMN} + S_{AONM} \text{ hay } S_{AHM} = S_{AOKM}.$$

Tam giác $ABC$ vuông tại $A$ có $AB = 6\text{ cm}$, $AC = 8\text{ cm}$ nên $BC = 10\text{ cm}$.

Ta lại có: $AB \cdot AC = AH \cdot BC$ ($= 2S_{ABC}$) $\Rightarrow AH = 4{,}8\text{ cm}$. Mà $AM = 5\text{ cm}$ nên theo định lí Pythagore ta có $HM = 1{,}4\text{ cm}$. Suy ra:
$$S_{AHM} = \frac{1}{2}AH \cdot HM = \frac{1}{2} \cdot 4{,}8 \cdot 1{,}4 = 3{,}36\text{ cm}^2.$$

Vậy $S_{AOKM} = 3{,}36\text{ cm}^2$.

Gọi $P$ là giao điểm của $AM$ và $HK$ ta có bài toán sau:

**Bài toán 1.4.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$. Gọi $P$ là giao điểm của $AM$ và $HK$. Tính số đo góc $\widehat{BPC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.4 và 1.8">
</figure>

**Sơ lược giải.** Theo Bài toán 1.2 ta có tứ giác $AOKM$ là hình bình hành, suy ra:
$$MK = AO \Rightarrow AH \parallel MK \text{ và } AH = 2MK.$$

Áp dụng định lí Thales vào tam giác $AHP$, ta có:
$$\frac{AH}{MK} = \frac{AP}{PM} = 2 \Rightarrow AP = 2AM \Rightarrow MA = MP.$$

Trong tam giác $BPC$ có: $MP = MC = MB = \dfrac{1}{2}BC \Rightarrow$ tam giác $BPC$ vuông tại $P$. Do đó $\widehat{BPC} = 90^\circ$.

Vì $FE \perp AM$, $AH \perp BC$ nên nếu gọi $J$ là giao điểm của $FE$ và $BC$ ta có $O$ là trực tâm của tam giác $AJM$. Do đó ta có bài toán sau:

**Bài toán 1.5.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$; $J$ là giao điểm của hai đường thẳng $FE$ và $BC$. Chứng minh $KH \perp AJ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.5 và 1.6">
</figure>

**Sơ lược giải.** Vẽ đường trung tuyến $AM$ của tam giác $ABC$. Theo Bài toán 1 ta có $EF \perp AM$.

Mà bốn điểm $J, E, O, F$ thẳng hàng nên $JO \perp AM$. Trong tam giác $AJM$ có $O$ là giao điểm của hai đường cao xuất phát từ hai đỉnh $M$ và $A \Rightarrow O$ là trực tâm của tam giác $AJM \Rightarrow MO \perp AJ$ $(1)$.

Mặt khác, theo Bài toán 1.2 ta có tứ giác $AOKM$ là hình bình hành nên
$$MK = OA \Rightarrow MK \parallel OH \text{ và } MK = OH \Rightarrow OMKH \text{ là hình bình hành } \Rightarrow OM \parallel HK \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $KH \perp AJ$ (đpcm).

Với cách nghĩ lật ngược vấn đề của Bài toán 1.5 ta có bài toán sau:

**Bài toán 1.6.** *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$; Qua $A$ vẽ đường thẳng vuông góc với $HK$ cắt đường thẳng $BC$ tại $J$. Chứng minh ba điểm $J, E, F$ thẳng hàng.*

**Sơ lược giải.** Vẽ trung tuyến $AM$ của tam giác $ABC$. Theo Bài toán 1 ta có $EF \perp AM$ $(1)$.

Mặt khác, theo Bài toán 1.2 ta có $AOKM$ là hình bình hành nên $MK = OA$. Mà $O$ là trung điểm của $AH$ nên $MK \parallel OH$ và $MK = OH \Rightarrow OMKH$ là hình bình hành $\Rightarrow OM \parallel HK$.

Vì $OM \parallel HK$, $HK \perp AJ \Rightarrow OM \perp AJ$.

Trong tam giác $AJM$ có $O$ là giao điểm của hai đường cao xuất phát từ $A$ và từ $M$ nên $O$ là trực tâm của tam giác $AJM \Rightarrow JO \perp AM$ $(2)$.

Từ $(1)$ và $(2)$ suy ra bốn điểm $J, E, O, F$ thẳng hàng, hay ba điểm $J, E, F$ thẳng hàng.

Giả sử cạnh $BC$ cố định thì $M$ cố định, do vậy ta có bài toán chứng minh một đường thẳng đi qua điểm cố định như sau:

**Bài toán 1.7.** *Cho tam giác $ABC$ vuông tại $A$ ($AB \ne AC$), cạnh $BC$ cố định. Vẽ đường cao $AH$ của tam giác $ABC$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$; $J$ là giao điểm của $EF$ và $BC$. Chứng minh rằng đường thẳng đi qua $O$ và vuông góc với $AJ$ luôn đi qua một điểm cố định khi $A$ di động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-7.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.7">
</figure>

**Sơ lược giải.** Vẽ đường trung tuyến $AM$ của tam giác $ABC$.

Theo Bài toán 1 ta có $EF \perp AM \Rightarrow OJ \perp AM$.

Trong tam giác $AJM$ có $O$ là giao điểm của hai đường cao xuất phát từ $A$ và từ $J$ nên $O$ là trực tâm của tam giác $AJM$, do đó $MO \perp AJ$.

Suy ra điểm $M$ nằm trên đường thẳng đi qua $O$ và vuông góc với $AJ$.

Vì $BC$ cố định, nên trung điểm $M$ của $BC$ cố định. Vậy đường thẳng đi qua $O$ và vuông góc với $AJ$ luôn đi qua điểm $M$ cố định khi $A$ di động.

**Bài toán 1.8.** *Cho tam giác $ABC$ vuông tại $A$ ($AB \ne AC$), cạnh $BC$ cố định. Vẽ đường cao $AH$ của tam giác $ABC$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$. Gọi $P$ là giao điểm của $AM$ và $HK$. Chứng minh khi điểm $A$ di động thì $P$ luôn chạy trên một đường cố định.*

**Sơ lược giải.** Theo Bài toán 1.2 ta có tứ giác $AOKM$ là hình bình hành, suy ra:
$$MK = AO \Rightarrow AH \parallel MK \text{ và } AH = 2MK.$$

Áp dụng định lí Thales vào tam giác $AHP$, ta có:
$$\frac{AH}{MK} = \frac{AP}{PM} = 2 \Rightarrow AP = 2AM \Rightarrow MA = MP.$$

Mà $MA = \dfrac{1}{2}BC \Rightarrow MP = \dfrac{1}{2}BC$.

Vì $BC$ cố định nên $M$ cố định và $BC$ không đổi. Do vậy điểm $P$ chạy trên đường tròn tâm $M$, bán kính bằng $\dfrac{1}{2}BC$.

**Bài toán 1.9.** *Cho tam giác $ABC$ vuông tại $A$ ($AB \ne AC$), cạnh $BC$ cố định. Vẽ đường cao $AH$ của tam giác $ABC$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$. Đường thẳng $FE$ cắt các đường thẳng $BC$ và $AH$ theo thứ tự tại $J$ và $O$. Qua $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$. $HK$ cắt $AJ$ tại $G$. Qua $A$ vẽ đường thẳng vuông góc với $AJ$ cắt đường thẳng $GM$ tại $L$. Chứng minh khi điểm $A$ di động thì $L$ luôn chạy trên một đường cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-01-bt1-9.svg' | relative_url }}" alt="Hình vẽ Bài toán 1.9">
</figure>

**Sơ lược giải.** Gọi $X$ là giao điểm của $OM$ và $AJ$.

Theo Bài toán 1 ta có $EF \perp AM \Rightarrow OJ \perp AM$.

Trong tam giác $AJM$ có $O$ là giao điểm của hai đường cao xuất phát từ $A$ và từ $J$ nên $O$ là trực tâm của tam giác $AJM \Rightarrow MO \perp AJ$ tại $X$.

Dễ dàng chứng minh được $OMKH$ là hình bình hành nên $OM \parallel HK$.

Trong tam giác $AGH$ có $OA = OH$, $OX \parallel GH$ nên $XA = XG$.

Trong tam giác $AGL$ có $XA = XG$, $AL \parallel XM$ (cùng vuông góc với $AJ$) nên $MG = ML$.

Mà tam giác $AGL$ vuông tại $A$ nên $ML = MA$. Mà $MA = \dfrac{1}{2}BC$ suy ra $ML = \dfrac{1}{2}BC$.

Vì $BC$ cố định nên $M$ cố định và $BC$ không đổi. Do vậy điểm $L$ chạy trên đường tròn tâm $M$, bán kính bằng $\dfrac{1}{2}BC$.

## Bài tập

**1.** Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$; $M$ là trung điểm của $BC$. Qua $A$ vẽ đường thẳng vuông góc với $OM$ cắt $BC$ tại $J$.
a) Chứng minh ba điểm $E, F, J$ thẳng hàng.
b) Gọi $I$ là giao điểm của $FE$ và $AM$. Chứng minh $OA^2 = JH \cdot HM - JO \cdot OI$.

**2.** Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, AC$; $O$ là giao điểm của $AH$ và $FE$; $M$ là trung điểm của $BC$. Qua $A$ vẽ đường thẳng vuông góc với $OM$ cắt $BC$ tại $J$. Từ $O$ vẽ đường thẳng vuông góc với $FE$ cắt đường trung trực của cạnh $BC$ tại $K$; gọi $P$ là giao điểm của $HK$ và $AM$; $Q$ là giao điểm của $FE$ và $HK$. Chứng minh $AQ \perp PJ$.
