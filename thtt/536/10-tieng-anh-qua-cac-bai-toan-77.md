---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 77 & Bài dịch số 74"
slug: "10-tieng-anh-qua-cac-bai-toan-77"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 536
month: 2
year: 2022
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/536/10-tieng-anh-qua-cac-bai-toan-77/
---

## Bài số 77

**Problem.** *On a production line making electronic devices, the probability of a randomly chosen device not meeting the standard is $0.045$. A random sample of $200$ devices is checked. Find a formula for the probability that there are more than $190$ devices which meet the standard.*

**Solution.** Let $X$ be the number of devices which meet the standard among the sample. We need to find $P(X > 190)$. We have:

$$\begin{aligned}
P(X > 190) &= P(X = 191) + P(X = 192) + \dots + P(X = 200) \\
&= C_{200}^{191} \times (0.045)^9 \times (0.955)^{191} + C_{200}^{192} \times (0.045)^8 \times (0.955)^{192} + \dots \\
&\quad + C_{200}^{199} \times (0.045) \times (0.955)^{199} + (0.955)^{200}.
\end{aligned}$$

**Remark:** In practice, it might not be convenient to calculate directly a sum with many terms like above. We have a method, called the normal approximation, to estimate such sums.

### Từ vựng
- **randomly**: một cách ngẫu nhiên
- **sample**: mẫu chọn
- **normal approximation**: xấp xỉ (bởi) phân bố chuẩn

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi).*

---

## Bài dịch số 74

**Bài toán.** *Chứng minh rằng với mọi số tự nhiên $n$, tích $P = n(n+1)(2n+1)$ chia hết cho $6$.*

**Lời giải.** Ta sẽ chứng minh rằng $P$ chia hết cho $2$ và $3$ và như thế nó chia hết cho $6$.

Trong hai số $n$ hoặc $n+1$ phải có một số chẵn. Vì vậy $P$ chia hết cho $2$.
- Nếu $n$ chia hết cho $3$ thì $P$ cũng chia hết cho $3$.
- Nếu $n = 3m + 1$, với $m$ là số tự nhiên thì $n+2$ chia hết cho $3$. Và $2n+1$ cũng chia hết cho $3$, do $2n+1 = 2(n+2) - 3$. Từ đó $P$ là bội của $3$.
- Nếu $n = 3m + 2$, với $m$ là số tự nhiên thì $n+1$ chia hết cho $3$. Do đó $P$ là bội của $3$.

Vì vậy $P$ chia hết cho $2$ và $3$. Phép chứng minh của ta đã hoàn thành.

*Nhận xét (Hồ Hải, Hà Nội):* Các bạn có bài dịch tốt, gửi bài về Tòa soạn sớm gồm Cao Thị Khánh Chi (Nghệ An), Trần Văn Quân (Hưng Yên), Nguyễn Hoàng Ngọc, Trần Thị Thanh Thư, Nguyễn Thị Khánh Linh (Thừa Thiên Huế), Nguyễn Hùng Cường (Bình Định).
