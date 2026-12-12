---
layout: thtt_article
title: "Dãy số dưới cộng tính"
slug: 11-day-so-duoi-cong-tinh
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Kiều Đình Minh, Hoàng Bảo Lâm, Nguyễn Đăng Khoa (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 503
month: "05"
year: 2019
magazine_pages: "39–42"
pages: [41, 42, 43, 44]
lang: vi
permalink: /thtt/503/11-day-so-duoi-cong-tinh/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tiêu đề mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

## I. Định nghĩa và tính chất

### 1. Định nghĩa
Dãy số $(x_n)_{n \ge 1}$ được gọi là **dãy số dưới cộng tính** nếu $x_{m+n} \le x_m + x_n,\; \forall m, n \in \mathbb{N}^*$. Ngược lại, nếu $x_{m+n} \ge x_m + x_n$ thì $(x_n)$ gọi là **dãy số siêu cộng tính**. Nếu $x_{m+n} \le x_m + x_n + c$ với hằng số $c$ thì dãy $(x_n + c)$ là dãy dưới cộng tính. Thí dụ: $x_n = \sqrt{n}$ là dãy dưới cộng tính, $x_n = n^2$ là dãy siêu cộng tính.

### 2. Tính chất

- **Tính chất 1.** Với mọi dãy dưới cộng tính $(x_n)_{n \ge 1}$:
  $$x_n \le k x_m + x_{n - km}, \quad \forall k < \frac{n}{m} \; (m, n, k \in \mathbb{N}^*). \quad (1)$$
  *(Chứng minh bằng quy nạp theo $k$.)*

- **Tính chất 2.** Với mọi $n \ge m$ ($m, n \in \mathbb{N}^*$):
  $$x_n \le m x_1 + \left(\frac{n}{m} - 1\right)x_m. \quad (2)$$
  *(Viết $n = mk + r$, chứng minh $mx_{km+r} \le m^2 x_1 + ((k-1)m + r)x_m$ bằng quy nạp theo $k$.)*

- **Tính chất 3.** Nếu $m \ge n$ thì
  $$x_1 + x_2 + \dots + x_n \ge \frac{n(n + 1)}{2m} x_m. \quad (3)$$
  *(Với $m = n$, cộng $x_k + x_{n-k} \ge x_n$ thu được $x_1 + \dots + x_n \ge \dfrac{n + 1}{2}x_n$. Đặt $y_j = \dfrac{x_1 + \dots + x_j}{1 + \dots + j}$ ta có $y_n \ge y_{n+1} \ge \dots \ge y_m \ge \dfrac{x_m}{m}$.)*

- **Tính chất 4.** Với mọi $n \in \mathbb{N}^*$:
  $$x_1 + \frac{x_2}{2} + \frac{x_3}{3} + \dots + \frac{x_n}{n} \ge x_n. \quad (4)$$
  *(Chứng minh bằng quy nạp theo $n$ hoặc khai triển Abel từ Tính chất 3.)*

- **Tính chất 5 (Bổ đề Fekete).** Cho dãy dưới cộng tính $(x_n)_{n \ge 1}$ không âm, khi đó tồn tại giới hạn $\lim_{n \to +\infty} \dfrac{x_n}{n}$ và giới hạn đó bằng $\inf_{n \ge 1} \dfrac{x_n}{n}$.
  *(Đặt $L = \inf \dfrac{x_n}{n}$. Với $\varepsilon > 0$, chọn $n$ sao cho $x_n < n(L + \varepsilon)$, đặt $c = \max_{1 \le i < n} x_i$. Với $m = qn + r \ge n$, ta có $\dfrac{x_m}{m} \le \dfrac{qx_n}{m} + \dfrac{c}{m} < \dfrac{qn(L + \varepsilon)}{m} + \dfrac{c}{m} \to L + \varepsilon$ khi $m \to +\infty$.)*

## II. Một số thí dụ

**Thí dụ 1.** *Cho $a_1, \dots, a_n \in \mathbb{R}$ thỏa mãn $a_{i+j} \le a_i + a_j$ ($\forall i, j \ge 1, i + j \le n$). Chứng minh rằng*

$$a_1 + \frac{a_2}{2^2} + \frac{a_3}{3^2} + \dots + \frac{a_n}{n^2} \ge \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right)\frac{a_n}{n}.$$

**Lời giải.** Đặt $t = \min_{1 \le k \le n} \dfrac{a_k}{k} = \dfrac{a_l}{l}$ và $b_i = a_i - ti \ge 0$ ($b_l = 0$). Quy nạp theo $n$: nếu $l = n$ thì $b_n = 0$ hiển nhiên đúng; nếu $l \neq n$ dùng giả thiết quy nạp tới $n - l$ và tính chất dãy $u_n = \dfrac{1}{n}\sum_{i=1}^n \dfrac{1}{i}$ giảm.

**Thí dụ 2.** *Giả sử dãy các số nguyên không âm $a_1, \dots, a_{1997}$ thỏa mãn $a_i + a_j \le a_{i+j} \le a_i + a_j + 1$ ($\forall i + j \le 1997$). Chứng minh tồn tại $x \in \mathbb{R}$ sao cho $a_n = [nx]$ với mọi $1 \le n \le 1997$.*

**Lời giải.** Cần chỉ ra các đoạn $\left[\dfrac{a_n}{n}; \dfrac{a_n + 1}{n}\right]$ có điểm chung, tức $\dfrac{a_n + 1}{n} \ge \dfrac{a_m}{m}$ với mọi $m, n$. Chứng minh bằng quy nạp theo $m + n$ (dùng phép chia có dư giữa $m$ và $n$).

**Thí dụ 3.** *Cho dãy nguyên dương $(u_n)$ thỏa mãn $0 \le u_{m+n} - u_m - u_n \le 2$ ($\forall m, n \ge 1$). Chứng minh tồn tại hai số thực dương $a_1, a_2$ sao cho $[a_1 n] + [a_2 n] - 1 \le u_n \le [a_1 n] + [a_2 n] + 1,\; \forall n \le 2017$.*

**Lời giải.** Quy nạp chứng minh $mu_n < n(u_m + 2)$. Đặt $K = \max_{1 \le n \le 2017}\left(\dfrac{u_n}{n} - 1\right)$ và $L = \min_{1 \le n \le 2017}\left(\dfrac{u_n + 2}{n} - 1\right)$, ta có $0 \le K < L$. Chọn $a_1 = 1,\; a_2 \in (K; L)$ là thỏa mãn.

**Thí dụ 4.** *Dãy thực $(x_n)$ thỏa mãn $|x_{m+n} - x_m - x_n| \le 1$ ($\forall m, n \ge 1$). Chứng minh $\left|\dfrac{x_m}{m} - \dfrac{x_n}{n}\right| < \dfrac{1}{m} + \dfrac{1}{n}$.*

**Lời giải.** Quy nạp chứng minh $|x_{mn} - n x_m| < n$, suy ra $|m x_n - n x_m| \le |x_{mn} - m x_n| + |x_{mn} - n x_m| < m + n$, chia cho $mn$ được điều phải chứng minh.

**Thí dụ 5.** *Cho $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $|f(x + y) - f(x) - f(y)| \le 1$. Chứng minh tồn tại hàm cộng tính $g: \mathbb{R} \to \mathbb{R}$ thỏa mãn $|f(x) - g(x)| \le 1,\; \forall x \in \mathbb{R}$.*

**Lời giải.** Theo Thí dụ 4, với mỗi $x$ cố định, dãy $\dfrac{f(nx)}{n}$ là dãy Cauchy nên hội tụ về $g(x) = \lim_{n \to +\infty} \dfrac{f(nx)}{n}$. Cho $n \to +\infty$ trong các bất đẳng thức giả thiết suy ra $g(x + y) = g(x) + g(y)$ và $|f(x) - g(x)| \le 1$.

## Bài tập tự luyện

1. Cho $C > 1$ và dãy dương $(a_n)$ có $a_1 = 1, a_2 = 2$, $a_{mn} = a_m a_n$ và $a_{m+n} \le C(a_n + a_m)$. Chứng minh $a_n = n,\; \forall n \ge 1$.
2. Cho $c > 2$, $(a_n)$ không âm thỏa $a_{m+n} \le 2a_m + 2a_n$ và $a_{2^k} \le \dfrac{1}{(k + 1)^c}$. Chứng minh $(a_n)$ bị chặn.
3. Dãy thực $(x_n)$ thỏa $|x_{m+n} - x_m - x_n| < \dfrac{1}{m + n}$. Chứng minh $(x_n)$ là cấp số cộng.
4. Dãy thực $(a_n)$ thỏa $a_m + a_n - 1 < a_{m+n} < a_m + a_n + 1$. Chứng minh tồn tại giới hạn hữu hạn $\omega = \lim_{n \to +\infty}\dfrac{a_n}{n}$ và $\omega n - 1 < a_n < \omega n + 1$.
5. Cho dãy $(u_n)$ với $u_n \ge 1$ và $u_{m+n} \le u_m u_n$; đặt $v_n = \dfrac{\ln u_n}{n}$. Chứng minh $(v_n)$ hội tụ về $\inf_{n \in \mathbb{N}^*} v_n$.
