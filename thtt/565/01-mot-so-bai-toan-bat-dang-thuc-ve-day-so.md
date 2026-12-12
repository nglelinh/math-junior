---
layout: thtt_article
title: "Một số bài toán bất đẳng thức về dãy số"
slug: "mot-so-bai-toan-bat-dang-thuc-ve-day-so"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (TP. Hải Phòng)"
issue: 565
month: 7
year: 2024
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/565/mot-so-bai-toan-bat-dang-thuc-ve-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Dựa vào quy luật của dãy số ta có nhiều cách giải bài toán về bất đẳng thức liên quan đến dãy số và ứng dụng của nó. Nhiều học sinh còn lúng túng khi gặp những bài toán thuộc dạng bài liên quan đến bất đẳng thức về dãy số. Bài viết này giới thiệu với các em các cách giải dạng toán bất đẳng thức về dãy số và ứng dụng của nó.

### DẠNG 1. CHỨNG MINH BẤT ĐẲNG THỨC VỀ DÃY SỐ

**Bài 1.1.** *Cho*
$$S = \frac{1}{1\cdot 1\cdot 3} + \frac{1}{2\cdot 3\cdot 5} + \frac{1}{3\cdot 5\cdot 7} + \dots + \frac{1}{1012\cdot 2023\cdot 2025}.$$
*Chứng minh $S < \dfrac{2}{3}$.*

**Lời giải.**

- *Cách 1.* Xét số hạng tổng quát
$$\frac{1}{n(2n-1)(2n+1)} < \frac{1}{(2n-1)(2n+1)} = \frac{1}{2}\cdot\left(\frac{1}{2n-1} - \frac{1}{2n+1}\right)$$
(với $n \in \mathbb{N}, n \ge 2$). Áp dụng bất đẳng thức trên với $n = 2, 3, 4, \dots, 1012$ ta có:
$$S < \frac{1}{1\cdot 3} + \frac{1}{3\cdot 5} + \frac{1}{5\cdot 7} + \frac{1}{7\cdot 9} + \dots + \frac{1}{2023\cdot 2025}$$
$$\Rightarrow S < \frac{1}{2}\cdot\left(\frac{1}{1} - \frac{1}{3} + \frac{1}{3} - \frac{1}{5} + \frac{1}{5} - \frac{1}{7} + \dots + \frac{1}{2021} - \frac{1}{2023} + \frac{1}{2023} - \frac{1}{2025}\right)$$
$$\Rightarrow S < \frac{1}{2}\cdot\left(\frac{1}{1} - \frac{1}{2025}\right) < \frac{1}{2} < \frac{2}{3}.$$
Vậy $S < \dfrac{2}{3}$.

- *Cách 2.* Ta có:
$$\frac{1}{n(2n-1)(2n+1)} < \frac{1}{n(n+1)(n+2)} = \frac{1}{2}\left[\frac{1}{n(n+1)} - \frac{1}{(n+1)(n+2)}\right]$$
(với $n \in \mathbb{N}, n \ge 2$). Áp dụng bất đẳng thức trên với $n = 2, 3, 4, \dots, 1012$ ta có:
$$S < \frac{1}{3} + \frac{1}{2}\cdot\left[\frac{1}{2\cdot 3} - \frac{1}{3\cdot 4} + \frac{1}{3\cdot 4} - \frac{1}{4\cdot 5} + \dots + \frac{1}{1012\cdot 1013} - \frac{1}{1013\cdot 1014}\right]$$
$$\Rightarrow S < \frac{1}{3} + \frac{1}{2}\cdot\left[\frac{1}{2\cdot 3} - \frac{1}{1013\cdot 1014}\right] < \frac{1}{3} + \frac{1}{2}\cdot\frac{1}{2\cdot 3} = \frac{5}{12} \Rightarrow S < \frac{5}{12} < \frac{2}{3}.$$

- *Cách 3.* Ta có:
$$\frac{1}{n(2n-1)(2n+1)} = \frac{2}{(2n-1)2n(2n+1)} = \left[\frac{1}{(2n-1)2n} - \frac{1}{2n(2n+1)}\right]$$
(với $n \in \mathbb{N}, n \ge 2$). Áp dụng đẳng thức với $n = 2, 3, 4, \dots, 1012$, suy ra:
$$S = \frac{1}{3} + \left(\frac{1}{3\cdot 4} - \frac{1}{4\cdot 5} + \frac{1}{5\cdot 6} - \frac{1}{6\cdot 7} + \dots + \frac{1}{2023\cdot 2024} - \frac{1}{2024\cdot 2025}\right)$$
$$\Rightarrow S < \frac{1}{3} + \frac{1}{3\cdot 4}, \text{ vì } -\frac{1}{4\cdot 5} + \frac{1}{5\cdot 6} - \frac{1}{6\cdot 7} + \dots + \frac{1}{2023\cdot 2024} - \frac{1}{2024\cdot 2025} < 0$$
$$\Rightarrow S < \frac{5}{12} < \frac{2}{3}. \text{ Vậy } S < \frac{2}{3}.$$

*Nhận xét.*
- Từ các cách giải ta có kết quả tốt hơn là $S < \dfrac{5}{12}$. Ta có bài toán tổng quát: Chứng minh
$$\frac{1}{1\cdot 1\cdot 3} + \frac{1}{2\cdot 3\cdot 5} + \frac{1}{3\cdot 5\cdot 7} + \dots + \frac{1}{n(2n-1)(2n+1)} < \frac{5}{12} \quad (\text{với } n \in \mathbb{N}^*).$$
- Trong các cách giải trên, số hạng tổng quát được đánh giá một cách phù hợp, xuất hiện dãy mới có thể rút gọn được tổng các số hạng của dãy, từ đó có bất đẳng thức cần chứng minh.

---

**Bài 1.2.** *Cho tổng*
$$S = \frac{1}{1\cdot 2\cdot 4} + \frac{1}{2\cdot 5\cdot 7} + \frac{1}{3\cdot 8\cdot 10} + \dots + \frac{1}{1000\cdot 2999\cdot 3001}.$$
*Chứng minh rằng $S < \dfrac{5}{24}$.*

**Lời giải.** Đặt $S = \dfrac{1}{8} + \dfrac{1}{70} + P$, trong đó
$$P = \frac{1}{3\cdot 8\cdot 10} + \frac{1}{4\cdot 11\cdot 13} + \dots + \frac{1}{1000\cdot 2999\cdot 3001} \quad (1).$$
Với $n \in \mathbb{N}, n \ge 3$, ta có:
$$\frac{1}{n(3n-1)(3n+1)} = \frac{1}{n(9n^2 - 1)} < \frac{1}{n(9n^2 - 9)} = \frac{2}{18n(n-1)(n+1)} = \frac{1}{18}\left[\frac{1}{(n-1)n} - \frac{1}{n(n+1)}\right].$$
Áp dụng bất đẳng thức trên với $n = 3, 4, 5, \dots, 1000$ ta có:
$$P < \frac{1}{18}\cdot\left(\frac{1}{2\cdot 3} - \frac{1}{3\cdot 4} + \dots + \frac{1}{999\cdot 1000} - \frac{1}{1000\cdot 1001}\right)$$
$$\Rightarrow P < \frac{1}{18}\cdot\left(\frac{1}{2\cdot 3} - \frac{1}{1000\cdot 1001}\right) < \frac{1}{18\cdot 6} = \frac{1}{108} \quad (3).$$
Từ $(1)$ và $(3)$ có:
$$S = \frac{1}{8} + \frac{1}{70} + P < \frac{1}{8} + \frac{1}{70} + \frac{1}{108} < \frac{1}{8} + \frac{1}{70} + \frac{1}{105}$$
$$\Rightarrow S < \frac{1}{8} + \frac{5}{210} = \frac{1}{8} + \frac{1}{42} < \frac{1}{8} + \frac{1}{40} = \frac{3}{20}.$$
Lại có $\dfrac{3}{20} < \dfrac{5}{24}$, suy ra $S < \dfrac{5}{24}$.

*Nhận xét.* Ta có kết quả tốt hơn là $S < \dfrac{3}{20}$. Từ đó ta có kết quả tổng quát: Chứng minh
$$\frac{1}{1\cdot 2\cdot 4} + \frac{1}{2\cdot 5\cdot 7} + \dots + \frac{1}{n(3n-1)(3n+1)} < \frac{3}{20} \quad (\text{với } n \in \mathbb{N}^*).$$

---

**Bài 1.3.**
*a) Cho tổng*
$$S = \frac{5}{1\cdot 2\cdot 3} + \frac{8}{2\cdot 3\cdot 4} + \frac{11}{3\cdot 4\cdot 5} + \dots + \frac{6068}{2022\cdot 2023\cdot 2024}.$$
*Chứng minh $S < 2$.*

*b) Chứng minh rằng:*
$$\frac{1}{65} < \frac{1}{5^3} + \frac{1}{6^3} + \frac{1}{7^3} + \dots + \frac{1}{2023^3} < \frac{1}{40}.$$

**Lời giải.**

a) Số hạng tổng quát của tổng $S$ có dạng $\dfrac{3n+2}{n(n+1)(n+2)}$, với $n = 1, 2, 3, \dots, 2022$.
$$\frac{3n+2}{n(n+1)(n+2)} = \frac{2(n+1)}{n(n+1)(n+2)} + \frac{n}{n(n+1)(n+2)} = \frac{2}{n(n+2)} + \frac{1}{(n+1)(n+2)}$$
$$= \frac{1}{n} - \frac{1}{n+2} + \frac{1}{n+1} - \frac{1}{n+2} = \frac{1}{n} + \frac{1}{n+1} - \frac{2}{n+2}.$$
Áp dụng công thức trên với $n = 1, 2, 3, \dots, 2022$ ta có:
$$S = \left(1 + \frac{1}{2} - \frac{2}{3}\right) + \left(\frac{1}{2} + \frac{1}{3} - \frac{2}{4}\right) + \left(\frac{1}{3} + \frac{1}{4} - \frac{2}{5}\right) + \dots + \left(\frac{1}{2022} + \frac{1}{2023} - \frac{2}{2024}\right)$$
$$= 2 - \frac{1}{2023} - \frac{1}{1012} < 2. \text{ Vậy } S < 2.$$

b) Đặt $P = \dfrac{1}{5^3} + \dfrac{1}{6^3} + \dfrac{1}{7^3} + \dots + \dfrac{1}{2023^3}$, tổng $P$ có $2019$ số hạng. Với $n \in \mathbb{N}, n \ge 2$ ta có:
$$0 < (n-1)n(n+1) = n^3 - n < n^3 \Rightarrow \frac{1}{n^3} < \frac{1}{(n-1)n(n+1)} = \frac{1}{2}\cdot\left[\frac{1}{(n-1)n} - \frac{1}{n(n+1)}\right].$$
Áp dụng BĐT trên với $n = 5, 6, 7, \dots, 2023$ ta có:
$$P < \frac{1}{2}\cdot\left[\frac{1}{4\cdot 5} - \frac{1}{5\cdot 6} + \frac{1}{5\cdot 6} - \frac{1}{6\cdot 7} + \frac{1}{6\cdot 7} - \frac{1}{7\cdot 8} + \dots + \frac{1}{2022\cdot 2023} - \frac{1}{2023\cdot 2024}\right]$$
$$= \frac{1}{2}\cdot\left[\frac{1}{4\cdot 5} - \frac{1}{2023\cdot 2024}\right] < \frac{1}{2}\cdot\frac{1}{4\cdot 5} = \frac{1}{40} \quad (1).$$
Với $n \in \mathbb{N}^*$, ta có:
$$\frac{1}{n^3} > \frac{1}{n(n+1)(n+2)} = \frac{1}{2}\cdot\left[\frac{1}{n(n+1)} - \frac{1}{(n+1)(n+2)}\right].$$
Áp dụng BĐT trên với $n = 5, 6, 7, \dots, 2023$ ta có:
$$P > \frac{1}{2}\cdot\left[\frac{1}{5\cdot 6} - \frac{1}{6\cdot 7} + \frac{1}{6\cdot 7} - \frac{1}{7\cdot 8} + \frac{1}{7\cdot 8} - \frac{1}{8\cdot 9} + \dots + \frac{1}{2023\cdot 2024} - \frac{1}{2024\cdot 2025}\right]$$
$$= \frac{1}{2}\cdot\left[\frac{1}{5\cdot 6} - \frac{1}{2024\cdot 2025}\right] > \frac{1}{2}\cdot\left[\frac{1}{5\cdot 6} - \frac{1}{390}\right] = \frac{12}{2\cdot 390} = \frac{1}{65} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra:
$$\frac{1}{65} < \frac{1}{5^3} + \frac{1}{6^3} + \frac{1}{7^3} + \dots + \frac{1}{2023^3} < \frac{1}{40}.$$

*Nhận xét.*
- Với phần a) có bài toán tổng quát: Chứng minh
$$\frac{5}{1\cdot 2\cdot 3} + \frac{8}{2\cdot 3\cdot 4} + \frac{11}{3\cdot 4\cdot 5} + \dots + \frac{3n+2}{n(n+1)(n+2)} < 2 - \frac{1}{n+1} - \frac{2}{n+2} \quad (\text{với } n \in \mathbb{N}, n \ge 2).$$
- Với phần b) có bài toán tổng quát: Chứng minh
$$\frac{1}{2}\left[\frac{1}{5\cdot 6} - \frac{1}{(n+1)(n+2)}\right] < \frac{1}{5^3} + \frac{1}{6^3} + \frac{1}{7^3} + \dots + \frac{1}{n^3} < \frac{1}{2}\left[\frac{1}{4\cdot 5} - \frac{1}{n(n+1)}\right] \quad (\text{với } n \in \mathbb{N}, n \ge 5).$$

---

**Bài 1.4.** *Cho*
$$A = \frac{1}{14} + \frac{1}{29} + \dots + \frac{1}{n^2 + (n+1)^2 + (n+2)^2} + \dots + \frac{1}{1877}.$$
*Chứng minh rằng: $0,15 < A < 0,25$.*

**Lời giải.**
$$A = \frac{1}{1^2 + 2^2 + 3^2} + \frac{1}{2^2 + 3^2 + 4^2} + \dots + \frac{1}{n^2 + (n+1)^2 + (n+2)^2} + \dots + \frac{1}{24^2 + 25^2 + 26^2}.$$
Đặt $B = n^2 + (n+1)^2 + (n+2)^2 = 3n^2 + 6n + 5$.

a) Với $n \ge 1$, ta có: $B < 3n^2 + 9n + 6 = 3(n^2 + 3n + 2) = 3(n+1)(n+2)$.
Áp dụng với $n = 1, 2, 3, \dots, 24$ ta có:
$$A > \frac{1}{3}\left[\frac{1}{2\cdot 3} + \frac{1}{3\cdot 4} + \dots + \frac{1}{(n+1)(n+2)} + \dots + \frac{1}{25\cdot 26}\right]$$
$$= \frac{1}{3}\cdot\left(\frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{25} - \frac{1}{26}\right) = \frac{1}{3}\cdot\left(\frac{1}{2} - \frac{1}{26}\right) = \frac{2}{13} > 0,15.$$

b) Với $n \ge 1$, ta có: $B > 2n^2 + 6n + 4 = 2(n+1)(n+2)$.
Áp dụng với $n = 1, 2, 3, \dots, 24$ ta có:
$$A < \frac{1}{2}\cdot\left(\frac{1}{2\cdot 3} + \frac{1}{3\cdot 4} + \dots + \frac{1}{25\cdot 26}\right) = \frac{1}{2}\cdot\left(\frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{25} - \frac{1}{26}\right) = \frac{1}{2}\cdot\left(\frac{1}{2} - \frac{1}{26}\right) = \frac{1}{4} - \frac{1}{2\cdot 26} < 0,25.$$

*Nhận xét.* Ta có bài toán tổng quát: Chứng minh
$$\frac{1}{6} - \frac{1}{3(n+2)} < \frac{1}{1^2 + 2^2 + 3^2} + \frac{1}{2^2 + 3^2 + 4^2} + \dots + \frac{1}{n^2 + (n+1)^2 + (n+2)^2} < \frac{1}{4} - \frac{1}{2(n+2)} \quad (\text{với } n \in \mathbb{N}^*).$$

---

**Bài 1.5.** *Cho dãy số $(u_n)$ xác định bởi $u_n = (n^2 + n + 1)^2 + 1$ (với $n \in \mathbb{N}^*$). Đặt $P_n = \dfrac{u_1 u_3 u_5 \dots u_{2n-1}}{u_2 u_4 u_6 \dots u_{2n}}$. Chứng minh rằng:*
$$P_1 + P_2 + P_3 + \dots + P_n < \frac{1}{2}.$$

**Lời giải.** Ta có:
$$u_n = (n^2 + n + 1)^2 + 1 = (n^2 + 1)^2 + 2n(n^2 + 1) + (n^2 + 1) = (n^2 + 1)\left[(n+1)^2 + 1\right].$$
Suy ra:
$$\frac{u_{2n-1}}{u_{2n}} = \frac{(4n^2 - 4n + 2)(4n^2 + 1)}{(4n^2 + 1)(4n^2 + 4n + 2)} = \frac{(2n-1)^2 + 1}{(2n+1)^2 + 1}.$$
Do đó:
$$P_n = \frac{1^2 + 1}{3^2 + 1}\cdot\frac{3^2 + 1}{5^2 + 1}\cdot\frac{5^2 + 1}{7^2 + 1}\cdots\frac{(2n-1)^2 + 1}{(2n+1)^2 + 1} = \frac{2}{(2n+1)^2 + 1} = \frac{1}{2n^2 + 2n + 1} < \frac{1}{2n(n+1)} = \frac{1}{2}\left(\frac{1}{n} - \frac{1}{n+1}\right).$$
Vậy
$$P_1 + P_2 + \dots + P_n < \frac{1}{2}\left(\frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{n} - \frac{1}{n+1}\right) = \frac{1}{2}\left(\frac{1}{1} - \frac{1}{n+1}\right) < \frac{1}{2}.$$

*Nhận xét.* Ta chứng minh được $P_1 + P_2 + P_3 + \dots + P_n < \dfrac{1}{2}\left(1 - \dfrac{1}{n+1}\right)$, với $n \in \mathbb{N}^*$.

---

**Bài 1.6.** *Dãy số $(u_n)$ được xác định như sau: $u_n = \dfrac{1}{n(n+1)(n+2)(n+3)}$ với $n = 1, 2, 3, \dots, k$. Đặt $S = u_1 + u_2 + u_3 + \dots + u_k$. Chứng minh rằng $18 < \dfrac{1}{S} \le 24$.*

**Lời giải.** Ta có $u_n > 0$ với $n = 1, 2, 3, \dots, k$. Do đó với $k \ge 1$ thì $S \ge u_1 = \dfrac{1}{24} \Rightarrow \dfrac{1}{S} \le 24 \quad (1)$.
Với bất kì $n \ge 1$ ta có:
$$u_n = \frac{1}{n(n+1)(n+2)(n+3)} = \frac{1}{3}\cdot\frac{(n+3) - n}{n(n+1)(n+2)(n+3)} = \frac{1}{3}\cdot\left[\frac{1}{n(n+1)(n+2)} - \frac{1}{(n+1)(n+2)(n+3)}\right].$$
Do đó:
$$3S = 3(u_1 + u_2 + u_3 + \dots + u_k) = \left(\frac{1}{1\cdot 2\cdot 3} - \frac{1}{2\cdot 3\cdot 4}\right) + \left(\frac{1}{2\cdot 3\cdot 4} - \frac{1}{3\cdot 4\cdot 5}\right) + \dots + \left(\frac{1}{k(k+1)(k+2)} - \frac{1}{(k+1)(k+2)(k+3)}\right)$$
$$= \frac{1}{6} - \frac{1}{(k+1)(k+2)(k+3)} < \frac{1}{6} \Rightarrow S < \frac{1}{18} \Leftrightarrow \frac{1}{S} > 18 \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $18 < \dfrac{1}{S} \le 24$.

*Nhận xét.* Ta có bài toán tổng quát: Dãy số $(u_n)$ được xác định bởi $u_n = \dfrac{1}{n(n+1)(n+2)\dots(n+t)}$ với $n = 1; 2; 3; \dots; k$ và $t \ge 1$. Đặt $S = u_1 + u_2 + u_3 + \dots + u_k$. Chứng minh rằng $t!\cdot t < \dfrac{1}{S} \le (t+1)!$.

---

**Bài 1.7.** *Chứng minh rằng:*
$$\frac{1}{2024} + \left(\frac{1}{2024} + \frac{1}{2024^2}\right)^2 + \dots + \left(\frac{1}{2024} + \frac{1}{2024^2} + \dots + \frac{1}{2024^{2023}}\right)^{2023} < \frac{1}{2022}.$$

**Lời giải.** Với $a, n \in \mathbb{N}, a, n > 1$ ta thu gọn tổng $S_n = \dfrac{1}{a} + \dfrac{1}{a^2} + \dfrac{1}{a^3} + \dots + \dfrac{1}{a^n}$. Ta có:
$$(a - 1)S_n = aS_n - S_n = \left(1 + \frac{1}{a} + \frac{1}{a^2} + \frac{1}{a^3} + \dots + \frac{1}{a^{n-1}}\right) - \left(\frac{1}{a} + \frac{1}{a^2} + \frac{1}{a^3} + \dots + \frac{1}{a^n}\right) = 1 - \frac{1}{a^n} < 1 \Rightarrow S_n < \frac{1}{a-1} \quad (1).$$
Áp dụng BĐT $(1)$ cho $a = 2024$ và $n = 2, 3, 4, \dots, 2023$ ta có:
$$P = \frac{1}{2024} + \left(\frac{1}{2024} + \frac{1}{2024^2}\right)^2 + \dots + \left(\frac{1}{2024} + \frac{1}{2024^2} + \dots + \frac{1}{2024^{2023}}\right)^{2023}$$
$$\Rightarrow P < \frac{1}{2023} + \left(\frac{1}{2023}\right)^2 + \left(\frac{1}{2023}\right)^3 + \dots + \left(\frac{1}{2023}\right)^{2023}.$$
Lại áp dụng bất đẳng thức $(1)$ cho $a = 2023$ và $n = 2023$ ta có:
$$P < \frac{1}{2023} + \frac{1}{2023^2} + \frac{1}{2023^3} + \dots + \frac{1}{2023^{2023}} < \frac{1}{2022}.$$
Suy ra điều phải chứng minh.

---

**Bài 1.8.** *Với $n \in \mathbb{N}^*$ chứng minh rằng:*
$$\left(1 + \frac{1}{2}\right)\left(1 + \frac{1}{2^2}\right)\left(1 + \frac{1}{2^3}\right)\dots\left(1 + \frac{1}{2^n}\right) < 3 \quad (1).$$

**Lời giải.** Đặt $A = \left(1 + \dfrac{1}{2}\right)\left(1 + \dfrac{1}{2^2}\right)\left(1 + \dfrac{1}{2^3}\right)\dots\left(1 + \dfrac{1}{2^n}\right)$.
- Với $n = 1$ thì $A = 1 + \dfrac{1}{2} < 3$, khi đó $(1)$ đúng.
- Với $n \ge 2$ thì $A = \dfrac{3}{2}\cdot\left(1 + \dfrac{1}{2^2}\right)\left(1 + \dfrac{1}{2^3}\right)\dots\left(1 + \dfrac{1}{2^n}\right)$.

*Nhận xét:* Với $m \in \mathbb{N}, m \ge 2$ thì
$$1 + \frac{1}{2^m} < \frac{1}{2}\cdot\frac{2^m - 1}{2^{m-1} - 1} \quad (2).$$
Thật vậy, xét hiệu:
$$\frac{1}{2}\cdot\frac{2^m - 1}{2^{m-1} - 1} - \left(1 + \frac{1}{2^m}\right) = \frac{2^m - 1}{2(2^{m-1} - 1)} - \frac{2^m + 1}{2^m} = \frac{1}{2^m(2^{m-1} - 1)} > 0 \quad (\text{vì } m \ge 2).$$
Do đó BĐT $(2)$ được chứng minh. Áp dụng bất đẳng thức với $m = 2, 3, 4, \dots, n$ ta có:
$$A < \frac{3}{2}\cdot\left(\frac{1}{2}\cdot\frac{2^2 - 1}{2 - 1}\right)\left(\frac{1}{2}\cdot\frac{2^3 - 1}{2^2 - 1}\right)\dots\left(\frac{1}{2}\cdot\frac{2^n - 1}{2^{n-1} - 1}\right)$$
$$= \frac{3}{2}\cdot\frac{1}{2^{n-1}}\cdot\frac{(2^2 - 1)(2^3 - 1)\dots(2^n - 1)}{(2 - 1)(2^2 - 1)\dots(2^{n-1} - 1)} = 3\cdot\frac{2^n - 1}{2^n} < 3\cdot 1 = 3.$$

---

**Bài 1.9.** *Cho $A = \dfrac{1}{1\cdot 1!} + \dfrac{1}{2\cdot 2!} + \dfrac{1}{3\cdot 3!} + \dots + \dfrac{1}{2025\cdot 2025!}$ (kí hiệu $n! = 1\cdot 2\cdot 3\dots n$). Chứng minh rằng $A < \dfrac{3}{2}$.*

**Lời giải.**

- *Cách 1.* Với $n \in \mathbb{N}, n \ge 2$ ta có $n(n - 1) > 1 \Leftrightarrow n^2 > n + 1$. Do đó:
$$\frac{1}{n!} - \frac{1}{(n+1)!} = \frac{n}{(n+1)!} = \frac{n}{(n+1)\cdot n!} > \frac{1}{n\cdot n!} \quad (2).$$
Áp dụng BĐT $(2)$ vào biểu thức $A$ với $n = 2, 3, 4, \dots, 2025$ ta có:
$$A = \frac{1}{1\cdot 1!} + \frac{1}{2\cdot 2!} + \frac{1}{3\cdot 3!} + \dots + \frac{1}{2025\cdot 2025!} < 1 + \frac{1}{2!} - \frac{1}{3!} + \frac{1}{3!} - \frac{1}{4!} + \dots + \frac{1}{2025!} - \frac{1}{2026!} = \frac{3}{2} - \frac{1}{2026!} < \frac{3}{2}.$$

- *Cách 2.* Với $n \in \mathbb{N}, n \ge 4$ thì
$$\frac{1}{n\cdot n!} = \frac{1}{n\cdot 2\cdot 3\dots n} < \frac{1}{2n\cdot 2n} < \frac{1}{(2n-3)(2n-1)} = \frac{1}{2}\left[\frac{1}{2n-3} - \frac{1}{2n-1}\right] \quad (3).$$
Áp dụng BĐT $(3)$ vào biểu thức $A$ với $n = 4, 5, 6, \dots, 2025$ ta có:
$$A = \frac{1}{1\cdot 1!} + \frac{1}{2\cdot 2!} + \frac{1}{3\cdot 3!} + \dots + \frac{1}{2025\cdot 2025!} < 1 + \frac{1}{4} + \frac{1}{18} + \frac{1}{2}\cdot\left[\frac{1}{5} - \frac{1}{7} + \frac{1}{7} - \frac{1}{9} + \dots + \frac{1}{4047} - \frac{1}{4049}\right]$$
$$\Rightarrow A < 1 + \frac{1}{4} + \frac{1}{18} + \frac{1}{2}\cdot\left(\frac{1}{5} - \frac{1}{4049}\right) < 1 + \frac{1}{4} + \frac{1}{18} + \frac{1}{10} = 1 + \frac{73}{180} < \frac{3}{2}.$$

### DẠNG 2. CHỨNG MINH BẤT ĐẲNG THỨC VỀ DÃY SỐ LIÊN QUAN ĐẾN CĂN THỨC

**Bài 2.1.** *Cho dãy số $(a_n)$ được xác định như sau: $a_n = \dfrac{1}{n^2(n+2)\sqrt{n+1}}$, $n = 1, 2, 3, \dots$. Chứng minh rằng: $a_1 + a_2 + a_3 + \dots + a_n < \dfrac{1}{2\sqrt{2}}$.*

**Lời giải.**

- *Cách 1.* Với mỗi $n \in \mathbb{N}^*$ ta có:
$$a_n = \frac{1}{2n\sqrt{n+1}}\cdot\frac{2}{n(n+2)} = \frac{1}{2n\sqrt{n+1}}\cdot\left[\frac{1}{n} - \frac{1}{n+2}\right] = \frac{1}{2n^2\sqrt{n+1}} - \frac{1}{2n(n+2)\sqrt{n+1}} < \frac{1}{2n^2\sqrt{n+1}} - \frac{1}{2(n+1)^2\sqrt{n+2}}.$$
Với $n = 1, 2, 3, \dots$ ta có:
$$a_1 + a_2 + a_3 + \dots + a_n < \left(\frac{1}{2\sqrt{2}} - \frac{1}{2\cdot 4\sqrt{3}}\right) + \left(\frac{1}{2\cdot 4\sqrt{3}} - \frac{1}{2\cdot 9\sqrt{4}}\right) + \dots + \left[\frac{1}{2n^2\sqrt{n+1}} - \frac{1}{2\cdot(n+1)^2\sqrt{n+2}}\right]$$
$$\Rightarrow a_1 + a_2 + a_3 + \dots + a_n < \frac{1}{2\sqrt{2}} - \frac{1}{2\cdot(n+1)^2\sqrt{n+2}} < \frac{1}{2\sqrt{2}}.$$

- *Cách 2.* Với $n = 1, 2, 3, \dots$ ta có $2n^2 \ge n + 1 \Leftrightarrow \sqrt{2}\cdot n \ge \sqrt{n+1} \Leftrightarrow \dfrac{1}{\sqrt{2}\cdot n} \le \dfrac{1}{\sqrt{n+1}}$.
$$\Rightarrow a_n = \frac{\sqrt{2}}{n(n+2)\cdot\sqrt{2}\cdot n\sqrt{n+1}} \le \frac{\sqrt{2}}{n(n+2)\sqrt{n+1}\cdot\sqrt{n+1}} = \frac{\sqrt{2}}{n(n+1)(n+2)} = \frac{\sqrt{2}}{2}\left[\frac{1}{n(n+1)} - \frac{1}{(n+1)(n+2)}\right].$$
Do đó:
$$a_1 + a_2 + a_3 + \dots + a_n \le \frac{\sqrt{2}}{2}\left[\left(\frac{1}{1\cdot 2} - \frac{1}{2\cdot 3}\right) + \left(\frac{1}{2\cdot 3} - \frac{1}{3\cdot 4}\right) + \dots + \left(\frac{1}{n(n+1)} - \frac{1}{(n+1)(n+2)}\right)\right]$$
$$\Rightarrow a_1 + a_2 + a_3 + \dots + a_n \le \frac{\sqrt{2}}{2}\left[\frac{1}{1\cdot 2} - \frac{1}{(n+1)(n+2)}\right] < \frac{1}{2\sqrt{2}}.$$

---

**Bài 2.2.** *Cho biểu thức $A = \dfrac{1}{2\sqrt{1}} + \dfrac{1}{3\sqrt{2}} + \dfrac{1}{4\sqrt{3}} + \dots + \dfrac{1}{2023\sqrt{2022}}$. Chứng minh $\dfrac{87}{89} < A < \dfrac{88}{45}$.*

**Lời giải.** Với $n \in \mathbb{N}^*$, ta có:
$$\frac{1}{(n+1)\sqrt{n}} = \frac{\sqrt{n}}{(n+1)n} = \frac{\sqrt{n}}{n} - \frac{\sqrt{n}}{n+1} > \frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}.$$
Áp dụng BĐT trên với $n = 1, 2, 3, \dots, 2022$, ta có:
$$A > \left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}}\right) + \left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}}\right) + \dots + \left(\frac{1}{\sqrt{2022}} - \frac{1}{\sqrt{2023}}\right) \Rightarrow A > 1 - \frac{1}{\sqrt{2023}} > \frac{87}{89} \quad (1).$$
Lại có:
$$\frac{1}{(n+1)\sqrt{n}} = \frac{2}{2\sqrt{n+1}}\cdot\frac{1}{\sqrt{n}\cdot\sqrt{n+1}} < \frac{2}{\sqrt{n+1} + \sqrt{n}}\cdot\frac{1}{\sqrt{n}\cdot\sqrt{n+1}} = \frac{2\left[\sqrt{n+1} - \sqrt{n}\right]}{\sqrt{n}\cdot\sqrt{n+1}} = 2\left(\frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}\right).$$
Áp dụng BĐT trên với $n = 1, 2, 3, \dots, 2022$, ta có:
$$A < 2\left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{2022}} - \frac{1}{\sqrt{2023}}\right) = 2\left(1 - \frac{1}{\sqrt{2023}}\right) < \frac{88}{45} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra: $\dfrac{87}{89} < A < \dfrac{88}{45}$.

*Nhận xét.* Bài toán tổng quát: Chứng minh rằng với $n \in \mathbb{N}^*$:
$$1 - \frac{1}{\sqrt{n+1}} < \frac{1}{2\sqrt{1}} + \frac{1}{3\sqrt{2}} + \frac{1}{4\sqrt{3}} + \dots + \frac{1}{(n+1)\sqrt{n}} < 2\left(1 - \frac{1}{\sqrt{n+1}}\right).$$

---

**Bài 2.3.** *Cho dãy số $(a_n)$ được xác định như sau: $a_1 = 1$, $a_{n+1} = \sqrt{a_n(a_n+1)(a_n+2)(a_n+3) + 2}$ ($n \in \mathbb{N}^*$). Chứng minh rằng:*
$$\frac{1}{a_1 + 2} + \frac{1}{a_2 + 2} + \frac{1}{a_3 + 2} + \dots + \frac{1}{a_{2024} + 2} < \frac{1}{2}.$$

**Lời giải.** Ta có $a_n > 0$ với $\forall n \in \mathbb{N}^*$. Xét
$$a_{n+1} = \sqrt{a_n(a_n+1)(a_n+2)(a_n+3) + 2} > \sqrt{a_n(a_n+1)(a_n+2)(a_n+3) + 1} = \sqrt{(a_n^2 + 3a_n)(a_n^2 + 3a_n + 2) + 1} = \sqrt{(a_n^2 + 3a_n + 1)^2} = a_n^2 + 3a_n + 1$$
$$\Rightarrow a_{n+1} + 1 > a_n^2 + 3a_n + 2 = (a_n + 1)(a_n + 2)$$
$$\Rightarrow \frac{1}{a_{n+1} + 1} < \frac{1}{(a_n + 1)(a_n + 2)} = \frac{1}{a_n + 1} - \frac{1}{a_n + 2} \Rightarrow \frac{1}{a_n + 2} < \frac{1}{a_n + 1} - \frac{1}{a_{n+1} + 1} \quad (\text{với } n \in \mathbb{N}^*).$$
Áp dụng BĐT trên với $n = 1, 2, 3, \dots, 2024$ ta có:
$$S = \frac{1}{a_1 + 2} + \frac{1}{a_2 + 2} + \frac{1}{a_3 + 2} + \dots + \frac{1}{a_{2024} + 2} < \frac{1}{a_1 + 1} - \frac{1}{a_2 + 1} + \frac{1}{a_2 + 1} - \frac{1}{a_3 + 1} + \dots + \frac{1}{a_{2024} + 1} - \frac{1}{a_{2025} + 1}$$
$$= \frac{1}{a_1 + 1} - \frac{1}{a_{2025} + 1} < \frac{1}{a_1 + 1} = \frac{1}{2}.$$

*Nhận xét.* Ta có bài toán tổng quát: $\dfrac{1}{a_1 + 2} + \dfrac{1}{a_2 + 2} + \dots + \dfrac{1}{a_n + 2} < \dfrac{1}{a_1 + 1} - \dfrac{1}{a_{n+1} + 1}$ ($n \in \mathbb{N}^*$).

---

**Bài 2.4.** *Chứng minh rằng:*
$$1 + \sqrt{1 + \frac{4}{3!}} + \sqrt[3]{1 + \frac{9}{4!}} + \dots + \sqrt[n]{1 + \frac{n^2}{(n+1)!}} < n + \frac{1}{2}$$
*với $n \in \mathbb{N}, n \ge 2$, $n! = 1\cdot 2\cdot 3\dots n$.*

**Lời giải.** Trước hết, nhận xét rằng với $x > 0$ và $k \in \mathbb{N}^*$ ($k \ge 2$) luôn có $(1 + x)^k > 1 + kx \quad (1)$.
Thật vậy, với $k = 2$ ta có $(1 + x)^2 = 1 + 2x + x^2 > 1 + 2x$. Vậy $(1)$ đúng khi $k = 2$. Giả sử $(1)$ đúng với $k \in \mathbb{N}^*$ ($k \ge 2$) tức là $(1 + x)^k > 1 + kx$. Khi đó:
$$(1 + x)^{k+1} = (1 + x)^k\cdot(1 + x) > (1 + kx)(1 + x) \Rightarrow (1 + x)^{k+1} > 1 + (k+1)x + kx^2 > 1 + (k+1)x.$$
Do đó $(1)$ đúng với $k + 1$. Vậy $(1)$ đúng với $\forall k \in \mathbb{N}^*$ ($k \ge 2$). Từ $(1)$ suy ra $\sqrt[k]{1 + kx} < 1 + x$.
Với $x = \dfrac{k}{(k+1)!}$, ta có:
$$\sqrt[k]{1 + \frac{k^2}{(k+1)!}} < 1 + \frac{k}{(k+1)!} \Leftrightarrow \sqrt[k]{1 + \frac{k^2}{(k+1)!}} < 1 + \frac{1}{k!} - \frac{1}{(k+1)!} \quad (2).$$
Đặt $P = 1 + \sqrt{1 + \dfrac{4}{3!}} + \sqrt[3]{1 + \dfrac{9}{4!}} + \dots + \sqrt[n]{1 + \dfrac{n^2}{(n+1)!}}$. Áp dụng bất đẳng thức $(2)$ với $k = 2; 3; 4; \dots; n$ ta có:
$$P < 1 + \left(1 + \frac{1}{2!} - \frac{1}{3!}\right) + \left(1 + \frac{1}{3!} - \frac{1}{4!}\right) + \dots + \left(1 + \frac{1}{n!} - \frac{1}{(n+1)!}\right) < n + \frac{1}{2} - \frac{1}{(n+1)!} < n + \frac{1}{2}.$$

### DẠNG 3. ỨNG DỤNG BẤT ĐẲNG THỨC VỀ DÃY SỐ

**Bài 3.1.** *Cho $A = \dfrac{3}{4} + \dfrac{8}{9} + \dfrac{15}{16} + \dots + \dfrac{999999}{1000000}$. Tính $[A]$. (Kí hiệu $[a]$ là số nguyên lớn nhất không vượt quá $a$).*

**Lời giải.** Ta có:
$$A = \left(1 - \frac{1}{4}\right) + \left(1 - \frac{1}{9}\right) + \left(1 - \frac{1}{16}\right) + \dots + \left(1 - \frac{1}{1000000}\right) = \left(1 - \frac{1}{2^2}\right) + \left(1 - \frac{1}{3^2}\right) + \left(1 - \frac{1}{4^2}\right) + \dots + \left(1 - \frac{1}{1000^2}\right)$$
$$= 999 - \left(\frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{1000^2}\right) = 999 - B,$$
trong đó $B = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dfrac{1}{4^2} + \dots + \dfrac{1}{1000^2} > 0$, suy ra $A < 999$. Ta có:
$$B = \frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{1000^2} < \frac{1}{1\cdot 2} + \frac{1}{2\cdot 3} + \frac{1}{3\cdot 4} + \dots + \frac{1}{999\cdot 1000}$$
$$< \frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{999} - \frac{1}{1000} = 1 - \frac{1}{1000} < 1.$$
Do đó $A = 999 - B > 999 - 1 = 998$, suy ra $998 < A < 999$. Vậy $[A] = 998$.

*Nhận xét.* Cho $A = \dfrac{3}{4} + \dfrac{8}{9} + \dfrac{15}{16} + \dots + \dfrac{n^2 - 1}{n^2}$, với $n \in \mathbb{N}, n \ge 2$. Ta cũng chứng minh được $n - 2 < A < n - 1$ và $[A] = n - 2$.

---

**Bài 3.2.** *Cho $A = \left(1 + \dfrac{1}{2}\right) + \left(2 + \dfrac{2}{2^2}\right) + \left(3 + \dfrac{3}{2^3}\right) + \dots + \left(n + \dfrac{n}{2^n}\right)$ (với $n \in \mathbb{N}^*$). Tìm $n$ để $[A] = 4951$. (Kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$).*

**Lời giải.** Ta có:
$$A = (1 + 2 + 3 + \dots + n) + \left(\frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \dots + \frac{n}{2^n}\right).$$
Đặt $B = \dfrac{1}{2} + \dfrac{2}{2^2} + \dfrac{3}{2^3} + \dots + \dfrac{n}{2^n}$, ta có $B \ge \dfrac{1}{2} + \dfrac{2}{2^2} = 1, \forall n \in \mathbb{N}^*, n \ge 2$.
Lại có:
$$B = 2B - B = \left(1 + 1 + \frac{3}{2^2} + \dots + \frac{n}{2^{n-1}}\right) - \left(\frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \dots + \frac{n}{2^n}\right) = 1 + \frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \dots + \frac{1}{2^{n-1}} - \frac{n}{2^n}.$$
Đặt $C = 1 + \dfrac{1}{2} + \dfrac{1}{2^2} + \dfrac{1}{2^3} + \dots + \dfrac{1}{2^{n-1}} \Rightarrow 2C = 2 + 1 + \dfrac{1}{2} + \dfrac{1}{2^2} + \dots + \dfrac{1}{2^{n-2}}$. Do đó $C = 2C - C = 2 - \dfrac{1}{2^{n-1}}$.
Vậy $B = 2 - \dfrac{1}{2^{n-1}} - \dfrac{n}{2^n} = 2 - \dfrac{2 + n}{2^n} < 2$. Do đó $1 \le B < 2 \Rightarrow [B] = 1$.
Với $\forall n \in \mathbb{N}, n \ge 2$ thì $\dfrac{n(n+1)}{2} \in \mathbb{N}^*$. Do đó:
$$[A] = \frac{n(n+1)}{2} + [B] = \frac{n(n+1)}{2} + 1.$$
Để $[A] = 4951$ thì $\dfrac{n(n+1)}{2} + 1 = 4951 \Leftrightarrow n(n+1) = 9900 \Leftrightarrow (n - 99)(n + 100) = 0 \Leftrightarrow n = 99$.
Vậy $n = 99$ là giá trị cần tìm.

---

**Bài 3.3.** *Cho $S = \sqrt{\dfrac{2+1}{2}} + \sqrt[3]{\dfrac{3+1}{3}} + \sqrt[4]{\dfrac{4+1}{4}} + \dots + \sqrt[2025]{\dfrac{2025+1}{2025}}$. Tính $[S]$. (Kí hiệu $[a]$ là số nguyên lớn nhất không vượt quá $a$).*

**Lời giải.**
- Ta có mỗi số hạng của tổng $S$ đều lớn hơn $1$, do đó $S > 2024 \quad (1)$.
- *Nhận xét:* Với $x > 0$ và $k \in \mathbb{N}^*$ ($k \ge 2$) ta luôn có $(1 + x)^k > 1 + kx \quad (2)$. Từ $(2)$ suy ra $\sqrt[k]{1 + kx} < 1 + x$.
- Với $x = \dfrac{1}{k^2}$ ta có:
$$\sqrt[k]{1 + kx} = \sqrt[k]{1 + \frac{1}{k}} = \sqrt[k]{\frac{k+1}{k}} < 1 + \frac{1}{k^2} \quad (3).$$
Áp dụng BĐT $(3)$, với $k = 2, 3, 4, \dots, 2025$ cho $2024$ số hạng của $S$, ta có:
$$S < \left(1 + \frac{1}{2^2}\right) + \left(1 + \frac{1}{3^2}\right) + \left(1 + \frac{1}{4^2}\right) + \dots + \left(1 + \frac{1}{2025^2}\right) = 2024 + \frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{2025^2}$$
$$< 2024 + \frac{1}{1\cdot 2} + \frac{1}{2\cdot 3} + \frac{1}{3\cdot 4} + \dots + \frac{1}{2024\cdot 2025} = 2024 + \frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{2024} - \frac{1}{2025}$$
$$= 2025 - \frac{1}{2025} < 2025 \quad (4).$$
Từ $(1), (4)$ suy ra $2024 < S < 2025 \Rightarrow [S] = 2024$.

*Nhận xét.* Ta có kết quả tổng quát: Với $S = \sqrt{\dfrac{2+1}{2}} + \sqrt[3]{\dfrac{3+1}{3}} + \sqrt[4]{\dfrac{4+1}{4}} + \dots + \sqrt[n]{\dfrac{n+1}{n}}$ ($n \in \mathbb{N}, n \ge 2$) thì $[S] = n - 1$.

---

**Bài 3.4.** *Viết $2024$ số tự nhiên từ $1$ đến $2024$ theo một thứ tự nào đó được dãy số $a_1, a_2, a_3, \dots, a_{2024}$. Tìm giá trị lớn nhất của tổng:*
$$P = \sqrt{a_1 + a_2} + \sqrt{a_3 + a_4} + \sqrt{a_5 + a_6} + \dots + \sqrt{a_{2023} + a_{2024}}.$$

**Lời giải.** Tính tổng $S = 1 + 2 + 3 + \dots + 2024 = \dfrac{(1 + 2024)\cdot 2024}{2} = 1012\cdot 2025$.
Áp dụng BĐT Cauchy ta có:
$$\sqrt{2025\cdot(a_1 + a_2)} \le \frac{2025 + (a_1 + a_2)}{2} \Leftrightarrow \sqrt{a_1 + a_2} \le \frac{2025 + (a_1 + a_2)}{2\sqrt{2025}}.$$
Tương tự có: $\sqrt{a_3 + a_4} \le \dfrac{2025 + (a_3 + a_4)}{2\sqrt{2025}}, \dots, \sqrt{a_{2023} + a_{2024}} \le \dfrac{2025 + (a_{2023} + a_{2024})}{2\sqrt{2025}}$.
Suy ra:
$$P \le \frac{1012\cdot 2025 + a_1 + a_2 + a_3 + \dots + a_{2024}}{2\sqrt{2025}} = \frac{1012\cdot 2025 + S}{2\sqrt{2025}} = \frac{1012\cdot 2025 + 1012\cdot 2025}{2\sqrt{2025}} = 1012\cdot\sqrt{2025}.$$
Đẳng thức xảy ra khi $a_1 + a_2 = a_3 + a_4 = \dots = a_{2023} + a_{2024} = 2025$.
Vậy $\max P = 1012\cdot\sqrt{2025}$ khi $a_1 + a_2 = a_3 + a_4 = \dots = a_{2023} + a_{2024} = 2025$.

---

**Bài 3.5.** *Cho $S_n = 1 + \dfrac{1}{1+2} + \dfrac{1}{1+2+3} + \dots + \dfrac{1}{1+2+3+\dots+n}$, với $n \in \mathbb{N}^*$. Tìm số hữu tỉ $a$ nhỏ nhất để $S_n < a, \forall n \in \mathbb{N}^*$.*

**Lời giải.** Với $k \in \mathbb{N}^*$ thì $\dfrac{1}{1+2+3+\dots+k} = \dfrac{2}{k(k+1)} = 2\left(\dfrac{1}{k} - \dfrac{1}{k+1}\right)$.
Thay lần lượt $k = 1, 2, 3, \dots, n$ ta được:
$$S_n = 2\cdot\left(\frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{n} - \frac{1}{n+1}\right) = 2\cdot\left(\frac{1}{1} - \frac{1}{n+1}\right) = 2 - \frac{2}{n+1} < 2.$$
Vậy $S_n < 2, \forall n \in \mathbb{N}^*$. Ta chứng minh $a = 2$ là số hữu tỉ nhỏ nhất để $S_n < a, \forall n \in \mathbb{N}^*$.
Thật vậy, giả sử tồn tại số hữu tỉ $b < 2$ sao cho $S_n < b, \forall n \in \mathbb{N}^*$. Khi đó:
$$S_n = 2 - \frac{2}{n+1} < b \Rightarrow 2 - b < \frac{2}{n+1}.$$
Do $b < 2 \Leftrightarrow 2 - b > 0$ suy ra $n + 1 < \dfrac{2}{2 - b}, \forall n \in \mathbb{N}^*$. Điều này không xảy ra khi ta chọn $n$ là số tự nhiên lớn hơn $\dfrac{2}{2 - b}$. Vậy số hữu tỉ cần tìm là $a = 2$.

### MỘT SỐ BÀI TOÁN TƯƠNG TỰ

1. a) Cho $A = \dfrac{1}{4}\cdot\dfrac{3}{6}\cdot\dfrac{5}{8}\cdots\dfrac{995}{998}\cdot\dfrac{997}{1000}$. Chứng minh rằng $A < \dfrac{1}{12900}$.
   b) Cho $S = \dfrac{2}{2^1} + \dfrac{3}{2^2} + \dfrac{4}{2^3} + \dots + \dfrac{n+1}{2^n} + \dots + \dfrac{2025}{2^{2024}}$. Chứng minh $S < 3$.

2. a) Cho $S = \dfrac{2024 + 2023}{2025 + 2024} + \dfrac{2024^2 + 2023^2}{2025^2 + 2024^2} + \dfrac{2024^3 + 2023^3}{2025^3 + 2024^3} + \dots + \dfrac{2024^{2025} + 2023^{2025}}{2025^{2025} + 2024^{2025}}$. Chứng minh $S < 2024$.
   b) Cho $A = 4043^2$; $B = \dfrac{(3^4 + 3^2 + 1)(5^4 + 5^2 + 1)\dots(2021^4 + 2021^2 + 1)}{(2^4 + 2^2 + 1)(4^4 + 4^2 + 1)\dots(2020^4 + 2020^2 + 1)}$. Chứng minh $A < 12B$.

3. a) Cho $a, n \in \mathbb{N}^*$. Chứng minh rằng $\dfrac{1}{a^2} - \dfrac{1}{a^4} + \dfrac{1}{a^6} - \dfrac{1}{a^8} + \dots + \dfrac{1}{a^{4n-2}} - \dfrac{1}{a^{4n}} < \dfrac{1}{a^2 + 1}$.
   b) Cho $n \in \mathbb{N}^*$ và $a > 1$. Chứng minh rằng $\dfrac{1}{a} + \dfrac{2}{a^2} + \dfrac{3}{a^3} + \dots + \dfrac{n}{a^n} < \dfrac{a}{(a - 1)^2}$.
   c) Dãy số $(a_n)$ được xác định như sau: $a_n = \dfrac{4n}{n^4 + 4}$ ($n \in \mathbb{N}^*$). Chứng minh rằng $a_1 + a_2 + a_3 + \dots + a_n < \dfrac{3}{2}$.

4. Cho $n \in \mathbb{N}^*$, chứng minh rằng:
$$1 + \frac{1}{\sqrt[3]{2}} + \frac{1}{\sqrt[3]{3}} + \dots + \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left[\sqrt[3]{(n+1)^2} - 1\right].$$

5. a) Chứng minh rằng tổng $A = \dfrac{n+1}{n^2+1} + \dfrac{n+1}{n^2+2} + \dfrac{n+1}{n^2+3} + \dots + \dfrac{n+1}{n^2+n}$ ($n \in \mathbb{N}, n > 1$) không phải là số nguyên.
   b) Chứng minh biểu thức $P = \dfrac{1}{\sqrt{1^3}} + \dfrac{1}{\sqrt{1^3 + 2^3}} + \dfrac{1}{\sqrt{1^3 + 2^3 + 3^3}} + \dots + \dfrac{1}{\sqrt{1^3 + 2^3 + 3^3 + \dots + 2024^3}}$ không phải là số tự nhiên.

6. Tìm số nguyên dương $k$ sao cho dãy số sau gồm toàn số nguyên: $a_1 = 1$, $a_{n+1} = 5a_n + \sqrt{ka_n^2 - 8}$ với mọi $n = 1; 2; 3; \dots$.

7. a) Tìm phần nguyên của $P$, biết rằng $P = \dfrac{1}{\sqrt{1} + \sqrt{2}} + \dfrac{1}{\sqrt{3} + \sqrt{4}} + \dfrac{1}{\sqrt{5} + \sqrt{6}} + \dots + \dfrac{1}{\sqrt{999} + \sqrt{1000}}$.
   b) Cho $P = \sqrt{1 + \dfrac{1}{2^2} + \dfrac{1}{3^2}} + \sqrt{1 + \dfrac{1}{3^2} + \dfrac{1}{4^2}} + \sqrt{1 + \dfrac{1}{4^2} + \dfrac{1}{5^2}} + \dots + \sqrt{1 + \dfrac{1}{n^2} + \dfrac{1}{(n+1)^2}}$ (với $n \in \mathbb{N}^*, n > 2$). Tìm phần nguyên của $P$.

8. Cho $A = \left(1 + \dfrac{1}{2025}\right)\left(1 + \dfrac{1}{2025^2}\right)\left(1 + \dfrac{1}{2025^3}\right)\dots\left(1 + \dfrac{1}{2025^n}\right)$ ($n \in \mathbb{N}^*$) và $B = \dfrac{2025^2 - 1}{2024^2 - 1}$. Chứng minh $A < B$.

9. Cho $n$ là số nguyên dương và kí hiệu $\text{Ư}(n) = \{d_1; d_2; d_3; \dots; d_m\}$ là tập hợp tất cả các ước số nguyên dương của $n$. Chứng minh rằng $d_1^2 + d_2^2 + d_3^2 + \dots + d_m^2 \le n^2\sqrt{n}$.
