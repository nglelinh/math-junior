---
layout: thtt_article
title: "Định lý Brocard và một số thí dụ áp dụng"
slug: 12-dinh-ly-brocard-va-mot-so-thi-du-ap-dung
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Trường Sơn (GV THPT chuyên Lương Văn Tụy, Ninh Bình)"
issue: 464
month: "02"
year: 2016
magazine_pages: "33–37"
pages: [35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/464/12-dinh-ly-brocard-va-mot-so-thi-du-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-diendan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

## I. Định lí Brocard
Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có $M = AB \cap DC$, $N = AD \cap BC$, $E = AC \cap BD$. Khi đó $O$ là trực tâm $\triangle MNE$.

**Chứng minh.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h1.svg' | relative_url }}" alt="Hình 1 — Định lí Brocard">
  <figcaption>Hình 1</figcaption>
</figure>

*Cách 1.* Gọi $P, Q$ tương ứng là giao điểm của $NE$ với $AB$ và $CD$. Theo tính chất của hình tứ giác toàn phần ta có: $(MPAB) = (MQDC) = -1$. Do đó $M$ liên hợp với $P, Q$. Suy ra $PQ$ là đường đối cực của điểm $M$ đối với đường tròn $(O)$, hay $OM \perp NE$.

Tương tự $ON \perp ME$. Vậy $O$ là trực tâm tam giác $MNE$.

*Cách 2.* Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp các tam giác $ABE, CDE$. Ta thấy $K, E, M$ thẳng hàng vì cùng nằm trên trục đẳng phương của hai đường tròn $(ABE), (CDE)$.

Do $(KB, KC) \equiv (KB, KE) + (KE, KC) \equiv (AB, AE) + (DE, DC) \equiv (OB, OC) \pmod{\pi}$ nên tứ giác $OKBC$ nội tiếp.

Tương tự, tứ giác $OKAD$ cũng nội tiếp. Suy ra $K$ cũng chính là giao điểm thứ hai khác $O$ của hai đường tròn $(OBC), (OAD)$. Do đó ba điểm $O, K, N$ thẳng hàng vì cùng nằm trên trục đẳng phương của hai đường tròn $(OBC), (OAD)$.

Mặt khác

$$(KM, KN) \equiv (KM, KB) + (KB, KN) \equiv (AE, AB) + (CB, CO) \equiv (DC, DB) + (CB, CO) \equiv \frac{\pi}{2} \pmod{\pi}.$$

Do đó $ME \perp ON$. Chứng minh tương tự, ta có $NE \perp OM$ hay $E$ là trực tâm của tam giác $OMN$ và $OE \perp MN$ (đpcm).

---

## II. Một số thí dụ áp dụng

### Thí dụ 1
Cho tam giác không cân $ABC$, $A_1, B_1, C_1$ lần lượt là hình chiếu của các điểm $A, B, C$ trên các đường thẳng $BC, CA, AB$. $A_2, B_2, C_2$ lần lượt là giao điểm của các cặp đường thẳng $BC$ và $B_1C_1$, $AC$ và $A_1C_1$, $AB$ và $A_1B_1$. $D, E, F$ lần lượt là trung điểm của các cạnh $BC, CA, AB$. Chứng minh rằng các đường vuông góc hạ từ $D, E, F$ lần lượt xuống các đường thẳng $AA_2, BB_2, CC_2$ đồng quy.

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $H$ là trực tâm tam giác $ABC$.

Dễ thấy $D$ chính là tâm của đường tròn ngoại tiếp tứ giác $BCB_1C_1$. Theo định lí Brocard ta có $DH \perp AA_2$.

Tương tự $EH \perp BB_2,\; FH \perp CC_2$. Vậy các đường vuông góc hạ từ $D, E, F$ lần lượt xuống các đường thẳng $AA_2, BB_2, CC_2$ đồng quy.

---

### Thí dụ 2
Cho tam giác $ABC$, $M$ là trung điểm $BC$, $H$ là trực tâm tam giác $ABC$. $I$ là giao điểm của $AM$ với cung $BC$ chứa $H$ của đường tròn $(HBC)$. Chứng minh rằng $HI \perp AM$.

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $AD, BE, CF$ là ba đường cao của tam giác $ABC$. $G$ là giao điểm của $EF$ với $BC$. $GH$ cắt $AM$ tại $K$. Theo định lí Brocard, $M$ là trực tâm tam giác $AHG$. Do đó $GK \perp AM$. Khi đó $K$ thuộc đường tròn ngoại tiếp tứ giác $AFHE$.

Từ đó $\overline{GH} \cdot \overline{GK} = \overline{GE} \cdot \overline{GF} = \overline{GB} \cdot \overline{GC}$.

Vậy $K$ thuộc đường tròn ngoại tiếp tam giác $HBC$. Suy ra $K \equiv I$. Do đó $HI \perp AM$ (đpcm).

---

### Thí dụ 3
Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có $M = AB \cap DC$, $N = AD \cap BC$, $E = AC \cap BD$. Gọi $V$ là giao điểm thứ hai của hai đường tròn ngoại tiếp các tam giác $DCN$ và $BCM$. Chứng minh rằng $O, E, V$ thẳng hàng.

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Các tứ giác $CDVN, CBVM$ nội tiếp nên

$$(VM, VN) \equiv (VM, VC) + (VC, VN) \equiv (BM, BC) + (DC, DN) \equiv 0 \pmod{\pi},$$

suy ra ba điểm $M, V, N$ thẳng hàng. Lại có:

$$(VB, VD) \equiv (VB, VN) + (VN, VM) + (VM, VD) \equiv 2(CB, CD) \equiv (OB, OD) \pmod{\pi}.$$

Vậy tứ giác $DOBV$ nội tiếp. Suy ra

$$\widehat{DVO} = \widehat{DBO} = \widehat{ODB} = \widehat{OVB} \Rightarrow OV \perp MN.$$

Theo định lí Brocard thì: $OE \perp MN$. Từ đó ta thấy ba điểm $O, E, V$ thẳng hàng (đpcm).

*Nhận xét:*
- Nếu $V$ là hình chiếu của $O$ trên $MN$ thì $OV$ sẽ là phân giác của $\widehat{BVD}$.
- $V$ thuộc cả bốn đường tròn ngoại tiếp các tam giác $(MAD), (MBC), (NAB), (NDC)$. Điểm $V$ là một điểm Miquel của tứ giác toàn phần $ABCDMN$.

---

### Thí dụ 4
Cho $H$ là trực tâm tam giác $ABC$ không cân, góc $A$ nhọn. Hình chiếu vuông góc của $H$ lên các cạnh $AB, AC$ theo thứ tự là $E, F$. $D$ là trung điểm của $BC$. $P, Q$ là giao điểm của hai đường tròn đường kính $AD, BC$. Chứng minh rằng $H, P, Q$ thẳng hàng và $BC, EF, PQ$ đồng quy.

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $S$ là chân đường vuông góc hạ từ $A$ xuống $BC$.

Vì $\overline{HA} \cdot \overline{HS} = \overline{HB} \cdot \overline{HF}$ nên $H$ thuộc trục đẳng phương của hai đường tròn đường kính $AD$ và $BC$. Từ đó $H, P, Q$ thẳng hàng, suy ra $PQ \perp AD$. Gọi $I$ là giao điểm của $EF$ với $BC$. Theo định lí Brocard ta có: $IH \perp AD \Rightarrow I, P, H, Q$ thẳng hàng, hay $BC, EF, PQ$ đồng quy (đpcm).

---

### Thí dụ 5
Cho tam giác $ABC$ không cân. $D$ là chân đường cao hạ từ $A$ xuống $BC$. $E$ nằm trên đoạn $AD$ sao cho $\widehat{EBA} = \widehat{ECA}$. Chứng minh $E$ là trực tâm $\triangle ABC$.

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 5">
  <figcaption>Hình 6</figcaption>
</figure>

Gọi $F$ là giao điểm của $BE$ với $AC$, $M$ là giao điểm của $CE$ với $AB$, $N$ là giao điểm của $MF$ với $BC$. Vì $\widehat{EBA} = \widehat{ECA}$ nên tứ giác $BCFM$ nội tiếp đường tròn tâm $O$. Theo định lí Brocard có $AE \perp ON \Rightarrow AD \perp ON$. Lại có $AD \perp BC \Rightarrow O \in BC$. Khi đó $OB = OC \Rightarrow O$ là trung điểm đoạn $BC$. Từ đó $E$ là trực tâm $\triangle ABC$.

---

### Thí dụ 6
Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có $M = AB \cap DC$, $N = AD \cap BC$, $E = AC \cap BD$. Từ $N$ kẻ các tiếp tuyến $NU, NV$ tới $(O)$ ($U, V$ là các tiếp điểm). Chứng minh rằng $M, E, U, V$ thẳng hàng.

**Lời giải.** (h.7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 6">
  <figcaption>Hình 7</figcaption>
</figure>

*Cách 1.* Gọi $I$ là giao điểm thứ hai của hai đường tròn $(BMC)$ và $(DNC)$, $K$ là giao điểm của $ME$ và $ON$. Theo định lí Brocard có: $ON \perp ME$. Khi đó

$$\overline{ON} \cdot \overline{OK} = \overrightarrow{OM} \cdot \overrightarrow{ON} = \frac{OM^2 + ON^2 - MN^2}{2}.$$

Lại có

$$OM^2 - R^2 + NO^2 - R^2 = \mathcal{P}_{M/(O)} + \mathcal{P}_{N/(O)} = \overline{NC} \cdot \overline{NB} + \overline{MC} \cdot \overline{MD} = \overline{NI} \cdot \overline{NM} + \overline{MI} \cdot \overline{MN} = MN^2$$

$$\Rightarrow R^2 = \frac{OM^2 + ON^2 - MN^2}{2} \Rightarrow \overline{ON} \cdot \overline{OK} = R^2.$$

Gọi $K'$ là giao điểm của $ON$ với $UV$. Khi đó $\overline{ON} \cdot \overline{OK'} = OU^2 = R^2 \Rightarrow K \equiv K'$. Điều này dẫn đến $M, E, U, V$ thẳng hàng.

*Cách 2.* Gọi $T$ và $T'$ là giao điểm của $UV$ với $AC$ và $BD$. Dễ thấy các tứ giác $AUDV, UCVB$ là các tứ giác điều hòa. Do đó $(UVTM) = (UVT'M) = -1 \Rightarrow T \equiv T' \equiv E$.

---

### Thí dụ 7
Cho tứ giác $ABCD$ nội tiếp đường tròn. $M, N$ lần lượt là trung điểm của các đoạn $CD, AB$. $P$ nằm trên đoạn thẳng $CD$ sao cho $\dfrac{PD}{PC} = \dfrac{BD^2}{AC^2}$. $E$ là giao điểm của $AC$ và $BD$. $H$ là hình chiếu của $E$ trên $PN$. Chứng minh rằng các đường tròn ngoại tiếp tam giác $HMP$ và $EDC$ tiếp xúc với nhau.

**Lời giải.** (h.8)

*Nhận xét 1.* Cho tam giác $ABC$ không cân, $AF$ là đường đối trung của tam giác $ABC$. $E$ là trung điểm của đoạn $BC$. Khi đó đường tròn ngoại tiếp các tam giác $ABC$ và $AEF$ tiếp xúc với nhau.

*Nhận xét 2.* Cho tam giác $ABC$ có đường đối trung $AP$. Một đường tròn $(O)$ qua $B, C$ cắt $AB, AC$ lần lượt tại $D, E$. Khi đó $AP$ đi qua trung điểm của $DE$.

Bạn đọc tự chứng minh hai nhận xét này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h8.svg' | relative_url }}" alt="Hình 8 — Thí dụ 7">
  <figcaption>Hình 8</figcaption>
</figure>

Trở lại bài toán trên. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. $X$ là giao điểm của $AD$ và $BC$; $Y$ là giao điểm của $AB$ và $CD$; $Z$ là giao điểm thứ hai của hai đường tròn ngoại tiếp các tam giác $ABE$ và $CDE$. Dễ thấy ba điểm $E, Y, Z$ thẳng hàng.

Vì $(ZA, ZD) \equiv (ZA, ZE) + (ZE, ZD) \equiv (BA, BD) + (CE, CD) \equiv (OA, OD) \pmod{\pi}$, nên tứ giác $ADOZ$ nội tiếp đường tròn. Khi đó

$$(ZO, ZY) \equiv (ZO, ZD) + (ZD, ZY) \equiv (AO, AD) + (ZD, ZE) \equiv (AO, AD) + (CD, CE) \equiv \frac{\pi}{2} \pmod{\pi}.$$

Suy ra $O, M, N, Y, Z$ cùng nằm trên đường tròn đường kính $OY$. Theo định lí Brocard, ta có: $O$ là trực tâm tam giác $EXY$. Vì $\widehat{OZY} = 90^\circ$ nên ba điểm $O, X, Z$ thẳng hàng.

Ta có $\dfrac{PD}{PC} = \dfrac{BD^2}{AC^2} = \dfrac{XD^2}{XC^2}$. Do đó $XP$ là đường đối trung của $\triangle XCD$.

Theo nhận xét 2, $P$ nằm trên đường thẳng $NX$.

Vì $E, H, X, Z$ nằm trên một đường tròn và $H$ là trực tâm tam giác $OXY$ nên $\widehat{XHZ} = \widehat{XEZ} = \widehat{YOZ} = \widehat{YMZ}$. Suy ra $Z$ thuộc đường tròn ngoại tiếp $\triangle HMP$. Vì $Z$ là tâm của phép quay biến $AC$ thành $BD$ nên $\dfrac{PD}{PC} = \dfrac{BD^2}{AC^2} = \dfrac{ZD^2}{ZC^2}$. Do đó $ZP$ là đường đối trung trong $\triangle ZCD$.

Từ nhận xét 1 ta thấy đường tròn ngoại tiếp tứ giác $HMPZ$ tiếp xúc với đường tròn ngoại tiếp tứ giác $EDCZ$ tại $Z$. Điều phải chứng minh.

---

### Thí dụ 8 *(IMO Shortlist 2005)*
Cho tam giác $ABC$ nhọn không cân nội tiếp đường tròn $(O)$ có trực tâm $H$. $M$ là trung điểm của $BC$. Gọi $D, E$ nằm trên $AB, AC$ sao cho $AE = AD$ và $D, H, E$ thẳng hàng. Chứng minh rằng $HM$ vuông góc với dây cung chung của hai đường tròn $(O)$ và $(ADE)$.

**Lời giải.** (h.9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h9.svg' | relative_url }}" alt="Hình 9 — Thí dụ 8">
  <figcaption>Hình 9</figcaption>
</figure>

Gọi $F$ là giao điểm thứ hai của đường tròn $(O)$ và đường tròn đường kính $AH$.

Gọi $G = CH \cap AB,\; K = BH \cap AC$. Dễ thấy $H, M, F$ thẳng hàng và $HM \perp AF$. Do $\widehat{GDH} = \widehat{KEH}$ (Do tam giác $ADE$ cân), $\widehat{DGH} = \widehat{EKH} = 90^\circ$ nên $\widehat{GHD} = \widehat{KHE}$. Suy ra $HD$ là phân giác của góc $\widehat{GHB}$. Khi đó:

$$\frac{DG}{BD} = \frac{HG}{HB} = \frac{HK}{HC} = \frac{EK}{EC} \Rightarrow \frac{DG}{EK} = \frac{BD}{EC} = \frac{BG}{CK} \qquad (1)$$

Lại có $\widehat{FGA} = \widehat{FKA} \Rightarrow \widehat{FGB} = \widehat{FKC}$ và $\widehat{FBA} = \widehat{FCK}$ nên $\triangle FGB \sim \triangle FKC$ (g.g) $\Rightarrow \dfrac{BG}{CK} = \dfrac{FG}{FK}$ $(2)$.

Từ $(1), (2)$ có: $\dfrac{DG}{EK} = \dfrac{FG}{FK} \Rightarrow \dfrac{GD}{GF} = \dfrac{KE}{KF}$. Điều này dẫn tới $\triangle FGD \sim \triangle FKE \Rightarrow \widehat{FDA} = \widehat{FEA}$. Khi đó tứ giác $FDEA$ nội tiếp. Điều này suy ra $FA$ là dây cung chung của hai đường tròn $(O)$ và $(ADE)$.

---

### Thí dụ 9
Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. $E$ là giao điểm của $AC$ với $BD$. $P$ là điểm bất kì nằm trong tứ giác $ABCD$, $X, Y, Z, T$ lần lượt là tâm các đường tròn $(ABP), (BCP), (CDP), (DAP)$. Chứng minh rằng $XZ, YT, OE$ đồng quy.

**Lời giải.** (h.10)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/brocard-h10.svg' | relative_url }}" alt="Hình 10 — Thí dụ 9">
  <figcaption>Hình 10</figcaption>
</figure>

Gọi $F$ là giao điểm thứ hai của hai đường tròn $(Y), (T)$. $G$ là giao điểm thứ hai của hai đường tròn $(X)$ và $(Z)$. Khi đó $PF, PG$ lần lượt là trục đẳng phương của các cặp đường tròn $((Y), (T))$ và $((X), (Z))$. Ta có $XZ, YT$ lần lượt là các đường trung trực của các đoạn $PG, PF$. Gọi $H$ là giao điểm của $XZ$ và $YT$. Khi đó tam giác $PFG$ nội tiếp đường tròn $(H)$.

Gọi $R = AB \cap CD;\; Q = AD \cap BC$.

Theo định lí Brocard thì $O$ là trực tâm tam giác $ERQ$. Khi đó $OE \perp RQ$ $(1)$.

Vì $\overline{RA} \cdot \overline{RB} = \overline{RD} \cdot \overline{RC}$ nên $R$ thuộc trục đẳng phương của hai đường tròn $(X), (Z)$. Suy ra $R, P, G$ thẳng hàng và $\overline{RA} \cdot \overline{RB} = \overline{RP} \cdot \overline{RG}$. Vậy $R$ thuộc trục đẳng phương của hai đường tròn $(O)$ và $(H)$.

Tương tự $Q$ thuộc trục đẳng phương của hai đường tròn $(O)$ và $(H)$. Do đó $QR$ chính là trục đẳng phương của hai đường tròn $(O)$ và $(H)$. Vậy $OH \perp RQ$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $O, H, E$ thẳng hàng. Tức là $XZ, YT, OE$ đồng quy (đpcm).

---

## III. Một số bài tập tự luyện

1. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. $E$ là giao điểm của $AC$ và $BD$, $F$ là giao điểm của $AB$ và $CD$. Đường thẳng $EF$ cắt bốn đường tròn $(EBC), (EAD), (FBC), (FAD)$ lần lượt tại $G, H, P, Q$. Chứng minh rằng $OH = OG,\; OP = OQ$.
2. Cho $\triangle ABC$ vuông tại $C$, $D$ là hình chiếu của $C$ lên $AB$. $X$ là điểm trên đoạn $CD$. $K$ là điểm trên đoạn $AX$ sao cho $BK = BC$. Tương tự, $L$ là điểm trên đoạn $BX$ sao cho $AL = AC$. Đường tròn $(DKL)$ cắt đường thẳng $AB$ tại điểm thứ hai $T$. Chứng minh rằng $\widehat{ACT} = \widehat{BCT}$.
3. Cho $\triangle ABC$. Dựng phía ngoài $\triangle ABC$ các $\triangle APB, \triangle ACQ$ cân tại $A$ sao cho $\widehat{BAP} = \widehat{CAQ}$. $R$ là giao điểm của $BQ$ và $CP$. $O$ là tâm đường tròn $(BRC)$. Chứng minh rằng $AO \perp PQ$.
4. Cho đường tròn tâm $O$ và một điểm $E$ cố định nằm trong đường tròn đó. Qua $E$ vẽ hai dây cung thay đổi $AC$ và $BD$. Gọi $P = AD \cap BC;\; Q = AB \cap CD$. Vẽ đường tròn đường kính $PQ$ cắt $(O)$ tại hai điểm $M, N$. Chứng minh rằng khi hai dây cung thay đổi quanh $E$ thì tâm đường tròn ngoại tiếp $\triangle OMN$ luôn nằm trên một đường thẳng cố định.
5. *(Trại hè Hùng Vương lần XI – Khối 11 năm 2015).* Cho $\triangle ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Các đường cao $BE, CF$ cắt nhau tại $H$ ($E \in AC, F \in AB$). Đường thẳng $EF$ cắt $BC$ tại $G$. Lấy điểm $T$ trên $(O)$ sao cho $\widehat{ATH} = 90^\circ$. Đường tròn ngoại tiếp $\triangle GTO$ cắt $EF$ tại $K$ ($K$ khác $G$). Chứng minh rằng:
   a) Ba điểm $G, T, A$ thẳng hàng.
   b) $OK \perp AT$.
