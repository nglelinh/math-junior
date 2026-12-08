---
layout: post
title: "Căn bậc hai và căn thức bậc hai"
chapter: '27'
order: 1
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Căn bậc hai của số không âm, điều kiện xác định của căn thức bậc hai và hằng đẳng thức căn A bình bằng giá trị tuyệt đối của A."
---

Ở lớp 7, $\sqrt{25} = 5$ là căn bậc hai số học của một con số. Nhưng khi bên trong dấu căn là một biểu thức chứa $x$ như $\sqrt{2x - 6}$ hoặc $\sqrt{(x - 3)^2}$, ta có **căn thức bậc hai** — và ta phải cực kì cẩn thận với hai điều: điều kiện để biểu thức trong căn **không âm** và dấu **giá trị tuyệt đối** khi phá căn của một bình phương!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt hai căn bậc hai của số $a > 0$ ($\sqrt{a}$ và $-\sqrt{a}$) với căn bậc hai số học ($\sqrt{a}$);
- tìm **điều kiện xác định** của $\sqrt{A}$ (tức $A \ge 0$);
- áp dụng chính xác hằng đẳng thức $\sqrt{A^2} = \lvert A \rvert$ để rút gọn biểu thức.

</div>

## Căn thức bậc hai và điều kiện xác định

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Căn thức bậc hai).** Với $A$ là một biểu thức đại số, $\sqrt{A}$ được gọi là **căn thức bậc hai** của $A$, và $A$ là **biểu thức lấy căn**.
Biểu thức $\sqrt{A}$ **xác định (có nghĩa)** khi và chỉ khi **$A \ge 0$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm điều kiện xác định của:
- $\sqrt{3x - 6}$: xác định khi $3x - 6 \ge 0 \iff x \ge 2$.
- $\dfrac{1}{\sqrt{5 - x}}$: vừa có căn ở mẫu nên cần $5 - x > 0 \iff x < 5$.
</div>

## Hằng đẳng thức $\sqrt{A^2} = \lvert A \rvert$

<div class="textbook-theorem" markdown="1">
**Định lí 1.** Với mọi biểu thức $A$:

$$\sqrt{A^2} = \lvert A \rvert = \begin{cases} A & \text{nếu } A \ge 0, \\ -A & \text{nếu } A < 0. \end{cases}$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Sai lầm kinh điển!** Viết $\sqrt{(-5)^2} = -5$ là **sai hoàn toàn**, vì căn bậc hai số học không bao giờ âm! Đúng phải là $\sqrt{(-5)^2} = \lvert -5 \rvert = 5$. Tương tự, $\sqrt{(1 - \sqrt{2})^2} = \lvert 1 - \sqrt{2} \rvert = \sqrt{2} - 1$ (vì $1 < \sqrt{2}$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Rút gọn biểu thức $\sqrt{x^2 - 6x + 9}$ với $x < 3$.

Ta viết: $\sqrt{x^2 - 6x + 9} = \sqrt{(x - 3)^2} = \lvert x - 3 \rvert$.
Vì $x < 3$ nên $x - 3 < 0$, do đó $\lvert x - 3 \rvert = -(x - 3) = 3 - x$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm điều kiện xác định của căn thức $\sqrt{4 - 2x}$.

<details>
<summary>Đáp án</summary>

$4 - 2x \ge 0 \iff 2x \le 4 \iff x \le 2$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $A = \sqrt{(2 - \sqrt{5})^2} + \sqrt{(3 - \sqrt{5})^2}$.

<details>
<summary>Đáp án</summary>

Vì $2 = \sqrt{4} < \sqrt{5} < \sqrt{9} = 3$, nên $2 - \sqrt{5} < 0$ và $3 - \sqrt{5} > 0$.
$A = \lvert 2 - \sqrt{5} \rvert + \lvert 3 - \sqrt{5} \rvert = (\sqrt{5} - 2) + (3 - \sqrt{5}) = 1$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình: $\sqrt{4x^2 - 4x + 1} = 5$.

<details>
<summary>Đáp án</summary>

$\sqrt{(2x - 1)^2} = 5 \iff \lvert 2x - 1 \rvert = 5$.
Suy ra $2x - 1 = 5 \implies x = 3$, hoặc $2x - 1 = -5 \implies x = -2$. Vậy $x \in \{-2; 3\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\sqrt{A}$ có nghĩa $\iff A \ge 0$.
- $\sqrt{A^2} = \lvert A \rvert$ — luôn giữ giá trị tuyệt đối trước khi xét dấu của $A$ để phá ngoặc!
</div>
