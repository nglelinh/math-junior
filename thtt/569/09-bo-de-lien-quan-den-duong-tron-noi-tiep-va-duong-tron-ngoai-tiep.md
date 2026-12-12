---
layout: thtt_article
title: "Bổ đề liên quan đến đường tròn nội tiếp và đường tròn ngoại tiếp"
slug: "bo-de-lien-quan-den-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 569
month: 11
year: 2024
magazine_pages: "32–38"
pages: "32–38"
lang: vi
permalink: /thtt/569/bo-de-lien-quan-den-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Đường tròn nội tiếp và đường tròn bàng tiếp là chủ đề trọng tâm của hình học phẳng Olympic. Bài viết xuất phát từ một bổ đề kinh điển để giải quyết trọn vẹn chín bài toán chọn lọc trong nước và quốc tế.

## Bổ đề nền tảng

**Bổ đề.** *Cho tam giác $ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Gọi $P, Q, M$ là trung điểm $AB, AC, BC$; $T = DI \cap EF$; $DJ$ là đường kính của $(I)$; đường tròn bàng tiếp góc $A$ tiếp xúc $BC$ tại $N$. Khi đó:*
- a) *Các đường thẳng $CI, PQ, DF$ đồng quy tại $X$, và $X$ nằm trên đường tròn đường kính $AI$.*
- b) *Ba điểm $A, T, M$ thẳng hàng.*
- c) *Ba điểm $A, J, N$ thẳng hàng và $BD = CN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bo-de.svg' | relative_url }}" alt="Hình vẽ Bổ đề đường tròn nội tiếp">
  <figcaption>Minh họa các tính chất a), b), c) của Bổ đề.</figcaption>
</figure>

## Khai thác bổ đề qua các bài toán Olympic

**Bài 1 (Iran TST 2009).** *Cho $\triangle ABC$ có $(I)$ tiếp xúc $BC, AB, AC$ tại $D, E, F$. Gọi $M$ là hình chiếu của $D$ trên $EF$; $P$ là trung điểm $DM$; $H$ là trực tâm $\triangle IBC$. Chứng minh $PH$ đi qua trung điểm $EF$.*

*Lời giải.* Gọi $N$ là trung điểm $EF$, $T$ đối xứng $N$ qua $I$, $Q = DT \cap EF$. Theo bổ đề, $CI, HB, EF$ đồng quy tại $C_1$ và $BI, HC, EF$ đồng quy tại $B_1$. Suy ra $I$ là trực tâm $\triangle HBC$ nên $I$ là tâm nội tiếp $\triangle DC_1B_1$ với đường kính $NT$, còn $H$ là tâm bàng tiếp góc $\widehat{B_1DC_1}$, nên $Q$ là tiếp điểm đường tròn bàng tiếp đó với $B_1C_1$, hay $HQ \perp B_1C_1$. Do $DM \parallel NT$ và $IN = IT$ nên $D(MI, NT) = -1 \Rightarrow H(MI, NQ) = -1$. Kết hợp $DM \parallel HQ$, suy ra $HN$ cắt $DM$ tại trung điểm $P$ của $DM$, tức $H, N, P$ thẳng hàng.

**Bài 2.** *Giữ giả thiết Bài 1; gọi $N, P$ là trung điểm $EF, MD$; $B_1 = BI \cap CH,\ C_1 = CI \cap BH$; $G$ là điểm Gergonne của $\triangle ABC$ (đồng quy của $AD, BF, CE$).*
a) *Chứng minh $H, G, N, P$ thẳng hàng.*
b) *$NG$ cắt lại đường tròn $(w)$ tâm $I$ bán kính $IN$ tại $Z$. Chứng minh $(ZB_1C_1)$ tiếp xúc với $(w)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bai1-2.svg' | relative_url }}" alt="Hình vẽ Bài 1 và Bài 2">
  <figcaption>Hình vẽ minh họa Bài 1 và Bài 2.</figcaption>
</figure>

*Lời giải.*
a) Gọi $S = EF \cap BC$ và $T = EF \cap AD$. Ta có $E(SD, BC) = -1 \Rightarrow E(TD, AG) = -1 \Rightarrow N(TD, AG) = -1$. Kết hợp $NA \parallel DM$ suy ra $G, N, P$ thẳng hàng; kết hợp Bài 1 có bốn điểm $H, G, N, P$ thẳng hàng.
b) Gọi $R$ là giao của $B_1C_1$ với tiếp tuyến của $(w)$ tại $Z$, và $(w)$ cắt $(HB_1IC_1)$ tại $K, Q$. Xét cực – đối cực đối với $(w)$: $HZ$ là đối cực của $R \Rightarrow R$ nằm trên đối cực của $H$ (định lí La Hire). Mặt khác $HI \perp QK \Rightarrow QK$ là đối cực của $H$. Do đó $R, Q, K$ thẳng hàng, suy ra $\overline{RB_1}\cdot\overline{RC_1} = \overline{RK}\cdot\overline{RQ} = RZ^2$, nên $RZ$ tiếp xúc $(ZB_1C_1)$. Vậy $(ZB_1C_1)$ tiếp xúc $(w)$ tại $Z$.

**Bài 3 (Chọn ĐT Sơn La 2021–2022).** *Cho $\triangle ABC$ có $(I)$ tiếp xúc $BC, AC, AB$ tại $D, E, F$. Trung điểm $DE, DF$ là $M, N$; trung trực $MC$ và $NB$ cắt nhau tại $P$. Chứng minh $(PBC)$ tiếp xúc $(I)$.*

*Lời giải.* Gọi $J$ đối xứng $D$ qua $P$, $K$ là trung điểm $MC$. Vì $PK \parallel JC$ và $PK \perp IC$ nên $JC \perp IC$; tương tự $JB \perp IB$, nên $J$ là tâm bàng tiếp góc $A$. Theo Bài 2, nếu $DJ$ cắt lại $(I)$ tại $G$ thì $(GBC)$ tiếp xúc $(I)$ $(1)$.
Mặt khác $\triangle FGD \sim \triangle DBJ \Rightarrow \dfrac{FN}{FG} = \dfrac{DP}{DB} \Rightarrow \triangle FGN \sim \triangle DBP \Rightarrow \widehat{FGN} = \widehat{DBP}$. Do $GB, GN$ đẳng giác nên $\widehat{BGP} = \widehat{FGN} = \widehat{DBP}$. Lại có $\overline{IN}\cdot\overline{IB} = ID^2 = \overline{IM}\cdot\overline{IC} \Rightarrow BNMC$ nội tiếp đường tròn tâm $P$, nên $\triangle PBC$ cân tại $P \Rightarrow \widehat{DBP} = \widehat{BCP} = \widehat{BGP}$, tức $GBPC$ nội tiếp $(2)$. Từ $(1), (2)$ suy ra $(PBC)$ tiếp xúc $(I)$.

**Bài 4 (Chọn ĐT Kiên Giang 2024–2025).** *Cho $\triangle ABC$ có tâm ngoại tiếp $O$, nội tiếp $I$, $(I)$ tiếp xúc $BC$ tại $D$, đường cao $AH$, tâm bàng tiếp $I_a$, $J$ là trung điểm cung $BC$ không chứa $A$ của $(O)$. Kẻ $I_aN \perp BC$; $(JDN)$ cắt $AJ$ tại $K \neq J$; $Q$ đối xứng $I$ qua $BC$. Chứng minh $H, Q, I_a$ thẳng hàng và $HK \perp AJ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bai3-4.svg' | relative_url }}" alt="Hình vẽ Bài 3 và Bài 4">
  <figcaption>Hình vẽ minh họa Bài 3 (trái) và Bài 4 (phải).</figcaption>
</figure>

*Lời giải.* Gọi $T = I_aD \cap AH$; theo bổ đề $T$ là trung điểm $AH$. Gọi $Q' = ID \cap I_aH$, theo định lí Thales $\dfrac{ID}{AT} = \dfrac{I_aD}{I_aT} = \dfrac{DQ'}{TH} \Rightarrow ID = DQ' \Rightarrow Q' \equiv Q$, nên $H, Q, I_a$ thẳng hàng.
Gọi $L = AI \cap BC,\ M$ là trung điểm $BC$, $G$ là giao điểm thứ hai của $JO$ với $(JDN)$. Theo bổ đề $MD = MN$ nên $J, M, G, O$ nằm trên trung trực $DN \Rightarrow \widehat{GKL} = \widehat{LMG} = 90^\circ \Rightarrow KGML$ nội tiếp đường tròn $(w)$. Vì $IQ \parallel I_aN$ và $DQ = DI$ nên $I_a(QI, DN) = -1 \Rightarrow (HL, DN) = -1$. Theo hệ thức Maclaurin: $\overline{HM}\cdot\overline{HL} = \overline{HD}\cdot\overline{HN} \Rightarrow \mathscr{P}_{H/(JDN)} = \mathscr{P}_{H/(w)}$, nên $H, K, G$ thẳng hàng. Vậy $HK \perp AJ$.

**Bài 5 (Taiwan TST 2015).** *Cho $\triangle ABC$ không cân, $(I)$ tiếp xúc $AC, AB$ tại $E, F$. Tiếp tuyến của $(AEF)$ tại $E, F$ cắt nhau tại $S$; $T = EF \cap BC$. Chứng minh đường tròn Euler của $\triangle IBC$ trực giao với đường tròn đường kính $ST$.*

*Lời giải.* Gọi $X$ trung điểm $BC$, $D$ tiếp điểm $(I)$ trên $BC$, $J = AS \cap EF$, $R = DI \cap EF$, $K = RS \cap BC$, $H$ trực tâm $\triangle IBC$, $M, N$ là hình chiếu của $C, B$ trên $BH, CH$. Theo bổ đề, $A, R, X$ thẳng hàng và $M, N \in EF$. Xét cực – đối cực với đường tròn Euler $(w)$ của $\triangle IBC$: $R(AI, JS) = -1 \Rightarrow R(XD, TK) = -1$, nên $T, K$ liên hợp; và $H(TD, BC) = -1 \Rightarrow H(TR, MN) = -1$, nên $T, R$ liên hợp. Vậy $KR$ là đối cực của $T$ đối với $(w)$; mà $S \in KR$ nên $T, S$ liên hợp, tức $(w)$ trực giao với đường tròn đường kính $ST$.

**Bài 6 (Trường Đông Toán học Hà Nội 2015).** *Cho $\triangle ABC$ có $(I)$ tiếp xúc $AC, AB$ tại $E, F$. Gọi $G, H$ đối xứng $E, F$ qua $I$; $P = HG \cap BC$; $M, N \in IP$ sao cho $CN \perp IB,\ BM \perp IC$. Chứng minh $I$ là trung điểm $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bai5-6.svg' | relative_url }}" alt="Hình vẽ Bài 5 và Bài 6">
  <figcaption>Hình vẽ minh họa Bài 5 (trái) và Bài 6 (phải).</figcaption>
</figure>

*Lời giải.* Theo bổ đề, $BM, EF, CI$ đồng quy tại $S$ và $CN, EF, BI$ đồng quy tại $T$, nên $BSTC$ nội tiếp đường tròn tâm $J$ (trung điểm $BC$). Phép đối xứng tâm $I$ biến $D \leftrightarrow K,\ P \leftrightarrow Q,\ E \leftrightarrow G,\ F \leftrightarrow H$, nên $KQ$ tiếp xúc $(I)$ và $F, E, Q$ thẳng hàng. Gọi $AK$ cắt lại $(I)$ tại $L$ và cắt $BC$ tại $V$: tứ giác $FKEL$ điều hòa $\Rightarrow QL$ tiếp xúc $(I) \Rightarrow AV \perp MN$. Theo bổ đề $VJ = JD \Rightarrow IJ \parallel AV \Rightarrow IJ \perp MN$. Áp dụng định lí con bướm trong đường tròn $(J)$, ta có $I$ là trung điểm $MN$.

**Bài 7 (Taiwan TST 2017).** *Cho $\triangle ABC$ ($BC > AB$), $L$ bất kỳ trên phân giác góc $B$; $P, Q$ là hình chiếu của $A, C$ trên $BL$; $M, N$ là trung điểm $AC, BC$; $O$ là tâm ngoại tiếp $\triangle PQM$, $(O)$ cắt lại $AC$ tại $H$. Chứng minh $H, M, N, O$ đồng viên.*

*Lời giải.* Gọi $T = BL \cap AC,\ K$ trung điểm $AB$. Theo bổ đề, $N, M, Q$ thẳng hàng và $M, P, K$ thẳng hàng, suy ra $\widehat{MPQ} = \dfrac{\widehat{ABC}}{2} = \widehat{MQP}$, tức $\triangle MPQ$ cân tại $M \Rightarrow HM$ phân giác $\widehat{PHQ}$. Do $\triangle BAP \sim \triangle BCQ$ nên $(BT, PQ) = -1 \Rightarrow H(BT, PQ) = -1 \Rightarrow BH \perp AC$. Vậy $H, M, N$ thuộc đường tròn Euler của $\triangle ABC$. Ta có $\widehat{HOM} = 2\widehat{HQM} = 2\widehat{BTA} = \widehat{ABC} + 2\widehat{BCA} = 180^\circ - \widehat{HNM}$, nên $H, M, N, O$ đồng viên.

**Bài 8 (Chọn ĐT TP. Hồ Chí Minh 2020–2021).** *Cho $\triangle ABC$ nhọn không cân, $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; tia $AI$ cắt $DE, DF$ tại $X, Y$; đường tròn đường kính $XY$ cắt $BC$ tại $S, T$. Chứng minh tiếp tuyến tại $X, Y$ của $(DXY)$ cắt nhau trên đường cao từ $A$ và $AX\cdot AY = AS\cdot AT$.*

*Lời giải.* Theo bổ đề, $X, Y$ là hình chiếu của $B, C$ trên $AI$. Gọi $K$ trung điểm $BC$, $(KXY)$ cắt lại $BC$ tại $H$, $Z$ là giao hai tiếp tuyến tại $X, Y$ của $(DXY)$, $L = AI \cap BC$. Theo Bài 7: $S(AL, XY) = -1$ và $SX \perp SY$ nên $SX, SY$ là phân giác trong và ngoài của $\widehat{AST}$; tương tự $TX, TY$ cho $\widehat{ATS}$. Vậy $X, Y$ là tâm nội tiếp và bàng tiếp góc $A$ của $\triangle SAT \Rightarrow \triangle ASX \sim \triangle AYT \Rightarrow AX\cdot AY = AS\cdot AT$. Cũng theo Bài 7, $AH \perp BC$ và $HK$ là phân giác trong $\widehat{XHY}$; lại có $KX = KY = KD$ nên $K$ là tâm $(DXY) \Rightarrow \widehat{ZXK} = \widehat{ZYK} = 90^\circ \Rightarrow Z$ là điểm chính giữa cung lớn $XY$ của $(KXY)$, nên $Z$ thuộc phân giác ngoài $\widehat{XHY}$, tức $Z \in AH$.

**Bài 9 (Japan MO 2019).** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$, trung điểm $M$ của $BC$. Đường cao từ $A$ cắt đường thẳng qua $M$ vuông góc $AI$ tại $K$. Chứng minh đường tròn đường kính $AK$ tiếp xúc $(I)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bai7-8-9.svg' | relative_url }}" alt="Hình vẽ Bài 7, Bài 8 và Bài 9">
  <figcaption>Hình vẽ minh họa Bài 7 (trái), Bài 8 (giữa) và Bài 9 (phải).</figcaption>
</figure>

*Lời giải.* Kẻ đường kính $DS$ của $(I)$, $AS$ cắt lại $(I)$ tại $Q$ và cắt $BC$ tại $T$; $G = MK \cap AI$. Theo bổ đề $MT = MD = MQ$, suy ra $MQ$ tiếp xúc $(I)$ nên $I, D, G, M, Q$ cùng thuộc đường tròn $(w_1)$. Gọi $(w_2)$ là đường tròn tâm $M$ ngoại tiếp $\triangle DTQ$, cắt lại $AI$ tại $X, Y$. Theo Bài 8, $KX, KY$ tiếp xúc $(w_2)$ nên $KX^2 = KY^2 = \overline{KG}\cdot\overline{KM} \Rightarrow \mathscr{P}_{K/(w_1)} = \mathscr{P}_{K/(w_2)} \Rightarrow K, D, Q$ thẳng hàng. Vì $DS \parallel AK$, theo định lí Reim suy ra đường tròn đường kính $AK$ tiếp xúc $(I)$ tại $Q$.

## Bài tập tự luyện

**Bài 1 (Chọn ĐT Bắc Ninh 2022–2023).** Cho $\triangle ABC$ nhọn không cân ($AB < AC$), $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; $H$ là hình chiếu $A$ trên $BC$, $N$ trung điểm $AH$; $DN$ cắt $AC, AB$ tại $J, S$; $P = BJ \cap CS$; $DA, DP$ cắt lại $(I)$ tại $G, L$.
a) Gọi $X = BC \cap AP$. Chứng minh $GX$ tiếp xúc $(I)$.
b) Chứng minh $B, C, G, L$ đồng viên.

**Bài 2 (China TST 2017).** Cho $\triangle ABC$ không cân có $D, E, F$ là trung điểm $BC, CA, AB$. Tiếp tuyến qua $D$ (khác $BC$) của $(I)$ cắt $EF$ tại $X$; định nghĩa $Y, Z$ tương tự. Chứng minh $X, Y, Z$ thẳng hàng.

**Bài 3 (USA TST 2015).** Cho $\triangle ABC$ không cân, $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; $M$ trung điểm $BC$; $Q \in (I)$ sao cho $\widehat{AQD} = 90^\circ$; $P$ nằm trong $\triangle ABC$ trên $AI$ sao cho $MD = MP$. Chứng minh $\widehat{PQE} = 90^\circ$ hoặc $\widehat{PQF} = 90^\circ$.

**Bài 4.** Cho $\triangle ABC$ có $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; $K$ hình chiếu $D$ trên $EF$; $H$ trực tâm $\triangle IEF$; $G$ là điểm Gergonne của $\triangle ABC$.
a) Chứng minh $H, G, K$ thẳng hàng.
b) $DF, DE$ cắt lại $(EIF)$ tại $Q, P$; $S$ hình chiếu $I$ trên $AD$. Chứng minh $(DPQ)$ và $(HSA)$ trực giao.
