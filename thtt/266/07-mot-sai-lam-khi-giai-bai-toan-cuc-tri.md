---
layout: thtt_article
title: "Một sai lầm khi giải bài toán cực trị"
slug: "07-mot-sai-lam-khi-giai-bai-toan-cuc-tri"
section: "Diễn đàn dạy và học toán"
author: "Trần Xuân Đáng (Nam Định) – Trần Nam Dũng (Nghệ An)"
issue: 266
month: "08"
year: 1999
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/266/07-mot-sai-lam-khi-giai-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/photos/banner-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy và học toán">
</figure>

*Những sai lầm khi giải các bài toán cực trị khá đa dạng. Trong chuyên mục "Sai lầm ở đâu" nhiều bạn đã tham gia "mổ xẻ" lời giải về loại toán này. Ngay bài toán T3/262, Tòa soạn nhận được số lời giải sai gấp nhiều lần số lời giải đúng. Trong diễn đàn tháng này, chúng ta trở lại một bài toán cách đây 27 năm đã từng đăng lời giải trên tạp chí, đó là bài T9/108. Ý kiến ở diễn đàn này là của thầy giáo Trần Xuân Đáng (trường PTTH Lê Hồng Phong, Nam Định) và bạn Trần Nam Dũng (nguyên là học sinh trường chuyên Phan Bội Châu, Nghệ An). Các tác giả trên đã chứng minh lời giải sai, nhưng sai ở "mắt xích" nào thì... còn chờ ý kiến của đông đảo bạn đọc.*

## Bài toán T9/108

Tìm tất cả các dãy số nguyên không giảm $x_1, x_2, \dots, x_{1979}$ gồm $1979$ số hạng thỏa mãn các điều kiện sau:

1. $1 \le x_k \le 1964$, $k = 1, 2, \dots, 1979$;
2. Biểu thức
$$P = \frac{x_1^2 + x_2^2 + \dots + x_{1979}^2}{(x_1 + x_2 + \dots + x_{1979})^2}$$
đạt giá trị lớn nhất.

## Lời giải đã đăng trong sách "Tuyển tập 30 năm"

Lời giải của bài toán này được trình bày trong cuốn sách *"Tuyển tập 30 năm Tạp chí Toán học và Tuổi trẻ"* (Bài toán 58) như sau:

Đặt $a = x_1 = \min(x_1, x_2, \dots, x_{1979})$, ta có:
$$(x_k - a)(x_k - 1964) \le 0 \quad (k = 1, 2, \dots, 1979)$$
$$\iff x_k^2 - (a + 1964)x_k + 1964a \le 0.$$

Lấy tổng từ $1$ đến $1979$ và đặt
$$A = \frac{x_1^2 + x_2^2 + \dots + x_{1979}^2}{1979}, \qquad B = \frac{x_1 + x_2 + \dots + x_{1979}}{1979}$$
thì ta được $A - (a + 1964)B + 1964a \le 0$ hay $A \le (a + 1964)B - 1964a$, suy ra
$$\frac{A}{B^2} \le -\frac{1964a}{B^2} + \frac{a + 1964}{B}.$$

Đặt vế phải bằng $f\left(\dfrac{1}{B}\right)$, nó là tam thức bậc hai đối với $\dfrac{1}{B}$ có hệ số của $\left(\dfrac{1}{B}\right)^2$ là $-1964a < 0$, vì vậy
$$f\left(\frac{1}{B}\right) \le f\left(\frac{a + 1964}{2 \cdot 1964a}\right) = \frac{(a + 1964)^2}{4 \cdot 1964a}.$$
Do đó
$$\frac{A}{B^2} \le \frac{(a + 1964)^2}{4 \cdot 1964a}.$$
Ta có $P = \dfrac{1979A}{1979^2 B^2} = \dfrac{A}{1979B^2}$ nên
$$P \le \frac{1}{1979} \cdot \frac{(a + 1964)^2}{4 \cdot 1964a}.$$

Như vậy $P$ đạt giá trị lớn nhất khi và chỉ khi $(x_k - a)(x_k - 1964) = 0$ ($k = 1, 2, \dots, 1979$) và $B = \dfrac{2 \cdot 1964a}{a + 1964}$.

Gọi $x$ là số các số hạng của dãy số bằng $1964$, ta có
$$B = \frac{(1979 - x)a + 1964x}{1979} = \frac{2 \cdot 1964a}{a + 1964} \implies (1964 - a)x = \frac{(1964 - a) \cdot 1979a}{a + 1964}.$$

1. Nếu $1964 - a \ne 0$ thì $x = \dfrac{1979a}{a + 1964}$. Dễ chứng minh được rằng $x$ nguyên khi và chỉ khi $a + 1964 = 1979$, tức là khi $a = 15, x = 15$ (chú ý rằng $1979$ là số nguyên tố). Ta có dãy số $x_1 = x_2 = \dots = x_{1964} = 15$, $x_{1965} = x_{1966} = \dots = x_{1979} = 1964$. Khi đó
$$P_1 = \frac{1}{1979} \cdot \frac{(15 + 1964)^2}{4 \cdot 1964 \cdot 15} = \frac{1979}{60 \cdot 1964}.$$
2. Nếu $1964 - a = 0$ thì $a = 1964$, khi đó $x_1 = x_2 = \dots = x_{1979} = 1964$ và $P_2 = \dfrac{1}{1979}$.

## Lời giải khác

Với $x_2, \dots, x_{1979} \in \mathbb{Z}$ và $1 \le x_k \le 1964$ ($k = 2, 3, \dots, 1979$), xét hàm số
$$f(x) = \frac{x^2 + x_2^2 + \dots + x_{1979}^2}{(x + x_2 + \dots + x_{1979})^2}.$$
Đặt $M = x_2^2 + \dots + x_{1979}^2$, $N = x_2 + \dots + x_{1979}$, ta có
$$f(x) = \frac{x^2 + M}{(x + N)^2} \quad (1 \le x \le 1964).$$
Ta tính đạo hàm:
$$f'(x) = \frac{2xN - 2M}{(x + N)^3}, \qquad f'(x) = 0 \iff x = \frac{M}{N}.$$
Ta có:
$$x_2 + x_3 + \dots + x_{1979} \le M = x_2^2 + x_3^2 + \dots + x_{1979}^2 \le 1964(x_2 + x_3 + \dots + x_{1979}) \implies 1 \le \frac{M}{N} \le 1964.$$

Bảng biến thiên của $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-07-bbt-fx.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x)">
  <figcaption>Bảng biến thiên của hàm số $f(x)$</figcaption>
</figure>

Suy ra $f_{\max} = \max\{f(1), f(1964)\}$. Do đó $P$ đạt giá trị lớn nhất khi và chỉ khi $x_k = 1$ hoặc $x_k = 1964$ với mọi $k$ thỏa mãn $1 \le k \le 1979$.

Giả sử trong $1979$ số $x_1, x_2, \dots, x_{1979}$ có $m$ số bằng $1$, $n$ số bằng $1964$ ($m, n \in \mathbb{Z}$; $m, n \ge 0$; $m + n = 1979$). Khi đó:
$$P = \frac{m + n \cdot 1964^2}{(m + n \cdot 1964)^2} = \frac{1979 + 1963 \cdot 1965n}{(1979 + 1963n)^2}.$$

Xét hàm số
$$g(x) = \frac{1979 + 1963 \cdot 1965x}{(1979 + 1963x)^2} \quad (0 \le x \le 1979).$$
Ta có:
$$g'(x) = \frac{1979 \cdot 1963^2 - 1963^2 \cdot 1965x}{(1979 + 1963x)^3}, \qquad g'(x) = 0 \iff x = \frac{1979}{1965} \in (1, 2).$$

Bảng biến thiên của hàm số $g(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-07-bbt-gx.svg' | relative_url }}" alt="Bảng biến thiên của hàm số g(x)">
  <figcaption>Bảng biến thiên của hàm số $g(x)$</figcaption>
</figure>

Suy ra $P_{\max} = \max\{g(1), g(2)\}$. Ta có:
$$g(1) = \frac{1979 + 1963 \cdot 1965}{(1963 + 1979)^2}, \qquad g(2) = \frac{1979 + 2 \cdot 1963 \cdot 1965}{(1979 + 2 \cdot 1963)^2}.$$
Ta có $g(1) > g(2)$ *(bạn đọc hãy thử lại!)*.

Vậy $P$ đạt được giá trị lớn nhất khi và chỉ khi trong $1979$ số $x_1, x_2, \dots, x_{1979}$ có $1$ số bằng $1964$ và các số còn lại đều bằng $1$. Từ đó ta thấy rằng chỉ có một dãy thỏa mãn điều kiện của bài toán. Đó là dãy $x_1 = x_2 = \dots = x_{1978} = 1$, $x_{1979} = 1964$ với $P_{\max} = g(1)$.

Ta cũng dễ dàng chứng minh được:
$$g(1) > \frac{1979}{60 \cdot 1964} > \frac{1}{1979}.$$

Vậy lời giải của bài toán 58 được trình bày trong cuốn sách *"Tuyển tập 30 năm Tạp chí Toán học và Tuổi trẻ"* là sai!
