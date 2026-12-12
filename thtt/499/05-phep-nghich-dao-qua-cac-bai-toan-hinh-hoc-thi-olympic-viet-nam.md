---
layout: thtt_article
title: "Phép nghịch đảo qua các bài toán hình học thi Olympic Việt Nam"
slug: 05-phep-nghich-dao-qua-cac-bai-toan-hinh-hoc-thi-olympic-viet-nam
section: "Bạn đọc tìm tòi"
author: "Lê Anh Dũng (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 499
month: "01"
year: 2019
magazine_pages: "9–12, 15"
pages: [12, 13, 14, 15, 18]
lang: vi
permalink: /thtt/499/05-phep-nghich-dao-qua-cac-bai-toan-hinh-hoc-thi-olympic-viet-nam/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

Phép nghịch đảo là một công cụ hay trong việc giải các bài toán hình học thi Olympic. Trong bài báo này, chúng tôi trình bày các bài hình thi Olympic của Việt Nam dưới góc nhìn của phép nghịch đảo. Chúng ta bắt đầu bằng bài toán sau.

**Bài toán 1** *(VMO 2011)*. *Cho đường tròn $(O)$ đường kính $AB$. $P$ là một điểm trên tiếp tuyến của $(O)$ tại $B$ ($P$ khác $B$). Đường thẳng $AP$ cắt $(O)$ lần thứ hai tại $C$. $D$ là điểm đối xứng với $C$ qua $O$. Đường thẳng $DP$ cắt $(O)$ lần thứ hai tại $E$. Chứng minh rằng $AE, BC, PO$ đồng quy tại $M$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-11-nghich-dao-bai1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 VMO 2011">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Xét phép nghịch đảo $f$ tâm $P$ phương tích $k = \mathcal{P}_{P/(O)}$. Khi đó qua $f$ thì $A$ biến thành $C$, $E$ thành $D$; giữ nguyên $B$; ảnh của $AE$ là đường tròn $(PCD)$; ảnh của $BC$ là đường tròn $(PAB)$; ảnh của $PO$ là $PO$. Ta cần chứng minh $(PCD), (PAB), PO$ có một điểm chung khác $P$. Hay chứng minh $PO$ là trục đẳng phương của $(PCD)$ và $(PAB)$. Ta có: $\overline{OA} \cdot \overline{OB} = \overline{OC} \cdot \overline{OD}$ nên $PO$ là trục đẳng phương của hai đường tròn $(PCD), (PAB)$.

**Bài toán 2** *(VMO 2014)*. *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ với $AB < AC$. Gọi $I$ là điểm chính giữa cung $BC$ không chứa $A$. Trên $AC$ lấy điểm $K$ khác $C$ sao cho $IK = IC$. Đường thẳng $BK$ cắt $(O)$ tại $D$ ($D$ khác $B$) và cắt đường thẳng $AI$ tại $E$. Đường thẳng $DI$ cắt đường thẳng $AC$ tại $F$.*

*a) Chứng minh rằng $EF = \dfrac{1}{2}BC$.*

*b) Trên $DI$ lấy điểm $M$ sao cho $CM$ song song với $AD$. Đường thẳng $KM$ cắt đường thẳng $BC$ tại $N$. Đường tròn ngoại tiếp tam giác $BKN$ cắt $(O)$ tại $P$ ($P$ khác $B$). Chứng minh rằng đường thẳng $PK$ đi qua trung điểm đoạn thẳng $AD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-12-nghich-dao-bai2a.svg' | relative_url }}" alt="Hình vẽ Bài toán 2a VMO 2014">
<figcaption>Hình vẽ Bài toán 2a.</figcaption>
</figure>

**Lời giải.** a) Ta chứng minh $AI$ là trung trực của $BK$; $ID$ là trung trực của $KC$. Thật vậy có $\widehat{ICK} = \widehat{IKC}$ ($\triangle IKC$ cân).

Mà $\widehat{AKI} = 180^\circ - \widehat{IKC}$, $\widehat{ABI} = 180^\circ - \widehat{ICK}$ nên $\widehat{ABI} = \widehat{AKI}$. Từ đó dễ thấy $\triangle ABI = \triangle AKI$ (c.g.c) $\Rightarrow AB = AK$. Do đó $AI$ là trung trực của $BK$.

$\widehat{DCK} = \widehat{ABD}$ (cùng chắn $\wideparen{AD}$) $= \widehat{AKB}$ (do $AI$ là trung trực của $BK$) $= \widehat{DKC}$. Suy ra $ID$ là trung trực của $KC$. Vậy $EF$ là đường trung bình của tam giác $KBC$ nên $EF = \dfrac{1}{2}BC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-13-nghich-dao-bai2b.svg' | relative_url }}" alt="Hình vẽ Bài toán 2b VMO 2014">
<figcaption>Hình vẽ Bài toán 2b.</figcaption>
</figure>

b) Ta nhận thấy $(BPNK)$ tiếp xúc với $AC$. Thật vậy, ta có: $\widehat{MKC} = \widehat{MCK}$ ($ID$ là trung trực của $KC$) $= \widehat{CAD}$ (so le trong) $= \widehat{DBC}$ (cùng chắn cung $\wideparen{DC}$).

Vậy $(BPNK)$ tiếp xúc với $AC$. Xét phép nghịch đảo tâm $K$, phương tích $k = \overline{KA} \cdot \overline{KC}$. Đường tròn $(BKP)$ biến thành đường thẳng $P'D$; $AC$ giữ nguyên. Suy ra $P'D \parallel AC$. Mà $K$ là trực tâm tam giác $ADI$ nên $P'$ đối xứng với $K$ qua trung điểm của $AD$. Hay $PP'$ đi qua trung điểm $AD$.

Các bài toán chọn đội tuyển (TST): TST 2013, TST 2012, TST 2015 của Việt Nam cùng chung một mô hình phép nghịch đảo: trực tâm và trung điểm một cạnh.

**Bài toán 3** *(Việt Nam TST 2013)*. *Cho tam giác $ABC$ nhọn không cân có góc $A$ bằng $45^\circ$. Các đường cao $AD, BE, CF$ đồng quy tại trực tâm $H$. Đường thẳng $EF$ cắt đường thẳng $BC$ tại $P$. Gọi $I$ là trung điểm của $BC$; đường thẳng $IF$ cắt $PH$ tại $Q$.*

*a) Chứng minh rằng $\widehat{IQH} = \widehat{AIE}$.*

*b) Gọi $K$ là trực tâm của tam giác $AEF$ và $(J)$ là đường tròn ngoại tiếp tam giác $KPD$. Đường thẳng $CK$ cắt $(J)$ tại $G$, đường thẳng $IG$ cắt $(J)$ tại $M$, đường thẳng $JC$ cắt đường tròn đường kính $BC$ tại $N$. Chứng minh rằng các điểm $G, M, N, C$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-14-nghich-dao-bai3a.svg' | relative_url }}" alt="Hình vẽ Bài toán 3a Việt Nam TST 2013">
<figcaption>Hình vẽ Bài toán 3a.</figcaption>
</figure>

**Lời giải.** Do $\widehat{CAB} = 45^\circ$ nên dễ dàng chứng minh $\widehat{EIF} = 90^\circ$. Như vậy, yêu cầu chứng minh $\widehat{IQH} = \widehat{AIE}$ tương đương với việc chứng minh $HP$ vuông góc với $AI$.

Một tính chất rất quen thuộc của trực tâm $H$, trung điểm $I$ của $BC$ là: nếu $L$ là điểm đối xứng với $H$ qua $I$ thì $AL$ là đường kính của đường tròn ngoại tiếp tam giác $ABC$ (tâm $O$). Tia $HI$ cắt $(ABC)$ tại $S$. Khi đó

$$\overline{IH} \cdot \overline{IS} = -\overline{IS} \cdot \overline{IL} = -\overline{IB} \cdot \overline{IC} = IB^2 = IE^2 = IF^2.$$

Đây là dấu hiệu quen thuộc cho ta sử dụng phép nghịch đảo.

Xét phép nghịch đảo tâm $I$, phương tích $IB^2$. Qua phép nghịch đảo này các điểm $F, E, C, B$ giữ nguyên; ảnh của $H$ là $S$. Suy ra, ảnh của $P$ qua phép nghịch đảo này là giao điểm của $(IEF)$ và $BC$. Hay ảnh của $P$ qua phép nghịch đảo này là $D$ (do $(FEI)$ là đường tròn Euler của $\triangle ABC$ nên nó đi qua $D$). Suy ra, tứ giác $PSHD$ nội tiếp. Suy ra, $\widehat{PSH} = 90^\circ$. Suy ra, $A, S, P$ thẳng hàng. Vậy $H$ là trực tâm tam giác $API$, suy ra $HP \perp AI$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-15-nghich-dao-bai3b.svg' | relative_url }}" alt="Hình vẽ Bài toán 3b Việt Nam TST 2013">
<figcaption>Hình vẽ Bài toán 3b.</figcaption>
</figure>

b) Do $\widehat{CAB} = 45^\circ$ nên các tam giác $BAE, AFC$ vuông cân. Suy ra $EO \perp AB; FO \perp AC$. Suy ra $K$ trùng $O$. Vậy tam giác $KBC$ vuông cân tại $K$. Gọi $T$ là trung điểm $PD$ thì do $(DPBC) = -1$, nên theo hệ thức Maclaurin có $CB \cdot CT = CD \cdot CP = CK \cdot CG \Rightarrow$ tứ giác $GTBK$ nội tiếp, do $\widehat{BKG} = 90^\circ \Rightarrow \widehat{GTD} = 90^\circ$ hay $GT \perp PD$. $\triangle JPD$ cân tại $J$ nên $JT \perp PD \Rightarrow G, J, T$ thẳng hàng. Do $D$ là ảnh của $P$ qua phép nghịch đảo tâm $I$, phương tích $IB^2$ nên $\overline{IP} \cdot \overline{ID} = IB^2 = IK^2$. Suy ra $IK$ là tiếp tuyến của $(J) \Rightarrow JK \perp IK$. Mà $\widehat{IKC} = 45^\circ$ nên $\widehat{JKG} = 45^\circ$ và $\widehat{JGK} = 45^\circ$. Mặt khác, ta có $\widehat{KNC} = \widehat{KBC} = 45^\circ = \widehat{JGK}$ nên tứ giác $GJNK$ nội tiếp. Suy ra $\widehat{GNJ} = \widehat{GKJ} = 45^\circ$. (1)

Ta cũng có $\overline{IM} \cdot \overline{IG} = \overline{ID} \cdot \overline{IP} = IC^2$ nên tam giác $IMC$ đồng dạng với tam giác $ICG$. Do đó, $\widehat{IMC} = \widehat{ICG} = 45^\circ = \widehat{GNJ} \Rightarrow \widehat{GMC} = \widehat{GNC} = 135^\circ$.

Vậy bốn điểm $G, N, M, C$ cùng thuộc một đường tròn.

**Bài toán 4** *(TST Việt Nam 2012)*. *Trên mặt phẳng, cho đường tròn $(O)$ và hai điểm cố định $B, C$ trên đường tròn này sao cho $BC$ không là đường kính của $(O)$. Gọi $A$ là một điểm di động trên đường tròn $(O)$ và $A$ không trùng với hai điểm $B, C$. Gọi $D, K, J$ lần lượt là trung điểm của $BC, CA, AB$ và $E, M, N$ lần lượt là hình chiếu vuông góc của $A, B, C$ trên $BC, DJ, DK$. Chứng minh rằng các tiếp tuyến tại $M, N$ của đường tròn ngoại tiếp tam giác $EMN$ luôn cắt nhau tại điểm $T$ cố định khi điểm $A$ thay đổi trên $(O)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-16-nghich-dao-bai4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 TST Việt Nam 2012">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Phân tích và lời giải.** Gọi $H$ là trực tâm $\triangle ABC$. Đường tròn $(EMN)$ chính là đường tròn đường kính $HD$. Mô hình bài toán, gợi ý cho ta xét phép nghịch đảo $\omega$, tâm $D$, phương tích $DB^2$. Gọi $H'$ là giao điểm của tia $DH$ và $(ABC)$; $M'$ là giao điểm của $DM$ và $AH'$; $S$ là giao điểm của $DO$ và $AC$. Ta đã biết, qua $\omega$ ảnh của $H$ là $H'$; ảnh của đường tròn đường kính $HD$ là đường thẳng qua $H'$ và vuông góc với $DH'$ nên là đường thẳng $AH'$; ảnh của $M$ là $M'$; ảnh của tiếp tuyến với đường tròn đường kính $HD$ tại $M$ là đường tròn $(\mathscr{C})$ qua $M', D$ và tiếp xúc với $AH'$.

Ta sẽ chứng minh đường tròn $(\mathscr{C})$ đi qua một điểm cố định $T'$. Dự đoán, $T'$ nằm trên $DO$. Quan sát hình vẽ ta dự đoán $O$ là trung điểm $DT'$ hay $AHDT'$ là hình bình hành.

$$\widehat{M'T'D} = \widehat{H'M'D} \quad (\text{do } H'A \text{ là tiếp tuyến của } (\mathscr{C})) = \widehat{M'AC} \quad (\text{do } DM' \parallel AC).$$

Suy ra tứ giác $AT'SM'$ nội tiếp, như vậy để chứng minh $AT' \parallel HD$ ta chứng minh $\widehat{M'ST'} = 90^\circ$ (và do đó $\widehat{T'AM'} = 90^\circ$). Do $B$ giữ nguyên và $M'$ là ảnh của $M$ qua phép nghịch đảo $\omega$ nên $\widehat{M'BD} = \widehat{DMB} = 90^\circ$.

Xét hai tam giác vuông $M'BD$ và $SDC$ có $BD = DC$ và $\widehat{M'DB} = \widehat{SCD}$ (do $DM' \parallel SC$) nên chúng bằng nhau. Suy ra $M'B = SD$ hay $\widehat{M'ST'} = 90^\circ$. Tương tự, ảnh của tiếp tuyến với đường tròn đường kính $HD$ tại $N$ cũng đi qua $T'$. Vậy các tiếp tuyến tại $M, N$ của đường tròn ngoại tiếp tam giác $EMN$ luôn cắt nhau tại điểm $T$ cố định là ảnh của $T'$ qua phép nghịch đảo $\omega$.

**Bài toán 5** *(TST Việt Nam 2015)*. *Cho đường tròn $(O)$ có dây cung $BC$ cố định và không phải đường kính. Xét điểm $A$ di chuyển trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn và $AB < AC$. Gọi $I, H$ lần lượt là trung điểm của cạnh $BC$, trực tâm tam giác $ABC$. Tia $IH$ cắt đường tròn $(O)$ tại $K$, đường thẳng $AH$ cắt đường thẳng $BC$ tại $D$ và đường thẳng $KD$ cắt lại đường tròn $(O)$ tại $M$. Từ điểm $M$, kẻ đường thẳng vuông góc với đường thẳng $BC$ cắt $AI$ tại điểm $N$.*

*a) Chứng minh rằng điểm $N$ luôn thuộc đường tròn cố định khi $A$ thay đổi.*

*b) Đường tròn tiếp xúc với $AK$ ở $A$ và đi qua $N$ cắt $AB, AC$ lần lượt tại $P, Q$. Gọi $J$ là trung điểm của $PQ$. Chứng minh rằng đường thẳng $AJ$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-17-nghich-dao-bai5a.svg' | relative_url }}" alt="Hình vẽ Bài toán 5a TST Việt Nam 2015">
<figcaption>Hình vẽ Bài toán 5a.</figcaption>
</figure>

**Phân tích và lời giải.** a) Ta chỉ ra $N$ thuộc đường tròn $(HBC)$ là đường tròn đối xứng với $(O)$ qua $BC$. Như vậy ta cần chứng minh $N, M$ đối xứng qua $BC$. $IH$ cắt $(O)$ ở $Q$. Khi đó $I$ là trung điểm $HQ$. $AK$ cắt $BC$ tại $J$. Suy ra $IH \cdot IK = IK \cdot IQ = IB \cdot IC = IB^2 = IE^2$ do đó $K$ thuộc đường tròn đường kính $AH$. Suy ra $\widehat{AKH} = 90^\circ$, suy ra $H$ là trực tâm tam giác $AJI$. Xét phép nghịch đảo $N_I^{IB^2}$ tâm $I$, phương tích $IB^2 = IH \cdot IK = ID \cdot IJ$. Qua phép nghịch đảo này, $H$ biến thành $K$; $D$ thành $J$. Suy ra $KD$ biến thành $(HIJ)$; $(ABC) \equiv (KBC)$ thành $(HBC)$; $M$ thành giao hai đường tròn $(JHI)$ và $(HBC)$. Ta đã biết $(HBC), (HIJ)$ đều đi qua $A'$ đối xứng với $A$ qua $BC$ (tính chất trực tâm) nên $I, M, A'$ thẳng hàng. Suy ra $M, N$ đối xứng qua $BC$ (đpcm).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-18-nghich-dao-bai5b.svg' | relative_url }}" alt="Hình vẽ Bài toán 5b TST Việt Nam 2015">
<figcaption>Hình vẽ Bài toán 5b.</figcaption>
</figure>

b) $M, N$ đối xứng qua $BC$ nên $IN \cdot IA = IM \cdot IA'$ do đó $A$ là ảnh của $N$ qua phép nghịch đảo. Đường tròn $(APNQ)$ tiếp xúc với $AK$ cho ta

$$\widehat{AQN} = \widehat{SAI} \quad (\text{cùng chắn } \wideparen{AN}) = \widehat{NDI} \quad (\text{tính chất phép nghịch đảo}).$$

Vậy tứ giác $DNQC$ nội tiếp. Quan sát ta thấy $QD$ là tiếp tuyến của $(APNQ)$. Thật vậy $\widehat{NQD} = \widehat{NCI}$ (cùng chắn $\wideparen{ND}$) $= \widehat{IAC}$ (tính chất phép nghịch đảo).

Tương tự $DP$ là tiếp tuyến của $(APNQ)$. Suy ra $AD$ là đường đối trung đỉnh $A$ của tam giác $APQ$. Suy ra, $\widehat{JAQ} = \widehat{DAP} = \widehat{HAC}$ (tính chất đường đối trung) $= \widehat{OAC}$ (tính chất trực tâm, tâm đường tròn ngoại tiếp). Suy ra $AJ$ qua điểm cố định $O$.

Phép nghịch đảo đối xứng là một công cụ hữu hiệu trong các bài toán liên quan đến đường phân giác. Ta xét các bài toán sau:

**Bài toán 6** *(VMO 2016)*. *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ (với tâm $O$) có các góc ở đỉnh $B$ và $C$ đều nhọn. Lấy điểm $M$ trên cung $BC$ không chứa $A$ sao cho $AM$ không vuông góc với $BC$. $AM$ cắt trung trực của $BC$ tại $T$. Đường tròn ngoại tiếp tam giác $AOT$ cắt $(O)$ tại $N$ ($N$ khác $A$).*

*a) Chứng minh rằng $\widehat{BAM} = \widehat{CAN}$.*

*b) Gọi $I$ là tâm đường tròn nội tiếp và $G$ là chân đường phân giác trong góc $A$ của tam giác $ABC$. $AI, MI, NI$ cắt lại $(O)$ lần lượt tại $D, E, F$. Gọi $P$ và $Q$ tương ứng là giao điểm của $DF$ với $AM$ và $DE$ với $AN$. Đường tròn đi qua $P$ và tiếp xúc với $AD$ tại $I$ cắt $DF$ tại $H$ ($H$ khác $D$); đường tròn đi qua $Q$ và tiếp xúc với $AD$ tại $I$ cắt $DE$ tại $K$ ($K$ khác $D$). Chứng minh rằng đường tròn ngoại tiếp tam giác $GHK$ tiếp xúc với $BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-19-nghich-dao-bai6a.svg' | relative_url }}" alt="Hình vẽ Bài toán 6a VMO 2016">
<figcaption>Hình vẽ Bài toán 6a.</figcaption>
</figure>

**Lời giải.** a) Chứng minh $\widehat{BAM} = \widehat{CAN}$ tức là ta chứng minh $AM$ biến thành $AN$ qua phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua đường phân giác trong của $\widehat{BAC}$ phù hợp. Kí hiệu $K'$ là ảnh của $K$ qua phép này. $\omega$ thay đổi $B, C$ cho nhau và biến $BC$ thành $(ABC)$. $O'$ là điểm đối xứng với $A$ qua $BC$. $AM$ cắt $BC$ tại $S$. Theo tính chất về góc qua phép nghịch đảo, ta có

$$(O'A, O'T') = -(AT, OT) = -(AT, AO').$$

Suy ra $O'T'$ đi qua $S$. Vậy $N$ là giao điểm của $(AOT)$ và $(ABC)$ nên $N'$ là giao của $O'T'$ và $BC$. Suy ra $N' \equiv S$, suy ra $\widehat{BAM} = \widehat{CAN}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-20-nghich-dao-bai6b.svg' | relative_url }}" alt="Hình vẽ Bài toán 6b VMO 2016">
<figcaption>Hình vẽ Bài toán 6b.</figcaption>
</figure>

b) Như ta đã biết $DI = DB = DC$ nên $D$ là tâm nghịch đảo thích hợp. Xét phép nghịch đảo tâm $D$, phương tích $DI^2 = DB^2 = DC^2$. Qua phép nghịch đảo này thì $B, C, I$ cố định; $G$ trên $BC$ biến thành $A$ trên $(ABC)$; $K$ thành $Q$; $H$ thành $P$; $(GHK)$ thành $(AQP)$. Như vậy ta cần chứng minh $(APQ)$ tiếp xúc với $(ABC)$ cũng là $(AMN)$. Hay chứng minh $QP \parallel MN$. Ta có

$$\widehat{AIF} = \frac{1}{2}\big(\text{sđ}\wideparen{ND} + \text{sđ}\wideparen{AF}\big) = \frac{1}{2}\big(\text{sđ}\wideparen{MD} + \text{sđ}\wideparen{AF}\big) = \widehat{APF}.$$

Suy ra tứ giác $AIPF$ nội tiếp $\Rightarrow \widehat{APQ} = \widehat{AFI} = \widehat{AMN}$, do đó $PQ \parallel MN$.

**Bài toán 7** *(TST Việt Nam 2016 ý b)*. *Cho tam giác nhọn $ABC$ có $\widehat{ACB} < \widehat{ABC} < \widehat{ACB} + \dfrac{\widehat{BAC}}{2}$. Lấy $D$ thuộc cạnh $BC$ sao cho $\widehat{ADC} = \widehat{ACB} + \dfrac{1}{2}\widehat{BAC}$. Trên phân giác ngoài của $\widehat{BAC}$ và trên tia $AC$ lần lượt lấy các điểm $K$ và $M$ sao cho $KB = KD = KM$, trên phân giác ngoài $\widehat{BAC}$ và trên tia $AB$ lần lượt lấy các điểm $L$ và $N$ sao cho $LC = LD = LN$. Đường tròn đi qua $M, N$ và trung điểm $I$ của $BC$ cắt $BC$ tại $P$ ($P \ne I$). Chứng minh rằng $BM, CN, AP$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-21-nghich-dao-bai7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7 TST Việt Nam 2016">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.** 1) Trước hết ta tách cấu trúc hình ra. Rõ ràng, nếu $MB, CN, AP$ đồng quy thì có tứ giác toàn phần. Như vậy, $(C, B, P, X) = -1$ mà $I$ là trung điểm $BC$ nên theo hệ thức Maclaurin thì $XP \cdot XI = XB \cdot XC$ mà $XP \cdot XI = XM \cdot XN$ do đó $XM \cdot XN = XB \cdot XC$ hay tứ giác $BCMN$ nội tiếp.

2) Dữ kiện $KM = KB = KD$ rất khó sử dụng, ta thay đổi giả thiết này? $AK$ là phân giác ngoài, nên đối xứng $B$ qua $AK$ được $B'$: $B'$ thuộc $AC$ và $KB' = KB = KD = KM$ hay tứ giác $MDBB'$ nội tiếp. Vậy

$$\widehat{MDC} = \widehat{MB'B} = \frac{1}{2}\widehat{MAB} = \widehat{MAR}$$

($R$ là giao điểm của đường phân giác trong của $\widehat{BAC}$ với $BC$) do đó tứ giác $MADR$ nội tiếp và

$$\widehat{MDA} = \widehat{ADC} - \widehat{MDC} = \widehat{ACB} + \frac{1}{2}\widehat{BAC} - \frac{1}{2}\widehat{BAC} = \widehat{ACB}.$$

Xét phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua $A$. Kí hiệu $X'$ là ảnh của $X$ qua phép này. Các tứ giác $MADR, NACD$ nội tiếp nên $D', R', M', N'$ thẳng hàng. Theo tính chất phép biến hình nghịch đảo đối xứng thì $\widehat{BM'R'} = \widehat{ADM} = \widehat{ACB}$, suy ra tứ giác $N'CBM'$ nội tiếp, dẫn đến tứ giác $BCMN$ nội tiếp.

**Bài toán 8** *(TST Việt Nam 2016 bài 3, ý a)*. *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có $B, C$ cố định, $A$ chuyển động trên cung $BC$ của $(O)$. Các phân giác $AD, BE, CF$ cắt nhau tại $I$. Đường tròn qua $D$ tiếp xúc với $OA$ tại $A$ cắt $(O)$ tại $G$. $GE, GF$ cắt $(O)$ lần thứ hai tại $M, N$. $BM$ cắt $CN$ tại $H$. Chứng minh $AH$ đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-22-nghich-dao-bai8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8 TST Việt Nam 2016">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** Gọi $H = AD \cap EF$ thì theo tính chất tứ giác toàn phần: $(A, I, H, D) = -1$. Giả sử $BM \cap AD = H'$, ta sẽ chứng minh $(A, I, H', D) = -1$. Thật vậy có

$$(A, I, H', D) = B(A, I, H', D) = (A, E, S, C) = M(A, E, S, C) = M(A, G, B, C).$$

Vậy ta chỉ cần chứng minh $ABGC$ là tứ giác điều hòa. Xét phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua $AD$. Đường tròn qua $AD$ tiếp xúc với $AO$ biến thành đường thẳng qua $L$ (điểm chính giữa của cung $\wideparen{BC}$ không chứa $A$) và song song với đường cao kẻ từ đỉnh $A$ (là $OL$). Suy ra ảnh của $G$ là $K$. Do đó, $AG$ là đường đối trung kẻ đỉnh $A$ và do đó $ABGC$ là tứ giác điều hòa. Tương tự, $CN$ đi qua $H'$. Vậy $H' \equiv H$ hay $AH$ đi qua $L$.

Qua 8 bài thi ở trên, chúng ta có thể thấy được phần nào vẻ đẹp của phép nghịch đảo. Hy vọng nhận được sự trao đổi thêm của bạn đọc.
