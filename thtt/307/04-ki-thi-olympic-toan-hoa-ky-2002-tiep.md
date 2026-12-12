---
layout: thtt_article
title: "Kì thi Olympic Toán Hoa Kỳ 2002 (Tiếp theo kì trước)"
slug: "04-ki-thi-olympic-toan-hoa-ky-2002-tiep"
section: "Nhìn ra thế giới"
author: "Nguyễn Sinh Nguyên (GV THPT chuyên Lê Quý Đôn, Đà Nẵng giới thiệu)"
issue: 307
month: "01"
year: 2003
magazine_pages: "6"
pages: "6"
lang: vi
permalink: /thtt/307/04-ki-thi-olympic-toan-hoa-ky-2002-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/photos/banner-nhin-ra-the-gioi.webp' | relative_url }}" alt="Chuyên mục Nhìn ra thế giới">
</figure>

**Bài 3.** *Chứng minh rằng mỗi đa thức mônic (là đa thức với hệ số bậc cao nhất bằng 1) bậc $n$ với các hệ số thực là trung bình cộng của hai đa thức mônic bậc $n$ với $n$ nghiệm thực.*

**Lời giải.** Gọi $f(x)$ là đa thức mônic hệ số thực bậc $n$. Nếu $n = 1$ thì $f(x) = x + a$ ($a \in \mathbb{R}$). Dễ dàng thấy rằng $f(x)$ là trung bình cộng của $f_1(x) = x + 2a$ và $f_2(x) = x$, mỗi đa thức có 1 nghiệm thực. Bài toán được giải với $n = 1$.

Nếu $n > 1$ chọn đa thức:
$$g(x) = (x - 2)(x - 4)\dots(x - 2(n - 1)).$$
Bậc của $g(x)$ là $n - 1$. Xét các đa thức:
$$P(x) = x^n - k g(x) \quad \text{và} \quad Q(x) = 2f(x) - x^n + k g(x).$$
Ta sẽ chứng minh rằng với $k$ đủ lớn những đa thức này có $n$ nghiệm thực.

Xét các giá trị của đa thức $g(x)$ tại $n$ điểm $x = 1, 3, 5, \dots, 2n - 1$. Những giá trị này đan dấu và có giá trị tuyệt đối nhỏ nhất bằng 1 (vì nhiều nhất hai trong các thừa số có giá trị tuyệt đối bằng 1 và các thừa số khác có giá trị tuyệt đối lớn hơn 2). Mặt khác, tồn tại hằng số $c > 0$ sao cho với $0 \le x \le 2n - 1$, ta có $|x^n| < c$ và $|2f(x) - x^n| < c$. Lấy $k > c$. Thế thì ta thấy rằng $P(x)$ và $Q(x)$ với giá trị đan dấu tại $n$ điểm $x = 1, 3, 5, \dots, 2n - 1$, cho nên mỗi đa thức $P(x)$ và $Q(x)$ đều có ít nhất $n - 1$ nghiệm thực. Chúng là đa thức bậc $n$, nên mỗi đa thức đó phải có $n$ nghiệm thực. Lại vì chúng là mônic và trung bình cộng của chúng là $f(x)$ nên ta có đpcm.

**Bài 4.** *Cho $\mathbb{R}$ là tập hợp các số thực. Xác định tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ sao cho*
$$f(x^2 - y^2) = x f(x) - y f(y) \qquad (*)$$
*với mọi cặp số thực $x$ và $y$.*

**Lời giải.** Lấy $x = y = 0$ trong $(*)$ được $f(0) = 0$.

Với $x \ne 0$ thay $x$ bởi $-x$ trong $(*)$ được:
$$(-x)f(-x) - yf(y) = f[(-x)^2 - y^2] = f(x^2 - y^2) = xf(x) - yf(y) \implies f(-x) = -f(x)$$
nên $f(x)$ là hàm số lẻ. Từ đây trở đi, ta chỉ cần xét $x, y \ge 0$. Lấy $y = 0$ trong $(*)$ được $f(x^2) = xf(x) \implies f(x^2 - y^2) = f(x^2) - f(y^2)$ hay là $f(x^2) = f(x^2 - y^2) + f(y^2)$. Vì với $x \ge 0$ tồn tại duy nhất $t \ge 0$ sao cho $t^2 = x$, suy ra rằng:
$$f(x) = f(x - y) + f(y). \qquad (1)$$
Lấy $x = 2t$ và $y = t$ trong $(1)$ có:
$$f(2t) = 2f(t). \qquad (2)$$
Lấy $x = t + 1$ và $y = t$ trong $(*)$ được:
$$f(2t + 1) = (t + 1)f(t + 1) - t f(t). \qquad (3)$$
Lấy $x = 2t + 1$ và $y = 1$ trong $(1)$ và sử dụng $(2)$ có:
$$f(2t + 1) = f(2t) + f(1) = 2f(t) + f(1). \qquad (4)$$
Lấy $x = t + 1$ và $y = 1$ trong $(1)$ được $f(t + 1) = f(t) + f(1)$, thay vào $(3)$ có:
$$f(2t + 1) = (t + 1)[f(t) + f(1)] - t f(t) = f(t) + (t + 1)f(1). \qquad (5)$$
Từ $(4)$ và $(5)$ dẫn đến $2f(t) + f(1) = f(t) + (t + 1)f(1)$ hay là
$$f(t) = t f(1) \quad \text{với } t \ge 0. \qquad (6)$$
Vì hàm $f(x)$ lẻ, nên $f(-t) = -f(t) = -t f(1)$ với $t \ge 0$. Từ đó và $(6)$ rút ra $f(x) = kx$ với mọi số thực $x$, trong đó $k = f(1)$ là hằng số. Dễ kiểm tra rằng mọi hàm số như thế thỏa mãn điều kiện của bài toán.

**Bài 5.** *Cho $a, b$ là các số nguyên lớn hơn $2$. Chứng minh rằng tồn tại số nguyên dương $k$ và một dãy hữu hạn các số nguyên dương $n_1, n_2, \dots, n_k$ sao cho $n_1 = a$, $n_k = b$, và $n_i n_{i+1}$ chia hết cho $n_i + n_{i+1}$ với mỗi $i$ ($1 \le i < k$).*

**Lời giải.** Ta nói hai số nguyên dương $a$ và $b$ là liên thông nếu tồn tại dãy số nguyên dương $n_1, n_2, \dots, n_k$ thỏa mãn các điều kiện của đề bài, kí hiệu $a R b$. Yêu cầu bài toán là chứng minh $a R b$ với mọi $a, b > 2$.

Dễ thấy rằng $R$ là một quan hệ tương đương (thỏa mãn các tính chất: *tính phản xạ* ($a R a$); *tính đối xứng* ($a R b$ kéo theo $b R a$); *tính bắc cầu* ($a R b, b R c$ kéo theo $a R c$), ta viết là $a R b R c$).

Với số nguyên dương $n$ ($n \ge 3$) thì dễ thấy:
$$n R n(n - 1) R n(n - 1)(n - 2) R n(n - 2) R 2n, \qquad (1)$$
$$n(n - 1)(n - 2) R n(n - 1)(n - 2)(n - 3) R 2(n - 1)(n - 2). \qquad (2)$$

Với số nguyên dương $n \ge 4$, thì $n' = (n - 1)(n - 2) \ge 3$ nên áp dụng $(1), (2)$ có:
$$n R n(n - 1)(n - 2) R 2(n - 1)(n - 2) R (n - 1)(n - 2) R (n - 1)$$
suy ra $(n - 1) R n$. Từ đó giả sử $b = a + t$ ($t > 0$), lặp lại quá trình này $t$ lần ta có $a R b$.
