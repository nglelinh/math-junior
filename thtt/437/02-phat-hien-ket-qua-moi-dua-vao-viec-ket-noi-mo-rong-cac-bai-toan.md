---
layout: thtt_article
title: "Phát hiện kết quả mới dựa vào việc kết nối, mở rộng các bài toán"
slug: "02-phat-hien-ket-qua-moi-dua-vao-viec-ket-noi-mo-rong-cac-bai-toan"
section: "Dành cho Trung học cơ sở"
author: "Phạm Tuấn Khải (Hà Nội)"
issue: 437
month: "11"
year: 2013
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/437/02-phat-hien-ket-qua-moi-dua-vao-viec-ket-noi-mo-rong-cac-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong quá trình học tập, chúng ta thường gặp và giải rất nhiều bài toán. Các bài toán đôi khi "na ná" nhau. Tuy nhiên, có những bạn để ý thấy điều này và có những bạn thì lại không nhận ra. Điều này tạo nên "sự khác biệt". Chúng ta cùng theo dõi bài toán sau.

**Bài toán 1.** *Cho tam giác $ABC$ có hai đường phân giác trong là $BB_1, CC_1$ và $M$ là trung điểm của đoạn thẳng $B_1C_1$. Chứng minh rằng khoảng cách từ $M$ đến $BC$ bằng tổng khoảng cách từ $M$ đến $AB$ và $AC$.*

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Ta kẻ lần lượt: $MI, B_1B_2, C_1C_2$ vuông góc với $BC$; $MK, B_1B_0$ vuông góc với $AB$; $ML, C_1C_0$ vuông góc với $AC$.

Theo tính chất đường phân giác của một góc ta có $B_1B_2 = B_1B_0$ và $C_1C_2 = C_1C_0$.

Ta nhận thấy $MI, MK, ML$ lần lượt là đường trung bình của hình thang $B_1B_2C_2C_1$ và của các tam giác $C_1B_1B_0, B_1C_1C_0$. Suy ra

$$MK + ML = \frac{B_1B_0 + C_1C_0}{2} = \frac{B_1B_2 + C_1C_2}{2} = MI. \quad \blacksquare$$

Nếu chỉ dừng lại ở bài toán này thì chắc chắn đa số chúng ta đều không "lăn tăn" gì, nhưng một số bạn tiếp tục gặp bài toán sau.

**Bài toán 2.** *Cho tam giác $ABC$ có hai đường phân giác trong là $BB_1, CC_1$ và $M$ là điểm nằm trên đoạn thẳng $B_1C_1$ thỏa mãn đẳng thức $MB_1 = 3MC_1$. Chứng minh rằng khoảng cách từ $M$ đến $BC$ bằng tổng khoảng cách từ $M$ đến $AB$ và $AC$.*

**Lời giải.** Kẻ các đường vuông góc như ở Hình 1.

Không giảm tổng quát, giả sử $C_1C_2 \le B_1B_2$, kẻ $C_1H$ vuông góc với $B_1B_2$, $C_1H$ cắt $MI$ tại $E$, $E$ thuộc đoạn thẳng $MI$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Tam giác $C_1B_1H$ có $ME \parallel B_1H$ và $MB_1 = 3MC_1$ nên $\dfrac{ME}{B_1H} = \dfrac{MC_1}{C_1B_1} = \dfrac{1}{4}$, suy ra $ME = \dfrac{B_1H}{4}$.

Tương tự với các tam giác $C_1B_1B_0$ và $B_1C_1C_0$, ta có $\dfrac{MK}{B_1B_0} = \dfrac{MC_1}{C_1B_1} = \dfrac{1}{4}$; $\dfrac{ML}{C_1C_0} = \dfrac{MB_1}{C_1B_1} = \dfrac{3}{4}$.

Suy ra

$$\frac{MK}{B_1B_2} = \frac{MK}{B_1B_0} = \frac{1}{4} \Rightarrow B_1B_2 = 4MK; \qquad \frac{ML}{C_1C_2} = \frac{ML}{C_1C_0} = \frac{3}{4} \Rightarrow C_1C_2 = \frac{4}{3}ML.$$

Do đó

$$ME = \frac{B_1H}{4} = \frac{B_1B_2 - C_1C_2}{4} = \frac{4MK - \dfrac{4}{3}ML}{4} = MK - \frac{1}{3}ML.$$

Suy ra

$$MI = ME + EI = ME + C_1C_2 = MK - \frac{1}{3}ML + \frac{4}{3}ML = MK + ML. \quad \blacksquare$$

Đến đây, bạn nào sẽ "dừng lại" và bạn nào sẽ "đi tiếp"? Nếu dừng lại thì thật đáng tiếc bởi vì bạn sẽ không nhận được gì nhiều.

Chúng ta thấy hai bài toán chỉ khác nhau duy nhất ở vị trí của điểm $M$ trên đoạn thẳng $B_1C_1$. Dùng các đường kẻ phụ trong Bài toán 1 cũng nhanh chóng giúp chúng ta tìm được lời giải cho Bài toán 2. Đặc biệt, tiếp tục mở rộng suy nghĩ chúng ta phát biểu và chứng minh được ngay một kết quả tổng quát.

**Bài toán 3.** *Cho tam giác $ABC$ có hai đường phân giác trong là $BB_1, CC_1$ và $M$ là một điểm bất kì nằm trên đoạn thẳng $B_1C_1$. Chứng minh rằng khoảng cách từ $M$ đến $BC$ bằng tổng khoảng cách từ $M$ đến $AB$ và $AC$.*

Lời giải của Bài toán 3 xin dành cho các bạn. Trong quá trình tìm tòi, kết quả mà bạn phát hiện có thể không phải là điều mới mẻ nhưng quan trọng là bạn đã tự tìm được nó.

Một số bạn sẽ bằng lòng với thành quả ban đầu này, tuy nhiên trong tam giác không chỉ có một đoạn thẳng có tính chất như trên, tiếp tục mở rộng ta có ngay Bài toán 4.

**Bài toán 4.** *Cho tam giác $ABC$ có ba đường phân giác trong là $AA_1, BB_1, CC_1$ và $M$ là một điểm bất kì nằm trên các cạnh của tam giác $A_1B_1C_1$. Chứng minh rằng khoảng cách từ $M$ đến một cạnh của tam giác $ABC$ bằng tổng khoảng cách từ $M$ đến hai cạnh còn lại.*

Bây giờ, một câu hỏi tiếp theo là "bài toán đảo của Bài toán 3 có đúng không?". Chúng ta cùng xem xét nhé.

**Bài toán 5.** *Cho tam giác $ABC$, điểm $M$ nằm trong tam giác sao cho khoảng cách từ $M$ đến $BC$ bằng tổng khoảng cách từ $M$ đến $AB$ và $AC$. Chứng minh rằng $M$ nằm trên đoạn thẳng $B_1C_1$, trong đó $BB_1$ và $CC_1$ là hai đường phân giác trong của tam giác $ABC$.*

**Lời giải.** Giả sử điểm $M$ không nằm trên đoạn thẳng $B_1C_1$, như vậy thì $M$ nằm trong tam giác $AB_1C_1$ hoặc $M$ nằm trong tứ giác $BC_1B_1C$.

**1)** Trường hợp $M$ nằm trong tam giác $AB_1C_1$ (h. 3). Ta có $MI$ cắt $B_1C_1$ tại $M_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Trường hợp M nằm trong tam giác AB₁C₁">
  <figcaption>Hình 3</figcaption>
</figure>

Lần lượt kẻ $M_0L_0 \perp AC$; $M_0K_0 \perp AB$. Khi đó $M_0L_0 > ML$; $M_0K_0 > MK$. Do $M_0 \in B_1C_1$ nên $M_0I = M_0L_0 + M_0K_0$ (Bài toán 3).

Ta có $MI > M_0I = M_0L_0 + M_0K_0 > ML + MK$, tức là $MI > ML + MK$, mâu thuẫn với giả thiết.

**2)** Trường hợp $M$ nằm trong tứ giác $BC_1B_1C$ (h. 4). Ta có $IM$ kéo dài cắt $B_1C_1$ tại $M_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Trường hợp M nằm trong tứ giác BC₁B₁C">
  <figcaption>Hình 4</figcaption>
</figure>

Lần lượt kẻ $M_0L_0 \perp AC$; $M_0K_0 \perp AB$. Khi đó $M_0L_0 < ML$; $M_0K_0 < MK$.

Ta có $MI < M_0I = M_0L_0 + M_0K_0 < ML + MK$, tức là $MI < ML + MK$, mâu thuẫn với giả thiết.

Vậy điểm $M$ phải nằm trên đoạn thẳng $B_1C_1$. $\blacksquare$

Các bạn còn băn khoăn điều gì nữa không? Sau đây là một số câu hỏi và bài tập áp dụng xin dành cho bạn đọc.

**Câu hỏi 1.** Bài toán đảo của Bài toán 4 có đúng không?

**Câu hỏi 2.** Trên đây mới chỉ là các kết quả gắn với phân giác trong của tam giác, điều gì sẽ xảy ra khi ta xét các phân giác ngoài? Tòa soạn sẽ chờ hồi âm của các bạn.

**Bài tập 1.** *Cho tam giác $ABC$ vuông tại $A$, có hai phân giác trong $BB_1, CC_1$ và $M$ là một điểm bất kì nằm trên đoạn $B_1C_1$. Từ $M$ lần lượt hạ các đường vuông góc $MH, MI, ML$ tới $BC, AB, AC$. Chứng minh rằng $MH \ge 2\sqrt{MI \cdot ML}$.*

**Bài tập 2.** *Cho tam giác $ABC$ vuông cân tại $A$, có hai phân giác trong $BD, CE$. Trên $DE$ lấy điểm $I$. Biết diện tích hai tam giác $AIB, AIC$ lần lượt là $S_1, S_2$. Tính diện tích tam giác $ABC$ theo $S_1, S_2$.*

Các bạn đã nhận ra "sự khác biệt" được nhắc đến ở đầu bài viết chưa? Chúc các bạn luôn yêu thích và học giỏi môn Toán.
