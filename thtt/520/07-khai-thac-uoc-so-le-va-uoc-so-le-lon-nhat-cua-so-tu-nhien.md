---
layout: thtt_article
title: "Khai thác ước số lẻ và ước số lẻ lớn nhất của số tự nhiên"
slug: "07-khai-thac-uoc-so-le-va-uoc-so-le-lon-nhat-cua-so-tu-nhien"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thời (GV THPT chuyên Lê Thánh Tông, Quảng Nam)"
issue: 520
month: 10
year: 2020
magazine_pages: "31–35"
pages: "31–35"
lang: vi
permalink: /thtt/520/07-khai-thac-uoc-so-le-va-uoc-so-le-lon-nhat-cua-so-tu-nhien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. Một số khái niệm và tính chất

*Nhận xét.* Mọi số nguyên dương đều có ước số lẻ. Trong bài viết này khai thác một số tính chất của ước số lẻ của số nguyên dương.

**Khái niệm.** Mọi số nguyên dương $n$ đều có ước số lẻ, trong các ước lẻ đó luôn tồn tại ước số lẻ lớn nhất ta ký hiệu là $L(n)$.

Ta có thể biểu diễn một số nguyên dương $n$ bất kỳ dưới dạng sau: $n = 2^k \cdot \ell$ với $k \in \mathbb{N}$ và $\ell$ là ước số lẻ lớn nhất. Khi đó $L(n) = \ell$.

*Nhận xét:*
- Mọi số nguyên dương $n$ luôn tồn tại $L(n)$, và $1 \le L(n) \le n$.
- $L(n) \mid n, \; \forall n \in \mathbb{N}^*$.

**Một số tính chất của ước lẻ:**
- $L(2n) = L(n), \; \forall n \in \mathbb{N}^*$.
- $L(2n+1) = 2n+1$.
- Mọi ước số lẻ của $n$ đều là ước của $L(n)$.
- $L(n)$ là một hàm trên tập $\mathbb{N}^*$, hàm $L(n)$ có tính chất nhân tính: $L(a \cdot b) = L(a) \cdot L(b), \; \forall a, b \in \mathbb{N}^*$.

**Ta có một số hệ quả sau:**
- Nếu có $L(n) = n$ thì $n$ là số lẻ.
- Khi $p$ là số nguyên tố lớn hơn $2$ thì $L(p) = p$. Đặc biệt $L(p) = 1 \Leftrightarrow p = 2$.
- Với mọi số tự nhiên $n$ thì $n \cdot L(n)$ là số chính phương hoặc bằng $2$ lần của số chính phương. (Vì $n = 2^k \cdot \ell$, nếu $k$ chẵn thì $n \cdot L(n) = 2^k \cdot \ell^2 = a^2$, nếu $k$ lẻ thì $n \cdot L(n) = 2 \cdot (2^{k-1}\ell^2) = 2a^2$).
- $L(2^n) = 1, \; \forall n \in \mathbb{N}^*$.

---

## II. Một số thí dụ

**Thí dụ 1.** *Trong tập các số tự nhiên từ $2$ đến $2018$ ta chọn $1010$ số bất kỳ và lập nên tập con $M = \{a_1; a_2; \dots; a_{1010}\}$. Chứng minh trong $M$ luôn tìm được $2$ số sao cho số này chia hết cho số kia.*

*Lời giải.* Với các số của tập $M$ ta luôn biểu diễn được $a_i = 2^{k_i} \cdot b_i \; (i = \overline{1; 1010})$, $b_i$ là ước số lẻ lớn nhất của số $a_i$ và $1 \le b_i \le 2017 \; (k_i \in \mathbb{N})$. Do đó có $1010$ ước số lẻ lớn nhất của các phần tử tập $M$. Mà từ $1$ đến $2017$ có $1009$ số lẻ, nên theo nguyên lý Dirichlet luôn tồn tại ít nhất $2$ số bằng nhau, chẳng hạn $b_k = b_l$. Giả sử $a_k > a_l$, khi đó $a_k$ chia hết cho $a_l$.

**Thí dụ 2.** *Một số tự nhiên $n$ có số các ước số gấp $3$ lần số lượng ước số lẻ của nó. Chứng minh tích $n \cdot L(n)$ là số chính phương, với $L(n)$ là ước số lẻ lớn nhất của $n$.*

*Lời giải.* Ta có phân tích chuẩn của số tự nhiên $n = 2^m \cdot p_1^{\alpha_1} \cdot p_2^{\alpha_2} \cdots p_k^{\alpha_k}$, $m \in \mathbb{N}, \; \alpha_i \in \mathbb{N}, \; i = \overline{1; k}$ với $p_i$ là các số nguyên tố lẻ. Như vậy ước số lẻ lớn nhất của $n$ là $L(n) = p_1^{\alpha_1} \cdot p_2^{\alpha_2} \cdots p_k^{\alpha_k}$.

Số lượng các ước số lẻ của $n$ là:
$$\tau(L(n)) = (\alpha_1+1)(\alpha_2+1)\cdots(\alpha_k+1).$$
Ta có số các ước số của $n$ là:
$$\tau(n) = \tau(2^m) \cdot \tau(L(n)) = (m+1)\tau(L(n)) \quad (\text{hàm } \tau(n) \text{ nhân tính}).$$
Mà theo giả thiết $\tau(n) = 3 \cdot \tau(L(n))$ nên suy ra $m = 2$. Do đó
$$n \cdot L(n) = 2^2 \cdot p_1^{2\alpha_1} \cdot p_2^{2\alpha_2} \cdots p_k^{2\alpha_k} = \left(2 \cdot p_1^{\alpha_1} \cdot p_2^{\alpha_2} \cdots p_k^{\alpha_k}\right)^2$$
là số chính phương.

**Thí dụ 3.** *Tìm tất cả các số nguyên tố $p$ có dạng $p = n^n + 1 \; (n \in \mathbb{N}^*)$, biết $p$ có không nhiều hơn $19$ chữ số.*

*Lời giải.* Đặt $n = 2^k \cdot \ell \; (k \in \mathbb{N}, \; \ell \text{ lẻ}) \Rightarrow p = n^{2^k \cdot \ell} + 1 = \left(n^{2^k}\right)^\ell + 1 \;\vdots\; \left(n^{2^k} + 1\right)$.

Do $p \in \mathbb{P}$ nên $\ell = 1$. Suy ra $n = 2^k$.

- Nếu $k = 0$ thì $n = 1, \; p = 2$ thỏa mãn.
- Nếu $k \ge 1$ lại tiếp tục đặt $k = 2^t \cdot a \; (t \in \mathbb{N}, \; a \text{ lẻ})$, khi đó $p = \left(2^{2^t \cdot a}\right)^n + 1 = \left(2^{2^t \cdot n}\right)^a + 1 \;\vdots\; 2^{2^t \cdot n} + 1$. Do $p \in \mathbb{P}$ nên $a = 1$, khi đó $k = 2^t, \; n = 2^{2^t}, \; t \in \mathbb{N}$.
  - Với $t = 0 \Rightarrow n = 2, \; p = 5$.
  - Với $t = 1 \Rightarrow n = 4, \; p = 4^4 + 1 = 257$ là số nguyên tố.
  - Với $t \ge 2 \Rightarrow n \ge 16 \Rightarrow p \ge 16^{16} + 1 = 2^{64} + 1 = 16 \cdot 1024^6 + 1 > 16 \cdot 10^{18}$, suy ra $p$ có nhiều hơn $19$ chữ số.

Vậy $p = 2; \; 5; \; 257$.

*Nhận xét.* Bài này khai thác tính phân tích thành tích của nhị thức $a^n + b^n$ khi $n$ lẻ và $a^n + b^n \;\vdots\; (a+b)$ nên $p = a^n + b^n = \left(a^{2^k}\right)^\ell + \left(b^{2^k}\right)^\ell$, để $p$ là số nguyên tố thì $\ell = 1$. Thí dụ sau đây cũng có tính chất như vậy.

**Thí dụ 4.** *Cho $n$ là số nguyên dương sao cho $3^n - 1$ chia hết cho $2^{2020}$. Chứng minh $n \ge 2^{2018}$.*

*Lời giải.* Ta biểu diễn $n = 2^k \cdot \ell \; (k \in \mathbb{N}, \; \ell \in \mathbb{N}, \; \ell \text{ là số nguyên lẻ})$. Khi đó:
$$3^n - 1 = 3^{2^k \cdot \ell} - 1^\ell = \left(3^{2^k} - 1\right)\left(3^{2^k(\ell-1)} + 3^{2^k(\ell-2)} + \dots + 3^{2^k} + 1\right) \quad (1).$$
Ta có $3^x$ là số lẻ với mọi $x \in \mathbb{N}^*$ và $3^{2^k(\ell-1)} + 3^{2^k(\ell-2)} + \dots + 3^{2^k} + 1$ có một số lẻ số hạng nên là số lẻ. Từ (1) suy ra $(3^n - 1)$ chia hết cho $2^{2020}$ khi và chỉ khi $\left(3^{2^k} - 1\right) \;\vdots\; 2^{2020}$ $(2)$.

Ta cũng có hằng đẳng thức:
$$3^{2^k} - 1 = \left(3^{2^{k-1}}\right)^2 - 1 = \left(3^{2^{k-1}} + 1\right)\left(3^{2^{k-1}} - 1\right) = \left(3^{2^{k-1}} + 1\right)\left(3^{2^{k-2}} + 1\right)\cdots(3^2 + 1)(3^2 - 1).$$
Chú ý mỗi thừa số $\left(3^{2^{k-i}} + 1\right)$ chia hết cho $2$ nhưng không chia hết cho $4$ (với $i = \overline{1; k-1}$). Ngoài ra $3^2 - 1 = 8 = 2^3$. Do vậy:
$$\left(3^{2^k} - 1\right) \;\vdots\; 2^{k+2} \quad \text{(và không chia hết cho } 2^{k+3}\text{)} \quad (3).$$
Từ (2) và (3) suy ra $\left(3^{2^k} - 1\right) \;\vdots\; 2^{2020} \Leftrightarrow k + 2 \ge 2020 \Leftrightarrow k \ge 2018$ $(4)$.

Do $n = 2^k \cdot \ell, \; \ell$ lẻ nên $n \ge 2^k$. Vì thế từ (4) suy ra $(3^n - 1)$ chia hết cho $2^{2020} \Rightarrow n \ge 2^{2018}$ (đpcm).

*Chú ý:* Bài này dùng cấp hoặc dùng bổ đề LTE cũng cho lời giải gọn.

**Thí dụ 5 (Czech – Slovak 2013).** *Gọi $L(n)$ là ký hiệu ước số lẻ lớn nhất của $n$. Hãy tính tổng sau:*
$$S = L(1) + L(2) + L(3) + \dots + L(2^{2013}).$$

*Lời giải.* Với mỗi $k \in \mathbb{N}^*$ ta có $L(2k) = L(k)$ và $L(2k-1) = 2k-1$. Ta gọi:
$$S(n) = L(1) + L(2) + L(3) + \dots + L(2^n).$$
Theo tính chất nêu trên, ta có:
$$\begin{aligned}
S(n) &= \left[L(2) + L(4) + \dots + L(2^n)\right] + \left[L(1) + L(3) + \dots + L(2^n - 1)\right] \\
&= \left[L(1) + L(2) + \dots + L(2^{n-1})\right] + \left[1 + 3 + \dots + (2^n - 1)\right] \\
&= S(n-1) + \frac{(1 + 2^n - 1)\cdot 2^{n-1}}{2} = S(n-1) + 4^{n-1}.
\end{aligned}$$
Ta được công thức truy hồi $S(n) = S(n-1) + 4^{n-1}$ đúng với mọi số nguyên dương $n$. Áp dụng công thức truy hồi trên ta có:
$$\begin{aligned}
S(n) &= S(n-1) + 4^{n-1} \\
S(n-1) &= S(n-2) + 4^{n-2} \\
&\;\;\vdots \\
S(2) &= S(1) + 4^1 \\
S(1) &= 2.
\end{aligned}$$
Cộng $n$ đẳng thức trên ta được:
$$S(n) = 2 + 4 + 4^2 + 4^3 + \dots + 4^{n-1} = 2 + \frac{4^n - 4}{3} = \frac{4^n + 2}{3}.$$
Do đó theo đề bài ta tính được $S(2013) = \dfrac{4^{2013} + 2}{3}$.

**Thí dụ 6 (IMO Shortlist 2014).** *Cho trước số nguyên dương $n > 1$. Chứng minh rằng tồn tại vô hạn các số hạng của dãy $(a_k)_{k \ge 1}$ là lẻ, trong đó $a_k = \left[\dfrac{n^k}{k}\right]$.*

*Lời giải.* Nếu $n$ lẻ, ta cần chọn $k$ sao cho $\dfrac{n^k}{k}$ là số nguyên lẻ, do đó đặt $k = n^m$ với $m = 1, 2, \dots$ thì $a_k = n^{n^m - m}$ là số lẻ với mọi $m$ (thỏa mãn yêu cầu đề bài).

Ta xét $n$ chẵn, đặt $n = 2t$ với $t \ge 1$. Ta có $\left[\dfrac{n^k}{k}\right] = a \in \mathbb{N}^*$ mà luôn có $k = 2^m \cdot \ell$ ($\ell$ là ước số lẻ lớn nhất của $k$) nên ta phải chọn số $\alpha$ đủ nhỏ để $\dfrac{n^k - \alpha}{2^m \cdot \ell} = a \in \mathbb{N}^*$. Như vậy ta cần chọn $\ell$ là ước số nguyên tố lẻ lớn nhất của $n^k - \alpha$ và chọn $\alpha = 2^m$.

Khi đó với mỗi $m \ge 2$,
$$n^k - 2^m = (2t)^k - 2^m = 2^m\left(2^{k-m} \cdot t^k - 1\right).$$
Do $k - m = 2^m \cdot \ell - m > 1$, nên $2^{k-m} - 1$ có ước số nguyên tố, gọi $p$ là ước nguyên tố lớn nhất. Ta đặt $k = p \cdot 2^m$. Ta có $n^k - 2^m$ có ước nguyên tố $p$ nên $n^k \equiv 2^m \pmod{p}$.

Mặt khác từ $n^k - 2^m < n^k < n^k + 2^m(p-1)$, suy ra:
$$\frac{n^k - 2^m}{p \cdot 2^m} < \frac{n^k}{k} < \frac{n^k + 2^m(p-1)}{p \cdot 2^m}.$$
Do đó:
$$a_k = \left[\frac{n^k}{k}\right] = \frac{n^k - 2^m}{p \cdot 2^m} = \frac{\dfrac{n^k}{2^m} - 1}{p}.$$
Vì $\dfrac{n^k}{2^m} = \dfrac{(2t)^{p \cdot 2^m}}{2^m}$ là số chẵn nên $\dfrac{n^k}{2^m} - 1$ là một số nguyên lẻ nên $a_k$ lẻ, bài toán được chứng minh hoàn toàn.

**Bài 7 (Trích một phần đề thi Serbia 2012).** *Gọi $f(n)$ là số các số $m \le n$ mà tổng tất cả các ước số của $m$ là số lẻ (tức là $\sigma(m)$ lẻ). Xác định $f(n)$.*

*Lời giải.* Giả sử $m = 2^k \cdot t$ với $k$ là số tự nhiên, $t$ là ước số lẻ lớn nhất của $m$. Ta có $\sigma(m) = \sigma(2^k \cdot t) = \sigma(2^k) \cdot \sigma(t)$ (do hàm tổng tất cả các ước $\sigma(m)$ nhân tính) nên
$$\sigma(m) = (1 + 2 + 2^2 + \dots + 2^k)\sigma(t) = \frac{2^{k+1}-1}{2-1}\cdot\sigma(t) = (2^{k+1}-1)\sigma(t).$$
Ta có $2^{k+1} - 1$ là số lẻ, mà $\sigma(m)$ lẻ nên cần chứng minh $\sigma(t)$ lẻ tức là chứng minh $t$ là số chính phương.

Gọi tất cả các ước không lớn hơn $\sqrt{t}$ là các số lẻ: $1 = d_1 < d_2 < \dots < d_x$. Khi đó tất cả các ước không nhỏ hơn $\sqrt{t}$ là các số lẻ: $t = \dfrac{t}{d_1} > \dfrac{t}{d_2} > \dots > \dfrac{t}{d_x}$. Nếu $d_x \ne \dfrac{t}{d_x}$ thì số $t$ không chính phương có $2x$ ước số nên $\sigma(t) \;\vdots\; 2$, suy ra $\sigma(m)$ chẵn, không thỏa mãn. Nên $d_x = \dfrac{t}{d_x}$, khi đó $t$ là số chính phương suy ra $\sigma(t)$ lẻ, do đó $\sigma(m)$ lẻ.

Bây giờ số $m = 2^k \cdot t$ có $2$ dạng: $m = 2^k \cdot t = a^2$ nếu $k$ chẵn, hoặc $m = 2^k \cdot t = 2a^2$ nếu $k$ lẻ. Như vậy các số $m$ mà $\sigma(m)$ lẻ có dạng $a^2$ hoặc $2a^2$. Số các số dạng $a^2$ hoặc $2a^2$ không vượt quá $n$ là:
$$f(n) = [\sqrt{n}] + \left[\sqrt{\frac{n}{2}}\right].$$

**Bài 8 (Czech – Slovak, 25/3/2014).** *Cho số tự nhiên $n$, ký hiệu tất cả các ước số của $n$ là $d_1; d_2; \dots; d_k$, giả sử $d_1 < d_2 < \dots < d_k$ (với $d_1 = 1;\; d_k = n$). Hãy xác định tất cả các giá trị của $n$ thỏa mãn hai điều kiện sau: $d_5 - d_3 = 50$ và $11d_5 + 8d_7 = 3n$.*

*Lời giải.* Ta xét hai trường hợp:

- **Nếu $n$ lẻ:** thì $n$ là ước số lẻ lớn nhất của $n$, khi đó tất cả các ước $d_i \; (i = \overline{1; k})$ đều lẻ. Từ $11d_5 + 8d_7 = 3n$ suy ra $d_7 \mid 11d_5$ và $d_5 \mid 8d_7$, và do các $d_i$ lẻ nên $d_5 \mid d_7$. Từ giả thiết $d_7 > d_5$ và quan hệ $d_5 \mid d_7 \mid 11d_5$ suy ra $d_7 = 11d_5$.

Từ $11d_5 + 8d_7 = 3n$ ta được $99d_5 = 3n$ hay $33d_5 = n$, suy ra $1; 3; 11; 33$ đều là ước của $n$ và các ước này nhỏ hơn $50$. Từ ước thứ $5$ là $d_5$ thỏa mãn $d_5 = d_3 + 50 > 50$. Như vậy ta xác định:
$$d_1 = 1; \quad d_2 = 3; \quad d_3 = 11; \quad d_4 = 33$$
và $d_5 = d_3 + 50 = 61$, và ta có $n = 33d_5 = 33 \cdot 61 = 2013$. Số $2013$ thỏa mãn điều kiện: $d_7 = 11d_5 = 11 \cdot 61$.

- **Nếu $n$ chẵn:** từ đẳng thức $11d_5 + 8d_7 = 3n \Rightarrow 2 \mid d_5$ và $2 \mid d_5 - 50$, suy ra $2 \mid d_3$. Từ $d_1 = 1; \; d_2 = 2$ và $d_3 \ne 3$ nên $d_3 = 4$ hoặc $d_3 = 2t \; (t > 2)$. Nếu $d_3 = 2t$ suy ra $t$ là ước của $n$, với $d_2 < t < d_3$, không phù hợp. Do đó $d_3 = 4;\; d_5 = d_3 + 50 = 54$ chia hết cho $3$ nên $3 \mid d_5$, mà $d_5 \mid n \Rightarrow 3 \mid n \Rightarrow d_2 < 3 < d_3$, không xác định, nên $n$ chẵn loại.

Kết luận: $n = 2013$.

**Bài 9 (Putnam 1969).** *Cho số nguyên dương $n$ sao cho $n+1$ chia hết cho $24$. Chứng minh rằng tổng của tất cả các ước của $n$ cũng chia hết cho $24$.*

*Lời giải.* Từ giả thiết $24 \mid n+1$, suy ra $n$ là số lẻ và $n$ cũng là ước số lẻ lớn nhất của $n$. Gọi $d$ là ước số của $n$ suy ra $d$ lẻ. Do $n$ không chia hết cho $3$ và không chia hết cho $8$ nên suy ra $d \equiv 1; 2 \pmod{3}$ và $d \equiv 1, 3, 5, 7 \pmod{8}$.

Ta có $n$ không thể là số chính phương, vì nếu không thì $n+1 = a^2 + 1 \;\vdots\; 24 \Rightarrow (a^2+1) \;\vdots\; 3$, vô lý! Ta thấy ứng với ước số lẻ $d$ của $n$ thì cũng có ước số lẻ là $\dfrac{n}{d}$ và ta có $d \cdot \dfrac{n}{d} = n$ nên để có $24 \mid (n+1)$ thì ta phải có tích $d \cdot \dfrac{n}{d} \equiv 2 \pmod{3}$ và $d \cdot \dfrac{n}{d} \equiv 7 \pmod{8}$, điều đó chỉ có thể xảy ra khi:

- $d \equiv 1 \pmod{3}, \; \dfrac{n}{d} \equiv 2 \pmod{3}$ hoặc ngược lại.
- $d \equiv 1 \pmod{8}, \; \dfrac{n}{d} \equiv 7 \pmod{8}$ hoặc ngược lại.
- $d \equiv 3 \pmod{8}, \; \dfrac{n}{d} \equiv 5 \pmod{8}$ hoặc ngược lại.

Trong tất cả các trường hợp ta luôn có $d + \dfrac{n}{d} \equiv 0 \pmod{3}$ và $d + \dfrac{n}{d} \equiv 0 \pmod{8}$, từ đó $24 \mid \left(d + \dfrac{n}{d}\right)$ với $d \ne \dfrac{n}{d}$, không ước nào được sử dụng hai lần trong các cặp. Suy ra $24 \mid \sum_{d \mid n} d = \sigma(n)$. Chứng tỏ tổng của tất cả các ước của $n$ cũng chia hết cho $24$.

**Bài 10.** *Tìm tất cả các cặp số nguyên dương $(m, n)$ thỏa mãn*
$$\begin{cases} n \mid 2^{m-1} + 1 \\ m \mid 2^{n-1} + 1. \end{cases}$$

*Lời giải.*

- Nếu $m = 1 \Rightarrow \begin{cases} n \mid 2^0 + 1 \\ m \mid 2^{n-1} + 1 \end{cases} \Rightarrow n \mid 2 \Rightarrow \left[\begin{aligned} n &= 1 \\ n &= 2 \end{aligned}\right.$.
- Nếu $n = 1 \Rightarrow \begin{cases} n \mid 2^{m-1} + 1 \\ m \mid 2^0 + 1 \end{cases} \Rightarrow \left[\begin{aligned} m &= 1 \\ m &= 2 \end{aligned}\right.$.
- Nếu $m > 1, n > 1$ ta có $\begin{cases} n \mid 2^{m-1} + 1 \\ m \mid 2^{n-1} + 1 \end{cases}$ suy ra $m, n$ lẻ.

Giả sử $m - 1 = 2^a \cdot x \; (a \in \mathbb{N}^*)$ và $n - 1 = 2^b \cdot y \; (b \in \mathbb{N}^*)$ với $x; y$ là các ước số lẻ lớn nhất của $m-1$ và $n-1$.

Gọi $p$ là ước nguyên tố lẻ bất kỳ của $n \Rightarrow p \mid 2^{m-1} + 1 \Rightarrow p \mid (2^x)^{2^a} + 1$ $(1)$. Suy ra $p \mid (2^x)^{2^{a+1}} - 1 \Rightarrow (2^x)^{2^{a+1}} \equiv 1 \pmod{p}$.

Gọi $h = \operatorname{ord}_p(2^x) \Rightarrow h \mid 2^{a+1} \Rightarrow h = 2^t \; (t \le a+1)$. Nếu $t \le a$ thì $2^t \mid 2^a \Rightarrow (2^x)^{2^a} \equiv 1 \pmod{p}$, suy ra $p \mid (2^x)^{2^a} - 1$ $(2)$. Từ (1) và (2) ta có $p \mid 2$, mâu thuẫn với $p$ lẻ. Do đó $t = a+1$ nên $h = 2^{a+1} \mid \varphi(p) \Rightarrow 2^{a+1} \mid (p-1) \Rightarrow p \equiv 1 \pmod{2^{a+1}} \Rightarrow p = 2^{a+1}k + 1$.

Như vậy mọi ước lẻ của $n$ đều có dạng $2^{a+1} \cdot k + 1$. Do tích của các số có dạng $2^{a+1} \cdot k + 1$ cũng là số có dạng $2^{a+1} \cdot k + 1$ nên $n \equiv 1 \pmod{2^{a+1}}$. Ta có $n - 1 = 2^{a+1} \cdot y_1 \; (y_1 \in \mathbb{N}^*)$ mà $n - 1 = 2^b \cdot y$ ($y$ lẻ) $\Rightarrow b \ge a+1$ $(3)$.

Gọi $q$ là ước nguyên tố bất kỳ của $m$. Ta có $q \mid 2^{n-1} + 1 \Rightarrow q \mid (2^y)^{2^b} + 1$. Tương tự trên ta cũng có $q \equiv 1 \pmod{2^{b+1}} \Rightarrow m - 1 = 2^{b+1} \cdot x_1 \; (x_1 \in \mathbb{N}^*)$, mà $m - 1 = 2^a \cdot x$ ($x$ lẻ) $\Rightarrow a \ge b+1$ $(4)$.

Từ (3) và (4) suy ra điều vô lý. Vậy không có $m > 1, n > 1$ thỏa mãn đề bài.

Kết luận: $(m, n) \in \{(1, 1); (1, 2); (2, 1)\}$.

---

## III. Bài tập tự luyện

**Bài 1.** Tìm số nguyên dương $n$ nhỏ nhất sao cho $17^n - 1$ chia hết cho $2^{2020}$.

**Bài 2 (Đề đề nghị của tỉnh Hòa Bình – 2014).** Tìm tất cả các số tự nhiên $a$ sao cho tồn tại số tự nhiên $n > 1$ mà $a^n + 1$ chia hết cho $n^2$.

**Bài 3.** Tồn tại hay không các số nguyên dương phân biệt $a_1, a_2, \dots, a_n$ thỏa mãn:
$$a_1 \mid 2^{a_2} - 1; \quad a_2 \mid 2^{a_3} - 1; \quad \dots; \quad a_{n-1} \mid 2^{a_n} - 1; \quad a_n \mid 2^{a_1} - 1?$$

**Bài 4.** Chứng minh rằng nếu $p$ là ước nguyên tố lẻ của $a^{2^n} + 1 \; (a \in \mathbb{Z}, n \in \mathbb{N}^*)$ thì $p \equiv 1 \pmod{2^{n+1}}$ *(bản in ghi $\bmod\, 2^n$)*, hay $p$ có dạng $p = 2^{n+1} \cdot k + 1, \; k \in \mathbb{N}^*$.

**Bài 5.** Cho $n$ chẵn, $n > 2$ và gọi $p$ là một ước nguyên tố của $n-1$. Chứng minh $p^{i+1}$ là ước của $n^{p^i} - 1$ với mọi $i = 0, 1, \dots$

**Bài 6.** Chứng minh nếu $n$ là số nguyên dương có $k$ ước nguyên tố lẻ phân biệt thì $\varphi(n) \;\vdots\; 2^k$.

**Bài 7.**
a) Chứng minh rằng với mọi $n$ lẻ, $n > 1$ thì $(2^n + 2) \not\vdots\; n$.
b) Chứng minh rằng có vô số số $n$ chẵn để $(2^n + 2) \;\vdots\; n$.

**Bài 8.** Cho $k$ là số nguyên dương, $p$ là số nguyên tố thỏa mãn $p \mid 2^{2^k} + 1$. Chứng minh rằng $(p-1) \;\vdots\; 2^{k+1}$.

**Bài 9 (Bungari MO 2006).** Cho $p$ là số nguyên tố với $p^2 \mid 2^{p-1} - 1$. Chứng minh rằng với mọi số nguyên dương $n$ thì số $(p-1)(p! + 2^n)$ có ít nhất ba ước số nguyên tố phân biệt.
