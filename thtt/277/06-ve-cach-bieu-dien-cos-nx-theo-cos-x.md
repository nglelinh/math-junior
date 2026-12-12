---
layout: thtt_article
title: "Về cách biểu diễn cos nx theo cos x"
slug: "06-ve-cach-bieu-dien-cos-nx-theo-cos-x"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trương Công Thành (Nhà xuất bản Giáo dục)"
issue: 277
month: "07"
year: 2000
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/277/06-ve-cach-bieu-dien-cos-nx-theo-cos-x/
---

Trên tạp chí THTT số 249 (3/1998) có bài *"Nhị thức Niutơn với các hàm số sin và cosin"* của tác giả Nguyễn Công Sử, trong đó trình bày cách tìm công thức tổng quát biểu diễn $\cos nx$ và $\sin nx$ theo $\cos x, \sin x$ nhờ tam giác số trong bảng Pascal.

Bài báo này góp thêm một ý về cách xác định các hệ số của sự biểu diễn $\cos nx$ theo $\cos x$.

Một vài công thức biểu diễn đầu tiên của $\cos nx$ theo $\cos x$ là:

$$\begin{aligned}
\cos 0x &= 1 \\
\cos x &= 1\cos x \\
\cos 2x &= 2\cos^2 x - 1 \\
\cos 3x &= 4\cos^3 x - 3\cos x \\
\cos 4x &= 8\cos^4 x - 8\cos^2 x + 1 \\
\cos 5x &= 16\cos^5 x - 20\cos^3 x + 5\cos x \\
\cos 6x &= 32\cos^6 x - 48\cos^4 x + 18\cos^2 x - 1 \\
\cos 7x &= 64\cos^7 x - 112\cos^5 x + 56\cos^3 x - 7\cos x
\end{aligned}$$

Nếu chỉ xét các hệ số của các biểu thức trên ta được bảng hệ số dạng tam giác dưới đây (bỏ các cột ứng với hệ số $0$), trong đó $n$ là số hàng, $k$ là số cột, giao giữa hàng $n$ và cột $k$ là hệ số $a_{n,k}$ với $m = n - 2k$.

Dạng tổng quát:

$$\cos nx = \sum_{0 \le k \le \frac{n}{2}} a_{n,k} \cos^{n-2k} x = a_{n,0}\cos^n x + a_{n,1}\cos^{n-2} x + a_{n,2}\cos^{n-4} x + \dots$$

| $n \backslash k$ | $0$ | $1$ | $2$ | $3$ |
|---:|---:|---:|---:|---:|
| $0$ | $1$ | | | |
| $1$ | $1$ | | | |
| $2$ | $2$ | $-1$ | | |
| $3$ | $4$ | $-3$ | | |
| $4$ | $8$ | $-8$ | $1$ | |
| $5$ | $16$ | $-20$ | $5$ | |
| $6$ | $32$ | $-48$ | $18$ | $-1$ |
| $7$ | $64$ | $-112$ | $56$ | $-7$ |

Từ bảng hệ số một cách tự nhiên xuất hiện câu hỏi: Cấu trúc của bảng số trên như thế nào?

Các hệ số $a_{n,k}$ trong bảng có mối liên hệ gì?

Có thể viết nối tiếp bảng trên một cách nhanh chóng không?

Có thể viết ngay công thức $\cos nx$ theo $\cos x$ với mỗi số $n$?

### 1) Công thức xuất phát

Từ $2\cos nx = 2\cos((n - 1)x + x) = 2\cos(n - 1)x\cos x - 2\sin(n - 1)x\sin x$ và $-2\sin(n - 1)x\sin x = \cos nx - \cos(n - 2)x$ với mọi $n \ge 2$ ta có:

$$\cos nx = 2\cos(n - 1)x\cos x - \cos(n - 2)x \qquad (1)$$

### 2) Mối liên hệ giữa các hệ số $a_{n,k}$

Vì $\cos^{n-2k} x = \cos^{(n-1)-2k} x \cdot \cos x = \cos^{(n-2)-2(k-1)} x$ nên từ (1) có:

$$a_{n,k} = 2a_{n-1,k} - a_{n-2,k-1} \qquad (2)$$

với $1 \le k \le \dfrac{n}{2},\; n \ge 2$ và:

$$a_{n,0} = 2a_{n-1,0} \quad \text{với } k = 0,\; n \ge 2 \qquad (2')$$
$$a_{2k,k} = (-1)^k \quad \text{với } n = 2k \qquad (2'')$$

Chẳng hạn: $a_{5,0} = 2a_{4,0} = 2 \cdot 8 = 16$; $a_{6,3} = (-1)^3 = -1$; $a_{7,2} = 2a_{6,2} - a_{5,1} = 2 \cdot 18 - (-20) = 56$.

Hệ thức $(2')$ và $(2'')$ có thể coi là trường hợp riêng của (2) nếu đặt $a_{n,k} = 0$ với $k < 0$ hoặc $n < 2k$.

Nhờ công thức (2) bạn có thể viết tiếp bảng hệ số $a_{n,k}$.

### 3) Chú ý: Tổng các hệ số của một hàng tùy ý bằng $1$, nghĩa là:

$$\sum_{0 \le k \le \frac{n}{2}} a_{n,k} = 1 \qquad (3)$$

Thực vậy, (3) đúng với $n = 1, 2, 3$. Giả sử (3) đúng với mọi số không lớn hơn $n$ thì:

$$\sum_{0 \le k \le \frac{n}{2}} a_{n,k} = 2\sum_{0 \le k \le \frac{n-1}{2}} a_{n-1,k} - \sum_{0 \le k-1 \le \frac{n-2}{2}} a_{n-2,k-1} = 2 \cdot 1 - 1 = 1.$$

Vậy (3) đúng với $n$.

### 4) Công thức tổng quát của $a_{n,k}$

Có thể viết:

$$\begin{aligned}
\cos 6x &= \frac{6}{6} \cdot 2^5 \cdot C_6^0 \cos^6 x - \frac{6}{5} \cdot 2^3 \cdot C_5^1 \cos^4 x + \frac{6}{4} \cdot 2^1 \cdot C_4^2 \cos^2 x - \frac{6}{3} \cdot 2^{-1} \cdot C_3^3, \\
\cos 7x &= \frac{7}{7} \cdot 2^6 \cdot C_7^0 \cos^7 x - \frac{7}{6} \cdot 2^4 \cdot C_6^1 \cos^5 x + \frac{7}{5} \cdot 2^2 \cdot C_5^2 \cos^3 x - \frac{7}{4} \cdot 2^0 \cdot C_4^3 \cos x.
\end{aligned}$$

Ta sẽ chứng minh bằng quy nạp rằng:

$$a_{n,k} = (-1)^k \frac{n}{n - k} \cdot 2^{n-1-2k} \cdot C_{n-k}^k \qquad (4)$$

Dễ thấy (4) đúng với $n = 1, 2, 3$. Giả sử (4) đúng với mọi số không lớn hơn $n$ thì:

$$\begin{aligned}
a_{n,k} &= 2a_{n-1,k} - a_{n-2,k-1} \\
&= (-1)^k \frac{n - 1}{n - 1 - k} \cdot 2^{n-1-2k} \cdot C_{n-1-k}^k - (-1)^{k-1} \frac{n - 2}{n - 1 - k} \cdot 2^{n-1-2k} \cdot C_{n-1-k}^{k-1} \\
&= (-1)^k \frac{2^{n-1-2k}}{n - 1 - k} \left((n - 1)C_{n-1-k}^k + (n - 2)C_{n-1-k}^{k-1}\right) \\
&= (-1)^k \frac{n}{n - k} \cdot 2^{n-1-2k} \cdot C_{n-k}^k.
\end{aligned}$$

Vậy (4) đúng với $n$.

Nhờ công thức tổng quát của $a_{n,k}$ ta có thể viết được ngay công thức biểu diễn $\cos nx$ theo $\cos x$ với mỗi $n$, chẳng hạn $\cos 6x, \cos 7x$ như ở trên.

### 5) Mối liên hệ giữa số $a_{n,k}$ với hệ số trong khai triển nhị thức Niutơn

Ta cũng có thể viết:

$$\begin{aligned}
\cos 6x &= \cos^6 x (1 \cdot C_6^0 + 1 \cdot C_6^2 + 1 \cdot C_6^4 + 1 \cdot C_6^6) \\
&\quad - \cos^4 x (1 \cdot C_6^2 + 2 \cdot C_6^4 + 3 \cdot C_6^6) \\
&\quad + \cos^2 x (1 \cdot C_6^4 + 3 \cdot C_6^6) \\
&\quad - \cos^0 x (1 \cdot C_6^6)
\end{aligned}$$

$$\begin{aligned}
\cos 7x &= \cos^7 x (1 \cdot C_7^0 + 1 \cdot C_7^2 + 1 \cdot C_7^4 + 1 \cdot C_7^6) \\
&\quad - \cos^5 x (1 \cdot C_7^2 + 2 \cdot C_7^4 + 3 \cdot C_7^6) \\
&\quad + \cos^3 x (1 \cdot C_7^4 + 3 \cdot C_7^6) \\
&\quad - \cos x (1 \cdot C_7^6)
\end{aligned}$$

Lập bảng các hệ số của các công thức trên (bỏ các dấu cộng) rồi *quay bảng* đó ta được bảng sau, trong đó thừa số bên trái của mỗi tích lập thành tam giác số Paxcan:

$$\begin{array}{ccccccc}
& & & 1 \cdot C_n^0 & & & \\
& & 1 \cdot C_n^2 & & 1 \cdot C_n^2 & & \\
& 1 \cdot C_n^4 & & 2 \cdot C_n^4 & & 1 \cdot C_n^4 & \\
1 \cdot C_n^6 & & 3 \cdot C_n^6 & & 3 \cdot C_n^6 & & 1 \cdot C_n^6
\end{array}$$

Nếu các bạn biết phép tính ma trận thì có thể viết:

$$\cos 6x = \begin{bmatrix} C_6^0 & C_6^2 & C_6^4 & C_6^6 \end{bmatrix} \begin{bmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 1 & 2 & 1 \\ 1 & 3 & 3 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ \cos^2 x \\ -\cos^4 x \\ \cos^6 x \end{bmatrix}$$

$$\cos 7x = \begin{bmatrix} C_7^0 & C_7^2 & C_7^4 & C_7^6 \end{bmatrix} \begin{bmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 1 & 2 & 1 \\ 1 & 3 & 3 & 1 \end{bmatrix} \begin{bmatrix} -\cos x \\ \cos^3 x \\ -\cos^5 x \\ \cos^7 x \end{bmatrix}$$

So sánh bảng số trên với công thức (4), rút ra công thức sau với $0 \le k \le \dfrac{n}{2}$:

$$C_k^0 \cdot C_n^{2k} + C_{k+1}^1 \cdot C_n^{2k+2} + C_{k+2}^2 \cdot C_n^{2k+4} + \dots = \frac{n}{n - k} \cdot 2^{n-1-2k} \cdot C_{n-k}^k$$

hay

$$\sum_{0 \le t \le \frac{n}{2} - k} C_{k+t}^t C_n^{2(k+t)} = \frac{n}{n - k} \cdot 2^{n-1-2k} \cdot C_{n-k}^k \qquad (5)$$

Bạn đọc có thể chứng minh được công thức (5) hay không?

Tương tự như trên, các bạn hãy lập bảng hệ số và tìm dạng tổng quát của hệ số trong công thức biểu diễn $\sin nx$ theo $\sin x$.
