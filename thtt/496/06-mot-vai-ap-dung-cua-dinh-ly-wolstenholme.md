---
layout: thtt_article
title: "Một vài áp dụng của định lý Wolstenholme"
slug: "06-mot-vai-ap-dung-cua-dinh-ly-wolstenholme"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 496
month: 10
year: 2018
magazine_pages: "20–23, 45"
lang: vi
permalink: /thtt/496/06-mot-vai-ap-dung-cua-dinh-ly-wolstenholme/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Định lý Wolstenholme là một trong những định lý rất hay của số học. Định lý này ít khi sử dụng trong các kỳ thi Olympic nhưng khi xuất hiện thì thường là các bài toán hay và khó. Trong quá trình giảng dạy đội tuyển chúng tôi nhận thấy học sinh rất lúng túng khi gặp phải các bài toán có liên quan đến định lý này. Do đó, qua bài viết này chúng tôi muốn giới thiệu một số thí dụ tiêu biểu vận dụng định lý trong các bài toán Olympic tới các thầy cô và các em học sinh. Hy vọng bài viết sẽ mang đến nhiều điều bổ ích cho bạn đọc.

## I. Một số kiến thức bổ sung

### 1. Đồng dư hữu tỷ

**a. Định nghĩa**

- Cho $k, m \in \mathbb{Z}$ và phân số tối giản $\dfrac{a}{b}$ (với $(b, m) = 1$). Khi đó

$$\frac{a}{b} \equiv k \pmod{m} \Leftrightarrow a \equiv bk \pmod{m}.$$

Như vậy $\dfrac{a}{b} \equiv 0 \pmod{m} \Leftrightarrow a \equiv 0 \pmod{m}$.

- $\dfrac{a}{b} \equiv \dfrac{c}{d} \pmod{m} \Leftrightarrow ad \equiv bc \pmod{m}$.

**b. Tính chất**

- **Tính chất 1.** Với mọi số nguyên $i \in [1; p - 1]$ thì tồn tại duy nhất số nguyên $j \in [1; p - 1]$ sao cho $ij \equiv 1 \pmod{p}$ và $j$ gọi là nghịch đảo của $i$ theo modulo $p$.
- **Tính chất 2.** Giả sử ta có $a_i b_i \equiv 1 \pmod{p}$ ($a_i, b_i \in \mathbb{Z}$), $i = 1, 2, \dots, n$ và

$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} = \frac{m}{q} \qquad (m, q \in \mathbb{Z},\; (m, q) = 1).$$

Thế thì $m \equiv q(b_1 + b_2 + \dots + b_n) \pmod{p}$.

*Chứng minh.* Thật vậy, do $a_i b_i \equiv 1 \pmod{p}$ nên ta giả sử $a_i b_i = c_i p + 1$ ($c_i \in \mathbb{Z}$), $i = 1, 2, \dots, n$. Ta có $a_i = \dfrac{c_i p + 1}{b_i}$, suy ra

$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} = \frac{b_1}{c_1 p + 1} + \frac{b_2}{c_2 p + 1} + \dots + \frac{b_n}{c_n p + 1} = \frac{b_1(c_2 p + 1)\cdots(c_n p + 1) + \dots + b_n(c_1 p + 1)\cdots(c_{n-1} p + 1)}{\prod_{i=1}^{n}(c_i p + 1)}.$$

Do $c_i p + 1 \equiv 1 \pmod{p},\; \forall i = 1, 2, \dots, n$ nên

$$\frac{m}{q} = \frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} \equiv \frac{b_1 + b_2 + \dots + b_n}{\prod_{i=1}^{n}(c_i p + 1)} \pmod{p}.$$

Như vậy $m \equiv q(b_1 + b_2 + \dots + b_n) \pmod{p}$.

### 2. Định lý Lagrange

*Nếu $f(x) = (x + 1)(x + 2)\cdots(x + p - 1) = x^{p-1} + a_1 x^{p-2} + \dots + a_{p-2} x + (p - 1)!$ thì các hệ số $a_1, a_2, \dots, a_{p-2}$ chia hết cho $p$, ở đây $p$ là số nguyên tố lẻ.*

*Chứng minh.* Trước hết ta nhắc lại tính chất quen thuộc sau: Nếu $p$ là một số nguyên tố và $0 < i < p$ thì $C_p^i$ chia hết cho $p$. Thật vậy, ta có $C_p^i = \dfrac{p}{i} C_{p-1}^{i-1}$. Nhưng $(p, i) = 1,\; \forall i,\; 0 < i < p$ và $C_p^i$ là một số nguyên nên suy ra $C_p^i$ chia hết cho $p$.

Ta có $f(x + 1) = (x + 2)\cdots(x + p)$, suy ra

$$(x + p)f(x) = (x + 1)f(x + 1) \Rightarrow pf(x) = (x + 1)f(x + 1) - xf(x).$$

Do đó

$$\begin{aligned}
px^{p-1} + pa_1 x^{p-2} + \dots + pa_{p-2} x + p! &= (x + 1)^p + a_1(x + 1)^{p-1} + \dots + a_{p-2}(x + 1)^2 \\
&\quad + (x + 1)(p - 1)! - \left[x^p + a_1 x^{p-1} + \dots + x(p - 1)!\right] \\
&= (x + 1)^p - x^p + a_1\left[(x + 1)^{p-1} - x^{p-1}\right] + \dots \\
&\quad + a_{p-2}\left[(x + 1)^2 - x^2\right] + (x + 1 - x)(p - 1)!.
\end{aligned}$$

Đồng nhất các hệ số của $x^{p-2}, x^{p-3}, \dots, x$, ta được

$$\begin{aligned}
pa_1 &= C_p^2 + C_{p-1}^1 a_1, \\
pa_2 &= C_p^3 + C_{p-1}^2 a_1 + C_{p-2}^1 a_2, \\
&\;\;\vdots \\
pa_{p-2} &= C_p^{p-1} + C_{p-1}^{p-2} a_1 + \dots + C_2^1 a_{p-2}.
\end{aligned}$$

Áp dụng tính chất đã nêu trên, từ đẳng thức thứ nhất có $p \mid a_1$. Tương tự $p \mid a_2, \dots, p \mid a_{p-2}$.

## II. Định lý Wolstenholme

### 1. Nội dung định lý

*Với mọi số nguyên tố $p > 3$ và các số nguyên $m, n$ nguyên tố cùng nhau sao cho*

$$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{p - 1} = \frac{m}{n}, \qquad \text{khi đó } m \;\vdots\; p^2.$$

### 2. Các cách chứng minh

**Cách 1 (dựa vào định lý Lagrange).**

Ta có $pa_{p-2} = C_p^{p-1} + C_{p-1}^{p-2} a_1 + \dots + C_2^1 a_{p-2}$. Thì $a_{p-2}$ là tổng của tích các số $1, 2, \dots, p - 1$ lấy $p - 2$ lần:

$$a_{p-2} = 1 \cdot 2 \cdots (p - 2) + 2 \cdot 3 \cdots (p - 1) + \dots$$

Ta có

$$1 + \frac{1}{2} + \dots + \frac{1}{p - 1} = \frac{2 \cdots (p - 1) + 1 \cdot 3 \cdots (p - 1) + \dots + 1 \cdot 2 \cdots (p - 2)}{1 \cdot 2 \cdots (p - 1)}.$$

Cho $x = -p$ vào đồng nhất thức trong định lý Lagrange ta được

$$(-1)^{p-1}(p - 1)! = p^{p-1} - a_1 p^{p-2} + \dots + a_{p-3} p^2 - a_{p-2} p + (p - 1)!.$$

Suy ra $a_{p-2} = p^{p-2} - a_1 p^{p-3} + \dots + a_{p-3} p$. Rõ ràng $p^2 \mid p^{p-j},\; \forall 1 < j < p - 1,\; p > 3$ và do $p \mid a_{p-i},\; \forall 1 < i < p - 1$, suy ra $p^2 \mid a_{p-2},\; \forall p > 3$. Định lý được chứng minh xong.

**Cách 2 (dựa vào đồng dư hữu tỷ).**

Trước tiên ta xét bổ đề sau:

*Bổ đề.* Với mọi số nguyên tố $p > 3$ và các số nguyên $m, n$ nguyên tố cùng nhau sao cho

$$1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{(p - 1)^2} = \frac{m}{n}.$$

Khi đó $m \;\vdots\; p$.

*Chứng minh bổ đề.* Theo tính chất 1, với mọi $i \in [1; p - 1]$ thì tồn tại duy nhất $j \in [1; p - 1]$ sao cho $i^2 j^2 \equiv 1 \pmod{p}$. Kết hợp với tính chất 2 ta thấy, nếu $1 + \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dots + \dfrac{1}{(p - 1)^2} = \dfrac{m}{n}$ ($m, n \in \mathbb{Z},\; (m, n) = 1$) thì $m \equiv n \sum_{i=1}^{p-1} i^2 \pmod{p}$. Mặt khác, ta có

$$\sum_{i=1}^{p-1} i^2 = \frac{p(p - 1)(2p - 1)}{6} \equiv 0 \pmod{p}$$

(do với $p > 3$ thì $(p, 6) = 1$). Vậy ta có $m \;\vdots\; p$.

*Trở lại chứng minh định lý:* Ta có

$$2\left(1 + \frac{1}{2} + \dots + \frac{1}{p - 1}\right) = \left(1 + \frac{1}{p - 1}\right) + \left(\frac{1}{2} + \frac{1}{p - 2}\right) + \dots + \left(\frac{1}{p - 1} + 1\right) = \sum_{i=1}^{p-1}\left(\frac{1}{i} + \frac{1}{p - i}\right) = \sum_{i=1}^{p-1} \frac{p}{i(p - i)}.$$

Do $(p, 2) = 1$ nên $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{p - 1} \equiv 0 \pmod{p^2}$ tương đương với $\sum_{i=1}^{p-1} \dfrac{1}{i(p - i)} \equiv 0 \pmod{p}$.

Lại có $p - i \equiv -i \pmod{p}$ nên

$$\sum_{i=1}^{p-1} \frac{1}{i(p - i)} \equiv 0 \pmod{p} \Leftrightarrow \sum_{i=1}^{p-1} \frac{1}{-i^2} \equiv 0 \pmod{p} \Leftrightarrow \sum_{i=1}^{p-1} \frac{1}{i^2} \equiv 0 \pmod{p}$$

và đây chính là bổ đề.

### Hệ quả

*Với mọi số nguyên tố $p > 3$ thì $\dbinom{2p - 1}{p - 1} \equiv 1 \pmod{p^3}$.*

*Chứng minh.* Ta có $\dbinom{2p - 1}{p - 1} = \dfrac{(2p - 1)!}{(p - 1)!p!} = \dfrac{(p + 1)(p + 2)\cdots(2p - 1)}{(p - 1)!}$. Do đó

$$\binom{2p - 1}{p - 1} \equiv 1 \pmod{p^3} \Leftrightarrow \frac{(p + 1)(p + 2)\cdots(2p - 1) - (p - 1)!}{(p - 1)!} \;\vdots\; p^3.$$

Do $((p - 1)!, p) = 1$ nên ta sẽ chứng minh $p^3 \mid (p + 1)(p + 2)\cdots(2p - 1) - (p - 1)!$. Ta có

$$(p + 1)(p + 2)\cdots(2p - 1) - (p - 1)! = p^3 A + p^2(p - 1)!\sum_{1 \le i < j \le p-1}\frac{1}{ij} + p(p - 1)!\left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{p - 1}\right).$$

Như vậy ta cần chứng minh $p^2 \mid (p - 1)!\left(\dfrac{1}{1} + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1}\right)$ (đây chính là định lý Wolstenholme) và $p \mid (p - 1)!\sum_{1 \le i < j \le p-1}\dfrac{1}{ij}$.

Theo tính chất 1 và 2, nếu $\sum_{1 \le i < j \le p-1} \dfrac{1}{ij} = \dfrac{m}{n}$ ($(m, n) = 1$) thì $m \equiv n \sum_{1 \le i < j \le p-1} ij \pmod{p}$. Lại có

$$\sum_{1 \le i < j \le p-1} ij = \frac{1}{2}\left[\left(\frac{(p - 1)p}{2}\right)^2 - \frac{(p - 1)p(2p - 1)}{6}\right] \equiv 0 \pmod{p}.$$

*Nhận xét.* Kết quả trên còn có thể được phát biểu một cách tương đương thành $\dbinom{2p}{p} \equiv 2 \pmod{p^3}$.

## III. Một số thí dụ

### Thí dụ 1 (Putnam 1996)

Cho $p$ là một số nguyên tố lớn hơn $3$ và $k = \left[\dfrac{2p}{3}\right]$. Chứng minh rằng

$$\binom{p}{1} + \binom{p}{2} + \dots + \binom{p}{k} \equiv 0 \pmod{p^2}.$$

**Lời giải.** Nhắc lại rằng $\dbinom{p}{i} = \dfrac{p(p - 1)\cdots(p - i + 1)}{1 \cdot 2 \cdots i} \equiv 0 \pmod{p},\; \forall 1 \le i \le p - 1$.

Lấy modulo $p$, mỗi số hạng sau khi chia cho $p$ là đồng dư với $\dfrac{(-1)\cdots(-(i - 1))}{1 \cdot 2 \cdots i} = (-1)^{i-1}\dfrac{1}{i}$. Vì vậy, để chứng minh đồng dư, ta cần chỉ ra

$$1 - \frac{1}{2} + \frac{1}{3} - \dots + (-1)^{k-1}\frac{1}{k} \equiv 0 \pmod{p}.$$

Để ý rằng $-\dfrac{1}{2i} \equiv \dfrac{1}{2i} + \dfrac{1}{p - i} \pmod{p}$ (hay nhóm các phân số để quy về tổng $1 + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1} \equiv 0 \pmod{p}$), điều này cho phép ta đưa về định lý Wolstenholme.

### Thí dụ 2

Cho $p \ge 5$ là một số nguyên tố. Chứng minh rằng nếu $1 + \dfrac{1}{2} + \dots + \dfrac{1}{p} = \dfrac{a}{b}$, $(a, b) = 1$, thì $p^4 \mid ap - b$.

**Lời giải.** Theo định lý Wolstenholme ta có $p^2 \mid (p - 1)!\left(1 + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1}\right)$.

Vậy $1 + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1} = p^2 \cdot \dfrac{x}{y}$ ($x, y \in \mathbb{Z},\; (y, p) = 1$). Ta có:

$$\frac{a}{b} - \frac{1}{p} = p^2 \cdot \frac{x}{y} \Rightarrow ap - b = p^3 \cdot \frac{bx}{y}.$$

Do $\dfrac{a}{b} = \dfrac{2 \cdot 3 \cdots p + 1 \cdot 3 \cdot 4 \cdots p + \dots + 1 \cdot 2 \cdot 3 \cdots (p - 1)}{p!}$ và tử số của vế phải có dạng $mp + (p - 1)!$ nên nó không chia hết cho $p$. Vậy $p \mid b$ và $p^4 \mid p^3 \cdot \dfrac{bx}{y} \Rightarrow p^4 \mid ap - b$.

### Thí dụ 3

Cho $p$ là số nguyên tố lẻ ($p > 3$). Chứng minh rằng

$$1 - \frac{1}{2^2} + \frac{1}{3^2} - \dots + (-1)^{p-2}\frac{1}{(p - 1)^2} \equiv 0 \pmod{p}.$$

**Lời giải.** Ta có

$$\sum_{k=1}^{p-1} (-1)^{k-1}\frac{1}{k^2} = -\sum_{k=1}^{(p-1)/2} \left((-1)^k \frac{1}{k^2} + (-1)^{p-k} \frac{1}{(p - k)^2}\right) \equiv -\sum_{k=1}^{(p-1)/2} \left((-1)^k + (-1)^{p-k}\right)\frac{1}{k^2} = 0 \pmod{p}$$

(và kết hợp bổ đề trên suy ra điều phải chứng minh).

### Thí dụ 4 (J28, Mathematical Reflections)

Cho $p$ là số nguyên tố sao cho $p \equiv 1 \pmod{3}$ và đặt $q = \left[\dfrac{2p}{3}\right]$. Nếu $\dfrac{1}{1 \cdot 2} + \dfrac{1}{3 \cdot 4} + \dots + \dfrac{1}{(q - 1)q} = \dfrac{m}{n}$ với $m, n \in \mathbb{Z}$, thì $p \mid m$.

**Lời giải.** Đặt $p = 3k + 1$ và $q = \left[\dfrac{2p}{3}\right] = 2k$. Khi xét phương trình modulo $p$ ta phải chứng minh nó đồng dư với $0 \pmod{p}$. Ta có

$$S = \frac{1}{1 \cdot 2} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{(q - 1)q} = \frac{1}{1} - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{q - 1} - \frac{1}{q}.$$

Bây giờ ta nhóm các phân số lại và thay $q = 2k$, được $S = \sum_{i=1}^{q}\dfrac{1}{i} - 2\sum_{i=1}^{q/2}\dfrac{1}{2i} = \sum_{i=1}^{2k}\dfrac{1}{i} - \sum_{i=1}^{k}\dfrac{1}{i}$. Từ định lý Wolstenholme, ta có $\dfrac{1}{1} + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1} \equiv 0 \pmod{p^2}$. Bởi vì $-i \equiv p - i \pmod{p}$ nên suy ra

$$S = \sum_{i=1}^{p-1}\frac{1}{i} - \sum_{i=2k+1}^{p-1}\frac{1}{i} + \sum_{i=1}^{k}\frac{1}{p - i} \equiv 0 - \sum_{i=2k+1}^{3k}\frac{1}{i} + \sum_{i=1}^{k}\frac{1}{3k + 1 - i} \equiv 0 \pmod{p}.$$

### Thí dụ 5 (O.264, Mathematical Reflections)

Cho $p > 3$ là một số nguyên tố. Chứng minh rằng $2^{p-1} \equiv 1 \pmod{p^2}$ nếu và chỉ nếu tử số của tổng $\sum_{k=2}^{(p-1)/2} \dfrac{1}{k}\left(1 + \dfrac{1}{2} + \dots + \dfrac{1}{k - 1}\right)$ là một bội của $p$.

**Lời giải.** Đặt $q = \dfrac{2^{p-1} - 1}{p}$ và $H_{k-1}(d) = 1 + \dfrac{1}{2^d} + \dots + \dfrac{1}{(k - 1)^d}$. Ta cần chỉ ra rằng

$$\sum_{k=2}^{(p-1)/2} \frac{H_{k-1}(1)}{k} = \frac{1}{2}\left(\left(H_{(p-1)/2}(1)\right)^2 - H_{(p-1)/2}(2)\right) \equiv 2q^2 \pmod{p}.$$

Từ đó, theo định lý Wolstenholme $H_{p-1}(1) \equiv H_{p-1}(2) \equiv 0 \pmod{p}$ với số nguyên tố $p > 3$, suy ra

$$2q = \frac{2^p - 2}{p} = \frac{1}{p}\sum_{k=1}^{p-1}\binom{p}{k} \equiv \sum_{k=1}^{p-1}\frac{(-1)^{k-1}}{k} = \sum_{k=1}^{p-1}\frac{1}{k} - 2\sum_{k=1}^{(p-1)/2}\frac{1}{2k} = H_{p-1}(1) - H_{(p-1)/2}(1) \equiv -H_{(p-1)/2}(1) \pmod{p}$$

và

$$H_{(p-1)/2}(2) = \frac{1}{2}\sum_{k=1}^{(p-1)/2}\frac{1}{k^2} + \frac{1}{2}\sum_{k=\frac{p+1}{2}}^{p-1}\frac{1}{(p - k)^2} \equiv \frac{1}{2}H_{p-1}(2) \equiv 0 \pmod{p}.$$

Vì vậy

$$\frac{1}{2}\left(\left(H_{(p-1)/2}(1)\right)^2 - H_{(p-1)/2}(2)\right) \equiv \frac{1}{2}\left((-2q)^2 + 0\right) \equiv 2q^2 \pmod{p}.$$

### Thí dụ 6 (O.354, Mathematical Reflections)

Tìm tất cả các số nguyên tố $p$ sao cho biểu thức

$$\frac{p^2}{1 + \frac{1}{2} + \dots + \frac{1}{p - 1}}$$

là một số nguyên.

**Lời giải.** Dễ kiểm tra rằng biểu thức là một số nguyên với $p = 2, 3, 5, 7$. Ta chỉ ra rằng chỉ có những số nguyên tố như vậy thỏa mãn bài toán.

Xét số nguyên tố $p \ge 11$. Đặt $H_{p-1} = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{p - 1} = \dfrac{a}{b},\; (a, b) = 1$. Theo định lý Wolstenholme có $p^2 \mid a$. Vì vậy $\dfrac{p^2}{H_{p-1}}$ là một số nguyên khi $a = p^2$.

- Nếu $p = 11$ thì $2^3 \cdot 3^2 \cdot 7$ chia hết $b$. Vậy $1 < H_{10} \le \dfrac{11^2}{8 \cdot 9 \cdot 7} < 1$, mâu thuẫn.
- Nếu $13 \le p \le 53$ thì có hai số nguyên tố $q_1, q_2$ sao cho $\dfrac{p + 1}{2} \le q_1 < q_2 < p - 1$. Do $2^3 q_1 q_2 \mid b$, ta có $1 < H_{p-1} \le \dfrac{p^2}{8 q_1 q_2} < \dfrac{p^2}{2(p + 1)^2} < 1$, mâu thuẫn.
- Cuối cùng, nếu $p \ge 59$ thì tồn tại $m \ge 5$ sao cho $2^m \le p - 1 < 2^{m+1}$. Theo định lý Chebyshev (bổ đề Bertrand), tồn tại số nguyên tố $q$ sao cho $\dfrac{p + 1}{2} \le q < p - 1$. Do $2^m q \mid b$, ta có

$$4{,}07 < \log_2 59 < H_{p-1} \le \frac{p^2}{2^m q} < \frac{(2^{m+1} + 1)p}{2^{m-1}(p + 1)} < 4 + \frac{1}{16} < 4{,}07.$$

Điều mâu thuẫn này hoàn tất chứng minh.

*Nhận xét.* Đây là bài toán khó, có sự kết hợp nhiều kết quả quan trọng. Về bổ đề Bertrand bạn đọc có thể xem ở số 432 tháng 6 năm 2013 của Tạp chí Toán học và Tuổi trẻ.

## Bài tập tự luyện

1. Cho $p \ge 3$ là số nguyên tố. Chứng minh $\sum_{j=0}^{p} \dbinom{p}{j}\dbinom{p + j}{j} \equiv 2^p + 1 \pmod{p^2}$.
2. Giả sử $p$ là số nguyên tố lớn hơn $3$; $q = \left[\dfrac{2p}{3}\right]$; $m, n \in \mathbb{Z}^+$ thỏa mãn $\dfrac{m}{n} = 1 - \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{4} + \dots + (-1)^{q-1}\dfrac{1}{q}$. Chứng minh rằng $p \mid m$.
3. Cho $p$ là số nguyên tố, $n$ là số nguyên dương sao cho $n \ge p$. Chứng minh rằng $\dbinom{n + p}{p}^2 - \dbinom{n + 2p}{2p} - \dbinom{n + p}{2p}$ chia hết cho $p^3$.
4. *(O.292, Mathematical Reflections).* Với mỗi số nguyên dương $k$, đặt $T_k = \sum_{j=1}^{k} \dfrac{1}{j 2^j}$. Tìm tất cả các số nguyên tố $p$ sao cho $\sum_{k=1}^{p-2} \dfrac{T_k}{k + 1} \equiv 0 \pmod{p}$.
5. *(O.54, Mathematical Reflections).* Cho $p = 2q + 1$ là một số nguyên tố lớn hơn $3$. Chứng minh rằng $p$ chia hết tử số của $\sum_{1 \le i < j \le q,\; i + j > q} \dfrac{1}{ij}$, ở đây tổng được lấy trên tất cả các cặp có thứ tự $(i, j)$.
6. *(THPT chuyên KHTN, ĐHQG Hà Nội năm 2010).* Cho dãy số $(a_n)$ xác định bởi $a_1 = 0,\; a_{n+1} = \dfrac{(4n + 2)n^3}{(n + 1)^4}a_n + \dfrac{3n + 1}{(n + 1)^4},\; \forall n = 1, 2, \dots$ Chứng minh tồn tại vô số số nguyên dương $n$ sao cho $a_n$ là một số nguyên dương.
7. *(APMO 2006).* Cho $p \ge 5$ là số nguyên tố và $r$ là số các cách đặt $p$ con cờ Đam lên một bàn cờ kích thước $p \times p$ sao cho không có trường hợp tất cả $p$ con cờ đó cùng hàng (nhưng được phép cùng cột). Chứng tỏ rằng $r$ chia hết cho $p^5$. Ở đây, ta giả sử tất cả các con cờ Đam đều giống nhau.
8. *(Ljunggren, 1952).* Với mọi số nguyên tố $p > 3$ thì $\dbinom{ap}{bp} \equiv \dbinom{a}{b} \pmod{p^3}$, với mọi $a, b \in \mathbb{N}^*$.
9. *(Jacobstal, 1952).* Với mọi $p$ nguyên tố $p \ge 5$ và với mọi số nguyên dương $m > n$, ta có $\dfrac{\dbinom{mp}{np}}{\dbinom{m}{n}} \equiv 1 \pmod{p^t}$, trong đó $t$ là lũy thừa của $p$ trong biểu thức $p^3 mn(m - n)$.
10. *(Morley, 1895).* Với mọi số nguyên tố $p \ge 5$, thì $(-1)^{\frac{p-1}{2}}\dbinom{p - 1}{\dfrac{p - 1}{2}} \equiv 4^{p-1} \pmod{p^3}$.

### Tài liệu tham khảo

1. Tạp chí Toán học và Tuổi trẻ.
2. Tạp chí Mathematical Reflections.
3. Diendantoanhoc.net.
