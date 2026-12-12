---
layout: thtt_article
title: "Ứng dụng một tính chất của tứ diện vuông trong việc tính khoảng cách giữa các yếu tố trong không gian"
slug: "ung-dung-tinh-chat-tu-dien-vuong-tinh-khoang-cach"
section: "Phương pháp giải toán"
author: "Phạm Duy Khánh – Nguyễn Thị Thùy Linh (GV THPT Quỳ Châu, Nghệ An)"
issue: 567
month: 9
year: 2024
magazine_pages: "33–42"
pages: "33–42"
lang: vi
permalink: /thtt/567/ung-dung-tinh-chat-tu-dien-vuong-tinh-khoang-cach/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Tứ diện vuông là một khái niệm quen thuộc trong chương trình toán phổ thông, trong tứ diện vuông $OABC$ (tứ diện có ba cạnh $OA, OB, OC$ đôi một vuông góc với nhau) có một tính chất là
$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}$$
với $h$ là khoảng cách từ $O$ đến mặt phẳng $(ABC)$ và $OA = a, OB = b, OC = c$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-0.svg' | relative_url }}" alt="Tứ diện vuông OABC có OA=a, OB=b, OC=c và đường cao OH=h">
  <figcaption>Tứ diện vuông $OABC$ với $\dfrac{1}{h^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$</figcaption>
</figure>

Tính chất trên đã được khai thác rất nhiều vào việc chứng minh cũng như sáng tạo các bài toán bất đẳng thức hình học nói riêng hay các vấn đề khác của bộ môn hình không gian nói chung. Trong bài viết này tác giả khai thác tính chất đó vào việc tính khoảng cách giữa các yếu tố trong không gian, điều đó thể hiện qua nội dung sau:

## 1. KHOẢNG CÁCH TỪ MỘT ĐIỂM ĐẾN MỘT MẶT PHẲNG

### 1.1. Các bài toán về hình chóp

**Thí dụ 1.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$, $SA$ vuông góc với mặt phẳng $(ABC)$; góc giữa đường thẳng $SB$ và mặt phẳng $(ABC)$ bằng $60^\circ$. Gọi $M$ là trung điểm cạnh $AB$. Tính khoảng cách từ $B$ đến $(SMC)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-1.svg' | relative_url }}" alt="Hình minh họa Mục 1.1 Thí dụ 1 — Hình chóp S.ABC, điểm M, P, G">
  <figcaption>Hình minh họa Thí dụ 1 (Mục 1.1)</figcaption>
</figure>

Ta có $SA = AB \cdot \tan 60^\circ = a\sqrt{3}$. Dựng $\triangle ACP$ vuông tại $A$ ($P \in CM$) $\Rightarrow AP = AC \cdot \tan 30^\circ = \dfrac{a\sqrt{3}}{3}$.
Gọi $G$ là hình chiếu vuông góc của $A$ trên mặt phẳng $(SPC)$, ta có $AS, AP, AC$ đôi một vuông góc với nhau và
$$d\bigl(B; (SMC)\bigr) = d\bigl(A; (SMC)\bigr) = AG.$$
Trong tứ diện vuông $ASPC$ có:
$$\frac{1}{AG^2} = \frac{1}{AS^2} + \frac{1}{AP^2} + \frac{1}{AC^2} = \frac{1}{(a\sqrt{3})^2} + \frac{1}{\left(\dfrac{a\sqrt{3}}{3}\right)^2} + \frac{1}{a^2} = \frac{13}{3a^2} \Rightarrow AG = \sqrt{\frac{3}{13}}\,a = \frac{a\sqrt{39}}{13}.$$
Vậy $d\bigl(B; (SMC)\bigr) = AG = \dfrac{a\sqrt{39}}{13}$.

---

**Thí dụ 2.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác cân, $BA = BC = a$ và $\widehat{BAC} = 30^\circ$. Cạnh bên $SA$ vuông góc với mặt phẳng đáy và $SA = a$. Gọi $D$ là điểm đối xứng với $B$ qua $AC$. Tính khoảng cách từ $B$ đến mặt phẳng $(SCD)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-2.svg' | relative_url }}" alt="Hình minh họa Mục 1.1 Thí dụ 2 — Hình chóp S.ABCD và tứ diện vuông IJDC">
  <figcaption>Hình minh họa Thí dụ 2 (Mục 1.1)</figcaption>
</figure>

Gọi $I$ là trung điểm của $AC \Rightarrow IC \perp ID$, từ $I$ kẻ $IJ \parallel SA$ ($J \in SC$) $\Rightarrow \dfrac{IJ}{SA} = \dfrac{IC}{AC} = \dfrac{1}{2} \Rightarrow IJ = \dfrac{SA}{2} = \dfrac{a}{2}$ ($IJ$ là đường trung bình của $\triangle SAC$). Gọi $H$ là hình chiếu của $I$ lên mặt phẳng $(SDC)$, ta có:
$$ID = IB = AB \cdot \sin 30^\circ = \frac{a}{2}, \qquad IA = IC = AB \cdot \cos 30^\circ = \frac{a\sqrt{3}}{2}.$$
Do $I$ là trung điểm của $BD$ suy ra $d\bigl(B; (SDC)\bigr) = 2d\bigl(I; (SDC)\bigr) = 2IH$.
Ta có $IJ, ID, IC$ đôi một vuông góc nên:
$$\frac{1}{IH^2} = \frac{1}{IJ^2} + \frac{1}{ID^2} + \frac{1}{IC^2} = \frac{1}{\left(\dfrac{a}{2}\right)^2} + \frac{1}{\left(\dfrac{a}{2}\right)^2} + \frac{1}{\left(\dfrac{a\sqrt{3}}{2}\right)^2} = \frac{28}{3a^2} \Rightarrow IH = \frac{a\sqrt{21}}{14}.$$
Vậy $d\bigl(B; (SDC)\bigr) = 2IH = \dfrac{a\sqrt{21}}{7}$.

---

**Thí dụ 3.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $A$, $\widehat{ABC} = 60^\circ$, $BC = 2a$. Gọi $H$ là hình chiếu vuông góc của $A$ trên $BC$, biết rằng $SH$ vuông góc với mặt đáy $(ABC)$ và $SA$ tạo với đáy $(ABC)$ một góc $60^\circ$. Tính khoảng cách từ điểm $B$ đến mặt phẳng $(SAC)$ theo $a$.*

**Lời giải.** Ta có $\triangle ABC$ vuông tại $A$ nên $AB = BC \cdot \cos 60^\circ = 2a \cdot \dfrac{1}{2} = a$; $AC = a\sqrt{3}$;
$$\frac{1}{AH^2} = \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{1}{a^2} + \frac{1}{3a^2} = \frac{4}{3a^2} \Leftrightarrow AH = \frac{a\sqrt{3}}{2};$$
$$\bigl(\widehat{SA; (ABC)}\bigr) = \bigl(\widehat{SA; AH}\bigr) = \widehat{SAH} = 60^\circ \Rightarrow SH = AH \cdot \tan 60^\circ = \frac{3a}{2}.$$
Ta có $AC^2 = HC \cdot BC \Leftrightarrow \dfrac{HC}{BC} = \dfrac{AC^2}{BC^2} = \dfrac{3}{4} \Leftrightarrow HC = \dfrac{3}{4}BC = \dfrac{3a}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-3.svg' | relative_url }}" alt="Hình minh họa Mục 1.1 Thí dụ 3 — Hình chóp S.ABC có SH vuông góc đáy và hình chiếu K">
  <figcaption>Hình minh họa Thí dụ 3 (Mục 1.1)</figcaption>
</figure>

Gọi $K$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(SAC)$, lúc đó $d\bigl(B; (SAC)\bigr) = \dfrac{BC}{HC} \cdot d\bigl(H; (SAC)\bigr) = \dfrac{4}{3}HK$.
Ta có $HA, HC, HS$ đôi một vuông góc, suy ra:
$$\frac{1}{HK^2} = \frac{1}{HA^2} + \frac{1}{HC^2} + \frac{1}{HS^2} = \frac{1}{\left(\dfrac{a\sqrt{3}}{2}\right)^2} + \frac{1}{\left(\dfrac{3a}{2}\right)^2} + \frac{1}{\left(\dfrac{3a}{2}\right)^2} = \frac{20}{9a^2} \Leftrightarrow HK = \frac{3a\sqrt{5}}{10}.$$
Suy ra $d\bigl(B; (SAC)\bigr) = \dfrac{4}{3}HK = \dfrac{4}{3} \cdot \dfrac{3a\sqrt{5}}{10} = \dfrac{2a\sqrt{5}}{5}$.

---

**Thí dụ 4.** *Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $2a$, $D$ là trung điểm $BC$. Biết $\triangle SAD$ là tam giác đều và mặt phẳng $(SAD)$ vuông góc với mặt phẳng $(ABC)$. Tính khoảng cách từ điểm $C$ đến mặt phẳng $(SAB)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-4.svg' | relative_url }}" alt="Hình minh họa Mục 1.1 Thí dụ 4 — Hình chóp S.ABC, H trung điểm AD, HI song song BD">
  <figcaption>Hình minh họa Thí dụ 4 (Mục 1.1)</figcaption>
</figure>

Gọi $H$ là trung điểm của $AD$, mà $\triangle SAD$ là tam giác đều nên $SH \perp AD$, lại có $(SAD) \perp (ABC)$ suy ra $SH \perp (ABC)$. Qua $H$ kẻ đường thẳng song song với $BD$ cắt $AB$ tại $I$. Ta có $HI \perp AD$ và $HS, HA, HI$ đôi một vuông góc.
Gọi $K$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(SAI)$ thì ta có $d\bigl(H; (SAB)\bigr) = HK$.
Ta có:
$$AD = \sqrt{AB^2 - BD^2} = \sqrt{4a^2 - a^2} = a\sqrt{3}; \qquad HA = \frac{1}{2}AD = \frac{a\sqrt{3}}{2}; \qquad HI = \frac{1}{2}BD = \frac{a}{2}; \qquad SH = \sqrt{SA^2 - AH^2} = \frac{3a}{2}.$$
Lúc đó:
$$\frac{1}{HK^2} = \frac{1}{HS^2} + \frac{1}{HA^2} + \frac{1}{HI^2} = \frac{4}{9a^2} + \frac{4}{3a^2} + \frac{4}{a^2} = \frac{52}{9a^2} \Leftrightarrow HK = \frac{3a\sqrt{52}}{52}.$$
Lại có $d\bigl(C; (SAB)\bigr) = 2d\bigl(D; (SAB)\bigr) = 4d\bigl(H; (SAB)\bigr) = 4HK = \dfrac{3a\sqrt{52}}{13}$.

---

### 1.2. Các bài toán về lăng trụ và hình hộp

**Thí dụ 1.** *Cho lăng trụ tứ giác đều $ABCD.A'B'C'D'$ có cạnh bên bằng $2a$, cạnh đáy bằng $a$. Gọi $I$ là trung điểm của $DD'$. Tính khoảng cách từ điểm $B$ đến mặt phẳng $(A'IC)$.*

**Lời giải.** Kéo dài $A'I$ và $AD$ cắt nhau tại $J$, suy ra $DI$ là đường trung bình tam giác $A'AJ$ và $AD = DJ = A'D' = BC = a$; $AJ = 2a$.
Kéo dài $CJ$ và $AB$ cắt nhau tại $K$, suy ra $BC$ là đường trung bình tam giác $AKJ$ nên $KB = AB = CD = \dfrac{AK}{2} = a$, $AK = 2a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-5.svg' | relative_url }}" alt="Hình minh họa Mục 1.2 Thí dụ 1 — Lăng trụ tứ giác đều ABCD.A'B'C'D' và tứ diện vuông AA'JK">
  <figcaption>Hình minh họa Thí dụ 1 (Mục 1.2)</figcaption>
</figure>

Gọi $H$ là hình chiếu vuông góc của $A$ trên mặt phẳng $(A'KJ)$ ta có $d\bigl(B; (A'CJ)\bigr) = \dfrac{1}{2}d\bigl(A; (A'CJ)\bigr) = \dfrac{1}{2}AH$.
Mặt khác ta có $AA', AJ, AK$ đôi một vuông góc nên:
$$\frac{1}{AH^2} = \frac{1}{AA'^2} + \frac{1}{AJ^2} + \frac{1}{AK^2} = \frac{1}{(2a)^2} + \frac{1}{(2a)^2} + \frac{1}{(2a)^2} = \frac{3}{4a^2} \Rightarrow AH = \frac{2a\sqrt{3}}{3}.$$
Vậy $d\bigl(B; (A'CJ)\bigr) = \dfrac{1}{2}AH = \dfrac{a\sqrt{3}}{3}$.

---

**Thí dụ 2.** *Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = AD = 2a$, $AA' = a$. Gọi $K$ là hình chiếu của $C$ trên cạnh $BC'$, gọi $O$ là giao điểm của $AD'$ và $A'D$. Tính khoảng cách từ điểm $O$ đến mặt phẳng $(A'B'K)$.*

**Lời giải.** Ta có $BC' = a\sqrt{5}$, tam giác $BCC'$ vuông có $CK$ là đường cao nên $CC'^2 = C'B \cdot C'K \Leftrightarrow \dfrac{C'K}{C'B} = \dfrac{C'C^2}{C'B^2} = \dfrac{a^2}{5a^2} = \dfrac{1}{5}$.
Gọi $O'$ là trung điểm của $BC'$ ta có $OO'$ song song với $A'B'$ và $O'K = BC' - BO' - KC' = BC' - \dfrac{BC'}{2} - \dfrac{BC'}{5} = \dfrac{3}{10}BC'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-6.svg' | relative_url }}" alt="Hình minh họa Mục 1.2 Thí dụ 2 — Hình hộp chữ nhật ABCD.A'B'C'D' và các điểm K, O, O', H, F, J, L, N">
  <figcaption>Hình minh họa Thí dụ 2 (Mục 1.2)</figcaption>
</figure>

Từ $K$ kẻ đường thẳng song song với $BB'$ cắt $B'C'$ tại $H \Rightarrow \dfrac{HK}{BB'} = \dfrac{C'K}{C'B} = \dfrac{1}{5} \Rightarrow HK = \dfrac{a}{5}$.
Từ $H$ kẻ $HF \parallel A'C'$ ($F \in A'B'$), kẻ đường thẳng song song với $B'D'$ cắt $A'B', C'D'$ lần lượt tại $J$ và $L$. Ta có:
$$d\bigl(O; (A'B'K)\bigr) = d\bigl(O'; (A'B'K)\bigr) = \frac{KO'}{KC'}d\bigl(C'; (A'B'K)\bigr) = \frac{3}{2}d\bigl(C'; (A'B'K)\bigr) = \frac{3}{2}\cdot\frac{B'C'}{B'H}d\bigl(H; (A'B'K)\bigr) = \frac{15}{8}d\bigl(H; (A'B'K)\bigr).$$
Gọi $N$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(A'B'K)$, suy ra $d\bigl(O; (A'B'K)\bigr) = \dfrac{15}{8}HN$.
Do $HF \parallel A'C'$ suy ra $\dfrac{HF}{A'C'} = \dfrac{B'H}{B'C'} = \dfrac{4}{5} \Rightarrow HF = \dfrac{4}{5}\cdot 2a\sqrt{2} = \dfrac{8a\sqrt{2}}{5}$.
Tương tự, $B'JLD'$ là hình bình hành $\Rightarrow B'D' = LJ$, và $\dfrac{HL}{B'D'} = \dfrac{HC'}{B'C'} = \dfrac{1}{5} \Rightarrow HJ = \dfrac{4}{5}B'D' = \dfrac{8a\sqrt{2}}{5}$.
Do $HK, HF, HJ$ đôi một vuông góc nên ta có:
$$\frac{1}{HN^2} = \frac{1}{HK^2} + \frac{1}{HF^2} + \frac{1}{HJ^2} = \frac{1}{\left(\dfrac{a}{5}\right)^2} + \frac{1}{\left(\dfrac{8a\sqrt{2}}{5}\right)^2} + \frac{1}{\left(\dfrac{8a\sqrt{2}}{5}\right)^2} = \frac{1625}{64a^2} \Leftrightarrow HN = \frac{8a}{5\sqrt{65}}.$$
Vậy $d\bigl(O; (A'B'K)\bigr) = \dfrac{15}{8}HN = \dfrac{15}{8}\cdot\dfrac{8a}{5\sqrt{65}} = \dfrac{3a\sqrt{65}}{65}$.

---

**Thí dụ 3.** *Cho lăng trụ $ABC.A'B'C'$ có độ dài cạnh bên bằng $2a$, đáy $ABC$ là tam giác vuông tại $A$, $AB = a, AC = a\sqrt{3}$ và hình chiếu vuông góc của đỉnh $A'$ trên mặt phẳng $(ABC)$ là trung điểm $H$ của cạnh $BC$. Tính theo $a$ khoảng cách từ $A$ tới mặt phẳng $(C'B'B)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-7.svg' | relative_url }}" alt="Hình minh họa Mục 1.2 Thí dụ 3 — Lăng trụ xiên ABC.A'B'C' và hình bình hành A'B'NH">
  <figcaption>Hình minh họa Thí dụ 3 (Mục 1.2)</figcaption>
</figure>

Dựng hình bình hành $A'B'NH \Rightarrow B'N \perp (ABC)$. Ta có $HN = A'B' = AB = a$. Từ $N$ kẻ đường thẳng song song với $AC$ cắt $BC$ tại $K$, $G = AN \cap BC$. Ta có:
- $NK \parallel AC;\; HN \parallel AB \Rightarrow NH \perp NK$;
- $HN \parallel AB \Rightarrow \dfrac{AG}{GN} = \dfrac{AB}{HN} = 1 \Rightarrow AG = GN \Rightarrow ACNK$ là hình bình hành $\Rightarrow NK = AC = a\sqrt{3}$;
- $BC = 2a \Rightarrow AH = a \Rightarrow A'H = \sqrt{AA'^2 - AH^2} = a\sqrt{3} \Rightarrow NB' = a\sqrt{3}$.

Gọi $P$ là hình chiếu vuông góc của $N$ trên mặt phẳng $(C'B'B)$ thì $d\bigl(A; (C'B'B)\bigr) = d\bigl(N; (C'B'B)\bigr) = NP$.
Ta có $NB', NK, NH$ đôi một vuông góc nên:
$$\frac{1}{NP^2} = \frac{1}{NB'^2} + \frac{1}{NK^2} + \frac{1}{NH^2} = \frac{1}{(a\sqrt{3})^2} + \frac{1}{(a\sqrt{3})^2} + \frac{1}{a^2} = \frac{5}{3a^2} \Rightarrow NP = \frac{a\sqrt{15}}{5}.$$
Vậy $d\bigl(A; (C'B'B)\bigr) = NP = \dfrac{a\sqrt{15}}{5}$.

---

**Thí dụ 4.** *Cho hình lăng trụ đứng $ABCD.A'B'C'D'$ có đáy là hình thang cân, $AD$ song song với $BC$, $AB = BC = CD = a, AD = 2a$. Góc giữa hai mặt phẳng $(A'CD)$ và $(ABCD)$ bằng $45^\circ$. Tính khoảng cách từ $B$ đến mặt phẳng $(A'CD)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-8.svg' | relative_url }}" alt="Hình minh họa Mục 1.2 Thí dụ 4 — Lăng trụ đứng ABCD.A'B'C'D' đáy hình thang cân">
  <figcaption>Hình minh họa Thí dụ 4 (Mục 1.2)</figcaption>
</figure>

Gọi $I$ là trung điểm của $AD$. Dễ dàng chứng minh tứ giác $ABCI$ và tứ giác $BCDI$ là hình thoi ($AB = BC = CD = DI = IA$). Suy ra $AC \perp BI$, $BD \perp IC$. Mặt khác $BI \parallel CD \Rightarrow AC \perp CD$.
Do $AC \perp CD$ và $AA' \perp CD$ nên $CD \perp (A'AC) \Rightarrow CD \perp A'C$.
Theo bài ra ta có $\bigl(\widehat{(A'CD); (ABCD)}\bigr) = \bigl(\widehat{A'C; AC}\bigr) = \widehat{A'CA} = 45^\circ$.
Hình thoi $ABCI$ có $AB = a, BI = a \Rightarrow AC = a\sqrt{3} \Rightarrow AA' = AC \cdot \tan 45^\circ = a\sqrt{3}$.
Gọi $O$ là tâm hình thoi $BCDI$, kéo dài $AO$ cắt $CD$ tại $E$. Trong mặt phẳng $(A'AE)$, kẻ đường thẳng $OJ \parallel AA'$ ($J \in A'E$). Gọi $K = BI \cap AE$, ta có:
- $CD \parallel BI \Rightarrow \dfrac{OE}{OK} = \dfrac{OC}{OI} = 1 \Rightarrow OE = OK$ $(1)$.
- $AB \parallel IC \Rightarrow \dfrac{OK}{AK} = \dfrac{IO}{AB} = \dfrac{1}{2} \Rightarrow AK = 2OK$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\dfrac{OE}{AE} = \dfrac{1}{4} = \dfrac{OJ}{AA'} \Rightarrow OJ = \dfrac{AA'}{4} = \dfrac{a\sqrt{3}}{4}$.
Do $OJ \parallel AA' \Rightarrow OJ \perp (ABCD)$ nên ta có $OJ, OC, OD$ đôi một vuông góc.
$IC = a, BD = a\sqrt{3} \Rightarrow OC = \dfrac{IC}{2} = \dfrac{a}{2};\; OD = \dfrac{a\sqrt{3}}{2}$.
Gọi $H$ là hình chiếu vuông góc của $O$ trên mặt phẳng $(A'ED)$ suy ra $d\bigl(B; (A'ED)\bigr) = 2d\bigl(O; (A'ED)\bigr) = 2OH$.
Ta có:
$$\frac{1}{OH^2} = \frac{1}{OJ^2} + \frac{1}{OC^2} + \frac{1}{OD^2} = \frac{1}{\left(\dfrac{a\sqrt{3}}{4}\right)^2} + \frac{1}{\left(\dfrac{a}{2}\right)^2} + \frac{1}{\left(\dfrac{a\sqrt{3}}{2}\right)^2} = \frac{32}{3a^2} \Rightarrow OH = \sqrt{\frac{3}{32}}\,a = \frac{a\sqrt{6}}{8}.$$
Vậy $d\bigl(B; (A'CD)\bigr) = 2OH = \dfrac{a\sqrt{6}}{4}$.

---

## 2. KHOẢNG CÁCH GIỮA HAI ĐƯỜNG THẲNG CHÉO NHAU

### 2.1. Các bài toán về hình chóp

**Thí dụ 1.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $B$. Biết $AB = SD = 3a$, $AD = SB = 4a$, đường chéo $AC$ vuông góc với mặt phẳng $(SBD)$. Tính khoảng cách giữa hai đường thẳng $BD$ và $SA$.*

**Lời giải.** Ta có $AB = SD, AD = SB$, $BD$ là cạnh chung $\Rightarrow \triangle ABD = \triangle SDB$ (c.c.c) $\Rightarrow \widehat{BSD} = \widehat{DAB} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-9.svg' | relative_url }}" alt="Hình minh họa Mục 2.1 Thí dụ 1 — Hình chóp S.ABCD đáy hình thang vuông">
  <figcaption>Hình minh họa Thí dụ 1 (Mục 2.1)</figcaption>
</figure>

Kẻ $SH \perp BD$, mà $AC \perp (SBD) \Rightarrow AC \perp SH \Rightarrow SH \perp (ABCD)$.
Qua $A$ kẻ đường thẳng $d$ song song với $BD$. Qua $H$ kẻ đường thẳng song song với $AD$ cắt $d$ tại $E$, kẻ đường thẳng song song với $AB$ cắt $d$ tại $F$. Suy ra $ABHF$ là hình bình hành có $FH = AB = 3a$, $ADHE$ là hình bình hành có $HE = AD = 4a$.
Vì $HE \parallel AD$, $HF \parallel AB$ và $AD \perp AB$ nên $HE \perp HF \Rightarrow HS, HE, HF$ đôi một vuông góc.
Ta có $BD \parallel EF \Rightarrow BD \parallel (SAE) \Rightarrow d(BD; SA) = d\bigl(BD; (SAE)\bigr) = d\bigl(H; (SAE)\bigr)$.
Gọi $M$ là hình chiếu vuông góc của $H$ trên $(SAE) \Rightarrow d\bigl(H; (SAE)\bigr) = HM$:
$$\frac{1}{HM^2} = \frac{1}{HS^2} + \frac{1}{HE^2} + \frac{1}{HF^2} = \frac{1}{SB^2} + \frac{1}{SD^2} + \frac{1}{HE^2} + \frac{1}{HF^2} = 2\left(\frac{1}{HE^2} + \frac{1}{HF^2}\right) = 2\left(\frac{1}{9a^2} + \frac{1}{16a^2}\right) \Rightarrow HM = \frac{12a}{5\sqrt{2}} = \frac{6a\sqrt{2}}{5}.$$
Vậy $d(BD; SA) = \dfrac{6a\sqrt{2}}{5}$.

---

**Thí dụ 2.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi cạnh $a$, $\widehat{ABC} = 60^\circ$. Hình chiếu vuông góc của đỉnh $S$ trên mặt phẳng $(ABCD)$ là trọng tâm của tam giác $ABC$. Biết góc giữa đường thẳng $SD$ và mặt phẳng $(ABCD)$ bằng $30^\circ$, tính khoảng cách giữa hai đường thẳng $AB$ và $SD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-10.svg' | relative_url }}" alt="Hình minh họa Mục 2.1 Thí dụ 2 — Hình chóp S.ABCD đáy hình thoi, H là trọng tâm ABC">
  <figcaption>Hình minh họa Thí dụ 2 (Mục 2.1)</figcaption>
</figure>

Do $ABCD$ là hình thoi cạnh $a$ và $\widehat{ABC} = 60^\circ$ nên $BD = a\sqrt{3}$. Gọi $H$ là trọng tâm $\triangle ABC$, suy ra $SH \perp (ABCD)$ và $HD = \dfrac{2}{3}DB = \dfrac{2a\sqrt{3}}{3}$.
Gọi $O = AC \cap BD$. Qua $H$ kẻ đường thẳng song song với $OC$ cắt $CD$ tại $E$. Khi đó:
$$\frac{OC}{HE} = \frac{DO}{DH} = \frac{3}{4} \Rightarrow HE = \frac{4}{3}OC = \frac{4}{3}\cdot\frac{a}{2} = \frac{2a}{3}.$$
Vì $SH \perp (ABCD)$ nên $HD$ là hình chiếu vuông góc của $SD$ trên $(ABCD)$, suy ra $\widehat{SDH} = 30^\circ \Rightarrow SH = HD \cdot \tan 30^\circ = \dfrac{2a}{3}$.
Gọi $K$ là hình chiếu vuông góc của $H$ trên $(SDE)$, mà $HS, HE, HD$ đôi một vuông góc nên:
$$\frac{1}{HK^2} = \frac{1}{HS^2} + \frac{1}{HE^2} + \frac{1}{HD^2} = \frac{9}{4a^2} + \frac{9}{4a^2} + \frac{9}{12a^2} \Rightarrow HK = \frac{2a\sqrt{21}}{21}.$$
Vì $AB \parallel CD \Rightarrow AB \parallel (SCD) \Rightarrow d(AB; SD) = d\bigl(B; (SCD)\bigr)$. Lại có $BD = \dfrac{3}{2}HD$, suy ra:
$$d\bigl(B; (SCD)\bigr) = \frac{3}{2}d\bigl(H; (SCD)\bigr) = \frac{3}{2}HK = \frac{a\sqrt{21}}{7}.$$
Vậy $d(AB; SD) = \dfrac{a\sqrt{21}}{7}$.

---

**Thí dụ 3.** *Cho hình chóp tam giác $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$ và $\widehat{SBA} = \widehat{SCA} = 90^\circ$. Góc giữa đường thẳng $SA$ và mặt phẳng $(ABC)$ bằng $45^\circ$. Tính khoảng cách giữa hai đường thẳng $SB$ và $AC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-11.svg' | relative_url }}" alt="Hình minh họa Mục 2.1 Thí dụ 3 — Hình chóp S.ABC và hình thoi ABDC">
  <figcaption>Hình minh họa Thí dụ 3 (Mục 2.1)</figcaption>
</figure>

Gọi $I$ là trung điểm của $BC \Rightarrow AI \perp BC$. $\triangle SBA = \triangle SCA$ (cạnh huyền – cạnh góc vuông) $\Rightarrow SB = SC \Rightarrow \triangle SBC$ cân $\Rightarrow SI \perp BC$, mà $BC \perp AI \Rightarrow BC \perp (SAI)$. Kẻ $SH \perp AI$, mà $SH \perp BC \Rightarrow SH \perp (ABC)$.
Gọi $D$ là điểm đối xứng của $A$ qua $I \Rightarrow ABDC$ là hình thoi $\Rightarrow AD = a\sqrt{3}$.
Đặt $SA = x \Rightarrow SB = SC = \sqrt{x^2 - a^2} \Rightarrow SI = \sqrt{SB^2 - BI^2} = \sqrt{x^2 - \dfrac{5a^2}{4}}$.
Áp dụng định lí côsin trong $\triangle SAI$:
$$SI^2 = AI^2 + AS^2 - 2AI \cdot AS \cdot \cos 45^\circ \Leftrightarrow x^2 - \frac{5a^2}{4} = \frac{3a^2}{4} + x^2 - \frac{a\sqrt{6}}{2}x \Leftrightarrow x = \frac{2a\sqrt{6}}{3}.$$
Suy ra $AH = SA \cdot \cos 45^\circ = \dfrac{2a\sqrt{3}}{3} = SH$, $HD = AD - AH = \dfrac{a\sqrt{3}}{3} = \dfrac{2}{3}ID$, $AD = 3HD$.
Qua $H$ kẻ đường thẳng song song với $BI$ cắt $BD$ tại $M \Rightarrow HM = \dfrac{2}{3}BI = \dfrac{a}{3}$. Mà $HD \perp BC \Rightarrow HM \perp HD \Rightarrow HS, HM, HD$ đôi một vuông góc.
Gọi $K$ là hình chiếu vuông góc của $H$ trên $(SMD) \Rightarrow d\bigl(H; (SBD)\bigr) = HK$:
$$\frac{1}{HK^2} = \frac{1}{HM^2} + \frac{1}{HD^2} + \frac{1}{HS^2} = \frac{9}{a^2} + \frac{3}{a^2} + \frac{3}{4a^2} = \frac{51}{4a^2} \Rightarrow HK = \frac{2a\sqrt{51}}{51}.$$
Vì $AC \parallel BD \Rightarrow AC \parallel (SBD) \Rightarrow d(AC; SB) = d\bigl(A; (SBD)\bigr) = 3d\bigl(H; (SBD)\bigr) = 3HK = \dfrac{2a\sqrt{51}}{17}$.

---

**Thí dụ 4.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật với $AB = a, AD = 2a$. Hình chiếu vuông góc của $S$ trên mặt phẳng đáy là trung điểm $H$ của $AD$, góc giữa $SB$ và mặt phẳng đáy $(ABCD)$ là $45^\circ$. Tính khoảng cách giữa hai đường thẳng $SB$ và $AC$ theo $a$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-12.svg' | relative_url }}" alt="Hình minh họa Mục 2.1 Thí dụ 4 — Hình chóp S.ABCD đáy hình chữ nhật, H trung điểm AD">
  <figcaption>Hình minh họa Thí dụ 4 (Mục 2.1)</figcaption>
</figure>

Gọi $O$ là tâm hình chữ nhật $ABCD$. Vì $SH \perp (ABCD)$ nên $HB$ là hình chiếu vuông góc của $SB$ trên $(ABCD)$, do đó $\widehat{SBH} = 45^\circ \Rightarrow SH = BH = \sqrt{AB^2 + AH^2} = a\sqrt{2}$. Gọi $M = HB \cap AC$.
Vì $AH \parallel BC \Rightarrow \dfrac{MH}{MB} = \dfrac{AH}{BC} = \dfrac{1}{2} \Rightarrow \dfrac{MH}{HB} = \dfrac{1}{3}$.
Qua $M$ kẻ đường thẳng song song với $SB$ cắt $SH$ tại $N$ suy ra $SB \parallel (NAC)$ và $\dfrac{HN}{HS} = \dfrac{HM}{HB} = \dfrac{1}{3} \Rightarrow HN = \dfrac{a\sqrt{2}}{3}$;
$$d(SB; AC) = d\bigl(SB; (NAC)\bigr) = d\bigl(B; (NCA)\bigr) = 2d\bigl(H; (NAC)\bigr).$$
Dễ thấy $HO \perp AD$, do đó $HN, HA, HO$ đôi một vuông góc. Gọi $K$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(NAC)$ (lưu ý $HS$ trong biểu thức tác giả viết là $HN$ hoặc $H$ ứng với mặt $(NAC)$):
$$\frac{1}{HK^2} = \frac{1}{HN^2} + \frac{1}{HA^2} + \frac{1}{HO^2} \quad \text{(tác giả ghi } \frac{1}{HK^2} = \frac{1}{2a^2} + \frac{1}{a^2} + \frac{1}{(a/2)^2} = \frac{11}{2a^2} \Leftrightarrow HK = \frac{a\sqrt{22}}{11}\text{)}.$$
Vậy $d(SB; AC) = 2d\bigl(H; (NAC)\bigr) = \dfrac{2a\sqrt{22}}{11}$.

---

### 2.2. Các bài toán về lăng trụ và hình hộp

**Thí dụ 1.** *Cho lăng trụ tam giác đều $ABC.A'B'C'$ có cạnh đáy bằng $a$, góc giữa đường thẳng $B'C$ và mặt phẳng đáy $(ABC)$ bằng $30^\circ$. Tính khoảng cách giữa hai đường thẳng $B'C'$ và $A'C$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-13.svg' | relative_url }}" alt="Hình minh họa Mục 2.2 Thí dụ 1 — Lăng trụ tam giác đều ABC.A'B'C' và điểm E">
  <figcaption>Hình minh họa Thí dụ 1 (Mục 2.2)</figcaption>
</figure>

Vì $B'C' \parallel BC \Rightarrow B'C' \parallel (A'BC) \Rightarrow d(A'C; B'C') = d\bigl(B'C'; (A'BC)\bigr) = d\bigl(C'; (A'BC)\bigr) = d\bigl(A; (A'BC)\bigr)$.
Qua $A$ kẻ đường thẳng vuông góc với $AB$ cắt $BC$ tại $E \Rightarrow AE = AB \cdot \tan 60^\circ = a\sqrt{3} \Rightarrow AA', AB, AE$ đôi một vuông góc.
Gọi $H$ là hình chiếu vuông góc của $A$ trên $(A'BE) \Rightarrow d\bigl(A; (A'BC)\bigr) = AH$. Vì $BB' \perp (ABC) \Rightarrow \widehat{B'CB} = 30^\circ \Rightarrow BB' = AA' = BC \cdot \tan 30^\circ = \dfrac{a\sqrt{3}}{3}$.
$$\frac{1}{AH^2} = \frac{1}{AA'^2} + \frac{1}{AB^2} + \frac{1}{AE^2} = \frac{3}{a^2} + \frac{1}{a^2} + \frac{1}{3a^2} = \frac{13}{3a^2} \Rightarrow AH = \frac{a\sqrt{39}}{13}.$$
Vậy $d(A'C; B'C') = AH = \dfrac{a\sqrt{39}}{13}$.

---

**Thí dụ 2.** *Cho hình lăng trụ tam giác $ABC.A'B'C'$ có cạnh bên bằng $a\sqrt{2}$, đáy $ABC$ là tam giác vuông tại $B$, $BC = a\sqrt{3}, AB = a$. Biết hình chiếu vuông góc của đỉnh $A'$ trên mặt phẳng đáy là điểm $M$ thỏa mãn $3\overrightarrow{AM} = \overrightarrow{AC}$. Tính khoảng cách giữa hai đường thẳng $AA'$ và $BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-14.svg' | relative_url }}" alt="Hình minh họa Mục 2.2 Thí dụ 2 — Lăng trụ xiên ABC.A'B'C' và tứ diện vuông HCEC'">
  <figcaption>Hình minh họa Thí dụ 2 (Mục 2.2)</figcaption>
</figure>

Qua $C$ kẻ đường thẳng song song với $A'M$ cắt $A'C'$ tại $H$, suy ra $CH \perp (A'B'C')$. Gọi $N$ là hình chiếu vuông góc của $B'$ trên $A'C'$, qua $H$ kẻ $HE \parallel B'N$ ($E \in B'C'$). Ta có $C'N \cdot C'A' = C'B'^2 \Leftrightarrow \dfrac{C'N}{C'A'} = \dfrac{C'B'^2}{C'A'^2} = \dfrac{3}{4}$.
Mà $\dfrac{C'H}{C'A'} = \dfrac{1}{3} \Rightarrow \dfrac{C'H}{C'N} = \dfrac{4}{9} \Rightarrow HE = \dfrac{4}{9}NB'$. Mặt khác $B'N \perp A'C' \Rightarrow HE \perp A'C'$. Do đó $HE, HC, HC'$ đôi một vuông góc hay tứ diện $HCEC'$ là tứ diện vuông.
Gọi $K$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(CEC')$, ta có $\dfrac{1}{HK^2} = \dfrac{1}{HC^2} + \dfrac{1}{HE^2} + \dfrac{1}{HC'^2}$ $(1)$.
Ta tính được:
$$HC' = \frac{1}{3}A'C' = \frac{2a}{3}; \qquad HC = \sqrt{CC'^2 - HC'^2} = \frac{a\sqrt{14}}{3}; \qquad \frac{1}{NB'^2} = \frac{1}{A'B'^2} + \frac{1}{B'C'^2} = \frac{4}{3a^2} \Leftrightarrow NB' = \frac{a\sqrt{3}}{2} \Rightarrow HE = \frac{2a\sqrt{3}}{9}.$$
Thay vào $(1)$ ta có $\dfrac{1}{HK^2} = \dfrac{27}{4a^2} + \dfrac{9}{14a^2} + \dfrac{9}{4a^2} \Leftrightarrow HK = \dfrac{a\sqrt{14}}{3\sqrt{15}}$.
Vì $AA' \parallel CC' \Rightarrow AA' \parallel (BCC'B')$ nên $d(AA'; BC) = d\bigl(A'; (BCC'B')\bigr) = 3d\bigl(H; (BCC'B')\bigr) = 3HK = \dfrac{a\sqrt{14}}{\sqrt{15}} = \dfrac{a\sqrt{210}}{15}$.

---

**Thí dụ 3.** *Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $4a$. Gọi $M$ là trung điểm của $AC$ và $N$ là điểm nằm trên cạnh $B'C'$ sao cho $C'N = \dfrac{1}{3}B'C'$. Tính khoảng cách giữa hai đường thẳng $MN$ và $B'D'$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-15.svg' | relative_url }}" alt="Hình minh họa Mục 2.2 Thí dụ 3 — Hình lập phương ABCD.A'B'C'D' và tứ diện vuông HNBP">
  <figcaption>Hình minh họa Thí dụ 3 (Mục 2.2)</figcaption>
</figure>

Gọi $H$ là hình chiếu vuông góc của $N$ trên $BC$ ($H \in BC$). Gọi $G$ là hình chiếu vuông góc của $H$ trên mặt phẳng $(NBD)$; $I = B'C \cap BN$. Từ $H$ kẻ $HP \parallel CD$, ta có $B'N \parallel BC \Rightarrow \dfrac{B'I}{IC} = \dfrac{B'N}{BC} = \dfrac{2}{3}$;
$$d(B'D'; MN) = d\bigl(B'D'; (NBD)\bigr) = d\bigl(B'; (NBD)\bigr) = \frac{2}{3}d\bigl(C; (NBD)\bigr) = \frac{2}{3}\cdot\frac{BC}{BH}d\bigl(H; (NBD)\bigr) = \frac{2}{3}\cdot\frac{3}{2}d\bigl(H; (NBD)\bigr) = HG;$$
$$\frac{HP}{CD} = \frac{BH}{BC} = \frac{2}{3} \Rightarrow HP = \frac{2}{3}CD = \frac{8a}{3}.$$
Do $HN, HB, HP$ đôi một vuông góc nên:
$$\frac{1}{HG^2} = \frac{1}{HN^2} + \frac{1}{HB^2} + \frac{1}{HP^2} = \frac{1}{(4a)^2} + \frac{1}{\left(\dfrac{8a}{3}\right)^2} + \frac{1}{\left(\dfrac{8a}{3}\right)^2} = \frac{11}{32a^2} \Rightarrow HG = \frac{4a\sqrt{22}}{11}.$$
Vậy $d(B'D'; MN) = HG = \dfrac{4a\sqrt{22}}{11}$.

---

**Thí dụ 4.** *Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $a$. Gọi $K$ là trung điểm của $DD'$. Tính khoảng cách giữa hai đường thẳng $CK, A'D$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-07-16.svg' | relative_url }}" alt="Hình minh họa Mục 2.2 Thí dụ 4 — Hình lập phương ABCD.A'B'C'D' và tứ diện vuông C'CEB'">
  <figcaption>Hình minh họa Thí dụ 4 (Mục 2.2)</figcaption>
</figure>

Kéo dài $CK$ cắt $C'D'$ tại $E$, ta dễ dàng có $D'$ là trung điểm của $C'E \Rightarrow C'E = 2a$.
Vì $A'D \parallel B'C \Rightarrow A'D \parallel (CEB')$. Do đó $d(A'D; CK) = d\bigl(A'D; (CEB')\bigr) = d\bigl(D; (CEB')\bigr)$.
Gọi $F$ là giao điểm của $DC'$ và $CK$. Vì $DK \parallel CC' \Rightarrow \dfrac{DF}{FC'} = \dfrac{DK}{CC'} = \dfrac{1}{2} \Rightarrow DF = \dfrac{1}{2}FC'$.
Suy ra $d\bigl(D; (CEB')\bigr) = \dfrac{1}{2}d\bigl(C'; (CEB')\bigr)$. Gọi $H$ là hình chiếu vuông góc của $C'$ trên mặt phẳng $(CEB')$, ta có $d\bigl(C'; (CEB')\bigr) = C'H$.
Do $C'C, C'E, C'B'$ đôi một vuông góc nên:
$$\frac{1}{C'H^2} = \frac{1}{C'C^2} + \frac{1}{C'E^2} + \frac{1}{C'B'^2} = \frac{1}{a^2} + \frac{1}{4a^2} + \frac{1}{a^2} = \frac{9}{4a^2} \Leftrightarrow C'H = \frac{2a}{3}.$$
Vậy $d(A'D; CK) = \dfrac{1}{2}C'H = \dfrac{a}{3}$.

---

### BÀI TẬP ÁP DỤNG

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$, $AB = AD = 2a$, $CD = a$, góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$ bằng $30^\circ$. Gọi $I$ là trung điểm của $AD$. Biết hai mặt phẳng $(SBI)$ và $(SCI)$ cùng vuông góc với mặt phẳng $(ABCD)$, tính theo $a$ khoảng cách $h$ từ $I$ đến $(SBC)$.

2. Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh bằng $a$. Biết hình chiếu vuông góc của $S$ trên mặt phẳng $(ABCD)$ là điểm $M$ thỏa mãn $\overrightarrow{AD} = 3\overrightarrow{MD}$. Trên cạnh $CD$ lấy các điểm $I, N$ sao cho $\widehat{ABM} = \widehat{MBI}$ và $MN$ vuông góc với $BI$. Biết góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $60^\circ$. Tính khoảng cách từ $N$ đến mặt phẳng $(SBC)$.

3. Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh bằng $a$. Gọi $M$ là trung điểm của $AD$. Tính khoảng cách từ $A_1$ đến mặt phẳng $(C_1D_1M)$.

4. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a, AD = a\sqrt{2}, AA' = a\sqrt{3}$. Tính khoảng cách từ điểm $B'$ tới mặt phẳng $(ACD')$.

5. Cho hình chóp tứ giác $S.ABCD$ có mặt đáy $(ABCD)$ là một hình chữ nhật. Mặt bên $(SAB)$ là tam giác cân tại $S$ và mặt phẳng $(SAB)$ vuông góc với mặt phẳng $(ABCD)$. Biết $AB = 2a, BC = a$ và góc tạo bởi cạnh bên $SC$ và mặt đáy $(ABCD)$ là $45^\circ$. Tính khoảng cách giữa hai đường thẳng $SA, BD$.

6. Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$. Hình chiếu vuông góc của $S$ trên mặt phẳng $(ABC)$ là điểm $H$ thuộc cạnh $AB$ sao cho $\overrightarrow{HA} = -2\overrightarrow{HB}$. Góc giữa đường thẳng $SC$ và mặt phẳng $(ABC)$ bằng $60^\circ$. Tính khoảng cách giữa hai đường thẳng $SA$ và $BC$ theo $a$.

7. Cho lăng trụ $ABC.A'B'C'$ có đáy $ABC$ là tam giác đều cạnh $a$. Hình chiếu của $A'$ lên mặt phẳng $(ABC)$ trùng với trung điểm của $BC$. Tính khoảng cách $d$ giữa hai đường thẳng $B'C'$ và $AA'$ biết góc giữa hai mặt phẳng $(ABB'A')$ và $(A'B'C')$ bằng $60^\circ$.

8. Cho hình lăng trụ $ABC.A'B'C'$ có độ dài cạnh bên bằng $a\sqrt{7}$, đáy $ABC$ là tam giác vuông tại $A$, $AB = a, AC = a\sqrt{3}$. Biết hình chiếu vuông góc của $A'$ trên mặt phẳng $(ABC)$ là trung điểm của cạnh $BC$. Tính khoảng cách giữa hai đường thẳng $AA'$ và $B'C'$.
