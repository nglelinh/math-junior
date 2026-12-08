---
layout: post
title: "Đa thức một biến"
chapter: '11'
order: 2
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đơn thức, đa thức một biến, cách thu gọn và sắp xếp theo luỹ thừa giảm dần, xác định bậc, hệ số và nghiệm."
---

Những biểu thức gọn gàng như $3x^2 - 5x + 2$ hay $x^3 + 4x$ — chỉ chứa một chữ cái $x$ với các số mũ tự nhiên — gọi là **đa thức một biến**. Chúng xuất hiện ở khắp nơi: từ quỹ đạo quả bóng bay trong vật lí đến đường cong thiết kế ô tô.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết đơn thức một biến và đa thức một biến;
- thu gọn và sắp xếp đa thức theo luỹ thừa giảm dần (hoặc tăng dần) của biến;
- xác định **bậc**, **hệ số cao nhất**, **hệ số tự do** và kiểm tra **nghiệm** của đa thức.

</div>

## Đơn thức và đa thức một biến

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đơn thức và đa thức một biến).**
- **Đơn thức một biến** (biến $x$) là biểu thức có dạng $a x^k$, với $a \in \mathbb{R}$ (hệ số) và $k \in \mathbb{N}$ (bậc, nếu $a \neq 0$).
- **Đa thức một biến** là tổng của những đơn thức của cùng một biến đó. Mỗi đơn thức trong tổng là một **hạng tử** của đa thức.
</div>

Để làm việc thuận tiện, ta luôn **thu gọn** (cộng trừ các hạng tử cùng bậc) và **sắp xếp** các hạng tử theo luỹ thừa giảm dần của $x$:

$$P(x) = a_n x^n + a_{n-1} x^{n-1} + \ldots + a_1 x + a_0 \qquad (a_n \neq 0).$$

Khi đó:
- $n$ là **bậc** của đa thức $P(x)$ (số mũ cao nhất của $x$ có hệ số khác $0$).
- $a_n$ là **hệ số cao nhất**; $a_0$ là **hệ số tự do**.
- Số $0$ được coi là đa thức không và **không có bậc**.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thu gọn và sắp xếp $P(x) = 3x - 2x^3 + 5 + 4x^3 - 3x + x^2$.

$$P(x) = (-2x^3 + 4x^3) + x^2 + (3x - 3x) + 5 = 2x^3 + x^2 + 5.$$

Đa thức $P(x)$ có **bậc $3$**, **hệ số cao nhất là $2$** và **hệ số tự do là $5$**.
</div>

## Nghiệm của đa thức một biến

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Nghiệm của đa thức).** Nếu tại $x = a$, giá trị của đa thức $P(x)$ bằng $0$ (tức $P(a) = 0$) thì ta nói $a$ (hay $x = a$) là một **nghiệm** của đa thức $P(x)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Kiểm tra xem $x = 2$ và $x = -1$ có phải là nghiệm của $Q(x) = x^2 - x - 2$ không.
- $Q(2) = 2^2 - 2 - 2 = 0 \implies x = 2$ là nghiệm của $Q(x)$.
- $Q(-1) = (-1)^2 - (-1) - 2 = 1 + 1 - 2 = 0 \implies x = -1$ cũng là nghiệm của $Q(x)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm bậc, hệ số cao nhất và hệ số tự do của đa thức $A(x) = -4x^5 + 2x^2 - 7$.

<details>
<summary>Đáp án</summary>

Bậc: $5$; hệ số cao nhất: $-4$; hệ số tự do: $-7$.

</details>

**Bài tập 2 (Thông hiểu).** Thu gọn đa thức $B(x) = 5x^3 - 2x^2 + 4x - 5x^3 + 7x^2 - 1$ rồi tìm bậc của $B(x)$.

<details>
<summary>Đáp án</summary>

$B(x) = (5x^3 - 5x^3) + (-2x^2 + 7x^2) + 4x - 1 = 5x^2 + 4x - 1$. Vậy $B(x)$ có bậc $2$.

</details>

**Bài tập 3 (Vận dụng).** Tìm nghiệm của các đa thức sau: a) $f(x) = 3x - 12$; b) $g(x) = x^2 - 9$.

<details>
<summary>Đáp án</summary>

a) $3x - 12 = 0 \implies x = 4$.
b) $x^2 - 9 = 0 \implies x^2 = 9 \implies x = 3$ hoặc $x = -3$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phải **thu gọn** đa thức trước khi xác định bậc và hệ số cao nhất.
- $x = a$ là nghiệm của $P(x) \iff P(a) = 0$.
</div>
