---
layout: thtt_article
title: "Ứng dụng nguyên lý kẹp vào giải phương trình nghiệm nguyên"
slug: 02-ung-dung-nguyen-ly-kep-vao-giai-phuong-trinh-nghiem-nguyen
section: "Dành cho Trung học cơ sở"
author: "Hoàng Thuật (GV THCS Nguyễn Trực, Thanh Oai, Hà Nội)"
issue: 477
month: "03"
year: 2017
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/477/02-ung-dung-nguyen-ly-kep-vao-giai-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ta thấy phương trình đa biến khi giải trên tập số thực thì rất khó có thể giải được, đôi khi ta bế tắc, nhưng sự kì diệu là với các phương trình đa biến đó trên tập số nguyên thì ta lại dễ dàng giải được. Nguyên lí kẹp là một công cụ hữu hiệu để giải phương trình nghiệm nguyên.

## 1. Cơ sở lý thuyết

Cho $x, y, n \in \mathbb{N}^*$, khi đó ta có:

a) $x < y < x + 2 \Rightarrow y = x + 1$.

b) $x^n < y^n < (x + 2)^n \Rightarrow y^n = (x + 1)^n$.

c) $x(x + 1) < y(y + 1) < (x + 2)(x + 3) \Rightarrow y = x + 1$.

## 2. Nhận dạng bài toán áp dụng

Những phương trình nghiệm nguyên đa biến đồng bậc hoặc có thể đưa về đồng bậc thì có thể áp dụng nguyên lí kẹp để giải.

Sau đây là những ví dụ minh họa.

## 3. Bài tập áp dụng

### Bài 1
Tìm nghiệm nguyên của phương trình:
$$x^4 - y^4 = 3y^2 + 1 \quad (1)$$

**Lời giải.** $\text{PT }(1) \Leftrightarrow x^4 = y^4 + 3y^2 + 1 \Leftrightarrow (x^2)^2 = (y^2)^2 + 3y^2 + 1$.

- Xét hiệu:
$$x^4 - (y^2 + 1)^2 = y^4 + 3y^2 + 1 - y^4 - 2y^2 - 1 = y^2 \ge 0 \quad (2)$$
- Xét hiệu:
$$(y^2 + 2)^2 - x^4 = y^4 + 4y^2 + 4 - y^4 - 3y^2 - 1 = y^2 + 3 > 0 \quad (3)$$

Từ $(2)$ và $(3)$ suy ra: $(y^2 + 1)^2 \le x^4 < (y^2 + 2)^2$, kết hợp với $x, y \in \mathbb{Z}$ ta được $x^4 = (y^2 + 1)^2$.

Khi đó ta có phương trình:
$$(y^2 + 1)^2 = y^4 + 3y^2 + 1 \Leftrightarrow y^4 + 2y^2 + 1 = y^4 + 3y^2 + 1 \Leftrightarrow y = 0 \Rightarrow x = \pm 1.$$

Vậy nghiệm $(x; y)$ của phương trình là: $(1; 0)$ và $(-1; 0)$.

*(Ghi chú biên tập: Trong bản in có lỗi in ấn "$y = 0 \Rightarrow x = 0$", kết quả đúng là $x = \pm 1$ như dòng kết luận.)*

### Bài 2
Tìm nghiệm nguyên của phương trình:
$$x^4 + x^2 - y^2 + y + 10 = 0 \quad (*)$$

**Lời giải.**
$$\text{PT }(*) \Leftrightarrow x^4 + x^2 + 10 = y^2 - y = y(y - 1) > x^2(x^2 + 1) \quad (1)$$

Xét hiệu:
$$(x^2 + 3)(x^2 + 4) - y(y - 1) = 6x^2 + 2 > 0, \ \forall x \in \mathbb{Z} \Rightarrow y(y - 1) < (x^2 + 3)(x^2 + 4) \quad (2)$$

Từ $(1)$, $(2)$ suy ra $x^2(x^2 + 1) < y(y - 1) < (x^2 + 3)(x^2 + 4)$, kết hợp với $x, y \in \mathbb{Z}$ ta được:
$$\left[\begin{array}{l} (y - 1)y = (x^2 + 2)(x^2 + 1) \\ (y - 1)y = (x^2 + 2)(x^2 + 3) \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^4 + x^2 + 10 = x^4 + 3x^2 + 2 \\ x^4 + x^2 + 10 = x^4 + 5x^2 + 6 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 2x^2 = 8 \\ 4x^2 = 4 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \pm 2 \\ x = \pm 1 \end{array}\right..$$

- Với $x = \pm 2$ thì $y = 6$ hoặc $y = -5$.
- Với $x = \pm 1$ thì $y = 4$ hoặc $y = -3$.

Vậy nghiệm $(x; y)$ của PT $(*)$ là: $(\pm 2; 6); (\pm 2; -5); (\pm 1; 4); (\pm 1; -3)$.

### Bài 3
Giải phương trình nghiệm nguyên:
$$y^3 = x^3 + x^2 + x + 1.$$

**Lời giải.** Ta thấy $x^2 + x + 1 > 0 \ \forall x$ mà $y^3 = x^3 + x^2 + x + 1$ suy ra $x^3 < y^3 \quad (1)$.

Xét hiệu:
$$(x + 2)^3 - y^3 = 5x^2 + 11x + 7 = 5\left[\left(x + \frac{11}{10}\right)^2 + \frac{19}{100}\right] > 0, \ \forall x \Rightarrow (x + 2)^3 > y^3 \quad (2)$$

Từ $(1)$ và $(2)$ ta có: $x^3 < y^3 < (x + 2)^3$, mà $x, y$ là các số nguyên nên suy ra $y = x + 1$. Từ đó ta có:
$$x^3 + x^2 + x + 1 = (x + 1)^3$$
ta thu được $x = 0, y = 1$ hoặc $x = -1, y = 0$.

Vậy nghiệm $(x; y)$ là: $(0; 1); (-1; 0)$.

### Bài 4
Giải phương trình nghiệm nguyên:
$$(x + 1)^4 - (x - 1)^4 = y^3.$$

*(Ghi chú: Bản in đề ghi $y^4$, nhưng lời giải giải cho $y^3$.)*

**Lời giải.** Khai triển và rút gọn phương trình ta thu được: $8x^3 + 8x = y^3$. Ta xét các trường hợp đối với $x$:

- TH1: Nếu $x = 0$ thì $y = 0$.
- TH2: Nếu $x \ge 1$ thì $8x^3 + 8x > 8x^3$ hay $y^3 > (2x)^3$.
  Xét hiệu: $(2x + 1)^3 - y^3 = 12x^2 - 2x + 1 > 0$ với mọi $x \ge 1$, suy ra: $y^3 < (2x + 1)^3$.
  Vậy $(2x)^3 < y^3 < (2x + 1)^3$ mà $x, y$ là các số nguyên nên không tồn tại $y$.
- TH3: Nếu $x \le -1$ thì đánh giá hoàn toàn tương tự ta thu được:
  $$(2x - 1)^3 < y^3 < (2x)^3$$
  ta cũng suy ra không tồn tại $y$.

Vậy $(x; y) = (0; 0)$.

### Bài 5
Giải phương trình nghiệm nguyên:
$$x^4 - y^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1 = 0 \quad (*)$$

**Lời giải.**
$$(*) \Leftrightarrow x^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1 = y^4 \Leftrightarrow (x^2 + z^2)^2 + 3x^2 + 4z^2 + 1 = y^4 = (y^2)^2$$
$$\Rightarrow y^4 > (x^2 + z^2)^2 \quad (1)$$

Xét hiệu:
$$(x^2 + z^2 + 2)^2 - y^4 = x^2 + 3 > 0, \ \forall x \Rightarrow y^4 < (x^2 + z^2 + 2)^2 \quad (2)$$

Từ $(1)$, $(2)$ suy ra: $(x^2 + z^2)^2 < y^4 < (x^2 + z^2 + 2)^2 \Rightarrow y^2 = x^2 + z^2 + 1$.

Từ $(*)$ ta có: $x^2 + 2z^2 = 0 \Rightarrow x = 0, z = 0$ và $y = \pm 1$.

Vậy nghiệm $(x, y, z)$ của PT $(*)$ là: $(0, 1, 0); (0, -1, 0)$.

### Bài 6
Tìm nghiệm nguyên của phương trình:
$$y^2 = 1 + x + x^2 + x^3 + x^4.$$

**Lời giải.**
- Nếu $x = 0$ thì $y = \pm 1$.
- Nếu $x \neq 0$ thì PT đã cho tương đương với:
  $$4y^2 = 4 + 4x + 4x^2 + 4x^3 + 4x^4 \Leftrightarrow 4y^2 = (2x^2 + x)^2 + 3x^2 + 4x + 4 > (2x^2 + x)^2 \quad (\text{do } x \neq 0) \quad (1)$$
  Ta lại có:
  $$4y^2 = 4x^4 + 4x^3 + 4x^2 + 4x + 4 = (2x^2 + x + 2)^2 - 5x^2 \Rightarrow 4y^2 < (2x^2 + x + 2)^2 \quad (2)$$
  Từ $(1)$, $(2)$ suy ra:
  $$(2x^2 + x)^2 < 4y^2 < (2x^2 + x + 2)^2 \Rightarrow 4y^2 = (2x^2 + x + 1)^2$$
  $$\Leftrightarrow 4 + 4x + 4x^2 + 4x^3 + 4x^4 = 4x^4 + x^2 + 1 + 4x^3 + 4x^2 + 2x$$
  $$\Leftrightarrow x^2 - 2x - 3 = 0 \Leftrightarrow x = -1;\ x = 3.$$
  Với $x = -1 \Rightarrow y = \pm 1$. Với $x = 3 \Rightarrow y = \pm 11$.

Nghiệm của phương trình là: $(0, \pm 1)$, $(-1, \pm 1)$, $(3, \pm 11)$.

### Bài 7
Chứng minh với $x \in \mathbb{Z}^+$, không tồn tại $k \in \mathbb{Z}$ để $x(x + 1) = k(k + 2)$.

**Lời giải.** Giả sử tồn tại $x \in \mathbb{Z}^+$ và $k \in \mathbb{Z}$ mà $x(x + 1) = k(k + 2) \quad (1)$. Ta có:
$$(1) \Leftrightarrow x^2 + x = k^2 + 2k \Leftrightarrow x^2 + x + 1 = k^2 + 2k + 1 \Leftrightarrow x^2 + x + 1 = (k + 1)^2.$$

Mặt khác $x \in \mathbb{Z}^+$ nên:
$$\begin{cases} x^2 + x + 1 > x^2 \\ x^2 + x + 1 < (x + 1)^2 = x^2 + 2x + 1 \end{cases} \Leftrightarrow x^2 < (k + 1)^2 < (x + 1)^2 \Leftrightarrow k + 1 \in \varnothing.$$

Do đó điều giả sử là sai. Suy ra đpcm.

### Bài 8
Tìm $x \in \mathbb{Z}$ để $x^4 - x^3 + 1$ là số chính phương.

**Lời giải.** Giả sử $x^4 - x^3 + 1 = y^2 \ (y \in \mathbb{N}) \ (*)$.

- Nếu $x = 0 \Rightarrow y^2 = 1$ (đúng).
- Nếu $x = -1 \Rightarrow y^2 = 3$ (sai).
- Nếu $x = 1 \Rightarrow y^2 = 1$ (đúng).
- Nếu $x \ge 2$ từ $(*)$ có: $4y^2 = 4x^4 - 4x^3 + 4 \Rightarrow (2x^2 - x - 1)^2 < (2y)^2 < (2x^2 - x + 1)^2 \Rightarrow (2y)^2 = (2x^2 - x)^2 \Leftrightarrow 4x^4 - 4x^3 + 4 = 4x^4 - 4x^3 + x^2 \Leftrightarrow x^2 = 4 \Leftrightarrow x = \pm 2$, kết hợp điều kiện ta được $x = 2$.
- Nếu $x \le -2$, đặt $t = -x \ge 2$, khi đó $(*)$ trở thành $t^4 + t^3 + 1 = y^2 \ (t \ge 2) \Rightarrow 4y^2 = 4t^4 + 4t^3 + 4 \Rightarrow (2t^2 + t - 1)^2 < (2y)^2 < (2t^2 + t + 1)^2 \Rightarrow (2y)^2 = (2t^2 + t)^2 \Leftrightarrow 4t^4 + 4t^3 + 4 = 4t^4 + 4t^3 + t^2 \Rightarrow t = 2$. Khi đó $x = -2, y = 5$ (đúng).

Vậy $x \in \{-2; 0; 1; 2\}$ là các giá trị thỏa mãn đầu bài. *(Bản in dòng cuối viết thiếu $-2$.)*

### Bài 9
Tìm $x \in \mathbb{Z}$ để $x^4 + 2x^3 + 2x^2 + x + 3$ là số chính phương.

**Lời giải.** Đặt $x^4 + 2x^3 + 2x^2 + x + 3 = y^2 \ (y \in \mathbb{N})$ ta có:
$$y^2 = (x^2 + x)^2 + x^2 + x + 3 > (x^2 + x)^2 \quad (1)$$
(do $x^2 + x + 3 > 0$). Xét hiệu:
$$(x^2 + x + 2)^2 - y^2 = x^4 + x^2 + 4 + 2x^3 + 4x^2 + 4x - x^4 - 2x^3 - 2x^2 - x - 3 = 3x^2 + 3x + 1 > 0 \Rightarrow y^2 < (x^2 + x + 2)^2 \quad (2)$$

Từ $(1)$ và $(2)$ suy ra: $(x^2 + x)^2 < y^2 < (x^2 + x + 2)^2 \Rightarrow y^2 = (x^2 + x + 1)^2 \Leftrightarrow x^4 + 2x^3 + 2x^2 + x + 3 = x^4 + x^2 + 1 + 2x^3 + 2x^2 + 2x \Leftrightarrow x^2 + x - 2 = 0 \Leftrightarrow x = 1$ hoặc $x = -2$.

Vậy $x \in \{1; -2\}$.

### Bài 10
Cho $p$ là số nguyên tố. Tìm $p$ để tổng các ước của $p^4$ là số chính phương.

**Lời giải.** Tập các ước của $p^4$ là $\{1, p, p^2, p^3, p^4\}$.

Đặt $1 + p + p^2 + p^3 + p^4 = n^2 \ (n \in \mathbb{N}^*)$. Ta có:
$$4 + 4p + 4p^2 + 4p^3 + 4p^4 = 4n^2$$
$$\Rightarrow p^2 + 4p^3 + 4p^4 < 4n^2 < 4 + 4p + 4p^2 + 4p^3 + 4p^4 + 5p^2$$
$$\Leftrightarrow (2p^2 + p)^2 < 4n^2 < (2p^2 + p + 2)^2 \Rightarrow 4n^2 = (2p^2 + p + 1)^2.$$

Vậy $4 + 4p + 4p^2 + 4p^3 + 4p^4 = 4p^4 + p^2 + 1 + 4p^3 + 4p^2 + 2p \Leftrightarrow p^2 - 2p - 3 = 0 \Leftrightarrow p = 3$ (vì $p$ là số nguyên tố).

### Bài 11
Cho $x, y \in \mathbb{Z}$; $x, y > 1$ thỏa mãn $4x^2y^2 - 7x + 7y$ là số chính phương. Chứng minh rằng $x = y$.

**Lời giải.** Từ đầu bài suy ra $x, y \ge 2$. Xét hiệu:
$$(4x^2y^2 - 7x + 7y) - (4x^2y^2 - 4xy + 1) = 4xy - 7(x - y) - 1 = x(4y - 7) + (7y - 1) > 0$$
$$\Rightarrow 4x^2y^2 - 7x + 7y > 4x^2y^2 - 4xy + 1 = (2xy - 1)^2 \quad (1)$$

Chứng minh tương tự:
$$4x^2y^2 + 7y - 7x < (2xy + 1)^2 \quad (2)$$

Từ $(1)$ và $(2)$ suy ra: $4x^2y^2 - 7x + 7y = (2xy)^2 \Rightarrow 7x = 7y \Rightarrow x = y$ (đpcm).

### Bài 12
Chứng minh $D = n(n + 1)(n + 2)(n + 3)$ không là số chính phương, $\forall n \in \mathbb{N}^*$.

**Lời giải.** Ta có:
$$D = (n^2 + 3n)(n^2 + 3n + 2) = (n^2 + 3n)^2 + 2(n^2 + 3n)$$
$$\Rightarrow (n^2 + 3n)^2 < D < (n^2 + 3n + 1)^2.$$

Mà $(n^2 + 3n)^2$ và $(n^2 + 3n + 1)^2$ là 2 số chính phương liên tiếp $\Rightarrow D$ không là số chính phương.

### Bài 13
Cho $A = n^6 - n^4 + 2n^3 + 2n^2 \ (n \in \mathbb{N}, n > 1)$. Chứng minh $A$ không là số chính phương.

**Lời giải.** Ta có:
$$A = n^6 - n^4 + 2n^3 + 2n^2 = n^2(n + 1)^2(n^2 - 2n + 2).$$

Với $n \in \mathbb{N}$ và $n > 1$ thì:
$$\begin{cases} n^2 - 2n + 2 > (n - 1)^2 \\ n^2 - 2n + 2 < n^2 \end{cases} \Rightarrow (n - 1)^2 < n^2 - 2n + 2 < n^2.$$

Mà $(n - 1)^2$ và $n^2$ là 2 số chính phương liên tiếp nên số $n^2 - 2n + 2$ không là số chính phương.

Vậy $A$ không thể là số chính phương.
