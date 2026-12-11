---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/137 – Bài 10/137)"
slug: "02-giai-bai-ky-truoc-137"
section: "Giải bài kỳ trước"
issue: 140
month: "11–12"
year: 1984
magazine_pages: "4–11"
lang: vi
permalink: /thtt/140/02-giai-bai-ky-truoc-137/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/137

*Ký hiệu $S(n)$ là ước số lẻ lớn nhất của số tự nhiên $n$. Chứng minh rằng với mọi $n$ ta có:*

$$\left| \sum_{k=1}^{n} \frac{S(k)}{k} - \frac{2n}{3} \right| < 1.$$

*(Trong số 137 báo TH và TT in nhầm là $2k/3$, thành thật xin lỗi bạn đọc).*

**Lời giải:** Bất đẳng thức hiển nhiên đúng với $n = 1$, $n = 2$. Ta giả sử bất đẳng thức đúng với mọi $p < n$, tức là có:

$$\left| \sum_{k=1}^{p} \frac{S(k)}{k} - \frac{2p}{3} \right| < 1 \tag{1}$$

và ta phải chứng minh:

$$\left| \sum_{k=1}^{n} \frac{S(k)}{k} - \frac{2n}{3} \right| < 1. \tag{2}$$

Thực vậy, do

$$\frac{S(k)}{k} = \begin{cases} 1 & \text{nếu } k \text{ lẻ} \\ \dfrac{1}{2} \dfrac{S(i)}{i} & \text{nếu } k = 2i \end{cases}$$

nên nếu $n$ chẵn, $n = 2m$ ta có:

$$\begin{aligned}
\left| \sum_{k=1}^{n} \frac{S(k)}{k} - \frac{2n}{3} \right|
&= \left| \sum_{k=1}^{2m} \frac{S(k)}{k} - \frac{4m}{3} \right| \\
&= \left| \frac{1}{2} \sum_{i=1}^{m} \frac{S(i)}{i} + m - \frac{4m}{3} \right| \\
&= \frac{1}{2} \left| \sum_{i=1}^{m} \frac{S(i)}{i} - \frac{2m}{3} \right| < \frac{1}{2} \cdot 1 = \frac{1}{2} \tag{3}
\end{aligned}$$

(theo giả thiết quy nạp). Nếu $n$ lẻ và $n = 2q + 1$ ta có:

$$\begin{aligned}
\left| \sum_{k=1}^{n} \frac{S(k)}{k} - \frac{2n}{3} \right|
&= \left| \sum_{k=1}^{2q} \frac{S(k)}{k} + 1 - \frac{4q + 2}{3} \right| \\
&\le \left| \sum_{k=1}^{2q} \frac{S(k)}{k} - \frac{4q}{3} \right| + \frac{1}{3} < \frac{1}{2} + \frac{1}{3} < 1 \qquad (\text{theo (3)}).
\end{aligned}$$

Vậy $(2)$ đã được chứng minh và ta có bất đẳng thức cần chứng minh đúng với mọi số tự nhiên $n$.

*Nhận xét:* Các bạn Nguyễn Quang Thái (ĐHSP Hà Nội 1), Lã Hồng Hạnh (PTTH Nguyễn Trãi, Hà Nội) có lời giải tốt hơn cả. — *T.V.T.*

## Bài 2/137

*Cho $n$ là một số tự nhiên. Chứng minh rằng nếu phương trình $x^2 + xy - y^2 = n$ có ít nhất một nghiệm nguyên thì có vô số nghiệm nguyên.*

**Lời giải:** Ta chứng minh bằng phản chứng. Giả sử phương trình này chỉ có hữu hạn nghiệm nguyên $(x_1, y_1), (x_2, y_2), \dots, (x_k, y_k)$ khi nó có nghiệm nguyên.

Đặt $a_h = |x_h| + |y_h|$, $h = \overline{1, k}$. Không mất tổng quát, gọi $a_1$ là số lớn nhất trong các số $a_1, a_2, \dots, a_k$. Chú ý rằng, khi $a_1$ không tồn tại tương ứng với trường hợp phương trình có vô số nghiệm. Vậy mục đích của ta là chứng minh không tồn tại $a_1$.

Do có $x^2 + xy - y^2 = (x + y)^2 + (x + y)(-y) - (-y)^2$ và $x^2 + xy - y^2 = x^2 + x(x - y) - (x - y)^2$, nên khi $(x_1, y_1)$ là nghiệm thì cũng có $(x_1 + y_1, -y_1)$ và $(x_1, x_1 - y_1)$ là nghiệm. Theo cách chọn $a_1$ ta có:

$$a_1 = |x_1| + |y_1| \ge |x_1 + y_1| + |-y_1| \Rightarrow |x_1| \ge |x_1 + y_1| \tag{1}$$

và

$$a_1 = |x_1| + |y_1| \ge |x_1| + |x_1 - y_1| \Rightarrow |y_1| \ge |x_1 - y_1|. \tag{2}$$

Nếu $x_1 = 0$ thì $x_1^2 + x_1 y_1 - y_1^2 = -y_1^2 = n \le 0$, vô lý.

$y_1 = 0$ thì theo $(2)$ ta có $x_1 = 0$, vô lý (theo trên).

Vậy phải có $x_1 \ne 0$, $y_1 \ne 0$.

- Nếu $x_1, y_1$ cùng dấu thì có $|x_1 + y_1| = |x_1| + |y_1|$ nên theo $(1)$ ta có $y_1 = 0$, vô lý.
- Nếu $x_1, y_1$ khác dấu thì $|x_1 - y_1| = |x_1| + |y_1|$ nên theo $(2)$ ta có $x_1 = 0$, vô lý.

Tóm lại không thể tồn tại $a_1$, và khi phương trình có nghiệm nguyên thì nó phải có vô số nghiệm nguyên.

*Nhận xét:* Các bạn Hà Anh Vũ, Nguyễn Quang Thái (ĐHSP Hà Nội 1), Đỗ Duy Khánh (Nha Trang), Nguyễn Thục Vân (Hà Nội) chứng minh trực tiếp bằng cách chỉ ra dãy vô hạn nghiệm cũng có lời giải tương đối tốt. — *T.V.T.*

## Bài 3/137

*Cho dãy Phibônaxi, xác định như sau:*

$$u_1 = 1, \quad u_2 = 1, \quad u_n = u_{n-1} + u_{n-2} \quad \text{với } n \ge 3.$$

*Chứng minh rằng nếu $n$ là bội số của $k$ thì $u_n$ là bội số của $u_k$.*

**Lời giải (Cách 1):** *(của Hà Anh Vũ và Nguyễn Trọng Tố)*

Trước hết ta chứng minh quy nạp công thức sau theo $i$ (với $i > k$):

$$u_i = u_k \cdot u_{i - k + 1} + u_{k - 1} \cdot u_{i - k}.$$

Với $i = k + 1$ ta có $u_{k+1} = u_k \cdot u_2 + u_{k-1} \cdot u_1$.

Giả sử đã chứng minh được cho mọi số $i < m$. Ta có:

$$\begin{aligned}
u_m &= u_{m-1} + u_{m-2} \\
&= (u_k \cdot u_{m-1-k+1} + u_{k-1} \cdot u_{m-1-k}) + (u_k \cdot u_{m-2-k+1} + u_{k-1} \cdot u_{m-2-k}) \\
&= u_k(u_{m-k} + u_{m-k-1}) + u_{k-1}(u_{m-k-1} + u_{m-k-2}) \\
&= u_k \cdot u_{m-k+1} + u_{k-1} \cdot u_{m-k}.
\end{aligned}$$

Căn cứ vào công thức đó ta lại chứng minh bài toán quy nạp theo $n$.

Với $n = k$, thì $u_n \mathrel{\vdots} u_k$.

Do $u_k$ và $u_{n-k} \mathrel{\vdots} u_k$ theo giả thiết quy nạp nên

$$u_n = u_k \cdot u_{n-k+1} + u_{k-1} \cdot u_{n-k}$$

cũng chia hết cho $u_k$.

**Cách 2:** *(của Hàn Hùng Định, Lý Văn Thành, Cao Vi Ba, Đặng Vũ Sơn, Nguyễn Quang Thái)*

Gọi $x_1, x_2$ là $2$ nghiệm của phương trình $x^2 - x - 1 = 0$. Khi đó $x_1 + x_2 = 1$ và $x_1 x_2 = -1$. Do đó:

$$\begin{aligned}
u_{n+1} &= (x_1 + x_2)u_n - x_1 x_2 u_{n-1} \\
u_{n+1} - x_1 u_n &= x_2(u_n - x_1 u_{n-1}) \\
u_{n+1} - x_2 u_n &= x_1(u_n - x_2 u_{n-1}).
\end{aligned}$$

Vậy trừ đi ta có:

$$\begin{aligned}
(x_2 - x_1) u_n &= x_2(u_n - x_1 u_{n-1}) - x_1(u_n - x_2 u_{n-1}) \\
&= x_2^2(u_{n-1} - x_1 u_{n-2}) - x_1^2(u_{n-1} - x_2 u_{n-2}) \\
&= \dots \\
&= x_2^{n-1}(u_2 - x_1 u_1) - x_1^{n-1}(u_2 - x_2 u_1) \\
&= x_2^{n-1}(1 - x_1) - x_1^{n-1}(1 - x_2) \\
&= x_2^n - x_1^n \qquad (\text{vì } x_1 + x_2 = 1).
\end{aligned}$$

Vậy $u_n = \dfrac{x_1^n - x_2^n}{x_1 - x_2}$ và ta cũng có $u_k = \dfrac{x_1^k - x_2^k}{x_1 - x_2}$.

Giả sử $n = k \cdot t$. Khi đó:

$$\begin{aligned}
\frac{u_n}{u_k} &= \frac{x_1^{kt} - x_2^{kt}}{x_1^k - x_2^k} = x_1^{k(t-1)} + x_1^{k(t-2)} x_2^k + \dots + x_1^k x_2^{k(t-2)} + x_2^{k(t-1)} \\
&= x_1^{k(t-1)} + (-1)^k x_1^{k(t-3)} + \dots + (-1)^k x_2^{k(t-3)} + x_2^{k(t-1)} \qquad (\text{vì } x_1 x_2 = -1).
\end{aligned}$$

Vậy ta sẽ chứng minh $x_1^m + x_2^m$ nguyên bằng quy nạp theo $m$.

Với $m = 1$ đã có $x_1 + x_2 = 1$.

$$x_1^m + x_2^m = x_1^{m-1}(1 - x_2) + x_2^{m-1}(1 - x_1) = (x_1^{m-1} + x_2^{m-1}) + (x_1^{m-2} + x_2^{m-2}) \qquad (\text{vì } x_1 x_2 = -1).$$

Theo giả thiết quy nạp $x_1^m + x_2^m$ là nguyên. Vậy $\dfrac{u_n}{u_k}$ là nguyên. — *N.Q.T.*

## Bài 4/137

*Cho $x_1, x_2, x_3$ là các nghiệm thực của phương trình:*

$$x^3 + ax^2 + x + b = 0, \qquad b \ne 0.$$

*Chứng minh rằng khi đó:*

$$\left(x_1 - \frac{1}{x_1}\right)\left(x_2 - \frac{1}{x_2}\right) + \left(x_2 - \frac{1}{x_2}\right)\left(x_3 - \frac{1}{x_3}\right) + \left(x_3 - \frac{1}{x_3}\right)\left(x_1 - \frac{1}{x_1}\right) = 4.$$

**Lời giải:** *(của nhiều bạn)*

Theo định lý Viét thì:

$$\begin{cases}
x_1 + x_2 + x_3 = -a \\
x_1 x_2 + x_2 x_3 + x_3 x_1 = 1 \\
x_1 x_2 x_3 = -b.
\end{cases}$$

Ta có:

$$\left(x_1 - \frac{1}{x_1}\right)\left(x_2 - \frac{1}{x_2}\right) = x_1 x_2 + \frac{x_3}{x_1 x_2 x_3} - \frac{x_3(x_1^2 + x_2^2)}{x_1 x_2 x_3}.$$

Do đó:

$$\begin{aligned}
&\left(x_1 - \frac{1}{x_1}\right)\left(x_2 - \frac{1}{x_2}\right) + \left(x_2 - \frac{1}{x_2}\right)\left(x_3 - \frac{1}{x_3}\right) + \left(x_3 - \frac{1}{x_3}\right)\left(x_1 - \frac{1}{x_1}\right) \\
&= (x_1 x_2 + x_2 x_3 + x_3 x_1) + \frac{x_3 + x_1 + x_2}{x_1 x_2 x_3} - \frac{x_3(x_1^2 + x_2^2) + x_2(x_1^2 + x_3^2) + x_1(x_2^2 + x_3^2)}{x_1 x_2 x_3} \\
&= (x_1 x_2 + x_2 x_3 + x_3 x_1) + \frac{x_1 + x_2 + x_3}{x_1 x_2 x_3} - \frac{(x_1 + x_2 + x_3)(x_1 x_2 + x_2 x_3 + x_3 x_1) - 3 x_1 x_2 x_3}{x_1 x_2 x_3} \\
&= 1 + \frac{-a}{-b} - \frac{(-a)\cdot 1 + 3b}{-b} = 1 + 3 = 4 \quad \text{(đpcm)}.
\end{aligned}$$

*Nhận xét:* Nhiều bạn ở Hà Nội, Nghĩa Bình, Nha Trang (như Cao Vi Ba, Đặng Vũ Sơn, Nguyễn Hải Vinh, Nguyễn Quang Thái, Đỗ Duy Khánh, ...) có lời giải tốt. — *N.V.M.*

## Bài 5/137

*Ba góc $x, y, z$ thỏa mãn điều kiện $0 \le x \le y \le z \le 2\pi$ và*

$$\begin{cases}
\cos x + \cos y + \cos z = 0 \\
\sin x + \sin y + \sin z = 0.
\end{cases}$$

*Chứng minh rằng $x, y, z$ lập thành một cấp số cộng với công sai $\dfrac{2\pi}{3}$.*

**Lời giải:** Từ điều kiện đã cho suy ra:

$$\begin{cases}
\cos x + \cos y = -\cos z \\
\sin x + \sin y = -\sin z.
\end{cases}$$

Bình phương các vế tương ứng ta được:

$$\begin{aligned}
\cos^2 x + \cos^2 y + 2\cos x \cos y &= \cos^2 z \\
\sin^2 x + \sin^2 y + 2\sin x \sin y &= \sin^2 z.
\end{aligned}$$

Cộng vế với vế, ta được:

$$2 + 2\cos(x - y) = 1 \quad \text{hay} \quad \cos(x - y) = -\frac{1}{2}.$$

Hoàn toàn tương tự, cũng có:

$$\cos(y - z) = \cos(z - x) = -\frac{1}{2}.$$

Vì $0 \le y - x;\ z - y;\ z - x \le 2\pi$ suy ra các góc $y - x;\ z - y;\ z - x$ nhận một trong hai giá trị $\dfrac{2\pi}{3}$, $\dfrac{4\pi}{3}$. Nhưng vì $z - x = (z - y) + (y - x)$ nên chỉ có thể xảy ra:

$$z - x = \frac{4\pi}{3}; \qquad z - y = y - x = \frac{2\pi}{3}.$$

Ta được đpcm.

*Nhận xét:* Các bạn Cao Vi Ba, Đặng Vũ Sơn, Nguyễn Quang Thái, Đỗ Duy Khánh, ... có lời giải tốt. — *N.V.M.*

## Bài 6/137

*Các số dương $A$ và $B$ phải thỏa mãn điều kiện gì để tồn tại $5$ số dương $u_0, u_1, u_2, u_3, u_4$ lập thành một cấp số nhân, với $u_0 + u_4 = A$; $u_1 + u_3 = B$?*

**Lời giải:** Gọi $q$ là công bội của cấp số nhân phải tìm ($q > 0$). Ta có:

$$A = u_0 + u_4 = \frac{u_2}{q^2} + u_2 \cdot q^2 = u_2(q^{-2} + q^2),$$

$$B = u_1 + u_3 = u_2(q^{-1} + q).$$

Từ đó suy ra:

$$\begin{aligned}
Au_2 &= u_2^2(q^{-2} + q^2) \\
B^2 &= u_2^2(q^{-2} + q^2) + 2u_2^2 \tag{1}
\end{aligned}$$

hay:

$$2u_2^2 + Au_2 - B^2 = 0.$$

Vì $u_2 > 0$ nên từ phương trình này ta được:

$$u_2 = \frac{-A + \sqrt{A^2 + 8B^2}}{4}.$$

Do $q^{-2} + q^2 \ge 2$ và $q^{-1} + q \ge 2$ ta suy ra điều kiện để tồn tại $q$ là:

$$q^{-2} + q^2 = \frac{A}{u_2} \ge 2; \qquad q^{-1} + q = \frac{B}{u_2} \ge 2.$$

Từ $(1)$ suy ra, nếu $\dfrac{A}{u_2} \ge 2$ thì $\dfrac{B}{u_2} \ge 2$. Do vậy, điều kiện để tồn tại $q$ là:

$$\frac{A}{u_2} \ge 2 \quad \text{hay} \quad \frac{A}{\dfrac{-A + \sqrt{A^2 + 8B^2}}{4}} \ge 2.$$

Giải bất phương trình này ta suy ra $A \ge B$. Đó là điều kiện phải tìm. — *N.V.M.*

## Bài 7/137

*Đặt $H(u, m, n) = \sum_{k=0}^{n} (-1)^k u_k^m C_n^k$ trong đó $n, m$ là các số nguyên không âm, $u$ là cấp số cộng gồm $(n+1)$ số hạng $u_0, u_1, \dots, u_n$, số hạng đầu $u_0$ và công sai khác không, $C_n^k$ là số tổ hợp chập $k$ của $n$.*

1. *Chứng minh giá trị của $H(u, m, n)$ không phụ thuộc vào cấp số cộng $u$ khi $m < n$.*
2. *Tìm giá trị nhỏ nhất của $m$ để giá trị của $H(u, m, n)$ phụ thuộc vào $u_0$.*

**Lời giải:** Vì $u$ là cấp số cộng có công sai $d \ne 0$ nên có $u_k = u_0 + kd$. Vậy theo khai triển nhị thức Niutơn ta có:

$$\begin{aligned}
H(u, m, n) &= \sum_{k=0}^{n} (-1)^k (u_0 + kd)^m C_n^k \\
&= \sum_{k=0}^{n} (-1)^k \sum_{j=0}^{m} u_0^{m-j} (kd)^j C_m^j C_n^k \\
&= \sum_{j=0}^{m} u_0^{m-j} d^j C_m^j \sum_{k=0}^{n} (-1)^k k^j C_n^k \\
&= \sum_{j=0}^{m} u_0^{m-j} d^j C_m^j T(n, j) \tag{1}
\end{aligned}$$

với $T(n, j) = \sum_{k=0}^{n} (-1)^k k^j C_n^k$ với $0 \le j \le m$.

Bây giờ ta đi xác định giá trị của $T(n, j)$. Xét đẳng thức:

$$\sum_{k=0}^{n} (-1)^k C_n^k x^k = (1 - x)^n. \tag{2}$$

Đặt $H_i = (1 - x)^i$ với $i \ge 0$ nguyên. Dễ dàng có:

$$x H_i' = i H_i - i H_{i-1} \quad \text{với } i \ge 1 \tag{3}$$

ở đó $H_i'$ là đạo hàm của $H_i$ theo $x$.

Ta sẽ chứng minh bằng quy nạp công thức sau:

$$\sum_{k=0}^{n} (-1)^k k^j C_n^k x^k = a_0 H_n + a_1 H_{n-1} + \dots + a_j H_{n-j} \qquad \text{với } j \le n \tag{4}$$

ở đó $a_i$, $i = \overline{0, j}$ là các hằng số nào đó, còn riêng $a_j = (-1)^j n(n - 1)\dots(n - j + 1)$.

Thực vậy, lấy đạo hàm theo $x$ ở hai vế của đẳng thức $(2)$ sau đó lại nhân hai vế với $x$ và với chú ý $(3)$ ta có:

$$\sum_{k=0}^{n} (-1)^k k C_n^k x^k = n H_n - n H_{n-1}, \quad \text{ở đây } a_0 = n;\ a_1 = (-1)^1 n.$$

Vậy $(4)$ đã được chứng minh với $j = 1$. Ta giả sử $(4)$ đã đúng với mọi $r < j$ tức là có dạng:

$$\sum_{k=0}^{n} (-1)^k k^r C_n^k x^k = b_0 H_n + b_1 H_{n-1} + \dots + b_r H_{n-r} \tag{5}$$

với $b_i$, $i = \overline{0, r}$ là các hằng số nào đó và riêng $b_r = (-1)^r n(n - 1)\dots(n - r + 1)$ và ta phải chứng minh đẳng thức:

$$\sum_{k=0}^{n} (-1)^k k^{r+1} C_n^k x^k = b_0' H_n + \dots + b_{r+1}' H_{n-r-1}$$

với $b_i'$ là các hằng số nào đó, riêng $b_{r+1}' = (-1)^{r+1} n(n - 1)\dots(n - r)$. Thực vậy, từ $(5)$ lấy đạo hàm hai vế theo $x$ sau đó nhân cả hai vế với $x$ và cũng với chú ý $(3)$ ta có:

$$\begin{aligned}
\sum_{k=0}^{n} (-1)^k k^{r+1} C_n^k x^k
&= \sum_{i=0}^{r} b_i H_{n-i}' x \\
&= \sum_{i=0}^{r} b_i \left[(n - i) H_{n-i} - (n - i) H_{n-i-1}\right] \\
&= n b_0 H_n + \dots + b_r (-1)(n - r) H_{n-r-1} \\
&= b_0' H_n + \dots + b_{r+1}' H_{n-r-1}
\end{aligned}$$

với $b_0' = n b_0$; $\dots$; $b_{r+1}' = (-1)(n - r) b_r = (-1)^{r+1} n(n - 1)\dots(n - r)$. Vậy $(4)$ đã được chứng minh xong.

Với chú ý $H_0 = 1$ và khi $x = 1$ thì $H_i = 0$ với $\forall i \ge 1$, nên khi thay $x = 1$ từ $(4)$ ta có:

$$T(n, j) = \sum_{k=0}^{n} (-1)^k k^j C_n^k = \begin{cases} 0 & \text{khi } j < n \\ (-1)^n \cdot n! & \text{khi } j = n. \end{cases}$$

Vậy theo $(1)$ khi $m < n$ với chú ý $0 \le j \le m$ thì ta có $H(u, m, n) = 0$ rõ ràng không phụ thuộc vào cấp số cộng $u$. Phần 1 đã được chứng minh xong.

Cũng theo $(1)$ khi $m = n$ mà $0 \le j \le m$ ta có $H(u, n, n) = (-1)^n d^n n!$ không phụ thuộc vào $u_0$. Vậy giá trị $m$ cần tìm phải thỏa mãn $m \ge n + 1$.

Xét $(4)$ khi $j = n$ ta có:

$$\sum_{k=0}^{n} (-1)^k k^n C_n^k x^k = a_0 H_n + \dots + a_{n-1} H_1 + a_n H_0.$$

Chú ý $a_n H_0$ là hằng số, lấy đạo hàm theo $x$ cả hai vế sau đó lại nhân hai vế với $x$ và với chú ý $(3)$ ta có:

$$\begin{aligned}
\sum_{k=0}^{n} (-1)^k k^{n+1} C_n^k x^k &= a_0 x H_n' + \dots + a_{n-1} x H_1' \\
&= a_0 n H_n + c_1 H_{n-1} + \dots + (-1) a_{n-1} H_0
\end{aligned}$$

ở đó $c_i$, $i = \overline{1, n-1}$ là các hằng số nào đó. Vậy cho $x = 1$ ta có:

$$T(n, n + 1) = \sum_{k=0}^{n} (-1)^k k^{n+1} C_n^k = -a_{n-1}.$$

Lại theo $(1)$ với $m = n + 1$ ta có:

$$\begin{aligned}
H(u, n + 1, n) &= \sum_{j=0}^{n-1} u_0^{m-j} d^j C_m^j T(n, j) + u_0 d^n C_{n+1}^n T(n, n) + d^{n+1} C_{n+1}^{n+1} T(n, n + 1) \\
&= 0 + (-1)^n (n + 1)! d^n u_0 - d^{n+1} a_{n-1}
\end{aligned}$$

và do $d \ne 0$ (theo giả thiết) mà ta có $H(u, n + 1, n)$ phụ thuộc vào số hạng đầu $u_0$. Như vậy giá trị cần tìm của $m$ là $m = n + 1$. Vậy phần hai của bài toán cũng được chứng minh.

*Nhận xét:* Không có bạn nào giải trọn vẹn bài toán này. Bạn Đỗ Duy Khánh (Nha Trang) giải đúng phần 1 bằng phương pháp quy nạp và là bài giải tốt hơn cả. — *T.V.T.*

## Bài 8/137

*Cho đường thẳng $(d)$ nằm ngoài vòng tròn tâm $O$. Gọi $S$ là chân đường vuông góc hạ từ $O$ xuống $(d)$. Kẻ cát tuyến $SBC$ và tiếp tuyến $SA$. Gọi $M, N$ là giao của $AB$ và $AC$ với $(d)$. Chứng minh $SM = SN$.*

**Lời giải:** *(của Đỗ Duy Khánh và Đặng Vũ Sơn)*

Ta chứng minh bài toán tổng quát sau:

*«Cho đường thẳng $(d)$ nằm ngoài vòng tròn tâm $O$. Gọi $S$ là chân đường vuông góc hạ từ $O$ xuống $(d)$. Kẻ các cát tuyến $SBC$ và $SEF$. Gọi $M, N$ là giao của $BF$, $CE$ với $(d)$. Khi đó $SM = SN$».*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-07-bai-8-137.svg' | relative_url }}" alt="Hình minh họa Bài 8/137 — Đường tròn tâm O, cát tuyến SBC, SEF và đường thẳng (d)">
  <figcaption>Hình minh họa Bài 8/137</figcaption>
</figure>

Thật vậy, hạ $OI \perp BF$ và $OK \perp CE$. Ta có $I, K$ là điểm giữa của $BF, CE$. Và dễ dàng chứng minh được các tứ giác $OMSI$ và $ONSK$ là các tứ giác nội tiếp. Từ đó:

$$\begin{cases}
\widehat{MIS} = \widehat{MOS} \\
\widehat{NKS} = \widehat{NOS}.
\end{cases} \tag{1}$$

Xét hai tam giác $SCE$ và $SFB$ ta có: $\widehat{CSF}$ chung; $\widehat{SCE} = \widehat{SFB}$ (do cùng chắn cung $BE$).

Do đó: $\triangle SCE \sim \triangle SFB \Rightarrow \triangle SKE \sim \triangle SIB$ (do $I, K$ là điểm giữa của $BF$ và $CE$) $\Rightarrow \widehat{MIS} = \widehat{NKS}$ $(2)$.

Kết hợp $(1)$ và $(2)$ ta được: $\widehat{MOS} = \widehat{NOS}$. Như thế, $\triangle MON$ là tam giác cân tại $O$. Suy ra:

$$SM = SN \quad \text{(đpcm)}.$$

Khi $E \equiv F$ ta trở về bài toán đã ra!

*Nhận xét:* Nhiều bạn ở Hà Nội, Huế, Đà Nẵng, Hà Bắc, Gia Lai – Kon Tum có lời giải tốt; một số bạn còn sử dụng tính chất đường đối cực và chùm điều hòa để giải bài toán đã ra cũng như bài toán mở rộng. — *N.K.M.*

## Bài 9/137

*Cho tứ diện $ABCD$. Qua trọng tâm $G$ của tứ diện ta dựng một mặt phẳng $P$ tùy ý. Gọi $AA_1, BB_1, CC_1, DD_1$ là khoảng cách từ $A, B, C, D$ đến $P$. Chứng minh rằng, một trong bốn đoạn thẳng $AA_1, BB_1, CC_1, DD_1$ bằng tổng của ba đoạn thẳng còn lại.*

**Lời giải:** *(dựa theo cách giải của Đỗ Duy Khánh)*

Từ điều kiện của đề bài ta thấy chỉ có thể xảy ra một trong hai trường hợp sau:

### Trường hợp 1: Thiết diện của $[P]$ và tứ diện $ABCD$ là tam giác

*(Trường hợp này xảy ra khi giao tuyến của $[P]$ với một mặt nào đó của tứ diện hoặc đi qua trọng tâm của mặt đó hoặc chia mặt đó ra làm hai phần, một phần chỉ chứa $2$ điểm của mặt, còn phần kia chứa điểm còn lại cùng trọng tâm của mặt đó).* Trong trường hợp này luôn tồn tại một mặt của tứ diện, giả sử mặt $BCD$, nằm về một phía của $[P]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-08-bai-9-137-th1.svg' | relative_url }}" alt="Hình minh họa Bài 9/137 — Trường hợp 1: thiết diện tam giác">
  <figcaption>Bài 9/137 — Trường hợp 1</figcaption>
</figure>

Gọi $G_1$ là trọng tâm của $\triangle BCD$. Nối $BG_1$, kéo dài cắt $CD$ tại điểm giữa $I$ của $CD$. Trên $BI$ kéo dài về phía $I$ lấy điểm $B_0$ sao cho $IB_0 = IG_1$. Gọi $G_1', I_1, B_0'$ là chân các đường vuông góc hạ từ $G_1, I, B_0$ xuống $[P]$. Do các bộ điểm $(B, G_1, I, B_0)$ và $(C, I, D)$ thẳng hàng nên các bộ điểm $(B_1, G_1', I_1, B_0')$ và $(C_1, I_1, D_1)$ cũng thẳng hàng. Áp dụng định lý về đường trung bình trong hình thang lần lượt cho các hình thang $CC_1D_1D$, $G_1G_1'B_0'B_0$ và $BB_1B_0'B_0$ ta được:

$$\begin{aligned}
BB_1 + CC_1 + DD_1 &= BB_1 + 2II_1 \\
&= BB_1 + G_1G_1' + B_0B_0' \\
&= (BB_1 + B_0B_0') + G_1G_1' \\
&= 3 G_1 G_1'. \tag{1}
\end{aligned}$$

Do $G$ là trọng tâm của tứ diện $ABCD$ nên:

$$AG = 3 GG_1. \tag{2}$$

Dễ dàng chứng minh được: $\triangle AA_1G \sim \triangle G_1G_1'G$. Từ đây kết hợp với $(2)$ suy ra:

$$AA_1 = 3 G_1 G_1'. \tag{3}$$

Kết hợp $(1)$ và $(3)$ ta được: $AA_1 = BB_1 + CC_1 + DD_1$ (đpcm).

### Trường hợp 2: Thiết diện của $[P]$ và tứ diện $ABCD$ là tứ giác

*(Trường hợp này xảy ra khi giao tuyến của $[P]$ với một mặt nào đó của tứ diện chia mặt đó ra làm hai phần: một phần chỉ chứa $1$ điểm của mặt, còn phần kia chứa $2$ điểm còn lại cùng trọng tâm của mặt đó).* Khi ấy $[P]$ sẽ chia không gian ra làm $2$ phần: một phần chỉ chứa $2$ đỉnh của tứ diện, chẳng hạn $A, C$, còn phần kia chứa $2$ đỉnh còn lại $B, D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-09-bai-9-137-th2.svg' | relative_url }}" alt="Hình minh họa Bài 9/137 — Trường hợp 2: thiết diện tứ giác">
  <figcaption>Bài 9/137 — Trường hợp 2</figcaption>
</figure>

Gọi $M, N, Q$ là điểm giữa của $AC, BD$ và $MN$. Lấy điểm $O$ bất kỳ trong không gian. Ta có:

$$\begin{aligned}
\overrightarrow{OQ} &= \frac{1}{2}\left(\overrightarrow{OM} + \overrightarrow{ON}\right) \\
&= \frac{1}{2}\left[\frac{1}{2}\left(\overrightarrow{OA} + \overrightarrow{OC}\right) + \frac{1}{2}\left(\overrightarrow{OB} + \overrightarrow{OD}\right)\right] \\
&= \frac{1}{4}\left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}\right). \tag{4}
\end{aligned}$$

Do $G$ là trọng tâm của tứ diện nên:

$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \overrightarrow{0}$$

$$\Rightarrow \overrightarrow{GO} + \overrightarrow{OA} + \overrightarrow{GO} + \overrightarrow{OB} + \overrightarrow{GO} + \overrightarrow{OC} + \overrightarrow{GO} + \overrightarrow{OD} = \overrightarrow{0}$$

$$\Rightarrow \overrightarrow{OG} = \frac{1}{4}\left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}\right). \tag{5}$$

Từ $(4)$ và $(5)$ suy ra $Q \equiv G$. Tức $3$ điểm $M, G, N$ thẳng hàng và $MG = GN$ $(6)$.

Gọi $M_1, N_1$ là chân các đường vuông góc hạ từ $M, N$ xuống $[P]$. Do các bộ điểm $(A, M, C)$ và $(B, N, D)$ thẳng hàng nên các bộ điểm $(A_1, M_1, C_1)$ và $(B_1, N_1, D_1)$ cũng thẳng hàng. Áp dụng định lý về đường trung bình trong hình thang lần lượt cho các hình thang $AA_1C_1C$ và $BB_1D_1D$ ta có:

$$AA_1 + CC_1 = 2 MM_1 \tag{7}$$

$$BB_1 + DD_1 = 2 NN_1. \tag{8}$$

Đồng thời từ $(6)$ suy ra: $MM_1 = NN_1$. Từ đây kết hợp với $(7)$ và $(8)$ ta được:

$$AA_1 + CC_1 = BB_1 + DD_1.$$

Như vậy trong trường hợp này điều khẳng định của đề ra cần được thay bằng điều khẳng định sau: *«Tổng của hai trong bốn đoạn thẳng $AA_1, BB_1, CC_1, DD_1$ bằng tổng của hai đoạn còn lại».*

*Nhận xét:* Phần lớn các bạn tham gia giải bài đều phát hiện ra trường hợp còn sót của đề ra và chứng minh đúng điều khẳng định bổ sung, tuy nhiên cần chỉ rõ điều kiện xảy ra từng trường hợp để lời giải chặt chẽ hơn. — *N.K.M.*

## Bài 10/137

*Cho một đường gấp khúc $A_1 A_2 \dots A_n$ khép kín, không đồng phẳng; các điểm $A_i$ đều thuộc mặt cầu tâm $O$ bán kính $R$ cho trước. Xét biểu thức:*

$$d = \sum_{i=1}^{n} A_i B_i^2$$

*trong đó $B_i$ là hình chiếu vuông góc của một điểm $B$ trong không gian xuống $A_i A_{i+1}$ tương ứng ($A_{n+1} \equiv A_1$). Tìm vị trí của $B$ để $d$ nhỏ nhất.*

**Lời giải:** *(của Cao Vi Ba, Đặng Vũ Sơn và Đỗ Duy Khánh)*

Ta có:

$$\begin{aligned}
d &= \sum_{i=1}^{n} A_i B_i^2 = \sum_{i=1}^{n} \left(BA_i^2 - BB_i^2\right) \\
&= \sum_{i=1}^{n} BA_i^2 - \sum_{i=1}^{n} BB_i^2 \\
&= \sum_{i=1}^{n} BA_{i+1}^2 - \sum_{i=1}^{n} BB_i^2 \\
&= \sum_{i=1}^{n} \left(BA_{i+1}^2 - BB_i^2\right) = \sum_{i=1}^{n} A_{i+1} B_i^2.
\end{aligned}$$

Vậy:

$$2d = \sum_{i=1}^{n} \left(A_i B_i^2 + A_{i+1} B_i^2\right).$$

Ta có $A_i B_i^2 + A_{i+1} B_i^2$ nhỏ nhất khi $A_i B_i = A_{i+1} B_i$ (vì rằng $A_i B_i + A_{i+1} B_i = A_i A_{i+1}$ không phụ thuộc $B_i$).

Vậy $d$ nhỏ nhất khi và chỉ khi $B$ là tâm mặt cầu ngoại tiếp của $A_1 A_2 \dots A_n$. Do $A_1 A_2 \dots A_n$ không đồng phẳng nên $B \equiv O$. — *N.Q.T.*
