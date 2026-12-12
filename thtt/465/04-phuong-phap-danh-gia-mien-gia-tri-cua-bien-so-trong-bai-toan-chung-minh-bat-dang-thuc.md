---
layout: thtt_article
title: "Phương pháp đánh giá miền giá trị của biến số trong bài toán chứng minh bất đẳng thức"
slug: 04-phuong-phap-danh-gia-mien-gia-tri-cua-bien-so-trong-bai-toan-chung-minh-bat-dang-thuc
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Lê Tài Thắng (GV THPT Yên Phong Số 1, Bắc Ninh)"
issue: 465
month: "03"
year: 2016
magazine_pages: "8–11"
pages: [10, 11, 12, 13]
lang: vi
permalink: /thtt/465/04-phuong-phap-danh-gia-mien-gia-tri-cua-bien-so-trong-bai-toan-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

*Trong kì thi THPT Quốc gia 2015, cũng như một số đề thi đại học những năm trở lại đây, bất đẳng thức và bài toán tìm giá trị lớn nhất và nhỏ nhất bao giờ cũng là vấn đề khó khăn và hóc búa nhất. Có rất nhiều cách giải khác với các phương pháp khác nhau. Bài viết này trình bày **Phương pháp đánh giá miền giá trị của biến số trong bài toán chứng minh bất đẳng thức**. Phương pháp này mặc dù đơn giản nhưng lại vô cùng hiệu quả. Hy vọng nó sẽ giúp ích cho các em học sinh trong các kỳ thi sắp tới.*

Ta chú ý các đánh giá sau:
- $x \in [a; b] \Rightarrow (x - a)(x - b) \le 0$.
- $x, y \in [a; b] \Rightarrow \begin{cases} (x - a)(y - b) \le 0 \\ (x - a)(y - a) \ge 0 \\ (x - b)(y - b) \ge 0. \end{cases}$
- $x, y, z \in [a; b] \Rightarrow (x - a)(y - a)(z - a) + (x - b)(y - b)(z - b) \ge 0$.
- $x \le y \le z \Rightarrow (y - x)(y - z) \le 0$.

---

### Bài toán 1
Cho $0 \le x, y \le 1$; $x + y = 4xy$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $A = x^2 + y^2 - xy$.

**Lời giải.** Ta có $A = x^2 + y^2 - xy = (x + y)^2 - 3xy = (x + y)^2 - \dfrac{3}{4}(x + y)$.

Từ giả thiết ta có $(x - 1)(y - 1) \ge 0 \Leftrightarrow xy + 1 \ge x + y \Leftrightarrow \dfrac{1}{4}(x + y) + 1 \ge x + y \Leftrightarrow x + y \le \dfrac{4}{3}$.

Lại có $x + y = 4xy \le (x + y)^2 \Rightarrow x + y \ge 1$. Vậy $1 \le x + y \le \dfrac{4}{3}$.

Đặt $t = x + y \in \left[1; \dfrac{4}{3}\right] \Rightarrow A = f(t) = t^2 - \dfrac{3}{4}t$.

Khảo sát hàm số $f(t)$ ta được bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/bbt-bai-1.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(t) trong Bài toán 1">
</figure>

Vậy $\min A = \dfrac{1}{4}$ xảy ra khi $x = y = \dfrac{1}{2}$; $\max A = \dfrac{7}{9}$ xảy ra khi $x = 1; y = \dfrac{1}{3}$ hoặc $x = \dfrac{1}{3}; y = 1$.

*Bình luận.* Do vai trò của $x, y$ là như nhau nên ta lầm tưởng về việc đẳng thức xảy ra tại $x = y$. Tuy nhiên thực tế bài toán lại không hoàn toàn như vậy.

---

### Bài toán 2
Cho $x, y, z \in (0; 1]$; $x + y \ge z + 1$. Tìm giá trị nhỏ nhất của biểu thức

$$B = \frac{x}{y+z} + \frac{y}{x+z} + \frac{z}{xy+z^2}.$$

**Lời giải.** Từ giả thiết ta có $(x - 1)(y - 1) \ge 0 \Leftrightarrow xy + 1 \ge x + y$. Mà $x + y \ge z + 1$ nên $z \le xy$.

Ta có: $xy + z^2 \le xy + (xy)^2 \le 2xy \le \dfrac{(x+y)^2}{2} \le x + y$ (do $xy \le 1$; $x + y \le 2$)

$$\Rightarrow B = \frac{x}{y+z} + \frac{y}{x+z} + \frac{z}{xy+z^2} \ge \frac{x}{y+z} + \frac{y}{x+z} + \frac{z}{x+y}.$$

Cuối cùng ta sẽ chứng minh $\dfrac{x}{y+z} + \dfrac{y}{x+z} + \dfrac{z}{x+y} \ge \dfrac{3}{2}$. Đây là bất đẳng thức quen thuộc, độc giả tự chứng minh. Dấu `=` xảy ra khi $x = y = z = 1$.

Vậy $\min B = \dfrac{3}{2}$ khi $x = y = z = 1$.

---

### Bài toán 3
Cho $a, b, c \in [1; 2]$, $a + b + c \le 4$. Chứng minh rằng

$$\frac{a^2}{bc+2} + \frac{b^2}{ca+2} + \frac{c^2}{ab+2} > \frac{2}{3}.$$

**Lời giải.** Từ giả thiết ta có

$$\begin{cases} (b-1)(c-2) \le 0 \\ (b-2)(c-1) \le 0 \end{cases} \Leftrightarrow \begin{cases} bc + 2 \le 2b + c \\ bc + 2 \le b + 2c \end{cases} \Rightarrow 2(bc + 2) \le 3(b + c) \le 3(4 - a).$$

Do đó ta có $\dfrac{a^2}{bc+2} \ge \dfrac{2}{3} \cdot \dfrac{a^2}{4-a}$, đẳng thức xảy ra khi $a = 2; b = c = 1$.

Tương tự ta có $\dfrac{b^2}{ca+2} \ge \dfrac{2}{3} \cdot \dfrac{b^2}{4-b}$; $\dfrac{c^2}{ab+2} \ge \dfrac{2}{3} \cdot \dfrac{c^2}{4-c}$.

Cộng từng vế các BĐT trên ta được:

$$\frac{a^2}{bc+2} + \frac{b^2}{ca+2} + \frac{c^2}{ab+2} > \frac{2}{3}\left(\frac{a^2}{4-a} + \frac{b^2}{4-b} + \frac{c^2}{4-c}\right) \quad (*)$$

(do dấu bằng không xảy ra).

Xét hàm số $f(t) = \dfrac{t^2}{4-t}$, $t \in [1; 2]$. Dễ chứng minh hàm số đồng biến trên $[1; 2]$ nên $f(t) \ge f(1) = \dfrac{1}{3}$. Thay $t$ lần lượt bởi $a, b, c$ ta được điều phải chứng minh.

*Bình luận.* Bài này cho ta thấy rõ hơn sự lợi hại của cách giải. Tuy nhiên phải kết hợp các phép biến đổi một cách thành thục thì mới đạt được kết quả của bài toán.

---

### Bài toán 4 *(D-2014)*
Cho $x, y$ thỏa mãn $1 \le x \le 2; 1 \le y \le 2$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{x+2y}{x^2+3y+5} + \frac{y+2x}{y^2+3x+5} + \frac{1}{4(x+y-1)}.$$

**Lời giải.** Từ giả thiết ta có:

$$\begin{cases} x \in [1; 2] \\ y \in [1; 2] \end{cases} \Rightarrow \begin{cases} (x-1)(x-2) = x^2 - 3x + 2 \le 0 \\ (y-1)(y-2) = y^2 - 3y + 2 \le 0 \end{cases} \Rightarrow \begin{cases} x^2 \le 3x - 2 \\ y^2 \le 3y - 2. \end{cases}$$

Từ đó suy ra:

$$P \ge \frac{x+2y}{3x+3y+3} + \frac{y+2x}{3y+3x+3} + \frac{1}{4(x+y-1)} = \frac{x+y}{x+y+1} + \frac{1}{4(x+y-1)} = Q.$$

Đặt $u = x + y$ thì $2 \le u \le 4$, khi đó $Q = f(u) = \dfrac{u}{u+1} + \dfrac{1}{4(u-1)}$.

Ta có: $f'(u) = \dfrac{1}{(u+1)^2} - \dfrac{1}{4(u-1)^2} = \dfrac{(3u-1)(u-3)}{4(u+1)^2(u-1)^2}$.

Lập bảng biến thiên suy ra hàm số $f(u)$ đạt giá trị nhỏ nhất tại $u = 3$. Khi đó $P \ge Q \ge \dfrac{7}{8}$. Từ đó $\min P = \dfrac{7}{8}$ xảy ra $\Leftrightarrow (x, y)$ là bộ số $(1, 2)$ hoặc $(2, 1)$.

---

### Bài toán 5 *(THPTQG 2015)*
Cho các số thực $a, b, c$ thuộc đoạn $[1, 3]$ và thỏa mãn điều kiện $a + b + c = 6$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{a^2b^2 + b^2c^2 + c^2a^2 + 12abc + 72}{ab + bc + ca} - \frac{1}{2}abc.$$

**Lời giải.** Ta có:

$$(ab + bc + ca)^2 = a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c) = a^2b^2 + b^2c^2 + c^2a^2 + 12abc.$$

Đặt $x = ab + bc + ca \le \dfrac{(a+b+c)^2}{3} = 12$.

Ta có: $a, b, c \in [1; 3] \Rightarrow (a-1)(b-1)(c-1) \ge 0 \Rightarrow abc - (ab + bc + ca) + a + b + c - 1 \ge 0 \Rightarrow abc - x + 5 \ge 0 \Rightarrow abc \ge x - 5$.

Lại có: $(a-3)(b-3)(c-3) \le 0 \Rightarrow abc - 3(ab + bc + ca) + 9(a + b + c) - 27 \le 0 \Rightarrow abc \le 3x - 27$.

Vậy: $3x - 27 \ge abc \ge x - 5 \Rightarrow 2x \ge 22 \Rightarrow x \ge 11$.

Ta có: $P = \dfrac{x^2 + 72}{x} - \dfrac{1}{2}abc \le \dfrac{x^2 + 72}{x} - \dfrac{1}{2}(x - 5) = \dfrac{x}{2} + \dfrac{72}{x} + \dfrac{5}{2}$.

Xét hàm số $f(x) = \dfrac{x}{2} + \dfrac{72}{x} + \dfrac{5}{2}$, $x \in [11; 12]$.

Ta có $f'(x) = \dfrac{1}{2} - \dfrac{72}{x^2} \le 0\ \forall x \in [11; 12]$ nên $P \le f(x) \le f(11) = \dfrac{11}{2} + \dfrac{72}{11} + \dfrac{5}{2} = \dfrac{160}{11}$.

$P = \dfrac{160}{11}$ khi $a = 1, b = 2, c = 3 \Rightarrow \max P = \dfrac{160}{11}$.

*Bình luận.* Đây là bài toán rất hay. Ta phải dùng hai lần giả thiết của các biến $a; b; c \in [1; 3]$ để tìm ra miền giá trị của $x = ab + bc + ca$ và đánh giá được $P$ thông qua biến $x$.

---

### Bài toán 6 *(Dự bị THPTQG 2015)*
Cho các số $a, b \in \left[\dfrac{1}{2}; 1\right]$. Tìm giá trị nhỏ nhất của

$$P = a^5b + ab^5 + \frac{6}{a^2+b^2} - 3(a+b).$$

**Lời giải.** Do $a, b \le 1 \Rightarrow (a-1)(b-1) \ge 0 \Leftrightarrow ab \ge a + b - 1 \ge 0$. Khi đó

$$a^2 + b^2 = (a+b)^2 - 2ab \le (a+b)^2 - 2(a+b-1).$$

Mà $a^5b + ab^5 = ab(a^4 + b^4) \ge ab \cdot \dfrac{(a^2+b^2)^2}{2} \ge \dfrac{1}{8}ab(a+b)^4 \ge \dfrac{1}{8}(a+b-1)(a+b)^4$ nên

$$P \ge \frac{1}{8}(a+b-1)(a+b)^4 + \frac{6}{(a+b)^2 - 2(a+b-1)} - 3(a+b).$$

Đặt $t = a + b \in [1; 2]$, xét hàm số

$$f(t) = \frac{1}{8}(t-1)t^4 + \frac{6}{(t-1)^2 + 1} - 3t, \quad t \in [1; 2]$$

có

$$f'(t) = \frac{1}{8}(5t^4 - 4t^3 - 24) - \frac{12(t-1)}{(t^2 - 2t + 2)^2} < 0, \quad \forall t \in [1; 2],$$

nên đây là hàm số nghịch biến. Do đó $f(t) \ge f(2) = -1$. Vậy giá trị nhỏ nhất của $P$ là $-1$, đạt được khi $a = b = 1$.

---

### Bài toán 7
Cho $x, y, z \ge -1$ thỏa mãn $x + y + z = 3$. Tìm GTLN của biểu thức

$$C = \frac{x^2}{x^2 + y^2 + 4(xy+1)} + \frac{y^2 - 1}{z^2 - 4z + 5}.$$

**Lời giải.** Do giả thiết ta có: $(x+1)(y+1) \ge 0$

$$\Rightarrow x^2 + y^2 + 4(xy+1) \ge x^2 + y^2 + 4(xy+1) - 2(x+1)(y+1)$$

$$= x^2 + y^2 + 2xy - 2x - 2y + 2 = (x + y - 1)^2 + 1 = (3 - z - 1)^2 + 1 = z^2 - 4z + 5$$

$$\Rightarrow C \le \frac{x^2 + y^2 - 1}{z^2 - 4z + 5} = \frac{x^2 + y^2 + 1 + 2x + 2y + 2xy - 2(x + y + xy + 1)}{z^2 - 4z + 5} = \frac{(x+y+1)^2 - 2(x+1)(y+1)}{z^2 - 4z + 5} \le \frac{(4-z)^2}{z^2 - 4z + 5}.$$

Khảo sát hàm số $f(z) = \dfrac{(4-z)^2}{z^2 - 4z + 5}$ trên $[-1; 5]$ ta được $f(z) \le f\left(\dfrac{3}{2}\right) = 5$.

Vậy $\max C = 5$ khi $z = \dfrac{3}{2}, x = -1, y = \dfrac{5}{2}$ hoặc $z = \dfrac{3}{2}, x = \dfrac{5}{2}, y = -1$.

---

### Bài toán 8
Cho các số thực không âm $a, b, c$ thỏa mãn $a \le 1, b \le 2, c \le 3$. Tìm giá trị lớn nhất của:

$$D = \frac{2(2ab + ac + bc)}{1 + 2a + b + 3c} + \frac{8 - b}{b + c + b(a+c) + 8} + \frac{b}{\sqrt{12a^2 + 3b^2 + 27c^2} + 8}.$$

**Lời giải.** Ta có $\sqrt{12a^2 + 3b^2 + 27c^2} = \sqrt{3(4a^2 + b^2 + 9c^2)} \ge 2a + b + 3c$ $(1)$.

Mặt khác $2a + b + 3c - b - c - b(a+c) = (a+c)(2-b) \ge 0 \Rightarrow 2a + b + 3c \ge b + c + b(a+c)$ $(2)$.

Lại có $2ab + ac + bc - b - c - b(a+c) = (b+c)(a-1) \le 0 \Rightarrow 2ab + ac + bc \le b + c + b(a+c)$ $(3)$.

Từ $(1), (2), (3)$ ta có

$$D \le \frac{2[b+c+b(a+c)]}{1+b+c+b(a+c)} + \frac{8-b}{b+c+b(a+c)+8} + \frac{b}{b+c+b(a+c)+8} = \frac{2[b+c+b(a+c)]}{1+b+c+b(a+c)} + \frac{8}{b+c+b(a+c)+8}.$$

Đặt $t = b + c + b(a+c) \Rightarrow 0 \le t \le 13 \Rightarrow D \le f(t) = \dfrac{2t}{t+1} + \dfrac{8}{t+8}$, $0 \le t \le 13$.

$$f'(t) = \frac{2}{(t+1)^2} - \frac{8}{(t+8)^2} = \frac{2(3t+10)(6-t)}{(t+1)^2(t+8)^2} = 0 \Leftrightarrow t = 6.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/bbt-bai-8.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(t) trong Bài toán 8">
</figure>

Từ đó suy ra $D \le f(t) \le \dfrac{16}{7} \Rightarrow \max D = \dfrac{16}{7}$ xảy ra khi $a = 1, b = 2, c = \dfrac{2}{3}$.

---

### Bài toán 9
Cho $x, y, z \in [1; 2]$. Tìm giá trị lớn nhất của biểu thức

$$E = \frac{2(xy + yz + zx)}{xyz + 2(2x + y + z)} + \frac{8}{2x(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1}.$$

**Lời giải.** Vì $x, y, z \in [1; 2]$, nên ta có $(x-1)(y-2)(z-2) \ge 0 \Leftrightarrow xyz + 2(2x + y + z) \ge 2(y+z)x + yz + 4$.

Dấu `=` xảy ra khi $x = 1$ hoặc $y = 2$ hoặc $z = 2$. Do đó và do $x \ge 1$ nên ta có

$$\begin{aligned}
E &= \frac{2(xy + yz + zx)}{xyz + 2(2x + y + z)} + \frac{8}{2x(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1} \\
&\le \frac{2(xy + yz + zx)}{2x(y+z) + yz + 4} + \frac{8}{2x(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1} \\
&= \frac{2x(y+z) + yz + 4 + yz + 4}{2x(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1} = 1 + \frac{yz + 4}{2x(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1} \\
&\le 1 + \frac{yz + 4}{2(y+z) + yz + 4} - \frac{y + z + 4}{\sqrt{yz} + 1} \le 1 + \frac{yz + 4}{yz + 4\sqrt{yz} + 4} - \frac{2\sqrt{yz} + 4}{\sqrt{yz} + 1}.
\end{aligned}$$

Đặt $t = \sqrt{yz} \in [1; 2]$. Xét $f(t) = 1 + \dfrac{t^2 + 4}{(t+2)^2} - \dfrac{2t + 4}{t + 1}$ trên $[1; 2]$.

Ta có $f'(t) = \dfrac{4t - 8}{(t+2)^3} + \dfrac{2}{(t+1)^2} \ge -\dfrac{4}{27} + \dfrac{2}{9} > 0$, $f(t)$ liên tục trên $[1; 2]$ nên $f(t)$ đồng biến trên $[1; 2]$.

Suy ra $E \le f(t) \le f(2) = -\dfrac{7}{6}$. Vậy $\max E = -\dfrac{7}{6}$ khi $x = 1; y = z = 2$.

*Bình luận.* Các bài toán 8, 9 nhìn thì rất cồng kềnh, tạo cảm giác khó và ngại. Tuy nhiên sau khi sử dụng miền giá trị của các biến đã đánh giá, đưa được về một biến để khảo sát và bài toán trở nên đơn giản.

---

### Bài toán 10
Cho $x, y, z \in [1; 2]$. Tìm giá trị lớn nhất của $F = (x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)$.

**Lời giải.** Ta có $F = (x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) = 3 + \dfrac{z}{x} + \dfrac{x}{z} + \dfrac{y}{x} + \dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{y}$.

Không mất tính tổng quát giả sử $x \ge y \ge z$ khi đó

$$\begin{cases} \left(1 - \dfrac{x}{y}\right)\left(1 - \dfrac{y}{z}\right) \ge 0 \Rightarrow 1 - \dfrac{x}{y} - \dfrac{y}{z} + \dfrac{x}{z} \ge 0 \Rightarrow \dfrac{x}{y} + \dfrac{y}{z} \le 1 + \dfrac{x}{z} \\ \left(1 - \dfrac{z}{y}\right)\left(1 - \dfrac{y}{x}\right) \ge 0 \Rightarrow 1 - \dfrac{z}{y} - \dfrac{y}{x} + \dfrac{z}{x} \ge 0 \Rightarrow \dfrac{z}{y} + \dfrac{y}{x} \le 1 + \dfrac{z}{x}. \end{cases}$$

Khi đó $F = (x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) = 3 + \dfrac{z}{x} + \dfrac{x}{z} + \dfrac{y}{x} + \dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{y} \le 5 + 2\left(\dfrac{z}{x} + \dfrac{x}{z}\right)$.

Đặt $t = \dfrac{x}{z} \in [1; 2] \Rightarrow G = 5 + 2\left(\dfrac{z}{x} + \dfrac{x}{z}\right) = 5 + 2\left(t + \dfrac{1}{t}\right)$.

Ta nhận thấy $G - 10 = 2\left(t + \dfrac{1}{t} - \dfrac{5}{2}\right) = \dfrac{(2t - 1)(t - 2)}{t} \le 0 \Rightarrow F \le G \le 10$.

Vậy $\max F = 10$ khi trong ba số $x, y, z$ có hai số bằng $2$ một số bằng $1$ hoặc một số bằng $2$ hai số bằng $1$.

---

### Bài toán 11
Cho các số thực $a, b, c$ thuộc đoạn $[0; 1]$. Tìm giá trị lớn nhất của biểu thức

$$H = \frac{a^3+2}{b^2+1} + \frac{b^3+2}{c^2+1} + \frac{c^3+2}{a^2+1}.$$

**Lời giải.** Vì $a, b \in [0; 1]$ nên ta có

$$\frac{a^3+2}{b^2+1} \le \frac{a^2+2}{b^2+1} = (a^2+2)\left(1 - \frac{b^2}{b^2+1}\right) = (a^2+2) - (a^2+2)\cdot \frac{b^2}{b^2+1} \le (a^2+2) - (a^2+2)\cdot \frac{b^2}{2} = a^2 - b^2 + 2 - \frac{1}{2}a^2b^2.$$

Dấu đẳng thức xảy ra $\Leftrightarrow a, b \in \{0, 1\}$.

Tương tự, ta cũng có $\dfrac{b^3+2}{c^2+1} \le b^2 - c^2 + 2 - \dfrac{1}{2}b^2c^2$; $\dfrac{c^3+2}{a^2+1} \le c^2 - a^2 + 2 - \dfrac{1}{2}c^2a^2$.

Suy ra $H \le 6 - \dfrac{1}{2}(a^2b^2 + b^2c^2 + c^2a^2) \le 6$. Dấu đẳng thức xảy ra $\Leftrightarrow a, b, c \in \{0, 1\}$ và $a^2b^2 + b^2c^2 + c^2a^2 = 0$ hay trong ba số $a, b, c$ có nhiều nhất một số bằng $1$, các số còn lại bằng $0$.

Vậy $\max H = 6$, đạt được khi trong ba số $a, b, c$ có nhiều nhất một số bằng $1$, các số còn lại bằng $0$.

*Nhận xét.* Mặc dù xuất phát từ giả thiết sẵn có của bài toán, và là một công đoạn nhỏ trong cả quá trình giải nhưng việc đánh giá lại có sự hiệu quả vô cùng to lớn. Thông qua các ví dụ trên ta đã thấy được các kĩ năng đánh giá biến số hết sức đa dạng và phong phú.

---

## BÀI TẬP TƯƠNG TỰ

1. Cho $a, b \in [1; 2]$. Tìm giá trị nhỏ nhất của $P = \dfrac{b+3}{a^3 - 2a^2 + b + 4} + \dfrac{a+3}{b^3 - 2b^2 + a + 4} + \dfrac{a+b}{25}$.
2. Cho $a, b, c \in [0; 2]$ thỏa mãn $ab + bc + ca = 2$. Tìm giá trị nhỏ nhất của $P = \dfrac{1}{(a+b)^2} + \dfrac{16}{c^4} + \dfrac{abc}{2}$.
3. Cho $a, b, c \in [0; 2]$ thỏa mãn $ab + bc + ca = 2$. Tìm giá trị nhỏ nhất của $P = a^3b^3 + b^3c^3 + c^3a^3 + 9abc$.
4. Cho các số thực $\dfrac{1}{2} \le a \le 1 \le b \le 2 \le c \le 3$ thỏa mãn $a + b + c = 4$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{a^2} + \dfrac{3}{b^2+2} + \dfrac{5}{c^2+6} + \dfrac{3abc+8}{24}$.
5. Cho $a; b \in [0; 2]$. Tìm giá trị lớn nhất của $P = \dfrac{8 + 6(a+b) + (a+b)^2}{4 + 2(a+b) + ab}$.
6. Cho $a; b; c; d \in [1; 2]$. Chứng minh rằng: $(a^2 + b^2 + c^2 + d^2)\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + \dfrac{1}{d^2}\right) \le 25$.
