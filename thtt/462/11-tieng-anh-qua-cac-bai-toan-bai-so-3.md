---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 3"
slug: "11-tieng-anh-qua-cac-bai-toan-bai-so-3"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phụ Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 462
month: "12"
year: 2015
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/462/11-tieng-anh-qua-cac-bai-toan-bai-so-3/
---

**Problem.** *Let $n$ be a natural number which is greater than $1$. Prove that the sum of all $n^{\text{th}}$ roots of unity is equal to $0$.*

**Solution 1.** Let $z_1, \dots, z_n$ be all $n^{\text{th}}$ roots of unity, i.e. they are complex solutions of the equation $z^n - 1 = 0$. Hence we have the factorization

$$z^n - 1 = (z - z_1)\dots(z - z_n) \qquad (1).$$

Expanding the right hand side (RHS) of $(1)$, we see that the coefficient of $z^{n-1}$ in the RHS of $(1)$ is equal to $(-1)(z_1 + \dots + z_n)$. On the other hand, the coefficient of $z^{n-1}$ in the left hand side (LHS) of $(1)$ is $0$. Thus, $z_1 + z_2 + \dots + z_n = 0$. (q.e.d.)

**Solution 2.** Let $z_k = \cos\left(\dfrac{2k\pi}{n}\right) + i\sin\left(\dfrac{2k\pi}{n}\right)$, $k = 1, \dots, n$. We know that they are all $n^{\text{th}}$ roots of unity. It is also true that $z_1\cdot z_1 = z_2$, $z_1\cdot z_2 = z_3$, $\dots$, $z_1\cdot z_{n-1} = z_n$, $z_1\cdot z_n = z_1$.

Therefore, $z_1(z_1 + z_2 + \dots + z_n) = (z_1 + z_2 + \dots + z_n)$. Since $z_1 \ne 1$, we get $z_1 + z_2 + \dots + z_n = 0$. (q.e.d.)

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| unity | đơn vị |
| $n^{\text{th}}$ root of unity | căn bậc $n$ của đơn vị |
| i.e. | nghĩa là |
| complex solution | nghiệm phức |
| factorization | phân tích thành nhân tử |
| to expand | khai triển |
| right hand side | vế phải (thường được viết tắt là RHS) |
| left hand side | vế trái (thường được viết tắt là LHS) |
| on the other hand | mặt khác |
| q.e.d. | điều phải chứng minh |

*Hạn gửi bài dịch: Muộn nhất là hai tháng sau khi đăng bài.*
