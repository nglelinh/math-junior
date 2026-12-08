---
layout: post
title: "Thứ tự thực hiện phép tính và quy tắc chuyển vế"
chapter: '08'
order: 4
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Thứ tự ưu tiên phép tính với số hữu tỉ, quy tắc dấu ngoặc và quy tắc chuyển vế đổi dấu để tìm x."
---

Một biểu thức vừa có dấu ngoặc, luỹ thừa, phân số và số thập phân cần được tính theo đúng thứ tự để mọi người luôn ra cùng một đáp số. Khi tìm $x$ trong một đẳng thức, **quy tắc chuyển vế** giúp chuyển hạng tử qua dấu bằng nhanh gấp đôi mà không phải thử lại nhiều lần.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện đúng thứ tự phép tính trong $\mathbb{Q}$ (cả có ngoặc và không ngoặc);
- bỏ hoặc đặt dấu ngoặc đứng sau dấu `+` và dấu `-` chính xác;
- vận dụng **quy tắc chuyển vế** để giải các bài toán tìm $x$ dạng cơ bản và nâng cao.

</div>

## Thứ tự thực hiện phép tính và quy tắc dấu ngoặc

Thứ tự ưu tiên trên $\mathbb{Q}$ giữ nguyên như số nguyên:
- **Không có dấu ngoặc:** Luỹ thừa $\to$ Nhân và Chia (từ trái sang phải) $\to$ Cộng và Trừ (từ trái sang phải).
- **Có dấu ngoặc:** Trong ngoặc tròn `(...)` $\to$ ngoặc vuông `[...]` $\to$ ngoặc nhọn `{...}`.

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Quy tắc dấu ngoặc).**
- Khi bỏ dấu ngoặc có dấu **`+`** đằng trước, ta **giữ nguyên dấu** của các số hạng trong ngoặc.
- Khi bỏ dấu ngoặc có dấu **`-`** đằng trước, ta phải **đổi dấu tất cả** các số hạng trong ngoặc (`+` thành `-`, `-` thành `+`).
</div>

## Quy tắc chuyển vế

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Quy tắc chuyển vế).** Khi chuyển một số hạng từ vế này sang vế kia của một đẳng thức, ta phải **đổi dấu** số hạng đó:

$$x + a = b \iff x = b - a, \qquad x - a = b \iff x = b + a.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm $x$, biết: $\dfrac{2}{3} - \dfrac{5}{4}x = \dfrac{1}{6}$.

- Chuyển $\dfrac{2}{3}$ sang vế phải và đổi dấu thành $-\dfrac{2}{3}$:
  $$-\dfrac{5}{4}x = \dfrac{1}{6} - \dfrac{2}{3} = \dfrac{1}{6} - \dfrac{4}{6} = -\dfrac{3}{6} = -\dfrac{1}{2}.$$
- Chia cả hai vế cho $-\dfrac{5}{4}$:
  $$x = \left(-\dfrac{1}{2}\right) : \left(-\dfrac{5}{4}\right) = \dfrac{1}{2} \cdot \dfrac{4}{5} = \dfrac{2}{5}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính giá trị biểu thức: $A = \dfrac{3}{4} - \left[0{,}25 + \left(\dfrac{1}{2}\right)^2\right] : \dfrac{1}{3}$.

$$A = \dfrac{3}{4} - \left[\dfrac{1}{4} + \dfrac{1}{4}\right] \cdot 3 = \dfrac{3}{4} - \dfrac{1}{2} \cdot 3 = \dfrac{3}{4} - \dfrac{3}{2} = -\dfrac{3}{4}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm $x$ biết: $x + \dfrac{3}{5} = -\dfrac{2}{5}$.

<details>
<summary>Đáp án</summary>

$x = -\dfrac{2}{5} - \dfrac{3}{5} = -\dfrac{5}{5} = -1$.

</details>

**Bài tập 2 (Thông hiểu).** Bỏ dấu ngoặc rồi tính hợp lí: $\left(3{,}75 - \dfrac{5}{8}\right) - \left(1{,}75 - \dfrac{13}{8}\right)$.

<details>
<summary>Đáp án</summary>

Bỏ ngoặc: $3{,}75 - \dfrac{5}{8} - 1{,}75 + \dfrac{13}{8} = (3{,}75 - 1{,}75) + \left(\dfrac{13}{8} - \dfrac{5}{8}\right) = 2 + 1 = 3$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $x$ biết: $\left(2x - \dfrac{1}{3}\right)^2 = \dfrac{4}{9}$.

<details>
<summary>Đáp án</summary>

Vì $\dfrac{4}{9} = \left(\dfrac{2}{3}\right)^2 = \left(-\dfrac{2}{3}\right)^2$, nên có hai trường hợp:
- $2x - \dfrac{1}{3} = \dfrac{2}{3} \implies 2x = 1 \implies x = \dfrac{1}{2}$.
- $2x - \dfrac{1}{3} = -\dfrac{2}{3} \implies 2x = -\dfrac{1}{3} \implies x = -\dfrac{1}{6}$.
Vậy $x \in \left\{\dfrac{1}{2}; \; -\dfrac{1}{6}\right\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dấu `-` trước ngoặc đổi dấu **mọi** số hạng bên trong.
- Chuyển một số hạng qua dấu `=` thì **đổi dấu** (`+` thành `-`, `-` thành `+`).
</div>
