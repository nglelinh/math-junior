---
layout: thtt_article
title: "Từ một bài toán thi học sinh giỏi"
slug: "02-tu-mot-bai-toan-thi-hoc-sinh-gioi"
section: "Dành cho Trung học cơ sở"
author: "Đỗ Quang Minh (GV THCS Nguyễn Bá Ngọc, Tuy An, Phú Yên)"
issue: 422
month: "08"
year: 2012
magazine_pages: "3–5"
pages: "3–5"
lang: vi
permalink: /thtt/422/02-tu-mot-bai-toan-thi-hoc-sinh-gioi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Khi giải xong một bài toán mà đặc biệt là bài thi học sinh giỏi (HSG), các em thường hay thỏa mãn và không trao đổi gì thêm. Nhưng đằng sau lời giải đó thì biết bao nhiêu kết quả rất thú vị đang chờ chúng ta khai thác. Chúng ta hãy bắt đầu từ một bài toán thi HSG lớp 9 tỉnh Phú Yên năm học 2011 – 2012.*

**BÀI TOÁN GỐC.** *Cho tam giác $ABC$ có $AC = 3AB$, $\widehat{BAC} = 60^\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{ADB} = 30^\circ$. Trên đường thẳng vuông góc với $AD$ tại $D$ lấy điểm $E$ sao cho $DE = DC$ ($E$ và $A$ cùng phía đối với $BC$). Chứng minh rằng $AE \parallel BC$.*

**Lời giải.**

**Cách 1.** Gọi $M$ là giao điểm của $AC$ và $DE$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán gốc cách 1 và cách 2">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $\widehat{ADB} = 30^\circ$; $\widehat{ADM} = 90^\circ$ nên $\widehat{MDC} = 60^\circ$, vậy tam giác $DEC$ đều. Do đó

$$\triangle DMC \sim \triangle ABC \text{ (g.g)} \Rightarrow \frac{MD}{DC} = \frac{BA}{AC} = \frac{1}{3}.$$

Suy ra $DM = \dfrac{1}{3}DC = \dfrac{1}{3}DE \Rightarrow \dfrac{MD}{ME} = \dfrac{1}{2}$ (1).

Kẻ $CH \perp DE$ ($H \in DE$) thì $DH = HE = \dfrac{1}{2}DE$ và $\dfrac{MH}{MD} = \dfrac{1}{2}$ (do (1)).

Lại có $AD \parallel CH$ (cùng vuông góc với $DE$) nên theo định lí Thales, ta có

$$\frac{MC}{MA} = \frac{MH}{MD} = \frac{1}{2} \qquad (2)$$

Từ (1) và (2) có $AE \parallel DC$, hay $AE \parallel BC$ (đpcm).

**Cách 2.** (h. 1) Từ $\triangle DMC \sim \triangle ABC$ (g.g) $\Rightarrow \dfrac{DM}{DC} = \dfrac{AB}{AC} = \dfrac{1}{3}$.

Vậy $DM = \dfrac{1}{3}DC = \dfrac{1}{3}DE \Rightarrow \dfrac{MD}{ME} = \dfrac{1}{2}$.

Do tam giác $DEC$ đều nên $\widehat{MAB} = 60^\circ = \widehat{MDC}$. Suy ra tứ giác $ABDM$ nội tiếp. Do đó $\widehat{ABM} = \widehat{ADM} = 90^\circ$. Tam giác $ABM$ vuông tại $B$ có $\widehat{BAM} = 60^\circ$ nên $AM = 2AB$. Kết hợp với $AC = 3AB$, ta có $AM = 2CM \Leftrightarrow \dfrac{MC}{MA} = \dfrac{1}{2}$. Tương tự như trên ta cũng được điều phải chứng minh.

**Cách 3.** Gọi $N, F$ là các điểm thuộc đoạn thẳng $AC$ sao cho $AN = NF = FC = AB$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán gốc cách 3">
  <figcaption>Hình 2</figcaption>
</figure>

Từ $ABN$ là tam giác đều, suy ra $BN = NA = NF = \dfrac{1}{2}AF$. Do đó tam giác $ABF$ vuông tại $B$. Kết hợp với $\widehat{FAB} = 60^\circ$, ta có $\widehat{AFB} = 30^\circ = \widehat{ADB}$.

Suy ra tứ giác $AFDB$ nội tiếp $\Rightarrow \widehat{ADF} = \widehat{ABF} = 90^\circ \Rightarrow DA \perp DF \Rightarrow F \equiv M$ (với $M$ là giao điểm của $AC$ và $DE$). Vậy $\dfrac{MC}{MA} = \dfrac{FC}{FA} = \dfrac{1}{2}$. Và chứng minh như trên ta cũng có $\dfrac{MD}{ME} = \dfrac{1}{2}$. Ta cũng được điều phải chứng minh.

**Nhận xét 1.** Ở Cách 1 thì người giải chỉ dừng lại ở kiến thức lớp 8. Ở Cách 2 và 3 thì chúng ta dùng kiến thức lớp 9 (Tứ giác nội tiếp). Vậy qua lời giải ở Cách 2 và 3 thì chúng ta có thấy được điều gì không? Xin thưa là có đấy! Thật vậy nếu gọi $S$ là giao điểm của hai đường thẳng $AB$ và $DE$; $K$ là giao điểm của $AD$ và $BM$ thì $K$ là trực tâm của tam giác $AMS$, và do đó $SK \perp AC$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Trực tâm K và đường tròn ngoại tiếp tứ giác AECS">
  <figcaption>Hình 3</figcaption>
</figure>

Từ đó chúng ta có bài toán sau:

**Bài toán 1.** *Với giả thiết như bài toán gốc. Gọi $S$ là giao điểm của hai đường thẳng $AB$ và $DE$; $K$ là giao điểm của $AD$ và $BM$. Chứng minh rằng $SK \perp AC$.*

**Nhận xét 2.** Do $AE \parallel BC$, kết hợp với tam giác $DEC$ đều, suy ra $\widehat{AED} = \widehat{CDE} = \widehat{CED} = 60^\circ$. Vậy $ED$ là tia phân giác của góc $AEC$. Từ đó ta có bài toán sau:

**Bài toán 2.** *Với giả thiết như bài toán gốc. Chứng minh rằng $ED$ là tia phân giác của góc $AEC$.*

**Nhận xét 3.** Ta có $\widehat{SAC} = \widehat{SEC} = 60^\circ$ nên tứ giác $AECS$ nội tiếp $\Rightarrow \widehat{ACS} = \widehat{AES} = 60^\circ$. Do đó $\widehat{SAC} = \widehat{ACS} = 60^\circ$, suy ra tam giác $ACS$ đều. Và như thế ta lại có một bài toán thú vị hơn.

**Bài toán 3.** *Cho tam giác $ABC$ có $AC = 3AB$ và $\widehat{BAC} = 60^\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{ADB} = 30^\circ$. Đường thẳng vuông góc với $AD$ tại $D$ cắt đường thẳng $AB$ tại $S$. Chứng minh rằng $ACS$ là tam giác đều.*

**Nhận xét 4.** Theo bài toán gốc thì khi giải bài toán 3 chúng ta phải dựng tam giác đều $DEC$. Do bốn điểm $A, E, C, S$ cùng nằm trên một đường tròn và $ACS$ là tam giác đều, nên $ED = EC$. Lại vì $\triangle DCS = \triangle ECA$ (c.g.c) nên $DS = EA$. Vậy $ED + DS = EC + EA \Rightarrow ES = EA + EC$.

Lại có tam giác $DEC$ đều, nên

$$HE = \frac{1}{2}EC; \quad HC = \frac{\sqrt{3}}{2}EC.$$

Do đó

$$ES^2 + EA^2 + EC^2 = ES^2 + (ES - EC)^2 + EC^2 = 2(ES^2 + EC^2 - ES \cdot EC) \qquad (3)$$

$$SC^2 = SH^2 + HC^2 = (ES - HE)^2 + \frac{3}{4}EC^2 = \left(ES - \frac{1}{2}EC\right)^2 + \frac{3}{4}EC^2 = ES^2 + EC^2 - ES \cdot EC \qquad (4)$$

Từ (3) và (4) suy ra $ES^2 + EA^2 + EC^2 = 2SC^2$, với chú ý rằng $SC = AC$. Đến đây ta lại có một bài toán mới.

**Bài toán 4.** *Với giả thiết như bài toán gốc. Chứng minh rằng $ES^2 + EA^2 + EC^2 = 2AC^2$.*

**Nhận xét 5.** Dễ thấy $\triangle ESA \sim \triangle ECM$ (g.g) $\Rightarrow \dfrac{EA}{EM} = \dfrac{ES}{EC} \Rightarrow \dfrac{1}{EM} = \dfrac{ES}{EA \cdot EC}$. Suy ra

$$\frac{1}{EM} = \frac{1}{EA} + \frac{1}{EC} \quad (\text{do } ES = EA + EC).$$

Và như thế một bài toán mới lại xuất hiện.

**Bài toán 5.** *Với giả thiết như bài toán gốc. Gọi $M$ là giao điểm của đường thẳng $DE$ với đường thẳng $AC$. Chứng minh rằng*

$$\frac{1}{EM} = \frac{1}{EA} + \frac{1}{EC}.$$

**Nhận xét 6.** (h. 4). Gọi $P, Q, R$ lần lượt là hình chiếu vuông góc của $E$ trên $AC, CS, SA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình chiếu vuông góc P, Q, R của E lên AC, CS, SA">
  <figcaption>Hình 4</figcaption>
</figure>

Dễ thấy $\widehat{SAE} < 90^\circ$ và tứ giác $AECS$ nội tiếp. Khi đó điểm $R$ thuộc đoạn $SA$ và điểm $Q$ thuộc tia đối của tia $CS$.

Ta có $\triangle ECP \sim \triangle ESR$ (g.g) và $\triangle EPA \sim \triangle EQS$ (g.g) $\Rightarrow \dfrac{EP}{ER} = \dfrac{EC}{ES}$ và $\dfrac{EP}{EQ} = \dfrac{EA}{ES}$

$$\Rightarrow \frac{EP}{EQ} + \frac{EP}{ER} = \frac{EA}{ES} + \frac{EC}{ES} = 1 \quad (\text{do } EA + EC = ES).$$

Do đó $\dfrac{1}{EQ} + \dfrac{1}{ER} = \dfrac{1}{EP}$. Ta lại có bài toán:

**Bài toán 6.** *Với giả thiết của Bài toán 5. Đường thẳng $DE$ cắt đường thẳng $AB$ tại $S$. Gọi $P, Q, R$ lần lượt là hình chiếu vuông góc của $E$ trên $AC, CS, SA$. Chứng minh rằng*

$$\frac{1}{EQ} + \frac{1}{ER} = \frac{1}{EP}.$$

**Nhận xét 7.** Gọi $I$ là hình chiếu vuông góc của $S$ trên $AC$ (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hình chiếu vuông góc I của S trên AC">
  <figcaption>Hình 5</figcaption>
</figure>

Ta có $S_{SAC} = S_{ESA} + S_{ESC} - S_{EAC}$

$$\Leftrightarrow \frac{1}{2}AC \cdot SI = \frac{1}{2}SA \cdot ER + \frac{1}{2}SC \cdot EQ - \frac{1}{2}AC \cdot EP$$

$$\Leftrightarrow SI = ER + EQ - EP \quad (\text{do } AC = SA = SC)$$

$$\Leftrightarrow SI^2 = ER^2 + EQ^2 + EP^2 + 2(ER \cdot EQ - ER \cdot EP - EQ \cdot EP) \qquad (5)$$

Theo bài toán 6, ta có $\dfrac{1}{EP} = \dfrac{1}{EQ} + \dfrac{1}{ER} \Rightarrow ER \cdot EQ - ER \cdot EP - EQ \cdot EP = 0$ (6).

Từ (5) và (6) suy ra $SI^2 = ER^2 + EQ^2 + EP^2$. Với chú ý rằng $SI = \dfrac{\sqrt{3}}{2}AC$. Từ đó ta có:

**Bài toán 7.** *Với giả thiết như Bài toán 6. Chứng minh rằng $ER^2 + EQ^2 + EP^2 = \dfrac{3}{4}AC^2$.*

Cuối cùng, mời các bạn cùng thử sức khám phá với một bài toán được trích trong đề thi HSG Toán lớp 9 của tỉnh Phú Yên năm học 2007 – 2008 có nội dung như sau:

*Cho hai đường tròn $(O_1, R_1)$ và $(O_2, R_2)$ (với $R_1 < R_2$) cắt nhau tại $M$ và $P$. Gọi $MA$ là dây cung của $(O_1)$ tiếp xúc với $(O_2)$ tại $M$; $MB$ là dây cung của $(O_2)$ tiếp xúc với $(O_1)$ tại $M$. Trên tia $MP$ lấy đoạn $PH = MP$. Từ $O_1$ kẻ đường vuông góc với $MA$, từ $O_2$ kẻ đường vuông góc với $MB$, hai đường này cắt nhau tại $S$. Chứng minh rằng $PS$ vuông góc với $MH$ và từ đó suy ra tứ giác $MAHB$ nội tiếp được trong một đường tròn.*
