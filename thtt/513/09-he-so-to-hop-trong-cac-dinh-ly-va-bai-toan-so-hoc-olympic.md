---
layout: thtt_article
title: "Hệ số tổ hợp trong các định lý và bài toán số học Olympic"
slug: 09-he-so-to-hop-trong-cac-dinh-ly-va-bai-toan-so-hoc-olympic
section: "Phương pháp giải toán"
author: "Văn Phú Quốc"
issue: 513
month: 3
year: 2020
magazine_pages: "33–42"
lang: vi
permalink: /thtt/513/09-he-so-to-hop-trong-cac-dinh-ly-va-bai-toan-so-hoc-olympic/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-ppgt.webp' | relative_url }}" alt="Minh họa chuyên mục Phương pháp giải toán">
  <figcaption>Chuyên mục Phương pháp giải toán — Văn Phú Quốc (GV THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)</figcaption>
</figure>

Trong đề thi VMO 2017 ngày thứ hai xuất hiện bài toán số học liên quan đến hệ số tổ hợp:
a) $\displaystyle\sum_{k=1}^{1008} k C_{2017}^k \equiv 0 \pmod{2017^2}$;
b) $\displaystyle\sum_{k=1}^{504} (-1)^k C_{2017}^k \equiv 3(2^{2016} - 1) \pmod{2017^2}$.

Bài viết hệ thống hóa các tính chất, định lí quan trọng về hệ số tổ hợp và minh họa qua các bài toán Olympic Quốc gia, Quốc tế.

## I. Cơ sở lý thuyết

### 1. Định nghĩa và các tính chất cơ bản

Số tổ hợp chập $k$ của $n$ phần tử là $C_n^k = \dbinom{n}{k} = \dfrac{n!}{k!(n-k)!}$ ($0 \le k \le n$), quy ước $C_n^0 = C_n^n = 1$ và $C_n^k = 0$ khi $k > n$.

- **Đối xứng:** $C_n^k = C_n^{n-k}$.
- **Tam giác Pascal:** $C_n^k + C_n^{k+1} = C_{n+1}^{k+1}$.
- **Quy tắc hút (absorption):** $C_n^k = \dfrac{n}{k} C_{n-1}^{k-1}$ ($0 < k \le n$).
- **Công thức lùi cơ số:** $C_n^k = \dfrac{n}{n-k} C_{n-1}^k$ ($0 \le k < n$).
- **Tính đơn điệu:** $C_n^0 < C_n^1 < \dots < C_n^{\lfloor (n-1)/2 \rfloor + 1} = C_n^{\lfloor n/2 \rfloor} > \dots > C_n^n$.
- **Tổng và tổng xen kẽ:** $\sum_{k=0}^n C_n^k = 2^n$, $\sum_{k=0}^n (-1)^k C_n^k = 0$.
- **Đẳng thức Vandermonde:** $\displaystyle\sum_{k=0}^r C_n^k C_m^{r-k} = C_{n+m}^r$ (chứng minh bằng cách so sánh hệ số $x^r$ trong $(1+x)^n(1+x)^m = (1+x)^{n+m}$).
- **Vandermonde mở rộng:** $\displaystyle\sum_{k_1+\dots+k_r = k} C_{n_1}^{k_1}\cdots C_{n_r}^{k_r} = C_{n_1+\dots+n_r}^k$.

### 2. Các định lí số học về hệ số tổ hợp

**Định lí 1.** Nếu $p$ nguyên tố thì $p \mid C_p^k$ với mọi $k = 1, 2, \dots, p-1$.

**Định lí 2 (Lucas).** Với $p$ nguyên tố, viết $n = \sum_{j=0}^m n_j p^j$ và $i = \sum_{j=0}^m i_j p^j$ ($0 \le n_j, i_j \le p-1$). Khi đó
$$C_n^i \equiv \prod_{j=0}^m C_{n_j}^{i_j} \pmod p,$$
với quy ước $C_0^0 = 1$ và $C_{n_j}^{i_j} = 0$ nếu $n_j < i_j$.
*Chứng minh:* Bằng quy nạp từ Định lí 1 có $(1+x)^{p^r} \equiv 1 + x^{p^r} \pmod p$. Do đó $(1+x)^n \equiv \prod_{j=0}^m (1+x^{p^j})^{n_j} \pmod p$; so sánh hệ số của $x^i$ ở hai vế cho điều phải chứng minh.

**Định lí 3 (Kummer).** Với $p$ nguyên tố và $0 \le i \le n$, số mũ lớn nhất $t$ sao cho $p^t \mid C_n^i$ bằng đúng số lần nhớ khi thực hiện phép cộng $i + (n-i)$ trong hệ cơ số $p$.
*Chứng minh:* Sử dụng công thức Legendre $v_p(n!) = \dfrac{n - S_p(n)}{p-1}$, suy ra $v_p(C_n^i) = \dfrac{S_p(i) + S_p(n-i) - S_p(n)}{p-1}$, và cộng theo từng chữ số cơ số $p$ với các số nhớ $\alpha_1, \dots, \alpha_m$ cho $v_p(C_n^i) = \alpha_1 + \dots + \alpha_m$.

**Định lí 4 (Wolstenholme dạng sơ cấp).** Với mọi số nguyên tố $p$, ta có $C_{2p}^p \equiv 2 \pmod{p^2}$.
*Chứng minh 1 (Vandermonde):* $C_{2p}^p = \sum_{k=0}^p C_p^k C_p^{p-k} = 2 + \sum_{k=1}^{p-1} (C_p^k)^2 \equiv 2 \pmod{p^2}$.
*Chứng minh 2:* Với $p = 2$, $C_4^2 = 6 \equiv 2 \pmod 4$. Với $p > 2$, ghép cặp $(2p-k)(p+k) \equiv k(p-k) \pmod{p^2}$ cho thấy $(2p-1)\cdots(p+1) \equiv (p-1)! \pmod{p^2}$, suy ra $C_{2p}^p = 2C_{2p-1}^{p-1} \equiv 2 \pmod{p^2}$.

**Định lí 5 (Root of Unity Filter — RUF).** Cho số nguyên dương $n$ và $\varepsilon$ là căn nguyên thủy bậc $n$ của đơn vị. Với $F(x) = \sum_{i \ge 0} a_i x^i$, ta có
$$\sum_{i \ge 0} a_{in} = \frac{1}{n}\left(F(1) + F(\varepsilon) + F(\varepsilon^2) + \dots + F(\varepsilon^{n-1})\right).$$

## II. Một số dạng toán thi Olympic

### Dạng 1. Tính chia hết của biểu thức tổ hợp

**Bài toán 1.1 (Hungarian MO 2001).** Với $m, n \in \mathbb{Z}$, chứng minh $m \mid n\displaystyle\sum_{k=0}^{m-1} (-1)^k C_n^k$.

*Lời giải.* Dùng công thức Pascal $C_n^k = C_{n-1}^k + C_{n-1}^{k-1}$, tổng rút gọn theo kiểu sai phân thành
$$n\sum_{k=0}^{m-1}(-1)^k C_n^k = n(-1)^{m-1} C_{n-1}^{m-1} = m(-1)^{m-1} C_n^m,$$
nên chia hết cho $m$.

**Bài toán 1.2 (Chinese MO 1998).** Tìm mọi số nguyên dương $n \ge 3$ sao cho $(1 + C_n^1 + C_n^2 + C_n^3) \mid 2^{2000}$.

*Lời giải.* Ta có $1 + C_n^1 + C_n^2 + C_n^3 = \dfrac{(n+1)(n^2-n+6)}{6} = 2^k$ ($k \le 2000$). Đặt $m = n+1 \ge 4$, được $m(m^2 - 3m + 8) = 3\cdot 2^{k+1}$.
- Nếu $m = 2^s$ ($s \ge 2$): $m^2 - 3m + 8 = 3\cdot 2^t$. Nếu $s \ge 4$ thì $8 - 3\cdot 2^t \equiv 0 \pmod{16}$, vô lí. Kiểm tra $s = 2, 3$ được $m = 4 \Rightarrow n = 3$ và $m = 8 \Rightarrow n = 7$.
- Nếu $m = 3\cdot 2^u$ ($u \ge 1$): $m^2 - 3m + 8 = 2^v$. Kiểm tra $u \ge 4$ vô nghiệm; $u = 1, 2$ vô nghiệm; $u = 3 \Rightarrow m = 24 \Rightarrow n = 23$.
Vậy $n \in \{3, 7, 23\}$.

**Bài toán 1.3 (Gặp gỡ Toán học 2014).** Cho số nguyên tố $p \ge 5$ và $m, k \in \mathbb{Z}^+$. Chứng minh $p^{k+2} \mid \left(C_{mp^k - 1}^{p-1} - 1\right)$.

*Lời giải.* Xét đa thức $P(x) = (x-1)(x-2)\cdots(x-(p-1)) - \left[x^{p-1} + (p-1)!\right] = S_1 x^{p-2} + \dots + S_{p-2} x$. Vì $P(x) \equiv 0 \pmod p$ có $p-1$ nghiệm $\{1, \dots, p-1\}$ nhiều hơn bậc $p-2$, theo định lí Lagrange mọi $S_i$ chia hết cho $p$. Mặt khác $P(p) = -p^{p-1}$ chia hết cho $p^3$ (do $p \ge 5$), suy ra $p^2 \mid S_{p-2}$.
Do $\gcd((p-1)!, p) = 1$, yêu cầu tương đương $p^{k+2} \mid \left[P(mp^k) + (mp^k)^{p-1}\right] = S_1(mp^k)^{p-2} + \dots + S_{p-2} mp^k + (mp^k)^{p-1}$, điều này hiển nhiên đúng vì $p^2 \mid S_{p-2}$ và $p \mid S_i$.

**Bài toán 1.4 (Romanian IMO TST 2004).** Chứng minh với mọi $n, m \in \mathbb{Z}$ ($m$ lẻ, $n \ne 0$) thì $\dfrac{1}{3^m n}\displaystyle\sum_{k=0}^m C_{3m}^{3k} (3n-1)^k$ là số nguyên.

*Lời giải.* Đặt $\omega = e^{2\pi i/3}$. Dùng RUF bậc 3, $3\sum_{k=0}^m C_{3m}^{3k}(3n-1)^k = x_1^{3m} + x_2^{3m} + x_3^{3m} = s_{3m}$, trong đó $x_1, x_2, x_3$ là nghiệm của $(X-1)^3 - (3n-1) = X^3 - 3X^2 + 3X - 3n$. Dãy $s_k$ thỏa $s_0 = s_1 = s_2 = 3$ và $s_{k+3} = 3s_{k+2} - 3s_{k+1} + 3n s_k$, từ đó $s_{k+7} = 63n s_{k+2} - 9(n^2-3n-3)s_{k+1} + 27n(2n+1)s_k$. Quy nạp với $s_3 = 9n$ cho $3^{2k+2} \mid s_{6k+3}$, suy ra $3^{m+1} n \mid s_{3m}$ với mọi $m$ lẻ.

### Dạng 2. Quan hệ đồng dư giữa các hệ số tổ hợp

**Bài toán 2.1 (Putnam 1996).** Với số nguyên tố $p \ge 5$ và $k = \left\lfloor \dfrac{2p}{3} \right\rfloor$, chứng minh $\displaystyle\sum_{i=0}^k C_p^i \equiv 1 \pmod{p^2}$.

*Lời giải.* Yêu cầu tương đương $\sum_{i=1}^k \frac{1}{i} C_{p-1}^{i-1} \equiv 0 \pmod p \iff \sum_{i=1}^k \frac{(-1)^{i-1}}{i} \equiv 0 \pmod p$. Xét hai trường hợp $p = 6m-1$ ($k = 4m-1$) và $p = 6m+1$ ($k = 4m$), khử các số hạng chẵn thu được lần lượt $\sum_{i=2m}^{4m-1}\frac{1}{i}$ và $\sum_{i=2m+1}^{4m}\frac{1}{i}$; ghép cặp đầu–cuối cho tử số bằng $p$, nên tổng chia hết cho $p$.

**Bài toán 2.2 (Putnam 1991).** Với $p$ nguyên tố lẻ, chứng minh $\displaystyle\sum_{j=0}^p C_p^j C_{p+j}^j \equiv 2^p + 1 \pmod{p^2}$.

*Lời giải.* Dùng Vandermonde $C_{p+j}^j = \sum_{h \ge 0} C_j^h C_p^{p-h}$, đổi thứ tự lấy tổng:
$$\sum_{j=0}^p C_p^j C_{p+j}^j = \sum_{h=0}^p (C_p^h)^2 2^{p-h} \equiv 2^p + 1 \pmod{p^2},$$
vì $p \mid C_p^h \Rightarrow p^2 \mid (C_p^h)^2$ với mọi $0 < h < p$.

**Bài toán 2.3 (Chọn ĐT VMO 2012 Nghệ An).** Cho $p > 3$ nguyên tố, $M = \{1, \dots, p\}$, $E_k = \{A \subset M : |A| = k\}$ và $x_k = \sum_{A \in E_k} (\min A + \max A)$. Chứng minh $\displaystyle\sum_{k=1}^{p-1} x_k C_p^k \equiv 0 \pmod{p^3}$.

*Lời giải.* Ghép cặp $A$ với $B = \{p+1-a : a \in A\}$ cho $x_k = (p+1)C_p^k$, nên cần chứng minh $\sum_{k=1}^{p-1} (C_p^k)^2 \equiv 0 \pmod{p^3}$, tương đương $\sum_{k=1}^{p-1} \alpha_k^2 \equiv 0 \pmod p$ với $\alpha_k = \frac{(p-1)!}{k!(p-k)!}$. Đặt $\beta_k = \frac{(p-1)!}{k}$, ta có $\alpha_k \equiv (-1)^k \beta_k \pmod p$ và $k\beta_k \equiv -1 \pmod p$, nên khi $k$ chạy qua $\{1,\dots,p-1\}$ thì $\beta_k$ cũng quét qua $\{1,\dots,p-1\} \pmod p$, suy ra $\sum_{k=1}^{p-1} \beta_k^2 \equiv \sum_{j=1}^{p-1} j^2 = \frac{(p-1)p(2p-1)}{6} \equiv 0 \pmod p$ (do $p > 3$).

**Bài toán 2.4 (VMO 2017).** Chứng minh:
a) $\displaystyle\sum_{k=1}^{1008} k C_{2017}^k \equiv 0 \pmod{2017^2}$;
b) $\displaystyle\sum_{k=1}^{504} (-1)^k C_{2017}^k \equiv 3(2^{2016} - 1) \pmod{2017^2}$.

*Lời giải.*
a) Biến đổi $\sum_{k=1}^{1008} k C_{2017}^k = 2017 \sum_{k=0}^{1007} C_{2016}^k = \frac{2017}{2}\left(2^{2016} - C_{2016}^{1008}\right)$. Vì $2017$ nguyên tố, Fermat nhỏ cho $2^{2016} \equiv 1 \pmod{2017}$, còn $C_{2016}^{1008} = \prod_{j=1}^{1008}\frac{2017-j}{j} \equiv (-1)^{1008} = 1 \pmod{2017}$, nên hiệu chia hết cho $2017$.
b) Dùng đồng dư $C_p^k \equiv (-1)^{k-1}\frac{p}{k} \pmod{p^2}$ (với $p = 2017$), vế trái đồng dư $-2017\sum_{k=1}^{504}\frac{1}{k} \pmod{2017^2}$. Đặt $S_n = \sum_{j=1}^n \frac{1}{j}$, ta có
$$S_{504} = S_{2016} - \sum_{k=1}^{2016}\frac{(-1)^{k-1}}{k} - \sum_{k=1}^{1008}\frac{(-1)^{k-1}}{k}.$$
Vì $S_{2016} \equiv 0 \pmod{2017}$ và $\frac{(-1)^{k-1}}{k} \equiv \frac{1}{2017}C_{2017}^k \pmod{2017}$, bài toán quy về
$$\sum_{k=1}^{2016} C_{2017}^k + \sum_{k=1}^{1008} C_{2017}^k = \frac{3}{2}\left(2^{2017} - 2\right) = 3(2^{2016} - 1),$$
đúng như điều phải chứng minh.

### Dạng 3. Vận dụng các định lí số học về hệ số tổ hợp

**Bài toán 3.1 (Vietnam TST 2010).** Đặt $S_n = \sum_{k=0}^n (C_n^k)^2$. Chứng minh $S_{2n} + 1$ không chia hết cho $3$.

*Lời giải.* Theo Vandermonde, $S_{2n} = C_{4n}^{2n}$. Biểu diễn $2n = \sum a_i 3^i$ và $4n = \sum b_i 3^i$ ($a_i, b_i \in \{0, 1, 2\}$). Theo Lucas, $S_{2n} + 1 \equiv \prod C_{b_i}^{a_i} + 1 \pmod 3$.
- Nếu mọi $a_i \in \{0, 1\}$ thì $b_i = 2a_i$, số chỉ số $a_i = 1$ là chẵn ($2k$, do $2n$ chẵn), suy ra $S_{2n} + 1 \equiv 2^{2k} + 1 \equiv 2 \pmod 3$.
- Nếu tồn tại $a_j = 2$, lấy $j$ nhỏ nhất như vậy thì không có nhớ vào vị trí $j$, nên $b_j = 1$ và $C_{b_j}^{a_j} = C_1^2 = 0$, suy ra $S_{2n} + 1 \equiv 1 \pmod 3$.
Vậy $3 \nmid (S_{2n} + 1)$.

**Bài toán 3.2 (Belarussian MO 1999).** Tìm mọi $n \ge 2$ sao cho $C_{n-k}^k$ chẵn với mọi $k = 1, 2, \dots, \lfloor n/2 \rfloor$.

*Lời giải.* Theo định lí Lucas theo modulo $2$, $C_a^b$ lẻ khi và chỉ khi mọi chữ số $1$ trong biểu diễn nhị phân của $b$ đều xuất hiện tại vị trí chữ số $1$ của $a$. Nếu $n \ne 2^s - 1$, đặt $s = \lfloor \log_2 n \rfloor$ và chọn $k = n - (2^s - 1) \le n/2$, khi đó $C_{n-k}^k = C_{2^s-1}^k$ lẻ (mâu thuẫn). Ngược lại nếu $n = 2^s - 1$, với mọi $1 \le k \le \lfloor n/2 \rfloor$, tổng nhị phân $k + (n-k) = 2^s - 1$ không nhớ nên mọi bit $1$ của $k$ tương ứng với bit $0$ của $n-k$, suy ra $C_{n-k}^k$ chẵn. Vậy $n = 2^s - 1$ ($s \ge 2$).

**Bài toán 3.3 (Hungarian–Israel 1999).** Chứng minh hay bác bỏ: với mọi $k \ge 2$, tồn tại $n \ge 2$ sao cho $k \mid C_n^i$ với mọi $i = 1, \dots, n-1$.

*Lời giải.* Khẳng định sai: lấy $k = 4$, nếu tồn tại $n \ge 2$ thì $0 \equiv \sum_{i=1}^{n-1} C_n^i = 2^n - 2 \equiv -2 \pmod 4$, vô lí.

### Dạng 4. Vận dụng định lí RUF và hàm sinh

**Bài toán 4.1 (VMF 2013).** Chứng minh với mọi $n \ge 2$ thì $4^{n-1} \mid \displaystyle\sum_{k=0}^{n-1} C_{2n+1}^{2(n-k)} C_{n-k}^1$.

*Lời giải.* Đặt $i = n - k$, tổng bằng $S = \sum_{i=1}^n i C_{2n+1}^{2i}$. Dùng $2i C_{2n+1}^{2i} = (2n+1) C_{2n}^{2i-1}$ (hoặc biến đổi với RUF cho $(1+x)^{2n}$), ta có $2S = (2n+1)\sum_{i=1}^n C_{2n}^{2i-1} = (2n+1)\cdot 2^{2n-1}$, suy ra $S = (2n+1)\cdot 4^{n-1}$, chia hết cho $4^{n-1}$.

**Bài toán 4.2 (IMO 1974).** Chứng minh với mọi $n \in \mathbb{Z}^+$ thì $\displaystyle\sum_{k=0}^n C_{2n+1}^{2k+1} 2^{3k}$ không chia hết cho $5$.

*Lời giải.* Đổi $k \mapsto n - k$ và dùng $16 \equiv 1 \pmod 5$ ta đưa về $2^n \sum_{k=0}^n C_{2n+1}^{2k+1} 2^{3k} \equiv S_{2n+1} \pmod 5$, với $S_{2n+1} = \sum_{k=0}^n C_{2n+1}^{2k} 2^k = \frac{1}{2}\left[(1+\sqrt{2})^{2n+1} + (1-\sqrt{2})^{2n+1}\right]$. Đây là dãy $x_{m+2} = 2x_{m+1} + x_m$ ($x_0 = 1, x_1 = 1$), xét theo $\bmod 5$ dễ thấy $x_m \not\equiv 0 \pmod 5$ với mọi $m$.

**Bài toán 4.3 (Mongolia TST 2011).** Cho $p$ nguyên tố. Chứng minh $\displaystyle\sum_{k=0}^p (-1)^k C_p^k C_{p+k}^k \equiv -1 \pmod{p^3}$.

*Lời giải.* Xét hàm sinh $f(x) = \sum_{p=0}^\infty \left(\sum_{k=0}^p (-1)^k C_p^k C_{p+k}^k\right) x^p$. Đổi thứ tự tổng và dùng $\sum_{p \ge k} C_{p+k}^k x^{p-k}$ cùng khai triển $(1-x)^{-(k+1)}$, rút gọn được $f(x) = -\dfrac{1}{1-x} = -1 - x - x^2 - \dots$, suy ra thực chất tổng luôn bằng $-1$ (với mọi $p$ lẻ) hoặc đồng dư $-1 \pmod{p^3}$.

### Dạng 5. Một số bài toán khác

**Bài toán 5.1 (VMF 2013).** Cho $i, j, k \ge 0$ nguyên với $i + j \le n$. Chứng minh $2^{n-i-j} \mid \displaystyle\sum_{p=0}^n C_n^p C_p^i C_p^j$.

*Lời giải.* Không mất tổng quát giả sử $i \ge j$. Dùng $C_n^p C_p^i = C_n^i C_{n-i}^{n-p}$, xét hàm sinh $F(x) = \sum_{j=0}^n A_j x^j = C_n^i \sum_{p=0}^n C_{n-i}^{n-p} (1+x)^p = C_n^i (1+x)^i (2+x)^{n-i}$. Trong khai triển $(2+x)^{n-i}$, mọi đơn thức bậc không quá $j$ đều có hệ số chia hết cho $2^{n-i-j}$, nên $2^{n-i-j} \mid A_j$.

**Bài toán 5.2 (IMO Shortlist 2011).** Cho $p$ nguyên tố lẻ và $S_a = \frac{a}{1} + \frac{a^2}{2} + \dots + \frac{a^{p-1}}{p-1}$. Viết $S_3 + S_4 - 3S_2 = \frac{m}{n}$ ($m, n \in \mathbb{Z}$). Chứng minh $p \mid m$.

*Lời giải.* Vì $\frac{(-1)^{k-1}}{k} \equiv \frac{1}{p} C_p^k \pmod p$, ta có
$$S_a \equiv -\frac{1}{p}\sum_{k=1}^{p-1} (-a)^k C_p^k = \frac{(a-1)^p - a^p + 1}{p} \pmod p.$$
Thay vào biểu thức cần xét:
$$S_3 + S_4 - 3S_2 \equiv \frac{(2^p - 3^p + 1) + (3^p - 4^p + 1) - 3(1 - 2^p + 1)}{p} = -\frac{(2^p - 2)^2}{p} \pmod p.$$
Theo Fermat nhỏ, $p \mid (2^p - 2)$, nên $p \mid \dfrac{(2^p - 2)^2}{p}$, suy ra $p \mid m$.

## III. Bài tập đề nghị

1. *(IMO Shortlist 2008)* Chứng minh với mọi $n \ge 1$, các số $C_{2^n-1}^0, C_{2^n-1}^1, \dots, C_{2^n-1}^{2^{n-1}-1}$ lập thành một hoán vị của $\{1, 3, 5, \dots, 2^n - 1\} \pmod{2^n}$.
2. *(Bulgarian MO 2011)* Có tồn tại $1 \le k \le n - 2$ sao cho $(C_n^k)^2 + (C_n^{k+1})^2 = (C_n^{k+2})^4$?
3. *(USA TST 2000)* Viết $\dfrac{x_n}{y_n} = \dfrac{2}{1} + \dfrac{2^2}{2} + \dots + \dfrac{2^n}{n}$ với $\gcd(x_n, y_n) = 1$. Chứng minh $\left(\dfrac{2}{1} + \dfrac{2^2}{2} + \dots + \dfrac{2^n}{n}\right)\dfrac{n}{2^n} = \displaystyle\sum_{i=0}^{n-1} \dfrac{1}{C_{n-1}^i}$.
4. *(Polish Second Round 2001)* Cho $k, n > 1$ nguyên sao cho $p = 2k - 1$ nguyên tố. Chứng minh nếu $p \mid (C_n^2 - C_k^2)$ thì $p^2 \mid (C_n^2 - C_k^2)$.
5. *(Czech–Slovak Match 1999)* Chứng minh với mọi $n \ge 3$ thì $2^{n-1} \le \operatorname{lcm}(1, 2, \dots, n)$.
6. *(South Africa 1998)* Chứng minh $\gcd(C_n^1, C_n^2, \dots, C_n^{n-1})$ bằng $p$ nếu $n$ là lũy thừa của số nguyên tố $p$, và bằng $1$ trong mọi trường hợp khác.
7. *(USAMO)* Với $p$ nguyên tố, chứng minh $C_n^p \equiv \left\lfloor \dfrac{n}{p} \right\rfloor \pmod p$.
8. *(Australia MO)* Tìm số tự nhiên $k$ nhỏ nhất sao cho $\forall n \ge m$: $\dfrac{k}{m+n+1} C_{2n}^{n+m} \in \mathbb{N}$.
9. *(HSG Đắk Lắk 2011–2012)* Với $0 < m < 2011$, chứng minh $\dfrac{(m+2010)!}{m!\, 2011!}$ là số nguyên.
10. *(THTT T7/245)* Với $m, n, p \in \mathbb{N}$, $p \le m+n$, $a = \max\{0; p-m\}$, $b = \min\{p, n\}$, chứng minh $(m+n-b)!\, p!\, \displaystyle\sum_{i=a}^b C_n^i C_m^{p-i} \mid (m+n-a)!$.
11. *(Trường Đông Toán học miền Nam 2012–2013)* Với $p$ nguyên tố, chứng minh $\displaystyle\sum_{i=1}^p C_p^i C_{p+i}^i \equiv 2^p \pmod{p^2}$.
12. *(THTT T8/419)* Tìm tất cả các số nguyên dương $n, k$ thỏa mãn $C_{3n}^n = 3^n \cdot n^k$.
