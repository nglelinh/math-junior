---
layout: thtt_article
title: "Một tính chất của hình thang"
slug: 01-mot-tinh-chat-cua-hinh-thang
section: "Dành cho THCS"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 508
month: "10"
year: 2019
magazine_pages: "1–2, 16"
pages: [5, 6, 20]
lang: vi
permalink: /thtt/508/mot-tinh-chat-cua-hinh-thang/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

**Tính chất.** *Đường thẳng nối giao điểm các đường chéo và giao điểm các đường thẳng chứa hai cạnh bên của hình thang thì đi qua trung điểm của hai đáy.* $(*)$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-01-hinh-thang-tc.svg' | relative_url }}" alt="Hình vẽ tính chất hình thang ABCD với O, I, M, N thẳng hàng">
<figcaption>Hình vẽ minh họa tính chất $(*)$ của hình thang.</figcaption>
</figure>

**Chứng minh.** Xét hình thang $ABCD$ ($AB \parallel CD$), $O = AC \cap BD$, $I = AD \cap BC$, $M = IO \cap AB$, $N = IO \cap CD$. Từ $AB \parallel CD$ suy ra:

$$\frac{ND}{MA} = \frac{IN}{IM} = \frac{NC}{MB} = \frac{CD}{AB}, \qquad \frac{ND}{MB} = \frac{ON}{OM} = \frac{NC}{MA} = \frac{CD}{AB}.$$

Do đó $MA = MB,\; NC = ND$ (đpcm).

**Nhận xét.**
1) Vì bốn điểm $I, O, M$ (trung điểm của $AB$) và $N$ (trung điểm của $CD$) thẳng hàng nên đường thẳng đi qua hai trong bốn điểm đó sẽ đi qua hai điểm còn lại.
2) Ngược lại, nếu ba trong bốn điểm $I, O, M, N$ thẳng hàng thì $AB \parallel CD$. Thật vậy, xét trường hợp $I, O, N$ thẳng hàng. Theo định lí Ceva ta có $\dfrac{ND}{NC} \cdot \dfrac{BC}{BI} \cdot \dfrac{AI}{AD} = 1$. Vì $ND = NC$ nên $\dfrac{BC}{BI} = \dfrac{AD}{AI} \Rightarrow AB \parallel DC$. Các trường hợp khác dành cho bạn đọc.
3) Nếu $AD \parallel BC$ thì chỉ có $M, O, N$ thẳng hàng.

Bây giờ ta vận dụng tính chất $(*)$ để giải một số bài toán sau đây.

**Bài toán 1.** *Cho hình thang $ABCD$ ($AB \parallel CD$). Gọi $O = AC \cap BD$. Chỉ dùng thước thẳng, hãy dựng đường thẳng qua $O$ và song song với hai đáy.*

**Lời giải.**

*a) Trường hợp $AD$ và $BC$ cắt nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-02-hinh-thang-b1a.svg' | relative_url }}" alt="Hình vẽ Bài toán 1a">
<figcaption>Hình vẽ Bài toán 1a.</figcaption>
</figure>

- *Cách dựng:* Dựng $I = AD \cap BC$; dựng $N = IO \cap CD$; dựng $E = BN \cap OC$; dựng $F = DE \cap BC$. Nối $O$ với $F$ thì $OF$ là đường thẳng cần dựng.
- *Chứng minh:* Theo tính chất $(*)$ thì $NC = ND$. Theo nhận xét 2 thì $OF \parallel DC$.

*b) Trường hợp $AD \parallel BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-03-hinh-thang-b1b.svg' | relative_url }}" alt="Hình vẽ Bài toán 1b">
<figcaption>Hình vẽ Bài toán 1b.</figcaption>
</figure>

- *Cách dựng:* Dựng đường thẳng qua $C$ cắt tia $BA$ và tia $DA$ lần lượt tại $E$ và $F$; dựng $I = AC \cap BF$; dựng $K = EI \cap BC$. $OK$ là đường thẳng cần dựng.
- *Chứng minh:* Ta có $AF \parallel BC$; theo tính chất $(*)$ thì $EI$ đi qua $K$ là trung điểm của $BC$ mà $OB = OD$ nên $OK \parallel DC$.

**Bài toán 2.** *Gọi $I$ là giao điểm các đường phân giác của $\triangle ABC$. Gọi $D, E, F$ lần lượt là hình chiếu của $I$ trên $BC, CA, AB$. Đường thẳng qua $F$ và song song với $BC$ cắt $AD$ và $DE$ lần lượt tại $M$ và $N$. Chứng minh rằng $MF = MN$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-04-hinh-thang-b2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Qua $A$ kẻ đường thẳng song song với $BC$ cắt $DE, DF$ lần lượt tại $P, Q$. Ta có $CD = CE$ ($\triangle CDI = \triangle CEI$) $\Rightarrow \widehat{D_1} = \widehat{E_1}$, mà $\widehat{D_1} = \widehat{P}$ ($AP \parallel DC$), $\widehat{E_1} = \widehat{E_2}$ nên $\widehat{P} = \widehat{E_2} \Rightarrow AP = AE$. Tương tự $AQ = AF$ mà $AE = AF$ ($\triangle AEI = \triangle AFI$) nên $AP = AQ$. Lại có $FN \parallel QP$ do đó $MF = MN$.

**Bài toán 3.** *Cho $\triangle ABC$ cân tại $A$. Lấy điểm $I$ trong tam giác sao cho $\widehat{ABI} = \widehat{BCI}$. Gọi $D, E, F$ lần lượt là hình chiếu của $I$ trên $BC, CA, AB$. Gọi $P = IB \cap DF$, $Q = IC \cap DE$. Hai đường tròn ngoại tiếp các tam giác $IFP$ và $IEQ$ cắt nhau tại $K \neq I$. Chứng minh rằng $KI$ đi qua trung điểm của $BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-05-hinh-thang-b3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Các tứ giác $BDIF, CDIE$ nội tiếp nên suy ra $\widehat{FDI} = \widehat{FBI} = \widehat{BCI}$ và $\widehat{EDI} = \widehat{ECI} = \widehat{CBI}$. Do đó:

$$\widehat{PIQ} + \widehat{PDQ} = \widehat{PIQ} + \widehat{FDI} + \widehat{EDI} = \widehat{BIC} + \widehat{BCI} + \widehat{CBI} = 180^\circ \Rightarrow \text{tứ giác } PIQD \text{ nội tiếp.}$$

Từ đó $\widehat{IPQ} = \widehat{IDQ} = \widehat{ICE} = \widehat{IBC} \Rightarrow PQ \parallel BC$. $KI$ cắt $BC, PQ$ lần lượt tại $M, N$. Các tứ giác $FKIP, BFID$ nội tiếp và $PQ \parallel BC$ suy ra $\widehat{NKP} = \widehat{IFP} = \widehat{IBC} = \widehat{IPN}$. Do đó $\triangle NKP \backsim \triangle NPI \Rightarrow NP^2 = NI \cdot NK$. Tương tự $NQ^2 = NI \cdot NK$, suy ra $NP = NQ$. Kết hợp với $PQ \parallel BC$, suy ra $MB = MC$ (đpcm).

**Bài toán 4.** *Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} = 120^\circ$. $M$ là một điểm thay đổi trên cạnh $BC$. Kẻ $MD \perp AB$ tại $D$, $ME \perp AC$ tại $E$. Gọi $I$ là trung điểm của $DE$. Chứng minh rằng $MI$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-06-hinh-thang-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Vẽ tam giác đều $BCF$ với $F$ và $A$ nằm cùng phía đối với $BC$. Gọi $P$ và $Q$ lần lượt là giao điểm của $MD, ME$ với $FB, FC$, $N = PQ \cap FM$.

Ta có $\widehat{ABF} = \widehat{ABC} = \widehat{ACF} = \widehat{ACB} = 30^\circ$ nên $A$ là tâm của tam giác đều $BCF$. Từ đó $MP \parallel QF$ (cùng vuông góc với $AB$); $MQ \parallel PF$ (cùng vuông góc với $AC$). Suy ra $MPFQ$ là hình bình hành nên $NP = NQ$. $\triangle BPM$ có $\widehat{DBM} = \widehat{DBP}$ và $BD \perp MP$ nên $DM = DP$. Tương tự $EM = EQ$. Do đó $DE$ là đường trung bình của $\triangle MPQ$ nên $DE \parallel PQ$, mà $ID = IE$ suy ra $M, I, N$ thẳng hàng. Do đó $M, I, F$ thẳng hàng. Vậy $MI$ đi qua điểm cố định $F$.

**Bài toán 5.** *Từ điểm $A$ ở ngoài đường tròn $(O)$ vẽ tiếp tuyến $AB$ ($B$ là tiếp điểm) và cát tuyến $ACD$ không qua $O$ ($AC < AD$). Vẽ đường kính $BE$. Gọi $I$ và $K$ lần lượt là giao điểm của $AO$ với $EC$ và $ED$. Chứng minh rằng $OI = OK$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/508/figures/hinh-06b-hinh-thang-b5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** Vẽ $OH \perp CD$ tại $H$, $CF \parallel IK$ ($F \in ED$), $CF$ cắt $BE$ tại $J$. Ta có $\widehat{ABO} = \widehat{AHO} = 90^\circ \Rightarrow ABHO$ nội tiếp $\Rightarrow \widehat{OBH} = \widehat{OAH} = \widehat{JCH} \Rightarrow CJHB$ nội tiếp $\Rightarrow \widehat{BJH} = \widehat{BCH} = \widehat{BED} \Rightarrow JH \parallel FD$. Mà $HC = HD$ ($OH \perp CD$) nên $JC = JF$. Ta lại có $IK \parallel CF$ suy ra $OI = OK$.

## Bài tập

1. Cho trước đường tròn có tâm $O$ và $M$ là một điểm bất kỳ. Chỉ dùng thước thẳng hãy dựng đường thẳng qua $M$ và vuông góc với đường thẳng $d$ cho trước.
2. Cho trước đường tròn có tâm $O$. Chỉ dùng thước thẳng hãy dựng cạnh tam giác đều, cạnh hình vuông, cạnh lục giác đều nội tiếp đường tròn $(O)$.
3. Cho hình thang $ABCD$ ($AB \parallel CD$). Gọi $O = AC \cap BD$. Qua $O$ vẽ đường thẳng song song với $AB$ cắt $AD, BC$ lần lượt tại $M, N$. Chứng minh $OM = ON$.
4. Trên các cạnh $AB, BC, CA$ của $\triangle ABC$ lần lượt lấy các điểm $D, E, F$ sao cho $AE, BF, CD$ đồng quy tại $I$. Đường thẳng qua $I$ và song song với $BC$ cắt $ED, EF$ tại $M, N$. Chứng minh rằng $IM = IN$.
5. Cho $\triangle ABC$ có $BC < BA$, đường phân giác $BE$ và đường trung tuyến $BD$. Đường thẳng qua $C$ và vuông góc với $BE$ cắt $BE, BD$ lần lượt tại $F, G$. Chứng minh rằng đường thẳng $DF$ đi qua trung điểm của $GE$.
6. Cho $\triangle ABC$. Lấy các điểm $M, N, P$ lần lượt trên các cạnh $BC, CA, AB$. Nối $AM$ cắt $BN$ và $CP$ lần lượt tại $I$ và $K$, $BN$ cắt $CP$ tại $J$. Chứng minh rằng nếu $S_{AIN} = S_{BJP} = S_{CKM} = S_{IJK}$ thì $S_{APJI} = S_{BMKJ} = S_{CNIK}$.
7. Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Vẽ tiếp tuyến chung $CD$ ($C \in (O), D \in (O')$ và $CD$ gần $B$ hơn $A$). Qua $A$ vẽ $EF \parallel CD$ ($E \in (O), F \in (O')$). Đường thẳng vuông góc với $EF$ tại $A$ cắt $EC$ tại $I$. Gọi $M$ là trung điểm của $EF$. Chứng minh rằng $CD, IM$ và $AB$ đồng quy.
