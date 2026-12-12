---
layout: thtt_article
title: "Một cách chứng minh các đường thẳng đồng quy"
slug: "07-mot-cach-chung-minh-cac-duong-thang-dong-quy"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Linh (HS lớp 11A2 Toán, khối THPT chuyên, ĐHKHTN, ĐHQG Hà Nội)"
issue: 395
month: "05"
year: 2010
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/395/07-mot-cach-chung-minh-cac-duong-thang-dong-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Để chứng minh các đường thẳng đồng quy, có một cách là lấy một đường đại diện trong số các đường thẳng đó rồi chứng minh nó đi qua một điểm đặc biệt. Từ đó theo tính hình học chất tương tự, các đường còn lại cũng đi qua điểm đó. Ý tưởng trên có vẻ rất đơn giản nhưng đem đến sự ngắn gọn, đẹp mắt cho lời giải. Chúng ta hãy cùng tìm hiểu phương pháp thú vị này qua một số thí dụ sau:

### Thí dụ 1

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với ba đường cao $AA_1, BB_1, CC_1$. Gọi $A_2, B_2, C_2$ thứ tự là điểm đối xứng của $A_1, B_1, C_1$ qua trung điểm $BC, CA, AB$. Các đường tròn $(AB_2C_2), (BA_2C_2), (CA_2B_2)$ thứ tự cắt đường tròn $(O)$ lần thứ hai tại $A_3, B_3, C_3$. Chứng minh rằng ba đường thẳng $A_1A_3, B_1B_3, C_1C_3$ đồng quy.* *(Vietnam TST 2009)*

**Lời giải.** Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $AB_2C_2$; $M$ là trung điểm $BC$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh A1A3, B1B3, C1C3 đồng quy tại trọng tâm G">
  <figcaption>Hình 1</figcaption>
</figure>

Do $BB_1$ và $CC_1$ là hai đường cao của tam giác $ABC$ nên $\overline{AB_1}\cdot\overline{AC} = \overline{AC_1}\cdot\overline{AB}$.
$$\Rightarrow \overline{CB_2}\cdot\overline{CA} = \overline{BC_2}\cdot\overline{BA} \Rightarrow \mathscr{P}_B/(I) = \mathscr{P}_C/(I) \Rightarrow IB = IC \Rightarrow IO \perp BC.$$

Mặt khác $IO \perp AA_3$ nên $AA_3 \parallel BC \Rightarrow AA_3 = 2A_1M$. Gọi $G$ là giao điểm của $AM$ và $A_1A_3$. Theo định lí Thales ta có $\dfrac{AG}{GM} = \dfrac{AA_3}{A_1M} = 2$. Suy ra $G$ là trọng tâm tam giác $ABC$. Tương tự $B_1B_3, C_1C_3$ cũng đi qua $G$. Suy ra đpcm. $\blacksquare$

### Thí dụ 2

*Cho tam giác $ABC$ với trọng tâm $G$ và $D$ là điểm bất kì trong tam giác. $AD, BD, CD$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ lần lượt là điểm đối xứng với $D$ qua trung điểm $B_1C_1, C_1A_1, A_1B_1$. Chứng minh rằng $AA_2, BB_2, CC_2$ đồng quy tại một điểm thuộc đường thẳng $GD$.* *(Bài T8/THCS, THTT số 384, tháng 6/2009)*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh AA2, BB2, CC2 đồng quy trên GD">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $D'$ là điểm đối xứng với $D$ qua trung điểm $M$ của $AB$ và $D'A \cap B_1C_2 = \{F\}$; $D'B \cap C_2A_1 = \{E\}$. Suy ra tứ giác $D'FC_2E$ là hình bình hành. Gọi $\{C'\} = D'C_2 \cap AB_1$.

Áp dụng định lí Menelaus cho tam giác $D'FC_2$ với đường thẳng $(A, B_1, C')$ ta có
$$\frac{\overline{C'C_2}}{\overline{C'D'}} = \frac{\overline{AF}}{\overline{AD'}}\cdot\frac{\overline{B_1C_2}}{\overline{B_1F}}.$$

Gọi $\{C''\} = BA_1 \cap D'C_2$. Tương tự cũng có
$$\frac{\overline{C''C_2}}{\overline{C''D'}} = \frac{\overline{BE}}{\overline{BD'}}\cdot\frac{\overline{A_1C_2}}{\overline{A_1E}} = \frac{\overline{B_1C_2}}{\overline{B_1F}}\cdot\frac{\overline{AF}}{\overline{AD'}} = \frac{\overline{C'C_2}}{\overline{C'D'}}.$$

Do đó $C'' \equiv C' \equiv C \Rightarrow D', C_2, C$ thẳng hàng.

Do $\dfrac{\overline{GM}}{\overline{GC}} = -\dfrac{1}{2}$ nên $G$ là trọng tâm tam giác $D'DC$. Gọi $\{I\} = DG \cap C_2C$ suy ra $\dfrac{\overline{IG}}{\overline{ID}} = \dfrac{1}{3}$.

Tương tự các đường thẳng $AA_2, BB_2$ cũng đi qua $I$. Ta có đpcm. $\blacksquare$

### Thí dụ 3

*Cho tam giác $ABC$ nội tiếp đường tròn $(O, R)$. Đường tròn $(O_a, r_a)$ tiếp xúc với tia $AB, AC$ và tiếp xúc trong với $(O)$ tại $A'$. Các điểm $B', C'$ được định nghĩa một cách tương tự. Chứng minh rằng ba đường thẳng $AA', BB', CC'$ đồng quy.*

**Lời giải.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường tròn mixtilinear (Oa) và đồng quy AA', BB', CC'">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $(I, r)$ là đường tròn nội tiếp tam giác $ABC$ và $\{K\} = AA' \cap OI$. Kẻ $IJ \perp AC$; $O_aH \perp AC$.

Áp dụng định lí Menelaus cho tam giác $OIO_a$ với đường thẳng $(A, K, A')$ ta có
$$\frac{\overline{KI}}{\overline{KO}}\cdot\frac{\overline{A'O}}{\overline{A'O_a}}\cdot\frac{\overline{AO_a}}{\overline{AI}} = 1 \Rightarrow \frac{\overline{KI}}{\overline{KO}} = \frac{r_a}{R}\cdot\frac{IJ}{O_aH} = \frac{r}{R} \quad (*)$$

Vậy đường $AA'$ đi qua điểm $K$ trên đường thẳng $IO$ thỏa mãn hệ thức $(*)$. Tương tự các đường thẳng $BB', CC'$ cũng đi qua điểm $K$. Ta có đpcm. $\blacksquare$

*Nhận xét.* Với phương pháp tương tự, ta chứng minh được bài toán tổng quát sau: *Cho tam giác $ABC$. Đường tròn $(O_1)$ tiếp xúc với hai tia $AB, AC$. Các đường tròn $(O_2), (O_3)$ được định nghĩa tương tự. Gọi $(O_4)$ là đường tròn tiếp xúc ngoài (hoặc trong) với $(O_1), (O_2), (O_3)$ lần lượt tại $A', B', C'$. Chứng minh rằng các đường thẳng $AA', BB', CC'$ đồng quy.*

### Thí dụ 4

*Cho tam giác $ABC$ nội tiếp $(O)$. Các tiếp tuyến tại $A, B, C$ của $(O)$ giao nhau tạo thành tam giác $A'B'C'$. Gọi $X, Y, Z$ lần lượt là các điểm chia đoạn $OA', OB', OC'$ theo tỉ số $\dfrac{\overline{OX}}{\overline{OA'}} = \dfrac{\overline{OY}}{\overline{OB'}} = \dfrac{\overline{OZ}}{\overline{OC'}} = t$. Chứng minh rằng các đường thẳng $AX, BY, CZ$ đồng quy.*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/07-hinh-4.svg' | relative_url }}" alt="Hình 4 — Liên hợp đẳng giác và đồng quy AX, BY, CZ">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $H$ là trực tâm tam giác $ABC$ và $M$ là trung điểm $BC$. Giả sử đường đẳng giác của $AX$ trong góc $BAC$ cắt $OA'$ tại $X'$ và $\{L\} = AX' \cap OH$.

Do $H$ và $O$ là hai điểm liên hợp đẳng giác trong tam giác $ABC$ nên $\widehat{OAX'} = \widehat{HAX} = \widehat{AXO}$ *(chính xác: $\widehat{OAX'} = \widehat{HAX}$, và do $AX, AX'$ đẳng giác nên $\widehat{OAX} = \widehat{HAX'}$, mặt khác $OA' \parallel AH$ nên $\widehat{OX'A} = \widehat{HAX'} = \widehat{XAO}$)*, suy ra $\triangle AOX' \sim \triangle XOA$ (g.g) $\Rightarrow \overline{OM}\cdot\overline{OA'} = OA^2 = \overline{OX}\cdot\overline{OX'}$.

Suy ra $\dfrac{\overline{OX'}}{\overline{OM}} = \dfrac{\overline{OA'}}{\overline{OX}} = \dfrac{1}{t}$. Từ đó ta có
$$\frac{\overline{OL}}{\overline{LH}} = \frac{\overline{OX'}}{\overline{AH}} = \frac{\overline{OX'}}{2OM} = \frac{1}{2t}.$$

Vậy $AX$ đi qua điểm liên hợp đẳng giác $L'$ của $L$ trong tam giác $ABC$. Tương tự các đường thẳng $BY, CZ$ cũng đi qua $L'$. Suy ra đpcm. $\blacksquare$

*Nhận xét.* Khi $t = \dfrac{1}{2}$, tức là $X, Y, Z$ lần lượt là tâm đường tròn ngoại tiếp tam giác $OBC, OCA, OAB$ thì các đường thẳng $AX, BY, CZ$ đồng quy tại điểm liên hợp đẳng giác của tâm đường tròn Euler trong tam giác $ABC$ (*điểm Kosnita*).

### Bài tập

1. Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Gọi $A_1, B_1, C_1$ thứ tự là tiếp điểm của $(I)$ với $BC, CA, AB$; $A_2, B_2, C_2$ thứ tự là điểm chính giữa cung $\overset{\frown}{BC}, \overset{\frown}{CA}, \overset{\frown}{AB}$ (các cung thứ tự không chứa đỉnh $A, B, C$). Chứng minh $A_1A_2, B_1B_2, C_1C_2$ đồng quy tại một điểm nằm trên $OI$.

2. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $A', B', C', D'$ theo thứ tự là trung điểm $AB, BC, CD, DA$. Chứng minh các đường thẳng qua $A', B', C', D'$ và vuông góc với cạnh đối diện đồng quy tại một điểm nằm trên đường nối tâm $O$ với trọng tâm tứ giác $ABCD$.

3. Cho tam giác $ABC$ và $P$ là một điểm bất kì nằm trong tam giác. Các đường $AP, BP, CP$ theo thứ tự cắt các cạnh $BC, CA, AB$ tại $A_1, B_1, C_1$; $A_2, B_2, C_2$ thứ tự là trung điểm $BC, CA, AB$; $A_3, B_3, C_3$ thứ tự là trung điểm $B_1C_1, C_1A_1, A_1B_1$. Chứng minh $A_2A_3, B_2B_3, C_2C_3$ đồng quy tại một điểm nằm trên đường thẳng $PG$ với $G$ là trọng tâm tam giác $ABC$.

4. Cho tam giác $ABC$. Về phía ngoài tam giác dựng các tam giác đều $A_1BC, AB_1C, ABC_1$.
   - a) Chứng minh rằng $AA_1, BB_1, CC_1$ đồng quy tại điểm Torricelli của tam giác $ABC$, ta kí hiệu là điểm $T$.
   - b) Gọi $d_a, d_b, d_c$ thứ tự là đường thẳng đối xứng với $TA, TB, TC$ qua $BC, CA, AB$. Chứng minh $d_a, d_b, d_c$ đồng quy tại điểm liên hợp đẳng giác của $T$ trong tam giác $ABC$ (kí hiệu là $T'$).
   - c) Gọi $A_2, B_2, C_2$ lần lượt là điểm đối xứng của $T$ qua $BC, CA, AB$. Chứng minh $AA_2, BB_2, CC_2$ đồng quy tại điểm $R$ nằm trên đường thẳng $TT'$.
   - d) Gọi $O, O_a, O_b, O_c$ thứ tự là tâm đường tròn ngoại tiếp các tam giác $ABC, A_1BC, AB_1C, ABC_1$; $A_3, B_3, C_3$ thứ tự là giao điểm của $AA_1$ với $BC$, $BB_1$ với $CA$, $CC_1$ với $AB$. Chứng minh $O_aA_3, O_bB_3, O_cC_3$ đồng quy tại điểm $S$ nằm trên đường thẳng $OT'$.

5. Cho tam giác $ABC$ với trực tâm $H$, tâm đường tròn ngoại tiếp $O$, còn $A', B', C'$ thứ tự là trung điểm các cạnh $BC, CA, AB$.
   - a) Gọi $d_a, d_b, d_c$ thứ tự là đường thẳng đối xứng của $OH$ qua $B'C', C'A', A'B'$. Chứng minh $d_a, d_b, d_c$ đồng quy tại điểm $X$ nằm trên đường tròn Euler của tam giác $ABC$.
   - b) Chứng minh các đường tròn Euler của các tam giác $AHO, BHO, CHO$ đồng quy tại điểm $X$.
