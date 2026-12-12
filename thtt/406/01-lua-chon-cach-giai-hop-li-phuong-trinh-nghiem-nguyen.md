---
layout: thtt_article
title: "Lựa chọn cách giải hợp lí cho phương trình nghiệm nguyên"
slug: "01-lua-chon-cach-giai-hop-li-phuong-trinh-nghiem-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 406
month: "04"
year: 2011
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/406/01-lua-chon-cach-giai-hop-li-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Nghiệm nguyên là một đề tài lí thú của Số học. Nếu chú ý đến đặc điểm của mỗi phương trình nghiệm nguyên khi giải, ta sẽ lựa chọn được những cách giải hết sức đơn giản.

### 1. Xét đặc điểm của các ẩn và biểu thức chứa ẩn

**★ Thí dụ 1.** *Tìm nghiệm nguyên của phương trình $x^2 + 12x = y^2$.*

**Một cách giải.** PT tương đương $(x + 6)^2 - y^2 = 36 \Leftrightarrow (x + 6 + y)(x + 6 - y) = 36$.

Suy ra $x + 6 + y$ và $x + 6 - y$ là ước của $36$. Vì $36$ có $18$ ước nên cách làm trực tiếp phải xét $18$ trường hợp, thu được sáu nghiệm $(x; y)$ là $(0; 0)$, $(-12; 0)$, $(-16; 8)$, $(-16; -8)$, $(4; 8)$, $(4; -8)$. $\square$

*Nhận xét 1:* Vì $y$ chỉ có số mũ chẵn nên giả sử $y \ge 0$, khi đó $x + 6 + y \ge x + 6 - y$, loại được 8 trường hợp; cuối cùng bổ sung thêm các nghiệm đổi dấu $y$.

*Nhận xét 2:* Vì $(x + 6 + y) - (x + 6 - y) = 2y$ nên hai thừa số cùng tính chẵn lẻ, chỉ cần xét 4 trường hợp:

| $x + 6 + y$ | $-2$ | $6$ | $-6$ | $18$ |
|---|---|---|---|---|
| $x + 6 - y$ | $-18$ | $6$ | $-6$ | $2$ |

*Nhận xét 3:* PT có dạng $x(x + 12) = y^2$. Nếu $y = 0$ thì $x = 0$ hoặc $x = -12$. Nếu $y > 0$ thì $x + 6 + y > x + 6 - y$, chỉ còn 2 hệ:

$$\begin{cases} x + 6 + y = -2 \\ x + 6 - y = -18 \end{cases} \qquad \text{hoặc} \qquad \begin{cases} x + 6 + y = 18 \\ x + 6 - y = 2. \end{cases}$$

**★ Thí dụ 2.** *Tìm số nguyên $x$ để $x^2 - 4x + 7$ là một số chính phương.*

**Một cách giải.** Đặt $x^2 - 4x + 7 = y^2$ ($y \in \mathbb{N}$), viết lại thành $(x - 2)^2 + 3 = y^2 \Leftrightarrow (y + x - 2)(y - x + 2) = 3$. Xét 4 khả năng ước của $3$ tìm được $x = 1$ và $x = 3$. $\square$

*Nhận xét:* Nếu tận dụng $y \in \mathbb{N}$ và viết $(x - 2)^2 - y^2 = -3 \Leftrightarrow (x - 2 + y)(x - 2 - y) = -3$, do $x - 2 + y \ge x - 2 - y$ nên chỉ cần xét 2 khả năng:

$$\begin{cases} x - 2 + y = 3 \\ x - 2 - y = -1 \end{cases} \qquad \text{hoặc} \qquad \begin{cases} x - 2 + y = 1 \\ x - 2 - y = -3. \end{cases}$$

### 2. Lựa chọn $x$ hay $y$ làm ẩn?

**★ Thí dụ 3.** *Tìm nghiệm nguyên của phương trình $x^2 y^2 - xy = x^2 + 2y^2$.*

**Phân tích.** Nếu viết $(y^2 - 1)x^2 - yx - 2y^2 = 0$ theo ẩn $x$, ta được $\Delta = y^2(8y^2 - 7)$; điều kiện $8y^2 - 7$ là số chính phương không chặn được $y$. Do đó ta đổi vai trò ẩn!

**Lời giải.** Viết PT dưới dạng $(x^2 - 2)y^2 - xy - x^2 = 0$ $(2)$. Vì $x \in \mathbb{Z}$ nên $x^2 - 2 \ne 0$, nên $(2)$ là PT bậc hai ẩn $y$ có $\Delta = x^2(4x^2 - 7)$.
- Với $x = 0$ thì $y = 0$.
- Với $x \ne 0$ thì $4x^2 - 7 = m^2$ ($m \in \mathbb{N}$) $\Leftrightarrow (2x - m)(2x + m) = 7$, tìm được $x = \pm 2$.

Thay vào $(2)$ tìm $y$, thu được 5 nghiệm nguyên $(x; y)$: $(0; 0)$, $(2; -1)$, $(2; 2)$, $(-2; 1)$, $(-2; -2)$. $\square$

### 3. Sử dụng ẩn phụ như thế nào?

**★ Thí dụ 4.** *Tìm nghiệm nguyên của phương trình $\sqrt{9x^2 + 16x + 96} = 3x - 16y - 24$ $(1)$.*

**Một cách giải.** Đặt $3x - 16y - 24 = m$ ($m \in \mathbb{N}$), bình phương và nhân 9:

$$81x^2 + 9 \cdot 16x + 864 = 9m^2 \Leftrightarrow (9x + 8)^2 - (3m)^2 = -800 \Leftrightarrow (9x + 8 - 3m)(9x + 8 + 3m) = -800. \quad (2)$$

Nếu giữ nguyên ẩn $m$, ta phải xét tới 12 cặp ước của $-800$, tìm được 6 cặp $(x; m)$, từ đó ra hai nghiệm nguyên $(x; y)$ là $(-23; -10)$ và $(1; -2)$. $\square$

*Nhận xét:* Sau khi có $(2)$, thay ngược $m = 3x - 16y - 24$ trở lại vào $(2)$ ta thu gọn ngay được:

$$(9x - 24y - 32)(3y + 5) = -25.$$

Vì $3y + 5$ là ước của $25$ và chia $3$ dư $2$ nên chỉ có 3 khả năng:

| $3y + 5$ | $-1$ | $5$ | $-25$ |
|---|---|---|---|
| $y$ | $-2$ | $0$ | $-10$ |
| $x$ | $1$ | $3$ | $-23$ |

Loại $(3; 0)$ vì khi đó $m < 0$. Chỉ còn hai nghiệm $(1; -2)$ và $(-23; -10)$!

### Bài tập tự luyện

1. Tìm các số nguyên $x$ để $x^2 - 2x - 11$ là một số chính phương.
2. Tìm nghiệm nguyên của phương trình $x + y + 3xy = (x + y)^2$.
3. Tìm nghiệm tự nhiên của phương trình $x^3 + x^2 + x + 1 = 2^y$.
4. Tìm nghiệm nguyên dương của phương trình $2 + \sqrt{x + \dfrac{1}{2} + \sqrt{x + \dfrac{1}{4}}} = y$.
