---
layout: thtt_article
title: "Đặc biệt hóa bài hình học Balkan MO 2009"
slug: 10-dac-biet-hoa-bai-hinh-hoc-balkan-mo-2009
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) & Trương Thị Thúy Vân (GV ĐHSPKT Vĩnh Long)"
issue: 503
month: "05"
year: 2019
magazine_pages: "34–38"
pages: [36, 37, 38, 39, 40]
lang: vi
permalink: /thtt/503/10-dac-biet-hoa-bai-hinh-hoc-balkan-mo-2009/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Tiêu đề mục Bạn đọc tìm tòi">
</figure>

Kì thi Olympic Toán Balkan lần thứ 26 tổ chức từ ngày 28/4 đến 4/5/2009 tại Kragujevac, Serbia có bài hình học của tác giả *Liubomir Chiriac* (Moldova) rất thú vị. Bài viết này khai thác hướng đặc biệt hóa bài toán đó, dẫn tới mô hình **điểm Dumpty** trong tam giác.

**Bài 1 (Balkan MO 2009).** *Cho điểm $M$ nằm trên cạnh $AB$ và điểm $N$ nằm trên cạnh $AC$ của tam giác $ABC$ sao cho $MN \parallel BC$. Các đường thẳng $BN$ và $CM$ cắt nhau tại $P$. Các đường tròn ngoại tiếp tam giác $BMP$ và $CNP$ cắt nhau tại hai điểm $P$ và $Q$. Chứng minh rằng $\widehat{BAQ} = \widehat{CAP}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-33-balkan-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1 Balkan MO 2009">
<figcaption>Hình vẽ Bài 1 (Balkan MO 2009).</figcaption>
</figure>

**Lời giải.** Do các tứ giác $BMPQ$ và $CNPQ$ nội tiếp nên $\widehat{BMQ} = \widehat{BPQ} = \widehat{NCQ}$ và $\widehat{BQM} = \widehat{MPB} = \widehat{NQC}$. Suy ra $\triangle MQB \backsim \triangle CQN$, do đó:

$$\frac{d(Q, AB)}{d(Q, AC)} = \frac{d(Q, MB)}{d(Q, NC)} = \frac{BM}{CN} = \frac{AB}{AC},$$

hay $AQ$ là đường đối trung của $\triangle ABC$ nên $\widehat{BAQ} = \widehat{CAP}$.

**Định nghĩa điểm Dumpty.** Khi cho đường thẳng $MN \parallel BC$ suy biến về trùng với $A$, điểm $Q$ trở thành giao điểm thứ hai của đường tròn qua $B$ tiếp xúc $AC$ tại $A$ và đường tròn qua $C$ tiếp xúc $AB$ tại $A$. Khi đó $Q$ thỏa mãn $\widehat{QBA} = \widehat{QAC}$ và $\widehat{QAB} = \widehat{QCA}$, gọi là **điểm $A$-Dumpty** của $\triangle ABC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-34-diem-dumpty.svg' | relative_url }}" alt="Mô hình điểm A-Dumpty trong tam giác ABC">
<figcaption>Mô hình điểm $A$-Dumpty.</figcaption>
</figure>

**Bài 2.** *Cho tam giác $ABC$ ($AB < AC$) nhọn nội tiếp $(O)$. Gọi $M$ là trung điểm $BC$, $AM$ cắt $(O)$ tại $D$, $BD$ cắt $AC$ tại $F$, $CD$ cắt $AB$ tại $E$. Đường tròn $(ABF)$ và $(ACE)$ cắt nhau tại $A, P$. Gọi $(S_1)$ là đường tròn qua $C$ tiếp xúc $AB$ tại $A$, $(S_2)$ là đường tròn qua $B$ tiếp xúc $AC$ tại $A$, $Q = (S_1) \cap (S_2)$. Chứng minh: a) $A, Q, P$ thẳng hàng; b) Tam giác $OPQ$ vuông.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-35-balkan-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2: Điểm Dumpty Q, điểm Miquel P và tam giác vuông OPQ">
<figcaption>Hình vẽ Bài 2.</figcaption>
</figure>

**Lời giải.** a) $P$ là điểm Miquel của tứ giác toàn phần $ABDCEF$, theo định lý Brocard ta có $OM \perp EF$. Bằng phương tích suy ra $E, P, F$ thẳng hàng và $OP \perp EF$, do đó $O, M, P$ thẳng hàng và $BC \parallel EF$. Từ đó $PB, PC$ là tiếp tuyến của $(O)$, suy ra $AP$ là đường đối trung. Mặt khác $\triangle BAQ \backsim \triangle ACQ$ nên $AQ$ cũng là đường đối trung $\Rightarrow A, P, Q$ thẳng hàng.
b) Tứ giác $OBPC$ nội tiếp đường tròn đường kính $OP$. Ta có $\widehat{BQC} = 360^\circ - \widehat{AQB} - \widehat{AQC} = 2\widehat{BAC} = \widehat{BOC}$, suy ra $Q$ thuộc đường tròn đường kính $OP \Rightarrow OQ \perp OP$ (hay $Q$ là hình chiếu của $O$ lên đường đối trung $AP$).

**Bài 3 (USAMO 2008).** *Cho tam giác $ABC$ nhọn không cân nội tiếp $(O)$, đường trung trực của $AB, AC$ cắt trung tuyến $AM$ tại $D, E$. Gọi $F = BD \cap CE$; $N, P$ là trung điểm $AB, AC$. Chứng minh $N, F, O, P$ đồng viên.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-36-usamo-2008.svg' | relative_url }}" alt="Hình vẽ Bài 3 USAMO 2008">
<figcaption>Hình vẽ Bài 3 (USAMO 2008).</figcaption>
</figure>

**Lời giải.** Gọi $Q$ là điểm $A$-Dumpty của $\triangle ABC$. Gọi $D' = BQ \cap AM,\; E' = CQ \cap AM$. Do $\widehat{ABQ} = \widehat{QAC} = \widehat{BAD'}$ nên $\triangle BD'A$ cân tại $D' \Rightarrow D \equiv D'$. Tương tự $E \equiv E'$, suy ra $Q \equiv F$. Do $F$ là điểm $A$-Dumpty nên $\widehat{OFA} = 90^\circ$, suy ra $N, F, O, P$ cùng thuộc đường tròn đường kính $AO$.

**Bài 4 (USA TST 2008).** *Cho tam giác $ABC$ trọng tâm $G$, $P$ thay đổi trên $BC$, $Q \in AC, R \in AB$ sao cho $PQ \parallel AB, PR \parallel AC$. Chứng minh $(AQR)$ luôn đi qua điểm $X$ cố định thỏa mãn $\widehat{BAG} = \widehat{CAX}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-37-usa-tst-2008.svg' | relative_url }}" alt="Hình vẽ Bài 4 USA TST 2008">
<figcaption>Hình vẽ Bài 4 (USA TST 2008).</figcaption>
</figure>

**Lời giải.** Chọn $X$ là điểm $A$-Dumpty của $\triangle ABC$. Ta có $\triangle AXB \backsim \triangle CXA \Rightarrow \dfrac{XB}{XA} = \dfrac{AB}{AC}$. Mà $\dfrac{BR}{AQ} = \dfrac{AB}{AC}$ và $\widehat{ABX} = \widehat{CAX}$ nên $\triangle BRX \backsim \triangle AQX \Rightarrow \widehat{RXQ} = \widehat{AXB} = 180^\circ - \widehat{RAQ}$, suy ra $AQXR$ nội tiếp.

**Bài 5 (2013 All-Russian Olympiad).** *Các hình vuông $CAKL$ và $CBMN$ vẽ ngoài $\triangle ABC$ nhọn. $CN$ cắt $AK$ tại $X$, $CL$ cắt $BM$ tại $Y$. $P$ nằm trong $\triangle ABC$ là giao điểm của $(KXN)$ và $(LYM)$, $S$ là trung điểm $AB$. Chứng minh $\widehat{ACS} = \widehat{BCP}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-38-all-russian-2013.svg' | relative_url }}" alt="Hình vẽ Bài 5 All-Russian Olympiad 2013">
<figcaption>Hình vẽ Bài 5 (2013 All-Russian Olympiad).</figcaption>
</figure>

**Lời giải.** Gọi $D = KL \cap MN$, thì $D \in (KXN) \cap (LYM) \Rightarrow DP$ là trục đẳng phương. Do $\triangle ACX \backsim \triangle BCY \Rightarrow CX \cdot CN = CY \cdot CL \Rightarrow P, C, D$ thẳng hàng. Lại có $\dfrac{d(D, AC)}{d(D, BC)} = \dfrac{AC}{CB}$ nên $DP$ là đường đối trung đỉnh $C$, suy ra $\widehat{ACS} = \widehat{BCP}$.

**Bài 6 (HSG lớp 10 Chuyên ĐHSP Hà Nội 2013–2014)** và tổng quát là **Bài 7 (HSG Ninh Bình ngày 1, 2018–2019):** *Cho $\triangle ABC$ nội tiếp $(O)$. Dựng phía ngoài hai hình bình hành $ABMN, ACPQ$ sao cho $\triangle ABN \backsim \triangle CAP$. Gọi $G = AQ \cap BM,\; H = AN \cap CP$; $(GMQ)$ cắt $(HNP)$ tại $E, F$ ($E$ nằm trong $(O)$). Chứng minh: a) $A, E, F$ thẳng hàng; b) $B, C, E, O$ đồng viên.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-39-ninh-binh-2019.svg' | relative_url }}" alt="Hình vẽ Bài 7 HSG Ninh Bình 2018-2019">
<figcaption>Hình vẽ Bài 7 (HSG Ninh Bình 2018–2019).</figcaption>
</figure>

**Lời giải.** a) Gọi $D = BM \cap CP \Rightarrow AGDH$ là hình bình hành và $ABDC$ nội tiếp $(O)$. Từ $\triangle ABC \backsim \triangle GAD$ và $\triangle ABN \backsim \triangle CAP$ suy ra $GA\cdot AQ = AN\cdot AH$, tức $A$ thuộc trục đẳng phương $EF$ của $(GMQ)$ và $(HNP)$.
b) Chứng minh $F = MN \cap PQ$ và $G, H, E$ thẳng hàng, từ đó $AEBG, AEHC$ nội tiếp $\Rightarrow \widehat{BAE} = \widehat{ACE}$, suy ra $E$ là điểm $A$-Dumpty của $\triangle ABC$. Theo Bài 2, $B, C, E, O$ đồng viên.

**Bài 8 (USA TST 2017).** *Cho $\triangle ABC$ nhọn không cân nội tiếp $(O)$, tiếp tuyến tại $A$ cắt $BC$ tại $T$. Đường tròn đường kính $AT$ cắt $(OBC)$ tại $A_1, A_2$ ($OA_1 < OA_2$). Định nghĩa tương tự $B_1, B_2, C_1, C_2$. Chứng minh $AA_1, BB_1, CC_1$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-40-usa-tst-2017.svg' | relative_url }}" alt="Hình vẽ Bài 8 USA TST 2017">
<figcaption>Hình vẽ Bài 8 (USA TST 2017).</figcaption>
</figure>

**Lời giải.** Kẻ tiếp tuyến tại $A, B, C$ cắt nhau tại $X, Y, Z$. Đường đối trung $AX$ cắt $(O)$ tại $D$, gọi $M$ là trung điểm $AD$ và $K$ là điểm Miquel của tứ giác toàn phần $ZBCYXT$. Do $ABDC$ điều hòa nên $O, M, T$ thẳng hàng, $M$ nằm trên đường tròn đường kính $AT$ và $(OBC)$. Chứng minh được $K$ cũng nằm trên đường tròn đường kính $AT$ và $(OBC)$, suy ra $M \equiv A_1$. Vậy $AA_1$ là đường đối trung đỉnh $A$, do đó $AA_1, BB_1, CC_1$ đồng quy tại điểm Lemoine của $\triangle ABC$.

## Bài tập rèn luyện

1. *(China TST 2010)* Cho tứ giác lồi $ABCD$. $AB \cap CD = E$ ($B$ giữa $A, E$), $AD \cap BC = F$ ($D$ giữa $A, F$). $(BEC)$ và $(CFD)$ cắt nhau tại $C, P$. Chứng minh $\widehat{BAP} = \widehat{CAD} \Leftrightarrow BD \parallel EF$.
2. Cho $\triangle ABC$ nội tiếp $(O)$, tiếp tuyến tại $B, C$ cắt nhau tại $S$. Đường qua $A$ song song $BC$ cắt $SC$ tại $U$, đường qua $A$ song song $SC$ cắt $BC$ tại $V$, $D = AS \cap UV$. Chứng minh $O, D, B, C, S$ đồng viên.
3. Cho $\triangle ABC$, $B', C'$ là trung điểm $AC, AB$, $H$ là chân đường cao từ $A$. Chứng minh $(AB'C'), (BHC'), (CHB')$ có một điểm chung $I$ và $HI$ đi qua trung điểm $B'C'$.
4. *(Iran TST 2017)* Cho $P$ trong tứ giác $ABCD$ sao cho $\widehat{BPC} = 2\widehat{BAC}$, $\widehat{PCA} = \widehat{PAD}$, $\widehat{PDA} = \widehat{PAC}$. Chứng minh $\widehat{PBD} = |\widehat{PCA} - \widehat{BCA}|$.
