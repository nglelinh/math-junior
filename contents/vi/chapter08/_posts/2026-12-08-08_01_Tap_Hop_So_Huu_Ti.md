---
layout: post
title: "Tập hợp các số hữu tỉ"
chapter: '08'
order: 1
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Khái niệm số hữu tỉ, tập hợp Q, số đối và cách biểu diễn, so sánh số hữu tỉ trên trục số."
---

Ở lớp 6, ta đã gặp số nguyên âm $-3$, phân số $\dfrac{3}{4}$ và số thập phân $-1{,}5$. Tất cả những số viết được dưới dạng phân số $\dfrac{a}{b}$ (với $a, b \in \mathbb{Z}, b \neq 0$) hợp thành một tập hợp số chung: **tập hợp số hữu tỉ** $\mathbb{Q}$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết số hữu tỉ và viết được số nguyên, số thập phân, hỗn số dưới dạng phân số $\dfrac{a}{b}$;
- biểu diễn một số hữu tỉ trên trục số và tìm số đối của nó;
- so sánh hai số hữu tỉ bất kì bằng trục số hoặc quy đồng mẫu dương.

</div>

## Tập hợp số hữu tỉ $\mathbb{Q}$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số hữu tỉ).** **Số hữu tỉ** là số viết được dưới dạng phân số $\dfrac{a}{b}$ với $a, b \in \mathbb{Z}$ và $b \neq 0$.
Tập hợp các số hữu tỉ được kí hiệu là $\mathbb{Q}$.
</div>

Vì mọi số nguyên $n$ đều viết được thành $\dfrac{n}{1}$, nên $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$. Mỗi số hữu tỉ $x$ có một **số đối** là $-x$ nằm đối xứng với $x$ qua gốc $0$ trên trục số.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết các số sau dưới dạng phân số:

$$-5 = \dfrac{-5}{1}, \qquad 0{,}75 = \dfrac{3}{4}, \qquad -1\dfrac{2}{5} = \dfrac{-7}{5}.$$

Tất cả chúng đều thuộc $\mathbb{Q}$.
</div>

## Biểu diễn trên trục số và so sánh

Để biểu diễn số hữu tỉ $\dfrac{a}{b}$ ($b > 0$) trên trục số:
1. Chia mỗi đoạn đơn vị (từ $0$ đến $1$, hoặc $0$ đến $-1$) thành $b$ phần bằng nhau, mỗi phần ứng với $\dfrac{1}{b}$.
2. Nếu $a > 0$, lấy điểm nằm bên phải $0$ một đoạn bằng $a$ phần; nếu $a < 0$, lấy điểm nằm bên trái $0$ một đoạn bằng $\lvert a \rvert$ phần.

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Thứ tự trên trục số).** Trên trục số nằm ngang, nếu $x < y$ thì điểm $x$ nằm **bên trái** điểm $y$.
- Số hữu tỉ dương luôn lớn hơn $0$; số hữu tỉ âm luôn nhỏ hơn $0$.
- Giữa hai số hữu tỉ phân biệt bất kì luôn có vô số số hữu tỉ khác.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** So sánh $-0{,}6$ và $-\dfrac{2}{3}$.

Đổi $-0{,}6 = \dfrac{-3}{5} = \dfrac{-9}{15}$ và $-\dfrac{2}{3} = \dfrac{-10}{15}$. Vì $-10 < -9$ nên $-\dfrac{2}{3} < -0{,}6$.
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter08/rational-number-line.html" title="Minh hoạ: Trục số hữu tỉ Q" description="Thay đổi tử số a và mẫu số b để quan sát vị trí số hữu tỉ a/b trên trục số." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Điền kí hiệu $\in$ hoặc $\notin$ thích hợp: $-3 \ldots \mathbb{N}$; $\;-3 \ldots \mathbb{Z}$; $\;-0{,}25 \ldots \mathbb{Q}$; $\;\dfrac{4}{7} \ldots \mathbb{Z}$.

<details>
<summary>Đáp án</summary>

$-3 \notin \mathbb{N}$; $\;-3 \in \mathbb{Z}$; $\;-0{,}25 \in \mathbb{Q}$; $\;\dfrac{4}{7} \notin \mathbb{Z}$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số đối của các số hữu tỉ sau: $\dfrac{5}{9}$; $\;-2{,}4$; $\;\dfrac{-3}{-7}$.

<details>
<summary>Đáp án</summary>

Số đối lần lượt là: $-\dfrac{5}{9}$; $\;2{,}4$; $\;-\dfrac{3}{7}$ (vì $\dfrac{-3}{-7} = \dfrac{3}{7}$).

</details>

**Bài tập 3 (Vận dụng).** Sắp xếp các số hữu tỉ sau theo thứ tự từ nhỏ đến lớn: $0{,}4; \; -\dfrac{3}{4}; \; -0{,}8; \; \dfrac{2}{5}$.

<details>
<summary>Đáp án</summary>

Đổi ra phân số cùng mẫu $20$:
$0{,}4 = \dfrac{2}{5} = \dfrac{8}{20}$; $\;-\dfrac{3}{4} = \dfrac{-15}{20}$; $\;-0{,}8 = \dfrac{-4}{5} = \dfrac{-16}{20}$.
Thứ tự tăng dần: $-0{,}8 < -\dfrac{3}{4} < 0{,}4 = \dfrac{2}{5}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\mathbb{Q}$ là tập hợp các số viết được dưới dạng $\dfrac{a}{b}$ ($a, b \in \mathbb{Z}, b \neq 0$), và $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$.
- Để so sánh số hữu tỉ, đưa về phân số cùng mẫu dương hoặc số thập phân rồi so sánh.
</div>
