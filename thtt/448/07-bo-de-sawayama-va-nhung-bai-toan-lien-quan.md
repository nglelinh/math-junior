---
layout: thtt_article
title: "Bổ đề Sawayama và những bài toán liên quan"
slug: "07-bo-de-sawayama-va-nhung-bai-toan-lien-quan"
section: "Bạn đọc tìm tòi"
author: "Phùng Đắc Vũ Anh (HS 12 Toán 1, THPT chuyên Hà Nội – Amsterdam) & Nguyễn Quỳnh Anh (HS 12 Toán, THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 448
month: "10"
year: 2014
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/448/07-bo-de-sawayama-va-nhung-bai-toan-lien-quan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

## A. Giới thiệu bổ đề và những kết quả liên quan

**Định lí 1 (Bổ đề Sawayama).** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Điểm $D$ thuộc $BC$. Một đường tròn $(O')$ tiếp xúc với hai cạnh $DA$ và $DC$ tại $E$ và $F$ đồng thời tiếp xúc trong với đường tròn $(O)$ tại $K$. Khi đó tâm đường tròn nội tiếp tam giác $ABC$ thuộc $EF$.*

Nếu đường tròn $(O')$ tiếp xúc ngoài với $(O)$ trong định lí 1 thì ta có tâm đường tròn bàng tiếp góc $B$ của tam giác $ABC$ nằm trên $EF$. Trong định lí 1, nếu cho $D$ trùng với $B$ hoặc $C$, ta nhận được định lí Lyness:

**Định lí 2 (Định lí Lyness).** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Một đường tròn $(O')$ tiếp xúc với hai cạnh $AB$ và $AC$ tại $E$ và $F$, đồng thời tiếp xúc trong với đường tròn $(O)$. Khi đó $I$ là trung điểm $EF$ *(bản in gốc ghi nhầm $DE$)*. Đường tròn $(O')$ được gọi là $A$-Mixtilinear. Tương tự có các đường tròn $B$-Mixtilinear, $C$-Mixtilinear.*

Sử dụng định lí 1, ta có thể chứng minh định lí:

**Định lí 3 (Định lí Thébault).** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Điểm $D$ thuộc $BC$. Đường tròn $(O_1)$ tiếp xúc với hai cạnh $DA, DC$ và tiếp xúc trong với $(O)$. Đường tròn $(O_2)$ tiếp xúc với hai cạnh $DA, DB$ và tiếp xúc trong với $(O)$. Khi đó tâm đường tròn nội tiếp tam giác $ABC$ thuộc $O_1O_2$.*

Các định lí trên cho phép ta nhìn bài toán dưới nhiều góc độ khác nhau bằng cách làm xuất hiện thêm yếu tố mới là các đường tròn. Qua đó, ta có thể tìm những cách giải thuần túy hình học cho bài toán thay vì những công cụ tính toán.

## B. Các bài toán liên quan

**Bài toán 1.** *Cho đường tròn $(O)$, dây cung $AB$, $M$ là trung điểm $AB$. Đường tròn $(O_1)$ tiếp xúc với $AB$ tại $M$ và tiếp xúc trong với $(O)$. Tiếp tuyến đi qua $A$ khác $AB$ của $(O_1)$ cắt $(O)$ tại $C$. $(O_2)$ là đường tròn tiếp xúc với $BC$ tại trung điểm $BC$ và tiếp xúc với tia $CA$. Chứng minh rằng $(O_2)$ tiếp xúc với $(O)$.*

**Lời giải.** Ta chứng minh cho trường hợp $O_1$ và $O$ nằm cùng phía đối với $AB$, trường hợp $O_1$ và $O$ khác phía đối với $AB$ chứng minh tương tự *(Hình 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 Sawayama">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $Q, N$ lần lượt là tiếp điểm của $C$-Mixtilinear với $AC, BC$. $M, P$ lần lượt là tiếp điểm của $A$-Mixtilinear với $AB, AC$.

Áp dụng định lí 1 ta thấy $NQ, MP$ đi qua tâm đường tròn nội tiếp $I$ của tam giác $ABC$ và nhận $I$ là trung điểm mỗi đoạn, suy ra $MNPQ$ là hình bình hành $\Rightarrow MN \parallel AC \Rightarrow N$ là trung điểm $BC$. Vậy $C$-Mixtilinear trùng với $(O_2)$.

---

**Bài toán 2.** *Cho tam giác $ABC$ nội tiếp đường tròn $(C)$. Đường tròn $(C_1)$ tiếp xúc với $AB, AC, (C)$ lần lượt tại $D, E, F$. Gọi $M$ là điểm chính giữa cung $BC$ không chứa $A$. Chứng minh rằng $DE, BC, FM$ đồng quy.*

**Lời giải.** Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. $H$ là giao điểm của $EF$ và $(C)$. $J$ là giao điểm của $BC$ và $FM$ *(Hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 Sawayama">
  <figcaption>Hình 2</figcaption>
</figure>

Áp dụng định lí 2 ta thấy $D, E, I$ thẳng hàng. Dễ thấy $H$ là điểm chính giữa của cung $AC$.

Từ $I = BH \cap AM$; $E = AC \cap FH$; $J = BC \cap FM$. Áp dụng định lí Pascal cho lục giác $AMFHBC$ ta có $I, E, J$ thẳng hàng. Tương tự có $D, I, J$ thẳng hàng. Vậy $DE, BC, FM$ đồng quy tại $J$ (đpcm).

---

**Bài toán 3** *(Romania 1997).* *Xét tam giác $ABC$ có đường tròn ngoại tiếp $\Omega$. Một điểm $D$ bất kì trên cạnh $BC$. Chứng minh rằng đường tròn $(O_1)$ tiếp xúc với $\Omega, AD, BD$ và đường tròn $(O_2)$ tiếp xúc với $\Omega, AD, DC$ tiếp xúc với nhau khi và chỉ khi $\widehat{BAD} = \widehat{CAD}$.*

**Lời giải** *(Hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 Romania 1997">
  <figcaption>Hình 3</figcaption>
</figure>

- Gọi $M, N$ lần lượt là tiếp điểm của $(O_1)$ với $\Omega, BC$. $P, Q$ lần lượt là tiếp điểm của $(O_2)$ với $\Omega, BC$. Kéo dài $AD$ cắt $\Omega$ tại $F$. $AD$ cắt $O_1O_2$ tại $I$. Giả sử $(O_1)$ và $(O_2)$ tiếp xúc với nhau, lúc đó $(O_1), (O_2)$ và $AD$ tiếp xúc nhau tại $I$. Theo định lí 1 ta thấy $I$ là tâm đường tròn nội tiếp $\triangle ABC$ suy ra $\widehat{BAD} = \widehat{CAD}$.
- Ngược lại nếu $\widehat{BAD} = \widehat{CAD}$, khi đó $F$ là điểm chính giữa cung $BC$ không chứa $A$. Từ đây dễ suy ra $F, M, N$ thẳng hàng; $F, Q, P$ thẳng hàng. Giả sử $(O_1)$ tiếp xúc với $AD$ tại $I_1$; $(O_2)$ tiếp xúc với $AD$ tại $I_2$. Lúc đó

$$FI_1^2 = FM \cdot FN = FB^2 \quad (\triangle FBN \sim \triangle FMB \text{ (g.g)}); \qquad FI_2^2 = FP \cdot FQ = FC^2.$$

Do $FB = FC = FI$ ($I$ là tâm đường tròn nội tiếp $\triangle ABC$) nên $FI_1^2 = FI_2^2 = FI^2 \Rightarrow I_1 \equiv I_2 \equiv I$, nghĩa là $(O_1), (O_2)$ tiếp xúc nhau tại $I$ (đpcm).

---

**Bài toán 4** *(Romania 2006).* *Cho tam giác $ABC$ nhọn không cân tại $A$. Gọi $D$ là chân đường cao hạ từ $A$ và $\omega$ là đường tròn ngoại tiếp tam giác $ABC$. Giả sử $\omega_1$ là đường tròn tiếp xúc với $AD, BD$ và $\omega$, $\omega_2$ là đường tròn tiếp xúc với $AD, CD$ và $\omega$. Gọi $\ell$ là tiếp tuyến chung trong khác $AD$ của $\omega_1$ và $\omega_2$. Chứng minh rằng $\ell$ đi qua trung điểm của $BC$ khi và chỉ khi $2BC = AB + AC$.*

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Gọi $O_1$ là tâm đường tròn $\omega_1$, $O_2$ là tâm đường tròn $\omega_2$; $P, Q$ lần lượt là tiếp điểm của $(O_1), (O_2)$ với $BC$; $L, G$ lần lượt là tiếp điểm của $(O_1), (O_2)$ với $AD$; $I$ là tâm đường tròn nội tiếp tam giác $ABC$; $N$ là trung điểm $PQ$ *(Hình 4)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4 Romania 2006">
  <figcaption>Hình 4</figcaption>
</figure>

Theo định lí 1, $I$ thuộc $PL$ và $QG$. Dễ thấy, tam giác $IPQ$ vuông cân tại $I$, suy ra $IN \perp PQ$.

Ta có: $\ell$ đi qua trung điểm $M$ của $BC$

$$\Leftrightarrow \triangle O_1 PM = \triangle MQO_2 \; (MP = r_2, MQ = r_1) \Leftrightarrow MP \cdot MQ = O_1P \cdot O_2Q = DP \cdot DQ$$

$$\Leftrightarrow \begin{cases} PD = MQ \\ QD = MP \end{cases} \Leftrightarrow ND = NM \Leftrightarrow BN - BD = CN - CM$$

$$\Leftrightarrow \frac{a + c - b}{2} + \frac{a^2 + c^2 - b^2}{2a} = \frac{a + b - c}{2} - \frac{a}{2} \quad \text{(do } BD^2 - CD^2 = c^2 - b^2; \; CD + BD = a \text{)}$$

$$\Leftrightarrow 2a = b + c \quad (\text{đpcm}).$$

---

**Bài toán 5** *(CGMO 2013).* *Cho hai đường tròn $(O_1), (O_2)$ tiếp xúc ngoài nhau tại $T$. Tứ giác $ABCD$ nội tiếp $(O_1)$ sao cho $AD, BC$ tiếp xúc $(O_2)$ lần lượt tại $E, F$. Phân giác $\widehat{ABF}$ cắt $EF$ tại $N$. $FT$ cắt $(O_1)$ lần thứ hai tại $M$. Chứng minh rằng $M$ là tâm đường tròn ngoại tiếp tam giác $BCN$.*

**Lời giải** *(Hình 5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5 CGMO 2013">
  <figcaption>Hình 5</figcaption>
</figure>

Ta có: $\widehat{MCT} = \widehat{MBT} = \dfrac{1}{2}\widehat{MO_1T} = \dfrac{1}{2}\widehat{TO_2F} = \widehat{BFM}$

$$\Rightarrow \begin{cases} MB^2 = MT \cdot MF \\ MC^2 = MT \cdot MF \end{cases} \Rightarrow MB = MC. \tag{1}$$

Theo định lí 1 mở rộng cho đường tròn tiếp xúc ngoài thì $N$ là tâm đường tròn bàng tiếp góc $B$ của tam giác $ABC$, suy ra $M, N, A$ thẳng hàng. Mặt khác, từ $(1)$ có

$$\widehat{MNB} = 180^\circ - \widehat{BAN} - \widehat{ABN} = \widehat{CBM} - \widehat{CBN} = \widehat{MBN} \Rightarrow MB = MN. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $M$ là tâm đường tròn ngoại tiếp tam giác $BCN$ (đpcm).

---

**Bài toán 6** *(Việt Nam TST 2014).* *Cho tam giác $ABC$ nội tiếp trong đường tròn $(O)$. Trên cung $BC$ không chứa $A$ của $(O)$ lấy điểm $D$. Giả sử $CD$ cắt $AB$ ở $E$ và $BD$ cắt $AC$ ở $F$. Gọi $(K)$ là đường tròn nằm trong tam giác $EBD$, tiếp xúc với $EB, ED$ và tiếp xúc trong với đường tròn $(O)$. Gọi $(L)$ là đường tròn nằm trong tam giác $FCD$, tiếp xúc với $FC, FD$ và tiếp xúc trong với đường tròn $(O)$.*
a) *Gọi $M$ là tiếp điểm của $(K)$ với $BE$ và $N$ là tiếp điểm của $(L)$ với $CF$. Chứng minh rằng đường tròn đường kính $MN$ luôn đi qua một điểm cố định khi $D$ di chuyển trên $(O)$.*
b) *Đường thẳng qua $M$ và song song với $CE$ cắt $AC$ ở $P$, đường thẳng qua $N$ song song với $BF$ cắt $AB$ ở $Q$. Chứng minh rằng đường tròn ngoại tiếp tam giác $AMP$ và $ANQ$ cùng tiếp xúc với đường tròn cố định khi $D$ di chuyển.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/sawayama-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6 Việt Nam TST 2014">
  <figcaption>Hình 6</figcaption>
</figure>

a) Gọi tiếp điểm của $(K)$ với $CD$ là $G$, $(L)$ với $BD$ là $H$ *(Hình 6)*. Theo định lí 1 mở rộng cho đường tròn tiếp xúc ngoài thì $MG, NH$ cùng đi qua $J$, là tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$. Ta có:

$$\widehat{MJN} = \widehat{MJA} + \widehat{NJA} = \widehat{EMJ} - \frac{1}{2}\widehat{A} + \widehat{FNJ} - \frac{1}{2}\widehat{A} = \frac{1}{2}(\widehat{BAC} + \widehat{ACD}) + \frac{1}{2}(\widehat{BAC} + \widehat{ABD}) - \widehat{A} = 90^\circ.$$

Suy ra đường tròn đường kính $MN$ luôn đi qua điểm $J$ cố định.

b) Ta có tam giác $MEG$ cân tại $E$ và $MP \parallel EC$, suy ra $MJ$ là phân giác ngoài của $\widehat{AMP}$. Mà $AJ$ là phân giác của $\widehat{A}$ nên $J$ là tâm đường tròn bàng tiếp góc $A$ tam giác $AMP$.

Vẽ đường tròn $(\omega)$ tiếp xúc ngoài với $(O)$ và tiếp xúc lần lượt với $AB, AC$ tại $X, Y$. Theo định lí 2 thì $J$ là trung điểm $XY$. Vì $J$ là tâm đường tròn bàng tiếp tam giác $AMP$ nên $(\omega)$ tiếp xúc với đường tròn $(AMP)$. Tương tự, $(\omega)$ tiếp xúc với đường tròn $(ANQ)$. Vậy hai đường tròn $(AMP)$ và $(ANQ)$ cùng tiếp xúc với $(\omega)$ cố định.

## C. Bài tập tự luyện

1. *(Bulgaria 2005)* Xét hai đường tròn $(k_1), (k_2)$ tiếp xúc ngoài với nhau ở $T$. Một đường thẳng tiếp xúc với $(k_2)$ tại $X$ và cắt $(k_1)$ ở $A$ và $B$. Gọi $S$ là giao điểm thứ hai của $(k_1)$ với đường thẳng $XT$. Trên cung $\widehat{TS}$ không chứa $A, B$ chọn một điểm $C$ bất kì. Lấy $Y \in (k_2)$ sao cho $CY$ tiếp xúc $(k_2)$ tại $Y$ và $CY$ không cắt $TS$. Gọi $I = XY \cap SC$. Chứng minh rằng:
   a) $C, T, Y, I$ cùng nằm trên một đường tròn.
   b) $I$ là tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$.
2. *(All Russian MO 2013)* Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Gọi $X, Y$ là giao điểm của $(BIC)$ và $(I)$, $Z$ là tâm vị tự ngoài của $(BIC)$ và $(I)$. Chứng minh rằng đường tròn $(XYZ)$ tiếp xúc $(O)$.
3. Cho đường tròn tâm $O$ và hai điểm $A, B$ nằm trên đường tròn. Một điểm $C$ nằm trong đường tròn. $(O')$ là đường tròn tiếp xúc với hai cạnh $AC, BC$ và đường tròn $(O)$ lần lượt ở $P, Q$ và $R$. Chứng minh rằng đường tròn $(APR)$ đi qua tâm đường tròn nội tiếp $I$ của tam giác $ABC$.
4. Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. $AC$ giao $BD$ ở $E$. Đường tròn $(I)$ tiếp xúc với hai cạnh $AE, DE$ và đường tròn $(O)$. Đường tròn $(J)$ tiếp xúc với hai cạnh $BE, CE$ và đường tròn $(O)$. Chứng minh rằng một trong hai tiếp tuyến chung ngoài của $(I)$ và $(J)$ song song với $CD$.
5. *(CGMO 2011)* Gọi $D$ là trung điểm của cung $BC$ không chứa $A$ của đường tròn ngoại tiếp tam giác $ABC$. Lấy $X$ trên cung nhỏ $BD$, $E$ trung điểm cung $AX$. Lấy $S$ trên cung $AC$ không chứa $B$. $SD$ giao $BC$ ở $R$ và $SE$ giao $AX$ ở $T$. Chứng minh rằng nếu $RT \parallel DE$ thì tâm đường tròn nội tiếp $I$ của tam giác $ABC$ thuộc $RT$.
