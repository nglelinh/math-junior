---
layout: thtt_article
title: "Một dấu hiệu nhận biết tia phân giác của một góc"
slug: "01-mot-dau-hieu-nhan-biet-tia-phan-giac-cua-mot-goc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 462
month: "12"
year: 2015
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/462/01-mot-dau-hieu-nhan-biet-tia-phan-giac-cua-mot-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong SGK Hình học 8, ta có tính chất quen thuộc: nếu $AD$ và $AE$ lần lượt là phân giác trong và phân giác ngoài của $\triangle ABC$ thì $\dfrac{AB}{AC} = \dfrac{DB}{DC} = \dfrac{EB}{EC}$. Đảo lại ta có dấu hiệu nhận biết sau:

**Bài toán 1.** *Cho $\triangle ABC$, điểm $D$ thuộc cạnh $BC$ ($D$ khác $B, C$), điểm $E$ thuộc tia đối của tia $BC$ sao cho $AD \perp AE$ và $\dfrac{BD}{CD} = \dfrac{EB}{EC}$. Chứng minh rằng $AD$ là tia phân giác trong của $\widehat{BAC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h1.svg' | relative_url }}" alt="Hình 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Vẽ tia $AC'$ sao cho $AD$ là tia phân giác của $\widehat{BAC'}$ ($C' \in BC$). Vì $AD \perp AE$ nên $AE$ là phân giác ngoài của $\widehat{BAC'} \Rightarrow \dfrac{BD}{DC'} = \dfrac{EB}{EC'} \Rightarrow \dfrac{DC'}{EC'} = \dfrac{BD}{EB}$ $(1)$. Mặt khác $\dfrac{BD}{CD} = \dfrac{EB}{EC} \Rightarrow \dfrac{DC}{EC} = \dfrac{BD}{EB}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\dfrac{DC'}{EC'} = \dfrac{DC}{EC}$, mà $C, C'$ nằm cùng phía đối với $DE \Rightarrow C \equiv C'$, do đó $AD$ là tia phân giác trong của $\widehat{BAC}$. $\blacksquare$

**Bài toán 2.** *Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$ ($H \in BC$). Gọi $E$ là hình chiếu vuông góc của $H$ trên $AC$; $I$ là trung điểm của $EH$. Tia $AI$ cắt $BC$ tại $M$. Chứng minh rằng $EH$ là tia phân giác của $\widehat{BEM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h2.svg' | relative_url }}" alt="Hình 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Menelaus vào $\triangle HEC$ với ba điểm thẳng hàng $A, I, M$ ta có $\dfrac{HM}{CM} \cdot \dfrac{CA}{AE} \cdot \dfrac{EI}{HI} = 1 \Rightarrow \dfrac{HM}{CM} = \dfrac{AE}{CA}$ $(1)$. Vì $HE \parallel AB$ nên $\dfrac{AE}{CA} = \dfrac{BH}{CB}$ $(2)$. Từ $(1), (2) \Rightarrow \dfrac{MH}{MC} = \dfrac{BH}{BC}$. Mà $EH \perp EC$ nên theo Bài toán 1, $EH$ là tia phân giác của $\widehat{BEM}$. $\blacksquare$

**Bài toán 3.** *Cho tam giác nhọn $ABC$, đường cao $AD$, $M$ là điểm nằm giữa $A$ và $D$. Tia $BM$ cắt $AC$ tại $E$, tia $CM$ cắt $AB$ tại $F$. Chứng minh rằng $DA$ là tia phân giác của $\widehat{EDF}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h3.svg' | relative_url }}" alt="Hình 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $K = CF \cap DE$. Áp dụng định lí Menelaus vào các tam giác $MBC, CMD, BMD$ với các bộ ba điểm thẳng hàng tương ứng $(D, K, E)$, $(B, F, A)$, $(C, A, E)$ ta có:

$$\frac{BD}{CD} \cdot \frac{CK}{MK} \cdot \frac{ME}{BE} = 1;\quad \frac{CB}{DB} \cdot \frac{DA}{MA} \cdot \frac{MF}{CF} = 1;\quad \frac{CD}{BC} \cdot \frac{BE}{ME} \cdot \frac{MA}{DA} = 1.$$

Nhân từng vế các đẳng thức trên ta được $\dfrac{CK}{MK} \cdot \dfrac{MF}{CF} = 1 \Rightarrow \dfrac{MK}{MF} = \dfrac{CK}{CF}$. Xét $\triangle DKF$ có $DC \perp MD$ và $\dfrac{MK}{MF} = \dfrac{CK}{CF}$, theo Bài toán 1, $DA$ là tia phân giác của $\widehat{EDF}$. $\blacksquare$

**Bài toán 4 (T4/453, THTT tháng 3/2015).** *Cho $\triangle ABC$ nhọn có ba đường cao $AD, BE, CF$ cắt nhau tại $H$. $AD$ cắt $EF$ tại $I$. Lấy điểm $K$ trên đoạn thẳng $CD$. Vẽ $AS \perp HK$ tại $S$. Chứng minh rằng $SH$ là đường phân giác của $\widehat{ISD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h4.svg' | relative_url }}" alt="Hình 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Các tứ giác $AEHF$ và $AEDB$ nội tiếp nên $\widehat{FEH} = \widehat{FAH} = \widehat{HED}$, do đó $EH$ là tia phân giác của $\widehat{FED}$. Xét $\triangle IED$ có $EH$ và $EA$ lần lượt là phân giác trong và phân giác ngoài của $\widehat{IED}$ nên $\dfrac{HI}{HD} = \dfrac{AI}{AD}\; \left(= \dfrac{EI}{ED}\right)$. Xét $\triangle ISD$ có $\dfrac{HI}{HD} = \dfrac{AI}{AD}$ và $SH \perp SA$ nên theo Bài toán 1 ta có $SH$ là đường phân giác của $\widehat{ISD}$. $\blacksquare$

**Bài toán 5 (T5/407, THTT tháng 5/2011).** *Từ điểm $M$ nằm ngoài đường tròn $(O)$ kẻ tiếp tuyến $MA$ và cát tuyến $MBC$ ($B$ nằm giữa $M, C$). Gọi $H$ là hình chiếu của $A$ trên $MO$, $K$ là giao điểm của đoạn thẳng $MO$ với $(O)$. Chứng minh rằng $BK$ là tia phân giác của $\widehat{HBM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h5.svg' | relative_url }}" alt="Hình 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Giả sử $MO$ cắt $(O)$ tại điểm thứ hai là $D$, ta có $MK \cdot MD = MA^2 = MH \cdot MO \Rightarrow \dfrac{MH}{MK} = \dfrac{MD}{MO} \Rightarrow \dfrac{MH - MK}{MK} = \dfrac{MD - MO}{MO} \Rightarrow \dfrac{KH}{MK} = \dfrac{OD}{MO} = \dfrac{R}{MO}$ $(1)$.

Mặt khác $R \cdot MD = R(MO + R)$ $(2)$, và $MO \cdot HD = MO(OD + OH) = MO \cdot OH + MO \cdot OD = OA^2 + MO \cdot R = R(MO + R)$ $(3)$. Từ $(2), (3)$ có $\dfrac{R}{MO} = \dfrac{HD}{MD}$ $(4)$. Từ $(1), (4) \Rightarrow \dfrac{KH}{MK} = \dfrac{HD}{MD} \Rightarrow \dfrac{KH}{HD} = \dfrac{MK}{MD}$. Mặt khác $\widehat{KBD} = 90^\circ$ nên $BK \perp BD$. Xét $\triangle MBH$ có $BK \perp BD$ và $\dfrac{KH}{HD} = \dfrac{MK}{MD}$ nên theo Bài toán 1, $BK$ là tia phân giác của $\widehat{MBH}$. $\blacksquare$

**Bài toán 6.** *Cho $\triangle ABC$ không cân, $I$ là tâm đường tròn nội tiếp. Dựng $ID \perp BC$ ($D \in BC$), $IO \perp AD$ ($O \in AD$). Chứng minh rằng $OD$ là tia phân giác của $\widehat{BOC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h6.svg' | relative_url }}" alt="Hình 6">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Gọi $E, F$ lần lượt là tiếp điểm của $(I)$ với $AC, AB$; $M = EF \cap BC$. Tứ giác $FIEA$ nội tiếp; gọi $O'$ là giao điểm của $MI$ với đường tròn $(FIEA)$, khi đó $\widehat{IO'A} = \widehat{IFA} = 90^\circ \Rightarrow \widehat{MO'A} = 90^\circ$ $(1)$. Mặt khác $ME \cdot MF = MD^2$ và $ME \cdot MF = MI \cdot MO' \Rightarrow MI \cdot MO' = MD^2 \Rightarrow \dfrac{MI}{MD} = \dfrac{MD}{MO'} \Rightarrow \triangle MID \backsim \triangle MDO'$ (c.g.c) $\Rightarrow \widehat{MO'D} = \widehat{MDI} = 90^\circ$ $(2)$. Từ $(1), (2) \Rightarrow A, O', D$ thẳng hàng nên $O \equiv O' \Rightarrow MO \perp OD$.

Áp dụng định lí Menelaus vào $\triangle ABC$ với cát tuyến $E, F, M$ ta có $\dfrac{AE}{CE} \cdot \dfrac{CM}{BM} \cdot \dfrac{BF}{AF} = 1 \Rightarrow \dfrac{BD}{CD} = \dfrac{BM}{CM}$ (vì $AE = AF;\; CD = CE;\; BD = BF$). Xét $\triangle BOC$ có $MO \perp OD$ và $\dfrac{BD}{CD} = \dfrac{BM}{CM}$, nên theo Bài toán 1, $OD$ là tia phân giác của $\widehat{BOC}$. $\blacksquare$

**Bài toán 7 (T5/414, THTT tháng 12/2011).** *Từ điểm $M$ nằm ngoài đường tròn $(O; R)$ kẻ tiếp tuyến $MA, MC$ và cát tuyến $MBD$ không đi qua $O$ ($B$ nằm giữa $M, D$). Gọi $H, I$ lần lượt là giao điểm của $AC$ với $MO, BD$. Chứng minh rằng:*
- a) *$AC$ là đường phân giác của $\widehat{BHD}$.*
- b) *$\dfrac{1}{DI} + \dfrac{1}{DM} = \dfrac{2}{DB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h7.svg' | relative_url }}" alt="Hình 7">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.**
a) Ta có $\triangle BMC \backsim \triangle CMD$ (g.g) và $\triangle MBA \backsim \triangle MAD$ (g.g) $\Rightarrow \dfrac{BM}{CM} = \dfrac{BC}{CD};\; \dfrac{MB}{MA} = \dfrac{AB}{AD}$, mà $MA = MC$ nên $\dfrac{BC}{CD} = \dfrac{AB}{AD}$ $(1)$. Ta có $\dfrac{BM}{MD} = \dfrac{BM}{CM} \cdot \dfrac{CM}{MD} = \dfrac{BC}{CD} \cdot \dfrac{CM}{MD}$ $(2)$.

Mặt khác $\dfrac{IB}{ID} = \dfrac{S_{CBI}}{S_{CDI}} = \dfrac{S_{ABI}}{S_{ADI}} = \dfrac{S_{CBA}}{S_{CDA}} = \dfrac{CB \cdot BA}{CD \cdot DA} = \dfrac{CB}{CD} \cdot \dfrac{MB}{MC}$ $(3)$. Vì $\triangle BMC \backsim \triangle CMD$ nên $\dfrac{MC}{MD} = \dfrac{BM}{CM}$ $(4)$. Từ $(1)$–$(4)$ suy ra $\dfrac{IB}{ID} = \dfrac{MB}{MD}$. Xét $\triangle BHD$ có $IH \perp MH$ và $\dfrac{IB}{ID} = \dfrac{MB}{MD}$, nên theo Bài toán 1, $AC$ là đường phân giác của $\widehat{BHD}$.

b) Từ $\dfrac{IB}{ID} = \dfrac{MB}{MD}$ suy ra $\dfrac{ID + IB}{ID} + \dfrac{MD - MB}{MD} = 2 \Rightarrow \dfrac{BD}{ID} + \dfrac{BD}{MD} = 2 \Rightarrow \dfrac{1}{ID} + \dfrac{1}{MD} = \dfrac{2}{BD}$. $\blacksquare$

**Bài toán 8.** *Cho đường tròn $(O; R)$ đường kính $AB$. $M$ là điểm đối xứng của $O$ qua $A$. Đường thẳng $d$ đi qua $M$ cắt $(O)$ tại $C$ và $D$ ($C$ nằm giữa $M, D$). $AD$ cắt $BC$ tại $I$. Chứng minh rằng $\triangle IOA$ cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-01-pg-h8.svg' | relative_url }}" alt="Hình 8">
  <figcaption>Hình 8</figcaption>
</figure>

**Lời giải.** Gọi $E$ là trung điểm của $OA$, ta có $\dfrac{AE}{AM} = \dfrac{BE}{BM}\; \left(= \dfrac{1}{2}\right)$. Xét $\triangle EDM$ có $BD \perp AD$ và $\dfrac{AE}{AM} = \dfrac{BE}{BM}$ nên theo Bài toán 1, $DA$ là tia phân giác của $\widehat{EDM} \Rightarrow \widehat{EDA} = \widehat{ADM}$ $(1)$. Mặt khác $\widehat{ABC} = \widehat{ADM}$ $(2)$. Từ $(1), (2) \Rightarrow \widehat{EBI} = \widehat{EDI}$ nên tứ giác $BDIE$ nội tiếp $\Rightarrow IE \perp OA$. Suy ra $\triangle IOA$ cân tại $I$. $\blacksquare$

**Bài tập đề nghị (T5/431, THTT tháng 5/2013):** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $I, J$ thứ tự là trung điểm của $BD$ và $AC$. Chứng minh rằng $BD$ là phân giác của $\widehat{AIC}$ khi và chỉ khi $AC$ là phân giác của $\widehat{BJD}$.*
