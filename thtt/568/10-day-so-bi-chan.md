---
layout: thtt_article
title: "Dãy số bị chặn"
slug: "day-so-bi-chan"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 568
month: 10
year: 2024
magazine_pages: "38–42"
pages: "38–42"
lang: vi
permalink: /thtt/568/day-so-bi-chan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Với hầu hết các dãy số thì việc chỉ ra tính đơn điệu là không mấy khó khăn, nhưng chứng minh một dãy số bị chặn (hoặc không bị chặn) đôi khi không hề đơn giản. Bài viết giới thiệu một số thí dụ tiêu biểu cùng bài tập luyện tập về tính bị chặn của dãy số.

**Thí dụ 1.** *Cho dãy số thực dương $(a_n)$ ($n = 0, 1, \dots$) xác định bởi*
$$a_{n + 1} = \frac{2}{a_n + a_{n - 1} }, \quad \forall n = 1, 2, \dots$$
*Chứng minh rằng dãy đã cho bị chặn.*

**Lời giải.** Với $a_0, a_1 > 0$, ta thấy:
$$a_2 = \frac{2}{a_1 + a_0} < \begin{cases} \dfrac{1}{a_1}, & \text{khi } a_1 < a_0 \\ \dfrac{1}{a_0}, & \text{khi } a_1 > a_0. \end{cases}$$
Đặt $M = \max\left\{a_0, a_1, \dfrac{1}{a_0}, \dfrac{1}{a_1}\right\}$, suy ra $\dfrac{1}{M} = \min\left\{a_0, a_1, \dfrac{1}{a_0}, \dfrac{1}{a_1}\right\}$. Ta chứng minh bằng quy nạp:
$$\frac{1}{M} \le a_{n - 1}, a_n \le M, \quad \forall n = 1, 2, \dots \quad (*).$$
Với $n = 1$, $(*)$ đúng. Giả sử $(*)$ đúng với $n = k \ge 1$, tức là $\dfrac{1}{M} \le a_{k - 1}, a_k \le M$. Khi đó:
$$a_{k + 1} = \frac{2}{a_k + a_{k - 1} } \le \frac{2}{\dfrac{1}{M} + \dfrac{1}{M} } = M; \qquad a_{k + 1} = \frac{2}{a_k + a_{k - 1} } \ge \frac{2}{M + M} = \frac{1}{M}.$$
Vậy dãy $(a_n)$ bị chặn.

**Thí dụ 2.** *Cho dãy số thực $(a_n)$ ($n = 1, 2, \dots$) thỏa mãn $0 \le a_n + 7a_{n + 1} + 10a_{n + 2} \le 9$, $\forall n \ge 1$. Chứng minh rằng dãy $(a_n)$ bị chặn.*

**Lời giải.** Từ giả thiết với $n = 1$:
$$\frac{-a_1 - 7a_2}{10} \le a_3 \le \frac{9 - a_1 - 7a_2}{10} \Rightarrow |a_3| \le \max\left\{\frac{|a_1| + 7|a_2|}{10};\; \frac{9 + |a_1| + 7|a_2|}{10}\right\}.$$
Đặt $M = \max\{|a_1|;\; |a_2|;\; 9\}$, ta có $|a_3| \le \max\left\{\dfrac{8M}{10};\; \dfrac{9M}{10}\right\} < M$. Bằng quy nạp, giả sử $|a_k| \le M$ với mọi $k = 1, \dots, n - 1$, khi đó:
$$|a_n| \le \max\left\{\frac{|a_{n - 2}| + 7|a_{n - 1}|}{10};\; \frac{9 + |a_{n - 2}| + 7|a_{n - 1}|}{10}\right\} \le \max\left\{\frac{8M}{10};\; \frac{9M}{10}\right\} < M.$$
Vậy $|a_n| \le M$ với mọi $n \ge 1$, tức dãy $(a_n)$ bị chặn.

**Thí dụ 3.** *Cho dãy số thực $(x_n)$ ($n = 1, 2, \dots$) xác định bởi $x_{n + 1} = x_n + \dfrac{x_n^2}{n^2}$, $\forall n \ge 1$, trong đó $0 < x_1 < 1$. Chứng minh rằng dãy $(x_n)$ bị chặn.*

**Lời giải.** Dễ thấy $x_n > 0$ và tăng với mọi $n \ge 1$. Quy nạp ta thấy $x_2 = x_1 + x_1^2 < 2x_1$, $x_3 = x_2 + \dfrac{x_2^2}{4} < 2x_1 + x_1^2 < 3x_1$, $\dots$, suy ra $x_n < nx_1$ với mọi $n \ge 2$.

Chọn $m$ đủ lớn sao cho $x_1 < 1 - \dfrac{1}{m}$, khi đó $x_m < mx_1 < m - 1$. Lại có:
$$\frac{1}{x_n} - \frac{1}{x_{n + 1} } = \frac{\dfrac{x_n^2}{n^2} }{x_n x_{n + 1} } < \frac{1}{n^2} < \frac{1}{n(n - 1)}.$$
Do đó với mọi $n > m$:
$$\frac{1}{x_m} - \frac{1}{x_n} = \sum_{k = m}^{n - 1}\left(\frac{1}{x_k} - \frac{1}{x_{k + 1} }\right) < \sum_{k = m}^{n - 1}\frac{1}{k(k - 1)} = \frac{1}{m - 1} - \frac{1}{n - 1} < \frac{1}{m - 1}.$$
Suy ra $\dfrac{1}{x_n} > \dfrac{1}{x_m} - \dfrac{1}{m - 1} > 0 \Rightarrow x_n < \dfrac{(m - 1)x_m}{(m - 1) - x_m}$, $\forall n > m$. Vậy dãy bị chặn.

**Thí dụ 4.** *Cho dãy $(a_n)_{n \ge 1}$ xác định bởi $a_1 = a \in [1; 2]$ và $a_{n + 1} = (a_1 + a_2 + \dots + a_n - 2)^2$, $n = 1, 2, \dots$. Đặt $S_n = a_1 + a_2 + \dots + a_n$. Chứng minh dãy $(S_n)_{n \ge 1}$ bị chặn.*

**Lời giải.** Ta có $S_{n + 1} - S_n = (S_n - 2)^2 \Rightarrow S_{n + 1} = f(S_n) = S_n^2 - 3S_n + 4$. Khảo sát $f(x) = x^2 - 3x + 4$ trên $[1; 2]$ có $f'(x) = 2x - 3 = 0 \Leftrightarrow x = \dfrac{3}{2}$, suy ra $\dfrac{7}{4} \le f(x) \le 2$ với mọi $x \in [1; 2]$. Do $S_1 = a \in [1; 2]$, quy nạp suy ra $S_n \in \left[\dfrac{7}{4}; 2\right] \subset [1; 2]$ với mọi $n \ge 2$. Vậy $(S_n)$ bị chặn.

**Thí dụ 5.** *Giả sử đa thức $f(x) \in \mathbb{Q}[x]$ có bậc không bé hơn $2$ và dãy số hữu tỷ $a_1, a_2, \dots$ thỏa mãn $f(a_{n + 1}) = a_n$, $n = 1, 2, \dots$. Chứng minh dãy $(a_n)$ bị chặn.*

**Lời giải.** Do $\deg f \ge 2$ nên $\lim_{x \to \infty} \dfrac{|f(x)|}{|x|} = +\infty$; do đó tồn tại $M \ge |a_1|$ sao cho khi $|x| \ge M$ thì $|f(x)| \ge |x|$. Ta chứng minh $|a_n| \le M$, $\forall n \ge 1$. Thật vậy, nếu tồn tại $a_n$ sao cho $|a_n| > M$ thì $|a_{n - 1}| = |f(a_n)| \ge |a_n| > M$, tương tự $|a_{n - 2}| \ge |a_{n - 1}| > M, \dots$, suy ra $|a_1| > M$, vô lý! Vậy $(a_n)$ bị chặn.

**Thí dụ 6.** *Cho $a_0, a_1, a_2, \dots$ là dãy số thực thỏa mãn $a_n = |a_{n + 1} - a_{n + 2}|$, $\forall n \ge 0$, trong đó $a_0, a_1$ là hai số thực dương khác nhau. Hỏi dãy có bị chặn không?*

**Lời giải.** Dãy không bị chặn. Từ giả thiết, $a_n > 0$ và $a_{n + 1} = a_n + a_{n - 1}$ hoặc $a_{n + 1} = a_n - a_{n - 1}$. Nếu $a_n < a_{n - 1}$ thì $a_{n + 1} > \max\{a_n, a_{n - 1}\}$. Loại bỏ mọi số hạng $a_n < a_{n - 1}$ ta thu được dãy con tăng thực sự $(b_m)_{m \in \mathbb{N} }$. Xét $b_{m + 1} = a_{n + 2}$ ($a_{n + 2} > a_{n + 1}$):
- Nếu $a_{n + 1} > a_n$: $b_m = a_{n + 1}$, $b_{m - 1} \ge a_{n - 1} \Rightarrow b_{m + 1} - b_m = a_n = a_{n + 1} - a_{n - 1} = b_m - a_{n - 1} \ge b_m - b_{m - 1}$.
- Nếu $a_{n + 1} < a_n$: $b_m = a_n$, $b_{m - 1} \ge a_{n - 1} \Rightarrow b_{m + 1} - b_m = a_{n + 1} = a_n - a_{n - 1} = b_m - a_{n - 1} \ge b_m - b_{m - 1}$.

Vậy $b_{m + 1} - b_m \ge b_m - b_{m - 1}$, $\forall m \ge 2$, suy ra $b_m \ge (m - 1)(b_1 - b_0) \to +\infty$. Dãy không bị chặn.

**Thí dụ 7.** *Dãy $p_1, p_2, p_3, \dots$ xác định bởi $p_1, p_2$ nguyên tố và $p_n$ là ước số nguyên tố lớn nhất của $p_{n - 1} + p_{n - 2} + 2000$. Chứng minh dãy này bị chặn.*

**Lời giải.** Đặt $b_n = \max\{p_n, p_{n + 1}\}$, $n \ge 1$. Trước hết chứng minh $p_{n + 2} \le b_n + 2002$ $(*)$:
- Nếu $p_n = 2$ hoặc $p_{n + 1} = 2$: $p_{n + 2} \le p_n + p_{n + 1} + 2000 \le b_n + 2002$.
- Nếu $p_n, p_{n + 1}$ đều lẻ: $p_n + p_{n + 1} + 2000$ chẵn, nên $p_{n + 2} \le \dfrac{p_n + p_{n + 1} + 2000}{2} \le b_n + 1000$.

Chọn $k$ đủ lớn sao cho $b_1 \le k \cdot 2003! + 1$. Ta quy nạp $b_n \le k \cdot 2003! + 1$, $\forall n$ $(**)$. Nếu đúng với $n$, thì $b_{n + 1} \le b_n + 2002 \le k \cdot 2003! + 2003$. Nếu $b_{n + 1} > k \cdot 2003! + 1$, đặt $m = b_{n + 1} - k \cdot 2003!$, ta có $1 < m \le 2003$, suy ra $m \mid 2003!$, nên $m \mid (k \cdot 2003! + m) = b_{n + 1}$, mâu thuẫn vì $b_{n + 1}$ nguyên tố! Vậy $p_n \le b_n \le k \cdot 2003! + 1$, $\forall n$.

**Thí dụ 8.** *Cho số nguyên $m \ge 2$ và các số thực $a > 0$, $b \ne 0$. Xét dãy $(x_n)$ xác định bởi $x_1 = b$, $x_{n + 1} = ax_n^m + b$, $n = 1, 2, \dots$. Chứng minh rằng:*
a) *Khi $b < 0$ và $m$ chẵn, $(x_n)$ bị chặn khi và chỉ khi $ab^{m - 1} \ge -2$.*
b) *Khi $b < 0$ và $m$ lẻ hoặc khi $b > 0$, $(x_n)$ bị chặn khi và chỉ khi $ab^{m - 1} \le \dfrac{(m - 1)^{m - 1} }{m^m}$.*

**Lời giải.**
a) Khi $b < 0$, $m$ chẵn: nếu $ab^{m - 1} < -2$ thì $x_2 = ab^m + b > -b > 0$ và $x_3 = ax_2^m + b > x_2 > 0$, suy ra $x_{n + 1} > x_n > -b$ với mọi $n > 2$. Khi đó
$$x_{n + 2} - x_{n + 1} = a(x_{n + 1} - x_n)(x_{n + 1}^{m - 1} + \dots + x_n^{m - 1}) > am(-b)^{m - 1}(x_{n + 1} - x_n) > 2m(x_{n + 1} - x_n) > x_{n + 1} - x_n,$$
nên dãy không bị chặn. Ngược lại, nếu $ab^{m - 1} \ge -2$, quy nạp ta có $x_n \in [b; -b]$ với mọi $n$ (vì $0 \le x_n^m \le b^m \Rightarrow b \le x_{n + 1} \le ab^m + b \le -b$), nên dãy bị chặn.

b) Với $b > 0$: $x_n > 0$ và tăng. Nếu $ax^m + b = x$ vô nghiệm dương thì $t = \min_{(0; +\infty)}(ax^m + b - x) > 0 \Rightarrow x_{n + 1} \ge x_n + t$, dãy không bị chặn. Nếu có nghiệm dương $x_0$, quy nạp suy ra $x_n \le x_0$, dãy bị chặn. Theo AM-GM:
$$ax^{m - 1} + \frac{b}{x} = ax^{m - 1} + \underbrace{\frac{b}{(m - 1)x} + \dots + \frac{b}{(m - 1)x} }_{m - 1 \text{ số hạng} } \ge m\sqrt[m]{\frac{ab^{m - 1} }{(m - 1)^{m - 1} } }.$$
Do đó tồn tại nghiệm dương khi và chỉ khi $m\sqrt[m]{\dfrac{ab^{m - 1} }{(m - 1)^{m - 1} } } \le 1 \Leftrightarrow ab^{m - 1} \le \dfrac{(m - 1)^{m - 1} }{m^m}$. Khi $b < 0$ và $m$ lẻ, đặt $y_n = -x_n$ ta quy về trường hợp $b > 0$.

**Thí dụ 9.** *Cho $a > 1$ là số thực tùy ý. Hãy xây dựng dãy vô hạn và bị chặn $x_0, x_1, x_2, \dots$ sao cho $|x_n - x_m|\cdot|n - m|^a \ge 1$ với mọi cặp số nguyên không âm phân biệt $n, m$.*

**Lời giải.** Đặt $x_n = c\left(n\sqrt{2} - \left[n\sqrt{2}\right]\right)$ với $c > 0$. Với $n > m$, đặt $p = \left[n\sqrt{2}\right] - \left[m\sqrt{2}\right] < (n - m)\sqrt{2} + 1$. Ta có:
$$|x_n - x_m| = c\left|(n - m)\sqrt{2} - p\right| = \frac{\left|2(n - m)^2 - p^2\right|c}{(n - m)\sqrt{2} + p} \ge \frac{c}{(n - m)\sqrt{2} + p} \ge \frac{c}{4(n - m)}.$$
Chọn $c = 4$, ta được $(n - m)|x_n - x_m| \ge 1 \Rightarrow (n - m)^a|x_n - x_m| \ge 1$ với mọi $a > 1$.

## Bài tập luyện tập

**1.** Cho $a \in \mathbb{R}^+$ và dãy $(x_n)$ xác định bởi $x_1 = a$, $x_{n + 1} = x_n + \dfrac{\sqrt{x_n} }{n^2}$, $n = 1, 2, \dots$. Chứng minh rằng $(x_n)$ bị chặn.

**2.** Cho dãy số $(x_n)$ thỏa mãn $|x_n - x_m| > \dfrac{1}{n}$, $\forall m, n \in \mathbb{N}^*$, $n < m$. Chứng minh rằng $(x_n)$ không bị chặn.

**3.** *(IMO SL 2003)* Xét các cặp dãy số thực dương $a_1 \ge a_2 \ge \dots$, $b_1 \ge b_2 \ge \dots$ và các tổng $A_n = \sum_{k=1}^n a_k$, $B_n = \sum_{k=1}^n b_k$, $C_n = \sum_{k=1}^n c_k$ với $c_i = \min\{a_i, b_i\}$.
a) Tồn tại hay không một cặp $(a_i), (b_i)$ sao cho $(A_n)$ và $(B_n)$ không bị chặn trong khi $(C_n)$ bị chặn?
b) Câu trả lời cho (a) có thay đổi không nếu thêm giả thiết $b_i = \dfrac{1}{i}$?

**4.** *(CRUX V40.N3)* Cho $a > 0$, dãy $(a_n)_{n \ge 1}$ xác định bởi $a_1 = a$ và $a_{n + 1} = a_n + \{a_n\}$ ($\{x\}$ là phần lẻ của $x$). Tìm tất cả $a > 0$ sao cho $(a_n)$ bị chặn.

**5.** Cho $(a_n)_{n \ge 1}$ là dãy giảm các số dương. Đặt $S_n = a_1 + \dots + a_n$ và $b_n = \dfrac{1}{a_{n + 1} } - \dfrac{1}{a_n}$. Chứng minh nếu $(S_n)$ hội tụ thì $(b_n)$ không bị chặn.

**6.** Cho hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(1) = 1$ và $f(k) = kf(d)$ với mọi $k \in \mathbb{N}^*$, $3^{d - 1} \le k < 3^d$, $d \in \mathbb{N}^*$. Đặt $x_n = \sum_{k = 1}^n \dfrac{1}{f(k)}$. Chứng minh $(x_n)$ không bị chặn.

**7.** *(IMO SL 2007)* Cho $c > 2$ và dãy không âm $a(1), a(2), \dots$ thỏa mãn $a(m + n) \le 2a(m) + 2a(n)$, $\forall m, n \ge 1$, và $a(2^k) \le \dfrac{1}{(k + 1)^c}$, $\forall k \ge 0$. Chứng minh dãy $a(n)$ bị chặn.

**8.** *(VN TST 1993)* Cho số nguyên $k > 1$. Với mỗi số nguyên $n > 1$, đặt $f(n) = k \cdot n\left(1 - \dfrac{1}{p_1}\right)\cdots\left(1 - \dfrac{1}{p_r}\right)$ với $p_1, \dots, p_r$ là tất cả các ước nguyên tố phân biệt của $n$. Tìm tất cả $k$ để dãy $x_0 = a$, $x_{m + 1} = f(x_m)$ bị chặn với mọi số nguyên $a > 1$.

**9.** *(IMO SL 2017)* Cho dãy số thực $a_1, a_2, \dots$ thỏa mãn $a_n = -\max_{i + j = n}(a_i + a_j)$ với mọi $n > 2017$. Chứng minh dãy bị chặn.

**10.** Cho dãy vô hạn số thực $x_1, x_2, \dots$ thỏa mãn $x_n = -\max_{i_1 + i_2 + \dots + i_j = n}(x_{i_1} + x_{i_2} + \dots + x_{i_j})$ với mọi $n > 2017$. Chứng minh dãy bị chặn.
