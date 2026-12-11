---
layout: thtt_article
title: "Một số tính chất của đường tròn nội tiếp tam giác vuông"
slug: "02-mot-so-tinh-chat-cua-duong-tron-noi-tiep-tam-giac-vuong"
section: "Dành cho Trung học cơ sở"
author: "Bùi Thương Thương (GV THCS Phù Cừ, Hưng Yên)"
issue: 322
month: "04"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/322/02-mot-so-tinh-chat-cua-duong-tron-noi-tiep-tam-giac-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Cho tam giác $ABC$ vuông tại $A$ với đường cao $AH$. Gọi tâm và bán kính các đường tròn nội tiếp các tam giác vuông $ABC, ABH, ACH$ là $Q$ và $R$, $I$ và $R_1$, $J$ và $R_2$ theo thứ tự. Đường phân giác $AD$ cắt $IJ$ tại $K$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/thcs-duong-tron-noi-tiep-h1.svg' | relative_url }}" alt="Hình 1: Tam giác vuông ABC với đường cao AH và các tâm đường tròn nội tiếp Q, I, J">
  <figcaption>Hình 1</figcaption>
</figure>

Ta thử tìm mối liên hệ giữa đường nối tâm $IJ$, các bán kính $R, R_1, R_2$ với các yếu tố xác định tam giác $ABC$ là $BC = a$, $CA = b$, $AB = c$, $AH = h$.

Từ giả thiết có $\widehat{BAF} = \widehat{HAF} = \widehat{BCF} = \widehat{ACF}$ và $\widehat{ABE} = \widehat{CBE} = \widehat{HAE} = \widehat{CAE}$ (hai góc nhọn có các cạnh tương ứng vuông góc) nên các tam giác vuông $ABC, HBA, HAC$ đồng dạng với nhau (góc, góc), từ đó suy ra được nhiều hệ thức về các đoạn thẳng và các góc.

Ta có:
$$\triangle ABC \backsim \triangle HBA \implies \frac{AB}{BC} = \frac{R_1}{R} = \frac{BH}{AB} \qquad (1)$$
$$\triangle ABC \backsim \triangle HAC \implies \frac{AC}{BC} = \frac{R_2}{R} = \frac{CH}{AC} \qquad (2)$$

Từ $(1), (2)$ có $\dfrac{R_1^2 + R_2^2}{R^2} = \dfrac{AB^2 + AC^2}{BC^2} = 1$, suy ra:
$$R_1^2 + R_2^2 = R^2 \qquad (3)$$

Từ $(R_1 + R_2)^2 \le 2(R_1^2 + R_2^2)$ và $(3)$ có $(R_1 + R_2)^2 \le 2R^2$ hay:
$$R_1 + R_2 \le \sqrt{2}R \qquad (4)$$

Cũng từ $(1), (2)$ và sử dụng BĐT Cô-si có:
$$\frac{R_1 + R_2}{R} = \frac{BH}{AB} + \frac{CH}{AC} \ge 2\sqrt{\frac{BH \cdot CH}{AB \cdot AC}} = 2\sqrt{\frac{AH^2}{BC \cdot AH}} = 2\sqrt{\frac{h}{a}}$$
suy ra:
$$R_1 + R_2 \ge 2\sqrt{\frac{h}{a}} \cdot R \qquad (5)$$

Dễ thấy $h \le AD = \dfrac{a}{2}$ hay đặt $0 < x = \dfrac{h}{a} \le \dfrac{1}{2}$ thì $x(1 - 2x) \ge 0 \implies x \ge 2x^2 \implies \sqrt{x} \ge \sqrt{2}\,x \implies \sqrt{\dfrac{h}{a}} \ge \sqrt{2}\,\dfrac{h}{a}$. Từ đó và $(5)$ suy ra:
$$R_1 + R_2 \ge \frac{2\sqrt{2}\,h}{a} \cdot R \qquad (6)$$
Đẳng thức xảy ra ở $(5)$ hoặc $(6)$ khi và chỉ khi $R_1 = R_2 \iff AB = AC$, nghĩa là $\triangle ABC$ vuông cân.

Từ $(1), (2)$ cũng có:
$$R_1 R_2 = \frac{R \cdot AB}{BC} \cdot \frac{R \cdot AC}{BC} = \frac{R^2 \cdot ah}{a^2} = \frac{R^2 h}{a} \qquad (7)$$

Từ tâm $Q$ của đường tròn nội tiếp $\triangle ABC$ vuông hạ đường vuông góc xuống các cạnh của $\triangle ABC$ ta có $b + c = a + 2R$. Áp dụng hệ thức này vào các tam giác $ABC, HBA, HAC$ ta có:
$$2(R_1 + R_2 + R) = (AH + BH - AB) + (AH + CH - AC) + (AB + AC - BC) = 2AH$$
$$\implies R_1 + R_2 + R = h \qquad (8)$$

Kẻ $JT \perp AH$ tại $T$ và $JP \parallel AH$, kẻ $IP \parallel BC$ cắt $JP$ ở $P$ và cắt $AH$ ở $V$. Từ tam giác vuông $IJP$ có hệ thức $IJ^2 = IP^2 + JP^2$ hay $IJ^2 = (R_1 + R_2)^2 + (R_1 - R_2)^2 \implies$:
$$IJ = \sqrt{2}R = AQ \qquad (9)$$

Ta có $\widehat{ABE} + \widehat{BAE} = (\widehat{ABE} + \widehat{HAE}) + \widehat{BAH} = \widehat{ABC} + \widehat{ACB} = 90^\circ$ suy ra $BE \perp AN$ và $BA = BN$, $AE = EN$. Tương tự $CF \perp AM$ và $CA = CM$, $AF = FM$. Do đó $FE$ là đường trung bình của $\triangle AMN$, nên:
$$FE \parallel BC, \quad \widehat{EFC} = \widehat{FCB} \qquad (10)$$

Từ đó $I, J, E, F$ nằm trên đường tròn đường kính $IJ$. Từ $IE \perp AJ$, $JF \perp AI$ và $IE$ cắt $JF$ tại $Q$ thì $AK$ chính là đường cao của $\triangle AIJ$. Suy ra $A, J, K, F, T$ nằm trên đường tròn đường kính $AJ$ và $A, I, E, K, V$ nằm trên đường tròn đường kính $AI$. Từ tính chất các góc nội tiếp (h. 2) ta có $\widehat{EAK} = \widehat{EIK}$, $\widehat{EIJ} = \widehat{EFJ}$. Từ đó và $(10)$ suy ra $\widehat{EAK} = \widehat{IAH}$. Ta có $\triangle IAV \backsim \triangle JAK$ (góc, góc) nên:
$$\frac{IV}{AI} = \frac{KJ}{AJ} \implies \frac{R_1}{KJ} = \frac{AI}{AJ} \qquad (11)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/thcs-duong-tron-noi-tiep-h2.svg' | relative_url }}" alt="Hình 2: Các đường tròn đường kính AI, AJ và IJ">
  <figcaption>Hình 2</figcaption>
</figure>

Tương tự có $\widehat{FAK} = \widehat{JAH}$ và $\triangle JAT \backsim \triangle IAK$ nên:
$$\frac{R_2}{KI} = \frac{AJ}{AI} \qquad (12)$$

Từ $(11)$ và $(12)$ có $\dfrac{R_1}{KJ} = \dfrac{KI}{R_2}$ hay:
$$R_1 \cdot R_2 = KI \cdot KJ \qquad (13)$$

Kết hợp với $(7)$ ta có:
$$KI \cdot KJ = \frac{R^2 \cdot h}{a} \qquad (14)$$

Ta có bài toán sau:

> *Cho $\triangle ABC$ vuông ở $A$ và đường cao $AH$. Gọi $Q, I, J$ là tâm đường tròn nội tiếp các tam giác $ABC, ABH, ACH$ theo thứ tự. Gọi $R$ là bán kính đường tròn nội tiếp $\triangle ABC$. Chứng minh rằng $AQ$ vuông góc với $IJ$ (tại $K$) và $KI \cdot KJ = \dfrac{R^2 \cdot AH}{BC}$.*

Ta còn có thể khai thác thêm nhiều điều thú vị nữa. Chẳng hạn $\triangle QIJ \backsim \triangle QCB$, $\triangle KEF \backsim \triangle ABC$. Mong được tiếp tục trao đổi với các bạn.
