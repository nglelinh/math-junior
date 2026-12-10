---
layout: thtt_article
title: "Một số bài toán về ước chung, ước chung lớn nhất trong tập hợp số tự nhiên"
slug: "01-mot-so-bai-toan-ve-uoc-chung-uoc-chung-lon-nhat"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chính (GV THCS Hồng Bàng, Q. Hồng Bàng, TP. Hải Phòng)"
issue: 478
month: 4
year: 2017
magazine_pages: "1–5, 9"
lang: vi
permalink: /thtt/478/01-mot-so-bai-toan-ve-uoc-chung-uoc-chung-lon-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Với $4$ bài toán cơ bản ta có $4$ dạng toán về ƯC, ƯCLN của các số tự nhiên.

### Dạng 1. Một số bài toán tìm ƯC, ƯCLN

**Bài toán 1.1.** *Cho phép chia có dư $a = bq + r$. Chứng minh $(a, b) = (b, r)$ (kí hiệu $(a, b)$ là $\text{ƯCLN}(a, b)$).*

**Lời giải.** Gọi $d \in \text{ƯC}(a, b) \Rightarrow \begin{cases} a \vdots d \\ b \vdots d \end{cases} \Rightarrow \begin{cases} bq + r \vdots d \\ bq \vdots d \end{cases} \Rightarrow r \vdots d$.

Từ $r \vdots d, b \vdots d$, nên $d \in \text{ƯC}(b, r)$. Do đó mọi $\text{ƯC}(a, b)$ cũng là $\text{ƯC}(b, r)$ $(1)$.

Gọi $d' \in \text{ƯC}(b, r) \Rightarrow \begin{cases} b \vdots d' \\ r \vdots d' \end{cases} \Rightarrow \begin{cases} bq \vdots d' \\ r \vdots d' \end{cases} \Rightarrow bq + r \vdots d'$.

Do đó $a = bq + r \vdots d', b \vdots d'$. Suy ra $d' \in \text{ƯC}(a, b)$. Suy ra mọi $\text{ƯC}(b, r)$ cũng là $\text{ƯC}(a, b)$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $(a, b) = (b, r)$.

*Nhận xét.* Vận dụng bài toán 1.1 ta có thể giải các bài toán sau.

**Bài toán 1.2.** a) *Tìm $(187231, 165148)$.*  
b) *Tìm $\left(\underbrace{111\ldots 1}_{100 \text{ số } 1}, \underbrace{111\ldots 1}_{8 \text{ số } 1}\right)$.*

**Lời giải.** a) Áp dụng $(a, b) = (bq + r, b) = (b, r)$ ta có:
$$\begin{aligned}
(187231, 165148) &= (165148 \cdot 1 + 22083, 165148) = (165148, 22083) \\
&= (22083 \cdot 7 + 10567, 22083) = (22083, 10567) \\
&= (10567 \cdot 2 + 949, 10567) = (10567, 949) \\
&= (949 \cdot 11 + 128, 949) = (949, 128) \\
&= (128 \cdot 7 + 53, 128) = (128, 53) \\
&= (53 \cdot 2 + 22, 53) = (53, 22) \\
&= (22 \cdot 2 + 9, 22) = (22, 9) \\
&= (9 \cdot 2 + 4, 9) = (9, 4) = (4 \cdot 2 + 1, 4) = (4, 1) = 1.
\end{aligned}$$

b) Có $100 = 8 \cdot 12 + 4$. Đặt $a = 111\ldots 1$ ($100$ chữ số $1$); $b = 111\ldots 1$ ($8$ chữ số $1$). Suy ra
$$(a, b) = \left(\underbrace{111\ldots 1}_{100 \text{ số } 1}, \underbrace{111\ldots 1}_{8 \text{ số } 1}\right) = \left(\underbrace{111\ldots 1}_{8 \text{ số } 1}, 1111\right) = 1111.$$
Suy ra $(a, b) = 1111$.

**Bài toán 1.3.** a) *Tìm ƯCLN của tất cả các số tự nhiên có $9$ chữ số gồm các chữ số từ $1$ đến $9$.*  
b) *Tìm ƯCLN của tất cả các số tự nhiên có $6$ chữ số gồm các chữ số từ $1$ đến $6$.*

**Lời giải.** a) Hiệu hai số $123456798 - 123456789 = 9$. Do đó ƯCLN của các số phải tìm thuộc $\{1; 3; 9\}$. Lại có $1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 = 45 \vdots 9$. Do đó các số đã cho đều chia hết cho $9$. Vậy ƯCLN của tất cả các số bằng $9$.

b) Hiệu hai số $123465 - 123456 = 9$. Do đó ƯCLN của các số phải tìm thuộc $\{1; 3; 9\}$. Lại có $1 + 2 + 3 + 4 + 5 + 6 = 21 \vdots 3$, do đó các số đã cho đều chia hết cho $3$. Mặt khác số $123456 \not\vdots 9$, vậy ƯCLN của tất cả các số bằng $3$.

**Bài toán 1.4.** *Cho $a = 2^n + 3^n$; $b = 2^{n+1} + 3^{n+1}$; $c = 2^{n+2} + 3^{n+2}$.*  
a) *Chứng minh rằng $a$ và $b$ nguyên tố cùng nhau;*  
b) *Tìm $\text{ƯCLN}(a, c)$.*

**Lời giải.** a) Gọi $(a, b) = d \Rightarrow \begin{cases} a \vdots d \\ b \vdots d \end{cases} \Rightarrow \begin{cases} 2a = 2^{n+1} + 2 \cdot 3^n \vdots d \\ b = 2^{n+1} + 3 \cdot 3^n \vdots d \end{cases}$
$$\Rightarrow b - 2a = 3^n \vdots d, \text{ mà } a = 2^n + 3^n \vdots d \Rightarrow d \in \text{ƯC}(3^n, 2^n + 3^n) = \text{ƯC}(2^n, 3^n) = 1 \Rightarrow d = 1.$$
Vậy $a$ và $b$ nguyên tố cùng nhau.

b) Gọi $(a, c) = k \Rightarrow \begin{cases} a \vdots k \\ c \vdots k \end{cases} \Rightarrow \begin{cases} 4a = 2^{n+2} + 4 \cdot 3^n \vdots k \\ c = 2^{n+2} + 9 \cdot 3^n \vdots k \end{cases} \Rightarrow c - 4a = 5 \cdot 3^n \vdots k$, mà $a = 2^n + 3^n$ không chia hết cho $3$ với mọi $n \Rightarrow k$ là ước của $5 \Rightarrow k = 1$ hoặc $k = 5$.

**Bài toán 1.5.** *Chứng minh trong $6$ số tự nhiên liên tiếp khác $0$:*  
a) *Không có $2$ số nào trong $6$ số ấy có ƯC là số lớn hơn hoặc bằng $6$;*  
b) *Có ít nhất $1$ số nguyên tố cùng nhau với $5$ số còn lại.*

**Lời giải.** a) Xét $2$ trong $6$ số tự nhiên liên tiếp có ƯC là $m$. Gọi $2$ số đó là $mk_1, mk_2$ ($k_1, k_2 \in \mathbb{N}^*, k_1 > k_2$).

Ta có $0 < mk_1 - mk_2 = m(k_1 - k_2) \le 5 \quad (1)$.

Do $k_1 - k_2 \ge 1$ nên nếu $m \ge 6$ thì $m(k_1 - k_2) \ge 6 \quad (2)$.

Khi đó $(1)$ và $(2)$ mâu thuẫn với nhau. Do đó không có $2$ số tự nhiên nào trong $6$ số mà có ƯC lớn hơn hoặc bằng $6$.

b) Từ $(1)$ suy ra $2$ trong $6$ số tự nhiên liên tiếp đã cho có ƯC là các số nguyên tố: $2$, $3$ hoặc $5$. Mặt khác trong $6$ số tự nhiên liên tiếp có $3$ số lẻ, $3$ số chẵn.
- Những số chẵn có ƯC là $2$.
- Những số có ƯC là $3$ nhiều nhất là $2$ số trong đó có $1$ số chẵn, $1$ số lẻ.
- Những số có ƯC là $5$ nhiều nhất là $2$ số trong đó có $1$ số chẵn, $1$ số lẻ.

Trong cả ba trường hợp trên có nhiều nhất là $2$ số lẻ, mỗi số có ƯC với $1$ số khác (ƯC khác $1$). Từ đó có ít nhất $1$ số nguyên tố cùng nhau với $5$ số còn lại.

**Bài toán 1.6.** *Tổng của $30$ số tự nhiên khác $0$ nhỏ hơn $1994$. Gọi $d$ là ƯCLN của các số đó. Tìm giá trị lớn nhất của $d$.*

**Lời giải.** Gọi $30$ số tự nhiên là $a_1, a_2, a_3, \ldots, a_{30}$ (với $a_i \ne 0$); $d = \text{ƯCLN}(a_1, a_2, a_3, \ldots, a_{30})$.

Suy ra $a_1 = k_1 d, a_2 = k_2 d, \ldots, a_{30} = k_{30} d$. Do đó
$$1994 > a_1 + a_2 + \ldots + a_{30} = d(k_1 + k_2 + \ldots + k_{30}).$$
Đặt $k_1 + k_2 + \ldots + k_{30} = k$, suy ra $1994 > dk$. Ta có $k \ge 30 \Rightarrow 1994 > dk \ge 30d \Rightarrow d < 1994 : 30$. Suy ra $d \le 66$. Vậy $d$ lớn nhất là $66$, khi $a_1 = a_2 = \ldots = a_{30} = 66$.

---

### Dạng 2. Vận dụng ƯCLN để tìm các số

**Bài toán 2.1.** *Chứng minh nếu $\text{ƯCLN}(a, b) = d$ thì $a = da', b = db'$ với $\text{ƯCLN}(a', b') = 1$.*

**Lời giải.** Giả sử $\text{ƯCLN}(a', b') = d' \ne 1$. Suy ra $a' = d' a_1, b' = d' b_1$. Suy ra $a = da' = dd' a_1$, $b = db' = dd' b_1$. Do đó $dd'$ là $\text{ƯC}(a, b)$. Mà $dd' > d$ nên $d$ không là $\text{ƯCLN}(a, b)$. Vậy $(a', b') = 1$.

*Nhận xét.* Vận dụng bài toán 2.1 ta có thể giải các bài toán sau.

**Bài toán 2.2.** *Tìm $2$ số tự nhiên biết tổng của chúng bằng $192$ và ƯCLN của chúng là $24$.*

**Lời giải.** Gọi $2$ số cần tìm là $a, b$ ($a, b \in \mathbb{N}^*$). Ta có $a + b = 192$, $\text{ƯCLN}(a, b) = 24 \Rightarrow a = 24a', b = 24b', (a', b') = 1$.

Từ $a + b = 192 \Rightarrow 24a' + 24b' = 192 \Rightarrow a' + b' = 8$. Do vai trò $a, b$ như nhau, giả sử $a < b$ (do đó $a' < b'$). Ta có các trường hợp:
- $\begin{cases} a' = 1 \\ b' = 7 \end{cases} \Rightarrow \begin{cases} a = 24 \\ b = 168 \end{cases}$.
- $\begin{cases} a' = 3 \\ b' = 5 \end{cases} \Rightarrow \begin{cases} a = 72 \\ b = 120 \end{cases}$.

Vậy các cặp số cần tìm là $(24; 168), (72; 120)$.

**Bài toán 2.3.** *Tìm $2$ số tự nhiên biết tích của chúng bằng $13500$ và ƯCLN của chúng là $15$.*

**Lời giải.** Gọi $2$ số cần tìm là $a, b$ ($a, b \in \mathbb{N}^*$). Ta có $ab = 13500$, $\text{ƯCLN}(a, b) = 15 \Rightarrow a = 15a', b = 15b', (a', b') = 1$.

Từ $ab = 13500 \Rightarrow 15a' \cdot 15b' = 13500 \Rightarrow a'b' = 60$. Có $a'b' = 60 = 1 \cdot 60 = 3 \cdot 20 = 4 \cdot 15 = 5 \cdot 12$. Do vai trò $a, b$ như nhau, giả sử $a < b$ (do đó $a' < b'$). Ta có các cặp $(a; b)$ là: $(15; 900)$, $(45; 300)$, $(60; 225)$, $(75; 180)$.

**Bài toán 2.4.** a) *Tìm $\text{ƯCLN}(7n + 3, 8n - 1), n \in \mathbb{N}^*$;*  
b) *Khi nào hai số đó nguyên tố cùng nhau. Tìm $n$ với $30 < n < 90$ để chúng nguyên tố cùng nhau.*

**Lời giải.** a) Gọi $d = \text{ƯCLN}(7n + 3, 8n - 1) \Rightarrow \begin{cases} 7n + 3 \vdots d \\ 8n - 1 \vdots d \end{cases} \Rightarrow \begin{cases} 56n + 24 \vdots d \\ 56n - 7 \vdots d \end{cases} \Rightarrow 31 \vdots d \Rightarrow d \in \{1; 31\}$.

b) Với $d = 31 \Rightarrow \begin{cases} 7n + 3 \vdots 31 \\ 8n - 1 \vdots 31 \end{cases} \Rightarrow 8n - 1 - (7n + 3) \vdots 31 \Rightarrow n - 4 \vdots 31$.

Đặt $n - 4 = 31k \Rightarrow n = 31k + 4$ ($k \in \mathbb{N}$). Khi $n = 31k + 4$ thì $7n + 3 = 7(31k + 4) + 3 \vdots 31$ và $8n - 1 = 8(31k + 4) - 1 \vdots 31$. Do đó $(7n + 3, 8n - 1) = 31$.

Vậy $(7n + 3, 8n - 1) = 1$ khi $n \ne 31k + 4$. Với $30 < n < 90$ suy ra $30 < 31k + 4 < 90 \Rightarrow k \in \{1; 2\}$. Vậy $n \ne 35, n \ne 66$ thì $(7n + 3, 8n - 1) = 1$.

**Bài toán 2.5.** *Tìm $5$ số khác nhau trong dãy tính: $(** + ** + **) : ** = **$. Biết rằng $5$ số trên thoả mãn các điều kiện:*
- *Trong ba số hạng trong ngoặc thì có một số là BCNN của $2$ số kia.*
- *Số chia là số nguyên tố và là ƯCLN của $2$ số nói trên.*

**Lời giải.** Đặt $p$ là số chia, $p$ là số nguyên tố, $11 \le p < 100$. Khi đó $3$ số trong ngoặc là $pmn, pm, pn$ với $(m, n) = 1$ ($m, n \in \mathbb{N}^*$).

Vì $\text{BCNN}(pm, pn) = pmn$, $\text{ƯCLN}(pm, pn) = p$. Do các số khác nhau, suy ra $mn \ge 6$. Lại có các số đều nhỏ hơn $100$, suy ra $pmn < 100 \Rightarrow 6p \le pmn < 100 \Rightarrow p < 17$. Từ $p$ là số nguyên tố, $p \ge 11 \Rightarrow p \in \{11; 13\}$.
- Trường hợp $p = 11$: $11mn < 100 \Rightarrow mn < 10$. Mà $mn \ge 6, (m, n) = 1, m, n \ne 1 \Rightarrow mn = 6 \Rightarrow m + n = 5$. Khi đó $(pmn + pm + pn) : p = mn + m + n = 6 + 5 = 11 = p$ (thương bằng số chia, loại).
- Trường hợp $p = 13$: $13mn < 100 \Rightarrow mn < 8 \Rightarrow mn = 6$. Suy ra $mn + m + n = 11$. Vậy $5$ số phải tìm là: $13 \cdot 6 = 78$; $13 \cdot 3 = 39$; $13 \cdot 2 = 26$; $13$ và $11$.

---

### Dạng 3. Số lượng các ước của các số tự nhiên

**Bài toán 3.1.** *Cho số tự nhiên $N = a^x b^y c^z \ldots$ với $a, b, c, \ldots$ là các số nguyên tố đôi một khác nhau, $x, y, z, \ldots \in \mathbb{N}^*$. Chứng minh số các ước của $N$ là $(x + 1)(y + 1)(z + 1)\ldots$.*

**Lời giải.** Gọi các ước của $N$ có dạng $A \cdot B \cdot C \ldots$, trong đó $A$ có $x + 1$ cách chọn ($a^0, a^1, \ldots, a^x$), $B$ có $y + 1$ cách chọn, $C$ có $z + 1$ cách chọn... Do đó số lượng các ước số của $N$ là $(x + 1)(y + 1)(z + 1)\ldots$.

**Bài toán 3.2.** *Tìm số tự nhiên nhỏ nhất có:* a) *$9$ ước số;* b) *$12$ ước số.*

**Lời giải.** a) $N = a^x b^y c^z \ldots$ có $(x + 1)(y + 1)(z + 1)\ldots = 9$. Vì $x + 1, y + 1, \ldots > 1$ suy ra $x + 1 = y + 1 = 3 \Rightarrow x = y = 2$. Do đó $N = a^2 b^2$. Để $N$ nhỏ nhất chọn $a = 2, b = 3 \Rightarrow N = 2^2 \cdot 3^2 = 36$.

b) $(x + 1)(y + 1)(z + 1)\ldots = 12 = 3 \cdot 2 \cdot 2$:
- Nếu $N$ là tích của $3$ lũy thừa nguyên tố: $x = 2, y = 1, z = 1 \Rightarrow N_{\min} = 2^2 \cdot 3 \cdot 5 = 60$.
- Nếu $N$ là tích của $2$ lũy thừa nguyên tố: $(x + 1)(y + 1) = 4 \cdot 3 \Rightarrow N_{\min} = 2^3 \cdot 3^2 = 72$; hoặc $6 \cdot 2 \Rightarrow N_{\min} = 2^5 \cdot 3 = 96$.
- Nếu $N$ là lũy thừa của $1$ số nguyên tố: $x = 11 \Rightarrow N_{\min} = 2^{11} = 2048$.

Vậy số $N$ nhỏ nhất là $60$.

**Bài toán 3.3.** *Cho số $n = p^x q^y$, trong đó $p, q$ là các số nguyên tố khác nhau, $x, y \in \mathbb{N}^*$. Biết $n^2$ có $15$ ước số. Hỏi $n^3$ có bao nhiêu ước số.*

**Lời giải.** $n^2 = p^{2x} q^{2y}$ ($x \ge y$). Số các ước của $n^2$ là $(2x + 1)(2y + 1) = 15 \Rightarrow \begin{cases} 2x + 1 = 5 \\ 2y + 1 = 3 \end{cases} \Rightarrow \begin{cases} x = 2 \\ y = 1 \end{cases}$. Do đó $n = p^2 q \Rightarrow n^3 = p^6 q^3$. Số ước của $n^3$ là $(6 + 1)(3 + 1) = 28$ (ước số).

**Bài toán 3.4.** *Cho số nguyên dương $n$ sao cho $n^2$ có $15$ ước số. Hãy tìm xem $n^{2017}$ có bao nhiêu ước số, biết rằng $n = p^x q^y$, $p, q$ là hai số nguyên tố khác nhau, $x, y \in \mathbb{N}^*$. Với điều kiện trên có tồn tại số $k \in \mathbb{N}^*$ để $n^k$ có $2000$ ước không?*

**Lời giải.** Tương tự bài 3.3 ta có $n = p^2 q \Rightarrow n^{2017} = p^{4034} q^{2017}$. Số ước của $n^{2017}$ là $(4034 + 1)(2017 + 1) = 8\,142\,630$ (ước số).

Với $n^k = p^{2k} q^k$, giả sử $n^k$ có $2000$ ước số thì $(2k + 1)(k + 1) = 2000 \Leftrightarrow 2k^2 + 3k = 1999 \Leftrightarrow (4k + 3)^2 = 16001$. Vì $16001$ không là số chính phương nên không tìm được $k$ thỏa mãn.

**Bài toán 3.5.** *Tìm số tự nhiên khác $0$ nhỏ hơn $60$ có nhiều ước số nhất.*

**Lời giải.** Xét $4$ trường hợp số nhân tử nguyên tố của $N < 60$:
- $1$ thừa số nguyên tố: $N = 2^x < 60 \Rightarrow 2^5 = 32$ có $6$ ước.
- $2$ thừa số nguyên tố: $2^4 \cdot 3 = 48$ có $10$ ước; $2^2 \cdot 3^2 = 36$ có $9$ ước; $2 \cdot 3^3 = 54$ có $8$ ước.
- $3$ thừa số nguyên tố: $2 \cdot 3 \cdot 5 = 30$ có $8$ ước.
- Từ $4$ thừa số nguyên tố trở lên: $2 \cdot 3 \cdot 5 \cdot 7 > 60$ (loại).

Vậy $N$ nhiều nhất có $10$ ước số, khi $N = 2^4 \cdot 3 = 48$.

---

### Dạng 4. Mối liên quan giữa ƯCLN và BCNN

**Bài toán 4.1.** *Chứng minh $a \cdot b = (a, b) \cdot [a, b]$ (kí hiệu $(a, b) = \text{ƯCLN}(a, b)$, $[a, b] = \text{BCNN}(a, b)$).*

**Lời giải.** Gọi $d = (a, b) \Rightarrow a = da', b = db'$ với $(a', b') = 1$. Suy ra $[a, b] = [da', db'] = d[a', b'] = da' b' \quad (1)$. Do đó $\frac{ab}{(a, b)} = \frac{da' \cdot db'}{d} = da' b' \quad (2)$. Từ $(1)$ và $(2)$ suy ra $[a, b] = \frac{ab}{(a, b)} \Rightarrow ab = (a, b) \cdot [a, b]$.

**Bài toán 4.2.** a) *Tìm $\text{ƯCLN}(75\,125\,232, 175\,429\,800)$;*  
b) *Tìm $\text{BCNN}(75\,125\,232, 175\,429\,800)$.*

**Lời giải.** a) Dùng thuật toán Euclide:
$$(75\,125\,232, 175\,429\,800) = (75\,125\,232, 25\,179\,336) = (24\,766\,560, 25\,179\,336) = (24\,766\,560, 412\,776) = 412\,776.$$
b) $\text{BCNN}(A, B) = \frac{A \times B}{\text{ƯCLN}(A, B)} = \frac{75125232 \times 175429800}{412776} = 31\,928\,223\,600$.

**Bài toán 4.3.** *Cho ba số $A = 118932$; $B = 157993$; $C = 38743$.*  
a) *Tìm ƯCLN của $A, B, C$;*  
b) *Tìm BCNN của $A, B, C$.*

**Lời giải.** a) $D = \text{ƯCLN}(A, B) = 583$. $\text{ƯCLN}(A, B, C) = \text{ƯCLN}(D, C) = 53$.

b) $E = \text{BCNN}(A, B) = \frac{A \times B}{\text{ƯCLN}(A, B)} = 32\,230\,572$.
$$\text{BCNN}(A, B, C) = \text{BCNN}(E, C) = \frac{E \times C}{\text{ƯCLN}(E, C)} = \frac{32\,230\,572 \cdot 38743}{53} = 23\,560\,548\,132.$$

**Bài toán 4.4.** *Cho $a = 123456789, b = 987654321$. Chứng minh:* a) *$(a, b) = 9$;* b) *$[a, b]$ chia cho $11$ dư $4$.*

**Lời giải.** a) Ta có $b - 8a = 9 \Rightarrow b = 8a + 9$. Do đó $(a, b) = (a, 8a + 9) = (a, 9)$. Mà $a \vdots 9$ suy ra $(a, 9) = 9$. Vậy $(a, b) = 9$.

b) Có $\frac{a}{9} = 13717421$. Suy ra $[a, b] = \frac{ab}{9} = 13717421 \cdot b$. Có $13717421 = 11k + 3$, $b = 987654321 = 11q + 5$ ($k, q \in \mathbb{N}$). Suy ra $13717421 \cdot b = (11k + 3)(11q + 5) = 11t + 4$ ($t \in \mathbb{N}$). Do đó $[a, b]$ chia cho $11$ dư $4$.

**Bài toán 4.5.** a) *Tìm $2$ số tự nhiên $a, b$ biết $ab = 51840$ và $[a, b] = 2160$;*  
b) *Tìm $2$ số tự nhiên $a, b$ biết $[a, b] - (a, b) = 18$;*  
c) *Tìm $2$ số tự nhiên $a, b$ biết $(a, b) = 10$ và $[a, b] = 900$.*

**Lời giải.** a) Từ $[a, b] \cdot (a, b) = ab \Rightarrow 2160(a, b) = 51840 \Rightarrow (a, b) = 24$. Suy ra $a = 24a', b = 24b'$ với $(a', b') = 1, a' < b' \Rightarrow a'b' = 90$. Các cặp $(a; b)$ là $(24; 2160)$, $(48; 1080)$, $(120; 432)$, $(216; 240)$.

b) Gọi $d = (a, b) \Rightarrow a = da', b = db', (a', b') = 1 \Rightarrow [a, b] = da'b'$. Từ đề bài có $d(a'b' - 1) = 18 \Rightarrow d \mid 18$ và $a'b' = 1 + \frac{18}{d}$ ($a' \ge b'$). Lập bảng thử các ước $d \in \{1, 2, 3, 6, 9, 18\}$, ta được $7$ cặp $(a, b)$ là: $(19; 1)$, $(20; 2)$, $(10; 4)$, $(21; 3)$, $(24; 6)$, $(27; 9)$, $(36; 18)$.

c) Giả sử $a \le b$. Từ $(a, b) = 10 \Rightarrow a = 10a', b = 10b'$ với $(a', b') = 1$. Áp dụng $ab = [a, b](a, b) \Rightarrow 100a'b' = 900 \cdot 10 \Rightarrow a'b' = 90$. Lập bảng với $(a', b') = 1, a' \le b'$, ta được $4$ cặp $(a, b)$ là: $(10; 900)$, $(20; 450)$, $(50; 180)$, $(90; 100)$.

**Bài toán 4.6.** *Tìm $2$ số tự nhiên có ƯCLN bằng $12$. Biết rằng hai số ấy, ƯCLN, BCNN là $4$ số khác nhau và đều có $2$ chữ số.*

**Lời giải.** Gọi $2$ số cần tìm là $a, b$ ($12 \le a < b$). Ta có $(a, b) = 12 \Rightarrow a = 12a', b = 12b'$ với $(a', b') = 1$ và $1 \le a' < b'$. Áp dụng $ab = [a, b](a, b)$ suy ra $[a, b] = 12a'b' < 100 \Rightarrow a'b' \le 8$. Nếu $a' \ge 3 \Rightarrow b' \ge 4 \Rightarrow a'b' \ge 12$ (vô lí). Do đó $a' = 2$, khi đó $2b' \le 8, b' > 2 \Rightarrow 2 < b' \le 4$.
- Nếu $b' = 4$ thì $(a', b') = 2$ (loại vì $(a', b') = 1$).
- Nếu $b' = 3$ thì $a = 12 \cdot 2 = 24, b = 12 \cdot 3 = 36$.

Vậy cặp $(a, b) = (24; 36)$.

**Bài toán 4.7.** *Đến năm $1984$ tuổi của một thầy giáo và năm sinh của ông ta có tỉ số giữa BCNN và ƯCLN là $63$. Tính xem thầy giáo sinh năm nào.*

**Lời giải.** Đặt năm sinh là $a = \overline{19xy}$ hoặc $\overline{18xy}$, tuổi thầy giáo là $b$ (năm), $a > b$. Ta có $a + b = 1984$ và $\frac{[a, b]}{(a, b)} = 63$. Đặt $d = (a, b) \Rightarrow a = a_1 d, b = b_1 d$ với $(a_1, b_1) = 1$. Từ $a + b = 1984 \Rightarrow d(a_1 + b_1) = 1984$. Từ $\frac{[a, b]}{(a, b)} = 63 \Rightarrow a_1 b_1 = 63$ ($a_1 > b_1$).
- $a_1 = 9, b_1 = 7 \Rightarrow d(9 + 7) = 1984 \Rightarrow d = 124, a = 1116$ (loại).
- $a_1 = 21, b_1 = 3 \Rightarrow d = \frac{248}{3}$ (loại).
- $a_1 = 63, b_1 = 1 \Rightarrow d(63 + 1) = 1984 \Rightarrow d = 31, a = 63 \cdot 31 = 1953, b = 31$.

Vậy thầy giáo sinh năm $1953$ và đến năm $1984$ thầy giáo $31$ tuổi.

---

### Bài tập

1. Tìm các số tự nhiên $n$ để các số sau nguyên tố cùng nhau:  
   a) $4n + 3$ và $2n + 3$; &emsp; b) $7n + 13$ và $2n + 4$;  
   c) $9n + 24$ và $3n + 4$; &emsp; d) $18n + 3$ và $21n + 7$.
2. Cho $a = 11994$; $b = 153923$; $c = 129935$. Tìm $\text{ƯCLN}(a, b, c)$ và $\text{BCNN}(a, b, c)$.
3. Tổng của $4$ số tự nhiên bằng $402$. ƯCLN của chúng có giá trị lớn nhất bằng bao nhiêu?
4. Tổng của $5$ số tự nhiên bằng $352$. Khi đó ƯCLN của chúng có giá trị lớn nhất bằng bao nhiêu?
5. Chứng minh số $1994! - 1$ có mọi ước nguyên tố lớn hơn $1994$.
6. Tìm $x \in \mathbb{N}$ biết rằng trong ba số $36, 45, x$ bất cứ số nào cũng là ước của tích $2$ số kia.
7. Số $N$ có dạng $p^x q^y r^z$ ($p, q, r$ là các số nguyên tố; $x, y, z$ là các số nguyên dương) và $pq - r = 3$; $pr - q = 9$. Biết các số $\frac{N}{p}; \frac{N}{q}; \frac{N}{r}$ tương ứng có số ước ít hơn số ước số của $N$ là $20; 12$ và $15$. Tìm $N$?
