---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 81 & Bài toán 83"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-81"
section: "Du lịch thế giới qua các bài toán hay"
author: "Khánh Hữu (Hà Nội)"
issue: 552
month: 6
year: 2023
magazine_pages: "46, 19"
pages: "46, 19"
lang: vi
permalink: /thtt/552/12-du-lich-the-gioi-qua-cac-bai-toan-hay-81/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

**BÀI TOÁN 81** *(Tạp chí KOMAL, Hungary, 323, 2003).* *Gọi $I$ là điểm đẳng giác trong tam giác $ABC$ (tức là $I$ nằm trong tam giác $ABC$ thỏa mãn $\widehat{AIB} = \widehat{BIC} = \widehat{CIA} = 120^\circ$). Chứng minh rằng các đường thẳng Euler của các tam giác $ABI, BCI, CAI$ đồng quy.*

## Lời giải

### Cách 1
Ta sẽ chứng minh ba đường thẳng Euler nói trong đề bài đi qua trọng tâm của $\triangle ABC$. Do tính đối xứng, ta chỉ cần chứng minh cho đường thẳng Euler của $\triangle BCI$ là đủ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-12-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 81">
  <figcaption>Hình vẽ Cách 1</figcaption>
</figure>

Vẽ ra phía ngoài $\triangle ABC$ một tam giác đều $BCA'$ và gọi $O_1$ là tâm đường tròn ngoại tiếp tam giác đều đó. Vì $\widehat{BIC} + \widehat{BA'C} = 180^\circ$ nên tứ giác $IBA'C$ nội tiếp. Do $A'B = A'C$ nên $IA'$ là đường phân giác của góc $\widehat{BIC}$. Phân giác này cũng chính là đường thẳng $AI$.

Gọi $F$ là trung điểm của $BC$, $G$ là trọng tâm $\triangle ABC$, $G_1$ là trọng tâm $\triangle BCI$. Vì
$$\frac{FG}{FA} = \frac{FG_1}{FI} = \frac{FO_1}{FA'} = \frac{1}{3}$$
nên các điểm $G, G_1, O_1$ thẳng hàng. Nói cách khác đường thẳng Euler $O_1G_1$ của $\triangle BCI$ đi qua trọng tâm $G$ của $\triangle ABC$.

### Cách 2
Gọi $O_1, H_1$; $O_2, H_2$; $O_3, H_3$ lần lượt là tâm đường tròn ngoại tiếp và trực tâm của các tam giác $BCI, CAI, ABI$ tương ứng.

Dễ thấy $\widehat{BO_1C} = \widehat{CO_2A} = \widehat{AO_3B} = 120^\circ$. Vì $BO_1 = IO_1 = CO_1$ nên hai đường thẳng $O_1O_2$ và $O_1O_3$ lần lượt là phân giác của các góc $\widehat{BO_1I}$ và $\widehat{CO_1I}$, suy ra:
$$\widehat{O_3O_1O_2} = \frac{1}{2}\widehat{BO_1C} = \frac{1}{2} \cdot 120^\circ = 60^\circ.$$
Tương tự: $\widehat{O_3O_2O_1} = \widehat{O_1O_3O_2} = 60^\circ \implies \triangle O_1O_2O_3$ đều. Ta sẽ chứng minh ba đường thẳng Euler của các tam giác $BCI, CAI, ABI$ đều đi qua tâm của tam giác đều $O_1O_2O_3$. Cũng do tính đối xứng, ta chỉ cần chứng minh đường thẳng Euler của tam giác $BCI$ đi qua tâm của $\triangle O_1O_2O_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-12-2.svg' | relative_url }}" alt="Hình vẽ tam giác đều O1O2O3 Cách 2 Bài toán 81">
  <figcaption>Tam giác đều $O_1O_2O_3$ (Cách 2)</figcaption>
</figure>

Gọi $U, P$ lần lượt là giao điểm của $BI, O_1O_2$ với $CH_1$; $V, Q$ lần lượt là giao điểm của $CI, O_1O_3$ với $BH_1$. Do $H_1$ là trực tâm $\triangle BCI$ nên $BI \perp CH_1$, $CI \perp BH_1$. Do đó tứ giác $H_1UIV$ là tứ giác nội tiếp, mặt khác $\widehat{UIV} = 120^\circ$ nên $\widehat{BH_1C} = 60^\circ$ và tứ giác $H_1BO_1C$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-12-3.svg' | relative_url }}" alt="Hình vẽ tứ giác nội tiếp H1BO1C Cách 2 Bài toán 81">
  <figcaption>Đường thẳng Euler $O_1H_1$ là phân giác góc $\widehat{O_2O_1O_3}$</figcaption>
</figure>

Từ $BO_1 = CO_1$ suy ra: $\widehat{BH_1O_1} = \widehat{CH_1O_1} = 30^\circ \ (1)$.

Do $O_1O_2 \parallel BH_1$, $O_1O_3 \parallel CH_1$ nên tứ giác $H_1PO_1Q$ là hình bình hành, kết hợp với $(1)$ suy ra $H_1PO_1Q$ là hình thoi, do đó đường thẳng Euler $O_1H_1$ của $\triangle BCI$ là phân giác của góc $\widehat{O_2O_1O_3}$ nên đi qua tâm của tam giác đều $O_1O_2O_3$.

Vậy ba đường thẳng Euler của ba tam giác $ABI, BCI, CAI$ đồng quy tại tâm của tam giác đều $O_1O_2O_3$ (cũng chính là trọng tâm của $\triangle ABC$).

---

## BÀI TẬP ĐỀ NGHỊ

**BÀI TOÁN 83.** *Cho tứ giác lồi $PQRS$ nằm trong tam giác $ABC$ có diện tích bằng $1$. Chứng minh rằng tồn tại ba đỉnh của tứ giác $PQRS$ tạo thành một tam giác có diện tích nhỏ hơn $\dfrac{1}{4}$.*

*(Khánh Hữu, Hà Nội)*
