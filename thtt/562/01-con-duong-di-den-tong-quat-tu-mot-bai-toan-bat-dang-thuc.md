---
layout: thtt_article
title: "Con đường đi đến tổng quát từ một bài toán bất đẳng thức"
slug: "01-con-duong-di-den-tong-quat-tu-mot-bai-toan-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Minh Thắng (GV THCS Nguyễn Du, TP. Hà Tĩnh, Hà Tĩnh)"
issue: 562
month: 4
year: 2024
magazine_pages: "1–6, 12"
lang: vi
permalink: /thtt/562/01-con-duong-di-den-tong-quat-tu-mot-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong toán học nói chung và chủ đề bất đẳng thức nói riêng: *"Tìm cách khai thác bài toán và đưa ra dạng tổng quát của bài toán đó là con đường đúng đắn nhất trong học toán"*. Bài viết này tôi xin đưa ra một số bài toán làm ví dụ minh họa.

### I. Bài toán thứ nhất

**Bài toán 1.1 (Bài toán gốc).** *Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 6$. Tìm GTLN của biểu thức $M_1 = a^2b + b^2c + c^2a$.*

**Lời giải.** Không mất tính tổng quát, ta giả sử $a = \max\{a; b; c\}$. Ta có:
$$\begin{aligned}
M_1 = a^2b + b^2c + c^2a &= a^2b + b \cdot bc + \frac{c \cdot ca}{2} + \frac{c^2a}{2} \\
&\le a^2b + a \cdot bc + \frac{a \cdot ca}{2} + \frac{c^2a}{2} \\
&= ab(a + c) + \frac{ac}{2}(a + c) = a(a + c)\left(b + \frac{c}{2}\right)
\end{aligned}$$
$$\Rightarrow 2M_1 \le a(a + c)(2b + c).$$

Theo BĐT Cauchy ta có:
$$2M_1 \le a(a + c)(2b + c) \le \left(\frac{a + a + c + 2b + c}{3}\right)^3 = \left(\frac{2(a + b + c)}{3}\right)^3 = \left(\frac{2 \cdot 6}{3}\right)^3 = 64$$
$$\Rightarrow M_1 \le 32.$$
$M_1 = 32$ khi
$$\begin{cases}
b^2c = abc \\
c^2a = a^2c \\
a = a + c = 2b + c \\
a + b + c = 6
\end{cases} \Rightarrow a = 4,\; b = 2,\; c = 0.$$
Vậy $\max M_1 = 32$ khi $a = 4,\; b = 2,\; c = 0$ và các hoán vị của nó.

**Nhận xét 1.** Giải xong bài toán 1.1, một cách tự nhiên chúng ta sẽ đặt câu hỏi: *"Với các số thực $a, b, c$ không âm có tổng bằng $6$ thì biểu thức $M_1 = a^2b + b^2c + c^2a$ có GTLN bằng $32$. Như vậy cũng với các số thực $a, b, c$ không âm có tổng bằng $6$ hoặc có tổng bằng $k$ thì các biểu thức $M_2 = a^3b + b^3c + c^3a$ hoặc $M_3 = a^4b + b^4c + c^4a$, ... sẽ có GTLN bằng bao nhiêu?"*

Với câu hỏi trên, trước tiên chúng ta sẽ giải bài toán sau.

**Bài toán 1.2.** *Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 8$. Tìm GTLN của biểu thức*
$$M_2 = a^3b + b^3c + c^3a.$$

**Lời giải.** Không mất tính tổng quát của bài toán ta giả sử $a = \max\{a; b; c\}$. Ta có:
$$\begin{aligned}
M_2 = a^3b + b^3c + c^3a &= a^3b + b^2 \cdot bc + \frac{c^2 \cdot ca}{2} + \frac{c \cdot c^2a}{2} \\
&\le a^3b + a^2 \cdot bc + \frac{a^2 \cdot ca}{2} + \frac{a \cdot c^2a}{2} \\
&= a^2b(a + c) + \frac{a^2c}{2}(a + c) = a^2(a + c)\left(b + \frac{c}{2}\right)
\end{aligned}$$
$$\Rightarrow 3M_2 \le a^2(a + c)\left(3b + \frac{3c}{2}\right) \le a \cdot a \cdot (a + c)(3b + 2c) \quad (2) \quad \left(\text{do } \frac{3c}{2} \le 2c\right).$$

Áp dụng BĐT Cauchy ta có:
$$3M_2 \le a \cdot a \cdot (a + c)(3b + 2c) \le \left(\frac{a + a + a + c + 3b + 2c}{4}\right)^4 = \left(\frac{3(a + b + c)}{4}\right)^4 = \left(\frac{3 \cdot 8}{4}\right)^4$$
$$\Rightarrow 3M_2 \le 6^4 \Rightarrow M_2 \le 432.$$
$M_2 = 432$ khi
$$\begin{cases}
b^3c = a^2bc \\
c^3a = a^3c \\
c^3a = a^2c^2 \\
a = a + c = 3b + 2c \\
a + b + c = 8
\end{cases} \Rightarrow a = 6,\; b = 2,\; c = 0.$$
Vậy $\max M_2 = 432$ khi $a = 6,\; b = 2,\; c = 0$ và các hoán vị của nó.

**Nhận xét 2.** Ta thấy cách giải hai bài trên đều sử dụng một BĐT, và đều có điểm rơi giống nhau. Điều này cho phép chúng ta nghĩ đến bài toán tổng quát sau.

**Bài toán 1.3 (Bài toán tổng quát 1).** *Cho $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = k$. Tìm GTLN của biểu thức*
$$M = a^nb + b^nc + c^na \quad \text{với } n \in \mathbb{N},\; n \ge 2.$$

**Lời giải.** Không mất tính tổng quát ta giả sử $a = \max\{a; b; c\}$. Ta có:
$$\begin{aligned}
M = a^nb + b^nc + c^na &= a^nb + b^{n-1}bc + \frac{c^{n-1} \cdot ca}{2} + \frac{c^{n-2} \cdot c^2a}{2} \\
&\le a^nb + a^{n-1}bc + \frac{a^{n-1} \cdot ca}{2} + \frac{a^{n-2} \cdot c^2a}{2} \\
&\le a^{n-1}b(a + c) + \frac{a^{n-1} \cdot c}{2}(a + c) \\
&= a^{n-1}(a + c)\left(b + \frac{c}{2}\right)
\end{aligned}$$
$$\Rightarrow nM \le a^{n-1}(a + c)\left(nb + \frac{nc}{2}\right) \le a^{n-1}\left(a + \frac{nc}{2}\right)\left(nb + \frac{nc}{2}\right) \quad \left(\text{do } c \le \frac{nc}{2} \text{ với } n \ge 2\right)$$
$$\Rightarrow nM \le \underbrace{a \cdot a \cdots a}_{n-1\text{ thừa số }a} \cdot \left(a + \frac{nc}{2}\right)\left(nb + \frac{nc}{2}\right).$$

Theo BĐT Cauchy ta có:
$$\begin{aligned}
nM &\le \underbrace{a \cdot a \cdots a}_{n-1\text{ thừa số }a} \cdot \left(a + \frac{nc}{2}\right)\left(nb + \frac{nc}{2}\right) \\
&\le \left(\frac{\overbrace{a + a + \cdots + a}^{n-1\text{ số hạng }a} + \left(a + \frac{nc}{2}\right) + \left(nb + \frac{nc}{2}\right)}{n + 1}\right)^{n+1} \\
&= \left(\frac{n(a + b + c)}{n + 1}\right)^{n+1} = \left(\frac{nk}{n + 1}\right)^{n+1}
\end{aligned}$$
$$\Rightarrow M \le \frac{1}{n}\left(\frac{nk}{n + 1}\right)^{n+1}.$$
$M = \dfrac{1}{n}\left(\dfrac{nk}{n + 1}\right)^{n+1}$ khi $a = a + c = nb + (n - 1)c \Rightarrow c = 0;\; b = \dfrac{k}{n + 1};\; a = \dfrac{nk}{n + 1}$.

Vậy $\max M = \dfrac{1}{n}\left(\dfrac{nk}{n + 1}\right)^{n+1}$.

#### Bài tập áp dụng

- **Bài 1.** Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 9$. Tìm GTLN của biểu thức $M = a^2b + b^2c + c^2a$.
- **Bài 2.** Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 8$. Tìm GTLN của biểu thức $M = a^3b + b^3c + c^3a$.
- **Bài 3.** Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 10$. Tìm GTLN của biểu thức $M = a^4b + b^4c + c^4a$.
- **Bài 4.** Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 6$. Tìm GTLN của biểu thức $M = a^5b + b^5c + c^5a$.

---

### II. Bài toán thứ hai

**Bài toán 2.1 (Bài toán gốc).** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của biểu thức:*
$$N_1 = a^2 + b^2 + c^2.$$

**Lời giải.**

**Cách 1.** Với $\forall a, b, c \in [0; 2]$ ta luôn có:
$$\begin{cases} (2 - a)(2 - b)(2 - c) \ge 0 \\ abc \ge 0 \end{cases}$$
$$\Rightarrow (2 - a)(2 - b)(2 - c) + abc \ge 0$$
$$\Rightarrow 8 - 4(a + b + c) + 2(ab + bc + ca) \ge 0$$
$$\Rightarrow 8 - 4 \cdot 3 + 2(ab + bc + ca) \ge 0$$
$$\Rightarrow 2(ab + bc + ca) - 4 \ge 0$$
$$\Rightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) - 4 \ge a^2 + b^2 + c^2$$
$$\Rightarrow (a + b + c)^2 - 4 \ge a^2 + b^2 + c^2 = N_1$$
$$\Rightarrow 3^2 - 4 \ge N_1 \Rightarrow N_1 \le 5.$$
$N_1 = 5$ khi
$$\begin{cases}
(2 - a)(2 - b)(2 - c) = 0 \\
abc = 0 \\
a + b + c = 3
\end{cases} \Rightarrow a = 2,\; b = 1,\; c = 0.$$
Vậy $\max N_1 = 5$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

**Cách 2.** Với $\forall a, b, c \in [0; 2]$ ta giả sử $a = \max\{a, b, c\} \Rightarrow 1 \le a \le 2 \Rightarrow (a - 1)(a - 2) \le 0 \Rightarrow a^2 - 3a + 2 \le 0 \quad (1)$.

Ta có:
$$\begin{aligned}
N_1 = a^2 + b^2 + c^2 &= a^2 + (b^2 + c^2 + 2bc) - 2bc \\
&= a^2 + (b + c)^2 - 2bc = a^2 + (3 - a)^2 - 2bc \\
&= 2a^2 - 6a + 9 - 2bc \le 2a^2 - 6a + 9 \quad (\text{do } -2bc \le 0 \text{ với } \forall b, c \in [0; 2]) \\
&= 2(a^2 - 3a + 2) + 5 \quad (2).
\end{aligned}$$
Từ $(1)$ và $(2)$ suy ra $N_1 \le 5$. $N_1 = 5$ khi $a = 2,\; b = 1,\; c = 0$. Vậy $\max N_1 = 5$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

**Nhận xét 1.** Sau khi giải bài toán 2.1 chúng ta cũng đặt câu hỏi: *"Với các số thực $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$ thì các biểu thức $N_2 = a^3 + b^3 + c^3$, $N_3 = a^4 + b^4 + c^4$, ... sẽ có GTLN bằng bao nhiêu?"*

Với câu hỏi trên chúng ta giải bài toán 2.2 sau.

**Bài toán 2.2.** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của biểu thức:*
$$N_2 = a^3 + b^3 + c^3.$$

**Lời giải.**

**Cách 1.** Không mất tính tổng quát ta giả sử $a \ge b \ge c \Rightarrow 1 \le a \le 2$. Ta có:
$$(a - 2)(a - 1) \le 0 \Rightarrow a^2 - 3a + 2 \le 0 \quad (1).$$
Do đó:
$$N_2 = a^3 + b^3 + c^3 \le a^3 + b^3 + c^3 + 3bc(b + c) \quad (\text{do } 3bc(b + c) \ge 0)$$
$$\Rightarrow N_2 \le a^3 + (b + c)^3 = a^3 + (3 - a)^3 = 27 - 27a + 9a^2 = 9(a^2 - 3a + 2) + 9 \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $N_2 \le 9$; $N_2 = 9$ khi $a = 2,\; b = 1,\; c = 0$. Vậy $\max N_2 = 9$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

**Cách 2.** Không mất tính tổng quát ta giả sử $a \ge b \ge c \Rightarrow 1 \le a \le 2,\; 0 \le c \le 1$.
Ta có: $(a - 2)(a - 1) \le 0 \Rightarrow a^2 \le 3a - 2$
$$\Rightarrow a^3 \le 3a^2 - 2a \le 3(3a - 2) - 2a \quad (\text{do } a^2 \le 3a - 2)$$
$$\Rightarrow a^3 \le 7a - 6 \quad (*).$$
- Nếu $b \le 1$ thì $b^3 \le b;\; c^3 \le c$. Suy ra:
$$N_2 = a^3 + b^3 + c^3 \le 7a - 6 + b + c = (a + b + c) + 6a - 6 = 3 + 6a - 6 = 6a - 3 \le 6 \cdot 2 - 3 = 9 \quad (1).$$
- Nếu $b > 1$ thì ta có:
$$(b - 2)(b - 1) \le 0 \Rightarrow b^2 \le 3b - 2 \Rightarrow b^3 \le 3b^2 - 2b \le 3(3b - 2) - 2b \Rightarrow b^3 \le 7b - 6 \quad (**).$$
Từ $(*)$ và $(**)$ suy ra:
$$N_2 = a^3 + b^3 + c^3 \le 7a - 6 + 7b - 6 + c = 7(a + b + c) - 12 - 6c = 7 \cdot 3 - 12 - 6c = 9 - 6c \le 9 \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $N_2 \le 9$; $N_2 = 9$ khi
$$\begin{cases}
(a - 2)(a - 1) = 0 \\
(b - 2)(b - 1) = 0 \\
c = 0 \\
a + b + c = 3
\end{cases} \Leftrightarrow \begin{cases} a = 2 \\ b = 1 \\ c = 0. \end{cases}$$
Vậy $\max N_2 = 9$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

**Bài toán 2.3.** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của biểu thức:*
$$N_3 = a^4 + b^4 + c^4.$$

**Lời giải.** Không mất tính tổng quát ta giả sử $2 \ge a \ge b \ge c \ge 0 \Rightarrow 1 \le a \le 2;\; 0 \le c \le 1$.
Ta có: $(a - 1)(a - 2) \le 0$
$$\Rightarrow a^2 - 3a + 2 \le 0 \Rightarrow a^2 \le 3a - 2$$
$$\Rightarrow a^3 \le 3a^2 - 2a \le 3(3a - 2) - 2a = 7a - 6$$
$$\Rightarrow a^4 \le 7a^2 - 6a \le 7(3a - 2) - 6a = 15a - 14.$$

- **TH1:** $0 \le b \le 1;\; 0 \le c \le 1$. Ta có:
$$N_3 = a^4 + b^4 + c^4 \le 15a - 14 + b + c = 14a + (a + b + c) - 14 \le 14 \cdot 2 + 3 - 14 = 17 \quad (1).$$
- **TH2:** $2 \ge a \ge b \ge 1$. Lập luận tương tự với kết quả $a^4 \le 15a - 14$, ta cũng chứng minh được $b^4 \le 15b - 14$. Từ đây suy ra:
$$N_3 = a^4 + b^4 + c^4 \le 15a - 14 + 15b - 14 + c = 15(a + b + c) - 28 - 14c = 15 \cdot 3 - 28 - 14c = 17 - 14c \le 17 \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $N_3 \le 17$; $N_3 = 17$ khi $a = 2,\; b = 1,\; c = 0$. Vậy $\max N_3 = 17$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

**Nhận xét 2.** Sau khi giải xong ba bài toán trên chúng ta phát hiện thấy khi $n = 2$ thì biểu thức $N_1$ có GTLN là $\max N_1 = 2^2 + 1^2 + 0^2 = 5$, khi $n = 3$ thì biểu thức $N_2$ có GTLN là $\max N_2 = 2^3 + 1^3 + 0^3 = 9$ và khi $n = 4$ thì biểu thức $N_3$ có GTLN là $\max N_3 = 2^4 + 1^4 + 0^4 = 17$, ... Từ quy luật trên chúng ta dự đoán được bài toán tổng quát của ba bài toán trên như sau.

**Bài toán 2.4 (Bài toán tổng quát 2).** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của biểu thức:*
$$N = a^n + b^n + c^n \quad \text{với } n \in \mathbb{N}^*,\; n \ge 2.$$

**Lời giải.** Không mất tính tổng quát của bài toán ta giả sử $a = \max\{a, b, c\}$ và $c = \min\{a, b, c\}$. Ta có:
$$\begin{cases} 1 \le a \le 2 \\ 0 \le c \le 1 \end{cases} \Rightarrow (a - 1)(a - 2) \le 0 \Rightarrow a^2 - 3a + 2 \le 0$$
$$\Rightarrow a^2 \le 3a - 2 = (2^2 - 1)a - (2^2 - 2) \quad (1)$$
$$\Rightarrow a^3 \le 3a^2 - 2a \le 3(3a - 2) - 2a \quad (\text{do } a^2 \le 3a - 2)$$
$$\Rightarrow a^3 \le 7a - 6 = (2^3 - 1)a - (2^3 - 2) \quad (2)$$
$$\Rightarrow a^4 \le 7a^2 - 6a \le 7(3a - 2) - 6a \quad (\text{do } a^2 \le 3a - 2)$$
$$\Rightarrow a^4 \le 15a - 14 = (2^4 - 1)a - (2^4 - 2) \quad (3).$$

Từ $(1)$, $(2)$ và $(3)$ ta dự đoán BĐT tổng quát là:
$$a^n \le (2^n - 1)a - (2^n - 2).$$

Thật vậy, với mọi $a \in [1; 2]$ và $n \in \mathbb{N};\; n \ge 2$, ta có:
$$\begin{aligned}
a^n \le (2^n - 1)a - (2^n - 2) &\Leftrightarrow 2^n a - a^n - 2^n - a + 2 \ge 0 \\
&\Leftrightarrow 2 \cdot 2^{n-1} a - a^n - 2^n - a + 2 \ge 0 \\
&\Leftrightarrow (2^{n-1} a - a^n) + (2^{n-1} a - 2^n) + (2 - a) \ge 0 \\
&\Leftrightarrow a(2^{n-1} - a^{n-1}) - 2^{n-1}(2 - a) + (2 - a) \ge 0 \\
&\Leftrightarrow a(2 - a)(2^{n-2} + 2^{n-3}a + \cdots + 2a^{n-3} + a^{n-2}) - 2^{n-1}(2 - a) + (2 - a) \ge 0
\end{aligned}$$
(do $a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + a^{n-3}b^2 + \cdots + ab^{n-2} + b^{n-1})$ với $n \in \mathbb{N}^*$)
$$\Leftrightarrow (2 - a)\left[a(2^{n-2} + 2^{n-3}a + \cdots + 2a^{n-3} + a^{n-2}) - (2^{n-1} - 1)\right] \ge 0 \quad (4).$$

Xét biểu thức $S$ trong dấu ngoặc vuông của $(4)$ ta có:
$$\begin{aligned}
S &= a(2^{n-2} + 2^{n-3}a + \cdots + 2a^{n-3} + a^{n-2}) - (2^{n-1} - 1) \\
&= a(2^{n-2} + 2^{n-3}a + \cdots + 2a^{n-3} + a^{n-2}) - (2 - 1)(2^{n-2} + 2^{n-3} + \cdots + 2 + 1) \\
&= 2^{n-2}(a - 1) + 2^{n-3}(a^2 - 1) + 2^{n-4}(a^3 - 1) + \cdots + 2(a^{n-2} - 1) + (a^{n-1} - 1).
\end{aligned}$$
Dễ thấy biểu thức $S \ge 0$ với $\forall a \in [1; 2]$ và $n \ge 2$, và kết hợp với $(2 - a) \ge 0$ với $\forall a \in [1; 2]$, suy ra BĐT $(4)$ được chứng minh.

Bây giờ ta xét hai trường hợp:

- **TH1:** $0 \le b \le 1$. Ta có:
$$\begin{aligned}
N = a^n + b^n + c^n &\le (2^n - 1)a - (2^n - 2) + b^n + c^n \\
&\le a \cdot 2^n - a - 2^n + 2 + b + c \quad (\text{do } 0 \le c, b \le 1) \\
&= a \cdot 2^n - 2a - 2^n + 2 + a + b + c \\
&= a(2^n - 2) - 2^n + 2 + 3 \\
&\le 2(2^n - 2) - 2^n + 5 = 2 \cdot 2^n - 4 - 2^n + 5 = 2^n + 1 \quad (5).
\end{aligned}$$
- **TH2:** $1 \le b \le 2$. Chứng minh tương tự như với biến $a$ ta được $b^n \le (2^n - 1)b - (2^n - 2)$. Suy ra:
$$\begin{aligned}
N = a^n + b^n + c^n &\le (2^n - 1)a - (2^n - 2) + (2^n - 1)b - (2^n - 2) + c^n \\
&= (a \cdot 2^n - a - 2^n + 2) + (b \cdot 2^n - b - 2^n + 2) + c^n \\
&\le (a \cdot 2^n - a - 2^n + 2) + (b \cdot 2^n - b - 2^n + 2) + c \cdot 2^n - c \quad (\text{do } 0 \le c \le 1) \\
&\le (2^n - 1)(a + b + c) - 2 \cdot 2^n + 4 \\
&= (2^n - 1) \cdot 3 - 2 \cdot 2^n + 4 = 2^n + 1 \quad (6).
\end{aligned}$$

Từ $(5)$ và $(6)$ suy ra $N \le 2^n + 1$. $N = 2^n + 1$ khi $a = 2,\; b = 1,\; c = 0$.
Vậy $\max N = 2^n + 1$ khi $a = 2,\; b = 1,\; c = 0$ và các hoán vị của nó.

#### Bài tập áp dụng

Cho các số thực $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của biểu thức:
- a) $N_4 = a^5 + b^5 + c^5$.
- b) $N_5 = a^6 + b^6 + c^6$.
- c) $N_6 = a^7 + b^7 + c^7$.
- d) $N_7 = a^{2023} + b^{2023} + c^{2023}$.

**Nhận xét 3.** Tiếp tục khai thác bài toán theo một khía cạnh khác, cụ thể là khai thác bài toán theo cách giải thứ nhất, ta xem $a, b, c \in [0; 2]$ là $a, b, c \in [m; n]$ và tổng $a + b + c = 3$ là $a + b + c = k$ thì ta được bài toán tổng quát như sau.

**Bài toán 2.5 (Bài toán tổng quát 3).** *Cho $a, b, c \in [m; n]$ thỏa mãn $a + b + c = k$. Tìm GTLN của biểu thức $P = a^2 + b^2 + c^2$.*

**Lời giải.** Từ $a, b, c \in [m; n] \Rightarrow \begin{cases} (a - m)(b - m)(c - m) \ge 0 \\ (n - a)(n - b)(n - c) \ge 0 \end{cases}$
$$\Rightarrow (a - m)(b - m)(c - m) + (n - a)(n - b)(n - c) \ge 0$$
$$\Rightarrow abc - m(ab + bc + ca) + m^2(a + b + c) - m^3 + n^3 - n^2(a + b + c) + n(ab + bc + ca) - abc \ge 0$$
$$\Rightarrow (n - m)(ab + bc + ca) - (n^2 - m^2)(a + b + c) + (n^3 - m^3) \ge 0$$
$$\Rightarrow (n - m)(ab + bc + ca) - (n - m)(n + m)k + (n - m)(n^2 + mn + m^2) \ge 0$$
$$\Rightarrow ab + bc + ca - (n + m)k + n^2 + mn + m^2 \ge 0 \quad (\text{chia 2 vế cho } n - m > 0)$$
$$\Rightarrow 2(ab + bc + ca) - 2(nk + mk) + 2n^2 + 2mn + 2m^2 \ge 0$$
$$\Rightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) - 2(nk + mk) + 2n^2 + 2mn + 2m^2 \ge a^2 + b^2 + c^2$$
$$\Rightarrow k^2 - 2(nk + mk) + 2n^2 + 2mn + 2m^2 \ge a^2 + b^2 + c^2 = P$$
$$\Rightarrow P \le (n^2 + m^2 + k^2 + 2nm - 2nk - 2mk) + m^2 + n^2 = (n + m - k)^2 + m^2 + n^2.$$

$P = (n + m - k)^2 + m^2 + n^2$ khi
$$\begin{cases}
(a - m)(b - m)(c - m) = 0 \\
(n - a)(n - b)(n - c) = 0 \\
a + b + c = k
\end{cases} \Rightarrow \begin{cases} a = m \\ b = n \\ c = k - m - n. \end{cases}$$
Vậy $\max P = (n + m - k)^2 + m^2 + n^2$ khi $a = m,\; b = n,\; c = k - m - n$ và các hoán vị của nó.

*Chú ý:* Vì $m \le c = k - a - b \le k - m - m \Leftrightarrow m \le \dfrac{k}{3}$.

#### Bài tập áp dụng

- a) Cho các số thực $a, b, c \in [-1; 5]$ thỏa mãn $a + b + c = 7$. Tìm GTLN của biểu thức $P_1 = a^2 + b^2 + c^2$.
- b) Cho các số thực $a, b, c \in [2; 5]$ thỏa mãn $a + b + c = 10$. Tìm GTLN của biểu thức $P_2 = a^2 + b^2 + c^2$.
- c) Cho các số thực $a, b, c \in [-3; 2]$ thỏa mãn $a + b + c = -2$. Tìm GTLN của biểu thức $P_3 = a^2 + b^2 + c^2$.
- d) Cho các số thực $a, b, c \in [-2; 7]$ thỏa mãn $a + b + c = 10$. Tìm GTLN của biểu thức $P_4 = a^2 + b^2 + c^2$.

---

### III. Bài toán thứ ba

**Bài toán 3.1 (Bài toán gốc).** *Cho $a, b$ là các số thực dương thỏa mãn $a + b = 4$. Tìm GTLN của biểu thức: $Q_1 = a^2b^2(a^2 + b^2)$.*

**Lời giải.** Ta có: $32Q_1 = 4ab\left[4 \cdot (2ab) \cdot (a^2 + b^2)\right]$.

Áp dụng BĐT $(a + b)^2 \ge 4ab$ với mọi $a, b$, ta có:
$$32Q_1 = 4ab\left[4 \cdot (2ab) \cdot (a^2 + b^2)\right] \le (a + b)^2\left[(2ab) + (a^2 + b^2)\right]^2 = (a + b)^2\left[(a + b)^2\right]^2 = (a + b)^6 = 4^6$$
$$\Rightarrow Q_1 \le \frac{4^6}{32} = 128.$$
$Q_1 = 128$ khi
$$\begin{cases} a = b \\ 2ab = a^2 + b^2 \\ a + b = 4 \end{cases} \Leftrightarrow a = b = 2.$$
Vậy $\max Q_1 = 128$ khi $a = b = 2$.

**Nhận xét.** Trong bài toán 3.1 nếu ta xem $2$ ở số mũ của $a^2b^2$ là $n$, xem $1$ ở số mũ của $(a^2 + b^2) = (a^2 + b^2)^1$ là $m$ và xem $4$ ở đẳng thức giả thiết là $k$ thì ta có bài toán tổng quát như sau.

**Bài toán 3.2 (Bài toán tổng quát 4).** *Cho $a, b$ là các số thực dương thỏa mãn $a + b = k > 0$. Tìm GTLN của biểu thức $Q = a^nb^n(a^2 + b^2)^m$ với $m, n \in \mathbb{N}^*;\; n \ge m$.*

**Lời giải.** Ta có:
$$4^{n-m} \cdot 4^m \cdot 2^m Q = [4ab]^{n-m} \cdot \left[4 \cdot (2ab) \cdot (a^2 + b^2)\right]^m.$$
Áp dụng BĐT $(x + y)^2 \ge 4xy$ với mọi $x, y$, ta có:
$$\begin{aligned}
4^{n-m} \cdot 4^m \cdot 2^m Q &= [4ab]^{n-m} \cdot \left[4 \cdot (2ab) \cdot (a^2 + b^2)\right]^m \\
&\le \left[(a + b)^2\right]^{n-m} \left[\left((2ab) + (a^2 + b^2)\right)^2\right]^m
\end{aligned}$$
$$\Rightarrow 2^{2n+m} Q \le (a + b)^{2(n-m)} \left[\left((a + b)^2\right)^2\right]^m = (a + b)^{2(n-m)} \cdot (a + b)^{4m}$$
$$\Rightarrow 2^{2n+m} Q \le (a + b)^{2m+2n} = k^{2m+2n}$$
$$\Rightarrow Q \le \frac{k^{2m+2n}}{2^{2n+m}}.$$
$Q = \dfrac{k^{2m+2n}}{2^{2n+m}}$ khi
$$\begin{cases} a = b \\ 2ab = a^2 + b^2 \\ a + b = k \end{cases} \Leftrightarrow a = b = \frac{k}{2}.$$
Vậy $\max Q = \dfrac{k^{2m+2n}}{2^{2n+m}}$ khi $a = b = \dfrac{k}{2}$.

#### Bài tập áp dụng

- a) Cho $a, b$ là các số thực dương thỏa mãn $a + b = 2$. Tìm GTLN của biểu thức $Q_1 = ab(a^2 + b^2)$.
- b) Cho $a, b$ là các số thực dương thỏa mãn $a + b = 4$. Tìm GTLN của biểu thức $Q_2 = a^3b^3(a^2 + b^2)^2$.
- c) Cho $a, b$ là các số thực dương thỏa mãn $a + b = 6$. Tìm GTLN của biểu thức $Q_3 = a^4b^4(a^2 + b^2)^3$.
- d) Cho $a, b$ là các số thực dương thỏa mãn $a + b = 2$. Tìm GTLN của biểu thức $Q_4 = a^{2023}b^{2023}(a^2 + b^2)^4$.
