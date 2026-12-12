---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 23 & Bài 25)"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội) & Nguyễn Văn Bản (Điện Biên)"
issue: 494
month: "08"
year: 2018
magazine_pages: "46"
pages: [50]
lang: vi
permalink: /thtt/494/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 492, T6.2018.

**Bài 23.** *Tìm tất cả các nghiệm nguyên của phương trình*

$$x^3 + (x + 1)^3 + (x + 2)^3 + \ldots + (x + 7)^3 = y^3. \quad (1)$$

**Lời giải.** Ta có:

$$x^3 + (x + 1)^3 + (x + 2)^3 + \ldots + (x + 7)^3 = 8x^3 + 84x^2 + 420x + 784.$$

Mặt khác:

$$(2x + 7)^3 = 8x^3 + 84x^2 + 294x + 343;$$

$$(2x + 10)^3 = 8x^3 + 120x^2 + 600x + 1000.$$

- **Xét $x \ge 0$.** Khi đó $(2x + 7)^3 < y^3 < (2x + 10)^3$ nên $2x + 7 < y < 2x + 10$. Vì $x, y$ nguyên dương nên $y = 2x + 8$ hoặc $y = 2x + 9$.
  - Nếu $y = 2x + 8$ thì thay vào (1) ta có:

$$x^3 + (x + 1)^3 + (x + 2)^3 + \ldots + (x + 7)^3 = (2x + 8)^3$$

$$\Leftrightarrow 8x^3 + 84x^2 + 420x + 784 = 8x^3 + 96x^2 + 384x + 512 \Leftrightarrow 12x^2 - 36x - 272 = 0 \Leftrightarrow 3x^2 - 9x - 64 = 0:$$

PT này không có nghiệm nguyên.
  - Nếu $y = 2x + 9$ thì thay vào (1) ta có:

$$x^3 + (x + 1)^3 + (x + 2)^3 + \ldots + (x + 7)^3 = (2x + 9)^3$$

$$\Leftrightarrow 8x^3 + 84x^2 + 420x + 784 = 8x^3 + 108x^2 + 486x + 729 \Leftrightarrow 24x^2 + 66x - 55 = 0:$$

PT này cũng không có nghiệm nguyên.

Vậy PT(1) không có nghiệm nguyên với $x \ge 0$.

- **Xét $x < 0$.** Đặt

$$f(x) = x^3 + (x + 1)^3 + (x + 2)^3 + \ldots + (x + 7)^3. \quad (2)$$

Với mọi $x$ thì ta luôn có

$$f(-x - 7) = (-x - 7)^3 + (-x - 6)^3 + (-x - 5)^3 + \ldots + (-x)^3 = -\bigl[(x + 7)^3 + (x + 6)^3 + (x + 5)^3 + \ldots + x^3\bigr] = -f(x). \quad (3)$$

Do đó nếu $(x_0; y_0)$ là một nghiệm của PT(1), thì do (2) và (3) ta có:

$$f(x_0) = y_0^3 \Rightarrow -f(x_0) = -y_0^3 \Rightarrow f(-x_0 - 7) = (-y_0)^3.$$

Như vậy $(-x_0 - 7; -y_0)$ cũng là nghiệm của PT(1).

Nếu $-x_0 - 7 \ge 0 \Leftrightarrow x_0 \le -7$ thì theo trường hợp trên thì PT(1) vô nghiệm. Vậy để PT(1) có nghiệm nguyên thì $-x_0 - 7 < 0$. Do đó $-7 < x_0 < 0$. Vậy $x_0 \in \{-6; -5; -4; -3; -2; -1\}$.

Thay $x$ lần lượt bằng $-6; -5; -4; -3; -2; -1$ vào PT(1) ta được các nghiệm $(x; y)$ của PT(1) là:

$$(-2; 6), \quad (-3; 4), \quad (-4; -4), \quad (-5; -6).$$

**Nhận xét.** Bạn *Nguyễn Văn Bản*, GV THCS xã Thanh Yên, huyện Điện Biên, tỉnh Điện Biên đã đưa ra lời giải đúng bài toán này.

*NHƯ HOÀNG (Hà Nội)*

---

## BÀI TẬP ĐỀ NGHỊ

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.9.2018.*

**Bài 25.** *Tìm tất cả các ước số nguyên tố $p$ của*

$$A = 2^{2017} - 1,$$

*biết $p < 9000$.*

*NGUYỄN VĂN BẢN (GV THCS Thanh Yên, Điện Biên, Điện Biên)*
