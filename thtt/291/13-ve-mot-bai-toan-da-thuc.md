---
layout: thtt_article
title: "Về một bài toán đa thức"
slug: "13-ve-mot-bai-toan-da-thuc"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Trọng Tuấn (GV THPT chuyên Hùng Vương, Gia Lai)"
issue: 291
month: "09"
year: 2001
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/291/13-ve-mot-bai-toan-da-thuc/
---

Trong kì thi chọn học sinh giỏi quốc gia năm học 1999–2000 có bài toán đa thức (bài số 3, bảng B) sau đây:

**Bài toán.** *Cho $P(x) = x^3 - 9x^2 + 24x - 97$. Chứng minh rằng với mỗi số tự nhiên $n$, tồn tại số nguyên $a_n$ sao cho $P(a_n)$ chia hết cho $3^n$.*

Đây là một bài toán xét giá trị đa thức có pha trộn số học và tương đối lạ nên nhiều học sinh không tìm được quy luật tính giá trị của đa thức trên. Bài viết sau đây nhằm xét vấn đề tổng quát hơn: *Tìm lớp các đa thức bậc ba có hệ số nguyên thỏa mãn điều kiện bài toán.*

Xét tập hợp:
$$\mathcal{T} = \{P(x) = ax^3 + bx^2 + cx + d \mid a, b, c, d \in \mathbb{Z},\; a \ne 0 \text{ và } a \equiv 0 \pmod{3},\; b \equiv 0 \pmod{3},\; c \not\equiv 0 \pmod{3}\}.$$

**Mệnh đề 1.** *Cho đa thức $P(x) \in \mathcal{T}$ thì tồn tại số $r \in \{0, 1, 2\}$ để $P(3x + r) = 3 \cdot Q(x)$ với $Q(x) \in \mathcal{T}$.*

*Chứng minh.* Giả sử $P(x) \in \mathcal{T}$, $P(x) = ax^3 + bx^2 + cx + d$ với $a = 3a_1$, $b = 3b_1$, $cr + d = 3d_1$ trong đó $a_1, b_1, d_1 \in \mathbb{Z}$ (vì $c$ không chia hết cho $3$ nên luôn tồn tại duy nhất $r \in \{0, 1, 2\}$ để $cr + d \equiv 0 \pmod{3}$).

Trong $P(x)$ thay $x$ bởi $3x + r$ ta được:
$$\begin{aligned}
P(3x + r) &= a(3x + r)^3 + b(3x + r)^2 + c(3x + r) + d \\
&= 27ax^3 + 27arx^2 + 9ar^2 x + ar^3 + 9bx^2 + 6brx + br^2 + 3cx + cr + d \\
&= 27ax^3 + (27ar + 9b)x^2 + (9ar^2 + 6br + 3c)x + ar^3 + br^2 + cr + d \\
&= 3\left[9ax^3 + (9ar + 3b)x^2 + (3ar^2 + 2br + c)x + a_1 r^3 + b_1 r^2 + d_1\right] = 3Q(x).
\end{aligned}$$

Ta thấy $Q(x) \in \mathcal{T}$ vì $9a$, $9ar + 3b$ là các số nguyên chia hết cho $3$; $3ar^2 + 2br + c$ không chia hết cho $3$ do $b$ chia hết cho $3$ và $c$ không chia hết cho $3$.

**Mệnh đề 2.** *Cho đa thức $P(x) \in \mathcal{T}$, với mỗi số tự nhiên $n$ luôn tồn tại số nguyên $a_n$ sao cho $P(a_n)$ chia hết cho $3^n$.*

*Chứng minh.* Áp dụng Mệnh đề 1, với mỗi $P(x) \in \mathcal{T}$ luôn có $r_1 \in \{0, 1, 2\}$ sao cho $P(3x + r_1) = 3P_1(x)$ với $P_1(x) \in \mathcal{T}$. Với $P_1(x) \in \mathcal{T}$ có $r_2 \in \{0, 1, 2\}$ sao cho $P_1(3x + r_2) = 3P_2(x)$ với $P_2(x) \in \mathcal{T}$. Do đó $P(9x + 3r_2 + r_1) = 9P_2(x)$.

Cứ tiếp tục như vậy ta sẽ được dãy $r_1, r_2, \dots, r_n \in \{0, 1, 2\}$ sao cho
$$P(3^n x + 3^{n-1} r_n + \dots + 3r_2 + r_1) = 3^n P_n(x)$$
với $P_n(x) \in \mathcal{T}$, $n \ge 1$.

Suy ra với mỗi số tự nhiên $n$ luôn tồn tại $a_n = 3^n x + 3^{n-1} r_n + \dots + 3r_2 + r_1$ với $x$ nguyên sao cho $P(a_n)$ chia hết cho $3^n$. Ta cũng thấy rằng có vô số $a_n$ như vậy.

### Chứng minh bài toán HS giỏi

Cho $P(x) = x^3 - 9x^2 + 24x - 97$. Rõ ràng $P(x) \notin \mathcal{T}$. Thay $x$ bởi $3x + 1$ ta có:
$$P(3x + 1) = 27(x^3 - 2x^2 + x - 3) = 27Q(x).$$
Nhưng $Q(x) = x^3 - 2x^2 + x - 3 \notin \mathcal{T}$. Lại thay $x$ bởi $3x$ ta được:
$$P(9x + 1) = 81(9x^3 - 6x^2 + x - 1) = 81R(x).$$
Rõ ràng $R(x) \in \mathcal{T}$ và ta suy ra ngay kết quả cần chứng minh.

Chú ý rằng nếu $P(0), P(1), P(2)$ không chia hết cho $3$ thì đa thức $P(x)$ không thuộc $\mathcal{T}$.

*Thực vậy*, giả sử $P(x) \in \mathcal{T}$. Biến đổi như trong chứng minh Mệnh đề 1 ta có $P(3x + r) = 3S(x) + P(r)$. Vì $P(r) = ar^3 + br^2 + cr + d$ không chia hết cho $3$ với $r$ bằng $0, 1, 2$ nên $P(x)$ không thỏa mãn Mệnh đề 1. Vậy $P(x) \notin \mathcal{T}$.

Một vấn đề được đặt ra là: Đa thức ban đầu $P(x)$ phải thỏa mãn những điều kiện gì để sau phép thay $x$ bởi $3^m x + a$ thì ta được một đa thức $Q(x)$ thuộc $\mathcal{T}$ mà
$$P(3^m x + a) = 3^m \cdot Q(x).$$
Rất mong được trao đổi thêm với các bạn.
