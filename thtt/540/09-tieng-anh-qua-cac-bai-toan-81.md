---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 81 & Bài dịch số 79"
slug: "09-tieng-anh-qua-cac-bai-toan-81"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 540
month: 6
year: 2022
magazine_pages: "41"
pages: "41"
lang: vi
permalink: /thtt/540/09-tieng-anh-qua-cac-bai-toan-81/
---

## Bài số 81

**PROBLEM.** For $t \ge 0$, the position of a particle moving along the $x$-axis is given by $x(t) = \sin t - \cos t$. What is the acceleration of the particle at the point where the velocity is first equal to $0$?

**Solution.** The velocity and the acceleration are the first and the second derivatives of the displacement $x(t) = \sin t - \cos t$.

Hence $v(t) = \cos t + \sin t$, and $a(t) = -\sin t + \cos t$.

It is clear that $v(t)$ is first equal to $0$ at $t = \frac{3\pi}{4}$.

At that point, the acceleration is:

$$a\left(\frac{3\pi}{4}\right) = -\sin\frac{3\pi}{4} + \cos\frac{3\pi}{4} = -\sqrt{2}.$$

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| `position` | vị trí |
| `particle` | hạt |
| `acceleration` | gia tốc |
| `velocity` | vận tốc |

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 79

**BÀI TOÁN.** Tìm số hạng tổng quát của dãy số sau:

$$1,\; 7,\; 17,\; 31,\; 49,\; \dots$$

**Lời giải.** Các khoảng cách giữa hai số hạng liên tiếp của dãy số trên lần lượt là:

$$6,\; 10,\; 14,\; 18,\; \dots$$

Đó là một cấp số cộng với công sai bằng $4$. Ta viết lại dãy số khoảng cách trên dưới dạng:

$$6,\; 6 + 4,\; 6 + 4 + 4,\; 6 + 4 + 4 + 4,\; \dots$$

Từ đó ta có mô hình:

$$49 = a_5 = 1 + 6(5 - 1) + 4[1 + 2 + (5 - 2)].$$

Và số hạng tổng quát của dãy số đã cho là:

$$a_n = 1 + 6(n - 1) + 4[1 + 2 + \dots + (n - 2)] = 1 + 6(n - 1) + 4\cdot\frac{(n - 2)(n - 1)}{2}$$

$$= 1 + (n - 1)[6 + 2(n - 2)] = 1 + 2(n - 1)(n + 1) = 2n^2 - 1.$$

*Nhận xét.* Bạn Trần Thị Thanh Thư (11T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) có bài dịch tốt.

*HỒ HẢI (Hà Nội)*
