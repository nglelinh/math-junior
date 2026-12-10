---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/105 – Bài 10/105)"
slug: "03-giai-bai-ky-truoc-105"
section: "Giải bài kỳ trước"
category: "Giải bài kỳ trước"
author: "Ban Biên tập & Bạn đọc"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/108/03-giai-bai-ky-truoc-105/
prev_url: /thtt/108/02-tiep-tuc-suy-luan-tren-ban-co/
next_url: /thtt/108/04-de-ra-ky-nay-108/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 108, tr. 6)</figcaption>
</figure>

## Bài 1/105

**Đề bài.** Chứng minh rằng với mọi giá trị nguyên của $x$ thì biểu thức

$$f(x) = 1964\frac{x^3}{3} + 1979\frac{x^2}{2} + 5\frac{x}{6}$$

có giá trị nguyên.

*Lời giải.* Ta chứng minh mệnh đề tổng quát:

Điều kiện cần và đủ để hàm số $f(x) = ax^3 + bx^2 + cx$ có giá trị nguyên với mọi $x$ nguyên là các số $6a$, $2b$, $a + b + c$ là các số nguyên.

Thật vậy:

$$f(x) = 6a\frac{(x - 1)x(x + 1)}{6} + 2b\frac{x(x - 1)}{2} + (a + b + c)x.$$

- Với mọi $x$ nguyên thì $(x - 1)x(x + 1)$ luôn chia hết cho $6$ và $x(x - 1)$ luôn chia hết cho $2$. Do đó để $f(x)$ nguyên chỉ cần $6a$, $2b$, $a + b + c$ là các số nguyên.
- Ngược lại cho $x$ lần lượt các giá trị nguyên $1$, $-1$, $2$ ta được các số nguyên:

$$a + b + c, \qquad -a + b - c, \qquad 8a + 4b + 2c.$$

Do đó:
- $a + b + c$ là số nguyên;
- $2b = (a + b + c) + (-a + b - c)$ là số nguyên;
- $6a = (8a + 4b + 2c) + 2(-a + b - c) - 3 \cdot 2b$ là số nguyên.

Áp dụng mệnh đề vào bài toán:
- $a = 1964/3 \implies 6a = 3928$ nguyên,
- $b = 1979/2 \implies 2b = 1979$ nguyên,
- $c = 5/6 \implies a + b + c = 1964/3 + 1979/2 + 5/6 = 9870/6 = 1645$ nguyên.

Vậy $f(x)$ có giá trị nguyên với mọi $x$ nguyên.

Nhiều bạn đã giải bài toán bằng cách chứng minh trực tiếp, chẳng hạn chứng minh như sau:

$$f(x) = 1964\frac{x^3}{3} + 1979\frac{x^2}{2} + 5\frac{x}{6} = 654x^3 + 989x^2 + \frac{2x^3}{3} + \frac{x^2}{2} + \frac{5x}{6}.$$

Chỉ cần chứng minh $g(x) = \dfrac{2x^3}{3} + \dfrac{x^2}{2} + \dfrac{5x}{6}$ có giá trị nguyên với mọi $x$ nguyên:

$$g(x) = \frac{4x^3 + 3x^2 + 5x}{6} = \frac{(x^3 - x) + (3x^3 + 3x^2) + 6x}{6} = \frac{x(x - 1)(x + 1) + 3x^2(x + 1) + 6x}{6}.$$

Các số hạng của tử số đều chia hết cho $6$ nên $g(x)$ nguyên (đpcm).

## Bài 2/105

**Đề bài.** Từ điểm $P$ di động trên cạnh $BC$ của một tam giác cân $ABC$ người ta kẻ các đường song song với các cạnh kia, cắt $AB$ tại $Q$, $AC$ tại $R$. Tìm quỹ tích các điểm $D$ đối xứng với $P$ qua $QR$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/figures/fig-03-bai2-h1.svg' | relative_url }}" alt="Hình minh họa Bài 2/105: Điểm D đối xứng với P qua QR nằm trên cung BAC đường tròn ngoại tiếp tam giác cân ABC">
  <figcaption>Hình minh họa Bài 2/105</figcaption>
</figure>

*Lời giải.* Phần đảo chứng minh không khó khăn. Phần thuận có nhiều cách chứng minh, xin trình bày một cách đơn giản:

Các tam giác $QDP$, $QBP$ cân nên $D, B, P$ nằm trên đường tròn tâm $Q$. Tương tự ta cũng có $D, P, C$ nằm trên đường tròn tâm $R$. Vì góc ở tâm gấp đôi góc nội tiếp chắn cùng một cung nên:

$$\begin{aligned}
\widehat{BDP} &= \frac{\widehat{BQP}}{2} = \frac{A}{2}, \\
\widehat{PDC} &= \frac{\widehat{PRC}}{2} = \frac{A}{2}, \\
\widehat{BDC} &= \widehat{BDP} + \widehat{PDC} = A,
\end{aligned}$$

nghĩa là $D$ nhìn $BC$ dưới một góc bằng $A$ không đổi. $D$ khác phía với $P$ tức cùng phía với $A$ đối với $QR$, do đó $D$ cùng phía với $A$ đối với $BC$.

Vậy $D$ nằm trên cung $BAC$ của đường tròn ngoại tiếp tam giác $ABC$.

## Bài 3/105

**Đề bài.** Cho các số $x_1, x_2, \dots, x_n$ thỏa mãn điều kiện $x_i \ge 1$ ($i = 1, 2, \dots, n$). Chứng minh bất đẳng thức:

$$2^{n-1} \ge \frac{(1 + x_1)(1 + x_2)\dots(1 + x_n)}{1 + x_1 x_2 \dots x_n}.$$

*Lời giải.* Đặt $x_i = 1 + \delta_i$ ($i = 1, 2, \dots, n$). Theo giả thiết $x_i \ge 1$ nên $\delta_i \ge 0$. Ta có:

$$\begin{aligned}
(1 + x_1)(1 + x_2)\dots(1 + x_n) &= (2 + \delta_1)(2 + \delta_2)\dots(2 + \delta_n) \\
&= 2^n + 2^{n-1}(\delta_1 + \delta_2 + \dots + \delta_n) \\
&\quad + 2^{n-2}(\delta_1 \delta_2 + \dots + \delta_{n-1}\delta_n) + \dots + \delta_1 \delta_2 \dots \delta_n \\
&\le 2^{n-1}\bigl[2 + (\delta_1 + \dots + \delta_n) \\
&\quad + (\delta_1 \delta_2 + \dots + \delta_{n-1}\delta_n) + \dots + \delta_1 \dots \delta_n\bigr] \\
&= 2^{n-1}\bigl[1 + (1 + \delta_1)\dots(1 + \delta_n)\bigr] \\
&= 2^{n-1}(1 + x_1 x_2 \dots x_n).
\end{aligned}$$

Từ đó suy ra điều phải chứng minh.

## Bài 4/105

**Đề bài.** Cho những số tự nhiên $n$ và $m$ ($n \ge 2$, $m \ge 2$). Hãy tìm tất cả các nghiệm nguyên của phương trình:

$$\underbrace{\sqrt[n]{x + \sqrt[n]{x + \dots + \sqrt[n]{x}}}}_{m\text{ căn}} = y.$$

*Lời giải (của nhiều bạn).* Trước hết ta có nhận xét là nếu phương trình có nghiệm âm $(x, y)$ ($n$ lẻ) thì $(-x, -y)$ sẽ là nghiệm dương của phương trình.

Dễ thấy rằng $x = 0$, $y = 0$ là một nghiệm của phương trình đã cho. Giả sử phương trình có nghiệm nguyên $x > 0$, $y > 0$. Rõ ràng $x < y$. Bằng cách lũy thừa bậc $n$ hai vế ta được:

$$\underbrace{\sqrt[n]{x + \dots + \sqrt[n]{x}}}_{m - 1} = y^n - x;$$

do $x, y$ nguyên dương nên hai vế nguyên dương. Tiếp tục lập luận như thế ta thấy

$$\sqrt[n]{x + \sqrt[n]{x}} \quad \text{và} \quad \sqrt[n]{x}$$

là hai số nguyên dương. Đặt

$$a = \sqrt[n]{x}, \qquad b = \sqrt[n]{x + \sqrt[n]{x}},$$

ta có $b^n = a^n + a$.

Mặt khác do $n \ge 2$ nên ta có

$$(a + 1)^n > a^n + a > a^n \quad \text{hay} \quad a + 1 > b = \sqrt[n]{a^n + a} > a.$$

Điều này không thể xảy ra với $a, b$ là các số nguyên dương. Vậy phương trình không có nghiệm nguyên dương.

Từ nhận xét đầu tiên suy ra phương trình cũng không thể có nghiệm nguyên âm.

Tóm lại phương trình chỉ có một cặp nghiệm duy nhất là $x = 0$, $y = 0$.

*T.T.*

## Bài 5/105

**Đề bài.** Giải phương trình:

$$\log_3(x^2 - 3x - 13) = \log_2 x.$$

*Lời giải của Phạm Đức Trung (10D Nguyễn Khuyến, Hà Nam Ninh), Trần Hữu Minh (10E Nam Lý, Lý Nhân), Trương Quang Viêm (Lý Nhân, Hà Nam Ninh), Đặng Đức Trọng (9P Bùi Hữu Nghĩa, T.P. Hồ Chí Minh), Vũ Mạnh Hùng (475 Lý Thái Tổ, T.P. Hồ Chí Minh):*

Điều kiện phương trình phải thỏa mãn:

$$\begin{cases}
x^2 - 3x - 13 > 0, \\
x > 0
\end{cases} \iff x > \frac{3 + \sqrt{61}}{2}.$$

Đặt $\log_2 x = 3y \iff x = 2^{3y}$, phương trình trở thành:

$$\begin{aligned}
&\log_3\left(2^{6y} - 3 \cdot 2^{3y} - 13\right) = 3y \\
&\iff 3^{3y} = 2^{6y} - 3 \cdot 2^{3y} - 13 \\
&\iff \left(\frac{27}{64}\right)^y + 3\left(\frac{8}{64}\right)^y + 13\left(\frac{1}{64}\right)^y = 1.
\end{aligned}$$

Dễ thấy phương trình có nghiệm $y = 1$. Đó là nghiệm duy nhất vì các hàm số mũ ở vế trái đều nghịch biến.

Vậy phương trình có nghiệm duy nhất:

$$x = 2^3 = 8.$$

Hai bạn *Ngô Duy Ninh* (12C Quang Trung, Qui Nhơn) và *Nguyễn Đình Khiển* (10G Nam Đông Quan, Thái Bình) đặt $\log_2 x = 3 + y$ và đa số các bạn khác đặt $\log_2 x = y$, giải tương tự như cách giải trên.

## Bài 6/105

**Đề bài.** Giải phương trình:

$$\log_2(x^2 + |x| - 1) = \sqrt{1 - x^2}.$$

*Lời giải (của bạn Ngô Duy Ninh – lớp 12C trường cấp 3 Quang Trung, Trần Khắc Châu – lớp 12C trường cấp 3 Trần Quốc Tuấn, thành phố Hồ Chí Minh; Đỗ Đức Môn – 9E Hùng Vương, Vĩnh Phú và nhiều bạn khác):*

Phương trình chỉ có nghĩa khi

$$1 - x^2 \ge 0 \quad \text{hay} \quad |x| \le 1 \quad \text{và} \quad x^2 + |x| - 1 > 0.$$

Từ đây suy ra:

$$0 < x^2 + |x| - 1 \le 1 + 1 - 1 = 1.$$

Do đó $\log_2(x^2 + |x| - 1) \le \log_2 1 = 0$, mặt khác $\sqrt{1 - x^2} \ge 0$ nên phương trình chỉ có nghiệm khi và chỉ khi $\log_2(x^2 + |x| - 1) = \sqrt{1 - x^2} = 0$, nghĩa là $1 - x^2 = 0$ và $x^2 + |x| - 1 = 1$. Khi đó $|x| = 1$ hay $x = \pm 1$.

Thử lại, ta thấy $x = \pm 1$ nghiệm đúng phương trình đã cho. Vậy nghiệm của phương trình là $x = \pm 1$.

*T.T.*

## Bài 7/105

**Đề bài.** Gọi $A = x - 2y + 3z$. Hãy tìm giá trị nhỏ nhất của $A$ với $x, y, z$ là những số tự nhiên thỏa mãn đẳng thức:

$$12x^2 + 11y^2 + 34z^2 - 4xy - 8xz - 36yz + 16x + 8y - 24z + 7 = 0.$$

*Lời giải.* Đẳng thức đã cho có thể viết lại thành:

$$(4x^2 + 9y^2 + 16z^2 - 12xy + 16xz - 24yz) + 2(4x^2 + y^2 + 9z^2 + 4 + 4xy - 12xz - 6yz + 8x + 4y - 12z) = 1,$$

hay gọn hơn:

$$(2x - 3y + 4z)^2 + 2(-2x - y + 3z - 2)^2 = 1.$$

Vì $x, y, z$ là những số nguyên dương nên để có đẳng thức trên thì phải có:

$$\text{I}\;\begin{cases}
2x - 3y + 4z = 1, \\
-2x - y + 3z = 2
\end{cases} \qquad \text{hoặc} \qquad \text{II}\;\begin{cases}
2x - 3y + 4z = -1, \\
-2x - y + 3z = 2.
\end{cases}$$

**a) Giải hệ I:** Giải $y$ và $z$ theo $x$ ta được $y = \dfrac{14}{5}x + 1$, $z = \dfrac{8}{5}x + 1$. Do đó:

$$A = x - 2\left(\frac{14}{5}x + 1\right) + 3\left(\frac{8}{5}x + 1\right) = \frac{x}{5} + 1.$$

Từ đây cho thấy rằng trong trường hợp này $A$ sẽ đạt giá trị nhỏ nhất khi $x$ là số tự nhiên nhỏ nhất sao cho $y$ và $z$ cũng là số tự nhiên (do đó $A$ sẽ là số nguyên), nghĩa là khi $x = 5$, lúc đó $y = 15$, $z = 9$ và giá trị nhỏ nhất của $A$ là $2$.

**b) Giải hệ II:** Giải $y$ và $z$ theo $x$ ta được $y = (14x + 11)/5$, $z = (8x + 7)/5$. Do đó $A = x - 2(14x + 11)/5 + 3(8x + 7)/5 = (x - 1)/5$. Dễ thấy rằng trong trường hợp này $A$ đạt giá trị nhỏ nhất khi $x = 1$, $y = 5$, $z = 3$ và $A = 0$.

Tóm lại, giá trị nhỏ nhất của $A$ là bằng $0$ ứng với $x = 1$, $y = 5$ và $z = 3$.

Các bạn *Ngô Hữu Liêm* (lớp 12 trường Bùi Thị Xuân, thành phố Hồ Chí Minh), *Đoàn Quyết Thắng* (3E khoa Toán Đại học Sư phạm Hà Nội I) và *Nguyễn Văn Tiện* (Yên Phong, Hà Bắc) đã có những lời giải đúng.

*T.T.*

## Bài 8/105

**Đề bài.** Tìm tất cả các số tự nhiên $m$ sao cho với mọi số tự nhiên $n$ ở trong khoảng $1 < n \le [m/2]$ thì phân số $(m - n)/n$ không phải tối giản.

*Lời giải của Nguyễn Đăng Quang (lớp 9 chuyên toán Đại học Tổng hợp Hà Nội) và nhiều bạn khác:*

**1. Nếu $m$ lẻ:** Giả sử $m = 2l + 1$ thì theo đầu bài ta có $1 < n \le l$. Trong trường hợp này ta thấy ngay rằng khi $n = l$ thì phân số $(m - n)/n = (l + 1)/l$ là phân số tối giản. Vậy không tồn tại các số $m$ lẻ thỏa mãn điều kiện của đầu bài.

**2. Nếu $m$ chẵn:** Giả sử $m = 2l$ và $1 < n \le l$. Nếu có số $m$ nào đấy thỏa mãn điều kiện đầu bài thì tất cả các phân số sau

$$\frac{l}{l}, \quad \frac{l+1}{l-1}, \quad \frac{l+2}{l-2}, \quad \dots, \quad \frac{m-2}{2}$$

đều phải không tối giản. Nhưng $\dfrac{l+1}{l-1}$ không tối giản có nghĩa là $(l+1, l-1) = d > 1$ và $(l+1) - (l-1) = 2 \;\vdots\; d$.

Vậy $d = 2$ và ta thấy

$$l \text{ là số lẻ.} \tag{1}$$

Mặt khác $\dfrac{l+2}{l-2}$ không tối giản có nghĩa là $(l+2, l-2) = q > 1$ và $(l+2) - (l-2) = 4 \;\vdots\; q$. Vậy $q \;\vdots\; 2$ và như thế $l + 2 \;\vdots\; 2$, tức

$$l \text{ là số chẵn.} \tag{2}$$

$(1)$ và $(2)$ mâu thuẫn. Mâu thuẫn này chỉ được loại bỏ khi không tồn tại các phân số nằm giữa $l/l$ và $\dfrac{m-2}{2}$. Vậy nếu $m$ thỏa mãn điều kiện của đầu bài thì $m$ phải thỏa mãn:

- hoặc $l + 1 = m - 2$, tức $m = 6$,
- hoặc $l = m - 2$, tức $m = 4$.

Tóm lại các số $m$ thỏa mãn điều kiện của đầu bài là các số $m = 4$ và $m = 6$.

*L.H.*

## Bài 9/105

**Đề bài.** Cho đẳng thức

$$[x]^2 - x[x] + x^5 + x = 2x^3 + (x^2 - 1)^2 [x] + \{x\}$$

trong đó $[x]$: phần nguyên của $x$, $\{x\}$: phần lẻ của $x$.

Tìm tất cả những giá trị thực của $x$ thỏa mãn đẳng thức trên.

*Lời giải của bạn Dương Đức Long (9E Hùng Vương, Vĩnh Phú):*

Đẳng thức ở đầu bài tương đương với:

$$\begin{aligned}
&x(x^4 - 2x^2 + 1) - (x^2 - 1)^2 [x] - [x](x - [x]) - \{x\} = 0 \\
&\iff (x^4 - 2x^2 + 1)(x - [x]) - [x](x - [x]) - \{x\} = 0 \\
&\iff \{x\}(x^4 - 2x^2 - [x]) = 0.
\end{aligned}$$

Vậy có các trường hợp sau:

**a)** $\{x\} = 0$ tức $x$ nguyên.

**b)** $x^4 - 2x^2 - [x] = 0$. Khi đó

$$x^4 - 2x^2 + 1 = 1 + [x],$$

tức $1 + [x] \ge 0$ hay $[x] \ge -1$.

- Với $[x] = -1$ thì $x^4 - 2x^2 + 1 = 0$, ta có $x = -1$ (loại $x = 1$).
- Với $[x] = 0$ thì $x^4 - 2x^2 = 0$, ta có $x = 0$ (loại $x = \pm \sqrt{2}$).
- Với $[x] = 1$ thì $x^4 - 2x^2 - 1 = 0$, ta có $x = \sqrt{1 + \sqrt{2}}$ (loại $-\sqrt{1 + \sqrt{2}}$).
- Với $[x] = m \ge 2$: khi đó $x^2 \ge 4$ hay $x^4 \ge 4x^2$. Như thế $x^4 - 2x^2 - [x] \ge 4x^2 - 2x^2 - [x] > x^2 + x - [x] > 0$, tức không thỏa mãn trường hợp b).

Tóm lại nghiệm của bài toán là $x$ nguyên và $x = \sqrt{1 + \sqrt{2}}$.

*L.H.*

## Bài 10/105

**Đề bài.** Cho $f(x) = ax^2 + bx + c$ $(*)$; $x_1, x_2$ là hai số khác nhau và khác không, thỏa mãn $f(x_1) = f(x_2) = m$ và

$$m(x_1 + x_2 - 1) + c(x_1 - 1)(x_2 - 1) = 0. \tag{1}$$

Chứng minh rằng $f(x)$ có ít nhất một nghiệm tự nhiên. Tìm nghiệm đó.

*Lời giải.* Nhiều bạn đã giải theo cách sau:

Theo giả thiết $f(x_1) = f(x_2) = m$ nên $x_1, x_2$ cũng là nghiệm của phương trình $f(x) - m = 0$. Phương trình có hai nghiệm nên $a \ne 0$ và theo định lý Vi-ét ta có:

$$x_1 + x_2 = -\frac{b}{a}, \qquad x_1 x_2 = \frac{c - m}{a}.$$

Thay các kết quả này vào $(1)$ ta được:

$$m\left(-\frac{b}{a} - 1\right) + c\left(\frac{c - m}{a} + 1 + \frac{b}{a}\right) = 0 \iff (a + b + c)\frac{c - m}{a} = 0.$$

Do $x_1$ và $x_2 \ne 0$ nên $c - m \ne 0$.

Vậy $a + b + c = 0$, suy ra $f(x)$ có ít nhất một nghiệm số tự nhiên và nghiệm đó chính bằng $1$.

*Nhận xét:* Cũng có bạn ngược lại đã từ kết quả của Vi-ét suy ra hệ số $a, b$ rồi thay vào $(*)$ và nhận thấy tổng các hệ số của phương trình bậc $2$ mới này đúng bằng $(1)$, nên cũng thu được kết quả cần tìm.

*L.H.*
