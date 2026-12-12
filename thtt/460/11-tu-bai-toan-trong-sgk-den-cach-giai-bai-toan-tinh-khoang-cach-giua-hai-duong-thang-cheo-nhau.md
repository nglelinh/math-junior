---
layout: thtt_article
title: "Từ bài toán trong SGK đến cách giải bài toán tính khoảng cách giữa hai đường thẳng chéo nhau"
slug: "11-tu-bai-toan-trong-sgk-den-cach-giai-bai-toan-tinh-khoang-cach-giua-hai-duong-thang-cheo-nhau"
section: "Diễn đàn dạy học Toán"
author: "Lương Cao Vinh"
issue: 460
month: "10"
year: 2015
magazine_pages: "27–30"
pages: "27–30"
lang: vi
permalink: /thtt/460/11-tu-bai-toan-trong-sgk-den-cach-giai-bai-toan-tinh-khoang-cach-giua-hai-duong-thang-cheo-nhau/
---

*LƯƠNG CAO VINH (GV THPT Cộng Hiền, Vĩnh Bảo, Hải Phòng)*

Khai thác các bài toán quen thuộc trong sách giáo khoa và sách bài tập giúp phát triển tư duy sáng tạo cho học sinh và dẫn đến một công thức tổng quát rất hiệu quả cho dạng toán *tính khoảng cách giữa hai đường thẳng chéo nhau*.

## I. Từ hai bài toán trong SGK và SBT đến công thức tính khoảng cách

Trong **SGK Hình học 11 Nâng cao** *(Ví dụ 2, trang 86)* có bài toán: cho tứ diện $ABCD$ với $AB = c,\; CD = c',\; AC = b,\; BD = b',\; BC = a,\; AD = a'$, ta có:

$$\cos(\overrightarrow{BC}, \overrightarrow{DA}) = \frac{c^2 + c'^2 - b^2 - b'^2}{2aa'}.$$

Từ kết quả này, ta thu được **Bài toán 1**:

**Bài toán 1.** Cho tứ diện $ABCD$. Gọi $\alpha$ là góc giữa hai đường thẳng $AB$ và $CD$. Chứng minh rằng:

$$\cos\alpha = \frac{|AD^2 + BC^2 - AC^2 - BD^2|}{2AB \cdot CD}, \qquad \sin\alpha = \sqrt{1 - \left(\frac{AD^2 + BC^2 - AC^2 - BD^2}{2AB \cdot CD}\right)^2}.$$

**Lời giải.** Ta có:

$$\overrightarrow{AB}\cdot\overrightarrow{CD} = \overrightarrow{AB}\cdot(\overrightarrow{AD} - \overrightarrow{AC}) = \frac{1}{2}(AB^2 + AD^2 - BD^2) - \frac{1}{2}(AB^2 + AC^2 - BC^2) = \frac{1}{2}(AD^2 + BC^2 - AC^2 - BD^2).$$

Do đó $\cos(\overrightarrow{AB}, \overrightarrow{CD}) = \dfrac{AD^2 + BC^2 - AC^2 - BD^2}{2AB \cdot CD}$, suy ra biểu thức của $\cos\alpha$ và $\sin\alpha = \sqrt{1 - \cos^2\alpha}$ (vì $\alpha \in (0^\circ; 90^\circ]$).

---

Trong **SBT Hình học 12 Nâng cao** *(Bài 38, trang 10)* có **Bài toán 2**:

**Bài toán 2.** Cho tứ diện $ABCD$. Gọi $d$ là khoảng cách giữa hai đường thẳng $AB$ và $CD$, $\alpha$ là góc giữa hai đường thẳng đó. Chứng minh rằng:

$$V_{ABCD} = \frac{1}{6}\,AB \cdot CD \cdot d \cdot \sin\alpha.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h1.svg' | relative_url }}" alt="Hình 1: Tứ diện ABCD và hình bình hành BECD">
  <figcaption>Hình 1 — Minh họa Bài toán 2.</figcaption>
</figure>

**Lời giải.** Dựng hình bình hành $BECD$ (Hình 1). Ta có:
- $V_{ABCD} = V_{ABCE} = V_{C.ABE} = \dfrac{1}{3}S_{ABE}\cdot d(C, (ABE))$.
- Vì $CD \parallel (ABE)$ nên $d(C, (ABE)) = d(CD, AB) = d$.
- $S_{ABE} = \dfrac{1}{2}AB \cdot BE \sin\widehat{ABE} = \dfrac{1}{2}AB \cdot CD \sin\alpha$.

Kết hợp ba đẳng thức trên ta được $V_{ABCD} = \dfrac{1}{6}\,AB \cdot CD \cdot d \cdot \sin\alpha$.

---

Kết hợp Bài toán 1 và Bài toán 2, ta thu được công thức cốt lõi (**Bài toán 3**):

**Bài toán 3.** Cho khối tứ diện $ABCD$ có thể tích $V$. Khi đó khoảng cách giữa hai đường thẳng chéo nhau $AB$ và $CD$ là:

$$d(AB, CD) = \frac{12V}{\sqrt{4AB^2 \cdot CD^2 - \left(AD^2 + BC^2 - AC^2 - BD^2\right)^2}}.$$

Như vậy, chỉ cần tính được thể tích tứ diện và độ dài các cạnh của nó là ta tính được ngay khoảng cách giữa hai cạnh đối diện mà không cần dựng đoạn vuông góc chung hay hình chiếu phụ.

## II. Các thí dụ áp dụng

### Thí dụ 1 *(Đề thi THPT Quốc gia năm 2015)*
Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$, góc giữa $SC$ và $(ABCD)$ bằng $45^\circ$. Tính theo $a$ thể tích khối chóp $S.ABCD$ và khoảng cách giữa $SB$ và $AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h2.svg' | relative_url }}" alt="Hình 2: Hình chóp S.ABCD">
  <figcaption>Hình 2 — Thí dụ 1.</figcaption>
</figure>

**Lời giải.** Vì $SA \perp (ABCD)$ nên $\widehat{SCA} = 45^\circ \implies SA = AC = a\sqrt{2}$.

- Thể tích: $V_{S.ABCD} = \dfrac{1}{3}SA \cdot S_{ABCD} = \dfrac{a^3\sqrt{2}}{3} \implies V_{S.ABC} = \dfrac{1}{2}V_{S.ABCD} = \dfrac{a^3\sqrt{2}}{6}$.
- Các cạnh của tứ diện $S.ABC$: $AB = BC = a,\; SA = AC = a\sqrt{2},\; SB = a\sqrt{3},\; SC = 2a$.

Áp dụng công thức ở Bài toán 3:

$$d(SB, AC) = \frac{12V_{S.ABC}}{\sqrt{4SB^2 \cdot AC^2 - (SA^2 + BC^2 - SC^2 - AB^2)^2}} = \frac{a\sqrt{10}}{5}.$$

---

### Thí dụ 2 *(Đề thi thử THPT Quốc gia 2015 — THPT chuyên ĐHSP Hà Nội)*
Cho lăng trụ $ABC.A_1B_1C_1$ có các mặt bên là hình vuông cạnh $a$. Gọi $D, E, F$ lần lượt là trung điểm của $BC, A_1C_1, B_1C_1$. Tính $d(DE, A_1F)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h3.svg' | relative_url }}" alt="Hình 3: Lăng trụ đứng ABC.A1B1C1">
  <figcaption>Hình 3 — Thí dụ 2.</figcaption>
</figure>

**Lời giải.** Lăng trụ là lăng trụ đứng đáy tam giác đều cạnh $a$, nên $V_{ABC.A_1B_1C_1} = \dfrac{a^3\sqrt{3}}{4}$. Vì $S_{A_1EF} = \dfrac{1}{4}S_{A_1B_1C_1}$ nên:

$$V_{D.A_1EF} = \frac{1}{12}V_{ABC.A_1B_1C_1} = \frac{a^3\sqrt{3}}{48}.$$

Tính các cạnh của tứ diện $D.A_1EF$: $A_1E = EF = \dfrac{a}{2},\; A_1F = \dfrac{a\sqrt{3}}{2},\; DF = BB_1 = a,\; DA_1 = \sqrt{A_1F^2 + DF^2} = \dfrac{a\sqrt{7}}{2},\; DE = \sqrt{DF^2 + EF^2} = \dfrac{a\sqrt{5}}{2}$. Vậy:

$$d(DE, A_1F) = \frac{12V_{D.A_1EF}}{\sqrt{4DE^2 \cdot A_1F^2 - (DF^2 + A_1E^2 - DA_1^2 - EF^2)^2}} = \frac{a\sqrt{17}}{17}.$$

---

### Thí dụ 3
Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $B'C'$. Tính $d(AN, DM)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h4.svg' | relative_url }}" alt="Hình 4: Hình lập phương ABCD.A'B'C'D'">
  <figcaption>Hình 4 — Thí dụ 3.</figcaption>
</figure>

**Lời giải.** Xét tứ diện $AMND$: $d(N, (AMD)) = a,\; S_{AMD} = \dfrac{1}{2}AM \cdot AD = \dfrac{a^2}{4}$, suy ra $V_{AMND} = \dfrac{a^3}{12}$.

Độ dài các cạnh: $AM = \dfrac{a}{2},\; AD = a,\; DM = \dfrac{a\sqrt{5}}{2},\; AN = DN = \dfrac{3a}{2},\; MN = \dfrac{a\sqrt{3}}{\sqrt{2}}$. Do đó:

$$d(AN, DM) = \frac{12V_{AMND}}{\sqrt{4AN^2 \cdot DM^2 - (MN^2 + AD^2 - DN^2 - AM^2)^2}} = \frac{2a\sqrt{5}}{15}.$$

---

### Thí dụ 4 *(Trích Đề thi Đại học khối A năm 2011)*
Cho hình chóp $S.ABC$ có đáy $(ABC)$ vuông cân tại $B$, $AB = BC = 2a$; hai mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với $(ABC)$. Gọi $M$ là trung điểm $AB$, mặt phẳng qua $SM$ song song $BC$ cắt $AC$ tại $N$. Biết góc giữa $(SBC)$ và $(ABC)$ bằng $60^\circ$. Tính $d(AB, SN)$ theo $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h5.svg' | relative_url }}" alt="Hình 5: Hình chóp S.ABC">
  <figcaption>Hình 5 — Thí dụ 4.</figcaption>
</figure>

**Lời giải.** Ta có $SA \perp (ABC)$, $AB \perp BC \Rightarrow SB \perp BC$, nên góc giữa $(SBC)$ và $(ABC)$ là $\widehat{SBA} = 60^\circ \Rightarrow SA = AB\tan 60^\circ = 2a\sqrt{3}$. Do $MN \parallel BC$ nên $N$ là trung điểm $AC$.

- Thể tích $S.ABN$: $S_{ABN} = \dfrac{1}{2}S_{ABC} = a^2 \implies V_{S.ABN} = \dfrac{1}{3}SA \cdot S_{ABN} = \dfrac{2a^3\sqrt{3}}{3}$.
- Độ dài các cạnh: $AN = BN = \dfrac{1}{2}AC = a\sqrt{2},\; SB = 4a,\; SN = \sqrt{SA^2 + AN^2} = a\sqrt{14}$.

Áp dụng công thức Bài toán 3:

$$d(AB, SN) = \frac{12V_{S.ABN}}{\sqrt{4AB^2 \cdot SN^2 - (AN^2 + SB^2 - BN^2 - SA^2)^2}} = \frac{2a\sqrt{39}}{13}.$$

---

### Thí dụ 5 *(Tạp chí TH&TT số 455, tháng 5/2015, trang 7)*
Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật với $AB = a,\; BC = a\sqrt{3}$. Hai mặt phẳng $(SAC)$ và $(SBD)$ cùng vuông góc với đáy. Điểm $I \in SC$ sao cho $SC = 3CI$ và $AI \perp SC$. Tính thể tích khối chóp $S.ABCD$ và $d(AI, SB)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-11-h6.svg' | relative_url }}" alt="Hình 6: Hình chóp S.ABCD tâm đáy O">
  <figcaption>Hình 6 — Thí dụ 5.</figcaption>
</figure>

**Hướng dẫn.** Gọi $O$ là tâm hình chữ nhật $ABCD$, suy ra $SO \perp (ABCD)$ và $OC = a$. Vì $AI \perp SC$ nên $\triangle SOC \backsim \triangle AIC$, suy ra $\dfrac{IC}{OC} = \dfrac{AC}{SC} \implies SC = a\sqrt{6},\; SO = a\sqrt{5} \implies V_{S.ABCD} = \dfrac{a^3\sqrt{15}}{3}$.

- Thể tích tứ diện $S.ABI$: $V_{S.ABI} = \dfrac{2}{3}V_{S.ABC} = \dfrac{1}{3}V_{S.ABCD} = \dfrac{a^3\sqrt{15}}{9}$.
- Các cạnh của $S.ABI$: $SA = SB = SC = a\sqrt{6},\; SI = \dfrac{2}{3}SC = \dfrac{a\sqrt{8}}{\sqrt{3}},\; AI = \sqrt{SA^2 - SI^2} = \dfrac{a\sqrt{10}}{\sqrt{3}}$.
- Theo định lí côsin trong $\triangle BCI$: $BI^2 = BC^2 + CI^2 - 2BC \cdot CI \cdot \cos\widehat{BCI} = \dfrac{8a^2}{3} \implies BI = \dfrac{a\sqrt{8}}{\sqrt{3}}$.

Vậy:

$$d(AI, SB) = \frac{12V_{S.ABI}}{\sqrt{4AI^2 \cdot SB^2 - (AB^2 + SI^2 - BI^2 - SA^2)^2}} = \frac{4a}{\sqrt{33}}.$$

## III. Bài tập rèn luyện

1. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính khoảng cách giữa hai đường thẳng $BD'$ và $B'C$.
2. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính khoảng cách giữa hai đường thẳng $AB'$ và $BC'$.
3. Cho lăng trụ tam giác đều $ABC.A'B'C'$ có $9$ cạnh đều bằng $a$. Tính khoảng cách giữa hai đường thẳng $A'B$ và $B'C$.
4. *(Đề thi Đại học khối A năm 2012)* Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$. Hình chiếu vuông góc của $S$ trên $(ABC)$ là điểm $H \in AB$ sao cho $HA = 2HB$. Góc giữa $SC$ và $(ABC)$ bằng $60^\circ$. Tính thể tích khối chóp $S.ABC$ và khoảng cách giữa $SA$ và $BC$ theo $a$.
5. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $K$ là trung điểm của $DD'$. Tính $d(CK, A'D)$.
