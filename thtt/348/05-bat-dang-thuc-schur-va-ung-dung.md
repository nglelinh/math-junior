---
layout: thtt_article
title: "Bất đẳng thức Schur và ứng dụng"
slug: "05-bat-dang-thuc-schur-va-ung-dung"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 348
month: "06"
year: 2006
magazine_pages: "9–10, tiếp tr. 14"
pages: "9–10, 14"
lang: vi
permalink: /thtt/348/05-bat-dang-thuc-schur-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. Bất đẳng thức Schur

*Với mọi số thực dương $a, b, c$ và $t$, ta luôn có:*

$$a^t(a - b)(a - c) + b^t(b - c)(b - a) + c^t(c - a)(c - b) \ge 0. \qquad (1)$$

**Chứng minh.** Không mất tính tổng quát, giả sử $a \ge b \ge c > 0$. Khi đó $a^t \ge b^t \Rightarrow a^t(a - b)(a - c) \ge b^t(a - b)(b - c)$, nên $a^t(a - b)(a - c) + b^t(b - c)(b - a) \ge 0$. Mặt khác $c^t(c - a)(c - b) \ge 0$. Cộng lại suy ra $(1)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$ (hoặc hai biến bằng nhau và biến còn lại tiến về $0$ nếu xét không âm).

## II. Hệ quả (với $t = 1$)

Khi $t = 1$ ta có $a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0$ $(2)$, tương đương với ba dạng thường dùng:

$$\begin{aligned}
a^3 + b^3 + c^3 + 3abc &\ge a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2, \qquad &(3) \\
(b + c - a)(a + c - b)(a + b - c) &\le abc, \qquad &(4) \\
4(a + b + c)(ab + bc + ca) &\le (a + b + c)^3 + 9abc. \qquad &(5)
\end{aligned}$$

## III. Ứng dụng

**Thí dụ 1 (IMO 1984).** *Cho $x, y, z \ge 0$ thỏa mãn $x + y + z = 1$. Chứng minh $0 \le xy + yz + zx - 2xyz \le \dfrac{7}{27}$.*

*Lời giải.*
- $xy + yz + zx - 2xyz = (x + y + z)(xy + yz + zx) - 2xyz = x^2y + xy^2 + y^2z + yz^2 + z^2x + zx^2 + xyz \ge 0$.
- BĐT bên phải đồng bậc hóa thành $(x + y + z)(xy + yz + zx) - 2xyz \le \dfrac{7}{27}(x + y + z)^3$, rút gọn thành:
  $$7(x^3 + y^3 + z^3) + 15xyz \ge 6(x^2y + xy^2 + y^2z + yz^2 + z^2x + zx^2). \qquad (6)$$
  Theo $(3)$ có $6(x^3 + y^3 + z^3 + 3xyz) \ge 6\sum_{\text{sym}} x^2y$, cộng với $x^3 + y^3 + z^3 \ge 3xyz$ (Cauchy) thu được $(6)$. Dấu bằng khi $x = y = z = \dfrac{1}{3}$.

**Thí dụ 2 (IMO 2000).** *Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $\left(a - 1 + \dfrac{1}{b}\right)\left(b - 1 + \dfrac{1}{c}\right)\left(c - 1 + \dfrac{1}{a}\right) \le 1$.*

*Lời giải.* Đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x}$ ($x, y, z > 0$), bất đẳng thức trở thành $\dfrac{(x - y + z)(y - z + x)(z - x + y)}{xyz} \le 1$, đúng theo $(4)$. Dấu bằng khi $a = b = c = 1$.

**Thí dụ 3 (APMO 2004).** *Với $a, b, c > 0$, chứng minh $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$.*

*Lời giải.* Khai triển vế trái: $a^2b^2c^2 + 2(a^2b^2 + b^2c^2 + c^2a^2) + 4(a^2 + b^2 + c^2) + 8$. Ta có $a^2 + b^2 + c^2 \ge ab + bc + ca$; $(a^2b^2 + 1) + (b^2c^2 + 1) + (c^2a^2 + 1) \ge 2(ab + bc + ca)$; và theo Cauchy kết hợp $(5)$:

$$a^2b^2c^2 + 1 + 1 \ge 3\sqrt[3]{a^2b^2c^2} \ge \frac{9abc}{a + b + c} \ge 4(ab + bc + ca) - (a + b + c)^2 \implies a^2b^2c^2 + 2 \ge 2(ab + bc + ca) - (a^2 + b^2 + c^2).$$

Cộng các đánh giá thu được đpcm. Dấu bằng khi $a = b = c = 1$.

**Thí dụ 4 (Olympic Ba Lan 2005).** *Cho $a, b, c > 0$ có $ab + bc + ca = 3$. Chứng minh $a^3 + b^3 + c^3 + 6abc \ge 9$.*

*Lời giải.* Từ $(3)$ có $a^3 + b^3 + c^3 + 6abc \ge (a + b + c)(ab + bc + ca) = 3(a + b + c)$. Do $(a + b + c)^2 \ge 3(ab + bc + ca) = 9 \Rightarrow a + b + c \ge 3$, suy ra đpcm.

**Thí dụ 5 (HSG Quốc gia THPT 2006 – Bảng B).** *Tìm $k$ lớn nhất để với mọi $a, b, c > 0$ thỏa mãn $abc = 1$ luôn có $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + 3k \ge (k + 1)(a + b + c)$.*

*Lời giải.* Cho $a = b = \dfrac{1}{n + 1}, c = (n + 1)^2$ ($n \in \mathbb{N}^*$) rồi cho $n \to +\infty$ ta được $k \le 1$. Với $k = 1$, đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$ ($xyz = 1$), BĐT trở thành $x^2 + y^2 + z^2 + 3 \ge 2(xy + yz + zx)$. Nhân hai vế với $x + y + z > 0$, rút gọn thành:

$$x^3 + y^3 + z^3 + 3(x + y + z) \ge x^2y + xy^2 + y^2z + yz^2 + z^2x + zx^2 + 6.$$

Vì $x + y + z \ge 3\sqrt[3]{xyz} = 3$, nên $x^3 + y^3 + z^3 + 3(x + y + z) \ge x^3 + y^3 + z^3 + 3xyz + 6 \ge \sum_{\text{sym}} x^2y + 6$ theo $(3)$. Vậy $k_{\max} = 1$.

## Bài tập

**Bài 1.** Cho $a, b, c > 0$. Chứng minh:  
a) $\dfrac{a^2 + bc}{b + c} + \dfrac{b^2 + ca}{c + a} + \dfrac{c^2 + ab}{a + b} \ge a + b + c$;  
b) *(USA TST 2000)* $\dfrac{a + b + c}{3} - \sqrt[3]{abc} \le \max\bigl\{(\sqrt{a} - \sqrt{b})^2, (\sqrt{b} - \sqrt{c})^2, (\sqrt{c} - \sqrt{a})^2\bigr\}$;  
c) *(Iran 1996)* $(xy + yz + zx)\left(\dfrac{1}{(x+y)^2} + \dfrac{1}{(y+z)^2} + \dfrac{1}{(z+x)^2}\right) \ge \dfrac{9}{4}$;  
d) $a^3 + b^3 + c^3 + 3abc \ge ab\sqrt{2a^2 + 2b^2} + bc\sqrt{2b^2 + 2c^2} + ca\sqrt{2c^2 + 2a^2}$.

**Bài 2 (USA TST 2003).** Cho $a, b, c \in \left(0; \dfrac{\pi}{2}\right)$. Chứng minh:

$$\frac{\sin a\sin(a - b)\sin(a - c)}{\sin(b + c)} + \frac{\sin b\sin(b - c)\sin(b - a)}{\sin(c + a)} + \frac{\sin c\sin(c - a)\sin(c - b)}{\sin(a + b)} \ge 0.$$
