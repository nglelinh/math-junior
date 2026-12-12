---
layout: thtt_article
title: "Các nghiệm nguyên thủy của phương trình Pythagore có những tính chất gì?"
slug: "05-cac-nghiem-nguyen-thuy-cua-phuong-trinh-pythagore"
section: "Bạn có biết?"
author: "Phan Thế Hải (GV CĐSP Bà Rịa – Vũng Tàu)"
issue: 523
month: 1
year: 2021
magazine_pages: "14–18"
pages: "14–18"
lang: vi
permalink: /thtt/523/05-cac-nghiem-nguyen-thuy-cua-phuong-trinh-pythagore/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Phương trình $x^2 + y^2 = z^2$ hiển nhiên có vô số nghiệm trong tập hợp các số thực $\mathbb{R}$. Tuy nhiên, nếu chúng ta chỉ tìm nghiệm nguyên của phương trình $x^2 + y^2 = z^2$ thì ta gọi nó là *phương trình Pythagore*. Phương trình Pythagore đã được nghiên cứu từ trước công nguyên dưới dạng bài toán cổ như sau: *"Hãy viết một bình phương dưới dạng tổng của hai bình phương"*. Khi phương trình Pythagore có nghiệm $(x_0, y_0, z_0)$ thì bộ ba số $(\pm x_0, \pm y_0, \pm z_0)$ cũng là các nghiệm của phương trình. Hơn nữa, nếu có một trong ba số $x, y$ hoặc $z$ bằng $0$ thì phương trình trở nên tầm thường. Do vậy, khi giải phương trình Pythagore, chúng ta chỉ cần tìm các nghiệm nguyên dương của nó. Một nghiệm nguyên dương $(x_0, y_0, z_0)$, trong đó $x_0, y_0$ và $z_0$ nguyên tố cùng nhau được gọi là một *nghiệm nguyên thủy* của phương trình. Hiển nhiên, khi $(x_0, y_0, z_0)$ là một nghiệm nguyên thủy thì bộ ba $(kx_0, ky_0, kz_0)$ với $k$ là một số nguyên dương tùy ý cũng là một nghiệm nguyên dương. Do vậy, để tìm các nghiệm nguyên dương của phương trình Pythagore, chúng ta chỉ cần tìm các nghiệm nguyên thủy của nó.

Trong bài viết này, chúng tôi quan tâm đến việc tìm các nghiệm nguyên thủy của phương trình và nêu lên một số tính chất của các nghiệm nguyên thủy này.

## I. Nghiệm nguyên thủy của phương trình Pythagore

Trước hết, chúng ta xem xét Bổ đề sau:

### 1.1. Bổ đề

*Giả sử $a, b$ và $c$ là $3$ số nguyên dương, trong đó $a$ và $b$ nguyên tố cùng nhau. Nếu ta có $ab = c^2$ thì tồn tại các số nguyên $x, y$ sao cho $a = x^2$ và $b = y^2$.*

**Chứng minh.**
- Nếu $a = 1$ hoặc $b = 1$ thì Bổ đề hiển nhiên đúng.
- Nếu $a > 1$ và $b > 1$ thì ta cũng có $c > 1$. Cho $m$ là một số nguyên dương, nếu $m$ phân tích được dưới dạng $m = p_1^{\gamma_1} \cdots p_n^{\gamma_n}$ trong đó $p_i$ với $i = 1, 2, \dots, n$ là các số nguyên tố khác nhau thì sự phân tích này được gọi là *sự phân tích tiêu chuẩn*. Giả sử $a = p_1^{\alpha_1} \cdots p_k^{\alpha_k}$ và $b = q_1^{\beta_1} \cdots q_t^{\beta_t}$ là các sự phân tích tiêu chuẩn của $a$ và $b$. Vì $a$ và $b$ nguyên tố cùng nhau nên các số nguyên tố $p_1, \dots, p_k, q_1, \dots, q_t$ là đôi một khác nhau. Do vậy, $c^2 = p_1^{\alpha_1} \cdots p_k^{\alpha_k} \cdot q_1^{\beta_1} \cdots q_t^{\beta_t}$ là sự phân tích tiêu chuẩn của $c^2$. Vì sự phân tích tiêu chuẩn là duy nhất nên các số $\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_t$ phải chia hết cho $2$. Điều này có nghĩa là luôn tồn tại các số nguyên $x, y$ sao cho $a = x^2$ và $b = y^2$.

Định lý dưới đây cho chúng ta cách tìm tất cả các nghiệm nguyên thủy của phương trình Pythagore.

### 1.2. Định lý

*Giả sử $m$ và $n$ là hai số nguyên dương, trong đó $m > n$, khác tính chẵn lẻ và nguyên tố cùng nhau. Khi đó, bộ ba số nguyên dương $(x, y, z)$ xác định bởi hệ thức*
$$\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases} \quad \text{hoặc} \quad \begin{cases} x = m^2 - n^2 \\ y = 2mn \\ z = m^2 + n^2 \end{cases}$$
*là tất cả các nghiệm nguyên thủy của phương trình Pythagore.*

**Chứng minh.** Vì vai trò của $x$ và $y$ là như nhau trong phương trình Pythagore nên ta chỉ cần chứng minh định lý với bộ $(x, y, z)$ thỏa mãn $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2. \end{cases}$

- Trước hết ta dễ thấy nghiệm $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ luôn thỏa mãn phương trình $x^2 + y^2 = z^2$. Bây giờ ta sẽ chứng minh nó là một nghiệm nguyên thủy. Thật vậy, giả sử $\begin{cases} m^2 - n^2 \;\vdots\; d \\ m^2 + n^2 \;\vdots\; d. \end{cases}$ Vì $m, n$ khác tính chẵn lẻ nên $m^2 - n^2$ và $m^2 + n^2$ đều là những số lẻ, do đó $d$ là số lẻ. Từ
$$\begin{cases} m^2 - n^2 \;\vdots\; d \\ m^2 + n^2 \;\vdots\; d \end{cases} \Rightarrow \begin{cases} 2m^2 \;\vdots\; d \\ 2n^2 \;\vdots\; d \end{cases} \Rightarrow \begin{cases} m^2 \;\vdots\; d \\ n^2 \;\vdots\; d. \end{cases}$$
Do $m, n$ nguyên tố cùng nhau nên $m^2, n^2$ cũng nguyên tố cùng nhau. Điều này chứng tỏ $d = 1$ hay $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ là một nghiệm nguyên thủy của phương trình $x^2 + y^2 = z^2$.

- Ngược lại, nếu $(x, y, z)$ là một nghiệm nguyên thủy của phương trình $x^2 + y^2 = z^2$ thì do $x, y$ và $z$ nguyên tố cùng nhau nên $x$ và $y$ không thể cùng là số chẵn. Nếu $x$ và $y$ đồng thời là số lẻ thì $x^2$ và $y^2$ đều chia cho $4$ dư $1$. Do vậy, $x^2 + y^2$ chia cho $4$ dư $2$ hay $z^2$ chia cho $4$ dư $2$. Vì một số chính phương thì không thể chia cho $4$ dư $2$ nên $x$ và $y$ sẽ khác tính chẵn lẻ. Giả sử $x$ chẵn, $y$ lẻ. Khi đó, $z$ sẽ lẻ. Từ giả thiết, ta có
$$x^2 = z^2 - y^2 = (z - y)(z + y) \quad \text{hay} \quad \left(\frac{x}{2}\right)^2 = \left(\frac{z - y}{2}\right)\left(\frac{z + y}{2}\right).$$
Vì $(z, y) = 1$ nên $\left(\dfrac{z - y}{2}; \dfrac{z + y}{2}\right) = 1$. Theo Bổ đề ở Mục 1.1, ta có $\dfrac{z - y}{2}$ và $\dfrac{z + y}{2}$ là các số chính phương. Giả sử $\dfrac{z - y}{2} = n^2$ và $\dfrac{z + y}{2} = m^2$ với $m$ và $n$ là các số nguyên dương. Khi đó, $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2. \end{cases}$ Hơn nữa, vì $(m^2, n^2) = \left(\dfrac{z - y}{2}; \dfrac{z + y}{2}\right) = 1$ nên $(m, n) = 1$ và $m, n$ có tính chẵn lẻ khác nhau do $y$ và $z$ lẻ.

### 1.3. Một số nghiệm nguyên thủy đầu tiên của phương trình Pythagore

- Với $n = 1$ thì ta lấy $m = 2k$ với $k \in \mathbb{N}^*$. Khi đó, ta được các nghiệm nguyên thủy là $(4k, 4k^2 - 1, 4k^2 + 1)$ hoặc $(4k^2 - 1, 4k, 4k^2 + 1)$ với $k \in \mathbb{N}^*$. Chẳng hạn, ta có các nghiệm $(3, 4, 5)$; $(4, 3, 5)$; $(8, 15, 17)$; $(15, 8, 17)$; ...
- Với $n = 2$ thì ta lấy $m = 2k + 1$ với $k \in \mathbb{N}^*$. Khi đó, ta được các nghiệm nguyên thủy là $\left(4(2k + 1), (2k + 1)^2 - 4, (2k + 1)^2 + 4\right)$ hoặc $\left((2k + 1)^2 - 4, 4(2k + 1), (2k + 1)^2 + 4\right)$ với $k \in \mathbb{N}^*$. Chẳng hạn, ta có các nghiệm $(5, 12, 13)$; $(12, 5, 13)$; $(20, 21, 29)$; $(21, 20, 29)$; ...
- Với $n = p$ trong đó $p$ là số nguyên tố lớn hơn $2$ thì ta phải chọn $m > p$, $m$ chẵn và $m$ không chia hết cho $p$. Do đó, $m$ sẽ có $p - 1$ dạng bao gồm:
$$\begin{cases} m = 2pt + 2 \\ m = 2pt + 4 \\ \dots \\ m = 2pt + (p - 1) \end{cases} \text{ trong đó } t \in \mathbb{N}^* \quad \text{và} \quad \begin{cases} m = 2pt + (p + 1) \\ \dots \\ m = 2pt + (2p - 2) \end{cases} \text{ trong đó } t \in \mathbb{N}.$$

Đặc biệt, khi $n = p = 3$ thì $m > 3$, $m$ chia hết cho $2$ nhưng không chia hết cho $3$. Do vậy, ta lấy $\left[\begin{array}{l} m = 6t + 2 \\ m = 6h + 4 \end{array}\right.$ trong đó $t \in \mathbb{N}^*$ còn $h \in \mathbb{N}$.
- Nếu $\begin{cases} n = 3 \\ m = 6t + 2 \end{cases}$ thì ta được các nghiệm nguyên thủy dạng $\left(6(6t + 2), (6t + 2)^2 - 9, (6t + 2)^2 + 9\right)$ hoặc $\left((6t + 2)^2 - 9, 6(6t + 2), (6t + 2)^2 + 9\right)$ với $t \in \mathbb{N}^*$. Chẳng hạn, ta có các nghiệm $(48, 55, 73)$; $(55, 48, 73)$; ...
- Nếu $\begin{cases} n = 3 \\ m = 6h + 4 \end{cases}$ thì ta được các nghiệm nguyên thủy dạng $\left(6(6h + 4), (6h + 4)^2 - 9, (6h + 4)^2 + 9\right)$ hoặc $\left((6h + 4)^2 - 9, 6(6h + 4), (6h + 4)^2 + 9\right)$ với $h \in \mathbb{N}$. Chẳng hạn, ta có các nghiệm $(24, 7, 25)$; $(7, 24, 25)$; ...

## II. Một số tính chất của nghiệm nguyên thủy của phương trình Pythagore

### 2.1. Tính chất 1

*Nếu $(x, y, z)$ là một nghiệm nguyên thủy của phương trình Pythagore thì:*
- a) *$\dfrac{(z - x)(z - y)}{2}$ là số chính phương.*
- b) *$xy \;\vdots\; (x + y + z)$.*
- c) *Nghiệm nguyên thủy duy nhất $(x, y, z)$ theo thứ tự lập thành một cấp số cộng là $(x, y, z) = (3, 4, 5)$.*
- d) *Không tồn tại nghiệm nguyên thủy $(x, y, z)$ nào sao cho $x, y$ và $z$ theo thứ tự lập thành một cấp số nhân.*

**Chứng minh.**

a) Ta có
$$\frac{(z - x)(z - y)}{2} = \frac{(m^2 + n^2 - 2mn)(m^2 + n^2 - m^2 + n^2)}{2} = n^2(m - n)^2 = (nm - n^2)^2.$$
Do vậy, $\dfrac{(z - x)(z - y)}{2}$ là số chính phương.

b) Ta có:
$$\begin{cases} xy = 2mn(m^2 - n^2) \\ x + y + z = 2mn + 2m^2 \end{cases} \Rightarrow \begin{cases} xy = 2m(m + n)n(m - n) \\ x + y + z = 2m(n + m) \end{cases} \Rightarrow xy = (x + y + z)n(m - n).$$
Vậy, $xy \;\vdots\; (x + y + z)$.

c) Để $x, y$ và $z$ theo thứ tự lập thành một cấp số cộng thì $y = \dfrac{x + z}{2}$.
- Nếu $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ thì từ $y = \dfrac{x + z}{2}$ ta có $m^2 - n^2 = \dfrac{(m + n)^2}{2} \Rightarrow m - n = \dfrac{m + n}{2} \Rightarrow m = 3n$. Vì $m$ và $n$ khác tính chẵn lẻ nên không tồn tại đẳng thức $m = 3n$.
- Nếu $\begin{cases} x = m^2 - n^2 \\ y = 2mn \\ z = m^2 + n^2 \end{cases}$ thì từ $y = \dfrac{x + z}{2}$ ta có $2mn = m^2 \Rightarrow m = 2n$. Vì $m$ và $n$ nguyên tố cùng nhau nên $n = 1$ và $m = 2$. Do vậy, bộ $(3, 4, 5)$ là nghiệm nguyên thủy duy nhất lập thành một cấp số cộng.

d) Để $x, y$ và $z$ theo thứ tự lập thành một cấp số nhân thì $y^2 = xz$.
- Nếu $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ thì từ $y^2 = xz$ ta có $(m^2 - n^2)^2 = 2mn(m^2 + n^2) \Rightarrow m^4 + n^4 = 2mn(m^2 + n^2) + 2m^2 n^2$. Vì $m$ và $n$ khác tính chẵn lẻ nên $m^4 + n^4$ là số lẻ. Mà $2mn(m^2 + n^2) + 2m^2 n^2$ luôn là số chẵn nên không tồn tại $x, y$ và $z$ theo thứ tự lập thành một cấp số nhân trong trường hợp này.
- Nếu $\begin{cases} x = m^2 - n^2 \\ y = 2mn \\ z = m^2 + n^2 \end{cases}$ thì từ $y^2 = xz$ ta có $4m^2 n^2 = m^4 - n^4$. Vì $m$ và $n$ khác tính chẵn lẻ nên $m^4 - n^4$ là số lẻ. Do $4m^2 n^2$ là số chẵn nên cũng không tồn tại $x, y$ và $z$ theo thứ tự lập thành một cấp số nhân trong trường hợp này.

### 2.2. Tính chất 2

*Nếu $(x, y, z)$ là một nghiệm nguyên thủy của phương trình Pythagore thì:*
- a) *Có đúng một trong hai số $x$ hoặc $y$ chia hết cho $3$.*
- b) *Có đúng một trong hai số $x$ hoặc $y$ chia hết cho $4$.*
- c) *Có đúng một trong ba số $x$ hoặc $y$ hoặc $z$ chia hết cho $5$.*

**Chứng minh.**

a) Không mất tính tổng quát, ta giả sử $\begin{cases} x = 2mn \\ y = m^2 - n^2 \end{cases}$ trong đó, $m$ và $n$ là hai số nguyên dương, $m > n$, khác tính chẵn lẻ và nguyên tố cùng nhau.
- Nếu $\begin{cases} m \;\vdots\; 3 \\ n \not\vdots\; 3 \end{cases}$ hoặc $\begin{cases} n \;\vdots\; 3 \\ m \not\vdots\; 3 \end{cases}$ thì $\begin{cases} x \;\vdots\; 3 \\ y \not\vdots\; 3. \end{cases}$
- Ngược lại, nếu cả hai số $m$ và $n$ đều không chia hết cho $3$ thì $m^2$ và $n^2$ đều chia cho $3$ dư $1$. Do đó, $\begin{cases} y = m^2 - n^2 \;\vdots\; 3 \\ x \not\vdots\; 3. \end{cases}$

b) Vì trong các nghiệm nguyên thủy của phương trình thì $m$ và $n$ là hai số nguyên dương, khác tính chẵn lẻ nên ta luôn có $2mn \;\vdots\; 4$.
- Nếu $\begin{cases} x = 2mn \\ y = m^2 - n^2 \end{cases}$ thì $\begin{cases} x = 2mn \;\vdots\; 4 \\ y \not\vdots\; 4. \end{cases}$
- Nếu $\begin{cases} y = 2mn \\ x = m^2 - n^2 \end{cases}$ thì $\begin{cases} y = 2mn \;\vdots\; 4 \\ x \not\vdots\; 4. \end{cases}$

c) Không mất tính tổng quát, ta giả sử $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2, \end{cases}$ trong đó $m$ và $n$ là hai số nguyên dương, $m > n$, khác tính chẵn lẻ và nguyên tố cùng nhau.
- Nếu $\begin{cases} m \;\vdots\; 5 \\ n \not\vdots\; 5 \end{cases}$ hoặc $\begin{cases} n \;\vdots\; 5 \\ m \not\vdots\; 5 \end{cases}$ thì $\begin{cases} x \;\vdots\; 5 \\ y \not\vdots\; 5. \end{cases}$ Hiển nhiên $z$ cũng không chia hết cho $5$.
- Ngược lại, nếu cả hai số $m$ và $n$ đều không chia hết cho $5$ thì $m^2$ và $n^2$ chỉ có $2$ dạng là $5k + 1$ hoặc $5k + 4$ với $k \in \mathbb{Z}$. Nếu $m^2$ và $n^2$ chia cho $5$ cùng số dư thì chỉ có $y = m^2 - n^2 \;\vdots\; 5$. Nếu $m^2$ và $n^2$ chia cho $5$ khác số dư thì chỉ có $z = m^2 + n^2 \;\vdots\; 5$.

*Nhận xét:*
1) Do $3$ và $4$ nguyên tố cùng nhau nên từ kết quả của a) và b) trong tính chất này, ta luôn có $xy \;\vdots\; 12$.
2) Do $3, 4$ và $5$ nguyên tố cùng nhau từng đôi một nên từ kết quả của a), b) và c) trong tính chất này, ta luôn có $xyz \;\vdots\; 60$.

### 2.3. Tính chất 3

*Nếu $(x, y, z)$ là một nghiệm nguyên thủy của phương trình Pythagore thì:*
- a) *Trong $4$ số $x, y, x + y$ và $x - y$, luôn có đúng một số chia hết cho $7$.*
- b) *Trong $4$ số $z + x, z - x, z + y$ và $z - y$, luôn có đúng một số chia hết cho $8$.*
- c) *Trong $4$ số $z + x, z - x, z + y$ và $z - y$, luôn có đúng một số chia hết cho $9$.*

**Chứng minh.**

a) Trước hết ta có: Một số chính phương khi chia cho $7$ thì số dư chỉ có thể là $0, 1, 2$ và $4$. Do $x$ và $y$ nguyên tố cùng nhau nên:
- Nếu $x \;\vdots\; 7$ thì $y \not\vdots\; 7$, do đó $x + y$ và $x - y$ không chia hết cho $7$.
- Nếu $y \;\vdots\; 7$ thì $x \not\vdots\; 7$, do đó $x + y$ và $x - y$ không chia hết cho $7$.
- Nếu $x \not\vdots\; 7$ và $y \not\vdots\; 7$ thì $x^2$ và $y^2$ không chia hết cho $7$. Giả sử số dư của $x^2$ và $y^2$ khi chia cho $7$ không bằng nhau. Khi đó, số dư của $x^2 + y^2$ khi chia cho $7$ chỉ có thể là $3, 5$ hoặc $6$. Vì $x^2 + y^2 = z^2$ nên số dư của $z^2$ khi chia cho $7$ chỉ có thể là $3, 5$ hoặc $6$. Điều này là vô lý do $z^2$ là số chính phương. Vậy số dư của $x^2$ và $y^2$ khi chia cho $7$ là bằng nhau hay $x^2 - y^2 \;\vdots\; 7$. Vì $x$ và $y$ nguyên tố cùng nhau và khác tính chẵn lẻ nên $x + y$ và $x - y$ cũng nguyên tố cùng nhau. Do vậy, từ $x^2 - y^2 \;\vdots\; 7$ suy ra $\begin{cases} x + y \;\vdots\; 7 \\ x - y \not\vdots\; 7 \end{cases}$ hoặc $\begin{cases} x + y \not\vdots\; 7 \\ x - y \;\vdots\; 7. \end{cases}$

Tóm lại, trong $4$ số $x, y, x + y$ và $x - y$ thì luôn có đúng một số chia hết cho $7$.

b) Không mất tính tổng quát, ta giả sử $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ trong đó, $m > n$ là hai số nguyên dương, khác tính chẵn lẻ và nguyên tố cùng nhau.

Khi đó, ta có: $\begin{cases} z \pm x = (m \pm n)^2 \\ z + y = 2m^2 \\ z - y = 2n^2. \end{cases}$

Do $m$ và $n$ khác tính chẵn lẻ nên $z \pm x = (m \pm n)^2 \not\vdots\; 8$ vì $(m \pm n)^2$ lẻ.
- Nếu $\begin{cases} m = 2k \\ n = 2t + 1 \end{cases}$ thì $\begin{cases} z + y = 2m^2 = 8k^2 \;\vdots\; 8 \\ z - y = 2n^2 = 8(t^2 + t) + 2 \not\vdots\; 8. \end{cases}$
- Nếu $\begin{cases} m = 2k + 1 \\ n = 2t \end{cases}$ thì $\begin{cases} z + y = 2m^2 = 8(k^2 + k) + 2 \not\vdots\; 8 \\ z - y = 2n^2 = 8t^2 \;\vdots\; 8. \end{cases}$

Như vậy, trong trường hợp này, ta chỉ có $z + y$ hoặc $z - y$ chia hết cho $8$. Tóm lại, trong $4$ số $z + x, z - x, z + y$ và $z - y$, luôn có đúng một số chia hết cho $8$.

c) Theo tính chất 2 thì trong $2$ số $x$ và $y$ có đúng $1$ số chia hết cho $3$. Không mất tính tổng quát, ta giả sử $\begin{cases} x \;\vdots\; 3 \\ y \not\vdots\; 3, \end{cases}$ khi đó $z \not\vdots\; 3$. Do vậy, $z \pm x \not\vdots\; 3$ và hiển nhiên $z \pm x \not\vdots\; 9$.

- Nếu $\begin{cases} x = 2mn \\ y = m^2 - n^2 \\ z = m^2 + n^2 \end{cases}$ trong đó, $m > n$ là hai số nguyên dương, khác tính chẵn lẻ và nguyên tố cùng nhau thì do $x \;\vdots\; 3 \Rightarrow 2mn \;\vdots\; 3 \Rightarrow \begin{cases} m \;\vdots\; 3 \\ n \not\vdots\; 3 \end{cases}$ hoặc $\begin{cases} m \not\vdots\; 3 \\ n \;\vdots\; 3. \end{cases}$
  - Nếu $\begin{cases} m \;\vdots\; 3 \\ n \not\vdots\; 3 \end{cases}$ thì $\begin{cases} z + y = 2m^2 \;\vdots\; 9 \\ z - y = 2n^2 \not\vdots\; 9, \end{cases}$ còn nếu $\begin{cases} m \not\vdots\; 3 \\ n \;\vdots\; 3 \end{cases}$ thì $\begin{cases} z + y = 2m^2 \not\vdots\; 9 \\ z - y = 2n^2 \;\vdots\; 9. \end{cases}$

- Nếu $\begin{cases} x = m^2 - n^2 \\ y = 2mn \\ z = m^2 + n^2 \end{cases}$ trong đó, $m > n$ là hai số nguyên dương, khác tính chẵn lẻ và nguyên tố cùng nhau thì do $x \;\vdots\; 3 \Rightarrow m^2 - n^2 \;\vdots\; 3$ nên $(m - n)(m + n) \;\vdots\; 3$.
  - Nếu $\begin{cases} m + n \;\vdots\; 3 \\ m - n \;\vdots\; 3 \end{cases}$ thì $\begin{cases} m \;\vdots\; 3 \\ n \;\vdots\; 3. \end{cases}$ Khi đó, $y = 2mn \;\vdots\; 3$ (mâu thuẫn với giả thiết $y \not\vdots\; 3$). Do vậy, từ $(m - n)(m + n) \;\vdots\; 3$ ta có $\begin{cases} m + n \;\vdots\; 3 \\ m - n \not\vdots\; 3 \end{cases}$ hoặc $\begin{cases} m + n \not\vdots\; 3 \\ m - n \;\vdots\; 3. \end{cases}$
  - Nếu $\begin{cases} m + n \;\vdots\; 3 \\ m - n \not\vdots\; 3 \end{cases}$ thì $\begin{cases} z + y = (m + n)^2 \;\vdots\; 9 \\ z - y = (m - n)^2 \not\vdots\; 9, \end{cases}$ còn nếu $\begin{cases} m + n \not\vdots\; 3 \\ m - n \;\vdots\; 3 \end{cases}$ thì $\begin{cases} z + y = (m + n)^2 \not\vdots\; 9 \\ z - y = (m - n)^2 \;\vdots\; 9. \end{cases}$

Tóm lại, trong $4$ số $z + x, z - x, z + y$ và $z - y$, luôn có đúng một số chia hết cho $9$.

*Nhận xét:*
1) Từ kết quả của a) trong tính chất này, ta luôn có $xy(x^2 - y^2) \;\vdots\; 7$.
2) Do $8$ và $9$ nguyên tố cùng nhau nên từ kết quả của b) và c) trong tính chất này, ta luôn có $(z^2 - x^2)(z^2 - y^2) \;\vdots\; 72$.

**Kết luận.** Bài viết trên đây chỉ mới đưa ra được một số tính chất cơ bản ban đầu về nghiệm nguyên thủy của phương trình Pythagore. Chúng tôi tin tưởng rằng, với niềm say mê toán học đến cháy bỏng và sự khát khao tìm đến cái đẹp trong mọi bài toán, chắc chắn các độc giả sẽ tìm thêm được nhiều tính chất hay hơn nữa, tổng quát hơn nữa về nghiệm nguyên thủy của phương trình Pythagore trong các bài viết sau.
