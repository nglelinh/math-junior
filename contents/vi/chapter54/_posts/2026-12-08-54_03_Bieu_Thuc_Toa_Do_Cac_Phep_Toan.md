---
layout: post
title: "Biểu thức toạ độ của các phép toán vector"
chapter: '54'
order: 3
lang: vi
categories:
- chapter54
lesson_type: required
excerpt: "Công thức toạ độ cho tổng, hiệu, tích với một số, tích vô hướng, độ dài, góc giữa hai vector, trung điểm và trọng tâm trong Oxyz."
---

Một khi đã gắn toạ độ $(x; y; z)$ cho các điểm trong không gian, ta không cần vẽ hình $3$D phức tạp nữa: tính độ dài đoạn thẳng, góc giữa hai vector hay kiểm tra vuông góc đều thực hiện trực tiếp bằng máy tính với $3$ toạ độ!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính toạ độ của $\overrightarrow{AB}$, tổng hiệu vector, tích với một số, **trung điểm** và **trọng tâm** trong $Oxyz$;
- tính độ dài vector, **tích vô hướng** và **góc giữa hai vector** $\cos(\vec{u}, \vec{v})$;
- tính **tích có hướng** $[\vec{u}, \vec{v}]$ để tìm nhanh một vector vuông góc với cả hai vector cho trước và tính diện tích tam giác.

</div>

## Bài toán mở đầu

Một máy bay không người lái (drone) bay thẳng từ trạm $A(10; 20; 5)$ đến trạm $B(40; 60; 55)$ (đơn vị mét), trong khi một camera an ninh đặt tại điểm $C(0; 0; 10)$ liên tục xoay theo để ghi hình toàn bộ đường bay.

Từ những bộ ba con số toạ độ khô khan ấy, không cần căng thước dây hay đo góc ngoài trời, làm sao kỹ sư điều khiển tính ngay được: độ dài đường bay $AB$, toạ độ trạm tiếp sóng đặt đúng ở chính giữa $AB$, và góc quét $\widehat{ACB}$ mà camera phải xoay?

**Câu hỏi:** Tại sao tích vô hướng trong không gian $Oxyz$ lại rút gọn thành công thức đại số đơn giản $x_1 x_2 + y_1 y_2 + z_1 z_2$, và làm sao phân biệt **tích vô hướng** với **tích có hướng** của hai vector?

## Trực giác và Khám phá

Bí mật nằm ở tính trực chuẩn của bộ ba vector đơn vị $\vec{i}, \vec{j}, \vec{k}$:
- $\vec{i}^2 = \vec{j}^2 = \vec{k}^2 = 1$ (vì độ dài bằng $1$);
- $\vec{i} \cdot \vec{j} = \vec{j} \cdot \vec{k} = \vec{k} \cdot \vec{i} = 0$ (vì đôi một vuông góc).

Khi khai triển tích vô hướng $\vec{u} \cdot \vec{v} = (x_1\vec{i} + y_1\vec{j} + z_1\vec{k}) \cdot (x_2\vec{i} + y_2\vec{j} + z_2\vec{k})$, toàn bộ $6$ tích chéo giữa các vector đơn vị khác tên đều triệt tiêu bằng $0$, chỉ còn lại đúng ba cặp cùng tên: $x_1 x_2 + y_1 y_2 + z_1 z_2$! Tương tự, độ dài $\lvert \vec{u} \rvert = \sqrt{\vec{u}^2} = \sqrt{x_1^2 + y_1^2 + z_1^2}$ chính là định lí Pythagore áp dụng hai lần trong hình hộp chữ nhật.

Cần phân biệt rạch ròi hai phép nhân vector:
- **Tích vô hướng** $\vec{u} \cdot \vec{v}$ trả về **một số thực** — dùng để đo góc và kiểm tra vuông góc ($\vec{u} \cdot \vec{v} = 0$).
- **Tích có hướng** $[\vec{u}, \vec{v}]$ trả về **một vector** vuông góc với cả $\vec{u}$ và $\vec{v}$ — chìa khóa vàng để tìm vector pháp tuyến của mặt phẳng và tính diện tích tam giác trong không gian!

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5403-vector-operations-oxyz.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5403-vector-operations-oxyz.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

Trong toàn bộ bài học, xét $\vec{u} = (x_1; y_1; z_1)$, $\vec{v} = (x_2; y_2; z_2)$ và các điểm $A(x_A; y_A; z_A)$, $B(x_B; y_B; z_B)$, $C(x_C; y_C; z_C)$.

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Toạ độ các phép toán, điểm đặc biệt và góc trong $Oxyz$).**
- **Vector nối hai điểm:** $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A;\; z_B - z_A)$.
- **Phép toán tuyến tính:** $\vec{u} \pm \vec{v} = (x_1 \pm x_2;\; y_1 \pm y_2;\; z_1 \pm z_2)$; $\quad k\vec{u} = (kx_1;\; ky_1;\; kz_1)$.
- **Trung điểm $I$ của $AB$:** $I\left(\dfrac{x_A + x_B}{2};\; \dfrac{y_A + y_B}{2};\; \dfrac{z_A + z_B}{2}\right)$.
- **Trọng tâm $G$ của $\triangle ABC$:** $G\left(\dfrac{x_A + x_B + x_C}{3};\; \dfrac{y_A + y_B + y_C}{3};\; \dfrac{z_A + z_B + z_C}{3}\right)$.
- **Độ dài:** $\lvert \vec{u} \rvert = \sqrt{x_1^2 + y_1^2 + z_1^2}$; $\quad AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$.
- **Tích vô hướng và vuông góc:** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 + z_1 z_2$; $\quad \vec{u} \perp \vec{v} \iff x_1 x_2 + y_1 y_2 + z_1 z_2 = 0$.
- **Cosin góc giữa hai vector** ($\vec{u}, \vec{v} \neq \vec{0}$):

  $$\cos(\vec{u}, \vec{v}) = \dfrac{\vec{u} \cdot \vec{v}}{\lvert \vec{u} \rvert \cdot \lvert \vec{v} \rvert} = \dfrac{x_1 x_2 + y_1 y_2 + z_1 z_2}{\sqrt{x_1^2 + y_1^2 + z_1^2}\sqrt{x_2^2 + y_2^2 + z_2^2}}.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích có hướng của hai vector).** **Tích có hướng** (hay *tích vector*) của $\vec{u} = (x_1; y_1; z_1)$ và $\vec{v} = (x_2; y_2; z_2)$, kí hiệu $[\vec{u}, \vec{v}]$ (hoặc $\vec{u} \times \vec{v}$), là một vector xác định bởi:

$$[\vec{u}, \vec{v}] = \left(y_1 z_2 - z_1 y_2;\; z_1 x_2 - x_1 z_2;\; x_1 y_2 - y_1 x_2\right).$$

**Tính chất nổi bật:**
- $[\vec{u}, \vec{v}]$ vuông góc với cả $\vec{u}$ và $\vec{v}$;
- $\vec{u}, \vec{v}$ cùng phương $\iff [\vec{u}, \vec{v}] = \vec{0}$;
- Diện tích tam giác $ABC$: $S_{\triangle ABC} = \dfrac{1}{2}\lvert [\overrightarrow{AB}, \overrightarrow{AC}] \rvert$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Tính $\overrightarrow{AB}$ bị ngược chiều:** Phải lấy **điểm cuối trừ điểm đầu** ($B - A$), đừng lấy $A - B$.
2. **Nhầm dấu thành phần thứ hai của tích có hướng $[\vec{u}, \vec{v}]$:** Theo quy tắc vòng tròn $x \to y \to z \to x$:
   - Hoành độ ($x$): che cột $x$, lấy $y_1 z_2 - z_1 y_2$.
   - Tung độ ($y$): che cột $y$, lấy **$z_1 x_2 - x_1 z_2$** (nhớ lấy $z$ trước $x$!).
   - Cao độ ($z$): che cột $z$, lấy $x_1 y_2 - y_1 x_2$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tích vô hướng và tích có hướng).** Cho $\vec{u} = (1; 2; -1)$ và $\vec{v} = (2; -1; 0)$. Tính $\vec{u} \cdot \vec{v}$ và $[\vec{u}, \vec{v}]$.

*Lời giải.*
- Tích vô hướng: $\vec{u} \cdot \vec{v} = 1 \cdot 2 + 2 \cdot (-1) + (-1) \cdot 0 = 2 - 2 + 0 = 0 \implies \vec{u} \perp \vec{v}$.
- Tích có hướng:

  $$[\vec{u}, \vec{v}] = \bigl(2 \cdot 0 - (-1)(-1);\; (-1) \cdot 2 - 1 \cdot 0;\; 1 \cdot (-1) - 2 \cdot 2\bigr) = (-1; -2; -5).$$

*(Kiểm tra nhanh: $(-1)\cdot 1 + (-2)\cdot 2 + (-5)(-1) = -1 - 4 + 5 = 0$, đúng vuông góc với $\vec{u}$!)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính góc và diện tích tam giác trong $Oxyz$).** Cho ba điểm $A(1; 0; 1)$, $B(2; 1; 0)$ và $C(0; 1; 2)$. Tính $\cos\widehat{BAC}$ và diện tích $\triangle ABC$.

*Lời giải.*
- Tính hai vector xuất phát từ $A$: $\overrightarrow{AB} = (1; 1; -1)$ và $\overrightarrow{AC} = (-1; 1; 1)$.
- Độ dài: $AB = \sqrt{1^2 + 1^2 + (-1)^2} = \sqrt{3}$; $\;AC = \sqrt{(-1)^2 + 1^2 + 1^2} = \sqrt{3}$.
- Cosin góc $\widehat{BAC}$:

  $$\cos\widehat{BAC} = \dfrac{\overrightarrow{AB} \cdot \overrightarrow{AC}}{AB \cdot AC} = \dfrac{1(-1) + 1 \cdot 1 + (-1) \cdot 1}{\sqrt{3} \cdot \sqrt{3}} = -\dfrac{1}{3}.$$

- Tính tích có hướng: $[\overrightarrow{AB}, \overrightarrow{AC}] = (1\cdot 1 - (-1)\cdot 1;\; (-1)(-1) - 1\cdot 1;\; 1\cdot 1 - 1(-1)) = (2; 0; 2)$.
- Diện tích tam giác: $S_{\triangle ABC} = \dfrac{1}{2}\lvert [\overrightarrow{AB}, \overrightarrow{AC}] \rvert = \dfrac{1}{2}\sqrt{2^2 + 0^2 + 2^2} = \dfrac{1}{2}\sqrt{8} = \sqrt{2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm đỉnh thứ tư của hình bình hành và trọng tâm).** Cho $A(1; 2; -1)$, $B(3; 0; 2)$ và $C(2; -1; 4)$.
1. Tìm toạ độ điểm $D$ sao cho $ABCD$ là hình bình hành.
2. Tìm toạ độ trọng tâm $G$ của $\triangle ABC$.

*Lời giải.*
1. $ABCD$ là hình bình hành $\iff \overrightarrow{AB} = \overrightarrow{DC}$.
   Ta có $\overrightarrow{AB} = (2; -2; 3)$ và $\overrightarrow{DC} = (2 - x_D;\; -1 - y_D;\; 4 - z_D)$.
   Suy ra: $\begin{cases} 2 - x_D = 2 \\ -1 - y_D = -2 \\ 4 - z_D = 3 \end{cases} \iff \begin{cases} x_D = 0 \\ y_D = 1 \\ z_D = 1 \end{cases} \implies D(0; 1; 1)$.
2. Trọng tâm $G$: $G\left(\dfrac{1 + 3 + 2}{3};\; \dfrac{2 + 0 - 1}{3};\; \dfrac{-1 + 2 + 4}{3}\right) = \left(2;\; \dfrac{1}{3};\; \dfrac{5}{3}\right)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm điểm trên trục toạ độ thỏa mãn điều kiện vuông góc).** Cho $A(1; 2; 1)$ và $B(5; -2; -1)$. Tìm toạ độ điểm $M$ thuộc trục $Ox$ sao cho $MA \perp MB$.

*Lời giải.*
Vì $M \in Ox$ nên $M(x; 0; 0)$. Ta có $\overrightarrow{MA} = (1 - x; 2; 1)$ và $\overrightarrow{MB} = (5 - x; -2; -1)$.
Để $MA \perp MB$:

$$\overrightarrow{MA} \cdot \overrightarrow{MB} = 0 \iff (1 - x)(5 - x) + 2(-2) + 1(-1) = 0 \iff (x^2 - 6x + 5) - 5 = 0 \iff x^2 - 6x = 0.$$

Giải ra $x = 0$ hoặc $x = 6$. Vậy có hai điểm thỏa mãn là $M_1(0; 0; 0)$ và $M_2(6; 0; 0)$.
</div>

## Ứng dụng

1. **Chiếu sáng bề mặt trong Đồ họa 3D và Game.** Trong các phần mềm dựng hình $3$D (như Blender hay Unity), mọi bề mặt vật thể đều được ghép từ hàng triệu tam giác nhỏ $\triangle ABC$. Để tính độ sáng của một tam giác dưới nguồn sáng hướng $\vec{L}$, máy tính lấy tích có hướng $\vec{n} = [\overrightarrow{AB}, \overrightarrow{AC}]$ để tìm vector pháp tuyến vuông góc bề mặt, rồi tính độ sáng tỉ lệ với $\cos\theta = \dfrac{\vec{n} \cdot \vec{L}}{\lvert \vec{n} \rvert \lvert \vec{L} \rvert}$. Bề mặt hướng thẳng về phía đèn ($\cos\theta \approx 1$) sẽ sáng rực rỡ nhất!

2. **Tối ưu đường bay Drone.** Từ bài toán mở đầu với $A(10; 20; 5)$ và $B(40; 60; 55)$, chỉ cần một phép trừ toạ độ $\overrightarrow{AB} = (30; 40; 50)$ là máy tính tìm ngay được trung điểm đặt trạm tiếp sóng $I(25; 40; 30)$ và góc quét $\widehat{ACB}$ của camera tại $C(0; 0; 10)$ bằng $\cos(\overrightarrow{CA}, \overrightarrow{CB})$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tích có hướng hai vectơ trong không gian]({{ site.baseurl }}/public/images/chapter54/ex_54_03_cross_product.svg)

1. Cho $\vec{u} = (2; -1; 3)$ và $\vec{v} = (1; 4; -2)$. Tính:
   a) $2\vec{u} - \vec{v}$; $\qquad$ b) $\lvert \vec{u} \rvert$ và $\vec{u} \cdot \vec{v}$; $\qquad$ c) $[\vec{u}, \vec{v}]$.
2. Cho $A(2; -1; 4)$, $B(0; 3; -2)$, $C(4; 1; 1)$. Tìm toạ độ trọng tâm $G$ của $\triangle ABC$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $2\vec{u} - \vec{v} = (4 - 1;\; -2 - 4;\; 6 - (-2)) = (3; -6; 8)$.
   b) $\lvert \vec{u} \rvert = \sqrt{4 + 1 + 9} = \sqrt{14}$; $\;\vec{u} \cdot \vec{v} = 2 \cdot 1 + (-1)\cdot 4 + 3(-2) = -8$.
   c) $[\vec{u}, \vec{v}] = ((-1)(-2) - 3 \cdot 4;\; 3 \cdot 1 - 2(-2);\; 2 \cdot 4 - (-1)\cdot 1) = (-10; 7; 9)$.
2. $G\left(\dfrac{2 + 0 + 4}{3};\; \dfrac{-1 + 3 + 1}{3};\; \dfrac{4 - 2 + 1}{3}\right) = (2; 1; 1)$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa trọng tâm tam giác và điểm đối xứng trong Oxyz]({{ site.baseurl }}/public/images/chapter54/ex_54_03_centroid_3d.svg)

1. Cho hai vector $\vec{a} = (1; -2; 3)$ và $\vec{b} = (-2; 4; m)$. Tìm $m$ để $\vec{a}$ và $\vec{b}$ cùng phương.
2. Cho $A(1; 2; 3)$ và $B(3; -2; 1)$. Nếu $I$ là trung điểm $AB$ thì $B$ có phải là điểm đối xứng của $A$ qua $I$ không? Tìm điểm $C$ sao cho $B$ là trung điểm của $AC$.

<details markdown="1">
<summary>Đáp án</summary>

1. Hai vector cùng phương khi tỉ số toạ độ tương ứng bằng nhau: $\dfrac{-2}{1} = \dfrac{4}{-2} = \dfrac{m}{3} \implies m = -6$.
   (Hoặc kiểm tra $[\vec{a}, \vec{b}] = \vec{0}$).
2. Đúng, $B$ đối xứng với $A$ qua $I$. Vì $B$ là trung điểm $AC$: $x_C = 2x_B - x_A = 5$, $y_C = -4 - 2 = -6$, $z_C = 2 - 3 = -1$. Vậy $C(5; -6; -1)$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho ba điểm $A(1; 1; 1)$, $B(2; 3; 0)$, $C(0; 2; 3)$. Chứng minh $A, B, C$ không thẳng hàng và tính diện tích $\triangle ABC$.
2. Cho bốn điểm $A(1; 0; 0)$, $B(0; 2; 0)$, $C(0; 0; 3)$ và $D(1; 2; 3)$. Chứng minh rằng $ABCD$ không đồng phẳng (tạo thành một tứ diện) bằng cách tính $[\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\overrightarrow{AB} = (1; 2; -1)$, $\overrightarrow{AC} = (-1; 1; 2)$.
   Tích có hướng $[\overrightarrow{AB}, \overrightarrow{AC}] = (2\cdot 2 - (-1)\cdot 1;\; (-1)(-1) - 1\cdot 2;\; 1\cdot 1 - 2(-1)) = (5; -1; 3) \neq \vec{0}$, nên $A, B, C$ không thẳng hàng.
   Diện tích: $S_{\triangle ABC} = \dfrac{1}{2}\sqrt{5^2 + (-1)^2 + 3^2} = \dfrac{\sqrt{35}}{2}$.
2. $\overrightarrow{AB} = (-1; 2; 0)$, $\overrightarrow{AC} = (-1; 0; 3)$, $\overrightarrow{AD} = (0; 2; 3)$.
   $[\overrightarrow{AB}, \overrightarrow{AC}] = (6; 3; 2)$.
   Tích hỗn tạp: $[\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD} = 6 \cdot 0 + 3 \cdot 2 + 2 \cdot 3 = 12 \neq 0$, chứng tỏ $4$ điểm không đồng phẳng!

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Hùng muốn kiểm tra xem ba điểm $A, B, C$ có thẳng hàng không nên tính $\overrightarrow{AB} \cdot \overrightarrow{AC}$. Nếu tích vô hướng đó bằng $0$ thì $A, B, C$ có thẳng hàng không? Nên dùng tích vô hướng hay tích có hướng để kiểm tra tính thẳng hàng của $3$ điểm?
2. So sánh hai biểu thức $\cos(\overrightarrow{AB}, \overrightarrow{AC})$ và $\cos(\overrightarrow{BA}, \overrightarrow{AC})$ trong một tam giác nhọn $\triangle ABC$. Tại sao chúng lại trái dấu nhau?

<details markdown="1">
<summary>Đáp án</summary>

1. Nếu $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$ thì $AB \perp AC$ (tạo thành tam giác vuông tại $A$, hoàn toàn **không** thẳng hàng!). Để kiểm tra $3$ điểm thẳng hàng, phải kiểm tra $\overrightarrow{AB}$ và $\overrightarrow{AC}$ **cùng phương** (dùng tỉ số toạ độ hoặc tích có hướng $[\overrightarrow{AB}, \overrightarrow{AC}] = \vec{0}$).
2. Vì $\overrightarrow{BA} = -\overrightarrow{AB}$, nên góc $(\overrightarrow{BA}, \overrightarrow{AC})$ bù với góc $(\overrightarrow{AB}, \overrightarrow{AC}) = \widehat{BAC}$. Do đó $\cos(\overrightarrow{BA}, \overrightarrow{AC}) = -\cos\widehat{BAC}$ (trái dấu nhau).

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu biết $[\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD} \neq 0$ chứng tỏ $4$ điểm tạo thành tứ diện (như Bài tập 3), hãy tìm hiểu xem thể tích của khối tứ diện $ABCD$ liên hệ với giá trị tuyệt đối $\lvert [\overrightarrow{AB}, \overrightarrow{AC}] \cdot \overrightarrow{AD} \rvert$ theo hệ số bằng bao nhiêu ($\dfrac{1}{2}$, $\dfrac{1}{3}$ hay $\dfrac{1}{6}$)?
2. Tại sao tích có hướng $[\vec{u}, \vec{v}]$ **không có tính chất giao hoán** mà lại thỏa mãn $[\vec{u}, \vec{v}] = -[\vec{v}, \vec{u}]$? Điều này ứng với việc đổi chiều trục quay như thế nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $A(1; -2; 3)$ và $B(3; 0; 1)$. Tính độ dài đoạn $AB$ và toạ độ trung điểm $I$ của $AB$.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} = (2; 2; -2) \implies AB = \sqrt{2^2 + 2^2 + (-2)^2} = \sqrt{12} = 2\sqrt{3}$.
Trung điểm $I(2; -1; 2)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm $m$ để hai vector $\vec{a} = (1; -2; 3)$ và $\vec{b} = (2; m; -2)$ vuông góc với nhau.

<details>
<summary>Đáp án</summary>

$\vec{a} \cdot \vec{b} = 1 \cdot 2 + (-2) \cdot m + 3 \cdot (-2) = -2m - 4 = 0 \implies m = -2$.

</details>

**Bài tập 3 (Vận dụng).** Một máy bay không người lái (drone) bay từ vị trí $A(10; 20; 5)$ đến vị trí $B(40; 60; 55)$ (đơn vị mét) trong thời gian $10$ giây. Tính quãng đường bay và tốc độ trung bình của drone.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} = (30; 40; 50) \implies AB = \sqrt{30^2 + 40^2 + 50^2} = \sqrt{5\,000} = 50\sqrt{2} \approx 70{,}71\text{ m}$.
Tốc độ trung bình: $v = \dfrac{50\sqrt{2}}{10} = 5\sqrt{2} \approx 7{,}07\text{ m/s}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\overrightarrow{AB} = B - A$; trung điểm $I = \dfrac{A + B}{2}$; trọng tâm tam giác $G = \dfrac{A + B + C}{3}$.
- **Tích vô hướng** ($\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 + z_1 z_2$) cho ra **1 số thực**, dùng để tính góc và kiểm tra vuông góc ($\vec{u} \cdot \vec{v} = 0$).
- **Tích có hướng** ($[\vec{u}, \vec{v}]$) cho ra **1 vector** vuông góc với cả $\vec{u}, \vec{v}$, dùng để kiểm tra cùng phương và tính diện tích tam giác ($S = \dfrac{1}{2}\lvert [\overrightarrow{AB}, \overrightarrow{AC}] \rvert$).
</div>
