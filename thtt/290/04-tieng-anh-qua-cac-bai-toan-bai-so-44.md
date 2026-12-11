---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 44"
slug: "04-tieng-anh-qua-cac-bai-toan-bai-so-44"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 290
month: "08"
year: 2001
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/290/04-tieng-anh-qua-cac-bai-toan-bai-so-44/
---

**Problem.** A house with $n$ floors has to be painted under the following restrictions:
- each floor of the house has to be painted either white or blue;
- no two blue floors can be directly on top of one another.

*Find out:* In how many different ways can the $n$-floored house be painted?

**Solution.** Denote by $p_n$ the number of different ways of painting a house with $n$ floors, in accordance with the restrictions of the problem. Then $p_n$ is the sum of the number $w_n$ of ways of painting that involve a white ground floor and of the number $b_n$ of ways of painting that involve a blue ground floor:

$$p_n = w_n + b_n.$$

The colour of the floor above a white ground floor can be white or blue; therefore $w_n = p_{n-1}$. On the other hand, the colour of the floor above a blue ground floor must be white; hence $b_n = p_{n-2}$. Thus $p_n$ satisfies the recurrence relation

$$p_n = p_{n-1} + p_{n-2}$$

for $n \ge 3$. Direct inspection shows $p_1 = 2$ and $p_2 = 3$. This implies that the numbers $p_n$ form part of the Fibonacci sequence. By the Binet's formula we have

$$p_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^{n+2} + \left(\frac{1 - \sqrt{5}}{2}\right)^{n+2}\right].$$

*(Lưu ý toán học: công thức Binet chuẩn cho số Fibonacci $F_{n+2}$ có dấu trừ giữa hai lũy thừa, tức $p_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1+\sqrt{5}}{2}\right)^{n+2} - \left(\frac{1-\sqrt{5}}{2}\right)^{n+2}\right]$.)*

### Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| floor | tầng, gác |
| paint | sơn (động từ) |
| restriction | điều kiện, hạn chế |
| top | phía trên |
| find out | tìm, phát hiện (động từ) |
| floored | tầng, gác (tính từ) |
| accordance | sự phù hợp |
| involve | liên quan, dính líu, kéo theo (động từ) |
| ground floor | tầng một, tầng trệt |
| colour | màu |
| satisfy | thỏa mãn (động từ) |
| recurrence | hồi quy |
| relation | mối quan hệ |
| direct | trực tiếp (tính từ) |
| inspection | sự kiểm tra, sự thanh tra |
| sequence | dãy |
