---
layout: post
title: "Phân tích đa thức thành nhân tử"
chapter: '16'
order: 5
lang: vi
categories:
- chapter16
lesson_type: required
excerpt: "Ba phương pháp cơ bản phân tích đa thức thành nhân tử: đặt nhân tử chung, dùng hằng đẳng thức và nhóm hạng tử."
---

Nếu phép nhân đa thức là "mở gói" một tích thành tổng, thì **phân tích đa thức thành nhân tử** là quá trình đi ngược lại: biến một tổng cồng kềnh thành tích của các đa thức đơn giản hơn. Đây là chìa khoá để rút gọn phân thức và giải phương trình bậc cao.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- sử dụng thành thạo $3$ phương pháp cơ bản: **đặt nhân tử chung**, **dùng hằng đẳng thức**, **nhóm hạng tử**;
- phối hợp nhiều phương pháp cho tới khi các nhân tử không phân tích được nữa;
- ứng dụng phân tích thành nhân tử để giải phương trình tích cơ bản.

</div>

## Ba phương pháp phân tích đa thức thành nhân tử

1. **Đặt nhân tử chung** (luôn ưu tiên kiểm tra đầu tiên!): tìm ước chung lớn nhất của các hệ số và luỹ thừa nhỏ nhất của các biến chung, áp dụng $AB + AC = A(B + C)$.
2. **Dùng hằng đẳng thức:** nhận diện dạng $A^2 - B^2$, $A^2 \pm 2AB + B^2$, $A^3 \pm B^3$,...
3. **Nhóm hạng tử:** khi chưa thấy nhân tử chung toàn phần hay hằng đẳng thức ngay, ta nhóm từng cặp $2$ hạng tử (hoặc $3 + 1$ để tạo hằng đẳng thức) rồi đặt nhân tử chung.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Phân tích các đa thức sau thành nhân tử:

1. $6x^3 - 24x = 6x(x^2 - 4) = 6x(x - 2)(x + 2)$. *(Đặt nhân tử chung rồi dùng hiệu hai bình phương.)*
2. $x^2 - y^2 + 4x + 4 = (x^2 + 4x + 4) - y^2 = (x + 2)^2 - y^2 = (x + 2 - y)(x + 2 + y)$. *(Nhóm $3 + 1$.)*
3. $x^2 + 5x + 6 = x^2 + 2x + 3x + 6 = x(x + 2) + 3(x + 2) = (x + 2)(x + 3)$. *(Tách hạng tử giữa.)*
</div>

## Minh hoạ: Ghép miếng tìm nhân tử

Hãy chọn một đa thức bậc hai để thấy cách các miếng diện tích $x^2$, $x$ và $1$ xếp vừa khít thành một hình chữ nhật — hai cạnh của hình chữ nhật chính là hai nhân tử:

{% include interactive-frame.html path="interactives/chapter16/factor-tiles.html" title="Minh hoạ: Phân tích đa thức thành nhân tử" description="Quan sát cách ghép các miếng đa thức thành hình chữ nhật để tìm hai nhân tử." height="300px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Phân tích thành nhân tử: $5x^2 y - 10xy^2$.

<details>
<summary>Đáp án</summary>

$5xy(x - 2y)$.

</details>

**Bài tập 2 (Thông hiểu).** Phân tích thành nhân tử: $x^2 - 2xy + y^2 - 9$.

<details>
<summary>Đáp án</summary>

$(x^2 - 2xy + y^2) - 3^2 = (x - y)^2 - 3^2 = (x - y - 3)(x - y + 3)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $x$ biết: $x^3 - 4x = 0$.

<details>
<summary>Đáp án</summary>

Phân tích vế trái: $x(x^2 - 4) = x(x - 2)(x + 2) = 0$.
Suy ra $x = 0$, hoặc $x = 2$, hoặc $x = -2$. Vậy $x \in \{0; 2; -2\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Thứ tự ưu tiên: **1. Đặt nhân tử chung** $\to$ **2. Hằng đẳng thức** $\to$ **3. Nhóm hoặc tách hạng tử**.
- Kiểm tra lại cuối bài xem còn nhân tử nào phân tích tiếp được không (như $x^2 - 4$ vẫn tách tiếp được thành $(x-2)(x+2)$).
</div>
