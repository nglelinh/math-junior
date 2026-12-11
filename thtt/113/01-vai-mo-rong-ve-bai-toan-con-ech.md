---
layout: thtt_article
title: "Vài mở rộng về «Bài toán con ếch» trong Kỳ thi Toán quốc tế lần thứ 21"
slug: "01-vai-mo-rong-ve-bai-toan-con-ech"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Phan Đức Thành"
issue: 113
month: "3–4"
year: 1980
magazine_pages: "1–3"
lang: vi
permalink: /thtt/113/01-vai-mo-rong-ve-bai-toan-con-ech/
---

Trong bài này chúng ta xét vài mở rộng của bài toán «con ếch nhảy» từ đỉnh $A$ của một hình bát giác đều (Bài toán số 6 trong kỳ thi vô địch Toán quốc tế lần thứ 21).

**Bài toán 1.** *Một con ếch nhảy từ đỉnh $A$ của đa giác đều $2y$ cạnh. Tại mỗi đỉnh của đa giác trừ đỉnh đối tâm $E$ con ếch có thể nhảy một bước sang một trong hai đỉnh kề. Đến $E$ thì ếch dừng lại ở luôn tại đó.*

*Gọi $A_n$ là số đường đi phân biệt của con ếch xuất phát từ $A$ đi đến $E$ bằng đúng $n$ bước nhảy. Hãy xác định $A_n$?*

**Bài toán 2.** *Tại mỗi đỉnh của đa giác đều $2y$ cạnh, xuất phát từ $A$ ếch có thể nhảy một bước sang một trong hai đỉnh kề. Ta nói rằng, ếch trở lại $A$ lần đầu tiên đúng $m$ bước nhảy nếu với $n < m$ bước nhảy ếch chưa có mặt ở $A$ và ở bước nhảy thứ $m$ ếch có mặt ở $A$. Trong $C_{2n}^n$ đường đi phân biệt để ếch xuất phát từ $A$ có bao nhiêu đường đi phân biệt để ếch trở lại $A$ lần đầu tiên đúng $2n$ bước nhảy ($n < y$).*

### 1. Biểu diễn bằng đường đi gấp khúc

Mỗi bước nhảy theo chiều kim đồng hồ ta biểu thị bằng số $+1$ và mỗi bước ếch nhảy ngược chiều kim đồng hồ ta biểu thị bằng số $-1$. Như vậy mỗi đường đi phân biệt của con ếch có $n$ bước nhảy sẽ được biểu thị bằng một dãy $n$ ký hiệu $+1$ và $-1$.

Giả sử có $p$ ký hiệu $+1$ và $q$ ký hiệu $-1$ trong đó $p > q$. Ngôn ngữ toán học của bài toán 1 liên quan đến sự sắp xếp $x = p + q$ ký hiệu $e_1, e_2, \dots, e_x$ ($e_i = \pm 1$) trong đó có $p$ ký hiệu $+1$ và $q$ ký hiệu $-1$. Tổng riêng $S_k = e_1 + e_2 + \dots + e_k$ là hiệu số của số ký hiệu $+1$ và $-1$ sau khi ếch đã nhảy được $k$ bước. Rõ ràng là $S_x = p - q$ và

$$\left. \begin{aligned} S_i - S_{i-1} &= e_i = \pm 1 \\ S_0 &= 0 \quad (i = 1, 2, \dots, x) \end{aligned} \right\} \tag{1}$$

Ngược lại mỗi bộ $\{S_1, S_2, \dots, S_x\}$ các số nguyên thỏa mãn (1) là một kết cục có thể của ếch nhảy.

**Định nghĩa.** Giả sử $x > 0$ và $y$ là các số nguyên. Ta gọi một đường đi $\{S_1, S_2, \dots, S_x\}$ từ gốc tọa độ đến điểm $(x, y)$ là đường gấp khúc với đỉnh có các hoành độ $0, 1, \dots, x$ và tung độ $S_0, S_1, \dots, S_x$ thỏa mãn điều kiện (1) và sao cho $S_x = y$.

Trong bài toán 1 đang xét nếu $p$ các ký hiệu $e_i$ dương và $q$ ký hiệu $e_i$ âm thì

$$x = p + q, \qquad y = p - q. \tag{2}$$

Điểm tùy ý $(x, y)$ có thể nối bởi đường đi với gốc tọa độ khi và chỉ khi $x$ và $y$ có dạng (2). Trong trường hợp đó $p$ ký hiệu dương $e_i$ có thể sắp xếp theo $x = p + q$ vị trí có thể có bằng

$$N(x, y) = C_{p+q}^p = C_{p+q}^q = C_x^{(x+y)/2} = C_x^{(x-y)/2} \tag{3}$$

phương pháp khác nhau.

Nếu $x$ và $y$ không có dạng (2) ta quy ước viết $N(x, y) = 0$. Khi ấy có đúng $N(x, y)$ đường đi khác nhau từ gốc tọa độ đến điểm $(x, y)$.

Ta sẽ chứng minh rằng (xem định lý 1) với $y > 0$ có $\frac{y}{x} N(x, y)$ đường đi thỏa mãn điều kiện $S_1 > 0, S_2 > 0, \dots, S_{x-1} > 0, S_x = y$.

### 2. Nguyên lý phản chiếu và Định lý Bertrand

Giả sử $A = (a, b)$ và $B = (c, d)$ là $2$ điểm có các tọa độ nguyên đặt trong phần tư thứ nhất và sao cho $c > a \ge 0, b > 0, d > 0$ (Xem hình 1).

Ta gọi điểm $A' = (a, -b)$ là hình chiếu của điểm $A$ đối với trục $x$. Dễ dàng chứng minh được:

**Bổ đề (nguyên lý phản chiếu).** *Số những đường đi từ $A$ đến $B$ tiếp xúc hay cắt trục $x$ bằng số tất cả các đường đi từ $A'$ đến $B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Nguyên lý phản chiếu qua trục x">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có định lý quan trọng sau:

**Định lý 1 (Béc-tơ-răng).** *Giả sử $x > 0, y > 0$. Số các đường đi $\{S_1, S_2, \dots, S_x = y\}$ từ gốc tọa độ đến điểm $(x, y)$ sao cho $S_1 > 0, S_2 > 0, \dots, S_x > 0$ bằng $\frac{y}{x} N(x, y)$.*

Chẳng hạn: có $N(5, 1) = C_5^3 = 10$ đường đi nối điểm $O$ đến điểm $B = (5, 1)$ trong đó có

$$C_4^2 - C_4^1 = \frac{1}{5} N(5, 1) = 2$$

đường đi thỏa mãn điều kiện $S_i > 0$, đó là các đường đi $(1, 2, 1, 2, 1)$ và $(1, 2, 3, 2, 1)$ (Xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Đường đi từ gốc tọa độ O đến điểm B(5, 1)">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh định lý 1.* Với $S_1 = 1$, số đường đi chấp nhận được bằng $1$. Do đó tổng số các đường đi chấp nhận được bằng số những đường đi từ điểm $(1, 1)$ đến điểm $(x, y)$ không tiếp xúc với trục $x$ và không cắt trục $x$. Theo nguyên lý phản chiếu số ấy bằng

$$\begin{aligned}
N(x - 1, y - 1) - N(x - 1, y + 1) &= C_{p+q-1}^{p-1} - C_{p+q-1}^{q-1} \\
&= \frac{p - q}{p + q} C_{p+q}^p = \frac{y}{x} N(x, y).
\end{aligned}$$

### 3. Định lý đối ngẫu

Cho đường đi $\{S_1, S_2, \dots, S_x\}$. Ta xét đường đi nhận được từ đường đi đó bằng cách thay đổi thứ tự các $e_i$ bởi thứ tự ngược lại, tức là xét đường đi $\{S_1', S_2', \dots, S_x'\}$ trong đó

$$\begin{cases}
S_1' = e_x \\
S_2' = e_x + e_{x-1} \\
S_3' = e_x + e_{x-1} + e_{x-2} \\
\dots \\
S_0' = 0
\end{cases}
\quad \text{hay} \quad
\begin{cases}
S_1' = S_x - S_{x-1} \\
\dots \\
S_i' = S_x - S_{x-i} \\
\dots \\
S_x' = S_x.
\end{cases}$$

Dễ dàng nhận thấy rằng đường đi thuận và đường đi ngược có tính chất là: đường này nhận được từ đường kia bằng cách quay $180^\circ$. Do đó mỗi tính chất của đường đi thuận tương ứng với một tính chất về đường đi ngược. Chẳng hạn định lý 1 cho ta số đường đi ngược $\{S_1', \dots, S_x'\}$ nối gốc tọa độ với điểm $(x, y)$ thỏa mãn điều kiện $S_i' > 0$ ($i = 1, 2, \dots, x$) hay $S_x > S_{x-i}$ ($i = 1, 2, \dots, x-1$).

Vậy tương ứng với định lý 1 ta có:

**Định lý 2.** *Số những đường đi $\{S_1, \dots, S_x\}$ từ điểm $(0, 0)$ đến điểm $(x, y)$ sao cho*

$$S_1 < S_x,\; S_2 < S_x,\; \dots,\; S_{x-1} < S_x$$

*trong đó $S_x = y > 0$, bằng*

$$A_x = \frac{y}{x} N(x, y).$$

Nhờ định lý 2 ta suy ra rằng số đường đi phân biệt của ếch nhảy xuất phát từ $A$ đến $E$ sau đúng $m$ bước nhảy là

$$A_m = \begin{cases}
\dfrac{y}{2n} N(2n, y) & \text{nếu } m = 2n, \\[6pt]
0 & \text{nếu } m \ne 2n.
\end{cases}$$

### 4. Áp dụng cho hình bát giác đều

Ta xét bài toán con ếch nhảy theo hình bát giác đều (tức là khi $y = 4$).

Gọi $b_{2n}$ là số dãy $2n$ ký hiệu $e_i$ trong đó số ký hiệu $+1$ nhiều hơn $-1$ (tức là $p > q$). Rõ ràng $b_{2n-1} = 0$. Trong trường hợp này $x = 2n, y = 4$. Theo định lý 2 ta có:

$$b_{2n} = \frac{4}{2n} C_{2n}^{n+2}.$$

Từ đó suy ra được $b_{2n}$ thỏa mãn

$$b_{2n} = 4 b_{2n-2} - 2 b_{2n-4}.$$

### 5. Giải Bài toán 2

Bài toán 2 liên quan đến nghiên cứu số đường đi nối gốc tọa độ với điểm $N = (2n, 0)$ đặt trên trục $x$ ($n < y$).

Dĩ nhiên là các đỉnh có hoành độ lẻ không thể đặt trên trục $x$. Ta đặt

$$B_{2n} = \frac{1}{n + 1} C_{2n}^n \tag{6}$$

*(Chú thích: bản in gốc in nhầm mẫu số thành $n + 2$, đối chiếu với ví dụ và phép chứng minh bên dưới là $n + 1$.)*

Lời giải của bài toán 2 chứa trong mệnh đề sau.

**Mệnh đề.** *Trong $C_{2n}^n$ đường đi phân biệt của ếch nhảy xuất phát từ $A$ đúng $2n$ bước nhảy trở về $A$ có:*

a) *Đúng $B_{2n-2}$ đường đi sao cho*

$$S_1 > 0,\; S_2 > 0,\; \dots,\; S_{2n-1} > 0,\; S_{2n} = 0, \tag{7}$$

*do đó có đúng $2 B_{2n-2}$ đường đi phân biệt để ếch xuất phát từ $A$ đúng $2n$ bước nhảy lần đầu tiên trở về $A$.*

b) *Đúng $B_{2n}$ đường đi sao cho*

$$S_1 \ge 0,\; S_2 \ge 0,\; \dots,\; S_{2n-1} \ge 0,\; S_{2n} = 0. \tag{8}$$

Chẳng hạn: với $n = 3$, trong $C_6^3 = 20$ đường đi từ gốc $O$ đến điểm $N = (6, 0)$ bằng đúng $6$ bước nhảy có

$$2 B_4 = 2 \cdot \frac{1}{3} C_4^2 = 2 \cdot 2 = 4$$

đường đi lần đầu tiên ếch trở về $N$ bằng đúng $6$ bước nhảy.

*Chứng minh.* (xem hình vẽ 2)

a) Chú ý rằng mỗi đường đi thỏa mãn điều kiện (7) phải đi qua điểm $N_1 = (2n - 1, 1)$. Theo định lý 1 số đường đi từ gốc tọa độ đến điểm $N_1$ sao cho $S_1 > 0, \dots, S_{2n-2} > 0$ bằng

$$\frac{1}{2n - 1} C_{2n-1}^{n-1} = \frac{1}{n} C_{2n-2}^{n-1} = B_{2n-2}.$$

b) Giả sử thỏa mãn điều kiện (7). Bằng cách bỏ đi các đoạn đầu và cuối ta nhận được đường đi nối điểm $O_1 = (1, 1)$ và $N_1 = (2n - 1, 1)$ không có điểm nào trong những đỉnh của đường này nằm dưới đường $y = 1$. Bằng cách chuyển gốc tọa độ về điểm $O_1$ ta nhận thấy rằng đường đi từ $O_1$ đến $N_1$ thỏa mãn điều kiện (8). Điểm $N_1$ bây giờ có tọa độ là $(2n - 2, 0)$. Như vậy ta đã thiết lập được sự tương ứng một – một giữa các đường đi như vậy và tất cả các đường đi thỏa mãn (8). Mệnh đề đã được chứng minh hoàn toàn.
