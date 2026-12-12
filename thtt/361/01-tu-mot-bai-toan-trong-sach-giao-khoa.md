---
layout: thtt_article
title: "Từ một bài toán trong sách giáo khoa"
slug: "01-tu-mot-bai-toan-trong-sach-giao-khoa"
section: "Dành cho Trung học cơ sở"
author: "Phạm Đức Hòe (GV trường THCS Nguyễn Lương Bằng, Thanh Miện, Hải Dương)"
issue: 361
month: "07"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/361/01-tu-mot-bai-toan-trong-sach-giao-khoa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong Sách giáo khoa Hình học 9 tập hai trang 105 có bài toán số 9, nội dung như sau:

### Bài toán 1

*Cho tam giác $ABC$ vuông ở $A$. Trên cạnh $AC$ lấy một điểm $M$ và vẽ đường tròn $\mathcal{C}_1$ đường kính $MC$. Đường thẳng $BM$ cắt $\mathcal{C}_1$ tại $D$. Đường thẳng $DA$ cắt $\mathcal{C}_1$ tại $S$. Chứng minh rằng:*
*a) $ABCD$ là tứ giác nội tiếp.*
*b) $CA$ là tia phân giác của góc $SCB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Trường hợp S nằm trên cung nhỏ MD">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**

a) Do tam giác $ABC$ vuông tại $A$ nên

$$\widehat{BAC} = 90^\circ \qquad (1)$$

$D$ nằm trên đường tròn $\mathcal{C}_1$ nên

$$\widehat{BDC} = 90^\circ \qquad (2)$$

Từ (1) và (2) suy ra tứ giác $ABCD$ nội tiếp đường tròn $\mathcal{C}_0$ đường kính $BC$.

b) Ta có

$$\widehat{BCA} = \widehat{BDA} \quad (\text{góc nội tiếp cùng chắn } \widehat{AB} \text{ của } \mathcal{C}_0) \qquad (3)$$

Xét ba trường hợp:

- **Trường hợp $S$ nằm trên cung nhỏ $\widehat{MD}$ (h. 1).** Xét đường tròn $(\mathcal{C}_1)$:

$$\widehat{MDS} = \widehat{MCS} \quad (\text{cùng chắn } \widehat{MS}) \qquad (4)$$

Từ (3) và (4) suy ra $\widehat{BCA} = \widehat{MCS}$.

- **Trường hợp $D$ nằm trên cung nhỏ $\widehat{MS}$ (h. 2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp D nằm trên cung nhỏ MS">
  <figcaption>Hình 2</figcaption>
</figure>

Xét đường tròn $(\mathcal{C}_1)$:

$$\widehat{MDA} = \widehat{MCS} \quad (\text{cùng bù với } \widehat{MDS}) \qquad (5)$$

Từ (3) và (5) suy ra $\widehat{BCA} = \widehat{MCS}$.

- **Trường hợp $D$ trùng với $S$.** Khi đó $AD$ là tiếp tuyến của đường tròn $(\mathcal{C}_1)$. Ta có $\widehat{BCA} = \widehat{BDA} = \widehat{MCS}$. $\square$

Khi giải câu b) nhiều bạn thường chỉ xét một trường hợp (tùy thuộc vào hình vẽ ra). Hơn nữa chắc ít bạn đặt được các câu hỏi: Vị trí của điểm $M$ thế nào để điểm $D$ nằm trên cung nhỏ $\widehat{MS}$? Điểm $S$ nằm trên cung nhỏ $\widehat{MD}$? Điểm $S$ trùng với $D$?

### Bài toán 2

*Cho tam giác $ABC$ vuông tại $A$. Điểm $M$ di động trên cạnh $AC$, vẽ đường tròn $\mathcal{C}_1$ đường kính $MC$, $BM$ cắt $\mathcal{C}_1$ tại $D$, đường thẳng $AD$ cắt $\mathcal{C}_1$ tại $S$. Xác định vị trí của điểm $M$ trên cạnh $AC$ để:*
*a) Điểm $S$ nằm trên cung nhỏ $\widehat{MD}$.*
*b) Điểm $D$ nằm trên cung nhỏ $\widehat{MS}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Vị trí điểm M trên cạnh AC">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.**

a) *(h. 3)* $S$ thuộc cung nhỏ $\widehat{MD}$ khi và chỉ khi $\widehat{MOS} < \widehat{MOD}$. Do hai tam giác $OMS$ và $OSD$ đều cân tại $O$ nên suy ra

$$\widehat{OMS} > \widehat{OMD} \iff \widehat{OMS} > \widehat{AMB} \qquad (6)$$

Nếu gọi giao điểm của $\mathcal{C}_1$ với $BC$ là $I$ thì $\widehat{MIC} = 90^\circ$ dẫn đến tứ giác $ABIM$ nội tiếp được, nên

$$\widehat{ABC} = \widehat{IMC} \quad (\text{cùng bù với } \widehat{AMI}) \qquad (7)$$

Lại do $\widehat{ICM} = \widehat{MCS}$ (bài toán 1 câu b) và $MC$ là đường kính của đường tròn $\mathcal{C}_1$ nên $I$ và $S$ đối xứng nhau qua $MC$, có

$$\widehat{IMC} = \widehat{CMS} \qquad (8)$$

Từ (7) và (8) dẫn đến

$$\widehat{OMS} = \widehat{ABC} \qquad (9)$$

Từ (6) và (9) suy ra

$$\widehat{ABC} > 90^\circ - \widehat{ABM} \iff 90^\circ - \widehat{ACB} > 90^\circ - \widehat{ABM} \iff \widehat{ABM} < \widehat{ACB}.$$

b) Lập luận tương tự ta có kết quả $D$ thuộc cung nhỏ $\widehat{MS}$ khi và chỉ khi $\widehat{ABM} > \widehat{ACB}$. Vì $M$ thuộc cạnh $AC$ nên cần có điều kiện $AC > AB$. $\square$

Từ bài toán 2 dẫn đến suy nghĩ: Khi nào hai điểm $S$ và $D$ trùng nhau? Từ đó ta có bài toán sau.

### Bài toán 3

*Cho tam giác $ABC$ vuông tại $A$. Điểm $M$ thuộc cạnh $AC$, vẽ đường tròn $\mathcal{C}_1$ đường kính $MC$, $BM$ cắt $\mathcal{C}_1$ tại $D$. Xác định vị trí của điểm $M$ trên cạnh $AC$ để $AD$ là tiếp tuyến của đường tròn $\mathcal{C}_1$.*

**Lời giải.** Lập luận tương tự bài toán 2 ta thấy $AD$ là tiếp tuyến của đường tròn $\mathcal{C}_1$ khi và chỉ khi $\widehat{ABM} = \widehat{ACB}$. Để cho $M$ thuộc cạnh $AC$ nên cần có điều kiện $AC > AB$. $\square$

Đến đây ta thấy đáng phải suy nghĩ về vị trí của điểm $M$. Do điểm $M$ có thể thay đổi trên cạnh $AC$ nên nhiều điểm khác cũng thay đổi theo. Các bạn hãy quan sát tia $AI$, nó thay đổi nên giao điểm $K$ của nó với đường tròn $\mathcal{C}_1$ cũng thay đổi theo. Dẫn ta đến bài toán sau.

### Bài toán 4

*Cho tam giác $ABC$ vuông tại $A$. Điểm $M$ thay đổi trên cạnh $AC$. Dựng đường tròn $\mathcal{C}_1$ đường kính $CM$. Gọi giao điểm của $BC$ với đường tròn $\mathcal{C}_1$ là $I$, giao điểm của $AI$ với đường tròn $\mathcal{C}_1$ là $K$. Tìm tập hợp điểm $K$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Quỹ tích điểm K trên đường tròn đường kính B'C">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải** *(h. 4).* Do hai tia $AI$ và $AS$ đối xứng nhau qua đường kính $MC$ của đường tròn $\mathcal{C}_1$ và $A$ thuộc đường thẳng $MC$ nên ta dễ dàng chứng minh được $K$ và $D$ đối xứng nhau qua $AC$.

Do $\widehat{BDC} = 90^\circ$ nên có thể chỉ ra được quỹ tích điểm $D$ khi $M$ chuyển động trên cạnh $AC$ là cung nhỏ $\widehat{AC}$ của đường tròn đường kính $BC$.

Từ đó ta dự đoán quỹ tích điểm $K$ khi $M$ chuyển động trên cạnh $AC$ là hình đối xứng với cung nhỏ $\widehat{AC}$ qua cạnh $AC$. Quỹ tích này là một cung tròn của đường tròn $\mathcal{C}_2$ đối xứng với đường tròn đường kính $BC$ qua cạnh $AC$. Từ đó ta xác định được đường tròn $\mathcal{C}_2$ như sau:

- Lấy $B'$ đối xứng với $B$ qua cạnh $AC$;
- Dựng đường tròn $\mathcal{C}_2$ đường kính $B'C$.

Sử dụng kết quả của các bài tập trên ta dễ dàng chứng minh được $B', M, K$ thẳng hàng suy ra $\widehat{B'KC} = \widehat{MKC} = 90^\circ$.

Vậy quỹ tích điểm $K$ khi $M$ chuyển động trên cạnh $AC$ là cung nhỏ $\widehat{AC}$ của đường tròn đường kính $B'C$. $\square$

Như vậy nếu quan sát tốt, nghiên cứu kĩ thì chỉ từ một bài tập trong sách giáo khoa, chúng ta có thể khai thác được nhiều kết quả thú vị. Chúc các bạn gặt hái được nhiều kết quả.
