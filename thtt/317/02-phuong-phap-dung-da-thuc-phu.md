---
layout: thtt_article
title: "Phương pháp dùng đa thức phụ"
slug: "02-phuong-phap-dung-da-thuc-phu"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Xuân Tình (GV THPT Phú Xuyên B, Hà Tây)"
issue: 317
month: "11"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/317/02-phuong-phap-dung-da-thuc-phu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong các đề thi học sinh giỏi, đề thi vào các lớp chuyên toán, thường có các bài toán xác định đa thức hoặc tính giá trị của đa thức. Nếu ta biết cách dùng một đa thức phụ thì có thể giải quyết bài toán đó khá đơn giản.

Phương pháp dùng đa thức phụ cần đến các kiến thức cơ bản sau:

- **Định lí Bơ-du về đa thức:**
$$f(x) = (x - a)g(x) + f(a)$$
- **Phương pháp hệ số bất định:**
Giả sử
$$f(x) = a_3 x^3 + a_2 x^2 + a_1 x + a_0$$
$$g(x) = b_3 x^3 + b_2 x^2 + b_1 x + b_0$$
Nếu $f(x) = g(x)$ với ít nhất $4$ giá trị phân biệt của $x$ thì $a_3 = b_3$, $a_2 = b_2$, $a_1 = b_1$, $a_0 = b_0$.

Bạn đọc có thể xem chứng minh các vấn đề trên trong THTT số 314 (8/2003).

Dưới đây trình bày phương pháp dùng đa thức phụ để giải một số dạng toán xác định đa thức hoặc tính giá trị của đa thức.

### Bài toán 1

*Cho đa thức $f(x)$ bậc $4$ với hệ số bậc cao nhất là $1$ và thỏa mãn $f(1) = 10$, $f(2) = 20$, $f(3) = 30$. Tính*
$$\frac{f(12) + f(-8)}{10} + 15.$$

**Lời giải.** Đặt $g(x) = f(x) - 10x \Rightarrow g(1) = g(2) = g(3) = 0$. Do bậc $f(x)$ là $4$ nên bậc $g(x)$ là $4$ và từ $g(x)$ chia hết cho $(x - 1)$, $(x - 2)$, $(x - 3)$ suy ra $g(x) = (x - 1)(x - 2)(x - 3)(x - x_0)$. Từ đó $f(x) = g(x) + 10x = (x - 1)(x - 2)(x - 3)(x - x_0) + 10x$.

Ta tính được:
$$\frac{f(12) + f(-8)}{10} + 15 = 1984 + 15 = 1999.$$

Trong lời giải trên có vẻ thiếu tự nhiên ở chỗ đặt đa thức phụ $g(x) = f(x) - 10x$.

Tại sao lại tìm được đa thức phụ $g(x) = f(x) - 10x$ như thế? Để trả lời câu hỏi này ta đưa ra thuật toán tìm đa thức phụ:

- *Bước 1.* Đặt $g(x) = f(x) + h(x)$ ở đó $h(x)$ là một đa thức có bậc nhỏ hơn bậc của $f(x)$, đồng thời bậc của $h(x)$ nhỏ hơn số giá trị đã biết của $f(x)$. Trong đề bài bậc $h(x)$ nhỏ hơn $3$, nghĩa là $g(x) = f(x) + ax^2 + bx + c$.
- *Bước 2.* Tìm $a, b, c$ để $g(1) = g(2) = g(3) = 0$, tức là:
$$\begin{cases} 0 = 10 + a + b + c \\ 0 = 20 + 4a + 2b + c \\ 0 = 30 + 9a + 3b + c \end{cases}$$

Giải hệ này được $a = 0$, $b = -10$, $c = 0$, theo phương pháp hệ số bất định suy ra $h(x) = -10x$ hay $g(x) = f(x) - 10x$.

Bằng phương pháp dùng đa thức phụ như trên, ta có thể giải được các bài toán khác dưới đây.

### Bài toán 2

*Cho đa thức $f(x)$ bậc $3$ với hệ số của $x^3$ là một số nguyên, thỏa mãn $f(1999) = 2000$ và $f(2000) = 2001$. Chứng minh rằng $f(2001) - f(1998)$ là hợp số.*
*(Thi vào chuyên toán ĐHSPHNI, 1999)*

**Lời giải.**

- *Tìm đa thức phụ.* Đặt $g(x) = f(x) + ax + b$. Tìm $a, b$ để $g(1999) = g(2000) = 0$ tương đương với $a, b$ là nghiệm của hệ:
$$\begin{cases} 0 = 2000 + 1999a + b \\ 0 = 2001 + 2000a + b. \end{cases}$$
Giải hệ ta được $a = b = -1$ nên đặt $g(x) = f(x) - x - 1$.

- *Tính giá trị $f(x)$.* Giả sử $k \in \mathbb{Z}$ là hệ số của $x^3$ của đa thức $f(x)$. Do bậc của $f(x)$ bằng $3$ nên bậc $g(x)$ bằng $3$ và $g(x)$ chia hết cho $(x - 1999)$, $(x - 2000)$ nên:
$$g(x) = k(x - 1999)(x - 2000)(x - x_0)$$
$$\Rightarrow f(x) = k(x - 1999)(x - 2000)(x - x_0) + x + 1.$$
Tính được $f(2001) - f(1998) = 3(2k + 1)$ là hợp số.

### Bài toán 3

*Cho đa thức $f(x)$ bậc $4$ có hệ số bậc cao nhất là $1$ và thỏa mãn $f(1) = 3$, $f(3) = 11$, $f(5) = 27$. Tính giá trị của $f(-2) + 7f(6)$.*
*(Bài T2/276, THTT 6/2000)*

**Lời giải.**

- *Tìm đa thức phụ.* Đặt $g(x) = f(x) + ax^2 + bx + c$. Tìm $a, b, c$ để $g(1) = g(3) = g(5) = 0 \Leftrightarrow a, b, c$ là nghiệm của hệ:
$$\begin{cases} 0 = 3 + a + b + c \\ 0 = 11 + 9a + 3b + c \\ 0 = 27 + 25a + 5b + c \end{cases}$$
Giải hệ ta được $a = -1$, $b = 0$, $c = -2$ nên đặt $g(x) = f(x) - x^2 - 2$.

- *Tính giá trị $f(x)$.* Bậc $f(x)$ là $4$ nên bậc $g(x) = 4$ và $g(x)$ chia hết cho $(x - 1)$, $(x - 3)$, $(x - 5)$ nên:
$$g(x) = (x - 1)(x - 3)(x - 5)(x - x_0)$$
$$\Rightarrow f(x) = (x - 1)(x - 3)(x - 5)(x - x_0) + x^2 + 2.$$
Tính được $f(-2) + 7f(6) = 1112$.

### Bài toán 4

*Tìm đa thức $f(x)$ bậc $3$ biết $f(0) = 10$, $f(1) = 12$, $f(2) = 4$, $f(3) = 1$.*
*(Đề thi HS giỏi CHDC Đức 1979)*

**Lời giải.**

- *Tìm đa thức phụ.* Đặt $g(x) = f(x) + ax^2 + bx + c$. Tìm $a, b, c$ để $g(0) = g(1) = g(2) = 0 \Leftrightarrow a, b, c$ là nghiệm của hệ:
$$\begin{cases} 0 = 10 + c \\ 0 = 12 + a + b + c \\ 0 = 4 + 4a + 2b + c \end{cases}$$
Giải hệ ta được: $a = 5$, $b = -7$, $c = -10$ nên đặt $g(x) = f(x) + 5x^2 - 7x - 10$ với $g(0) = g(1) = g(2) = 0$.

- *Xác định $f(x)$.* Do bậc $f(x)$ bằng $3$ nên bậc $g(x)$ bằng $3$ và $g(x)$ chia hết cho $x$, $(x - 1)$, $(x - 2)$.
Gọi $m$ là hệ số của $x^3$ của đa thức $f(x)$ thì:
$$g(x) = mx(x - 1)(x - 2)$$
$$\Rightarrow f(x) = mx(x - 1)(x - 2) - 5x^2 + 7x + 10.$$
Mặt khác theo giả thiết $f(3) = 1 \Rightarrow m = 5/2$.
Vậy đa thức cần tìm là:
$$f(x) = \frac{5}{2}x^3 - \frac{25}{2}x^2 + 12x + 10.$$

### Bài toán 5

*Tìm đa thức $f(x)$ bậc $3$ biết rằng khi chia $f(x)$ cho $(x - 1)$, $(x - 2)$, $(x - 3)$ đều được dư là $6$ và $f(-1) = -18$.*
*(Đề thi HS giỏi lớp 8, Q. 1, Tp. HCM 1995)*

**Lời giải.**

- *Tìm đa thức phụ.* Theo định lí Bơ-du ta có $f(1) = f(2) = f(3) = 6$.
Đặt $g(x) = f(x) + ax^2 + bx + c$. Ta tìm $a, b, c$ để $g(1) = g(2) = g(3) = 0 \Leftrightarrow a, b, c$ là nghiệm của hệ:
$$\begin{cases} 0 = 6 + a + b + c \\ 0 = 6 + 4a + 2b + c \\ 0 = 6 + 9a + 3b + c \end{cases}$$
Giải hệ này được $a = b = 0$, $c = -6$ nên đặt $g(x) = f(x) - 6$ với $g(1) = g(2) = g(3) = 0$.

- *Xác định $f(x)$.* Do bậc $f(x)$ bằng $3$ nên bậc $g(x)$ bằng $3$ và $g(x)$ chia hết cho $(x - 1)$, $(x - 2)$, $(x - 3)$ suy ra $g(x) = n(x - 1)(x - 2)(x - 3)$ ở đó $n$ là hệ số của $x^3$ của đa thức $f(x) \Rightarrow f(x) = n(x - 1)(x - 2)(x - 3) + 6$.

Mặt khác $f(-1) = -18 \Rightarrow n = 1 \Rightarrow f(x) = x^3 - 6x^2 + 11x$.

### Bài tập áp dụng

Các bạn hãy sử dụng phương pháp dùng đa thức phụ để giải các bài tập sau:

- **Bài 1.** Tìm đa thức $f(x)$ bậc hai biết $f(0) = 19$, $f(1) = 5$, $f(2) = 1995$.
- **Bài 2.** Tìm đa thức $f(x)$ bậc $3$ biết $f(0) = 2$, $f(1) = 9$, $f(2) = 19$, $f(3) = 95$.
