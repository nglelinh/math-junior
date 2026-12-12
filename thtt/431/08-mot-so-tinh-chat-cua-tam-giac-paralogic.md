---
layout: thtt_article
title: "Một số tính chất của tam giác Paralogic"
slug: "08-mot-so-tinh-chat-cua-tam-giac-paralogic"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Văn Linh (SV K50 TCNH ĐH Ngoại Thương Hà Nội)"
issue: 431
month: "05"
year: 2013
magazine_pages: "11–14"
pages: "11–14"
lang: vi
permalink: /thtt/431/08-mot-so-tinh-chat-cua-tam-giac-paralogic/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

### 1. Mở đầu

Cho tam giác $ABC$ và một đường thẳng $d$ bất kì cắt các đường thẳng $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Ba đường thẳng lần lượt qua $A_1, B_1, C_1$ và vuông góc với $BC, CA, AB$ cắt nhau tạo thành tam giác $A_2B_2C_2$. Khi đó $A_2B_2C_2$ được gọi là **tam giác paralogic** của tam giác $ABC$ ứng với đường thẳng $d$. Dễ thấy $ABC$ cũng là tam giác paralogic của $A_2B_2C_2$.

Trong bài viết này, ta kí hiệu $(XYZ)$ là đường tròn ngoại tiếp tam giác $XYZ$ và hạn chế sử dụng góc định hướng; các cấu hình khác được chứng minh tương tự.

### 2. Một số tính chất

**Tính chất 1.** *Hai tam giác $ABC$ và $A_2B_2C_2$ đồng dạng với nhau.*
*(Bạn đọc tự chứng minh.)*

**Tính chất 2.** *Hai đường tròn ngoại tiếp $(ABC)$ và $(A_2B_2C_2)$ cắt nhau tại hai điểm: một điểm là điểm Miquel của tứ giác toàn phần $ABCA_1B_1C_1$, và điểm còn lại là giao điểm chung của ba đường thẳng $AA_2, BB_2, CC_2$.*

**Chứng minh.** *(Hình 1)* Gọi $K$ là điểm Miquel của tứ giác toàn phần $ABCA_1B_1C_1$. Ta có $K \in (A_1BC_1)$, mà $BB_2$ là đường kính của $(A_1BC_1)$ nên $K \in (A_1B_2C_1)$. Tương tự $K \in (A_2B_1C_1)$, suy ra $K$ là điểm Miquel của tứ giác toàn phần $A_1B_1C_1A_2B_2C_2$, do đó $K \in (A_2B_2C_2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tính chất 2 của tam giác Paralogic">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $J = AA_2 \cap CC_2$. Ta có

$$\widehat{BAJ} = \widehat{C_1AA_2} = \widehat{C_1B_1A_2} = \widehat{A_1B_1C_2} = \widehat{A_1CC_2} = \widehat{BCJ} \implies J \in (ABC).$$

Tương tự, ba đường thẳng $AA_2, BB_2, CC_2$ đồng quy tại $J$. Theo Tính chất 1 thì $\widehat{BJA} = \widehat{BCA} = \widehat{B_2C_2A_2}$, nên $J \in (A_2B_2C_2)$. $\blacksquare$

**Tính chất 3.** *Hai đường tròn $(ABC)$ và $(A_2B_2C_2)$ trực giao với nhau.*

**Chứng minh.** Gọi $O$ và $O_2$ lần lượt là tâm các đường tròn $(ABC)$ và $(A_2B_2C_2)$. Ta có

$$\widehat{OJO_2} = \widehat{OJA} + \widehat{A_2JO_2} = (90^\circ - \widehat{ACJ}) + (90^\circ - \widehat{A_2C_2J}) = 180^\circ - (\widehat{ACJ} + \widehat{A_2C_2J}) = 180^\circ - 90^\circ = 90^\circ.$$

Vậy $(ABC)$ và $(A_2B_2C_2)$ trực giao. $\blacksquare$

**Tính chất 4 (Định lí Sondat).** *Đường thẳng $d$ đi qua trung điểm của đoạn nối trực tâm $H$ và $H_2$ của hai tam giác $ABC$ và $A_2B_2C_2$.*

**Chứng minh — Cách 1 (Jean-Louis Ayme).** *(Hình 2)* Gọi $J = AA_2 \cap CC_2$, $M$ và $N$ lần lượt là hình chiếu của $J$ trên $BC$ và $AB$. Ta có $\widehat{BMN} = \widehat{BJN} = \widehat{BB_2C_1} = \widehat{BA_1C_1}$, nên $MN \parallel d$; tức là đường thẳng Simson và đường thẳng Steiner của $J$ đối với $\triangle ABC$ đều song song với $d$. Tương tự, đường thẳng Steiner của $J$ đối với $\triangle A_2B_2C_2$ cũng song song với $d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Định lí Sondat (Cách 1)">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $P, Q$ lần lượt là điểm đối xứng của $J$ qua $AB$ và $A_2B_2$. Dễ thấy $C_1$ là trung điểm của $PQ$. Vì $d$ là đường trung bình của hình thang $PHH_2Q$ nên $d$ chia đôi đoạn $HH_2$.

**Chứng minh — Cách 2.** Ta sử dụng bổ đề sau:

**Bổ đề 1.** *Cho tứ giác toàn phần $ABCDEF$. Khi đó điểm Miquel và tâm các đường tròn ngoại tiếp bốn tam giác $AEF, CDE, ABC, BDE$ cùng nằm trên một đường tròn (đường tròn Miquel của tứ giác toàn phần).*

*Chứng minh Bổ đề 1.* *(Hình 3)* Gọi $O_1, O_2, O_3, O_4$ là tâm ngoại tiếp các tam giác $AEF, CDE, ABC, BDE$, và $P_1, P_2, P_3$ là chân đường vuông góc từ điểm Miquel $M$ xuống $O_2O_4, O_2O_3, O_3O_4$. Do $P_1, P_2, P_3$ là trung điểm của $MD, MC, MB$ nên chúng thẳng hàng. Theo định lí đảo về đường thẳng Simson, bốn điểm $M, O_2, O_3, O_4$ đồng viên. Tương tự suy ra cả năm điểm đồng viên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bổ đề 1: Đường tròn Miquel">
  <figcaption>Hình 3</figcaption>
</figure>

*Trở lại bài toán.* *(Hình 4)* Gọi $X, Y, Z, L$ lần lượt là trung điểm của $AA_2, BB_2, CC_2, HH_2$, và $M, N$ là trung điểm của $HA_2, HB_2$. Ta có $\triangle A_2H_2B_2 \sim \triangle AHB$. Vì $\triangle MLN$ là ảnh của $\triangle A_2H_2B_2$ qua phép vị tự tâm $H$, tỉ số $\dfrac{1}{2}$ nên $\triangle MLN \sim \triangle A_2H_2B_2$.

Lại có $\widehat{XML} = (AH, A_2H_2) = 90^\circ = (BH, B_2H_2) = \widehat{LNY}$ và $\dfrac{XM}{LM} = \dfrac{AH}{A_2H_2} = \dfrac{BH}{B_2H_2} = \dfrac{YN}{LN}$, nên $\triangle XML \sim \triangle YNL$, suy ra $\triangle A_2H_2B_2 \sim \triangle MLN \sim \triangle XLY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-4.svg' | relative_url }}" alt="Hình 4 — Định lí Sondat (Cách 2)">
  <figcaption>Hình 4</figcaption>
</figure>

Chứng minh tương tự được $\triangle YLZ \sim \triangle B_2H_2C_2$, $\triangle ZLX \sim \triangle C_2H_2A_2$, từ đó $L$ là trực tâm của $\triangle XYZ$. Gọi $K$ là điểm Miquel của tứ giác toàn phần $ABCA_1B_1C_1$. Theo Bổ đề 1, $X, Y, Z, K$ cùng thuộc một đường tròn. Do $A_1, B_1, C_1$ là các điểm đối xứng của $K$ qua $YZ, ZX, XY$ nên $d$ là đường thẳng Steiner của $K$ ứng với $\triangle XYZ$. Suy ra $d$ đi qua trực tâm $L$ của $\triangle XYZ$, tức trung điểm $HH_2$. $\blacksquare$

**Định lí Collings (Điểm Anti-Steiner).** *Cho tam giác $ABC$ và đường thẳng $d$ đi qua trực tâm $H$. Gọi $d_a, d_b, d_c$ lần lượt là ảnh đối xứng của $d$ qua $BC, CA, AB$. Khi đó $d_a, d_b, d_c$ đồng quy tại một điểm nằm trên $(ABC)$ (gọi là điểm Anti-Steiner của $d$) và $d$ chính là đường thẳng Steiner của điểm đó.*

**Chứng minh.** *(Hình 5)* Gọi $H_A, H_B, H_C$ là các điểm đối xứng của $H$ qua $BC, CA, AB$; chúng cùng thuộc $(O) = (ABC)$ và $H_A \in d_a$, $H_B \in d_b$, $H_C \in d_c$. Dùng góc định hướng:

$$(d_a, d_b) \equiv (d_a, BC) + (BC, CA) + (CA, d_b) \equiv (BC, d) + (BC, CA) + (d, CA) \equiv 2(BC, CA) \equiv (CH_A, CH_B) \pmod{\pi}.$$

Gọi $G = d_a \cap d_b$ thì $G \in (O)$. Tương tự $d_a, d_b, d_c$ đồng quy tại $G$, và dễ thấy $d$ là đường thẳng Steiner của $G$. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-5.svg' | relative_url }}" alt="Hình 5 — Định lí Collings và điểm Anti-Steiner">
  <figcaption>Hình 5</figcaption>
</figure>

**Tính chất 5.** *Nếu đường thẳng $d$ đi qua trực tâm $H$ của tam giác $ABC$ thì $(ABC)$ và $(A_2B_2C_2)$ cắt nhau tại điểm Anti-Steiner của $d$ ứng với tam giác $ABC$.*

**Chứng minh.** Gọi $J = AA_2 \cap CC_2$. Theo Cách 1 của Tính chất 4, đường thẳng Steiner của $J$ ứng với $\triangle ABC$ song song với $d$. Do $d$ đi qua $H$ nên đường thẳng Steiner này trùng với $d$, tức $J$ là điểm Anti-Steiner của $d$. $\blacksquare$

**Tính chất 6.** *Cho $\triangle ABC$ nội tiếp $(O)$, trực tâm $H$. Đường thẳng $d$ qua $H$ cắt $(O)$ tại $U, W$; gọi $F$ là điểm Anti-Steiner của $d$. Gọi $d_1, d_2$ lần lượt là trung trực của $FU, FW$. Khi đó ba đường tròn ngoại tiếp các tam giác paralogic của $\triangle ABC$ ứng với $d, d_1, d_2$ tiếp xúc nhau tại $F$.*

**Chứng minh.** *(Hình 6)* Gọi $A_2B_2C_2, X_1Y_1Z_1$ là tam giác paralogic của $\triangle ABC$ ứng với $d$ và $d_1$. Theo Tính chất 5, $(A_2B_2C_2)$ đi qua $F$. Giả sử $d_1$ cắt $BC, CA, AB$ tại $X, Y, Z$. Các điểm đối xứng của $F$ qua $YZ, AB, AC$ đều nằm trên $d$ nên theo định lí Simson đảo, $F \in (AYZ)$, nghĩa là $F$ là điểm Miquel của tứ giác toàn phần $ABCXYZ$. Theo Tính chất 2, $F \in (X_1Y_1Z_1)$. Theo Tính chất 3, $OF$ là tiếp tuyến chung của $(A_2B_2C_2)$ và $(X_1Y_1Z_1)$. Chứng minh tương tự cho $d_2$. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tính chất 6">
  <figcaption>Hình 6</figcaption>
</figure>

**Tính chất 7.** *Cho $\triangle ABC$ nội tiếp $(O)$ với trực tâm $H$. Hai đường thẳng $d_1, d_2$ vuông góc nhau và cùng qua $H$. Gọi $A_1B_1C_1$ và $A_2B_2C_2$ lần lượt là tam giác paralogic của $\triangle ABC$ ứng với $d_1$ và $d_2$. Khi đó hai đường tròn $(A_1B_1C_1)$ và $(A_2B_2C_2)$ tiếp xúc nhau tại một điểm nằm trên $(O)$.*

**Chứng minh.** Ta dùng bổ đề sau:

**Bổ đề 2.** *Cho $\triangle ABC$ nội tiếp $(O)$, trực tâm $H$. Hai đường thẳng $d_1 \perp d_2$ đi qua $H$, lần lượt cắt $BC, CA, AB$ tại $X_1, Y_1, Z_1$ và $X_2, Y_2, Z_2$. Khi đó hai tứ giác toàn phần $ABCX_1Y_1Z_1$ và $ABCX_2Y_2Z_2$ có chung điểm Miquel.*

*Chứng minh Bổ đề 2.* *(Hình 7)* Gọi $H_a, H_b$ là ảnh đối xứng của $H$ qua $BC, CA$. Khi đó $X_1H_a, Y_1H_b$ cắt nhau tại điểm Anti-Steiner $K$ ứng với $d_1$. Theo tính chất đối xứng, $H_a \in (X_1HX_2)$ và $H_b \in (Y_1HY_2)$. Vì $H_a, H, H_b$ lần lượt nằm trên các cạnh của $\triangle X_1KY_1$ nên ba đường tròn $(HX_1H_a), (H_aKH_b), (H_bY_1H)$ đồng quy tại điểm Miquel $M$ của $\triangle X_1KY_1$ ứng với $(H_a, H, H_b)$. Do $(X_1HX_2)$ và $(Y_1HY_2)$ cắt nhau tại $M$ nên $M$ là điểm Miquel của tứ giác toàn phần $X_1Y_1CX_2HY_2$, suy ra $M \in (X_1CY_1)$. Vậy $(X_1CY_1)$ và $(ABC)$ cắt nhau tại $M$, tức $M$ là điểm Miquel của $ABCX_1Y_1Z_1$, và tương tự của $ABCX_2Y_2Z_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-7.svg' | relative_url }}" alt="Hình 7 — Bổ đề 2">
  <figcaption>Hình 7</figcaption>
</figure>

*Trở lại Tính chất 7.* *(Hình 8)* Gọi $T$ là điểm Miquel của tứ giác toàn phần $ABCX_1Y_1Z_1$. Theo Tính chất 2, $T \in (A_1B_1C_1)$. Theo Bổ đề 2, $T$ cũng là điểm Miquel của $ABCX_2Y_2Z_2$, nên $T \in (A_2B_2C_2)$. Theo Tính chất 3, $TO$ là tiếp tuyến chung của $(A_1B_1C_1)$ và $(A_2B_2C_2)$, suy ra hai đường tròn này tiếp xúc nhau tại $T \in (O)$. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-08-hinh-8.svg' | relative_url }}" alt="Hình 8 — Tính chất 7">
  <figcaption>Hình 8</figcaption>
</figure>

*Nhận xét:* Bổ đề 2 là bước then chốt để chứng minh **định lí Droz-Farny**: trung điểm các đoạn $X_1X_2, Y_1Y_2, Z_1Z_2$ thẳng hàng. Hơn nữa, nếu $H_1, H_2$ là trực tâm của $\triangle A_1B_1C_1$ và $\triangle A_2B_2C_2$ thì từ Tính chất 4 suy ra $H_1 \in d_1$, $H_2 \in d_2$, đồng thời trung điểm của $HH_1$ và $HH_2$ cũng nằm trên đường thẳng Droz-Farny ứng với $d_1, d_2$ (nhường lại cho bạn đọc chứng minh).
