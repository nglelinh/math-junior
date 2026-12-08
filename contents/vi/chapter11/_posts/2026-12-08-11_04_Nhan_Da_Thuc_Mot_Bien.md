---
layout: post
title: "Nhân đa thức một biến"
chapter: '11'
order: 4
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Quy tắc nhân đơn thức với đa thức, nhân hai đa thức một biến và trực quan hoá bằng mô hình diện tích hình chữ nhật."
---

Tại sao $(2x + 3)(x + 2)$ lại cho kết quả $2x^2 + 7x + 6$ chứ không phải $2x^2 + 6$? Hãy tưởng tượng một mảnh vườn hình chữ nhật có chiều dài $2x + 3$ và chiều rộng $x + 2$: khi chia mảnh vườn thành bốn ô nhỏ, ta thấy ngay hai ô chéo màu xanh tạo nên $7x$ ở giữa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhân đơn thức với đơn thức và đơn thức với đa thức;
- nhân hai đa thức một biến bằng quy tắc phân phối (mỗi hạng tử nhân với từng hạng tử);
- hiểu ý nghĩa hình học của phép nhân đa thức qua mô hình diện tích hình chữ nhật.

</div>

## Nhân đơn thức và đa thức

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân đơn thức với đa thức).** Muốn nhân một đơn thức với một đa thức, ta nhân đơn thức với **từng hạng tử** của đa thức rồi cộng các tích lại:

$$A \cdot (B + C) = A \cdot B + A \cdot C, \qquad \text{trong đó } (ax^m)(bx^n) = (ab)x^{m+n}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Nhân hai đa thức).** Muốn nhân một đa thức với một đa thức, ta nhân **mỗi hạng tử** của đa thức này với **từng hạng tử** của đa thức kia rồi cộng các tích lại (và thu gọn các hạng tử cùng bậc):

$$(A + B)(C + D) = AC + AD + BC + BD.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thực hiện phép nhân:

1. $3x^2(2x^2 - 5x + 1) = 6x^4 - 15x^3 + 3x^2$.
2. $(2x - 3)(x^2 + 4x - 1) = 2x(x^2 + 4x - 1) - 3(x^2 + 4x - 1)$
   $= 2x^3 + 8x^2 - 2x - 3x^2 - 12x + 3 = 2x^3 + 5x^2 - 14x + 3$.
</div>

## Minh hoạ: Mô hình diện tích hình chữ nhật

Hãy thay đổi các hệ số $a, b, c, d$ để quan sát $4$ mảnh hình chữ nhật ghép lại thành tích $(ax + b)(cx + d)$:

{% include interactive-frame.html path="interactives/chapter11/algebra-tiles.html" title="Minh hoạ: Nhân đa thức bằng mô hình diện tích" description="Thay đổi các hệ số để thấy 4 vùng diện tích cộng lại thành đa thức tích." height="340px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $-2x(x^2 - 3x + 5)$.

<details>
<summary>Đáp án</summary>

$-2x \cdot x^2 + (-2x) \cdot (-3x) + (-2x) \cdot 5 = -2x^3 + 6x^2 - 10x$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $(x + 3)(x - 2) - x(x + 1)$.

<details>
<summary>Đáp án</summary>

$(x^2 - 2x + 3x - 6) - (x^2 + x) = (x^2 + x - 6) - x^2 - x = -6$. (Giá trị không phụ thuộc vào $x$!)

</details>

**Bài tập 3 (Vận dụng).** Tìm $x$ biết: $(2x - 1)(x + 3) - 2x^2 = 7$.

<details>
<summary>Đáp án</summary>

Khai triển vế trái: $(2x^2 + 6x - x - 3) - 2x^2 = 5x - 3$.
Ta có $5x - 3 = 7 \implies 5x = 10 \implies x = 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhân hai đơn thức: nhân hệ số với hệ số, **cộng** số mũ của biến $x$.
- Nhân hai đa thức có $m$ hạng tử và $n$ hạng tử sẽ cho $m \cdot n$ tích thành phần trước khi thu gọn.
</div>
