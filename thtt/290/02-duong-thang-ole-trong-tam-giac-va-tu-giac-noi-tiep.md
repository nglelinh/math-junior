---
layout: thtt_article
title: "Đường thẳng Ơle trong tam giác và bài toán tương tự trong tứ giác nội tiếp"
slug: "02-duong-thang-ole-trong-tam-giac-va-tu-giac-noi-tiep"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 290
month: "08"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/290/02-duong-thang-ole-trong-tam-giac-va-tu-giac-noi-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/header-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Ta đã biết **định lí Ơle**: *Trong một tam giác, trực tâm $H$, trọng tâm $G$ và tâm đường tròn ngoại tiếp cùng nằm trên một đường thẳng ($G$ nằm giữa $O$ và $H$, $GH = 2GO$). Đường thẳng này gọi là đường thẳng Ơle.*

Ta thử xét xem đối với tứ giác nội tiếp thì có những điểm nào cùng nằm trên một đường thẳng đi qua tâm $O$ của đường tròn ngoại tiếp tứ giác.

### Bài toán 1

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Gọi $A', B', C', D'$ lần lượt là trọng tâm của các tam giác $BCD, CDA, DAB, ABC$. Chứng minh rằng tứ giác $A'B'C'D'$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/ole-hinh1.svg' | relative_url }}" alt="Hình 1 — Tứ giác nội tiếp ABCD và tứ giác trọng tâm A'B'C'D'">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Gọi $M$ là trung điểm $BC \Rightarrow \dfrac{MA'}{MD} = \dfrac{MD'}{MA} = \dfrac{1}{3} \Rightarrow A'D' \parallel AD,\; A'D' = \dfrac{1}{3}AD$.

Chứng minh tương tự $B'C' \parallel BC$, $C'D' \parallel CD$, $A'B' \parallel AB$ (Hình 1). Suy ra:

$$\widehat{B'C'D'} = \widehat{BCD}, \qquad \widehat{B'A'D'} = \widehat{BAD}.$$

Do đó $\widehat{B'C'D'} + \widehat{B'A'D'} = 180^\circ$. Suy ra tứ giác $A'B'C'D'$ nội tiếp đường tròn tâm $O_1$ (đpcm).

Như vậy tứ giác $A'B'C'D'$ đồng dạng với tứ giác $ABCD$ với tỉ số đồng dạng là $\dfrac{A'B'}{AB} = \dfrac{O_1A'}{OA} = \dfrac{1}{3}$, hơn nữa chúng có các cạnh tương ứng song song. Từ đó suy ra $\widehat{O_1A'D'} = \widehat{OAD}$ nên $O_1A' \parallel OA$.

### Bài toán 2

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Gọi $A_1, B_1, C_1, D_1$ lần lượt là trực tâm của các tam giác $BCD, CDA, DAB, ABC$. Chứng minh rằng tứ giác $A_1B_1C_1D_1$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/ole-hinh2.svg' | relative_url }}" alt="Hình 2 — Tứ giác nội tiếp ABCD và tứ giác trực tâm A1B1C1D1">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.**

*Cách 1:* Gọi $M$ là trung điểm $BC \Rightarrow OM \perp BC$. Khi chứng minh định lí Ơle, ta có $AD_1 = 2OM = DA_1$, $AD_1 \parallel OM \parallel DA_1 \Rightarrow AD \parallel A_1D_1,\; AD = A_1D_1$ (Hình 2).

Chứng minh tương tự $A_1B_1 \parallel AB$, $B_1C_1 \parallel BC$, $C_1D_1 \parallel CD$. Suy ra $\widehat{D_1A_1B_1} = \widehat{DAB}$, $\widehat{D_1C_1B_1} = \widehat{DCB}$. Do đó $\widehat{D_1A_1B_1} + \widehat{D_1C_1B_1} = 180^\circ$.

Vậy tứ giác $A_1B_1C_1D_1$ nội tiếp đường tròn tâm $O_2$ (đpcm). Từ đó suy ra $\widehat{O_2A_1D_1} = \widehat{OAD}$ nên $O_2A_1 \parallel OA$.

*Cách 2 (xác định vị trí tâm $O_2$):* Gọi $M, N, P, Q$ lần lượt là trung điểm của $BC, AD, CD, AB$. Vì $MPNQ$ là hình bình hành nên giao điểm $E$ của $MN$ và $PQ$ là trung điểm của mỗi đoạn thẳng này.

Gọi $F$ là điểm đối xứng của $O$ qua $E$, $A_1$ là điểm đối xứng của $A$ qua $F$. Ta chứng minh $A_1$ là trực tâm của $\triangle BCD$.

Ta có $NF \parallel OM$, mà $OM \perp BC \Rightarrow NF \perp BC$. Vì $NF$ là đường trung bình của $\triangle ADA_1$ nên $NF \parallel DA_1 \Rightarrow DA_1 \perp BC$ mà $DA_1 = 2NF = 2OM \Rightarrow A_1$ là trực tâm $\triangle BCD$.

Gọi $O_2$ là điểm đối xứng của $O$ qua $F$. Suy ra $AO_2A_1O$ là hình bình hành $\Rightarrow O_2A_1 = OA = R$. Chứng minh tương tự có $O_2B_1 = O_2C_1 = O_2D_1 = R$. Vậy $A_1, B_1, C_1, D_1$ cùng nằm trên đường tròn tâm $O_2$ bán kính $R$. (Khi $ABCD$ là hình chữ nhật thì kết luận vẫn đúng.)

Cũng từ chứng minh trên suy ra hai tứ giác $ABCD$ và $A_1B_1C_1D_1$ có các cạnh tương ứng song song và bằng nhau, đồng thời $O_2A_1 \parallel OA$ và $\dfrac{A_1B_1}{AB} = \dfrac{O_2A_1}{OA} = 1$.

### Bài toán 3

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Gọi $O_1$ và $O_2$ lần lượt là tâm các đường tròn đi qua 4 trọng tâm và đi qua 4 trực tâm của các tam giác $BCD, CDA, DAB, ABC$. Chứng minh rằng $O, O_1, O_2$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/ole-hinh3.svg' | relative_url }}" alt="Hình 3 — Đường thẳng Ơle của tứ giác nội tiếp đi qua O, E, O1, F, O2">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** Gọi $A', B', C', D'$ lần lượt là trọng tâm và $A_1, B_1, C_1, D_1$ lần lượt là trực tâm các tam giác $BCD, CDA, DAB, ABC$ (Hình 3).

Theo định lí Ơle trong tam giác $BCD$ thì $O, A', A_1$ thẳng hàng và $A'A_1 = 2OA'$ $(1)$.

Theo kết luận của bài toán 1 và bài toán 2 có: $\dfrac{OA'}{OA_1} = \dfrac{O_1A'}{O_2A_1} = \dfrac{1}{3}$. Mặt khác do $A'D' \parallel AD \parallel A_1D_1$ và $O_1A' \parallel OA \parallel O_2A_1$ nên $\widehat{OA'O_1} = \widehat{OA_1O_2}$, suy ra hai tam giác $OA'O_1$ và $OA_1O_2$ đồng dạng $(2)$. Từ $(1)$ và $(2)$ rút ra $O, O_1, O_2$ thẳng hàng (đpcm).

### Bài toán 4

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $OA = R$. Gọi $A_2, B_2, C_2, D_2$ lần lượt là tâm đường tròn Ơle của mỗi tam giác $BCD, CDA, DAB, ABC$. Chứng minh rằng tứ giác $A_2B_2C_2D_2$ nội tiếp.*

**Chứng minh.** Tâm $A_2$ của đường tròn Ơle của $\triangle BCD$ là trung điểm của $OA_1$. Gọi $F$ là trung điểm của $OO_2$ (Hình 2). Vì $FA_2$ là đường trung bình của $\triangle OA_1O_2$ nên $FA_2 = \dfrac{1}{2}A_1O_2 = \dfrac{R}{2}$. Tương tự $FB_2 = FC_2 = FD_2 = \dfrac{R}{2}$. Vậy tứ giác $A_2B_2C_2D_2$ nội tiếp đường tròn tâm $F$ (đpcm).

---

**Tóm lại**, cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$ ta có các điểm $O, E, O_1, F, O_2$ thẳng hàng (Hình 3), trong đó:
- $E$ là giao điểm hai đoạn thẳng nối trung điểm hai cạnh đối diện của tứ giác $ABCD$.
- $O_1$ là tâm của đường tròn đi qua 4 trọng tâm của các tam giác $BCD, CDA, DAB, ABC$.
- $O_2$ là tâm của đường tròn đi qua 4 trực tâm của các tam giác kể trên.
- $F$ là tâm của đường tròn đi qua 4 tâm đường tròn Ơle của các tam giác kể trên.

Đường thẳng đi qua các điểm $O, E, O_1, F, O_2$ có thể gọi là **đường thẳng Ơle của tứ giác nội tiếp $ABCD$** với vị trí các điểm theo thứ tự $O, E, O_1, F, O_2$ và $OO_2 = 2OF = 3OO_1 = 4OE$. Khi $ABCD$ là hình chữ nhật thì 5 điểm trên trùng với tâm của hình chữ nhật đó.
