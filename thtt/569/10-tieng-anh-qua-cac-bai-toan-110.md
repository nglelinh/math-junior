---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 110 – Bài dịch số 108)"
slug: "tieng-anh-qua-cac-bai-toan-110"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 569
month: 11
year: 2024
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/569/tieng-anh-qua-cac-bai-toan-110/
---

## Bài số 110

*— Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

**PROBLEM.** *A teacher has 12 gifts including 4 gifts of type I and 8 gifts of type II. They are put in 12 identical boxes which are then wrapped in an identical way. The teacher chooses the boxes randomly and then gives them to three students, each will receive 4 boxes. Compute the probability that each student will receive gifts of both type I and type II.*

**Solution.** The number of ways each student will receive $4$ boxes is $C_{12}^4 \times C_8^4$. Denote three students by $A, B, C$. To satisfy the requirements, there are three cases to receive gifts of type I as follows: $(1, 1, 2)$; $(1, 2, 1)$; and $(2, 1, 1)$. The case $(1, 1, 2)$ means $A$ receives $1$ gift of type I, $B$ receives $1$ gift of type I, and $C$ receives $2$ gifts of type I.

- In the case $(1, 1, 2)$, the number of choices is $(C_4^1 \times C_8^3) \times (C_3^1 \times C_5^3)$.
- In the case $(1, 2, 1)$, the number of choices is $(C_4^1 \times C_8^3) \times (C_3^2 \times C_5^2)$.
- In the case $(2, 1, 1)$, the number of choices is $(C_4^2 \times C_8^2) \times (C_2^1 \times C_6^3)$.

Therefore, the required probability is
$$\frac{(C_4^1 \times C_8^3)\times(C_3^1 \times C_5^3) + (C_4^1 \times C_8^3)\times(C_3^2 \times C_5^2) + (C_4^2 \times C_8^2)\times(C_2^1 \times C_6^3)}{C_{12}^4 \times C_8^4} = \frac{32}{55}.$$

*Remark:* This exercise is selected, adapted and translated from the sample HSA test paper 8-2024 (Vietnam National University Hanoi) and in the previous volume, we gave another solution for this exercise.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| identical | giống hệt nhau |
| randomly | một cách ngẫu nhiên |
| probability | xác suất |

## Bài dịch số 108

*— Hồ Hải (Hà Nội)*

**BÀI TOÁN.** *Cho hai biến cố $A$ và $B$ với $P(A) = 0{,}45$; $P(B) = 0{,}75$ và $P(A \cap \overline{B}) = 0{,}3$. Tính $P(A \mid B)$.*

*(Lưu ý: bản in tạp chí ghi nhầm $P(A \cap B) = 0{,}3$ ở đề bài và $P(A \setminus B)$ ở kết luận; nội dung tính toán ứng với $P(A \cap \overline{B}) = 0{,}3$ và xác suất có điều kiện $P(A \mid B)$.)*

*Lời giải.* Rõ ràng $P(A) = P(A \cap B) + P(A \cap \overline{B})$. Từ đó:
$$P(A \cap B) = P(A) - P(A \cap \overline{B}) = 0{,}45 - 0{,}3 = 0{,}15.$$
Do đó ta có:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{0{,}15}{0{,}75} = \frac{1}{5}.$$

*Lưu ý:* Bài tập này được sưu tầm, chuyển thể và dịch từ đề thi mẫu HSA (Đại học Quốc gia Hà Nội, Việt Nam).

*Nhận xét:* Kỳ này các bạn Nguyễn Hùng Cường (Bình Định) và Lê Bạch Hải Đăng (Cộng hoà Áo) có bài dịch tốt.
