---
layout: thtt_article
title: "Tiếng Anh qua các bài toán và lời giải"
slug: "06-tieng-anh-qua-cac-bai-toan-va-loi-giai"
section: "Tiếng Anh qua các bài toán và lời giải"
author: "Ngô Việt Trung"
issue: 260
month: "02"
year: 1999
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/260/06-tieng-anh-qua-cac-bai-toan-va-loi-giai/
---

**Problem.** Let $a_1, a_2, \dots, a_n$ be a sequence of numbers such that
$$\begin{aligned}
a_1 &= 0, \\
|a_2| &= |a_1 + 1|, \\
&\cdots \\
|a_n| &= |a_{n-1} + 1|.
\end{aligned}$$
Prove that the arithmetical mean $(a_1 + a_2 + \dots + a_n)/n$ of these numbers is not less than $-1/2$.

**Solution.** Add to the given sequence one more number $a_{n+1}$ such that $a_{n+1} = |a_n + 1|$. Then square all numbers $a_1, a_2, \dots, a_{n+1}$:
$$\begin{aligned}
a_1^2 &= 0, \\
a_2^2 &= a_1^2 + 2a_1 + 1, \\
&\cdots \\
a_{n+1}^2 &= a_n^2 + 2a_n + 1.
\end{aligned}$$
Adding together all these relations we obtain
$$a_1^2 + a_2^2 + \dots + a_{n+1}^2 = a_1^2 + a_2^2 + \dots + a_n^2 + 2(a_1 + a_2 + \dots + a_n) + n.$$
This implies
$$2(a_1 + a_2 + \dots + a_n) = a_{n+1}^2 - n \ge -n.$$
Hence $(a_1 + a_2 + \dots + a_n)/n \ge -1/2$.

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *sequence* | dãy |
| *arithmetical* | số học (tính từ) |
| *mean* | số trung bình |
| *arithmetical mean* | trung bình cộng |
| *not less* | không ít hơn |
| *add* | cộng, thêm vào (động từ) |
| *given* | cho trước (tính từ) |
| *one more (number)* | một (số) nữa |
| *square* | bình phương (động từ) |
| *together* | cùng nhau |
