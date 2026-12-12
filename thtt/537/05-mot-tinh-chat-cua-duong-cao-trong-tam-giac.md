---
layout: thtt_article
title: "Một tính chất của đường cao trong tam giác"
slug: "05-mot-tinh-chat-cua-duong-cao-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Ngọc Tú (GV THPT chuyên Hà Giang)"
issue: 537
month: 3
year: 2022
magazine_pages: "16–19, 22"
pages: "16–19, 22"
lang: vi
permalink: /thtt/537/05-mot-tinh-chat-cua-duong-cao-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Các bài toán về trực tâm trong tam giác là các bài toán được khai thác nhiều trong các đề thi học sinh giỏi. Nghiên cứu kỹ các tính chất của trực tâm tam giác giúp ta có nhiều kỹ năng làm hình học phẳng. Sau đây tôi xin giới thiệu một tính chất đẹp của đường cao trong tam giác có nhiều ứng dụng thú vị sau đây.

**Tính chất.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, các đường cao $BE, CF$. Khi đó $OA \perp EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-1.svg' | relative_url }}" alt="Hình vẽ tính chất OA vuông góc EF">
</figure>

**Chứng minh.** Dễ thấy tứ giác $BCEF$ nội tiếp nên $\widehat{AFE} = \widehat{ACB}$, mà $\widehat{OAF} = 90^\circ - \widehat{ACB}$ suy ra $\widehat{OAF} + \widehat{AFE} = 90^\circ$, do đó $OA \perp EF$.

**Nhận xét.** Từ tính chất trên suy ra các tính chất khác như:
- i) Gọi $M, J$ lần lượt là trung điểm $BC, AH$ thì $MJ$ đi qua trung điểm $EF$ và $AJMO$ là hình bình hành;
- ii) $\widehat{JEM} = \widehat{JFM} = 90^\circ$.

Các tính chất nêu ở nhận xét trên khá đơn giản, xin dành bạn đọc tự chứng minh. Sau đây là một số bài toán ứng dụng tính chất nói trên.

---

**Bài 1.** *Cho tam giác $ABC$ nội tiếp trong đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại điểm $H$. Đường kính $AG$ của $(O)$ cắt $EF, BC$ lần lượt tại $X, Y$. Tiếp tuyến của $(O)$ tại điểm $G$ cắt $AD$ tại điểm $Z$. Chứng minh $XH \parallel YZ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-2.svg' | relative_url }}" alt="Hình vẽ Bài 1: XH song song YZ">
</figure>

**Lời giải.** Ta có các tứ giác $CDHE$ và $CGXE$ nội tiếp nên
$$AH \cdot AD = AE \cdot AC = AX \cdot AG.$$
Dẫn đến $DHXG$ là tứ giác nội tiếp. Chú ý rằng $DYGZ$ là tứ giác nội tiếp nên $\widehat{HXG} = \widehat{ZDG} = \widehat{ZYG}$, từ đó suy ra điều phải chứng minh.

**Nhận xét.** Bài toán trên còn có thể tổng quát như sau: *Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$. Ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Điểm $M$ thuộc cung nhỏ $BC$. $AM$ cắt $EF, BC$ lần lượt tại $K, N$. Đường thẳng qua $M$ và vuông góc với $AM$ cắt $AH$ tại điểm $L$. Chứng minh rằng $HK \parallel NL$.* (Lời giải xin dành cho bạn đọc.)

---

**Bài 2.** *Cho tam giác $ABC$ có hai đường cao $BE, CF$ cắt nhau tại $H$. Đường phân giác $AN$ của tam giác cắt $EF$ tại $M$, đường thẳng qua $M$ vuông góc với $EF$ cắt đường thẳng qua $N$ vuông góc với $BC$ tại $P$. Chứng minh $AP$ đi qua trung điểm của $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-3.svg' | relative_url }}" alt="Hình vẽ Bài 2: AP đi qua trung điểm BC">
</figure>

**Lời giải.** Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$, $AN$ cắt $(O)$ tại điểm thứ hai là $X$ thì $X$ là điểm chính giữa cung $\overset{\frown}{BC}$ không chứa $A$ của đường tròn $(O)$.

Do $EF \perp OA,\ EF \perp MP \Rightarrow OA \parallel MP$, $NP \perp BC,\ OX \perp BC \Rightarrow OX \parallel NP$, suy ra tam giác $PMN$ cân tại $P$. Do đó gọi $K$ là giao điểm của $NP$ và $AO$ thì tam giác $KAN$ cân tại $K$.

Gọi $U$ là giao điểm thứ hai của $AB$ với đường tròn $(K, KN)$; $V$ là giao điểm thứ hai của $AC$ với đường tròn $(K, KN)$. Ta có:
$$\frac{KP}{KU} = \frac{KP}{KN} = \frac{AM}{AN} = \frac{AE}{AB} \quad (\text{do } \triangle ABC \sim \triangle AEF),$$
mà $\widehat{PKU} = 2\widehat{UAN} = \widehat{EAB} \Rightarrow \triangle PKU \sim \triangle EAB$ (c.g.c) $\Rightarrow \widehat{KPU} = 90^\circ$. Tương tự $\widehat{KPV} = 90^\circ$, suy ra ba điểm $U, P, V$ thẳng hàng và $P$ là trung điểm của $UV$. Do $UV \parallel BC$ có $P$ là trung điểm $UV$ nên $AP$ đi qua trung điểm $BC$.

**Nhận xét.** Ta có bài toán tương tự: *Cho tam giác $ABC$ có hai đường cao $BE, CF$ cắt nhau tại $H$. Đường phân giác $AN$ cắt $(O)$ tại $X$, cắt $EF$ tại $M$. Lấy $U \in AB, V \in AC$ sao cho $NU \parallel BX, NV \parallel CX$. Gọi $P$ là trung điểm $UV$. Chứng minh rằng $PM = PN$.*

---

**Bài 3.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, các đường cao $BE, CF$ cắt nhau tại $H$. Tiếp tuyến tại $A$ của $(O)$ cắt $BC$ tại $S$. Trung tuyến $AM$ của tam giác $ABC$ cắt đường tròn đường kính $AH$ tại điểm thứ hai là $K$.*
- a) *Chứng minh tam giác $SAK$ cân tại $S$.*
- b) *Gọi $R$ là đỉnh của hình bình hành $AOSR$. Chứng minh hai tam giác $ARH$ và $ASK$ đồng dạng.*

**Lời giải.**

a) Gọi $J$ là trung điểm $AH$, theo tính chất trên ta có $JM \perp EF$, do $EF \parallel SA \Rightarrow MJ \perp SA$, kết hợp với $AJ \perp SM$ nên $J$ là trực tâm tam giác $ASM$ suy ra $SJ \perp AK$, mà đường trung trực của đoạn $AK$ cũng đi qua $J$ và vuông góc với $AK$, do đó $SJ$ là đường trung trực của $AK$ nên $SA = SK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-4.svg' | relative_url }}" alt="Hình vẽ Bài 3a: tam giác SAK cân tại S">
</figure>

b) Dựng hình bình hành $HRST$ ta có $HT \parallel RS \parallel AO,\ HT = RS = AO$ nên $AHTO$ là hình bình hành suy ra $AH \parallel OT,\ AH = OT \Rightarrow OT \perp BC$ và $O, T$ đối xứng nhau qua $BC$. Từ đó suy ra $RA = SO = ST = RH$ nên tam giác $RAH$ cân tại $R$. Do đó:
$$\widehat{RAS} = \widehat{ASO} = 90^\circ - \widehat{AOS} = 90^\circ - \widehat{AMS} = \widehat{HAM} \Rightarrow \widehat{RAH} = \widehat{SAK},$$
mà $\triangle SAK$ cân tại $S$ nên $\triangle ARH \sim \triangle ASK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-5.svg' | relative_url }}" alt="Hình vẽ Bài 3b: hình bình hành AOSR và HRST">
</figure>

Từ bài toán trên ta có bài toán khó hơn sau:

**Bài 3.1.** *Cho tam giác $ABC$, $A'$ là điểm đối xứng qua trung điểm $M$ của $BC$. $AA'$ cắt đường tròn $(A'BC)$ tại điểm thứ hai là $K$. Gọi $I, J$ lần lượt là tâm các đường tròn $(KAB)$ và $(KAC)$. $IJ$ cắt $BC$ tại điểm $S$. Chứng minh $SA$ là tiếp tuyến của đường tròn $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-6.svg' | relative_url }}" alt="Hình vẽ Bài 3.1: SA là tiếp tuyến của đường tròn (O)">
</figure>

**Lời giải.** Kẻ các đường cao $BE, CF$ của $\triangle ABC$. Gọi $H$ là trực tâm $\triangle ABC$. Do $ABA'C$ là hình bình hành và $BH \perp AC$ nên $\widehat{HBA'} = 90^\circ$ suy ra $\widehat{HKA'} = 90^\circ$, mà $\widehat{HFA} = 90^\circ$ nên $K$ thuộc đường tròn $(AEF)$ đường kính $AH$.

Ba đường tròn $(ABK), (ACK)$ và $(AEF)$ có chung trục đẳng phương $AK$ nên $IJ$ đi qua trung điểm $U$ của $AH$ và là đường trung trực của $AK \ (1)$.

Gọi $S'$ là giao điểm của tiếp tuyến tại $A$ của $(O)$ với $BC$, $U$ là trung điểm $AH$ ta có kết quả quen thuộc là $UM \perp EF$, kết hợp với $AU \perp S'M$ nên $U$ là trực tâm tam giác $AS'M$ suy ra $S'U \perp AK$ hay $S'$ thuộc trung trực $IJ$ của $AK \ (2)$.

Từ $(1)$ và $(2)$ suy ra $S' \equiv S$, do đó $SA$ là tiếp tuyến của $(O)$.

---

**Bài 4.** *Trên đường tròn $(O)$ cho hai điểm $B, C$ cố định và điểm $A$ di động. Tam giác $ABC$ có các đường cao là $BE, CF$. Gọi $M, N, P, X, Y$ lần lượt là trung điểm $BC, BE, CF, NP$ và $AM$. Chứng minh $XY$ đi qua điểm cố định khi $A$ thay đổi trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-7.svg' | relative_url }}" alt="Hình vẽ Bài 4: XY đi qua điểm cố định T">
</figure>

**Lời giải.** Gọi $H$ là trực tâm tam giác $ABC$; $Q, L$ lần lượt là trung điểm $AH$ và $EF$. Theo tính chất i) thì $AQMO$ là hình bình hành nên $Y$ là trung điểm $OQ$. Dễ thấy $MNLP$ là hình bình hành nên $Q, L, M, X$ thẳng hàng.

Gọi $T$ là giao điểm của $XY$ với $OM$. Áp dụng định lý Menelaus cho tam giác $QOM$ với ba điểm $X, Y, T$ thẳng hàng ta có:
$$\frac{YQ}{YO} \cdot \frac{TO}{TM} \cdot \frac{XM}{XQ} = 1 \Rightarrow \frac{TO}{TM} = \frac{XQ}{XM}.$$
Vì độ dài các đoạn thẳng $OM, BC$ không đổi nên
$$MQ = \sqrt{QF^2 + FM^2} = \sqrt{OM^2 + \frac{BC^2}{4}} \quad \text{không đổi.}$$
Lại có $\widehat{QFM} = 90^\circ$ nên $ML = \dfrac{MF^2}{MQ} = \dfrac{BC^2}{4MQ}$ không đổi, suy ra $XM$ không đổi, do đó $XQ = MQ - MX$ không đổi. Vậy $\dfrac{TO}{TM}$ không đổi, do $O, M$ cố định nên $T$ là điểm cố định.

---

**Bài 5.** *Cho tam giác $ABC$ có ba đường cao $AD, BE, CF$ cắt nhau tại điểm $H$. Gọi $K$ là trung điểm $AH$; $I$ là giao điểm của $AH$ và $EF$. Chứng minh $I$ là trực tâm tam giác $KBC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-05-8.svg' | relative_url }}" alt="Hình vẽ Bài 5: I là trực tâm tam giác KBC">
</figure>

**Lời giải.** Gọi $P, Q$ lần lượt là giao điểm của đường tròn đường kính $BC$ với $KB, KC$; $M$ là trung điểm $BC$.

Gọi $I'$ là giao điểm của $BQ$ và $CP$ thì $I'$ là trực tâm tam giác $KBC$ nên $I' \in AD$.

Ta chứng minh $I' \in EF$.

Gọi $S, S'$ lần lượt là giao điểm của $BC$ với $EF$ và $PQ$. Ta có $(S, D, B, C) = -1$ và $(S', D, B, C) = -1$ (hàng điều hòa cơ bản của tam giác $ABC$ và $KBC$) suy ra $S' \equiv S$. Tức là $PQ, EF, BC$ đồng quy tại điểm $S$.

Theo định lí Brocard thì $I'$ là trực tâm tam giác $SKM$ nên $SI' \perp KM$. Theo tính chất trên thì $EF \perp KM \Rightarrow SE \perp KM$ nên $S, E, F, I'$ là bốn điểm thẳng hàng suy ra $I' \equiv I$. Từ đó ta có điều phải chứng minh.

## MỘT SỐ BÀI TẬP ÁP DỤNG

**Bài 1.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường thẳng $AO$ cắt $EF$ và đường trung bình ứng với đỉnh $D$ của tam giác $DEF$ lần lượt tại $G, K$. Chứng minh hai đường tròn $(K, KG)$ và $(DEF)$ tiếp xúc nhau.

**Bài 2.** Cho tam giác $ABC$, ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $M, N$ lần lượt là trung điểm $BC, EF$. Gọi $X$ là giao điểm của $AO$ và $EF$.
- a) Chứng minh $HN \parallel DX$.
- b) Gọi $P$ là giao điểm của $KM$ và $DX$ (với $K$ là trung điểm $AH$). Chứng minh tâm đường tròn ngoại tiếp tam giác $KDM$ nằm trên đường thẳng $OP$.

**Bài 3.** Cho tam giác $ABC$ nhọn, không cân, nội tiếp đường tròn $(O)$. Ba đường cao $AD, BE, CF$ đồng quy tại $H$. Đường tròn đường kính $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $J$; $AD$ cắt đường tròn $(O)$ tại điểm thứ hai là $G$; $GJ$ cắt $BC$ tại $K$. Chứng minh rằng $KH$ chia đôi $EF$.

**Bài 4.** Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Lấy $K, L$ lần lượt thuộc các cạnh $AB, AC$ sao cho $HK \perp DE,\ HL \perp DF$. Gọi $T$ là trung điểm $KL$. Chứng minh $AT \perp EF$.

**Bài 5.** Cho tam giác $ABC$ có ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Đường phân giác của hai góc $\widehat{ABH}, \widehat{ACH}$ cắt nhau tại điểm $K$.
- a) Chứng minh $K$ thuộc đường tròn đường kính $BC$.
- b) Gọi $P, Q$ lần lượt là trung điểm của $BF, CE$; $X, Y$ lần lượt là giao điểm thứ hai của $KP, KQ$ với đường tròn đường kính $BC$; $KT$ là đường kính của đường tròn đường kính $BC$. Tiếp tuyến tại $T$ của đường tròn đường kính $BC$ cắt $XY$ tại $S$. Chứng minh $PQ \parallel MS$.

**Bài 6.** Cho tam giác $ABC$ không cân, không vuông tại $A$ nội tiếp đường tròn $(O)$, trực tâm $H$. Gọi $M, N$ lần lượt là trung điểm của $AB, AC$ và $E, F$ lần lượt là chân các đường cao hạ từ đỉnh $B, C$ của tam giác $ABC$. Gọi $P$ là giao điểm của $MN$ với tiếp tuyến của $(O)$ tại $A$. Gọi $Q$ là giao điểm thứ hai của $(O)$ với đường tròn ngoại tiếp tam giác $AEF$, $R$ là giao điểm của $AQ$ và $EF$. Chứng minh $PR \perp OH$.
