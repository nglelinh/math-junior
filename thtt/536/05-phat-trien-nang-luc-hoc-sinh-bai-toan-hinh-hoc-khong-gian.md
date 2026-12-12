---
layout: thtt_article
title: "Phát triển năng lực học sinh qua việc khai thác một bài toán hình học không gian"
slug: "05-phat-trien-nang-luc-hoc-sinh-bai-toan-hinh-hoc-khong-gian"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Tiến Tiến – Hoàng Thị Năm (GV THPT Gia Viễn B, Ninh Bình)"
issue: 536
month: 2
year: 2022
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/536/05-phat-trien-nang-luc-hoc-sinh-bai-toan-hinh-hoc-khong-gian/
---

Trong quá trình dạy học ở trường phổ thông, việc lựa chọn được một bài toán cơ bản và sau đó khai thác, phát triển bài toán là việc làm cần thiết vừa khơi dậy trí tò mò, khám phá của học sinh vừa góp phần nâng cao kiến thức, phát triển năng lực cho học sinh. Với khuôn khổ bài viết này, chúng tôi sẽ giới thiệu một bài toán như vậy. Đó là, bài toán về mặt cầu ngoại tiếp hình hộp chữ nhật.

## I. Bài toán mở đầu

*Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a$, $AD = b$ và $AA' = c$. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp hình hộp chữ nhật đó.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-1.svg' | relative_url }}" alt="Hình hộp chữ nhật ABCD.A'B'C'D' và tâm mặt cầu ngoại tiếp I">
  <figcaption>Hình 1 — Mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$.</figcaption>
</figure>

Ta có các đường chéo $AC', A'C, BD', B'D$ của hình hộp chữ nhật bằng nhau và cắt nhau tại trung điểm của mỗi đường. Gọi $I$ là trung điểm của $A'C$ thì $IA = IB = IC = ID = IA' = IB' = IC' = ID'$. Suy ra $I$ là tâm của mặt cầu ngoại tiếp hình hộp chữ nhật đã cho. Ta lại có:

$$A'C^2 = A'A^2 + AC^2 = A'A^2 + AB^2 + AD^2 \implies A'C^2 = a^2 + b^2 + c^2.$$

Bán kính của mặt cầu ngoại tiếp hình hộp chữ nhật đã cho là:

$$R = \frac{1}{2}A'C = \frac{1}{2}\sqrt{AB^2 + AD^2 + AA'^2} = \frac{1}{2}\sqrt{a^2 + b^2 + c^2}.$$

## II. Khai thác bài toán

### 2.1. Đặc biệt hóa

a) Mặt cầu ngoại tiếp hình lập phương cạnh $a$ có bán kính là $R = \dfrac{\sqrt{3}}{2}a$.  
b) Hình lập phương nội tiếp mặt cầu bán kính $R$ có cạnh là $a = \dfrac{2\sqrt{3}}{3}R$.

### 2.2. Lời bàn

a) Chúng ta đã biết tâm $I$ của mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ cũng chính là trung điểm của các đoạn thẳng $A'C, AC', B'D, BD'$ và $OO'$.  
b) Mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ cũng chính là mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ và cũng là mặt cầu ngoại tiếp hình chóp $A'.ABCD$ và các tứ diện $A'ABD, A'ABC, A'BCD, ACB'D'$.

### 2.3. Khai thác và phát triển bài toán

Từ mô hình trong bài toán mở đầu, chúng ta sẽ khai thác kết quả đối với ba mô hình: Hình lăng trụ đứng, hình chóp có cạnh bên vuông góc với đáy và hình tứ diện gần đều.

#### a) Đối với hình lăng trụ đứng

*Nhận xét 1.* Trong bài toán mở đầu, mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ cũng chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ nên ta có bài toán:

**Bài toán 1.1.** *Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông tại $A$. Xác định tâm và tính bán kính $R$ của mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ theo $AB, AC, AA'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-2.svg' | relative_url }}" alt="Hình lăng trụ đứng ABC.A'B'C' đáy vuông tại A">
  <figcaption>Hình 2 — Mặt cầu ngoại tiếp hình lăng trụ đứng đáy tam giác vuông.</figcaption>
</figure>

**Kết quả 1.1.** Mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ có bán kính $R = \dfrac{1}{2}\sqrt{AB^2 + AC^2 + A'A^2}$ và tâm được xác định bằng một trong hai cách sau:
- *Cách 1:* Tâm mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ là giao điểm của $B'C$ với $BC'$.
- *Cách 2:* Tâm mặt cầu ngoại tiếp hình lăng trụ $ABC.A'B'C'$ là trung điểm của đoạn nối trung điểm của $BC$ và $B'C'$ (hai cạnh huyền của hai đáy).

*Nhận xét 2.* Trong bài toán mở đầu, đáy $ABCD$ là hình chữ nhật nên $AC$ và $BD$ chính là đường kính đường tròn ngoại tiếp đáy $ABCD$, và để ý rằng $AB^2 + AD^2 = BD^2 = AC^2$. Trong bài toán 1.1, tam giác $ABC$ vuông tại $A$ nên $BC$ chính là cạnh huyền và là đường kính của đường tròn ngoại tiếp tam giác $ABC$, lúc này để ý $AB^2 + AC^2 = BC^2$. Vì vậy, tổng quát hóa bài toán mở đầu và bài toán 1.1, chúng ta có bài toán sau:

**Bài toán 1.2.** *Cho hình lăng trụ đứng $A_1A_2\dots A_n.A'_1A'_2\dots A'_n$ có đáy là đa giác nội tiếp đường tròn bán kính $r$. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp hình lăng trụ đã cho.*

**Kết quả 1.2.** Mặt cầu ngoại tiếp hình lăng trụ đã cho có bán kính $R = \dfrac{1}{2}\sqrt{A'_1A_1^2 + (2r)^2}$, còn tâm $I$ được xác định như sau:
- *Bước 1:* Xác định tâm $H$ và tâm $H'$ của đường tròn ngoại tiếp các đa giác $A_1A_2\dots A_n$ và $A'_1A'_2\dots A'_n$ (đường thẳng $HH'$ là trục của đường tròn ngoại tiếp hai đáy).
- *Bước 2:* Xác định trung điểm $I$ của đoạn thẳng $HH'$. Khi đó $I$ chính là tâm của mặt cầu ngoại tiếp hình lăng trụ.

#### b) Đối với hình chóp có cạnh bên vuông góc với đáy

*Nhận xét 3.* Trong bài toán mở đầu, hình chóp $A'.ABCD$ có đáy $ABCD$ là hình chữ nhật và cạnh bên $A'A$ vuông góc với đáy, và mặt cầu ngoại tiếp hình chóp $A'.ABCD$ chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ nên ta có bài toán:

**Bài toán 1.3.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật và cạnh bên $SA$ vuông góc với mặt phẳng đáy $(ABCD)$. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp hình chóp $S.ABCD$ theo $SA, AB, AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-3.svg' | relative_url }}" alt="Hình chóp S.ABCD có SA vuông góc đáy hình chữ nhật">
  <figcaption>Hình 3 — Hình chóp $S.ABCD$ với $SA \perp (ABCD)$.</figcaption>
</figure>

**Kết quả 1.3.** Mặt cầu ngoại tiếp hình chóp có bán kính $R = \dfrac{1}{2}SC = \dfrac{1}{2}\sqrt{SA^2 + AB^2 + AD^2}$ và tâm $I$ của mặt cầu là trung điểm của đoạn thẳng $SC$.

*Nhận xét 4.* Trong bài toán mở đầu, hình chóp $A'.ABD$ có đáy $ABD$ là tam giác vuông tại $B$, cạnh bên $A'A$ vuông góc với đáy, và mặt cầu ngoại tiếp hình chóp $A'.ABD$ cũng chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ nên ta có bài toán:

**Bài toán 1.4.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $B$ và cạnh bên $SA$ vuông góc với mặt phẳng $(ABC)$. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp hình chóp $S.ABC$ theo $SA, BA, BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-4.svg' | relative_url }}" alt="Hình chóp S.ABC có đáy vuông tại B và SA vuông góc đáy">
  <figcaption>Hình 4 — Hình chóp $S.ABC$ với $\triangle ABC$ vuông tại $B$, $SA \perp (ABC)$.</figcaption>
</figure>

**Kết quả 1.4.** Mặt cầu ngoại tiếp hình chóp có bán kính $R = \dfrac{1}{2}\sqrt{SA^2 + BA^2 + BC^2}$ và tâm $I$ của mặt cầu là trung điểm của cạnh $SC$.

*Nhận xét 5.* Trong bài toán mở đầu, hình chóp $A'.ABC$ có đáy $ABC$ là tam giác vuông tại $A$, cạnh bên $A'A$ vuông góc với đáy, và mặt cầu ngoại tiếp hình chóp $A'.ABC$ cũng chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ nên ta có bài toán:

**Bài toán 1.5.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $A$ và cạnh bên $SA$ vuông góc với đáy. Xác định tâm và tính bán kính $R$ của mặt cầu ngoại tiếp hình chóp $S.ABC$ theo $SA, AB, AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-5.svg' | relative_url }}" alt="Hình chóp S.ABC có đáy vuông tại A và SA vuông góc đáy">
  <figcaption>Hình 5 — Hình chóp $S.ABC$ với $SA, AB, AC$ đôi một vuông góc.</figcaption>
</figure>

**Kết quả 1.5.** Mặt cầu ngoại tiếp hình chóp có bán kính $R = \dfrac{1}{2}\sqrt{SA^2 + AB^2 + AC^2}$ và tâm $I$ của mặt cầu là trung điểm của đoạn thẳng $SD$, trong đó $D$ là đỉnh còn lại của hình chữ nhật $ABDC$.

*Nhận xét 6.* Tổng quát các bài toán 1.3, 1.4, 1.5 cho trường hợp đáy là đa giác nội tiếp đường tròn:

**Bài toán 1.6.** *Cho hình chóp $S.A_1A_2\dots A_n$ có đáy là đa giác nội tiếp đường tròn bán kính $r$ và cạnh bên $SA_1$ vuông góc với đáy. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp hình chóp $S.A_1A_2\dots A_n$.*

**Kết quả 1.6.** Gọi $K$ là tâm đường tròn ngoại tiếp đa giác $A_1A_2\dots A_n$. Mặt cầu ngoại tiếp hình chóp $S.A_1A_2\dots A_n$ có bán kính $R = \dfrac{1}{2}\sqrt{SA_1^2 + (2r)^2}$, còn tâm $I$ được xác định bằng 3 bước: (1) xác định tâm $K$ của đường tròn ngoại tiếp đáy; (2) từ $K$ kẻ đường thẳng $d \parallel SA_1$; (3) giao điểm $I$ của mặt phẳng trung trực cạnh $SA_1$ với $d$ chính là tâm mặt cầu ngoại tiếp.

#### c) Đối với tứ diện gần đều

*Nhận xét 7.* Trong bài toán mở đầu, các tứ diện $A'C'BD$ và $ACB'D'$ là những tứ diện gần đều và $A'C'^2 + A'B^2 + A'D^2 = 2(AB^2 + AD^2 + AA'^2)$. Do đó, mặt cầu ngoại tiếp các tứ diện gần đều đó cũng chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$.

**Bài toán 1.7.** *Cho tứ diện gần đều $ABCD$ có $AB = CD = a$; $AC = BD = b$; $AD = BC = c$. Xác định tâm $I$ và tính bán kính $R$ của mặt cầu ngoại tiếp tứ diện $ABCD$ theo $a, b, c$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-05-6.svg' | relative_url }}" alt="Tứ diện gần đều ABCD và tâm mặt cầu ngoại tiếp I">
  <figcaption>Hình 6 — Tứ diện gần đều $ABCD$ và tâm mặt cầu ngoại tiếp $I$.</figcaption>
</figure>

**Kết quả 1.7.** Mặt cầu ngoại tiếp tứ diện gần đều $ABCD$ có bán kính

$$R = \sqrt{\frac{a^2 + b^2 + c^2}{8}}$$

và tâm $I$ là trung điểm của đoạn thẳng nối hai trung điểm của một cặp cạnh đối ($AB$ và $CD$, hoặc $AC$ và $BD$, hoặc $AD$ và $BC$).

*Đặc biệt:* Mặt cầu ngoại tiếp tứ diện đều cạnh $a$ có bán kính $R = \sqrt{\dfrac{3}{8}}a = \dfrac{\sqrt{6}}{4}a$. Tứ diện đều nội tiếp mặt cầu bán kính $R$ có cạnh $a = \dfrac{2\sqrt{6}R}{3}$.

### 2.4. Một số kết quả thường dùng

a) Đường tròn ngoại tiếp tam giác $ABC$ có bán kính $R = \dfrac{BC}{2\sin A} = \dfrac{CA}{2\sin B} = \dfrac{AB}{2\sin C}$.  
b) Đường tròn ngoại tiếp đa giác đều $n$ cạnh có bán kính $R = \dfrac{a}{2\sin\frac{\pi}{n}}$, với $a$ là độ dài cạnh của đa giác đều đó.

## III. Thí dụ minh họa

**Thí dụ 1** *(Đề tham khảo THPT Quốc gia 2017).* Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a, AD = 2a$ và $AA' = 2a$. Tính bán kính $R$ của mặt cầu ngoại tiếp tứ diện $ABB'C'$.  
**A.** $R = 3a$. &emsp; **B.** $R = \dfrac{3a}{4}$. &emsp; **C.** $R = \dfrac{3a}{2}$. &emsp; **D.** $R = 2a$.

*Hướng dẫn.* Mặt cầu ngoại tiếp tứ diện $ABB'C'$ cũng chính là mặt cầu ngoại tiếp hình hộp chữ nhật $ABCD.A'B'C'D'$ nên theo kết quả bài toán mở đầu ta có $R = \dfrac{1}{2}\sqrt{A'A^2 + AB^2 + AD^2} = \dfrac{3a}{2}$. Chọn **C**.

**Thí dụ 2** *(Đề thi HSG 12 năm học 2016–2017, Sở GD&ĐT Phú Thọ).* Tính theo $a$ thể tích khối cầu ngoại tiếp tứ diện $OABC$, biết các cạnh $OA, OB, OC$ đôi một vuông góc và $OA = a, OB = a\sqrt{3}, OC = 2a\sqrt{3}$.  
**A.** $2a^3$. &emsp; **B.** $6\pi a^3$. &emsp; **C.** $8\pi a^3$. &emsp; **D.** $\dfrac{32\pi a^3}{3}$.

*Hướng dẫn.* Tứ diện $OABC$ có $OA, OB, OC$ đôi một vuông góc nên theo kết quả 1.5, $R = \dfrac{1}{2}\sqrt{OA^2 + OB^2 + OC^2} = 2a$. Thể tích khối cầu là $V = \dfrac{4}{3}\pi R^3 = \dfrac{32\pi a^3}{3}$. Chọn **D**.

**Thí dụ 3.** Cho hình chóp $S.ABC$ có $AB = a, AC = 2a, \widehat{BAC} = 60^\circ$, cạnh bên $SA$ vuông góc với đáy $(ABC)$ và $SA = \sqrt{3}a$. Tính bán kính của mặt cầu ngoại tiếp hình chóp $S.ABC$.  
**A.** $\dfrac{\sqrt{7}a}{2}$. &emsp; **B.** $\dfrac{\sqrt{55}a}{6}$. &emsp; **C.** $\dfrac{\sqrt{10}a}{2}$. &emsp; **D.** $\dfrac{\sqrt{11}a}{2}$.

*Hướng dẫn.* Ta có $BC^2 = AB^2 + AC^2 - 2AB\cdot AC\cos\widehat{BAC} \implies BC = a\sqrt{3}$. Đường tròn ngoại tiếp $\triangle ABC$ có bán kính $r = \dfrac{BC}{2\sin A} = a$. Theo kết quả 1.6, $R = \dfrac{1}{2}\sqrt{SA^2 + (2r)^2} = \dfrac{\sqrt{7}a}{2}$. Chọn **A**.

**Thí dụ 4** *(Đề thi HSG 12 năm học 2017–2018, Sở GD&ĐT Nam Định).* Cho hình chóp $S.ABC$ có $AB = 3a, AC = 3\sqrt{3}a, BC = 6a$. Hình chiếu của $S$ lên mặt phẳng $(ABC)$ là điểm $H$ thỏa mãn $\widehat{AHB} = \widehat{BHC} = \widehat{CHA} = 120^\circ$. Biết tổng diện tích các mặt cầu ngoại tiếp hình chóp $S.AHB, S.BHC, S.CHA$ bằng $288\pi a^2$. Thể tích khối chóp $S.ABC$ là:  
**A.** $9\sqrt{3}a^3$. &emsp; **B.** $6\sqrt{3}a^3$. &emsp; **C.** $3\sqrt{3}a^3$. &emsp; **D.** $12\sqrt{3}a^3$.

*Hướng dẫn.* Đường tròn ngoại tiếp các tam giác $AHB, BHC, CHA$ có bán kính lần lượt là:

$$r_1 = \frac{AB}{2\sin\widehat{AHB}} = a\sqrt{3}, \qquad r_2 = \frac{BC}{2\sin\widehat{BHC}} = 2\sqrt{3}a, \qquad r_3 = \frac{CA}{2\sin\widehat{CHA}} = 3a.$$

Đặt $SH = h$. Theo kết quả 1.6, các mặt cầu ngoại tiếp $S.AHB, S.BHC, S.CHA$ có bán kính:

$$R_1 = \frac{1}{2}\sqrt{h^2 + 12a^2}, \qquad R_2 = \frac{1}{2}\sqrt{h^2 + 48a^2}, \qquad R_3 = \frac{1}{2}\sqrt{h^2 + 36a^2}.$$

Từ $4\pi(R_1^2 + R_2^2 + R_3^2) = 288\pi a^2 \iff 3h^2 + 96a^2 = 288a^2 \iff h = 8a$. Vì $AB^2 + AC^2 = BC^2$ nên $\triangle ABC$ vuông tại $A$, suy ra $V = \dfrac{1}{3}SH \cdot \dfrac{1}{2}AB\cdot AC = 12\sqrt{3}a^3$. Chọn **D**.

**Thí dụ 5.** Trong không gian $Oxyz$, cho mặt cầu $(S)$ có tâm $I(1;2;3)$ và đi qua $A(5;-2;-1)$. Xét các điểm $B, C, D \in (S)$ sao cho $ABCD$ là tứ diện có $AB = CD$, $AC = BD$ và $AD = BC$. Thể tích khối tứ diện $ABCD$ có giá trị lớn nhất bằng:  
**A.** $\dfrac{512}{3}$. &emsp; **B.** $\dfrac{32}{3}$. &emsp; **C.** $\dfrac{512}{9}$. &emsp; **D.** $\dfrac{4096}{3}$.

*Hướng dẫn.* Đặt $a = AB = CD$, $b = AC = BD$, $c = AD = BC$. Thể tích tứ diện gần đều $ABCD$ là:

$$V = \frac{\sqrt{2}}{12}\sqrt{(a^2+b^2-c^2)(b^2+c^2-a^2)(c^2+a^2-b^2)}.$$

Mặt cầu $(S)$ có bán kính $R = IA = 4\sqrt{3}$. Theo kết quả 1.7: $\sqrt{\dfrac{a^2+b^2+c^2}{8}} = 4\sqrt{3} \iff a^2+b^2+c^2 = 384$.

Áp dụng bất đẳng thức AM-GM (bài báo ghi Cauchy-Schwarz):

$$(a^2+b^2-c^2)(b^2+c^2-a^2)(c^2+a^2-b^2) \le \left(\frac{a^2+b^2+c^2}{3}\right)^3 = 128^3.$$

Suy ra $V \le \dfrac{\sqrt{2}}{12}\sqrt{128^3} = \dfrac{512}{3}$. Dấu bằng xảy ra khi $a = b = c = 8\sqrt{2}$ (tứ diện đều). Chọn **A**.

*Lưu ý:* Trong các tứ diện gần đều nội tiếp mặt cầu bán kính $R$, tứ diện đều có thể tích lớn nhất bằng $V_{\max} = \dfrac{8\sqrt{3}}{27}R^3$.

## IV. Bài tập tự luyện

1. Hình chóp $S.ABC$ có đáy $\triangle ABC$ vuông tại $A$, $SA \perp (ABC)$, $SA=a, AB=b, AC=c$. Bán kính mặt cầu ngoại tiếp bằng:  
   **A.** $\dfrac{2(a+b+c)}{3}$. &emsp; **B.** $2\sqrt{a^2+b^2+c^2}$. &emsp; **C.** $\dfrac{1}{2}\sqrt{a^2+b^2+c^2}$. &emsp; **D.** $\sqrt{a^2+b^2+c^2}$.

2. *(THPT Quốc gia 2017, mã 101)* Tính bán kính $R$ mặt cầu ngoại tiếp hình lập phương cạnh $2a$:  
   **A.** $R=\dfrac{\sqrt{3}a}{3}$. &emsp; **B.** $R=a$. &emsp; **C.** $R=2\sqrt{3}a$. &emsp; **D.** $R=\sqrt{3}a$.

3. *(THPT Quốc gia 2017, mã 102)* Mặt cầu bán kính $R$ ngoại tiếp hình lập phương cạnh $a$. Mệnh đề đúng:  
   **A.** $a=2\sqrt{3}R$. &emsp; **B.** $a=\dfrac{\sqrt{3}R}{3}$. &emsp; **C.** $a=2R$. &emsp; **D.** $a=\dfrac{2\sqrt{3}R}{3}$.

4. *(THPT Quốc gia 2017, mã 103)* Tứ diện $ABCD$ có $\triangle BCD$ vuông tại $C$, $AB \perp (BCD)$, $AB=5a, BC=3a, CD=4a$. Bán kính $R$ mặt cầu ngoại tiếp $ABCD$:  
   **A.** $\dfrac{5a\sqrt{2}}{3}$. &emsp; **B.** $\dfrac{5a\sqrt{3}}{3}$. &emsp; **C.** $\dfrac{5a\sqrt{2}}{2}$. &emsp; **D.** $\dfrac{5a\sqrt{3}}{2}$.

5. *(THPT Quốc gia 2017, mã 104)* Hình chóp $S.ABCD$ đáy hình chữ nhật $AB=3a, BC=4a$, $SA=12a$, $SA \perp (ABCD)$. Bán kính $R$ mặt cầu ngoại tiếp:  
   **A.** $\dfrac{5a}{2}$. &emsp; **B.** $\dfrac{17a}{2}$. &emsp; **C.** $\dfrac{13a}{2}$. &emsp; **D.** $6a$.

6. *(HSG 12 Thái Bình 2019–2020)* Hình chóp $S.ABC$ có $\triangle ABC$ vuông tại $B$, $SA \perp (ABC)$, $SA=5, AB=3, BC=4$. Diện tích $S$ mặt cầu ngoại tiếp:  
   **A.** $100\pi$. &emsp; **B.** $\dfrac{100\pi}{9}$. &emsp; **C.** $\dfrac{100\pi}{3}$. &emsp; **D.** $50\pi$.

7. *(HSG 12 Bắc Ninh 2019–2020)* Hình chóp $S.ABC$ có $SC=2a$, $SC \perp (ABC)$, $\triangle ABC$ đều cạnh $3a$. Bán kính $R$ mặt cầu ngoại tiếp:  
   **A.** $a\sqrt{3}$. &emsp; **B.** $2a$. &emsp; **C.** $\dfrac{2\sqrt{3}}{3}a$. &emsp; **D.** $a$.

8. *(Thi thử TN THPT Bắc Giang 2021)* Hình chóp $S.ABC$ có đáy $\triangle ABC$ với $\widehat{BAC}=120^\circ, BC=3a$, $SA \perp (ABC)$, $SA=2a$. Diện tích mặt cầu ngoại tiếp:  
   **A.** $12\pi a^2$. &emsp; **B.** $\dfrac{\pi a^2}{3}$. &emsp; **C.** $\dfrac{16\pi a^2}{3}$. &emsp; **D.** $16\pi a^2$.

9. *(Thi thử TN THPT Bắc Ninh 2020)* Hình chóp $S.ABCD$ đáy hình thang vuông tại $A, B$, $SA \perp (ABCD)$, $AB=BC=a, AD=2a, SA=a\sqrt{2}$. $E$ là trung điểm $AD$. Bán kính mặt cầu đi qua $S,A,B,C,E$:  
   **A.** $a$. &emsp; **B.** $\dfrac{a\sqrt{3}}{2}$. &emsp; **C.** $\dfrac{a\sqrt{30}}{6}$. &emsp; **D.** $\dfrac{a\sqrt{6}}{3}$.

10. *(HSG 12 Bắc Ninh 2020–2021)* Hình chóp $S.ABCD$ đáy hình chữ nhật $AB=a\sqrt{3}, AD=a$, $SA \perp (ABCD)$, góc giữa $(SBC)$ và đáy là $60^\circ$. Thể tích $V$ khối cầu ngoại tiếp:  
    **A.** $\dfrac{13\sqrt{13}}{6}\pi a^3$. &emsp; **B.** $\dfrac{5\sqrt{10}}{3}\pi a^3$. &emsp; **C.** $\dfrac{5\sqrt{5}}{6}\pi a^3$. &emsp; **D.** $\dfrac{13\sqrt{13}}{24}\pi a^3$.

11. *(HSG 12 Đà Nẵng 2019–2020)* Hình chóp $S.ABC$ có $SA \perp (ABC)$, góc giữa $(SBC)$ và đáy là $60^\circ$, $\triangle ABC$ đều cạnh $a\sqrt{3}$. Bán kính mặt cầu ngoại tiếp:  
    **A.** $\dfrac{a\sqrt{43}}{4}$. &emsp; **B.** $\dfrac{a\sqrt{43}}{8}$. &emsp; **C.** $\dfrac{a\sqrt{43}}{12}$. &emsp; **D.** $\dfrac{a\sqrt{43}}{6}$.

12. *(THPT Quốc gia 2018, mã 101)* Trong $Oxyz$, mặt cầu $(S)$ tâm $I(-2;1;2)$ qua $A(1;-2;-1)$. Xét $B, C, D \in (S)$ sao cho $AB, AC, AD$ đôi một vuông góc. Giá trị lớn nhất thể tích khối tứ diện $ABCD$:  
    **A.** $72$. &emsp; **B.** $216$. &emsp; **C.** $108$. &emsp; **D.** $36$.

13. *(HSG 12 Đà Nẵng 2019–2020)* Trong $Oxyz$, hình chóp $S.ABC$ có $A(1;0;2), B(3;1;4), C(3;-2;1)$, $S(a;b;c)$ với $SA \perp (ABC)$ và bán kính mặt cầu ngoại tiếp bằng $\dfrac{3\sqrt{11}}{2}$. Giá trị $2a+b+2c$ bằng:  
    **A.** $0$. &emsp; **B.** $-6$. &emsp; **C.** $3$. &emsp; **D.** $6$.

14. *(HSG 12 Ninh Bình 2019–2020)* Trong $Oxyz$, mặt phẳng $(\alpha): x+2y-2z-18=0$ cắt $Ox, Oy, Oz$ tại $A, B, C$. Điểm $D \ne O$ sao cho $DA, DB, DC$ đôi một vuông góc. Tâm mặt cầu ngoại tiếp $ABCD$ là $I(a;b;c)$. Giá trị $a+b-3c$ bằng:  
    **A.** $9$. &emsp; **B.** $6$. &emsp; **C.** $18$. &emsp; **D.** $\dfrac{187}{2}$.

15. *(HSG 12 Nam Định 2017–2018)* Trong $Oxyz$, cho $A(a;0;0), B(0;b;0), C(0;0;c)$ với $a,b,c \ne 0$ thỏa $a+b+c=6$. Tâm mặt cầu ngoại tiếp $OABC$ là $I$. Giá trị nhỏ nhất của $OI$:  
    **A.** $\sqrt{3}$. &emsp; **B.** $\dfrac{\sqrt{3}}{2}$. &emsp; **C.** $\dfrac{\sqrt{3}}{3}$. &emsp; **D.** $3$.

16. *(Thi thử TN THPT Bình Thuận 2021)* Trong $Oxyz$, cho $A(a;0;0), B(0;b;0), C(0;0;c)$ với $a,b,c > 0$, $a+b+c=4$. Tâm $I$ mặt cầu ngoại tiếp $OABC$ thuộc mặt phẳng $(P)$ cố định. Khoảng cách từ $M(1;2;3)$ đến $(P)$ bằng:  
    **A.** $\sqrt{3}$. &emsp; **B.** $\dfrac{\sqrt{3}}{3}$. &emsp; **C.** $\dfrac{2\sqrt{3}}{3}$. &emsp; **D.** $\dfrac{4\sqrt{3}}{3}$.

17. Trong $Oxyz$, mặt cầu $(S)$ tâm $I(-2;1;2)$ qua $A(1;-2;-1)$. Xét $B,C,D \in (S)$ sao cho $AB, AC, AD$ đôi một vuông góc. Khi thể tích khối tứ diện $ABCD$ lớn nhất thì $B,C,D$ thuộc mặt phẳng:  
    **A.** $x-y-z+2=0$. &emsp; **B.** $x-y-z-2=0$. &emsp; **C.** $x-y-z+8=0$. &emsp; **D.** $x-y-z-8=0$.
