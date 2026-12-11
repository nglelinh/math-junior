---
layout: thtt_article
title: "Tổng các chữ số của một số tự nhiên"
slug: "02-tong-cac-chu-so-cua-mot-so-tu-nhien"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Hương (Tiền Giang)"
issue: 263
month: "05"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/263/02-tong-cac-chu-so-cua-mot-so-tu-nhien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Kí hiệu $S(n)$ là tổng các chữ số trong biểu diễn thập phân của số tự nhiên $n$.

## I. Một số tính chất của hàm $S(n)$

*(Bạn đọc tự chứng minh các tính chất dưới đây.)*

1. $0 \le S(n) \le n$, và $S(n) = n \iff 0 \le n \le 9$.
2. $n \equiv S(n) \pmod{9}$.
3. Nếu $n \le \overline{a_k a_{k-1} \dots a_1 a_0}$ ($a_i, k \in \mathbb{N}$; $0 \le a_i \le 9$; $k \ge 1$; $i = \overline{0, k}$) thì:
   $$\begin{cases} S(n) \le a_k + 9k & \text{nếu } a_{k-1} = a_{k-2} = \dots = a_1 = a_0 = 9, \\ S(n) \le (a_k - 1) + 9k & \text{nếu có ít nhất một trong } k \text{ chữ số } a_{k-1}, a_{k-2}, \dots, a_0 \text{ khác } 9. \end{cases}$$
4. Nếu $S(n) \ge r + 9q$ với $r, q \in \mathbb{N}$, $0 \le r \le 9$, $q \ge 1$ thì $n \ge \overline{r\underbrace{99\dots 9}_{q\text{ chữ số }9}}$.
5. $S(n + m) \le S(n) + S(m),\; \forall n, m \in \mathbb{N}$.
6. $S(nm) \le S(n)\cdot S(m),\; \forall n, m \in \mathbb{N}$.

## II. Các bài toán

### Bài 1
Tìm số tự nhiên $n$ sao cho tổng các chữ số của $n$ bằng $n^2 - 1999n + 28$.

**Lời giải.**
- Nếu $0 \le n \le 1998$ thì:
  $$S(n) = n^2 - 1999n + 28 < n^2 - 1999n + 1998 = (n - 1)(n - 1998) \le 0 \quad \text{(loại)}.$$
- Nếu $n = 1999$ thì $S(n) = S(1999) = 28 = n^2 - 1999n + 28$ (thỏa mãn).
- Nếu $n > 1999$ thì $S(n) = n^2 - 1999n + 28 > n(n - 1999) > n$ (loại).

Vậy $n = 1999$.

### Bài 2
Biết tổng các chữ số của một số tự nhiên bằng tổng các chữ số của tích số đó với $1998$. Chứng minh số đó chia hết cho $9$.

**Lời giải.**
Gọi số tự nhiên cần xét là $n$. Ta có $n \equiv S(n) \pmod{9}$ và $1998n \equiv S(1998n) \pmod{9}$. Do $S(n) = S(1998n)$ nên:
$$1998n - n \equiv 0 \pmod{9} \implies 1997n \;\vdots\; 9 \implies n \;\vdots\; 9 \quad \text{(đpcm)}.$$

### Bài 3
Chứng minh rằng $\dfrac{S(2n)}{S(n)} \ge \dfrac{1}{5}$ với mọi $n \in \mathbb{N}^*$.

**Lời giải.**
Ta có $S(n) = S(10n) = S(5 \cdot 2n) \le S(5)\cdot S(2n) = 5 S(2n)$, suy ra:
$$\frac{S(2n)}{S(n)} \ge \frac{1}{5} \quad (\forall n \in \mathbb{N}^*).$$

### Bài 4
a) Tìm số tự nhiên $n$ thỏa mãn $n + S(n) = 1998$.

b) Chứng minh rằng trong hai số tự nhiên liên tiếp bất kì (lớn hơn $2$), có ít nhất một số biểu diễn được dưới dạng $n + S(n)$ với $n \in \mathbb{N}$.

**Lời giải.**

a) *Cách 1:* Từ $n = 1998 - S(n) \le 1997$ suy ra $S(n) \le 9 \cdot 3 = 27$, do đó $n = 1998 - S(n) \ge 1971$. Đặt $n = \overline{19ab}$ ($a, b \in \mathbb{N}$, $0 \le a, b \le 9$). Ta có:
$$\overline{19ab} + 10 + a + b = 1998 \implies 11a + 2b = 88 \implies 70 \le 11a \le 88 \implies a = 8,\; b = 0.$$
Vậy $n = 1980$.

*Cách 2:* Ta có $1998 = n + S(n) = (n - S(n)) + 2S(n) \;\vdots\; 9 \implies 2S(n) \;\vdots\; 9 \implies S(n) \;\vdots\; 9$.
Mặt khác $n = 1998 - S(n) \le 1997 \implies S(n) \le 9 \cdot 3 = 27$, nên $S(n) \in \{9, 18, 27\}$. Thử trực tiếp thấy chỉ có $S(n) = 18$ thỏa mãn, ứng với $n = 1980$.

b) Đặt $S_n = n + S(n)$ ($n \in \mathbb{N}$). Nhận xét:
- Nếu $n$ tận cùng bằng chữ số $9$ thì $S_{n+1} < S_n$.
- Nếu $n$ không tận cùng bằng chữ số $9$ thì $S_{n+1} = S_n + 1$.

Với số tự nhiên $m > 2$ bất kì, chọn $k$ là chỉ số lớn nhất sao cho $S_k < m$. Khi đó $S_{k+1} \le m + 1$ và theo cách chọn $k$ thì $S_{k+1} \ge m$. Do đó $S_{k+1} = m$ hoặc $S_{k+1} = m + 1$.

### Bài 5
Cho $a$ là tổng các chữ số của $(2^9)^{1999}$, $b$ là tổng các chữ số của $a$. Tính tổng các chữ số của $b$.

**Lời giải.**
Đặt $n = (2^9)^{1999} = (2^3)^{3\cdot 1999} = 8^{5997} < 10^{5997}$. Suy ra:
$$a = S(n) \le 9 \cdot 5997 = 53973.$$
Do đó $b = S(a) \le 4 + 9 \cdot 4 = 40$, suy ra $c = S(b) \le 3 + 9 \cdot 1 = 12$.
Lại có $n = (2^3)^{5997} = 8^{5997} \equiv (-1)^{5997} \equiv 8 \pmod{9}$, và $n \equiv a \equiv b \equiv c \equiv 8 \pmod{9}$. Vì $1 \le c \le 12$ nên $c = 8$.

### Bài 6
Tìm số tự nhiên $n$ sao cho lũy thừa bậc $5$ của tổng các chữ số của $n$ bằng $n^2$.

**Lời giải.**
Giả sử $n$ có $k$ chữ số và $S = S(n)$. Ta có $S^5 = n^2$ với $S \le 9k$ và $n \ge 10^{k-1}$, suy ra:
$$9^5 k^5 \ge S^5 = n^2 \ge 10^{2k-2}. \tag{1}$$
Đặt $u_k = \dfrac{9^5 k^5}{10^{2k-2}}$ ($k \in \mathbb{N}^*$). Ta có:
$$\frac{9^5(k+1)^5}{9^5 k^5} = \left(\frac{k+1}{k}\right)^5 \le 2^5 < 10^2 = \frac{10^{2(k+1)-2}}{10^{2k-2}} \quad (\forall k \in \mathbb{N}^*),$$
nên $u_{k+1} < u_k$, tức dãy $\{u_k\}$ giảm. Vì $u_6 < 1$ nên:
$$9^5 k^5 < 10^{2k-2} \quad (\forall k \ge 6). \tag{2}$$
Từ (1) và (2) suy ra $k \le 5 \implies S \le 9 \cdot 5 = 45$.
Mặt khác từ $S^5 = n^2$ suy ra $S$ phải là số chính phương, nên $S \in \{1, 4, 9, 16, 25, 36\}$. Thử trực tiếp thấy chỉ có $S = 1$ (ứng với $n = 1$) và $S = 9$ (ứng với $n = 243$) thỏa mãn.

### Bài 7
Kí hiệu bình phương tổng các chữ số của $n$ là $f_1(n)$, và đặt $f_k(n) = f_1(f_{k-1}(n))$. Tính $f_{1998}(2^{1999})$ và $f_{1999}(2^{1999})$.

**Lời giải.**
Đặt $n = 2^{1999} = 2 \cdot 8^{666} \equiv 2 \pmod{9}$, suy ra $f_1(n) \equiv 4 \pmod{9}$ và $f_2(n) \equiv 7 \pmod{9}$.
Mặt khác $n = 2 \cdot 8^{666} < 10^{667}$, nên:
- $f_1(n) \le (9 \cdot 667)^2 = 36036009$,
- $f_2(n) \le (2 + 9 \cdot 7)^2 = 4225$,
- $f_3(n) \le (3 + 9 \cdot 3)^2 = 30^2$.

Đặt $S = S(f_2(n))$, ta có $S \equiv 7 \pmod{9}$ và $S \le 30$, nên $S \in \{7, 16, 25\}$. Suy ra $f_3(n) \in \{49, 256, 625\}$.
Vì $4 + 9 = 2 + 5 + 6 = 6 + 2 + 5 = 13$ nên $f_4(n) = 13^2 = 169$ và $f_5(n) = 16^2 = 256$.
Do đó với mọi $k \ge 4$:
$$f_k(n) = \begin{cases} 169 & \text{nếu } k \text{ chẵn}, \\ 256 & \text{nếu } k \text{ lẻ}. \end{cases}$$
Vậy $f_{1998}(2^{1999}) = 169$ và $f_{1999}(2^{1999}) = 256$.

## III. Các bài tập tự luyện

1. Tổng các chữ số của một số chính phương có thể bằng $1995$ hoặc $1997$ được không? Vì sao?
2. Viết dãy số tự nhiên liên tiếp từ $1$ đến $1\,000\,000$. Sau đó thay mỗi số bởi tổng các chữ số của nó, lặp lại quá trình này cho tới khi mọi số trong dãy đều chỉ còn $1$ chữ số. Khi đó chữ số nào xuất hiện nhiều lần nhất?
3. Với $m$ là số tự nhiên cho trước, có tồn tại hay không số tự nhiên $n$ sao cho $S(n) = m$ và $S(n^2) = m^2$?
4. Chứng minh rằng $\dfrac{S(8n)}{S(n)} \ge \dfrac{1}{8}$ với mọi $n \in \mathbb{N}^*$.
5. Tìm số tự nhiên $n$ nhỏ nhất sao cho $S(S(n)) \ge 10$ và $S(S(S(n))) \le 9$.
6. Chứng minh rằng với mỗi số tự nhiên $n$, tồn tại vô hạn số tự nhiên $m$ sao cho $S(nm) \le 2S(m)$.
7. Tìm số tự nhiên $n$ thỏa mãn từng phương trình sau:
   - a) $n + S(n) = 1999$;
   - b) $n - S(n) = 1998$;
   - c) $2n + 3S(n) = 122$;
   - d) $3n + 2S(n - 3) = 6007$;
   - e) $n + S(n) + S(S(n)) = 1998$.
8. Cho $a$ là tổng các chữ số của $(3^8)^{1999}$, $b$ là tổng các chữ số của $a$, $c$ là tổng các chữ số của $b$. Tính tổng các chữ số của $c$.
