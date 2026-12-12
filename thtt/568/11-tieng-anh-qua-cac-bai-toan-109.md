---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 109 – Bài dịch số 107)"
slug: "tieng-anh-qua-cac-bai-toan-109"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 568
month: 10
year: 2024
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/568/tieng-anh-qua-cac-bai-toan-109/
---

## Bài số 109

**PROBLEM.** *A teacher has $12$ gifts including $4$ gifts of type I and $8$ gifts of type II. They are put in $12$ identical boxes which are then wrapped in an identical way. The teacher chooses the boxes randomly and then gives them to three students, each will receive $4$ boxes. Compute the probability that each student will receive gifts of both type I and type II.*

**Solution.** The number of ways each student will receive $4$ boxes is $C_{12}^4 \times C_8^4$.

Note three students by $A, B, C$. To satisfy the requirements, there are three cases to receive gifts of type I as follows: $(1, 1, 2)$; $(1, 2, 1)$; and $(2, 1, 1)$. The case $(1, 1, 2)$ means $A$ receives $1$ gift of type I, $B$ receives $1$ gift of type I, and $C$ receives $2$ gifts of type I.

In the case $(1, 1, 2)$, the number of choices is $\left(C_4^1 \times C_8^3\right) \times \left(C_3^1 \times C_5^3\right)$.

By symmetry, the number of ways each student will receive both types of gifts is $3 \times \left(C_4^1 \times C_8^3\right) \times \left(C_3^1 \times C_5^3\right)$.

Therefore, the required probability is
$$\frac{3 \times \left(C_4^1 \times C_8^3\right) \times \left(C_3^1 \times C_5^3\right)}{C_{12}^4 \times C_8^4}, \quad \text{which is } \frac{32}{55}.$$

*Remark:* This exercise is selected, adapted and translated from the sample HSA test paper 8-2024 (Vietnam National University Hanoi).

### Từ vựng
- **identical:** giống hệt nhau
- **randomly:** một cách ngẫu nhiên
- **probability:** xác suất

— **Nguyễn Phú Hoàng Lan** *(University of Education, VNU, Hanoi)*

## Bài dịch số 107

**BÀI TOÁN.** *Chọn ngẫu nhiên một số có bốn chữ số. Tính xác suất để chọn được số có dạng $\overline{abcd}$ với $a \le b \le c \le d$.*

**Lời giải.** Không gian mẫu có $9 \times 10 \times 10 \times 10 = 9000$ phần tử.

Ta có $1 \le a \le b \le c \le d \le 9$ tương đương với
$$1 \le a < b + 1 < c + 2 < d + 3 \le 12.$$
Do đó số cách chọn $a, b, c, d$ thỏa mãn yêu cầu bài toán bằng số cách chọn bốn số trong các số $1, 2, 3, \dots, 12$. Số cách chọn này bằng $C_{12}^4$.

Vậy xác suất cần tìm là:
$$\frac{C_{12}^4}{9000} = 0{,}055.$$

*Nhận xét.* Kỳ này bạn **Nguyễn Hùng Cường** (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) có bài dịch tốt. Xin hoan nghênh bạn.
— **Hồ Hải** *(Hà Nội)*
