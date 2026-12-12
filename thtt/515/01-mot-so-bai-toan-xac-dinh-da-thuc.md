---
layout: thtt_article
title: "Một số bài toán xác định đa thức"
slug: "01-mot-so-bai-toan-xac-dinh-da-thuc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 515
month: 5
year: 2020
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/515/01-mot-so-bai-toan-xac-dinh-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

**Kiến thức cơ bản:**

1. Với mọi cặp đa thức $f(x), g(x)$ trong đó $g(x) \ne 0$, tồn tại duy nhất cặp đa thức $q(x), r(x)$ sao cho $f(x) = g(x) \cdot q(x) + r(x)$ và bậc của $r(x)$ nhỏ hơn bậc của $g(x)$.
   - Nếu $r(x) = 0$, thì đa thức $f(x)$ chia hết cho đa thức $g(x)$.
   - Nếu $r(x) \ne 0$, thì đa thức $f(x)$ không chia hết cho đa thức $g(x)$, khi đó $q(x)$ là đa thức thương và $r(x)$ là đa thức dư.
2. Đa thức dư khi chia $f(x)$ cho nhị thức $(x - a)$ bằng giá trị của đa thức $f(x)$ tại $x = a$.
3. Đa thức $f(x)$ chia hết cho $(x - a)$ khi và chỉ khi $f(a) = 0$.

## I. Xác định đa thức trong phép chia đa thức

**Bài 1.1.** *Cho đa thức $P(x) = x^4 - 4x^3 - 19x^2 + 106x + m$. Biết $P(x)$ chia hết cho $x + 5$, tìm số dư $r$ khi chia $P(x)$ cho $x - 3$.*

**Lời giải.** Từ $P(x)$ chia hết cho $(x + 5)$ nên $P(-5) = 0$, do đó:
$$(-5)^4 - 4(-5)^3 - 19(-5)^2 + 106 \cdot (-5) + m = 0 \iff m = -120.$$
Với $m = -120$ thì $P(x) = x^4 - 4x^3 - 19x^2 + 106x - 120$.

Khi đó số dư $r$ khi chia $P(x)$ cho $x - 3$ là:
$$r = P(3) = 3^4 - 4 \cdot 3^3 - 19 \cdot 3^2 + 106 \cdot 3 - 120 = 0.$$

*Nhận xét.* Bài toán xác định giá trị dư khi chia đa thức bậc 4 cho nhị thức bậc nhất.

---

**Bài 1.2.** *a) Tìm đa thức dư khi chia đa thức $x^{33} - 2x^{16} + 1$ cho $x^2 - 4$.*
*b) Tìm đa thức dư trong phép chia đa thức $f(x) = x^{2021} + x^{2020} + x^{2019} + \dots + x + 1$ cho $x^2 - 1$.*

**Lời giải.** a) Do đa thức chia là đa thức bậc 2 nên:
$$x^{33} - 2x^{16} + 1 = (x^2 - 4) \cdot Q(x) + (ax + b).$$
Thay $x = \pm 2$ vào đẳng thức trên, ta có:
$$\begin{cases} 2a + b = 8589803521 \\ -2a + b = -8590065663 \end{cases} \Rightarrow \begin{cases} a = 4294967296 \\ b = -131071. \end{cases}$$
Vậy đa thức dư cần tìm là: $4294967296x - 131071$ (bản in ghi $429467296x - 1310714$ do lỗi in).

b) Do đa thức chia là đa thức bậc 2 nên:
$$x^{2021} + x^{2020} + \dots + x + 1 = (x^2 - 1) \cdot Q(x) + (ax + b).$$
Thay $x = \pm 1$ vào đẳng thức trên, ta có:
$$\begin{cases} a + b = 2022 \\ -a + b = 0 \end{cases} \iff a = b = 1011.$$
Vậy đa thức dư cần tìm là: $1011x + 1011$.

*Nhận xét.* Bài toán xác định đa thức dư khi đa thức chia là đa thức bậc hai.

---

**Bài 1.3.** *Khi chia đa thức $x^8$ cho $x + \frac{1}{2}$, ta được thương là $f(x)$ và dư là số $r_1$. Khi chia $f(x)$ cho $x + \frac{1}{2}$, ta được thương là $g(x)$ và dư là số $r_2$. Tính $r_2$.*

**Lời giải.** Đặt $a = -\frac{1}{2}$, ta có: $x^8 = (x - a) \cdot f(x) + r_1$.
Cho $x = a$ thì $r_1 = a^8$, do đó: $x^8 - a^8 = (x - a) \cdot f(x)$.
Suy ra:
$$f(x) = \frac{x^8 - a^8}{x - a} = (x^4 + a^4)(x^2 + a^2)(x + a).$$
Ta có: $(x^4 + a^4)(x^2 + a^2)(x + a) = (x - a) \cdot g(x) + r_2$.
Cho $x = a$, ta được: $2a^4 \cdot 2a^2 \cdot 2a = r_2 \Rightarrow r_2 = 8a^7$.
Thay $a = -\frac{1}{2}$, ta được $r_2 = 8 \cdot \left(-\frac{1}{2}\right)^7 = -\frac{1}{16}$.

*Nhận xét.* Bài toán xác định đa thức thương trong phép chia thứ nhất từ đó xác định được số dư trong phép chia thứ hai.

---

**Bài 1.4.** *Tìm đa thức dư $r(x)$ của phép chia đa thức $f(x)$ cho $(x - 1)(x^3 + 1)$, biết $f(x)$ chia cho $x - 1$ dư $1$, $f(x)$ chia cho $x^3 + 1$ dư $x^2 + x + 1$.*

**Lời giải.** Ta có:
$$f(x) = (x - 1)(x^3 + 1) q(x) + ax^3 + bx^2 + cx + d \quad (a, b, c, d \in \mathbb{R}) \quad (1).$$
$$f(x) = (x^3 + 1)[(x - 1)q(x) + a] + bx^2 + cx + d - a \quad (2).$$
Do $f(x)$ chia cho $x^3 + 1$ dư $x^2 + x + 1$, suy ra $bx^2 + cx + d - a = x^2 + x + 1$ với mọi $x$, do đó $b = 1, c = 1, d - a = 1$ (3).
Lại có $f(1) = 1$, từ (1) suy ra: $a + b + c + d = 1$. Kết hợp với (3), suy ra:
$$\begin{cases} a + 1 + 1 + d = 1 \\ d - a = 1 \end{cases} \iff a = -1, d = 0.$$
Vậy $r(x) = -x^3 + x^2 + x$.

*Nhận xét.* Bài toán tìm đa thức dư dựa vào quan hệ giữa hai phép chia có dư.

---

**Bài 1.5.** *Cho đa thức $P(x) = x^4 - x^3 + ax^2 + bx + c$. Biết $P(x)$ chia cho $x^2 + d$ có dư là $x$ và $P(x)$ chia cho $x^2 - d$ có dư là $-x$. Tìm đa thức $P(x)$.*

**Lời giải.** Thực hiện phép chia ta có:
- $P(x)$ chia cho $x^2 + d$ dư $(b + d)x + c - ad + d^2$;
- $P(x)$ chia cho $x^2 - d$ dư $(b - d)x + c + ad + d^2$.

Đồng nhất các hệ số ta có:
$$\begin{cases} b + d = 1 \\ c - ad + d^2 = 0 \\ b - d = -1 \\ c + ad + d^2 = 0 \end{cases} \iff \begin{cases} b = 0 \\ d = 1 \\ c - ad + d^2 = 0 \\ c + ad + d^2 = 0 \end{cases} \iff \begin{cases} a = 0 \\ b = 0 \\ c = -1 \\ d = 1. \end{cases}$$
Vậy $P(x) = x^4 - x^3 - 1$.

*Nhận xét.* Bài toán tìm đa thức bị chia bậc 4 thông qua hai phép chia có dư.

---

**Bài 1.6.** *Cho đa thức $P(x) = ax^5 + bx^4 + cx^3 + dx^2 + ex + f$. Biết đa thức $P(x)$ chia cho đa thức $f(x) = x^3 + 3x^2 - 4x - 5$ thì được đa thức dư $r(x) = x^2 - 3x + 7$ và $P(-1) = 18;\; P(1) = -20;\; P(2) = 75$. Xác định đa thức $P(x)$.*

**Lời giải.** Theo giả thiết có:
$$P(x) = f(x) \cdot (ax^2 + mx + n) + r(x) \iff P(x) = (x^3 + 3x^2 - 4x - 5)(ax^2 + mx + n) + x^2 - 3x + 7.$$
Ta có: $f(-1) = 1;\; f(1) = -5;\; f(2) = 7$ và $r(-1) = 11;\; r(1) = 5;\; r(2) = 5$.

Từ $P(-1) = 18;\; P(1) = -20;\; P(2) = 75$, ta có hệ phương trình:
$$\begin{cases} a - m + n = 7 \\ a + m + n = 5 \\ 4a + 2m + n = 10 \end{cases} \iff \begin{cases} 2m = -2 \\ a + m + n = 5 \\ 4a + 2m + n = 10 \end{cases} \iff \begin{cases} m = -1 \\ a - 1 + n = 5 \\ 4a - 2 + n = 10 \end{cases} \iff \begin{cases} a = 2 \\ m = -1 \\ n = 4. \end{cases}$$
Vậy $P(x) = (x^3 + 3x^2 - 4x - 5)(2x^2 - x + 4) + x^2 - 3x + 7$.
Khai triển và thu gọn ta có:
$$P(x) = 2x^5 + 5x^4 - 7x^3 + 7x^2 - 14x - 13.$$

*Nhận xét.* Bài toán tìm đa thức bị chia khi đã biết đa thức chia và đa thức dư, đồng thời biết một số giá trị của đa thức bị chia.

## II. Tìm các hệ số của đa thức trong phép chia đa thức

**Bài 2.1.** *Cho đa thức $f(x) = (2020x^2 + 2021x - 2020)^{2022}$. Tính tổng $S$ các hệ số của các hạng tử có chứa lũy thừa lẻ của $x$.*

**Lời giải.** Ta có:
$$f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0,$$
$f(x)$ là đa thức bậc chẵn và là bậc $4044$. Suy ra:
$$f(1) = a_n + a_{n-1} + \dots + a_1 + a_0; \quad n \text{ là số chẵn}.$$
$$f(-1) = (-1)^n a_n + (-1)^{n-1} a_{n-1} + \dots + (-1)a_1 + a_0 = a_n - a_{n-1} + \dots - a_1 + a_0.$$
Do đó $f(1) - f(-1) = 2S$. Mà:
$$f(1) - f(-1) = (2020 \cdot 1^2 + 2021 \cdot 1 - 2020)^{2022} - [2020 \cdot (-1)^2 + 2021 \cdot (-1) - 2020]^{2022} = 2021^{2022} - 2021^{2022} = 0.$$
Do đó $2S = 0 \iff S = 0$.

*Nhận xét.* Bài toán tìm tổng các hệ số của đa thức bậc $n$ dựa vào giá trị đa thức tại $x = \pm 1$.

---

**Bài 2.2.** *Khai triển biểu thức $(1 + 7x + 2x^2)^{15}$ ta được đa thức $a_0 + a_1 x + a_2 x^2 + \dots + a_{30} x^{30}$. Tính giá trị của biểu thức $M = a_0 - 3a_1 + 9a_2 - 27a_3 + \dots + (-3)^{30} a_{30}$.*

**Lời giải.** Đặt $P(x) = (1 + 7x + 2x^2)^{15} = a_0 + a_1 x + a_2 x^2 + \dots + a_{30} x^{30}$.
$$M = a_0 + (-3)a_1 + (-3)^2 a_2 + (-3)^3 a_3 + \dots + (-3)^{30} a_{30} \Rightarrow M = P(-3) = [1 + 7 \cdot (-3) + 2 \cdot (-3)^2]^{15} = (-2)^{15} = -32768.$$

*Nhận xét.* Bài toán tính giá trị của biểu thức dựa vào tính giá trị của đa thức tại $x = -3$.

---

**Bài 2.3.** *Xét đa thức $P(x) = (1 - x + x^2 - x^3 + \dots - x^{2019} + x^{2020}) \times (1 + x + x^2 + x^3 + \dots + x^{2019} + x^{2020})$. Khai triển và viết $P(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_{4040} x^{4040}$. Hãy tìm $S = a_0 + a_1 + a_2 + \dots + a_{4040}$.*

**Lời giải.** Xét:
$$\begin{aligned}
P(x) \cdot (x + 1)(x - 1) &= (1 - x + x^2 - x^3 + \dots - x^{2019} + x^{2020})(x + 1) \\
&\quad \times (1 + x + x^2 + x^3 + \dots + x^{2019} + x^{2020})(x - 1) \\
\iff P(x) \cdot (x^2 - 1) &= (x^{2021} + 1)(x^{2021} - 1) \\
\Rightarrow P(x) \cdot (x^2 - 1) &= x^{4042} - 1 \\
\Rightarrow P(x) \cdot (x^2 - 1) &= (x^2 - 1)(x^{4040} + x^{4038} + \dots + x^2 + 1) \\
\Rightarrow P(x) &= x^{4040} + x^{4038} + \dots + x^2 + 1.
\end{aligned}$$
Suy ra $S = a_0 + a_1 + a_2 + \dots + a_{4040} = P(1) = 1 + 1 + 1 + \dots + 1 = 2021$.

*Nhận xét.* Để tính tổng các hệ số của đa thức, trước tiên rút gọn đa thức một cách hợp lý.

---

**Bài 2.4.** *Cho đa thức $P(x) = x^{2015} + ax^{2013} + bx^{2000} + cx^7 + 2016x + 1$ thỏa mãn $P(x)$ chia cho $x - 2$ dư $4$ và chia cho $x - 3$ dư $7$. Cho $Q(x) = x^{2015} + ax^{2013} + bx^{2000} + cx^7 + mx + n$ chia hết cho $(x - 2)(x - 3)$. Tính giá trị $T = m + n^4$.*

**Lời giải.** Ta có: $P(x) - Q(x) = 2016x + 1 - mx - n$.
Lại có: $P(2) = 4;\; P(3) = 7;\; Q(2) = 0;\; Q(3) = 0$.
$$\Rightarrow \begin{cases} P(2) - Q(2) = 4 \\ P(3) - Q(3) = 7 \end{cases} \Rightarrow \begin{cases} 2016 \cdot 2 + 1 - 2m - n = 4 \\ 2016 \cdot 3 + 1 - 3m - n = 7 \end{cases} \iff \begin{cases} m = 2013 \\ n = 3 \end{cases} \Rightarrow T = m + n^4 = 2013 + 3^4 = 2022$$
(chú ý $2013 + 3^4 = 2013 + 81 = 2094$; bản in tính nhầm $3^4 = 9$ thành $2022$).

*Nhận xét.* Bài toán tính giá trị biểu thức có các hệ số của đa thức bị chia bằng cách tìm các hệ số.

---

**Bài 2.5.** *Cho đa thức $f(x)$ bậc 4 có hệ số bậc cao nhất bằng $1$. Biết $f(1) = 3, f(3) = 11, f(5) = 27$. Tính $f(-2) + 7 \cdot f(6)$.*

**Lời giải.** Ta có: $f(1) = 3 = 1^2 + 2;\; f(3) = 11 = 3^2 + 2;\; f(5) = 27 = 5^2 + 2$.
Đặt $g(x) = f(x) - (x^2 + 2)$, ta có $g(1) = g(3) = g(5) = 0$.
Suy ra: $g(x) = (x - 1)(x - 3)(x - 5)(x - k)$.
Do đó: $f(x) = (x - 1)(x - 3)(x - 5)(x - k) + x^2 + 2$.
Ta có:
$$f(-2) = -3 \cdot (-5) \cdot (-7) \cdot (-2 - k) + 6 = 3 \cdot 5 \cdot 7 \cdot (2 + k) + 6.$$
Tương tự: $f(6) = 5 \cdot 3 \cdot 1 \cdot (6 - k) + 38$. Do đó:
$$f(-2) + 7f(6) = 3 \cdot 5 \cdot 7 \cdot 8 + 266 + 6 = 1112.$$

*Nhận xét.* Bài toán tính tổng các giá trị của đa thức có bậc bốn bằng cách đặt đa thức trung gian phù hợp nhận các giá trị làm nghiệm.

---

**Bài 2.6.** *Cho hai đa thức $P(x) = 6x^4 - 7x^3 - 12x^2 + ax + 2$ và $Q(x) = x^2 + bx - 2$. Xác định $a, b$ để đa thức $P(x)$ chia hết cho $Q(x)$.*

**Lời giải.** Thực hiện phép chia ta có:
$$P(x) = Q(x) \cdot [6x^2 - (7 + 6b)x + 7b + 6b^2] + (a - 6b^3 - 7b^2 - 12b - 14)x + 12b^2 + 14b + 2.$$
$P(x)$ chia hết cho $Q(x) \iff (a - 6b^3 - 7b^2 - 12b - 14)x + 12b^2 + 14b + 2 = 0$ với $\forall x$
$$\iff \begin{cases} a - 6b^3 - 7b^2 - 12b - 14 = 0 & (1) \\ 12b^2 + 14b + 2 = 0 & (2). \end{cases}$$
Giải phương trình (2) ta được $b \in \left\{-1; -\frac{1}{6}\right\}$.
- Với $b = -1$ thay vào (1), tìm được $a = 3$.
- Với $b = -\frac{1}{6}$ thay vào (1), tìm được $a = \frac{73}{6}$.

Vậy cặp $(a, b)$ cần tìm là: $(3; -1),\; \left(\frac{73}{6}; -\frac{1}{6}\right)$.

*Nhận xét.* Bài toán xác định hệ số của đa thức để được phép chia hết bằng việc thực hiện phép chia hai đa thức.

---

**Bài 2.7.** *Khi chia đa thức $P(x) = x^{81} + ax^{57} + bx^{41} + cx^{19} + 2x + 1$ cho $(x - 1)$ được số dư là $5$ và chia $P(x)$ cho $(x - 2)$ được số dư là $-4$. Hãy tìm các số thực $A, B$ biết đa thức $Q(x) = x^{81} + ax^{57} + bx^{41} + cx^{19} + Ax + B$ chia hết cho đa thức $(x^2 - 3x + 2)$.*

**Lời giải.** Ta có: $P(1) = 5 \Rightarrow 1 + a + b + c + 2 + 1 = 5 \iff a + b + c = 1$.
Lại có: $P(2) = -4 \Rightarrow 2^{81} + a \cdot 2^{57} + b \cdot 2^{41} + c \cdot 2^{19} + 2 \cdot 2 + 1 = -4 \iff 2^{81} + a \cdot 2^{57} + b \cdot 2^{41} + c \cdot 2^{19} = -9$.
Từ $Q(x)$ chia hết cho đa thức $(x^2 - 3x + 2) = (x - 1)(x - 2)$ suy ra $Q(1) = Q(2) = 0$.
Ta có:
- $Q(1) = 0 \Rightarrow 1 + a + b + c + A + B = 0 \Rightarrow A + B = -2$ (1);
- $Q(2) = 0 \Rightarrow 2^{81} + a \cdot 2^{57} + b \cdot 2^{41} + c \cdot 2^{19} + 2A + B = 0 \Rightarrow 2A + B = 9$ (2).

Từ (1) và (2) suy ra: $A = 11;\; B = -13$.

*Nhận xét.* Bài toán xác định hệ số của đa thức trong phép chia có dư và phép chia hết của đa thức.

---

**Bài 2.8.** *Xác định các hệ số $a, b, c$ của đa thức $P(x) = ax^3 + bx^2 + cx - 2007$ sao cho khi chia $P(x)$ cho $(x - 16)$ được số dư là $29938$, khi chia $P(x)$ cho $(x^2 - 10x + 21)$ thì được dư là $\frac{10873}{16}x - 3750$.*

**Lời giải.** Ta có:
$$P(16) = 29938 \Rightarrow a \cdot 16^3 + b \cdot 16^2 + c \cdot 16 - 2007 = 29938 \iff 256a + 16b + c = \frac{31945}{16} \quad (1).$$
Ta có: $P(x) = (x - 3)(x - 7) \cdot Q(x) + \frac{10873}{16}x - 3750$.
Suy ra:
$$P(3) = -\frac{27381}{16} \Rightarrow a \cdot 3^3 + b \cdot 3^2 + c \cdot 3 - 2007 = -\frac{27381}{16} \iff 9a + 3b + c = \frac{1577}{16} \quad (2);$$
$$P(7) = \frac{16111}{16} \Rightarrow a \cdot 7^3 + b \cdot 7^2 + c \cdot 7 - 2007 = \frac{16111}{16} \iff 49a + 7b + c = \frac{6889}{16} \quad (3).$$
Từ (1), (2) và (3) có hệ:
$$\begin{cases} 256a + 16b + c = \frac{31945}{16} \\ 9a + 3b + c = \frac{1577}{16} \\ 49a + 7b + c = \frac{6889}{16}. \end{cases}$$
Giải hệ phương trình, tìm được: $a = 7, b = 13, c = -3{,}4375$.

*Nhận xét.* Bài toán xác định hệ số của đa thức bị chia có bậc ba trong hai phép chia có dư.

## III. Xác định đa thức khi biết các giá trị của đa thức

**Bài 3.1.** *Tìm đa thức bậc ba $P(x)$ biết: $P(0) = 10;\; P(1) = 12;\; P(2) = 4;\; P(3) = 1$.*

**Lời giải.** Gọi đa thức cần tìm là: $P(x) = ax^3 + bx^2 + cx + d$.
Do $P(0) = 10$ nên $d = 10$. Do $P(1) = 12;\; P(2) = 4;\; P(3) = 1$ nên ta có hệ phương trình:
$$\begin{cases} a + b + c = 2 \\ 4a + 2b + c = -3 \\ 9a + 3b + c = -3 \end{cases} \Rightarrow \begin{cases} a + b + c = 2 \\ 3a + b = -5 \\ 8a + 2b = -5 \end{cases} \Rightarrow \begin{cases} a + b + c = 2 \\ a = 2{,}5 \\ b = -12{,}5 \end{cases} \Rightarrow \begin{cases} c = 12 \\ a = 2{,}5 \\ b = -12{,}5. \end{cases}$$
$\Rightarrow P(x) = 2{,}5x^3 - 12{,}5x^2 + 12x + 10$.

*Nhận xét.* Bài toán xác định đa thức bậc ba tổng quát, khi biết 4 giá trị của đa thức.

---

**Bài 3.2.** *Tìm đa thức $P(x) = x^4 + ax^3 + bx^2 + cx - 13$ biết $P(1) = 1,\; P(2) = 6,\; P(3) = 11$.*

**Lời giải.** Từ $P(1) = 1,\; P(2) = 6,\; P(3) = 11$, ta có:
$$\begin{cases} 1^4 + a \cdot 1^3 + b \cdot 1^2 + c \cdot 1 - 13 = 1 \\ 2^4 + a \cdot 2^3 + b \cdot 2^2 + c \cdot 2 - 13 = 6 \\ 3^4 + a \cdot 3^3 + b \cdot 3^2 + c \cdot 3 - 13 = 11 \end{cases} \iff \begin{cases} a + b + c = 13 & (1) \\ 8a + 4b + 2c = 3 & (2) \\ 9a + 3b + c = -19 & (3). \end{cases}$$
Suy ra $(a + b + c) + (9a + 3b + c) - (8a + 4b + 2c) = 13 - 19 - 3 \iff a = -4{,}5$.
Thay $a = -4{,}5$ vào (1) và (2), suy ra:
$$\begin{cases} -4{,}5 + b + c = 13 \\ 8 \cdot (-4{,}5) + 4b + 2c = 3 \end{cases} \iff \begin{cases} b + c = 17{,}5 \\ 4b + 2c = 39 \end{cases} \iff \begin{cases} b = 2 \\ c = 15{,}5. \end{cases}$$
Vậy $P(x) = x^4 - 4{,}5x^3 + 2x^2 + 15{,}5x - 13$.

*Nhận xét.* Bài toán xác định đa thức bậc 4 cần tìm ba hệ số khi biết ba giá trị của đa thức.

---

**Bài 3.3.** *Tìm đa thức $P(x) = x^4 + ax^3 + bx^2 + cx + d$, biết $P(0) = P(1) = 12;\; P(2) = 0;\; P(4) = 60$.*

**Lời giải.** Từ $P(0) = 12$, suy ra $d = 12$. Ta có đa thức $P(x) = x^4 + ax^3 + bx^2 + cx + 12$.
Từ $P(1) = 12;\; P(2) = 0;\; P(4) = 60$, ta có:
$$\begin{cases} a + b + c = -1 \\ 4a + 2b + c = -14 \\ 16a + 4b + c = -52. \end{cases}$$
Giải hệ tìm được: $a = -2,\; b = -7,\; c = 8$.
Vậy $P(x) = x^4 - 2x^3 - 7x^2 + 8x + 12$.

*Nhận xét.* Bài toán xác định đa thức bậc 4, cần tìm bốn hệ số khi biết bốn giá trị của đa thức, cách giải dựa vào việc giải hệ phương trình ba ẩn.

---

**Bài 3.4.** *Cho $P(x)$ là đa thức bậc 4 có hệ số cao nhất bằng $1$, thỏa mãn: $P(-2) = 4;\; P(-1) = -2;\; P(1) = -11;\; P(2) = 6$. Tìm đa thức $P(x)$.*

**Lời giải.** *Cách 1.* Đặt
$$P(x) = (x + 2)(x + 1)(x - 1)(x - 2) + a(x + 2)(x + 1)(x - 1) + b(x + 2)(x + 1) + c(x + 2) + d.$$
Vì $P(-2) = 4 \Rightarrow d = 4$ suy ra:
$$P(x) = (x + 2)(x + 1)(x - 1)(x - 2) + a(x + 2)(x + 1)(x - 1) + b(x + 2)(x + 1) + c(x + 2) + 4.$$
Vì $P(-1) = -2 \Rightarrow c(-1 + 2) + 4 = -2 \Rightarrow c = -6$.
$$\Rightarrow P(x) = (x + 2)(x + 1)(x - 1)(x - 2) + a(x + 2)(x + 1)(x - 1) + b(x + 2)(x + 1) - 6x - 8.$$
Tương tự, vì $P(1) = -11 \Rightarrow b = \frac{1}{2}$; $P(2) = 6 \Rightarrow a = \frac{5}{3}$.
Do đó:
$$P(x) = (x + 2)(x + 1)(x - 1)(x - 2) + \frac{5}{3}(x + 2)(x + 1)(x - 1) + \frac{1}{2}(x + 2)(x + 1) - 6x - 8.$$
Thực hiện phép nhân và thu gọn ta được:
$$P(x) = x^4 + \frac{5}{3}x^3 - \frac{7}{6}x^2 - \frac{37}{6}x - \frac{19}{3}.$$

*Cách 2.* Từ $P(-1) = -2;\; P(1) = -11;\; P(2) = 6;\; P(-2) = 4$, xét đa thức bậc bốn $Q(x) = (x^2 - 1)(x^2 - 4)$.
Ta có $Q(1) = Q(2) = Q(-1) = Q(-2) = 0$.
Giả sử $P(x) = Q(x) + ax^3 + bx^2 + cx + d$. Ta có hệ:
$$\begin{cases} -11 = a + b + c + d \\ 6 = 8a + 4b + 2c + d \\ -2 = -a + b - c + d \\ 4 = -8a + 4b - 2c + d \end{cases} \Rightarrow \begin{cases} 2b + 2d = -13 \\ 8b + 2d = 10 \end{cases} \iff \begin{cases} b = \frac{23}{6} \\ d = -\frac{31}{3}. \end{cases}$$
Suy ra $a = \frac{5}{3},\; c = -\frac{37}{6}$.
Vậy $P(x) = (x^2 - 1)(x^2 - 4) + \frac{5}{3}x^3 + \frac{23}{6}x^2 - \frac{37}{6}x - \frac{31}{3}$.
Khai triển và thu gọn ta có:
$$P(x) = x^4 + \frac{5}{3}x^3 - \frac{7}{6}x^2 - \frac{37}{6}x - \frac{19}{3}.$$

*Nhận xét.* Bài toán xác định đa thức bậc 4, cần tìm bốn hệ số khi biết bốn giá trị của đa thức. Cách giải 1) dựa vào việc đặt đa thức đã cho một cách phù hợp. Cách giải 2) lập hệ phương trình 4 ẩn.

---

**Bài 3.5.** *Xác định đa thức $P(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + 6$, biết $P(-1) = 3;\; P(1) = 21;\; P(2) = 120;\; P(3) = 543$.*

**Lời giải.** Từ $P(-1) = 3;\; P(1) = 21;\; P(2) = 120;\; P(3) = 543$, ta có hệ phương trình:
$$\begin{cases} a - b + c - d = -2 \\ a + b + c + d = 14 \\ 16a + 8b + 4c + 2d = 82 \\ 81a + 27b + 9c + 3d = 294 \end{cases} \iff \begin{cases} c = 6 - a \\ a + b + c + d = 14 \\ 8a + 4b + 2c + d = 41 \\ 27a + 9b + 3c + d = 98 \end{cases} \iff \begin{cases} c = 6 - a \\ b + d = 8 \\ 6a + 4b + d = 29 \\ 24a + 9b + d = 80 \end{cases} \iff \begin{cases} c = 6 - a \\ d = 8 - b \\ 6a + 3b = 21 \\ 24a + 8b = 72. \end{cases}$$
Tìm được: $a = 2, b = 3, c = 4, d = 5$.
Vậy $P(x) = x^5 + 2x^4 + 3x^3 + 4x^2 + 5x + 6$.

*Nhận xét.* Bài toán xác định đa thức bậc 5, cần tìm bốn hệ số khi biết bốn giá trị của đa thức.

---

**Bài 3.6.** *Xác định đa thức $P(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + e$ biết $P(-1) = -2\frac{5}{6};\; P(1) = -2\frac{1}{6};\; P(2) = -7\frac{5}{6};\; P(-3) = -19\frac{1}{2};\; P(4) = -31\frac{1}{6}$.*

**Lời giải.** Ta có:
$$P(-1) = -2\frac{5}{6} = -2 \cdot (-1)^2 + \frac{1}{3} \cdot (-1) - \frac{1}{2};$$
$$P(1) = -2\frac{1}{6} = -2 \cdot 1^2 + \frac{1}{3} \cdot 1 - \frac{1}{2}; \dots$$
$$P(4) = -31\frac{1}{6} = -2 \cdot 4^2 + \frac{1}{3} \cdot 4 - \frac{1}{2}.$$
Đặt $Q(x) = P(x) - \left(-2x^2 + \frac{1}{3}x - \frac{1}{2}\right)$. Ta có:
$$Q(-1) = Q(1) = Q(2) = Q(-3) = Q(4) = 0.$$
Do đó $Q(x)$ có các nghiệm $-1; 1; 2; -3; 4$.
Suy ra $Q(x) = (x + 1)(x - 1)(x - 2)(x + 3)(x - 4)$.
Do đó:
$$P(x) = (x + 1)(x - 1)(x - 2)(x + 3)(x - 4) - 2x^2 + \frac{1}{3}x - \frac{1}{2} = x^5 - 3x^4 - 11x^3 + 25x^2 + \frac{31}{3}x - \frac{49}{2}.$$

*Nhận xét.* Bài toán xác định đa thức bậc 5 cần tìm năm hệ số, khi biết năm giá trị của đa thức. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức tránh được giải hệ phương trình 5 ẩn.

---

**Bài 3.7.** *Cho đa thức $f(x) = ax^5 + bx^4 + cx^3 + dx^2 + ex + 102017$. Biết rằng $f(3) = 3, f(9) = 9, f(12) = 12, f(2016) = 2016$ và $f(x)$ chia cho $(x - 1)$ được dư là $b + c + d + e + 102016$. Tìm đa thức $f(x)$ (không cần thu gọn đa thức).*

**Lời giải.** Từ $f(x)$ chia cho $(x - 1)$ được dư là $(b + c + d + e + 102016)$ nên
$$f(1) = b + c + d + e + 102016.$$
Lại có $f(1) = a + b + c + d + e + 102017 \Rightarrow a = -1$.
Do đó $f(x) = -x^5 + bx^4 + cx^3 + dx^2 + ex + 102017$.
Đặt $Q(x) = f(x) - x$. Do $f(3) = 3, f(9) = 9, f(12) = 12, f(2016) = 2016$, suy ra $Q(3) = Q(9) = Q(12) = Q(2016) = 0$. Do đó $Q(x)$ có 4 nghiệm $3; 9; 12; 2016$.
Suy ra: $Q(x) = -(x - 3)(x - 9)(x - 12)(x - 2016)(x - m)$.
Vậy $f(x) = -(x - 3)(x - 9)(x - 12)(x - 2016)(x - m) + x$.
Lại có:
$$f(0) = -(-3) \cdot (-9) \cdot (-12) \cdot (-2016)(-m) = 102017 \Rightarrow m = \frac{102017}{653184}.$$
Vậy:
$$f(x) = -(x - 3)(x - 9)(x - 12)(x - 2016)\left(x - \frac{102017}{653184}\right) + x.$$

*Nhận xét.* Bài toán xác định đa thức bậc 5 cần tìm năm hệ số, khi biết năm giá trị của đa thức. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức.

---

**Bài 3.8.** *Đa thức $P(x) = x^6 + ax^5 + bx^4 + cx^3 + dx^2 + ex + f$ có giá trị $3; 0; 3; 12; 27; 48$ khi $x$ lần lượt nhận giá trị là $1; 2; 3; 4; 5; 6$. Xác định đa thức $P(x)$.*

**Lời giải.** Ta có $P(1) = 3 = 3 \cdot (1 - 2)^2;\; P(2) = 0 = 3 \cdot (2 - 2)^2; \dots;\; P(6) = 48 = 3 \cdot (6 - 2)^2$.
Đặt $Q(x) = P(x) - 3(x - 2)^2$ thì $Q(x)$ có các nghiệm $1; 2; 3; 4; 5; 6$. Do đó:
$$Q(x) = (x - 1)(x - 2)(x - 3)(x - 4)(x - 5)(x - 6)$$
$$\Rightarrow P(x) = (x - 1)(x - 2)(x - 3)(x - 4)(x - 5)(x - 6) + 3(x - 2)^2.$$
Khai triển, rút gọn ta có:
$$P(x) = x^6 - 21x^5 + 175x^4 - 735x^3 + 1627x^2 - 1776x + 732.$$

*Nhận xét.* Bài toán xác định đa thức bậc 6, cần tìm sáu hệ số. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức ta tìm được các hệ số này. Khó nhất bài toán là chọn đa thức trung gian.

---

**Bài 3.9.** *Tìm đa thức bậc sáu $P(x)$ có hệ số của $x^6$ bằng $1$, biết $P(2) = 7,\; P(-3) = -28,\; P(4) = 63,\; P(-5) = -126,\; P(6) = 215,\; P(-7) = -344$.*

**Lời giải.** Ta có: $P(2) = 7 = 2^3 - 1;\; P(-3) = -28 = (-3)^3 - 1; \dots;\; P(-7) = -344 = (-7)^3 - 1$.
Đặt $Q(x) = P(x) - (x^3 - 1)$, ta có:
$$Q(2) = Q(-3) = Q(4) = Q(-5) = Q(6) = Q(-7) = 0.$$
Do đó $Q(x)$ là đa thức bậc 6 nhận $2; -3; 4; -5; 6; -7$ làm nghiệm. Suy ra:
$$Q(x) = (x - 2)(x + 3)(x - 4)(x + 5)(x - 6)(x + 7)$$
($P(x)$ có hệ số của $x^6$ bằng $1$). Do đó:
$$P(x) = (x - 2)(x + 3)(x - 4)(x + 5)(x - 6)(x + 7) + x^3 - 1.$$
Khai triển và rút gọn, ta được:
$$P(x) = x^6 + 3x^5 - 65x^4 - 135x^3 + 1144x^2 + 1212x - 5040 + x^3 - 1 = x^6 + 3x^5 - 65x^4 - 134x^3 + 1144x^2 + 1212x - 5041.$$

*Nhận xét.* Bài toán xác định đa thức bậc 6, cần tìm sáu hệ số. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức.

---

**Bài 3.10.** *Tìm đa thức bậc sáu $P(x)$ có hệ số của $x^6$ bằng $1$, biết $P(-1) = -12,\; P(1) = -10,\; P(2) = 0,\; P(3) = 32,\; P(4) = 98,\; P(5) = 210$.*

**Lời giải.** Gọi đa thức cần tìm là: $P(x) = x^6 + ax^5 + bx^4 + cx^3 + dx^2 + ex + f$.
Ta có:
$$P(-1) = -12 = (-1 - 2)[2 \cdot (-1)^2 + 3 \cdot (-1) + 5];$$
$$P(1) = -10 = (1 - 2)[2 \cdot 1^2 + 3 \cdot 1 + 5]; \dots;$$
$$P(5) = 210 = (5 - 2)[2 \cdot 5^2 + 3 \cdot 5 + 5].$$
Đặt $Q(x) = P(x) - (x - 2)(2x^2 + 3x + 5)$. Ta có:
$$Q(-1) = Q(1) = Q(2) = Q(3) = Q(4) = Q(5) = 0.$$
$$Q(x) = (x + 1)(x - 1)(x - 2)(x - 3)(x - 4)(x - 5)$$
(vì $Q(x)$ có hệ số của $x^6$ bằng $1$).
Suy ra: $P(x) = (x + 1)(x - 1)(x - 2)(x - 3)(x - 4)(x - 5) + (x - 2)(2x^2 + 3x + 5)$.
Khai triển và rút gọn, ta được:
$$P(x) = x^6 - 14x^5 + 70x^4 - 138x^3 + 48x^2 + 153x - 130.$$

*Nhận xét.* Bài toán xác định đa thức bậc 6, cần tìm sáu hệ số. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức ta tìm được các hệ số này. Trong bài toán trên khó nhất là việc chọn đa thức trung gian.

---

**Bài 3.11.** *Cho đa thức $P(x) = x^{16} + a_{15}x^{15} + a_{14}x^{14} + \dots + a_2 x^2 + a_1 x + a_0$ thỏa mãn $P(1) = 6;\; P(2) = 6;\; P(3) = 8;\; P(4) = 12;\; P(5) = 18;\; P(6) = 26;\; P(7) = 36;\; P(8) = 48;\; P(9) = 62;\; P(10) = 78;\; P(11) = 96;\; P(12) = 116;\; P(13) = 138;\; P(14) = 162;\; P(15) = 188;\; P(16) = 216$. Hãy xác định đa thức $P(x)$ (không cần thu gọn đa thức).*

**Lời giải.** Ta có:
$$P(1) = 6 = 1^2 - 3 \cdot 1 + 8;\quad P(2) = 6 = 2^2 - 3 \cdot 2 + 8; \dots;\quad P(16) = 216 = 16^2 - 3 \cdot 16 + 8.$$
Xét $Q(x) = x^2 - 3x + 8$, đặt $H(x) = P(x) - Q(x)$ ta có $H(i) = 0\; (\forall i = \overline{1, 16})$.
Suy ra $H(x) = (x - 1)(x - 2)(x - 3) \dots (x - 16)$.
$$\Rightarrow P(x) = Q(x) + H(x) \Rightarrow P(x) = (x - 1)(x - 2)(x - 3) \dots (x - 16) + x^2 - 3x + 8.$$

*Nhận xét.* Bài toán xác định đa thức có bậc 16, biết 16 giá trị của đa thức. Bằng cách đặt đa thức trung gian nhận các giá trị là nghiệm của đa thức, từ đó tìm được đa thức ban đầu.

## IV. Xác định đa thức biết đa thức thỏa mãn các tính chất

**Bài 4.1.** *Cho $f(x)$ là đa thức bậc ba thỏa mãn $f(x) - f(x - 1) = x^2$. Tìm đa thức $f(x)$, từ đó hãy tính tổng $T = 1^2 + 2^2 + 3^2 + \dots + 2020^2$.*

**Lời giải.** Vì đa thức cần tìm là đa thức bậc ba, nên $f(x) = ax^3 + bx^2 + cx + d$.
Do $f(x) - f(x - 1) = x^2$ nên:
$$ax^3 + bx^2 + cx + d - [a(x - 1)^3 + b(x - 1)^2 + c(x - 1) + d] = x^2$$
$$\iff 3ax^2 + (2b - 3a)x + a - b + c = x^2.$$
Đồng nhất hệ số hai vế, ta có $a = \frac{1}{3};\; b = \frac{1}{2};\; c = \frac{1}{6}$.
Vậy $f(x) = \frac{1}{3}x^3 + \frac{1}{2}x^2 + \frac{1}{6}x + d$ (với $d$ tùy ý).

- Ta có: $f(x) - f(x - 1) = x^2$, cho $x$ các giá trị lần lượt $1;\; 2;\; 3;\; \dots;\; 2020$. Ta được:
$$\begin{aligned}
T &= f(1) - f(0) + f(2) - f(1) + \dots + f(2020) - f(2019) \\
&= f(2020) - f(0) \\
&= \frac{1}{3} \cdot 2020^3 + \frac{1}{2} \cdot 2020^2 + \frac{1}{6} \cdot 2020 + d - d \\
&= 2749509870.
\end{aligned}$$

*Nhận xét.* Dựa vào tính chất của đa thức, ta tìm được các hệ số của đa thức. Căn cứ vào đa thức tìm được tính tổng.

---

**Bài 4.2.** *Tìm đa thức $f(x), g(x)$ biết $f(0) = 2020,\; g(1) = 2021$ đồng thời $f(x) - f(y) = (x + y) \cdot g(x - y)$ với mọi $x, y$.*

**Lời giải.** Từ $f(x) - f(y) = (x + y) \cdot g(x - y)$ với mọi $x, y$:
- Cho $y$ bằng $-x \Rightarrow f(x) = f(-x)$ (1);
- Cho $x$ bằng $x + 1 \Rightarrow f(x + 1) - f(y) = (x + 1 + y) \cdot g(x + 1 - y)$.
  Lại cho $y = x \Rightarrow f(x + 1) - f(x) = (2x + 1) \cdot g(1) \Rightarrow f(x + 1) - f(x) = 2021 \cdot (2x + 1)$ (2).
- Cho $x$ bằng $x + 1 \Rightarrow f(x + 1) - f(y) = (x + 1 + y) \cdot g(x + 1 - y)$;
  Lại cho $y = -x \Rightarrow f(x + 1) - f(-x) = 1 \cdot g(2x + 1)$ (3).

Từ (1), (2) và (3) suy ra: $2021 \cdot (2x + 1) = g(2x + 1)$, với mọi $x$.
Do đó $g(x) = 2021x$. Từ $f(x) - f(y) = (x + y)g(x - y)$, cho $y = 0$, suy ra:
$$f(x) - f(0) = x \cdot g(x) \Rightarrow f(x) = x \cdot g(x) + f(0) \Rightarrow f(x) = x \cdot 2021x + 2020 \Rightarrow f(x) = 2021x^2 + 2020.$$
Vậy $f(x) = 2021x^2 + 2020,\; g(x) = 2021x$.

*Nhận xét.* Dựa vào quan hệ của hai đa thức, ta tìm được hai đa thức đã cho bằng cách cho các đa thức các giá trị hợp lý.

---

**Bài 4.3.** *Cho $P(x)$ là đa thức có hệ số bậc cao nhất bằng $1$ và thỏa mãn:*
$$(x^3 - 3x^2 + 3x - 2)P(x) = (x^3 + 3x^2 + 3x + 2)P(x - 1) \quad \text{với mọi } x.$$
*Xác định đa thức $P(x)$.*

**Lời giải.** Ta có:
$$(x^3 - 3x^2 + 3x - 2)P(x) = (x^3 + 3x^2 + 3x + 2)P(x - 1)$$
$$\iff (x - 2)(x^2 - x + 1)P(x) = (x + 2)(x^2 + x + 1)P(x - 1) \quad \text{với mọi } x \quad (1).$$
- Cho $x = -2 \Rightarrow (-2 - 2)[(-2)^2 - (-2) + 1]P(-2) = 0 \Rightarrow P(-2) = 0$.
- Cho $x = -1 \Rightarrow P(-1) = P(-2) = 0$.
- Cho $x = 0 \Rightarrow P(0) = P(-1) = 0$.
- Cho $x = 1 \Rightarrow P(1) = P(0) = 0$.

Do đó $P(-2) = P(-1) = P(0) = P(1) = 0$.
Khi đó ta có: $P(x) = x(x - 1)(x + 1)(x + 2) \cdot Q(x)$.
Thay vào (1) ta có:
$$(x - 2)(x^2 - x + 1)x(x - 1)(x + 1)(x + 2) \cdot Q(x) = (x + 2)(x^2 + x + 1)(x - 1)(x - 2)x(x + 1) \cdot Q(x - 1)$$
$$\Rightarrow (x^2 - x + 1) \cdot Q(x) = (x^2 + x + 1) \cdot Q(x - 1)$$
$$\Rightarrow \frac{Q(x)}{x^2 + x + 1} = \frac{Q(x - 1)}{x^2 - x + 1} \iff \frac{Q(x)}{x^2 + x + 1} = \frac{Q(x - 1)}{(x - 1)^2 + (x - 1) + 1}.$$
Đặt $R(x) = \frac{Q(x)}{x^2 + x + 1}\; (x \ne 0, -2, \pm 1) \Rightarrow R(x) = R(x - 1),\; (x \ne 0, -2, \pm 1) \Rightarrow R(x) = C$ (hằng số).
Vậy $P(x) = x(x - 1)(x + 1)(x + 2)(x^2 + x + 1)$ (do hệ số có bậc cao nhất của $P(x)$ bằng $1$).

*Nhận xét.* Dựa vào tính chất của đa thức, ta tìm được các giá trị là nghiệm của đa thức. Từ đó xác định được đa thức cần tìm.

---

**Bài 4.4.** *Cho hai đa thức $P(x) = x^2 + d\; (d \ne 0)$ và $Q(x) = x^3 + ax^2 + bx + c$ thỏa mãn $P[Q(x)] = Q[P(x)]$. Tìm đa thức $P(x), Q(x)$.*

**Lời giải.** Vì $P[Q(x)] = Q[P(x)]$
$$\Rightarrow (x^3 + ax^2 + bx + c)^2 + d = (x^2 + d)^3 + a(x^2 + d)^2 + b(x^2 + d) + c$$
$$\Rightarrow x^6 + 2ax^5 + (a^2 + 2b)x^4 + (2c + 2ab)x^3 + (b^2 + 2ac)x^2 + 2bcx + c^2 + d = (x^2 + d)^3 + a(x^2 + d)^2 + b(x^2 + d) + c.$$
Do vế phải không có hạng tử chứa $x^5$ và $x^3$ nên:
$$\begin{cases} 2a = 0 \\ 2c + 2ab = 0 \end{cases} \iff \begin{cases} a = 0 \\ c = 0. \end{cases}$$
Khi đó ta được: $Q(x) = x^3 + bx$.
$$\Rightarrow (x^3 + bx)^2 + d = (x^2 + d)^3 + b(x^2 + d)$$
$$\Rightarrow x^6 + 2bx^4 + b^2 x^2 + d = x^6 + 3dx^4 + (3d^2 + b)x^2 + bd + d^3 \quad \text{với mọi } x.$$
$$\iff \begin{cases} 2b = 3d \\ b^2 = 3d^2 + b \\ bd + d^3 = d \end{cases} \iff \begin{cases} 2b = 3d \\ b^2 = 3d^2 + b \\ b + d^2 = 1. \end{cases}$$
Giải hệ phương trình, tìm được: $b = -3;\; d = -2$.
Do đó $P(x) = x^2 - 2;\; Q(x) = x^3 - 3x$.

*Nhận xét.* Dựa vào quan hệ giữa hai đa thức, từ đó xác định các hệ số của hai đa thức.

---

**Bài 4.5.** *Cho hai đa thức $P(x), Q(x)$ đều có bậc lớn hơn $0$ và có hệ số cao nhất bằng $1$ thỏa mãn $P[Q(x)] = P(x) \cdot Q(x)$ với mọi $x \in \mathbb{R}$. Tính $Q(2021) - P(2020)$.*

**Lời giải.** Gọi bậc của $P(x)$ là $k$, bậc của $Q(x)$ là $r;\; (k, r \in \mathbb{N}^*)$. Vì $P[Q(x)] = P(x) \cdot Q(x)$ nên
$$kr = k + r \iff (k - 1)(r - 1) = 1 \Rightarrow k = r = 2.$$
Do $P(x)$ và $Q(x)$ đều có hệ số cao nhất bằng $1$ nên $P(x) = x^2 + bx + c,\; Q(x) = x^2 + mx + n$.
Theo đề bài $P[Q(x)] = P(x) \cdot Q(x)$ nên:
$$(x^2 + mx + n)^2 + b(x^2 + mx + n) + c = (x^2 + bx + c)(x^2 + mx + n)$$
$$\iff x^4 + 2mx^3 + (m^2 + b + 2n)x^2 + (2mn + mb)x + n^2 + bn + c = x^4 + (b + m)x^3 + (n + bm + c)x^2 + (cm + nb)x + nc.$$
Đồng nhất hệ số ta được:
$$\begin{cases} 2m = b + m \\ m^2 + b + 2n = n + bm + c \\ 2mn + mb = cm + nb \\ n^2 + bn + c = nc. \end{cases}$$
Từ đó ta có: $b = m,\; c = 0,\; b + n = 0$.
$$\Rightarrow P(x) = x^2 + bx,\; Q(x) = x^2 + bx - b.$$
$$Q(2021) - P(2020) = 2021^2 + 2021b - b - (2020^2 + 2020b) = 4041.$$

*Nhận xét.* Dựa vào quan hệ giữa hai đa thức, từ đó xác định bậc của hai đa thức. Khi đó ta xác định hai đa thức và tính được giá trị biểu thức.

## Một số bài toán tương tự

1. Cho đa thức bậc bốn $P(x)$ có hệ số của $x^4$ bằng $1$. Biết $P(1) = 10,\; P(2) = 20,\; P(3) = 30,\; P(-12) + P(15) = 30$. Tìm đa thức $P(x)$.
2. Cho đa thức $P(x) = ax^4 + bx^3 + cx^2 + dx - 7$. Xác định các hệ số $a, b, c, d$ biết rằng: $P(1) = 2003;\; P(2) = 2004;\; P(3) = 2005;\; P(4) = 2006$.
3. Cho đa thức $P(x) = 2x^4 + ax^2 + bx + c$. Biết $P(x)$ chia hết cho $(x - 2)$, $P(x)$ chia cho $x^2 - 1$ dư $x$. Tìm đa thức $P(x)$.
4. Cho đa thức $P(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + e$. Biết $P(1) = 0,\; P(2) = 7,\; P(3) = 26,\; P(4) = 63,\; P(5) = 124$. Tìm đa thức $P(x)$.
5. a) Tìm đa thức bậc ba $P(x)$ có hệ số của $x^3$ bằng $1$, biết
   $$P\left(\frac{1}{2}\right) = \frac{39}{8};\; P\left(\frac{3}{4}\right) = \frac{407}{64};\; P\left(\frac{1}{5}\right) = \frac{561}{125}.$$
   b) Cho đa thức $Q(x) = x^4 - 10x^3 + 40x^2 - 125x - P(-9)$. Chứng tỏ đa thức $R(x) = P(x) + Q(x)$ luôn là số chẵn với mọi $x$ là số nguyên.
6. Cho đa thức $f(x) = x^4 + ax^3 + bx^2 + cx + d$. Biết rằng khi $x$ nhận lần lượt các giá trị là: $-1;\; 2;\; 3;\; 4$ thì $f(x)$ nhận các giá trị tương ứng là $540;\; 120;\; 476;\; 1080$.
   a) Xác định đa thức $f(x)$.
   b) Tìm $x$ nguyên để $f(x)$ là số chính phương.
7. Cho $P(x)$ là đa thức với hệ số nguyên và $P(21) = 17,\; P(37) = 33$. Biết $P(N) = N + 51$. Tính giá trị của $N$.
