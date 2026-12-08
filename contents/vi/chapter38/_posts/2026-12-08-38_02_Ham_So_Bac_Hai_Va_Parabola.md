---
layout: post
title: "Hàm số bậc hai và parabola"
chapter: '38'
order: 2
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Đỉnh, trục đối xứng, chiều biến thiên, cách vẽ parabola và ứng dụng cổng parabol trong thực tế."
---

Khi đá một quả bóng lên cao, phun một tia nước từ vòi tưới cây, hoặc thiết kế một chiếc cầu vòm thép, đường cong xuất hiện trong tự nhiên và kĩ thuật gần như luôn là một **parabola** — đồ thị của hàm số bậc hai $y = ax^2 + bx + c$ ($a \ne 0$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định toạ độ đỉnh, trục đối xứng và bề lõm của parabola $y = ax^2 + bx + c$;
- lập bảng biến thiên và vẽ đúng đồ thị hàm số bậc hai;
- mô hình hoá bài toán thực tế về chiều cao cổng vòm hoặc giá trị lớn nhất, nhỏ nhất bằng hàm số bậc hai.

</div>

## Đỉnh, trục đối xứng và dạng chính tắc

Bằng cách tách hằng đẳng thức (hoàn thành bình phương), mọi hàm số bậc hai đều viết được thành:

$$y = ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 - \frac{\Delta}{4a}, \qquad \Delta = b^2 - 4ac.$$

Vì $\left(x + \dfrac{b}{2a}\right)^2 \ge 0$ với mọi $x \in \mathbb{R}$, đồ thị đổi chiều đúng tại $x = -\dfrac{b}{2a}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các yếu tố của parabola).** Cho hàm số bậc hai $y = ax^2 + bx + c$ ($a \ne 0$, $\Delta = b^2 - 4ac$):

- **Đỉnh:** $I\left(-\dfrac{b}{2a};\, -\dfrac{\Delta}{4a}\right)$.
- **Trục đối xứng:** đường thẳng $x = -\dfrac{b}{2a}$.
- **Bề lõm:** hướng lên trên nếu $a > 0$ (đỉnh là điểm thấp nhất); hướng xuống dưới nếu $a < 0$ (đỉnh là điểm cao nhất).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Khảo sát và tìm các yếu tố của hàm số $y = x^2 - 4x + 3$.

- Hệ số $a = 1 > 0$: bề lõm hướng lên trên.
- Hoành độ đỉnh: $x_I = -\dfrac{-4}{2 \cdot 1} = 2$. Thay vào hàm số: $y_I = 2^2 - 4 \cdot 2 + 3 = -1$. Vậy đỉnh là $I(2; -1)$ và trục đối xứng là $x = 2$.
- Giao với trục tung ($x = 0$): $y = 3$, được điểm $(0; 3)$.
- Giao với trục hoành ($y = 0$): $x^2 - 4x + 3 = 0 \iff x = 1$ hoặc $x = 3$, được $(1; 0)$ và $(3; 0)$.
</div>

## Minh hoạ: Kéo hệ số $a, b, c$ của parabola

Thử kéo ba thanh trượt $a, b, c$ để thấy đỉnh màu đỏ, trục đối xứng nét đứt và các giao điểm với trục hoành thay đổi trực tiếp ra sao:

{% include interactive-frame.html path="interactives/chapter38/quadratic-graph.html" title="Minh hoạ: Đồ thị hàm số bậc hai y = ax² + bx + c" description="Điều chỉnh các hệ số a, b, c để quan sát đỉnh, trục đối xứng và số nghiệm." height="430px" %}

## Chiều biến thiên và ứng dụng thực tế

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Chiều biến thiên của hàm số bậc hai).**

- Nếu $a > 0$: hàm số nghịch biến trên $\left(-\infty; -\dfrac{b}{2a}\right)$ và đồng biến trên $\left(-\dfrac{b}{2a}; +\infty\right)$; giá trị nhỏ nhất là $y_{\min} = -\dfrac{\Delta}{4a}$.
- Nếu $a < 0$: hàm số đồng biến trên $\left(-\infty; -\dfrac{b}{2a}\right)$ và nghịch biến trên $\left(-\dfrac{b}{2a}; +\infty\right)$; giá trị lớn nhất là $y_{\max} = -\dfrac{\Delta}{4a}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cổng chào hình parabola).** Một cổng chào hình parabola có chiều rộng chân cổng là $8\text{ m}$ và chiều cao lớn nhất ở chính giữa là $4\text{ m}$. Chọn hệ trục toạ độ $Oxy$ sao cho chân cổng nằm trên trục $Ox$ tại $(-4; 0)$ và $(4; 0)$, còn đỉnh cổng ở $(0; 4)$.

Phương trình parabola có dạng $y = ax^2 + 4$. Vì đồ thị đi qua $(4; 0)$ nên:

$$0 = a \cdot 4^2 + 4 \implies 16a = -4 \implies a = -\dfrac{1}{4}.$$

Một xe tải rộng $4\text{ m}$ đi chính giữa cổng (ứng với $x = \pm 2$) muốn chui lọt thì chiều cao xe phải nhỏ hơn:

$$y(2) = -\dfrac{1}{4} \cdot 2^2 + 4 = 3\text{ m}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm toạ độ đỉnh và trục đối xứng của parabola $y = -2x^2 + 8x - 5$.

<details>
<summary>Đáp án</summary>

$x_I = -\dfrac{8}{2(-2)} = 2$, $y_I = -2(2)^2 + 8(2) - 5 = 3$. Vậy đỉnh $I(2; 3)$, trục đối xứng $x = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm hàm số bậc hai $y = ax^2 + bx + c$ biết đồ thị có đỉnh $I(1; -2)$ và đi qua điểm $A(3; 6)$.

<details>
<summary>Đáp án</summary>

Dùng dạng đỉnh $y = a(x - 1)^2 - 2$. Thay $A(3; 6)$: $6 = a(3 - 1)^2 - 2 = 4a - 2 \implies a = 2$.
Vậy $y = 2(x - 1)^2 - 2 = 2x^2 - 4x$.

</details>

**Bài tập 3 (Vận dụng).** Một người nông dân có $40\text{ m}$ lưới rào để quây thành một mảnh vườn hình chữ nhật sát một bức tường dài có sẵn (chỉ rào $3$ cạnh). Diện tích lớn nhất có thể quây được là bao nhiêu?

<details>
<summary>Đáp án</summary>

Gọi chiều rộng vuông góc tường là $x$ ($0 < x < 20$), khi đó chiều dài song song tường là $40 - 2x$.
Diện tích mảnh vườn: $S(x) = x(40 - 2x) = -2x^2 + 40x$.
Vì $a = -2 < 0$, diện tích đạt cực đại tại $x_I = -\dfrac{40}{2(-2)} = 10\text{ m}$, khi đó $S_{\max} = 10 \cdot (40 - 20) = 200\text{ m}^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Parabola $y = ax^2 + bx + c$ ($a \ne 0$) có đỉnh $I\left(-\dfrac{b}{2a}; -\dfrac{\Delta}{4a}\right)$ và trục đối xứng $x = -\dfrac{b}{2a}$.
- Dấu của $a$ quyết định bề lõm ($a > 0$ hướng lên, có cực tiểu; $a < 0$ hướng xuống, có cực đại).
- Khi lập mô hình bài toán thực tế, chọn hệ trục toạ độ gắn với đỉnh hoặc trục đối xứng giúp tìm $a, b, c$ rất nhanh.
</div>
