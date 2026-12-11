---
layout: thtt_article
title: "Sơ lược lý thuyết chia hết đối với các đa thức"
slug: "05-so-luoc-ly-thuyet-chia-het-doi-voi-cac-da-thuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quốc Hán"
issue: 111
month: "11–12"
year: 1979
magazine_pages: "11–12"
lang: vi
permalink: /thtt/111/05-so-luoc-ly-thuyet-chia-het-doi-voi-cac-da-thuc/
---

Trên báo *Toán học và Tuổi trẻ* cũng như trong các kỳ thi giỏi toán có nhiều bài toán liên quan đến vấn đề chia hết của các đa thức. Vì có nhiều bạn học sinh phổ thông chưa được biết đến, nên trong bài này sẽ giới thiệu vài nét về vấn đề đó.

Giả sử $f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ với các hệ số $a_i$ ($i = 0, 1, \dots, n$) là các số hữu tỷ ($a_n \neq 0$). Khi đó $n$ được gọi là *bậc* của đa thức $f(x)$ và được ký hiệu là $\deg f(x)$. Người ta đã chứng minh được rằng nếu $f(x)$ và $g(x)$ là hai đa thức với hệ số hữu tỷ thì tồn tại duy nhất hai đa thức $q(x)$ và $r(x)$ với hệ số hữu tỷ sao cho $f(x) = g(x)\cdot q(x) + r(x)$, trong đó hoặc $r(x) = 0$ hoặc $\deg r(x) < \deg g(x)$. Nếu $r(x) = 0$ thì người ta nói rằng $f(x)$ chia hết cho $g(x)$.

Từ định nghĩa ta suy ra:

1. Nếu $f(x)$ chia hết $g(x)$ mà $\deg f(x) < \deg g(x)$ thì $f(x) = 0$.
2. Lý thuyết về chia hết của các số nguyên có thể mở rộng cho lý thuyết chia hết của các đa thức. (Chẳng hạn: nếu $f(x)$ và $g(x)$ chia hết cho $p(x)$ thì $f(x) \pm g(x)$ chia hết cho $p(x)$...).

Sau đây, nêu thêm một số định lý quan trọng đặc trưng về lý thuyết chia hết của đa thức.

**Mệnh đề 1 (định lý Bơdu).** *Điều kiện ắt có và đủ để đa thức $f(x)$ chia hết cho $x - a$ là $f(a) = 0$.*

*Chứng minh.* Giả sử $f(x) = (x - a)\cdot g(x) + b$ (vì $\deg(x - a) = 1$) thế thì $f(a) = 0 \Leftrightarrow b = 0$, nên $f(a) = 0 \Leftrightarrow f(x) \mathrel{\vdots} (x - a)$.

**Mệnh đề 2.** *Điều kiện ắt có và đủ để đa thức $f(x)$ chia hết cho đa thức $g(x)$ (không có nghiệm bội) là: với mọi $a$ sao cho $g(a) = 0$ ta đều có $f(a) = 0$.*

Ta công nhận mệnh đề này, vì chứng minh nó phải dùng đến số phức.

**Ví dụ 1.** *Tìm điều kiện ắt có và đủ để cho $x^n - a^n$ chia hết cho $x^k - a^k$, với $n$ và $k$ là các số tự nhiên ($n \ge k$).*

*Giải.* Ta có $n = kq + r$ với $q \ge 1$, $0 \le r < k$ và:

$$x^n - a^n = x^{kq+r} - a^{kq+r} = x^r(x^{kq} - a^{kq}) + a^{kq}(x^r - a^r)$$

chia hết cho $x^k - a^k$ khi và chỉ khi $x^r - a^r$ chia hết cho $x^k - a^k$ (vì $x^{kq} - a^{kq} = (x^k)^q - (a^k)^q$ chia hết cho $x^k - a^k$), mà $\deg(x^r - a^r) < \deg(x^k - a^k)$ nên $x^r - a^r = 0$ với mọi $x \Leftrightarrow r = 0$.

*Kết luận:* $(x^n - a^n)$ chia hết cho $x^k - a^k$ khi và chỉ khi $n$ chia hết cho $k$.

**Ví dụ 2.** *Tìm điều kiện ắt có và đủ để $x^m + x^n + 1$ chia hết cho $x^2 + x + 1$.*

*Chỉ dẫn:* $x^2 + x + 1 = 0 \Rightarrow x^3 = 1$.

Do đó $x^m + x^n + 1 \equiv 0 \Leftrightarrow m \equiv 2 \pmod{3},\; n \equiv 1 \pmod{3}$, ở đây vai trò $m$ và $n$ có thể đánh đổi cho nhau.

---

Đạo hàm của đa thức $f(x)$ được định nghĩa (và ký hiệu) hoàn toàn như định nghĩa (và ký hiệu) của đạo hàm hàm số $f(x)$. Định lý sau đây có ích trong nhiều ứng dụng:

**Mệnh đề 3.** *Điều kiện ắt có và đủ để đa thức $f(x)$ chia hết cho đa thức $(x - a)^k$ là $f(a), f'(a), \dots, f^{(k-1)}(a)$ bằng $0$.*

*Chứng minh.* Điều kiện ắt có là dễ thấy. Ta chứng minh điều kiện đủ: Giả sử

$$f(x) = (x - a)^k\cdot g(x) + r(x)$$

với $r(x) = b_{k-1}x^{k-1} + \dots + b_1 x + b_0$. Ta có:

$$\begin{aligned}
f'(x) &= k(x - a)^{k-1}\cdot g(x) + (x - a)^k g'(x) + r'(x) \\
&= (x - a)^{k-1}\cdot g_1(x) + r'(x), \dots \\
f^{(k-1)}(x) &= (x - a)\cdot g_{k-1}(x) + r^{(k-1)}(x).
\end{aligned}$$

(Các qui tắc lấy đạo hàm vẫn đúng, ta khỏi chứng minh).

Vì $f^{(k-1)}(a) = 0$ nên $r^{(k-1)}(a) = 0 \Rightarrow b_{k-1} = 0$. Tương tự, từ $f^{(k-2)}(a) = 0, \dots, f(a) = 0 \Rightarrow r(x) = 0 \Rightarrow f(x)$ chia hết cho $(x - a)^k$.

**Bài tập 1.** Chứng minh điều kiện ắt có và đủ để $f(x)$ chia hết cho $(x - a)^k$ mà không chia hết cho $(x - a)^{k+1}$ là $f(a) = 0, f'(a) = 0, \dots, f^{(k-1)}(a) = 0$ nhưng $f^{(k)}(a) \neq 0$.

**Ví dụ 3.** *Tìm $a$ và $b$ để cho $f(x) = 2x^4 + ax^3 + bx^2 + ax - b$ chia hết cho $(x - 1)^2$. Chứng minh rằng khi đó $f(x)$ không chia hết cho $(x - 1)^3$.*

*Giải.* Ta có:

$$\begin{aligned}
f(1) &= 2 + 2a = 0 \Rightarrow a = -1, \\
f'(1) &= 8 + 3a + 2b + a = 0 \Rightarrow b = -2.
\end{aligned}$$

Vậy $a = -1, b = -2$. Khi đó $f''(1) = 24 - 6 - 4 = 14 \neq 0$, nên $f(x)$ không chia hết cho $(x - 1)^3$.

---

Bây giờ, các bạn dùng những kiến thức trên để giải các bài tập sau đây:

1. Tìm điều kiện ắt có và đủ để $x^n + 1$ chia hết cho $x^k + 1$.
2. Chứng minh rằng $x^{9999} + x^{8888} + \dots + x^{1111} + 1$ chia hết cho $x^9 + x^8 + x^7 + \dots + x + 1$.
3. Tìm điều kiện để $x^m + x^n + x^p$ chia hết cho $x^4 + x^2 + 1$. Khi đó $x^m + x^n + x^p$ có chia hết cho $(x^2 - x + 1)^2$ không?
4. Chứng minh rằng với mọi số tự nhiên $x$ ta đều có: $1 + x^{10} + x^{1969}$ và $1 + x^{16} + x^{1979}$ là nguyên tố cùng nhau.
5. Tồn tại hay không số nguyên tố $p$ để $x^2 + px + p^2$ chia hết cho $3$ với mọi $x$?
