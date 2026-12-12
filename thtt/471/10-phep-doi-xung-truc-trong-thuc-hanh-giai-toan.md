---
layout: thtt_article
title: "Phép đối xứng trục trong thực hành giải toán (Tiếp theo kỳ trước)"
slug: 10-phep-doi-xung-truc-trong-thuc-hanh-giai-toan
section: "Diễn đàn phương pháp giải toán"
author: "Trần Quang Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 471
month: "09"
year: 2016
magazine_pages: "31–34"
pages: [33, 34, 35, 36]
lang: vi
permalink: /thtt/471/10-phep-doi-xung-truc-trong-thuc-hanh-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-ddpp.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

Bài toán sau xuất hiện trong kỳ thi Romanian Master of Mathematics năm 2016.

### Bài 6
Cho tam giác $ABC$ và điểm $D$ nằm trên cạnh $BC$. Đường tròn ngoại tiếp tam giác $DAB, DAC$ lần lượt cắt $CA, AB$ tại $E, F$ khác $A$. Gọi $K$ là điểm đối xứng với $A$ qua $BC$. $DE, DF$ lần lượt cắt $KB, KC$ tại $M, N$. Chứng minh rằng $BN, CM$ và $AD$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai6.svg' | relative_url }}" alt="Hình vẽ Bài 6 — Romanian Master of Mathematics 2016">
  <figcaption>Hình vẽ Bài 6</figcaption>
</figure>

**Lời giải.** Giả sử $BN$ cắt $CM$ tại $S$. Ta có $\widehat{EDC} = \widehat{BAC} = \widehat{FDB}$, suy ra $DE$ và $DF$ đối xứng nhau qua $BC$. Do $KB$ đối xứng với $AB$ qua $BC$ nên giao điểm $M = KB \cap DE$ đối xứng qua $BC$ với giao điểm $F = AB \cap DF$.

Tương tự $E$ và $N$ đối xứng qua $BC$. Vì thế giao điểm $S = BN \cap CM$ đối xứng qua $BC$ với giao điểm $T = BE \cap CF$. Ta có $\widehat{DET} = \widehat{DAB} = \widehat{DCF}$ nên tứ giác $DTEC$ nội tiếp. Từ đó $\widehat{TDC} = \widehat{TEA} = \widehat{BDA}$, suy ra $DT$ và $DA$ đối xứng nhau qua $BC$, tức là $DT$ đi qua $K$ hay $D, K, T$ thẳng hàng. Phép đối xứng trục $BC$ biến ba điểm thẳng hàng $D, K, T$ thành $D, A, S$ thẳng hàng. $\square$

---

### Bài 7
Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Phân giác $\widehat{BAC}$ cắt $(O)$ tại $D$ khác $A$. Lấy $X$ thuộc $AC$ sao cho $OX \parallel AD$. $Y$ là điểm đối xứng với $X$ qua $A$. Lấy $Z$ trên tia $AB$ sao cho $AZ = AC$. Lấy $T$ thuộc $AO$ sao cho $ZT \perp AC$. Chứng minh rằng đường tròn đường kính $YZ$ chia đôi đoạn $DT$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7">
  <figcaption>Hình vẽ Bài 7</figcaption>
</figure>

**Lời giải.** Giả sử $OX$ cắt $AB$ tại $E$. Tam giác $AXE$ cân tại $A$ nên $AY = AX = AE$, suy ra $Y$ và $E$ đối xứng nhau qua $AD$.

Tương tự $Z$ và $C$ đối xứng nhau qua $AD$. Gọi $W$ là điểm đối xứng với $B$ qua $AD$ thì $\triangle ABC$ và $\triangle AWZ$ đối xứng nhau qua trục $AD$. Do $ZW$ và $BC$ đối xứng qua phân giác $\widehat{BAC}$ nên $AO \perp ZW$; do đó $T$ là trực tâm $\triangle AZW$, suy ra $T$ đối xứng với trực tâm $H$ của $\triangle ABC$ qua $AD$. Gọi $S, F$ lần lượt là trung điểm của $DT, DH$ thì $S, F$ đối xứng nhau qua $AD$. Ta cần chứng minh $\widehat{YSZ} = 90^\circ$; qua phép đối xứng trục $AD$, bài toán quy về chứng minh $\widehat{EFC} = 90^\circ$.

Gọi $DG$ là đường kính của $(O)$. Vì $OE \parallel AD \perp AG$ nên $EA = EG$. Do $AG$ là phân giác $\widehat{EAC}$ nên $\widehat{EGA} = \widehat{EAG} = \widehat{GAC} \Rightarrow EG \parallel AC$. Gọi $CE$ cắt $(O)$ tại $P$ khác $C$ và cắt $AG$ tại $Q$. Ta có $\widehat{PGQ} = \widehat{PCA} = \widehat{PEG}$, suy ra $\triangle PGQ \sim \triangle QEG$, dẫn tới

$$\frac{PG}{GE} = \frac{QG}{QE} = \frac{AG}{CE} \Rightarrow \frac{PG}{AG} = \frac{GE}{CE} = \frac{EA}{CE} = \frac{AP}{BC} \Rightarrow \frac{PG}{PA} = \frac{AG}{BC} \quad (1).$$

Gọi $L, M$ lần lượt là trung điểm $AD, BC$. Ta có $OM$ và $FL$ cùng song song và bằng $\dfrac{1}{2}AH$ nên $FMOL$ là hình bình hành, suy ra $FM = OL = \dfrac{1}{2}AG$. Kết hợp với $(1)$ được

$$\frac{PG}{GA} = \frac{AG}{BC} = \frac{2FM}{2MC} = \frac{FM}{MC} \quad (2).$$

Lại có $\widehat{APG} = 180^\circ - \widehat{ADG} = \widehat{FMC}$ $(3)$. Từ $(2)$ và $(3)$ suy ra $\triangle PAG \sim \triangle MCF$, nên $\widehat{PGA} = \widehat{MFC}$. Gọi $CK$ là đường cao và $N$ là trung điểm $AB$; tứ giác $KNMF$ nội tiếp đường tròn Euler của $\triangle ABC$, nên

$$\widehat{ECF} = \widehat{ECA} + \widehat{ACB} + \widehat{BCF} = \widehat{PGA} + \widehat{NMB} + \widehat{BCF} = \widehat{NMB} + \widehat{MFC} + \widehat{BCF} = \widehat{NMA} + \widehat{BMF} = \widehat{NMF} = 180^\circ - \widehat{NKF}.$$

Suy ra tứ giác $EKFC$ nội tiếp, kéo theo $\widehat{EFC} = 90^\circ$. $\square$

*Nhận xét.* Phép đối xứng trục $AD$ chuyển toàn bộ mô hình bài toán về việc chứng minh $\widehat{EFC} = 90^\circ$ — một kỹ thuật đặc trưng của phép biến hình trong giải toán.

---

### Bài 8
Cho tam giác $ABC$ cố định với tâm đường tròn ngoại tiếp $O$ và phân giác trong $AD$. $P, Q$ là hai điểm đẳng giác trong tam giác $ABC$ và nằm trên $AD$. Lấy điểm $S$ sao cho $QS \parallel AO$ và $DS \perp AO$. Gọi $M$ là trung điểm của $BC$. Chứng minh rằng đường thẳng qua $P$ vuông góc với $SM$ luôn đi qua một điểm cố định khi $P, Q$ thay đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai8.svg' | relative_url }}" alt="Hình vẽ Bài 8">
  <figcaption>Hình vẽ Bài 8</figcaption>
</figure>

**Lời giải.** Gọi $R$ là hình chiếu của $Q$ trên $BC$. Do $DS \perp AO$ nên $DS$ và $BC$ đối xứng nhau qua $AD$, suy ra $R$ và $S$ đối xứng nhau qua $AD$. Gọi $N, T$ lần lượt là các điểm đối xứng của $M, O$ qua $AD$. Ta chứng minh $PT \perp MS$ (tức đường thẳng đi qua $T$ cố định). Qua phép đối xứng trục $AD$, cần chứng minh $RN \perp OP$.

Gọi $AD$ cắt $(O)$ tại $E$ khác $A$, kẻ đường kính $EF$ của $(O)$. Gọi $H$ là trung điểm $MN$ thì $H \in AD$. Ta có $\widehat{RMN} = \widehat{OEP}$ $(1)$. Theo định lý Thales và $\triangle HDM \sim \triangle MDE$:

$$\frac{QE}{RM} = \frac{DE}{DM} = \frac{ME}{HM} = \frac{2ME}{MN} \Rightarrow \frac{MN}{MR} = \frac{2ME}{QE} \quad (2).$$

Lại có $\widehat{PBE} = \widehat{PBC} + \widehat{CBE} = \widehat{QBA} + \widehat{QAB} = \widehat{BQE}$, nên $\triangle EBP \sim \triangle EQB$. Suy ra

$$EP \cdot EQ = EB^2 = EM \cdot EF = 2EM \cdot EO \Rightarrow \frac{2ME}{QE} = \frac{EP}{EO} \quad (3).$$

Từ $(2)$ và $(3)$ suy ra $\dfrac{MN}{MR} = \dfrac{EP}{EO}$ $(4)$. Kết hợp $(1)$ và $(4)$ được $\triangle EPO \sim \triangle MNR \Rightarrow \widehat{MNR} = \widehat{EPO}$. Gọi $K = RN \cap OP$, suy ra tứ giác $PHNK$ nội tiếp, nên $\widehat{NKP} = \widehat{PHN} = 90^\circ$. Vậy $RN \perp OP$. $\square$

*Nhận xét.* Phép đối xứng trục $AD$ chuyển bài toán về chứng minh $RN \perp OP$, giúp lộ rõ cấu trúc tam giác đồng dạng.

---

### Bài 9 *(Đề thi HSG lớp 10 Trường THPT chuyên KHTN, ĐHQG Hà Nội năm 2015)*
Cho $\triangle ABC$ nhọn, cố định. $P$ là điểm di chuyển trên cạnh $BC$. $(K), (L)$ lần lượt là đường tròn ngoại tiếp các tam giác $PAB, PAC$. Lấy $S$ thuộc $(K)$ sao cho $PS \parallel AB$, lấy $T$ thuộc $(L)$ sao cho $PT \parallel AC$.

a) Chứng minh rằng đường tròn ngoại tiếp tam giác $AST$ luôn đi qua một điểm $J$ cố định khác $A$.

b) Giả sử $(K)$ cắt $CA$ tại $E$ khác $A$, $(L)$ cắt $AB$ tại $F$ khác $A$. $BE$ cắt $CF$ tại $G$. Chứng minh rằng đường thẳng $PG$ đi qua $J \Leftrightarrow AP$ đi qua tâm đường tròn Euler của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9">
  <figcaption>Hình vẽ Bài 9</figcaption>
</figure>

**Lời giải.**

a) Gọi $J$ là tâm đường tròn ngoại tiếp $\triangle ABC$; ta chứng minh $J$ thuộc đường tròn $(AST)$. Gọi $Q = AT \cap BC$, $R = AS \cap BC$. Các tứ giác $ABPS$ và $ACPT$ là hình thang cân nên $\triangle ABR$ cân tại $R$ và $\triangle ACQ$ cân tại $Q$. Các đường trung trực $JK, JL$ của $AB, AC$ lần lượt đi qua $R$ và $Q$, nên $J$ là tâm nội tiếp $\triangle AQR$, tức $AJ$ là phân giác $\widehat{SAT}$ $(1)$.

Do $ACPT$ là hình thang cân nên $JQ$ là trung trực của $PT$, suy ra $JT = JP$. Tương tự $JS = JP$, do đó $JT = JS$ $(2)$. Từ $(1)$ và $(2)$ suy ra $J \in (AST)$.

b) Tứ giác $AEGF$ nội tiếp nên $\widehat{EGC} = \widehat{EAF} = \widehat{EPG}$, suy ra $CEGP$ và $BFGP$ đều nội tiếp. Gọi $H$ là điểm đối xứng với $A$ qua $BC$, ta có $\widehat{BPH} = \widehat{APB} = \widehat{AEB} = \widehat{GPC}$, nên $PG$ đi qua $H$. Vậy $PG$ và $AP$ đối xứng nhau qua $BC$. Suy ra $PG$ đi qua $J \Leftrightarrow AP$ đi qua điểm đối xứng của $J$ qua $BC \Leftrightarrow AP$ đi qua tâm đường tròn Euler của $\triangle ABC$. $\square$

---

### Bài 10 *(Mở rộng bài toán 1 thi IMO 2016)*
Cho $\triangle ABC$ có $\widehat{ABC}$ tù và tâm đường tròn ngoại tiếp là $D$. Đường trung trực của $AB$ cắt $AC$ tại $F$. $K, M$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $ADF, BFC$. Dựng hình bình hành $AMXK$. Chứng minh rằng $KM, FX, BD$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai10.svg' | relative_url }}" alt="Hình vẽ Bài 10 — Mở rộng IMO 2016 Bài 1">
  <figcaption>Hình vẽ Bài 10</figcaption>
</figure>

**Lời giải.** Vì $DA = DB$ và $FA = FB$ nên $A, B$ đối xứng nhau qua $FD$. Suy ra $\widehat{FBD} = \widehat{FAD} = \widehat{DCF}$, nên tứ giác $FBCD$ nội tiếp đường tròn $(M)$. Hai đường tròn $(BFDC)$ và $(AFD)$ có $\triangle AFD = \triangle BFD$ (c.g.c) nên có bán kính bằng nhau. Do đó $MFKD$ là hình thoi, suy ra $K, M$ đối xứng nhau qua $FD$. Khi đó $ABMK$ là hình thang cân; kết hợp $AMXK$ là hình bình hành suy ra $B, X$ đối xứng nhau qua $KM$. Mặt khác từ hình thoi $MFKD$ có $F, D$ đối xứng nhau qua $KM$, nên ba đường thẳng $FX, KM, DB$ đồng quy. $\square$

---

### Bài 11
Cho $\triangle ABC$ với tâm đường tròn nội tiếp $I$. $P$ thuộc cạnh $AB$ sao cho $IP \perp IB$. $R, S$ lần lượt là trung điểm $IP, IC$. $Q$ là hình chiếu của $I$ trên $PC$. Chứng minh rằng $AQ$ chia đôi đoạn $RS$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai11.svg' | relative_url }}" alt="Hình vẽ Bài 11">
  <figcaption>Hình vẽ Bài 11</figcaption>
</figure>

**Lời giải.** Gọi $K, L$ lần lượt là các điểm đối xứng của $I$ qua $A, Q$; ta chứng minh $KL$ chia đôi $PC$. Ta có

$$\widehat{PIC} = \widehat{PIA} + \widehat{AIC} = \frac{\widehat{ACB}}{2} + 90^\circ + \frac{\widehat{ABC}}{2} = 180^\circ - \frac{\widehat{BAC}}{2} = \widehat{PAK}.$$

Lại có $\dfrac{AP}{AK} = \dfrac{AP}{AI} = \dfrac{PI}{IC}$ (do $\triangle API \sim \triangle AIC$), suy ra $\triangle APK \sim \triangle IPC$. Lấy $H \in PC$ sao cho $AH \parallel BC$. Ta có

$$\frac{PB}{PK} = \frac{PB}{PA}\cdot \frac{PA}{PK} = \frac{PC}{PH}\cdot \frac{PI}{PC} = \frac{PI}{PH},$$

kết hợp $\widehat{KPB} = \widehat{DPH}$ suy ra $\triangle PIH \sim \triangle PBK$, kéo theo $\triangle PHK \sim \triangle PIB$, nên $\widehat{KHP} = 90^\circ$. Gọi $T$ là điểm đối xứng với $K$ qua $H$ thì $IT \parallel AH \parallel BC \parallel IX$ (với $X$ là trung điểm $PC$), nên $T, I, X$ thẳng hàng. Qua phép đối xứng trục $CP$, ba điểm $K, L, X$ thẳng hàng. $\square$

*Nhận xét.* Phép đối xứng trục $CP$ biến ba điểm thẳng hàng $T, I, X$ thành $K, L, X$ thẳng hàng, đóng vai trò then chốt trong lời giải.

---

### Bài 12
Cho $\triangle ABC$ có $P, Q$ là hai điểm đẳng giác trên đường phân giác trong $AD$ góc $\widehat{BAC}$. Đường thẳng qua $P$ song song với $BC$ cắt $CA, AB$ tại $E, F$ tương ứng. $BE, CF$ cắt trung trực của $BC$ tại $K, L$ tương ứng; $BL$ cắt $CK$ tại $G$; $M$ là trung điểm của $BC$. Chứng minh rằng $QM \parallel AG$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/ddpp-bai12.svg' | relative_url }}" alt="Hình vẽ Bài 12">
  <figcaption>Hình vẽ Bài 12</figcaption>
</figure>

**Lời giải.** Gọi $(O)$ là đường tròn ngoại tiếp $\triangle ABC$; $AP$ cắt $BC$ tại $D$ và cắt $(O)$ tại $N$ khác $A$. Hai tam giác $NBP$ và $NQB$ đồng dạng nên $NP \cdot NQ = NB^2 = ND \cdot NA$. Gọi $U$ là giao điểm của $EF$ với trung trực $BC$, ta có $\dfrac{NM}{NU} = \dfrac{ND}{NP} = \dfrac{NQ}{NA} \Rightarrow AU \parallel QM$. Ta cần chứng minh $AU$ đi qua $G$.

Gọi $S, T$ lần lượt là điểm đối xứng của $A$ qua $EF$ và qua trung trực $BC$ thì $U$ là trung điểm $ST$. Ta có $\widehat{EFS} = \widehat{EFA} = \widehat{ABC} = \widehat{TCB}$, suy ra $FS \parallel TC$; tương tự $ES \parallel TB$. Hai tam giác $SEF$ và $TBC$ có các cạnh tương ứng song song nên $ST, CF, BE$ đồng quy tại $H$. Qua phép đối xứng trục qua trung trực $BC$, các đường thẳng $BE, CF$ tương ứng đối xứng với $CK, BL$, nên giao điểm $G, H$ đối xứng nhau qua trung trực $BC$. Vì $A, U, G$ lần lượt là ảnh của $T, U, H$ qua phép đối xứng này và $T, U, H$ thẳng hàng nên $AU$ đi qua $G$. $\square$

*Nhận xét.* Phép đối xứng qua trung trực của $BC$ giữ vai trò quyết định trong lời giải bài toán trên. Các ứng dụng sâu hơn của phép đối xứng trục với tích phép biến hình, tỷ số kép và hàng điều hòa sẽ được đề cập ở những chuyên đề kế tiếp.
