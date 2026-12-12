---
layout: thtt_article
title: "Giải phương trình bằng phương pháp hằng số biến thiên"
slug: 01-giai-phuong-trinh-bang-phuong-phap-hang-so-bien-thien
section: "Dành cho Trung học cơ sở"
author: "Dương Văn Duy (GV THPT Nguyên Hồng, Bắc Giang)"
issue: 472
month: "10"
year: 2016
magazine_pages: "1"
pages: [3]
lang: vi
permalink: /thtt/472/01-giai-phuong-trinh-bang-phuong-phap-hang-so-bien-thien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Nội dung của phương pháp là biến đổi phương trình đã cho về phương trình bậc 2 đối với một hằng số nào đó, sau đó tính $\Delta$ rồi thay lại tìm nghiệm phương trình ban đầu. Phương pháp hiệu quả với lớp bài toán đặc trưng.*

### Thí dụ 1
Giải phương trình: $x^2 + \sqrt{x + 5} = 5$ $(1)$.

**Lời giải.** ĐK: $x \ge -5$. Khi đó

$$(1) \Leftrightarrow \sqrt{x+5} = 5 - x^2$$

$$\Leftrightarrow x + 5 = 5^2 - 2x^2 \cdot 5 + x^4 \quad (\text{ĐK: } 5 - x^2 \ge 0)$$

$$\Leftrightarrow 5^2 - (2x^2 + 1) \cdot 5 + (x^4 - x) = 0.$$

Coi đây là PT bậc hai ẩn là $5$, ta có:

$$\Delta = (2x^2 + 1)^2 - 4(x^4 - x) = 4x^2 + 4x + 1 = (2x + 1)^2.$$

Từ đó ta được:

$$\left[ \begin{aligned} 5 &= \frac{2x^2 + 1 + 2x + 1}{2} \\ 5 &= \frac{2x^2 + 1 - 2x - 1}{2} \end{aligned} \right. \Leftrightarrow \left[ \begin{aligned} x^2 + x - 4 &= 0 \quad (2) \\ x^2 - x - 5 &= 0 \quad (3) \end{aligned} \right.$$

Giải PT $(2)$ ta được nghiệm $x = \dfrac{-1 \pm \sqrt{17}}{2}$.

Giải PT $(3)$ ta được nghiệm $x = \dfrac{1 \pm \sqrt{21}}{2}$.

Kết hợp với ĐK, PT $(1)$ có các nghiệm:

$$x = \frac{-1 + \sqrt{17}}{2}, \quad x = \frac{1 - \sqrt{21}}{2}.$$

---

### Thí dụ 2
Giải phương trình: $x + \sqrt{\sqrt{x} + 3} = 3$ $(1)$.

**Lời giải.** ĐK: $x \ge 0$. Khi đó

$$(1) \Leftrightarrow \sqrt{\sqrt{x} + 3} = 3 - x \Leftrightarrow \begin{cases} x \le 3 \\ \sqrt{x} + 3 = 3^2 - 2x \cdot 3 + x^2 \end{cases}$$

$$\Leftrightarrow \begin{cases} 0 \le x \le 3 \\ 3^2 - (2x + 1) \cdot 3 + (x^2 - \sqrt{x}) = 0 \quad (*) \end{cases}$$

Coi $(*)$ là PT bậc hai ẩn là $3$, ta có:

$$\Delta = (2x + 1)^2 - 4(x^2 - \sqrt{x}) = 4x + 4\sqrt{x} + 1 = (2\sqrt{x} + 1)^2.$$

Từ đó

$$(*) \Leftrightarrow \left[ \begin{aligned} 3 &= \frac{2x + 1 + 2\sqrt{x} + 1}{2} \\ 3 &= \frac{2x + 1 - 2\sqrt{x} - 1}{2} \end{aligned} \right. \Leftrightarrow \left[ \begin{aligned} x + \sqrt{x} - 2 &= 0 \quad (2) \\ x - \sqrt{x} - 3 &= 0 \quad (3) \end{aligned} \right.$$

Giải $(2)$ ta được nghiệm $x = 1$. Giải $(3)$ ta được nghiệm $x = \left(\dfrac{1 + \sqrt{13}}{2}\right)^2$.

Kết hợp với ĐK, PT $(1)$ có nghiệm $x = 1$.

---

### Thí dụ 3
Giải phương trình: $x^4 + x^3 - 2x^2 + 15x - 25 = 0$ $(1)$.

**Lời giải.** Ta có:

$$(1) \Leftrightarrow 5^2 - 3x \cdot 5 - x^4 - x^3 + 2x^2 = 0.$$

Coi đây là PT bậc hai ẩn là $5$, ta có:

$$\Delta = (3x)^2 - 4(-x^4 - x^3 + 2x^2) = 4x^4 + 4x^3 + x^2 = (2x^2 + x)^2.$$

Từ đó:

$$\left[ \begin{aligned} 5 &= \frac{3x + 2x^2 + x}{2} \\ 5 &= \frac{3x - 2x^2 - x}{2} \end{aligned} \right. \Leftrightarrow \left[ \begin{aligned} x^2 + 2x - 5 &= 0 \\ x^2 - x + 5 &= 0 \end{aligned} \right.$$

Đến đây việc giải tiếp xin dành cho bạn đọc.

---

### BÀI TẬP TƯƠNG TỰ

1. $x^4 - x^2 + 2\sqrt{5}x - 5 = 0$.
   *(HD: Đưa về PT bậc hai ẩn $\sqrt{5}$: $\sqrt{5}^2 - 2x \cdot \sqrt{5} + x^2 - x^4 = 0$).*
2. $x^2 + \sqrt{x + 2} = 2$.
3. $x + \sqrt{11 + \sqrt{x}} = 11$.
