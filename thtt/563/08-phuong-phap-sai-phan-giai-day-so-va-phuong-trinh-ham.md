---
layout: thtt_article
title: "Sử dụng phương pháp sai phân để giải một số bài toán về dãy số và phương trình hàm"
slug: "08-phuong-phap-sai-phan-giai-day-so-va-phuong-trinh-ham"
section: "Phương pháp giải toán"
author: "Lê Hồ Quý (Trường THPT Duy Tân, Kon Tum), Nguyễn Ngọc Duyệt (Trường THPT Lê Lợi, Kon Tum), Phạm Bình Nguyên (Trường THPT Kon Tum, Kon Tum)"
issue: 563
month: 5
year: 2024
magazine_pages: "35–39"
pages: "35–39"
lang: vi
permalink: /thtt/563/08-phuong-phap-sai-phan-giai-day-so-va-phuong-trinh-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Phương pháp giải các bài toán về dãy số, phương trình hàm rất đa dạng như chính yêu cầu của chúng. Trong bài viết này, chúng ta sẽ dùng phương pháp sai phân để giải một số bài toán về dãy số, phương trình hàm.

### 1. Các bài toán đối với dãy số và giới hạn

#### 1.1. Bài toán tìm số hạng tổng quát của một dãy số

**Công thức truy hồi là một biểu thức tuyến tính.** Ta xét trường hợp hệ thức truy hồi đã cho là hệ thức tuyến tính
$$a_0 x_{n+k} + a_1 x_{n+k-1} + \dots + a_k x_n = f(n),$$
với $a_0, a_1, \dots, a_k$ ($a_0 \neq 0, a_k \neq 0$) là các hằng số thì bài toán có thể được xem như một phương trình sai phân tuyến tính.

**Thí dụ 1 (Anh 1980).** *Tìm tất cả các dãy số $(a_n)$ thỏa mãn $a_{n+1} = 2^n - 3a_n$ và $(a_n)$ là một dãy số tăng.*

**Lời giải.** Xét phương trình sai phân $a_{n+1} = 2^n - 3a_n$ (1). Đặt $a_n = u_n \cdot 2^n$. Thay vào (1), ta được:
$$u_{n+1} \cdot 2^{n+1} = -3u_n \cdot 2^n + 2^n \Leftrightarrow u_{n+1} = -\frac{3}{2}u_n + \frac{1}{2} \quad (2).$$
Phương trình này có nghiệm tổng quát là $u_n = C\left(-\dfrac{3}{2}\right)^n + \dfrac{1}{5} \Leftrightarrow a_n = C(-3)^n + \dfrac{1}{5}\cdot 2^n$.

Vì dãy $(a_n)$ tăng nên $a_{n+1} > a_n$. Do đó:
$$-3C(-3)^n + \frac{2}{5}\cdot 2^n > C(-3)^n + \frac{1}{5}\cdot 2^n, \quad \forall n \in \mathbb{N} \Rightarrow 4C(-3)^n < \frac{1}{5}\cdot 2^n \quad (3).$$
- Với $C > 0$: $(3) \Leftrightarrow \dfrac{1}{20C} > \left(-\dfrac{3}{2}\right)^n, \forall n \in \mathbb{N}$ (vô lý vì khi $n$ chẵn, $\left(-\dfrac{3}{2}\right)^n \to +\infty$).
- Với $C < 0$: $(3) \Leftrightarrow \dfrac{1}{20C} < \left(-\dfrac{3}{2}\right)^n, \forall n \in \mathbb{N}$ (vô lý vì khi $n$ lẻ, $\left(-\dfrac{3}{2}\right)^n \to -\infty$).
- Với $C = 0$: $a_n = \dfrac{1}{5}\cdot 2^n$ là dãy số tăng.

Vậy dãy số cần tìm là $a_n = \dfrac{1}{5}\cdot 2^n$.

**Công thức truy hồi là biểu thức tuyến tính với hệ số biến thiên.**

**Thí dụ 2.** *Tìm $u_n$, biết rằng $u_1 = 0,\ u_{n+1} = \dfrac{n(n+1)}{(n+2)(n+3)}(u_n + 1),\ n \in \mathbb{N}^*$.*

**Lời giải.** Từ giả thiết, ta suy ra:
$$u_{n+1} = \frac{n(n+1)^2(n+2)}{(n+1)(n+2)^2(n+3)}(u_n + 1) \Rightarrow (n+1)(n+2)^2(n+3)u_{n+1} = n(n+1)^2(n+2)u_n + n(n+1)^2(n+2).$$
Đặt $n(n+1)^2(n+2)u_n = x_n,\ n(n+1)^2(n+2) = f_n$, ta được phương trình $x_{n+1} - x_n = f_n,\ x_1 = 0$. Giải phương trình này ta được:
$$x_n = \frac{(n - 1)n(n + 1)(n + 2)(2n + 1)}{10} \Rightarrow u_n = \frac{(n - 1)(2n + 1)}{10(n + 1)}.$$

**Công thức truy hồi dạng phân tuyến tính với hệ số hằng.**

**Thí dụ 3.** *Tìm dãy số $(x_n)$ thỏa mãn các điều kiện: $x_1 = a > 0,\ x_{n+1} = \dfrac{x_n}{x_n + 2},\ n \in \mathbb{N}^*$.*

**Lời giải.** Từ giả thiết ta suy ra $x_n > 0$ với mọi $n \in \mathbb{N}^*$ và $\dfrac{1}{x_{n+1} } = 1 + \dfrac{2}{x_n}$. Đặt $y_n = \dfrac{1}{x_n}$, ta được $y_{n+1} - 2y_n - 1 = 0,\ y_1 = \dfrac{1}{a}$. Giải phương trình sai phân này, ta được:
$$y_n = \frac{(a + 1)2^{n-1} - a}{a} \Rightarrow x_n = \frac{a}{(a + 1)2^{n-1} - a}.$$

#### 1.2. Bài toán tính tổng các số hạng của một dãy số

Để tính tổng $n$ số hạng đầu tiên của dãy số $(a_n)$, ta tìm hàm số $f(n)$ sao cho $a_n = f(n+1) - f(n)$. Khi đó $a_1 + a_2 + \dots + a_n = f(n+1) - f(1)$. Cách làm này gọi là phương pháp sai phân hữu hạn (tách số hạng tổng quát).

**Thí dụ 4 (VMO 2001 – Bảng B).** *Cho dãy số $(x_n),\ n \in \mathbb{N}^*$ được xác định như sau:*
$$x_1 = \frac{2}{3}, \qquad x_{n+1} = \frac{x_n}{2(2n + 1)x_n + 1}, \quad \forall n \in \mathbb{N}^*.$$
*Hãy tính tổng của $2001$ số hạng đầu tiên của dãy $(x_n)$.*

**Lời giải.** Từ giả thiết, ta suy ra $x_n > 0, \forall n \in \mathbb{N}^*$. Đặt $u_n = \dfrac{2}{x_n},\ n \in \mathbb{N}^*$. Ta có $u_1 = 3,\ u_{n+1} = 4(2n + 1) + u_n, \forall n \in \mathbb{N}^*$. Giải phương trình sai phân này ta được $u_n = (2n - 1)(2n + 1), \forall n \in \mathbb{N}^*$. Do đó:
$$x_n = \frac{2}{u_n} = \frac{2}{(2n - 1)(2n + 1)} = \frac{1}{2n - 1} - \frac{1}{2n + 1}, \quad \forall n \in \mathbb{N}^*.$$
Vậy $x_1 + x_2 + \dots + x_{2001} = 1 - \dfrac{1}{4003} = \dfrac{4002}{4003}$.

**Thí dụ 5.** *Cho dãy số $(x_n)$ thỏa mãn điều kiện $x_1 = \dfrac{1}{2},\ x_{n+1} = x_n^2 + x_n,\ \forall n \ge 1$. Đặt $S = \dfrac{1}{x_1 + 1} + \dfrac{1}{x_2 + 1} + \dots + \dfrac{1}{x_{2010} + 1}$. Tìm phần nguyên của tổng $S$.*

**Lời giải.** Ta có $x_{n+1} - x_n = x_n^2 \ge 0$, suy ra dãy $(x_n)$ tăng. Ngoài ra $x_2 = \dfrac{3}{4}, x_3 = \dfrac{21}{16} > 1$ nên $x_n > 1$ với mọi $n \ge 3$ hay $\dfrac{1}{x_{2011} } < 1$. Mặt khác:
$$\frac{1}{x_n + 1} = \frac{1}{x_n} - \frac{1}{x_n(x_n + 1)} = \frac{1}{x_n} - \frac{1}{x_{n+1} }.$$
Cho $n$ lần lượt nhận các giá trị $1; 2; \dots; 2010$, cộng từng vế và rút gọn ta được:
$$S = \frac{1}{x_1} - \frac{1}{x_{2011} } = 2 - \frac{1}{x_{2011} } < 2 \Rightarrow 1 < S < 2 \Rightarrow [S] = 1.$$

#### 1.3. Bài toán tìm giới hạn của dãy số

**Thí dụ 6 (Olympic 30/4, 1999).** *Xét dãy số thực $(u_n)$ xác định theo công thức $\begin{cases} u_1 = \alpha \in \mathbb{R} \\ u_{n+1} = \dfrac{1}{2}\ln(1 + u_n^2) - 1999,\ \forall n \in \mathbb{N}^*. \end{cases}$ Chứng minh rằng $(u_n)$ là một dãy hội tụ.*

**Lời giải.** Xét hàm số $f(x) = \dfrac{1}{2}\ln(1 + x^2) - 1999$. Hàm $f(x)$ liên tục trên $\mathbb{R}$ và $\lvert f'(x) \rvert = \left\lvert \dfrac{x}{1 + x^2} \right\rvert \le \dfrac{1}{2}, \forall x \in \mathbb{R}$.

Xét $g(x) = x - f(x)$ có $g'(x) = \dfrac{x^2 - x + 1}{x^2 + 1} > 0, \forall x \in \mathbb{R}$, nên $g(x)$ tăng trên $\mathbb{R}$. Vì $g(0) \cdot g(-1999) < 0$, phương trình $g(x) = 0$ có nghiệm duy nhất $\beta$. Theo định lý Lagrange, tồn tại $c \in \mathbb{R}$ sao cho:
$$\lvert u_{n+1} - \beta \rvert = \lvert f(u_n) - f(\beta) \rvert = \lvert f'(c) \rvert \lvert u_n - \beta \rvert \le \frac{1}{2}\lvert u_n - \beta \rvert \le \dots \le \left(\frac{1}{2}\right)^{n-1}\lvert \alpha - \beta \rvert.$$
Vậy $\lim\limits_{n \to \infty} u_n = \beta$.

#### 1.4. Bài toán chứng minh tính chất của dãy số

**Tính chất số học.**

**Thí dụ 7 (Putnam 1999).** *Cho dãy số $(x_n)$ được xác định như sau: $x_1 = 1, x_2 = 2, x_3 = 24$ và $x_n = \dfrac{6x_{n-1}^2 x_{n-3} - 8x_{n-1}x_{n-2}^2}{x_{n-2}x_{n-3} },\ \forall n \ge 4$. Chứng minh rằng $x_n$ luôn là bội của $n$.*

**Lời giải.** Đặt $y_n = \dfrac{x_n}{x_{n-1} }$, đẳng thức viết gọn thành $y_n = 6y_{n-1} - 8y_{n-2}$. Giải phương trình sai phân với $y_2 = 2, y_3 = 12$, ta được $y_{n+1} = 4^n - 2^n = 2^{n-1}(2^{n-1} - 1)$ (hay $y_k = 2^{k-1}(2^{k-1} - 1)$). Suy ra:
$$x_n = \prod_{k=2}^n 2^{k-1}(2^{k-1} - 1) = 2^{\frac{n(n-1)}{2} }\prod_{k=2}^n (2^{k-1} - 1).$$
Nếu $2^m$ ($m \in \mathbb{N}^*$) là ước của $n$ thì $m \le n - 1 \Rightarrow x_n \mathrel{\vdots} 2^m$. Nếu $p^m$ ($p$ nguyên tố lẻ) là ước của $n$ thì $m \le n - 1$, và $n$ chia hết cho $p, p^2, \dots, p^m$. Theo định lý Fermat nhỏ $2^{p-1} \equiv 1 \pmod{p}$, trong $n - 1$ thừa số lẻ $(2^{k-1} - 1)$ có ít nhất $m$ thừa số chia hết cho $p$, nên $x_n \mathrel{\vdots} p^m$. Vậy $x_n \mathrel{\vdots} n$.

**Tính chất giải tích.**

**Thí dụ 8.** *Cho $a \in \mathbb{R}^+ \setminus \{1\}$. Xét dãy số $(x_n)$ xác định bởi $x_1 = a,\ x_{n+1} = \dfrac{x_n(x_n^2 + 3)}{3x_n^2 + 1},\ \forall n \in \mathbb{N}^*$. Chứng minh rằng dãy số $(x_n)$ bị chặn.*

**Lời giải.** Dễ thấy $x_n > 0$ với mọi $n$. Ta có $x_{n+1} - 1 = \dfrac{(x_n - 1)^3}{3x_n^2 + 1}$ và $x_{n+1} - x_n = \dfrac{2x_n(1 - x_n^2)}{3x_n^2 + 1}$.
Do đó nếu $0 < a < 1$ thì $0 < x_n < 1$ và dãy tăng, bị chặn trên bởi $1$; còn nếu $a > 1$ thì $x_n > 1$ và dãy giảm, bị chặn dưới bởi $1$.

**Dãy số và bất đẳng thức.**

**Thí dụ 9.** *Cho dãy số $(x_n)$ xác định như sau: $x_1 = \dfrac{1}{2},\ x_n = \dfrac{2n - 3}{2n}x_{n-1},\ \forall n \ge 2$. Chứng minh rằng $x_1 + x_2 + \dots + x_n < 1,\ \forall n \ge 1$.*

**Lời giải.** Xét dãy $y_n = (2n - 1)x_n$. Ta có $y_n = \dfrac{2n - 1}{2n}y_{n-1},\ \forall n \ge 2$ (cũng đúng với $n = 1$ nếu đặt $y_0 = 1$). Lại có:
$$y_{n-1} - y_n = \frac{2n}{2n - 1}y_n - y_n = \frac{y_n}{2n - 1} = x_n, \quad \forall n \ge 1.$$
Vì vậy $x_1 + x_2 + \dots + x_n = (y_0 - y_1) + (y_1 - y_2) + \dots + (y_{n-1} - y_n) = y_0 - y_n = 1 - y_n < 1$.

#### 1.5. Các bài toán khác — Tính tuần hoàn của dãy số

**Thí dụ 10.** *Hãy xác định số hạng tổng quát của một dãy số tuần hoàn chu kì $2$.*

**Lời giải.** Giả sử $u_0 = a, u_1 = b$ và $u_{n+2} = u_n,\ n \in \mathbb{N}$. Phương trình đặc trưng $\lambda^2 - 1 = 0$ có hai nghiệm $\lambda = \pm 1$, nên $u_n = B + (-1)^n A$. Giải điều kiện ban đầu được:
$$u_n = \frac{a + b + (a - b)(-1)^n}{2}, \quad (n \in \mathbb{N}).$$

### 2. Phương trình hàm sai phân

**Thí dụ 11.** *Xác định các hàm số $f: \mathbb{N} \to \mathbb{R}$ thỏa mãn $f(0) = 1,\ f(1) = 2,\ f(n + 1)f^2(n - 1) = f^3(n)$ (5), $\forall n \in \mathbb{N}^*$.*

**Lời giải.** Bằng quy nạp ta có $f(n) > 0, \forall n \in \mathbb{N}$. Lấy lôgarit hai vế của (5) và đặt $x_n = \ln f(n)$ ta được $x_0 = 0,\ x_1 = \ln 2,\ x_{n+1} - 3x_n + 2x_{n-1} = 0$ ($n \in \mathbb{N}^*$). Giải phương trình sai phân tuyến tính này được:
$$x_n = (2^n - 1)\ln 2 = \ln 2^{2^n - 1} \Rightarrow f(n) = 2^{2^n - 1}, \quad \forall n \in \mathbb{N}.$$

**Thí dụ 12.** *Xác định hàm số $f: \mathbb{N}^* \to \mathbb{R}$ được cho bởi phương trình $f(1) = \dfrac{9}{8};\ f(n + 1) = nf(n) + n \cdot n!,\ \forall n \in \mathbb{N}^*$.*

**Lời giải.** Nghiệm tổng quát của phương trình thuần nhất $f(n + 1) - nf(n) = 0$ là $\tilde{f}(n) = C(n - 1)!$. Tìm nghiệm riêng dạng $f^*(n) = g(n)(n - 1)!$, thay vào phương trình được:
$$g(n + 1)n! = ng(n)(n - 1)! + n \cdot n! \Leftrightarrow g(n + 1) - g(n) = n, \quad \forall n \in \mathbb{N}^*.$$
Từ đây chọn $g(n) = \dfrac{n(n - 1)}{2}$, suy ra $f(n) = C(n - 1)! + \dfrac{1}{2}n(n - 1)(n - 1)!$. Thay $f(1) = \dfrac{9}{8}$ được $C = \dfrac{9}{8}$. Vậy:
$$f(n) = \frac{9}{8}(n - 1)! + \frac{1}{2}n(n - 1)(n - 1)!.$$

### BÀI TẬP

1. Tìm $x_n$, biết rằng $x_1 = a > 0,\ x_{n+1} = g(n)x_n^k$, trong đó $g(n) > 0, \forall n \in \mathbb{N}^*,\ k \in \mathbb{R}^+$.
2. Tìm dãy số $(x_n)$ thỏa mãn điều kiện $x_0 = a,\ x_{n+1} = \dfrac{px_n + q}{rx_n + s},\ \forall n \in \mathbb{N}$, trong đó $a, p, q, r, s$ là các hằng số thực.
3. *(VMO 1984)* Dãy số $(u_n)$ được xác định bởi $u_1 = 1, u_2 = 2, u_{n+1} = 3u_n - u_{n-1}$ với $n = 2, 3, \dots$. Đặt $v_n = \sum_{1 \le k \le n} \operatorname{arccot} u_k$. Hãy tìm giới hạn của $v_n$ khi $n$ dần tới vô cùng.
4. *(T8/284 TH&TT)* Xét dãy số $(x_n)$ xác định bởi $\begin{cases} x_0 = a \\ x_{n+1} = \dfrac{2^{x_n}(x_n\ln 2 - 1) + 1}{2^{x_n}\ln 2 - 1},\ \forall n \in \mathbb{N}. \end{cases}$ Xác định $a$ để dãy có giới hạn hữu hạn khác $0$.
5. *(Olympic 30/4, 1999)* Cho dãy số $(a_n)$ xác định bởi $a_0 = 1, a_1 = 2, a_{n+2} = 4a_{n+1} - a_n, \forall n \in \mathbb{N}$. Tìm tất cả các giá trị của $n$ để $a_n - 1$ là một số chính phương.
6. Cho dãy $(u_n)$ thỏa mãn $0 < u_1 < 1,\ u_{n+1} = \dfrac{u_n^2}{n^2} + u_n,\ \forall n \ge 1$. Chứng minh rằng dãy số $(u_n)$ bị chặn.
7. Cho dãy số $(a_n)$ xác định bởi $a_1 = \dfrac{1}{2},\ a_{n+1} = \dfrac{a_n^2}{1 - a_n + a_n^2},\ \forall n \ge 1$. Chứng minh rằng $a_1 + a_2 + \dots + a_n < 1, \forall n \ge 1$.
8. *(Đề nghị IMO 1992)* Cho $a, b > 0$. Tìm các hàm số $f: [0; +\infty) \to [0; +\infty)$ thỏa mãn điều kiện $f(f(x)) + af(x) = b(a + b)x, \forall x \in [0; +\infty)$.
