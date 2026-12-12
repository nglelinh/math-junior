---
layout: thtt_article
title: "Hai đường đẳng giác – Hai điểm đẳng giác"
slug: "08-hai-duong-dang-giac-hai-diem-dang-giac"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà – Lưu Công Đông (GV THPT chuyên ĐHSP Hà Nội)"
issue: 521
month: 11
year: 2020
magazine_pages: "31–40"
pages: "31–40"
lang: vi
permalink: /thtt/521/08-hai-duong-dang-giac-hai-diem-dang-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bài viết giới thiệu hai khái niệm cơ bản và quan trọng của hình học phẳng: *hai đường đẳng giác* và *hai điểm đẳng giác*, cùng các định lý nền tảng và những ứng dụng tiêu biểu trong các bài toán hình học olympic.

### 1. Hai đường đẳng giác

**Định nghĩa 1.** Cho bốn đường thẳng $a, b, c, d$ đồng quy tại $O$. Khi đó hai đường thẳng $c, d$ được gọi là *đẳng giác* đối với hai đường thẳng $a, b$ nếu một trong các điều kiện tương đương sau xảy ra (h.1):
- (a) $(a, c) \equiv -(b, d) \pmod{\pi}$;
- (b) $(a, c) \equiv (d, b) \pmod{\pi}$;
- (c) $(c, a) \equiv -(d, b) \pmod{\pi}$;
- (d) $(c, a) \equiv (b, d) \pmod{\pi}$.

Thay cho cách viết hai đường thẳng $OM, ON$ đẳng giác đối với $a, b$ (cắt nhau tại $O$), ta viết hai điểm $M, N$ đẳng giác đối với cặp đường thẳng $(a, b)$ (h.2). Quan hệ đẳng giác có tính đối xứng: $(c, d)$ đẳng giác đối với $(a, b)$ khi và chỉ khi $(a, b)$ đẳng giác đối với $(c, d)$. Trong bài viết này, $a, b, c, d$ luôn đôi một phân biệt và đường tròn ngoại tiếp $\Delta ABC$ được ký hiệu gọn là $(ABC)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h01.svg' | relative_url }}" alt="Hình 1: Bốn đường thẳng đồng quy a, b, c, d tại O">
  <figcaption>Hình 1 (h.1)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h02.svg' | relative_url }}" alt="Hình 2: Hai điểm M, N đẳng giác đối với (a, b)">
  <figcaption>Hình 2 (h.2)</figcaption>
</figure>

### 2. Các thí dụ cơ bản về hai đường đẳng giác

**Thí dụ 1.** *Cho $\Delta ABC$, $O$ là tâm đường tròn ngoại tiếp, $D$ là hình chiếu của $A$ trên $BC$. Khi đó $O, D$ đẳng giác đối với $AB, AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h03.svg' | relative_url }}" alt="Hình 3: Tâm ngoại tiếp O và chân đường cao D đẳng giác đối với AB, AC">
  <figcaption>Hình 3 (h.3)</figcaption>
</figure>

*Chứng minh.* Gọi $E$ là giao điểm thứ hai của $AO$ với $(ABC)$ (h.3). Vì $AB \perp BE$ và $AD \perp BC$, ta có:
$$(AB, AD) \equiv (BE, BC) \equiv (AE, AC) \equiv (AO, AC) \pmod{\pi}.$$
Vậy $O, D$ đẳng giác đối với $AB, AC$.

**Thí dụ 2.** *Cho tứ giác điều hòa $ABCD$, $M$ là trung điểm của $BD$. Khi đó $C, M$ đẳng giác đối với $AB, AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h04.svg' | relative_url }}" alt="Hình 4: Tứ giác điều hòa ABCD và trung điểm M của BD">
  <figcaption>Hình 4 (h.4)</figcaption>
</figure>

*Chứng minh.* (h.4) Dễ thấy $(\overrightarrow{BA}, \overrightarrow{BM}) \equiv (\overrightarrow{BA}, \overrightarrow{BD}) \equiv (\overrightarrow{CA}, \overrightarrow{CD}) \pmod{2\pi}$. Theo định lý Ptolemy và tính chất tứ giác điều hòa ($AB\cdot CD = AD\cdot CB$):
$$AC \cdot BM = \frac{1}{2} AC \cdot BD = \frac{1}{2}(AB\cdot CD + AD\cdot CB) = AB\cdot CD \Rightarrow \frac{BA}{BM} = \frac{CA}{CD}.$$
Vậy $\Delta ABM$ và $\Delta ACD$ đồng dạng cùng hướng, suy ra $(AB, AM) \equiv (AC, AD) \pmod{\pi}$, tức $C, M$ đẳng giác đối với $AB, AD$.

**Thí dụ 3.** *Cho tam giác $ABC$, $O, N$ theo thứ tự là tâm đường tròn ngoại tiếp và tâm đường tròn Euler, $K$ là tâm đường tròn $(OBC)$. Khi đó $N, K$ đẳng giác đối với $AB, AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h05.svg' | relative_url }}" alt="Hình 5: Tâm Euler N và tâm K của (OBC) đẳng giác đối với AB, AC">
  <figcaption>Hình 5 (h.5)</figcaption>
</figure>

*Chứng minh.* Gọi $H$ là trực tâm $\Delta ABC$, $L$ là điểm đối xứng của $O$ qua $BC$, $S$ là giao điểm hai tiếp tuyến tại $B, C$ của $(O)$, $M$ là trung điểm $BC$, và $P, Q$ là giao điểm của $SO$ với $(O)$ (h.5). Ta có $\overrightarrow{AH} = 2\overrightarrow{OM} = \overrightarrow{OL}$ nên $AOLH$ là hình bình hành; vì $N$ là trung điểm $OH$ nên $AN \equiv AL$ (1).

Các điểm $S, O, P, Q, K, L, M$ cùng nằm trên một đường thẳng và $AP \perp AQ$ (2). Hơn nữa:
$$OP^2 = OB^2 = \overline{OM}\cdot\overline{OS} = (2\overline{OM})\cdot\left(\frac{1}{2}\overline{OS}\right) = \overline{OL}\cdot\overline{OK}.$$
Do $O$ là trung điểm $PQ$, theo hệ thức Newton suy ra $A(KLPQ) = (KLPQ) = -1$ (3). Từ (1), (2), (3) có $(AN, AP) \equiv (AL, AP) \equiv (AP, AK) \pmod{\pi}$. Kết hợp $(AP, AB) \equiv (AC, AP) \pmod{\pi}$ suy ra $(AN, AB) \equiv (AC, AK) \pmod{\pi}$, tức $N, K$ đẳng giác đối với $AB, AC$.

### 3. Các kết quả cơ bản về hai đường đẳng giác

**Định lý 1.** *Cho hai tam giác $ABC, AB'C'$ đồng dạng ngược hướng và các điểm $D \in BC,\; D' \in B'C'$. Khi đó $D, D'$ đẳng giác đối với $AB, AB'$ khi và chỉ khi $\dfrac{\overline{DB}}{\overline{DC}} = \dfrac{\overline{D'B'}}{\overline{D'C'}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h06.svg' | relative_url }}" alt="Hình 6: Hai tam giác đồng dạng ngược hướng ABC và AB'C'">
  <figcaption>Hình 6 (h.6)</figcaption>
</figure>

*Chứng minh.* (h.6) Tồn tại đường thẳng $\Delta$ đi qua $A$ và phép vị tự đối xứng $H_A^k \circ R_\Delta$ biến $B, C$ thành $B', C'$ (1).
- *Điều kiện cần:* Nếu $D, D'$ đẳng giác đối với $AB, AB'$ thì $(AD, \Delta) \equiv (AD, AB) + (AB, \Delta) \equiv -(AD', AB') - (AB', \Delta) \equiv -(AD', \Delta) \pmod{\pi}$, nên $H_A^k \circ R_\Delta$ biến đường thẳng $AD$ thành $AD'$, và biến $BC$ thành $B'C'$, do đó biến $D = AD \cap BC$ thành $D' = AD' \cap B'C'$. Từ đó $\dfrac{\overline{DB}}{\overline{DC}} = \dfrac{\overline{D'B'}}{\overline{D'C'}}$.
- *Điều kiện đủ:* Ngược lại, từ $\dfrac{\overline{DB}}{\overline{DC}} = \dfrac{\overline{D'B'}}{\overline{D'C'}}$ suy ra $H_A^k \circ R_\Delta(D) = D'$, nên $\Delta ABD$ và $\Delta AB'D'$ đồng dạng ngược hướng, suy ra $(AB, AD) \equiv -(AB', AD') \pmod{\pi}$.

**Định lý 2.** *Cho $\Delta ABC$ và các điểm $D, E \in BC$. Khi đó ba mệnh đề sau tương đương:*
- *(a) $D, E$ đẳng giác đối với $AB, AC$.*
- *(b) $\dfrac{\overline{DB}}{\overline{DC}}\cdot\dfrac{\overline{EB}}{\overline{EC}} = \dfrac{AB^2}{AC^2}$.*
- *(c) Đường tròn $(ADE)$ tiếp xúc với đường tròn $(ABC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h07.svg' | relative_url }}" alt="Hình 7: Định lý 2 về hai điểm đẳng giác D, E trên BC">
  <figcaption>Hình 7 (h.7)</figcaption>
</figure>

*Chứng minh.* Qua $B$ kẻ đường thẳng song song với $AC$ cắt $AD, AE$ lần lượt tại $P, Q$; gọi $K$ là giao điểm của $BC$ với tiếp tuyến tại $A$ của $(ABC)$ (h.7).
- *(a) $\Leftrightarrow$ (b):* $(AB, AD) \equiv (AE, AC) \pmod{\pi} \Leftrightarrow (AB, AD) \equiv (AQ, BQ) \pmod{\pi} \Leftrightarrow BA$ tiếp xúc $(APQ) \Leftrightarrow BA^2 = \overline{BP}\cdot\overline{BQ} \Leftrightarrow \dfrac{AB^2}{AC^2} = \dfrac{\overline{BP}}{\overline{AC}}\cdot\dfrac{\overline{BQ}}{\overline{AC}} = \dfrac{\overline{DB}}{\overline{DC}}\cdot\dfrac{\overline{EB}}{\overline{EC}}$.
- *(c) $\Leftrightarrow$ (a):* $(ADE)$ tiếp xúc $(ABC)$ $\Leftrightarrow AK$ tiếp xúc $(ADE)$ $\Leftrightarrow (AK, AD) \equiv (EA, ED) \pmod{\pi} \Leftrightarrow (AK, AB) + (AB, AD) \equiv (EA, ED) \pmod{\pi} \Leftrightarrow (CA, CB) + (AB, AD) \equiv (EA, ED) \pmod{\pi} \Leftrightarrow (AB, AD) \equiv (AE, AC) \pmod{\pi}$.

**Định lý 3.** *Cho hai đường thẳng $a, b$ cắt nhau tại $O$ và hai điểm $A, B$ khác $O$, $M$ là trung điểm $AB$. Gọi $E, F$ là hình chiếu của $A$ trên $a, b$. Ba mệnh đề sau tương đương:*
- *(a) $A, B$ đẳng giác đối với $a, b$.*
- *(b) $EF \perp OB$.*
- *(c) $ME = MF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h08.svg' | relative_url }}" alt="Hình 8: Định lý 3 về hình chiếu E, F của A trên a, b">
  <figcaption>Hình 8 (h.8)</figcaption>
</figure>

*Chứng minh.* Gọi $N$ là trung điểm $OA$ (h.8). Ta có $O, A, E, F$ đồng viên (1), $NE = \dfrac{1}{2}OA = NF$ (2) và $MN \parallel OB$ (3).
- *(a) $\Rightarrow$ (b):* $(EF, OB) \equiv (EF, OF) + (OF, OB) \equiv (EA, OA) + (OA, OE) \equiv (EA, OE) \equiv \dfrac{\pi}{2} \pmod{\pi} \Rightarrow EF \perp OB$.
- *(b) $\Rightarrow$ (a):* $(a, OA) \equiv (OE, AE) + (EA, OA) \equiv \dfrac{\pi}{2} + (EF, OF) \equiv (OB, EF) + (EF, OF) \equiv (OB, OF) \equiv (OB, b) \pmod{\pi}$.
- *(b) $\Leftrightarrow$ (c):* Vì $MN \parallel OB$ và $NE = NF$, nên $EF \perp OB \Leftrightarrow MN \perp EF \Leftrightarrow ME = MF$.

**Định lý 4.** *Cho hai đường thẳng $a, b$ cắt nhau tại $O$ và hai điểm $A, B$ khác $O$. Gọi $M, N$ là hình chiếu của $A$ trên $a, b$; $P, Q$ là hình chiếu của $B$ trên $a, b$. Khi đó $A, B$ đẳng giác đối với $a, b$ khi và chỉ khi $M, N, P, Q$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h09.svg' | relative_url }}" alt="Hình 9: Định lý 4 về bốn hình chiếu M, N, P, Q đồng viên">
  <figcaption>Hình 9 (h.9)</figcaption>
</figure>

*Chứng minh.* (h.9)
- *Điều kiện cần:* Do $O, A, M, N$ đồng viên và $O, B, P, Q$ đồng viên; từ $(OA, OM) \equiv -(OB, OP) \pmod{\pi}$ và $\widehat{OMA} = \widehat{OQB} = \dfrac{\pi}{2}$ suy ra $\Delta OAM$ và $\Delta OBQ$ đồng dạng ngược hướng. Suy ra $(NQ, NM) \equiv (NO, NM) \equiv (AO, AM) \equiv -(BO, BQ) \equiv (BQ, BO) \equiv (PQ, PO) \equiv (PQ, PM) \pmod{\pi}$, nên $M, N, P, Q$ đồng viên.
- *Điều kiện đủ:* Gọi $S, U, V$ là trung điểm $AB, MP, NQ$. Do $AM \parallel BP \perp MP$ và $AN \parallel BQ \perp NQ$, theo định lý Thales đảo thì $SU, SV$ lần lượt là trung trực của $MP, NQ$. Vậy $S$ là tâm đường tròn $(MNPQ)$, suy ra $SM = SN$. Theo Định lý 3, $A, B$ đẳng giác đối với $a, b$.

### 4. Hai điểm đẳng giác

**Định nghĩa 2.** Hai điểm $M, N$ được gọi là *đẳng giác đối với $\Delta ABC$* (hay $M$ là điểm đẳng giác của $N$ đối với $\Delta ABC$) nếu $M, N$ đẳng giác đối với cả ba cặp đường thẳng $(AB, AC),\; (BC, BA),\; (CA, CB)$.

### 5. Các thí dụ cơ bản về hai điểm đẳng giác

- **Thí dụ 4.** Tâm đường tròn ngoại tiếp $O$ và trực tâm $H$ của $\Delta ABC$ là hai điểm đẳng giác đối với tam giác *(hệ quả trực tiếp của Thí dụ 1)*.
- **Thí dụ 5.** Trọng tâm $G$ và điểm Lemoine $L$ của $\Delta ABC$ là hai điểm đẳng giác đối với tam giác *(hệ quả trực tiếp của Thí dụ 2)*.
- **Thí dụ 6.** *Cho $\Delta ABC$, $(O)$ là đường tròn ngoại tiếp, $N$ là tâm đường tròn Euler, $X, Y, Z$ lần lượt là tâm các đường tròn $(OBC), (OCA), (OAB)$. Chứng minh:*
  - *a) Nếu $N \notin (O)$ thì $AX, BY, CZ$ đồng quy tại điểm đẳng giác của $N$ đối với $\Delta ABC$.*
  - *b) Nếu $N \in (O)$ thì $AX, BY, CZ$ đôi một song song.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h10.svg' | relative_url }}" alt="Hình 10: Thí dụ 6 về các đường thẳng AX, BY, CZ">
  <figcaption>Hình 10 (h.10)</figcaption>
</figure>

*Chứng minh.* (h.10) Gọi $U, V, W$ là hình chiếu và $U', V', W'$ là điểm đối xứng của $N$ qua $BC, CA, AB$. Khi đó $U', V', W'$ là ảnh của $U, V, W$ qua phép vị tự $H_N^2$ (1). Theo Thí dụ 3 và Định lý 3, $AX \perp VW,\; BY \perp WU,\; CZ \perp UV$, suy ra $AX \perp V'W',\; BY \perp W'U',\; CZ \perp U'V'$. Mặt khác $AV' = AN = AW'$, tương tự với $B, C$, nên $AX, BY, CZ$ lần lượt là trung trực của $V'W', W'U', U'V'$ (2).
- a) Nếu $N \notin (O)$ thì theo đường thẳng Simson, $U, V, W$ không thẳng hàng $\Rightarrow U', V', W'$ không thẳng hàng, nên $AX, BY, CZ$ đồng quy tại tâm $K$ của $(U'V'W')$; theo Thí dụ 3, $K$ đẳng giác với $N$ đối với $\Delta ABC$.
- b) Nếu $N \in (O)$ thì $U, V, W$ thẳng hàng $\Rightarrow U', V', W'$ thẳng hàng $\Rightarrow AX \parallel BY \parallel CZ$.

### 6. Các kết quả cơ bản về hai điểm đẳng giác

**Định lý 5.** *Nếu $M, N$ đẳng giác đối với hai trong ba cặp cạnh $(AB, AC), (BC, BA), (CA, CB)$ của $\Delta ABC$ thì $M, N$ đẳng giác đối với $\Delta ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h11.svg' | relative_url }}" alt="Hình 11: Định lý 5 về tiêu chuẩn nhận biết hai điểm đẳng giác">
  <figcaption>Hình 11 (h.11)</figcaption>
</figure>

*Chứng minh.* (h.11) Giả sử $M, N$ đẳng giác đối với $(AB, AC)$ và $(BC, BA)$. Gọi $X, Y, Z$ là hình chiếu của $M$ trên $BC, CA, AB$ và $O$ là trung điểm $MN$. Theo Định lý 3, $OY = OZ$ và $OZ = OX$, suy ra $OX = OY$. Lại theo Định lý 3, $M, N$ đẳng giác đối với $(CA, CB)$.

**Định lý 6.** *Cho $M, M'$ đẳng giác đối với $\Delta ABC$. Gọi $X, X';\; Y, Y';\; Z, Z'$ lần lượt là hình chiếu của $M, M'$ trên $BC, CA, AB$. Khi đó sáu điểm $X, X', Y, Y', Z, Z'$ cùng thuộc một đường tròn có tâm là trung điểm $O$ của $MM'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h12.svg' | relative_url }}" alt="Hình 12: Định lý 6 về đường tròn hình chiếu chung của M và M'">
  <figcaption>Hình 12 (h.12)</figcaption>
</figure>

*Chứng minh.* (h.12) Theo Định lý 3, $OX = OY = OZ$ và $OX' = OY' = OZ'$. Vì $O$ nằm trên trung trực của $XX'$ nên $OX = OX'$, suy ra $OX = OX' = OY = OY' = OZ = OZ'$.

**Định lý 7.** *Cho $M, N$ đẳng giác đối với $\Delta ABC$; $A', B', C'$ lần lượt là điểm đối xứng của $M$ qua $BC, CA, AB$. Khi đó $N$ là tâm đường tròn $(A'B'C')$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h13.svg' | relative_url }}" alt="Hình 13: Định lý 7 về đường tròn qua ba điểm đối xứng A', B', C'">
  <figcaption>Hình 13 (h.13)</figcaption>
</figure>

*Chứng minh.* (h.13) Gọi $X, Y, Z$ là hình chiếu của $M$ trên $BC, CA, AB$ và $O$ là trung điểm $MN$. Theo Định lý 3, $OX = OY = OZ$. Vì $OX, OY, OZ$ là các đường trung bình của $\Delta MNA', \Delta MNB', \Delta MNC'$ nên $NA' = NB' = NC'$.

### 7. Một vài bài toán điển hình

**Bài toán 1 (IMO 2004, Bài 5).** *Cho tứ giác lồi $ABCD$. Đường chéo $BD$ không là phân giác các góc $\widehat{ABC}, \widehat{ADC}$. Điểm $P$ nằm trong tứ giác sao cho $\widehat{ABD} = \widehat{CBP}$ và $\widehat{ADB} = \widehat{CDP}$. Chứng minh $ABCD$ nội tiếp khi và chỉ khi $PA = PC$.*

*Bổ đề.* Cho $\Delta ABC$, phân giác $AD$, điểm $M$ bất kỳ; $X, Y, Z$ là điểm đối xứng của $M$ qua $AB, AC, AD$. Khi đó $X, Y$ đối xứng nhau qua $AZ$ (h.14).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h14.svg' | relative_url }}" alt="Hình 14: Bổ đề cho Bài toán 1 (IMO 2004)">
  <figcaption>Hình 14 (h.14)</figcaption>
</figure>

*Chứng minh bổ đề:* $AX = AM = AY$ (1). Hơn nữa $(\overrightarrow{AZ}, \overrightarrow{AX}) \equiv (\overrightarrow{AZ}, \overrightarrow{AC}) + (\overrightarrow{AC}, \overrightarrow{AB}) + (\overrightarrow{AB}, \overrightarrow{AX}) \equiv (\overrightarrow{AB}, \overrightarrow{AM}) + (\overrightarrow{AC}, \overrightarrow{AB}) + (\overrightarrow{AM}, \overrightarrow{AB}) \equiv (\overrightarrow{AC}, \overrightarrow{AB}) \pmod{2\pi}$, và tương tự $(\overrightarrow{AZ}, \overrightarrow{AY}) \equiv (\overrightarrow{AB}, \overrightarrow{AC}) \pmod{2\pi}$, nên $(\overrightarrow{AZ}, \overrightarrow{AX}) \equiv -(\overrightarrow{AZ}, \overrightarrow{AY}) \pmod{2\pi}$ (2). Từ (1) và (2) suy ra $X, Y$ đối xứng qua $AZ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h15.svg' | relative_url }}" alt="Hình 15: Bài toán 1 (IMO 2004 Bài 5)">
  <figcaption>Hình 15 (h.15)</figcaption>
</figure>

*Chứng minh Bài toán 1:* Gọi $X, Y, Z, T$ lần lượt là điểm đối xứng của $P$ qua $BA, BC, DA, DC$ (h.15). Theo bổ đề, $Y, T$ đối xứng với $X, Z$ qua $BD$, nên $XZ = YT$. Lại có $AX = AP = AZ,\; CY = CP = CT$ nên $A, C$ lần lượt là tâm $(PXZ), (PYT)$, do đó:
$$(\overrightarrow{AX}, \overrightarrow{AZ}) \equiv 2(PX, PZ) \equiv 2(AB, AD) \pmod{2\pi}, \quad (\overrightarrow{CY}, \overrightarrow{CT}) \equiv 2(PY, PT) \equiv 2(CB, CD) \pmod{2\pi}.$$
Từ đó chuỗi tương đương: $PA = PC \Leftrightarrow (AX = CY,\; AZ = CT) \Leftrightarrow \Delta AXZ = \Delta CYT \Leftrightarrow \Delta AXZ, \Delta CYT$ bằng nhau cùng hướng (nếu ngược hướng thì $A$ đối xứng $C$ qua $BD$, trái giả thiết $BD$ không là phân giác) $\Leftrightarrow (\overrightarrow{AX}, \overrightarrow{AZ}) \equiv (\overrightarrow{CY}, \overrightarrow{CT}) \pmod{2\pi} \Leftrightarrow (AB, AD) \equiv (CB, CD) \pmod{\pi} \Leftrightarrow ABCD$ nội tiếp.

**Bài toán 2.** *Cho $\Delta ABC$ và hai điểm $X, Y$ đẳng giác đối với $AB, AC$. Đặt $Z = BX \cap CY,\; T = BY \cap CX$. Khi đó $Z, T$ đẳng giác đối với $AB, AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h16.svg' | relative_url }}" alt="Hình 16: Bài toán 2">
  <figcaption>Hình 16 (h.16)</figcaption>
</figure>

*Lời giải.* Gọi $AD$ là phân giác của $\Delta ABC$ (h.16). Ta có các tỉ số kép:
$$A(BCXZ) = C(BAXZ) = C(BATY) = A(BCTY) = A(CBYT).$$
Vì phép đối xứng trục $R_{AD}$ biến $AB, AC, AX$ thành $AC, AB, AY$, nên $R_{AD}$ biến $AZ$ thành $AT$. Vậy $Z, T$ đẳng giác đối với $AB, AC$.

**Bài toán 3.** *Cho $\Delta ABC$, tâm ngoại tiếp $O$ và trực tâm $H$. Đặt $X = BO \cap CH,\; Y = BH \cap CO,\; Z = AX \cap BH,\; T = AY \cap CH$. Chứng minh $X, Y, Z, T$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h17.svg' | relative_url }}" alt="Hình 17: Bài toán 3">
  <figcaption>Hình 17 (h.17)</figcaption>
</figure>

*Lời giải.* (h.17) Theo Thí dụ 4, $O, H$ đẳng giác đối với $\Delta ABC$, nên $X, Y$ đẳng giác đối với $(BA, BC)$ và $(CA, CB)$. Theo Định lý 5, $X, Y$ đẳng giác đối với $(AB, AC)$. Vì $OB = OC$ nên $(BO, BC) + (CO, CB) \equiv 0 \pmod{\pi}$. Khi đó:
$$(XZ, XT) \equiv (AZ, CT) \equiv (AZ, AC) + (CA, CT) \equiv (AB, AY) + (CY, CB)$$
$$\equiv (AB, YB) + (YZ, YT) + (CY, CB) \equiv (BO, BC) + (YZ, YT) + (CO, CB) \equiv (YZ, YT) \pmod{\pi}.$$
Suy ra $X, Y, Z, T$ đồng viên.

**Bài toán 4.** *Cho $\Delta ABC$, tâm ngoại tiếp $O$, đường cao $AD$, trung điểm $M, N$ của $AB, AC$. Đặt $P = OM \cap AD,\; Q = ON \cap AD$, $T$ là tâm đường tròn $(OPQ)$. Chứng minh $AT$ là đường đối trung của $\Delta ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h18.svg' | relative_url }}" alt="Hình 18: Bài toán 4">
  <figcaption>Hình 18 (h.18)</figcaption>
</figure>

*Lời giải.* Gọi $S$ là giao điểm của $BC$ với tiếp tuyến tại $A$ của $(ABC)$, $E$ là giao điểm thứ hai của $AT$ và $(ABC)$ (h.18). Vì $PQ, OQ, OP$ lần lượt vuông góc với $BC, AC, AB$ nên $\Delta OPQ \sim \Delta ABC$ cùng hướng (1), suy ra $AO \perp OT$, tức $OA$ tiếp xúc $(OPQ)$ (2). Từ (1), (2) và $AS$ tiếp xúc $(ABC)$ suy ra $\Delta AOT \sim \Delta SAO$ cùng hướng. Kết hợp $AO \perp SA$ được $AE \equiv AT \perp SO$, nên $SE$ tiếp xúc $(ABC)$, tức $ABEC$ là tứ giác điều hòa. Theo Thí dụ 2, $AT \equiv AE$ là đường đối trung của $\Delta ABC$.

**Bài toán 5.** *Cho $\Delta ABC$, tâm bàng tiếp $I_A$ đối diện đỉnh $A$. Đường thẳng $\Delta$ qua $I_A$ vuông góc $AI_A$ cắt đường thẳng qua $B$ vuông góc $AB$ tại $M$, cắt đường thẳng qua $C$ vuông góc $AC$ tại $N$. Lấy $P, Q \in BC$ sao cho $MP \parallel NQ \parallel AI_A$. Chứng minh $(APQ)$ tiếp xúc $(ABC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h19.svg' | relative_url }}" alt="Hình 19: Bài toán 5">
  <figcaption>Hình 19 (h.19)</figcaption>
</figure>

*Lời giải.* Gọi $I_B, I_C$ là hai tâm bàng tiếp còn lại; $D = AI_A \cap BC,\; S = I_B I_C \cap BC$ (h.19). Ta có $\widehat{I_A A I_B} = \widehat{I_A B I_B} = \widehat{ABM} = \widehat{A I_A M} = 90^\circ$ nên $A, B, I_A, I_B, M$ cùng thuộc đường tròn đường kính $I_A I_B \Rightarrow \widehat{I_A M I_B} = 90^\circ$. Kết hợp $\widehat{I_A MP} = 90^\circ$ suy ra $M, P, I_B$ thẳng hàng; tương tự $N, Q, I_C$ thẳng hàng. Do $PI_B \parallel QI_C \parallel DA$:
$$A(PQDS) = (PQDS) = (I_B I_C AS) = I_A(I_B I_C AS) = I_A(CBDS) = (CBDS) = -1.$$
Vì $AD \perp AS$ nên $AD, AS$ là hai phân giác của góc $(AP, AQ)$ và cũng là hai phân giác của góc $(AB, AC)$. Suy ra $P, Q$ đẳng giác đối với $AB, AC$. Theo Định lý 2, $(APQ)$ tiếp xúc $(ABC)$.

**Bài toán 6.** *Cho tam giác không cân $ABC$; $A', B', C'$ lần lượt là điểm đối xứng của $A, B, C$ qua $BC, CA, AB$; $O, O'$ là tâm các đường tròn $(ABC), (A'B'C')$. Chứng minh các đường tròn $(OAA'), (OBB'), (OCC')$ cùng đi qua một điểm khác $O$ và thuộc $OO'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h20.svg' | relative_url }}" alt="Hình 20: Bài toán 6">
  <figcaption>Hình 20 (h.20)</figcaption>
</figure>

*Lời giải.* Gọi $R$ là bán kính $(ABC)$, $X$ là tâm $(OBC)$, $N$ là tâm Euler, $K$ là điểm đẳng giác của $N$ đối với $\Delta ABC$, $S$ là giao điểm hai tiếp tuyến tại $B, C$ của $(ABC)$, $L$ là điểm đối xứng $O$ qua $BC$, $M$ là trung điểm $BC$, $T$ là giao điểm thứ hai của $(ABC)$ và $(OAA')$; $D, E, F$ là điểm đối xứng của $N$ qua $BC, CA, AB$ (h.20).

Dễ thấy $A, A', O, L$ là hình thang cân ($AA' \parallel OL$), nên $D$ là trung điểm $OA'$, tức $H_O^{1/2}(A') = D$. Tương tự $H_O^{1/2}(B') = E,\; H_O^{1/2}(C') = F$. Theo Thí dụ 6 và Định lý 7, $K$ là tâm $(DEF)$, nên $H_O^{1/2}(O') = K$, hay $K$ là trung điểm $OO'$ (1).

Vì $OS$ là đường kính $(OBC)$ nên $X$ là trung điểm $OS$. Theo Thí dụ 3, $A, K, X$ thẳng hàng (2). Lại có:
$$P_{X/(OAA')} = \overline{XL}\cdot\overline{XO} = XO^2 - \overline{OL}\cdot\overline{OX} = XO^2 - \overline{OM}\cdot\overline{OS} = XO^2 - OB^2 = P_{X/(ABC)},$$
suy ra $A, T, X$ thẳng hàng (3). Từ (2) và (3), $A, K, T$ thẳng hàng, nên $P_{K/(OAA')} = P_{K/(ABC)}$. Tương tự $P_{K/(OAA')} = P_{K/(OBB')} = P_{K/(OCC')}$, nên $OK \equiv OO'$ là trục đẳng phương chung của ba đường tròn $(OAA'), (OBB'), (OCC')$. Vậy chúng có chung một điểm thứ hai $W \in OO'$ ($W \neq O$).

**Bài toán 7.** *Cho $\Delta ABC$, $I, J$ đẳng giác đối với tam giác. Gọi $M, N$ là trung điểm $BC, AJ$; $D, E, F$ là hình chiếu của $I$ trên $BC, CA, AB$; $P = IE \cap DF,\; Q = IF \cap DE$. Chứng minh $MN \perp PQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h21.svg' | relative_url }}" alt="Hình 21: Bài toán 7">
  <figcaption>Hình 21 (h.21)</figcaption>
</figure>

*Lời giải.* Gọi $X = JB \cap AC,\; Y = JC \cap AB$; $Z, T$ là trung điểm $XY, CY$ (h.21). Theo đường thẳng Gauss cho tứ giác toàn phần $ABJCXY$, $M, N, Z$ thẳng hàng (1).

Vì $B, D, I, F$ và $C, D, I, E$ đồng viên nên $(DP, DI) \equiv (DF, DI) \equiv (BF, BI) \equiv (BX, BC) \pmod{\pi}$ và $(IP, ID) \equiv (IE, ID) \equiv (CE, CD) \equiv (CX, CB) \pmod{\pi}$, suy ra $\Delta DPI \sim \Delta BXC$ cùng hướng. Tương tự $\Delta DQI \sim \Delta CYB$ cùng hướng. Do $TZ, TM$ là đường trung bình của $\Delta CYX, \Delta CYB$:
$$\frac{IP}{IQ} = \frac{IP}{ID}\cdot\frac{ID}{IQ} = \frac{CX}{CB}\cdot\frac{BC}{BY} = \frac{CX}{BY} = \frac{TZ}{TM},$$
và $(\overrightarrow{IP}, \overrightarrow{IQ}) \equiv (\overrightarrow{IP}, \overrightarrow{ID}) + (\overrightarrow{ID}, \overrightarrow{IQ}) \equiv (\overrightarrow{CX}, \overrightarrow{CB}) + (\overrightarrow{BC}, \overrightarrow{BY}) \equiv (\overrightarrow{CX}, \overrightarrow{YB}) \equiv (\overrightarrow{TZ}, \overrightarrow{TM}) \pmod{2\pi}$. Suy ra $\Delta IPQ \sim \Delta TZM$ cùng hướng. Kết hợp $AC \parallel TZ$ và $IE \perp AC$ suy ra $(PQ, ZM) \equiv (IP, TZ) \equiv (IE, AC) \equiv \dfrac{\pi}{2} \pmod{\pi}$ (2). Từ (1) và (2) có $PQ \perp MN$.

**Bài toán 8.** *Cho $\Delta ABC$ nội tiếp $(O)$ và điểm $P \notin (O)$. Gọi $U, V, W$ là hình chiếu của $P$ trên $BC, CA, AB$. Các trung trực của $PA, PB, PC$ cắt nhau tạo thành $\Delta XYZ$. Gọi $E, F$ là giao điểm của $(O)$ và $(XYZ)$, $S$ là hình chiếu của $P$ trên $EF$. Chứng minh $S$ là tâm đường tròn $(UVW)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ddg-h22.svg' | relative_url }}" alt="Hình 22: Bài toán 8">
  <figcaption>Hình 22 (h.22)</figcaption>
</figure>

*Lời giải.* Gọi $R$ là bán kính $(O)$, $P'$ là điểm đẳng giác của $P$ đối với $\Delta ABC$, $\Delta X'Y'Z'$ là tam giác tạo bởi trung trực $P'A, P'B, P'C$; $K = XY \cap X'Y',\; L = XZ \cap X'Z'$ (h.22). Ta có $XB = XP = XC$ và $X'B = X'P' = X'C$ (1), nên $O, X, X'$ thẳng hàng. Do $P, P'$ đẳng giác đối với $\Delta ABC$:
$$(BX, BO) \equiv (XB, XO) + (OX, OB) \equiv \frac{1}{2}(\overrightarrow{XB}, \overrightarrow{XC}) + \frac{1}{2}(\overrightarrow{OC}, \overrightarrow{OB})$$
$$\equiv (PB, PC) + (AC, AB) \equiv (CB, P'B) + (P'C, BC) \equiv (P'C, P'B) \equiv (X'X, X'B) \pmod{\pi}.$$
Vậy $OB$ tiếp xúc $(BXX')$, suy ra $\overline{OX}\cdot\overline{OX'} = OB^2 = R^2$. Tương tự $\overline{OX}\cdot\overline{OX'} = \overline{OY}\cdot\overline{OY'} = \overline{OZ}\cdot\overline{OZ'} = R^2$ (2).

Qua phép nghịch đảo $N_O^{R^2}$, $(XYZ)$ biến thành $(X'Y'Z')$ và $(O)$ bất biến, nên $EF$ là trục đẳng phương chung của $(O), (XYZ), (X'Y'Z')$ (3). Từ (2) suy ra $X, X', Y, Y'$ và $X, X', Z, Z'$ đồng viên, nên $P_{K/(XYZ)} = P_{K/(X'Y'Z')}$ và $P_{L/(XYZ)} = P_{L/(X'Y'Z')}$, kéo theo $K, L \in EF$. Vì $KP = KC = KP'$ và $LP = LB = LP'$ nên $P, P'$ đối xứng nhau qua $EF$, tức $S$ là trung điểm $PP'$. Theo Định lý 3, $SU = SV = SW$, nên $S$ là tâm $(UVW)$.

### 8. Một vài bài toán đề nghị

- **Bài 9.** Cho $\Delta ABC$ có tâm ngoại tiếp $O$ và trực tâm $H$. Đặt $P = BO \cap CH,\; Q = BH \cap CO,\; S = OH \cap BC$. Chứng minh tâm đường tròn $(APQ)$ thuộc $AS$.
- **Bài 10.** Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$. Gọi $M, N$ là trung điểm $DE, DF$; $P = BN \cap CM,\; Q = DP \cap EF$. Chứng minh $P, Q$ đẳng giác đối với $AB, AC$.
- **Bài 11.** Cho $\Delta ABC$. Điểm $M$ chạy trên trung trực $BC$; $I_1, I_2$ là tâm đường tròn nội tiếp $\Delta ABM, \Delta ACM$. Chứng minh đường tròn $(AI_1I_2)$ luôn đi qua một điểm cố định.
- **Bài 12.** Cho $\Delta ABC$ nội tiếp $(O)$ và bốn điểm $X, Y, Z, T \in (O)$. Đặt $E = AB \cap XY,\; F = AC \cap ZT$; $M, N, P, Q$ lần lượt là giao điểm của $XZ, YT, XT, YZ$ với $EF$. Giả sử $EF \parallel BC$. Chứng minh $(AM, AN)$ và $(AP, AQ)$ đẳng giác đối với $(AB, AC)$.
- **Bài 13.** Cho $\Delta ABC$ nội tiếp $(O)$, $O'$ là giao điểm hai tiếp tuyến tại $B, C$ của $(O)$, $(O')$ là đường tròn tâm $O'$ đi qua $B, C$. Phân giác góc $\widehat{BAC}$ cắt $(O')$ tại $M$, $OM$ cắt $BC$ tại $P$; $X, Y$ là hình chiếu của $M$ trên $AB, AC$. Chứng minh $\widehat{XPY} = 90^\circ$.
- **Bài 14.** Cho $\Delta ABC$ có $M, N, P$ là trung điểm $BC, CA, AB$, $L$ là điểm Lemoine của $\Delta ABC$, $K$ là điểm đẳng giác của $L$ đối với $\Delta MNP$. Chứng minh $K$ thuộc đường thẳng Euler của $\Delta ABC$.
- **Bài 15.** Cho $\Delta ABC$ và điểm $P$ không thuộc các đường thẳng cạnh. Đặt $A' = AP \cap BC,\; B' = BP \cap CA,\; C' = CP \cap AB$; $Q$ là điểm đẳng giác của $P$ đối với $\Delta ABC$. Chứng minh ảnh đối xứng của $AQ, BQ, CQ$ qua $B'C', C'A', A'B'$ hoặc đồng quy hoặc đôi một song song.
