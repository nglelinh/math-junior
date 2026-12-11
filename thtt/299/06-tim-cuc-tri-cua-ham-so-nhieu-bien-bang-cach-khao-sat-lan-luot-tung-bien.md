---
layout: thtt_article
title: "Tìm cực trị của hàm số nhiều biến bằng cách khảo sát lần lượt từng biến (Tiếp theo kỳ trước)"
slug: "06-tim-cuc-tri-cua-ham-so-nhieu-bien-bang-cach-khao-sat-lan-luot-tung-bien"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Văn Thông (GV THPT chuyên Lê Quý Đôn, Đà Nẵng)"
issue: 299
month: "05"
year: 2002
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/299/06-tim-cuc-tri-cua-ham-so-nhieu-bien-bang-cach-khao-sat-lan-luot-tung-bien/
---

**Bài toán 4.** *Xét các số thực dương $a, b, c$ thỏa mãn điều kiện $21ab + 2bc + 8ca \le 12$. Hãy tìm giá trị nhỏ nhất của biểu thức*
$$P(a, b, c) = \frac{1}{a} + \frac{2}{b} + \frac{3}{c}.$$
*(Đề thi chọn đội tuyển toán quốc gia 2001)*

**Lời giải.** Đặt $x = \dfrac{1}{a}$, $y = \dfrac{1}{b}$, $z = \dfrac{1}{c}$ thì đề bài chuyển về bài toán sau:

*Xét các số thực dương $x, y, z$ thỏa mãn điều kiện $2x + 8y + 21z \le 12xyz$. Tìm giá trị nhỏ nhất của biểu thức $P(x, y, z) = x + 2y + 3z$.*

Từ giả thiết:
$$z(12xy - 21) \ge 2x + 8y > 0.$$
Từ đó:
$$z \ge \frac{2x + 8y}{12xy - 21} \quad \text{với } x > \frac{7}{4y}. \qquad (11)$$
Suy ra:
$$P(x, y, z) \ge x + 2y + \frac{2x + 8y}{4xy - 7}. \qquad (12)$$

Xét hàm số
$$f(x) = x + \frac{2x + 8y}{4xy - 7} = \frac{4x^2 y - 5x + 8y}{4xy - 7}$$
với biến $x > \dfrac{7}{4y}$ và $y$ là tham số dương.

Ta có:
$$f'(x) = \frac{16x^2 y^2 - 56xy - 32y^2 + 35}{(4xy - 7)^2}.$$

Trên $\left(\dfrac{7}{4y}, +\infty\right)$ thì $f'(x) = 0$ có nghiệm duy nhất là $x_0 = \dfrac{7}{4y} + \dfrac{\sqrt{32y^2 + 14}}{4y}$ và qua $x_0$ thì $f'(x)$ đổi dấu từ âm sang dương nên $f(x)$ đạt cực tiểu tại $x_0$. Từ đó $f(x) \ge f(x_0) = 2x_0 - \dfrac{5}{4y}$, suy ra:
$$P(x, y, z) \ge f(x) + 2y \ge f(x_0) + 2y = g(y). \qquad (13)$$

Xét hàm số:
$$g(y) = 2y + \frac{9}{4y} + \frac{1}{2y}\sqrt{32y^2 + 14}.$$
Sau khi tính $g'(y)$ ta có:
$$g'(y) = 0 \iff (8y^2 - 9)\sqrt{32y^2 + 14} - 28 = 0.$$
Đặt $t = \sqrt{32y^2 + 14}$ với $t > 0$ thì phương trình trên trở thành:
$$t^3 - 50t - 112 = 0 \iff (t - 8)(t^2 + 8t + 14) = 0 \implies t = 8 \iff y = \frac{5}{4}.$$
Từ đó $g'\!\left(\dfrac{5}{4}\right) = 0$.

Với $y > 0$ và qua $y_0 = \dfrac{5}{4}$ thì $g'(y)$ đổi dấu từ âm sang dương nên $g(y)$ đạt cực tiểu tại $y_0 = \dfrac{5}{4}$, lúc đó $g\!\left(\dfrac{5}{4}\right) = \dfrac{15}{2}$.

Từ đó và $(13)$ suy ra $P(x, y, z) \ge g(y) \ge g\!\left(\dfrac{5}{4}\right) = \dfrac{15}{2}$. Dấu đẳng thức xảy ra với $y = \dfrac{5}{4}, x = 3, z = \dfrac{2}{3}$ hay là với $a = \dfrac{1}{3}, b = \dfrac{4}{5}, c = \dfrac{3}{2}$ thì $\min P(a, b, c) = \dfrac{15}{2}$.

Phương pháp khảo sát lần lượt từng biến cho thấy đường lối giải rõ ràng hơn so với cách vận dụng bất đẳng thức, đồng thời có thể dùng để giải hàng loạt bài toán tìm cực trị của hàm nhiều biến như dưới đây.

## Bài tập

**Bài 1.** Xét các số thực dương $x, y, z$ thỏa mãn điều kiện:
$$\begin{cases}
\dfrac{1}{\sqrt{2}} \le z < \dfrac{1}{2}\min\{x\sqrt{2}, \, y\sqrt{3}\} \\
x + z\sqrt{3} \ge \sqrt{6} \\
y\sqrt{3} + z\sqrt{10} \ge 2\sqrt{5}.
\end{cases}$$
Tìm giá trị lớn nhất của biểu thức
$$P(x, y, z) = \frac{1}{x^2} + \frac{2}{y^2} + \frac{3}{z^2}.$$
*(Đề thi HS giỏi THPT toàn quốc bảng A – 2001)*

**Bài 2.** Cho hàm số $f(x, y, z) = xy + yz + zx - 2xyz$ trên miền $D = \{(x, y, z) : 0 \le x, y, z \text{ và } x + y + z = 1\}$. Tìm $\displaystyle\min_D f(x, y, z)$ và $\displaystyle\max_D f(x, y, z)$.

**Bài 3.** Chứng minh rằng nếu $x, y, z$ là các số thực đôi một khác nhau thì:
$$\frac{|x - y|}{\sqrt{1 + x^2} \cdot \sqrt{1 + y^2}} + \frac{|y - z|}{\sqrt{1 + y^2} \cdot \sqrt{1 + z^2}} > \frac{|x - z|}{\sqrt{1 + x^2} \cdot \sqrt{1 + z^2}}.$$

**Bài 4.** Cho $x, y, z \in \mathbb{R}$ thỏa mãn ba điều kiện:
$$0 < z \le y \le x \le 3; \qquad \frac{3}{xy} + \frac{2}{y^2} \ge 1; \qquad \frac{18}{x^2 y} + \frac{4}{y^2 z} + \frac{3}{z^2 x} \ge 3.$$
Hãy tìm giá trị lớn nhất của biểu thức
$$F(x, y, z) = \frac{1}{2}xyz + \frac{80}{27}x^3 + \frac{18}{8}y^3.$$
