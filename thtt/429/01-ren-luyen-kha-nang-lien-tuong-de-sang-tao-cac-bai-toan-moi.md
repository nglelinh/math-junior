---
layout: thtt_article
title: "Rèn luyện khả năng liên tưởng để sáng tạo các bài toán mới"
slug: "01-ren-luyen-kha-nang-lien-tuong-de-sang-tao-cac-bai-toan-moi"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (GV ĐH Vinh, Nghệ An), Nguyễn Thị Nhung (HV Cao học 19 ĐH Vinh)"
issue: 429
month: "03"
year: 2013
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/429/01-ren-luyen-kha-nang-lien-tuong-de-sang-tao-cac-bai-toan-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Khi dạy các em ở bậc THCS, gặp hằng đẳng thức

$$2a^2b^2 + 2a^2c^2 + 2b^2c^2 - (a^4 + b^4 + c^4) = (a+b+c)(a-b+c)(a+b-c)(b+c-a)$$

chúng tôi nghĩ ngay đến kết quả:

**Kết quả 1.** *Nếu một trong ba số $a, b, c$ bằng tổng hai số còn lại thì ta có đẳng thức*

$$a^4 + b^4 + c^4 = 2a^2b^2 + 2a^2c^2 + 2b^2c^2. \tag{1}$$

Bằng cách cộng vào hai vế của (1) biểu thức $a^4 + b^4 + c^4$, ta nhận được

$$2(a^4 + b^4 + c^4) = (a^2 + b^2 + c^2)^2. \tag{2}$$

Sau đó, gặp bài toán quen thuộc trong SGK Hình học lớp 9:

**Bài toán 1.** *Cho $M$ là một điểm trên đường tròn ngoại tiếp tam giác đều $ABC$. Chứng minh rằng một trong ba đoạn thẳng $MA, MB, MC$ bằng tổng của hai đoạn thẳng còn lại.*

Chúng tôi liên tưởng ngay đến kết quả 1 đã nêu ở trên.

Để xác định, giả sử $M$ nằm trên cung $\widehat{BC}$ (không chứa $A$). Đặt $MA = x$, $MB = y$, $MC = z$. Khi đó

$$x = y + z. \tag{3}$$

Từ (1), (2) và (3) ta thu được:

**Bài toán 2.** *Giả sử $M$ là điểm bất kì trên đường tròn ngoại tiếp tam giác đều $ABC$. Đặt $MA = x$, $MB = y$, $MC = z$. Chứng minh các hệ thức:*

1) $x^4 + y^4 + z^4 = 2x^2y^2 + 2x^2z^2 + 2y^2z^2$;
2) $2(x^4 + y^4 + z^4) = (x^2 + y^2 + z^2)^2$.

Nhược điểm của các hệ thức này là chúng khá phức tạp và không liên quan đến các yếu tố xác định tam giác $ABC$.

Sau khi dạy Định lí Pythagore, chúng tôi chú ý đến:

**Kết quả 2.** *Cho tam giác $ABC$ có $BC = a$, $CA = b$, $AB = c$. Nếu $\widehat{BAC} = 60^\circ$ thì $a^2 = b^2 + c^2 - bc$.*

**Chứng minh.** Kẻ $CH \perp AB$, khi đó do $\widehat{BAC} = 60^\circ$ nên $\widehat{ACH} = 30^\circ$. Do đó $AH = \dfrac{1}{2}AC = \dfrac{1}{2}b$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh kết quả 2">
  <figcaption>Hình 1</figcaption>
</figure>

Trong tam giác vuông $BCH$ có

$$a^2 = BH^2 + HC^2 = \left(c - \frac{b}{2}\right)^2 + b^2 - \frac{b^2}{4}$$

hay $a^2 = b^2 + c^2 - bc$ (đpcm).

Trở về Bài toán 2, áp dụng kết quả 2 cho các tam giác $MAB$, $MAC$ với chú ý $\widehat{AMB} = \widehat{ACB} = 60^\circ$; $\widehat{AMC} = \widehat{ABC} = 60^\circ$ (h.2), ta có $a^2 = x^2 + y^2 - xy$; $a^2 = x^2 + z^2 - xz$. Do đó

$$2a^2 = 2x^2 + y^2 + z^2 - x(y+z).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Điểm M trên đường tròn ngoại tiếp tam giác đều ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Áp dụng (3), ta thu được

$$x^2 + y^2 + z^2 = 2a^2. \tag{4}$$

Từ (4) và kết quả 2, ta suy ra $2(x^4 + y^4 + z^4) = (2a^2)^2$ hay $x^4 + y^4 + z^4 = 2a^4$. Do đó ta thu được:

**Bài toán 3.** *Cho tam giác đều $ABC$ cạnh bằng $a$ và một điểm $M$ nằm trên đường tròn ngoại tiếp tam giác ấy. Đặt $MA = x$, $MB = y$, $MC = z$. Chứng minh rằng:*

1) $x^2 + y^2 + z^2 = 2a^2$;
2) $x^4 + y^4 + z^4 = 2a^4$.

Thực ra, Bài toán 3 cũng khá quen thuộc. Tuy nhiên, dựa vào định nghĩa hàm số lượng giác của góc nhọn, nó sẽ giúp ta tìm được nhiều kết quả có ích khác. Gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Khi đó $R = \dfrac{a\sqrt{3}}{3}$.

Giả sử $M$ thuộc cung nhỏ $\widehat{BC}$ và $\widehat{MB} \le \widehat{MC}$, đặt $\widehat{MAB} = \alpha$ ($0^\circ < \alpha \le 30^\circ$), khi đó $\widehat{MAC} = 60^\circ - \alpha$. Kẻ đường kính $MN$. Thế thì $\widehat{MAN} = 90^\circ$ và $\widehat{MNB} = \alpha$ nên $\widehat{ANM} = \widehat{ANB} + \widehat{BNM} = \widehat{ACB} + \widehat{BNM} = 60^\circ + \alpha$. Do đó, trong tam giác vuông $AMN$ có $AM = MN \cdot \sin\widehat{MNA}$ hay $x = 2R\sin(60^\circ + \alpha)$. Tương tự, trong các tam giác vuông $BMN$ và $CMN$, có $BM = MN \sin\widehat{BNM}$ hay $y = 2R\sin\alpha$, $CM = MN\sin\widehat{CNM}$ hay $z = 2R\sin(60^\circ - \alpha)$. Thay vào các hệ thức của Bài toán 3, với chú ý $R = \dfrac{a}{\sqrt{3}}$, ta có

$$\frac{4a^2}{3}\left(\sin^2\alpha + \sin^2(60^\circ - \alpha) + \sin^2(60^\circ + \alpha)\right) = 2a^2;$$

$$\frac{16a^4}{9}\left(\sin^4\alpha + \sin^4(60^\circ - \alpha) + \sin^4(60^\circ + \alpha)\right) = 2a^4.$$

Do đó ta thu được:

**Kết quả 3.** *Nếu $\alpha$; $60^\circ - \alpha$; $60^\circ + \alpha$ là các góc nhọn thì:*

1) $\sin^2\alpha + \sin^2(60^\circ - \alpha) + \sin^2(60^\circ + \alpha) = \dfrac{3}{2}$;
2) $\sin^4\alpha + \sin^4(60^\circ - \alpha) + \sin^4(60^\circ + \alpha) = \dfrac{9}{8}$.

Từ Bài toán 3, liên tưởng với các bài toán quen thuộc khác, ta sẽ thu được nhiều bài toán mới khá bất ngờ.

**Bài toán 4.** *Cho tam giác đều $ABC$ nội tiếp đường tròn tâm $O$, bán kính $R$ và đường thẳng $(d)$ đi qua $O$. Gọi $x, y, z$ là các khoảng cách từ $A, B, C$ đến $(d)$. Chứng minh rằng:*

1) $x^2 + y^2 + z^2 = \dfrac{a^2}{2}$;
2) $x^4 + y^4 + z^4 = \dfrac{a^4}{8}$,

*trong đó $a$ là độ dài cạnh của tam giác đều $ABC$.*

**Chứng minh.** 1) Gọi $M$ và $N$ là giao điểm của $(d)$ với $BC$ và $AC$ (h.3). Đặt $\widehat{BOM} = \alpha$ ($0^\circ < \alpha \le 30^\circ$) thì có $\widehat{CON} = 60^\circ - \alpha$ và $\widehat{AON} = 60^\circ + \alpha$. Khi đó $OA = OB = OC = R = \dfrac{a}{\sqrt{3}}$, nên $x = R\sin(60^\circ + \alpha)$, $y = R\sin\alpha$, $z = R\sin(60^\circ - \alpha)$. Do đó

$$x^2 + y^2 + z^2 = R^2\left(\sin^2\alpha + \sin^2(60^\circ - \alpha) + \sin^2(60^\circ + \alpha)\right) = \frac{a^2}{3} \cdot \frac{3}{2} = \frac{a^2}{2}.$$

2) Tương tự,

$$x^4 + y^4 + z^4 = R^4\left(\sin^4\alpha + \sin^4(60^\circ - \alpha) + \sin^4(60^\circ + \alpha)\right) = \frac{a^4}{9} \cdot \frac{9}{8} = \frac{a^4}{8}. \quad \blacksquare$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường thẳng (d) đi qua tâm O tam giác đều ABC">
  <figcaption>Hình 3</figcaption>
</figure>

Kết quả của Bài toán 4 là do chúng tôi liên tưởng đến một bài toán quen thuộc *"Cho đường thẳng $(d)$ đi qua trọng tâm tam giác $ABC$. Gọi $A_1, B_1, C_1$ là chân đường cao hạ từ $A, B, C$ xuống $(d)$. Chứng minh một trong ba đoạn thẳng $AA_1, BB_1, CC_1$ bằng tổng hai đoạn thẳng còn lại"* (Rất giống với Bài toán 1).

Bạn đọc hãy giải bài toán sau và cố gắng liên tưởng nó với các bài toán đã nêu trên.

**Bài toán 5.** *Cho tam giác đều $ABC$ cạnh bằng $a$ và đường thẳng $(d)$ nằm trong mặt phẳng chứa tam giác đó. Gọi $A_1, B_1, C_1$ là chân đường cao hạ từ $A, B, C$ xuống $(d)$. Chứng minh các hệ thức:*

1) $A_1B_1^2 + A_1C_1^2 + B_1C_1^2 = \dfrac{3a^2}{2}$;
2) $A_1B_1^4 + A_1C_1^4 + B_1C_1^4 = \dfrac{9a^4}{8}$.
