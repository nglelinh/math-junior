---
layout: thtt_article
title: "Tham số hóa trong chứng minh bất đẳng thức"
slug: "10-tham-so-hoa-trong-chung-minh-bat-dang-thuc"
section: "Diễn đàn phương pháp giải toán"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 461
month: "11"
year: 2015
magazine_pages: "31–34"
pages: "31–34"
lang: vi
permalink: /thtt/461/10-tham-so-hoa-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán">
</figure>

Chúng ta đã quen kỹ thuật tham số hóa trong các bài toán về phương trình, hệ phương trình. Trong bài viết này xin trình bày kỹ thuật giải các bài toán bất đẳng thức (BĐT) bằng cách tham số hóa. Ý tưởng chính của phương pháp là tìm mối quan hệ giữa các biến trong bài toán để có thể đưa thêm biến phụ. Lưu ý rằng với mọi số thực $a, b$ thì luôn tồn tại số thực $k$ sao cho $a = b + k$ và trong một số trường hợp, bài toán có nhiều biến thì ta có thể tham số hóa thêm một vài biến khác. Mục tiêu chính của phương pháp là sử dụng *"phép tịnh tiến trên trục số"* để chuyển các biến đang được xem xét thành các biến nhận giá trị nhỏ hơn rất nhiều, và từ đây ta sẽ dễ dàng đánh giá các biến mới với điều kiện chặt hơn so với các biến ban đầu.

Phương pháp này thường áp dụng cho lớp các bài toán BĐT đồng bậc và đối xứng. Sau đây là một số bài toán minh họa.

**Bài toán 1 (Bất đẳng thức Cauchy cho ba số).** *Cho ba số thực không âm $a, b, c$. Chứng minh rằng $\dfrac{a + b + c}{3} \ge \sqrt[3]{abc}$.*

**Lời giải.** Một cách tương đương, ta chỉ cần chứng minh $a^3 + b^3 + c^3 \ge 3abc$ với mọi $a, b, c \ge 0$. Không mất tính tổng quát, giả sử $a = \min\{a, b, c\}$. Đặt $b = a + x,\; c = a + y$ khi đó $x \ge 0,\; y \ge 0$. Thay vào BĐT cần chứng minh, ta có

$$a^3 + (a + x)^3 + (a + y)^3 \ge 3a(a + x)(a + y) \Leftrightarrow 3ax^2 + 3ay^2 + x^3 + y^3 \ge 3axy.$$

BĐT này luôn đúng vì nó tương đương với $3a(x - y)^2 + 3axy + x^3 + y^3 \ge 0$.

**Bài toán 2.** *Cho các số thực không âm $a, b, c$. Chứng minh rằng*

$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{3}{4}|(a - b)(b - c)(c - a)|.$$

*Nhận xét.* Vì tính chất đối xứng, không mất tính tổng quát ta có thể "sắp xếp thứ tự" các số $a, b, c$ để bỏ dấu trị tuyệt đối.

**Lời giải.** Giả sử $a \le b \le c$. Khi đó tồn tại các số $x \ge 0,\; y \ge 0$ sao cho $b = a + x,\; c = a + y,\; y \ge x$. BĐT cần chứng minh tương đương với

$$a^3 + (a + x)^3 + (a + y)^3 - 3a(a + x)(a + y) - \frac{9}{4}xy(y - x) \ge 0$$

$$\Leftrightarrow (3ay^2 - 3axy) + 3ax^2 + x^3 + y^3 - \frac{9}{4}xy^2 + \frac{9}{4}x^2 y \ge 0 \Leftrightarrow 3ay(y - x) + 3ax^2 + (y - x)^3 + \frac{3}{4}xy(y - x) + 2x^3 \ge 0.$$

BĐT cuối đúng vì $y \ge x \ge 0$.

**Bài toán 3.** *Cho các số thực không âm $a, b, c$ và thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng: $(a - b)(b - c)(c - a) \le \dfrac{\sqrt{3}}{18}$.*

**Lời giải.** Ta sẽ chứng minh $|(a - b)(b - c)(c - a)| \le \dfrac{\sqrt{3}}{18}$. Giả sử rằng $a \le b \le c$. Khi đó tồn tại các số thực $x \ge 0,\; y \ge 0$ sao cho $y \ge x$ và $b = a + x;\; c = a + y$. Cần chứng minh $xy(y - x) \le \dfrac{\sqrt{3}}{18}$.

Vì $a + b + c = 1$, nên $3a + x + y = 1 \Rightarrow x + y \le 1$ hay $y \le 1 - x$. Từ điều kiện $x \le y$, suy ra $0 \le x \le \dfrac{1}{2}$. Do đó $xy(y - x) \le x(1 - x)(1 - 2x) = 2x^3 - 3x^2 + x$.

Xét hàm số $f(x) = 2x^3 - 3x^2 + x,\; x \in \left[0; \dfrac{1}{2}\right]$. Ta có $f'(x) = 6x^2 - 6x + 1$, $f'(x) = 0 \Leftrightarrow x = \dfrac{3 - \sqrt{3}}{6}$ (nhận) hoặc $x = \dfrac{3 + \sqrt{3}}{6}$ (loại). Khi đó $f(0) = 0,\; f\left(\dfrac{1}{2}\right) = 0,\; f\left(\dfrac{3 - \sqrt{3}}{6}\right) = \dfrac{\sqrt{3}}{18}$. Vì $f(x)$ liên tục trên $\left[0; \dfrac{1}{2}\right]$ nên $f(x) \le \dfrac{\sqrt{3}}{18}$. Đẳng thức xảy ra khi $a = 0,\; b = \dfrac{3 - \sqrt{3}}{6},\; c = \dfrac{3 + \sqrt{3}}{6}$. Như vậy ta còn chứng minh được BĐT "kép": $-\dfrac{\sqrt{3}}{18} \le (a - b)(b - c)(c - a) \le \dfrac{\sqrt{3}}{18}$.

**Bài toán 4.** *Cho $a, b, c \in [1, 2]$. Chứng minh rằng $a^3 + b^3 + c^3 \le 5abc$.*

**Lời giải.** Giả sử $a \le b \le c$. Khi đó tồn tại $y \ge x \ge 0$ sao cho $b = a + x,\; c = a + y$. Vì $a, b, c \in [1, 2]$ nên $x, y \in [0, 1]$. BĐT cần chứng minh được viết lại:

$$a^3 + (a + x)^3 + (a + y)^3 \le 5a(a + x)(a + y) \Leftrightarrow 2a^3 + 2a^2 x - 3ax^2 - x^3 + 2a^2 y - 3ay^2 - y^3 + 5axy \ge 0 \tag{*}$$

BĐT cuối đúng vì nó tương đương với

$$2(a^3 - y^3) + x(a^2 - x^2) + 3ax(y - x) + a^2 x + 2axy + y(a - y)(2a - y) \ge 0.$$

**Bài toán 5.** *Cho các số thực $a, b, c$ thỏa mãn các điều kiện $a \ge b \ge c$ và $a^2 + b^2 + c^2 = 5$. Chứng minh rằng $(a - b)(b - c)(c - a)(ab + bc + ca) \ge -4$.*

**Lời giải.** Vì $a \ge b \ge c$ nên tồn tại $x \ge y \ge 0$ sao cho $a = c + x,\; b = c + y$. Từ $a^2 + b^2 + c^2 = 5$, ta có $3c^2 + 2c(x + y) + x^2 + y^2 = 5$. BĐT cần chứng minh trở thành

$$(x - y)xy\bigl(3c^2 + 2c(x + y) + xy\bigr) \le 4 \Leftrightarrow xy(x - y)(5 - x^2 - y^2 + xy) \le 4.$$

Đặt $m = x - y$ và $n = xy,\; m \ge 0,\; n \ge 0$. BĐT trở thành $m^3 n + mn^2 + 4 \ge 5mn$. BĐT cuối đúng vì

$$m^3 n + mn^2 + 4 = m^3 n + \frac{mn^2}{2} + \frac{mn^2}{2} + 2 + 2 \ge 5\sqrt[5]{m^5 n^5} = 5mn.$$

Đẳng thức xảy ra khi và chỉ khi $m = 1,\; n = 2$, hay $x = 2,\; y = 1$, hay $a = 2, b = 1, c = 0$ hoặc $a = 0, b = -1, c = -2$.

**Bài toán 6 (Vietnam 2008).** *Cho $a, b, c$ là các số thực không âm phân biệt. Chứng minh rằng*

$$\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2} \ge \frac{4}{ab + bc + ca}.$$

**Lời giải.** Vì BĐT đồng bậc nên có thể chuẩn hóa $ab + bc + ca = 4$. Giả sử $a > b > c \ge 0$. Đặt $b = c + x$ và $a = c + y$, với $y > x > 0$. Ta có $4 = 3c^2 + 2c(x + y) + xy \ge xy$. BĐT cần chứng minh trở thành

$$\frac{1}{(x - y)^2} + \frac{1}{x^2} + \frac{1}{y^2} \ge 1 \Leftrightarrow x^2 y^2 + (x^2 + y^2)(x - y)^2 \ge x^2 y^2 (x - y)^2.$$

Đặt $m = y - x,\; n = xy$ thì $m > 0,\; 4 \ge n > 0$. Ta cần chứng minh $n^2 + (m^2 + 2n)m^2 \ge m^2 n^2 \Leftrightarrow n^2 + m^4 + 2nm^2 \ge m^2 n^2$. Áp dụng BĐT Cauchy, ta có $n^2 + m^4 + nm^2 + nm^2 \ge 4\sqrt[4]{m^8 n^4} = 4m^2 n \ge m^2 n^2$. Đẳng thức xảy ra $\Leftrightarrow m = 2, n = 4 \Leftrightarrow a = \sqrt{5} + 1,\; b = \sqrt{5} - 1,\; c = 0$.

**Bài toán 7.** *Cho $a, b, c$ là các số thực đôi một khác nhau. Chứng minh rằng*

$$(a^2 + b^2 + c^2 - ab - bc - ca)\left(\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}\right) \ge \frac{27}{4}.$$

**Lời giải.** Giả sử $a = \min\{a, b, c\}$. Đặt $b = a + x,\; c = a + y$ ($x > 0,\; y > 0,\; x \ne y$). BĐT cần chứng minh trở thành

$$(x^2 - xy + y^2)\left(\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{(x - y)^2}\right) \ge \frac{27}{4} \Leftrightarrow (x^2 - xy + y^2)\frac{(x^2 - xy + y^2)^2}{x^2 y^2 (x - y)^2} \ge \frac{27}{4} \Leftrightarrow \left(\frac{x^2 - xy + y^2}{xy}\right)^3 \cdot \frac{1}{\dfrac{x^2 - xy + y^2}{xy} - 1} \ge \frac{27}{4}.$$

Đặt $t = \dfrac{x^2 - xy + y^2}{xy} = \dfrac{x}{y} + \dfrac{y}{x} - 1 \ge 1$. Ta viết BĐT trên dưới dạng $\dfrac{4t^3}{t - 1} \ge 27 \Leftrightarrow (2t - 3)^2(t + 3) \ge 0$, hiển nhiên đúng.

**Bài toán 8 (Arkady Alt, San Jose, USA).** *Cho tam giác với độ dài các cạnh là $a, b, c$. Chứng minh:*

$$(a + b + c)\min\{a, b, c\} \le 2ab + 2bc + 2ca - a^2 - b^2 - c^2.$$

**Lời giải.** Giả sử rằng $a = \min\{a, b, c\}$. Đặt $b = a + x,\; c = a + y$, thì $x, y \ge 0$. BĐT trở thành

$$2a^2 + b^2 + c^2 \le ab + ac + 2bc \Leftrightarrow 2a^2 + (a + x)^2 + (a + y)^2 \le a(a + x) + a(a + y) + 2(a + x)(a + y) \Leftrightarrow x^2 + y^2 \le x(a + y) + y(a + x).$$

BĐT cuối luôn đúng, vì $a + b > c$ và $a + c > b$ hay $a + x > y$ và $a + y > x$.

**Bài toán 9.** *Cho $a, b \in \mathbb{R}$ thỏa mãn điều kiện $2a^2 + 3ab + 2b^2 \le 7$. Chứng minh rằng $\max\{2a + b,\; 2b + a\} \le 4$.*

**Lời giải.** Giả sử $a \ge b$, khi đó $\max\{2a + b,\; 2b + a\} = 2a + b$. Giả sử phản chứng $2a + b > 4$ hay $b > 4 - 2a$. Khi đó tồn tại $x > 0$ sao cho $b = 4 - 2a + x$. Thay vào giả thiết:

$$2a^2 + 3a(4 - 2a + x) + 2(4 - 2a + x)^2 \le 7 \Leftrightarrow 4a^2 - 20a + 25 + 2x^2 - 5xa + 16x \le 0 \Leftrightarrow \left(2a - 5 - \frac{5}{4}x\right)^2 + \frac{7}{16}x^2 + \frac{7}{2}x \le 0$$

(vô lý vì $x > 0$).

**Bài toán 10 (Marian Tetiva, Romania, CRUX problem #3246).** *Cho $a, b, c, d > 0,\; d = \min\{a, b, c, d\}$. Chứng minh rằng:*

$$a^4 + b^4 + c^4 + d^4 - 4abcd \ge 4d\bigl[(a - d)^3 + (b - d)^3 + (c - d)^3 - 3(a - d)(b - d)(c - d)\bigr].$$

**Lời giải.** Đặt $a = x + d,\; b = y + d,\; c = z + d$, với $x, y, z \ge 0$. Khai triển và rút gọn, BĐT trở thành

$$x^4 + y^4 + z^4 + 6d^2(x^2 + y^2 + z^2) - 4d^2(xy + yz + zx) + 8xyzd \ge 0$$

$$\Leftrightarrow x^4 + y^4 + z^4 + 4d^2\bigl[(x^2 + y^2 + z^2) - (xy + yz + zx)\bigr] + 2d^2(x^2 + y^2 + z^2) + 8xyzd \ge 0.$$

BĐT cuối cùng luôn đúng vì $x^2 + y^2 + z^2 \ge xy + yz + zx$ và $x, y, z, d \ge 0$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = d$.

**Bài toán 11.** *Cho $a, b, c$ là các số thực không âm. Chứng minh rằng $4(a + b + c)^3 \ge 27(ab^2 + bc^2 + ca^2 + abc)$.*

**Lời giải.** Không mất tính tổng quát, giả sử $a = \min\{a, b, c\}$. Đặt $b = a + x,\; c = a + y$, trong đó $x \ge 0,\; y \ge 0$. BĐT cần chứng minh trở thành

$$9(x^2 - xy + y^2)a + (2x - y)^2(x + 4y) \ge 0.$$

BĐT cuối đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc $a = 0,\; c = 2b$ và các hoán vị.

**Bài toán 12 (Gabriel Dospinescu).** *Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $\max\{a, b, c\} - \min\{a, b, c\} \le 1$. Chứng minh rằng $1 + a^3 + b^3 + c^3 + 6abc \ge 3a^2 b + 3b^2 c + 3c^2 a$.*

**Lời giải.** Giả sử $a = \min\{a, b, c\}$. Đặt $b = a + x,\; c = a + y,\; x, y \in [0, 1]$. Ta có $a^3 + b^3 + c^3 - 3abc = 3a(x^2 - xy + y^2) + x^3 + y^3$ và $a^2 b + b^2 c + c^2 a - 3abc = a(x^2 - xy + y^2) + x^2 y$. BĐT cần chứng minh trở thành $1 + x^3 + y^3 \ge 3x^2 y$. BĐT cuối đúng vì $1 + x^3 + y^3 \ge 3xy \ge 3x^2 y$, do $0 \le x, y \le 1$.

## Bài tập

1. *(Spain 1996)* Cho $a, b, c > 0$. Chứng minh rằng $a^2 + b^2 + c^2 - ab - bc - ca \ge 3(b - c)(a - b)$.
2. *(Bosnia 2008)* Cho $x, y, z$ là các số thực. Chứng minh rằng $x^2 + y^2 + z^2 - xy - yz - zx \ge \max\left\{\dfrac{3(x - y)^2}{4},\; \dfrac{3(y - z)^2}{4},\; \dfrac{3(z - x)^2}{4}\right\}$.
3. Cho $a, b, c$ là các số thực không âm. Chứng minh rằng $a^3 + b^3 + c^3 - 3abc \ge 2\left(\dfrac{b + c}{2} - a\right)^3$.
4. Cho $a, b, c$ là các số thực không âm. Chứng minh rằng $(a + b + c)^3 \ge 6\sqrt{3}(a - b)(b - c)(c - a)$.
5. Cho $a, b, c, d$ là các số thực. Chứng minh rằng $6(a^2 + b^2 + c^2 + d^2) + (a + b + c + d)^2 \ge 12(ab + bc + cd)$.
6. Cho $a, b, c$ là các số thực. Chứng minh rằng $2(a^2 + b^2)(b^2 + c^2)(c^2 + a^2) \ge (a - b)^2(b - c)^2(c - a)^2$.
7. Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $a + b + c = 1$. Tìm giá trị lớn nhất của biểu thức $P = (a - b)^3 + (b - c)^3 + (c - a)^3$.
8. Cho $x, y, z \in [0, 1]$. Tìm giá trị lớn nhất của biểu thức $P = (x - y)(y - z)(z - x)(x + y + z)$.
9. *(BĐT Schur)* Cho $a, b, c, r$ là các số thực không âm. Chứng minh $a^r(a - b)(a - c) + b^r(b - c)(b - a) + c^r(c - a)(c - b) \ge 0$.
10. Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2} + \dfrac{7}{16} \cdot \dfrac{\max\{(a - b)^2,\; (b - c)^2,\; (c - a)^2\}}{ab + bc + ca}$.
11. Cho các số thực phân biệt $a, b, c$. Chứng minh rằng $(a^2 + b^2 + c^2)\left(\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}\right) \ge \dfrac{9}{2}$.
12. *(Vasile Cirtoaje)* Cho $a, b, c > 0$. Chứng minh rằng $(a^2 + b^2 + c^2)^2 \ge 3(a^3 b + b^3 c + c^3 a)$.
13. Cho $a, b, c$ là các số thực không âm phân biệt. Tìm giá trị nhỏ nhất của biểu thức $P = \bigl[(a + b)^2 + (b + c)^2 + (c + a)^2\bigr]\left[\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}\right]$.
