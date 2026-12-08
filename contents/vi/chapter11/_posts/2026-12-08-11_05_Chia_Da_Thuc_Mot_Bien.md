---
layout: post
title: "Chia đa thức một biến"
chapter: '11'
order: 5
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Chia đơn thức cho đơn thức, chia đa thức cho đơn thức và thuật toán đặt chia đa thức một biến (chia hết và chia có dư)."
---

Phép chia đa thức một biến hoạt động theo đúng quy trình "đặt tính chia dài" của số tự nhiên ở tiểu học: chia hạng tử bậc cao nhất trước, nhân ngược lại, trừ đi để hạ bậc, rồi lặp lại cho tới khi phần dư có bậc nhỏ hơn đa thức chia.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chia đơn thức cho đơn thức và đa thức cho đơn thức (trừ số mũ: $x^m : x^n = x^{m-n}$ với $m \ge n$);
- thực hiện phép chia hai đa thức một biến đã sắp xếp (cả chia hết và chia có dư);
- viết đúng đẳng thức phép chia có dư $A(x) = B(x) \cdot Q(x) + R(x)$.

</div>

## Chia cho đơn thức

- **Chia đơn thức cho đơn thức:** $(ax^m) : (bx^n) = \dfrac{a}{b} x^{m - n}$ (với $b \neq 0, m \ge n$).
- **Chia đa thức cho đơn thức:** chia từng hạng tử của đa thức cho đơn thức rồi cộng các thương lại.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $(6x^4 - 9x^3 + 12x^2) : (3x^2) = 2x^2 - 3x + 4$.
</div>

## Chia đa thức cho đa thức một biến

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phép chia có dư đa thức).** Với hai đa thức một biến $A(x)$ và $B(x) \neq 0$, tồn tại duy nhất hai đa thức thương $Q(x)$ và dư $R(x)$ sao cho:

$$A(x) = B(x) \cdot Q(x) + R(x),$$

trong đó $R(x) = 0$ (phép **chia hết**) hoặc bậc của $R(x)$ **nhỏ hơn** bậc của $B(x)$.
</div>

**Quy trình đặt chia:**
1. Sắp xếp cả $A(x)$ và $B(x)$ theo luỹ thừa giảm dần của $x$ (chừa chỗ trống nếu $A(x)$ khuyết bậc).
2. Lấy hạng tử bậc cao nhất của $A(x)$ chia cho hạng tử bậc cao nhất của $B(x)$ để được hạng tử đầu tiên của thương.
3. Nhân hạng tử vừa tìm với $B(x)$ rồi trừ khỏi $A(x)$ để được **dư thứ nhất**.
4. Lặp lại cho đến khi bậc của phần dư nhỏ hơn bậc của $B(x)$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chia $A(x) = 2x^3 - 3x^2 - 3x + 5$ cho $B(x) = x - 2$.

- Bước 1: $2x^3 : x = 2x^2$. Nhân ngược: $2x^2(x - 2) = 2x^3 - 4x^2$. Trừ đi còn: $x^2 - 3x + 5$.
- Bước 2: $x^2 : x = x$. Nhân ngược: $x(x - 2) = x^2 - 2x$. Trừ đi còn: $-x + 5$.
- Bước 3: $(-x) : x = -1$. Nhân ngược: $-1(x - 2) = -x + 2$. Trừ đi còn: **$3$**.

Vậy $2x^3 - 3x^2 - 3x + 5 = (x - 2)(2x^2 + x - 1) + 3$ (thương $2x^2 + x - 1$, dư $3$).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $(10x^5 - 5x^3 + 15x^2) : (-5x^2)$.

<details>
<summary>Đáp án</summary>

$-2x^3 + x - 3$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $(x^2 - 5x + 6) : (x - 2)$.

<details>
<summary>Đáp án</summary>

$x^2 : x = x$, trừ $x(x - 2) = x^2 - 2x$ còn $-3x + 6$; $(-3x) : x = -3$, trừ $-3(x - 2)$ còn $0$.
Kết quả: $x - 3$ (chia hết).

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $a$ để đa thức $x^3 - 3x^2 + 5x + a$ chia hết cho $x - 2$.

<details>
<summary>Đáp án</summary>

Thực hiện chia hoặc thay $x = 2$:
Khi chia $x^3 - 3x^2 + 5x + a$ cho $x - 2$, thương là $x^2 - x + 3$ và dư là $a + 6$.
Để chia hết thì $a + 6 = 0 \implies a = -6$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trước khi đặt chia đa thức, luôn **sắp xếp giảm dần** theo luỹ thừa của $x$ và chừa cột cho các bậc bị khuyết.
- Quá trình chia dừng lại khi phần dư bằng $0$ (chia hết) hoặc có bậc **nhỏ hơn hẳn** bậc đa thức chia.
</div>
