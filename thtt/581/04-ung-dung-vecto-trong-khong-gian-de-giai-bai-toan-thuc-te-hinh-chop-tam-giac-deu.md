---
layout: thtt_article
title: "Ứng dụng vectơ trong không gian để giải bài toán thực tế về mô hình hình chóp tam giác đều trong sách giáo khoa Toán 12 bằng nhiều cách"
slug: "ung-dung-vecto-trong-khong-gian-de-giai-bai-toan-thuc-te-hinh-chop-tam-giac-deu"
section: "Diễn đàn Dạy học Toán"
author: "Phạm Việt Bắc (GV THPT Kỳ Anh, Hà Tĩnh)"
issue: 581
month: 11
year: 2025
magazine_pages: "11–14"
pages: "11–14"
lang: vi
permalink: /thtt/581/ung-dung-vecto-trong-khong-gian-de-giai-bai-toan-thuc-te-hinh-chop-tam-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Sách giáo khoa Toán 12 đưa ra bài toán ứng dụng vectơ trong không gian để giải bài toán thực tế thông qua mô hình hình chóp tam giác đều. Để có cách nhìn rõ ràng hơn, tôi xin đưa ra một số cách giải bài toán làm ví dụ minh hoạ.

**Thí dụ 1.** *Một chiếc đèn tròn được treo song song với mặt phẳng nằm ngang bởi ba sợi dây không dãn xuất phát từ điểm $$O$$ trên trần nhà và lần lượt buộc vào ba điểm $$A, B, C$$ trên đèn tròn sao cho tam giác $$ABC$$ đều và các lực căng $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ lần lượt trên mỗi dây $$OA, OB, OC$$ đôi một vuông góc với nhau, $$\lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert  = 16\text{ (N)}$$. Tính trọng lượng của chiếc đèn đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig01.svg' | relative_url }}" alt="Hình 1 — Mô hình chiếc đèn tròn treo bởi ba sợi dây OA, OB, OC">
</figure>

**Lời giải.**

**Cách 1.** Gọi $$A_1, B_1, C_1$$ lần lượt là các điểm sao cho $$\overrightarrow{OA_1} = \vec{F}_1$$, $$\overrightarrow{OB_1} = \vec{F}_2$$, $$\overrightarrow{OC_1} = \vec{F}_3$$. Lấy các điểm $$D_1, A_1', B_1', D_1'$$ sao cho $$OA_1D_1B_1.C_1A_1'D_1'B_1'$$ là hình hộp (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig02.svg' | relative_url }}" alt="Hình 2 — Quy tắc hình hộp cho ba lực căng">
</figure>

Khi đó, áp dụng quy tắc hình hộp ta có $$\overrightarrow{OA_1} + \overrightarrow{OB_1} + \overrightarrow{OC_1} = \overrightarrow{OD_1'}$$. Mặt khác, do các lực căng $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ đôi một vuông góc và $$\lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert  = 16\text{ (N)}$$ nên hình hộp $$OA_1D_1B_1.C_1A_1'D_1'B_1'$$ có ba cạnh $$OA_1, OB_1, OC_1$$ đôi một vuông góc và bằng nhau. Vì vậy, hình hộp đó là hình lập phương có độ dài cạnh bằng $$16$$. Suy ra, độ dài đường chéo $$OD_1'$$ của hình lập phương đó bằng $$16\sqrt{3}$$.

Do chiếc đèn ở vị trí cân bằng nên $$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{P}$$, với $$\vec{P}$$ là trọng lực tác dụng lên chiếc đèn. Suy ra trọng lượng của chiếc đèn là $$\lvert \vec{P}\rvert  = \lvert \overrightarrow{OD_1'}\rvert  = 16\sqrt{3}\text{ (N)}$$.

*Nhận xét.* Gắn hình tứ diện đều vào hình hộp trong trường hợp này giúp việc tính hợp lực $$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{P}$$ là đơn giản vì từ giả thiết suy ra hình hộp là hình lập phương. Tuy nhiên, nếu $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ không đôi một vuông góc với nhau, khi đó hình hộp $$OA_1D_1B_1.C_1A_1'D_1'B_1'$$ không phải là hình lập phương thì việc tính $$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{P}$$ phức tạp hơn nhiều. Vậy nên còn có hướng giải nào khác để khắc phục nhược điểm của cách giải trên không?

**Cách 2.** Gọi $$\vec{F}$$ là hợp lực của $$\vec{F}_1; \vec{F}_2; \vec{F}_3$$. Ta có $$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{F}$$ và:

$$\lvert \vec{F}\rvert ^2 = (\vec{F}_1 + \vec{F}_2 + \vec{F}_3)^2 = \lvert \vec{F}_1\rvert ^2 + \lvert \vec{F}_2\rvert ^2 + \lvert \vec{F}_3\rvert ^2 + 2(\vec{F}_1 \cdot \vec{F}_2 + \vec{F}_1 \cdot \vec{F}_3 + \vec{F}_2 \cdot \vec{F}_3).$$

Vì $$\lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert  = 16\text{ (N)}$$ và $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ đôi một vuông góc nên $$\vec{F}_1 \cdot \vec{F}_2 = \vec{F}_1 \cdot \vec{F}_3 = \vec{F}_2 \cdot \vec{F}_3 = 0$$ và $$\lvert \vec{F}_1\rvert ^2 = \lvert \vec{F}_2\rvert ^2 = \lvert \vec{F}_3\rvert ^2 = 16^2$$. Do đó $$\lvert \vec{F}\rvert ^2 = 3 \cdot 16^2$$, suy ra $$\lvert \vec{F}\rvert  = 16\sqrt{3}$$. Vì đèn ở vị trí cân bằng nên trọng lượng của đèn $$\lvert \vec{P}\rvert  = \lvert \vec{F}\rvert  = 16\sqrt{3}\text{ (N)}$$. Vậy trọng lượng của đèn bằng $$16\sqrt{3}\text{ N}$$.

*Nhận xét.* Nếu như $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ không vuông góc với nhau, để tính được $$\vec{F}_1 \cdot \vec{F}_2;\; \vec{F}_1 \cdot \vec{F}_3;\; \vec{F}_2 \cdot \vec{F}_3$$ chúng ta cần biết góc giữa các lực $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$. Tuy nhiên, nếu việc xác định góc giữa các lực khó khăn thì ta phải xử lí như thế nào?

**Cách 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig03.svg' | relative_url }}" alt="Hình 3 — Quy tắc trọng tâm G của tam giác ABC">
</figure>

Gọi $$A; B; C$$ lần lượt là các điểm sao cho $$\overrightarrow{OA} = \vec{F}_1;\; \overrightarrow{OB} = \vec{F}_2;\; \overrightarrow{OC} = \vec{F}_3$$. Gọi $$G$$ là trọng tâm của tam giác $$ABC$$, $$M$$ là trung điểm của $$BC$$, ta có:

$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG} \Rightarrow \lvert \vec{F}_1 + \vec{F}_2 + \vec{F}_3\rvert  = \lvert \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\rvert  = 3\lvert \overrightarrow{OG}\rvert  = 3OG.$$

Mặt khác:

$$OG^2 = OA^2 - AG^2 = OA^2 - \left(\frac{2}{3} \cdot AM\right)^2 = OA^2 - \left(\frac{2}{3} \cdot AB \cdot \frac{\sqrt{3}}{2}\right)^2 = OA^2 - \left(\frac{OA\sqrt{2}}{\sqrt{3}}\right)^2 = 16^2 \cdot \frac{3}{9} \Rightarrow OG = \frac{16}{\sqrt{3}}.$$

Suy ra $$\lvert \vec{F}_1 + \vec{F}_2 + \vec{F}_3\rvert  = 3OG = 16\sqrt{3}$$. Vì đèn ở vị trí cân bằng nên trọng lượng của đèn là $$\lvert \vec{P}\rvert  = 16\sqrt{3}\text{ N}$$.

*Nhận xét.* Cách giải này đã khắc phục được việc tính toán góc giữa các lực $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$, nhưng đối với bài toán trên ta có thể gắn được vào hệ trục $$Oxyz$$ không?

**Cách 4.** Chọn hệ trục tọa độ $$Oxyz$$ như hình vẽ sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig04.svg' | relative_url }}" alt="Hình 4 — Hệ trục tọa độ Oxyz gắn với hình lập phương">
</figure>

Ta có $$B(16; 0; 0);\; D(0; 16; 0);\; A'(0; 0; 16)$$. Vì $$\overrightarrow{OB} = \vec{F}_1;\; \overrightarrow{OD} = \vec{F}_2;\; \overrightarrow{OA'} = \vec{F}_3$$ nên $$\vec{F}_1(16; 0; 0);\; \vec{F}_2(0; 16; 0);\; \vec{F}_3(0; 0; 16)$$. Do đó:

$$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = (16; 16; 16) \Rightarrow \lvert \vec{P}\rvert  = \lvert \vec{F}_1 + \vec{F}_2 + \vec{F}_3\rvert  = \sqrt{16^2 + 16^2 + 16^2} = 16\sqrt{3}\text{ (N)}.$$

*Nhận xét.* Cách giải trên được áp dụng khi $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ đôi một vuông góc với nhau. Vậy nếu $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ không đôi một vuông góc với nhau còn áp dụng được nữa không? Bây giờ ta xét bài toán sau:

**Thí dụ 2.** *Một chiếc đèn tròn được treo song song với mặt phẳng nằm ngang bởi ba sợi dây không dãn xuất phát từ điểm $$O$$ trên trần nhà lần lượt buộc vào ba điểm $$A, B, C$$ trên đèn tròn sao cho tam giác $$ABC$$ đều. Độ dài của ba đoạn dây $$OA, OB, OC$$ đều bằng $$L$$. Trọng lượng của chiếc đèn là $$24\text{ N}$$ và bán kính của chiếc đèn là $$18\text{ in}$$ ($$1\text{ inch} = 2{,}54\text{ cm}$$). Gọi $$F$$ là độ lớn của các lực căng $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ trên mỗi sợi dây. Khi đó $$F = F(L)$$ là một hàm số với biến số là $$L$$. Tìm chiều dài tối thiểu của mỗi sợi dây (tính bằng inch), biết rằng mỗi sợi dây đó được thiết kế để chịu được lực căng tối đa là $$10\text{ N}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig05.svg' | relative_url }}" alt="Hình 5 — Mô hình Thí dụ 2 với dây dài L và bán kính 18 in">
</figure>

**Lời giải.**

**Cách 1.** Vì tam giác $$ABC$$ là tam giác đều, độ dài ba đoạn dây $$OA, OB, OC$$ đều bằng $$L > 0$$. Ta chọn hệ trục tọa độ $$Gxyz$$ như hình 6, với $$G$$ là trọng tâm tam giác $$ABC$$ và $$H$$ là trung điểm cạnh $$BC$$, trong đó $$A, H$$ nằm trên trục $$Gx$$ và $$O$$ nằm trên trục $$Gz$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art04-fig06.svg' | relative_url }}" alt="Hình 6 — Hệ trục tọa độ Gxyz của hình chóp tam giác đều O.ABC">
</figure>

Bán kính của chiếc đèn là $$18\text{ in}$$ nên $$AG = 18$$, suy ra $$AB = 18\sqrt{3}$$ và $$BH = HC = 9\sqrt{3}$$. Do đó ta có:

$$G(0; 0; 0),\quad A(18; 0; 0),\quad B(-9; 9\sqrt{3}; 0),\quad C(-9; -9\sqrt{3}; 0).$$

Xét tam giác vuông $$AOG$$, suy ra $$OG = \sqrt{OA^2 - AG^2} = \sqrt{L^2 - 18^2}$$ nên $$O\left(0; 0; \sqrt{L^2 - 18^2}\right)$$. Ta có:

$$\overrightarrow{OA} = \left(18; 0; -\sqrt{L^2 - 18^2}\right);\quad \overrightarrow{OB} = \left(-9; 9\sqrt{3}; -\sqrt{L^2 - 18^2}\right);\quad \overrightarrow{OC} = \left(-9; -9\sqrt{3}; -\sqrt{L^2 - 18^2}\right).$$

Suy ra $$\lvert \overrightarrow{OA}\rvert  = \lvert \overrightarrow{OB}\rvert  = \lvert \overrightarrow{OC}\rvert  = L$$ và $$\lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert $$. Tồn tại hằng số $$c \ne 0$$ sao cho $$\vec{F}_1 = c \cdot \overrightarrow{OA}$$, $$\vec{F}_2 = c \cdot \overrightarrow{OB}$$, $$\vec{F}_3 = c \cdot \overrightarrow{OC}$$. Suy ra:

$$\vec{P} = \vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \left(0; 0; -3c\sqrt{L^2 - 18^2}\right).$$

Mà trọng lượng của bóng đèn là $$24\text{ N}$$ nên:

$$\lvert \vec{P}\rvert  = 24 \Leftrightarrow 9c^2(L^2 - 18^2) = 24^2 \Leftrightarrow c = \frac{8}{\sqrt{L^2 - 18^2}},\quad \forall L \in (18; +\infty).$$

Vậy $$F = \lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert  = \dfrac{8L}{\sqrt{L^2 - 18^2}}$$. Xét hàm số $$F = \dfrac{8L}{\sqrt{L^2 - 18^2}}$$ trên $$(18; +\infty)$$, ta có:

$$F' = \frac{-2592}{(L^2 - 18^2)\sqrt{L^2 - 18^2}} < 0,\quad \forall L \in (18; +\infty).$$

Mỗi sợi dây được thiết kế để chịu được lực căng tối đa là $$10\text{ N}$$, suy ra $$F(L) \le 10 \Leftrightarrow F(L) \le F(30) \Leftrightarrow L \ge 30$$. Vậy chiều dài tối thiểu của mỗi sợi dây bằng $$30\text{ in}$$ thoả mãn yêu cầu bài toán.

**Cách 2.** Gọi $$A_1, B_1, C_1$$ lần lượt là các điểm sao cho $$\overrightarrow{OA_1} = \vec{F}_1$$, $$\overrightarrow{OB_1} = \vec{F}_2$$, $$\overrightarrow{OC_1} = \vec{F}_3$$. Khi đó tồn tại số $$k > 0$$ sao cho $$\overrightarrow{OA_1} = k\overrightarrow{OA}$$, $$\overrightarrow{OB_1} = k\overrightarrow{OB}$$, $$\overrightarrow{OC_1} = k\overrightarrow{OC}$$. Suy ra $$F = \lvert \vec{F}_1\rvert  = k \cdot \lvert \overrightarrow{OA}\rvert  = kL$$ $$(1)$$.

Do chiếc đèn ở vị trí cân bằng nên $$\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{P}$$. Gọi $$I$$ là tâm của chiếc đèn hình tròn (cũng là trọng tâm của tam giác đều $$ABC$$). Sử dụng quy tắc trọng tâm ta được:

$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OI} \Leftrightarrow \frac{1}{k}\left(\overrightarrow{OA_1} + \overrightarrow{OB_1} + \overrightarrow{OC_1}\right) = 3\overrightarrow{OI} \Rightarrow \vec{P} = 3k\overrightarrow{OI}.$$

Theo giả thiết trọng lượng chiếc đèn là $$24\text{ N}$$, do đó $$OI = \dfrac{8}{k}$$. Mặt khác, trong hình chóp tam giác đều $$O.ABC$$, $$OI \perp (ABC)$$ nên $$OI = \sqrt{OA^2 - AI^2} = \sqrt{L^2 - 18^2} = \sqrt{L^2 - 324}$$. Suy ra $$k = \dfrac{8}{\sqrt{L^2 - 324}}$$. Thay vào $$(1)$$ ta được $$F = \dfrac{8L}{\sqrt{L^2 - 324}}\text{ (N)}$$, có $$F' = \dfrac{-2592}{(L^2-18^2)\sqrt{L^2-18^2}} < 0$$ với mọi $$L > 18$$. Do $$F(L) \le 10 = F(30)$$ nên $$L \ge 30$$. Vậy chiều dài tối thiểu của mỗi sợi dây là $$30\text{ in}$$.

### Bài tập tương tự

**Câu 1.** Một chiếc đĩa kim loại khối lượng $$4{,}5\text{ kg}$$ được treo bởi ba sợi dây không dãn $$SA, SB, SC$$ sao cho $$S.ABC$$ là hình chóp đều và $$\widehat{ASB} = 60^\circ$$, các lực căng $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ lần lượt trên mỗi dây $$SA, SB, SC$$ có $$\lvert \vec{F}_1\rvert  = \lvert \vec{F}_2\rvert  = \lvert \vec{F}_3\rvert $$. Tính $$\lvert \vec{F}_1\rvert ; \lvert \vec{F}_2\rvert ; \lvert \vec{F}_3\rvert $$. Lấy độ lớn của gia tốc trọng trường $$\lvert \vec{g}\rvert  = 9{,}8\text{ (m/s}^2)$$.

**Câu 2.** Một chiếc đèn tròn được treo song song với mặt phẳng nằm ngang bởi ba sợi dây không dãn xuất phát từ điểm $$O$$ trên trần nhà và lần lượt buộc vào ba điểm $$A, B, C$$ trên đèn tròn sao cho tam giác $$ABC$$ đều và các lực căng $$\vec{F}_1, \vec{F}_2, \vec{F}_3$$ lần lượt trên mỗi dây $$OA, OB, OC$$ đều bằng $$L$$. Trọng lượng chiếc đèn là $$27\text{ N}$$ và bán kính chiếc đèn $$0{,}5\text{ m}$$. Tìm chiều dài tối thiểu của mỗi sợi dây đó được thiết kế để chịu được lực căng tối đa là $$12\text{ N}$$ (chiều dài tính theo đơn vị xăngtimét và làm tròn kết quả đến một chữ số thập phân).
