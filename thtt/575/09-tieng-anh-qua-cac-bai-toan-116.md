---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 116 – Bài dịch số 114"
slug: "tieng-anh-qua-cac-bai-toan-116"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi) – Như Hoàng (Hà Nội)"
issue: 575
month: 5
year: 2025
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/575/tieng-anh-qua-cac-bai-toan-116/
---

## Bài số 116

**Problem.** *Set up a recurrence formula to compute the $n$-digit numbers with no pairs of adjacent $1$'s which consist of the digits $1, 2,$ and $3$.*

**Solution.** Denote that number $x_n$. It is clear that $x_1 = 3$ and $x_2 = 3^2 - 1 = 8$ (why?). For $n \ge 3$, we divide the set of $n$-digit numbers with no pairs of adjacent $1$'s which consist of the digits $1, 2,$ and $3$ into two disjoint subsets: the subset $A$ consisting of numbers with the first digit is $1$ and the second one is either $2$ or $3$, and the subset $B$ consisting of numbers with the first digit is either $2$ or $3$.

We can easily show that $\lvert A \rvert = 2x_{n-2}$ and $\lvert B \rvert = 2x_{n-1}$. Therefore, we get a recurrence formula $x_n = 2x_{n-1} + 2x_{n-2}$, $n \ge 3$, with $x_2 = 8, x_1 = 3$.

*Remark:* This problem is based on a problem in the *Mathematical Olympiad Series, Vol. 4*.

### Từ vựng

- `recurrence`: truy hồi, đệ quy
- `adjacent`: kề
- `digit`: chữ số
- `subset`: tập hợp con

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 114

**Bài toán.** *Chọn ngẫu nhiên $3$ đỉnh của một hình thập giác đều. Tính xác suất để $3$ đỉnh này tạo thành một tam giác vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art09-fig01.svg' | relative_url }}" alt="Hình thập giác đều với góc trong 144 độ">
</figure>

**Lời giải.** Số tam giác vuông bằng $5 \times 8$ vì có $5$ cách chọn cạnh huyền phải là đường kính của đường tròn và với mỗi đường kính đã chọn, ta có $8$ cách chọn đỉnh góc vuông. Do đó, xác suất cần tính là:

$$\frac{5 \times 8}{C_{10}^3} = \frac{1}{3}.$$

*Lưu ý:* Bài toán dựa trên một bài trong cuộc thi Toán tỉnh Bắc Giang (2017–2018). Rất tiếc kỳ này Tòa soạn không nhận được bài dịch nào gửi về.

*Như Hoàng (Hà Nội)*
