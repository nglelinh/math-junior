---
layout: thtt_article
title: "Giải phương trình bằng cách đặt ẩn phụ không hoàn toàn"
slug: "04-giai-phuong-trinh-bang-cach-dat-an-phu-khong-hoan-toan"
section: "Dành cho Trung học cơ sở"
author: "Chu Tuấn (GV THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: 399
month: "09"
year: 2010
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/399/04-giai-phuong-trinh-bang-cach-dat-an-phu-khong-hoan-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Giải phương trình (PT) bậc bốn, PT chứa ẩn ở mẫu số, PT vô tỉ là dạng toán khó thường gặp trong các kì thi vào lớp 10 THPT chuyên. Bài viết này giới thiệu với bạn đọc thêm một phương pháp khá thú vị để giải dạng toán đó bằng cách đặt ẩn phụ không hoàn toàn, đưa bài toán về giải phương trình bậc hai thuần nhất với ẩn mới, còn ẩn cũ được coi như là một tham số. Sau đây là một vài thí dụ sử dụng phương pháp nói trên.

### I. Đặt ẩn phụ nhằm hạ bậc một phương trình

**Dạng tổng quát:**

$$(ax^2 + b_1 x + c)(ax^2 + b_2 x + c) = mx^2,$$

với $a, b_1, b_2, c, m \in \mathbb{R}$, $a, m \ne 0$.

**Phương pháp giải:** Đặt $t = ax^2 + \dfrac{b_1 + b_2}{2}x + c \quad (*)$.

PT đã cho trở thành

$$(t - nx)(t + nx) = mx^2 \Leftrightarrow t^2 = (m + n^2)x^2 \quad (**)$$

với $n = \dfrac{b_1 - b_2}{2}$.

Từ $(**)$ tìm được $t$ theo $x$, rồi kết hợp $(*)$ tìm được $x$.

**Thí dụ 1.** *Giải các phương trình sau:*

a) $(2x^2 - 3x + 1)(2x^2 + 5x + 1) = 9x^2 \qquad (1)$  
b) $(x^2 - 5x + 1)(x^2 - 4) = 6(x - 1)^2 \qquad (2)$  
c) $x^4 - 9x^3 + 16x^2 + 18x + 4 = 0 \qquad (3)$  
d) $\dfrac{x^2 - 12}{(x + 2)^2} = 3x^2 - 6x - 3 \qquad (4)$

**Lời giải.**

a) Đặt $t = 2x^2 + x + 1$, PT $(1)$ trở thành

$$(t - 4x)(t + 4x) = 9x^2 \Leftrightarrow t^2 - 16x^2 = 9x^2 \Leftrightarrow t^2 = 25x^2 \Leftrightarrow t = -5x \text{ hoặc } t = 5x.$$

- Với $t = -5x$ thì $2x^2 + x + 1 = -5x \Leftrightarrow 2x^2 + 6x + 1 = 0 \Leftrightarrow x = \dfrac{-3 \pm \sqrt{7}}{2}$.
- Với $t = 5x$ thì $2x^2 + x + 1 = 5x \Leftrightarrow 2x^2 - 4x + 1 = 0 \Leftrightarrow x = \dfrac{2 \pm \sqrt{2}}{2}$.

Vậy tập nghiệm của PT $(1)$ là $\left\{\dfrac{-3 \pm \sqrt{7}}{2};\, \dfrac{2 \pm \sqrt{2}}{2}\right\}$.

b) Đặt $u = x - 1$ đưa PT $(2)$ về dạng tổng quát $(u^2 - 7u - 3)(u^2 - 2u - 3) = 6u^2$. Mời bạn đọc giải tiếp theo phương pháp đã nêu. Ta có thể giải cách khác như sau:

Viết PT đã cho về dạng $(x^2 - 4 - 5x + 5)(x^2 - 4) - 6(x - 1)^2 = 0$.

Đặt $t = x^2 - 4$, PT trên trở thành

$$t^2 + (-5x + 5)t + (-6x - 6)(x - 1) = 0 \Leftrightarrow (t - 6x + 6)(t + x - 1) = 0$$

$$\Leftrightarrow \begin{cases} t = 6x - 6 \\ \text{hoặc } t = -x + 1 \end{cases} \Leftrightarrow \begin{cases} x^2 - 4 = 6x - 6 \\ \text{hoặc } x^2 - 4 = -x + 1 \end{cases} \Leftrightarrow \begin{cases} x^2 - 6x + 2 = 0 \\ \text{hoặc } x^2 + x - 5 = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} &x = 3 \pm \sqrt{7} \\ &x = \frac{-1 \pm \sqrt{21}}{2}. \end{aligned}\right.$$

Vậy tập nghiệm của PT $(2)$ là $\left\{3 \pm \sqrt{7};\, \dfrac{-1 \pm \sqrt{21}}{2}\right\}$.

c) PT $(3)$ tương đương với $x^4 - 9x(x^2 - 2) + 16x^2 + 4 = 0$.

Đặt $t = x^2 - 2$ thì $t^2 = x^4 - 4x^2 + 4$, PT trên trở thành

$$t^2 - 9xt + 20x^2 = 0 \Leftrightarrow (t - 4x)(t - 5x) = 0$$

$$\Leftrightarrow \left[\begin{aligned} &t = 4x \\ &t = 5x \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x^2 - 2 = 4x \\ &x^2 - 2 = 5x \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x^2 - 4x - 2 = 0 \\ &x^2 - 5x - 2 = 0. \end{aligned}\right.$$

Giải tìm được $x = 2 \pm \sqrt{6}$ ; $x = \dfrac{5 \pm \sqrt{33}}{2}$.

Vậy tập nghiệm của PT $(3)$ là $\left\{2 \pm \sqrt{6};\, \dfrac{5 \pm \sqrt{33}}{2}\right\}$.

*Nhận xét.* PT $(3)$ là dạng PT bậc bốn tổng quát đầy đủ. Ta có thể đưa về phương trình tích như sau:

$$(3) \Leftrightarrow (x^4 - 5x^3 - 2x^2) - (4x^3 - 20x^2 - 8x) - (2x^2 - 10x - 4) = 0 \Leftrightarrow (x^2 - 4x - 2)(x^2 - 5x - 2) = 0 \qquad (3')$$

Giải PT $(3')$ là dễ dàng, nhưng để đưa được về dạng PT $(3')$ thì không đơn giản!

d) ĐK $x \ne -2$. Khử mẫu thức ta được phương trình tương đương

$$3x^4 + 6x^3 - 16x^2 - 36x - 12 = 0 \Leftrightarrow 3x^4 + 6x(x^2 - 6) - 16x^2 - 12 = 0.$$

Tương tự phần c). Đặt $t = x^2 - 6$ thì $t^2 = x^4 - 12x^2 + 36$, suy ra $3x^4 = 3t^2 + 36x^2 - 108$, PT trên trở thành

$$3t^2 + 6xt + 20x^2 - 120 = \dots$$

*(Lưu ý trên bản in: $3t^2 + 6xt + 20t = 0 \Leftrightarrow t(3t + 6x + 20) = 0 \Leftrightarrow t = 0$ hoặc $3t = -6x - 20$.)*

- Với $t = 0$ thì $x^2 - 6 = 0$, suy ra $x = \pm\sqrt{6}$ (thỏa mãn ĐK).
- Với $3t = -6x - 20$ ta có $3x^2 - 18 = -6x - 20$ hay $3x^2 + 6x + 2 = 0$, suy ra $x = \dfrac{-3 \pm \sqrt{3}}{3}$ (thỏa mãn ĐK).

Vậy tập nghiệm của PT $(4)$ là $\left\{\pm\sqrt{6};\, \dfrac{-3 \pm \sqrt{3}}{3}\right\}$. $\square$

### II. Đặt ẩn phụ nhằm khử mẫu thức bậc hai

**Dạng tổng quát.** Có thể là một trong ba dạng sau:

i) $\dfrac{mx}{ax^2 + b_1 x + c} + \dfrac{nx}{ax^2 + b_2 x + c} = p$;

ii) $\dfrac{ax^2 + b_1 x + c}{ax^2 + b_2 x + c} + \dfrac{ax^2 + d_1 x + c}{ax^2 + d_2 x + c} = 0$;

iii) $\dfrac{ax^2 + b_1 x + c}{ax^2 + b_2 x + c} + \dfrac{px}{ax^2 + dx + c} = 0$.

Ở đó $a, m, n, p \ne 0$.

**Cách giải.** Đặt $t = ax^2 + c$, đưa PT đã cho về dạng bậc hai theo ẩn $t$ và tham số $x$, tìm $t$ theo $x$. Cuối cùng giải phương trình $t = ax^2 + c$ để tìm $x$.

**Thí dụ 2.** *Giải phương trình:*

$$\frac{2x}{3x^2 - 5x + 2} + \frac{13x}{3x^2 + x + 2} = 6 \qquad (5)$$

**Lời giải.** Đặt $t = 3x^2 + 2$, PT đã cho trở thành

$$\frac{2x}{t - 5x} + \frac{13x}{t + x} = 6.$$

ĐK $t \ne 5x$, $t \ne -x$. Khử mẫu thức ta được PT tương đương

$$2t^2 - 13tx + 11x^2 = 0 \Leftrightarrow (t - x)(2t - 11x) = 0 \Leftrightarrow t = x \text{ hoặc } t = \frac{11}{2}x \text{ (thỏa mãn ĐK)}$$

$$\Leftrightarrow 3x^2 + 2 = x \text{ hoặc } 3x^2 + 2 = \frac{11}{2}x \Leftrightarrow x = \frac{1}{2} \,;\; x = \frac{4}{3}.$$

Vậy PT $(5)$ có hai nghiệm như trên. $\square$

### III. Đặt ẩn phụ nhằm khử căn thức

**Dạng tổng quát.** Có thể là một trong hai dạng sau:

i) $ax^2 + bx + c = (mx + n)\sqrt{px + q}$, $a, m, p \ne 0$;

ii) $ax^2 + bx + c = (mx + n)\sqrt{px^2 + qx + k}$, $a, m, p \ne 0$.

**Phương pháp giải.** Đặt $t = \sqrt{px + q}$ hoặc $t = \sqrt{px^2 + qx + k}$, ĐK $t \ge 0$. Đưa PT đã cho về PT bậc hai theo $t$, tìm $t$ theo $x$, rồi giải PT $t = \sqrt{px + q}$ hoặc $t = \sqrt{px^2 + qx + k}$ để tìm $x$.

**Thí dụ 3.** *Giải các phương trình sau:*

a) $x^2 + 4x + 1 - (2x + 1)\sqrt{3x + 1} = 0 \qquad (6)$  
b) $10x^2 + 3x + 1 = (1 + 6x)\sqrt{x^2 + 3} \qquad (7)$

**Lời giải.**

a) Đặt $\sqrt{3x + 1} = t$ ($t \ge 0$) thì $3x + 1 = t^2$, PT đã cho trở thành

$$t^2 - (2x + 1)t + x(x + 1) = 0 \Leftrightarrow t = x \text{ hoặc } t = x + 1.$$

- Với $t = x$ thì $\sqrt{3x + 1} = x \Leftrightarrow \begin{cases} x \ge 0 \\ 3x + 1 = x^2 \end{cases} \Leftrightarrow \begin{cases} x \ge 0 \\ x = \dfrac{3 \pm \sqrt{13}}{2} \end{cases} \Leftrightarrow x = \dfrac{3 + \sqrt{13}}{2}$.
- Với $t = x + 1$ thì $\sqrt{3x + 1} = x + 1 \Leftrightarrow \begin{cases} x + 1 \ge 0 \\ 3x + 1 = (x + 1)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -1 \\ x = 0 \,;\; x = 1 \end{cases} \Leftrightarrow \left[\begin{aligned} &x = 0 \\ &x = 1. \end{aligned}\right.$

Vậy tập nghiệm của PT $(6)$ là $\left\{0;\, 1;\, \dfrac{3 + \sqrt{13}}{2}\right\}$.

b) Đặt $\sqrt{x^2 + 3} = t$ ($t \ge 0$) thì $x^2 + 3 = t^2$, PT đã cho trở thành

$$t^2 - (6x + 1)t + 9x^2 + 3x - 2 = 0 \Leftrightarrow t = 3x + 2 \text{ hoặc } t = 3x - 1.$$

- Với $t = 3x + 2$ thì $\sqrt{x^2 + 3} = 3x + 2 \Leftrightarrow \begin{cases} 3x + 2 \ge 0 \\ x^2 + 3 = (3x + 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -\dfrac{2}{3} \\ x = \dfrac{-3 \pm \sqrt{7}}{4} \end{cases} \Leftrightarrow x = \dfrac{-3 + \sqrt{7}}{4}$.
- Với $t = 3x - 1$ thì $\sqrt{x^2 + 3} = 3x - 1 \Leftrightarrow \begin{cases} 3x - 1 \ge 0 \\ x^2 + 3 = (3x - 1)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1}{3} \\ x = -\dfrac{1}{4} \,;\; x = 1 \end{cases} \Leftrightarrow x = 1$.

Vậy tập nghiệm của PT $(7)$ là $\left\{1;\, \dfrac{-3 + \sqrt{7}}{4}\right\}$. $\square$

### Bài tập luyện tập

Cuối cùng, mời các bạn luyện tập thông qua các bài toán dưới đây. Giải các phương trình sau:

1. $(x^2 - 5x + 3)(2x^2 + 5x - 1) = (x^2 + 5x + 3)(2x^2 - 5x - 1)$;
2. $(4x - 1)\sqrt{x^2 + 1} = 2x^2 + 2x + 1$;
3. $\dfrac{2}{3x^2 - 4x + 1} + \dfrac{13}{3x^2 + 2x + 1} = \dfrac{6}{x}$.

### Sách mới (trang 6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/sach-moi-tuyen-chon.webp' | relative_url }}" alt="Sách mới: Tuyển chọn theo chuyên đề chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học, Cao đẳng môn Toán">
  <figcaption>Bộ sách «Tuyển chọn theo chuyên đề chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học, Cao đẳng môn Toán» (Tập 1: Đại số, Lượng giác, Giải tích — 260 trang, giá 36.500 đồng; Tập 2: Hình học, Tổ hợp – Xác suất, Số phức — 240 trang, giá 34.500 đồng).</figcaption>
</figure>
