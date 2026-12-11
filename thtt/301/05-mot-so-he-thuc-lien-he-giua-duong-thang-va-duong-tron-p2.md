---
layout: thtt_article
title: "Một số hệ thức liên hệ giữa đường thẳng và đường tròn (Tiếp theo kì trước)"
slug: "05-mot-so-he-thuc-lien-he-giua-duong-thang-va-duong-tron-p2"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lê Hào (GV trường CĐSP Phú Yên)"
issue: 301
month: "07"
year: 2002
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/301/05-mot-so-he-thuc-lien-he-giua-duong-thang-va-duong-tron-p2/
---

## II. Hệ thức liên hệ giữa đường thẳng và đường tròn

**Bài toán 1.** *Cho đường tròn tâm $O$ bán kính $R$ và dây cung $AB$ có trung điểm $M$. Thế thì 4 điểm thẳng hàng $A, B, C, D$ là hàng điểm điều hòa khi và chỉ khi*
$$\overrightarrow{OC} \cdot \overrightarrow{OD} = R^2. \qquad (5)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-3-hang-diem-dieu-hoa.svg' | relative_url }}" alt="Hình 3: Hàng điểm điều hòa trên dây cung AB">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** Chú ý rằng $OM \perp CD$ (h.3). Theo hệ thức Niu-tơn có:
$$\overrightarrow{OC} \cdot \overrightarrow{OD} = (\overrightarrow{OM} + \overrightarrow{MC})(\overrightarrow{OM} + \overrightarrow{MD}) = OM^2 + \overline{MC} \cdot \overline{MD} = OM^2 + MA^2 = R^2.$$

**Bài toán 2.** *Cho đường tròn tâm $O$ bán kính $R$. Các đường thẳng chứa hai dây cung $AB$ và $CD$ cắt nhau tại điểm $E$ sao cho $E$ khác trung điểm $AB$ và không nằm trên đường tròn. Một đường thẳng $\delta$ qua $E$ cắt các đường thẳng $AD, BC$ lần lượt tại $P$ và $Q$. Gọi $H$ là hình chiếu của điểm $O$ lên đường thẳng $\delta$ thì*
$$\frac{1}{\overline{EP}} + \frac{1}{\overline{EQ}} = \frac{2\overline{EH}}{\mathscr{P}(E)} \qquad (6)$$
*trong đó $\mathscr{P}(E) = OE^2 - R^2$ là phương tích của điểm $E$ đối với đường tròn tâm $O$.*

**Chứng minh.** Giả sử các đường thẳng $AD$ và $BC$ cắt nhau tại điểm $J$. Lấy điểm $M$ trên $AB$ sao cho $A, B, E, M$ là hàng điểm điều hòa. Đường thẳng $JM$ cắt $PQ$ tại $F$ (hình 4 vẽ trường hợp điểm $E$ nằm trong đường tròn). Vì $JA, JB, JE, JM$ là chùm điều hòa nên $P, Q, E, F$ là hàng điểm điều hòa. Theo (5) có $\overrightarrow{OE} \cdot \overrightarrow{OF} = R^2$
$$\implies \overrightarrow{OE}(\overrightarrow{OE} + \overrightarrow{EF}) = R^2 \implies \overrightarrow{EO} \cdot \overrightarrow{EF} = OE^2 - R^2$$
$$\implies (\overrightarrow{EH} + \overrightarrow{HO})\overrightarrow{EF} = \mathscr{P}(E) \implies \overrightarrow{EH} \cdot \overrightarrow{EF} = \mathscr{P}(E) \implies \overline{EH} \cdot \overline{EF} = \mathscr{P}(E).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-4-cat-tuyen-dieu-hoa.svg' | relative_url }}" alt="Hình 4: Chùm điều hòa và đường thẳng delta qua E">
  <figcaption>Hình 4</figcaption>
</figure>

Từ đó và áp dụng (3) có:
$$\frac{1}{\overline{EP}} + \frac{1}{\overline{EQ}} = \frac{2}{\overline{EF}} = \frac{2\overline{EH}}{\mathscr{P}(E)}.$$
Hệ thức này vẫn đúng khi $P, Q$ tương ứng trùng với $D, C$.

**Hệ quả 1.** Khi đường thẳng $\delta$ đi qua giao điểm $J$ của $AD$ và $BC$, gọi $H$ là hình chiếu của tâm $O$ lên $\delta$ thì $\mathscr{P}(E) = \overline{EH} \cdot \overline{EJ}$.

**Hệ quả 2.** Hệ thức (6) vẫn đúng khi $A$ trùng với $D$ và $B$ trùng với $C$, lúc đó $AD$ và $BC$ đều là tiếp tuyến của đường tròn (h.5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-5-tiep-tuyen-dieu-hoa.svg' | relative_url }}" alt="Hình 5: Trường hợp tiếp tuyến">
  <figcaption>Hình 5</figcaption>
</figure>

Từ bài toán 2 khi cho đường thẳng $\delta$ thay đổi vị trí nhưng vẫn đi qua $E$ ta được các trường hợp riêng dưới đây.

**Hệ quả 3.** Khi đường thẳng $\delta$ cắt đường tròn tại $S$ và $T$ thì:
$$\frac{1}{\overline{EP}} + \frac{1}{\overline{EQ}} = \frac{1}{\overline{ES}} + \frac{1}{\overline{ET}}.$$

*Chứng minh.* Áp dụng (6) (h.4) có:
$$\frac{1}{\overline{ES}} + \frac{1}{\overline{ET}} = \frac{\overline{ES} + \overline{ET}}{\overline{ES} \cdot \overline{ET}} = \frac{2\overline{EH}}{\mathscr{P}(E)} = \frac{1}{\overline{EP}} + \frac{1}{\overline{EQ}}.$$

**Hệ quả 4.** Khi đường thẳng $\delta$ vuông góc với $OE$ tại $E$ thì $E$ là trung điểm của $PQ$.

*Chứng minh.* Vì $E$ trùng với $H$ nên $\overline{EH} = 0 \implies \overline{EP} + \overline{EQ} = 0$.

Các bạn hãy vẽ điểm $E$ nằm trong và nằm ngoài đường tròn ở hệ quả 4 sẽ thấy đó chính là **"bài toán con bướm"**.

**Bài toán 3.** *Gọi $\delta$ là trục đẳng phương của hai đường tròn $(O_1)$ và $(O_2)$. Qua điểm $F$ thuộc $\delta$, kẻ cát tuyến cắt $(O_1)$ tại $P, Q$ và kẻ cát tuyến cắt $(O_2)$ tại $J, G$. Gọi $E$ là điểm thuộc $\delta$ nhưng không nằm trên các đường tròn. $EP$ và $EQ$ cắt $(O_1)$ lần nữa tại $X$ và $Y$, còn $EJ$ và $EG$ cắt $(O_2)$ lần nữa tại $M$ và $N$. Chứng minh rằng $\delta, XY, MN$ đồng quy.*

**Chứng minh.** Giả sử $\delta$ lần lượt cắt $XY, MN$ và $O_1 O_2$ tại $K_1, K_2$ và $H$ (h.6). Theo (6) và do $\delta$ là trục đẳng phương nên $O_1 E^2 - R_1^2 = O_2 E^2 - R_2^2$:
$$\implies \frac{1}{\overline{EF}} + \frac{1}{\overline{EK_1}} = \frac{2\overline{EH}}{O_1 E^2 - R_1^2} = \frac{2\overline{EH}}{O_2 E^2 - R_2^2} = \frac{1}{\overline{EF}} + \frac{1}{\overline{EK_2}}$$
suy ra $\overline{EK_1} = \overline{EK_2}$ hay $K_1$ trùng với $K_2$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-6-truc-dang-phuong.svg' | relative_url }}" alt="Hình 6: Trục đẳng phương và sự đồng quy của delta, XY, MN">
  <figcaption>Hình 6</figcaption>
</figure>

**Hệ quả:** Kết quả trên vẫn đúng khi $FPQ$ ở vị trí tiếp tuyến với đường tròn $(O_1)$ hoặc $FJG$ ở vị trí tiếp tuyến với đường tròn $(O_2)$.

## Bài tập

Các bạn hãy sử dụng các kết quả trên để làm các bài tập sau:

**Bài 1.** Qua điểm $E$ không thuộc đường tròn tâm $O$ bán kính $R$ kẻ hai cát tuyến tùy ý cắt đường tròn đó lần lượt tại $A, B$ và $C, D$. Một đường thẳng qua $E$ song song với $AD$ cắt $BC$ tại $Q$. Chứng minh rằng: $OE^2 - R^2 = 2\overline{EH} \cdot \overline{EQ}$, trong đó $H$ là hình chiếu của $O$ lên $EQ$.

**Bài 2.** Cho hai đường tròn tâm $O_1, O_2$ và $\delta$ là trục đẳng phương của hai đường tròn đó. Một cát tuyến song song với $\delta$ cắt đường tròn tâm $O_1$ tại $K$ và $F$, một cát tuyến song song với $\delta$ cắt đường tròn tâm $O_2$ tại $G$ và $H$. $E$ là điểm trên $\delta$ không thẳng hàng với $O_1, O_2$. $EK, EF$ cắt đường tròn tâm $O_1$ tại $Q$ và $P$; $EG, EH$ cắt đường tròn tâm $O_2$ tại $M$ và $N$. Chứng minh rằng $PQ, MN$ và $\delta$ đồng quy.

**Bài 3.** Cho tứ giác lồi $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $R$. Các đường thẳng $AB$ và $CD$ cắt nhau tại $E$. Đường thẳng $\delta$ bất kì qua $E$, cắt các đường thẳng $AD$ và $BC$ tại $P, Q$. Chứng minh rằng:
$$\frac{1}{\overline{EP}} + \frac{1}{\overline{EQ}} \le \frac{2EO}{OE^2 - R^2}.$$
Đẳng thức xảy ra khi và chỉ khi $\delta$ đi qua $O$.
