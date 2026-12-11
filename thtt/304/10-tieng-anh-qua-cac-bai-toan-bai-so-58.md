---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 58"
slug: "10-tieng-anh-qua-cac-bai-toan-bai-so-58"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 304
month: "10"
year: 2002
magazine_pages: "21"
pages: "21"
lang: vi
permalink: /thtt/304/10-tieng-anh-qua-cac-bai-toan-bai-so-58/
---

**Problem.** Prove that the number of ways of choosing $k$ points, no two consecutive, from a collection of $n$ points arranged in a circle is $\dfrac{n C(n - k, k)}{n - k}$, where $C(n, m)$ denotes the binomial coefficient $\dfrac{n!}{m!(n - m)!}$.

**Solution.** Let $f(n, k)$ be the desired number. Label the points $1, 2, \dots, n$ in clockwise order. We wish to color $k$ of them red, no two consecutive.

- First we count the number of ways when $1$ is not colored red. Place $n - k$ uncolored points on a circle, label one of these $1$, and insert $k$ red points into the $n - k$ spaces between the uncolored points in $C(n - k, k)$ ways.
- On the other hand, if $1$ is to be colored red, then place $n - k + 1$ points on the circle, color one of these points red and label it $1$, and then insert in $C(n - k - 1, k - 1)$ ways $k - 1$ red points into the $n - k - 1$ allowed spaces.

Hence:
$$f(n, k) = C(n - k, k) + C(n - k - 1, k - 1) = \frac{n C(n - k, k)}{n - k}.$$

### Từ mới

- **way** = con đường, cách, biện pháp
- **choose** = chọn (động từ)
- **point** = điểm
- **consecutive** = liên tiếp
- **collection** = sự tập hợp, sự tụ họp
- **denote** = ký hiệu (động từ)
- **coefficient** = hệ số
- **desire** = yêu cầu, mong muốn (động từ)
- **label** = gán, ghi nhãn (động từ)
- **clockwise** = theo chiều kim đồng hồ (tính từ và phó từ)
- **order** = thứ tự
- **wish** = muốn, ước mong (động từ)
- **color** = tô màu (động từ)
- **count** = đếm (động từ)
- **place** = để, đặt (động từ)
- **uncolored** = không tô màu (tính từ)
- **insert** = gài vào, điền vào (động từ)
- **allow** = cho phép, chấp nhận (động từ)
