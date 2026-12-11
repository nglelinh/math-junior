---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 110 & Bài dịch số 108"
slug: "10-tieng-anh-qua-cac-bai-toan-110"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 569
month: 11
year: 2024
magazine_pages: "39"
lang: vi
permalink: /thtt/569/10-tieng-anh-qua-cac-bai-toan-110/
---

### Bài số 110

**PROBLEM.** *A teacher has $12$ gifts including $4$ gifts of type I and $8$ gifts of type II. They are put in $12$ identical boxes which are then wrapped in an identical way. The teacher chooses the boxes randomly and then gives them to three students, each will receive $4$ boxes. Compute the probability that each student will receive gifts of both type I and type II.*

**Solution.** The number of ways each student will receive $4$ boxes is $C_{12}^4 \times C_8^4$. Denote three students by $A, B, C$. To satisfy the requirements, there are three cases to receive gifts of type I: $(1, 1, 2)$; $(1, 2, 1)$; and $(2, 1, 1)$, where $(1, 1, 2)$ means $A$ receives $1$ gift of type I, $B$ receives $1$ gift of type I, and $C$ receives $2$ gifts of type I.

- Case $(1, 1, 2)$: $\left(C_4^1 \times C_8^3\right) \times \left(C_3^1 \times C_5^3\right)$.
- Case $(1, 2, 1)$: $\left(C_4^1 \times C_8^3\right) \times \left(C_3^2 \times C_5^2\right)$.
- Case $(2, 1, 1)$: $\left(C_4^2 \times C_8^2\right) \times \left(C_2^1 \times C_6^3\right)$.

Therefore, the required probability is:
$$\frac{\left(C_4^1 \times C_8^3\right)\!\left(C_3^1 \times C_5^3\right) + \left(C_4^1 \times C_8^3\right)\!\left(C_3^2 \times C_5^2\right) + \left(C_4^2 \times C_8^2\right)\!\left(C_2^1 \times C_6^3\right)}{C_{12}^4 \times C_8^4} = \frac{32}{55}.$$

*Remark:* Selected and adapted from the sample HSA test paper 8-2024 (Vietnam National University, Hanoi); an alternative solution was given in the previous issue.

#### Từ vựng
- **identical**: giống hệt nhau
- **randomly**: một cách ngẫu nhiên
- **probability**: xác suất

*— Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

---

### Bài dịch số 108

**BÀI TOÁN.** *Cho hai biến cố $A$ và $B$ với $P(A) = 0{,}45$; $P(B) = 0{,}75$ và $P(A \cap \overline{B}) = 0{,}3$. Tính $P(A \mid B)$.* *(Lưu ý: bản in trên tạp chí ghi $P(A \cap B) = 0{,}3$ ở dòng đề và $P(A \setminus B)$ ở dòng tính, nhưng lời giải tính đúng theo $P(A \cap \overline{B}) = 0{,}3$ và xác suất có điều kiện $P(A \mid B)$).*

**Lời giải.** Ta có $P(A) = P(A \cap B) + P(A \cap \overline{B})$, suy ra:
$$P(A \cap B) = P(A) - P(A \cap \overline{B}) = 0{,}45 - 0{,}3 = 0{,}15.$$
Do đó:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{0{,}15}{0{,}75} = \frac{1}{5}.$$

*Lưu ý:* Bài tập sưu tầm và chuyển thể từ đề thi mẫu HSA (ĐHQG Hà Nội).

*Nhận xét (Hồ Hải, Hà Nội):* Kỳ này hai bạn ở Bình Định và Cộng hòa Áo gửi bản dịch tốt.
