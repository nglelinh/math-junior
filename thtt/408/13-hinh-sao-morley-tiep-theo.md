---
layout: thtt_article
title: "Hình sao Morley (Tiếp theo kì trước)"
slug: "13-hinh-sao-morley-tiep-theo"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Văn Linh (HS lớp 12A2 Toán, trường chuyên KHTN, ĐHKHTN, ĐHQG Hà Nội)"
issue: 408
month: "06"
year: 2011
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/408/13-hinh-sao-morley-tiep-theo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/photos/header-tim-hieu.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

*(Tiếp theo THTT số 407, tháng 5 năm 2011)*

**Tính chất 3.** *Ngũ giác $B_1 B_2 B_3 B_4 B_5$ vừa nội tiếp, vừa ngoại tiếp đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/13-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tính chất 3 và 4 của hình sao Morley">
  <figcaption>Hình 4</figcaption>
</figure>

*Chứng minh.* Theo Tính chất 2, $B_3$ là trực tâm $\triangle QX_1 X_5$, suy ra $QB_3 \perp X_1 X_5$. Mà $A_3 B_3 \perp X_1 X_5$ nên $Q, B_3, A_3$ thẳng hàng. Tương tự, các đường $A_1 B_1, A_2 B_2, A_3 B_3, A_4 B_4, A_5 B_5$ đồng quy tại $Q$, nên $Q$ là tâm đẳng phương của năm đường tròn $(O_1), \dots, (O_5)$.

Gọi $k$ là phương tích của $Q$ đối với năm đường tròn này. Phép nghịch đảo tâm $Q$ phương tích $k$ biến $A_i \mapsto B_i$ ($i = 1, \dots, 5$). Vì $A_1 A_2 A_3 A_4 A_5$ nội tiếp nên $B_1 B_2 B_3 B_4 B_5$ nội tiếp.

Mặt khác, $\widehat{A_4 A_5 B_5} = \widehat{A_4 B_4 X_1} = \widehat{A_4 B_3 X_1} = \widehat{B_2 B_3 O_5} = \widehat{B_3 B_2 O_5} = \widehat{A_1 B_2 X_4} = \widehat{A_1 B_1 X_4} = \widehat{B_5 A_5 A_1}$, nên các đường phân giác góc của ngũ giác $A_1 A_2 A_3 A_4 A_5$ đồng quy tại $Q$ (tức $A_1 A_2 A_3 A_4 A_5$ ngoại tiếp). Do $B_1 B_2 B_3 B_4 B_5$ là ảnh của $A_1 A_2 A_3 A_4 A_5$ qua phép nghịch đảo tâm $Q$ phương tích $k$, ngũ giác $B_1 B_2 B_3 B_4 B_5$ cũng ngoại tiếp. $\blacksquare$

**Tính chất 4.** *Các cặp tam giác $(PB_1 B_5, X_3 A_5 A_1)$, $(PB_1 B_2, X_4 A_2 A_1)$, $(PB_2 B_3, X_5 A_3 A_2)$, $(PB_3 B_4, X_1 A_4 A_3)$, $(PB_4 B_5, X_2 A_5 A_4)$ đồng dạng.*

*Chứng minh.* Vì $(X_1 P, X_1 Q)$ và $(X_4 P, X_4 Q)$ lần lượt là các cặp đường đẳng giác trong $\widehat{B_5 X_1 X_4}$ và $\widehat{B_5 X_4 X_1}$, nên $P, Q$ là hai điểm liên hợp đẳng giác trong $\triangle B_5 X_1 X_4$. Suy ra $\widehat{PB_5 B_1} = \widehat{QB_5 X_1} = \widehat{A_5 B_5 X_3} = \widehat{X_3 A_1 A_5}$. Tương tự $\widehat{X_3 A_5 A_1} = \widehat{PB_1 B_5}$. Vậy $\triangle PB_1 B_5 \sim \triangle X_3 A_5 A_1$. $\blacksquare$

**Tính chất 5.** *Tập hợp $10$ hình chiếu của $P, Q$ trên năm cạnh $B_1 B_2, B_2 B_3, B_3 B_4, B_4 B_5, B_5 B_1$ cùng thuộc một đường tròn có tâm là trung điểm $O$ của $PQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/13-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tính chất 5: 10 hình chiếu của P và Q đồng viên">
  <figcaption>Hình 5</figcaption>
</figure>

*Chứng minh.* Gọi $K_1, K_2, K_3, K_4, K_5$ lần lượt là hình chiếu của $P$ lên $B_3 B_4, B_4 B_5, B_5 B_1, B_1 B_2, B_2 B_3$. Ta có

$$\widehat{H_2 K_2 K_3} = \widehat{B_5 P K_3} = 90^\circ - \widehat{P B_5 K_3} = 90^\circ - \widehat{Q B_5 H_2} = \widehat{B_5 Q H_2} = \widehat{K_3 H_3 H_2}.$$

Suy ra $H_2, K_3, H_3, K_2$ đồng viên. Trung trực $d_3$ của $K_3 H_3$ và trung trực $d_2$ của $K_2 H_2$ đều là đường trung bình của các hình thang vuông $K_3 P Q H_3, K_2 P Q H_2$ nên cùng đi qua trung điểm $O$ của $PQ$. Do đó $O$ là tâm đường tròn $(H_2 K_3 H_3 K_2)$, và tương tự cho bốn bộ bốn điểm còn lại. Vậy $10$ điểm $K_1, \dots, K_5, H_1, \dots, H_5$ cùng nằm trên một đường tròn tâm $O$. $\blacksquare$

**Tính chất 6.** *Gọi $I_1, I_2, I_3, I_4, I_5$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $X_3 B_1 X_4$, $X_4 B_2 X_5$, $X_5 B_3 X_1$, $X_1 B_4 X_2$, $X_2 B_5 X_3$. Khi đó ngũ giác $I_1 I_2 I_3 I_4 I_5$ vừa nội tiếp vừa ngoại tiếp đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/13-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tính chất 6: Ngũ giác I1I2I3I4I5 vừa nội tiếp vừa ngoại tiếp">
  <figcaption>Hình 6</figcaption>
</figure>

*Chứng minh.* Gọi $T_1 = O_2 O_4 \cap O_3 O_5$, $S = (I_5) \cap X_3 Q$, $I'_1$ là tâm đường tròn $(O_3 T_1 O_4)$. Vì $B_5$ là trực tâm $\triangle X_3 Q X_2$ nên $\widehat{X_3 Q X_2} = 180^\circ - \widehat{X_3 B_5 X_2} = \widehat{X_2 S Q}$, suy ra $S$ đối xứng $Q$ qua $X_2 X_4$; tương tự $S \in (I_1)$. Do $X_3 Q \perp X_2 X_4$ nên $I_1 I_5 \parallel B_1 B_5$, và tương tự $I_1 I_2 \parallel B_1 B_2, \dots, I_4 I_5 \parallel B_4 B_5 \quad (1)$.

Mặt khác, $P$ là tâm vị tự của hai ngũ giác $X_1 \dots X_5$ và $O_1 \dots O_5$, nên $P, T_1, B_1$ thẳng hàng. Vì $I_1 O_4 \perp X_2 X_4 \parallel O_2 O_4$ nên $\widehat{I_1 O_4 T_1} = 90^\circ$; tương tự $\widehat{I_1 O_3 T_1} = 90^\circ$, kéo theo $I'_1$ là trung điểm $I_1 T_1$.

Ta có $\widehat{I'_1 T_1 O_4} = 90^\circ - \widehat{T_1 O_3 O_4} = 90^\circ - \widehat{X_4 X_3 X_5} = 90^\circ - \widehat{B_5 X_2 B_4} = \widehat{O_2 B_5 B_4} = \widehat{X_3 B_5 A_1} = \widehat{X_3 B_1 A_1} = \widehat{Q B_1 B_2} = \widehat{P B_1 B_5} = \widehat{B_1 T_1 O_4}$, suy ra $T_1, B_1, I'_1$ thẳng hàng, tức $P, B_1, I_1$ thẳng hàng (và tương tự $P, B_k, I_k$ thẳng hàng với $k = 2, 3, 4, 5$) $(2)$.

Từ $(1)$ và $(2)$ suy ra $I_1 I_2 I_3 I_4 I_5$ là ảnh của $B_1 B_2 B_3 B_4 B_5$ qua phép vị tự tâm $P$ tỉ số $\dfrac{PI_1}{PB_1}$. Kết hợp Tính chất 3 ta có đpcm. $\blacksquare$

### 4. Lời kết

Bài toán vẫn còn nhiều tính chất thú vị khác để bạn đọc tiếp tục khám phá, chẳng hạn: $P, Q$ nằm trên đường nối tâm hai đường tròn $(O_1 O_2 O_3 O_4 O_5)$ và $(X_1 X_2 X_3 X_4 X_5)$; các giao điểm thứ hai của năm đường tròn $(I_1), \dots, (I_5)$ cùng thuộc một đường tròn... Đứng trước một bài toán mới, việc đào sâu suy nghĩ và khai thác các tính chất liên quan chính là niềm vui thực sự của người học toán.
