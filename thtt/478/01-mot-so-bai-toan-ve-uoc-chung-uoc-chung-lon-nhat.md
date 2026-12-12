---
layout: thtt_article
title: "Một số bài toán về ước chung, ước chung lớn nhất trong tập hợp số tự nhiên"
slug: mot-so-bai-toan-ve-uoc-chung-uoc-chung-lon-nhat
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Q. Hồng Bàng, TP. Hải Phòng)"
issue: 478
month: "04"
year: 2017
magazine_pages: "1–5, tiếp tr. 9"
pages: [3, 4, 5, 6, 7, 11]
lang: vi
permalink: /thtt/478/mot-so-bai-toan-ve-uoc-chung-uoc-chung-lon-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Với 4 bài toán cơ bản ta có 4 dạng toán về ƯC, ƯCLN của các số tự nhiên.

## Dạng 1. Một số bài toán tìm ƯC, ƯCLN

**Bài toán 1.1.** *Cho phép chia có dư $a = bq + r$. Chứng minh $(a, b) = (b, r)$ (kí hiệu $(a, b)$ là $\text{ƯCLN}(a, b)$).*

**Lời giải.** Gọi $d \in \text{ƯC}(a, b) \Rightarrow \begin{cases} a \vdots d \\ b \vdots d \end{cases} \Rightarrow \begin{cases} bq + r \vdots d \\ bq \vdots d \end{cases} \Rightarrow r \vdots d \Rightarrow d \in \text{ƯC}(b, r)$. Ngược lại, $d' \in \text{ƯC}(b, r) \Rightarrow bq + r \vdots d' \Rightarrow a \vdots d' \Rightarrow d' \in \text{ƯC}(a, b)$. Vậy $\text{ƯC}(a, b) = \text{ƯC}(b, r)$ nên $(a, b) = (b, r)$.

**Bài toán 1.2.** *a) Tìm $(187231, 165148)$. b) Tìm $(\underbrace{111\dots 1}_{100\text{ số }1}, \underbrace{111\dots 1}_{8\text{ số }1})$.*

**Lời giải.**
a) Áp dụng thuật toán Euclid $(a, b) = (bq + r, b) = (b, r)$:
$$(187231, 165148) = (165148, 22083) = (22083, 10567) = (10567, 949) = (949, 128) = (128, 53) = (53, 22) = (22, 9) = (9, 4) = (4, 1) = 1.$$
b) Vì $100 = 8 \cdot 12 + 4$ nên $(\underbrace{111\dots 1}_{100\text{ số }1}, \underbrace{111\dots 1}_{8\text{ số }1}) = (\underbrace{111\dots 1}_{8\text{ số }1}, 1111) = 1111$.

**Bài toán 1.3.** *a) Tìm ƯCLN của tất cả các số tự nhiên có 9 chữ số gồm các chữ số từ 1 đến 9. b) Tìm ƯCLN của tất cả các số tự nhiên có 6 chữ số gồm các chữ số từ 1 đến 6.*

**Lời giải.**
a) Hiệu $123456798 - 123456789 = 9$ nên ƯCLN thuộc $\{1; 3; 9\}$. Tổng các chữ số bằng $45 \vdots 9$, nên mọi số đều chia hết cho $9$. Vậy ƯCLN bằng $9$.
b) Hiệu $123465 - 123456 = 9$ nên ƯCLN thuộc $\{1; 3; 9\}$. Tổng các chữ số bằng $21 \vdots 3$, mà $123456 \not\vdots 9$. Vậy ƯCLN bằng $3$.

**Bài toán 1.4.** *Cho $a = 2^n + 3^n$, $b = 2^{n+1} + 3^{n+1}$, $c = 2^{n+2} + 3^{n+2}$. a) Chứng minh $a$ và $b$ nguyên tố cùng nhau; b) Tìm $\text{ƯCLN}(a, c)$.*

**Lời giải.**
a) Gọi $d = (a, b) \Rightarrow b - 2a = 3^n \vdots d$ và $a = 2^n + 3^n \vdots d \Rightarrow d \in \text{ƯC}(2^n, 3^n) = \{1\} \Rightarrow d = 1$.
b) Gọi $k = (a, c) \Rightarrow c - 4a = 5 \cdot 3^n \vdots k$. Mà $a = 2^n + 3^n \not\vdots 3$ nên $k \mid 5 \Rightarrow k \in \{1; 5\}$.

**Bài toán 1.5.** *Chứng minh trong 6 số tự nhiên liên tiếp khác 0: a) không có 2 số nào có ƯC $\ge 6$; b) có ít nhất 1 số nguyên tố cùng nhau với 5 số còn lại.*

**Lời giải.**
a) Nếu 2 số là $mk_1 > mk_2$ thì $0 < m(k_1 - k_2) \le 5 \Rightarrow m \le 5$.
b) Các ước nguyên tố chung có thể có là $2, 3, 5$. Trong 6 số liên tiếp có 3 số lẻ và 3 số chẵn; nhiều nhất 1 số lẻ chia hết cho 3 và nhiều nhất 1 số lẻ chia hết cho 5. Vậy còn ít nhất 1 số lẻ nguyên tố cùng nhau với cả 5 số còn lại.

**Bài toán 1.6.** *Tổng của 30 số tự nhiên khác 0 nhỏ hơn 1994. Gọi $d$ là ƯCLN của các số đó. Tìm giá trị lớn nhất của $d$.*

**Lời giải.** Đặt $a_i = k_i d$ ($k_i \ge 1$). Khi đó $1994 > d(k_1 + \dots + k_{30}) \ge 30d \Rightarrow d < 1994/30 \Rightarrow d \le 66$. Đạt $d_{\max} = 66$ khi $a_1 = \dots = a_{30} = 66$.

## Dạng 2. Vận dụng ƯCLN để tìm các số

**Bài toán 2.1.** *Chứng minh nếu $\text{ƯCLN}(a, b) = d$ thì $a = da', b = db'$ với $(a', b') = 1$.*

**Lời giải.** Nếu $(a', b') = d' > 1$ thì $dd' > d$ là ước chung của $a, b$, mâu thuẫn.

**Bài toán 2.2.** *Tìm 2 số tự nhiên biết tổng bằng 192 và ƯCLN bằng 24.*

**Lời giải.** Đặt $a = 24a', b = 24b'$ với $(a', b') = 1$ và $a' < b'$. Từ $a' + b' = 8$ suy ra $(a'; b') \in \{(1; 7), (3; 5)\}$, nên $(a; b) \in \{(24; 168), (72; 120)\}$.

**Bài toán 2.3.** *Tìm 2 số tự nhiên biết tích bằng 13500 và ƯCLN bằng 15.*

**Lời giải.** Đặt $a = 15a', b = 15b'$ ($(a', b') = 1,\ a' < b'$), suy ra $a'b' = 60$. Các cặp $(a'; b')$ là $(1; 60), (3; 20), (4; 15), (5; 12)$, cho $(a; b) \in \{(15; 900), (45; 300), (60; 225), (75; 180)\}$.

**Bài toán 2.4.** *a) Tìm $\text{ƯCLN}(7n + 3, 8n - 1)$ ($n \in \mathbb{N}^*$). b) Khi nào hai số đó nguyên tố cùng nhau? Tìm $n$ với $30 < n < 90$ để chúng nguyên tố cùng nhau.*

**Lời giải.**
a) $d \mid 8(7n + 3) - 7(8n - 1) = 31 \Rightarrow d \in \{1; 31\}$.
b) $d = 31 \Leftrightarrow 8n - 1 - (7n + 3) = n - 4 \vdots 31 \Leftrightarrow n = 31k + 4$. Do đó $(7n + 3, 8n - 1) = 1 \Leftrightarrow n \neq 31k + 4$. Với $30 < n < 90$, cần $n \neq 35$ và $n \neq 66$.

**Bài toán 2.5.** *Tìm 5 số có 2 chữ số khác nhau trong dãy tính $(** + ** + **) : ** = **$, biết trong ba số hạng trong ngoặc có một số là BCNN của hai số kia, và số chia là số nguyên tố đồng thời là ƯCLN của hai số nói trên.*

**Lời giải.** Đặt số chia là số nguyên tố $p$ ($11 \le p < 100$); ba số trong ngoặc là $pmn, pm, pn$ với $(m, n) = 1$ và $mn \ge 6$. Vì $pmn < 100$ nên $6p < 100 \Rightarrow p \in \{11; 13\}$.
- Nếu $p = 11 \Rightarrow mn < 10 \Rightarrow mn = 6 \Rightarrow m + n = 5 \Rightarrow$ thương $= mn + m + n = 11 = p$ (loại vì trùng nhau).
- Nếu $p = 13 \Rightarrow mn < 8 \Rightarrow mn = 6 \Rightarrow$ thương $= 11$.

Vậy 5 số cần tìm là $78, 39, 26, 13$ và $11$.

## Dạng 3. Số lượng các ước của các số tự nhiên

**Bài toán 3.1.** *Cho $N = a^x b^y c^z \dots$ ($a, b, c, \dots$ là các số nguyên tố đôi một khác nhau; $x, y, z, \dots \in \mathbb{N}^*$). Chứng minh số ước của $N$ là $(x + 1)(y + 1)(z + 1)\dots$*

**Bài toán 3.2.** *Tìm số tự nhiên nhỏ nhất có: a) 9 ước số; b) 12 ước số.*

**Lời giải.** a) $9 = 3 \cdot 3 \Rightarrow N = 2^2 \cdot 3^2 = 36$. b) Xét các dạng $2^2 \cdot 3 \cdot 5 = 60$, $2^3 \cdot 3^2 = 72$, $2^5 \cdot 3 = 96$, $2^{11} = 2048$. Nhỏ nhất là $60$.

**Bài toán 3.3.** *Cho $n = p^x q^y$ ($p, q$ nguyên tố khác nhau). Biết $n^2$ có 15 ước số. Hỏi $n^3$ có bao nhiêu ước số?*

**Lời giải.** $(2x + 1)(2y + 1) = 15 \Rightarrow (x, y) = (2, 1)$ (giả sử $x \ge y$). Khi đó $n^3 = p^6 q^3$ có $(6 + 1)(3 + 1) = 28$ ước số.

**Bài toán 3.4.** *Với $n = p^x q^y$ như trên ($n^2$ có 15 ước số), tìm số ước của $n^{2017}$ và hỏi có tồn tại $k \in \mathbb{N}^*$ để $n^k$ có 2000 ước không?*

**Lời giải.** $n^{2017} = p^{4034} q^{2017}$ có $4035 \cdot 2018 = 8\,142\,630$ ước số. Nếu $n^k$ có 2000 ước thì $(2k + 1)(k + 1) = 2000 \Leftrightarrow (4k + 3)^2 = 16001$, không phải số chính phương, nên không tồn tại $k$.

**Bài toán 3.5.** *Tìm số tự nhiên khác 0 nhỏ hơn 60 có nhiều ước số nhất.*

**Lời giải.** Xét số thừa số nguyên tố (1, 2, 3 thừa số; không có 4 thừa số vì $2\cdot 3\cdot 5\cdot 7 > 60$), số ước lớn nhất là 10, đạt tại $N = 2^4 \cdot 3 = 48$.

## Dạng 4. Mối liên quan giữa ƯCLN và BCNN

**Bài toán 4.1.** *Chứng minh $a \cdot b = (a, b) \cdot [a, b]$.*

**Bài toán 4.2.** *a) Tìm $\text{ƯCLN}(75\,125\,232, 175\,429\,800) = 412\,776$. b) Tìm $\text{BCNN}(75\,125\,232, 175\,429\,800) = 31\,928\,223\,600$.*

**Bài toán 4.3.** *Cho $A = 118932, B = 157993, C = 38743$. a) $\text{ƯCLN}(A, B) = 583 \Rightarrow \text{ƯCLN}(A, B, C) = 53$. b) $\text{BCNN}(A, B) = 32\,230\,572 \Rightarrow \text{BCNN}(A, B, C) = 23\,560\,548\,132$.*

**Bài toán 4.4.** *Cho $a = 123456789, b = 987654321$. Chứng minh: a) $(a, b) = 9$; b) $[a, b]$ chia cho 11 dư 4.*

**Lời giải.** a) $b = 8a + 9 \Rightarrow (a, b) = (a, 9) = 9$. b) $[a, b] = \frac{a}{9}b = 13717421 \cdot b \equiv 3 \cdot 5 = 15 \equiv 4 \pmod{11}$.

**Bài toán 4.5.** *Tìm 2 số tự nhiên $a, b$ ($a \le b$) biết:*
- a) $ab = 51840$ và $[a, b] = 2160$: suy ra $(a, b) = 24$, $a'b' = 90 \Rightarrow (a; b) \in \{(24; 2160), (48; 1080), (120; 432), (216; 240)\}$.
- b) $[a, b] - (a, b) = 18$: đặt $d = (a, b)$ được $d(a'b' - 1) = 18 \Rightarrow$ 7 cặp $(a; b)$ (với $a \ge b$): $(19; 1), (20; 2), (10; 4), (21; 3), (24; 6), (27; 9), (36; 18)$.
- c) $(a, b) = 10$ và $[a, b] = 900$: suy ra $a'b' = 90 \Rightarrow (a; b) \in \{(10; 900), (20; 450), (50; 180), (90; 100)\}$.

**Bài toán 4.6.** *Tìm 2 số tự nhiên có ƯCLN bằng 12, biết hai số ấy, ƯCLN và BCNN là 4 số khác nhau đều có 2 chữ số.*

**Lời giải.** Đặt $a = 12a', b = 12b'$ với $1 < a' < b'$, $(a', b') = 1$ và $12a'b' < 100 \Rightarrow a'b' \le 8$. Suy ra $a' = 2,\ b' = 3$, nên $(a; b) = (24; 36)$.

**Bài toán 4.7.** *Đến năm 1984 tuổi của một thầy giáo và năm sinh của ông có tỉ số giữa BCNN và ƯCLN là 63. Tính xem thầy giáo sinh năm nào.*

**Lời giải.** Gọi năm sinh là $a$, tuổi là $b$ ($a + b = 1984,\ a > b$). Đặt $d = (a, b)$, $a = da_1, b = db_1$ với $(a_1, b_1) = 1$, ta có $a_1b_1 = 63$ và $d(a_1 + b_1) = 1984$. Thử các cặp $(a_1, b_1) \in \{(9, 7), (21, 3), (63, 1)\}$ chỉ có $(63, 1)$ cho $d = 31,\ a = 1953,\ b = 31$. Vậy thầy giáo sinh năm 1953.

## Bài tập

1. Tìm các số tự nhiên $n$ để các số sau nguyên tố cùng nhau: a) $4n + 3$ và $2n + 3$; b) $7n + 13$ và $2n + 4$; c) $9n + 24$ và $3n + 4$; d) $18n + 3$ và $21n + 7$.
2. Cho $a = 11994, b = 153923, c = 129935$. Tìm $\text{ƯCLN}(a, b, c)$ và $\text{BCNN}(a, b, c)$.
3. Tổng của 4 số tự nhiên bằng 402. ƯCLN của chúng có giá trị lớn nhất bằng bao nhiêu?
4. Tổng của 5 số tự nhiên bằng 352. ƯCLN của chúng có giá trị lớn nhất bằng bao nhiêu?
5. Chứng minh số $1994! - 1$ có mọi ước nguyên tố lớn hơn 1994.
6. Tìm $x \in \mathbb{N}$ biết trong ba số $36, 45, x$ bất cứ số nào cũng là ước của tích hai số kia.
7. Số $N$ có dạng $p^x q^y r^z$ ($p, q, r$ nguyên tố; $x, y, z \in \mathbb{N}^*$) với $pq - r = 3$ và $pr - q = 9$. Biết các số $\frac{N}{p}, \frac{N}{q}, \frac{N}{r}$ có số ước ít hơn số ước của $N$ lần lượt là $20, 12$ và $15$. Tìm $N$.
