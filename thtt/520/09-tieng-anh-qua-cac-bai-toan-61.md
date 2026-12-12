---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 61 & Bài dịch số 58"
slug: "09-tieng-anh-qua-cac-bai-toan-61"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 520
month: 10
year: 2020
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/520/09-tieng-anh-qua-cac-bai-toan-61/
---

## Bài số 61

**Problem.** We toss a fair die repeatedly until we get number $3$. The number of throws taken is denoted by $X$ which is a random variable. Compute $P(X < 10)$.

**Solution.** $X$ can receive the values $1, 2, 3, 4, \dots$

We have:
$$P(X < 10) = P(X = 1) + P(X = 2) + \dots + P(X = 9).$$
And it is easy to see that:
- $P(X = 1) = p = 1/6$;
- $P(X = 2) = q \cdot p$, with $q = 1 - p = 5/6$;
- $P(X = 3) = q^2 p$;
- $\dots$
- $P(X = 9) = q^8 p$.

Hence:
$$P(X = 1) + P(X = 2) + \dots + P(X = 9) = p + qp + q^2p + \dots + q^8p = p(1 + q + q^2 + \dots + q^8) = p \cdot \frac{1-q^9}{1-q} = 1 - q^9.$$
Therefore $P(X < 10) = 1 - \left(\dfrac{5}{6}\right)^9$.

### Từ vựng

- **die**: súc sắc
- **random variable**: biến ngẫu nhiên

— *Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

---

## Bài dịch số 58

**Bài toán.** Một chất điểm $P$ chuyển động trên một đường thẳng, xuất phát từ một điểm $O$. Tại thời điểm $t\text{ (s)}$ sau khi rời khỏi điểm $O$, vận tốc $v$ của $P$, đơn vị $\text{m}\cdot\text{s}^{-1}$ được cho bởi công thức $v = 2t^2 - 5t + 2$. Tìm tổng khoảng cách mà chất điểm $P$ di chuyển trong $2\text{ (s)}$ đầu tiên.

**Lời giải.** Ta có $v = 2t^2 - 5t + 2 = (2t - 1)(t - 2)$, điều này có nghĩa là chất điểm đổi hướng tại thời điểm $t = 0{,}5\text{ (s)}$ và $t = 2\text{ (s)}$. Từ đó tổng khoảng cách mà chất điểm $P$ đi được trong $2\text{ (s)}$ đầu tiên là:
$$\left|\int_0^{0{,}5} (2t^2 - 5t + 2)\,dt\right| + \left|\int_{0{,}5}^2 (2t^2 - 5t + 2)\,dt\right| = \frac{11}{24} + \frac{9}{8} \approx 1{,}58\text{ (m)}.$$

*Nhận xét.* Tuyên dương các bạn có bài dịch tốt, gửi sớm về Tòa soạn từ Phú Thọ, Hà Nam, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế và Bình Định. — *Hồ Hải (Hà Nội)*
