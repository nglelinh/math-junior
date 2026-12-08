---
layout: post
title: "Nhân và chia phân thức đại số"
chapter: '17'
order: 3
lang: vi
categories:
- chapter17
lesson_type: required
excerpt: "Quy tắc nhân, chia hai phân thức đại số, phân thức nghịch đảo và rút gọn biểu thức hữu tỉ tổng hợp."
---

Khác với phép cộng trừ phải quy đồng vất vả, phép **nhân** và **chia** phân thức lại gọn hơn nhiều: nhân tử với tử, mẫu với mẫu, rồi chém bỏ các nhân tử chung ở trên tử và dưới mẫu trước khi nhân bung ra!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện phép nhân hai phân thức đại số;
- tìm **phân thức nghịch đảo** và thực hiện phép chia phân thức;
- rút gọn các biểu thức hữu tỉ phối hợp nhiều phép toán (cộng, trừ, nhân, chia).

</div>

## Nhân và chia phân thức

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân và chia phân thức).**
- **Phép nhân:** $\dfrac{A}{B} \cdot \dfrac{C}{D} = \dfrac{A \cdot C}{B \cdot D}$ ($B, D \neq 0$).
- **Phép chia:** Muốn chia $\dfrac{A}{B}$ cho $\dfrac{C}{D}$ khác $0$, ta nhân $\dfrac{A}{B}$ với **phân thức nghịch đảo** $\dfrac{D}{C}$:
  $$\dfrac{A}{B} : \dfrac{C}{D} = \dfrac{A}{B} \cdot \dfrac{D}{C} = \dfrac{A \cdot D}{B \cdot C}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính: $\dfrac{x^2 - 4}{x + 1} : \dfrac{x - 2}{x^2 - 1}$ (với $x \neq \pm 1, x \neq 2$).

Đổi phép chia thành nhân nghịch đảo, rồi phân tích tử và mẫu thành nhân tử để rút gọn:

$$\dfrac{x^2 - 4}{x + 1} \cdot \dfrac{x^2 - 1}{x - 2} = \dfrac{(x - 2)(x + 2)}{x + 1} \cdot \dfrac{(x - 1)(x + 1)}{x - 2} = (x + 2)(x - 1) = x^2 + x - 2.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính tích: $\dfrac{3x}{x + 2} \cdot \dfrac{x^2 - 4}{6x^2}$ ($x \neq 0, x \neq -2$).

<details>
<summary>Đáp án</summary>

$\dfrac{3x \cdot (x - 2)(x + 2)}{(x + 2) \cdot 6x^2} = \dfrac{x - 2}{2x}$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $\dfrac{x^2 + 4x + 4}{3x - 3} : \dfrac{x + 2}{x - 1}$ ($x \neq 1, x \neq -2$).

<details>
<summary>Đáp án</summary>

$\dfrac{(x + 2)^2}{3(x - 1)} \cdot \dfrac{x - 1}{x + 2} = \dfrac{x + 2}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức: $A = \left(\dfrac{1}{x - 1} - \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2}$ ($x \neq \pm 1$).

<details>
<summary>Đáp án</summary>

Trong ngoặc: $\dfrac{(x + 1) - (x - 1)}{(x - 1)(x + 1)} = \dfrac{2}{x^2 - 1}$.
Nhân với $\dfrac{x^2 - 1}{2}$: $A = \dfrac{2}{x^2 - 1} \cdot \dfrac{x^2 - 1}{2} = 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chia cho $\dfrac{C}{D}$ là nhân với $\dfrac{D}{C}$ (điều kiện thêm $C \neq 0$).
- Luôn **phân tích thành nhân tử** để rút gọn trước khi nhân bung các đa thức.
</div>
