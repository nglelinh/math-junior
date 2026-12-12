---
layout: thtt_article
title: "Ứng dụng của một đẳng thức"
slug: "01-ung-dung-cua-mot-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Chu Tuấn (GV trường THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: 386
month: "08"
year: 2009
magazine_pages: "1–2, 5"
pages: "1–2, 5"
lang: vi
permalink: /thtt/386/01-ung-dung-cua-mot-dang-thuc/
---

Trong Kì thi Đại học và Cao đẳng vừa qua, học sinh thường gặp rất nhiều khó khăn trong các bài toán bất đẳng thức (BĐT). Tuy nhiên, nếu nhìn nhận kĩ, chúng ta sẽ thấy các bài toán BĐT này hoàn toàn có thể giải quyết chỉ bằng kiến thức cấp THCS. Bài viết này sẽ khai thác ứng dụng của một đẳng thức khá thú vị. Hi vọng qua bài viết này, bạn đọc sẽ thấy tự tin hơn khi gặp những bài toán BĐT trong các kì thi.

Xuất phát từ hai hằng đẳng thức đơn giản:

$$(a + b)^2 = a^2 + b^2 + 2ab; \qquad (a - b)^2 = a^2 + b^2 - 2ab,$$

ta thu được các kết quả sau:

- **KQ1.** $2(a^2 + b^2) = (a + b)^2 + (a - b)^2 \ge (a + b)^2$.
- **KQ2.** $4ab = (a + b)^2 - (a - b)^2 \le (a + b)^2$.
- **KQ3.** $m(a^2 + b^2) + nab = \dfrac{2m + n}{4}(a + b)^2 + \dfrac{2m - n}{4}(a - b)^2$.

Ta chứng minh **KQ3**. Thật vậy, biến đổi vế phải ta được

$$\text{VP} = \left(\frac{2m+n}{4} + \frac{2m-n}{4}\right)(a^2 + b^2) + \left(\frac{2m+n}{4} - \frac{2m-n}{4}\right)\cdot 2ab = m(a^2 + b^2) + nab = \text{VT}.$$

Dưới đây là một số ứng dụng thú vị của các kết quả nhận được ở trên.

**★ Thí dụ 1.** *Cho hai số thực $x \neq 0, y \neq 0$ thay đổi và thỏa mãn $(x + y)xy = x^2 + y^2 - xy$. Tìm giá trị lớn nhất của $A = \dfrac{1}{x^3} + \dfrac{1}{y^3}$.* *(Đề thi ĐH, khối A, 2006)*

**Lời giải.** Từ giả thiết suy ra $x + y \neq 0$ và sử dụng KQ3 với $m = 4, n = -4$ ta có

$$4xy(x + y) = 4(x^2 + y^2) - 4xy = 3(x - y)^2 + (x + y)^2 \ge (x + y)^2 > 0.$$

Suy ra $0 < \dfrac{x + y}{xy} \le 4$. Vậy

$$A = \frac{(x+y)(x^2 + y^2 - xy)}{x^3 y^3} = \left(\frac{x+y}{xy}\right)^2 \le 16.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = \dfrac{1}{2}$. Vậy giá trị lớn nhất của $A$ là $16$, đạt được khi $x = y = \dfrac{1}{2}$. $\square$

**★ Thí dụ 2.** *Chứng minh rằng với mọi số thực dương $x, y, z$ thỏa mãn $x(x + y + z) = 3yz$ ta có*

$$(x + y)^3 + (x + z)^3 + 3(x + y)(x + z)(y + z) \le 5(y + z)^3.$$
*(Đề thi ĐH khối A, 2009)*

**Lời giải.** Biến đổi giả thiết đã cho và sử dụng KQ2 ta có

$$(x + y)(x + z) = 4yz = (y + z)^2 - (y - z)^2 \le (y + z)^2.$$

Suy ra $3(x + y)(x + z)(y + z) \le 3(y + z)^3$ $(1)$.

Ta sẽ chứng minh $(x + y)^3 + (x + z)^3 \le 2(y + z)^3$. Thật vậy, ta có

$$\begin{aligned}
(x + y)^3 + (x + z)^3 &= (x + y + x + z)\bigl((x + y)^2 + (x + z)^2 - (x + y)(x + z)\bigr) \\
&= (x + y + x + z)\bigl(y^2 + z^2 + 2x(x + y + z) - 4yz\bigr) \\
&= (x + y + x + z)\bigl(y^2 + z^2 + x(x + y + z) - yz\bigr) \\
&= (x + y + x + z)(y + z)^2. \qquad (2)
\end{aligned}$$

Mặt khác, sử dụng giả thiết và KQ3 với $m = 1, n = 14$ ta có

$$(x + y + x + z)^2 = 4x^2 + 4x(y + z) + (y + z)^2 = 4x(x + y + z) + (y + z)^2 = (y^2 + z^2) + 14yz = 4(y + z)^2 - 3(y - z)^2 \le 4(y + z)^2.$$

Suy ra $x + y + x + z \le 2(y + z)$ $(3)$. Do đó $(x + y)^3 + (x + z)^3 \le 2(y + z)^3$ $(4)$. Từ $(1)$ và $(4)$ suy ra điều phải chứng minh. $\square$

**★ Thí dụ 3.** *Cho các số thực $x, y$ thay đổi thỏa mãn $(x + y)^3 + 4xy \ge 2$. Tìm giá trị nhỏ nhất của $A = 3(x^4 + y^4 + x^2 y^2) - 2(x^2 + y^2) + 1$.* *(Đề thi ĐH, khối B, 2009)*

**Lời giải.** Từ giả thiết, sử dụng KQ2 ta có

$$(x + y)^3 + (x + y)^2 - (x - y)^2 \ge 2 \Rightarrow (x + y)^3 - 1 + (x + y)^2 - 1 \ge (x - y)^2 \ge 0$$

$$\Rightarrow (x + y - 1)\bigl((x + y + 1)^2 + 1\bigr) \ge 0 \Rightarrow x + y \ge 1. \qquad (1)$$

Từ đó, áp dụng KQ3 với $m = n = 4$, ta có

$$\begin{aligned}
4A &= 3\bigl(4(x^4 + y^4) + 4x^2 y^2\bigr) - 8(x^2 + y^2) + 4 \\
&= 3\bigl(3(x^2 + y^2)^2 + (x^2 - y^2)^2\bigr) - 8(x^2 + y^2) + 4 \\
&= 2\bigl(2(x^2 + y^2) - 1\bigr)^2 + 3(x^2 - y^2)^2 + (x^2 + y^2)^2 + 2 \ge (x^2 + y^2)^2 + 2.
\end{aligned}$$

Sử dụng KQ1 và $(1)$ ta có $2(x^2 + y^2) = (x + y)^2 + (x - y)^2 \ge (x + y)^2 \ge 1$, suy ra $4A \ge \dfrac{1}{4} + 2 = \dfrac{9}{4}$. Do đó $A \ge \dfrac{9}{16}$. Đẳng thức xảy ra khi và chỉ khi $x = y = \dfrac{1}{2}$. Vậy giá trị nhỏ nhất của $A$ là $\dfrac{9}{16}$, đạt được khi và chỉ khi $x = y = \dfrac{1}{2}$. $\square$

**★ Thí dụ 4.** *Cho các số thực không âm $x, y$ thay đổi và thỏa mãn $x + y = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $S = (4x^2 + 3y)(4y^2 + 3x) + 25xy$.* *(Đề thi ĐH, khối D, 2009)*

**Lời giải.** Biến đổi $S$ ta có

$$S = 16x^2 y^2 + 12(x^3 + y^3) + 9xy + 25xy = 16x^2 y^2 + 12(x + y)^3 - 36xy(x + y) + 34xy$$

$$= 16x^2 y^2 - 2xy + 12 = 16\left(xy - \frac{1}{16}\right)^2 + \frac{191}{16}. \qquad (1)$$

Mặt khác, áp dụng KQ2 ta có

$$0 \le 4xy = (x + y)^2 - (x - y)^2 \le (x + y)^2 = 1$$

suy ra $0 \le xy \le \dfrac{1}{4} \Rightarrow -\dfrac{1}{16} \le xy - \dfrac{1}{16} \le \dfrac{3}{16} \Rightarrow 0 \le \left|xy - \dfrac{1}{16}\right| \le \dfrac{3}{16}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\dfrac{191}{16} \le S \le \dfrac{25}{2}$.
- $S = \dfrac{191}{16} \Leftrightarrow x + y = 1$ và $xy = \dfrac{1}{16} \Leftrightarrow (x;\, y) = \left(\dfrac{2 - \sqrt{3}}{4};\, \dfrac{2 + \sqrt{3}}{4}\right)$ hoặc hoán vị *(bản in gốc ghi nhầm $\frac{3-\sqrt{3}}{4}; \frac{1+\sqrt{3}}{4}$)*.
- $S = \dfrac{25}{2} \Leftrightarrow x + y = 1$ và $xy = \dfrac{1}{4} \Leftrightarrow x = y = \dfrac{1}{2}$.

Vậy $\min S = \dfrac{191}{16}$ và $\max S = \dfrac{25}{2}$. $\square$

**★ Thí dụ 5.** *Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Hãy chứng minh*

$$\sqrt{x^2 + xy + y^2} + \sqrt{y^2 + yz + z^2} + \sqrt{z^2 + zx + x^2} \ge 3\sqrt{3}.$$

**Lời giải.** Áp dụng KQ3 với $m = 1$ và $n = 1$ ta được

$$\sqrt{x^2 + xy + y^2} = \sqrt{\frac{3}{4}(x + y)^2 + \frac{1}{4}(x - y)^2} \ge \frac{\sqrt{3}}{2}(x + y). \qquad (1)$$

Tương tự, ta nhận được $\sqrt{y^2 + yz + z^2} \ge \dfrac{\sqrt{3}}{2}(y + z)$ $(2)$ và $\sqrt{z^2 + zx + x^2} \ge \dfrac{\sqrt{3}}{2}(z + x)$ $(3)$. Cộng theo vế $(1), (2), (3)$ kết hợp giả thiết ta có điều phải chứng minh. $\square$

**★ Thí dụ 6.** *(Tiếp trang 5)* *Cho ba số thực không âm $x, y, z$. Chứng minh rằng*

$$\sqrt{x^2 + y^2 + 3xy} + \sqrt{y^2 + z^2 + 3yz} + \sqrt{z^2 + x^2 + 3zx} \le \sqrt{5}(x + y + z).$$

**Lời giải.** Sử dụng KQ3 với $m = 1, n = 3$ ta được

$$\sqrt{x^2 + y^2 + 3xy} = \sqrt{\frac{5}{4}(x + y)^2 - \frac{1}{4}(x - y)^2} \le \sqrt{\frac{5}{4}(x + y)^2} = \frac{\sqrt{5}}{2}(x + y). \qquad (1)$$

Tương tự có $\sqrt{y^2 + z^2 + 3yz} \le \dfrac{\sqrt{5}}{2}(y + z)$ $(2)$ và $\sqrt{z^2 + x^2 + 3zx} \le \dfrac{\sqrt{5}}{2}(z + x)$ $(3)$. Cộng theo vế $(1), (2), (3)$ suy ra điều phải chứng minh. $\square$

---

Cuối cùng, mời các bạn cùng luyện tập ứng dụng các kết quả trên thông qua các bài tập dưới đây:

1. Cho ba số thực dương thỏa mãn $z(x + y + z) = xy$. Chứng minh rằng $(x + z)^4 + (y + z)^4 < (x + y)^4$.
2. Cho ba số dương $x, y, z$ thỏa mãn hệ thức $x + y + z = \dfrac{yz}{3x}$. Chứng minh rằng $x \le \dfrac{2\sqrt{3} - 3}{6}(y + z)$.
3. Cho ba số thực không âm $a, b, c$. Chứng minh rằng
   $$\frac{1}{\sqrt{2}}\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2 - bc} + \frac{1}{3}\sqrt{4c^2 + 4a^2 + ca} \ge a + b + c.$$
