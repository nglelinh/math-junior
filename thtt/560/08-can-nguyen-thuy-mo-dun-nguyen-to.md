---
layout: thtt_article
title: "Căn nguyên thủy mô đun nguyên tố"
slug: "08-can-nguyen-thuy-mo-dun-nguyen-to"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (Nguyên GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 560
month: 2
year: 2024
magazine_pages: "36–42"
pages: "36–42"
lang: vi
permalink: /thtt/560/08-can-nguyen-thuy-mo-dun-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Căn nguyên thủy là một lí thuyết rất mạnh, có tính ứng dụng cao trong việc giải các bài toán số học. Trong bài viết này, tác giả xin trình bày định lí về sự tồn tại căn nguyên thủy mô đun nguyên tố và một số bài toán ứng dụng của định lí đó.

Cho số nguyên $n > 1$ và số nguyên $x$. Nếu $(x, n) = 1$ thì theo định lí Euler ta có:

$$x^{\varphi(n)} \equiv 1 \pmod n,$$

trong đó hàm Euler $\varphi(n)$ là số các số nguyên dương nhỏ hơn $n$, nguyên tố cùng nhau với $n$. Nếu $d$ là số nguyên dương nhỏ nhất sao cho $x^d \equiv 1 \pmod n$ thì ta nói $d$ là cấp của $x \pmod n$ và kí hiệu là $d = \operatorname{ord}_n(x)$.

Một câu hỏi được đặt ra một cách tự nhiên là với số nguyên tố $p$, hỏi có tồn tại hay không số nguyên $x$ sao cho $\operatorname{ord}_p(x) = p - 1$? Số nguyên $x$ như thế được gọi là căn nguyên thủy $\pmod p$.

**Định lí Lagrange.** *Cho số nguyên tố $p$ và đa thức $f(x)$ với các hệ số nguyên, có bậc bằng $n$ ($n \in \mathbb{N}^*$), hệ số của $x^n$ không chia hết cho $p$. Khi đó phương trình $f(x) \equiv 0 \pmod p$ có không quá $n$ nghiệm $\pmod p$.*

Định lí này được chứng minh bằng quy nạp theo $n$.

**Hệ quả.** *Cho số nguyên tố $p$ và số nguyên dương $d$ sao cho $p - 1$ chia hết cho $d$. Khi đó phương trình $x^d - 1 \equiv 0 \pmod p$ có đúng $d$ nghiệm $\pmod p$.*

*Chứng minh.* Thật vậy, đặt $n = \dfrac{p - 1}{d}$ ta có $n \in \mathbb{N}^*$ và $p - 1 = nd$. Lại có:

$$x^{p - 1} - 1 = (x^d - 1)\big(x^{(n - 1)d} + x^{(n - 2)d} + \dots + 1\big).$$

Phương trình $x^{p - 1} - 1 \equiv 0 \pmod p$ có đúng $p - 1$ nghiệm $\pmod p$ (theo định lí nhỏ Fermat). Giả sử phương trình $x^d - 1 \equiv 0 \pmod p$ có ít hơn $d$ nghiệm $\pmod p$. Khi đó phương trình

$$(x^d - 1)\big(x^{(n - 1)d} + x^{(n - 2)d} + \dots + 1\big) \equiv 0 \pmod p$$

có ít hơn $d + (n - 1)d = nd = p - 1$ nghiệm $\pmod p$. Đó là điều vô lí.

**Định lí 1.** *Với mỗi số nguyên tố $p$, tồn tại căn nguyên thủy $\pmod p$.*

**Bổ đề.** *Cho số nguyên tố $p$ và các số nguyên $a, b$ nguyên tố cùng nhau với $p$. Giả sử $r_1$ là cấp của $a \pmod p$, $r_2$ là cấp của $b \pmod p$ và $(r_1, r_2) = 1$. Khi đó $r_1 r_2$ là cấp của $ab \pmod p$.*

*Chứng minh.* Gọi $r$ là cấp của $ab \pmod p$. Ta có:

$$b^{r r_1} \equiv (a^{r_1})^r b^{r r_1} \equiv (ab)^{r r_1} \equiv 1 \pmod p.$$

Suy ra $r r_1$ chia hết cho $r_2$. Vì $r_1, r_2$ nguyên tố cùng nhau nên $r$ chia hết cho $r_2$. Tương tự $r$ chia hết cho $r_1$. Vì $r_1, r_2$ nguyên tố cùng nhau nên $r$ chia hết cho $r_1 r_2$.

Mặt khác vì $(ab)^{r_1 r_2} \equiv 1 \pmod p$ nên $r_1 r_2$ chia hết cho $r$. Vậy $r = r_1 r_2$.

*Sau đây là chứng minh định lí 1:*

Giả sử $p$ là số nguyên tố lẻ. Khi đó $p - 1 > 1$. Suy ra tồn tại số nguyên dương $k$ và $k$ số nguyên tố $p_1, p_2, \dots, p_k$ khác nhau sao cho:

$$p - 1 = p_1^{\alpha_1} \cdot p_2^{\alpha_2} \cdots p_k^{\alpha_k}$$

trong đó $\alpha_1, \alpha_2, \dots, \alpha_k$ là các số nguyên dương.

Đặt $m_i = p_i^{\alpha_i}$ ($1 \le i \le k$). Ta có $m_i - \dfrac{m_i}{p_i} \ge 1$ và tồn tại $m_i - \dfrac{m_i}{p_i}$ nghiệm $x_i$ của phương trình $x^{m_i} \equiv 1 \pmod p$ mà không là nghiệm của phương trình $x^{m_i / p_i} \equiv 1 \pmod p$. Suy ra số nguyên dương $d$ nhỏ nhất sao cho $x_i^d - 1 \equiv 0 \pmod p$ là $m_i = p_i^{\alpha_i}$. Suy ra $x_i$ có cấp là $m_i = p_i^{\alpha_i} \pmod p$. Theo bổ đề trên thì cấp của $x = x_1 x_2 \dots x_k \pmod p$ là

$$p_1^{\alpha_1} \cdot p_2^{\alpha_2} \cdots p_k^{\alpha_k} = p - 1.$$

Suy ra $x$ là căn nguyên thủy $\pmod p$.

**Hệ quả.** *Cho số nguyên tố $p$ và số nguyên $x$ sao cho $x$ là căn nguyên thủy $\pmod p$. Khi đó $\{1, x, \dots, x^{p - 2}\}$ là hệ thặng dư thu gọn $\pmod p$.*

## Một số bài toán ứng dụng

**Bài toán 1.** *Cho số nguyên tố $p > 2$. Tìm tất cả các số nguyên dương $k$ sao cho*

$$S_k = 1^k + 2^k + \dots + (p - 1)^k$$

*chia hết cho $p$.*

**Lời giải.** Giả sử $x$ là căn nguyên thủy $\pmod p$. Khi đó: $S_k \equiv 1 + x^k + x^{2k} + \dots + x^{(p - 2)k} \pmod p$.

Nếu $k$ chia hết cho $p - 1$ thì khi đó

$$S_k \equiv 1 + 1 + \dots + 1 \equiv p - 1 \pmod p.$$

Nếu $k$ không chia hết cho $p - 1$ thì $x^k - 1$ không chia hết cho $p$.

Ta có $(x^k - 1)S_k \equiv x^{(p - 1)k} - 1 \equiv 0 \pmod p$ và $x^k - 1$ không chia hết cho $p$ nên $S_k \equiv 0 \pmod p$.

Suy ra $S_k$ chia hết cho $p$. Vì vậy tất cả các số nguyên dương $k$ thỏa mãn yêu cầu bài toán là tất cả các số nguyên dương $k$ không chia hết cho $p - 1$.

**Bài toán 2.** *Cho đa thức $P(x)$ có các hệ số nguyên, có bậc $10$ và hệ số của $x^{10}$ là $1$. Hỏi các số $P(0), P(1), \dots, P(100)$ có cho các số dư khác nhau từng đôi một khi chia cho $101$ hay không?*

**Lời giải.** Để giải bài toán này ta cần bổ đề sau:

*Bổ đề.* Cho số nguyên tố $p > 2$ và số nguyên dương $k$ không chia hết cho $p - 1$. Khi đó $1^k + 2^k + \dots + (p - 1)^k$ chia hết cho $p$.

Bổ đề này đã được chứng minh trong lời giải của bài toán 1. Quay trở lại bài toán 2.

Giả sử $P(0), P(1), \dots, P(100)$ cho các số dư khác nhau từng đôi một khi chia cho $101$. Ta thấy rằng đa thức $P(P(x))$ có bậc $100$ và $P(P(0)), P(P(1)), \dots, P(P(100))$ cho các số dư khác nhau từng đôi một khi chia cho $101$. Thật vậy với $i \in \{0; 1; 2; \dots; 100\}$, tồn tại $x_i \in \{0; 1; 2; \dots; 100\}$ sao cho $P(x_i) \equiv i \pmod{101}$.

Suy ra $P(P(x_i)) \equiv P(i) \pmod{101}$, nên

$$P(P(0)) + P(P(1)) + \dots + P(P(100)) \equiv 0 + 1 + \dots + 100 \equiv 0 \pmod{101}.$$

Mặt khác ta có:

$$P(P(x)) = x^{100} + a_{99}x^{99} + \dots + a_1 x + a_0$$

trong đó $a_0, a_1, \dots, a_{99}$ là các số nguyên. Suy ra:

$$\begin{aligned}
P(P(0)) + P(P(1)) + \dots + P(P(100)) &\equiv (0^{100} + 1^{100} + \dots + 100^{100}) \\
&\quad + a_{99}(0^{99} + 1^{99} + \dots + 100^{99}) + \dots \\
&\quad + a_1(0^1 + 1^1 + \dots + 100^1) + 101 a_0 \\
&\equiv 100 \pmod{101}
\end{aligned}$$

(theo bổ đề và định lí nhỏ Fermat). Hiển nhiên $100 \not\equiv 0 \pmod{101}$. Vậy $P(0), P(1), \dots, P(100)$ không thể cho các số dư khác nhau từng đôi một khi chia cho $101$.

**Bài toán 3 (Định lí Wilson).** *Chứng minh rằng nếu $p$ là số nguyên tố thì $(p - 1)! \equiv -1 \pmod p$.*

**Lời giải.** Trường hợp $p = 2$, định lí hiển nhiên đúng.

Giả sử $p > 2$ và $x$ là căn nguyên thủy $\pmod p$. Khi đó:

$$(p - 1)! \equiv x \cdot x^2 \cdots x^{p - 1} \equiv x^{\frac{p(p - 1)}{2}} \pmod p.$$

Đặt $w = x^{\frac{p - 1}{2}}$. Khi đó $w - 1$ không chia hết cho $p$; $w^2 \equiv 1 \pmod p$. Suy ra $w \equiv -1 \pmod p$.

Suy ra $(p - 1)! \equiv w^p \equiv (-1)^p = -1 \pmod p$.

**Bài toán 4.** *Cho các số nguyên không âm $a, b$ sao cho $2^a \equiv 2^b \pmod{101}$. Chứng minh rằng $a \equiv b \pmod{100}$.*

**Lời giải.** Ta chứng minh rằng $2$ là căn nguyên thủy $\pmod{101}$. Thật vậy giả sử $d$ là số nguyên dương nhỏ nhất sao cho $2^d \equiv 1 \pmod{101}$. Khi đó $100$ chia hết cho $d$. Ta có:

$$2^{10} \equiv 1024 \equiv 14 \pmod{101}.$$

Suy ra $2^{20} \equiv 14^2 \equiv -6 \pmod{101} \Rightarrow 2^{50} \equiv 14(-6)^2 \equiv -1 \pmod{101}$.

Giả sử $d < 100$. Khi đó $50$ chia hết cho $d$ hoặc $20$ chia hết cho $d$. Suy ra $2^{50} \equiv 1 \pmod{101}$ hoặc $2^{20} \equiv 1 \pmod{101}$. Đó là điều vô lí. Vậy $d = 100$. Suy ra $2$ là căn nguyên thủy $\pmod{101}$.

Giả sử $a \ge b$. Vì $(2^b, 101) = 1$ nên $2^{a - b} \equiv 1 \pmod{101}$. Suy ra $a - b$ chia hết cho $100$, hay $a \equiv b \pmod{100}$.

**Bài toán 5.** *Với mỗi số nguyên dương $n$, đặt $n_a = 101a - 100 \cdot 2^a$. Cho các số nguyên $a, b, c, d$ thỏa mãn $0 \le a, b, c, d \le 9$ ($a \ne b,\; c \ne d$) và $n_a + n_b \equiv n_c + n_d \pmod{10100}$. Chứng minh rằng $\{a; b\} = \{c; d\}$.*

**Lời giải.** Vì $n_a + n_b \equiv n_c + n_d \pmod{10100}$ nên $n_a + n_b \equiv n_c + n_d \pmod{100}$ và $n_a + n_b \equiv n_c + n_d \pmod{101}$.

Vì $n_a \equiv a \pmod{100}$ và $n_a \equiv 2^a \pmod{101}$ nên

$$a + b \equiv c + d \pmod{100} \qquad (*) \qquad \text{và} \qquad 2^a + 2^b \equiv 2^c + 2^d \pmod{101}.$$

Vì $2^{100} \equiv 1 \pmod{101}$ và $(*)$ nên

$$2^a 2^b \equiv 2^{a + b} \equiv 2^{c + d} \equiv 2^c 2^d \pmod{101}.$$

Vì $2^b \equiv 2^c + 2^d - 2^a \pmod{101}$ nên $2^a(2^c + 2^d - 2^a) \equiv 2^c 2^d \pmod{101}$.

Suy ra $(2^a - 2^c)(2^a - 2^d) \equiv 0 \pmod{101}$. Suy ra $2^a \equiv 2^c \pmod{101}$ hoặc $2^a \equiv 2^d \pmod{101}$. Theo bài toán 4 ta có $a \equiv c \pmod{100}$ hoặc $a \equiv d \pmod{100}$.

Vì $a + b \equiv c + d \pmod{100}$ và $0 \le a, b, c, d \le 9$ nên $\{a; b\} = \{c; d\}$.

**Bài toán 6.** *Tìm tất cả các số nguyên dương $n > 1$ sao cho $a^{25} - a$ chia hết cho $n$ với mọi số nguyên $a$.*

**Lời giải.** Giả sử $n$ là số nguyên dương lớn hơn $1$ sao cho $a^{25} - a$ chia hết cho $n$ với mọi số nguyên $a$. Giả sử $p$ là một ước nguyên tố của $n$; $x$ là căn nguyên thủy $\pmod p$. Suy ra $p - 1 = \operatorname{ord}_p(x)$ và $(x, p) = 1$. Suy ra $x^{24} - 1$ chia hết cho $p$. Suy ra $24$ chia hết cho $p - 1$. Suy ra $p \in \{2; 3; 5; 7; 13\}$.

Với $p \in \{2; 3; 5; 7; 13\}$, chọn $a = p$ thì $a^{25} - a$ không chia hết cho $p^2$.

Đặt $k = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$ ta có $n$ là ước của $k$. Ngược lại nếu $n$ là ước của $k$ ($n > 1$) thì $a^{25} - a$ chia hết cho $n$ với mọi số nguyên $a$.

**Bài toán 7.** *Với mỗi số nguyên tố lẻ $p$, đặt $F(p) = \sum_{k = 1}^{\frac{p - 1}{2}} k^{120}$ và $f(p) = \dfrac{1}{2} - \left\{ \dfrac{F(p)}{p} \right\}$. Tìm giá trị của $f(p)$.*

**Lời giải.** Giả sử $x$ là căn nguyên thủy $\pmod p$.

Nếu $120$ không chia hết cho $p - 1$ thì $x^{120} - 1$ không chia hết cho $p$ và $x^{120(p - 1)} \equiv 1 \pmod p$.

Ta có $F(p) \equiv \dfrac{1}{2}\sum_{i = 1}^{p - 1} x^{120 i} \pmod p$ và

$$(x^{120} - 1)\sum_{i = 1}^{p - 1} x^{120 i} = x^{120}\big(x^{120(p - 1)} - 1\big) \equiv 0 \pmod p.$$

Vì $2(x^{120} - 1)$ không chia hết cho $p$ nên $\dfrac{1}{2}\sum_{i = 1}^{p - 1} x^{120 i}$ chia hết cho $p$. Suy ra $F(p)$ chia hết cho $p$. Suy ra $f(p) = \dfrac{1}{2}$.

Nếu $120$ chia hết cho $p - 1$. Khi đó $p \in \{3; 5; 7; 11; 13; 31; 41; 61\}$ và $x^{120} \equiv 1 \pmod p$.

Suy ra $F(p) \equiv \dfrac{1}{2}\sum_{i = 1}^{p - 1} x^{120 i} \equiv \dfrac{p - 1}{2} \pmod p$. Suy ra $f(p) = \dfrac{1}{2} - \dfrac{p - 1}{2p} = \dfrac{1}{2p}$.

**Bài toán 8.** *Tìm tất cả các cặp số nguyên tố $(p, q)$ sao cho $a^{3pq} \equiv a \pmod{3pq},\; \forall a \in \mathbb{Z}$.*

**Lời giải.** Giả sử tồn tại các số nguyên tố $p, q$ sao cho $a^{3pq} \equiv a \pmod{3pq},\; \forall a \in \mathbb{Z}$.

Giả sử $g$ là căn nguyên thủy $\pmod p$. Suy ra $g$ không chia hết cho $p$. Suy ra $g^{3pq - 1} - 1 \equiv 0 \pmod p$. Suy ra $3pq - 1$ chia hết cho $p - 1$. Suy ra $3(p - 1)q + 3q - 1$ chia hết cho $p - 1$. Suy ra $3q - 1$ chia hết cho $p - 1$.

Tương tự $3p - 1$ chia hết cho $q - 1$.

Giả sử $p \le q$. Suy ra $3p - 1 \le 3q - 1$.

- Nếu $p = 2$ thì $q = 2$.
- Nếu $p = 3$ thì $q = 3$ hoặc $q = 5$.
- Giả sử $p > 3$. Khi đó $q \ge 5$. Suy ra $4(q - 1) > 3q - 1 \ge 3p - 1$. Suy ra $3p - 1 = q - 1$ hoặc $3p - 1 = 2(q - 1)$ hoặc $3p - 1 = 3(q - 1)$. Các trường hợp $3p - 1 = q - 1$ và $3p - 1 = 3(q - 1)$ không xảy ra vì $p, q$ là các số nguyên tố.

Vậy $3p - 1 = 2(q - 1)$. Suy ra $2q = 3p + 1$, suy ra $6q - 2 = 9p + 1$. Mặt khác $3q - 1$ chia hết cho $p - 1$ nên $9p + 1$ chia hết cho $p - 1$. Suy ra $10$ chia hết cho $p - 1$. Suy ra $p = 11$, suy ra $q = 17$.

Thử lại ta thấy chỉ có $(p, q) = (11, 17)$ và $(p, q) = (17, 11)$ thỏa mãn đề bài.

**Bài toán 9 (Đề thi chọn đội tuyển Việt Nam dự thi IMO 2010).** *Với mỗi số nguyên dương $n$, xét tập hợp sau:*

$$T_n = \big\{11(k + h) + 10(n^k + n^h) \mid 1 \le k, h \le 10;\; k, h \in \mathbb{N}\big\}.$$

*Tìm tất cả các giá trị của $n$ sao cho không tồn tại $a, b \in T_n,\; a \ne b$ mà $a - b$ chia hết cho $110$.*

**Lời giải.** Giả sử $g \in \{1; 2; \dots; 10\}$ sao cho $g$ là căn nguyên thủy $\pmod{11}$.

Giả sử $n \in \mathbb{N}^*$ sao cho $n \equiv g \pmod{11}$. Giả sử $a, b \in T_n$ sao cho $a - b$ chia hết cho $110$. Khi đó tồn tại $h_1, h_2, k_1, k_2 \in \{1; 2; \dots; 10\}$ sao cho

$$a = 11(h_1 + k_1) + 10(n^{h_1} + n^{k_1}), \qquad b = 11(h_2 + k_2) + 10(n^{h_2} + n^{k_2})$$

và $a - b$ chia hết cho $110$. Chúng ta chứng minh $a = b$. Thật vậy, không mất tính tổng quát, giả sử $h_1 \le h_2$. Ta có $a \equiv b \pmod{10}$ và $a \equiv b \pmod{11}$. Suy ra:

$$h_1 + k_1 \equiv h_2 + k_2 \pmod{10} \qquad \text{và} \qquad g^{h_1} + g^{k_1} \equiv g^{h_2} + g^{k_2} \pmod{11}.$$

Tồn tại các số tự nhiên $p_1, p_2, r$ sao cho $0 \le p_1, p_2 \le 2;\; 0 \le r \le 9$ và $h_1 + k_1 = 10p_1 + r,\; h_2 + k_2 = 10p_2 + r$. Ta có:

$$g^{h_1} + g^{10p_1 + r - h_1} \equiv g^{h_2} + g^{10p_2 + r - h_2} \pmod{11}.$$

Suy ra $g^{h_1} + g^{20 + r - h_1} \equiv g^{h_2} + g^{20 + r - h_2} \pmod{11}$. Suy ra:

$$(g^{h_2 - h_1} - 1)(1 - g^{20 + r - h_2 - h_1}) \equiv 0 \pmod{11}.$$

Suy ra $g^{h_2 - h_1} \equiv 1 \pmod{11}$ hoặc $g^{20 + r - h_2 - h_1} \equiv 1 \pmod{11}$.

Suy ra $h_2 - h_1$ chia hết cho $10$ hoặc $r - h_2 - h_1$ chia hết cho $10$.

- Nếu $h_2 - h_1$ chia hết cho $10$ thì $h_1 = h_2$, suy ra $k_1 = k_2$, suy ra $a = b$.
- Nếu $r - h_2 - h_1$ chia hết cho $10$ thì $k_2 - h_1$ chia hết cho $10$, suy ra $h_1 = k_2$ và $k_1 = h_2$, suy ra $a = b$.

Tiếp theo xét các lớp đồng dư khác $\pmod{11}$:

- Nếu $n \in \mathbb{N}^*$ sao cho $n \equiv 0 \pmod{11}$ hoặc $n \equiv 1 \pmod{11}$ thì $n$ không thỏa mãn điều kiện đề bài.
- Giả sử $c \in \{3, 4, 5, 9\}$. Khi đó $c^5 \equiv 1 \pmod{11}$. Chọn $h_1, k_1, h_2, k_2 \in \{1; 2; \dots; 10\}$ sao cho $h_1, k_1 \in \{1; 2; 3; 4; 5\}$; $h_2 = 5 + h_1;\; k_2 = k_1 + 5$. Khi đó $h_1 + k_1 \equiv h_2 + k_2 \pmod{10}$ và $c^{h_1} + c^{k_1} \equiv c^{h_2} + c^{k_2} \pmod{11}$. Vậy nếu $n \equiv c \pmod{11}$ thì $n$ không thỏa mãn.
- Nếu $n \equiv 10 \pmod{11}$ thì $n^2 \equiv 1 \pmod{11}$ và $n^8 \equiv 1 \pmod{11}$. Chọn $h_1 = 1, k_1 = 2, h_2 = 3, k_2 = 10$. Khi đó $h_1 + k_1 \equiv h_2 + k_2 \pmod{10}$ và $10^{h_1} + 10^{k_1} \equiv 10^{h_2} + 10^{k_2} \pmod{11}$. Vậy $n \equiv 10 \pmod{11}$ không thỏa mãn.

Dễ dàng chứng minh được $2, 6, 7, 8$ là các căn nguyên thủy $\pmod{11}$. Vậy số tự nhiên $n$ thỏa mãn đề bài khi và chỉ khi $n \equiv g \pmod{11}$ trong đó $g \in \{2; 6; 7; 8\}$.

**Bài toán 10.** *Chứng minh rằng tồn tại một phân hoạch của tập hợp $\{1, 2, \dots, 2010\}$ thành các tập con rời nhau sao cho mỗi tập con có $5$ phần tử và tổng các phần tử trong mỗi tập con chia hết cho $2011$.*

**Lời giải.** Vì $2011$ là số nguyên tố nên tồn tại căn nguyên thủy $g \pmod{2011}$, tức là tồn tại số nguyên $g$ sao cho $g$ không chia hết cho $2011$ và cấp của $g \pmod{2011}$ là $2010$. Khi đó $g - 1$ không chia hết cho $2011$ và $1, g, \dots, g^{2009}$ là hệ thặng dư thu gọn $\pmod{2011}$.

Xét các tập hợp:

$$\begin{aligned}
A_1 &= \{1, g^{402}, g^{402 \cdot 2}, g^{402 \cdot 3}, g^{402 \cdot 4}\}, \\
A_2 &= \{g, g^{402 + 1}, g^{402 \cdot 2 + 1}, g^{402 \cdot 3 + 1}, g^{402 \cdot 4 + 1}\}, \\
&\;\;\vdots \\
A_{402} &= \{g^{401}, g^{402 + 401}, g^{402 \cdot 2 + 401}, g^{402 \cdot 3 + 401}, g^{402 \cdot 4 + 401}\}.
\end{aligned}$$

Ta có $(1 + g^{402} + g^{402 \cdot 2} + g^{402 \cdot 3} + g^{402 \cdot 4})(g^{402} - 1) = g^{2010} - 1$. Vì $g^{2010} \equiv 1 \pmod{2011}$ và $g^{402} - 1$ không chia hết cho $2011$ nên

$$1 + g^{402} + g^{402 \cdot 2} + g^{402 \cdot 3} + g^{402 \cdot 4} \equiv 0 \pmod{2011}.$$

Vì $1, g, \dots, g^{2009}$ là hệ thặng dư thu gọn $\pmod{2011}$ nên với mỗi số nguyên $k$ thỏa mãn $0 \le k \le 2009$ tồn tại $a_k \in \{1; 2; \dots; 2010\}$ sao cho $g^k \equiv a_k \pmod{2011}$. Ta có $a_i \ne a_j$ với $i \ne j$. Xét các tập hợp:

$$\begin{aligned}
B_1 &= \{1, a_{402}, a_{402 \cdot 2}, a_{402 \cdot 3}, a_{402 \cdot 4}\}, \\
B_2 &= \{a_1, a_{402 + 1}, a_{402 \cdot 2 + 1}, a_{402 \cdot 3 + 1}, a_{402 \cdot 4 + 1}\}, \\
&\;\;\vdots \\
B_{402} &= \{a_{401}, a_{402 + 401}, a_{402 \cdot 2 + 401}, a_{402 \cdot 3 + 401}, a_{402 \cdot 4 + 401}\}.
\end{aligned}$$

Khi đó $B_i \cap B_j = \varnothing$ với $i, j \in \{1; 2; \dots; 402\}$ và $i \ne j$, đồng thời $\bigcup_{i = 1}^{402} B_i = \{1; 2; \dots; 2010\}$. Vậy tồn tại một phân hoạch của tập hợp $\{1; 2; \dots; 2010\}$ thành các tập con rời nhau sao cho mỗi tập con có $5$ phần tử và tổng các phần tử trong mỗi tập con chia hết cho $2011$.

*Mở rộng:* Cho số nguyên $n > 1$ và số nguyên $x$ nguyên tố cùng nhau với $n$. Một cách tương tự, chúng ta định nghĩa $x$ là căn nguyên thủy $\pmod n$ khi và chỉ khi số nguyên dương $d$ nhỏ nhất thỏa mãn $x^d \equiv 1 \pmod n$ là $\varphi(n)$. Người ta đã chứng minh được rằng nếu số nguyên dương $n$ có dạng $p^k$ hoặc $2p^k$ (trong đó $p$ là số nguyên tố lẻ và $k$ là số nguyên dương) hoặc $n \in \{2, 4\}$ thì $n$ có căn nguyên thủy.

## Bài tập

**Bài 1.** Cho số nguyên dương $n > 1$ sao cho $p = 2^n + 1$ là số nguyên tố. Chứng minh rằng $3$ là căn nguyên thủy $\pmod p$.

**Bài 2.** Cho số tự nhiên $k$ sao cho $p = 4k + 3$ là số nguyên tố. Giả sử $g$ là một căn nguyên thủy $\pmod p$ thỏa mãn $g^2 \equiv g + 1 \pmod p$. Chứng minh rằng $g - 2$ cũng là một căn nguyên thủy $\pmod p$.

**Bài 3.** Tìm tất cả các số tự nhiên $n$ có hai chữ số (nghĩa là $n = 10a + b$, trong đó $a, b \in \{0; 1; \dots; 9\}$ và $a \ne 0$) sao cho với mọi số nguyên $k$ ($k \ne 0$) ta có $k^a - k^b$ chia hết cho $n$.

**Bài 4.** Cho số nguyên tố lẻ $p$. Tìm tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn đồng thời các điều kiện sau:
- i) nếu $m, n \in \mathbb{Z}$ và $m \equiv n \pmod p$ thì $f(m) = f(n)$;
- ii) $f(mn) = f(m)f(n)$ với mọi $m, n \in \mathbb{Z}$.

**Bài 5.** Cho số nguyên tố lẻ $p$ và tập hợp $S = \{n_1; n_2; \dots; n_k\}$ gồm các số chính phương nguyên tố cùng nhau với $p$. Tìm số $k$ nhỏ nhất sao cho tồn tại một tập con $A$ của tập hợp $S$ mà tích các phần tử của $A$ đồng dư với $1 \pmod p$.

**Bài 6.** Chứng minh rằng tồn tại một phân hoạch của tập hợp $S = \{1^3; 2^3; \dots; 2000^3\}$ thành $25$ tập hợp con sao cho tổng tất cả các phần tử của mỗi tập con chia hết cho $2001^2$.

**Bài 7 (Đề thi chọn đội tuyển Serbia dự thi IMO 2013).** Cho số nguyên tố $p > 3$. Với tập con $S$ khác rỗng bất kì của $\mathbb{Z}$ và $a \in \mathbb{Z}$, đặt

$$S_a = \big\{x \in \{0, 1, \dots, p - 1\} \mid \exists s \in S : x \equiv as \pmod p\big\}.$$

a) Tìm tất cả các giá trị của $k \in \mathbb{N}^*$ ($k \ge 2$) sao cho tồn tại tập con $S$ khác rỗng của tập hợp $\{1, 2, \dots, p - 1\}$ mà trong số các tập hợp $S_1, S_2, \dots, S_{p - 1}$ có đúng $k$ tập hợp khác nhau từng đôi một.

b) Hỏi có bao nhiêu tập con $S$ khác rỗng của tập hợp $\{1, 2, \dots, p - 1\}$ mà trong số các tập hợp $S_1, S_2, \dots, S_{p - 1}$ có đúng hai tập hợp khác nhau?
