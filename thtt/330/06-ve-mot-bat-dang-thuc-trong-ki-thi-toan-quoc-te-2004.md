---
layout: thtt_article
title: "Về một bất đẳng thức trong kì thi Toán quốc tế 2004"
slug: "06-ve-mot-bat-dang-thuc-trong-ki-thi-toan-quoc-te-2004"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Xuân Đáng, Đỗ Văn Đức, Trần Quốc Hoàn"
issue: 330
month: "12"
year: 2004
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/330/06-ve-mot-bat-dang-thuc-trong-ki-thi-toan-quoc-te-2004/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/photos/banner-thst.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*TRẦN XUÂN ĐÁNG (GV trường THPT chuyên Lê Hồng Phong, Nam Định), ĐỖ VĂN ĐỨC (GV trường THPT chuyên Lương Văn Tụy, Ninh Bình), TRẦN QUỐC HOÀN (HS 12T, THPT chuyên Nguyễn Trãi, Hải Dương)*

**Lời tòa soạn.** Trong kì thi Ôlympic Toán Quốc tế lần thứ 45 (năm 2004) tổ chức tại Hy Lạp có bài toán sau:

### Bài toán 1

*Cho số nguyên $n \ge 3$. Giả sử $t_1, t_2, \dots, t_n$ là các số thực dương sao cho*

$$n^2 + 1 > (t_1 + t_2 + \dots + t_n)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_n}\right). \qquad (1)$$

*Chứng minh rằng $t_i, t_j, t_k$ là độ dài ba cạnh của một tam giác với mọi $i, j, k$ thỏa mãn $1 \le i < j < k \le n$.*

Dưới đây trình bày tổng hợp một số cách giải bài toán 1 và các bài toán tổng quát hơn của ba bạn.

**Lời giải 1.** Bất đẳng thức (BĐT) (1) tương đương với

$$\left(\sum_{i=1}^{n} t_i\right)\left(\sum_{j=1}^{n} \frac{1}{t_j}\right) - n^2 < 1 \Leftrightarrow \sum_{1 \le i < j \le n} \left(\frac{t_i}{t_j} + \frac{t_j}{t_i}\right) - n(n-1) < 1 \Leftrightarrow \sum_{1 \le i < j \le n} \left(\frac{t_i}{t_j} + \frac{t_j}{t_i} - 2\right) < 1$$

$$\Leftrightarrow \sum_{1 \le i < j \le n} \left(\sqrt{\frac{t_i}{t_j}} - \sqrt{\frac{t_j}{t_i}}\right)^2 < 1. \qquad (2)$$

Nếu tồn tại ít nhất một bộ ba số $t_i, t_j, t_k$ với $1 \le i < j < k \le n$ sao cho $t_k \ge t_i + t_j$ thì

$$\begin{aligned}
\left(\sqrt{\frac{t_k}{t_i}} - \sqrt{\frac{t_i}{t_k}}\right)^2 + \left(\sqrt{\frac{t_k}{t_j}} - \sqrt{\frac{t_j}{t_k}}\right)^2 &= \frac{(t_k - t_i)^2}{t_i t_k} + \frac{(t_k - t_j)^2}{t_j t_k} \\
&\ge \frac{(t_k - t_i)t_j}{t_i t_k} + \frac{(t_k - t_j)t_i}{t_j t_k} = \frac{t_i}{t_j} + \frac{t_j}{t_i} - \frac{t_i + t_j}{t_k} \ge 2 - 1 = 1.
\end{aligned}$$

Từ đó suy ra BĐT (2) không thỏa mãn. Vậy mọi bộ ba số $t_i, t_j, t_k$ với $1 \le i < j < k \le n$ thỏa mãn (1) đều lập thành ba cạnh của một tam giác.

**Lời giải 2.** Giả sử tồn tại ba số nào đó, ta kí hiệu chúng là $t_1, t_2, t_3$ mà $t_1 + t_2 \le t_3$ $(*)$. Khi đó áp dụng BĐT Cô-si ta có

$$\begin{aligned}
(t_1 + t_2 + t_3)\left(\frac{1}{t_1} + \frac{1}{t_2} + \frac{1}{t_3}\right) &= 3 + \frac{t_2}{t_1} + \frac{t_1}{t_2} + \frac{t_1 + t_2}{t_3} + t_3\left(\frac{1}{t_1} + \frac{1}{t_2}\right) \\
&\ge 3 + 2 + \frac{t_1 + t_2}{t_3} + 4\frac{t_3}{t_1 + t_2} \\
&\ge 5 + 5\sqrt[5]{\frac{t_1 + t_2}{t_3}\left(\frac{t_3}{t_1 + t_2}\right)^4} = 5 + 5\sqrt[5]{\left(\frac{t_3}{t_1 + t_2}\right)^3} \ge 5 + 5 = 10. \qquad (3)
\end{aligned}$$

Mọi đẳng thức ở (3) xảy ra $\Leftrightarrow \begin{cases} t_1 = t_2 \\ t_3 = 2t_1. \end{cases}$

- Với $n = 3$ thì từ (3) suy ra không thỏa mãn (1), nghĩa là $(*)$ không thể xảy ra.
- Với $n \ge 4$, áp dụng BĐT (3), BĐT Cô-si và BĐT Bu-nhi-a-cốp-xki $\left(\sum_{i=1}^{m} a_i\right)\left(\sum_{i=1}^{m} \frac{1}{a_i}\right) \ge m^2$ (4), ta có:

$$\begin{aligned}
(t_1 + t_2 + \dots + t_n)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_n}\right) &= (t_1 + t_2 + t_3)\left(\frac{1}{t_1} + \frac{1}{t_2} + \frac{1}{t_3}\right) \\
&\quad + \sum_{i=4}^{n} \left[(t_1 + t_2 + t_3)\frac{1}{t_i} + \left(\frac{1}{t_1} + \frac{1}{t_2} + \frac{1}{t_3}\right)t_i\right] + \left(\sum_{i=4}^{n} t_i\right)\left(\sum_{i=4}^{n} \frac{1}{t_i}\right) \\
&\ge 10 + (n - 3) \cdot 2\sqrt{(t_1 + t_2 + t_3)\left(\frac{1}{t_1} + \frac{1}{t_2} + \frac{1}{t_3}\right)} + (n - 3)^2 \\
&\ge 10 + 2\sqrt{10}(n - 3) + (n - 3)^2 = (n + \sqrt{10} - 3)^2. \qquad (5)
\end{aligned}$$

Đẳng thức ở (5) xảy ra $\Leftrightarrow t_1 = t_2$, $t_3 = 2t_1$ và $t_i = \frac{2\sqrt{10}}{5} t_1$ với $i = 4, 5, \dots, n$.

Từ biểu thức cuối cùng của (5) suy ra với $n \ge 4$ thì

$$\left(\sum_{i=1}^{n} t_i\right)\left(\sum_{j=1}^{n} \frac{1}{t_j}\right) \ge 10 + 2\sqrt{10}(n - 3) + (n - 3)^2 = n^2 + 1 + 2(\sqrt{10} - 3)(n - 3) > n^2 + 1,$$

điều này trái với BĐT (1), nghĩa là $(*)$ không thể xảy ra. Vậy với $n \ge 3$ thì mọi bộ ba $t_i, t_j, t_k$ thỏa mãn (1) là độ dài ba cạnh của một tam giác.

### Các bài toán tổng quát

Lời giải 2 đã chứng minh được bài toán 2 tổng quát hơn:

**Bài toán 2.** *Cho số nguyên $n \ge 3$. Giả sử $t_1, t_2, \dots, t_n$ là các số thực dương sao cho*

$$(t_1 + t_2 + \dots + t_n)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_n}\right) < (n + \sqrt{10} - 3)^2. \qquad (6)$$

*Chứng minh rằng $t_i, t_j, t_k$ là độ dài ba cạnh của một tam giác với mọi $i, j, k$ thỏa mãn $1 \le i < j < k \le n$.*

*(Vế phải của (6) cũng có thể viết $(n + \sqrt{10} - 3)^2 = n^2 + 1 + 2(\sqrt{10} - 3)(n - 3)$.)*

**Bài toán 3.** *Với mỗi số nguyên $n \ge 3$, tìm hằng số dương $k$ lớn nhất sao cho nếu $n$ số thực dương $t_1, t_2, \dots, t_n$ thỏa mãn $(t_1 + \dots + t_n)\left(\frac{1}{t_1} + \dots + \frac{1}{t_n}\right) < k$ thì $t_i, t_j, t_k$ là độ dài ba cạnh của một tam giác với mọi $1 \le i < j < k \le n$.*

Từ lời giải 2, ta có $k = (n + \sqrt{10} - 3)^2$ (với $n = 3$ là $k = 10$; với $n \ge 4$ dấu đẳng thức đạt tại $t_1 = t_2$, $t_3 = 2t_1$, $t_i = \frac{2\sqrt{10}}{5} t_1$ với $i = 4, \dots, n$).

Bạn Đỗ Văn Đức đã nêu và chứng minh bài toán tổng quát hơn nữa:

**Bài toán 4.** *Cho các số nguyên dương $n, k$ với $n \ge k \ge 3$ và giả sử $n$ số thực dương $t_1, t_2, \dots, t_n$ thỏa mãn*

$$(t_1 + t_2 + \dots + t_n)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_n}\right) < \left(n + \sqrt{2k^2 - 4k + 4} - k\right)^2.$$

*Chứng minh rằng mỗi số trong $k$ số $t_{i_1}, t_{i_2}, \dots, t_{i_k}$ đều nhỏ hơn tổng của $k - 1$ số còn lại với $1 \le i_1 < i_2 < \dots < i_k \le n$.*

**Lời giải.** Nếu tồn tại $t_1, t_2, \dots, t_k$ mà $t_1 + t_2 + \dots + t_{k-1} \le t_k$, ta chứng minh:

$$(t_1 + t_2 + \dots + t_k)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_k}\right) \ge 2(k - 1)^2 + 2. \qquad (6')$$

Thật vậy, đặt $(k - 1)^2 + 1 = p$. Áp dụng BĐT Cô-si và BĐT (4) ta có:

$$\begin{aligned}
(t_1 + \dots + t_k)\left(\frac{1}{t_1} + \dots + \frac{1}{t_k}\right) &= (t_1 + \dots + t_{k-1})\left(\frac{1}{t_1} + \dots + \frac{1}{t_{k-1}}\right) + \frac{t_1 + \dots + t_{k-1}}{t_k} + t_k\left(\frac{1}{t_1} + \dots + \frac{1}{t_{k-1}}\right) + 1 \\
&\ge (k - 1)^2 + \frac{t_1 + \dots + t_{k-1}}{t_k} + (k - 1)^2 \frac{t_k}{t_1 + \dots + t_{k-1}} + 1 \\
&\ge p + p\sqrt[p]{\left(\frac{t_k}{t_1 + \dots + t_{k-1}}\right)^{p-2}} \ge p + p\sqrt[p]{\left(\frac{t_k}{t_k}\right)^{p-2}} = 2p = 2(k - 1)^2 + 2.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow t_1 = t_2 = \dots = t_{k-1} = a > 0$, $t_k = (k - 1)a$.

- a) Nếu $n = k$ thì $(6')$ mâu thuẫn với giả thiết bài toán 4.
- b) Nếu $n \ge k + 1$ thì tương tự lời giải 2:

$$\begin{aligned}
\left(\sum_{i=1}^{n} t_i\right)\left(\sum_{i=1}^{n} \frac{1}{t_i}\right) &\ge 2(k - 1)^2 + 2 + (n - k)^2 + 2(n - k)\sqrt{2(k - 1)^2 + 2} \\
&= \left(n - k + \sqrt{2(k - 1)^2 + 2}\right)^2 = \left(n + \sqrt{2k^2 - 4k + 4} - k\right)^2,
\end{aligned}$$

mâu thuẫn với giả thiết bài toán 4. Vậy bài toán 4 được chứng minh.

### Bài toán dành cho bạn đọc

1. Cho ba số dương $a, b, c$ thỏa mãn $5abc > a^3 + b^3 + c^3$. Chứng minh rằng $a, b, c$ là độ dài các cạnh của một tam giác.
2. Cho ba số dương $a, b, c$ thỏa mãn $abc \le 2$ và $\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} < \frac{9}{4}$. Chứng minh rằng $a, b, c$ là độ dài các cạnh của một tam giác.
3. Cho số nguyên $n \ge 3$. Giả sử bất đẳng thức $(a_1^2 + a_2^2 + \dots + a_n^2)^2 > (n - 1)(a_1^4 + a_2^4 + \dots + a_n^4)$ đúng với $n$ số thực dương $a_1, a_2, \dots, a_n$. Chứng minh rằng $a_i, a_j, a_k$ là độ dài ba cạnh của một tam giác với mọi $i, j, k$ thỏa mãn $1 \le i < j < k \le n$. *(Đề thi Olympic Toán Trung Quốc, 1988)*
