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

- tính toạ độ của $\overrightarrow{AB}$, tổng hiệu vector, trung điểm và trọng tâm trong $Oxyz$;
- tính độ dài vector, tích vô hướng và **góc giữa hai vector** $\cos(\vec{u}, \vec{v})$;
- tính **tích có hướng** $[\vec{u}, \vec{v}]$ để tìm nhanh một vector vuông góc với cả hai vector cho trước.

</div>

## Bảng công thức toạ độ trong $Oxyz$

Cho $\vec{u} = (x_1; y_1; z_1)$, $\vec{v} = (x_2; y_2; z_2)$ và $A(x_A; y_A; z_A)$, $B(x_B; y_B; z_B)$:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Toạ độ các phép toán trong $Oxyz$).**
- $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A;\; z_B - z_A)$.
- $\vec{u} \pm \vec{v} = (x_1 \pm x_2;\; y_1 \pm y_2;\; z_1 \pm z_2)$; $\;k\vec{u} = (kx_1; ky_1; kz_1)$.
- **Độ dài:** $\lvert \vec{u} \rvert = \sqrt{x_1^2 + y_1^2 + z_1^2}$; $\;AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$.
- **Tích vô hướng:** $\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2 + z_1 z_2 \implies \vec{u} \perp \vec{v} \iff x_1 x_2 + y_1 y_2 + z_1 z_2 = 0$.
- **Cosin góc giữa hai vector:** $\cos(\vec{u}, \vec{v}) = \dfrac{x_1 x_2 + y_1 y_2 + z_1 z_2}{\sqrt{x_1^2 + y_1^2 + z_1^2}\sqrt{x_2^2 + y_2^2 + z_2^2}}$.
- **Tích có hướng** (vector vuông góc với cả $\vec{u}$ và $\vec{v}$):
  $$[\vec{u}, \vec{v}] = \left(y_1 z_2 - z_1 y_2;\; z_1 x_2 - x_1 z_2;\; x_1 y_2 - y_1 x_2\right).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\vec{u} = (1; 2; -1)$ và $\vec{v} = (2; -1; 0)$. Tính $\vec{u} \cdot \vec{v}$ và $[\vec{u}, \vec{v}]$.
- $\vec{u} \cdot \vec{v} = 1 \cdot 2 + 2 \cdot (-1) + (-1) \cdot 0 = 0 \implies \vec{u} \perp \vec{v}$.
- $[\vec{u}, \vec{v}] = (2 \cdot 0 - (-1)(-1);\; (-1)\cdot 2 - 1 \cdot 0;\; 1(-1) - 2 \cdot 2) = (-1; -2; -5)$.
</div>

## Bài tập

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
- **Tích vô hướng** cho ra **1 số** (dùng để tính góc và kiểm tra vuông góc); **tích có hướng** cho ra **1 vector** vuông góc với cả $\vec{u}, \vec{v}$ (dùng để tìm VTPT mặt phẳng!).
</div>
