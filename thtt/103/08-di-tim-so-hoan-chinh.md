---
layout: thtt_article
title: "Đi tìm số hoàn chỉnh"
slug: "08-di-tim-so-hoan-chinh"
section: "Tìm hiểu số học"
author: "Đào Đình Hải"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "15"
lang: vi
permalink: /thtt/103/08-di-tim-so-hoan-chinh/
---

Giả sử $a$ là một số nguyên có dạng phân tích tiêu chuẩn là:

$$a = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_n^{\alpha_n}$$

trong đó $p_i$ ($i = 1, 2, \dots, n$) là các số nguyên tố, $p_i \neq p_j$ với $i \neq j$, và $\alpha_i$ ($i = 1, 2, \dots, n$) là các số tự nhiên. Số $a$ là *số hoàn chỉnh* nếu và chỉ nếu

$$(1 + p_1 + p_1^2 + \dots + p_1^{\alpha_1})(1 + p_2 + p_2^2 + \dots + p_2^{\alpha_2})\dots(1 + p_n + p_n^2 + \dots + p_n^{\alpha_n}) = 2a. \tag{1}$$

Có thể thấy rằng vế trái của $(1)$ cũng chính là tổng tất cả các ước số của số $a$ (trong đó có bản thân số $a$).

Vì vậy, có thể nói: *số hoàn chỉnh là số bằng tổng tất cả các ước số của nó, không kể chính nó.*

**Thí dụ:** số $6$ được phân tích ra thừa số nguyên tố như sau: $6 = 2 \cdot 3$, do đó $(1 + 2)(1 + 3) = 2 \cdot 6$ nghĩa là thỏa mãn $(1)$; vậy $6$ là số hoàn chỉnh.

Ta có thể viết: $1 + 2 + 3 + 6 = 2 \cdot 6$ (các số bên vế trái là tất cả các ước số của $6$ – kể cả số $6$), hoặc là $1 + 2 + 3 = 6$ (các số $1, 2, 3$ là tất cả các ước số của số $6$ – không kể chính số $6$).

Bây giờ ta xét một vài trường hợp đơn giản:

### 1) $a = pq$ ($p, q$ là số nguyên tố)

Lúc đó $(1)$ trở thành $(1 + p)(1 + q) = 2pq$, suy ra:

$$1 + p + q = pq \Rightarrow p(q - 1) = q + 1 \Rightarrow p = \frac{q + 1}{q - 1} = 1 + \frac{2}{q - 1}.$$

Có các trường hợp sau đây:
- Nếu $q - 1 = 1 \Rightarrow q = 2 \Rightarrow p = 3$.
- Nếu $q - 1 = 2 \Rightarrow q = 3 \Rightarrow p = 2$.

Vậy $a = 6$. Do đó nếu $a = pq$ (trong đó $p, q$ nguyên tố) thì chỉ có $a = 6$ là số hoàn chỉnh.

### 2) $a = pq^n$ ($p, q$ là số nguyên tố)

Lúc đó $(1)$ trở thành $(1 + p)(1 + q + \dots + q^n) = 2pq^n \Rightarrow$

$$p = 1 + \frac{2(q^{n-1} + q^{n-2} + \dots + 1)}{q^n - (q^{n-1} + q^{n-2} + \dots + 1)}. \tag{2}$$

Ta có $q^n - (q^{n-1} + q^{n-2} + \dots + 1)$ và $q^{n-1} + q^{n-2} + \dots + 1$ nguyên tố cùng nhau. Thật vậy, giả sử ước chung lớn nhất của chúng là $d$, ta có:

$$q^n - (q^{n-1} + q^{n-2} + \dots + 1) = dm, \tag{3}$$

$$q^{n-1} + q^{n-2} + \dots + 1 = dn. \tag{4}$$

Do đó $q^n = d(m + n) \Rightarrow d \mid q^n$. Vì $q$ là nguyên tố nên $d \mid q$, do đó $d = 1$ hoặc $d = q$. Nếu $d = q$ thì từ $(3)$ hay $(4)$ có $q \mid 1$, trái với giả thiết $q$ nguyên tố. Vậy $d = 1$, đpcm.

Vì $p$ nguyên nên từ $(2)$, có $q^n - (q^{n-1} + q^{n-2} + \dots + 1)$ chia hết $2$, do đó có một trong các trường hợp sau:

$$q^n - (q^{n-1} + q^{n-2} + \dots + 1) = -1, \tag{5}$$

$$q^n - (q^{n-1} + q^{n-2} + \dots + 1) = -2, \tag{6}$$

$$q^n - (q^{n-1} + q^{n-2} + \dots + 1) = 1, \tag{7}$$

$$q^n - (q^{n-1} + q^{n-2} + \dots + 1) = 2. \tag{8}$$

Không có số nguyên tố $q$ nào thỏa mãn $(5)$ và $(6)$, vì từ $(5)$ phải có $q = 0$ *(hay $q \mid 0$ vô lý khi viết lại $q^n - \frac{q^n - 1}{q - 1} = -1$)* và từ $(6)$ phải có $q$ là ước của $1$.

Từ $(7)$ ta có:

$$\begin{aligned}
q^n - \frac{q(q^{n-1} - 1)}{q - 1} - 2 = 0 &\Rightarrow q^{n+1} - q^n - q^n + q - 2q + 2 = 0 \\
&\Rightarrow q^{n+1} - 2q^n - (q - 2) = 0 \\
&\Rightarrow q^n(q - 2) - (q - 2) = 0 \Rightarrow (q - 2)(q^n - 1) = 0.
\end{aligned}$$

Vì $q \neq 1 \Rightarrow q - 2 = 0 \Rightarrow q = 2$. Thay vào $(2)$, được:

$$p = 1 + \frac{2(2^{n-1} + 2^{n-2} + \dots + 1)}{2^n - (2^{n-1} + 2^{n-2} + \dots + 1)} = 1 + \frac{2(2^n - 1)}{2^n - 2^n + 1} = 1 + 2^{n+1} - 2 = 2^{n+1} - 1.$$

$p$ là số nguyên tố do đó $n + 1$ phải là số nguyên tố.

Vậy: *Nếu $a$ có dạng $pq^n$ thì $a$ là số hoàn chỉnh khi và chỉ khi $q = 2$, $p = 2^{n+1} - 1$ (với $n + 1$ là số nguyên tố).*

Nói cách khác, ta có các số hoàn chỉnh có dạng $a = (2^{n+1} - 1)2^n$ với $n + 1$ là nguyên tố (và $2^{n+1} - 1$ là nguyên tố).

**Thí dụ:**
- Cho $n + 1 = 2$, có $a = 3 \cdot 2 = 6$.
- Cho $n + 1 = 3$, có $a = 7 \cdot 4 = 28$.
- Cho $n + 1 = 5$, có $a = 31 \cdot 16 = 496$, v.v...

Từ $(8)$ ta có:

$$q^n - \frac{q(q^{n-1} - 1)}{q - 1} - 3 = 0 \Rightarrow q^{n+1} - q^n - q^n + q - 3q + 3 = 0 \Rightarrow q^{n+1} - 2q^n - 2q + 3 = 0. \tag{9}$$

Do đó $q \mid 3$ và vì $q$ nguyên tố nên $q = 3$. Thay vào $(9)$:

$$3^{n+1} - 2 \cdot 3^n - 2 \cdot 3 + 3 = 0 \Rightarrow 3^n - 3 = 0 \Rightarrow n = 1 \Rightarrow p = 2.$$

Ta trở lại kết quả trong trường hợp $a = pq$.

---

Các bạn hãy thử tìm các số hoàn chỉnh có dạng khác nữa, và thử chứng minh các điều sau đây:
- Không có số chính phương nào là số hoàn chỉnh.
- Không có số nào có dạng $a = p^m q^n$ ($p, q$ nguyên tố lẻ và $m, n \ge 2$) là số hoàn chỉnh.
