---
layout: thtt_article
title: "Sử dụng hệ thặng dư để giải toán (Tiếp theo kì trước)"
slug: "08-su-dung-he-thang-du-de-giai-toan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 435
month: "09"
year: 2013
magazine_pages: "15, tiếp tr. 27"
pages: "15, 27"
lang: vi
permalink: /thtt/435/08-su-dung-he-thang-du-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/photos/header-so-cap.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*(Tiếp theo kì trước)*

## IV. Sử dụng hệ thặng dư trong phương trình Diophante bậc nhất

**Thí dụ 8.** *Cho $a, b \in \mathbb{Z}^+, (a, b) = 1$. Số nguyên dương $n$ được gọi là **số đẹp** nếu tồn tại $x, y \in \mathbb{Z}^+$ sao cho $n = ax + by$. Số nguyên dương $n$ được gọi là **số xấu** nếu không tồn tại $x, y \in \mathbb{Z}^+$ sao cho $n = ax + by$.*

1) *Chứng minh rằng $n = ab$ là số xấu lớn nhất.*
2) *Chứng minh rằng nếu $n \in [a + b; ab]$, thì $n$ là số đẹp khi và chỉ khi $ab + a + b - n$ là số xấu.*
3) *Tìm số lượng các số xấu.*

**Lời giải.**

1) Ta chứng minh $n = ab$ là số xấu lớn nhất.

- Giả sử $n = ab$ là số đẹp, hay phương trình $ab = ax + by$ $(1)$ có nghiệm nguyên dương

$$\Rightarrow \begin{cases} ax \vdots b \\ by \vdots a \end{cases} \Rightarrow \begin{cases} x \vdots b \\ y \vdots a \end{cases} \quad (\text{do } (a, b) = 1) \Rightarrow \begin{cases} x = bx_1 \\ y = ay_1 \end{cases} \quad (x_1, y_1 \in \mathbb{Z}^+).$$

Khi đó phương trình $(1)$ tương đương với $ab(x_1 + y_1) = ab \Leftrightarrow x_1 + y_1 = 1$, vô lí. Vậy điều giả sử sai, tức là $n = ab$ là số xấu.

- Ta chứng minh mọi $n > ab$ thì phương trình $n = ax + by$ có nghiệm nguyên dương.

Do $(a, b) = 1$ nên $A = \{a, 2a, \dots, ba\}$ là HĐĐ $\bmod b$ suy ra tồn tại $x \in \{1, 2, \dots, b\}$ sao cho $ax \equiv n \pmod{b} \Leftrightarrow n - ax = by$ ($y \in \mathbb{Z}$) $\Leftrightarrow ax + by = n$.

Do $1 \le x \le b \Rightarrow n - ax \ge n - ab > 0 \Rightarrow by > 0 \Rightarrow y \in \mathbb{Z}^+$. Vậy tồn tại $x, y \in \mathbb{Z}^+$ sao cho $ax + by = n \Leftrightarrow \forall n > ab$ đều là số đẹp.

Từ hai điều trên ta thấy $n = ab$ là số xấu lớn nhất.

2) Giả sử $n$ là số đẹp, khi đó tồn tại $x, y \in \mathbb{Z}^+$ sao cho $ax + by = n$.

Khi đó

$$ab + a + b - n = ab - (x - 1)a - (y - 1)b \tag{2}$$

Giả sử $ab + a + b - n$ là số đẹp, khi đó tồn tại $x_1, y_1 \in \mathbb{Z}^+$ sao cho

$$ab + a + b - n = ax_1 + by_1 \tag{3}$$

Từ $(2)$ và $(3)$ ta có $ab = (x + x_1 - 1)a + (y + y_1 - 1)b$ mà $x + x_1 - 1 \in \mathbb{Z}^+, \; y + y_1 - 1 \in \mathbb{Z}^+$ nên $n = ab$ là số đẹp, mâu thuẫn với câu 1).

Vậy $ab + a + b - n$ là số xấu.

Ngược lại, đặt $k = ab + a + b - n$. Do $(a, b) = 1$ nên $A = \{a, 2a, \dots, ba\}$ là HĐĐ $\bmod b$.

Suy ra tồn tại $x \in \{1, 2, \dots, b\}$ sao cho $ax \equiv k \pmod{b} \Leftrightarrow k - ax \equiv 0 \pmod{b} \Leftrightarrow k - ax = by \Leftrightarrow ax + by = k$ ($y \in \mathbb{Z}$). Theo giả thiết $k$ là số xấu, suy ra $k \le ab \Rightarrow y \le 0$. Khi đó ta có

$$n = ab + a + b - k = ab + a + b - (ax + by) = a(b + 1 - x) + b(1 - y).$$

Do $b + 1 - x \in \mathbb{Z}^+, \; 1 - y \in \mathbb{Z}^+$ nên $n$ là số đẹp.

3) Theo câu 1) mọi $n > ab$ đều là số đẹp.

- $\forall n \in [1; a + b - 1]$ đều là số xấu, trong đoạn này có tất cả $a + b - 1$ số xấu.
- $\forall n \in [a + b; ab]$ thì $ab + a + b - n \in [a + b; ab]$; theo câu 2) ta thấy nếu lấy một số đẹp thuộc đoạn $[a + b; ab]$ thì có một số xấu cũng thuộc đoạn $[a + b; ab]$, từ đó số các số xấu trong đoạn $[a + b; ab]$ là $\dfrac{ab - a - b + 1}{2}$.

Vậy tổng cộng có tất cả

$$a + b - 1 + \frac{ab - a - b + 1}{2} = \frac{ab + a + b - 1}{2}$$

số xấu. $\blacksquare$

**Thí dụ 9.** *Cho $a, b, c \in \mathbb{Z}^+, (a, b) = (b, c) = (c, a) = 1$. Số nguyên dương $n$ được gọi là **số đẹp** nếu tồn tại $x, y, z \in \mathbb{Z}^+$, sao cho $n = bcx + cay + abz$.*

1) *Chứng minh rằng $n = 2abc$ là số xấu lớn nhất.*
2) *Chứng minh rằng nếu $n \in [ab + bc + ca; 2abc]$ thì $n$ là số xấu khi và chỉ khi số $k = 2abc + ab + bc + ca - n$ là số đẹp.*
3) *Tìm số lượng các số xấu.*

**Lời giải.**

1) Ta chứng minh $n = 2abc$ là số xấu lớn nhất.

+) Giả sử $n = 2abc$ là số đẹp hay phương trình $2abc = bcx + cay + abz$ $(*)$ có nghiệm nguyên dương. Khi đó

$$\begin{cases} bcx \vdots a \\ cay \vdots b \\ abz \vdots c \end{cases} \Rightarrow \begin{cases} x \vdots a \\ y \vdots b \\ z \vdots c \end{cases} \quad (\text{do } (a, b) = (b, c) = (c, a) = 1)$$

suy ra $x = ax_1; \; y = by_1; \; z = cz_1$ ($x_1, y_1, z_1 \in \mathbb{Z}^+$).

Lúc này phương trình $(*) \Leftrightarrow abc(x_1 + y_1 + z_1) = 2abc \Leftrightarrow x_1 + y_1 + z_1 = 2$, vô lí.

Vậy điều giả sử là sai, tức là $n = 2abc$ là số xấu.

+) Ta chứng minh mọi $n > 2abc$ thì phương trình $n = bcx + cay + abz$ có nghiệm nguyên dương.

Do $(a, b) = (b, c) = (c, a) = 1$ nên $A = \{n - abi\}_{i=1}^c$ là HĐĐ $\bmod c$. Từ đó tồn tại $z \in \{1, 2, \dots, c\}$ sao cho $n - abz \equiv 0 \pmod{c} \Leftrightarrow n - abz = tc$ ($t \in \mathbb{Z}$), mà $n > 2abc$. Suy ra $t = \dfrac{n - abz}{c} > \dfrac{2abc - abc}{c} = ab$, tức là $t \in \mathbb{Z}^+, t > ab$, dẫn đến tồn tại $x, y \in \mathbb{Z}^+$ mà $bx + ay = t$, từ đó ta có $n - abz = (bx + ay)c \Leftrightarrow n = bcx + cay + abz$, chứng tỏ $\forall n > 2abc$ đều là số đẹp.

Từ hai điều trên ta thấy $n = 2abc$ là số xấu lớn nhất.

2) Tương tự Thí dụ 8, câu 2.

3) Tương tự Thí dụ 8, câu 3. Ta tính được số lượng số xấu là $\dfrac{2abc + bc + ca + ab - 1}{2}$. $\blacksquare$

### Bài tập

1. Cho $p \in \wp, p = 3k + 2$ ($k \in \mathbb{N}^*$). Hỏi $S = \sum_{k=1}^p (k^2 + k + 1)$ chia cho $p$ dư bao nhiêu?
2. Cho $p \in \wp, p = 3k + 2$ ($k \in \mathbb{N}^*$), $A = x^4 + x^2 y^2 + y^4$ ($x, y \in \mathbb{N}^*$). Chứng minh rằng nếu $A \vdots p$ thì $A \vdots p^4$.
3. Tìm tất cả các số $n \in \mathbb{N}^*$ sao cho tồn tại tập $A = \{a_1, a_2, \dots, a_n\}$ là một hoán vị của tập $B = \{1, 2, \dots, n\}$ thỏa mãn $C = \{a_1, a_1 a_2, \dots, a_1 a_2 \dots a_n\}$ là HĐĐ $\bmod n$.
4. Liệu có thể đặt $12$ số $1, 2, \dots, 12$ theo đường tròn sao cho với ba số liền nhau $a, b, c$ bất kì thì số $b^2 - ac$ chia hết cho $13$?
5. Chứng minh rằng với mỗi số nguyên dương $n$ đều tồn tại số nguyên dương $k$, sao cho $k \cdot 5^n = \overline{a_m a_{m-1} \dots a_2 a_1}$ viết trong hệ thập phân thỏa mãn $i$ và $a_i$ có cùng tính chẵn lẻ, với mọi $i = 1, 2, \dots, n$.
6. Cho $p \in \wp, p > 2, p \equiv 2 \pmod{3}$. Chứng minh rằng $A = \{y^2 - x^3 - 1 \mid x, y \in \mathbb{N}, x < p, y < p\}$ có nhiều nhất $p - 1$ số chia hết cho $p$.
7. Cho số nguyên dương $n$ thỏa mãn $1 + 1^{n-1} + 2^{n-1} + \dots + (n - 1)^{n-1} \equiv 0 \pmod{n}$. Chứng minh rằng $n$ không có ước chính phương khác $1$.
8. Tồn tại bao nhiêu số tự nhiên nhỏ hơn $10000$, sao cho $2^n - n^2 \vdots 7$?
