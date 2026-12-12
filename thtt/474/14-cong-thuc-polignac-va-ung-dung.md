---
layout: thtt_article
title: "Công thức Polignac và ứng dụng"
slug: 14-cong-thuc-polignac-va-ung-dung
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Tuấn Ngọc (GV THPT chuyên Tiền Giang, TP Mỹ Tho, Tiền Giang)"
issue: 474
month: "12"
year: 2016
magazine_pages: "32–36"
pages: [34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/474/14-cong-thuc-polignac-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-dd-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

Trước tiên xin nhắc lại định nghĩa $v_p(x)$ như sau:

## 1. Định nghĩa số mũ đúng

Cho số nguyên $x$ và $p$ là một số nguyên tố bất kì, ta định nghĩa $v_p(x) = n$ là số mũ cao nhất của $p$ mà $p^n$ chia hết $x$. Hay nói cách khác $v_p(x)$ là số mũ của $p$ trong phân tích tiêu chuẩn của $x$. Tức là: nếu $x \neq 0$ thì $v_p(x) = n \in \mathbb{N}$ nếu $p^n \mid x$ và $p^{n+1} \nmid x$. Nếu $x = 0$ thì $v_p(0) = +\infty$. Từ định nghĩa $v_p(x)$, ta dễ dàng chứng minh được các tính chất sau đây:

Cho $x, y$ là $2$ số nguyên và $p$ là số nguyên tố bất kì. Khi đó, ta có:
- i) $v_p(xy) = v_p(x) + v_p(y)$.
- ii) Nếu $x \;\vdots\; y$ thì $v_p\left(\dfrac{x}{y}\right) = v_p(x) - v_p(y)$.
- iii) $x \;\vdots\; y \Leftrightarrow v_p(x) - v_p(y) \ge 0$, với mọi số nguyên tố $p$.
- iv) $x \;\vdots\; p^m \Leftrightarrow v_p(x) \ge m$ ($m \in \mathbb{Z}^+$).

## 2. Công thức Polignac

Cho $p$ là một số nguyên tố và $n$ là một số nguyên dương, khi đó số mũ của $p$ trong phân tích tiêu chuẩn của $n!$ là:

$$v_p(n!) = \sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right],$$

trong đó, kí hiệu $[x]$ chỉ phần nguyên của số thực $x$.

*Chứng minh.* Với mỗi số nguyên dương $i$, gọi $e_i$ là số các số chia hết cho $p^i$ trong đoạn $[1; n]$. Ta có $e_i = \left[\dfrac{n}{p^i}\right]$. Khi đó, số các số chia hết cho $p^i$ trong đoạn $[1; n]$ mà không chia hết cho $p^{i+1}$ là $f_i = e_i - e_{i+1}$. Số mũ của $p$ trong phân tích tiêu chuẩn của $n!$ là:

$$v_p(n!) = \sum_{i=1}^{+\infty} i f_i = \sum_{i=1}^{+\infty} i(e_i - e_{i+1}) = (e_1 - e_2) + 2(e_2 - e_3) + 3(e_3 - e_4) + \dots = \sum_{i=1}^{+\infty} e_i = \sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right].$$

## 3. Các tính chất

**Tính chất 1.** *Cho số nguyên dương $n$ và số nguyên tố $p$. Gọi $s_p(n)$ là tổng các chữ số biểu diễn theo hệ cơ số $p$ của $n$. Khi đó, ta có:*

$$v_p(n!) = \frac{n - s_p(n)}{p - 1}.$$

*Chứng minh.* Giả sử biểu diễn của $n$ trong hệ cơ số $p$ là: $n = a_k p^k + a_{k-1} p^{k-1} + a_{k-2} p^{k-2} + \dots + a_0$, trong đó $a_0, a_1, \dots, a_{k-1}, a_k \in \{0; 1; \dots; p - 1\}$, $k \in \mathbb{N}$.

Khi đó $\left[\dfrac{n}{p^i}\right] = 0,\; \forall i > k, i \in \mathbb{Z}$ và $\left[\dfrac{n}{p^i}\right] = a_k p^{k-i} + a_{k-1} p^{k-i-1} + \dots + a_{i+1} p + a_i,\; \forall i \le k, i \in \mathbb{N}$.

Do đó $a_i = \left[\dfrac{n}{p^i}\right] - p\left[\dfrac{n}{p^{i+1}}\right],\; \forall i = \overline{0, k}$ và $v_p(n!) = \displaystyle\sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right] = \sum_{i=1}^k \left[\frac{n}{p^i}\right]$. Suy ra:

$$s_p(n) = \sum_{i=0}^k a_i = \sum_{i=0}^k \left(\left[\frac{n}{p^i}\right] - p\left[\frac{n}{p^{i+1}}\right]\right) = n - (p - 1)\sum_{i=1}^k \left[\frac{n}{p^i}\right] = n - (p - 1)v_p(n!) \Rightarrow \text{đpcm.}$$

Khi $p = 2$ thì ta có hệ quả sau:
- **Hệ quả 1.** $v_2(n!) = n - s_2(n)$.

Vì $s_p(n) \ge 1$ và $p - 1 \ge 1$ nên ta có thêm $2$ hệ quả sau:
- **Hệ quả 2.** $v_p(n!) \le \dfrac{n - 1}{p - 1}$. Dấu “$=$” xảy ra $\Leftrightarrow s_p(n) = 1 \Leftrightarrow n$ là một lũy thừa của $p$.
- **Hệ quả 3.** $v_p(n!) < n$.

**Tính chất 2.** *Cho $p$ là một số nguyên tố và $n, k$ là hai số nguyên dương. Khi đó ta có:*

$$v_p\big((n + k)!\big) \ge v_p(n!) + v_p(k!).$$

*Chứng minh.* Thật vậy, theo tính chất phần nguyên, với mọi số thực $x, y$, ta có $[x] + [y] \le [x + y]$. Do đó $\left[\dfrac{n + k}{p^i}\right] \ge \left[\dfrac{n}{p^i}\right] + \left[\dfrac{k}{p^i}\right],\; \forall i \in \mathbb{Z}^+ \Rightarrow v_p\big((n + k)!\big) \ge v_p(n!) + v_p(k!)$.

**Tính chất 3.** *Cho $p$ là số nguyên tố và $n, m \in \mathbb{N}^*$ sao cho $n < p^{m+1}$. Khi đó ta có: $v_p(C_n^k) \le m,\; \forall k \le n, k \in \mathbb{N}$.*

*Chứng minh.* Với $i \ge m + 1$ thì $\left[\dfrac{n}{p^i}\right] = \left[\dfrac{k}{p^i}\right] = \left[\dfrac{n - k}{p^i}\right] = 0,\; \forall k \le n, k \in \mathbb{N}$. Vì $C_n^k = \dfrac{n!}{k!(n - k)!}$ nên:

$$v_p(C_n^k) = \sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right] - \sum_{i=1}^{+\infty} \left[\frac{k}{p^i}\right] - \sum_{i=1}^{+\infty} \left[\frac{n - k}{p^i}\right] = \sum_{i=1}^m \left[\frac{n}{p^i}\right] - \sum_{i=1}^m \left[\frac{k}{p^i}\right] - \sum_{i=1}^m \left[\frac{n - k}{p^i}\right].$$

Ta chứng minh $\forall x, y \in \mathbb{R},\; [x + y] - [x] - [y] \le 1$. Thật vậy, hàm phần nguyên là hàm không giảm; vì $y < [y] + 1 \Rightarrow x + y < x + [y] + 1 \Rightarrow [x + y] \le [x + [y] + 1] = [x] + [y] + 1 \Rightarrow$ đpcm.

Như vậy $\left[\dfrac{n}{p^i}\right] - \left[\dfrac{k}{p^i}\right] - \left[\dfrac{n - k}{p^i}\right] = \left[\dfrac{k + (n - k)}{p^i}\right] - \left[\dfrac{k}{p^i}\right] - \left[\dfrac{n - k}{p^i}\right] \le 1,\; \forall i = \overline{1, m}$. Do đó $v_p(C_n^k) \le m$.

**Tính chất 4.** *Cho $n$ là một số nguyên dương và $p$ là một ước nguyên tố bất kì của $C_{2n}^n$. Đặt $m = v_p(C_{2n}^n)$. Khi đó ta có: $p^m \le 2n$.*

*Chứng minh.* Giả sử ngược lại, $p^m > 2n$. Khi đó $p^m > n \Rightarrow \left[\dfrac{2n}{p^i}\right] = \left[\dfrac{n}{p^i}\right] = 0,\; \forall i \ge m, i \in \mathbb{Z}$. Ta có $C_{2n}^n = \dfrac{(2n)!}{n!n!}$, suy ra:

$$m = v_p(C_{2n}^n) = \sum_{i=1}^{+\infty} \left[\frac{2n}{p^i}\right] - 2\sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right] = \sum_{i=1}^{m-1} \left(\left[\frac{2n}{p^i}\right] - 2\left[\frac{n}{p^i}\right]\right) \qquad (*)$$

Với $x \in \mathbb{R}$ bất kì thì ta có $[2x] = 2x - \{2x\} = 2([x] + \{x\}) - \{2x\} = 2[x] + 2\{x\} - \{2x\} \le 2[x] + 2\{x\} < 2[x] + 2 \Rightarrow [2x] - 2[x] \le 1$ (do $[2x] - 2[x]$ là số nguyên). Do đó, từ $(*)$ suy ra $m \le m - 1$ (mâu thuẫn). Vậy $p^m \le 2n$.

## 4. Một số thí dụ ứng dụng

### a. Các bài toán chia hết

**Thí dụ 1.** *Chứng minh rằng: tích của $k$ số nguyên dương liên tiếp chia hết cho $k!$.*

*Lời giải.* Gọi $k$ số nguyên dương liên tiếp là $n + 1, n + 2, \dots, n + k$, trong đó $n$ là số tự nhiên. Ta có:

$$\frac{(n + 1)(n + 2)\cdots(n + k)}{k!} = \frac{(1\cdot 2\cdot 3\cdots n)(n + 1)(n + 2)\cdots(n + k)}{(1\cdot 2\cdot 3\cdots n)\cdot k!} = \frac{(n + k)!}{n!\cdot k!}.$$

Gọi $p$ là số nguyên tố bất kì, theo tính chất 2 ta có $v_p\big((n + k)!\big) \ge v_p(n!) + v_p(k!)$. Vậy $\dfrac{(n + 1)(n + 2)\cdots(n + k)}{k!} = \dfrac{(n + k)!}{n!\cdot k!}$ là số nguyên. Suy ra đpcm. *(Chú ý: $\dfrac{(n + k)!}{n!\cdot k!} = C_{n+k}^k$ là một số nguyên — cách chứng minh bằng tổ hợp.)*

**Thí dụ 2.** *Cho $p$ là một số nguyên tố. Chứng minh rằng: nếu $n = p^s$ ($s \in \mathbb{Z}^+$) thì với mọi $k, 1 \le k < n$, $C_n^k \;\vdots\; p$. Điều ngược lại có đúng không?*

*Lời giải.* Giả sử $n = p^s$ ($s \in \mathbb{Z}^+$), ta cần chứng minh $v_p(C_n^k) \ge 1$. Thật vậy, ta có $v_p(C_n^k) = \displaystyle\sum_{i=1}^{+\infty} \left[\frac{n}{p^i}\right] - \sum_{i=1}^{+\infty} \left[\frac{k}{p^i}\right] - \sum_{i=1}^{+\infty} \left[\frac{n - k}{p^i}\right]$.
- Với mọi $i \neq s$ thì $\left[\dfrac{n}{p^i}\right] \ge \left[\dfrac{k}{p^i}\right] + \left[\dfrac{n - k}{p^i}\right]$.
- Với $i = s$ thì $\left[\dfrac{n}{p^s}\right] = 1$, $\left[\dfrac{k}{p^s}\right] = \left[\dfrac{n - k}{p^s}\right] = 0$ (do $0 < k, n - k < n = p^s$).

Do đó $v_p(C_n^k) \ge 1$. Suy ra đpcm.

Điều ngược lại cũng đúng. Thật vậy, giả sử phản chứng $n$ không có dạng $p^s$. Khi đó, chọn $m = [\log_p n] \Rightarrow \log_p n - 1 < m < \log_p n \Leftrightarrow p^m < n < p^{m+1}$. Xét $k = p^m < n$. Ta chứng minh $C_n^k \not\vdots\; p$.
- Với $i \ge m + 1$ thì $\left[\dfrac{n}{p^i}\right] = \left[\dfrac{k}{p^i}\right] = \left[\dfrac{n - k}{p^i}\right] = 0$.
- Với $i \le m$ thì $\dfrac{k}{p^i}$ là một số nguyên, nên $\left[\dfrac{n}{p^i}\right] = \left[\dfrac{k + n - k}{p^i}\right] = \dfrac{k}{p^i} + \left[\dfrac{n - k}{p^i}\right] = \left[\dfrac{k}{p^i}\right] + \left[\dfrac{n - k}{p^i}\right]$.

Vậy $v_p(C_n^k) = 0$, do đó $C_n^k \not\vdots\; p$. Ta có đpcm.

**Thí dụ 3 (IMO 1972).** *Chứng minh rằng: với mọi số nguyên dương $m, n$ ta có $(2m)!(2n)!$ chia hết cho $m!n!(m + n)!$.*

*Lời giải.* Giả sử $p$ là số nguyên tố bất kì. Ta cần chứng minh $v_p\big((2m)!(2n)!\big) \ge v_p\big(m!n!(m + n)!\big) \Leftrightarrow v_p\big((2m)!\big) + v_p\big((2n)!\big) \ge v_p(m!) + v_p(n!) + v_p\big((m + n)!\big)$.

Ta chứng minh: $\forall x, y \in \mathbb{R},\; [2x] + [2y] \ge [x] + [y] + [x + y]$ $(*)$.

Thật vậy, đặt $u = \{x\}, v = \{y\}$. Ta có $0 \le u, v < 1$ và $x = [x] + u, y = [y] + v$. Suy ra $[2x] = 2[x] + [2u]$, $[2y] = 2[y] + [2v]$, $[x + y] = [x] + [y] + [u + v]$. Do đó $(*) \Leftrightarrow [2u] + [2v] \ge [u + v]$ $(**)$.
- TH1: $0 \le u + v < 1$. Khi đó $[u + v] = 0$ nên $(**)$ hiển nhiên đúng.
- TH2: $1 \le u + v < 2$. Khi đó $[u + v] = 1$ và trong $2$ số $u, v$ phải có ít nhất $1$ số $\ge \dfrac{1}{2}$. Không mất tính tổng quát, giả sử $u \ge \dfrac{1}{2} \Rightarrow 1 \le 2u < 2 \Rightarrow [2u] + [2v] = 1 + [2v] \ge 1 = [u + v]$.

Vậy $(**)$ đúng $\Rightarrow (*)$ đúng. Do đó $\left[\dfrac{2m}{p^i}\right] + \left[\dfrac{2n}{p^i}\right] \ge \left[\dfrac{m}{p^i}\right] + \left[\dfrac{n}{p^i}\right] + \left[\dfrac{m + n}{p^i}\right],\; \forall i \in \mathbb{Z}^+ \Rightarrow v_p\big((2m)!\big) + v_p\big((2n)!\big) \ge v_p(m!) + v_p(n!) + v_p\big((m + n)!\big)$. Như vậy ta có đpcm.

**Thí dụ 4.** *Chứng minh rằng: $n!$ không chia hết cho $2^n$ với mọi số nguyên dương $n$.*

*Lời giải.* Theo hệ quả 3 ta có $v_2(n!) < n$ nên ta có đpcm.

**Thí dụ 5.** *Tìm tất cả số nguyên dương $n$ sao cho $n!$ chia hết cho $2^{n-1}$.*

*Lời giải.* Giả sử biểu diễn của $n$ trong hệ nhị phân là $n = a_k 2^k + a_{k-1} 2^{k-1} + \dots + a_0$, trong đó $a_0, a_1, \dots, a_{k-1} \in \{0; 1\}$, $k \in \mathbb{N}$ và $a_k = 1$. Theo hệ quả 1 ta có $v_2(n!) = n - \displaystyle\sum_{i=0}^k a_i = n - 1 - \sum_{i=0}^{k-1} a_i$. Do đó $n! \;\vdots\; 2^{n-1} \Leftrightarrow v_2(n!) \ge n - 1 \Leftrightarrow \displaystyle\sum_{i=0}^{k-1} a_i \le 0 \Leftrightarrow a_i = 0,\; \forall i = \overline{0, k - 1} \Leftrightarrow n = 2^k,\; k \in \mathbb{N}$.

**Thí dụ 6.** *Giả sử $n$ và $m$ là hai số tự nhiên sao cho $m$ không có ước nguyên tố nào nhỏ hơn hoặc bằng $n$. Chứng minh rằng:*

$$M = (m - 1)(m^2 - 1)(m^3 - 1)\cdots(m^{n-1} - 1) \;\vdots\; n!.$$

*Lời giải.* Xét số nguyên tố $p$ bất kì, $p \le n$. Theo giả thiết ta có $(p, m) = 1$. Theo định lí Fermat ta có $m^{p-1} - 1 \;\vdots\; p \Rightarrow m^{k(p-1)} - 1 \;\vdots\; p,\; \forall k \in \mathbb{Z}^+$. Số các số là bội của $(p - 1)$ không vượt quá $(n - 1)$ là $\left[\dfrac{n - 1}{p - 1}\right]$. Do đó $v_p(M) \ge \left[\dfrac{n - 1}{p - 1}\right]$. Mặt khác, theo hệ quả 2 ta có $v_p(n!) \le \dfrac{n - 1}{p - 1}$, suy ra $v_p(n!) \le \left[\dfrac{n - 1}{p - 1}\right]$ (vì $\left[\dfrac{n - 1}{p - 1}\right]$ là số nguyên lớn nhất không vượt quá $\dfrac{n - 1}{p - 1}$). Suy ra $v_p(n!) \le v_p(M)$, từ đó ta có đpcm.

**Thí dụ 7 (India 2000).** *Cho $n$ và $m$ là hai số tự nhiên sao cho $m \le \dfrac{n^2}{4}$ và $m$ không có ước nguyên tố nào lớn hơn $n$. Chứng minh rằng $n! \;\vdots\; m$.*

*Lời giải.* Gọi $p$ là một ước nguyên tố bất kì của $m$. Ta cần chứng minh $v_p(n!) \ge v_p(m)$. Ta xét các trường hợp sau:
- **TH1:** $v_p(m) = 2s$, tức là $m = p^{2s}\cdot q$, với $q$ là số tự nhiên, $(p, q) = 1$. Khi đó $n \ge 2\sqrt{m} \ge 2p^s \Rightarrow v_p(n!) \ge \left[\dfrac{n}{p}\right] \ge 2p^{s-1} \ge 2s = v_p(m)$ (vì $p^{s-1} \ge 2^{s-1} = (1 + 1)^{s-1} \ge 1 + s - 1 = s$).
- **TH2:** $v_p(m) = 2s + 1$, tức là $m = p^{2s+1}\cdot q$, với $q$ là số tự nhiên, $(p, q) = 1$. Khi đó $n \ge 2\sqrt{m} \ge 2p^s\sqrt{p}$.
  + Nếu $n > 4p^s$ thì $v_p(n!) \ge \left[\dfrac{n}{p}\right] \ge 4p^{s-1} > 2s + 1 = v_p(m)$ (vì $4p^{s-1} \ge 4\cdot 2^{s-1} = 2\cdot 2^s = 2(1 + 1)^s \ge 2(1 + s) > 2s + 1$).
  + Nếu $n \le 4p^s$, khi đó $2p^s\sqrt{p} \le n \le 4p^s \Rightarrow \sqrt{p} \le 2 \Rightarrow 2\sqrt{p} \ge p$. Do đó $n \ge 2p^s\sqrt{p} \ge p^{s+1}$. Suy ra:
    $$v_p(n!) \ge \left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \dots + \left[\frac{n}{p^{s+1}}\right] \ge p^s + p^{s-1} + \dots + p + 1 \ge 2^s + 2^{s-1} + \dots + 2 + 1 = 2^{s+1} - 1 \ge 2s + 1 = v_p(m).$$

Vậy trong mọi trường hợp ta đều có $v_p(n!) \ge v_p(m)$. Do đó $n! \;\vdots\; m$.

### b. Các bài toán về phương trình nghiệm nguyên

**Thí dụ 8.** *Tìm tất cả các số nguyên dương $m$ và số nguyên tố $p$ sao cho $(p - 2)! - 1 = p^m$.*

*Lời giải.* Ta có $p^m > 1$ nên $(p - 2)! > 2 \Rightarrow p \ge 5$.

*Nhận xét:* nếu $p > 5$ thì $(p - 1) \mid (p - 2)!$. Thật vậy, ta xét $2$ trường hợp sau:
- TH1: Nếu $p > 5$ và $p - 1$ có ít nhất $2$ ước nguyên tố. Khi đó $p - 1 = q_1^{r_1}\cdots q_k^{r_k}$, trong đó $q_i$ là số nguyên tố và $k > 1$ thì $q_i^{r_i} \le p - 2,\; \forall i = 1, 2, \dots, k \Rightarrow p - 1 = q_1^{r_1}\cdots q_k^{r_k} \mid (p - 2)!$.
- TH2: Nếu $p > 5$ và $p - 1$ chỉ có $1$ ước nguyên tố là $2$ thì $p - 1 = 2^n, n \ge 4$. Khi đó:
  $$v_2\big((p - 2)!\big) = v_2\big((2^n - 1)!\big) = \sum_{i=1}^{+\infty} \left[\frac{2^n - 1}{2^i}\right] \ge \left[\frac{2^n - 1}{2}\right] + \left[\frac{2^n - 1}{4}\right] = 2^{n-1} - 1 + 2^{n-2} - 1$$
  $$= 2^{n-1} + 2^{n-2} - 2 > 2^{n-1} = (1 + 1)^{n-1} > 1 + n - 1 = n, \quad \forall n \ge 4.$$
  Do đó $(p - 1) \mid (p - 2)!$.

Như vậy, nếu $p > 5$ thì $p^m + 1 = (p - 2)! \;\vdots\; p - 1 \Rightarrow (p^m - 1) + 2 \;\vdots\; p - 1$. Vì $p^m - 1 \;\vdots\; p - 1$ nên suy ra $2 \;\vdots\; p - 1$ (vô lí). Như vậy $p = 5$. Khi đó ta có $5 = 5^m \Leftrightarrow m = 1$. Kết luận: $p = 5$ và $m = 1$.

**Thí dụ 9.** *Cho số tự nhiên $n \ge 2$. Chứng minh rằng phương trình:*

$$\frac{x^n}{n!} + \frac{x^{n-1}}{(n - 1)!} + \dots + \frac{x^2}{2!} + \frac{x}{1!} + 1 = 0$$

*không có nghiệm hữu tỉ.*

*Lời giải.* Giả sử phản chứng phương trình đã cho có nghiệm hữu tỉ $\alpha$. Khi đó $\alpha$ là nghiệm của đa thức:

$$P(x) = x^n + n x^{n-1} + \dots + \frac{n!}{k!}x^k + \dots + \frac{n!}{2!}x^2 + \frac{n!}{1!}x + n!.$$

Do $P(x)$ là đa thức bậc $n$ có hệ số nguyên và hệ số của $x^n$ là $1$ nên $\alpha$ là số nguyên. Ta có:

$$\alpha^n + n\alpha^{n-1} + \dots + \frac{n!}{k!}\alpha^k + \dots + \frac{n!}{2!}\alpha^2 + \frac{n!}{1!}\alpha + n! = 0 \qquad (1)$$

Gọi $p$ là một ước nguyên tố của $n$. Từ $(1)$ ta có $\alpha^n \;\vdots\; p \Rightarrow \alpha \;\vdots\; p$ $(2)$. Với mỗi $k = \overline{1, n}$, đặt $r_k = v_p(k!)$. Theo hệ quả 3 ta có $r_k < k \Rightarrow r_k \le k - 1$. Từ $(2)$ ta có $v_p(\alpha^k) \ge k$. Suy ra:

$$v_p\left(\frac{n!}{k!}\cdot\alpha^k\right) = v_p(n!) - v_p(k!) + v_p(\alpha^k) = r_n - r_k + v_p(\alpha^k) \ge r_n - k + 1 + k = r_n + 1$$

$$\Rightarrow \frac{n!}{k!}\cdot\alpha^k \;\vdots\; p^{r_n + 1}, \quad \forall k = \overline{1, n}.$$

Do đó, từ $(1)$ suy ra $n! \;\vdots\; p^{r_n + 1} \Rightarrow r_n = v_p(n!) \ge r_n + 1$. Điều này mâu thuẫn. Vậy điều giả sử sai nên ta có đpcm.

### c. Các bài toán về bội chung nhỏ nhất

**Thí dụ 10.** *Cho $n$ là số tự nhiên và $a_k = (n + 1)C_n^k$, với $k = 0, 1, \dots, n$. Chứng minh rằng $[a_0, a_1, \dots, a_n] = [1, 2, \dots, n + 1]$, trong đó kí hiệu $[x, y]$ chỉ bội chung nhỏ nhất của $2$ số nguyên $x$ và $y$.*

*Lời giải.* Ta biết rằng nếu $a = p_1^{m_1} p_2^{m_2}\cdots p_k^{m_k}$, $b = p_1^{s_1} p_2^{s_2}\cdots p_k^{s_k}$ thì $[a, b] = p_1^{\max\{m_1, s_1\}}\cdots p_k^{\max\{m_k, s_k\}}$.

Đặt $m = [1, 2, \dots, n + 1]$. Giả sử $p$ là một ước nguyên tố bất kì của $m$ và $v_p(m) = \alpha \Rightarrow \exists\, i \in \overline{1, n + 1}: p^\alpha \mid i$ và $n + 1 < p^{\alpha + 1} \Rightarrow p^\alpha \le i \le n + 1 < p^{\alpha + 1}$ và do đó $n < p^{\alpha + 1}$. Ta cần chứng minh $v_p(a_i) \le v_p(m),\; \forall i = \overline{0, n}$ và $\exists\, i_0 \in \overline{0, n}: v_p(a_{i_0}) = v_p(m)$.

Thật vậy, giả sử $\exists\, k \in \overline{0, n}: v_p(a_k) > v_p(m) = \alpha$. Do $a_k = (n + 1)C_n^k \Rightarrow v_p(n + 1) + v_p(C_n^k) > \alpha \Rightarrow v_p(n + 1) > \alpha - v_p(C_n^k) \ge 0$ (theo tính chất 3) $\Rightarrow v_p(n + 1) \ge 1 \Rightarrow n + 1 \;\vdots\; p$.

Ta có $a_k = (n + 1)C_n^k = (n + 1)\dfrac{n!}{k!(n - k)!} = (n - k + 1)\dfrac{(n + 1)!}{k!(n + 1 - k)!} = (n - k + 1)C_{n+1}^k$ và $a_k = (k + 1)C_{n+1}^{k+1}$.

Tương tự theo tính chất 3 ta cũng có $v_p(n - k + 1) \ge 1 \Rightarrow n - k + 1 \;\vdots\; p$ và $v_p(k + 1) \ge 1 \Rightarrow k + 1 \;\vdots\; p$. Do đó $k = n + 1 - (n - k + 1) \;\vdots\; p \Rightarrow 1 = (k + 1) - k \;\vdots\; p$ (vô lí).

Vậy $v_p(a_i) \le v_p(m),\; \forall i = \overline{0, n}$. Hơn nữa, với $i_0 = p^\alpha - 1 \le n$ thì $a_{i_0} = (i_0 + 1)C_{n+1}^{i_0 + 1} = p^\alpha C_{n+1}^{p^\alpha}$. Ta có $v_p(a_{i_0}) = v_p(p^\alpha) + v_p(C_{n+1}^{p^\alpha}) = \alpha + v_p(C_{n+1}^{p^\alpha})$. Ta chứng minh $v_p(C_{n+1}^{p^\alpha}) = 0$. Thật vậy, vì $p^\alpha \le n + 1 < p^{\alpha + 1}$ nên:
- Với $i \ge \alpha + 1$ thì $\left[\dfrac{n + 1}{p^i}\right] = \left[\dfrac{p^\alpha}{p^i}\right] = \left[\dfrac{n + 1 - p^\alpha}{p^i}\right] = 0$.
- Với $i \le \alpha$ thì $\dfrac{p^\alpha}{p^i}$ là một số nguyên, nên $\left[\dfrac{n + 1}{p^i}\right] = \left[\dfrac{p^\alpha + n + 1 - p^\alpha}{p^i}\right] = \dfrac{p^\alpha}{p^i} + \left[\dfrac{n + 1 - p^\alpha}{p^i}\right] = \left[\dfrac{p^\alpha}{p^i}\right] + \left[\dfrac{n + 1 - p^\alpha}{p^i}\right]$.

Vậy $v_p(C_{n+1}^{p^\alpha}) = 0$. Suy ra $v_p(a_{i_0}) = \alpha$. Như vậy $[a_0, a_1, \dots, a_n] = [1, 2, \dots, n + 1]$.

**Thí dụ 11 (Czech – Slovak 1999).** *Chứng minh rằng $[1, 2, 3, \dots, n + 1] \ge 2^n$ với mọi số nguyên dương $n \ge 1$.*

*Lời giải.* Ta có $C_n^k \le C_n^{\left[\frac{n+1}{2}\right]},\; \forall n \ge 1, 0 \le k \le n$ (do số hạng lớn nhất trong khai triển $(1 + 1)^n$ là $C_n^{\left[\frac{n+1}{2}\right]}$). Do đó:

$$2^n = (1 + 1)^n = \sum_{k=0}^n C_n^k \le (n + 1)C_n^{\left[\frac{n+1}{2}\right]} \qquad (1)$$

Theo thí dụ 10 ta có $[1, 2, 3, \dots, n + 1] = [a_0, a_1, \dots, a_n]$, trong đó $a_k = (n + 1)C_n^k, k = 0, 1, 2, \dots, n$. Vì vậy $[1, 2, 3, \dots, n + 1] \;\vdots\; (n + 1)C_n^{\left[\frac{n+1}{2}\right]} \Rightarrow [1, 2, 3, \dots, n + 1] \ge (n + 1)C_n^{\left[\frac{n+1}{2}\right]}$ $(2)$. Từ $(1)$ và $(2) \Rightarrow [1, 2, 3, \dots, n + 1] \ge 2^n$.

### d. Các bài toán số học khác

**Thí dụ 12 (VMO – Bảng B – 2002).** *Tìm tất cả các số nguyên dương $n$ thỏa mãn điều kiện $C_{2n}^n = (2n)^k$, trong đó $k$ là số các ước nguyên tố của $C_{2n}^n$.*

*Lời giải.* Giả sử $p$ là một ước nguyên tố bất kì của $C_{2n}^n$. Đặt $m = v_p(C_{2n}^n)$. Theo tính chất 4 ta có $p^m \le 2n$. Suy ra $C_{2n}^n \le (2n)^k$. Dấu “$=$” xảy ra khi $k = 1$ (với mọi ước nguyên tố $p$ thì $p^m = 2n$, điều này chỉ có thể khi $2n$ là lũy thừa của $p$ và $k = 1$). Khi đó $C_{2n}^n = 2n \Rightarrow C_{2n}^n \;\vdots\; 2$ và $C_{2n}^n$ chỉ có $1$ ước nguyên tố là $2$. Do đó $C_{2n}^n = 2^s, s \in \mathbb{Z}^+$. Nên $n$ cũng có dạng $n = 2^l, l \in \mathbb{N}$. Theo hệ quả 1, ta có:

$$s = v_2(C_{2n}^n) = v_2\big((2n)!\big) - 2v_2(n!) = 2n - 1 - 2(n - 1) = 1 \Rightarrow C_{2n}^n = 2 \text{ và } n = 1.$$

**Thí dụ 13.** *Tìm tất cả các số nguyên dương $n$ để $C_{2n}^n$ chia hết cho $4$.*

*Lời giải.* Gọi $s_2(n)$ là tổng các chữ số biểu diễn của $n$ trong hệ nhị phân. Giả sử biểu diễn của $n$ trong hệ nhị phân là $n = a_k 2^k + a_{k-1} 2^{k-1} + \dots + a_0$ ($a_i \in \{0; 1\}$). Khi đó $2n = a_k 2^{k+1} + a_{k-1} 2^k + \dots + a_0\cdot 2$. Do đó $s_2(2n) = a_k + a_{k-1} + \dots + a_0 = s_2(n)$. Theo hệ quả 1 ta có:

$$v_2(C_{2n}^n) = v_2\big((2n)!\big) - 2v_2(n!) = 2n - s_2(2n) - 2(n - s_2(n)) = 2s_2(n) - s_2(2n) = s_2(n).$$

Do đó $C_{2n}^n \;\vdots\; 4 \Leftrightarrow v_2(C_{2n}^n) \ge 2 \Leftrightarrow s_2(n) \ge 2 \Leftrightarrow n$ không phải là một lũy thừa của $2$.

**Thí dụ 14.** *Chứng minh rằng nếu $(n - 1)!$ chia hết cho $n$ thì $n$ không phải là số nguyên tố.*

*Lời giải.* Giả sử phản chứng $n$ là số nguyên tố. Khi đó theo tính chất 1 ta có $v_n(n!) = \dfrac{n - s_n(n)}{n - 1} = \dfrac{n - 1}{n - 1} = 1$. Mà $(n - 1)!$ chia hết cho $n$ nên $n!$ chia hết cho $n^2 \Rightarrow v_n(n!) \ge 2$ (mâu thuẫn). Vậy $n$ không là số nguyên tố.

## Bài tập rèn luyện

1. Chứng minh rằng $1300!$ chia hết cho $169^{53}$.
2. Tìm lũy thừa cao nhất $k$ của $7$ mà $2016!$ có thể chia hết cho $7^k$.
3. *(Olympic Moscow, Vòng 1, 1940)* Hỏi $100!$ có tận cùng bằng bao nhiêu chữ số $0$?
4. *(Thi học sinh giỏi bang New York, 1985. Câu hỏi đồng đội)* Có bao nhiêu số nguyên dương $n$ sao cho $n!$ có tận cùng bởi $25$ chữ số $0$?
5. *(Olympic 30.4 lần thứ 14, 2008)* Có bao nhiêu số nguyên dương $n$ không vượt quá $2008$ thỏa mãn $C_{2n}^n$ không là bội của $4$?
6. *(Thi học sinh giỏi các vùng của Mĩ, 1986. Câu hỏi cá nhân)* Tìm số nguyên dương nhỏ nhất $N$ sao cho $N!$ chia hết cho $12^{12}$.
7. *(Thi học sinh giỏi Quốc gia, 1995)* Tìm số tự nhiên lớn nhất $k$ thỏa mãn điều kiện $(1994!)^{1995}$ chia hết cho $1995^k$.
8. *(Thi học sinh giỏi bang New York, 1986)* Khi biểu diễn trong hệ đếm cơ số $8$, $N!$ được kết thúc bởi đúng $21$ chữ số $0$. Hãy tìm số nguyên dương lớn nhất $N$ có tính chất này (tìm biểu diễn của $N$ trong cơ số $10$).
9. Cho $n$ là một số nguyên dương thỏa mãn $n!$ có đúng $2002$ chữ số $0$ đứng tận cùng. Chứng minh rằng $n \le 8024$.
