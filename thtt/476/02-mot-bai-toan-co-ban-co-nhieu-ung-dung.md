---
layout: thtt_article
title: "Một bài toán cơ bản có nhiều ứng dụng"
slug: 02-mot-bai-toan-co-ban-co-nhieu-ung-dung
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 476
month: "02"
year: 2017
magazine_pages: "4–7"
pages: "4–7"
lang: vi
permalink: /thtt/476/02-mot-bai-toan-co-ban-co-nhieu-ung-dung/
---

Từ một hệ thức hình học sơ cấp gắn với đường phân giác, ta có thể xâu chuỗi và giải quyết nhiều bài toán quen thuộc cũng như các bài toán tìm điểm cố định, cực trị và hệ thức trong đường tròn.

## Bài toán 1 (Bài toán cơ bản)

Cho tam giác $ABC$ và đường phân giác trong $AD$. Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại $E$. Chứng minh rằng

$$\frac{1}{AB} + \frac{1}{AC} = \frac{1}{AE}. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Vì $DE \parallel AC$ nên theo định lí Thales:

$$\frac{AE}{AB} = \frac{DC}{BC}. \tag{1}$$

Lại có $DE \parallel AC \Rightarrow \widehat{A_2} = \widehat{ADE}$ (so le trong), mà $\widehat{A_1} = \widehat{A_2}$ nên $\widehat{A_1} = \widehat{ADE}$, suy ra $\triangle EAD$ cân tại $E \Rightarrow AE = ED$. Theo hệ quả định lí Thales:

$$\frac{AE}{AC} = \frac{DE}{AC} = \frac{BD}{BC}. \tag{2}$$

Cộng (1) và (2) theo vế:

$$\frac{AE}{AB} + \frac{AE}{AC} = 1 \Rightarrow \frac{1}{AB} + \frac{1}{AC} = \frac{1}{AE}.$$

**Nhận xét.** Từ hệ thức $(*)$ ta thu được ngay ba trường hợp đặc biệt quen thuộc:
- Khi $\widehat{BAC} = 120^\circ$: $\triangle ADE$ đều $\Rightarrow AE = AD$, suy ra **Bài toán 1.1:** $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AD}$.
- Khi $\widehat{BAC} = 90^\circ$: $\triangle ADE$ vuông cân $\Rightarrow AE = \dfrac{AD}{\sqrt{2}}$, suy ra **Bài toán 1.2:** $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{\sqrt{2}}{AD}$.
- Khi $\widehat{BAC} = 60^\circ$: $\triangle EAD$ cân có $\widehat{A_1} = 30^\circ \Rightarrow AE = \dfrac{AD}{\sqrt{3}}$, suy ra **Bài toán 1.3:** $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{\sqrt{3}}{AD}$.

## Bài toán 2

Cho tam giác $ABC$ có $AB = c$, $BC = a$, $CA = b$; gọi $l_a, l_b, l_c$ là độ dài các đường phân giác trong ứng với các cạnh $a, b, c$. Chứng minh rằng

$$\frac{1}{l_a} + \frac{1}{l_b} + \frac{1}{l_c} > \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $AD, BM, CN$ là các đường phân giác trong; kẻ $DE \parallel AC$ ($E \in AB$). Theo Bài toán 1, $\triangle ADE$ cân tại $E$ và

$$\frac{1}{AB} + \frac{1}{AC} = \frac{1}{AE}. \tag{1}$$

Theo bất đẳng thức tam giác: $AE + ED > AD \Rightarrow 2AE > AD \Rightarrow \dfrac{1}{AE} < \dfrac{2}{AD}$ (2). Từ (1) và (2) suy ra

$$\frac{1}{AB} + \frac{1}{AC} < \frac{2}{AD} \Rightarrow \frac{1}{l_a} > \frac{1}{2}\left(\frac{1}{b} + \frac{1}{c}\right).$$

Tương tự có $\dfrac{1}{l_b} > \dfrac{1}{2}\left(\dfrac{1}{c} + \dfrac{1}{a}\right)$ và $\dfrac{1}{l_c} > \dfrac{1}{2}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$. Cộng ba BĐT suy ra $\dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c} > \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.

## Bài toán 3

Cho tam giác $ABC$ cân tại $A$, một đường thẳng $d$ bất kỳ đi qua trọng tâm $G$ và cắt các cạnh $AB, AC$ lần lượt tại $M, N$. Chứng minh rằng tổng $\dfrac{1}{AM} + \dfrac{1}{AN}$ không phụ thuộc vào vị trí đường thẳng $d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $AD$ là đường trung tuyến (cũng là đường phân giác góc $\widehat{BAC}$). Kẻ $GE \parallel AC$ ($E \in AB$). Vì $G$ cố định nên $E$ cố định, suy ra $AE$ không đổi. Áp dụng Bài toán 1 cho $\triangle AMN$ có phân giác $AG$:

$$\frac{1}{AM} + \frac{1}{AN} = \frac{1}{AE} \quad \text{(không đổi)}.$$

*Nhận xét:* Kẻ thêm $DK \parallel GE \parallel AC$ ($K \in AB$). Do $DB = DC$ nên $AK = \frac{1}{2}AB$; theo định lí Thales $\frac{AE}{AK} = \frac{AG}{AD} = \frac{2}{3} \Rightarrow AE = \frac{1}{3}AB$. Vậy $\dfrac{1}{AM} + \dfrac{1}{AN} = \dfrac{3}{AB}$.

## Bài toán 4

Cho góc $\widehat{xAy}$, các điểm $B, C$ lần lượt chuyển động trên các tia $Ax, Ay$ sao cho $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{k}$ ($k > 0$ là hằng số). Chứng minh rằng đường thẳng $BC$ luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Kẻ tia phân giác $Az$ của góc $\widehat{xAy}$, gọi $D = Az \cap BC$, kẻ $DE \parallel Ax$ ($E \in Ay$). Theo Bài toán 1: $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE}$. Kết hợp giả thiết suy ra $AE = k$ không đổi, nên $E$ cố định và đường thẳng $DE$ cố định. Do đó $D = Az \cap DE$ cố định; vậy $BC$ luôn đi qua $D$ cố định.

## Bài toán 5

Cho tam giác $ABC$, $AD$ và $AE$ lần lượt là các đường phân giác trong và phân giác ngoài. Chứng minh rằng

$$\frac{1}{CD} + \frac{1}{CE} = \frac{2}{CB}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Trên tia $CA$ lấy điểm $M$ sao cho $CE = CM$. Gọi $I$ là giao điểm của $MD$ với tia phân giác góc $\widehat{ACB}$, kẻ $IK \parallel BC$ ($K \in AC$). Theo Bài toán 1 cho $\triangle CMD$:

$$\frac{1}{CD} + \frac{1}{CE} = \frac{1}{CD} + \frac{1}{CM} = \frac{1}{CK}. \tag{1}$$

Vì $AD, AE$ là phân giác trong và phân giác ngoài của $\triangle ABC$ nên

$$\frac{AB}{AC} = \frac{DB}{DC} = \frac{EB}{EC} \Rightarrow \frac{CD}{CE} = \frac{DB}{EB}. \tag{2}$$

Vì $CI$ là phân giác của $\triangle CMD$ nên $\dfrac{CD}{CE} = \dfrac{CD}{CM} = \dfrac{DI}{MI}$ (3). Từ (2) và (3) suy ra $\dfrac{DB}{EB} = \dfrac{DI}{MI} \Rightarrow BI \parallel EM$ (Thales đảo).

Kéo dài $BI$ cắt $AC$ tại $P$. Do $BP \parallel EM$, theo định lí Thales: $\dfrac{CB}{CE} = \dfrac{CP}{CM} \Rightarrow CB = CP$, nên $\triangle CBP$ cân tại $C$. Do $CI$ là phân giác góc $\widehat{C}$ nên $IB = IP$. Trong $\triangle CBP$, $IK \parallel BC$ đi qua trung điểm $I$ của $BP$ nên $IK$ là đường trung bình, suy ra $IK = \dfrac{BC}{2}$. Lại có $IK = CK$ nên $CK = \dfrac{BC}{2}$ (4). Từ (1) và (4) suy ra $\dfrac{1}{CD} + \dfrac{1}{CE} = \dfrac{2}{CB}$.

## Bài toán 6

Cho tam giác $ABC$ có $\widehat{A} = 2\widehat{B} = 4\widehat{C}$. Chứng minh rằng

$$\frac{1}{AB} = \frac{1}{BC} + \frac{1}{AC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Qua $A$ kẻ đường thẳng song song với $BC$ cắt tia phân giác góc $\widehat{ABC}$ tại $M$; gọi $N = AB \cap CM$. Áp dụng Bài toán 1 cho $\triangle NBC$ có phân giác $BM$ và $MA \parallel BC$:

$$\frac{1}{AB} = \frac{1}{BC} + \frac{1}{BN}. \tag{1}$$

Ta có $\widehat{AMB} = \widehat{CBM} = \widehat{ABM} = \widehat{ACB}$, nên tứ giác $AMCB$ nội tiếp. Suy ra $\widehat{ACM} = \widehat{ABM} = \widehat{ACB}$, $\widehat{NMA} = \widehat{NCB} = 2\widehat{ACB}$, và

$$\widehat{NMB} = \widehat{NMA} + \widehat{AMB} = 3\widehat{ACB}. \tag{2}$$

Trong $\triangle NMB$: $\widehat{MNB} = 180^\circ - (\widehat{NMB} + \widehat{MBN}) = 180^\circ - 4\widehat{ACB}$ (3).

Mặt khác $\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ$ và $\widehat{A} = 2\widehat{B} = 4\widehat{C} \Rightarrow 7\widehat{ACB} = 180^\circ \Rightarrow 180^\circ - 4\widehat{ACB} = 3\widehat{ACB}$ (4).

Từ (3) và (4) có $\widehat{MNB} = 3\widehat{ACB} = \widehat{NMB}$, nên $\triangle BMN$ cân tại $B \Rightarrow BM = BN$. Hình thang $ABCM$ có $\widehat{ABC} = \widehat{MCB} = 2\widehat{ACB}$ nên là hình thang cân $\Rightarrow MB = AC$. Do đó $BN = AC$; thay vào (1) được $\dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{AC}$.

## Bài toán 7

Cho tam giác $ABC$. Hai đường thẳng $m \parallel n$ thay đổi lần lượt đi qua $B, C$ sao cho $m, n$ chỉ có một điểm chung với các cạnh của $\triangle ABC$. Gọi $M = m \cap AC$, $N = n \cap AB$. Tìm giá trị lớn nhất của tổng $\dfrac{1}{MB} + \dfrac{1}{NC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h7.svg' | relative_url }}" alt="Hình 7 — Bài toán 7">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.** Trên tia $BC$ lấy điểm $D$ sao cho $BD = CN$. Gọi $E$ là giao điểm của $MD$ với tia phân giác góc $\widehat{MBC}$, kẻ $EF \parallel BC$ ($F \in BM$). Theo Bài toán 1 cho $\triangle MBD$:

$$\frac{1}{MB} + \frac{1}{NC} = \frac{1}{MB} + \frac{1}{BD} = \frac{1}{BF}. \tag{1}$$

Theo tính chất phân giác trong $\triangle BDM$: $\dfrac{CN}{BM} = \dfrac{BD}{BM} = \dfrac{ED}{EM}$ (2). Vì $BM \parallel CN$ nên theo hệ quả Thales: $\dfrac{CN}{BM} = \dfrac{CA}{MA}$ (3). Từ (2) và (3) suy ra $\dfrac{ED}{EM} = \dfrac{CA}{MA} \Rightarrow AE \parallel CD$ (Thales đảo), mà $EF \parallel BC$ nên ba điểm $A, E, F$ thẳng hàng.

Kẻ $FH \perp BC$ ($H \in BC$) thì $BF \ge FH$ (4). Do $AF \parallel BC$ nên $FH$ bằng khoảng cách giữa hai đường thẳng song song cố định $AF$ và $BC$ (chính là đường cao từ $A$ của $\triangle ABC$), không đổi. Từ (1) và (4) suy ra

$$\frac{1}{MB} + \frac{1}{NC} \le \frac{1}{FH}.$$

Đẳng thức xảy ra $\Leftrightarrow H \equiv B \Leftrightarrow m \perp BC$. Vậy $\max\left(\dfrac{1}{MB} + \dfrac{1}{NC}\right) = \dfrac{1}{FH}$ khi $m \perp BC$.

## Bài toán 8

Cho góc $\widehat{xOy} \neq 180^\circ$ và điểm cố định $M$ nằm trong góc. Đường thẳng $d$ đi qua $M$ cắt $Ox, Oy$ lần lượt tại $A, B$. Tìm giá trị lớn nhất của tổng $\dfrac{1}{MA} + \dfrac{1}{MB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h8.svg' | relative_url }}" alt="Hình 8 — Bài toán 8">
  <figcaption>Hình 8</figcaption>
</figure>

**Lời giải.** Trên tia $MO$ lấy $C$ sao cho $MC = MB$, gọi $D$ là giao điểm của $AC$ với phân giác góc $\widehat{OMA}$. Kẻ $DE \parallel OM$ ($E \in AB$) và $MK \parallel Oy$ ($K \in Ox$). Theo tính chất phân giác trong $\triangle MCA$:

$$\frac{MB}{MA} = \frac{MC}{MA} = \frac{CD}{AD}. \tag{1}$$

Vì $MK \parallel Oy$ nên $\dfrac{MB}{MA} = \dfrac{OK}{KA}$ (2). Từ (1) và (2) suy ra $\dfrac{OK}{KA} = \dfrac{CD}{AD} \Rightarrow KD \parallel OC$ (Thales đảo), nên $K, D, E$ thẳng hàng.

Kẻ $MH \perp KE$ ($H \in KE$) thì $ME \ge MH$ (3). Vì $M$ cố định nên $MK, OM$ cố định, suy ra đường thẳng $KE$ cố định và độ dài $MH$ không đổi. Theo Bài toán 1:

$$\frac{1}{MB} + \frac{1}{MA} = \frac{1}{MC} + \frac{1}{MA} = \frac{1}{ME} \le \frac{1}{MH}.$$

Đẳng thức xảy ra $\Leftrightarrow E \equiv H \Leftrightarrow d \perp OM$. Vậy $\max\left(\dfrac{1}{MB} + \dfrac{1}{MA}\right) = \dfrac{1}{MH}$ khi $d \perp OM$.

## Bài toán 9

Từ điểm $A$ ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB, AC$ ($B, C$ là tiếp điểm). Tia $AO$ cắt $(O)$ tại $M, N$ ($M$ nằm giữa $A$ và $N$). Vẽ đường kính $CE$, $AE$ cắt $(O)$ tại $D$, $DB$ cắt $AO$ tại $I$. Chứng minh rằng

$$\frac{1}{AI} = \frac{1}{AM} + \frac{1}{AN}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-02-h9.svg' | relative_url }}" alt="Hình 9 — Bài toán 9">
  <figcaption>Hình 9</figcaption>
</figure>

**Lời giải.** Trên đoạn $AB$ lấy $K$ sao cho $AK = AM$; gọi $P$ là giao điểm của $KN$ với tia phân giác góc $\widehat{BAN}$. Ta có $\widehat{EBC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow BE \perp BC$, mà $OA \perp BC \Rightarrow OA \parallel BE \Rightarrow \widehat{BED} = \widehat{IAD}$.

Lại có $\widehat{BED} = \widehat{ABD} = \frac{1}{2}\text{sđ}\wideparen{BD}$ nên $\widehat{ABD} = \widehat{IAD} \Rightarrow \triangle IAD \sim \triangle IBA$ (g.g):

$$\frac{IA}{IB} = \frac{ID}{IA} \Rightarrow IA^2 = IB \cdot ID. \tag{1}$$

Dễ thấy $IM \cdot IN = ID \cdot IB$ (2). Từ (1) và (2) suy ra $IA^2 = IM \cdot IN$, dẫn tới:

$$\frac{IA}{IN} = \frac{IM}{IA} = \frac{IA + IM}{IN + IA} = \frac{AM}{AN} = \frac{AK}{AN}. \tag{3}$$

Vì $AP$ là phân giác của $\triangle AKN$ nên $\dfrac{AK}{AN} = \dfrac{KP}{PN}$ (4). Từ (3) và (4) suy ra $\dfrac{IA}{IN} = \dfrac{KP}{PN} \Rightarrow PI \parallel AK$ (Thales đảo). Áp dụng Bài toán 1 cho $\triangle AKN$ ta được:

$$\frac{1}{AI} = \frac{1}{AK} + \frac{1}{AN} = \frac{1}{AM} + \frac{1}{AN}.$$

## Bài tập

1. Cho hình bình hành $ABCD$, một đường thẳng đi qua $A$ cắt $BD, CB, CD$ lần lượt tại $E, K, G$. Chứng minh rằng $\dfrac{1}{AE} = \dfrac{1}{AK} + \dfrac{1}{AG}$.
2. Cho tam giác đều $ABC$. Trên tia $BA$ lấy điểm $E$ ($A$ nằm giữa $B$ và $E$). Gọi $D$ là điểm đối xứng với $E$ qua $BC$, $CD$ cắt $AB$ tại $F$. Chứng minh rằng $\dfrac{1}{BC} = \dfrac{1}{BD} + \dfrac{1}{BF}$.
3. Cho tam giác $ABC$ có đường phân giác trong $AD$, $O$ là điểm bất kỳ trên $AD$ ($O$ khác $A, D$). Tia $BO$ cắt $AC$ tại $E$, tia $CO$ cắt $AB$ tại $F$. Chứng minh rằng $\triangle ABC$ cân tại $A$ nếu
   $$\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}.$$
4. Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$, $D$ là điểm bất kỳ trên cung nhỏ $BC$, $DA$ cắt $BC$ tại $E$. Gọi $H, I, K$ lần lượt là hình chiếu của $D$ trên các đường thẳng $BC, AB, AC$. Chứng minh rằng:
   a) $\dfrac{1}{DE} = \dfrac{1}{DB} + \dfrac{1}{DC}$; \qquad b) $\dfrac{1}{DH} = \dfrac{1}{DI} + \dfrac{1}{DK}$.
