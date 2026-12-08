---
layout: post
title: "Cộng, trừ đa thức một biến"
chapter: '11'
order: 3
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Hai cách cộng, trừ đa thức một biến (hàng ngang và đặt cột dọc) và cách tìm đa thức chưa biết."
---

Cộng hai đa thức thực chất giống như gộp hai giỏ trái cây cùng loại: cam cộng với cam ($x^2$ với $x^2$), táo cộng với táo ($x$ với $x$), số cộng với số. Chỉ cần giữ đúng dấu của từng hạng tử, đặc biệt là khi thực hiện phép trừ!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- cộng, trừ hai đa thức một biến theo hàng ngang (bỏ dấu ngoặc và nhóm hạng tử cùng bậc);
- đặt tính cộng, trừ theo cột dọc bằng cách xếp thẳng hàng các đơn thức cùng bậc;
- tìm đa thức $M(x)$ biết $M(x) + A(x) = B(x)$ hoặc $A(x) - M(x) = B(x)$.

</div>

## Cách 1: Cộng, trừ theo hàng ngang

1. Viết hai đa thức trong ngoặc, nối bằng dấu `+` hoặc `-`.
2. Bỏ dấu ngoặc (nhớ **đổi dấu tất cả** các hạng tử nếu trước ngoặc có dấu `-`).
3. Nhóm các hạng tử cùng bậc rồi cộng trừ các hệ số.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $P(x) = 3x^2 - 5x + 4$ và $Q(x) = 2x^2 + x - 7$. Tính $P(x) + Q(x)$ và $P(x) - Q(x)$.

- $P(x) + Q(x) = (3x^2 - 5x + 4) + (2x^2 + x - 7) = (3+2)x^2 + (-5+1)x + (4-7) = 5x^2 - 4x - 3$.
- $P(x) - Q(x) = (3x^2 - 5x + 4) - (2x^2 + x - 7) = 3x^2 - 5x + 4 - 2x^2 - x + 7 = x^2 - 6x + 11$.
</div>

## Cách 2: Đặt tính theo cột dọc

Sắp xếp hai đa thức theo luỹ thừa giảm dần của $x$, **để trống** vị trí của bậc bị khuyết, rồi đặt các hạng tử cùng bậc thẳng cột với nhau để cộng hoặc trừ từng cột.

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo tránh sai dấu khi trừ.** Thay vì trừ từng cột dễ nhầm dấu (như $-5x - (+x)$ hay $4 - (-7)$), có thể viết đa thức đối $-Q(x)$ rồi thực hiện phép **cộng** hai đa thức $P(x) + [-Q(x)]$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $A(x) = 4x^3 - 2x + 1$ và $B(x) = -4x^3 + 5x^2 + 2x - 3$. Tính $A(x) + B(x)$.

<details>
<summary>Đáp án</summary>

$A(x) + B(x) = (4x^3 - 4x^3) + 5x^2 + (-2x + 2x) + (1 - 3) = 5x^2 - 2$.

</details>

**Bài tập 2 (Thông hiểu).** Với $A(x)$ và $B(x)$ ở Bài tập 1, tính $A(x) - B(x)$.

<details>
<summary>Đáp án</summary>

$A(x) - B(x) = (4x^3 - 2x + 1) - (-4x^3 + 5x^2 + 2x - 3) = 8x^3 - 5x^2 - 4x + 4$.

</details>

**Bài tập 3 (Vận dụng).** Tìm đa thức $M(x)$ biết: $M(x) - (2x^2 - 3x + 5) = x^2 + 4x - 2$.

<details>
<summary>Đáp án</summary>

$M(x) = (x^2 + 4x - 2) + (2x^2 - 3x + 5) = 3x^2 + x + 3$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chỉ cộng hoặc trừ được các hạng tử có **cùng số mũ** của biến $x$.
- Phép trừ đa thức: đổi dấu mọi hạng tử của đa thức bị trừ rồi cộng lại.
</div>
