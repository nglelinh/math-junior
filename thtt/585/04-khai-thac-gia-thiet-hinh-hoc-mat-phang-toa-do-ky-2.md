---
layout: thtt_article
title: "Khai thác giả thiết hình học để giải một số bài toán trong mặt phẳng tọa độ (Kỳ 2)"
slug: "khai-thac-gia-thiet-hinh-hoc-mat-phang-toa-do-ky-2"
section: "Diễn đàn Dạy học Toán"
author: "Dương Đình Dũng (GV THPT Triệu Sơn 4, Thanh Hóa)"
issue: 585
month: 3
year: 2026
magazine_pages: "14–19"
pages: "14–19"
lang: vi
permalink: /thtt/585/khai-thac-gia-thiet-hinh-hoc-mat-phang-toa-do-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học Toán">
</figure>
*(Tiếp theo Kỳ 1)*

**Thí dụ 8.** *Trong hệ trục tọa độ $$Oxy$$, cho tam giác $$ABC$$ vuông tại $$A$$, đỉnh $$C(-4; 1)$$, $$d$$ là đường phân giác trong của góc $$A$$ có phương trình $$x + y - 5 = 0$$. Viết phương trình đường thẳng $$BC$$, biết diện tích tam giác $$ABC$$ bằng $24$ và tọa độ đỉnh $$A$$ có hoành độ dương.*

**Lời giải.** Gọi $$D$$ là điểm đối xứng với điểm $$C$$ qua đường thẳng $$d$$, tìm được $$D(4; 9)$$. Gọi $$A$$ là giao điểm của đường thẳng $$d$$ và đường tròn đường kính $$CD$$, có hoành độ dương nên ta tìm được $$A(4; 1)$$. Cạnh $$AB$$ đi qua $$A$$ và $$D$$ nên có phương trình $$x - 4 = 0$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig01.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8 — Đường tròn đường kính CD và phân giác d">
</figure>

Ta có $$AC = 8$$ và $$AB = \dfrac{2 S_{\triangle ABC}}{AC} = 6$$.

Gọi $$B(4; y)$$, từ $$AB = 6$$ ta tìm được $$B(4; 7)$$ hoặc $$B(4; -5)$$. Do $$d$$ là đường phân giác trong của góc $$A$$ nên $$\overrightarrow{AB}, \overrightarrow{AD}$$ cùng hướng. Suy ra $$B(4; 7)$$.

---

**Thí dụ 9.** *Trong mặt phẳng $$Oxy$$, cho đường tròn $$(C)$$ tâm $$I$$ có hoành độ dương. Đường tròn $$(C)$$ đi qua điểm $$A(-2; 3)$$ và tiếp xúc với đường thẳng $$d_1: x + y + 4 = 0$$ tại điểm $$B$$. Đường tròn $$(C)$$ cắt đường thẳng $$(d_2): 3x + 4y - 16 = 0$$ tại hai điểm $$C$$ và $$D$$ sao cho tứ giác $ABCD$ là hình thang có hai đáy là $$AD$$ và $$BC$$, hai đường chéo $$AC, BD$$ vuông góc với nhau. Tìm tọa độ các điểm $$B, C, D$$.*

**Lời giải.** Do hình thang $ABCD$ nội tiếp đường tròn tâm $$I$$ nên $ABCD$ là hình thang cân. Mặt khác, $$AC \perp BD$$ tại $$P$$ nên $$\triangle PBC$$ vuông cân tại $$P$$, do đó $$\widehat{ACB} = 45^\circ$$, suy ra $$\widehat{AIB} = 90^\circ$$ hay $$AI \parallel d_1$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9 — Hình thang cân nội tiếp đường tròn tâm I">
</figure>

Đường tròn tâm $$I$$ có bán kính:

$$R = AK = d(A, d_1) = \frac{5}{\sqrt{2}}.$$

Đường thẳng $$AI$$ có phương trình $$x + y - 1 = 0$$, đặt $$I(a; 1 - a)$$. Theo giả thiết ta có:

$$AI = \frac{5}{\sqrt{2}} \Leftrightarrow \left[\begin{aligned} &a = \frac{1}{2} \\ &a = -\frac{9}{2} \end{aligned}\right.$$

Do $$I$$ có hoành độ dương nên $$I\left(\dfrac{1}{2}; \dfrac{1}{2}\right)$$. Vậy phương trình đường tròn tâm $$I$$ là:

$$\left(x - \frac{1}{2}\right)^2 + \left(y - \frac{1}{2}\right)^2 = \frac{25}{2}.$$

Xét hệ phương trình:

$$\begin{cases} \left(x - \dfrac{1}{2}\right)^2 + \left(y - \dfrac{1}{2}\right)^2 = \dfrac{25}{2} \\ 3x + 4y - 16 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ y = 4 \end{cases} \text{ hoặc } \begin{cases} x = 4 \\ y = 1 \end{cases}$$

Vì $$B$$ là hình chiếu của $$I$$ lên đường thẳng $$d_1$$ nên $$B(-2; -2)$$ và do $$AD \parallel BC$$ nên $$C(4; 1)$$, $$D(0; 4)$$.

*Nhận xét.* Mấu chốt bài toán là chứng minh được $$AI \parallel d_1$$ bằng cách sử dụng tính chất hình thang nội tiếp, mối quan hệ giữa góc nội tiếp và góc ở tâm cùng chắn một cung. Khi đó ta dễ dàng suy ra bán kính đường tròn tâm $$I$$ và bài toán được giải quyết.

---

**Thí dụ 10.** *Trong mặt phẳng $$Oxy$$, cho tam giác nhọn $$ABC$$. Đường thẳng chứa trung tuyến kẻ từ $$A$$ và đường thẳng $$BC$$ lần lượt có phương trình là $$3x + 5y - 8 = 0$$ và $$x - y - 4 = 0$$. Đường thẳng qua $$A$$ vuông góc với $$BC$$ cắt đường tròn ngoại tiếp tam giác $$ABC$$ tại điểm thứ hai là $$D(4; -2)$$. Viết phương trình các đường thẳng $$AB, AC$$ biết rằng hoành độ của điểm $$B$$ không lớn hơn $3$.*

**Phân tích.** Từ giả thiết $$\Rightarrow$$ phương trình đường thẳng $$AH \Rightarrow$$ điểm $$A$$ và điểm $$K = AH \cap BC$$ là trung điểm đoạn $$HD \Rightarrow$$ điểm $$H \Rightarrow$$ điểm $$A'$$ đối xứng với điểm $$H$$ qua điểm $$M$$ là trung điểm đoạn thẳng $$BC$$ ($$M = AM \cap BC$$) và $$AA'$$ là đường kính $$\Rightarrow$$ tâm $$I \Rightarrow$$ đường tròn $$(C)$$ ngoại tiếp $$\triangle ABC$$. Khi đó, đường tròn $$(C)$$ cắt $$BC$$ tại $$B, C \Rightarrow$$ phương trình đường thẳng $$AB, AC$$.

**Lời giải.** Gọi $$M$$ là trung điểm cạnh $$BC$$. Đường thẳng $$AH$$ đi qua $$D$$ và vuông góc với cạnh $$BC$$ nên có phương trình $$x + y - 2 = 0$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 10 — Trực tâm H và đường kính AA' của đường tròn ngoại tiếp tam giác ABC">
</figure>

Ta có $$AH \cap AM = A(1; 1)$$ và $$AH \cap BC = K(3; -1)$$.

Theo kết quả iii) thì $$K$$ là trung điểm của đoạn thẳng $$HD$$ nên $$H(2; 0)$$, $$AM \cap BC = M\left(\dfrac{7}{2}; -\dfrac{1}{2}\right)$$ là trung điểm của đoạn thẳng $$BC$$.

Gọi điểm $$A'$$ đối xứng với điểm $$H$$ qua điểm $$M$$ nên $$A'(5; -1)$$ và $$AA'$$ là đường kính của đường tròn $$(C)$$ (theo kết quả i)). Suy ra tâm $$I(3; 0)$$ và bán kính $$R = IA = \sqrt{5}$$, vậy đường tròn $$(C)$$ có phương trình là $$(x - 3)^2 + y^2 = 5$$.

Do đường tròn $$(C)$$ cắt đường thẳng $$BC$$ tại hai điểm $$B, C$$ và hoành độ điểm $$B$$ không lớn hơn $3$ nên $$B(2; -2)$$, $$C(5; 1)$$.

Vậy phương trình đường thẳng $$AB$$ là $$3x + y - 4 = 0$$ và đường thẳng $$AC$$ là $$y - 1 = 0$$.

*Nhận xét.* Sau khi tìm được trung điểm $$M$$ của đoạn thẳng $$BC$$ ta có thể gọi $$B(b; b - 4)$$, $$C(7 - b; 3 - b)$$ và sử dụng điều kiện $$\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$$ (hoặc $$\overrightarrow{BH} \cdot \overrightarrow{AC} = 0$$) để suy ra $$b = 2$$ ($$b \le 3$$) $$\Rightarrow B(2; -2), C(5; 1) \Rightarrow AB: 3x + y - 4 = 0$$ và $$AC: y - 1 = 0$$.

---

**Thí dụ 11.** *Trong mặt phẳng với hệ trục tọa độ $$Oxy$$ cho tam giác $$ABC$$ có $$A(1; 4)$$, tiếp tuyến tại $$A$$ của đường tròn ngoại tiếp tam giác $$ABC$$ cắt $$BC$$ tại $$D$$, đường phân giác trong của góc $$ADB$$ có phương trình $$x - y + 2 = 0$$, điểm $$M(-4; 1)$$ thuộc cạnh $$AC$$. Viết phương trình đường thẳng $$AB$$.*

**Lời giải.** Gọi $$AI$$ là phân giác trong của $$\widehat{BAC}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig04.svg' | relative_url }}" alt="Hình vẽ Thí dụ 11 — Tiếp tuyến tại A cắt BC tại D và phân giác DE vuông góc AI">
</figure>

Ta có $$\widehat{AID} = \widehat{ABC} + \widehat{BAI}$$ và $$\widehat{IAD} = \widehat{CAD} + \widehat{CAI}$$. Mà $$\widehat{BAI} = \widehat{CAI}$$, $$\widehat{ABC} = \widehat{CAD}$$ nên $$\widehat{AID} = \widehat{IAD}$$.

Suy ra $$\triangle DAI$$ cân tại $$D$$ nên $$DE \perp AI$$. Vậy phương trình đường thẳng $$AI$$ là $$x + y - 5 = 0$$.

Gọi $$M'$$ là điểm đối xứng của điểm $$M$$ qua đường thẳng $$AI$$, khi đó phương trình đường thẳng $$MM'$$ là $$x - y + 5 = 0$$.

Gọi $$K = AI \cap MM'$$ nên $$K(0; 5)$$ và $$M'(4; 9)$$. Vậy phương trình đường thẳng $$AB$$ đi qua $$A$$ và $$M'$$ là $$5x - 3y + 7 = 0$$.

*Nhận xét.* Mấu chốt của bài toán này là chứng minh $$DE \perp AI$$ bằng cách chứng minh tam giác $$ADI$$ cân tại $$D$$ có $$DE$$ là đường phân giác góc $$ADI$$.

---

**Thí dụ 12.** *Trong mặt phẳng tọa độ $$Oxy$$, cho tam giác $$OAB$$ có các đỉnh $$A$$ và $$B$$ thuộc đường thẳng $$\Delta: 4x + 3y - 12 = 0$$ và điểm $$K(6; 6)$$ là tâm đường tròn bàng tiếp góc $$O$$. Gọi $$C$$ là điểm nằm trên $$\Delta$$ sao cho $$AC = AO$$ và các điểm $$C, B$$ nằm khác phía nhau so với điểm $$A$$. Biết điểm $$C$$ có hoành độ bằng $$\dfrac{24}{5}$$, tìm tọa độ các đỉnh $$A, B$$.*

**Lời giải.**

*Cách 1.* Trên $$\Delta$$ lấy điểm $$D$$ sao cho $$BO = DO$$ và $$D, A$$ nằm khác phía so với $$B$$. Gọi $$E = AK \cap OC$$, $$F = BK \cap OD$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig05.svg' | relative_url }}" alt="Hình vẽ Thí dụ 12 Cách 1 — Đường tròn bàng tiếp tâm K góc O">
</figure>

Do $$K$$ là tâm đường tròn bàng tiếp cạnh $$AB$$ nên $$KE$$ là đường phân giác góc $$\widehat{OAC}$$. Tam giác $$OAC$$ cân tại $$A$$ nên $$KE$$ là đường trung trực của đoạn thẳng $$OC$$. Do đó ta có $$A = KE \cap \Delta$$.

Vì $$C$$ thuộc đường thẳng $$\Delta$$ và có hoành độ bằng $$\dfrac{24}{5}$$ nên $$C\left(\dfrac{24}{5}; -\dfrac{12}{5}\right)$$ và trung điểm $$E\left(\dfrac{12}{5}; -\dfrac{6}{5}\right)$$. Do đó $$CO$$ có phương trình là $$x + 2y = 0$$, suy ra đường thẳng $$KE$$ có phương trình là $$2x - y - 6 = 0$$. Do vậy $$KE \cap \Delta = A(3; 0)$$.

Tương tự ta có $$KF$$ là đường trung trực của đoạn $$OD$$, do vậy tam giác $$KOD$$ cân tại $$K$$. Hạ $$KH \perp CD$$ thì $$H$$ là trung điểm đoạn $$CD$$. $$KH$$ qua $$K$$ và vuông góc với $$\Delta$$ nên đường thẳng $$KH$$ có phương trình là $$3x - 4y + 6 = 0$$ và:

$$KH \cap \Delta = H\left(\frac{6}{5}; \frac{12}{5}\right) \Rightarrow D\left(-\frac{12}{5}; \frac{36}{5}\right).$$

Suy ra trung điểm của đoạn thẳng $$OD$$ là $$F\left(-\dfrac{6}{5}; \dfrac{18}{5}\right)$$ và đường thẳng $$OD$$ có phương trình là $$3x + y = 0$$, suy ra đường thẳng $$KF$$ có phương trình $$x - 3y + 12 = 0$$. Do vậy $$KF \cap \Delta = B(0; 4)$$.

*Cách 2.* Vì $$C \in \Delta$$ và có hoành độ bằng $$\dfrac{24}{5}$$ nên $$C\left(\dfrac{24}{5}; -\dfrac{12}{5}\right)$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig06.svg' | relative_url }}" alt="Hình vẽ Thí dụ 12 Cách 2 — Tiếp tuyến từ O tới đường tròn bàng tiếp tâm K">
</figure>

Do $$(K)$$ là đường tròn bàng tiếp cạnh $$AB$$ nên có bán kính $$R = d(K, AB) = 6$$. Do $$OA, OB$$ tiếp xúc với $$(K)$$ nên $$OA, OB$$ là các tiếp tuyến với $$(K)$$ kẻ từ $$O$$.

Gọi $$d$$ là đường thẳng qua $$O$$ và nhận $$\vec{n}(a; b)$$ là vectơ pháp tuyến thì phương trình đường thẳng $$d$$ có dạng $$ax + by = 0$$ ($$a^2 + b^2 > 0$$). Khi đó:

$$d \text{ tiếp xúc với } (K) \Leftrightarrow d(K, d) = 6 \Leftrightarrow \frac{\lvert 6a + 6b \rvert}{\sqrt{a^2 + b^2}} = 6 \Leftrightarrow ab = 0.$$

Do đó hai tiếp tuyến từ $$O$$ có phương trình là $$x = 0$$ và $$y = 0$$, và $$A, B$$ có tọa độ là nghiệm của hệ:

$$\begin{cases} 4x + 3y - 12 = 0 \\ \left[\begin{aligned} &x = 0 \\ &y = 0 \end{aligned}\right. \end{cases} \Leftrightarrow \left[\begin{aligned} &(x; y) = (0; 4) \\ &(x; y) = (3; 0) \end{aligned}\right.$$

Giả sử ta chọn $$A(3; 0)$$ và $$B(0; 4)$$ thì $$\overrightarrow{AC} = -\dfrac{3}{5}\overrightarrow{AB}$$ nên $$C, B$$ nằm khác phía so với $$A$$. Vậy $$A(3; 0)$$ và $$B(0; 4)$$. Ngoài ra ta còn có thể tìm được $$C\left(\dfrac{24}{5}; -\dfrac{12}{5}\right)$$ và gọi $$A(-3t; 4t + 4) \in AB$$, từ $$AC = AO$$ suy ra $$t = -1$$ hay $$A(3; 0)$$, sau đó tìm $$B$$ như cách 1.

*Lời bình.* Đây là một bài khá hay, khai thác khái niệm đường tròn bàng tiếp của tam giác (đã học ở cấp THCS nhưng ít bài tập trong mặt phẳng tọa độ), đồng thời có thể tiếp cận theo hướng xem ba cạnh là ba tiếp tuyến của đường tròn để khai thác điều kiện tiếp xúc.

---

**Thí dụ 13.** *Trong mặt phẳng tọa độ $$Oxy$$, cho tam giác $$ABC$$ nội tiếp đường tròn tâm $$I(3; 5)$$ và ngoại tiếp đường tròn tâm $$K(1; 4)$$. Đường tròn bàng tiếp cạnh $$BC$$ có tâm là $$F(11; 14)$$. Viết phương trình đường thẳng $$BC$$ và đường cao đi qua đỉnh $$A$$ của tam giác $$ABC$$.*

**Lời giải.** Ta có $$F$$ là giao điểm của đường phân giác trong góc $$A$$ với các đường phân giác ngoài của các góc $$B$$ và $$C$$, suy ra $$BK \perp BF, CK \perp CF$$, do đó tứ giác $BKCF$ nội tiếp đường tròn đường kính $$FK$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig07.svg' | relative_url }}" alt="Hình vẽ Thí dụ 13 — Tâm nội tiếp K, tâm bàng tiếp F và điểm D trên (I)">
</figure>

Giả sử $$AK \cap (I) = D$$, khi đó $$\widehat{CKD} = \widehat{CAD} + \widehat{ACK} = \widehat{BCD} + \widehat{BCK} = \widehat{KCD}$$. Suy ra $$\triangle KCD$$ cân tại $$D$$ nên $$DK = DC = DB$$, tức $$D$$ là tâm đường tròn ngoại tiếp tứ giác $BKCF$ và là trung điểm của đoạn $$FK$$, nên $$D(6; 9)$$.

Ta có $$ID = 5$$ suy ra đường tròn $$(C_1)$$ tâm $$I$$ là $$(x - 3)^2 + (y - 5)^2 = 25$$. Mặt khác $$DK^2 = 50$$ nên đường tròn $$(C_2)$$ tâm $$D$$ ngoại tiếp tứ giác $BKCF$ là $$(x - 6)^2 + (y - 9)^2 = 50$$.

Do $$(C_1)$$ cắt $$(C_2)$$ tại $$B, C$$ nên đường thẳng $$BC$$ là trục đẳng phương $$3x + 4y - 29 = 0$$.

---

**Thí dụ 14.** *Trong mặt phẳng tọa độ $$Oxy$$, cho tam giác $$ABC$$ nhọn có đỉnh $$A(-1; 4)$$ và trực tâm $$H$$. Đường thẳng $$AH$$ cắt cạnh $$BC$$ tại $$M$$, đường thẳng $$CH$$ cắt cạnh $$AB$$ tại $$N$$. Tâm đường tròn ngoại tiếp tam giác $$HMN$$ là $$I(2; 0)$$. Đường thẳng $$BC$$ đi qua điểm $$P(1; -2)$$. Tìm tọa độ các đỉnh $$B, C$$ biết $$B$$ thuộc đường thẳng $$d: x + 2y - 2 = 0$$.*

**Lời giải.** Ta có $$\widehat{HNB} = \widehat{HMB} = 90^\circ$$ nên tứ giác $BMHN$ nội tiếp đường tròn đường kính $$BH$$, cũng chính là đường tròn tâm $$I$$. Suy ra $$I$$ là trung điểm đoạn $$BH$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig08.svg' | relative_url }}" alt="Hình vẽ Thí dụ 14 — Đường tròn đường kính BH tâm I">
</figure>

Gọi $$B(2 - 2b; b) \in d$$ thì $$H(2b + 2; -b)$$. Ta có $$\overrightarrow{AH} = (2b + 3; -b - 4)$$ và $$\overrightarrow{BP} = (2b - 1; -b - 2)$$. Do $$AH \perp BC$$ nên:

$$\overrightarrow{AH} \cdot \overrightarrow{BP} = 0 \Leftrightarrow (2b + 3)(2b - 1) + (b + 4)(b + 2) = 0 \Leftrightarrow (b + 1)^2 = 0 \Leftrightarrow b = -1.$$

Suy ra $$B(4; -1)$$ và $$H(0; 1)$$. Đường thẳng $$BC$$ qua $$B, P$$ có phương trình $$x - 3y - 7 = 0$$. Đường thẳng $$AC$$ qua $$A$$ và vuông góc $$BH$$ có phương trình $$2x - y + 6 = 0$$, do đó $$C(-5; -4)$$.

Vậy $$B(4; -1), C(-5; -4)$$.

---

**Thí dụ 15.** *Cho tam giác nhọn $$ABC$$, lấy điểm $$E$$ thuộc cạnh $$BC$$ sao cho $$\triangle ABE$$ cân tại $$E$$. Đường tròn ngoại tiếp $$\triangle ACE$$ cắt $$AB$$ tại $$D$$. Tìm tọa độ các đỉnh của $$\triangle ABC$$ biết đường tròn ngoại tiếp $$\triangle BDE$$ có phương trình $$(x - 4)^2 + (y - 3)^2 = 5$$, trung điểm cạnh $$AC$$ là điểm $$I$$ thuộc đường thẳng $$d: x - y - 3 = 0$$ có hoành độ lớn hơn $4$, đỉnh $$A$$ thuộc $$d': y = 0{,}5x + 3$$ và $$DE = \sqrt{10}$$.*

**Lời giải.** Gọi $$(C_1)$$ là đường tròn ngoại tiếp $$\triangle BDE$$, tâm $$J(4; 3)$$, bán kính $$R = \sqrt{5}$$.

Trong $$\triangle BDE$$, $$\dfrac{DE}{\sin\widehat{DBE}} = 2R \Rightarrow \sin\widehat{DBE} = \dfrac{\sqrt{10}}{2\sqrt{5}} = \dfrac{\sqrt{2}}{2} \Rightarrow \widehat{DBE} = 45^\circ$$, suy ra $$\triangle ABE$$ vuông cân tại $$E$$ và đường tròn $$(C_2)$$ ngoại tiếp $$\triangle ACE$$ có đường kính $$AC$$, tâm $$I$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig09.svg' | relative_url }}" alt="Hình vẽ Thí dụ 15 — Hai đường tròn (J) và (I) trực giao tại D, E">
</figure>

Tứ giác $ADEC$ nội tiếp $$(C_2)$$ tâm $$I$$ nên:

$$\widehat{IDE} = \widehat{IDC} + \widehat{CDE} = \widehat{ICD} + \widehat{EAC} = 90^\circ - \widehat{BAC} + 90^\circ - \widehat{BCA} = \widehat{ABC} = 45^\circ.$$

Suy ra $$ID, IE$$ là tiếp tuyến của $$(C_1)$$. Do $$I \in d$$ đặt $$I(a; a - 3)$$. Ta có $$2S_{\triangle DIJ} = IJ \cdot \dfrac{DE}{2} = DI \cdot DJ \Rightarrow DI = \dfrac{\sqrt{2}}{2}IJ$$.

Tam giác $$DIJ$$ vuông tại $$D$$ nên $$IJ^2 = DI^2 + DJ^2 = \dfrac{1}{2}IJ^2 + 5 \Rightarrow IJ = \sqrt{10}$$. Từ $$(a - 4)^2 + (a - 6)^2 = 10$$ và $$a > 4$$ suy ra $$a = 7$$, tức $$I(7; 4)$$.

Đặt $$A(2m; m + 3) \in d'$$. Ta có $$IA^2 = ID^2 = 5 \Leftrightarrow (2m - 7)^2 + (m - 1)^2 = 5 \Leftrightarrow m = 3 \Rightarrow A(6; 6)$$. Đối xứng $$A$$ qua $$I$$ được $$C(8; 2)$$. Giao điểm của $$IJ$$ và $$(C_1)$$ cho $$D(5; 5), E(6; 2)$$; giao điểm của $$AD, EC$$ cho $$B(2; 2)$$. Vậy $$A(6; 6), B(2; 2), C(8; 2)$$.

---

**Thí dụ 16.** *Cho tam giác $$ABC$$ có góc $$A$$ không tù, $$H$$ là chân đường cao kẻ từ $$A$$ xuống cạnh $$BC$$. Tâm đường tròn nội tiếp tam giác $$ABH$$ và tam giác $$ACH$$ lần lượt là $$I(4; 4)$$ và $$J(5; 1)$$. Tìm tọa độ các đỉnh của tam giác $$ABC$$, biết trực tâm của tam giác $$AIJ$$ là $$K(4; 2)$$.*

**Lời giải.** Trong $$\triangle IJA$$ đã biết $$I(4; 4), J(5; 1)$$ và trực tâm $$K(4; 2)$$ nên tìm được $$A(1; 1)$$. Từ đó tính được $$\widehat{JAI} = 45^\circ$$, suy ra $$\widehat{BAC} = 90^\circ$$ (vì $$AI, AJ$$ là phân giác của $$\widehat{HAB}, \widehat{HAC}$$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art04-fig10.svg' | relative_url }}" alt="Hình vẽ Thí dụ 16 — Tâm nội tiếp I, J và trực tâm K của tam giác AIJ">
</figure>

Ta chứng minh $$BI \perp AJ$$ và $$CJ \perp AI$$:

$$\widehat{ABM} + \widehat{BAM} = \frac{1}{2}\widehat{ABC} + 90^\circ - \frac{1}{2}\widehat{HAC} = 45^\circ + \frac{1}{2}(\widehat{ABC} + \widehat{ACB}) = 90^\circ.$$

Suy ra $$BI \perp AJ$$ và tương tự $$CJ \perp AI$$. Do đó $$IB: x - 4 = 0$$ và $$JC: x + y - 6 = 0$$.

Gọi $$A', A''$$ là ảnh đối xứng của $$A$$ qua $$BI$$ và $$CJ$$, ta có $$A'(7; 1)$$ và $$A''(5; 5)$$ cùng thuộc $$BC$$, nên $$BC: 2x + y - 15 = 0$$. Giao $$IB, JC$$ với $$BC$$ cho $$B(4; 7)$$ và $$C(9; -3)$$. Vậy $$A(1; 1), B(4; 7), C(9; -3)$$.

## 3. Bài tập rèn luyện

**Bài 1.** Trong mặt phẳng tọa độ $$Oxy$$, cho hình thang cân $ABCD$ với hai đáy $$AD, BC$$. Biết $$B(2; 3)$$ và $$AB = AC$$, đường thẳng $$AC: x - y - 1 = 0$$, điểm $$M(-2; -1)$$ nằm trên $$AD$$. Viết phương trình đường thẳng $$CD$$. *(Đáp số: $$9x + 13y - 97 = 0$$.)*

**Bài 2.** Trong mặt phẳng $$Oxy$$, cho hình vuông $ABCD$, điểm $$M(5; 7)$$ nằm trên cạnh $$BC$$. Đường tròn đường kính $$AM$$ cắt $$BC$$ tại $$B$$ và cắt $$BD$$ tại $$N(6; 2)$$, đỉnh $$C \in d: 2x - y - 7 = 0$$. Tìm tọa độ các đỉnh hình vuông biết hoành độ $$C$$ nguyên và hoành độ $$A$$ bé hơn $2$. *(Đáp số: $$A(1; 1), B(7; 1), C(7; 7), D(1; 7)$$.)*

**Bài 3.** Trong mặt phẳng $$Oxy$$, cho hình chữ nhật $ABCD$ có $$AD: x - 2y + 3 = 0$$. Trên đường thẳng qua $$B$$ vuông góc $$AC$$ lấy $$E$$ sao cho $$BE = AC$$ ($$D, E$$ khác phía so với $$AC$$). Tìm tọa độ các đỉnh $ABCD$, biết $$E(2; -5)$$, $$AB$$ đi qua $$F(4; 4)$$ và $$B$$ có hoành độ dương. *(Đáp số: $$A(1; 2), B(2; 0), C(6; 2), D(5; 4)$$.)*

**Bài 4.** Trong mặt phẳng $$Oxy$$, cho tam giác $$ABC$$ có trực tâm $$H(-1; 3)$$, tâm ngoại tiếp $$I(3; -3)$$, chân đường cao từ $$A$$ là $$K(-1; 1)$$. Tìm tọa độ $$A, B, C$$. *(Đáp số: $$A(-1; -5), B(1; 1), C(5; 1)$$ hoặc $$A(-1; -5), B(5; 1), C(1; 1)$$.)*

**Bài 5.** Cho hình chữ nhật $ABCD$ có $$A(1; 5)$$ và $$C \in d: x + 3y + 7 = 0$$. Gọi $$M$$ thuộc tia đối của tia $$BC$$, $$N\left(-\dfrac{5}{2}; \dfrac{1}{2}\right)$$ là hình chiếu của $$B$$ lên $$MD$$. Tìm tọa độ điểm $$C$$.
