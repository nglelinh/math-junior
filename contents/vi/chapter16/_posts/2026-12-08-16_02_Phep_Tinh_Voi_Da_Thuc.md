---
layout: post
title: "Các phép tính với đa thức nhiều biến"
chapter: '16'
order: 2
lang: vi
categories:
- chapter16
lesson_type: required
excerpt: "Cộng, trừ hai đa thức nhiều biến; nhân đơn thức với đa thức, nhân hai đa thức và chia đa thức cho đơn thức."
---

Các phép toán cộng, trừ, nhân đa thức nhiều biến vẫn tuân theo quy tắc bỏ ngoặc và tính chất phân phối của phép nhân đối với phép cộng — chỉ khác là ở mỗi bước, ta cần cẩn thận với số mũ của từng biến riêng biệt ($x$ đi với $x$, $y$ đi với $y$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- cộng và trừ hai đa thức nhiều biến;
- nhân hai đa thức nhiều biến và thu gọn kết quả;
- chia hết một đơn thức (hoặc đa thức) cho một đơn thức khác.

</div>

## Cộng, trừ và nhân đa thức nhiều biến

- **Cộng, trừ:** Bỏ dấu ngoặc (đổi dấu nếu trước ngoặc là dấu `-`) rồi nhóm các hạng tử đồng dạng.
- **Nhân hai đa thức:** Nhân từng hạng tử của đa thức này với từng hạng tử của đa thức kia rồi cộng các tích lại.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thực hiện phép nhân: $(2x - y)(x + 3y)$.

$$(2x - y)(x + 3y) = 2x(x + 3y) - y(x + 3y) = 2x^2 + 6xy - xy - 3y^2 = 2x^2 + 5xy - 3y^2.$$
</div>

## Chia đa thức cho đơn thức

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Chia hết cho đơn thức).** Đơn thức $A$ chia hết cho đơn thức $B$ ($B \neq 0$) khi **mỗi biến** của $B$ đều là biến của $A$ với **số mũ không lớn hơn** số mũ của nó trong $A$.
Muốn chia đa thức $P$ cho đơn thức $B$ (trường hợp các hạng tử của $P$ đều chia hết cho $B$), ta chia **từng hạng tử** của $P$ cho $B$ rồi cộng các kết quả lại.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $(6x^3 y^2 - 9x^2 y^3 + 3xy^2) : (3xy^2) = 2x^2 - 3xy + 1$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính tổng và hiệu của $A = 2x^2 - 3xy + y^2$ và $B = x^2 + 3xy - 2y^2$.

<details>
<summary>Đáp án</summary>

$A + B = 3x^2 - y^2$; $\quad A - B = x^2 - 6xy + 3y^2$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $(12x^4 y^3 - 8x^3 y^2 + 4x^2 y) : (4x^2 y)$.

<details>
<summary>Đáp án</summary>

$3x^2 y^2 - 2xy + 1$.

</details>

**Bài tập 3 (Vận dụng).** Chứng minh giá trị của biểu thức $M = (x - 2y)(x + 3y) - x(x + y) + 6y^2$ luôn bằng $0$ với mọi $x, y$.

<details>
<summary>Đáp án</summary>

$M = (x^2 + 3xy - 2xy - 6y^2) - (x^2 + xy) + 6y^2 = x^2 + xy - 6y^2 - x^2 - xy + 6y^2 = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhân đa thức: phân phối từng hạng tử rồi thu gọn đồng dạng.
- Chia đa thức cho đơn thức: kiểm tra số mũ từng biến ở mọi hạng tử đều $\ge$ số mũ tương ứng ở đơn thức chia.
</div>
