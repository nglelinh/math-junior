---
layout: thtt_article
title: "Về bài toán mở trong bài Cách giải một dạng phương trình vô tỉ"
slug: "02-ve-bai-toan-mo-trong-bai-cach-giai-mot-dang-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Minh Quân (GV THPT Ngọc Tảo, Hà Nội)"
issue: 444
month: "06"
year: 2014
magazine_pages: "1–2, tiếp tr. 4"
pages: "1–2, 4"
lang: vi
permalink: /thtt/444/02-ve-bai-toan-mo-trong-bai-cach-giai-mot-dang-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*(Bài dự thi Viết chuyên đề Toán chào mừng 50 năm Tạp chí TH&amp;TT)*

Trong số báo 442 tháng 4/2014 có nêu cách giải phương trình vô tỉ có dạng $ax^2 + bx + c = k\sqrt{dx + e}$ $(1^*)$ và cuối bài báo có đặt câu hỏi mở: *"hãy tìm cách giải cho phương trình $ax^3 + bx^2 + cx + d = k\sqrt[3]{px + q}$"* $(2^*)$.

Bài viết này trình bày cách giải sơ cấp (không dùng đạo hàm, phù hợp cả bậc THCS) cho PT $(2^*)$ bằng ý tưởng đưa về dạng:

$$(mx + n)^3 + k(mx + n) = (px + q) + k\sqrt[3]{px + q} \tag{3*}$$

## I. Lí thuyết

PT $(2^*)$ tương đương với $ax^3 + bx^2 + (c + p)x + d + q = px + q + k\sqrt[3]{px + q}$.

PT này đưa được về dạng $(3^*)$ khi và chỉ khi tồn tại các số $m, n$ sao cho

$$(mx + n)^3 + k(mx + n) = ax^3 + bx^2 + (c + p)x + d + q$$

hay $m^3 x^3 + 3m^2 n x^2 + (3mn^2 + km)x + n^3 + kn = ax^3 + bx^2 + (c + p)x + d + q$.

Đồng nhất hệ số, ta được hệ tham số (HTS) của phương trình $(2^*)$ ẩn $m, n$:

$$\begin{cases} m^3 = a \\ 3m^2 n = b \\ 3mn^2 + km = c + p \\ n^3 + kn = d + q. \end{cases} \tag{*}$$

- Nếu HPT $(*)$ có nghiệm thì PT $(2^*)$ đưa được về dạng $(3^*)$.
- Nếu HPT $(*)$ vô nghiệm thì PT $(2^*)$ không đưa được trực tiếp về $(3^*)$ với hệ số hiện tại.

*Chú ý:* Khi nhân hai vế của $(2^*)$ với một hằng số khác $0$, các hệ số thay đổi nên hệ $(*)$ không phải duy nhất.

## II. Thí dụ minh họa

**Thí dụ 1.** *Giải phương trình: $8x^3 - 36x^2 + 53x - 25 = \sqrt[3]{3x - 5}$ (1).*

*Phân tích.* HTS của PT (1) là

$$\begin{cases} m^3 = 8 \\ 3m^2 n = -36 \\ 3mn^2 + m = 56 \\ n^3 + n = -30 \end{cases} \Leftrightarrow \begin{cases} m = 2 \\ n = -3. \end{cases}$$

**Lời giải.** PT (1) tương đương với $(2x - 3)^3 + 2x - 3 = 3x - 5 + \sqrt[3]{3x - 5}$.

Đặt $\begin{cases} u = 2x - 3 \\ v = \sqrt[3]{3x - 5} \end{cases}$, khi đó $u^3 + u = v^3 + v \Leftrightarrow (u - v)(u^2 + uv + v^2 + 1) = 0$.

Vì $u^2 + uv + v^2 + 1 = \left(u + \dfrac{v}{2}\right)^2 + \dfrac{3}{4}v^2 + 1 > 0, \forall u, v \in \mathbb{R}$ nên ta chỉ có $u = v$. Do đó

$$2x - 3 = \sqrt[3]{3x - 5} \Leftrightarrow 8x^3 - 36x^2 + 51x - 22 = 0 \Leftrightarrow \left[\begin{aligned} x &= 2 \\ x &= \frac{5 \pm \sqrt{3}}{4}. \end{aligned}\right. \;\blacksquare$$

**Thí dụ 2.** *Giải phương trình: $4x^3 + 6x^2 + 4x + 1 = \sqrt[3]{2x + 1}$ (2).*

*Phân tích.* HTS của (2) là $\begin{cases} m^3 = 4 \\ 3m^2 n = 6 \\ 3mn^2 + m = 6 \\ n^3 + n = 2 \end{cases}$ vô nghiệm. Nhân cả hai vế PT (2) với $2$: $8x^3 + 12x^2 + 8x + 2 = 2\sqrt[3]{2x + 1}$, thu được HTS $\begin{cases} m^3 = 8 \\ 3m^2 n = 12 \\ 3mn^2 + 2m = 10 \\ n^3 + 2n = 3 \end{cases} \Leftrightarrow \begin{cases} m = 2 \\ n = 1. \end{cases}$

**Lời giải.** PT (2) tương đương với $(2x + 1)^3 + 2(2x + 1) = 2x + 1 + 2\sqrt[3]{2x + 1}$.

Đặt $u = 2x + 1$, $v = \sqrt[3]{2x + 1}$, ta có $u^3 + 2u = v^3 + 2v \Leftrightarrow (u - v)(u^2 + uv + v^2 + 2) = 0 \Leftrightarrow u = v$.

Do đó $2x + 1 = \sqrt[3]{2x + 1} \Leftrightarrow (2x + 1)^3 = 2x + 1 \Leftrightarrow (2x + 1)(4x^2 + 4x) = 0 \Leftrightarrow x = 0;\; x = -1;\; x = -\dfrac{1}{2}$. $\blacksquare$

**Thí dụ 3.** *Giải phương trình: $9x^3 + 9x^2 + \dfrac{20}{3}x + 1 = \sqrt[3]{1 - 2x}$ (3).*

*Phân tích.* Nhân cả hai vế của (3) với $3$ ta được $27x^3 + 27x^2 + 20x + 3 = 3\sqrt[3]{1 - 2x}$, có HTS giải ra $m = 3, n = 1$.

**Lời giải.** PT (3) $\Leftrightarrow (3x + 1)^3 + 3(3x + 1) = 1 - 2x + 3\sqrt[3]{1 - 2x}$.

Đặt $u = 3x + 1$, $v = \sqrt[3]{1 - 2x}$, ta được $u^3 + 3u = v^3 + 3v \Leftrightarrow u = v$.

Do đó $3x + 1 = \sqrt[3]{1 - 2x} \Leftrightarrow (3x + 1)^3 = 1 - 2x \Leftrightarrow x(27x^2 + 27x + 11) = 0 \Leftrightarrow x = 0$. $\blacksquare$

**Thí dụ 4.** *Giải phương trình: $4x^3 - 18x^2 + 30x - 17 = -\sqrt[3]{2x - 1}$ (4).*

*Phân tích.* Nhân hai vế của (4) với $-2$ ta được $-8x^3 + 36x^2 - 60x + 34 = 2\sqrt[3]{2x - 1}$, có HTS giải ra $m = -2, n = 3$.

**Lời giải.** PT (4) $\Leftrightarrow (3 - 2x)^3 + 2(3 - 2x) = 2x - 1 + 2\sqrt[3]{2x - 1}$.

Đặt $u = 3 - 2x$, $v = \sqrt[3]{2x - 1}$, ta được $u^3 + 2u = v^3 + 2v \Leftrightarrow u = v$.

Do đó $3 - 2x = \sqrt[3]{2x - 1} \Leftrightarrow (3 - 2x)^3 = 2x - 1 \Leftrightarrow -8x^3 + 36x^2 - 56x + 28 = 0 \Leftrightarrow -4(x - 1)(2x^2 - 7x + 7) = 0 \Leftrightarrow x = 1$. $\blacksquare$

## III. Xây dựng bài toán mới

Từ cách giải trên, ta có thể sáng tạo các phương trình mới:

1. *Xét đẳng thức $u^3 + 2u = v^3 + 2v$:*
   a) Cho $u = x + 1, v = \sqrt[3]{3x + 5}$, được PT: $x^3 + 3x^2 + 2x - 2 = 2\sqrt[3]{3x + 5}$.
   b) Cho $u = 2x - 3, v = \sqrt[3]{3x - 4}$, được PT: $8x^3 - 36x^2 + 55x - 29 = 2\sqrt[3]{3x - 4}$.
2. *Xét đẳng thức $u^3 + 3u = v^3 + 3v$:*
   a) Cho $u = x - 1, v = \sqrt[3]{3x - 5}$, được PT: $x^3 - 3x^2 + 3x + 1 = 3\sqrt[3]{3x - 5}$.
   b) Cho $u = 3x - 4, v = \sqrt[3]{2x + 4}$, được PT: $27x^3 - 108x^2 + 151x - 80 = 3\sqrt[3]{2x + 4}$.
