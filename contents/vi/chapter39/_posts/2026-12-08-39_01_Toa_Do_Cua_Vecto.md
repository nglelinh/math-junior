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

Hình học thuần tuý cần kẻ thêm nhiều đường phụ, nhưng khi đặt cả hình vẽ lên hệ trục toạ độ $Oxy$, mọi điểm biến thành cặp số $(x; y)$ và mọi phép toán vector — cộng, trừ, kiểm tra thẳng hàng hay vuông góc — đều quy về các phép tính cộng trừ nhân chia con số thuần tuý!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định toạ độ của $\overrightarrow{AB} = (x_B - x_A; y_B - y_A)$ khi biết toạ độ $A, B$;
- tính toạ độ trung điểm đoạn thẳng, trọng tâm tam giác;
- áp dụng biểu thức toạ độ của **độ dài vector** và **tích vô hướng** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2$.

</div>

## Biểu thức toạ độ của các phép toán vector

Cho $\vec{u} = (x_1; y_1)$, $\vec{v} = (x_2; y_2)$ và $A(x_A; y_A), B(x_B; y_B), C(x_C; y_C)$:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Bảng công thức toạ độ trong $Oxy$).**
- **Vector nối hai điểm:** $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A)$ (lấy **ngọn trừ gốc**!).
- **Cộng, trừ, nhân số:** $\vec{u} \pm \vec{v} = (x_1 \pm x_2;\; y_1 \pm y_2)$, $\;k\vec{u} = (kx_1;\; ky_1)$.
- **Độ dài và khoảng cách:** $\lvert \vec{u} \rvert = \sqrt{x_1^2 + y_1^2}$, $\;AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- **Tích vô hướng:** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 \implies \vec{u} \perp \vec{v} \iff x_1 x_2 + y_1 y_2 = 0$.
- **Trung điểm $I$ của $AB$:** $I\left(\dfrac{x_A + x_B}{2};\; \dfrac{y_A + y_B}{2}\right)$.
- **Trọng tâm $G$ của $\triangle ABC$:** $G\left(\dfrac{x_A + x_B + x_C}{3};\; \dfrac{y_A + y_B + y_C}{3}\right)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $A(1; 2)$, $B(4; 6)$ và $C(-3; 5)$. Chứng minh $\triangle ABC$ vuông tại $A$ và tính diện tích $\triangle ABC$.

- $\overrightarrow{AB} = (4 - 1; 6 - 2) = (3; 4)$, $\;\overrightarrow{AC} = (-3 - 1; 5 - 2) = (-4; 3)$.
- Tích vô hướng: $\overrightarrow{AB} \cdot \overrightarrow{AC} = 3 \cdot (-4) + 4 \cdot 3 = -12 + 12 = 0 \implies AB \perp AC$.
- Độ dài: $AB = \sqrt{3^2 + 4^2} = 5$, $AC = \sqrt{(-4)^2 + 3^2} = 5$.
- Diện tích: $S_{\triangle ABC} = \dfrac{1}{2} AB \cdot AC = \dfrac{25}{2} = 12{,}5$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\vec{a} = (2; -3)$ và $\vec{b} = (-1; 5)$. Tính toạ độ của $2\vec{a} + \vec{b}$ và tích vô hướng $\vec{a} \cdot \vec{b}$.

<details>
<summary>Đáp án</summary>

$2\vec{a} + \vec{b} = (4 - 1;\; -6 + 5) = (3; -1)$.
$\vec{a} \cdot \vec{b} = 2 \cdot (-1) + (-3) \cdot 5 = -2 - 15 = -17$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $A(-2; 3), B(4; 1), C(1; 5)$. Tìm toạ độ trung điểm $M$ của $AB$ và trọng tâm $G$ của $\triangle ABC$.

<details>
<summary>Đáp án</summary>

$M\left(\dfrac{-2 + 4}{2}; \dfrac{3 + 1}{2}\right) = (1; 2)$.
$G\left(\dfrac{-2 + 4 + 1}{3}; \dfrac{3 + 1 + 5}{3}\right) = (1; 3)$.

</details>

**Bài tập 3 (Vận dụng).** Cho $A(1; 1), B(3; 5), C(5; m)$. Tìm $m$ để $A, B, C$ thẳng hàng.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} = (2; 4)$, $\overrightarrow{AC} = (4; m - 1)$.
Ba điểm thẳng hàng $\iff \overrightarrow{AB}, \overrightarrow{AC}$ cùng phương $\iff \dfrac{4}{2} = \dfrac{m - 1}{4} \iff m - 1 = 8 \implies m = 9$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\overrightarrow{AB}$ = **ngọn trừ gốc** $(x_B - x_A; y_B - y_A)$.
- Vuông góc: $x_1 x_2 + y_1 y_2 = 0$; Cùng phương: $x_1 y_2 - x_2 y_1 = 0$.
</div>
