---
layout: thtt_article
title: "Ứng dụng tính chất của khối tứ diện vuông vào bài toán tính khoảng cách"
slug: "04-ung-dung-tinh-chat-cua-khoi-tu-dien-vuong-vao-bai-toan-tinh-khoang-cach"
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Nguyễn Ngọc Xuân (GV THPT chuyên Hoàng Văn Thụ, Hòa Bình)"
issue: 455
month: "05"
year: 2015
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/455/04-ung-dung-tinh-chat-cua-khoi-tu-dien-vuong-vao-bai-toan-tinh-khoang-cach/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Trong bài viết này, tác giả trình bày cách tiếp cận bài toán tính khoảng cách trong hình học không gian nhờ áp dụng công thức tính chiều cao của khối tứ diện vuông, phục vụ ôn luyện kì thi THPT Quốc gia.

**Bài toán mở đầu** *(Bài 17 trang 103, SGK Hình học Nâng cao lớp 11).* Cho hình tứ diện $OABC$ có ba cạnh $OA, OB, OC$ đôi một vuông góc.

- a) Chứng minh tam giác $ABC$ có ba góc nhọn.
- b) Chứng minh hình chiếu vuông góc $H$ của $O$ trên mặt phẳng $(ABC)$ trùng với trực tâm của tam giác $ABC$.
- c) Chứng minh đẳng thức:

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}.$$

Độ dài $OH = h$ chính là khoảng cách từ $O$ đến mặt phẳng $(ABC)$. Nhờ công thức này, ta tính được khoảng cách từ một điểm đến mặt phẳng cũng như khoảng cách giữa hai đường thẳng chéo nhau một cách gọn gàng.

## Dạng 1. Khoảng cách từ một điểm đến một mặt phẳng

**Bài toán 1.** Cho hình lăng trụ $ABC.A'B'C'$ với $AB = a, BC = 2a, \widehat{ABC} = 60^\circ$. Hình chiếu vuông góc của $A'$ lên $(ABC)$ trùng với trọng tâm $G$ của $\triangle ABC$, góc giữa $AA'$ và mặt đáy bằng $60^\circ$. Tính $V_{A'.ABC}$ và khoảng cách từ $G$ đến mặt phẳng $(A'BC)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h2.svg' | relative_url }}" alt="Hình 2 — Đáy ABC">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải (h.1, h.2).** Theo định lí côsin trong $\triangle ABC$:

$$AC^2 = AB^2 + BC^2 - 2AB \cdot BC \cos 60^\circ = a^2 + 4a^2 - 2 \cdot a \cdot 2a \cdot \frac{1}{2} = 3a^2 \Rightarrow AC = a\sqrt{3}.$$

Vì $AC^2 + AB^2 = BC^2$ nên $\triangle ABC$ vuông tại $A$. Do $A'G \perp (ABC)$ nên $(AA'; (ABC)) = \widehat{A'AG} = 60^\circ$. Ta có $AG = \dfrac{2}{3}AI = \dfrac{2}{3}a$, suy ra $A'G = AG \tan 60^\circ = \dfrac{2a\sqrt{3}}{3}$. Từ đó $V_{A'.ABC} = \dfrac{a^3}{3}$.

- Đặt $d(G, (A'BC)) = h$. Kẻ $GH \parallel AB$, $GK \parallel AC$ ($H, K \in BC$) suy ra $GH \perp GK$. Ta có $GH = \dfrac{1}{3}AB = \dfrac{a}{3}$ và $GK = \dfrac{1}{3}AC = \dfrac{a\sqrt{3}}{3}$.
- Vì $GA' \perp (GHK)$ nên $G.A'HK$ là tứ diện vuông, suy ra:

$$\frac{1}{h^2} = \frac{1}{A'G^2} + \frac{1}{GH^2} + \frac{1}{GK^2} = \frac{3}{4a^2} + \frac{9}{a^2} + \frac{3}{a^2} = \frac{51}{4a^2} \Rightarrow h = \frac{2a}{\sqrt{51}}. \;\blacksquare$$

**Bài toán 2.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$. Hình chiếu vuông góc của $S$ lên $(ABCD)$ trùng với trọng tâm $G$ của $\triangle ABD$, cạnh $SD$ tạo với đáy $(ABCD)$ góc $60^\circ$. Tính thể tích khối chóp $S.ABCD$ và khoảng cách từ $A$ tới $(SBC)$ theo $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 2">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h4.svg' | relative_url }}" alt="Hình 4 — Hình vuông đáy ABCD">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải (h.3, h.4).**
- $S_{ABCD} = a^2$. Do $G$ là trọng tâm $\triangle ABD$ và $SG \perp (ABCD)$ nên $(SD, (ABCD)) = \widehat{SDG} = 60^\circ$. Gọi $I$ là trung điểm $AB$, ta có $DG = \dfrac{2}{3}DI = \dfrac{a\sqrt{5}}{3}$ và $SG = DG \tan 60^\circ = \dfrac{a\sqrt{15}}{3}$, vì thế $V_{S.ABCD} = \dfrac{1}{3}SG \cdot S_{ABCD} = \dfrac{a^3\sqrt{15}}{9}$.
- Vì $\dfrac{AC}{GC} = \dfrac{3}{2}$ nên $d(A, (SBC)) = \dfrac{3}{2}d(G, (SBC)) = \dfrac{3}{2}h$. Kẻ $GJ \parallel BD$ ($J \in BC$) suy ra $GJ \perp GC$; lại có $SG \perp (GJC)$ nên $G.SCJ$ là tứ diện vuông đỉnh $G$. Tam giác $GJC$ vuông cân tại $G$ nên $GJ = GC = \dfrac{2}{3}a\sqrt{2}$. Do đó:

$$\frac{1}{h^2} = \frac{1}{SG^2} + \frac{1}{GC^2} + \frac{1}{GJ^2} = \frac{9}{15a^2} + \frac{9}{8a^2} + \frac{9}{8a^2} = \frac{57}{20a^2} \Rightarrow h = \frac{2a\sqrt{5}}{\sqrt{57}}.$$

Suy ra $d(A; (SBC)) = \dfrac{3\sqrt{5}a}{\sqrt{57}}$. $\blacksquare$

## Dạng 2. Khoảng cách giữa hai đường thẳng chéo nhau

**Bài toán 3.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi tâm $I$, $AB = 2a$, $BD = \sqrt{3}AC$, mặt bên $SAB$ là tam giác cân đỉnh $A$. Hình chiếu vuông góc của $S$ lên đáy trùng với trung điểm $H$ của $AI$. Tính thể tích khối chóp $S.ABCD$ và khoảng cách giữa $SB$ và $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 3">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải (h.5).**
- Tam giác $SAB$ cân tại $A$ nên $SA = AB = 2a$. Đặt $x = AI > 0$, ta có $BD = \sqrt{3}AC \Rightarrow BI = \sqrt{3}x$. Vì $AI^2 + BI^2 = AB^2$ nên $x^2 + 3x^2 = 4a^2 \Rightarrow x = a$.
- Do đó $S_{ABCD} = \dfrac{1}{2}AC \cdot BD = 2\sqrt{3}a^2$; $SH^2 = SA^2 - AH^2 = 4a^2 - \dfrac{a^2}{4} = \dfrac{15a^2}{4} \Rightarrow SH = \dfrac{a\sqrt{15}}{2}$. Vậy $V_{S.ABCD} = \dfrac{1}{3}SH \cdot S_{ABCD} = a^3\sqrt{5}$.
- Vì $CD \parallel (SAB)$ nên $d(CD; SB) = d(CD; (SAB)) = d(C; (SAB)) = 4d(H; (SAB)) = 4h$ ($h > 0$). Gọi $E$ là trung điểm $AB$, ta có $\overrightarrow{HE} = \dfrac{1}{2}\overrightarrow{IB}$, suy ra $AH \perp HE$ và $HE = \dfrac{1}{2}IB = \dfrac{a\sqrt{3}}{2}$, dẫn đến $H.SAE$ là tứ diện vuông đỉnh $H$. Ta có:

$$\frac{1}{h^2} = \frac{1}{SH^2} + \frac{1}{HA^2} + \frac{1}{HE^2} = \frac{4}{15a^2} + \frac{4}{a^2} + \frac{4}{3a^2} = \frac{28}{5a^2} \Rightarrow h = \frac{a\sqrt{35}}{14}.$$

Vậy $d(CD; SB) = \dfrac{2\sqrt{35}}{7}a$. $\blacksquare$

*Lời bình.* Nếu $d_1, d_2$ là hai đường thẳng chéo nhau và $(P)$ chứa $d_1$ song song với $d_2$ thì với mọi $M \in d_2$, ta có $d(d_1; d_2) = d(M; (P))$. Như vậy ta quy bài toán khoảng cách hai đường thẳng chéo nhau về Dạng 1.

**Bài toán 4.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành với $AB = 2a, BC = a\sqrt{2}, BD = a\sqrt{6}$. Hình chiếu vuông góc của $S$ lên $(ABCD)$ là trọng tâm $G$ của $\triangle BCD$, biết $SG = 2a$. Tính thể tích $V$ khối chóp $S.ABCD$ và khoảng cách giữa $AC$ và $SB$ theo $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 4">
  <figcaption>Hình 6</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h7.svg' | relative_url }}" alt="Hình 7 — Mặt đáy bài toán 4">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải (h.6, h.7).**
- Vì $CD^2 + BC^2 = 4a^2 + 2a^2 = 6a^2 = BD^2$ (bản in ghi $AC^2$) nên $ABCD$ là hình chữ nhật, do đó $V_{S.ABCD} = \dfrac{4\sqrt{2}}{3}a^3$.
- Kẻ đường thẳng qua $B$ song song với $AC$ cắt $DC$ và $DA$ tại $I$ và $J$. Qua $G$ kẻ $GH \parallel ID$ ($H \in BI$) và $GK \parallel AD$ ($K \in BJ$) suy ra $GH \perp GK$, dẫn đến $G.SKH$ là tứ diện vuông.
- Do $AC \parallel (SIJ)$ và $SB \subset (SIJ)$ nên $d(AC; SB) = d(AC; (SIJ)) = d(G; (SHK)) = h$. Ta tính được $GH = AB = 2a$, $GK = BC = a\sqrt{2}$. Từ đó:

$$\frac{1}{h^2} = \frac{1}{GS^2} + \frac{1}{GH^2} + \frac{1}{GK^2} = \frac{1}{4a^2} + \frac{1}{4a^2} + \frac{1}{2a^2} = \frac{1}{a^2} \Rightarrow h = a.$$

Vậy $d(AC; SB) = a$. $\blacksquare$

**Bài toán 5.** Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật với $AB = a, BC = a\sqrt{3}$. Hai mặt phẳng $(SAC)$ và $(SBD)$ cùng vuông góc với đáy. Điểm $I$ thuộc đoạn $SC$ sao cho $SC = 3IC$. Tính thể tích khối chóp $S.ABCD$ và khoảng cách giữa hai đường thẳng $AI$ và $SB$ biết rằng $AI \perp SC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h8.svg' | relative_url }}" alt="Hình 8 — Bài toán 5">
  <figcaption>Hình 8</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-h9.svg' | relative_url }}" alt="Hình 9 — Mặt đáy bài toán 5">
  <figcaption>Hình 9</figcaption>
</figure>

**Lời giải (h.8, h.9).**
- Gọi $O$ là tâm hình chữ nhật $ABCD$, suy ra $SO \perp (ABCD)$. Ta có $AC = \sqrt{AB^2 + BC^2} = 2a \Rightarrow OC = a$. Do $AI \perp SC$ nên $\triangle SOC \sim \triangle AIC \Rightarrow \dfrac{CI}{CO} = \dfrac{CA}{CS} \Rightarrow SC = a\sqrt{6} \Rightarrow SO = a\sqrt{5}$. Vì thế $V_{S.ABCD} = \dfrac{a^3\sqrt{15}}{3}$.
- Kẻ $IM \parallel SB$ ($M \in BC$) $\Rightarrow SB \parallel (AIM)$, suy ra $d(SB; AI) = d(SB; (AIM)) = d(B; (AIM))$.
- Kẻ $IH \parallel SO$ ($H \in OC$) $\Rightarrow IH \perp (ABCD)$ và $\dfrac{HC}{OC} = \dfrac{IC}{SC} = \dfrac{1}{3}$. Ta có $d(B, (AIM)) = 2d(C; (AIM)) = 2 \cdot \dfrac{6}{5} d(H; (AIM)) = \dfrac{12}{5}h$.
- Kẻ $HE \parallel AD, HF \parallel DC$ ($E, F \in AM$) $\Rightarrow HE \perp HF$; mà $IH \perp (HEF)$ nên $H.IEF$ là tứ diện vuông tại $H$. Với $IH = \dfrac{1}{3}SO = \dfrac{a\sqrt{5}}{3}$, $HE = \dfrac{5}{6}MC = \dfrac{5}{6} \cdot \dfrac{1}{3}BC = \dfrac{5a\sqrt{3}}{18}$, $HF = \dfrac{5}{4}MN = \dfrac{5}{4} \cdot \dfrac{1}{3}AB = \dfrac{5}{12}a$, ta có:

$$\frac{1}{h^2} = \frac{1}{IH^2} + \frac{1}{HE^2} + \frac{1}{HF^2} = \frac{297}{25a^2} \Rightarrow h = \frac{5a}{3\sqrt{33}}.$$

Vậy $d(AI; SB) = \dfrac{12}{5} \cdot \dfrac{5a}{3\sqrt{33}} = \dfrac{4a}{\sqrt{33}}$. $\blacksquare$

## Bài tập

**1.** Cho hình hộp $ABCD.A'B'C'D'$ có đáy $ABCD$ là hình thoi cạnh $a$, tâm $O$ và $\widehat{ABC} = 120^\circ$. Góc giữa cạnh bên $AA'$ và mặt đáy $(ABCD)$ bằng $60^\circ$. Đỉnh $A'$ cách đều các đỉnh $A, B, D$. $M$ là trung điểm của $CD$. Tính thể tích khối hộp $ABCD.A'B'C'D'$ và khoảng cách từ $M$ đến mặt phẳng $(A'BD)$.

**2.** Cho khối lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông tại $B$ với $AB = a, AA' = 2a, A'C = 3a$. Gọi $M$ là trung điểm cạnh $CA'$, $I$ là giao điểm của $AM$ và $A'C$. Tính theo $a$ thể tích khối chóp $I.ABC$ và khoảng cách từ $A$ đến mặt phẳng $(IBC)$.

**3.** Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $2a$, mặt bên $(SAB)$ vuông góc với mặt phẳng $(ABCD)$ và $SA = a, SB = a\sqrt{3}$. Tính thể tích khối chóp $S.ABCD$ và khoảng cách giữa $AC$ và $SB$ theo $a$.

**4.** Cho hình chóp $S.ABC$ có $\triangle ABC$ vuông tại $A$; $2AC = BC = 2a$. Mặt phẳng $(SAC)$ tạo với $(ABC)$ góc $60^\circ$. Hình chiếu của $S$ lên $(ABC)$ là trung điểm $H$ của đoạn $BC$. Tính thể tích khối chóp $S.ABC$ và khoảng cách giữa $AH$ và $SB$.

**5.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $B$ với $AB = BC = a, AD = 2a$, tam giác $SAB$ cân tại đỉnh $S$ nằm trong mặt phẳng vuông góc với đáy, mặt phẳng $(SCD)$ tạo với mặt phẳng đáy góc $60^\circ$. Tính theo $a$ thể tích khối chóp $S.ABCD$ và khoảng cách giữa $AB$ và $SD$.

### Hướng dẫn giải

1. $V_{ABCD.A'B'C'D'} = \dfrac{a^3\sqrt{3}}{2}$; $d(M; (A'BD)) = \dfrac{3\sqrt{13}a}{26}$.
2. $V_{I.ABC} = \dfrac{4}{9}a^3$; $d(A; (IBC)) = \dfrac{2\sqrt{5}a}{5}$.
3. $V_{S.ABCD} = \dfrac{2\sqrt{3}}{3}a^3$; $d(AC; SB) = \dfrac{2}{\sqrt{5}}a$.
4. Lấy $K$ là trung điểm $AC$ suy ra $AC \perp (SHK) \Rightarrow ((SAC); (ABC)) = \widehat{SKH} = 60^\circ$, nên $SH = HK \tan 60^\circ = \dfrac{3a}{2}$ và $V_{S.ABC} = \dfrac{\sqrt{3}a^3}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-bt4a.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài tập 4 (không gian)">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-bt4b.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài tập 4 (mặt đáy)">
</figure>

Dựng $\overrightarrow{AI} = \overrightarrow{HB} \Rightarrow AH \parallel BI \Rightarrow AH \parallel (SBI)$, suy ra $d(AH; SB) = d(H; (SBI)) = h$. Do $AHBI$ là hình bình hành và $H$ là trung điểm $BC$ nên $HI \parallel AC$. Kẻ $HJ \parallel AB$ ($J \in IB$) thì $HI \perp HJ$ và $SH \perp (HIJ)$ nên $H.SIJ$ là tứ diện vuông với $HI = AC = a, HJ = AB = a\sqrt{3}$. Từ $\dfrac{1}{h^2} = \dfrac{1}{HS^2} + \dfrac{1}{HI^2} + \dfrac{1}{HJ^2}$ suy ra $h = \dfrac{3a}{4}$.

5. Gọi $H$ là trung điểm $AB$ thì $SH \perp (ABCD)$. Kẻ $HK \perp CD$ thì $\widehat{SKH} = 60^\circ$. Kéo dài $CD$ cắt $AB$ tại $E$ thì $\triangle ADE$ vuông cân tại $A \Rightarrow AC \perp ED \Rightarrow HK \parallel AC \Rightarrow HK = \dfrac{3}{4}AC = \dfrac{3a\sqrt{2}}{4}$. Suy ra $SH = HK \tan 60^\circ = \dfrac{3\sqrt{6}a}{4}$ và $V_{S.ABCD} = \dfrac{3\sqrt{6}}{8}a^3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-bt5a.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài tập 5 (không gian)">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/tudien-bt5b.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài tập 5 (mặt đáy)">
</figure>

Trong $(ABCD)$ dựng $\overrightarrow{DF} = \overrightarrow{AB}$ suy ra $AB \parallel (SDF) \Rightarrow d(AB; SD) = d(H; (SDF)) = h$. Kẻ $HV \parallel AC, HU \parallel CD$ ($U, V \in DF$) thì $HU = HV = ED = 2a\sqrt{2}$, $HU \perp HV$ và $SH \perp (HUV)$ nên $H.SUV$ là tứ diện vuông. Do đó:

$$\frac{1}{h^2} = \frac{1}{HS^2} + \frac{1}{HU^2} + \frac{1}{HV^2} = \frac{16}{54a^2} + \frac{1}{8a^2} + \frac{1}{8a^2} = \frac{59}{108a^2} \Rightarrow h = \frac{6\sqrt{177}}{59}a. \;\blacksquare$$
