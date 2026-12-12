---
layout: thtt_article
title: "Từ một bài toán hình học trong sách giáo khoa Toán 8"
slug: "02-tu-mot-bai-toan-hinh-hoc-trong-sgk-toan-8"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Ngọc Đan (GV THCS Cầu Giấy, Hà Nội)"
issue: 404
month: "02"
year: 2011
magazine_pages: "1–2, 27"
pages: "1–2, 27"
lang: vi
permalink: /thtt/404/02-tu-mot-bai-toan-hinh-hoc-trong-sgk-toan-8/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong Sách giáo khoa Toán 8, tập một có đề cập đến bài toán *"Cho tứ giác $ABCD$ có $E, F, G, H$ theo thứ tự là trung điểm của các cạnh $AB, BC, CD, DA$. Tứ giác $EFGH$ là hình gì?"* (bài 48 trang 93). Bài viết này, xin giới thiệu cùng bạn đọc ứng dụng kết quả của bài toán trên vào giải một số bài toán khác.

**BÀI TOÁN MỞ ĐẦU.** *Chứng minh rằng bốn trung điểm của bốn cạnh của một tứ giác bất kì là đỉnh của một hình bình hành.*

### Bài toán 1

*Cho tứ giác $ABCD$. Lấy $M$ và $P$ trên cạnh $AB$ sao cho $AM = MP = PB$. Lấy $N$ và $Q$ trên cạnh $CD$ sao cho $DN = NQ = QC$. Gọi $E$ và $F$ lần lượt là trung điểm của $AD$ và $BC$. Chứng minh rằng $EF$ cắt $MN$ và cắt $PQ$ tại trung điểm của mỗi đường.*

**Lời giải.** *(Hình 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $I, K$ lần lượt là trung điểm của $PQ$ và $MN$. Trên $AB, CD$ lần lượt lấy các điểm $S, R$ sao cho $A$ là trung điểm của $SM$ và $D$ là trung điểm của $NR$. Theo *bài toán mở đầu* ta có tứ giác $MFNJ$ là hình bình hành, nên $MN$ và $FJ$ cắt nhau tại trung điểm của mỗi đường, mà $K$ là trung điểm của $MN$, suy ra $K \in FJ$. Hoàn toàn tương tự, các tứ giác $PFQK$ và $AKDJ$ là hình bình hành, suy ra $PQ, FK$ cắt nhau tại trung điểm của mỗi đường và $AD, KJ$ cũng cắt nhau tại trung điểm của mỗi đường, mà $I$ và $E$ lần lượt là trung điểm của $PQ$ và $AD$, suy ra $I \in FK$, $E \in KJ$. Vậy $I$ và $K$ đều thuộc $EF$ (đpcm). $\blacksquare$

### Bài toán 2

*Cho hình thang $ABCD$ ($AB \parallel CD, AB > CD$). $O$ là giao điểm của hai đường chéo, $EF$ là đường trung bình, $K$ là chân đường vuông góc kẻ từ $O$ đến đáy lớn $AB$. Sau đó hình thang bị xoá đi chỉ còn lại bốn điểm $E, F, O, K$. Hãy khôi phục lại hình thang.*

**Lời giải.** *(Hình 2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

*Phân tích.* Giả sử đã dựng được hình thang $ABCD$ thoả mãn điều kiện đề bài. Dễ thấy, trung điểm $S$ của $EF$ dựng được. Theo *bài toán mở đầu*, tứ giác $EJFI$ là hình bình hành nên $S$ là trung điểm của $IJ$.

Vậy bốn điểm $I, O, S, J$ thẳng hàng nên $J$ thoả mãn hai điều kiện: $J$ nằm trên đường thẳng $OS$ và nằm trên đường thẳng đi qua $K$ song song với $EF$. Điểm $I$ là đỉnh thứ tư của hình bình hành $EJFI$. Điểm $A$ là giao điểm của $KJ$ với đường thẳng đi qua $O$ và song song với $JF$. Điểm $C$ là giao điểm của $AO$ với đường thẳng đi qua $I$ và song song với $EF$. Điểm $D$ là giao điểm của $AE$ và $IC$. Điểm $B$ là giao điểm của $AK$ và $FC$. Từ đó suy ra *cách dựng*. $\blacksquare$

### Bài toán 3

*Cho ngũ giác $ABCDE$. Gọi $M, P, N, Q$ lần lượt là trung điểm của các cạnh $BC, AB, AE, ED$. Chứng minh rằng điều kiện cần và đủ để $MN \parallel DC$ là $MN$ đi qua trung điểm của $PQ$.*

**Lời giải.** *(Hình 3)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $I$ là trung điểm của $BD$. Theo *bài toán mở đầu* ta có tứ giác $PIQN$ là hình bình hành nên nếu gọi $J$ là trung điểm của $PQ$ thì $J$ là trung điểm của $IN$. Vậy ba điểm $I, J, N$ thẳng hàng.

- Nếu $MN$ đi qua trung điểm $J$ của $PQ$ thì $M$ thuộc đường thẳng $IJN$ mà $MI$ là đường trung bình của tam giác $BCD$, suy ra $MI \parallel CD \Rightarrow MN \parallel CD$.
- Nếu $MN \parallel CD$, do $MI \parallel CD$ nên $M \in IN$ mà $J \in IN$. Suy ra bốn điểm $M, I, J, N$ thẳng hàng hay $MN$ đi qua trung điểm $J$ của $PQ$.

Vậy $MN \parallel CD$ khi và chỉ khi $MN$ đi qua trung điểm của $PQ$ (đpcm). $\blacksquare$

### Bài toán 4

*Cho lục giác $ABCDEF$. Gọi $M, I, L, K, N, H$ lần lượt là trung điểm của các cạnh $AB, BC, CD, DE, EF, FA$. Chứng minh rằng hai tam giác $MNL$ và $HIK$ có cùng trọng tâm.*

**Lời giải.** *(Hình 4)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $J, S$ lần lượt là trung điểm của $MN$ và $IK$. Gọi $G$ là giao điểm của trung tuyến $LJ$ của tam giác $MNL$ với trung tuyến $HS$ của tam giác $HIK$. Giả sử $O$ là trung điểm của $BE$, theo *bài toán mở đầu* ta có các tứ giác $ILKO, MONH$ là hình bình hành. Từ đó, suy ra $S, J$ lần lượt là trung điểm của $LO, HO$. Suy ra $G$ là trọng tâm của tam giác $HLO$, do đó $\dfrac{LG}{LJ} = \dfrac{HG}{HS} = \dfrac{2}{3}$. Vậy điểm $G$ là trọng tâm chung của hai tam giác $MNL$ và $HIK$ (đpcm). $\blacksquare$

### Bài toán 5

*Cho tam giác $ABC$ có $BC = 8\text{ cm}$, đường cao $AH = 6\text{ cm}$. Vẽ phía ngoài tam giác dựng hai hình vuông $ABDE, ACFG$. Gọi $M$ là trung điểm đoạn nối tâm của hai hình vuông đó. Tính khoảng cách từ $M$ đến $BC$.*

**Lời giải.** *(Hình 5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $K$ là giao điểm của $AH$ với $EG$. Gọi $I$ và $J$ lần lượt là tâm của các hình vuông $ABDE$ và $ACFG$; $S$ là trung điểm của $BC$. Theo *bài toán mở đầu* ta có tứ giác $IKJS$ là hình bình hành nên $M$ là trung điểm của $KS$. Kẻ $MN$ vuông góc với $BC$ tại $N$. Suy ra $MN$ là đường trung bình của tam giác $KHS$, do đó

$$MN = \frac{KH}{2} = \frac{AH + AK}{2} = \frac{6 + AK}{2}.$$

Kẻ đường thẳng qua $G$ song song với $AE$ cắt $AK$ tại $R$. Khi đó $AK = \dfrac{AR}{2}$ và $\triangle AGR = \triangle CAB$ (g.c.g).

Suy ra $AR = CB = 8\text{ cm}$. Từ đó $AK = 4\text{ cm}$. Vậy $MN = \dfrac{6 + 4}{2} = 5\text{ (cm)}$. $\blacksquare$

---

### BÀI TẬP LUYỆN TẬP

Cuối cùng, mời các bạn luyện tập thông qua các bài toán sau:

1. Cho tứ giác $ABCD$ có diện tích $S$. Lần thứ nhất ta lấy $A_1, B_1, C_1, D_1$ lần lượt là trung điểm của các cạnh $AB, BC, CD, DA$, ta được hình bình hành $A_1B_1C_1D_1$. Lần thứ hai ta lấy $A_2, B_2, C_2, D_2$ lần lượt là trung điểm của $A_1B_1, B_1C_1, C_1D_1, D_1A_1$, ta được hình bình hành $A_2B_2C_2D_2$. Cứ như vậy cho đến lần thứ mười, ta được hình bình hành $A_{10}B_{10}C_{10}D_{10}$. Hỏi diện tích hình bình hành $A_{10}B_{10}C_{10}D_{10}$ bằng bao nhiêu lần $S$?
2. Hãy dựng hình bình hành $ABCD$, biết vị trí trung điểm của các cạnh $AB, BC, CD$ lần lượt là $E, F, G$.
3. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có hai đường chéo vuông góc với nhau tại $I$. Chứng minh rằng tám điểm gồm bốn trung điểm của bốn cạnh của tứ giác, bốn chân đường vuông góc kẻ từ $I$ xuống bốn cạnh của tứ giác cùng nằm trên một đường tròn.
4. *(Vòng tròn chín điểm)* Chứng minh rằng chín điểm gồm: ba trung điểm của ba cạnh một tam giác, ba chân đường cao kẻ từ ba đỉnh tam giác đến cạnh đối diện, ba trung điểm của ba đoạn thẳng nối trực tâm tam giác với mỗi đỉnh cùng nằm trên một đường tròn.
5. Cho tứ giác $ABCD$. Trên $AB$ lấy hai điểm $M$ và $N$ sao cho $AM = MN = NB$. Trên $BC$ lấy hai điểm $P$ và $Q$ sao cho $BP = PQ = QC$. Trên $CD$ lấy hai điểm $R$ và $S$ sao cho $CR = RS = SD$. Trên $DA$ lấy hai điểm $K$ và $I$ sao cho $DI = IK = KA$. $MS$ cắt $PK$ và $QI$ theo thứ tự tại $E$ và $F$. $NR$ cắt $PK$ và $QI$ theo thứ tự tại $H$ và $G$. Chứng minh rằng $PH = HE = EK$ và $QG = GF = FI$.
