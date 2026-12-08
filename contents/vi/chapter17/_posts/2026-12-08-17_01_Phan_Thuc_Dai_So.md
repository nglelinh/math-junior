---
layout: post
title: "Phân thức đại số và tính chất cơ bản"
chapter: '17'
order: 1
lang: vi
categories:
- chapter17
lesson_type: required
excerpt: "Định nghĩa phân thức đại số, điều kiện xác định của phân thức, hai phân thức bằng nhau và cách rút gọn phân thức."
---

Mở rộng từ phân số $\dfrac{a}{b}$ (tử và mẫu là số nguyên) sang biểu thức đại số $\dfrac{A}{B}$ (tử và mẫu là đa thức), ta thu được **phân thức đại số** — ví dụ công thức thời gian $t = \dfrac{120}{v + 5}$ khi xuôi dòng. Nhưng vì phép chia cho $0$ vô nghĩa, ta luôn phải chú ý **điều kiện xác định** của mẫu thức.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phân thức đại số và tìm **điều kiện xác định** (ĐKXĐ) của phân thức;
- kiểm tra hai phân thức bằng nhau bằng tích chéo $AD = BC$;
- vận dụng tính chất cơ bản (nhân hoặc chia cả tử và mẫu cho cùng đa thức khác $0$) và quy tắc đổi dấu để **rút gọn phân thức**.

</div>

## Phân thức đại số và điều kiện xác định

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân thức đại số).** Một **phân thức đại số** (nói gọn là phân thức) là biểu thức có dạng $\dfrac{A}{B}$, trong đó $A, B$ là những đa thức và $B$ khác đa thức không.
- **Điều kiện xác định (ĐKXĐ)** của phân thức $\dfrac{A}{B}$ là điều kiện của biến để giá trị của mẫu thức $B \neq 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm điều kiện xác định của phân thức $\dfrac{x + 2}{x^2 - 9}$ và tính giá trị tại $x = 5$.

- ĐKXĐ: $x^2 - 9 \neq 0 \iff (x - 3)(x + 3) \neq 0 \iff x \neq 3$ và $x \neq -3$.
- Tại $x = 5$ (thoả mãn ĐKXĐ), giá trị phân thức là $\dfrac{5 + 2}{5^2 - 9} = \dfrac{7}{16}$.
</div>

## Tính chất cơ bản và rút gọn phân thức

<div class="textbook-theorem" markdown="1">
**Tính chất 1.**
- Nếu nhân cả tử và mẫu với cùng một đa thức $M$ khác đa thức không: $\dfrac{A}{B} = \dfrac{A \cdot M}{B \cdot M}$.
- Nếu chia cả tử và mẫu cho một nhân tử chung $N$: $\dfrac{A}{B} = \dfrac{A : N}{B : N}$.
- **Quy tắc đổi dấu:** $\dfrac{A}{B} = \dfrac{-A}{-B}$ và $\dfrac{-A}{B} = \dfrac{A}{-B} = -\dfrac{A}{B}$.
</div>

Để **rút gọn phân thức**, ta phân tích cả tử và mẫu thành nhân tử để tìm nhân tử chung, rồi chia cả tử và mẫu cho nhân tử chung đó.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Rút gọn phân thức $\dfrac{x^2 - 4}{x^2 + 4x + 4}$ (với $x \neq -2$).

$$\dfrac{x^2 - 4}{x^2 + 4x + 4} = \dfrac{(x - 2)(x + 2)}{(x + 2)^2} = \dfrac{x - 2}{x + 2}.$$
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter17/rational-expr.html" title="Minh hoạ: Điều kiện xác định & Tiệm cận của phân thức" description="Trượt tham số a để thấy đường thẳng x = a nơi mẫu số bằng 0 và đồ thị bị tách đôi." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm ĐKXĐ của phân thức $\dfrac{3x - 1}{2x - 6}$.

<details>
<summary>Đáp án</summary>

$2x - 6 \neq 0 \iff x \neq 3$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn phân thức: $\dfrac{5x^2 - 5y^2}{x^2 - 2xy + y^2}$ ($x \neq y$).

<details>
<summary>Đáp án</summary>

$\dfrac{5(x - y)(x + y)}{(x - y)^2} = \dfrac{5(x + y)}{x - y}$.

</details>

**Bài tập 3 (Vận dụng).** Dùng quy tắc đổi dấu để rút gọn phân thức $\dfrac{4 - x^2}{x^2 - 2x}$ ($x \neq 0, x \neq 2$).

<details>
<summary>Đáp án</summary>

$\dfrac{-(x^2 - 4)}{x(x - 2)} = \dfrac{-(x - 2)(x + 2)}{x(x - 2)} = \dfrac{-(x + 2)}{x} = -\dfrac{x + 2}{x}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- ĐKXĐ của $\dfrac{A}{B}$ là $B \neq 0$.
- Muốn rút gọn phân thức, **phân tích tử và mẫu thành nhân tử** rồi chia cho nhân tử chung (tuyệt đối không rút gọn các hạng tử ở phép cộng!).
</div>
