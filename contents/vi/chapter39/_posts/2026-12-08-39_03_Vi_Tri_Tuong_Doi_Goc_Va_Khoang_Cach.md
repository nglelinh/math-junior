---
layout: post
title: "Vị trí tương đối, góc và khoảng cách"
chapter: '39'
order: 3
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Xét vị trí tương đối của hai đường thẳng, công thức tính góc giữa hai đường thẳng và khoảng cách từ một điểm đến một đường thẳng."
---

Có phương trình tổng quát $ax + by + c = 0$, ta không chỉ biết hai đường thẳng cắt nhau hay song song mà còn tính được chính xác **góc nhọn** giữa chúng và **khoảng cách ngắn nhất** từ một điểm tới một đường thẳng chỉ bằng một phép thay số!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xét vị trí tương đối (cắt nhau, song song, trùng nhau, vuông góc) của hai đường thẳng;
- tính **góc giữa hai đường thẳng** ($\cos\varphi = \lvert \cos(\vec{n}_1, \vec{n}_2) \rvert$);
- áp dụng thành thạo công thức **khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $\Delta$**.

</div>

## Góc giữa hai đường thẳng và khoảng cách

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Góc giữa hai đường thẳng).** Góc $\varphi \in [0^\circ; 90^\circ]$ giữa hai đường thẳng $\Delta_1: a_1 x + b_1 y + c_1 = 0$ và $\Delta_2: a_2 x + b_2 y + c_2 = 0$ được tính bởi:

$$\cos\varphi = \dfrac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert} = \dfrac{\lvert a_1 a_2 + b_1 b_2 \rvert}{\sqrt{a_1^2 + b_1^2}\sqrt{a_2^2 + b_2^2}}.$$

Đặc biệt: $\Delta_1 \perp \Delta_2 \iff a_1 a_2 + b_1 b_2 = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Khoảng cách từ điểm đến đường thẳng).** Khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $\Delta: ax + by + c = 0$ là:

$$d(M, \Delta) = \dfrac{\lvert a x_0 + b y_0 + c \rvert}{\sqrt{a^2 + b^2}}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính khoảng cách từ $M(1; 4)$ đến $\Delta: 3x - 4y + 4 = 0$.

$$d(M, \Delta) = \dfrac{\lvert 3 \cdot 1 - 4 \cdot 4 + 4 \rvert}{\sqrt{3^2 + (-4)^2}} = \dfrac{\lvert -9 \rvert}{5} = \dfrac{9}{5} = 1{,}8.$$
</div>

## Minh hoạ: Đo khoảng cách từ điểm $M$ đến đường thẳng $\Delta$

Hãy bấm lên lưới toạ độ để đặt điểm $M(x_0; y_0)$ và xem đoạn vuông góc màu đỏ từ $M$ hạ xuống đường thẳng $\Delta: 3x - 4y + 4 = 0$ thay đổi như thế nào:

{% include interactive-frame.html path="interactives/chapter39/line-distance.html" title="Minh hoạ: Khoảng cách từ điểm đến đường thẳng" description="Đặt điểm M(x₀; y₀) trên mặt phẳng Oxy để tính trực tiếp khoảng cách d(M, Δ)." height="300px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính khoảng cách từ gốc toạ độ $O(0; 0)$ đến đường thẳng $d: 5x + 12y - 26 = 0$.

<details>
<summary>Đáp án</summary>

$d(O, d) = \dfrac{\lvert -26 \rvert}{\sqrt{5^2 + 12^2}} = \dfrac{26}{13} = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tính góc giữa hai đường thẳng $d_1: x + 2y - 1 = 0$ và $d_2: x - 3y + 5 = 0$.

<details>
<summary>Đáp án</summary>

$\vec{n}_1 = (1; 2)$, $\vec{n}_2 = (1; -3)$.
$\cos\varphi = \dfrac{\lvert 1 \cdot 1 + 2 \cdot (-3) \rvert}{\sqrt{1 + 4}\sqrt{1 + 9}} = \dfrac{\lvert -5 \rvert}{\sqrt{5}\sqrt{10}} = \dfrac{5}{5\sqrt{2}} = \dfrac{\sqrt{2}}{2} \implies \varphi = 45^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Tính khoảng cách giữa hai đường thẳng song song $d_1: 3x + 4y - 2 = 0$ và $d_2: 3x + 4y + 8 = 0$.

<details>
<summary>Đáp án</summary>

Lấy điểm $A(0; -2) \in d_2$ (vì $3(0) + 4(-2) + 8 = 0$).
Khoảng cách giữa $d_1$ và $d_2$ chính là $d(A, d_1) = \dfrac{\lvert 3(0) + 4(-2) - 2 \rvert}{\sqrt{3^2 + 4^2}} = \dfrac{10}{5} = 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ dấu **giá trị tuyệt đối** ở tử số của cả công thức góc $\cos\varphi$ và công thức khoảng cách $d(M, \Delta)$!
</div>
