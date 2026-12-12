---
layout: thtt_article
title: "Một hướng giải phương trình bậc bốn dạng đặc biệt"
slug: "02-mot-huong-giai-phuong-trinh-bac-bon-dang-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Cao Ngọc Toản (GV THPT Tam Giang, Phong Điền, Thừa Thiên – Huế)"
issue: 396
month: "06"
year: 2010
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/396/02-mot-huong-giai-phuong-trinh-bac-bon-dang-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trên tạp chí Toán học và Tuổi trẻ số 304 (10/2002) và số 305 (11/2002) các tác giả Nguyễn Anh Thuấn và Nguyễn Phước đã phân tích cách giải một số dạng đặc biệt của phương trình bậc bốn. Trong quá trình tìm hiểu, tôi cũng phát hiện ra được một hướng giải các phương trình dạng này, đồng thời xây dựng hướng giải cho một số dạng mới của phương trình bậc bốn. Đó chính là nội dung của bài viết dưới đây.

### DẠNG 1. Phương trình bậc bốn dạng $ax^4 + bx^3 + cx^2 \pm bx + a = 0$ ($a \ne 0$)

Đây là phương trình bậc bốn có hệ số đối xứng và đối xứng lệch.

**Hướng giải.** Đặt ẩn phụ $t = x^2 \pm 1$, suy ra $t^2 = x^4 \pm 2x^2 + 1$. Lúc đó
$$ax^4 + bx^3 + cx^2 \pm bx + a = 0 \Leftrightarrow a(x^4 \pm 2x^2 + 1) + bx(x^2 \pm 1) + (c \mp 2a)x^2 = 0.$$
Do đó $at^2 + bxt + (c \mp 2a)x^2 = 0 \quad (1)$. *(Lưu ý dấu $\mp$ khớp với $t = x^2 \pm 1$).*

PT(1) (ẩn $t$) có nghiệm khi $b^2 - 4ac \pm 8a^2 \ge 0$. Thay nghiệm $t$ (phụ thuộc $x$) vào biểu thức $x^2 - t \pm 1 = 0$ và giải PT này ta tìm được $x$.

**Thí dụ 1.** *Giải các phương trình sau:*
a) $x^4 - 10x^3 + 23x^2 - 10x + 1 = 0 \quad (1)$
b) $3x^4 - 8x^3 - 34x^2 + 8x + 3 = 0 \quad (2)$

**Lời giải.**

a) Đặt $t = x^2 + 1 \Rightarrow t^2 = x^4 + 2x^2 + 1$. Lúc đó, biến đổi PT(1) thành
$$(x^4 + 2x^2 + 1) - 10x(x^2 + 1) + 21x^2 = 0,$$
hay là $t^2 - 10xt + 21x^2 = 0 \Leftrightarrow (t - 7x)(t - 3x) = 0 \Leftrightarrow t = 7x$ hoặc $t = 3x$.
- Với $t = 7x$ ta có $x^2 - 7x + 1 = 0 \Leftrightarrow x = \dfrac{7 \pm 3\sqrt{5}}{2}$.
- Với $t = 3x$ ta có $x^2 - 3x + 1 = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{5}}{2}$.

Vậy phương trình đã cho có bốn nghiệm là $x_{1,2} = \dfrac{7 \pm 3\sqrt{5}}{2}$; $x_{3,4} = \dfrac{3 \pm \sqrt{5}}{2}$.

b) Đặt $t = x^2 - 1 \Rightarrow t^2 = x^4 - 2x^2 + 1$. Lúc đó biến đổi PT(2) thành
$$3(x^4 - 2x^2 + 1) - 8x(x^2 - 1) - 28x^2 = 0,$$
hay là $3t^2 - 8xt - 28x^2 = 0 \Leftrightarrow (t + 2x)\left(t - \dfrac{14}{3}x\right) = 0 \Leftrightarrow t = -2x$ hoặc $t = \dfrac{14}{3}x$.
- Với $t = -2x$ ta có $x^2 + 2x - 1 = 0 \Leftrightarrow x = -1 \pm \sqrt{2}$.
- Với $t = \dfrac{14}{3}x$ ta có $3x^2 - 14x - 3 = 0 \Leftrightarrow x = \dfrac{7 \pm \sqrt{58}}{3}$.

Vậy PT đã cho có bốn nghiệm là $x_{1,2} = -1 \pm \sqrt{2}$; $x_{3,4} = \dfrac{7 \pm \sqrt{58}}{3}$. $\blacksquare$

### DẠNG 2. Phương trình bậc bốn dạng $x^4 + ax^3 + bx^2 + cx + \dfrac{c^2}{a^2} = 0$ ($a \ne 0$)

**Hướng giải.** Đặt ẩn phụ $t = x^2 + \dfrac{c}{a}$, suy ra $t^2 = x^4 + \dfrac{2c}{a}x^2 + \dfrac{c^2}{a^2}$. Lúc đó ta có
$$x^4 + ax^3 + bx^2 + cx + \frac{c^2}{a^2} = 0 \Leftrightarrow \left(x^4 + \frac{2c}{a}x^2 + \frac{c^2}{a^2}\right) + ax\left(x^2 + \frac{c}{a}\right) + \left(b - \frac{2c}{a}\right)x^2 = 0,$$
tức là $t^2 + axt + \left(b - \dfrac{2c}{a}\right)x^2 = 0 \quad (1)$.

PT(1) (ẩn $t$) có nghiệm khi $\dfrac{a^3 - 4ab + 8c}{a} \ge 0$. Thay nghiệm $t$ (phụ thuộc $x$) tìm được vào biểu thức $x^2 - t + \dfrac{c}{a} = 0$ và giải PT này ta tìm được $x$.

**Thí dụ 2.** *Giải phương trình $x^4 + 2x^3 - 20x^2 + 4x + 4 = 0$.*

**Lời giải.** Ta có $a = 2$, $b = -20$, $c = 4$, $\dfrac{c^2}{a^2} = 4$ nên $\dfrac{a^3 - 4ab + 8c}{a} = 100 > 0$.

Đặt $t = x^2 + 2 \Rightarrow t^2 = x^4 + 4x^2 + 4$. Biến đổi PT đã cho thành
$$(x^4 + 4x^2 + 4) + 2x(x^2 + 2) - 24x^2 = 0,$$
hay là $t^2 + 2xt - 24x^2 = 0 \Leftrightarrow (t - 4x)(t + 6x) = 0 \Leftrightarrow t = 4x$ hoặc $t = -6x$.
- Với $t = 4x$ ta có $x^2 - 4x + 2 = 0 \Leftrightarrow x = 2 \pm \sqrt{2}$.
- Với $t = -6x$ ta có $x^2 + 6x + 2 = 0 \Leftrightarrow x = -3 \pm \sqrt{7}$.

Vậy phương trình đã cho có bốn nghiệm là $x_{1,2} = 2 \pm \sqrt{2}$; $x_{3,4} = -3 \pm \sqrt{7}$. $\blacksquare$

### DẠNG 3. Phương trình bậc bốn dạng $a^2x^4 + 2abx^3 + (\pm a + b^2)x^2 \pm bx + c = 0$ ($a \ne 0$)

**Hướng giải.** Đặt ẩn phụ $t = ax^2 + bx$. Lúc đó ta có
$$a^2x^4 + 2abx^3 + (\pm a + b^2)x^2 \pm bx + c = 0 \Leftrightarrow (ax^2 + bx)^2 \pm (ax^2 + bx) + c = 0,$$
tức là $t^2 \pm t + c = 0 \quad (1)$. Giải PT(1) để tìm $t$, sau đó thay vào biểu thức $ax^2 + bx - t = 0$ và giải PT này ta tìm được $x$.

**Thí dụ 3.** *Giải phương trình $4x^4 + 52x^3 + 171x^2 + 13x - 30 = 0$.*

**Lời giải.** Ta có $a^2 = 4$, $2ab = 52$, $b = 13$, $c = -30$, suy ra $a = 2$. Đặt $t = 2x^2 + 13x$, biến đổi PT đã cho thành
$$(2x^2 + 13x)^2 + (2x^2 + 13x) - 30 = 0,$$
hay là $t^2 + t - 30 = 0 \Leftrightarrow t = 5$ hoặc $t = -6$.
- Với $t = 5$ ta có $2x^2 + 13x - 5 = 0 \Leftrightarrow x = \dfrac{-13 \pm \sqrt{209}}{4}$.
- Với $t = -6$ ta có $2x^2 + 13x + 6 = 0 \Leftrightarrow x = -6$ hoặc $x = -\dfrac{1}{2}$. *(Bản in gốc ghi nhầm $-5$ thay vì $+6$).*

Vậy PT đã cho có bốn nghiệm là $x_{1,2} = \dfrac{-13 \pm \sqrt{209}}{4}$; $x_3 = -\dfrac{1}{2}$; $x_4 = -6$. $\blacksquare$

### Bài tập tự luyện

Để kết thúc bài báo, mời các bạn hãy giải các bài tập tương tự, cùng loại sau:

1. Giải các phương trình:
   - a) $x^4 - x^3 - 10x^2 - x + 1 = 0$;
   - b) $x^4 + 2x^3 - 17x^2 - 2x + 1 = 0$;
   - c) $x^4 - 9x^3 + 16x^2 + 18x + 4 = 0$.

2. Xét phương trình $25x^4 + 206x^3 + 671x^2 - 26x + m = 0$.
   - a) Tìm $m$ để phương trình trên có nghiệm.
   - b) Giải phương trình khi $m = -42$.
