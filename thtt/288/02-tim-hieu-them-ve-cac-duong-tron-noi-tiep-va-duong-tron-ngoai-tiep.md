---
layout: thtt_article
title: "Tìm hiểu thêm về các đường tròn nội tiếp và đường tròn ngoại tiếp"
slug: "02-tim-hieu-them-ve-cac-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đề (Sở GD–ĐT Hải Phòng)"
issue: 288
month: "06"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/288/02-tim-hieu-them-ve-cac-duong-tron-noi-tiep-va-duong-tron-ngoai-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Cho đường tròn nội tiếp tam giác $ABC$ với các tiếp điểm $D, E, F$ thuộc các cạnh $AB, AC, BC$ tương ứng. Lúc đó đường tròn này ngoại tiếp tam giác $DEF$. Vẽ các đường tròn nội tiếp các tam giác $DEF, ADE, BDF, CEF$ (h.1). Ta thử xét xem có mối liên hệ gì giữa các đường tròn nói trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p02-h1-tam-giac-duong-tron.svg' | relative_url }}" alt="Hình 1: Tam giác ABC và các đường tròn nội tiếp">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $M$ là giao điểm của đường tròn tâm $I$ ngoại tiếp $\triangle DEF$ với $AI$, lúc đó $M$ là điểm chính giữa cung nhỏ $DE$. Tia phân giác $FM$ của góc $DFE$ đi qua tâm $K$ của đường tròn nội tiếp $\triangle DEF$.

Từ tính chất của tiếp tuyến và góc nội tiếp của đường tròn tâm $I$ ta có:
$$\angle ADM = \angle DEM = \angle EDM \Rightarrow DM \text{ là tia phân giác của góc } ADE,$$
do đó $M$ chính là tâm của đường tròn nội tiếp $\triangle ADE$.

Tương tự như thế, các tâm $N$ và $P$ của các đường tròn nội tiếp $\triangle BDF$, $\triangle CEF$ là điểm chính giữa của cung nhỏ $DF$ và $EF$. $\qquad (1)$

Dễ thấy $EN, DP$ đều đi qua điểm $K$.

Ta có:
$$\text{sđ}\angle MKE = \frac{1}{2}\text{sđ}\;\overset{\frown}{ME} + \frac{1}{2}\text{sđ}\;\overset{\frown}{NF} = \frac{1}{2}\text{sđ}\;\overset{\frown}{MD} + \frac{1}{2}\text{sđ}\;\overset{\frown}{ND} = \text{sđ}\angle MEN.$$
Suy ra $ME = MK$. $\qquad (2)$

Gọi $H$ là giao điểm của $MI$ và $DE$. Từ điểm $K$ kẻ $KT$ (nằm trong góc $MKE$) tiếp xúc với đường tròn tâm $M$ tại $T$.

Từ $(2)$, $MH = MT$ và $\angle MHE = \angle MTK = 90^\circ$ suy ra $\triangle MHE = \triangle MTK \Rightarrow \angle MEH = \angle MKT$.

Mặt khác $\angle MED = \angle MFE$ nên $\angle MKT = \angle MFE$, suy ra $KT \parallel FE$. $\qquad (3)$

Tương tự từ điểm $K$ kẻ $KX$ (nằm trong góc $NKF$) tiếp xúc với đường tròn tâm $N$ tại $X$, suy ra $KX \parallel FE$. $\qquad (4)$

Từ $(3), (4)$ rút ra: Tiếp tuyến chung ngoài của hai đường tròn tâm $M$ và tâm $N$ tiếp xúc với cạnh $DE$ và $DF$ mà cắt $\triangle MNP$ thì đi qua điểm $K$ và song song với cạnh $EF$. $\qquad (5)$

Ta có kết luận tương tự với các tiếp tuyến chung ngoài của các cặp đường tròn tâm $M$ và $P$, tâm $N$ và $P$.

Như vậy ta đã chứng minh được:

**Định lí 1.** *Cho đường tròn tâm $I$ nội tiếp tam giác $ABC$ với các tiếp điểm $D, E, F$ thuộc các cạnh $AB, AC, BC$ tương ứng. Thế thì:*
*a) Tâm $M, N, P$ của các đường tròn nội tiếp $\triangle ADE, \triangle BDF, \triangle CEF$ là điểm chính giữa các cung nhỏ $DE, DF, EF$ tương ứng.*
*b) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$, tâm $N$, tâm $P$ mà chúng cắt $\triangle MNP$ thì tương ứng song song với các cạnh của $\triangle DEF$ và đồng quy tại tâm $K$ của đường tròn nội tiếp $\triangle DEF$.*

Đảo lại ta có:

**Định lí 2.** *Cho đường tròn tâm $I$ ngoại tiếp tam giác $DEF$. Gọi $M, N, P$ lần lượt là điểm chính giữa của các cung nhỏ $DE, DF, EF$. Vẽ các đường tròn tâm $M$, tâm $N$, tâm $P$ theo thứ tự tiếp xúc với $DE, DF, EF$. Thế thì:*
*a) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$, tâm $N$, tâm $P$ mà chúng cắt $\triangle MNP$ thì tương ứng song song với các cạnh của $\triangle DEF$ và đồng quy tại tâm $K$ của đường tròn nội tiếp $\triangle DEF$.*
*b) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$, tâm $N$, tâm $P$ mà chúng không cắt $\triangle MNP$ thì cắt nhau tại $3$ điểm $A, B, C$ là $3$ đỉnh của tam giác ngoại tiếp đường tròn tâm $I$ với các tiếp điểm $D, E, F$.*

*Chứng minh.* Câu (a) trong ĐL2 chỉ là cách phát biểu khác của câu (b) trong ĐL1.

b) Xem hình 1. Từ điểm $D$ kẻ tiếp tuyến $DA$ với đường tròn tâm $M$ và tiếp tuyến $DB$ với đường tròn tâm $N$. Do tính chất của tiếp tuyến và góc nội tiếp ta có:
$$\angle ADM = \angle MDE = \angle MED, \qquad (6)$$
$$\angle BDF = 2(\angle NDF) = 2(\angle NEF) = \angle DEF. \qquad (7)$$
Từ $(6), (7)$ có $\angle MDF + \angle ADM + \angle BDF = \angle MDF + \angle MED + \angle DEF = \angle MDF + \angle MEF = 180^\circ$ nên $A, D, B$ thẳng hàng. Từ $(6)$ cũng suy ra $DA$ là tiếp tuyến của đường tròn tâm $I$ ngoại tiếp $\triangle DEF$ nên $ABC$ là tam giác ngoại tiếp đường tròn tâm $I$ với các tiếp điểm $D, E, F$.

Xét vấn đề tương tự đối với tứ giác, ta có:

**Định lí 3.** *Cho đường tròn nội tiếp tứ giác $ABCD$ với các tiếp điểm $E, F, G, H$ thuộc các cạnh $AB, BC, CD, DA$ tương ứng. Thế thì:*
*a) Tâm $M, N, P, Q$ của các đường tròn nội tiếp $\triangle AHE, \triangle BEF, \triangle CFG, \triangle DGH$ là điểm chính giữa các cung nhỏ $HE, EF, FG, GH$ tương ứng.*
*b) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$ và tâm $N$, tâm $N$ và tâm $P$, tâm $P$ và tâm $Q$, tâm $Q$ và tâm $M$ mà chúng cắt tứ giác $MNPQ$ thì cắt nhau tại $4$ điểm $X, Y, U, V$ là $4$ đỉnh của một hình thoi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p03-h2-tu-giac-duong-tron.svg' | relative_url }}" alt="Hình 2: Tứ giác ABCD ngoại tiếp đường tròn (I) và hình thoi XYUV">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Xem hình 2.
a) Đường tròn tâm $I$ nội tiếp tứ giác $ABCD$ cắt $AI$ tại $M$ và $AI$ cắt $HE$ tại $K$. Lúc đó $M$ là điểm chính giữa của cung nhỏ $HE$. Từ tính chất của tiếp tuyến và góc nội tiếp ta có: $\angle AEM = \angle MHE = \angle MEH$ suy ra $EM$ là tia phân giác của góc $AEH$, do đó $M$ chính là tâm đường tròn nội tiếp $\triangle AHE$. Tương tự tâm $N, P, Q$ của các đường tròn nội tiếp $\triangle BEF, \triangle CFG, \triangle DGH$ là điểm chính giữa các cung nhỏ $EF, FG, GH$ tương ứng.

b) Gọi giao điểm của $4$ tiếp tuyến chung ngoài nói trong định lí 3 là $X, Y, U, V$ như ở hình 2. Theo chứng minh $(5)$ của ĐL2 thì $XY \parallel HF \parallel UV$ và $XV \parallel EG \parallel YU$ nên tứ giác $XYUV$ là hình bình hành.

Giả sử đường thẳng $AB$ tiếp xúc với các đường tròn tâm $M$, tâm $N$ ở $A_1, B_1$ tương ứng. Tương tự như thế xác định được các tiếp điểm $B_2, C_2, C_1, D_1, D_2, A_2$ như trên hình vẽ. Vì $ABCD$ là tứ giác ngoại tiếp nên $AB + CD = AD + BC$.

Từ đó $A_1B_1 + C_1D_1 = A_2D_2 + B_2C_2$, suy ra $XY + UV = XV + YU$, nhưng $XYUV$ là hình bình hành nên $XY = UV$. Vậy $XYUV$ là hình thoi.

Đảo lại, ta có:

**Định lí 4.** *Cho đường tròn tâm $I$ ngoại tiếp tứ giác $EFGH$. Gọi $M, N, P, Q$ lần lượt là điểm chính giữa các cung nhỏ $HE, EF, FG, GH$. Vẽ các đường tròn tâm $M$, tâm $N$, tâm $P$, tâm $Q$ tiếp xúc với $HE, EF, FG, GH$ tương ứng. Thế thì:*
*a) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$ và tâm $N$ mà chúng cắt tứ giác $MNPQ$, tâm $N$ và tâm $P$, tâm $P$ và tâm $Q$, tâm $Q$ và tâm $M$ thì cắt nhau tại $4$ điểm $X, Y, U, V$ (mỗi điểm có $2$ tiếp tuyến đến cùng một đường tròn) và chúng là $4$ đỉnh của một hình thoi.*
*b) Các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$ và tâm $N$, tâm $N$ và tâm $P$, tâm $P$ và tâm $Q$, tâm $Q$ và tâm $M$ mà chúng không cắt tứ giác $MNPQ$ thì cắt nhau tại $4$ điểm $A, B, C, D$ (mỗi điểm có $2$ tiếp tuyến đến cùng một đường tròn) và chúng là $4$ đỉnh của tứ giác ngoại tiếp đường tròn tâm $I$ với các tiếp điểm $E, F, G, H$.*

*Chứng minh.* Câu (a) ĐL4 chính là cách phát biểu khác của câu (b) trong ĐL3.

b) Xem hình 2. Từ điểm $E$ kẻ tiếp tuyến $EA$ với đường tròn tâm $M$ và tiếp tuyến $EB$ với đường tròn tâm $N$. Do tính chất của tiếp tuyến và góc nội tiếp ta có:
$$\angle AEM = \angle MEH = \angle EHM, \qquad (8)$$
$$\angle BEF = 2(\angle NEF) = 2(\angle NHF) = \angle EHF. \qquad (9)$$
Từ $(8), (9)$ có $\angle MEF + \angle AEM + \angle BEF = \angle MEF + \angle EHM + \angle EHF = \angle MEF + \angle MHF = 180^\circ$ nên $A, E, B$ thẳng hàng. Từ $(8)$ cũng suy ra $EA$ là tiếp tuyến của đường tròn tâm $I$ ngoại tiếp tứ giác $HEFG$ nên $ABCD$ là tứ giác ngoại tiếp đường tròn tâm $I$ với các tiếp điểm $H, E, F, G$.

Một trường hợp tổng quát hơn ĐL3, ĐL4 có thể phát biểu như sau:

**Định lí 5.** *Cho tứ giác lồi $MNPQ$. Dựng các đường tròn tâm $M$, tâm $N$, tâm $P$, tâm $Q$ từng cặp rời nhau và dựng các tiếp tuyến chung ngoài của từng cặp đường tròn tâm $M$ và tâm $N$, tâm $N$ và tâm $P$, tâm $P$ và tâm $Q$, tâm $Q$ và tâm $M$. Các tiếp tuyến chung ngoài nói trên mà không cắt tứ giác $MNPQ$ thì cắt nhau tại $4$ điểm $A, B, C, D$ sao cho mỗi giao điểm này thuộc $2$ tiếp tuyến của cùng một đường tròn. Các tiếp tuyến chung ngoài nói trên mà cắt tứ giác $MNPQ$ thì cắt nhau tại $4$ điểm $X, Y, U, V$ sao cho mỗi giao điểm này thuộc $2$ tiếp tuyến của cùng một đường tròn. Chứng minh rằng tứ giác có $4$ đỉnh $A, B, C, D$ ngoại tiếp được khi và chỉ khi tứ giác có $4$ đỉnh $X, Y, U, V$ ngoại tiếp được.*

Các bạn hãy chứng minh ĐL này tương tự như cách chứng minh ĐL3.
