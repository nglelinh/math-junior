---
layout: thtt_article
title: "Tam giác tự đối cực"
slug: "05-tam-giac-tu-doi-cuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đỗ Văn Sĩ"
issue: 124
month: "3–4"
year: 1982
magazine_pages: "11–13"
lang: vi
permalink: /thtt/124/05-tam-giac-tu-doi-cuc/
---

Bài này nhắc lại cách vẽ đường đối cực của một điểm đối với đường tròn (xem *Đường đối cực của một điểm đối với hai đường thẳng đồng qui, đối với đường tròn* — Báo *Toán học và Tuổi trẻ* số 4-1981), từ đây nêu lên định nghĩa tam giác tự đối cực và đưa ra một vài tính chất và bài toán có liên quan.

## 1. Tam giác tự đối cực

Cho một điểm $A$ ở ngoài hay trong đường tròn $(O)$. Từ $A$ vẽ hai cát tuyến $AMN$ và $APQ$. $PM$ và $QN$ cắt nhau tại $B$, $PN$ và $QM$ cắt nhau tại $C$. Đường thẳng $BC$ là đường đối cực của điểm $A$ đối với đường tròn $(O)$ (Hình 1).

Bây giờ ta xét quan hệ giữa đường $AB$ và điểm $C$ cũng như quan hệ giữa đường $AC$ và điểm $B$.

Vì $BC$ là đường đối cực của điểm $A$ đối với đường tròn $(O)$ nên $BC$ cũng là đường đối cực của điểm $A$ đối với hai đường thẳng đồng qui $PB$ và $QB$.

$BC$ cắt $MN$ tại $I$, chùm đường thẳng $B(AIMN)$ là chùm điều hòa.

$QM$ cắt $AB$ tại $R$, vì $C$ nằm trên tia $BI$ của chùm điều hòa $B(AIMN)$ nên $(RCMQ)$ là hàng điểm điều hòa và như vậy $AB$ là đường đối cực của điểm $C$ đối với đường tròn $(O)$.

Đường đối cực của điểm $A$ đối với đường tròn $(O)$ đi qua $B, C$; đường đối cực của điểm $C$ đối với đường tròn $(O)$ đi qua $A, B$ dẫn tới kết luận $AC$ là đường đối cực của điểm $B$ đối với đường tròn $(O)$.

Tam giác $ABC$ có mỗi cạnh là đường đối cực của đỉnh đối diện với đường tròn $(O)$. Tam giác $ABC$ có tính chất vừa nêu được gọi là **tam giác tự đối cực đối với đường tròn $(O)$**.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1 (Tam giác tự đối cực): Cách dựng tam giác tự đối cực ABC đối với đường tròn (O)">
  <figcaption>Hình 1</figcaption>
</figure>

**Định nghĩa:** *Tam giác tự đối cực đối với đường tròn là tam giác có mỗi cạnh là đường đối cực của đỉnh đối diện (đối với đường tròn).*

## 2. Một vài tính chất và bài toán có liên quan

### a) Trực tâm của tam giác tự đối cực $ABC$ là tâm của đường tròn $(O)$

*Chứng minh:* Vì $BC$ là đường đối cực của điểm $A$ đối với đường tròn $(O)$ nên $BC \perp AO$ tại $H$. $AC$ là đường đối cực của điểm $B$ đối với đường tròn $(O)$ nên $AC \perp BO$ tại $L$. Như vậy $O$, tâm của đường tròn $(O)$, là trực tâm của tam giác $ABC$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2 (Tam giác tự đối cực): Trực tâm của tam giác tự đối cực ABC là tâm đường tròn (O)">
  <figcaption>Hình 2</figcaption>
</figure>

### b) Trực tâm của tam giác tự đối cực ở ngoài tam giác

*Chứng minh:* Gọi $r$ là bán kính của đường tròn $(O)$. Vì tam giác $ABC$ tự đối cực nên tích $\overline{OA} \cdot \overline{OH} = \overline{OB} \cdot \overline{OL} = r^2$ dương và trực tâm $O$ ở ngoài tam giác $ABC$.

### c) Tam giác tự đối cực bao giờ cũng có một góc tù

*Chứng minh:* Vì trực tâm $O$ ở ngoài tam giác $ABC$ tự đối cực nên dễ dàng nhận thấy $\widehat{ACB}$ là một góc tù.

*Đảo lại:* Một tam giác có một góc tù thì tự đối cực đối với một đường tròn có tâm là trực tâm của tam giác.

Bán kính của đường tròn được xác định bởi

$$r = \sqrt{\overline{OA} \cdot \overline{OH}}.$$

### d) Bài toán

Cho tam giác $ABC$ tự đối cực đối với đường tròn $(O)$. $M$ là một điểm bất kỳ trên đường tròn. Các đường $MB$ và $MC$ cắt đường tròn lần lượt tại $D$ và $E$. Chứng minh $A, D, E$ thẳng hàng.

*Lời giải (Hình 3):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3 (Tam giác tự đối cực): Chứng minh ba điểm A, D, E thẳng hàng">
  <figcaption>Hình 3</figcaption>
</figure>

$DC$ cắt đường tròn tại $N$, gọi $A'$ là giao điểm của $DE$ và $MN$.

$A'C$ là đường đối cực của điểm $B$ đối với đường tròn $(O)$. Vì tam giác $ABC$ tự đối cực đối với đường tròn $(O)$ nên $AC$ là đường đối cực của $B$ đối với $(O)$.

Theo tính duy nhất của đường đối cực của một điểm đối với đường tròn nên $AC$ trùng với $A'C$, dẫn tới $A$ trùng với $A'$ và ba điểm $A, D, E$ thẳng hàng.

*ĐỖ VĂN SĨ*
