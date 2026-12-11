---
layout: thtt_article
title: "Đa thức bất khả qui"
slug: "06-da-thuc-bat-kha-qui"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quốc Hán"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "13–14"
lang: vi
permalink: /thtt/125/06-da-thuc-bat-kha-qui/
---

Báo *«Toán học và tuổi trẻ»* số 111 đã giới thiệu với các bạn bài *«Sơ lược lý thuyết chia hết đối với các đa thức»*. Bài này nhằm giới thiệu với các bạn vấn đề *«Đa thức bất khả qui»*, một vấn đề có liên quan sâu sắc với lý thuyết đó.

**Định nghĩa:** Giả sử $f(x)$ là đa thức với các hệ số hữu tỉ. Nói rằng $f(x)$ là **đa thức khả qui**, nếu tồn tại hai đa thức $f_1(x)$ và $f_2(x)$ với hệ số hữu tỉ sao cho $f(x) = f_1(x) \cdot f_2(x)$ và $\deg f(x) > \deg f_i(x) > 0$ ($i = 1, 2$). ($\deg f$ ký hiệu bậc của đa thức $f$.)

Một đa thức với hệ số hữu tỉ không phải là đa thức khả qui được gọi là **đa thức bất khả qui**.

### Thí dụ 1

Chứng minh rằng đa thức $f(x) = (x - a_1)(x - a_2)\dots(x - a_n) - 1$, trong đó $a_1, a_2, \dots, a_n$ là những số nguyên (đôi một khác nhau), là một đa thức bất khả qui. *(Nguyên bản in nhầm dấu $+1$, nhưng phần chứng minh dùng $f(a_i) = -1$.)*

*Chứng minh bằng phản chứng:* Giả sử $f(x)$ không phải là đa thức bất khả qui, khi đó có thể giả thiết rằng $f(x) = A \cdot f_1(x) \cdot f_2(x)$ với $A$ là số nguyên, $f_i(x)$ là các đa thức với hệ số nguyên và $\deg f(x) > \deg f_i(x) > 0$, $i = 1, 2$. Vì hệ số của số hạng bậc cao nhất của $f(x)$ là $1$ nên ta có thể giả thiết $A = 1$. Rõ ràng $f(a_i) = -1$ với $i = 1, 2, \dots, n$ nên hoặc $f_1(a_i) = 1, f_2(a_i) = -1$ hoặc $f_1(a_i) = -1, f_2(a_i) = 1$, do đó:

$$f_1(a_i) + f_2(a_i) = 0 \quad \text{với } i = 1, 2, \dots, n.$$

Vì $\deg f_i(x) > 0$ nên $\deg(f_1(x) + f_2(x)) < \deg f(x) = n$, mà $f_1(x) + f_2(x)$ nhận giá trị $0$ tại $n$ giá trị $a_1, a_2, \dots, a_n$ nên:

$$f_1(x) + f_2(x) = 0 \implies f(x) = f_1(x) \cdot f_2(x) = -[f_1(x)]^2.$$

Điều này mâu thuẫn vì hệ số của số hạng bậc cao nhất của $f(x)$ bằng $1$ là số dương và $\deg f_1(x) > 0$.

### Thí dụ 2

Tìm điều kiện ắt có và đủ để đa thức $f(x) = x^4 + px^2 + q$ là khả qui, trong đó $p, q$ là những số hữu tỉ.

*Chỉ dẫn:* Nhận xét rằng nếu $f(x_1) = 0$ thì $f(-x_1) = 0$. Do đó nếu $f(x)$ khả qui thì nó phải được phân tích được dưới dạng:

$$f(x) = (x^2 + a_1 x + b_1)(x^2 + a_2 x + b_2).$$

So sánh hệ số hai vế, ta đi đến: Điều kiện ắt có và đủ để $f(x) = x^4 + px^2 + q$ khả qui là các hệ số $p, q$ phải thỏa mãn một trong hai điều kiện:

1) $p^2 - 4q = m^2$;
2) $q = n^2$; $2n - p = k^2$;

trong đó $m, n, k$ là những số hữu tỉ nào đó.

Cho trước một đa thức $f(x)$ với hệ số hữu tỉ. Điều kiện ắt có và đủ để $f(x)$ khả qui là gì? Câu hỏi đó đến nay vẫn chưa được giải đáp. Tuy nhiên, người ta cũng đã tìm được một điều kiện đủ để $f(x)$ là đa thức bất khả qui. Cụ thể ta có:

**Tiêu chuẩn Aidenstainơ:** Giả sử $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$ với hệ số nguyên và có một số nguyên tố $p$ sao cho $p$ không phải là ước số của $a_0$, nhưng $p$ là ước số của các hệ số còn lại và $p^2$ không phải là ước của $a_n$. Thế thì $f(x)$ là một đa thức bất khả qui.

Chứng minh định lý này chỉ cần dùng những kiến thức đã nêu ở bài *«Sơ lược lý thuyết về chia hết đối với đa thức»* và lý thuyết chia hết của các số nguyên, nhưng khá dài. Đề nghị các bạn tự tìm lấy.

### Thí dụ 3

Chứng minh đa thức

$$f_p(x) = x^{p-1} + x^{p-2} + \dots + x + 1,$$

trong đó $p$ là số nguyên tố, là đa thức bất khả qui.

*Chứng minh:* Đặt $x = y + 1$. Khi đó:

$$\begin{aligned}
f_p(x) = g(y) &= (y + 1)^{p-1} + (y + 1)^{p-2} + \dots + (y + 1) + 1 \\
&= \frac{(y + 1)^p - 1}{(y + 1) - 1} = \frac{1}{y} \left[ (y + 1)^p - 1 \right] \\
&= \frac{1}{y} \left[ y^p + p y^{p-1} + \frac{p(p - 1)}{2!} y^{p-2} + \dots + py \right] \\
&= y^{p-1} + p y^{p-2} + \frac{p(p - 1)}{2!} y^{p-3} + \dots + p.
\end{aligned}$$

Với mọi $k$ sao cho $1 \le k \le p - 1$, do $p$ nguyên tố nên $(k, p) = 1$, vậy $k!$ và $p$ nguyên tố cùng nhau, do đó từ $C_p^k = \dfrac{p(p - 1)\dots(p - k + 1)}{k!}$ nguyên suy ra $\gamma_k = \dfrac{(p - 1)\dots(p - k + 1)}{k!}$ nguyên. Do đó:

$$f_p(x) = g(y) = y^{p-1} + p \gamma_1 y^{p-2} + p \gamma_2 y^{p-3} + \dots + p$$

với $\gamma_1, \gamma_2, \dots$ nguyên.

Áp dụng tiêu chuẩn Aidenstainơ, ta có $g(y)$ bất khả qui. Vậy $f(x)$ bất khả qui.

### Bài tập

Bây giờ, các bạn hãy dùng những kiến thức đã nêu ở trên để giải các bài tập sau:

1) Chứng minh rằng đa thức $(x - a_1)^2 (x - a_2)^2 \dots (x - a_n)^2 + 1$ với $a_1, a_2, \dots, a_n$ nguyên là bất khả qui.

2) Tìm các giá trị nguyên $a, b, c$ để cho tam thức bậc hai $ax^2 + bx + c$ phân tích được thành tích của hai nhị thức với hệ số nguyên.

3) Cho $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$ là đa thức với hệ số nguyên và có một số nguyên tố $p$ sao cho: hệ số của số hạng cao nhất không chia hết cho $p$, còn các hệ số $a_{k+1}, a_{k+2}, \dots, a_n$ đều chia hết cho $p$ và số hạng tự do không chia hết cho $p^2$. Chứng minh rằng $f(x)$ có một nhân tử bất khả qui $g(x)$, trong đó $\deg g(x) \ge n - k$.

4) Chứng minh rằng với mọi số nguyên tố $p$ và mọi số tự nhiên $k$, đa thức nhận được từ biểu thức $\dfrac{x^{p^k} - 1}{x^{p^{k-1}} - 1}$ là bất khả qui.

5) Cho đa thức $f(x)$ bậc $n$ ($n = 2m$ hoặc $n = 2m + 1$) với hệ số nguyên và nhận các giá trị $\pm 1$ tại quá $2m$ giá trị nguyên của $x$. Chứng minh $f(x)$ bất khả qui.

6) Chứng minh rằng nếu đa thức $f(x)$ với hệ số nguyên nhận giá trị $1$ tại quá ba giá trị nguyên của $x$, thì $f(x)$ không chứa nhân tử $x + 1$.
