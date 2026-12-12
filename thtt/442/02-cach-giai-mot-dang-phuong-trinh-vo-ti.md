---
layout: thtt_article
title: "Cách giải một dạng phương trình vô tỉ"
slug: "02-cach-giai-mot-dang-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Lưu Văn Biển – Trần Văn Tới (GV THPT Hiệp Hòa 3, Hiệp Hòa, Bắc Giang)"
issue: 442
month: "04"
year: 2014
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/442/02-cach-giai-mot-dang-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong quá trình làm toán chúng tôi thấy có nhiều phương trình (PT) dạng

$$ax^2 + bx + c = k \cdot \sqrt{dx + e} \tag{1*}$$

trong đó $b, c, k, d, e \in \mathbb{R}$, $a$ là số hữu tỉ khác không có thể đưa được về dạng

$$(mx + n)^2 + k \cdot (mx + n) = (dx + e) + k\sqrt{dx + e}. \tag{2*}$$

Bài viết này giới thiệu tới bạn đọc một số kĩ năng biến đổi phương trình (1*) về phương trình (2*).

## 1. Lí thuyết

Ta có PT(1*) $\Leftrightarrow ax^2 + (b + d)x + c + e = (dx + e) + k\sqrt{dx + e}$.

PT này đưa được về dạng (2*) khi và chỉ khi tồn tại các số $m$ và $n$ sao cho

$$(mx + n)^2 + k \cdot (mx + n) = ax^2 + (b + d)x + c + e$$

$$\Leftrightarrow m^2 x^2 + (2mn + km)x + n^2 + kn = ax^2 + (b + d)x + c + e.$$

Sử dụng đồng nhất thức ta thu được hệ (ẩn là $m$ và $n$):

$$\begin{cases} m^2 = a \\ 2mn + km = b + d \\ n^2 + kn = c + e. \end{cases} \tag{I}$$

Đến đây, ta có kết quả:

- Nếu hệ (I) có nghiệm thì (1*) đưa được về dạng (2*).
- Nếu hệ (I) vô nghiệm thì (1*) không đưa được về dạng (2*).

Để cho thuận tiện trong trình bày ta gọi hệ (I) là hệ tham số (HTS) của PT(1*).

*Chú ý.* Các hệ số của (1*) sẽ thay đổi nếu ta nhân cả hai vế của (1*) với một số khác không và khi đó HTS của (1*) cũng thay đổi, tức là HTS của (1*) là không duy nhất.

## 2. Thí dụ minh họa

**Thí dụ 1.** *Giải phương trình* $x^2 - 3x - 1 = 2\sqrt{x + 1}$. (1)

*Phân tích.* HTS của (1) là

$$\begin{cases} m^2 = 1 \\ 2mn + 2m = -2 \\ n^2 + 2n = 0 \end{cases} \Leftrightarrow \begin{cases} m = 1 \\ n = -2 \end{cases} \text{ hoặc } \begin{cases} m = -1 \\ n = 0. \end{cases}$$

Do đó, PT(1) đưa được về dạng (2*).

**Lời giải.** PT(1) $\Leftrightarrow (x - 2)^2 + 2(x - 2) = (x + 1) + 2\sqrt{x + 1}$. Đặt $\begin{cases} u = x - 2 \\ v = \sqrt{x + 1} \end{cases}$ ($v \ge 0$). Khi đó ta có

$$u^2 + 2u = v^2 + 2v \Leftrightarrow (u - v)(u + v + 2) = 0 \Leftrightarrow \left[\begin{array}{l} v = u \\ v = -u - 2. \end{array}\right.$$

Suy ra $\left[\begin{array}{l} \sqrt{x + 1} = x - 2 \\ \sqrt{x + 1} = -x. \end{array}\right.$ Giải các PT này ta được nghiệm $x = \dfrac{5 + \sqrt{13}}{2}$; $x = \dfrac{1 - \sqrt{5}}{2}$. $\square$

*Chú ý.* Trong lời giải trên ta đã dùng nghiệm $(m = 1; n = -2)$ của HTS để đưa (1) về dạng (2*). Nếu dùng nghiệm $(m = -1; n = 0)$ của HTS thì ta cũng đưa (1) về dạng (2*) và tìm được nghiệm của PT(1).

**Thí dụ 2.** *Giải phương trình* $2x^2 + 2x + 1 = \sqrt{4x + 1}$. (2)

*Phân tích.* HTS của (2) là $\begin{cases} m^2 = 2 \\ 2mn + m = 6 \\ n^2 + n = 2, \end{cases}$ hệ PT này vô nghiệm. Tuy nhiên, chúng ta đừng vội kết luận là PT(2) không đưa được về dạng (2*). Nếu nhân cả hai vế của PT(2) với $2$ thì ta được PT: $4x^2 + 4x + 2 = 2\sqrt{4x + 1}$, PT này có HTS là

$$\begin{cases} m^2 = 4 \\ 2mn + 2m = 8 \\ n^2 + 2n = 3 \end{cases} \Leftrightarrow \begin{cases} m = 2 \\ n = 1 \end{cases} \text{ hoặc } \begin{cases} m = -2 \\ n = -3. \end{cases}$$

Do đó, PT(2) đưa được về dạng (2*).

**Lời giải.** PT(2) $\Leftrightarrow 4x^2 + 4x + 2 = 2\sqrt{4x + 1} \Leftrightarrow (2x + 1)^2 + 2(2x + 1) = (4x + 1) + 2\sqrt{4x + 1}$. Đặt $\begin{cases} u = 2x + 1 \\ v = \sqrt{4x + 1} \end{cases}$ ($v \ge 0$). Khi đó ta có

$$u^2 + 2u = v^2 + 2v \Leftrightarrow (u - v)(u + v + 2) = 0 \Leftrightarrow \left[\begin{array}{l} v = u \\ v = -u - 2. \end{array}\right.$$

Suy ra $\left[\begin{array}{l} \sqrt{4x + 1} = 2x + 1 \\ \sqrt{4x + 1} = -2x - 3. \end{array}\right.$ Giải các PT này ta được nghiệm $x = 0$. $\square$

*Nhận xét.* Thông thường, ta sẽ biến đổi PT(1*) sao cho hệ số của $x^2$ là bình phương của một số hữu tỉ.

**Thí dụ 3.** *Giải phương trình* $x^2 - x - 1 = \sqrt{8x + 1}$. (3)

*Phân tích.* HTS của PT(3) là $\begin{cases} m^2 = 1 \\ 2mn + m = 7 \\ n^2 + n = 0, \end{cases}$ hệ PT này vô nghiệm. Nhân cả hai vế của PT(3) với $4$ ta được PT: $4x^2 - 4x - 4 = 4\sqrt{8x + 1}$, PT này có HTS là

$$\begin{cases} m^2 = 4 \\ 2mn + 4m = 4 \\ n^2 + 4n = -3 \end{cases} \Leftrightarrow \begin{cases} m = 2 \\ n = -1 \end{cases} \text{ hoặc } \begin{cases} m = -2 \\ n = -3. \end{cases}$$

Do đó PT(3) đưa được về dạng (2*).

**Lời giải.** PT(3) $\Leftrightarrow 4x^2 - 4x - 4 = 4\sqrt{8x + 1} \Leftrightarrow (2x - 1)^2 + 4(2x - 1) = (8x + 1) + 4\sqrt{8x + 1}$. Đặt $\begin{cases} u = 2x - 1 \\ v = \sqrt{8x + 1} \end{cases}$ ($v \ge 0$). Khi đó ta có

$$u^2 + 4u = v^2 + 4v \Leftrightarrow (u - v)(u + v + 4) = 0 \Leftrightarrow \left[\begin{array}{l} v = u \\ v = -u - 4. \end{array}\right.$$

Suy ra $\left[\begin{array}{l} \sqrt{8x + 1} = 2x - 1 \\ \sqrt{8x + 1} = -2x - 3. \end{array}\right.$ Giải các PT này ta được nghiệm $x = 3$. $\square$

**Thí dụ 4.** *Giải phương trình* $\sqrt{3x - 2} = -4x^2 + 21x - 22$. (4)

*Phân tích.* Nhân cả hai vế của (4) với $-1$ ta được $4x^2 - 21x + 22 = -\sqrt{3x - 2}$, PT này có HTS là

$$\begin{cases} m^2 = 4 \\ 2mn - m = -18 \\ n^2 - n = 20 \end{cases} \Leftrightarrow \begin{cases} m = 2 \\ n = -4 \end{cases} \text{ hoặc } \begin{cases} m = -2 \\ n = 5. \end{cases}$$

Do đó PT(4) đưa được về dạng (2*).

**Lời giải.** PT(4) tương đương với $4x^2 - 21x + 22 = -\sqrt{3x - 2} \Leftrightarrow (2x - 4)^2 - (2x - 4) = (3x - 2) - \sqrt{3x - 2}$. Đặt $\begin{cases} u = 2x - 4 \\ v = \sqrt{3x - 2} \end{cases}$ ($v \ge 0$). Khi đó ta có

$$u^2 - u = v^2 - v \Leftrightarrow (u - v)(u + v - 1) = 0 \Leftrightarrow \left[\begin{array}{l} v = u \\ v = 1 - u. \end{array}\right.$$

Suy ra $\left[\begin{array}{l} \sqrt{3x - 2} = 2x - 4 \\ \sqrt{3x - 2} = 5 - 2x. \end{array}\right.$ Giải các PT này ta được các nghiệm: $x = \dfrac{23 - \sqrt{97}}{8}$; $x = \dfrac{19 + \sqrt{73}}{8}$. $\square$

**Thí dụ 5.** *Giải phương trình* $27x^2 + 18x = \sqrt{x + \dfrac{4}{3}}$. (5)

*Phân tích.* Nhân cả hai vế của PT(5) với $3$ ta được $81x^2 + 54x = \sqrt{9x + 12}$, PT này có HTS là

$$\begin{cases} m^2 = 81 \\ 2mn + m = 63 \\ n^2 + n = 12 \end{cases} \Leftrightarrow \begin{cases} m = 9 \\ n = 3 \end{cases} \text{ hoặc } \begin{cases} m = -9 \\ n = -4. \end{cases}$$

Do đó PT(5) đưa được về dạng (2*).

**Lời giải.** PT(5) tương đương với $81x^2 + 54x = \sqrt{9x + 12} \Leftrightarrow (9x + 3)^2 + (9x + 3) = (9x + 12) + \sqrt{9x + 12}$. Đặt $\begin{cases} u = 9x + 3 \\ v = \sqrt{9x + 12} \end{cases}$ ($v \ge 0$). Khi đó ta có

$$u^2 + u = v^2 + v \Leftrightarrow (u - v)(u + v + 1) = 0 \Leftrightarrow \left[\begin{array}{l} v = u \\ v = -1 - u. \end{array}\right.$$

Suy ra $\left[\begin{array}{l} \sqrt{9x + 12} = 9x + 3 \\ \sqrt{9x + 12} = -4 - 9x. \end{array}\right.$ Giải các PT này ta được các nghiệm: $x = \dfrac{-5 + \sqrt{37}}{18}$; $x = \dfrac{-7 - \sqrt{33}}{18}$. $\square$

**Thí dụ 6.** *Giải phương trình* $x^4 + \sqrt{x^2 + 3} = 3$. (6)

*Phân tích.* Đặt $x^2 = t \ge 0$, ta có $t^2 - 3 = -\sqrt{t + 3}$, PT này có HTS là

$$\begin{cases} m^2 = 1 \\ 2mn - m = 1 \\ n^2 - n = 0 \end{cases} \Leftrightarrow \begin{cases} m = -1 \\ n = 0 \end{cases} \text{ hoặc } \begin{cases} m = 1 \\ n = 1. \end{cases}$$

Do đó ta có lời giải sau.

**Lời giải.** PT(6) tương đương với $x^4 - 3 = -\sqrt{x^2 + 3} \Leftrightarrow (-x^2)^2 - (-x^2) = (x^2 + 3) - \sqrt{x^2 + 3}$. Đặt $\begin{cases} u = -x^2 \\ v = \sqrt{x^2 + 3} \end{cases}$ ($u \le 0, v > 0$). Khi đó, ta có

$$u^2 - u = v^2 - v \Leftrightarrow (u - v)(u + v - 1) = 0 \Leftrightarrow u + v - 1 = 0$$

(vì $u - v < 0$). Suy ra $\sqrt{x^2 + 3} = x^2 + 1$. Giải PT này ta được nghiệm $x = \pm 1$. $\square$

## 3. Xây dựng phương trình mới

Từ cách giải các phương trình vô tỉ có dạng trên, ta có thể sáng tác những phương trình mới.

1. Xét đẳng thức $u^2 + 3u = v^2 + 3v$:
   - Cho $u = 2x - 1, v = \sqrt{x + 2}$ ta được PT: $4x^2 + x - 4 = 3\sqrt{x + 2}$.
   - Cho $u = x - 1, v = \sqrt{3x + 5}$ ta được PT: $x^2 - 2x - 7 = 3\sqrt{3x + 5}$.
2. Xét đẳng thức $u^2 - \dfrac{1}{2}u = v^2 - \dfrac{1}{2}v$:
   - Cho $u = x - 3, v = \sqrt{x - 1}$ ta được PT: $2x^2 - 15x + 23 + \sqrt{x - 1} = 0$.
   - Cho $u = x, v = \sqrt{2x + 1}$ ta được PT: $\sqrt{2x + 1} = -2x^2 + 5x + 2$.

Như vậy, chúng ta có thể thiết lập được nhiều PT có dạng (1*).

## 4. Kết luận

a) Chúng tôi rất mong nhận được cách giải tương tự như trên đối với PT:

$$ax^3 + bx^2 + cx + d = \sqrt[3]{px + q}.$$

b) PT(1*) đưa được về dạng (2*) khi và chỉ khi PT(1*) đưa được về hệ đối xứng loại 2.

c) Dễ dàng nhận thấy: Nếu PT(1*) đưa được về dạng (2*) thì PT(1*) đưa được về dạng $(p + q\sqrt{dx + e})^2 = (rx + s)^2$. Theo các bạn, điều ngược lại có đúng không?

Cuối cùng mời các bạn vận dụng phương pháp trên để giải các phương trình sau:

1. $4x^2 + 14x + 11 = 4\sqrt{6x + 10}$.
2. $x^2 + \sqrt{x + 5} = 5$.
3. $\sqrt{x + 1} = x^2 + 4x + 5$.
4. $3\sqrt{x - 3} = -x^2 + 2x - 1$.
5. $\sqrt{3x + 1} = -4x^2 + 13x - 5$.
6. $7x^2 + 7x = \sqrt{\dfrac{4x + 9}{28}}$.
7. $3 + \sqrt{3 + \sqrt{x}} = x$.
8. $2x^2 + 4x = \sqrt{\dfrac{x + 3}{2}}$.
9. $2\sqrt{2x - 1} = x^2 - 2x$.
10. $3x^2 + 6x - 3 = \sqrt{\dfrac{x + 7}{3}}$.
11. $\sqrt{2x - 1} = x^2 - 3x + 1$.
12. $x^2 + x + 12\sqrt{x + 1} = 36$.
13. $x^2 - 2x - 3 = \sqrt{x + 3}$.
14. $x^2 - 2 = \sqrt{x + 2}$.
