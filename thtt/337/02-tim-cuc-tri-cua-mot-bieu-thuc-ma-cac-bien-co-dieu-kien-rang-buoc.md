---
layout: thtt_article
title: "Tìm cực trị của một biểu thức mà các biến có điều kiện ràng buộc"
slug: "02-tim-cuc-tri-cua-mot-bieu-thuc-ma-cac-bien-co-dieu-kien-rang-buoc"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 337
month: "07"
year: 2005
magazine_pages: "1 & 4"
pages: "1 & 4"
lang: vi
permalink: /thtt/337/02-tim-cuc-tri-cua-mot-bieu-thuc-ma-cac-bien-co-dieu-kien-rang-buoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong bài viết này ta tìm giá trị nhỏ nhất (GTNN), giá trị lớn nhất (GTLN) của một biểu thức mà các biến phải thỏa mãn một điều kiện nào đó, hoặc các biến là nghiệm của phương trình (PT) hoặc bất phương trình (BPT) bằng cách đưa phương trình hoặc bất phương trình nhiều ẩn đã cho về bất phương trình một ẩn với ẩn số là biểu thức đang xét (hoặc sai khác một hằng số).

### Ví dụ 1

*Tìm GTNN và GTLN của $xy$ biết $x$ và $y$ là nghiệm của phương trình:*

$$x^4 + y^4 - 3 = xy(1 - 2xy) \qquad (1)$$

**Lời giải.**

PT $(1) \Leftrightarrow xy + 3 = (x^2 + y^2)^2 \ge 4x^2y^2$.

Đặt $t = xy$ thì BPT trên trở thành $4t^2 - t - 3 \le 0 \Leftrightarrow (t - 1)(4t + 3) \le 0 \Leftrightarrow -\dfrac{3}{4} \le t \le 1$.

Vậy GTNN của $xy$ là $-\dfrac{3}{4} \Leftrightarrow \begin{cases} x^2 = y^2 \\ xy = -\dfrac{3}{4} \end{cases} \Leftrightarrow x = -y = \pm \dfrac{\sqrt{3}}{2}$.

GTLN của $xy$ là $1 \Leftrightarrow \begin{cases} x^2 = y^2 \\ xy = 1 \end{cases} \Leftrightarrow x = y = \pm 1$.

### Ví dụ 2

*Các số dương $x, y, z$ thỏa mãn:*

$$xyz \ge x + y + z + 2.$$

*Tìm GTNN của $x + y + z$.*

**Lời giải.**

$$(x + y + z)^3 \ge \left(3\sqrt[3]{xyz}\right)^3 = 27xyz \Rightarrow (x + y + z)^3 \ge 27(x + y + z + 2).$$

Đặt $t = x + y + z > 0$ thì

$$t^3 - 27t - 54 \ge 0 \Leftrightarrow (t - 6)(t + 3)^2 \ge 0 \Leftrightarrow t \ge 6.$$

Vậy GTNN của $x + y + z$ là $6$ khi $x = y = z = 2$.

### Ví dụ 3

*Cho các số thực $x, y, z$ thỏa mãn:*

$$x^2 + 2y^2 + 2x^2z^2 + y^2z^2 + 3x^2y^2z^2 = 9 \qquad (2)$$

*Tìm GTNN và GTLN của $A = xyz$.*

**Lời giải.**

$$(2) \Leftrightarrow (x^2 + y^2z^2) + 2(y^2 + x^2z^2) + 3x^2y^2z^2 = 9.$$

Sử dụng BĐT Cô-si ta có:

$$2|A| + 4|A| + 3A^2 \le 9 \Leftrightarrow A^2 + 2|A| - 3 \le 0 \Leftrightarrow (|A| - 1)(|A| + 3) \le 0 \Leftrightarrow |A| \le 1 \Leftrightarrow -1 \le A \le 1.$$

Vậy GTNN của $A$ là $-1$ khi hai trong ba số $x, y, z$ đều bằng $1$ (hoặc đều bằng $-1$), số còn lại bằng $-1$ và GTLN của $A$ là $1$ khi hai trong ba số $x, y, z$ đều bằng $1$ (hoặc đều bằng $-1$), số còn lại bằng $1$.

### Ví dụ 4

*Cho $x, y, z$ là các số thực thỏa mãn:*

$$x^4 + y^4 + x^2 - 3 = 2y^2(1 - x^2) \qquad (3)$$

*Tìm GTNN và GTLN của $x^2 + y^2 + \dfrac{1}{2}$.*

**Lời giải.**

$$(3) \Leftrightarrow (x^2 + y^2)^2 + x^2 + y^2 - 3 = 3y^2.$$

Đặt $t = x^2 + y^2 > 0$ dẫn đến $t^2 + t - 3 \ge 0 \Leftrightarrow \left(t + \dfrac{\sqrt{13} + 1}{2}\right)\left(t - \dfrac{\sqrt{13} - 1}{2}\right) \ge 0 \Leftrightarrow t \ge \dfrac{\sqrt{13} - 1}{2}$.

Vậy GTNN của $x^2 + y^2 + \dfrac{1}{2}$ là $\dfrac{\sqrt{13}}{2}$ khi $x = \pm \sqrt{\dfrac{\sqrt{13} - 1}{2}};\ y = 0$.

$$(3) \Leftrightarrow (x^2 + y^2)^2 - 2(x^2 + y^2) - 3 = -3x^2.$$

Đặt $t = x^2 + y^2 > 0$ dẫn đến $t^2 - 2t - 3 \le 0 \Leftrightarrow (t + 1)(t - 3) \le 0 \Leftrightarrow t \le 3$.

Vậy GTLN của $x^2 + y^2 + \dfrac{1}{2}$ là $3\dfrac{1}{2}$ khi $x = 0;\ y = \pm \sqrt{3}$.

### Bài tập tự luyện *(tiếp trang 4)*

Các bạn hãy biến đổi các điều kiện trong các bài tập tương tự dưới đây để tìm GTNN, GTLN của các biểu thức.

**Bài 1.** Cho các số dương $x, y, z$ thỏa mãn:

$$2xyz + xy + yz + zx \le 1.$$

Tìm GTLN của $xyz$. *(ĐS: GTLN của $xyz$ là $\dfrac{1}{8}$.)*

**Bài 2.** Cho các số dương $x, y, z$ thỏa mãn:

$$(x + y + z)^3 + x^2 + y^2 + z^2 + 4 = 29xyz.$$

Tìm GTNN của $xyz$. *(ĐS: GTNN của $xyz$ là $8$.)*

**Bài 3.** Tìm GTNN và GTLN của biểu thức $S = x^2 + y^2$ biết $x$ và $y$ là nghiệm của phương trình:

$$5x^2 + 8xy + 5y^2 = 36.$$

*(ĐS: GTNN của $S$ là $4$, GTLN của $S$ là $36$.)*

**Bài 4.** Cho $x$ và $y$ là các số thực thỏa mãn:

$$(x^2 + y^2)^3 + 4x^2 + y^2 + 6x + 1 = 0.$$

Tìm GTLN của $x^2 + y^2$. *(ĐS: GTLN của $x^2 + y^2$ là $1$.)*

**Bài 5.** Tìm các số nguyên không âm $x, y, z, t$ để biểu thức $x^2 + y^2 + 2z^2 + t^2$ đạt giá trị nhỏ nhất, biết rằng

$$x^2 - y^2 + t^2 = 21 \quad \text{và} \quad x^2 + 3y^2 + 4z^2 = 101.$$

*(ĐS: GTNN của biểu thức là $61$.)*
