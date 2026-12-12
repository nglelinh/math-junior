---
layout: thtt_article
title: "Sử dụng đẳng thức để chứng minh bất đẳng thức"
slug: 07-su-dung-dang-thuc-de-chung-minh-bat-dang-thuc
section: "Phương pháp giải toán"
author: "Nguyễn Ngọc Tú (GV THPT chuyên Hà Giang)"
issue: 484
month: "10"
year: 2017
magazine_pages: "16–21"
pages: [18, 19, 20, 21, 22, 23]
lang: vi
permalink: /thtt/484/07-su-dung-dang-thuc-de-chung-minh-bat-dang-thuc/
---

Nhiều bất đẳng thức (BĐT) đẹp và chặt có xuất phát điểm từ những đẳng thức đại số đơn giản. Bài viết giới thiệu một hệ thống các đẳng thức quen thuộc cùng cách vận dụng chúng vào chứng minh BĐT.

## I. Một số đẳng thức

**1. Đẳng thức 1:**
$$\begin{aligned}
a^2 + ab + bc + ca &= (a + b)(a + c) \\
b^2 + ab + bc + ca &= (b + c)(b + a) \\
c^2 + ab + bc + ca &= (c + a)(c + b).
\end{aligned}$$

**2. Đẳng thức 2:**
$$(a + b)(b + c)(c + a) = (a + b + c)(ab + bc + ca) - abc \qquad (2.1)$$
Các dạng biến đổi tương đương khác:
$$(a + b)(b + c)(c + a) = a^2(b + c) + b^2(c + a) + c^2(a + b) + 2abc \qquad (2.2)$$
$$(a + b)(b + c)(c + a) = ab(a + b) + bc(b + c) + ca(c + a) + 2abc \qquad (2.3)$$
$$\frac{ab}{(a + c)(b + c)} + \frac{bc}{(b + a)(c + a)} + \frac{ca}{(c + b)(a + b)} + \frac{2abc}{(a + b)(b + c)(c + a)} = 1 \qquad (2.4)$$
$$\left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right) = (a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 1 \qquad (2.5)$$
Từ $(2.4)$: nếu $x, y, z > 0$ thỏa $xy + yz + zx + 2xyz = 1$, có thể đặt $(x, y, z) = \left(\dfrac{a}{b + c}, \dfrac{b}{c + a}, \dfrac{c}{a + b}\right)$ ($a, b, c > 0$); nếu $x^2 + y^2 + z^2 + 2xyz = 1$, có thể đặt $(x, y, z) = \left(\sqrt{\dfrac{ab}{(a + c)(b + c)}}, \sqrt{\dfrac{bc}{(b + a)(c + a)}}, \sqrt{\dfrac{ca}{(c + b)(a + b)}}\right)$ với $a, b, c > 0$.

**3. Đẳng thức 3:**
$$\begin{aligned}
a^2 + ab + b^2 + ab + bc + ca &= (a + b)(a + b + c) \\
b^2 + bc + c^2 + ab + bc + ca &= (b + c)(a + b + c) \\
c^2 + ca + a^2 + ab + bc + ca &= (c + a)(a + b + c).
\end{aligned}$$

**4. Đẳng thức 4 (đẳng thức tương đương):**
$$ab + bc + ca + abc = 4 \Leftrightarrow \frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2} = 1,$$
và dạng BĐT tương đương (với $a, b, c > 0$):
$$ab + bc + ca + abc \le 4 \Leftrightarrow \frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2} \ge 1.$$
Tương tự: $\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1} = 2 \Leftrightarrow ab + bc + ca + 2abc = 1$.

**5. Đẳng thức 5:**
$$(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a),$$
cùng hai dạng tương đương:
$$(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b + c)(ab + bc + ca) - 3abc,$$
$$(a + b + c)^3 = a^3 + b^3 + c^3 + 3[ab(a + b) + bc(b + c) + ca(c + a)] + 6abc.$$

**6. Một số đẳng thức khác:**
- Với $a, b, c$ đôi một khác nhau:
$$\frac{1}{a - b}\cdot\frac{1}{b - c} + \frac{1}{b - c}\cdot\frac{1}{c - a} + \frac{1}{c - a}\cdot\frac{1}{a - b} = 0 \qquad (6.1)$$
*(Chứng minh: quy đồng tử số được $(c - a) + (a - b) + (b - c) = 0$.)*
- Với $a, b, c$ đôi một khác nhau:
$$\frac{a + b}{a - b}\cdot\frac{b + c}{b - c} + \frac{b + c}{b - c}\cdot\frac{c + a}{c - a} + \frac{c + a}{c - a}\cdot\frac{a + b}{a - b} = -1 \qquad (6.2)$$
*(Chứng minh: đặt $x = \frac{a+b}{a-b}, y = \frac{b+c}{b-c}, z = \frac{c+a}{c-a}$, ta có $(x+1)(y+1)(z+1) = (x-1)(y-1)(z-1) \Rightarrow xy + yz + zx = -1$.)*
- Với $a, b, c > 0$ thỏa $abc = 1$:
$$\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1} = 1 \qquad (6.3)$$
*(Chứng minh: thay $1 = abc$ để quy về cùng mẫu $ab + b + 1$.)*

## II. Một số bài toán áp dụng

**Bài 1.** Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca = 3$. Chứng minh $\dfrac{a}{a^2 + 7} + \dfrac{b}{b^2 + 7} + \dfrac{c}{c^2 + 7} \le \dfrac{3}{8}$.

*Lời giải.* Áp dụng Đẳng thức 1 và BĐT Cauchy:
$$\frac{a}{a^2 + 7} = \frac{a}{a^2 + ab + bc + ca + 4} = \frac{a}{(a + b)(a + c) + 4} \le \frac{a}{4\sqrt{(a + b)(a + c)}} \le \frac{1}{8}\left(\frac{a}{a + b} + \frac{a}{a + c}\right).$$
Cộng vế theo vế ba đánh giá tương tự:
$$\frac{a}{a^2 + 7} + \frac{b}{b^2 + 7} + \frac{c}{c^2 + 7} \le \frac{1}{8}\left(\frac{a + b}{a + b} + \frac{b + c}{b + c} + \frac{c + a}{c + a}\right) = \frac{3}{8}.$$
Đẳng thức xảy ra khi $a = b = c = 1$.

**Bài 2.** Cho $a, b, c \ge 0$ thỏa mãn $(a + b)(b + c)(c + a) = 2$. Chứng minh $(a^2 + bc)(b^2 + ca)(c^2 + ab) \le 1$.

*Lời giải.* Giả sử $a \ge b \ge c \ge 0$. Khi đó $c^2 + ab \le bc + ab$ nên:
$$\begin{aligned}
(a^2 + bc)(b^2 + ca)(c^2 + ab) &\le (a^2 + bc)(b^2 + ca)(bc + ab) \\
&\le (a^2 + bc)\cdot\frac{1}{4}(b^2 + ca + bc + ab)^2 \\
&= (a^2 + bc)\cdot\frac{1}{4}(b + a)^2(b + c)^2 = \frac{a^2 + bc}{4(a + c)^2}(b + a)^2(b + c)^2(a + c)^2 = \frac{a^2 + bc}{(a + c)^2}.
\end{aligned}$$
Ta có $\dfrac{a^2 + bc}{(a + c)^2} \le 1 \Leftrightarrow bc \le 2ac + c^2$, luôn đúng do $a \ge b \ge c \ge 0$. Đẳng thức xảy ra khi $a = b = 1, c = 0$ và các hoán vị.

**Bài 3.** Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $(a + b)(b + c)(c + a) \ge (a + 1)(b + 1)(c + 1)$.

*Lời giải.* Áp dụng Đẳng thức 2 và BĐT Cauchy:
$$\begin{aligned}
(a + b)(b + c)(c + a) &= (a + b + c)(ab + bc + ca) - abc \\
&= (a + b + c)\frac{ab + bc + ca}{3} + \frac{a + b + c}{3}(ab + bc + ca) + \frac{1}{3}(a + b + c)(ab + bc + ca) - abc \\
&\ge (a + b + c)\cdot 1 + (ab + bc + ca)\cdot 1 + \frac{1}{3}\cdot 3 \cdot 3 - 1 \\
&= a + b + c + ab + bc + ca + abc + 1 = (a + 1)(b + 1)(c + 1).
\end{aligned}$$
Đẳng thức xảy ra khi $a = b = c = 1$.

**Bài 4.** Cho $a, b, c > 0$. Chứng minh:
$$ab\sqrt{ab} + bc\sqrt{bc} + ca\sqrt{ca} \le abc + \frac{1}{2}\sqrt[3]{\frac{(a^2 + bc)^2(b^2 + ca)^2(c^2 + ab)^2}{abc}}.$$

*Lời giải.* Theo Bunyakovsky, $\sum ab\sqrt{ab} \le \sqrt{(a^2b + b^2c + c^2a)(ab^2 + bc^2 + ca^2)}$. Ta chứng minh BĐT mạnh hơn bằng cách chia hai vế cho $abc$ và đặt $(x, y, z) = \left(\dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a}\right)$ ($x, y, z > 0$, $xyz = 1$). BĐT quy về:
$$\sqrt{(x + y + z)(xy + yz + zx)} \le 1 + \frac{1}{2}\sqrt[3]{(x + y)^2(y + z)^2(z + x)^2}.$$
Đặt $t = \sqrt[3]{(x + y)(y + z)(z + x)}$. Theo Đẳng thức 2 và $xyz = 1$:
$$(x + y + z)(xy + yz + zx) = t^3 + 1 = (t + 1)(t^2 - t + 1) \le \left(\frac{(t + 1) + (t^2 - t + 1)}{2}\right)^2 = \left(1 + \frac{1}{2}t^2\right)^2.$$
Lấy căn hai vế ta có đpcm. Đẳng thức xảy ra khi $a = b = c$.

**Bài 5.** Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{\sqrt{b^2 + bc + c^2}} + \dfrac{b}{\sqrt{c^2 + ca + a^2}} + \dfrac{c}{\sqrt{a^2 + ab + b^2}} \ge \dfrac{a + b + c}{\sqrt{ab + bc + ca}}$.

*Lời giải 1.* Theo Cauchy và Đẳng thức 3:
$$(a^2 + ab + b^2)(ab + bc + ca) \le \frac{1}{4}(a + b)^2(a + b + c)^2 \Rightarrow \frac{c}{\sqrt{a^2 + ab + b^2}} \ge \frac{2\sqrt{ab + bc + ca}}{a + b + c}\cdot\frac{c}{a + b}.$$
Cộng vòng quanh và dùng Schwarz:
$$\sum_{\text{cyc}} \frac{c}{\sqrt{a^2 + ab + b^2}} \ge \frac{2\sqrt{ab + bc + ca}}{a + b + c}\sum_{\text{cyc}}\frac{a^2}{ab + ac} \ge \frac{2\sqrt{ab + bc + ca}}{a + b + c}\cdot\frac{(a + b + c)^2}{2(ab + bc + ca)} = \frac{a + b + c}{\sqrt{ab + bc + ca}}.$$

*Lời giải 2.* Dùng $(a + b + c)(ab + bc + ca) = \sum_{\text{cyc}} a(b^2 + bc + c^2)$ và BĐT Hölder:
$$\left(\sum_{\text{cyc}} \frac{a}{\sqrt{b^2 + bc + c^2}}\right)^2 \left(\sum_{\text{cyc}} a(b^2 + bc + c^2)\right) \ge (a + b + c)^3 \Rightarrow \left(\sum_{\text{cyc}} \frac{a}{\sqrt{b^2 + bc + c^2}}\right)^2 \ge \frac{(a + b + c)^2}{ab + bc + ca}.$$
Đẳng thức xảy ra khi $a = b = c$.

**Bài 6.** Cho $a, b, c \ge 0$ thỏa $ab + bc + ca + abc = 4$. Chứng minh $\sqrt{a^2 + 8} + \sqrt{b^2 + 8} + \sqrt{c^2 + 8} \le a + b + c + 6$.

*Lời giải.* Theo Đẳng thức 4: $\dfrac{1}{a + 2} + \dfrac{1}{b + 2} + \dfrac{1}{c + 2} = 1$. Chú ý $\dfrac{12}{a + 2} + a - 2 = \dfrac{a^2 + 8}{a + 2}$, áp dụng BĐT Schwarz:
$$a + b + c + 6 = 12\left(\frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2}\right) + a + b + c - 6 = \sum_{\text{cyc}} \frac{a^2 + 8}{a + 2} \ge \frac{\left(\sum \sqrt{a^2 + 8}\right)^2}{a + b + c + 6}.$$
Suy ra $\sqrt{a^2 + 8} + \sqrt{b^2 + 8} + \sqrt{c^2 + 8} \le a + b + c + 6$. Đẳng thức xảy ra khi $a = b = c = 1$.
*(Nhận xét: Kỹ thuật tổng quát là xét $\frac{\alpha}{a + 2} + a - 2 = \frac{a^2 + \alpha - 4}{a + 2}$ rồi chọn $\alpha = 12$ để tổng vế trái khớp $a + b + c + 6$.)*

**Bài 7.** Cho $a, b, c > 0$ thỏa $a^2 + b^2 + c^2 + abc = 4$. Chứng minh $a + b + c \ge a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}$.

*Lời giải.* Từ $4 = a^2 + b^2 + c^2 + abc \ge ab + bc + ca + abc$, theo Đẳng thức 4 ta có $\dfrac{1}{a + 2} + \dfrac{1}{b + 2} + \dfrac{1}{c + 2} \ge 1$, suy ra $\dfrac{a}{a + 2} + \dfrac{b}{b + 2} + \dfrac{c}{c + 2} \le 1$.
Theo Schwarz:
$$1 \ge \sum_{\text{cyc}} \frac{a^2}{a^2 + 2a} \ge \frac{(a + b + c)^2}{a^2 + b^2 + c^2 + 2(a + b + c)} \Rightarrow a + b + c \ge ab + bc + ca.$$
Lại có $ab + bc + ca \ge a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}$ (Cauchy). Đẳng thức khi $a = b = c = 1$.

**Bài 8.** Chứng minh với mọi $a, b, c \in \mathbb{R}$: $(a^3 + b^3 + c^3 - 3abc)^2 \le (a^2 + b^2 + c^2)^3$.

*Lời giải.* Ta có $(a^3 + b^3 + c^3 - 3abc)^2 = (a + b + c)^2(a^2 + b^2 + c^2 - ab - bc - ca)^2$. Đặt $x = a^2 + b^2 + c^2$, $y = ab + bc + ca$ ($x \ge 0$, $x \ge y$), cần chứng minh $(x + 2y)(x - y)^2 \le x^3$.
- Nếu $x = 0$: BĐT đúng.
- Nếu $x > 0$: đặt $t = \dfrac{y}{x} \le 1$, BĐT thành $(1 + 2t)(1 - t)^2 \le 1 \Leftrightarrow t^2(2t - 3) \le 0$, luôn đúng vì $t \le 1$.
Đẳng thức xảy ra khi $a = b = c = 0$ hoặc $ab + bc + ca = 0$.

**Bài 9.** Cho $a, b, c > 0$ thỏa $abc = \dfrac{1}{8}$. Chứng minh $(a + b + c)^3\left(\dfrac{1}{a^3 + 1} + \dfrac{1}{b^3 + 1} + \dfrac{1}{c^3 + 1}\right) \ge 9$.

*Lời giải.* Theo Đẳng thức 5 và Cauchy: $(a + b)(b + c)(c + a) \ge 8abc = 1$, nên:
$$(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a) \ge (a^3 + 1) + (b^3 + 1) + (c^3 + 1).$$
Áp dụng BĐT Cauchy-Schwarz:
$$(a + b + c)^3\sum_{\text{cyc}}\frac{1}{a^3 + 1} \ge \left[\sum_{\text{cyc}}(a^3 + 1)\right]\left(\sum_{\text{cyc}}\frac{1}{a^3 + 1}\right) \ge 9.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{2}$.

**Bài 10.** Cho $a, b, c \in \mathbb{R}$ thỏa $abc = 1$. Chứng minh $\dfrac{1}{a^2 + 2b^2 + 3} + \dfrac{1}{b^2 + 2c^2 + 3} + \dfrac{1}{c^2 + 2a^2 + 3} \le \dfrac{1}{2}$.

*Lời giải.* Thay $a, b, c$ bởi $|a|, |b|, |c|$ không làm đổi giả thiết và vế trái, nên chỉ cần xét $a, b, c > 0$. Áp dụng Cauchy và Đẳng thức $(6.3)$:
$$\sum_{\text{cyc}} \frac{1}{(a^2 + b^2) + b^2 + 1 + 2} \le \sum_{\text{cyc}} \frac{1}{2ab + 2b + 2} = \frac{1}{2}\sum_{\text{cyc}} \frac{1}{ab + b + 1} = \frac{1}{2}.$$
Đẳng thức xảy ra khi $(a, b, c) = (1, 1, 1)$ hoặc $(-1, -1, 1)$ và các hoán vị.

**Bài 11.** Cho $a, b, c \in \mathbb{R}$ đôi một khác nhau. Chứng minh $\dfrac{a^3 - b^3}{(a - b)^3} + \dfrac{b^3 - c^3}{(b - c)^3} + \dfrac{c^3 - a^3}{(c - a)^3} \ge \dfrac{9}{4}$.

*Lời giải.* Rút gọn thành $\displaystyle\sum_{\text{cyc}} \dfrac{a^2 + b^2}{(a - b)^2} + \sum_{\text{cyc}} \dfrac{ab}{(a - b)^2} \ge \dfrac{9}{4}$.
Đặt $x = \dfrac{a + b}{a - b}, y = \dfrac{b + c}{b - c}, z = \dfrac{c + a}{c - a}$. Theo Đẳng thức $(6.2)$, $xy + yz + zx = -1$, nên:
$$x^2 + y^2 + z^2 = (x + y + z)^2 - 2(xy + yz + zx) \ge 2 \Rightarrow \sum_{\text{cyc}} \left(\frac{a + b}{a - b}\right)^2 \ge 2.$$
Từ đó:
- Trừ 1 vào mỗi số hạng: $\displaystyle\sum_{\text{cyc}} \dfrac{4ab}{(a - b)^2} \ge -1 \Rightarrow \sum_{\text{cyc}} \dfrac{ab}{(a - b)^2} \ge -\dfrac{1}{4}$.
- Cộng 1 vào mỗi số hạng: $\displaystyle\sum_{\text{cyc}} \dfrac{2(a^2 + b^2)}{(a - b)^2} \ge 5 \Rightarrow \sum_{\text{cyc}} \dfrac{a^2 + b^2}{(a - b)^2} \ge \dfrac{5}{2}$.

Cộng hai BĐT vừa tìm được cho tổng $\ge \dfrac{5}{2} - \dfrac{1}{4} = \dfrac{9}{4}$. Đẳng thức xảy ra khi $\dfrac{a + b}{a - b} + \dfrac{b + c}{b - c} + \dfrac{c + a}{c - a} = 0$.

**Bài 12 (VMO, 2008).** Cho $a, b, c \ge 0$ đôi một khác nhau. Chứng minh $\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2} \ge \dfrac{4}{ab + bc + ca}$.

*Lời giải 1.* Giả sử $a > b > c \ge 0$. Áp dụng Đẳng thức $(6.1)$ và BĐT $(x + y)^2 \ge 4xy$:
$$\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2} = \left(\frac{1}{a - b} + \frac{1}{b - c} + \frac{1}{c - a}\right)^2 \ge 4\frac{1}{a - b}\left(\frac{1}{b - c} + \frac{1}{c - a}\right) = \frac{4}{(a - c)(b - c)} \ge \frac{4}{ab + bc + ca}.$$

*Lời giải 2.* Giả sử $a > b > c \ge 0$:
$$(ab + bc + ca)\left(\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}\right) \ge ab\left(\frac{1}{(a - b)^2} + \frac{1}{b^2} + \frac{1}{a^2}\right) = 2 + \frac{ab}{(a - b)^2} + \frac{(a - b)^2}{ab} \ge 4.$$

## Một số bài tập tự luyện

**Bài 1.** Cho $a, b, c > 0$ thỏa $a + b + c = 3$. Chứng minh $\dfrac{a}{bc} + \dfrac{b}{ca} + \dfrac{c}{ab} + 1 \ge \dfrac{8}{3}\left(\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}\right)$.

**Bài 2.** Cho $a, b, c > 0$ thỏa $a + b + c = 3$. Chứng minh $\dfrac{bc}{\sqrt{a^2 + 3}} + \dfrac{ca}{\sqrt{b^2 + 3}} + \dfrac{ab}{\sqrt{c^2 + 3}} \le \dfrac{3}{2}$.

**Bài 3.** Cho $a, b, c > 0$. Chứng minh $9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca)$.

**Bài 4 (APMO, 1998).** Cho $a, b, c > 0$. Chứng minh $\left(1 + \dfrac{a}{b}\right)\left(1 + \dfrac{b}{c}\right)\left(1 + \dfrac{c}{a}\right) \ge 2\left(1 + \dfrac{a + b + c}{\sqrt[3]{abc}}\right)$.

**Bài 5.** Cho $a, b, c > 0$ thỏa $a^2 + b^2 + c^2 + abc = 4$. Chứng minh:
a) $a + b + c \le 3$; &emsp; b) $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge 3$; &emsp; c) $\left(\dfrac{a}{2a + bc}\right)^2 + \left(\dfrac{b}{2b + ca}\right)^2 + \left(\dfrac{c}{2c + ab}\right)^2 \ge \dfrac{1}{3}$.

**Bài 6.** Cho $a, b, c > 0$ thỏa $ab + bc + ca + abc = 4$. Chứng minh:
a) $a + b + c \ge 3$ *(Romania JBTST, 2014)*; &emsp; b) $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge a + b + c$; &emsp; c) $a + b + c \ge ab + bc + ca$ *(Indian IMO 1998, Việt Nam IMO 1996, India 1996)*.

**Bài 7 (India, 2002).** Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a + b}{a + c} + \dfrac{b + c}{b + a} + \dfrac{c + a}{c + b}$.

**Bài 8.** Cho $a, b, c > 0$ thỏa $ab + bc + ca + abc = 4$. Chứng minh $\dfrac{2}{3}\left(\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1}\right)^2 + \dfrac{4}{(a + 1)(b + 1)(c + 1)} \ge 2$.

**Bài 9.** Cho $a, b, c > 0$ thỏa $ab + bc + ca + abc = 4$. Chứng minh $(a + 1)\sqrt{(b + 1)(c + 1)} + (b + 1)\sqrt{(c + 1)(a + 1)} + (c + 1)\sqrt{(a + 1)(b + 1)} \ge a + b + c + 9$.

**Bài 10.** Cho $a, b, c > 0$ thỏa $a^2 + b^2 + c^2 + abc = 4$. Chứng minh $\dfrac{bc}{a} + \dfrac{ca}{b} + \dfrac{ab}{c} \ge a^2 + b^2 + c^2$.

**Bài 11.** Cho $a, b, c \ge 0$ thỏa $ab + bc + ca + abc = 4$. Chứng minh $\sqrt{a(a + 8)} + \sqrt{b(b + 8)} + \sqrt{c(c + 8)} \le a + b + c + 6$.

**Bài 12.** Cho $a, b, c > 0$ thỏa $ab + bc + ca + 2abc = 1$. Chứng minh $\dfrac{1}{4a^3 + 4b^3 + 3c} + \dfrac{1}{4b^3 + 4c^3 + 3a} + \dfrac{1}{4c^3 + 4a^3 + 3b} \le \dfrac{6}{5}$. *(Bản in gốc ghi lặp cùng một mẫu số ở cả ba phân thức.)*

**Bài 13.** Cho $a, b, c > 0$. Chứng minh $\dfrac{(b + c)(b^2 + ca)}{b^2 + bc + c^2} + \dfrac{(c + a)(c^2 + ab)}{c^2 + ca + a^2} + \dfrac{(a + b)(a^2 + bc)}{a^2 + ab + b^2} \ge \dfrac{4(ab + bc + ca)}{a + b + c}$.

**Bài 14.** Cho $a, b, c \in [1; 3]$ thỏa $a + b + c = 6$. Chứng minh $3(ab + bc + ca + 1) \ge a^3 + b^3 + c^3$.

**Bài 15 (JBMO TST, 2016).** Cho $a \ge b \ge 1 \ge c \ge 0$. Chứng minh: a) $2 \le ab + bc + ca \le 3$; &emsp; b) $\dfrac{24}{a^3 + b^3 + c^3} + \dfrac{25}{ab + bc + ca} \ge 14$.

**Bài 16.** Cho $a, b, c \in \mathbb{R}$ đôi một khác nhau. Chứng minh $(a^2 + b^2 + c^2)\left[\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}\right] \ge \dfrac{9}{4}$.
