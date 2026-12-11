---
layout: thtt_article
title: "Bất phương trình hàm với cặp biến tự do"
slug: "04-bat-phuong-trinh-ham-voi-cap-bien-tu-do"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Văn Mậu (ĐHKHTN, ĐHQG Hà Nội)"
issue: 349
month: "07"
year: 2006
magazine_pages: "7–8, 15"
pages: "7–8, 15"
lang: vi
permalink: /thtt/349/04-bat-phuong-trinh-ham-voi-cap-bien-tu-do/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-thst.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Bài báo khảo sát một số bất phương trình hàm sơ cấp với cặp biến tự do thường gặp trong các kì thi Olympic Toán học.

### Bài toán 1

*Xác định các hàm số $f(x)$ thỏa mãn đồng thời:*
- *(i) $f(x) \ge 0, \ \forall x \in \mathbb{R}$,*
- *(ii) $f(x + y) \ge f(x) + f(y), \ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Thay $x = y = 0$ vào giả thiết thu được $\begin{cases} f(0) \ge 0 \\ f(0) \ge 2f(0) \end{cases} \Rightarrow f(0) = 0$.

Khi đó $0 = f(0) = f(x + (-x)) \ge f(x) + f(-x) \ge 0$, suy ra $f(x) \equiv 0$. Thử lại thấy $f(x) \equiv 0$ thỏa mãn. $\square$

### Bài toán 2

*Cho số thực $a$. Xác định các hàm số $f(x)$ thỏa mãn đồng thời:*
- *(i) $f(x) \ge ax, \ \forall x \in \mathbb{R}$,*
- *(ii) $f(x + y) \ge f(x) + f(y), \ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Đặt $g(x) = f(x) - ax$. Khi đó $g(x) \ge 0$ và $g(x + y) \ge g(x) + g(y)$ với mọi $x, y \in \mathbb{R}$. Theo Bài toán 1 suy ra $g(x) \equiv 0$, tức $f(x) = ax$. Thử lại thỏa mãn. $\square$

### Bài toán 3

*Cho số thực $a > 0$. Xác định các hàm số $f(x)$ thỏa mãn đồng thời:*
- *(i) $f(x) \ge a^x, \ \forall x \in \mathbb{R}$,*
- *(ii) $f(x + y) \ge f(x) \cdot f(y), \ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Do $f(x) \ge a^x > 0$ với mọi $x \in \mathbb{R}$, lấy lôgarit tự nhiên hai vế và đặt $\varphi(x) = \ln f(x)$:
- (i) $\varphi(x) \ge (\ln a)x, \ \forall x \in \mathbb{R}$,
- (ii) $\varphi(x + y) \ge \varphi(x) + \varphi(y), \ \forall x, y \in \mathbb{R}$.

Theo Bài toán 2 ta có $\varphi(x) = (\ln a)x$, suy ra $f(x) = a^x$. Thử lại thấy thỏa mãn. $\square$

### Bài toán 4

*Xác định tất cả các hàm $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn đồng thời:*
- *(i) $f(x + y) = f(x) + f(y), \ \forall x, y \in \mathbb{R}$,*
- *(ii) Tồn tại hằng số $M$ sao cho $f(x) \le M, \ \forall x \in [0; 1]$.*

**Lời giải.** Từ (i) có $f(0) = 0$, $f(-x) = -f(x)$ và bằng quy nạp $f(nx) = nf(x)$ ($\forall n \in \mathbb{N}^*$). Với mọi $m, n \in \mathbb{N}^*$:

$$m f\!\left(\frac{n}{m}x\right) = f(nx) = nf(x) \Rightarrow f\!\left(\frac{n}{m}x\right) = \frac{n}{m}f(x).$$

Do đó với mọi số hữu tỉ $r \in \mathbb{Q}$ và mọi $x \in \mathbb{R}$, ta luôn có $f(rx) = rf(x) \quad (1)$.

Từ (ii), với $x \in [0; 1]$ thì $1 - x \in [0; 1]$ nên $f(1 - x) \le M \Leftrightarrow f(1) - f(x) \le M \Leftrightarrow f(1) - M \le f(x) \le M$.

Đặt $N = \max\{|M|;\, |M - f(1)|\}$, suy ra $|f(x)| \le N, \ \forall x \in [0; 1]$. Vì $f$ lẻ nên $|f(x)| \le N, \ \forall x \in [-1; 1] \quad (2)$.

Với $x$ tùy ý, chọn số hữu tỉ dương $r \ge |x|$. Khi đó $\left|\dfrac{x}{r}\right| \le 1$, nên theo $(1)$ và $(2)$:

$$\left|f\!\left(\frac{x}{r}\right)\right| \le N \Rightarrow \frac{1}{r}|f(x)| \le N \Rightarrow |f(x)| \le Nr.$$

Cho $r \to |x|$ ta được $|f(x)| \le N|x|$, suy ra $\lim_{x \to 0} f(x) = 0$. Đặt $c = f(1)$, khi đó $f(r) = cr$ ($\forall r \in \mathbb{Q}$). Với $x_0$ tùy ý, khi $x \to x_0$ thì $x - x_0 \to 0$ nên:

$$\lim_{x \to x_0} f(x) = f(x_0) + \lim_{x \to x_0} f(x - x_0) = f(x_0) \qquad (3).$$

Với $x \in \mathbb{R}$ bất kì, chọn dãy hữu tỉ $\{r_n\}$ hội tụ về $x$. Theo $(3)$ ta có:

$$f(x) = \lim_{n \to \infty} f(r_n) = \lim_{n \to \infty} (c r_n) = cx = f(1) \cdot x.$$

Thử lại thấy hàm $f(x) = cx$ (với $c \in \mathbb{R}$ tùy ý) thỏa mãn yêu cầu. $\square$

### Bài toán 5

*Tồn tại hay không hàm số $f : \mathbb{R} \to \mathbb{R}$ không phải hàm hằng thỏa mãn $(f(x) - f(y))^2 \le |x - y|^3, \ \forall x, y \in \mathbb{R}$?*

**Lời giải.** Với mọi $x \neq y$, chia hai vế cho $(x - y)^2$:

$$\frac{(f(x) - f(y))^2}{(x - y)^2} \le |x - y| \Rightarrow \left|\frac{f(x) - f(y)}{x - y}\right| \le |x - y|^{\frac{1}{2}} \qquad (4).$$

Cố định $x$ và cho $y \to x$ trong $(4)$ thu được $f'(x) = 0$ với mọi $x \in \mathbb{R}$, suy ra $f$ là hàm hằng. Vậy không tồn tại hàm $f$ thỏa mãn đề bài. $\square$

### Bài toán 6

*Xác định tất cả cặp hàm $f, g : \mathbb{R} \to \mathbb{R}$ thỏa mãn đồng thời:*
- *(i) $2f(x) - g(x) = f(y) - y, \ \forall x, y \in \mathbb{R}$,*
- *(ii) $f(x) \cdot g(x) \ge x + 1, \ \forall x \in \mathbb{R}$.*

**Lời giải.** Thay $y = x$ vào (i) được $2f(x) - g(x) = f(x) - x \Rightarrow f(x) = g(x) - x$. Thay lại vào (i):

$$2(g(x) - x) - g(x) = (g(y) - y) - y \Rightarrow g(x) = 2x - 2y + g(y), \quad \forall x, y \in \mathbb{R}.$$

Cho $y = 0$ và đặt $b = g(0)$ ta có $g(x) = 2x + b$ và $f(x) = x + b$. Thay vào (ii):

$$(x + b)(2x + b) \ge x + 1 \Leftrightarrow 2x^2 + (3b - 1)x + b^2 - 1 \ge 0, \quad \forall x \in \mathbb{R}.$$

Điều kiện là $\Delta = (3b - 1)^2 - 8(b^2 - 1) = (b - 3)^2 \le 0 \Leftrightarrow b = 3$.

Thử lại với $f(x) = x + 3$ và $g(x) = 2x + 3$, ta có $2f(x) - g(x) = 3 = f(y) - y$, thỏa mãn cả (i) và (ii). Vậy cặp hàm duy nhất là $f(x) = x + 3$, $g(x) = 2x + 3$. $\square$

### Bài tập

**Bài 1.** Cho hàm số $f(x)$ xác định trên $[0; 1]$ thỏa mãn $f(0) = f(1) = 0$ và $f\!\left(\dfrac{x + y}{2}\right) \le f(x) + f(y), \ \forall x, y \in [0; 1]$.
1. Chứng minh phương trình $f(x) = 0$ có vô số nghiệm trên $[0; 1]$.
2. Tồn tại hay không hàm số xác định trên $[0; 1]$ thỏa mãn các điều kiện trên và không đồng nhất bằng $0$?

**Bài 2.** Cho hàm số $f(x)$ xác định trên $[0; 1]$ thỏa mãn: (i) $f(1) = 1$; (ii) $f(x) \ge 0, \ \forall x \in [0; 1]$; (iii) Nếu $x, y, x + y \in [0; 1]$ thì $f(x + y) \ge f(x) + f(y)$. Chứng minh rằng $f(x) \le 2x, \ \forall x \in [0; 1]$.

**Bài 3.** Cho hai hàm số $f(x), g(x)$ xác định trên $\mathbb{R}$ thỏa mãn: tồn tại $a \neq 0$ sao cho với mọi $x \in \mathbb{R}$:
- (i) $f(x + a) = f(x) + g(x)$,
- (ii) $f(x) = 1$ nếu $0 \le x \le a$,
- (iii) $g(x + na) = \begin{cases} g(x) & \text{khi } n \text{ chẵn} \\ -g(x) & \text{khi } n \text{ lẻ.} \end{cases}$
Chứng minh rằng nếu $|g(x)| \le 1$ với mọi $x \in \mathbb{R}$ thì $0 \le f(x) \le 2, \ \forall x \in \mathbb{R}$.

**Bài 4.** Cho $M, a > 0$. Tìm các hàm số $f, g : \mathbb{R} \to \mathbb{R}$ thỏa mãn $|f(y) - f(x) - g(x)(x - y)| \le M|x - y|^{2 + a}, \ \forall x, y \in \mathbb{R}$.
