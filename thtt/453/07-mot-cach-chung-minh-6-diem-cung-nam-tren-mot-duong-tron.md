---
layout: thtt_article
title: "Một cách chứng minh 6 điểm cùng nằm trên một đường tròn"
slug: "07-mot-cach-chung-minh-6-diem-cung-nam-tren-mot-duong-tron"
section: "Diễn đàn phương pháp giải toán"
author: "Lê Viết Ân (Thừa Thiên - Huế)"
issue: 453
month: "03"
year: 2015
magazine_pages: "10–13"
pages: "10–13"
lang: vi
permalink: /thtt/453/07-mot-cach-chung-minh-6-diem-cung-nam-tren-mot-duong-tron/
---

Để chứng minh sáu điểm cùng thuộc một đường tròn (hay đồng viên), thông thường ta sẽ chỉ ra một điểm nào đó cụ thể cách đều sáu điểm đã cho hay là chứng minh mỗi điểm trong các điểm đã cho cùng nằm trên một đường tròn đã chọn trước. Sau đây xin giới thiệu một cách chứng minh sáu điểm cùng nằm trên một đường tròn bằng cách dựa vào một kết quả mà ta sẽ gọi nó là *định lí sáu điểm đồng viên*. Định lí đó có nội dung như sau:

**Định lí sáu điểm đồng viên.** *Cho tam giác $ABC$, các điểm $A_1, A_2$ thuộc $BC$; $B_1, B_2$ thuộc $AC$; $C_1, C_2$ thuộc $AB$. Biết rằng các điểm $B_1, B_2, C_1, C_2$ thuộc một đường tròn; $C_1, C_2, A_1, A_2$ thuộc một đường tròn; $A_1, A_2, B_1, B_2$ thuộc một đường tròn. Khi đó sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.*

**Chứng minh.** *(h.1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h1.svg' | relative_url }}" alt="Hình 1 — Định lí sáu điểm đồng viên">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $(C_a)$ là đường tròn đi qua bốn điểm $B_1, B_2, C_1, C_2$; $(C_b)$ là đường tròn qua bốn điểm $C_1, C_2, A_1, A_2$; $(C_c)$ là đường tròn qua bốn điểm $A_1, A_2, B_1, B_2$.

Ta thấy: $BC$ là trục đẳng phương của $(C_b)$ và $(C_c)$; $CA$ là trục đẳng phương của $(C_c)$ và $(C_a)$; $AB$ là trục đẳng phương của $(C_a)$ và $(C_b)$. Nếu $(C_a), (C_b), (C_c)$ đôi một phân biệt thì $BC, CA, AB$ hoặc đồng quy hoặc đôi một song song, mâu thuẫn. Vậy có hai trong ba đường tròn $(C_a), (C_b), (C_c)$ trùng nhau, suy ra sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn. Bây giờ ta đi xét một số thí dụ sau:

**Thí dụ 1.** *(Bài T4/245, TH&amp;TT, tháng 11/1997)* Giả sử $AD, BE, CF$ là ba đường cao của tam giác $\triangle ABC$. $G, P$ là hình chiếu của $D$ lên $AB, AC$. $I, K$ thứ tự là hình chiếu của $E$ lên $AB, BC$. $M, N$ thứ tự là hình chiếu của $F$ lên $AC, BC$. Chứng minh 6 điểm $G, P, I, K, M, N$ cùng nằm trên một đường tròn.

**Lời giải.** *(h.2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

- Nếu $\triangle ABC$ vuông thì bài toán đúng.
- Ta xét trường hợp $\triangle ABC$ không vuông.

Gọi $T$ là trực tâm của $\triangle ABC$. Vì $E, F, M, I$ cùng thuộc đường tròn đường kính $EF$ nên

$$\overline{AM} \cdot \overline{AE} = \overline{AI} \cdot \overline{AF} \Rightarrow \frac{\overline{AE}}{\overline{AF}} = \frac{\overline{AI}}{\overline{AM}}.$$

Theo định lí Thales ta có: $\dfrac{\overline{AE}}{\overline{AP}} = \dfrac{\overline{AT}}{\overline{AD}} = \dfrac{\overline{AF}}{\overline{AG}}$, từ đó ta suy ra $\overline{AI} \cdot \overline{AG} = \overline{AM} \cdot \overline{AP} \Rightarrow P, M, I, G$ cùng thuộc một đường tròn. Tương tự: $I, G, N, K$ cùng thuộc một đường tròn và $N, K, P, M$ cùng thuộc một đường tròn. Vậy theo định lí sáu điểm ta có đpcm. $\square$

**Thí dụ 2.** *(IMO 2008)* Cho $\triangle ABC$, trực tâm $H$. $M_1, M_2, M_3$ lần lượt là trung điểm của $BC, CA, AB$. Đường tròn tâm $M_1$, bán kính $M_1H$ cắt cạnh $BC$ tại $A_1, A_2$; đường tròn tâm $M_2$, bán kính $M_2H$ cắt cạnh $CA$ tại $B_1, B_2$; đường tròn tâm $M_3$, bán kính $M_3H$ cắt cạnh $AB$ tại $C_1, C_2$. Chứng minh sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.

**Lời giải.** *(h.3)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2 (IMO 2008)">
  <figcaption>Hình 3</figcaption>
</figure>

Do $M_1M_2 \parallel AB$ và $AB \perp HC$ nên $M_1M_2 \perp HC$. Suy ra $HC$ là trục đẳng phương của $(M_1, M_1H)$ và $(M_2, M_2H) \Rightarrow \overline{CA_1} \cdot \overline{CA_2} = \overline{CB_1} \cdot \overline{CB_2}$ suy ra $A_1, A_2, B_1, B_2$ cùng thuộc đường tròn. Tương tự $A_1, A_2, C_1, C_2$ cùng thuộc đường tròn và $C_1, C_2, B_1, B_2$ cùng thuộc đường tròn. Áp dụng định lí sáu điểm đồng viên ta có đpcm. $\square$

**Thí dụ 3.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. $M_1, M_2, M_3$ lần lượt là trung điểm của $BC, CA, AB$. Đường tròn $(A, AO)$ cắt $M_2M_3$ tại $A_1, A_2$; đường tròn $(B, BO)$ cắt $M_3M_1$ tại $B_1, B_2$; đường tròn $(C, CO)$ cắt $M_1M_2$ tại $C_1, C_2$. Chứng minh sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.

**Lời giải.** *(h.4)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có $\overline{M_3A_1} \cdot \overline{M_3A_2} = \mathscr{P}_{M_3 / (A, AO)} = AO^2 - AM_3^2$, và $\overline{M_3B_1} \cdot \overline{M_3B_2} = \mathscr{P}_{M_3 / (B, BO)} = BO^2 - BM_3^2$.

Mà $AO = BO, AM_3 = BM_3$ nên:

$$\overline{M_3A_1} \cdot \overline{M_3A_2} = \overline{M_3B_1} \cdot \overline{M_3B_2}.$$

Hay $A_1, A_2, B_1, B_2$ cùng thuộc đường tròn. Tương tự $A_1, A_2, C_1, C_2$ cùng thuộc đường tròn; $C_1, C_2, B_1, B_2$ cùng thuộc đường tròn. Áp dụng định lí sáu điểm đồng viên ta có đpcm. $\square$

*Nhận xét.* Với cách giải tương tự, ta chứng minh được bài toán tổng quát sau: *Cho tam giác $ABC$ và các đường tròn $(O_1), (O_2), (O_3)$ thỏa mãn $(O_1)$ đi qua $B$ và $C$; $(O_2)$ đi qua $C$ và $A$; $(O_3)$ đi qua $A$ và $B$. Từ các đỉnh của tam giác ta dựng các đường tròn $(A), (B), (C)$ có bán kính bằng nhau sao cho đường tròn $(A)$ cắt $O_2O_3$ tại hai điểm phân biệt $A_1$ và $A_2$; $(B)$ cắt $O_3O_1$ tại hai điểm phân biệt $B_1$ và $B_2$; $(C)$ cắt $O_1O_2$ tại hai điểm phân biệt $C_1$ và $C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.*

**Thí dụ 4.** Cho tam giác $ABC$ có trực tâm $H$. Chứng minh rằng trung điểm các cạnh của tam giác; chân đường cao hạ từ $A, B, C$ tương ứng xuống $BC, CA, AB$; trung điểm của $HA, HB, HC$ cùng thuộc một đường tròn. *(Đường tròn này gọi là đường tròn 9 - điểm Euler của tam giác $ABC$).*

**Lời giải.** *(h.5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h5.svg' | relative_url }}" alt="Hình 5 — Đường tròn 9 điểm Euler">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $A_0, B_0, C_0$ là chân đường cao hạ từ $A, B, C$ xuống các cạnh $BC, CA, AB$; $M_a, M_b, M_c$ là trung điểm của các cạnh $BC, CA, AB$; $O_a, O_b, O_c$ là trung điểm của $HA, HB, HC$.

Xét $\triangle ABC$, ta có bốn điểm $A, B, A_0, B_0$ cùng thuộc đường tròn đường kính $AB$ nên $\overline{CB} \cdot \overline{CA_0} = \overline{CA} \cdot \overline{CB_0}$. Từ đó $\overline{CM_b} \cdot \overline{CB_0} = \overline{CM_a} \cdot \overline{CA_0}$ nên bốn điểm $M_a, M_b, A_0, B_0$ cùng thuộc một đường tròn.

Tương tự bốn điểm $M_b, M_c, B_0, C_0$ cùng thuộc một đường tròn và bốn điểm $M_c, M_a, C_0, A_0$ cùng thuộc một đường tròn nên theo định lí sáu điểm đồng viên ta có 6 điểm $A_0, B_0, C_0, M_a, M_b, M_c$ cùng thuộc một đường tròn.

Tương tự xét $\triangle HCA$ thì 6 điểm $A_0, B_0, C_0, O_a, M_b, O_c$ cùng thuộc một đường tròn và xét $\triangle HAB$ thì 6 điểm $A_0, B_0, C_0, O_a, O_b, M_c$ cùng thuộc một đường tròn.

Từ đó 9 điểm $A_0, B_0, C_0, M_a, M_b, M_c, O_a, O_b, O_c$ cùng thuộc đường tròn ngoại tiếp $\triangle A_0B_0C_0$. $\square$

**Thí dụ 5.** *(Bài T9/170, TH&amp;TT)* Giả sử $M$ là một điểm bất kì trong mặt phẳng của tam giác $ABC$ không nằm trên các đường thẳng chứa các cạnh của tam giác sao cho các đường thẳng đối xứng với $AM, BM$ *(bản in ghi $BN$)* và $CM$ lần lượt qua các đường phân giác trong của các góc $\widehat{BAC}, \widehat{ABC}$ và $\widehat{ACB}$ đồng quy tại $M'$. Chứng minh rằng các hình chiếu của hai điểm $M$ và $M'$ trên các đường thẳng $BC, CA$ và $AB$ cùng nằm trên một đường tròn *(gọi là đường tròn sáu điểm)*.

**Lời giải.** *(h.6)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h6.svg' | relative_url }}" alt="Hình 6 — Đường tròn sáu điểm">
  <figcaption>Hình 6</figcaption>
</figure>

Gọi $X, Y, Z$ thứ tự là hình chiếu của $M$ trên $BC, CA, AB$ và $X', Y', Z'$ thứ tự là hình chiếu của $M'$ trên $BC, CA, AB$. Nối $YZ$ và $Y'Z'$. Khi đó thì $M$ và $M'$ là hai điểm liên hợp đẳng giác trong $\triangle ABC$ nên hai tam giác vuông $AMY$ và $AM'Z'$ đồng dạng nên $\widehat{AMY} = \widehat{AM'Z'}$, từ đó $\widehat{AZY} = \widehat{AY'Z'}$ nên bốn điểm $Y, Z, Y', Z'$ cùng thuộc một đường tròn. Hoàn toàn tương tự ta cũng có bốn điểm $Z, X, Z', X'$ cùng thuộc một đường tròn và bốn điểm $X, Y, X', Y'$ cùng thuộc một đường tròn.

Vậy theo định lí sáu điểm đồng viên ta có đpcm. $\square$

*Nhận xét.* Nếu $M$ là tâm đường tròn ngoại tiếp $\triangle ABC$ thì $M'$ là trực tâm của tam giác $ABC$. Lúc đó ta sẽ thấy rằng đường tròn Euler là trường hợp đặc biệt của đường tròn sáu điểm trong Thí dụ 5.

**Thí dụ 6.** Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp tam giác. Các tia $AI, BI, CI$ cắt đường tròn ngoại tiếp tam giác tại các điểm $A', B', C'$. Đường tròn đường kính $IA'$ cắt $BC$ tại $A_1, A_2$. Đường tròn đường kính $IB'$ cắt $CA$ tại $B_1, B_2$. Đường tròn đường kính $IC'$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.

**Lời giải.** *(h.7)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-07-h7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 6">
  <figcaption>Hình 7</figcaption>
</figure>

Sử dụng góc nội tiếp, ta có:

$$\widehat{A'IC} = \widehat{A'AC} + \widehat{ICA} = \frac{\widehat{BAC}}{2} + \frac{\widehat{ACB}}{2} = \widehat{A'AB} + \widehat{ICB} = \widehat{A'CB} + \widehat{ICB} = \widehat{A'CI}$$

nên $\triangle A'IC$ cân tại $A'$, suy ra $A'$ nằm trên trung trực $IC$. Tương tự $B'$ nằm trên trung trực $IC$. Vậy $A'B'$ là đường trung trực của $IC$ hay $A'B'$ vuông góc với $IC$ tại trung điểm $P$ của $IC$, dẫn đến $P$ nằm trên các đường tròn đường kính $IA'$ và $IB'$. Khi đó:

$$\overline{CA_1} \cdot \overline{CA_2} = \overline{CP} \cdot \overline{CI} = \overline{CB_1} \cdot \overline{CB_2} \Rightarrow A_1, A_2, B_1, B_2 \text{ cùng thuộc một đường tròn.}$$

Tương tự $A_1, A_2, C_1, C_2$ cùng thuộc một đường tròn và $B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn. Vậy theo định lí sáu điểm đồng viên ta có đpcm. $\square$

## Bài tập

1. Cho tam giác $ABC$, $P$ là điểm bất kì trong mặt phẳng chứa tam giác. Gọi $X, Y, Z$ tương ứng là hình chiếu vuông góc của $P$ trên $BC, CA, AB$. $M_1, M_2, M_3$ lần lượt là trung điểm của $BC, CA, AB$.  
   a) Đường tròn $(M_1, M_1P)$ cắt đường thẳng $YZ$ tại $A_1, A_2$; đường tròn $(M_2, M_2P)$ cắt đường thẳng $ZX$ tại $B_1, B_2$; đường tròn $(M_3, M_3P)$ cắt đường thẳng $XY$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ hoặc cùng thẳng hàng hoặc cùng nằm trên một đường tròn.  
   b) Đường tròn $(A, AP)$ cắt đường thẳng $YZ$ tại $A_1, A_2$; đường tròn $(B, BP)$ cắt đường thẳng $ZX$ tại $B_1, B_2$; đường tròn $(C, CP)$ cắt đường thẳng $XY$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ hoặc cùng thẳng hàng hoặc cùng đồng viên.
2. *(Mở rộng Thí dụ 2)* Cho tam giác $ABC$ và điểm $H$ bất kì cùng nằm trong một mặt phẳng. Gọi $X, Y, Z$ tương ứng là hình chiếu vuông góc của $H$ trên $BC, CA, AB$ sao cho $X, Y, Z$ không thẳng hàng. Đường tròn ngoại tiếp tam giác $XYZ$ cắt $BC, CA, AB$ theo thứ tự tại điểm thứ hai $M, N, P$. Đường tròn $(M, MH)$ cắt $BC$ tại $A_1, A_2$. Đường tròn $(N, NH)$ cắt $CA$ tại $B_1, B_2$. Đường tròn $(P, PH)$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng nằm trên một đường tròn.
3. Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và $AA', BB', CC'$ là các đường cao. Đường tròn tâm $A'$, bán kính $A'O$ cắt $BC$ tại $A_1, A_2$; đường tròn tâm $B'$, bán kính $B'O$ cắt $CA$ tại $B_1, B_2$; đường tròn tâm $C'$, bán kính $C'O$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.
4. Cho tam giác $ABC$ và điểm $P$ nằm phía trong tam giác. Trên các đoạn thẳng $PA, PB, PC$ lấy các điểm $A', B', C'$. Đường tròn ngoại tiếp tam giác $PB'C'$ cắt $BC$ tại $A_1, A_2$; đường tròn ngoại tiếp tam giác $PC'A'$ cắt $CA$ tại $B_1, B_2$; đường tròn ngoại tiếp tam giác $PA'B'$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.
5. Cho tam giác $ABC$ và điểm $P$ nằm phía trong tam giác. Gọi $A', B', C'$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $PBC, PCA, PAB$. Đường tròn đường kính $PA'$ cắt $BC$ tại $A_1, A_2$; đường tròn đường kính $PB'$ cắt $CA$ tại $B_1, B_2$; đường tròn đường kính $PC'$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.
6. Cho tam giác $ABC$ và điểm $P$ nằm trong tam giác. Gọi $A', B', C'$ là các điểm đối xứng của $P$ lần lượt qua $BC, CA, AB$. Đường tròn đường kính $PA$ cắt $B'C'$ tại $A_1, A_2$; đường tròn đường kính $PB$ cắt $C'A'$ tại $B_1, B_2$; đường tròn đường kính $PC$ cắt $A'B'$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.
7. Lấy các cạnh của tam giác $ABC$ làm cạnh đáy, dựng ra phía ngoài các tam giác cân $A'BC, B'CA, C'AB$.  
   a) Chứng minh rằng các đường thẳng lần lượt qua $A, B, C$ lần lượt vuông góc với các đường thẳng $B'C', C'A', A'B'$ đồng quy tại điểm $I$.  
   b) Giả sử đường tròn đường kính $IA'$ cắt $BC$ tại $A_1, A_2$; đường tròn đường kính $IB'$ cắt $CA$ tại $B_1, B_2$ và đường tròn đường kính $IC'$ cắt $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn.
