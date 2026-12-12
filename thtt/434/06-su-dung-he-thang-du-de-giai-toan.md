---
layout: thtt_article
title: "Sử dụng hệ thặng dư để giải toán"
slug: "06-su-dung-he-thang-du-de-giai-toan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 434
month: "8"
year: 2013
magazine_pages: "10–13"
pages: "10–13"
lang: vi
permalink: /thtt/434/06-su-dung-he-thang-du-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp — Sử dụng hệ thặng dư để giải toán">
</figure>

## I. HỆ THẶNG DƯ ĐẦY ĐỦ

### 1. Định nghĩa
Cho tập $A = \{a_1, a_2, \dots, a_n\}$ gồm $n$ số nguyên. Giả sử $r_i$, $0 \le r_i \le n-1$ là số dư khi chia $a_i$ cho $n$ với $i = 1, 2, \dots, n$. Nếu tập số dư $\{r_1, r_2, \dots, r_n\}$ trùng với $\{0, 1, \dots, n-1\}$ thì ta nói $A$ là một *hệ thặng dư đầy đủ* (gọi tắt là HĐĐ) $\bmod n$.

Dễ thấy trong một HĐĐ $\bmod n$ $A$ với $i \ne j$ kéo theo $a_i \not\equiv a_j \pmod{n}$. Số phần tử của tập $A$ là $|A| = n$.

Tập $A^* = \{0, 1, 2, \dots, n-1\}$ là HĐĐ $\bmod n$ không âm nhỏ nhất.

### 2. Tính chất
Giả sử $A = \{a_1, a_2, \dots, a_n\}$ là HĐĐ $\bmod n$ thì:
1) Với mỗi $m \in \mathbb{Z}$ tồn tại duy nhất $a_i \in A$ sao cho $a_i \equiv m \pmod{n}$.
2) Với mỗi $b \in \mathbb{Z}$ tập $\{b+a_1, b+a_2, \dots, b+a_n\}$ là HĐĐ $\bmod n$.
3) Với mỗi $c \in \mathbb{Z}, c \ne 0, (c, n) = 1$, tập $\{ca_1, ca_2, \dots, ca_n\}$ là HĐĐ $\bmod n$.
4) Với mỗi cặp số nguyên $b, c$ với $(c, n) = 1, c \ne 0$ thì tập $\{a_1c+b, a_2c+b, \dots, a_nc+b\}$ là HĐĐ $\bmod n$.

## II. SỬ DỤNG HỆ THẶNG DƯ ĐỂ GIẢI TOÁN VỀ ĐA THỨC, DÃY NGUYÊN

**★ Thí dụ 1.** *Cho số nguyên dương $n$ và số nguyên tố $p$ lớn hơn $n + 1$. Chứng minh rằng đa thức $P(x) = 1 + \dfrac{x}{n+1} + \dfrac{x^2}{2n+1} + \dots + \dfrac{x^p}{pn+1}$ không có nghiệm nguyên.*

**Lời giải.** Ta có $P(x) = 0 \Leftrightarrow a_p x^p + a_{p-1}x^{p-1} + \dots + a_2 x^2 + a_1 x + a_0 = 0$ (1), trong đó các hệ số có dạng $a_0 = (n+1)(2n+1)\cdots(pn+1)$ gồm $p$ thừa số, $a_i = (n+1)\cdots((i-1)n+1)((i+1)n+1)\cdots(pn+1) \in \mathbb{Z}$ ($i = 0, 1, 2, \dots, p$). Từ $(p, n) = 1$ suy ra tập $A = \{n+1, 2n+1, \dots, pn+1\}$ là HĐĐ $\bmod p$ nên tồn tại duy nhất $k \in \{1, 2, \dots, p\}$ sao cho $kn+1 \equiv 0 \pmod{p}$, hơn nữa $k \ne 1$; $0 < kn+1 < p^2$ suy ra $kn+1$ không chia hết cho $p^2$.

Tương ứng với số $k$ đó có hệ số $a_k$ không chia hết cho $p$ đồng thời $p$ hệ số còn lại $a_0, a_1, \dots, a_{k-1}, a_{k+1}, \dots, a_p$ đều chia hết cho $p$ nhưng không chia hết cho $p^2$ (2).

Giả sử PT (1) có nghiệm nguyên $x = c$. Khi đó $a_p c^p + a_{p-1}c^{p-1} + \dots + a_2 c^2 + a_1 c + a_0 = 0$. Theo (2) thì $a_i \;\vdots\; p, \forall i \in \{1, 2, \dots, p\}, i \ne k, 2 \le k \le p-1$. Suy ra $a_k c^k \;\vdots\; p$, mà $a_k$ không chia hết cho $p$ nên $c^k \;\vdots\; p \Rightarrow c \;\vdots\; p \Rightarrow a_i c^i \;\vdots\; p^2$ ($\forall i \in \{2, 3, \dots, p\}$) và $a_1 c \;\vdots\; p^2$. Vì $a_1 \;\vdots\; p, c \;\vdots\; p$ nên $a_0 \;\vdots\; p^2$, mâu thuẫn với (2). Vậy điều giả sử là sai, tức là PT (1) không có nghiệm nguyên, hay $P(x)$ không có nghiệm nguyên (đpcm). $\blacksquare$

**★ Thí dụ 2.** *Cho đa thức $P(x) = x^3 - 11x^2 - 87x + m$ trong đó $m \in \mathbb{Z}$. Chứng minh rằng với mọi $m$ đều tồn tại số nguyên $n$ sao cho $P(n) \;\vdots\; 191$.*

**Lời giải.** Trước hết ta chứng minh:

**Bổ đề.** *Cho $p$ là số nguyên tố $p \equiv 2 \pmod{3}$ và $x, y \in \mathbb{Z}$, sao cho $x^3 \equiv y^3 \pmod{p}$. Khi đó $x \equiv y \pmod{p}$.*

Thật vậy, nếu $x \equiv 0 \pmod{p}$ thì $y^3 \equiv 0 \pmod{p} \Rightarrow y \equiv 0 \pmod{p}$. Do đó $x \equiv y \pmod{p}$. Nếu $x$ không chia hết cho $p$ thì $y$ không chia hết cho $p$. Do $p \equiv 2 \pmod{3}$ nên $p = 3k + 2$ ($k \in \mathbb{N}$). Theo định lí Fermat nhỏ $x^{p-1} = x^{3k+1} \equiv 1 \pmod{p}$, $y^{p-1} = y^{3k+1} \equiv 1 \pmod{p} \Rightarrow x^{3k+1} \equiv y^{3k+1} \pmod{p}$. Theo giả thiết $x^3 \equiv y^3 \pmod{p} \Rightarrow x^{3k} \equiv y^{3k} \pmod{p}$. Vậy $y^{3k+1} \equiv x \cdot x^{3k} \equiv x \cdot y^{3k} \pmod{p} \Leftrightarrow x \equiv y \pmod{p}$ (do $(y, p) = 1$). Bổ đề được chứng minh.

*Trở lại bài toán.* Ta có $P(n) = n^3 - 11n^2 - 87n + m$. Ta sẽ chứng minh nếu $P(n_1) \equiv P(n_2) \pmod{191}$ với $n_1, n_2 \in \mathbb{Z}$ thì $n_1 \equiv n_2 \pmod{191}$.

Thật vậy, giả sử $P(n_1) \equiv P(n_2) \pmod{191} \Leftrightarrow 27P(n_1) \equiv 27P(n_2) \pmod{191}$ (do $(27, 191) = 1$)
$\Leftrightarrow (3n_1 - 11)^3 - 18 \cdot 191 n_1 + 11^3 + 27m \equiv (3n_2 - 11)^3 - 18 \cdot 191 n_2 + 11^3 + 27m \pmod{191} \Leftrightarrow (3n_1 - 11)^3 \equiv (3n_2 - 11)^3 \pmod{191}$. Từ bổ đề suy ra $3n_1 - 11 \equiv 3n_2 - 11 \pmod{191} \Leftrightarrow n_1 \equiv n_2 \pmod{191}$.

Tập $A = \{1, 2, \dots, 191\}$ là HĐĐ $\bmod 191$ thỏa mãn $\forall n_1, n_2 \in A$ và $n_1 \ne n_2$ thì $P(n_1) \not\equiv P(n_2) \pmod{191}$. Do đó tập $B = \{P(1), P(2), \dots, P(191)\}$ là HĐĐ $\bmod 191$. Từ đó suy ra tồn tại $n \in A$ sao cho $P(n) \equiv 0 \pmod{191} \Leftrightarrow P(n) \;\vdots\; 191$. Vậy với mọi số nguyên $m$ đều tồn tại số nguyên $n$ sao cho $P(n) \;\vdots\; 191$ (đpcm). $\blacksquare$

**★ Thí dụ 3.** *Cho dãy số $(a_n)$ được xác định bởi $a_1 = 1$, $a_n = a_{n-1} + a_{\left[\frac{n}{2}\right]}$ với $\forall n = 2, 3, \dots$ Chứng minh rằng dãy số $(a_n)$ chứa vô hạn số nguyên chia hết cho $7$.*

**Lời giải.** Giả sử chỉ có hữu hạn số trong dãy $(a_n)$ chia hết cho $7$ và $a_k$ là số cuối cùng của dãy chia hết cho $7$. Từ công thức xác định của dãy ta có $a_{2k} = a_{2k-1} + a_k$; $a_{2k+1} = a_{2k} + a_k$. Do $a_k \;\vdots\; 7$ nên $a_{2k-1} \equiv a_{2k} \equiv a_{2k+1} \equiv b \pmod{7}$, $b \not\equiv 0 \pmod{7}$ ($b \in \mathbb{Z}$).

Mặt khác $a_{4k-3} = a_{4k-3} + 0 \cdot b$;
$a_{4k-2} = a_{4k-3} + a_{2k-1} \equiv a_{4k-3} + 1 \cdot b \pmod{7}$;
$a_{4k-1} = a_{4k-2} + a_{2k-1} \equiv a_{4k-3} + 2 \cdot b \pmod{7}$;
$a_{4k} = a_{4k-1} + a_{2k} \equiv a_{4k-3} + 3 \cdot b \pmod{7}$;
$a_{4k+1} = a_{4k} + a_{2k} \equiv a_{4k-3} + 4 \cdot b \pmod{7}$;
$a_{4k+2} = a_{4k+1} + a_{2k+1} \equiv a_{4k-3} + 5 \cdot b \pmod{7}$;
$a_{4k+3} = a_{4k+2} + a_{2k+1} \equiv a_{4k-3} + 6 \cdot b \pmod{7}$.

Do $(b, 7) = 1$ nên tập $A = \{a_{4k-3} + ib \mid i = 0, 1, \dots, 6\}$ là HĐĐ $\bmod 7$, suy ra trong bảy số $a_{4k-3}; a_{4k-2}; a_{4k-1}; a_{4k}; a_{4k+1}; a_{4k+2}; a_{4k+3}$ tồn tại một số chia hết cho $7$ mà số này lại lớn hơn $a_k$. Điều này mâu thuẫn với giả sử $a_k$ là số cuối cùng của dãy chia hết cho $7$. Do giả sử sai nên ta có đpcm. $\blacksquare$

## III. SỬ DỤNG HỆ THẶNG DƯ ĐỂ GIẢI TOÁN VỀ CHIA HẾT

**★ Thí dụ 4.** *Cho $n, k$ là các số nguyên dương thỏa mãn điều kiện $n$ không chia hết cho $3$ và $k \ge n$. Chứng minh rằng tồn tại số nguyên dương $v$ sao cho $v \;\vdots\; n$ và $S(v) = k$ (trong đó $S(v)$ là tổng các chữ số của số nguyên dương $v$ trong biểu diễn thập phân).*

**Lời giải.** Đặt $n = 2^\alpha \cdot 5^\beta \cdot n_1$ với $n_1 \in \mathbb{N}^*$, $(n_1, 10) = 1$ và $\alpha, \beta \in \mathbb{N}$. Do $(n, 3) = 1 \Leftrightarrow (n_1, 9) = 1$ nên tập $A = \{k, k+9, k+9\cdot 2, \dots, k+9(n_1-1)\}$ là HĐĐ $\bmod n_1$. Suy ra tồn tại $t \in \{0, 1, 2, \dots, n_1-1\}$ sao cho $k + 9t \equiv 0 \pmod{n_1}$. Vì $(n_1, 10) = 1$ nên tồn tại $m \in \mathbb{N}^*$ sao cho $\underbrace{111\dots 11}_{m \text{ chữ số}} \;\vdots\; n_1 \Leftrightarrow 10^m - 1 \;\vdots\; n_1 \Leftrightarrow 10^m \equiv 1 \pmod{n_1}$.

Xét số

$$u = \underbrace{10^{(k-1)m+1} + 10^{(k-2)m+1} + \dots + 10^{(k-t)m+1}}_{t \text{ số hạng}} + \underbrace{10^{(k-t-1)m} + \dots + 10^m + 1}_{(k-t) \text{ số hạng}}.$$

Ta có $10^{im} \equiv 1 \pmod{n_1}, \forall i \in \mathbb{N}^*$ suy ra $u \equiv 10t + k - t \equiv 9t + k \pmod{n_1}$ và $S(u) = t + k - t = k$. Chọn số $v = 10^{\alpha+\beta} \cdot u$ thì $v \;\vdots\; n$ và $S(v) = S(u) = k$ thỏa mãn yêu cầu. $\blacksquare$

**★ Thí dụ 5.** *Cho $n$ là số nguyên dương lẻ lớn hơn $1$ và hai tập hợp $A = \{k \in \mathbb{N}^* \mid kn+1 \in M\}$ và $B = \{j \in \mathbb{N}^* \mid jn \in M\}$. Chứng minh rằng $n \in \mathbb{P}$ khi và chỉ khi $\begin{cases} k \ge n-2, \;\forall k \in A \\ j \ge n, \;\forall j \in B \end{cases}$ trong đó kí hiệu $M$ là tập số chính phương, $\mathbb{P}$ là tập số nguyên tố.*

**Lời giải.**
- Ta có với $n \in \mathbb{P}$ thì $kn+1 = x^2$ ($x \in \mathbb{N}^*$) $\Leftrightarrow (x+1)(x-1) = kn \Leftrightarrow \left[\begin{aligned} &(x+1) \;\vdots\; n \\ &(x-1) \;\vdots\; n \end{aligned}\right.$ (do $n \in \mathbb{P}$) $\Rightarrow x \ge n-1$. Vậy $kn = (x+1)(x-1) \ge n(n-2) \Rightarrow k \ge n-2$.
$jn = y^2 \Rightarrow y^2 \;\vdots\; n \Rightarrow y \;\vdots\; n$ (do $n \in \mathbb{P}$) $\Rightarrow y \ge n$. Vậy $jn = y^2 \ge n^2 \Rightarrow j \ge n$.
- Đảo lại, với $k \ge n-2, \forall k \in A$ và $j \ge n, \forall j \in B$ ta sẽ chứng minh $n \in \mathbb{P}$. Thật vậy, giả sử $n$ là hợp số thì $n \ge 4$.
  - *Trường hợp 1:* $n = p^\alpha$ ($p \in \mathbb{P}, \alpha > 1$). Nếu $\alpha$ chẵn, chọn $j = 1 < n$ mà $jn = p^\alpha \in M$ (vô lí). Nếu $\alpha$ lẻ, $\alpha = 2t+1$ ($t \in \mathbb{N}^*$) chọn $j = p < n$ mà $jn = (p^{t+1})^2 \in M$ (vô lí).
  - *Trường hợp 2:* $n = pq$ với $p, q \in \mathbb{N}^*$, $(p, q) = 1$ và $2 \le p < q$. Ta chứng minh tồn tại $1 \le k < n-2$ ($k \in \mathbb{N}$) mà $kn+1 \in M$. Xét tập $D = \{xq+2 \mid x = 0, 1, \dots, p-1\}$ là HĐĐ $\bmod p$ thì tồn tại $x \in \{0, 1, 2, \dots, p-1\}$ sao cho $xq+2 \equiv 0 \pmod{p} \Rightarrow xq+2 = mp$ với $m \in \mathbb{N}^*, m \ge 2$. Chọn $k = mx \le m(p-1) \le xq \le (p-1)q < n-2$. Ta có $kn+1 = mx \cdot n + 1 = mp \cdot xq + 1 = xq(xq+2) + 1 = (xq+1)^2 \in M$ (vô lí).

Từ hai trường hợp ta thấy điều giả sử là sai. Vậy $n \in \mathbb{P}$. $\blacksquare$

**★ Thí dụ 6.** *Cho các số nguyên không âm $a_1 < a_2 < \dots < a_{101} < 5050$. Chứng minh rằng tồn tại bốn số nguyên phân biệt $a_k, a_h, a_m, a_n$ thỏa mãn $(a_k + a_h - a_m - a_n) \;\vdots\; 5050$.*

**Lời giải.** Xét các tổng $a_i + a_j$ ($1 \le i < j \le 101$), có tất cả $C_{101}^2 = 5050$ tổng như vậy.
Giả sử không tồn tại bốn số $k, h, m, n$ với $k < h, m < n, \{k, h\} \ne \{m, n\}$ sao cho $a_k + a_h \equiv a_m + a_n \pmod{5050}$ thì $S = \{a_i + a_j \mid 1 \le i < j \le 101\}$ là HĐĐ $\bmod 5050$. Từ đó

$$\sum_{1 \le i < j \le 101} (a_i + a_j) \equiv 0 + 1 + 2 + \dots + 5049 \equiv 12748725 \pmod{5050} \Rightarrow \sum_{1 \le i < j \le 101} (a_i + a_j) \text{ là một số lẻ.} \tag{1}$$

Mặt khác $\sum_{1 \le i < j \le 101} (a_i + a_j) = 100(a_1 + a_2 + \dots + a_{101})$ là một số chẵn (2). Ta thấy (1) và (2) mâu thuẫn. Vậy tồn tại hai tổng $a_k + a_h$ và $a_m + a_n$ với $k < h, m < n, \{k, h\} \ne \{m, n\}$ sao cho $a_k + a_h \equiv a_m + a_n \pmod{5050}$; lúc đó $k, h, m, n$ phải là bốn số phân biệt và bốn số $a_k, a_h, a_m, a_n$ thỏa mãn điều kiện $(a_k + a_h - a_m - a_n) \;\vdots\; 5050$. $\blacksquare$

**★ Thí dụ 7.** *Chứng minh rằng với mỗi số nguyên dương $n$, tồn tại số tự nhiên gồm $n$ chữ số đều lẻ và nó chia hết cho $5^n$.*

**Lời giải.** Ta chứng minh bằng phương pháp quy nạp.
- Với $n = 1$ thì tồn tại $a_1 = 5 \;\vdots\; 5^1$, vậy mệnh đề đúng với $n = 1$.
- Giả sử mệnh đề đúng với $n$ tức là có $\overline{a_1a_2\dots a_n} = 5^n \cdot a$ với $a_i$ là chữ số lẻ, $\forall i = 1, 2, \dots, n$ và $a \in \mathbb{Z}^+$. Ta cần chứng minh mệnh đề đúng với $n + 1$.
Xét năm số:
$\overline{1a_1a_2\dots a_n} = 5^n(1 \cdot 2^n + a)$; $\overline{3a_1a_2\dots a_n} = 5^n(3 \cdot 2^n + a)$; $\overline{5a_1a_2\dots a_n} = 5^n(5 \cdot 2^n + a)$; $\overline{7a_1a_2\dots a_n} = 5^n(7 \cdot 2^n + a)$; $\overline{9a_1a_2\dots a_n} = 5^n(9 \cdot 2^n + a)$.
Do $B = \{1, 3, 5, 7, 9\}$ là HĐĐ $\bmod 5$ nên $B^* = \{1\cdot 2^n + a, 3\cdot 2^n + a, 5\cdot 2^n + a, 7\cdot 2^n + a, 9\cdot 2^n + a\}$ cũng là HĐĐ $\bmod 5$. Suy ra tồn tại một số duy nhất trong $B^*$ chia hết cho $5$. Dẫn đến trong năm số trên, có duy nhất một số chia hết cho $5^{n+1}$ mà số này gồm $n + 1$ chữ số lẻ, tức là mệnh đề đúng với $n + 1$.

Theo nguyên lí quy nạp mệnh đề đúng với mọi $n$. Vậy với mọi số nguyên dương $n$, tồn tại số tự nhiên gồm $n$ chữ số đều lẻ và nó chia hết cho $5^n$. $\blacksquare$

*(Kì sau đăng tiếp)*
