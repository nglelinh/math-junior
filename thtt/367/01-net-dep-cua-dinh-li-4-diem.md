---
layout: thtt_article
title: "Nét đẹp của định lí 4 điểm"
slug: "01-net-dep-cua-dinh-li-4-diem"
section: "Dành cho Trung học cơ sở"
author: "Ngô Đức Minh (GV THCS Ngô Gia Tự, Hồng Bàng, Hải Phòng)"
issue: 367
month: "01"
year: 2008
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/367/01-net-dep-cua-dinh-li-4-diem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong quá trình mở rộng định lí Pythagore, ta thu được **định lí 4 điểm**:

> Với 4 điểm $A, B, C, D$, ta luôn có $AC \perp BD$ khi và chỉ khi
> $$AB^2 + CD^2 = AD^2 + BC^2.$$

Từ đó rút ra hai ứng dụng quen thuộc về mối liên hệ giữa cạnh và đường chéo của một tứ giác:

1. Nếu tổng bình phương hai cặp cạnh đối diện của tứ giác bằng nhau thì hai đường chéo vuông góc với nhau và ngược lại.
2. Nếu tổng bình phương hai cạnh đối diện bằng tổng bình phương hai đường chéo thì hai cạnh đối diện còn lại vuông góc với nhau.

Nét đẹp của định lí 4 điểm là các tứ giác xét trong hai ứng dụng không nhất thiết phải lồi mà có thể là tứ giác lõm, đơn hay không đơn (chứng minh chi tiết có thể xem bài của tác giả Võ Kim Huệ trên THTT số 237, tháng 3/1997). Dưới đây là các ứng dụng của định lí này vào bài toán chứng minh hai đường thẳng vuông góc.

### Bài toán 1

*Cho hình chữ nhật $ABCD$. Trên tia đối của tia $DA$ và tia đối của tia $CB$ lần lượt lấy hai điểm $F$ và $E$ sao cho $DF = CE = CD$. Trên tia đối của tia $CD$ lấy điểm $H$ sao cho $CH = CB$. Chứng minh rằng $AE \perp FH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-01-hinh1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Đặt $AB = x$, $BC = y$. Theo đề bài ta có $DF = CE = CD = EF = x$ và $CH = BC = y$.

Áp dụng định lí Pythagore, ta tính được:

$$AH^2 + EF^2 = \left[(x + y)^2 + y^2\right] + x^2 = 2x^2 + 2xy + 2y^2, \tag{1}$$

$$AF^2 + HE^2 = (x + y)^2 + (x^2 + y^2) = 2x^2 + 2xy + 2y^2. \tag{2}$$

Từ (1) và (2) suy ra $AH^2 + EF^2 = AF^2 + HE^2$. Theo ứng dụng 1 của định lí 4 điểm, ta có $AE \perp FH$. $\square$

### Bài toán 2

*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ đồng thời ngoại tiếp đường tròn $(O')$ với các tiếp điểm $M, N, P, Q$ lần lượt trên các cạnh $DA, AB, BC, CD$. Chứng minh rằng $MP \perp NQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-01-hinh2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $H = O'A \cap MN$ và $E = O'C \cap PQ$.

Vì tứ giác $ABCD$ nội tiếp $(O)$ nên $\widehat{A} + \widehat{C} = 180^\circ$. Lại có $ABCD$ ngoại tiếp $(O')$ nên:

$$\widehat{O'AM} + \widehat{O'CQ} = \frac{1}{2}\widehat{A} + \frac{1}{2}\widehat{C} = 90^\circ \Rightarrow \widehat{O'AM} = \widehat{CO'Q}$$

(cùng phụ với $\widehat{O'CQ}$). Do đó $\triangle O'MA \sim \triangle CQO'$, suy ra $\dfrac{O'M}{CQ} = \dfrac{MA}{QO'}$.

Đặt $MA = AN = x$, $BN = BP = y$, $CP = CQ = z$, $DQ = DM = t$ và $O'M = O'Q = r$. Khi đó:

$$\frac{r}{z} = \frac{x}{r} \Leftrightarrow r^2 = xz.$$

Tương tự $r^2 = yt$, suy ra $r^2 = xz = yt$.

Vì $AM, AN$ là hai tiếp tuyến của $(O')$ nên $O'A \perp MN$ và $HM = HN$. Trong tam giác $O'MA$ vuông tại $M$:

$$\frac{1}{MH^2} = \frac{1}{MA^2} + \frac{1}{O'M^2} \Rightarrow \frac{4}{MN^2} = \frac{1}{x^2} + \frac{1}{r^2} \Rightarrow MN^2 = \frac{4x^2 r^2}{x^2 + r^2} = \frac{4x^2(xz)}{x^2 + xz} = \frac{4x^2 z}{x + z}.$$

Hoàn toàn tương tự:

$$PQ^2 = \frac{4xz^2}{x + z}, \qquad NP^2 = \frac{4y^2 t}{y + t}, \qquad MQ^2 = \frac{4yt^2}{y + t}.$$

Cộng theo cặp cạnh đối diện của tứ giác $MNPQ$:

$$MN^2 + PQ^2 = \frac{4x^2 z + 4xz^2}{x + z} = 4xz = 4r^2, \qquad NP^2 + MQ^2 = \frac{4y^2 t + 4yt^2}{y + t} = 4yt = 4r^2.$$

Suy ra $MN^2 + PQ^2 = NP^2 + MQ^2$. Theo định lí 4 điểm, ta có $MP \perp NQ$. $\square$

### Bài toán 3

*Giả sử $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$, $D$ là trung điểm cạnh $AB$ và $E$ là trọng tâm tam giác $ACD$. Chứng minh rằng nếu $AB = AC$ thì $OE \perp CD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-01-hinh3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $M = CE \cap AB$, $N = DE \cap AC$. Đặt $BC = a$ và $AB = AC = b$.

Áp dụng công thức độ dài đường trung tuyến trong $\triangle ACD$ và $\triangle ABC$:

$$CM^2 = \frac{CA^2 + CD^2}{2} - \frac{AD^2}{4} \Rightarrow \left(\frac{3}{2}CE\right)^2 = \frac{b^2 + \left(\dfrac{b^2 + a^2}{2} - \dfrac{b^2}{4}\right)}{2} - \frac{\left(\dfrac{b}{2}\right)^2}{4} = \frac{5b^2 + 2a^2}{8} - \frac{b^2}{16} = \frac{9b^2 + 4a^2}{16},$$

từ đó suy ra:

$$CE^2 = \frac{1}{4}b^2 + \frac{1}{9}a^2.$$

Vì $DA = DB$ nên $OD \perp AB$. Trong tam giác vuông $ODB$:

$$OD^2 = OB^2 - BD^2 = OC^2 - \left(\frac{1}{2}AB\right)^2 = OC^2 - \frac{1}{4}b^2.$$

Do đó:

$$CE^2 + OD^2 = OC^2 + \frac{1}{9}a^2. \tag{3}$$

Mặt khác, $ND$ là đường trung bình của $\triangle ABC$ nên $DN = \dfrac{1}{2}BC = \dfrac{a}{2}$, suy ra $DE = \dfrac{2}{3}DN = \dfrac{1}{3}a$, tức là $DE^2 = \dfrac{1}{9}a^2$ (4).

Từ (3) và (4) thu được $CE^2 + OD^2 = OC^2 + DE^2$. Theo định lí 4 điểm, suy ra $OE \perp CD$. $\square$

### Bài toán 4

*Cho tứ giác $ABCD$ có $\widehat{DAB} = \widehat{ABC} = \widehat{BCD} > 90^\circ$. Chứng minh rằng đường thẳng Euler của tam giác $ABC$ đi qua $D$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-01-hinh4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Gọi $M = DA \cap CB$ và $N = AB \cap DC$; các đường cao $MM_1, NN_1$ của hai tam giác $AMB$ và $BNC$ cắt nhau tại $O$. Vì $\widehat{DAB} = \widehat{ABC} = \widehat{BCD}$ nên $\triangle AMB$ và $\triangle BNC$ đều là các tam giác cân (tại $M$ và tại $N$), suy ra $MM_1, NN_1$ là hai đường trung trực của $AB$ và $BC$. Vậy $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$.

Gọi $H$ là trực tâm $\triangle ABC$. Do $\widehat{ABC} > 90^\circ$ nên $H$ nằm ngoài $\triangle ABC$, với $HA \perp BC$ tại $B_1$ và $HC \perp AB$ tại $C_1$. Khi đó các tứ giác $AM_1B_1M$, $AB_1C_1C$, $CN_1C_1N$ và $MACN$ đều nội tiếp.

Gọi $I, J$ lần lượt là trung điểm của $MA$ và $CN$, thế thì $I, J$ lần lượt là tâm đường tròn ngoại tiếp các tứ giác $AM_1B_1M$ và $CN_1C_1N$. Ta có:

$$HB_1 \cdot HA = HI^2 - IA^2, \qquad HC_1 \cdot HC = HJ^2 - JC^2.$$

Vì $AB_1C_1C$ nội tiếp nên $HB_1 \cdot HA = HC_1 \cdot HC$, dẫn đến:

$$HI^2 - IA^2 = HJ^2 - JC^2 \Rightarrow HI^2 - HJ^2 = IA^2 - JC^2. \tag{5}$$

Tương tự đối với điểm $O$:

$$OI^2 - OJ^2 = IA^2 - JC^2. \tag{6}$$

Từ (5) và (6) có $HI^2 + OJ^2 = OI^2 + HJ^2$, suy ra $OH \perp IJ$ theo định lí 4 điểm (7).

Mặt khác, vì $MACN$ nội tiếp nên:

$$DA \cdot DM = DC \cdot DN \Rightarrow (DI - IA)(DI + IA) = (DJ - JC)(DJ + JC) \Rightarrow DI^2 - DJ^2 = IA^2 - JC^2. \tag{8}$$

Từ (5) và (8) suy ra $HI^2 + DJ^2 = DI^2 + HJ^2$, nên $DH \perp IJ$ (9).

Từ (7) và (9) suy ra $H, O, D$ thẳng hàng. Vì đường thẳng Euler của $\triangle ABC$ đi qua $H$ và $O$, nên đường thẳng Euler của $\triangle ABC$ đi qua $D$. $\square$

### Bài tập tự luyện

1. Cho tứ giác $ABCD$ nội tiếp đường tròn có hai đường chéo cắt nhau tại $I$. Hạ $IP \perp AD$ và $IQ \perp BC$. Gọi $M, N$ lần lượt là trung điểm của $AB, CD$. Chứng minh rằng $PQ \perp MN$.
2. Cho tứ giác $ABCD$ có hai đường chéo cắt nhau tại $O$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $CD$; $H, K$ lần lượt là trực tâm của các tam giác $OAD, OBC$. Chứng minh rằng $HK \perp MN$.
3. Trên cung nhỏ $AB$ của đường tròn ngoại tiếp hình chữ nhật $ABCD$ lấy điểm $M$ khác $A, B$. Gọi $P, Q, R, S$ lần lượt là hình chiếu của $M$ trên các đường thẳng $AD, AB, BC, CD$. Chứng minh rằng $PQ \perp RS$ và giao điểm của chúng nằm trên một trong hai đường chéo của hình chữ nhật.
