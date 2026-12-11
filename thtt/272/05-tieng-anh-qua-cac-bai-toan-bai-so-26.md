---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 26"
slug: "05-tieng-anh-qua-cac-bai-toan-bai-so-26"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 272
month: "02"
year: 2000
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/272/05-tieng-anh-qua-cac-bai-toan-bai-so-26/
---

**Problem.** Prove that if $p$ is a prime number then for any positive number $n$ the difference $n^p - n$ is divisible by $p$.

**Solution.** We shall prove the problem by induction. If $n = 1$, the problem is trivial because $1 - 1 = 0$ is divisible by any number. If $n > 1$, we may assume that $(n - 1)^p - (n - 1)$ is divisible by $p$. By Newton's binomial formula we have
$$n^p = (n - 1)^p + C(p, 1)(n - 1)^{p-1} + C(p, 2)(n - 1)^{p-2} + \dots + C(p, p-1)(n - 1) + 1,$$
where $C(p, k)$ *(bản in ghi $p(p, k)$)* denotes the binomial
$$\frac{p(p - 1)\dots(p - k + 1)}{1 \cdot 2 \dots k}$$
for any integer $k = 1, 2, \dots, p - 1$. Note that $C(p, k)$ *(bản in ghi $C(k, p)$)* is divisible by the prime number $p$ because the numerator of $C(p, k)$ contains $p$ while the denominator is a product of positive numbers less than $p$. Using the inductive hypothesis we see that
$$n^p - n = (n - 1)^p - (n - 1) + C(p, 1)(n - 1)^{p-1} + C(p, 2)(n - 1)^{p-2} + \dots + C(p, p-1)(n - 1)$$
is divisible by $p$.

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| prime | nguyên tố |
| difference | hiệu |
| divisible | chia hết (tính từ) |
| trivial | tầm thường |
| binomial | nhị thức |
| formula | công thức |
| denote | kí hiệu |
| note | chú ý (động từ) |
| numerator | tử số |
| denominator | mẫu số |
| product | tích |
| induction | quy nạp |
| inductive | quy nạp (tính từ) |
| hypothesis | giả thiết |

**NGÔ VIỆT TRUNG**
