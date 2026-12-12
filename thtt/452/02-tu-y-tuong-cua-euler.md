---
layout: thtt_article
title: "Từ ý tưởng của Euler"
slug: "02-tu-y-tuong-cua-euler"
section: "Diễn đàn dạy học Toán"
author: "Ngô Đức Minh (GV THCS Ngô Gia Tự, Hồng Bàng, Hải Phòng)"
issue: 452
month: "02"
year: 2015
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/452/02-tu-y-tuong-cua-euler/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-diendandayhoc.webp' | relative_url }}" alt="Diễn đàn dạy học Toán">
</figure>

**Bài toán 1.** *Cho tam giác $ABC$ có đường tròn ngoại tiếp $(O; R)$ và đường tròn nội tiếp $(I; r)$. Gọi $OI = d$, chứng minh rằng:*

$$d^2 = R^2 - 2Rr. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-02-bai-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Hệ thức Euler trong tam giác">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

*Lời giải.* Kéo dài $AI$ cắt đường tròn $(O; R)$ tại $M$; kẻ đường kính $MN$; $AB$ tiếp xúc với $(I; r)$ tại $K$. Thế thì $\triangle AKI \sim \triangle NCM$ (g.g)

$$\Rightarrow \frac{IA}{MN} = \frac{IK}{MC} \Rightarrow IA \cdot MC = IK \cdot MN = 2Rr.$$

Mặt khác, $\widehat{CIM} = \widehat{ICM} \left(= \dfrac{\widehat{BAC} + \widehat{ACB}}{2}\right)$ nên $\triangle CMI$ cân tại $M$ và $MI = MC \Rightarrow IA \cdot IM = 2Rr$. Vì $I$ nằm trong đường tròn $(O; R)$ nên theo phương tích của đường tròn ta có $IA \cdot IM = R^2 - d^2$. Từ đó suy ra $R^2 - d^2 = 2Rr$ hay $d^2 = R^2 - 2Rr$. $\square$

*Lời bình:* Hệ thức $(*)$ được gọi là hệ thức Euler trong tam giác. Một câu hỏi rất tự nhiên là: *"Liệu có một hệ thức Euler thứ hai xác định mối quan hệ giữa khoảng cách của hai tâm với hai bán kính đường tròn ngoại tiếp và đường tròn bàng tiếp trong một tam giác hay không?"* Từ câu hỏi này ta đi tới Bài toán 2.

**Bài toán 2.** *Cho tam giác $ABC$, gọi $(O; R), (I; r)$ lần lượt là đường tròn ngoại tiếp, đường tròn bàng tiếp góc $A$ của tam giác và $OI = d$. Chứng minh rằng: $d^2 = R^2 + 2Rr$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-02-bai-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Hệ thức Euler cho đường tròn bàng tiếp">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

*Hướng dẫn.* Tương tự như cách gọi các điểm và cách chứng minh Bài toán 1, ta được $\triangle AKI \sim \triangle NCM$ (g.g) $\Rightarrow IA \cdot MC = 2Rr$; $\widehat{ICM} = \widehat{MIC} = \dfrac{180^\circ - (\widehat{A} + \widehat{C})}{2}$ nên $\triangle CMI$ cân tại $M$ và $MI = MC \Rightarrow IA \cdot IM = 2Rr$. Do $I$ nằm ngoài đường tròn $(O; R)$ nên theo phương tích của đường tròn ta có $IA \cdot IM = d^2 - R^2$. Từ đó suy ra $d^2 - R^2 = 2Rr$ hay $d^2 = R^2 + 2Rr$. $\square$

*Lời bình:* Từ ý tưởng của Euler, phải chăng có một hệ thức xác định mối quan hệ giữa khoảng cách của hai tâm và hai bán kính đường tròn ngoại tiếp và đường tròn nội tiếp hay đường tròn bàng tiếp trong một tứ giác? Ta đi tới Bài toán 3.

**Bài toán 3.** *Cho tứ giác $ABCD$ vừa nội tiếp đường tròn $(O; R)$, vừa ngoại tiếp đường tròn $(I; r)$ và $OI = d$. Chứng minh rằng:*

$$\frac{1}{(R + d)^2} + \frac{1}{(R - d)^2} = \frac{1}{r^2}. \tag{**}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-02-bai-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Hệ thức Fuss cho tứ giác lưỡng tâm">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

*Lời giải.*
- Trước hết ta cần nhận biết dấu hiệu: *Một tứ giác vừa nội tiếp được một đường tròn vừa ngoại tiếp được một đường tròn khác khi và chỉ khi tứ giác đó có tổng hai góc đối diện bằng $180^\circ$ và tổng hai cặp cạnh đối bằng nhau.*
- Trở lại bài toán: Gọi $E, F$ lần lượt là giao điểm của $AI$ và $CI$ với đường tròn $(O; R)$. Vì $I$ là tâm đường tròn nội tiếp tứ giác $ABCD$ nên $E, F$ là điểm chính giữa của hai cung $\widehat{BD}$ bù nhau. Bởi vậy, $EF$ là đường kính của $(O; R)$. Áp dụng tính chất đường trung tuyến vào $\triangle IEF$, ta có:

$$IE^2 + IF^2 = 2OI^2 + \frac{1}{2}EF^2 = 2d^2 + \frac{1}{2}(2R)^2 = 2(d^2 + R^2).$$

Do $I$ nằm trong đường tròn $(O; R)$ nên $IA \cdot IE = IC \cdot IF = R^2 - d^2$ (phương tích của đường tròn). Xét:

$$\frac{1}{(R + d)^2} + \frac{1}{(R - d)^2} = \frac{2(R^2 + d^2)}{(R^2 - d^2)^2} = \frac{IE^2}{(IA \cdot IE)^2} + \frac{IF^2}{(IC \cdot IF)^2} = \frac{1}{IA^2} + \frac{1}{IC^2}. \tag{1}$$

Gọi $M, N$ lần lượt là các tiếp điểm của $AB$ và $CD$ với đường tròn $(I; r)$. Đặt $\widehat{BAD} = 2\alpha \Rightarrow \widehat{IAM} = \alpha$; $\widehat{BCD} = 2\beta \Rightarrow \widehat{ICN} = \beta$ và $\alpha + \beta = 90^\circ$. Thế thì $\sin\alpha = \dfrac{IM}{IA} = \dfrac{r}{IA} \Rightarrow \sin^2\alpha = \dfrac{r^2}{IA^2}$; $\sin\beta = \dfrac{IN}{IC} = \dfrac{r}{IC} \Rightarrow \cos^2\alpha = \sin^2\beta = \dfrac{r^2}{IC^2}$. Suy ra:

$$\sin^2\alpha + \cos^2\alpha = \frac{r^2}{IA^2} + \frac{r^2}{IC^2} = 1 \Rightarrow \frac{1}{r^2} = \frac{1}{IA^2} + \frac{1}{IC^2}. \tag{2}$$

Từ (1) và (2) suy ra $\dfrac{1}{(R + d)^2} + \dfrac{1}{(R - d)^2} = \dfrac{1}{r^2}$. $\square$

*Lời bình:* Công thức $(**)$ vẫn còn đúng khi mở rộng cho "đường tròn bàng tiếp của tứ giác" (đường tròn nằm trong góc $A$ của tứ giác lồi $ABCD$ và tiếp xúc với tất cả các cạnh kéo dài của tứ giác).

**Bài toán 4.** *Cho tứ giác $ABCD$ vừa nội tiếp đường tròn $(O; R)$, vừa bàng tiếp đường tròn $(I; r)$ và $OI = d$. Chứng minh rằng:*

$$\frac{1}{(d + R)^2} + \frac{1}{(d - R)^2} = \frac{1}{r^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-02-bai-4a.svg' | relative_url }}" alt="Hình vẽ dấu hiệu tứ giác có đường tròn bàng tiếp">
  <figcaption>Dấu hiệu tứ giác có đường tròn bàng tiếp</figcaption>
</figure>

*Hướng dẫn.*
- Dấu hiệu: *Một tứ giác vừa có đường tròn ngoại tiếp, vừa có đường tròn bàng tiếp khi và chỉ khi tứ giác đó có tổng hai góc đối diện bằng $180^\circ$ và hiệu hai cặp cạnh đối bằng nhau.*
- Chứng minh dấu hiệu tứ giác có đường tròn bàng tiếp:
  - Giả sử $(I; r)$ là đường tròn bàng tiếp của tứ giác $ABCD$, tiếp xúc với các cạnh kéo dài tại $E, F, G, H$ như hình vẽ. Theo tính chất hai tiếp tuyến cắt nhau, ta có $AB + BC = AB + BF - CF = AB + BE - CF = AE - CF$; $AD + DC = AD + DG - CG = AD + DH - CG = AH - CG \Rightarrow AB + BC = AD + DC \Rightarrow AB - CD = AD - BC$.
  - Ngược lại, giả sử $AB - CD = AD - BC$. Gọi $I$ là giao điểm của phân giác trong góc $A$ và phân giác ngoài góc $B$ (cắt nhau khi và chỉ khi $AD, BC$ không song song). Khi đó $IE = IF = IH = r$ ($E, F, H$ là chân đường vuông góc hạ từ $I$ tới $AB, BC, AD$). Dựng đường thẳng qua $C$ tiếp xúc $(I; r)$ tại $G'$ và cắt $AD$ tại $D'$. Khi đó $(I; r)$ là đường tròn bàng tiếp tứ giác $ABCD'$ nên $AB - CD' = AD' - BC \Leftrightarrow AB + BC = AD' + D'C \Leftrightarrow AD + DC = AD' + D'C \Leftrightarrow AD' + D'D + DC = AD' + D'C \Leftrightarrow D'D + DC = D'C \Leftrightarrow D \equiv D'$. Vậy $(I; r)$ là đường tròn bàng tiếp tứ giác $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-02-bai-4b.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 — Tứ giác vừa nội tiếp vừa bàng tiếp">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

- Trở lại Bài toán: Bằng phương pháp chứng minh tương tự, việc chứng minh bài toán xin dành cho bạn đọc, coi như một bài tập luyện tập.

*Lời bình:* Bằng cách nắm bắt ý tưởng của Euler, ta đã mở rộng được hệ thức Euler trong tam giác cho tứ giác. Đó là một trong những con đường phát triển tư duy của người học toán. Mong các bạn tìm tòi và phát triển cho những bài toán khác. Chúc các bạn thành công.
