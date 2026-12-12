---
layout: thtt_article
title: "Ứng dụng nguyên lý Dirichlet trong các bài toán cực trị"
issue: 532
order: 8
section: "Phương pháp giải toán"
authors: "Nguyễn Cửu Huy (Trường THPT Thái Phiên, Đà Nẵng)"
pages: "35–44"
permalink: /thtt/532/ung-dung-nguyen-ly-dirichlet-trong-cac-bai-toan-cuc-tri/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán" loading="lazy">
</figure>

Nguyên lí Dirichlet (Johann Peter Gustav Lejeune Dirichlet, 1805–1859, nhà toán học người Đức) hay còn gọi là nguyên lí những chiếc lồng nhốt các chú thỏ hoặc nguyên lí chuồng bồ câu, được Dirichlet phát biểu đầu tiên vào năm 1834 và nó có rất nhiều ứng dụng quan trọng trong hầu hết các lĩnh vực khác nhau của toán học, đặc biệt là trong lí thuyết số. Đây là công cụ rất hữu ích và không thể thiếu khi gặp những bài toán mà các phương pháp thông thường không mang lại hiệu quả. Lợi thế của nguyên lí Dirichlet là ta có thể chỉ ra sự tồn tại của một đối tượng mà không cần quan tâm đến tính chất của đối tượng đó, nhưng trong thực tế nhiều bài toán chỉ cần chỉ ra sự tồn tại là đủ rồi. Nguyên lí Dirichlet thực chất là một định lí về tập hữu hạn. Trong bài viết này, chúng tôi sử dụng nguyên lí Dirichlet như là một phương pháp giải toán liên quan đến việc tìm giá trị lớn nhất và giá trị nhỏ nhất trong các bài toán số học, số học – tổ hợp mà ít được đề cập tới nhiều trong các tài liệu bồi dưỡng học sinh giỏi.

## 1. Nguyên lí Dirichlet cơ bản

*Cho $k$ và $n$ là hai số nguyên dương bất kì. Nếu ít nhất $kn + 1$ đối tượng ($k \ge 1$ không nhất thiết hữu hạn) được phân bố trong số $n$ hộp, thì một trong số các hộp phải chứa ít nhất $k + 1$ đối tượng.*

**Chứng minh.** Nếu không có hộp nào chứa $k + 1$ hoặc nhiều hơn đối tượng, thì mọi hộp chứa nhiều nhất $k$ đối tượng. Điều này dẫn đến tổng số các đối tượng đặt trong $n$ hộp có nhiều nhất $kn$, mâu thuẫn.

Có nhiều cách phát biểu khác nhau về nguyên lí này, chẳng hạn:
- *Nếu nhốt $n + 1$ con thỏ vào $n$ chiếc lồng thì bao giờ cũng có một lồng chứa ít nhất hai con thỏ.*
- *Cho $S$ là tập không rỗng và giả sử $S_1, S_2, \ldots, S_n$ là một phân hoạch của $S$ (tức là $S_1 \cup S_2 \cup \cdots \cup S_n = S$ và $S_i \cap S_j = \varnothing$ với $i \ne j$). Nếu $a_1, a_2, \ldots, a_{n+1}$ là các phần tử phân biệt trong $S$ thì có một $k \in \{1, 2, \ldots, n\}$ sao cho ít nhất hai trong số các phần tử này là thuộc $S_k$.*

## 2. Nguyên lí Dirichlet mở rộng

**Nguyên lí Dirichlet thứ nhất.** *Nếu $m$ đối tượng được đặt trong $n$ hộp, thì ít nhất một hộp chứa $\left[\frac{m - 1}{n}\right] + 1$ hoặc nhiều hơn đối tượng, trong đó $[x]$ kí hiệu là số nguyên lớn nhất nhỏ hơn hoặc bằng $x$.*

**Chứng minh.** Ta chứng minh bằng phản chứng. Nếu mỗi hộp chứa nhiều nhất $\left[\frac{m - 1}{n}\right]$ đối tượng, thì tổng số các đối tượng sẽ nhiều nhất là $n\left[\frac{m - 1}{n}\right] \le n\cdot\frac{m - 1}{n} = m - 1$. Điều này mâu thuẫn vì ban đầu số đối tượng có tất cả là $m$.

**Hệ quả 1.** *Giả sử $m_1, m_2, \ldots, m_n$ là $n$ số nguyên dương. Nếu $m_1 + m_2 + \cdots + m_n + 1$ đối tượng được đặt trong $n$ hộp, thì hộp thứ nhất chứa ít nhất $m_1 + 1$ đối tượng, hoặc hộp thứ hai chứa ít nhất $m_2 + 1$ đối tượng, $\ldots$, hoặc hộp thứ $n$ chứa ít nhất $m_n + 1$ đối tượng.*

**Chứng minh.** Phản chứng: nếu hộp thứ $i$ chứa nhiều nhất $m_i$ đối tượng ($\forall i = 1, \ldots, n$) thì tổng số đối tượng nhiều nhất là $m_1 + m_2 + \cdots + m_n$, mâu thuẫn.

**Nguyên lí Dirichlet thứ hai.** *Nếu $m$ đối tượng được đặt trong $n$ hộp, thì ít nhất một hộp chứa $\left[\frac{m}{n}\right]$ hoặc ít hơn đối tượng.*

**Chứng minh.** Phản chứng: nếu mỗi hộp đều chứa nhiều hơn $\left[\frac{m}{n}\right]$ đối tượng, tức là chứa ít nhất $\left[\frac{m}{n}\right] + 1$ đối tượng, thì tổng số các đối tượng sẽ ít nhất là $n\!\left(\left[\frac{m}{n}\right] + 1\right) > n\cdot\frac{m}{n} = m$, vô lí.

**Hệ quả 2.** *Giả sử $m_1, m_2, \ldots, m_n$ là $n$ số nguyên dương. Nếu $m_1 + m_2 + \cdots + m_n - 1$ đối tượng được đặt trong $n$ hộp, thì hộp thứ nhất chứa nhiều nhất $m_1 - 1$ đối tượng, hoặc hộp thứ hai chứa nhiều nhất $m_2 - 1$ đối tượng, $\ldots$, hoặc hộp thứ $n$ chứa nhiều nhất $m_n - 1$ đối tượng.*

**Các bước giải bài toán bằng nguyên lí Dirichlet:**
- *Bước 1:* Tìm hiểu đề bài, xác định hai đối tượng của bài toán. Số lượng mỗi đối tượng trong giả thiết là các số nguyên dương.
- *Bước 2:* Xây dựng thuật giải: Phân chia các đối tượng trong giả thiết thành hai tập hợp $\{A\}, \{B\}$; xác định và so sánh số phần tử của mỗi tập, tập có số phần tử lớn hơn được chọn làm "thỏ", tập kia làm "lồng".

## 3. Một số thí dụ

**Thí dụ 3.1.** *Cho $S = \{1, 2, \ldots, 2021\}$. Tìm số nguyên dương lớn nhất $n$ sao cho có một tập con $A$ gồm $n$ phần tử của $S$ có tính chất: Tổng của bất kì hai số trong $A$ là không chia hết cho hiệu của chúng.*

**Lời giải.** Giả sử $M = \{3k + 1 \mid k = 0, 1, \ldots, 673\}$, thì $M \subset S,\ M \ne S$ và $\lvert M \rvert = 674$. Vì hiệu của bất kì hai số thuộc $M$ là một bội của $3$ và tổng của bất kì hai số thuộc $M$ không là bội của $3$ nên tổng của bất kì hai số trong $M$ không chia hết cho hiệu của chúng. Vì vậy giá trị lớn nhất cần tìm không nhỏ hơn $674$.

Tiếp theo, phân hoạch $S$ thành $674$ tập con: $\{1, 2, 3\}, \{4, 5, 6\}, \{7, 8, 9\}, \ldots, \{2017, 2018, 2019\}, \{2020, 2021\}$. Lấy bất kì $675$ số từ $S$, theo nguyên lí Dirichlet có ít nhất $\left[\frac{675 - 1}{674}\right] + 1 = 2$ số $a > b$ thuộc cùng một tập con, suy ra $a - b \le 2$. Nếu $a - b = 1$ thì $(a + b) \vdots (a - b)$; nếu $a - b = 2$ thì $a, b$ cùng tính chẵn lẻ nên $a + b$ chẵn, suy ra $(a + b) \vdots (a - b)$. Vậy số nguyên dương lớn nhất cần tìm là $674$.

**Thí dụ 3.2.** *Cho $S = \{1, 2, 3, \ldots, 280\}$. Tìm số tự nhiên $n$ nhỏ nhất sao cho mọi tập hợp con gồm $n$ phần tử của $S$ đều chứa $5$ số đôi một nguyên tố cùng nhau.*

**Lời giải.** Đặt $A_1 = \{k \in S : 2 \mid k\},\ A_2 = \{k \in S : 3 \mid k\},\ A_3 = \{k \in S : 5 \mid k\},\ A_4 = \{k \in S : 7 \mid k\}$ và $A = A_1 \cup A_2 \cup A_3 \cup A_4$. Ta có:
- $\lvert A_1 \rvert = 140,\ \lvert A_2 \rvert = 93,\ \lvert A_3 \rvert = 56,\ \lvert A_4 \rvert = 40$;
- $\lvert A_1 \cap A_2 \rvert = 46,\ \lvert A_1 \cap A_3 \rvert = 28,\ \lvert A_1 \cap A_4 \rvert = 20,\ \lvert A_2 \cap A_3 \rvert = 18,\ \lvert A_2 \cap A_4 \rvert = 13,\ \lvert A_3 \cap A_4 \rvert = 8$;
- $\lvert A_1 \cap A_2 \cap A_3 \rvert = 9,\ \lvert A_1 \cap A_2 \cap A_4 \rvert = 6,\ \lvert A_1 \cap A_3 \cap A_4 \rvert = 4,\ \lvert A_2 \cap A_3 \cap A_4 \rvert = 2$;
- $\lvert A_1 \cap A_2 \cap A_3 \cap A_4 \rvert = 1$.

Do đó $\lvert A \rvert = (140 + 93 + 56 + 40) - (46 + 28 + 20 + 18 + 13 + 8) + (9 + 6 + 4 + 2) - 1 = 216$. Với $5$ số tùy ý của $A$, luôn có ít nhất $2$ số cùng thuộc một tập $A_i$ ($1 \le i \le 4$) nên không nguyên tố cùng nhau. Do vậy $n > 216$. Ta chứng minh $n = 217$ thỏa mãn.

Đặt $B_1 = A \setminus \{2, 3, 5, 7\},\ B_2 = \{11^2, 11\cdot 13, 11\cdot 17, 11\cdot 19, 11\cdot 23, 13^2, 13\cdot 17, 13\cdot 19\},\ P = S \setminus (B_1 \cup B_2)$. Ta có $\lvert P \rvert = 60$ ($P$ chứa $1$ và tất cả các số nguyên tố trong $S$). Xét tập $T \subset S$ gồm $217$ số. Nếu $\lvert T \cap P \rvert \ge 5$ ta có ngay đpcm. Nếu $\lvert T \cap P \rvert \le 4$ thì $\lvert T \cap (S \setminus P) \rvert \ge 213$, tức là trong $220$ hợp số của $S \setminus P$ có nhiều nhất $7$ số không thuộc $T$. Xét $8$ tập rời nhau gồm các phần tử đôi một nguyên tố cùng nhau trong $S \setminus P$:
$$
\begin{aligned}
M_1 &= \{2\cdot 23, 3\cdot 19, 5\cdot 17, 7\cdot 13, 11\cdot 11\}, & M_5 &= \{2\cdot 41, 3\cdot 37, 5\cdot 31, 7\cdot 29, 11\cdot 23\}, \\
M_2 &= \{2\cdot 29, 3\cdot 23, 5\cdot 19, 7\cdot 17, 11\cdot 13\}, & M_6 &= \{2\cdot 43, 3\cdot 41, 5\cdot 37, 7\cdot 31, 13\cdot 17\}, \\
M_3 &= \{2\cdot 31, 3\cdot 29, 5\cdot 23, 7\cdot 19, 11\cdot 17\}, & M_7 &= \{2\cdot 47, 3\cdot 43, 5\cdot 41, 7\cdot 37, 13\cdot 19\}, \\
M_4 &= \{2\cdot 37, 3\cdot 31, 5\cdot 29, 7\cdot 23, 11\cdot 19\}, & M_8 &= \{2^2, 3^2, 5^2, 7^2, 13^2\}.
\end{aligned}
$$
Theo nguyên lí Dirichlet, tồn tại ít nhất một chỉ số $i_0$ ($1 \le i_0 \le 8$) sao cho $M_{i_0} \subset T$. Ta được đpcm.

**Thí dụ 3.3.** *Tìm số nguyên dương nhỏ nhất $k$ sao cho trong tập con bất kì của $\{1, 2, \ldots, 16\}$ với $k$ phần tử, có hai số phân biệt $a, b$ để $a^2 + b^2$ là số nguyên tố.*

**Lời giải.** Tập con $S = \{2, 4, 6, \ldots, 16\}$ gồm $8$ số chẵn không thỏa mãn vì $a^2 + b^2$ luôn là hợp số, nên $k > 8$. Mặt khác, ta phân hoạch $M = \{1, 2, \ldots, 16\}$ thành $8$ cặp mà tổng bình phương mỗi cặp là số nguyên tố:
$$M = \{1, 4\} \cup \{2, 3\} \cup \{5, 8\} \cup \{6, 11\} \cup \{7, 10\} \cup \{9, 16\} \cup \{12, 13\} \cup \{14, 15\}.$$
Theo nguyên lí Dirichlet, trong bất kì $9$ phần tử của $M$ luôn có hai phần tử thuộc cùng một cặp. Vậy $k = 9$.

**Thí dụ 3.4.** *Tìm số các phần tử lớn nhất của một tập con $L$ của $\{1, 2, 3, \ldots, 2023\}$ sao cho hiệu của bất kì hai phần tử phân biệt của $L$ là không bằng $4$.*

**Lời giải.** Đặt $A = \{1, 2, \ldots, 2023\}$ và chia theo modulo $4$ thành $L_i = \{n \in A : n \equiv i \pmod{4}\}$ ($i = 0, 1, 2, 3$). Trong $L_1, L_2, L_3$ mỗi tập có $506$ số, còn $L_0$ có $505$ số. Với $L_1$, chia thành $253$ cặp $(1, 5), (9, 13), (17, 21), \ldots, (2017, 2021)$. Theo nguyên lí Dirichlet, $L$ chứa tối đa $253$ phần tử của $L_1$ (đạt được với $\{1, 9, 17, \ldots, 2017\}$). Tương tự $L$ chứa tối đa $253$ phần tử từ mỗi tập $L_2, L_3, L_0$. Vậy $\lvert L \rvert_{\max} = 4\cdot 253 = 1012$.

**Thí dụ 3.5.** *Tìm số nguyên dương nhỏ nhất $m$ sao cho với bất kì tập con $m$-phần tử $W$ của $X = \{1, 2, \ldots, 2001\}$, có hai phần tử $u$ và $v$ (không nhất thiết phân biệt) trong $W$ mà $u + v = 2^n$ với số nguyên dương $n$ nào đó.*

**Lời giải.** Số nhỏ nhất cần tìm là $m = 999$. Ta chia $X$ thành các tập đơn chứa lũy thừa của $2$ và các tập đôi $\{u, v\}$ có $u + v = 2^n$:
- $u + v = 2048$: $\{2001, 47\}, \{2000, 48\}, \ldots, \{1025, 1023\}$ và tập đơn $\{1024\}$;
- $u + v = 64$: $\{46, 18\}, \{45, 19\}, \ldots, \{33, 31\}$ và tập đơn $\{32\}$;
- $u + v = 32$: $\{17, 15\}$ và tập đơn $\{16\}$;
- $u + v = 16$: $\{14, 2\}, \{13, 3\}, \ldots, \{9, 7\}$ và các tập đơn $\{8\}, \{1\}$.

Có $5$ tập đơn ($1, 8, 16, 32, 1024$) và $\frac{2001 - 5}{2} = 998$ tập đôi. Xét $W \subset X$ với $\lvert W \rvert = 999$: nếu $W$ chứa một phần tử thuộc tập đơn thì $u = v$ có $u + v = 2^n$; nếu không thì theo nguyên lí Dirichlet, $W$ chứa cả hai phần tử của ít nhất một tập đôi.

Ngược lại, chọn phần tử lớn nhất của mỗi tập đôi để lập tập $S = S_3 \cup S_4 \cup S_5 \cup S_{10}$ gồm $998$ phần tử, với $S_3 = \{9, \ldots, 14\},\ S_4 = \{17\},\ S_5 = \{33, \ldots, 46\},\ S_{10} = \{1025, \ldots, 2001\}$. Nếu $u \in S_j, v \in S_k$ ($j < k$) thì $2^k < u + v < 2^{k+1}$; nếu $j = k$ thì $2^{k+1} < u + v < 2^{k+2}$. Do đó không có hai phần tử nào của $S$ có tổng là lũy thừa của $2$.

**Thí dụ 3.6.** *Cho tập $X$ gồm $56$ phần tử. Tìm số nguyên dương nhỏ nhất $n$ sao cho với bất kì $15$ tập con của $X$, nếu hợp của mỗi $7$ tập trong số $15$ tập con này chứa ít nhất $n$ phần tử, thì tồn tại $3$ trong số $15$ tập con mà giao là khác rỗng.*

**Lời giải.** Giá trị nhỏ nhất là $n = 41$.
- *Chứng minh $n = 41$ thỏa mãn:* Giả sử phản chứng tồn tại $15$ tập con thỏa mãn điều kiện hợp $7$ tập có ít nhất $41$ phần tử nhưng không có $3$ tập nào có giao khác rỗng. Có thể giả sử mỗi phần tử của $X$ thuộc đúng $2$ trong $15$ tập con. Theo nguyên lí Dirichlet, tồn tại tập $A$ có $\lvert A \rvert \ge \left[\frac{2\cdot 56 - 1}{15}\right] + 1 = 8$. Gọi $14$ tập còn lại là $A_1, \ldots, A_{14}$. Đặt $y = \sum_{\lvert I \rvert = 7} \left\lvert \bigcup_{i \in I} A_i \right\rvert$. Mỗi $a \notin A$ được đếm $C_{14}^7 - C_{12}^7$ lần; mỗi $a \in A$ được đếm $C_{14}^7 - C_{13}^7$ lần. Suy ra:
$$41 C_{14}^7 \le y \le (56 - \lvert A \rvert)(C_{14}^7 - C_{12}^7) + \lvert A \rvert(C_{14}^7 - C_{13}^7) \le 56(C_{14}^7 - C_{12}^7) - 8(C_{13}^7 - C_{12}^7),$$
tức là $140712 \le 140448$, mâu thuẫn.
- *Chứng minh $n \ge 41$:* Với $X = \{1, 2, \ldots, 56\}$, xét $7$ tập $A_i = \{i + 7k \mid 0 \le k \le 7\}$ ($i = 1, \ldots, 7$) và $8$ tập $B_j = \{j + 8k \mid 0 \le k \le 6\}$ ($j = 1, \ldots, 8$). Giao của $3$ tập bất kì là rỗng, còn hợp của $s$ tập $A$ và $t$ tập $B$ ($s + t = 7$) có kích thước $8s + 7t - st = (s - 3)^2 + 40 \ge 40$. Vậy $n = 41$.

**Thí dụ 3.7.** *Kí hiệu $S(n)$ là tổng tất cả các chữ số của một số nguyên dương $n$ trong hệ cơ số $10$. Tìm giá trị nhỏ nhất có thể có của $S(m)$, trong đó $m$ là bội dương của $2003$.*

**Lời giải.**
- *Nhận xét 1:* Số nguyên dương nhỏ nhất $m$ thỏa mãn $10^m \equiv 1 \pmod{2003}$ là $1001$ (vì $1001 = 7\cdot 11\cdot 13$, $10^{1001} \equiv 1 \pmod{2003}$ và kiểm tra trực tiếp các ước thực sự $1, 7, 11, 13, 77, 91, 143$ đều không thỏa mãn).
- *Nhận xét 2:* Không tồn tại bội dương của $2003$ dạng $10^k + 1$ (vì $10^{2k} \equiv 1 \Rightarrow 1001 \mid 2k \Rightarrow 1001 \mid k \Rightarrow 10^k \equiv 1 \pmod{2003}$, mâu thuẫn).
- *Nhận xét 3:* Tồn tại bội dương của $2003$ dạng $10^k + 10^h + 1$. Thật vậy, xét $2002$ số dư $a_k \equiv 10^k,\ b_k \equiv -10^k - 1 \pmod{2003}$ ($k = 1, \ldots, 1001$). Theo Nhận xét 2, tất cả chúng thuộc $\{1, 2, \ldots, 2001\}$. Theo nguyên lí Dirichlet, có hai số bằng nhau; vì $a_i \ne a_j$ và $b_i \ne b_j$ ($i \ne j$), suy ra $a_k = b_h$, tức $10^k + 10^h + 1 \equiv 0 \pmod{2003}$.

Do $m$ không có dạng $10^k$ hay $2\cdot 10^k$ nên $S(m) \ge 3$, và theo Nhận xét 3 giá trị nhỏ nhất là $S(m) = 3$.

**Thí dụ 3.8.** *Cho tập $X = \{1, 2, 3, \ldots, 15\}$. Ký hiệu $M$ là tập con của $X$ thỏa mãn điều kiện: Tích $3$ phần tử bất kì của $M$ đều không phải là số chính phương. Hãy tìm số phần tử lớn nhất của tập $M$.*

**Lời giải.** Gọi bộ ba có tích là số chính phương là *bộ xấu*. Chia $X$ thành $5$ tập rời nhau:
$$M_1 = \{1, 4, 9\},\ M_2 = \{2, 6, 12\},\ M_3 = \{3, 5, 15\},\ M_4 = \{7, 8, 14\},\ N = \{10, 11, 13\}.$$
Mỗi $M_i$ là một bộ xấu nên $\lvert M \rvert \le 11$. Nếu $\lvert M \rvert = 11$ thì $N \subset M$ và mỗi $M_i$ có đúng $2$ phần tử thuộc $M$ (1). Do $10 \in M$ nên $\{2, 5\}$ và $\{6, 15\}$ không thể nằm trong $M$ (vì $\{2, 5, 10\}$ và $\{6, 10, 15\}$ là bộ xấu). Nếu $3$ hoặc $12$ không thuộc $M$ thì từ (1) có $3$ trong $4$ số $2, 6, 5, 15$ thuộc $M$, theo Dirichlet chứa $\{2, 5\}$ hoặc $\{6, 15\}$, mâu thuẫn. Nếu cả $3$ và $12$ thuộc $M$ thì do $\{3, 12\} \subset M$ nên $1, 4, 9$ không thể cùng có $2$ phần tử thuộc $M$ (vì $3\cdot 12 = 36$ là số chính phương, kết hợp với $1, 4, 9$ tạo bộ xấu), mâu thuẫn. Vậy $\lvert M \rvert \le 10$. Tập $M = \{1, 4, 5, 6, 7, 10, 11, 12, 13, 14\}$ thỏa mãn nên $\lvert M \rvert_{\max} = 10$.

**Thí dụ 3.9.** *Cho $5$ số nguyên phân biệt, xét $10$ hiệu được tạo bởi các cặp của các số này. Tìm số nguyên lớn nhất có thể có để chia hết tích của $10$ hiệu này, bất kể $5$ số nguyên đã cho ban đầu.*

**Lời giải.** Với $1, 2, 3, 4, 5$, tích $10$ hiệu bằng $1^4 \cdot 2^3 \cdot 3^2 \cdot 4 = 288$. Ta chứng minh $P \vdots 288 = 2^5 \cdot 3^2$ với mọi $a, b, c, d, e$:
- *Chia hết cho $2^5$:* Theo Dirichlet, có ít nhất $3$ số (giả sử $a, b, c$) đồng dư mod $2$, và trong $3$ số này có ít nhất $2$ số (giả sử $a, b$) đồng dư mod $4$, nên $\lvert a - b \rvert\cdot \lvert a - c \rvert\cdot \lvert b - c \rvert$ chia hết cho $2^4$. Với $d, e$: nếu $d \equiv e \pmod{2}$ thì $2 \mid \lvert d - e \rvert$; ngược lại một trong hai số (giả sử $d$) đồng dư với $a$ mod $2$ nên $2 \mid \lvert a - d \rvert$. Suy ra $2^5 \mid P$.
- *Chia hết cho $3^2$:* Theo Dirichlet, có ít nhất $2$ số ($a, b$) đồng dư mod $3$, cho một nhân tử $3$. Nếu $3$ số còn lại phân biệt mod $3$ thì một trong chúng ($c$) đồng dư với $a$ mod $3$, cho thêm nhân tử $3$; ngược lại có $2$ số ($c, d$) đồng dư mod $3$, cũng cho thêm nhân tử $3$. Suy ra $3^2 \mid P$.

Vậy số nguyên lớn nhất cần tìm là $288$.

**Thí dụ 3.10.** *Cho tập $M$ gồm $2003$ số nguyên dương phân biệt sao cho không có số nào trong chúng có ước nguyên tố lớn hơn $23$. Chứng minh rằng $M$ chứa ít nhất một tập hợp con gồm $4$ phần tử mà tích của $4$ phần tử này là lũy thừa bậc $4$ của một số nguyên.*

**Lời giải.** Có $9$ số nguyên tố không vượt quá $23$ là $p_1 = 2, p_2 = 3, \ldots, p_9 = 23$. Gán mỗi $k = p_1^{k_1}\cdots p_9^{k_9} \in M$ với vectơ nhị phân $(x_1, \ldots, x_9) \in \{0, 1\}^9$ biểu thị tính chẵn lẻ của $k_i$ (có $2^9 = 512$ vectơ). Theo Dirichlet, cứ còn nhiều hơn $2^9$ phần tử thì chọn được một cặp $(a_i, b_i)$ cùng vectơ nên $a_i b_i = c_i^2$. Vì $2003 - 2(2^9 + 1) = 977 > 2^9 + 1$, ta rút ra được $2^9 + 1$ cặp rời nhau $(a_i, b_i)$ với $c_i = \sqrt{a_i b_i}$ chỉ chứa các ước nguyên tố $p_1, \ldots, p_9$. Áp dụng Dirichlet lần nữa cho $2^9 + 1$ số $c_i$, tồn tại $c_i c_j = d^2$, suy ra $a_i b_i a_j b_j = c_i^2 c_j^2 = d^4$.

**Thí dụ 3.11.** *Ta nói rằng một tập các số nguyên dương $S$ được gọi là tốt nếu có một hàm $f : \mathbb{N} \to S$ sao cho không có số nguyên $k$ với $2 \le k \le 2017$ có thể được viết thành $\frac{xf(x)}{yf(y)}$. Tìm số nguyên dương $n$ nhỏ nhất sao cho $S = \{1, 2017, 2017^2, \ldots, 2017^n\}$ là tốt, hoặc chứng minh rằng không tồn tại số nguyên như vậy.*

**Lời giải.** Giá trị nhỏ nhất là $n = 10$.
- Nếu $n \le 9$ thì $\lvert S \rvert = n + 1 \le 10$. Theo Dirichlet, trong $11$ số $1, 2, 2^2, \ldots, 2^{10}$ có hai số $2^i, 2^j$ ($i < j$) cùng ảnh qua $f$, khi đó $\frac{2^j f(2^j)}{2^i f(2^i)} = 2^{j-i} \in [2, 1024]$, không thỏa mãn.
- Với $n = 10$: gọi $g(k)$ là tổng số mũ các thừa số nguyên tố của $k$. Ta có $g(1) = 0$ và số nhỏ nhất có $g(k) \ge 11$ là $2^{11} = 2048 > 2017$, nên $1 \le g(k) \le 10$ với mọi $2 \le k \le 2017$. Vì $g(2017^k) = k$ ($k = 0, 1, \ldots, 10$) lập thành hệ thặng dư đầy đủ mod $11$, với mỗi $x$ ta chọn $f(x) \in S$ sao cho $g(x) + g(f(x)) \equiv 0 \pmod{11}$. Khi đó nếu $yf(y) \mid xf(x)$ thì $g\!\left(\frac{xf(x)}{yf(y)}\right) \equiv 0 \pmod{11}$, nên thương này không thể nằm trong $[2, 2017]$.

**Thí dụ 3.12.** *Cho $n$ và $r$ là hai số nguyên dương. Tìm số nguyên dương nhỏ nhất $m$ thỏa mãn điều kiện sau: với mỗi cách phân tập $\{1, 2, \ldots, m\}$ thành $r$ tập con $A_1, A_2, \ldots, A_r$ ($A_i \cap A_j = \varnothing,\ i \ne j$), tồn tại hai số $a$ và $b$ trong một tập con $A_i$ ($1 \le i \le r$) sao cho $1 < \frac{a}{b} \le 1 + \frac{1}{n}$.*

**Lời giải.** Giá trị nhỏ nhất là $m_0 = nr + r$.
- Nếu $m < nr + r$, phân hoạch theo lớp đồng dư mod $r$: $A_j = \{i \le m \mid i \equiv j \pmod{r}\}$. Với mọi $a > b$ cùng thuộc $A_j$, ta có $a - b \ge r$ và $b \le m - r < nr$, nên $\frac{a}{b} = 1 + \frac{a - b}{b} > 1 + \frac{r}{nr} = 1 + \frac{1}{n}$.
- Với $m = nr + r$: xét $r + 1$ số $nr, nr + 1, \ldots, nr + r$. Theo Dirichlet, tồn tại $a > b$ cùng thuộc một tập con, khi đó $a - b \le r$ và $b \ge nr$ nên $1 < \frac{a}{b} \le 1 + \frac{r}{nr} = 1 + \frac{1}{n}$.

**Thí dụ 3.13.** *Cho $n > 1$ là một số nguyên, $k$ là số các nhân tử nguyên tố phân biệt của $n$. Chứng minh rằng tồn tại một số nguyên $a$ với $1 < a < \frac{n}{k} + 1$ sao cho $n \mid (a^2 - a)$.*

**Lời giải.** Giả sử $n = p_1^{\alpha_1}\cdots p_k^{\alpha_k}$. Theo định lí Trung Hoa, với mỗi $i$ tồn tại duy nhất $x_i \pmod{n}$ sao cho $x_i \equiv 1 \pmod{p_i^{\alpha_i}}$ và $x_i \equiv 0 \pmod{p_j^{\alpha_j}}$ ($j \ne i$). Mọi tổng $S(A) = \sum_{x_i \in A} x_i$ đều thỏa mãn $S(A)(S(A) - 1) \equiv 0 \pmod{n}$, và $S(A) \equiv 0, 1 \pmod{n}$ khi và chỉ khi $A = \varnothing$ hoặc $A = \{x_1, \ldots, x_k\}$ (*).

Đặt $S_0 = n$ và $S_r \in [1, n]$ là phần dư của $x_1 + \cdots + x_r \pmod{n}$ ($r = 1, \ldots, k$; riêng $S_k = 1$). Vì có $k + 1$ số $S_0, \ldots, S_k \in [1, n]$, chia $(0, n]$ thành $k$ khoảng $\left(\frac{jn}{k}, \frac{(j+1)n}{k}\right]$ ($0 \le j \le k - 1$): theo Dirichlet, có $0 \le l < m \le k$ (không đồng thời $l = 0, m = k$) sao cho $\lvert S_l - S_m \rvert < \frac{n}{k}$. Đặt $y_1 = S_1,\ y_r = S_r - S_{r-1}$ thì $y_r \equiv x_r \pmod{n}$:
- Nếu $S_m - S_l > 1$: chọn $a = S_m - S_l \in \left(1, \frac{n}{k}\right)$;
- $S_m - S_l = 1$ hoặc $0$: mâu thuẫn với (*);
- Nếu $S_m - S_l < 0$: chọn $a = 1 - (S_m - S_l) \in \left(1, 1 + \frac{n}{k}\right)$.

Trong mọi trường hợp đều có $a$ thỏa mãn $a^2 - a \equiv 0 \pmod{n}$.

**Thí dụ 3.14.** *Cho $S = \{1, 2, 3, 4, \ldots, 100000\}$. Tìm giá trị lớn nhất của $k$ sao cho bất kì tập con $A$ của $S$ với $\lvert A \rvert = 2021$ chứa hai số phân biệt $a$ và $b$ mà $\lvert a - b \rvert \le k$.*

**Lời giải.** Phân hoạch $S$ thành $2000$ tập con $S_i = \{50i - 49, 50i - 48, \ldots, 50i\}$ ($i = 1, \ldots, 2000$). Với mọi $A \subset S,\ \lvert A \rvert = 2021$, theo Dirichlet tồn tại $S_i$ chứa ít nhất $2$ phần tử $a, b \in A$, suy ra $\lvert a - b \rvert \le 49$. Mặt khác, tập $A = \{49j + 1 \mid j = 0, 1, \ldots, 2020\} = \{1, 50, 99, \ldots, 98981\} \subset S$ có $2021$ phần tử và $\lvert a - b \rvert \ge 49$ với mọi $a \ne b \in A$. Vậy $k = 49$.

**Thí dụ 3.15.** *Xét tập $M = \{1, 2, 3, \ldots, 9, 10\}$ và $A_1, A_2, \ldots, A_n$ là dãy các tập con khác rỗng và phân biệt của $M$ sao cho $\lvert A_i \cap A_j \rvert \le 3$ với mọi $i \ne j$. Hãy tìm giá trị lớn nhất của $n$.*

**Lời giải.** Để $n$ lớn nhất, dãy phải chứa tất cả $C_{10}^1 + C_{10}^2 + C_{10}^3 = 175$ tập con khác rỗng có không quá $3$ phần tử. Gọi $B_1, \ldots, B_m$ là các tập con còn lại ($\lvert B_i \rvert \ge 4$). Trích từ mỗi $B_i$ một tập con $4$ phần tử; nếu $m > C_{10}^4$ thì theo Dirichlet có hai tập $B_i, B_j$ trùng nhau trên một tập con $4$ phần tử, suy ra $\lvert B_i \cap B_j \rvert \ge 4$, vô lí. Vậy $m \le C_{10}^4 = 210$ (đạt được khi lấy tất cả $C_{10}^4$ tập con $4$ phần tử). Do đó $n_{\max} = 175 + 210 = 385$. Tổng quát khi thay $10$ bởi $n$ và $3$ bởi $k < n$, kết quả là $C_n^1 + C_n^2 + \cdots + C_n^{k+1}$.

**Thí dụ 3.16.** *Cho $A$ và $B$ là hai tập con của $\{1, 2, 3, \ldots, 100\}$ thỏa mãn $\lvert A \rvert = \lvert B \rvert$ và $A \cap B = \varnothing$. Nếu $n \in A$ luôn kéo theo $2n + 2 \in B$. Tìm giá trị lớn nhất của $\lvert A \cup B \rvert$.*

**Lời giải.** Ta chứng minh $\lvert A \cup B \rvert \le 66$, tương đương $\lvert A \rvert \le 33$. Rõ ràng $A \subset \{1, 2, \ldots, 49\}$. Phân hoạch $\{1, 2, \ldots, 49\}$ thành $33$ tập con:
- $\{1, 4\}, \{3, 8\}, \{5, 12\}, \ldots, \{23, 48\}$: $12$ cặp dạng $\{n, 2n + 2\}$;
- $\{2, 6\}, \{10, 22\}, \{14, 30\}, \{18, 38\}$: $4$ cặp dạng $\{n, 2n + 2\}$;
- $\{25\}, \{27\}, \{29\}, \ldots, \{49\}$: $13$ tập đơn;
- $\{26\}, \{34\}, \{42\}, \{46\}$: $4$ tập đơn.

Nếu $\lvert A \rvert \ge 34$ thì theo Dirichlet, $A$ chứa cả hai phần tử của một cặp $\{n, 2n + 2\}$, suy ra $2n + 2 \in A \cap B$, vô lí. Dấu bằng đạt được với $A = \{1, 3, 5, \ldots, 23, 2, 10, 14, 18, 25, 27, \ldots, 49, 26, 34, 42, 46\}$ và $B = \{2n + 2 \mid n \in A\}$, khi đó $\lvert A \cup B \rvert = 66$.

## 4. Các bài toán tự luyện

1. Cho $x_1, x_2, \ldots, x_5$ là các số thực. Tìm số nguyên dương lớn nhất $n$ có tính chất sau: nếu $n$ tổng phân biệt nào đó có dạng $x_p + x_q + x_r$ (với $1 \le p < q < r \le 5$) là bằng $0$, thì $x_1 = x_2 = \cdots = x_5 = 0$.
2. Cho $m$ là một số nguyên cố định lớn hơn $1$. Dãy $x_0, x_1, x_2, \ldots$ được xác định như sau: $x_i = 2^i$ nếu $0 \le i \le m - 1$; $x_i = \sum_{j=1}^m x_{i-j}$ nếu $i \ge m$. Tìm số lớn nhất $k$ để dãy chứa $k$ số hạng liên tiếp chia hết cho $m$.
3. Cho $k$ là một số nguyên dương. Tìm giá trị nhỏ nhất của $n$ sao cho trong số bất kì $n$ số nguyên dương tồn tại hai số mà tổng hoặc hiệu là chia hết cho $2k$.
4. Cho $M$ là tập con của $S = \{1, 2, \ldots, 2000\}$ sao cho hiệu của bất kì hai số của $M$ không phải là $5$ cũng không phải là $8$. Hỏi tập $M$ có nhiều nhất bao nhiêu phần tử?
5. Giả sử xóa $n$ số trong tập $S = \{1, 2, \ldots, 2005\}$ sao cho trong số các số còn lại, không có số nào bằng tích của hai số kia. Tìm số nguyên dương nhỏ nhất $n$ có tính chất nói trên.
6. Ta gọi tổng của một tập hợp các số là tổng các phần tử của nó. Cho $S$ là một tập hợp các số nguyên dương, không lớn hơn $15$. Giả sử không có hai tập con rời nhau của $S$ có tổng bằng nhau. Tổng lớn nhất mà một tập $S$ với tính chất đã cho có thể có là bao nhiêu?
7. Chứng minh rằng với mọi tập $X = \{x_1, x_2, \ldots, x_n\}$ gồm $n$ số thực, tồn tại một tập con khác rỗng $S$ của $X$ và một số nguyên $m$ sao cho $\left\lvert m + \sum_{s \in S} s \right\rvert \le \frac{1}{n + 1}$.
8. Với số nguyên $k, n \ge 1$, ta ký hiệu $A_k(n)$ cho số các số nguyên dương không vượt quá $n$ và chia hết cho ít nhất một trong $k$ số nguyên tố đầu tiên; ký hiệu $B_k(n)$ cho số nguyên dương lớn nhất $t$ để tồn tại một tập gồm $t$ số nguyên dương không vượt $n$ sao cho trong tập đó không thể chọn ra $k + 1$ số nguyên dương nguyên tố cùng nhau từng đôi một. Chứng minh rằng $B_k(n) \ge A_k(n)$.
