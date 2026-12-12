---
layout: thtt_article
title: "Một bài toán hình hay với nhiều cách giải"
slug: "01-mot-bai-toan-hinh-hay-voi-nhieu-cach-giai"
section: "Dành cho Trung học cơ sở"
author: "Đinh Cao Phạn (Sở Giáo dục - Đào tạo Gia Lai)"
issue: 377
month: "11"
year: 2008
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/377/01-mot-bai-toan-hinh-hay-voi-nhieu-cach-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Giải được bài toán hình học hay, ta đã cảm thấy thích thú rồi. Nhưng nếu một bài hình học hay mà giải được bằng nhiều cách thì niềm vui còn nhân lên rất nhiều. Bài viết này xin giới thiệu với bạn đọc 10 cách giải cho một bài toán hình khá hay và rất quen thuộc. Chúng ta cùng bắt đầu với bài toán đó nhé!

### Bài toán 1

*Cho tam giác cân $ABC$ ($AB = AC$) với $\widehat{BAC} = 20^\circ$. Trên cạnh $AC$ lấy điểm $D$ sao cho $\widehat{CBD} = 50^\circ$, trên cạnh $AB$ lấy điểm $E$ sao cho $\widehat{BCE} = 60^\circ$. Tính $\widehat{CED}$.*

**Lời giải.**

#### Cách 1 (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Vẽ $EF \parallel BC$ ($F$ thuộc $AC$), thì $BEFC$ là hình thang cân. Gọi $P$ là giao điểm của $BF$ và $CE$, do $\widehat{BCE} = 60^\circ$ nên $\triangle BPC$ đều $\Rightarrow CP = CB \quad (1)$.

Do $\widehat{CBD} = \widehat{CDB} = 50^\circ$ nên $\triangle BCD$ cân tại $C$, dẫn đến $CD = CB \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle DCP$ cân tại $C$ nên $\widehat{CPD} = 80^\circ$; $\widehat{DPF} = 40^\circ$. Mà $\widehat{DFP} = 40^\circ$ nên $\triangle DPF$ cân, $DP = DF$.

Từ đó $\triangle DPE = \triangle DFE$ (c.c.c). Suy ra $\widehat{PED} = \widehat{FED} = 30^\circ$. Hay $\widehat{CED} = 30^\circ$.

#### Cách 2 (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Cách 2">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng hình bình hành $BEHC$. Trên $CE$ lấy điểm $P$ sao cho $CP = CB$, dễ thấy $\triangle BPC$ đều. Theo cách 1 ta có $BP = BC = CD$, và $\widehat{EBP} = \widehat{HCD} = 20^\circ$. Do đó $\triangle EBP = \triangle HCD$ (c.g.c) $\Rightarrow \widehat{CHD} = \widehat{BEC} = 40^\circ$.

Do $\widehat{CHE} = \widehat{CBA} = 80^\circ \Rightarrow \widehat{DHE} = 40^\circ$. Vậy $HD$ là phân giác của góc $CHE$.

Ta cũng có $CD$ là phân giác góc $ECH$ (do $\widehat{ECD} = \widehat{DCH} = 20^\circ$). Do đó $D$ là giao điểm ba đường phân giác của $\triangle ECH$. Vậy $ED$ là phân giác góc $CEH$. Từ đó $\widehat{CED} = 30^\circ$.

#### Cách 3 (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Cách 3">
  <figcaption>Hình 3</figcaption>
</figure>

Lấy $F$ trên $AB$ sao cho $\widehat{BCF} = 20^\circ$ thì $\widehat{CBF} = \widehat{CFB} = 80^\circ$, nên $CF = CB$.

Mặt khác $CD = CB \Rightarrow CF = CD$ và $\widehat{DCF} = 60^\circ$ nên $\triangle CDF$ đều, dẫn đến $DF = FC$.

Vì $\widehat{CEF} = \widehat{ECF} = 40^\circ$ nên $\triangle CFE$ cân, dẫn đến $FC = FE$.

Do đó $FE = FD = FC$, hay $F$ là tâm của đường tròn ngoại tiếp $\triangle EDC$ nên $\widehat{CED} = \dfrac{1}{2}\widehat{CFD}$ (góc nội tiếp và góc ở tâm cùng chắn một cung). Mà $\widehat{CFD} = 60^\circ$ nên $\widehat{CED} = 30^\circ$.

#### Cách 4 (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Cách 4">
  <figcaption>Hình 4</figcaption>
</figure>

Lấy $M$ trên tia phân giác góc $BCD$ sao cho $\widehat{ABM} = 30^\circ$. Do $\triangle BCD$ cân tại $C$ nên $CM$ là đường trung trực của cạnh $BD$, suy ra $BM = DM$.

Mặt khác $\widehat{DBM} = 60^\circ$ nên $\triangle DBM$ đều.

Từ giả thiết có $\widehat{DBE} = 30^\circ$, dẫn đến $BE$ là phân giác của góc $DBM$. Suy ra $BE$ là đường trung trực của $DM$ nên $\triangle AMD$ cân tại $A$. Do đó $\widehat{MAC} = 40^\circ$. Lại có $\widehat{MCA} = 40^\circ$, suy ra $\widehat{AMC} = 100^\circ$.

Xét $\triangle AMC$ có $E$ là giao điểm của hai đường phân giác nên $ME$ là phân giác của góc $AMC$, suy ra $\widehat{AME} = \widehat{CME} = 50^\circ$. Do $\widehat{CMD} = 30^\circ$ nên $\widehat{EMD} = 20^\circ = \widehat{ECD}$. Do đó $MEDC$ là tứ giác nội tiếp. Suy ra $\widehat{CMD} = \widehat{CED}$ (cùng chắn cung $CD$). Vậy $\widehat{CED} = 30^\circ$.

#### Cách 5 (h. 5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Cách 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $B'$ là điểm đối xứng với $B$ qua $AC$ và $C'$ đối xứng với $C$ qua $AB$. Ta có $\widehat{AB'D} = \widehat{ABD} = 30^\circ$. Vì $\widehat{B'AC'} = 60^\circ$ và $AB' = AC'$ nên $\triangle AC'B'$ đều và $B'D$ là trung trực của $AC'$.

Mặt khác $\widehat{AC'E} = \widehat{ACE} = \widehat{EAC'} = 20^\circ$ nên $\triangle EAC'$ cân tại $E$, do đó $E$ thuộc trung trực của $AC'$, hay $E, D, B'$ thẳng hàng. Từ đó với lưu ý $\widehat{BEC} = \widehat{BAB'} = 40^\circ$, ta thấy $CE \parallel AB'$, vậy $\widehat{CED} = \widehat{AB'D} = 30^\circ$.

#### Cách 6 (h. 6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6 — Cách 6">
  <figcaption>Hình 6</figcaption>
</figure>

Vẽ phân giác $CK$ của góc $ACB$, ta có $\widehat{BKC} = 60^\circ$.

Ta có $\triangle CBK = \triangle CDK$ (c.g.c). Suy ra $\widehat{CKD} = 60^\circ$.

Xét $\triangle CKD$ có $E$ là giao điểm của phân giác trong tại $C$ và phân giác ngoài tại $K$, do đó $DE$ là phân giác ngoài tại $D$.

Ta có $\widehat{KDE} = \widehat{EDA} = \dfrac{1}{2}(180^\circ - \widehat{KDC}) = 50^\circ$, suy ra $\widehat{CED} = \widehat{ADE} - \widehat{DCE} = 50^\circ - 20^\circ = 30^\circ$.

#### Cách 7 (h. 7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7 — Cách 7">
  <figcaption>Hình 7</figcaption>
</figure>

Dựng đường tròn tâm $C$, bán kính $CE$. Đường tròn này cắt tia $CB$ tại $U$ và cắt $AC$ tại $V$.

Ta có $CE = CU$ và $\widehat{BCE} = 60^\circ$ nên $\triangle CEU$ đều, do đó $EU = EC$ và $\widehat{CEU} = 60^\circ$.

Vì $\widehat{CEB} = 40^\circ$ nên $\widehat{BEU} = 20^\circ$.

Lại có $\triangle ACE$ cân nên $AE = CE$, do đó $AE = EU$.

Có $\triangle AEV = \triangle EUB$ ($AE = EU$, $\widehat{EAV} = \widehat{UEB} = 20^\circ$, $AV = AC - CV = AB - EC = AC - AE = EB$) nên $EV = BU$ và $\widehat{AVE} = \widehat{EBU} = 180^\circ - \widehat{ABC} = 180^\circ - 80^\circ = 100^\circ$.

Mặt khác $BU = CU - BC = CV - CD = DV$ nên $EV = DV$. Do đó $\triangle EVD$ cân tại $V$, suy ra $\widehat{DEV} = \dfrac{1}{2}\widehat{AVE} = 50^\circ$.

Ta có $\triangle CVE$ cân tại $C$ có $\widehat{ECV} = 20^\circ$, suy ra $\widehat{CEV} = \widehat{CVE} = 80^\circ$. Từ đó $\widehat{CED} = \widehat{CEV} - \widehat{DEV} = 80^\circ - 50^\circ = 30^\circ$.

#### Cách 8 (h. 8)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8 — Cách 8">
  <figcaption>Hình 8</figcaption>
</figure>

Từ $E$ vẽ $EM \perp AC$, tia $ME$ cắt phân giác của góc $ACB$ tại $N$. $CN$ cắt $AB$ tại $K$ và cắt $BD$ tại $P$.

Ta có $\widehat{CBD} = \widehat{CDB} = 50^\circ$ nên $\triangle CBD$ cân, suy ra $CP$ là trung trực của $BD$, nên $\triangle KBD$ cân. Do đó $\widehat{AKD} = 2\widehat{KBD} = 60^\circ$.

Lại có $\triangle AEC$ cân ($\widehat{EAC} = \widehat{ECA} = 20^\circ$) nên
$$\widehat{AEM} = \widehat{MEC} = 70^\circ \qquad (1)$$
và $EM$ cũng là trung trực của $AC$, do đó $\triangle ANC$ cân. Từ đó $\widehat{NAE} = \widehat{DAE} = 20^\circ$.

Có $\triangle ANK = \triangle ADK$ (c.g.c) nên $AN = AD$, hay $\triangle AND$ cân, suy ra $AE \perp ND$. Vậy $E$ là trực tâm $\triangle AND$ nên $DE \perp AN$. Từ đó $\widehat{ADE} = 50^\circ \Rightarrow \widehat{MED} = 40^\circ \qquad (2)$.

Từ $(1)$ và $(2)$ có $\widehat{CED} = 30^\circ$.

#### Cách 9 (h. 9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h9.svg' | relative_url }}" alt="Hình 9 — Cách 9">
  <figcaption>Hình 9</figcaption>
</figure>

Lấy $F$ trên $AB$ sao cho $\widehat{DCF} = 60^\circ \Rightarrow \widehat{FCB} = 20^\circ \Rightarrow \triangle BCF$ cân ($\widehat{CFB} = \widehat{CBF} = 80^\circ$), nên $CF = CB$. Ta có $\triangle BCD$ cân ($\widehat{CBD} = \widehat{CDB} = 50^\circ$) suy ra $CB = CD$.

Từ đó $CF = CD$ mà $\widehat{DCF} = 60^\circ$ nên $\triangle CDF$ đều, do đó $\widehat{FCE} = 40^\circ = \widehat{FEC}$ nên $FE = FC$, suy ra $FE = FD$.

Vậy $\triangle FED$ cân tại $F$.

Vì $\widehat{EFD} = 40^\circ$, suy ra $\widehat{FED} = 70^\circ$.

Ta có $\widehat{CED} = \widehat{FED} - \widehat{FEC} = 70^\circ - 40^\circ = 30^\circ$.

#### Cách 10 (h. 10) *(dành cho bậc THPT)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-01-h10.svg' | relative_url }}" alt="Hình 10 — Cách 10">
  <figcaption>Hình 10</figcaption>
</figure>

Đặt $x = \widehat{CED}$ thì $\widehat{CDE} = 160^\circ - x$.

Trong $\triangle CDE$, có
$$\frac{CE}{\sin(160^\circ - x)} = \frac{CD}{\sin x}$$
hay
$$\frac{CE}{CD} = \frac{\sin(160^\circ - x)}{\sin x}. \qquad (1)$$

Trong $\triangle BCE$ có
$$\frac{CE}{\sin 80^\circ} = \frac{BC}{\sin 40^\circ}$$
hay
$$\frac{CE}{BC} = \frac{2\sin 40^\circ \cos 40^\circ}{\sin 40^\circ} = 2\cos 40^\circ. \qquad (2)$$

Do $\triangle BCD$ cân nên $CD = BC$. $\qquad (3)$

Từ $(1)$, $(2)$ và $(3)$ suy ra
$$\sin(160^\circ - x) = 2\cos 40^\circ \cdot \sin x.$$

Áp dụng công thức $\sin(180^\circ - a) = \sin a$ ta có
$$\sin(20^\circ + x) = 2\sin x \cdot \cos 40^\circ \quad (= 2\cos(60^\circ - 20^\circ)\cdot \sin x)$$
$$\Leftrightarrow \sin 20^\circ \cdot \cos x + \cos 20^\circ \cdot \sin x = \cos 20^\circ \sin x + \sqrt{3}\sin 20^\circ \cdot \sin x$$
hay $\sin 20^\circ \cdot \cos x = \sqrt{3}\sin 20^\circ \cdot \sin x \Rightarrow \cot x = \sqrt{3}$.

Vậy $x = 30^\circ$. Từ đó $\widehat{CED} = 30^\circ$.

Cuối cùng xin nêu một bài toán cũng rất lí thú và quen thuộc, các bạn hãy tìm xem có bao nhiêu cách giải chúng?

### Bài toán 2

*Cho tam giác $ABC$ cân tại $A$ ($\widehat{BAC} = 20^\circ$). Lấy $E$ trên $AB$ sao cho $AE = BC$. Tính số đo góc $ACE$.*

**Gợi ý:**

- **Cách 1.** Dựng đường tròn tâm $A$, bán kính $AB$. Lấy $U, V$ trên $(O)$ sao cho $\widehat{BAC} = \widehat{BAU} = \widehat{UAV} = 20^\circ$.
- **Cách 2.** Dựng tam giác $AEQ$ cân, với $\widehat{AQE} = 20^\circ$.
- **Cách 3.** Dựng tam giác $ACQ$ cân, với $\widehat{ACQ} = 20^\circ$.
- **Cách 4.** Lấy lần lượt các điểm $F$ trên $AB$, $D$ trên $AC$, $E'$ trên $AB$ sao cho $CB = CF = FD = DE'$, rồi chứng minh $E$ trùng $E'$.
- **Cách 5.** Lấy $E'$ trên $AB$ sao cho $\widehat{ACE'} = 10^\circ$. Chứng minh $AE' = BC$ từ đó $E$ trùng $E'$.
  - Trong $\triangle ACE'$ có $\dfrac{AE'}{\sin 10^\circ} = \dfrac{CE'}{\sin 20^\circ}$.
  - Trong $\triangle BCE'$ có $\dfrac{BC}{\sin 30^\circ} = \dfrac{CE'}{\sin 80^\circ} = \dfrac{CE'}{\cos 10^\circ}$.
