---
layout: thtt_article
title: "Giải những bài toán có biểu thức bậc hai của hai biến số"
slug: "02-giai-nhung-bai-toan-co-bieu-thuc-bac-hai-cua-hai-bien-so"
section: "Dành cho Trung học cơ sở"
author: "Trần Xuân Uy (GV THCS Trần Đăng Ninh, Nam Định)"
issue: 336
month: "06"
year: 2005
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/336/02-giai-nhung-bai-toan-co-bieu-thuc-bac-hai-cua-hai-bien-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ta thường gặp các bài toán có chứa biểu thức bậc hai của hai biến số, dạng tổng quát là:
$$P(x, y) = ax^2 + bxy + cy^2 + dx + ey + h \quad \text{với } abc \ne 0. \tag{1}$$
Chẳng hạn: Giải phương trình $P(x, y) = 0$, tìm giá trị nhỏ nhất hay lớn nhất của $P(x, y)$, tìm giá trị nhỏ nhất hay lớn nhất của một biểu thức của $x, y$ mà $x, y$ liên hệ với nhau bởi hệ thức $P(x, y) = 0$, v.v...

Để giải các bài toán này ta thường phải biến đổi $P(x, y)$ về dạng (2) hoặc dạng (3) sau đây:
$$P(x, y) = m \cdot F^2(x, y) + n \cdot G^2(y) + k \tag{2}$$
$$P(x, y) = m \cdot F^2(x, y) + n \cdot H^2(x) + k \tag{3}$$
trong đó $G(y), H(x)$ là biểu thức bậc nhất đối với biến, còn $F(x, y) = px + qy + r$ cũng là biểu thức bậc nhất đối với cả hai biến $x$ và $y$.

Chẳng hạn ta biến đổi (1) để chuyển về (2) như sau với $a \ne 0$ và $4ac - b^2 \ne 0$:
$$4a \cdot P(x, y) = 4a^2x^2 + 4abxy + 4acy^2 + 4adx + 4aey + 4ah$$
$$= 4a^2x^2 + b^2y^2 + d^2 + 4abxy + 4adx + 2bdy + (4ac - b^2)y^2 + 2y(2ae - bd) + 4ah - d^2$$
$$= (2ax + by + d)^2 + (4ac - b^2)\left(y + \frac{2ae - bd}{4ac - b^2}\right)^2 + 4ah - d^2 - \frac{(2ae - bd)^2}{4ac - b^2}.$$
Vậy có (2) với $m = \dfrac{1}{4a}$, $F(x, y) = 2ax + by + d$, $n = \dfrac{4ac - b^2}{4a}$, $G(y) = y + \dfrac{2ae - bd}{4ac - b^2}$, $k = h - \dfrac{d^2}{4a} - \dfrac{(2ae - bd)^2}{4a(4ac - b^2)}$.

- Nếu $a > 0$ và $4ac - b^2 > 0$ thì $m > 0$ và $n > 0$, từ (2) có $P(x, y) \ge k \quad (*)$.
- Nếu $a < 0$ và $4ac - b^2 > 0$ thì $m < 0$ và $n < 0$, từ (2) có $P(x, y) \le k \quad (**)$.

Dễ thấy rằng luôn tồn tại $(x, y)$ để có dấu đẳng thức. Như thế ta giải được bài toán tìm giá trị nhỏ nhất (trường hợp $(*)$), giá trị lớn nhất (trường hợp $(**)$) của $P(x, y)$. Trong cả hai trường hợp trên:
- Nếu $k = 0$ thì phương trình $P(x, y) = 0$ có nghiệm.
- Nếu $P(x, y) \ge k > 0$ (hoặc $P(x, y) \le k < 0$) thì không có $(x, y)$ nào thỏa mãn $P(x, y) = 0$.
- Nếu $a > 0, 4ac - b^2 < 0$ và $k = 0$ thì theo (2) $P(x, y)$ phân tích được thành tích 2 nhân tử, giúp ta giải được các bài toán khác.

### Các ví dụ minh họa

**Bài 1.** *Tìm giá trị lớn nhất của $D = -5x^2 - 2xy - 2y^2 + 14x + 10y - 1$.*

**Lời giải.**
$$-5D = 25x^2 + 10xy + 10y^2 - 70x - 50y + 5 = (25x^2 + y^2 + 49 + 10xy - 70x - 14y) + (9y^2 - 36y + 36) - 80$$
$$\Rightarrow D = -\frac{1}{5}(5x + y - 7)^2 - \frac{9}{5}(y - 2)^2 + 16 \le 16.$$
Dấu đẳng thức xảy ra $\Leftrightarrow \begin{cases} 5x + y - 7 = 0 \\ y - 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 2. \end{cases}$
Vậy $D$ lớn nhất bằng $16 \Leftrightarrow (x = 1; y = 2)$. *(Ta cũng có thể đưa $D$ về dạng $D = -\frac{1}{2}(x + 2y - 5)^2 - \frac{9}{2}(x - 1)^2 + 16$.)*

**Bài 2.** *Tìm giá trị nhỏ nhất của $P = x^2 + xy + y^2 - 3x - 3y + 2008$.*

**Lời giải.**
$$4P = 4x^2 + 4xy + 4y^2 - 12x - 12y + 8032 = (4x^2 + y^2 + 9 + 4xy - 12x - 6y) + (3y^2 - 6y + 3) + 8020$$
$$\Rightarrow P = \frac{1}{4}(2x + y - 3)^2 + \frac{3}{4}(y - 1)^2 + 2005 \ge 2005.$$
Vậy $P$ nhỏ nhất bằng $2005 \Leftrightarrow x = y = 1$. *(Hoặc $P = \frac{1}{4}(x + 2y - 3)^2 + \frac{3}{4}(x - 1)^2 + 2005$.)*

**Bài 3.** *Hãy xác định giá trị của $x, y$ để có đẳng thức $5x^2 + 5y^2 + 8xy + 2y - 2x + 2 = 0 \quad (1)$.*

**Lời giải.**
$$(1) \Leftrightarrow 25x^2 + 25y^2 + 40xy + 10y - 10x + 10 = 0 \Leftrightarrow (5x + 4y - 1)^2 + 9(y + 1)^2 = 0 \Leftrightarrow \begin{cases} 5x + 4y - 1 = 0 \\ y + 1 = 0 \end{cases}$$
Kết quả: $x = 1; y = -1$. *(Hoặc $(1) \Leftrightarrow (4x + 5y + 1)^2 + 9(x - 1)^2 = 0$.)*

**Bài 4.** *Giải hệ phương trình:*
$$\begin{cases} x^2 - 6y^2 - xy - 2x + 11y = 3 \\ x^2 + y^2 = 5 \end{cases}$$

**Lời giải.** Phương trình thứ nhất của hệ:
$$\Leftrightarrow 4x^2 - 24y^2 - 4xy - 8x + 44y = 12 \Leftrightarrow (2x - y - 2)^2 - (5y - 4)^2 = 0$$
$$\Leftrightarrow (2x - y - 2 - 5y + 4)(2x - y - 2 + 5y - 4) = 0 \Leftrightarrow \begin{bmatrix} x = 3y - 1 \\ x = -2y + 3. \end{bmatrix}$$
Giải hai hệ $\begin{cases} x = 3y - 1 \\ x^2 + y^2 = 5 \end{cases}$ và $\begin{cases} x = 3 - 2y \\ x^2 + y^2 = 5 \end{cases}$ được 4 nghiệm $(x, y)$ là $(-2,2; -0,4)$; $(2; 1)$; $(-1; 2)$; $(2,2; 0,4)$.

**Bài 5.** *Tìm cặp số $(x, y)$, $y$ nhỏ nhất thỏa mãn $x^2 + 5y^2 + 2y - 4xy - 3 = 0 \quad (2)$ (Đề thi tuyển sinh lớp 10 THPT chuyên Ngoại ngữ ĐHQG Hà Nội 2004).*

**Lời giải.** $(2) \Leftrightarrow (x - 2y)^2 + (y + 1)^2 = 4$. Vì $(x - 2y)^2 \ge 0$ nên $(y + 1)^2 \le 4 \Leftrightarrow (y + 3)(y - 1) \le 0 \Leftrightarrow -3 \le y \le 1$.
Theo điều kiện $y$ nhỏ nhất ta được $y = -3$, suy ra $x = -6$. Vậy cặp số $(-6; -3)$ là cặp số phải tìm.

**Bài 6.** *Cho $x, y$ liên hệ với nhau bởi hệ thức $x^2 + 2xy + 7(x + y) + 2y^2 + 10 = 0 \quad (3)$. Hãy tìm giá trị lớn nhất, giá trị nhỏ nhất của $S = x + y + 1$.*

**Lời giải.**
$$(3) \Leftrightarrow 4x^2 + 8xy + 28x + 28y + 8y^2 + 40 = 0 \Leftrightarrow (2x + 2y + 7)^2 + 4y^2 = 9. \tag{4}$$
Vì $4y^2 \ge 0, \forall y$, suy ra $(2x + 2y + 7)^2 \le 9 \Leftrightarrow (x + y + 5)(x + y + 2) \le 0 \Leftrightarrow -4 \le S \le -1$.
Vậy $S$ có giá trị nhỏ nhất bằng $-4$ khi $y = 0, x = -5$ và giá trị lớn nhất bằng $-1$ khi $y = 0, x = -2$.

*Nhận xét thêm.* Xét đẳng thức (4) với $x, y$ nguyên: $2x + 2y + 7$ lẻ $\Rightarrow (2x + 2y + 7)^2 > 0 \Rightarrow 4y^2 < 9 \Rightarrow y^2 \le 1 \Rightarrow y = \pm 1; y = 0$.
- Nếu $y = \pm 1$ thì (4) trở thành $(2x + 9)^2 = 5$ hoặc $(2x + 5)^2 = 5$, vô nghiệm nguyên.
- Nếu $y = 0$ thì $(2x + 7)^2 = 9 \Leftrightarrow x = -2$ hoặc $x = -5$.
Vậy trong $\mathbb{Z}$, phương trình (3) có hai nghiệm $(-2; 0)$ và $(-5; 0)$.

**Bài 7.** *Tìm các số nguyên $x, y$ thỏa mãn bất đẳng thức $10x^2 + 20y^2 + 24xy + 8x - 24y + 51 \le 0 \quad (5)$.*

**Lời giải.**
$$(5) \Leftrightarrow 25x^2 + 50y^2 + 60xy + 20x - 60y + 127,5 \le 0 \Leftrightarrow (5x + 6y + 2)^2 + 14(y - 3)^2 \le 2,5. \tag{6}$$
Do $x, y$ nguyên nên $y = 3$, khi đó (6) trở thành $25(x + 4)^2 \le 2,5 \Rightarrow x = -4$. Vậy $x = -4; y = 3$ thỏa mãn (5). *(Hoặc $(5) \Leftrightarrow (3x + 5y - 3)^2 + \frac{7}{2}(x + 4)^2 \le 1,25$.)*

### Bài tập tự luyện

**Bài 1.** Tìm các cặp số $(x, y)$ để biểu thức $-x^2 - y^2 + xy + 2x + 2y$ đạt giá trị lớn nhất.

**Bài 2.** Cho $x, y, z$ là các số thực thỏa mãn $x + y + z = 6$. Tìm giá trị lớn nhất của biểu thức $M = xy + 2yz + 3zx$.

**Bài 3.** Chứng tỏ rằng không có các số thực $x, y$ nào thỏa mãn đẳng thức $x^2 + 3y^2 + 20 = 2x(y + 1) + 10y$.

**Bài 4.** Tìm giá trị nhỏ nhất, giá trị lớn nhất của $B = x + y$ với $x, y$ là các số thực thỏa mãn điều kiện $3x^2 + y^2 + 2xy + 4 = 7x + 3y$.

**Bài 5.** Chứng tỏ rằng hệ phương trình sau chỉ có một nghiệm duy nhất:
$$\begin{cases} 10x^2 + 5y^2 - 2xy - 38x - 6y + 41 = 0 \\ 3x^2 - 2y^2 + 5xy - 17x - 6y + 20 = 0. \end{cases}$$

**Bài 6.** Giải hệ phương trình:
$$\begin{cases} 2x^2 - 15xy + 4y^2 - 12x + 45y - 24 = 0 \\ x^2 - 2y^2 + 3y - 3x + xy = 0. \end{cases}$$

**Bài 7.** Tìm nghiệm nguyên của phương trình $x^2 + xy + y^2 = 2x + y$.
