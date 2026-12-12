---
layout: thtt_article
title: "Xung quanh bài toán về biểu thức giá trị nguyên"
slug: "01-xung-quanh-bai-toan-ve-bieu-thuc-gia-tri-nguyen"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 521
month: 11
year: 2020
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/521/01-xung-quanh-bai-toan-ve-bieu-thuc-gia-tri-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong quá trình biến đổi một biểu thức ra là số nguyên, thường cho ta một kết quả đẹp trong toán học. Tuy nhiên, việc chứng minh một biểu thức là số nguyên, hay tìm giá trị của biến để một biểu thức là số nguyên lại rất phong phú. Để giải các bài toán biểu thức về số nguyên phải kết hợp giữa việc biến đổi đại số với các kiến thức về số học. Bài viết này giới thiệu với bạn đọc một số bài toán xung quanh bài toán về biểu thức có giá trị là số nguyên.

### I. CHỨNG MINH PHÂN THỨC ĐẠI SỐ LÀ SỐ NGUYÊN

**Bài 1.1.** *Chứng minh với mọi $x \in \mathbb{Z}$ thì biểu thức sau nhận giá trị nguyên*
$$P(x) = 1985 \cdot \frac{x^3}{3} + 1979 \cdot \frac{x^2}{2} + 5 \cdot \frac{x}{6}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
P(x) &= \left(1983 \cdot \frac{x^3}{3} + 989x^2 + x\right) + \frac{2x^3}{3} + \frac{x^2}{2} - \frac{x}{6} \\
&= (661x^3 + 989x^2 + x) + \frac{4x^3 + 3x^2 - x}{6} \\
&= (661x^3 + 989x^2 + x) + \frac{3x^2(x+1) + x(x-1)(x+1)}{6}.
\end{aligned}$$
Vì $3x^2(x+1) \;\vdots\; 6$ và $x(x-1)(x+1) \;\vdots\; 6$ với mọi $x \in \mathbb{Z}$ nên giá trị của $P(x)$ luôn là số nguyên.

*Nhận xét.* Tách biểu thức $P(x)$ thành biểu thức nguyên và phân thức, dựa vào dấu hiệu chia hết chứng minh phân thức có giá trị là số nguyên.

**Bài 1.2.** *Cho $P = \dfrac{(3^4+4)(7^4+4)(11^4+4)\dots(103^4+4)}{(1^4+4)(5^4+4)(9^4+4)\dots(101^4+4)}$. Chứng minh rằng $P$ là số nguyên.*

**Lời giải.** Ta có:
$$n^4 + 4 = (n^2+2)^2 - (2n)^2 = (n^2 - 2n + 2)(n^2 + 2n + 2);$$
$$(n+2)^2 - 2(n+2) + 2 = n^2 + 2n + 2.$$
Cho $n = 1, 3, 5, \dots$ ta có:
$$\begin{aligned}
P &= \frac{(3^2 - 2\cdot 3 + 2)(3^2 + 2\cdot 3 + 2)}{(1^2 - 2\cdot 1 + 2)(1^2 + 2\cdot 1 + 2)} \cdots \frac{(103^2 - 2\cdot 103 + 2)(103^2 + 2\cdot 103 + 2)}{(101^2 - 2\cdot 101 + 2)(101^2 + 2\cdot 101 + 2)} \\
&= \frac{103^2 + 2\cdot 103 + 2}{1^2 - 2\cdot 1 + 2} = 10817.
\end{aligned}$$
Vậy $P$ là số nguyên.

*Nhận xét.* Rút gọn biểu thức dựa vào hằng đẳng thức đáng nhớ. Ta có thể giải bài toán tổng quát với biểu thức:
$$P = \frac{(3^4+4)(7^4+4)(11^4+4)\dots\left[(4n-1)^4+4\right]}{(1^4+4)(5^4+4)(9^4+4)\dots\left[(4n-3)^4+4\right]}, \quad (n \in \mathbb{N}^*).$$

**Bài 1.3.** *Cho biểu thức*
$$A = \frac{x^4(y-z) + y^4(z-x) + z^4(x-y)}{(x+y)^2 + (y+z)^2 + (z+x)^2},$$
*trong đó $x, y, z \in \mathbb{Z}$ và $x > y > z$. Chứng minh $A$ là số nguyên dương.*

**Lời giải.** Xét tử số của biểu thức $A$:
$$\begin{aligned}
x^4(y-z) + y^4(z-x) + z^4(x-y) &= x^4(y-x+x-z) + y^4(z-x) + z^4(x-y) \\
&= (x-y)(z^4-x^4) + (z-x)(y^4-x^4) \\
&= (x-y)(z-x)\left[(z+x)(z^2+x^2) - (x+y)(x^2+y^2)\right] \\
&= (x-y)(x-z)(y-z)\left[x^2+y^2+z^2+xy+xz+yz\right] \\
&= \frac{1}{2}(x-y)(x-z)(y-z)\left[(x+y)^2+(y+z)^2+(z+x)^2\right].
\end{aligned}$$
Do $x > y > z$ nên $A = \dfrac{1}{2}(x-y)(x-z)(y-z) > 0$. Mà trong ba số nguyên $x, y, z$ có ít nhất hai số cùng tính chẵn lẻ. Do đó có ít nhất một trong các hiệu $x-y, x-z, y-z$ là số chẵn. Suy ra $A$ là số nguyên dương.

**Bài 1.4.** *Với $a, b, c$ là các số thực thỏa mãn điều kiện: $ab+bc+ca = abc+a+b+c$, $3+ab \neq 2a+b$, $3+bc \neq 2b+c$, $3+ca \neq 2c+a$. Chứng minh rằng biểu thức sau là số nguyên*
$$P = \frac{1}{3+ab-(2a+b)} + \frac{1}{3+bc-(2b+c)} + \frac{1}{3+ac-(2c+a)}.$$

**Lời giải.** Từ $ab+bc+ca = abc+a+b+c \Leftrightarrow (1-a)(1-b)(1-c) = 1$, ta có:
$$\begin{aligned}
P &= \frac{1}{1+(1-a)+(1-a)(1-b)} + \frac{1}{1+(1-b)+(1-b)(1-c)} + \frac{1}{1+(1-c)+(1-c)(1-a)} \\
&= \frac{1}{1+(1-a)+(1-a)(1-b)} + \frac{1-a}{(1-a)+(1-a)(1-b)+1} + \frac{(1-a)(1-b)}{(1-a)(1-b)+1+(1-a)} \\
&= \frac{1+(1-a)+(1-a)(1-b)}{1+(1-a)+(1-a)(1-b)} = 1.
\end{aligned}$$
Vậy biểu thức $P$ là số nguyên.

**Bài 1.5.** *Cho $a, b, c$ thỏa mãn đẳng thức $abc^2 = 1$. Chứng minh biểu thức*
$$P = \frac{1}{1+a+ab+abc} + \frac{1}{1+b+bc+bc^2} + \frac{1}{1+c+c^2+c^2a} + \frac{1}{1+c+ca+cab}$$
*là số nguyên.*

**Lời giải.** Ta có:
$$\begin{aligned}
P &= \frac{1}{1+a+ab+abc} + \frac{a}{a(1+b+bc+bc^2)} + \frac{ab}{ab(1+c+c^2+c^2a)} + \frac{abc}{abc(1+c+ca+cab)} \\
&= \frac{1}{1+a+ab+abc} + \frac{a}{a+ab+abc+1} + \frac{ab}{ab+abc+1+a} + \frac{abc}{abc+1+a+ab} \\
&= \frac{1+a+ab+abc}{1+a+ab+abc} = 1.
\end{aligned}$$
Vậy biểu thức $P$ là số nguyên.

*Nhận xét.* Giống như bài 1.4, trong bài này ta đã dựa vào giả thiết biến đổi bốn phân thức đã cho có cùng mẫu. Từ đó chứng tỏ được biểu thức đã cho là số nguyên.

**Bài 1.6.** *Chứng minh rằng với mọi $n \in \mathbb{N}^*$, $n > 1$ thì giá trị của biểu thức $A = \dfrac{3n^2}{2n^2+n-1} + \dfrac{1}{n+1}$ không thể là một số tự nhiên.*

**Lời giải.** Ta có:
$$A = \frac{3n^2}{2n^2+n-1} + \frac{1}{n+1} = \frac{3n^2}{(n+1)(2n-1)} + \frac{1}{n+1} = \frac{3n^2+2n-1}{(n+1)(2n-1)} = \frac{(n+1)(3n-1)}{(n+1)(2n-1)} = \frac{3n-1}{2n-1}.$$

*Cách 1.* Giả sử $A$ có giá trị là một số tự nhiên thì $(3n-1) \;\vdots\; (2n-1)$ (với $n \in \mathbb{N}, n > 1$). Suy ra:
$$(6n-2) \;\vdots\; (2n-1) \Leftrightarrow \left[3(2n-1)+1\right] \;\vdots\; (2n-1) \Leftrightarrow 1 \;\vdots\; (2n-1): \text{ vô lí vì } 2n-1 > 1 \text{ (do } n > 1\text{)}.$$
Vậy giá trị biểu thức $A$ không thể là số tự nhiên.

*Cách 2.* $A = \dfrac{3n-1}{2n-1} = 1 + \dfrac{n}{2n-1}$. Với $n \in \mathbb{N}, n > 1$ thì $0 < n < 2n-1 \Rightarrow 0 < \dfrac{n}{2n-1} < 1$. Do đó $\dfrac{n}{2n-1}$ không là số nguyên, suy ra $A$ không thể là số tự nhiên.

*Nhận xét.* Cách giải thứ nhất sử dụng phương pháp phản chứng, cách giải thứ hai sử dụng phương pháp tách biểu thức đã cho thành một biểu thức nguyên và một biểu thức không là số nguyên.

**Bài 1.7.** *Cho biểu thức $M = \dfrac{(x+y)^2}{x^3+xy^2-x^2y-y^3}$ với $x, y$ là hai số nguyên dương phân biệt. Chứng minh rằng $M$ không thể nhận giá trị nguyên.*

**Lời giải.** Ta có $M = \dfrac{(x+y)^2}{(x-y)(x^2+y^2)}$, với $x \neq y$.

Giả sử $M = \dfrac{(x+y)^2}{(x-y)(x^2+y^2)} \in \mathbb{Z}$
$$\Rightarrow \frac{(x+y)^2}{x^2+y^2} \in \mathbb{Z}^+ \Rightarrow 1 + \frac{2xy}{x^2+y^2} \in \mathbb{Z}^+ \Rightarrow \frac{2xy}{x^2+y^2} \in \mathbb{Z}^+ \Rightarrow 2xy \ge x^2+y^2 \Rightarrow x = y \text{ (vô lý)}.$$
Vậy $M$ không thể nhận giá trị là số nguyên.

---

### II. TÌM GIÁ TRỊ CÁC BIẾN ĐỂ CHO BIỂU THỨC NHẬN GIÁ TRỊ LÀ SỐ NGUYÊN

**Bài 2.1.** *Cho biểu thức*
$$P = \left[\frac{3}{2} - \left(x^4 - \frac{x^4+1}{x^2+1}\right) \cdot \frac{x^3 - x(4x-1) - 4}{x^7 + 6x^6 - x - 6}\right] : \frac{x^2 + 29x + 78}{3x^2 + 12x - 36}.$$
*Tìm tất cả các giá trị nguyên của $x$ sao cho $P$ có giá trị là số nguyên.*

**Lời giải.** ĐK: $x \neq -3;\; x \neq -26;\; x \neq 2;\; x \neq -6;\; x \neq \pm 1$.
$$\begin{aligned}
P &= \left[\frac{3}{2} - \frac{x^6+x^4-x^4-1}{x^2+1} \cdot \frac{x^2(x-4)+(x-4)}{(x+6)(x^6-1)}\right] \cdot \frac{3(x-2)(x+6)}{(x+3)(x+26)} \\
&= \left[\frac{3}{2} - \frac{x^6-1}{x^2+1} \cdot \frac{(x^2+1)(x-4)}{(x+6)(x^6-1)}\right] \cdot \frac{3(x-2)(x+6)}{(x+3)(x+26)} \\
&= \left[\frac{3}{2} - \frac{x-4}{x+6}\right] \cdot \frac{3(x-2)(x+6)}{(x+3)(x+26)} \\
&= \frac{x+26}{2(x+6)} \cdot \frac{3(x-2)(x+6)}{(x+3)(x+26)} = \frac{3(x-2)}{2(x+3)}.
\end{aligned}$$
Để cho $P = \dfrac{3(x-2)}{2(x+3)}$ là số nguyên khi
$$3(x-2) \;\vdots\; 2(x+3) \Rightarrow 3(x-2) \;\vdots\; (x+3) \Leftrightarrow 3(x+3)-15 \;\vdots\; (x+3)$$
$$\Leftrightarrow 15 \;\vdots\; (x+3) \Leftrightarrow x+3 \in \{\pm 1;\; \pm 3;\; \pm 5;\; \pm 15\} \Leftrightarrow x \in \{-2;\; -4;\; 0;\; -6;\; 2;\; -8;\; 12;\; -18\}.$$
Kết hợp điều kiện và thử lại để giá trị biểu thức $P$ nguyên khi $x \in \{-2;\; -4;\; 0;\; -8;\; 12;\; -18\}$.

*Nhận xét.* Khi tìm giá trị của biến để biểu thức có giá trị là số nguyên cần chú ý điều kiện tồn tại biểu thức, kết hợp với việc thử lại.

**Bài 2.2.** *Cho biểu thức*
$$P = \left(\frac{x^2+3x}{x^3+3x^2+9x+27} + \frac{3}{x^2+9}\right) : \left(\frac{1}{x-3} - \frac{6x}{x^3-3x^2+9x-27}\right).$$
*Tìm các giá trị nguyên của $x$ để $P$ có giá trị là số nguyên tố.*

**Lời giải.** ĐK: $x \neq \pm 3$. Ta có:
$$\begin{aligned}
P &= \left[\frac{x(x+3)}{(x+3)(x^2+9)} + \frac{3}{x^2+9}\right] : \left[\frac{1}{x-3} - \frac{6x}{(x-3)(x^2+9)}\right] \\
&= \frac{x+3}{x^2+9} : \frac{x^2+9-6x}{(x-3)(x^2+9)} = \frac{x+3}{x^2+9} \cdot \frac{(x-3)(x^2+9)}{(x-3)^2} \\
&= \frac{x+3}{x-3} = 1 + \frac{6}{x-3}.
\end{aligned}$$
Với $x \in \mathbb{Z}$ để $P$ là số nguyên thì $x-3 \in \text{Ư}(6),\; x \neq \pm 3 \Leftrightarrow x-3 \in \{-6;\; -3;\; -2;\; -1;\; 1;\; 2;\; 3;\; 6\},\; x \neq \pm 3 \Leftrightarrow x \in \{0;\; 1;\; 2;\; 4;\; 5;\; 6;\; 9\}$.

Mà $P$ là số nguyên tố nên chỉ có các giá trị sau thỏa mãn $x \in \{4;\; 6;\; 9\}$.

*Nhận xét.* Khi tìm giá trị của biến để biểu thức nguyên tố, cần đối chiếu với điều kiện xác định của biểu thức và thử lại.

**Bài 2.3.** *Tìm tất cả các số hữu tỉ $a$ sao cho $\lvert 4a - 2 \rvert \le 1$, đồng thời giá trị $P = \dfrac{4a-1}{27a^4}$ là số nguyên.*

**Lời giải.** Từ $\lvert 4a - 2 \rvert \le 1 \Leftrightarrow \dfrac{1}{4} \le a \le \dfrac{3}{4}$.

*Cách 1.* Ta có $P$ là số nguyên không âm.
- Xét $P = 0$, suy ra $a = \dfrac{1}{4}$.
- Xét $P = \dfrac{4a-1}{27a^4} \ge 1 \Leftrightarrow 27a^4 - 4a + 1 \le 0 \Leftrightarrow (3a-1)^2(3a^2+2a+1) \le 0$.

Vì $3a^2 + 2a + 1 = 3\left(a+\dfrac{1}{3}\right)^2 + \dfrac{2}{3} > 0$ nên $3a-1 = 0 \Leftrightarrow a = \dfrac{1}{3}$. Vậy $a \in \left\{\dfrac{1}{4};\; \dfrac{1}{3}\right\}$.

*Cách 2.* Nếu $a \ge \dfrac{1}{4}$ thì $P \ge 0$. $P = 0$ khi và chỉ khi $a = \dfrac{1}{4}$.

Xét trường hợp $a > \dfrac{1}{4}$. Từ giả thiết, đặt $P = k$ ($k$ nguyên dương). Đặt $k = \dfrac{1}{h}$, $0 < h \le 1$. Ta có:
$$\frac{4a-1}{27a^4} = \frac{1}{h} \Leftrightarrow 27a^4 - 4ah + h = 0$$
$$\Leftrightarrow 81a^4 - 18a^2 + 1 + 18a^2 - 12ah + 3h - 1 = 0$$
$$\Leftrightarrow (9a^2-1)^2 + 2(9a^2-6a+1) + 12a - 12ah + 3h - 3 = 0$$
$$\Leftrightarrow (9a^2-1)^2 + 2(3a-1)^2 + 3(4a-1)(1-h) = 0 \quad (1).$$
Với $0 < h \le 1, a > \dfrac{1}{4}$ thì các hạng tử của vế trái của $(1)$ không âm. Vậy đẳng thức $(1)$ xảy ra khi:
$$\begin{cases} 9a^2 - 1 = 0 \\ 3a - 1 = 0 \\ 3(4a-1)(1-h) = 0 \end{cases} \Leftrightarrow \begin{cases} h = 1 \\ a = \dfrac{1}{3}, \end{cases}$$
thỏa mãn $\dfrac{1}{4} < a \le \dfrac{3}{4}$. Vậy $a \in \left\{\dfrac{1}{4};\; \dfrac{1}{3}\right\}$.

*Nhận xét.* Trong hai cách giải, cách giải thứ nhất dễ hơn nhưng khó khăn trong cách thứ nhất là việc phân tích đa thức bậc 4 thành nhân tử.

**Bài 2.4.** *Tìm các số nguyên $x, y$ không nhỏ hơn $2$ sao cho biểu thức $P = \dfrac{xy-1}{(x-1)(y-1)}$ là số nguyên.*

**Lời giải.** Ta có:
$$P = \frac{xy-1}{(x-1)(y-1)} = \frac{(x-1)(y-1)+x-1+y-1}{(x-1)(y-1)} = 1 + \frac{1}{x-1} + \frac{1}{y-1}.$$
Ta có: $x \ge 2, y \ge 2 \Rightarrow 0 < \dfrac{1}{x-1} \le 1,\; 0 < \dfrac{1}{y-1} \le 1$.

Suy ra: $\begin{cases} 1 < P \le 3 \\ P \in \mathbb{Z} \end{cases} \Rightarrow P \in \{2;\; 3\}$.

- Với $P = 2$, ta có:
$$\frac{1}{x-1} + \frac{1}{y-1} = 1 \Leftrightarrow (x-1)(y-1)-(x-1)-(y-1) = 0 \Leftrightarrow (x-2)(y-2) = 1 \Leftrightarrow \begin{cases} x-2 = 1 \\ y-2 = 1 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 3. \end{cases}$$
- Với $P = 3$, ta có:
$$\frac{1}{x-1} + \frac{1}{y-1} = 2 \Leftrightarrow 2(x-1)(y-1)-(x-1)-(y-1) = 0 \Leftrightarrow (2x-3)(2y-3) = 1 \Leftrightarrow \begin{cases} 2x-3 = 1 \\ 2y-3 = 1 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = 2. \end{cases}$$
Vậy các cặp $(x, y)$ cần tìm là: $(3; 3),\; (2; 2)$.

*Nhận xét.* Từ đề bài giới hạn giá trị nguyên của biểu thức. Từ đó tìm các giá trị của biến để biểu thức có giá trị là số nguyên.

**Bài 2.5.** *Tìm $x, y \in \mathbb{Z}^+$ sao cho $\dfrac{2x+1}{y}$ và $\dfrac{2y+1}{x}$ đều là số nguyên.*

**Lời giải.** Vì $x, y$ có vai trò như nhau nên giả sử $x \ge y \ge 1$. Theo đề bài ta có $(2y+1) \;\vdots\; x,\; (2x+1) \;\vdots\; y \Rightarrow 2y+1 = kx\; (k \in \mathbb{Z}^+)$. Mà $x \ge y \Rightarrow 2y+1 = kx \ge ky \Rightarrow ky \le 2y+1 \le 3y \Rightarrow k \le 3$. Suy ra $k \in \{1;\; 2;\; 3\}$.
- Với $k = 1 \Rightarrow 2y+1 = x$, mà $2x+1 \;\vdots\; y \Rightarrow 2(2y+1)+1 \;\vdots\; y \Leftrightarrow 3 \;\vdots\; y \Leftrightarrow y \in \{1;\; 3\}$. Nếu $y = 1 \Rightarrow x = 3$; nếu $y = 3 \Rightarrow x = 7$.
- Với $k = 2 \Rightarrow 2y+1 = 2x$ (loại).
- Với $k = 3 \Rightarrow 2y+1 = 3x \ge 3y \Rightarrow 1 \ge y \Rightarrow 1 = y$. Do đó $x = y = 1$.

Bài toán có các cặp $(x, y)$ cần tìm là: $(3; 1),\; (1; 3),\; (3; 7),\; (7; 3),\; (1; 1)$.

**Bài 2.6.** *Cho $x, y$ là các số thực sao cho $x + \dfrac{1}{y}$ và $y + \dfrac{1}{x}$ đều là các số nguyên. Tìm $n \in \mathbb{Z}^+$ sao cho $x^n y^n + \dfrac{1}{x^n y^n}$ là số nguyên.*

**Lời giải.** Ta có $\left(x + \dfrac{1}{y}\right)\left(y + \dfrac{1}{x}\right) = xy + \dfrac{1}{xy} + 2 \in \mathbb{Z}$, nên $xy + \dfrac{1}{xy} \in \mathbb{Z}$. Suy ra:
$$\left(xy + \frac{1}{xy}\right)^2 = x^2 y^2 + \frac{1}{x^2 y^2} + 2 \in \mathbb{Z}.$$
Do đó $x^2 y^2 + \dfrac{1}{x^2 y^2} \in \mathbb{Z}$. Ta chứng minh $x^n y^n + \dfrac{1}{x^n y^n} \in \mathbb{Z}$ bằng quy nạp theo $n \in \mathbb{N}^*$.

Với $n = 1;\; 2$ mệnh đề đúng. Giả sử mệnh đề đúng với $n \le k$, với $k \ge 2$. Xét $n = k+1$, ta có:
$$x^{k+1}y^{k+1} + \frac{1}{x^{k+1}y^{k+1}} = \left(x^k y^k + \frac{1}{x^k y^k}\right)\left(xy + \frac{1}{xy}\right) - \left(x^{k-1}y^{k-1} + \frac{1}{x^{k-1}y^{k-1}}\right).$$
Vì $xy + \dfrac{1}{xy} \in \mathbb{Z};\; x^k y^k + \dfrac{1}{x^k y^k} \in \mathbb{Z};\; x^{k-1}y^{k-1} + \dfrac{1}{x^{k-1}y^{k-1}} \in \mathbb{Z}$, suy ra $x^{k+1}y^{k+1} + \dfrac{1}{x^{k+1}y^{k+1}} \in \mathbb{Z}$. Vậy mệnh đề đúng với $n = k+1$. Do đó $x^n y^n + \dfrac{1}{x^n y^n} \in \mathbb{Z}$ với mọi $n \in \mathbb{N}^*$.

**Bài 2.7.** *Tìm các số nguyên dương $a, b, c$ sao cho $\dfrac{(ab-1)(bc-1)(ca-1)}{abc}$ là một số nguyên.*

**Lời giải.** Để biểu thức là số nguyên
$$\begin{aligned}
&\Leftrightarrow (ab-1)(bc-1)(ca-1) \;\vdots\; abc \\
&\Rightarrow (ab-1)(bc-1)(ca-1) \;\vdots\; ac \\
&\Rightarrow (ab-1)(bc-1) \;\vdots\; ac \quad (\text{vì } (ac-1, ac) = 1) \\
&\Rightarrow (ab^2c - ab - bc + 1) \;\vdots\; ac \Leftrightarrow (ab + bc - 1) \;\vdots\; ac \\
&\Rightarrow \begin{cases} (ab+bc-1) \;\vdots\; a \\ (ab+bc-1) \;\vdots\; c \end{cases} \Rightarrow \begin{cases} bc-1 \;\vdots\; a \\ ab-1 \;\vdots\; c. \end{cases}
\end{aligned}$$
Lập luận tương tự ta có: $ab-1 \;\vdots\; c,\; bc-1 \;\vdots\; a,\; ca-1 \;\vdots\; b \quad (1)$.

- Nếu $b = c$: từ $(1) \Rightarrow ac-1 \;\vdots\; c \Rightarrow 1 \;\vdots\; c \Rightarrow b = c = 1$. Từ $(1) \Rightarrow ab-1 \;\vdots\; b \Rightarrow 1 \;\vdots\; b \Rightarrow b = c = 1$. Lập luận tương tự ta có trong 3 số $a, b, c$ có hai số bằng nhau và bằng $1$.
- Xét 3 số $a, b, c$ khác nhau. Do vai trò $a, b, c$ như nhau nên ta có thể giả sử $a > b > c \ge 2$. Ta có:
$$(ab-1)(bc-1)(ca-1) \;\vdots\; abc \Leftrightarrow abc(abc-a-b-c) + (ab+bc+ca-1) \;\vdots\; abc$$
$$\Leftrightarrow (ab+bc+ca-1) \;\vdots\; abc \Rightarrow (ab+bc+ca-1) \ge abc.$$
Ta có: $a - c \ge 2 \Rightarrow b(a-c) \ge 2b > 4 \Rightarrow ab - bc > 4 \Rightarrow bc < ab - 4$.
Ta có: $b - c \ge 1 \Rightarrow a(b-c) \ge a > 2 \Rightarrow ac < ab - 2$.
Vậy $abc \le ab+bc+ca-1 < ab + ab - 4 + ab - 2 - 1 < 3ab \Rightarrow abc < 3ab \Rightarrow 2 \le c < 3 \Rightarrow c = 2$.
Từ $(ab+bc+ca-1) \;\vdots\; abc \Rightarrow (ab+2b+2a-1) \;\vdots\; 2ab \Rightarrow ab+(2b+2a-1) \;\vdots\; ab \Rightarrow 2b+2a-1 \;\vdots\; ab \Rightarrow 2b+2a+1 > ab$.
Từ $a > b \Rightarrow a \ge b+1 \Rightarrow 2a \ge 2b+2 \Rightarrow 2a > 2b+1$.
Do đó: $ab < 2b+2a+1 < 2a+2a \Rightarrow 2 < b < 4 \Rightarrow b = 3$.
Từ $b = 3, c = 2$ và $bc-1 \;\vdots\; a \Rightarrow 3\cdot 2 - 1 \;\vdots\; a \Rightarrow a = 5$.
Suy ra bộ $(a, b, c)$ là $(5; 3; 2)$. Vậy các bộ số nguyên $(a, b, c)$ cần tìm là:
- Trong 3 số $a, b, c$ có 2 số bằng nhau và bằng $1$, số còn lại là số nguyên dương.
- $(a, b, c) = (5; 3; 2)$ và các hoán vị của nó.

*Nhận xét.* Trong lời giải ta đã sử dụng phép chia hết và vai trò của các biến như nhau để giới hạn các giá trị của biến.

**Bài 2.8.** *Tìm tất cả các cặp số nguyên dương $(x, y)$ sao cho giá trị biểu thức $\dfrac{x^2+y^2}{x-y}$ là số nguyên và là ước của $1995$.*

**Lời giải.** Ta chỉ cần tìm các cặp số nguyên dương $(x, y)$ sao cho $x > y \ge 1$. Khi đó $x^2+y^2 = k(x-y)$, $k$ là ước của $1995$, $1995 = 3 \cdot 5 \cdot 7 \cdot 19$. Xét các trường hợp sau:
a) Với $k = 1$, ta có $x^2+y^2 = x-y$, không tìm được cặp $(x, y)$ nguyên dương thỏa mãn đề bài.
b) Với $k = 5$, ta có $x^2+y^2 = 5(x-y) \Leftrightarrow (2x-5)^2 + (2y+5)^2 = 50$. Phương trình có nghiệm $(x, y)$ là: $(3; 1),\; (2; 1)$.
c) Với $k = 5^t m,\; t \in \{0;\; 1\},\; m \in \{3;\; 7;\; 19;\; 3\cdot 7;\; 3\cdot 19;\; 7\cdot 19;\; 3\cdot 7\cdot 19\}$. Ta có: $x_1^2 + y_1^2 = 5^t(x_1 - y_1)$ với $x = mx_1,\; y = my_1,\; x_1 > y_1 \ge 1$.
Nếu $t = 0$, ta trở về trường hợp a), phương trình vô nghiệm.
Nếu $t = 1$, ta trở về trường hợp b), phương trình có nghiệm $(x_1, y_1)$ là: $(3; 1),\; (2; 1)$.

Vậy các cặp số nguyên dương $(x, y)$ thỏa mãn bài toán là: $(3m; m),\; (m; 3m),\; (2m; m),\; (m; 2m)$ với $m \in \{1;\; 3;\; 7;\; 19;\; 3\cdot 7;\; 3\cdot 19;\; 7\cdot 19;\; 3\cdot 7\cdot 19\}$.

*Nhận xét.* Lời giải xét các trường hợp giá trị nguyên của biểu thức dựa vào các ước của $1995$. Khi kết luận bài toán ta hoán vị giá trị $x$ và $y$.

**Bài 2.9.** *Tìm tất cả các bộ số hữu tỉ dương sắp thứ tự $(x, y, z)$ sao cho các số $x + \dfrac{1}{y},\; y + \dfrac{1}{z},\; z + \dfrac{1}{x}$ đều là các số nguyên dương.*

**Lời giải.** Đặt $x = \dfrac{a}{b},\; y = \dfrac{c}{d},\; z = \dfrac{e}{f}$, với $a, b, c, d, e, f \in \mathbb{Z}^+$, $(a, b) = (c, d) = (e, f) = 1$.

Vì $x + \dfrac{1}{y} = \dfrac{a}{b} + \dfrac{d}{c} \in \mathbb{Z}^+ \Rightarrow \dfrac{ac+bd}{bc} \in \mathbb{Z}^+ \Rightarrow \begin{cases} (ac+bd) \;\vdots\; b \\ (ac+bd) \;\vdots\; c \end{cases} \Rightarrow \begin{cases} ac \;\vdots\; b \\ bd \;\vdots\; c \end{cases} \Rightarrow \begin{cases} c \;\vdots\; b \\ b \;\vdots\; c \end{cases}$ (do $(a, b) = (c, d) = 1$).

Suy ra $b = c$. Tương tự có $d = e$ và $f = a$. Do đó $x = \dfrac{a}{c},\; y = \dfrac{c}{e},\; z = \dfrac{e}{a}$. Suy ra:
$$x + \frac{1}{y} = \frac{a}{c} + \frac{e}{c} \in \mathbb{Z}^+ \Rightarrow (a+e) \;\vdots\; c \Rightarrow (a+c+e) \;\vdots\; c.$$
Tương tự $(a+c+e) \;\vdots\; a,\; (a+c+e) \;\vdots\; e$. Do $a, c$ và $e$ đôi một nguyên tố cùng nhau. Suy ra $(a+c+e) \;\vdots\; ace \Rightarrow a+c+e = ace \cdot k\; (k \in \mathbb{Z}^+)$.

Ta giả sử $e = \max\{a, c, e\}$. Khi đó
$$ace \cdot k = a+c+e \le 3e \quad (1) \Rightarrow ack \le 3 \Rightarrow k \in \{1;\; 2;\; 3\}.$$
- Với $k = 3$ thì từ $(1)$ suy ra $a = c = 1,\; 3e = e+2 \Rightarrow e = 1$. Từ đó $(x, y, z) = (1; 1; 1)$.
- Với $k = 2$ thì từ $(1)$ suy ra $2ac \le 3 \Rightarrow a = c = 1$. Suy ra $2e = e+2 \Rightarrow e = 2$. Từ đó $(x, y, z) = \left(1; \dfrac{1}{2}; 2\right)$ và các hoán vị theo thứ tự $\left(\dfrac{1}{2}; 2; 1\right),\; \left(2; 1; \dfrac{1}{2}\right)$.
- Với $k = 1$ thì từ $(1)$ suy ra $ac \le 3$, khi đó $a = 1$ hoặc $c = 1$.
  - Nếu $a = 1$, ta có $ce = c+e+1$. Với $c = 1$ thì $e = e+2$ (vô lý). Với $c = 2$ thì $2e = e+3 \Rightarrow e = 3$. Từ đó $(x, y, z) = \left(\dfrac{1}{2}; \dfrac{2}{3}; 3\right)$ và các hoán vị theo thứ tự $\left(\dfrac{2}{3}; 3; \dfrac{1}{2}\right),\; \left(3; \dfrac{1}{2}; \dfrac{2}{3}\right)$. Với $c = 3$ thì $3e = e+4 \Rightarrow e = 2$ (mâu thuẫn với $c \le e$).
  - Nếu $c = 1$, tương tự tìm được $a = 2$ và $e = 3$. Từ đó $(x, y, z) = \left(2; \dfrac{1}{3}; \dfrac{3}{2}\right)$ và các hoán vị theo thứ tự $\left(\dfrac{1}{3}; \dfrac{3}{2}; 2\right),\; \left(\dfrac{3}{2}; 2; \dfrac{1}{3}\right)$.

Vậy các bộ $(x, y, z)$ là: $(1; 1; 1),\; \left(1; \dfrac{1}{2}; 2\right),\; \left(\dfrac{1}{2}; 2; 1\right),\; \left(2; 1; \dfrac{1}{2}\right),\; \left(\dfrac{1}{2}; \dfrac{2}{3}; 3\right),\; \left(\dfrac{2}{3}; 3; \dfrac{1}{2}\right),\; \left(3; \dfrac{1}{2}; \dfrac{2}{3}\right),\; \left(2; \dfrac{1}{3}; \dfrac{3}{2}\right),\; \left(\dfrac{1}{3}; \dfrac{3}{2}; 2\right),\; \left(\dfrac{3}{2}; 2; \dfrac{1}{3}\right)$.

*Nhận xét.* Từ cách đặt $x, y, z$ theo các biến $a, b, c, d, e, f$, ta chứng minh được $b = c, d = e, f = a$. Khi đó ba biến $x, y, z$ biểu diễn theo $a, c, e$. Từ đó chứng minh được $(a+c+e) \;\vdots\; ace$ và đưa bài toán về việc giải phương trình nghiệm nguyên dương với các biến $a, c, e$. Từ đó tìm được các giá trị của $x, y, z$.

---

### III. BIỂU THỨC CHỨA CĂN LÀ SỐ NGUYÊN

**Bài 3.1.** *Cho các số thực $x, y$ không âm thỏa mãn $(x+1)(y+1) = 2$. Chứng minh biểu thức sau là số nguyên:*
$$P = \sqrt{x^2 + y^2 - \sqrt{2(x^2+1)(y^2+1)} + 2} + xy.$$

**Lời giải.** Đặt $S = x+y,\; T = xy\; (S, T \ge 0) \Rightarrow x^2+y^2 = S^2-2T$.

Từ $(x+1)(y+1) = 2 \Rightarrow S+T+1 = 2 \Leftrightarrow S+T = 1$.

Ta có:
$$(x^2+1)(y^2+1) = x^2+y^2+x^2y^2+1 = S^2-2T+T^2+1 = S^2+(T-1)^2.$$
Từ giả thiết $S+T = 1 \Rightarrow T-1 = -S \Rightarrow (x^2+1)(y^2+1) = S^2+(T-1)^2 = 2S^2$. Do đó:
$$P = \sqrt{S^2-2T-2S+2} + T = \sqrt{S^2-2(T+S)+2} + T = S + T = 1.$$
Vậy biểu thức $P$ là số nguyên.

*Nhận xét.* Dựa theo đề bài ta đặt các biến phù hợp để rút gọn biểu thức, từ đó khẳng định biểu thức nguyên.

**Bài 3.2.** *Chứng minh biểu thức sau nhận giá trị nguyên dương*
$$P = \left(\sqrt{n^2+(n+1)^2} + \sqrt{(n-1)^2+n^2}\right)\sqrt{4n^2+2-2\sqrt{4n^4+1}}$$
*với mọi giá trị nguyên dương $n$.*

**Lời giải.** Ta có:
$$4n^2+2-2\sqrt{4n^4+1} = \left(\sqrt{2n^2+2n+1} - \sqrt{2n^2-2n+1}\right)^2.$$
Với $n \in \mathbb{Z}^+$, ta có: $\sqrt{2n^2+2n+1} > \sqrt{2n^2-2n+1}$. Suy ra:
$$\begin{aligned}
P &= \left(\sqrt{n^2+(n+1)^2} + \sqrt{(n-1)^2+n^2}\right)\sqrt{\left(\sqrt{2n^2+2n+1} - \sqrt{2n^2-2n+1}\right)^2} \\
&= \left(\sqrt{2n^2+2n+1} + \sqrt{2n^2-2n+1}\right)\left(\sqrt{2n^2+2n+1} - \sqrt{2n^2-2n+1}\right) \\
&= (2n^2+2n+1) - (2n^2-2n+1) = 4n.
\end{aligned}$$
Vậy biểu thức $P$ nhận giá trị nguyên dương.

*Nhận xét.* Sử dụng các phép biến đổi căn thức để rút gọn biểu thức, từ đó khẳng định biểu thức là số nguyên.

**Bài 3.3.** *Cho $x = \dfrac{1}{a}\sqrt{\dfrac{2a-b}{b}}$ (với $a > b > 0$). Chứng tỏ biểu thức sau là số nguyên*
$$A = \frac{1-ax}{1+ax} \cdot \sqrt{\frac{1+bx}{1-bx}}.$$

**Lời giải.** Do $a > b > 0 \Rightarrow 2a > 2b \Rightarrow 2a-b > b > 0 \Rightarrow \dfrac{2a-b}{b} > 1$.

Suy ra: $1-ax = 1 - \sqrt{\dfrac{2a-b}{b}} < 0;\; 1+ax = 1 + \sqrt{\dfrac{2a-b}{b}} > 1$. Do đó:
$$\begin{aligned}
A &= \frac{1-ax}{1+ax}\sqrt{\frac{1+bx}{1-bx}} = -\sqrt{\frac{(1-ax)^2(1+bx)}{(1+ax)^2(1-bx)}} \\
&= -\sqrt{\frac{\left(1 + \dfrac{2a-b}{b} - 2\sqrt{\dfrac{2a-b}{b}}\right)\left(1 + \dfrac{b}{a}\sqrt{\dfrac{2a-b}{b}}\right)}{\left(1 + \dfrac{2a-b}{b} + 2\sqrt{\dfrac{2a-b}{b}}\right)\left(1 - \dfrac{b}{a}\sqrt{\dfrac{2a-b}{b}}\right)}} \\
&= -\sqrt{\frac{\left(2a - 2\sqrt{2ab-b^2}\right)\left(a + \sqrt{2ab-b^2}\right)}{\left(2a + 2\sqrt{2ab-b^2}\right)\left(a - \sqrt{2ab-b^2}\right)}} = -\sqrt{1} = -1.
\end{aligned}$$
Vậy biểu thức $A$ nhận giá trị nguyên.

*Nhận xét.* Sử dụng các phép biến đổi đưa thừa số vào trong căn thức để rút gọn biểu thức. Từ đó khẳng định biểu thức là số nguyên.

**Bài 3.4.** *Cho biểu thức*
$$P = \frac{3(x+\sqrt{x}-3)}{x+\sqrt{x}-2} + \frac{\sqrt{x}+3}{\sqrt{x}+2} - \frac{\sqrt{x}-2}{\sqrt{x}-1}.$$
*Tìm $x$ để cho $P$ nhận giá trị là số nguyên.*

**Lời giải.** ĐK: $x \ge 0,\; x \neq 1$.
$$P = \frac{3(x+\sqrt{x}-3) + (\sqrt{x}+3)(\sqrt{x}-1) - (\sqrt{x}-2)(\sqrt{x}+2)}{(\sqrt{x}+2)(\sqrt{x}-1)} = \frac{3x+5\sqrt{x}-8}{(\sqrt{x}+2)(\sqrt{x}-1)} = \frac{3\sqrt{x}+8}{\sqrt{x}+2} = 3 + \frac{2}{\sqrt{x}+2}.$$
Ta có: $\sqrt{x}+2 \ge 2 \Rightarrow 3 < P \le 4$ (vì $x \ge 0, x \neq 1$). Để $P$ là số nguyên, suy ra $P = 4 \Leftrightarrow \sqrt{x}+2 = 2 \Leftrightarrow x = 0$ (thỏa mãn ĐK).

*Nhận xét.* Trong bài tập trên nhiều học sinh mắc sai lầm khi coi $\sqrt{x}+2$ là số nguyên. Cách giải đã giới hạn giá trị nguyên của biểu thức, từ đó tìm được $x$.

**Bài 3.5.** *Cho biểu thức*
$$P = \frac{\sqrt{x}}{\sqrt{x}-1} - \frac{6\sqrt{x}-4}{x-1} + \frac{3}{\sqrt{x}+1}.$$
*Tìm $x$ để cho $P$ nhận giá trị là số nguyên.*

**Lời giải.** ĐK: $x \ge 0,\; x \neq 1$.
$$P = \frac{\sqrt{x}(\sqrt{x}+1)}{x-1} - \frac{6\sqrt{x}-4}{x-1} + \frac{3(\sqrt{x}-1)}{x-1} = \frac{x-2\sqrt{x}+1}{x-1} = \frac{\sqrt{x}-1}{\sqrt{x}+1} = 1 - \frac{2}{\sqrt{x}+1}.$$
Từ $x \ge 0,\; x \neq 1 \Rightarrow \sqrt{x}+1 \ge 1 \Rightarrow 0 < \dfrac{2}{\sqrt{x}+1} \le 2$. Do đó $-1 \le P < 1$. Để $P$ là số nguyên $\Rightarrow P \in \{0;\; -1\}$.
- Với $P = 0 \Rightarrow \dfrac{2}{\sqrt{x}+1} = 1 \Leftrightarrow x = 1$ (không thỏa mãn ĐK).
- Với $P = -1 \Rightarrow \dfrac{2}{\sqrt{x}+1} = 2 \Leftrightarrow x = 0$ (thỏa mãn ĐK).

Vậy $x = 0$ thì giá trị biểu thức $P$ là số nguyên.

*Nhận xét.* Trong cách giải trên đã giới hạn giá trị nguyên của biểu thức, từ đó tìm được các giá trị của biến, cần chú ý điều kiện của biến.

**Bài 3.6.** *Cho biểu thức*
$$P = \frac{x^2-\sqrt{x}}{x+\sqrt{x}+1} - \frac{2x+\sqrt{x}}{\sqrt{x}} + \frac{2(x-1)}{\sqrt{x}-1}.$$
*Tìm $x$ để biểu thức $Q = \dfrac{2\sqrt{x}}{P}$ nhận giá trị là số nguyên.*

**Lời giải.** ĐK: $x > 0,\; x \neq 1$.
$$P = \sqrt{x}(\sqrt{x}-1) - (2\sqrt{x}+1) + 2(\sqrt{x}+1) = x - \sqrt{x} + 1.$$
Ta có: $P = x - \sqrt{x} + 1 = \left(\sqrt{x} - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0 \Rightarrow Q = \dfrac{2\sqrt{x}}{P} = \dfrac{2\sqrt{x}}{x-\sqrt{x}+1} = \dfrac{2}{\sqrt{x} + \dfrac{1}{\sqrt{x}} - 1} > 0$ với mọi $x > 0$.

Ta có: $\sqrt{x} + \dfrac{1}{\sqrt{x}} \ge 2$, suy ra: $\sqrt{x} + \dfrac{1}{\sqrt{x}} - 1 \ge 1 \Rightarrow Q \le 2$. Vậy $0 < Q \le 2$, mà $Q$ là số nguyên. Suy ra $Q \in \{1;\; 2\}$.
- Nếu $Q = 1$ thì $\dfrac{2\sqrt{x}}{x-\sqrt{x}+1} = 1 \Leftrightarrow x - 3\sqrt{x} + 1 = 0 \Leftrightarrow \sqrt{x} = \dfrac{3 \pm \sqrt{5}}{2} \Leftrightarrow x = \left(\dfrac{3 \pm \sqrt{5}}{2}\right)^2 = \dfrac{7 \pm 3\sqrt{5}}{2}$.
- Nếu $Q = 2$ thì $\dfrac{2\sqrt{x}}{x-\sqrt{x}+1} = 2 \Leftrightarrow x - 2\sqrt{x} + 1 = 0 \Leftrightarrow x = 1$ (không thỏa mãn ĐK).

Vậy $x = \dfrac{7 \pm 3\sqrt{5}}{2}$ thỏa mãn bài toán.

*Nhận xét.* Bài toán trên có giá trị của biến $x$ là số thực nhưng học sinh hay mắc sai lầm coi biến $x$ là số nguyên. Trong cách giải trên sử dụng bất đẳng thức để giới hạn giá trị nguyên của biểu thức.

**Bài 3.7.** *Cho biểu thức*
$$P = \frac{\sqrt{x+4\sqrt{x-4}} + \sqrt{x-4\sqrt{x-4}}}{\sqrt{\dfrac{16}{x^2} - \dfrac{8}{x} + 1}}.$$
*Tìm các giá trị nguyên của $x$ để $P$ có giá trị là số nguyên.*

**Lời giải.** $P = \dfrac{\lvert \sqrt{x-4}+2 \rvert + \lvert \sqrt{x-4}-2 \rvert}{\left\lvert \dfrac{4}{x} - 1 \right\rvert}$; $P$ xác định khi $\begin{cases} x \neq 0 \\ \dfrac{4}{x} - 1 \neq 0 \\ x - 4 \ge 0 \end{cases} \Leftrightarrow x > 4$.
$$P = \frac{\sqrt{x-4}+2 + \lvert \sqrt{x-4}-2 \rvert}{\dfrac{x-4}{x}} = \frac{x}{x-4}\left(\sqrt{x-4}+2 + \lvert \sqrt{x-4}-2 \rvert\right).$$
- Khi $4 < x < 8$ thì $P = \dfrac{4x}{x-4} = \dfrac{4x-16+16}{x-4} = 4 + \dfrac{16}{x-4}$. Để $P$ là số nguyên thì $x-4 \in \text{Ư}(16)$ (vì $x \in \mathbb{Z}$). Do $4 < x < 8 \Rightarrow 0 < x-4 < 4$. Suy ra $x-4 \in \{1;\; 2\} \Leftrightarrow x \in \{5;\; 6\}$.
- Khi $x \ge 8$ thì $P = \dfrac{2x\sqrt{x-4}}{x-4} = \dfrac{2x}{\sqrt{x-4}}$. Để $P$ là số nguyên thì $x-4 = m^2\; (m \in \mathbb{N}^*)$. Suy ra $x = 4 + m^2$. Khi đó $P = \dfrac{2(m^2+4)}{m} = 2m + \dfrac{8}{m}$. Suy ra $m \in \{1;\; 2;\; 4;\; 8\} \Rightarrow x \in \{5;\; 8;\; 20;\; 68\}$.

Vậy biểu thức $P$ nguyên khi $x \in \{5;\; 6;\; 8;\; 20;\; 68\}$.

*Nhận xét.* Trong bài toán trên giá trị của biến $x$ là số nguyên, ta xét các trường hợp của biến $x$ và sử dụng phép chia hết để giải bài toán.

**Bài 3.8.** *Tìm tất cả các số thực $x$ sao cho trong $4$ số $x-\sqrt{2};\; x^2+2\sqrt{2};\; x-\dfrac{1}{x};\; x+\dfrac{1}{x}$ có đúng một số không phải là số nguyên.*

**Lời giải.** Đặt $a = x-\sqrt{2};\; b = x-\dfrac{1}{x};\; c = x+\dfrac{1}{x};\; d = x^2+2\sqrt{2}$.

Ta có $b$ và $c$ không thể cùng nguyên vì nếu trái lại thì $b+c = 2x \in \mathbb{Z} \Rightarrow x \in \mathbb{Q}$. Suy ra $a, d \notin \mathbb{Z}$ (trái với giả thiết có đúng một số không là nguyên). Vậy trong hai số $b$ và $c$ có nhiều nhất $1$ số nguyên, nên $a, d \in \mathbb{Z}$. Ta có $x = a + \sqrt{2}$, suy ra:
$$d = (a+\sqrt{2})^2 + 2\sqrt{2} = a^2 + 2 + (2a+2)\sqrt{2} \in \mathbb{Z} \Rightarrow (2a+2)\sqrt{2} \in \mathbb{Z}.$$
Mà $a \in \mathbb{Z}$ nên $2a+2 = 0 \Leftrightarrow a = -1$. Với $a = -1$ ta có: $x = \sqrt{2}-1;\; b = -2;\; c = 2\sqrt{2};\; d = 3$ (thỏa mãn đề bài).

*Nhận xét.* Trong bài toán trên khẳng định được hai số $x-\sqrt{2};\; x^2+2\sqrt{2}$ đều là số nguyên. Từ đó xác định được số thực $x$.

**Bài 3.9.** *Cho $A = \dfrac{1}{\sqrt{4x^2+4x+1}}$ và $B = \dfrac{2x-2}{\sqrt{x^2-2x+1}}$. Tìm các giá trị $x$ nguyên sao cho $C = \dfrac{2A+B}{3}$ là một số nguyên.*

**Lời giải.** ĐK: $x \neq 1,\; x \neq -\dfrac{1}{2}$.
$$A = \frac{1}{\lvert 2x+1 \rvert};\; B = \frac{2(x-1)}{\lvert x-1 \rvert} \Rightarrow C = \frac{2}{3}\left(\frac{1}{\lvert 2x+1 \rvert} + \frac{x-1}{\lvert x-1 \rvert}\right).$$
- Nếu $x = 0$ hoặc $x = -1$ thì $C = 0$ là số nguyên.
- Nếu $x > 1$ thì $C = \dfrac{2}{3}\left(\dfrac{1}{2x+1} + 1\right) = \dfrac{4(x+1)}{3(2x+1)} > 0$. Mặt khác $C - 1 = \dfrac{1-2x}{3(2x+1)} < 0 \Rightarrow 0 < C < 1$. Suy ra $C$ không thể là số nguyên.
- Nếu $x < -1$ thì $C = \dfrac{2}{3}\left(-\dfrac{1}{2x+1} - 1\right) < 0$. Mặt khác $C + 1 = \dfrac{2x-1}{3(2x+1)} > 0 \Rightarrow -1 < C < 0$. Suy ra $C$ không là số nguyên.

Vậy $x \in \{0;\; -1\}$ thì $C$ là số nguyên.

*Nhận xét.* Trong biểu thức rút gọn chứa giá trị tuyệt đối nên xét các trường hợp để bỏ các dấu giá trị tuyệt đối.

**Bài 3.10.** *Tìm các số thực $x$ sao cho $x + \sqrt{2009}$ và $\dfrac{16}{x} - \sqrt{2009}$ đều là số nguyên.*

**Lời giải.** Đặt $a = x + \sqrt{2009},\; b = \dfrac{16}{x} - \sqrt{2009}$ (với $a, b \in \mathbb{Z}$). Thay $x = a - \sqrt{2009}$ vào biểu thức $b$, ta có:
$$b = \frac{16}{a-\sqrt{2009}} - \sqrt{2009} \Leftrightarrow ab - 2025 = (b-a)\sqrt{2009}.$$
Nếu $a \neq b$ thì $\sqrt{2009} = \dfrac{ab-2025}{b-a}$, vô lý vì $a, b \in \mathbb{Z}$.

Nếu $a = b$ thì $ab - 2025 = 0$. Từ đó suy ra $a = b = \pm 45 \Rightarrow x = \pm 45 - \sqrt{2009}$. Thử lại với $x = \pm 45 - \sqrt{2009}$ thì ta có $a, b \in \mathbb{Z}$.

---

### MỘT SỐ BÀI TOÁN TƯƠNG TỰ

1. Chứng minh biểu thức $P = \dfrac{1}{630}x^9 - \dfrac{1}{21}x^7 + \dfrac{13}{30}x^5 - 1\dfrac{19}{63}x^3 + \dfrac{32}{35}x$ nhận giá trị nguyên với mọi $x$ là số nguyên.
2. Tìm các giá trị nguyên của biểu thức $P = \dfrac{x^2+x+2}{xy-1}$ với $x, y$ là các số nguyên dương.
3. Tìm tất cả các số $x, y$ nguyên dương lớn hơn $1$ sao cho biểu thức $P = \dfrac{2xy}{(x-1)(y-1)}$ là số nguyên.
4. Cho $A = \dfrac{x^4+y^4}{15}$ với $x, y, A$ là các số nguyên dương. Tìm giá trị nhỏ nhất của $A$.
5. Tìm các giá trị $x$ nguyên để biểu thức $P = \dfrac{x^2-5x+6+3\sqrt{x^2-6x+8}}{3x-12+(x-3)\sqrt{x^2-6x+8}}$ có giá trị là một số nguyên dương.
6. Tìm $x, y, z$ là các số nguyên dương biết $\dfrac{2010}{x+y} + \dfrac{x}{y+2009} + \dfrac{y}{4019} + \dfrac{2009}{2010+x} = \dfrac{2}{z}$.
7. Cho biểu thức $P = \dfrac{a-b}{1+\sqrt{ab}}$, biết $a = \dfrac{x+\sqrt{1-x^2}}{x-\sqrt{1-x^2}};\; b = \dfrac{\sqrt{1-x^2}}{x}$ (với $\dfrac{\sqrt{2}}{2} < x < 1$). Chứng minh biểu thức $P$ là số nguyên.
8. Cho biểu thức $P = \dfrac{x+1}{\sqrt{x}} + \dfrac{x\sqrt{x}-1}{x-\sqrt{x}} + \dfrac{x^2-x\sqrt{x}+\sqrt{x}-1}{\sqrt{x}-x\sqrt{x}}$ (với $x > 0, x \neq 1$). Tìm $x$ để cho biểu thức $Q = \dfrac{6}{P}$ nhận giá trị nguyên.
9. Tìm tất cả các số nguyên $x$ sao cho biểu thức $P = \sqrt{\dfrac{25}{2} + \sqrt{\dfrac{625}{4}-x}} + \sqrt{\dfrac{25}{2} - \sqrt{\dfrac{625}{4}-x}}$ có giá trị nguyên.
10. Cho $x, y$ là hai số nguyên khác $-1$ sao cho $\dfrac{x^4-1}{y+1} + \dfrac{y^4-1}{x+1}$ là số nguyên. Chứng minh rằng $x^{2020}-1$ chia hết cho $y+1$.
