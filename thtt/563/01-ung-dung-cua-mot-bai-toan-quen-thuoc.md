---
layout: thtt_article
title: "Ứng dụng của một bài toán quen thuộc"
slug: "01-ung-dung-cua-mot-bai-toan-quen-thuoc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 563
month: 5
year: 2024
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/563/01-ung-dung-cua-mot-bai-toan-quen-thuoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong quá trình giải toán nếu biết liên tưởng đến những kết quả quen thuộc sẽ giúp cho người học giải quyết được bài toán một cách dễ dàng hơn. Chúng ta xét bài toán quen thuộc sau:

**Bài toán 1.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Gọi $M, H$ lần lượt là trung điểm của cạnh $BC$, trực tâm tam giác $ABC$. Chứng minh rằng $AH = 2OM$.*

**Lời giải** *(h.1)*. Vẽ đường kính $AD$ của đường tròn $(O)$, ta có $\widehat{ACD} = \widehat{ABD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow CD \perp AC$ và $BD \perp AB$.

Vì $H$ là trực tâm của $\triangle ABC$ nên $BH \perp AC$ và $CH \perp AB$.

Từ đó suy ra $BH \parallel CD$ và $CH \parallel BD$ nên tứ giác $BHCD$ là hình bình hành. Mà $M$ là trung điểm của cạnh $BC$ nên $M$ cũng là trung điểm của $HD$, do đó $OM$ là đường trung bình của $\triangle AHD$. Suy ra $AH = 2OM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1 — Tam giác nhọn ABC nội tiếp đường tròn (O), trực tâm H, trung điểm M của BC">
  <figcaption>Hình 1</figcaption>
</figure>

Chúng ta sẽ vận dụng bài toán 1 để giải một số bài toán sau đây:

**Bài toán 2.** *Cho hình bình hành $ABCD$ có đường chéo $AC$ lớn hơn đường chéo $BD$. Gọi $M, N$ lần lượt là hình chiếu vuông góc của $B$ trên cạnh $AD$ và $CD$. Cho biết $BD = 10\,\text{cm}$ và $MN = 8\,\text{cm}$. Tính khoảng cách từ điểm $B$ đến trực tâm $P$ của tam giác $BMN$.*

**Nhận xét.** Gọi $O$ là giao điểm của $AC$ và $BD$, ta có $OB = OD$ và $OA = OC$. Vì $OM, ON$ lần lượt là đường trung tuyến ứng với cạnh huyền $BD$ của các tam giác vuông $MBD$ và $NBD$ nên ta có
$$OM = ON = \frac{BD}{2} \Rightarrow OM = ON = OB$$
nên $O$ là tâm đường tròn ngoại tiếp $\triangle BMN$. Kẻ $OX$ vuông góc với $MN$, khi đó theo bài toán 1 ta có:
$$BP = 2OX = 2\sqrt{OM^2 - MX^2} = 2\sqrt{5^2 - 4^2} = 6\,(\text{cm}).$$

Tuy nhiên vì đây là bài toán dành cho đối tượng học sinh lớp 8 nên ta có lời giải đầy đủ như sau:

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2 — Hình bình hành ABCD với hình chiếu M, N của B và trực tâm P của tam giác BMN">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $O$ là giao điểm của $AC$ và $BD$, ta có $OB = OD$ và $OA = OC$. Vì $OM, ON$ lần lượt là đường trung tuyến ứng với cạnh huyền $BD$ của các tam giác vuông $MBD$ và $NBD$ nên ta có:
$$OM = ON = \frac{BD}{2} = 5\,(\text{cm}).$$

Kẻ $OX$ vuông góc với $MN$ ($X \in MN$) $\Rightarrow XM = XN = \dfrac{MN}{2} = 4\,(\text{cm})$. Vì $P$ là trực tâm của $\triangle BMN$ nên $NP \perp BM$ và $MP \perp BN$. Ta có:
$$\begin{cases} NP \perp BM \\ AD \perp BM \end{cases} \Rightarrow MD \parallel PN,$$
tương tự $MP \parallel DN$ nên tứ giác $MPND$ là hình bình hành $\Rightarrow XP = XD \Rightarrow OX$ là đường trung bình của $\triangle BPD$. Suy ra:
$$BP = 2OX = 2\sqrt{OM^2 - MX^2} = 2\sqrt{5^2 - 4^2} = 6\,(\text{cm}).$$

**Bài toán 3.** *Cho đường tròn $(O)$ và dây cung $BC$ cố định ($BC$ không đi qua tâm $O$), điểm $A$ di động trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn và $AB \neq AC$. Chứng minh rằng bán kính đường tròn ngoại tiếp tam giác $EHF$ không đổi.*

*(Với $BE, CF$ là các đường cao cắt nhau tại trực tâm $H$ của $\triangle ABC$.)*

**Lời giải** *(h.3)*. Kẻ $OM \perp BC$ ($M \in BC$), theo bài toán 1 ta có:
$$AH = 2OM.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3 — Đường tròn (O) với dây cung BC cố định và tứ giác nội tiếp AFHE">
  <figcaption>Hình 3</figcaption>
</figure>

Mặt khác, tứ giác $AFHE$ nội tiếp đường tròn đường kính $AH$ nên bán kính đường tròn ngoại tiếp tam giác $EHF$ bằng $\dfrac{AH}{2} = OM$ (không đổi).

**Bài toán 4.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Gọi $D, M, H$ lần lượt là chân đường cao hạ từ $A$, trung điểm của cạnh $BC$ và trực tâm của tam giác $ABC$. Đường tròn tâm $A$ bán kính $AD$ cắt $(O)$ tại $P, Q$. Đường thẳng $PQ$ cắt $AD, AO$ lần lượt tại $F, N$. Đường kính $AK$ của $(O)$ cắt $BC$ tại $E$. Chứng minh rằng:*
a) $EF \parallel DK$;
b) $DO, EF, HK$ đồng quy.

**Lời giải.**
a) Theo tính chất của đường nối tâm ta có $AO \perp PQ$ *(h.4)*. Áp dụng hệ thức lượng vào tam giác vuông $AQK$ ta có:
$$AD^2 = AQ^2 = AN \cdot AK \Rightarrow \frac{AD}{AN} = \frac{AK}{AD}$$
$$\Rightarrow \triangle AND \sim \triangle ADK \text{ (c.g.c)} \Rightarrow \widehat{ADN} = \widehat{AKD}.$$

Mà tứ giác $NFDE$ nội tiếp $\Rightarrow \widehat{ADN} = \widehat{AEF}$. Từ đó suy ra $\widehat{AKD} = \widehat{AEF} \Rightarrow DK \parallel EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4: Đường tròn tâm A bán kính AD cắt (O) tại P, Q">
  <figcaption>Hình 4</figcaption>
</figure>

b) **Cách 1** *(h.4)*. Gọi $I$ là giao điểm của $HK$ và $OD$. Vì $EF \parallel DK$ nên để chứng minh $EF$ đi qua $I$ ta cần chứng minh $IE \parallel DK \Leftrightarrow \dfrac{EK}{OE} = \dfrac{DI}{OI}$.

Thật vậy, vì $OM \parallel HD \Rightarrow \dfrac{DI}{OI} = \dfrac{DH}{OM}$ (1).

Vì $OM \parallel AD \Rightarrow \dfrac{AE}{OE} = \dfrac{AD}{OM} \Rightarrow \dfrac{AE}{2OE} = \dfrac{AD}{2OM}$
$$\Rightarrow \frac{AE - 2OE}{2OE} = \frac{AD - 2OM}{2OM} \Rightarrow \frac{KE}{2OE} = \frac{HD}{2OM}$$
(do $AE - 2OE = AO + OE - 2OE = OK - OE = KE$ và $AD - 2OM = AD - AH = DH$)
$$\Rightarrow \frac{KE}{OE} = \frac{HD}{OM} \quad (2).$$

Từ (1) và (2) suy ra $\dfrac{EK}{OE} = \dfrac{DI}{OI}$.

**Cách 2** *(h.4)*. Gọi $I = KH \cap DO$. Áp dụng định lý Menelaus vào tam giác $ADO$ với ba điểm thẳng hàng $H, I, K$ ta có:
$$\frac{DI}{OI} \cdot \frac{OK}{AK} \cdot \frac{AH}{HD} = 1 \Rightarrow \frac{DI}{OI} \cdot \frac{1}{2} \cdot \frac{AH}{HD} = 1 \Rightarrow \frac{DI}{OI} = \frac{2HD}{AH} = \frac{2HD}{2OM} = \frac{HD}{OM}.$$

Vì $EF \parallel DK$ nên để chứng minh $EF$ đi qua $I$ ta cần chứng minh:
$$IE \parallel DK \Leftrightarrow \frac{EK}{OE} = \frac{DI}{OI} \Leftrightarrow \frac{EK}{OE} = \frac{HD}{OM} \Leftrightarrow \frac{EK + 2OE}{OE} = \frac{HD + 2OM}{OM}$$
$$\Leftrightarrow \frac{OK + OE}{OE} = \frac{HD + AH}{OM} \Leftrightarrow \frac{AE}{OE} = \frac{AD}{OM}$$
(đẳng thức này đúng).

**Bài toán 5.** *Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$ có $AD$ là đường cao và $H$ là trực tâm. Đường kính $AI$ đường tròn $(O)$ cắt đường tròn ngoại tiếp tam giác $BOC$ tại $M$ ($M$ khác $O$). Gọi $N$ là điểm đối xứng với điểm $A$ qua đường thẳng $BC$. Chứng minh rằng $OH$ song song với $MN$.*

**Lời giải** *(h.5)*. Kẻ $OK \perp BC$ ($K \in BC$) và gọi $E$ là giao điểm của $AI$ và $BC$. Khi đó theo bài toán 1 ta có $AH = 2OK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5: Chứng minh OH song song MN">
  <figcaption>Hình 5</figcaption>
</figure>

Vì $OK \parallel AD$ nên $\dfrac{OK}{AD} = \dfrac{OE}{AE}$. Ta có:
$$OH \parallel MN \Leftrightarrow \frac{AH}{AN} = \frac{AO}{AM} \Leftrightarrow \frac{OK}{AD} = \frac{AO}{AM} \Leftrightarrow \frac{OE}{AE} = \frac{AO}{AM}$$
$$\Leftrightarrow \frac{OE}{AE - OE} = \frac{AO}{AM - AO} \Leftrightarrow \frac{OE}{AO} = \frac{AO}{OM} \Leftrightarrow \frac{OE}{BO} = \frac{BO}{OM} \Leftrightarrow \triangle EOB \sim \triangle BOM$$
(kết quả này đúng do hai tam giác này có $\widehat{BOE}$ chung và $\widehat{BMO} = \dfrac{1}{2}\text{sđ}\widehat{BO} = \dfrac{1}{2}\text{sđ}\widehat{CO} = \widehat{OBE}$).

**Bài toán 6.** *Cho tam giác nhọn $ABC$ ($AB \neq AC$) nội tiếp đường tròn $(O)$ có hai đường cao $BE, CF$. Tiếp tuyến của đường tròn $(O)$ tại $A$ cắt đường thẳng $BC$ ở $G$. Đường thẳng đi qua điểm $A$ và song song với $BC$ cắt đường thẳng $EF$ tại điểm $V$. Chứng minh rằng $GV$ vuông góc với trung tuyến $AM$ của tam giác $ABC$.*

**Phân tích 1** *(h.6)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6 (Cách 1): Chứng minh GV vuông góc AM">
  <figcaption>Hình 6</figcaption>
</figure>

Ta có: $AV \perp OM$ và $OA \perp AG \Rightarrow \widehat{VAG} = \widehat{MOA}$ (góc có cạnh tương ứng vuông góc). Vì vậy để chứng minh $VG \perp AM \Leftrightarrow \triangle MOA \sim \triangle VAG$
$$\Leftrightarrow \frac{AV}{AG} = \frac{OM}{OA} \Leftrightarrow \frac{AV}{AG} = \frac{AH}{AI} \quad (\text{do } AH = 2OM \text{ và } AI = 2OA)$$
$$\Leftrightarrow \frac{AV}{AG} = \frac{AE}{AB} \quad \left(\text{do } \triangle AFH \sim \triangle ACI \text{ (g.g) và } \triangle AEB \sim \triangle AFC \text{ (g.g) nên } \frac{AH}{AI} = \frac{AF}{AC} = \frac{AE}{AB}\right)$$
$$\Leftrightarrow \triangle AEV \sim \triangle ABG \text{ (đúng)}.$$

Từ đó ta có lời giải như sau:

**Lời giải. Cách 1** *(h.6)*. Kẻ đường kính $AI$ của đường tròn $(O)$. Gọi $K$ là giao điểm của $EF$ và $GC$; $H$ là giao điểm của $BE$ và $CF$. Theo bài toán 1 ta có $AH = 2OM$.

Tứ giác $BFEC$ nội tiếp đường tròn nên $\widehat{AEF} = \widehat{ABC} = \widehat{AIC}$. Mà $\widehat{AIC} + \widehat{IAC} = 90^\circ \Rightarrow \widehat{AEF} + \widehat{IAC} = 90^\circ \Rightarrow EF \perp OA \Rightarrow EF \parallel AG$.

Ta có: $AV \parallel BC \Rightarrow \widehat{VAC} = \widehat{ACB} = \widehat{GAB} \Rightarrow \widehat{VAG} = 2\widehat{ACB} + \widehat{BAC}$.

Mà $\widehat{MOA} = \widehat{BOA} + \widehat{MOB} = 2\widehat{ACB} + \widehat{BAC}$, từ đó suy ra $\widehat{VAG} = \widehat{MOA}$ (1).

Xét tam giác $\triangle AEV$ và $\triangle ABG$ có: $\widehat{EAV} = \widehat{ACB} = \widehat{BAG}$; $\widehat{AEF} = \widehat{ABC} \Rightarrow \widehat{AEV} = \widehat{ABG}$
$$\Rightarrow \triangle AEV \sim \triangle ABG \text{ (g.g)} \Rightarrow \frac{AV}{AG} = \frac{AE}{AB} \quad (2).$$

Do $\triangle AFH \sim \triangle ACI$ (g.g) và $\triangle AEB \sim \triangle AFC$ (g.g) nên $\dfrac{AH}{AI} = \dfrac{AF}{AC} = \dfrac{AE}{AB}$ (3).

Từ (2) và (3) suy ra:
$$\frac{AV}{AG} = \frac{AH}{AI} = \frac{2OM}{2OA} = \frac{OM}{OA} \quad (4).$$

Từ (1) và (4) suy ra: $\triangle MOA \sim \triangle VAG$ (c.g.c)
$$\Rightarrow \widehat{AVG} = \widehat{OMA} = \widehat{HAM} \Rightarrow \widehat{AVG} + \widehat{VAM} = \widehat{HAM} + \widehat{VAM} = 90^\circ \Rightarrow AM \perp VG.$$

**Phân tích 2** *(h.7)*. Gọi $K$ là giao điểm của hai đường thẳng $EF$ và $BC$; $H$ là giao điểm của $BE$ và $CF$, khi đó ta có $KH \perp AM$. Gọi $P, J$ lần lượt là giao điểm của $GV$ với $AK$ và $AH$. Vì tứ giác $AVKG$ là hình bình hành nên $PA = PK$. Do đó $GV \perp AM \Leftrightarrow PJ \parallel KH \Leftrightarrow JA = JH$. Từ đó ta có cách giải khác như sau:

**Cách 2** *(h.7)*. Gọi $K$ là giao điểm của $EF$ và $GC$; $H$ là giao điểm của $BE$ và $CF$; $J$ là trung điểm của $AH$, ta có tứ giác $AJMO$ là hình bình hành $JM \parallel OA \Rightarrow JM \perp AG$. Xét $\triangle AGM$ có $AH \perp GM$ và $JM \perp AG$ nên $J$ là trực tâm của $\triangle AGM$ do đó $GJ \perp AM$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7 — Bài toán 6 (Cách 2)">
  <figcaption>Hình 7</figcaption>
</figure>

Gọi $P$ là giao điểm hai đường chéo của hình bình hành $AGKV$, ta có $PJ$ là đường trung bình của $\triangle AKH \Rightarrow PJ \parallel KH$.

Kẻ đường kính $AI$ của đường tròn $(O)$. Khi đó ta có ba điểm $I, M, H$ thẳng hàng (2).

Gọi $N$ là giao điểm thứ hai của đường tròn $(O)$ với đường thẳng $AK$, ta có:
$$KN \cdot KA = KB \cdot KC = KF \cdot KE$$
nên $ANFE$ là tứ giác nội tiếp. Mà $AFHE$ cũng là tứ giác nội tiếp nên năm điểm $A, N, F, H, E$ cùng thuộc một đường tròn, suy ra:
$$\widehat{ANH} = \widehat{AFH} = 90^\circ \Rightarrow NH \perp AK \quad (3).$$

Ta lại có $\widehat{ANI} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow AN \perp NI$ (4). Từ (3) và (4) suy ra ba điểm $N, H, I$ thẳng hàng (5).

Từ (2) và (5) suy ra bốn điểm $I, M, H, N$ thẳng hàng $\Rightarrow MH \perp AK$.

Xét $\triangle MKH$ có $MH \perp AK$ và $AH \perp KM$ nên $H$ là trực tâm của $\triangle MKH \Rightarrow KH \perp AM \Rightarrow PJ \perp AM$ (do $PJ \parallel KH$) (6).

Từ (1) và (6) suy ra ba điểm $G, P, J$ thẳng hàng. Mà $P$ là trung điểm của $GV$ nên bốn điểm $G, P, J, V$ thẳng hàng. Do đó $GV \perp AM$.

**Bài toán 7.** *Cho tam giác nhọn $ABC$ ($AB \neq AC$) nội tiếp đường tròn $(O)$ có các đường cao $BE, CF$ cắt nhau tại $H$. Gọi $M$ là trung điểm của $BC$ và $K$ là hình chiếu vuông góc của $H$ trên $AM$. Tiếp tuyến tại $A$ của đường tròn $(O)$ cắt đường thẳng $BC$ tại $S$. Chứng minh tứ giác $BHKC$ nội tiếp và $SK$ là tiếp tuyến của đường tròn ngoại tiếp tứ giác $BHKC$.*

**Lời giải** *(h.8)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-8.svg' | relative_url }}" alt="Hình 8 — Bài toán 7: Tứ giác BHKC nội tiếp và tiếp tuyến SK">
  <figcaption>Hình 8</figcaption>
</figure>

Gọi $I$ là trung điểm của $AH$, $J$ là giao điểm của $SI$ và $AM$. Ta có các tam giác $IEA$ và $MEC$ lần lượt cân tại $I$ và $M$, do đó:
$$\widehat{IEA} + \widehat{MEC} = \widehat{IAE} + \widehat{MCE} = 90^\circ \Rightarrow IE \perp EM$$
nên $ME$ là tiếp tuyến của đường tròn $(I)$ ngoại tiếp tứ giác $AEHF \Rightarrow MB^2 = ME^2 = MK \cdot MA \Rightarrow \dfrac{MB}{MA} = \dfrac{MK}{MB} \Rightarrow \triangle BMA \sim \triangle KMB$ (c.g.c)
$$\Rightarrow \widehat{MBK} = \widehat{MAB} = \widehat{KHC}$$
nên tứ giác $BHKC$ nội tiếp đường tròn.

Theo bài toán 1 ta có $AH = 2OM \Rightarrow AI = OM$ nên tứ giác $AIMO$ là hình bình hành $\Rightarrow MI \parallel OA \Rightarrow MI \perp SA$ (do $OA \perp SA$). Xét $\triangle SAM$ có $AH \perp BC$ và $MI \perp SA$ nên $I$ là trực tâm của $\triangle SAM \Rightarrow SI \perp AM \Rightarrow SI \parallel HK \Rightarrow JA = JK \Rightarrow SJ$ là đường trung trực của $AK \Rightarrow SA = SK \Rightarrow SK^2 = SA^2 = SB \cdot SC$. Từ đó suy ra $SK$ là tiếp tuyến của đường tròn ngoại tiếp tứ giác $BHKC$.

**Bài toán 8.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Gọi $H$ là trực tâm và $AD$ là đường cao của tam giác $ABC$. Gọi $M$ là trung điểm của $BC$. Đường tròn đường kính $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $Q$. Đường tròn đường kính $HQ$ cắt đường tròn $(O)$ tại điểm thứ hai là $K$. Gọi $T, Y$ lần lượt là trung điểm các đoạn thẳng $QH$ và $AH$.*
a) *Chứng minh ba điểm $Q, H, M$ thẳng hàng.*
b) *Đường thẳng qua $H$ vuông góc với $HM$ cắt $BC$ tại $X$. Chứng minh rằng $\triangle THX \sim \triangle TYO$ và $XK$ là tiếp tuyến của đường tròn đường kính $QH$.*
c) *Gọi $U$ là trung điểm của $AQ$, $MU$ cắt $QK$ tại $N$. Chứng minh rằng $DKNM$ là tứ giác nội tiếp.*

**Lời giải** *(h.9)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-01-9.svg' | relative_url }}" alt="Hình 9 — Bài toán 8: Tứ giác nội tiếp DKNM">
  <figcaption>Hình 9</figcaption>
</figure>

a) Vẽ đường kính $AE$ của đường tròn $(O)$, theo lời giải ở cách 2 bài toán 6 ta dễ dàng chứng minh được ba điểm $E, M, H$ thẳng hàng.

Mặt khác: $\widehat{AQE} = \widehat{AQH} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) nên ba điểm $E, H, Q$ thẳng hàng. Từ đó suy ra ba điểm $M, H, Q$ thẳng hàng.

b) Ta có $OY \perp QA$ (tính chất của đường nối tâm); $TY \parallel QA$ (do $TY$ là đường trung bình của $\triangle AQH$) nên $TY \perp OY$. Theo bài toán 1, ta có: $OM = \dfrac{AH}{2}, OM \parallel AH$ nên tứ giác $OMHY$ là hình bình hành $\Rightarrow OY = HM$. Do đó:
$$\triangle THX \sim \triangle TYO \Leftrightarrow \frac{TY}{TH} = \frac{YO}{HX} \Leftrightarrow \frac{QA}{QH} = \frac{HM}{HX} \Leftrightarrow \triangle AQH \sim \triangle MHX$$
(điều này đúng).

Vì $\triangle THX \sim \triangle TYO \Rightarrow \widehat{YTO} = \widehat{HTX}$, mà $\widehat{YTO} + \widehat{HTO} = 90^\circ$ nên $\widehat{HTX} + \widehat{HTO} = 90^\circ \Rightarrow OT \perp XT \Rightarrow KH \perp XT$ (do $KH$ và $OT$ cùng vuông góc với $KQ$ nên $OT \parallel KH$) nên $XT$ là đường trung trực của $KH \Rightarrow \widehat{XKT} = \widehat{XHT} = 90^\circ \Rightarrow XK$ là tiếp tuyến của đường tròn đường kính $QH$.

c) Gọi $I$ là giao điểm của $XM$ và $TO$, ta có $TY \parallel AH$ và $TY = \dfrac{AH}{2}$ nên tứ giác $OMTU$ là hình bình hành nên $I$ là trung điểm của $UM \Rightarrow QI = \dfrac{UM}{2}$. Mà $OT$ là đường trung trực của $KQ$ nên ta có $IK = IQ = \dfrac{UM}{2} \Rightarrow \triangle UKM$ vuông tại $K$, suy ra tứ giác $UQKM$ nội tiếp đường tròn.

Ta có:
$$\widehat{XKM} + \widehat{HKM} = \widehat{XKH} = \frac{1}{2}\text{sđ}\widehat{KH} = \widehat{KQH} = \widehat{KNM} + \widehat{QMN} = \widehat{KNM} + \widehat{QKU} = \widehat{KNM} + \widehat{HKM}$$
(do $90^\circ = \widehat{HKM} + \widehat{HKU} = \widehat{HKU} + \widehat{QKU} \Rightarrow \widehat{HKM} = \widehat{QKU}$)
$$\Rightarrow \widehat{XKM} = \widehat{KNM} \quad (1).$$

Ta lại có: $XK^2 = XH^2 = XD \cdot XM \Rightarrow \dfrac{XK}{XD} = \dfrac{XM}{XK} \Rightarrow \triangle KXD \sim \triangle MXK$ (c.g.c)
$$\Rightarrow \widehat{XKM} = \widehat{XDK} \quad (2).$$

Từ (1) và (2) suy ra $\widehat{KNM} = \widehat{XDK}$ nên $DKNM$ là tứ giác nội tiếp.
