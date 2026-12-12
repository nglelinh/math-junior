---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 63 & Bài dịch số 61"
slug: "12-tieng-anh-qua-cac-bai-toan-63"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 523
month: 1
year: 2021
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/523/12-tieng-anh-qua-cac-bai-toan-63/
---

## Bài số 63

**Problem.** *Among $4$-digit numbers formed by using all four digits $1, 2, 3,$ and $4$, how many of them are divisible by $11$?*

**Solution.** We use the following rule: a number is divisible by $11$ if the sum of the digits in the even places and the sum of the digits in the odd places differ by a multiple of $11$.

Consider the numbers of the form $1\text{ \_ \_ \_}$. By the above rule, the third digit (from the left) must be $4$, and the digits $2$ and $3$ can be put in the remaining spaces in any order. Hence there are two of them: $1243$ and $1342$.

Similarly, for each of the $3$ other cases, we have two numbers which are divisible by $11$.

Therefore, we have $8$ numbers satisfying the requirements.

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *digit* | chữ số |
| *divisible by* | chia hết cho |
| *differ* | sai khác |

— **Nguyễn Phú Hoàng Lan** *(College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 61

**Bài toán.** *Ta gieo liên tiếp một con súc sắc cân đối, đồng chất cho đến khi xuất hiện mặt $3$ chấm. Kí hiệu $X$ là số lần gieo, $X$ là một biến ngẫu nhiên. Tính $P(X < 10)$.*

**Lời giải.** $X$ có thể nhận các giá trị $1, 2, 3, 4, \dots$

Ta có:
$$P(X < 10) = P(X = 1) + P(X = 2) + \dots + P(X = 9).$$

Dễ thấy:
$$P(X = 1) = p = \frac{1}{6}; \qquad P(X = 2) = q \cdot p \text{ với } q = 1 - p = \frac{5}{6}; \qquad P(X = 3) = q^2 p; \quad \dots \quad P(X = 9) = q^8 p.$$

Vì vậy:
$$P(X = 1) + P(X = 2) + \dots + P(X = 9) = p + qp + q^2 p + \dots + q^8 p = p(1 + q + q^2 + \dots + q^8) = p \cdot \frac{1 - q^9}{1 - q} = 1 - q^9.$$

Do đó $P(X < 10) = 1 - \left(\dfrac{5}{6}\right)^9.$

*Nhận xét.* Nhiều bạn đọc tại Quảng Bình, Thừa Thiên Huế, Bình Định có bài dịch tốt, gửi sớm về Tòa soạn.

— **Hồ Hải** *(Hà Nội)*
