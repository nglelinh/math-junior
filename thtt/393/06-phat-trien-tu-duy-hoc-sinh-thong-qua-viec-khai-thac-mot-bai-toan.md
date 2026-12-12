---
layout: thtt_article
title: "Phát triển tư duy học sinh thông qua việc khai thác một bài toán"
slug: "06-phat-trien-tu-duy-hoc-sinh-thong-qua-viec-khai-thac-mot-bai-toan"
section: "Diễn đàn dạy học toán"
author: "Đậu Thanh Kỳ (GV THPT Diễn Châu IV, Nghệ An)"
issue: 393
month: "03"
year: 2010
magazine_pages: "9–12"
pages: "9–12"
lang: vi
permalink: /thtt/393/06-phat-trien-tu-duy-hoc-sinh-thong-qua-viec-khai-thac-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Dựa vào kết quả và các cách giải của một bài toán ta có thể khai thác để sáng tạo thêm được các bài toán mới, từ đó có thể phát huy được tư duy học sinh. Sau đây tôi xin trình bày một thí dụ minh họa.

**Bài toán xuất phát** *(Bài 37 sách bài tập Hình học 10 nâng cao).* *Cho tam giác $ABC$ với các cạnh $AB = c$, $BC = a$, $CA = b$. Gọi $I$ là tâm đường tròn nội tiếp tam giác đó. Chứng minh rằng*

$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0} \qquad (*)$$

### I. Một số cách giải bài toán

**Cách 1.** *Sử dụng định lí Thales.*

Qua $C$ dựng đường thẳng song song với $AI$ cắt $BI$ tại $B'$; và dựng đường song song với $BI$ cắt $AI$ tại $A'$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Dựng hình bình hành IA'CB' theo định lí Thales">
  <figcaption>Hình 1</figcaption>
</figure>

Theo định lí Thales và tính chất đường phân giác trong, ta có

$$\frac{IB}{IB'} = \frac{IB}{CA'} = \frac{BA_1}{CA_1} = \frac{c}{b} \Rightarrow \overrightarrow{IB'} = -\frac{b}{c}\overrightarrow{IB}.$$

Tương tự $\overrightarrow{IA'} = -\dfrac{a}{c}\overrightarrow{IA}$. Do đó

$$\overrightarrow{IC} = \overrightarrow{IA'} + \overrightarrow{IB'} = -\frac{a}{c}\overrightarrow{IA} - \frac{b}{c}\overrightarrow{IB} \Leftrightarrow a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$

**Cách 2.** *Sử dụng tích vô hướng.*

Đặt $\vec{v} = a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC}$. Ta có

$$\begin{aligned}
\vec{v} \cdot \overrightarrow{IA} &= aIA^2 + b\overrightarrow{IA}\cdot\overrightarrow{IB} + c\overrightarrow{IA}\cdot\overrightarrow{IC} \\
&= IA\left(a\cdot IA + b\cdot IB\cos\left(\overrightarrow{IA};\overrightarrow{IB}\right) + c\cdot IC\cos\left(\overrightarrow{IA};\overrightarrow{IC}\right)\right) \\
&= IA\left(a\cdot IA + b\cdot IB\cos\left(\pi - \frac{A}{2} - \frac{B}{2}\right) + c\cdot IC\cos\left(\pi - \frac{A}{2} - \frac{C}{2}\right)\right) \\
&= 4Rr \cdot IA\left(\cos\frac{A}{2} - \cos\frac{B}{2}\sin\frac{C}{2} - \cos\frac{C}{2}\sin\frac{B}{2}\right) \\
&= 4Rr \cdot IA\left(\cos\frac{A}{2} - \sin\frac{B+C}{2}\right) = 0.
\end{aligned}$$

Tương tự $\vec{v} \cdot \overrightarrow{IB} = 0$. Vì $\overrightarrow{IA}, \overrightarrow{IB}$ là hai vectơ không cùng phương nên $\vec{v} = \vec{0}$.

**Cách 3.** *Sử dụng phép chiếu song song.*

Chiếu $\vec{v}$ theo phương $(IA)$ lên $BC$. Lúc đó $\vec{v}$ biến thành $\vec{v}' = b\overrightarrow{A_1B} + c\overrightarrow{A_1C}$.

Mặt khác $\dfrac{BA_1}{CA_1} = \dfrac{c}{b} \Rightarrow \vec{v}' = b\overrightarrow{A_1B} + c\overrightarrow{A_1C} = \vec{0}$.

Tương tự, chiếu $\vec{v}$ theo phương $(IB)$ lên $AC$ được $\vec{v}'' = a\overrightarrow{B_1A} + c\overrightarrow{B_1C}$ thì $\vec{v}'' = \vec{0}$.

Rõ ràng $(IA)$, $(IB)$ là hai phương phân biệt nên $\vec{v} = \vec{0}$. $\square$

**Nhận xét.** *Từ công thức $(*)$ và định lí côsin cho tam giác $ABC$ ta suy ra*

$$aIA^2 + bIB^2 + cIC^2 = abc \qquad (**)$$

### II. Khai thác bài toán và sáng tạo bài toán mới

#### II.1. Khai thác và sáng tạo các bài toán về đẳng thức vectơ

**1. Thay đổi hình thức của các hệ số $a, b, c$**

- Áp dụng công thức diện tích $S = \dfrac{a\cdot h_a}{2} = \dfrac{b\cdot h_b}{2} = \dfrac{c\cdot h_c}{2}$ vào $(*)$, ta được

$$\frac{1}{h_a}\overrightarrow{IA} + \frac{1}{h_b}\overrightarrow{IB} + \frac{1}{h_c}\overrightarrow{IC} = \vec{0} \qquad (1)$$

- Áp dụng định lí sin trong tam giác $ABC$: $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$ vào $(*)$, ta được

$$\sin A \cdot \overrightarrow{IA} + \sin B \cdot \overrightarrow{IB} + \sin C \cdot \overrightarrow{IC} = \vec{0} \qquad (2)$$

- Áp dụng công thức $a = r\left(\cot\dfrac{B}{2} + \cot\dfrac{C}{2}\right)$; $b = r\left(\cot\dfrac{C}{2} + \cot\dfrac{A}{2}\right)$; $c = r\left(\cot\dfrac{A}{2} + \cot\dfrac{B}{2}\right)$ vào $(*)$, ta được

$$\left(\cot\frac{B}{2} + \cot\frac{C}{2}\right)\overrightarrow{IA} + \left(\cot\frac{C}{2} + \cot\frac{A}{2}\right)\overrightarrow{IB} + \left(\cot\frac{A}{2} + \cot\frac{B}{2}\right)\overrightarrow{IC} = \vec{0} \qquad (3)$$

- Áp dụng công thức $a = b\cos C + c\cos B$; $b = c\cos A + a\cos C$; $c = a\cos B + b\cos A$ vào $(*)$, ta được

$$(b\cos C + c\cos B)\overrightarrow{IA} + (c\cos A + a\cos C)\overrightarrow{IB} + (a\cos B + b\cos A)\overrightarrow{IC} = \vec{0} \qquad (4)$$

Do đó

$$\left(\frac{\cos C}{\sin B} + \frac{\cos B}{\sin C}\right)\overrightarrow{IA} + \left(\frac{\cos A}{\sin C} + \frac{\cos C}{\sin A}\right)\overrightarrow{IB} + \left(\frac{\cos B}{\sin A} + \frac{\cos A}{\sin B}\right)\overrightarrow{IC} = \vec{0} \qquad (5)$$

- Áp dụng công thức $a = (p-a)\sin^2\dfrac{A}{2}$ (lưu ý nguyên bản tạp chí in nhầm hệ số, tương ứng ta thu được hệ thức dạng tương tự) với $p = \dfrac{a+b+c}{2}$ vào $(*)$, ta được

$$(p-a)\sin^2\frac{A}{2}\cdot\overrightarrow{IA} + (p-b)\sin^2\frac{B}{2}\cdot\overrightarrow{IB} + (p-c)\sin^2\frac{C}{2}\cdot\overrightarrow{IC} = \vec{0} \qquad (6)$$

- Gọi $R_1, R_2, R_3$ lần lượt là bán kính đường tròn ngoại tiếp tam giác $BIC, AIC, AIB$. Khi đó $a = 2R_1\cos\dfrac{A}{2}$, $b = 2R_2\cos\dfrac{B}{2}$, $c = 2R_3\cos\dfrac{C}{2}$. Thay vào $(*)$, ta được

$$R_1\cos\frac{A}{2}\cdot\overrightarrow{IA} + R_2\cos\frac{B}{2}\cdot\overrightarrow{IB} + R_3\cos\frac{C}{2}\cdot\overrightarrow{IC} = \vec{0} \qquad (7)$$

**2. Thay đổi các vectơ $\overrightarrow{IA}, \overrightarrow{IB}, \overrightarrow{IC}$**

- Với $M, N, P$ lần lượt là trung điểm của $BC, CA, AB$. Ta có $\overrightarrow{IA} = \overrightarrow{IP} + \overrightarrow{IN} - \overrightarrow{IM}$; $\overrightarrow{IB} = \overrightarrow{IM} + \overrightarrow{IP} - \overrightarrow{IN}$; $\overrightarrow{IC} = \overrightarrow{IM} + \overrightarrow{IN} - \overrightarrow{IP}$. Thay vào $(*)$, ta được

$$(b+c-a)\overrightarrow{IM} + (a+c-b)\overrightarrow{IN} + (a+b-c)\overrightarrow{IP} = \vec{0} \qquad (8)$$

$$\cot\frac{A}{2}\cdot\overrightarrow{IM} + \cot\frac{B}{2}\cdot\overrightarrow{IN} + \cot\frac{C}{2}\cdot\overrightarrow{IP} = \vec{0} \qquad (9)$$

- Với $D, E, F$ lần lượt là tiếp điểm của cạnh $BC, CA, AB$ với đường tròn nội tiếp tam giác (Hình 2) thì

$$\overrightarrow{ID} = \frac{DC}{BC}\overrightarrow{IB} + \frac{DB}{BC}\overrightarrow{IC} = \frac{p-c}{a}\overrightarrow{IB} + \frac{p-b}{a}\overrightarrow{IC} \Leftrightarrow a\overrightarrow{ID} = (p-c)\overrightarrow{IB} + (p-b)\overrightarrow{IC},$$

Tương tự $b\overrightarrow{IE} = (p-a)\overrightarrow{IC} + (p-c)\overrightarrow{IA}$; $c\overrightarrow{IF} = (p-b)\overrightarrow{IA} + (p-a)\overrightarrow{IB}$ và áp dụng $(*)$, ta có

$$a\overrightarrow{ID} + b\overrightarrow{IE} + c\overrightarrow{IF} = \vec{0}, \qquad (10)$$

$$a\overrightarrow{AD} + b\overrightarrow{BE} + c\overrightarrow{CF} = \vec{0} \qquad (11)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tiếp điểm D, E, F và hình chiếu D', E', F' của M">
  <figcaption>Hình 2</figcaption>
</figure>

- Cho $M$ điểm bất kì nằm trong tam giác. Gọi $D', E', F'$ lần lượt là hình chiếu của $M$ lên cạnh $BC, CA, AB$ (Hình 2). Ta có

$$\begin{aligned}
a\overrightarrow{ID} + b\overrightarrow{IE} + c\overrightarrow{IF} = \vec{0}
&\Leftrightarrow a\cdot\frac{ID}{MD'}\overrightarrow{MD'} + b\cdot\frac{IE}{ME'}\overrightarrow{ME'} + c\cdot\frac{IF}{MF'}\overrightarrow{MF'} = \vec{0} \\
&\Leftrightarrow a\overrightarrow{MD'} + b\frac{MD'}{ME'}\overrightarrow{ME'} + c\frac{MD'}{MF'}\overrightarrow{MF'} = \vec{0} \\
&\Leftrightarrow a\overrightarrow{MD'} + b\frac{S_a\cdot b}{S_b\cdot a}\overrightarrow{ME'} + c\frac{S_a\cdot c}{S_c\cdot a}\overrightarrow{MF'} = \vec{0} \\
&\Leftrightarrow \frac{a^2}{S_a}\overrightarrow{MD'} + \frac{b^2}{S_b}\overrightarrow{ME'} + \frac{c^2}{S_c}\overrightarrow{MF'} = \vec{0} \qquad (12)
\end{aligned}$$

với $S_a = S_{MBC}$, $S_b = S_{MAC}$, $S_c = S_{MAB}$.

#### II.2. Khai thác và sáng tạo các bài toán chứng minh

**1. Chứng minh ba điểm thẳng hàng**

- Với $M, P$ là hai điểm di động thỏa mãn $\overrightarrow{MP} = a\overrightarrow{MA} + b\overrightarrow{MB} + c\overrightarrow{MC}$, kết hợp với $(*)$ suy ra $\overrightarrow{MP} = (a+b+c)\overrightarrow{MI}$. Do đó $M, P, I$ thẳng hàng. Ta có bài toán chứng minh đường thẳng $MP$ đi qua một điểm cố định.
- Ta viết $(*)$ dưới dạng $-\dfrac{c}{a+b}\overrightarrow{IC} = \dfrac{a}{a+b}\overrightarrow{IA} + \dfrac{b}{a+b}\overrightarrow{IB}$. Do đó, nếu trên tia $CI$ lấy điểm $C'$ sao cho $(a+b)IC' = cIC$ thì ba điểm $A, B, C'$ thẳng hàng.

**2. Chứng minh ba đường thẳng đồng quy**

*Nhận xét.* Cho tam giác $ABC$. Các điểm $M, N, P$ thuộc các đường thẳng $BC, CA, AB$ thỏa mãn

$$\begin{cases} \alpha + \beta + \gamma \ne 0 \\ \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \gamma\overrightarrow{NC} + \alpha\overrightarrow{NA} = \alpha\overrightarrow{PA} + \beta\overrightarrow{PB} = \vec{0} \end{cases}$$

thì $AM, BN, CP$ đồng quy tại $O$, với $O$ là điểm được xác định bởi $\alpha\overrightarrow{OA} + \beta\overrightarrow{OB} + \gamma\overrightarrow{OC} = \vec{0}$.

Để kiến tạo bài toán mới ta đi tìm các đường thẳng đi qua đỉnh và chia cạnh đối diện theo tỉ số là các hệ số của một số các đẳng thức vectơ trên, chẳng hạn:

- Xét đường thẳng qua đỉnh chia đôi chu vi tam giác, giả sử nó đi qua $A$ cắt $BC$ tại $M$, ta có

$$AB + BM = AC + MC \Leftrightarrow c + 2BM = b + (BM + MC) \Leftrightarrow BM = \frac{1}{2}(a+b-c); \; CM = \frac{1}{2}(a+c-b).$$

Do đó $(a+c-b)\overrightarrow{MB} + (a+b-c)\overrightarrow{MC} = \vec{0}$. Từ Nhận xét suy ra $AM$ đi qua $O$ với $(b+c-a)\overrightarrow{OA} + (a+c-b)\overrightarrow{OB} + (a+b-c)\overrightarrow{OC} = \vec{0}$, ta có bài toán:

*Cho tam giác $ABC$. Gọi $x, y, z$ lần lượt là đường thẳng đi qua $A, B, C$ và chia đôi chu vi tam giác. Chứng minh rằng $x, y, z$ cùng đi qua một điểm. Hãy xác định điểm đó.*

- Giả sử đường tròn bàng tiếp góc $A$ tiếp xúc $BC$ tại $M$. Gọi $B', C'$ thứ tự là tiếp điểm của cạnh $AB, AC$ với đường tròn bàng tiếp góc $A$. Khi đó $AB' = AC' \Leftrightarrow c + BM = b + CM$. Tương tự trên ta có bài toán:

*Cho tam giác $ABC$, các đường tròn bàng tiếp góc $A, B, C$ tương ứng tiếp xúc với các cạnh $BC, CA, AB$ tại $M, N, P$. Chứng minh $AM, BN, CP$ cùng đi qua một điểm và xác định điểm đó.*

**3. Chứng minh hai tam giác cùng trọng tâm**

*Nhận xét.* Điều kiện cần và đủ để hai tam giác $ABC$ và $A'B'C'$ cùng trọng tâm là $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$.

Kết hợp $(*)$ ta có bài toán: *Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Trên tia $IA, IB, IC$ lần lượt lấy các điểm $A', B', C'$ sao cho $AA' = a\cdot IA$; $BB' = b\cdot IB$; $CC' = c\cdot IC$. Chứng minh hai tam giác $ABC$, $A'B'C'$ có cùng trọng tâm.*

Tương tự, nếu điểm $A', B', C'$ được xác định bởi $AA' = \sin A \cdot IA$, $BB' = \sin B \cdot IB$, $CC' = \sin C \cdot IC$ hoặc $AA' = S_a \cdot IA$, $BB' = S_b \cdot IB$, $CC' = S_c \cdot IC$ thì hai tam giác $ABC, A'B'C'$ có cùng trọng tâm.

#### II.3. Khai thác và sáng tạo các bài toán bất đẳng thức hình học

*Nhận xét.* Cho $n$ điểm $A_1, A_2, \dots, A_n$ và $O$ là điểm thỏa mãn $\sum_{i=1}^n \alpha_i \overrightarrow{OA_i} = \vec{0}$. Khi đó với mọi điểm $M$ ta có bất đẳng thức

$$\sum_{i=1}^n \alpha_i OA_i \cdot MA_i \ge \sum_{i=1}^n \alpha_i OA_i^2 \qquad \left(\text{hay } \sum_{i=1}^n \alpha_i OA_i(MA_i - OA_i) \ge 0\right).$$

Dấu bằng xảy ra khi và chỉ khi $M$ trùng với $O$.

Áp dụng kết quả trên và kết hợp với công thức $(*)$ và $(**)$ ta được bất đẳng thức

$$aIA \cdot MA + bIB \cdot MB + cIC \cdot MC \ge abc.$$

#### II.4. Khai thác và sáng tạo các bài toán về tìm tập hợp điểm và xác định điểm

**1. Tìm tập hợp điểm**

Từ công thức $(*)$ và $(**)$, ta nhận được

$$a\cdot MA^2 + b\cdot MB^2 + c\cdot MC^2 = (a+b+c)\cdot MI^2 + abc \qquad (***)$$

Từ kết quả $(***)$, có thể đặt ra bài toán: *Cho tam giác $ABC$ có $BC = a, AC = b, AB = c$. Tìm tập hợp điểm $M$, biết rằng:*
a) $a\cdot MA^2 + b\cdot MB^2 + c\cdot MC^2 = k^2$.
b) $a\cdot MA^2 + b\cdot MB^2 - (a+b)MC^2 = abc$.

**2. Tìm điểm thỏa mãn điều kiện cho trước**

- Từ công thức $(***)$, ta có thể đặt ra bài toán: *Cho tam giác $ABC$ có $BC = a, AC = b, AB = c$. Xác định vị trí của điểm $M$ sao cho $a\cdot MA^2 + b\cdot MB^2 + c\cdot MC^2$ đạt giá trị nhỏ nhất.*
- Với $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$, ta có

$$MI^2 = MO^2 + OI^2 + 2\overrightarrow{MO}\cdot\overrightarrow{OI} = R^2 + OI^2 - 2R\cdot OI\cos\widehat{MOI}.$$

Từ đó, ta có thể đặt bài toán sau đây: *Cho tam giác $ABC$ có $BC = a, AC = b, AB = c$. Tìm vị trí điểm $M$ để $P = aMA^2 + bMB^2 + cMC^2$ đạt giá trị nhỏ nhất, biết:*
a) $M$ nằm trên đường tròn ngoại tiếp tam giác $ABC$.
b) $M$ nằm trên đường thẳng $d$ bất kì.

*Hướng dẫn.* a) $P$ nhỏ nhất khi $\cos\widehat{MOI} = 1 \Leftrightarrow \widehat{MOI} = 0^\circ$, $M$ là giao điểm của tia $OI$ với đường tròn $(O)$. b) $P$ nhỏ nhất khi $MI$ nhỏ nhất nên $M$ là hình chiếu của $I$ trên $d$.

Bạn đọc có thể tiếp tục mở rộng bài toán sang không gian hoặc xét với biểu thức $a\cdot MA^2 + b\cdot MB^2 + c\cdot MC^2$ với $a + b + c \ne 0$.
