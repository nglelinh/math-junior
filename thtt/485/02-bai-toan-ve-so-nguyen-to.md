---
layout: thtt_article
title: "Bài toán về số nguyên tố"
slug: 02-bai-toan-ve-so-nguyen-to
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, quận Hồng Bàng, TP. Hải Phòng)"
issue: 485
month: "11"
year: 2017
magazine_pages: "1–6"
pages: [3, 4, 5, 6, 7, 8]
lang: vi
permalink: /thtt/485/02-bai-toan-ve-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Các bài toán về số nguyên tố được giảng dạy từ năm lớp 6 bậc THCS, sau đó tiếp tục được nghiên cứu và tìm hiểu sâu hơn ở các năm học tiếp theo. Các bài toán về số nguyên tố dựa vào kiến thức cơ bản sau:

1. Số nguyên tố là số tự nhiên lớn hơn $1$ và chỉ có hai ước số là $1$ và chính nó.
2. Hợp số là số tự nhiên lớn hơn $1$ và có nhiều hơn $2$ ước số.
3. Số $0$ và số $1$ không là số nguyên tố cũng không là hợp số. Số nguyên tố nhỏ nhất là $2$ và đó là số nguyên tố chẵn duy nhất.
4. Cho $a$ là số tự nhiên lớn hơn $1$.
   - Nếu $a$ chia hết cho số nguyên tố $p$ và $a > p$ thì $a$ là hợp số.
   - Nếu $a$ chia hết cho số nguyên tố $p$ thì số $a$ là số nguyên tố khi và chỉ khi $a = p$.

## DẠNG 1. BÀI TOÁN TÌM SỐ NGUYÊN TỐ

### Bài toán 1.1
Tìm tất cả các số nguyên tố $p$ để: $p + 6, p + 8, p + 12, p + 14$ đều là số nguyên tố.

**Lời giải.** Nhận thấy $p = 2; p = 3$ không thoả mãn.

Với $p = 5$ thì $p + 6, p + 8, p + 12, p + 14$ đều là số nguyên tố.

Với $p > 5$, suy ra $p = 5k + 1; p = 5k + 2; p = 5k + 3; p = 5k + 4 \; (k \in \mathbb{N}^*)$.

- Nếu $p = 5k + 1 \; (k \in \mathbb{N}^*)$ thì $p + 14 = 5k + 15 = 5(k + 3) \mathrel{\vdots} 5$; $p + 14 > 5 \; (k \in \mathbb{N}^*)$. Suy ra $p + 14$ là hợp số.
- Nếu $p = 5k + 2 \; (k \in \mathbb{N}^*)$ thì $p + 8 = 5k + 10 = 5(k + 2) \mathrel{\vdots} 5$; $p + 8 > 5 \; (k \in \mathbb{N}^*)$. Suy ra $p + 8$ là hợp số.
- Nếu $p = 5k + 3 \; (k \in \mathbb{N}^*)$ thì $p + 12 = 5k + 15 = 5(k + 3) \mathrel{\vdots} 5$; $p + 12 > 5 \; (k \in \mathbb{N}^*)$. Suy ra $p + 12$ là hợp số.
- Nếu $p = 5k + 4 \; (k \in \mathbb{N}^*)$ thì $p + 6 = 5k + 10 = 5(k + 2) \mathrel{\vdots} 5$; $p + 6 > 5 \; (k \in \mathbb{N}^*)$. Suy ra $p + 6$ là hợp số.

Vậy $p = 5$ là giá trị cần tìm.

*Nhận xét.* Theo đề bài cho $5$ biểu thức là: $p, p + 6, p + 8, p + 12, p + 14$ cùng là số nguyên tố cho nên ta dự đoán xét phép chia của số nguyên tố $p$ cho $5$. Trong bài toán trên sử dụng tính chất *"Nếu $a$ chia hết cho số nguyên tố $p$ và $a > p$ thì $a$ là hợp số"*. Tương tự ta có Bài toán 1.2.

### Bài toán 1.2
a) Tìm số tự nhiên $k$ sao cho $k + 1, k + 77, k + 99$ đều là số nguyên tố.

b) Tìm số tự nhiên $k$ sao cho $k + 1, k + 3, k + 7, k + 9, k + 13, k + 15$ đều là số nguyên tố.

c) Tìm số nguyên dương $n$ sao cho tất cả các số $n + 1, n + 5, n + 7, n + 13, n + 17, n + 25, n + 37$ đều là số nguyên tố.

**Lời giải.**

a) $k + 1, k + 77, k + 99$ là số nguyên tố ($k \in \mathbb{N}$).

Với $k \in \mathbb{N}$ thì $k$ có dạng $3t, 3t + 1, 3t + 2 \; (t \in \mathbb{N})$.

- Nếu $k = 3t, t \in \mathbb{N}$ thì $k + 99 = (3t + 99) \mathrel{\vdots} 3$.
- Nếu $k = 3t + 1 \Rightarrow k + 77 = 3t + 78 = 3(t + 26) \mathrel{\vdots} 3$.
- Nếu $k = 3t + 2 \Rightarrow k + 1 = 3t + 3 = 3(t + 1) \mathrel{\vdots} 3$.

Do đó trong $3$ số $k + 1, k + 77, k + 99, k \in \mathbb{N}$ luôn có một số chia hết cho $3$ ($k \in \mathbb{N}$).

Khi đó để $k + 1, k + 77, k + 99, k \in \mathbb{N}$ cùng là số nguyên tố thì phải có một số bằng $3$.

Mà $3 < k + 77 < k + 99$ nên $k + 1 = 3 \Leftrightarrow k = 2$.

Thử lại $k = 2$ thì $k + 1 = 3, k + 77 = 79, k + 99 = 101$ đều là số nguyên tố.

b) $k + 1, k + 3, k + 7, k + 9, k + 13, k + 15 \; (k \in \mathbb{N})$.

Với $k \in \mathbb{N}$ thì $k$ có dạng $5t, 5t + 1, 5t + 2, 5t + 3, 5t + 4 \; (t \in \mathbb{N})$.

Lập luận tương tự phần a) tìm được $k = 4$ thoả mãn bài toán.

c) $n + 1, n + 5, n + 7, n + 13, n + 17, n + 25, n + 37$ đều là số nguyên tố.

Xét phép chia số tự nhiên $n$ cho $7$. Khi đó $n = 7k, n = 7k + 1, n = 7k + 2, n = 7k + 3, n = 7k + 4, n = 7k + 5, n = 7k + 6 \; (k \in \mathbb{N})$.

Lập luận tương tự phần a) tìm được $n = 6$.

*Nhận xét.* Theo đề bài phần a) cho $3$ biểu thức là: $k + 1, k + 77, k + 99$ cùng là số nguyên tố cho nên ta xét phép chia của số tự nhiên $k$ cho $3$. Phần b) có $6$ số (chứa $k$) cùng là số nguyên tố, ta xét $k = 0, 1, 2, 3, 4$ thì có $k = 4$ thỏa mãn. Với $k \ge 5$ ta xét phép chia số tự nhiên $k$ cho $5$. Tương tự trong phần c) bài toán đề bài cho $7$ số cùng là số nguyên tố, cho nên xét phép chia số tự nhiên $n$ cho $7$.

### Bài toán 1.3
Tìm tất cả các số nguyên tố $p$ mà $p^4 + 2$ cũng là số nguyên tố.

**Lời giải.** Xét $p = 2 \Rightarrow p^4 + 2 = 18$ là hợp số (loại).

Xét $p = 3 \Rightarrow p^4 + 2 = 83$ là số nguyên tố.

Xét $p > 3$, $p$ là số nguyên tố thì $p = 3k \pm 1, k \in \mathbb{Z}^+ \Rightarrow p^4$ có dạng $3n + 1, n \in \mathbb{Z}^+$. Suy ra

$$p^4 + 2 = 3n + 1 + 2 = 3(n + 1) \mathrel{\vdots} 3 \text{ và } p^4 + 2 > 3.$$

Do đó $p^4 + 2$ là hợp số.

Vậy $p = 3$ thì $p^4 + 2$ cũng là số nguyên tố.

*Nhận xét.* Bài toán trên có $2$ số đã cho cùng là số nguyên tố, cho nên ta chỉ xét $p = 2$ hoặc $p = 3$. Lời giải dựa vào tính chất với $p = 3k \pm 1, k \in \mathbb{Z}^+$ thì $p^4$ chia cho $3$ dư $1$.

### Bài toán 1.4
Tìm số nguyên tố $p$ sao cho $2p^2 - 3, 2p^2 + 3$ đều là số nguyên tố.

**Lời giải.**
- Với $p = 2$ thì $2p^2 - 3 = 2 \cdot 2^2 - 3 = 5$; $2p^2 + 3 = 2 \cdot 2^2 + 3 = 11$ đều là số nguyên tố.
- Với $p = 3$ thì $2p^2 - 3 = 2 \cdot 3^2 - 3 = 15$ không là số nguyên tố.
- Với $p = 5$ thì $2p^2 - 3 = 2 \cdot 5^2 - 3 = 47$; $2p^2 + 3 = 2 \cdot 5^2 + 3 = 53$ đều là số nguyên tố.
- Xét $p > 5$, $p$ có dạng $p = 5k \pm 1, p = 5k \pm 2$.
  + Với $p = 5k \pm 1 \Rightarrow 2p^2 + 3 = 2(5k \pm 1)^2 + 3 = 50k^2 \pm 20k + 5 \mathrel{\vdots} 5$ và $2p^2 + 3 > 5$. Suy ra $2p^2 + 3$ là hợp số.
  + Với $p = 5k \pm 2 \Rightarrow 2p^2 - 3 = 2(5k \pm 2)^2 - 3 = 50k^2 \pm 40k + 5 \mathrel{\vdots} 5$ và $2p^2 - 3 > 5$. Suy ra $2p^2 - 3$ là hợp số.

Vậy $p = 2, p = 5$ thỏa mãn đề bài.

*Nhận xét.* Trong đề bài có $3$ số nguyên tố là: $p, 2p^2 - 3, 2p^2 + 3$, đồng thời $p \equiv \pm a \pmod m \Rightarrow p^2 \equiv a^2 \pmod m$. Do đó ta xét trường hợp $p$ chia cho $5$.

### Bài toán 1.5
Tìm các số nguyên tố $n$ sao cho $2^n + 7n^2$ cũng là nguyên tố.

**Lời giải.** Với $n = 2$ thì $A = 2^n + 7n^2 = 2^2 + 7 \cdot 2^2 = 32$ là hợp số.

Với $n = 3$ thì $A = 2^3 + 7 \cdot 3^2 = 71$ là số nguyên tố.

Xét $n$ không chia hết cho $3$, $n > 3$, $n$ là số nguyên tố. Khi đó $n = 6k + 1$ hoặc $n = 6k + 5 \; (k \in \mathbb{N})$.

- Với $n = 6k + 1$ thì
  $$A = 2^{6k+1} + 7 \cdot (6k + 1)^2 = 2 \cdot 64^k + 7 \cdot (6k + 1)^2.$$
  Vì $64^k$ chia $3$ dư $1$ nên $2 \cdot 64^k$ chia cho $3$ dư $2$. Lại có $7 \cdot (6k + 1)^2$ chia cho $3$ dư $7$ hay $7 \cdot (6k + 1)^2$ chia cho $3$ dư $1$. Do đó $A = 2 \cdot 64^k + 7 \cdot (6k + 1)^2$ chia hết cho $3$, mà $A > 3$ suy ra $A$ là hợp số.
- Với $n = 6k + 5$ thì
  $$A = 2^{6k+5} + 7 \cdot (6k + 5)^2 = 2^5 \cdot 64^k + 7 \cdot (6k + 5)^2 \Rightarrow A \equiv 2^5 + 7 \cdot 5^2 \equiv 0 \pmod 3.$$
  Do đó $A$ chia hết cho $3$, mà $A > 3$ suy ra $A$ là hợp số.

Vậy $n = 3$ là số nguyên tố cần tìm.

*Nhận xét.* Bài toán có hai số nguyên tố là: $n, 2^n + 7n^2$, tương tự bài toán 1.3 ta xét $n$ chia hết cho $3$. Trong quá trình giải bài toán khi xét $n$ không chia hết cho $3$ ta đưa về việc xét $n = 6k + 1; n = 6k + 5 \; (k \in \mathbb{N})$.

### Bài toán 1.6
Tìm ba số nguyên tố liên tiếp $a, b, c$ sao cho $a^2 + b^2 + c^2$ cũng là số nguyên tố.

**Lời giải.** Ta có mệnh đề: *Một số chính phương hoặc chia hết cho $3$ hoặc chia cho $3$ dư $1$.*

Áp dụng mệnh đề trên, ta xét trường hợp:

Nếu $a, b, c$ đều là các số nguyên tố khác $3$ thì $a, b, c$ đều không chia hết cho $3$. Do đó $a^2, b^2, c^2$ đều chia cho $3$ dư $1$. Suy ra $a^2 + b^2 + c^2$ chia hết cho $3$ và $a^2 + b^2 + c^2 > 3$. Tức là $a^2 + b^2 + c^2$ là hợp số.

Vậy trong ba số nguyên tố $a, b, c$ phải có ít nhất một số bằng $3$. Do vai trò $a, b, c$ như nhau, giả sử $a = 3$. Vì $a, b, c$ là $3$ số nguyên tố liên tiếp nên ta xét các trường hợp:

- Nếu $b = 2, c = 5$ thì $a^2 + b^2 + c^2 = 3^2 + 2^2 + 5^2 = 38$ là hợp số.
- Nếu $b = 5, c = 7$ thì $a^2 + b^2 + c^2 = 3^2 + 5^2 + 7^2 = 83$ là số nguyên tố.

Vậy ba số nguyên tố liên tiếp cần tìm là $3; 5; 7$.

### Bài toán 1.7
Tìm tất cả các số nguyên tố $p, q, r, s$ sao cho $p^s + s^q, q^s + s^r, r^s + s^p$ đều là các số nguyên tố.

**Lời giải.** Ta xét các trường hợp:

**TH1.** Số $s$ là số nguyên tố lẻ suy ra $p = q = r = 2$.

Ta có $2^{2k+1} = 2 \cdot 4^k \equiv 2 \pmod 3$ suy ra $2^s \equiv 2 \pmod 3$.

Nếu $s$ không chia hết cho $3$ thì $s^2 \equiv 1 \pmod 3$. Do đó $2^s + s^2 \mathrel{\vdots} 3$ và $2^s + s^2 > 3$. Suy ra $2^s + s^2$ là hợp số (loại).

Nếu $s$ chia hết cho $3$ thì $s = 3$. Suy ra $2^3 + 3^2 = 17$ là số nguyên tố (chọn).

Vậy bộ $(p, q, r, s)$ là $(2, 2, 2, 3)$ là $1$ bộ số phải tìm.

**TH2.** Số $s$ là số nguyên tố chẵn, khi đó $s = 2$. Suy ra $p, q, r$ là số nguyên tố lẻ.

Nếu $p$ là số không chia hết cho $3$ thì $p^2 \equiv 1 \pmod 3$ và $2^q \equiv 2 \pmod 3$ vì $q$ lẻ. Suy ra $p^2 + 2^q \mathrel{\vdots} 3$, $p^2 + 2^q > 3$ tức là $p^2 + 2^q$ là hợp số (loại).

Do đó $p$ chia hết cho $3$ tức là $p = 3$.

Lập luận tương tự tìm được $q = r = 3$.

Suy ra bộ $(3, 3, 3, 2)$ là bộ số thứ hai phải tìm.

Vậy bộ $(p, q, r, s)$ là $(2, 2, 2, 3), (3, 3, 3, 2)$.

*Nhận xét.* Theo đề bài cả ba biểu thức $p^s + s^q, q^s + s^r, r^s + s^p$ đều chứa lũy thừa của $s$, do đó ta xét $s$ là số lẻ hoặc $s$ là số chẵn. Tương tự dựa vào tính chẵn lẻ ta có bài toán:

### Bài toán 1.8
Tìm $n$ nguyên dương để cả ba số $3n - 4, 4n - 5, 5n - 3$ đều là số nguyên tố.

**Lời giải.** Tổng ba số $(3n - 4) + (4n - 5) + (5n - 3) = 12n - 12$ là số chẵn, nên trong ba số phải có một số chẵn và là số nguyên tố. Suy ra số chẵn đó bằng $2$.

Vì $4n - 5$ là số lẻ, nên ta có các trường hợp:

- **TH1.** $3n - 4 = 2 \Leftrightarrow 3n = 6 \Leftrightarrow n = 2$. Khi đó $3n - 4 = 2, 4n - 5 = 3, 5n - 3 = 7$ đều là số nguyên tố (thỏa mãn).
- **TH2.** $5n - 3 = 2 \Leftrightarrow 5n = 5 \Leftrightarrow n = 1$. Khi đó $3n - 4 = -1, 4n - 5 = -1, 5n - 3 = 2$ (loại).

Vậy $n = 2$ thỏa mãn bài toán.

*Nhận xét.* Trong bài toán trên, lời giải đã dựa vào tính chất: Tổng của ba số nguyên tố đã cho là số chẵn, nên phải có một số bằng $2$.

### Bài toán 1.9
Tìm tất cả các số nguyên tố $p$ và $q$ sao cho $7p + q$ và $pq + 11$ đều là các số nguyên tố.

**Lời giải.** Vì $pq + 11$ là số nguyên tố nên sẽ là số nguyên tố lẻ. Do vậy $pq$ chẵn nên $p$ chẵn hoặc $q$ chẵn. Suy ra $p = 2$ hoặc $q = 2$.

- **TH1.** Với $p = 2$, khi đó theo đề bài $14 + q$ và $2q + 11$ là số nguyên tố.
  + Nếu $q = 2$ thì $2q + 11 = 15$ là hợp số (loại).
  + Nếu $q = 3$ thì $2q + 11 = 17$ và $14 + q = 17$ là số nguyên tố.
  + Nếu $q > 3$ thì $q$ không chia hết cho $3$. Khi đó $q = 3k + 1$ hoặc $q = 3k + 2 \; (k \in \mathbb{N}^*)$.
    * $q = 3k + 1$ thì $14 + q = 14 + 3k + 1 = 3(k + 5)$ là hợp số.
    * $q = 3k + 2$ thì $2q + 11 = 2(3k + 2) + 11 = 3(2k + 5)$ là hợp số.
  Vậy $p = 2; q = 3$ là một đáp số.
- **TH2.** Với $q = 2$. Lập luận tương tự cho ta đáp số $p = 3$.

Vậy cặp $(p, q)$ là: $(2; 3), (3; 2)$.

*Nhận xét.* Lời giải bài toán dựa vào tính chất số nguyên tố lớn hơn $2$ phải là số lẻ, số nguyên tố chẵn là số $2$.

### Bài toán 1.10
Tìm các số nguyên tố bằng tổng của hai số nguyên tố và bằng hiệu của hai số nguyên tố.

**Lời giải.** Gọi số nguyên tố cần tìm là $p$ thỏa mãn $p = a + b = c - d$ với $a, b, c, d$ là các số nguyên tố.

Ta có $p > 2$ nên $p$ là số nguyên tố lẻ. Suy ra $a + b = c - d$ là số lẻ. Do đó $a$ là số nguyên tố chẵn hoặc $b$ là số nguyên tố chẵn.

Do vai trò $a, b$ như nhau, giả sử $b$ là số nguyên tố chẵn. Suy ra $b = 2$. Từ $c - d > 0$ và là số lẻ suy ra $d$ là số nguyên tố chẵn, nên $d = 2$.

Vậy $p = a + 2 = c - 2 \Rightarrow a = p - 2, c = p + 2$.

Xét ba số lẻ liên tiếp $a = p - 2, p, c = p + 2$ sẽ có một số chia hết cho $3$.

Mà $a = p - 2, p, c = p + 2$ là các số nguyên tố.

Suy ra $a = 3, p = 3 + 2 = 5, c = 5 + 2 = 7$.

Vậy số nguyên tố cần tìm là $5$ thỏa mãn $5 = 3 + 2 = 7 - 2$.

*Nhận xét.* Lời giải bài toán trên dựa vào tính chất chẵn lẻ của tổng và hiệu của hai số nguyên tố. Tương tự bài toán trên ta có bài toán sau.

### Bài toán 1.11
Tìm dãy số tự nhiên liên tiếp nhiều số hạng nhất sao cho mỗi số hạng trong dãy là tổng của hai số nguyên tố.

**Lời giải.** Vì mỗi số hạng của dãy là tổng của $2$ số nguyên tố nên mỗi số lẻ trong dãy là tổng của số $2$ và một số là số lẻ.

Giả sử dãy các số lẻ trong dãy tự nhiên là $x_1 = 2 + p$, $x_2 = 2 + p + 2$, $x_3 = 2 + p + 4, \dots$ và $p, p + 2, p + 4, p + 6, \dots$ là các số nguyên tố lẻ liên tiếp.

Với $3$ số lẻ liên tiếp luôn có một số chia hết cho $3$. Suy ra $p$ chia hết cho $3$, $p$ là số nguyên tố, do đó $p = 3$, $p + 2 = 5$, $p + 4 = 7$ (là số nguyên tố), $p + 6 = 9$ (là hợp số).

Vậy dãy số lẻ trong dãy các số tự nhiên thoả mãn chỉ có nhiều nhất $3$ số:
$$x_1 = 2 + 3 = 5, \quad x_2 = 2 + 3 + 2 = 7, \quad x_3 = 2 + 3 + 4 = 9.$$

Lại có $4 = 2 + 2$, $6 = 3 + 3$, $8 = 5 + 3$, $10 = 3 + 7$.

Vậy dãy số tự nhiên liên tiếp có nhiều nhất số hạng thỏa mãn bài toán là: $4, 5, 6, 7, 8, 9, 10$ (gồm có $7$ số).

*Nhận xét.* Lời giải bài toán trên dựa vào tính chất chẵn lẻ của số nguyên tố và dựa vào tính chất ba số lẻ liên tiếp luôn có một số chia hết cho $3$.

## DẠNG 2. CHỨNG MINH MỘT SỐ LÀ SỐ NGUYÊN TỐ HAY HỢP SỐ

### Bài toán 2.1
Cho $p, q$ là hai số nguyên tố lẻ liên tiếp. Chứng minh rằng $\dfrac{p + q}{2}$ là hợp số.

**Lời giải.** Từ $p, q$ là hai số nguyên tố lẻ liên tiếp nên $\dfrac{p + q}{2}$ là số tự nhiên. Do vai trò $p, q$ như nhau, giả sử $p < q \Rightarrow 2p < p + q < 2q \Leftrightarrow p < \dfrac{p + q}{2} < q$. Vậy $\dfrac{p + q}{2}$ là số tự nhiên và nằm giữa $2$ số nguyên tố lẻ liên tiếp.

Suy ra $\dfrac{p + q}{2}$ là hợp số.

*Nhận xét.* Để giải bài toán trên ta đã dựa vào tính chất: *Số tự nhiên nằm giữa hai số nguyên tố lẻ liên tiếp thì phải là hợp số.*

### Bài toán 2.2
Cho $p$ và $8p^2 + 1$ là số nguyên tố. Chứng minh rằng $8p^2 - 1$ cũng là số nguyên tố.

**Lời giải.** Nếu $p = 3k \pm 1 \; (k \in \mathbb{N}^*)$ thì $p^2 = 3t + 1 \; (t \in \mathbb{N}^*)$. Suy ra $8p^2 + 1 = 8(3t + 1) + 1 = 3(8t + 3) \mathrel{\vdots} 3$, $8p^2 + 1 > 3$. Suy ra $8p^2 + 1$ là hợp số (trái giả thiết).

Nếu $p = 3k$, do $p$ là số nguyên tố nên $p = 3$. Với $p = 3$ thì $8p^2 + 1 = 73$, $8p^2 - 1 = 71$ đều là số nguyên tố.

Vậy $8p^2 - 1$ cũng là số nguyên tố.

### Bài toán 2.3
Biết $p$ là số nguyên tố thỏa mãn $p^3 - 6$ và $2p^3 + 5$ là các số nguyên tố. Chứng minh rằng $p^2 + 10$ cũng là số nguyên tố.

**Lời giải.**
- Nếu $p = 7$ khi đó $p^3 - 6 = 337$, $2p^3 + 5 = 691$, $p^2 + 10 = 7^2 + 10 = 59$ đều là các số nguyên tố.
- Nếu $p$ là số nguyên tố khác $7$ thì $p \equiv \pm 1 \pmod 7$, $p \equiv \pm 2 \pmod 7$, $p \equiv \pm 3 \pmod 7 \Rightarrow p^3 \equiv \pm 1 \pmod 7$. Suy ra $p^3$ chia cho $7$ có số dư là $1$ hoặc $6$.
  + Nếu $p^3$ chia cho $7$ dư $1$ thì $2p^3 + 5$ chia hết cho $7$, mà $2p^3 + 5 > 7$ nên $2p^3 + 5$ là hợp số (mâu thuẫn).
  + Nếu $p^3$ chia cho $7$ dư $6$ thì $p^3 - 6$ chia hết cho $7$, mà $p^3 - 6 > 7$ nên $p^3 - 6$ là hợp số (mâu thuẫn).

Vậy $p = 7$ và $p^2 + 10$ là số nguyên tố.

*Nhận xét.* Lời giải bài toán trên dựa vào tính chất: $p$ là số nguyên tố khác $7$ thì $p^3$ chia cho $7$ có số dư là $1$ hoặc $6$.

### Bài toán 2.4
Cho $n$ là số tự nhiên, $n > 2$. Hai số $2^n - 1, 2^n + 1$ có thể đồng thời là hai số nguyên tố không? Có thể đồng thời là hợp số hay không?

**Lời giải.** Ta có mệnh đề: Ba số tự nhiên liên tiếp bao giờ cũng có một số chia hết cho $3$.

Xét ba số tự nhiên liên tiếp $2^n - 1, 2^n, 2^n + 1$ có một số chia hết cho $3$. Mà $2^n$ không chia hết cho $3$ với mọi $n$, do đó trong hai số $2^n - 1, 2^n + 1$ phải có một số chia hết cho $3$.

Với $n > 2$ thì $2^n - 1 > 3, 2^n + 1 > 3$. Suy ra trong hai số $2^n - 1, 2^n + 1$ phải có ít nhất một số là hợp số.

Với $n = 6$ thì hai số $2^n - 1 = 2^6 - 1 = 63$, $2^n + 1 = 2^6 + 1 = 65$ đều là hợp số.

*Nhận xét.* Bài toán trên sử dụng tính chất ba số tự nhiên liên tiếp bao giờ cũng có một số chia hết cho $3$.

### Bài toán 2.5
Cho các số $a, b, c, d \in \mathbb{N}^*$ và thoả mãn $a \cdot b = c \cdot d$. Số $a + b + c + d$ có thể là số nguyên tố không?

**Lời giải.** Ta có với mọi số tự nhiên $d \in \mathbb{N}^*$ ta đều có thể viết được $d = d_1 \cdot d_2$ với $d_1, d_2 \in \mathbb{N}^*$. Từ $a \cdot b = c \cdot d$ ta có các trường hợp:

1. Trong $4$ số $a, b, c, d$ thì hoặc không có số lẻ nào hoặc chỉ có $2$ số lẻ. Khi đó $a + b + c + d$ là số chẵn lớn hơn $2$. Vậy $a + b + c + d$ là hợp số.
2. Một trong $4$ số $a, b, c, d$ là số chẵn còn lại $3$ số lẻ đều. Điều này không xảy ra vì $a \cdot b = c \cdot d$.
3. Trong $4$ số $a, b, c, d$ có $3$ số chẵn và một số lẻ. Chẳng hạn $a, b, c$ chẵn, $d$ là số lẻ. Từ $a \cdot b = c \cdot d$, nên $ab \mathrel{\vdots} d$.
   - Nếu $d$ là số nguyên tố thì $a \mathrel{\vdots} d$ hoặc $b \mathrel{\vdots} d$. Giả sử $b \mathrel{\vdots} d$ thì $b = kd$ suy ra $a \cdot b = a \cdot kd = c \cdot d$ hay $c = ka \; (k \in \mathbb{N}^*)$. Do đó
     $$a + b + c + d = a + kd + ka + d = (k + 1) \cdot (a + d),$$
     suy ra $a + b + c + d$ là hợp số.
   - Nếu $d = d_1 \cdot d_2$, từ $a \cdot b = c \cdot d$ suy ra $a \cdot b = c \cdot d_1 \cdot d_2$. Ta có $a = k_1 d_1, b = k_2 d_2$ (hoặc $a = k_1 d_2, b = k_2 d_1$). Suy ra $a \cdot b = c \cdot d = k_1 k_2 d_1 d_2 = k_1 k_2 d$ do đó $c = k_1 k_2$. Vậy
     $$a + b + c + d = k_1 d_1 + k_2 d_2 + k_1 k_2 + d_1 d_2 = (k_1 + d_2)(k_2 + d_1).$$
     Do $k_1, k_2, d_1, d_2 \in \mathbb{N}^*$ nên $a + b + c + d$ là hợp số.

Vậy $a + b + c + d$ không thể là số nguyên tố.

### Bài toán 2.6
Cho $x, y, z, t$ là các số nguyên dương thỏa mãn: $x^2 + y^2 = z^2 + t^2$. Chứng minh $3x + 5y + 7z + 9t + 40$ không phải là số nguyên tố.

**Lời giải.** Xét $A = (x + 1)(x + 2) + (y + 2)(y + 3) + (z + 3)(z + 4) + (t + 4)(t + 5)$.

Do $x, y, z, t$ là số nguyên dương và $A$ là tổng của tích đôi một các số nguyên liên tiếp nên $A$ là một số chẵn.

Lại có $A = (x^2 + y^2 + z^2 + t^2) + (3x + 5y + 7z + 9t + 40)$.

Vì $x^2 + y^2 = z^2 + t^2$ nên $x^2 + y^2 + z^2 + t^2$ là số chẵn.

Suy ra $3x + 5y + 7z + 9t + 40$ là số chẵn lớn hơn $2$.

Vậy $3x + 5y + 7z + 9t + 40$ không phải là số nguyên tố.

## DẠNG 3. GIẢI PHƯƠNG TRÌNH NGHIỆM NGUYÊN LIÊN QUAN ĐẾN SỐ NGUYÊN TỐ

### Bài toán 3.1
Tìm các cặp số tự nhiên $(x, y)$ biết $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{p}$ ($p$ là số nguyên tố).

**Lời giải.** Ta có $xy \neq 0$, từ giả thiết suy ra $xy = p(x + y) \Leftrightarrow xy - px - py + p^2 = p^2 \Leftrightarrow (x - p)(y - p) = p^2 = p \cdot p$.

Từ giả thiết suy ra $x > p, y > p$. Do đó $x - p > 0, y - p > 0$. Ta có các trường hợp:

- $\begin{cases} x - p = 1 \\ y - p = p^2 \end{cases} \Leftrightarrow \begin{cases} x = p + 1 \\ y = p^2 + p \end{cases}$;
- $\begin{cases} x - p = p^2 \\ y - p = 1 \end{cases} \Leftrightarrow \begin{cases} x = p^2 + p \\ y = p + 1 \end{cases}$;
- $\begin{cases} x - p = p \\ y - p = p \end{cases} \Leftrightarrow \begin{cases} x = 2p \\ y = 2p \end{cases}$.

Vậy các cặp $(x, y)$ là $(p + 1; p^2 + p), (p^2 + p; p + 1), (2p; 2p)$.

*Nhận xét.* Từ đề bài viết phương trình đã cho thành phương trình vế trái là tích hai biểu thức, vế phải là $p^2$. Khi đó $p^2$ chỉ có các ước là: $1, p, p^2$.

### Bài toán 3.2
Tìm các số nguyên tố $p$ sao cho có thể viết $\dfrac{1}{p} = \dfrac{1}{a^2} + \dfrac{1}{b^2}$, với $a, b$ là các số nguyên dương.

**Lời giải.** Từ đề bài có $a^2 b^2 - pa^2 - pb^2 + p^2 = p^2 \Leftrightarrow (a^2 - p)(b^2 - p) = p^2 = pp$.

Từ giả thiết suy ra $a^2 > p, b^2 > p$. Do đó $a^2 - p > 0, b^2 - p > 0$. Ta có các trường hợp:

- $\begin{cases} a^2 - p = 1 \\ b^2 - p = p^2 \end{cases} \Leftrightarrow \begin{cases} a^2 = p + 1 \\ b^2 = p^2 + p \end{cases} \Leftrightarrow \begin{cases} a^2 = p + 1 \\ b^2 = p(p + 1) \end{cases}$ (loại).
- $\begin{cases} a^2 - p = p^2 \\ b^2 - p = 1 \end{cases} \Leftrightarrow \begin{cases} a^2 = p(p + 1) \\ b^2 = p + 1 \end{cases}$ (loại).
- $\begin{cases} a^2 - p = p \\ b^2 - p = p \end{cases} \Leftrightarrow \begin{cases} a^2 = 2p \\ b^2 = 2p \end{cases}$.

Mà $p$ là số nguyên tố, suy ra $p = 2$ (thỏa mãn bài toán).

*Nhận xét.* Để giải bài toán trên dựa vào tính chất: *Tích hai số nguyên liên tiếp không thể là số chính phương.*

### Bài toán 3.3
Tìm tất cả các số nguyên tố $a, b, c$ sao cho: $abc < ab + bc + ca$.

**Lời giải.** Vì $a, b, c$ có vai trò như nhau nên ta có thể giả sử $2 \le a \le b \le c$. Khi đó $abc < ab + bc + ca \le 3bc \Rightarrow abc < 3bc \Rightarrow a < 3 \Rightarrow a = 2$ (vì $a$ nguyên tố).

Với $a = 2$ ta có $2bc < 2b + bc + 2c \Rightarrow bc < 2b + 2c \Leftrightarrow (b - 2)(c - 2) < 4$. (1)

Có $0 \le b - 2 \le c - 2 \Rightarrow b = 2, b = 3$. Nếu $b = 2$, thay vào (1) suy ra $c$ là số nguyên tố bất kỳ. Nếu $b = 3$, thay vào (1) suy ra $c - 2 < 4 \Rightarrow c < 6 \Rightarrow c = 3, c = 5$.

Tóm lại: Ta có các cặp $(a, b, c)$ cần tìm là: $(2; 2; p)$, $(2; 3; 3)$, $(2; 3; 5)$ và các hoán vị của nó.

*Nhận xét.* Dựa vào đề bài thấy vai trò của $a, b, c$ như nhau, từ đó sử dụng phương pháp đánh giá tìm được các giá trị $a, b, c$.

### Bài toán 3.4
Tìm tất cả các số nguyên tố $a, b, c$ thỏa mãn: $(a + 1)(b + 2)(c + 3) = 4abc$. (1)

**Lời giải.** Xét số $c$ trong các trường hợp sau:

**TH1.** Nếu $c = 2$ thì từ (1) có $5(a + 1)(b + 2) = 8ab$. (2)

Vì $(5, 8) = 1$ nên $5$ là ước của số nguyên tố $a$ hoặc số nguyên tố $b$. Suy ra $a = 5$ hoặc $b = 5$.

- Với $a = 5$ thay vào (2) ta được $b = 6$ (loại).
- Với $b = 5$ thay vào (2) ta được $a = 7$ (thỏa mãn).

**TH2.** Nếu $c = 3$ thì từ (1) suy ra $(a + 1)(b + 2) = 2ab \Leftrightarrow ab - 2a - b = 2 \Leftrightarrow (a - 1)(b - 2) = 4 = 1 \cdot 4 = 2 \cdot 2$.

Do $a, b$ đều là số nguyên tố nên $b - 2$ khác $2$ khác $4$. Suy ra $b = 3$ và $a = 5$ (thỏa mãn).

**TH3.** Nếu $c > 3$ thì từ (1) có

$$4abc = (a + 1)(b + 2)(c + 3) < (a + 1)(b + 2) \cdot 2c.$$

Suy ra $2ab < (a + 1)(b + 2) \Leftrightarrow (a - 1)(b - 2) < 4$. Từ đó mỗi thừa số ở vế trái nhỏ hơn $4$, suy ra $a < 5$. Suy ra $a = 2$ hoặc $a = 3$.

- Với $a = 2$, thay vào (1) suy ra $3(b + 2)(c + 3) = 8bc$. Suy ra $3$ là ước của số $b$ hoặc $c$, mà $c > 3$, nên $b = 3$ và $c = 5$ (thỏa mãn).
- Với $a = 3$, thay vào (1) suy ra $(b + 2)(c + 3) = 3bc \Leftrightarrow (b - 1)(2c - 3) = 9 = 1 \cdot 9 = 3 \cdot 3$, mà $2c - 3 > 3$ nên $2c - 3 = 9 \Rightarrow c = 6$ (loại).

Vậy bộ $(a, b, c)$ là $(7; 5; 2), (5; 3; 3), (2; 3; 5)$.

*Nhận xét.* Do vai trò của $a, b, c$ không như nhau, lời giải bài toán trên dựa vào việc xét các trường hợp của $c$. Trong trường hợp $c > 3$, dựa vào phương pháp đánh giá để tìm được các giá trị $a, b, c$.

### Bài toán 3.5
Tìm số nguyên tố $p$ để $\dfrac{p + 1}{2}$ và $\dfrac{p^2 + 1}{2}$ là các số chính phương.

**Lời giải.** Giả sử tồn tại các số nguyên dương $x$ và $y$ sao cho: $\dfrac{p + 1}{2} = x^2$ và $\dfrac{p^2 + 1}{2} = y^2$.

Suy ra $p + 1 = 2x^2$ (1) và $p^2 + 1 = 2y^2$. (2)

Từ (1) và (2) suy ra: $p(p - 1) = 2(y + x)(y - x)$ (3). Do đó $2(y + x)(y - x) \mathrel{\vdots} p$ (4). Mặt khác từ (1) suy ra $p$ là số lẻ và $x > 1$.

Từ (1) ta có $p + 1 = 2x^2 = x^2 + x^2 > x + 1 \Rightarrow p > x$.

Từ (2) suy ra $y > 1$. Do đó $p^2 + 1 = 2y^2 = y^2 + y^2 > y^2 + 1 \Rightarrow p > y$.

Từ (3) suy ra $y > x$ và $0 < y - x < p$. Do đó từ (4) suy ra $y + x \mathrel{\vdots} p$, mà $0 < x + y < 2p$ nên $x + y = p$.

Thay $x + y = p$ vào (3) suy ra $p - 1 = 2(y - x) \Rightarrow y - x = \dfrac{p - 1}{2}$ và $x + y = p$. Suy ra $x = \dfrac{p + 1}{4}, y = \dfrac{3p - 1}{4}$.

Thay $x = \dfrac{p + 1}{4}$ vào (1) ta được $p + 1 = 2 \left(\dfrac{p + 1}{4}\right)^2 \Leftrightarrow p = 7$. Thử lại ta thấy thỏa mãn. Vậy $p = 7$.

*Nhận xét.* Dựa vào đề bài ta lập được hai phương trình nghiệm nguyên, từ đó tìm mối quan hệ của hai phương trình nghiệm nguyên để giải.

### Bài toán 3.6
Tìm các số nguyên tố $p, q$ và số nguyên $x$ thỏa mãn phương trình: $x^5 + px + 3q = 0$.

**Lời giải.** Từ $x^5 + px + 3q = 0 \Leftrightarrow x(x^4 + p) = -3q$. (1)

Do $p, q$ là số nguyên tố, $x^4 + p > 0$ và $x$ là số nguyên nên từ (1) suy ra $x \in \{-1; -3; -q; -3q\}$. Xét các trường hợp:

- Nếu $x = -1$ thì từ (1) suy ra $p + 1 = 3q$.
  + Với $q = 2$ thì $p = 5$ thỏa mãn.
  + Với $q > 2$ thì $p + 1 = 3q$ là số lẻ nên $p$ là số nguyên tố chẵn. Suy ra $p = 2, q = 1$ (loại).
- Nếu $x = -3$ thì từ (1) ta có $p + 81 = q$. Suy ra $q$ là số nguyên tố lẻ, $p$ là số nguyên tố chẵn. Dẫn đến $p = 2, q = 83$ thỏa mãn.
- Nếu $x = -q$ thì từ (1) suy ra $q^4 + p = 3$ (loại).
- Nếu $x = -3q$ thì từ (1) suy ra $81q^4 + p = 1$ (loại).

Vậy bộ $(p, q, x)$ là $(5; 2; -1), (2; 83; -3)$.

### Bài toán 3.7
Tồn tại hay không các số nguyên tố $x, y, z$ thỏa mãn phương trình: $x^2 + y^3 = z^4$?

**Lời giải.** Giả sử tồn tại các số nguyên tố $x, y, z$ thỏa mãn điều kiện $x^2 + y^3 = z^4$. Xét $z$ chẵn thì $z = 2$ khi đó $x^2 + y^3 = 16$.

- Nếu $x = 2 \Rightarrow 4 + y^3 = 16 \Leftrightarrow y^3 = 12$, vô lý.
- Nếu $x \ge 3$ thì $y^3 = 16 - x^2 \le 7$, vô lý.

Vậy $z$ lẻ $\Rightarrow z^4$ lẻ $\Rightarrow x^2$ lẻ $y^3$ chẵn hoặc $x^2$ chẵn và $y^3$ lẻ.

- $y^3$ chẵn $\Rightarrow y = 2$ nên $y^3 = 8$. Vậy $x^2 + 8 = z^4$.
  + Nếu $x = 3 \Rightarrow 9 + 8 = 17 = z^4$ (vô lý).
  + Nếu $x > 3 \Rightarrow x$ chia cho $3$ dư $\pm 1 \Rightarrow x^2$ chia cho $3$ dư $1 \Rightarrow (x^2 + 8) \mathrel{\vdots} 3 \Rightarrow z^4 \mathrel{\vdots} 3$. Suy ra $z = 3 \Rightarrow x^2 + 8 = 81 \Rightarrow x^2 = 73$ (vô lý).
- Nếu $x^2$ chẵn $\Rightarrow x = 2$ nên $x^2 = 4$. Ta có $4 + y^3 = z^4$.
  + Nếu $y \mathrel{\vdots} 3$ thì $y = 3 \Rightarrow 4 + 27 = z^4$ (vô lý).
  + Nếu $y > 3$ thì $y$ chia cho $3$ dư $\pm 1 \Rightarrow y^3$ chia cho $3$ dư $\pm 1$.
    * Với $y^3$ chia cho $3$ dư $1$ thì $z^4$ chia cho $3$ dư $2$ (vô lý).
    * Với $y^3$ chia cho $3$ dư $-1$ thì $z^4$ chia hết cho $3$. Suy ra $z$ chia hết cho $3 \Rightarrow z = 3 \Rightarrow 4 + y^3 = 81$ (loại).

Vậy không tồn tại các số nguyên tố $x, y, z$ thỏa mãn đề bài.

*Nhận xét.* Để giải bài toán trên ta đã xét tính chẵn, lẻ của $z$, đồng thời dựa vào tính chất: Nếu $a$ chia cho $3$ dư $\pm 1$ thì $a^2, a^4$ chia cho $3$ dư $1$.

### Bài toán 3.8
Tìm các số nguyên tố $p_1, p_2, p_3, \dots, p_8$ thỏa mãn phương trình $p_1^2 + p_2^2 + p_3^2 + \dots + p_7^2 = p_8^2$.

**Lời giải.** Ta có mệnh đề *"Mọi số tự nhiên lẻ khi bình phương đều chia cho $8$ dư $1$"*. Thật vậy: xét số tự nhiên lẻ $a = 2b + 1 \Rightarrow a^2 = 4b(b + 1) + 1$, với $b$ là số tự nhiên có $b(b + 1)$ chia hết cho $2$. Suy ra $a^2$ chia cho $8$ dư $1$.

Áp dụng điều trên ta có $p_8$ là số lẻ nên $p_1^2 + p_2^2 + p_3^2 + \dots + p_7^2 = p_8^2$ chia cho $8$ dư $1$.

Do $p_8$ là số lẻ. Suy ra $7$ số $p_1, p_2, p_3, p_4, p_5, p_6, p_7$ có một số lẻ số lẻ. Ta xét các trường hợp:

- Có $7$ số lẻ. Suy ra $p_1^2 + p_2^2 + p_3^2 + \dots + p_7^2 \equiv 7 \cdot 1 \pmod 8 \Rightarrow p_8^2 \equiv 7 \pmod 8$ (vô lý).
- Có $5$ số lẻ và $2$ số chẵn. Suy ra $p_1^2 + p_2^2 + p_3^2 + \dots + p_7^2 \equiv 5 \cdot 1 + 2 \cdot 2^2 \pmod 8 \Rightarrow p_8^2 \equiv 5 \pmod 8$ (vô lý).
- Có $3$ số lẻ và $4$ số chẵn. Suy ra $p_1^2 + p_2^2 + p_3^2 + \dots + p_7^2 \equiv 3 \cdot 1 + 4 \cdot 2^2 \pmod 8 \Rightarrow p_8^2 \equiv 3 \pmod 8$ (vô lý).
- Có $1$ số lẻ và $6$ số chẵn. Gọi số lẻ trong $7$ số $p_1, p_2, p_3, p_4, p_5, p_6, p_7$ là $x$, đặt $p_8 = y$. Ta có $x^2 + 6 \cdot 2^2 = y^2 \Leftrightarrow y^2 - x^2 = 24 \Leftrightarrow (y + x)(y - x) = 24$.

Có $x, y$ đều là số lẻ, $y + x$ và $y - x$ cùng chẵn, $y + x > y - x > 0$. Ta có các trường hợp:

$$\begin{cases} y - x = 2 \\ y + x = 12 \end{cases} \Rightarrow \begin{cases} y = 7 \\ x = 5 \end{cases} \text{ (chọn)}, \qquad \begin{cases} y - x = 4 \\ y + x = 6 \end{cases} \Rightarrow \begin{cases} y = 5 \\ x = 1 \end{cases} \text{ (loại)}.$$

Vậy các bộ $(p_1, p_2, p_3, p_4, p_5, p_6, p_7, p_8)$ là $(5, 2, 2, 2, 2, 2, 2, 7)$ và các hoán vị của $p_1, p_2, p_3, p_4, p_5, p_6, p_7$.

*Nhận xét.* Bài toán có $8$ số nguyên tố nên vận dụng tính chất *"Mọi số tự nhiên lẻ khi bình phương đều chia cho $8$ dư $1$"*.

## MỘT SỐ BÀI TOÁN TƯƠNG TỰ

1. Tìm một số có $4$ chữ số thoả mãn các tính chất sau:
   - Tổng các chữ số của số đó bằng $26$.
   - Ba chữ số cuối có dạng $\overline{aba}$ và là số nguyên tố.
2. Cho $n$ số tự nhiên có tổng bằng $2011$ và tất cả $n$ số đó đều là hợp số. Tìm giá trị lớn nhất của $n$.
3. Cho $p$ là số nguyên tố. Tìm số tự nhiên $n$ khác $0$ nhỏ nhất thỏa mãn: nếu $n$ chia hết cho $p - 1$ thì $n$ cũng chia hết cho $p$.
4. Cho các số tự nhiên $a, b, c$ khác $0$ sao cho $p = b^c + a$, $q = a^b + c$, $r = c^a + b$ là các số nguyên tố. Chứng minh trong ba số $p, q, r$ phải có $2$ số bằng nhau.
5. Ba số dương $a, b, c$ đôi một khác nhau và thoả mãn đồng thời các điều kiện: i) $a$ là ước của $b + c + bc$; ii) $b$ là ước của $a + c + ac$; iii) $c$ là ước của $a + b + ab$. Chứng minh rằng $a, b, c$ không thể đồng thời là các số nguyên tố.
6. Tìm tất cả các số nguyên tố có $3$ chữ số sao cho nếu ta thay đổi vị trí của các chữ số theo thứ tự bất kỳ ta vẫn thu được những số nguyên tố.
7. Cho $p \ge 5$ thoả mãn $p$ và $2p + 1$ là các số nguyên tố. Chứng minh rằng $4p + 1$ là hợp số.
8. Tìm số nguyên tố $p$ để $4p + 1$ là số chính phương.
9. Gọi $p$ là số nguyên tố, $x, y$ là các số nguyên dương với $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{p}$. Tìm tất cả các số $p$ để $x$ hoặc $y$ là số chính phương.
10. Tìm tất cả các số nguyên tố $p$ có dạng $p = a^2 + b^2 + c^2$, với $a, b, c$ là các số nguyên dương sao cho $a^4 + b^4 + c^4$ chia hết cho $p$.
