---
layout: thtt_article
title: "Đa thức bất khả quy"
slug: "05-da-thuc-bat-kha-quy"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Xuân Đáng (Nam Hà)"
issue: 218
month: "8"
year: 1995
magazine_pages: "12–13, 2"
pages: "12–13, 2"
lang: vi
permalink: /thtt/218/05-da-thuc-bat-kha-quy/
---

**Định nghĩa 1:** Giả sử $f(x)$ là một đa thức với các hệ số hữu tỉ. $f(x)$ được gọi là *bất khả quy trên $\mathbb{Q}$* nếu $f(x)$ không viết được dưới dạng tích của hai đa thức có bậc không nhỏ hơn $1$ với các hệ số hữu tỉ.

**Định nghĩa 2:** Giả sử $f(x)$ là một đa thức với các hệ số nguyên. $f(x)$ được gọi là *bất khả quy trên $\mathbb{Z}$* nếu $f(x)$ không viết được dưới dạng tích của hai đa thức có bậc không nhỏ hơn $1$ với các hệ số nguyên.

**Định nghĩa 3:** Đa thức $f(x)$ với các hệ số nguyên được gọi là *nguyên bản* nếu và chỉ nếu các hệ số của nó nguyên tố cùng nhau.

Chú ý rằng nếu $f(x)$ là một đa thức với các hệ số hữu tỉ thì có thể viết nó một cách duy nhất dưới dạng

$$f(x) = \frac{a}{b} f_1(x)$$

trong đó $\dfrac{a}{b}$ là một phân số tối giản ($a, b \in \mathbb{Z}$) và $f_1(x)$ là một đa thức nguyên bản.

Muốn vậy ta quy đồng mẫu số các hệ số của $f(x)$ rồi đặt $\text{ƯSCLN}$ của các tử số thành nhân tử. Ta thấy rằng $f(x)$ và $f_1(x)$ có cùng một bậc.

Để chứng minh cách viết đó là duy nhất (xê xích dấu) giả sử $f(x) = \dfrac{a}{b} f_1(x) = \dfrac{c}{d} f_2(x)$ trong đó $f_1(x)$ và $f_2(x)$ đều nguyên bản. Khi đó ta có

$$ad f_1(x) = bc f_2(x).$$

Như vậy $|ad|$ và $|bc|$ đều là $\text{ƯSCLN}$ của các hệ số của cùng một đa thức với các hệ số nguyên. Từ đó suy ra điều phải chứng minh.

---

### Bổ đề Gaoxơ (Gauss)
*Tích của hai đa thức nguyên bản là một đa thức nguyên bản.*

**Chứng minh:** Thật vậy, giả sử đã cho các đa thức nguyên bản

$$f(x) = a_0 + a_1 x + \cdots + a_i x^i + \cdots + a_k x^k \quad (a_k \neq 0)$$

$$g(x) = b_0 + b_1 x + \cdots + b_j x^j + \cdots + b_m x^m \quad (b_m \neq 0)$$

và giả sử

$$f(x) \cdot g(x) = c_0 + c_1 x + \cdots + c_{i+j} x^{i+j} + \cdots + c_{m+k} x^{m+k}.$$

Nếu $f(x)g(x)$ không nguyên bản thì tồn tại một số nguyên tố $p$ là ước số chung của tất cả các hệ số $c_0, c_1, \ldots, c_{m+k}$. Vì tất cả các hệ số của $f(x)$ không đồng thời chia hết cho $p$ do $f(x)$ là nguyên bản, nên trong các hệ số $a_0, a_1, \ldots, a_k$ sẽ có một số đầu tiên, giả sử $a_i$ không chia hết cho $p$. Tương tự giả sử $b_j$ là hệ số đầu tiên của $g(x)$ không chia hết cho $p$. Ta có

$$c_{i+j} = \sum_{r+s = i+j} a_r b_s.$$

Xét các trường hợp:

1) $i \ge 1$, $j \ge 1$. Khi đó

$$\sum_{r+s = i+j} a_r b_s = \sum_{\substack{r+s = i+j \\ r < i}} a_r b_s + \sum_{\substack{r+s = i+j \\ s < j}} a_r b_s + a_i b_j.$$

Nếu $r < i$ thì $a_r \vdots p$. Nếu $s < j$ thì $b_s \vdots p$. Mặt khác $a_i b_j$ không chia hết cho $p$. Vậy $c_{i+j}$ không chia hết cho $p$.

2) $i = 0$, $j \ge 1$. Khi đó

$$c_{i+j} = c_j = a_0 b_j + \sum_{\substack{r+s = j \\ s < j}} a_r b_s.$$

Vậy $c_{i+j}$ không chia hết cho $p$.

3) $j = 0$, $i \ge 1$. Tương tự như trường hợp 2 ta cũng có $c_{i+j}$ không chia hết cho $p$.

4) $i = 0$, $j = 0$. Khi đó $c_0 = a_0 \cdot b_0$ không chia hết cho $p$.

Trong mọi trường hợp ta đều có $c_{i+j}$ không chia hết cho $p$. Điều này trái với giả thiết. Vậy $f(x) \cdot g(x)$ là nguyên bản.

---

### Định lí 1
*Nếu đa thức $f(x)$ với các hệ số nguyên có bậc $n > 1$ bất khả quy trên $\mathbb{Z}$ thì nó cũng bất khả quy trên $\mathbb{Q}$.*

**Chứng minh:** Thật vậy giả sử ngược lại rằng đa thức $f(x)$ khả quy trên $\mathbb{Q}$, tức là $f(x) = f_1(x) \cdot f_2(x)$ trong đó $f_1(x), f_2(x)$ là các đa thức với các hệ số hữu tỉ và có bậc nhỏ hơn $n$.

Ta có $f_i(x) = \dfrac{a_i}{b_i} g_i(x)$ ($i = 1, 2$) trong đó $\dfrac{a_i}{b_i}$ là một phân số tối giản và $g_i(x)$ là một đa thức nguyên bản.

Từ đó $f(x) = \dfrac{a_1 \cdot a_2}{b_1 \cdot b_2} g_1(x) \cdot g_2(x)$.

Giả sử $\dfrac{a_1 \cdot a_2}{b_1 \cdot b_2} = \dfrac{q}{r}$ với $(q, r) = 1$. Khi đó ta có $f(x) = \dfrac{q}{r} g_1(x) \cdot g_2(x)$.

Nếu $c_i$ là một hệ số nào đó của tích $g_1(x) \cdot g_2(x)$ thì $c_i \cdot q$ phải chia hết cho $r$ vì các hệ số của $f(x)$ là những số nguyên. Vì $(q, r) = 1$ nên $c_i$ phải chia hết cho $r$. Vậy $r$ là một ước số chung của các hệ số của tích $g_1(x) \cdot g_2(x)$.

Nhưng theo bổ đề Gaoxơ thì $g_1(x) \cdot g_2(x)$ là nguyên bản. Vậy $r = \pm 1$. Từ đó $f(x) = \pm q \cdot g_1(x) \cdot g_2(x)$ với $\pm q \cdot g_1(x)$ và $g_2(x)$ là các đa thức với các hệ số nguyên và có bậc nhỏ hơn $n$. Vậy $f(x)$ là khả quy trên $\mathbb{Z}$, trái với giả thiết. Vậy $f(x)$ bất khả quy trên $\mathbb{Q}$.

---

### Định lí 2
*Cho đa thức $f(x) = a_0 + a_1 x + \cdots + a_n x^n$ ($n > 1$) trong đó $a_0, a_1, \ldots, a_n$ là những số nguyên và một số nguyên tố $p$ thỏa mãn các điều kiện sau:*
1) $a_n$ không chia hết cho $p$;
2) $a_0, a_1, \ldots, a_k$ chia hết cho $p$ ($0 \le k < n$);
3) $a_0$ không chia hết cho $p^2$.

*Nếu $f(x)$ viết được dưới dạng tích của hai đa thức với các hệ số nguyên thì bậc của một trong hai đa thức đó không nhỏ hơn $k + 1$.*

**Chứng minh:** Giả sử $f(x) = h(x) \cdot g(x)$ trong đó

$$h(x) = b_0 + b_1 x + \cdots + b_m x^m, \quad g(x) = c_0 + c_1 x + \cdots + c_{n-m} x^{n-m}.$$

Ta có $a_0 = b_0 \cdot c_0$. Vì $a_0 \vdots p$ và không chia hết cho $p^2$ nên trong hai số $b_0, c_0$ có một số chia hết cho $p$ và số còn lại không chia hết cho $p$. Giả sử $b_0 \vdots p$ và $c_0$ không chia hết cho $p$. Vì $a_n = b_m \cdot c_{n-m}$ không chia hết cho $p$ nên $b_m$ cũng không chia hết cho $p$. Gọi $i_0$ là số nhỏ nhất trong số các số $i$ thỏa mãn $b_i$ không chia hết cho $p$ thì $0 < i_0 \le m$. Ta có

$$a_{i_0} = c_0 \cdot b_{i_0} + \sum_{\substack{i + j = i_0 \\ 0 \le i < i_0}} b_i \cdot c_j$$

không chia hết cho $p$.

Vậy $i_0 \ge k + 1$. Mặt khác $m \ge i_0$, vậy $m \ge k + 1$ (đ.p.c.m).

Với $k = n - 1$ ta nhận được **tiêu chuẩn Aidenstai (Eisenstein)**: Cho đa thức $f(x) = a_0 + a_1 x + \cdots + a_n x^n$ ($n \ge 1$), trong đó $a_i \in \mathbb{Z}$ ($i = 0, 1, \ldots, n$); $a_0, a_1, \ldots, a_{n-1}$ chia hết cho số nguyên tố $p$; $a_0$ không chia hết cho $p^2$ và $a_n$ không chia hết cho $p$. Khi đó $f(x)$ bất khả quy trên $\mathbb{Q}$.

Áp dụng định lí 2 ta có thể giải được bài toán sau:

**Bài toán:** Giả sử $f(x) = x^n + 5x^{n-1} + 3$ trong đó $n$ là một số nguyên lớn hơn $1$. Chứng minh rằng $f(x)$ không viết được dưới dạng tích của hai đa thức có bậc không nhỏ thua $1$ với các hệ số nguyên. *(Đề thi toán quốc tế năm 1993)*

**Giải:** Giả sử $f(x) = f_1(x) \cdot f_2(x)$ trong đó $f_1(x), f_2(x)$ là các đa thức với các hệ số nguyên và có bậc không nhỏ thua $1$.

Đa thức $f(x)$ thỏa mãn các giả thiết của định lí 2 với $p = 3$, $k = n - 2$. Vậy trong các đa thức $f_1(x)$ và $f_2(x)$ có một đa thức có bậc không nhỏ hơn $n - 1$. Giả sử $f_1(x)$ có bậc không nhỏ hơn $n - 1$. Khi đó $f_2(x)$ có bậc bằng $1$. Vậy $f_2(x)$ có nghiệm nguyên ($f_2(x) = x + b$ với $b \in \mathbb{Z}$). Giả sử $x = x_0$ ($x_0 \in \mathbb{Z}$) là nghiệm nguyên của $f_2(x)$ thì $x_0$ phải là ước số của $3$. Từ đó suy ra $x_0 = \pm 1, \pm 3$. Mặt khác dễ dàng chứng minh được $f(1) \neq 0$, $f(-1) \neq 0$, $f(3) \neq 0$, $f(-3) \neq 0$. Điều vô lí này chứng tỏ rằng $f(x)$ không viết được dưới dạng tích của hai đa thức có bậc không nhỏ thua $1$ với các hệ số nguyên.

---

### Định lí 3
*Giả sử $g(x)$ là một đa thức có bậc không nhỏ hơn $1$ và có các hệ số hữu tỉ. Khi đó với mỗi đa thức $f(x)$ với các hệ số hữu tỉ có một và chỉ một cặp đa thức $q(x), r(x)$ với các hệ số hữu tỉ sao cho $f(x) = g(x) \cdot q(x) + r(x)$ và $\deg r(x) < \deg g(x)$ nếu $r(x) \neq 0$.*

**Chứng minh:** Trước hết ta chứng minh bằng quy nạp theo bậc của đa thức $f(x)$ sự tồn tại của cặp đa thức $q(x), r(x)$.

Giả sử $g(x) = b_0 + b_1 x + \cdots + b_m x^m$ ($m \ge 1$, $b_m \neq 0$).

Nếu $f(x) = 0$ hoặc $\deg f(x) < m$ thì chỉ việc chọn $q(x) = 0$ và $r(x) = f(x)$. Giả sử kết luận đúng với mỗi đa thức có bậc nhỏ hơn $n$ ($n \ge m$) và giả sử $f(x) = a_0 + a_1 x + \cdots + a_n x^n$ ($a_n \neq 0$).

Đặt $f_1(x) = f(x) - \dfrac{a_n}{b_m} \cdot x^{n-m} \cdot g(x)$. Ta có ngay $f_1(x) = 0$ hoặc $\deg f_1(x) < n$. Theo giả thiết quy nạp có cặp đa thức $q_1(x), r_1(x)$ sao cho $f_1(x) = g(x) \cdot q_1(x) + r_1(x)$ trong đó $r_1(x) = 0$ hoặc $\deg r_1(x) < m$.

Từ đó $f(x) = g(x)\left[q_1(x) + \dfrac{a_n}{b_m} x^{n-m}\right] + r_1(x) = g(x)q(x) + r(x)$ với

$$q(x) = q_1(x) + \frac{a_n}{b_m} x^{n-m}, \qquad r(x) = r_1(x).$$

*Các bạn hãy tự chứng minh tính duy nhất của $q(x), r(x)$.*

---

### Định lí 4
*Cho đa thức $f(x)$ khác $0$, có các hệ số hữu tỉ và có một nghiệm là $a$. Nếu $f(x)$ bất khả quy trên $\mathbb{Q}$ thì $f(x)$ là một đa thức có bậc nhỏ nhất với các hệ số hữu tỉ và có một nghiệm là $a$.*

**Chứng minh:** Vì $f(x)$ khác $0$ và có một nghiệm là $a$ nên $\deg f(x) \ge 1$. Giả sử $f_0(x)$ là đa thức với các hệ số hữu tỉ và có một nghiệm là $a$ và có bậc nhỏ nhất. Nếu $\deg f(x) > \deg f_0(x)$ thì theo định lí 3 (chú ý rằng $\deg f_0(x) \ge 1$) tồn tại các đa thức $q(x), r(x)$ với các hệ số hữu tỉ, trong đó hoặc $r(x) = 0$ hoặc $\deg r(x) < \deg f_0(x)$ và $\deg q(x) \ge 1$. Vì $f(x)$ bất khả quy trên $\mathbb{Q}$ nên $r(x) \neq 0$ và $\deg r(x) < \deg f_0(x)$. Ta cũng có $\deg r(x) \ge 1$ vì $r(a) = 0$. Điều này trái với định nghĩa của $f_0(x)$. Vậy $f(x)$ là một đa thức có bậc nhỏ nhất với các hệ số hữu tỉ và có một nghiệm là $a$.

Áp dụng định lí 4 ta có thể giải được bài toán sau:

**Bài toán:** Tìm đa thức của $x$ có bậc nhỏ nhất với các hệ số nguyên có một nghiệm là $\sqrt{2} + \sqrt[3]{3}$. *(Đề thi chọn HSG P.T.T.H toàn quốc năm học 1983–1984)*

**Hướng dẫn:** Đa thức $f(x) = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1$ sẽ là một đa thức của $x$ có bậc nhỏ nhất với các hệ số nguyên có một nghiệm là $\sqrt{2} + \sqrt[3]{3}$.

---

### Bài tập dành cho bạn đọc

**Bài 1:** Giả sử $a_1, a_2, \ldots, a_n$ là $n$ số nguyên khác nhau từng đôi một. Chứng minh rằng đa thức $(x - a_1)(x - a_2)\cdots(x - a_n) - 1$ bất khả quy trên $\mathbb{Q}$.

**Bài 2:** Tìm đa thức có bậc nhỏ nhất với các hệ số hữu tỉ và có một nghiệm là:

$$\sqrt[3]{\sqrt{2 + 3\sqrt{3}} + \sqrt{2}} + \sqrt[3]{\sqrt{2 + 3\sqrt{3}} - \sqrt{2}}.$$

*(Đáp số: $x^4 - 4x^2 - 23$)*
