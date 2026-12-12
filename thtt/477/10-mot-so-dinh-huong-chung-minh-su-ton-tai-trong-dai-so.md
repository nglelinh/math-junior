---
layout: thtt_article
title: "Một số định hướng chứng minh sự tồn tại trong đại số"
slug: 10-mot-so-dinh-huong-chung-minh-su-ton-tai-trong-dai-so
section: "Phương pháp giải toán"
author: "Trần Quốc Luật (GV THPT chuyên Hà Tĩnh)"
issue: 477
month: "03"
year: 2017
magazine_pages: "28–31"
pages: [30, 31, 32, 33]
lang: vi
permalink: /thtt/477/10-mot-so-dinh-huong-chung-minh-su-ton-tai-trong-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết trình bày một số định hướng phân tích, xây dựng và phản biện để chứng minh sự tồn tại trong các bài toán đại số Olympic.

### Thí dụ 1
Cho trước số nguyên dương $k$. Tìm giá trị nhỏ nhất của số nguyên dương $n$ sao cho tồn tại $n$ số thực thuộc khoảng $(-1, 1)$ thỏa mãn $a_1 + \dots + a_n = 0$ và $a_1^2 + \dots + a_n^2 = k$.

**Lời giải.** Gọi $f(k)$ là giá trị $n$ nhỏ nhất cần tìm. Do $a_i \in (-1, 1)$ nên $0 \le a_i^2 < 1$ và $n > a_1^2 + \dots + a_n^2 = k \Rightarrow f(k) > k$.

- Nếu $k = 2l + 1$ lẻ: chọn $x_i = (-1)^{i+1}\sqrt{\dfrac{2l + 1}{2l + 2}}$ ($i = 1, \dots, 2l + 2$) thỏa mãn, nên $f(2l + 1) = 2l + 2$.
- Nếu $k = 2l$ chẵn: giả sử $f(2l) = 2l + 1$ và không mất tính tổng quát $a_1, \dots, a_{l+1} \ge 0$. Khi đó:
  $$a_1^2 + \dots + a_{2l+1}^2 \le a_1 + \dots + a_{l+1} + a_{l+2}^2 + \dots + a_{2l+1}^2 = \sum_{i=l+2}^{2l+1}(a_i^2 - a_i) < 2l,$$
  mâu thuẫn vì $t^2 - t < 2$ với mọi $|t| < 1$. Chọn $x_i = (-1)^{i+1}\sqrt{\dfrac{l}{l+1}}$ ($i = 1, \dots, 2l + 2$) thỏa mãn, nên $f(2l) = 2l + 2$.

Vậy giá trị nhỏ nhất của $n$ là $2\left\lfloor \dfrac{k + 2}{2} \right\rfloor$.

### Thí dụ 2 (VNTST 2015)
Tìm số nguyên dương $n$ nhỏ nhất sao cho tồn tại $n$ số thực thỏa mãn đồng thời:
i) Tổng của $n$ số đó dương;
ii) Tổng lập phương của $n$ số đó âm;
iii) Tổng lũy thừa bậc 5 của $n$ số đó dương.

**Lời giải.**
- Với $n = 3$: giả sử $a \ge b \ge c$ ($a > 0 > c$). Nếu $b > 0$, đặt $x = -\frac{a}{c}, y = -\frac{b}{c} \in (0, 1)$, có $x^5 + y^5 < x^3 + y^3 < 1$, vô lý. Nếu $c < b < 0$, đặt $x = -\frac{b}{a}, y = -\frac{c}{a} \in (0, 1)$, có $x^3 + y^3 < x + y < 1$, vô lý.
- Với $n = 4$: chỉ cần xét $a > b > 0 > c > d$. Đặt $x = -\frac{a}{d} > y = -\frac{b}{d} > 0,\ z = \frac{c}{d} \in (0, 1)$ và $t = x + y > z + 1$. Từ $x^3 + y^3 < z^3 + 1$ suy ra $xy > \dfrac{t^3 - z^3 - 1}{3t} > 0$ và $x^2 + y^2 < \dfrac{t^3 + 2z^3 + 2}{3t}$. Do đó:
  $$x^5 + y^5 = (x^3 + y^3)(x^2 + y^2) - x^2y^2(x + y) < (z^3 + 1)\frac{t^3 + 2z^3 + 2}{3t} - \frac{(t^3 - z^3 - 1)^2}{9t} < 1 + z^5,$$
  vì $f(t) = t^6 - 5(z^3 + 1)t^3 + 9(z^5 + 1)t - 5(z^3 + 1)^2 > 0\ \forall t > z + 1$ (do $f(z + 1) = 0,\ f'(z + 1) = 45z^2(z + 1) > 0,\ f''(t) = 30t(t^3 - z^3 - 1) > 0$), mâu thuẫn.
- Với $n = 5$: chọn $a_1 = a_2 = x,\ a_3 = a_4 = y,\ a_5 = 2z$, đưa về $x + y = 1 - z,\ x^3 + y^3 = -1 - 4z^3,\ x^5 + y^5 = 1 - 16z^5$. Khử $x, y$ được $t(z) = 9z^6 - 18z^5 - 9z^4 - 9z^3 + 6z^2 - 6z + 2 = 0$; vì $t(1) < 0$ nên có nghiệm $z > 1$.

Vậy $n_{\min} = 5$.

### Thí dụ 3 (VNTST 2016)
Cho các số thực phân biệt $\alpha_1, \alpha_2, \dots, \alpha_{16}$. Với mỗi đa thức $P(x)$, đặt $V(P(x)) = \sum_{i=1}^{16} P(\alpha_i)$. Chứng minh tồn tại duy nhất đa thức monic $Q(x)$ bậc 8 thỏa mãn:
i) $V(Q(x)P(x)) = 0$ với mọi đa thức $P(x)$ có bậc bé hơn 8;
ii) $Q(x)$ có 8 nghiệm thực (tính cả bội).

**Hướng dẫn.**
- **Tính duy nhất:** Nếu $Q_1, Q_2$ thỏa mãn thì $H = Q_1 - Q_2$ ($\deg H < 8$) thỏa $V(H^2) = 0 \Rightarrow H(\alpha_i) = 0\ \forall i \Rightarrow H \equiv 0$.
- **Xây dựng truy hồi (với $m = 16$):** Xây dựng dãy đa thức trực giao $Q_n(x)$ bậc $n$:
  - $Q_1(x) = x - \dfrac{1}{m}\sum_{i=1}^m \alpha_i$;
  - $Q_2(x) = x^2 + q_1x + q_0$ duy nhất từ $V(Q_2) = V(xQ_2) = 0$, với $\Delta = q_1^2 - 4q_0 = \dfrac{1}{m}\sum (q_1 + 2\alpha_i)^2 > 0$;
  - Truy hồi $Q_{k+1}(x) = (x + a)Q_k(x) + bQ_{k-1}(x)$ sao cho $V(x^j Q_{k+1}) = 0$ ($j = 0, \dots, k$). Với $k = 2$:
    $$b = -\frac{\sum \alpha_i^2 Q_2(\alpha_i)}{\sum \alpha_i Q_1(\alpha_i)}, \qquad a = -\frac{b\sum \alpha_i^2 Q_1(\alpha_i) + \sum \alpha_i^3 Q_2(\alpha_i)}{\sum \alpha_i^2 Q_2(\alpha_i)}.$$
- **Nghiệm thực:** Từ $V(Q_n) = 0$ suy ra $Q_n$ đổi dấu trên $\{\alpha_i\}$ nên có ít nhất một nghiệm thực; tách nhân tử tuyến tính và tiếp tục dùng tính trực giao suy ra $Q_n$ có đủ $n$ nghiệm thực phân biệt.

### Thí dụ 4
Tìm số nguyên dương $n$ nhỏ nhất để tồn tại đa thức bậc $2n$ có ít nhất một nghiệm thực và mọi hệ số đều thuộc đoạn $[2017; 2018]$.

**Lời giải.** Với $n = 2017$ tồn tại đa thức thỏa mãn (nghiệm $-1$). Giả sử tồn tại $P(x)$ bậc $2n_0$ với $n_0 < 2017$, khi đó $T(x) = P(-x)$ có nghiệm dương $x_0$. Đặt $Q(x) = 2017x^{2n_0} - 2018x^{2n_0 - 1} + \dots + 2017$, ta có $T(x) \ge Q(x)\ \forall x > 0$ và
$$\frac{x^{2n_0} + x^{2n_0 - 2} + \dots + 1}{x^{2n_0 - 1} + x^{2n_0 - 3} + \dots + x} \ge \frac{n_0 + 1}{n_0} > \frac{2018}{2017},\quad \forall x > 0.$$
Suy ra $T(x_0) \ge Q(x_0) > 0$, vô lý. Vậy $n_{\min} = 2017$.

### Thí dụ 5
Cho dãy đa thức hệ số thực $\{P_n(x)\}_{n \ge 1}$ thỏa mãn $P_n(2\cos x) = 2^n\cos nx\ (\forall x \in \mathbb{R})$. Tìm số $k$ nhỏ nhất sao cho:
$$\frac{\sqrt[2018]{P_{2018}(x)} - 2}{x - 2} \le k,\quad \forall x \neq 2.$$

**Lời giải.** Từ hệ thức truy hồi $P_n(x) = 2xP_{n-1}(x) - 4P_{n-2}(x)$ suy ra $P_n(x) = \dfrac{(x + \sqrt{x^2 - 4})^n + (x - \sqrt{x^2 - 4})^n}{2}$. Đặt $a = \dfrac{x - \sqrt{x^2 - 4}}{2}$ và $2t = \sqrt[n]{P_n(x)} = 2\sqrt[n]{\dfrac{a^n + a^{-n}}{2}}$. Bằng BĐT trung bình lũy thừa chứng minh được với $n = 2m$:
$$na^{n-1}(t^{n-1} + \dots + t + 1) \ge (a^{n-1} + \dots + a + 1)^2 \Rightarrow \frac{\sqrt[n]{P_n(x)} - 2}{x - 2} < n.$$
Mặt khác theo L'Hôpital $\lim_{a \to 1} f(a) = 2018$. Vậy $k_{\min} = 2018$.

### Thí dụ 6 (VMO 2016)
Chứng minh tồn tại vô số số nguyên dương $n$ sao cho phần lẻ của $\ln\left[(2n^2 + 1)(n^2 + n + 1)\right]$ không vượt quá $\dfrac{1}{2016}$.

**Lời giải.** Đặt $x_n = \ln[(2n^2 + 1)(n^2 + n + 1)]$. Ta có $x_n \notin \mathbb{Z}$, $\lim_{n \to \infty} x_n = +\infty$ và $\lim_{n \to \infty}(x_{n+1} - x_n) = 0$. Do đó với mọi $\varepsilon > 0$, khi $n$ đủ lớn thì $0 < x_{n+1} - x_n < \varepsilon$, đồng thời tồn tại vô số $n$ để có một số nguyên $K$ nằm giữa $x_n$ và $x_{n+1}$, suy ra $\{x_{n+1}\} = x_{n+1} - K < x_{n+1} - x_n < \varepsilon$. Chọn $\varepsilon = \dfrac{1}{2016}$ có đpcm.

## Bài tập tự luyện

1. Tìm giá trị lớn nhất của số nguyên dương $n$ sao cho tồn tại $n$ tam thức bậc hai đơn khởi khác nhau từng đôi một mà tổng của hai tam thức bất kỳ có đúng một nghiệm.
2. Cho $n$ số dương $0 < x_1 \le x_2 \le \dots \le x_n < 2$ có tổng bằng 3. Chứng minh tồn tại $k \in \{1, \dots, n - 1\}$ sao cho $1 \le x_1 + \dots + x_k \le 2$.
3. Chứng minh tồn tại vô hạn cách viết mỗi số nguyên $n$ dưới dạng $n = \pm 1^2 \pm 2^2 \pm \dots \pm k^2$ với $k \in \mathbb{N}^*$.
4. Tìm tất cả các số nguyên dương $n$ sao cho trong $n$ số thực dương $a_1, \dots, a_n$ thỏa $2\max(a_i) \le n\min(a_i)$ luôn tồn tại ba số là độ dài ba cạnh của một tam giác nhọn.
5. Tìm tất cả các số nguyên dương $n$ sao cho tồn tại đa thức hệ số nguyên $P(x)$ bậc $n$ hệ số đầu dương thỏa $\dfrac{4x^2 P^2(x) + P(x)}{x^2 - 1}$ là bình phương của một đa thức hệ số nguyên.
6. Cho đa thức thực khác hằng $f(x)$. Chứng minh với mọi $c > 0$, tồn tại $n_0 \in \mathbb{N}^*$ sao cho mọi đa thức thực monic $P(x)$ bậc $k \ge n_0$ đều có không quá $k$ số nguyên $x$ thỏa $|f(P(x))| \le c$.
7. Với tập hữu hạn bị chặn $M \subset \mathbb{R}$ ($M \neq \varnothing$), xét bao lồi $\operatorname{conv}(M)$. Chứng minh $\forall x \in \operatorname{conv}(M), \forall \varepsilon > 0$, tồn tại $x_1, \dots, x_k \in M$ sao cho $\left|\dfrac{1}{k}\sum_{i=1}^k x_i - x\right| < \varepsilon$.
