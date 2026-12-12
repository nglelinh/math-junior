---
layout: thtt_article
title: "Giải bài kỳ trước (T1/495 – T12/495, L1/495 – L2/495)"
slug: 08-giai-bai-ky-truoc-495
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 499
month: "01"
year: 2019
magazine_pages: "18–26"
pages: [23, 24, 25, 26, 27, 28, 29, 30, 31]
lang: vi
permalink: /thtt/499/08-giai-bai-ky-truoc-495/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

### Bài T1/495

*Chứng minh rằng không thể phân tích số $2^{9^{2018}}$ thành tổng của $n$ số nguyên dương liên tiếp ($n \in \mathbb{N}, n \ge 2$).*

**Lời giải.** Giả sử số $s = 2^{9^{2018}}$ bằng tổng của $n$ số nguyên dương liên tiếp với số nhỏ nhất là $a + 1$, tức là

$$s = (a+1) + (a+2) + \dots + (a+n-1) + (a+n) \qquad (1)$$

thì viết tổng

$$s = (a+n) + (a+n-1) + \dots + (a+2) + (a+1) \qquad (2)$$

rồi cộng hai đẳng thức (1) và (2) theo từng vế được

$$2s = (a+1+a+n) + (a+2+a+n-1) + \dots + (a+n-1+a+2) + (a+n+a+1),$$

hay là $2 \cdot 2^{9^{2018}} = n(2a + n + 1)$.

Nếu $n$ là số chẵn, tức là $n = 2m$ thì $2a + n + 1 = 2a + 2m + 1$ là số lẻ. Như vậy hoặc $n$ hoặc $2a + n + 1$ là số lẻ lớn hơn $1$. Do đó $2 \cdot 2^{9^{2018}} = 2^{9^{2018}+1}$ có ước lẻ lớn hơn $1$, điều này vô lý vì $2^{9^{2018}}$ là số chẵn. Vậy không thể phân tích số $s = 2^{9^{2018}}$ thành tổng của $n$ số nguyên dương liên tiếp. $\square$

*Nhận xét.* Một số bạn không đọc kĩ đề bài nên chỉ xét trường hợp số $s$ bằng tổng của $n$ số nguyên dương liên tiếp đầu tiên từ $1$ đến $n$. Các bạn có lời giải đúng thuộc các tỉnh: Hưng Yên, Quảng Ngãi. — *Nguyễn Việt Hải*

### Bài T2/495

*Tìm mười hai chữ số tận cùng của số tự nhiên $5^{1040}$.*

**Lời giải.** Ta có $x^2 - y^2 = (x + y)(x - y)$. (*)

Ta cũng có nhận xét: số $1024$ là số lớn nhất không vượt quá $1040$ mà viết được dưới dạng lũy thừa của $2$, cụ thể $1024 = 2^{10}$.

Sử dụng đẳng thức (*) và nhận xét trên ta có biến đổi như sau:

$$\begin{aligned}
5^{1040} - 5^{16} &= 5^{16}(5^{1024} - 1) = 5^{16}\big[(5^{512})^2 - 1\big] \\
&= 5^4 \cdot 5^{12}(5^{512}+1)(5^{256}+1)(5^{128}+1)(5^{64}+1) \\
&\quad \times (5^{32}+1)(5^{16}+1)(5^8+1)(5^4+1)(5^2+1)(5^2-1) \qquad (1)
\end{aligned}$$

Với $n$ là số tự nhiên thì $5^n$ là số tự nhiên lẻ. Do đó $5^n + 1$ là số tự nhiên chẵn hay $(5^n + 1) \vdots 2$. Suy ra

$$(5^{512}+1)(5^{256}+1)(5^{128}+1)(5^{64}+1)(5^{32}+1)(5^{16}+1)(5^8+1)(5^4+1)(5^2+1) \vdots 2^9 \qquad (2)$$

Ta thấy $(5^2 - 1) \vdots 2^3$. (3)

Từ (2) và (3) suy ra tích các thừa số trên chia hết cho $2^{12}$. Do đó $5^{12} \times (\dots) \vdots 10^{12}$ (4).

Từ (1) và (4) suy ra $(5^{1040} - 5^{16}) \vdots 10^{12}$ hay $5^{1040}$ và $5^{16}$ có $12$ chữ số tận cùng giống nhau. Bằng cách tính trực tiếp ta được $5^{14} = 6\,103\,515\,625$. Vậy $5^{16} = 152\,587\,890\,625$.

Vậy số tự nhiên $5^{1040}$ có mười hai chữ số tận cùng là $152\,587\,890\,625$. $\square$

*Nhận xét.* Nhiều bạn ở Hà Nội, Quảng Ngãi, Nghệ An có lời giải đúng. — *Nguyễn Thị Trường*

### Bài T3/495

*Giải các hệ phương trình nghiệm nguyên sau:*

$$a) \ \begin{cases} 3a^2 + 2ab + 3b^2 = 12 & (1) \\ a^2 + b^2 = c^2 & (2); \end{cases} \qquad b) \ \begin{cases} (z - 3)(x^2 + y^2) - 2xy = 0 & (1) \\ x + y = z & (2). \end{cases}$$

**Lời giải.** a) *Cách 1.* Nhận thấy

$$4c^2 = 4(a^2 + b^2) = (a^2 + b^2 - 2ab) + (3a^2 + 2ab + 3b^2) = (a - b)^2 + 12 \ge 12 \Rightarrow c^2 \ge 3.$$

$$2c^2 = 2(a^2 + b^2) = (3a^2 + 2ab + 3b^2) - (a^2 + b^2 + 2ab) = 12 - (a + b)^2 \le 12 \Rightarrow c^2 \le 6.$$

Suy ra $3 \le c^2 \le 6$, mà $c \in \mathbb{Z}$ nên $c^2 = 4 \Leftrightarrow c = \pm 2$. Khi đó hệ phương trình trở thành $\begin{cases} ab = 0 \\ a^2 + b^2 = 4 \end{cases}$, xảy ra các khả năng:
i) $\begin{cases} a^2 = 4 \\ b = 0 \end{cases} \Leftrightarrow \begin{cases} a = \pm 2 \\ b = 0; \end{cases}$ ii) $\begin{cases} a = 0 \\ b^2 = 4 \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b = \pm 2. \end{cases}$

Vậy hệ có $8$ nghiệm nguyên $(a; b; c)$ là $(2; 0; 2), (2; 0; -2), (-2; 0; 2), (-2; 0; -2), (0; 2; 2), (0; 2; -2), (0; -2; 2), (0; -2; -2)$.

*Cách 2.* Coi phương trình (1) là phương trình bậc hai ẩn $a$: $3a^2 + 2ba + 3b^2 - 12 = 0$ có $\Delta' = -8b^2 + 36 \le 36$. Để (1) có nghiệm nguyên thì $\Delta'$ phải là số chính phương. Do đó $b^2 = 0$ hoặc $b^2 = 4$.
- Với $b^2 = 0$ thì $b = 0$, từ (1) suy ra $a^2 = 4 \Leftrightarrow a = \pm 2$. Thay vào (2) tìm được $c = \pm 2$.
- Với $b^2 = 4$ thì $b = \pm 2$, từ (1) suy ra $a = 0$. Thay vào (2) tìm được $c = \pm 2$. Từ đó tìm được kết quả như trên.

b) Từ (1) suy ra $(z - 3)(x^2 + y^2) = 2xy$.
- Nếu $x^2 + y^2 = 0$ thì $x = 0, y = 0$; từ (2) suy ra $z = 0$.
- Nếu $x^2 + y^2 \ne 0$ thì ta có $z - 3 = \dfrac{2xy}{x^2 + y^2}$.

Từ $(x - y)^2 \ge 0$ và $(x + y)^2 \ge 0$ suy ra $-(x^2 + y^2) \le 2xy \le x^2 + y^2$, nên $-1 \le \dfrac{2xy}{x^2 + y^2} \le 1$. Do đó $-1 \le z - 3 \le 1 \Leftrightarrow 2 \le z \le 4$, mà $z \in \mathbb{Z}$ nên $z \in \{2; 3; 4\}$.
- Với $z = 2$ thì $\begin{cases} (x+y)^2 = 0 \\ x + y = 2 \end{cases}$, hệ này vô nghiệm.
- Với $z = 3$ thì $\begin{cases} xy = 0 \\ x + y = 3 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ y = 3 \end{cases}$ hoặc $\begin{cases} x = 3 \\ y = 0. \end{cases}$
- Với $z = 4$ thì $\begin{cases} (x-y)^2 = 0 \\ x + y = 4 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = 2. \end{cases}$

Vậy hệ phương trình đã cho có $4$ nghiệm nguyên $(x, y, z)$ là $(0; 0; 0), (3; 0; 3), (0; 3; 3), (2; 2; 4)$. $\square$

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Hà Nội, Nghệ An, Bình Phước có lời giải đúng. — *Phạm Thị Bạch Ngọc*

### Bài T4/495

*Cho tam giác $ABC$ vuông tại $A$. Trong góc $BAC$ vẽ các tia $Ax, Ay$ sao cho $\widehat{CAx} = \dfrac{1}{2}\widehat{ABC}$; $\widehat{BAy} = \dfrac{1}{2}\widehat{ACB}$ và tia $Ax$ cắt tia phân giác góc $ACB$ tại $Q$, tia $Ay$ cắt cạnh $BC$ tại $K$. Tìm tỉ số $\dfrac{AK}{AQ}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-25-t4-495.svg' | relative_url }}" alt="Hình vẽ giải bài T4/495">
<figcaption>Hình vẽ Bài T4/495.</figcaption>
</figure>

**Lời giải.** Ta có

$$\widehat{KAC} = 90^\circ - \widehat{BAK} = 90^\circ - \frac{\widehat{C}}{2} = \widehat{B} + \frac{\widehat{C}}{2} = \widehat{AKC}.$$

Suy ra $\triangle ACK$ cân tại $C$ và $CM$ là trung trực của cạnh $AK$. Vì $Q \in CM$ nên $QA = QK$. (1)

Mặt khác

$$\widehat{KAQ} = 90^\circ - \widehat{BAK} - \widehat{CAQ} = 90^\circ - \frac{\widehat{C}}{2} - \frac{\widehat{B}}{2} = 45^\circ.$$

Kết hợp với (1), suy ra $\triangle AQK$ vuông cân tại $Q$. Do đó $\dfrac{AK}{AQ} = \sqrt{2}$. $\square$

*Nhận xét.* Khá đông các bạn ở Bình Phước, Quảng Ngãi, Vĩnh Phúc, Nghệ An, Phú Thọ có lời giải gọn và tốt. — *Nguyễn Thanh Hồng*

### Bài T5/495

*Giải phương trình:*

$$3\sqrt[3]{\frac{x^2 - 2x + 2}{2x - 1}} + 2x = 5.$$

**Lời giải.** ĐK: $x \ne \dfrac{1}{2}$. Phương trình đã cho có thể viết thành

$$3\sqrt[3]{\frac{x^2 - 2x + 2}{2x - 1}} + 2x - 1 = 4. \qquad (1)$$

Lưu ý $x^2 - 2x + 2 = (x - 1)^2 + 1 \ge 1$, dấu đẳng thức xảy ra khi $x = 1$.
- Nếu $2x - 1 < 0$ thì $\text{VT}(1) < 0$, phương trình không thỏa mãn.
- Nếu $2x - 1 > 0$, áp dụng bất đẳng thức Cauchy cho bốn số dương, ta được

$$\text{VT}(1) = \sqrt[3]{\frac{x^2 - 2x + 2}{2x - 1}} + \sqrt[3]{\frac{x^2 - 2x + 2}{2x - 1}} + \sqrt[3]{\frac{x^2 - 2x + 2}{2x - 1}} + (2x - 1) \ge 4(x^2 - 2x + 2) \ge 4 = \text{VP}(1).$$

Do đó phương trình được thỏa mãn khi $\sqrt[3]{\dfrac{x^2 - 2x + 2}{2x - 1}} = 2x - 1 = 1 \Leftrightarrow x = 1$.

Thử lại $x = 1$ thỏa mãn bài toán. Vậy phương trình có nghiệm duy nhất $x = 1$. $\square$

*Nhận xét.* Có thể giải bằng cách biến đổi $\text{PT} \Leftrightarrow 27 \cdot \dfrac{x^2 - 2x + 2}{2x - 1} = (5 - 2x)^3 \Leftrightarrow (x - 1)^2(16x^2 - 96x + 179) = 0 \Leftrightarrow x = 1$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bình Phước, Nghệ An có bài giải tốt. — *Nguyễn Anh Dũng*

### Bài T6/495

*Chứng minh rằng với các số thực $x, y, z$ thỏa mãn $xyz = 1$ và $xy, yz, zx$ khác $-1$ ta luôn có*

$$\left(\frac{x}{1 + xy}\right)^2 + \left(\frac{y}{1 + yz}\right)^2 + \left(\frac{z}{1 + zx}\right)^2 \ge \frac{3}{4}. \qquad (1)$$

**Lời giải.** *Cách 1.* Từ giả thiết $xyz = 1$, ta luôn có thể đặt: $x = \dfrac{a}{b}, y = \dfrac{b}{c}, z = \dfrac{c}{a}$. Khi đó (1) trở thành:

$$\frac{a^2 c^2}{(ab + cb)^2} + \frac{b^2 c^2}{(ba + ca)^2} + \frac{a^2 b^2}{(ac + bc)^2} \ge \frac{3}{4}. \qquad (2)$$

Áp dụng BĐT $(m + n)^2 \le 2(m^2 + n^2)$ ta có:

$$\text{VT}(2) \ge \frac{1}{2}\left[\frac{a^2 c^2}{a^2 b^2 + c^2 b^2} + \frac{b^2 c^2}{b^2 a^2 + c^2 a^2} + \frac{a^2 b^2}{a^2 c^2 + b^2 c^2}\right]. \qquad (3)$$

Áp dụng BĐT Nesbitt cho các số dương $a^2 b^2, c^2 b^2, a^2 c^2$ ta có:

$$\frac{a^2 c^2}{a^2 b^2 + c^2 b^2} + \frac{b^2 c^2}{b^2 a^2 + c^2 a^2} + \frac{a^2 b^2}{a^2 c^2 + b^2 c^2} \ge \frac{3}{2}. \qquad (4)$$

Từ (3) và (4) suy ra (2) đúng, do đó (1) đúng. Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$.

*Cách 2.* Cũng lập luận như cách 1, đặt $m = ac, n = ab, p = bc$. Khi đó (2) trở thành:

$$\left(\frac{m}{n+p}\right)^2 + \left(\frac{n}{m+p}\right)^2 + \left(\frac{p}{m+n}\right)^2 \ge \frac{3}{4}. \qquad (5)$$

Từ BĐT Schwarz và các kết quả quen thuộc $x^2 + y^2 + z^2 \ge xy + yz + zx$, $(x + y + z)^2 \ge 3(xy + yz + zx)$, ta có:

$$\text{VT}(5) = \frac{m^4}{(mn+mp)^2} + \frac{n^4}{(nm+np)^2} + \frac{p^4}{(pm+pn)^2} \ge \frac{(m^2 + n^2 + p^2)^2}{4m^2 n^2 + 4n^2 p^2 + 4p^2 m^2} \ge \frac{3(m^2 n^2 + n^2 p^2 + p^2 m^2)}{4(m^2 n^2 + n^2 p^2 + p^2 m^2)} = \frac{3}{4}.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$. $\square$

*Nhận xét.* Rất nhiều bạn trên cả nước có lời giải đúng và ngắn gọn. — *Trần Hữu Nam*

### Bài T7/495

*Cho đa thức $P(x) = x^{2018} - ax^{2016} + a$, trong đó $a$ là tham số thực. Biết rằng $P(x)$ có $2018$ nghiệm thực. Chứng minh rằng tồn tại một nghiệm $x_0$ của $P(x)$ thỏa mãn $|x_0| \le \sqrt{2}$.*

**Lời giải** *(Theo đa số các bạn)*. Từ giả thiết, suy ra $P(\pm 1) = 1$. Giả sử các nghiệm thực của đa thức $P(x)$ là $u_1, u_2, \dots, u_{2018}$, tức là $P(x) = (x - u_1)(x - u_2)\dots(x - u_{2018})$.

Khi đó $P(1) = (1 - u_1)(1 - u_2)\dots(1 - u_{2018}) = 1$ và $P(-1) = (1 + u_1)(1 + u_2)\dots(1 + u_{2018}) = 1$.

Suy ra

$$P(1)P(-1) = (1 - u_1^2)(1 - u_2^2)\dots(1 - u_{2018}^2) = 1. \qquad (1)$$

Từ (1) suy ra tồn tại chỉ số $k \in \{1, 2, \dots, 2018\}$ sao cho $u_k^2 - 1 \le 1 \Leftrightarrow |u_k| \le \sqrt{2}$ hay nghiệm $x_0 := u_k$ thỏa mãn điều kiện $|x_0| \le \sqrt{2}$. $\square$

*Nhận xét.* Để ý rằng từ giả thiết đa thức $P(x)$ có $2018$ nghiệm thực thì đã suy ra ngay $a = 0$ (vì nếu $a \ne 0$ thì đa thức có không quá $4$ nghiệm thực theo quy tắc dấu Descartes). Nhiều bạn ở Bến Tre, Thừa Thiên Huế, Nam Định, Thanh Hóa, Vĩnh Phúc có lời giải đúng. — *Nguyễn Văn Mậu*

### Bài T8/495

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, $SA = SB = SC = 2a$, $BC = 3a$. Đặt $SD = x$ ($0 < x < a\sqrt{17}$). Tìm $x$ theo $a$ để tích $AC \cdot SD$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-26-t8-495.svg' | relative_url }}" alt="Hình vẽ hình chóp S.ABCD bài T8/495">
<figcaption>Hình vẽ Bài T8/495.</figcaption>
</figure>

**Lời giải.** Gọi $O$ là giao điểm của $AC$ và $BD$. Áp dụng công thức đường trung tuyến cho hai tam giác $SAC$ và $SBD$ ta có

$$SO^2 = \frac{SA^2 + SC^2}{2} - \frac{AC^2}{4} = 4a^2 - \frac{AC^2}{4}, \qquad SO^2 = \frac{SB^2 + SD^2}{2} - \frac{BD^2}{4} = \frac{4a^2 + x^2}{2} - \frac{BD^2}{4}.$$

Suy ra

$$4a^2 - \frac{AC^2}{4} = \frac{4a^2 + x^2}{2} - \frac{BD^2}{4} \Leftrightarrow AC^2 = 8a^2 - 2x^2 + BD^2$$

$$\Leftrightarrow 2AC^2 = 8a^2 - 2x^2 + (AC^2 + BD^2) = 8a^2 - 2x^2 + 2(AB^2 + BC^2)$$

$$\Leftrightarrow AC^2 = 17a^2 - x^2 \Leftrightarrow AC = \sqrt{17a^2 - x^2}.$$

Sử dụng bất đẳng thức Cauchy cho hai số dương, ta được

$$AC \cdot SD = \left(\sqrt{17a^2 - x^2}\right) \cdot x \le \frac{(17a^2 - x^2) + x^2}{2} = \frac{17a^2}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $17a^2 - x^2 = x^2 \Leftrightarrow x = \dfrac{a\sqrt{34}}{2}$. Do đó tích $AC \cdot SD$ đạt giá trị lớn nhất là $\dfrac{17a^2}{2}$ khi $x = \dfrac{a\sqrt{34}}{2}$. $\square$

*Nhận xét.* Hai bạn ở Hà Nội và Bến Tre có lời giải đúng. — *Hồ Quang Vinh*

### Bài T9/495

*Cho $x, y, z$ là các số thực không âm thỏa mãn $x + y + z = 1$. Tìm giá trị lớn nhất của $P = xy + yz + zx + \dfrac{2}{9}(M - m)^3$ trong đó $M = \max\{x, y, z\}$ và $m = \min\{x, y, z\}$.*

**Lời giải.** Do vai trò của $x, y, z$ trong bài toán là như nhau, không mất tính tổng quát ta giả sử $x \ge y \ge z$. Khi đó

$$\begin{aligned}
P &= xy + yz + zx + \frac{2}{9}(x - z)^3 \le xy + yz + zx + \frac{1}{4}(x - z)^2 \quad \left(\text{vì } 0 \le x - z \le 1 \text{ và } \frac{2}{9} < \frac{1}{4}\right) \\
&= xy + yz + zx + \frac{1}{6}\left(\frac{1}{2}[(x-y)+(y-z)]^2 + (x-z)^2\right) \\
&\le xy + yz + zx + \frac{1}{6}\big[(x-y)^2 + (y-z)^2 + (z-x)^2\big] \\
&= \frac{1}{3}(x^2 + y^2 + z^2 + 2xy + 2yz + 2zx) = \frac{1}{3}(x + y + z)^2 = \frac{1}{3}.
\end{aligned}$$

Vậy $P = \dfrac{1}{3}$ khi và chỉ khi $x - z = 0, x - y = y - z \Leftrightarrow x = y = z = \dfrac{1}{3}$. Vậy giá trị lớn nhất của $P$ bằng $\dfrac{1}{3}$. $\square$

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Hà Nội, Hưng Yên, Nam Định, Hà Tĩnh, TP. Hồ Chí Minh, Bình Phước, Bến Tre có lời giải đúng. — *Nguyễn Minh Đức*

### Bài T10/495

*Cho dãy số $(a_n)$ được xác định bởi: $a_n = n + [\sqrt[3]{n}]$ với $n$ là số nguyên dương và $[\sqrt[3]{n}]$ là số nguyên lớn nhất không vượt quá $\sqrt[3]{n}$. Giả sử tồn tại số nguyên dương $k$ sao cho các số hạng: $a_k; a_{k+1}; \dots; a_{k+p}$ lập thành một dãy $p+1$ số tự nhiên liên tiếp trong đó $p = 6015 \times 2006 + 1$. Chứng minh rằng: $k > 8 \cdot 10^9 + 6 \cdot 10^7$.*

**Lời giải** *(Theo lời giải của bạn Nguyễn Quốc Hiệu, 10 Toán 2, THPT chuyên Lê Hồng Phong, Nam Định)*. Ta có $a_m > a_{m-1}$ (dễ thấy). Do $a_k; \dots; a_{k+p}$ là $p + 1$ số tự nhiên liên tiếp nên

$$a_k + p = a_{k+p} \Rightarrow [\sqrt[3]{k+p}] = [\sqrt[3]{k}] = A.$$

Vậy $\begin{cases} A^3 \le k \\ k + p < (A + 1)^3 \end{cases} \Rightarrow (A + 1)^3 - p > A^3 \Leftrightarrow A(A + 1) > 2005 \times 2006 \Leftrightarrow (A + 2006)(A - 2005) > 0 \Rightarrow A > 2005 \Leftrightarrow [\sqrt[3]{k}] > 2005 \Rightarrow k > 2005^3 > 8 \cdot 10^9 + 6 \cdot 10^7$. $\square$

*Nhận xét.* Các bạn tham gia giải bài này đều có lời giải đúng. — *Đặng Hùng Thắng*

### Bài T11/495

*Tìm số $k$ nhỏ nhất sao cho trong tập con tùy ý gồm $k$ phần tử của tập hợp $\{1, 2, \dots, 25\}$ luôn có $3$ số tạo thành bộ ba Pythagore.*

**Lời giải.** Chúng ta giải bài toán bằng những bước sau:

1. Trước hết ta xác định tất cả bộ số Pythagore không vượt quá $25$. Bộ số Pythagore cơ bản có dạng $p^2 + q^2, p^2 - q^2, 2pq$ với $(p, q) = 1$ và $p^2 + q^2 \le 25$. Các bộ cơ bản $(p, q)$ là: $(1, 2), (1, 3), (1, 4), (2, 3)$ và $(3, 4)$.
- Ứng với $(1, 2)$ và $(1, 3)$ có $5$ bộ là $(3, 4, 5), (6, 8, 10), (9, 12, 15), (12, 16, 20), (15, 20, 25)$.
- Ứng với $(1, 4)$ là $(8, 15, 17)$.
- Ứng với $(2, 3)$ là $(12, 5, 13)$.
- Ứng với $(3, 4)$ là $(24, 7, 25)$.
Có tất cả $8$ bộ như vậy.

2. Ta thấy $k > 21$, vì trong $21$ số $\{1, 2, \dots, 25\} \setminus \{5, 8, 12, 25\}$ không có $3$ số nào tạo thành bộ số Pythagore, vì tất cả các bộ số Pythagore kể trên đều có một số không có mặt trong $21$ số này.

3. Ta chứng minh $k = 22$. Trước hết thấy có $4$ bộ Pythagore đôi một không có phần tử chung là $\{3, 4, 5\}, (6, 8, 10), (12, 16, 20)$ và $(7, 24, 25)$. Như vậy trong tập hợp $A$ tùy ý gồm $22$ số tùy ý của tập hợp $\{1, 2, \dots, 25\}$ luôn chứa ít nhất một bộ Pythagore này. Ngược lại, nếu trong $A$ không có $4$ bộ Pythagore rời nhau kể trên, thì mỗi bộ Pythagore kể trên phải có ít nhất một số không có mặt trong $A$, và dẫn đến vô lý là có ít nhất $4 + 22 = 26$ số trong $\{1, 2, \dots, 25\}$. $\square$

*Nhận xét.* Có ít bạn giải bài toán này. Các bạn có lời giải đúng ở Bình Phước, Hưng Yên, Quảng Bình, Thanh Hóa, Vĩnh Phúc. — *Vũ Đình Hòa*

### Bài T12/495

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, $H$ là chân đường cao đỉnh $A$, đường thẳng $AO$ cắt $BC$ tại $D$. Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $ADC$ và đường tròn ngoại tiếp tam giác $AHB$. Giả sử đường tròn ngoại tiếp tam giác $KHD$ cắt $(O)$ tại $M$ và $N$. Gọi $X$ là giao điểm của $MN$ và $BC$. Chứng minh rằng $XA = XK$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-27-t12-495.svg' | relative_url }}" alt="Hình vẽ giải bài T12/495">
<figcaption>Hình vẽ Bài T12/495.</figcaption>
</figure>

**Lời giải.** Ta cần có hai bổ đề.

- **Bổ đề 1.** Cho tam giác $ABC$, $H$ là hình chiếu của $A$ trên $BC$, $O$ là tâm đường tròn ngoại tiếp của tam giác $ABC$. Khi đó $(AH, AB) \equiv -(AO, AC) \pmod{\pi}$.
- **Bổ đề 2.** Cho tam giác $ABC$ và hai điểm $M, N$ thuộc đường thẳng $BC$ ($M, N$ khác $B, C$). Khi đó các đường tròn $(ABC), (AMN)$ tiếp xúc với nhau tại $A$ khi và chỉ khi $(AM, AB) \equiv -(AN, AC) \pmod{\pi}$.

Trở lại giải bài toán T12. Dễ thấy $\overline{XB} \cdot \overline{XC} = \overline{XM} \cdot \overline{XN} = \overline{XH} \cdot \overline{XD}$. Do đó

$$\mathcal{P}_{X/(O)} = \mathcal{P}_{X/(AHD)}; \qquad \mathcal{P}_{X/(KBC)} = \mathcal{P}_{X/(KHD)}. \qquad (1)$$

Theo bổ đề 1, $(AD, AC) \equiv (AO, AC) \equiv -(AH, AB) \pmod{\pi}$. Do đó, theo bổ đề 2, các đường tròn $(O), (AHD)$ tiếp xúc với nhau tại $A$. (2)

Từ (1) và (2) suy ra $AX$ tiếp xúc với $(O)$ tại $A$. Theo bổ đề 1, chú ý rằng các bộ bốn điểm $(A, B, H, K)$ và $(A, C, D, K)$ cùng thuộc một đường tròn, ta có

$$(KH, KB) \equiv (AH, AB) \equiv -(AO, AC) \equiv -(AD, AC) \equiv -(KD, KC) \pmod{\pi}.$$

Do đó theo bổ đề 2, các đường tròn $(KBC), (KHD)$ tiếp xúc với nhau tại $K$. (3)

Từ (1) và (3) suy ra $AK$ tiếp xúc với $(KBC)$ tại $K$ (chính xác là $XK$ tiếp xúc với $(KBC)$ tại $K$). Vậy $XA^2 = \overline{XB} \cdot \overline{XC} = XK^2$. Điều đó có nghĩa là $XA = XK$. $\square$

*Nhận xét.* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Thanh Hóa, Thừa Thiên – Huế, TP. Hồ Chí Minh, Lâm Đồng có lời giải đúng. — *Nguyễn Minh Hà*

### Bài L1/495

*Một con lắc lò xo lí tưởng lò xo nhẹ có hệ số đàn hồi $10\text{N/m}$, đầu trên gắn giá cố định, đầu dưới gắn vật nhỏ khối lượng $100\text{g}$. Ở vị trí cân bằng, truyền cho vật vận tốc $20\text{cm/s}$ hướng xuống dưới. Coi rằng vật dao động điều hoà. Đặt một thấu kính mỏng có độ tụ $D = +10\text{đp}$ sao cho trục chính của thấu kính nằm ngang và đi qua vị trí cân bằng của vật dao động. Quang tâm của thấu kính cách vị trí cân bằng $15\text{cm}$. Chọn trục $Ox$ thẳng đứng hướng lên, gốc toạ độ là vị trí cân bằng của vật, mốc thời gian là lúc lò xo dãn $9\text{cm}$ lần đầu tiên, kể từ khi vật bắt đầu dao động. Lấy $g = 10\text{m/s}^2$. Xác định phương trình dao động của ảnh của vật trên $Ox$.*

**Lời giải.** Tần số góc của dao động: $\omega = \sqrt{\dfrac{k}{m}} = 10\text{rad/s}$.

Biên độ: $A = \dfrac{v}{\omega} = 2\text{cm}$. Độ dãn của lò xo khi vật ở vị trí cân bằng: $\Delta l = \dfrac{mg}{k} = 10\text{cm}$.

Mốc thời gian $x_0 = -1\text{cm}$ và $v < 0$. Suy ra: $\varphi_0 = \dfrac{2\pi}{3}$.

Thấu kính có $f = 10\text{cm}$ cho ảnh thật:
- Ảnh thật dao động điều hoà với biên độ $\dfrac{A'}{A} = \dfrac{d'}{d} = \dfrac{f}{d - f} = 2$, vậy $A' = 4\text{cm}$.
- Vì ảnh thật chuyển động ngược chiều với vật, suy ra pha của ảnh ngược với pha của vật: $\varphi_0' = \dfrac{2\pi}{3} - \pi = -\dfrac{\pi}{3}$.

Vậy phương trình dao động của ảnh là: $x = 4\cos\left(10t - \dfrac{\pi}{3}\right)\text{ (cm)}$. $\square$

*Nhận xét.* Chúc mừng hai bạn ở Thừa Thiên Huế và Hưng Yên có lời giải đúng. — *Đinh Thị Thái Quỳnh*

### Bài L2/495

*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện có điện dung thay đổi được. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{12}\right)\text{ (V)}$ và điều chỉnh điện dung của tụ điện sao cho điện áp trên đoạn mạch $AM$ không phụ thuộc vào biến trở. Biết rằng khi đó điện áp trên đoạn mạch $AM$ có biểu thức là $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (V)}$ và công suất tiêu thụ điện trên đoạn mạch $AB$ là $P = 90\text{W}$. Xác định độ tự cảm của cuộn dây.*

**Lời giải.** Điện áp hiệu dụng giữa $2$ điểm $A, M$:

$$U_{AM} = I \cdot Z_{AM} = \frac{U\sqrt{R^2 + Z_L^2}}{\sqrt{R^2 + (Z_L - Z_C)^2}} = \frac{U}{\sqrt{1 + \dfrac{Z_C(Z_C - 2Z_L)}{R^2 + Z_L^2}}}.$$

Để điện áp này không phụ thuộc vào $R$ thì $Z_C = 2Z_L$, khi đó:

$$U_{AB} = U_{AM} = 120\text{V}; \qquad Z_{LC} = Z_L = R\tan\left(\frac{\pi}{6}\right). \qquad (1)$$

Công suất tiêu thụ của mạch: $P = \dfrac{U^2 R}{R^2 + Z_{LC}^2} = 90$. (2)

Từ (1) và (2) suy ra: $R = 120\Omega$; $Z_L = 40\sqrt{3}\Omega$. Suy ra: $L = \dfrac{Z_L}{\omega} \approx 0{,}22\text{H}$. $\square$

*Nhận xét.* Chúc mừng các bạn ở Thừa Thiên Huế có lời giải đúng. — *Nguyễn Xuân Quang*

*Đính chính.* Trên TH&TT số 498 (T12.2018), bài T9/498 (Trang 18) đã viết: "... $a + b + c + 2 = 2abc$", đề nghị sửa thành: "... $a + b + c + 2 = abc$". Chân thành xin lỗi bạn đọc. TH&TT.
