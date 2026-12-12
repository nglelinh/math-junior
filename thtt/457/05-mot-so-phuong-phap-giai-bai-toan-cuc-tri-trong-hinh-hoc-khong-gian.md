---
layout: thtt_article
title: "Một số phương pháp giải bài toán cực trị trong hình học không gian"
slug: "05-mot-so-phuong-phap-giai-bai-toan-cuc-tri-trong-hinh-hoc-khong-gian"
section: "Diễn đàn dạy học toán"
author: "Lê Quốc Hán"
issue: 457
month: "07"
year: 2015
magazine_pages: "7–11"
pages: "7–11"
lang: vi
permalink: /thtt/457/05-mot-so-phuong-phap-giai-bai-toan-cuc-tri-trong-hinh-hoc-khong-gian/
---

*Lê Quốc Hán (GV Khoa Toán – ĐH Vinh, Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/photos/banner-ddht.webp' | relative_url }}" alt="Diễn đàn dạy học toán — THTT Số 457">
  <figcaption>Chuyên mục Diễn đàn dạy học toán</figcaption>
</figure>

Khi giải các bài toán cực trị trong hình học không gian, ta thường gặp bài toán tìm giá trị lớn nhất hay nhỏ nhất của số đo một góc, độ dài một đoạn thẳng, diện tích của một hình phẳng, thể tích các khối đa diện hay khối tròn xoay. Tạp chí TH&amp;TT đã giới thiệu một số phương pháp giải lớp toán này dựa vào *công cụ tọa độ*. Trong bài báo này, chúng tôi trình bày một số phương pháp chủ yếu sử dụng *công cụ hình học thuần túy*, có thể kết hợp với *công cụ đại số* hay *công cụ vectơ*.

### 1. Phương pháp sử dụng thuần túy các định lý hình học

Các định lý quen thuộc thường được sử dụng là: đường vuông góc ngắn hơn mọi đường xiên, mỗi cạnh tam giác nhỏ hơn tổng hai cạnh còn lại và lớn hơn hiệu của chúng, đường vuông góc chung của hai đường thẳng chéo nhau là đoạn thẳng ngắn nhất trong các đoạn thẳng có hai đầu mút nằm trên hai đường thẳng ấy, ...

**Thí dụ 1.** *Cho hình lập phương $ABCD.A'B'C'D'$ và một điểm $M$ chuyển động trên cạnh $AA'$. Mặt phẳng $(BMD')$ cắt $CC'$ tại $N$. Tìm vị trí điểm $M$ để diện tích thiết diện $BMD'N$ đạt giá trị nhỏ nhất.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $(ABB'A') \parallel (DCC'D')$ nên $BM \parallel D'N$. Tương tự, $MD' \parallel BN$. Vậy tứ giác $BMD'N$ là hình bình hành. Kẻ $MH \perp BD'$ thì

$$S_{BMD'N} = 2 \cdot S_{BMD'} = 2 \cdot \frac{1}{2} \cdot BD' \cdot MH = BD' \cdot MH.$$

Vậy $S_{BMD'N}$ đạt giá trị nhỏ nhất khi và chỉ khi $MH$ đạt giá trị nhỏ nhất, nghĩa là khi và chỉ khi $MH$ là đường vuông góc chung của $AA'$ và $BD'$ (hay $M$ là trung điểm của $AA'$ và $H$ là trung điểm của $BD'$).

*Chú ý.* Ở đây, điểm $M$ phải nằm trên đoạn thẳng $AA'$ và $N$ phải nằm trên đoạn thẳng $CC'$. Lời giải trên thỏa mãn cả hai điều kiện ấy. Tuy nhiên không phải bao giờ ta cũng gặp *may mắn* ấy. Trong một số bài toán khác, các chân đường vuông góc chung của hai đoạn thẳng lại nằm trên các đoạn thẳng ấy kéo dài. Trong một số bài toán khác, các điểm chuyển động lại phải thỏa mãn thêm một số *điều kiện bổ sung*, nên đoạn thẳng ngắn nhất chưa hẳn là đường vuông góc chung. Khi đó ta phải sử dụng kỹ thuật khác. Thí dụ sau đây minh họa cho nhận xét đó.

**Thí dụ 2.** *Cho hình lập phương $ABCD.A'B'C'D'$ và hai điểm $M, N$ lần lượt chuyển động trên các đường chéo $A'B$ và $AC$ sao cho $A'M = AN$. Tìm vị trí của $M, N$ để độ dài đoạn thẳng $MN$ đạt giá trị nhỏ nhất.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

Cuối lời giải, ta sẽ thấy rằng khi độ dài đoạn thẳng $MN$ đạt giá trị nhỏ nhất, $MN$ không phải là đường vuông góc chung của $A'B$ và $AC$ (ở đây, điều kiện ràng buộc là $A'M = AN$). Ký hiệu cạnh hình lập phương đã cho là $a$, $A'M = AN = x$ thì $0 \le x \le a\sqrt{2}$, $MB = NC = a\sqrt{2} - x$.

Trên $AB$ lấy điểm $H$ sao cho $MH \parallel AA'$ thì $\dfrac{AH}{HB} = \dfrac{A'M}{MB} = \dfrac{AN}{NC}$ nên theo định lý Thales đảo $HN \parallel BC$. Từ đó tam giác $MHN$ vuông tại $H$. Vì các tam giác $AHN$ và $BHM$ vuông cân tại $H$ nên

$$HN = \frac{AN}{\sqrt{2}} = \frac{x}{\sqrt{2}}, \quad HM = \frac{BM}{\sqrt{2}} = \frac{a\sqrt{2} - x}{\sqrt{2}}.$$

Vậy

$$MN^2 = MH^2 + NH^2 = \frac{x^2 + (a\sqrt{2} - x)^2}{2} = x^2 - a\sqrt{2}x + a^2.$$

$MN$ đạt giá trị nhỏ nhất $\Leftrightarrow x = \dfrac{a}{\sqrt{2}} \Leftrightarrow M, N$ tương ứng là trung điểm của $A'B, AC$. Khi đó $MN = BM = BN = \dfrac{a}{\sqrt{2}}$ nên $BMN$ là tam giác đều, do đó góc giữa $MN$ và $A'B$ bằng $60^\circ$. Tương tự, góc giữa $MN$ và $AC$ cũng bằng $60^\circ$.

### 2. Phương pháp thiết lập hệ thức xác định

Trong nhiều bài toán, để tìm cực trị của độ dài một đoạn thẳng, diện tích của một hình phẳng hay thể tích của một khối đa diện, trước hết ta phải thiết lập một số hệ thức liên quan đến các biến chứa trong các biểu thức biểu diễn các đại lượng nói trên. Sau đó dùng các BĐT quen thuộc (Cauchy, Bunyakovsky ...) để tìm cực trị của các biểu thức trên.

**Thí dụ 3.** *Cho hai đường thẳng $Ax, By$ chéo nhau và vuông góc với nhau có $AB = a$ là đường vuông góc chung. Hai điểm $M, N$ lần lượt chuyển động trên $Ax, By$ sao cho $MN = b$ (với $b$ là độ dài cho trước). Tìm giá trị lớn nhất của thể tích tứ diện $ABMN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

Đặt $AM = u$, $BN = v$. Vì $BN \perp AB$, $BN \perp AM$ theo giả thiết, nên $BN \perp (ABM)$. Do đó $BN \perp BM$, nên

$$V_{ABMN} = V_{N.ABM} = \frac{1}{3} S_{ABM} \cdot BN = \frac{1}{3} \cdot \frac{1}{2} \cdot AM \cdot AB \cdot BN = \frac{1}{6} auv \quad \text{(h.3)}.$$

Theo định lý Pythagore có $BM^2 = AB^2 + AM^2 = MN^2 - BN^2$ suy ra $AM^2 + BN^2 = MN^2 - AB^2 = b^2 - a^2$. Từ đó $u^2 + v^2 = b^2 - a^2$ (không đổi) nên $uv$ lớn nhất (nghĩa là $V_{ABMN}$ lớn nhất) $\Leftrightarrow u = v = \sqrt{\dfrac{b^2 - a^2}{2}}$ theo BĐT Cauchy. Vậy $\max V_{ABMN} = \dfrac{a(b^2 - a^2)}{12}$, đạt được $\Leftrightarrow AM = BN = \sqrt{\dfrac{b^2 - a^2}{2}}$.

**Thí dụ 4.** *Cho tứ diện $ABCD$ và một điểm $M$ chuyển động trong tứ diện. Các đường thẳng $AM, BM, CM, DM$ cắt các mặt $(BCD), (ADC), (ABD), (ABC)$ tại $A', B', C', D'$ tương ứng.*

*a) Xác định vị trí điểm $M$ để biểu thức $P = \dfrac{AM}{MA'} + \dfrac{BM}{MB'} + \dfrac{CM}{MC'} + \dfrac{DM}{MD'}$ đạt giá trị nhỏ nhất.*

*b) Xác định vị trí điểm $M$ để biểu thức $T = \sqrt{\dfrac{AM}{MA'}} + \sqrt{\dfrac{BM}{MB'}} + \sqrt{\dfrac{CM}{MC'}} + \sqrt{\dfrac{DM}{MD'}}$ đạt giá trị nhỏ nhất.*

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

a) Từ $\dfrac{MA'}{AA'} = \dfrac{V_{M.BCD}}{V_{A.BCD}}$; $\dfrac{MB'}{BB'} = \dfrac{V_{M.ACD}}{V_{B.ACD}}$; $\dfrac{MC'}{CC'} = \dfrac{V_{M.ABD}}{V_{C.ABD}}$; $\dfrac{MD'}{DD'} = \dfrac{V_{M.ABC}}{V_{D.ABC}}$ và $V_{M.BCD} + V_{M.ACD} + V_{M.ABD} + V_{M.ABC} = V_{ABCD}$, suy ra

$$\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'} + \frac{MD'}{DD'} = 1.$$

Theo BĐT Cauchy,

$$\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'} + \frac{DD'}{MD'} = \left(\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'} + \frac{MD'}{DD'}\right)\left(\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'} + \frac{DD'}{MD'}\right) \ge 16.$$

Từ đó

$$\frac{AM}{MA'} + \frac{BM}{MB'} + \frac{CM}{MC'} + \frac{DM}{MD'} = \frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'} + \frac{DD'}{MD'} - 4 \ge 12.$$

Do đó $\min P = 12$, đạt được khi và chỉ khi $\dfrac{MA'}{AA'} = \dfrac{MB'}{BB'} = \dfrac{MC'}{CC'} = \dfrac{MD'}{DD'} = \dfrac{1}{4}$, hay $M$ là trọng tâm của tứ diện $ABCD$.

b) Đặt $V_{MBCD} = a^2$, $V_{MACD} = b^2$, $V_{MABD} = c^2$, $V_{MABC} = d^2$. Thế thì $\dfrac{AA'}{MA'} = \dfrac{V_{ABCD}}{V_{MBCD}} = \dfrac{a^2 + b^2 + c^2 + d^2}{a^2}$.

Do đó $\dfrac{AM}{MA'} = \dfrac{b^2 + c^2 + d^2}{a^2}$. Tương tự $\dfrac{BM}{MB'} = \dfrac{a^2 + c^2 + d^2}{b^2}$; $\dfrac{CM}{MC'} = \dfrac{a^2 + b^2 + d^2}{c^2}$; $\dfrac{DM}{MD'} = \dfrac{b^2 + c^2 + a^2}{d^2}$. Mặt khác do $3(b^2 + c^2 + d^2) \ge (b + c + d)^2$ nên nhận được

$$\sqrt{\frac{AM}{MA'}} = \frac{\sqrt{b^2 + c^2 + d^2}}{a} \ge \frac{1}{\sqrt{3}} \cdot \frac{b + c + d}{a}$$

và ba BĐT tương tự. Từ đó

$$T \ge \frac{1}{\sqrt{3}}\left(\frac{b + c + d}{a} + \frac{a + c + d}{b} + \frac{a + b + d}{c} + \frac{a + b + c}{d}\right) \ge \frac{1}{\sqrt{3}} \cdot 12 = 4\sqrt{3} \quad \left(\text{vì } \frac{x}{y} + \frac{y}{x} \ge 2, \forall x, y > 0\right).$$

Vậy $\min T = 4\sqrt{3}$, đạt được khi và chỉ khi

$$a^2 = b^2 = c^2 = d^2 \Leftrightarrow V_{M.BCD} = V_{M.ACD} = V_{M.ABD} = V_{M.ABC} \left(= \frac{1}{4} V_{ABCD}\right) \Leftrightarrow \frac{MA'}{AA'} = \frac{MB'}{BB'} = \frac{MC'}{CC'} = \frac{MD'}{DD'} = \frac{1}{4},$$

hay $M$ là trọng tâm của tứ diện $ABCD$ (Bạn đọc hãy chứng minh chi tiết nhận xét này).

*Chú ý.* Một số bài toán cực trị hình học gặp trong các kỳ thi học sinh giỏi hay Vô địch toán, nhiều khi phải tự xây dựng *Một lý thuyết mới* (so với hiểu biết thông thường) mới giải được chúng.

**Thí dụ 5.** *Cho tứ diện $ABCD$. Tìm các điểm $X, Y, Z, T$ thuộc các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ sao cho tổng sau đây đạt giá trị nhỏ nhất $XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2$.*

**Lời giải.** Để giải bài toán này, cần đưa vào các khái niệm và kết quả sau:

*Định nghĩa.* Cho tứ diện $ABCD$, $M$ là trung điểm cạnh $CD$. Mặt phẳng $(MAB)$ được gọi là *mặt trung diện* xuất phát từ cạnh $AB$ của tứ diện. Một tứ diện có sáu mặt trung diện. Dễ thấy sáu mặt trung diện của tứ diện đồng quy tại trọng tâm của tứ diện.

*Định nghĩa.* Cho tứ diện $ABCD$. Gọi $(\alpha), (\beta)$ tương ứng là mặt phân giác và mặt trung diện xuất phát từ cạnh $AB$ của tứ diện. Gọi $(\gamma)$ là ảnh của $(\beta)$ qua phép đối xứng mặt $(\alpha)$. Khi đó $(\gamma)$ được gọi là *mặt đối trung* xuất phát từ cạnh $AB$ của tứ diện.

Một tứ diện có sáu mặt đối trung. Người ta đã chứng minh được rằng sáu mặt đối trung của tứ diện đồng quy tại một điểm. Điểm này được gọi là *điểm đối trọng tâm* của tứ diện.

*Định lý.* Cho tứ diện $ABCD$ và $M$ là một điểm nằm trong tứ diện. Gọi $H, I, J, K$ tương ứng là hình chiếu của $M$ xuống các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$. Khi đó các điều kiện sau tương đương:

- i) $M$ là điểm đối trọng tâm của tứ diện $ABCD$;
- ii) $\dfrac{V_{MBCD}}{S_A^2} = \dfrac{V_{MACD}}{S_B^2} = \dfrac{V_{MABD}}{S_C^2} = \dfrac{V_{MABC}}{S_D^2}$;
- iii) $M$ là trọng tâm của tứ diện $HIJK$.

Ở đây $S_A, S_B, S_C, S_D$ là kí hiệu diện tích các mặt $(BCD), (CDA), (DAB), (ABC)$ của tứ diện $ABCD$. (Bạn đọc hãy chứng minh kết quả này).

Bây giờ ta trở lại Thí dụ 5. Gọi $G$ là trọng tâm của tứ diện $XYZT$ (h.5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

Khi đó $GX \cdot S_A + GY \cdot S_B + GZ \cdot S_C + GT \cdot S_D \ge 3V_{ABCD}$.

Theo BĐT Bunyakovsky, có

$$(GX^2 + GY^2 + GZ^2 + GT^2)(S_A^2 + S_B^2 + S_C^2 + S_D^2) \ge 9V_{ABCD}^2.$$

Chú ý rằng, vì $G$ là trọng tâm của tứ diện $XYZT$ nên $XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2 = 4(GX^2 + GY^2 + GZ^2 + GT^2)$. Từ đó

$$XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2 \ge \frac{36V_{ABCD}^2}{S_A^2 + S_B^2 + S_C^2 + S_D^2}.$$

Đẳng thức xảy ra $\Leftrightarrow G$ nằm trong tứ diện $ABCD$ sao cho $GX, GY, GZ, GT$ tương ứng vuông góc với các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ và $\dfrac{GX}{S_A} = \dfrac{GY}{S_B} = \dfrac{GZ}{S_C} = \dfrac{GT}{S_D}$ $\Leftrightarrow G$ nằm trong tứ diện $ABCD$ sao cho $GX, GY, GZ, GT$ tương ứng vuông góc với các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ và $\dfrac{V_{GBCD}}{S_A^2} = \dfrac{V_{GCDA}}{S_B^2} = \dfrac{V_{GDAB}}{S_C^2} = \dfrac{V_{GABC}}{S_D^2}$ $\Leftrightarrow GX, GY, GZ, GT$ tương ứng vuông góc với các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ và $G$ là điểm đối trọng tâm của tứ diện $ABCD$ $\Leftrightarrow X, Y, Z, T$ tương ứng là hình chiếu vuông góc của điểm đối trọng tâm của tứ diện $ABCD$ lên các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ (\*). Vậy tổng $XY^2 + XZ^2 + XT^2 + YZ^2 + YT^2 + ZT^2$ nhỏ nhất khi và chỉ khi $X, Y, Z, T$ thỏa mãn (\*) và giá trị nhỏ nhất đó bằng $\dfrac{36V_{ABCD}^2}{S_A^2 + S_B^2 + S_C^2 + S_D^2}$.

### 3. Phương pháp vectơ

Một số bài toán cực trị hình học được giải gọn hơn nếu ta biết sử dụng công cụ vectơ thích hợp. Ngoài những kiến thức quen thuộc đã học ở bậc THPT, bạn đọc cần biết thêm khái niệm và các tính chất của trọng tâm một hệ điểm, công thức Lagrange – Jacobi, tâm tỉ cự của một hệ điểm, Định lý "Con nhím" cho khối tứ diện...

*Định nghĩa.* Giả sử $A_1, A_2, \dots, A_m$ là một hệ $m$ điểm sắp xếp tùy ý trong không gian không phân biệt thứ tự. Điểm $G$ được gọi là *trọng tâm* của hệ điểm trên nếu $\displaystyle\sum_{i=1}^{m} \overrightarrow{GA_i} = \vec{0}$.

Dễ thấy trọng tâm của một hệ điểm luôn tồn tại và duy nhất. Hơn nữa nếu $G$ là trọng tâm của hệ điểm $A_1, A_2, \dots, A_m$ thì với mọi điểm $M$ trong không gian, có $\overrightarrow{MG} = \dfrac{1}{m}\displaystyle\sum_{i=1}^{m} \overrightarrow{MA_i}$.

*Định lý (Công thức Lagrange – Jacobi).* Giả sử $G$ là trọng tâm của hệ điểm $A_1, A_2, \dots, A_m$ và $M$ là một điểm tùy ý trong không gian. Thế thì

$$MG^2 = \frac{1}{m}\sum_{i=1}^{m} MA_i^2 - \frac{1}{m^2}\sum_{1 \le i < j \le m} A_iA_j^2.$$

**Thí dụ 6.** *Cho tứ diện $SABC$ với $SA = SB = SC = 1$. Một mặt phẳng $(\alpha)$ thay đổi luôn đi qua trọng tâm $G$ của tứ diện, cắt $SA, SB, SC$ tương ứng tại $D, E, F$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{SD \cdot SE} + \frac{1}{SE \cdot SF} + \frac{1}{SF \cdot SD}.$$

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-05-h6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 6 và 7">
  <figcaption>Hình 6</figcaption>
</figure>

Vì $G$ là trọng tâm của tứ diện $SABC$ nên đường thẳng $SG$ đi qua trọng tâm $S'$ của tam giác $ABC$ và có hệ thức

$$\overrightarrow{SG} = \frac{3}{4}\overrightarrow{SS'} = \frac{1}{4}\left(\overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC}\right).$$

Từ đó $4\overrightarrow{SG} = \dfrac{SA}{SD}\overrightarrow{SD} + \dfrac{SB}{SE}\overrightarrow{SE} + \dfrac{SC}{SF}\overrightarrow{SF} \Leftrightarrow 4\overrightarrow{SG} = \dfrac{1}{SD}\overrightarrow{SD} + \dfrac{1}{SE}\overrightarrow{SE} + \dfrac{1}{SF}\overrightarrow{SF}$.

Lại vì bốn điểm $D, E, F, G$ đồng phẳng nên

$$\frac{1}{4SD} + \frac{1}{4SE} + \frac{1}{4SF} = 1.$$

Từ đó suy ra $\dfrac{1}{SD \cdot SE} + \dfrac{1}{SE \cdot SF} + \dfrac{1}{SF \cdot SD} \le \dfrac{1}{3}\left(\dfrac{1}{SD} + \dfrac{1}{SE} + \dfrac{1}{SF}\right)^2 = \dfrac{16}{3}$. Do đó $\max P = \dfrac{16}{3}$, đạt được khi và chỉ khi $SD = SE = SF = \dfrac{3}{4}$, nghĩa là khi và chỉ khi mặt phẳng $(DEF)$ đi qua $G$ và song song với mặt phẳng $(ABC)$. *(Ghi chú: bản in ghi nhầm $\min P = \frac{16}{3}$, đúng phải là $\max P = \frac{16}{3}$.)*

**Thí dụ 7.** *Cho tứ diện $SABC$ với $SA = a, SB = b, SC = c$. Một mặt phẳng $(\alpha)$ thay đổi luôn đi qua trọng tâm $G$ của tứ diện, cắt $SA, SB, SC$ tương ứng tại $D, E, F$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{SD^2} + \dfrac{1}{SE^2} + \dfrac{1}{SF^2}$.*

**Lời giải.** (h.6) Lập luận tương tự thí dụ 6 nhận được hệ thức $\dfrac{SA}{SD} + \dfrac{SB}{SE} + \dfrac{SC}{SF} = 4$ hay $\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = 4$ trong đó $x = SD, y = SE, z = SF$, $0 \le x \le a$, $0 \le y \le b$, $0 \le z \le c$ (1). Theo BĐT Bunyakovsky,

$$16 = \left(a \cdot \frac{1}{x} + b \cdot \frac{1}{y} + c \cdot \frac{1}{z}\right)^2 \le (a^2 + b^2 + c^2)\left(\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2}\right).$$

Từ đó $\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2} \ge \dfrac{16}{a^2 + b^2 + c^2}$. Đẳng thức xảy ra khi và chỉ khi $a : b : c = \dfrac{1}{x} : \dfrac{1}{y} : \dfrac{1}{z}$ và $\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = 4$, nghĩa là khi và chỉ khi

$$x = \frac{a^2 + b^2 + c^2}{4a}, \quad y = \frac{a^2 + b^2 + c^2}{4b}, \quad z = \frac{a^2 + b^2 + c^2}{4c} \tag{2}$$

thỏa mãn điều kiện (1). Vậy giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{SD^2} + \dfrac{1}{SE^2} + \dfrac{1}{SF^2}$ là $\dfrac{16}{a^2 + b^2 + c^2}$, đạt được $\Leftrightarrow x, y, z$ xác định bởi (2).

### BÀI TẬP

**1.** Cho hình lập phương $ABCD.A'B'C'D'$. Hai điểm $M, N$ chuyển động trên $AB$ và $DD'$ sao cho $AM = DN$.

a) Chứng minh các đường thẳng $MN$ luôn song song với một mặt phẳng cố định.

b) Xác định vị trí của $M, N$ để đoạn thẳng $MN$ có độ dài nhỏ nhất.

**2.** Cho tứ diện $ABCD$ và một điểm $M$ chuyển động trong tứ diện. Các đường thẳng $AM, BM, CM, DM$ cắt các mặt đối diện của tứ diện lần lượt tại $A', B', C', D'$. Tìm giá trị nhỏ nhất của biểu thức

$$\left(\frac{MA}{AA'}\right)^2 + \left(\frac{MB}{BB'}\right)^2 + \left(\frac{MC}{CC'}\right)^2 + \left(\frac{MD}{DD'}\right)^2.$$

**3.** Cho tứ diện $ABCD$ và một điểm $M$ chuyển động trong mặt $(BCD)$. Xác định vị trí $M$ để tổng các bình phương khoảng cách từ $M$ đến ba mặt còn lại đạt giá trị nhỏ nhất.

**4.** Cho hai đường thẳng $Ax, By$ chéo nhau có $AB = a$ là đường vuông góc chung. Hai điểm $M, N$ chuyển động trên $Ax, By$ tương ứng sao cho $AM + BN = MN$.

a) Chứng minh thể tích của tứ diện $ABMN$ không đổi.

b) Xác định vị trí $M, N$ để đoạn thẳng $MN$ có độ dài nhỏ nhất.

c) Xác định vị trí $M, N$ để diện tích toàn phần của tứ diện $ABMN$ đạt giá trị nhỏ nhất.

**5.** Trong không gian cho đường thẳng $d: \dfrac{x + 1}{1} = \dfrac{y - 1}{2} = \dfrac{z - 3}{-2}$ và mặt phẳng $(\alpha): 2x - 2y + z - 3 = 0$ cắt nhau tại $A$. Trên $d$ lấy một điểm $B$ cố định sao cho $AB = a$. Xét tỷ số $\dfrac{AM + AB}{BM}$ với $M$ chuyển động trên $(\alpha)$. Chứng minh rằng tồn tại một vị trí $M$ sao cho tỷ số đó đạt giá trị lớn nhất và tìm giá trị lớn nhất ấy.

**6\*.** Cho tứ diện đều $ABCD$. Tìm các điểm $X, Y, Z, T$ thuộc các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ sao cho tổng độ dài các cạnh của tứ diện $XYZT$ đạt giá trị nhỏ nhất.

**7\*.** Cho tứ diện $ABCD$ sao cho các cạnh $AB, BC, CA$ đều nhỏ hơn các cạnh $DA, DB, DC$. Tìm giá trị lớn nhất và nhỏ nhất của $PD$, trong đó điểm $P$ thỏa mãn điều kiện $PD^2 = PA^2 + PB^2 + PC^2$.

**8\*.** Cho tứ diện $ABCD$ vuông ở $D$. Gọi $\alpha, \beta, \gamma$ tương ứng là góc giữa đường cao $DH$ với các cạnh $DA, DB, DC$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{x + y}{z^2} + \dfrac{y + z}{x^2} + \dfrac{z + x}{y^2}$ trong đó $x = \cos\alpha, y = \cos\beta, z = \cos\gamma$.

**9\*.** Xét các tứ diện $A_1A_2A_3A_4$ cùng ngoại tiếp một mặt cầu cho trước. Mỗi tiếp diện của mặt cầu, song song với một mặt của tứ diện này, cắt ra khỏi tứ diện đó một tứ diện nhỏ. Gọi $v_i$ ($i = 1, 2, 3, 4$) là thể tích của khối tứ diện nhỏ có đỉnh $A_i$ và $V$ là thể tích của tứ diện $A_1A_2A_3A_4$. Tìm giá trị nhỏ nhất của $\dfrac{v_1 + v_2 + v_3 + v_4}{V}$ và xác định những tứ diện $A_1A_2A_3A_4$ như thế.

**10\*.** Cho tứ diện $ABCD$. Lấy một điểm $Q$ nằm trong tứ diện. Gọi $Q'$ là điểm đối xứng với $Q$ qua mặt phẳng $(BCD)$. Qua $Q'$ dựng mặt phẳng song song với mặt phẳng $(BCD)$, mặt phẳng này cắt các đường thẳng $AB, AC, AD$ tương ứng tại $A_1, B_1, C_1$ tạo thành hình chóp cụt $BCDB_1C_1D_1$. Bằng cách lấy điểm đối xứng với $Q$ qua một mặt còn lại của tứ diện rồi dựng các mặt phẳng song song tương tự như trên, ta được ba hình chóp cụt nữa. Hãy xác định vị trí điểm $Q$ để tổng các thể tích của bốn chóp cụt tạo thành đạt giá trị nhỏ nhất.
