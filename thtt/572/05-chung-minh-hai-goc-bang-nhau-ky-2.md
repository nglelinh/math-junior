---
layout: thtt_article
title: "Chứng minh hai góc bằng nhau (kỳ 2)"
slug: "chung-minh-hai-goc-bang-nhau-ky-2"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 572
month: 2
year: 2025
magazine_pages: "19–22"
pages: "19–22"
lang: vi
permalink: /thtt/572/chung-minh-hai-goc-bang-nhau-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

**Bài 9 (Lớp 9).** *Từ điểm $A$ nằm bên ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $AB, AC$ với đường tròn $(O)$ ($B, C$ là hai tiếp điểm).*
*a) Chứng minh tứ giác $ABOC$ là tứ giác nội tiếp.*
*b) Vẽ đường kính $BD$ của đường tròn $(O)$. Gọi $E$ là giao điểm thứ hai của đường thẳng $AD$ và đường tròn $(O)$. Đường thẳng $BC$ và đường thẳng $AO$ cắt nhau tại $H$. Chứng minh $AB^2 = AE \cdot AD = AH \cdot AO$ và $\widehat{HDO} = \widehat{HBE}$.*
*c) Lấy điểm $M$ thuộc tia đối của tia $CB$. Gọi $N$ là chân đường vuông góc kẻ từ điểm $M$ đến đường thẳng $AB$. Chứng minh đường thẳng $BE$ đi qua trung điểm của đoạn thẳng $MN$.*

*(Đề tuyển sinh lớp 10 THPT, TP. Hà Nội, năm học 2024–2025)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig13.svg' | relative_url }}" alt="Hình 13 — Bài 9">
  <figcaption>Hình 13</figcaption>
</figure>

*Lời giải (h.13).*
a) Gọi $K$ là trung điểm của $AO$. Vì $AB, AC$ là các tiếp tuyến của đường tròn $(O)$ nên $OB \perp AB$, $OC \perp AC$. Ta có $BK, CK$ là các đường trung tuyến ứng với cạnh huyền $AO$ của các tam giác vuông $BAO$ và $CAO \Rightarrow KB = KC = \dfrac{AO}{2} = KA = KO$ nên tứ giác $ABOC$ là tứ giác nội tiếp.

b) Ta có $\triangle OBC$ cân tại $O$ có $OA$ là tia phân giác của $\widehat{BOC}$ (theo tính chất của hai tiếp tuyến cắt nhau) nên $OA \perp BC$; $\triangle HAB \sim \triangle BAO$ (g.g) $\Rightarrow \dfrac{AB}{AO} = \dfrac{AH}{AB} \Rightarrow AB^2 = AH \cdot AO$ (1).

Ta có $\widehat{BED} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) và $\widehat{ABD} = 90^\circ$ (do $OB \perp AB$) nên $\triangle ABD \sim \triangle AEB$ (g.g) $\Rightarrow \dfrac{AB}{AE} = \dfrac{AD}{AB} \Rightarrow AB^2 = AD \cdot AE$ (2).

Từ (1) và (2) suy ra $AB^2 = AE \cdot AD = AH \cdot AO$.

Ta có $\triangle HOB \sim \triangle BOA$ (g.g) $\Rightarrow \dfrac{OH}{OB} = \dfrac{OB}{OA} \Rightarrow OB^2 = OH \cdot OA \Rightarrow OD^2 = OH \cdot OA \Rightarrow \dfrac{OD}{OH} = \dfrac{OA}{OD} \Rightarrow \triangle DOH \sim \triangle AOD$ (c.g.c) $\Rightarrow \widehat{HDO} = \widehat{DAO}$ (3).

Dễ thấy bốn điểm $A, B, H, E$ cùng thuộc đường tròn có đường kính là $AB$ nên $ABHE$ là tứ giác nội tiếp $\Rightarrow \widehat{EBH} = \widehat{DAO}$ (4).

Từ (3) và (4) suy ra $\widehat{HDO} = \widehat{HBE}$.

c) *Cách 1.* Kẻ $CP \perp AB$ ($P \in AB$), gọi $I$ là giao điểm của $CP$ và $BE$. Vì $ABHE$ là tứ giác nội tiếp nên ta có $\widehat{EIC} = \widehat{PIB} = 90^\circ - \widehat{ABE} = 90^\circ - \widehat{AHE} = \widehat{EHC}$. Xét tứ giác có $\widehat{EIC} = \widehat{EHC} \Rightarrow \widehat{BHI} = \widehat{BEC} = 180^\circ - \widehat{BDC} = 180^\circ - \widehat{ABH} \Rightarrow \widehat{BHI} + \widehat{ABH} = 180^\circ \Rightarrow AB \parallel IH$. Xét tam giác $BPC$ có $HB = HC$ và $AB \parallel IH \Rightarrow IC = IP$. Nên theo bổ đề hình thang suy ra $BE$ đi qua trung điểm của đoạn thẳng $MN$.

*Cách 2.* Vì $CP \parallel BD \Rightarrow \widehat{ICB} = \widehat{CBD} = \widehat{CED}$. Mà $\widehat{CDE} = \widehat{CBI}$ nên $\triangle CIB \sim \triangle ECD$ (g.g) $\Rightarrow \dfrac{CI}{EC} = \dfrac{IB}{CD}$.

Tương tự: $\triangle PIB \sim \triangle EBD$ (g.g) $\Rightarrow \dfrac{EB}{PI} = \dfrac{BD}{IB}$.

Từ đó suy ra $\dfrac{CI}{EC} \cdot \dfrac{EB}{PI} = \dfrac{IB}{CD} \cdot \dfrac{BD}{IB}$ hay $\dfrac{CI}{PI} = \dfrac{BD \cdot EC}{CD \cdot EB}$ (5).

Mặt khác, dễ chứng minh $BE \cdot CD = BD \cdot CE$ (6).

Từ (5) và (6) suy ra $\dfrac{CI}{PI} = 1 \Rightarrow CI = PI$. Theo bổ đề hình thang suy ra $BE$ đi qua trung điểm của đoạn thẳng $MN$.

**Bài 10 (Lớp 9).** *Từ điểm $A$ nằm bên ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm), $AO$ cắt $BC$ tại $K$.*
*a) Chứng minh $ABOC$ là tứ giác nội tiếp và $AO$ là đường trung trực của đoạn thẳng $BC$.*
*b) Gọi $P$ là điểm bất kì thuộc $(O)$ sao cho $BO$ nằm giữa hai tia $BP$ và $BC$, $H$ là chân đường vuông góc kẻ từ $B$ xuống $PC$, $M$ là trung điểm của $BH$ và $PM$ cắt $(O)$ tại $Q$ (khác $P$). Chứng minh $\widehat{QMK} = \widehat{QCA}$.*
*c) Chứng minh $\widehat{AQC} = 90^\circ$ và $AC = 2R \cdot \tan\widehat{CPQ}$.*

*(Đề tuyển sinh lớp 10 THPT, TP. Hồ Chí Minh, năm học 2024–2025)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig14.svg' | relative_url }}" alt="Hình 14 — Bài 10">
  <figcaption>Hình 14</figcaption>
</figure>

*Hướng dẫn giải câu b, c (h.14).*
b) Ta có $KM$ là đường trung bình của $\triangle CHB \Rightarrow KM \parallel CH \Rightarrow \widehat{QMK} = \widehat{QPC} = \dfrac{1}{2}\text{sđ}\,\overparen{QC} = \widehat{QBC} = \widehat{QCA}$.

c) Xét tứ giác $BQKM$ có $\widehat{QMK} = \widehat{QBC}$ nên $90^\circ - \widehat{AKQ} = \widehat{QKB} = \widehat{QMB} = \widehat{HMP} = 90^\circ - \widehat{QPC} = 90^\circ - \widehat{QCA} \Rightarrow \widehat{AKQ} = \widehat{QCA}$.

Xét tứ giác $AQKC$ có $\widehat{AKQ} = \widehat{QCA}$ nên $\widehat{AQC} = \widehat{AKC} = 90^\circ$. Kéo dài $AQ$ cắt đường tròn $(O)$ tại điểm thứ hai là $D \Rightarrow \widehat{CQD} = 90^\circ \Rightarrow CD$ là đường kính của đường tròn $(O) \Rightarrow AC = CD \cdot \tan\widehat{CDA} = 2R \cdot \tan\widehat{CPQ}$.

**Bài 11 (Lớp 9).** *Cho tam giác $ABC$ nhọn có $AB < BC < AC$ nội tiếp đường tròn $(O)$, hai đường cao $BE$ và $CF$ cắt nhau tại $H$, $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $G$; $GE$ cắt đường tròn $(O)$ tại điểm thứ hai là $I$. Gọi $J$ là giao điểm của $BI$ và $EF$, $K$ là giao điểm của $OA$ và $EF$.*
*a) Chứng minh $HF \cdot CE \cdot BC = HC \cdot BF \cdot EF$.*
*b) Chứng minh $JE = JF$ và $DK \parallel HJ$.*
*c) Gọi $P, Q$ lần lượt là các điểm đối xứng với $O$ qua $CF$ và $BE$; $N$ là trung điểm của $PQ$. Chứng minh rằng $NJ \perp EF$.*

*(Đề tuyển sinh vào lớp 10 THPT chuyên Phan Bội Châu, Nghệ An, năm học 2024–2025)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig15.svg' | relative_url }}" alt="Hình 15 — Bài 11 câu a, b">
  <figcaption>Hình 15</figcaption>
</figure>

*Hướng dẫn giải (h.15).*
a) Dễ thấy tứ giác $BFEC$ nội tiếp nên $\widehat{BEF} = \widehat{BCF}$, suy ra:
$$\triangle HEF \sim \triangle HCB \text{ (g.g)} \Rightarrow \frac{HF}{HB} = \frac{EF}{CB}.$$
Mặt khác $\triangle FHB \sim \triangle EHC$ (g.g) $\Rightarrow \dfrac{HB}{HC} = \dfrac{BF}{CE}$.
Từ đó suy ra $\dfrac{HF}{HB} \cdot \dfrac{HB}{HC} = \dfrac{EF}{CB} \cdot \dfrac{BF}{CE} \Rightarrow HF \cdot CE \cdot BC = HC \cdot BF \cdot EF$.

b) Ta có $\widehat{GCB} = \widehat{GAB} = 90^\circ - \widehat{ABC} = \widehat{FCB} \Rightarrow \triangle DCH = \triangle DCG$ (g.c.g) $\Rightarrow DH = GD$.
Dễ thấy các tứ giác $AEHF$ và $AEDB$ nội tiếp nên $\widehat{ABE} = \widehat{ADE}$, $\widehat{HEF} = \widehat{HAF} = \widehat{DEB} \Rightarrow \triangle BEF \sim \triangle DEH$ (g.g) $\Rightarrow \dfrac{EF}{EH} = \dfrac{BF}{DH}$ (1).
Dễ thấy các tứ giác $CDHE$ và $BCEF$ nội tiếp nên $180^\circ - \widehat{ACB} = \widehat{BFE} = \widehat{GHE}$. Mà $\widehat{FBJ} = \widehat{HGE}$ nên $\triangle BFJ \sim \triangle GHE$ (g.g) $\Rightarrow \dfrac{FJ}{HE} = \dfrac{BF}{GH} = \dfrac{1}{2} \cdot \dfrac{BF}{DH}$ (2).
Từ (1) và (2) suy ra $\dfrac{FJ}{HE} = \dfrac{1}{2} \cdot \dfrac{EF}{EH} \Rightarrow EF = 2 \cdot FJ \Rightarrow JE = JF$.

Gọi $M$ là trực tâm của tam giác $AEF \Rightarrow EM \parallel FH$ và $FM \parallel HE$ nên $EMFH$ là hình bình hành $\Rightarrow J$ là trung điểm của $HM$. Ta có $\widehat{AHB} = 180^\circ - \widehat{ACB} = 180^\circ - \widehat{AFE} = \widehat{AME}$ và $\widehat{AEM} = 90^\circ - \widehat{BAC} = \widehat{ABH} \Rightarrow \triangle AEM \sim \triangle ABH$ (g.g) $\Rightarrow \dfrac{AM}{AH} = \dfrac{AE}{AB}$. Vì $\triangle AEM \sim \triangle ABH$ (g.g) $\Rightarrow \widehat{OAE} = \widehat{BAD}$, mà $\widehat{AEF} = \widehat{ABC}$ nên $\triangle AKE \sim \triangle ADB$ (g.g) $\Rightarrow \dfrac{AK}{AD} = \dfrac{AE}{AB}$. Từ đó suy ra $\dfrac{AM}{AH} = \dfrac{AK}{AD} \Rightarrow HM \parallel DK \Rightarrow HJ \parallel DK$.

c) *Cách 1 (h.16).* Ta dễ dàng chứng minh được:
$$\widehat{EHC} = \frac{\widehat{PHQ}}{2} = \widehat{NHQ} \Rightarrow \widehat{NHE} = \widehat{NHQ} - \widehat{QHE} = \widehat{EHC} - \widehat{OHE} = \widehat{OHC} \quad (3).$$
Ta có $\triangle NHQ \sim \triangle EHC$ (g.g) $\Rightarrow \dfrac{NH}{HE} = \dfrac{HQ}{HC} = \dfrac{HO}{HC}$ (4).
Từ (3) và (4) suy ra $\triangle NHE \sim \triangle OHC$ (c.g.c) $\Rightarrow \dfrac{NE}{OC} = \dfrac{HE}{HC}$.
Tương tự: $\triangle NHF \sim \triangle OHB$ (c.g.c) $\Rightarrow \dfrac{NF}{OB} = \dfrac{HF}{HB}$.
Từ đó suy ra $\dfrac{NE}{OC} = \dfrac{NF}{OB} \Rightarrow NE = NF$ (do $\triangle HEF \sim \triangle HCB \Rightarrow \dfrac{HE}{HC} = \dfrac{HF}{HB}$). Kết hợp với $JE = JF$ ta suy ra $NJ \perp EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig16.svg' | relative_url }}" alt="Hình 16 — Bài 11 câu c">
  <figcaption>Hình 16</figcaption>
</figure>

*Cách 2 (h.16).* Gọi $T, Z$ lần lượt là giao điểm thứ hai của $BE$ và $CF$ với đường tròn $(O)$. Khi đó ta chứng minh được $\triangle EAZ = \triangle EAH$ và $\triangle FAH = \triangle FAT$ nên ta có $AZ = AH = AT$. Gọi $X, Y$ lần lượt là trung điểm của $AC$ và $AB$; $L$ là giao điểm của $OQ$ và $BE$; $R$ là giao điểm của $OP$ và $CF$. Dễ thấy $OLNR$ là hình bình hành và $OLEX$ là hình chữ nhật nên $NR = OL = EX$. Mà $NR \parallel EX$, do đó $ENRX$ là hình bình hành $\Rightarrow NE = RX = \dfrac{AT}{2}$. Tương tự $NF = LY = \dfrac{AZ}{2}$. Từ đó suy ra $NE = NF$, kết hợp với $JE = JF$ ta thu được $NJ \perp EF$.

**Bài 12 (Lớp 9).** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có tam giác $ABD$ là tam giác nhọn và đường chéo $AC$ đi qua tâm $O$ của đường tròn $(O)$. Gọi $I$ là trung điểm $BD$, $H$ là trực tâm của tam giác $ABD$, $E$ là giao điểm khác $A$ của $AI$ với $(O)$ và $K$ là hình chiếu vuông góc của $H$ lên $AI$.*
*a) Chứng minh $CEHK$ là hình bình hành và $IB^2 = ID^2 = IA \cdot IK$.*
*b) Lấy điểm $F$ trên cung nhỏ $BD$ của đường tròn $(O)$ sao cho $\widehat{BAF} = \widehat{DAI}$. Chứng minh các điểm $K$ và $F$ đối xứng nhau qua đường thẳng $BD$.*
*c) Chứng minh các đường phân giác trong các góc $\widehat{BAD}$ và $\widehat{BKD}$ cắt nhau trên $BD$.*
*d) Trên đường thẳng qua $H$ và song song $AC$ lấy điểm $T$ sao cho $TH = TK$. Chứng minh các điểm $O, K, F, T$ cùng thuộc một đường tròn.*

*(Đề tuyển sinh lớp 10 môn Toán (chuyên), PTNK, ĐHQG TP. Hồ Chí Minh, năm học 2024–2025)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig17.svg' | relative_url }}" alt="Hình 17 — Bài 12 câu a, b, c">
  <figcaption>Hình 17</figcaption>
</figure>

*Hướng dẫn giải (h.17).*
a) Dễ thấy tứ giác $DHBC$ là hình bình hành nên $I$ là trung điểm của $HC$. Ta có $HK \parallel CE$ (cùng vuông góc với $AE$) $\Rightarrow \triangle KHI = \triangle ECI$ (g.c.g) $\Rightarrow IK = IE \Rightarrow$ tứ giác $CEHK$ là hình bình hành (do có hai đường chéo cắt nhau tại trung điểm của mỗi đường). Kéo dài $AH, BH, DH$ lần lượt cắt $BD, AD, AB$ tại $G, M, L$.
Từ $\triangle AKH \sim \triangle AGI$ (g.g), $\triangle ALH \sim \triangle AGB$ (g.g) ta suy ra được $AI \cdot AK = AH \cdot AG = AL \cdot AB \Rightarrow \dfrac{AI}{AL} = \dfrac{AB}{AK} \Rightarrow \triangle IAL \sim \triangle BAK$ (c.g.c) $\Rightarrow \widehat{KIL} = \widehat{KBL}$.
Xét tứ giác $KIBL$ có $\widehat{KIL} = \widehat{KBL} \Rightarrow \widehat{IKB} = \widehat{ILB} = \widehat{IBL} \Rightarrow \triangle IKB \sim \triangle IBA$ (g.g) $\Rightarrow ID^2 = IB^2 = IK \cdot IA$.

b) Vì $\widehat{BAF} = \widehat{DAI} \Rightarrow \overparen{BF} = \overparen{DE} \Rightarrow \overparen{BE} = \overparen{DF} \Rightarrow \triangle DIF = \triangle BIE$ (c.g.c) $\Rightarrow \widehat{DIF} = \widehat{BIE} = \widehat{DIK}$.
Vì $ID^2 = IK \cdot IA \Rightarrow \triangle IDK \sim \triangle IAD$ (c.g.c) $\Rightarrow \widehat{IDK} = \widehat{IAD} = \dfrac{1}{2}\text{sđ}\,\overparen{DE} = \dfrac{1}{2}\text{sđ}\,\overparen{BF} = \widehat{IDF}$.
Từ đó suy ra các điểm $K$ và $F$ đối xứng nhau qua đường thẳng $BD$.

c) Dễ thấy $AKHM$ là tứ giác nội tiếp nên $\widehat{KHB} = 180^\circ - \widehat{MHK} = \widehat{IAD} = \widehat{IDK}$. Xét tứ giác $DHKB$ có $\widehat{KHB} = \widehat{IDK}$ nên $\widehat{KDL} = \widehat{KBM}$.
Ta dễ dàng chứng minh được năm điểm $A, L, K, H, M$ cùng thuộc một đường tròn $\Rightarrow \widehat{KLD} = \widehat{KMB}$. Từ đó suy ra:
$$\triangle LDK \sim \triangle MBK \text{ (g.g)} \Rightarrow \frac{DK}{BK} = \frac{LD}{MB} \quad (1).$$
Mặt khác $\triangle LDA \sim \triangle MBA$ (g.g) $\Rightarrow \dfrac{AD}{AB} = \dfrac{LD}{MB}$ (2).
Từ (1) và (2) ta có $\dfrac{DK}{BK} = \dfrac{AD}{AB}$, suy ra các đường phân giác trong các góc $\widehat{BAD}$ và $\widehat{BKD}$ cắt nhau trên $BD$.

d) Gọi $N$ là giao điểm thứ hai của $AH$ và $(O)$; $Q$ là điểm đối xứng với $K$ qua $T$ (h.18).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a05-fig18.svg' | relative_url }}" alt="Hình 18 — Bài 12 câu d">
  <figcaption>Hình 18</figcaption>
</figure>

Ta có $GH = GN$ và $IH = IC$ nên $IG$ là đường trung bình của tam giác $HNC \Rightarrow NC \parallel BD$.
Mà $\overparen{DF} = \overparen{BE} \Rightarrow EF \parallel BD$. Từ đó suy ra $EF \parallel NC \Rightarrow NF = EC = HK$.
Xét $\triangle KHQ$ có $TH = TK = TQ \Rightarrow HK \perp QK$, mà $HK \perp AE$ nên $HQ \parallel AE$.
Kết hợp với $HT \parallel AC \Rightarrow \widehat{THQ} = \widehat{CAE} \Rightarrow \widehat{HTK} = 2\widehat{THQ} = 2\widehat{EAC} = \text{sđ}\,\overparen{EC} = \text{sđ}\,\overparen{NF} = \widehat{NOF} \Rightarrow \triangle ONF = \triangle THK$ (do $TH = TK, ON = OF, HK = NF$ và $\widehat{HTK} = \widehat{NOF}$) $\Rightarrow TH = ON = OA \Rightarrow OTHA$ là hình bình hành $\Rightarrow OT \parallel AH$ và $OT = AH = 2 \cdot OI \Rightarrow O$ và $T$ đối xứng với nhau qua $BD \Rightarrow OKFT$ là hình thang cân. Đến đây ta dễ dàng suy ra các điểm $O, K, F, T$ cùng thuộc một đường tròn.
