---
layout: thtt_article
title: "Giải bài kỳ trước (Số 556)"
slug: "07-giai-bai-ky-truoc-556"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 560
month: 2
year: 2024
magazine_pages: "26–35"
pages: "26–35"
lang: vi
permalink: /thtt/560/07-giai-bai-ky-truoc-556/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/556

*Cho $a$ và $b$ là các số nguyên dương thay đổi sao cho tổng $A = a^2 + b^2$ chia hết cho $147$. Tìm giá trị nhỏ nhất của $A$.*

**Lời giải.** Giả sử $a$ và $b$ là các số nguyên dương mà tổng $A = a^2 + b^2$ chia hết cho $147 = 3 \cdot 7^2$.

Đặt $a = 3c + r$ với số tự nhiên $c$ và số dư $r$ bằng $0; 1; 2$ thì

$$a^2 = (3c + r)^2 = 9c^2 + 6cr + r^2 = 3(3c^2 + 2cr) + r^2.$$

Số $r^2$ chia cho $3$ cho số dư là $0$ hoặc $1$, như thế $a^2 = 3d + s$ với $d$ là số nguyên dương và $s$ bằng $0$ hoặc $1$. Tương tự xét số $b = 3e + t$ với số tự nhiên $e$, số dư $t$ ta có $b^2 = 3g + v$ với $g$ là số nguyên dương và $v$ bằng $0$ hoặc $1$. Lúc đó

$$a^2 + b^2 = 3(d + g) + s + v.$$

Do $a^2 + b^2$ chia hết cho $3$ thì $s + v$ chia hết cho $3$, nhưng $s + v \le 2$ nên điều này chỉ xảy ra khi $s = v = 0$, do đó $r = t = 0$, tức là $a = 3c$ và $b = 3e$ với $c, e$ là số nguyên dương. Tiếp theo có hai cách giải.

*Cách 1.* Từ $a = 3c$ và $b = 3e$ thì

$$a^2 + b^2 = 9c^2 + 9e^2 = 9(c^2 + e^2)$$

chia hết cho $147 = 3 \cdot 7^2$ mà $(9, 7) = 1$ nên $c^2 + e^2$ chia hết cho $7^2$, tức là $c^2 + e^2 = 7^2 k$ với $k$ là số nguyên dương.

- Nếu $k = 1$ thì $c^2 + e^2 = 7^2$ và $1 \le c \le 7,\; 1 \le e \le 7$. Lúc đó: $c^2 = 7^2 - e^2 = (7 - e)(7 + e)$. Điều này chỉ xảy ra khi $c = 0$ và $e = 7$ hoặc $c = 7$ và $e = 0$, không thỏa mãn.
- Nếu $k = 2$ thì $c^2 + e^2 = 7^2 \cdot 2 = 7^2 + 7^2$, lúc đó $c = e = 7$ và $a^2 + b^2 = 21^2 + 21^2 = 882 = 6 \cdot 147$.

Vậy số $A = a^2 + b^2$ nhỏ nhất chia hết cho $147$ là $A = a^2 + b^2 = 21^2 + 21^2 = 882$.

*Cách 2.* Đặt $a = 7h + r$ với số tự nhiên $h$ và số dư $r$ bằng $0; 1; 2; 3; 4; 5; 6$ thì

$$a^2 = (7h + r)^2 = 49h^2 + 14hr + r^2 = 7(7h^2 + 2hr) + r^2.$$

Số $r^2$ chia cho $7$ cho số dư là $0; 1; 2; 4$, như thế $a^2 = 7k + s$ với $k$ là số nguyên dương và $s$ bằng $0; 1; 2; 4$. Tương tự xét số $b = 7m + t$ với số tự nhiên $m$, số dư $t$ ta có $b^2 = 7n + v$ với $n$ là số nguyên dương và $v$ bằng $0; 1; 2; 4$. Lúc đó

$$a^2 + b^2 = 7(k + n) + s + v.$$

Do $a^2 + b^2$ chia hết cho $7$ thì $s + v$ chia hết cho $7$, nhưng $s + v$ chỉ có thể là: $0, 1, 2, 3, 4, 5, 6, 8$ nên điều này chỉ xảy ra khi $s = v = 0$, do đó $r = t = 0$, tức là $a = 7h$ và $b = 7m$.

Do $(3, 7) = 1$ thì $a = 3 \cdot 7p = 21p$ và $b = 3 \cdot 7q = 21q$ với $p$ và $q$ là các số nguyên dương, lúc đó:

$$a^2 + b^2 = 21^2 p^2 + 21^2 q^2 = 21^2(p^2 + q^2) = 3 \cdot 147(p^2 + q^2).$$

Số $A = a^2 + b^2$ nhỏ nhất chia hết cho $147$ khi $p$ và $q$ là các số nguyên dương nhỏ nhất, tức là $p = q = 1$, lúc đó $A = a^2 + b^2 = 3 \cdot 147 \cdot 2 = 882$.

Vậy số $A = a^2 + b^2$ nhỏ nhất chia hết cho $147$ là $A = a^2 + b^2 = 21^2 + 21^2 = 882$.

*Nhận xét.* Sử dụng cách chứng minh thứ hai ta thấy bài toán vẫn đúng khi thay số nguyên tố $3$ hoặc $7$ bởi số nguyên tố dạng $4k + 3$ với $k$ là số nguyên dương. Các bạn có lời giải đúng: Hoàng Đức Minh, Nguyễn Sỹ Bảo Long, Nguyễn Đình Gia Hưng, Phan Trọng Khải (Nghệ An); Nguyễn Thị Thùy Dương (Quảng Ngãi); Lê Bạch Hải Đăng (Áo).

*Nguyễn Việt Hải*

## Bài T2/556

*Tìm phần nguyên của tích $2014$ số hạng sau $P = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{2014^2}\right)$.*

**Lời giải.** Đặt $P_n = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{n^2}\right)$.

Ta có $\left(1 + \dfrac{1}{(k - 1)(k + 1)}\right) > \left(1 + \dfrac{1}{k^2}\right)$ ($k > 1$) nên

$$\begin{aligned}
P_n &= \left(1 + \frac{1}{1^2}\right)\left(1 + \frac{1}{2^2}\right)\cdots\left(1 + \frac{1}{n^2}\right) \\
&< 2\left(1 + \frac{1}{(2 - 1)(2 + 1)}\right)\cdots\left(1 + \frac{1}{(n - 1)(n + 1)}\right) \\
&= 2 \cdot \frac{2^2 \cdot 3^2 \cdots n^2}{(1 \cdot 3) \cdot (2 \cdot 4) \cdots (n - 1)(n + 1)} \\
&= 2 \cdot \frac{2^2 \cdot 3^2 \cdots n^2}{1 \cdot 2 \cdot 3^2 \cdot 4^2 \cdots (n - 1)^2 \cdot n(n + 1)} = \frac{2^2 n}{n + 1} = \frac{4n}{n + 1} \qquad (1).
\end{aligned}$$

Mặt khác $P_n = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{n^2}\right) > \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{5^2}\right)$ khi $n > 5$ $(2)$.

Cho nên, từ $(1)$ ta có:

$$P_{2014} = \left(1 + \frac{1}{1^2}\right)\left(1 + \frac{1}{2^2}\right)\cdots\left(1 + \frac{1}{2014^2}\right) < \frac{4 \cdot 2014}{2015} = \frac{8056}{2015} < 4.$$

Từ $(2)$ ta có:

$$P_{2014} > \left(1 + \frac{1}{1^2}\right)\left(1 + \frac{1}{2^2}\right)\cdots\left(1 + \frac{1}{5^2}\right) = \frac{221}{72} > 3.$$

Suy ra phần nguyên của $P = P_{2014} = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{2014^2}\right)$ là $3$.

*Nhận xét.* Có hai bạn gửi bài kỳ này đều có đáp số đúng: Hoàng Đức Minh (Nghệ An), Cao Duy Hưng (Phú Thọ).

*Vũ Đình Hòa*

## Bài T3/556

*Đặt $M = \left(1 + \dfrac{1}{1} + \dfrac{1}{3}\right)\left(1 + \dfrac{1}{5} + \dfrac{1}{7}\right)\cdots\left(1 + \dfrac{1}{2013} + \dfrac{1}{2015}\right)$. Chứng minh rằng $43 < M < 51$.*

**Lời giải.** Với số tự nhiên $a$, ta có

$$\begin{aligned}
\left(1 + \frac{1}{a + 1} + \frac{1}{a + 3}\right)^2 &= \frac{(a^2 + 6a + 7)^2}{(a + 1)^2(a + 3)^2} > \frac{(a^2 + 6a + 7)^2 - 4}{(a + 1)^2(a + 3)^2} \\
&= \frac{(a^2 + 6a + 5)(a^2 + 6a + 9)}{(a + 1)^2(a + 3)^2} = \frac{a + 5}{a + 1}.
\end{aligned}$$

Lần lượt thay $a = 0, 4, 8, \dots, 2012$ ta có:

$$M^2 = \left(1 + \frac{1}{1} + \frac{1}{3}\right)^2\left(1 + \frac{1}{5} + \frac{1}{7}\right)^2\cdots\left(1 + \frac{1}{2013} + \frac{1}{2015}\right)^2 > \frac{5}{1} \cdot \frac{9}{5} \cdot \frac{13}{9} \cdots \frac{2017}{2013} = 2017.$$

Suy ra $M > \sqrt{2017} > 43 \qquad (1)$.

Đặt $N = \left(1 + \dfrac{1}{9} + \dfrac{1}{11}\right)\left(1 + \dfrac{1}{13} + \dfrac{1}{15}\right)\cdots\left(1 + \dfrac{1}{2013} + \dfrac{1}{2015}\right) \Rightarrow M = \left(1 + \dfrac{1}{1} + \dfrac{1}{3}\right)\left(1 + \dfrac{1}{5} + \dfrac{1}{7}\right) \cdot N = \dfrac{47}{15} \cdot N$.

Với số nguyên dương $a$, ta có:

$$\begin{aligned}
\left(1 + \frac{1}{a + 1} + \frac{1}{a + 3}\right)^2 &= \frac{(a^2 + 6a + 7)^2}{(a + 1)^2(a + 3)^2} \\
&< \frac{(a^2 + 6a + 8)^2}{\big[(a + 1)^2 - 1\big]\big[(a + 3)^2 - 1\big]} = \frac{(a + 2)^2(a + 4)^2}{a(a + 2)^2(a + 4)} = \frac{a + 4}{a}.
\end{aligned}$$

Lần lượt thay $a = 8, 12, \dots, 2012$ ta có:

$$N^2 = \left(1 + \frac{1}{9} + \frac{1}{11}\right)^2\left(1 + \frac{1}{13} + \frac{1}{15}\right)^2\cdots\left(1 + \frac{1}{2013} + \frac{1}{2015}\right)^2 < \frac{12}{8} \cdot \frac{16}{12} \cdots \frac{2016}{2012} = 252 \Rightarrow N < \sqrt{252}.$$

Ta có: $M = \dfrac{47}{15} \cdot N < \dfrac{47}{15} \cdot \sqrt{252} < 51 \qquad (2)$.

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

*Nhận xét.* 1) Điều then chốt của lời giải này là chứng minh $\dfrac{a + 5}{a + 1} < \left(1 + \dfrac{1}{a + 1} + \dfrac{1}{a + 3}\right)^2 < \dfrac{a + 4}{a}$ với $a$ là số tự nhiên để biểu thức có nghĩa. 2) Kết quả $43 < M < 51$ là ước lượng quá rộng đối với $M$; sử dụng bất đẳng thức đánh giá dưới cho $N^2$ rồi thay $M = \dfrac{47}{15} \cdot N$ sẽ được ước lượng tốt hơn. Các bạn có lời giải tốt: Ngô Minh Chấn (Hà Nội), Phạm Quang Thắng (Nghệ An), Nguyễn Chánh Thiện (TP. Hồ Chí Minh).

*Nguyễn Anh Dũng*

## Bài T4/556

*Cho tam giác $ABC$ có $BC < CA < AB$ nội tiếp đường tròn $(O)$. Đường phân giác trong của các góc $B$ và $C$ lần lượt cắt đường tròn $(O)$ tại $E$ và $F$. Lấy $K$ đối xứng với $O$ qua $EF$. Đường tròn $(K; KA)$ cắt $AB, AC$ lần lượt tại điểm thứ hai $P, Q$; $CF$ cắt $BQ$ ở $M$; $BE$ cắt $CP$ ở $N$. Chứng minh tứ giác $BMNC$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-1.svg' | relative_url }}" alt="Hình minh họa Bài T4/556">
  <figcaption>Hình minh họa Bài T4/556</figcaption>
</figure>

**Lời giải.** Rõ ràng $EA = EC$. Từ $OK \perp EF$ nên $OK$ là trung trực của $EF$ (tính chất đường kính – dây cung), suy ra $OEKF$ là hình thoi. Do đó: $OF \parallel EK,\; OE \parallel FK$.

Do $OF \perp AB$ nên $EK \perp AB$, từ đó suy ra $EK$ là trung trực của đoạn $AP$, nên $EA = EP$. Vậy $EP = EC \qquad (1)$.

Lại có: $\widehat{BPE} = 180^\circ - \widehat{APE} = 180^\circ - \widehat{PAE} = \widehat{BCE}$.

Mặt khác: $\widehat{PBE} = \widehat{CBE}$ nên $\widehat{PEB} = \widehat{CEB}$. Suy ra: $\triangle BPE = \triangle BCE$ (g.c.g) $\Rightarrow BP = BC \qquad (2)$. Từ $(1)$ và $(2)$ suy ra: $BE \perp PC$.

Tương tự ta có: $CQ = CB,\; FQ = FB$ nên $CF \perp QB$.

Từ $\widehat{BMC} = \widehat{BNC} = 90^\circ$ nên tứ giác $BCNM$ là tứ giác nội tiếp.

*Nhận xét.* Chỉ có bạn Trịnh Bá Hiếu (9A, THCS Lê Hồng Phong, Hưng Nguyên, Nghệ An) cho lời giải tốt.

*Nguyễn Thanh Hồng*

## Bài T5/556

*Cho $a, b, c$ là ba số thuộc đoạn $[1; 4]$. Chứng minh $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) < \dfrac{225}{16}$.*

**Lời giải.**

*Cách 1.* Vì $1 \le a \le 4$ nên $(a - 1)(a - 4) \le 0$, tức là $a^2 + 4 \le 5a \qquad (1)$.

Vì $a > 0$ nên chia hai vế của $(1)$ cho $a$, ta có:

$$a + \frac{4}{a} \le 5.$$

Dấu bằng xảy ra khi và chỉ khi $a = 1$ hoặc $a = 4$. Lập luận hoàn toàn tương tự, ta cũng có:

$$b + \frac{4}{b} \le 5; \qquad c + \frac{4}{c} \le 5.$$

Cộng theo vế ba bất đẳng thức trên, ta được

$$a + b + c + \frac{4}{a} + \frac{4}{b} + \frac{4}{c} \le 15.$$

Áp dụng bất đẳng thức $xy \le \dfrac{(x + y)^2}{4}$ (dấu bằng xảy ra khi $x = y$), ta có:

$$(a + b + c)\left(\frac{4}{a} + \frac{4}{b} + \frac{4}{c}\right) \le \frac{\left(a + b + c + \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c}\right)^2}{4} \le \frac{15^2}{4}$$

hay $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{225}{16} \qquad (2)$.

Dấu bằng ở bất đẳng thức $(2)$ xảy ra khi và chỉ khi

$$\begin{cases} a, b, c \in \{1; 4\} \\ a + b + c = \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c} \end{cases} \qquad (3).$$

Nhưng không có giá trị nào của $a, b, c \in \{1; 4\}$ thỏa mãn $(3)$. Vì vậy dấu bằng ở bất đẳng thức $(2)$ không xảy ra. Vậy $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) < \dfrac{225}{16}$.

*Cách 2.* Ta sẽ chứng minh một bất đẳng thức mạnh hơn: $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{27}{2}\; \left(< \dfrac{225}{16}\right)$

$$\Leftrightarrow \frac{a}{b} + \frac{a}{c} + \frac{b}{a} + \frac{b}{c} + \frac{c}{a} + \frac{c}{b} \le \frac{21}{2} \qquad (*).$$

Thật vậy, vai trò $a, b, c$ như nhau nên không giảm tổng quát ta có thể giả sử $a \ge b \ge c$. Khi đó:

$$(a - b)(b - c) \ge 0 \Leftrightarrow b^2 + ac \le ab + bc \qquad (1).$$

Vì $ab > 0$ và $bc > 0$ nên lần lượt chia hai vế của $(1)$ cho $ab$ và $bc$, ta nhận được:

$$\frac{b}{a} + \frac{c}{b} \le 1 + \frac{c}{a} \quad (2); \qquad \frac{b}{c} + \frac{a}{b} \le 1 + \frac{a}{c} \quad (3).$$

Cộng theo vế của $(2)$ và $(3)$, ta được:

$$\frac{b}{c} + \frac{a}{b} + \frac{b}{a} + \frac{c}{b} \le 2 + \frac{a}{c} + \frac{c}{a} \Leftrightarrow \frac{b}{c} + \frac{a}{b} + \frac{b}{a} + \frac{c}{b} + \frac{a}{c} + \frac{c}{a} \le 2 + 2\left(\frac{a}{c} + \frac{c}{a}\right) \qquad (4).$$

Đặt $t = \dfrac{a}{c}$, thì $\dfrac{a}{c} + \dfrac{c}{a} = t + \dfrac{1}{t}$. Do $1 \le c \le a \le 4$ nên $1 \le t \le 4$, suy ra:

$$(t - 4)(4t - 1) \le 0 \Leftrightarrow 4t^2 - 17t + 4 \le 0 \Leftrightarrow 4\left(t + \frac{1}{t}\right) \le 17 \Leftrightarrow t + \frac{1}{t} \le \frac{17}{4} \Rightarrow \frac{a}{c} + \frac{c}{a} \le \frac{17}{4} \qquad (5).$$

Từ $(4)$ và $(5)$ suy ra:

$$\frac{a}{b} + \frac{a}{c} + \frac{b}{a} + \frac{b}{c} + \frac{c}{a} + \frac{c}{b} \le 2 + 2 \cdot \frac{17}{4} = \frac{21}{2}.$$

Bất đẳng thức $(*)$ đã được chứng minh. Đẳng thức xảy ra khi trong ba số $a, b, c$ có hai số bằng $1$ và một số bằng $4$, hoặc có hai số bằng $4$ và một số bằng $1$.

*Nhận xét.* Tuyên dương các bạn có lời giải lập luận chặt chẽ và ngắn gọn: Nguyễn Chánh Thiện (TP. Hồ Chí Minh), Trịnh Bá Hiếu (Nghệ An), Lê Tuấn Hiệp (Hưng Yên).

*Phạm Thị Bạch Ngọc*

## Bài T6/556

*Giải phương trình*

$$2\sqrt{x^3 - 2x^2 + 5x + 5} - \sqrt[3]{2x - 2} + x^3 - 3x^2 - 4 = 0.$$

**Lời giải.** Điều kiện: $x^3 - 2x^2 + 5x + 5 \ge 0$. Điều kiện này cho ta $x > -2$.

Thật vậy hàm số $f(x) = x^3 - 2x^2 + 5x + 5$ có $f'(x) = 3x^2 - 4x + 5 > 0$ với mọi $x$ nên $f(x)$ đồng biến trên $\mathbb{R}$. Vì $f(-2) = -21 < 0$ nên từ điều kiện $f(x) \ge 0 > f(-2)$ ta có ngay $x > -2$.

Như vậy ta chỉ cần giải phương trình trên khoảng $(-2; +\infty)$. Kiểm tra trực tiếp $x = 1$ là nghiệm của phương trình. Bây giờ ta xét với $x > -2,\; x \ne 1$ và viết lại phương trình ban đầu như sau:

$$2\left[\sqrt{x^3 - 2x^2 + 5x + 5} - (x + 2)\right] + \left[(x - 1) - \sqrt[3]{2x - 2}\right] + x^3 - 3x^2 + x + 1 = 0 \qquad (1).$$

Chú ý là:

$$\sqrt{x^3 - 2x^2 + 5x + 5} - (x + 2) = \frac{x^3 - 2x^2 + 5x + 5 - (x + 2)^2}{\sqrt{x^3 - 2x^2 + 5x + 5} + (x + 2)};$$

$$(x - 1) - \sqrt[3]{2x - 2} = \frac{(x - 1)^3 - (2x - 2)}{(x - 1)^2 + (x - 1)\sqrt[3]{2x - 2} + \sqrt[3]{(2x - 2)^2}}$$

nên nếu khai triển và rút gọn tử số ở các phân thức trên thì ta có thể viết lại $(1)$ thành

$$(x^3 - 3x^2 + x + 1) \cdot A(x) = 0 \qquad (2)$$

trong đó

$$A(x) = \frac{2}{\sqrt{x^3 - 2x^2 + 5x + 5} + (x + 2)} + \frac{1}{(x - 1)^2 + (x - 1)\sqrt[3]{2x - 2} + \sqrt[3]{(2x - 2)^2}} + 1 > 0$$

với mọi $x > -2,\; x \ne 1$. Do đó, phương trình $(2)$ tương đương với:

$$x^3 - 3x^2 + x + 1 = 0 \Leftrightarrow (x - 1)(x^2 - 2x - 1) = 0.$$

Giải với điều kiện $x \ne 1$, ta tìm được hai nghiệm là $x = 1 - \sqrt{2}$ và $x = 1 + \sqrt{2}$. Các nghiệm này đều thỏa mãn phương trình. Vậy tập nghiệm của phương trình đã cho là $S = \{1,\; 1 - \sqrt{2},\; 1 + \sqrt{2}\}$.

*Nhận xét.* Đáng tiếc trong tất cả các lời giải gửi tới Tòa soạn, không có lời giải nào hoàn chỉnh vì đa số quên kiểm tra mẫu số khác $0$ khi nhân liên hợp hoặc không chỉ ra $x > -2$ để suy ra $A(x) > 0$.

*Nguyễn Tiến Lâm*

## Bài T7/556

*Tìm tất cả các số tự nhiên $x$ và số nguyên $y$ thỏa mãn đẳng thức*

$$\log_2 \frac{x^5 + y^{2024}}{2xy^{2024} + 2} = x(y^{2024} - x^4) - y^{2024} \qquad (1)$$

*đồng thời $x^3 + y^3$ là lập phương của một số nguyên.*

**Lời giải.** Rõ ràng $x = y = 0$ không thỏa mãn yêu cầu bài toán. Với các số tự nhiên $x$ và số nguyên $y$ không đồng thời bằng $0$ thì $2xy^{2024} + 2 > 0$, $x^5 + y^{2024} > 0$. Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow \log_2(x^5 + y^{2024}) + x^5 + y^{2024} = \log_2(xy^{2024} + 1) + xy^{2024} + 1 \\
&\Leftrightarrow x^5 + y^{2024} = xy^{2024} + 1 \qquad (2)
\end{aligned}$$

(do hàm số $f(t) = \log_2 t + t$ có $f'(t) = \dfrac{1}{t \ln 2} + 1 > 0,\; \forall t > 0$ nên đồng biến trên khoảng $(0; +\infty)$).

- Nếu $x = 1$ thì $(2)$ đúng với mọi $y$. Do đó các cặp số nguyên $(x; y) = (1; k)$ thỏa mãn $(2)$, $k \in \mathbb{Z}$. Xét $1^3 + k^3 = a^3$ với $a \in \mathbb{Z}$. Khi đó ta có $(a - k)(a^2 + ak + k^2) = 1$. Dẫn tới:

$$\left[\begin{array}{l} a - k = a^2 + ak + k^2 = 1 \\ a - k = a^2 + ak + k^2 = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 3k^2 + 3k = 1 \\ 3k^2 - 3k + 2 = 0 \end{array}\right. \text{ — lưu ý: } a = k + 1 \Rightarrow 3k^2 + 3k = 0 \Leftrightarrow \left[\begin{array}{l} k = 0 \\ k = -1 \end{array}\right..$$

Thử lại ta thấy các cặp số $(x; y)$ bằng $(1; 0)$, $(1; -1)$ thỏa mãn yêu cầu bài toán.

- Nếu $x \ne 1$ thì $(2)$ trở thành:

$$x^5 - 1 = (x - 1)y^{2024} \Leftrightarrow (x - 1)(x^4 + x^3 + x^2 + x + 1) = (x - 1)y^{2024} \Leftrightarrow x^4 + x^3 + x^2 + x + 1 = y^{2024} \qquad (3).$$

Với $x \in \mathbb{N}$ thì $x^4 + x^3 + x^2 + x + 1 > 0$ và $3x^3 + 5x^2 + 3x \ge 0$. Dẫn tới:

$$x^4 < x^4 + x^3 + x^2 + x + 1 \le x^4 + 4x^3 + 6x^2 + 4x + 1 = (x + 1)^4 \qquad (4).$$

Từ $(3)$ và $(4)$ ta có $x^4 < (y^{506})^4 \le (x + 1)^4$. Mà $x \in \mathbb{N},\; y \in \mathbb{Z}$ nên $(y^{506})^4 = (x + 1)^4$. Thay vào $(3)$ ta được:

$$x^4 + x^3 + x^2 + x + 1 = (x + 1)^4 \Leftrightarrow 3x^3 + 5x^2 + 3x = 0 \Leftrightarrow x = 0.$$

Khi $x = 0$ ta được $y^{2024} = 1 \Leftrightarrow y = \pm 1$. Hiển nhiên lúc này $x^3 + y^3$ là lập phương của một số nguyên. Ta được thêm hai cặp số $(x; y)$ là $(0; 1)$ và $(0; -1)$ thỏa mãn bài toán.

Vậy có tất cả $4$ cặp số $(x; y)$ là $(1; 0)$, $(1; -1)$, $(0; 1)$, $(0; -1)$ thỏa mãn bài toán.

*Nhận xét.* Các bạn có lời giải tốt: Đoàn Ngọc Duy, Nguyễn Thanh Hải, Đỗ Thị Thanh Thảo, Phạm Thị Mỹ Hạnh, Hoàng Kim Lộc (Quảng Bình); Huỳnh Trần Gia Huy (Phú Yên).

*Trần Hữu Nam*

## Bài T8/556

*Cho một điểm $A$ nằm trên đường tròn $(O)$. Hai điểm $B, C$ nằm trong $(O)$ sao cho $\widehat{ABC} = 90^\circ$. Một đường thẳng chuyển động qua $C$ cắt $(O)$ tại $D, E$. Gọi $H, K$ lần lượt là trực tâm của tam giác $ABD, ABE$. Chứng minh $HK$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-2.svg' | relative_url }}" alt="Hình minh họa Bài T8/556">
  <figcaption>Hình minh họa Bài T8/556</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn An Thịnh, Trường THPT chuyên Trần Phú, Hải Phòng).*

Gọi $H_1, K_1$ theo thứ tự là các điểm đối xứng với $H, K$ qua $AB$; $H_2, K_2$ là các điểm thỏa mãn:

$$\overrightarrow{H_1 H_2} = \overrightarrow{BC} = \overrightarrow{K_1 K_2}.$$

Để ý rằng $H_2 K_2$ là ảnh của $HK$ qua hợp của phép đối xứng trục $AB$ và phép tịnh tiến theo vectơ $\overrightarrow{BC}$ (phép đối xứng trục $AB$ được thực hiện trước). Ta sẽ chứng minh $H_2 K_2$ luôn đi qua một điểm cố định. Thật vậy, gọi $F$ là giao điểm của $AB$ với đường tròn $(O)$, giả sử $FC$ cắt đường tròn $(O)$ tại $F'$. Ta có:

$$\widehat{CH_2 D} = \widehat{BH_1 D} = \widehat{BHD} = \widehat{BAD} = \widehat{FF'D}.$$

Suy ra tứ giác $CF'H_2 D$ nội tiếp. Mặt khác:

$$\widehat{EK_2 C} = \widehat{K_2 CB} = \widehat{KBC} = \widehat{BAE} = 180^\circ - \widehat{EF'C},$$

suy ra tứ giác $K_2 EF'C$ nội tiếp. Từ đó nếu gọi $E_1$ là giao điểm của $EK$ với đường tròn $(O)$ ($E_1$ khác $E$) thì

$$\widehat{CF'K_2} = \widehat{E_1 ED} = \widehat{EDH_2} = 180^\circ - \widehat{CF'H_2}.$$

Suy ra ba điểm $K_2, F', H_2$ thẳng hàng. Do đó $H_2 K_2$ đi qua điểm $F'$ cố định.

*Kết luận:* $HK$ luôn đi qua ảnh của điểm $F'$ qua hợp của phép đối xứng trục $AB$ và phép tịnh tiến theo vectơ $\overrightarrow{BC}$. Rõ ràng điểm này là điểm cố định. Ta có điều cần chứng minh.

*Nhận xét.* Ngoài lời giải của bạn Nguyễn An Thịnh, Tòa soạn không nhận được thêm lời giải nào của các bạn đọc trên cả nước gửi về.

*Hồ Quang Vinh*

## Bài T9/556

*Cho ba số thực dương $a, b, c$ và $n, m$ là hai số tự nhiên thỏa mãn $n \ge m$. Chứng minh rằng:*

$$\frac{a^n}{(b + c)^n} + \frac{b^n}{(c + a)^n} + \frac{c^n}{(a + b)^n} \ge \frac{1}{2^{n - m}}\left[\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right] \qquad (1).$$

**Lời giải.** *(Của bạn Tiết Trọng Khiêm).*

**Bổ đề 1 (Bất đẳng thức Chebyshev).** *Cho hai dãy bất đẳng thức đơn điệu cùng chiều $a_1 \ge a_2 \ge \dots \ge a_n > 0$ và $b_1 \ge b_2 \ge \dots \ge b_n > 0$. Khi đó:*

$$a_1 b_1 + a_2 b_2 + \dots + a_n b_n \ge \frac{1}{n}(a_1 + a_2 + \dots + a_n)(b_1 + b_2 + \dots + b_n) \qquad (2).$$

**Bổ đề 2.** *Ta có $a^n + b^n + c^n \ge 3\left(\dfrac{a + b + c}{3}\right)^n \qquad (3)$ với mọi số dương $a, b, c$ và $n \in \mathbb{N}$.*

*Chứng minh.* Áp dụng bất đẳng thức Cauchy cho $n$ số dương ta có:

$$a^n + (n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\sqrt[n]{a^n\left(\frac{a + b + c}{3}\right)^{n(n - 1)}} = na\left(\frac{a + b + c}{3}\right)^{n - 1};$$

$$b^n + (n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\sqrt[n]{b^n\left(\frac{a + b + c}{3}\right)^{n(n - 1)}} = nb\left(\frac{a + b + c}{3}\right)^{n - 1};$$

$$c^n + (n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\sqrt[n]{c^n\left(\frac{a + b + c}{3}\right)^{n(n - 1)}} = nc\left(\frac{a + b + c}{3}\right)^{n - 1}.$$

Cộng vế với vế các bất đẳng thức ta được:

$$a^n + b^n + c^n + 3(n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\left(\frac{a + b + c}{3}\right)^{n - 1}(a + b + c).$$

Suy ra $(3)$.

**Bổ đề 3 (Bất đẳng thức Nesbitt).** *Với $a, b, c$ dương ta có:*

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2} \qquad (4).$$

*Áp dụng.* Không hạn chế tổng quát, coi $a \ge b \ge c$. Ta có bộ các bất đẳng thức đơn điệu cùng chiều:

$$\begin{cases} \dfrac{a^m}{(b + c)^m} \ge \dfrac{b^m}{(c + a)^m} \ge \dfrac{c^m}{(a + b)^m} \\[8pt] \dfrac{a^{n - m}}{(b + c)^{n - m}} \ge \dfrac{b^{n - m}}{(c + a)^{n - m}} \ge \dfrac{c^{n - m}}{(a + b)^{n - m}} \end{cases}.$$

Áp dụng BĐT Chebyshev cho bộ ba số, ta được:

$$\begin{aligned}
\frac{a^n}{(b + c)^n} + \frac{b^n}{(c + a)^n} + \frac{c^n}{(a + b)^n} &= \frac{a^m}{(b + c)^m} \cdot \frac{a^{n - m}}{(b + c)^{n - m}} + \frac{b^m}{(c + a)^m} \cdot \frac{b^{n - m}}{(c + a)^{n - m}} + \frac{c^m}{(a + b)^m} \cdot \frac{c^{n - m}}{(a + b)^{n - m}} \\
&\ge \frac{1}{3}\left(\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right)\left(\frac{a^{n - m}}{(b + c)^{n - m}} + \frac{b^{n - m}}{(c + a)^{n - m}} + \frac{c^{n - m}}{(a + b)^{n - m}}\right) = (*).
\end{aligned}$$

Áp dụng bất đẳng thức $(3)$ ta được:

$$(*) \ge \frac{1}{3}\left(\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right) \cdot 3\left(\frac{\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}}{3}\right)^{n - m} = (**).$$

Theo bất đẳng thức Nesbitt $(4)$ ta được:

$$(**) \ge \left(\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right)\left(\frac{3}{2}\right)^{n - m}\left(\frac{1}{3}\right)^{n - m} = \frac{1}{2^{n - m}}\left[\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right].$$

Vậy $(1)$ được chứng minh.

*Nhận xét.* Các bạn có lời giải tốt: Trần Ngọc Tuyên (Bình Định); Phan Đại Hoàng (Nghệ An); Huỳnh Trần Gia Huy (Phú Yên); Nguyễn Thanh Hải, Phạm Thị Mỹ Hạnh, Hoàng Kim Lộc (Quảng Bình); Tiết Trọng Khiêm (Sóc Trăng).

*Tạ Duy Phượng*

## Bài T10/556

*Cho dãy số $(x_n)$ xác định bởi*

$$\begin{cases} x_1 = 4,\; x_2 = 10 \\ x_{n + 2} = 4x_{n + 1} - 3x_n,\; \forall n \ge 1 \end{cases}.$$

*Tìm tất cả các bộ số nguyên dương $(m; n)$ sao cho $mn \mid (x_m, x_n)$.*

**Lời giải.** *(Dựa theo lời giải của bạn Phạm Thị Mỹ Hạnh, 12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

Từ quy tắc tìm số hạng tổng quát của dãy truy hồi cấp 2 tuyến tính ta dễ tìm được $x_n = 3^n + 1$.

- Nếu $m = 1$ thì $mn \mid (x_n, x_m) \Rightarrow n \mid x_1 = 4,\; n \mid x_n = 3^n + 1 \Rightarrow n \in \{1, 2\}$.
- Tương tự nếu $n = 1$ thì $m \in \{1, 2\}$.

Vậy $(m, n) = (1, 1); (1, 2); (2, 1)$. Thử lại ta thấy thỏa mãn điều kiện bài toán.

- Xét $m, n \ge 2$:
  1. Nếu $m, n$ cùng chẵn. Khi đó: $4 \mid mn \mid x_n = 3^n + 1 \Rightarrow 3^n \equiv -1 \pmod 4 \Rightarrow (-1)^n \equiv -1 \pmod 4 \Rightarrow 2 \equiv 0 \pmod 4$, mâu thuẫn.
  2. Vậy phải có ít nhất một số lẻ, chẳng hạn $n$ lẻ. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$. Khi đó $p$ lẻ. Ta có:

$$p \mid mn \mid (x_n, x_m) \Rightarrow p \mid x_n = 3^n + 1 \Rightarrow 3^n \equiv -1 \pmod p \Rightarrow (-3)^n \equiv 1 \pmod p \qquad (1).$$

Từ đó $(3, p) = (-3, p) = 1$. Gọi $h$ là số nguyên dương bé nhất thỏa mãn $(-3)^h \equiv 1 \pmod p$, $h$ được gọi là cấp của $(-3) \pmod p$. Theo định lý Fermat nhỏ ta có:

$$3^{p - 1} \equiv 1 \pmod p \Rightarrow (-3)^{p - 1} \equiv 1 \pmod p \qquad (2).$$

Do tính chất của cấp, từ $(1)$ và $(2)$ ta suy ra $h \mid n$ và $h \mid p - 1$. Vậy $h \mid (n, p - 1)$. Do $p$ là ước nguyên tố nhỏ nhất của $n$ nên từ đó dễ thấy $h = 1$. Vậy $(-3)^h \equiv 1 \pmod p \Rightarrow -3 \equiv 1 \pmod p \Rightarrow 4 \equiv 0 \pmod p$, vô lý vì $p > 2$.

Thành thử tất cả các cặp $(m, n)$ thỏa mãn đề bài là: $(1, 1)$; $(1, 2)$; $(2, 1)$.

*Nhận xét.* Chỉ có 4 bạn tham gia giải bài toán này và đều ở THPT chuyên Võ Nguyên Giáp, Quảng Bình: Phạm Thị Mỹ Hạnh, Đoàn Ngọc Duy, Nguyễn Thanh Hải, Hoàng Kim Lộc.

*Đặng Hùng Thắng*

## Bài T11/556

*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ ($\mathbb{R}$ là tập số thực) thỏa mãn các tính chất sau:*

- *i) $f(0) = 1$;*
- *ii) $f(x) \le 1,\; \forall x \in \mathbb{R}$;*
- *iii) $f\left(x + \dfrac{11}{24}\right) + f(x) = f\left(x + \dfrac{1}{8}\right) + f\left(x + \dfrac{1}{3}\right)$.*

*Đặt $F(x) = \sum_{n = 0}^{2024} f(x + n)$. Hãy tính $F(2024)$.*

**Lời giải.** *(Theo đa số các bạn).*

Nhận xét rằng từ đẳng thức $\dfrac{11}{24} = \dfrac{1}{8} + \dfrac{1}{3}$, ứng với mỗi $x$ cố định, xét dãy số $A_{k, l}(x) = f\left(x + \dfrac{k}{8} + \dfrac{l}{3}\right)$, $k, l \in \mathbb{N}$. Khi đó theo tính chất iii) ta có:

$$\begin{aligned}
A_{k, l + 1}(x) + A_{k + 1, l}(x) &= f\left(x + \frac{k}{8} + \frac{l + 1}{3}\right) + f\left(x + \frac{k + 1}{8} + \frac{l}{3}\right) \\
&= f\left(x + \frac{k}{8} + \frac{l}{3} + \frac{1}{3}\right) + f\left(x + \frac{k}{8} + \frac{l}{3} + \frac{1}{8}\right) \\
&= f\left(x + \frac{k}{8} + \frac{l}{3}\right) + f\left(x + \frac{k}{8} + \frac{l}{3} + \frac{11}{24}\right) \\
&= f\left(x + \frac{k}{8} + \frac{l}{3}\right) + f\left(x + \frac{k + 1}{8} + \frac{l + 1}{3}\right) \\
&= A_{k, l}(x) + A_{k + 1, l + 1}(x),
\end{aligned}$$

hay $A_{k, l + 1}(x) + A_{k + 1, l}(x) = A_{k, l}(x) + A_{k + 1, l + 1}(x),\; k, l \in \mathbb{N},\; x \in \mathbb{R} \qquad (1)$.

Lấy tổng hai vế của $(1)$ theo $k$, $k = 0, 1, \dots, m - 1$, $1 < m \in \mathbb{N}$, ta thu được:

$$\sum_{k = 0}^{m - 1} \big(A_{k, l + 1}(x) + A_{k + 1, l}(x)\big) = \sum_{k = 0}^{m - 1} \big(A_{k, l}(x) + A_{k + 1, l + 1}(x)\big)$$

$$\Leftrightarrow A_{0, l + 1}(x) + A_{m, l}(x) = A_{0, l}(x) + A_{m, l + 1}(x),\; l \in \mathbb{N},\; x \in \mathbb{R} \qquad (2).$$

Tiếp theo ta lấy tổng của $(2)$ theo $l$, $1 < n \in \mathbb{N}$:

$$\sum_{l = 0}^{n - 1} \big(A_{0, l + 1}(x) + A_{m, l}(x)\big) = \sum_{l = 0}^{n - 1} \big(A_{0, l}(x) + A_{m, l + 1}(x)\big)$$

$$\Leftrightarrow A_{0, n}(x) + A_{m, 0}(x) = A_{0, 0}(x) + A_{m, n}(x),\; m, n \in \mathbb{N},\; x \in \mathbb{R} \qquad (3).$$

Trở lại đề bài, trong $(3)$ cho $m = 8,\; n = 3$, ta thu được: $A_{0, 3}(x) + A_{8, 0}(x) = A_{0, 0}(x) + A_{8, 3}(x)$ hay

$$2f(x + 1) = f(x) + f(x + 2),\; \forall x \in \mathbb{R}.$$

Suy ra $2f(x + j) = f(x + j - 1) + f(x + j + 1),\; j = 1, 2, \dots,\; \forall x \in \mathbb{R}$. Vậy ứng với mỗi $x$ cố định, dãy số $(f(x + j))$ là cấp số cộng với công sai $d(x)$ nên $f(x + j) = f(x) + d(x)j,\; j = 0, 1, 2, \dots \qquad (4)$.

Ta chứng minh $d(x) = 0$ do giả thiết ii). Thật vậy, từ $(4)$ nếu $d(x) > 0$ thì $\lim_{j \to +\infty} f(x + j) = +\infty$ và nếu $d(x) < 0$ thì $\lim_{j \to -\infty} f(x + j) = +\infty$, trái với ii). Vậy $f(x + j) = f(x),\; j = 1, 2, \dots$

Do đó $F(x) = \sum_{n = 0}^{2024} f(x + n) = 2025 f(x)$.

Suy ra $F(2024) = \sum_{n = 0}^{2024} f(2024 + n) = 2025 f(2024) = 2025 f(2023) = \dots = 2025 f(0) = 2025$.

*Nhận xét.* Các bạn có lời giải đúng: Nguyễn Thanh Bảo (Hà Tĩnh); Trần Gia Huy (Phú Yên); Hoàng Kim Lộc, Nguyễn Thanh Hải, Đoàn Ngọc Duy, Phạm Thị Mỹ Hạnh (Quảng Bình).

*Nguyễn Văn Mậu*

## Bài T12/556

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ ($AB < AC$), $H$ là trực tâm tam giác. Gọi $M$ là trung điểm của $BC$, đoạn $AM$ cắt đường tròn ngoại tiếp tam giác $BHC$ tại $N$. Gọi $X$ là điểm đối xứng với $A$ qua $BC$ và $AO$ cắt lại đường tròn ngoại tiếp tam giác $BOC$ tại $T$. Gọi $U$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $AON$ với đường tròn ngoại tiếp tam giác $AXT$. Chứng minh $AU$ song song với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-3.svg' | relative_url }}" alt="Hình minh họa Bài T12/556">
  <figcaption>Hình minh họa Bài T12/556</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Phúc Lương, 11T1, THPT chuyên Hà Tĩnh, Hà Tĩnh).*

Ta cần có ba bổ đề.

- **Bổ đề 1.** *Nếu $H$ là trực tâm của tam giác $ABC$ thì các đường tròn $(ABC)$ và $(HBC)$ đối xứng với nhau qua $BC$.*
- **Bổ đề 2.** *Nếu $O, H$ theo thứ tự là tâm đường tròn ngoại tiếp và trực tâm của tam giác $ABC$ thì $AO, AH$ là hai đường đẳng giác của góc $(AB, AC)$.*
- **Bổ đề 3.** *Nếu $M$ là trung điểm của $BC$ và $S$ là giao điểm của các tiếp tuyến với đường tròn $(ABC)$ tại $B$ và $C$ thì $AM, AS$ là hai đường đẳng giác của góc $(AB, AC)$.*

Phép chứng minh các bổ đề trên rất đơn giản, không trình bày ở đây. Trở lại giải bài toán T12.

Gọi $S$ là giao điểm của các tiếp tuyến với $(O)$ tại $B$ và $C$; $D$ là giao điểm của $SX$ và $OH$; $V$ là giao điểm của $SO$ và tiếp tuyến với $(O)$ tại $A$; $K$ là giao điểm thứ hai của $AH$ và $(O)$.

Vì $A$ và $X$ đối xứng với nhau qua $BC$ nên

$$(\overrightarrow{BA}, \overrightarrow{BX}) \equiv 2(BA, BC) \equiv (\overrightarrow{OA}, \overrightarrow{OC}) \pmod{2\pi}.$$

Kết hợp với $\dfrac{BA}{BX} = 1 = \dfrac{OA}{OC}$, suy ra các tam giác $ABX, AOC$ đồng dạng (cùng hướng). Do đó $AX \cdot AO = AB \cdot AC$. Theo bổ đề 2:

$$(AT, AC) \equiv (AO, AC) \equiv (AB, AH) \pmod{\pi}.$$

Theo bổ đề 1 thì $X \in (HBC)$. Từ đó và bổ đề 2 có:

$$(XA, XC) \equiv (XO, XC) \equiv (BO, BC) \equiv (BA, BH) \pmod{\pi}.$$

Vậy các tam giác $ATC$ và $ABH$ đồng dạng (cùng hướng). Do đó $AH \cdot AT = AB \cdot AC$.

Gọi $\mathbb{I}_A^{AB \cdot AC}$ là phép nghịch đảo tâm $A$ và phương tích $AB \cdot AC$; $\Delta$ là phân giác của góc $\widehat{BAC}$; $\mathbb{R}_\Delta$ là phép đối xứng trục qua $\Delta$; $\mathbb{F} = \mathbb{R}_\Delta \circ \mathbb{I}_A^{AB \cdot AC}$; $D$ là giao điểm của $SX$ và $OH$.

Dễ thấy qua $\mathbb{F}$ thì $B \leftrightarrow C;\; O \leftrightarrow X;\; (BNC) = (BXC) \leftrightarrow (BOC) = (BSC);\; H \leftrightarrow T$. Từ đó, theo bổ đề 3, suy ra qua $\mathbb{F}$, $N \leftrightarrow S$.

Vậy qua $\mathbb{F}$, $(AXT) \leftrightarrow OH;\; (ANO) \leftrightarrow SX$. Do đó, qua $\mathbb{F}$, $U \leftrightarrow D;\; AU \leftrightarrow AD \qquad (1)$.

Gọi $L$ là giao điểm thứ hai của $AO$ và $(O)$. Dễ thấy:

$$\frac{OV}{OS} = \frac{\dfrac{AO}{\cos\widehat{AOV}}}{\dfrac{BO}{\cos\widehat{BOS}}} = \frac{\cos\widehat{BOS}}{\cos\widehat{AOV}} = \frac{\cos\widehat{BAC}}{\cos\widehat{HAO}} = \frac{\dfrac{OM}{OB}}{\dfrac{AK}{AL}} = \frac{\dfrac{AH}{AL}}{\dfrac{AK}{AL}} = \frac{AH}{AK} = \frac{AH}{XH}.$$

Từ đó, chú ý rằng $AX \parallel VS$, theo định lí Thalès, suy ra $V, A, D$ thẳng hàng. Nói cách khác, $AD$ tiếp xúc với $(O) \qquad (2)$. Từ $(1)$ và $(2)$, chú ý rằng qua $\mathbb{F}$, $(O) \leftrightarrow BC$, suy ra $AU \parallel BC$.

*Nhận xét.* Ngoài bạn Lương, 4 bạn cũng có lời giải đúng: Nguyễn Thanh Hải, Phạm Thị Mỹ Hạnh, Hoàng Kim Lộc (Quảng Bình); Trần Ngọc Tuyên (Bình Định).

*Nguyễn Minh Hà*

## Bài L1/556

*Một con lắc lò xo gồm lò xo có độ cứng $k = 160\text{ N/m}$ và vật nặng có khối lượng $m = 400\text{ g}$, đặt trên mặt phẳng nằm ngang. Hệ số ma sát trượt giữa vật và mặt phẳng nằm ngang là $\mu = 0{,}0005$. Lấy $g = 10\text{ m/s}^2$. Kéo vật lệch khỏi vị trí cân bằng một đoạn $5\text{ cm}$ (theo phương của trục lò xo). Tại $t = 0$, buông nhẹ để vật dao động, xem rằng tần số dao động không đổi. Tính thời gian kể từ lúc vật bắt đầu dao động cho đến khi vật dừng hẳn.*

**Lời giải.** Giả sử biên độ lúc đầu là $A_1$, biên độ lần tiếp theo là $A_2$. Trong thời gian chuyển động giữa hai vị trí biên đó, công của lực ma sát gây ra độ biến đổi cơ năng của vật nặng là:

$$-\mu mg(A_1 + A_2) = \frac{kA_2^2}{2} - \frac{kA_1^2}{2}$$

$$\Rightarrow A_2 - A_1 = -\frac{2\mu mg}{k} = -\frac{2 \cdot 0{,}0005 \cdot 0{,}4 \cdot 10}{160} = -2{,}5 \cdot 10^{-5}\text{ m} = -0{,}0025\text{ cm}.$$

Tức là biên độ của dao động là một cấp số cộng lùi. Mỗi lần đi từ một vị trí biên này sang vị trí biên ở bên kia, biên độ lại giảm bớt $0{,}0025\text{ cm}$. Vậy số lần qua lại để biên độ giảm đến $0$ là:

$$N = \frac{A_1}{0{,}0025} = \frac{5}{0{,}0025} = 2000\text{ lần}.$$

Cứ mỗi chu kì có hai lần vật qua vị trí đó. Vậy thời gian để vật qua vị trí đó $2000$ lần bằng $1000$ lần chu kì:

$$\Delta t = 1000T = 1000 \cdot 2\pi\sqrt{\frac{m}{k}} = 1000 \cdot 2\pi\sqrt{\frac{0{,}4}{160}} = 314\text{ s}.$$

*Nhận xét.* Chúc mừng các bạn Phạm Văn Anh (Đồng Tháp), Lê Nhật Nam (Bình Định), Đỗ Thị Thanh Thảo (Quảng Bình) đã có lời giải đúng.

*Đinh Thị Thái Quỳnh*

## Bài L2/556

*Nhà máy điện gió được coi là thân thiện với môi trường hơn nhiều so với các nhà máy nhiệt điện, thủy điện. Gió làm quay cánh quạt của các cột điện gió, từ đó làm quay rôto của máy phát điện và tạo ra điện năng. Máy phát điện gió thường sử dụng là loại máy phát điện xoay chiều một pha. Nối hai cực của một máy phát điện gió với hai đầu đoạn mạch mắc nối tiếp gồm điện trở thuần $R$, cuộn cảm thuần $L$ và tụ điện $C$. Khi rôto quay với tốc độ $1200\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở đạt giá trị cực đại. Khi rôto của máy phát quay với tốc độ $900\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở có giá trị bằng $U$. Để điện áp hiệu dụng giữa hai đầu điện trở cũng có giá trị bằng $U$ thì rôto của máy phát quay với tốc độ bằng bao nhiêu?*

**Lời giải.** Theo đề bài, khi rôto của máy phát quay với tốc độ $n_1 = \dfrac{900}{60} = 15\text{ vòng/s}$ hoặc $n_2\text{ (vòng/s)}$ thì $U_{1_R} = U_{2_R} = U$ (khi đó $I_1 = I_2$), và khi rôto quay với tốc độ $n_0 = \dfrac{1200}{60} = 20\text{ vòng/s}$ thì $U_R$ đạt cực đại.

Ta có:

$$\begin{cases} E = \dfrac{E_0}{\sqrt{2}} = \dfrac{N\Phi_0}{\sqrt{2}}\,\omega \\[6pt] \omega = 2\pi f = 2\pi np \end{cases} \Rightarrow I = \frac{E}{Z} = \frac{N\Phi_0}{\sqrt{2}} \cdot \frac{\omega}{\sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}}$$

$$= \frac{N\Phi_0}{\sqrt{2}} \cdot \frac{1}{\sqrt{\dfrac{1}{C^2} \cdot \dfrac{1}{\omega^4} - 2\left(\dfrac{L}{C} - \dfrac{R^2}{2}\right)\dfrac{1}{\omega^2} + L^2}} \quad \text{(biến đổi chuẩn theo }\frac{1}{\omega^2}\text{)}.$$

Đặt $y = \dfrac{1}{C^2} \cdot \dfrac{1}{\omega^4} - 2\left(\dfrac{L}{2} - \dfrac{R^2}{C}\right)^2 \dfrac{1}{\omega^2} + 1$ *(theo bản in gốc)*, thì hàm số $y$ có dạng $y = ax^2 + bx + c$ với $x = \dfrac{1}{\omega^2}$.

Gọi $x_0$ là nghiệm ứng với $y = y_{\min}$ để có $I_{\max}$ và $x_1, x_2$ là hai nghiệm sao cho $y_1 = y_2$ (tương ứng với $\omega_1 = 2\pi n_1 p;\; \omega_2 = 2\pi n_2 p$, sao cho $I_1 = I_2$). Theo định lí Viète ta có:

$$x_0 = \frac{1}{2}(x_1 + x_2) \Rightarrow \frac{1}{\omega_0^2} = \frac{1}{2}\left(\frac{1}{\omega_1^2} + \frac{1}{\omega_2^2}\right).$$

Như vậy, ta có hệ thức:

$$\frac{2}{n_0^2} = \frac{1}{n_1^2} + \frac{1}{n_2^2} \Rightarrow n_2^2 = \frac{n_0^2 n_1^2}{2n_1^2 - n_0^2}.$$

Thay số: $n_2^2 = \dfrac{(20)^2 \cdot (15)^2}{2(20)^2 - (15)^2}$ *(bản in ghi $\frac{3600}{23}$)* $\Rightarrow n_2 \approx 12{,}5\text{ vòng/s} \approx 750\text{ vòng/phút}$.

*Nhận xét.* Một số bạn tham gia giải bài này nhưng lời giải chưa đúng.

*Nguyễn Xuân Quang*
