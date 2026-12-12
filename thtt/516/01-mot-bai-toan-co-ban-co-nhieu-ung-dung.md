---
layout: thtt_article
title: "Một bài toán cơ bản có nhiều ứng dụng"
slug: "01-mot-bai-toan-co-ban-co-nhieu-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 516
month: 6
year: 2020
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/516/01-mot-bai-toan-co-ban-co-nhieu-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Từ một bài toán đơn giản, nếu chịu khó suy nghĩ, tìm tòi, xâu chuỗi các bài toán lại với nhau thì chúng ta sẽ có được nhiều kết quả thú vị. Chúng ta cùng bắt đầu bằng bài toán sau đây:

**Bài toán 1.** *Cho tam giác $ABC$, đường phân giác trong $AD$. Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại $E$. Chứng minh rằng $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE}$ $(*)$.*

**Lời giải.** Theo định lí Thales ta có:
$$DE \parallel AC \Rightarrow \frac{AE}{AB} = \frac{DC}{BC} \quad (1).$$

Vì $DE \parallel AC \Rightarrow \widehat{A_2} = \widehat{ADE}$ (hai góc so le trong), mà $\widehat{A_1} = \widehat{A_2}$ (gt) nên $\widehat{A_1} = \widehat{ADE} \Rightarrow \triangle EAD$ cân tại $E \Rightarrow AE = ED$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Tam giác ABC, phân giác AD, DE song song AC">
</figure>

Theo hệ quả của định lí Thales ta có:
$$DE \parallel AC \Rightarrow \frac{AE}{AC} = \frac{DE}{AC} = \frac{BD}{BC} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{AE}{AB} + \frac{AE}{AC} = 1 \Rightarrow \frac{1}{AB} + \frac{1}{AC} = \frac{1}{AE}.$$

**Nhận xét.**
- Nếu cho $\widehat{BAC} = 120^\circ$ thì suy ra $\triangle ADE$ đều $\Rightarrow AE = AD$. Thay vào hệ thức $(*)$ ta được:
$$\frac{1}{AB} + \frac{1}{AC} = \frac{1}{AD}.$$
- Nếu cho $\widehat{BAC} = 90^\circ$ thì suy ra $\triangle ADE$ vuông cân $\Rightarrow AE = \dfrac{AD}{\sqrt{2}}$. Thay vào hệ thức $(*)$ ta được:
$$\frac{1}{AB} + \frac{1}{AC} = \frac{\sqrt{2}}{AD}.$$
- Nếu cho $\widehat{BAC} = 60^\circ$ thì suy ra $\triangle EAD$ cân có $\widehat{A_1} = 30^\circ \Rightarrow AE = \dfrac{AD}{\sqrt{3}}$. Thay vào hệ thức $(*)$ ta được:
$$\frac{1}{AB} + \frac{1}{AC} = \frac{\sqrt{3}}{AD}.$$

Từ đó ta có các bài toán quen thuộc sau:

**Bài toán 1.1.** *Cho tam giác $ABC$ có $\widehat{BAC} = 120^\circ$, đường phân giác trong $AD$. Chứng minh rằng $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AD}$.*

**Bài toán 1.2.** *Cho tam giác $ABC$ có $\widehat{BAC} = 90^\circ$, đường phân giác trong $AD$. Chứng minh rằng $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{\sqrt{2}}{AD}$.*

**Bài toán 1.3.** *Cho tam giác $ABC$ có $\widehat{BAC} = 60^\circ$, đường phân giác trong $AD$. Chứng minh rằng $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{\sqrt{3}}{AD}$.*

---

**Bài toán 2.** *Cho tam giác $ABC$ có $AB = c, BC = a, CA = b$. Gọi $l_a, l_b, l_c$ lần lượt là độ dài các đường phân giác trong ứng với các cạnh $a, b, c$ của $\triangle ABC$. Chứng minh rằng*
$$\frac{1}{l_a} + \frac{1}{l_b} + \frac{1}{l_c} > \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

**Lời giải.** Gọi $AD, BM, CN$ là các đường phân giác trong của $\triangle ABC$ và kẻ $DE \parallel AC$ ($E \in AB$). Theo bài toán 1 ta có $\triangle ADE$ cân và
$$\frac{1}{AB} + \frac{1}{AC} = \frac{1}{AE} \quad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Ba đường phân giác trong AD, BM, CN và DE song song AC">
</figure>

Áp dụng bất đẳng thức tam giác vào $\triangle ADE$ ta có:
$$AE + ED > AD \Rightarrow 2AE > AD \Rightarrow \frac{1}{AE} < \frac{2}{AD} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{1}{AB} + \frac{1}{AC} < \frac{2}{AD} \Leftrightarrow \frac{1}{AD} > \frac{1}{2}\left(\frac{1}{AB} + \frac{1}{AC}\right)$$
hay $\dfrac{1}{l_a} > \dfrac{1}{2}\left(\dfrac{1}{b} + \dfrac{1}{c}\right)$.

Tương tự có: $\dfrac{1}{l_b} > \dfrac{1}{2}\left(\dfrac{1}{c} + \dfrac{1}{a}\right)$; $\dfrac{1}{l_c} > \dfrac{1}{2}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$. Cộng từng vế của ba bất đẳng thức trên ta được:
$$\frac{1}{l_a} + \frac{1}{l_b} + \frac{1}{l_c} > \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

---

**Bài toán 3.** *Cho tam giác $ABC$ cân tại $A$, một đường thẳng $d$ bất kì đi qua trọng tâm $G$ của tam giác và cắt các cạnh $AB, AC$ lần lượt tại $M, N$. Chứng minh rằng tổng $\dfrac{1}{AM} + \dfrac{1}{AN}$ không phụ thuộc vào vị trí của đường thẳng $d$.*

**Lời giải.** Gọi $AD$ là đường trung tuyến, kẻ $GE \parallel AC$ ($E \in AB$). Vì $\triangle ABC$ cho trước nên $G$ cố định, suy ra đường thẳng $GE$ (song song với $AC$) cố định. Vì $E$ là giao điểm của hai đường thẳng cố định $EG$ và $AB$ nên điểm $E$ cố định, do đó độ dài đoạn thẳng $AE$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3: Tam giác cân ABC, đường thẳng d qua trọng tâm G">
</figure>

Mặt khác theo bài toán 1 ta có:
$$\frac{1}{AM} + \frac{1}{AN} = \frac{1}{AE} \quad (\text{không đổi}).$$

Vậy tổng $\dfrac{1}{AM} + \dfrac{1}{AN}$ không phụ thuộc vào vị trí của đường thẳng $d$.

**Nhận xét.** Chúng ta cũng có thể chứng minh tổng $\dfrac{1}{AM} + \dfrac{1}{AN}$ không đổi như sau:

Kẻ $GE \parallel DK \parallel AC$ ($E, K \in AB$), khi đó theo bài toán 1 ta có:
$$\frac{1}{AM} + \frac{1}{AN} = \frac{1}{AE} \quad (1).$$

Xét $\triangle ABC$ có $DB = DC$ và $DK \parallel AC \Rightarrow AK = \dfrac{1}{2}AB$.

Theo định lí Thales ta có:
$$GE \parallel DK \Rightarrow \frac{AE}{AK} = \frac{AG}{AD} = \frac{2}{3} \Rightarrow \frac{AE}{AB} = \frac{1}{3} \Rightarrow AE = \frac{1}{3}AB \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{1}{AM} + \dfrac{1}{AN} = \dfrac{3}{AB}$ (không đổi).

---

**Bài toán 4.** *Cho góc $xAy$, các điểm $B, C$ theo thứ tự chuyển động trên các tia $Ax, Ay$ sao cho $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{k}$ ($k$ là hằng số dương). Chứng minh rằng đường thẳng $BC$ luôn đi qua một điểm cố định.*

**Lời giải.** Kẻ tia phân giác $Az$ của góc $\widehat{xAy}$. Gọi $D = Az \cap BC$, kẻ $DE \parallel Ax$ ($E \in Ay$). Theo bài toán 1 ta có: $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE}$. Kết hợp với giả thiết $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{k}$ ta có $AE = k \Rightarrow$ điểm $E$ cố định nên đường thẳng $DE$ cố định. Như vậy điểm $D$ là giao điểm của hai đường thẳng cố định $Az$ và $DE$ nên điểm $D$ cố định. Vậy đường thẳng $BC$ luôn đi qua một điểm cố định $D$ được xác định như trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4: Góc xAy và điểm cố định D trên tia phân giác Az">
</figure>

---

**Bài toán 5.** *Cho tam giác $ABC$, $AD$ và $AE$ lần lượt là các đường phân giác trong và đường phân giác ngoài của tam giác. Chứng minh rằng $\dfrac{1}{CD} + \dfrac{1}{CE} = \dfrac{2}{CB}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5: Phân giác trong AD và phân giác ngoài AE của tam giác ABC">
</figure>

Trên tia $CA$ lấy điểm $M$ sao cho $CE = CM$. Gọi $I$ là giao điểm của $MD$ với đường phân giác của góc $ACB$, kẻ $IK \parallel BC$ ($K \in AC$). Khi đó theo bài toán 1 ta có:
$$\frac{1}{CD} + \frac{1}{CE} = \frac{1}{CD} + \frac{1}{CM} = \frac{1}{CK} \quad (1).$$

Vì $AD, AE$ lần lượt là các đường phân giác trong và đường phân giác ngoài của $\triangle ABC$ nên ta có:
$$\frac{AB}{AC} = \frac{DB}{DC} = \frac{EB}{EC} \Rightarrow \frac{CD}{CE} = \frac{DB}{EB} \quad (2).$$

Vì $CI$ là đường phân giác của $\triangle CMD$ nên:
$$\frac{CD}{CE} = \frac{CD}{CM} = \frac{DI}{MI} \quad (3).$$

Từ $(2)$ và $(3)$ suy ra $\dfrac{DB}{EB} = \dfrac{DI}{MI} \Rightarrow BI \parallel EM$ (theo định lí Thales đảo).

Kéo dài $BI$ cắt $AC$ tại $P$, vì $BP \parallel EM$ nên theo định lí Thales ta có:
$$\frac{CB}{CE} = \frac{CP}{CM} \Rightarrow CB = CP$$
$\Rightarrow \triangle CBP$ cân tại $C$ nên đường phân giác $CI$ cũng chính là đường trung tuyến $\Rightarrow IB = IP$. Xét $\triangle CBP$ có $IB = IP; IK \parallel BC$ nên $IK$ là đường trung bình của tam giác đó $\Rightarrow IK = \dfrac{BC}{2}$, mà $IK = CK$ nên $CK = \dfrac{BC}{2}$ $(4)$.

Từ $(1)$ và $(4)$ suy ra: $\dfrac{1}{CD} + \dfrac{1}{CE} = \dfrac{2}{CB}$.

---

**Bài toán 6.** *Cho $\triangle ABC$ có $\widehat{A} = 2\widehat{B} = 4\widehat{C}$. Chứng minh rằng $\dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{AC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6: Tam giác ABC có góc A = 2B = 4C">
</figure>

Qua $A$ kẻ đường thẳng song song với $BC$ cắt tia phân giác của góc $ABC$ tại $M$. Gọi $N = AB \cap CM$, theo bài toán 1 ta có:
$$\frac{1}{AB} = \frac{1}{BC} + \frac{1}{BN} \quad (1).$$

Vì $\widehat{AMB} = \widehat{ABM} = \widehat{ACB}$ nên tứ giác $AMCB$ nội tiếp đường tròn. Suy ra:
$$\widehat{ACM} = \widehat{ABM} = \widehat{ACB} \Rightarrow \widehat{NMA} = \widehat{NCB} = 2\widehat{ACB}$$
$$\Rightarrow \widehat{NMB} = \widehat{NMA} + \widehat{AMB} = 3\widehat{ACB} \quad (2).$$

Xét $\triangle NMB$ có:
$$\widehat{MNB} = 180^\circ - (\widehat{NMB} + \widehat{MBN}) = 180^\circ - 4\widehat{ACB} \quad (3).$$

Trong $\triangle ABC$ có $\widehat{ABC} + \widehat{ACB} + \widehat{BAC} = 180^\circ$ và $\widehat{A} = 2\widehat{B} = 4\widehat{C}$ nên:
$$7\widehat{ACB} = 180^\circ \Rightarrow 180^\circ - 4\widehat{ACB} = 3\widehat{ACB} \quad (4).$$

Từ $(4)$ và $(3)$ suy ra: $\widehat{MNB} = 3\widehat{ACB}$ $(5)$.

Từ $(2)$ và $(5)$ suy ra: $\widehat{MNB} = \widehat{NMB} \Rightarrow \triangle BMN$ cân tại $B \Rightarrow BM = BN$ $(6)$.

Xét hình thang $ABCM$ có $\widehat{ABC} = \widehat{MCB} = 2\widehat{ACB}$ nên $ABCM$ là hình thang cân $\Rightarrow MB = AC$. Kết hợp với $(6)$ suy ra $NB = AC$. Kết hợp $(1)$ với $NB = AC$ ta được: $\dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{AC}$.

---

**Bài toán 7.** *Cho tam giác $ABC$. Hai đường thẳng $m \parallel n$ thay đổi tương ứng đi qua $B, C$ mà $m, n$ chỉ có một điểm chung với tam giác $ABC$. Gọi $M = m \cap AC$, $N = n \cap AB$. Tìm giá trị lớn nhất của tổng $\dfrac{1}{MB} + \dfrac{1}{NC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7: Hai đường thẳng song song m, n qua B, C">
</figure>

Trên tia $BC$ lấy điểm $D$ sao cho $BD = CN$. Gọi $E$ là giao điểm của $MD$ với tia phân giác của $\widehat{MBC}$, kẻ $EF$ song song với $BC$ ($F \in BM$), khi đó theo bài toán 1 ta có:
$$\frac{1}{MB} + \frac{1}{NC} = \frac{1}{MB} + \frac{1}{BD} = \frac{1}{BF} \quad (1).$$

Theo tính chất của đường phân giác trong $\triangle BDM$ ta có:
$$\frac{CN}{BM} = \frac{BD}{BM} = \frac{ED}{EM} \quad (2).$$

Vì $BM \parallel CN$ nên theo hệ quả của định lí Thales ta có:
$$\frac{CN}{BM} = \frac{CA}{MA} \quad (3).$$

Từ $(2)$ và $(3)$ suy ra: $\dfrac{ED}{EM} = \dfrac{CA}{MA} \Rightarrow AE \parallel CD$ (theo định lí Thales đảo), mà $EF \parallel BC$ nên ba điểm $A, E, F$ thẳng hàng.

Kẻ $FH \perp BC$ ($H \in BC$), ta có: $BF \ge FH$ $(4)$.

Vì $AF \parallel BC$ nên $FH$ chính là khoảng cách giữa hai đường thẳng song song cố định $AF$ và $BC$, do vậy độ dài $FH$ không đổi. Từ $(1)$ và $(4)$ suy ra:
$$\frac{1}{MB} + \frac{1}{NC} \le \frac{1}{FH} \quad (\text{không đổi}).$$

Dấu đẳng thức xảy ra $\Leftrightarrow H \equiv B \Leftrightarrow m \perp BC$.

Vậy $\max\left(\dfrac{1}{MB} + \dfrac{1}{NC}\right) = \dfrac{1}{FH} \Leftrightarrow m \perp BC$.

---

**Bài toán 8.** *Cho góc $\widehat{xOy}$ ($\widehat{xOy} \ne 180^\circ$), $M$ là một điểm cố định nằm trong góc đó, $d$ là đường thẳng đi qua $M$ và cắt các cạnh $Ox, Oy$ lần lượt tại $A$ và $B$. Tìm giá trị lớn nhất của tổng*
$$\frac{1}{MA} + \frac{1}{MB}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8: Đường thẳng d qua điểm M cố định trong góc xOy">
</figure>

Trên tia $MO$ lấy điểm $C$ sao cho $MC = MB$, gọi $D$ là giao điểm của $AC$ với đường phân giác của góc $OMA$.

Kẻ $DE \parallel OM$, $MK \parallel Oy$ ($K \in Ox, E \in AB$), theo tính chất đường phân giác trong $\triangle MCA$ ta có:
$$\frac{MB}{MA} = \frac{MC}{MA} = \frac{CD}{AD} \quad (1).$$

Vì $MK \parallel Oy$ suy ra: $\dfrac{MB}{MA} = \dfrac{OK}{KA}$ $(2)$.

Từ $(1)$ và $(2)$ có: $\dfrac{OK}{KA} = \dfrac{CD}{AD} \Rightarrow KD \parallel OC$ (định lí Thales đảo), nên ba điểm $K, D, E$ thẳng hàng.

Kẻ $MH \perp KE$ ($H \in KE$), ta có: $ME \ge MH$ $(3)$.

Vì $M$ cố định nên các đường thẳng $MK$ và $OM$ cố định $\Rightarrow$ đường thẳng $KE$ cố định $\Rightarrow MH$ không đổi ($MH$ là khoảng cách giữa hai đường thẳng song song cố định $OM$ và $KE$).

Mặt khác, theo bài toán 1 ta có:
$$\frac{1}{MB} + \frac{1}{MA} = \frac{1}{MC} + \frac{1}{MA} = \frac{1}{ME} \quad (4).$$

Từ $(3)$ và $(4)$ suy ra: $\dfrac{1}{MB} + \dfrac{1}{MA} \le \dfrac{1}{MH}$. Dấu đẳng thức xảy ra $\Leftrightarrow E \equiv H \Rightarrow d \perp OM$.

Vậy $\max\left(\dfrac{1}{MB} + \dfrac{1}{MA}\right) = \dfrac{1}{MH} \Leftrightarrow d \perp OM$.

---

**Bài toán 9.** *Từ điểm $A$ nằm ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB$ và $AC$ đến đường tròn ($B, C$ là các tiếp điểm). Tia $AO$ cắt đường tròn $(O)$ tại $M$ và $N$ ($M$ nằm giữa $A$ và $N$). Vẽ đường kính $CE$. $AE$ cắt đường tròn $(O)$ tại $D$, $DB$ cắt $AO$ tại $I$. Chứng minh rằng $\dfrac{1}{AI} = \dfrac{1}{AM} + \dfrac{1}{AN}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/art01-fig9.svg' | relative_url }}" alt="Hình vẽ Bài toán 9: Tiếp tuyến AB, AC đến đường tròn (O)">
</figure>

Trên đoạn $AB$ lấy điểm $K$ sao cho $AK = AM$. Gọi $P$ là giao điểm của $KN$ với tia phân giác của $\widehat{BAN}$. Ta có: $\widehat{EBC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow BE \perp BC$, mà $OA \perp BC \Rightarrow OA \parallel BE \Rightarrow \widehat{BED} = \widehat{IAD}$. Ta lại có:
$$\widehat{BED} = \widehat{ABD} \left(= \frac{1}{2}\text{sđ}\;\overset{\frown}{BD}\right)$$
nên $\widehat{ABD} = \widehat{IAD}$. Từ đó suy ra $\triangle IAD \sim \triangle IBA$ (g.g) $\Rightarrow \dfrac{IA}{IB} = \dfrac{ID}{IA} \Rightarrow IA^2 = IB \cdot ID$ $(1)$.

Ta dễ chứng minh được $IM \cdot IN = ID \cdot IB$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$IA^2 = IM \cdot IN \Rightarrow \frac{IA}{IN} = \frac{IM}{IA} = \frac{IA + IM}{IN + IA} = \frac{AM}{AN} = \frac{AK}{AN} \quad (3).$$

Vì $AP$ là đường phân giác của $\triangle AKN$ nên $\dfrac{AK}{AN} = \dfrac{KP}{PN}$ $(4)$. Từ $(3)$ và $(4)$ suy ra:
$$\frac{IA}{IN} = \frac{KP}{PN} \Rightarrow PI \parallel AK \quad (\text{theo định lí Thales đảo})$$
nên theo bài toán 1 ta có:
$$\frac{1}{AI} = \frac{1}{AK} + \frac{1}{AN} = \frac{1}{AM} + \frac{1}{AN}.$$

### Bài tập

1. Cho hình bình hành $ABCD$, một đường thẳng đi qua $A$ cắt $BD, CB, CD$ lần lượt ở $E, K, G$. Chứng minh rằng $\dfrac{1}{AE} = \dfrac{1}{AK} + \dfrac{1}{AG}$.
2. Cho tam giác đều $ABC$. Trên tia $BA$ lấy điểm $E$ ($A$ nằm giữa $B$ và $E$). Gọi $D$ là điểm đối xứng với $E$ qua $BC$, $CD$ cắt $AB$ tại $F$. Chứng minh rằng $\dfrac{1}{BC} = \dfrac{1}{BD} + \dfrac{1}{BF}$.
3. Cho tam giác $ABC$ có phân giác $AD$, $O$ là điểm bất kỳ trên $AD$ ($O$ khác $A$ và $D$). Tia $BO$ cắt cạnh $AC$ tại $E$, tia $CO$ cắt cạnh $AB$ tại $F$. Chứng minh rằng tam giác $ABC$ cân tại $A$ nếu
$$\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}.$$
4. Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$, $D$ là điểm bất kì nằm trên cung nhỏ $BC$, $DA$ cắt $BC$ tại $E$. Gọi $H, I, K$ lần lượt là hình chiếu của $D$ trên các đường thẳng $BC, AB, AC$. Chứng minh rằng:
   a) $\dfrac{1}{DE} = \dfrac{1}{DB} + \dfrac{1}{DC}$;
   b) $\dfrac{1}{DH} = \dfrac{1}{DI} + \dfrac{1}{DK}$.
