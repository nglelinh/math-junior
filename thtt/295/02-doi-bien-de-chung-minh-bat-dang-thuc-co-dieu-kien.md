---
layout: thtt_article
title: "Đổi biến để chứng minh bất đẳng thức có điều kiện"
slug: "02-doi-bien-de-chung-minh-bat-dang-thuc-co-dieu-kien"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Văn Đắc (GV THCS Tân Việt, Bình Giang, Hải Dương)"
issue: 295
month: "01"
year: 2002
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/295/02-doi-bien-de-chung-minh-bat-dang-thuc-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Xét bài toán chứng minh bất đẳng thức
$$2x^2 + xy + 5 \le 9 \quad \text{với điều kiện } 3x + y = 4.$$

Bài này có thể đưa về việc tìm giá trị lớn nhất của một biểu thức hai biến $P(x, y) = 2x^2 + xy + 5$ với điều kiện $3x + y = 4$, chỉ khác là bài toán ban đầu cho biết thêm một hằng số lớn hơn hoặc bằng giá trị lớn nhất của biểu thức $P(x, y)$.

Để giải bài này ta thay thế $y = 4 - 3x$ (bản in ghi $y = 3 - x$ là lỗi in ấn) vào biểu thức $P(x, y)$ và được tam thức bậc hai của một biến $T(x) = -x^2 + 4x + 5 = -(x - 2)^2 + 9$. Đẳng thức xảy ra khi $x = 2$.

Trong trường hợp thay biến dẫn đến hàm số $T(x)$ có bậc lớn hơn $2$ hoặc hàm số có nhiều biến thì việc tìm giá trị lớn nhất, nhỏ nhất rất khó khăn với kiến thức toán bậc trung học cơ sở. Chẳng hạn:

**Bài 1.** *Chứng minh rằng nếu $a + b = 4$ thì $a^4 + b^4 \ge 32$.*

Nhận xét rằng một biểu thức nhiều biến thường đạt giá trị nhỏ nhất (hoặc lớn nhất) khi một số biến có giá trị bằng $0$ hoặc tất cả các biến có giá trị bằng nhau. Điều này gợi ý cho ta cách đổi biến như sau.

**Lời giải.** Do $a + b = 4$ nên có thể đặt
$$\begin{cases} a = 2 + m \\ b = 2 - m \end{cases} \quad \text{với } m \text{ tùy ý.}$$
Ta có:
$$a^4 + b^4 = (2 + m)^4 + (2 - m)^4 = 32 + 48m^2 + 2m^4 \ge 32 \quad \text{với mọi } m.$$
Đẳng thức xảy ra khi $m = 0$ hay $a = b = 2$.

Vậy $a^4 + b^4 \ge 32$.

**Bài 2.** *Cho $x + y + z = 3$. Chứng minh rằng:*
$$x^2 + y^2 + z^2 + xy + yz + zx \ge 6.$$

**Lời giải.** Do $x + y + z = 3$ nên có thể đặt
$$\begin{cases} x = 1 + a \\ y = 1 + b \\ z = 1 - a - b \end{cases} \quad \text{với } a, b \text{ tùy ý.}$$
Thay vào vế trái BĐT ta có:
$$\begin{aligned}
x^2 + y^2 + z^2 + xy + yz + zx &= (1 + a)^2 + (1 + b)^2 + (1 - a - b)^2 + (1 + a)(1 + b) + (1 + b)(1 - a - b) + (1 - a - b)(1 + a) \\
&= 6 + a^2 + ab + b^2 = 6 + \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4} \ge 6 \quad \text{với mọi } a, b.
\end{aligned}$$
Đẳng thức xảy ra khi $b = 0$ và $a + \dfrac{b}{2} = 0$ hay $x = y = z = 1$.

Vậy $x^2 + y^2 + z^2 + xy + yz + zx \ge 6$.

**Bài 3.** *Cho $a + b + c + d = 1$. Chứng minh rằng:*
$$(a + c)(b + d) + 2ac + 2bd \le \frac{1}{2}.$$

**Lời giải.** Do $a + b + c + d = 1$ nên có thể đặt:
$$a = \frac{1}{4} + x + z, \quad b = \frac{1}{4} - x + z, \quad c = \frac{1}{4} + y - z, \quad d = \frac{1}{4} - y - z \quad \text{với } x, y, z \text{ tùy ý.}$$
Thay vào vế trái BĐT được:
$$\begin{aligned}
(a + c)(b + d) + 2ac + 2bd &= \left(\frac{1}{2} + x + y\right)\left(\frac{1}{2} - x - y\right) + 2\left(\frac{1}{4} + x + z\right)\left(\frac{1}{4} + y - z\right) + 2\left(\frac{1}{4} - x + z\right)\left(\frac{1}{4} - y - z\right) \\
&= \frac{1}{2} - (x - y)^2 - 4z^2 \le \frac{1}{2} \quad \text{với mọi } x, y, z.
\end{aligned}$$
Đẳng thức xảy ra khi $x - y = 0$ và $z = 0$ hay $a = c$ và $b = d$.

Vậy $(a + c)(b + d) + 2ac + 2bd \le \dfrac{1}{2}$.

**Bài 4.** *Cho $a + b = c + d$. Chứng minh rằng:*
$$c^2 + d^2 + cd \ge 3ab.$$

**Lời giải.** Do $a + b = c + d$ nên ta đặt $c = a + x$ và $d = b - x$ với $x$ tùy ý. Ta có:
$$c^2 + d^2 + cd = (a + x)^2 + (b - x)^2 + (a + x)(b - x) = \left(a - b + \frac{x}{2}\right)^2 + \frac{3x^2}{4} + 3ab \ge 3ab.$$
Đẳng thức xảy ra khi $a - b + \dfrac{x}{2} = 0$ và $x = 0$ hay $a = b = c = d$.

Vậy $c^2 + d^2 + cd \ge 3ab$.

**Bài 5.** *Cho $x < 2$ và $x + y > 5$. Chứng minh rằng:*
$$5x^2 + 2y^2 + 8y \ge 62.$$

**Lời giải.** Do $x < 2$ và $x + y > 5$ nên ta đặt:
$$\begin{cases} x = 2 - t \\ x + y = 5 + k \end{cases} \quad \text{với } t, k \text{ là các số dương.}$$
Thay vào vế trái của BĐT ở đề bài được:
$$5x^2 + 2y^2 + 8y = 5(2 - t)^2 + 2(3 + k + t)^2 + 8(3 + k + t) = 62 + 2(k + t)^2 + 5t^2 + 20k > 62$$
vì $k, t$ là số dương $\Rightarrow$ đpcm.

---

Một trong những cách chứng minh một bất đẳng thức nhiều biến kèm theo điều kiện của các biến là khéo léo đổi biến để có thể đưa việc xét một biểu thức phức tạp về một biểu thức quen thuộc, đơn giản hơn và phù hợp với kiến thức bậc trung học cơ sở. Các bạn hãy thử sử dụng phương pháp đổi biến để giải các bài tập dưới đây.

### Bài tập tự luyện

**Bài 1.** Cho các số dương $x, y$ thỏa mãn $x + y = 1$. Tìm giá trị nhỏ nhất của biểu thức:
$$S = \frac{1}{x^2 + y^2} + \frac{3}{4xy}.$$

**Bài 2.** Cho $x + y + z = 3$. Tìm giá trị nhỏ nhất của biểu thức $C = xy + yz + zx$.

**Bài 3.** Cho $x + y = 3$ và $x \le 1$. Chứng minh rằng:
a) $x^3 + y^3 \ge 9$;
b) $2x^4 + y^4 \ge 18$.

**Bài 4.** Cho $a + b + c + d = 2$. Chứng minh rằng:
$$a^2 + b^2 + c^2 + d^2 \ge 1.$$

**Bài 5.** Cho $a + b \ge 2$. Chứng minh rằng:
$$a^4 + b^4 \ge a^3 + b^3.$$

**Bài 6.** Cho $a + b > 8$ và $b > 3$. Chứng minh rằng:
$$27a^2 + 10b^3 > 945.$$
