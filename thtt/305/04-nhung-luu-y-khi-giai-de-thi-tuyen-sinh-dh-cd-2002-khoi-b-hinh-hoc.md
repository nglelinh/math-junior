---
layout: thtt_article
title: "Những lưu ý khi giải đề thi tuyển sinh đại học, cao đẳng năm 2002 — Khối B – phần Hình học"
slug: "04-nhung-luu-y-khi-giai-de-thi-tuyen-sinh-dh-cd-2002-khoi-b-hinh-hoc"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Thanh Hải"
issue: 305
month: "11"
year: 2002
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/305/04-nhung-luu-y-khi-giai-de-thi-tuyen-sinh-dh-cd-2002-khoi-b-hinh-hoc/
---

## Câu IV. 1 — Hình học giải tích phẳng

*Đề bài:* Trong mặt phẳng tọa độ Đề-các vuông góc $Oxy$, cho hình chữ nhật $ABCD$ có tâm $I\left(\dfrac{1}{2}, 0\right)$, cạnh $AB$ nằm trên đường thẳng $x - 2y + 2 = 0$ và thỏa mãn $AB = 2AD$. Hãy tìm tọa độ bốn đỉnh $A, B, C, D$, biết hoành độ của $A$ âm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-02-hinh-chu-nhat-abcd.svg' | relative_url }}" alt="Hình 1 — Hình chữ nhật ABCD tâm I và đoạn vuông góc IH">
  <figcaption>Hình 1</figcaption>
</figure>

### Hướng dẫn giải

**Cách 1 (Dùng khoảng cách và tam giác vuông, Hình 1).** Hạ $IH \perp AB$. Ta có $AD = 2IH$, suy ra $AH = 2IH = 2\,d(I, AB) = \sqrt{5}$. Trong tam giác vuông $AIH$:
$$AI^2 = AH^2 + IH^2 = \frac{25}{4}.$$

Gọi $A(x_1, y_1)$ với $x_1 < 0$. Do $A \in AB$ nên $y_1 = \dfrac{x_1 + 2}{2}$, từ đó:
$$IA^2 = \left(x_1 - \frac{1}{2}\right)^2 + \left(\frac{x_1 + 2}{2}\right)^2 = \frac{25}{4} \Rightarrow x_1 = -2 \Rightarrow A(-2, 0).$$

Tương tự tìm được $B(2, 2)$. Vì $I$ là trung điểm hai đường chéo $AC, BD$, ta suy ra $C(3, 0)$ và $D(-1, -2)$.

**Cách 2 (Tham số hóa tọa độ đỉnh).** Từ phương trình đường thẳng $AB$, đặt $A\left(a, \dfrac{a}{2} + 1\right)$ và $B\left(b, \dfrac{b}{2} + 1\right)$ với $a < 0, a \ne b$. Đối xứng qua tâm $I$ cho $C\left(1 - a, -\dfrac{a}{2} - 1\right)$ và $D\left(1 - b, -\dfrac{b}{2} - 1\right)$. Điều kiện hình chữ nhật:
$$\begin{cases} AC = BD \\ AB = 2AD \end{cases} \Rightarrow \begin{cases} a = -b \\ a^2 = 4 \end{cases} \iff \begin{cases} a = -2 \\ b = 2, \end{cases}$$
dẫn về cùng bộ tọa độ bốn đỉnh như Cách 1.

## Câu IV. 2 — Hình học không gian

*Đề bài:* Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$.
- a) Tính theo $a$ khoảng cách giữa hai đường thẳng chéo nhau $A_1B$ và $B_1D$.
- b) Gọi $M, N, P$ lần lượt là trung điểm các cạnh $BB_1, CD, A_1D_1$. Tính góc giữa hai đường thẳng $MP$ và $C_1N$ *(thí sinh thi Cao đẳng không phải làm câu b)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-03-hinh-lap-phuong.svg' | relative_url }}" alt="Hình 2 — Hình lập phương ABCD.A1B1C1D1 gắn hệ trục tọa độ Oxyz">
  <figcaption>Hình 2</figcaption>
</figure>

### Hướng dẫn giải

**Cách 1 (Phương pháp tọa độ, Hình 2).**

a) Gắn hệ trục Đề-các vuông góc $Oxyz$ với gốc $O \equiv B_1(0, 0, 0)$ sao cho $A_1(a, 0, 0)$, $C_1(0, a, 0)$, $B(0, 0, a)$ và $D(a, a, a)$.
- Đường thẳng $A_1B$ đi qua $A_1(a, 0, 0)$ có vectơ chỉ phương $\overrightarrow{A_1B} = (-a, 0, a)$.
- Đường thẳng $B_1D$ đi qua $B_1(0, 0, 0)$ có vectơ chỉ phương $\overrightarrow{B_1D} = (a, a, a)$.

Tính tích có hướng:
$$\vec{u} = \left[\overrightarrow{A_1B}, \overrightarrow{B_1D}\right] = \left(\begin{vmatrix} 0 & a \\ a & a \end{vmatrix},\; \begin{vmatrix} a & -a \\ a & a \end{vmatrix},\; \begin{vmatrix} -a & 0 \\ a & a \end{vmatrix}\right) = (-a^2, 2a^2, -a^2).$$
Kết hợp với $\overrightarrow{A_1B_1} = (-a, 0, 0)$, ta có $\vec{u} \cdot \overrightarrow{A_1B_1} = a^3$ và $|\vec{u}| = \sqrt{a^4 + 4a^4 + a^4} = a^2\sqrt{6}$. Do đó:
$$d(A_1B, B_1D) = \frac{|\vec{u} \cdot \overrightarrow{A_1B_1}|}{|\vec{u}|} = \frac{a\sqrt{6}}{6}.$$

b) Với $D_1(a, a, 0)$ và $C(0, a, a)$, tọa độ các trung điểm là $M\left(0, 0, \dfrac{a}{2}\right)$, $N\left(\dfrac{a}{2}, a, a\right)$, $P\left(a, \dfrac{a}{2}, 0\right)$. Khi đó:
$$\overrightarrow{MP} = \left(a, \frac{a}{2}, -\frac{a}{2}\right), \quad \overrightarrow{C_1N} = \left(\frac{a}{2}, 0, a\right) \Rightarrow \overrightarrow{MP} \cdot \overrightarrow{C_1N} = 0.$$
Vậy góc giữa $MP$ và $C_1N$ bằng $90^\circ$.

*Lưu ý về phương pháp tọa độ:* Tuy gọn nhưng không phải mọi bài toán không gian đều thuận lợi khi dùng tọa độ. Phương pháp này đặc biệt hiệu quả khi hình có góc tam diện vuông, hình hộp chữ nhật, hình lập phương hoặc hình chóp tứ giác đều, cho phép đặt gốc và các trục trùng với đỉnh và cạnh của hình.

**Cách 2 (Phương pháp tổng hợp).**

a) Gọi $E$ là trung điểm $BC$, khi đó $A_1B \parallel \mathrm{mp}(B_1PDE)$, suy ra $d(A_1B, B_1D) = d\big(B, \mathrm{mp}(B_1PDE)\big) = d$. Ta có:
$$V(BB_1PDE) = \frac{1}{3} d \cdot S(B_1PDE) \qquad (1).$$
Do $B_1E = ED = DP = PB_1 = \dfrac{a\sqrt{5}}{2}$ nên tứ giác $B_1PDE$ là hình thoi với hai đường chéo $B_1D = a\sqrt{3}$ và $PE = A_1B = a\sqrt{2}$, suy ra $S(B_1PDE) = \dfrac{1}{2} B_1D \cdot PE = \dfrac{a^2\sqrt{6}}{2}$. Từ $(1)$:
$$V(BB_1PDE) = \frac{1}{6} d \cdot a^2\sqrt{6} = 2V(B_1BED) = \frac{2}{3} BB_1 \cdot S(BED) = \frac{a^3}{6} \Rightarrow d = \frac{a\sqrt{6}}{6}.$$

b) Lấy trung điểm $Q$ của $CC_1$, ta có $A_1M \parallel D_1Q$. Hai tam giác bằng nhau $\triangle CNC_1 = \triangle C_1QD_1$ cho $\widehat{CC_1N} = \widehat{C_1D_1Q} \Rightarrow C_1N \perp D_1Q \;(2)$. Mặt khác $A_1D_1 \perp \mathrm{mp}(CDD_1C_1) \Rightarrow A_1D_1 \perp C_1N \;(3)$. Từ $(2)$ và $(3)$ suy ra $C_1N \perp \mathrm{mp}(A_1MQD_1)$, do đó $C_1N \perp MP$, tức góc giữa hai đường thẳng bằng $90^\circ$.

*Lưu ý tính khoảng cách hai đường chéo nhau $\Delta_1, \Delta_2$:*
1. Tìm mặt phẳng $(\alpha)$ chứa $\Delta_2$ và song song với $\Delta_1$; khi đó $d(\Delta_1, \Delta_2) = d\big(M, (\alpha)\big)$ với $M \in \Delta_1$.
2. Hoặc dựng trực tiếp đoạn vuông góc chung $IJ$ của $\Delta_1$ và $\Delta_2$, khi đó $d(\Delta_1, \Delta_2) = IJ$.

## Bài luyện tập mẫu

*Đề bài:* Cho hình chóp $SABC$ có đáy $ABC$ vuông tại $C$, $BC = a$, cạnh bên $SA = h$ vuông góc với đáy, $D$ là trung điểm $AB$. Dựng đoạn vuông góc chung của $AC$ và $SD$, từ đó tính khoảng cách giữa chúng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-04-hinh-chop-sabc.svg' | relative_url }}" alt="Hình 3 — Hình chóp SABC và đoạn vuông góc chung IJ của AC và SD">
  <figcaption>Hình 3</figcaption>
</figure>

**Hướng dẫn giải** *(Hình 3)*: Qua $D$ kẻ $\Delta_1 \parallel AC$, qua $A$ kẻ $\Delta_2 \parallel BC$, gọi $E = \Delta_1 \cap \Delta_2$. Trong mặt phẳng $(SAE)$, dựng $AF \perp SE \;(1)$. Do $ED \perp EA$ và $ED \perp SA$ nên $ED \perp \mathrm{mp}(SAE)$, suy ra $ED \perp AF \;(2)$.

Từ $(1)$ và $(2)$ suy ra $AF \perp \mathrm{mp}(SED)$, nên $AF \perp SD$. Trong $\mathrm{mp}(SED)$ kẻ $FI \parallel ED \;(I \in SD)$, rồi trong $\mathrm{mp}(FAC)$ kẻ $IJ \parallel FA \;(J \in AC)$. Khi đó $IJ$ chính là đoạn vuông góc chung của $AC$ và $SD$. Trong tam giác vuông $SAE$:
$$AF = \frac{SA \cdot AE}{SE} = \frac{ah}{\sqrt{4h^2 + a^2}} \Rightarrow d(SD, AC) = IJ = AF = \frac{ah}{\sqrt{4h^2 + a^2}}.$$

## Các bài luyện tập

**BT1.** Trong mặt phẳng tọa độ $Oxy$, cho bốn điểm $A(2, 1)$, $B(0, 1)$, $C(3, 5)$, $D(-3, -1)$. Tìm tọa độ các đỉnh của hình vuông có hai cạnh song song lần lượt đi qua $A, C$ và hai cạnh song song còn lại lần lượt đi qua $B, D$, biết mọi đỉnh hình vuông đều có tọa độ dương.

**BT2.** Cho hình chóp $SABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp \mathrm{mp}(ABCD)$ và $SA = 2a$. Tính theo $a$ khoảng cách giữa hai đường thẳng chéo nhau $BD$ và $SC$.
