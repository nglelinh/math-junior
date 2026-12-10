---
layout: thtt_article
title: "Hệ thặng dư đầy đủ và một số bài toán ứng dụng"
slug: "10-he-thang-du-day-du-va-mot-so-bai-toan-ung-dung"
section: "Phương pháp giải toán"
author: "Nguyễn Cửu Huy (Hiệu trưởng Trường THPT Thái Phiên, Đà Nẵng)"
issue: 501
month: 3
year: 2019
magazine_pages: "29–36"
lang: vi
permalink: /thtt/501/10-he-thang-du-day-du-va-mot-so-bai-toan-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

### 1. Đặt vấn đề

Ngạn ngữ Pháp có câu: *"Toán học là vua của các khoa học nhưng Số học là Nữ hoàng"*, điều này nói lên tầm quan trọng của Số học trong đời sống hằng ngày và trong khoa học. Trong các kì thi chọn học sinh giỏi các cấp, các bài toán về Số học thường đóng vai trò quan trọng. Trong bài viết này, chúng tôi trình bày các định lí cơ bản về hệ thặng dư đầy đủ, hệ thặng dư rút gọn và việc áp dụng để giải một số bài toán Số học.

### 2. Cơ sở lí thuyết

**Định nghĩa 2.1.** Cho $a$ là một số nguyên, $m$ là số nguyên dương. Tập $\overline{a} = \{x \in \mathbb{Z} \mid x \equiv a \pmod m\}$ gồm tất cả các số nguyên đồng dư với $a$ modulo $m$ được gọi là một lớp thặng dư (hoặc lớp đồng dư) modulo $m$.

**Định lí 2.2.** Với $m \in \mathbb{Z}^+$ và $a, b \in \mathbb{Z}$, ta có:
1. $\overline{a} = \overline{b}$ nếu và chỉ nếu $a \equiv b \pmod m$;
2. $\overline{a} \cap \overline{b} = \varnothing$ hoặc $\overline{a} = \overline{b}$;
3. $\bigcup_{x \in \mathbb{Z}} \overline{x} = \mathbb{Z}$;
4. hai số nguyên $x$ và $y$ thuộc cùng lớp thặng dư khi và chỉ khi $x \equiv y \pmod m$;
5. $m$ lớp thặng dư $\overline{0}, \overline{1}, \dots, \overline{m - 1}$ là rời nhau và hợp của chúng là tập tất cả các số nguyên.

**Định nghĩa 2.3.** Chọn một số $x_i$ từ mỗi lớp thặng dư modulo $m$. Khi đó tập các số $\{x_1, x_2, \dots, x_m\}$ được gọi là một *hệ thặng dư đầy đủ* modulo $m$. Nói cách khác, $\{x_1, \dots, x_m\}$ là hệ thặng dư đầy đủ modulo $m$ nếu:
1. $x_i \not\equiv x_j \pmod m$ với bất kì $i \ne j$;
2. với mỗi số nguyên $x$, có một $i \in \{1, 2, \dots, m\}$ sao cho $x \equiv x_i \pmod m$.

Chẳng hạn, $\{0, 1, 2, \dots, m - 1\}$ hoặc $\{4, -7, 14, 7\}$ (modulo $4$) là hệ thặng dư đầy đủ.

*Nhận xét.* Cho $m$ là số nguyên dương:
1. $S = \{x_1, \dots, x_m\} \subseteq \mathbb{Z}$ là hệ thặng dư đầy đủ modulo $m \iff x_i \not\equiv x_j \pmod m$ với mọi $i \ne j$.
2. Nếu $m$ lẻ, $\left\{0, \pm 1, \pm 2, \dots, \pm\dfrac{m - 1}{2}\right\}$ là một hệ thặng dư đầy đủ modulo $m$.
3. Nếu $m$ chẵn, $\left\{0, \pm 1, \pm 2, \dots, \pm\dfrac{m - 2}{2}, \pm\dfrac{m}{2}\right\}$ (chọn một trong $\pm\frac{m}{2}$) là một hệ thặng dư đầy đủ modulo $m$.

**Bổ đề 2.4.** Nếu $x$ và $y$ thuộc cùng lớp thặng dư modulo $m$, thì $\text{ƯCLN}(x, m) = \text{ƯCLN}(y, m)$.

**Định nghĩa 2.5.** Một lớp thặng dư $\overline{a}$ modulo $m$ được nói là nguyên tố cùng nhau với $m$ nếu $\text{ƯCLN}(a, m) = 1$.

**Định nghĩa 2.6.** Cho $m$ là một số nguyên dương. Một tập con $S$ của một hệ thặng dư đầy đủ modulo $m$ được gọi là một *hệ thặng dư rút gọn* modulo $m$ nếu với mọi $a \in \mathbb{Z}$ mà $\text{ƯCLN}(a, m) = 1$, có tồn tại một số $r \in S$ sao cho $a \equiv r \pmod m$.

*Nhận xét.* Nếu $\{x_1, \dots, x_m\}$ là hệ thặng dư đầy đủ modulo $m$, thì $S = \{x_i : i \in \{1, \dots, m\} \text{ và } \text{ƯCLN}(x_i, m) = 1\}$ là hệ thặng dư rút gọn modulo $m$. Chẳng hạn $\{1, 5, 7, 11\}$ là hệ thặng dư rút gọn modulo $12$; $\{1, 2, \dots, p - 1\}$ là hệ thặng dư rút gọn modulo nguyên tố $p$.

**Định nghĩa 2.7.** Phi-hàm Euler của số nguyên dương $m$ là $\phi(m) = |\{r \in \mathbb{Z} : 0 \le r < m \text{ và } \text{ƯCLN}(r, m) = 1\}|$.
Ta thấy $\phi(12) = 4$, $\phi(1) = 1$, $\phi(p) = p - 1$ với $p$ nguyên tố, và $\phi(m) = m - 1 \iff m$ là số nguyên tố.

**Định lí 2.8.** Nếu $n = p_1^{k_1} p_2^{k_2} \dots p_r^{k_r}$ ($p_i$ nguyên tố phân biệt) thì:
$$\phi(n) = (p_1 - 1)p_1^{k_1 - 1} (p_2 - 1)p_2^{k_2 - 1} \dots (p_r - 1)p_r^{k_r - 1}.$$

**Định lí 2.9.** Nếu $\text{ƯCLN}(a, m) = 1$ và $\{r_1, r_2, \dots, r_{\phi(m)}\}$ là một hệ thặng dư rút gọn modulo $m$, thì $\{ar_1, ar_2, \dots, ar_{\phi(m)}\}$ cũng là một hệ thặng dư rút gọn modulo $m$.

---

### 3. Các thí dụ

**Thí dụ 3.1 (MEMO 2015).** *Cho $n \ge 2$ là một số nguyên. Tìm số các số nguyên dương $m$ sao cho $m \le n$ và $m^2 + 1$ chia hết cho $n$.*

**Lời giải.** Kí hiệu $D(n)$ là số các số nguyên dương $m \le n$ sao cho $m^2 + 1$ chia hết cho $n$. Dễ thấy nếu $n$ chia hết cho $4$ hoặc chia hết cho một số nguyên tố dạng $4k + 3$ thì $D(n) = 0$. Hơn nữa $D(2) = 1$.

1. Giả sử $n = p$ là số nguyên tố lẻ dạng $4k + 1$. Ta chứng minh $D(p) = 2$.
   *Bổ đề.* Nếu $p = 4k + 1$ nguyên tố và $S = \{x_1, \dots, x_p\}$ là hệ thặng dư đầy đủ modulo $p$, thì tồn tại đúng hai phần tử $x \in S$ để $x^2 \equiv -1 \pmod p$.
   Thật vậy, theo định lí Wilson:
   $$\left(1 \cdot 2 \cdots \frac{p - 1}{2}\right)\left((p - 1)(p - 2)\cdots\left(p - \frac{p - 1}{2}\right)\right) \equiv \left(\left(\frac{p - 1}{2}\right)!\right)^2 \equiv -1 \pmod p,$$
   nên $x = \left(\dfrac{p - 1}{2}\right)!$ là một nghiệm. Nếu $x_i$ là nghiệm thì $x_j = p - x_i$ cũng là nghiệm. Nếu có nghiệm thứ ba, có ít nhất hai nghiệm $x_i, x_k \le \frac{p-1}{2}$, khi đó $p \mid (x_k - x_i)(x_k + x_i)$, vô lí. Vậy có đúng $2$ nghiệm.
2. Tiếp theo giả sử $n = p^k$ với $p \equiv 1 \pmod 4$. Quy nạp theo $k$: giả sử $D(p^k) = 2$ với hai nghiệm $i, j < p^k$. Các nghiệm modulo $p^k$ nhỏ hơn $p^{k+1}$ có dạng $mp^k + i$ và $mp^k + j$ ($m = 0, \dots, p - 1$).
   Vì $\dfrac{(m_1 p^k + i)^2 + 1}{p^k} - \dfrac{(m_2 p^k + i)^2 + 1}{p^k} = (m_1 - m_2)[p^k(m_1 + m_2) + 2i]$ không chia hết cho $p$ khi $m_1 \ne m_2$, nên có đúng một giá trị $m$ để $(mp^k + i)^2 + 1 \equiv 0 \pmod{p^{k+1}}$, và tương tự cho $j$. Vậy $D(p^{k+1}) = 2$.
3. Nếu $n = p^a q^b$ ($p, q \equiv 1 \pmod 4$ phân biệt): với mỗi nghiệm $i$ của $x^2 \equiv -1 \pmod{p^a}$, tập $\{mp^a + i : 0 \le m < q^b\}$ là hệ thặng dư đầy đủ modulo $q^b$ nên chứa đúng $2$ nghiệm của $x^2 \equiv -1 \pmod{q^b}$. Do đó $D(p^a q^b) = 4$, và tổng quát $D(p_1^{\alpha_1}\dots p_n^{\alpha_n}) = 2^n$.
4. Cuối cùng, với $2 p_1^{\alpha_1}\dots p_n^{\alpha_n} = 2a$: mỗi nghiệm $i_j < a$ sinh ra hai số $i_j$ và $a + i_j$ nhỏ hơn $2a$, trong đó có đúng một số lẻ, nên $D(2a) = D(a) = 2^n$.

Tóm lại: $D(n) = 2^r$ nếu $n$ không chia hết cho $4$ và không có ước nguyên tố dạng $4k + 3$ (với $r$ là số ước nguyên tố lẻ phân biệt của $n$), và $D(n) = 0$ trong các trường hợp còn lại.

**Thí dụ 3.2 (SMO 2012).** *Tìm tất cả các số tự nhiên $n$ để tồn tại một hoán vị $(p_1, p_2, \dots, p_n)$ của $(1, 2, \dots, n)$ sao cho $\{p_i + i \mid 1 \le i \le n\}$ và $\{p_i - i \mid 1 \le i \le n\}$ tạo thành các hệ thặng dư đầy đủ modulo $n$.*

**Lời giải.** Giả sử tồn tại hoán vị như vậy. Vì $\{p_i + i\}$ là hệ thặng dư đầy đủ modulo $n$:
$$\sum_{k=1}^n k \equiv \sum_{i=1}^n (p_i + i) \equiv 2\sum_{k=1}^n k \pmod n \Rightarrow \frac{n(n + 1)}{2} \equiv 0 \pmod n,$$
suy ra $2$ không chia hết $n$. Hơn nữa:
$$2\sum_{k=1}^n k^2 \equiv \sum_{i=1}^n \left((p_i + i)^2 + (p_i - i)^2\right) \equiv 4\sum_{k=1}^n k^2 \pmod n \Rightarrow \frac{n(n + 1)(2n + 1)}{3} \equiv 0 \pmod n,$$
suy ra $3$ không chia hết $n$. Do đó $\text{ƯCLN}(n, 6) = 1$.
Ngược lại, nếu $\text{ƯCLN}(n, 6) = 1$, chọn $p_i \in \{1, \dots, n\}$ sao cho $p_i \equiv 2i \pmod n$. Khi đó $\{p_i + i\} \equiv \{3i\}$ và $\{p_i - i\} \equiv \{i\}$ đều là các hệ thặng dư đầy đủ modulo $n$. Vậy tất cả các số cần tìm là $n$ thỏa $\text{ƯCLN}(n, 6) = 1$.

**Thí dụ 3.3 (SMO 2010).** *Cho $A$ là một tập vô hạn các số nguyên dương. Tìm tất cả các số tự nhiên $n$ sao cho với mỗi $a \in A$ thì $a^n + a^{n-1} + \dots + a^1 + 1$ chia hết $a^{n!} + a^{(n-1)!} + \dots + a^{1!} + 1$.*

**Lời giải.** Xét $P(x) = x^n + \dots + 1$ và $Q(x) = x^{n!} + \dots + x^{1!} + 1$. Chia đa thức $Q(x) = C(x)P(x) + R(x)$ với $\deg R < \deg P$. Vì $P(a) \mid Q(a)$ với vô hạn $a \in A$ nên $P(a) \mid R(a)$, suy ra $R(a) = 0$ với $a$ đủ lớn, tức $R(x) \equiv 0$, hay $P(x) \mid Q(x)$.

*Bổ đề.* Với $\alpha_1, \dots, \alpha_n \in \mathbb{N}$, $P(x) \mid x^{\alpha_n} + \dots + x^{\alpha_1} + 1 \iff \{0, \alpha_1, \dots, \alpha_n\}$ là hệ thặng dư đầy đủ modulo $n + 1$.
*Chứng minh.* Gọi $r_i$ là dư của $\alpha_i$ modulo $n + 1$. Vì $P(x) \mid x^{n+1} - 1$ nên $P(x) \mid x^{\alpha_i} - x^{r_i}$, suy ra $P(x) \mid Q_1(x) = x^{r_n} + \dots + x^{r_1} + 1$. Do $\deg Q_1 \le \deg P$, $Q_1 = c \cdot P$, điều này xảy ra khi và chỉ khi $c = 1$ và $\{r_1, \dots, r_n\} = \{1, \dots, n\}$.

Áp dụng bổ đề, cần $\{0, 1!, \dots, n!\}$ là hệ thặng dư đầy đủ modulo $n + 1$.
- Nếu $n > 3$ và $n + 1$ là hợp số thì $(n + 1) \mid n!$, loại.
- Nếu $n + 1 = p > 3$ nguyên tố, theo định lí Wilson $(p - 1)! \equiv -1 \pmod p$, nên $(p - 2)! \equiv 1 = 1! \pmod p$, cũng trùng dư, loại.
Vậy chỉ có $n = 1$ và $n = 2$ thỏa mãn.

**Thí dụ 3.4 (APMO 2014).** *Tìm tất cả các số nguyên dương $n$ sao cho với mọi số nguyên $k$ tồn tại một số nguyên $a$ để $a^3 + a - k$ chia hết cho $n$.*

**Lời giải.** Bài toán tương đương với tìm $n$ sao cho $A = \{a^3 + a \mid a \in \mathbb{Z}\}$ là hệ thặng dư đầy đủ modulo $n$ (tính chất (*)).
Dễ thấy $n = 1$ thỏa (*), $n = 2$ không thỏa.
1. Chứng minh $3^j$ thỏa (*) với mọi $j \ge 1$: nếu $a^3 + a \equiv b^3 + b \pmod{3^j}$ với $a \not\equiv b \pmod{3^j}$, thì $(a - b)(a^2 + ab + b^2 + 1) \equiv 0 \pmod{3^j}$. Kiểm tra modulo $3$ thấy $a^2 + ab + b^2 + 1 \not\equiv 0 \pmod 3$, vô lí.
2. Chứng minh mọi số nguyên tố $p > 3$ không thỏa (*):
   - Nếu $p \equiv 1 \pmod 4$: tồn tại $b$ sao cho $b^2 \equiv -1 \pmod p$, khi đó $b^3 + b \equiv 0 \equiv 0^3 + 0 \pmod p$.
   - Nếu $p \equiv 3 \pmod 4$: tìm $a, b \not\equiv 0 \pmod p$ để $a^2 + ab + b^2 \equiv -1 \pmod p$ (với $a \not\equiv b \pmod p$). Đặt $c \equiv b^{-1} \pmod p$, điều kiện thành $(ac)^2 + ac + 1 \equiv -c^2 \pmod p$. Số giá trị phân biệt của $x^2 + x + 1 \pmod p$ là $\dfrac{p + 1}{2}$, còn $-c^2$ nhận $\dfrac{p - 1}{2}$ giá trị khác $0$ (các thặng dư không bình phương). Theo nguyên lí Dirichlet, tồn tại nghiệm trừ trường hợp tất cả các phần tử của $\{0, \dots, p-1\}$ là thặng dư bình phương, vô lí vì $p > 3$. (Chi tiết: lập luận tập $C$ các thặng dư bình phương và $0$: $y \in C \Rightarrow y + 3 \in C$, dẫn đến mâu thuẫn khi $p > 3$).

Do đó $n$ không có ước nguyên tố khác $3$. Vậy $n = 3^b$ với $b \in \mathbb{N}$.

**Thí dụ 3.5 (USAMO 2006).** *Cho $p$ là số nguyên tố và $s$ là số nguyên sao cho $0 < s < p$. Chứng minh rằng tồn tại các số nguyên $m$ và $n$ với $0 < m < n < p$ và $\left\{\dfrac{sm}{p}\right\} < \left\{\dfrac{sn}{p}\right\} < \dfrac{s}{p}$ nếu và chỉ nếu $s$ không là một ước của $p - 1$.*

**Lời giải.** Chứng minh mệnh đề phản đảo: với $0 < s < p$, (a) $s \mid (p - 1) \iff$ (b) nếu $0 < m, n < p$ và $\left\{\dfrac{sm}{p}\right\} < \left\{\dfrac{sn}{p}\right\} < \dfrac{s}{p}$ thì $0 < n < m < p$.
Xét tập $\{s, 2s, \dots, ps\}$ là hệ thặng dư đầy đủ modulo $p$. Có duy nhất $0 < d < p$ sao cho $sd \equiv -1 \pmod p$, và với mỗi $1 \le k \le s$ có duy nhất $0 < m_k < p$ sao cho $m_k s + a_k p = k$, khi đó $\left\{\dfrac{m_k s}{p}\right\} = \dfrac{k}{p}$.
Mệnh đề (b) đúng $\iff 0 < m_s < m_{s-1} < \dots < m_1 < p$. Vì $(m_k - m_{k+1})s \equiv -1 \pmod p$ nên $m_k - m_{k+1} = d$ (do $0 < m_{k+1} < m_k < p$). Hơn nữa $m_s = 1$, nên $m_1 = 1 + (s - 1)d = jp - d \Rightarrow sd = jp - 1$. Vì $0 < d < p$, $j = 1 \iff sd = p - 1 \iff s \mid (p - 1)$.

**Thí dụ 3.6.** *Cho $n$ là số nguyên dương. Chứng tỏ rằng có một số nguyên dương $k$ sao cho $2k^2 + 2001k + 3 \equiv 0 \pmod{2^n}$.*

**Lời giải.** Ta chứng minh $2k^2 + 2001k + 3$ ($k = 0, 1, \dots, 2^n - 1$) tạo thành một hệ thặng dư đầy đủ modulo $2^n$. Giả sử có $0 \le k_1, k_2 \le 2^n - 1$ sao cho:
$$2k_1^2 + 2001k_1 + 3 \equiv 2k_2^2 + 2001k_2 + 3 \pmod{2^n} \iff (k_1 - k_2)(2k_1 + 2k_2 + 2001) \equiv 0 \pmod{2^n}.$$
Vì $2k_1 + 2k_2 + 2001$ lẻ nên $2^n \mid (k_1 - k_2)$, suy ra $k_1 = k_2$. Do đó tập các giá trị trên lập thành hệ thặng dư đầy đủ modulo $2^n$, nên tồn tại $k$ (chọn $k > 0$ đồng dư với giá trị đó) để biểu thức chia hết cho $2^n$.

**Thí dụ 3.7.** *Chứng minh rằng $1^k, 2^k, \dots, (p - 1)^k$ tạo thành một hệ thặng dư rút gọn modulo nguyên tố $p$ nếu và chỉ nếu $\text{ƯCLN}(k, p - 1) = 1$.*

**Lời giải.** Gọi $r$ là căn nguyên thủy modulo $p$. Với $a \equiv r^i, b \equiv r^j \pmod p$ ($i, j \in \{1, \dots, p - 1\}$), ta có $a^k \equiv b^k \pmod p \iff r^{ik} \equiv r^{jk} \pmod p \iff (i - j)k \equiv 0 \pmod{p - 1}$. Điều này xảy ra chỉ khi $i = j$ nếu và chỉ nếu $\text{ƯCLN}(k, p - 1) = 1$.

**Thí dụ 3.8.** *Cho $p$ là số nguyên tố lẻ sao cho $p \equiv 1 \pmod 4$. Tính biểu thức $S = \displaystyle\sum_{k=1}^{\frac{p-1}{2}} \left\{\dfrac{k^2}{p}\right\}$.*

**Lời giải.** Với $1 \le x, y \le \dfrac{p - 1}{2}$, nếu $x^2 \equiv y^2 \pmod p$ thì $x = y$. Do $p \equiv 1 \pmod 4$ nên $-1$ là thặng dư bình phương modulo $p$, suy ra $b$ là thặng dư bình phương $\iff p - b$ là thặng dư bình phương. Vậy tập số dư của $\left\{1^2, 2^2, \dots, \left(\dfrac{p - 1}{2}\right)^2\right\}$ modulo $p$ chia thành $\dfrac{p - 1}{4}$ cặp $\{a_i, p - a_i\}$. Vì $\left\{\dfrac{a_i}{p}\right\} + \left\{\dfrac{p - a_i}{p}\right\} = 1$, tổng cần tìm là $S = \dfrac{p - 1}{4}$.

**Thí dụ 3.9.** *Cho $p$ là số nguyên tố lẻ. Chứng tỏ $\{2, 4, 6, \dots, 2(p - 1)\}$ là hệ thặng dư rút gọn modulo $p$. Từ đó chứng minh $2^2 \cdot 4^2 \cdot 6^2 \cdots (p - 1)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod p$.*

**Lời giải.** Tập $S = \{2, 4, \dots, 2(p - 1)\}$ có $p - 1$ phần tử đều nguyên tố cùng nhau với $p$ và đôi một không đồng dư modulo $p$, nên $S$ là hệ thặng dư rút gọn modulo $p$. Theo định lí Wilson:
$$-1 \equiv 2 \cdot 4 \cdot 6 \cdots (p - 1) \cdot (p + 1)(p + 3)\cdots 2(p - 1) \equiv (-1)^{\frac{p-1}{2}} \left(2^2 \cdot 4^2 \cdots (p - 1)^2\right) \pmod p.$$
Nhân hai vế với $(-1)^{\frac{p-1}{2}}$ ta được $2^2 \cdot 4^2 \cdot 6^2 \cdots (p - 1)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod p$.

---

### 4. Các bài toán dành cho bạn đọc

1. Cho $m, n \in \mathbb{N}$ sao cho $\text{ƯCLN}(m, n) = 1$. Giả sử $R = \{r_i : 1 \le i \le m\}$ là hệ thặng dư đầy đủ modulo $m$ và $S = \{s_j : 1 \le j \le n\}$ là hệ thặng dư đầy đủ modulo $n$. Chứng minh rằng $T = nR + mS = \{nr_i + ms_j : 1 \le i \le m, 1 \le j \le n\}$ là một hệ thặng dư đầy đủ modulo $mn$.
2. Cho $n$ là một số nguyên lẻ lớn hơn $1$ và $k_1, k_2, \dots, k_n$ là các số nguyên. Với mỗi một trong $n!$ hoán vị $a = (a_1, a_2, \dots, a_n)$ của $1, 2, \dots, n$, đặt $S(a) = \sum_{i=1}^n k_i a_i$. Chứng minh rằng có hai hoán vị $b$ và $c$, $b \ne c$ sao cho $n!$ là một ước của $S(b) - S(c)$.
3. Cho $S_n = \{C_n^n, C_{2n}^n, \dots, C_{n^2}^n\}$ với $n \in \mathbb{N}$. Chứng minh rằng:
   - a) Tồn tại vô hạn hợp số $n$ sao cho $S_n$ không là một tập các thặng dư đầy đủ modulo $n$.
   - b) Tồn tại vô hạn hợp số $n$ sao cho $S_n$ là một tập các thặng dư đầy đủ modulo $n$.
4. Cho $p > 2$ là số nguyên tố. Chứng minh rằng nếu $r_1, \dots, r_p$ và $m_1, \dots, m_p$ là hai hệ thặng dư đầy đủ bất kì modulo $p$, thì tập $\{r_1 m_1, \dots, r_p m_p\}$ không là một hệ thặng dư đầy đủ modulo $p$.
5. Cho $m > 2$ là một số nguyên. Chứng minh rằng tổng của các phần tử của một hệ thặng dư rút gọn modulo $m$ là đồng dư với $0 \pmod m$.
