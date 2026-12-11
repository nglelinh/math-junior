---
layout: thtt_article
title: "Dãy số nghịch đảo"
slug: "08-day-so-nghich-dao"
section: "Bạn đọc tìm tòi"
author: "Dương Văn Duy (GV THPT Nguyên Hồng, Bắc Giang)"
issue: 574
month: 4
year: 2025
magazine_pages: "33–35"
lang: vi
permalink: /thtt/574/08-day-so-nghich-dao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong một số bài toán về dãy số, việc lập dãy số nghịch đảo của dãy ban đầu có thể giúp tìm được công thức số hạng tổng quát, từ đó tìm được giới hạn hoặc giải quyết các bài toán tính tổng hạng tử của dãy ban đầu. Sau đây là một số bài tập minh họa.

**Bài 1.** *Cho dãy số $(u_n)$ xác định bởi:*
$$u_1 = 1; \quad u_{n+1} = \frac{u_n}{u_n + 1}, \quad n = 1, 2, \dots$$
*Tìm:* $P = \displaystyle\lim\frac{2025(u_1 + 1)(u_2 + 1)\dots(u_n + 1)}{2026n}$.

**Lời giải.** Từ $u_{n+1} = \dfrac{u_n}{u_n + 1} \Rightarrow \dfrac{1}{u_{n+1}} = 1 + \dfrac{1}{u_n}$.
Từ đó suy ra:
$$\frac{1}{u_2} = 1 + \frac{1}{u_1}; \quad \frac{1}{u_3} = 1 + \frac{1}{u_2}; \quad \dots; \quad \frac{1}{u_n} = 1 + \frac{1}{u_{n-1}}.$$
Cộng theo từng vế ta được:
$$\frac{1}{u_n} = n - 1 + \frac{1}{u_1} = n \Rightarrow u_n = \frac{1}{n} \Rightarrow u_n + 1 = \frac{n + 1}{n}$$
$$\Rightarrow (u_1 + 1)(u_2 + 1)\dots(u_n + 1) = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{n + 1}{n} = n + 1.$$
$$P = \lim\frac{2025}{2026} \cdot \frac{n + 1}{n} = \lim\frac{2025}{2026}\left(1 + \frac{1}{n}\right) = \frac{2025}{2026}.$$

**Bài 2.** *Cho dãy số $(u_n)$ xác định bởi:*
$$u_1 = \frac{1}{2}; \quad u_n = \frac{u_{n-1}}{2nu_{n-1} + 1}, \quad n = 2, 3, \dots$$
*Tính* $S = u_1 + u_2 + \dots + u_{2025}$.

**Lời giải.** Từ $u_n = \dfrac{u_{n-1}}{2nu_{n-1} + 1} \Rightarrow \dfrac{1}{u_n} = 2n + \dfrac{1}{u_{n-1}}$.
Từ đó suy ra:
$$\frac{1}{u_2} = 2 \cdot 2 + \frac{1}{u_1}; \quad \frac{1}{u_3} = 2 \cdot 3 + \frac{1}{u_2}; \quad \dots; \quad \frac{1}{u_n} = 2n + \frac{1}{u_{n-1}}.$$
Cộng theo từng vế ta được:
$$\frac{1}{u_n} = 2(2 + 3 + \dots + n) + \frac{1}{u_1} = 2\frac{n(n + 1)}{2} - 2 + \frac{1}{u_1} = n(n + 1)$$
$$\Rightarrow u_n = \frac{1}{n(n + 1)} = \frac{1}{n} - \frac{1}{n + 1}$$
$$\Rightarrow S = 1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{2025} - \frac{1}{2026} = 1 - \frac{1}{2026} = \frac{2025}{2026}.$$

**Bài 3.** *Cho dãy số $(x_n)$ xác định bởi:*
$$x_1 = \frac{2}{3}; \quad x_{n+1} = \frac{x_n}{2(2n + 1)x_n + 1}, \quad n = 1, 2, \dots$$
*Tìm* $P = \displaystyle\lim_{n \to +\infty}\sum_{i=1}^n x_i$.

**Lời giải.** Ta có:
$$x_{n+1} = \frac{x_n}{2(2n + 1)x_n + 1} \Rightarrow \frac{1}{x_{n+1}} = 2(2n + 1) + \frac{1}{x_n}.$$
Từ đó suy ra:
$$\frac{1}{x_2} = 2 \cdot 3 + \frac{1}{x_1}; \quad \frac{1}{x_3} = 2 \cdot 5 + \frac{1}{x_2}; \quad \dots; \quad \frac{1}{x_n} = 2(2n - 1) + \frac{1}{x_{n-1}}.$$
Cộng theo từng vế ta được:
$$\begin{aligned}
\frac{1}{x_n} &= 2(3 + 5 + \dots + 2n - 1) + \frac{1}{x_1} \\
&= 2(1 + 3 + 5 + \dots + 2n - 1) - 2 + \frac{1}{x_1} \\
&= 2n^2 - \frac{1}{2} = \frac{4n^2 - 1}{2} = \frac{(2n - 1)(2n + 1)}{2}
\end{aligned}$$
$$\Rightarrow x_n = \frac{2}{(2n - 1)(2n + 1)} = \frac{1}{2n - 1} - \frac{1}{2n + 1}.$$
Từ đó suy ra:
$$x_1 = 1 - \frac{1}{3}; \quad x_2 = \frac{1}{3} - \frac{1}{5}; \quad \dots; \quad x_n = \frac{1}{2n - 1} - \frac{1}{2n + 1}$$
$$\Rightarrow \sum_{i=1}^n x_i = 1 - \frac{1}{2n + 1} \Rightarrow \lim_{n \to +\infty}\sum_{i=1}^n x_i = \lim_{n \to +\infty}\left(1 - \frac{1}{2n + 1}\right) = 1.$$

**Bài 4.** *Cho dãy số $(x_n)$ xác định bởi:*
$$x_1 = 2026; \quad x_{n+1} = x_n^2 - x_n + 1, \quad n = 1, 2, \dots$$
*Đặt $y_n = 2026\left(\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_n}\right)$. Tìm $P = \lim y_n$.*

**Lời giải.** Ta có:
$$x_{n+1} = x_n^2 - x_n + 1 \Rightarrow x_{n+1} - 1 = x_n(x_n - 1)$$
$$\Rightarrow \frac{1}{x_{n+1} - 1} = \frac{1}{x_n(x_n - 1)} = \frac{1}{x_n - 1} - \frac{1}{x_n}.$$
Suy ra:
$$\frac{1}{x_2 - 1} = \frac{1}{x_1 - 1} - \frac{1}{x_1}; \quad \frac{1}{x_3 - 1} = \frac{1}{x_2 - 1} - \frac{1}{x_2}; \quad \dots; \quad \frac{1}{x_{n+1} - 1} = \frac{1}{x_n - 1} - \frac{1}{x_n}.$$
Cộng theo từng vế ta được:
$$\frac{1}{x_{n+1} - 1} = \frac{1}{x_1 - 1} - \left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right)$$
$$\Rightarrow \frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n} = \frac{1}{2025} - \frac{1}{x_{n+1} - 1}$$
$$\Rightarrow P = \lim y_n = \lim 2026\left(\frac{1}{2025} - \frac{1}{x_{n+1} - 1}\right).$$
Để tìm $\lim y_n$ ta tìm $\lim x_n$.
Vì $x_{n+1} - x_n = (x_n - 1)^2 \ge 0, \forall n = 1, 2, \dots$ nên $(x_n)$ là dãy tăng, ta chứng minh
$$x_n > n + 1, \quad \forall n = 1, 2, \dots \quad (*)$$
bằng quy nạp.
Dễ thấy $(*)$ đúng với $n = 1$, giả sử nó đúng với $n$ ta chứng minh $(*)$ đúng với $n + 1$. Thật vậy:
$$x_{n+1} = x_n(x_n - 1) + 1 > (n + 1)n + 1 = n^2 + n + 1 > n + 2, \quad \forall n \ge 1.$$
Vậy $(*)$ đúng với $n + 1$, suy ra $(*)$ đúng với $n$ bất kì. Từ $(x_n)$ là dãy tăng và $x_n > n + 1, \forall n = 1, 2, \dots$ suy ra $\lim x_n = +\infty$.
Từ đó suy ra: $P = \lim y_n = \dfrac{2026}{2025}$.

**Bài 5.** *Cho dãy số $(a_n)$ xác định bởi:*
$$a_1 = 2; \quad 10a_n + 3a_n a_{n-1} - 4a_{n-1} = 0.$$
*Tìm $\lim a_n$.*

**Lời giải.** Từ $10a_n + 3a_n a_{n-1} - 4a_{n-1} = 0$
$$\Rightarrow a_n = \frac{4a_{n-1}}{3a_{n-1} + 10} \Rightarrow \frac{1}{a_n} = \frac{3}{4} + \frac{5}{2} \cdot \frac{1}{a_{n-1}} \Rightarrow \frac{1}{a_n} + \frac{1}{2} = \frac{5}{2}\left(\frac{1}{a_{n-1}} + \frac{1}{2}\right).$$
Đặt $u_n = \dfrac{1}{a_n} + \dfrac{1}{2} \Rightarrow u_n = \dfrac{5}{2}u_{n-1}$. Suy ra $(u_n)$ là cấp số nhân với công bội $q = \dfrac{5}{2}$; $u_1 = \dfrac{1}{a_1} + \dfrac{1}{2} = 1$
$$\Rightarrow u_n = \left(\frac{5}{2}\right)^{n-1}, \quad n = 1, 2, \dots \Rightarrow \frac{1}{a_n} + \frac{1}{2} = \left(\frac{5}{2}\right)^{n-1}$$
$$\Rightarrow a_n = \frac{1}{\left(\dfrac{5}{2}\right)^{n-1} - \dfrac{1}{2}}.$$
Từ đó $\lim a_n = 0$.

**Bài 6.** *Cho dãy số $(x_n)$ xác định bởi:*
$$x_1 = 2; \quad x_{n+1} = \frac{1}{2}(x_n^2 + 1), \quad n = 1, 2, \dots$$
*Đặt $S_n = \dfrac{1}{1 + x_1} + \dfrac{1}{1 + x_2} + \dots + \dfrac{1}{1 + x_n}$. Tìm $\lim S_n$.*

**Lời giải.** Trước tiên ta chứng minh $(x_n)$ tăng và không bị chặn trên. Ta có:
$$x_{n+1} - x_n = \frac{1}{2}(x_n - 1)^2 \ge 0, \quad \forall n = 1, 2, \dots \Rightarrow (x_n) \text{ tăng và } x_n \ge x_1 = 2, \forall n = 1, 2, \dots$$
Giả sử $(x_n)$ bị chặn trên thì nó có giới hạn hữu hạn $\lim x_n = a \Rightarrow a \ge 2$. Mặt khác
$$\lim x_{n+1} = \frac{1}{2}(a^2 + 1) \Rightarrow a = \frac{1}{2}(a^2 + 1) \Rightarrow a = 1,$$
mâu thuẫn với $a \ge 2$. Vậy $(x_n)$ tăng và không bị chặn trên $\Rightarrow \lim x_n = +\infty$.

Ta có: $x_{n+1} - 1 = \dfrac{1}{2}(x_n - 1)(x_n + 1)$
$$\Rightarrow \frac{1}{x_{n+1} - 1} = \frac{2}{(x_n - 1)(x_n + 1)} = \frac{1}{x_n - 1} - \frac{1}{x_n + 1} \Rightarrow \frac{1}{x_n + 1} = \frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}.$$
Từ đó:
$$\begin{aligned}
S_n &= \frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \dots + \frac{1}{1 + x_n} \\
&= \left(\frac{1}{x_1 - 1} - \frac{1}{x_2 - 1}\right) + \left(\frac{1}{x_2 - 1} - \frac{1}{x_3 - 1}\right) + \dots + \left(\frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}\right) \\
&= \frac{1}{x_1 - 1} - \frac{1}{x_{n+1} - 1} = 1 - \frac{1}{x_{n+1} - 1} \Rightarrow \lim S_n = 1.
\end{aligned}$$

**Bài 7.** *Cho dãy số $(x_n)$ xác định bởi:*
$$x_1 = 1; \quad x_{n+1} = 1 + x_1 x_2 \dots x_n, \quad n = 1, 2, \dots$$
*Đặt $S_n = \displaystyle\sum_{k=1}^n \frac{1}{x_k}$. Tìm $\lim S_n$.*

**Lời giải.** Ta có: $x_{n+1} = 1 + x_1 x_2 \dots x_n$
$$\Rightarrow x_{n+1} - 1 = x_1 x_2 \dots x_n = x_n(x_1 x_2 \dots x_{n-1}) = x_n(x_1 x_2 \dots x_{n-1} + 1 - 1) = x_n(x_n - 1)$$
$$\Rightarrow \frac{1}{x_{n+1} - 1} = \frac{1}{x_n - 1} - \frac{1}{x_n} \Rightarrow \frac{1}{x_n} = \frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}$$
$$\begin{aligned}
\Rightarrow S_n &= \frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n} = \frac{1}{x_1} + \left(\frac{1}{x_2 - 1} - \frac{1}{x_3 - 1}\right) + \dots + \left(\frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}\right) \\
&= \frac{1}{x_1} + \frac{1}{x_2 - 1} - \frac{1}{x_{n+1} - 1} = 2 - \frac{1}{x_{n+1} - 1}.
\end{aligned}$$
Ta chứng minh $(x_n)$ tăng và không bị chặn trên. Thật vậy, dễ thấy $x_{n+1} > x_n$. Ta có:
$$x_2 = 1 + x_1; \quad x_3 = 1 + x_1 x_2 > 1 + x_1; \quad x_4 = 1 + x_1 x_2 x_3 > 1 + x_1; \quad \dots$$
$$\Rightarrow x_{n+1} - 1 = x_1 x_2 \dots x_n > x_1(1 + x_1)(1 + x_1)\dots(1 + x_1) = x_1(1 + x_1)^{n-1} = 2^{n-1}.$$
Vậy $(x_n)$ tăng và không bị chặn trên. Do đó: $\lim(x_{n+1} - 1) = +\infty \Rightarrow \lim S_n = 2$.

### BÀI TẬP TƯƠNG TỰ

**Bài 1.** Cho dãy số $(u_n)$ xác định bởi:
$$u_1 = \frac{1}{3}; \quad u_{n+1} = \frac{u_n}{(2n + 3)u_n + 1}, \quad n = 1, 2, \dots$$
a) Tìm: $S = u_1 + u_2 + \dots + u_{2019}$?
b) Tìm $\lim(u_n + 2021)$.

**Bài 2.** Cho dãy số $(a_n)$ xác định bởi:
$$a_1 = \frac{1}{2}; \quad a_{n+1} = \frac{a_n^2}{a_n^2 - a_n + 1}, \quad n = 1, 2, \dots$$
Chứng minh rằng với $\forall n \in \mathbb{N}^*$, ta có: $\displaystyle\sum_{i=1}^n a_i < 1$.

**Bài 3.** Cho dãy số $(x_n)$ xác định bởi:
$$x_1 = 1; \quad x_{n+1} = x_n^2 + x_n, \quad n = 1, 2, \dots$$
Tìm $\displaystyle\lim\left(\frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \dots + \frac{1}{1 + x_n}\right)$.

**Bài 4.** Cho dãy số $(u_n)$ xác định bởi:
$$u_1 = \frac{4}{5}; \quad u_{n+1} = \frac{u_n^4}{u_n^4 - 8u_n^2 + 8}, \quad n = 1, 2, \dots$$
Tìm công thức $u_n$.

**Bài 5.** Cho dãy số $(x_n)$ xác định bởi:
$$x_1 = 3; \quad x_{n+1} = x_n^2 - 2, \quad n = 1, 2, \dots$$
Tìm $\displaystyle\lim\left(\frac{1}{x_1} + \frac{1}{x_1 x_2} + \frac{1}{x_1 x_2 x_3} + \dots + \frac{1}{x_1 x_2 x_3 \dots x_n}\right)$.
