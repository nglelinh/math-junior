---
layout: thtt_article
title: "Tính chất đường tròn Euler và một số bài tập áp dụng"
slug: "08-tinh-chat-duong-tron-euler-va-mot-so-bai-tap-ap-dung"
section: "Bạn đọc tìm tòi"
author: "Vũ Công Minh (GV THCS Hồng Bàng, Hải Phòng)"
issue: 450
month: "12"
year: 2014
magazine_pages: "14–15, tiếp tr. 30–31"
pages: "14–15, 30–31"
lang: vi
permalink: /thtt/450/08-tinh-chat-duong-tron-euler-va-mot-so-bai-tap-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

*Chúng ta biết rằng đường tròn Euler của tam giác là đường tròn đi qua chín điểm: trung điểm các cạnh của tam giác; chân đường cao hạ từ ba đỉnh của tam giác xuống cạnh đối diện; trung điểm của các đoạn thẳng nối trực tâm của tam giác tới các đỉnh. Bài viết này xin trình bày một số bài toán liên quan tới đường tròn đặc biệt này.*

## Các tính chất cơ bản

**Tính chất 1.** *Cho tam giác $ABC$, các đường cao $AA_1; BB_1; CC_1$ cắt nhau tại $H$. Gọi $A'; B'; C'; M; N; P$ lần lượt là trung điểm của $BC; AC; AB; HA; HB; HC$. Khi đó chín điểm $A'; B'; C'; A_1; B_1; C_1; M; N; P$ cùng nằm trên một đường tròn (gọi là "đường tròn chín điểm Euler" hay gọi tắt là "đường tròn Euler" của tam giác $ABC$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h1-euler.svg' | relative_url }}" alt="Hình 1 — Đường tròn chín điểm Euler">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh (Hình 1).** Ta có $MN \parallel AB;\, NA' \parallel CH$. Từ đó $MN \perp NA'$ hay $\widehat{MNA'} = 90^\circ$. Tương tự $\widehat{MPA'} = 90^\circ;\, \widehat{MB'A'} = 90^\circ;\, \widehat{MC'A'} = 90^\circ$.
Mặt khác theo tính chất đường trung tuyến trong tam giác vuông ta có $MA = MB_1;\, A'B_1 = A'C$ nên $\triangle MAB_1$ và $\triangle A'B_1C$ cân. Do đó $\widehat{AB_1M} + \widehat{A'B_1C} = \widehat{MAB_1} + \widehat{B_1CA'} = 90^\circ$, suy ra $\widehat{MB_1A'} = 90^\circ$. Tương tự $\widehat{MC_1A'} = 90^\circ$.
Như vậy 7 điểm $B'; C'; A_1; B_1; C_1; N; P$ cùng nhìn $MA'$ dưới một góc vuông. Vậy chín điểm cùng nằm trên đường tròn đường kính $MA'$. $\square$

*Nhận xét:* $MA'; NB'; PC'$ đều là đường kính đường tròn Euler, nên chúng đồng quy tại tâm đường tròn Euler.

**Tính chất 2.** *Tâm đường tròn Euler của tam giác là trung điểm của đoạn thẳng nối tâm đường tròn ngoại tiếp và trực tâm của tam giác đó.*

**Chứng minh (Hình 1).** Gọi $J$ và $O$ lần lượt là tâm đường tròn Euler và tâm đường tròn ngoại tiếp $\triangle ABC$. Dễ chứng minh $\triangle HAB \sim \triangle OA'B'$ (g.g), từ đó $\dfrac{OA'}{HA} = \dfrac{B'A'}{BA} = \dfrac{1}{2}$ hay $OA' = MH$. Tứ giác $MOA'H$ là hình bình hành, mà $J$ là trung điểm $MA'$ nên $J$ là trung điểm $OH$. $\square$

*Nhận xét:*
1) Tâm đường tròn Euler nằm trên đường thẳng Euler (đi qua trọng tâm, trực tâm, tâm ngoại tiếp).
2) Bán kính đường tròn Euler bằng một nửa bán kính đường tròn ngoại tiếp.

## Một số bài toán áp dụng

**Bài toán 1.** *Cho tam giác $ABC$ vuông tại $A$. Gọi $M$ là trung điểm của $BC$. Lấy điểm $D$ trên đoạn thẳng $BM$. Đường thẳng qua $D$ vuông góc với $BC$ cắt đoạn thẳng $AC$ tại $E$. Gọi $F$ là giao điểm của tia $BE$ và đường tròn ngoại tiếp tam giác $ADM$ sao cho $E$ nằm giữa $B$ và $F$. Chứng minh rằng $\widehat{DAE} = \widehat{FAE}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h2-bai1.svg' | relative_url }}" alt="Hình 2 — Bài toán 1">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải (Hình 2).** Gọi $N$ là giao điểm của $DE$ và $AB$. Thấy rằng $E$ là trực tâm tam giác $BCN$ nên $BE \perp NC$. Đường tròn đi qua ba điểm $A, D, M$ chính là đường tròn Euler của tam giác $BNC$, mà $BE$ cắt đường tròn trên tại $F$, nên $F$ là chân đường cao hạ từ $B$ xuống $NC$. Các tứ giác $BDEA; BDFN; AEFN$ nội tiếp nên:
$$\widehat{DAE} = \widehat{DBE} = \widehat{FNE} = \widehat{FAE}. \quad \square$$

*Nhận xét:* Tương tự $DE$ là phân giác $\widehat{ADF}$, nên $E$ là tâm nội tiếp $\triangle ADF$, còn $B, C$ là tâm hai đường tròn bàng tiếp góc $F, A$ của $\triangle ADF$.

---

**Bài toán 2.** *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Gọi $I$ là tâm đường tròn bàng tiếp góc $A$ của tam giác. Gọi $M, N, P$ lần lượt là hình chiếu của $I$ lên $BC, CA, AB$. Chứng minh tâm đường tròn Euler của tam giác $MNP$ nằm trên đường thẳng $OI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h3-bai2.svg' | relative_url }}" alt="Hình 3 — Bài toán 2">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải (Hình 3).** Trước hết xét bổ đề: Cho ba tia chung gốc $Ox, Oy, Oz$; lấy $A, A' \in Ox$; $B, B' \in Oy$; $C, C' \in Oz$ sao cho $\dfrac{OA'}{OA} = \dfrac{OB'}{OB} = \dfrac{OC'}{OC}$. Khi đó $O$, tâm ngoại tiếp $\triangle ABC$ và tâm ngoại tiếp $\triangle A'B'C'$ thẳng hàng *(phép vị tự tâm $O$)*.

Quay lại bài toán: gọi $H, K, L$ lần lượt là giao điểm của $BI$ và $MP$, $AI$ và $NP$, $CI$ và $MN$; $H', K', L'$ lần lượt là giao điểm của $IB, IA, IC$ với $(O)$. Theo hệ thức lượng trong tam giác vuông:
$$IK \cdot IA = IH \cdot IB = IL \cdot IC = IP^2 = IM^2.$$
Mặt khác theo phương tích đối với $(O)$: $IK' \cdot IA = IH' \cdot IB = IL' \cdot IC$.
Suy ra $\dfrac{IK}{IK'} = \dfrac{IH}{IH'} = \dfrac{IL}{IL'}$. Theo bổ đề trên, $I$, tâm ngoại tiếp $\triangle HKL$ (chính là tâm đường tròn Euler của $\triangle MNP$ vì $H, K, L$ là trung điểm $MP, NP, MN$) và tâm ngoại tiếp $\triangle H'K'L'$ (tức $O$) thẳng hàng. $\square$

---

**Bài toán 3.** *Cho tam giác $ABC$ có trực tâm $H$ và một đường thẳng $d$ bất kỳ qua tâm đường tròn Euler của tam giác. Giả sử $A$ và $H$ nằm về một phía so với $d$, $B$ và $C$ nằm về một phía so với $d$. Chứng minh tổng khoảng cách từ $A$ và $H$ tới $d$ bằng tổng khoảng cách từ $B$ và $C$ tới $d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h4-bai3.svg' | relative_url }}" alt="Hình 4 — Bài toán 3">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải (Hình 4).** Gọi $A'$ và $M$ lần lượt là trung điểm của $BC$ và $HA$; $I, K, I_1, K_1, I_2, K_2$ lần lượt là hình chiếu của $A', M, B, C, H, A$ lên $d$. Theo tính chất đường trung bình hình thang ta có $BI_1 + CK_1 = 2A'I$ và $HI_2 + AK_2 = 2MK$.
Vì $d$ đi qua tâm đường tròn Euler (trung điểm $MA'$) nên $MK = A'I$. Từ đó $BI_1 + CK_1 = HI_2 + AK_2$. $\square$

---

**Bài toán 4.** *Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, $H$ là trực tâm tam giác. Vẽ đường kính $AD$. Gọi $M$ là trung điểm của $BC$. $I, J, K$ theo thứ tự là hình chiếu của $D$ lên $BH, CH$ và $BC$. Chứng minh bốn điểm $I, M, K, J$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h5-bai4.svg' | relative_url }}" alt="Hình 5 — Bài toán 4">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải (Hình 5).** Gọi $P = DJ \cap BH$, $Q = DI \cap CH$. Thấy rằng $Q$ là trực tâm $\triangle PHD$. Mặt khác tứ giác $BHCD$ là hình bình hành nên $M$ là trung điểm $HD$. Gọi $R$ là trung điểm $PQ$; theo tính chất đường tròn Euler của $\triangle HPD$, các điểm $M, I, J$ nằm trên đường tròn đường kính $RM$.
Lại có $\triangle HCD \sim \triangle PDQ$ (g.g), $CM$ và $DR$ là hai trung tuyến tương ứng nên $\triangle PRD \sim \triangle HMC \Rightarrow \widehat{RDP} = \widehat{MCH}$. Vì tứ giác $KJCD$ nội tiếp nên $\widehat{KDP} = \widehat{MCH}$. Vậy $\widehat{RDP} = \widehat{KDP}$ hay $R, K, D$ thẳng hàng. Cuối cùng vì $\widehat{MKR} = 90^\circ$ nên $K$ nằm trên đường tròn đường kính $MR$. $\square$

---

**Bài toán 5.** *Cho tam giác $ABC$. Các đường cao $AA', BB', CC'$ cắt nhau tại $H$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Đường tròn tâm $A'$ bán kính $A'O$ cắt đường thẳng $BC$ tại $A_1, A_2$; đường tròn tâm $B'$ bán kính $B'O$ cắt đường thẳng $AC$ tại $B_1, B_2$; đường tròn tâm $C'$ bán kính $C'O$ cắt đường thẳng $AB$ tại $C_1, C_2$. Chứng minh rằng sáu điểm $A_1, A_2, B_1, B_2, C_1, C_2$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-08-h6-bai5.svg' | relative_url }}" alt="Hình 6 — Bài toán 5">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải (Hình 6).** Gọi $J$ là trung điểm $OH$, $R$ là bán kính ngoại tiếp $\triangle ABC$. Khi đó $J$ là tâm đường tròn Euler nên $A'J = B'J = C'J = \dfrac{R}{2}$.
Theo định lí Pythagore và công thức đường trung tuyến ta có:
$$A_1H^2 = A'H^2 + A'A_1^2 = A'H^2 + A'O^2 = 2A'J^2 + \frac{OH^2}{2} = \frac{R^2 + OH^2}{2}.$$
Lập luận tương tự cho $A_2, B_1, B_2, C_1, C_2$ cho kết quả $A_1H^2 = A_2H^2 = B_1H^2 = B_2H^2 = C_1H^2 = C_2H^2 = \dfrac{R^2 + OH^2}{2}$.
Vậy sáu điểm cùng nằm trên đường tròn tâm $H$ bán kính $\sqrt{\dfrac{R^2 + OH^2}{2}}$. $\square$

## BÀI TẬP

1. Cho đường tròn $(O)$ ngoại tiếp tam giác $ABC$ và $MN$ là một đường kính thay đổi của đường tròn. Gọi $M_1, M_2$ lần lượt là hình chiếu của $M$ lên $AB, AC$; $N_1, N_2$ lần lượt là hình chiếu của $N$ lên $AB, AC$. Các đường thẳng $M_1M_2$ và $N_1N_2$ cắt nhau tại $I$. Chứng minh rằng $I$ nằm trên một đường tròn cố định.
2. Cho tam giác $ABC$ có trực tâm $H$. Gọi $I$ là tâm đường tròn Euler của tam giác; $d$ là một đường thẳng bất kỳ sao cho $A, B, C, H$ nằm về cùng một phía so với $d$. Chứng minh rằng tổng khoảng cách từ $A, B, C, H$ tới $d$ bằng $4$ lần khoảng cách từ $I$ tới $d$.
3. Cho tam giác $ABC$ nhọn có $AB > AC$. Kẻ các đường cao $AD, BE, CF$. Đường thẳng $EF$ cắt $BC$ tại $P$. Đường thẳng qua $D$ song song với $EF$ cắt các đường thẳng $AC, AB$ theo thứ tự tại $Q$ và $R$. Gọi $M$ là trung điểm của $BC$. Chứng minh bốn điểm $M, P, Q, R$ cùng nằm trên một đường tròn.
4. Cho tam giác $ABC$. $M$ là một điểm nằm trong tam giác không trùng với tâm đường tròn nội tiếp tam giác đó. Chứng minh rằng tồn tại điểm $N$ khác $M$ sao cho các hình chiếu vuông góc của $N$ và $M$ xuống các cạnh của tam giác cùng thuộc một đường tròn.
