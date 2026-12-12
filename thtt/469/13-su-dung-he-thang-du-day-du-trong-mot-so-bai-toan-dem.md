---
layout: thtt_article
title: "Sử dụng hệ thặng dư đầy đủ trong một số bài toán đếm"
slug: 13-su-dung-he-thang-du-day-du-trong-mot-so-bai-toan-dem
section: "Bạn đọc tìm tòi"
author: "Trần Ngọc Thắng (GV THPT chuyên Vĩnh Phúc)"
issue: 469
month: "07"
year: 2016
magazine_pages: "34–37"
pages: [36, 37, 38, 39]
lang: vi
permalink: /thtt/469/13-su-dung-he-thang-du-day-du-trong-mot-so-bai-toan-dem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong bài viết này chúng tôi đưa ra một vài ứng dụng của hệ thặng dư đầy đủ trong một số bài toán đếm liên quan đến tổ hợp số học. Các bài toán này có thể giải quyết theo một số hướng khác nhưng việc sử dụng kiến thức về hệ thặng dư đầy đủ làm cho lời giải được tự nhiên và gần gũi hơn với học sinh.

**Hệ thặng dư đầy đủ.** Cho số nguyên dương $m > 1$. Khi đó tập hợp các số nguyên $\{a_1, a_2, \dots, a_m\}$ được gọi là một hệ thặng dư đầy đủ $\pmod{m}$ nếu thỏa mãn điều kiện $a_i \not\equiv a_j \pmod{m}, \, \forall i \ne j; \, i, j \in \{1, 2, \dots, m\}$.

*Nhận xét.* Nếu $\{a_1, a_2, \dots, a_m\}$ là hệ thặng dư đầy đủ $\pmod{m}$ thì với mọi số nguyên $x$, tồn tại duy nhất $i \in \{1, 2, \dots, m\}$ sao cho $x \equiv a_i \pmod{m}$.

**Bổ đề.** Cho số nguyên $a$, $(a, m) = 1$ và $\{a_1, a_2, \dots, a_m\}$ là hệ thặng dư đầy đủ $\pmod{m}$. Khi đó $\{aa_1, aa_2, \dots, aa_m\}$ cũng là hệ thặng dư đầy đủ $\pmod{m}$.

---

### Bài toán 1
Cho $p$ là một số nguyên tố và tập hợp $A = \{1, 2, \dots, p\}$; $i, k$ là các số tự nhiên thỏa mãn $0 \le i \le p - 1$, $1 \le k \le p - 1$. Chứng minh rằng số các tập con gồm $k$ phần tử của tập $A$ và tổng các phần tử của mỗi tập con đó $\equiv i \pmod{p}$ bằng $\dfrac{C_p^k}{p}$.

**Lời giải.** Kí hiệu $A_i$ là tập hợp các tập con có $k$ phần tử và tổng các phần tử của mỗi tập con $\equiv i \pmod{p}$. Xét hai số tự nhiên phân biệt $m, n \in \{0, 1, 2, \dots, p - 1\}$.

Xét $\{a_1, a_2, \dots, a_k\} \in A_n$. Do $(k, p) = 1$ nên $\{kx \mid x = 0, 1, 2, \dots, p - 1\}$ là hệ thặng dư đầy đủ $\pmod{p}$. Do đó tồn tại số nguyên $c \in \{0, 1, \dots, p - 1\}$ sao cho $kc \equiv m - n \pmod{p}$.

Xét tập hợp $\{a_1 + c, a_2 + c, \dots, a_k + c\}$ (lấy theo $\pmod{p}$ trong $A$), ta có:

$$a_1 + c + a_2 + c + \dots + a_k + c = a_1 + a_2 + \dots + a_k + kc \equiv n + m - n \equiv m \pmod{p}.$$

Suy ra $\{a_1 + c, a_2 + c, \dots, a_k + c\}$ tương ứng với một phần tử trong tập $A_m$. Do đó

$$|A_n| = |A_m| \Rightarrow |A_i| = \frac{|A_0| + |A_1| + \dots + |A_{p-1}|}{p} = \frac{C_p^k}{p}.$$

Vậy bài toán 1 được chứng minh.

---

### Bài toán 2 *(IMO 1995)*
Cho $p$ là một số nguyên tố lẻ và tập hợp $X = \{1, 2, \dots, 2p\}$. Tìm số tập con gồm $p$ phần tử của tập $X$ sao cho tổng các phần tử của mỗi tập con chia hết cho $p$?

**Lời giải.** Do $p$ là số nguyên tố lẻ nên $1 + 2 + \dots + p = \dfrac{p(p + 1)}{2} \vdots p$ và $p + 1 + p + 2 + \dots + 2p = p^2 + \dfrac{p(p + 1)}{2} \vdots p$, suy ra hai tập hợp $\{1, 2, \dots, p\}$ và $\{p + 1, p + 2, \dots, 2p\}$ là hai tập thỏa mãn có $p$ phần tử và tổng các phần tử chia hết cho $p$.

Xét tập hợp $A$, $|A| = p$ và $\displaystyle\sum_{x \in A} x \equiv 0 \pmod{p}$, $A \ne \{1, 2, \dots, p\}, \{p + 1, p + 2, \dots, 2p\}$.

Giả sử trong $A$ có $k$ phần tử được chọn từ $\{1, 2, \dots, p\}$ và tổng các phần tử này $\equiv i \pmod{p}$ thì $p - k$ phần tử còn lại phải được chọn từ tập $\{p + 1, p + 2, \dots, 2p\}$ và tổng $p - k$ phần tử này phải $\equiv p - i \pmod{p}$. Như vậy theo bài toán 1 thì với mỗi cách chọn $k$ phần tử thuộc tập $\{1, 2, \dots, p\}$, số cách chọn $p - k$ phần tử còn lại của $A$ bằng $\dfrac{C_p^{p - k}}{p} = \dfrac{C_p^k}{p}$. Do đó số cách chọn tập $A$ như trên bằng

$$\sum_{k=1}^{p-1} \frac{C_p^k \cdot C_p^k}{p} = \frac{(C_p^0)^2 + (C_p^1)^2 + \dots + (C_p^p)^2 - 2}{p} = \frac{C_{2p}^p - 2}{p}.$$

Do đó số các tập con thỏa mãn yêu cầu bài toán là $\dfrac{C_{2p}^p - 2}{p} + 2$.

---

### Bài toán 3 *(Mở rộng Bài toán IMO 1995)*
Cho $p$ là một số nguyên tố lẻ, số nguyên dương $m \ge p$ và tập $X = \{1, 2, \dots, m\}$. Tìm số tập con gồm $p$ phần tử của tập $X$ sao cho tổng các phần tử của mỗi tập con chia hết cho $p$?

**Lời giải.** Đặt $m = pq + r$, $0 \le r < p \Rightarrow q = \left[\dfrac{m}{p}\right]$. Chia tập $X$ thành các tập như sau:

$$A_1 = \{1, 2, \dots, p\}, \quad A_2 = \{p + 1, p + 2, \dots, 2p\}, \quad \dots,$$

$$A_q = \{(q - 1)p + 1, (q - 1)p + 2, \dots, pq\}, \quad A_{q+1} = \{pq + 1, pq + 2, \dots, pq + r\}.$$

Do $p$ là số nguyên tố lẻ nên $A_1, A_2, \dots, A_q$ là các tập thỏa mãn yêu cầu bài toán.

Xét tập hợp $A \ne A_i, \, \forall i = 1, 2, \dots, q$ thỏa mãn yêu cầu bài toán, dễ thấy $A \ne A_{q+1}$. Tập hợp $A$ gồm có $i_1 + i_2 + \dots + i_{q+1} = p$ phần tử gồm $i_k$ phần tử thuộc tập $A_k, \, k = 1, 2, \dots, q + 1$; kết hợp với $A \ne A_i$ nên $0 \le i_1, i_2, \dots, i_{q+1} < p$.

Theo bài toán 1 thì số tập hợp $A$ bằng

$$\sum_{\substack{i_1 + i_2 + \dots + i_{q+1} = p \\ 0 \le i_1, \dots, i_{q+1} < p}} \frac{C_p^{i_1}C_p^{i_2}\cdots C_p^{i_q}C_r^{i_{q+1}}}{p} = \frac{\displaystyle\sum_{\substack{i_1 + \dots + i_{q+1} = p \\ 0 \le i_1, \dots, i_{q+1} \le p}} C_p^{i_1}C_p^{i_2}\cdots C_p^{i_q}C_r^{i_{q+1}} - q}{p} = \frac{C_{pq+r}^p - q}{p} = \frac{C_m^p - \left[\dfrac{m}{p}\right]}{p}.$$

Vậy số tập con thỏa mãn yêu cầu bài toán là:

$$\frac{C_m^p - \left[\dfrac{m}{p}\right]}{p} + \left[\frac{m}{p}\right].$$

---

### Bài toán 4 *(Baltic Way 2014)*
Cho $p$ là một số nguyên tố và $n$ là một số nguyên dương. Tìm số bộ sắp thứ tự $(a_1, a_2, a_3, a_4)$ thỏa mãn

$$a_1, a_2, a_3, a_4 \in \{0, 1, 2, \dots, p^n - 1\} \quad \text{và} \quad p^n \mid (a_1a_2 + a_3a_4 + 1).$$

**Lời giải.** *Nhận xét.* Nếu $(x, p) = 1 \Rightarrow (x, p^n) = 1 \Rightarrow \{xk \mid k = 0, 1, 2, \dots, p^n - 1\}$ là hệ thặng dư đầy đủ $\pmod{p^n}$.

- **TH1.** Nếu $a_1 \not\equiv 0 \pmod{p}$ thì với mỗi cách chọn $a_3, a_4$ tồn tại duy nhất một số $a_2 \in \{0, 1, 2, \dots, p^n - 1\}$ thỏa mãn $p^n \mid (a_1a_2 + a_3a_4 + 1)$. Do đó số bộ sắp thứ tự $(a_1, a_2, a_3, a_4)$ trong trường hợp này là:

$$\varphi(p^n)\cdot p^n \cdot p^n = p^{3n} - p^{3n - 1}.$$

- **TH2.** Nếu $a_1 \equiv 0 \pmod{p} \Rightarrow a_3, a_4 \not\equiv 0 \pmod{p}$, và với mỗi cách chọn $a_3 \not\equiv 0 \pmod{p}$, $a_2 \in \{0, 1, 2, \dots, p^n - 1\}$ thì tồn tại duy nhất một số $a_4 \in \{0, 1, 2, \dots, p^n - 1\}$, $a_4 \not\equiv 0 \pmod{p}$ thỏa mãn $p^n \mid (a_1a_2 + a_3a_4 + 1)$. Do đó số bộ trong trường hợp này là:

$$\left(p^n - \varphi(p^n)\right)\cdot p^n \cdot \varphi(p^n) = p^{3n - 1} - p^{3n - 2}.$$

Vậy số bộ sắp thứ tự thỏa mãn yêu cầu bài toán là: $p^{3n} - p^{3n - 1} + p^{3n - 1} - p^{3n - 2} = p^{3n} - p^{3n - 2}$.

---

### Bài toán 5 *(Canada Mathematical Olympiad 2014)*
Cho $p$ là một số nguyên tố lẻ. Tìm số bộ số nguyên sắp thứ tự $(a_1, a_2, \dots, a_p)$ thỏa mãn đồng thời các điều kiện sau:
1. $a_1, a_2, \dots, a_p \in \{0, 1, 2, \dots, p - 1\}$;
2. $a_1 + a_2 + \dots + a_p$ không chia hết cho $p$;
3. $a_1a_2 + a_2a_3 + \dots + a_{p-1}a_p + a_pa_1$ chia hết cho $p$.

**Lời giải.** Kí hiệu $A_i, \, i = 0, 1, \dots, p - 1$ là tập hợp các bộ sắp thứ tự $(a_1, a_2, \dots, a_p)$ thỏa mãn điều kiện (1), (2) và thỏa mãn

$$a_1a_2 + a_2a_3 + \dots + a_{p-1}a_p + a_pa_1 \equiv i \pmod{p}.$$

Xét bộ $(a_1, a_2, \dots, a_p) \in A_i$. Do $\left(2(a_1 + a_2 + \dots + a_p), p\right) = 1$ nên $\{2(a_1 + a_2 + \dots + a_p)k \mid k = 0, 1, \dots, p - 1\}$ lập thành một hệ thặng dư đầy đủ $\pmod{p}$. Suy ra với mỗi số $j \in \{0, 1, \dots, p - 1\}$ thì tồn tại số $c \in \{0, 1, \dots, p - 1\}$ sao cho $2(a_1 + a_2 + \dots + a_p)c \equiv j - i \pmod{p}$.

Xét bộ $(a_1 + c, a_2 + c, \dots, a_p + c)$ (lấy theo $\pmod{p}$), bộ này thỏa mãn điều kiện (2) và:

$$(a_1 + c)(a_2 + c) + (a_2 + c)(a_3 + c) + \dots + (a_p + c)(a_1 + c)$$

$$= a_1a_2 + a_2a_3 + \dots + a_pa_1 + 2c(a_1 + a_2 + \dots + a_p) + pc^2 \equiv i + j - i \equiv j \pmod{p}.$$

Suy ra bộ mới thuộc $A_j$. Từ đó

$$|A_0| = |A_1| = \dots = |A_{p-1}| = \frac{|A_0| + |A_1| + \dots + |A_{p-1}|}{p} \quad (*).$$

Mà $|A_0| + |A_1| + \dots + |A_{p-1}|$ là số bộ thỏa mãn (1) và (2), dễ thấy số bộ này bằng $p^{p-1}(p - 1)$. Kết hợp với $(*)$ ta có:

$$|A_0| = \frac{p^{p-1}(p - 1)}{p} = p^{p-2}(p - 1).$$

Vậy số bộ cần tìm bằng $p^{p-2}(p - 1)$.

---

### Bài toán 6
Cho $p$ là một số nguyên tố lẻ. Tìm số bộ số nguyên sắp thứ tự $(a_1, a_2, \dots, a_p)$ thỏa mãn đồng thời các điều kiện sau:
1. $a_1, a_2, \dots, a_p \in \{0, 1, 2, \dots, p - 1\}$;
2. $a_1 + a_2 + \dots + a_p$ không chia hết cho $p$;
3. $a_1^2 + a_2^2 + \dots + a_p^2$ chia hết cho $p$?

**Lời giải.** Kí hiệu $A_i, \, i = 0, 1, \dots, p - 1$ là tập hợp các bộ sắp thứ tự $(a_1, a_2, \dots, a_p)$ thỏa mãn điều kiện (1), (2) và $a_1^2 + a_2^2 + \dots + a_p^2 \equiv i \pmod{p}$.

Xét bộ $(a_1, a_2, \dots, a_p) \in A_i$. Do $\left(2(a_1 + a_2 + \dots + a_p), p\right) = 1$ nên $\{2(a_1 + a_2 + \dots + a_p)k \mid k = 0, 1, \dots, p - 1\}$ lập thành một hệ thặng dư đầy đủ $\pmod{p}$. Với mỗi $j \in \{0, 1, \dots, p - 1\}$, chọn $c \in \{0, 1, \dots, p - 1\}$ sao cho $2(a_1 + a_2 + \dots + a_p)c \equiv j - i \pmod{p}$.

Xét bộ $(a_1 + c, a_2 + c, \dots, a_p + c)$ (lấy theo $\pmod{p}$), ta có:

$$(a_1 + c)^2 + (a_2 + c)^2 + \dots + (a_p + c)^2 = a_1^2 + a_2^2 + \dots + a_p^2 + 2c(a_1 + a_2 + \dots + a_p) + pc^2 \equiv i + j - i \equiv j \pmod{p}.$$

Tương tự bài toán 5, suy ra $|A_0| = |A_1| = \dots = |A_{p-1}| = \dfrac{p^{p-1}(p - 1)}{p} = p^{p-2}(p - 1)$.

Vậy số bộ cần tìm bằng $p^{p-2}(p - 1)$.

---

### Bài toán 7 *(Mở rộng Bài toán Canada Mathematical Olympiad 2014)*
Cho $p$ là một số nguyên tố lẻ và số nguyên dương $n$. Tìm số bộ số nguyên sắp thứ tự $(a_1, a_2, \dots, a_p)$ thỏa mãn đồng thời các điều kiện sau:
1. $a_1, a_2, \dots, a_p \in \{1, 2, \dots, np\}$;
2. $a_1 + a_2 + \dots + a_p$ không chia hết cho $p$;
3. $a_1a_2 + a_2a_3 + \dots + a_{p-1}a_p + a_pa_1$ chia hết cho $p$.

Lời giải bài toán 7 hoàn toàn tương tự bài toán 5.
