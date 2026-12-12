---
layout: thtt_article
title: "Tính thể tích khối đa diện bằng phương pháp gián tiếp"
slug: "04-tinh-the-tich-khoi-da-dien-bang-phuong-phap-gian-tiep"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Thân Văn Dự (GV THPT Sơn Động Số 3, Bắc Giang)"
issue: 429
month: "03"
year: 2013
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/429/04-tinh-the-tich-khoi-da-dien-bang-phuong-phap-gian-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trên Tạp chí Toán học và Tuổi trẻ số 402 tháng 12 năm 2010 có bài *"Về bài toán tính thể tích khối đa diện"* của tác giả Phan Cung Đức về cách tính thể tích khối đa diện bằng phương pháp trực tiếp thông qua việc tính diện tích đáy và chiều cao của khối đa diện. Với một số bài toán việc tính thể tích khối đa diện bằng phương pháp trực tiếp đôi khi gặp khó khăn trong việc xác định chiều cao và diện tích đáy. Khi đó ta sẽ phải sử dụng phương pháp gián tiếp để tính thể tích khối đa diện. Trong bài viết này tác giả xin được giới thiệu một số thí dụ áp dụng phương pháp gián tiếp để tính thể tích khối đa diện.

## I. Kiến thức cơ bản

1) Công thức tính thể tích khối chóp: $V = \dfrac{1}{3}Bh$ ($B$ là diện tích đáy, $h$ là chiều cao).

2) Công thức tính thể tích khối lăng trụ: $V = Bh$ ($B$ là diện tích đáy, $h$ là chiều cao).

3) Cho hai khối đa diện $H$ và $H_1$ có thể tích tương ứng là $V$ và $V_1$, biết $\dfrac{V}{V_1} = k$ và $V_1 = a$ thì $V = ka$.

4) Nếu chia khối đa diện $H$ thành các khối đa diện $H_1, H_2, \dots, H_n$ thì $V = V_1 + V_2 + \dots + V_n$ ($V$ là thể tích của khối đa diện $H$, $V_i$ là thể tích của khối đa diện $H_i$, $i = \overline{1, n}$).

5) Cho hình chóp $S.ABC$ và $A', B', C'$ lần lượt là các điểm nằm trên các cạnh $SA, SB, SC$, khi đó ta có hệ thức

$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

## II. Phương pháp

- Nếu tính thể tích khối đa diện $H$ bằng phương pháp trực tiếp khó khăn ta có thể chia khối đa diện $H$ thành các khối đa diện nhỏ $H_1, H_2, \dots, H_n$ mà việc tính thể tích của các khối đa diện $H_i$ ($i = \overline{1, n}$) là đơn giản hơn.
- Khi biết tỉ số thể tích của hai khối đa diện $H$ và $H'$, nếu việc tính thể tích khối đa diện $H$ gặp khó khăn ta có thể tính thể tích khối đa diện $H'$ rồi suy ra thể tích khối đa diện $H$.

## III. Các thí dụ minh họa

**Thí dụ 1.** *Cho khối chóp $S.ABC$ với tam giác $ABC$ vuông cân tại $B$, $AC = 2a$, $SA \perp (ABC)$ và $SA = a$. Giả sử $I$ là điểm thuộc cạnh $SB$ sao cho $SI = \dfrac{1}{3}SB$. Tính thể tích khối tứ diện $SAIC$.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Tam giác $ABC$ vuông cân tại $B$ có $AC = 2a$ nên $AB = BC = a\sqrt{2}$. Do đó $S_{ABC} = \dfrac{1}{2}AB \cdot BC = a^2$.

Vì $SA \perp (ABC)$ nên $SA$ là chiều cao của hình chóp $S.ABC$. Suy ra $V_{S.ABC} = \dfrac{1}{3}S_{ABC} \cdot SA = \dfrac{a^3}{3}$.

$$\frac{V_{S.AIC}}{V_{S.ABC}} = \frac{SA}{SA} \cdot \frac{SI}{SB} \cdot \frac{SC}{SC} = \frac{1}{3}.$$

Vậy $V_{S.AIC} = \dfrac{1}{3}V_{S.ABC} = \dfrac{1}{3} \cdot \dfrac{a^3}{3} = \dfrac{a^3}{9}$. $\blacksquare$

**Thí dụ 2.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $AB = 2a$, $BC = a$; $SA = SB = SC = SD = a\sqrt{2}$. Giả sử $E$ là điểm thuộc cạnh $SC$ sao cho $SE = 2EC$, $F$ là điểm thuộc cạnh $SD$ sao cho $SF = \dfrac{1}{3}FD$. Tính thể tích khối đa diện $SABEF$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $S_{ABCD} = AB \cdot BC = 2a^2$. Áp dụng định lí Pythagore cho tam giác vuông $ABD$ ta có $BD = \sqrt{AB^2 + AD^2} = a\sqrt{5}$.

Gọi $O = AC \cap BD$ thì $BO = \dfrac{1}{2}BD = \dfrac{a\sqrt{5}}{2}$.

Xét tam giác $SBD$ cân tại $S$ có $SO$ là trung tuyến nên $SO$ đồng thời là đường cao của tam giác $SBD$. Suy ra $SO \perp BD$. Chứng minh tương tự ta có $SO \perp AC$. Suy ra $SO \perp (ABCD)$ hay $SO$ là đường cao của hình chóp $S.ABCD$. Ta có

$$SO = \sqrt{SB^2 - BO^2} = \sqrt{(a\sqrt{2})^2 - \left(\frac{a\sqrt{5}}{2}\right)^2} = \frac{a\sqrt{3}}{2}.$$

$$V_{S.ABCD} = \frac{1}{3}S_{ABCD} \cdot SO = \frac{1}{3} \cdot 2a^2 \cdot \frac{a\sqrt{3}}{2} = \frac{a^3}{\sqrt{3}}.$$

Mặt khác

$$\frac{V_{S.ABE}}{V_{S.ABC}} = \frac{SA}{SA} \cdot \frac{SB}{SB} \cdot \frac{SE}{SC} = \frac{2}{3} \Rightarrow V_{S.ABE} = \frac{2}{3}V_{S.ABC} = \frac{1}{3}V_{S.ABCD} = \frac{a^3}{3\sqrt{3}}; \tag{1}$$

$$\frac{V_{S.AEF}}{V_{S.ACD}} = \frac{SA}{SA} \cdot \frac{SE}{SC} \cdot \frac{SF}{SD} = \frac{2}{3} \cdot \frac{1}{4} = \frac{1}{6} \Rightarrow V_{S.AEF} = \frac{1}{6}V_{S.ACD} = \frac{1}{12}V_{S.ABCD} = \frac{a^3}{12\sqrt{3}}. \tag{2}$$

Từ (1) và (2) ta có

$$V_{SABEF} = V_{S.ABE} + V_{S.AEF} = \frac{a^3}{3\sqrt{3}} + \frac{a^3}{12\sqrt{3}} = \frac{5a^3\sqrt{3}}{36}. \quad \blacksquare$$

**Thí dụ 3.** *Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $M$ là trung điểm của cạnh $BB'$. Mặt phẳng $(A'MD)$ chia hình lập phương thành hai khối đa diện. Tính tỉ số thể tích của hai khối đa diện trên.*

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $N$ là giao điểm của $A'M$ và $AB$, $K$ là giao điểm của $DN$ và $BC$. Mặt phẳng $(A'MD)$ chia hình lập phương $ABCD.A'B'C'D'$ thành hai khối đa diện $A'MKDAB$ và khối đa diện $A'B'C'D'MKCD$.

Do $A'B' \parallel BN$ nên $\dfrac{A'B'}{BN} = \dfrac{MB'}{MB} = 1 \Rightarrow BN = A'B' = a$.

Do $BN \parallel CD$ nên $\dfrac{BK}{CK} = \dfrac{BN}{CD} = \dfrac{AB}{CD} = 1 \Rightarrow BK = CK = \dfrac{a}{2}$.

Ta có

$$V_{B.MNK} = \frac{1}{6}BM \cdot BN \cdot BK = \frac{a^3}{24}; \qquad V_{A.A'ND} = \frac{1}{6}AA' \cdot AN \cdot AD = \frac{a^3}{3}.$$

$$V_{A'MKDAB} = V_{A.A'ND} - V_{B.MNK} = \frac{a^3}{3} - \frac{a^3}{24} = \frac{7a^3}{24}.$$

Thể tích khối lập phương $ABCD.A'B'C'D'$ bằng $a^3$. Từ $V_{ABCD.A'B'C'D'} = V_{A'MKDAB} + V_{A'B'C'D'MKCD}$ suy ra

$$V_{A'B'C'D'MKCD} = a^3 - \frac{7a^3}{24} = \frac{17a^3}{24} \Rightarrow \frac{V_{A'MKDAB}}{V_{A'B'C'D'MKCD}} = \frac{7}{17}. \quad \blacksquare$$

**Thí dụ 4.** *Cho hình chóp $O.ABC$ có $OA, OB, OC$ đôi một vuông góc với nhau, $OA = a$, $OB = b$, $OC = c$; $OA', OB', OC'$ lần lượt là đường cao của các tam giác $OBC, OAC, OAB$. Tính thể tích của khối chóp $O.A'B'C'$.*

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có $V_{O.ABC} = \dfrac{1}{6}OA \cdot OB \cdot OC = \dfrac{abc}{6}$. Do $OA \perp OB$, $OA \perp OC$, $OB \perp OC$ nên các tam giác $OAB, OAC, OBC$ vuông tại $O$.

Áp dụng định lí Pythagore ta có $AC = \sqrt{a^2 + c^2}$, $AB = \sqrt{a^2 + b^2}$, $BC = \sqrt{b^2 + c^2}$.

Xét tam giác $OBC$ vuông tại $O$ có $OA'$ là đường cao nên

$$\frac{1}{OA'^2} = \frac{1}{OB^2} + \frac{1}{OC^2} \Rightarrow OA'^2 = \frac{OB^2 \cdot OC^2}{OB^2 + OC^2} = \frac{b^2c^2}{b^2 + c^2}.$$

Áp dụng định lí Pythagore trong tam giác vuông $OA'C$ ta có $OC^2 = OA'^2 + CA'^2 \Rightarrow CA' = \sqrt{OC^2 - OA'^2} = \dfrac{c^2}{\sqrt{b^2 + c^2}}$.

Chứng minh tương tự, ta có

$$CB' = \frac{c^2}{\sqrt{a^2 + c^2}}; \quad AB' = \frac{a^2}{\sqrt{a^2 + c^2}}; \quad AC' = \frac{a^2}{\sqrt{a^2 + b^2}}; \quad BC' = \frac{b^2}{\sqrt{a^2 + b^2}}; \quad BA' = \frac{b^2}{\sqrt{b^2 + c^2}}.$$

Mặt khác

$$\frac{V_{O.CA'B'}}{V_{O.ABC}} = \frac{V_{C.OA'B'}}{V_{C.OBA}} = \frac{CO}{CO} \cdot \frac{CA'}{CB} \cdot \frac{CB'}{CA} = \frac{c^4}{(b^2 + c^2)(a^2 + c^2)}.$$

Suy ra $V_{O.CA'B'} = \dfrac{c^4}{(b^2 + c^2)(a^2 + c^2)} V_{O.ABC}$. Chứng minh tương tự, ta được

$$V_{O.AB'C'} = \frac{a^4}{(a^2 + b^2)(a^2 + c^2)} V_{O.ABC}; \qquad V_{O.BA'C'} = \frac{b^4}{(a^2 + b^2)(b^2 + c^2)} V_{O.ABC}.$$

Do đó

$$V_{O.A'B'C'} = V_{O.ABC} - (V_{O.CA'B'} + V_{O.AB'C'} + V_{O.BA'C'}) = \left(1 - \left(\frac{a^4}{(a^2+b^2)(a^2+c^2)} + \frac{b^4}{(a^2+b^2)(b^2+c^2)} + \frac{c^4}{(a^2+c^2)(b^2+c^2)}\right)\right)\frac{abc}{6}. \quad \blacksquare$$

## Bài tập

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, đường thẳng $SA$ vuông góc với mặt phẳng $(ABCD)$, $G$ là trọng tâm của tam giác $SBD$, mặt phẳng $(ABG)$ cắt $SC$ tại $M$, mặt phẳng $(ABG)$ cắt $SD$ tại $N$. Tính thể tích khối chóp $S.ABMN$; biết $SA = AB = a$, góc giữa đường thẳng $AM$ và mặt phẳng $(ABCD)$ bằng $30^\circ$.
2. Cho hình chóp $O.ABC$ có $OA, OB, OC$ đôi một vuông góc với nhau; $OA = a$, $OB = b$, $OC = c$; $OA', OB', OC'$ lần lượt là các đường phân giác trong của các tam giác $OBC, OAC, OAB$. Tính thể tích của khối chóp $O.A'B'C'$.
3. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA$ vuông góc với mặt phẳng $(ABCD)$, $SA = a\sqrt{3}$. Gọi $H, K$ lần lượt là hình chiếu vuông góc của điểm $A$ trên các cạnh $SB, SD$. Mặt phẳng $(AHK)$ cắt $SC$ tại $I$. Tính thể tích của khối chóp $S.AHIK$.
