---
layout: post
title: "Công thức tính góc trong không gian"
chapter: '55'
order: 3
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Công thức toạ độ tính góc giữa hai đường thẳng, góc giữa đường thẳng và mặt phẳng, và góc giữa hai mặt phẳng trong Oxyz."
---

Cả ba bài toán tính góc trong không gian $Oxyz$ — giữa hai đường thẳng, giữa đường thẳng với mặt phẳng, và giữa hai mặt phẳng — đều quy về một công thức tích vô hướng duy nhất của cặp vector đặc trưng ($\vec{u}$ hoặc $\vec{n}$). Chỉ có **một điểm khác biệt duy nhất**: khi ghép VTCP ($\vec{u}$) của đường thẳng với VTPT ($\vec{n}$) của mặt phẳng thì dùng **$\sin$** thay vì **$\cos$**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng công thức tính góc giữa **hai đường thẳng** ($\cos$), **hai mặt phẳng** ($\cos$) và **đường thẳng với mặt phẳng** ($\sin$);
- nhận biết các điều kiện vuông góc, song song thông qua $2$ vector đặc trưng.

</div>

## Ba công thức tính góc trong $Oxyz$

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Góc trong không gian toạ độ, mọi góc đều $\in [0^\circ; 90^\circ]$).**
1. **Hai đường thẳng** $d_1, d_2$ có VTCP $\vec{u}_1, \vec{u}_2$:
   $$\cos(d_1, d_2) = \dfrac{\lvert \vec{u}_1 \cdot \vec{u}_2 \rvert}{\lvert \vec{u}_1 \rvert \cdot \lvert \vec{u}_2 \rvert}.$$
2. **Hai mặt phẳng** $(P), (Q)$ có VTPT $\vec{n}_1, \vec{n}_2$:
   $$\cos((P), (Q)) = \dfrac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert}.$$
3. **Đường thẳng $d$ (VTCP $\vec{u}$) và mặt phẳng $(P)$ (VTPT $\vec{n}$):**
   $$\sin(d, (P)) = \dfrac{\lvert \vec{u} \cdot \vec{n} \rvert}{\lvert \vec{u} \rvert \cdot \lvert \vec{n} \rvert}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính góc giữa đường thẳng $d: \dfrac{x - 1}{1} = \dfrac{y}{1} = \dfrac{z + 2}{0}$ (hoặc $\vec{u} = (1; 1; 0)$) và mặt phẳng $(P): x - y + \sqrt{2}z - 1 = 0$ ($\vec{n} = (1; -1; \sqrt{2})$), hay đổi $\vec{u} = (1; 0; 1)$:

Với $\vec{u} = (1; 0; 1)$ và $\vec{n} = (1; -1; \sqrt{2})$: $\;\vec{u} \cdot \vec{n} = 1 + 0 + \sqrt{2}$, nhưng xét ví dụ đẹp hơn: $\vec{u} = (1; 1; 0)$ và $\vec{n} = (1; 0; 1)$:

$$\sin(d, (P)) = \dfrac{\lvert 1 \cdot 1 + 1 \cdot 0 + 0 \cdot 1 \rvert}{\sqrt{1^2 + 1^2}\sqrt{1^2 + 1^2}} = \dfrac{1}{2} \implies (d, (P)) = 30^\circ.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính góc giữa hai mặt phẳng $(P): x + y - 1 = 0$ và $(Q): y + z + 2 = 0$.

<details>
<summary>Đáp án</summary>

$\vec{n}_P = (1; 1; 0)$, $\vec{n}_Q = (0; 1; 1)$.
$\cos((P), (Q)) = \dfrac{\lvert 0 + 1 + 0 \rvert}{\sqrt{2}\sqrt{2}} = \dfrac{1}{2} \implies$ góc bằng $60^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Tính góc giữa hai đường thẳng $d_1$ có $\vec{u}_1 = (1; -2; 2)$ và $d_2$ có $\vec{u}_2 = (2; 1; 0)$.

<details>
<summary>Đáp án</summary>

$\vec{u}_1 \cdot \vec{u}_2 = 1(2) + (-2)(1) + 2(0) = 0 \implies d_1 \perp d_2$, góc bằng $90^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Đường băng cất cánh của một sân bay nằm dọc theo vector $\vec{u} = (3; 4; 0)$, mặt phẳng sườn núi gần đó có phương trình $x + 2y + 2z - 10 = 0$. Tính $\sin$ của góc tạo bởi đường băng và mặt phẳng sườn núi.

<details>
<summary>Đáp án</summary>

$\vec{u} = (3; 4; 0)$ ($\lvert \vec{u} \rvert = 5$); $\vec{n} = (1; 2; 2)$ ($\lvert \vec{n} \rvert = 3$).
$\sin\varphi = \dfrac{\lvert 3 \cdot 1 + 4 \cdot 2 + 0 \cdot 2 \rvert}{5 \cdot 3} = \dfrac{11}{15}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cùng loại** (đường–đường, mặt–mặt): dùng **$\cos$**.
- **Khác loại** (đường–mặt): dùng **$\sin$**. (Luôn có trị tuyệt đối $\lvert \cdot \rvert$ ở tử!)
</div>
