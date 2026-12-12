---
layout: thtt_article
title: "Một số bài toán tìm số nguyên tố"
slug: "01-mot-so-bai-toan-tim-so-nguyen-to"
section: "Dành cho Trung học Cơ sở"
author: "Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 554
month: 8
year: 2023
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/554/01-mot-so-bai-toan-tim-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

## 1. Đặt vấn đề

Bài toán tìm số nguyên tố để thỏa mãn điều kiện nào đó là một bài toán khó, giải nó phải sử dụng nhiều kiến thức của lý thuyết số như: lý thuyết chia hết, lý thuyết đồng dư, phương trình nghiệm nguyên,... Phương pháp lập luận đòi hỏi phải lôgic và chặt chẽ. Để giảm bớt độ khó loại toán này, trong bài viết chúng tôi phân loại và hệ thống một số dạng: Tìm số nguyên tố để biểu thức là một số chính phương, số lập phương; Tìm số nguyên tố để phân thức là một số nguyên,...

## 2. Một số kiến thức liên quan

- Số nguyên tố là số tự nhiên lớn hơn $1$ chỉ chia hết cho $1$ và chính nó.
- Số tự nhiên lớn hơn $1$ không là số nguyên tố được gọi là hợp số.
- $2$ là số nguyên tố nhỏ nhất và số nguyên tố chẵn duy nhất.
- Nếu $a, b$ là hai số nguyên tố cùng nhau và $b$ là ước của tích $ac$ thì $b$ là ước của $c$.
- Nếu $a$ là số tự nhiên và $p$ là số nguyên tố thì hoặc $a$ nguyên tố với $p$ hoặc $a$ chia hết cho $p$.
- **Định lý (Zsigmondy):** Cho $a, b$ là các số nguyên dương và $n \in \mathbb{N}^*$. Khi đó tồn tại một ước nguyên tố $p$ của $a^n - b^n$ nhưng $p$ không là ước của $a^k - b^k,\; \forall 1 \le k < n$, trừ các trường hợp sau:
  - i) $2^6 - 1^6$;
  - ii) $a^2 - b^2$ và $a + b$ là một lũy thừa của $2$.
- $\forall x, y, n \in \mathbb{N}^* : x^n < y^n < (x + 2)^n \Rightarrow y^n = (x + 1)^n$.

## 3. Một số dạng toán tìm số nguyên tố

### 3.1. Tìm số nguyên tố để một biểu thức là số chính phương

**Bài toán.** *Tìm tất cả số nguyên tố $p$ sao cho biểu thức $f(p)$ là một số chính phương.*

**Phương pháp giải.**
- Giả sử có số tự nhiên $a$ thỏa mãn $f(p) = a^2$.
- Giải phương trình nghiệm nguyên $f(p) = a^2$ bằng một trong các phương pháp như: đưa về phương trình tích, nguyên lý kẹp, phương pháp đồng dư thức,...

**Thí dụ 3.1.1.** *Tìm tất cả số nguyên tố $p$ sao cho $4p + 1$ là một số chính phương.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $4p + 1 = a^2$. Ta có $4p + 1$ là số lẻ nên $a$ lẻ $\Rightarrow a = 2n + 1,\; n \in \mathbb{N}^*$. Do đó:
$$4p + 1 = (2n + 1)^2 \iff 4p + 1 = 4n^2 + 4n + 1 \iff p = n(n + 1).$$
Vì $p$ là số nguyên tố nên $n = 1 \Rightarrow p = 2$. Vậy $p = 2$ thỏa mãn bài toán.

**Thí dụ 3.1.2.** *Tìm tất cả số nguyên tố $p$ sao cho $p^2 + p + 6$ là một số chính phương.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn:
$$p^2 + p + 6 = a^2 \iff 4p^2 + 4p + 24 = 4a^2 \iff (2a)^2 - (2p + 1)^2 = 23 \iff (2a - 2p - 1)(2a + 2p + 1) = 23.$$
Vì $23$ là số nguyên tố và $2a - 2p - 1 < 2a + 2p + 1$ nên:
$$\begin{cases} 2a - 2p - 1 = 1 \\ 2a + 2p + 1 = 23 \end{cases} \iff \begin{cases} a = 6 \\ p = 5. \end{cases}$$
Vậy $p = 5$ thỏa mãn bài toán.

**Thí dụ 3.1.3.** *Tìm tất cả số nguyên tố $p$ sao cho $5^p + 12^p$ là một số chính phương.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa $5^p + 12^p = a^2$.
- Với $p = 2 \Rightarrow 5^2 + 12^2 = 13^2 \Rightarrow 5^p + 12^p$ là số chính phương.
- Xét $p \ge 3$, ta có $p$ là số lẻ nên $p = 2m + 1,\; m \in \mathbb{N}^*$. Ta có:
$$5^p + 12^p = 5^{2m + 1} + 12^{2m + 1} \equiv 2^{2m + 1} \equiv 2 \cdot 4^m \equiv 2(-1)^m \pmod{5}$$
$\Rightarrow 5^p + 12^p \equiv 2 \pmod{5}$ hoặc $5^p + 12^p \equiv 3 \pmod{5}$. Mặt khác $a^2 \equiv 0, 1, 4 \pmod{5}$. Vậy trường hợp $p \ge 3$ không thỏa mãn bài toán.

*Kết luận:* Vậy chỉ có $p = 2$ thỏa mãn bài toán.

**Thí dụ 3.1.4.** *Tìm tất cả số nguyên tố $p$ sao cho $p^4 + p^3 + 1$ là một số chính phương.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $p^4 + p^3 + 1 = a^2 \iff 4p^4 + 4p^3 + 4 = 4a^2$. Ta có:
$$(2p^2 + p - 1)^2 = 4p^4 + 4p^3 + 4 - (3p^2 + 2p + 3) < 4p^4 + 4p^3 + 4$$
và
$$(2p^2 + p + 1)^2 = 4p^4 + 4p^3 + 4 + (5p^2 + 2p - 3) > 4p^4 + 4p^3 + 4.$$
Suy ra $(2p^2 + p - 1)^2 < (2a)^2 < (2p^2 + p + 1)^2$. Do đó $(2a)^2 = (2p^2 + p)^2 \iff 4p^4 + 4p^3 + 4 = (2p^2 + p)^2 \iff p^2 = 4 \Rightarrow p = 2$. Vậy $p = 2$ thỏa mãn bài toán.

**Thí dụ 3.1.5.** *Tìm tất cả số nguyên tố $p$ sao cho $\dfrac{2^{p - 1} - 1}{p}$ là một số chính phương.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $2^{p - 1} - 1 = pa^2$. Hiển nhiên $p$ là số nguyên tố lẻ $\Rightarrow p = 2k + 1,\; k \in \mathbb{N}^* \Rightarrow p - 1 = 2k$. Ta có:
$$2^{2k} - 1 = pa^2 \iff (2^k - 1)(2^k + 1) = pa^2.$$
Do $(2^k - 1, 2^k + 1) = 1$ nên tồn tại các số tự nhiên $b, c$ thỏa mãn:
$$\begin{cases} 2^k - 1 = pb^2 \\ 2^k + 1 = c^2 \end{cases} \quad \text{hoặc} \quad \begin{cases} 2^k - 1 = b^2 \\ 2^k + 1 = pc^2. \end{cases}$$
- Trường hợp $\begin{cases} 2^k - 1 = pb^2 \\ 2^k + 1 = c^2 \end{cases} \iff \begin{cases} 2^k - 1 = pb^2 \\ 2^k = (c - 1)(c + 1). \end{cases}$ Suy ra tồn tại $t > s$ sao cho $c - 1 = 2^s$ và $c + 1 = 2^t$ với $t + s = k$. Do đó $2 = c + 1 - (c - 1) = 2^t - 2^s = 2^s(2^{t - s} - 1) \Rightarrow 2^s = 2$ và $2^{t - s} - 1 = 1 \Rightarrow s = 1,\; t = 2 \Rightarrow k = 3$. Khi đó $7 = pb^2 \Rightarrow p = 7$.
- Trường hợp $\begin{cases} 2^k - 1 = b^2 \\ 2^k + 1 = pc^2 \end{cases} \iff \begin{cases} 2^k = 1 + b^2 \\ 2^k + 1 = pc^2. \end{cases}$ Vì $b$ là số lẻ nên $b^2 \equiv 1 \pmod{4}$. Do đó $k = 1 \Rightarrow pc^2 = 3 \Rightarrow p = 3$.

Vậy $p = 3$ và $p = 7$ thỏa mãn bài toán.

**Bài tập tương tự:**
1. Tìm tất cả số nguyên tố $p$ sao cho $p^2 - p + 1$ là một số chính phương.
2. Tìm tất cả số nguyên tố $p$ sao cho $\dfrac{3^{p - 1} - 1}{p}$ là một số chính phương.
3. Tìm tất cả các số nguyên tố có 2 chữ số $p = \overline{ab}$ sao cho $\overline{ab} + \overline{ba}$ là số chính phương.
4. Tìm tất cả số nguyên tố $p$ sao cho $p^4 + p^3 + p^2 + p + 1$ là một số chính phương.

### 3.2. Tìm số nguyên tố để một biểu thức là số lập phương

**Bài toán.** *Tìm tất cả số nguyên tố $p$ sao cho biểu thức $f(p)$ là lập phương của một số tự nhiên.*

**Thí dụ 3.2.1.** *Tìm tất cả số nguyên tố $p$ sao cho $13p + 1$ là lập phương của một số tự nhiên.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $13p + 1 = a^3 \iff 13p = (a - 1)(a^2 + a + 1)$. Vì $13$ và $p$ là số nguyên tố nên:
$$\begin{cases} a - 1 = 13 \\ a^2 + a + 1 = p \end{cases} \quad \text{hoặc} \quad \begin{cases} a - 1 = p \\ a^2 + a + 1 = 13. \end{cases}$$
- Hệ đầu cho $a = 14,\; p = 211$ (là số nguyên tố).
- Hệ sau cho $a = 3,\; p = 2$.

Vậy $p = 2$ và $p = 211$ thỏa mãn bài toán.

**Thí dụ 3.2.2.** *Tìm tất cả số nguyên tố $p$ sao cho $p^2 - 3p - 1$ là lập phương của một số tự nhiên.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $p^2 - 3p - 1 = a^3$.
- Nếu $p = 2$ thì $a^3 = -3$ (loại). Với $p = 3$ thì $a = -1$ (loại).
- Xét $p > 3$. Ta có $p(p - 3) = (a + 1)(a^2 - a + 1)$ (1). Vì $p > 3$ nên $a$ là số lẻ. Ta có $(p, p - 3) = 1$, và $a^2 - a + 1 > a - 1$ với $a > 2$. Rõ ràng $a = 0, 1$ không thỏa mãn (1). Vậy từ (1) suy ra:
$$\begin{cases} a + 1 = p - 3 \\ a^2 - a + 1 = p \end{cases} \iff \begin{cases} p = a + 4 \\ a^2 - 2a - 3 = 0 \end{cases} \Rightarrow \begin{cases} p = 7 \\ a = 3. \end{cases}$$
Vậy $p = 7$ thỏa mãn bài toán.

**Thí dụ 3.2.3.** *Tìm tất cả số nguyên tố $p$ sao cho $p^3 - 9p^2 + 28p - 30$ là lập phương của một số tự nhiên.*

**Lời giải.** Giả sử có số tự nhiên $a$ thỏa mãn $p^3 - 9p^2 + 28p - 30 = a^3$. Ta có:
$$p^3 - 9p^2 + 28p - 30 = (p - 4)^3 + (3p^2 - 20p + 34) > (p - 4)^3 \quad (\text{vì } 3p^2 - 20p + 34 > 0,\; \forall p \ge 2)$$
và
$$p^3 - 9p^2 + 28p - 30 = (p - 2)^3 - (3p^2 - 16p + 22) < (p - 2)^3 \quad (\text{vì } 3p^2 - 16p + 22 > 0,\; \forall p \ge 2).$$
Do đó $(p - 4)^3 < a^3 < (p - 2)^3 \Rightarrow a^3 = (p - 3)^3 \iff p^3 - 9p^2 + 28p - 30 = p^3 - 9p^2 + 27p - 27 \iff p = 3$. Vậy $p = 3$ thỏa mãn bài toán.

**Bài tập tương tự:**
1. Tìm tất cả số nguyên tố $p$ sao cho $2p + 1$ là lập phương của một số tự nhiên.
2. Tìm tất cả số nguyên tố $p$ sao cho $p^2 - p + 1$ là lập phương của một số tự nhiên.
3. Tìm tất cả số nguyên tố $p$ sao cho $p^3 - 14p^2 + 66p - 104$ là lập phương của một số tự nhiên.

### 3.3. Tìm số nguyên tố để một phân thức là số nguyên

**Bài toán.** *Tìm tất cả số nguyên tố $p$ sao cho phân thức $f(p)$ là một số nguyên.*

**Thí dụ 3.3.1.** *Tìm tất cả các số nguyên tố $p$ sao cho $\dfrac{5p - 1}{p^2 - p + 1}$ là số nguyên.*

**Lời giải.** Để $\dfrac{5p - 1}{p^2 - p + 1}$ là số nguyên thì $p^2 - p + 1 \mid 5p - 1$ (1) $\Rightarrow p^2 - p + 1 \mid (5p - 1)(5p + 1) \Rightarrow p^2 - p + 1 \mid 25p^2 - 1$ (2). Ta có $25p^2 - 1 = 25(p^2 - p + 1) + 5(5p - 1) - 21$. Từ (1) và (2) suy ra $p^2 - p + 1 \mid 21$. Do $p$ là số nguyên tố nên $p^2 - p + 1 \ge 3 \Rightarrow p^2 - p + 1 \in \{3, 7\}$.
- Với $p^2 - p + 1 = 3 \Rightarrow p = 2$. Thử lại: $\dfrac{5 \cdot 2 - 1}{2^2 - 2 + 1} = 3 \in \mathbb{Z}$.
- Với $p^2 - p + 1 = 7 \Rightarrow p = 3$. Thử lại: $\dfrac{5 \cdot 3 - 1}{3^2 - 3 + 1} = 2 \in \mathbb{Z}$.

Vậy $p = 2$ và $p = 3$ thỏa mãn bài toán.

**Thí dụ 3.3.2.** *Tìm tất cả các số nguyên tố $p$ sao cho $\dfrac{a^2 + p}{ap^2 - 2}$ là số nguyên, trong đó $a$ là số nguyên dương.*

**Lời giải.**
- Xét $p = 2$, ta có $4a - 2 \mid a^2 + 2 \Rightarrow 4a - 2 \mid 16a^2 + 32$. Mà $16a^2 + 32 = (4a - 2)(4a + 2) + 36 \Rightarrow 4a - 2 \mid 36$. Do $4a - 2 > 0$ là số chẵn không chia hết cho $4$ nên $4a - 2 \in \{2, 6, 8\} \Rightarrow a \in \{1, 2, 5\}$. Thử lại: chỉ có $p = 2,\; a = 2$ thỏa mãn ($\dfrac{2^2 + 2}{2 \cdot 2^2 - 2} = 1$).
- Xét $p = 3$, ta có $9a - 2 \mid a^2 + 3 \Rightarrow 9a - 2 \mid 81a^2 + 243 = (9a - 2)(9a + 2) + 247 \Rightarrow 9a - 2 \mid 247$. Do $247 = 13 \cdot 19$ không có ước dạng $9k - 2$, trường hợp này vô nghiệm.
- Xét $p \ge 5$, tồn tại $k \in \mathbb{N}^*$ sao cho $a^2 + p = k(ap^2 - 2) \iff a^2 - kp^2 a + 2k + p = 0$. Suy ra $a$ là nghiệm nguyên dương của phương trình $x^2 - kp^2 x + 2k + p = 0$ (*). Ta có $\Delta = (kp^2)^2 - 4(2k + p) < (kp^2)^2$, và:
$$\Delta - (kp^2 - 1)^2 = -4(2k + p) + 2kp^2 - 1 = 2k(p^2 - 4) - 4p - 1 \ge 2(p^2 - 4) - 4p - 1 = 2p(p - 2) - 9 > 0.$$
Suy ra $(kp^2 - 1)^2 < \Delta < (kp^2)^2 \Rightarrow \Delta$ không thể là số chính phương, vô nghiệm.

Vậy $p = 2$ thỏa mãn bài toán.

**Thí dụ 3.3.3.** *Tìm tất cả các số nguyên tố $p > 2$ sao cho $\dfrac{(p + 2)^{p + 2}(p - 2)^{p - 2} - 1}{(p + 2)^{p - 2}(p - 2)^{p + 2} - 1}$ là số nguyên.*

**Lời giải.** Đặt $M = (p + 2)^{p - 2}(p - 2)^{p + 2} - 1$ (1). Ta có:
$$(p + 2)^{p + 2}(p - 2)^{p - 2} - 1 - M = (p + 2)^{p - 2}(p - 2)^{p - 2}\left[(p + 2)^4 - (p - 2)^4\right].$$
Giả sử $p > 2$ thỏa mãn bài toán thì biểu thức trên chia hết cho $M$ (2). Vì mọi ước chung của $(p + 2)^{p - 2}(p - 2)^{p - 2}$ và $M$ đều là ước của $1$, nên chúng nguyên tố cùng nhau. Từ (2) suy ra $(p + 2)^4 - (p - 2)^4 \;\vdots\; M$. Do đó:
$$M \le (p + 2)^4 - (p - 2)^4 \le (p + 2)^4 - 1 \implies (p + 2)^{p - 2}(p - 2)^{p + 2} - 1 \le (p + 2)^4 - 1 \implies (p + 2)^{p - 6}(p - 2)^{p + 2} \le 1.$$
Suy ra $p - 6 < 0 \Rightarrow p < 6$.
- Với $p = 5$: $(p + 2)^{p - 6}(p - 2)^{p + 2} = 7^{-1} \cdot 3^7 > 1$ (loại).
- Với $p = 3$: $\dfrac{5^5 - 1}{5 - 1} = 781 \in \mathbb{Z}$ (thỏa mãn).

Vậy chỉ có $p = 3$ thỏa mãn bài toán.

### 3.4. Tìm số nguyên tố $p$ để $f(p)$ biểu diễn được dưới dạng nào đó

**Thí dụ 3.4.1.** *Tìm tất cả số nguyên tố $p$ sao cho $p^2 + 2p - 8$ có thể biểu diễn được dưới dạng $3^a$, trong đó $a$ là số nguyên dương.*

**Lời giải.** Ta có $p^2 + 2p - 8 = 3^a \iff (p + 4)(p - 2) = 3^a$. Đặt $p + 4 = 3^x$ và $p - 2 = 3^y$ ($x > y$). Ta có $3^x - 3^y = 6 \iff 3^y(3^{x - y} - 1) = 6 = 2 \cdot 3$. Suy ra $3^y = 3,\; 3^{x - y} - 1 = 2 \Rightarrow y = 1,\; x = 2 \Rightarrow p = 2 + 3^1 = 5$. Thử lại $p = 5,\; a = 3$ thỏa mãn. Vậy $p = 5$.

**Thí dụ 3.4.1b.** *Tìm tất cả số nguyên tố $p$ sao cho $17^p$ biểu diễn được dưới dạng $2^a \cdot 3^b + 1$, trong đó $a, b$ là các số nguyên dương.*

**Lời giải.**
- Xét $b \ge 3$: $2^a \cdot 3^b + 1 \equiv 1 \pmod{27} \Rightarrow 17^p \equiv 1 \pmod{27}$. Ta có $17^3 = 4913 \equiv -1 \pmod{27} \Rightarrow 17^6 \equiv 1 \pmod{27}$, suy ra $p \;\vdots\; 6$, vô lí vì $p$ nguyên tố. Do đó $b \le 2$.
- Xét $a \ge 6$: $2^a \cdot 3^b + 1 \equiv 1 \pmod{64} \Rightarrow 17^p \equiv 1 \pmod{64}$. Ta có $17^4 \equiv 1 \pmod{64}$, suy ra $p \;\vdots\; 4$, vô lí vì $p$ nguyên tố. Do đó $a \le 5$.

Thử trực tiếp ta được $b = 2,\; a = 5,\; p = 2$. Vậy $p = 2$ là số nguyên tố cần tìm.

**Thí dụ 3.4.2.** *Tìm tất cả số nguyên tố $p$ sao cho $3p^2 + 2p - 1$ có thể biểu diễn được dưới dạng $3^a \cdot 5^b$, trong đó $a, b$ là các số nguyên dương.*

**Lời giải.**
- Với $p = 2$: $3 \cdot 2^2 + 2 \cdot 2 - 1 = 15 = 3^1 \cdot 5^1$ (thỏa mãn).
- Xét $p \ge 3$: ta có $(3p - 1)(p + 1) = 3^a \cdot 5^b$ (1). Do $(3^a, 3p - 1) = 1$ nên $3^a \mid (p + 1)$ (2) và $5^b \mid (3p - 1)(p + 1)$. Ta có $(3p - 1) + 2(p + 1) = 5p + 1$ không chia hết cho $5$, suy ra trong hai số $3p - 1$ và $p + 1$ có một số chia hết cho $5^b$.
  - Nếu $p + 1 \;\vdots\; 5^b$, kết hợp (2) thì $p + 1 \;\vdots\; 3^a \cdot 5^b \Rightarrow p + 1 = 3^a \cdot 5^b \Rightarrow 3p - 1 = 1$, vô lí.
  - Do đó $3p - 1 \;\vdots\; 5^b$, suy ra $3p - 1 = 5^b$ và $p + 1 = 3^a$. Hai phương trình này vô nghiệm vì $3p - 1$ và $p + 1$ chẵn còn $3^a$ và $5^b$ lẻ.

Vậy chỉ có $p = 2$ thỏa mãn bài toán.

**Thí dụ 3.4.3.** *Tìm tất cả số nguyên tố $p$ sao cho $p$ có thể biểu diễn được dưới dạng $\sqrt{\dfrac{a^2 - 4}{b^2 - 1} }$, trong đó $a, b$ là các số nguyên dương.*

**Lời giải.**
- $p = 2$ thỏa mãn vì $2 = \sqrt{\dfrac{4^2 - 4}{2^2 - 1} }$.
- Xét $p \ge 3$, ta có $p^2(b^2 - 1) = (a - 2)(a + 2)$ (1) $\Rightarrow p^2 \mid (a - 2)(a + 2)$ (2). Vì $p \ge 3$ không thể đồng thời là ước của $a - 2$ và $a + 2$ (nếu không $p \mid 4$, vô lí) nên $p^2 \mid (a - 2)$ hoặc $p^2 \mid (a + 2)$. Với $a > 2$ ta được $a \ge p^2 - 2 \Rightarrow 2a + 1 > p^2 - 4$ (3).
Từ (1) ta được $p^2 b^2 = a^2 + p^2 - 4$ (4), do $p \ge 3$ nên $p^2 b^2 > a^2$ (5). Hơn nữa từ (3) và (4) ta có $(a + 1)^2 = a^2 + 2a + 1 > a^2 + p^2 - 4 = p^2 b^2$ (6). Từ (5) và (6) ta được $a^2 < p^2 b^2 < (a + 1)^2$, vô lí.

Vậy $p = 2$ thỏa mãn bài toán.

### 3.5. Một số dạng khác

**Thí dụ 3.5.1.** *Tìm tất cả số nguyên tố $p$ có dạng $p = a^2 + b^2 + c^2$, trong đó $a, b, c$ là các số nguyên dương thỏa $a^4 + b^4 + c^4$ chia hết cho $p$.*

**Lời giải.** Do vai trò $a, b, c$ như nhau nên giả sử $a \ge b \ge c$. Ta có:
$$a^4 + b^4 + c^4 = (a^2 + b^2 + c^2)^2 - 2(a^2 b^2 + b^2 c^2 + c^2 a^2).$$
Vì $p$ nguyên tố và $p \ge 3$ suy ra $a^2 b^2 + b^2 c^2 + c^2 a^2 \;\vdots\; p \Rightarrow a^2 b^2 + c^2(p - c^2) \;\vdots\; p \Rightarrow a^2 b^2 - c^4 \;\vdots\; p \Rightarrow (ab - c^2)(ab + c^2) \;\vdots\; p$. Do $p = a^2 + b^2 + c^2 > ab + c^2 > ab - c^2 \ge 0$ và $p$ nguyên tố nên $ab - c^2 = 0 \Rightarrow a = b = c \Rightarrow p = 3a^2 \Rightarrow a = b = c = 1$. Vậy $p = 3$ thỏa mãn bài toán.

**Thí dụ 3.5.2.** *Tìm tất cả các cặp số nguyên tố $(p, q)$ sao cho $p^2 + 15pq + q^2$ là một lũy thừa của $17$.*

**Lời giải.** Giả sử $p^2 + 15pq + q^2 = 17^n$ ($n \in \mathbb{N}^*$). Vì $p, q > 1$ nên $17^n > 17 \Rightarrow n \ge 2$. Do đó $p^2 + 15pq + q^2 \equiv 0 \pmod{17^2} \iff (p - q)^2 + 17pq \equiv 0 \pmod{17^2}$ (1). Suy ra $(p - q)^2 \equiv 0 \pmod{17}$ (2). Vì $17$ nguyên tố nên $(p - q)^2 \equiv 0 \pmod{17^2}$ (3). Từ (1) và (3) suy ra $pq \equiv 0 \pmod{17} \Rightarrow p = 17$ hoặc $q = 17$. Không mất tổng quát giả sử $p = 17$, từ (2) suy ra $q = 17$. Thử lại $17^2 + 15 \cdot 17^2 + 17^2 = 17^3$. Vậy có duy nhất cặp $(17, 17)$ thỏa mãn bài toán.

**Thí dụ 3.5.3.** *Tìm tất cả số nguyên tố $p$ sao cho $p^a = 19^b - 2^b$, trong đó $a, b$ là các số nguyên dương.*

**Lời giải.** Ta có $19^b - 2^b = (19 - 2)(19^{b - 1} + 19^{b - 2}\cdot 2 + \dots + 2^{b - 1}) = 17M \Rightarrow p^a = 17M \Rightarrow 17 \mid p^a \Rightarrow p = 17$. Nếu $b > 2$, theo định lý Zsigmondy $19^b - 2^b$ có ước nguyên tố $q \neq 17$, vô lí. Từ đó $b = 2$ hoặc $b = 1$. Kiểm tra lại $b = 1,\; a = 1$ thỏa mãn. Vậy $p = 17$ thỏa mãn bài toán.

**Thí dụ 3.5.4.** *Tìm tất cả số nguyên tố $p$ sao cho $2^p + p^2$ là số nguyên tố.*

**Lời giải.**
- Với $p = 2 \Rightarrow 2^2 + 2^2 = 8 \;\vdots\; 2$ là hợp số.
- Với $p = 3 \Rightarrow 2^3 + 3^2 = 17$ là số nguyên tố.
- Xét $p > 3$: $2 \equiv -1 \pmod{3} \Rightarrow 2^p \equiv -1 \pmod{3}$ và $p^2 \equiv 1 \pmod{3}$, suy ra $2^p + p^2 \equiv 0 \pmod{3}$.

Vậy $p = 3$ thỏa mãn bài toán.

## 4. Kết luận

- Sự phân loại các dạng bài toán trong bài viết là theo ý chủ quan của tác giả.
- Một số thí dụ trong bài viết có thể có những cách tiếp cận khác nhau, do đó có những cách giải khác ngắn gọn và hay hơn.
- Tác giả bài viết mong độc giả tiếp tục phát hiện những dạng mới để bài toán tìm số nguyên tố được phong phú hơn.
