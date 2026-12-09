---
layout: post
title: "Phương trình đường thẳng trong mặt phẳng toạ độ"
chapter: '39'
order: 2
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Vector chỉ phương, vector pháp tuyến, phương trình tham số và phương trình tổng quát của đường thẳng."
---

Ở lớp 8–9 ta viết đường thẳng dạng $y = ax + b$, nhưng dạng đó không viết được cho đường thẳng đứng $x = 2$. Dùng **vector chỉ phương** hoặc **vector pháp tuyến**, ta biểu diễn được trọn vẹn mọi đường thẳng trong mặt phẳng qua **phương trình tham số** và **phương trình tổng quát**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt **vector chỉ phương (VTCP)** $\vec{u}$ và **vector pháp tuyến (VTPT)** $\vec{n}$ của đường thẳng, cùng cách chuyển đổi qua lại $\vec{u} = (a; b) \leftrightarrow \vec{n} = (-b; a)$;
- viết **phương trình tham số** và **phương trình tổng quát** của đường thẳng khi biết một điểm đi qua và VTCP/VTPT (hoặc qua $2$ điểm).

</div>

## Phương trình tham số và phương trình tổng quát

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (VTCP và Phương trình tham số).** Vector $\vec{u} = (u_1; u_2) \neq \vec{0}$ có giá song song hoặc trùng với đường thẳng $\Delta$ gọi là **vector chỉ phương (VTCP)** của $\Delta$.
Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0)$ nhận $\vec{u} = (u_1; u_2)$ làm VTCP có **phương trình tham số**:

$$\begin{cases} x = x_0 + u_1 t \\ y = y_0 + u_2 t \end{cases} \quad (t \in \mathbb{R}).$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (VTPT và Phương trình tổng quát).** Vector $\vec{n} = (a; b) \neq \vec{0}$ có giá **vuông góc** với $\Delta$ gọi là **vector pháp tuyến (VTPT)** của $\Delta$.
Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0)$ nhận $\vec{n} = (a; b)$ làm VTPT có **phương trình tổng quát**:

$$a(x - x_0) + b(y - y_0) = 0 \iff ax + by + c = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết phương trình tổng quát đường thẳng $d$ đi qua hai điểm $A(1; 2)$ và $B(3; -4)$.

- $d$ có VTCP $\overrightarrow{AB} = (2; -6)$, rút gọn chọn $\vec{u} = (1; -3)$.
- Suy ra VTPT của $d$ là $\vec{n} = (3; 1)$ (đổi chỗ và đổi dấu một toạ độ vì $1 \cdot 3 + (-3) \cdot 1 = 0$).
- Phương trình tổng quát qua $A(1; 2)$: $3(x - 1) + 1(y - 2) = 0 \iff 3x + y - 5 = 0$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho đường thẳng $\Delta: 2x - 5y + 7 = 0$. Hãy chỉ ra một vector pháp tuyến và một vector chỉ phương của $\Delta$.

<details>
<summary>Đáp án</summary>

VTPT: $\vec{n} = (2; -5)$. VTCP: $\vec{u} = (5; 2)$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình tham số của đường thẳng đi qua $M(2; -1)$ và nhận $\vec{u} = (3; 4)$ làm vector chỉ phương.

<details>
<summary>Đáp án</summary>

$\begin{cases} x = 2 + 3t \\ y = -1 + 4t \end{cases}$ ($t \in \mathbb{R}$).

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình tổng quát của đường trung trực đoạn thẳng $AB$ với $A(1; 3)$ và $B(5; 1)$.

<details>
<summary>Đáp án</summary>

Trung điểm của $AB$ là $I(3; 2)$. Đường trung trực đi qua $I(3; 2)$ và nhận $\overrightarrow{AB} = (4; -2)$ làm VTPT (rút gọn $\vec{n} = (2; -1)$).
Phương trình: $2(x - 3) - 1(y - 2) = 0 \iff 2x - y - 4 = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tham số:** dùng VTCP $\vec{u}$ ($x = x_0 + u_1 t, y = y_0 + u_2 t$).
- **Tổng quát:** dùng VTPT $\vec{n} = (a; b)$ ($a(x - x_0) + b(y - y_0) = 0$).
</div>
