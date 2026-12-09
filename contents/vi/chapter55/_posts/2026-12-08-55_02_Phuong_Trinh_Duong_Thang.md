---
layout: post
title: "Phương trình đường thẳng trong không gian"
chapter: '55'
order: 2
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Phương trình tham số và phương trình chính tắc của đường thẳng trong Oxyz, cùng cách xét vị trí tương đối hai đường thẳng."
---

Trong không gian $Oxyz$, một đường thẳng được xác định duy nhất bởi $1$ điểm đi qua và $1$ **vector chỉ phương** $\vec{u} = (a; b; c)$. Nếu thay tham số $t$ (giống thời gian chuyển động) vào công thức, ta thu được **phương trình tham số**; còn khi khử $t$ đi (nếu $a, b, c \neq 0$), ta có **phương trình chính tắc** gọn gàng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết **phương trình tham số** và **phương trình chính tắc** của đường thẳng đi qua $M_0$ có VTCP $\vec{u} = (a; b; c)$;
- chuyển đổi qua lại giữa phương trình tham số và phương trình chính tắc;
- xét vị trí tương đối giữa hai đường thẳng ($d_1 \parallel d_2$, trùng nhau, cắt nhau hay chéo nhau).

</div>

## Phương trình tham số và phương trình chính tắc

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình đường thẳng trong $Oxyz$).** Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0; z_0)$ và có VTCP $\vec{u} = (a; b; c) \neq \vec{0}$:
- **Phương trình tham số:** $\begin{cases} x = x_0 + at \\ y = y_0 + bt \\ z = z_0 + ct \end{cases}$ ($t \in \mathbb{R}$).
- **Phương trình chính tắc** (khi $a, b, c$ đều khác $0$):
  $$\dfrac{x - x_0}{a} = \dfrac{y - y_0}{b} = \dfrac{z - z_0}{c}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết phương trình tham số và chính tắc của đường thẳng đi qua $A(1; -2; 3)$ và $B(2; 0; 1)$.

- VTCP: $\overrightarrow{AB} = (1; 2; -2)$.
- Phương trình tham số: $\begin{cases} x = 1 + t \\ y = -2 + 2t \\ z = 3 - 2t \end{cases}$ ($t \in \mathbb{R}$).
- Phương trình chính tắc: $\dfrac{x - 1}{1} = \dfrac{y + 2}{2} = \dfrac{z - 3}{-2}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho đường thẳng $d: \dfrac{x - 2}{3} = \dfrac{y + 1}{-2} = \dfrac{z}{5}$. Chỉ ra một điểm đi qua và một vector chỉ phương của $d$.

<details>
<summary>Đáp án</summary>

Đi qua điểm $M(2; -1; 0)$ và có VTCP $\vec{u} = (3; -2; 5)$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình tham số đường thẳng $\Delta$ đi qua $M(1; 0; -2)$ và vuông góc với mặt phẳng $(P): 2x - 3y + z - 4 = 0$.

<details>
<summary>Đáp án</summary>

Vì $\Delta \perp (P)$ nên $\Delta$ nhận VTPT của $(P)$ làm VTCP: $\vec{u} = (2; -3; 1)$.
Phương trình tham số: $\begin{cases} x = 1 + 2t \\ y = -3t \\ z = -2 + t. \end{cases}$

</details>

**Bài tập 3 (Vận dụng).** Tìm giao điểm $M$ của đường thẳng $d: \begin{cases} x = 1 + t \\ y = 2 - t \\ z = 3t \end{cases}$ và mặt phẳng $(P): x + 2y + z - 9 = 0$.

<details>
<summary>Đáp án</summary>

Thay $x, y, z$ theo $t$ vào $(P)$: $(1 + t) + 2(2 - t) + 3t - 9 = 0 \iff 2t - 4 = 0 \implies t = 2$.
Thay $t = 2$ lại vào $d$, được giao điểm $M(3; 0; 6)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Muốn tìm giao điểm đường thẳng và mặt phẳng, thay thẳng $x(t), y(t), z(t)$ từ phương trình tham số vào phương trình mặt phẳng để giải ra $t$!
</div>
