---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 107 – Bài dịch số 105)"
slug: "tieng-anh-qua-cac-bai-toan-107"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 566
month: 8
year: 2024
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/566/tieng-anh-qua-cac-bai-toan-107/
---

## BÀI SỐ 107

**PROBLEM:** *Choose a $4$-digit number randomly. Compute the probability the chosen number is of the form $\overline{abcd}$ where $a \le b \le c \le d$.*

**Solution:** The sample space has $9 \times 10 \times 10 \times 10 = 9000$ elements. We have $1 \le a \le b \le c \le d \le 9$ is equivalent to
$$1 \le a < b + 1 < c + 2 < d + 3 \le 12.$$
Therefore, the number of ways to choose $a, b, c, d$ satisfying the requirements is equal to the number of ways to choose four numbers among $1, 2, \ldots, 12$ which is $C_{12}^4$.

Thus the probability is $\dfrac{C_{12}^4}{9000} = 0{,}055$.

### TỪ VỰNG
- *randomly*: một cách ngẫu nhiên
- *probability*: xác suất
- *sample space*: không gian mẫu

*— Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

## BÀI DỊCH SỐ 105

**BÀI TOÁN.** *Hàm số $f$ được xác định bởi $f = a \cdot \sin(bx + c) + d$, với $a, b, c$ và $d$ là các hằng số. Trong mặt phẳng tọa độ $Oxy$ các điểm $(2; 2)$ và $(4; 4)$ tương ứng là điểm cực tiểu và điểm cực đại trên đồ thị hàm số $f$. Giá trị của $a$ và $d$ bằng bao nhiêu?*

**Lời giải.** Hàm $f$ có dạng là hàm số sin và hiệu hai tung độ giữa điểm cực đại và điểm cực tiểu là $4 - 2 = 2$. Từ đó $a = 1$. Hàm số sin cơ bản có giá trị nhỏ nhất là $-1$ và hàm số $f$ có giá trị nhỏ nhất là $2$. Do đó $d = 3$.

*Lưu ý:* Bài tập này được sưu tầm từ một bài kiểm tra AP – Precalculus.

*Nhận xét (Hồ Hải, Hà Nội):* Bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) có bài dịch tương đối tốt. Xin hoan nghênh bạn.
