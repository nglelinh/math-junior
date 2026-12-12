---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 51"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
pages: "43"
permalink: /thtt/510/tieng-anh-qua-cac-bai-toan-bai-so-51/
lang: vi
---

## Bài số 51

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi)*

**Problem.** The numbers of people and their finishing times in a running race were as follows:

| Time (minutes) | Frequency |
| --- | --- |
| $(0;\; 15]$ | $10$ |
| $(15;\; 17]$ | $12$ |
| $(17;\; 19]$ | $20$ |
| $(19;\; 21]$ | $5$ |
| $(21;\; 23]$ | $3$ |

Estimate the standard deviation of the finishing times.

**Solution.** We use the mid-points to represent the real finishing times: $c_1 = 7.5,\; c_2 = 16,\; c_3 = 18,\; c_4 = 20,\; c_5 = 22$.

Using the approximation formula for the mean:
$$\bar{x} \approx \frac{n_1 c_1 + \dots + n_5 c_5}{n_1 + \dots + n_5} = \frac{10 \cdot 7.5 + 12 \cdot 16 + 20 \cdot 18 + 5 \cdot 20 + 3 \cdot 22}{50} = 15.86.$$
And for the standard deviation:
$$sd \approx \sqrt{\frac{n_1(c_1 - 15.86)^2 + \dots + n_5(c_5 - 15.86)^2}{n_1 + \dots + n_5}} \approx 4.45.$$

### Từ vựng

- **Frequency**: tần số
- **Estimate**: ước lượng
- **Standard deviation**: độ lệch chuẩn
- **Mid-point**: điểm chính giữa

## Bài dịch số 48

*Hồ Hải* (Hà Nội)

**Bài toán.** Một hạt nằm ở vị trí cân bằng trên một mặt bàn nhẵn nằm ngang khi chịu tác động bởi ba lực nằm ngang như hình dưới. Tìm giá trị của $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-17-bai-dich-48.svg' | relative_url }}" alt="Sơ đồ ba lực cân bằng Bài dịch số 48">
  <figcaption>Hệ ba lực cân bằng (Bài dịch số 48).</figcaption>
</figure>

**Lời giải.** Hạt ở vị trí cân bằng nên hợp lực tác dụng lên nó bằng $0$ theo cả hai phương $Ox$ và $Oy$. Do đó:
$$F\cos\theta = 7, \qquad F\sin\theta = 4.$$
Suy ra:
$$F^2\cos^2\theta + F^2\sin^2\theta = 7^2 + 4^2 = 65 \implies F = \sqrt{65}\text{ (N)}.$$
