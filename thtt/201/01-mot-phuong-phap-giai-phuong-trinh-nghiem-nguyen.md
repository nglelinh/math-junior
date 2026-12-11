---
layout: thtt_article
title: "Một phương pháp giải phương trình nghiệm nguyên"
slug: "01-mot-phuong-phap-giai-phuong-trinh-nghiem-nguyen"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn"
issue: 201
month: "3"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/201/01-mot-phuong-phap-giai-phuong-trinh-nghiem-nguyen/
---

Qua bài viết này tôi muốn trao đổi cùng bạn đọc một phương pháp giải phương trình nghiệm nguyên. Tôi nghĩ rằng phương pháp này cũng là một công cụ tốt để giải một lớp những bài toán về phương trình nghiệm nguyên. Tạm đặt cho nó cái tên là Phương pháp *"khử ẩn"*.

Ta sử dụng tính chất lũy thừa cùng bậc của các số nguyên liên tiếp hoặc tích các số nguyên liên tiếp... để đưa phương trình nghiệm nguyên cần giải về dạng phương trình khác ít ẩn hơn và quen thuộc hơn. Từ đó, dễ dàng tìm được nghiệm nguyên của phương trình đã cho.

Thường vận dụng hai nhận xét sau:

a) $X^n < Y^n < (X + a)^n$ ($a \in \mathbb{Z}^+$) $\Rightarrow Y^n = (X + a + i)^n$ (hay $Y^n = (X + i)^n$) với $i = 1; 2; \dots; a - 1$.

b) $X(X + 1)\dots(X + n) < Y(Y + 1)\dots(Y + n) < (X + a)(X + a + 1)\dots(X + a + n)$ ($a \in \mathbb{Z}$) $\Rightarrow Y(Y + 1)\dots(Y + n) = (X + i)(X + i + 1)\dots(X + i + n)$ với $i = 1; 2; \dots; a - 1$.

Sau đây là một số bài toán minh họa.

---

### Bài 1

Giải phương trình nghiệm nguyên:
$$1 + x + x^2 + x^3 = y^3 \qquad (1)$$
*(Đề thi học sinh giỏi toán cấp II toàn quốc bảng A năm 1992)*

**Giải:** Ta có:
$$x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0;$$
$$5x^2 + 11x + 7 = 5\left(x + \frac{11}{10}\right)^2 + \frac{19}{20} > 0$$
nên:
$$(1 + x + x^2 + x^3) - (x^2 + x + 1) < 1 + x + x^2 + x^3 < (1 + x + x^2 + x^3) + (5x^2 + 11x + 7)$$
Do đó $x^3 < y^3 < (x + 2)^3 \Rightarrow y^3 = (x + 1)^3$.

Kết hợp $(1)$ ta có:
$$(x + 1)^3 = 1 + x + x^2 + x^3 \Rightarrow x(x + 1) = 0 \Rightarrow \begin{cases} x = 0 \\ \text{hoặc } x = -1. \end{cases}$$

Nghiệm nguyên của phương trình đã cho là: $(0; 1)$ và $(-1; 0)$.

---

### Bài 2

Giải phương trình nghiệm nguyên:
$$x^3 - y^3 - 2y^2 - 3y - 1 = 0 \qquad (2)$$

**Giải:**
$$(2) \Leftrightarrow x^3 = y^3 + 2y^2 + 3y + 1 \qquad (*)$$
Ta có $y^2 \ge 0$; $5y^2 + 2 > 0$ nên:
$$(y^3 + 2y^2 + 3y + 1) - (5y^2 + 2) < y^3 + 2y^2 + 3y + 1 \le (y^3 + 2y^2 + 3y + 1) + y^2$$
Do đó $(y - 1)^3 < x^3 \le (y + 1)^3 \Rightarrow x^3 = y^3$ hoặc $x^3 = (y + 1)^3$.

- $x^3 = y^3$. Kết hợp với $(*)$ ta có: $2y^2 + 3y + 1 = 0 \Rightarrow y = -1$; $y = \dfrac{-1}{2}$ (loại). Với $y = -1 \Rightarrow x = -1$.
- $x^3 = (y + 1)^3$. Phối hợp với $(*) \Rightarrow y^2 = 0 \Rightarrow y = 0$, lúc đó $x = 1$.

Nghiệm nguyên của phương trình đã cho là $(-1; -1)$ và $(1; 0)$.

---

### Bài 3

Giải phương trình nghiệm nguyên:
$$x^4 - y^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1 = 0 \qquad (3)$$

**Giải:**
$$(3) \Leftrightarrow y^4 = x^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1 \qquad (**)$$
Ta có $3x^2 + 4z^2 + 1 > 0$; $x^2 + 3 > 0$ nên:
$$(x^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1) - (3x^2 + 4z^2 + 1) < (x^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1) + (x^2 + 3)$$
Do đó $(x^2 + z^2)^2 < (y^2)^2 < (x^2 + z^2 + 2)^2 \Rightarrow (y^2)^2 = (x^2 + z^2 + 1)^2$.

Phối hợp với $(**)$ ta có: $x^2 + 2z^2 = 0 \Rightarrow x = z = 0$. Từ đó có $y = \pm 1$.

Nghiệm nguyên của phương trình trên là $(0; 1; 0)$ và $(0; -1; 0)$.

---

### Bài 4

Giải phương trình nghiệm nguyên:
$$x^4 + x^2 - y^2 + y + 10 = 0 \qquad (4)$$

**Giải:**
$$(4) \Leftrightarrow y(y - 1) = x^4 + x^2 + 10 \qquad (***)$$
Ta có:
$$x^4 + x^2 < x^4 + x^2 + 10 < (x^4 + x^2 + 10) + (6x^2 + 2)$$
Do đó:
$$x^2(x^2 + 1) < y(y - 1) < (x^2 + 3)(x^2 + 4)$$
$$\Rightarrow \left[\begin{aligned} y(y - 1) &= (x^2 + 1)(x^2 + 2) \\ y(y - 1) &= (x^2 + 2)(x^2 + 3) \end{aligned}\right.$$

Kết hợp với $(***) \Rightarrow \left[\begin{aligned} x^2 &= 4 \\ x^2 &= 1 \end{aligned}\right. \Rightarrow x = 2;\ x = -2;\ x = 1;\ x = -1$.

Từ đó tìm được nghiệm nguyên của phương trình $(4)$.

---

### Bài tập tự luyện

Để làm quen với phương pháp giải trên, các bạn hãy giải các phương trình nghiệm nguyên sau:

1. $y^3 - x^3 = 3x$
2. $(x - 2)^4 - x^4 = y^3$
3. $y^3 = x^3 + 2x + 1$
4. $x^6 - 4y^3 - 4y^4 = 2 + 3y + 6y^2$.

Tin chắc rằng sẽ có nhiều thú vị đến với bạn về Phương trình nghiệm nguyên.
