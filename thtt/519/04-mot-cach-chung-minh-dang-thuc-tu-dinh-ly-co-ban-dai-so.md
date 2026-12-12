---
layout: thtt_article
title: "Một cách chứng minh đẳng thức từ định lý cơ bản của đại số"
slug: "04-mot-cach-chung-minh-dang-thuc-tu-dinh-ly-co-ban-dai-so"
section: "Bạn đọc tìm tòi"
author: "Dương Văn Duy (GV THPT Nguyên Hồng, Bắc Giang)"
issue: 519
month: 9
year: 2020
magazine_pages: "16–17"
pages: "16–17"
lang: vi
permalink: /thtt/519/04-mot-cach-chung-minh-dang-thuc-tu-dinh-ly-co-ban-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Theo hệ quả của định lý cơ bản của đại số: phương trình đại số bậc $n$ dạng $a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0 = 0$ ($a_i \in \mathbb{R}$) không thể có quá $n$ nghiệm thực phân biệt nếu không đồng nhất bằng $0$. Do đó:

> Nếu đa thức $f(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ ($a_i \in \mathbb{R}$) có ít nhất $n + 1$ nghiệm phân biệt thì $f(x) \equiv 0$.

Vận dụng tính chất này giúp chứng minh gọn nhiều đẳng thức đại số.

### Thí dụ 1

Chứng minh rằng:
$$(a - b)(1 + bc)(1 + ac) + (b - c)(1 + ab)(1 + ac) + (c - a)(1 + ab)(1 + bc) = (a - b)(b - c)(c - a).$$

**Lời giải.** Nếu $b = c$ hoặc $bc = 0$, đẳng thức hiển nhiên đúng.
Xét đa thức theo biến $a$:
$$f(a) = (a - b)(1 + bc)(1 + ac) + (b - c)(1 + ab)(1 + ac) + (c - a)(1 + ab)(1 + bc) - (a - b)(b - c)(c - a).$$
Bậc cao nhất của $a$ trong $f(a)$ không vượt quá $2$. Với $b \neq c$ và $bc \neq 0$, ta tính được ba nghiệm phân biệt $0, b, c$:
- $f(0) = -b(1 + bc) + (b - c) + c(1 + bc) + bc(b - c) = 0$;
- $f(b) = (b - c)(1 + b^2)(1 + bc) + (c - b)(1 + b^2)(1 + bc) = 0$;
- $f(c) = (c - b)(1 + cb)(1 + c^2) + (b - c)(1 + cb)(1 + c^2) = 0$.

Vì $f(a)$ có bậc không quá $2$ mà có $3$ nghiệm phân biệt nên $f(a) \equiv 0$. Đẳng thức được chứng minh.

### Thí dụ 2

Cho $a + b + c - abc = 1 - ab - bc - ac$. Chứng minh rằng:
$$4bc(1 - a^2) + 4ac(1 - b^2) + 4ab(1 - c^2) = (1 - a^2)(1 - b^2)(1 - c^2).$$

**Lời giải.** Xét đa thức bậc không quá $2$ theo biến $a$:
$$f(a) = 4bc(1 - a^2) + 4ac(1 - b^2) + 4ab(1 - c^2) - (1 - a^2)(1 - b^2)(1 - c^2).$$
- Tại $a = 0$: giả thiết cho $b + c + bc = 1 \iff (b + 1)(c + 1) = 2$, nên:
  $$f(0) = 4bc - (1 - b^2)(1 - c^2) = 4bc - 2(1 - b)(1 - c) = 2(b + c + bc) - 2 = 0.$$
- Tại $a = 1$: giả thiết cho $1 + b + c - bc = 1 - b - bc - c \iff b + c = 0$, nên:
  $$f(1) = 4c(1 - b^2) + 4b(1 - c^2) = 4(b + c) - 4bc(b + c) = 0.$$
- Tại $a = -1$: giả thiết cho $-1 + b + c + bc = 1 + b - bc + c \iff bc = 1$, nên:
  $$f(-1) = -4c(1 - b^2) - 4b(1 - c^2) = -4c - 4b + 4b^2c + 4bc^2 = -4c - 4b + 4b + 4c = 0.$$

Do $f(a) = 0$ có $3$ nghiệm phân biệt $0, 1, -1$ nên $f(a) \equiv 0$.

### Thí dụ 3

Cho $ab + bc + ac = 1$. Chứng minh rằng:
$$a + b + c - 3abc = a(b^2 + c^2) + b(a^2 + c^2) + c(a^2 + b^2).$$

**Lời giải.** Xét đa thức bậc không quá $2$ theo $a$:
$$f(a) = a + b + c - 3abc - a(b^2 + c^2) - b(a^2 + c^2) - c(a^2 + b^2).$$
- Tại $a = 0$: có $bc = 1$, nên $f(0) = b + c - bc^2 - b^2c = b + c - c - b = 0$.
- Tại $a = 1$: có $b + c = 1 - bc$, nên:
  $$f(1) = 1 + b + c - 3bc - (b^2 + c^2) - b - bc^2 - c - b^2c$$
  $$= 1 - 3bc - \left[(b + c)^2 - 2bc\right] - bc(b + c) = 1 - 3bc - \left[(1 - bc)^2 - 2bc\right] - bc(1 - bc) = 0.$$
- Tại $a = -1$: có $b + c = bc - 1$, nên:
  $$f(-1) = -1 + 3bc + b + c + b^2 + c^2 - bc^2 - b - c - b^2c$$
  $$= -1 + bc + (b + c)^2 - bc(b + c) = -1 + bc + (bc - 1)^2 - bc(bc - 1) = 0.$$

Vậy $f(a) = 0$ có $3$ nghiệm phân biệt, suy ra $f(a) \equiv 0$.

### Thí dụ 4

Cho ba số $a, b, c \neq 0$ thỏa mãn:
$$\begin{cases} ayz + bxz + cxy = 0 \\ \dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1. \end{cases}$$
Chứng minh rằng $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1$.

**Lời giải.** Trường hợp $b = c$ dễ kiểm tra trực tiếp. Với $b \neq c$, xét đa thức bậc $2$ theo $x$:
$$f(x) = \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} - 1.$$
- Tại $x = 0$: giả thiết cho $yz = 0$ và $\dfrac{y}{b} + \dfrac{z}{c} = 1$, suy ra:
  $$f(0) = \frac{y^2}{b^2} + \frac{z^2}{c^2} - 1 = \left(\frac{y}{b} + \frac{z}{c}\right)^2 - 2\frac{yz}{bc} - 1 = 1^2 - 1 = 0.$$
- Tại $x = a$: giả thiết cho $\begin{cases} ayz + abz + acy = 0 \\ \dfrac{y}{b} + \dfrac{z}{c} = 0 \end{cases} \iff \begin{cases} cy + bz = 0 \\ yz = 0 \end{cases} \iff y = z = 0$, nên $f(a) = \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 0$.
- Tại $x = b$: giả thiết cho $\begin{cases} \dfrac{y}{b} + \dfrac{z}{c} = 1 - \dfrac{b}{a} \\ \dfrac{y}{b}\cdot\dfrac{z}{c} = \dfrac{b}{a}\left(\dfrac{b}{a} - 1\right) \end{cases}$, suy ra:
  $$f(b) = \frac{b^2}{a^2} + \left(\frac{y}{b} + \frac{z}{c}\right)^2 - 2\frac{y}{b}\cdot\frac{z}{c} - 1 = \frac{b^2}{a^2} + \left(1 - \frac{b}{a}\right)^2 - 2\frac{b}{a}\left(\frac{b}{a} - 1\right) - 1 = 0.$$

Do $f(x) = 0$ có $3$ nghiệm phân biệt $0, a, b$, suy ra $f(x) \equiv 0$.

### Bài tập tương tự

**Bài 1.** Cho $ab + bc + ac = 1$. Chứng minh rằng:
$$4abc = a(1 - b^2)(1 - c^2) + b(1 - c^2)(1 - a^2) + c(1 - a^2)(1 - b^2).$$

**Bài 2.** Cho $a + b + c = abc$. Chứng minh rằng:
$$abc(ab + bc + ac - 1) = a(b^2 + c^2) + b(c^2 + a^2) + c(a^2 + b^2).$$

**Bài 3.** Cho $a, b, c \neq 0$ thỏa mãn $a + b + c = x + y + z = \dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 0$. Chứng minh rằng $xa^2 + yb^2 + zc^2 = 0$.
