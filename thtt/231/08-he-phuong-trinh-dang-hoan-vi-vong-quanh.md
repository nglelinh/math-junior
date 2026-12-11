---
layout: thtt_article
title: "Hệ phương trình dạng hoán vị vòng quanh"
slug: "08-he-phuong-trinh-dang-hoan-vi-vong-quanh"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Huy (Long An)"
issue: 231
month: "09"
year: 1996
magazine_pages: "15–16, Bìa 3"
pages: "15–16, Bìa 3"
lang: vi
permalink: /thtt/231/08-he-phuong-trinh-dang-hoan-vi-vong-quanh/
---

Chúng ta đã từng quen biết với hệ phương trình đối xứng Kiểu 2. Một dạng mở rộng của hệ đối xứng Kiểu 2 là hệ phương trình dạng "hoán vị vòng quanh":
$$\begin{cases}
f(x_1) = g(x_2) \\
f(x_2) = g(x_3) \\
\cdots\cdots \\
f(x_{n-1}) = g(x_n) \\
f(x_n) = g(x_1).
\end{cases} \tag{I}$$

Cũng như hệ đối xứng Kiểu 2, đặc điểm chung của hệ "hoán vị vòng quanh" là nếu hệ có nghiệm $(x_1, x_2, \dots, x_n)$ thì các hoán vị vòng quanh của bộ số ấy cũng là nghiệm của hệ. Vì thế việc giải hệ phương trình $(I)$ trong trường hợp tổng quát gặp không ít khó khăn.

Trong bài báo này, ta chỉ xét trường hợp hệ chỉ có nghiệm dạng $x_1 = x_2 = \dots = x_n$ hay có thể thu gọn hệ về dạng đối xứng Kiểu 2, và để nhận biết khi nào hệ phương trình rơi vào các trường hợp đặc biệt ấy, ta có thể dựa trên $2$ tính chất sau đây:

---

### Tính chất 1

Nếu hai hàm số $f$ và $g$ cùng tăng trên tập $A$ và $(x_1, x_2, \dots, x_n)$ là nghiệm của $(I)$, trong đó $x_i \in A$ với mọi $i = 1, 2, \dots, n$, thì $x_1 = x_2 = \dots = x_n$.

**Chứng minh.** Do hệ phương trình không đổi qua phép hoán vị vòng quanh, nên có thể giả sử:
$$x_1 = \min(x_1, x_2, \dots, x_n).$$
Khi đó:
$$\begin{aligned}
x_1 \le x_2 &\implies f(x_1) \le f(x_2) \implies g(x_2) \le g(x_3) \implies x_2 \le x_3 \\
&\implies f(x_2) \le f(x_3) \implies g(x_3) \le g(x_4) \implies x_3 \le x_4 \\
&\;\vdots \\
&\implies f(x_{n-1}) \le f(x_n) \implies g(x_n) \le g(x_1) \implies x_n \le x_1.
\end{aligned}$$
Vậy $x_1 \le x_2 \le \dots \le x_n \le x_1 \implies x_1 = x_2 = \dots = x_n$.

---

### Tính chất 2

Giả sử hàm số $f$ giảm trên $A$, $g$ tăng trên $A$ và $(x_1, x_2, \dots, x_n)$ là nghiệm của $(I)$ với $x_i \in A$, với mọi $i = 1, 2, \dots, n$. Khi đó:
- i) Nếu $n$ lẻ thì $x_1 = x_2 = \dots = x_n$.
- ii) Nếu $n$ chẵn thì $\begin{cases} x_1 = x_3 = \dots = x_{n-1} \\ x_2 = x_4 = \dots = x_n. \end{cases}$

**Chứng minh.** Giả sử $x_1 = \min(x_1, x_2, \dots, x_n)$.

i) *Trường hợp $n$ lẻ:*
$$\begin{aligned}
x_1 \le x_2 &\implies f(x_1) \ge f(x_2) \implies g(x_2) \ge g(x_3) \implies x_2 \ge x_3 \\
&\implies f(x_2) \le f(x_3) \implies g(x_3) \le g(x_4) \implies x_3 \le x_4 \\
&\;\vdots \\
&\implies f(x_{n-1}) \le f(x_n) \implies g(x_n) \le g(x_1) \implies x_n \le x_1 \\
&\implies f(x_n) \ge f(x_1) \implies g(x_1) \ge g(x_2) \implies x_1 \ge x_2.
\end{aligned}$$
Vậy $x_1 = x_2$ và từ đó suy ra $x_1 = x_2 = \dots = x_n$.

ii) *Trường hợp $n$ chẵn:*
$$\begin{aligned}
x_1 \le x_3 &\implies f(x_1) \ge f(x_3) \implies g(x_2) \ge g(x_4) \implies x_2 \ge x_4 \\
&\implies f(x_2) \le f(x_4) \implies g(x_3) \le g(x_5) \implies x_3 \le x_5 \\
&\;\vdots \\
&\implies f(x_{n-2}) \le f(x_n) \implies g(x_{n-1}) \le g(x_1) \implies x_{n-1} \le x_1 \\
&\implies f(x_{n-1}) \ge f(x_1) \implies g(x_n) \ge g(x_2) \implies x_n \ge x_2.
\end{aligned}$$
Vậy $x_1 \le x_3 \le \dots \le x_{n-1} \le x_1 \implies x_1 = x_3 = \dots = x_{n-1}$ và $x_2 \ge x_4 \ge \dots \ge x_n \ge x_2 \implies x_2 = x_4 = \dots = x_n$.

---

Từ các tính chất trên, ta có thể xét các ví dụ sau:

### Ví dụ 1 *(Đề thi Học sinh giỏi toàn quốc lớp 12 năm 1994)*

Giải hệ phương trình:
$$\begin{cases}
x^3 + 3x - 3 + \ln(x^2 - x + 1) = y \\
y^3 + 3y - 3 + \ln(y^2 - y + 1) = z \\
z^3 + 3z - 3 + \ln(z^2 - z + 1) = x.
\end{cases}$$

**Giải.** Xét các hàm số $f(t) = t^3 + 3t - 3 + \ln(t^2 - t + 1)$ và $g(t) = t$. Ta có:
$$f'(t) = 3t^2 + 3 + \frac{2t - 1}{t^2 - t + 1} = 3t^2 + 1 + \frac{2t^2 + 1}{t^2 - t + 1} > 0, \quad \forall t \in \mathbb{R}.$$
Vậy $f(t)$ và $g(t)$ cùng đồng biến trên $\mathbb{R}$, nên theo tính chất 1 thì $x = y = z = t$, với $t$ là nghiệm của phương trình:
$$t^3 + 2t - 3 + \ln(t^2 - t + 1) = 0.$$
Phương trình này có nghiệm duy nhất $t = 1$, vì hàm số $\varphi(t) = t^3 + 2t - 3 + \ln(t^2 - t + 1)$ tăng trên $\mathbb{R}$ ($\varphi'(t) = 3t^2 + \dfrac{2t^2 + 1}{t^2 - t + 1} > 0,\; \forall t \in \mathbb{R}$).

Do đó hệ phương trình có một nghiệm duy nhất: $x = y = z = 1$.

---

### Ví dụ 2

Giải hệ phương trình:
$$\begin{cases}
\left(\dfrac{1}{4}\right)^{2x^3 + x^2} = y \\
\left(\dfrac{1}{4}\right)^{2y^3 + y^2} = z \\
\left(\dfrac{1}{4}\right)^{2z^3 + z^2} = x.
\end{cases}$$

**Giải.** Vì vế trái của các phương trình đều dương nên $x, y, z > 0$.

Xét hàm số $f(t) = \left(\dfrac{1}{4}\right)^{2t^3 + t^2}$ và $g(t) = t$ với $t \in (0, +\infty)$. Ta có:
$$f'(t) = -(2\ln 4)(3t^2 + t)\left(\frac{1}{4}\right)^{2t^3 + t^2} < 0, \quad \forall t > 0.$$
Suy ra $f$ giảm trên $(0, +\infty)$ và do $g$ tăng trên $(0, +\infty)$, nên theo tính chất 2 thì $x = y = z = t$, với $t$ là nghiệm của phương trình $f(t) = g(t)$ và rõ ràng trên $(0, +\infty)$ phương trình này chỉ có một nghiệm $t = \dfrac{1}{2}$.

*Kết luận:* Hệ phương trình có một nghiệm $x = y = z = \dfrac{1}{2}$.

---

### Ví dụ 3

Giải hệ phương trình:
$$\begin{cases}
x_1^3 - 3x_1 + 2 = 2x_2 \\
x_2^3 - 3x_2 + 2 = 2x_3 \\
\cdots\cdots \\
x_{99}^3 - 3x_{99} + 2 = 2x_{100} \\
x_{100}^3 - 3x_{100} + 2 = 2x_1.
\end{cases}$$

**Giải.** Xét hàm số $f(t) = t^3 - 3t + 2$ và $g(t) = 2t$. Hàm số $f(t)$ có $f'(t) = 3(t^2 - 1)$ và có bảng biến thiên:

| $t$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(t)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(t)$ | $-\infty$ | $\nearrow$ | $4$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-08-hoan-vi-vd3-dothi.svg' | relative_url }}" alt="Đồ thị hàm số f(t) = t^3 - 3t + 2 trong Ví dụ 3">
  <figcaption>Đồ thị hàm số $f(t) = t^3 - 3t + 2$</figcaption>
</figure>

Ta có thể giả sử $x_1 = \min(x_1, x_2, \dots, x_{100})$.

- **Trường hợp 1:** $x_1 > 1$.
  - Khi đó $x_i > 1$ với mọi $i = 1, 2, \dots, 100$.
  - Trên khoảng $(1, +\infty)$ cả hai hàm số $f$ và $g$ đều tăng, nên $x_1 = x_2 = \dots = x_{100} = t$, với $t$ là nghiệm lớn hơn $1$ của phương trình $t^3 - 5t + 2 = 0$, hay $t = 2$.

- **Trường hợp 2:** $0 \le x_1 \le 1$.
  - Chú ý rằng $f([0, 1]) = g([0, 1]) = [0, 2]$ nên từ $x_1 \in [0, 1] \Rightarrow f(x_1) \in f([0, 1]) \Rightarrow g(x_2) \in g([0, 1]) \Rightarrow x_2 \in [0, 1]$ (do $g$ đồng biến trên $\mathbb{R}$) $\Rightarrow f(x_2) \in f([0, 1]) \Rightarrow g(x_3) \in g([0, 1]) \Rightarrow x_3 \in [0, 1] \Rightarrow \dots \Rightarrow x_n \in [0, 1]$.
  - Vậy trong trường hợp này $x_i \in [0, 1]$ với mọi $i = 1, 2, \dots, 100$.
  - Trên đoạn $[0, 1]$ hàm số $f$ giảm còn $g$ tăng, nên theo tính chất 2 ($n = 100$ chẵn):
    $$\begin{cases} x_1 = x_3 = \dots = x_{99} \\ x_2 = x_4 = \dots = x_{100}. \end{cases}$$
    Giải hệ đối xứng $x_1^3 - 3x_1 + 2 = 2x_2,\; x_2^3 - 3x_2 + 2 = 2x_1$ ta được:
    1) $x_1 = x_2 = 2$ (loại);
    2) $x_1 = x_2 = -1 - \sqrt{2}$ (loại);
    3) $x_1 = x_2 = -1 + \sqrt{2}$;
    4) $\begin{cases} x_1 = 0 \\ x_2 = 1 \end{cases}$ *(bản in ghi nhầm $x_2 = -1$, nhưng với $x_1 = 0$ thì $2x_2 = 2 \Rightarrow x_2 = 1$ và $1^3 - 3 + 2 = 0 = 2x_1$)*;
    5) $\begin{cases} x_1 = 1 \\ x_2 = 0 \end{cases}$ *(tương tự, bản in ghi nhầm $x_1 = -1$)*.

- **Trường hợp 3:** $x_1 < 0$.
  - $x_1 < 0 \Rightarrow g(x_1) < 0 \Rightarrow f(x_{100}) < 0 \Rightarrow x_{100} < -2 \Rightarrow g(x_{100}) < 0 \Rightarrow f(x_{99}) < 0 \Rightarrow x_{99} < -2 \Rightarrow \dots \Rightarrow g(x_2) < 0 \Rightarrow f(x_1) < 0 \Rightarrow x_1 < -2$.
  - Vậy $x_i \in (-\infty, -2)$ với mọi $i = 1, 2, \dots, 100$.
  - Trên khoảng $(-\infty, -2)$, hai hàm số $f$ và $g$ đều tăng, nên tương tự như trường hợp 1, ta được $x_1 = x_2 = \dots = x_{100} = -1 - \sqrt{2}$.

*Kết luận:* Hệ phương trình có $5$ nghiệm:
1) $x_1 = x_2 = \dots = x_{100} = 2$;
2) $x_1 = x_2 = \dots = x_{100} = -1 + \sqrt{2}$;
3) $x_1 = x_3 = \dots = x_{99} = 0,\; x_2 = x_4 = \dots = x_{100} = 1$;
4) $x_1 = x_3 = \dots = x_{99} = 1,\; x_2 = x_4 = \dots = x_{100} = 0$;
5) $x_1 = x_2 = \dots = x_{100} = -1 - \sqrt{2}$.

---

### Ví dụ 4

Cho $n$ là số nguyên lớn hơn $1$. Tìm $a$ để hệ phương trình:
$$\begin{cases}
x_1^2 = x_2^3 - 4x_2^2 + ax_2 \\
x_2^2 = x_3^3 - 4x_3^2 + ax_3 \\
\cdots \\
x_{n-1}^2 = x_n^3 - 4x_n^2 + ax_n \\
x_n^2 = x_1^3 - 4x_1^2 + ax_1
\end{cases}$$
có một nghiệm duy nhất.

**Giải.**

*Điều kiện cần:* Giả sử hệ có nghiệm duy nhất $(x_1, x_2, \dots, x_n)$. Do các hoán vị vòng quanh của bộ số $(x_1, x_2, \dots, x_n)$ là nghiệm của hệ, nên từ tính duy nhất ta suy ra $x_1 = x_2 = \dots = x_n$. Vậy $x_1$ là nghiệm của phương trình:
$$x^2 = x^3 - 4x^2 + ax \iff x(x^2 - 5x + a) = 0. \tag{1}$$
Vì hệ có nghiệm duy nhất, nên $(1)$ có nghiệm duy nhất. Điều này xảy ra khi phương trình $x^2 - 5x + a = 0$ vô nghiệm (vì phương trình này không có nghiệm kép $x = 0$). Suy ra $\Delta = 25 - 4a < 0$, hay $a > \dfrac{25}{4}$.

*Điều kiện đủ:* Giả sử $a > \dfrac{25}{4}$. Xét hàm số $f(t) = t^2$ và $g(t) = t^3 - 4t^2 + at$.

Hàm số $g(t)$ có $g'(t) = 3t^2 - 8t + a > 0$ với mọi $t \in \mathbb{R}$ (vì $\Delta' = 16 - 3a < 0$ do $a > \dfrac{25}{4}$).
- Suy ra $g$ đồng biến trên $\mathbb{R}$ và do $g(0) = 0$, nên $g(t) \ge 0$ khi và chỉ khi $t \ge 0$.
- Từ vế trái của các phương trình không âm ta suy ra $x_i \ge 0$ với mọi $i = 1, 2, \dots, n$.

Trên khoảng $[0, +\infty)$ các hàm số $f$ và $g$ đều tăng, nên $x_1 = x_2 = \dots = x_n = t$, với $t$ là nghiệm của phương trình $t(t^2 - 5t + a) = 0$ và do $a > \dfrac{25}{4}$ nên phương trình này có nghiệm duy nhất $t = 0$, tức hệ có nghiệm duy nhất $x_1 = x_2 = \dots = x_n = 0$.

*Kết luận:* $a > \dfrac{25}{4}$.

---

### Ví dụ 5

Cho $n$ là số nguyên lớn hơn $1$ và $a \ne 0$. Chứng minh hệ phương trình sau có nghiệm duy nhất:
$$\begin{cases}
2x_1^2 = x_2 + \dfrac{a^2}{x_2} \\
2x_2^2 = x_3 + \dfrac{a^2}{x_3} \\
\cdots\cdots \\
2x_{n-1}^2 = x_n + \dfrac{a^2}{x_n} \\
2x_n^2 = x_1 + \dfrac{a^2}{x_1}.
\end{cases}$$

**Giải.**
- Ta có thể giả sử $a > 0$. Xét hai hàm số $f(t) = t + \dfrac{a^2}{t}$ và $g(t) = 2t^2$.

Hàm số $f(t)$ có $f'(t) = 1 - \dfrac{a^2}{t^2}$ và có bảng biến thiên:

| $t$ | $-\infty$ | | $-a$ | | $0$ | | $a$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(t)$ | | $+$ | $0$ | $-$ | $\Vert$ | $-$ | $0$ | $+$ | |
| $f(t)$ | $-\infty$ | $\nearrow$ | $-2a$ | $\searrow$ | $-\infty \;\Vert\; +\infty$ | $\searrow$ | $2a$ | $\nearrow$ | $+\infty$ |

- Từ hệ phương trình ta thấy ngay $x_i > 0$ và sử dụng bất đẳng thức Cauchy ở vế phải ta thu được $x_i \ge \sqrt{a},\; \forall i = 1, 2, \dots, n$.

1) Nếu $0 < a \le 1$ thì $a \le \sqrt{a}$. Trên khoảng $[\sqrt{a}, +\infty)$ hai hàm số $f$ và $g$ đều tăng nên $x_1 = x_2 = \dots = x_n$.

2) Nếu $a > 1$ thì $\sqrt{a} < a$. Giả sử $x_1 = \min(x_1, x_2, \dots, x_n)$.
   - *Trường hợp $x_1 > a$:* Khi đó $x_i > a,\; \forall i = 1, 2, \dots, n$ và do trên $(a, +\infty)$ hai hàm số $f$ và $g$ đều tăng nên $x_1 = x_2 = \dots = x_n$.
   - *Trường hợp $\sqrt{a} \le x_1 \le a$:* Để ý rằng $g([\sqrt{a}, a]) = [2a, 2a^2]$; $f([\sqrt{a}, a]) = [2a, \sqrt{a}(1 + a)]$ và $\sqrt{a}(1 + a) < 2a^2$ nên $f([\sqrt{a}, a]) \subset g([\sqrt{a}, a])$.
     Từ đó:
     $$x_1 \in [\sqrt{a}, a] \implies f(x_1) \in f([\sqrt{a}, a]) \implies g(x_n) \in g([\sqrt{a}, a]) \implies x_n \in [\sqrt{a}, a]$$
     $$\implies f(x_n) \in f([\sqrt{a}, a]) \implies g(x_{n-1}) \in g([\sqrt{a}, a]) \implies x_{n-1} \in [\sqrt{a}, a] \implies \dots \implies x_2 \in [\sqrt{a}, a].$$
     Vậy $x_i \in [\sqrt{a}, a]$ với mọi $i = 1, 2, \dots, n$.
     Trên đoạn $[\sqrt{a}, a]$ hàm số $f$ giảm còn $g$ tăng nên:
     - Khi $n$ lẻ thì $x_1 = x_2 = \dots = x_n$.
     - Khi $n$ chẵn thì $\begin{cases} x_1 = x_3 = \dots = x_{n-1} \\ x_2 = x_4 = \dots = x_n \end{cases}$ và hệ được thu gọn thành:
       $$\begin{cases} 2x_1^2 = x_2 + \dfrac{a^2}{x_2} \\ 2x_2^2 = x_1 + \dfrac{a^2}{x_1} \end{cases} \iff \begin{cases} 2x_1^2 x_2 = x_2^2 + a^2 \\ 2x_1 x_2^2 = x_1^2 + a^2. \end{cases}$$
       Trừ vế theo vế ta được $(x_1 - x_2)(x_1 + x_2 + 2x_1 x_2) = 0 \implies x_1 = x_2$ (vì $x_1 + x_2 + 2x_1 x_2 > 0$) $\implies x_1 = x_2 = \dots = x_n$.

- Vậy trong mọi trường hợp nếu $(x_1, x_2, \dots, x_n)$ là nghiệm của hệ thì $x_1 = x_2 = \dots = x_n = t$, với $t$ là nghiệm $\ge \sqrt{a}$ của phương trình:
$$2t^2 = t + \frac{a^2}{t} \iff 2t^3 - t^2 - a^2 = 0.$$
Hàm số $\varphi(t) = 2t^3 - t^2 - a^2$ có $\varphi'(t) = 6t^2 - 2t$ và có bảng biến thiên:

| $t$ | $-\infty$ | | $0$ | | $1/3$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\varphi'(t)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $\varphi(t)$ | $-\infty$ | $\nearrow$ | $-a^2$ | $\searrow$ | $-\frac{1}{27}-a^2$ | $\nearrow$ | $+\infty$ |

Nhận xét thêm là $\varphi(\sqrt{a}) = -a(\sqrt{a} - 1)^2 \le 0$ nên từ bảng biến thiên trên ta suy ra phương trình $\varphi(t) = 0$ chỉ có một nghiệm $t \in [\sqrt{a}, +\infty)$.

Do đó hệ phương trình có nghiệm duy nhất.

---

### Các bài tập tương tự

**(1)** Giải hệ phương trình:
$$\begin{cases}
2x^3 - 7x^2 + 8x - 2 = y \\
2y^3 - 7y^2 + 8y - 2 = z \\
2z^3 - 7z^2 + 8z - 2 = x.
\end{cases}$$

**(2)** Giải hệ phương trình:
$$\begin{cases}
(x - 1)^2 = 2y \\
(y - 1)^2 = 3z \\
(z - 1)^2 = 2t \\
(t - 1)^2 = 2x.
\end{cases}$$

**(3)** Chứng minh với mỗi $a \in \mathbb{R}$, hệ phương trình:
$$\begin{cases}
x^2 = y^3 + y + a \\
y^2 = z^3 + z + a \\
z^2 = x^3 + x + a
\end{cases}$$
có một nghiệm duy nhất.

**(4)** Cho hệ phương trình:
$$\begin{cases}
x^2 = y + a \\
y^2 = z + a \\
z^2 = x + a.
\end{cases}$$
Tìm $a$ để hệ phương trình chỉ có nghiệm với dạng $x = y = z$.
