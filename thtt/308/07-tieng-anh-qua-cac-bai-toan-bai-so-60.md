---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 60"
slug: "07-tieng-anh-qua-cac-bai-toan-bai-so-60"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 308
month: "02"
year: 2003
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/308/07-tieng-anh-qua-cac-bai-toan-bai-so-60/
---

**Problem.** Given a configuration of rooks on a chessboard, we say that the rooks are non-attacking if no pair of rooks lies on a row. Assume that the chessboard has $n \times n$ squares. Prove that the number $S$ of ways of placing $n$ non-attacking rooks on the chessboard such that none of these rooks lie on a fixed diagonal of the chessboard is given by the formula:
$$S = n!\left[1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + \frac{(-1)^n}{n!}\right].$$

**Solution.** We first observe that there are $n!$ ways of placing $n$ non-attacking rooks on the chessboard. Let $L$ be the fixed diagonal. To compute $S$ we have to deduct from $n!$ the number of ways of placing $n$ non-attacking rooks with at least a rook on $L$. Given a rook on $L$, there are $(n - 1)!$ ways to add $n - 1$ rooks to obtain $n$ non-attacking rooks. Since there are $n$ ways to put a rook on the fixed diagonal, we have to deduct $(n - 1)!n = \dfrac{n!}{1!}$ from $n!$. But we have counted every configuration of $n$ non-attacking rooks with two rooks on $L$ twice. Hence we have to add to the result the number of ways of placing $n$ non-attacking rooks with at least two rooks on $L$. Given two rooks on $L$, there are $(n - 2)!$ ways to add $n - 2$ rooks to obtain $n$ non-attacking rooks. Since there are $\dfrac{n(n - 1)}{2!}$ ways of placing two rooks on $L$, we add $\dfrac{(n - 2)!n(n - 1)}{2} = \dfrac{n!}{2!}$ to the difference $n! - \dfrac{n!}{1!}$. Now we have to deduct the number of ways of placing $n$ non-attacking rooks with three rooks on $L$ and so on. At the end we will arrive at the formula:
$$S = n! - \frac{n!}{1!} + \frac{n!}{2!} - \frac{n!}{3!} + \dots + \frac{(-1)^n n!}{n!} = n!\left[1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + \frac{(-1)^n}{n!}\right].$$

### Từ mới

- **configuration** = cách bố trí, cấu hình
- **rook** = quân xe
- **chessboard** = bàn cờ
- **attack** = tấn công (động từ)
- **pair** = đôi, cặp
- **row** = hàng, dãy
- **formula** = công thức
- **observe** = quan sát, nhận xét (động từ)
- **compute** = tính toán, ước tính (động từ)
- **deduct** = trừ đi, khấu trừ (động từ)
- **at least** = ít nhất (phó từ)
- **twice** = hai lần (phó từ)
- **add** = thêm vào, cộng (động từ)
- **result** = kết quả, đáp số
- **difference** = hiệu
