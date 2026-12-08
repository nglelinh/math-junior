---
layout: post
title: "Nhị thức Newton"
chapter: '40'
order: 3
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Công thức khai triển nhị thức Newton (a + b)^n với n = 4, 5, mối liên hệ với tam giác Pascal và tìm hệ số của x^k."
---

Ở lớp 8 ta đã nhớ $(a + b)^2 = a^2 + 2ab + b^2$ (hệ số $1, 2, 1$) và $(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$ (hệ số $1, 3, 3, 1$). Vậy khi nâng lên luỹ thừa $4$, luỹ thừa $5$ hay bất kì số mũ $n$ nào? Những hệ số đó chính là các **tổ hợp $C_n^k$** — xếp thành bảng số huyền thoại gọi là **Tam giác Pascal**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết được công thức khai triển **nhị thức Newton** $(a + b)^n$ với $n = 4, 5$;
- đọc nhanh các hệ số khai triển từ **tam giác Pascal**;
- tìm **số hạng tổng quát** và xác định hệ số của $x^k$ trong khai triển.

</div>

## Công thức nhị thức Newton

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Nhị thức Newton).** Với mọi $n \in \mathbb{N}^*$:

$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1} b + C_n^2 a^{n-2} b^2 + \ldots + C_n^k a^{n-k} b^k + \ldots + C_n^n b^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k.$$

Đặc biệt với $n = 4$ và $n = 5$:
- $(a + b)^4 = a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4$.
- $(a + b)^5 = a^5 + 5a^4 b + 10a^3 b^2 + 10a^2 b^3 + 5ab^4 + b^5$.
</div>

**Quy luật cần nhớ:**
- Khai triển $(a + b)^n$ có đúng **$n + 1$ số hạng**.
- Số mũ của $a$ giảm dần từ $n$ xuống $0$, số mũ của $b$ tăng dần từ $0$ lên $n$ (tổng hai số mũ ở mỗi số hạng luôn bằng $n$).
- Nếu là $(a - b)^n$, thay $b$ bởi $(-b)$ nên dấu sẽ **đan xen `+ , - , + , - , ...`**.

## Minh hoạ: Tam giác Pascal và khai triển $(a + b)^n$

Hãy kéo thanh trượt bậc $n$ từ $1$ đến $5$ để thấy từng hàng mới của Tam giác Pascal được cộng từ hai số ngay phía trên nó và tự động ghép thành công thức $(a+b)^n$:

{% include interactive-frame.html path="interactives/chapter40/combinatorics-tree.html" title="Minh hoạ: Tam giác Pascal và nhị thức Newton" description="Quan sát tam giác Pascal và khai triển nhị thức Newton theo bậc n." height="280px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Khai triển $(x - 2)^4$.

<details>
<summary>Đáp án</summary>

$(x - 2)^4 = x^4 - 4x^3 \cdot 2 + 6x^2 \cdot 2^2 - 4x \cdot 2^3 + 2^4 = x^4 - 8x^3 + 24x^2 - 32x + 16$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm hệ số của $x^3$ trong khai triển của $(2x + 1)^5$.

<details>
<summary>Đáp án</summary>

Số hạng tổng quát chứa $x^3$ ứng với $(2x)^3 \cdot 1^2$: hệ số tổ hợp là $C_5^2 = 10$ (hoặc $C_5^3 = 10$).
Số hạng đó là $10 \cdot (2x)^3 \cdot 1^2 = 10 \cdot 8x^3 = 80x^3$. Vậy hệ số của $x^3$ là **$80$**.

</details>

**Bài tập 3 (Vận dụng).** Tính tổng các hệ số: $S = C_5^0 + C_5^1 + C_5^2 + C_5^3 + C_5^4 + C_5^5$.

<details>
<summary>Đáp án</summary>

Thay $a = 1, b = 1$ vào khai triển $(a + b)^5$:
$S = (1 + 1)^5 = 2^5 = 32$. (Tổng quát: $\sum_{k=0}^n C_n^k = 2^n$, chính là tổng số tập con của một tập có $n$ phần tử!)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Số hạng thứ $k + 1$ trong $(a + b)^n$ là $C_n^k a^{n-k} b^k$.
- Hệ số $(a+b)^4$: $1, 4, 6, 4, 1$; hệ số $(a+b)^5$: $1, 5, 10, 10, 5, 1$.
</div>
