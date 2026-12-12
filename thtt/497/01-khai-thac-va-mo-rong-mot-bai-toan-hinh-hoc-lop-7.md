---
layout: thtt_article
title: "Khai thác và mở rộng một bài toán hình học lớp 7"
slug: 01-khai-thac-va-mo-rong-mot-bai-toan-hinh-hoc-lop-7
section: "Dành cho THCS"
author: "Lương Minh Thắng (GV PTDTBT THCS Trung Thượng, Quan Sơn, Thanh Hóa)"
issue: 497
month: "11"
year: 2018
magazine_pages: "1–3, 15"
pages: [3, 4, 5, 19]
lang: vi
permalink: /thtt/497/01-khai-thac-va-mo-rong-mot-bai-toan-hinh-hoc-lop-7/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Trong trường phổ thông môn Toán có một vị trí rất quan trọng. Các kiến thức và phương pháp toán học là công cụ thiết yếu giúp học sinh học tốt các môn học khác, hoạt động có hiệu quả trong mọi lĩnh vực. Đồng thời môn Toán còn giúp học sinh phát triển những năng lực và phẩm chất trí tuệ; rèn luyện cho học sinh khả năng tư duy tích cực, độc lập, sáng tạo; giáo dục cho học sinh tư tưởng đạo đức và thẩm mỹ của người công dân.

Hình học là môn học có vai trò thực tiễn rất cao giúp học sinh phát triển tư duy trực quan, năng lực phán đoán sáng tạo đồng thời rèn luyện tư duy lôgic và năng lực thẩm mỹ. Đó là những năng lực cần thiết cho cuộc sống.

Việc khai thác các bài toán hình học rất mới lạ và khó đối với học sinh THCS đặc biệt là học sinh các lớp đầu cấp như khối 6, 7. Nếu như chương trình học phân môn hình học ở khối 6 mới chỉ giúp học sinh phát triển năng lực ở mức đơn giản như tính độ dài đoạn thẳng, tính số đo góc thì chương trình hình học 7 đòi hỏi mức độ tư duy cao hơn rất nhiều. Do đó các em học sinh gặp khó khăn trong việc nhận biết, hiểu và khai thác bài toán hình học một cách có hệ thống, có chiều sâu.

Trong bài viết này chúng tôi khai thác và mở rộng một bài tập trong sách bài tập Hình học 7.

**Bài tập 46** *(Trang 103, Sách bài tập Toán 7, Tập 1, Nhà xuất bản Giáo dục)*. *Cho tam giác $ABC$ có ba góc nhọn. Vẽ đoạn thẳng $AD$ vuông góc và bằng $AB$ ($D$ khác phía $C$ đối với $AB$), vẽ $AE$ vuông góc và bằng $AC$ ($E$ khác phía $B$ đối với $AC$). Chứng minh rằng:*
a) $DC = BE$.
b) $DC \perp BE$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-01-bai46.svg' | relative_url }}" alt="Hình vẽ Bài tập 46 với tam giác ABC, các đoạn AD vuông góc AB, AE vuông góc AC">
<figcaption>Hình vẽ Bài tập 46.</figcaption>
</figure>

**Hướng dẫn lập sơ đồ chứng minh:**

a) $\widehat{A}_1 = \widehat{A}_3 = 90^\circ$ (gt) $\Rightarrow \widehat{A}_1 + \widehat{A}_2 = \widehat{A}_3 + \widehat{A}_2$.

$$\begin{cases} AD = AB \text{ (gt)} \\ AC = AE \text{ (gt)} \\ \widehat{DAC} = \widehat{BAE} \end{cases} \Rightarrow \triangle ADC = \triangle ABE \text{ (c.g.c)} \Rightarrow DC = BE.$$

b) $DC$ lần lượt cắt $AB$ và $BE$ tại $O$ và $F$, ta có sơ đồ chứng minh:

$$\begin{cases} \widehat{AOD} = \widehat{BOF} & \text{(hai góc đối đỉnh)} \\ \widehat{ADO} = \widehat{OBF} & \text{(vì } \triangle ADC = \triangle ABE \text{)} \end{cases} \Rightarrow \widehat{OAD} = \widehat{OFB} \Rightarrow DC \perp BE.$$

**Lời giải.**

a) Ta có $\widehat{A}_1 = \widehat{A}_3 = 90^\circ$ (gt)

$$\Rightarrow \widehat{A}_1 + \widehat{A}_2 = \widehat{A}_3 + \widehat{A}_2 \Rightarrow \widehat{DAC} = \widehat{BAE}. \qquad (1)$$

Mặt khác ta có

$$\begin{cases} AD = AB \text{ (gt)} \\ AC = AE \text{ (gt)}. \end{cases} \qquad (2)$$

Từ $(1)$ và $(2)$ $\Rightarrow \triangle ADC = \triangle ABE \text{ (c.g.c)} \Rightarrow DC = BE$.

b) Ta có

$$\begin{cases} \widehat{AOD} = \widehat{BOF} & \text{(hai góc đối đỉnh)} \\ \widehat{ADO} = \widehat{OBF} & \text{(vì } \triangle ADC = \triangle ABE \text{)}. \end{cases}$$

Mặt khác: $\widehat{AOD} + \widehat{ADO} + \widehat{OAD} = \widehat{BOF} + \widehat{OBF} + \widehat{OFB} = 180^\circ$ nên $\widehat{OFB} = \widehat{OAD} = 90^\circ \Rightarrow DC \perp BE$.

## Các bài toán phát triển từ bài toán cơ bản

**Bài toán 1.** *Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$. Vẽ ra phía ngoài tam giác đó hai đoạn thẳng $AD$ vuông góc và bằng $AB$; $AE$ vuông góc và bằng $AC$.*
a) *Từ $B$ kẻ $BK \perp CD$ tại $K$. Chứng minh rằng ba điểm $E, K, B$ thẳng hàng.*
b) *Gọi $P, Q, R$ lần lượt là trung điểm của $BD, BC, EC$. Chứng minh tam giác $PQR$ là tam giác vuông cân.*

**Hướng dẫn lập sơ đồ chứng minh:**

a) $\begin{cases} BE \perp CD \\ BK \perp CD \end{cases} \Rightarrow$ ba điểm $E, K, B$ thẳng hàng.

b) $\begin{cases} PQ = \dfrac{1}{2} DC \\ QR = \dfrac{1}{2} BE \\ PQ \perp BE \\ QR \perp DC \end{cases} \Rightarrow \begin{cases} PQ = QR \\ PQ \perp QR \end{cases} \Rightarrow \triangle PQR$ vuông cân.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-02-bai1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 với các trung điểm P, Q, R và điểm phụ F">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.**

a) Ta có: $BE \perp CD$ (chứng minh như câu b) bài tập 46); $BK \perp CD$ (gt). Theo tiên đề Euclid thì ba điểm $E, K, B$ thẳng hàng.

b) Trên tia $QP$ lấy điểm $F$ sao cho $PQ = PF$. Xét $\triangle DPF$ và $\triangle BPQ$ ta có:

$$\begin{cases} PQ = PF \\ PD = PB \text{ (gt)} \\ \widehat{QPB} = \widehat{DPF} \text{ (đối đỉnh)} \end{cases} \Rightarrow \triangle DPF = \triangle BPQ \text{ (c.g.c)}$$

$\Rightarrow DF = BQ = CQ$ $(*)$ và $\widehat{BQP} = \widehat{DFP}$ (hai góc ở vị trí so le trong).

Do đó $DF \parallel BQ \Rightarrow \widehat{CQD} = \widehat{FDQ}$ (hai góc ở vị trí so le trong) $(**)$.

Từ $(*)$ và $(**)$ suy ra $\triangle CQD = \triangle FDQ$ (c.g.c) $\Rightarrow CD = QF \Rightarrow PQ = \dfrac{1}{2} CD$, $\widehat{CDQ} = \widehat{DQF} \Rightarrow PQ \parallel CD$.

Mặt khác $DC \perp BE \Rightarrow PQ \perp BE$. $(1)$

Chứng minh tương tự ta có:

$$QR = \frac{1}{2} BE, \; QR \parallel BE \Rightarrow QR \perp DC. \qquad (2)$$

Theo bài toán cơ bản ở trên dễ dàng chứng minh được $CD = BE \Rightarrow PQ = QR$. $(3)$

Từ $(1)$, $(2)$ và $(3)$ suy ra tam giác $PQR$ vuông cân tại $Q$.

---

**Bài toán 2** *(Đề thi học sinh giỏi cấp huyện Quan Hóa năm học 2017 – 2018)*. *Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$. Vẽ ra phía ngoài tam giác vuông cân tại $A$ là $\triangle ABM$ và $\triangle ACN$.*
a) *Chứng minh rằng: $\triangle AMC = \triangle ABN$.*
b) *Chứng minh rằng: $BN \perp CM$.*
c) *Kẻ $AH \perp BC$ ($H \in BC$). Chứng minh $AH$ đi qua trung điểm của $MN$.*

**Hướng dẫn lập sơ đồ chứng minh:**

Câu a), b) chứng minh tương tự bài toán cơ bản ở trên.

Sơ đồ chứng minh câu c) như sau:

$$\begin{cases} \triangle MEA = \triangle AHB \\ \triangle NFA = \triangle AHC \end{cases} \Rightarrow \begin{cases} FN = AH \\ ME = AH \end{cases} \Rightarrow FN = ME \Rightarrow \triangle DEM = \triangle DFN \Rightarrow DM = DN \; (D \in MN).$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-03-bai2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 với đường cao AH kéo dài cắt MN tại D và các hình chiếu E, F">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** c) Giả sử $AD$ cắt $MN$ tại $D$. Từ $M$ kẻ $ME \perp AD$ ($E \in AD$). Từ $N$ hạ đường vuông góc cắt tia $AD$ tại $F$.

Xét $\triangle MEA$ và $\triangle AHB$ ta có: $MA = AB$ (gt), $\widehat{BAH} + \widehat{ABH} = 90^\circ$ (gt), $\widehat{EMA} + \widehat{EAM} = 90^\circ$ (theo cách vẽ trên). Mà $\widehat{BAH} + \widehat{EAM} = 90^\circ$ (do $AM \perp AB$), suy ra

$$\begin{cases} \widehat{EMA} = \widehat{BAH} \\ \widehat{EAM} = \widehat{ABH} \end{cases} \Rightarrow \triangle MEA = \triangle AHB \text{ (g.c.g)} \Rightarrow EM = AH \text{ (hai cạnh tương ứng).}$$

Tương tự ta chứng minh được: $\triangle NFA = \triangle AHC$ (g.c.g) $\Rightarrow FN = AH$ (hai cạnh tương ứng). Do đó $FN = EM$.

Xét $\triangle DEM$ và $\triangle DFN$ ta có: $\widehat{MED} = \widehat{NFD} = 90^\circ$ (theo cách vẽ trên). Từ $\begin{cases} ME \perp AD \\ FN \perp AD \end{cases} \Rightarrow ME \parallel FN \Rightarrow \widehat{FND} = \widehat{EMD}$ (hai góc so le trong).

Suy ra $\triangle DEM = \triangle DFN$ (g.c.g) $\Rightarrow MD = ND$ (hai cạnh tương ứng). Vậy $D$ là trung điểm của $MN$.

---

**Bài toán 3.** *Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$. Vẽ ra phía ngoài tam giác đó hai đoạn thẳng $AD$ vuông góc và bằng $AB$; $AE$ vuông góc và bằng $AC$. Gọi $M$ là trung điểm của $DE$, kẻ tia $MA$ cắt $BC$ tại $H$. Trên tia đối của tia $MA$ lấy điểm $N$ sao cho $MA = MN$.*
a) *Chứng minh $AE \parallel DN$.*
b) *Chứng minh rằng $MH \perp BC$.*
c) *Kẻ $BK \perp AC$ ($K \in AC$). $BK$ cắt $AH$ tại $I$. Chứng minh rằng $CI \perp AB$.*
d) *Gọi $P, Q$ lần lượt là trung điểm của $AD$ và $DN$. Chứng minh rằng: $2PQ = BC$.*

**Hướng dẫn lập sơ đồ chứng minh:**

a) $\triangle MAE = \triangle MND \Rightarrow \widehat{MAE} = \widehat{MND} \Rightarrow AE \parallel DN$.
b) $\triangle DNA = \triangle ACB \Rightarrow \widehat{HAC} = \widehat{MAE} \Rightarrow \widehat{HAC} + \widehat{HCA} = 90^\circ \Rightarrow MH \perp BC$.
c) $\begin{cases} BK \perp AC \; (K \in AC) \\ AH \perp BC \end{cases} \Rightarrow I$ là trực tâm của tam giác $ABC \Rightarrow CI \perp AB$.
d) $\triangle DNA = \triangle ACB \Rightarrow AN = BC$. Chứng minh như bài toán 1 $\Rightarrow PQ = \dfrac{1}{2} AN = \dfrac{1}{2} BC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-04-bai3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 với trung điểm M của DE, điểm N và trực tâm I">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.**

a) Xét $\triangle MAE$ và $\triangle MND$ ta có: $MD = ME$ (gt), $MA = MN$ (gt), $\widehat{DMN} = \widehat{AME}$ (hai góc đối đỉnh) $\Rightarrow \triangle MAE = \triangle MND$ (c.g.c) $\Rightarrow \widehat{MAE} = \widehat{MND}$ (hai góc tương ứng ở vị trí so le trong) $\Rightarrow AE \parallel DN$.

b) Ta có: $DN = AE$ (do $\triangle MAE = \triangle MND$), mà $AE = AC$ (gt) nên $DN = AC$ $(*)$, và $AD = AB$ (gt) $(**)$.

Mặt khác do $AE \parallel DN \Rightarrow \widehat{NDA} + \widehat{DAE} = 180^\circ$ (hai góc trong cùng phía). Lại có $\widehat{BAC} + \widehat{DAE} = 360^\circ - (\widehat{BAD} + \widehat{CAE}) = 180^\circ \Rightarrow \widehat{NDA} = \widehat{BAC}$ $(***)$.

Từ $(*)$, $(**)$ và $(***)$ $\Rightarrow \triangle DNA = \triangle ACB$ (c.g.c) $\Rightarrow \widehat{DNA} = \widehat{ACB}$ (hai góc tương ứng) $\Rightarrow \widehat{MAE} = \widehat{ACB}$ (do $\widehat{MAE} = \widehat{DNA}$).

Mà $\widehat{MAE} + \widehat{HAC} = 90^\circ$ (vì $AE \perp AC$) $\Rightarrow \widehat{ACB} + \widehat{HAC} = 90^\circ \Rightarrow AH \perp BC$.

## Một số bài tập tự luyện

**Bài 1** *(Đề thi HSG huyện Quan Sơn năm học 2016 – 2017)*. Cho tam giác $ABC$ góc $\widehat{BAC}$ nhọn, $AB < AC$. Dựng ra phía ngoài các tam giác $ABD$ vuông cân tại $A$ và tam giác $ACE$ vuông cân tại $A$. Chứng minh rằng:
a) $DC = BE$ và $DC$ vuông góc với $BE$.
b) $BD^2 + CE^2 = BC^2 + DE^2$.
c) Đường thẳng qua $A$ vuông góc với $DE$ cắt $BC$ tại $K$. Chứng minh rằng $K$ là trung điểm của $BC$.

**Bài 2.** Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$. Vẽ ra phía ngoài tam giác đó hai đoạn thẳng $AD$ vuông góc và bằng $AB$; $AE$ vuông góc và bằng $AC$. Kẻ đường cao $AH$ vuông góc với $BC$ tại $H$. Tia đối của tia $AH$ cắt $DE$ tại $M$. Các đường vuông góc $DQ, ER$ lần lượt cắt tia $AM$ tại $Q$ và $R$.
a) Chứng minh rằng: $\triangle AHB = \triangle DQA$.
b) Chứng minh rằng: $\triangle AHC = \triangle ARE$.
c) Chứng tỏ $M$ là trung điểm của cạnh $DE$.

**Bài 3.** Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$. Vẽ ra phía ngoài tam giác đó hai đoạn thẳng $AD$ vuông góc và bằng $AB$; $AE$ vuông góc và bằng $AC$. Gọi $H$ trung điểm của $BC$. Tia đối của tia $AH$ cắt $DE$ tại $M$. Lấy điểm $A'$ trên tia đối của tia $HA$ sao cho $HA = HA'$.
a) Chứng minh rằng: $\triangle AHC = \triangle A'HB$.
b) Chứng minh rằng: $\triangle EAD = \triangle ABA'$.
c) Chứng minh rằng: $AH \perp DE$.

**Bài 4.** Cho tam giác $ABC$ có ba góc nhọn, đường cao $AH$. Ở miền ngoài của tam giác $ABC$ ta vẽ các tam giác vuông cân $ABE$ và $ACF$ đều nhận $A$ làm đỉnh góc vuông. Kẻ $EM, FN$ cùng vuông góc với $AH$ ($M, N$ thuộc $AH$).
a) Chứng minh rằng: $EM + HC = NH$.
b) Chứng minh rằng: $EN \parallel FM$.

**Bài 5.** Cho tam giác $ABC$ có ba góc nhọn, trung tuyến $AM$. Trên nửa mặt phẳng chứa đỉnh $C$ bờ là đường thẳng $AB$ dựng đoạn $AE$ vuông góc với $AB$ và $AE = AB$. Trên nửa mặt phẳng chứa đỉnh $B$ bờ là đường thẳng $AC$ dựng đoạn $AF$ vuông góc với $AC$ và $AF = AC$. Chứng minh rằng:
a) $FB = EC$.
b) $EF = 2AM$.
c) $AM \perp EF$.

**Bài 6.** Cho tam giác $ABC$, $M$ là trung điểm của $BC$. Trên nửa mặt phẳng không chứa $C$ có bờ $AB$, vẽ tia $Ax$ vuông góc với $AB$, trên tia đó lấy điểm $D$ sao cho $AD = AB$. Trên nửa mặt phẳng không chứa $B$ có bờ $AC$ vẽ tia $Ay$ vuông góc với $AC$. Trên tia đó lấy điểm $E$ sao cho $AE = AC$. Chứng minh rằng:
a) $DE = 2AM$.
b) $AM \perp DE$.
