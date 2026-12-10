---
layout: thtt_article
title: "Bổ đề về điểm chính giữa của một cung"
slug: "10-bo-de-ve-diem-chinh-giua-cua-mot-cung"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) – Trương Thị Thúy Vân (GV Trường ĐHSPKT Vĩnh Long)"
issue: 515
month: 5
year: 2020
magazine_pages: "37–42"
lang: vi
permalink: /thtt/515/10-bo-de-ve-diem-chinh-giua-cua-mot-cung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Bổ đề.** *Cho $\triangle ABC$ có $O, I, I_a$ lần lượt là tâm đường tròn ngoại tiếp, nội tiếp và bàng tiếp góc $\widehat{BAC}$; $(J)$ là đường tròn tiếp xúc trong với $(O)$ tại $K$ và tiếp xúc $BC$ tại $D$; $E$ là điểm chính giữa cung $\widehat{BC}$ không chứa $A$. Khi đó:*
*a) Ba điểm $K, D, E$ thẳng hàng.*
*b) $EB^2 = EC^2 = EI^2 = ED \cdot EK$.*
*c) $E$ là tâm đường tròn ngoại tiếp tứ giác $IBI_aC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bode.svg' | relative_url }}" alt="Hình Bổ đề về điểm chính giữa của một cung">
</figure>

**Bài 1.** *Cho $\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. $R$ là điểm bất kì trên cung $\widehat{BC}$ không chứa $A$. Kẻ tiếp tuyến $RX, RY$ tới $(ABI)$ và tiếp tuyến $RZ, RT$ tới $(ACI)$. Chứng minh trung điểm của $XY, ZT$ và $I$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1">
</figure>

*Lời giải.* Gọi $J, K$ là điểm chính giữa cung $\widehat{AB}$ không chứa $C$ và cung $\widehat{AC}$ không chứa $B$, nên $J, K$ là tâm $(ABI)$ và $(ACI)$. Gọi $L = RJ \cap XY, \; M = RK \cap ZT$ là trung điểm $XY, ZT$. Vì $AB, RJ, XY$ là trục đẳng phương của $(J), (O)$ và đường tròn đường kính $JR$ nên $A, B, L$ thẳng hàng. Tương tự $A, C, M$ thẳng hàng. Áp dụng định lý Pascal cho lục giác $\begin{pmatrix} A & K & J \\ R & C & B \end{pmatrix}$ suy ra $L, M, I$ thẳng hàng.

**Bài 2.** *Cho $\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. Đường tròn bàng tiếp $(L)$ ứng với góc $\widehat{C}$ tiếp xúc $AB$ tại $M$. $MI$ cắt $BC$ tại $N$. $P$ là hình chiếu của $C$ lên $LB$. Chứng minh $AI$ và $PN$ cắt nhau trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2">
</figure>

*Lời giải.* Gọi $J, K$ là tâm đường tròn bàng tiếp góc $\widehat{A}, \widehat{B}$. Vì $BI, BJ$ là phân giác trong và ngoài góc $\widehat{ABC}$ nên $B(AN, IJ) = -1 \implies P(MN, IJ) = -1 \; (1)$. Lại có $\triangle BAL \sim \triangle BJC$ với đường cao tương ứng $LM, CP$ nên $\frac{BM}{MA} = \frac{BP}{PJ} \implies PM \parallel AJ$. Kết hợp $(1)$ suy ra $PN$ đi qua trung điểm $IJ$, mà theo bổ đề trung điểm $IJ$ thuộc $(O)$.

**Bài 3.** *Cho đường tròn $(O)$, dây cung $AB$. $(I)$ tiếp xúc trong với $(O)$ tại $F$ và tiếp xúc $AB$ tại $E$. $M, N$ lần lượt là điểm chính giữa cung $\widehat{AB}$ chứa $F$ và cung $\widehat{AB}$ không chứa $F$. Kẻ tiếp tuyến $NC, ND$ tới $(I)$ ($C, D \in (I)$). $AC \cap BD = X, \; AD \cap BC = Y$. Chứng minh $X, Y, M, I$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3">
</figure>

*Lời giải.* Theo bổ đề, $E, F, N$ thẳng hàng và $ND^2 = NC^2 = NE \cdot NF = NA^2 = NB^2$ nên $A, B, C, D$ cùng thuộc đường tròn tâm $N$ bán kính $NA$. Áp dụng định lý Pascal cho $\begin{pmatrix} C & D & A \\ D & C & B \end{pmatrix}$ suy ra $Y, X, I$ thẳng hàng, và cho $\begin{pmatrix} A & B & C \\ B & A & D \end{pmatrix}$ suy ra $M, Y, X$ thẳng hàng. Vậy $X, Y, M, I$ thẳng hàng.

**Bài 4.** *Cho $(O)$ và hai đường tròn $(O_1), (O_2)$ tiếp xúc ngoài tại $I$ và tiếp xúc trong với $(O)$ tại $M_1, M_2$. Tiếp tuyến chung tại $I$ cắt $(O)$ tại $A, A'$ ($A, I$ cùng phía so với $M_1M_2$). $AM_1 \cap (O_1) = N_1, \; AM_2 \cap (O_2) = N_2$.*
*a) Chứng minh $OA \perp N_1N_2$.*
*b) $N_1N_2 \cap (O) = \{B, C\}$. Chứng minh $I$ là tâm nội tiếp $\triangle A'BC$.*
*c) Chứng minh $N_1N_2, O_1O_2, M_1M_2$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4">
</figure>

*Lời giải.*
a) $\overline{AN_1}\cdot\overline{AM_1} = AI^2 = \overline{AN_2}\cdot\overline{AM_2} \implies N_1N_2M_2M_1$ nội tiếp, suy ra $\text{sđ}\widehat{AC} = \text{sđ}\widehat{AB}$, tức $A$ là điểm chính giữa cung $\widehat{BC}$, nên $OA \perp N_1N_2$.
b) $AB^2 = AC^2 = \overline{AN_1}\cdot\overline{AM_1} = AI^2 \implies AB = AC = AI$, kết hợp $A'I$ là phân giác $\widehat{BA'C}$ suy ra $I$ là tâm nội tiếp $\triangle A'BC$.
c) Gọi $D = O_1O_2 \cap N_1N_2$. Theo bổ đề, $N_1, N_2$ là tiếp điểm của $(O_1), (O_2)$ với $BC$, nên $D$ là tâm vị tự ngoài của $(O_1), (O_2)$, tức $\frac{DO_1}{DO_2} = \frac{R_1}{R_2}$. Dùng Menelaus đảo cho $\triangle O O_1 O_2$ suy ra $D, M_1, M_2$ thẳng hàng.

**Bài 5 (Bulgaria TST 2008).** *$\triangle ABC$ không cân có trung tuyến $AM$, đường cao $AA_1, BB_1, CC_1$ đồng quy tại $H$. Đường thẳng qua $A$ vuông góc $AM$ cắt $BB_1, CC_1$ tại $F, E$. Gọi $k = (EFM)$. Hai đường tròn $k_1, k_2$ tiếp xúc $EF$ và tiếp xúc cung $\widehat{EF}$ của $k$ không chứa $M$, cắt nhau tại $P, Q$. Chứng minh $P, M, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 (Bulgaria TST 2008)">
</figure>

*Lời giải.* Gọi $X = B_1C_1 \cap BC$. Theo định lý Brocard, $HX \perp AM \implies HX \parallel EF$. Do $(XA_1, BC) = -1$ nên $H(XA_1, EF) = -1$, suy ra $AE = AF$, hay $M$ là điểm chính giữa cung $\widehat{EF}$ của $k$. Gọi $I, J$ và $K, L$ là tiếp điểm của $k_1, k_2$ với $k$ và $EF$. Theo bổ đề, $ME^2 = MI \cdot MJ$ và $MF^2 = MK \cdot ML$, mà $ME = MF$ nên $MI \cdot MJ = MK \cdot ML$, tức $M$ thuộc trục đẳng phương $PQ$ của $k_1, k_2$.

**Bài 6.** *$\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. $K$ là điểm chính giữa cung $\widehat{BAC}$. $KI$ cắt $BC$ tại $G$ và cắt $(O)$ tại $E$. $(J)$ tiếp xúc trong với $(O)$ tại $F$ và tiếp xúc $BC$ tại $G$. Chứng minh $EF, JK, BC$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai6.svg' | relative_url }}" alt="Hình vẽ Bài 6">
</figure>

*Lời giải.* Kẻ đường kính $DK$ của $(O)$. Gọi $T = BC \cap EF$, $T' = BC \cap KJ$, $N = BC \cap KD$, $L = FO \cap KE$. Từ bổ đề suy ra $F, G, D$ và $F, J, O$ thẳng hàng. $G$ là trực tâm $\triangle SKD$ (với $S = DE \cap KF$), nên $G$ là tâm nội tiếp $\triangle FEN$, suy ra $F(SG, TN) = -1$. Mặt khác $\frac{LJ}{LO} = \frac{JG}{OK} = \frac{GJ}{OD} = \frac{FJ}{FO}$ nên $(FL, JO) = -1 \implies (SG, T'N) = -1$. Vậy $T \equiv T'$.

**Bài 7.** *Cho $\triangle ABC$ nhọn. $M, N$ là điểm chính giữa cung nhỏ $\widehat{AC}, \widehat{AB}$ của $(O)$. $G$ thuộc cung nhỏ $BC$. $I_1, I_2$ là tâm nội tiếp $\triangle ABG, \triangle ACG$. $P$ là giao điểm thứ hai của $(O)$ và $(GI_1I_2)$. Tiếp tuyến của $(O)$ tại $M, N$ cắt nhau ở $Q$. Chứng minh $A, P, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7">
</figure>

*Lời giải.* Theo bổ đề: $NA = NB = NI_1$ và $MA = MC = MI_2$. Ta có $\triangle PI_1N \sim \triangle PI_2M \implies \frac{PN}{PM} = \frac{NI_1}{MI_2} = \frac{NA}{MA}$, nên tứ giác $NAMP$ điều hòa, suy ra $A, P, Q$ thẳng hàng.

**Bài 8 (HSG Ninh Bình 2018–2019).** *Tứ giác lồi $ABCD$ nội tiếp $(O)$. Đường tròn $(I)$ tiếp xúc $AB, AD$ tại $E, F$ và tiếp xúc trong $(O)$ tại $T$. Tiếp tuyến tại $A, T$ của $(O)$ cắt nhau ở $K$. $TE, TF$ cắt $(O)$ tại $M, N$.*
*a) Chứng minh $K, M, N$ thẳng hàng.*
*b) Phân giác $\widehat{BAC}$ cắt $MC$ tại $P$, $KP \cap CN = Q$. Chứng minh nếu $N$ là tâm ngoại tiếp $\triangle ADQ$ thì bán kính nội tiếp $\triangle ABC$ và $\triangle ACD$ bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bai8.svg' | relative_url }}" alt="Hình vẽ Bài 8 (HSG Ninh Bình 2018–2019)">
</figure>

*Lời giải.*
a) Phép vị tự tâm $T$ biến $(I)$ thành $(O)$ biến tứ giác điều hòa $TELF$ ($L = AT \cap (I)$) thành tứ giác điều hòa $TMAN$, suy ra $K, M, N$ thẳng hàng.
b) $M, N$ là điểm chính giữa cung $\widehat{AB}, \widehat{AC}$ nên $P, Q$ là tâm nội tiếp $\triangle ABC, \triangle ACD$. Áp dụng Menelaus cho $\triangle MCN$ với cát tuyến $K, P, Q$ và kết hợp $\triangle KAM \sim \triangle KNA$ thu được $QC \sin\widehat{ACN} = PC \sin\widehat{ACM}$, hay $r_1 = r_2$.

## Bài tập rèn luyện

1. Cho $\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. Đường tròn $(A; IA)$ cắt $(O)$ tại $M, N$ ($M$ khác phía $C$ bờ $AB$); $MN$ cắt $AB, AC$ tại $P, Q$. $(K)$ tiếp xúc trong $(O)$ và tiếp xúc $AB, AC$. Chứng minh $(K)$ tiếp xúc $(APQ)$.
2. *(Olympic KHTN Hà Nội 2017)* $\triangle ABC$ nhọn, $I$ tâm nội tiếp, $AI \cap BC = D, \; AI \cap (O) = K$. $P \in (IBC)$ nằm trong $\triangle ABC$, $PK \cap BC = L, \; AL \cap (O) = F, \; KF \cap BC = T$. $Q$ đối xứng $P$ qua $K$, $AQ \cap (O) = R$. Chứng minh $PT \parallel KR$ và $S_{\triangle KEP} = S_{\triangle KET}$ ($E = AP \cap (O)$).
3. $\triangle ABC$ nhọn nội tiếp $(O)$, $D$ thay đổi trong tam giác sao cho $\widehat{BDC} = 90^\circ$, $I$ trung điểm $BC$. $(J)$ tâm $J \in BC$ tiếp xúc $DI$ tại $D$, cắt $(O)$ tại $E, F$ và $BC$ tại $G$. $(K)$ qua $G$ tiếp xúc $(O)$ tại $E$. $EF \cap BC = H$. Chứng minh $HK \cap FG$ cố định.
4. *(Đội tuyển TP. Hồ Chí Minh 2018–2019)* Dây cung $AB$ của $(O)$, $M$ trung điểm cung nhỏ $AB$. $(O')$ thay đổi tiếp xúc $AB$ và tiếp xúc cung lớn $AB$. Các đường qua $M$ vuông góc $O'A, O'B$ cắt $AB$ tại $C, D$. Chứng minh $AB = 2CD$, và nếu $T \in (O')$ sao cho $\widehat{ATB} = 90^\circ$, tiếp tuyến tại $T$ cắt $AB$ tại $N$, $MN \cap (O) = K$, thì điểm tiếp xúc ngoài $S$ của $(O')$ với đường tròn qua $M, K$ chạy trên một đường tròn cố định.
