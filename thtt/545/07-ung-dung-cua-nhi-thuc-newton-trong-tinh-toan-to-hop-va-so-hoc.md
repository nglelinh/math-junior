---
layout: thtt_article
title: "Ứng dụng của nhị thức Newton trong tính toán tổ hợp và số học"
slug: "07-ung-dung-cua-nhi-thuc-newton-trong-tinh-toan-to-hop-va-so-hoc"
section: "Phương pháp giải toán"
author: "Nguyễn Đình Thức (GV THPT chuyên Lê Quý Đôn, Bình Định)"
issue: 545
month: 11
year: 2022
magazine_pages: "27–34"
lang: vi
permalink: /thtt/545/07-ung-dung-cua-nhi-thuc-newton-trong-tinh-toan-to-hop-va-so-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Chủ đề *"Ứng dụng của nhị thức Newton trong tính toán tổ hợp và số học"* là một chủ đề hay, thường xuất hiện trong các đề thi học sinh giỏi Quốc gia và Quốc tế. Trong bài viết này tác giả xin giới thiệu với bạn đọc cách giải các bài toán tính toán số học nhờ phương pháp sử dụng nhị thức Newton.

Để bắt đầu, chúng ta nhắc lại khai triển nhị thức Newton: *Với $2$ số thực $a, b$ và $n$ là số nguyên dương, $k$ là số tự nhiên, $0 \le k \le n$ ta có:*
$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1} b + \dots + C_n^n b^n = \sum_{k=0}^n C_n^k a^{n-k} b^k$$
với $C_n^k = \dfrac{1 \cdot 2 \cdots n}{(1 \cdot 2 \cdots k)(1 \cdot 2 \cdots (n - k))} = \dfrac{n!}{k!(n - k)!}$ khi $k \ne 0; k \ne n$.

Quy ước: $a^0 = b^0 = 1$; $C_n^0 = C_n^n = 1$.

## 1. Chứng minh đẳng thức số tổ hợp bằng cách xét các nhị thức Newton

Đối với bài toán chứng minh các đẳng thức về số tổ hợp, ngoài việc khai triển trực tiếp, ta có thể sử dụng một số cách tiếp cận khác như: Xây dựng song ánh giữa các đối tượng số tổ hợp liên quan đến đẳng thức cần chứng minh, đặc biệt là khi khai triển nhị thức Newton bằng $2$ cách, so sánh các hạng tử xuất hiện trong $2$ vế của đẳng thức để suy ra kết quả,...

Cách khai triển trực tiếp và dùng tính chất hệ số nhị thức Newton là khá ưu việt trong giải các bài toán sau.

**Bài toán 1.** *Chứng minh rằng*
$$\sum_{k=0}^p C_n^k C_{n-k}^{p-k} = 2^p C_n^p$$
*với $n \in \mathbb{N}^*$; $p, k \in \mathbb{N}$; $k \le p \le n$.*

**Lời giải.** Ta có:
$$C_n^k C_{n-k}^{p-k} = \frac{n!}{k!(n - k)!} \cdot \frac{(n - k)!}{(p - k)!(n - p)!} = \frac{n!}{p!(n - p)!} \cdot \frac{p!}{k!(p - k)!} = C_n^p C_p^k.$$

Suy ra:
$$\sum_{k=0}^p C_n^k C_{n-k}^{p-k} = \sum_{k=0}^p C_n^p C_p^k = C_n^p \sum_{k=0}^p C_p^k = 2^p C_n^p.$$

*Nhận xét 1.* Khai triển nhị thức Newton khi $a = b = 1$ ta có công thức Pascal: $\displaystyle\sum_{k=0}^p C_p^k = 2^p$, kết quả này đã được sử dụng trong lời giải bài toán trên.

**Bài toán 2.** *Chứng minh rằng*
$$\sum_{i=1}^n \frac{(-1)^{i-1}}{i} C_n^i = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$$
*với $n, i \in \mathbb{N}^*, i \le n$.*

**Lời giải.** Ta chứng minh đẳng thức trên bằng quy nạp theo $n$.

Xét $u_n = \displaystyle\sum_{k=1}^n \frac{(-1)^{k-1}}{k} C_n^k$; với $n, k \in \mathbb{N}^*, k \le n$.

Rõ ràng $u_1 = 1$. Bài toán đúng khi $n = 1$. Giả sử bài toán đúng đến chỉ số $n$. Ta có:
$$\begin{aligned}
u_{n+1} &= \sum_{k=1}^{n+1} \frac{(-1)^{k-1}}{k} C_{n+1}^k = \frac{(-1)^n}{n + 1} C_{n+1}^{n+1} + \sum_{k=1}^n \frac{(-1)^{k-1}}{k} C_{n+1}^k \\
&= \frac{(-1)^n}{n + 1} + \sum_{k=1}^n \frac{(-1)^{k-1}}{k} \cdot \frac{n + 1}{n + 1 - k} C_n^k \\
&= \frac{(-1)^n}{n + 1} + \sum_{k=1}^n \frac{(-1)^{k-1}}{k}\left(1 + \frac{k}{n + 1 - k}\right) C_n^k \\
&= \frac{(-1)^n}{n + 1} + \sum_{k=1}^n \frac{(-1)^{k-1}}{k} C_n^k + \sum_{k=1}^n \frac{(-1)^{k-1}}{n + 1 - k} C_n^k \\
&= \frac{(-1)^n}{n + 1} + \sum_{k=1}^n \frac{(-1)^{k-1}}{k} C_n^k + \sum_{k=1}^n \frac{(-1)^{k-1}}{n + 1 - k} \cdot \frac{n - k + 1}{n + 1} C_{n+1}^k \\
&= \sum_{k=1}^n \frac{(-1)^{k-1}}{k} C_n^k + \frac{1}{n + 1}\sum_{k=1}^{n+1} (-1)^{k-1} C_{n+1}^k \\
&= u_n - \frac{1}{n + 1}\left(\sum_{k=0}^{n+1} (-1)^k C_{n+1}^k - 1\right) = u_n - \frac{1}{n + 1}(0 - 1) \\
&= u_n + \frac{1}{n + 1} = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n + 1}.
\end{aligned}$$

Bài toán đúng với chỉ số $n + 1$. Theo nguyên lý quy nạp thì $\displaystyle\sum_{i=1}^n \frac{(-1)^{i-1}}{i} C_n^i = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$, với mọi $n \in \mathbb{N}^*$.

*Nhận xét 2.* Dùng công thức Pascal $C_n^k = \dfrac{n}{k} C_{n-1}^{k-1}$ và tính chất đối xứng $C_n^k = C_n^{n-k}$ ta có:
$$C_{n+1}^k = C_{n+1}^{n+1-k} = \frac{n + 1}{n + 1 - k} C_n^{n-k} = \frac{n + 1}{n + 1 - k} C_n^k.$$
Kết quả này được dùng trong lời giải trên.

Ta lần lượt xét các ví dụ minh họa khi khai triển nhị thức Newton bằng $2$ cách sau đây.

**Bài toán 3.** *Chứng minh rằng*
$$\sum_{k=0}^n \frac{(2n)!}{(k!)^2 ((n - k)!)^2} = (C_{2n}^n)^2$$
*với $n \in \mathbb{N}^*, k \in \mathbb{N}, k \le n$.*

**Lời giải.** Ta xác định hệ số của $x^n$ trong các khai triển của $(1 + x)^{2n}$; $(1 + x)^n (1 + x)^n$. Từ đó suy ra công thức Vandermonde: $\displaystyle\sum_{k=0}^n (C_n^k)^2 = C_{2n}^n$ $(*)$.

Ta có:
$$\sum_{k=0}^n \frac{(2n)!}{(k!)^2 ((n - k)!)^2} = \frac{(2n)!}{n!\,n!} \sum_{k=0}^n \frac{(n!)^2}{(k!)^2 ((n - k)!)^2} = C_{2n}^n \sum_{k=0}^n (C_n^k)^2 \quad (**).$$

Từ $(*)$ và $(**)$ ta có:
$$\sum_{k=0}^n \frac{(2n)!}{(k!)^2 ((n - k)!)^2} = (C_{2n}^n)^2.$$

**Bài toán 4.** *Chứng minh rằng*
$$\sum_{k=0}^{2n} (-1)^k (C_{2n}^k)^2 = (-1)^n C_{2n}^n$$
*với $n \in \mathbb{N}^*, k \in \mathbb{N}, k \le 2n$.*

**Lời giải.** Ta xác định hệ số của $x^{2n}$ trong khai triển $(1 + x)^{2n}(1 - x)^{2n}$ bằng $2$ cách. Ta có:
$$(1 + x)^{2n}(1 - x)^{2n} = (1 - x^2)^{2n} = \sum_{j=0}^{2n} C_{2n}^j (-1)^j x^{2j}$$
nên hệ số của $x^{2n}$ là $(-1)^n C_{2n}^n$. Mặt khác:
$$(1 + x)^{2n}(1 - x)^{2n} = \left(\sum_{i=0}^{2n} C_{2n}^i x^i\right)\left(\sum_{k=0}^{2n} C_{2n}^k (-1)^k x^k\right).$$
Do đó hệ số của $x^{2n}$ là:
$$\sum_{i + k = 2n} (-1)^k C_{2n}^k C_{2n}^i = \sum_{k=0}^{2n} (-1)^k C_{2n}^k C_{2n}^{2n-k} = \sum_{k=0}^{2n} (-1)^k (C_{2n}^k)^2.$$

Vậy ta kết luận được rằng:
$$\sum_{k=0}^{2n} (-1)^k (C_{2n}^k)^2 = (-1)^n C_{2n}^n.$$

**Bài toán 5.** *Chứng minh rằng*
$$\sum_{j=0}^n 4^{n-j} C_{4n}^{2n-2j} C_{2n+2j}^j = C_{8n}^{2n}$$
*với $n \in \mathbb{N}^*$; $j \in \mathbb{N}$; $j \le n$.*

**Lời giải.** Ta xác định hệ số của $x^{4n}$ trong khai triển của $\left(x + \dfrac{1}{x}\right)^{8n}$ bằng $2$ cách.

Do $\left(x + \dfrac{1}{x}\right)^{8n} = \displaystyle\sum_{i=0}^{8n} C_{8n}^i x^{8n-i}\left(\frac{1}{x}\right)^i = \sum_{i=0}^{8n} C_{8n}^i x^{8n-2i}$ nên hệ số của $x^{4n}$ là $C_{8n}^{2n}$.

Mặt khác:
$$\left(x + \frac{1}{x}\right)^{8n} = \left(x^2 + \frac{1}{x^2} + 2\right)^{4n} = \sum_{i=0}^{4n} C_{4n}^i 2^i \left(x^2 + \frac{1}{x^2}\right)^{4n-i} = \sum_{i=0}^{4n} C_{4n}^i 2^i \sum_{j=0}^{4n-i} C_{4n-i}^j x^{8n-2i-4j}.$$

Để tính được hệ số của $x^{4n}$, chọn $i + 2j = 2n$ thì ta có được:
$$C_{8n}^{2n} = \sum_{j=0}^n 4^{n-j} C_{4n}^{2n-2j} C_{2n+2j}^j.$$

*Nhận xét 3.* Từ đẳng thức $P(x) = Q(x)$, khi lấy đạo hàm (có thể nhiều cấp) hoặc tính tích phân ta được các đẳng thức mới. Khai triển nhị thức Newton cho các đẳng thức này và so sánh hạng tử trong $2$ cách, ta sẽ được nhiều kết quả mới!

**Bài toán 6.** *Chứng minh rằng*
$$n = \sum_{k=1}^n (-1)^{k-1} k \cdot C_n^k \cdot 3^{n-k} \cdot 2^{k-1}$$
*với $n, k \in \mathbb{N}^*, k \le n$.*

**Lời giải.** Ta có khai triển:
$$(3 + x)^n = \sum_{k=0}^n C_n^k \cdot 3^{n-k} \cdot x^k.$$

Lấy đạo hàm theo biến $x$ hai vế ta có:
$$n(3 + x)^{n-1} = \sum_{k=0}^n k C_n^k \cdot 3^{n-k} \cdot x^{k-1} \quad (*).$$

Cho $x = -2$ vào $(*)$ ta được:
$$n = \sum_{k=0}^n k \cdot C_n^k \cdot 3^{n-k} \cdot (-2)^{k-1} = \sum_{k=1}^n (-1)^{k-1} k \cdot C_n^k \cdot 3^{n-k} \cdot 2^{k-1}.$$

*Nhận xét 4.* Nếu thay đa thức ban đầu bởi tổ hợp các đa thức; rồi dùng đạo hàm hay lấy tích phân (có cận) và chọn giá trị $x$ cụ thể, ta sẽ được nhiều bài toán mới.

## 2. Khai thác kết quả của nhị thức Newton và tính số học của các số nguyên

Nếu sử dụng phù hợp các kết quả của hệ số nhị thức và tính chất số học của các số nguyên, ta có thể giải được nhiều bài toán số học liên quan.

Dùng công thức Pascal: $C_n^k = \dfrac{n}{k} C_{n-1}^{k-1}, \dots$ kết hợp với tính chất chia hết, ƯCLN, BCNN,... ta cũng xây dựng được một số bài toán độc đáo.

**Bài toán 7.** *Tính giá trị của*
$$A = \gcd\left(C_{2022}^1, C_{2022}^3, \dots, C_{2022}^{2021}\right)$$
*trong đó $\gcd(a, b)$ ký hiệu là ước chung lớn nhất của $2$ số nguyên $a, b$.*

**Lời giải.** Ta có các đẳng thức:
$$\sum_{k=0}^{2022} C_{2022}^k = 2^{2022}; \qquad \sum_{k=0}^{2022} (-1)^k C_{2022}^k = 0.$$

Từ đó suy ra $\displaystyle\sum_{i=0}^{1010} C_{2022}^{2i+1} = 2^{2021}$ nên $2^{2021} \;\vdots\; A \Rightarrow A = 2^m$, $m \in \mathbb{N}, m \le 2021$.

Mà $C_{2022}^1 \;\vdots\; A$ suy ra $2022 \;\vdots\; 2^m$, nên $m \le 1$. Do đó $A \le 2$. Mặt khác với $i \in \{0, 1, \dots, 1010\}$ thì:
$$C_{2022}^{2i+1} = \frac{2022}{2i + 1} C_{2021}^{2i} \;\vdots\; 2.$$
Do đó $A \ge 2$. Vậy $A = 2$.

*Nhận xét 5.* Các câu tương tự trong đề thi VMO, IMO,... cũng thường được xây dựng từ ý tưởng kết hợp giữa việc sử dụng công thức Pascal $C_n^k = \dfrac{n}{k} C_{n-1}^{k-1}$ và các tính chất chia hết, ƯCLN, BCNN,...

**Bài toán 8 (IMO Shortlist 2012).** *Tìm các giá trị $m \in \mathbb{N}^*$ để với $n \in \mathbb{N}^*$ thỏa mãn $\dfrac{m}{3} \le n \le \dfrac{m}{2}$ ta luôn có $n$ là ước của $C_n^{m-2n}$.*

**Lời giải.**
- Ta chứng minh $m = p$ với $p$ là số nguyên tố sẽ thỏa mãn bài toán.

Với $p = 2$ thì ta có $n = 1$ và $C_1^0 = 1 \;\vdots\; 1$; trường hợp này thỏa mãn.

Xét $p \ge 3$. Với giả thiết số nguyên $n \le \dfrac{p}{2}$, mà $p$ lẻ nên $n \le \dfrac{p - 1}{2} \Leftrightarrow p - 2n \ge 1$. Khi đó ta luôn có:
$$(p - 2n) C_n^{p-2n} = n C_{n-1}^{p-2n-1} \;\vdots\; n \quad (*).$$
Lại do $n \le \dfrac{p}{2}$ suy ra $n < p$, nên $\gcd(p - 2n, n) = \gcd(p, n) = 1$ $(**)$. Từ $(*)$ và $(**)$ suy ra $C_n^{p-2n} \;\vdots\; n$.

Tóm lại chọn $m = p$ nguyên tố sẽ thỏa mãn bài toán.

- Ta chứng minh với $m$ là hợp số thì bài toán không thỏa mãn. Xét các khả năng:
  - Với $m = 2k$ ($k \in \mathbb{N}^* \setminus \{1\}$), chọn $n = k$, ta có $C_n^{m-2n} = C_n^0 = 1$ không là bội của $n$.
  - Với $m$ là số lẻ thì $m$ có ước nguyên tố $p$ lẻ. Đặt $m = p(2k + 1)$ ($k \in \mathbb{N}^*$). Chọn $n = pk$ thì giả thiết $\dfrac{m}{3} \le n \le \dfrac{m}{2}$ thỏa mãn và:
$$\frac{1}{pk} C_{pk}^p = \frac{(pk - 1)(pk - 2) \cdots (pk - (p - 1))}{p!} \notin \mathbb{Z},$$
do đó $\dfrac{1}{n} C_n^{m-2n} \notin \mathbb{Z}$.

Vậy tất cả các giá trị $m$ thỏa mãn bài toán là $m = p$ với $p$ là số nguyên tố.

**Bài toán 9 (VMO 2017).** *Chứng minh rằng:*
1) $\displaystyle\sum_{k=1}^{1008} k C_{2017}^k \equiv 0 \pmod{2017^2}$ với $k \in \mathbb{N}^*; k \le 1008$.
2) $\displaystyle\sum_{k=1}^{504} (-1)^k C_{2017}^k \equiv 3(2^{2016} - 1) \pmod{2017^2}$ với $k \in \mathbb{N}^*; k \le 504$.

**Lời giải.**

1) Với $k; p \in \mathbb{N}^*$ và $1 \le k \le p + 1$, ta có biến đổi $k C_p^k = p C_{p-1}^{k-1}$. Mà:
$$C_{p-1}^{k-1} = \frac{(p - 1)(p - 2) \cdots (p - (k - 1))}{(k - 1)!} \equiv (-1)^{k-1} \pmod p,$$
từ đó ta có: $k C_p^k = p C_{p-1}^{k-1} \equiv p \cdot (-1)^{k-1} \pmod{p^2}$.

Cho $p = 2017$; $k = 1; 2; \dots; 1008$ thì:
$$\sum_{k=1}^{1008} k C_{2017}^k \equiv 2017 \sum_{k=1}^{1008} (-1)^{k-1} \equiv 0 \pmod{2017^2}.$$

2) Với $k, p \in \mathbb{N}^*$ và $1 \le k \le \dfrac{p + 1}{2}$ thì $C_{p-1}^{k-1} \equiv (-1)^{k-1} \pmod p$; $C_{p-1}^{2k-1} \equiv (-1)^{2k-1} \pmod p$. Từ đó suy ra:
$$(-1)^k C_p^k = (-1)^k \cdot \frac{p}{k} C_{p-1}^{k-1} \equiv (-1)^{2k-1} \frac{p}{k} \pmod{p^2} \equiv 2 \cdot (-1)^{2k-1} \frac{p}{2k} \pmod{p^2} \equiv 2 C_{p-1}^{2k-1} \frac{p}{2k} = 2 C_p^{2k} \pmod{p^2}.$$

Cho $p = 2017$ thì ta được:
$$\begin{aligned}
\sum_{k=1}^{504} (-1)^k C_{2017}^k &\equiv \sum_{k=1}^{504} 2 C_{2017}^{2k} = \sum_{k=1}^{1008} C_{2017}^k + \sum_{k=1}^{1008} (-1)^k C_{2017}^k \\
&\equiv \sum_{k=1}^{1008} C_{2017}^k + \sum_{k=1}^{1008} 2 C_{2017}^{2k} \\
&= \sum_{k=1}^{1008} C_{2017}^k + \sum_{k=1}^{2016} C_{2017}^k + \sum_{k=1}^{2016} (-1)^k C_{2017}^k \\
&= \frac{1}{2}(2^{2017} - 2) + (2^{2017} - 2) + 0 = 3(2^{2016} - 1) \pmod{2017^2}.
\end{aligned}$$

**Bài toán 10 (IMO Shortlist 2011).** *Cho $p$ là số nguyên tố lẻ. Với mỗi $a \in \mathbb{Z}$, ta đặt $S_a = \displaystyle\sum_{k=1}^{p-1} \frac{a^k}{k}$ với $k \in \mathbb{N}^*; k \le p - 1$. Biết $S_3 + S_4 - 3S_2 = \dfrac{m}{n}$; $m, n \in \mathbb{Z}$. Chứng minh rằng $p$ là ước của $m$.*

**Lời giải.** Ta có $(-1)^{k-1} \equiv C_{p-1}^{k-1} \pmod p$; $\dfrac{1}{k} C_{p-1}^{k-1} = \dfrac{1}{p} C_p^k$, suy ra $\dfrac{(-1)^{k-1}}{k} \equiv \dfrac{1}{p} C_p^k \pmod p$.

Từ đó kết hợp $p$ lẻ suy ra:
$$S_a = \sum_{k=1}^{p-1} \frac{a^k}{k} = -\sum_{k=1}^{p-1} \frac{(-a)^k (-1)^{k-1}}{k} \equiv \frac{-1}{p}\sum_{k=1}^{p-1} C_p^k (-a)^k = \frac{-1}{p}\left(-1 - (-a)^p + \sum_{k=0}^p (-a)^k C_p^k\right) = \frac{(a - 1)^p - a^p + 1}{p} \pmod p.$$

Từ điều này và định lý Fermat ta có:
$$S_4 + S_3 - 3S_2 \equiv \frac{(3^p - 4^p + 1) + (2^p - 3^p + 1) - 3(1^p - 2^p + 1)}{p} = \frac{-(2^p - 2)^2}{p} \equiv 0 \pmod p.$$

Vậy $m$ là bội của $p$.

**Bài toán 11 (IMO 1974).** *Với số tự nhiên $n$, ta đặt $f(n) = \displaystyle\sum_{i=0}^n 2^{3i} C_{2n+1}^{2i+1}$. Chứng minh rằng $f(n)$ không là bội của $5$.*

**Lời giải.** Ta có các biến đổi:
$$\begin{aligned}
\sum_{i=0}^n 2^{3i} C_{2n+1}^{2i+1} &= \frac{1}{2\sqrt{8}}\left(2\sum_{i=0}^n (\sqrt{8})^{2i+1} C_{2n+1}^{2i+1}\right) \\
&= \frac{1}{2\sqrt{8}}\left[\sum_{i=0}^{2n+1} (\sqrt{8})^i C_{2n+1}^i - \sum_{i=0}^{2n+1} (-\sqrt{8})^i C_{2n+1}^i\right] \\
&= \frac{1}{2\sqrt{8}}\left[(1 + \sqrt{8})^{2n+1} - (1 - \sqrt{8})^{2n+1}\right].
\end{aligned}$$

Từ đây ta lập được hệ thức truy hồi:
$$\begin{cases}
f(0) = 1; \quad f(1) = 11 \\
f(n + 2) = 18 f(n + 1) - 49 f(n), \quad \forall n \in \mathbb{N}^*.
\end{cases}$$

Chứng minh quy nạp ta có khi $n \in \mathbb{N}^*$, $f(n)$ chia $5$ chỉ có số dư $1; 2; 3; 4$ khi $n$ có dạng $12k + r$ với $r = 0, 1, 2, \dots, 11$. Vậy $f(n)$ không là bội của $5$.

**Bài toán 12.** *Với số thực $x$, ta kí hiệu $[x]$ là phần nguyên của $x$. Chứng minh rằng số mũ cao nhất của $2$ trong phân tích chính tắc $\left[(1 + \sqrt{3})^{2m+1}\right]$ là $2^{m+1}$.*

**Lời giải.** Ta có $(1 + \sqrt{3})^{2m+1} + (1 - \sqrt{3})^{2m+1}$ nguyên và phần nguyên của $(1 + \sqrt{3})^{2m+1}$ là:
$$\left[(1 + \sqrt{3})^{2m+1}\right] = (1 + \sqrt{3})^{2m+1} + (1 - \sqrt{3})^{2m+1}.$$

Xét:
$$(1 + \sqrt{3})^{2m+1} + (1 - \sqrt{3})^{2m+1} = 2^m\left[(1 + \sqrt{3})(2 + \sqrt{3})^m + (1 - \sqrt{3})(2 - \sqrt{3})^m\right].$$

Khai triển nhị thức Newton ta có:
$$(2 + \sqrt{3})^m = 2(a + b\sqrt{3}) + (\sqrt{3})^m \Rightarrow (2 - \sqrt{3})^m = 2(a - b\sqrt{3}) + (-\sqrt{3})^m$$
$$\begin{aligned}
\Rightarrow \left[(1 + \sqrt{3})^{2m+1}\right] &= 2^m\left[(1 + \sqrt{3})\left(2(a + b\sqrt{3}) + (\sqrt{3})^m\right) + (1 - \sqrt{3})\left(2(a - b\sqrt{3}) + (-\sqrt{3})^m\right)\right] \\
&= 2^m\left[4a + 12b + (1 + \sqrt{3})(\sqrt{3})^m + (1 - \sqrt{3})(-\sqrt{3})^m\right].
\end{aligned}$$

Xét $2$ trường hợp $m$ chẵn và $m$ lẻ ta đều có $\left[4a + 12b + (1 + \sqrt{3})(\sqrt{3})^m + (1 - \sqrt{3})(-\sqrt{3})^m\right]$ chỉ chứa đúng lũy thừa bậc $1$ của $2$. Vậy lũy thừa cao nhất của $2$ trong phân tích chính tắc $\left[(1 + \sqrt{3})^{2m+1}\right]$ là $2^{m+1}$.

## 3. Xét các dãy số liên quan đến nhị thức Newton

Một số dãy số có công thức các nhị thức chứa căn thức liên hợp, kết quả khi biến đổi các số hạng liên tiếp có thể thỏa mãn một đẳng thức hệ số nguyên. Ta xét một số bài toán về dạng này.

**Bài toán 13.** *Cho dãy số $(u_n): u_n = \dfrac{1}{2\sqrt{3}}\left[(2 + \sqrt{3})^n - (2 - \sqrt{3})^n\right], \forall n \in \mathbb{N}^*$.*
a) *Chứng minh rằng: $\forall n \in \mathbb{N}^*$ ta đều có $u_n \in \mathbb{Z}$.*
b) *Chứng minh rằng $u_{2020}$ không chia hết cho $3$.*

**Lời giải.**

a) Từ giả thiết ta có được kết quả $u_{n+2} = 4u_{n+1} - u_n, \forall n \in \mathbb{N}^*$. Do $u_1 = 1; u_2 = 4$ nguyên nên bằng phương pháp quy nạp ta thấy ngay $u_n \in \mathbb{Z}, \forall n \in \mathbb{N}^*$.

b) Ta có $u_{n+2} = 4u_{n+1} - u_n; \forall n \in \mathbb{N}^*$
$$\Rightarrow u_{n+2} \equiv u_{n+1} - u_n \pmod 3 \Rightarrow u_{n+3} \equiv u_{n+2} - u_{n+1} \equiv (u_{n+1} - u_n) - u_{n+1} \equiv -u_n \pmod 3.$$

Vậy $u_{n+6} \equiv -u_{n+3} \equiv u_n \pmod 3$. Suy ra $u_{n+6k} \equiv u_n \pmod 3, k \in \mathbb{N}^*$.

Mà $2020 = 4 + 6 \cdot 336$, vậy $u_{2020} \equiv u_4 \equiv 2 \pmod 3$, tức là $u_{2020}$ không chia hết cho $3$.

**Bài toán 14.** *Cho dãy số $(u_n): u_n = 2^n + (3 + \sqrt{2})^n + (3 - \sqrt{2})^n, \forall n \in \mathbb{N}^*$.*
a) *Chứng minh rằng: $u_n \in \mathbb{Z}, \forall n \in \mathbb{N}^*$.*
b) *Chứng minh rằng: $u_{2022} - u_{2021} - 2u_{2020} \equiv 0 \pmod 7$.*

**Lời giải.**

a) Khai triển nhị thức Newton các hạng tử, rút gọn ta có $u_n \in \mathbb{Z}; \forall n \in \mathbb{N}^*$.

b) Từ công thức $u_n$ ta được kết quả:
$$u_{n+3} = 8u_{n+2} - 19u_{n+1} + 14u_n, \quad \forall n \in \mathbb{Z}^+.$$
Thực hiện phép chia cho $7$ ta có:
$$u_{n+3} \equiv u_{n+2} + 2u_{n+1} \pmod 7, \quad \forall n \in \mathbb{Z}^+.$$
Cho $n = 2019$ ta được:
$$u_{2022} - u_{2021} - 2u_{2020} \equiv 0 \pmod 7.$$

**Bài toán 15.** *Cho dãy số $(u_n): u_n = \dfrac{2022}{n}(C_{2n}^n - 2), \forall n \in \mathbb{N}^*$. Chứng minh rằng với $p$ nguyên tố thì $u_p$ nguyên và $u_p \equiv 0 \pmod{2022}$.*

**Lời giải.** Xét:
$$C_{2p}^p = (C_p^0)^2 + (C_p^1)^2 + (C_p^2)^2 + \dots + (C_p^p)^2 \quad \text{(I)}$$
trong đó $C_p^k = \dfrac{p!}{k!(p - k)!} = \dfrac{p(p - 1)(p - 2)\cdots(p - k + 1)}{k!}$ nguyên $(1)$. Khi $1 \le k \le p - 1$ mà $p$ nguyên tố, suy ra $\gcd(k!; p) = 1$. Do đó $p$ không chia hết cho $k!$ $(2)$.

Từ $(1)$ và $(2)$ suy ra khi $1 \le k \le p - 1$ thì $\dfrac{(p - 1)(p - 2)\cdots(p - k + 1)}{k!} = t \in \mathbb{Z}$ và $C_p^k = p \cdot t$ (II). Mặt khác $C_p^0 = C_p^p = 1$ (III).

Từ (I), (II), (III) suy ra $C_{2p}^p \equiv 2 \pmod p \Rightarrow u_p = \dfrac{2022}{p}(C_{2p}^p - 2) \in \mathbb{Z}$ và $u_p \equiv 0 \pmod{2022}$.

*Nhận xét 6.* Số mũ của $a, b$ trong hạng tử $C_n^k a^{n-k} b^k$ có tổng bằng $n$. Một số dãy số được xây dựng từ tính chất trên.

**Bài toán 16.** *Cho dãy số $(a_n)$ có: $a_0 = c$ ($c$ là hằng số thực), $a_{n+1} = \displaystyle\sum_{k=0}^n C_n^k a_k a_{n-k}, n \in \mathbb{N}$. Xác định số hạng tổng quát của dãy $(a_n)$.*

**Lời giải.** Ta chứng minh bằng quy nạp: $a_n = n!\, c^{n+1}$.

Thật vậy xét $a_0 = c$ nên bài toán đúng khi $n = 0$. $a_1 = C_0^0 a_0 a_0 = a_0^2 = c^2$, bài toán đúng với $n = 1$. Giả sử bài toán đúng khi chỉ số không quá $n$. Ta có:
$$a_{n+1} = \sum_{k=0}^n C_n^k a_k a_{n-k} = \sum_{k=0}^n C_n^k k!\, c^{k+1}(n - k)!\, c^{n-k+1} = \sum_{k=0}^n C_n^k k!(n - k)!\, c^{n+2} = c^{n+2}\sum_{k=0}^n n! = (n + 1)c^{n+2} \cdot n! = (n + 1)!\, c^{n+2}.$$

Vậy bài toán đúng với chỉ số $n + 1$. Theo nguyên lý quy nạp suy ra $a_n = n!\, c^{n+1}$ với mọi $n \in \mathbb{N}$.

**Bài toán 17.** *Cho dãy số $(u_n)$ có: $u_0 = 1, u_1 = c$ ($c$ là hằng số thực khác $0$), thỏa mãn: $(a + b)^n u_n = \displaystyle\sum_{k=0}^n a^{n-k} b^k u_{n-k} u_k, n = 2, 3, 4, \dots$ Xác định số hạng tổng quát của dãy $(u_n)$.*

**Lời giải.** Ta chứng minh bằng quy nạp $u_n = \dfrac{c^n}{n!}$ với $n \in \mathbb{N}$. Thật vậy $u_0 = 1, u_1 = c$. Vậy bài toán đúng khi $n = 0, 1$. Giả sử bài toán đúng khi chỉ số không quá $n - 1$. Ta có:
$$\begin{aligned}
\left[(a + b)^n - a^n - b^n\right] u_n &= \sum_{k=0}^n a^{n-k} b^k u_{n-k} u_k - (a^n + b^n)u_n \\
&= \sum_{k=1}^{n-1} a^{n-k} b^k u_{n-k} u_k = \sum_{k=1}^{n-1} a^{n-k} b^k \frac{c^{n-k} c^k}{(n - k)!\, k!} \\
&= \frac{c^n}{n!}\sum_{k=1}^{n-1} C_n^k a^{n-k} b^k = \frac{c^n}{n!}\left[(a + b)^n - a^n - b^n\right].
\end{aligned}$$

Bài toán đúng với chỉ số $n$. Theo nguyên lý quy nạp thì $u_n = \dfrac{c^n}{n!}$ với mọi $n \in \mathbb{N}$.

**Bài toán 18.** *Cho dãy số $(u_n): u_1 = 0, u_2 = 1$, $u_n = (n - 1)(u_{n-1} + u_{n-2}), n = 3, 4, \dots$ Chứng minh $\displaystyle\sum_{k=0}^{n-1} C_n^k u_{n-k} = n! - 1$ với mọi $n \in \mathbb{N}^*$.*

**Lời giải.** Ta chứng minh bài toán bằng quy nạp theo $n$.

Ta có $C_1^0 u_1 = 0 = 1! - 1$. Vậy bài toán đúng khi $n = 1$. Giả sử bài toán đúng đến chỉ số $n$. Ta có:
$$\sum_{k=0}^n C_{n+1}^k u_{n+1-k} = C_{n+1}^0 u_{n+1} + C_{n+1}^1 u_n + C_{n+1}^2 u_{n-1} + \dots + C_{n+1}^n u_1.$$

Mà $C_{n+1}^k = C_n^k + C_n^{k-1}$, $C_{n+1}^0 = C_n^0$, suy ra:
$$\begin{aligned}
\sum_{k=0}^n C_{n+1}^k u_{n+1-k} &= C_n^0 u_{n+1} + (C_n^0 + C_n^1)u_n + (C_n^1 + C_n^2)u_{n-1} + \dots + (C_n^{n-1} + C_n^n)u_1 \\
&= (C_n^0 u_n + C_n^1 u_{n-1} + \dots + C_n^{n-1} u_1) + (C_n^0 u_{n+1} + C_n^1 u_n + C_n^2 u_{n-1} + \dots + C_n^n u_1) \\
&= (n! - 1) + (C_n^0 u_{n+1} + C_n^1 u_n + C_n^2 u_{n-1} + \dots + C_n^n u_1).
\end{aligned}$$

Theo giả thiết $u_n = (n - 1)(u_{n-1} + u_{n-2}), n = 3, 4, \dots$ và $u_1 = 0$ suy ra:
$$\begin{aligned}
&C_n^0 u_{n+1} + C_n^1 u_n + \dots + C_n^{n-3} u_4 + C_n^{n-2} u_3 + C_n^{n-1} u_2 + C_n^n u_1 \\
&= C_n^0 \cdot n(u_n + u_{n-1}) + C_n^1 (n - 1)(u_{n-1} + u_{n-2}) + \dots + C_n^{n-3} \cdot 3(u_3 + u_2) + C_n^{n-2} \cdot 2(u_2 + u_1) + C_n^{n-1} u_2 \\
&= C_n^0 \cdot n u_n + \left(C_n^0 \cdot n + C_n^1 (n - 1)\right) u_{n-1} + \left(C_n^1 (n - 1) + C_n^2 (n - 2)\right) u_{n-2} + \dots + \left(C_n^{n-3} \cdot 3 + C_n^{n-2} \cdot 2\right) u_2 + n u_2.
\end{aligned}$$

Mà:
$$(n - k)C_n^k + (n - k - 1)C_n^{k+1} = n!\left(\frac{1}{k!(n - k - 1)!} + \frac{1}{(k + 1)!(n - k - 2)!}\right) = n!\left(\frac{k + 1}{(k + 1)!(n - k - 1)!} + \frac{n - k - 1}{(k + 1)!(n - k - 1)!}\right) = n!\frac{n}{(k + 1)!(n - k - 1)!} = n C_n^{k+1}$$
nên $C_n^0 u_{n+1} + C_n^1 u_n + C_n^2 u_{n-1} + \dots + C_n^n u_1 = n(C_n^0 u_n + C_n^1 u_{n-1} + \dots + C_n^{n-2} u_2 + C_n^{n-1} u_1) + n u_2$.

Vậy:
$$\sum_{k=0}^n C_{n+1}^k u_{n+1-k} = (n! - 1) + n(C_n^0 u_n + C_n^1 u_{n-1} + \dots + C_n^{n-2} u_2 + C_n^{n-1} u_1) + n = (n! - 1)(1 + n) + n = (n + 1)! - 1 \quad (\text{do } u_2 = 1).$$

Bài toán đúng với chỉ số $n + 1$. Theo nguyên lý quy nạp thì $\displaystyle\sum_{k=0}^{n-1} C_n^k u_{n-k} = n! - 1$ với mọi $n \in \mathbb{N}^*$.

*Nhận xét 7.* Sau khi xác định được số hạng tổng quát của dãy số, nếu khéo léo kết hợp các định lý số học và giải tích thì ta có thể xây dựng các bài toán mới khó!

**Bài toán 19.** *Cho dãy số $(a_n): a_0 = c; a_{n+1} = \displaystyle\sum_{k=0}^n C_n^k a_k a_{n-k}, n = 0, 1, 2, 3, 4, \dots$*
a) *Chứng minh tỉ số $\dfrac{a_{n+2022}}{a_n}$ luôn là số nguyên, chia hết cho $2022!$ khi $n$ thay đổi.*
b) *Với số nguyên tố $p$ bất kỳ thì tỉ số $\dfrac{a_{p-1}}{c^p} + 1$ là luôn là số nguyên, chia hết cho $p$.*

**Lời giải.**

a) Theo bài toán 16 ta có $a_n = n!\, c^{n+1}$ với $n \in \mathbb{N}$. Suy ra:
$$\frac{a_{n+2022}}{a_n} = (n + 1)(n + 2)\cdots(n + 2022) \cdot c^{2022}$$
là số nguyên (khi $c \in \mathbb{Z}$). Do $(n + 1)(n + 2)\cdots(n + 2022)$ là tích của $2022$ số nguyên liên tiếp nên $\dfrac{a_{n+2022}}{a_n}$ là số nguyên luôn chia hết cho $2022!$ khi $n$ thay đổi.

b) Theo bài toán 16 ta cũng có $\dfrac{a_{p-1}}{c^p} + 1 = (p - 1)! + 1$ là số nguyên. Theo định lý Wilson suy ra $\dfrac{a_{p-1}}{c^p} + 1$ là số nguyên chia hết cho $p$.

**Bài toán 20.** *Cho dãy số $(u_n): u_0 = 1, u_1 = c \in (0; 1)$, thỏa mãn $(a + b)^n u_n = \displaystyle\sum_{k=0}^n a^{n-k} b^k u_{n-k} u_k, n = 2, 3, 4, \dots$ Xác định giới hạn của dãy số $(v_n): v_n = n!\,(u_{n+2022} - u_n)$ khi $n \to +\infty$.*

**Lời giải.** Theo bài toán 17 ta có $u_n = \dfrac{c^n}{n!}$ với $n \in \mathbb{N}$. Từ đó suy ra:
$$v_n = \frac{c^{n+2022}}{(n + 1)(n + 2)\cdots(n + 2022)} - c^n.$$
Vì $c \in (0; 1)$ suy ra $\displaystyle\lim_{n \to +\infty} v_n = 0$.

## 4. Bài tập tương tự

1. Chứng minh các đẳng thức:
   a) $\displaystyle\sum_{k=0}^n \frac{1}{C_n^k} = \frac{n + 1}{2^{n+1}}\sum_{k=1}^{n+1} \frac{2^k}{k}$;
   b) $\displaystyle\sum_{k=0}^n k(C_n^k)^2 = n C_{2n-1}^{n-1}$;
   c) $\displaystyle\sum_{k=0}^n \frac{(-1)^k}{k + 1} C_n^k = \frac{1}{n + 1}$.

2. *(China TST 2017)* Chứng minh đẳng thức:
$$\sum_{k=0}^{58} C_{2017+k}^{58-k} C_{2075-k}^k = \sum_{k=0}^{29} C_{4091-2k}^{58-2k}.$$

3. Tính giá trị $A = \gcd(C_n^1, C_n^2, \dots, C_n^{n-1})$, $B = \gcd(C_n^k, C_{n+1}^k, \dots, C_{n+k}^k)$, trong đó $\gcd(a; b)$ là ký hiệu ước chung lớn nhất của $2$ số nguyên $a; b$.

4. Tìm tất cả $n \in \mathbb{N}^*; n \ge 3$ thỏa mãn $2^{2000}$ là bội ước $1 + C_n^1 + C_n^2 + C_n^3$.

5. *(Romania TST 2004)* Cho $m; n \in \mathbb{N}^*$; $m \not\vdots 2$. Chứng minh rằng:
$$\sum_{k=0}^m C_{3m}^{3k}(3n - 1)^k \;\vdots\; n \cdot 3^m.$$

6. Cho số nguyên tố $p \ge 5$; $m; k \in \mathbb{N}^*$. Chứng minh: $C_{np}^{kp} \equiv C_n^k \pmod{p^3}$.

7. Cho số nguyên tố $p \ge 5$. Chứng minh rằng:
$$C_{p^3}^{p^2} \equiv C_{p^2}^p \pmod{p^8}.$$
