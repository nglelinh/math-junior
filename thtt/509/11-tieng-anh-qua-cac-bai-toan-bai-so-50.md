---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 50 & Bài dịch số 47"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-50
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 509
month: "11"
year: 2019
magazine_pages: "42"
pages: [44]
lang: vi
permalink: /thtt/509/11-tieng-anh-qua-cac-bai-toan-bai-so-50/
---

## BÀI SỐ 50

**Problem.** *Given $M(1; 2)$ on the coordinates plane. Find the coordinates of two points $P$ and $Q$ on the $(O, OM)$ ($O$ is the origin) such that $PQM$ is an equilateral triangle.*

**Solution.** We will use the following facts of complex numbers operations to solve this exercise. For two complex numbers $z$ and $w$ we have:

$$|zw| = |z| \cdot |w|,\qquad \arg(zw) = \arg(z) + \arg(w),\qquad \arg(z/w) = \arg(z) - \arg(w)\; (w \ne 0).$$

Let $z$ be the complex number which corresponding to $M$: $z = 1 + 2i$. To use the above facts, we need to find a complex number $w$ with modulus 1 and argument $\dfrac{2\pi}{3}$ and then the points corresponding to $zw$ and $\dfrac{z}{w}$ will satisfy the requirement. It is not difficult to compute $w = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i$.

Then

$$zw = (1 + 2i)\left(-\frac{1}{2} + \frac{\sqrt{3}}{2}i\right) = -\frac{1}{2} - \sqrt{3} + \left(-1 + \frac{\sqrt{3}}{2}\right)i$$

and

$$\frac{z}{w} = (1 + 2i)\left(-\frac{1}{2} - \frac{\sqrt{3}}{2}i\right) = -\frac{1}{2} + \sqrt{3} + \left(-1 - \frac{\sqrt{3}}{2}\right)i.$$

Therefore

$$P\left(-\frac{1}{2} - \sqrt{3},\; -1 + \frac{\sqrt{3}}{2}\right) \quad \text{and} \quad Q\left(-\frac{1}{2} + \sqrt{3},\; -1 - \frac{\sqrt{3}}{2}\right).$$

**Từ vựng:**
- *equilateral triangle*: tam giác đều
- *complex numbers*: số phức
- *modulus*: môđun
- *argument*: ácgumen

*Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi)*

## BÀI DỊCH SỐ 47

**Bài toán.** *Khi biểu diễn và sắp xếp dữ liệu ta thường sử dụng mô hình thân và lá. Ví dụ bảng dưới đây chỉ ra dãy dữ liệu $88; 89; 93; 94; 94; \dots; 155; 155; 156$. Tìm khoảng thay đổi và trung vị của dãy dữ liệu.*

| Thân | Lá |
| :---: | :--- |
| 8 | 8 9 |
| 9 | 3 4 4 5 6 6 7 |
| 10 | 3 3 4 6 7 8 |
| 11 | 1 2 2 3 3 7 7 8 9 |
| 12 | 0 0 4 5 5 5 7 7 |
| 13 | 2 4 5 6 8 9 9 |
| 14 | 2 3 8 |
| 15 | 5 5 6 |

**Lời giải.** Khoảng thay đổi của dãy dữ liệu là hiệu số giữa giá trị lớn nhất và giá trị nhỏ nhất. Vì vậy trong trường hợp này khoảng thay đổi là $156 - 88 = 68$. Số các mục trong bảng này là 45 (ta có thể đếm theo từng hàng, chẳng hạn hàng thứ nhất có 2 mục, hàng thứ hai có 7 mục, ...). Do đó trung vị của dãy dữ liệu chính là mục thứ 23 và nó là 118.

*Nhận xét.* Kỳ này Tòa soạn Tạp chí TH&TT chỉ nhận được một bài dịch tốt của bạn Phạm Ngô Triệu Hoàng, 10 Toán 2, THPT chuyên Quốc học Huế, TP. Huế, Thừa Thiên Huế. (*Hồ Hải, Hà Nội*)
