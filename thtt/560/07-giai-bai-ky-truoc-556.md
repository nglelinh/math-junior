---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/556 – T12/556, L1/556 – L2/556)"
slug: "07-giai-bai-ky-truoc-556"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 560
month: 2
year: 2024
magazine_pages: "26–35"
lang: vi
permalink: /thtt/560/07-giai-bai-ky-truoc-556/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/556

*Cho $a$ và $b$ là các số nguyên dương thay đổi sao cho tổng $A = a^2 + b^2$ chia hết cho $147$. Tìm giá trị nhỏ nhất của $A$.*

**Lời giải.** Giả sử $a$ và $b$ là các số nguyên dương mà tổng $A = a^2 + b^2$ chia hết cho $147 = 3 \cdot 7^2$.

Đặt $a = 3c + r$ với số tự nhiên $c$ và số dư $r$ bằng $0; 1; 2$ thì
$$a^2 = (3c + r)^2 = 9c^2 + 6cr + r^2 = 3(3c^2 + 2cr) + r^2.$$
Số $r^2$ chia cho $3$ cho số dư là $0$ hoặc $1$, như thế $a^2 = 3d + s$ với $d$ là số nguyên dương và $s$ bằng $0$ hoặc $1$. Tương tự xét số $b = 3e + t$ với số tự nhiên $e$, số dư $t$ ta có $b^2 = 3g + v$ với $g$ là số nguyên dương và $v$ bằng $0$ hoặc $1$. Lúc đó
$$a^2 + b^2 = 3(d + g) + s + v.$$
Do $a^2 + b^2$ chia hết cho $3$ thì $s + v$ chia hết cho $3$, nhưng $s + v \le 2$ nên điều này chỉ xảy ra khi $s = v = 0$, do đó $r = t = 0$, tức là $a = 3c$ và $b = 3e$ với $c, e$ là số nguyên dương. Tiếp theo có hai cách giải:

*Cách 1.* Từ $a = 3c$ và $b = 3e$ thì $a^2 + b^2 = 9c^2 + 9e^2 = 9(c^2 + e^2)$ chia hết cho $147 = 3 \cdot 7^2$ mà $(9, 7) = 1$ nên $c^2 + e^2$ chia hết cho $7^2$, tức là $c^2 + e^2 = 7^2 k$ với $k$ là số nguyên dương.
- Nếu $k = 1$ thì $c^2 + e^2 = 7^2$ và $1 \le c \le 7, 1 \le e \le 7$. Lúc đó $c^2 = 7^2 - e^2 = (7 - e)(7 + e)$. Điều này chỉ xảy ra khi $c = 0$ và $e = 7$ hoặc $c = 7$ và $e = 0$, không thỏa mãn.
- Nếu $k = 2$ thì $c^2 + e^2 = 7^2 \cdot 2 = 7^2 + 7^2$, lúc đó $c = e = 7$ và $a^2 + b^2 = 21^2 + 21^2 = 882 = 6 \cdot 147$.

Vậy số $A = a^2 + b^2$ nhỏ nhất chia hết cho $147$ là $A = 21^2 + 21^2 = 882$.

*Cách 2.* Đặt $a = 7h + r$ với số tự nhiên $h$ và số dư $r \in \{0; 1; 2; 3; 4; 5; 6\}$ thì $r^2$ chia cho $7$ cho số dư là $0; 1; 2; 4$, như thế $a^2 = 7k + s$ với $s \in \{0; 1; 2; 4\}$. Tương tự $b^2 = 7n + v$ với $v \in \{0; 1; 2; 4\}$. Lúc đó $a^2 + b^2 = 7(k + n) + s + v$. Do $a^2 + b^2$ chia hết cho $7$ mà $s + v \in \{0, 1, 2, 3, 4, 5, 6, 8\}$ nên $s = v = 0$, do đó $r = t = 0$, tức là $a = 7h$ và $b = 7m$.

Do $(3, 7) = 1$ thì $a = 21p$ và $b = 21q$ với $p, q$ nguyên dương, lúc đó:
$$a^2 + b^2 = 21^2(p^2 + q^2) = 3 \cdot 147(p^2 + q^2).$$
Số $A$ nhỏ nhất khi $p = q = 1$, lúc đó $A = 3 \cdot 147 \cdot 2 = 882$.

*Nhận xét.* Bài toán vẫn đúng khi thay số nguyên tố $3$ hoặc $7$ bởi số nguyên tố dạng $4k + 3$ ($k \in \mathbb{N}^*$). Kỳ này có $6$ bạn học sinh (tại Nghệ An, Quảng Ngãi và Áo) gửi lời giải đúng.
— **Nguyễn Việt Hải**

---

### Bài T2/556

*Tìm phần nguyên của tích $2014$ số hạng sau $P = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{2014^2}\right)$.*

**Lời giải.** Đặt $P_n = \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{n^2}\right)$.

Ta có $\left(1 + \dfrac{1}{(k - 1)(k + 1)}\right) > \left(1 + \dfrac{1}{k^2}\right)$ ($k > 1$) nên:
$$\begin{aligned}
P_n &< 2\left(1 + \frac{1}{(2 - 1)(2 + 1)}\right)\cdots\left(1 + \frac{1}{(n - 1)(n + 1)}\right) \\
&= 2 \cdot \frac{2^2 \cdot 3^2 \cdots n^2}{(1 \cdot 3)(2 \cdot 4)\cdots (n - 1)(n + 1)} \\
&= 2 \cdot \frac{2^2 \cdot 3^2 \cdots n^2}{1 \cdot 2 \cdot 3^2 \cdot 4^2 \cdots (n - 1)^2 \cdot n(n + 1)} = \frac{2^2 \cdot n}{n + 1} = \frac{4n}{n + 1} \quad (1).
\end{aligned}$$

Mặt khác $P_n > \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{5^2}\right)$ khi $n > 5$ $(2)$.

Từ $(1)$ ta có $P_{2014} < \dfrac{4 \cdot 2014}{2015} = \dfrac{8056}{2015} < 4$.

Từ $(2)$ ta có $P_{2014} > \left(1 + \dfrac{1}{1^2}\right)\left(1 + \dfrac{1}{2^2}\right)\cdots\left(1 + \dfrac{1}{5^2}\right) = \dfrac{221}{72} > 3$.

Suy ra phần nguyên của $P = P_{2014}$ là $3$.

*Nhận xét.* Có $2$ bạn gửi bài (tại Nghệ An, Phú Thọ) đều đạt đáp số đúng; ngoài ra có $1$ bài không ghi tên.
— **Vũ Đình Hòa**

---

### Bài T3/556

*Đặt $M = \left(1 + \dfrac{1}{1} + \dfrac{1}{3}\right)\left(1 + \dfrac{1}{5} + \dfrac{1}{7}\right)\cdots\left(1 + \dfrac{1}{2013} + \dfrac{1}{2015}\right)$. Chứng minh rằng $43 < M < 51$.*

**Lời giải.** Với số tự nhiên $a$, ta có:
$$\left(1 + \frac{1}{a + 1} + \frac{1}{a + 3}\right)^2 = \frac{(a^2 + 6a + 7)^2}{(a + 1)^2(a + 3)^2} > \frac{(a^2 + 6a + 7)^2 - 4}{(a + 1)^2(a + 3)^2} = \frac{(a^2 + 6a + 5)(a^2 + 6a + 9)}{(a + 1)^2(a + 3)^2} = \frac{a + 5}{a + 1}.$$
Lần lượt thay $a = 0, 4, 8, \dots, 2012$ ta có:
$$M^2 > \frac{5}{1} \cdot \frac{9}{5} \cdot \frac{13}{9} \cdots \frac{2017}{2013} = 2017 \Rightarrow M > \sqrt{2017} > 43 \quad (1).$$

Đặt $N = \left(1 + \dfrac{1}{9} + \dfrac{1}{11}\right)\left(1 + \dfrac{1}{13} + \dfrac{1}{15}\right)\cdots\left(1 + \dfrac{1}{2013} + \dfrac{1}{2015}\right) \Rightarrow M = \left(1 + \dfrac{1}{1} + \dfrac{1}{3}\right)\left(1 + \dfrac{1}{5} + \dfrac{1}{7}\right)N = \dfrac{47}{15}N$.

Với số nguyên dương $a$, ta có:
$$\left(1 + \frac{1}{a + 1} + \frac{1}{a + 3}\right)^2 = \frac{(a^2 + 6a + 7)^2}{(a + 1)^2(a + 3)^2} < \frac{(a^2 + 6a + 8)^2}{\left[(a + 1)^2 - 1\right]\left[(a + 3)^2 - 1\right]} = \frac{(a + 2)^2(a + 4)^2}{a(a + 2)^2(a + 4)} = \frac{a + 4}{a}.$$
Lần lượt thay $a = 8, 12, \dots, 2012$ ta có:
$$N^2 < \frac{12}{8} \cdot \frac{16}{12} \cdots \frac{2016}{2012} = 252 \Rightarrow N < \sqrt{252}.$$
Ta có $M = \dfrac{47}{15}N < \dfrac{47}{15}\sqrt{252} < 51 \ (2)$.

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

*Nhận xét.* Điều then chốt là bất đẳng thức $\dfrac{a + 5}{a + 1} < \left(1 + \dfrac{1}{a + 1} + \dfrac{1}{a + 3}\right)^2 < \dfrac{a + 4}{a}$. Nếu dùng tách $M = \dfrac{47}{15}N$ cho cả hai phía có thể chặn chặt hơn ($46 < M < 50$). Có $3$ bạn ở Hà Nội, Nghệ An, TP. Hồ Chí Minh gửi lời giải tốt.
— **Nguyễn Anh Dũng**

---

### Bài T4/556

*Cho tam giác $ABC$ có $BC < CA < AB$ nội tiếp đường tròn $(O)$. Đường phân giác trong của các góc $B$ và $C$ lần lượt cắt đường tròn $(O)$ tại $E$ và $F$. Lấy $K$ đối xứng với $O$ qua $EF$. Đường tròn $(K; KA)$ cắt $AB, AC$ lần lượt tại điểm thứ hai $P, Q$; $CF$ cắt $BQ$ ở $M$; $BE$ cắt $CP$ ở $N$. Chứng minh tứ giác $BMNC$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/556 — Tứ giác BMNC nội tiếp">
  <figcaption>Hình vẽ Bài T4/556</figcaption>
</figure>

**Lời giải.** Rõ ràng $EA = EC$. Từ $OK \perp EF$ nên $OK$ là trung trực của $EF$ (tính chất đường kính – dây cung), suy ra $OEKF$ là hình thoi. Do đó $OF \parallel EK$, $OE \parallel FK$. Do $OF \perp AB$ nên $EK \perp AB$, từ đó suy ra $EK$ là trung trực của đoạn $AP$, nên $EA = EP$. Vậy $EP = EC \ (1)$.

Lại có $\widehat{BPE} = 180^\circ - \widehat{APE} = 180^\circ - \widehat{PAE} = \widehat{BCE}$.

Mặt khác $\widehat{PBE} = \widehat{CBE}$ nên $\widehat{PEB} = \widehat{CEB}$. Suy ra $\triangle BPE = \triangle BCE$ (g.c.g) $\Rightarrow BP = BC \ (2)$. Từ $(1)$ và $(2)$ suy ra $BE \perp PC$.

Tương tự ta có $CQ = CB$, $FQ = FB$ nên $CF \perp QB$.

Từ $\widehat{BMC} = \widehat{BNC} = 90^\circ$ nên tứ giác $BCNM$ là tứ giác nội tiếp.

*Nhận xét.* Kỳ này có $1$ bạn học sinh (tại Nghệ An) gửi lời giải tốt.
— **Nguyễn Thanh Hồng**

---

### Bài T5/556

*Cho $a, b, c$ là ba số thuộc đoạn $[1; 4]$. Chứng minh $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) < \dfrac{225}{16}$.*

**Lời giải.**

*Cách 1.* Vì $1 \le a \le 4$ nên $(a - 1)(a - 4) \le 0$, tức là $a^2 + 4 \le 5a \ (1)$. Chia hai vế của $(1)$ cho $a > 0$ ta có $a + \dfrac{4}{a} \le 5$. Tương tự $b + \dfrac{4}{b} \le 5$, $c + \dfrac{4}{c} \le 5$. Cộng theo vế ba bất đẳng thức trên ta được:
$$a + b + c + \frac{4}{a} + \frac{4}{b} + \frac{4}{c} \le 15.$$
Áp dụng bất đẳng thức $xy \le \dfrac{(x + y)^2}{4}$, ta có:
$$(a + b + c)\left(\frac{4}{a} + \frac{4}{b} + \frac{4}{c}\right) \le \frac{\left(a + b + c + \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c}\right)^2}{4} \le \frac{15^2}{4}$$
hay $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{225}{16} \ (2)$.

Dấu bằng ở $(2)$ xảy ra khi và chỉ khi $a, b, c \in \{1; 4\}$ và $a + b + c = \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c} \ (3)$. Nhưng không có bộ $(a, b, c) \in \{1; 4\}^3$ nào thỏa mãn $(3)$. Vì vậy dấu bằng ở $(2)$ không xảy ra, suy ra $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) < \dfrac{225}{16}$.

*Cách 2.* Ta chứng minh bất đẳng thức mạnh hơn: $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{27}{2} \left(< \dfrac{225}{16}\right)$, tương đương:
$$\frac{a}{b} + \frac{a}{c} + \frac{b}{a} + \frac{b}{c} + \frac{c}{a} + \frac{c}{b} \le \frac{21}{2} \quad (*).$$
Không giảm tổng quát giả sử $a \ge b \ge c$. Khi đó $(a - b)(b - c) \ge 0 \Leftrightarrow b^2 + ac \le ab + bc \ (1)$. Chia hai vế của $(1)$ lần lượt cho $ab$ và $bc$ ta nhận được:
$$\frac{b}{a} + \frac{c}{b} \le 1 + \frac{c}{a} \ (2); \qquad \frac{b}{c} + \frac{a}{b} \le 1 + \frac{a}{c} \ (3).$$
Cộng vế với vế của $(2)$ và $(3)$ rồi cộng thêm $\dfrac{a}{c} + \dfrac{c}{a}$ ta được:
$$\frac{b}{c} + \frac{a}{b} + \frac{b}{a} + \frac{c}{b} + \frac{a}{c} + \frac{c}{a} \le 2 + 2\left(\frac{a}{c} + \frac{c}{a}\right) \quad (4).$$
Đặt $t = \dfrac{a}{c}$. Do $1 \le c \le a \le 4$ nên $1 \le t \le 4$, suy ra $(t - 4)(4t - 1) \le 0 \Leftrightarrow t + \dfrac{1}{t} \le \dfrac{17}{4} \ (5)$.

Từ $(4)$ và $(5)$ suy ra vế trái $(*) \le 2 + 2 \cdot \dfrac{17}{4} = \dfrac{21}{2}$. Đẳng thức xảy ra khi trong $a, b, c$ có hai số bằng $1$ và một số bằng $4$, hoặc hai số bằng $4$ và một số bằng $1$.

*Nhận xét.* Tuyên dương $3$ bạn ở TP. Hồ Chí Minh, Nghệ An, Hưng Yên có lời giải chặt chẽ, ngắn gọn.
— **Phạm Thị Bạch Ngọc**

---

### Bài T6/556

*Giải phương trình $2\sqrt{x^3 - 2x^2 + 5x + 5} - \sqrt[3]{2x - 2} + x^3 - 3x^2 - 4 = 0$.*

**Lời giải.** Điều kiện: $x^3 - 2x^2 + 5x + 5 \ge 0$. Điều kiện này cho ta $x > -2$.

Thật vậy, hàm số $f(x) = x^3 - 2x^2 + 5x + 5$ có $f'(x) = 3x^2 - 4x + 5 > 0$ với mọi $x$ nên $f(x)$ đồng biến trên $\mathbb{R}$. Vì $f(-2) = -21 < 0$ nên từ $f(x) \ge 0 > f(-2)$ ta có ngay $x > -2$.

Kiểm tra trực tiếp $x = 1$ là nghiệm của phương trình. Xét $x > -2, x \neq 1$, viết lại phương trình ban đầu như sau:
$$2\left[\sqrt{x^3 - 2x^2 + 5x + 5} - (x + 2)\right] + \left[(x - 1) - \sqrt[3]{2x - 2}\right] + x^3 - 3x^2 + x + 1 = 0 \quad (1).$$
Chú ý:
$$\sqrt{x^3 - 2x^2 + 5x + 5} - (x + 2) = \frac{x^3 - 2x^2 + 5x + 5 - (x + 2)^2}{\sqrt{x^3 - 2x^2 + 5x + 5} + (x + 2)};$$
$$(x - 1) - \sqrt[3]{2x - 2} = \frac{(x - 1)^3 - (2x - 2)}{(x - 1)^2 + (x - 1)\sqrt[3]{2x - 2} + \sqrt[3]{(2x - 2)^2}},$$
nên khai triển và rút gọn tử số, ta viết lại $(1)$ thành $(x^3 - 3x^2 + x + 1)A(x) = 0 \ (2)$, trong đó
$$A(x) = \frac{2}{\sqrt{x^3 - 2x^2 + 5x + 5} + (x + 2)} + \frac{1}{(x - 1)^2 + (x - 1)\sqrt[3]{2x - 2} + \sqrt[3]{(2x - 2)^2}} + 1 > 0$$
với mọi $x > -2, x \neq 1$. Do đó $(2)$ tương đương $x^3 - 3x^2 + x + 1 = 0 \Leftrightarrow (x - 1)(x^2 - 2x - 1) = 0$.

Với $x \neq 1$, tìm được hai nghiệm $x = 1 - \sqrt{2}$ và $x = 1 + \sqrt{2}$ (đều thỏa mãn). Vậy tập nghiệm là $S = \{1, 1 - \sqrt{2}, 1 + \sqrt{2}\}$.

*Nhận xét.* Đáng tiếc kỳ này chưa có lời giải gửi về nào hoàn chỉnh; đa số mắc lỗi chưa chứng minh mẫu liên hợp khác $0$ hoặc chưa chỉ ra $x > -2$ để suy ra $A(x) > 0$.
— **Nguyễn Tiến Lâm**

---

### Bài T7/556

*Tìm tất cả các số tự nhiên $x$ và số nguyên $y$ thỏa mãn đẳng thức*
$$\log_2 \frac{x^5 + y^{2024}}{2xy^{2024} + 2} = x(y^{2024} - x^4) - y^{2024}$$
*đồng thời $x^3 + y^3$ là lập phương của một số nguyên.*

**Lời giải.** Rõ ràng $x = y = 0$ không thỏa mãn. Với $x \in \mathbb{N}, y \in \mathbb{Z}$ không đồng thời bằng $0$ thì $2xy^{2024} + 2 > 0$, $x^5 + y^{2024} > 0$. Khi đó:
$$(1) \Leftrightarrow \log_2(x^5 + y^{2024}) + x^5 + y^{2024} = \log_2(xy^{2024} + 1) + xy^{2024} + 1 \Leftrightarrow x^5 + y^{2024} = xy^{2024} + 1 \quad (2)$$
(do hàm số $f(t) = \log_2 t + t$ có $f'(t) = \dfrac{1}{t\ln 2} + 1 > 0, \forall t > 0$ nên đồng biến trên $(0; +\infty)$).

- Nếu $x = 1$ thì $(2)$ đúng với mọi $y$, nên $(x; y) = (1; k)$ với $k \in \mathbb{Z}$. Xét $1^3 + k^3 = a^3$ ($a \in \mathbb{Z}$), ta có $(a - k)(a^2 + ak + k^2) = 1$, dẫn tới:
  $$\left[\begin{array}{l} a - k = a^2 + ak + k^2 = 1 \\ a - k = a^2 + ak + k^2 = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 3k^2 + 3k = 1 \\ 3k^2 - 3k + 2 = 0 \end{array}\right.$$
  *(với $a = k + 1$ ta có $3k^2 + 3k + 1 = 1 \Leftrightarrow k = 0$ hoặc $k = -1$)*. Thử lại thấy $(1; 0)$ và $(1; -1)$ thỏa mãn.
- Nếu $x \neq 1$ thì $(2) \Leftrightarrow (x - 1)(x^4 + x^3 + x^2 + x + 1) = (x - 1)y^{2024} \Leftrightarrow x^4 + x^3 + x^2 + x + 1 = y^{2024} \ (3)$.
  Với $x \in \mathbb{N}$ thì $x^4 < x^4 + x^3 + x^2 + x + 1 \le (x + 1)^4 \ (4)$. Từ $(3)$ và $(4)$ có $x^4 < (y^{506})^4 \le (x + 1)^4 \Rightarrow (y^{506})^4 = (x + 1)^4$. Thay vào $(3)$ được $3x^3 + 5x^2 + 3x = 0 \Leftrightarrow x = 0 \Rightarrow y^{2024} = 1 \Leftrightarrow y = \pm 1$. Khi đó $x^3 + y^3 = y^3$ hiển nhiên là lập phương của số nguyên.

Vậy có tất cả $4$ cặp số $(x; y)$ thỏa mãn: $(1; 0), (1; -1), (0; 1), (0; -1)$.

*Nhận xét.* Kỳ này có $6$ bạn (tại Quảng Bình và Phú Yên) gửi lời giải tốt.
— **Trần Hữu Nam**

---

### Bài T8/556

*Cho một điểm $A$ nằm trên đường tròn $(O)$. Hai điểm $B, C$ nằm trong $(O)$ sao cho $\widehat{ABC} = 90^\circ$. Một đường thẳng chuyển động qua $C$ cắt $(O)$ tại $D, E$. Gọi $H, K$ lần lượt là trực tâm của tam giác $ABD, ABE$. Chứng minh $HK$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/556 — Chứng minh HK đi qua điểm cố định">
  <figcaption>Hình vẽ Bài T8/556</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn An Thịnh, Trường THPT chuyên Trần Phú, Hải Phòng).*

Gọi $H_1, K_1$ theo thứ tự là các điểm đối xứng với $H, K$ qua $AB$; $H_2, K_2$ là các điểm thỏa mãn $\overrightarrow{H_1 H_2} = \overrightarrow{BC} = \overrightarrow{K_1 K_2}$.

Để ý rằng $H_2 K_2$ là ảnh của $HK$ qua hợp của phép đối xứng trục $AB$ và phép tịnh tiến theo vectơ $\overrightarrow{BC}$ (phép đối xứng trục $AB$ được thực hiện trước). Ta sẽ chứng minh $H_2 K_2$ luôn đi qua một điểm cố định.

Thật vậy, gọi $F$ là giao điểm của $AB$ với đường tròn $(O)$, giả sử $FC$ cắt đường tròn $(O)$ tại $F'$. Ta có:
$$\widehat{CH_2 D} = \widehat{BH_1 D} = \widehat{BHD} = \widehat{BAD} = \widehat{FF'D}.$$
Suy ra tứ giác $CF'H_2 D$ nội tiếp. Mặt khác:
$$\widehat{EK_2 C} = \widehat{K_2 CB} = \widehat{KBC} = \widehat{BAE} = 180^\circ - \widehat{EF'C},$$
suy ra tứ giác $K_2 EF'C$ nội tiếp. Từ đó nếu gọi $E_1$ là giao điểm của $EK$ với đường tròn $(O)$ ($E_1$ khác $E$) thì:
$$\widehat{CF'K_2} = \widehat{E_1 ED} = \widehat{EDH_2} = 180^\circ - \widehat{CF'H_2}.$$
Suy ra ba điểm $K_2, F', H_2$ thẳng hàng. Do đó $H_2 K_2$ đi qua điểm $F'$ cố định.

*Kết luận:* $HK$ luôn đi qua ảnh của điểm $F'$ qua hợp của phép đối xứng trục $AB$ và phép tịnh tiến theo vectơ $\overrightarrow{BC}$. Rõ ràng điểm này là điểm cố định. Ta có điều cần chứng minh.

*Nhận xét.* Ngoài lời giải của bạn Nguyễn An Thịnh, Tòa soạn chưa nhận được thêm lời giải nào khác.
— **Hồ Quang Vinh**

---

### Bài T9/556

*Cho ba số thực dương $a, b, c$ và $n, m$ là hai số tự nhiên thỏa mãn $n \ge m$. Chứng minh rằng:*
$$\frac{a^n}{(b + c)^n} + \frac{b^n}{(c + a)^n} + \frac{c^n}{(a + b)^n} \ge \frac{1}{2^{n - m}}\left[\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right] \quad (1).$$

**Lời giải.** *(Của bạn Tiết Trọng Khiêm).*

**Bổ đề 1 (Bất đẳng thức Chebyshev).** *Cho hai dãy bất đẳng thức đơn điệu cùng chiều: $a_1 \ge a_2 \ge \dots \ge a_n > 0$ và $b_1 \ge b_2 \ge \dots \ge b_n > 0$. Khi đó $a_1 b_1 + a_2 b_2 + \dots + a_n b_n \ge \dfrac{1}{n}(a_1 + \dots + a_n)(b_1 + \dots + b_n)$ $(2)$.*

**Bổ đề 2.** *Ta có $a^n + b^n + c^n \ge 3\left(\dfrac{a + b + c}{3}\right)^n$ $(3)$ với mọi số dương $a, b, c$ và $n \in \mathbb{N}$.*

*Chứng minh.* Áp dụng bất đẳng thức Cauchy cho $n$ số dương ta có:
$$a^n + (n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\sqrt[n]{a^n\left(\frac{a + b + c}{3}\right)^{n(n - 1)}} = na\left(\frac{a + b + c}{3}\right)^{n - 1},$$
tương tự với $b$ và $c$. Cộng vế với vế ba bất đẳng thức ta được:
$$a^n + b^n + c^n + 3(n - 1)\left(\frac{a + b + c}{3}\right)^n \ge n\left(\frac{a + b + c}{3}\right)^{n - 1}(a + b + c),$$
suy ra $(3)$.

**Bổ đề 3 (Bất đẳng thức Nesbitt).** *Với $a, b, c$ dương ta có $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$ $(4)$.*

**Áp dụng.** Không hạn chế tổng quát, coi $a \ge b \ge c$. Ta có hai dãy đơn điệu cùng chiều:
$$\frac{a^m}{(b + c)^m} \ge \frac{b^m}{(c + a)^m} \ge \frac{c^m}{(a + b)^m}; \qquad \frac{a^{n - m}}{(b + c)^{n - m}} \ge \frac{b^{n - m}}{(c + a)^{n - m}} \ge \frac{c^{n - m}}{(a + b)^{n - m}}.$$
Áp dụng BĐT Chebyshev cho bộ ba số ta được:
$$\frac{a^n}{(b + c)^n} + \frac{b^n}{(c + a)^n} + \frac{c^n}{(a + b)^n} \ge \frac{1}{3}\left(\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right)\left(\frac{a^{n - m}}{(b + c)^{n - m}} + \frac{b^{n - m}}{(c + a)^{n - m}} + \frac{c^{n - m}}{(a + b)^{n - m}}\right) = (*).$$
Áp dụng bất đẳng thức $(3)$ và BĐT Nesbitt $(4)$ ta được:
$$(*) \ge \left(\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right)\left(\frac{\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}}{3}\right)^{n - m} \ge \frac{1}{2^{n - m}}\left[\frac{a^m}{(b + c)^m} + \frac{b^m}{(c + a)^m} + \frac{c^m}{(a + b)^m}\right].$$
Vậy $(1)$ được chứng minh.

*Nhận xét.* Kỳ này có $7$ bạn (tại Bình Định, Nghệ An, Phú Yên, Quảng Bình, Sóc Trăng) có lời giải tốt.
— **Tạ Duy Phượng**

---

### Bài T10/556

*Cho dãy số $(x_n)$ xác định bởi*
$$\begin{cases} x_1 = 4, \ x_2 = 10 \\ x_{n + 2} = 4x_{n + 1} - 3x_n, \ \forall n \ge 1. \end{cases}$$
*Tìm tất cả các bộ số nguyên dương $(m; n)$ sao cho $mn \mid (x_m, x_n)$.*

**Lời giải.** *(Dựa theo lời giải của bạn Phạm Thị Mỹ Hạnh, 12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

Từ quy tắc tìm số hạng tổng quát của dãy truy hồi cấp $2$ tuyến tính ta dễ tìm được $x_n = 3^n + 1$.
- Nếu $m = 1$ thì $mn \mid (x_n, x_m) \Rightarrow n \mid x_1 = 4, \ n \mid x_n = 3^n + 1 \Rightarrow n \in \{1, 2\}$.
- Tương tự nếu $n = 1$ thì $m \in \{1, 2\}$.
Vậy $(m, n) = (1, 1); (1, 2); (2, 1)$ (thử lại đều thỏa mãn).
- Xét $m, n \ge 2$:
  - i) Nếu $m, n$ cùng chẵn: $4 \mid mn \mid x_n = 3^n + 1 \Rightarrow 3^n \equiv -1 \pmod 4 \Rightarrow (-1)^n \equiv -1 \pmod 4 \Rightarrow 2 \equiv 0 \pmod 4$, mâu thuẫn.
  - ii) Vậy phải có ít nhất một số lẻ, chẳng hạn $n$ lẻ. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$. Khi đó $p$ lẻ. Ta có $p \mid mn \mid (x_n, x_m) \Rightarrow p \mid x_n = 3^n + 1 \Rightarrow 3^n \equiv -1 \pmod p \Rightarrow (-3)^n \equiv 1 \pmod p \ (1)$.
  Từ đó $(3, p) = (-3, p) = 1$. Gọi $h$ là cấp của $(-3) \pmod p$. Theo định lý Fermat nhỏ ta có $3^{p - 1} \equiv 1 \pmod p \Rightarrow (-3)^{p - 1} \equiv 1 \pmod p \ (2)$.
  Từ $(1)$ và $(2)$ suy ra $h \mid n$ và $h \mid p - 1 \Rightarrow h \mid (n, p - 1)$. Do $p$ là ước nguyên tố nhỏ nhất của $n$ nên $(n, p - 1) = 1 \Rightarrow h = 1$. Vậy $(-3)^1 \equiv 1 \pmod p \Rightarrow 4 \equiv 0 \pmod p$, vô lý vì $p > 2$.

Thành thử tất cả các cặp $(m, n)$ thỏa mãn đề bài là $(1, 1); (1, 2); (2, 1)$.

*Nhận xét.* Có $4$ bạn (đều ở THPT chuyên Võ Nguyên Giáp, Quảng Bình) tham gia giải đúng bài này.
— **Đặng Hùng Thắng**

---

### Bài T11/556

*Cho hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các tính chất sau:*
i) $f(0) = 1$;
ii) $f(x) \le 1, \ \forall x \in \mathbb{R}$;
iii) $f\left(x + \dfrac{11}{24}\right) + f(x) = f\left(x + \dfrac{1}{8}\right) + f\left(x + \dfrac{1}{3}\right)$.

*Đặt $F(x) = \displaystyle\sum_{n=0}^{2024} f(x + n)$. Hãy tính $F(2024)$.*

**Lời giải.** *(Theo đa số các bạn).*

Nhận xét rằng từ đẳng thức $\dfrac{11}{24} = \dfrac{1}{8} + \dfrac{1}{3}$, ứng với mỗi $x$ cố định, xét dãy số $A_{k, l}(x) = f\left(x + \dfrac{k}{8} + \dfrac{l}{3}\right)$, $k, l \in \mathbb{N}$. Khi đó theo tính chất iii) ta có:
$$A_{k, l + 1}(x) + A_{k + 1, l}(x) = A_{k, l}(x) + A_{k + 1, l + 1}(x), \quad k, l \in \mathbb{N}, \ x \in \mathbb{R} \quad (1).$$
Lấy tổng hai vế của $(1)$ theo $k = 0, 1, \dots, m - 1$ ($1 < m \in \mathbb{N}$), rút gọn ta được:
$$A_{0, l + 1}(x) + A_{m, l}(x) = A_{0, l}(x) + A_{m, l + 1}(x), \quad l \in \mathbb{N}, \ x \in \mathbb{R} \quad (2).$$
Tiếp theo lấy tổng của $(2)$ theo $l = 0, 1, \dots, n - 1$ ($1 < n \in \mathbb{N}$) ta thu được:
$$A_{0, n}(x) + A_{m, 0}(x) = A_{0, 0}(x) + A_{m, n}(x), \quad m, n \in \mathbb{N}, \ x \in \mathbb{R} \quad (3).$$
Trong $(3)$ cho $m = 8, n = 3$, ta thu được $A_{0, 3}(x) + A_{8, 0}(x) = A_{0, 0}(x) + A_{8, 3}(x)$ hay:
$$2f(x + 1) = f(x) + f(x + 2), \quad \forall x \in \mathbb{R}.$$
Suy ra với mỗi $x$ cố định, dãy $(f(x + j))$ là cấp số cộng với công sai $d(x)$, nên $f(x + j) = f(x) + d(x)j$ ($j = 0, 1, 2, \dots$) $(4)$.

Ta chứng minh $d(x) = 0$ nhờ giả thiết ii): nếu $d(x) > 0$ thì $\lim_{j \to +\infty} f(x + j) = +\infty$, và nếu $d(x) < 0$ thì $\lim_{j \to -\infty} f(x + j) = +\infty$, đều trái với ii). Vậy $f(x + j) = f(x)$ với mọi $j \in \mathbb{Z}$.

Do đó $F(x) = \displaystyle\sum_{n=0}^{2024} f(x + n) = 2025f(x)$. Suy ra:
$$F(2024) = 2025f(2024) = 2025f(0) = 2025.$$

*Nhận xét.* Kỳ này có $6$ bạn (tại Hà Tĩnh, Phú Yên, Quảng Bình) có lời giải đúng.
— **Nguyễn Văn Mậu**

---

### Bài T12/556

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ ($AB < AC$), $H$ là trực tâm tam giác. Gọi $M$ là trung điểm của $BC$, đoạn $AM$ cắt đường tròn ngoại tiếp tam giác $BHC$ tại $N$. Gọi $X$ là điểm đối xứng với $A$ qua $BC$ và $AO$ cắt lại đường tròn ngoại tiếp tam giác $BOC$ tại $T$. Gọi $U$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $AON$ với đường tròn ngoại tiếp tam giác $AXT$. Chứng minh $AU$ song song với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/556 — Chứng minh AU song song với BC">
  <figcaption>Hình vẽ Bài T12/556</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Phúc Lương, 11T1, THPT chuyên Hà Tĩnh, Hà Tĩnh).*

Ta cần ba bổ đề:
- **Bổ đề 1.** Nếu $H$ là trực tâm của tam giác $ABC$ thì các đường tròn $(ABC)$ và $(HBC)$ đối xứng với nhau qua $BC$.
- **Bổ đề 2.** Nếu $O, H$ theo thứ tự là tâm đường tròn ngoại tiếp và trực tâm của tam giác $ABC$ thì $AO, AH$ là hai đường đẳng giác của góc $(AB, AC)$.
- **Bổ đề 3.** Nếu $M$ là trung điểm của $BC$ và $S$ là giao điểm của các tiếp tuyến với đường tròn $(ABC)$ tại $B$ và $C$ thì $AM, AS$ là hai đường đẳng giác của góc $(AB, AC)$.

Trở lại giải bài toán T12: Gọi $S$ là giao điểm của các tiếp tuyến với $(O)$ tại $B$ và $C$; $D$ là giao điểm của $SX$ và $OH$; $V$ là giao điểm của $SO$ và tiếp tuyến với $(O)$ tại $A$; $K$ là giao điểm thứ hai của $AH$ và $(O)$.

Vì $A$ và $X$ đối xứng với nhau qua $BC$ nên $(\overrightarrow{BA}, \overrightarrow{BX}) \equiv 2(BA, BC) \equiv (\overrightarrow{OA}, \overrightarrow{OC}) \pmod{2\pi}$. Kết hợp với $\dfrac{BA}{BX} = 1 = \dfrac{OA}{OC}$, suy ra các tam giác $ABX, AOC$ đồng dạng (cùng hướng). Do đó $AX \cdot AO = AB \cdot AC$.

Theo bổ đề 2: $(AT, AC) \equiv (AO, AC) \equiv (AB, AH) \pmod{\pi}$. Theo bổ đề 1 thì $X \in (HBC)$, từ đó và bổ đề 2 có $(XA, XC) \equiv (XO, XC) \equiv (BO, BC) \equiv (BA, BH) \pmod{\pi}$. Vậy các tam giác $ATC$ và $ABH$ đồng dạng (cùng hướng), do đó $AH \cdot AT = AB \cdot AC$.

Gọi $\mathbb{I}_A^{AB \cdot AC}$ là phép nghịch đảo tâm $A$ và phương tích $AB \cdot AC$; $\Delta$ là phân giác của góc $\widehat{BAC}$; $\mathbb{R}_\Delta$ là phép đối xứng trục qua $\Delta$; $\mathbb{F} = \mathbb{R}_\Delta \circ \mathbb{I}_A^{AB \cdot AC}$.

Dễ thấy qua $\mathbb{F}$ thì $B \leftrightarrow C$; $O \leftrightarrow X$; $(BNC) = (BXC) \leftrightarrow (BOC) = (BSC)$; $H \leftrightarrow T$. Từ đó theo bổ đề 3 suy ra qua $\mathbb{F}$, $N \leftrightarrow S$. Vậy qua $\mathbb{F}$, $(AXT) \leftrightarrow OH$; $(ANO) \leftrightarrow SX$. Do đó qua $\mathbb{F}$, $U \leftrightarrow D$; $AU \leftrightarrow AD \ (1)$.

Gọi $L$ là giao điểm thứ hai của $AO$ và $(O)$. Dễ thấy:
$$\frac{OV}{OS} = \frac{\dfrac{AO}{\cos\widehat{AOV}}}{\dfrac{BO}{\cos\widehat{BOS}}} = \frac{\cos\widehat{BOS}}{\cos\widehat{AOV}} = \frac{\cos\widehat{BAC}}{\cos\widehat{HAO}} = \frac{\dfrac{OM}{OB}}{\dfrac{AK}{AL}} = \frac{\dfrac{AH}{AL}}{\dfrac{AK}{AL}} = \frac{AH}{AK} = \frac{AH}{XH}.$$
Từ đó, chú ý rằng $AX \parallel VS$, theo định lí Thalès suy ra $V, A, D$ thẳng hàng. Nói cách khác, $AD$ tiếp xúc với $(O) \ (2)$. Từ $(1)$ và $(2)$, chú ý rằng qua $\mathbb{F}$, $(O) \leftrightarrow BC$, suy ra $AU \parallel BC$.

*Nhận xét.* Bài toán tương đối khó, có $5$ bạn (tại Hà Tĩnh, Quảng Bình, Bình Định) gửi lời giải đúng.
— **Nguyễn Minh Hà**

---

### Bài L1/556

*Một con lắc lò xo gồm lò xo có độ cứng $k = 160\text{ N/m}$ và vật nặng có khối lượng $m = 400\text{ g}$, đặt trên mặt phẳng nằm ngang. Hệ số ma sát trượt giữa vật và mặt phẳng nằm ngang là $\mu = 0{,}0005$. Lấy $g = 10\text{ m/s}^2$. Kéo vật lệch khỏi vị trí cân bằng một đoạn $5\text{ cm}$ (theo phương của trục lò xo). Tại $t = 0$, buông nhẹ để vật dao động, xem rằng tần số dao động không đổi. Tính thời gian kể từ lúc vật bắt đầu dao động cho đến khi vật dừng hẳn.*

**Lời giải.** Giả sử biên độ lúc đầu là $A_1$, biên độ lần tiếp theo là $A_2$. Trong thời gian chuyển động giữa hai vị trí biên đó, công của lực ma sát gây ra độ biến đổi cơ năng của vật nặng là:
$$-\mu m g(A_1 + A_2) = \frac{kA_2^2}{2} - \frac{kA_1^2}{2} \Rightarrow A_2 - A_1 = -\frac{2\mu m g}{k} = -\frac{2 \cdot 0{,}0005 \cdot 0{,}4 \cdot 10}{160} = -2{,}5 \cdot 10^{-5}\text{ m} = -0{,}0025\text{ cm}.$$
Tức là biên độ của dao động là một cấp số cộng lùi; mỗi nửa chu kì biên độ giảm $0{,}0025\text{ cm}$. Vậy số lần qua lại để biên độ giảm đến $0$ là:
$$N = \frac{A_1}{0{,}0025} = \frac{5}{0{,}0025} = 2000 \text{ lần}.$$
Cứ mỗi chu kì có hai lần vật qua vị trí đó, nên thời gian chuyển động bằng $1000$ chu kì:
$$\Delta t = 1000T = 1000 \cdot 2\pi\sqrt{\frac{m}{k}} = 1000 \cdot 2\pi\sqrt{\frac{0{,}4}{160}} = 314\text{ s}.$$

*Nhận xét.* Có $3$ bạn (tại Đồng Tháp, Bình Định, Quảng Bình) giải đúng bài này.
— **Đinh Thị Thái Quỳnh**

---

### Bài L2/556

*Nhà máy điện gió dùng máy phát điện xoay chiều một pha nối với đoạn mạch mắc nối tiếp gồm điện trở thuần $R$, cuộn cảm thuần $L$ và tụ điện $C$. Khi rôto quay với tốc độ $1200\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở đạt giá trị cực đại. Khi rôto quay với tốc độ $900\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở có giá trị bằng $U$. Để điện áp hiệu dụng giữa hai đầu điện trở cũng có giá trị bằng $U$ thì rôto của máy phát quay với tốc độ bằng bao nhiêu?*

**Lời giải.** Khi rôto quay với tốc độ $n_1 = \dfrac{900}{60} = 15\text{ vòng/s}$ hoặc $n_2\text{ vòng/s}$ thì $U_{1R} = U_{2R} = U$ (khi đó $I_1 = I_2$), và khi $n_0 = \dfrac{1200}{60} = 20\text{ vòng/s}$ thì $U_R$ đạt cực đại.

Ta có:
$$\begin{cases} E = \dfrac{E_0}{\sqrt{2}} = \dfrac{N\Phi_0}{\sqrt{2}}\omega \\ \omega = 2\pi f = 2\pi n p \end{cases} \Rightarrow I = \frac{E}{Z} = \frac{N\Phi_0}{\sqrt{2}} \cdot \frac{\omega}{\sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}} = \frac{N\Phi_0}{\sqrt{2}} \cdot \frac{1}{\sqrt{\dfrac{1}{C^2}\cdot\dfrac{1}{\omega^4} - 2\left(\dfrac{L}{2} - \dfrac{R^2}{C}\right)\dfrac{1}{\omega^2} + L^2}}.$$
Đặt $x = \dfrac{1}{\omega^2}$, mẫu số ứng với tam thức bậc hai $y = ax^2 + bx + c$ đạt cực tiểu tại $x_0 = \dfrac{1}{\omega_0^2}$ khi $I = I_{\max}$, và nhận cùng giá trị $y_1 = y_2$ tại $x_1, x_2$ (ứng với $I_1 = I_2$). Theo định lí Viète ta có:
$$x_0 = \frac{1}{2}(x_1 + x_2) \Rightarrow \frac{1}{\omega_0^2} = \frac{1}{2}\left(\frac{1}{\omega_1^2} + \frac{1}{\omega_2^2}\right) \Rightarrow \frac{2}{n_0^2} = \frac{1}{n_1^2} + \frac{1}{n_2^2} \Rightarrow n_2^2 = \frac{n_0^2 n_1^2}{2n_1^2 - n_0^2}.$$
Thay số:
$$n_2^2 = \frac{20^2 \cdot 15^2}{2 \cdot 15^2 - 20^2} = \frac{90000}{50} = 1800$$
*(Chú ý: trong bản in tạp chí viết nhầm mẫu là $2(20)^2 - (15)^2$ ra $n_2^2 = \dfrac{3600}{23} \Rightarrow n_2 \approx 12{,}5\text{ vòng/s} \approx 750\text{ vòng/phút}$; tính đúng từ $\dfrac{2}{n_0^2} = \dfrac{1}{n_1^2} + \dfrac{1}{n_2^2}$ với $n_0 = 20, n_1 = 15$ cho $n_2 = \sqrt{1800} = 30\sqrt{2} \approx 42{,}4\text{ vòng/s} \approx 2546\text{ vòng/phút}$).*

*Nhận xét.* Một số bạn tham gia giải bài này nhưng lời giải chưa đúng.
— **Nguyễn Xuân Quang**
