---
layout: post
title: "Đa giác đều và phép quay"
chapter: '30'
order: 4
lang: vi
categories:
- chapter30
lesson_type: required
excerpt: "Khái niệm đa giác đều n cạnh, công thức góc của đa giác đều và phép quay tâm O giữ nguyên đa giác đều."
---

Tam giác đều ($3$ cạnh), hình vuông ($4$ cạnh), ngũ giác đều ($5$ cạnh), lục giác đều ($6$ cạnh)... đều có một tính chất chung tuyệt đẹp: đặt một chiếc ghim ở tâm và xoay hình đi một góc $\dfrac{360^\circ}{n}$, hình lại khớp khít vào chính vị trí ban đầu của nó.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **đa giác đều $n$ cạnh** và cách tính số đo mỗi góc ở đỉnh;
- hiểu định nghĩa **phép quay** tâm $O$ góc quay $\alpha$ (theo chiều kim đồng hồ hoặc ngược chiều kim đồng hồ);
- xác định các góc quay **giữ nguyên** một đa giác đều $n$ cạnh.

</div>

## Đa giác đều và phép quay

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đa giác đều).** **Đa giác đều** $n$ cạnh ($n \ge 3$) là đa giác lồi có **tất cả các cạnh bằng nhau** và **tất cả các góc bằng nhau**.
- Số đo mỗi góc ở đỉnh của đa giác đều $n$ cạnh là: $\dfrac{(n - 2) \cdot 180^\circ}{n}$.
- Mọi đa giác đều đều có một đường tròn ngoại tiếp và một đường tròn nội tiếp đồng tâm $O$ (gọi là **tâm** của đa giác đều).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Phép quay giữ nguyên đa giác đều).** Phép quay tâm $O$ (thuận hoặc ngược chiều kim đồng hồ) biến đa giác đều $n$ cạnh thành **chính nó** khi và chỉ khi góc quay là bội của $\dfrac{360^\circ}{n}$:

$$\alpha = k \cdot \dfrac{360^\circ}{n} \quad (k \in \{1, 2, \ldots, n\}).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với **ngũ giác đều** ($n = 5$):
- Mỗi góc ở đỉnh bằng $\dfrac{(5 - 2) \cdot 180^\circ}{5} = 108^\circ$.
- Các phép quay giữ nguyên ngũ giác đều quanh tâm $O$ có góc quay là $72^\circ, 144^\circ, 216^\circ, 288^\circ, 360^\circ$.
</div>

## Minh hoạ: Phép quay giữ nguyên đa giác đều

Hãy chọn số cạnh $n$ và bấm **Quay thêm 1 bước** để thấy đa giác đều xoay đúng góc $\dfrac{360^\circ}{n}$ và khớp khít lại vị trí cũ:

{% include interactive-frame.html path="interactives/chapter30/regular-polygon-rotate.html" title="Minh hoạ: Phép quay đa giác đều" description="Thay đổi số cạnh n và thực hiện phép quay góc 360°/n giữ nguyên đa giác đều." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính số đo mỗi góc ở đỉnh của một bát giác đều ($8$ cạnh).

<details>
<summary>Đáp án</summary>

$\dfrac{(8 - 2) \cdot 180^\circ}{8} = \dfrac{6 \cdot 180^\circ}{8} = 135^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Một đa giác đều có góc quay nhỏ nhất giữ nguyên đa giác là $40^\circ$. Hỏi đa giác đều đó có bao nhiêu cạnh?

<details>
<summary>Đáp án</summary>

Số cạnh là $n = \dfrac{360^\circ}{40^\circ} = 9$ cạnh (cửu giác đều).

</details>

**Bài tập 3 (Vận dụng).** Cho hình vuông $ABCD$ tâm $O$. Phép quay ngược chiều kim đồng hồ tâm $O$ góc $90^\circ$ biến đỉnh $A$ thành đỉnh $B$. Hỏi phép quay tâm $O$ góc $270^\circ$ ngược chiều kim đồng hồ biến đỉnh $A$ thành đỉnh nào?

<details>
<summary>Đáp án</summary>

Quay $90^\circ$: $A \to B$; quay $180^\circ$: $A \to C$; quay $270^\circ$: $A \to D$. Vậy đỉnh $A$ biến thành đỉnh **$D$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đa giác đều $n$ cạnh: tổng góc $(n - 2) \cdot 180^\circ$, mỗi góc bằng $\dfrac{(n-2)\cdot 180^\circ}{n}$.
- Góc quay nhỏ nhất giữ nguyên đa giác đều $n$ cạnh là $\dfrac{360^\circ}{n}$.
</div>
