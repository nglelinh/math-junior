---
layout: thtt_article
title: "Đặt ẩn phụ cho nhiều bài toán thi chọn học sinh giỏi"
slug: "01-dat-an-phu-cho-nhieu-bai-toan-thi-chon-hoc-sinh-gioi"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD - ĐT, Hồng Lĩnh, Hà Tĩnh)"
issue: 381
month: "03"
year: 2009
magazine_pages: "1–2, 30"
pages: "1–2, 30"
lang: vi
permalink: /thtt/381/01-dat-an-phu-cho-nhieu-bai-toan-thi-chon-hoc-sinh-gioi/
---

Bài toán chứng minh bất đẳng thức (BĐT) có điều kiện là một trong những dạng toán khó thường gặp trong các kì thi chọn học sinh giỏi lớp 9 cũng như kì thi vào các lớp 10 chuyên Toán. Học sinh gặp các dạng toán này thường lúng túng không biết phải bắt đầu từ đâu. Bài viết này trình bày phương pháp đổi biến và đặt ẩn phụ để đưa về BĐT đơn giản hơn. Xin mời các bạn tham khảo qua các thí dụ dưới đây.

### Thí dụ 1

*Cho ba số thực $a, b, c$ thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng*

$$a^2 + b^2 + c^2 \ge \frac{1}{3}.$$

**Lời giải.** Đặt $a = \frac{1}{3} + x$, $b = \frac{1}{3} + y$, $c = \frac{1}{3} + z$.

Từ $a + b + c = 1$ suy ra $x + y + z = 0$. Khi đó

$$\begin{aligned}
a^2 + b^2 + c^2 \ge \frac{1}{3} &\iff \left(x + \frac{1}{3}\right)^2 + \left(y + \frac{1}{3}\right)^2 + \left(z + \frac{1}{3}\right)^2 \ge \frac{1}{3} \\
&\iff x^2 + y^2 + z^2 + \frac{2}{3}(x + y + z) \ge 0 \\
&\iff x^2 + y^2 + z^2 \ge 0 \quad \text{(luôn đúng)}.
\end{aligned}$$

Do đó suy ra đpcm. $\square$

### Thí dụ 2

*Cho bốn số thực $a, b, c, d$ thỏa mãn $a \ge b \ge c \ge d \ge 0$. Chứng minh các bất đẳng thức sau:*

a) $a^2 - b^2 + c^2 \ge (a - b + c)^2 \qquad (1)$

b) $a^2 - b^2 + c^2 - d^2 \ge (a - b + c - d)^2 \qquad (2)$

**Lời giải.** Do $a \ge b$, $c \ge d$ nên tồn tại $x \ge 0$, $y \ge 0$ sao cho $a = b + x$, $c = d + y$. Khi đó:

a)

$$\begin{aligned}
(1) &\iff (b + x)^2 - b^2 + c^2 \ge (x + c)^2 \\
&\iff b^2 + 2bx + x^2 - b^2 + c^2 \ge x^2 + 2cx + c^2 \\
&\iff 2x(b - c) \ge 0 \quad \text{(đúng vì } x \ge 0, \, b \ge c\text{)}.
\end{aligned}$$

b) BĐT $(2)$ tương đương với

$$\begin{aligned}
&(b + x)^2 - b^2 + (d + y)^2 - d^2 \ge (x + y)^2 \\
&\iff b^2 + 2bx + x^2 - b^2 + d^2 + 2dy + y^2 - d^2 \ge x^2 + 2xy + y^2 \\
&\iff bx + dy \ge xy.
\end{aligned}$$

Mặt khác, ta có $b \ge c \Rightarrow b \ge d + y \Rightarrow bx \ge (d + y)x = dx + xy \ge xy$. Vậy $bx + dy \ge xy$.

Từ đó BĐT $(2)$ được chứng minh. $\square$

### Thí dụ 3

*Cho $a, b, c$ là độ dài ba cạnh của một tam giác thỏa mãn $a + b + c = 2$. Chứng minh rằng*

$$a^2 + b^2 + c^2 + 2abc < 2. \qquad (1)$$

**Lời giải.** Từ giả thiết suy ra $0 < a < 1$, $0 < b < 1$, $0 < c < 1$. Đặt $a = 1 - x$, $b = 1 - y$, $c = 1 - z$ với $0 < x < 1$, $0 < y < 1$, $0 < z < 1$. Do $a + b + c = 2$ nên $x + y + z = 1$. Khi đó BĐT $(1)$ tương đương với

$$\begin{aligned}
&(1 - x)^2 + (1 - y)^2 + (1 - z)^2 + 2(1 - x)(1 - y)(1 - z) < 2 \\
&\iff 3 - 2(x + y + z) + x^2 + y^2 + z^2 + 2\bigl(1 - (x + y + z) + xy + yz + zx - xyz\bigr) < 2 \\
&\iff 3 - 2 \cdot 1 + x^2 + y^2 + z^2 + 2(1 - 1 + xy + yz + xz - xyz) < 2 \quad \text{(vì } x + y + z = 1\text{)} \\
&\iff (x^2 + y^2 + z^2 + 2xy + 2yz + 2xz) - 2xyz < 1 \\
&\iff (x + y + z)^2 - 2xyz < 1 \\
&\iff 1 - 2xyz < 1 \iff 2xyz > 0 \quad \text{(hiển nhiên)}.
\end{aligned}$$

Do đó BĐT $(1)$ được chứng minh. $\square$

### Thí dụ 4

*Cho $a > b > 0$. Chứng minh rằng*

$$\sqrt{a^2 - b^2} + \sqrt{2ab - b^2} > a. \qquad (1)$$

**Lời giải.** Do $a > b > 0$ nên đặt $a = b + x$ ($x > 0$). Khi đó BĐT $(1)$ tương đương với

$$\begin{aligned}
&\sqrt{(b + x)^2 - b^2} + \sqrt{2(b + x)b - b^2} > b + x \\
&\iff \sqrt{2bx + x^2} + \sqrt{b^2 + 2bx} > b + x.
\end{aligned}$$

Mặt khác, do $a, b, x$ là các số dương nên

$$\sqrt{2bx + x^2} > \sqrt{x^2} = x \quad \text{và} \quad \sqrt{2bx + b^2} > \sqrt{b^2} = b.$$

Cộng theo vế hai BĐT trên ta có $\sqrt{2bx + x^2} + \sqrt{2bx + b^2} > b + x$ (đpcm). $\square$

### Thí dụ 5

*Cho các số thực $a, b, c$ thuộc khoảng $(0; 1)$ thỏa mãn*

$$abc = (1 - a)(1 - b)(1 - c). \qquad (1)$$

*Chứng minh rằng*

$$a^2 + b^2 + c^2 \ge \frac{3}{4}. \qquad (2)$$

**Lời giải.** Từ giả thiết ta suy ra:

- Nếu cả ba số $a, b, c$ đều lớn hơn $\frac{1}{2}$ thì $abc > \frac{1}{8}$ còn $(1 - a)(1 - b)(1 - c) < \frac{1}{8}$, không thỏa mãn $(1)$.
- Nếu cả ba số $a, b, c$ đều bé hơn $\frac{1}{2}$ thì $abc < \frac{1}{8}$ còn $(1 - a)(1 - b)(1 - c) > \frac{1}{8}$, không thỏa mãn $(1)$.

Vậy trong ba số $a, b, c$ có hai khả năng sau.

**Trường hợp 1.** Hai số lớn hơn hoặc bằng $\frac{1}{2}$, số còn lại bé hơn hoặc bằng $\frac{1}{2}$, giả sử $a \ge \frac{1}{2}$, $b \ge \frac{1}{2}$, $c \le \frac{1}{2}$.

Đặt $a = \frac{1}{2} + x$, $b = \frac{1}{2} + y$, $c = \frac{1}{2} - z$, trong đó $0 \le x < \frac{1}{2}$; $0 \le y < \frac{1}{2}$; $0 \le z < \frac{1}{2}$. Khi đó

$$(1) \iff \left(\frac{1}{2} + x\right)\left(\frac{1}{2} + y\right)\left(\frac{1}{2} - z\right) = \left(\frac{1}{2} - x\right)\left(\frac{1}{2} - y\right)\left(\frac{1}{2} + z\right).$$

Dẫn đến $\frac{1}{2}(x + y - z) = 2xyz \ge 0$ (do $x \ge 0, y \ge 0, z \ge 0$), suy ra

$$x + y - z \ge 0. \qquad (3)$$

Mặt khác BĐT $(2)$ tương đương với

$$\left(\frac{1}{2} + x\right)^2 + \left(\frac{1}{2} + y\right)^2 + \left(\frac{1}{2} - z\right)^2 \ge \frac{3}{4} \iff x + y - z + x^2 + y^2 + z^2 \ge 0$$

(hiển nhiên đúng theo $(3)$ và $x^2 + y^2 + z^2 \ge 0$).

**Trường hợp 2.** Một số lớn hơn hoặc bằng $\frac{1}{2}$, hai số còn lại bé hơn hoặc bằng $\frac{1}{2}$, giả sử $a \ge \frac{1}{2}$, $b \le \frac{1}{2}$, $c \le \frac{1}{2}$.

Đặt $a = \frac{1}{2} + x$, $b = \frac{1}{2} - y$, $c = \frac{1}{2} - z$, trong đó $0 \le x < \frac{1}{2}$, $0 \le y < \frac{1}{2}$, $0 \le z < \frac{1}{2}$.

Khi đó biến đổi tương đương $(1)$ ta được $-x + y + z = 4xyz$. Suy ra

$$-x + y + z = 4xyz = 2y \cdot 2xz \le 2 \cdot \frac{1}{2} \cdot 2xz \quad \left(\text{do } 0 \le y < \frac{1}{2}\right) \le x^2 + z^2 \le x^2 + y^2 + z^2. \qquad (4)$$

Lại có, BĐT $(2)$ tương đương với

$$\left(\frac{1}{2} + x\right)^2 + \left(\frac{1}{2} - y\right)^2 + \left(\frac{1}{2} - z\right)^2 \ge \frac{3}{4} \iff x^2 + y^2 + z^2 + (x - y - z) \ge 0$$

(hiển nhiên theo $(4)$). Vậy BĐT $(2)$ được chứng minh. $\square$

### Thí dụ 6

*Cho các số $a, b, c$ thỏa mãn*

$$\begin{cases} a \ge 4;\; b \ge 5;\; c \ge 6 \\ a^2 + b^2 + c^2 = 90. \end{cases}$$

*Chứng minh rằng $a + b + c \ge 16$.*

**Lời giải.** Đặt $a = 4 + x$, $b = 5 + y$, $c = 6 + z$. Từ giả thiết suy ra $x \ge 0, y \ge 0, z \ge 0$. Ta giả sử ngược lại $a + b + c < 16$, dẫn đến $x + y + z < 1$.

Mặt khác từ $a^2 + b^2 + c^2 = 90$

$$\iff (x + 4)^2 + (y + 5)^2 + (6 + z)^2 = 90 \iff x^2 + y^2 + z^2 + 8x + 10y + 12z = 13. \qquad (1)$$

Do $0 \le x + y + z < 1 \iff (x + y + z)^2 < 1 \Rightarrow x^2 + y^2 + z^2 + 2(xy + yz + zx) < 1 \Rightarrow x^2 + y^2 + z^2 < 1$ (vì $x \ge 0; y \ge 0; z \ge 0$).

Khi đó ta có

$$x^2 + y^2 + z^2 + 8x + 10y + 12z = (x^2 + y^2 + z^2) + 12(x + y + z) - 4x - 2y < 1 + 12 = 13.$$

Điều này mâu thuẫn với đẳng thức $(1)$. Từ đó ta có điều cần chứng minh. $\square$

---

### Bài tập tự luyện

Để bạn đọc tiếp thu được bài viết, xin mời các bạn hãy giải các bài tập dưới đây.

1. Cho $n$ số $a_1, a_2, \dots, a_n$ thỏa mãn điều kiện $a_1 + a_2 + \dots + a_n = 1$. Chứng minh rằng

   $$a_1^2 + a_2^2 + \dots + a_n^2 \ge \frac{1}{n}.$$

2. Chứng minh rằng: Nếu $a \ge 3$, $b \ge 3$, $a^2 + b^2 \ge 25$ thì $a + b \ge 7$.

3. Cho $a > c > 0$, $b > c$. Chứng minh rằng $\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}$.

4. Cho ba số $a, b, c$ thỏa mãn $0 \le a \le 2$, $0 \le b \le 2$, $0 \le c \le 2$ và $a + b + c = 3$. Chứng minh rằng:
   a) $a^2 + b^2 + c^2 \le 5$;
   b) $a^3 + b^3 + c^3 \le 9$.

5. Cho $P = (a + b)(b + c)(c + a) - abc$ với $a, b, c$ là các số nguyên. Chứng minh rằng nếu $a + b + c$ chia hết cho $4$ thì $P$ chia hết cho $4$. *(Gợi ý: Đặt $a + b + c = 4k$ với $k$ là số nguyên).*

6. Cho bốn số $a, b, c, d$ thuộc khoảng $(0; 1)$ thỏa mãn điều kiện

   $$(1 - a)(1 - b)(1 - c)(1 - d) = abcd.$$

   Chứng minh rằng $a^2 + b^2 + c^2 + d^2 \ge 1$.
