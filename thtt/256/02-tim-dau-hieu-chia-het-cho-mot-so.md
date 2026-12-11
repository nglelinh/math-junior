---
layout: thtt_article
title: "Tìm dấu hiệu chia hết cho một số"
slug: "02-tim-dau-hieu-chia-het-cho-mot-so"
section: "Dành cho các bạn Trung học cơ sở"
author: "Đào Xuân Sinh (Hà Nội)"
issue: 256
month: "10"
year: 1998
magazine_pages: "2, 4"
pages: "2, 4"
lang: vi
permalink: /thtt/256/02-tim-dau-hieu-chia-het-cho-mot-so/
---

Khi học toán lớp 6 các bạn đã biết các dấu hiệu chia hết cho $2$; $3$; $5$; $9$, công nhận các dấu hiệu này thông qua các ví dụ cụ thể. Ở đây tôi muốn nêu lại dấu hiệu chia hết cho một số bất kì của Patscan (Pascal). Từ dấu hiệu này các bạn có thể tự tìm và chứng minh được các dấu hiệu chia hết cho $2$; $3$; $4$; $5$; $6$; $7$; $8$; $9$; $11$.

Để cho tiện ta xét số có $4$ chữ số $\overline{abcd}$. Dấu hiệu tổng quát để số này chia hết cho số tự nhiên $n$ như sau:

> Nếu $d + cr_1 + br_2 + ar_3 \;\vdots\; n$ thì $\overline{abcd} \;\vdots\; n$ \quad $(*)$

Trong đó $r_1$ là số dư của phép chia $10$ cho $n$; $r_2$ là số dư của phép chia $10r_1$ cho $n$; $r_3$ là số dư của phép chia $10r_2$ cho $n$.

**Chứng minh.** Thật vậy:
$$\begin{aligned}
10 &= n q_1 + r_1 \implies r_1 = 10 - n q_1 \\
10 r_1 &= n q_2 + r_2 \implies r_2 = 10 r_1 - n q_2 \\
10 r_2 &= n q_3 + r_3 \implies r_3 = 10 r_2 - n q_3.
\end{aligned}$$

Khi đó:
$$\begin{aligned}
d + cr_1 + br_2 + ar_3 &= d + c(10 - n q_1) + b(10 r_1 - n q_2) + a(10 r_2 - n q_3) \\
&= d + 10c - c n q_1 + 10b(10 - n q_1) - b n q_2 + 10a(10 r_1 - n q_2) - a n q_3 \\
&= d + 10c + 100b + 100a(10 - n q_1) - (c n q_1 + b n q_2 + a n q_3 + 10 b n q_1 + 10 a n q_2) \\
&= d + 10c + 100b + 1000a - n(c q_1 + b q_2 + a q_3 + 10 b q_1 + 10 a q_2 + 100 a q_1) \\
&= \overline{abcd} - nk \quad (k \text{ là số nguyên}).
\end{aligned}$$

Đây là điều phải chứng minh.

## Áp dụng cho số có 6 chữ số $\overline{abcdef}$

Xét dấu hiệu chia hết của số có $6$ chữ số $\overline{abcdef}$:

### 1) Dấu hiệu chia hết cho $2$
- $10 : 2$ dư $0 \;(r_1)$
- $10 \cdot 0 : 2$ dư $0 \;(r_2)$
- $10 \cdot 0 : 2$ dư $0 \;(r_3)$
- $10 \cdot 0 : 2$ dư $0 \;(r_4)$
- $10 \cdot 0 : 2$ dư $0 \;(r_5)$

Từ $(*)$ ta có $f + e\cdot 0 + d\cdot 0 + c\cdot 0 + b\cdot 0 + a\cdot 0 \;\vdots\; 2 \iff f \;\vdots\; 2$.
- $\overline{abcdef} \;\vdots\; 2 \iff f$ bằng $0;\; 2;\; 4;\; 6;\; 8$.

### 2) Dấu hiệu chia hết cho $3$
Tương tự ta có dấu hiệu chia hết cho $3$:
- $\overline{abcdef} \;\vdots\; 3 \iff f + e + d + c + b + a \;\vdots\; 3$.

### 3) Dấu hiệu chia hết cho $4$
- $\overline{abcdef} \;\vdots\; 4 \iff f + 2e \;\vdots\; 4$ hoặc $\overline{ef} \;\vdots\; 4$.

### 4) Dấu hiệu chia hết cho $5$
- $\overline{abcdef} \;\vdots\; 5 \iff f$ bằng $0$ hoặc $5$.

### 5) Dấu hiệu chia hết cho $6$
- $\overline{abcdef} \;\vdots\; 6 \iff \overline{def} + 4(c + b + a) \;\vdots\; 6$.

### 6) Dấu hiệu chia hết cho $7$
- $\overline{abcdef} \;\vdots\; 7 \iff (1f + 3e + 2d) - (1c + 3b + 2a) \;\vdots\; 7$.

*Chú ý:* hệ số tuần hoàn theo chu kì $1;\; 3;\; 2$.

### 7) Dấu hiệu chia hết cho $8$
- $\overline{abcdef} \;\vdots\; 8 \iff \overline{def} \;\vdots\; 8$.

### 8) Dấu hiệu chia hết cho $9$
- $\overline{abcdef} \;\vdots\; 9 \iff f + e + d + c + b + a \;\vdots\; 9$.

### 9) Dấu hiệu chia hết cho $11$
- $\overline{abcdef} \;\vdots\; 11 \iff (a + c + e) - (d + b + f) \;\vdots\; 11$.
