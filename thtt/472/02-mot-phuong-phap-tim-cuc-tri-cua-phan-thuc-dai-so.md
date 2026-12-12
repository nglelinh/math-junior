---
layout: thtt_article
title: "Một phương pháp tìm cực trị của phân thức đại số"
slug: 02-mot-phuong-phap-tim-cuc-tri-cua-phan-thuc-dai-so
section: "Dành cho Trung học cơ sở"
author: "Vương Đức Thuận (GV THCS Vũ Hữu, Bình Giang, Hải Dương)"
issue: 472
month: "10"
year: 2016
magazine_pages: "2–3"
pages: [4, 5]
lang: vi
permalink: /thtt/472/02-mot-phuong-phap-tim-cuc-tri-cua-phan-thuc-dai-so/
---

*Đối với học sinh lớp 8 khi chưa được học về công thức nghiệm giải phương trình bậc hai thì việc làm bài toán tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của biểu thức có dạng phân thức gặp rất nhiều khó khăn. Trong quá trình giảng dạy tôi thường hướng dẫn các em làm theo phương pháp được trình bày như phần dưới đây:*

### 1. Nhận xét
Tam thức $ax^2 + bx + c$ ($a \ne 0$) viết được dưới dạng $a(x + m)^2$ khi và chỉ khi $b^2 - 4ac = 0$ (các em tự chứng minh nhận xét trên như một bài tập).

### 2. Áp dụng

#### Bài 1 *(Thi vào THPT chuyên Lê Quý Đôn, Ninh Thuận năm học 2014 – 2015)*
Tìm GTLN, GTNN của $A = \dfrac{4x + 3}{x^2 + 1}$.

**Phân tích.** $A = \dfrac{4x + 3}{x^2 + 1} = a + \dfrac{-ax^2 + 4x + 3 - a}{x^2 + 1}$.

Để $-ax^2 + 4x + 3 - a$ viết được dưới dạng bình phương của một nhị thức thì

$$4^2 + 4a(3 - a) = 0 \Leftrightarrow \left[ \begin{aligned} a &= -1 \\ a &= 4 \end{aligned} \right.$$

- Với $a = -1$ ta có:

  $$A = -1 + \frac{x^2 + 4x + 4}{x^2 + 1} = -1 + \frac{(x+2)^2}{x^2 + 1}.$$

  Từ đó tìm được $\min A = -1 \Leftrightarrow x = -2$.
- Với $a = 4$ ta có:

  $$A = 4 + \frac{-4x^2 + 4x - 1}{x^2 + 1} = 4 - \frac{(2x - 1)^2}{x^2 + 1}.$$

  Từ đó tìm được $\max A = 4 \Leftrightarrow x = \dfrac{1}{2}$.

**Lời giải.** Ta có:

$$A = \frac{4x + 3}{x^2 + 1} = \frac{-x^2 - 1 + x^2 + 4x + 4}{x^2 + 1} = -1 + \frac{(x+2)^2}{x^2 + 1}.$$

Do $\dfrac{(x+2)^2}{x^2 + 1} \ge 0$ với mọi $x$ nên $A \ge -1$ với mọi $x$.

$$A = -1 \Leftrightarrow x = -2.$$

Vậy $\min A = -1 \Leftrightarrow x = -2$.

Mặt khác:

$$A = \frac{4x + 3}{x^2 + 1} = \frac{4x^2 + 4 - 4x^2 + 4x - 1}{x^2 + 1} = 4 - \frac{(2x - 1)^2}{x^2 + 1}.$$

Do $\dfrac{(2x-1)^2}{x^2 + 1} \ge 0$ với mọi $x$ nên $A \le 4$ với mọi $x$.

$$A = 4 \Leftrightarrow x = \frac{1}{2}.$$

Vậy $\max A = 4 \Leftrightarrow x = \dfrac{1}{2}$.

Việc tìm ra được cách tách như trên không hề dễ dàng với mỗi bài toán. Tuy nhiên khi sử dụng nhận xét trên thì việc tìm được $a$ trong thí dụ trên lại khá đơn giản, từ đó ta dễ dàng tìm được GTLN, GTNN. Ta tiếp tục xét các thí dụ tương tự.

---

#### Bài 2
Tìm GTLN của $B = \dfrac{5x^2 + 10x + 42}{x^2 + 2x + 7}$.

**Phân tích.** Ta có:

$$B = \frac{5x^2 + 10x + 42}{x^2 + 2x + 7} = a + \frac{(5 - a)x^2 + (10 - 2a)x + 42 - 7a}{x^2 + 2x + 7}.$$

- Với $a = 5$ thì $B = 5 + \dfrac{7}{x^2 + 2x + 7}$, do đó $B$ không có giá trị nhỏ nhất.
- Với $a \ne 5$: Để $(5 - a)x^2 + (10 - 2a)x + 42 - 7a$ viết được dưới dạng bình phương của một nhị thức thì:

$$(10 - 2a)^2 - 4(5 - a)(42 - 7a) = 0 \Leftrightarrow a = \frac{37}{6}.$$

- Với $a = \dfrac{37}{6}$ thì

$$B = \frac{37}{6} - \frac{7}{6} \cdot \frac{x^2 + 2x + 1}{x^2 + 2x + 7} = \frac{37}{6} - \frac{7}{6} \cdot \frac{(x+1)^2}{x^2 + 2x + 7} \le \frac{37}{6}.$$

$$B = \frac{37}{6} \Leftrightarrow x = -1.$$

Vậy $\max B = \dfrac{37}{6} \Leftrightarrow x = -1$.

---

#### Bài 3
Tìm GTNN của $C = \dfrac{(5x + 8)(2x + 5)}{x}$ với $x > 0$.

**Phân tích.** Ta có:

$$C = \frac{(5x + 8)(2x + 5)}{x} = \frac{10x^2 + 41x + 40}{x} = a + \frac{10x^2 + (41 - a)x + 40}{x}.$$

Để $10x^2 + (41 - a)x + 40$ viết được dưới dạng bình phương của một nhị thức thì

$$(41 - a)^2 - 4 \cdot 10 \cdot 40 = 0 \Leftrightarrow a^2 - 82a + 81 = 0 \Leftrightarrow \left[ \begin{aligned} a &= 1 \\ a &= 81 \end{aligned} \right.$$

- Với $a = 1$ ta có

  $$C = 1 + \frac{10(x^2 + 4x + 4)}{x} = 1 + \frac{10(x+2)^2}{x}.$$

  Do $x > 0$ nên dấu bằng không xảy ra ($x = -2$ loại).
- Với $a = 81$ ta có

  $$C = 81 + \frac{10(x^2 - 4x + 4)}{x} = 81 + \frac{10(x-2)^2}{x} \ge 81.$$

Vậy $\min C = 81 \Leftrightarrow x = 2$ (thỏa mãn).

---

#### Bài 4 *(Thi vào THPT chuyên Bến Tre năm học 2014 – 2015)*
Tìm GTNN của biểu thức $D = \dfrac{x^2 - 2x + 2014}{x^2}$, với $x \ne 0$.

**Phân tích.** Ta có:

$$D = \frac{x^2 - 2x + 2014}{x^2} = a + \frac{(1 - a)x^2 - 2x + 2014}{x^2}.$$

- Với $a = 1$ khi đó $D = 1 + \dfrac{-2x + 2014}{x^2}$ không có GTLN và GTNN.
- Với $a \ne 1$: Để $(1 - a)x^2 - 2x + 2014$ viết được dưới dạng bình phương của một nhị thức thì:

$$(-2)^2 - 4(1 - a) \cdot 2014 = 0 \Leftrightarrow 4 - 8056 + 8056a = 0 \Leftrightarrow a = \frac{2013}{2014}.$$

Với $a = \dfrac{2013}{2014}$ thì

$$D = \frac{x^2 - 2x + 2014}{x^2} = \frac{2013}{2014} + \frac{\dfrac{1}{2014}\left(x^2 - 2x \cdot 2014 + 2014^2\right)}{x^2} = \frac{2013}{2014} + \frac{1}{2014}\frac{(x - 2014)^2}{x^2} \ge \frac{2013}{2014}.$$

Do đó $\min D = \dfrac{2013}{2014} \Leftrightarrow x = 2014$ (thỏa mãn).

---

### BÀI TẬP TƯƠNG TỰ

*Qua các ví dụ trên các em có thể áp dụng để làm các bài tập tương tự:*

1. *(Thi vào THPT chuyên Trà Vinh năm học 2014 – 2015).* Tìm GTLN, GTNN của $y = \dfrac{6 - 4x}{x^2 + 1}$.
2. *(Thi vào THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh năm học 2002 – 2003).* Tìm GTLN, GTNN của $y = \dfrac{x^2}{x^2 - 5x + 7}$.
3. Tìm GTNN của $P = \dfrac{x + 8}{\sqrt{x} + 1}$ với $x \ge 0$.
4. Tìm GTLN, GTNN của $Q = \dfrac{4x^2 + 4x + 4}{x^2 + 2x + 1}$ với $x \ge 0$.
5. Tìm $m$ để phân thức $M = \dfrac{x + m}{x^2 + x + 1}$ đạt GTNN bằng $-1$ và GTLN bằng $1$.
