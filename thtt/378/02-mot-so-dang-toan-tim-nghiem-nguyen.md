---
layout: thtt_article
title: "Một số dạng toán tìm nghiệm nguyên của phương trình bậc hai hai ẩn"
slug: "02-mot-so-dang-toan-tim-nghiem-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Cao Ngọc Toản (GV Trường THPT Tam Giang – Phong Điền, Thừa Thiên – Huế)"
issue: 378
month: "12"
year: 2008
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/378/02-mot-so-dang-toan-tim-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Phương trình bậc hai hai ẩn $(x ; y)$ có dạng tổng quát như sau:
$$f(x, y) = ax^2 + by^2 + cxy + dx + ey + g = 0, \quad \text{trong đó } a^2 + b^2 > 0.$$

Bài toán tìm nghiệm nguyên của phương trình (PT) dạng này thường gặp trong các đề thi chọn học sinh giỏi lớp 9 và các đề thi vào lớp 10 chuyên Trung học phổ thông. Trong bài viết này, chúng tôi giới thiệu với bạn đọc phương pháp giải cho một số trường hợp riêng của bài toán này. Chúng ta lần lượt xét theo các dạng sau:

## 1. Dạng 1: $a = 0$ hoặc $b = 0$, $a, c, d, e, g \ne 0$

Chẳng hạn, $b = 0$, khi đó PT có dạng
$$f(x, y) = ax^2 + cxy + dx + ey + g = 0 \Leftrightarrow y(cx + e) = -(ax^2 + dx + g)$$
$$\Leftrightarrow \text{hoặc } cx + e = ax^2 + dx + g = 0,\ y \text{ bất kì} \quad \text{hoặc } y = -\frac{ax^2 + dx + g}{cx + e},\ cx + e \ne 0.$$

Từ đây biện luận để tìm được $x, y \in \mathbb{Z}$ thoả mãn phương trình đã cho.

### Thí dụ 1

*Tìm nghiệm nguyên của phương trình*
$$4x^2 + 2xy + 4x + y + 3 = 0. \qquad (1)$$

**Lời giải.** PT $(1)$ tương đương với $y(2x + 1) = -(3 + 4x^2 + 4x)$
$$\Leftrightarrow \text{hoặc } 2x + 1 = -(3 + 4x^2 + 4x) = 0,\ y \text{ bất kì} \quad \text{hoặc } y = -\frac{4x^2 + 4x + 3}{2x + 1},\ 2x + 1 \ne 0.$$

- Nếu $2x + 1 = -(3 + 4x^2 + 4x) = 0$ thì $2x^2 + 3x + 2 = 0$. Phương trình trên không có nghiệm nguyên nên trường hợp này PT $(1)$ không có nghiệm nguyên.
- Nếu $y = -\dfrac{4x^2 + 4x + 3}{2x + 1} = -2x - 1 - \dfrac{2}{2x + 1}$ thì do $y \in \mathbb{Z}$ nên $2x + 1$ là ước của $2$, suy ra $2x + 1$ nhận các giá trị là $1$ hoặc $-1$. Từ đó $x = 0$ hoặc $x = -1$, dẫn đến $y = -3$ hoặc $y = 3$.

Vậy PT đã cho có hai cặp nghiệm nguyên $(x ; y)$ là $(0 ; -3)$ và $(-1 ; 3)$. $\square$ *(Chú ý: bản in gốc ghi nhầm $(-1 ; 2)$ ở dòng kết luận, giá trị đúng khi $x = -1$ là $y = -2(-1)-1-\frac{2}{-1} = 3$.)*

## 2. Dạng 2: Với $ab > 0$, $c = 0$, $de \ne 0$

Khi đó PT có dạng
$$f(x, y) = ax^2 + by^2 + dx + ey + g = 0 \Leftrightarrow a\left(x^2 + \frac{d}{a}x + \frac{d^2}{4a^2}\right) + by^2 + ey + g - \frac{d^2}{4a} = 0$$
$$\Leftrightarrow by^2 + ey + \frac{4ag - d^2}{4a} = -a\left(x + \frac{d}{2a}\right)^2.$$

Từ đây biện luận để tìm được $y \in \mathbb{Z}$, do đó tính được $x \in \mathbb{Z}$.

### Thí dụ 2

*Tìm nghiệm nguyên của phương trình*
$$3x^2 + 4y^2 + 6x + 3y - 4 = 0. \qquad (2)$$

**Lời giải.** PT $(2)$ tương đương với
$$3(x^2 + 2x + 1) + 4y^2 + 3y - 7 = 0 \Leftrightarrow (y - 1)(4y + 7) = -3(x + 1)^2 \le 0. \qquad (*)$$

Suy ra $-\dfrac{7}{4} \le y \le 1$. Vì $y \in \mathbb{Z}$ nên $y \in \{-1 ; 0 ; 1\}$. Kết hợp với $(*)$ ta có:
- Nếu $y = -1$ thì $(x + 1)^2 = 2 \Rightarrow x = -1 \pm \sqrt{2}$ (loại).
- Nếu $y = 0$ thì $(x + 1)^2 = \dfrac{7}{3} \Rightarrow x = -1 \pm \sqrt{\dfrac{7}{3}}$ (loại).
- Nếu $y = 1$ thì $(x + 1)^2 = 0 \Rightarrow x = -1$ (thoả mãn).

Vậy PT $(2)$ có một nghiệm nguyên là $(x ; y) = (-1 ; 1)$. $\square$

## 3. Dạng 3: Với $4ab - c^2 > 0$, $ce \ne 0$, $d = 0$

Khi đó PT có dạng
$$f(x ; y) = ax^2 + by^2 + cxy + ey + g = 0 \Leftrightarrow a\left(x^2 + \frac{c}{a}xy + \frac{c^2 y^2}{4a^2}\right) - \frac{c^2 y^2}{4a} + by^2 + ey + g = 0$$
$$\Leftrightarrow \frac{4ab - c^2}{4a}y^2 + ey + g = -a\left(x + \frac{cy}{2a}\right)^2.$$

Từ đây biện luận để tìm được $y \in \mathbb{Z}$, từ đó tính được $x \in \mathbb{Z}$.

### Thí dụ 3

*Tìm nghiệm nguyên của phương trình*
$$x^2 + 2y^2 + 2xy + 3y - 4 = 0. \qquad (3)$$

**Lời giải.** PT $(3)$ tương đương với
$$(x^2 + 2xy + y^2) + y^2 + 3y - 4 = 0 \Leftrightarrow (y + 4)(y - 1) = -(x + y)^2 \le 0. \qquad (*)$$

Suy ra $-4 \le y \le 1$. Vì $y \in \mathbb{Z}$ nên $y \in \{-4 ; -3 ; -2 ; -1 ; 0 ; 1\}$.

Kết hợp với $(*)$, tìm được các cặp nghiệm nguyên $(x ; y)$ của PT $(3)$ là $(4 ; -4)$, $(1 ; -3)$, $(5 ; -3)$, $(-2 ; 0)$, $(2 ; 0)$, $(-1 ; 1)$. $\square$

## 4. Dạng 4: Với $c^2 - 4ab < 0$, $(cd - 2ae)^2 \ge (c^2 - 4ab)(d^2 - 4ag)$, $cde \ne 0$

Khi đó viết PT ban đầu dưới dạng sau:
$$f(x ; y) = ax^2 + (cy + d)x + by^2 + ey + g = 0.$$

Coi đây là một phương trình bậc hai ẩn $x$, với
$$\Delta = (cy + d)^2 - 4a(by^2 + ey + g) = (c^2 - 4ab)y^2 + 2(cd - 2ae)y + d^2 - 4ag.$$

Từ đây xét $\Delta \ge 0$ để tìm được $y \in \mathbb{Z}$, sau đó suy ra $x \in \mathbb{Z}$.

### Thí dụ 4

*Tìm nghiệm nguyên của phương trình*
$$x^2 + 2y^2 - 2xy + 3x - 3y + 2 = 0. \qquad (4)$$

**Lời giải.** PT $(4)$ tương đương với
$$x^2 + (3 - 2y)x + 2y^2 - 3y + 2 = 0. \qquad (*)$$

Coi PT trên là một PT bậc hai ẩn $x$ với $\Delta = (3 - 2y)^2 - 4(2y^2 - 3y + 2) = 1 - 4y^2$.

Để PT $(*)$ có nghiệm thì $\Delta \ge 0 \Leftrightarrow 4y^2 - 1 \le 0 \Leftrightarrow (2y + 1)(2y - 1) \le 0 \Leftrightarrow -\dfrac{1}{2} \le y \le \dfrac{1}{2}$.

Vì $y \in \mathbb{Z}$ nên $y = 0$. Thay vào $(*)$ ta được $x^2 + 3x + 2 = 0 \Leftrightarrow x = -1$ hoặc $x = -2$.

Vậy PT $(4)$ có hai nghiệm nguyên $(x ; y)$ là $(-1 ; 0)$ và $(-2 ; 0)$. $\square$

**Nhận xét.** Phương pháp giải của dạng 4 có thể sử dụng để giải các bài toán thuộc các dạng 1, dạng 2 và dạng 3.

## Bài tập luyện tập

Tìm nghiệm nguyên của một số phương trình dưới đây:
- a) $3y^2 - xy - 2x + y + 1 = 0$.
- b) $2x^2 + 5y^2 - 8x + 3y = 0$.
- c) $2x^2 + y^2 - 2xy + y = 0$.
- d) $x^2 + y^2 + 1 = x + y + xy$.
- e) $4x^4 + 3y^4 + 3x^2 + 6y^2 - 10 = 0$.
- g) $2x^4 + 5y^4 = 12x^2 + 7y^2 - 12$.
- h) $x^2 + 2y^2 + 2xy + 4x + 9y + 3 = 0$.
- i) $2x^4 - 2x^2 y + y^2 - 64 = 0$.
- k) $x^4 y^4 - 2x^2 y^2 = x^4 + 8y^4$.
