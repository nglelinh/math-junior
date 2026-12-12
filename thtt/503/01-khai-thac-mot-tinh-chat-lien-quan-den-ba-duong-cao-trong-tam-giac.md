---
layout: thtt_article
title: "Khai thác một tính chất liên quan đến ba đường cao trong tam giác"
slug: 01-khai-thac-mot-tinh-chat-lien-quan-den-ba-duong-cao-trong-tam-giac
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 503
month: "05"
year: 2019
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/503/01-khai-thac-mot-tinh-chat-lien-quan-den-ba-duong-cao-trong-tam-giac/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-thcs.webp' | relative_url }}" alt="Tiêu đề mục Dành cho Trung học Cơ sở">
</figure>

Có rất nhiều tính chất liên quan đến ba đường cao của tam giác, trong khuôn khổ bài viết này chúng ta sẽ khai thác một trong những tính chất đó thông qua bài toán cơ bản sau đây.

**Bài toán 1.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các cạnh $AB$ và $AC$. Chứng minh rằng $IK$ song song với $EF$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-01-ba-duong-cao-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Tam giác nhọn ABC với các đường cao AD, BE, CF và hình chiếu I, K của D lên AB, AC">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Ta có $HE \perp AC, DK \perp AC \Rightarrow HE \parallel DK$. Theo định lí Thales có

$$\frac{AE}{AK} = \frac{AH}{AD}.$$

Tương tự, $DI \parallel HF \Rightarrow \dfrac{AF}{AI} = \dfrac{AH}{AD}$.

Từ đó suy ra $\dfrac{AE}{AK} = \dfrac{AF}{AI} \Rightarrow EF \parallel IK$ (theo định lí Thales đảo).

**Nhận xét 1.** Nếu gọi $M, N$ lần lượt là giao điểm của $IK$ với $BH$ và $CH$ thì $IM \parallel EF$ nên theo định lí Thales ta có:

$$\frac{BI}{BF} = \frac{BM}{BE} \quad (1)$$

Mặt khác:

$$DI \parallel CF \Rightarrow \frac{BI}{BF} = \frac{BD}{BC}. \quad (2)$$

Từ (1) và (2) có $\dfrac{BD}{BC} = \dfrac{BM}{BE} \Rightarrow MD \parallel CE \Rightarrow MD \perp BE$, tương tự ta cũng chứng minh được $DN \perp CF$. Từ đó ta có bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-02-ba-duong-cao-2.svg' | relative_url }}" alt="Hình vẽ Nhận xét 1 với bốn điểm thẳng hàng I, M, N, K">
<figcaption>Hình vẽ Nhận xét 1 và Bài toán 2.</figcaption>
</figure>

**Bài toán 2.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K, M, N$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các đường thẳng $AB, AC, BE, CF$. Chứng minh rằng bốn điểm $I, M, N, K$ cùng nằm trên một đường thẳng.*

**Nhận xét 2.** Gọi $P = MK \cap DF$, $Q = EF \cap AD$, $L = IK \cap AD$, vì $DIFN$ là hình chữ nhật nên $PF = PD$. Xét $\triangle DQF$ có $PF = PD$ và $PL \parallel QF$ nên $LD = LQ$, từ đó ta có bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-03-ba-duong-cao-3.svg' | relative_url }}" alt="Hình vẽ Nhận xét 2: IK đi qua trung điểm L của DQ">
<figcaption>Hình vẽ Nhận xét 2 và Bài toán 3.</figcaption>
</figure>

**Bài toán 3.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các đường thẳng $AB, AC$ và $Q$ là giao điểm của $EF$ và $AD$. Chứng minh rằng $IK$ đi qua trung điểm của $DQ$.*

**Nhận xét 3.** Gọi $G, U$ lần lượt là giao điểm của $EF$ với $DI$ và $DK$. Xét $\triangle DQU$ có $LQ = LD$ và $LK \parallel QU$ nên ta có $KU = KD$. Xét $\triangle EDU$ có $EK$ vừa là đường cao vừa là đường trung tuyến nên $\triangle EDU$ cân tại $E$, suy ra $ED = EU$. Tương tự $FD = FG$, từ đó ta có bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-04-ba-duong-cao-4.svg' | relative_url }}" alt="Hình vẽ Nhận xét 3: Chu vi tam giác DEF bằng độ dài đoạn thẳng GU">
<figcaption>Hình vẽ Nhận xét 3 và Bài toán 4.</figcaption>
</figure>

**Bài toán 4.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các đường thẳng $AB, AC$; gọi $G, U$ lần lượt là giao điểm của $EF$ với $DI$ và $DK$. Chứng minh rằng chu vi tam giác $DEF$ bằng độ dài đoạn thẳng $GU$.*

**Nhận xét 4.** Qua $D$ kẻ đường thẳng song song với $EF$ cắt các đường thẳng $AB, AC$ và $HC$ lần lượt tại $V, T$ và $S$. Xét tứ giác $DINS$ có $DS \parallel IN$ và $DI \parallel NS$ nên tứ giác $DINS$ là hình bình hành, suy ra $DS = IN$. Tương tự tứ giác $DVIN$ cũng là hình bình hành suy ra $DV = IN$. Do đó $DV = DS$, từ đó ta có bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-05-ba-duong-cao-5.svg' | relative_url }}" alt="Hình vẽ Nhận xét 4 và 5 với các điểm V, T, S và hình thoi DFGV, DEUT">
<figcaption>Hình vẽ Nhận xét 4, 5 và Bài toán 5, 6.</figcaption>
</figure>

**Bài toán 5.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Qua $D$ kẻ đường thẳng $d$ song song với $EF$, $d$ cắt các đường thẳng $AB$ và $HC$ lần lượt tại $V$ và $S$. Chứng minh rằng $DV = DS$.*

**Nhận xét 5.** Xét tứ giác $IGFN$ có $GF \parallel IN$ và $GI \parallel NF$ nên $IGFN$ là hình bình hành $\Rightarrow GF = IN$. Mặt khác $DV = IN$ (theo nhận xét 4), suy ra $GF = DV$. Xét $\triangle FGD$ có $FI$ vừa là đường cao vừa là đường trung tuyến nên $FI$ cũng là đường trung trực, suy ra $VG = VD$, kết hợp với $FD = FG$ suy ra tứ giác $DFGV$ là hình thoi. Tương tự $DEUT$ cũng là hình thoi, từ đó ta có bài toán sau:

**Bài toán 6.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các đường thẳng $AB, AC$. Gọi $G, U$ lần lượt là giao điểm của $EF$ với $DI$ và $DK$. Qua điểm $D$ kẻ đường thẳng $d$ song song với $EF$, $d$ cắt $AB$ và $AC$ lần lượt tại $V$ và $T$. Chứng minh rằng các tứ giác $DFGV$ và $DEUT$ là hình thoi.*

**Nhận xét 6.** Qua $C$ lần lượt kẻ các đường thẳng song song với $EF$ và $DF$, chúng cắt đường thẳng $AB$ lần lượt tại $Z$ và $O$. Gọi $X$ là giao điểm của $DF$ và $CZ$. Vì $EF \parallel IK$ và $CZ \parallel EF$ nên $IK \parallel CZ$, theo hệ quả của định lí Thales ta có:

$$\frac{PI}{XZ} = \frac{PN}{XC} \left(= \frac{FP}{FX}\right).$$

Mà tứ giác $DIFN$ là hình chữ nhật nên $PI = PN$, từ đó suy ra $XZ = XC$. Xét $\triangle CZO$ có $FX \parallel CO$ và $XZ = XC$ nên $FO = FZ$. Từ đó ta có các bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-06-ba-duong-cao-6.svg' | relative_url }}" alt="Hình vẽ Nhận xét 6 và 7 với các điểm Z, O, X">
<figcaption>Hình vẽ Nhận xét 6, 7 và Bài toán 7, 8, 9.</figcaption>
</figure>

**Bài toán 7.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Qua $C$ kẻ đường thẳng song song với $EF$ cắt đường thẳng $AB$ tại $Z$. Chứng minh rằng $FD$ đi qua trung điểm của $CZ$.*

**Bài toán 8.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Qua $C$ lần lượt kẻ các đường thẳng song song với $EF$ và $DF$, chúng cắt đường thẳng $AB$ lần lượt tại $Z$ và $O$. Chứng minh rằng $F$ là trung điểm của $OZ$.*

**Nhận xét 7.** Vì tứ giác $DIFN$ là hình chữ nhật nên $\widehat{PFN} = \widehat{PNF}$. Mà $EF \parallel IK$ nên $\widehat{EFN} = \widehat{PNF}$, do đó $\widehat{PFN} = \widehat{EFN}$, suy ra $FH$ là tia phân giác của góc $\widehat{DFE}$. Tương tự ta có $DH$ và $EH$ lần lượt là tia phân giác của góc $\widehat{EDF}$ và góc $\widehat{DEF}$, từ đó ta có bài toán quen thuộc sau:

**Bài toán 9.** *Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Chứng minh rằng điểm $H$ cách đều ba cạnh của tam giác $DEF$.*

**Nhận xét 8.** Theo nhận xét 2 thì ta có $NK$ đi qua trung điểm của $DF$. Tương tự, nếu gọi $J, Y$ lần lượt là hình chiếu của $F$ trên $AD$ và $AC$ thì $JY$ cũng đi qua trung điểm của $DF$. Như vậy ba đường thẳng $JY, NK$ và $DF$ đồng quy. Từ đó ta có bài toán sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-07-ba-duong-cao-7.svg' | relative_url }}" alt="Hình vẽ Nhận xét 8: Ba đường thẳng NK, JY và DF đồng quy">
<figcaption>Hình vẽ Nhận xét 8 và Bài toán 10.</figcaption>
</figure>

**Bài toán 10.** *Cho tam giác $ABC$ nhọn với hai đường cao $AD$ và $CF$ cắt nhau tại $H$. Gọi $N$ và $K$ theo thứ tự là hình chiếu vuông góc của $D$ trên $CF$ và $AC$; $J$ và $Y$ thứ tự là hình chiếu của $F$ trên $AD$ và $AC$. Chứng minh các đường thẳng $NK, JY$ và $DF$ đồng quy.* (Bài T4/473, Tạp chí TH&TT, tháng 11/2016).

Trên đây là một số kết quả được khai thác từ một tính chất liên quan đến ba đường cao của tam giác, rất mong các bạn tìm thêm được các kết quả khác từ tính chất này.
