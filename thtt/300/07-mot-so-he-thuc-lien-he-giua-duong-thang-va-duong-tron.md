---
layout: thtt_article
title: "Một số hệ thức liên hệ giữa đường thẳng và đường tròn"
slug: "07-mot-so-he-thuc-lien-he-giua-duong-thang-va-duong-tron"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lê Hào (GV trường CĐSP Phú Yên)"
issue: 300
month: "06"
year: 2002
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/300/07-mot-so-he-thuc-lien-he-giua-duong-thang-va-duong-tron/
---

Trong hình học phẳng khi xét các vị trí tương đối giữa đường thẳng và đường tròn ta tìm thấy nhiều kết quả liên quan với nhau rất thú vị và có nhiều ứng dụng trong khi giải toán. Một số hệ thức như thế đã được trình bày trong bài *"Một số dạng khác của bài toán con bướm"* của bạn Phan Nam Hùng trên THTT số 216 (6/1995). Trong bài này xin nêu ra cách chứng minh khác với một cách nhìn tổng quát hơn về các bài toán con bướm.

## I. Hệ thức giữa 4 điểm trên đường thẳng

### 1) Hàng điểm điều hòa

Bốn điểm $A, B, C, D$ trên đường thẳng có hướng $\delta$ gọi là *hàng điểm điều hòa* $(ABCD)$ nếu:
$$\frac{\overline{CA}}{\overline{CB}} = -\frac{\overline{DA}}{\overline{DB}}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/hang-diem-dieu-hoa-hinh-1.svg' | relative_url }}" alt="Hình 1: Hàng điểm điều hòa A, M, C, B, D trên đường thẳng delta">
  <figcaption>Hình 1 — Hàng điểm điều hòa $(ABCD)$</figcaption>
</figure>

Khi đó ta gọi là các điểm $C, D$ chia điều hòa đoạn $AB$ (h. 1). Ta thấy $(1) \iff \dfrac{\overline{AC}}{\overline{AD}} = -\dfrac{\overline{BC}}{\overline{BD}}$, nghĩa là lúc đó các điểm $A, B$ cũng chia điều hòa đoạn $CD$. Chú ý rằng nếu ba điểm $A, B, C$ xác định và $C$ không là trung điểm của $AB$ thì tồn tại duy nhất điểm $D$ thỏa mãn $(1)$.

Chọn điểm gốc $O$ nào đó trên đường thẳng $\delta$, đặt các số đo đại số $\overline{OA} = a$, $\overline{OB} = b$, $\overline{OC} = c$, $\overline{OD} = d$ thì $(1)$ được viết thành:
$$\frac{a - c}{b - c} = -\frac{a - d}{b - d} \iff (a + b)(c + d) = 2(ab + cd). \qquad (2)$$

### 2) Hệ thức Đề-các

Nếu chọn gốc $O$ trùng với điểm $A$ thì $a = 0$ và
$$(2) \iff b(c + d) = 2cd \iff \frac{1}{c} + \frac{1}{d} = \frac{2}{b} \iff \frac{1}{\overline{AC}} + \frac{1}{\overline{AD}} = \frac{2}{\overline{AB}}. \qquad (3)$$

### 3) Hệ thức Niu-tơn

Nếu chọn gốc $O$ trùng với trung điểm $M$ của $AB$ thì $a = -b$ nên
$$(2) \iff -a^2 + cd = 0 \iff cd = a^2 \iff \overline{MC} \cdot \overline{MD} = MA^2. \qquad (4)$$

### 4) Chùm điều hòa

Bốn đường thẳng đồng quy cắt một đường thẳng tại $4$ điểm liên hợp điều hòa được gọi là *chùm (đường thẳng) điều hòa*.

**Tính chất:** *Chùm điều hòa đồng quy ở điểm $S$ và cắt đường thẳng $\gamma$ nào đó tại các điểm $A, B, C, D$ thì $A, B, C, D$ lập thành hàng điểm điều hòa.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/chum-dieu-hoa-hinh-2.svg' | relative_url }}" alt="Hình 2: Chùm điều hòa đồng quy tại S cắt hai đường thẳng delta và gamma">
  <figcaption>Hình 2 — Chùm điều hòa tâm $S$</figcaption>
</figure>

**Chứng minh.** Theo định nghĩa các đường thẳng $SA, SB, SC, SD$ cắt $1$ đường thẳng $\delta$ tại $A', B', C', D'$ lập thành hàng điểm điều hòa. Qua $B$ và $B'$ kẻ các đường thẳng song song với $SA$ được các giao điểm như ở hình 2.

Theo $(1)$ và ĐL Ta-lét có:
$$0 = \frac{\overline{C'B'}}{\overline{C'A'}} + \frac{\overline{D'B'}}{\overline{D'A'}} = \frac{\overline{M'B'}}{\overline{SA'}} + \frac{\overline{N'B'}}{\overline{SA'}} \implies \overline{M'B'} + \overline{N'B'} = 0,$$
nghĩa là $B'$ là trung điểm của $M'N'$. Suy ra $\overline{MB} + \overline{NB} = 0$:
$$\implies 0 = \frac{\overline{MB}}{\overline{SA}} + \frac{\overline{NB}}{\overline{SA}} = \frac{\overline{CB}}{\overline{CA}} + \frac{\overline{DB}}{\overline{DA}}.$$
Từ đó $A, B, C, D$ là hàng điểm điều hòa.

*(Kỳ sau đăng tiếp)*
