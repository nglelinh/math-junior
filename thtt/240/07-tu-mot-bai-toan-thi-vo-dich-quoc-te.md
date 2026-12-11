---
layout: thtt_article
title: "Từ một bài toán thi vô địch quốc tế"
slug: "07-tu-mot-bai-toan-thi-vo-dich-quoc-te"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Xuân Đáng (Nam Định)"
issue: 240
month: "06"
year: 1997
magazine_pages: "Bìa 3, 12"
pages: "Bìa 3, 12"
lang: vi
permalink: /thtt/240/07-tu-mot-bai-toan-thi-vo-dich-quoc-te/
---

Trong kì thi Olympic toán Quốc tế lần thứ 24 (năm 1983) được tổ chức tại Pháp có bài toán sau do Mỹ đề nghị:

### Bài toán 1
Giả sử $a, b, c$ là độ dài các cạnh của một tam giác bất kì. Chứng minh rằng:
$$a^2b(a - b) + b^2c(b - c) + c^2a(c - a) \ge 0. \tag{1}$$
Đẳng thức xảy ra khi nào?

Để giải bài toán 1, trước hết ta xét:

**Bổ đề 1.** Giả sử $x_1 \ge x_2$ và $y_1 \ge y_2$. Khi đó:
$$x_1y_1 + x_2y_2 \ge x_1y_2 + x_2y_1. \tag{2}$$
Đẳng thức ở $(2)$ xảy ra khi và chỉ khi $x_1 = x_2$ hoặc $y_1 = y_2$. Bổ đề này được chứng minh một cách dễ dàng.

**Định nghĩa 1.** Các cặp số $(x_1, x_2)$ và $(y_1, y_2)$ được gọi là *có cùng thứ tự* nếu điều kiện sau được thỏa mãn: $x_1 \ge x_2$ khi và chỉ khi $y_1 \ge y_2$. Từ bổ đề 1 suy ra:

**Bổ đề 2.** Cho các cặp số $(x_1, x_2)$ và $(y_1, y_2)$ có cùng thứ tự. Khi đó:
$$x_1y_1 + x_2y_2 \ge x_1y_2 + x_2y_1. \tag{3}$$
Đẳng thức ở $(3)$ xảy ra khi và chỉ khi $x_1 = x_2$ hoặc $y_1 = y_2$.

Sử dụng bổ đề 1 ta có thể giải được bài toán sau:

### Bài toán 2 *(Thi vô địch Áo)*
Giả sử $a, b, c$ là ba số dương. Chứng minh rằng:
$$a^2(b + c - a) + b^2(c + a - b) + c^2(a + b - c) \le 3abc. \tag{4}$$

**Giải.** Vai trò của $a, b, c$ như nhau nên không mất tính tổng quát có thể giả sử $a \ge b \ge c$.
$$(4) \iff a^3 + b^3 + c^3 + 3abc \ge a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2. \tag{4'}$$

Ta có:
$$a^3 + b^3 + c^3 + 3abc = a(a^2 + bc) + b(b^2 + ca) + c(c^2 + ab).$$

Sử dụng bổ đề 1 (để ý rằng $a^2 + bc \ge b^2 + ca$) ta có:
$$a(a^2 + bc) + b(b^2 + ca) \ge a(b^2 + ca) + b(a^2 + bc)$$
và $c^2 + ab = ab + cc \ge ac + bc$. Từ đó suy ra bất đẳng thức $(4')$. Dấu "$=$" ở $(4)$ xảy ra khi và chỉ khi $a = b = c$.

---

Bây giờ ta chuyển sang **giải Bài toán 1**. Bất đẳng thức $(1)$ tương đương với:
$$a^3b + b^3c + c^3a \ge a^2b^2 + b^2c^2 + c^2a^2. \tag{1'}$$

Vì bất đẳng thức $(1')$ không thay đổi qua phép hoán vị vòng quanh $(a, b, c)$ nên không mất tính tổng quát có thể giả sử $a = \max\{a, b, c\}$. Xét biểu thức:
$$E = bc(bc + a^2) + ca(ca + b^2) + ab(ab + c^2).$$

Vì các cặp số $(ac, ab)$ và $(ab + c^2, ac + b^2)$ có cùng thứ tự (bạn đọc hãy thử lại!) nên theo bổ đề 2 ta có:
$$E \le bc(bc + a^2) + ab(ca + b^2) + ac(ab + c^2).$$

Lại vì các cặp số $(bc, ab)$ và $(ac + b^2, bc + a^2)$ có cùng thứ tự nên:
$$E \le ab(bc + a^2) + bc(ca + b^2) + ac(ab + c^2).$$

Từ đó suy ra bất đẳng thức $(1')$. Vậy bất đẳng thức $(1)$ đã được chứng minh. Đẳng thức ở $(1)$ xảy ra khi và chỉ khi $a = b = c$ (tam giác đã cho là đều).

---

### Bổ đề 3 *(Bất đẳng thức sắp xếp lại)*
Cho $n \in \mathbb{N}$ ($n \ge 2$). Xét các dãy hữu hạn gồm $n$ số hạng $(x_1, x_2, \dots, x_n)$ và $(y_1, y_2, \dots, y_n)$ thỏa mãn $x_1 \ge x_2 \ge \dots \ge x_{n-1} \ge x_n$ và $y_1 \ge y_2 \ge \dots \ge y_{n-1} \ge y_n$. Khi đó:
$$\sum_{k=1}^n x_k y_k \ge \sum_{k=1}^n x_k y_{i_k} \ge \sum_{k=1}^n x_k y_{n - k + 1},$$
trong đó $(i_1, i_2, \dots, i_n)$ là một hoán vị của $(1, 2, \dots, n)$.

**Chứng minh.** Trước hết ta chứng minh:
$$\sum_{k=1}^n x_k y_k \ge \sum_{k=1}^n x_k y_{i_k}. \tag{5}$$

Thật vậy, với mỗi $k = 1, 2, \dots, n$ đặt $y_{i_k} = z_k$. Khi đó:
$$(5) \iff x_1(y_1 - z_1) + x_2(y_2 - z_2) + \dots + x_n(y_n - z_n) \ge 0. \tag{5'}$$

Vì $x_1 \ge x_2$ và $y_1 \ge z_1$ nên $x_1(y_1 - z_1) \ge x_2(y_1 - z_1) \Rightarrow x_1(y_1 - z_1) + x_2(y_2 - z_2) \ge x_2[(y_1 + y_2) - (z_1 + z_2)]$.

Vậy:
$$\begin{aligned}
x_1(y_1 - z_1) + x_2(y_2 - z_2) + \dots + x_n(y_n - z_n) &\ge x_2[(y_1 + y_2) - (z_1 + z_2)] + x_3(y_3 - z_3) + \dots + x_n(y_n - z_n) \\
&\ge x_3[(y_1 + y_2 + y_3) - (z_1 + z_2 + z_3)] + x_4(y_4 - z_4) + \dots + x_n(y_n - z_n) \\
&\ge \dots \\
&\ge x_{n-1}[(y_1 + y_2 + \dots + y_{n-1}) - (z_1 + z_2 + \dots + z_{n-1})] + x_n(y_n - z_n) \\
&\ge x_n[(y_1 + y_2 + \dots + y_n) - (z_1 + z_2 + \dots + z_n)] = 0
\end{aligned}$$
(vì $x_i \ge x_j$ với $i < j$ và $y_1 + y_2 + \dots + y_k \ge z_1 + z_2 + \dots + z_k\ \forall k = \overline{1, n-1}$).

Vậy bất đẳng thức $(5')$ đúng. Nếu $x_i \ne x_j\ \forall i, j \in \{1, 2, \dots, n\}$ ($i \ne j$) thì đẳng thức ở $(5)$ xảy ra khi và chỉ khi $y_{i_k} = y_k\ \forall k = \overline{1, n}$.

Tiếp theo ta chứng minh:
$$\sum_{k=1}^n x_k y_{i_k} \ge \sum_{k=1}^n x_k y_{n + 1 - k}. \tag{6}$$

Thật vậy, đặt $y'_k = -y_{n+1-k}\ \forall k = \overline{1, n}$ thì $y'_1 \ge y'_2 \ge \dots \ge y'_n$. Theo $(5)$ ta có:
$$\sum_{k=1}^n x_k y_{n+1-k} = -\sum_{k=1}^n x_k y'_k \le -\sum_{k=1}^n x_k y'_{n+1-i_k} = \sum_{k=1}^n x_k y_{i_k} \implies \sum_{k=1}^n x_k y_{i_k} \ge \sum_{k=1}^n x_k y_{n+1-k}.$$

Nếu $x_i \ne x_j\ \forall i, j \in \{1, 2, \dots, n\}$ ($i \ne j$) thì đẳng thức ở $(6)$ xảy ra khi và chỉ khi $y_{i_k} = y_{n+1-k}\ \forall k = \overline{1, n}$.

### Bài toán 3 *(Đề thi Toán Quốc tế lần thứ 17)*
Giả sử $x_i, y_i$ ($i = 1, 2, \dots, n$) là các số thực sao cho $x_1 \ge x_2 \ge \dots \ge x_n$ và $y_1 \ge y_2 \ge \dots \ge y_n$. Chứng minh rằng nếu $z_1, z_2, \dots, z_n$ là một hoán vị bất kì của các số $y_1, y_2, \dots, y_n$ thì:
$$\sum_{i=1}^n (x_i - y_i)^2 \le \sum_{i=1}^n (x_i - z_i)^2.$$

**Giải.** Theo bất đẳng thức $(5)$ ta có $\sum_{i=1}^n x_i y_i \ge \sum_{i=1}^n x_i z_i$. Mặt khác $\sum_{i=1}^n y_i^2 = \sum_{i=1}^n z_i^2$. Suy ra:
$$\sum_{i=1}^n x_i^2 - 2\sum_{i=1}^n x_i y_i + \sum_{i=1}^n y_i^2 \le \sum_{i=1}^n x_i^2 - 2\sum_{i=1}^n x_i z_i + \sum_{i=1}^n z_i^2 \implies \sum_{i=1}^n (x_i - y_i)^2 \le \sum_{i=1}^n (x_i - z_i)^2.$$

**Định nghĩa 2.** Cho hai dãy số $(x_1, x_2, \dots, x_n)$ và $(y_1, y_2, \dots, y_n)$.
1. Hai dãy số trên được gọi là *có cùng thứ tự* nếu điều kiện sau được thỏa mãn: $x_i \ge x_j \iff y_i \ge y_j\ \forall i, j \in \{1, 2, \dots, n\}$.
2. Hai dãy số trên được gọi là *có thứ tự ngược nhau* nếu điều kiện sau được thỏa mãn: $x_i \ge x_j \iff y_i \le y_j\ \forall i, j \in \{1, 2, \dots, n\}$.

Từ bổ đề 3 suy ra rằng:
1. Nếu $(x_1, x_2, \dots, x_n)$ và $(y_1, y_2, \dots, y_n)$ là hai dãy có cùng thứ tự thì:
   $$\sum_{k=1}^n x_k y_k \ge \sum_{k=1}^n x_k y_{i_k}, \tag{7}$$
   trong đó $(i_1, i_2, \dots, i_n)$ là một hoán vị bất kì của $(1, 2, \dots, n)$.
2. Nếu $(x_1, x_2, \dots, x_n)$ và $(y_1, y_2, \dots, y_n)$ là hai dãy có thứ tự ngược nhau thì:
   $$\sum_{k=1}^n x_k y_k \le \sum_{k=1}^n x_k y_{i_k}, \tag{8}$$
   trong đó $(i_1, i_2, \dots, i_n)$ là một hoán vị bất kì của $(1, 2, \dots, n)$.

### Bài toán 4 *(Đề thi Toán Quốc tế lần thứ 20)*
Cho $\{a_k\}$ là một dãy số nguyên dương phân biệt ($k = 1, 2, 3, \dots$). Chứng minh rằng với mọi $n \ge 1$:
$$\sum_{k=1}^n \frac{a_k}{k^2} \ge \sum_{k=1}^n \frac{1}{k}.$$

**Giải.** Giả sử $(i_1, i_2, \dots, i_n)$ là một hoán vị của $(1, 2, \dots, n)$ sao cho $a_{i_1} < a_{i_2} < \dots < a_{i_n}$. Vì $\dfrac{1}{1^2} > \dfrac{1}{2^2} > \dots > \dfrac{1}{n^2}$ nên theo $(8)$ ta có:
$$\sum_{k=1}^n \frac{a_k}{k^2} \ge \sum_{k=1}^n \frac{a_{i_k}}{k^2}$$
(do $(1, 2, \dots, n)$ là một hoán vị của $(i_1, i_2, \dots, i_n)$).

Mặt khác, bằng phương pháp quy nạp toán học, dễ dàng chứng minh được $a_{i_k} \ge k\ \forall k = \overline{1, n}$. Vậy:
$$\sum_{k=1}^n \frac{a_{i_k}}{k^2} \ge \sum_{k=1}^n \frac{k}{k^2} = \sum_{k=1}^n \frac{1}{k}.$$

Từ đó suy ra $\sum_{k=1}^n \dfrac{a_k}{k^2} \ge \sum_{k=1}^n \dfrac{1}{k}$. Đẳng thức xảy ra khi và chỉ khi $a_k = k\ \forall k = \overline{1, n}$.

**Lời giải khác của Bài toán 1.** Các dãy số $(bc, ac, ab)$ và $(a^2 + bc, b^2 + ac, c^2 + ab)$ có thứ tự ngược nhau (bạn đọc tự chứng minh). Khi đó:
$$bc(a^2 + bc) + ac(b^2 + ac) + ab(c^2 + ab) \le bc(b^2 + ac) + ac(c^2 + ab) + ab(a^2 + bc).$$
Từ đó suy ra bất đẳng thức $(1')$.

## Một số bài tập dành cho bạn đọc

1. Cho $a, b, c$ là độ dài các cạnh của một tam giác bất kì. Chứng minh rằng:
   $$2\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge \frac{a}{c} + \frac{c}{b} + \frac{b}{a} + 3.$$
2. Giả sử $a, b, c$ là các số dương. Chứng minh bất đẳng thức:
   $$\frac{a^3}{b^2 - bc + c^2} + \frac{b^3}{c^2 - ca + a^2} + \frac{c^3}{a^2 - ab + b^2} \ge 3\frac{ab + bc + ca}{a + b + c}.$$
3. Giả sử $a, b, c$ là ba số dương. Chứng minh rằng:
   $$a^3b + b^3c + c^3a \ge a^2bc + b^2ca + c^2ab.$$
