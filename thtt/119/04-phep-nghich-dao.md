---
layout: thtt_article
title: "Phép nghịch đảo"
slug: "04-phep-nghich-dao"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phạm Văn Hoàn"
issue: 119
month: "5–6"
year: 1981
magazine_pages: "8–12"
lang: vi
permalink: /thtt/119/04-phep-nghich-dao/
---

Báo «Toán học và tuổi trẻ» số 16 ra tháng 1 năm 1966 có đăng lời giải của đề thi hình học sau đây trong kỳ thi kiểm tra học sinh giỏi toán lớp 8 để vào lớp toán dự bị của trường Đại học Tổng hợp Hà Nội:

*Cho một đường thẳng $\Delta$ và một điểm $O$ cố định ở ngoài đường thẳng ấy. Ứng với mỗi điểm $M$ chạy trên $\Delta$ người ta vẽ một điểm $N$ ở trên nửa đường thẳng $OM$ sao cho $\overline{OM}\cdot\overline{ON} = 1$.*

*1) Chứng minh rằng quỹ tích của điểm $N$ là một vòng tròn $(C)$ đi qua $O$.*

*2) Cho $A$ là một điểm cố định trên đường thẳng $\Delta$. Người ta vẽ một vòng tròn bất kỳ đi qua $O$ và $A$, cắt lại vòng tròn $(C)$ (quỹ tích của $N$) ở một điểm thứ hai $P$ (khác $O$) và cắt đường thẳng $\Delta$ ở một điểm thứ hai $Q$ (khác $A$). Chứng minh rằng $PQ$ đi qua một điểm cố định trên vòng tròn $(C)$.*

Các bạn học sinh lớp 8 đã được học về phép vị tự: cho $O$ là một điểm cố định, $k$ là một số không đổi, nếu $M$ và $N$ thẳng hàng với $O$ và $\overline{ON}/\overline{OM} = k$ thì $N$ gọi là điểm biến đổi (hay ảnh) của $M$ trong **phép vị tự** tâm $O$, tỉ số $k$. Các bạn cũng đã biết:

*«Qua một phép vị tự:*

*1) Một đường thẳng đi qua tâm biến thành chính nó.*

*2) Một đường thẳng không qua tâm biến thành một đường thẳng song song.*

*3) Một đường tròn biến thành một đường tròn».*

Ta hãy xét trường hợp $\overline{ON}\cdot\overline{OM} = k$, sử dụng kết quả sẽ đạt được để giải bài toán trên và nêu lên một số bài toán khác.

## 1. Định nghĩa

Cho $O$ là một điểm cố định, $k$ là một số không đổi. Nếu $M$ và $N$ thẳng hàng với $O$ và

$$\overline{ON}\cdot\overline{OM} = k$$

thì $N$ gọi là điểm biến đổi (hay ảnh) của $M$ trong **phép nghịch đảo** tâm $O$, phương tích $k$, ký hiệu $I(O;\,k)$.

Ta thấy ngay rằng nếu $N$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,k)$ thì $M$ cũng là ảnh của $N$ trong phép nghịch đảo đó.

## 2. Ảnh của một đường thẳng

**Định lý 1.** Qua một phép nghịch đảo, một đường thẳng đi qua tâm biến thành chính nó.

Định lý này là hiển nhiên.

**Định lý 2.** Qua một phép nghịch đảo, một đường thẳng không đi qua tâm biến thành một đường tròn đi qua tâm nghịch đảo.

*Chứng minh.* Từ tâm nghịch đảo $O$ ta hạ $OA$ vuông góc với đường thẳng $\Delta$ đã cho. Gọi $B$ là ảnh của $A$ trong phép nghịch đảo $I(O;\,k)$ và $M$ là một điểm bất kỳ của $\Delta$ (hình 1: $k > 0$; hình 2: $k < 0$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1: Ảnh của đường thẳng không qua tâm O qua phép nghịch đảo với k dương">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2: Ảnh của đường thẳng không qua tâm O qua phép nghịch đảo với k âm">
  <figcaption>Hình 2</figcaption>
</figure>

Muốn cho điểm $N$ của đường thẳng $OM$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,k)$ điều kiện cần và đủ là:

$$\overline{ON}\cdot\overline{OM} = k = \overline{OB}\cdot\overline{OA}$$

tức là bốn điểm $N, M, B, A$ ở trên cùng một đường tròn, tức là $\widehat{ONB} = \widehat{OMA} = 1\text{ vuông}$. Vậy quỹ tích của $N$ là đường tròn đường kính $OB$.

## 3. Ảnh của một đường tròn

**Định lý 3.** Qua một phép nghịch đảo, một đường tròn đi qua tâm biến thành một đường thẳng vuông góc với đường kính xuất phát từ tâm nghịch đảo.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3: Ảnh của đường tròn đi qua tâm O qua phép nghịch đảo">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh.* Giả sử $O$ là tâm nghịch đảo, $A$ là điểm của đường tròn đã cho đối xứng với $O$ qua tâm của đường tròn, $B$ là ảnh của $A$ trong phép nghịch đảo $I(O;\,k)$.

Gọi $M$ là một điểm bất kỳ của đường tròn. Muốn cho điểm $N$ của đường thẳng $OM$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,k)$ điều kiện cần và đủ là:

$$\overline{ON}\cdot\overline{OM} = k = \overline{OB}\cdot\overline{OA}$$

tức là bốn điểm $N, M, A, B$ ở trên cùng một đường tròn, tức là: $\widehat{OBN} = \widehat{OMA} = 1\text{ vuông}$. Vậy quỹ tích của $N$ là đường thẳng đi qua $B$ và vuông góc với đường kính $OBA$.

**Định lý 4.** Qua một phép nghịch đảo, một đường tròn không đi qua tâm biến thành một đường tròn.

*Chứng minh.* Giả sử $O$ là tâm nghịch đảo, $M$ là một điểm bất kỳ của đường tròn $(C)$, $p = \overline{OM}\cdot\overline{ON}$ là phương tích của điểm $O$ đối với đường tròn $(C)$; ảnh của đường tròn $(C)$ trong phép nghịch đảo $I(O;\,p)$ chính là đường tròn $(C)$.

Nếu $M'$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,k)$ thì ta có:

$$\overline{OM'}\cdot\overline{OM} = k.$$

Ta suy ra:

$$\frac{\overline{OM'}}{\overline{ON}} = \frac{k}{p}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4: Ảnh của đường tròn không đi qua tâm O qua phép nghịch đảo">
  <figcaption>Hình 4</figcaption>
</figure>

tức là $M'$ là ảnh của $N$ trong phép vị tự tâm $O$, tỉ số $k/p$. Đảo lại, nếu $M'$ là ảnh của $N$ trong phép vị tự tâm $O$, tỉ số $k/p$ thì ta có:

$$\frac{\overline{OM'}}{\overline{ON}} = \frac{k}{p},$$

do đó

$$\frac{\overline{OM'}\cdot\overline{OM}}{\overline{ON}\cdot\overline{OM}} = \frac{k}{p},$$

vậy

$$\overline{OM'}\cdot\overline{OM} = k,$$

tức là $M'$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,k)$. Vậy ảnh của đường tròn $(C)$ trong phép nghịch đảo $I(O;\,k)$ là ảnh của đường tròn $(C)$ trong phép vị tự tâm $O$, tỉ số $k/p$, tức là một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5: Minh họa bài toán mở đầu với đường thẳng Delta và đường tròn (C) đi qua O">
  <figcaption>Hình 5</figcaption>
</figure>

Ta hãy trở lại bài toán nêu từ đầu.

1) Ta có: $\overline{OM}\cdot\overline{ON} = 1$ và $O, M, N$ thẳng hàng. Vậy $N$ là ảnh của $M$ trong phép nghịch đảo $I(O;\,1)$. Theo định lý 2 quỹ tích của $N$ là đường tròn $(C)$ đi qua tâm nghịch đảo $O$.

2) Gọi $B, R$ là giao điểm của đường thẳng $OA, OQ$ với đường tròn $(C)$, $S$ là giao điểm của đường thẳng $OP$ với đường thẳng $\Delta$, $F$ là giao điểm của đường thẳng $PQ$ với đường tròn $(C)$ (hình 6).

Ta hãy xét phép nghịch đảo $I(O;\,1)$ biến đường thẳng $\Delta$ thành đường tròn $(C)$:

- $B$ là ảnh của $A$,
- $R$ là ảnh của $Q$,
- $P$ là ảnh của $S$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6: Chứng minh đường thẳng PQ luôn đi qua điểm cố định F trên (C)">
  <figcaption>Hình 6</figcaption>
</figure>

Trong phép nghịch đảo đó, ảnh của đường tròn $(D)$ đi qua tâm nghịch đảo $O$ là đường thẳng $BRS$.

Vì $\overline{OB}\cdot\overline{OA} = \overline{OR}\cdot\overline{OQ} = \overline{OP}\cdot\overline{OS} = 1$ nên tứ giác $RQSP$ nội tiếp, từ đó ta suy ra $\widehat{P} = \widehat{R}$ vì vậy $\widehat{OF} = \widehat{OB}$ (tức cung $OF$ bằng cung $OB$). Ta thấy $F$ là một điểm cố định, vì $B$ là một điểm cố định. Muốn xác định điểm $F$ ta chỉ việc lấy giao điểm khác $B$ của đường tròn $(C)$ với đường tròn tâm $O$ bán kính $OB$.

Ta cũng thấy rằng $BF \parallel \Delta$ vì $\widehat{B} = \widehat{A}$ do:

- $\widehat{B} = \widehat{P}$ góc nội tiếp trong đường tròn $(C)$,
- $\widehat{P} = \widehat{R}$ trong tứ giác nội tiếp $RQSP$,
- $\widehat{R} = \widehat{A}$ trong tứ giác nội tiếp $BAQR$.

---

Các bạn học sinh lớp 8 có thể vận dụng phép nghịch đảo để giải các bài toán sau đây (các bài toán này các bạn cũng có thể chỉ dùng các kiến thức được học ở lớp 8 để giải).

**Bài 1.** Cho ba điểm $A, B, C$ trên một đường thẳng. Qua $A, B$ và một điểm $E$ biến thiên của đường trung trực $\Delta$ của $AB$ ta dựng một đường tròn. Đường thẳng $CE$ cắt đường tròn đó ở $M$. Tìm quỹ tích của $M$ khi $E$ chạy trên $\Delta$.

**Bài 2.** Cho ba điểm cố định $A, B, C$ trên một đường thẳng. Một đường tròn biến thiên tiếp xúc với đường thẳng $ABC$ tại điểm $C$. Tiếp tuyến thứ hai xuất phát từ $A$ chạm đường tròn ở điểm $T$. Đường thẳng $BT$ cắt đường tròn đó ở $M$. Tìm quỹ tích của $M$.

**Bài 3.** Cho một đường tròn $(O)$ cố định, tâm $O$, và một đường kính $AB$ biến thiên của đường tròn đó. $P$ là một điểm cố định của mặt phẳng. Gọi $A', B'$ là giao điểm của các đường thẳng $PA, PB$ với đường tròn $(O)$. Chứng minh rằng:

1) Đường thẳng $A'B'$ đi qua một điểm cố định.

2) Đường tròn $(PA'B')$ cũng đi qua một điểm cố định thứ hai.

## Sơ lược cách giải các bài toán đã nêu

### Bài 1

a) Ta thấy điều kiện cần và đủ để $4$ điểm $A, B, M, E$ cùng nằm trên một đường tròn là:

$$\overline{CM}\cdot\overline{CE} = \overline{CA}\cdot\overline{CB}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h7.svg' | relative_url }}" alt="Hình 7: Sơ lược cách giải Bài 1">
  <figcaption>Hình 7</figcaption>
</figure>

Vậy, quỹ tích của $M$ là ảnh của $\Delta$ trong phép nghịch đảo $I(C;\,k)$ với $k = \overline{CA}\cdot\overline{CB}$. Đó là đường tròn đường kính $CD$, sao cho $\overline{CD}\cdot\overline{CI} = k$ (hình 7).

b) Có thể chứng minh trực tiếp như sau. Nối $FM$, đường này cắt $AB$ ở $D$.

Ta có: $\widehat{FME} = 1\text{ vuông}$, tức là $\widehat{DMC} = 1\text{ vuông}$.

$$\overline{CD}\cdot\overline{CI} = \overline{CM}\cdot\overline{CE} \qquad (\text{vì tứ giác } IDME \text{ nội tiếp}),$$

$$\overline{CB}\cdot\overline{CA} = \overline{CM}\cdot\overline{CE} \qquad (\text{vì tứ giác } ABME \text{ nội tiếp}).$$

Ta suy ra: $\overline{CD}\cdot\overline{CI} = \overline{CB}\cdot\overline{CA}$, vậy $D$ là một điểm cố định (có thể chứng minh rằng $D$ là liên hợp điều hòa của $C$ đối với $A, B$).

Như vậy, $M$ nằm trên đường tròn đường kính $CD$, xác định bởi $\overline{CD}\cdot\overline{CI} = \overline{CB}\cdot\overline{CA}$.

Đảo lại, trên đường tròn đó, lấy một điểm $M$ bất kỳ. Nối $CM$, đường này cắt $\Delta$ ở $E$.

Ta có:

$$\overline{CD}\cdot\overline{CI} = \overline{CM}\cdot\overline{CE} \qquad (\text{vì tứ giác } IDME \text{ nội tiếp}).$$

Vậy $\overline{CB}\cdot\overline{CA} = \overline{CM}\cdot\overline{CE}$, điều này chứng tỏ $A, B, M, E$ cùng nằm trên một đường tròn.

Ta suy ra quỹ tích của $M$ là đường tròn đường kính $CD$, sao cho $\overline{CD}\cdot\overline{CI} = \overline{CB}\cdot\overline{CA}$ ($C, D$ là vị trí giới hạn của $M$ khi $E$ xa ra $\infty$ hay dần tới $I$ trên $\Delta$).

### Bài 2

a) Ta thấy điều kiện cần và đủ để $AT$ tiếp xúc với đường tròn $(C)$ là:

$$\overline{BM}\cdot\overline{BT} = \overline{BC}^2, \qquad AT = AC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h8.svg' | relative_url }}" alt="Hình 8: Sơ lược cách giải Bài 2">
  <figcaption>Hình 8</figcaption>
</figure>

Ta thấy quỹ tích của $T$ là đường tròn $(A)$ tâm $A$, bán kính $AC$ và quỹ tích của $M$ là ảnh của đường tròn $(A)$ trong phép nghịch đảo $I(B;\,\overline{BC}^2)$. Đó là đường tròn đường kính $CD$. $D$ là một điểm trên đường thẳng $ABC$ được xác định bởi: $\overline{BD}\cdot\overline{BC'} = \overline{BC}^2$ ($C'$ là điểm đối xứng của $C$ đối với điểm $A$).

b) Có thể chứng minh trực tiếp như sau. Nối $ME$, đường này cắt $AB$ ở $D$.

Ta có:

- $\widehat{CME} = 1\text{ vuông}$, tức là $\widehat{CMD} = 1\text{ vuông}$.
- $\widehat{C'} = \widehat{C}$ (góc nhọn có cạnh tương ứng vuông góc: $CE \perp C'C$; $C'T \perp CE$ vì tam giác $C'TC$ có trung tuyến $AT$ bằng nửa cạnh $C'C$ là tam giác vuông).
- $\widehat{C} = \widehat{M}$ (góc nội tiếp trong đường tròn $(C)$ cùng chắn một cung $TE$).

Ta suy ra: $\widehat{C'} = \widehat{M}$, tức là tứ giác $C'TMD$ nội tiếp.

Vậy: $\overline{BD}\cdot\overline{BC'} = \overline{BM}\cdot\overline{BT}$.

Mặt khác, $\overline{BM}\cdot\overline{BT} = \overline{BC}^2$.

Do đó: $\overline{BD}\cdot\overline{BC'} = \overline{BC}^2$, vậy $D$ là một điểm cố định. Như vậy, $M$ nằm trên đường tròn đường kính $CD$ mà $D$ được xác định bởi $\overline{BD}\cdot\overline{BC'} = \overline{BC}^2$.

Đảo lại, trên đường tròn đó lấy một điểm $M$ bất kỳ, nối $BM$, rồi trên $BM$ lấy điểm $T$ sao cho:

$$\overline{BM}\cdot\overline{BT} = \overline{BC}^2.$$

Đi ngược lại phần chứng minh thuận, dễ dàng chứng minh được rằng $C, M, T$ nằm trên đường tròn $(C)$ tiếp xúc với $ABC$ ở $C$ và $AT$ tiếp xúc với $(C)$.

Ta suy ra quỹ tích của $M$ là đường tròn đường kính $CD$ xác định như trên ($C, D$ là vị trí giới hạn của $M$).

### Bài 3

a) Ta xét đường tròn đi qua $P$ và $A, B$, và gọi $Q$ là giao điểm của $PO$ với đường tròn.

Ta có:

$$\overline{OP}\cdot\overline{OQ} = \overline{OA}\cdot\overline{OB}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-04-h9.svg' | relative_url }}" alt="Hình 9: Sơ lược cách giải Bài 3">
  <figcaption>Hình 9</figcaption>
</figure>

tức là $\overline{OP}\cdot\overline{OQ} = -R^2$ ($R$ là bán kính của đường tròn $O$ đã cho).

Như vậy đường tròn $PAB$ đi qua một điểm cố định thứ hai là $Q$ ($Q$ nằm trên $OP$ và được xác định bởi $\overline{OP}\cdot\overline{OQ} = -R^2$).

Ta xét phép nghịch đảo $I(P;\,k)$, $k$ là phương tích của điểm $P$ đối với đường tròn $(O)$:

$$\overline{PA}\cdot\overline{PA'} = \overline{PB}\cdot\overline{PB'} = k.$$

Trong phép nghịch đảo này, ảnh của đường tròn $(PAB)$ là đường thẳng $A'B'$ và ảnh của đường tròn $(PA'B')$ là đường thẳng $AB$. Vậy ta suy ra:

- $A'B'$ đi qua điểm cố định $H$ là ảnh của $Q$ trong phép nghịch đảo $I(P;\,k)$.
- Đường tròn $(PA'B')$ đi qua điểm cố định $J$ là ảnh của $O$ trong phép nghịch đảo $I(P;\,k)$.

b) Có thể chứng minh trực tiếp như sau.

Ta có:

- $\widehat{A'} = \widehat{B}$ (vì tứ giác $A'B'BA$ nội tiếp),
- $\widehat{B} = \widehat{Q}$ (góc nội tiếp trong đường tròn $PAB$ cùng chắn cung $PA$).

Vậy, $\widehat{A'} = \widehat{Q}$, từ đó suy ra tứ giác $A'HQA$ nội tiếp và:

$$\overline{PH}\cdot\overline{PQ} = \overline{PA'}\cdot\overline{PA} = k.$$

Ta cũng có:

- $\widehat{B'} = \widehat{A}$ (vì tứ giác $A'B'BA$ nội tiếp),
- $\widehat{B'} = \widehat{J}$ (góc nội tiếp trong đường tròn $PA'B'$ cùng chắn cung $PA'$).

Vậy: $\widehat{J} = \widehat{A}$, từ đó suy ra tứ giác $A'JOA$ nội tiếp và:

$$\overline{PJ}\cdot\overline{PO} = \overline{PA'}\cdot\overline{PA} = k.$$
