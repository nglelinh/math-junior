---
layout: thtt_article
title: "Hệ thặng dư đầy đủ và một số bài toán ứng dụng"
slug: 10-he-thang-du-day-du-va-mot-so-bai-toan-ung-dung
section: "Phương pháp giải toán"
author: "Nguyễn Cửu Huy (Hiệu trưởng Trường THPT Thái Phiên, Đà Nẵng)"
issue: 501
month: "03"
year: 2019
magazine_pages: "29–36"
pages: [31, 32, 33, 34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/501/10-he-thang-du-day-du-va-mot-so-bai-toan-ung-dung/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

### 1. Đặt vấn đề

Ngạn ngữ Pháp có câu: *"Toán học là vua của các khoa học nhưng Số học là Nữ hoàng"*. Trong các kì thi chọn học sinh giỏi các cấp, các bài toán về Số học luôn đóng vai trò quan trọng. Bài viết này hệ thống lại các định lí cơ sở về hệ thặng dư đầy đủ, hệ thặng dư rút gọn và trình bày ứng dụng giải một số bài toán Số học đặc sắc.

### 2. Cơ sở lí thuyết

**Định nghĩa 2.1.** Cho $a \in \mathbb{Z}$, $m \in \mathbb{Z}^+$. Tập $\bar{a} = \{x \in \mathbb{Z} \mid x \equiv a \pmod{m}\}$ được gọi là một *lớp thặng dư* (lớp đồng dư) modulo $m$.

**Định lí 2.2.** Với $m \in \mathbb{Z}^+$ và $a, b \in \mathbb{Z}$:
1. $\bar{a} = \bar{b} \Leftrightarrow a \equiv b \pmod{m}$;
2. $\bar{a} \cap \bar{b} = \varnothing$ hoặc $\bar{a} = \bar{b}$;
3. $\bigcup_{x \in \mathbb{Z}} \bar{x} = \mathbb{Z}$;
4. Hai số nguyên $x, y$ thuộc cùng lớp thặng dư khi và chỉ khi $x \equiv y \pmod{m}$;
5. $m$ lớp thặng dư $\bar{0}, \bar{1}, \dots, \overline{m-1}$ rời nhau và hợp của chúng là $\mathbb{Z}$.

**Định nghĩa 2.3.** Chọn một số $x_i$ từ mỗi lớp thặng dư modulo $m$. Tập $\{x_1, x_2, \dots, x_m\}$ gọi là một *hệ thặng dư đầy đủ modulo $m$*, tức là $x_i \not\equiv x_j \pmod{m}$ với mọi $i \ne j$ và mọi $x \in \mathbb{Z}$ đều đồng dư với một $x_i$ modulo $m$.

*Nhận xét:*
1. Tập $S = \{x_1, \dots, x_m\} \subseteq \mathbb{Z}$ là hệ thặng dư đầy đủ modulo $m$ khi và chỉ khi $x_i \not\equiv x_j \pmod{m}$ ($\forall i \ne j$).
2. Nếu $m$ lẻ thì $\left\{0, \pm 1, \pm 2, \dots, \pm\dfrac{m-1}{2}\right\}$ là một hệ thặng dư đầy đủ modulo $m$.
3. Nếu $m$ chẵn thì $\left\{0, \pm 1, \pm 2, \dots, \pm\dfrac{m-2}{2}, \pm\dfrac{m}{2}\right\}$ (lấy một dấu ở $\frac{m}{2}$) là một hệ thặng dư đầy đủ modulo $m$.

**Bổ đề 2.4.** Nếu $x \equiv y \pmod{m}$ thì $\text{ƯCLN}(x, m) = \text{ƯCLN}(y, m)$.

**Định nghĩa 2.5 & 2.6.** Lớp thặng dư $\bar{a}$ modulo $m$ gọi là nguyên tố cùng nhau với $m$ nếu $\text{ƯCLN}(a, m) = 1$. Tập con $S$ của một hệ thặng dư đầy đủ modulo $m$ gồm đúng một đại diện từ mỗi lớp nguyên tố cùng nhau với $m$ gọi là một *hệ thặng dư rút gọn modulo $m$*.

**Định nghĩa 2.7.** Phi-hàm Euler: $\phi(m) = \lvert \{r \in \mathbb{Z} : 0 \le r < m,\; \text{ƯCLN}(r, m) = 1\} \rvert$.

**Định lí 2.8.** Nếu $n = p_1^{k_1} p_2^{k_2} \cdots p_r^{k_r}$ thì $\phi(n) = (p_1 - 1)p_1^{k_1 - 1}(p_2 - 1)p_2^{k_2 - 1}\cdots (p_r - 1)p_r^{k_r - 1}$.

**Định lí 2.9.** Nếu $\text{ƯCLN}(a, m) = 1$ và $\{r_1, \dots, r_{\phi(m)}\}$ là hệ thặng dư rút gọn modulo $m$ thì $\{ar_1, \dots, ar_{\phi(m)}\}$ cũng là hệ thặng dư rút gọn modulo $m$.

### 3. Các thí dụ

**Thí dụ 3.1 (MEMO 2015).** *Cho $n \ge 2$ là một số nguyên. Tìm số các số nguyên dương $m \le n$ sao cho $m^2 + 1$ chia hết cho $n$.*

**Lời giải.** Kí hiệu $D(n)$ là số các số nguyên dương $m \le n$ sao cho $n \mid (m^2 + 1)$. Nếu $4 \mid n$ hoặc $n$ có ước nguyên tố dạng $4k + 3$ thì $D(n) = 0$. Hơn nữa $D(2) = 1$.

1. *Nếu $n = p = 4k + 1$ nguyên tố:* Theo định lí Wilson, $\left(\left(\dfrac{p-1}{2}\right)!\right)^2 \equiv -1 \pmod{p}$, nên phương trình $x^2 \equiv -1 \pmod{p}$ có nghiệm $x_i$ và nghiệm đối $p - x_i$. Do $x_k^2 \equiv x_i^2 \pmod{p} \Rightarrow p \mid (x_k - x_i)(x_k + x_i)$ nên không có nghiệm thứ ba trong hệ thặng dư đầy đủ. Vậy $D(p) = 2$.
2. *Nếu $n = p^k$ ($p \equiv 1 \pmod{4}$):* Quy nạp theo $k$. Giả sử $D(p^k) = 2$ với hai nghiệm $i, j < p^k$. Các ứng viên nhỏ hơn $p^{k+1}$ có dạng $mp^k + i$ và $mp^k + j$ ($0 \le m \le p - 1$). Hiệu $\dfrac{(m_1p^k + i)^2 + 1}{p^k} - \dfrac{(m_2p^k + i)^2 + 1}{p^k} = (m_1 - m_2)[p^k(m_1 + m_2) + 2i]$ không chia hết cho $p$ khi $m_1 \not\equiv m_2 \pmod{p}$, nên có đúng một $m$ để $p^{k+1} \mid (mp^k + i)^2 + 1$. Tương tự cho $j$. Vậy $D(p^{k+1}) = 2$.
3. *Nếu $n = p^a q^b$ ($p, q \equiv 1 \pmod{4}$ phân biệt):* Với mỗi nghiệm $i < p^a$, tập $T = \{i + mp^a : 0 \le m \le q^b - 1\}$ là hệ thặng dư đầy đủ modulo $q^b$ nên chứa đúng $2$ nghiệm của $x^2 \equiv -1 \pmod{q^b}$. Suy ra $D(p^a q^b) = 4$. Quy nạp cho $r$ ước nguyên tố lẻ $p_i \equiv 1 \pmod{4}$ phân biệt: $D(p_1^{\alpha_1}\cdots p_r^{\alpha_r}) = 2^r$.
4. *Nếu $n = 2p_1^{\alpha_1}\cdots p_r^{\alpha_r}$:* Với mỗi nghiệm $i_j < a = p_1^{\alpha_1}\cdots p_r^{\alpha_r}$, đúng một trong hai số $i_j^2 + 1$ và $(a + i_j)^2 + 1$ là số chẵn, nên $D(2a) = D(a) = 2^r$.

**Thí dụ 3.2 (SMO 2012).** *Tìm tất cả các số tự nhiên $n$ để tồn tại một hoán vị $(p_1, p_2, \dots, p_n)$ của $(1, 2, \dots, n)$ sao cho $\{p_i + i \mid 1 \le i \le n\}$ và $\{p_i - i \mid 1 \le i \le n\}$ đều là hệ thặng dư đầy đủ modulo $n$.*

**Lời giải.** Nếu tồn tại hoán vị như vậy, xét tổng modulo $n$:

$$\sum_{k=1}^n k \equiv \sum_{i=1}^n (p_i + i) \equiv 2\sum_{k=1}^n k \pmod{n} \Rightarrow \frac{n(n + 1)}{2} \equiv 0 \pmod{n},$$

suy ra $n$ lẻ ($2 \nmid n$). Xét tổng bình phương modulo $n$:

$$2\sum_{k=1}^n k^2 \equiv \sum_{i=1}^n \left((p_i + i)^2 + (p_i - i)^2\right) \equiv 4\sum_{k=1}^n k^2 \pmod{n} \Rightarrow \frac{n(n + 1)(2n + 1)}{3} \equiv 0 \pmod{n},$$

suy ra $3 \nmid n$. Do đó $\text{ƯCLN}(n, 6) = 1$. Ngược lại, khi $\text{ƯCLN}(n, 6) = 1$, chọn $p_i \equiv 2i \pmod{n}$ ($p_i \in \{1, \dots, n\}$) thì $\{p_i + i\} \equiv \{3i\}$ và $\{p_i - i\} \equiv \{i\}$ đều là hệ thặng dư đầy đủ modulo $n$.

**Thí dụ 3.3 (SMO 2010).** *Cho $A$ là tập vô hạn các số nguyên dương. Tìm tất cả các số tự nhiên $n$ sao cho với mọi $a \in A$, $a^n + a^{n-1} + \dots + a + 1$ chia hết $a^{n!} + a^{(n-1)!} + \dots + a^{1!} + 1$.*

**Lời giải.** Đặt $P(x) = x^n + \dots + x + 1$, $Q(x) = x^{n!} + \dots + x^{1!} + 1$. Chia đa thức $Q(x) = C(x)P(x) + R(x)$ ($\deg R < \deg P$). Vì $P(a) \mid R(a)$ với vô hạn $a \in A$ mà $\lvert R(a) \rvert < \lvert P(a) \rvert$ khi $a$ đủ lớn nên $R(x) \equiv 0$, tức $P(x) \mid Q(x)$.

*Bổ đề:* $P(x) \mid (x^{\alpha_n} + \dots + x^{\alpha_1} + 1)$ khi và chỉ khi $\{0, \alpha_1, \dots, \alpha_n\}$ là hệ thặng dư đầy đủ modulo $n + 1$. (Vì $P(x) \mid (x^{n+1} - 1)$ nên giảm các số mũ theo modulo $n + 1$ thu được $Q_1(x) = x^{r_1} + \dots + x^{r_n} + 1$ có bậc $\le n$ chia hết cho $P(x)$, suy ra $\{r_1, \dots, r_n\} = \{1, \dots, n\}$.)

Áp dụng cho $\{0, 1!, \dots, n!\}$ modulo $n + 1$:
- Nếu $n > 3$ và $n + 1$ hợp số thì $(n + 1) \mid n!$, loại.
- Nếu $n + 1 = p > 3$ nguyên tố thì theo định lí Wilson $(p - 1)! \equiv -1 \pmod{p} \Rightarrow (p - 2)! \equiv 1 = 1! \pmod{p}$, loại.

Còn lại $n = 1, n = 2$ đều thỏa mãn.

**Thí dụ 3.4 (APMO 2014).** *Tìm tất cả các số nguyên dương $n$ sao cho với mọi $k \in \mathbb{Z}$, tồn tại $a \in \mathbb{Z}$ để $n \mid (a^3 + a - k)$.*

**Lời giải.** Điều kiện $(*)$ tương đương tập $\{a^3 + a \mid a \in \mathbb{Z}\}$ là hệ thặng dư đầy đủ modulo $n$, tức không có $a \not\equiv b \pmod{n}$ mà $a^3 + a \equiv b^3 + b \pmod{n}$.

- Dễ thấy $n = 1$ thỏa mãn, $n = 2$ loại. Với $n = 3^j$: nếu $a^3 + a \equiv b^3 + b \pmod{3^j}$ thì $(a - b)(a^2 + ab + b^2 + 1) \equiv 0 \pmod{3^j}$. Kiểm tra modulo $3$ thấy $3 \nmid (a^2 + ab + b^2 + 1)$, nên $a \equiv b \pmod{3^j}$. Vậy $n = 3^j$ thỏa mãn.
- Với mọi số nguyên tố $p > 3$: nếu $p \equiv 1 \pmod{4}$ thì tồn tại $b$ để $b^2 \equiv -1 \pmod{p}$, chọn $a = 0$ được $a^3 + a \equiv b^3 + b \pmod{p}$ (loại). Nếu $p \equiv 3 \pmod{4}$, giả sử mọi $x$ đều cho $x^2 + x + 1$ là thặng dư bình phương hoặc $0$ modulo $p$ (nhưng $x^2 + x + 1$ nhận $\dfrac{p + 1}{2}$ giá trị khác nhau, bằng số phần tử tập $C$ gồm $0$ và các thặng dư bình phương). Khi đó $y \in C \Rightarrow y + 3 \equiv 4(w^2 + w + 1) \in C$, dẫn đến mọi lớp thặng dư thuộc $C$ (mâu thuẫn vì $p > 3$). Vậy tồn tại $x$ để $x^2 + x + 1 \equiv -c^2 \pmod{p}$, chọn $b \equiv c^{-1}, a \equiv bx$ sẽ có $a^2 + ab + b^2 \equiv -1 \pmod{p}$ (và điều chỉnh nếu $a \equiv b$ bằng $(2a, -a)$). Suy ra không có $p > 3$ nào thỏa mãn.

Kết luận: $n = 3^b$ với $b \in \mathbb{N}$.

**Thí dụ 3.5 (USAMO 2006).** *Cho $p$ nguyên tố và số nguyên $s$ với $0 < s < p$. Chứng minh tồn tại $m, n \in \mathbb{Z}$ sao cho $0 < m < n < p$ và $\left\{\dfrac{sm}{p}\right\} < \left\{\dfrac{sn}{p}\right\} < \dfrac{s}{p}$ khi và chỉ khi $s \nmid (p - 1)$.*

**Lời giải.** Chứng minh mệnh đề phản đảo: $s \mid (p - 1)$ tương đương với mọi $0 < m, n < p$ mà $\left\{\dfrac{sm}{p}\right\} < \left\{\dfrac{sn}{p}\right\} < \dfrac{s}{p}$ thì $n < m$.

Vì $\text{ƯCLN}(s, p) = 1$ nên $\{s, 2s, \dots, ps\}$ là hệ thặng dư đầy đủ modulo $p$:
1. Tồn tại duy nhất $0 < d < p$ sao cho $sd \equiv -1 \pmod{p}$;
2. Với mỗi $1 \le k \le s$, tồn tại duy nhất $(m_k, a_k)$ ($0 < m_k < p$) sao cho $m_k s + a_k p = k$, tức $\left\{\dfrac{m_k s}{p}\right\} = \dfrac{k}{p}$.

Mệnh đề phản đảo đúng $\Leftrightarrow 0 < m_s < m_{s-1} < \dots < m_1 < p$. Với $1 \le k \le s - 1$, $(m_k - m_{k+1})s \equiv -1 \pmod{p} \Rightarrow m_k - m_{k+1} = d$. Do $m_s = 1$, ta có $m_1 = 1 + (s - 1)d = jp - d$. Vì $0 < m_1, d < p$ nên $j = 1$, suy ra $sd = p - 1 \Rightarrow s \mid (p - 1)$. Ngược lại nếu $sd = p - 1$ thì $m_k = p - dk$ giảm ngặt theo $k$.

**Thí dụ 3.6.** *Cho $n \in \mathbb{Z}^+$. Chứng minh tồn tại $k \in \mathbb{Z}^+$ sao cho $2k^2 + 2001k + 3 \equiv 0 \pmod{2^n}$.*

**Lời giải.** Chứng minh $\{2k^2 + 2001k + 3 : 0 \le k \le 2^n - 1\}$ là hệ thặng dư đầy đủ modulo $2^n$. Nếu $2k_1^2 + 2001k_1 + 3 \equiv 2k_2^2 + 2001k_2 + 3 \pmod{2^n}$ thì $(k_1 - k_2)(2k_1 + 2k_2 + 2001) \equiv 0 \pmod{2^n}$. Vì $2k_1 + 2k_2 + 2001$ lẻ nên $2^n \mid (k_1 - k_2) \Rightarrow k_1 = k_2$. Suy ra tồn tại $k$ để biểu thức chia hết cho $2^n$.

**Thí dụ 3.7.** *Chứng minh $\{1^k, 2^k, \dots, (p - 1)^k\}$ là hệ thặng dư rút gọn modulo nguyên tố $p$ khi và chỉ khi $\text{ƯCLN}(k, p - 1) = 1$.*

**Lời giải.** Gọi $r$ là căn nguyên thủy modulo $p$. Với $a \equiv r^i, b \equiv r^j \pmod{p}$ ($1 \le i, j \le p - 1$), ta có $a^k \equiv b^k \pmod{p} \Leftrightarrow (i - j)k \equiv 0 \pmod{p - 1}$. Nếu $\text{ƯCLN}(k, p - 1) = 1$ thì $p - 1 \mid (i - j) \Rightarrow i = j$. Nếu $\text{ƯCLN}(k, p - 1) = d > 1$ thì $r^{\frac{p-1}{d}} \not\equiv 1$ nhưng $\left(r^{\frac{p-1}{d}}\right)^k \equiv 1^k \pmod{p}$, không là hệ thặng dư rút gọn.

**Thí dụ 3.8.** *Cho số nguyên tố lẻ $p \equiv 1 \pmod{4}$. Tính $S = \displaystyle\sum_{k=1}^{\frac{p-1}{2}} \left\{\dfrac{k^2}{p}\right\}$.*

**Lời giải.** Các số $1^2, 2^2, \dots, \left(\frac{p-1}{2}\right)^2$ đôi một không đồng dư modulo $p$. Do $p \equiv 1 \pmod{4}$ nên $\left(\dfrac{-1}{p}\right) = 1$, suy ra $b$ là thặng dư bình phương khi và chỉ khi $p - b$ cũng vậy. Do đó tập thặng dư trên chia thành $\dfrac{p - 1}{4}$ cặp $\{a_i, p - a_i\}$ với $\left\{\dfrac{a_i}{p}\right\} + \left\{\dfrac{p - a_i}{p}\right\} = 1$. Vậy $S = \dfrac{p - 1}{4}$.

**Thí dụ 3.9.** *Cho $p$ nguyên tố lẻ. Chứng minh $\{2, 4, 6, \dots, 2(p - 1)\}$ là hệ thặng dư rút gọn modulo $p$, từ đó suy ra $2^2 \cdot 4^2 \cdot 6^2 \cdots (p - 1)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod{p}$.*

**Lời giải.** Với $p > 2$, $\text{ƯCLN}(2, p) = 1$ nên theo Định lí 2.9, $S = \{2, 4, \dots, 2(p - 1)\}$ là hệ thặng dư rút gọn modulo $p$. Theo định lí Wilson:

$$2 \cdot 4 \cdot 6 \cdots 2(p - 1) \equiv (p - 1)! \equiv -1 \pmod{p}.$$

Mặt khác ghép các thừa số $2k$ với $2(p - k) \equiv -2k \pmod{p}$ ($k = 1, \dots, \frac{p-1}{2}$):

$$-1 \equiv (-1)^{\frac{p-1}{2}} \cdot 2^2 \cdot 4^2 \cdots (p - 1)^2 \pmod{p} \Rightarrow 2^2 \cdot 4^2 \cdots (p - 1)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod{p}.$$

### 4. Các bài toán dành cho bạn đọc

- **Bài 1.** Cho $m, n \in \mathbb{N}$ với $\text{ƯCLN}(m, n) = 1$. Nếu $R = \{r_i\}$ là hệ thặng dư đầy đủ modulo $m$ và $S = \{s_j\}$ là hệ thặng dư đầy đủ modulo $n$, chứng minh $T = nR + mS$ là hệ thặng dư đầy đủ modulo $mn$.
- **Bài 2.** Cho $n > 1$ lẻ và $k_1, \dots, k_n \in \mathbb{Z}$. Với mỗi hoán vị $a = (a_1, \dots, a_n)$ của $(1, \dots, n)$, đặt $S(a) = \sum_{i=1}^n k_i a_i$. Chứng minh tồn tại hai hoán vị $b \ne c$ sao cho $n! \mid (S(b) - S(c))$.
- **Bài 3.** Cho $S_n = \left\{C_n^n, C_{2n}^n, \dots, C_{n^2}^n\right\}$. Chứng minh tồn tại vô hạn hợp số $n$ để $S_n$ không là hệ thặng dư đầy đủ modulo $n$, và vô hạn hợp số $n$ để $S_n$ là hệ thặng dư đầy đủ modulo $n$.
- **Bài 4.** Cho $p > 2$ nguyên tố và hai hệ thặng dư đầy đủ $\{r_1, \dots, r_p\}, \{m_1, \dots, m_p\}$ modulo $p$. Chứng minh $\{r_1m_1, \dots, r_pm_p\}$ không là hệ thặng dư đầy đủ modulo $p$.
- **Bài 5.** Cho $m > 2$ nguyên. Chứng minh tổng các phần tử của một hệ thặng dư rút gọn modulo $m$ đồng dư với $0 \pmod{m}$.
