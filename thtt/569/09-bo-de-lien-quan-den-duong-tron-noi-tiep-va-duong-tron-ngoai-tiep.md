---
layout: thtt_article
title: "Bổ đề liên quan đến đường tròn nội tiếp và đường tròn ngoại tiếp"
slug: "09-bo-de-lien-quan-den-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 569
month: 11
year: 2024
magazine_pages: "32–38"
lang: vi
permalink: /thtt/569/09-bo-de-lien-quan-den-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-ppgiaitoan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Đường tròn nội tiếp và đường tròn bàng tiếp là chủ đề kinh điển của hình học phẳng olympiad. Bài viết giới thiệu một bổ đề ba ý quen thuộc cùng 9 bài toán chọn lọc khai thác sức mạnh của bổ đề này.

### Bổ đề nền tảng

**Bổ đề.** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $P, Q, M$ là trung điểm $AB, AC, BC$; $T = DI \cap EF$; $DJ$ là đường kính của $(I)$; đường tròn bàng tiếp góc $\widehat{BAC}$ tiếp xúc với $BC$ tại $N$. Khi đó:*
a) *Ba đường thẳng $CI, PQ, DF$ đồng quy tại $X$, và $X$ nằm trên đường tròn đường kính $AI$ (hay $\widehat{AXC} = 90^\circ$).*
b) *Ba điểm $A, T, M$ thẳng hàng.*
c) *Ba điểm $A, J, N$ thẳng hàng và $BD = CN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-bd.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề cơ bản về đường tròn nội tiếp">
  <figcaption>Minh họa Bổ đề cơ bản</figcaption>
</figure>

---

### Các bài toán áp dụng

**Bài 1 (Iran TST 2009).** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, AB, AC$ lần lượt tại $D, E, F$. Gọi $M$ là hình chiếu của $D$ lên $EF$, $P$ là trung điểm $DM$, $H$ là trực tâm $\triangle IBC$. Chứng minh $PH$ đi qua trung điểm của $EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b1.svg' | relative_url }}" alt="Hình vẽ Bài 1 Iran TST 2009">
  <figcaption>Hình vẽ Bài 1 (Iran TST 2009)</figcaption>
</figure>

**Lời giải.** Gọi $N$ là trung điểm $EF$, $T$ đối xứng $N$ qua $I$, $Q = DT \cap EF$. Theo bổ đề, $CI, HB, EF$ đồng quy tại $C_1$ và $BI, HC, EF$ đồng quy tại $B_1$. Suy ra $I$ là trực tâm $\triangle HBC$, tức $I$ là tâm nội tiếp $\triangle DC_1B_1$ có $NT$ là đường kính, còn $H$ là tâm bàng tiếp góc $\widehat{B_1DC_1}$ của $\triangle DC_1B_1$.
Cũng theo bổ đề, $Q$ là tiếp điểm của đường tròn bàng tiếp đó với $B_1C_1$, nên $HQ \perp B_1C_1$.
Vì $DM \parallel NT$ và $IN = IT$, ta có $D(MI, NT) = -1 \Rightarrow H(MI, NQ) = -1$. Kết hợp với $DM \parallel HQ$, suy ra $HN$ cắt $DM$ tại trung điểm $P$ của $DM$. Vậy $P, H, N$ thẳng hàng.

---

**Bài 2.** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, AB, AC$ tại $D, E, F$. Gọi $M$ là hình chiếu của $D$ lên $EF$; $N, P$ là trung điểm $EF, MD$; $H$ là trực tâm $\triangle IBC$; $B_1 = BI \cap CH$, $C_1 = CI \cap BH$; $G$ là điểm Gergonne của $\triangle ABC$ (giao của $AD, BF, CE$).*
a) *Chứng minh bốn điểm $H, G, N, P$ thẳng hàng.*
b) *Đường thẳng $NG$ cắt lại đường tròn $(w)$ tâm $I$ bán kính $IN$ tại $Z$. Chứng minh $(ZB_1C_1)$ tiếp xúc với $(w)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b2a.svg' | relative_url }}" alt="Hình vẽ Bài 2a">
  <figcaption>Hình vẽ Bài 2a</figcaption>
</figure>

**Lời giải.**
a) Gọi $S = EF \cap BC$ và $T = EF \cap AD$. Ta có hàng điểm điều hòa $E(SD, BC) = -1 \Rightarrow E(TD, AG) = -1 \Rightarrow N(TD, AG) = -1$.
Kết hợp với $NA \parallel DM$ suy ra $G, N, P$ thẳng hàng. Cùng với kết quả Bài 1 ($H, N, P$ thẳng hàng), ta được $H, G, N, P$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b2b.svg' | relative_url }}" alt="Hình vẽ Bài 2b">
  <figcaption>Hình vẽ Bài 2b</figcaption>
</figure>

b) Gọi $R$ là giao của $B_1C_1$ với tiếp tuyến của $(w)$ tại $Z$; $(w)$ và $(HB_1IC_1)$ cắt nhau tại $K, Q$. Xét cực và đối cực đối với $(w)$: $HZ$ là đường đối cực của $R$, nên theo định lý La Hire, $R$ thuộc đường đối cực của $H$ $(1)$.
Lại có $HI \perp QK$ nên $QK$ chính là đường đối cực của $H$ $(2)$. Từ $(1)$ và $(2)$ suy ra $R, Q, K$ thẳng hàng.
Do đó $\overline{RB_1} \cdot \overline{RC_1} = \overline{RK} \cdot \overline{RQ} = RZ^2$, hay $RZ$ cũng là tiếp tuyến của $(ZB_1C_1)$. Vậy $(ZB_1C_1)$ tiếp xúc với $(w)$ tại $Z$.

---

**Bài 3 (Chọn Đội tuyển Sơn La 2021–2022).** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, AC, AB$ tại $D, E, F$. Gọi $M, N$ là trung điểm $DE, DF$; đường trung trực của $MC$ và $NB$ cắt nhau tại $P$. Chứng minh $(PBC)$ tiếp xúc với $(I)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b3.svg' | relative_url }}" alt="Hình vẽ Bài 3 Chọn Đội tuyển Sơn La 2021-2022">
  <figcaption>Hình vẽ Bài 3 (Sơn La 2021–2022)</figcaption>
</figure>

**Lời giải.** Gọi $J$ đối xứng $D$ qua $P$ và $K$ là trung điểm $MC$. Do $PK \parallel JC$ và $PK \perp IC$ nên $JC \perp IC$; tương tự $JB \perp IB$, suy ra $J$ là tâm đường tròn bàng tiếp góc $\widehat{BAC}$ của $\triangle ABC$.
Theo Bài 2, nếu $DJ$ cắt lại $(I)$ tại $G$ thì $(GBC)$ tiếp xúc với $(I)$ $(1)$.
Mặt khác $\widehat{BJD} = \widehat{FDG}$ và $\widehat{BDJ} = \widehat{GDC} = \widehat{GFD}$, nên $\triangle FGD \sim \triangle DBJ$, suy ra:
$$\frac{FD}{FG} = \frac{DJ}{DB} \Leftrightarrow \frac{2FN}{FG} = \frac{2DP}{DB} \Leftrightarrow \frac{FN}{FG} = \frac{DP}{DB}.$$
Từ đó $\triangle FGN \sim \triangle DBP \Rightarrow \widehat{FGN} = \widehat{DBP}$. Do $GB, GN$ đẳng giác nên $\widehat{FGN} = \widehat{BGD} = \widehat{BGP}$.
Lại có $\overline{IN} \cdot \overline{IB} = ID^2 = \overline{IM} \cdot \overline{IC}$, nên $BNMC$ nội tiếp đường tròn tâm $P$. Suy ra $\triangle PBC$ cân tại $P$, do đó $\widehat{DBP} = \widehat{CBP} = \widehat{BCP} = \widehat{BGP}$, hay $GBPC$ nội tiếp $(2)$.
Từ $(1)$ và $(2)$ suy ra $(PBC)$ tiếp xúc với $(I)$.

---

**Bài 4 (Chọn Đội tuyển Kiên Giang 2024–2025).** *Cho $\triangle ABC$ có tâm ngoại tiếp $O$, tâm nội tiếp $I$; $(I)$ tiếp xúc $BC$ tại $D$; đường cao $AH$ ($H \in BC$). Gọi $I_a$ là tâm bàng tiếp góc $\widehat{CAB}$, $J$ là điểm chính giữa cung $BC$ không chứa $A$ của $(O)$. Hạ $I_aN \perp BC$ ($N \in BC$). $(JDN)$ cắt $AJ$ tại $K \neq J$. Gọi $Q$ đối xứng $I$ qua $BC$. Chứng minh $H, Q, I_a$ thẳng hàng và $HK \perp AJ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b4.svg' | relative_url }}" alt="Hình vẽ Bài 4 Chọn Đội tuyển Kiên Giang 2024-2025">
  <figcaption>Hình vẽ Bài 4 (Kiên Giang 2024–2025)</figcaption>
</figure>

**Lời giải.** Gọi $T = I_aD \cap AH$. Theo kết quả quen thuộc (từ bổ đề), $T$ là trung điểm $AH$. Gọi $Q' = ID \cap I_aH$. Theo định lý Thales:
$$\frac{ID}{AT} = \frac{I_aD}{I_aT} = \frac{DQ'}{TH} \Rightarrow ID = DQ' \Rightarrow Q \equiv Q',$$
nên $H, Q, I_a$ thẳng hàng.

Gọi $L = AI \cap BC$, $M$ là trung điểm $BC$, $G = JO \cap (JDN)$ ($G \neq J$). Theo bổ đề, $MD = MN$, nên $J, M, G, O$ cùng nằm trên đường trung trực của $DN$. Suy ra $\widehat{GKL} = \widehat{LMG} = 90^\circ$, tức tứ giác $KGML$ nội tiếp đường tròn $(w)$.
Vì $IQ \parallel I_aN$ và $DQ = DI$, ta có $I_a(QI, DN) = -1 \Rightarrow (HL, DN) = -1$. Theo hệ thức Maclaurin: $\overline{HM} \cdot \overline{HL} = \overline{HD} \cdot \overline{HN}$, tức $\mathcal{P}_{H/(JDN)} = \mathcal{P}_{H/(w)}$. Vậy $H, K, G$ thẳng hàng, suy ra $HK \perp AJ$.

---

**Bài 5 (Taiwan TST 2015).** *Cho $\triangle ABC$ không cân có đường tròn nội tiếp $(I)$ tiếp xúc với $AC, AB$ tại $E, F$. Tiếp tuyến của $(AEF)$ tại $E, F$ cắt nhau tại $S$. Gọi $T = EF \cap BC$. Chứng minh đường tròn Euler của $\triangle IBC$ trực giao với đường tròn đường kính $ST$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b5.svg' | relative_url }}" alt="Hình vẽ Bài 5 Taiwan TST 2015">
  <figcaption>Hình vẽ Bài 5 (Taiwan TST 2015)</figcaption>
</figure>

**Lời giải.** Gọi $X$ là trung điểm $BC$, $D$ là tiếp điểm của $(I)$ với $BC$, $J = AS \cap EF$, $R = DI \cap EF$, $K = RS \cap BC$. Theo bổ đề, $A, R, X$ thẳng hàng. Gọi $H$ là trực tâm $\triangle IBC$; $M, N$ lần lượt là hình chiếu của $C, B$ trên $BH, CH$; cũng theo bổ đề, $M, N \in EF$.
Xét cực và đối cực đối với đường tròn Euler $(w)$ của $\triangle IBC$:
- $R(AI, JS) = -1 \Rightarrow R(XD, TK) = -1$, nên $T$ và $K$ liên hợp $(1)$.
- $H(TD, BC) = -1 \Rightarrow H(TR, MN) = -1$, nên $T$ và $R$ liên hợp $(2)$.

Từ $(1)$ và $(2)$ suy ra $KR$ là đường đối cực của $T$ đối với $(w)$. Vì $S \in KR$, hai điểm $T, S$ liên hợp đối với $(w)$, nên đường tròn đường kính $ST$ trực giao với $(w)$.

---

**Bài 6 (Trường Đông Toán học Hà Nội 2015).** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc $AC, AB$ tại $E, F$. Gọi $G, H$ đối xứng với $E, F$ qua $I$; $P = HG \cap BC$. Các điểm $M, N \in IP$ sao cho $CN \perp IB$, $BM \perp IC$. Chứng minh $I$ là trung điểm $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b6.svg' | relative_url }}" alt="Hình vẽ Bài 6 Trường Đông Toán học Hà Nội 2015">
  <figcaption>Hình vẽ Bài 6 (Trường Đông Toán học Hà Nội 2015)</figcaption>
</figure>

**Lời giải.** Theo bổ đề, $BM, EF, CI$ đồng quy tại $S$ và $CN, EF, BI$ đồng quy tại $T$, suy ra $BSTC$ nội tiếp đường tròn tâm $J$ (trung điểm $BC$). Gọi $D$ là tiếp điểm của $(I)$ với $BC$. Phép đối xứng tâm $I$ ($Đ_I$) biến $D \leftrightarrow K$, $P \leftrightarrow Q$, $E \leftrightarrow G$, $F \leftrightarrow H$, nên $KQ$ là tiếp tuyến của $(I)$ và $F, E, Q$ thẳng hàng.
Gọi $AK$ cắt lại $(I)$ tại $L$ và cắt $BC$ tại $V$. Tứ giác $FKEL$ điều hòa nên $QL$ là tiếp tuyến của $(I)$, suy ra $AV \perp MN$.
Theo bổ đề, $VJ = JD$ nên $IJ \parallel AV$, suy ra $IJ \perp MN$. Áp dụng định lý con bướm cho đường tròn $(J)$ và dây $MN$ qua $I$ ta được $I$ là trung điểm $MN$.

---

**Bài 7 (Taiwan TST 2017).** *Cho $\triangle ABC$ ($BC > AB$) và điểm $L$ trên phân giác trong góc $\widehat{ABC}$. Gọi $P, Q$ là hình chiếu của $A, C$ lên $BL$; $M, N$ là trung điểm $AC, BC$; $O$ là tâm $(PQM)$. Đường tròn $(O)$ cắt lại $AC$ tại $H$. Chứng minh $H, M, N, O$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b7.svg' | relative_url }}" alt="Hình vẽ Bài 7 Taiwan TST 2017">
  <figcaption>Hình vẽ Bài 7 (Taiwan TST 2017)</figcaption>
</figure>

**Lời giải.** Gọi $T = BL \cap AC$, $K$ là trung điểm $AB$. Theo bổ đề, $N, M, Q$ thẳng hàng và $M, P, K$ thẳng hàng. Suy ra $\widehat{MPQ} = \dfrac{\widehat{ABC}}{2} = \widehat{MQP}$, hay $\triangle MPQ$ cân tại $M$, nên $HM$ là phân giác góc $\widehat{PHQ}$ $(1)$.
Mặt khác $\triangle BAP \sim \triangle BCQ \Rightarrow \dfrac{BP}{BQ} = \dfrac{AP}{CQ} = \dfrac{TP}{TQ}$, nên $(BT, PQ) = -1 \Rightarrow H(BT, PQ) = -1$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $BH \perp AC$, nên $H, M, N$ thuộc đường tròn Euler của $\triangle ABC$.
Lại có $\widehat{HOM} = 2\widehat{HQM} = 2\widehat{BTA} = \widehat{ABC} + 2\widehat{BCA}$, còn $\widehat{HNM} = \widehat{HNC} - \widehat{MNC} = 180^\circ - 2\widehat{BCA} - \widehat{ABC}$. Do đó $\widehat{HOM} + \widehat{HNM} = 180^\circ$, tức $H, M, N, O$ cùng thuộc đường tròn Euler của $\triangle ABC$.

---

**Bài 8 (Chọn Đội tuyển TP. Hồ Chí Minh 2020–2021).** *Cho $\triangle ABC$ nhọn không cân có đường tròn nội tiếp $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Tia $AI$ cắt $DE, DF$ tại $X, Y$. Đường tròn tâm $M$ đường kính $XY$ cắt $BC$ tại $S, T$. Chứng minh tiếp tuyến tại $X, Y$ của $(DXY)$ cắt nhau trên đường cao kẻ từ $A$ của $\triangle ABC$ và $AX \cdot AY = AS \cdot AT$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b8.svg' | relative_url }}" alt="Hình vẽ Bài 8 Chọn Đội tuyển TP. Hồ Chí Minh 2020-2021">
  <figcaption>Hình vẽ Bài 8 (TP. Hồ Chí Minh 2020–2021)</figcaption>
</figure>

**Lời giải.** Theo bổ đề, $X, Y$ lần lượt là hình chiếu của $B, C$ lên $AI$. Gọi $K$ là trung điểm $BC$, $H$ là giao thứ hai của $(KXY)$ với $BC$, $Z$ là giao hai tiếp tuyến tại $X, Y$ của $(DXY)$, $L = AI \cap BC$.
Theo Bài 7, $S(AL, XY) = -1$ kết hợp $SX \perp SY$ cho $SX, SY$ là phân giác trong và ngoài của $\widehat{AST}$; tương tự cho $TX, TY$. Suy ra $X$ là tâm nội tiếp và $Y$ là tâm bàng tiếp góc $\widehat{SAT}$ của $\triangle SAT$. Từ đó $\triangle ASX \sim \triangle AYT \Rightarrow AX \cdot AY = AS \cdot AT$.
Cũng theo Bài 7, $BC \perp HA$ và $HK$ là phân giác trong $\widehat{XHY}$. Theo bổ đề, $KX \parallel AC$ nên $\triangle KDX$ cân tại $K$, suy ra $KX = KY = KD$ ($K$ là tâm $(DXY)$). Do $\widehat{ZXK} = \widehat{ZYK} = 90^\circ$, $Z$ là điểm chính giữa cung lớn $XY$ của $(KXY)$, nên $Z$ nằm trên phân giác ngoài của $\widehat{XHY}$, hay $Z \in AH$.

---

**Bài 9 (Japan MO 2019).** *Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ và trung điểm $M$ của $BC$. Đường cao hạ từ $A$ cắt đường thẳng qua $M$ vuông góc với $AI$ tại $K$. Chứng minh đường tròn đường kính $AK$ tiếp xúc với $(I)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-09-b9.svg' | relative_url }}" alt="Hình vẽ Bài 9 Japan MO 2019">
  <figcaption>Hình vẽ Bài 9 (Japan MO 2019)</figcaption>
</figure>

**Lời giải.** Kẻ đường kính $DS$ của $(I)$ ($D$ là tiếp điểm của $(I)$ trên $BC$); $AS$ cắt lại $(I)$ tại $Q$ và cắt $BC$ tại $T$; $G = MK \cap AI$. Theo bổ đề, $MT = MD = MQ$, suy ra $\triangle IDM = \triangle IQM$, nên $MQ$ là tiếp tuyến của $(I)$ và năm điểm $I, D, G, M, Q$ cùng nằm trên một đường tròn $(w_1)$.
Gọi $(w_2)$ là đường tròn tâm $M$ ngoại tiếp $\triangle DTQ$; $AI$ cắt $(w_2)$ tại $X, Y$. Theo Bài 8, $KX, KY$ là tiếp tuyến của $(w_2)$, suy ra $KX^2 = KY^2 = \overline{KG} \cdot \overline{KM}$, hay $\mathcal{P}_{K/(w_1)} = \mathcal{P}_{K/(w_2)}$. Do đó $K, D, Q$ thẳng hàng.
Xét $\triangle DSQ$ và $\triangle KAQ$ có $DS \parallel AK$; theo định lý Reim, đường tròn đường kính $AK$ tiếp xúc với $(I)$ tại $Q$.

---

### Bài tập tự luyện

**Bài 1 (Chọn Đội tuyển Bắc Ninh 2022–2023).** Cho $\triangle ABC$ nhọn không cân ($AB < AC$), đường tròn nội tiếp $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Gọi $H$ là chân đường cao từ $A$, $N$ là trung điểm $AH$; $DN$ cắt $AC, AB$ tại $J, S$; $P = BJ \cap CS$; $DA, DP$ cắt lại $(I)$ tại $G, L$.
a) Gọi $X = BC \cap AP$. Chứng minh $GX$ là tiếp tuyến của $(I)$.
b) Chứng minh $B, C, G, L$ đồng viên.

**Bài 2 (China TST 2017).** Cho $\triangle ABC$ không cân có $D, E, F$ là trung điểm $BC, CA, AB$. Tiếp tuyến khác $BC$ kẻ từ $D$ tới đường tròn nội tiếp $(I)$ cắt $EF$ tại $X$. Định nghĩa $Y, Z$ tương tự. Chứng minh $X, Y, Z$ thẳng hàng.

**Bài 3 (USA TST 2015).** Cho $\triangle ABC$ không cân có đường tròn nội tiếp $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$, $M$ là trung điểm $BC$. Lấy $Q \in (I)$ sao cho $\widehat{AQD} = 90^\circ$, và $P$ nằm trong $\triangle ABC$ trên $AI$ sao cho $MD = MP$. Chứng minh $\widehat{PQE} = 90^\circ$ hoặc $\widehat{PQF} = 90^\circ$.

**Bài 4.** Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; $K$ là hình chiếu của $D$ lên $EF$; $H$ là trực tâm $\triangle IEF$; $G$ là điểm Gergonne của $\triangle ABC$.
a) Chứng minh $H, G, K$ thẳng hàng.
b) $DF, DE$ cắt lại $(EIF)$ tại $Q, P$; $S$ là hình chiếu của $I$ lên $AD$. Chứng minh $(DPQ)$ và $(HSA)$ trực giao.
