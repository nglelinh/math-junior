---
layout: thtt_article
title: "Ứng dụng tính chất của đường tròn để chứng minh các điểm đồng viên, thẳng hàng và các đường thẳng đồng quy"
slug: "ung-dung-tinh-chat-duong-tron-chung-minh-dong-vien-thang-hang-dong-quy"
section: "Phương pháp giải toán"
author: "Nguyễn Cửu Huy (Hiệu trưởng Trường THPT Trần Phú, Đà Nẵng)"
issue: 581
month: 11
year: 2025
magazine_pages: "29–40"
pages: "29–40"
lang: vi
permalink: /thtt/581/ung-dung-tinh-chat-duong-tron-chung-minh-dong-vien-thang-hang-dong-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong bài viết này, chúng tôi sẽ trình bày một vài tính chất thú vị của đường tròn và mối quan hệ của nó để chứng minh các điểm đồng viên, các điểm thẳng hàng và các đường thẳng đồng quy đối với một số bài toán thường xuất hiện tại các kì thi học sinh giỏi quốc gia, quốc tế. Việc chứng minh các định lí, bổ đề sử dụng dưới đây dành cho bạn đọc.

## 1. Phương tích của một điểm đối với đường tròn, cực và đối cực

**Định lí 1.1 (định lí về mối tương giao dây cung).** *Cho $$(C)$$ là một đường tròn và $$P$$ là một điểm không nằm trên $$(C)$$. Nếu $$(d)$$ là một đường thẳng qua $$P$$ và cắt đường tròn $$(C)$$ tại hai điểm $$A$$ và $$B$$, thì đại lượng $$PA \cdot PB$$ chỉ phụ thuộc vào $$(C)$$ và điểm $$P$$ mà không phụ thuộc vào đường thẳng $$(d)$$. Nói cách khác, nếu có một đường thẳng khác qua $$P$$ mà cắt $$(C)$$ tại $$A'$$ và $$B'$$ thì $$PA \cdot PB = PA' \cdot PB'$$.*

Trong trường hợp $$P$$ nằm ngoài đường tròn, thì $$PA \cdot PB = PT^2 = OP^2 - R^2$$, trong đó $$O$$ và $$R$$ lần lượt là tâm và bán kính của đường tròn, $$PT$$ là tiếp tuyến của đường tròn tại điểm $$T$$. Trường hợp $$P$$ nằm trong đường tròn thì $$PA \cdot PB = R^2 - OP^2$$.

**Định lí 1.2 (định lí đảo về mối tương giao dây cung).** *Nếu các đường thẳng $$AB, CD$$ cắt nhau tại $$P$$ và $$PA \cdot PB = PC \cdot PD$$, thì các điểm $$A, B, C, D$$ nằm trên đường tròn.*

**Định nghĩa 1.1 (phương tích của một điểm đối với đường tròn).** *Cho đường tròn $$(C)$$ tâm $$O$$ và bán kính $$R$$. Phương tích của điểm $$P$$ đối với đường tròn $$(C)$$ là số $$OP^2 - R^2$$. Phương tích của $$P$$ là âm nếu $$P$$ ở trong $$(C)$$, bằng không nếu $$P$$ nằm trên $$(C)$$, và dương nếu $$P$$ ở bên ngoài $$(C)$$. Trong mọi trường hợp ta có $$\lvert OP^2 - R^2\rvert  = PA \cdot PB$$.*

**Định nghĩa 1.2.** *Cho đường tròn $$(C_1)$$ tâm $$O_1$$, bán kính $$R_1$$ và đường tròn $$(C_2)$$ tâm $$O_2$$, bán kính $$R_2$$. Trục đẳng phương của hai đường tròn $$(C_1)$$ và $$(C_2)$$ là đường thẳng vuông góc với $$O_1O_2$$. Trục đẳng phương của ba đường tròn phân biệt là đồng quy hoặc song song với nhau. Nếu đồng quy, thì giao điểm của ba trục đó được gọi là tâm đẳng phương.*

**Định nghĩa 1.3.** *Cho đường tròn $$(C)$$ tâm $$O$$ và một điểm $$P$$ khác $$O$$, cho $$P'$$ là điểm nghịch đảo của $$P$$ đối với đường tròn $$(C)$$, nghĩa là $$P'$$ là một điểm trên tia $$OP$$ sao cho $$OP \cdot OP' = R^2$$, trong đó $$R$$ là bán kính của $$(C)$$. Đường thẳng $$l$$ vuông góc với $$OP$$ và đi qua $$P'$$ được gọi là đối cực của điểm $$P$$ đối với $$(C)$$, và điểm $$P$$ được gọi là cực của $$l$$ đối với $$(C)$$.*

**Định lí 1.3 (định lí La Hire).** *Cho $$x, y$$ lần lượt là các đối cực của $$X$$ và $$Y$$. Khi đó $$X$$ nằm trên đường thẳng $$y$$ khi và chỉ khi $$Y$$ nằm trên đường thẳng $$x$$.*

**Bổ đề 1.1 (định lí 4 điểm).** *Cho $$A, B, P, Q$$ là bốn điểm phân biệt trên mặt phẳng. Khi đó $$AB \perp PQ$$ khi và chỉ khi $$PA^2 - PB^2 = QA^2 - QB^2$$.*

**Bổ đề 1.2.** *Cho $$(C)$$ là một đường tròn và $$P, Q$$ là các điểm khác tâm của $$(C)$$. Nếu đối cực của $$P$$ đối với $$(C)$$ đi qua $$Q$$ thì đối cực của $$Q$$ đối với $$(C)$$ đi qua $$P$$.*

**Bổ đề 1.3.** *Cho $$(C)$$ là một đường tròn và $$P$$ là một điểm nằm ngoài $$(C)$$. Từ $$P$$ vẽ các tiếp tuyến $$PX$$ và $$PY$$ của đường tròn $$(C)$$, $$X$$ và $$Y$$ là các tiếp điểm. Gọi $$P'$$ là giao điểm của $$OP$$ với $$XY$$, $$OP \perp XY$$. Khi đó đối cực $$l$$ của $$P$$ là đường thẳng $$XY$$.*

**Bổ đề 1.4.** *Cho $$x, y, z$$ lần lượt là các đối cực của các điểm phân biệt $$X, Y, Z$$. Khi đó $$Z = x \cap y$$ khi và chỉ khi $$z = XY$$.*

**Bổ đề 1.5.** *Cho bốn điểm $$W, X, Y, Z$$ nằm trên đường tròn. Khi đó, đối cực $$l$$ của $$P = XY \cap WZ$$ là đường thẳng đi qua $$Q = WX \cap ZY$$ và $$R = XZ \cap YW$$.*

## 2. Một vài thí dụ

**Thí dụ 2.1.** *Cho $$BD$$ là phân giác của góc $$B$$ trong tam giác $$ABC$$ với $$D$$ nằm trên cạnh $$AC$$. Đường tròn ngoại tiếp tam giác $$BDC$$ cắt $$AB$$ tại $$E$$, đường tròn ngoại tiếp tam giác $$ABD$$ cắt $$BC$$ tại $$F$$. Chứng minh rằng $$AE = CF$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig01.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.1">
</figure>

Theo định lí 1.1, ta có $$AE \cdot AB = AD \cdot AC$$, hay $$AE = \dfrac{AD \cdot AC}{AB}$$ $$(1)$$. Tương tự, ta có $$CF \cdot CB = CD \cdot CA$$ và do đó $$CF = \dfrac{CD \cdot CA}{CB}$$ $$(2)$$. Chia $$(1)$$ cho $$(2)$$, ta nhận được:

$$\frac{AE}{CF} = \frac{AD \cdot CB}{AB \cdot CD} = 1,$$

đẳng thức này là đúng vì $$\dfrac{AD}{CD} = \dfrac{AB}{CB}$$ theo định lí đường phân giác (đpcm).

**Thí dụ 2.2 (IMO 1995-1).** *Cho $$A, B, C, D$$ là bốn điểm phân biệt theo thứ tự nằm trên một đường thẳng. Các đường tròn với đường kính $$AC$$ và $$BD$$ cắt nhau tại các điểm $$X, Y$$. Đường thẳng $$XY$$ cắt $$BC$$ tại điểm $$Z$$. Gọi $$P$$ là một điểm trên đường thẳng $$XY$$ khác điểm $$Z$$. Đường thẳng $$CP$$ cắt đường tròn đường kính $$AC$$ tại các điểm $$C$$ và $$M$$, đường thẳng $$BP$$ cắt đường tròn đường kính $$BD$$ tại các điểm $$B$$ và $$N$$. Chứng minh rằng các đường thẳng $$AM, DN$$ và $$XY$$ là đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.2 (IMO 1995-1)">
</figure>

Vẽ $$DE$$ song song với $$CM$$ cắt $$XY$$ tại $$E$$, vẽ $$AE'$$ song song với $$BN$$ cắt $$XY$$ tại $$E'$$. Ta khẳng định rằng $$E = E'$$. Thật vậy, ta có:

$$\frac{ZE'}{ZE} = \frac{ZE'}{ZP} \cdot \frac{ZP}{ZE} = \frac{ZA}{ZB} \cdot \frac{ZC}{ZD} \quad (3).$$

Theo định lí 1.1, $$ZA \cdot ZC = ZX \cdot ZY = ZB \cdot ZD$$. Do đó, từ $$(3)$$ có $$ZE = ZE'$$ và như vậy $$E \equiv E'$$. Do $$AM, DN, XY$$ là các đường cao của tam giác $$ADE$$ nên chúng đồng quy (đpcm).

**Thí dụ 2.3.** *Cho $$AB$$ là một dây cung của đường tròn mà không phải là đường kính. Các dây cung $$A_1B_1$$ và $$A_2B_2$$ cắt nhau tại trung điểm $$P$$ của $$AB$$. Gọi các tiếp tuyến của đường tròn tại $$A_1$$ và $$B_1$$ cắt nhau tại $$C_1$$. Tương tự, gọi các tiếp tuyến của đường tròn tại $$A_2$$ và $$B_2$$ cắt nhau tại $$C_2$$. Chứng minh rằng $$C_1C_2$$ song song với $$AB$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.3">
</figure>

Gọi $$O$$ là tâm của đường tròn, $$OC_1$$ cắt $$A_1B_1$$ tại $$M$$, $$OC_2$$ cắt $$A_2B_2$$ tại $$N$$, $$OC_1$$ cắt $$AB$$ tại $$K$$. Rõ ràng, $$OM$$ và $$ON$$ lần lượt là các đường trung trực của $$A_1B_1$$ và $$A_2B_2$$. Vì vậy, $$\widehat{OMP} = \widehat{ONP} = 90^\circ$$, nên các điểm $$O, M, P, N$$ nằm trên đường tròn. Điều này kéo theo $$\widehat{ONM} = \widehat{OPM} = 90^\circ - \widehat{MOP} = \widehat{OKA}$$.

Tiếp theo, ta khẳng định rằng các điểm $$M, C_1, C_2, N$$ nằm trên đường tròn. Thật vậy, vì $$\triangle OA_1C_1$$ và $$\triangle OB_2C_2$$ là hai tam giác vuông, nên $$OM \cdot OC_1 = OA_1^2 = OB_2^2 = ON \cdot OC_2$$. Do đó, theo định lí 1.2, các điểm $$M, C_1, C_2, N$$ nằm trên đường tròn. Suy ra $$\widehat{OC_1C_2} = \widehat{ONM} = \widehat{OKA}$$ và do đó $$C_1C_2 \parallel AB$$ (đpcm).

**Thí dụ 2.4 (USAMO 1997).** *Cho tam giác $$ABC$$, vẽ bên ngoài tam giác $$ABC$$ các tam giác cân $$BCD, CAE, ABF$$ với các cạnh đáy tương ứng $$BC, CA, AB$$. Chứng minh các đường thẳng đi qua $$A, B, C$$ lần lượt vuông góc với các đường thẳng $$EF, FD, DE$$ là đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig04.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.4 (USAMO 1997)">
</figure>

Gọi $$(C_1)$$ là đường tròn với tâm $$D$$, bán kính $$DB$$; $$(C_2)$$ là đường tròn với tâm $$E$$, bán kính $$EC$$; $$(C_3)$$ là đường tròn với tâm $$F$$, bán kính $$FA$$. Ta khẳng định rằng ba đường thẳng cần chứng minh là đồng quy chính là các trục đẳng phương của ba cặp đường tròn $$((C_1),(C_2))$$, $$((C_2),(C_3))$$ và $$((C_3),(C_1))$$. Vì $$A$$ là một trong số các giao điểm của $$(C_2)$$ và $$(C_3)$$, nên trục đẳng phương của $$(C_2)$$ và $$(C_3)$$ là đường thẳng đi qua $$A$$ vuông góc với $$EF$$. Tương tự, trục đẳng phương của $$(C_3)$$ và $$(C_1)$$ đi qua $$B$$ vuông góc $$FD$$, và trục đẳng phương của $$(C_1)$$ và $$(C_2)$$ đi qua $$C$$ vuông góc với $$DE$$. Ba trục đẳng phương này đồng quy tại tâm đẳng phương của ba đường tròn (đpcm).

**Thí dụ 2.5 (CMO 1997).** *Cho tứ giác $$ABCD$$ nội tiếp trong một đường tròn. Giả sử các đường thẳng $$AB$$ và $$DC$$ cắt nhau tại $$P$$ và các đường thẳng $$AD$$ và $$BC$$ cắt nhau tại $$Q$$. Từ $$Q$$ kẻ hai tiếp tuyến $$QE$$ và $$QF$$ đến đường tròn, trong đó $$E, F$$ là các tiếp điểm. Chứng minh rằng các điểm $$P, E, F$$ là thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig05.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.5 (CMO 1997)">
</figure>

Gọi $$(C_1)$$ là đường tròn ngoại tiếp tứ giác $$ABCD$$ và $$O_1$$ là tâm của nó. Giả sử đường tròn ngoại tiếp $$(C_2)$$ của tam giác $$QCD$$ cắt đường thẳng $$PQ$$ tại $$Q$$ và $$R$$. Khi đó các điểm $$P, R, C, B$$ nằm trên đường tròn bởi vì $$\widehat{PRC} = \widehat{QDC} = \widehat{ABC}$$. Ta chứng tỏ rằng $$O_1R \perp PQ$$ theo bổ đề 1.1. Áp dụng định lí 1.1:

$$O_1P^2 - R_1^2 = PC \cdot PD = PR \cdot PQ \quad (1), \qquad O_1Q^2 - R_1^2 = QC \cdot QB = QR \cdot QP \quad (2).$$

Lấy $$(1)$$ trừ $$(2)$$, ta nhận được:

$$O_1P^2 - O_1Q^2 = PR \cdot PQ - QR \cdot QP = PQ \cdot (PR - QR) = (PR + QR)(PR - QR) = PR^2 - QR^2.$$

Do đó, theo bổ đề 1.1 suy ra $$O_1R \perp PQ$$, nghĩa là các điểm $$Q, F, O_1, E, R$$ cùng nằm trên đường tròn $$(C_3)$$. Trục đẳng phương của $$(C_1)$$ và $$(C_2)$$ là $$CD$$, trục đẳng phương của $$(C_2)$$ và $$(C_3)$$ là $$QR$$. Hai trục đẳng phương này cắt nhau tại $$P$$. Khi đó $$P$$ nằm trên trục đẳng phương của $$(C_3)$$ và $$(C_1)$$, tức là $$EF$$. Vậy $$P, E, F$$ thẳng hàng (đpcm).

**Thí dụ 2.6 (IMO 1990-1).** *Các dây cung $$AB$$ và $$CD$$ của một đường tròn cắt nhau tại một điểm $$E$$ ở bên trong đường tròn. Gọi $$M$$ là một điểm nằm bên trong đoạn thẳng $$EB$$. Đường thẳng tiếp xúc tại $$E$$ của đường tròn đi qua $$D, E$$ và $$M$$ lần lượt cắt các đường thẳng $$BC$$ và $$AC$$ tại $$F$$ và $$G$$. Nếu $$\dfrac{AM}{AB} = t$$, hãy tìm $$\dfrac{EG}{EF}$$ theo $$t$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig06.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.6 (IMO 1990-1)">
</figure>

Để ý rằng $$\widehat{MAD} = \widehat{ECF}$$ và $$\widehat{AMD} = \widehat{DEG} = \widehat{CEF}$$, suy ra $$\triangle AMD \sim \triangle CEF$$ và có $$\dfrac{EF}{CE} = \dfrac{MD}{AM}$$. Do đó $$EF = \dfrac{MD \cdot CE}{AM}$$ $$(1)$$.

Tương tự, vì $$\widehat{GCE} = \widehat{DBM}$$ và $$\widehat{CEG} = \widehat{CEA} + \widehat{AEG} = \widehat{DEM} + \widehat{BEF} = \widehat{DEM} + \widehat{MDE} = \widehat{BMD}$$ nên $$\triangle CEG \sim \triangle BMD$$. Suy ra $$GE = \dfrac{DM \cdot CE}{BM}$$ $$(2)$$. Chia $$(2)$$ cho $$(1)$$, ta nhận được:

$$\frac{GE}{EF} = \frac{AM}{BM} = \frac{t}{1-t}.$$

**Thí dụ 2.7.** *Một đường thẳng $$l$$ không cắt đường tròn $$\omega$$ với tâm $$O$$. Cho $$E$$ là một điểm trên $$l$$ sao cho $$OE$$ vuông góc với $$l$$. Cho $$M$$ là một điểm bất kỳ trên $$l$$ khác điểm $$E$$. Các tiếp tuyến kẻ từ $$M$$ đến đường tròn $$\omega$$ tiếp xúc tại các điểm $$A$$ và $$B$$. Gọi $$C$$ là một điểm trên $$MA$$ sao cho $$EC$$ vuông góc với $$MA$$. Gọi $$D$$ là một điểm trên $$MB$$ sao cho $$ED$$ vuông góc với $$MB$$. Đường thẳng $$CD$$ cắt $$OE$$ tại $$F$$. Chứng minh rằng vị trí của điểm $$F$$ không phụ thuộc vào $$M$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art08-fig07.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.7">
</figure>

Do $$MA, MB$$ là các tiếp tuyến của $$\omega$$ tại $$A$$ và $$B$$, nên $$\widehat{OAM} = \widehat{OBM} = 90^\circ$$ và $$OM \perp AB$$. Gọi $$N, P$$ lần lượt là giao điểm của $$AB$$ với $$OM$$ và $$OE$$. Vì $$M, E, P, N$$ nằm trên đường tròn đường kính $$MP$$ nên $$OP \cdot OE = ON \cdot OM = OB^2 = r^2$$, do đó $$P$$ là điểm cố định ($$P$$ là cực của $$l$$).

Gọi $$G$$ là chân đường vuông góc kẻ từ $$E$$ lên $$AB$$. Do $$\widehat{OBM} = \widehat{OAM} = \widehat{OEM} = 90^\circ$$ nên $$O, B, M, E, A$$ nằm trên đường tròn, vì vậy theo định lí Simson, các điểm $$C, D, G$$ thẳng hàng. Vì $$A, C, E, G$$ nằm trên đường tròn đường kính $$AE$$ nên $$\widehat{EGF} = \widehat{EGC} = \widehat{EAC} = \widehat{EAM}$$ $$(1)$$. Lại do $$O, M, E, A$$ đồng viên và $$OM \parallel EG$$ nên $$\widehat{EAM} = \widehat{EOM} = \widehat{OEG} = \widehat{FEG}$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$ có $$\widehat{EGF} = \widehat{FEG}$$ $$(3)$$. Vì $$\widehat{EGP} = 90^\circ$$ nên $$\widehat{FGP} = \widehat{FPG}$$ $$(4)$$. Từ $$(3)$$ và $$(4)$$ ta có $$EF = FG = FP$$, tức $$F$$ là trung điểm của $$EP$$. Do đó $$F$$ là điểm cố định (đpcm).

**Thí dụ 2.8 (IMOSL-2006).** *Cho $$ABCD$$ là một hình thang với các cạnh song song $$AB > CD$$. Các điểm $$K$$ và $$L$$ lần lượt nằm trên các đoạn thẳng $$AB$$ và $$CD$$ sao cho $$\dfrac{AK}{KB} = \dfrac{DL}{LC}$$. Giả sử có các điểm $$P$$ và $$Q$$ nằm trên đoạn thẳng $$KL$$ thỏa mãn $$\widehat{APB} = \widehat{BCD}$$ và $$\widehat{CQD} = \widehat{ABC}$$. Chứng minh rằng các điểm $$P, Q, B, C$$ nằm trên đường tròn.*

**Lời giải.** Vì $$AB \parallel CD$$ và $$\dfrac{AK}{KB} = \dfrac{DL}{LC}$$ nên $$AD, BC, KL$$ đồng quy tại một điểm $$S$$. Xét các giao điểm thứ hai $$X$$ và $$Y$$ của đường thẳng $$SK$$ với các đường tròn ngoại tiếp tam giác $$ABP$$ và $$CDQ$$ tương ứng. Vì $$APBX$$ nội tiếp và $$AB \parallel CD$$ nên $$\widehat{AXB} = 180^\circ - \widehat{APB} = 180^\circ - \widehat{BCD} = \widehat{ABC}$$. Điều này chứng tỏ $$BC$$ là tiếp tuyến của $$(ABP)$$ tại $$B$$. Tương tự, $$BC$$ là tiếp tuyến của $$(CDQ)$$ tại $$C$$. Do đó $$SP \cdot SX = SB^2$$ và $$SQ \cdot SY = SC^2$$.

Gọi $$h$$ là phép vị tự tâm $$S$$ tỉ số $$\dfrac{SC}{SB}$$. Vì $$h(B) = C$$ và $$h(AB) = CD$$ nên $$h$$ biến $$(ABP)$$ thành $$(CDQ)$$, suy ra $$h(P) = Y,\; h(X) = Q$$, nhận được $$\dfrac{SP}{SY} = \dfrac{SB}{SC} = \dfrac{SX}{SQ}$$. Kết hợp với $$SP \cdot SX = SB^2$$ ta có $$SP \cdot SQ = SB \cdot SC$$, suy ra $$P, Q, B, C$$ đồng viên (đpcm).

**Thí dụ 2.9 (IMOSL-2013).** *Cho $$ABC$$ là một tam giác nhọn với trực tâm $$H$$ và $$W$$ là một điểm trên cạnh $$BC$$. Gọi $$M$$ và $$N$$ lần lượt là chân các đường cao kẻ từ $$B$$ và $$C$$. Gọi $$\omega_1$$ là đường tròn ngoại tiếp tam giác $$BWN$$ và $$X$$ là một điểm trên $$\omega_1$$ sao cho $$WX$$ là đường kính. Tương tự, gọi $$\omega_2$$ là đường tròn ngoại tiếp tam giác $$CWM$$ và $$Y$$ là điểm trên $$\omega_2$$ sao cho $$WY$$ là đường kính. Chứng minh rằng các điểm $$X, Y, H$$ thẳng hàng.*

**Lời giải.** Gọi $$L$$ là chân đường cao kẻ từ $$A$$ và $$Z$$ là giao điểm thứ hai của $$\omega_1$$ và $$\omega_2$$ khác $$W$$. Vì $$\widehat{BNC} = \widehat{BMC} = 90^\circ$$ nên $$B, C, N, M$$ nằm trên đường tròn $$\omega_3$$. Trục đẳng phương của $$(\omega_1, \omega_2)$$ là $$WZ$$, của $$(\omega_2, \omega_3)$$ là $$CM$$, của $$(\omega_1, \omega_3)$$ là $$BN$$. Do đó $$A = BN \cap CM$$ là tâm đẳng phương của ba đường tròn, nên $$WZ$$ đi qua $$A$$.

Vì $$WX$$ và $$WY$$ là các đường kính của $$\omega_1$$ và $$\omega_2$$ nên $$\widehat{WZX} = \widehat{WZY} = 90^\circ$$, tức $$X, Y$$ nằm trên đường thẳng qua $$Z$$ vuông góc với $$WZ$$. Tứ giác $$BLHN$$ nội tiếp, theo phương tích của $$A$$ đối với $$\omega_1$$ và $$(BLHN)$$ ta có $$AL \cdot AH = AB \cdot AN = AW \cdot AZ$$. Suy ra $$\triangle AHZ \sim \triangle AWL$$, nên $$\widehat{HZA} = \widehat{WLA} = 90^\circ$$. Vì vậy $$H$$ cũng nằm trên đường thẳng $$XYZ$$ (đpcm).

**Thí dụ 2.10 (IMOSL-2009).** *Cho $$ABC$$ là một tam giác với tâm đường tròn ngoại tiếp $$O$$. Các điểm $$P$$ và $$Q$$ lần lượt nằm bên trong các cạnh $$CA$$ và $$AB$$. Đường tròn $$k$$ đi qua các trung điểm của các đoạn thẳng $$BP, CQ$$ và $$PQ$$. Chứng minh rằng nếu đường thẳng $$PQ$$ là tiếp tuyến của đường tròn $$k$$ thì $$OP = OQ$$.*

**Lời giải.** Gọi $$K, L, M$$ lần lượt là trung điểm của $$BP, CQ, PQ$$. Vì $$CA \parallel LM$$ ta có $$\widehat{LMP} = \widehat{QPA}$$. Vì $$k$$ tiếp xúc $$PQ$$ tại $$M$$ nên $$\widehat{LMP} = \widehat{LKM} = \widehat{QPA}$$. Tương tự từ $$AB \parallel MK$$ có $$\widehat{PQA} = \widehat{KLM}$$. Do đó $$\triangle APQ \sim \triangle MKL$$, nên:

$$\frac{AP}{AQ} = \frac{MK}{ML} = \frac{QB/2}{PC/2} = \frac{QB}{PC} \Leftrightarrow AP \cdot PC = AQ \cdot QB.$$

Điều này có nghĩa phương tích của $$P$$ và $$Q$$ đối với $$(ABC)$$ bằng nhau, tức là $$OP = OQ$$ (đpcm).

**Thí dụ 2.11 (APMO-2009).** *Cho ba đường tròn $$\Gamma_1, \Gamma_2, \Gamma_3$$ trong mặt phẳng không phủ lên nhau và nằm ngoài nhau. Với mỗi điểm $$P$$ nằm ngoài ba đường tròn, chọn $$6$$ điểm $$A_1, B_1, A_2, B_2, A_3, B_3$$ sao cho $$PA_i, PB_i$$ là tiếp tuyến của $$\Gamma_i$$. Điểm $$P$$ gọi là ngoại lệ nếu $$A_1B_1, A_2B_2, A_3B_3$$ đồng quy. Chứng minh rằng mọi điểm ngoại lệ (nếu tồn tại) đều nằm trên cùng một đường tròn.*

**Lời giải.** Gọi $$O_i, r_i$$ là tâm và bán kính của $$\Gamma_i$$. Giả sử $$P$$ là điểm ngoại lệ và $$A_1B_1, A_2B_2, A_3B_3$$ đồng quy tại $$Q$$. Vẽ đường tròn $$\Gamma$$ đường kính $$PQ$$, tâm $$O$$, bán kính $$r$$. Gọi $$X_1 = PO_1 \cap A_1B_1$$. Do $$PO_1 \perp A_1B_1$$ nên $$X_1 \in \Gamma$$. Từ $$\triangle PA_1O_1 \sim \triangle A_1X_1O_1$$ suy ra $$O_1X_1 \cdot O_1P = O_1A_1^2 = r_1^2$$. Mặt khác $$O_1X_1 \cdot O_1P = O_1O^2 - r^2$$ là phương tích của $$O_1$$ đối với $$\Gamma$$, nên $$r^2 = OO_1^2 - r_1^2$$ là phương tích của $$O$$ đối với $$\Gamma_1$$. Tương tự $$r^2$$ là phương tích của $$O$$ đối với $$\Gamma_2, \Gamma_3$$. Do đó $$O$$ là tâm đẳng phương của ba đường tròn đã cho và $$r$$ cố định, nên mọi điểm ngoại lệ nằm trên $$\Gamma$$.

**Thí dụ 2.12.** *Cho $$ABC$$ là tam giác nhọn. Đường thẳng qua $$B$$ vuông góc $$AC$$ cắt đường tròn đường kính $$AC$$ tại $$P, Q$$; đường thẳng qua $$C$$ vuông góc $$AB$$ cắt đường tròn đường kính $$AB$$ tại $$R, S$$. Chứng minh $$P, Q, R, S$$ nằm trên một đường tròn.*

**Lời giải.** Gọi $$D$$ là chân đường cao từ $$A$$ lên $$BC$$ và $$H$$ là trực tâm $$\triangle ABC$$. Vì $$\widehat{ADB} = 90^\circ$$ nên các đường tròn đường kính $$AB$$ và $$AC$$ đều đi qua $$D$$. Theo phương tích của điểm $$H$$, ta có $$HS \cdot HR = HA \cdot HD = HP \cdot HQ$$. Theo định lí 1.2, $$P, Q, R, S$$ đồng viên (đpcm).

**Thí dụ 2.13.** *Cho $$ABC$$ là tam giác nhọn với trực tâm $$H$$. Các điểm $$M, N$$ lần lượt nằm trên $$AB, AC$$. Các đường tròn đường kính $$BN$$ và $$CM$$ cắt nhau tại $$P, Q$$. Chứng minh $$P, Q, H$$ thẳng hàng.*

**Lời giải.** Gọi $$BE, CF$$ là hai đường cao của $$\triangle ABC$$. Vì $$\widehat{BEN} = 90^\circ$$ nên $$E$$ thuộc đường tròn đường kính $$BN$$, do đó phương tích của $$H$$ đối với đường tròn đường kính $$BN$$ là $$HB \cdot HE$$. Tương tự phương tích của $$H$$ đối với đường tròn đường kính $$CM$$ là $$HC \cdot HF$$. Vì $$B, C, E, F$$ đồng viên nên $$HB \cdot HE = HC \cdot HF$$, suy ra $$H$$ thuộc trục đẳng phương $$PQ$$ của hai đường tròn (đpcm).

**Thí dụ 2.14 (IMO-1995 — cách giải khác bằng tâm đẳng phương).** *Cho $$A, B, C, D$$ thẳng hàng theo thứ tự. Đường tròn đường kính $$AC$$ và $$BD$$ cắt nhau tại $$X, Y$$; $$XY \cap BC = Z$$; $$P \in XY \setminus \{Z\}$$; $$CP$$ cắt $$(AC)$$ tại $$M$$, $$BP$$ cắt $$(BD)$$ tại $$N$$. Chứng minh $$AM, DN, XY$$ đồng quy.*

**Lời giải.** Ta có $$PM \cdot PC = PX \cdot PY = PN \cdot PB$$ nên $$B, C, M, N$$ đồng viên. Vì $$\widehat{AMC} = \widehat{BND} = 90^\circ$$ nên $$\widehat{MND} = 90^\circ + \widehat{MNB} = 90^\circ + \widehat{MCA} = 180^\circ - \widehat{MAD}$$, suy ra $$A, D, N, M$$ đồng viên. Vì $$AM, DN, XY$$ là ba trục đẳng phương của các đường tròn ngoại tiếp các tứ giác $$AMXC, BXND, AMND$$ nên chúng đồng quy tại tâm đẳng phương.

**Thí dụ 2.15 (HKMO-2006).** *Một tứ giác lồi $$ABCD$$ với $$AC \ne BD$$ nội tiếp đường tròn tâm $$O$$. Cho $$E = AC \cap BD$$. Nếu $$P$$ bên trong $$ABCD$$ sao cho $$\widehat{PAB} + \widehat{PCB} = \widehat{PBC} + \widehat{PDC} = 90^\circ$$, chứng minh $$O, P, E$$ thẳng hàng.*

**Lời giải.** Gọi $$\Gamma, \Gamma_1, \Gamma_2$$ lần lượt là các đường tròn ngoại tiếp $$ABCD, PAC, PBD$$ với tâm $$O, O_1, O_2$$. Ta có $$\widehat{APC} = 360^\circ - (\widehat{PAB}+\widehat{PCB}+\widehat{ABC}) = 270^\circ - \widehat{ABC} = 90^\circ + \widehat{ADC}$$, suy ra $$\widehat{AO_1C} = 2(180^\circ - \widehat{APC}) = 180^\circ - \widehat{AOC}$$. Vì $$OO_1 \perp AC$$ nên theo bổ đề 1.3, đối cực của $$O_1$$ đối với $$\Gamma$$ là $$AC$$. Tương tự đối cực của $$O_2$$ đối với $$\Gamma$$ là $$BD$$. Theo bổ đề 1.4, đối cực của $$E = AC \cap BD$$ đối với $$\Gamma$$ là $$O_1O_2$$, nên $$OE \perp O_1O_2$$. Mặt khác $$E$$ là tâm đẳng phương của $$\Gamma, \Gamma_1, \Gamma_2$$ và $$P \in \Gamma_1 \cap \Gamma_2$$, nên $$PE$$ là trục đẳng phương của $$\Gamma_1, \Gamma_2$$, suy ra $$PE \perp O_1O_2$$. Vậy $$O, P, E$$ thẳng hàng (đpcm).

**Thí dụ 2.16 (Au-PoMO-1998).** *Cho các điểm phân biệt theo thứ tự $$A, B, C, D, E, F$$ nằm trên một đường tròn. Các tiếp tuyến tại $$A, D$$ và các đường thẳng $$BF, CE$$ đồng quy. Chứng minh $$AD, BC, EF$$ hoặc song song hoặc đồng quy.*

**Lời giải.** Gọi $$X$$ là giao điểm của hai tiếp tuyến $$Au, Dv$$ và $$BF, CE$$. Nếu $$BC \parallel EF$$ thì do tính đối xứng, $$BC, EF \perp OX$$, mà $$AD \perp OX$$ nên $$BC \parallel EF \parallel AD$$. Nếu $$BC$$ và $$EF$$ cắt nhau thì theo bổ đề 1.5, đối cực của $$X = CE \cap BF$$ đi qua $$BC \cap EF$$; mặt khác theo bổ đề 1.3, đối cực của $$X$$ là $$AD$$, nên $$AD, BC, EF$$ đồng quy.

**Thí dụ 2.17 (CWMO-2006).** *Cho $$AB$$ là đường kính của đường tròn tâm $$O$$. Cho $$C$$ trên đường thẳng $$AB$$ kéo dài. Đường thẳng qua $$C$$ cắt $$(O)$$ tại $$D, E$$. Cho $$OF$$ là đường kính của $$(BOD)$$ tâm $$O_1$$. Đường thẳng $$CF$$ cắt $$(BOD)$$ lần nữa tại $$G$$. Chứng minh $$O, A, E, G$$ đồng viên.*

**Lời giải.** Gọi $$P = AE \cap BD$$. Theo bổ đề 1.5, đối cực của $$P$$ đối với $$(O)$$ đi qua $$C = BA \cap DE$$ và $$H = AD \cap EB$$, nên $$OP \perp CH$$. Gọi $$Q = OP \cap CH$$. Ta có $$\widehat{PQH} = \widehat{PDH} = \widehat{PEH} = 90^\circ$$ nên $$P, E, Q, H, D$$ đồng viên, suy ra $$\widehat{PQD} = \widehat{PED} = \widehat{DBO}$$, nên $$Q, D, B, O$$ đồng viên. Do $$\widehat{OQC} = 90^\circ$$ nên $$Q \equiv G$$ (giao điểm khác $$O$$ của $$(BOD)$$ và đường tròn đường kính $$OC$$). Khi đó $$PE \cdot PA = PD \cdot PB = PG \cdot PO$$, suy ra $$O, A, E, G$$ đồng viên (đpcm).

**Thí dụ 2.18 (IMOSL-2011).** *Cho $$\triangle ABC$$ nội tiếp $$\omega$$, tâm nội tiếp $$I$$. $$D, E$$ là giao điểm thứ hai của $$AI, BI$$ với $$\omega$$. $$DE$$ cắt $$AC, BC$$ tại $$F, G$$. $$P$$ là giao điểm của đường thẳng qua $$F$$ song song $$AD$$ và đường thẳng qua $$G$$ song song $$BE$$. Tiếp tuyến của $$\omega$$ tại $$A, B$$ cắt nhau tại $$K$$. Chứng minh $$AE, BD, KP$$ song song hoặc đồng quy.*

**Lời giải.** Ta có $$\widehat{IAF} = \widehat{DAC} = \widehat{BAD} = \widehat{BED} = \widehat{IEF}$$ nên $$AIFE$$ nội tiếp $$\omega_1$$; tương tự $$BDGI$$ nội tiếp $$\omega_2$$. Các trục đẳng phương $$AE$$ của $$(\omega, \omega_1)$$, $$BD$$ của $$(\omega, \omega_2)$$ và $$t$$ của $$(\omega_1, \omega_2)$$ đồng quy hoặc song song. Gọi $$L$$ là giao điểm thứ hai của $$\omega_1, \omega_2$$ nên $$t = IL$$. Gọi $$t$$ cắt $$(ABL)$$ và $$(FGL)$$ tại $$K' \ne L$$ và $$P' \ne L$$. Dùng góc định hướng:

$$(\widehat{AB, BK'}) = (\widehat{AL, LK'}) = (\widehat{AL, LI}) = (\widehat{AE, EI}) = (\widehat{AE, EB}) = (\widehat{AB, BK}),$$

nên $$BK' \parallel BK$$; tương tự $$AK' \parallel AK$$, do đó $$K' \equiv K$$. Tiếp theo:

$$(\widehat{P'F, FG}) = (\widehat{P'L, LG}) = (\widehat{IL, LG}) = (\widehat{ID, DG}) = (\widehat{AD, DE}) = (\widehat{PF, FG}),$$

nên $$P'F \parallel PF$$ và tương tự $$P'G \parallel PG$$, suy ra $$P' \equiv P$$. Vậy $$t$$ chính là đường thẳng $$KP$$ (đpcm).

## 3. Một số bài tập áp dụng

**Bài 1.** Cho $$\triangle ABC$$ và $$D, E$$ lần lượt trên $$AB, AC$$ sao cho $$DE \parallel BC$$. Cho $$P$$ bất kỳ trong $$\triangle ADE$$, $$F = DE \cap BP$$, $$G = DE \cap CP$$. Gọi $$Q$$ là giao điểm thứ hai của $$(PDG)$$ và $$(PFE)$$. Chứng minh $$A, P, Q$$ thẳng hàng.

**Bài 2.** Cho $$D, E$$ lần lượt trên $$AB, AC$$ của $$\triangle ABC$$ sao cho $$DB = BC = CE$$, và $$F = CD \cap BE$$. Chứng minh tâm đường tròn nội tiếp $$I$$ của $$\triangle ABC$$, trực tâm $$H$$ của $$\triangle DEF$$ và trung điểm $$M$$ của cung $$BAC$$ của $$(ABC)$$ thẳng hàng.

**Bài 3.** Cho tứ giác $$ABCD$$ nội tiếp đường tròn. $$AB \cap DC = P$$, $$AD \cap BC = Q$$. Tiếp tuyến từ $$Q$$ cắt $$(ABCD)$$ tại $$E, F$$. Chứng minh $$P, E, F$$ thẳng hàng.

**Bài 4.** Cho $$\triangle ABC$$ có đường tròn nội tiếp $$\gamma(I)$$ tiếp xúc $$BC, CA, AB$$ tại $$D, E, F$$. $$EF$$ cắt $$\Gamma(O) = (ABC)$$ tại $$X_1, X_2$$; định nghĩa tương tự $$Y_1, Y_2$$ và $$Z_1, Z_2$$. Chứng minh tâm đẳng phương của $$(DX_1X_2), (EY_1Y_2), (FZ_1Z_2)$$ nằm trên $$OI$$.

**Bài 5.** Cho $$\triangle ABC$$ nội tiếp $$\Gamma$$, $$P$$ bên trong tam giác. $$M$$ là trung điểm $$BC$$; $$AP, BP, CP$$ cắt $$BC, CA, AB$$ tại $$X, Y, Z$$. $$YZ$$ cắt $$\Gamma$$ tại $$U, V$$. Chứng minh $$M, X, U, V$$ đồng viên.

**Bài 6.** Cho $$\triangle ABC$$ và $$X, Y$$ sao cho $$AX : BX : CX = AY : BY : CY$$. Chứng minh tâm ngoại tiếp $$\triangle ABC$$ nằm trên $$XY$$.

**Bài 7.** Cho tứ giác nội tiếp $$ABCD$$ có $$P = AC \cap BD$$. Các đường phân giác góc $$\widehat{APB}, \widehat{BPC}, \widehat{CPD}, \widehat{DPA}$$ cắt $$AB, BC, CD, DA$$ tại $$P_{ab}, P_{bc}, P_{cd}, P_{da}$$ và phần kéo dài các cạnh tương ứng tại $$Q_{ab}, Q_{bc}, Q_{cd}, Q_{da}$$. Chứng minh trung điểm các đoạn $$P_{ab}Q_{ab}, P_{bc}Q_{bc}, P_{cd}Q_{cd}, P_{da}Q_{da}$$ thẳng hàng.

**Bài 8.** Cho $$O, H$$ là tâm ngoại tiếp và trực tâm $$\triangle ABC$$. $$D$$ là chân đường cao từ $$C$$ lên $$AB$$. $$E \in BC$$ sao cho $$ED \perp OD$$. Nếu $$(BCH)$$ cắt $$AB$$ tại $$F$$, chứng minh $$E, F, H$$ thẳng hàng.

**Bài 9.** Cho $$\triangle ABC$$ và $$D, E$$ trên $$AB, AC$$ sao cho $$DE \parallel BC$$. $$P$$ bất kỳ trong $$\triangle ADE$$, $$F, G$$ là giao điểm của $$DE$$ với $$BP, CP$$, $$Q$$ là giao điểm thứ hai của $$(PDG)$$ và $$(PFE)$$. Chứng minh $$A, P, Q$$ thẳng hàng.

**Bài 10.** Cho $$\triangle ABC$$ nội tiếp đường tròn $$\omega$$ tiếp xúc $$BC, CA, AB$$ tại $$D, E, F$$. Cho $$T \in AD \cap \omega$$, $$M \in BT \cap \omega$$, $$N \in CT \cap \omega$$. Cho $$p_1$$ tiếp xúc $$\omega$$ tại $$T$$, $$p_2$$ tiếp xúc $$\omega$$ tại $$D$$ sao cho $$p_1, p_2$$ giao nhau trên dây cung $$XY$$. Chứng minh $$X, Y, M, N$$ đồng viên.

### Tài liệu tham khảo

1. *Mathematical Excalibur*, Volume 11, Number 4, 2006.
2. *The International Mathematical Olympiad* (IMO 1990, 1995).
3. *The International Mathematical Olympiad Shortlisted Problems* (IMOSL 2009, 2011, 2013).
4. *Asian Pacific Mathematics Olympiad* (APMO 2009).
5. *United States of America Mathematical Olympiad* (USAMO 1997).
