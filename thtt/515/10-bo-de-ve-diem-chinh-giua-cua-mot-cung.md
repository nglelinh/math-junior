---
layout: thtt_article
title: "Bổ đề về điểm chính giữa của một cung"
slug: "10-bo-de-ve-diem-chinh-giua-cua-mot-cung"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) – Trương Thị Thúy Vân (GV trường ĐHSPKT Vĩnh Long)"
issue: 515
month: 5
year: 2020
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/515/10-bo-de-ve-diem-chinh-giua-cua-mot-cung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong hình học phẳng, bổ đề quen thuộc sau đây có rất nhiều ứng dụng sắc bén trong các bài toán thi học sinh giỏi:

**Bổ đề.** *Cho tam giác $ABC$ có $O, I, I_a$ lần lượt là tâm đường tròn ngoại tiếp, tâm đường tròn nội tiếp và tâm đường tròn bàng tiếp góc $\widehat{BAC}$. Gọi $(J)$ là đường tròn tiếp xúc trong với $(O)$ tại $K$ và tiếp xúc với cạnh $BC$ tại $D$; $E$ là điểm chính giữa cung $\widehat{BC}$ không chứa $A$. Khi đó:*
- *a) Ba điểm $K, D, E$ thẳng hàng.*
- *b) $EB^2 = EC^2 = EI^2 = ED \cdot EK$.*
- *c) $E$ là tâm đường tròn ngoại tiếp tứ giác $IBI_aC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-bode.svg' | relative_url }}" alt="Hình vẽ Bổ đề về điểm chính giữa của một cung">
  <figcaption>Hình vẽ minh họa Bổ đề</figcaption>
</figure>

---

**Bài 1.** *Cho $\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. Điểm $R$ bất kì thuộc cung $\widehat{BC}$ không chứa $A$. Kẻ các tiếp tuyến $RX, RY$ tới $(ABI)$ và $RZ, RT$ tới $(ACI)$. Chứng minh trung điểm các đoạn $XY, ZT$ và điểm $I$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b1.svg' | relative_url }}" alt="Hình vẽ Bài 1">
  <figcaption>Hình vẽ Bài 1</figcaption>
</figure>

**Lời giải.** Gọi $J, K$ lần lượt là điểm chính giữa cung $\widehat{AB}$ không chứa $C$ và cung $\widehat{AC}$ không chứa $B$. Theo bổ đề, $J, K$ là tâm của $(ABI)$ và $(ACI)$. Gọi $L = RJ \cap XY,\; M = RK \cap ZT$; khi đó $L, M$ là trung điểm $XY, ZT$.

Vì $AB, RJ, XY$ là trục đẳng phương từng đôi của ba đường tròn $(J), (O)$ và đường tròn đường kính $JR$, nên $A, B, L$ thẳng hàng. Tương tự $A, C, M$ thẳng hàng. Áp dụng định lý Pascal cho $6$ điểm $\begin{pmatrix} A & K & J \\ R & C & B \end{pmatrix}$ trên $(O)$, ta suy ra ba điểm $L, M, I$ thẳng hàng.

---

**Bài 2.** *Cho $\triangle ABC$ nội tiếp $(O)$ và ngoại tiếp $(I)$. Đường tròn bàng tiếp $(L)$ ứng với góc $\widehat{C}$ tiếp xúc với $AB$ tại $M$; $MI$ cắt $BC$ tại $N$. Gọi $P$ là hình chiếu vuông góc của $C$ lên $LB$. Chứng minh $AI$ và $PN$ cắt nhau trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b2.svg' | relative_url }}" alt="Hình vẽ Bài 2">
  <figcaption>Hình vẽ Bài 2</figcaption>
</figure>

**Lời giải.** Gọi $J, K$ lần lượt là tâm đường tròn bàng tiếp góc $\widehat{A}, \widehat{B}$ của $\triangle ABC$. Do $BI, BJ$ là phân giác trong và ngoài của $\widehat{ABC}$ nên $B(AN, IJ) = -1 \Rightarrow B(MN, IJ) = -1 \Rightarrow P(MN, IJ) = -1$ (1).

Lại có $\widehat{LBA} = \widehat{CBJ}$ và $\widehat{LAB} = 90^\circ - \frac{\widehat{BAC}}{2} = \widehat{BJC}$, nên $\triangle BAL \sim \triangle BJC$, với hai đường cao tương ứng $LM$ và $CP$. Do đó $\frac{BM}{MA} = \frac{BP}{PJ} \Rightarrow PM \parallel AJ$.

Kết hợp với (1) suy ra $PN$ đi qua trung điểm của $IJ$. Mặt khác theo bổ đề, trung điểm $IJ$ nằm trên $(O)$ (và thuộc $AI$). Từ đó có đpcm.

---

**Bài 3.** *Cho đường tròn $(O)$ và dây cung $AB$. Đường tròn $(I)$ tiếp xúc trong với $(O)$ tại $F$ và tiếp xúc với $AB$ tại $E$. Gọi $M, N$ lần lượt là điểm chính giữa cung $\widehat{AB}$ chứa $F$ và không chứa $F$. Kẻ các tiếp tuyến $NC, ND$ tới $(I)$ ($C, D \in (I)$). Gọi $X = AC \cap BD,\; Y = AD \cap BC$. Chứng minh bốn điểm $X, Y, M, I$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b3.svg' | relative_url }}" alt="Hình vẽ Bài 3">
  <figcaption>Hình vẽ Bài 3</figcaption>
</figure>

**Lời giải.** Theo bổ đề, $E, F, N$ thẳng hàng và $ND^2 = NC^2 = NE \cdot NF = NA^2 = NB^2$, nên $A, B, C, D$ cùng thuộc đường tròn tâm $N$ bán kính $NA$. Hơn nữa, hai tiếp tuyến của $(N)$ tại $C, D$ cắt nhau tại $I$, còn hai tiếp tuyến của $(N)$ tại $A, B$ cắt nhau tại $M$.

- Áp dụng định lý Pascal cho $6$ điểm $\begin{pmatrix} C & D & A \\ D & C & B \end{pmatrix}$ trên $(N)$ suy ra $Y, X, I$ thẳng hàng.
- Áp dụng định lý Pascal cho $6$ điểm $\begin{pmatrix} A & B & C \\ B & A & D \end{pmatrix}$ trên $(N)$ suy ra $M, Y, X$ thẳng hàng.

Vậy bốn điểm $X, Y, M, I$ thẳng hàng.

---

**Bài 4.** *Cho $(O)$ và hai đường tròn $(O_1), (O_2)$ tiếp xúc ngoài nhau tại $I$, đồng thời tiếp xúc trong với $(O)$ tại $M_1, M_2$. Tiếp tuyến chung tại $I$ của $(O_1), (O_2)$ cắt $(O)$ tại $A, A'$ ($A, I$ cùng phía so với $M_1M_2$). Đường thẳng $AM_1$ cắt lại $(O_1)$ tại $N_1$; $AM_2$ cắt lại $(O_2)$ tại $N_2$.*
- *a) Chứng minh $OA \perp N_1N_2$.*
- *b) $N_1N_2$ cắt $(O)$ tại $B, C$. Chứng minh $I$ là tâm đường tròn nội tiếp $\triangle A'BC$.*
- *c) Chứng minh ba đường thẳng $N_1N_2, O_1O_2, M_1M_2$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b4.svg' | relative_url }}" alt="Hình vẽ Bài 4">
  <figcaption>Hình vẽ Bài 4</figcaption>
</figure>

**Lời giải.**
a) Ta có $\overline{AN_1} \cdot \overline{AM_1} = AI^2 = \overline{AN_2} \cdot \overline{AM_2}$, nên tứ giác $N_1N_2M_2M_1$ nội tiếp, suy ra $\widehat{AN_1N_2} = \widehat{AM_2M_1}$, tức:
$$\frac{\text{sđ}\;\widehat{BM_1} + \text{sđ}\;\widehat{AC}}{2} = \frac{\text{sđ}\;\widehat{BM_1} + \text{sđ}\;\widehat{AB}}{2} \implies \text{sđ}\;\widehat{AC} = \text{sđ}\;\widehat{AB}.$$
Vậy $A$ là điểm chính giữa cung $\widehat{BC}$, nên $OA \perp N_1N_2$.

b) Theo bổ đề, $AB^2 = AC^2 = \overline{AN_1} \cdot \overline{AM_1} = AI^2 \implies AB = AC = AI$ (1). Từ câu a suy ra $A'I$ là phân giác $\widehat{BA'C}$ (2). Từ (1) và (2) suy ra $I$ là tâm nội tiếp $\triangle A'BC$.

c) Gọi $R, R_1, R_2$ là bán kính của $(O), (O_1), (O_2)$ và $D = O_1O_2 \cap N_1N_2$. Theo bổ đề, $N_1, N_2$ là tiếp điểm của $(O_1), (O_2)$ với $BC$, nên $D$ là tâm vị tự ngoài của $(O_1), (O_2)$, kéo theo $\frac{DO_1}{DO_2} = \frac{R_1}{R_2}$. Mà $\frac{M_2O_2}{M_1O_1} = \frac{R_2}{R_1}$ và $M_1O = M_2O = R$, nên:
$$\frac{DO_1}{DO_2} \cdot \frac{M_2O_2}{M_2O} \cdot \frac{M_1O}{M_1O_1} = 1.$$
Theo định lý Menelaus đảo cho $\triangle OO_1O_2$, ba điểm $D, M_1, M_2$ thẳng hàng; vậy $N_1N_2, O_1O_2, M_1M_2$ đồng quy.

---

**Bài 5 (Bulgaria TST 2008).** *Cho $\triangle ABC$ không cân có trung tuyến $AM$ và các đường cao $AA_1, BB_1, CC_1$ cắt nhau tại $H$. Đường thẳng qua $A$ vuông góc $AM$ cắt $BB_1, CC_1$ lần lượt tại $F, E$. Gọi $k$ là đường tròn ngoại tiếp $\triangle EFM$. Hai đường tròn $k_1, k_2$ tiếp xúc với $EF$ và tiếp xúc trong với cung $\widehat{EF}$ không chứa $M$ của $k$, cắt nhau tại $P, Q$. Chứng minh $P, M, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b5.svg' | relative_url }}" alt="Hình vẽ Bài 5 (Bulgaria TST 2008)">
  <figcaption>Hình vẽ Bài 5</figcaption>
</figure>

**Lời giải.** Gọi $X = B_1C_1 \cap BC$. Vì $BCB_1C_1$ nội tiếp đường tròn đường kính $BC$ tâm $M$, theo định lý Brocard ta có $HX \perp AM \Rightarrow HX \parallel EF$ (1).

Mặt khác $(XA_1, BC) = -1 \Rightarrow H(XA_1, BC) = -1 \Rightarrow H(XA_1, EF) = -1$. Do $HC \cap EF = E,\; HA_1 \cap EF = A,\; HB \cap EF = F$ (2), từ (1) và (2) suy ra $AE = AF$. Do đó $\triangle MEF$ cân tại $M$, tức $ME = MF$, hay $M$ là điểm chính giữa cung $\widehat{EF}$ của $k$.

Gọi tiếp điểm của $k_1$ với $k, EF$ là $I, J$; tiếp điểm của $k_2$ với $k, EF$ là $K, L$. Theo bổ đề, $I, J, M$ thẳng hàng, $K, L, M$ thẳng hàng và $ME^2 = MI \cdot MJ,\; MF^2 = MK \cdot ML$. Kết hợp $ME = MF$ suy ra $MI \cdot MJ = MK \cdot ML$, nên $M$ thuộc trục đẳng phương của $k_1, k_2$. Vậy $P, M, Q$ thẳng hàng.

---

**Bài 6.** *Cho $\triangle ABC$ nội tiếp $(O)$, ngoại tiếp $(I)$. Gọi $K$ là điểm chính giữa cung $\widehat{BAC}$; $KI$ cắt $BC$ tại $G$ và cắt lại $(O)$ tại $E$. Đường tròn $(J)$ tiếp xúc trong với $(O)$ tại $F$ và tiếp xúc với $BC$ tại $G$. Chứng minh $EF, JK, BC$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b6.svg' | relative_url }}" alt="Hình vẽ Bài 6">
  <figcaption>Hình vẽ Bài 6</figcaption>
</figure>

**Lời giải.** Kẻ đường kính $DK$ của $(O)$. Gọi $T = BC \cap EF,\; T' = BC \cap KJ,\; N = BC \cap KD,\; L = FO \cap KE$. Theo bổ đề ta có $F, G, D$ thẳng hàng và $F, J, O$ thẳng hàng.

Xét $\triangle GDK$ có ba đường cao $NG, DE, KF$ đồng quy tại trực tâm $S$. Từ đó $G$ là trực tâm $\triangle SKD$, suy ra $G$ là tâm nội tiếp $\triangle FEN$, nên $FS, FG$ là hai phân giác ngoài và trong của $\widehat{TFN}$. Do đó:
$$F(SG, TN) = -1 \implies (SG, TN) = -1 \quad (1).$$
Mặt khác $\frac{LJ}{LO} = \frac{JG}{OK} = \frac{GJ}{OD} = \frac{FJ}{FO}$, nên $(FL, JO) = -1 \Rightarrow K(FL, JO) = -1$, tức $(SG, T'N) = -1$ (2). Từ (1) và (2) suy ra $T \equiv T'$, ta có đpcm.

---

**Bài 7.** *Cho $\triangle ABC$ nhọn. Gọi $M, N$ là điểm chính giữa hai cung nhỏ $\widehat{AC}, \widehat{AB}$ của $(O) = (ABC)$. Lấy $G$ thuộc cung nhỏ $BC$ ($G \ne B, C$). Gọi $I_1, I_2$ là tâm nội tiếp $\triangle ABG, \triangle ACG$; $P$ là giao điểm thứ hai của $(O)$ và $(GI_1I_2)$. Hai tiếp tuyến của $(O)$ tại $M, N$ cắt nhau tại $Q$. Chứng minh $A, P, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b7.svg' | relative_url }}" alt="Hình vẽ Bài 7">
  <figcaption>Hình vẽ Bài 7</figcaption>
</figure>

**Lời giải.** Theo bổ đề, $NA = NB = NI_1$ và $MA = MC = MI_2$. Lại có $\widehat{PNI_1} = \widehat{PMI_2}$ và $\widehat{PI_1G} = \widehat{PI_2G}$, nên $\triangle PI_1N \sim \triangle PI_2M$. Suy ra:
$$\frac{PN}{PM} = \frac{NI_1}{MI_2} = \frac{NA}{MA}.$$
Do đó $NAMP$ là tứ giác điều hòa trên $(O)$, tức $A, P, Q$ thẳng hàng.

*(Nhận xét: Điểm $P$ chính là tiếp điểm của đường tròn mixtilinear nội tiếp góc $\widehat{BAC}$ với $(O)$.)*

---

**Bài 8 (HSG tỉnh Ninh Bình ngày 2, 2018–2019).** *Tứ giác lồi $ABCD$ nội tiếp $(O)$. Đường tròn $(I)$ tiếp xúc với các tia $AB, AD$ tại $E, F$ và tiếp xúc trong với $(O)$ tại $T$. Hai tiếp tuyến của $(O)$ tại $A$ và $T$ cắt nhau tại $K$. Các đường thẳng $TE, TF$ cắt lại $(O)$ tại $M, N$.*
- *a) Chứng minh $K, M, N$ thẳng hàng.*
- *b) Phân giác $\widehat{BAC}$ cắt $MC$ tại $P$, đường thẳng $KP$ cắt $CN$ tại $Q$. Chứng minh nếu $N$ là tâm ngoại tiếp $\triangle ADQ$ thì bán kính nội tiếp $\triangle ABC$ và $\triangle ACD$ bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-10-b8.svg' | relative_url }}" alt="Hình vẽ Bài 8 (Ninh Bình 2018-2019)">
  <figcaption>Hình vẽ Bài 8</figcaption>
</figure>

**Lời giải.**
a) Gọi $L$ là giao điểm thứ hai của $AT$ với $(I)$. Phép vị tự tâm $T$ biến $(I) \mapsto (O)$ biến $E \mapsto M,\; F \mapsto N,\; L \mapsto A,\; T \mapsto T$, nên biến tứ giác điều hòa $TELF$ thành tứ giác điều hòa $TMAN$. Do đó $K, M, N$ thẳng hàng.

b) Theo bổ đề, $M, N$ là điểm chính giữa cung $\widehat{AB}, \widehat{AC}$ (và cung $\widehat{AD}$ tương ứng), nên $P$ là tâm nội tiếp $\triangle ABC$. Mặt khác $Q$ nằm trên phân giác $\widehat{ACD}$ và $NQ = NA = ND$, nên $Q$ là tâm nội tiếp $\triangle ACD$. Gọi $r_1, r_2$ là bán kính nội tiếp $\triangle ABC, \triangle ACD$. Áp dụng Menelaus cho $\triangle MCN$ với cát tuyến $K, P, Q$:
$$\frac{PC}{PM} \cdot \frac{MK}{KN} \cdot \frac{NQ}{QC} = 1 \iff \frac{PC}{AM} \cdot \frac{MK}{KN} \cdot \frac{NA}{QC} = 1 \iff \frac{QC}{PC} = \frac{AN}{AM} \cdot \frac{KM}{KN}.$$
Mà $\triangle KAM \sim \triangle KNA$ (g.g) cho $\frac{KM}{KN} = \left(\frac{AM}{AN}\right)^2$, suy ra:
$$\frac{QC}{PC} = \frac{AM}{AN} = \frac{\sin\widehat{ACM}}{\sin\widehat{ACN}} \implies QC\sin\widehat{ACN} = PC\sin\widehat{ACM} \implies r_1 = r_2.$$

## Bài tập rèn luyện

1. Cho $\triangle ABC$ có đường tròn nội tiếp $(I)$ và ngoại tiếp $(O)$. Đường tròn $(A, IA)$ cắt $(O)$ tại $M, N$ ($M$ khác phía $C$ so với $AB$); $MN$ cắt $AB, AC$ tại $P, Q$. Đường tròn $(K)$ tiếp xúc trong với $(O)$ và tiếp xúc với $AB, AC$. Chứng minh $(K)$ tiếp xúc với $(APQ)$.
2. *(Olympic KHTN Hà Nội ngày 2, 2017)* Cho $\triangle ABC$ nhọn, không cân nội tiếp $(O)$, tâm nội tiếp $I$. $AI$ cắt $BC$ tại $D$ và cắt $(O)$ tại $K \ne A$. Lấy $P \in (IBC)$ nằm trong $\triangle ABC$; $PK \cap BC = L$, $AL \cap (O) = F \ne A$, $KF \cap BC = T$. Gọi $Q$ đối xứng $P$ qua $K$, $AQ \cap (O) = R \ne A$. Chứng minh: a) $PT \parallel KR$; b) Nếu $AP \cap (O) = E \ne A$ thì $S_{\triangle KEP} = S_{\triangle KET}$.
3. Cho $\triangle ABC$ nhọn nội tiếp $(O)$, $D$ thay đổi trong tam giác sao cho $\widehat{BDC} = 90^\circ$. Gọi $I$ là trung điểm $BC$. Đường tròn $(J)$ có tâm $J \in BC$, tiếp xúc $DI$ tại $D$, cắt $(O)$ tại $E, F$ và cắt $BC$ tại $G$. Đường tròn $(K)$ qua $G$ và tiếp xúc $(O)$ tại $E$. Gọi $H = EF \cap BC$. Chứng minh giao điểm của $HK$ và $FG$ cố định.
4. *(Chọn đội tuyển TP. Hồ Chí Minh ngày 1, 2018–2019)* Cho dây cung cố định $AB$ (không là đường kính) của $(O)$ cố định, $M$ là trung điểm cung nhỏ $AB$. Xét đường tròn $(O')$ thay đổi tiếp xúc với đoạn $AB$ và tiếp xúc trong với $(O)$ tại một điểm thuộc cung lớn $AB$ ($O'$ khác phía $M$ so với $AB$). Các đường thẳng qua $M$ vuông góc $O'A, O'B$ cắt $AB$ tại $C, D$.
   a) Chứng minh $AB = 2CD$.
   b) Lấy $T \in (O')$ sao cho $\widehat{ATB} = 90^\circ$; tiếp tuyến tại $T$ của $(O')$ cắt $AB$ tại $N$; $MN$ cắt lại $(O)$ tại $K$. Đường tròn qua $M, K$ tiếp xúc ngoài với $(O')$ tại $S$. Chứng minh $S$ di động trên một đường tròn cố định khi $(O')$ thay đổi.
