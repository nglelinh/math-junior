---
layout: post
title: "Cộng và trừ phân thức đại số"
chapter: '17'
order: 2
lang: vi
categories:
- chapter17
lesson_type: required
excerpt: "Cách tìm mẫu thức chung, quy đồng mẫu thức và thực hiện phép cộng, phép trừ các phân thức đại số."
---

Cộng, trừ hai phân thức có cùng nguyên tắc như cộng, trừ hai phân số: cùng mẫu thì giữ nguyên mẫu và cộng trừ tử; khác mẫu thì tìm **mẫu thức chung (MTC)** rồi quy đồng trước.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân tích các mẫu thức thành nhân tử để tìm **mẫu thức chung** gọn nhất;
- quy đồng mẫu thức và thực hiện phép cộng, trừ phân thức đại số;
- sử dụng quy tắc đổi dấu $(B - A) = -(A - B)$ để biến các mẫu đối nhau về cùng mẫu.

</div>

## Quy đồng mẫu thức nhiều phân thức

1. Phân tích các mẫu thức thành nhân tử (nếu cần, đổi dấu để thấy nhân tử chung).
2. **Mẫu thức chung (MTC)** gồm tích của: BCNN các hệ số dương $\times$ các nhân tử chung và riêng (mỗi nhân tử lấy số mũ **lớn nhất**).
3. Tìm nhân tử phụ của mỗi mẫu bằng cách lấy MTC chia cho mẫu đó, rồi nhân cả tử và mẫu với nhân tử phụ.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm MTC của hai phân thức $\dfrac{1}{x^2 - 4}$ và $\dfrac{3}{x^2 + 2x}$.

Phân tích mẫu: $x^2 - 4 = (x - 2)(x + 2)$ và $x^2 + 2x = x(x + 2)$.
Vậy $\text{MTC} = x(x - 2)(x + 2)$.
</div>

## Cộng và trừ phân thức

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Cộng, trừ phân thức).**
- **Cùng mẫu:** $\dfrac{A}{M} \pm \dfrac{B}{M} = \dfrac{A \pm B}{M}$.
- **Khác mẫu:** Quy đồng về cùng MTC rồi cộng, trừ tử và rút gọn kết quả (nếu có thể).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính: $\dfrac{x}{x - 2} + \dfrac{4}{2 - x}$ ($x \neq 2$).

Đổi dấu mẫu phân thức thứ hai: $\dfrac{4}{2 - x} = -\dfrac{4}{x - 2}$.
Suy ra: $\dfrac{x}{x - 2} - \dfrac{4}{x - 2} = \dfrac{x - 4}{x - 2}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Thực hiện phép tính: $\dfrac{3x + 1}{x + 2} + \dfrac{x + 7}{x + 2}$ ($x \neq -2$).

<details>
<summary>Đáp án</summary>

$\dfrac{(3x + 1) + (x + 7)}{x + 2} = \dfrac{4x + 8}{x + 2} = \dfrac{4(x + 2)}{x + 2} = 4$.

</details>

**Bài tập 2 (Thông hiểu).** Tính: $\dfrac{1}{x - 1} - \dfrac{1}{x + 1}$ ($x \neq \pm 1$).

<details>
<summary>Đáp án</summary>

$\text{MTC} = (x - 1)(x + 1)$.
$\dfrac{x + 1}{(x - 1)(x + 1)} - \dfrac{x - 1}{(x - 1)(x + 1)} = \dfrac{(x + 1) - (x - 1)}{x^2 - 1} = \dfrac{2}{x^2 - 1}$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức: $P = \dfrac{x^2}{x^2 - 9} + \dfrac{3}{x + 3}$ ($x \neq \pm 3$).

<details>
<summary>Đáp án</summary>

$\text{MTC} = (x - 3)(x + 3)$.
$P = \dfrac{x^2 + 3(x - 3)}{(x - 3)(x + 3)} = \dfrac{x^2 + 3x - 9}{x^2 - 9}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trước khi tìm MTC, nhớ phân tích mẫu thành nhân tử và đổi dấu $B - A = -(A - B)$ nếu hai mẫu đối nhau.
- Khi trừ hai phân thức, bọc toàn bộ tử thức bị trừ trong dấu ngoặc để tránh sai dấu!
</div>
