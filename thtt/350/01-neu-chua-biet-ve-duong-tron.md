---
layout: thtt_article
title: "Nếu chưa biết về đường tròn..."
slug: "01-neu-chua-biet-ve-duong-tron"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (GV THCS Hồng Bàng, Hải Phòng)"
issue: 350
month: "08"
year: 2006
magazine_pages: "1–2, 11"
pages: "1–2, 11"
lang: vi
permalink: /thtt/350/01-neu-chua-biet-ve-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Khi chưa học các kiến thức về đường tròn (góc nội tiếp, tứ giác nội tiếp, tứ giác ngoại tiếp...), ta vẫn có thể chứng minh nhiều tính chất kinh điển bằng tam giác cân, tam giác đồng dạng và tính chất đường phân giác, đường trung trực.

### Bài toán 1 (Đặc trưng tứ giác nội tiếp)

*Chứng minh rằng một tứ giác lồi có hai góc đối bù nhau khi và chỉ khi tồn tại một điểm cách đều bốn đỉnh của tứ giác.*

**Chứng minh.**
a) Giả sử tứ giác $ABCD$ có $\widehat{A} + \widehat{C} = \widehat{B} + \widehat{D} = 180^\circ$. Không mất tính tổng quát giả sử $\widehat{B} \ge \widehat{A}$.
- Nếu $\widehat{B} = \widehat{A}$ thì $\widehat{C} = \widehat{D}$, tứ giác là hình thang cân nên kết luận hiển nhiên đúng.
- Nếu $\widehat{B} > \widehat{A}$ thì $\widehat{C} > \widehat{D}$. Dựng điểm $M$ sao cho $\widehat{MBA} = \widehat{A}$ và $\widehat{MCD} = \widehat{D}$; các tia $BM, CM$ cắt $AD$ lần lượt tại $P, N$. Khi đó $\widehat{B_1} = \widehat{C_1}$ nên $\triangle MBC$ cân tại $M$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh tồn tại tâm O cách đều bốn đỉnh tứ giác ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

Từ ba tam giác cân $BMC, ABP, CDN$, các đường trung trực của $AB, BC, CD$ chính là ba đường phân giác trong của $\triangle MNP$, nên chúng đồng quy tại $O$ và ta có $OA = OB = OC = OD$. (Khi $M \equiv N \equiv P$ thì ngay lập tức $MA = MB = MC = MD$.)

b) Ngược lại, giả sử $OA = OB = OC = OD$. Với $O$ nằm trong tứ giác (Hình 2; các vị trí khác chứng minh tương tự):

$$\widehat{B_1} = 90^\circ - \frac{\widehat{O_1}}{2}, \quad \widehat{B_2} = 90^\circ - \frac{\widehat{O_2}}{2}, \quad \widehat{D_1} = 90^\circ - \frac{\widehat{O_3}}{2}, \quad \widehat{D_2} = 90^\circ - \frac{\widehat{O_4}}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác ABCD có OA = OB = OC = OD">
  <figcaption>Hình 2</figcaption>
</figure>

Cộng lại ta được $\widehat{B} + \widehat{D} = 360^\circ - \dfrac{1}{2}(\widehat{O_1} + \widehat{O_2} + \widehat{O_3} + \widehat{O_4}) = 180^\circ = \widehat{A} + \widehat{C}$. $\square$

### Bài toán 2 (Đặc trưng tứ giác ngoại tiếp)

*Chứng minh rằng một tứ giác lồi có tổng hai cạnh đối bằng nhau khi và chỉ khi tồn tại một điểm cách đều bốn cạnh của tứ giác.*

**Chứng minh.**
a) Giả sử $AB + CD = AD + BC$ và không mất tính tổng quát $AB \ge BC$. Nếu $AB > BC$ thì $AD > CD$; lấy $M \in AB$ sao cho $BM = BC$ và $N \in AD$ sao cho $DN = DC$, suy ra $AM = AN$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tứ giác ngoại tiếp ABCD và điểm I cách đều bốn cạnh">
  <figcaption>Hình 3</figcaption>
</figure>

Từ ba tam giác cân $AMN, BMC, DCN$, các phân giác của $\widehat{A}, \widehat{B}, \widehat{D}$ chính là ba đường trung trực của $\triangle CMN$, nên đồng quy tại $I$; điểm $I$ cách đều bốn cạnh tứ giác. (Nếu $AB = BC, AD = CD$ thì $I$ là giao điểm của $BD$ với phân giác góc $\widehat{A}$.)

b) Ngược lại, nếu $I$ cách đều bốn cạnh thì $I$ là giao điểm bốn đường phân giác trong, từ đó dễ dàng suy ra $AB + CD = AD + BC$. $\square$

### Bài toán 3

*Cho tứ giác lồi $ABCD$. Chứng minh tứ giác có hai góc đối bù nhau khi và chỉ khi $\widehat{ACB} = \widehat{ADB}$.*

**Chứng minh.** Nếu $BC \parallel AD$, cả hai điều kiện đều tương đương với $ABCD$ là hình thang cân. Giả sử $BC$ và $AD$ cắt nhau tại $O$ với $B$ nằm giữa $O$ và $C$ (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Giao điểm O của hai đường thẳng BC và AD">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có chuỗi tương đương:

$$\widehat{ABC} + \widehat{ADC} = 180^\circ \Leftrightarrow \widehat{B_1} = \widehat{ADC} \Leftrightarrow \triangle OAB \sim \triangle OCD \text{ (g.g.)}$$

$$\Leftrightarrow \frac{OA}{OC} = \frac{OB}{OD} \Leftrightarrow \triangle OAC \sim \triangle OBD \Leftrightarrow \widehat{ACB} = \widehat{ADB}. \quad \square$$

*Chú ý:* Từ $\widehat{ACB} = \widehat{ADB}$ suy ra ngay $\widehat{BAC} = \widehat{BDC}$, $\widehat{CBD} = \widehat{CAD}$, $\widehat{ABD} = \widehat{ACD}$.

### Bài toán 4 (Định lí Ptôlêmê)

*Chứng minh rằng nếu tứ giác $ABCD$ có hai góc đối bù nhau thì $AB \cdot CD + AD \cdot BC = AC \cdot BD$.*

**Chứng minh.** Theo Bài toán 3 có $\widehat{BAC} = \widehat{BDC}$ và $\widehat{BCA} = \widehat{BDA}$. Trên $AC$ lấy điểm $K$ sao cho $\widehat{ABK} = \widehat{DBC}$ (Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Chứng minh định lí Ptôlêmê">
  <figcaption>Hình 5</figcaption>
</figure>

- $\triangle ABK \sim \triangle DBC$ (g.g.) $\Rightarrow \dfrac{AB}{BD} = \dfrac{AK}{CD} \Rightarrow AB \cdot CD = BD \cdot AK \quad (1)$.
- $\triangle ABD \sim \triangle KBC$ (g.g.) $\Rightarrow AD \cdot BC = BD \cdot KC \quad (2)$.

Cộng $(1)$ và $(2)$ theo vế thu được $AB \cdot CD + AD \cdot BC = BD(AK + KC) = AC \cdot BD$. $\square$

### Bài toán 5 (Đường thẳng Simson)

*Cho tứ giác $ABCD$ có hai góc đối bù nhau. Hạ $DA_1, DB_1, DC_1$ lần lượt vuông góc với $BC, CA, AB$. Chứng minh $A_1, B_1, C_1$ thẳng hàng.*

**Chứng minh.** Xét bố trí như Hình 6 (các trường hợp khác tương tự).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6 — Đường thẳng Simson đi qua A1, B1, C1">
  <figcaption>Hình 6</figcaption>
</figure>

Từ hai tam giác vuông $AC_1K$ và $DB_1K$ suy ra $\widehat{C_1AK} = \widehat{B_1DK}$, theo Bài toán 3 tứ giác $AC_1B_1D$ có hai góc đối bù nhau nên $\widehat{BAD} + \widehat{C_1B_1D} = 180^\circ \quad (3)$.

Từ $\widehat{BAD} + \widehat{BCD} = 180^\circ$ suy ra $\widehat{BAD} = \widehat{DCA_1} \quad (4)$. Mặt khác tứ giác $CA_1DB_1$ có $\widehat{CB_1D} = \widehat{CA_1D} = 90^\circ$ nên theo Bài toán 3 có $\widehat{DB_1A_1} = \widehat{DCA_1} \quad (5)$.

Từ $(3), (4), (5)$ suy ra $\widehat{C_1B_1D} + \widehat{DB_1A_1} = 180^\circ$, tức $A_1, B_1, C_1$ thẳng hàng. $\square$

### Bài toán 6

*Cho hình bình hành $ABCD$. Lấy điểm $M$ ngoài hình bình hành nhưng trong góc $\widehat{ABC}$ sao cho $\widehat{MAD} = \widehat{MCD}$. Chứng minh $\widehat{AMB} = \widehat{CMD}$.*

**Chứng minh.** Dựng hình bình hành $CDMN$ (Hình 7), suy ra $ABNM$ cũng là hình bình hành và $\triangle BCN = \triangle ADM$ (c.c.c.).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/thcs-hinh-7.svg' | relative_url }}" alt="Hình 7 — Hình bình hành ABCD và điểm M thỏa mãn góc MAD = góc MCD">
  <figcaption>Hình 7</figcaption>
</figure>

Do đó $\widehat{B_1} = \widehat{A_1} = \widehat{C_1} = \widehat{M_1}$ (so le trong). Theo Bài toán 3, từ $\widehat{B_1} = \widehat{M_1}$ suy ra $\widehat{CNB} = \widehat{CMB}$, mà $\widehat{CNB} = \widehat{DMA}$ nên $\widehat{CMB} = \widehat{DMA}$, hay $\widehat{CMD} = \widehat{BMA}$. $\square$
