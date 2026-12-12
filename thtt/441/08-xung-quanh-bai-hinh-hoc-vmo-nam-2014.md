---
layout: thtt_article
title: "Xung quanh bài hình học VMO năm 2014"
slug: "08-xung-quanh-bai-hinh-hoc-vmo-nam-2014"
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 441
month: "03"
year: 2014
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/441/08-xung-quanh-bai-hinh-hoc-vmo-nam-2014/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi VMO năm 2014, ngày thứ nhất có một bài hình học hay, đề bài được phát biểu lại cho phù hợp với bài viết như sau.

**Bài toán 1.** *Cho tam giác nhọn $ABC$ nội tiếp trong đường tròn $(O)$. Gọi $I$ là điểm chính giữa của cung $\widehat{BC}$ không chứa $A$. Trên $AC$ lấy điểm $K$ khác $C$ sao cho $IK = IC$. Đường thẳng $BK$ cắt $(O)$ tại $D$ khác $B$. Trên $DI$ lấy điểm $M$ sao cho $CM$ song song với $AD$. Đường thẳng $KM$ cắt đường thẳng $BC$ tại $N$. Đường tròn ngoại tiếp tam giác $BKN$ cắt $(O)$ tại $P$ khác $B$. Chứng minh rằng $PK$ đi qua trung điểm của đoạn thẳng $AD$.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Do $I$ là điểm chính giữa cung $\widehat{BC}$ không chứa $A$ nên $IB = IC = IK$. Từ đó

$$\widehat{IKD} = 180^\circ - \widehat{IKB} = 180^\circ - \widehat{IBK} = \widehat{ICD}. \tag{1}$$

Do $I$ là điểm chính giữa cung $\widehat{BC}$ nên $DI$ là tia phân giác của $\widehat{BDC}$. (2)

Từ (1), (2) suy ra $\widehat{KID} = \widehat{CID}$. Vậy $\triangle KID = \triangle CID$ (c.g.c) suy ra $DK = DC$, do đó $DI$ là trung trực của $KC$. Tương tự $AI$ là trung trực của $BK$.

Gọi $IJ$ là đường kính của $(O)$ ta có $AJ \parallel KD$ và $JD \parallel AK$. Từ đó tứ giác $AJDK$ là hình bình hành, vậy $KJ$ đi qua trung điểm $AD$. Ta chỉ cần chứng minh ba điểm $J, K, P$ thẳng hàng. Thật vậy

$$\widehat{IPK} = \widehat{IPB} + \widehat{BPK} = \widehat{BAI} + \widehat{BNK} \quad (\text{tứ giác } BKNP \text{ nội tiếp})$$

$$= \widehat{BAI} + (\widehat{NKC} + \widehat{NCK}) = \widehat{BAI} + \widehat{MCK} + \widehat{BCK} \quad (ID \text{ là trung trực của } KC)$$

$$= \widehat{BAI} + \widehat{CAD} + \widehat{BCK} \quad (\text{do } CM \parallel AD) = \widehat{BAI} + \widehat{CBD} + \widehat{BCK} \quad (\text{do tứ giác } ABCD \text{ nội tiếp})$$

$$= \widehat{IAK} + \widehat{AKB} \quad (\text{tính chất góc ngoài}) = 90^\circ \quad (\text{do } BK \perp AI) = \widehat{IPJ} \quad (\text{do } IJ \text{ là đường kính của } (O)).$$

Từ đó suy ra ba điểm $P, K, J$ thẳng hàng. Từ các nhận xét trên ta có điều phải chứng minh. $\square$

Bài toán trên là một kết quả đẹp và chặt chẽ. Trong lời giải trên ta có thể tóm lược lại ý chính nằm trong bài toán sau.

**Bài toán 2.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với đường phân giác trong $AD$. Gọi $E$ là điểm đối xứng của $B$ qua đường $AD$; $BE$ cắt $(O)$ tại $F$ khác $B$. Gọi $M$ là điểm chính giữa cung $\widehat{BC}$ chứa $A$ của $(O)$. Chứng minh rằng $ME$ đi qua trung điểm của đoạn thẳng $AF$.*

Cách giải bài toán này nằm trong phần đầu của phép chứng minh trên. Đây là một kết quả khá có ý nghĩa. Bài toán 2 cũng có thể được nhìn dưới một cách khác như sau.

**Bài toán 3.** *Cho tam giác $ABC$ cân tại $A$; $P$ là một điểm thuộc đường thẳng $BC$. Chứng minh rằng điểm đối xứng của $C$ qua trung điểm của $AP$ nằm trên đường tròn ngoại tiếp tam giác $APB$.*

Đây là một kết quả đơn giản liên quan đến tứ giác nội tiếp. Tuy vậy nếu để ý kĩ các bạn dễ thấy là bài toán 3 thực chất cũng là bài toán 2 áp dụng cho tam giác cân $ABE$. Bài toán có một mở rộng cho tam giác bất kì như sau.

**Bài toán 4.** *Cho tam giác $ABC$. $P$ là một điểm thay đổi trên đường thẳng $BC$. Gọi $E, F$ lần lượt là các điểm đối xứng của $B, C$ qua trung điểm của đoạn thẳng $AP$.*

*a) Chứng minh rằng đường tròn ngoại tiếp tam giác $ACE, ABF$ cắt nhau tại một điểm $Q$ nằm trên $BC$.*

*b) Gọi $AH$ là đường cao của tam giác $ABC$. Chứng minh rằng $\overline{QP} = \overline{HB} + \overline{HC}$.*

**Lời giải.** *(Bạn đọc tự vẽ hình)*

a) Tứ giác $BCEF$ là hình bình hành nên

$$\widehat{AQB} = 180^\circ - \widehat{AFB} = \widehat{AEC} = 180^\circ - \widehat{AQC}$$

suy ra $\widehat{AQB} + \widehat{AQC} = 180^\circ$ nên $Q$ thuộc $BC$.

b) Gọi $R$ là điểm đối xứng với $Q$ qua trung điểm $I$ của $AF$ thì $R$ thuộc $EF$ và tứ giác $ARPQ$ là hình bình hành nên $\overline{PQ} = \overline{AR}$. Ta thấy tứ giác $BREQ$ là hình bình hành, nên

$$BR = QE. \tag{1}$$

Mặt khác $AECQ$ là hình thang nội tiếp nên $AECQ$ là hình thang cân, do đó

$$QC = QE. \tag{2}$$

Từ (1), (2) suy ra $BR = AC$, tứ giác $ARCB$ là hình thang cân nên $R$ cố định. Từ đó $\overline{PQ} = \overline{AR}$ (không đổi). Mặt khác gọi $AH$ là đường cao của tam giác $ABC$ cũng là đường cao của hình thang cân $ARCB$ ta dễ chứng minh $\overline{AR} = \overline{HB} + \overline{HC}$. Từ đó ta có điều phải chứng minh. $\square$

Nếu tam giác $ABC$ cân tại $A$ ta thu được bài toán 3. Nếu sử dụng cách phát biểu đối xứng ta có thể đề xuất bài toán như sau từ bài toán 2.

**Bài toán 5.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Đường tròn ngoại tiếp tam giác $BIC$ cắt $CA, AB$ lần lượt tại $E, F$ khác $B, C$. $BE, CF$ lần lượt cắt $(O)$ tại $M, N$ khác $B, C$. Gọi $K, L$ lần lượt là trung điểm của $AM, AN$. Chứng minh rằng $EK$ và $FL$ cắt nhau trên đường tròn $(O)$.*

Qua bài toán 2, ta thấy $EK, FL$ đều đi qua điểm chính giữa của cung $\widehat{BC}$ chứa $A$. Một cách tự nhiên bài toán 5 có thể mở rộng thành bài toán sau.

**Bài toán 6.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Một đường tròn $(D)$ đi qua $B, C$ cắt $CA, AB$ lần lượt tại $E, F$ khác $B, C$; $BE, CF$ lần lượt cắt $(O)$ tại $M, N$ khác $B, C$. Các điểm $K, L$ lần lượt thuộc $AM, AN$ sao cho $KL \parallel EF$; $BE \cap CF = S$; $EK \cap FL = T$. Chứng minh rằng ba điểm $A, S, T$ thẳng hàng.*

Bài toán 5 còn có một khai thác đáng chú ý như sau.

**Bài toán 7.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Đường tròn ngoại tiếp tam giác $BIC$ cắt $CA, AB$ lần lượt tại $E, F$ khác $B, C$. $BE, CF$ lần lượt cắt $(O)$ tại $M, N$ khác $B, C$. Gọi $K, L$ lần lượt là trung điểm của $AM, AN$.*

*a) Chứng minh rằng $EK$ và $FL$ cắt nhau tại điểm $T$ trên đường tròn $(O)$.*

*b) Giả sử $EK$ và $FL$ cắt $(O)$ tại $P, Q$ khác $T$; $PQ$ cắt $BC$ tại $S$. Chứng minh rằng đường thẳng $AS$ tiếp xúc đường tròn $(O)$.*

Bài toán 7 lại có một khai thác khá tự nhiên khác như sau.

**Bài toán 8.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Đường tròn ngoại tiếp tam giác $BIC$ cắt $CA, AB$ lần lượt tại $E, F$ khác $B, C$. $BE, CF$ lần lượt cắt $(O)$ tại $M, N$ khác $B, C$. Gọi $K, L$ lần lượt là trung điểm của $AM, AN$.*

*a) Chứng minh rằng $EK$ và $FL$ cắt nhau tại điểm $T$ trên đường tròn $(O)$.*

*b) Tiếp tuyến tại $A$ của $(O)$ cắt $BC$ tại $S$. Một đường thẳng thay đổi qua $S$ cắt $(O)$ tại $P, Q$ sao cho $P$ nằm giữa $S, Q$. $TP, TQ$ lần lượt cắt $AN, AM$ tại $K, L$. Chứng minh rằng $KL$ luôn đi qua một điểm cố định khi $P, Q$ di chuyển.*

Quay trở lại bài toán 1 ban đầu, ta lại có thể mở rộng tiếp tục như sau.

**Bài toán 9.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, đường phân giác trong góc $\widehat{BAC}$ cắt $(O)$ tại $D$ khác $A$. $E$ là điểm đối xứng $B$ qua $AD$. $BE$ cắt $(O)$ tại $F$ khác $B$. $P$ là một điểm di chuyển trên cạnh $AC$. $BP$ cắt $(O)$ tại $Q$ khác $B$. Đường thẳng qua $C$ song song $AQ$ cắt $FD$ tại điểm $G$.*

*a) Giả sử $EG$ cắt $BC$ tại $H$. Chứng minh rằng $B, P, E, H$ cùng thuộc một đường tròn, gọi đường tròn này là $(K)$.*

*b) Giả sử đường tròn $(K)$ cắt $(O)$ tại $L$ khác $B$. Chứng minh rằng $LP$ luôn đi qua một điểm $S$ cố định khi $P$ di chuyển.*

*c) Gọi $T$ là trung điểm của $PE$. Chứng minh rằng đường thẳng qua $T$ song song với $LS$ đi qua trung điểm $AF$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 9">
  <figcaption>Hình 2</figcaption>
</figure>

a) Tương tự phép chứng minh bài 1 ta thấy $DF$ là đường trung trực của $EC$. Do đó

$$\widehat{GEC} = \widehat{GCE} \quad (\text{do tính đối xứng}) = \widehat{CAF} \quad (\text{do } CG \parallel AF) = \widehat{CBF} \quad (\text{do } A, F, C, B \text{ thuộc một đường tròn}).$$

Từ đó suy ra $B, P, E, H$ thuộc một đường tròn.

b) Ta sẽ chứng minh rằng $LP$ đi qua điểm $S$ cố định là điểm chính giữa cung $\widehat{BC}$ chứa $A$. Thật vậy

$$\widehat{DLP} = \widehat{DLB} + \widehat{BLP} = \widehat{BAD} + \widehat{BEP} \quad (\text{do } B, L, E, P \text{ và } A, B, D, L \text{ cùng thuộc một đường tròn})$$

$$= \widehat{BAD} + \widehat{EBA} \quad (\text{do tính đối xứng}) = 90^\circ \quad (\text{do } AD \perp BE) = \widehat{DLS} \quad (\text{do } DS \text{ là đường kính của } (O)).$$

Từ đó dễ thấy $LP$ đi qua $S$. Ta có điều phải chứng minh.

c) Sử dụng kết quả bài 1 ta có tứ giác $ASFE$ là hình bình hành, nên $SE$ và $AF$ cắt nhau tại trung điểm $M$ của mỗi đường. Theo tính chất đường trung bình ta có $TM \parallel PS \equiv LS$. Hay đường thẳng qua $T$ song song $LS$ đi qua trung điểm $M$ của $AF$. Ta có điều phải chứng minh. $\square$

**Nhận xét.** Bài toán là mở rộng trực tiếp của bài thi VMO năm 2014, nếu cho $P \equiv E$. Nếu cắt gọn chỉ còn câu c) thì bài toán khá khó, tuy vậy việc trình bày bài toán thông qua ba ý làm bài toán trở nên nhẹ nhàng hơn. Bài toán mở rộng trên cũng mang lại cho ta một số khai thác có ý nghĩa như sau.

**Bài toán 10.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Đường tròn ngoại tiếp tam giác $BIC$ cắt $CA, AB$ tại $E, F$ khác $C, B$. Một đường tròn $(K)$ bất kì đi qua $B, C$ cắt $CA, AB$ tại $P, Q$ khác $C, B$.*

*a) Đường tròn ngoại tiếp tam giác $BPE$ và $CQF$ lần lượt cắt $(O)$ tại $S, T$ khác $B, C$. Chứng minh rằng $ES$ và $FT$ cắt nhau tại điểm $U$ trên $(O)$.*

*b) Gọi $M, N$ lần lượt là trung điểm của $PE, QF$. Chứng minh rằng đường thẳng qua $M$ song song $ES$ và đường thẳng qua $N$ song song với $FT$ cắt nhau tại điểm $V$ thuộc $AU$.*

Bài toán trên có hướng giải giống như bài số 9. Các bạn hãy làm như một bài luyện tập.
