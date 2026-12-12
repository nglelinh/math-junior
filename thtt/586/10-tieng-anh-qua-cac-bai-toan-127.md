---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 127 – Bài dịch số 125"
slug: "tieng-anh-qua-cac-bai-toan-127"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 586
month: 4
year: 2026
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/586/tieng-anh-qua-cac-bai-toan-127/
---

## Bài số 127

**PROBLEM.** Given an $m \times n$ grid ($m \le n$). Find the number of squares determined by two horizontal lines and two vertical lines of the grid.

**Solution:** We count the squares by their sides.
- The number of $1 \times 1$ squares is $m \times n$.
- The number of $2 \times 2$ squares is $(m - 1) \times (n - 1)$. *(Can you explain why?)*
- $\cdots$
- The number of $m \times m$ squares is $1 \times (n - m + 1)$.

The number of all the squares is

$$S = m \times n + (m - 1) \times (n - 1) + \cdots + 1 \times (n - m + 1).$$

We have

$$S = m \times [m + (n - m)] + (m - 1) \times [(m - 1) + (n - m)] + \cdots + 1 \times [1 + (n - m)].$$

Therefore

$$S = \left[m^2 + (m - 1)^2 + \cdots + 1^2\right] + \left[m + (m - 1) + \cdots + 1\right] \times (n - m).$$

But $m^2 + (m - 1)^2 + \cdots + 1^2 = \dfrac{m(m + 1)(2m + 1)}{6}$ and $m + (m - 1) + \cdots + 1 = \dfrac{m(m + 1)}{2}$. *(These sums are calculated in previous issues).*

From this, we can easily get

$$S = \frac{m(m + 1)(3n - m + 1)}{6}.$$

### Từ vựng / Kí hiệu

- *grid*: lưới ô vuông
- *horizontal line*: đường nằm ngang
- *vertical line*: đường thẳng đứng

*(Nguyen Phu Hoang Lan — University of Education, VNU, Hanoi)*

## Bài dịch số 125

**BÀI TOÁN.** *Tìm số cách sắp xếp $9$ chữ số từ $1$ đến $9$ sao cho các chữ số $1, 2$ và $3$ luôn xuất hiện theo thứ tự tăng dần từ trái sang phải (không nhất thiết phải đứng liền nhau).*

**Lời giải.** Xét hai cách sắp xếp sau:

$$2\ 1\ 5\ 6\ 9\ 8\ 7\ 4\ 3 \quad \text{và} \quad 3\ 1\ 5\ 6\ 9\ 8\ 7\ 4\ 2.$$

Để thỏa mãn yêu cầu, ta cần hoán vị lại các chữ số $1, 2$ và $3$ để được cách sắp xếp:

$$1\ 2\ 5\ 6\ 9\ 8\ 7\ 4\ 3.$$

Do đó, hai cách sắp xếp ban đầu được tính là một (tương tự cho $3!$ hoán vị của ba chữ số $1, 2, 3$). Vì vậy, số cách sắp xếp cần tìm là $\dfrac{9!}{3!}$.

*Nhận xét.* Hoan nghênh các bạn Lê Bạch Hải Đăng (TP. Graz, Cộng hòa Áo) và Nguyễn Hùng Cường (An Nhơn, Gia Lai) đã có bài dịch tốt.
*(Như Hoàng — Hà Nội)*
