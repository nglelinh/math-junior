---
layout: thtt_article
title: "Phương pháp tính tổng của một số dãy số"
slug: "01-phuong-phap-tinh-tong-cua-mot-so-day-so"
section: "Dành cho Trung học cơ sở"
author: "Bùi Văn Chi (GV THCS Lê Lợi, Quy Nhơn, Bình Định)"
issue: 425
month: "11"
year: 2012
magazine_pages: "1–2, tiếp tr. 11"
pages: "1–2, 11"
lang: vi
permalink: /thtt/425/01-phuong-phap-tinh-tong-cua-mot-so-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Có nhiều cách để tính tổng một dãy số tự nhiên, tùy theo đặc điểm xác định dãy số đó. Bài viết này giới thiệu phương pháp đi tìm một đa thức thích hợp để từ đó tính tổng của một số dãy số tự nhiên.

## I. Phương pháp

Để tính tổng $S = g(1) + g(2) + \dots + g(k)$, $k \in \mathbb{N}^*$, $g(x)$ là một đa thức, ta làm như sau:

- Tìm đa thức $f(x)$ có bậc lớn hơn bậc của đa thức $g(x)$ là $1$ đơn vị, sao cho

$$g(x) = f(x) - f(x - 1).$$

- Thay $x$ lần lượt các giá trị từ $1$ đến $k$, ta có

$$S = f(1) - f(0) + f(2) - f(1) + \dots + f(k) - f(k - 1) = f(k) - f(0).$$

Việc xác định các hệ số của đa thức $f(x)$ dựa vào định nghĩa hai đa thức một biến bằng nhau.

## II. Một số thí dụ minh họa

**Thí dụ 1.** *Tính tổng $1^2 + 2^2 + \dots + k^2$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Ta cần tìm đa thức bậc ba $f(x)$ sao cho

$$f(x) - f(x - 1) = x^2. \tag{1}$$

Giả sử $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$). Thay vào (1) ta có

$$\begin{aligned}
&ax^3 + bx^2 + cx + d - \bigl(a(x-1)^3 + b(x-1)^2 + c(x-1) + d\bigr) = x^2 \\
&\Leftrightarrow ax^3 + bx^2 + cx + d - (ax^3 - 3ax^2 + 3ax - a) - (bx^2 - 2bx + b) - (cx - c) - d = x^2 \\
&\Leftrightarrow 3ax^2 + (-3a + 2b)x + a - b + c = x^2.
\end{aligned}$$

Hai đa thức bằng nhau nếu các hệ số của các lũy thừa cùng bậc của $x$ phải bằng nhau, từ đó

$$\begin{cases} 3a = 1 \\ -3a + 2b = 0 \\ a - b + c = 0 \end{cases} \Leftrightarrow a = \frac{1}{3};\; b = \frac{1}{2};\; c = \frac{1}{6}.$$

Do đó

$$f(x) = \frac{1}{3}x^3 + \frac{1}{2}x^2 + \frac{1}{6}x + d \quad (d \in \mathbb{R}). \tag{2}$$

Cho $x = 1; 2; \dots; k$ lần lượt thay vào (1), rồi cộng vế theo vế và áp dụng (2) ta được

$$1^2 + 2^2 + \dots + k^2 = f(k) - f(0) = \frac{1}{3}k^3 + \frac{1}{2}k^2 + \frac{1}{6}k = \frac{k(2k^2 + 3k + 1)}{6} = \frac{k(k+1)(2k+1)}{6}.$$

Vậy $1^2 + 2^2 + \dots + k^2 = \dfrac{k(k+1)(2k+1)}{6}$ ($k \in \mathbb{N}^*$). $\square$

**Thí dụ 2.** *Tính tổng $1^3 + 2^3 + \dots + k^3$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Ta cần tìm đa thức bậc bốn $f(x)$ sao cho

$$f(x) - f(x - 1) = x^3. \tag{3}$$

Giả sử $f(x) = ax^4 + bx^3 + cx^2 + dx + e$ ($a \ne 0$). Thay vào (3) ta được

$$\begin{aligned}
&ax^4 + bx^3 + cx^2 + dx + e - \bigl(a(x-1)^4 + b(x-1)^3 + c(x-1)^2 + d(x-1) + e\bigr) = x^3 \\
&\Leftrightarrow ax^4 + bx^3 + cx^2 + dx + e - (ax^4 - 4ax^3 + 6ax^2 - 4ax + a + bx^3 - 3bx^2 + 3bx - b \\
&\qquad + cx^2 - 2cx + c + dx - d + e) = x^3 \\
&\Leftrightarrow 4ax^3 + (-6a + 3b)x^2 + (4a - 3b + 2c)x - a + b - c + d = x^3 \\
&\Leftrightarrow \begin{cases} 4a = 1 \\ -6a + 3b = 0 \\ 4a - 3b + 2c = 0 \\ -a + b - c + d = 0 \end{cases} \Leftrightarrow a = \frac{1}{4};\; b = \frac{1}{2};\; c = \frac{1}{4};\; d = 0.
\end{aligned}$$

Do đó

$$f(x) = \frac{1}{4}x^4 + \frac{1}{2}x^3 + \frac{1}{4}x^2 + e \quad (e \in \mathbb{R}). \tag{4}$$

Cho $x = 1; 2; \dots; k$ lần lượt thay vào (3), rồi cộng vế theo vế và áp dụng (4) ta được

$$1^3 + 2^3 + \dots + k^3 = f(k) - f(0) = \frac{1}{4}k^4 + \frac{1}{2}k^3 + \frac{1}{4}k^2 = \left(\frac{k(k+1)}{2}\right)^2.$$

Vậy $1^3 + 2^3 + \dots + k^3 = \left(\dfrac{k(k+1)}{2}\right)^2$ ($k \in \mathbb{N}^*$). $\square$

**Thí dụ 3.** *Tính tổng $1 \cdot 2 + 2 \cdot 3 + \dots + k(k+1)$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Ta cần tìm đa thức bậc ba $f(x)$ sao cho

$$f(x) - f(x - 1) = x(x + 1). \tag{5}$$

Giả sử $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$). Thay vào (5) ta có

$$\begin{aligned}
&ax^3 + bx^2 + cx + d - \bigl(a(x-1)^3 + b(x-1)^2 + c(x-1) + d\bigr) = x(x+1) \\
&\Leftrightarrow ax^3 + bx^2 + cx + d - (ax^3 - 3ax^2 + 3ax - a) - (bx^2 - 2bx + b) - (cx - c) - d = x^2 + x \\
&\Leftrightarrow 3ax^2 + (-3a + 2b)x + a - b + c = x^2 + x \\
&\Leftrightarrow \begin{cases} 3a = 1 \\ -3a + 2b = 1 \\ a - b + c = 0 \end{cases} \Leftrightarrow a = \frac{1}{3};\; b = 1;\; c = \frac{2}{3}.
\end{aligned}$$

Do đó

$$f(x) = \frac{1}{3}x^3 + x^2 + \frac{2}{3}x + d \quad (d \in \mathbb{R}). \tag{6}$$

Cho $x = 1; 2; \dots; k$ lần lượt thay vào (5), rồi cộng vế theo vế và áp dụng (6) ta được

$$1 \cdot 2 + 2 \cdot 3 + \dots + k(k+1) = f(k) - f(0) = \frac{1}{3}k^3 + k^2 + \frac{2}{3}k = \frac{k(k^2 + 3k + 2)}{3} = \frac{k(k+1)(k+2)}{3}.$$

Vậy $1 \cdot 2 + 2 \cdot 3 + \dots + k(k+1) = \dfrac{k(k+1)(k+2)}{3}$ ($k \in \mathbb{N}^*$). $\square$

**Thí dụ 4.** *Tính tổng $1 \cdot 3 + 3 \cdot 5 + \dots + (2k - 1)(2k + 1)$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Ta cần tìm đa thức bậc ba $f(x)$ sao cho

$$f(x) - f(x - 1) = (2x - 1)(2x + 1). \tag{7}$$

Giả sử $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$). Thay vào (7) ta được

$$\begin{aligned}
&ax^3 + bx^2 + cx + d - \bigl(a(x-1)^3 + b(x-1)^2 + c(x-1) + d\bigr) = (2x - 1)(2x + 1) \\
&\Leftrightarrow ax^3 + bx^2 + cx + d - (ax^3 - 3ax^2 + 3ax - a) - (bx^2 - 2bx + b) - (cx - c) - d = 4x^2 - 1 \\
&\Leftrightarrow 3ax^2 + (-3a + 2b)x + a - b + c = 4x^2 - 1 \\
&\Leftrightarrow \begin{cases} 3a = 4 \\ -3a + 2b = 0 \\ a - b + c = -1 \end{cases} \Leftrightarrow a = \frac{4}{3};\; b = 2;\; c = -\frac{1}{3}.
\end{aligned}$$

Do đó

$$f(x) = \frac{4}{3}x^3 + 2x^2 - \frac{1}{3}x + d \quad (d \in \mathbb{R}). \tag{8}$$

Cho $x = 1; 2; \dots; k$ lần lượt thay vào (7), rồi cộng vế theo vế và áp dụng (8) ta được

$$1 \cdot 3 + 3 \cdot 5 + \dots + (2k - 1)(2k + 1) = f(k) - f(0) = \frac{4}{3}k^3 + 2k^2 - \frac{1}{3}k = \frac{k(4k^2 + 6k - 1)}{3}.$$

Vậy $1 \cdot 3 + 3 \cdot 5 + \dots + (2k - 1)(2k + 1) = \dfrac{k(4k^2 + 6k - 1)}{3}$ ($k \in \mathbb{N}^*$). $\square$

**Thí dụ 5.** *Tính tổng $1 \cdot 2^2 + 2 \cdot 3^2 + \dots + k(k+1)^2$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Ta cần tìm đa thức bậc bốn $f(x)$ thỏa điều kiện

$$f(x) - f(x - 1) = x(x + 1)^2. \tag{9}$$

Giả sử $f(x) = ax^4 + bx^3 + cx^2 + dx + e$ ($a \ne 0$). Thay vào (9) ta được

$$\begin{aligned}
&ax^4 + bx^3 + cx^2 + dx + e - \bigl(a(x-1)^4 + b(x-1)^3 + c(x-1)^2 + d(x-1) + e\bigr) = x^3 + 2x^2 + x \\
&\Leftrightarrow ax^4 + bx^3 + cx^2 + dx + e - (ax^4 - 4ax^3 + 6ax^2 - 4ax + a + bx^3 - 3bx^2 + 3bx - b \\
&\qquad + cx^2 - 2cx + c + dx - d + e) = x^3 + 2x^2 + x \\
&\Leftrightarrow 4ax^3 + (-6a + 3b)x^2 + (4a - 3b + 2c)x - a + b - c + d = x^3 + 2x^2 + x \\
&\Leftrightarrow \begin{cases} 4a = 1 \\ -6a + 3b = 2 \\ 4a - 3b + 2c = 1 \\ -a + b - c + d = 0 \end{cases} \Leftrightarrow a = \frac{1}{4};\; b = \frac{7}{6};\; c = \frac{7}{4};\; d = \frac{5}{6}.
\end{aligned}$$

Do đó

$$f(x) = \frac{1}{4}x^4 + \frac{7}{6}x^3 + \frac{7}{4}x^2 + \frac{5}{6}x + e \quad (e \in \mathbb{R}). \tag{10}$$

Cho $x = 1; 2; \dots; k$ lần lượt thay vào (9), rồi cộng vế theo vế và áp dụng (10) ta được

$$\begin{aligned}
1 \cdot 2^2 + 2 \cdot 3^2 + \dots + k(k+1)^2 &= f(k) - f(0) = \frac{1}{4}k^4 + \frac{7}{6}k^3 + \frac{7}{4}k^2 + \frac{5}{6}k \\
&= \frac{k(3k^3 + 14k^2 + 21k + 10)}{12} = \frac{k(k+1)(k+2)(3k+5)}{12}.
\end{aligned}$$

Vậy $1 \cdot 2^2 + 2 \cdot 3^2 + \dots + k(k+1)^2 = \dfrac{k(k+1)(k+2)(3k+5)}{12}$ ($k \in \mathbb{N}^*$). $\square$

Để kết thúc bài viết, mời các bạn hãy luyện tập thông qua các bài tập tương tự sau đây.

## Bài tập

Tính các tổng sau, với $k \in \mathbb{N}^*$:

1. $1 + 2 + \dots + k$;
2. $1^4 + 2^4 + 3^4 + \dots + k^4$;
3. $1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + k(k+1)(k+2)$;
4. $1 \cdot 3 \cdot 5 + 3 \cdot 5 \cdot 7 + \dots + (2k - 1)(2k + 1)(2k + 3)$;
5. $1 \cdot 2 \cdot 3 \cdot 4 + 2 \cdot 3 \cdot 4 \cdot 5 + \dots + k(k+1)(k+2)(k+3)$;
6. $1 \cdot 2^3 + 2 \cdot 3^3 + \dots + k(k+1)^3$;
7. $1^2 \cdot 2 + 2^2 \cdot 3 + \dots + k^2(k+1)$;
8. $1 \cdot 2 \cdot 3^2 + 2 \cdot 3 \cdot 4^2 + \dots + k(k+1)(k+2)^2$.
