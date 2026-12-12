---
layout: thtt_article
title: "Ước số chung lớn nhất, bội số chung nhỏ nhất và liên hệ giữa chúng"
slug: 09-uoc-so-chung-lon-nhat-boi-so-chung-nho-nhat-va-lien-he-giua-chung
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Phạm Thị Thu Hiền (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 506
month: "08"
year: 2019
magazine_pages: "34–40"
pages: [37, 38, 39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/506/09-uoc-so-chung-lon-nhat-boi-so-chung-nho-nhat-va-lien-he-giua-chung/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-tim-hieu-sau-them.webp' | relative_url }}" alt="Mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Các khái niệm ước số chung lớn nhất ($\gcd$) và bội số chung nhỏ nhất ($\operatorname{lcm}$) là những khái niệm cơ bản của số học. Cách đây khoảng 2000 năm, con người đã biết đến thuật toán Euclid nổi tiếng và có lẽ là thuật toán cổ nhất của toán học để tìm ước số chung lớn nhất của hai số nguyên $a$ và $b$ với $b \ne 0$. Với mục đích tìm hiểu sâu hơn sự vận dụng của hai khái niệm này, bài viết tập trung trình bày một số tính chất của ước số chung lớn nhất, bội số chung nhỏ nhất và mối liên hệ giữa chúng cùng các ví dụ điển hình được chọn lọc từ các cuộc thi chọn học sinh giỏi của các nước.

## 1. Ước số chung lớn nhất

**Định nghĩa 1.1.** Cho hai số nguyên $a$ và $b$ trong đó ít nhất một số khác $0$. Số nguyên dương $d$ được gọi là *ước số chung lớn nhất* của $a$ và $b$ nếu: (i) $d \mid a$ và $d \mid b$; (ii) Nếu $c \mid a$ và $c \mid b$ thì $c \mid d$. Kí hiệu là $\gcd(a, b)$ hoặc $(a, b)$. Nếu $\gcd(a, b) = 1$ thì ta nói $a$ và $b$ là hai số nguyên tố cùng nhau.

**Tính chất 1.2.**
- (i) $\gcd(a, b) = d \Leftrightarrow \gcd\!\left(\dfrac{a}{d}, \dfrac{b}{d}\right) = 1$.
- (ii) Với $c \in \mathbb{Z}^+$, $\gcd(ca, cb) = c \cdot \gcd(a, b)$.
- (iii) $\gcd(a, b) = 1$ và $b \mid ac$ thì $b \mid c$.
- (iv) Nếu $\gcd(a, b) = 1$ và $\gcd(a, c) = 1$ thì $\gcd(a, bc) = 1$.
- (v) Nếu $a = bq + r$ thì $\gcd(a, b) = \gcd(b, r)$.
- (vi) Nếu $a = p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}$ và $b = p_1^{\beta_1}p_2^{\beta_2}\cdots p_k^{\beta_k}$ ($\alpha_i, \beta_i \in \mathbb{N}, \alpha_i + \beta_i \ge 1$) thì
  $$\gcd(a, b) = p_1^{\min\{\alpha_1, \beta_1\}} p_2^{\min\{\alpha_2, \beta_2\}} \cdots p_k^{\min\{\alpha_k, \beta_k\}}.$$

Mở rộng cho nhiều số: $\gcd(a_1, a_2, \ldots, a_{n-1}, a_n) = \gcd(\gcd(a_1, a_2, \ldots, a_{n-1}), a_n)$.

**Định lí 1.3 (Bachet – Bézout).** Với hai số nguyên dương $a$ và $b$, luôn tồn tại các số nguyên $x$ và $y$ sao cho $ax + by = \gcd(a, b)$.

**Định lí 1.4.** Với các số nguyên $a, b$ ta có $(a^2, b^2) = (a, b)^2$.

*Chứng minh.* Trước hết chứng minh bổ đề: với $a, b, c \ne 0$, $(a, bc) = (a, (a, b)c)$. Thật vậy, $(a, (a, b)c) \mid (a, b)c \mid bc$ và chia hết $a$ nên $(a, (a, b)c) \mid (a, bc)$. Ngược lại, $(a, bc)$ là ước của $ac$ và $bc$, suy ra $(a, bc) \mid (ac, bc) = c(a, b)$, nên $(a, bc) \mid (a, (a, b)c)$. Vậy $(a, bc) = (a, (a, b)c)$.

Giả sử $(m, n) = 1$. Áp dụng bổ đề hai lần: $(m^2, n^2) = (m^2, (m^2, n)n) = (m^2, (n, (m, n)m)n) = (m^2, n) = (n, (m, n)m) = 1$. Khi đó từ $\left(\dfrac{a}{(a, b)}, \dfrac{b}{(a, b)}\right) = 1$ suy ra $\left(\dfrac{a^2}{(a, b)^2}, \dfrac{b^2}{(a, b)^2}\right) = 1 \Rightarrow (a^2, b^2) = (a, b)^2$.

**Thí dụ 1.5.** *Cho hai số nguyên $a, b$ nguyên tố cùng nhau. Chứng minh rằng $(a + b, a^2 - ab + b^2) = 1$ hoặc $3$.*

*Lời giải.* Đặt $d = (a + b, a^2 - ab + b^2)$. Ta có $d \mid (a + b)^2 - (a^2 - ab + b^2) = 3ab$, nên $d \mid 3b(a + b) - 3ab = 3b^2$ và tương tự $d \mid 3a^2$. Suy ra $d \mid (3a^2, 3b^2) = 3(a, b)^2 = 3$, đpcm.

**Thí dụ 1.6 (1997 Russian Mathematical Olympiad).** *Tìm tất cả các bộ ba số tự nhiên $m, n, l$ thỏa mãn $m + n = (m, n)^2$, $m + l = (m, l)^2$, $n + l = (n, l)^2$.*

*Lời giải.* Đặt $d = \gcd(m, n, l)$, viết $m = dm_1, n = dn_1, l = dl_1$ với $\gcd(m_1, n_1, l_1) = 1$, và $d_{mn} = \gcd(m_1, n_1)$, tương tự $d_{nl}, d_{lm}$. Theo giả thiết $m_1 + n_1 = dd_{mn}^2$, cộng ba đẳng thức được $2(m_1 + n_1 + l_1) = d(d_{mn}^2 + d_{nl}^2 + d_{lm}^2)$. Từ đó $\dfrac{d}{\gcd(d, 2)}$ chia hết $l_1, m_1, n_1 \Rightarrow \dfrac{d}{\gcd(d, 2)} = 1 \Rightarrow d \le 2$. Mặt khác $d_{mn}, d_{nl}, d_{lm}$ đôi một nguyên tố cùng nhau nên đặt $l_1 = l_2 d_{lm} d_{ln}$, $m_1 = m_2 d_{lm} d_{mn}$, $n_1 = n_2 d_{mn} d_{nl}$, suy ra $m_2 d_{lm} + n_2 d_{ln} = dd_{mn}$. Không mất tổng quát giả sử $d_{mn} = \min\{d_{mn}, d_{lm}, d_{ln}\}$:

$$2d_{mn} \ge dd_{mn} = m_2 d_{lm} + n_2 d_{ln} \ge d_{lm} + d_{ln} \ge 2d_{mn}.$$

Suy ra $d = 2$, $m_2 = n_2 = 1$, $d_{mn} = d_{lm} = d_{ln} = 1$, từ đó $m_1 = n_1 = l_1 = 1$, vậy $m = n = l = 2$.

**Thí dụ 1.7.** *Cho dãy Fibonacci $F_1 = F_2 = 1$, $F_{n+2} = F_{n+1} + F_n$ ($n \ge 1$). Chứng minh rằng:*
*(i) $\gcd(F_{n+1}, F_n) = 1$;*
*(ii) Với $s \ge 2, t \ge 1$, $F_{s+t} = F_{s-1}F_t + F_s F_{t+1}$;*
*(iii) Nếu $n \mid m$ thì $F_n \mid F_m$;*
*(iv) $\gcd(F_m, F_n) = F_{\gcd(m, n)}$.*

*Lời giải.* (i) Đặt $d = (F_n, F_{n+1}) \Rightarrow d \mid F_{n-1} \Rightarrow \cdots \Rightarrow d \mid F_1 = 1$. (ii) Quy nạp theo $s$: $s = 2$ hiển nhiên; bước quy nạp $F_{s+t} = F_{s-1+t} + F_{s-2+t} = F_t(F_{s-2} + F_{s-3}) + F_{t+1}(F_{s-1} + F_{s-2}) = F_t F_{s-1} + F_{t+1} F_s$. (iii) Quy nạp theo $k$ với $m = kn$ dùng (ii): $F_{(k+1)n} = F_{n-1}F_{kn} + F_n F_{kn+1}$. (iv) Đặt $d = (F_n, F_m)$ và $a = (m, n)$. Từ (iii) có $F_a \mid d$. Nếu $d > 1$, theo định lí Bézout có $x, y \in \mathbb{Z}$ (trái dấu, giả sử $x \le 0, y > 0$) sao cho $xm + yn = a$. Khi đó $F_{yn} = F_{a - xm} = F_{a-1}F_{-xm} + F_a F_{-xm+1}$. Vì $d \mid F_{yn}$ và $d \mid F_{-xm}$ nên $d \mid F_a F_{-xm+1}$; lại có $(d, F_{-xm+1}) = 1$ (vì $(F_{-xm}, F_{-xm+1}) = 1$), suy ra $d \mid F_a$. Vậy $d = F_a$.

**Thí dụ 1.8.** *Chứng minh không tồn tại số Fibonacci lẻ nào chia hết cho $17$.*

*Lời giải.* Đặt $d = (17, F_n)$ (lẻ). Ta có $(17, F_n) = (34, F_n) = (F_9, F_n) = F_{(9, n)} \in \{F_1, F_3, F_9\} = \{1, 2, 34\}$. Vì $d$ lẻ nên $d = 1$, đpcm.

**Thí dụ 1.9.** *Cho $f(x) \in \mathbb{Z}[x]$, $a_0 = 0$, $a_n = f(a_{n-1})$ ($n \ge 1$). Chứng minh $(a_m, a_n) = |a_{(m, n)}|$. Khi $f(x) = \sum_{i=2}^9 x^i + 2$, hãy tìm $(a_{2016}, a_{2014})$.*

*Lời giải.* Đặt $f_k(x) = f(f(\cdots f(x)\cdots))$ ($k$ lần). Quy nạp theo $q$ chứng minh $a_{nq} \;\vdots\; a_n$ (1.2) nhờ $a_{nq} - a_n = f_n(a_{n(q-1)}) - f_n(0) \;\vdots\; a_{n(q-1)}$. Nếu $m = nq + r$ thì $a_m - a_r = f_r(a_{nq}) - f_r(0) \;\vdots\; a_{nq} \;\vdots\; a_n$, nên $(a_m, a_n) = (a_n, a_r)$. Theo thuật toán Euclid suy ra $(a_m, a_n) = |a_{(m, n)}|$. Với $f(x) = \sum_{i=2}^9 x^i + 2$, ta có $(a_{2016}, a_{2014}) = a_2 = \sum_{i=2}^9 2^i + 2 = 1022$.

## 2. Bội số chung nhỏ nhất

**Định nghĩa 2.1.** Với $a, b \in \mathbb{Z}\setminus\{0\}$, số nguyên dương $k$ là *bội số chung nhỏ nhất* của $a$ và $b$ (kí hiệu $\operatorname{lcm}(a, b)$ hoặc $[a, b]$) nếu: (i) $a \mid k, b \mid k$; (ii) Nếu $a \mid t, b \mid t$ thì $k \mid t$.

**Tính chất 2.2.**
- (i) Nếu $\operatorname{lcm}(a, b) = k$ thì $\gcd\!\left(\dfrac{k}{a}, \dfrac{k}{b}\right) = 1$.
- (ii) $t \cdot \operatorname{lcm}(a, b) = \operatorname{lcm}(ta, tb)$ ($t > 0$).
- (iii) Nếu $d \mid a, d \mid b, d > 0$ thì $\operatorname{lcm}\!\left(\dfrac{a}{d}, \dfrac{b}{d}\right) = \dfrac{\operatorname{lcm}(a, b)}{d}$.
- (iv) $\operatorname{lcm}(a, b) = p_1^{\max\{\alpha_1, \beta_1\}} \cdots p_k^{\max\{\alpha_k, \beta_k\}}$.

Mở rộng: $\operatorname{lcm}(a_1, \ldots, a_n) = \operatorname{lcm}(\operatorname{lcm}(a_1, \ldots, a_{n-1}), a_n)$.

**Thí dụ 2.3.** *Chứng minh $\operatorname{lcm}(1, 2, \ldots, 200) = \operatorname{lcm}(101, 102, \ldots, 200)$.*

*Lời giải.* Tổng quát: đặt $A = \operatorname{lcm}(1, 2, \ldots, 2n)$ và $B = \operatorname{lcm}(n + 1, \ldots, 2n)$. Hiển nhiên $A \;\vdots\; B$. Với mọi $k \in \{1, \ldots, n\}$, trong $k$ số liên tiếp $n + 1, \ldots, n + k$ có một số $a \le 2n$ chia hết cho $k$, nên $B \;\vdots\; a \;\vdots\; k$. Vậy $B \;\vdots\; A \Rightarrow A = B$.

**Thí dụ 2.4.** *Có bao nhiêu bộ ba số nguyên dương $(a, b, c)$ thỏa mãn $\operatorname{lcm}(a, b) = 1000$, $\operatorname{lcm}(b, c) = 2000$, $\operatorname{lcm}(c, a) = 2000$?*

*Lời giải.* Đặt $a = 2^{m_1}5^{n_1}$, $b = 2^{m_2}5^{n_2}$, $c = 2^{m_3}5^{n_3}$. Khi đó $\max\{m_1, m_2\} = 3$, $\max\{m_2, m_3\} = \max\{m_3, m_1\} = 4$ (có $7$ bộ $(m_1, m_2, m_3)$ thỏa mãn) và $\max\{n_1, n_2\} = \max\{n_2, n_3\} = \max\{n_3, n_1\} = 3$ (có $10$ bộ $(n_1, n_2, n_3)$ thỏa mãn). Vậy có $7 \cdot 10 = 70$ bộ số.

**Thí dụ 2.5 (AMM E2686).** *Cho số nguyên dương $n$. Chứng minh rằng $(n + 1)\operatorname{lcm}(C_n^0, C_n^1, \ldots, C_n^n) = \operatorname{lcm}(1, 2, \ldots, n + 1)$.*

*Lời giải.* Với mỗi số nguyên tố $p \le n + 1$, chọn $r$ sao cho $p^r \le n + 1 < p^{r+1}$; số mũ lớn nhất của $p$ ở vế phải là $\beta = r$. Trước hết chứng minh (*): nếu $p^r \le m < p^{r+1}$ thì $p^{r+1} \nmid C_m^k$ ($0 \le k \le m$), bởi theo công thức Legendre số mũ của $p$ trong $C_m^k$ là $\gamma = \sum_{s=1}^r \left(\left\lfloor\dfrac{m}{p^s}\right\rfloor - \left\lfloor\dfrac{k}{p^s}\right\rfloor - \left\lfloor\dfrac{m - k}{p^s}\right\rfloor\right) \le r$. Đặt $a_k = (n + 1)C_n^k = (n - k + 1)C_{n+1}^k = (k + 1)C_{n+1}^{k+1}$. Từ (*) có $p^{r+1}$ không chia hết $C_n^k, C_{n+1}^k, C_{n+1}^{k+1}$; nếu $p^{r+1} \mid a_k$ thì $p$ phải chia hết cả $n + 1, n - k + 1, k + 1$, suy ra $p \mid [(n + 1) - (n - k + 1) - (k + 1)] = -1$ (vô lí). Mặt khác với $k = p^r - 1 \le n$ thì $p^r \mid a_k$. Vậy $\alpha = r = \beta$, đpcm.

**Thí dụ 2.6 (1951 Russian Mathematics Olympiad).** *Cho các số nguyên dương $a_1, a_2, \ldots, a_n < 1000$ và $\operatorname{lcm}(a_i, a_j) > 1000$ với mọi $i \ne j$. Chứng minh $\sum_{i=1}^n \dfrac{1}{a_i} < 2$.*

*Lời giải.* Gọi $k_m$ là số các $a_i \in \left(\dfrac{1000}{m + 1}, \dfrac{1000}{m}\right]$. Mỗi số đó có đúng $m$ bội $\le 1000$, và mọi bội này đôi một phân biệt (do $\operatorname{lcm}(a_i, a_j) > 1000$), suy ra $k_1 + 2k_2 + 3k_3 + \cdots < 1000$. Khi đó $2k_1 + 3k_2 + 4k_3 + \cdots < (k_1 + 2k_2 + \cdots) + (k_1 + k_2 + \cdots) < 1000 + n < 2000$. Do đó

$$\sum_{i=1}^n \frac{1}{a_i} \le k_1 \frac{2}{1000} + k_2 \frac{3}{1000} + k_3 \frac{4}{1000} + \cdots = \frac{2k_1 + 3k_2 + 4k_3 + \cdots}{1000} < 2.$$

## 3. Liên hệ giữa ước chung lớn nhất và bội chung nhỏ nhất

**Định lí 3.1.** Với hai số nguyên dương $m, n$, ta có $mn = \gcd(m, n)\cdot \operatorname{lcm}(m, n)$. *(Chứng minh trực tiếp bằng phân tích thừa số nguyên tố và $\min\{\alpha, \beta\} + \max\{\alpha, \beta\} = \alpha + \beta$.)*

**Nhận xét 3.2.** Với $n \ge 3$, $a_1a_2\cdots a_n = \gcd(a_1, \ldots, a_n)\cdot \operatorname{lcm}(a_1, \ldots, a_n)$ nói chung không đúng (ví dụ $a_1 = a_2 = a_3 = 3$).

**Thí dụ 3.3.** *Cho $m, n \in \mathbb{Z}^+$ thỏa mãn $\operatorname{lcm}(m, n) + \gcd(m, n) = m + n$. Chứng minh một trong hai số chia hết cho số kia.*

*Lời giải.* Đặt $d = \gcd(m, n)$, $m = ad, n = bd$ ($(a, b) = 1$), suy ra $abd + d = ad + bd \Leftrightarrow (a - 1)(b - 1) = 0 \Rightarrow a = 1$ hoặc $b = 1$, đpcm. *(Cách 2: $\operatorname{lcm}(m, n)$ và $\gcd(m, n)$ là hai nghiệm của $x^2 - (m + n)x + mn = 0$ nên $\{\operatorname{lcm}(m, n), \gcd(m, n)\} = \{m, n\}$.)*

**Thí dụ 3.4 (St. Petersburg 2001).** *Cho $m, n \in \mathbb{Z}^+$, $m > n$. Chứng minh $\operatorname{lcm}(m, n) + \operatorname{lcm}(m + 1, n + 1) > \dfrac{2mn}{\sqrt{m - n}}$.*

*Lời giải.* Đặt $m = n + k$. Ta có

$$\operatorname{lcm}(m, n) + \operatorname{lcm}(m + 1, n + 1) > \frac{mn}{\gcd(n + k, n)} + \frac{mn}{\gcd(n + k + 1, n + 1)} = \frac{mn}{\gcd(k, n)} + \frac{mn}{\gcd(k, n + 1)}.$$

Vì $\gcd(k, n)$ và $\gcd(k, n + 1)$ nguyên tố cùng nhau và đều chia hết $k$ nên $\gcd(k, n)\cdot\gcd(k, n + 1) \le k$. Áp dụng BĐT Cauchy:

$$\operatorname{lcm}(m, n) + \operatorname{lcm}(m + 1, n + 1) > 2mn\sqrt{\frac{1}{\gcd(k, n)\cdot\gcd(k, n + 1)}} \ge \frac{2mn}{\sqrt{k}} = \frac{2mn}{\sqrt{m - n}}.$$

**Thí dụ 3.5.** *Cho $a, b, c \in \mathbb{Z}\setminus\{0\}$. Chứng minh: (i) $[a, (b, c)] = ([a, b], [a, c])$; (ii) $(a, [b, c]) = [(a, b), (a, c)]$.*

*Lời giải.* (i) Chứng minh $(a, b, c)\left(\dfrac{b}{(a, b)}, \dfrac{c}{(a, c)}\right) = (b, c)$, suy ra $\dfrac{(b, c)}{(a, b, c)} = \left(\dfrac{b}{(a, b)}, \dfrac{c}{(a, c)}\right)$, kết hợp $(a, b, c) = \dfrac{a(b, c)}{[a, (b, c)]}$ và $\dfrac{b}{(a, b)} = \dfrac{[a, b]}{a}$ suy ra đpcm. (ii) Suy từ (i) bằng Định lí 3.1.

**Thí dụ 3.6.** *Cho $m, n, p \in \mathbb{Z}^+$. Chứng minh:*

$$\text{(i) } [m, n, p] = \frac{mnp(m, n, p)}{(m, n)(n, p)(p, m)}, \qquad \text{(ii) } [m, n, p] = \frac{(m, n, p)[m, n][n, p][p, m]}{mnp}.$$

*Lời giải.* (i) Đặt $d = (m, n, p)$, $m = dx, n = dy, p = dz$ với $(x, y, z) = 1$, đưa về $[x, y, z] = \dfrac{xyz}{(x, y)(y, z)(z, x)}$, tương đương $([x, y], z) = (x, z)(y, z)$, dễ kiểm tra bằng $q = (x, y)$, $x = qx_1, y = qy_1$ với $(x_1, y_1) = 1$ và $(q, z) = 1$. (ii) Suy ra từ (i) và Định lí 3.1.

**Thí dụ 3.7 (USAMO 1972).** *Cho $a, b, c \in \mathbb{Z}^+$. Chứng minh rằng $\dfrac{[a, b, c]^2}{[a, b][b, c][c, a]} = \dfrac{(a, b, c)^2}{(a, b)(b, c)(c, a)}$.*

*Lời giải.*
- **Cách 1.** Nhân hai biểu thức của $[a, b, c]$ từ Thí dụ 3.6(i) và (ii) suy ngay ra đpcm.
- **Cách 2.** Phân tích ra thừa số nguyên tố, quy về đẳng thức số mũ cho ba số không âm $\alpha \le \beta \le \gamma$:
  $$2\max\{\alpha, \beta, \gamma\} - \max\{\alpha, \beta\} - \max\{\beta, \gamma\} - \max\{\gamma, \alpha\} = 2\min\{\alpha, \beta, \gamma\} - \min\{\alpha, \beta\} - \min\{\beta, \gamma\} - \min\{\gamma, \alpha\},$$
  hiển nhiên đúng vì hai vế đều bằng $-\beta - \alpha$? (Chính xác: $2\gamma - \beta - \gamma - \gamma = -\beta$ và $2\alpha - \alpha - \beta - \alpha = -\beta$.)

**Nhận xét 3.8.** Từ ví dụ trên ta có $\dfrac{[a, b][b, c][c, a]}{[a, b, c]^2}$ và $\dfrac{(a, b)(b, c)(c, a)}{(a, b, c)^2}$ là các số nguyên bằng nhau.

## 4. Bài tập đề nghị

- **4.1.** Chứng minh rằng $(a, b)^n = (a^n, b^n)$ với mọi số tự nhiên $n$.
- **4.2.** Cho $a, b, c \in \mathbb{Z}\setminus\{0\}$. Chứng minh $([a, b], [b, c], [c, a]) = [(a, b), (b, c), (c, a)]$.
- **4.3 (1997 Canadian Mathematical Olympiad).** Có bao nhiêu cặp số nguyên dương $(x, y)$ với $x \le y$ thỏa mãn $\gcd(x, y) = 5!$ và $\operatorname{lcm}(x, y) = 50!$?
- **4.4 (1995 Russian Mathematical Olympiad).** Dãy các số tự nhiên $a_1, a_2, \ldots$ thỏa mãn $\gcd(a_i, a_j) = \gcd(i, j)$ với mọi $i \ne j$. Chứng minh $a_i = i$ với mọi $i$.
- **4.5 (AIME 1985).** Cho $a_n = 100 + n^2$ ($n = 1, 2, \ldots$), $d_n = (a_n, a_{n+1})$. Tìm $\max_{n \ge 1} d_n$.
- **4.6.** Cho $a_0 < a_1 < a_2 < \cdots < a_n$ là các số nguyên dương. Chứng minh $\dfrac{1}{\operatorname{lcm}(a_0, a_1)} + \dfrac{1}{\operatorname{lcm}(a_1, a_2)} + \cdots + \dfrac{1}{\operatorname{lcm}(a_{n-1}, a_n)} \le 1 - \dfrac{1}{2^n}$.
- **4.7 (Putnam 1980).** Hỏi có bao nhiêu bộ 4 số $(a, b, c, d)$ thỏa mãn $3^7 7^5 = [a, b, c] = [b, c, d] = [c, d, a] = [d, a, b]$?
