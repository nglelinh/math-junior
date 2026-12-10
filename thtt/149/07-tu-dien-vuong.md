---
layout: thtt_article
title: "Tứ diện vuông"
slug: "07-tu-dien-vuong"
section: "Tìm hiểu sâu thêm"
author: "Đỗ Thanh Sơn"
issue: 149
month: "5–6"
year: 1986
magazine_pages: "13–16"
lang: vi
permalink: /thtt/149/07-tu-dien-vuong/
---

## I. Tứ diện vuông là gì?

Đó là một hình chóp tam giác có ba góc phẳng tại một đỉnh vuông. Ví dụ: Hình chóp $OABC$ có $\widehat{AOB} = \widehat{BOC} = \widehat{COA} = 1\text{v}$.

## II. Tính chất của một tứ diện vuông

Giả sử $OABC$ là một tứ diện vuông (có các góc phẳng tại $O$ vuông). Ta khảo sát xem tứ diện này có những tính chất gì đặc biệt.

**1)** Cho biết $3$ cạnh $OA = x$, $OB = y$, $OC = z$, thì thể tích $V$ của tứ diện bằng:

$$V = \frac{xyz}{6}. \tag{*}$$

**2)** Hình chiếu vuông góc của đỉnh $O$ trên mặt phẳng $(ABC)$ trùng với trực tâm tam giác $ABC$.

Thật vậy, gọi $H$ là hình chiếu của $O$ trên $(ABC)$, khi đó $OH \perp BC \in (ABC)$. Mặt khác:

$$OA \perp (OBC) \Rightarrow OA \perp BC.$$

Vậy: $BC \perp (OAH) \iff BC \perp AH$.

$H$ nằm trên đường cao của $\triangle ABC$ hạ từ $A$. Lý luận tương tự suy ra $H$ là trực tâm $\triangle ABC$.

**3)** Tam giác $ABC$ có $3$ góc nhọn.

Thật vậy, giả sử $M$ là trung điểm của $BC$. Vì $OA \perp (OBC) \Rightarrow OM$ là hình chiếu của $AM$ trên $(OBC)$, nên $AM > OM$ (1).

Mặt khác $\triangle OBC$ vuông tại $O$, nên $OM = BC/2$ (2).

Từ (1), (2) suy ra: $AM > BC/2$, $\widehat{BAC} < 90^\circ$. Tương tự cho $2$ góc còn lại.

**4)** Gọi $G$ là trọng tâm $\triangle ABC$, $I$ là tâm mặt cầu ngoại tiếp hình chóp $OABC$, thì:
- $O, G, I$ thẳng hàng.
- Khoảng cách từ $I$ đến $(ABC)$ bằng $\frac{1}{2} OH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h1.svg' | relative_url }}" alt="Hình 1: Tứ diện vuông OABC với trọng tâm G và tâm mặt cầu ngoại tiếp I thẳng hàng với O">
  <figcaption>Hình 1</figcaption>
</figure>

- Xem hình chóp đỉnh $A$, đáy là tam giác vuông $OBC$. Trung điểm $M$ của $BC$ là tâm vòng tròn ngoại tiếp $\triangle OBC$, nên $IM \perp (OBC)$.

Mặt khác $I$ thuộc mặt phẳng trung trực của $OA$, nên $IM = OA/2$ (vì $OA \perp (OBC)$, nên $IM \parallel OA$, tứ giác $OMIA$ phẳng). Gọi $G$ là giao điểm của $OI$ với $AM$. Hai tam giác $OAG$ và $IMG$ đồng dạng. Ta có:

$$\frac{GM}{GA} = \frac{GI}{GO} = \frac{IM}{OA} = \frac{1}{2}.$$

Suy ra: $G$ là trọng tâm $\triangle ABC$.

- Gọi $K$ là hình chiếu của $I$ trên $(ABC)$, $K$ là tâm vòng tròn ngoại tiếp $\triangle ABC$. Mặt khác $IK \parallel OH$, do đó $OH$ và $IK$ cùng nằm trong mặt phẳng chứa $OI$. Trọng tâm $G$ thuộc mặt phẳng này. Hai tam giác $OHG$ và $IKG$ đồng dạng, nên:

$$\frac{OH}{IK} = \frac{OG}{IG} = 2, \qquad \text{tức là: } IK = \frac{OH}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h2.svg' | relative_url }}" alt="Hình 2: Hình chiếu H của O và K của I lên mặt phẳng (ABC) thỏa mãn IK = OH/2">
  <figcaption>Hình 2</figcaption>
</figure>

**5)** Ký hiệu $\operatorname{dt} ABC$ là diện tích tam giác $ABC$. Gọi $\alpha, \beta, \gamma$ là các góc nhị diện cạnh $AB, BC$ và $CA$ của hình chóp $OABC$, $H$ là trực tâm $\triangle ABC$. Ta có:
- $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$
- $\operatorname{dt} AHB \times \operatorname{dt} ABC = (\operatorname{dt} OAB)^2$
- $(\operatorname{dt} ABC)^2 = (\operatorname{dt} OAB)^2 + (\operatorname{dt} OBC)^2 + (\operatorname{dt} OCA)^2$
- Gọi $V$ là thể tích hình chóp $OABC$, khi đó:

$$\frac{V_{OAHB}}{V} = \cos^2\alpha, \qquad \frac{V_{OBHC}}{V} = \cos^2\beta, \qquad \frac{V_{OCHA}}{V} = \cos^2\gamma.$$

*(Bạn đọc có thể tự chứng minh).*

Trên đây là một số tính chất đơn giản mà ta có thể thấy được từ tứ diện vuông. Những tính chất phức tạp hơn chúng tôi sẽ đưa ra như là những bài tập để bạn đọc tham khảo. Bây giờ ta hãy chuyển sang phần cách dùng tứ diện này vào những bài toán khác.

## III. Lợi ích của việc sử dụng tứ diện vuông

Qua một số ví dụ sau đây, bạn đọc có thể thấy rõ phần nào lợi ích của việc sử dụng tứ diện vuông.

### Ví dụ 1

*Cho tứ diện $ABCD$ có $AB = CD = a$, $AC = BD = b$, $AD = BC = c$. Tính thể tích tứ diện đó.*

**Giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h3.svg' | relative_url }}" alt="Hình 3: Mở rộng tứ diện gần đều ABCD thành tứ diện vuông AB'C'D'">
  <figcaption>Hình 3</figcaption>
</figure>

Kẻ qua các đỉnh $B, C, D$ những đường thẳng song song với các cạnh tam giác $BCD$. Gọi $B', C', D'$ là giao điểm của các đường thẳng đó (h.3). Ta thấy rằng $B, C, D$ là điểm giữa của các cạnh $\triangle B'C'D'$. Mặt khác vì $AB = CD$ suy ra:

$$AB = \frac{C'D'}{2}; \qquad AC = \frac{B'D'}{2}; \qquad AD = \frac{C'B'}{2}.$$

Vậy hình chóp $AB'C'D'$ là hình chóp có $3$ góc phẳng vuông tại $A$.

$$\operatorname{dt} BCD = \frac{\operatorname{dt} B'C'D'}{4} \Rightarrow V_{ABCD} = \frac{V_{AB'C'D'}}{4}.$$

Ta có: $V_{AB'C'D'} = \dfrac{AB' \cdot AC' \cdot AD'}{6}$.

Theo giả thiết: $C'D' = 2a$; $B'D' = 2b$; $B'C' = 2c$:

$$\begin{cases}
AC'^2 + AD'^2 = 4a^2, \\
AD'^2 + AB'^2 = 4b^2, \\
AB'^2 + AC'^2 = 4c^2.
\end{cases}$$

Từ hệ phương trình này ta tìm được:

$$AB' = \sqrt{2(b^2 + c^2 - a^2)}; \qquad AC' = \sqrt{2(a^2 + c^2 - b^2)}; \qquad AD' = \sqrt{2(a^2 + b^2 - c^2)}.$$

$$V_{ABCD} = \frac{1}{24} \cdot \sqrt{8(b^2 + c^2 - a^2)(a^2 + c^2 - b^2)(a^2 + b^2 - c^2)} = \frac{\sqrt{2}}{12} \cdot \sqrt{(b^2 + c^2 - a^2)(a^2 + c^2 - b^2)(a^2 + b^2 - c^2)}.$$

### Ví dụ 2

*Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có kích thước $a, b, c$. Một mặt phẳng vuông góc với đường chéo $AC'$ tại điểm giữa của nó cắt hình hộp theo một thiết diện lục giác. Tính diện tích thiết diện đó.*

**Giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h4.svg' | relative_url }}" alt="Hình 4: Thiết diện lục giác của hình hộp chữ nhật cắt bởi mặt phẳng trung trực của đường chéo AC'">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $M, N, P$ là giao điểm của mặt phẳng vuông góc với $AC'$ tại điểm giữa của nó với các đường thẳng $AA', AB$ và $AD$. $\alpha, \beta, \gamma$ là góc hợp bởi $AC'$ lần lượt với $AB, AA'$ và $AD$.

$d = AC' = \sqrt{a^2 + b^2 + c^2}$, $O$ là điểm giữa của $AC'$.

Thiết diện lục giác nhận được do mặt phẳng cắt 6 mặt hình hộp (xem hình 4). Gọi $S$ là diện tích $\triangle MNP$, $S_1, S_2, S_3$ là diện tích phần gạch. Khi đó diện tích $S'$ của thiết diện là:

$$S' = S - \sum_{i=1}^{3} S_i.$$

Ta tính $S$: Xét hình chóp $AMNP$:

$$V_{AMNP} = \frac{S}{3} \cdot AO \Rightarrow S = \frac{3 \cdot V_{AMNP}}{AO} = \frac{AM \cdot AN \cdot AP}{2AO} = \frac{AM \cdot AN \cdot AP}{d},$$

trong đó:

$$AM = \frac{d}{2\cos\beta}, \qquad AN = \frac{d}{2\cos\alpha}, \qquad AP = \frac{d}{2\cos\gamma}.$$

Vậy: $S = \dfrac{d^2}{8\cos\beta \cdot \cos\alpha \cdot \cos\gamma}$.

Tính $S_1, S_2, S_3$:

Ta có:

$$\frac{S_1}{S} = \left(\frac{MA'}{MA}\right)^2 = \left(1 - \frac{AA'}{MA}\right)^2 = \left(1 - \frac{2a\cos\beta}{d}\right)^2,$$

$$\frac{S_2}{S} = \left(\frac{NB}{NA}\right)^2 = \left(1 - \frac{AB}{NA}\right)^2 = \left(1 - \frac{2b\cos\alpha}{d}\right)^2,$$

$$\frac{S_3}{S} = \left(\frac{PD}{PA}\right)^2 = \left(1 - \frac{AD}{PA}\right)^2 = \left(1 - \frac{2c\cos\gamma}{d}\right)^2.$$

$$\sum_{i=1}^{3} S_i = \left[\left(1 - \frac{2a\cos\beta}{d}\right)^2 + \left(1 - \frac{2b\cos\alpha}{d}\right)^2 + \left(1 - \frac{2c\cos\gamma}{d}\right)^2\right] \times S.$$

Vậy:

$$\begin{aligned}
S' &= \left\{1 - \left[\left(1 - \frac{2a\cos\beta}{d}\right)^2 + \left(1 - \frac{2b\cos\alpha}{d}\right)^2 + \left(1 - \frac{2c\cos\gamma}{d}\right)^2\right]\right\} \times S \\
&= \left[1 - \left(1 - \frac{2a\cos\beta}{d}\right)^2 - \left(1 - \frac{2b\cos\alpha}{d}\right)^2 - \left(1 - \frac{2c\cos\gamma}{d}\right)^2\right] \times \frac{d^2}{8\cos\alpha\cos\beta\cos\gamma}.
\end{aligned}$$

Thay $\cos\beta = \dfrac{a}{d}$, $\cos\alpha = \dfrac{b}{d}$, $\cos\gamma = \dfrac{c}{d}$, hay:

$$\begin{aligned}
S' &= \left[1 - \left(\frac{b^2 + c^2 - a^2}{a^2 + b^2 + c^2}\right)^2 - \left(\frac{a^2 + c^2 - b^2}{a^2 + b^2 + c^2}\right)^2 - \left(\frac{a^2 + b^2 - c^2}{a^2 + b^2 + c^2}\right)^2\right] \times \frac{(a^2 + b^2 + c^2)^2}{8abc} \\
&= \frac{(a^2 + b^2 + c^2)^2 - (b^2 + c^2 - a^2)^2 - (a^2 + c^2 - b^2)^2 - (a^2 + b^2 - c^2)^2}{8abc}.
\end{aligned}$$

### Ví dụ 3

*Trong mặt phẳng $P$ cho tam giác đều $ABC$. Trên hai nửa đường thẳng vuông góc với $P$ tại $B$ và $C$ về cùng một phía với $P$ ta chọn các điểm $D, E$ sao cho $BD + CE = DE$ $(*)$. Gọi $H$ là trực tâm $\triangle ADE$. Chứng minh rằng khi $D, E$ thay đổi thỏa mãn điều kiện $(*)$, thì $H$ nằm trên một đường tròn cố định.*

**Giải:**

Gọi $O$ là trung điểm của $BC$, từ điều kiện $(*)$ suy ra $DE$ tiếp xúc với vòng tròn tâm $O$ đường kính $BC$. Vì vậy $\widehat{DOE} = 1\text{v}$. Mặt khác $OA \perp (BCED)$, nên $OA \perp OD$, $OA \perp OE$. Hình chóp $OADE$ có $3$ góc phẳng tại $O$ vuông. Nên $H$ là hình chiếu của $O$ trên mặt phẳng $(ADE)$. Giả sử $AK$ là đường cao của $\triangle ADE$, theo định lý 3 đường vuông góc $OK \perp DE$, vậy $OK$ là bán kính vòng tròn $O$ tiếp xúc với $DE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h5.svg' | relative_url }}" alt="Hình 5: Hình chóp OADE có ba góc phẳng tại O vuông và quỹ tích trực tâm H">
  <figcaption>Hình 5</figcaption>
</figure>

Tam giác vuông $AOK$ = tam giác vuông $AOB$ vì $OA$ chung, $OK = OB$.

Nên $OH = \dfrac{a\sqrt{3}}{4}$ ($a$ — độ dài cạnh $\triangle ABC$).

Như vậy $H$ thuộc mặt cầu $O$ bán kính $\dfrac{a\sqrt{3}}{4}$, mặt khác $H$ nhìn $OA$ cố định dưới một góc vuông, nên $H$ thuộc mặt cầu đường kính $OA$. Do đó $H$ nằm trên giao tuyến của 2 mặt cầu này, tức là vòng tròn. Nhưng 2 mặt cầu đó cố định, nên vòng tròn chứa $H$ cố định.

### Ví dụ 4

*Cho tứ diện $ABCD$ có $AB = CD$, $AC = BD$, $AD = BC$.*

*1) Gọi $\alpha, \beta, \gamma$ là góc nhị diện của tứ diện kề với mặt $BCD$. Chứng minh rằng:*

$$\cos\alpha + \cos\beta + \cos\gamma = 1, \qquad \cos\alpha\cos\beta\cos\gamma \le \frac{1}{27}.$$

*2) Cho $M, N, I, K$ là các điểm lần lượt trên các cạnh $AC, AD, BD, BC$. Xác định vị trí của $M, N, I, K$ để chu vi của tứ giác ghềnh $MNIK$ bé nhất.*

**Giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-07-h6.svg' | relative_url }}" alt="Hình 6: Mặt khai triển tam giác B'C'D' và đường gấp khúc N'IKM'">
  <figcaption>Hình 6</figcaption>
</figure>

1) Trở lại ví dụ 1. Xét hình chóp $AB'C'D'$ có $3$ góc phẳng tại $A$ vuông. Khi đó hình chiếu $H$ của $A$ trên $(BCD)$ nằm trong $\triangle B'C'D'$ vì $\triangle B'C'D'$ có $3$ góc nhọn. Nếu $H \in \triangle BCD$ thì:

$$\operatorname{dt} BCD = \operatorname{dt} ABD \cos\alpha + \operatorname{dt} ABC \cos\beta + \operatorname{dt} ACD \cos\gamma.$$

Vì $\operatorname{dt} BCD = \operatorname{dt} ABD = \operatorname{dt} ABC = \operatorname{dt} ACD$, nên

$$\cos\alpha + \cos\beta + \cos\gamma = 1.$$

Nếu $H \notin \triangle BCD$, thì $H$ phải thuộc vào một trong $3$ tam giác còn lại: $BC'D$, $BCD'$, $CDB'$. Giả sử $H$ thuộc $\triangle BDC'$. Khi đó $\alpha$ tù, $\pi - \alpha$ nhọn. Ta có:

$$\operatorname{dt} BHC + \operatorname{dt} DHC = \operatorname{dt} ABC \cos\beta + \operatorname{dt} ACD \cos\gamma.$$

Mặt khác: $\operatorname{dt} BHC + \operatorname{dt} DHC = \operatorname{dt} BHD + \operatorname{dt} BCD$.

Vậy: $\operatorname{dt} BHD + \operatorname{dt} BCD = \operatorname{dt} ABC \cos\beta + \operatorname{dt} ACD \cos\gamma$, hay:

$$\operatorname{dt} BCD = \operatorname{dt} ABC \cos\beta + \operatorname{dt} ACD \cos\gamma - \operatorname{dt} ABD \cos(\pi - \alpha),$$

tức là:

$$1 = \cos\beta + \cos\gamma - \cos(\pi - \alpha).$$

Do $\cos(\pi - \alpha) = -\cos\alpha$ ta suy ra đpcm.

- Xét $\cos\alpha \cdot \cos\beta \cdot \cos\gamma$:
  - Nếu $\alpha$ tù, thì $\cos\alpha < 0$. Vậy $\cos\alpha \cdot \cos\beta \cdot \cos\gamma < 0 < 1/27$ (vì lúc đó $\cos\beta, \cos\gamma$ dương).
  - Nếu $H$ thuộc $\triangle BCD$, thì $\cos\alpha > 0, \cos\beta > 0, \cos\gamma > 0$. Áp dụng bất đẳng thức Côsi (ta có $\cos\alpha\cos\beta\cos\gamma \le 1/27$).

2) Chú ý rằng $\triangle B'C'D'$ là mặt khai triển của tứ diện $ABCD$ trên mặt phẳng $(BCD)$. Đường gấp khúc $N'IKM'$ là khai triển của tứ giác ghềnh $MNIK$ trên $(BCD)$. Ta thấy tứ giác ghềnh có chu vi bé nhất bằng $2AB$. Điều này chỉ xảy ra khi $M, N, I, K$ là trung điểm của các cạnh tứ diện.

Trong khuôn khổ của bài báo, chúng tôi không chỉ ra hết những bài toán khác có sử dụng tới tứ diện vuông. Những ví dụ trên đây minh họa một phần nào đó cách dùng, để bạn đọc có thể hiểu thêm và tự mình vận dụng sáng tạo vào các bài toán khác. Các bạn cũng có thể tham khảo một số bài toán mà chúng tôi gợi thêm để nắm vững tinh thần của bài báo này.

## Bài toán tự luyện

**Bài toán 1:** Hãy dùng tính chất 4 để chứng minh rằng $4$ hình cầu ngoại tiếp $4$ tứ diện $OAHB$, $OBHC$, $OCHA$ và $OABC$ bằng nhau ($H$ là trực tâm $\triangle ABC$).

**Bài toán 2:** Hãy dùng tính chất 5 dấu $(+)$ thứ 3 để chứng minh rằng:

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}$$

và bạn tự suy ra rằng, nếu $r$ là bán kính hình cầu nội tiếp trong tứ diện đó, thì:

$$\frac{1}{r^2} = 2\left(\frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}\right).$$

**Bài toán 3:** Cho hình chóp $S.ABCD$ đáy là tứ giác lồi $ABCD$ có $2$ đường chéo vuông góc với nhau. Ngoài ra hình chiếu của đỉnh $S$ trên đáy trùng với giao điểm các đường chéo đáy. Chứng minh rằng các trực tâm của các tam giác các mặt bên nằm trên cùng một đường tròn.
