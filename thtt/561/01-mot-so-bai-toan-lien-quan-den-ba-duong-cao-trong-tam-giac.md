---
layout: thtt_article
title: "Một số bài toán liên quan đến ba đường cao trong tam giác"
slug: "01-mot-so-bai-toan-lien-quan-den-ba-duong-cao-trong-tam-giac"
section: "Dành cho Trung học Cơ sở"
author: "Trần Việt Anh (Nam Định)"
issue: 561
month: 3
year: 2024
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/561/01-mot-so-bai-toan-lien-quan-den-ba-duong-cao-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong bài viết này chúng tôi xin giới thiệu một số bài toán thú vị có liên quan đến ba đường cao trong tam giác. Hy vọng rằng các cấu hình trong mỗi bài toán đó sẽ giúp ích cho các bạn trong kỳ thi vào lớp 10 THPT sắp tới.

## Bài 1

*Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường tròn ngoại tiếp tam giác $AEF$ cắt $(O)$ tại điểm thứ hai là $S$. Hai đường thẳng $AS$ và $BC$ cắt nhau tại $J$. Gọi $M$ là trung điểm của $BC$.*

a) *Chứng minh ba điểm $J, F, E$ thẳng hàng và tứ giác $DMEF$ nội tiếp.*

b) *Đường tròn ngoại tiếp tam giác $AEF$ cắt $AM$ tại điểm $K$. Chứng minh tứ giác $ASDM$ nội tiếp và $\widehat{JKM} = 90^\circ$.*

c) *Gọi $T$ là trực tâm tam giác $SBC$. Đường thẳng $HT$ cắt các cạnh $AB, AC$ tại $P, Q$. Chứng minh $H$ là trung điểm của $PQ$.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 1: Tam giác ABC nội tiếp (O) với đường cao AD, BE, CF">
</figure>

**a)** Gọi giao điểm của $JF$ với đường tròn ngoại tiếp tam giác $AEF$ là $E'$. Khi đó:
$$\widehat{JAF} = \widehat{JE'S} \Rightarrow \triangle JSE' \sim \triangle JFA \text{ (g.g)} \Rightarrow JS \cdot JA = JF \cdot JE'.$$

Ta có $\widehat{JAB} = \widehat{JCS} \Rightarrow \triangle JAB \sim \triangle JCS \Rightarrow JA \cdot JS = JB \cdot JC$.

Do đó $JF \cdot JE' = JB \cdot JC$. Suy ra:
$$\triangle JFC \sim \triangle JBE' \Rightarrow \widehat{JE'B} = \widehat{JCF}.$$

Do đó tứ giác $BCE'F$ nội tiếp, nên $E'$ là giao điểm của các đường tròn ngoại tiếp tam giác $BFC$ và $AEF$.

Tứ giác $BFEC$ có $\widehat{BFC} = \widehat{BEC} = 90^\circ$ nên tứ giác $BFEC$ nội tiếp. Do đó $E$ là giao điểm của đường tròn ngoại tiếp tam giác $BFC$ và $AEF$.

Khi đó $E \equiv E'$ nên ba điểm $J, F, E$ thẳng hàng.

Ta có $\widehat{BEM} = \widehat{MBE}$ (do tam giác $MBE$ cân tại $M$), mà $\widehat{DAC} = \widehat{MBE} \Rightarrow \widehat{DAC} = \widehat{BEM}$ (1).

Mặt khác: $\widehat{BAD} = \widehat{HEF}$ (2).

Từ (1) và (2) suy ra:
$$\widehat{BAD} + \widehat{DAC} = \widehat{HEF} + \widehat{BEM} \Rightarrow \widehat{BAC} = \widehat{MEF} \Rightarrow \widehat{BDF} = \widehat{MEF} \quad (\text{do } \widehat{BAC} = \widehat{BDF}),$$
nên tứ giác $DMEF$ nội tiếp.

**b)** Từ câu a) ta có $\widehat{JEM} = \widehat{JDF} \Rightarrow \triangle JEM \sim \triangle JDF$. Suy ra $JF \cdot JE = JD \cdot JM$.

Do đó $JD \cdot JM = JS \cdot JA \Rightarrow \triangle JAD \sim \triangle JMS \text{ (g.g)} \Rightarrow \widehat{JDA} = \widehat{JSM} = 90^\circ$, nên tứ giác $ASDM$ nội tiếp.

Tứ giác $AEHF$ có $\widehat{AEH} + \widehat{AFH} = 180^\circ$ nên tứ giác $AEHF$ nội tiếp. Khi đó tứ giác $ASHE$ nội tiếp nên $\widehat{ASH} = 180^\circ - \widehat{AEH} = 90^\circ$, nên $HS \perp JA$, do đó ba điểm $M, H, S$ thẳng hàng.

$\triangle AJM$ có $AH \perp JM, MH \perp JA \Rightarrow JH \perp AM$.

Tứ giác $AEKH$ nội tiếp nên $\widehat{AKH} = \widehat{AEH} = 90^\circ$. Khi đó ba điểm $J, H, K$ thẳng hàng nên $\widehat{JKM} = 90^\circ$.

**c)** Kẻ đường kính $AX$ của đường tròn $(O)$. Khi đó $\widehat{ABX} = 90^\circ \Rightarrow BX \perp BA$. Do đó $BX \parallel CH$. Tương tự $CX \parallel BH$. Do đó tứ giác $BHCX$ là hình bình hành. Vì vậy $M$ là trung điểm của $HX$. Khi đó $MO$ là đường trung bình tam giác $AHX$, nên $AH = 2MO$.

Chứng minh tương tự ta có $ST = 2MO$.

Suy ra $AH = ST$. Mà $AH \parallel ST$ nên tứ giác $AHTS$ là hình bình hành. Do đó $AS \parallel TH$, vì vậy $\widehat{MHT} = 90^\circ$.

Ta có $\widehat{PHD} = \widehat{DMH} = 90^\circ - \widehat{DHM} \Rightarrow \widehat{AHP} = \widehat{CMH}$.

Ta có $\widehat{FAD} = \widehat{FCD} = 90^\circ - \widehat{ABC}$.

$$\triangle AHP \sim \triangle CMH \Rightarrow \frac{HP}{HM} = \frac{AH}{CM} = \frac{2AH}{BC}.$$

Tương tự: $\dfrac{HQ}{HM} = \dfrac{2AH}{BC}$. Do đó $HP = HQ$.

## Bài 2

*Cho tam giác $ABC$ nhọn, không cân nội tiếp đường tròn $(O)$ có các đường cao $AQ, BE, CF$ cắt nhau tại $H$. Đường thẳng $AH$ cắt $(O)$ tại điểm $D$. Hai đường thẳng $OD$ và $BC$ cắt nhau tại điểm $J$.*

a) *Chứng minh $Q$ là trung điểm của đoạn $DH$.*

b) *Tia $HJ$ cắt $(O)$ tại điểm $K$. $AK$ cắt $BC$ tại $P$. Chứng minh $HJ \perp EF$ và $P$ là tâm đường tròn ngoại tiếp tam giác $DHK$ với $P$ là giao điểm của $AK$ và $BC$.*

c) *$BE$ cắt $(O)$ tại điểm thứ hai là $V$. $VQ$ cắt $(O)$ tại điểm thứ hai là $S$. Gọi $R$ là trung điểm của $FQ$. Chứng minh ba điểm $A, R, S$ thẳng hàng.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 2">
</figure>

**a)** Tứ giác $ABQE$ nội tiếp nên $\widehat{HBQ} = \widehat{DAC}$. Lại có $\widehat{DAC} = \widehat{DBC}$, do đó $\widehat{DBQ} = \widehat{HBQ}$.

$\triangle HBD$ có $BQ$ là phân giác đồng thời là đường cao nên $Q$ là trung điểm $HD$.

**b)** Khi đó ta có $JH = JD$ nên $\widehat{JHD} = \widehat{JDH}$.

Mặt khác $OA = OD$ nên $\widehat{OAD} = \widehat{ODA}$. Do đó $\widehat{DHJ} = \widehat{DAO}$, khi đó $HJ \parallel OA$.

Kẻ tiếp tuyến $Ax$ của $(O)$, khi đó $\widehat{xAB} = \widehat{ACB}$. Tứ giác $BFEC$ nội tiếp nên $\widehat{ACB} = \widehat{AFE}$.

Do đó $\widehat{xAB} = \widehat{AFE}$. Suy ra:
$$Ax \parallel EF \Rightarrow OA \perp EF \Rightarrow HJ \perp EF.$$

Qua $A$ kẻ đường thẳng song song với $BC$ cắt lại $(O)$ tại $X$. Ta có:
$$\widehat{ABC} + \widehat{AXC} = 180^\circ \quad \text{và} \quad \widehat{AXC} + \widehat{XCB} = 180^\circ \Rightarrow \widehat{ABC} = \widehat{XCB}.$$

Khi đó tứ giác $ABCX$ là hình thang cân nên $\operatorname{sđ}\widehat{AB} = \operatorname{sđ}\widehat{XC}$.

Trong $(O)$ có:
$$\widehat{APB} = \frac{1}{2}\left(\operatorname{sđ}\widehat{AB} + \operatorname{sđ}\widehat{CK}\right) = \frac{1}{2}\operatorname{sđ}\widehat{XCK} = \widehat{XDK}.$$

Do đó tứ giác $DJPK$ nội tiếp nên $\widehat{PKH} = \widehat{PDJ}$. Vì $BC$ là trung trực của $HD$ nên $PH = PD, JH = JD$.

$\triangle PHJ = \triangle PDJ$ nên $\widehat{PKH} = \widehat{PHK} \Rightarrow PH = PK$. Do đó $PH = PD = PK$. Vì vậy $P$ là tâm đường tròn ngoại tiếp tam giác $DHK$.

**c)** Chứng minh tương tự câu a) ta có $E$ là trung điểm $HV$. Suy ra $QE$ là đường trung bình của tam giác $HDV$ nên $QE \parallel DV \Rightarrow \widehat{HQE} = \widehat{HDV}$.

Tứ giác $BFHQ$ nội tiếp nên $\widehat{HQF} = \widehat{HBA}$. Tứ giác $ABQE$ nội tiếp nên $\widehat{HQE} = \widehat{HBA}$. Do đó $\widehat{FQA} = \widehat{HDV}$.

Tứ giác $BFHQ$ nội tiếp nên $\widehat{BFQ} = \widehat{BHQ} \Rightarrow \widehat{AFQ} = \widehat{DHV}$.

Khi đó $\triangle AFQ \sim \triangle VHD \Rightarrow \dfrac{AF}{FQ} = \dfrac{VH}{HD} \Rightarrow \dfrac{AF}{FR} = \dfrac{VH}{HQ}$ (vì $FR = \dfrac{1}{2}FQ, HQ = \dfrac{1}{2}HD$).

Do đó $\triangle AFR \sim \triangle VHQ \Rightarrow \widehat{BAR} = \widehat{BVS}$. Trong $(O)$ có $\widehat{BAS} = \widehat{BVS}$ nên $\widehat{BAR} = \widehat{BAS}$. Khi đó ba điểm $A, R, S$ thẳng hàng.

## Bài 3

*Cho tam giác $ABC$ nhọn không cân có $AB < AC$ và các đường cao $AD, BE, CF$ cắt nhau tại $H$. Lấy các điểm $P, Q$ lần lượt trên $BE, CF$ sao cho $EFPQ$ là hình bình hành có giao điểm của hai đường chéo là $H$. Đường tròn ngoại tiếp tam giác $DPQ$ cắt $BE, CF$ lần lượt tại $K, L$. Đường thẳng $AD$ cắt $EF$ tại $I$, gọi $M$ là trung điểm của đoạn $AC$.*

a) *Chứng minh $\dfrac{HI}{HD} = \dfrac{FI}{FD}$ và tứ giác $DMEF$ nội tiếp.*

b) *Gọi $G$ là giao điểm của $PQ$ với $AD$; $N$ là giao điểm của $DM$ và $HC$. Chứng minh $KL$ song song với $BC$ và $\triangle PDG \sim \triangle LDN$.*

c) *Chứng minh ba điểm $M, K, L$ thẳng hàng.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 3">
</figure>

**a)** Ta có kết quả quen thuộc: $FH$ là phân giác của $\widehat{IFD}$, từ đó suy ra $\dfrac{HI}{HD} = \dfrac{FI}{FD}$.

Lại có $\widehat{DMC} = 2\widehat{DAC} = \widehat{DFE}$ nên tứ giác $DMEF$ nội tiếp.

**b)** Ta có $\widehat{LKH} = \widehat{LQP} = \widehat{EFH}$. Tứ giác $BFEC$ nội tiếp nên:
$$\widehat{EFH} = \widehat{EBC} \Rightarrow \widehat{LKH} = \widehat{HBC} \Rightarrow KL \parallel BC.$$

Mặt khác $\widehat{IFH} = \widehat{HAE} = \widehat{HDN} \Rightarrow$ tứ giác $FIND$ nội tiếp $\Rightarrow \widehat{FID} = \widehat{FND}$.

Mặt khác $\widehat{FID} = \widehat{IGQ} = \widehat{PGD}$ nên $\widehat{PGD} = \widehat{LND}$. Lại có $\widehat{DPG} = \widehat{DLN}$. Do đó $\triangle PDG \sim \triangle LDN$.

**c)** Ta có $\dfrac{HD}{HG} = \dfrac{HD}{HI} = \dfrac{FD}{FI}$.

$\triangle DFI \sim \triangle CMN \Rightarrow \dfrac{DF}{FI} = \dfrac{CM}{MN} = \dfrac{DM}{MN}$.

Do đó $\dfrac{HD}{HG} = \dfrac{MD}{MN} \Rightarrow \dfrac{DH}{DM} = \dfrac{DG}{DN}$.

Theo câu b) thì $\dfrac{DG}{DN} = \dfrac{DP}{DL}$. Do đó $\dfrac{DH}{DM} = \dfrac{DP}{DL}$.

Kết hợp câu b) ta có $\triangle DPH \sim \triangle DLM \Rightarrow \widehat{DPH} = \widehat{DLM}$. Mà $\widehat{DLK} = \widehat{DPH}$ nên $\widehat{DLK} = \widehat{DLM}$. Suy ra ba điểm $M, K, L$ thẳng hàng.

## Bài 4

*Cho tam giác nhọn $ABC$ với $AB < AC$ nội tiếp đường tròn $(O)$. Gọi $BH$ và $CQ$ là hai đường cao của tam giác $ABC$. Tiếp tuyến tại $B$ và tại $C$ của đường tròn $(O)$ cắt nhau tại $M$. Đoạn thẳng $OM$ cắt $BC$ và cắt đường tròn $(O)$ lần lượt tại $N$ và $D$. Tia $AD$ cắt $BC$ tại $F$; $AM$ cắt $BC$ tại $E$ và cắt đường tròn $(O)$ tại điểm thứ hai là $K$ ($K$ khác $A$).*

a) *Chứng minh rằng $AB \cdot KC = AC \cdot KB$ và $\widehat{ABM} = \widehat{AHN}$.*

b) *Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $AFN$. Chứng minh $\widehat{IOM} + \widehat{ADN} = 180^\circ$.*

c) *Qua $E$ kẻ đường thẳng vuông góc với $BC$ cắt $QH$ tại $G$. Chứng minh ba điểm $A, G, N$ thẳng hàng.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 4">
</figure>

**a)** Trong đường tròn $(O)$ có $\widehat{MBK} = \widehat{BAK}$. Xét $\triangle MBK$ và $\triangle MAB$ có $\widehat{MBK} = \widehat{BAK}$ và chung $\widehat{BMK}$:
$$\Rightarrow \triangle MBK \sim \triangle MAB \Rightarrow \frac{BK}{AB} = \frac{MB}{MA}.$$

Tương tự chứng minh được $\triangle MCK \sim \triangle MAC \Rightarrow \dfrac{CK}{AC} = \dfrac{MC}{MA}$.

Do $MB, MC$ là tiếp tuyến của đường tròn $(O)$ nên $MB = MC$. Do đó:
$$\frac{BK}{AB} = \frac{CK}{AC} \Rightarrow AB \cdot CK = AC \cdot BK.$$

Trong $(O)$ có $\widehat{ACB} = \widehat{ABx}$. Ta cũng có $MB = MC, OB = OC \Rightarrow OM$ là đường trung trực của $BC \Rightarrow N$ là trung điểm của $BC$.

Do $BH$ là đường cao của $\triangle ABC$ nên $\triangle BHC$ vuông tại $H$, mà $N$ là trung điểm của $BC$ nên $NB = NC = NH \Rightarrow \triangle NHC$ cân tại $N \Rightarrow \widehat{NHC} = \widehat{ACB}$. Do đó $\widehat{NHC} = \widehat{ABx}$.

Ta có $\widehat{NHC} + \widehat{AHN} = 180^\circ$, $\widehat{ABx} + \widehat{ABM} = 180^\circ$, mà $\widehat{NHC} = \widehat{ABx} \Rightarrow \widehat{AHN} = \widehat{ABM}$.

**b)** Kẻ tia $MO$ cắt đường tròn $(O)$ tại điểm thứ hai là $S$ khác điểm $D \Rightarrow SN \perp BC \Rightarrow \widehat{FNS} = 90^\circ \Rightarrow N$ thuộc đường tròn đường kính $FS$.

Trong $(O)$ có $\widehat{DAS} = 90^\circ$ hay $\widehat{FAS} = 90^\circ \Rightarrow A$ thuộc đường tròn đường kính $FS$.

Do đó 4 điểm $A, F, N, S$ cùng thuộc đường tròn đường kính $FS$. Suy ra tâm $I$ của đường tròn ngoại tiếp $\triangle AFN$ là trung điểm của $FS$.

Ta có $I$ là trung điểm của $FS$, $O$ là trung điểm của $DS \Rightarrow OI$ là đường trung bình của $\triangle SFD \Rightarrow OI \parallel DF \Rightarrow OI \parallel AD \Rightarrow \widehat{IOM} + \widehat{ADN} = 180^\circ$.

**c)** Gọi $G'$ là giao điểm của $AN$ và $QH$.

Ta chứng minh được $\triangle ABH \sim \triangle BMN \Rightarrow \dfrac{AH}{BN} = \dfrac{AB}{BM}$, mà $NB = NH \Rightarrow \dfrac{AH}{NH} = \dfrac{AB}{BM}$; mặt khác $\widehat{AHN} = \widehat{ABM}$, suy ra $\triangle AHN \sim \triangle ABM$. Do đó $\widehat{NAH} = \widehat{MAB}$ hay $\widehat{G'AH} = \widehat{EAB}$.

Ta chứng minh được $\triangle AQC \sim \triangle AHB \Rightarrow \dfrac{AQ}{AH} = \dfrac{AC}{AB} \Rightarrow \triangle AQH \sim \triangle ACB \Rightarrow \widehat{AHQ} = \widehat{ABC}$ hay $\widehat{AHG'} = \widehat{ABE}$.

Suy ra $\triangle AHG' \sim \triangle ABE \Rightarrow \dfrac{AG'}{AE} = \dfrac{AH}{AB}$. Mà $\dfrac{AH}{AB} = \dfrac{AN}{AM} \Rightarrow \dfrac{AG'}{AE} = \dfrac{AN}{AM} \Rightarrow EG' \parallel MN$.

Ta có $EG \parallel MN$, do đó $E, G, G'$ thẳng hàng. Mà $G, G' \in QH$, suy ra $G'$ và $G$ trùng nhau. Vậy ba điểm $A, G, N$ thẳng hàng.

## Bài 5

*Cho tam giác $ABC$ nhọn có điểm $A$ thay đổi và $B, C$ cố định. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $M, N$ lần lượt là trung điểm của $BF, CE$.*

a) *Chứng minh tứ giác $AMDN$ nội tiếp.*

b) *$AD$ cắt $EF$ tại $T$. Tiếp tuyến tại $D$ của đường tròn ngoại tiếp tam giác $ADC$ cắt $AB$ tại $X$. Tiếp tuyến tại $D$ của đường tròn ngoại tiếp tam giác $ADB$ cắt $AC$ tại $Y$. Chứng minh tứ giác $DXFT$ nội tiếp và $XY$ đi qua trung điểm của đoạn $DT$.*

c) *Về phía ngoài tam giác $ABC$ dựng hai tam giác đồng dạng $APB$ và $AQC$ sao cho $\widehat{APB} = \widehat{AQC} = 90^\circ$. Chứng minh rằng đường tròn ngoại tiếp tam giác $PDQ$ luôn đi qua một điểm cố định khi điểm $A$ thay đổi.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 5">
</figure>

**a)** Tứ giác $ABDE$ nội tiếp do đó $\widehat{EDC} = \widehat{BAC}, \widehat{DEC} = \widehat{ABC}$.

Tứ giác $AFDC$ nội tiếp do đó $\widehat{FDB} = \widehat{BAC}$.

$$\triangle DBF \sim \triangle DEC \text{ (g.g)} \Rightarrow \frac{DB}{DE} = \frac{BF}{EC} = \frac{MB}{NE} \Rightarrow \triangle DBM \sim \triangle DEN \text{ (c.g.c)} \Rightarrow \widehat{BMD} = \widehat{END}.$$

Khi đó tứ giác $AMDN$ nội tiếp.

**b)** Vì $XD$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $ADC$ nên $\widehat{XDA} = \widehat{ACB}$. Tứ giác $BFEC$ nội tiếp do đó $\widehat{AFE} = \widehat{ACB}$.

Vì vậy $\widehat{AFT} = \widehat{ADX}$ nên tứ giác $DXFT$ nội tiếp. Khi đó $\widehat{XTD} = \widehat{XFD}$.

Tương tự câu a) ta có $\widehat{XFD} = \widehat{AFT}$. Do đó $\widehat{XTD} = \widehat{XDT} \Rightarrow XT = XD$. Tương tự $YT = YD$.

Do đó $XY$ là trung trực của $TD$ nên $XY$ đi qua trung điểm của đoạn $DT$.

**c)** Gọi $S$ là trung điểm của $BC$. Lấy $J$ đối xứng với $P$ qua $S \Rightarrow$ tứ giác $BPCJ$ là hình bình hành nên $CJ \parallel BP, CJ = BP$.

Vì $\triangle APB \sim \triangle AQC \Rightarrow \dfrac{AP}{PB} = \dfrac{AQ}{QC} \Rightarrow \dfrac{AQ}{QC} = \dfrac{AP}{CJ}$.

Ta có:
$$\begin{aligned}
\widehat{QCJ} &= 360^\circ - \widehat{ACQ} - \widehat{ACB} - \widehat{BCJ} \\
&= 360^\circ - \widehat{ACQ} - \widehat{ACB} - \widehat{PBC} \\
&= 360^\circ - \widehat{ABC} - \widehat{ACB} - 2\widehat{ACQ} \\
&= 180^\circ - 2\widehat{ACQ} + \widehat{BAC} = \widehat{PAQ}.
\end{aligned}$$

Khi đó $\triangle APQ \sim \triangle CJQ \text{ (c.g.c)} \Rightarrow \dfrac{AQ}{QP} = \dfrac{CQ}{QJ}$ và $\widehat{AQP} = \widehat{CQJ} \Rightarrow \widehat{AQC} = \widehat{PQJ}$.

$$\triangle AQC \sim \triangle PQJ \text{ (c.g.c)} \Rightarrow \widehat{PJQ} = \widehat{ACQ}, \widehat{PQJ} = 90^\circ.$$

Khi đó $\widehat{PSQ} = 2\widehat{PJQ} = 2\widehat{ACQ}$.

Tứ giác $ADBP$ nội tiếp nên $\widehat{ADP} = \widehat{ABP} = \widehat{ACQ}$. Tương tự $\widehat{ADQ} = \widehat{ACQ}$. Vì vậy $\widehat{PDQ} = 2\widehat{ACQ}$.

Khi đó $\widehat{PDQ} = \widehat{PSQ} \Rightarrow$ tứ giác $DPQS$ nội tiếp. Do đó đường tròn ngoại tiếp tam giác $PDQ$ luôn đi qua trung điểm của $BC$ cố định khi điểm $A$ thay đổi.

## Các bài toán luyện thêm

**Bài 1.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường thẳng $OA$ cắt các đường thẳng $BE, CF$ lần lượt tại $P, Q$.*
a) *Chứng minh $\triangle HPQ \sim \triangle ABC$ và $AH$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $HPQ$.*
b) *Tiếp tuyến tại $A$ của $(O)$ cắt đường thẳng $BC$ tại $S$. Chứng minh $\triangle APH \sim \triangle ABS$.*
c) *Gọi $T$ là tâm đường tròn ngoại tiếp tam giác $HPQ$. Gọi $M$ là trung điểm của $BC$. Chứng minh ba điểm $A, T, M$ thẳng hàng.*

**Bài 2.** *Cho tam giác $ABC$ với $AB < AC$ nội tiếp $(O)$ đường kính $AK$. Gọi $H, M$ lần lượt là trực tâm của tam giác $ABC$ và trung điểm $BC$, trung trực của $AH$ cắt $AB, AC$ lần lượt tại $F, E$, đường thẳng qua $O$ vuông góc với $OA$ cắt $AB, AC$ tại $Q, P$. Gọi $I$ là giao điểm của $QE$ và $PF$, $S$ là điểm đối xứng với $Q$ qua $O$, $SI$ cắt $AC$ tại $T$, $AH$ cắt $BC$ tại $D$.*
a) *Chứng minh rằng $AH = 2OM$ và $\widehat{BAD} = \widehat{CAK}$.*
b) *Chứng minh $CH$ song song với $PF$.*
c) *Trung trực $PQ$ cắt $AD$ tại $G$. Chứng minh $\widehat{GOT} = 90^\circ$.*

**Bài 3.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường phân giác trong của $\widehat{BAC}$ cắt $HB, HC, (O)$ lần lượt tại $P, Q, T$ ($T \ne A$). Đường thẳng qua $P$ vuông góc với $BP$ cắt đường thẳng qua $Q$ vuông góc với $CQ$ cắt nhau tại điểm $K$. Gọi $M$ là trung điểm $BC$, $TM$ cắt $(O)$ tại điểm $S$ khác $T$.*
a) *Chứng minh tam giác $PHQ$ cân tại $H$.*
b) *Chứng minh $\dfrac{HQ}{PQ} = \dfrac{SC}{BC}$ và ba điểm $A, K, M$ thẳng hàng.*

**Bài 4.** *Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Lấy điểm $M$ bất kỳ trên cung nhỏ $BC$. Đường thẳng $MC, MB$ cắt $BE, CF$ lần lượt tại $L, K$. Chứng minh đường thẳng $EF$ đi qua trung điểm của đoạn $LK$.*
