---
layout: thtt_article
title: "Giới hạn của dãy số nguyên và ứng dụng"
slug: 13-gioi-han-cua-day-so-nguyen-va-ung-dung
section: "Diễn đàn phương pháp giải toán"
author: "Kiều Đình Minh, Tạ Anh Dũng (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 472
month: "10"
year: 2016
magazine_pages: "34–37"
pages: [36, 37, 38, 39]
lang: vi
permalink: /thtt/472/13-gioi-han-cua-day-so-nguyen-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

*Giới hạn của dãy số là bài toán cơ bản và quan trọng của giải tích. Trong các số báo trước chúng tôi đã đề cập đến việc tìm giới hạn của nhiều loại dãy số thực. Lần này chúng tôi gửi đến bạn đọc bài toán về giới hạn của dãy số nguyên và ứng dụng của nó trong giải toán. Ta bắt đầu bằng tính chất quan trọng sau.*

### Định lý
Chứng minh rằng nếu dãy số nguyên $(a_n)$ hội tụ về $a$ thì $a$ là một số nguyên và tồn tại số tự nhiên $n_0$ sao cho với mọi $n \ge n_0$ thì $a_n = a$.

**Chứng minh.** Hiển nhiên $a \in \mathbb{Z}$. Theo giả thiết:

$$\lim_{n \to +\infty} a_n = a \Rightarrow \exists n_0 : |a_n - a| < \frac{1}{2}, \; \forall n > n_0 \Rightarrow |a_n - a| = 0, \; \forall n > n_0 \Rightarrow a_n = a, \; \forall n > n_0. \quad (\text{đpcm})$$

---

### Thí dụ 1
Cho dãy số nguyên $(a_n)$ ($n = 0, 1, 2, \dots$) thỏa mãn $0 \le a_n + 7a_{n+1} + 10a_{n+2} \le 9$, $\forall n \ge 0$. Chứng minh rằng tồn tại số tự nhiên $n_0$ sao cho với mọi $n \ge n_0$ thì $a_n = 0$.

**Lời giải.** Đặt $x_k = \min\{a_k, a_{k+1}, \dots\}$; $y_k = \max\{a_k, a_{k+1}, \dots\}$ thì $(x_k)$ là dãy tăng, $(y_k)$ là dãy giảm và $x_k \le y_k, \forall k$. Dãy $(a_n)$ bị chặn nên hai dãy $(x_k), (y_k)$ cũng bị chặn. Do đó cả hai dãy này đều hội tụ. Giả sử $\lim x_n = x$; $\lim y_n = y$. Do $x_k, y_k \in \mathbb{Z}$ nên tồn tại $n_0$ sao cho với mọi $n \ge n_0$ thì $x_n = x$; $y_n = y$.

Tồn tại $n \ge n_0$ sao cho $a_{n+2} = y$; $a_n, a_{n+1} \ge x \Rightarrow 0 \le 8x + 10y \le 9$ $(1)$.

Tương tự, tồn tại $m \ge n_0$ sao cho $a_{m+2} = x$; $a_m, a_{m+1} \le y \Rightarrow 9 \ge 10x + 8y \ge 0$ $(2)$.

Từ $(1), (2)$ và $x, y \in \mathbb{Z}$ suy ra $x = y = 0$. Do đó $\lim a_n = 0$, suy ra $a_n = 0$ với mọi $n$ đủ lớn.

---

### Thí dụ 2 *(Polish TST)*
Cho $a$ và $b$ là các số nguyên sao cho $a \cdot 2^n + b$ là một số chính phương với mọi số nguyên dương $n$. Chứng minh rằng $a = 0$.

**Lời giải.** Giả sử rằng $a \ne 0$. Thế thì $a > 0$, vì ngược lại $a < 0$ thì với $n$ lấy các giá trị lớn số $a \cdot 2^n + b$ là âm. Từ giả thiết, tồn tại một dãy số nguyên dương $(x_n)_{n \ge 1}$ sao cho $x_n^2 = a \cdot 2^n + b, \forall n \Leftrightarrow x_n = \sqrt{a \cdot 2^n + b}, \forall n$.

Ta có:

$$\lim_{n \to +\infty} (2x_n - x_{n+2}) = \lim_{n \to +\infty} \left(2\sqrt{a \cdot 2^n + b} - \sqrt{a \cdot 2^{n+2} + b}\right) = \lim_{n \to +\infty} \frac{3b}{2\sqrt{a \cdot 2^n + b} + \sqrt{a \cdot 2^{n+2} + b}} = 0.$$

Suy ra tồn tại số nguyên dương $n_0$ sao cho $2x_n = x_{n+2}, \forall n \ge n_0$. Nhưng $2x_n = x_{n+2}$ tương đương với $b = 0$. Khi đó $a$ và $2a$ đều là các số chính phương, điều này là không thể với $a \ne 0$. Vậy giả sử của ta là sai, do đó $a = 0$.

---

### Thí dụ 3
$A, B, C$ là $3$ số nguyên sao cho với mọi số nguyên $n$, thì $f(n) = An^2 + Bn + C$ là bình phương của một số nguyên. Chứng tỏ rằng tồn tại hai số nguyên $a, b$ sao cho $f(n) = (an + b)^2, \forall n \in \mathbb{Z}$.

**Lời giải.** Nếu $A = 0$, thì $f(n) = Bn + C$ chỉ là bình phương của một số nguyên với mọi $n \in \mathbb{Z}$ khi $B = 0$ và $C = c^2, c \in \mathbb{Z}$. Xét $A \ne 0$. Khi đó ta phải có $A > 0$, vì nếu $n$ đủ lớn thì $f(n)$ cùng dấu với $A$. Với mỗi $n \in \mathbb{Z}$, đặt $An^2 + Bn + C = M_n^2$, với $M_n$ là một số nguyên dương khi $n$ đủ lớn.

Hiển nhiên $\lim_{n \to +\infty} \dfrac{M_n}{n} = \sqrt{A}$. Ta có

$$(M_{n+1} - M_n)(M_{n+1} + M_n) = M_{n+1}^2 - M_n^2 = \left[A(n+1)^2 + B(n+1) + C\right] - \left[An^2 + Bn + C\right] = 2An + A + B.$$

Suy ra

$$M_{n+1} - M_n = \frac{2An + A + B}{M_{n+1} + M_n} = \frac{2A + \dfrac{A + B}{n}}{\dfrac{M_{n+1} + M_n}{n}}.$$

Thành thử ta được $\lim_{n \to +\infty} (M_{n+1} - M_n) = \sqrt{A}$. Nhưng $M_{n+1} - M_n$ chỉ nhận những giá trị nguyên. Suy ra $\sqrt{A} = a$ là một số nguyên dương và với $n$ đủ lớn ta có $M_{n+1} - M_n = a \Rightarrow M_{n+1} = M_n + a \Rightarrow M_{n+1}^2 = M_n^2 + 2aM_n + a^2 \Rightarrow 2aM_n + a^2 = M_{n+1}^2 - M_n^2 = 2a^2 n + a^2 + B \Rightarrow 2aM_n = 2a^2 n + B$.

Như vậy $B$ chia hết cho $2a$, tức $B = 2ab$, suy ra $M_n = an + b$, hay $An^2 + Bn + C = M_n^2 = (an + b)^2$. Tuy rằng ta có hệ thức này với $n$ đủ lớn, nhưng theo tính chất của các đa thức, ta thấy nó đúng với mọi số nguyên $n$.

---

### Thí dụ 4
Cho $u, v, a, b, c \in \mathbb{N}^*$ thỏa mãn $u^2 < v$ và dãy số $(x_n)$ xác định bởi $x_n = au^n + bv^n + c$. Chứng minh rằng dãy $(x_n)$ có vô số số hạng không là số chính phương.

**Lời giải.** Giả sử phản chứng. Tồn tại $n_0 \in \mathbb{N}$ sao cho với mọi $n \ge n_0$, tồn tại $a_n \in \mathbb{N}^*$ thỏa mãn $a_n^2 = au^n + bv^n + c$. Suy ra

$$\frac{a_n^2}{v^n} = a\left(\frac{u}{v}\right)^n + b + \frac{c}{v^n}.$$

Cho $n \to +\infty$ thì $\dfrac{a_n^2}{v^n} \to b$ (vì $u^2 < v \Rightarrow \dfrac{u}{v} < 1$), suy ra $\dfrac{a_n}{v^{n/2}} \to \sqrt{b}$. Ta có:

$$a_n^2 - bv^n = au^n + c \Leftrightarrow \left(a_n - \sqrt{b}\,v^{\frac{n}{2}}\right)\left(a_n + \sqrt{b}\,v^{\frac{n}{2}}\right) = au^n + c \Rightarrow \left(a_n - \sqrt{b}\,v^{\frac{n}{2}}\right) \cdot \frac{a_n + \sqrt{b}\,v^{\frac{n}{2}}}{u^n} = a + \frac{c}{u^n}.$$

Do đó

$$\lim_{n \to +\infty} \frac{a_n + \sqrt{b}\,v^{\frac{n}{2}}}{u^n} = \lim_{n \to +\infty} \frac{v^{\frac{n}{2}}\left(\dfrac{a_n}{v^{\frac{n}{2}}} + \sqrt{b}\right)}{u^n} = \lim_{n \to +\infty} \left(\frac{v}{u^2}\right)^{\frac{n}{2}} 2\sqrt{b} = +\infty \quad \left(\text{vì } \frac{v}{u^2} > 1\right).$$

Mà $a + \dfrac{c}{u^n} \to a$ khi $n \to +\infty$ nên suy ra $\lim_{n \to +\infty} \left(a_n - \sqrt{b}\,v^{\frac{n}{2}}\right) = 0$. Suy ra $\lim_{n \to +\infty} \left(va_n - \sqrt{b}\,v^{\frac{n+2}{2}}\right) = 0$. Lại do $\lim_{n \to +\infty} \left(a_{n+2} - \sqrt{b}\,v^{\frac{n+2}{2}}\right) = 0$, nên $\lim_{n \to +\infty} (a_{n+2} - va_n) = 0$. Mặt khác $a_n, v \in \mathbb{N}^*$ nên suy ra tồn tại số nguyên dương $n_1$ sao cho $a_{n+2} - va_n = 0$ với mọi $n \ge n_1$.

Ta có $a_{n+2}^2 = au^{n+2} + bv^{n+2} + c$. Mà $a_{n+2}^2 = v^2 a_n^2 = au^n v^2 + bv^{n+2} + cv^2$. Suy ra:

$$au^{n+2} + c - au^n v^2 - cv^2 = 0 \Leftrightarrow au^n(u^2 - v^2) = cv^2 - c \Leftrightarrow u^2 - v^2 = \frac{cv^2 - c}{au^n}, \; \forall n \ge n_1.$$

Cho $n \to +\infty$ ta có $u^2 - v^2 \to 0 \Rightarrow u^2 = v^2 \Rightarrow u = v$ (vì $u, v \in \mathbb{N}^*$). Điều vô lý này cho ta kết quả cần chứng minh.

---

### Thí dụ 5 *(IMO SL 2003)*
Giả sử $b$ là một số nguyên lớn hơn $5$. Với mỗi số nguyên dương $n$, xét số $x_n = \underbrace{11\dots1}_{n-1}\underbrace{22\dots2}_{n}5$ được viết dưới dạng cơ số $b$. Chứng minh rằng điều kiện sau đúng khi và chỉ khi $b = 10$: *Tồn tại số nguyên dương $M$ sao cho với mọi số nguyên $n$ lớn hơn $M$, số $x_n$ là số chính phương.*

**Lời giải.** Giả sử rằng $b \ge 6$ có tính chất thỏa mãn bài toán. Ta có

$$x_n = 5 + 2(b + b^2 + \cdots + b^n) + (b^{n+1} + \cdots + b^{2n-1}) = 5 + 2b(1 + b + \cdots + b^{n-1}) + b^{n+1}(1 + b + \cdots + b^{n-2}) = \frac{b^{2n} + b^{n+1} + 3b - 5}{b - 1}.$$

Xét dãy số $y_n = (b - 1)x_n$. Từ định nghĩa của $x_n$ ta có $y_n = b^{2n} + b^{n+1} + 3b - 5$. Khi đó $y_n y_{n+1} = (b - 1)^2 x_n x_{n+1}$ là số chính phương với mọi $n > M$. Đặt $z_n = \sqrt{x_n}$.

Từ $\lim_{n \to +\infty} \dfrac{b^{2n}}{(b - 1)x_n} = 1$, ta suy ra $\lim_{n \to +\infty} \dfrac{b^n}{z_n} = \sqrt{b - 1}$.

Hơn nữa từ $(bz_n + z_{n+1})(bz_n - z_{n+1}) = b^2 x_n - x_{n+1} = b^{n+2} + 3b^2 - 2b - 5$ (chia cho $b-1$) ta có $\lim_{n \to +\infty} (bz_n - z_{n+1}) = \dfrac{b\sqrt{b - 1}}{2}$. Từ $z_n$ là số nguyên với mọi $n \ge M$, ta có $bz_n - z_{n+1} = \dfrac{b\sqrt{b - 1}}{2}$ với $n$ đủ lớn. Do đó $b - 1$ là số chính phương và hơn nữa $b$ chia hết $2z_{n+1}$ với mọi $n$ đủ lớn. Điều này dẫn đến $b \mid 10$. Do đó chỉ có thể $b = 10$.

---

### Thí dụ 6 *(Putnam)*
Ta nói số nguyên $t$ là số tam giác nếu $t = \dfrac{n(n + 1)}{2}$ với số nguyên dương $n$. Tìm tất cả cặp số nguyên $(a, b)$ có tính chất: *Với mọi số nguyên $t$, $t$ là số tam giác khi và chỉ khi $at + b$ là số tam giác.*

**Lời giải.** Đầu tiên ta có nhận xét: Số nguyên $t$ là số tam giác khi và chỉ khi $8t + 1$ là số chính phương lẻ, $8t + 1 \ge 9$. Giả sử cặp số nguyên $(a, b)$ thỏa mãn $t$ là số tam giác khi và chỉ khi $at + b$ là số tam giác $(1)$. Ta sẽ chứng minh $a = 1, b = 0$, nghĩa là cặp số nguyên duy nhất thỏa mãn $(1)$ là cặp số $(1, 0)$.

Ta có $8(at + b) + 1 = a(8t + 1) + c$, trong đó kí hiệu $c = 8b + 1 - a$. Do đó tính chất $(1)$ tương đương với tính chất: Với mọi $u \in \mathbb{Z}$, $u \equiv 1 \pmod 8$, $u$ là số chính phương lẻ, $u \ge 9$ khi và chỉ khi $au + c$ là số chính phương lẻ, $au + c \ge 9$ $(2)$.

Ta thấy ngay $a > 0$, vì nếu $a < 0$ thì tồn tại số chính phương lẻ $u \ge 9$ mà $au + c < 0$, và nếu $a = 0$, lấy $u = 9$ suy ra $c$ là số chính phương lẻ, $c \ge 9$, khi đó $au + c = c$ là chính phương lẻ với mọi $u$ dẫn đến tính chất $(2)$ sai.

Xét $v \in \mathbb{N}^*$, $v$ lẻ, $v \ge 3$. Giả sử $t_v, t_{v+2} \in \mathbb{N}^*$, đều là số nguyên lẻ, đều lớn hơn $2$ và thỏa mãn:

$$\begin{cases} av^2 + c = t_v^2 \\ a(v + 2)^2 + c = t_{v+2}^2 \end{cases} \quad (3)$$

Từ $a > 0$, ta có $\lim_{v \to +\infty} t_v = \lim_{v \to +\infty} t_{v+2} = +\infty$. Do đó $\lim_{v \to +\infty} (t_v + \sqrt{a}\,v) = +\infty$. Nhưng $c = (t_v + \sqrt{a}\,v)(t_v - \sqrt{a}\,v)$. Suy ra $\lim_{v \to +\infty} (t_v - \sqrt{a}\,v) = 0$ $(4)$.

Bởi vậy $\lim_{v \to +\infty} (t_{v+2} - t_v) = \lim_{v \to +\infty} \left[(t_{v+2} - \sqrt{a}(v + 2)) - (t_v - \sqrt{a}\,v) + 2\sqrt{a}\right] = 2\sqrt{a}$ $(5)$.

Chú ý $t_{v+2} - t_v$ ($v = 3, 5, 7, \dots$) là dãy các số nguyên nên từ $(5)$ suy ra trừ một số hữu hạn số $v$ thì $t_{v+2} - t_v = 2\sqrt{a}$. Hệ quả là $\sqrt{a} \in \mathbb{N}^*$. Kết hợp với $(4)$ và nhận xét rằng nếu $t_v - \sqrt{a}\,v \ne 0$ thì $|t_v - \sqrt{a}\,v| \ge 1$, ta nhận được $c = 0$. Tức là $b = \dfrac{a - 1}{8}$, mà theo giả thiết thì $b$ nguyên nên $a$ là số chính phương lẻ. Nhưng nếu $a \ge 3^2$ thì $(2)$ sai khi $u = 1$. Vậy $a = 1, b = 0$.

---

### Thí dụ 7 *(Gabriel Dospinescu)*
Cho $a_1, a_2, \dots, a_k \in \mathbb{R}^+$ thỏa mãn có ít nhất một số trong chúng không nguyên. Chứng minh rằng tồn tại vô hạn số nguyên dương $n$ mà $\gcd(n, \lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor + \cdots + \lfloor a_k n \rfloor) = 1$.

**Lời giải.** Giả sử phản chứng: Không tồn tại vô hạn số nguyên dương $n$ thỏa mãn đề bài. Suy ra tồn tại số nguyên dương $n_0$ mà với mọi $n \ge n_0$ thì $\gcd(n, \lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor + \cdots + \lfloor a_k n \rfloor) > 1$.

Cho $n = p_i$ là số nguyên tố tùy ý ($p_i \ge n_0$), ta có $(\lfloor a_1 p_i \rfloor + \lfloor a_2 p_i \rfloor + \cdots + \lfloor a_k p_i \rfloor) \vdots p_i$, suy ra tồn tại số nguyên $x_i$ để $\lfloor a_1 p_i \rfloor + \lfloor a_2 p_i \rfloor + \cdots + \lfloor a_k p_i \rfloor = x_i p_i$.

Hay $p_i(a_1 + a_2 + \cdots + a_k) = x_i p_i + \{a_1 p_i\} + \cdots + \{a_k p_i\}$

$$\Rightarrow a_1 + a_2 + \cdots + a_k - x_i = \frac{\{a_1 p_i\} + \{a_2 p_i\} + \cdots + \{a_k p_i\}}{p_i}.$$

Vì $0 \le \{a_j p_i\} < 1, \forall j = \overline{1, k}$, suy ra $0 \le a_1 + a_2 + \cdots + a_k - x_i < \dfrac{k}{p_i}$.

Cho $i \to +\infty$, ta có $\lim_{i \to +\infty} x_i = a_1 + a_2 + \cdots + a_k$. Mà $x_i \in \mathbb{N}^*, \forall i$ nên suy ra $a_1 + a_2 + \cdots + a_k \in \mathbb{N}^*$ và tồn tại $n_1 \in \mathbb{N}^*$ sao cho $a_1 + a_2 + \cdots + a_k = x_i, \forall i \ge n_1$.

Do đó $\{a_1 p_i\} + \{a_2 p_i\} + \cdots + \{a_k p_i\} = 0, \forall i \ge n_1 \Rightarrow \{a_1 p_i\} = \{a_2 p_i\} = \cdots = \{a_k p_i\} = 0$.

Suy ra $a_j$ có dạng $\dfrac{b_j}{p_i}$ với mọi $i$ đủ lớn, $b_j \in \mathbb{N}^*$. Mà $p_i$ là các số nguyên tố phân biệt nên $a_1, a_2, \dots, a_k \in \mathbb{N}^*$. Điều này mâu thuẫn với giả thiết.

---

### Thí dụ 8 *(Romanian TST 2004)*
Tìm tất cả các đơn ánh $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn

$$f(f(n)) \le \frac{f(n) + n}{2}, \quad \forall n \in \mathbb{N}^*.$$

**Lời giải.** Cố định $a \in \mathbb{N}^*$. Đặt $u_k = \underbrace{f(f(\dots f(a)))}_{k}$ (với $u_0 = a$). Từ giả thiết, cho $n = u_k$, ta có $u_{k+2} \le \dfrac{u_{k+1} + u_k}{2}$.

Đặt $A_k = \max\{u_{k+1}; u_k\}$, $B_k = \min\{u_{k+1}; u_k\}$ thì $u_{k+2} \le \dfrac{u_{k+1} + u_k}{2} \le A_k$, suy ra $\max\{u_{k+1}; u_{k+2}\} \le A_k \Rightarrow A_{k+1} \le A_k$. Mà $A_k \ge 0$ nên tồn tại $\lim_{k \to +\infty} A_k = A$.

Nếu tồn tại vô số $i$ sao cho $u_{i+1} = B_{i+1}$ thì $u_{i+2} \le \dfrac{B_{i+1} + u_i}{2} \le \dfrac{B_{i+1} + A_i}{2}$ hay $A_{i+1} \le \dfrac{B_{i+1} + A_i}{2}$. Do $\lim_{k \to +\infty} A_k = A$ nên với mọi $\varepsilon > 0$, tồn tại $N \in \mathbb{N}$ sao cho $|A_k - A| < \varepsilon, \forall k > N$. Cho $i > N$, ta có

$$A - \varepsilon < A_{i+1} \le \frac{B_{i+1} + A_i}{2} < \frac{B_{i+1} + A + \varepsilon}{2} \Rightarrow 2A - 2\varepsilon < B_{i+1} + A + \varepsilon \Rightarrow A - 3\varepsilon < B_{i+1} \le A_{i+1} < A + \varepsilon < A + 3\varepsilon \Rightarrow |B_{i+1} - A| < 3\varepsilon, \; \forall i > N.$$

Do đó $\lim_{i \to +\infty} B_{i+1} = A$. Mà $(A_k), (B_k)$ là các dãy số nguyên nên tồn tại $T \in \mathbb{N}$ sao cho $A_k = B_k, \forall k > T$. Hay $u_{k+1} = u_k \Rightarrow f(u_k) = f(u_{k-1}) \Rightarrow u_k = u_{k-1} = \cdots = u_1 \Rightarrow f(a) = a$. Thử lại thỏa mãn.

Nếu tồn tại hữu hạn $i$ sao cho $u_{i+1} = B_{i+1}$ thì suy ra tồn tại vô số $i$ sao cho $u_{i+2} = B_{i+1}$. Tức là tồn tại $T \in \mathbb{N}$ sao cho $u_{i+2} = B_{i+1}, \forall i > T \Rightarrow u_{i+2} < u_{i+1}, \forall i > T$, điều này vô lý vì $(u_n)$ là dãy số nguyên dương.

Tóm lại: $f(a) = a, \forall a \in \mathbb{N}^*$.

---

### BÀI TẬP LUYỆN TẬP

- **Bài 1.** Cho số tự nhiên $c \ge 3$. Xét dãy số $(a_n)$ xác định bởi:
  $$\begin{cases} a_1 = c \\ a_n = a_{n-1} - \left[\dfrac{a_{n-1}}{2}\right] + 1, \; \forall n \ge 2 \end{cases}$$
  Chứng minh rằng tồn tại số tự nhiên $n_0$ sao cho với mọi $n \ge n_0$ thì $a_n = 3$.
- **Bài 2.** Cho $x_1, x_2, \dots, x_m \in \mathbb{Q}$ thỏa mãn $1 < x_1 < x_2 < \cdots < x_m$. Chứng minh rằng nếu tồn tại dãy số nguyên $(a_n)$ và các hằng số $c_1, c_2, \dots, c_m$ khác $0$ sao cho $\lim_{n \to +\infty} (c_1 x_1^n + c_2 x_2^n + \cdots + c_m x_m^n - a_n) = 0$ thì $x_1, x_2, \dots, x_m$ là các số nguyên.
- **Bài 3.** Cho $(p_n)$ và $(q_n)$ là các dãy số nguyên dương sao cho dãy $\left(\dfrac{p_n}{q_n}\right)$ hội tụ. Chứng minh rằng nếu dãy $(p_n)$ hoặc $(q_n)$ bị chặn thì giới hạn $\lim_{n \to +\infty} \dfrac{p_n}{q_n}$ là một số hữu tỷ.
- **Bài 4 *(IMO SL 2012)*.** Cho $f$ và $g$ là hai đa thức khác $0$ với các hệ số nguyên và $\deg f > \deg g$. Giả sử rằng với vô hạn số nguyên tố $p$ thì đa thức $pf + g$ có một nghiệm hữu tỷ. Chứng minh rằng $f$ có một nghiệm hữu tỷ.
- **Bài 5 *(Moldova TST 2005)*.** Cho $f, g : \mathbb{Z}^+ \to \mathbb{Z}^+$ là các hàm số thỏa mãn đồng thời các điều kiện sau:
  - (a) $g$ là hàm toàn ánh;
  - (b) $2f^2(n) = n^2 + g^2(n), \forall n \in \mathbb{Z}^+$;
  - (c) $|f(n) - n| \le 2016\sqrt{n}, \forall n \in \mathbb{Z}^+$.
  Chứng minh rằng phương trình $f(x) = x$ có vô số nghiệm.
