---
layout: thtt_article
title: "Đi tìm những bài toán thú vị từ một bài toán quen thuộc"
slug: "01-di-tim-nhung-bai-toan-thu-vi-tu-mot-bai-toan-quen-thuoc"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Văn Chung (GV THCS Cẩm Vũ, Cẩm Giàng, Hải Dương)"
issue: 382
month: "04"
year: 2009
magazine_pages: "1–2, 5"
pages: "1–2, 5"
lang: vi
permalink: /thtt/382/01-di-tim-nhung-bai-toan-thu-vi-tu-mot-bai-toan-quen-thuoc/
---

Khi giải xong mỗi bài toán các bạn học sinh thường làm gì? Đa số các bạn thường bằng lòng với những gì mình đã làm được. Thực ra học như thế là chưa hiệu quả. Bài viết này tập trung *Đi tìm những bài toán thú vị từ một bài toán quen thuộc*. Ta bắt đầu từ một bài toán sau.

### Bài toán 1

*Hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$. Lần lượt kẻ các đường kính $AC, AD$ của $(O)$ và $(O')$. Chứng minh rằng ba điểm $C, B, D$ thẳng hàng.*

**Lời giải.** (Hình 1). Do $AC$ là đường kính của $(O)$ nên $\widehat{ABC} = 90^\circ$. Tương tự do $AD$ là đường kính của $(O')$ nên $\widehat{ABD} = 90^\circ$. Do đó $\widehat{CBD} = \widehat{CBA} + \widehat{ABD} = 180^\circ$ hay ba điểm $C, B, D$ thẳng hàng. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hai đường tròn (O) và (O') cắt nhau tại A, B với các đường kính AC, AD">
  <figcaption>Hình 1</figcaption>
</figure>

Tiếp tục khai thác bài toán trên: Giả sử $CA$ cắt $(O')$ tại $E$, $DA$ cắt $(O)$ tại $F$ (Hình 1). Khi đó $CE, DF$ là các đường cao của tam giác $ACD$. Mặt khác từ Bài toán 1 suy ra $AB$ là đường cao từ $A$ của $\triangle ACD$. Vậy ba đường thẳng $CF, BA, DE$ đồng quy. Ta có các bài toán sau (đều giữ các giả thiết của Bài toán 1).

### Bài toán 1.1

*Giả sử $CA$ cắt đường tròn $(O')$ tại $E$, $DA$ cắt đường tròn $(O)$ tại $F$. Chứng minh ba đường thẳng $CF, BA, DE$ đồng quy.*

- Ta có $\widehat{CFD} = \widehat{CED} = 90^\circ$ nên tứ giác $CDEF$ nội tiếp đường tròn $\Rightarrow \widehat{FCA} = \widehat{FDE}$ $(1)$. Theo tính chất góc nội tiếp và góc ở tâm cùng chắn một cung có:

$$\widehat{FOA} = 2\widehat{FCA} = 2\widehat{FBA}; \qquad \widehat{EO'A} = 2\widehat{EDA} = 2\widehat{EBA}. \qquad (2), (3)$$

Từ $(1), (2), (3)$ suy ra $\widehat{EOF} = \widehat{EBF} = \widehat{EO'F}$. Vậy các điểm $F, O, B, O', E$ cùng thuộc một đường tròn.

### Bài toán 1.2

*Với giả thiết như ở Bài toán 1.1, chứng minh rằng các điểm $F, O, B, O', E$ cùng thuộc một đường tròn.*

- Theo trên có $C, F, E, D$ cùng thuộc một đường tròn, do đó $\triangle AFE \sim \triangle ACD$. Gọi $G, I$ lần lượt là trung điểm của $FE, CD$ (Hình 2), ta có

$$\frac{FA}{AC} = \frac{FE}{CD} = \frac{2FG}{2CI} = \frac{FG}{CI}.$$

Suy ra $\triangle AFG \sim \triangle ACI$. Từ đó (lưu ý $FI = CI$) ta có bài toán sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trung điểm G của FE và I của CD">
  <figcaption>Hình 2</figcaption>
</figure>

### Bài toán 1.3

*Gọi $G, I$ lần lượt là trung điểm $FE, CD$. Chứng minh rằng $FG \cdot AI = FI \cdot AG$.*

### Bài toán 1.4

*Giả sử $CA$ cắt $(O')$ tại $E$, $DA$ cắt $(O)$ tại $F$. Gọi $K$ là giao điểm của $CF$ và $DE$. Chứng minh rằng các đường tròn ngoại tiếp các tam giác $ACD, ADK, ACK$ bằng nhau.*

**Lời giải.** (Hình 3). Gọi $O_1, O_2, O_3$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $ACD, ADK, ACK$. Ta có $\widehat{AO_2 D} = 2\widehat{AKD}$, $\widehat{AO_1 D} = 2\widehat{ACD}$. Lại có $\widehat{AKD} = \widehat{ACD}$ (cùng phụ với $\widehat{CDK}$), do đó $\widehat{AO_1 D} = \widehat{AO_2 D}$, suy ra $\triangle AO_1 D = \triangle AO_2 D$ (g.c.g), dẫn đến $O_1 A = O_2 A$. Tương tự $O_3 A = O_1 A = O_2 A$. Vậy các đường tròn ngoại tiếp các tam giác $ACD, ADK, ACK$ bằng nhau. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Các đường tròn ngoại tiếp tam giác ACD, ADK, ACK bằng nhau">
  <figcaption>Hình 3</figcaption>
</figure>

### Bài toán 1.5

*Gọi $I$ là trung điểm của $CD$. Chứng minh rằng tứ giác $OIBO'$ nội tiếp trong một đường tròn.*

*(Hướng dẫn — Hình 4):* Tứ giác $AOIO'$ là hình bình hành nên $\widehat{OAO'} = \widehat{OIO'}$. Lại có $\widehat{OAO'} = \widehat{OBO'}$, dẫn đến $\widehat{OIO'} = \widehat{OBO'}$, suy ra $OIBO'$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tứ giác OIBO' nội tiếp">
  <figcaption>Hình 4</figcaption>
</figure>

### Bài toán 1.6

*Gọi $P$ là giao điểm của tia $AI$ với đường tròn $(O)$. Đường thẳng $d$ qua $A$ vuông góc với $AI$ cắt đường tròn $(O')$ tại $Q$. Chứng minh rằng $CP = AQ$.*

**Lời giải.** Giả sử $d$ cắt $(O)$ tại điểm thứ hai $G$ (Hình 5). Do $\widehat{GAP} = \widehat{CPA} = \widehat{CGA} = 90^\circ$ nên tứ giác $CPAG$ là hình chữ nhật, suy ra $CP = GA$ $(4)$. Mặt khác, tứ giác $CGQD$ là hình thang vuông và có $IA \parallel CG \parallel QD$. Do $I$ là trung điểm của $CD$, suy ra $A$ là trung điểm của cạnh $GQ$ hay $AG = AQ$ $(5)$. Từ $(4)$ và $(5)$ có đpcm. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Chứng minh CP = AQ">
  <figcaption>Hình 5</figcaption>
</figure>

### Bài toán 1.7 (Bài toán đảo của Bài toán 1)

*Hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$. Đường thẳng $d$ qua $B$ và vuông góc với $AB$ cắt $(O)$ và $(O')$ lần lượt tại $C, D$. Chứng minh rằng ba điểm $A, C, O$ thẳng hàng.* (Bạn đọc tự chứng minh).

### Bài toán 1.8

*Hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$. Đường thẳng $d$ đi qua $B$ lần lượt cắt $(O)$ và $(O')$ tại $C$ và $D$. Xác định vị trí $d$ để chu vi tam giác $ACD$ là lớn nhất.*

**Lời giải.** Do $d$ luôn đi qua $B$ nên $\triangle ACD$ có $\widehat{ACB} = \dfrac{1}{2}\widehat{AOB}$ và $\widehat{ADC} = \dfrac{1}{2}\widehat{AO'B}$ (không đổi). Tam giác $ACD$ có các góc không đổi nên chu vi lớn nhất khi và chỉ khi $AC$ lớn nhất. Lúc đó $AC$ là đường kính của $(O)$ và $d \perp AB$. $\square$

### Bài toán 1.9

*Hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$. Đường thẳng $d$ qua $B$ cắt $(O)$ và $(O')$ lần lượt tại $C, D$. Tia $CO$ cắt tia $DO'$ tại $E$. Chứng minh rằng các điểm $O, E, A, O'$ cùng thuộc một đường tròn.*

**Lời giải.** Kẻ đường kính $CF$ của $(O)$, kẻ đường kính $DG$ của $(O')$ (Hình 6). Ta có $\widehat{CBF} = \widehat{GBD} = 90^\circ \Rightarrow FB \perp CD, GB \perp CD$, suy ra $F, G, B$ thẳng hàng. Mặt khác $\widehat{FOA} = 2\widehat{FCA} = 2\widehat{FBA}$ và $\widehat{GO'A} = 2\widehat{FBA}$. Suy ra $\widehat{EOA} = \widehat{EO'A}$. Do đó bốn điểm $E, O, O', A$ cùng thuộc một đường tròn. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/01-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bốn điểm E, O, O', A cùng thuộc một đường tròn">
  <figcaption>Hình 6</figcaption>
</figure>

### Bài toán 1.10 (Bài toán tổng hợp dành cho bạn đọc)

*Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$. Kẻ đường kính $AC, AD$ lần lượt của $(O)$ và $(O')$. Giả sử $CA$ cắt $(O')$ tại $E$, $DA$ cắt $(O)$ tại $F$, $CF$ cắt $DE$ tại $K$. Các điểm $I, M, N, P$ lần lượt là trung điểm của $CD, KD, KC, KA$.*

1) Chứng minh rằng các điểm $B, I, O, N, F, P, M, E, O'$ cùng thuộc một đường tròn.
2) Giả sử $AB = R\sqrt{2}$ và $O_1, O_2$ lần lượt là tâm đường tròn ngoại tiếp tam giác $ADK, ACD$. Chứng minh rằng tứ giác $AODO_2$ là hình vuông.
3) Đường tròn ngoại tiếp tam giác $BDF$ cắt $CE$ tại $P$, đường tròn ngoại tiếp tam giác $BCE$ cắt $DF$ tại $Q$. Chứng minh rằng tam giác $KPQ$ là tam giác cân.
