---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 25 & Bài dịch số 22"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-25
section: "Tiếng Anh qua các bài toán"
author: "Hồ Hải (Hà Nội)"
issue: 484
month: "10"
year: 2017
magazine_pages: "37"
pages: [39]
lang: vi
permalink: /thtt/484/11-tieng-anh-qua-cac-bai-toan-bai-so-25/
---

## Bài số 25

**Problem.** Given a polynomial with non-negative integer coefficients $f(x) = a_0 + a_1 x + \dots + a_n x^n$. Suppose that $f(1) = 6$, $f(8) = 36945$. Compute $a_0 - a_1 + a_2 - \dots + (-1)^n a_n$.

**Solution.** Since $f(1) = 6$ and the coefficients $a_i$ are natural numbers, we have $0 \le a_i \le 6$. From this and $f(8) = a_0 + a_1 \cdot 8 + \dots + a_n \cdot 8^n = 36945$, we see that $a_0 + a_1 \cdot 8 + \dots + a_n \cdot 8^n$ is the (unique) octal representation of $36945$.

We can easily find the octal representation of $36945$:
$$36945 = 8^5 + 8^4 + 8^2 + 2 \cdot 8 + 1.$$
Therefore $f(x) = 1 + 2x + x^2 + x^4 + x^5$, and hence:
$$a_0 - a_1 + a_2 - \dots + (-1)^n a_n = 0.$$

**Từ vựng:**
- *polynomial*: đa thức
- *octal representation*: biểu diễn trong hệ cơ số 8

## Bài dịch số 22

**Bài toán.** Cho $S$ là tập hợp tất cả các số phức thỏa mãn $|z - 2 + 3i| = 2$ $(1)$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $P(z) = |z + 3 - i|$, $z \in S$ $(2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-35-tieng-anh-bai-dich-22.svg' | relative_url }}" alt="Minh họa hình học Bài dịch số 22: Đường tròn (Q, 2) và điểm A(-3; 1)">
  <figcaption>Hình minh họa Bài dịch số 22</figcaption>
</figure>

**Lời giải.** Giải bài toán bằng phương pháp hình học. Gọi $A(-3; 1)$ và $Q(2; -3)$ lần lượt biểu diễn các số phức $-3 + i$ và $2 - 3i$, còn $M(a; b)$ biểu diễn số phức $z$.
Từ $(1)$ suy ra $MQ = 2$, tức tập hợp điểm $M$ là đường tròn $(Q; 2)$. Bài toán trở thành tìm giá trị nhỏ nhất và lớn nhất của đoạn $AM$ khi $M$ chạy trên $(Q; 2)$.
Gọi $B, C$ là hai giao điểm của đường thẳng $AQ$ với $(Q; 2)$ sao cho $B$ gần $A$ hơn $C$. Dễ thấy $AM$ nhỏ nhất tại $B$ và lớn nhất tại $C$:
$$\min_{z \in S} P(z) = AB = AQ - QB = \sqrt{41} - 2, \qquad \max_{z \in S} P(z) = AC = AQ + QC = \sqrt{41} + 2.$$
*(Hoan nghênh các bạn có bài dịch tốt từ Hải Dương, Quảng Nam, Đồng Tháp, Vĩnh Long.)*
