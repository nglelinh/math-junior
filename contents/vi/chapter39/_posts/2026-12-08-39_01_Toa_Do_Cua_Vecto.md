---
layout: post
title: "Toạ độ của vector"
chapter: '39'
order: 1
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Biểu diễn toạ độ điểm và vector trong Oxy, biểu thức toạ độ của phép cộng, trừ, nhân số, độ dài và tích vô hướng."
---

Hình học thuần tuý thường cần kẻ thêm nhiều đường phụ khéo léo, nhưng khi đặt cả hình vẽ lên hệ trục toạ độ $Oxy$, mọi điểm biến thành cặp số $(x; y)$ và mọi phép toán vector — cộng, trừ, kiểm tra thẳng hàng hay vuông góc — đều quy về các phép tính đại số thuần tuý và chính xác tuyệt đối.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định toạ độ của điểm $M(x; y)$ và toạ độ của $\overrightarrow{AB} = (x_B - x_A; y_B - y_A)$ khi biết toạ độ $A, B$;
- vận dụng biểu thức toạ độ của phép cộng, phép trừ, phép nhân một số với vector, độ dài vector và khoảng cách giữa hai điểm;
- tính toạ độ trung điểm đoạn thẳng, trọng tâm tam giác và đỉnh thứ tư của hình bình hành;
- áp dụng biểu thức toạ độ của **tích vô hướng** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2$ để tính góc và kiểm tra vuông góc.

</div>

## Bài toán mở đầu

Một chiếc máy bay không người lái (drone) bay thẳng từ trạm điều khiển $A(1; 2)$ tới điểm kiểm tra $B(4; 6)$ trên bản đồ lưới toạ độ (đơn vị km), sau đó rẽ sang trạm $C(-3; 5)$. Người điều khiển muốn biết ngay hai điều mà không cần đo trực tiếp trên thực địa: tổng quãng đường bay thẳng $AB$ dài bao nhiêu kilômét, và góc rẽ tại $A$ giữa hai hướng $\overrightarrow{AB}$ và $\overrightarrow{AC}$ có vuông góc $90^\circ$ hay không?

Làm thế nào chuyển những câu hỏi hình học về độ dài, phương hướng và góc thành vài phép cộng, trừ, nhân số đơn giản?

**Câu hỏi:** Biểu thức toạ độ của vector nối hai điểm, độ dài vector và tích vô hướng được thiết lập như thế nào từ hai trục vuông góc $Ox, Oy$?

## Trực giác và Khám phá

Trên mặt phẳng toạ độ $Oxy$, ta đặt hai vector đơn vị vuông góc với nhau: $\vec{i} = (1; 0)$ dọc theo trục hoành $Ox$ và $\vec{j} = (0; 1)$ dọc theo trục tung $Oy$. Mọi vector $\vec{u}$ đều phân tích được duy nhất thành $\vec{u} = x_1\vec{i} + y_1\vec{j}$ — cặp số $(x_1; y_1)$ cho biết phải đi sang phải bao nhiêu bước và đi lên trên bao nhiêu bước.

Từ cách hiểu "số bước ngang – số bước dọc" này, mọi công thức đều hiện ra tự nhiên:
- **Vector nối hai điểm $\overrightarrow{AB}$:** Để đi từ $A(x_A; y_A)$ tới $B(x_B; y_B)$, ta đi ngang thêm $(x_B - x_A)$ bước và đi dọc thêm $(y_B - y_A)$ bước. Do đó luôn lấy **toạ độ ngọn trừ toạ độ gốc**: $\overrightarrow{AB} = (x_B - x_A; y_B - y_A)$.
- **Độ dài $\lvert \vec{u} \rvert$:** Độ dài vector chính là cạnh huyền của tam giác vuông có hai cạnh góc vuông là $\lvert x_1\rvert$ và $\lvert y_1\rvert$, nên theo định lí Pythagore: $\lvert \vec{u} \rvert = \sqrt{x_1^2 + y_1^2}$.
- **Tích vô hướng $\vec{u} \cdot \vec{v}$:** Vì $\vec{i} \cdot \vec{i} = \vec{j} \cdot \vec{j} = 1$ và $\vec{i} \cdot \vec{j} = 0$, khi nhân phân phối $(x_1\vec{i} + y_1\vec{j})\cdot(x_2\vec{i} + y_2\vec{j})$, các tích chéo bị triệt tiêu hết, chỉ còn lại $x_1 x_2 + y_1 y_2$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Toạ độ điểm và toạ độ vector).** Trong mặt phẳng toạ độ $Oxy$ với cặp vector đơn vị $\vec{i} = (1; 0)$, $\vec{j} = (0; 1)$:

- Điểm $M$ có toạ độ $(x; y)$ khi và chỉ khi $\overrightarrow{OM} = x\vec{i} + y\vec{j}$.
- Vector $\vec{u}$ có toạ độ $(a; b)$ khi và chỉ khi $\vec{u} = a\vec{i} + b\vec{j}$.
- Hai vector $\vec{u} = (x_1; y_1)$ và $\vec{v} = (x_2; y_2)$ bằng nhau khi và chỉ khi $x_1 = x_2$ và $y_1 = y_2$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Bảng công thức toạ độ trong $Oxy$).** Cho $\vec{u} = (x_1; y_1)$, $\vec{v} = (x_2; y_2)$ và $A(x_A; y_A), B(x_B; y_B), C(x_C; y_C)$:

- **Vector nối hai điểm:** $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A)$.
- **Cộng, trừ, nhân với một số:** $\vec{u} \pm \vec{v} = (x_1 \pm x_2;\; y_1 \pm y_2)$, $\;k\vec{u} = (kx_1;\; ky_1)$.
- **Cùng phương ($\vec{v} \ne \vec{0}$):** $\vec{u}, \vec{v}$ cùng phương $\iff x_1 y_2 - x_2 y_1 = 0$.
- **Độ dài và khoảng cách:** $\lvert \vec{u} \rvert = \sqrt{x_1^2 + y_1^2}$, $\;AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- **Tích vô hướng và góc:** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2$; $\;\cos(\vec{u}, \vec{v}) = \dfrac{x_1 x_2 + y_1 y_2}{\sqrt{x_1^2 + y_1^2}\sqrt{x_2^2 + y_2^2}}$ (với $\vec{u}, \vec{v} \ne \vec{0}$); $\;\vec{u} \perp \vec{v} \iff x_1 x_2 + y_1 y_2 = 0$.
- **Trung điểm $I$ của $AB$:** $I\left(\dfrac{x_A + x_B}{2};\; \dfrac{y_A + y_B}{2}\right)$.
- **Trọng tâm $G$ của $\triangle ABC$:** $G\left(\dfrac{x_A + x_B + x_C}{3};\; \dfrac{y_A + y_B + y_C}{3}\right)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ba lỗi sai hay gặp khi tính toạ độ!**

1. **Lấy gốc trừ ngọn:** Để tính $\overrightarrow{AB}$ phải lấy **toạ độ $B$ trừ toạ độ $A$**. Nếu lấy $A - B$ bạn sẽ thu được vector đối $\overrightarrow{BA}$, làm sai dấu các phép toán tiếp theo.
2. **Chia tỉ lệ khi một toạ độ bằng $0$:** Khi kiểm tra hai vector $\vec{u} = (x_1; y_1)$ và $\vec{v} = (x_2; y_2)$ cùng phương, không nên viết máy móc $\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$ nếu mẫu có thể bằng $0$. Hãy dùng tích chéo **$x_1 y_2 - x_2 y_1 = 0$** — công thức này luôn đúng trong mọi trường hợp!
3. **Nhầm công thức trung điểm với vector:** Toạ độ trung điểm $I$ là **trung bình cộng** $\dfrac{x_A + x_B}{2}$ (dấu cộng), còn toạ độ vector $\overrightarrow{AB}$ là **hiệu** $x_B - x_A$ (dấu trừ).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm tra tam giác vuông và tính diện tích).** Cho $A(1; 2)$, $B(4; 6)$ và $C(-3; 5)$. Chứng minh $\triangle ABC$ vuông cân tại $A$ và tính diện tích $\triangle ABC$.

**Lời giải.**
- Ta có $\overrightarrow{AB} = (4 - 1; 6 - 2) = (3; 4)$ và $\overrightarrow{AC} = (-3 - 1; 5 - 2) = (-4; 3)$.
- Tích vô hướng:
  $$\overrightarrow{AB} \cdot \overrightarrow{AC} = 3 \cdot (-4) + 4 \cdot 3 = -12 + 12 = 0 \implies AB \perp AC.$$
- Độ dài các cạnh:
  $$AB = \sqrt{3^2 + 4^2} = 5, \qquad AC = \sqrt{(-4)^2 + 3^2} = 5.$$
- Vì $AB \perp AC$ và $AB = AC = 5$ nên $\triangle ABC$ vuông cân tại $A$.
- Diện tích tam giác:
  $$S_{\triangle ABC} = \frac{1}{2} AB \cdot AC = \frac{1}{2} \cdot 5 \cdot 5 = \frac{25}{2} = 12{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm đỉnh thứ tư của hình bình hành và trọng tâm).** Cho ba điểm $A(-1; 3)$, $B(2; 7)$, $C(5; 1)$.
1. Tìm toạ độ trung điểm $I$ của $AC$ và trọng tâm $G$ của $\triangle ABC$.
2. Tìm toạ độ điểm $D$ sao cho $ABCD$ là hình bình hành.

**Lời giải.**
1. Toạ độ trung điểm $I$ của $AC$:
   $$I\left(\frac{-1 + 5}{2};\; \frac{3 + 1}{2}\right) = (2; 2).$$
   Toạ độ trọng tâm $G$ của $\triangle ABC$:
   $$G\left(\frac{-1 + 2 + 5}{3};\; \frac{3 + 7 + 1}{3}\right) = \left(2;\; \frac{11}{3}\right).$$
2. Tứ giác $ABCD$ là hình bình hành khi và chỉ khi $\overrightarrow{AB} = \overrightarrow{DC}$.
   Ta có $\overrightarrow{AB} = (2 - (-1); 7 - 3) = (3; 4)$ và $\overrightarrow{DC} = (5 - x_D; 1 - y_D)$.
   Suy ra:
   $$\begin{cases} 5 - x_D = 3 \\ 1 - y_D = 4 \end{cases} \implies \begin{cases} x_D = 2 \\ y_D = -3. \end{cases}$$
   Vậy $D(2; -3)$. *(Kiểm tra nhanh: trung điểm của $BD$ là $\left(\dfrac{2+2}{2}; \dfrac{7-3}{2}\right) = (2; 2)$, trùng với trung điểm $I$ của $AC$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính góc giữa hai vector).** Tính góc giữa hai vector $\vec{u} = (1; \sqrt{3})$ và $\vec{v} = (\sqrt{3}; 1)$.

**Lời giải.**
- Tích vô hướng: $\vec{u} \cdot \vec{v} = 1 \cdot \sqrt{3} + \sqrt{3} \cdot 1 = 2\sqrt{3}$.
- Độ dài từng vector:
  $$\lvert \vec{u} \rvert = \sqrt{1^2 + (\sqrt{3})^2} = 2, \qquad \lvert \vec{v} \rvert = \sqrt{(\sqrt{3})^2 + 1^2} = 2.$$
- Côsin góc giữa hai vector:
  $$\cos(\vec{u}, \vec{v}) = \frac{\vec{u} \cdot \vec{v}}{\lvert \vec{u} \rvert \cdot \lvert \vec{v} \rvert} = \frac{2\sqrt{3}}{2 \cdot 2} = \frac{\sqrt{3}}{2} \implies (\vec{u}, \vec{v}) = 30^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm điểm trên trục toạ độ thoả điều kiện vuông góc).** Cho hai điểm $A(1; 2)$ và $B(5; 2)$. Tìm toạ độ điểm $M$ thuộc trục hoành $Ox$ sao cho $\triangle MAB$ vuông tại $M$.

**Lời giải.**
- Vì $M \in Ox$ nên $M$ có toạ độ dạng $M(m; 0)$.
- Ta có $\overrightarrow{MA} = (1 - m;\; 2)$ và $\overrightarrow{MB} = (5 - m;\; 2)$.
- Tam giác $\triangle MAB$ vuông tại $M$ khi và chỉ khi $\overrightarrow{MA} \perp \overrightarrow{MB}$ (và $M$ không trùng $A, B$), tức là:
  $$\overrightarrow{MA} \cdot \overrightarrow{MB} = 0 \iff (1 - m)(5 - m) + 2 \cdot 2 = 0$$
  $$m^2 - 6m + 5 + 4 = 0 \iff m^2 - 6m + 9 = 0 \iff (m - 3)^2 = 0 \iff m = 3.$$
- Vậy điểm cần tìm là $M(3; 0)$.
</div>

## Ứng dụng

- **Lập trình game 2D và đồ họa máy tính:** Vị trí nhân vật là một cặp toạ độ $(x; y)$, vận tốc di chuyển là vector $\vec{v} = (v_x; v_y)$. Ở mỗi khung hình, máy tính cập nhật vị trí mới bằng phép cộng vector $\overrightarrow{OM}_{\text{mới}} = \overrightarrow{OM}_{\text{cũ}} + \Delta t \cdot \vec{v}$; còn tích vô hướng $\vec{u} \cdot \vec{v}$ dùng để kiểm tra xem nhân vật có đang nhìn về phía mục tiêu ($\vec{u} \cdot \vec{v} > 0$) hay quay lưng lại ($\vec{u} \cdot \vec{v} < 0$) và tính độ sáng phản chiếu trên bề mặt.
- **Định vị GPS và dẫn đường hàng không:** Như ở bài toán mở đầu, quãng đường bay giữa hai trạm kiểm soát tính trực tiếp bằng $\sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$, còn góc chuyển hướng tính qua tích vô hướng hai vector đường bay.
- **Tính công cơ học trong Vật lí:** Khi lực $\vec{F} = (F_x; F_y)$ kéo một vật dịch chuyển theo vector $\vec{d} = (d_x; d_y)$, công thực hiện bằng đúng tích vô hướng $A = \vec{F} \cdot \vec{d} = F_x d_x + F_y d_y$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Cho ba điểm $A(2; -1)$, $B(-4; 3)$, $C(5; 7)$. Tính toạ độ các vector $\overrightarrow{AB}$, $\overrightarrow{BC}$, độ dài $AB$ và tích vô hướng $\overrightarrow{AB} \cdot \overrightarrow{BC}$.

<details markdown="1">
<summary>Đáp án</summary>

- $\overrightarrow{AB} = (-4 - 2;\; 3 - (-1)) = (-6; 4)$.
- $\overrightarrow{BC} = (5 - (-4);\; 7 - 3) = (9; 4)$.
- $AB = \sqrt{(-6)^2 + 4^2} = \sqrt{52} = 2\sqrt{13}$.
- $\overrightarrow{AB} \cdot \overrightarrow{BC} = (-6) \cdot 9 + 4 \cdot 4 = -54 + 16 = -38$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tam giác ABC vuông cân và hình vuông ABCD]({{ site.baseurl }}/public/images/chapter39/ex_39_01_square_abcd.svg)

Cho $\vec{u} = (2; -4)$ và $\vec{v} = (-1; k)$.
1. Tìm $k$ để $\vec{u}$ và $\vec{v}$ cùng phương.
2. Tìm $k$ để $\vec{u}$ và $\vec{v}$ vuông góc với nhau.

<details markdown="1">
<summary>Đáp án</summary>

1. $\vec{u}, \vec{v}$ cùng phương $\iff 2 \cdot k - (-4) \cdot (-1) = 0 \iff 2k - 4 = 0 \iff k = 2$.
2. $\vec{u} \perp \vec{v} \iff 2 \cdot (-1) + (-4) \cdot k = 0 \iff -2 - 4k = 0 \iff k = -\dfrac{1}{2}$.

</details>

### Bậc 3: Phân tích và Chứng minh

Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có $A(1; 1)$, $B(5; 3)$, $C(3; 7)$.
1. Chứng minh $\triangle ABC$ vuông cân tại $B$.
2. Tìm toạ độ điểm $D$ sao cho tứ giác $ABCD$ là hình vuông.

<details markdown="1">
<summary>Đáp án</summary>

1. $\overrightarrow{BA} = (-4; -2)$, $\overrightarrow{BC} = (-2; 4)$.
   - Tích vô hướng: $\overrightarrow{BA} \cdot \overrightarrow{BC} = (-4)(-2) + (-2)(4) = 8 - 8 = 0 \implies BA \perp BC$.
   - Độ dài: $BA = \sqrt{(-4)^2 + (-2)^2} = \sqrt{20}$, $BC = \sqrt{(-2)^2 + 4^2} = \sqrt{20}$.
   Vậy $\triangle ABC$ vuông cân tại $B$.
2. Vì $\triangle ABC$ vuông cân tại $B$, $ABCD$ là hình vuông khi và chỉ khi $ABCD$ là hình bình hành, tức $\overrightarrow{AD} = \overrightarrow{BC} = (-2; 4)$.
   Suy ra $D(1 - 2;\; 1 + 4) = (-1; 5)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi muốn kiểm tra xem ba điểm $A(x_A; y_A), B(x_B; y_B), C(x_C; y_C)$ có thẳng hàng hay không, một bạn đề xuất tính $AB, BC, AC$ rồi kiểm tra $AB + BC = AC$, còn bạn khác lại kiểm tra điều kiện cùng phương $x_1 y_2 - x_2 y_1 = 0$ của $\overrightarrow{AB}$ và $\overrightarrow{AC}$. Phương pháp nào nhanh và ít sai số hơn? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Phương pháp kiểm tra **cùng phương bằng tích chéo** $x_1 y_2 - x_2 y_1 = 0$ nhanh hơn và chính xác hơn hẳn vì:
1. Chỉ cần phép trừ và phép nhân số nguyên/hữu tỉ, **không chứa căn bậc hai** (còn tính $AB, BC, AC$ phải tính $3$ căn bậc hai và dễ bị sai số làm tròn hoặc nhầm thứ tự điểm nằm giữa).
2. Điều kiện cùng phương đúng với mọi thứ tự của $A, B, C$ trên đường thẳng, không cần đoán xem điểm nào nằm giữa hai điểm còn lại.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa định lí Varignon về trung điểm 4 cạnh tứ giác]({{ site.baseurl }}/public/images/chapter39/ex_39_01_varignon.svg)

Nếu định nghĩa trọng tâm $G$ của tam giác có toạ độ là trung bình cộng $3$ đỉnh, hãy dự đoán toạ độ tâm đối xứng $O'$ của một hình bình hành $ABCD$ khi biết $4$ đỉnh, và chứng minh bằng toạ độ rằng nếu $M, N, P, Q$ là trung điểm bốn cạnh của một tứ giác bất kì $ABCD$ trong $Oxy$ thì tứ giác $MNPQ$ luôn là một hình bình hành (định lí Varignon)!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $\vec{a} = (2; -3)$ và $\vec{b} = (-1; 5)$. Tính toạ độ của $2\vec{a} + \vec{b}$ và tích vô hướng $\vec{a} \cdot \vec{b}$.

<details markdown="1">
<summary>Đáp án</summary>

$2\vec{a} + \vec{b} = (4 - 1;\; -6 + 5) = (3; -1)$.
$\vec{a} \cdot \vec{b} = 2 \cdot (-1) + (-3) \cdot 5 = -2 - 15 = -17$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $A(-2; 3), B(4; 1), C(1; 5)$. Tìm toạ độ trung điểm $M$ của $AB$ và trọng tâm $G$ của $\triangle ABC$.

<details markdown="1">
<summary>Đáp án</summary>

$M\left(\dfrac{-2 + 4}{2}; \dfrac{3 + 1}{2}\right) = (1; 2)$.
$G\left(\dfrac{-2 + 4 + 1}{3}; \dfrac{3 + 1 + 5}{3}\right) = (1; 3)$.

</details>

**Bài tập 3 (Vận dụng).** Cho $A(1; 1), B(3; 5), C(5; m)$. Tìm $m$ để $A, B, C$ thẳng hàng.

<details markdown="1">
<summary>Đáp án</summary>

$\overrightarrow{AB} = (2; 4)$, $\overrightarrow{AC} = (4; m - 1)$.
Ba điểm thẳng hàng $\iff \overrightarrow{AB}, \overrightarrow{AC}$ cùng phương $\iff \dfrac{4}{2} = \dfrac{m - 1}{4} \iff m - 1 = 8 \implies m = 9$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A)$ (**ngọn trừ gốc**); $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- **Vuông góc:** $x_1 x_2 + y_1 y_2 = 0$; **Cùng phương:** $x_1 y_2 - x_2 y_1 = 0$.
- **Trung điểm:** $\left(\dfrac{x_A + x_B}{2};\; \dfrac{y_A + y_B}{2}\right)$; **Trọng tâm:** $\left(\dfrac{x_A + x_B + x_C}{3};\; \dfrac{y_A + y_B + y_C}{3}\right)$.

</div>
