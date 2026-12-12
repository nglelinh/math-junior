---
layout: thtt_article
title: "Về bài toán tính thể tích khối đa diện"
slug: "05-ve-bai-toan-tinh-the-tich-khoi-da-dien"
section: "Chuẩn bị thi vào đại học"
author: "Phan Cung Đức (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 402
month: "12"
year: 2010
magazine_pages: "6–8, 11"
pages: "6–8, 11"
lang: vi
permalink: /thtt/402/05-ve-bai-toan-tinh-the-tich-khoi-da-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán tính thể tích khối đa diện xuất hiện phổ biến trong các kì thi Đại học và Cao đẳng. Khó khăn lớn nhất đối với thí sinh thường là xác định chân đường cao và tính chiều cao của khối đa diện có đỉnh $S$ và mặt phẳng đáy $(P)$. Dưới đây là bốn trường hợp điển hình.

### TRƯỜNG HỢP 1
Xác định được mặt phẳng $(P_1)$ qua đỉnh $S$ và vuông góc $(P)$. Gọi $\Delta = (P) \cap (P_1)$ và $H$ là hình chiếu vuông góc của $S$ lên $\Delta$. Khi đó $SH$ chính là đường cao của khối đa diện.

**Thí dụ 1.** *Cho khối chóp $S.ABC$ có $BC = 2a$, $\widehat{BAC} = 90^\circ$, $\widehat{ACB} = \alpha$. Mặt phẳng $(SAB) \perp (ABC)$, $\triangle SAB$ cân tại $S$ và $\triangle SBC$ vuông. Tính thể tích khối chóp $S.ABC$.*

**Lời giải.** (Hình 1) Tam giác $ABC$ có $AB = 2a\sin\alpha$, $AC = 2a\cos\alpha \Rightarrow S_{ABC} = a^2\sin 2\alpha$. Vì $(SAB) \perp (ABC)$ và $SA = SB$ nên $SH \perp (ABC)$ với $H$ là trung điểm $AB$. Nếu $\triangle SBC$ vuông ở $B$ thì $CB \perp BA$ (vô lí); nếu vuông ở $C$ thì $\widehat{HCB} = 90^\circ$ (vô lí). Vậy $\triangle SBC$ vuông tại $S$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $K$ là trung điểm $BC$ thì $SK = \dfrac{1}{2}BC = a$, $HK = \dfrac{1}{2}AC = a\cos\alpha \Rightarrow SH = \sqrt{SK^2 - HK^2} = a\sin\alpha$. Vậy

$$V_{S.ABC} = \frac{1}{3}S_{ABC}\cdot SH = \frac{1}{3}a^3\sin 2\alpha\sin\alpha. \quad \square$$

**Thí dụ 2.** *Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$. Gọi $M, N$ là trung điểm $AB, BC$; $O_1, O_2$ là tâm các mặt $A_1B_1C_1D_1$ và $ADD_1A_1$. Tính thể tích tứ diện $MNO_1O_2$.*

**Lời giải.** (Hình 2) Ta có $(NO_1O_2) \perp (ABCD)$ theo giao tuyến $NE$ ($E$ là trung điểm $AD$). Gọi $O$ là tâm hình vuông $ABCD$ thì $MO \perp NE \Rightarrow MO$ là đường cao hình chóp $M.NO_1O_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $S_{NO_1O_2} = S_{NEE_1N_1} - (S_{NN_1O_1} + S_{E_1O_1O_2} + S_{ENO_2}) = a^2 - \dfrac{1}{2}\left(\dfrac{a^2}{2} + \dfrac{a^2}{4} + \dfrac{a^2}{2}\right) = \dfrac{3a^2}{8}$, suy ra

$$V_{M.NO_1O_2} = \frac{1}{3}\cdot\frac{3a^2}{8}\cdot\frac{a}{2} = \frac{a^3}{16}. \quad \square$$

---

### TRƯỜNG HỢP 2
Xác định được hai mặt phẳng $(P_1), (P_2)$ qua đỉnh $S$ và cùng vuông góc mặt phẳng đáy $(P)$. Giao tuyến $\Delta = (P_1) \cap (P_2)$ chứa đường cao của khối đa diện.

**Thí dụ 3.** *Cho khối chóp $S.ABCD$ đáy hình vuông cạnh $a$, $H$ là trung điểm $AB$, hai mặt phẳng $(SHC), (SHD)$ cùng vuông góc đáy. Tính thể tích khối chóp nếu khối chóp có ba mặt bên là tam giác vuông.*

**Lời giải.** (Hình 3) $SH$ là đường cao khối chóp. Theo định lí ba đường vuông góc, $\triangle SAD$ vuông tại $A$ và $\triangle SBC$ vuông tại $B$. Do $SC = SD > BC = a = CD$, $\triangle SCD$ không thể là tam giác vuông, nên $\triangle SAB$ phải vuông tại $S$. Suy ra $SH = \dfrac{a}{2}$ và $V_{S.ABCD} = \dfrac{1}{3}a^2\cdot\dfrac{a}{2} = \dfrac{a^3}{6}$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Thí dụ 4.** *Cho hình hộp $ABCD.A_1B_1C_1D_1$ đáy hình thoi cạnh $a$, $\widehat{BAD} = 60^\circ$. Hai mặt chéo $(ACC_1A_1)$ và $(BDD_1B_1)$ cùng vuông góc đáy. Gọi $M, N$ là trung điểm $CD, B_1C_1$ và $MN \perp BD_1$. Tính thể tích hình hộp.*

**Lời giải.** (Hình 4) $S_{ABCD} = \dfrac{a^2\sqrt{3}}{2}$. Giao tuyến $OO_1$ vuông góc đáy nên hình hộp là hình hộp đứng. Vì $MN \parallel OB_1$ nên trong hình chữ nhật $BDD_1B_1$ có $BD_1 \perp B_1O \Leftrightarrow BD = \sqrt{2}BB_1 \Leftrightarrow BB_1 = \dfrac{a\sqrt{2}}{2}$. Vậy $V = \dfrac{a^2\sqrt{3}}{2}\cdot\dfrac{a\sqrt{2}}{2} = \dfrac{a^3\sqrt{6}}{4}$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

---

### TRƯỜNG HỢP 3
Với khối chóp $S.A_1A_2\dots A_n$, ba mệnh đề sau tương đương: (1) các cạnh bên bằng nhau; (2) các cạnh bên nghiêng đều trên đáy; (3) đáy nội tiếp được và chân đường cao trùng tâm đường tròn ngoại tiếp đáy.

**Thí dụ 5.** *Xét các khối chóp $S.ABCD$ đáy hình bình hành $ABCD$ có $AB = a$ và $SA = SB = SC = SD = \dfrac{a\sqrt{5}}{2}$. Tìm thể tích lớn nhất.*

**Lời giải.** (Hình 5) Đáy nội tiếp được nên $ABCD$ là hình chữ nhật, chân đường cao $H = AC \cap BD$. Đặt $BC = x$ ($0 < x < 2a$), ta có $SH^2 = SA^2 - AH^2 = \dfrac{4a^2 - x^2}{4}$, suy ra

$$V_{S.ABCD} = \frac{1}{3}ax\sqrt{\frac{4a^2 - x^2}{4}} = \frac{a}{6}\sqrt{x^2(4a^2 - x^2)} \le \frac{a^3}{3}.$$

Dấu bằng xảy ra khi $x = a\sqrt{2}$. Vậy $\max V_{S.ABCD} = \dfrac{a^3}{3}$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Thí dụ 6.** *Cho khối chóp $S.ABC$ có $SA = 1, SB = 2, SC = 3$, $\widehat{ASB} = 60^\circ, \widehat{ASC} = 90^\circ, \widehat{BSC} = 120^\circ$. Tính thể tích khối chóp.*

**Lời giải.** Trên $SB, SC$ lấy $B_1, C_1$ sao cho $SB_1 = SC_1 = SA = 1$. Khi đó $AB_1 = 1, AC_1 = \sqrt{2}, B_1C_1 = \sqrt{3}$, nên $\triangle AB_1C_1$ vuông tại $A$ và $SH_1 \perp (AB_1C_1)$ với $H_1$ là trung điểm $B_1C_1$, $SH_1 = \dfrac{1}{2}$. Do đó $V_{S.AB_1C_1} = \dfrac{1}{3}\cdot\dfrac{\sqrt{2}}{2}\cdot\dfrac{1}{2} = \dfrac{\sqrt{2}}{12}$, và $V_{S.ABC} = 6V_{S.AB_1C_1} = \dfrac{\sqrt{2}}{2}$ (đvtt). $\square$

---

### TRƯỜNG HỢP 4
Với khối chóp $S.A_1A_2\dots A_n$, ba mệnh đề sau tương đương: (1) các mặt bên nghiêng đều trên đáy; (2) đường cao các mặt bên kẻ từ $S$ xuống các cạnh đáy bằng nhau; (3) chân đường cao $H$ cách đều các cạnh đáy (nếu $H$ nằm trong đáy thì $H$ là tâm đường tròn nội tiếp đáy).

**Thí dụ 7.** *Cho khối chóp $S.ABCD$ đáy hình thoi cạnh $a$, $\widehat{BAD} = 60^\circ$. Các mặt phẳng $(SAB), (SBD), (SAD)$ nghiêng đều với đáy một góc $\alpha$. Tính thể tích khối chóp.*

**Lời giải.** Chân đường cao $H$ cách đều các đường thẳng $AB, BD, AD$:
1) Nếu $H$ nằm trong $\triangle ABD$ (Hình 6) thì $H$ là tâm tam giác đều $ABD$: $HO = \dfrac{a\sqrt{3}}{6} \Rightarrow SH = \dfrac{a\sqrt{3}}{6}\tan\alpha$, suy ra $V_{S.ABCD} = \dfrac{a^3\tan\alpha}{12}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 7 (Trường hợp 1)">
  <figcaption>Hình 6</figcaption>
</figure>

2) Nếu $H$ nằm ngoài $\triangle ABD$ (Hình 7) thì $H$ là tâm đường tròn bàng tiếp của tam giác đều $ABD$ (chẳng hạn $H \equiv C$): bán kính $CO = \dfrac{a\sqrt{3}}{2} \Rightarrow SH = \dfrac{a\sqrt{3}}{2}\tan\alpha$, suy ra $V_{S.ABCD} = \dfrac{a^3\tan\alpha}{4}$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 7 (Trường hợp 2)">
  <figcaption>Hình 7</figcaption>
</figure>

**Thí dụ 8.** *Cho khối chóp $S.ABCD$ có đáy là hình thang cân, đáy lớn $AB = 4CD$, chiều cao đáy bằng $a$. Bốn đường cao của bốn mặt bên kẻ từ $S$ đều bằng $b$. Tính thể tích hình chóp.*

**Lời giải.** (Hình 8) Chân đường cao $H$ nằm trong đáy và là tâm đường tròn nội tiếp hình thang cân $ABCD$ (trung điểm $MN$, với $M, N$ là trung điểm $AB, CD$). Đường tròn nội tiếp có bán kính $HM = HN = HE = \dfrac{a}{2}$, nên $SH = \dfrac{1}{2}\sqrt{4b^2 - a^2}$ ($b > \dfrac{a}{2}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/05-hinh-8.svg' | relative_url }}" alt="Hình 8 — Thí dụ 8">
  <figcaption>Hình 8</figcaption>
</figure>

Đặt $CN = x$ thì $BM = 4x$, $CE = x$, $BE = 4x$. Vì $\triangle HBC$ vuông tại $H$ nên $HE^2 = EB\cdot EC \Leftrightarrow \dfrac{a^2}{4} = 4x^2 \Leftrightarrow x = \dfrac{a}{4} \Rightarrow CD = \dfrac{a}{2}, AB = 2a \Rightarrow S_{ABCD} = \dfrac{5a^2}{4}$. Vậy

$$V_{S.ABCD} = \frac{1}{3}\cdot\frac{5a^2}{4}\cdot\frac{1}{2}\sqrt{4b^2 - a^2} = \frac{5a^2}{24}\sqrt{4b^2 - a^2}. \quad \square$$

### Bài tập

1. Cho khối chóp $S.ABCD$ đáy hình vuông cạnh $a$, $\triangle SAB$ cân tại $S$, $(SAB) \perp (ABC)$. Giả sử $E$ là trung điểm $SC$ và $(ABE) \perp (SCD)$. Tính thể tích khối chóp đó.
2. Hình chóp $S.ABC$ có $SA = a$; $SA$ tạo với đáy góc $\alpha$; $\widehat{ABC} = 90^\circ, \widehat{ACB} = \varphi$; $G$ là trọng tâm $\triangle ABC$. Hai mặt phẳng $(SGB), (SGC)$ cùng vuông góc $(ABC)$. Tính thể tích hình chóp.
3. Hình lăng trụ $ABC.A_1B_1C_1$ đáy tam giác đều cạnh $a$, các cạnh $A_1A, A_1B, A_1C$ nghiêng đều trên đáy một góc $\alpha$. Tính diện tích xung quanh và thể tích lăng trụ.
4. Hình chóp $S.A_1A_2\dots A_n$ ($n \ge 3$) có diện tích đáy bằng $D$, chu vi đáy bằng $P$. Các mặt bên nghiêng đều trên đáy góc $\alpha$, hình chiếu của $S$ nằm trong đáy. Tính thể tích hình chóp.
