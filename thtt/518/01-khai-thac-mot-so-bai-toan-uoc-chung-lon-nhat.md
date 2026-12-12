---
layout: thtt_article
title: "Khai thác một số bài toán ước chung lớn nhất"
slug: "01-khai-thac-mot-so-bai-toan-uoc-chung-lon-nhat"
section: "Dành cho Trung học Cơ sở"
author: "Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 518
month: 8
year: 2020
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/518/01-khai-thac-mot-so-bai-toan-uoc-chung-lon-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Hiện nay, trong các đề thi học sinh giỏi hay đề thi vào lớp 10 chuyên toán, có những bài toán về ước chung lớn nhất mang tính chất rời rạc, học sinh không biết đâu là bài toán gốc. Chẳng hạn hai bài toán *"Chứng minh rằng $(3a + 5b, 8a + 13b) = (a, b)$"* và bài toán *"Cho $(a, b) = 1$. Chứng minh rằng phân số $\frac{3a + 5b}{8a + 13b}$ tối giản"*. Thật ra hai bài toán này có mối liên hệ với nhau và có chung một phương pháp giải. Trong bài viết này, chúng tôi sẽ đưa ra một số bài toán như vậy về ước chung lớn nhất và khai thác thêm một số bài toán liên quan. Cũng trong phạm vi bài viết này ta quy ước khi nói một số nào đó mà không nói gì thêm thì ta hiểu đó là số tự nhiên.

## 1. Một số kiến thức về ước chung lớn nhất

- Một số nguyên $d$ được gọi là ước chung của nhiều số $a_1, a_2, \dots, a_n$ khi nó là ước của mỗi số đó.
- Một ước chung $d > 0$ của các số $a_1, a_2, \dots, a_n$ không đồng thời bằng $0$ được gọi là ước chung lớn nhất nếu mọi ước chung khác của $a_1, a_2, \dots, a_n$ đều là ước của $d$. Ký hiệu: $d = (a_1, a_2, \dots, a_n)$.
- Nếu $1$ là ước chung lớn nhất của các số $a_1, a_2, \dots, a_n$ thì các số $a_1, a_2, \dots, a_n$ được gọi là nguyên tố cùng nhau.
- Tập hợp các ước chung của nhiều số trùng với tập hợp các ước của ước chung lớn nhất của các số đó.
- Ước chung lớn nhất của các số $a_1, a_2, \dots, a_n$ là số lớn nhất trong tập hợp các ước chung của các số $a_1, a_2, \dots, a_n$.
- Nếu $d$ là ước chung lớn nhất của các số $a_1, a_2, \dots, a_n$ thì tồn tại các số nguyên $x_1, x_2, \dots, x_n$ sao cho $d = a_1 x_1 + a_2 x_2 + \dots + a_n x_n$.
- Các số $a_1, a_2, \dots, a_n$ nguyên tố cùng nhau khi và chỉ khi tồn tại các số nguyên $x_1, x_2, \dots, x_n$ sao cho $1 = a_1 x_1 + a_2 x_2 + \dots + a_n x_n$.
- Nếu $(a, b) = 1$ thì $(ac, b) = (c, b)$.
- Nếu $[a, b]$ là bội chung nhỏ nhất của $2$ số nguyên $a, b$ thì $[a, b] = \frac{ab}{(a, b)}$.

## 2. Khai thác một số bài toán ước chung lớn nhất

**Bài toán 1.** *Cho $a, b$ là hai số nguyên dương. Chứng minh rằng*
$$(3a + 5b, 8a + 13b) = (a, b).$$

**Lời giải.** Đặt $d_1 = (3a + 5b, 8a + 13b)$ và $d_2 = (a, b)$. Ta có: $d_2 \mid a$ và $d_2 \mid b \Rightarrow d_2 \mid (3a + 5b)$, $d_2 \mid (8a + 13b)$. Suy ra: $d_2 \mid (3a + 5b, 8a + 13b) \Rightarrow d_2 \mid d_1$ $(1)$.

Mặt khác ta có: $d_1 \mid (3a + 5b)$ và $d_1 \mid (8a + 13b)$, suy ra:
$$\begin{cases} d_1 \mid 8(3a + 5b) \\ d_1 \mid 3(8a + 13b) \end{cases} \Rightarrow d_1 \mid \bigl(8(3a + 5b) - 3(8a + 13b)\bigr) \Rightarrow d_1 \mid b.$$
Tương tự, $d_1 \mid \bigl(13(3a + 5b) - 5(8a + 13b)\bigr) \Rightarrow d_1 \mid a$. Do đó $d_1 \mid d_2$ $(2)$.

Từ $(1)$ và $(2)$ ta kết luận $d_1 = d_2$.

*Tương tự cách giải Bài toán 1 ta có các bài toán liên quan sau:*

**Bài toán 1.1.** *Cho $a, b$ là hai số nguyên dương thỏa $(a, b) = 1$. Chứng minh rằng phân số $\frac{3a + 5b}{8a + 13b}$ tối giản.*

**Lời giải.** Từ kết quả trên ta có:
$$(3a + 5b, 8a + 13b) = (a, b) = 1.$$
Vậy $\frac{3a + 5b}{8a + 13b}$ tối giản.

**Bài toán 1.2.** *Cho $a, b$ là hai số nguyên dương. Chứng minh $(a + cb, b) = (a, b)$.*

**Lời giải.** Đặt $d_1 = (a + cb, b)$ và $d_2 = (a, b)$.

Ta có:
$$\begin{cases} d_2 \mid a \\ d_2 \mid b \end{cases} \Rightarrow \begin{cases} d_2 \mid a \\ d_2 \mid cb \end{cases} \Rightarrow \begin{cases} d_2 \mid a + cb \\ d_2 \mid b \end{cases} \Rightarrow d_2 \mid d_1 \quad (1).$$

Mặt khác: $d_1 \mid (a + cb, b) \Rightarrow d_1 \mid (a + cb)$ và $d_1 \mid b \Rightarrow d_1 \mid (a + cb)$ và $d_1 \mid cb \Rightarrow d_1 \mid (a + cb - cb) \Rightarrow d_1 \mid a$. Do đó: $d_1 \mid d_2$ $(2)$. Từ $(1)$ và $(2)$ ta kết luận $d_1 = d_2$.

**Bài toán 1.3.** *Cho $a, b$ là hai số nguyên dương thỏa mãn $(a, b) = 1$. Chứng minh phân số $\frac{2a + b}{a(a + b)}$ tối giản.*

**Lời giải.** Giả sử $d = (2a + b, a(a + b))$. Ta có:
$$\begin{cases} d \mid (2a + b) \\ d \mid (a^2 + ab) \end{cases} \Rightarrow \begin{cases} d \mid (2a^2 + ab) \\ d \mid (a^2 + ab) \end{cases} \Rightarrow d \mid (2a^2 + ab - a^2 - ab) \Rightarrow d \mid a^2.$$
Ta lại có:
$$\begin{cases} d \mid (2a + b) \\ d \mid (a^2 + ab) \end{cases} \Rightarrow \begin{cases} d \mid (2ab + b^2) \\ d \mid (2a^2 + 2ab) \end{cases} \Rightarrow d \mid (b^2 - 2a^2).$$
Mặt khác: $d \mid a^2 \Rightarrow d \mid 2a^2 \Rightarrow d \mid (b^2 - 2a^2 + 2a^2) \Rightarrow d \mid b^2$. Từ đó ta có: $d \mid (a^2, b^2) = 1$. Vậy $d = 1$.

**Bài toán 1.4.** *Cho hai số nguyên dương $a, b$ ($a > b$) thỏa mãn $(a - b, ab + 1) = 1$ và $(a + b, ab - 1) = 1$. Chứng minh rằng $(a^2 + 1, b^2 + 1) = 1$.*

**Lời giải.** Đặt $d = (a^2 + 1, b^2 + 1)$. Giả sử $d > 1$, gọi $p$ là ước nguyên tố của $d$, suy ra: $p \mid (a^2 + 1)$ và $p \mid (b^2 + 1) \Rightarrow p \mid (a^2 - b^2)$, do đó $p \mid (a - b)$ hoặc $p \mid (a + b)$.

Nếu $p = 2$ thì $a, b$ phải cùng tính chẵn lẻ. $a$ và $b$ không thể cùng lẻ vì nếu không sẽ mâu thuẫn với $(a - b, ab + 1) = 1$. $a$ và $b$ không thể cùng chẵn vì khi đó ta có mâu thuẫn: $p = 2 \mid (a^2 + 1)$. Vậy $p$ là số nguyên tố lẻ.

- Nếu $p \mid (a - b)$ thì $p \mid (a^2 - 2ab + b^2)$, mặt khác $p \mid (a^2 + b^2 + 2)$ nên $p \mid (2ab + 2) \Rightarrow p \mid (ab + 1)$, mâu thuẫn với $(a - b, ab + 1) = 1$.
- Nếu $p \mid (a + b)$ thì $p \mid (a^2 + 2ab + b^2)$, mặt khác $p \mid (a^2 + b^2 + 2)$ nên $p \mid (2ab - 2) \Rightarrow p \mid (ab - 1)$, mâu thuẫn với $(a + b, ab - 1) = 1$.

Những mâu thuẫn đó chứng tỏ $d = (a^2 + 1, b^2 + 1) = 1$.

**Bài toán 2.** *Tìm tất cả các cặp số tự nhiên $a, b$ thỏa mãn điều kiện $[a, b] = 2496$ và $(a, b) = 24$.*

**Lời giải.** Do vai trò $a, b$ như nhau nên giả sử $a \le b$. Đặt $d = (a, b)$. Ta có: $a = a_1 d$, $b = b_1 d$ trong đó $a_1, b_1 \in \mathbb{N}$, $a_1 \le b_1$ và $(a_1, b_1) = 1$.

Ta có:
$$[a, b] = 2496 \Leftrightarrow \frac{ab}{(a, b)} = 2496 \Leftrightarrow \frac{a_1 b_1 d^2}{d} = 2496 \Leftrightarrow a_1 b_1 = \frac{2496}{24} = 104.$$
Ta có hệ:
$$\begin{cases} a_1 b_1 = 104 \\ a_1 \le b_1 \\ (a_1, b_1) = 1 \end{cases} \Rightarrow \begin{cases} a_1 = 1 \\ b_1 = 104 \end{cases} \vee \begin{cases} a_1 = 8 \\ b_1 = 13. \end{cases}$$

Vậy có $4$ cặp số tự nhiên $(a; b)$ cần tìm là:
$$(a, b) \in \{(24, 2496), (192, 312), (2496, 24), (312, 192)\}.$$

*Tương tự cách giải Bài toán 2 ta giải được các bài toán liên quan sau:*

**Bài toán 2.1.** *Tìm tất cả các cặp số tự nhiên $a, b$ thỏa mãn điều kiện $ab = 8400$ và $(a, b) = 20$.*

**Lời giải.** Tương tự như trên, từ $ab = 8400 \Leftrightarrow d^2 a_1 b_1 = 8400 \Leftrightarrow a_1 b_1 = \frac{8400}{d^2} = 21$.

Ta có:
$$\begin{cases} a_1 b_1 = 21 \\ a_1 \le b_1 \\ (a_1, b_1) = 1 \end{cases} \Rightarrow \begin{cases} a_1 = 1 \\ b_1 = 21 \end{cases} \vee \begin{cases} a_1 = 3 \\ b_1 = 7. \end{cases}$$

Vậy có $4$ cặp số tự nhiên $(a; b)$ cần tìm là:
$$(a, b) \in \{(20, 420), (60, 140), (420, 20), (140, 60)\}.$$

**Bài toán 2.2.** *Tìm tất cả các cặp số tự nhiên $(a; b)$ thỏa mãn điều kiện $a^2 + b^2 = 468$ và $[a, b] + (a, b) = 42$.*

**Lời giải.** Tương tự như trên, từ $a^2 + b^2 = 468$ suy ra $d^2(a_1^2 + b_1^2) = 468$.

Từ $[a, b] + (a, b) = 42 \Rightarrow \frac{ab}{d} + d = 42 \Leftrightarrow d a_1 b_1 + d = 42 \Leftrightarrow d(a_1 b_1 + 1) = 42 \Rightarrow d \mid 42$.

- Với $d = 1$ ta có hệ $\begin{cases} a_1 b_1 = 41 \\ a_1^2 + b_1^2 = 468 \\ a_1 \le b_1 \end{cases}$ vô nghiệm.
- Với $d = 2$ ta có hệ $\begin{cases} a_1 b_1 = 20 \\ a_1^2 + b_1^2 = 117 \\ a_1 \le b_1 \end{cases}$ vô nghiệm.
- Với $d = 3$ ta có hệ $\begin{cases} a_1 b_1 = 13 \\ a_1^2 + b_1^2 = 52 \\ a_1 \le b_1 \end{cases}$ vô nghiệm.
- Với $d = 6$ ta có hệ $\begin{cases} a_1 b_1 = 6 \\ a_1^2 + b_1^2 = 13 \\ a_1 \le b_1 \end{cases} \Rightarrow \begin{cases} a_1 = 2 \\ b_1 = 3. \end{cases}$
- Với $d = 7$ ta có hệ $\begin{cases} a_1 b_1 = 5 \\ a_1^2 + b_1^2 = \frac{468}{49} \\ a_1 \le b_1 \end{cases}$ vô nghiệm.
- Với $d = 14$ ta có hệ $\begin{cases} a_1 b_1 = 2 \\ a_1^2 + b_1^2 = \frac{468}{196} \notin \mathbb{Z} \\ a_1 \le b_1 \end{cases}$ vô nghiệm.
- Với $d = 21$ ta có hệ $\begin{cases} a_1 b_1 = 1 \\ a_1^2 + b_1^2 = \frac{468}{441} \notin \mathbb{Z} \\ a_1 \le b_1 \end{cases}$ vô nghiệm.

Vậy có $2$ cặp số cần tìm $(a, b) \in \{(12, 18), (18, 12)\}$.

**Bài toán 3.** *Giả sử $m$ và $n$ là các số nguyên dương, $a$ là số nguyên lớn hơn $1$. Chứng minh rằng:*
$$(a^n - 1, a^m - 1) = a^{(m, n)} - 1.$$

**Lời giải.** Đặt $d_1 = (a^n - 1, a^m - 1)$, $d_2 = (m, n)$. Ta chứng minh rằng $d_1 = a^{d_2} - 1$.

Ta có: $(a^{d_2} - 1) \mid (a^m - 1)$ và $(a^{d_2} - 1) \mid (a^n - 1)$. Suy ra $(a^{d_2} - 1) \mid d_1$ $(1)$.

Do $d_2 = (m, n)$ nên tồn tại $x, y \in \mathbb{Z}$ sao cho $mx - ny = d_2$ (với $x, y > 0$).

Vì $\begin{cases} d_1 \mid (a^m - 1) \\ d_1 \mid (a^n - 1) \end{cases} \Rightarrow \begin{cases} d_1 \mid (a^{mx} - 1) \\ d_1 \mid (a^{ny} - 1) \end{cases}$ nên ta có:
$$d_1 \mid (a^{mx} - a^{ny}) \Rightarrow d_1 \mid a^{ny}(a^{mx - ny} - 1).$$
Mặt khác $(d_1, a) = 1$ nên $(d_1, a^{ny}) = 1$, suy ra:
$$d_1 \mid (a^{mx - ny} - 1) \text{ hay } d_1 \mid (a^{d_2} - 1) \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $d_1 = a^{d_2} - 1$.

*Áp dụng kết quả Bài toán 3 ta giải được các bài toán sau:*

**Bài toán 3.1.** *Cho $n$ là số tự nhiên lớn hơn $1$ sao cho $2^n - 2$ chia hết cho $n$. Hãy tìm ước chung lớn nhất của $2^{2^n - 1} - 2$ và $2^n - 1$.*

**Lời giải.** Ta có:
$$\left(2^{2^n - 1} - 2, 2^n - 1\right) = \left(2\left(2^{2^n - 2} - 1\right), 2^n - 1\right).$$
Do $(2, 2^n - 1) = 1$ nên
$$\left(2^{2^n - 1} - 2, 2^n - 1\right) = \left(2^{2^n - 2} - 1, 2^n - 1\right) = 2^{(2^n - 2, n)} - 1.$$
Theo giả thiết $2^n - 2$ chia hết cho $n$ nên $(2^n - 2, n) = n$. Vậy $\left(2^{2^n - 1} - 2, 2^n - 1\right) = 2^n - 1$.

**Bài toán 3.2.** *Cho $p$ là số nguyên tố lẻ. Chứng minh rằng mọi ước nguyên tố của $2^p - 1$ có dạng $2pk + 1$ với $k \in \mathbb{Z}$.*

**Lời giải.** Gọi $q$ là ước nguyên tố của $2^p - 1$.

Theo định lý Fermat bé ta có: $2^{q - 1} \equiv 1 \pmod q \Rightarrow q \mid (2^{q - 1} - 1)$ $(1)$.

Theo giả thiết ta có $q \mid (2^p - 1)$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$q \mid (2^{q - 1} - 1, 2^p - 1) \Rightarrow q \mid \left(2^{(q - 1, p)} - 1\right).$$
Mặt khác, vì $p$ là số nguyên tố nên ta có $(q - 1, p) = p$. Suy ra $q - 1$ chia hết cho $p$.

Đặt $q - 1 = np \Rightarrow q = np + 1$. Vì $q$ là số lẻ nên ta có $n = 2k$. Vậy $q = 2kp + 1$.

**Bài toán 3.3.** *Cho trước số nguyên tố $p$ và số nguyên dương $a$ với $1 < a < p - 1$. Giả sử $A = 1 + a + \dots + a^{p - 1}$, chứng minh rằng mọi ước nguyên tố $q$ của $A$ ta đều có $q - 1$ chia hết cho $p$.*

**Lời giải.** Từ giả thiết ta có $A = \frac{a^p - 1}{a - 1}$.

Do $q \mid A \Rightarrow a^p - 1 \equiv 0 \pmod q \Leftrightarrow a^p \equiv 1 \pmod q$.

Theo định lý Fermat bé ta có:
$$a^{q - 1} \equiv 1 \pmod q \Rightarrow a^{q - 1} - 1 \equiv 0 \pmod q \Rightarrow q \mid (a^{q - 1} - 1)$$
$$\Rightarrow q \mid (a^p - 1, a^{q - 1} - 1) \Rightarrow q \mid \left(a^{(p, q - 1)} - 1\right).$$

Nếu $(p, q - 1) = 1 \Rightarrow q \mid (a - 1) \Rightarrow a \equiv 1 \pmod q$.

Vì $a \equiv 1 \pmod q$, suy ra:
$$(1 + a + \dots + a^{p - 1}) \equiv p \pmod q \text{ hay } A \equiv p \pmod q.$$
Mặt khác ta có $A \equiv 0 \pmod q$, suy ra $p \equiv 0 \pmod q \Rightarrow p \vdots q$, điều này mâu thuẫn với giả thiết $p$ là số nguyên tố (và $q > p$ hoặc $q \ne p$; nếu $q = p$ thì $a \equiv 1 \pmod p$, mâu thuẫn với $1 < a < p - 1$).

Vậy $(p, q - 1) \ne 1$ hay $q - 1 \vdots p$.

**Bài toán 3.4.** *Cho $p$ là số nguyên tố, $p > 3$ và $n = \frac{2^{2p} - 1}{3}$. Tìm ước chung lớn nhất của $2^{2^n - 1} - 2$ và $2^n - 1$.*

**Lời giải.** Ta chứng minh $2^n - 2 \vdots n$. Ta có:
$$n - 1 = \frac{2^{2p} - 1}{3} - 1 = \frac{2^{2p} - 4}{3} = \frac{(2^p - 2)(2^p + 2)}{3} = \frac{4(2^{p - 1} - 1)(2^{p - 1} + 1)}{3} \quad (1).$$
Vì $p$ là số nguyên tố lẻ nên $2^{p - 1} \equiv 1 \pmod 3$.

Theo định lý Fermat bé ta có: $2^{p - 1} \equiv 1 \pmod p$, từ đó:
$$2^{p - 1} \equiv 1 \pmod{3p} \text{ hay } 2^{p - 1} - 1 \vdots 3p.$$
Kết hợp với $(1)$ ta được: $n - 1 \vdots 2p$. Suy ra $(2^{n - 1} - 1) \vdots (2^{2p} - 1)$.

Mặt khác vì $2^{2p} - 1 = 3n$ nên $2^{n - 1} - 1 \vdots 3n \Rightarrow 2^{n - 1} - 1 \vdots n \Rightarrow 2^n - 2 \vdots n$.

Ta có:
$$\left(2^{2^n - 1} - 2, 2^n - 1\right) = \left(2\left(2^{2^n - 2} - 1\right), 2^n - 1\right) = \left(2^{2^n - 2} - 1, 2^n - 1\right) = 2^{(2^n - 2, n)} - 1 = 2^n - 1.$$

**Bài toán 4.** *Cho $m, n$ là hai số tự nhiên thỏa mãn $1 \le m < n$. Chứng minh rằng*
$$\left(2^{2^n} + 1, 2^{2^m} + 1\right) = 1.$$

**Lời giải.** Số $F_k = 2^{2^k} + 1$ gọi là số Fermat thứ $k$, trong đó $k$ là số nguyên không âm. Ta chứng minh bổ đề sau:

*Với mọi số nguyên dương $n$ ta luôn có:*
$$F_0 F_1 F_2 \dots F_{n - 1} = F_n - 2.$$

Ta chứng minh bằng quy nạp theo $n$.
Với $n = 1$ ta được: $F_0 = 3 = F_1 - 2$.
Giả sử ta có $F_0 F_1 F_2 \dots F_{n - 1} = F_n - 2$. Khi đó
$$F_0 F_1 F_2 \dots F_{n - 1} F_n = (F_n - 2) F_n = \left(2^{2^n} - 1\right)\left(2^{2^n} + 1\right) = \left(2^{2^n}\right)^2 - 1 = 2^{2^{n + 1}} - 1 = F_{n + 1} - 2.$$
Bổ đề được chứng minh.

*Chứng minh bài toán:*

Giả sử $d$ là ước chung của $F_n = 2^{2^n} + 1$ và $F_m = 2^{2^m} + 1$, $m < n$. Khi đó $d \mid (F_n - F_0 F_1 \dots F_{n - 1}) \Rightarrow d \mid 2$. Như vậy $d = 1$ hoặc $d = 2$. Vì $F_m, F_n$ lẻ nên suy ra $d = 1$. Vậy $\left(2^{2^n} + 1, 2^{2^m} + 1\right) = 1$.

*Áp dụng kết quả Bài toán 4 ta giải được bài toán sau:*

**Bài toán 4.1.** *Chứng minh rằng số $2^{2^{2019}} - 1$ có ít nhất $2019$ ước số nguyên tố phân biệt.*

**Lời giải.** Khai triển
$$2^{2^{2019}} - 1 = (2 - 1)(2 + 1)(2^2 + 1) \dots \left(2^{2^{2018}} + 1\right).$$
Ta có $2^{2^0} + 1, 2^{2^1} + 1, \dots, 2^{2^{2018}} + 1$ là $2019$ số hạng. Theo Bài toán 4 thì các số này nguyên tố cùng nhau và mỗi số hạng có ít nhất một ước nguyên tố. Do đó, các ước số nguyên tố này khác nhau.

Vậy số $2^{2^{2019}} - 1$ có ít nhất $2019$ ước số nguyên tố phân biệt.

## 3. Bài tập tương tự

1. Cho $(a, b) = 1$. Chứng minh các phân số sau đây là tối giản:
   - a) $\frac{a - b}{ab}$;
   - b) $\frac{ab}{a^2 + b^2}$.
2. Tìm tất cả các cặp số tự nhiên $a, b$ thỏa mãn điều kiện:
   - a) $a + b = 432$ và $(a, b) = 36$.
   - b) $7a = 11b$ và $(a, b) = 45$.
3. Tìm ước chung lớn nhất của hai số $2^{1964} - 1$ và $2^{2020} - 1$.

## Tài liệu tham khảo

- [1] Hà Huy Khoái, 2004, *Số học*, Nhà xuất bản Giáo dục.
- [2] Nguyễn Hữu Hoan, 2007, *Lý thuyết số*, Nhà xuất bản Đại học Sư phạm.
- [3] Nguyễn Tiến Quang, 2003, *Bài tập Số học*, Nhà xuất bản Giáo dục.
