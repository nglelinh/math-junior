---
layout: thtt_article
title: "Cách giải một dạng toán giới hạn dãy số đặc biệt"
slug: "07-cach-giai-mot-dang-toan-gioi-han-day-so-dac-biet"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 400
month: "10"
year: 2010
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/400/07-cach-giai-mot-dang-toan-gioi-han-day-so-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Tìm giới hạn một dãy số thường là bài toán khó. Trong bài báo này chúng tôi xin bàn về cách giải một dạng toán tìm giới hạn dãy số đặc biệt thường gặp trong các kì thi chọn học sinh giỏi. Trước hết ta xem xét cách giải bài toán mở đầu sau:

**Bài toán 1.** *Cho dãy số $(u_n)$ ($n = 1, 2, \dots$) được xác định bởi $u_1 = 2$ và $u_{n+1} = u_n^2 - u_n + 1$, $n = 1, 2, \dots$. Tìm $\lim\displaystyle\sum_{i=1}^{n}\frac{1}{u_i}$.*

Để tiến hành giải bài toán trên ta làm các bước sau:
- *Bước 1.* Chỉ ra rằng $\lim u_n = +\infty$.
- *Bước 2.* Tính $\displaystyle\sum_{i=1}^{n}\frac{1}{u_i}$.
- *Bước 3.* Tìm $\lim\displaystyle\sum_{i=1}^{n}\frac{1}{u_i}$.

**Lời giải.** Do $u_1 = 2 > 1$ và $u_{n+1} = u_n + (u_n - 1)^2$, $n = 1, 2, \dots$ nên $1 < 2 = u_1 < u_2 < u_3 < \dots$, tức là dãy $(u_n)$ tăng $(1)$.

Ta chứng minh dãy $(u_n)$ không bị chặn trên $(2)$. Thật vậy, nếu dãy $(u_n)$ bị chặn trên thì $(u_n)$ hội tụ, giả sử $\lim u_n = a$ ($a > 1$). Lúc đó $a = a + (a - 1)^2 \Leftrightarrow a = 1$ (mâu thuẫn). Từ $(1)$ và $(2)$ suy ra $\lim u_n = +\infty$.

Ta có $u_{i+1} - 1 = u_i(u_i - 1) \Rightarrow \dfrac{1}{u_i} = \dfrac{1}{u_i - 1} - \dfrac{1}{u_{i+1} - 1}$, $i = 1, 2, \dots$.

Suy ra

$$\sum_{i=1}^{n}\frac{1}{u_i} = \frac{1}{u_1 - 1} - \frac{1}{u_{n+1} - 1} = 1 - \frac{1}{u_{n+1} - 1} \to 1 \quad \text{khi } n \to +\infty.$$

Vậy $\lim\displaystyle\sum_{i=1}^{n}\frac{1}{u_i} = 1$. $\square$

**Bài toán 2.** *Cho dãy $(x_n)$ ($n = 1, 2, \dots$) được xác định bởi $x_1 = 1$ và $x_{n+1} = 2008x_n^2 + x_n$, $n = 1, 2, \dots$. Tìm $\lim\left(\dfrac{x_1}{x_2} + \dfrac{x_2}{x_3} + \dots + \dfrac{x_n}{x_{n+1}}\right)$.*

**Lời giải.** Ta có $x_{n+1} - x_n = 2008x_n^2 > 0$, $n = 1, 2, \dots$ nên $(x_n)$ là dãy tăng và dương. Ta chứng minh dãy $(x_n)$ không bị chặn trên. Thật vậy, giả sử $\lim x_n = a \Rightarrow a > 0$. Khi đó $a = 2008a^2 + a \Leftrightarrow a = 0$ (vô lí). Vậy $\lim x_n = +\infty$.

Biến đổi $x_{k+1} = 2008x_k^2 + x_k \Leftrightarrow \dfrac{x_k}{x_{k+1}} = \dfrac{1}{2008}\left(\dfrac{1}{x_k} - \dfrac{1}{x_{k+1}}\right)$. Suy ra

$$\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_{n+1}} = \frac{1}{2008}\left(\frac{1}{x_1} - \frac{1}{x_{n+1}}\right).$$

Vì vậy $\lim\left(\dfrac{x_1}{x_2} + \dfrac{x_2}{x_3} + \dots + \dfrac{x_n}{x_{n+1}}\right) = \dfrac{1}{2008}$. $\square$

**Bài toán 3 (VMO 2009).** *Cho dãy số $(x_n)$ ($n = 1, 2, \dots$) xác định bởi $x_1 = \dfrac{1}{2}$ và $x_n = \dfrac{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}}{2}$, $n = 2, 3, \dots$. Chứng minh rằng dãy $(y_n)$ ($n = 1, 2, \dots$), với $y_n = \displaystyle\sum_{i=1}^{n}\frac{1}{x_i^2}$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Từ giả thiết ta thấy $x_n > 0, \forall n \ge 1$. Ta có

$$x_n - x_{n-1} = \frac{\sqrt{x_{n-1}^2 + 4x_{n-1}} - x_{n-1}}{2} = \frac{2x_{n-1}}{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}} > 0, \; \forall n \ge 2.$$

Do đó $(x_n)$ là dãy số tăng. Giả sử $\lim x_n = a$ suy ra $a > 0$ và $a = \dfrac{\sqrt{a^2 + 4a} + a}{2} \Leftrightarrow a = 0$ (vô lí). Vậy $\lim x_n = +\infty$.

Từ $x_n = \dfrac{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}}{2}, \forall n \ge 2 \Rightarrow x_n^2 = (x_n + 1)x_{n-1} \Rightarrow \dfrac{1}{x_n^2} = \dfrac{1}{x_{n-1}} - \dfrac{1}{x_n}, \forall n \ge 2$. Suy ra

$$y_n = \sum_{i=1}^{n}\frac{1}{x_i^2} = \frac{1}{x_1^2} + \left(\frac{1}{x_1} - \frac{1}{x_2}\right) + \dots + \left(\frac{1}{x_{n-1}} - \frac{1}{x_n}\right) = \frac{1}{x_1^2} + \frac{1}{x_1} - \frac{1}{x_n} = 6 - \frac{1}{x_n}, \; \forall n \ge 2.$$

Do đó $y_n < 6, \forall n \ge 1$ và dãy $(y_n)$ tăng. Vậy dãy $(y_n)$ có giới hạn hữu hạn và $\lim y_n = 6$. $\square$

**Bài toán 4 (T9/342 THTT).** *Cho dãy $(x_n)$ ($n = 1, 2, \dots$) xác định bởi $x_1 = 1$ và $x_{n+1} = \sqrt{x_n(x_n + 1)(x_n + 2)(x_n + 3) + 1}$, $n = 1, 2, \dots$. Đặt $y_n = \displaystyle\sum_{i=1}^{n}\frac{1}{x_i + 2}$, $n = 1, 2, \dots$. Tìm $\lim y_n$.*

**Lời giải.** Từ công thức xác định dãy suy ra $x_2 = 5$ và $x_n > 0, \forall n = 1, 2, \dots$. Biến đổi

$$x_{n+1} = \sqrt{(x_n^2 + 3x_n)(x_n^2 + 3x_n + 2) + 1} = x_n^2 + 3x_n + 1.$$

Bằng quy nạp ta chỉ ra được $x_n > 3^{n-1}, \forall n \ge 2$ nên $\lim x_n = +\infty$. Lại có

$$x_{n+1} + 1 = x_n^2 + 3x_n + 2 = (x_n + 1)(x_n + 2) \Rightarrow \frac{1}{x_{n+1} + 1} = \frac{1}{x_n + 1} - \frac{1}{x_n + 2} \Rightarrow \frac{1}{x_n + 2} = \frac{1}{x_n + 1} - \frac{1}{x_{n+1} + 1}.$$

Do đó

$$y_n = \sum_{i=1}^{n}\left(\frac{1}{x_i + 1} - \frac{1}{x_{i+1} + 1}\right) = \frac{1}{x_1 + 1} - \frac{1}{x_{n+1} + 1} = \frac{1}{2} - \frac{1}{x_{n+1} + 1} \to \frac{1}{2}$$

khi $n \to +\infty$. Vậy $\lim y_n = \dfrac{1}{2}$. $\square$

**Bài toán 5 (T11/372 THTT).** *Cho hàm số $f(x)$ xác định trên $[1; +\infty)$ và thỏa mãn hai điều kiện sau:*
i) $f(1) = \dfrac{1}{4 \cdot 2008}$;
ii) $f(x) + 2007(f(x))^2 = f(x + 1)$, $\forall x \in [1; +\infty)$.

*Tìm $\lim\left(\dfrac{f(1)}{f(2)} + \dfrac{f(2)}{f(3)} + \dots + \dfrac{f(n)}{f(n + 1)}\right)$.*

**Lời giải.** Ta viết điều kiện ii) dưới dạng

$$2007(f(x))^2 = f(x + 1) - f(x) \qquad (1)$$

hay

$$\frac{f(x)}{f(x + 1)} = \frac{1}{2007}\left(\frac{1}{f(x)} - \frac{1}{f(x + 1)}\right) \qquad (2)$$

Từ $(1)$ suy ra $f(x + 1) \ge f(x), \forall x \ge 1$. Từ $(2)$, lần lượt thay $x = 1, 2, \dots, n$ rồi lấy tổng, ta thu được

$$\frac{f(1)}{f(2)} + \frac{f(2)}{f(3)} + \dots + \frac{f(n)}{f(n + 1)} = \frac{1}{2007}\left(\frac{1}{f(1)} - \frac{1}{f(n + 1)}\right) = \frac{4 \cdot 2008}{2007} - \frac{1}{2007f(n + 1)} \qquad (3)$$

Dãy số $(f(n))$ tăng và do $f(1) = \dfrac{1}{4 \cdot 2008}$ nên là dãy số dương. Suy ra tồn tại giới hạn $\lim f(n + 1) = a$, $0 < a \le +\infty$. Nếu $a$ hữu hạn thì từ $(1)$ suy ra $2007a^2 = a - a = 0 \Rightarrow a = 0$ (vô lí). Vậy $\lim f(n + 1) = +\infty$.

Từ $(3)$ ta thu được $\lim\left(\dfrac{f(1)}{f(2)} + \dfrac{f(2)}{f(3)} + \dots + \dfrac{f(n)}{f(n + 1)}\right) = \dfrac{4 \cdot 2008}{2007}$. $\square$

### Bài tập

1. Cho dãy số $(x_n)$ xác định bởi $x_1 = 3$, $x_{n+1} = x_n^2 - 3x_n + 4$, $n = 1, 2, \dots$. Tìm $\lim\left(\dfrac{1}{x_1 - 1} + \dfrac{1}{x_2 - 1} + \dots + \dfrac{1}{x_n - 1}\right)$.
2. Cho dãy số $(x_n)$ xác định bởi $x_1 = 2$ và $x_{n+1} = \dfrac{1}{2}(x_n^2 + 1)$, $n = 1, 2, \dots$. Đặt $S_n = \displaystyle\sum_{k=1}^{n}\frac{1}{x_k + 1}$. Tìm phần nguyên $[S_{2008}]$ và tính $\lim S_n$.
3. Cho dãy số $(x_n)$ xác định bởi $x_1 = a > 1$ và $x_{k+1} = x_k^2$, $n = 1, 2, \dots$. Tìm $\lim\left(\dfrac{x_1}{x_2 - 1} + \dfrac{x_2}{x_3 - 1} + \dots + \dfrac{x_n}{x_{n+1} - 1}\right)$.
4. Cho dãy số $(x_n)$ xác định bởi $x_1 = \alpha > 1$ và $2003x_{n+1} = x_n^2 + 2002x_n$, $n \ge 1$. Tìm $\lim\displaystyle\sum_{i=1}^{n}\frac{x_i}{x_{i+1} - 1}$.
5. Cho dãy số $(x_n)$ thỏa mãn $x_1 = a > 1$ và $x_{n+1} = \dfrac{x_n^2 + x_n - 1}{x_n}$. Tìm $\lim\left(\dfrac{1}{x_1^2 - 1} + \dfrac{1}{x_2^2 - 1} + \dots + \dfrac{1}{x_n^2 - 1}\right)$.
6. Cho dãy số $(x_n)$ với $x_1 = 1$; $x_{n+1} = \dfrac{x_n^{24}}{24} + x_n$, $n \in \mathbb{N}^*$. Tìm giới hạn của dãy số $(u_n)$ với $u_n = \dfrac{x_1^{23}}{x_2} + \dfrac{x_2^{23}}{x_3} + \dots + \dfrac{x_n^{23}}{x_{n+1}}$.
7. Cho dãy số $(a_n)$ xác định bởi $a_1 = 1$ và $a_{n+1} = 1 + a_n a_{n-1} \dots a_2 a_1$, $n = 1, 2, \dots$. Tìm $\lim\displaystyle\sum_{i=1}^{n}\frac{1}{a_i}$.
8. Cho dãy số thực $(a_n)$ xác định bởi $a_1 = 1$ và $a_{n+1} = a_n + \dfrac{1}{a_n}$, $n \ge 1$. Chứng minh rằng $\lim\dfrac{a_n}{\sqrt{n}} = \sqrt{2}$.
9. Cho dãy số $(u_n)$ xác định bởi $\begin{cases} u_1 = 8 \\ u_{n+1} = \dfrac{1}{3}(u_n^2 - 7u_n + 25), \; n = 1, 2, \dots \end{cases}$ Đặt $v_n = \displaystyle\sum_{k=1}^{n}\frac{1}{u_k - 2}$. Tìm $\lim v_n$.
10. Cho dãy số $(u_n)$ thỏa mãn $\begin{cases} u_1 = 2009 \\ u_{n+1} = u_n(\sqrt{u_n} + 1)^2, \; n = 1, 2, \dots \end{cases}$ Tìm $\lim\displaystyle\sum_{i=1}^{n}\frac{1}{\sqrt{u_i} + 1}$.
11. Cho dãy số $(u_n)$ được xác định bởi $\begin{cases} u_1 = 2009 \\ u_{n+1} = \dfrac{2009u_n(1 + u_n^2)}{2009u_n^2 - u_n + 2009}. \end{cases}$ Tìm $\lim\dfrac{1}{n}\left(\displaystyle\sum_{i=1}^{n}\frac{u_i^2}{1 + u_i^2}\right)$.
12. Cho dãy số $(x_n)$ xác định bởi $x_1 = 2$; $x_{n+1} = \dfrac{x_n^4 - x_n + 1}{x_n^3 - x_n + 1}$, $n = 1, 2, \dots$. Chứng minh rằng dãy số $(y_n)$ xác định bởi $y_n = \displaystyle\sum_{k=1}^{n}\frac{1}{x_k^3}$ có giới hạn và tìm $\lim y_n$.
