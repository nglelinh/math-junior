---
layout: thtt_article
title: "Đại lượng bất biến và ứng dụng"
slug: "01-dai-luong-bat-bien-va-ung-dung"
section: "Dành cho Trung học Cơ sở"
author: "Tạ Minh Hiếu (GV THCS Yên Lạc, Vĩnh Phúc)"
issue: 519
month: 9
year: 2020
magazine_pages: "1–10"
pages: "1–10"
lang: vi
permalink: /thtt/519/01-dai-luong-bat-bien-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

### I. Định nghĩa

Xét ba số thực $a, b, c$ và tổng $S = a + b + c$. Khi hoán vị tùy ý các số $a, b, c$, giá trị của $S$ không hề thay đổi; khi đó ta nói $S$ là *bất biến* đối với phép đổi chỗ các số hạng. Trong toán học cũng như thực tế, có nhiều bài toán dựa vào một đối tượng giữ nguyên tính chất khi các yếu tố khác biến đổi.

**Định nghĩa.** *Bất biến* là đại lượng hoặc tính chất không thay đổi trong suốt quá trình thực hiện các phép biến đổi của bài toán.

### II. Giải toán bằng đại lượng bất biến

Quy trình vận dụng đại lượng bất biến gồm hai bước chính:

1. **Bước 1:** Phát hiện đại lượng hoặc tính chất bất biến qua phép biến đổi (cần rèn luyện thường xuyên để nhận ra nhanh).
2. **Bước 2:** Khai thác đại lượng bất biến đó để xác định quy luật, tính giá trị cuối cùng hoặc chỉ ra mâu thuẫn nhằm chứng minh điều phải tìm.

### III. Một số thí dụ minh họa

#### Thí dụ 1 (Đề thi HSG Toán 9 tỉnh Vĩnh Phúc, năm học 2014–2015)

Cho dãy gồm $2015$ số:
$$\frac{1}{1};\; \frac{1}{2};\; \frac{1}{3};\; \frac{1}{4};\; \dots;\; \frac{1}{2014};\; \frac{1}{2015}.$$
Mỗi bước, xóa hai số bất kỳ $u, v$ trong dãy rồi viết vào vị trí của một trong hai số đó số mới $u + v + uv$. Sau $2014$ lần biến đổi, trên bảng còn đúng một số. Chứng minh rằng số cuối cùng không phụ thuộc cách chọn $u, v$ và tìm số đó.

**Lời giải.** Cộng thêm $1$ vào mỗi phần tử của dãy, ta thu được dãy mới:
$$\frac{1}{1}+1;\; \frac{1}{2}+1;\; \frac{1}{3}+1;\; \dots;\; \frac{1}{2015}+1.$$
Đặt $m = u + v + uv$, khi đó $m + 1 = (u + 1)(v + 1)$.
Do vậy, mỗi khi thay cặp $(u, v)$ bằng $m$, tích các số dạng $(\text{phần tử} + 1)$ của toàn bộ dãy vẫn giữ nguyên:
$$(u + 1)(v + 1)(a + 1)(b + 1)\cdots = (m + 1)(a + 1)(b + 1)\cdots$$
Gọi $k$ là số duy nhất còn lại sau $2014$ bước. Từ tính bất biến của tích trên, ta có:
$$k + 1 = \left(\frac{1}{1}+1\right)\left(\frac{1}{2}+1\right)\left(\frac{1}{3}+1\right)\cdots\left(\frac{1}{2015}+1\right) = \frac{2}{1}\cdot\frac{3}{2}\cdot\frac{4}{3}\cdots\frac{2016}{2015} = 2016.$$
Suy ra $k = 2015$.

*Nhận xét.* Bất biến được tìm ra nhờ hằng đẳng thức $u + v + uv + 1 = (u + 1)(v + 1)$. Từ đây, nếu giữ nguyên phép biến đổi và đổi dãy ban đầu (hoặc đổi hằng đẳng thức), ta tạo ra nhiều bài toán tương tự.

#### Thí dụ 2

Trên bảng viết dãy số $1; 2; 3; \dots; 2019$. Mỗi lần xóa hai số bất kỳ $x, y$ và thay bằng $x + y + xy$. Hỏi khi còn lại đúng một số thì đó là số nào?

**Hướng dẫn.** Tương tự Thí dụ 1, vì $x + y + xy + 1 = (x + 1)(y + 1)$, tích $\prod (a_i + 1)$ là bất biến. Gọi $k$ là số cuối cùng:
$$k + 1 = (1+1)(2+1)(3+1)\cdots(2019+1) = 2\cdot 3\cdot 4\cdots 2020 = 2020!.$$
Vậy số còn lại là $k = 2020! - 1$.

#### Thí dụ 3

Trên bảng viết dãy số:
$$\frac{1010}{1};\; \frac{1010}{2};\; \frac{1010}{3};\; \dots;\; \frac{1010}{2018};\; \frac{1010}{2019}.$$
Mỗi lần xóa hai số bất kỳ $x, y$ và thay bằng $2xy - x - y + 1$. Tìm số duy nhất còn lại ở bước cuối cùng.

**Hướng dẫn.** Đặt $m = 2xy - x - y + 1$. Ta có đẳng thức:
$$2m - 1 = 4xy - 2x - 2y + 1 = (2x - 1)(2y - 1).$$
Suy ra tích các số dạng $(2a_i - 1)$ trên bảng là đại lượng bất biến. Gọi $k$ là số cuối cùng, ta có:
$$2k - 1 = \left(2\cdot\frac{1010}{1}-1\right)\left(2\cdot\frac{1010}{2}-1\right)\cdots\left(2\cdot\frac{1010}{1010}-1\right)\cdots\left(2\cdot\frac{1010}{2019}-1\right)$$
$$= \frac{2019}{1}\cdot\frac{2018}{2}\cdots\frac{1010}{1010}\cdots\frac{2}{2018}\cdot\frac{1}{2019} = 1.$$
Từ $2k - 1 = 1$, suy ra $k = 1$.

#### Thí dụ 4

Trên bảng có $2019$ số $\dfrac{1}{1}; \dfrac{1}{2}; \dfrac{1}{3}; \dots; \dfrac{1}{2019}$. Mỗi lần xóa hai số bất kỳ $x, y$ và thay bằng $z = \dfrac{xy}{x + y + 1}$, giữ nguyên các số khác. Sau $2018$ lần thực hiện, tìm số còn lại trên bảng.

**Hướng dẫn.** Biến đổi:
$$\frac{1}{z} = \frac{x + y + 1}{xy} = \frac{1}{xy} + \frac{1}{x} + \frac{1}{y} \implies \frac{1}{z} + 1 = \left(\frac{1}{x} + 1\right)\left(\frac{1}{y} + 1\right).$$
Do đó tích các đại lượng $\left(\dfrac{1}{a_i} + 1\right)$ là bất biến. Nếu $k$ là số cuối cùng thì:
$$\frac{1}{k} + 1 = \left(\frac{1}{1/1}+1\right)\left(\frac{1}{1/2}+1\right)\cdots\left(\frac{1}{1/2019}+1\right) = 2\cdot 3\cdots 2020 = 2020!.$$
Suy ra $k = \dfrac{1}{2020! - 1}$.

#### Thí dụ 5

Trên bảng viết các số tự nhiên liên tiếp từ $1$ đến $100$. Mỗi bước xóa hai số $a, b$ bất kỳ rồi viết thêm số $a^3 + b^3$, lặp lại đến khi còn một số. Hỏi số cuối cùng có thể là $9876543212019$ hay không?

**Lời giải.** Tổng ban đầu của dãy là:
$$1 + 2 + 3 + \dots + 100 = \frac{100 \cdot 101}{2} = 5050 \equiv 1 \pmod{3}.$$
Khi thay $a, b$ bằng $a^3 + b^3$, tổng các số trên bảng tăng thêm:
$$(a^3 + b^3) - (a + b) = (a - 1)a(a + 1) + (b - 1)b(b + 1).$$
Vì tích ba số nguyên liên tiếp luôn chia hết cho $3$, lượng tăng thêm luôn chia hết cho $3$. Do đó số dư khi chia tổng các số trên bảng cho $3$ luôn bất biến và bằng $1$.
Tuy nhiên $9876543212019$ có tổng các chữ số chia hết cho $3$, nên không thể là số cuối cùng còn lại.

#### Thí dụ 6 (Đề thi HSG Toán 6 huyện Yên Lạc, năm học 2017–2018)

Chia một hình tròn thành $10$ ô hình quạt, mỗi ô đặt $1$ hòn bi. Mỗi bước chọn hai ô bất kỳ, lấy mỗi ô $1$ hòn bi rồi chuyển sang ô liền kề theo hai chiều ngược nhau (một viên theo chiều kim đồng hồ, một viên ngược chiều kim đồng hồ). Hỏi sau hữu hạn bước có thể gom toàn bộ $10$ viên bi vào cùng một ô không?

**Lời giải.** Tô màu xen kẽ $10$ ô thành $5$ ô màu và $5$ ô trắng. Xét số lượng bi nằm ở các ô màu sau mỗi bước:
- Nếu chuyển $1$ bi từ ô màu sang ô trắng và $1$ bi từ ô trắng sang ô màu: tổng số bi ở ô màu giữ nguyên.
- Nếu chuyển cả $2$ bi từ ô màu sang ô trắng: tổng số bi ở ô màu giảm $2$.
- Nếu chuyển cả $2$ bi từ ô trắng sang ô màu: tổng số bi ở ô màu tăng $2$.

Vậy tính chẵn lẻ của tổng số bi trong các ô màu là bất biến. Lúc đầu có $5$ bi ở các ô màu (số lẻ), nên sau mọi bước, số bi ở các ô màu luôn lẻ, không thể bằng $0$ hay $10$. Do đó không thể chuyển tất cả các viên bi về cùng một ô.

#### Thí dụ 7

Cho tập $M = \{(16,2), (4,32), (6,62), (78,8)\}$. Mỗi bước được phép thay một cặp $(a, b) \in M$ bằng cặp $(a + c, b + d)$ với $(c, d) \in M$. Hỏi sau hữu hạn bước có thể thu được tập:
$$M_1 = \{(2018,702), (844,2104), (1056,2176), (2240,912)\}$$
hay không?

**Lời giải.** Nhận xét rằng ở mọi cặp $(a, b) \in M$, hai thành phần $a$ và $b$ đều có cùng số dư khi chia cho $7$. Thật vậy:
$$16 \equiv 2,\; 4 \equiv 32,\; 6 \equiv 62,\; 78 \equiv 8 \pmod{7}.$$
Nếu $(a, b)$ và $(c, d)$ đều có tính chất này, tức $a = 7m + r, b = 7n + r, c = 7i + q, d = 7k + q$ ($0 \le r, q < 7$), thì:
$$a + c = 7(m + i) + r + q, \qquad b + d = 7(n + k) + r + q,$$
nên $a + c$ và $b + d$ cũng cùng số dư khi chia cho $7$. Tính chất này là bất biến.
Trong khi đó, tập $M_1$ chứa cặp $(2240, 912)$ với $2240 \vdots 7$ còn $912 \equiv 2 \pmod{7}$. Vì vậy không thể nhận được tập $M_1$.

#### Thí dụ 8

Trên bảng viết ba số $\sqrt{2},\; 2,\; \dfrac{1}{\sqrt{2}}$. Mỗi lần xóa hai số $a, b$ bất kỳ và viết lại hai số $\dfrac{a + b}{\sqrt{2}}$ và $\dfrac{|a - b|}{\sqrt{2}}$, giữ nguyên số thứ ba. Chứng minh rằng không bao giờ xuất hiện đồng thời ba số $\dfrac{1}{2\sqrt{2}},\; \sqrt{2},\; 1 + \sqrt{2}$.

**Lời giải.** Đặt $x = \dfrac{a + b}{\sqrt{2}}$ và $y = \dfrac{|a - b|}{\sqrt{2}}$. Ta có:
$$x^2 + y^2 = \left(\frac{a + b}{\sqrt{2}}\right)^2 + \left(\frac{|a - b|}{\sqrt{2}}\right)^2 = \frac{a^2 + 2ab + b^2 + a^2 - 2ab + b^2}{2} = a^2 + b^2.$$
Như vậy tổng bình phương của ba số trên bảng là đại lượng bất biến, luôn bằng:
$$(\sqrt{2})^2 + 2^2 + \left(\frac{1}{\sqrt{2}}\right)^2 = 2 + 4 + \frac{1}{2} = \frac{13}{2}.$$
Mặt khác, tổng bình phương của bộ ba $\left(\dfrac{1}{2\sqrt{2}},\; \sqrt{2},\; 1 + \sqrt{2}\right)$ là $\dfrac{1}{8} + 2 + 3 + 2\sqrt{2} \neq \dfrac{13}{2}$. Vậy bộ ba này không thể xuất hiện.

#### Thí dụ 9

Trên bảng có $2020$ số tự nhiên từ $1$ đến $2020$. Mỗi lần xóa hai số $a, b$ bất kỳ rồi viết thêm số $a + b - \dfrac{1}{2}ab$, lặp lại đến khi còn đúng một số. Tìm số còn lại đó.

**Lời giải.** Giả sử các số hiện có trên bảng là $a_1, a_2, \dots, a_n$. Xét biểu thức:
$$P = |(a_1 - 2)(a_2 - 2)\cdots(a_n - 2)|.$$
Khi xóa $a, b$ và thêm $c = a + b - \dfrac{1}{2}ab$, tích $P$ mất nhân tử $|(a - 2)(b - 2)|$ và nhận nhân tử mới:
$$|c - 2| = \left|a + b - \frac{1}{2}ab - 2\right| = \frac{|(a - 2)(b - 2)|}{2}.$$
Do đó sau mỗi bước $P$ giảm đi một nửa. Nhưng ngay từ đầu trên bảng đã có số $2$, nên $P = |(1 - 2)(2 - 2)\cdots(2020 - 2)| = 0$.
Sau $2019$ bước, giá trị $P$ vẫn bằng $0$. Nếu số cuối cùng là $x$ thì $|x - 2| = 0 \implies x = 2$.

#### Thí dụ 10

Trên bảng viết các số $\dfrac{1}{2020}, \dfrac{2}{2020}, \dots, \dfrac{2019}{2020}$. Mỗi lần xóa hai số $a, b$ bất kỳ và thay bằng $a + b - 5ab$. Sau $2018$ lần biến đổi, số còn lại là bao nhiêu?

**Lời giải.** Trong dãy ban đầu có phân số $\dfrac{404}{2020} = \dfrac{1}{5}$.
Mỗi khi số $\dfrac{1}{5}$ được chọn cùng một số $b$ bất kỳ để xóa, số mới sinh ra là:
$$c = \frac{1}{5} + b - 5\cdot\frac{1}{5}b = \frac{1}{5}.$$
Vậy hễ xóa $\dfrac{1}{5}$ thì lại tạo ra đúng $\dfrac{1}{5}$. Do đó số cuối cùng còn lại trên bảng chắc chắn là $\dfrac{1}{5}$.

#### Thí dụ 11

Cho tam thức bậc hai $f(x)$. Mỗi bước được thay $f(x)$ bởi một trong hai tam thức:
$$x^2 f\!\left(1 + \frac{1}{x}\right) \qquad \text{hoặc} \qquad (x - 1)^2 f\!\left(\frac{1}{x - 1}\right).$$
Xuất phát từ $f(x) = x^2 + 4x + 3$, hỏi sau một số lần biến đổi có thể thu được $g(x) = x^2 + 10x + 9$ không?

**Lời giải.** Với $f(x) = ax^2 + bx + c$ ($a \neq 0$), ta tính:
- Phép biến đổi thứ nhất:
$$x^2 f\!\left(1 + \frac{1}{x}\right) = x^2\left[a\left(1 + \frac{1}{x}\right)^2 + b\left(1 + \frac{1}{x}\right) + c\right] = (a + b + c)x^2 + (b + 2a)x + a.$$
Biệt thức tương ứng: $\Delta_1 = (b + 2a)^2 - 4(a + b + c)a = b^2 - 4ac = \Delta$.
- Phép biến đổi thứ hai:
$$(x - 1)^2 f\!\left(\frac{1}{x - 1}\right) = (x - 1)^2\left[a\left(\frac{1}{x - 1}\right)^2 + b\cdot\frac{1}{x - 1} + c\right] = cx^2 + (b - 2c)x + (a - b + c).$$
Biệt thức tương ứng: $\Delta_2 = (b - 2c)^2 - 4c(a - b + c) = b^2 - 4ac = \Delta$.

Như vậy biệt thức $\Delta$ của tam thức bậc hai là đại lượng bất biến.
Với $f(x) = x^2 + 4x + 3$ ta có $\Delta = 4^2 - 4\cdot 3 = 4$, còn với $x^2 + 10x + 9$ ta có $\Delta = 10^2 - 4\cdot 9 = 64 \neq 4$. Do đó không thể thu được tam thức $x^2 + 10x + 9$.

#### Thí dụ 12

Trên bảng có bốn số $2; 3; 4; 5$. Mỗi lần xóa hai số $a, b$ và thay bằng hai số $a + b + \sqrt{a^2 + b^2}$ và $a + b - \sqrt{a^2 + b^2}$, giữ nguyên hai số còn lại. Hỏi sau một số lần biến đổi có thể thu được cả bốn số đều nhỏ hơn $1$ không?

**Lời giải.** Gọi bốn số hiện tại là $a, b, c, d$. Xét tổng nghịch đảo $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d}$. Ta có:
$$\frac{1}{a + b + \sqrt{a^2 + b^2}} + \frac{1}{a + b - \sqrt{a^2 + b^2}} = \frac{2(a + b)}{(a + b)^2 - (a^2 + b^2)} = \frac{2(a + b)}{2ab} = \frac{1}{a} + \frac{1}{b}.$$
Do đó tổng nghịch đảo của bốn số là bất biến. Lúc đầu:
$$\frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} < 4.$$
Nếu sau một số bước cả bốn số $x, y, z, t$ đều dương và nhỏ hơn $1$ thì $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + \dfrac{1}{t} > 4$, mâu thuẫn. Vậy không thể xảy ra.

*Nhận xét.*
- Vì $\dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dfrac{1}{5} < 2$, thậm chí không thể có hai trong bốn số nhỏ hơn $1$.
- **Cách khác:** Với mọi $a, b > 0$, ta có $a + b - \sqrt{a^2 + b^2} > 0$ nên các số luôn dương, và tổng bốn số mới bằng:
$$(a + b + \sqrt{a^2 + b^2}) + (a + b - \sqrt{a^2 + b^2}) + c + d = 2a + 2b + c + d > a + b + c + d.$$
Tổng bốn số tăng nghiêm ngặt sau mỗi bước nên luôn lớn hơn $2 + 3 + 4 + 5 = 14$; do đó không thể cả bốn số đều nhỏ hơn $1$.

#### Thí dụ 13

Trên một hòn đảo có $133$ con tắc kè màu xám, $155$ con màu nâu và $177$ con màu đỏ. Khi hai con khác màu gặp nhau, cả hai đổi sang màu thứ ba; khi hai con cùng màu gặp nhau, chúng giữ nguyên màu. Hỏi có khi nào tất cả tắc kè trên đảo cùng một màu không?

**Lời giải.** Xét số dư khi chia số tắc kè mỗi màu cho $3$. Ban đầu $(133, 155, 177)$ cho bộ số dư theo modulo $3$ là $(1, 2, 0)$.
Kiểm tra ba khả năng gặp nhau:
- Xám gặp nâu $\to (132, 154, 179) \equiv (0, 1, 2) \pmod{3}$.
- Xám gặp đỏ $\to (132, 157, 176) \equiv (0, 1, 2) \pmod{3}$.
- Nâu gặp đỏ $\to (135, 154, 176) \equiv (0, 1, 2) \pmod{3}$.

Tổng quát, mỗi lần gặp nhau khác màu, hai số giảm $1$ và một số tăng $2$, tức cả ba số đều thay đổi đồng dư theo $-1 \pmod 3$. Vì ban đầu ba số dư đôi một khác nhau $\{0, 1, 2\}$, nên sau mọi bước ba số dư vẫn luôn đôi một khác nhau.
Tổng số tắc kè là $133 + 155 + 177 = 465 \vdots 3$. Nếu tất cả cùng một màu thì bộ số dư phải là $(0, 0, 0)$, vô lý. Vậy điều đó không thể xảy ra.

#### Thí dụ 14

Có $2021$ đồng xu hai mặt (xanh và đỏ), ban đầu tất cả đều ngửa mặt xanh. Mỗi bước chọn $4$ đồng xu bất kỳ rồi lật mặt cả $4$ đồng xu đó. Hỏi sau hữu hạn bước có thể làm cho cả $2021$ đồng xu đều ngửa mặt đỏ không?

**Lời giải.** Gán số $-1$ cho đồng xu ngửa mặt xanh và $+1$ cho đồng xu ngửa mặt đỏ. Mỗi bước lật $4$ đồng xu tương ứng với việc đổi dấu $4$ số $a, b, c, d$ thành $-a, -b, -c, -d$.
Vì $(-a)(-b)(-c)(-d) = abcd$, tích của tất cả $2021$ số là bất biến.
Ban đầu có $2021$ số $-1$ nên tích bằng $(-1)^{2021} = -1$. Nếu tất cả đều ngửa mặt đỏ thì tích phải bằng $+1$, mâu thuẫn. Do đó không thể thực hiện được.

#### Thí dụ 15

Xác định các số nguyên dương $m, n$ sao cho bảng chữ nhật $m \times n$ lát kín được bằng các quân hình chữ L gồm $4$ ô vuông như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-01-l-tile.svg' | relative_url }}" alt="Quân hình chữ L gồm 4 ô vuông và cách lát bảng 2x4">
  <figcaption>Quân hình chữ L (4 ô vuông) và cách lát bảng $2 \times 4$ bằng hai quân hình chữ L.</figcaption>
</figure>

**Lời giải.** Không mất tính tổng quát, giả sử $m \le n$. Để lát được bằng quân chữ L, cần $m \ge 2$ và $n \ge 3$. Gọi $a$ là số quân chữ L dùng để lát bảng; vì mỗi quân gồm $4$ ô nên $mn = 4a$. Từ $m \ge 2, n \ge 3$ suy ra $mn \ge 6 \implies a \ge 2$.
- Với $a = 2$: bảng $2 \times 4$ lát được bằng $2$ quân chữ L (hình vẽ).
- Với $a = 3$: hai bảng $2 \times 6$ và $3 \times 4$ đều dễ kiểm tra là không lát được.

Ta chứng minh $a$ bắt buộc phải chẵn. Vì $mn = 4a$ chẵn nên ít nhất một cạnh chẵn; giả sử $m$ chẵn. Tô màu xen kẽ các hàng: hàng lẻ màu đen, hàng chẵn màu trắng. Khi đó số ô đen bằng số ô trắng và bằng $2a$.
Mỗi quân chữ L phủ hoặc $3$ ô đen và $1$ ô trắng, hoặc $1$ ô đen và $3$ ô trắng. Giả sử có $x$ quân loại thứ nhất và $y$ quân loại thứ hai, ta có hệ:
$$\begin{cases} x + y = a \\ 3x + y = x + 3y = 2a \end{cases} \implies \begin{cases} x = y \\ a = 2x. \end{cases}$$
Suy ra $a$ chẵn, hay $mn \vdots 8$.
Ngược lại, nếu $mn \vdots 8$ (với $m \ge 2, n \ge 3$):
- Nếu $m$ chẵn và $n \vdots 4$ (hoặc ngược lại): chia bảng thành các hình chữ nhật $2 \times 4$, mỗi hình lát được bằng $2$ quân chữ L.
- Nếu $m$ lẻ (nên $m \ge 3$) và $n \vdots 8$: viết $m = 2k + 3$ ($k \ge 0$), chia bảng thành các bảng $2 \times 4$ và một bảng $3 \times 8$ (bảng $3 \times 8$ lát được bằng $6$ quân chữ L).

Vậy điều kiện cần và đủ là $m \ge 2, n \ge 3$ (hoặc $m \ge 3, n \ge 2$) và $mn \vdots 8$.

#### Thí dụ 16

Có $2n$ đại sứ dự tiệc, mỗi người có nhiều nhất $n - 1$ kẻ thù. Chứng minh rằng có thể xếp họ ngồi quanh một bàn tròn sao cho không ai ngồi cạnh kẻ thù của mình.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-01-round-table.svg' | relative_url }}" alt="Đảo cung trên bàn tròn để giảm số cặp kẻ thù ngồi cạnh nhau">
  <figcaption>Minh họa thao tác đảo hai đầu mút cung $BA'$ trên bàn tròn.</figcaption>
</figure>

**Lời giải.** Xếp tùy ý $2n$ đại sứ quanh bàn tròn và gọi $m$ là số cặp kẻ thù ngồi cạnh nhau. Nếu $m = 0$ thì xong.
Nếu $m > 0$, chọn một cặp kẻ thù $(A, B)$ ngồi cạnh nhau với $B$ ở ngay bên phải $A$ (Hình 1). Xét theo chiều kim đồng hồ từ $A$: vì $A$ có nhiều nhất $n - 1$ kẻ thù nên $A$ có ít nhất $n$ người bạn; ứng với mỗi người bạn $A'$ của $A$ có một chỗ ngồi $B'$ ở ngay bên phải $A'$. Có ít nhất $n$ vị trí $B'$ như vậy, trong khi $B$ chỉ có tối đa $n - 1$ kẻ thù, nên tồn tại người bạn $A'$ của $A$ sao cho người $B'$ ngồi ngay bên phải $A'$ là bạn của $B$.
Khi đảo ngược thứ tự toàn bộ cung từ $B$ đến $A'$ (Hình 2), hai cặp kề nhau cũ $(A, B)$ và $(A', B')$ được thay bằng hai cặp thân thiện $(A, A')$ và $(B, B')$, các cặp kề nhau khác giữ nguyên. Do đó $m$ giảm ít nhất $1$.
Vì $m$ là số nguyên không âm, quá trình này phải dừng sau hữu hạn bước tại $m = 0$, cho ta cách xếp thỏa mãn.

#### Thí dụ 17

Trên bảng $4 \times 4$, mỗi ô ghi dấu $+$ hoặc $-$. Mỗi bước được phép đổi dấu tất cả các ô trên cùng một hàng hoặc cùng một cột. Thực hiện cho đến khi số dấu $-$ không thể giảm thêm được nữa; giá trị nhỏ nhất đó gọi là *số đặc trưng* của bảng. Hỏi số đặc trưng có thể nhận những giá trị nào?

**Lời giải.** Gọi $T_2$ là bảng cực tiểu thu được từ $T_1$ (không thể giảm thêm số dấu $-$).
- Trước hết, mỗi hàng và mỗi cột của $T_2$ chứa không quá $2$ dấu $-$ (nếu có $\ge 3$ dấu $-$ thì đổi dấu hàng/cột đó sẽ giảm số dấu $-$).
- Ta chứng minh $T_2$ có không quá $4$ dấu $-$. Giả sử $T_2$ có $\ge 5$ dấu $-$. Khi đó tồn tại một hàng (hoặc cột) $A$ chứa đúng $2$ dấu $-$, nằm ở hai cột $P$ và $Q$. Nếu cần, đổi dấu hàng $A$ (không làm tăng tổng số dấu $-$) để chuyển hai dấu $-$ sang hai cột còn lại; xét dấu $-$ thứ năm ở một hàng $B \neq A$, khi phối hợp đổi dấu hàng $A$ hoặc cột $P, Q$ sẽ tạo ra một hàng có $3$ dấu $-$, mâu thuẫn tính cực tiểu của $T_2$.
- Mặt khác, các bảng có đúng $0, 1, 2, 3, 4$ dấu $-$ nằm trên đường chéo chính (các ô còn lại đều là $+$) đều là bảng cực tiểu. Thật vậy, kết quả biến đổi chỉ phụ thuộc tính chẵn lẻ của số lần đổi dấu mỗi hàng $a_i \in \{0, 1\}$ và mỗi cột $b_j \in \{0, 1\}$ (vì đổi dấu hai lần triệt tiêu nhau). Kiểm tra trực tiếp theo tính chẵn lẻ cho thấy không cách chọn $(a_i, b_j)$ nào giảm được số dấu $-$ của các bảng đường chéo này.

Vậy số đặc trưng của bảng có thể nhận các giá trị $0, 1, 2, 3, 4$ (với bảng có dấu $-$ thì là $1, 2, 3, 4$).

#### Thí dụ 18

Cho bảng $n \times n$ với $n$ lẻ, mỗi ô điền $+1$ hoặc $-1$. Gọi $a_i$ là tích các số ở hàng $i$ và $b_j$ là tích các số ở cột $j$ ($1 \le i, j \le n$). Chứng minh rằng:
$$a_1 + a_2 + \dots + a_n + b_1 + b_2 + \dots + b_n \neq 0.$$

**Lời giải.** Khi đổi dấu một ô ở giao của hàng $p$ và cột $q$, chỉ có $a_p$ và $b_q$ đổi dấu, các tích khác giữ nguyên. Xét bảng thay đổi của $a_p + b_q$:

| Giá trị | Trước | Sau | Trước | Sau | Trước | Sau | Trước | Sau |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $a_p$ | $-1$ | $+1$ | $-1$ | $+1$ | $+1$ | $-1$ | $+1$ | $-1$ |
| $b_q$ | $-1$ | $+1$ | $+1$ | $-1$ | $-1$ | $+1$ | $+1$ | $-1$ |
| $a_p + b_q$ | $-2$ | $+2$ | $0$ | $0$ | $0$ | $0$ | $+2$ | $-2$ |

Ta thấy tổng $S = a_1 + \dots + a_n + b_1 + \dots + b_n$ luôn thay đổi một bội của $4$ sau mỗi lần đổi dấu một ô.
Xét bảng ban đầu gồm toàn số $+1$: khi đó $S = 2n$. Vì $n$ lẻ nên $2n \equiv 2 \pmod{4}$ (không chia hết cho $4$). Mọi bảng bất kỳ đều thu được từ bảng toàn $+1$ bằng một số lần đổi dấu từng ô, nên $S \equiv 2 \pmod{4}$, suy ra $S \neq 0$.

#### Thí dụ 19

Có ba đống sỏi gồm $51, 49, 5$ viên. Mỗi bước được chọn một trong hai thao tác: (i) gộp hai đống bất kỳ thành một đống; (ii) chia một đống có số sỏi chẵn thành hai đống bằng nhau. Hỏi có thể tách thành $105$ đống mà mỗi đống có đúng $1$ viên không?

**Lời giải.** Vì $51, 49, 5$ đều lẻ nên bước đầu tiên bắt buộc phải gộp hai đống. Xét ba khả năng:
- **Trường hợp 1:** Gộp $5$ và $49$ thành $54$. Hai đống hiện có là $54$ và $51$, đều chia hết cho $3$. Mọi phép gộp hai bội của $3$ hay chia đôi một bội chẵn của $3$ đều tạo ra các đống có số sỏi chia hết cho $3$ (bất biến chia hết cho $3$). Do đó số viên ở mỗi đống luôn chia hết cho $3$ (tối đa chia được $35$ đống, mỗi đống $3$ viên).
- **Trường hợp 2:** Gộp $5$ và $51$ thành $56$. Hai đống hiện có là $49$ và $56$, đều chia hết cho $7$. Tương tự, số sỏi ở mỗi đống luôn là bội của $7$ (tối đa $15$ đống, mỗi đống $7$ viên).
- **Trường hợp 3:** Gộp $51$ và $49$ thành $100$. Hai đống hiện có là $100$ và $5$, đều chia hết cho $5$. Tương tự, số sỏi ở mỗi đống luôn là bội của $5$ (tối đa $21$ đống, mỗi đống $5$ viên).

Trong cả ba trường hợp đều không thể tách thành $105$ đống $1$ viên.

#### Thí dụ 20

Trên bàn cờ $8 \times 8$ có $32$ quân trắng và $32$ quân đen (mỗi ô $1$ quân). Mỗi bước đổi toàn bộ quân đen thành trắng và ngược lại trên một hàng hoặc một cột. Hỏi sau hữu hạn bước có thể còn lại đúng $1$ quân đen không?

**Lời giải.** Giả sử trên hàng (hoặc cột) được chọn có $k$ quân đen và $8 - k$ quân trắng. Sau khi đảo màu, số quân đen trên bảng thay đổi một lượng:
$$(8 - k) - k = 8 - 2k,$$
luôn là một số chẵn. Vì lúc đầu có $32$ quân đen (chẵn), nên sau mọi bước số quân đen trên bàn cờ luôn chẵn. Do đó không thể còn lại đúng $1$ quân đen.

### Bài tập tự luyện

**Bài 1.** Trên bảng ghi một số nguyên dương có từ hai chữ số trở lên. Mỗi bước xóa chữ số hàng đơn vị rồi cộng $7$ lần chữ số vừa xóa vào số còn lại. Ban đầu trên bảng ghi $6^{100}$; hỏi sau một số bước có thể thu được $100^6$ không? Tại sao?

**Bài 2.** Cho $n$ lẻ. Ban đầu viết các số từ $1$ đến $2n$ trên bảng. Mỗi lần xóa hai số $a, b$ bất kỳ và thay bằng $|a - b|$. Chứng minh rằng số cuối cùng còn lại là số lẻ.

**Bài 3.** Có $2010$ viên sỏi. Hai người chơi luân phiên bốc sỏi; mỗi lượt được bốc một lũy thừa tùy ý của $2$ ($1, 2, 4, \dots$). Ai bốc viên cuối cùng thì thắng. Với chiến thuật tối ưu của cả hai, ai là người thắng cuộc?

**Bài 4.** Có $2010$ viên sỏi trong hộp. Hai người luân phiên bốc, mỗi lượt ít nhất $11$ viên và nhiều nhất $20$ viên. Ai bốc viên cuối cùng thì thua. Tìm chiến thuật để người đi trước chắc chắn thắng.

**Bài 5.** Cho bảng $3 \times 3$ chứa các số như Hình a. Thuật toán $T$ cho phép chọn $2$ ô kề nhau và cộng cả hai số đó với cùng một số nguyên. Hỏi sau một số lần thực hiện $T$, bảng Hình a có thể biến thành bảng Hình b không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-01-bai5-grid.svg' | relative_url }}" alt="Bảng số Hình a và Hình b của Bài 5">
  <figcaption>Hình a và Hình b (Bài 5).</figcaption>
</figure>

**Bài 6.** Trên bàn cờ quốc tế $8 \times 8$, hỏi quân mã có thể xuất phát từ ô dưới cùng bên trái, đi qua mỗi ô đúng một lần và kết thúc tại ô trên cùng bên phải hay không?

**Bài 7.** Các số $a_1, a_2, \dots, a_n \in \{-1, 1\}$ thỏa mãn:
$$S = a_1a_2a_3a_4 + a_2a_3a_4a_5 + \dots + a_na_1a_2a_3 = 0.$$
Chứng minh rằng $n$ chia hết cho $4$.

**Bài 8.** Cho $2011$ điểm trên mặt phẳng sao cho không có $3$ điểm nào thẳng hàng. Xét tất cả các đoạn thẳng nối từng cặp điểm. Một đường thẳng $d$ không đi qua điểm nào trong $2011$ điểm ấy; chứng minh rằng số đoạn thẳng bị $d$ cắt là một số chẵn.

**Bài 9.** Cho số nguyên dương $n$ lẻ. Điền $+1$ hoặc $-1$ vào mỗi ô của bảng $n \times n$. Gọi $a_k$ là tích các số trên hàng $k$ và $b_k$ là tích các số trên cột $k$. Chứng minh rằng luôn có $a_1 + a_2 + \dots + a_n + b_1 + b_2 + \dots + b_n \neq 0$.

**Bài 10.** Định nghĩa *viên gạch hình móc câu* là hình gồm $6$ ô vuông đơn vị như hình vẽ (cho phép lật và xoay). Xác định tất cả các hình chữ nhật $m \times n$ ($m, n \in \mathbb{N}^*$) có thể lát kín bằng các viên gạch hình móc câu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-01-bai10-hook.svg' | relative_url }}" alt="Viên gạch hình móc câu gồm 6 ô vuông">
  <figcaption>Viên gạch hình móc câu gồm 6 ô vuông đơn vị (Bài 10).</figcaption>
</figure>

**Bài 11.** Trên bảng viết $100$ số $1$ và $10$ số $2$. Mỗi lần xóa hai số bất kỳ và viết tích của chúng. Khi chỉ còn đúng một số trên bảng thì số đó là bao nhiêu? Tại sao?

**Bài 12.** Trên bảng viết các số tự nhiên liên tiếp từ $1$ đến $100$. Mỗi lần xóa hai số bất kỳ và viết tổng lập phương của chúng. Hỏi số cuối cùng còn lại có thể là $98754321^{2016}$ hay không? Tại sao?

**Bài 13.** Trên một hòn đảo có $133$ con thằn lằn xám, $155$ con nâu và $177$ con đỏ. Hai con khác màu gặp nhau thì cùng đổi sang màu thứ ba; hai con cùng màu gặp nhau thì giữ nguyên màu. Hỏi có khi nào tất cả thằn lằn trên đảo có cùng một màu không?
