---
layout: thtt_article
title: "Một số bài toán tìm cực trị của biểu thức nguyên"
slug: "01-mot-so-bai-toan-tim-cuc-tri-cua-bieu-thuc-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 427
month: "01"
year: 2013
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/427/01-mot-so-bai-toan-tim-cuc-tri-cua-bieu-thuc-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bài này đưa ra vài dạng biểu thức nguyên (tức là biểu thức chứa các số nguyên, biến số nguyên và lấy giá trị nguyên) rồi tìm giá trị lớn nhất (GTLN) hoặc tìm giá trị nhỏ nhất (GTNN) của biểu thức đó. Dựa vào dạng của mỗi biểu thức nguyên và các điều kiện xác định giá trị của biến số nguyên mà ta phát hiện ra cách tìm GTLN hoặc GTNN của biểu thức nguyên đó.

**Bài toán 1.** *Cho $n$ ($n \ge 2$) số nguyên dương $a_1, a_2, \dots, a_n$. Với mỗi số tự nhiên $t$ xét tổng*

$$S_t = (t - a_1)^2 + (t - a_2)^2 + \dots + (t - a_n)^2.$$

*Xác định các giá trị của $t$ sao cho tổng $S_t$ có giá trị nhỏ nhất.*

**Lời giải.** Biến đổi

$$S_t = nt^2 - 2(a_1 + a_2 + \dots + a_n)t + a_1^2 + a_2^2 + \dots + a_n^2.$$

Đặt $b = a_1 + a_2 + \dots + a_n \ge n$ và $R_t = nt^2 - 2bt$. Ta thấy $S_t$ nhỏ nhất $\Leftrightarrow R_t$ nhỏ nhất.

Ta biến đổi $R_t = nt\left(t - \frac{2b}{n}\right) = n\left(t - \frac{b}{n}\right)^2 - \frac{b^2}{n}$.

Do $b, n$ không đổi nên $R_t$ lấy giá trị không dương khi $0 \le t \le \frac{2b}{n}$; hơn nữa $R_t$ nhỏ nhất khi và chỉ khi $V_t = \left|t - \frac{b}{n}\right|$ nhỏ nhất. Giả sử $\frac{b}{n} = c + u$ với $c$ là số nguyên dương và $0 \le u < 1$ thì $V_t = |t - c - u|$.

Xét các giá trị của số nguyên $t$ gần với số $c$:

- Hoặc $t = c - k$ với số nguyên $k \ge 0$ thì $V_t = k + u$ nhỏ nhất khi $k = 0$, tức là khi $V_1 = u$;
- Hoặc $t = c + k$ với số nguyên $k \ge 1$ thì $V_t = k - u$ nhỏ nhất khi $k = 1$, tức là khi $V_2 = 1 - u$.

Xét các giá trị của $V_1$ và $V_2$ ứng với giá trị của $u$:

a) Với $u = \frac{1}{2}$ thì $V_1 = V_2 = \frac{1}{2}$ nhỏ nhất, lúc đó lấy $t = c$ hoặc $t = c + 1$ đều có $R_t = -nc^2 - nc$ nhỏ nhất.

b) Với $0 \le u < \frac{1}{2}$ thì $V_1 < V_2$ nên $V_1 = u$ nhỏ nhất, lấy $t = c$ thì $R_t = nc^2 - 2bc$ nhỏ nhất.

c) Với $\frac{1}{2} < u < 1$ thì $V_1 > V_2$ nên $V_2 = 1 - u$ nhỏ nhất, lấy $t = c + 1$ thì $R_t = n(c + 1)^2 - 2b(c + 1)$ nhỏ nhất.

Từ giá trị nhỏ nhất của $R_t$ suy ra giá trị nhỏ nhất của $S_t = R_t + a_1^2 + a_2^2 + \dots + a_n^2$. $\blacksquare$

**Bài toán 2.** *Cho $4$ số nguyên dương $a_1, a_2, a_3, a_4$ và $a_1 < a_2 < a_3 < a_4$. Thay đổi vị trí của $a_1, a_2, a_3, a_4$ thành $b_1, b_2, b_3, b_4$ và xét tổng*

$$S_b = (b_1 - b_2)^2 + (b_2 - b_3)^2 + (b_3 - b_4)^2 + (b_4 - b_1)^2.$$

*Hãy xác định một dãy số $b_1, b_2, b_3, b_4$ sao cho*
*a) Tổng $S_b$ có giá trị nhỏ nhất.*
*b) Tổng $S_b$ có giá trị lớn nhất.*

**Lời giải.** Biến đổi $S_b = 2(b_1^2 + b_2^2 + b_3^2 + b_4^2) - 2(b_1b_2 + b_2b_3 + b_3b_4 + b_4b_1)$ hay $S_b = 2(b_1^2 + b_2^2 + b_3^2 + b_4^2) - 2T_b$ trong đó $T_b = b_1b_2 + b_2b_3 + b_3b_4 + b_4b_1$.

Từ giả thiết $a_1 < a_2 < a_3 < a_4$ ta có $(a_4 - a_1)(a_3 - a_2) > 0$ suy ra $a_1a_2 + a_3a_4 > a_1a_3 + a_2a_4$ và từ $(a_4 - a_3)(a_2 - a_1) > 0$ suy ra $a_1a_3 + a_2a_4 > a_1a_4 + a_2a_3$.

Do đó $a_1a_2 + a_3a_4 > a_1a_3 + a_2a_4 > a_1a_4 + a_2a_3$.

a) Tổng $S_b$ là nhỏ nhất $\Leftrightarrow$ tổng $T_b$ là lớn nhất. Từ giả thiết $a_1 < a_2 < a_3 < a_4$ và các bất đẳng thức trên rút ra để tổng $T_b$ là lớn nhất thì $T_b$ phải chứa số hạng $a_1a_2 + a_3a_4$. Tiếp theo xét hai dãy số $a_1, a_2, a_3, a_4$ và $a_1, a_2, a_4, a_3$, cũng do bất đẳng thức trên, chọn dãy $a_1, a_2, a_4, a_3$ thì tổng $T_b$ là lớn nhất. Vậy tổng $S_b = (a_1 - a_2)^2 + (a_2 - a_4)^2 + (a_4 - a_3)^2 + (a_3 - a_1)^2$ là nhỏ nhất.

b) Tổng $S_b$ là lớn nhất $\Leftrightarrow$ tổng $T_b$ là nhỏ nhất. Từ giả thiết và các bất đẳng thức trên rút ra để tổng $T_b$ là nhỏ nhất thì $T_b$ phải chứa số hạng $a_1a_4 + a_2a_3$. Tiếp theo xét hai dãy số $a_1, a_4, a_3, a_2$ và $a_1, a_4, a_2, a_3$, cũng do bất đẳng thức trên, chọn dãy $a_1, a_4, a_2, a_3$ thì tổng $T_b$ là nhỏ nhất. Vậy tổng $S_b = (a_1 - a_4)^2 + (a_4 - a_2)^2 + (a_2 - a_3)^2 + (a_3 - a_1)^2$ là lớn nhất. $\blacksquare$

**Bài toán 3.** *Cho số nguyên $k$ lớn hơn $3$. Phân tích số $k$ thành tổng $k = a_1 + a_2 + \dots + a_n$ với $n \ge 2$ và $a_i \ge 1$ ($i = 1, 2, \dots, n$). Xét tổng*

$$P_n = a_1a_2 + a_2a_3 + a_3a_4 + \dots + a_ia_{i+1} + \dots + a_{n-1}a_n.$$

*Xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho tổng $P_n$ có giá trị lớn nhất.*

**Lời giải.** Giả sử được rằng $1 \le a_1 \le a_2 \le \dots \le a_n$. Ta có

$$\begin{aligned}
P_n &= a_1a_2 + a_2a_3 + \dots + a_ia_{i+1} + \dots + a_{n-2}a_{n-1} + a_{n-1}a_n \\
&\le a_1a_n + a_2a_n + \dots + a_ia_n + \dots + a_{n-2}a_n + a_{n-1}a_n \\
&= a_n(a_1 + a_2 + \dots + a_{n-1}) = a_n(k - a_n).
\end{aligned}$$

Giả sử có $1 \le a \le b$ với $a + b = k$. Ta có

$$4ab = (a + b)^2 - (b - a)^2 = k^2 - (b - a)^2. \tag{*}$$

Vì số $k$ cho trước không đổi nên hiệu $b - a$ càng nhỏ thì tích $ab$ càng lớn.

Xét hai trường hợp đối với $k$ khi $n = 2$:

- Nếu $k$ chẵn, $k = 2m = m + m$ ($m \ge 2$). Chọn $a_1 = a_2 = m$ thì $P_n = m^2$ là số lớn nhất.
- Nếu $k$ lẻ, $k = 2m + 1 = m + (m + 1)$ ($m \ge 1$). Chọn $a_1 = m$ và $a_2 = m + 1$ thì $P_n = m(m + 1)$ là số lớn nhất. $\blacksquare$

*Nhận xét.* Trong hai bài toán 2, 3 thì vai trò các số trong dãy không bình đẳng nên cần sắp thứ tự dãy số đã cho rồi xét từng số hạng của tổng, nếu gặp số hạng nào làm cho tổng chưa đạt GTLN (hoặc GTNN) thì thay số hạng đó bởi số hạng khác khiến tổng đạt được GTLN (hoặc GTNN) và cứ tiếp tục như thế cho đến khi xét hết các số hạng.

**Bài toán 4.** *Cho số nguyên $k$ lớn hơn $3$. Phân tích số $k$ thành tổng $k = a_1 + a_2 + \dots + a_n$ với $n \ge 2$ và $a_i \ge 2$ ($i = 1, 2, \dots, n$). Xét tích $T_n = a_1a_2 \dots a_n$. Xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho*
*a) Tích $T_n$ có giá trị nhỏ nhất;*
*b) Tích $T_n$ có giá trị lớn nhất.*

**Lời giải.**

a) Xét tích $T_n = a_1a_2 \dots a_n$ nhỏ nhất:

- Nếu trong tích $T_n$ có nhiều hơn hai thừa số thì ta thay tích hai thừa số $ab$ bởi một thừa số là $a + b$ thì do $(a - 1)(b - 1) \ge 1$ nên $ab \ge a + b$, lúc đó tích mới sẽ không lớn hơn.
- Vậy chỉ xét tích $T_n$ có hai thừa số. Giả sử có $2 \le a \le b$ với $a + b = k$. Sử dụng đẳng thức $(*)$ ở Bài toán 3 ta thấy tích $ab$ càng nhỏ $\Leftrightarrow$ hiệu $b - a$ càng lớn. Do $a_i \ge 2$ ($i = 1, 2$) nên khi $k = 2 + (k - 2)$ thì được tích $T_n$ nhỏ nhất bằng $T_n = 2(k - 2)$.

b) Xét tích $T_n = a_1a_2 \dots a_n$ lớn nhất:

- Trong các số $a_i$ không chọn số $4$, vì khi thay $4 = 2 + 2$ bởi $2 \cdot 2 = 4$ thì tích không đổi.
- Trong các số $a_i$ không có số $a$ lớn hơn $4$, vì khi thay $a = 2 + (a - 2)$, do $2(a - 2) = 2a - 4 > a$ thì tích mới sẽ lớn hơn.
- Trong các số $a_i$ không có nhiều hơn hai số $2$, vì nếu có ba số $2$ thì thay chúng bởi hai số $3$ sẽ có $3 \cdot 3 = 9 > 8 = 2 \cdot 2 \cdot 2$, lúc đó tích mới sẽ lớn hơn.

Vậy trong các số $a_i$ ($i = 1, 2, \dots, n$) chỉ có nhiều nhất là hai số $2$, còn lại gồm toàn số $3$:

- Nếu $k = 3m$ ($m \ge 1$) thì $k = 3 + 3 + \dots + 3$ (gồm $m$ số $3$) và tích lớn nhất bằng $T_n = 3^m$.
- Nếu $k = 3m + 1$ ($m \ge 1$) thì $k = 2 + 2 + 3 + 3 + \dots + 3$ (gồm $m - 1$ số $3$) và tích lớn nhất bằng $T_n = 2^2 \cdot 3^{m-1}$.
- Nếu $k = 3m + 2$ ($m \ge 1$) thì $k = 2 + 3 + 3 + \dots + 3$ (gồm $m$ số $3$) và tích lớn nhất bằng $T_n = 2 \cdot 3^m$. $\blacksquare$

**Bài toán 5.** *Cho hợp số $k$. Phân tích số $k$ thành tích $k = a_1a_2 \dots a_n$ với $n \ge 2$ và $a_i \ge 2$ ($i = 1, 2, \dots, n$). Xét tổng $S_n = a_1 + a_2 + \dots + a_n$. Xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho*
*a) Tổng $S_n$ có giá trị lớn nhất;*
*b) Tổng $S_n$ có giá trị nhỏ nhất.*

**Lời giải.**

a) Xét tổng $S_n = a_1 + a_2 + \dots + a_n$ lớn nhất:

- Nếu trong tổng $S_n$ có nhiều hơn hai số hạng, khi ta thay tổng hai số hạng $a + b$ bởi một số hạng $ab$ thì $ab \ge a + b$ do $(a - 1)(b - 1) \ge 1$, tổng sẽ không nhỏ hơn. Cứ làm như thế.
- Vậy chỉ xét các tổng $S_n$ có hai số hạng. Giả sử $k = ab = cd$ với $a < c \le d < b$.

Ta có $d(c - a) = cd - ad = ab - ad = a(b - d) < d(b - d) \Rightarrow c - a < b - d \Rightarrow c + d < a + b$.

Khi $k = ab$ với $a > 1$ là ước số nhỏ nhất của hợp số $k$ thì tổng lớn nhất là $S_n = a + b$.

*Cách lập luận khác* khi tổng có hai số hạng là sử dụng đẳng thức $(*)$ ở Bài toán 3.

b) Ta sẽ chỉ ra rằng tổng $S_n = a_1 + a_2 + \dots + a_n$ là nhỏ nhất khi mọi số hạng $a_i$ đều là số nguyên tố.

- Nếu có số hạng là $4$, khi ta thay $4 = 2 \cdot 2$ bởi tổng $2 + 2$ thì tổng $S_n$ không đổi.
- Nếu tồn tại số hạng $a_1 = ab$ là hợp số với $a \ge 2$ và $b \ge 3$. Ta có $(a - 1)(b - 1) \ge 2$ nên $ab \ge a + b + 1$ suy ra $ab > a + b$, lúc đó tổng $S_n = a_1 + a_2 + \dots + a_n = ab + a_2 + \dots + a_n > a + b + a_2 + \dots + a_n = S$. Ta thấy $S < S_n$. Tiếp tục như thế cho tới khi trong tổng đang xét không còn số hạng nào là hợp số nữa.
- Như vậy khi hợp số $k$ có sự phân tích tiêu chuẩn thành các số nguyên tố là $k = p_1^u p_2^v \dots p_r^t$ thì tổng $S_n$ nhỏ nhất là $S_n = up_1 + vp_2 + \dots + tp_r$. $\blacksquare$

*Nhận xét.* Trong hai bài toán 4, 5 thì vai trò các số trong dãy là bình đẳng nên không cần sắp thứ tự dãy số đã cho, sau đó xét từng số hạng của tổng (hoặc từng thừa số của tích), nếu gặp số hạng nào (hoặc thừa số nào) làm cho tổng (hoặc tích) chưa đạt GTLN (hoặc GTNN) thì thay số đó bởi số khác khiến tổng (hoặc tích) cần xét đạt được GTLN (hoặc GTNN) và cứ tiếp tục như thế cho đến khi xét hết các số hạng (hoặc các thừa số).

## Bài tập

1. Hãy tìm các số nguyên dương $n$ để mỗi biểu thức sau có giá trị nguyên dương nhỏ nhất, có giá trị nguyên dương lớn nhất:
   a) $A = -n^2 + 9n - 8$;
   b) $B = -2n^2 + 23n - 38$.
2. Xác định các số nguyên $t$ sao cho tổng $S_t = (t - 2)^2 + (t - 3)^2 + (t - 5)^2 + (t - 7)^2$ có giá trị nhỏ nhất.
3. Cho dãy số $2, 4, 9, 12$. Xét tổng $S_b = (b_1 - b_2)^2 + (b_2 - b_3)^2 + (b_3 - b_4)^2 + (b_4 - b_1)^2$ trong đó $b_1, b_2, b_3, b_4$ là bốn số trên. Hãy xác định dãy số $b_1, b_2, b_3, b_4$ sao cho:
   a) Tổng $S_b$ là nhỏ nhất;
   b) Tổng $S_b$ là lớn nhất.
4. a) Cho số nguyên $k = 18$. Phân tích số $k$ thành tổng $k = a_1 + a_2 + \dots + a_n$ với $n \ge 2$ và $a_i \ge 1$ ($i = 1, 2, \dots, n$). Xét tổng $P_n = a_1a_2 + a_2a_3 + a_3a_4 + \dots + a_ia_{i+1} + \dots + a_{n-1}a_n$. Hãy xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho tổng $P_n$ có giá trị lớn nhất.
   b) Hỏi như trên với số $k = 25$.
5. Cho số nguyên $k > 3$. Phân tích số $k$ thành tổng $k = a_1 + a_2 + \dots + a_n$ với $n \ge 2$ và $a_i \ge 2$ ($i = 1, 2, \dots, n$). Xét tích $T_n = a_1a_2 \dots a_n$. Xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho tích $T_n$ có giá trị lớn nhất ứng với:
   a) $k = 12$; &emsp; b) $k = 14$; &emsp; c) $k = 16$.
6. Với giả thiết như Bài tập 5, hãy xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho tích $T_n$ có giá trị nhỏ nhất ứng với $k = 14$.
7. Cho hợp số $k = 360$. Phân tích số $k$ thành tích $k = a_1a_2 \dots a_n$ với $n \ge 2$ và $a_i \ge 2$ ($i = 1, 2, \dots, n$). Xét tổng $S_n = a_1 + a_2 + \dots + a_n$. Hãy xác định một dãy số $a_1, a_2, \dots, a_n$ sao cho:
   a) Tổng $S_n$ có giá trị lớn nhất;
   b) Tổng $S_n$ có giá trị nhỏ nhất.
