---
layout: thtt_article
title: "Tính chất điểm \"đặc biệt\" trong hình vuông và áp dụng"
slug: "tinh-chat-diem-dac-biet-trong-hinh-vuong-va-ap-dung"
section: "Dành cho Trung học Cơ sở"
author: "Trần Thanh Hưng (GV THCS Võ Trứ, Tuy An, Phú Yên)"
issue: 566
month: 8
year: 2024
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/566/tinh-chat-diem-dac-biet-trong-hinh-vuong-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Khi giải toán, có thể chúng ta đã gặp nhiều bài toán "họ hàng" với nhau, tức là giả thiết hay kết luận của những bài toán tương đương nhau. Đôi khi ta giải được bài này nhưng sau đó lại lúng túng với bài kia. Nguyên nhân là ta không thấy được sự tương đương giữa các bài toán ấy. Bài viết này xin chia sẻ cách giải một số bài toán thông qua tính chất của một điểm "đặc biệt". Nó giống như "chìa khóa" để giải quyết khá nhiều bài toán về hình vuông.

## I. ĐỊNH NGHĨA

Cho hình vuông $ABCD$ có $E$ là trung điểm của cạnh $DC$. Xét tam giác vuông $BCE$, gọi $H$ là hình chiếu vuông góc của đỉnh $C$ trên cạnh huyền $BE$. Ta gọi điểm $H$ là điểm "đặc biệt" của hình vuông $ABCD$ ứng với đoạn $BE$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1 — Điểm đặc biệt H ứng với đoạn BE">
  <figcaption>Hình 1</figcaption>
</figure>

Với định nghĩa trên, ứng với mỗi đoạn thẳng nối trung điểm một cạnh với đỉnh không nằm trên cạnh đó của hình vuông thì có một điểm "đặc biệt".

## II. TÍNH CHẤT

*Cho hình vuông $ABCD$ có độ dài cạnh là $a$. Gọi $E, M$ lần lượt là trung điểm của đoạn $CD$ và $BC$; $H$ là điểm đặc biệt ứng với đoạn $BE$; $F$ là trung điểm của $BH$. Tia $CH$ cắt $AD$ tại $G$; tia $DH$ cắt $BC$ tại $K$; tia $AH$ cắt $CD$ tại $I$. Ta có các tính chất sau:*

1) Điểm $F$ là điểm "đặc biệt" ứng với đoạn $AM$.
2) $AH = DF = a$.
3) $\widehat{EFC} = 45^\circ$.
4) $H$ là trọng tâm của tam giác $DFC$.
5) $DH$ vuông góc với $FC$ và $DH$ đi qua trung điểm của $ME$.
6) a) $GD = \dfrac{1}{2}a$; b) $KC = \dfrac{1}{3}a$; c) $IC = \dfrac{1}{4}a$.

**Chứng minh.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2 — Các tính chất của điểm đặc biệt">
  <figcaption>Hình 2</figcaption>
</figure>

1) $\begin{cases} MB = MC \\ FB = FH \end{cases} \Rightarrow MF \parallel HC \Rightarrow MF \perp BF \Rightarrow \widehat{BMF} + \widehat{B_1} = 90^\circ$ (1).

Mặt khác, $\triangle BMA = \triangle ECB$ (c.g.c) $\Rightarrow \widehat{MAB} = \widehat{B_1}$ (2).

Từ (1) và (2) suy ra $\widehat{BMF} + \widehat{MAB} = 90^\circ$ (3). Ta lại có $\widehat{BMA} + \widehat{MAB} = 90^\circ$ (4).

Từ (3) và (4) có $\widehat{BMF} = \widehat{BMA}$ hay $M, F, A$ thẳng hàng. Vậy $F$ là điểm "đặc biệt" ứng với đoạn $AM$.

2) $AM$ vuông góc với $BH$ tại trung điểm của $BH$ nên $AM$ là trung trực của đoạn $BH$, do đó $AH = AB = a$. Chứng minh tương tự ta cũng có $DF = DA = a$.

3) $\widehat{MFE} = \widehat{MCE} = 90^\circ$, suy ra tứ giác $CEFM$ nội tiếp, do đó $\widehat{EFC} = \widehat{EMC} = 45^\circ$.

4) Tam giác $CHF$ vuông cân tại $H$ nên $HC = HF$. Ta lại có:
$$\triangle EHC \sim \triangle ECB \text{ (g.g)} \Rightarrow \frac{HE}{HC} = \frac{CE}{CB} = \frac{1}{2} \Rightarrow \frac{HE}{HF} = \frac{1}{2}.$$
Kết hợp với $EF$ là trung tuyến của tam giác $DFC$ ta có $H$ là trọng tâm của tam giác $DFC$.

5) Vì $DF = DC$, $HF = HC$ nên đường thẳng $DH$ là đường trung trực của đoạn $FC$, do đó $DH$ vuông góc với $FC$.

Gọi $N$ là trung điểm của $ME$ ta có $FN$ là trung tuyến ứng với cạnh huyền của tam giác vuông $MEF$ nên $NF = NC = \dfrac{1}{2}ME$. Do đó $N$ thuộc đường trung trực của đoạn $FC$ hay $DH$ đi qua trung điểm của $ME$.

6) a) Tứ giác $AMCG$ là hình bình hành suy ra $AG = CM = \dfrac{1}{2}a$ (do đó $GD = \dfrac{1}{2}a$).

b) Gọi $L$ là giao điểm của $DK$ và $FC$ ta có:
$$\triangle DLC \sim \triangle DCK \Rightarrow \frac{CK}{CD} = \frac{LC}{LD} \quad (5).$$
Mặt khác, tam giác $HLC$ vuông cân tại $L$, suy ra $LC = LH$ (6). Vì $H$ là trọng tâm của tam giác $DFC$ nên $LH = \dfrac{1}{3}LD$ (7).

Từ (5), (6), (7) suy ra $\dfrac{CK}{CD} = \dfrac{1}{3} \Rightarrow CK = \dfrac{1}{3}CD = \dfrac{1}{3}a$.

c) $\triangle ABH \sim \triangle IEH \Rightarrow \dfrac{EI}{AB} = \dfrac{HE}{HB} = \dfrac{1}{4} \Rightarrow EI = \dfrac{1}{4}AB = \dfrac{1}{4}a$. Mà $EC = \dfrac{1}{2}a$ suy ra $IC = \dfrac{1}{4}a$.

## III. BÀI TẬP ÁP DỤNG

**Bài toán 1.** *Cho tam giác $ABC$ vuông cân tại $A$. $D, E$ lần lượt là trung điểm của $AB$ và $AC$, $F$ là hình chiếu của $E$ trên $CD$. Chứng minh $BA = BF$.*

**Lời giải.**

*Cách 1.* (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 1, Cách 1">
  <figcaption>Hình 3</figcaption>
</figure>

Lấy $A'$ đối xứng với $A$ qua $BC$ ta có $ABA'C$ là hình vuông. Ta thấy $F$ là điểm "đặc biệt" ứng với đoạn $A'E \Rightarrow BF = BA' = BA$ (theo tính chất 2).

*Cách 2.* (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 1, Cách 2">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $G$ là hình chiếu vuông góc của $A$ trên $CD$. Ta có $\triangle AGD = \triangle CFE \Rightarrow GA = FC = GF$ hay $G$ thuộc trung trực đoạn $AF$.

Lại có $GD = EF = \dfrac{1}{2}GA = \dfrac{1}{2}GF \Rightarrow GF = 2GD$ nên $G$ là trọng tâm tam giác $ABF$. Tóm lại: $G$ là trọng tâm tam giác $ABF$ mà $G$ thuộc trung trực đoạn $AF$ nên tam giác $ABF$ cân tại $B$ hay $BA = BF$.

**Bài toán 2.** *Cho hình vuông $ABCD$. Gọi $E, F, H$ lần lượt là trung điểm của $CD, DA, EC$. Gọi $I$ là hình chiếu của $D$ trên $FC$. Chứng minh $IE$ song song với $AH$.*

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 2">
  <figcaption>Hình 5</figcaption>
</figure>

Ta thấy $I$ là điểm "đặc biệt" ứng với cạnh $FC$. Gọi $K$ là trung điểm của $IC$. Theo tính chất 1 thì $K$ là điểm đặc biệt ứng với cạnh $BE$. Ta lại có $HC = \dfrac{1}{2}CE = \dfrac{1}{4}CD$. Kết hợp với tính chất 6c ta có ba điểm $A, K, H$ thẳng hàng. Tam giác $CEI$ có $KH$ là đường trung bình nên $KH \parallel IE \Rightarrow IE \parallel AH$.

**Bài toán 3.** *Cho hình vuông $ABCD$, gọi $E, F, G$ lần lượt là trung điểm của $BC, CD, AD$. Đoạn $AE$ cắt $BD, BF$ lần lượt tại $K, H$; đoạn $CG$ cắt $BD, HD, KF, BF$ lần lượt tại $M, N, P, I$. Chứng minh rằng $IN \cdot PC = PM \cdot IC$.*

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 3">
  <figcaption>Hình 6</figcaption>
</figure>

Ta thấy $I, H$ lần lượt là điểm "đặc biệt" ứng với đoạn $BF$ và $AE$. Theo tính chất 4 thì $I$ là trọng tâm của tam giác $HDC \Rightarrow \dfrac{IN}{IC} = \dfrac{1}{2}$ (1).

Ta có $\begin{cases} IP \parallel HK \\ IH = 2IF \end{cases} \Rightarrow PK = 2PF \Rightarrow P$ là trọng tâm của tam giác $KDC \Rightarrow \dfrac{PM}{PC} = \dfrac{1}{2}$ (2).

Từ (1) và (2) suy ra $\dfrac{IN}{IC} = \dfrac{PM}{PC} \Rightarrow IN \cdot PC = PM \cdot IC$.

**Bài toán 4.** *(Trích đề thi Olympic Toán học trẻ Quốc tế tại Đài Loan năm 2012)*
*Cho hình vuông $ABCD$, $F$ là trung điểm của $AD$ và $E$ là trung điểm của $FD$, các đường thẳng $BE$ và $CF$ cắt nhau tại $G$. Tính tỉ số diện tích của tam giác $EFG$ với diện tích hình vuông $ABCD$.*

**Lời giải.** (h.7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7 — Bài toán 4">
  <figcaption>Hình 7</figcaption>
</figure>

Theo tính chất 6c thì $BE$ đi qua điểm "đặc biệt" ứng với đoạn $CF$ nên $DG \perp FC \Rightarrow \triangle DGF \sim \triangle CDF$ (g.g)
$$\Rightarrow \frac{S_{DGF} }{S_{CDF} } = \left(\frac{DF}{CF}\right)^2 = \left(\frac{\sqrt{5} }{5}\right)^2 = \frac{1}{5} \quad (1).$$
Vì $E$ là trung điểm của $FD$ nên $\dfrac{S_{EFG} }{S_{DGF} } = \dfrac{1}{2}$ (2).

Ta lại có $\dfrac{S_{CDF} }{S_{ABCD} } = \dfrac{1}{4}$ (3).

Từ (1), (2), (3) suy ra $\dfrac{S_{EFG} }{S_{ABCD} } = \dfrac{1}{40}$.

**Bài toán 5.** *Cho hình vuông $ABCD$ có độ dài cạnh là $a$. Gọi $E$ là trung điểm của $CD$; $H$ là hình chiếu của điểm $C$ trên $BE$. Đường thẳng qua $H$ vuông góc với $HD$ cắt cạnh $AB$ tại $F$. Tính độ dài đoạn $AF$ theo $a$.*

**Lời giải.** (h.8)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-8.svg' | relative_url }}" alt="Hình 8 — Bài toán 5">
  <figcaption>Hình 8</figcaption>
</figure>

Ta có $90^\circ - \widehat{FHA} = \widehat{AHD}$ (1), $90^\circ - \widehat{FDA} = \widehat{FDC}$ (2).

Tứ giác $AFHD$ nội tiếp suy ra $\widehat{FHA} = \widehat{FDA}$ (3).

Từ (1), (2), (3) suy ra $\widehat{FDC} = \widehat{AHD}$ (4).

Vì $H$ là điểm "đặc biệt" trên đoạn $BE$ nên theo tính chất 2 ta có $AD = AH \Rightarrow \widehat{ADH} = \widehat{AHD}$ (5).

Từ (4) và (5) $\Rightarrow \widehat{FDC} = \widehat{ADH} \Rightarrow \widehat{ADF} = \widehat{HDC}$.

Gọi $K$ là giao điểm của tia $DH$ và cạnh $BC$ ta có $\triangle ADF = \triangle CDK$ (g.c.g) $\Rightarrow AF = CK$.

Theo tính chất 6b thì $CK = \dfrac{1}{3}a \Rightarrow AF = \dfrac{1}{3}a$.

**Bài toán 6.** *Cho hình vuông $ABCD$ tâm $O$. Gọi $E, F, G$ lần lượt là trung điểm của $BC, CD, EF$. Gọi $I$ là hình chiếu của điểm $C$ lên đường thẳng $BF$; $H$ là giao điểm của $BF$ và $AE$. Lấy điểm $K$ đối xứng với $G$ qua $I$. Chứng minh $OHGK$ là hình bình hành.*

**Lời giải.** (h.9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-9.svg' | relative_url }}" alt="Hình 9 — Bài toán 6">
  <figcaption>Hình 9</figcaption>
</figure>

Ta thấy $I, H$ lần lượt là điểm "đặc biệt" ứng với đoạn $BF$ và $AE$. Theo tính chất 1 thì $H$ là trung điểm của $IB \Rightarrow OH \parallel DI$. Theo tính chất 5 thì $DI$ đi qua $G$. Do đó ta có $OH \parallel KG$ (1).

Mặt khác:
$$BD \parallel FG \Rightarrow \frac{IG}{ID} = \frac{FG}{DB} = \frac{1}{4} \Rightarrow KG = \frac{1}{2}ID \quad (2).$$
Lại có $OH$ là đường trung bình của tam giác $BDI$ nên $OH = \dfrac{1}{2}ID$ (3).

Từ (2) và (3) suy ra $OH = KG$ (4). Từ (1) và (4) suy ra $OHGK$ là hình bình hành.

**Bài toán 7.** *Cho hình chữ nhật $ABCD$ có $AB = 2AD$. Gọi $E$ là hình chiếu của điểm $B$ trên $AC$, $F$ là trung điểm của $BE$. Chứng minh rằng $FD$ vuông góc với $FC$.*

**Lời giải.**

*Cách 1.* (h.10)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-10.svg' | relative_url }}" alt="Hình 10 — Bài toán 7, Cách 1">
  <figcaption>Hình 10</figcaption>
</figure>

Vẽ hình vuông $ABB'A'$ ($A'B'$ khác phía với $AB$ đối với $DC$). Gọi $K$ là trung điểm của $EB'$ ta có:
$$\begin{cases} FK \parallel BB' \\ FK = \dfrac{1}{2}BB' \end{cases} \Rightarrow \begin{cases} FK \parallel DA' \\ FK = DA'. \end{cases}$$
Do đó $DFKA'$ là hình bình hành $\Rightarrow DF \parallel A'K$. Vì $E$ là điểm "đặc biệt" ứng với đoạn $AC$ nên theo tính chất 1 thì $A'E = A'B'$. Tam giác $A'B'E$ cân tại $A'$ có $K$ là trung điểm cạnh đáy $EB'$ do đó $A'K \perp EB'$ dẫn đến $DF \perp EB'$ mà $EB' \parallel FC \Rightarrow DF \perp FC$.

*Cách 2.* (h.11)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-11.svg' | relative_url }}" alt="Hình 11 — Bài toán 7, Cách 2">
  <figcaption>Hình 11</figcaption>
</figure>

Gọi $G$ là giao điểm của $DF$ và $AC$; $H$ là hình chiếu vuông góc của $D$ trên $AC$ thì ta có
$$AH = EC = \frac{1}{2}EB = EF.$$
Đặt $AD = x$, $AB = 2x$. Sử dụng định lý Pythagore ta tính được $AC = \sqrt{5}x$, $EC = EF = AH = \dfrac{\sqrt{5} }{5}x$
$$\Rightarrow \triangle CEF \text{ vuông cân tại } E \text{ và } HE = \frac{3\sqrt{5} }{5}x \quad (1); \qquad HD + EF = \frac{3\sqrt{5} }{5}x \quad (2).$$
Từ $\triangle HGD \sim \triangle EGF \Rightarrow \dfrac{HG}{HD} = \dfrac{EG}{EF} = \dfrac{HG + EG}{HD + EF} = \dfrac{HE}{HD + EF}$ (3).

Từ (1), (2) và (3) suy ra $\dfrac{HG}{HD} = 1 \Rightarrow HG = HD \Rightarrow EG = EF \Rightarrow$ tam giác $GEF$ vuông cân. Kết hợp với tam giác $CEF$ vuông cân, suy ra tam giác $CFG$ vuông cân tại $F$ dẫn đến $FD$ vuông góc với $FC$.

*Cách 3.* (h.12)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-12.svg' | relative_url }}" alt="Hình 12 — Bài toán 7, Cách 3">
  <figcaption>Hình 12</figcaption>
</figure>

Ta có $\triangle EAB \sim \triangle EBC \sim \triangle BAC$ (g.g)
$$\Rightarrow \frac{EC}{EB} = \frac{EB}{EA} = \frac{BC}{BA} = \frac{1}{2} \Rightarrow AE = 2BE = 4CE \Rightarrow AC = 5EC.$$
Gọi $O$ là tâm của hình chữ nhật $ABCD$ ta có $EC = \dfrac{2}{5}OC$ hay $EC = \dfrac{2}{3}OE$ (1).

Gọi $G$ là giao điểm của $AC$ và $DF$ thì $G$ là trọng tâm của tam giác $BDE$ do đó $EG = \dfrac{2}{3}EO$ (2).

Từ (1) và (2) $\Rightarrow EG = EC = EF$ suy ra hai tam giác $FEC$ và $FEG$ vuông cân dẫn đến tam giác $CFG$ cũng vuông cân tại $F$, từ đây ta có $FD$ vuông góc với $FC$.

**Bài toán 8.** *Cho hình vuông $ABCD$, gọi $E, F$ lần lượt là trung điểm của $BC$ và $CD$. Hai đoạn $AE$ và $BF$ cắt nhau tại $H$, gọi $M, G$ lần lượt là trung điểm của $BH$ và $EF$, $K$ là trung điểm của $CM$. Hai đoạn $BF$ và $DG$ cắt nhau tại $I$, $KI$ cắt $DC$ tại $L$. Chứng minh rằng:*
a) $LD = LF$;
b) *Ba đoạn $DG, KL, IG$ là ba cạnh của một tam giác vuông.*

**Lời giải.** (h.13)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-13.svg' | relative_url }}" alt="Hình 13 — Bài toán 8">
  <figcaption>Hình 13</figcaption>
</figure>

a) Lấy điểm $P$ trên $BF$ sao cho $KP \parallel DC \Rightarrow PF = PM = \dfrac{1}{2}FM$.

Ta lại có $IF = \dfrac{1}{4}FM \Rightarrow IP = IF = PH = HM = MB$.

Tam giác $PEF$ có $IG$ là đường trung bình, do đó:
$$\begin{cases} IG \parallel PE & (1) \\ IG = \dfrac{1}{2}PE & (2). \end{cases}$$
Do $KP \parallel FL$, $IP = IF \Rightarrow \triangle PKI = \triangle FLI$ (g.c.g) $\Rightarrow FL = PK = \dfrac{1}{2}FC \Rightarrow LD = LF$.

b) Gọi $N$ là giao điểm của $EP$ và $CD$, ta có:
$$\begin{cases} EN \parallel DG \\ GE = GF \end{cases} \Rightarrow DN = DF \Rightarrow EN = 2DG \quad (3); \qquad \begin{cases} LD = LF \\ ND = FC \end{cases} \Rightarrow LN = LC.$$
Kết hợp với $KM = KC$, suy ra $LK$ là đường trung bình của tam giác $NMC$ do đó $MN = 2KL$ (4).

Ta có tam giác $PEM$ cân tại $E$ suy ra $EM = EP$ (5). Từ (2) và (5) ta có $EM = 2IG$ (6).

Theo tính chất 5 ta có $DG \perp CH$, mà $\begin{cases} NE \parallel DG \\ ME \parallel CH \end{cases}$ do đó tam giác $MEN$ vuông tại $E$ (7).

Từ (3), (4), (6), (7) suy ra ba đoạn $DG, KL, IG$ là ba cạnh của một tam giác vuông.

**Bài toán 9.** *(Bài T2/504 Tạp chí TH&TT)*
*Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N, I$ lần lượt là trung điểm của các đoạn $AB, AC$ và $NC$; $K$ là hình chiếu vuông góc của $N$ trên cạnh $BC$. Chứng minh ba đường thẳng $AK, BI$ và $CM$ đồng quy tại một điểm.*

**Lời giải.** (h.14)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-14.svg' | relative_url }}" alt="Hình 14 — Bài toán 9">
  <figcaption>Hình 14</figcaption>
</figure>

Lấy điểm $D$ đối xứng với $A$ qua $BC$, ta có $ABDC$ là hình vuông và tia $NK$ cắt $DC$ tại trung điểm $P$ của cạnh $DC$ và $K$ là trung điểm của $NP$. Gọi $H$ là giao điểm của $AK$ và $DN$, theo tính chất 5 ta có $H$ là điểm "đặc biệt" trên đoạn $DN \Rightarrow CH \perp DN$ do đó $CM$ đi qua $H$. Theo tính chất 6a ta cũng có $BI$ đi qua $H$. Vậy ba đường thẳng $AK, BI$ và $CM$ đồng quy tại điểm $H$.

**Bài toán 10.** *(Trích đề thi tuyển sinh lớp 10 chuyên tỉnh Phú Yên, năm học 2020 – 2021)*
*Cho hình vuông $ABCD$. Gọi $E, F$ lần lượt là trung điểm của $CD, AD$ và $G$ là giao điểm của $AE$ và $BF$. Gọi $H$ là điểm đối xứng với $F$ qua $G$, $I$ là giao điểm của $BD$ và $EF$. Đường thẳng qua $D$, song song với $BF$ cắt $HI$ tại $K$. Chứng minh rằng $K$ là trực tâm của tam giác $GDE$.*

**Lời giải.** (h.15)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-01-15.svg' | relative_url }}" alt="Hình 15 — Bài toán 10">
  <figcaption>Hình 15</figcaption>
</figure>

Gọi $J$ là giao điểm của $DK$ và $AE$; $M$ là giao điểm của $HI$ và $AE$; $N$ là giao điểm của $DG$ và $EF$.

*Cách 1.* Vì $AE \perp BF$ và $\widehat{EGD} = 45^\circ$ (tính chất 3) nên $GN$ là đường phân giác của tam giác $EFG$, do đó $\dfrac{NF}{NE} = \dfrac{GF}{GE} = \dfrac{1}{3}$, kết hợp với $IE = IF$ suy ra $NF = \dfrac{1}{2}IF$.

Tam giác $FHI$ có $GN$ là đường trung bình nên $GN \parallel HI \Rightarrow GD \parallel HK$ do đó $HGDK$ là hình bình hành $\Rightarrow DK = GH \Rightarrow DK = GF$ dẫn đến $GFDK$ là hình bình hành $\Rightarrow GK \parallel FD \Rightarrow GK \perp ED$. Vậy $K$ là trực tâm của tam giác $GDE$.

*Cách 2.* Vì $G$ là trung điểm của $HF$, $I$ là trung điểm của $EF$ nên $M$ là trọng tâm của tam giác $EHF$ do đó $GM = \dfrac{1}{3}GE$. Ta cũng có:
$$JE = \frac{1}{3}GE \Rightarrow GM = MJ \Rightarrow \triangle HGM = \triangle KJM \text{ (g.c.g)} \Rightarrow JK = GH = \frac{1}{2}HF = \frac{1}{2}DJ \Rightarrow EK \parallel CJ \Rightarrow EK \parallel CI.$$
Theo tính chất 5 ta có $CI \perp GD$, do đó $EK \perp GD$. Vậy $K$ là trực tâm của tam giác $GDE$.

## BÀI TẬP RÈN LUYỆN

**Bài 1.** Cho hình vuông $ABCD$ có độ dài cạnh là $a$. $E, F$ lần lượt là trung điểm của các cạnh $BC, CD$. Gọi $H$ là giao điểm của $BF$ và $AE$. Đường thẳng qua $F$ và song song với $CH$ cắt $BD$ tại $M$. Tính độ dài đoạn $BM$ theo $a$.

**Bài 2.** *(Bài toán 25 chuyên mục Nhiều cách giải cho một bài toán, Tạp chí TH&TT)*
Cho hình vuông $ABCD$ và điểm $M$ trên cạnh $CD$ sao cho $CM = 2DM$. Gọi $E$ là giao điểm của đường thẳng $AM$ và đường thẳng $BD$. $N$ là trung điểm của $BC$. Chứng minh rằng đường thẳng $AM$ vuông góc với đường thẳng $NE$.

**Bài 3.** Cho hình vuông $ABCD$. Gọi $I$ là hình chiếu điểm $C$ trên đường thẳng $BF$; $H$ là trung điểm của $IF$. Đường thẳng $BF$ cắt $AC$ tại $N$. Chứng minh rằng $NH \cdot BF = NF \cdot BI$.

**Bài 4.** *(Bài T2/418 Tạp chí TH&TT)*
Cho tam giác $ABC$ vuông cân tại $A$. Trên mặt phẳng bờ $AB$ có chứa $C$ vẽ tam giác $ABD$ vuông cân tại $B$. Gọi $E$ là trung điểm của đoạn thẳng $BD$. Vẽ $CM$ vuông góc với $AE$ tại $M$. Gọi $N$ là trung điểm của đoạn thẳng $CM$. $K$ là giao điểm của đoạn $BM$ và $DN$. Tính số đo góc $BKD$.

**Bài 5.** *(Trích đề thi tuyển sinh vào lớp 10 THPT chuyên KHTN, ĐHQG Hà Nội)*
Cho hình vuông $ABCD$. Đường tròn $(O)$ nội tiếp hình vuông $ABCD$ tiếp xúc với các cạnh $AB, AD$ lần lượt tại các điểm $E, F$. Gọi giao điểm của $CE$ và $BF$ là $G$.
1) Chứng minh rằng năm điểm $A, F, O, G, E$ cùng nằm trên một đường tròn.
2) Gọi giao điểm $FB$ và đường tròn $(O)$ là $M$ ($M \neq F$). Chứng minh rằng $M$ là trung điểm của đoạn $BG$.
3) Chứng minh rằng trực tâm của tam giác $GAF$ nằm trên đường tròn $(O)$.
