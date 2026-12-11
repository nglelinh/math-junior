---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 52"
slug: "13-tieng-anh-qua-cac-bai-toan-bai-so-52"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 298
month: "04"
year: 2002
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/298/13-tieng-anh-qua-cac-bai-toan-bai-so-52/
---

**Problem.** Let $x_1 \le x_2 \le \dots \le x_n$ and $y_1 \le y_2 \le \dots \le y_n$ be two non-decreasing sequences of real numbers. A permutation of $y_1, \dots, y_n$ is an arrangement of the terms of this sequence in a particular order. For an arbitrary permutation $y_{i_1}, y_{i_2}, \dots, y_{i_n}$ of $y_1, y_2, \dots, y_n$, prove that
$$x_1 y_{i_1} + x_2 y_{i_2} + \dots + x_n y_{i_n} \le x_1 y_1 + x_2 y_2 + \dots + x_n y_n$$
and that equality holds if and only if $x_1 = x_2 = \dots = x_n$ or $y_1 = y_2 = \dots = y_n$ *(khi là bất đẳng thức cho mọi hoán vị)*.

**Solution.** Put $S = x_1 y_{i_1} + x_2 y_{i_2} + \dots + x_n y_{i_n}$.

Suppose that $y_n = y_{i_j}$. In the sum $S$ we interchange $y_{i_n}$ and $y_{i_j}$. This transforms $S$ into
$$S' = x_1 y_{i_1} + x_2 y_{i_2} + \dots + x_j y_{i_n} + \dots + x_n y_n.$$
We have
$$S' - S = x_n(y_n - y_{i_n}) + x_j(y_{i_n} - y_n) = (x_n - x_j)(y_n - y_{i_n}) \ge 0$$
because $x_n \ge x_j$ and $y_n \ge y_{i_n}$. Thus, $S' \ge S$. Next find in $S'$ the summand containing $y_{n-1}$. Suppose that $y_{n-1} = y_{i_k}$. In the sum $S'$ we interchange $y_{i_{n-1}}$ and $y_{i_k}$. This transforms $S'$ into a new sum $S''$. Similarly, it is easy to verify that $S'' \ge S'$. This process can be continued until we obtain the sum $x_1 y_1 + x_2 y_2 + \dots + x_n y_n$ which is larger than or equal to all previous sums $S, S', S'', \dots$ So we have proved that $S \le x_1 y_1 + x_2 y_2 + \dots + x_n y_n$.

It is clear that equality holds if $x_1 = x_2 = \dots = x_n$ or $y_1 = y_2 = \dots = y_n$.

## Từ mới

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| decreasing | giảm |
| real | thực (tính từ) |
| permutation | phép hoán vị |
| term | số hạng |
| particular | đặc biệt, riêng (tính từ) |
| summand | hạng tử |
| interchange | đổi chỗ, thay thế nhau (động từ) |
| transform | biến đổi (động từ) |
| similarly | một cách tương tự, cũng như vậy (phó từ) |
| verify | xác minh, xác nhận (động từ) |
| process | quá trình |
| continue | tiếp tục (động từ) |
| previous | trước (tính từ) |
