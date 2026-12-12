---
layout: thtt_article
title: "Quan hệ giữa các đường cao trong tam giác và đường tròn"
slug: "01-quan-he-giua-cac-duong-cao-trong-tam-giac-va-duong-tron"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 530
month: 8
year: 2021
magazine_pages: "1–10, 45"
pages: "1–10, 45"
lang: vi
permalink: /thtt/530/01-quan-he-giua-cac-duong-cao-trong-tam-giac-va-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-thcs.webp' | relative_url }}" alt="Biểu trưng mục Dành cho Trung học Cơ sở">
</figure>

Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$. Các đường cao $AK, BD, CE$ của tam giác cắt nhau tại $H$. Khi đó sẽ có $6$ tứ giác nội tiếp $ADHE, ABKD, ACKE, BCDE, BEHK, CDHK$.

Phát hiện thêm các tứ giác nội tiếp khác để giải các bài toán:
- Chứng minh hai đường thẳng vuông góc.
- Chứng minh ba điểm thẳng hàng, các đường thẳng đồng quy.
- Chứng minh các hệ thức, tính độ dài các cạnh và góc.

## I. Các bài toán chứng minh hai đường thẳng vuông góc

### Bài 1.1

Cho $\triangle ABC$ nhọn ($AB < AC$) có các đường cao $AK, BD, CE$ cắt nhau tại $H$, gọi $N$ là giao điểm của $DE$ và $BC$, $M$ là trung điểm của $BC$. Chứng minh rằng: $NH \perp AM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ Bài 1.1: Chứng minh NH vuông góc AM">
  <figcaption>Hình vẽ Bài 1.1 (Cách 1)</figcaption>
</figure>

**Cách 1.** Gọi $(O)$ là đường tròn ngoại tiếp $\triangle ABC$, $X$ là giao điểm thứ hai của $AN$ với $(O)$. Chứng minh rằng:
a) Năm điểm $A, D, E, H, X$ cùng nằm trên một đường tròn.
b) $NH \perp AM$.

**Lời giải.**

a) Do $A, B, C, X$ thuộc đường tròn $(O)$, suy ra $NX \cdot NA = NB \cdot NC$. Có bốn điểm $B, C, D, E$ cùng nằm trên đường tròn đường kính $BC$. Suy ra $NE \cdot ND = NB \cdot NC$. Do đó $NX \cdot NA = NE \cdot ND$. Suy ra bốn điểm $A, D, E, X$ cùng nằm trên một đường tròn. Lại có $A, D, E, H$ cùng nằm trên một đường tròn đường kính $AH$. Do đó $5$ điểm $A, D, E, H, X$ cùng nằm trên đường tròn đường kính $AH$.

b) Ta có $X$ thuộc đường tròn đường kính $AH$, nên $\widehat{AXH} = 90^\circ \Rightarrow HX \perp AN$. Gọi $XH$ cắt $(O)$ tại điểm thứ hai $F$ thì $\widehat{AXF} = 90^\circ$, nên $AF$ là đường kính của đường tròn $(O)$.

Suy ra $FC \perp AC$ mà $BH \perp AC$ suy ra $FC \parallel BH$. Chứng minh tương tự $FB \parallel CH$. Do đó tứ giác $BHCF$ là hình bình hành, mà $M$ là trung điểm $BC$. Suy ra $X, H, M, F$ thẳng hàng.

Xét $\triangle AMN$ có $AK, MX$ là các đường cao cắt nhau tại $H$, nên $H$ là trực tâm của $\triangle AMN$. Suy ra $NH \perp AM$.

**Cách 2.** Gọi $(J)$ và $(I)$ lần lượt là đường tròn ngoại tiếp $\triangle ADE$ và $\triangle DKN$. Chứng minh rằng:
a) $MD$ là tiếp tuyến chung của $(J)$ và $(I)$.
b) $NH \perp AM$.

**Lời giải.**

a) Có $\triangle BCD$ vuông tại $D$, trung tuyến $DM$. Suy ra $MD = MB$. Do đó $\triangle MBD$ cân tại $M$
$$\Rightarrow \widehat{BDM} = \widehat{DBM} = \widehat{CAH} \quad (\text{cùng phụ với } \widehat{ACB})$$
$\Rightarrow MD$ là tiếp tuyến của đường tròn $(J)$.

Ta có $\widehat{MDC} = \widehat{MCD}$;
$$\widehat{MDK} = \widehat{KDC} - \widehat{MDC} = \widehat{ABC} - \widehat{MDC} \quad (1)$$
$$\widehat{BND} = \widehat{ABC} - \widehat{BEN} = \widehat{ABC} - \widehat{MCD} \quad (2)$$

Từ $(1)$ và $(2) \Rightarrow \widehat{MDK} = \widehat{BND}$. Suy ra $MD$ là tiếp tuyến của đường tròn $(I)$. Do đó $MD$ là tiếp tuyến chung của $(J)$ và $(I)$.

b) Gọi $L$ là giao điểm thứ hai của $AM$ với $(J)$. Từ $MD$ là tiếp tuyến của $(J)$ và $(I)$, ta có:
$$MD^2 = ML \cdot MA = MK \cdot MN \Rightarrow \text{tứ giác } ALKN \text{ nội tiếp} \Rightarrow \widehat{ALN} = \widehat{AKN} = 90^\circ \text{ hay } NL \perp AM.$$
Mà $AH$ là đường kính của $(J)$, nên $HL \perp AM$. Do đó $N, H, L$ thẳng hàng. Suy ra $NH \perp AM$.

**Cách 3.** Chứng minh rằng:
a) $NE \cdot ND = NK \cdot NM$;
b) $NH \perp AM$.

**Lời giải.**

a) Ta có:
$$\widehat{EDM} = 180^\circ - \widehat{ADE} - \widehat{CDM} = 180^\circ - \widehat{ABC} - \widehat{ACB} = \widehat{BAC}.$$
Mà $\widehat{BAC} = \widehat{BKE}$, do đó $\widehat{EDM} = \widehat{BKE}$. Suy ra tứ giác $KEDM$ nội tiếp (đường tròn Euler). Khi đó ta có $NE \cdot ND = NK \cdot NM \quad (1)$.

b) Gọi $J, I$ lần lượt là tâm đường tròn đường kính $AH$ và $HM$. Gọi $S_1$ là giao điểm thứ hai của $NH$ với đường tròn tâm $(J)$. Khi đó $NH \cdot NS_1 = NE \cdot ND \quad (2)$. Gọi $S_2$ là giao điểm thứ hai của $NH$ với đường tròn tâm $(I)$. Khi đó $NH \cdot NS_2 = NK \cdot NM \quad (3)$.

Từ $(1), (2)$ và $(3)$ suy ra $NH \cdot NS_1 = NH \cdot NS_2 \Leftrightarrow NS_1 = NS_2$. Vậy $S_1$ trùng $S_2$ (đặt là $S$). Mà $HS \perp IJ$, $IJ \parallel AM \Rightarrow HS \perp AM$ hay $NH \perp AM$.

### Bài 1.2

Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$ ($AB < AC$). Các đường cao $AD, BE, CF$ đồng quy tại $H$. Gọi $I$ là trung điểm $AH$, gọi $K$ là giao điểm của $EF$ và $AH$. Từ $K$ vẽ đường thẳng vuông góc với $AD$ cắt đường tròn ngoại tiếp $\triangle AEF$ tại $X$.
a) Chứng minh $DX$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle AEF$.
b) Chứng minh $K$ là trực tâm của tam giác $IBC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ Bài 1.2">
  <figcaption>Hình vẽ Bài 1.2</figcaption>
</figure>

**Lời giải.**

a) Ta có tứ giác $AEHF$ nội tiếp đường tròn tâm $I$. Từ các tứ giác $ACDF, CDHE$ nội tiếp ta chứng minh được $\widehat{IDF} = \widehat{IDE} = \widehat{ECF}$. Ta có:
$$\widehat{ECF} + \widehat{EAF} = 90^\circ \Rightarrow 2\widehat{ECF} + 2\widehat{EAF} = 180^\circ \Rightarrow \widehat{EDF} + \widehat{EIF} = 180^\circ.$$
Suy ra tứ giác $IEDF$ nội tiếp. Do đó $KE \cdot KF = KI \cdot KD = KH \cdot KA$.

Lại có:
$$KH \cdot KA = (IH - IK)(IA + IK) = IH^2 - IK^2 = IX^2 - IK^2 = KX^2.$$
Suy ra $KX^2 = KI \cdot KD$. Do đó $\triangle DXI$ vuông tại $X$. Nên $DX$ là tiếp tuyến của đường tròn $(I)$.

b) Ta có $DX^2 = DK \cdot DI = DH \cdot DA$. Vì $\triangle DBA \backsim \triangle DHC$ (g.g) nên
$$DH \cdot DA = DB \cdot DC \Rightarrow DK \cdot DI = DB \cdot DC \Leftrightarrow \frac{DK}{DC} = \frac{DB}{DI}.$$
Suy ra $\triangle DBK \backsim \triangle DIC$ (c.g.c). Do đó $\widehat{DBK} = \widehat{DIC}$, suy ra $BK \perp CI$. Xét $\triangle IBC$ có $ID, BK$ là các đường cao. Suy ra $K$ là trực tâm $\triangle IBC$.

### Bài 1.3

Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$, $AB < AC$, gọi $BE$ và $CF$ là các đường cao của $\triangle ABC$. Các tiếp tuyến của $(O)$ tại $B$ và $C$ cắt nhau tại $S$, gọi $M$ là giao điểm của $BC$ và $OS$.
a) Chứng minh $\triangle AEM$ đồng dạng $\triangle ABS$.
b) Gọi $N$ là giao điểm của $AM$ và $EF$, $P$ là giao điểm của $AS$ và $BC$. Chứng minh rằng $NP \perp BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ Bài 1.3">
  <figcaption>Hình vẽ Bài 1.3</figcaption>
</figure>

**Lời giải.**

a) Ta có $OS \perp BC$ tại $M$ là trung điểm của $BC$. Tam giác vuông $EAB$ đồng dạng với tam giác vuông $MBS$ (vì $\widehat{BAE} = \widehat{SBM}$) $\Rightarrow \frac{AB}{AE} = \frac{BS}{BM}$.

Lại có $\triangle BEC$ vuông tại $E$, $EM$ là đường trung tuyến nên $BM = ME$. Suy ra $\frac{AB}{AE} = \frac{BS}{ME} \quad (1)$.

Có $\triangle BME$ cân tại $M \Rightarrow \widehat{MEB} = \widehat{MBE}$. Mặt khác $\widehat{SBM} + \widehat{ABE} = \widehat{EAF} + \widehat{ABE} = 90^\circ = \widehat{AEB}$. Suy ra:
$$\widehat{SBA} = \widehat{SBM} + \widehat{ABE} + \widehat{MBE} = \widehat{AEB} + \widehat{MEB} = \widehat{AEM} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $\triangle AEM \backsim \triangle ABS$ (c.g.c).

b) $\triangle AEM \backsim \triangle ABS \Rightarrow \widehat{BAP} = \widehat{EAN}, \widehat{AME} = \widehat{ASB}$. Mà tứ giác $BCEF$ nội tiếp đường tròn đường kính $BC$, suy ra $\widehat{ABP} = \widehat{AEN}$. Suy ra $\triangle AEN \backsim \triangle ABP \Rightarrow \frac{AN}{AP} = \frac{NE}{BP} \quad (3)$.

Tương tự $\triangle MAF \backsim \triangle SAC$. Do đó $\widehat{AMF} = \widehat{ASC}, \widehat{AME} = \widehat{ASB} \Rightarrow \widehat{EMF} = \widehat{BSC}$. Lại có $\triangle MEF$ cân tại $M$, $\triangle SBC$ cân tại $S$. Suy ra $\widehat{SBP} = \widehat{MEN}$. $\triangle EMN$ và $\triangle BSP$ có $\widehat{BSP} = \widehat{EMN}, \widehat{SBP} = \widehat{MEN} \Rightarrow \triangle EMN \backsim \triangle BSP \Rightarrow \frac{NE}{BP} = \frac{NM}{PS} \quad (4)$.

Từ $(3)$ và $(4)$ suy ra $\frac{AN}{AP} = \frac{NM}{PS} \Rightarrow NP \parallel MS$, mà $SM \perp BC \Rightarrow NP \perp BC$.

### Bài 1.4

Cho $\triangle ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$ và $AB > AC$. Gọi $AD, BE$ là các đường cao của $\triangle ABC$, $F$ là chân đường vuông góc hạ từ $B$ lên đường thẳng $AO$.
a) Chứng minh tứ giác $BEDF$ là hình thang cân và $EF$ đi qua trung điểm của $BC$.
b) Gọi $P$ là giao điểm thứ hai của đường thẳng $AO$ với đường tròn $(O)$, $M$ và $N$ lần lượt là trung điểm $EF$ và $CP$. Chứng minh $BM \perp MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ Bài 1.4">
  <figcaption>Hình vẽ Bài 1.4</figcaption>
</figure>

**Lời giải.**

a)
- Từ giả thiết có $A, B, D, E, F$ cùng nằm trên đường tròn đường kính $AB$. Tứ giác $ABFD$ nội tiếp nên:
$$\widehat{BDF} = \widehat{BAF} = \widehat{BAO} = \frac{180^\circ - \widehat{AOB}}{2} = 90^\circ - \widehat{ACB} = \widehat{EBC}.$$
Do đó $DF \parallel BE$ nên $BEDF$ là hình thang. Lại có tứ giác $BEDF$ nội tiếp đường tròn đường kính $AB$ nên $BEDF$ là hình thang cân.
- Gọi $I$ là trung điểm $BC$, do $\triangle BEC$ vuông tại $E$ nên $\widehat{BIE} = 2\widehat{ACB} \quad (1)$. Do $I$ là trung điểm $BC$ nên $OI \perp BC$. Suy ra tứ giác $BOIF$ nội tiếp. Suy ra:
$$\widehat{BIF} = \widehat{BOF} = 180^\circ - \widehat{AOB} = 180^\circ - 2\widehat{ACB} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $\widehat{BIE} + \widehat{BIF} = 180^\circ$. Suy ra $E, I, F$ thẳng hàng hay $EF$ đi qua trung điểm $I$ của $BC$.

b) Do các tứ giác $ABPC, ABFE$ nội tiếp nên ta có $\widehat{BEF} = \widehat{BAF} = \widehat{BCP}$; $\widehat{BFE} = 180^\circ - \widehat{BAC} = \widehat{BPC}$. Do đó $\triangle BFE$ đồng dạng $\triangle BPC$ (g.g).

Ta có $\widehat{BEM} = \widehat{BCN}; \frac{BE}{BC} = \frac{EF}{CP} = \frac{EM}{CN}$. Suy ra $\triangle BEM \backsim \triangle BCN$ (c.g.c) $\Rightarrow \widehat{EBM} = \widehat{CBN}$; $\frac{BE}{BC} = \frac{BM}{BN} \Rightarrow \widehat{EBC} = \widehat{MBN}; \frac{BE}{BM} = \frac{BC}{BN}$. Do đó $\triangle EBC \backsim \triangle MBN$ (c.g.c). Suy ra $\widehat{BMN} = \widehat{BEC} = 90^\circ$. Do đó $BM \perp MN$.

### Bài 1.5

Cho $\triangle ABC$ nhọn ($AC < BC$) các đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường tròn ngoại tiếp tam giác $CDE$ cắt trung tuyến $CM$ của $\triangle ABC$ tại $T$. Trung tuyến $CN$ của $\triangle CDE$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại $T_1$. Chứng minh $AB$ là trung trực của $TT_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ Bài 1.5">
  <figcaption>Hình vẽ Bài 1.5</figcaption>
</figure>

**Lời giải.**

Gọi $O$ là trung điểm của $CH$, ta có $O$ là tâm đường tròn ngoại tiếp tứ giác $CDHE$. Từ $\triangle ABD$ vuông tại $D$, trung tuyến $DM$, suy ra $\triangle MAD$ cân tại $M$. Do đó:
$$\widehat{MDA} = \widehat{MAD} = 90^\circ - \widehat{ABC} = \widehat{DCH}.$$
Vậy $MD$ là tiếp tuyến của $(O)$. Suy ra $MA^2 = MD^2 = MT \cdot MC \Rightarrow \frac{MA}{MC} = \frac{MT}{MA} \Rightarrow \triangle MAT \backsim \triangle MCA$ (c.g.c) $\Rightarrow \widehat{MAT} = \widehat{MCA} \quad (1)$.

Lại có $\triangle CDE \backsim \triangle CAB$ (g.g) $\Rightarrow \frac{CD}{CA} = \frac{DN}{AM}$, $\widehat{CDN} = \widehat{CAB}$. Do đó $\triangle CDN \backsim \triangle CAM$ (c.g.c) $\Rightarrow \widehat{NCD} = \widehat{MCA} \quad (2)$.

Lại có $\widehat{NCD} = \widehat{T_1AB}$ (góc nội tiếp) $(3)$. Từ $(1), (2)$ và $(3)$, ta có $\widehat{MAT} = \widehat{MAT_1}$. Chứng minh tương tự có $\widehat{MBT} = \widehat{MBT_1}$. Do đó $\triangle ABT = \triangle ABT_1$ (g.c.g). Suy ra $AB$ là trung trực của $TT_1$.

## II. Các bài toán chứng minh ba điểm thẳng hàng, các đường thẳng đồng quy

### Bài 2.1

Cho $\triangle ABC$ nhọn, đường cao $AH$. Trên đoạn thẳng $AH$ lấy điểm $D$ không trùng với $A$ ($D$ không là trực tâm của $\triangle ABC$). Tia $BD$ cắt $AC$ tại $M$, tia $CD$ cắt $AB$ tại $N$. Đường thẳng vuông góc với $BM$ tại $M$ và đường thẳng vuông góc với $CN$ tại $N$ cắt nhau tại $S$. Chứng minh $\triangle ABC$ cân tại $A$ khi và chỉ khi $S, A, H$ thẳng hàng.

**Lời giải.**

- **Điều kiện cần:** Có $\triangle ABC$ cân tại $A$ thì $AH$ là trục đối xứng của $\triangle ABC$. Suy ra $\widehat{CNM} = \widehat{BMN}$. Lại có $\widehat{SND} = \widehat{SMD} = 90^\circ \Rightarrow \widehat{SNM} = \widehat{SMN}$. Suy ra $SN = SM$, nên $S$ nằm trên trung trực $MN$. Do $\triangle ABC$ cân tại $A$ nên $AH$ là trung trực của $BC$ và $MN$. Vậy điểm $S$ nằm trên $AH$ hay $S, A, H$ thẳng hàng.
- **Điều kiện đủ:** Cho ba điểm $S, A, H$ thẳng hàng. Giả sử $AB < AC$. Gọi $K$ là điểm đối xứng của $C$ qua $AH$. Ta có $AK = AC, \widehat{AKD} = \widehat{ACD} \quad (1)$. Vì $\widehat{SNC} = \widehat{SMB} = \widehat{SHC} = 90^\circ$ nên ta có các tứ giác nội tiếp $SNDM, SCHN, SMHB$. Do đó $\widehat{NSD} = \widehat{NMD} = \widehat{NCH}$. Suy ra tứ giác $BCMN$ nội tiếp. Suy ra $\widehat{ABM} = \widehat{ACN} \quad (2)$.

Từ $(1)$ và $(2) \Rightarrow \widehat{ABM} = \widehat{AKD}$. Do đó tứ giác $AKBD$ nội tiếp. Khi đó $\widehat{ADM} = \widehat{AKC} = \widehat{ACB} = \widehat{BDH}$. Mà $\widehat{BDH} + \widehat{DBC} = 90^\circ \Rightarrow \widehat{ACB} + \widehat{MBC} = 90^\circ$, hay $BM \perp AC$, mà $AH \perp BC$ suy ra $D$ là trực tâm $\triangle ABC$ (mâu thuẫn với bài toán là $D$ không là trực tâm của $\triangle ABC$). Chứng minh tương tự $AB > AC$ không xảy ra. Vậy $AB = AC$, nên $\triangle ABC$ cân tại $A$.

### Bài 2.2

Cho $\triangle ABC$ nhọn nội tiếp trong đường tròn $(O)$, $H$ là trực tâm của tam giác, $M$ là điểm bất kì trên cung nhỏ $BC$ của $(O)$.
a) Gọi $E$ là điểm đối xứng của $M$ qua $AC$, $N$ là điểm đối xứng của $M$ qua $AB$. Chứng minh $E, H, N$ thẳng hàng.
b) Tìm vị trí của $M$ sao cho độ dài $NE$ lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-6.svg' | relative_url }}" alt="Hình vẽ Bài 2.2: Đường thẳng Steiner">
  <figcaption>Hình vẽ Bài 2.2</figcaption>
</figure>

**Lời giải.**

a) Gọi $HE$ cắt $AC$ tại $K$, $NH$ cắt $AB$ tại $I$, $BH$ cắt $(O)$ tại điểm thứ hai $Q$, $CH$ cắt $(O)$ tại điểm thứ hai $P$. Ta có $\widehat{ACQ} = \widehat{ABQ} = \widehat{ACH}$, $HQ \perp AC$. Do đó $H$ và $Q$ đối xứng qua $AC$; $M$ và $E$ đối xứng qua $AC$. Dẫn đến $AC, HE, MQ$ cùng đi qua $K$. Chứng minh tương tự $AB, NH, MP$ cùng đi qua $I$. Theo tính chất đối xứng ta có $\widehat{CHE} = \widehat{CQM}, \widehat{PHN} = \widehat{CPM}$. Mà $\widehat{CQM} = \widehat{CPM}$, suy ra $\widehat{CHE} = \widehat{PHN}$. Do đó $H, E, N$ thẳng hàng.

b) Có $M$ và $E$ đối xứng qua $AC$. Suy ra $AM = AE, \widehat{MAC} = \widehat{EAC}$. Tương tự $AM = AN, \widehat{MAB} = \widehat{NAB}$. Suy ra $AE = AN, \widehat{NAE} = 2\widehat{BAC}$. Xét $\triangle ANE$ có $\widehat{NAE} = 2\widehat{BAC}$ không đổi, $AE = AN$. Do đó $NE$ lớn nhất $\Leftrightarrow AE = AN$ lớn nhất $\Leftrightarrow AM$ lớn nhất $\Leftrightarrow AM$ là đường kính của $(O)$.

*Nhận xét.* Có thể thay đề bài phần a) từ "chứng minh $E, H, N$ thẳng hàng" bằng "chứng minh khi điểm $M$ di chuyển trên cung nhỏ $BC$ thì $EN$ luôn luôn đi qua $1$ điểm cố định".

### Bài 2.3

Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$ ($AB < AC$). Các đường cao $AD, BE, CF$ đồng quy tại $H$. Đường cao $CF$ cắt $(O)$ tại điểm thứ hai $M$, đường thẳng $MD$ cắt đường tròn $(O)$ tại điểm thứ hai $Q$, gọi $P$ là trung điểm của $DE$. Chứng minh rằng $A, P, Q$ thẳng hàng.

**Lời giải.**

Ta có các tứ giác nội tiếp là $ABDE, CDHE, ACDF$. Suy ra $\widehat{ABE} = \widehat{ADE} = \widehat{ACH} = \widehat{ADF}$. Mà $\widehat{ACH} = \widehat{ABM}$ (góc nội tiếp của đường tròn $(O)$), suy ra $\widehat{ABE} = \widehat{ABM}$ và $AB \perp MH$. Do đó $FM = FH$.

Từ $\widehat{ADF} = \widehat{ADE}$ và $\widehat{DAF} = \widehat{DEH}$, suy ra $\triangle AFD \backsim \triangle EHD$ (g.g) $\Rightarrow \frac{AD}{DE} = \frac{DF}{HD} \Rightarrow \frac{AD}{DF} = \frac{DE}{HD}$.

Từ $\widehat{ADF} = \widehat{ADE}$ và $\widehat{DFH} = \widehat{DAE}$, suy ra $\triangle DHF \backsim \triangle DEA$ (g.g)
$$\Rightarrow \frac{AE}{HF} = \frac{DE}{HD} \Rightarrow \frac{AE}{MH : 2} = \frac{2PE}{HD} \Rightarrow \frac{AE}{MH} = \frac{PE}{HD}.$$

Xét $\triangle APE$ và $\triangle MDH$ có $\widehat{AED} = \widehat{MHD}$ (cùng bù với $\widehat{DBF}$), $\frac{AE}{MH} = \frac{PE}{HD}$, suy ra $\triangle APE \backsim \triangle MDH$ (c.g.c) $\Rightarrow \widehat{DMC} = \widehat{PAE}$, mà $\widehat{DMC} = \widehat{QAC}$ nên $\widehat{PAE} = \widehat{QAC}$, do đó $A, P, Q$ thẳng hàng.

### Bài 2.4

Cho $\triangle ABC$ nhọn, $AB < AC$. Kẻ đường cao $AH$. Đường tròn $(O)$ đường kính $AH$ cắt các cạnh $AB, AC$ tương ứng tại $D$ và $E$. Đường thẳng $DE$ cắt đường thẳng $BC$ tại $S$.
a) Chứng minh rằng $SB \cdot SC = SH^2$.
b) Đường thẳng $SO$ cắt $AB, AC$ tương ứng tại $M$ và $N$, đường thẳng $DE$ cắt $HM, HN$ tương ứng tại $P$ và $Q$. Chứng minh rằng $BP, CQ$ và $AH$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-7.svg' | relative_url }}" alt="Hình vẽ Bài 2.4">
  <figcaption>Hình vẽ Bài 2.4</figcaption>
</figure>

**Lời giải.**

a) Vì $AH$ là đường kính đường tròn $(O)$ nên $HD \perp AB, HE \perp AC$. Lại có $\widehat{ADE} = \widehat{AHE}$. Xét $\triangle AHC$ vuông tại $H$, có $\widehat{ACH} = \widehat{AHE}$. Suy ra $\widehat{ADE} = \widehat{ECH}$. Do đó tứ giác $BDEC$ nội tiếp. Suy ra $SD \cdot SE = SB \cdot SC$. Ta có $SH$ là tiếp tuyến của đường tròn $(O)$ nên $SH^2 = SD \cdot SE$. Vậy $SB \cdot SC = SH^2$.

b) Lấy $K$ là điểm đối xứng với $H$ qua $S$, ta có $SO \parallel AK$. Suy ra $\frac{BM}{MA} = \frac{BS}{SK} = \frac{BS}{SH} \quad (1)$. Theo câu a) ta có $SB \cdot SC = SH^2$. Suy ra:
$$SB(SH + HC) = SH^2 \Rightarrow SB \cdot HC = SH(SH - SB) = SH \cdot BH.$$
Suy ra $\frac{SB}{SH} = \frac{BH}{HC} \quad (2)$. Từ $(1)$ và $(2)$ có $\frac{BM}{MA} = \frac{HB}{HC} \Rightarrow MH \parallel AC \Rightarrow \widehat{BHP} = \widehat{ACB} = \widehat{ADE}$. Do đó tứ giác $BHPD$ nội tiếp. Suy ra $\widehat{BPH} = \widehat{BDH} = 90^\circ \Rightarrow BP \perp MH$. Mà $MH \parallel AC$ nên $BP \perp AC$, từ đó $BP$ là đường cao của $\triangle ABC$. Chứng minh tương tự có $CQ$ là đường cao của $\triangle ABC$. $\triangle ABC$ có $AH, BP, CQ$ là các đường cao, nên $AH, BP, CQ$ đồng quy.

*Nhận xét.* Trong lời giải phần a) ta phát hiện thêm tứ giác $BDEC$ nội tiếp. Trong phần b) để chứng minh $AH, BP, CQ$ đồng quy ta chứng minh $AH, BP, CQ$ là các đường cao của tam giác $\triangle ABC$. Do $O$ là trung điểm $AH$ nên ta lấy $K$ là điểm đối xứng với $H$ qua $S$ để tạo ra đường trung bình tam giác.

### Bài 2.5

Cho $\triangle ABC$ nhọn nội tiếp trong đường tròn tâm $O$. Các đường cao $AD, BE, CF$. Gọi $I, J, K$ lần lượt là trực tâm của các tam giác $AEF, BFD, CDE$.
a) Chứng minh $DI, EJ, FK$ đồng quy tại trung điểm của mỗi đường.
b) Chứng minh $AI, BJ, CK$ đồng quy tại $O$.
c) Gọi $M, N$ lần lượt là hình chiếu vuông góc hạ từ $D$ xuống $AB, AC$; gọi $P, Q$ lần lượt là hình chiếu vuông góc hạ từ $E$ xuống $BC, AB$; gọi $R, S$ lần lượt là hình chiếu vuông góc hạ từ $F$ xuống $AC, BC$. Chứng minh $M, N, P, Q, R, S$ cùng nằm trên một đường tròn.

**Lời giải.**

a) Gọi $H$ là trực tâm của $\triangle ABC$, ta có $EI \perp AB, HF \perp AB \Rightarrow EI \parallel HF$. Chứng minh tương tự có $EH \parallel IF$. Do đó $EIFH$ là hình bình hành, nên $EI \parallel HF, EI = HF \quad (1)$. Chứng minh tương tự $DJ \parallel HF, DJ = HF \quad (2)$. Từ $(1)$ và $(2)$ suy ra $EI \parallel DJ, EI = DJ$. Vậy $DJIE$ là hình bình hành. Do đó $DI, EJ$ cắt nhau tại trung điểm của $DI$ và $EJ \quad (3)$. Chứng minh tương tự $DI, FK$ cắt nhau tại trung điểm của $DI$ và $FK \quad (4)$. Từ $(3)$ và $(4)$, suy ra $DI, EJ, FK$ cắt nhau tại trung điểm của mỗi đường.

b) Tứ giác $BCEF$ nội tiếp, nên $\widehat{ACB} = \widehat{AFE}$. Xét $\triangle AOB$ cân tại $O$, ta có:
$$\widehat{OAB} = \frac{180^\circ - \widehat{AOB}}{2} = 90^\circ - \frac{\widehat{AOB}}{2} = 90^\circ - \widehat{ACB} = 90^\circ - \widehat{AFE} \Rightarrow \widehat{OAB} + \widehat{AFE} = 90^\circ \Rightarrow AO \perp EF.$$
Lại có $AI \perp EF$, suy ra $A, I, O$ thẳng hàng, nên $AI$ đi qua $O$. Chứng minh tương tự có $BJ$ và $CK$ cũng đi qua $O$. Vậy $AI, BJ, CK$ đồng quy tại tâm $O$ của đường tròn ngoại tiếp $\triangle ABC$.

c) Từ $HF \parallel EQ, HD \parallel EP \Rightarrow \frac{BF}{BQ} = \frac{BH}{BE} = \frac{BD}{BP} \Rightarrow BF \cdot BP = BQ \cdot BD \quad (5)$. Tứ giác $DFMS$ nội tiếp nên $BM \cdot BF = BS \cdot BD \quad (6)$. Từ $(5)$ và $(6)$ suy ra $BM \cdot BQ = BS \cdot BP$. Do đó $M, S, P, Q$ cùng nằm trên một đường tròn. Gọi $V$ là trung điểm của $DI, EJ, FK$. Do $EP \perp BC, JS \perp BC$ nên $V$ nằm trên trung trực của $PS$. Tương tự $V$ nằm trên trung trực của $MQ$. Suy ra $M, S, P, Q$ cùng nằm trên một đường tròn tâm $V$. Chứng minh tương tự, ta suy ra $M, N, P, Q, R, S$ cùng nằm trên một đường tròn tâm $V$.

### Bài 2.6

Gọi $AD, BE, CF$ là các đường cao của $\triangle ABC$ nhọn. Gọi $I, J, K$ lần lượt là tâm đường tròn nội tiếp các tam giác $AEF, BFD, CDE$. Gọi $O$ và $O'$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $AIC$ và $BJC$. Chứng minh $OO' \perp CK$.

**Lời giải.**

Tứ giác $ACDF$ nội tiếp $\Rightarrow \widehat{BFD} = \widehat{ACB}$. Tương tự có $\widehat{ABC} = \widehat{DEC}$. Suy ra $\triangle BDF \backsim \triangle EDC$ (g.g) $\Rightarrow \triangle JDF \backsim \triangle KDC \Rightarrow \frac{DJ}{DK} = \frac{DF}{DC} \quad (1)$. Mà $\widehat{FDB} = \widehat{EDC} \Rightarrow \widehat{JDK} = \widehat{FDC} \quad (2)$.

Từ $(1)$ và $(2) \Rightarrow \triangle DJK \backsim \triangle DFC$ (c.g.c). Suy ra $\widehat{JKD} = \widehat{FCD}$;
$$\widehat{JBD} + \widehat{JKC} = \frac{1}{2}\widehat{ABC} + \widehat{JKD} + \widehat{DKC} = \frac{1}{2}\widehat{ABC} + \widehat{DCF} + \left(180^\circ - \widehat{KCD} - \widehat{KDC}\right)$$
$$= \frac{1}{2}\widehat{ABC} + 90^\circ - \widehat{ABC} + 180^\circ - \frac{1}{2}\widehat{ACB} - \frac{1}{2}\widehat{EDC} = 270^\circ - \frac{1}{2}\widehat{ABC} - \frac{1}{2}\widehat{ACB} - \frac{1}{2}\widehat{BAC} = 180^\circ.$$
$\Rightarrow$ Tứ giác $BJKC$ nội tiếp đường tròn $(O') \quad (3)$. Chứng minh tương tự ta có tứ giác $AIKC$ nội tiếp đường tròn $(O) \quad (4)$. Từ $(3), (4)$ và $CK$ là dây chung của $(O)$ và $(O')$, suy ra $OO' \perp CK$.

## III. Chứng minh các hệ thức, tính độ dài các cạnh

### Bài 3.1

Gọi $AD, BE, CF$ là các đường cao của $\triangle ABC$ nhọn nội tiếp đường tròn $(O; R)$. Chứng minh rằng chu vi $\triangle DEF$ không đổi khi $A, B, C$ thay đổi trên đường tròn $(O; R)$ sao cho diện tích của $\triangle ABC$ luôn bằng $a^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-8.svg' | relative_url }}" alt="Hình vẽ Bài 3.1">
  <figcaption>Hình vẽ Bài 3.1</figcaption>
</figure>

**Lời giải.**

Ta có tứ giác $BCEF$ nội tiếp, nên $\widehat{AFE} = \widehat{ACB}$. Gọi $AA'$ là đường kính của đường tròn $(O; R)$. Ta có $\widehat{FAO} + \widehat{AFE} = \widehat{BAA'} + \widehat{ACB} = \widehat{BAA'} + \widehat{AA'B} = 90^\circ$. Suy ra $AO \perp EF$. Do đó:
$$S_{AEOF} = \frac{1}{2}AO \cdot EF = \frac{1}{2}R \cdot EF.$$
Tương tự có $S_{BDOF} = \frac{1}{2}R \cdot DF$, $S_{CDOE} = \frac{1}{2}R \cdot DE$. Vậy
$$S_{ABC} = S_{AEOF} + S_{BDOF} + S_{CDOE} = \frac{1}{2}R(EF + DF + DE).$$
Suy ra $DE + EF + DF = \frac{2S_{ABC}}{R} = \frac{2a^2}{R}$ (không đổi). Vậy chu vi $\triangle DEF$ không đổi.

*Nhận xét.* Ta đã chia $\triangle ABC$ thành ba tứ giác mà mỗi tứ giác có hai đường chéo vuông góc với nhau. Từ đó tính được $DE + EF + DF$ theo diện tích tam giác $\triangle ABC$ và $R$.

### Bài 3.2

Cho $\triangle ABC$ nhọn nội tiếp trong đường tròn $(O; R)$, $H$ là chân đường cao hạ từ $A$ đến $BC$. Từ $H$ kẻ $HD$ vuông góc với $AB$ ($D \in AB$), $HE$ vuông góc với $AC$ ($E \in AC$). Chứng minh rằng $AH = R\sqrt{2}$ khi và chỉ khi $D, O, E$ thẳng hàng.

**Lời giải.**

Gọi $BM, CN$ là đường cao $\triangle ABC$, $BM$ cắt $CN$ tại $S$. Gọi $AI$ là đường kính của đường tròn $(O)$; $AI$ cắt $DE, MN$ lần lượt tại $P$ và $F$. Ta có $\widehat{ACI} = \widehat{ABI} = 90^\circ$. Vì tứ giác $BCMN$ nội tiếp nên $\widehat{ABC} = \widehat{AMN}$. Lại có $\widehat{CBI} = \widehat{CAI}$. Suy ra:
$$\widehat{CBI} + \widehat{ABC} = \widehat{CAI} + \widehat{AMN} = \widehat{ABI} = 90^\circ \text{ hay } \widehat{MAF} + \widehat{AMF} = 90^\circ \Rightarrow \widehat{AFM} = 90^\circ \Leftrightarrow AI \perp MN \quad (1).$$

Ta có $SN \parallel HD$ nên $\frac{AN}{AD} = \frac{AS}{AH}$; $SM \parallel HE$ nên $\frac{AM}{AE} = \frac{AS}{AH}$. Suy ra $\frac{AM}{AE} = \frac{AN}{AD} \Rightarrow MN \parallel DE \quad (2)$. Từ $(1)$ và $(2)$ suy ra $AI \perp DE$ tại $P$.

Ta có $\triangle APE \backsim \triangle ACI \Rightarrow AE \cdot AC = AP \cdot AI \quad (3)$. Xét $\triangle AHC$ vuông tại $H$, đường cao $HE$ suy ra $AH^2 = AE \cdot AC \quad (4)$. Từ $(3)$ và $(4)$ suy ra $AH^2 = AP \cdot AI \Rightarrow AH^2 = AP \cdot 2R$. Do đó $AH = R\sqrt{2}$ khi và chỉ khi $2R^2 = AP \cdot 2R \Leftrightarrow AP = R \Leftrightarrow D, O, E$ thẳng hàng.

*Nhận xét.* Trong bài toán trên ta đã vẽ thêm đường cao $BM, CN$ của $\triangle ABC$ để từ đó chứng minh $AO \perp DE$. Bài toán liên quan độ dài đường cao $AH$ với bán kính $R$ của đường tròn $(O)$, nên ta vẽ thêm đường kính $AI$ để giải bài toán.

### Bài 3.3

Cho $\triangle ABC$ có trực tâm $H$. Gọi $(O; R)$ là đường tròn ngoại tiếp tam giác, gọi $(I; r)$ là đường tròn nội tiếp tam giác $\triangle ABC$. Gọi $d_a, d_b, d_c$ lần lượt là khoảng cách từ $O$ đến ba cạnh $BC, CA, AB$.
a) Chứng minh $HA + HB + HC = 2(d_a + d_b + d_c)$.
b) Giả sử $\triangle ABC$ nhọn. Chứng minh $HA + HB + HC \ge 6r \quad (*)$.
c) Bất đẳng thức $(*)$ còn đúng khi $\triangle ABC$ có góc tù không? Vì sao?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-01-9.svg' | relative_url }}" alt="Hình vẽ Bài 3.3">
  <figcaption>Hình vẽ Bài 3.3</figcaption>
</figure>

**Lời giải.**

a) Gọi $E, F, D$ thứ tự là trung điểm $BC, AC, AB$. Ta có $OE = d_a, OF = d_b, OD = d_c$. Ta có $EF \parallel AB, EF = \frac{1}{2}AB$. Ta có $\triangle OEF \backsim \triangle HAB$ (g.g) $\Rightarrow OE = \frac{1}{2}AH \Rightarrow HA = 2d_a$. Chứng minh tương tự có $HB = 2d_b; HC = 2d_c \Rightarrow HA + HB + HC = 2(d_a + d_b + d_c)$.

b) Tam giác $ABC$ nhọn, nên điểm $O$ nằm trong tam giác. Đặt $BC = a, AC = b, AB = c$. Ta chứng minh $d_a + d_b + d_c = OE + OF + OD = R + r$.

Thật vậy, từ tứ giác $ADOF$ nội tiếp, theo định lí Ptolemy ta có $OA \cdot DF = AF \cdot OD + AD \cdot OF \Rightarrow R\frac{a}{2} = \frac{b}{2}OD + \frac{c}{2}OF$. Tương tự:
$$R\frac{b}{2} = \frac{a}{2}OD + \frac{c}{2}OE; \qquad R\frac{c}{2} = \frac{a}{2}OF + \frac{b}{2}OE.$$
Suy ra:
$$R\left(\frac{a}{2} + \frac{b}{2} + \frac{c}{2}\right) = OD\frac{a+b}{2} + OE\frac{b+c}{2} + OF\frac{a+c}{2}$$
$$\Rightarrow Rp = OD\left(p - \frac{c}{2}\right) + OE\left(p - \frac{a}{2}\right) + OF\left(p - \frac{b}{2}\right) = (OD + OE + OF)p - \left(\frac{OD \cdot c}{2} + \frac{OE \cdot a}{2} + \frac{OF \cdot b}{2}\right)$$
$$\Rightarrow Rp = (OD + OE + OF)p - S \Rightarrow OD + OE + OF = \frac{Rp + S}{p} = R + r.$$
Vậy $d_a + d_b + d_c = R + r \quad (1)$.

Chứng minh $OI^2 = R^2 - 2Rr$: Giả sử tia $AI$ cắt đường tròn $(O)$ tại điểm $Q$. Kẻ đường kính $PQ$ của đường tròn $(O)$ cắt $BC$ tại $M$. Vẽ $IN \perp BC, IL \perp PQ$ ($N \in BC, L \in PQ$). Có $IN = ML = r$, có $IL^2 = OI^2 - OL^2 = IQ^2 - QL^2$
$$\Rightarrow OI^2 = OL^2 + IQ^2 - QL^2 = |OQ - QL|^2 + IQ^2 - QL^2 = OQ^2 + QL^2 - 2OQ \cdot QL + IQ^2 - QL^2 = R^2 + IQ^2 - 2R \cdot QL.$$
Từ $\triangle QIC$ cân tại $Q \Rightarrow QI = QC$. Suy ra $OI^2 = R^2 + QC^2 - 2R \cdot QL$. Có $\triangle CPQ$ vuông tại $C$ nên $QC^2 = 2R \cdot QM$. Do đó $OI^2 = R^2 + 2R \cdot QM - 2R \cdot QL = R^2 - 2Rr$. Suy ra $R^2 - 2Rr \ge 0 \Rightarrow R \ge 2r \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $d_a + d_b + d_c \ge 3r$. Vậy $HA + HB + HC \ge 6r$. Dấu bằng xảy ra khi và chỉ khi $O$ trùng $I$, khi và chỉ khi $\triangle ABC$ đều.

c) Bất đẳng thức $(*)$ vẫn còn đúng khi $\triangle ABC$ tù. Chẳng hạn $\widehat{A} > 90^\circ$. Tương tự câu b) ta có:
$$R\frac{a}{2} = \frac{b}{2}OD + \frac{c}{2}OF; \quad R\frac{b}{2} = \frac{a}{2}OD - \frac{c}{2}OE; \quad R\frac{c}{2} = \frac{a}{2}OF - \frac{b}{2}OE.$$
Vậy
$$Rp = OD\frac{a+b}{2} + OF\frac{a+c}{2} - OE\frac{b+c}{2} = OD\left(p - \frac{c}{2}\right) + OF\left(p - \frac{b}{2}\right) - OE\left(p - \frac{a}{2}\right)$$
$$= p(OD + OE + OF) - \left(OD\frac{c}{2} + OF\frac{b}{2} - OE\frac{a}{2}\right) - 2OE \cdot p = p(OD + OE + OF) - S - 2OE \cdot p.$$
Suy ra $p(OD + OE + OF) = Rp + S + 2OE \cdot p = (R + r + 2OE)p$. Dẫn đến $OD + OE + OF > R + r \ge 3r \Rightarrow d_a + d_b + d_c > 3r \Rightarrow HA + HB + HC > 6r$.

## Một số bài toán tương tự

1. Cho $\triangle ABC$ nhọn ($AB < AC$), $M$ là trung điểm của cạnh $BC$, $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Các đường cao $AD, BE, CF$ của $\triangle ABC$ đồng quy tại $H$. Các tiếp tuyến với $(O)$ tại $B$ và $C$ cắt nhau tại $S$. Gọi $P, Q$ lần lượt là giao điểm của đường thẳng $EF$ với các đường thẳng $BS, AO$. Chứng minh rằng:
   a) $\triangle SMP$ đồng dạng với $\triangle DHF$.
   b) $\frac{EF}{FQ} = \frac{BC}{CD}$.
2. Cho $AH$ là đường cao của $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$. Tiếp tuyến tại $A$ của $(O)$ cắt các tiếp tuyến tại $B$ và $C$ của $(O)$ lần lượt tại $M, N$. Chứng minh $HA$ là phân giác của $\widehat{MHN}$.
3. Cho $\triangle ABC$ với trực tâm $H$ ($H$ khác $A, B, C$) và $M$ là trung điểm của $BC$. Đường thẳng đi qua $H$ vuông góc với $HM$ cắt đường thẳng $AB$ ở $E$ và cắt đường thẳng $AC$ tại $F$. Chứng minh $\triangle MEF$ cân.
4. Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường thẳng $EF$ cắt đường tròn $(O)$ ở $M$ và $N$ ($F$ nằm giữa $E$ và $M$). Chứng minh $AM$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle MDH$.
5. Cho tam giác $ABC$ nhọn ($AB < AC$). Gọi $D, E, F$ lần lượt là chân các đường cao kẻ từ $A, B, C$. Gọi $P$ là giao điểm của $BC$ và $EF$. Qua điểm $D$ kẻ đường thẳng song song với $EF$ cắt các đường thẳng $AB, AC, CF$ lần lượt tại $Q, R, S$. Chứng minh:
   a) $\frac{PB}{PC} = \frac{DB}{DC}$ và $D$ là trung điểm của $QS$;
   b) Đường tròn ngoại tiếp tam giác $PQR$ đi qua trung điểm của $BC$.
6. Cho $\triangle ABC$ nhọn ($AB < AC$) có trực tâm $H$, nội tiếp trong đường tròn tâm $O$, đường kính $AA'$. Gọi $AD$ là đường phân giác trong của $\widehat{BAC}$ ($D \in BC$); gọi $M, I$ lần lượt là trung điểm của $BC$ và $AH$.
   a) Lấy $K$ là điểm đối xứng với $H$ qua đường thẳng $AD$. Chứng minh $K$ nằm trên đường thẳng $AA'$.
   b) Chứng minh đường thẳng $IM$ đi qua hình chiếu vuông góc của $H$ lên đường thẳng $AD$.
   c) Gọi $E$ là giao điểm của $AD$ và $HM$. Đường thẳng $HK$ cắt $AB, AC$ lần lượt tại $Q, P$. Chứng minh $Q, P$ lần lượt là hình chiếu vuông góc của $E$ lên $AB, AC$.
7. Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O)$ có đường cao $AN$ và $CK$. Đường tròn ngoại tiếp $\triangle BKN$ cắt đường tròn $(O)$ tại $M$ ($M$ khác $B$). Gọi $E$ là trung điểm của đoạn thẳng $AC$.
   a) Chứng minh $EK$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle BKN$.
   b) Chứng minh $EM \perp MB$.
8. Cho $\triangle ABC$ nhọn các đường cao $BK$ và $CL$ cắt nhau tại $H$, gọi $M$ là trung điểm cạnh $BC$. Một đường thẳng đi qua $H$ cắt $AB, AC$ lần lượt tại $P, Q$. Chứng minh rằng $HP = HQ$ khi và chỉ khi $MP = MQ$.
9. Cho $\triangle ABC$ với $AB < AC$ và các đường cao $AD, BE, CF$; gọi $EF$ cắt $BC$ tại $G$. Gọi $K$ là hình chiếu của $C$ trên $AG$; $AD$ cắt $CK$ tại $H$; $AC$ cắt $HF$ tại $L$. Chứng minh rằng $A$ là tâm đường tròn nội tiếp hoặc tâm đường tròn bàng tiếp tam giác $\triangle FKL$.

*(Bài này được viết nhân kỷ niệm 20 năm bài viết đầu tiên của tác giả được đăng trên Tạp chí TH&TT).*
