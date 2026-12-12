---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 36"
slug: "04-tieng-anh-qua-cac-bai-toan-bai-so-36"
section: "Tiếng Anh qua các bài toán"
author: "GS Ngô Việt Trung"
issue: 282
month: "12"
year: 2000
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/282/04-tieng-anh-qua-cac-bai-toan-bai-so-36/
---

**Problem.** Derive a test for the divisibility of a positive number by $11$?

**Solution.** Let $N = \overline{a_n a_{n-1} \dots a_1 a_0}$ be the given number $N$. Let
$$M = a_0 - a_1 + a_2 - \dots + (-1)^n a_n$$
be the alternating sum of the digits of $N$. To test the divisibility of $N$ by $11$ we only need to check the divisibility of this sum by $11$. In fact, if we write the given number $N$ in the form
$$N = a_0 + a_1 10 + \dots + a_{n-1} 10^{n-1} + a_n 10^n,$$
then we obtain the following formula for the difference between $N$ and $M$:
$$N - M = a_1(10 + 1) + a_2(10^2 - 1) + \dots + a_n(10^n + (-1)^n).$$
Each term of this difference is divisible by $11$ because the division of $10^k = (11 - 1)^k$ by $11$ gives the remainder $-1$ for odd $k$ and $1$ for even $k$ (for instance, $10 + 1 = 11$, $10^2 - 1 = 9 \cdot 11$, ...). Thus, $N$ and $M$ are simultaneously divisible or not divisible by $11$, hence our claim.

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| derive | thiết lập, rút ra (động từ) |
| test | phép thử, sự kiểm tra |
| divisibility | tính chia hết |
| given | đã cho, cho trước (tính từ) |
| alternating | đan dấu (tính từ) |
| check | thử, kiểm tra (động từ) |
| form | dạng (danh từ) |
| following | tiếp theo, sau đây |
| formula | công thức |
| term | hạng tử |
| division | phép chia |
| odd | lẻ |
| even | chẵn |
| for instance | ví dụ như |
| thus | như vậy, vì vậy |
| simultaneously | đồng thời (trạng từ) |
| claim | điều đòi hỏi |
