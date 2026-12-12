---
layout: thtt_article
title: "Một số phương pháp giải phương trình bậc cao"
slug: "mot-so-phuong-phap-giai-phuong-trinh-bac-cao"
section: "Dành cho Trung học Cơ sở"
author: "Dương Văn Sơn (GV THPT Kim Liên, Nghệ An)"
issue: 588
month: 6
year: 2026
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/588/mot-so-phuong-phap-giai-phuong-trinh-bac-cao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong đề thi học sinh giỏi và đề thi vào lớp 10 THPT chuyên có một nội dung khá quan trọng, đó là dạng toán giải các phương trình bậc cao. Bài viết này sẽ giúp các em học sinh THCS nói chung và các em học sinh lớp 9 nói riêng thành thạo hơn khi giải các bài toán thuộc dạng này.

## 1. Phương trình bậc ba

### 1.1. Định nghĩa

Phương trình bậc ba ẩn $$x$$ là phương trình có dạng $$ax^3 + bx^2 + cx + d = 0$$, trong đó $$a, b, c, d$$ là các số thực cho trước và $$a \ne 0$$.

### 1.2. Một số cách giải thường dùng

#### 1.2.1. Cách 1. Đưa về phương trình tích

(Sử dụng cách giải này khi tìm được ít nhất một nghiệm $$x_0$$ của đa thức $$f(x) = ax^3 + bx^2 + cx + d$$).

- Tìm một nghiệm $$x_0$$ của phương trình:

$$ax^3 + bx^2 + cx + d = 0.$$

- Lấy $$ax^3 + bx^2 + cx + d$$ chia cho $$x - x_0$$ được thương là $$ax^2 + b_1x + c_1$$ (số dư là $$0$$).

Ta cũng có thể tìm $$b_1, c_1$$ trong thương $$ax^2 + b_1x + c_1$$ bằng lược đồ Hoorne như sau ("đầu rơi, nhân ngang, cộng chéo"):

| | $$a$$ | $$b$$ | $$c$$ | $$d$$ |
|---:|---:|---:|---:|---:|
| $$x_0$$ | $$a$$ | $$b_1$$ | $$c_1$$ | $$d_1$$ |

trong đó: $$b_1 = x_0 a + b$$; $$c_1 = x_0 b_1 + c$$; $$d_1 = x_0 c_1 + d$$.

- Khi đó:

$$ax^3 + bx^2 + cx + d = 0 \Leftrightarrow (x - x_0)(ax^2 + b_1x + c_1) = 0 \Leftrightarrow \left[\begin{array}{l} x - x_0 = 0 \\ ax^2 + b_1x + c_1 = 0. \end{array}\right.$$

- Giải phương trình $$ax^2 + b_1x + c_1 = 0$$ suy ra tập nghiệm của phương trình $$ax^3 + bx^2 + cx + d = 0$$.

**Thí dụ 1.** *Giải phương trình:* $$x^3 - 9x^2 + 23x - 15 = 0$$.

**Phân tích.**
- Phương trình có tổng các hệ số: $$a + b + c + d = 0$$ nên có một nghiệm $$x_0 = 1$$.
- Lấy $$x^3 - 9x^2 + 23x - 15$$ chia cho $$x - 1$$ được thương là $$x^2 - 8x + 15$$.

*Chú ý:* Dùng lược đồ Hoorne như sau:

| | $$1$$ | $$-9$$ | $$23$$ | $$-15$$ |
|---:|---:|---:|---:|---:|
| $$1$$ | $$1$$ | $$-8$$ | $$15$$ | $$0$$ |

**Lời giải.** Ta có:

$$x^3 - 9x^2 + 23x - 15 = 0 \Leftrightarrow (x - 1)(x^2 - 8x + 15) = 0 \Leftrightarrow \left[\begin{array}{l} x - 1 = 0 \\ x^2 - 8x + 15 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 3 \\ x = 5. \end{array}\right.$$

Vậy PT này có tập nghiệm là $$S = \{1; 3; 5\}$$.

#### 1.2.2. Cách 2. Có thể đưa về một trong hai dạng sau

- Dạng 1: $$A^3 = B^3 \Leftrightarrow A = B$$.
- Dạng 2: $$A^3 = m \Leftrightarrow A = \sqrt[3]{m}$$.

**Thí dụ 2.** *Giải các phương trình sau:*

a) $$x^3 - 3x^2 + 3x - 3 = 0$$.

b) $$-4x^3 + 3x^2 + 3x + 1 = 0$$.

**Lời giải.**

a) $$x^3 - 3x^2 + 3x - 3 = 0 \Leftrightarrow (x - 1)^3 = 2 \Leftrightarrow x - 1 = \sqrt[3]{2} \Leftrightarrow x = 1 + \sqrt[3]{2}$$.

Vậy PT này có tập nghiệm là $$S = \{1 + \sqrt[3]{2}\}$$.

b) $$-4x^3 + 3x^2 + 3x + 1 = 0 \Leftrightarrow (x + 1)^3 = (\sqrt[3]{5}x)^3 \Leftrightarrow x + 1 = \sqrt[3]{5}x \Leftrightarrow x = \dfrac{1}{\sqrt[3]{5} - 1}$$.

Vậy PT này có tập nghiệm là $$S = \left\{\dfrac{1}{\sqrt[3]{5} - 1}\right\}$$.

## 2. Phương trình bậc bốn

### 2.1. Định nghĩa

Phương trình bậc bốn ẩn $$x$$ là phương trình có dạng: $$ax^4 + bx^3 + cx^2 + dx + e = 0$$, trong đó $$a, b, c, d, e$$ là các số thực cho trước và $$a \ne 0$$.

### 2.2. Một số cách giải thường dùng

#### 2.2.1. Cách 1. Đưa về phương trình tích

(Sử dụng cách giải này khi tìm được ít nhất hai nghiệm $$x_1, x_2$$ của đa thức $$f(x) = ax^4 + bx^3 + cx^2 + dx + e$$).

- Tìm một nghiệm $$x_1$$ của phương trình $$ax^4 + bx^3 + cx^2 + dx + e = 0$$.
- Lấy $$ax^4 + bx^3 + cx^2 + dx + e$$ chia cho $$x - x_1$$ được thương là $$ax^3 + b_1x^2 + c_1x + d_1$$. Tiếp tục làm tương tự trên ta được:

$$ax^3 + b_1x^2 + c_1x + d_1 = 0 = (x - x_2)(ax^2 + b_2x + c_2).$$

*(Chú ý: Ta cũng có thể tìm $$b_1, c_1, d_1, b_2, c_2$$ bằng lược đồ Hoorne).*

- Khi đó:

$$ax^4 + bx^3 + cx^2 + dx + e = 0 \Leftrightarrow (x - x_1)(x - x_2)(ax^2 + b_2x + c_2) = 0 \Leftrightarrow \left[\begin{array}{l} x - x_1 = 0 \\ x - x_2 = 0 \\ ax^2 + b_2x + c_2 = 0. \end{array}\right.$$

- Giải phương trình $$ax^2 + b_2x + c_2 = 0$$ suy ra tập nghiệm của PT $$ax^4 + bx^3 + cx^2 + dx + e = 0$$.

**Thí dụ 3.** *Giải phương trình* $$x^4 + 2x^3 - 2x^2 - 3x + 2 = 0$$.

**Phân tích.**
- PT có tổng các hệ số bằng $$0$$ nên có một nghiệm $$x_1 = 1$$. Bằng cách thử trực tiếp, ta thấy trong các ước của $$2$$ thì $$x_2 = -2$$ cũng là một nghiệm của phương trình.
- Lấy $$f(x) = x^4 + 2x^3 - 2x^2 - 3x + 2$$ chia cho $$x - 1$$ được thương là $$x^3 + 3x^2 + x - 2$$. Tiếp tục lấy $$x^3 + 3x^2 + x - 2$$ chia cho $$x + 2$$ được thương là $$x^2 + x - 1$$.

*Chú ý:* Dùng lược đồ Hoorne ta có:

| | $$1$$ | $$2$$ | $$-2$$ | $$-3$$ | $$2$$ |
|---:|---:|---:|---:|---:|---:|
| $$1$$ | $$1$$ | $$3$$ | $$1$$ | $$-2$$ | $$0$$ |
| $$-2$$ | $$1$$ | $$1$$ | $$-1$$ | $$0$$ | |

$$\Rightarrow x^4 + 2x^3 - 2x^2 - 3x + 2 = (x - 1)(x^3 + 3x^2 + x - 2) = (x - 1)(x + 2)(x^2 + x - 1).$$

**Lời giải.** Ta có:

$$x^4 + 2x^3 - 2x^2 - 3x + 2 = 0 \Leftrightarrow (x - 1)(x + 2)(x^2 + x - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x - 1 = 0 \\ x + 2 = 0 \\ x^2 + x - 1 = 0 \end{array}\right. \Leftrightarrow x = 1, \; x = -2, \; x = \frac{-1 \pm \sqrt{5}}{2}.$$

PT có tập nghiệm là $$S = \left\{-2; 1; \dfrac{-1 - \sqrt{5}}{2}; \dfrac{-1 + \sqrt{5}}{2}\right\}$$.

#### 2.2.2. Cách 2. Đặt ẩn phụ

##### 2.2.2.1. Đặt $$t = g(x)$$ chuyển phương trình bậc bốn ẩn $$x$$ về phương trình bậc hai ẩn $$t$$

**Thí dụ 4.** *Giải phương trình* $$x^4 + 2x^3 - 2x^2 - 3x + 2 = 0$$.

**Lời giải.** Ta có:

$$x^4 + 2x^3 - 2x^2 - 3x + 2 = 0 \Leftrightarrow (x^2 + x)^2 - 3(x^2 + x) + 2 = 0 \quad (1).$$

Đặt $$t = x^2 + x$$, PT (1) trở thành:

$$
t^2 - 3t + 2 = 0 \Leftrightarrow \left[\begin{array}{l} t = 2 \\ t = 1 \end{array}\right. \Rightarrow \left[\begin{array}{l} x^2 + x = 2 \\ x^2 + x = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 + x - 2 = 0 \\ x^2 + x - 1 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x \in \{-2; 1\} \\ x \in \left\{\dfrac{-1 - \sqrt{5}}{2}; \dfrac{-1 + \sqrt{5}}{2}\right\}. \end{array}\right.
$$

Vậy PT có tập nghiệm là $$S = \left\{-2; 1; \dfrac{-1 - \sqrt{5}}{2}; \dfrac{-1 + \sqrt{5}}{2}\right\}$$.

**Thí dụ 5.** *Giải các phương trình sau:*

a) $$x^4 + 2x^3 - x^2 + 2x + 1 = 0 \quad (1)$$.

b) $$4x^4 - 4x^3 - 12x^2 + 2x + 1 = 0 \quad (2)$$.

**Lời giải.**

a) Xét hai trường hợp:

- TH1: $$x = 0$$. Khi đó PT (1) trở thành $$1 = 0$$ (vô lý) $$\Rightarrow x = 0$$ không là nghiệm của PT (1).
- TH2: $$x \ne 0$$. Khi đó:

$$(1) \Leftrightarrow x^2 + 2x - 1 + \frac{2}{x} + \frac{1}{x^2} = 0 \Leftrightarrow \left(x + \frac{1}{x}\right)^2 + 2\left(x + \frac{1}{x}\right) - 3 = 0 \quad (*).$$

Đặt $$t = x + \dfrac{1}{x}$$, PT $$(*)$$ trở thành:

$$t^2 + 2t - 3 = 0 \Leftrightarrow (t - 1)(t + 3) = 0 \text{ hay } \left(x + \frac{1}{x} - 1\right)\left(x + \frac{1}{x} + 3\right) = 0$$

$$\Leftrightarrow (x^2 - x + 1)(x^2 + 3x + 1) = 0 \Leftrightarrow x = \frac{-3 \pm \sqrt{5}}{2}.$$

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{-3 - \sqrt{5}}{2}; \dfrac{-3 + \sqrt{5}}{2}\right\}$$.

b)
- TH1: $$x = 0$$ thì PT (2) trở thành $$1 = 0$$, vô lý $$\Rightarrow x = 0$$ không là nghiệm của PT (2).
- TH2: $$x \ne 0$$. Khi đó:

$$(2) \Leftrightarrow 4x^2 - 4x - 12 + \frac{2}{x} + \frac{1}{x^2} = 0 \Leftrightarrow \left(2x - \frac{1}{x}\right)^2 - 2\left(2x - \frac{1}{x}\right) - 8 = 0 \quad (3).$$

Đặt $$t = 2x - \dfrac{1}{x}$$, PT (3) trở thành:

$$t^2 - 2t - 8 = 0 \Leftrightarrow \left[\begin{array}{l} t = 4 \\ t = -2. \end{array}\right.$$

Với $$t = 4$$ thì $$2x - \dfrac{1}{x} = 4 \Leftrightarrow 2x^2 - 4x - 1 = 0 \Leftrightarrow x = \dfrac{2 \pm \sqrt{6}}{2}$$.

Với $$t = -2$$ thì $$2x - \dfrac{1}{x} = -2 \Leftrightarrow 2x^2 + 2x - 1 = 0 \Leftrightarrow x = \dfrac{-1 \pm \sqrt{3}}{2}$$.

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{-1 - \sqrt{3}}{2}; \dfrac{2 - \sqrt{6}}{2}; \dfrac{-1 + \sqrt{3}}{2}; \dfrac{2 + \sqrt{6}}{2}\right\}$$.

##### 2.2.2.2. Đặt $$t = g(x)$$ hoặc đặt $$a = g_1(x), b = g_2(x)$$ chuyển phương trình bậc bốn ẩn $$x$$ về phương trình hai ẩn $$x$$ và $$t$$ hoặc phương trình hai ẩn $$a$$ và $$b$$ rồi đưa về một trong các dạng sau

**Dạng 1.** $$A^2 = B^2$$, rồi đưa về phương trình tích.

**Thí dụ 6.** *Giải phương trình* $$(x + 1)(x + 2)(x + 3)(x + 6) = 3x^2$$.

**Lời giải.** Ta có:

$$(x + 1)(x + 2)(x + 3)(x + 6) = 3x^2 \Leftrightarrow (x^2 + 7x + 6)(x^2 + 5x + 6) = 3x^2 \quad (1).$$

Đặt $$t = x^2 + 6x + 6$$, PT (1) trở thành:

$$(t + x)(t - x) = 3x^2 \Leftrightarrow t^2 = 4x^2 \Leftrightarrow (t + 2x)(t - 2x) = 0$$

hay

$$(x^2 + 8x + 6)(x^2 + 4x + 6) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 + 8x + 6 = 0 \\ x^2 + 4x + 6 = 0 \end{array}\right. \Leftrightarrow x = -4 \pm \sqrt{10}.$$

Vậy PT có tập nghiệm là $$S = \{-4 - \sqrt{10}; -4 + \sqrt{10}\}$$.

**Dạng 2.** $$f(u) = f(v)$$, rồi đưa về phương trình tích.

**Thí dụ 7.** *Giải phương trình* $$(x^2 - 2x - 1)^2 - 4x^2 - 25x - 5 = 0$$.

**Lời giải.** Ta có:

$$(x^2 - 2x - 1)^2 - 4x^2 - 25x - 5 = 0 \Leftrightarrow (x^2 - 2x - 1)^2 + 5(x^2 - 2x - 1) = (3x)^2 + 5(3x) \quad (1).$$

Đặt $$a = x^2 - 2x - 1$$; $$b = 3x$$ thì PT (1) trở thành:

$$a^2 + 5a = b^2 + 5b \Leftrightarrow (a - b)(a + b + 5) = 0$$

hay

$$(x^2 - 5x - 1)(x^2 + x + 4) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 - 5x - 1 = 0 \\ x^2 + x + 4 = 0 \end{array}\right. \Leftrightarrow x = \frac{5 \pm \sqrt{29}}{2}.$$

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{5 - \sqrt{29}}{2}; \dfrac{5 + \sqrt{29}}{2}\right\}$$.

**Dạng 3.** Đưa về phương trình bậc hai có $$\Delta = k^2$$.

**Thí dụ 8.** *Giải phương trình* $$x^4 - 3x^3 + 4x^2 - x - 3 = 0$$.

**Lời giải.** Ta có:

$$x^4 - 3x^3 + 4x^2 - x - 3 = 0 \Leftrightarrow x^4 + (2 - 3x)x^2 + 2x^2 - x - 3 = 0 \quad (1).$$

Đặt $$t = x^2$$ thì PT (1) trở thành:

$$t^2 + (2 - 3x)t + 2x^2 - x - 3 = 0 \quad (2).$$

Xét PT bậc hai ẩn $$t$$ ($$x$$ là tham số):

$$t^2 + (2 - 3x)t + 2x^2 - x - 3 = 0 \quad (3)$$

có:

$$\Delta = (2 - 3x)^2 - 4(2x^2 - x - 3) = (x - 4)^2.$$

Do đó:

$$(3) \Leftrightarrow \left[\begin{array}{l} t = \dfrac{3x - 2 + x - 4}{2} = 2x - 3 \\ t = \dfrac{3x - 2 - x + 4}{2} = x + 1. \end{array}\right.$$

Với $$t = 2x - 3$$ thì $$x^2 = 2x - 3 \Leftrightarrow x^2 - 2x + 3 = 0$$ (PT này vô nghiệm).

Với $$t = x + 1$$ thì $$x^2 = x + 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2}$$.

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{1 - \sqrt{5}}{2}; \dfrac{1 + \sqrt{5}}{2}\right\}$$.

**Thí dụ 9.** *Giải phương trình* $$x^4 - 2\sqrt{2}x^2 - x + 2 - \sqrt{2} = 0$$. *(Nguyên văn in nhầm "Giải bất phương trình").*

**Lời giải.** Đặt $$t = \sqrt{2}$$, PT đã cho trở thành:

$$x^4 - 2tx^2 - x + t^2 - t = 0 \Leftrightarrow t^2 - (2x^2 + 1)t + x^4 - x = 0.$$

Xét phương trình bậc hai ẩn $$t$$ ($$x$$ là tham số):

$$t^2 - (2x^2 + 1)t + x^4 - x = 0 \quad (1)$$

có:

$$\Delta = (2x^2 + 1)^2 - 4(x^4 - x) = (2x + 1)^2.$$

Do đó:

$$(1) \Leftrightarrow \left[\begin{array}{l} t = \dfrac{2x^2 + 1 + 2x + 1}{2} = x^2 + x + 1 \\ t = \dfrac{2x^2 + 1 - 2x - 1}{2} = x^2 - x. \end{array}\right.$$

Với $$t = x^2 + x + 1$$ thì $$\sqrt{2} = x^2 + x + 1 \Leftrightarrow x^2 + x + 1 - \sqrt{2} = 0 \Leftrightarrow x = \dfrac{-1 \pm \sqrt{4\sqrt{2} - 3}}{2}$$.

Với $$t = x^2 - x$$ thì $$\sqrt{2} = x^2 - x \Leftrightarrow x^2 - x - \sqrt{2} = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{1 + 4\sqrt{2}}}{2}$$.

Vậy PT có tập nghiệm là:

$$S = \left\{\frac{-1 \pm \sqrt{4\sqrt{2} - 3}}{2}; \frac{1 \pm \sqrt{1 + 4\sqrt{2}}}{2}\right\}.$$

**Dạng 4.** Đưa về phương trình đẳng cấp rồi đưa về phương trình tích.

**Thí dụ 10.** *Giải phương trình* $$x^4 + (x - 1)(x^2 - 2x + 2) = 0$$.

**Lời giải.** Ta có:

$$x^4 + (x - 1)(x^2 - 2x + 2) = 0 \Leftrightarrow x^4 + x^2(x - 1) - 2(x - 1)^2 = 0 \quad (1).$$

Đặt $$a = x^2$$; $$b = x - 1$$, PT (1) trở thành:

$$a^2 + ab - 2b^2 = 0 \Leftrightarrow (a - b)(a + 2b) = 0$$

hay

$$(x^2 - x + 1)(x^2 + 2x - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 - x + 1 = 0 \\ x^2 + 2x - 2 = 0 \end{array}\right. \Leftrightarrow x = -1 \pm \sqrt{3}.$$

Vậy PT có tập nghiệm là $$S = \{-1 - \sqrt{3}; -1 + \sqrt{3}\}$$.

#### 2.2.3. Cách 3. Đưa về dạng

$$A^2 + B^2 = 0 \Leftrightarrow A = B = 0$$, hoặc $$A^2 + B^2 + k = 0$$ với $$k \ge 0$$.

**Thí dụ 11.** *Giải các phương trình sau:*

a) $$x^4 - 4x + 3 = 0$$.

b) $$x^4 - x + 1 = 0$$.

**Lời giải.**

a) Ta có:

$$x^4 - 4x + 3 = 0 \Leftrightarrow x^4 - 2x^2 + 1 + 2(x^2 - 2x + 1) = 0$$

$$\Leftrightarrow (x^2 - 1)^2 + 2(x - 1)^2 = 0 \Leftrightarrow \left\{\begin{array}{l} x^2 - 1 = 0 \\ x - 1 = 0 \end{array}\right. \Leftrightarrow x = 1.$$

Vậy PT có tập nghiệm là $$S = \{1\}$$.

b) Ta có:

$$x^4 - x + 1 = 0 \Leftrightarrow x^4 - x^2 + \frac{1}{4} + x^2 - x + \frac{1}{4} + \frac{1}{2} = 0 \Leftrightarrow \left(x^2 - \frac{1}{2}\right)^2 + \left(x - \frac{1}{2}\right)^2 + \frac{1}{2} = 0.$$

Vì $$\left(x^2 - \dfrac{1}{2}\right)^2 + \left(x - \dfrac{1}{2}\right)^2 + \dfrac{1}{2} \ge \dfrac{1}{2}$$ với mọi $$x$$ nên phương trình này vô nghiệm.

Vậy phương trình đã cho vô nghiệm.

## 3. Phương trình bậc lớn hơn bốn

### 3.1. Định nghĩa

Phương trình bậc lớn hơn bốn ẩn $$x$$ là phương trình có dạng:

$$a_n x^n + a_{n-1} x^{n-1} + a_{n-2} x^{n-2} + \dots + a_2 x^2 + a_1 x + a_0 = 0,$$

trong đó $$n$$ là số tự nhiên lớn hơn $$4$$, $$a_n, a_{n-1}, a_{n-2}, \dots, a_2, a_1, a_0$$ là các số thực cho trước và $$a_n \ne 0$$.

### 3.2. Một số cách giải thường dùng

Phương trình bậc lớn hơn $$4$$ cũng có một số cách giải tương tự phương trình bậc $$4$$, ngoài ra cũng có thể dùng phương pháp đánh giá hai vế hoặc sử dụng tính đơn điệu của hàm số để giải.

### 3.3. Các thí dụ

**Thí dụ 12.** *Giải các phương trình sau:*

a) $$x^6 + x^4 + 2x^3 + x^2 = 2(x + 1)^3$$.

b) $$2x^5 - 5x^2 + 5x - 2 = 0$$.

c) $$x^6 - x^3 - 2x^2 - 4x - 2 = 0$$.

**Lời giải.**

a) Ta có:

$$x^6 + x^4 + 2x^3 + x^2 = 2(x + 1)^3 \Leftrightarrow x^6 + x^2(x + 1)^2 - 2(x + 1)^3 = 0 \quad (1).$$

Dễ thấy $$x = 0$$ không thỏa mãn PT đã cho $$\Rightarrow x \ne 0$$. Đặt $$a = x^2$$, $$b = x + 1$$ ($$a \ne 0$$), PT (1) trở thành:

$$a^3 + ab^2 - 2b^3 = 0 \Leftrightarrow 1 + \frac{b^2}{a^2} - \frac{2b^3}{a^3} = 0 \Leftrightarrow \left(\frac{b}{a} - 1\right)\left(\frac{-2b^2}{a^2} - \frac{b}{a} - 1\right) = 0 \Leftrightarrow \frac{b}{a} = 1$$

hay $$\dfrac{x + 1}{x^2} = 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2}$$.

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{1 - \sqrt{5}}{2}; \dfrac{1 + \sqrt{5}}{2}\right\}$$.

b) $$2x^5 - 5x^2 + 5x - 2 = 0 \quad (1)$$.

Xét hàm số $$f(x) = 2x^5 - 5x^2 + 5x - 2$$ trên $$\mathbb{R}$$. Dễ thấy: Với $$x_1, x_2 \in \mathbb{R}$$, $$x_1 < x_2 \Leftrightarrow f(x_1) < f(x_2)$$. Do đó hàm số luôn đồng biến trên $$\mathbb{R}$$.

Do đó: $$(1) \Leftrightarrow f(x) = f(1) \Leftrightarrow x = 1$$. Vậy PT đã cho có tập nghiệm là $$S = \{1\}$$.

c) Ta có:

$$x^6 - x^3 - 2x^2 - 4x - 2 = 0 \Leftrightarrow x^6 + x^2 = (x + 1)^3 + x + 1 \quad (*).$$

Xét hàm số $$f(t) = t^3 + t$$ trên $$\mathbb{R}$$. Dễ thấy: Với $$t_1, t_2 \in \mathbb{R}$$, $$t_1 < t_2 \Leftrightarrow f(t_1) < f(t_2)$$. Suy ra hàm số $$f(t)$$ đồng biến trên $$\mathbb{R}$$. Do đó:

$$(*) \Leftrightarrow f(x^2) = f(x + 1) \Leftrightarrow x^2 = x + 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{5}}{2}.$$

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{1 - \sqrt{5}}{2}; \dfrac{1 + \sqrt{5}}{2}\right\}$$.

**Thí dụ 13.** *Giải các phương trình sau:*

a) $$(x^3 + 3x^2)^3 + 28x^3 - 27x^2 + 15x = 2$$.

b) $$(x^4 - x + 1)^2 = 2x^4 + \dfrac{3x^2}{2} - x + \dfrac{21}{16}$$.

**Lời giải.**

a) Ta có:

$$(x^3 + 3x^2)^3 + 28x^3 - 27x^2 + 15x = 2 \Leftrightarrow (x^3 + 3x^2)^3 + x^3 + 3x = (1 - 3x)^3 + 1 - 3x \quad (*).$$

Xét hàm số $$f(t) = t^3 + t$$ trên $$\mathbb{R}$$. Dễ thấy: Với $$t_1, t_2 \in \mathbb{R}$$, $$t_1 < t_2 \Leftrightarrow f(t_1) < f(t_2)$$. Suy ra hàm số $$f(t)$$ đồng biến trên $$\mathbb{R}$$. Do đó:

$$(*) \Leftrightarrow f(x^3 + 3x^2) = f(1 - 3x) \Leftrightarrow x^3 + 3x^2 = 1 - 3x \Leftrightarrow (x + 1)^3 = 2 \Leftrightarrow x = -1 + \sqrt[3]{2}.$$

Vậy PT đã cho có tập nghiệm là $$S = \{-1 + \sqrt[3]{2}\}$$.

b) Phương trình đã cho tương đương với:

$$(x^4 - x + 1)^2 - (x^4 - x + 1) = \left(x^2 + \frac{5}{4}\right)^2 - \left(x^2 + \frac{5}{4}\right) \quad (**).$$

Ta có: $$x^4 - x + 1 = \left(x^2 - \dfrac{1}{2}\right)^2 + \left(x - \dfrac{1}{2}\right)^2 + \dfrac{1}{2} \ge \dfrac{1}{2}$$ và $$x^2 + \dfrac{5}{4} \ge \dfrac{5}{4}$$.

Xét hàm số $$f(t) = t^2 - t$$ trên $$\left[\dfrac{1}{2}; +\infty\right)$$. Dễ thấy: Với $$t_1, t_2 \in \left[\dfrac{1}{2}; +\infty\right)$$, $$t_1 < t_2 \Leftrightarrow f(t_1) < f(t_2)$$. Suy ra hàm số $$f(t)$$ đồng biến trên $$\left[\dfrac{1}{2}; +\infty\right)$$. Do đó:

$$(**) \Leftrightarrow f(x^4 - x + 1) = f\left(x^2 + \frac{5}{4}\right) \Leftrightarrow x^4 - x + 1 = x^2 + \frac{5}{4} \Leftrightarrow x^4 - \left(x + \frac{1}{2}\right)^2 = 0$$

$$\Leftrightarrow \left(x^2 - x - \frac{1}{2}\right)\left(x^2 + x + \frac{1}{2}\right) = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{3}}{2}.$$

Vậy PT có tập nghiệm là $$S = \left\{\dfrac{1 - \sqrt{3}}{2}; \dfrac{1 + \sqrt{3}}{2}\right\}$$.

**Thí dụ 14.** *Giải phương trình:* $$3x^{2025} = x^2 + x + 1 \quad (1)$$.

**Lời giải.** Ta có:

- TH1: $$x \le 0 \Rightarrow \left\{\begin{array}{l} \text{VT}(1) \le 0 \\ \text{VP}(1) > 0 \end{array}\right. \Rightarrow \text{VT}(1) \le 0 < \text{VP}(1)$$ (do $$\text{VP}(1) = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}$$). Vậy PT vô nghiệm.
- TH2: $$x > 0$$. Ta có:

$$(1) \Leftrightarrow \frac{1}{x^{2023}} + \frac{1}{x^{2024}} + \frac{1}{x^{2025}} = 3 \quad (2).$$

Xét hàm số $$f(x) = \dfrac{1}{x^{2023}} + \dfrac{1}{x^{2024}} + \dfrac{1}{x^{2025}}$$ trên $$(0; +\infty)$$. Dễ thấy: với $$x_1, x_2 \in (0; +\infty)$$, $$x_1 < x_2 \Leftrightarrow f(x_1) > f(x_2)$$. *(Nguyên văn in nhầm dấu $$<$$)*. Suy ra hàm số $$f(x)$$ nghịch biến trên $$(0; +\infty)$$. Do đó:

$$(2) \Leftrightarrow f(x) = f(1) \Leftrightarrow x = 1.$$

Trong trường hợp này PT (1) có nghiệm $$x = 1$$.

Vậy PT (1) có tập nghiệm là $$S = \{1\}$$.

*Chú ý:* Nếu dùng kiến thức đạo hàm (ở bậc THPT) thì ta có thể chứng minh sự đồng biến (hoặc nghịch biến) của các hàm số ở các thí dụ 12, 13, 14 nhanh hơn. Chẳng hạn: Ở thí dụ 14.b) ta có:

$$f'(x) = -\frac{2023}{x^{2024}} - \frac{2024}{x^{2025}} - \frac{2025}{x^{2026}} < 0 \quad \text{với } \forall x \in (0; +\infty).$$

Suy ra hàm số $$f(x)$$ nghịch biến trên $$(0; +\infty)$$.

## Bài tập luyện tập

Giải các phương trình sau:

1. $$x^4 - 2x^3 + x - 6 = 0$$.
2. $$x^4 - 4x^3 + 8x - 12 = 0$$.
3. $$(x + 1)(x + 3)(x + 5)(x + 7) = 9$$.
4. $$(x^2 - 3x + 2)(x^2 + 7x + 12) = 24$$.
5. $$(x^2 + 3x + 2)(x^2 + 7x + 12) + x^2 + 5x = 6$$.
6. $$(x + 1)(x + 2)^2(x + 3) = 56$$.
7. $$(x^2 - 3x + 1)^2 = 2x - 1$$.
8. $$x^4 - 10x^2 - x + 20 = 0$$.
9. $$(x^2 + 10x + 8)^2 = (8x + 4)(x^2 + 8x + 7)$$.
10. $$(2x^2 - 5x + 2)^2 = 32(x^3 - 21x - 20)$$.
