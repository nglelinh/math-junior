---
layout: thtt_article
title: "Sử dụng định lí Viète để giải một số bài toán về hàm số y = ax² (a ≠ 0)"
slug: "01-su-dung-dinh-li-viete-giai-bai-toan-ham-so-y-ax2"
section: "Dành cho Trung học cơ sở"
author: "Cao Quốc Cường (GV THCS Vĩnh Tường, Vĩnh Phúc)"
issue: 405
month: "03"
year: 2011
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/405/01-su-dung-dinh-li-viete-giai-bai-toan-ham-so-y-ax2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong chương trình Toán lớp 9 khi học phần đồ thị hàm số có một số bài tập liên quan đến giao điểm của đường thẳng $(d): y = ax + b$ và parabol $(P): y = ax^2 \; (a \ne 0)$. Nếu khéo léo sử dụng hệ thức Viète thì lời giải bài toán sẽ ngắn gọn, dễ hiểu hơn. Trong bài viết này chúng tôi xin giới thiệu với các bạn thuật toán trên.

**★ Thí dụ 1.** *Cho parabol $(P): y = x^2$ và đường thẳng $(d): y = 2mx - m + 1 \; (m \ne 0)$. Tìm $m$ sao cho đường thẳng $(d)$ cắt parabol $(P)$ tại hai điểm phân biệt $A, B$ có hoành độ $x_1, x_2$ thoả mãn $|x_1 - x_2| = 2$.*

**Lời giải.** PT hoành độ giao điểm giữa $(P)$ và $(d)$ là

$$x^2 = 2mx - m + 1 \Leftrightarrow x^2 - 2mx + m - 1 = 0 \qquad (*)$$

Có $\Delta' = \left(m - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0, \; \forall m$.

Vậy PT $(*)$ luôn có hai nghiệm phân biệt $x_1, x_2$ hay $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A, B$. Theo hệ thức Viète, ta có $x_1 + x_2 = 2m$; $x_1x_2 = m - 1$.

$$|x_1 - x_2| = 2 \Leftrightarrow (x_1 + x_2)^2 - 4x_1x_2 = 4 \Leftrightarrow 4m^2 - 4(m - 1) = 4 \Leftrightarrow m = 1 \quad (\text{do } m \ne 0). \quad \square$$

**★ Thí dụ 2.** *Cho parabol $(P): y = ax^2 \; (a > 0)$ và đường thẳng $(d): 2x - y - a^2 = 0$.*

*a) Tìm $a$ để đường thẳng $(d)$ cắt parabol $(P)$ tại hai điểm phân biệt $A, B$.*

*b) Gọi $x_A, x_B$ là hoành độ của hai điểm $A, B$. Tìm giá trị nhỏ nhất của biểu thức*

$$T = \frac{4}{x_A + x_B} + \frac{1}{x_A \cdot x_B}.$$

**Lời giải.** a) PT hoành độ giao điểm giữa $(P)$ và $(d)$ là

$$ax^2 = 2x - a^2 \Leftrightarrow ax^2 - 2x + a^2 = 0 \qquad (1)$$

Điều kiện cần và đủ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $A, B$ là PT $(1)$ có hai nghiệm phân biệt $x_A, x_B \Leftrightarrow \Delta' = 1 - a^3 > 0 \Leftrightarrow 0 < a < 1$ (do $a > 0$).

b) Áp dụng hệ thức Viète cho PT $(1)$ ta có

$$x_A + x_B = \frac{2}{a}; \qquad x_A \cdot x_B = a.$$

Thay vào $T$ thu được

$$T = \frac{4}{x_A + x_B} + \frac{1}{x_A \cdot x_B} = 2a + \frac{1}{a}.$$

Áp dụng BĐT Cauchy cho hai số dương $2a$ và $\dfrac{1}{a}$, ta có $T \ge 2\sqrt{2a \cdot \dfrac{1}{a}} = 2\sqrt{2}$. Đẳng thức xảy ra khi $2a = \dfrac{1}{a} \Leftrightarrow a = \dfrac{1}{\sqrt{2}}$. Vậy giá trị nhỏ nhất của $T$ là $2\sqrt{2}$ đạt được khi $a = \dfrac{1}{\sqrt{2}}$. $\square$

**★ Thí dụ 3.** *Viết phương trình các đường thẳng đi qua điểm $I(0; 1)$ và cắt parabol $(P): y = x^2$ tại hai điểm phân biệt $M, N$ sao cho độ dài đoạn thẳng $MN = 2\sqrt{10}$.*

**Lời giải.** Vì đường thẳng $x = 0$ đi qua điểm $I(0; 1)$ tiếp xúc với parabol $(P)$ tại điểm $O(0; 0)$ nên PT các đường thẳng thoả mãn đề bài là $(d): y = ax + 1$. PT hoành độ giao điểm giữa $(d)$ và $(P)$ là

$$x^2 = ax + 1 \Leftrightarrow x^2 - ax - 1 = 0 \qquad (*)$$

Đường thẳng $(d)$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi PT $(*)$ có hai nghiệm phân biệt $x_1, x_2 \Leftrightarrow \Delta = a^2 + 4 > 0$ (luôn đúng). Khi đó toạ độ các giao điểm là $M(x_1; x_1^2)$, $N(x_2; x_2^2)$.

Ta có $MN = 2\sqrt{10}$

$$\Leftrightarrow \sqrt{(x_2 - x_1)^2 + (x_2^2 - x_1^2)^2} = 2\sqrt{10}$$

$$\Leftrightarrow \left((x_1 + x_2)^2 - 4x_1x_2\right)\left(1 + (x_1 + x_2)^2\right) = 40 \qquad (1)$$

Áp dụng hệ thức Viète cho PT $(*)$, ta được $x_1 + x_2 = a$; $x_1x_2 = -1$.

Thay vào $(1)$, thu được $(a^2 + 4)(1 + a^2) = 40 \Leftrightarrow a^4 + 5a^2 - 36 = 0 \Leftrightarrow a = \pm 2$.

Vậy PT các đường thẳng cần lập là $y = 2x + 1$ và $y = -2x + 1$. $\square$

**★ Thí dụ 4.** *Trên mặt phẳng toạ độ $Oxy$ cho parabol $(P): y = -\dfrac{1}{2}x^2$; điểm $I(0; -2)$ và điểm $M(m; 0)$ (với $m$ là tham số, $m \ne 0$). Viết phương trình đường thẳng $(d)$ đi qua hai điểm $M, I$. Chứng minh rằng đường thẳng $(d)$ luôn cắt parabol $(P)$ tại hai điểm phân biệt $A, B$ với độ dài đoạn thẳng $AB$ lớn hơn $4$.*

**Lời giải.** PT đường thẳng $(d)$ đi qua hai điểm $I(0; -2)$ và $M(m; 0)$ là $y = \dfrac{2}{m}x - 2$.

PT hoành độ giao điểm giữa $(d)$ và $(P)$ là

$$-\frac{1}{2}x^2 = \frac{2}{m}x - 2 \Leftrightarrow mx^2 + 4x - 4m = 0 \qquad (*)$$

Có $\Delta' = 4 + 4m^2 > 0 \; (\forall m)$. Vậy PT $(*)$ luôn có hai nghiệm $x_1, x_2$ phân biệt, chứng tỏ $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A, B$. Khi đó, toạ độ các giao điểm $A, B$ là $A\left(x_1; -\dfrac{x_1^2}{2}\right)$; $B\left(x_2; -\dfrac{x_2^2}{2}\right)$.

Từ đó

$$AB^2 = (x_2 - x_1)^2 + \frac{(x_1 - x_2)^2(x_1 + x_2)^2}{4} = \left((x_1 + x_2)^2 - 4x_1x_2\right)\left(1 + \frac{(x_1 + x_2)^2}{4}\right) \qquad (1)$$

Áp dụng hệ thức Viète cho PT $(*)$, ta có

$$x_1 + x_2 = -\frac{4}{m}; \qquad x_1 \cdot x_2 = -4.$$

Thay vào $(1)$ thu được

$$AB^2 = \left(\left(\frac{-4}{m}\right)^2 - 4\cdot(-4)\right)\left(1 + \frac{4}{m^2}\right) = \left(\frac{16}{m^2} + 16\right)\left(1 + \frac{4}{m^2}\right) > 16 \; (\forall m).$$

Suy ra $AB > 4$ (đpcm). $\square$

**★ Thí dụ 5.** *Trong mặt phẳng toạ độ $Oxy$ cho parabol $(P): y = -\dfrac{1}{2}x^2$. Gọi $(d)$ là đường thẳng đi qua điểm $I(0; -2)$ và có hệ số góc $k$.*

*a) Viết phương trình đường thẳng $(d)$. Chứng minh đường thẳng $(d)$ luôn cắt parabol $(P)$ tại hai điểm phân biệt $A, B$ khi $k$ thay đổi.*

*b) Gọi $H, K$ theo thứ tự là hình chiếu vuông góc của $A$ và $B$ lên trục hoành. Chứng minh rằng tam giác $IHK$ vuông tại $I$.*

**Lời giải.** a) PT đường thẳng $(d)$ có hệ số góc $k$ và đi qua điểm $I(0; -2)$ là $y = kx - 2$.

PT hoành độ giao điểm giữa $(d)$ và $(P)$ là

$$-\frac{1}{2}x^2 = kx - 2 \Leftrightarrow x^2 + 2kx - 4 = 0 \qquad (*)$$

Có $\Delta' = k^2 + 4 > 0 \; (\forall k)$. Vậy PT $(*)$ luôn có hai nghiệm phân biệt $x_1, x_2$. Chứng tỏ $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A, B$.

b) Theo hệ thức Viète, ta có $x_1 \cdot x_2 = -4$. Giả sử toạ độ các điểm $A, B$ là $A(x_1; y_1)$, $B(x_2; y_2)$.

Vì $H, K$ theo thứ tự là hình chiếu vuông góc của $A, B$ lên trục hoành nên toạ độ các điểm $H, K$ là $H(x_1; 0)$, $K(x_2; 0)$.

Do đó $IH^2 = x_1^2 + 4$; $IK^2 = x_2^2 + 4$; $HK^2 = (x_1 - x_2)^2$.

Suy ra $IH^2 + IK^2 = x_1^2 + x_2^2 + 8 = x_1^2 + x_2^2 - 2x_1x_2 = (x_1 - x_2)^2 = HK^2$.

Chứng tỏ tam giác $IKH$ vuông tại $I$ (theo định lí Pythagore đảo). $\square$

### Bài tập luyện tập

Cuối cùng mời các bạn cùng luyện tập thông qua các bài toán sau:

1. Cho parabol $(P): y = 3x^2$ và đường thẳng $(d): y = 2x - m + 1 \; (m \ne 0)$. Tìm các giá trị của $m$ sao cho đường thẳng $(d)$ cắt parabol $(P)$ tại hai điểm phân biệt $A, B$ có hoành độ $x_1, x_2$ thoả mãn $|x_1 - x_2| = 5$.
2. Cho parabol $(P): y = x^2$ và đường thẳng $(d): y = mx + 4$ ($m$ là tham số).
   a) Chứng minh rằng đường thẳng $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A, B$ với mọi giá trị của $m$.
   b) Tìm các giá trị của $m$ để đoạn thẳng $AB$ có độ dài ngắn nhất.
3. Viết phương trình các đường thẳng đi qua điểm $I(0; -4)$ và cắt parabol $y = \dfrac{1}{4}x^2$ tại hai điểm phân biệt $M, N$ sao cho độ dài đoạn thẳng $MN = 3\sqrt{5}$.
4. Cho parabol $(P): y = x^2$ và đường thẳng $(d): y = 2x + m$ ($m$ là tham số).
   a) Tìm các giá trị của $m$ để đường thẳng $(d)$ cắt parabol $(P)$ tại hai điểm phân biệt $A, B$.
   b) Tìm toạ độ trung điểm $I$ của đoạn thẳng $AB$ theo tham số $m$.
