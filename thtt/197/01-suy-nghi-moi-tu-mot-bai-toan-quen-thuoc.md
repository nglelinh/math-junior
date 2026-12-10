---
layout: thtt_article
title: "Suy nghĩ mới từ một bài toán quen thuộc"
slug: "01-suy-nghi-moi-tu-mot-bai-toan-quen-thuoc"
section: "Dành cho các bạn PTCS"
author: "Nguyễn Minh Hà"
issue: 197
month: 11
year: 1993
magazine_pages: "1–2"
lang: vi
permalink: /thtt/197/01-suy-nghi-moi-tu-mot-bai-toan-quen-thuoc/
---

Có một bài toán hình học rất đơn giản và quen thuộc:

**Bài toán 1:** *Cho đường thẳng $d$ và hai điểm $A, B$ nằm về một phía của nó. Tìm trên $d$ điểm $M$ sao cho $(MA + MB)$ nhỏ nhất.*

Bài toán 1 là bài toán hay. Nó có ý nghĩa thực tế. Ngoài ra, nhờ kết quả của BT1 cũng như nhờ cách giải BT1 người ta có thể giải được những bài toán hay hơn, khó hơn. Đó là những bài toán sau.

**Bài toán 2:** *Cho góc nhọn $xOy$; $M$ là một điểm trong góc đó. Tìm trên $Ox, Oy$ các điểm $A, B$ sao cho chu vi $\triangle MAB$ nhỏ nhất.*

**Bài toán 3:** *Cho tam giác nhọn $ABC$. Tìm trên $BC, CA, AB$ các điểm $X, Y, Z$ sao cho chu vi $\triangle XYZ$ nhỏ nhất.*

**Bài toán 4:** *Cho hình chữ nhật $ABCD$. $M$ là điểm đã cho trên $AB$. Tìm trên $BC, CD, DA$ các điểm $N, P, Q$ sao cho chu vi tứ giác $MNPQ$ nhỏ nhất.*

Bài toán 1 cùng với các bài toán 2, 3, 4 tạo thành nhóm bốn bài toán quen thuộc và «bền vững» trong hình học sơ cấp. Nói đến một trong bốn bài người ta nghĩ ngay đến ba bài còn lại. Chúng thường đặt cạnh nhau trong các bài giảng về hình học sơ cấp cho các học sinh chuyên toán phổ thông cơ sở.

Có lẽ vì sự đơn giản của BT1 cũng như sự «bền vững» của nhóm bốn bài 1, 2, 3, 4 nên không mấy ai nghĩ rằng BT1 còn có thể được phát triển theo một hướng khác mà những kết quả nhận được cũng có ý nghĩa và sâu sắc không kém gì 2, 3, 4. Bài viết này xin giới thiệu những kết quả như vậy.

---

### Bài toán 5

*Cho tứ giác $ABCD$. $M$ là một điểm thuộc $CD$. Chứng minh rằng:*

$$MA + MB < \max\{CA + CB;\; DA + DB\}.^{(*)}$$

> $^{(*)}$ $\max\{X, Y\}$ chỉ giá trị lớn nhất trong hai số $X, Y$.

**Giải:** Gọi $A'$ là điểm đối xứng của $A$ qua $CD$. Vì $M$ thuộc đoạn $CD$ nên:

$$\begin{bmatrix} M \text{ thuộc } \triangle A'BC \\ M \text{ thuộc } \triangle A'BD \end{bmatrix} \implies \begin{bmatrix} MA' + MB < CA' + CB \\ MA' + MB < DA' + DB \end{bmatrix}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-01-bai5.svg' | relative_url }}" alt="Hình Bài toán 5: Tứ giác ABCD, M thuộc CD và điểm A' đối xứng A qua CD">
  <figcaption>Hình Bài toán 5</figcaption>
</figure>

$$\implies \begin{bmatrix} MA + MB < CA + CB \\ MA + MB < DA + DB \end{bmatrix} \implies MA + MB < \max\{CA + CB;\; DA + DB\}.$$

---

### Bài toán 6

*Cho hình chữ nhật $ABCD$. $M$ là một điểm thuộc hình chữ nhật. Chứng minh rằng:*

$$MA + MB + MC + MD < AB + AC + AD.$$

**Giải:** Qua $M$ kẻ đường thẳng song song với $AD$. Đường thẳng này theo thứ tự cắt $AB, CD$ tại $I, J$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-01-bai6.svg' | relative_url }}" alt="Hình Bài toán 6: Hình chữ nhật ABCD, điểm M bên trong và đường thẳng IJ song song AD">
  <figcaption>Hình Bài toán 6</figcaption>
</figure>

Áp dụng bài toán 5 cho hình chữ nhật $AIJD$ ta có:

$$MA + MD < \max\{IA + ID;\; JA + JD\} \implies MA + MD < IA + ID \quad (\text{vì } IA + ID = JA + JD).$$

Tương tự như vậy đối với hình chữ nhật $BIJC$ ta có:

$$MB + MC < IB + IC.$$

Từ đó suy ra:

$$MA + MB + MC + MD < IA + IB + IC + ID \implies MA + MB + MC + MD < AB + IC + ID.$$

Áp dụng bài toán 5 cho hình chữ nhật $ABCD$ ta có:

$$IC + ID < \max\{AC + AD;\; BC + BD\} \implies IC + ID < AC + AD \quad (\text{vì } AC + AD = BC + BD).$$

Vậy ta có:

$$MA + MB + MC + MD < AB + AC + AD.$$

---

### Bài toán 7

*Cho tứ giác $ABCD$. $M$ là một điểm trong tứ giác. Đặt:*

$$\begin{aligned}
d_A &= AB + AC + AD, \\
d_B &= BC + BD + BA, \\
d_C &= CD + CA + CB, \\
d_D &= DA + DB + DC.
\end{aligned}$$

*Chứng minh rằng:*

$$MA + MB + MC + MD < \max\{d_A;\; d_B;\; d_C;\; d_D\}.$$

**Giải:** Kéo dài $AM$ một đoạn $MB'$ bằng $MB$. Qua $M$ kẻ đường trung trực của $BB'$. Đường này theo thứ tự cắt $BC, AD$ tại $I, J$. Có thể xảy ra một trong ba trường hợp (H. 1), (H. 2), (H. 3). Vì trong các trường hợp (H. 2), (H. 3) bài toán 7 được chứng minh tương tự nhưng đơn giản hơn trong trường hợp (H. 1) nên ở đây ta chỉ chứng minh bài toán 7 trong trường hợp (H. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-01-bai7-h1.svg' | relative_url }}" alt="Bài toán 7 — Hình 1">
  <figcaption>H. 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-01-bai7-h2.svg' | relative_url }}" alt="Bài toán 7 — Hình 2">
  <figcaption>H. 2</figcaption>
</figure>

Không mất tính tổng quát giả sử rằng:

$$IC + ID = \max\{IC + ID;\; JC + JD\}.$$

Áp dụng bài toán 5 cho tứ giác $CIJD$ ta có:

$$MC + MD < IC + ID.$$

Lại có:

$$MA + MB = MA + MB' = AB' < IA + IB' = IA + IB.$$

Vậy:

$$MA + MB + MC + MD < IA + IB + IC + ID = IA + ID + BC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-01-bai7-h3.svg' | relative_url }}" alt="Bài toán 7 — Hình 3">
  <figcaption>H. 3</figcaption>
</figure>

Áp dụng bài toán 5 cho tứ giác $ABCD$ ta có:

$$IA + ID < \max\{CA + CD;\; BA + BD\}.$$

Vậy:

$$\begin{aligned}
MA + MB + MC + MD &< \max\{CA + CD;\; BA + BD\} + BC \\
&= \max\{BC + BD + BA;\; CD + CA + CB\} \\
&= \max\{d_B;\; d_C\} \\
&\leqslant \max\{d_A;\; d_B;\; d_C;\; d_D\} \quad (\text{đpcm}).
\end{aligned}$$

Trên đây là một vài suy nghĩ mới về bài toán 1. Hãy thử suy nghĩ tiếp đi. Biết đâu chúng ta lại có thể tìm thêm được những kết quả lí thú từ bài toán 1.
