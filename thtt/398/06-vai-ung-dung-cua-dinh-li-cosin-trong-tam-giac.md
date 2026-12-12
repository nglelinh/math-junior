---
layout: thtt_article
title: "Vài ứng dụng của định lí côsin trong tam giác"
slug: "06-vai-ung-dung-cua-dinh-li-cosin-trong-tam-giac"
section: "Phương pháp giải toán"
author: "Hoàng Ngọc Cảnh (GV THPT chuyên Hà Tĩnh)"
issue: 398
month: "08"
year: 2010
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/398/06-vai-ung-dung-cua-dinh-li-cosin-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/photos/header-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trong Hình học lớp 10, định lí côsin trong tam giác có nhiều ứng dụng bất ngờ cho các bài toán đại số, bất đẳng thức và hình học phẳng. Dưới đây là một số thí dụ tiêu biểu.

### Thí dụ 1
*Cho các số thực dương $x, y, z$ thỏa mãn hệ phương trình*

$$\begin{cases} x^2 + xy + \dfrac{y^2}{3} = 25 \\ \dfrac{y^2}{3} + z^2 = 9 \\ z^2 + xz + x^2 = 16. \end{cases}$$

*Tính giá trị của biểu thức $P = xy + 2yz + 3xz$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Lấy các điểm $O, A, B, C$ trong mặt phẳng sao cho $\widehat{AOB} = 150^\circ,\; \widehat{AOC} = 120^\circ,\; \widehat{BOC} = 90^\circ$ và đặt $OA = x,\; OB = \dfrac{y}{\sqrt{3}},\; OC = z$ (Hình 1).

Áp dụng định lí côsin vào các tam giác $AOB, BOC, AOC$ ta có

$$AB^2 = x^2 + xy + \frac{y^2}{3} = 25,\qquad BC^2 = \frac{y^2}{3} + z^2 = 9,\qquad AC^2 = x^2 + xz + z^2 = 16.$$

Suy ra $AB = 5, BC = 3, AC = 4$, nên tam giác $ABC$ vuông tại $C$ và $S_{ABC} = 6$. Mặt khác

$$S_{ABC} = S_{AOB} + S_{BOC} + S_{COA} = \frac{1}{4\sqrt{3}}xy + \frac{1}{2\sqrt{3}}yz + \frac{3}{4\sqrt{3}}xz.$$

Từ đó $P = xy + 2yz + 3zx = 24\sqrt{3}$. $\square$

### Thí dụ 2
*Cho $a, b, c$ là các số thực dương thỏa mãn $\sqrt{a^2 - \sqrt{2}ab + b^2} + \sqrt{b^2 - \sqrt{2}bc + c^2} = \sqrt{a^2 + c^2}$. Tìm giá trị nhỏ nhất của $\dfrac{a + c}{b}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Lấy bốn điểm $S, A, B, C$ sao cho $SA = a, SB = b, SC = c$ và $\widehat{ASB} = \widehat{BSC} = 45^\circ$ (tia $SB$ nằm giữa hai tia $SA, SC$, Hình 2). Theo định lí côsin:

$$AB = \sqrt{a^2 - \sqrt{2}ab + b^2},\qquad AC = \sqrt{a^2 + c^2},\qquad BC = \sqrt{b^2 - \sqrt{2}bc + c^2}.$$

Ta có $AB + BC \ge AC$, dấu bằng xảy ra khi $A, B, C$ thẳng hàng (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/06-hinh-3.svg' | relative_url }}" alt="Hình 3 — Trường hợp đẳng thức A, B, C thẳng hàng">
  <figcaption>Hình 3</figcaption>
</figure>

Dựng hình vuông $SHBK$ cạnh $m$. Theo định lí Thales:

$$\frac{m}{SA} + \frac{m}{SC} = \frac{BC}{AC} + \frac{AB}{AC} = 1 \implies \frac{1}{SA} + \frac{1}{SC} = \frac{1}{m}.$$

Mà $m = \dfrac{b}{\sqrt{2}}$ nên $\dfrac{1}{a} + \dfrac{1}{c} = \dfrac{\sqrt{2}}{b} \Rightarrow \dfrac{\sqrt{2}}{b} \ge \dfrac{4}{a+c} \Leftrightarrow \dfrac{a+c}{b} \ge 2\sqrt{2}$. Đẳng thức xảy ra khi $a = c = b\sqrt{2}$. Vậy $\min\dfrac{a+c}{b} = 2\sqrt{2}$. $\square$

### Thí dụ 3
*Cho tam giác đều $ABC$ nội tiếp đường tròn tâm $O$, bán kính $R$. $M$ là điểm bất kì trên đường tròn. Chứng minh hệ thức $MA^4 + MB^4 + MC^4 = 18R^4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/06-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Gọi cạnh của tam giác đều $ABC$ là $a = R\sqrt{3}$ (Hình 4). Không mất tính tổng quát giả sử $M$ thuộc cung nhỏ $BC$. Trên đoạn $MA$ lấy $N$ sao cho $MN = MB$; dễ chứng minh $NA = MC$, $\triangle BMN$ đều và $\widehat{ANB} = 120^\circ$. Suy ra

$$MA = MB + MC \implies MA^2 = MB^2 + MC^2 + 2MB\cdot MC. \tag{2}$$

Áp dụng định lí côsin cho $\triangle ABN$: $NA^2 + NB^2 + NA\cdot NB = AB^2 \Leftrightarrow MC^2 + MB^2 + MC\cdot MB = AB^2$ (3).

Bình phương hai vế của (2): $MA^4 = MB^4 + MC^4 + 6MB^2\cdot MC^2 + 4MB^3\cdot MC + 4MC^3\cdot MB$ (4).

Bình phương hai vế của (3) rồi nhân với 2: $2(MB^4 + MC^4 + 3MB^2\cdot MC^2 + 2MB^3\cdot MC + 2MC^3\cdot MB) = 2a^4 = 18R^4$ (5).

Từ (4) và (5) suy ra $MA^4 + MB^4 + MC^4 = 18R^4$ (đpcm). $\square$

### Thí dụ 4
*Cho hình lục giác $ABCDEF$ nội tiếp đường tròn tâm $O$, bán kính $R$. Biết $AB = CD = EF = R$. Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BC, DE, FA$. Chứng minh rằng tam giác $MNP$ đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/06-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Đặt $\widehat{BOC} = \alpha,\; \widehat{DOE} = \beta,\; \widehat{FOA} = \gamma$ (Hình 5). Ta có $\alpha + \beta + \gamma = 180^\circ$ (vì $\widehat{AOB} = \widehat{COD} = \widehat{EOF} = 60^\circ$).

Áp dụng định lí côsin trong tam giác $MON$: $MN^2 = MO^2 + NO^2 - 2MO\cdot NO\cdot\cos\widehat{MON}$ (1).

Lại có $MO = R\cos\dfrac{\alpha}{2}$, $NO = R\cos\dfrac{\beta}{2}$, và

$$\cos\widehat{MON} = \cos\left(\frac{\alpha}{2} + \frac{\beta}{2} + 60^\circ\right) = \cos\left(150^\circ - \frac{\gamma}{2}\right) = -\cos\left(30^\circ + \frac{\gamma}{2}\right).$$

Thay vào (1) và biến đổi lượng giác thu được

$$MN^2 = R^2\left(1 + \sin\frac{\alpha}{2}\sin\frac{\beta}{2}\sin\frac{\gamma}{2} + \sqrt{3}\cos\frac{\alpha}{2}\cos\frac{\beta}{2}\cos\frac{\gamma}{2}\right). \tag{2}$$

Tương tự tính được $PM^2 = NP^2$ bằng cùng biểu thức ở vế phải của (2). Vậy $MN = NP = PM$, hay tam giác $MNP$ đều. $\square$

### Bài tập tự luyện

1. Cho tam giác $ABC$ ($BC = a, AC = b, AB = c$) thỏa mãn $\begin{cases} \cos A = \sqrt{2} - \dfrac{b}{c} \\ \cos B = \sqrt{2} - \dfrac{a}{c}. \end{cases}$ Hãy xác định dạng của tam giác $ABC$.
2. Cho tam giác $ABC$ nhọn và $M$ nằm trong tam giác sao cho $\widehat{AMC} = 90^\circ,\; \widehat{AMB} = 150^\circ,\; \widehat{BMC} = 120^\circ$. Gọi tâm đường tròn ngoại tiếp các tam giác $AMC, AMB, BMC$ lần lượt là $P, Q, R$. Chứng minh $S_{PQR} > S_{ABC}$.
3. Các đường chéo tứ giác lồi $ABCD$ cắt nhau tại $O$. Gọi $r_1, r_2, r_3, r_4$ là bán kính đường tròn nội tiếp các tam giác $AOB, BOC, COD, DOA$. Chứng minh $ABCD$ ngoại tiếp được đường tròn khi và chỉ khi $\dfrac{1}{r_1} + \dfrac{1}{r_3} = \dfrac{1}{r_2} + \dfrac{1}{r_4}$.
4. Cho tam giác $ABC$ có $BC = AC\sqrt{2}$, nội tiếp $(O)$. Các đường thẳng $l, m$ kẻ từ $C$ (khác $AB, AC$) cắt $AB$ tại $L, M$ và cắt $(O)$ tại $P, Q$. Chứng minh rằng nếu $\overrightarrow{AL} = \overrightarrow{MB}$ thì $AB = NB$ *(theo bản in gốc)*.
5. Cho đường tròn $(C)$ tâm $O$, có ba đường tròn nhỏ bằng nhau bán kính $r$ nằm trong $(C)$ và cùng tiếp xúc trong với $(C)$, tâm của chúng cách đều nhau. Lấy $M$ bất kì trên $(C)$, gọi $d_1, d_2, d_3$ là khoảng cách từ $M$ đến tâm ba đường tròn nhỏ với $d_1 = \max\{d_1, d_2, d_3\}$. Chứng minh $\sqrt{d_1^2 - r^2} = \sqrt{d_2^2 - r^2} + \sqrt{d_3^2 - r^2}$.
6. Tìm các số dương $x, y, z$ thỏa mãn hệ
$$\begin{cases} \sqrt{x^2 - xy + y^2} + \sqrt{y^2 - yz + z^2} = \sqrt{x^2 + z^2} \\ x + z = 4y \\ xyz = 4. \end{cases}$$
