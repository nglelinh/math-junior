---
layout: thtt_article
title: "Từ lời giải một bài toán cực trị hình học"
slug: "01-tu-loi-giai-mot-bai-toan-cuc-tri-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD-ĐT TX. Hồng Lĩnh, Hà Tĩnh)"
issue: 359
month: "05"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/359/01-tu-loi-giai-mot-bai-toan-cuc-tri-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

> *Cực trị hình học là một trong những dạng toán khó. Học sinh khi tiếp cận với dạng toán này thường lúng túng. Trong quá trình học toán và giải toán, việc tìm tòi các cách giải khác nhau nhiều khi giúp ta đến với nhiều điều lí thú. Chúng tôi xin trình bày với bạn đọc một vấn đề nhỏ sau đây.*

### Bài toán 1

*Cho nửa đường tròn đường kính $AB = 2R$, $M$ là một điểm di động trên nửa đường tròn đó. Hãy xác định vị trí của điểm $M$ sao cho $MA + MB$ đạt giá trị lớn nhất.*

**Lời giải.**

*Cách 1* (h. 1). Do $AB$ là đường kính nên $\widehat{AMB} = 90^\circ$. Áp dụng định lí Pythagore vào tam giác $MAB$:

$$MA^2 + MB^2 = AB^2 = 4R^2.$$

Ta có $(MA + MB)^2 \le 2(MA^2 + MB^2) = 8R^2 \Rightarrow MA + MB \le 2\sqrt{2}R$. Đẳng thức xảy ra khi $M \equiv M_0$ (với $\wideparen{AM_0} = \wideparen{M_0B}$). Vậy $MA + MB$ đạt giá trị lớn nhất là $2\sqrt{2}R$ khi $M \equiv M_0$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Nửa đường tròn đường kính AB = 2R">
  <figcaption>Hình 1</figcaption>
</figure>

*Cách 2* (h. 2). Giả sử $M$ thuộc cung $\wideparen{AM_0}$ (với $\wideparen{AM_0} = \wideparen{M_0B}$). Trên tia đối của các tia $M_0B, MB$ thứ tự lấy các điểm $C, N$ sao cho $M_0C = M_0B$, $MN = AM$. Từ đó dễ dàng suy ra $\widehat{CAB} = 90^\circ$ và tứ giác $ANCB$ nội tiếp đường tròn (vì $\widehat{ANB} = \widehat{ACB} = 45^\circ$). Ta có $\widehat{CAB} = \widehat{CNB} = 90^\circ$ nên

$$MA + MB = MN + MB = BN \le BC = 2\sqrt{2}R.$$

Do đó $MA + MB$ đạt giá trị lớn nhất là $2\sqrt{2}R$ khi $M \equiv M_0$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cách dựng điểm C, N trong cách giải 2">
  <figcaption>Hình 2</figcaption>
</figure>

Từ lời giải cách 2 ta có thể mở rộng thành bài toán sau.

### Bài toán 2

*Cho một cung tròn $\wideparen{AB}$, $M$ là một điểm di động trên cung tròn đó. Hãy xác định vị trí của điểm $M$ sao cho $MA + MB$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Mở rộng cho cung tròn AB">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Với chú ý: *"Nếu trong tam giác có đường trung tuyến bằng nửa cạnh đối diện thì tam giác đó là tam giác vuông"* và $\widehat{ANB} = \widehat{ACB}$ (vì cùng bằng $\dfrac{1}{2}\widehat{AMB} = \dfrac{1}{2}\widehat{AM_0B}$). Khi đó $\triangle NBC$ luôn là tam giác vuông tại $N$ nên $MA + MB = MB + MN = BN \le BC$ ($BC$ có độ dài không đổi). $\square$

Từ bài toán 2 ta có các bài toán sau đây.

### Bài toán 3

*Xét các tam giác $ABC$ nội tiếp đường tròn $(O; R)$ với cạnh $BC$ cố định. Khi đó tam giác có chu vi lớn nhất là tam giác cân tại $A$.*

Việc chứng minh bài toán 3 tương tự như cách 2 của bài toán 1. Để ý rằng nếu $BC$ là đường kính thì có hai vị trí điểm $A$ trên đường tròn. Nếu $BC$ là dây cung (khác đường kính) thì điểm $A$ là điểm chính giữa cung lớn $\wideparen{BC}$.

### Bài toán 4

*Trong tất cả các tam giác nội tiếp đường tròn $(O; R)$ thì tam giác đều có chu vi lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tam giác cân ABC nội tiếp đường tròn (O; R)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Xét tam giác $ABC$ nội tiếp đường tròn $(O; R)$. Cố định cạnh $BC$ theo bài toán 3, chu vi tam giác $ABC$ lớn nhất khi tam giác $ABC$ cân tại $A$ và $A$ là điểm chính giữa của cung lớn $\wideparen{BC}$ (h. 4). Giả sử tam giác $ABC$ cân tại $A$ nội tiếp $(O; R)$. Kẻ đường cao $AH$. Tam giác $OHB$ vuông tại $H$ nên

$$BH^2 = BO^2 - OH^2 = R^2 - x^2 \Rightarrow BH = \sqrt{R^2 - x^2}$$

nên

$$BC = 2BH = 2\sqrt{R^2 - x^2} \qquad (1).$$

Lưu ý rằng $O$ nằm giữa $A$ và $H$ nên

$$AB^2 = HA^2 + BH^2 = (R + x)^2 + R^2 - x^2 = 2R(R + x) \Rightarrow AB = \sqrt{2R(R + x)} \qquad (2).$$

Từ (1) và (2), áp dụng bất đẳng thức Cauchy ta có:

$$\begin{aligned}
AB + BC + AC &= 2AB + BC = 2\left(\sqrt{R^2 - x^2} + \sqrt{2R(R + x)}\right) \\
&= \frac{1}{\sqrt{3}}\cdot 2\sqrt{(R + x)(3R - 3x)} + \frac{2}{\sqrt{3}}\cdot 2\sqrt{\frac{3R}{2}(R + x)} \\
&\le \frac{1}{\sqrt{3}}(R + x + 3R - 3x) + \frac{2}{\sqrt{3}}\left(\frac{3R}{2} + R + x\right) = 3\sqrt{3}R.
\end{aligned}$$

Suy ra $AB + BC + AC \le 3\sqrt{3}R$. Đẳng thức xảy ra khi $R + x = 3R - 3x = \dfrac{3R}{2} \Leftrightarrow x = \dfrac{R}{2}$.

Vậy chu vi tam giác $ABC$ đạt giá trị lớn nhất là $3\sqrt{3}R$ khi tam giác $ABC$ đều. $\square$

### Bài toán 5

*Trong tất cả các tứ giác nội tiếp đường tròn $(O; R)$ thì hình vuông có chu vi lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tứ giác ABCD và hình vuông MNPQ nội tiếp (O; R)">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** *(h. 5).* Gọi $M, P, I, K$ lần lượt là trung điểm của các cung $\wideparen{ABC}, \wideparen{ADC}, \wideparen{BCD}, \wideparen{BAD}$. Khi đó $PM$ và $IK$ là hai đường kính của đường tròn $(O; R)$. Gọi $N, Q$ lần lượt là điểm chính giữa của các cung $\wideparen{MIP}, \wideparen{MKP}$. Khi đó tứ giác $MNPQ$ là hình vuông, suy ra

$$QM + QP + NM + NP = 4R\sqrt{2}.$$

Theo bài toán 1 ta có:

$$AB + BC + DC + DA \le AM + MC + PC + PA = (AM + AP) + (MC + CP) \le QM + QP + NM + NP = 4R\sqrt{2}.$$

Vậy chu vi tứ giác $ABCD$ đạt giá trị lớn nhất là $4R\sqrt{2}$ khi $ABCD$ là hình vuông. $\square$

Thực chất các bài toán trên là kết quả của bài toán 1 mà cách giải 2 đã mang lại cho chúng ta nhiều bài toán khá thú vị. Mời các bạn cùng giải một số bài tập sau đây.

### Bài tập tự luyện

**Bài 1.** Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$ và $M$ là một điểm di động trên đường tròn đó. Hãy xác định vị trí của $M$ sao cho $MA + MB + MC$:
a) đạt giá trị nhỏ nhất;
b) đạt giá trị lớn nhất.

**Bài 2.** Cho đường tròn $(O; R)$, $BC$ là dây cung cố định khác đường kính. $A$ là điểm chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ là tam giác nhọn. Gọi $H$ là trực tâm của tam giác $ABC$. Hãy xác định vị trí của $A$ để:
a) diện tích tam giác $HBC$ lớn nhất;
b) chu vi tam giác $HBC$ lớn nhất;
c) tổng $HA + HB + HC$ lớn nhất;
d) tổng các khoảng cách từ $O$ đến các cạnh của tam giác $ABC$ lớn nhất.

**Bài 3.** Cho lục giác $ABCDEG$ nội tiếp đường tròn $(O; R)$. Chứng minh rằng chu vi và diện tích của lục giác $ABCDEG$ lớn nhất khi nó là lục giác đều.
