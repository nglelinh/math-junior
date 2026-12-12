---
layout: thtt_article
title: "Khai thác giả thiết hình học để giải một số bài toán trong mặt phẳng tọa độ (Kỳ 1)"
slug: "khai-thac-gia-thiet-hinh-hoc-de-giai-mot-so-bai-toan-trong-mat-phang-toa-do-ky-1"
section: "Diễn đàn Dạy học Toán"
author: "Dương Đình Dũng (GV THPT Triệu Sơn 4, Thanh Hoá)"
issue: 584
month: 2
year: 2026
magazine_pages: "13–17"
pages: "13–17"
lang: vi
permalink: /thtt/584/khai-thac-gia-thiet-hinh-hoc-de-giai-mot-so-bai-toan-trong-mat-phang-toa-do-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Trong chương VII Toán 10, việc khai thác các tính chất hình học phẳng để định hướng giải bài toán tọa độ giúp rút gọn đáng kể khối lượng tính toán đại số.

## 1. Một số bài toán khai thác tính chất của tam giác, tứ giác

**Bài toán mở đầu.** *Trong mặt phẳng $$Oxy$$, cho $$\triangle ABC$$ có $$B(-4; 1)$$, trọng tâm $$G(1; 1)$$ và đường phân giác trong $$d$$ của $$\widehat{BAC}$$ có phương trình $$x - y - 1 = 0$$. Tìm tọa độ đỉnh $$A$$.*

*Nhận xét:* Gọi $$N$$ là trung điểm $$AC$$ thì $$\overrightarrow{BG} = 2\overrightarrow{GN} \Rightarrow N\left(\dfrac{7}{2}; 1\right)$$. Thay vì lập phương trình góc phức tạp cho $$A(t; t-1)$$, lấy $$B'$$ đối xứng với $$B$$ qua $$d$$ thì $$B' \in AC$$, nên đường thẳng $$AC$$ chính là $$NB'$$ và $$A = NB' \cap d$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art04-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán mở đầu và Thí dụ 1">
</figure>

**Thí dụ 1.** *Cho hình chữ nhật $$ABCD$$ có đường phân giác trong $$\widehat{ABC}$$ đi qua trung điểm $$M$$ của $$AD$$, phương trình $$BM\colon x - y + 2 = 0$$, $$D \in \Delta\colon x + y - 9 = 0$$, hoành độ $$B$$ âm và $$AB$$ đi qua $$E(-1; 2)$$. Tìm tọa độ các đỉnh.*

**Lời giải.** Gọi $$E'$$ đối xứng với $$E$$ qua $$BM$$ thì $$E' \in BC$$. Đường thẳng $$EE'\colon x + y - 1 = 0$$ cắt $$BM$$ tại $$H\left(-\dfrac{1}{2}; \dfrac{3}{2}\right)$$, suy ra $$E'(0; 1)$$. Đặt $$B(b; b + 2)$$ ($$b < 0$$). Từ $$BE \perp BE'$$ có $$2b(b + 1) = 0 \Rightarrow b = -1 \Rightarrow B(-1; 1)$$ và $$AB\colon x + 1 = 0$$.

Gọi $$A(-1; a)$$ ($$a \ne 1$$) và $$D(d; 9 - d)$$, suy ra $$M\left(\dfrac{d - 1}{2}; \dfrac{9 - d + a}{2}\right) \in BM \Rightarrow a - 2d + 6 = 0$$. Lại có $$AB \perp AD \Rightarrow 9 - d - a = 0$$. Giải hệ được $$a = 4, d = 5$$. Vậy $$A(-1; 4), B(-1; 1), C(5; 1), D(5; 4)$$.

**Thí dụ 2.** *Cho $$\triangle ABC$$ có trực tâm $$H(3; 0)$$, trung điểm $$BC$$ là $$I(6; 1)$$, đường thẳng $$AH\colon x + 2y - 3 = 0$$. Gọi $$D, E$$ là chân đường cao từ $$B, C$$; đường thẳng $$DE\colon x - 2 = 0$$ và $$D$$ có tung độ dương. Tìm tọa độ $$A, B, C$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art04-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 và Thí dụ 3">
</figure>

**Lời giải.** Gọi $$K$$ là trung điểm $$AH$$ (tâm $$(AEHD)$$); $$I$$ là tâm $$(BCDE)$$. Do $$IK \perp ED$$ nên $$IK\colon y - 1 = 0$$, cắt $$AH$$ tại $$K(1; 1) \Rightarrow A(-1; 2)$$.

Đặt $$D(2; d) \in DE$$ ($$d > 0$$). Từ $$KA = KD \Leftrightarrow 5 = 1 + (d - 1)^2 \Rightarrow d = 3 \Rightarrow D(2; 3)$$. Khi đó $$AD\colon x - 3y + 7 = 0$$ và $$BC\colon 2x - y - 11 = 0$$ (qua $$I$$, vuông góc $$AH$$), cắt nhau tại $$C(8; 5)$$, suy ra $$B(4; -3)$$.

**Thí dụ 3.** *Cho hình vuông $$ABCD$$ tâm $$I$$, trung điểm $$AB$$ là $$M(0; 3)$$, trung điểm $$CI$$ là $$J(1; 0)$$, $$D \in \Delta\colon x - y + 1 = 0$$. Tìm tọa độ các đỉnh.*

**Lời giải.** Gọi $$N$$ là trung điểm $$CD$$, $$(C)$$ là đường tròn ngoại tiếp hình chữ nhật $$AMND$$ (đường kính $$AN$$ và $$MD$$). Vì $$NJ \parallel DI \perp AC$$ nên $$J \in (C)$$, suy ra $$JM \perp JD$$.

Đặt $$D(t; t + 1) \in \Delta$$. Từ $$\overrightarrow{JD} \cdot \overrightarrow{JM} = 0 \Leftrightarrow -(t - 1) + 3(t + 1) = 0 \Rightarrow t = -2 \Rightarrow D(-2; -1)$$. Ta có $$DM = 2\sqrt{5} = \dfrac{a\sqrt{5}}{2} \Rightarrow a = 4$$. Tìm $$A(x; y)$$ thỏa $$AM = 2, AD = 4$$ và kiểm tra điều kiện $$J(1; 0)$$, thu được $$A(-2; 3), B(2; 3), C(2; -1), D(-2; -1)$$.

## 2. Một số bài toán liên quan đến đường tròn

Cho $$\triangle ABC$$ nội tiếp $$(I)$$, trực tâm $$H$$, trọng tâm $$G$$, chân đường cao $$N, F, P$$ trên $$BC, AB, AC$$; $$M, K$$ là trung điểm $$BC, AH$$; $$AH$$ cắt $$(I)$$ tại $$D$$, đường kính $$AE$$. Khi đó có các tính chất quen thuộc:
- i) $$E$$ đối xứng với $$H$$ qua $$M$$;
- ii) $$BCDE$$ là hình thang cân;
- iii) $$D$$ đối xứng với $$H$$ qua $$BC$$;
- iv) $$MK \perp FP$$ (tức $$AI \perp FP$$);
- v) Đường tròn ngoại tiếp các tam giác $$ABC, HBC, HBA, HAC$$ có cùng bán kính;
- vi) $$\overrightarrow{HG} = 2\overrightarrow{GI}$$ (đường thẳng Euler).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art04-fig03.svg' | relative_url }}" alt="Tính chất trực tâm, đường tròn ngoại tiếp và đường thẳng Euler">
</figure>

**Thí dụ 4.** *Cho $$\triangle ABC$$ có $$BC\colon x - y - 4 = 0$$, trực tâm $$H(2; 0)$$, tâm ngoại tiếp $$I(3; 0)$$, hoành độ $$B \le 3$$. Lập phương trình cạnh $$AB$$.*

**Lời giải.** Từ $$\overrightarrow{HG} = 2\overrightarrow{GI} \Rightarrow G\left(\dfrac{8}{3}; 0\right)$$. Trung điểm $$M$$ của $$BC$$ là giao của $$BC$$ và đường thẳng $$MI\colon x + y - 3 = 0$$, nên $$M\left(\dfrac{7}{2}; -\dfrac{1}{2}\right)$$. Từ $$\overrightarrow{AG} = 2\overrightarrow{GM} \Rightarrow A(1; 1)$$. Đặt $$B(b; b - 4)$$ ($$b \le 3$$) thỏa $$IB^2 = IA^2 = 5 \Rightarrow b = 2 \Rightarrow B(2; -2)$$. Phương trình $$AB\colon 3x + y - 4 = 0$$.

**Thí dụ 5.** *Cho $$\triangle ABC$$ có trung điểm $$BC$$ là $$M(3; -1)$$, $$E(-1; -3)$$ thuộc đường cao từ $$B$$, $$AC$$ qua $$F(1; 3)$$, đường kính ngoại tiếp $$AD$$ với $$D(4; -2)$$. Tìm tọa độ $$A, B, C$$.*

**Lời giải.** Vì $$M$$ là trung điểm $$DH$$ nên $$H(2; 0)$$. Suy ra $$BH$$ (qua $$H, E$$) có phương trình $$x - y - 2 = 0$$; $$AC$$ (qua $$F$$, vuông góc $$BH$$) có phương trình $$x + y - 4 = 0$$. Từ $$B(b; b - 2), C(c; 4 - c)$$ có trung điểm $$M(3; -1)$$ giải được $$B(1; -1), C(5; -1)$$. Đường thẳng $$AH\colon x - 2 = 0$$ cắt $$AC$$ tại $$A(2; 2)$$.

**Thí dụ 6.** *Cho $$\triangle ABC$$ nội tiếp $$(T)\colon (x - 1)^2 + (y - 2)^2 = 25$$, chân đường cao từ $$A, B$$ là $$K(-1; 1), H(2; 5)$$, hoành độ $$C$$ dương. Tìm $$A, B, C$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art04-fig04.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6 và Thí dụ 7">
</figure>

**Lời giải.** Tâm $$(T)$$ là $$I(1; 2)$$. Vì $$IC \perp HK$$ (do $$HK$$ song song tiếp tuyến tại $$C$$), đường thẳng $$IC$$ có vectơ pháp tuyến $$\overrightarrow{KH} = (3; 4)$$, phương trình $$3x + 4y - 11 = 0$$, cắt $$(T)$$ tại $$C(5; -1)$$ ($$x_C > 0$$). Tiếp đó $$AC$$ (qua $$C, H$$) có phương trình $$2x + y - 9 = 0$$ cắt $$(T)$$ tại $$A(1; 7)$$; $$BC$$ (qua $$C, K$$) có phương trình $$x + 3y - 2 = 0$$ cắt $$(T)$$ tại $$B(-4; 2)$$.

**Thí dụ 7.** *Cho đường tròn $$(C)\colon x^2 + y^2 = 25$$ ngoại tiếp $$\triangle ABC$$ nhọn, chân đường cao từ $$B, C$$ là $$M(-1; -3), N(2; -3)$$, tung độ $$A$$ âm. Tìm $$A, B, C$$.*

**Lời giải.** Gọi trực tâm $$H(a; b)$$. Các điểm $$P, Q$$ đối xứng với $$H$$ qua $$AB, AC$$ lần lượt là $$P(4 - a; -6 - b)$$ và $$Q(-2 - a; -6 - b)$$ đều thuộc $$(C)$$, nên:

$$\begin{cases} (4 - a)^2 + (6 + b)^2 = 25 \\ (2 + a)^2 + (6 + b)^2 = 25 \end{cases} \Leftrightarrow \left[\begin{aligned} &a = 1, b = -2 \\ &a = 1, b = -10. \end{aligned}\right.$$

Vì $$\triangle ABC$$ nhọn nên loại $$H(1; -10)$$ (khi đó $$\overrightarrow{HM} \cdot \overrightarrow{HN} > 0$$), nhận $$H(1; -2)$$. Suy ra $$AC\colon 2x + y + 5 = 0$$, $$AB\colon x - y - 5 = 0$$, giao tại $$A(0; -5)$$. Dùng $$\overrightarrow{AH} = 2\overrightarrow{OI}$$ tìm được trung điểm $$BC$$ là $$I\left(\dfrac{1}{2}; \dfrac{3}{2}\right)$$, phương trình $$BC\colon x + 3y - 5 = 0$$, cắt $$AB, AC$$ tại $$B(5; 0), C(-4; 3)$$.

*(Kỳ sau đăng tiếp)*
