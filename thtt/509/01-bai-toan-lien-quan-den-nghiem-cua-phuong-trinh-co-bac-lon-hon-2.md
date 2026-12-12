---
layout: thtt_article
title: "Bài toán liên quan đến nghiệm của phương trình có bậc lớn hơn 2"
slug: 01-bai-toan-lien-quan-den-nghiem-cua-phuong-trinh-co-bac-lon-hon-2
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 509
month: "11"
year: 2019
magazine_pages: "1–7"
pages: [3, 4, 5, 6, 7, 8, 9]
lang: vi
permalink: /thtt/509/01-bai-toan-lien-quan-den-nghiem-cua-phuong-trinh-co-bac-lon-hon-2/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Một số phương trình có bậc lớn hơn hai đưa được về dạng phương trình bậc hai. Dựa vào tính chất nghiệm của phương trình bậc hai chúng ta có thể giải được một số bài toán về nghiệm của phương trình có bậc lớn hơn hai.

## DẠNG 1. PHƯƠNG TRÌNH BẬC BỐN

**Bài 1.1.** *Chứng minh số*

$$x_0 = \sqrt{2 + \sqrt{2 + \sqrt{3}}} - \sqrt{6 - 3\sqrt{2 + \sqrt{3}}}$$

*là một nghiệm của phương trình $x^4 - 16x^2 + 32 = 0$.*

**Lời giải.** Đặt $a = \sqrt{2 + \sqrt{2 + \sqrt{3}}},\; b = \sqrt{6 - 3\sqrt{2 + \sqrt{3}}}$.

Ta có: $a^2 + b^2 = 8 - 2\sqrt{2 + \sqrt{3}};\; ab = \sqrt{6 - 3\sqrt{3}}$.

Vì $x_0 = a - b$ nên

$$x_0^2 = a^2 + b^2 - 2ab = 8 - 2\sqrt{2 + \sqrt{3}} - 2\sqrt{6 - 3\sqrt{3}}$$

$$\Leftrightarrow 8 - x_0^2 = 2\sqrt{2 + \sqrt{3}} + 2\sqrt{6 - 3\sqrt{3}} \quad (\text{ĐK: } 8 \le x_0^2 \text{ hay đúng hơn } x_0^2 \le 8)$$

$$\Leftrightarrow (8 - x_0^2)^2 = \left(2\sqrt{2 + \sqrt{3}}\right)^2 + \left(2\sqrt{6 - 3\sqrt{3}}\right)^2 + 8\sqrt{3(4 - 3)}$$

$$\Leftrightarrow x_0^4 - 16x_0^2 + 32 = 0.$$

Vậy $x_0$ là nghiệm của PT: $x^4 - 16x^2 + 32 = 0$.

*Nhận xét.* Thay giá trị $x_0$ trực tiếp vào vế trái PT đã cho để giải bài toán thì phức tạp, cho nên ta biến đổi giá trị $x_0$ một cách hợp lý để giải bài toán.

**Bài 1.2.** *Cho phương trình: $x^4 - 6x^2 + 4 = 0$. Chứng minh phương trình đã cho có 4 nghiệm phân biệt. Tính giá trị của biểu thức $P = x_1^6 + x_2^6 + x_3^6 + x_4^6$ (với $x_1, x_2, x_3, x_4$ là các nghiệm của phương trình).*

**Lời giải.** Đặt $x^2 = t\; (t \ge 0)$, PT đã cho trở thành:

$$t^2 - 6t + 4 = 0 \quad (1).$$

PT(1) có:

$$\begin{cases} \Delta' = (-3)^2 - 4 > 0 \\ t_1 + t_2 = 6 > 0 \\ t_1 t_2 = 4 > 0 \end{cases}$$

Do đó PT(1) có 2 nghiệm dương phân biệt. Suy ra PT đã cho có 4 nghiệm phân biệt: $x_{1,2} = \pm\sqrt{t_1};\; x_{3,4} = \pm\sqrt{t_2}$. Suy ra:

$$P = x_1^6 + x_2^6 + x_3^6 + x_4^6 = 2(t_1^3 + t_2^3) = 2(t_1 + t_2)^3 - 6t_1 t_2 (t_1 + t_2) = 288.$$

*Nhận xét.* Đặt ẩn phụ đưa PT đã cho về PT bậc hai và sử dụng tính chất nghiệm của PT bậc hai để tính giá trị của biểu thức $P$.

**Bài 1.3.** *Cho phương trình: $x^4 + 2mx^2 + 4 = 0$. Tìm giá trị của tham số $m$ để phương trình có 4 nghiệm $x_1, x_2, x_3, x_4$ thỏa mãn*

$$x_1^4 + x_2^4 + x_3^4 + x_4^4 = 32.$$

**Lời giải.** Ký hiệu PT: $x^4 + 2mx^2 + 4 = 0\; (1)$. Đặt $x^2 = t \ge 0$, PT(1) trở thành:

$$t^2 + 2mt + 4 = 0 \quad (2).$$

PT(1) có 4 nghiệm phân biệt $\Leftrightarrow$ PT(2) có 2 nghiệm dương phân biệt $t_1, t_2$

$$\Leftrightarrow \begin{cases} \Delta' = m^2 - 4 > 0 \\ t_1 + t_2 = -2m > 0 \\ t_1 t_2 = 4 > 0 \end{cases} \Leftrightarrow m < -2.$$

Khi đó PT(1) có 4 nghiệm: $x_{1,2} = \pm\sqrt{t_1};\; x_{3,4} = \pm\sqrt{t_2}$. Ta có:

$$x_1^4 + x_2^4 + x_3^4 + x_4^4 = 2(t_1^2 + t_2^2) = 2(t_1 + t_2)^2 - 4t_1 t_2 = 8m^2 - 16.$$

Từ giả thiết $x_1^4 + x_2^4 + x_3^4 + x_4^4 = 32$ suy ra $8m^2 - 16 = 32 \Rightarrow m = -\sqrt{6}$ (vì $m < -2$).

*Nhận xét.* Dạng bài toán tìm giá trị của tham số biết hệ thức chứa nghiệm của PT bậc bốn.

**Bài 1.4.** *Cho phương trình ẩn $x$:*

$$x^4 - 18x^3 + kx^2 + 200x - 1984 = 0.$$

*Biết rằng trong các nghiệm của phương trình có hai nghiệm tích là $-32$. Hãy xác định $k$.*

**Lời giải.** Gọi $x_1, x_2, x_3, x_4$ là 4 nghiệm của PT đã cho và giả sử $x_1 x_2 = -32$.

Suy ra: $x_3 x_4 = \dfrac{x_1 x_2 x_3 x_4}{x_1 x_2} = \dfrac{-1984}{-32} = 62$. Từ đó tồn tại 2 số $p, q$ sao cho:

$$\begin{aligned}
x^4 - 18x^3 + kx^2 + 200x - 1984 &= (x - x_1)(x - x_2)(x - x_3)(x - x_4) \\
&= (x^2 - px - 32)(x^2 - qx + 62) \\
&= x^4 - (p + q)x^3 + (62 + pq - 32)x^2 + (-62p + 32q)x - 1984.
\end{aligned}$$

Đồng nhất hệ số hai vế, ta có:

$$\begin{cases} p + q = 18 \\ -62p + 32q = 200 \\ k = 62 + pq - 32. \end{cases}$$

Hai PT đầu của hệ trên cho ta $p = 4,\; q = 14$. Suy ra $k = 62 + 4 \cdot 14 - 32 = 86$.

*Nhận xét.* Ta đã dùng kết quả: Nếu phương trình bậc bốn $x^4 + ax^3 + bx^2 + cx + d = 0$ có bốn nghiệm $x_1, x_2, x_3, x_4$ thì $x_1 x_2 x_3 x_4 = d$.

**Bài 1.5.** *Chứng minh rằng nếu phương trình $x^4 + ax^3 + bx^2 + ax + 1 = 0$ ($x$ là ẩn số) có nghiệm thì $a^2 + (b - 2)^2 > 3$.*

**Lời giải.** Giả sử $x_0$ là nghiệm của PT đã cho, ta có: $x_0^4 + ax_0^3 + bx_0^2 + ax_0 + 1 = 0\; (1)$.

Dễ thấy $x_0 \ne 0$, chia cả hai vế của (1) cho $x_0^2$ ta được:

$$x_0^2 + ax_0 + b + \frac{a}{x_0} + \frac{1}{x_0^2} = 0 \Leftrightarrow \left(x_0 + \frac{1}{x_0}\right)^2 + a\left(x_0 + \frac{1}{x_0}\right) + b - 2 = 0 \quad (2).$$

Đặt $y_0 = x_0 + \dfrac{1}{x_0} \Rightarrow y_0^2 \ge 4\; (3)$. Khi đó (2) trở thành: $y_0^2 + ay_0 + b - 2 = 0$.

Suy ra: $-y_0^2 = ay_0 + (b - 2) \Rightarrow y_0^4 = [ay_0 + (b - 2)]^2 \le [a^2 + (b - 2)^2](y_0^2 + 1)$

$$\Rightarrow y_0^4 - 1 < [a^2 + (b - 2)^2](y_0^2 + 1) \Leftrightarrow y_0^2 - 1 < a^2 + (b - 2)^2.$$

Kết hợp với (3) suy ra: $4 - 1 \le y_0^2 - 1 < a^2 + (b - 2)^2 \Rightarrow a^2 + (b - 2)^2 > 3$.

*Nhận xét.* Dạng phương trình đối xứng. Áp dụng BĐT Bunyakovsky ta chứng minh được bài toán.

**Bài 1.6.** *Cho phương trình ẩn $x$:*

$$(x + 1)^4 - (m - 1)(x + 1)^2 - m^2 + m - 1 = 0 \quad (*).$$

*a) Chứng minh phương trình $(*)$ luôn có 2 nghiệm phân biệt $x_1, x_2$ với mọi $m$.*  
*b) Tìm $m$ để cho $|x_1| + |x_2| = 2$.*

**Lời giải.** a) Đặt $(x + 1)^2 = y \ge 0$. Ta có PT: $y^2 - (m - 1)y - m^2 + m - 1 = 0$.

Ta có hệ số $a = 1,\; b = -(m - 1),\; c = -m^2 + m - 1 = -\left[\left(m - \dfrac{1}{2}\right)^2 + \dfrac{3}{4}\right] < 0$.

Vì $ac < 0$ nên PT có 2 nghiệm phân biệt trái dấu: $y_2 < 0 < y_1$. Với $y_1 > 0$, từ $(x + 1)^2 = y_1 > 0 \Rightarrow x_{1,2} = -1 \pm \sqrt{y_1}$. Vậy PT đã cho có hai nghiệm phân biệt với mọi $m$.

b) Xét $x_1 = -1 + \sqrt{y_1} > x_2 = -1 - \sqrt{y_1}$. Ta có:

$$|x_1| + |x_2| = 2 \Leftrightarrow |-1 + \sqrt{y_1}| + |-1 - \sqrt{y_1}| = 2 \quad (1).$$

Ta có BĐT: $|A| \ge A$, dấu bằng xảy ra khi và chỉ khi $A \ge 0$. Do đó:

$$|-1 + \sqrt{y_1}| + |-1 - \sqrt{y_1}| = |1 - \sqrt{y_1}| + |1 + \sqrt{y_1}| \ge 1 - \sqrt{y_1} + 1 + \sqrt{y_1} = 2 \quad (2).$$

Từ (1) và (2) suy ra: $1 - \sqrt{y_1} \ge 0 \Leftrightarrow y_1 \le 1\; (3)$. Giải PT bậc hai ẩn $y$ ta có:

$$y_1 = \frac{m - 1 + \sqrt{5m^2 - 6m + 5}}{2} \le 1 \Leftrightarrow \sqrt{5m^2 - 6m + 5} \le 3 - m$$

$$\Leftrightarrow \begin{cases} 3 - m \ge 0 \\ 5m^2 - 6m + 5 \le 9 - 6m + m^2 \end{cases} \Leftrightarrow \begin{cases} m \le 3 \\ -1 \le m \le 1 \end{cases} \Leftrightarrow -1 \le m \le 1.$$

*Nhận xét.* Kết hợp quan hệ giữa nghiệm của PT bậc 2 và PT bậc 4, vận dụng tính chất giá trị tuyệt đối để giải bài toán.

**Bài 1.7.** *Cho phương trình ẩn $x$:*

$$\left(\frac{1}{x}\right)^2 + \left(\frac{1}{x + 1}\right)^2 = m \quad (*)$$

*a) Giải phương trình với $m = 15$.*  
*b) Tìm $m$ để phương trình có 4 nghiệm phân biệt.*

**Lời giải.** a) Ta có:

$$\left(\frac{1}{x}\right)^2 + \left(\frac{1}{x + 1}\right)^2 = \frac{(x + 1)^2 + x^2}{x^2 (x + 1)^2} = \frac{1}{x^2 (x + 1)^2} + \frac{2x(x + 1)}{x^2 (x + 1)^2} = \frac{1}{x^2 (x + 1)^2} + \frac{2}{x(x + 1)}.$$

ĐK: $x \ne 0,\; x \ne -1$. Đặt $t = \dfrac{1}{x(x + 1)}$. PT đã cho có dạng: $t^2 + 2t - m = 0\; (1)$.

Khi $m = 15$ thì $(1) \Leftrightarrow t^2 + 2t - 15 = 0$. PT có nghiệm $t_1 = -5;\; t_2 = 3$.

- Với $t = -5$ ta có: $\dfrac{1}{x(x + 1)} = -5 \Leftrightarrow 5x^2 + 5x + 1 = 0$. PT có nghiệm $x = \dfrac{-5 \pm \sqrt{5}}{10}$.
- Với $t = 3$ ta có: $\dfrac{1}{x(x + 1)} = 3 \Leftrightarrow 3x^2 + 3x - 1 = 0$. PT có nghiệm $x = \dfrac{-3 \pm \sqrt{21}}{6}$.

b) PT$(*)$ có 4 nghiệm phân biệt thì PT: $t^2 + 2t - m = 0\; (1)$ có 2 nghiệm phân biệt $\Leftrightarrow \Delta' = 1 + m > 0 \Leftrightarrow m > -1$.

Gọi $t_1, t_2$ là nghiệm của PT(1), khi đó: $\dfrac{1}{x(x + 1)} = t_1\; (2);\; \dfrac{1}{x(x + 1)} = t_2\; (3)$.

Ta có: $(2) \Leftrightarrow t_1 x^2 + t_1 x - 1 = 0$, PT có 2 nghiệm phân biệt $\Leftrightarrow \Delta = t_1^2 + 4t_1 > 0 \Leftrightarrow \left[\begin{array}{l} t_1 > 0 \\ t_1 < -4 \end{array}\right.$.

Tương tự: $(3) \Leftrightarrow t_2 x^2 + t_2 x - 1 = 0$, PT có 2 nghiệm phân biệt $\Leftrightarrow \left[\begin{array}{l} t_2 > 0 \\ t_2 < -4 \end{array}\right.$.

Vậy PT $t^2 + 2t - m = 0$ phải có 2 nghiệm phân biệt thỏa mãn: $t_1 < t_2 < -4$ hoặc $0 < t_1 < t_2$ hoặc $t_1 < -4 < 0 < t_2$. Theo hệ thức Viète: $t_1 + t_2 = -2$, không thỏa mãn $t_1 < t_2 < -4$ hoặc $0 < t_1 < t_2$. Do đó: $t_1 < -4 < 0 < t_2$. Ta có $-1 - \sqrt{m + 1} < -1 + \sqrt{m + 1}$, suy ra:

$$\begin{cases} -1 - \sqrt{1 + m} < -4 \\ -1 + \sqrt{m + 1} > 0 \end{cases} \Leftrightarrow \begin{cases} m > 8 \\ m > 0 \end{cases} \Rightarrow m > 8.$$

*Nhận xét.* Ta đã đặt ẩn phụ để đưa PT đã cho về PT bậc hai và từ tính chất nghiệm của PT bậc hai, suy ra điều kiện để PT đã cho có 4 nghiệm.

**Bài 1.8.** *Cho phương trình ẩn $x$: $x + 3(m - 3x^2)^2 = m$.*  
*a) Giải phương trình với $m = 2$.*  
*b) Tìm $m$ để phương trình có nghiệm.*

**Lời giải.** Ký hiệu: $x + 3(m - 3x^2)^2 = m\; (1)$. Đặt $m - 3x^2 = y$, ta có hệ:

$$\begin{cases} m - 3x^2 = y & (2) \\ x + 3y^2 = m & (3) \end{cases} \quad (*).$$

Cộng (2) với (3) suy ra: $x - y + 3y^2 - 3x^2 = 0 \Leftrightarrow (x - y)[1 - 3(x + y)] = 0$.

- Xét $x - y = 0 \Leftrightarrow x = y$.
- Xét $1 - 3(x + y) = 0 \Leftrightarrow x + y = \dfrac{1}{3} \Leftrightarrow y = \dfrac{1}{3} - x$.

a) Với $m = 2$, thay vào (2) ta có: $2 - 3x^2 = y$.

- Với $x = y$, suy ra: $2 - 3x^2 = x \Leftrightarrow 3x^2 + x - 2 = 0 \Leftrightarrow x_1 = -1;\; x_2 = \dfrac{2}{3}$.
- Với $y = \dfrac{1}{3} - x$, suy ra: $2 - 3x^2 = \dfrac{1}{3} - x \Leftrightarrow 9x^2 - 3x - 5 = 0$. PT có nghiệm $x_{3,4} = \dfrac{1 \pm \sqrt{21}}{6}$.

Vậy với $m = 2$, PT có nghiệm: $x_1 = -1;\; x_2 = \dfrac{2}{3};\; x_{3,4} = \dfrac{1 \pm \sqrt{21}}{6}$.

b) Với $y = x$, thay vào PT(2) ta có: $m - 3x^2 = x \Leftrightarrow 3x^2 + x - m = 0\; (4)$. PT(4) có nghiệm khi $\Delta \ge 0 \Leftrightarrow 1 + 12m \ge 0 \Leftrightarrow m \ge \dfrac{-1}{12}\; (5)$.

Với $y = \dfrac{1}{3} - x$, thay vào PT(2) ta có: $m - 3x^2 = \dfrac{1}{3} - x \Leftrightarrow 9x^2 - 3x + 1 - 3m = 0\; (6)$. PT(6) có nghiệm khi $\Delta \ge 0 \Leftrightarrow (-3)^2 - 4 \cdot 9 \cdot (1 - 3m) \ge 0 \Leftrightarrow m \ge \dfrac{1}{4}\; (7)$.

Kết hợp (5) với (7), PT(1) có nghiệm khi $m \ge \dfrac{-1}{12}$.

*Nhận xét.* Đưa PT đã cho về HPT dạng đối xứng. Từ đó tìm điều kiện để PT bậc bốn có nghiệm.

## DẠNG 2. PHƯƠNG TRÌNH BẬC BA

**Bài 2.1.** *Cho $a, b > 0$. Biết rằng phương trình ẩn $x$: $x^3 - x^2 + 3ax - b = 0$ có ba nghiệm (không nhất thiết phân biệt), chứng minh $\dfrac{a^3}{b^3} + 27b \ge 28$.*

**Lời giải.** Gọi $x_1, x_2, x_3$ là nghiệm của PT. Theo hệ thức Viète cho PT bậc 3 ta có:

$$\begin{cases} x_1 + x_2 + x_3 = 1 > 0 \\ x_1 x_2 + x_2 x_3 + x_3 x_1 = 3a > 0 \\ x_1 x_2 x_3 = b > 0. \end{cases}$$

Giả sử $x_1 < 0$, từ $x_1 x_2 x_3 > 0$ suy ra $x_2 x_3 < 0$. Từ $x_1(x_2 + x_3) + x_2 x_3 > 0 \Rightarrow x_1(x_2 + x_3) > 0$, mà $x_1 < 0$, suy ra: $x_2 + x_3 < 0$. Do đó $x_1 + x_2 + x_3 < 0$, vô lí. Vậy $x_1 > 0$. Chứng minh tương tự có: $x_2 > 0,\; x_3 > 0$. Ta có:

$$1 = x_1 + x_2 + x_3 \ge 3\sqrt[3]{x_1 x_2 x_3} \Rightarrow 1 \ge 3\sqrt[3]{b} \Leftrightarrow 1 \ge 27b;$$

$$3a = x_1 x_2 + x_1 x_3 + x_2 x_3 \ge 3\sqrt[3]{x_1^2 x_2^2 x_3^2} \Rightarrow a \ge \sqrt[3]{b^2} \Leftrightarrow a^3 \ge b^2 \Rightarrow \frac{a^3}{b^3} \ge \frac{1}{b} \quad (1).$$

Ta chứng minh: $\dfrac{1}{b} \ge 28 - 27b \Leftrightarrow 27b^2 - 28b + 1 \ge 0 \Leftrightarrow (27b - 1)(b - 1) \ge 0$ (luôn đúng, vì $1 \ge 27b$).

Do đó $\dfrac{1}{b} \ge 28 - 27b\; (2)$. Từ (1) và (2), suy ra:

$$\frac{a^3}{b^3} \ge \frac{1}{b} \ge 28 - 27b \Rightarrow \frac{a^3}{b^3} + 27b \ge 28.$$

Đẳng thức xảy ra khi $b = \dfrac{1}{27};\; a^3 = b^2 \Leftrightarrow a = \dfrac{1}{9};\; b = \dfrac{1}{27}$.

*Nhận xét.* Mọi phương trình bậc ba đều đưa được về dạng $x^3 + ax^2 + bx + c = 0$. Nếu phương trình có 3 nghiệm $x_1, x_2, x_3$ (không nhất thiết phân biệt), ta có:

$$\begin{cases} x_1 + x_2 + x_3 = -a \\ x_1 x_2 + x_2 x_3 + x_3 x_1 = b \\ x_1 x_2 x_3 = -c \end{cases}$$

đây chính là hệ thức Viète của phương trình bậc 3.

**Bài 2.2.** *Cho biết phương trình ẩn $x$: $ax^3 + bx^2 + cx + d = 0\; (a \ne 0)$ có 3 nghiệm dương $x_1, x_2, x_3$. Chứng minh*

$$x_1^7 + x_2^7 + x_3^7 \ge \frac{-b^3 c^2}{81 a^5}.$$

**Lời giải.** Ta có PT: $x^3 + \dfrac{b}{a}x^2 + \dfrac{c}{a}x + \dfrac{d}{a} = 0$. Suy ra: $x_1 + x_2 + x_3 = -\dfrac{b}{a};\; x_1 x_2 + x_2 x_3 + x_3 x_1 = \dfrac{c}{a}$.

Do đó:

$$\frac{-b^3 c^2}{81 a^5} = \frac{1}{81}\left(-\frac{b}{a}\right)^3 \left(\frac{c}{a}\right)^2 = \frac{1}{81}(x_1 + x_2 + x_3)^3 (x_1 x_2 + x_2 x_3 + x_3 x_1)^2.$$

Khi đó BĐT cần chứng minh tương đương với

$$x_1^7 + x_2^7 + x_3^7 \ge \frac{1}{81}(x_1 + x_2 + x_3)^3 (x_1 x_2 + x_2 x_3 + x_3 x_1)^2 \quad (1).$$

Dễ thấy: $x_1 x_2 + x_2 x_3 + x_3 x_1 \le \dfrac{1}{3}(x_1 + x_2 + x_3)^2$. Vì $x_1, x_2, x_3 > 0$ nên:

$$\frac{1}{81}(x_1 + x_2 + x_3)^3 (x_1 x_2 + x_2 x_3 + x_3 x_1)^2 \le \frac{1}{729}(x_1 + x_2 + x_3)^7 \quad (2).$$

Ta sẽ chứng minh:

$$x_1^7 + x_2^7 + x_3^7 \ge \frac{1}{729}(x_1 + x_2 + x_3)^7 \quad (3).$$

Thật vậy, áp dụng liên tiếp BĐT Bunyakovsky ta có:

$$\begin{aligned}
(x_1 + x_2 + x_3)(x_1^7 + x_2^7 + x_3^7) &\ge (x_1^4 + x_2^4 + x_3^4)^2 \\
&= \frac{1}{9}\left[(1^2 + 1^2 + 1^2)(x_1^4 + x_2^4 + x_3^4)\right]^2 \ge \frac{1}{9}(x_1^2 + x_2^2 + x_3^2)^4 \\
&= \frac{1}{729}\left[(1^2 + 1^2 + 1^2)(x_1^2 + x_2^2 + x_3^2)\right]^4 \\
&\ge \frac{1}{729}(x_1 + x_2 + x_3)^8 \Rightarrow x_1^7 + x_2^7 + x_3^7 \ge \frac{1}{729}(x_1 + x_2 + x_3)^7.
\end{aligned}$$

Từ (1), (2) và (3) suy ra điều cần chứng minh.

*Nhận xét.* Dựa vào hệ thức Viète của phương trình bậc ba, ta đưa BĐT cần chứng minh về BĐT chỉ còn theo các nghiệm $x_1, x_2, x_3$. Áp dụng BĐT Bunyakovsky để hoàn thành chứng minh.

**Bài 2.3.** *Tìm tất cả các số nguyên dương $p > 1$ sao cho phương trình ẩn $x$ sau có nghiệm duy nhất:*

$$x^3 + px^2 + \left(p - 1 + \frac{1}{p - 1}\right)x + 1 = 0.$$

**Lời giải.** PT đã cho tương đương với

$$x^3 + (p - 1)x^2 + x^2 + (p - 1)x + \frac{x}{p - 1} + 1 = 0 \Leftrightarrow (x + p - 1)\left(x^2 + x + \frac{1}{p - 1}\right) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = -p + 1 \quad (2) \\ x^2 + x + \dfrac{1}{p - 1} = 0 \quad (3). \end{array}\right.$$

Để PT(1) có nghiệm duy nhất ta có các trường hợp sau:

- Trường hợp PT(3) vô nghiệm $\Leftrightarrow \Delta = 1 - 4 \cdot \dfrac{1}{p - 1} < 0 \Leftrightarrow p < 5$. Mà $p > 1,\; p$ là số nguyên dương nên $p \in \{2; 3; 4\}$. Với $p = 2;\; p = 3;\; p = 4$ thì (2) có các nghiệm lần lượt là: $x = -1;\; -2;\; -3$.
- Trường hợp PT(3) có nghiệm kép $x = 1 - p,\; p > 1$:

$$\Leftrightarrow \begin{cases} \Delta = 0 \\ (1 - p)^2 + 1 - p + \dfrac{1}{p - 1} = 0 \end{cases} \Leftrightarrow \begin{cases} p = 5 \\ (1 - p)^2 + 1 - p + \dfrac{1}{p - 1} = 0 \quad (*). \end{cases}$$

Với $p = 5$, thay vào PT$(*)$ không thỏa mãn. Khi đó không tìm được $p$.

Vậy các giá trị tìm là $p \in \{2; 3; 4\}$.

*Nhận xét.* Ta đưa PT bậc 3 đã cho về tích của một PT bậc nhất và một PT bậc hai. Từ đó tìm được giá trị của tham số để PT có nghiệm duy nhất.

**Bài 2.4.** *Cho phương trình ẩn $x$:*

$$\frac{x^6 - 1}{x^3} - (2a + 1)\cdot \frac{x^2 - 1}{x} + 2a - 3 = 0 \quad (*).$$

*1) Giải phương trình $(*)$ khi $a = 1$.*  
*2) Tìm $a$ để phương trình $(*)$ có nhiều hơn 2 nghiệm dương phân biệt.*

**Lời giải.** 1) ĐK: $x \ne 0$. Đặt $t = \dfrac{x^2 - 1}{x} = x - \dfrac{1}{x} \Rightarrow \dfrac{x^6 - 1}{x^3} = x^3 - \dfrac{1}{x^3} = t^3 + 3t$.

Khi đó PT$(*)$ có dạng:

$$t^3 + 3t - (2a + 1)t + 2a - 3 = 0 \Leftrightarrow t^3 + (2 - 2a)t + 2a - 3 = 0 \Leftrightarrow (t - 1)(t^2 + t + 3 - 2a) = 0 \quad (2).$$

Khi $a = 1$, PT(2) có dạng: $(t - 1)(t^2 + t + 1) = 0 \Leftrightarrow t = 1$ (vì $t^2 + t + 1 > 0$). Với $t = 1$, ta có:

$$\frac{x^2 - 1}{x} = 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{5}}{2}.$$

2) PT(2) $\Leftrightarrow \left[\begin{array}{l} t = 1 \quad (3) \\ t^2 + t + 3 - 2a = 0 \quad (4). \end{array}\right.$

- Với $t = 1$, $(*)$ có nghiệm dương $x = \dfrac{1 + \sqrt{5}}{2}$.
- Giả sử $t_1$ là một nghiệm của (4), khi đó PT $\dfrac{x^2 - 1}{x} = t_1 \Leftrightarrow x^2 - t_1 x - 1 = 0$ luôn có 2 nghiệm phân biệt trái dấu.

Vì vậy để PT$(*)$ có nhiều hơn 2 nghiệm dương phân biệt thì PT(4) phải có hai nghiệm phân biệt $t \ne 1$:

$$\Leftrightarrow \begin{cases} \Delta = 8a - 11 > 0 \\ 1^2 + 1 + 3 - 2a \ne 0 \end{cases} \Leftrightarrow \begin{cases} a > \dfrac{11}{8} \\ a \ne \dfrac{5}{2}. \end{cases}$$

Vậy PT$(*)$ có nhiều hơn 2 nghiệm dương phân biệt khi: $a > \dfrac{11}{8};\; a \ne \dfrac{5}{2}$.

*Nhận xét.* Ta đã đặt ẩn phụ hợp để đưa PT đã cho về PT bậc ba, sau đó đưa về tích của PT bậc nhất và PT bậc hai. Xét quan hệ nghiệm của hai PT, từ đó tìm được giá trị tham số để PT có nhiều hơn 2 nghiệm dương phân biệt.

## DẠNG 3. PHƯƠNG TRÌNH BẬC LỚN HƠN 4

**Bài 3.1.** *Tìm giá trị của tham số $a$ để phương trình sau có đúng 3 nghiệm phân biệt*

$$(2x^2 - 4x + a + 5)(x^2 - 2x + a)(|x - 1| - a - 1) = 0 \quad (1).$$

**Lời giải.** PT(1) tương đương với

$$\left[2(x - 1)^2 + a + 3\right]\left[(x - 1)^2 + a - 1\right](|x - 1| - a - 1) = 0.$$

Đặt $t = |x - 1|,\; t \ge 0$, ta có PT: $(2t^2 + a + 3)(t^2 + a - 1)(t - a - 1) = 0\; (2)$.

Gọi $t_0$ là nghiệm của (2). Nếu $t_0 > 0$ thì PT: $|x - 1| = t_0$ có 2 nghiệm phân biệt $x = 1 \pm t_0$. Do đó PT(2) có $k$ nghiệm dương thì PT(1) có $2k$ nghiệm. Vậy để PT(1) có 3 nghiệm thì một trong các nghiệm của PT(2) phải bằng 0. Suy ra $t = 0 \Leftrightarrow x = 1$.

Thay $x = 1$ vào PT(1) có: $(a + 3)(a - 1)(-a - 1) = 0 \Leftrightarrow a \in \{-3; 1; -1\}$.

Với $a = -1$, thay vào PT(1) ta được ba nghiệm $x \in \{1; 1 \pm \sqrt{2}\}$. Với $a = 1$, thay vào PT(1) ta được ba nghiệm $x \in \{\pm 1; 3\}$. Với $a = -3$, thay vào PT(1) ta được ba nghiệm $x \in \{\pm 1; 3\}$.

Vậy $a \in \{\pm 1; -3\}$ là các giá trị cần tìm.

*Nhận xét.* PT đã cho có bậc lớn hơn 4 là tích của các PT bậc hai và bậc nhất. Ta đã dựa vào tính chất số chẵn, số lẻ nghiệm của PT để giải bài toán.

**Bài 3.2.** *Cho $a, b, c$ khác 0 thỏa mãn: $ac + bc + 3ab \le 0$. Chứng minh rằng phương trình ẩn $x$ sau luôn có nghiệm*

$$(ax^2 + bx + c)(bx^2 + cx + a)(cx^2 + ax + b) = 0 \quad (*).$$

**Lời giải.** Ta có: $(*) \Leftrightarrow \left[\begin{array}{l} ax^2 + bx + c = 0 \quad (1) \\ bx^2 + cx + a = 0 \quad (2) \\ cx^2 + ax + b = 0 \quad (3). \end{array}\right.$

Ta có:

$$\begin{aligned}
\Delta_1 + \Delta_2 + \Delta_3 &= b^2 - 4ac + c^2 - 4ab + a^2 - 4bc \\
&= (a^2 + b^2 + c^2 - 2ac - 2bc + 2ab) - 2ac - 2bc - 6ab \\
&= (a + b - c)^2 - 2(ac + bc + 3ab).
\end{aligned}$$

Do $ac + bc + 3ab \le 0$ nên $-2(ac + bc + 3ab) \ge 0$. Suy ra $\Delta_1 + \Delta_2 + \Delta_3 \ge 0$, vì thế ít nhất một trong ba số $\Delta_1, \Delta_2, \Delta_3$ phải có một số không âm. Nghĩa là ít nhất một trong ba PT (1), (2), (3) có nghiệm. Do đó PT đã cho có nghiệm.

*Nhận xét.* PT đã cho có bậc lớn hơn 4 là tích của các PT bậc hai. PT đã cho có nghiệm khi một trong các PT bậc hai có nghiệm. Để làm điều này, thông thường ta xét tổng hoặc tích các giá trị $\Delta_i$.

**Bài 3.3.** *Tìm $a, b \in \mathbb{Q}$, biết $x = 1 + \sqrt{2}$ là nghiệm của phương trình: $x^5 + ax^3 + bx^2 + 5x + 2 = 0$. Khi đó hãy tìm các nghiệm còn lại.*

**Lời giải.** Ta có: $(1 + \sqrt{2})^2 = 3 + 2\sqrt{2};\; (1 + \sqrt{2})^3 = 7 + 5\sqrt{2};\; (1 + \sqrt{2})^5 = 41 + 29\sqrt{2}$.

Do $x = 1 + \sqrt{2}$ là nghiệm của PT đã cho nên

$$41 + 29\sqrt{2} + a(7 + 5\sqrt{2}) + b(3 + 2\sqrt{2}) + 5(1 + \sqrt{2}) + 2 = 0 \Leftrightarrow (34 + 5a + 2b)\sqrt{2} = -(48 + 7a + 3b).$$

Nếu $34 + 5a + 2b \ne 0 \Rightarrow \sqrt{2} = \dfrac{-(48 + 7a + 3b)}{34 + 5a + 2b}$, vô lý vì $a, b \in \mathbb{Q}$.

Suy ra

$$\begin{cases} 34 + 5a + 2b = 0 \\ 48 + 7a + 3b = 0 \end{cases} \Leftrightarrow \begin{cases} a = -6 \\ b = -2. \end{cases}$$

Ta có PT: $x^5 - 6x^3 - 2x^2 + 5x + 2 = 0 \Leftrightarrow (x^2 - 1)(x + 2)(x^2 - 2x - 1) = 0$.

Vậy PT có các nghiệm $x \in \{\pm 1; -2; 1 \pm \sqrt{2}\}$.

*Nhận xét.* Dựa vào PT có nghiệm vô tỉ và $a, b$ là các số hữu tỉ để tìm được các giá trị $a, b$.

**Bài 3.4.** *Cho phương trình ẩn $x$: $x^5 - 209x + a = 0$, có hai nghiệm dương khác 1 mà hai nghiệm đó có tích bằng 1. Tìm hai nghiệm đó và $a$.*

**Lời giải.** Gọi hai nghiệm đó là $k$ và $\dfrac{1}{k}\; (k > 0)$, thay vào PT ta được:

$$\begin{cases} k^5 - 209k + a = 0 \\ \dfrac{1}{k^5} - \dfrac{209}{k} + a = 0 \end{cases} \Rightarrow \left(k - \frac{1}{k}\right)\left(k^4 + k^2 + \frac{1}{k^2} + \frac{1}{k^4} - 208\right) = 0.$$

Do $k \ne 1 \Rightarrow k - \dfrac{1}{k} \ne 0 \Rightarrow k^4 + k^2 + \dfrac{1}{k^2} + \dfrac{1}{k^4} - 208 = 0$.

Đặt $y = k^2 + \dfrac{1}{k^2} > 2$, ta có PT:

$$y^2 + y - 210 = 0 \Rightarrow \left[\begin{array}{l} y_1 = 14 \quad (\text{chọn}) \\ y_2 = -15 \quad (\text{loại}). \end{array}\right.$$

Với $y = 14 \Rightarrow k^2 + \dfrac{1}{k^2} = 14 \Leftrightarrow k^4 - 14k^2 + 1 = 0 \Rightarrow k^2 = 7 \pm \sqrt{48} = (2 \pm \sqrt{3})^2 \Leftrightarrow k = 2 \pm \sqrt{3}\; (k > 0)$.

Suy ra PT có nghiệm: $x = 2 \pm \sqrt{3}$. Thay $x = 2 + \sqrt{3}$ vào PT đã cho, ta có:

$$(2 + \sqrt{3})^5 - 209(2 + \sqrt{3}) + a = 0 \Rightarrow a = 56.$$

*Nhận xét.* Từ PT bậc 5 có tích hai nghiệm dương bằng 1 nên PT có hai nghiệm là $k$ và $\dfrac{1}{k}\; (k > 0)$. Từ đó ta tìm được giá trị $k$ và tìm được giá trị tham số $a$.

**Bài 3.5.** *Cho phương trình ẩn $x$: $x^2 - 3x + 1 = 0$ có nghiệm $x = a$. Hãy tìm một giá trị của $b \in \mathbb{Z}$ để phương trình: $x^{16} - bx^8 + 1 = 0$ có nghiệm $x = a$.*

**Lời giải.** Gọi $x_1, x_2$ là 2 nghiệm của PT $x^2 - 3x + 1 = 0$. Theo hệ thức Viète ta có: $x_1 + x_2 = 3;\; x_1 x_2 = 1 \Rightarrow x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 3^2 - 2 \cdot 1 = 7$.

Giả sử $x_1 = a \ne 0 \Rightarrow x_2 = \dfrac{1}{a}$. Ta cần tìm một giá trị $b \in \mathbb{Z}$ sao cho: $a^{16} - ba^8 + 1 = 0 \Leftrightarrow b = a^8 + \dfrac{1}{a^8}$.

Do đó:

$$b = x_1^8 + x_2^8 = (x_1^4 + x_2^4)^2 - 2(x_1 x_2)^4 = \left[(x_1^2 + x_2^2)^2 - 2x_1^2 x_2^2\right]^2 - 2 = (49 - 2)^2 - 2 = 2207.$$

Thử lại: $a^{16} - 2207a^8 + 1 = 0$ nên $x = a$ là nghiệm của PT: $x^{16} - 2207x^8 + 1 = 0$.

Vậy một giá trị $b \in \mathbb{Z}$ cần tìm là $b = 2207$.

*Nhận xét.* PT bậc 2 có tích hai nghiệm bằng 1, nên ta giả sử hai nghiệm đó là $a$ và $\dfrac{1}{a}\; (a \ne 0)$. Dựa vào hệ thức Viète ta tìm được giá trị của tham số $b$.

## BÀI TẬP ĐỀ NGHỊ

1. Tìm giá trị tham số $m$ để phương trình sau có nghiệm: $x^4 + mx^3 + x^2 + mx + 1 = 0$.
2. Giải phương trình ẩn $x$: $4x^4 - 11x^2 + 9x + m = 0$, biết rằng tồn tại 2 nghiệm $x_1, x_2$ của phương trình thỏa mãn $x_1 + x_2 = -1,\; x_1 > x_2$.
3. Cho biết $a^2 + b^2 = \dfrac{16}{9}$, hãy giải phương trình ẩn $x$: $x^4 + ax^3 + bx^2 + 2ax + 4 = 0$.
4. Cho phương trình ẩn $x$: $x^4 - 2(m + 1)x^2 + 2m + 1 = 0\; (1)$. Tìm các giá trị của $m$ để phương trình (1) có 4 nghiệm $x_1, x_2, x_3, x_4\; (x_1 < x_2 < x_3 < x_4)$ thỏa mãn điều kiện $x_4 - x_3 = x_3 - x_2 = x_2 - x_1$.
5. Cho phương trình ẩn $x$: $ax^3 - x^2 + bx - 1 = 0\; (a \ne 0)$ có ba nghiệm thực dương. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{b}{a^2}(1 - 2ab)$.
6. Tìm $m \in \mathbb{Z}$ để phương trình ẩn $x$: $x^3 + (m + 1)x^2 - (2m - 1)x - (2m^2 + m + 4) = 0$ có nghiệm nguyên.
7. Cho $\sqrt{n}$ là nghiệm của phương trình ẩn $x$: $x^3 + ax^2 + bx + c = 0$ với $a, b, c \in \mathbb{Q}$, $n$ là số tự nhiên không chính phương. Tìm các nghiệm còn lại của phương trình.
8. Tìm $m$ để mọi nghiệm của phương trình ẩn $x$: $x^3 - 2mx^2 + (m^2 + 1)x - m = 0$ đều thuộc khoảng $(-1; 1)$.
9. Chứng minh nếu phương trình ẩn $x$: $ax^3 + bx^2 + cx + d = 0\; (a \ne 0)$ có hai nghiệm $x_1, x_2$ thì $x_1 x_2 \ge \dfrac{4ac - b^2}{4a^2}$.
10. Giải phương trình sau với $n$ là số nguyên dương đã cho: $(16x^{4n} + 1)(y^{4n} + 1)(z^{4n} + 1) = 32 x^{2n} y^{2n} z^{2n}$.
11. Cho phương trình ẩn $x$: $x^4 + 2x^2 + 2ax + (a + 1)^2 = 0\; (1)$. Tìm giá trị của $a$ để nghiệm của phương trình đó: a) Đạt giá trị nhỏ nhất; b) Đạt giá trị lớn nhất.
12. Cho phương trình ẩn $x$: $x^3 + ax^2 + bx + 1 = 0,\; a, b \in \mathbb{Q}$.
    - a) Tìm $a, b$ biết phương trình đã cho có nghiệm $x = 2 + \sqrt{5}$.
    - b) Với $a, b$ tìm được ở câu a), gọi $x_1, x_2, x_3$ là ba nghiệm của phương trình, với mọi $n \in \mathbb{N}$, đặt $S_n = x_1^n + x_2^n + x_3^n$. Tính $S_1, S_2, S_3$ và chứng minh $S_n \in \mathbb{Z}$.
    - c) Tìm số dư trong phép chia $S_{2022}$ cho 4.
13. Cho phương trình ẩn $x$: $a_0 x^n + a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_{n-1}x + a_n = 0\; (1)$, trong đó hệ số $a_0, a_1, a_2, \dots, a_n$ chỉ nhận một trong ba giá trị: $0$, hoặc $1$, hoặc $-1$ và $a_0 \ne 0$. Chứng minh rằng nếu $x_0$ là nghiệm của phương trình (1) thì $|x_0| < 2$.
