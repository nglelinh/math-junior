---
layout: thtt_article
title: "Một cách giải phương trình bậc 4 có dạng đặc biệt"
slug: "02-mot-cach-giai-phuong-trinh-bac-4-co-dang-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Phước (GV THCS Kim Long, Thừa Thiên – Huế)"
issue: 305
month: "11"
year: 2002
magazine_pages: "1, tiếp tr. 5"
pages: "1, 5"
lang: vi
permalink: /thtt/305/02-mot-cach-giai-phuong-trinh-bac-4-co-dang-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong các cuộc thi chọn học sinh giỏi THCS, thi vào lớp 10 khối chuyên Toán – Tin thường có bài toán giải phương trình (PT) bậc 4 dạng đặc biệt. Khi giải các PT này nhiều lúc phải đặt ẩn phụ và quy về giải PT bậc thấp hơn. Bài này giới thiệu một cách đặt ẩn phụ để giải một số dạng PT bậc 4 xuất phát từ cách giải PT có hệ số đối xứng (xem bài *Nét đẹp của phương trình hệ số đối xứng* trên THTT số 304 tháng 10/2002).

## Giải PT bậc 4 có hệ số đối xứng lệch

Phương trình
$$ax^4 + bx^3 + cx^2 - bx + a = 0 \qquad (a \ne 0) \qquad (1)$$
gọi là PT bậc 4 có hệ số đối xứng lệch.

Cách giải PT này như sau: PT $(1)$ không nhận $x = 0$ là nghiệm nên chia hai vế cho $x^2$ được:
$$(1) \iff a\left(x^2 + \frac{1}{x^2}\right) + b\left(x - \frac{1}{x}\right) + c = 0 \qquad (2)$$

Đặt ẩn phụ $t = x - \dfrac{1}{x}$ suy ra $t^2 = x^2 + \dfrac{1}{x^2} - 2$.

Lúc đó PT $(2)$ trở thành:
$$at^2 + bt + c + 2a = 0 \qquad (3)$$
Nếu PT này vô nghiệm thì PT $(1)$ vô nghiệm (vì nếu PT $(1)$ có nghiệm thì PT $(3)$ có nghiệm). Nếu PT $(3)$ có nghiệm $t$ thì thay nghiệm đó vào cách đặt ẩn phụ $x^2 - tx - 1 = 0$ ta tìm được nghiệm $x$ của PT $(1)$.

**Ví dụ 1.** *Cho phương trình*
$$3x^4 - 4x^3 + mx^2 + 4x + 3 = 0 \qquad (4)$$
*a) Với giá trị nào của $m$ thì PT vô nghiệm.*
*b) Giải PT với $m = -5$.*

**Giải.** PT $(4)$ không nhận $x = 0$ là nghiệm nên
$$(4) \iff 3\left(x^2 + \frac{1}{x^2}\right) - 4\left(x - \frac{1}{x}\right) + m = 0.$$
Đặt ẩn phụ $t = x - \dfrac{1}{x}$ thì PT trên trở thành
$$3t^2 - 4t + m + 6 = 0 \qquad (5)$$

a) PT $(5)$ vô nghiệm khi $\Delta' = 4 - 3(m + 6) = -3m - 14 < 0 \iff m > -\dfrac{14}{3}$ *(bản in gốc ghi $\Delta = -3m - 14 \le 0 \iff m \ge \dfrac{-14}{3}$, thực ra là $\Delta' < 0 \iff m > -\dfrac{14}{3}$)*. Lúc đó PT $(4)$ vô nghiệm.

b) Với $m = -5$ thì PT $(5)$ có dạng $3t^2 - 4t + 1 = 0$. PT này có nghiệm $t_1 = 1$, $t_2 = \dfrac{1}{3}$.

Thay vào cách đặt ẩn phụ ta được các PT $x^2 - x - 1 = 0$ và $3x^2 - x - 3 = 0$. Suy ra PT $(4)$ có 4 nghiệm là:
$$\frac{1 + \sqrt{5}}{2},\quad \frac{1 - \sqrt{5}}{2},\quad \frac{1 + \sqrt{37}}{6},\quad \frac{1 - \sqrt{37}}{6}$$
*(bản in gốc ghi nhầm mẫu số $2$ ở hai nghiệm sau: $\dfrac{1 \pm \sqrt{37}}{2}$, đúng ra là $\dfrac{1 \pm \sqrt{37}}{6}$)*.

## Giải PT bậc 4 có hệ số đối xứng tỉ lệ

Phương trình
$$ax^4 + bx^3 + cx^2 + bkx + ak^2 = 0 \qquad (a \ne 0,\; k \ne 0) \qquad (6)$$
gọi là PT bậc 4 có hệ số đối xứng tỉ lệ.

Cách giải PT này như sau: PT $(6)$ không nhận $x = 0$ là nghiệm nên chia hai vế cho $x^2$ được:
$$(6) \iff a\left(x^2 + \frac{k^2}{x^2}\right) + b\left(x + \frac{k}{x}\right) + c = 0.$$
Đặt ẩn phụ $t = x + \dfrac{k}{x}$ ($k$ có thể dương hoặc âm), suy ra $t^2 = x^2 + \dfrac{k^2}{x^2} + 2k$, PT trên trở thành:
$$at^2 + bt + c - 2ak = 0 \qquad (7)$$
Nếu PT $(7)$ vô nghiệm thì PT $(6)$ vô nghiệm. Nếu PT $(7)$ có nghiệm $t$ thì thay vào cách đặt ẩn phụ $x^2 - tx + k = 0$ ta tìm được nghiệm $x$ của PT $(6)$.

**Ví dụ 2.** *Giải phương trình*
$$2x^4 - 21x^3 + 34x^2 + 105x + 50 = 0 \qquad (8)$$

**Giải.** Ta thấy $k = \dfrac{105}{-21} = -5$ và $k^2 = \dfrac{50}{2} = 25$ nên giải được theo cách trên.
$$(8) \iff 2\left(x^2 + \frac{25}{x^2}\right) - 21\left(x - \frac{5}{x}\right) + 34 = 0.$$
Đặt ẩn số phụ $t = x - \dfrac{5}{x}$ suy ra $t^2 = x^2 + \dfrac{25}{x^2} - 10$, PT trên trở thành $2t^2 - 21t + 54 = 0$.

PT này có 2 nghiệm $t_1 = 6$ và $t_2 = 4{,}5$. Thay vào cách đặt ẩn phụ suy ra PT $(8)$ có 4 nghiệm là:
$$3 + \sqrt{14},\quad 3 - \sqrt{14},\quad \frac{9 + \sqrt{161}}{4},\quad \frac{9 - \sqrt{161}}{4}.$$

## Bài tập tự luyện

Mời các bạn sử dụng cách giải trên để làm các bài tập sau:

1. Xét phương trình với tham số $m$:
   $$x^4 - mx^3 - 5x^2 + mx + 1 = 0$$
   a) Chứng minh rằng PT trên luôn có nghiệm với mọi giá trị của $m$.
   b) Giải PT trên với $m = 2$.

2. Xét phương trình với tham số $m$:
   $$x^4 - mx^3 + 37x^2 - 5mx + 25 = 0$$
   a) Với giá trị nào của $m$ thì PT trên có nghiệm?
   b) Giải PT trên với $m = 13$.
