---
layout: thtt_article
title: "Hai định hướng thường gặp khi giải toán bất đẳng thức trong kỳ thi tuyển sinh vào 10"
slug: "01-hai-dinh-huong-thuong-gap-giai-toan-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai) – Nguyễn Như Thường (GV THPT Nguyễn Hữu Cảnh, An Giang)"
issue: 520
month: 10
year: 2020
magazine_pages: "1–7, 11"
pages: "1–7, 11"
lang: vi
permalink: /thtt/520/01-hai-dinh-huong-thuong-gap-giai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong những kỳ thi Tuyển sinh vào lớp 10 trên toàn quốc trong những năm gần đây, đặc biệt là kỳ thi chọn học sinh vào chuyên Toán, những câu hỏi về chứng minh Bất đẳng thức hoặc tìm giá trị lớn nhất (giá trị nhỏ nhất) của biểu thức là những câu hỏi hóc búa.

Những bài toán về bất đẳng thức luôn đa dạng và phong phú, rất khó định hình cách giải cho các em. Chính vì lẽ đó, chúng tôi lựa chọn viết chuyên đề này nhằm mục đích giúp các em khi ôn thi vào 10 sẽ phần nào tự tin khi làm các bài toán về bất đẳng thức.

## 1. Một số kiến thức cơ sở

### 1.1. Bất đẳng thức Cauchy và hệ quả

**Định lý 1.1.** Ta công nhận các kết quả sau:

a) Cho $a$ và $b$ là hai số thực không âm, khi đó ta có bất đẳng thức Cauchy cho 2 số:
$$\frac{a+b}{2} \ge \sqrt{ab}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b$.

b) Cho $a, b$ và $c$ là ba số thực không âm, khi đó ta có bất đẳng thức Cauchy cho 3 số:
$$\frac{a+b+c}{3} \ge \sqrt[3]{abc}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b = c$.

c) Tổng quát, nếu $a_1, a_2, \dots, a_n \ge 0$ thì
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n$.

**Hệ quả 1.2.** Các kết quả sau được chứng minh dựa trên Bất đẳng thức Cauchy, ta gọi nó là **Bất đẳng thức cộng mẫu**.

a) Cho $a, b$ là hai số thực dương, khi đó:
$$\frac{1}{a} + \frac{1}{b} \ge \frac{4}{a+b}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b$.

b) Cho $a, b$ và $c$ là ba số thực dương, khi đó:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a+b+c}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b = c$.

c) Cho $a_1; a_2; \dots; a_n$ là $n$ số thực dương, khi đó:
$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} \ge \frac{n^2}{a_1 + a_2 + \dots + a_n}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n$.

**Chứng minh.**

a) Áp dụng bất đẳng thức Cauchy cho hai số dương, ta có:
$$(a+b)\left(\frac{1}{a}+\frac{1}{b}\right) \ge 2\sqrt{ab} \cdot 2\sqrt{\frac{1}{a}\frac{1}{b}} \Leftrightarrow \frac{1}{a}+\frac{1}{b} \ge \frac{4}{a+b}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b$.

b) Áp dụng bất đẳng thức Cauchy cho ba số dương, ta có:
$$(a+b+c)\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right) \ge 3\sqrt[3]{abc} \cdot 3\sqrt[3]{\frac{1}{a}\frac{1}{b}\frac{1}{c}} \Leftrightarrow \frac{1}{a}+\frac{1}{b}+\frac{1}{c} \ge \frac{9}{a+b+c}.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b = c$.

c) Áp dụng bất đẳng thức Cauchy cho $n$ số dương, ta có:
$$\begin{aligned}
(a_1+a_2+\dots+a_n)\left(\frac{1}{a_1}+\frac{1}{a_2}+\dots+\frac{1}{a_n}\right) &\ge n\sqrt[n]{a_1 a_2 \dots a_n} \cdot n\sqrt[n]{\frac{1}{a_1}\frac{1}{a_2}\dots\frac{1}{a_n}} \\
\Leftrightarrow \frac{1}{a_1}+\frac{1}{a_2}+\dots+\frac{1}{a_n} &\ge \frac{n^2}{a_1+a_2+\dots+a_n}.
\end{aligned}$$
Dấu "$=$" xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n$.

### 1.2. Bất đẳng thức Bunyakovsky và hệ quả

**Định lý 1.3.** Ta công nhận bất đẳng thức Bunyakovsky sau:

a) Cho $a, b, c, d$ là các số thực tùy ý, ta có bất đẳng thức sau:
$$(a^2+b^2)(c^2+d^2) \ge (ac+bd)^2.$$
Dấu "$=$" xảy ra khi $ad = bc$.

b) Cho $2n$ số $a_1; a_2; \dots; a_n$ và $b_1; b_2; \dots; b_n$ ta có bất đẳng thức sau:
$$(a_1^2+a_2^2+\dots+a_n^2)(b_1^2+b_2^2+\dots+b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2.$$
Dấu "$=$" xảy ra $\Leftrightarrow \exists t \in \mathbb{R} : a_i = t b_i \; (i = \overline{1, n}) \Leftrightarrow \frac{a_1}{b_1} = \frac{a_2}{b_2} = \dots = \frac{a_n}{b_n}$ (với $b_i \ne 0$).

**Hệ quả 1.4.** Các bất đẳng thức sau được suy ra từ Bất đẳng thức Bunhiacopxki, ta gọi nó là **Bất đẳng thức cộng mẫu tổng quát** (BĐT Schwarz).

a) Cho $a, b, x, y$ là các số thực với $x, y$ dương, ta có bất đẳng thức sau:
$$\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a+b)^2}{x+y}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \frac{a}{x} = \frac{b}{y}$.

b) Cho $n$ số $a_1; a_2; \dots; a_n$ và $n$ số dương $x_1; x_2; \dots; x_n$, ta có bất đẳng thức sau:
$$\frac{a_1^2}{x_1} + \frac{a_2^2}{x_2} + \dots + \frac{a_n^2}{x_n} \ge \frac{(a_1+a_2+\dots+a_n)^2}{x_1+x_2+\dots+x_n}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \frac{a_1}{x_1} = \frac{a_2}{x_2} = \dots = \frac{a_n}{x_n}$.

**Chứng minh.**

a) Ta có:
$$(a+b)^2 = \left(\sqrt{x}\,\frac{a}{\sqrt{x}} + \sqrt{y}\,\frac{b}{\sqrt{y}}\right)^2 \le (x+y)\left(\frac{a^2}{x}+\frac{b^2}{y}\right).$$
Dấu "$=$" xảy ra $\Leftrightarrow \frac{a}{x} = \frac{b}{y}$.

b) Chứng minh tương tự.

---

## 2. Hai định hướng chính để giải các bất đẳng thức trong kỳ thi tuyển sinh vào 10

Các kết quả trong các hệ quả 1.2 và 1.4 mà ta gọi là các **Bất đẳng thức cộng mẫu** sẽ được áp dụng để giải các bài toán có xu hướng cộng các mẫu lại với nhau. Trong một số trường hợp ngược lại, cần tách mẫu ra tạm gọi đó là **Bất đẳng thức rã mẫu**. Chẳng hạn một số bất đẳng thức rã mẫu là:

- $\dfrac{1}{x+y} \le \dfrac{1}{4}\left(\dfrac{1}{x}+\dfrac{1}{y}\right)$;
- $\dfrac{1}{x+y+z} \le \dfrac{1}{9}\left(\dfrac{1}{x}+\dfrac{1}{y}+\dfrac{1}{z}\right)$;
- $\dfrac{1}{x+y+z+t} \le \dfrac{1}{16}\left(\dfrac{1}{x}+\dfrac{1}{y}+\dfrac{1}{z}+\dfrac{1}{t}\right)$;

và những bất đẳng thức **rã mẫu tổng quát**:

- $\dfrac{(a+b)^2}{x+y} \le \dfrac{a^2}{x} + \dfrac{b^2}{y}$;
- $\dfrac{(a+b+c)^2}{x+y+z} \le \dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z}$.

### 2.1. Sử dụng bất đẳng thức cộng mẫu

Khi mẫu số của phân số không đầy đủ các biến số, ta liên tưởng đến **cộng mẫu**. Chúng ta cùng theo dõi các Thí dụ sau.

**Thí dụ 2.1.1 (Chuyên Hòa Bình 2019–2020).** *Cho $a > 0, b > 0$ và $a+b = 4ab$. Chứng minh rằng*
$$\frac{a}{1+4b^2} + \frac{b}{1+4a^2} \ge \frac{1}{2}.$$

*Nhận xét.* Quan sát các mẫu không có đầy đủ các biến cũng là một định hướng để ta cộng mẫu.

*Lời giải.* Từ giả thiết ta có:
$$4ab = a+b \ge 2\sqrt{ab} \Rightarrow ab \ge \frac{1}{4}.$$
Áp dụng bất đẳng thức cộng mẫu ta có:
$$\begin{aligned}
\frac{a}{1+4b^2} + \frac{b}{1+4a^2} &= \frac{a^2}{a+4ab^2} + \frac{b^2}{b+4ba^2} \\
&\ge \frac{(a+b)^2}{a+b+4ab(a+b)} = \frac{a+b}{1+4ab} = 1 - \frac{1}{1+4ab} \\
&\ge 1 - \frac{1}{1 + 4\cdot\frac{1}{4}} = \frac{1}{2}.
\end{aligned}$$
Dấu "$=$" xảy ra khi $a = b = \dfrac{1}{2}$.

**Thí dụ 2.1.2 (Chuyên Kiên Giang 2018–2019).** *Cho $x, y, z$ là các số thực dương thỏa mãn $x+y+z = 2$. Chứng minh rằng*
$$\frac{x^2}{y+z} + \frac{y^2}{z+x} + \frac{z^2}{x+y} \ge 1.$$

*Lời giải.* Áp dụng bất đẳng thức cộng mẫu ta có:
$$\frac{x^2}{y+z} + \frac{y^2}{z+x} + \frac{z^2}{x+y} \ge \frac{(x+y+z)^2}{2(x+y+z)} = \frac{x+y+z}{2} = 1.$$
Dấu "$=$" xảy ra $\Leftrightarrow x = y = z = \dfrac{2}{3}$.

**Thí dụ 2.1.3 (Chuyên Toán tỉnh Bình Phước 2011–2012).** *Cho $a, b, c$ là ba số dương thỏa mãn điều kiện $a+b+c \le 3$. Chứng minh rằng*
$$\frac{1}{1+ab} + \frac{1}{1+bc} + \frac{1}{1+ca} \ge \frac{3}{2}.$$

*Lời giải.* Áp dụng bất đẳng thức cộng mẫu, ta có:
$$A = \frac{1}{1+ab} + \frac{1}{1+bc} + \frac{1}{1+ca} \ge \frac{9}{3+ab+bc+ca}.$$
Mặt khác dễ thấy:
$$ab+bc+ca \le \frac{(a+b+c)^2}{3}.$$
Mà $a+b+c \le 3$ nên $ab+bc+ca \le 3$. Do đó:
$$A \ge \frac{9}{3+ab+bc+ca} \ge \frac{9}{3+3} = \frac{3}{2}.$$
Dấu "$=$" xảy ra khi
$$\begin{cases} 1+ab = 1+bc = 1+ca \\ a = b = c \\ a+b+c = 3 \end{cases} \Leftrightarrow a = b = c = 1.$$

**Thí dụ 2.1.4 (Chuyên Phú Thọ 2009–2010).** *Cho các số thực dương $a, b, c$ thỏa mãn $ab+bc+ca = 3$. Chứng minh rằng*
$$\frac{1}{a^2+2} + \frac{1}{b^2+2} + \frac{1}{c^2+2} \le 1.$$

*Lời giải.* Từ giả thiết ta có:
$$\begin{aligned}
\frac{1}{a^2+2} + \frac{1}{b^2+2} + \frac{1}{c^2+2} \le 1 &\Leftrightarrow \frac{2}{a^2+2} + \frac{2}{b^2+2} + \frac{2}{c^2+2} \le 2 \\
&\Leftrightarrow \left(\frac{2}{a^2+2}-1\right) + \left(\frac{2}{b^2+2}-1\right) + \left(\frac{2}{c^2+2}-1\right) \le -1 \\
&\Leftrightarrow \frac{a^2}{a^2+2} + \frac{b^2}{b^2+2} + \frac{c^2}{c^2+2} \ge 1.
\end{aligned}$$
Áp dụng bất đẳng thức cộng mẫu ta có:
$$\begin{aligned}
\frac{a^2}{a^2+2} + \frac{b^2}{b^2+2} + \frac{c^2}{c^2+2} &\ge \frac{(a+b+c)^2}{a^2+b^2+c^2+6} \\
&= \frac{(a+b+c)^2}{a^2+b^2+c^2+2(ab+bc+ca)} = \frac{(a+b+c)^2}{(a+b+c)^2} = 1.
\end{aligned}$$
Dấu "$=$" xảy ra khi $a = b = c = 1$.

**Thí dụ 2.1.5 (Chuyên Thái Nguyên 2018–2019).** *Cho $x, y, z$ là các số thực dương thỏa mãn $x^2+y^2+z^2 = 8$. Chứng minh rằng*
$$\frac{x^2}{\sqrt{8x^2+3y^2+14xy}} + \frac{y^2}{\sqrt{8y^2+3z^2+14yz}} + \frac{z^2}{\sqrt{8z^2+3x^2+14zx}} \ge \frac{x+y+z}{5}.$$

*Lời giải.* Áp dụng bất đẳng thức Cauchy ta có $x^2+y^2 \ge 2xy$. Suy ra
$$\sqrt{8x^2+3y^2+14xy} = \sqrt{8x^2+3y^2+12xy+2xy} \le \sqrt{8x^2+3y^2+12xy+x^2+y^2}.$$
Do đó:
$$\sqrt{8x^2+3y^2+14xy} \le \sqrt{9x^2+12xy+4y^2} = \sqrt{(3x+2y)^2} = 3x+2y.$$
Chứng minh tương tự ta có:
$$\sqrt{8y^2+3z^2+14yz} \le 3y+2z; \qquad \sqrt{8z^2+3x^2+14zx} \le 3z+2x.$$
Áp dụng bất đẳng thức cộng mẫu $\dfrac{a^2}{x}+\dfrac{b^2}{y}+\dfrac{c^2}{z} \ge \dfrac{(a+b+c)^2}{x+y+z}$, ta được:
$$\text{VT} \ge \frac{x^2}{3x+2y} + \frac{y^2}{3y+2z} + \frac{z^2}{3z+2x} \ge \frac{(x+y+z)^2}{3x+2y+3y+2z+3z+2x} = \frac{x+y+z}{5}.$$
Dấu "$=$" xảy ra $\Leftrightarrow x = y = z = \dfrac{2\sqrt{6}}{3}$.

**Thí dụ 2.1.6 (Chuyên Bình Thuận 2019–2020).** *Cho $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$. Chứng minh rằng*
$$\frac{yz}{x^2(y+z)} + \frac{zx}{y^2(z+x)} + \frac{xy}{z^2(x+y)} \ge \frac{1}{2}(xy+yz+zx).$$

*Lời giải.* Chia hai vế cho $xyz$, ta được:
$$\frac{yz}{x^2(y+z)} + \frac{zx}{y^2(z+x)} + \frac{xy}{z^2(x+y)} \ge \frac{1}{2}(xy+yz+zx) \Leftrightarrow \frac{\dfrac{1}{x^2}}{\dfrac{1}{y}+\dfrac{1}{z}} + \frac{\dfrac{1}{y^2}}{\dfrac{1}{z}+\dfrac{1}{x}} + \frac{\dfrac{1}{z^2}}{\dfrac{1}{x}+\dfrac{1}{y}} \ge \frac{1}{2}\left(\frac{1}{x}+\frac{1}{y}+\frac{1}{z}\right).$$
Đặt $\dfrac{1}{x}=a;\; \dfrac{1}{y}=b;\; \dfrac{1}{z}=c$ và áp dụng bất đẳng thức cộng mẫu tổng quát ta được:
$$\frac{a^2}{b+c} + \frac{b^2}{c+a} + \frac{c^2}{a+b} \ge \frac{(a+b+c)^2}{2(a+b+c)} = \frac{a+b+c}{2}.$$
Ta suy ra điều phải chứng minh. Dấu "$=$" xảy ra $\Leftrightarrow x = y = z = 1$.

**Thí dụ 2.1.7 (Chuyên Đăk Lăk 2019–2020).** *Cho các số thực dương $a, b, c$ thỏa mãn $a^2+b^2+c^2 = 3$. Chứng minh rằng*
$$\frac{a^3+b^3}{a+2b} + \frac{b^3+c^3}{b+2c} + \frac{c^3+a^3}{c+2a} \ge 2.$$

*Lời giải.* Lần lượt áp dụng các bất đẳng thức cộng mẫu ta có:
$$\begin{aligned}
\frac{a^3}{a+2b} + \frac{b^3}{b+2c} + \frac{c^3}{c+2a} &= \frac{a^4}{a^2+2ab} + \frac{b^4}{b^2+2bc} + \frac{c^4}{c^2+2ac} \\
&\ge \frac{(a^2+b^2+c^2)^2}{a^2+b^2+c^2+2(ab+bc+ca)} \\
&\ge \frac{(a^2+b^2+c^2)^2}{a^2+b^2+c^2+2(a^2+b^2+c^2)} = \frac{3^2}{9} = 1.
\end{aligned}$$
Tương tự vậy, ta có:
$$\begin{aligned}
\frac{b^3}{a+2b} + \frac{c^3}{b+2c} + \frac{a^3}{c+2a} &= \frac{b^4}{ab+2b^2} + \frac{c^4}{bc+2c^2} + \frac{a^4}{ca+2a^2} \\
&\ge \frac{(a^2+b^2+c^2)^2}{2(a^2+b^2+c^2)+(ab+bc+ca)} \\
&\ge \frac{(a^2+b^2+c^2)^2}{2(a^2+b^2+c^2)+(a^2+b^2+c^2)} = \frac{3^2}{9} = 1.
\end{aligned}$$
Ta suy ra điều phải chứng minh. Dấu "$=$" xảy ra khi $a = b = c = 1$.

### 2.2. Sử dụng bất đẳng thức rã mẫu

Giả thiết của bài toán là điều cực kỳ quan trọng để chúng ta định hình sử dụng đến bất đẳng thức cộng mẫu hay rã mẫu. Ta hãy cùng theo dõi các thí dụ sau.

**Thí dụ 2.2.1 (Chuyên Tin Hà Nội 2019–2020).** *Cho các số thực dương $a, b, c$ thỏa mãn $ab+bc+ca+abc = 4$.*

*1) Chứng minh rằng: $\dfrac{1}{a+2} + \dfrac{1}{b+2} + \dfrac{1}{c+2} = 1$.*

*2) Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{1}{\sqrt{2(a^2+b^2)+4}} + \frac{1}{\sqrt{2(b^2+c^2)+4}} + \frac{1}{\sqrt{2(c^2+a^2)+4}}.$$

*Lời giải.*

1) Ta biến đổi điều cần chứng minh tương đương với giả thiết như sau:
$$\begin{aligned}
\frac{1}{a+2} + \frac{1}{b+2} + \frac{1}{c+2} = 1 &\Leftrightarrow (b+2)(c+2)+(c+2)(a+2)+(a+2)(b+2) = (b+2)(c+2)(a+2) \\
&\Leftrightarrow ab+bc+ca+4(a+b+c)+12 = abc+2(ab+bc+ca)+4(a+b+c)+8 \\
&\Leftrightarrow ab+bc+ca+abc = 4.
\end{aligned}$$

2) Căn cứ vào câu 1, sau khi giải xong có thể xem nó là giả thiết, như vậy các biến được rã ra nằm ở các phân số riêng biệt, điều đó giúp chúng ta định hướng lời giải. Theo bất đẳng thức Cauchy, với mọi số dương $x, y$ ta có:
$$2(x^2+y^2) \ge (x+y)^2 \quad \text{và} \quad \frac{1}{x+y} \le \frac{1}{4}\left(\frac{1}{x}+\frac{1}{y}\right),$$
do đó:
$$\frac{1}{\sqrt{2(a^2+b^2)+4}} \le \frac{1}{a+b+4} = \frac{1}{(a+2)+(b+2)} \le \frac{1}{4}\left(\frac{1}{a+2}+\frac{1}{b+2}\right).$$
*(Lưu ý bản in: biểu thức dưới dấu căn ở đây được đánh giá $\sqrt{2(a^2+b^2)}+4$ hay trong đề bài là $\dfrac{1}{\sqrt{2(a^2+b^2)}+4}$, tương tự cho các số hạng còn lại.)*

Tương tự vậy, ta được:
$$\frac{1}{\sqrt{2(b^2+c^2)}+4} \le \frac{1}{4}\left(\frac{1}{b+2}+\frac{1}{c+2}\right); \qquad \frac{1}{\sqrt{2(c^2+a^2)}+4} \le \frac{1}{4}\left(\frac{1}{c+2}+\frac{1}{a+2}\right).$$
Cộng vế theo vế ba bất đẳng thức, ta được:
$$\frac{1}{\sqrt{2(a^2+b^2)}+4} + \frac{1}{\sqrt{2(b^2+c^2)}+4} + \frac{1}{\sqrt{2(c^2+a^2)}+4} \le \frac{1}{2}\left(\frac{1}{a+2}+\frac{1}{b+2}+\frac{1}{c+2}\right) = \frac{1}{2}.$$
Như vậy giá trị lớn nhất của $P$ là $\dfrac{1}{2}$, đạt được khi $a = b = c = 1$.

**Thí dụ 2.2.2 (Chuyên Ninh Bình 2016–2017).** *Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng*
$$\frac{1}{ab+a+2} + \frac{1}{bc+b+2} + \frac{1}{ca+c+2} \le \frac{3}{4}.$$

*Nhận xét.* Vì mẫu số không đầy đủ các biến nên ta liên tưởng đến bất đẳng thức cộng mẫu hoặc rã mẫu, song trong trường hợp này, rã mẫu là hợp lý vì bất đẳng thức có dấu $\le$.

*Lời giải.* Ta có:
$$\frac{1}{ab+a+2} = \frac{c}{abc+ac+2c} = \frac{1}{\left(\dfrac{1}{c}+1\right)+(a+1)} \le \frac{1}{4}\left(\frac{c}{c+1}+\frac{1}{a+1}\right).$$
Tương tự vậy, ta được:
$$\frac{1}{bc+b+2} \le \frac{1}{4}\left(\frac{a}{a+1}+\frac{1}{b+1}\right); \qquad \frac{1}{ca+c+2} \le \frac{1}{4}\left(\frac{b}{b+1}+\frac{1}{c+1}\right).$$
Cộng vế theo vế ba bất đẳng thức, ta được điều phải chứng minh. Dấu "$=$" xảy ra khi $a = b = c = 1$.

**Thí dụ 2.2.3 (Chuyên Phú Yên 2010–2011).** *Cho ba số dương $x, y, z$ thỏa mãn $\dfrac{1}{x}+\dfrac{1}{y}+\dfrac{1}{z} = 2010$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{1}{2x+y+z} + \frac{1}{2y+z+x} + \frac{1}{2z+x+y}.$$

*Lời giải.* Ta có:
$$\frac{1}{2x+y+z} = \frac{1}{x+y+x+z} \le \frac{1}{4}\left(\frac{1}{x+y}+\frac{1}{x+z}\right).$$
Tương tự ta có:
$$\frac{1}{2y+z+x} \le \frac{1}{4}\left(\frac{1}{y+z}+\frac{1}{y+x}\right); \qquad \frac{1}{2z+x+y} \le \frac{1}{4}\left(\frac{1}{z+x}+\frac{1}{z+y}\right).$$
Cộng theo vế các bất đẳng thức trên ta được:
$$P = \frac{1}{2x+y+z} + \frac{1}{2y+z+x} + \frac{1}{2z+x+y} \le \frac{1}{4}\left(\frac{1}{x}+\frac{1}{y}+\frac{1}{z}\right) = \frac{2010}{4} = \frac{1005}{2}.$$
Vậy giá trị lớn nhất của $P$ là $\dfrac{1005}{2}$ đạt được khi $x = y = z = \dfrac{1}{670}$.

**Thí dụ 2.2.4 (Chuyên Hưng Yên 2017–2018).** *Cho ba số $a, b, c$ dương và $a^4b^4+b^4c^4+c^4a^4 = 3a^4b^4c^4$. Chứng minh*
$$\frac{1}{a^3b+2c^2+1} + \frac{1}{b^3c+2a^2+1} + \frac{1}{c^3a+2b^2+1} \le \frac{3}{4}.$$

*Lời giải.* Ta có:
$$a^4b^4+b^4c^4+c^4a^4 = 3a^4b^4c^4 \Leftrightarrow \frac{1}{a^4}+\frac{1}{b^4}+\frac{1}{c^4} = 3 \quad (1).$$
Sử dụng bất đẳng thức Cauchy cho 4 số dương ta được:
$$\frac{1}{a^4}+\frac{1}{a^4}+\frac{1}{a^4}+\frac{1}{b^4} \ge 4\sqrt[4]{\frac{1}{a^{12}}\cdot\frac{1}{b^4}} = \frac{4}{a^3b}.$$
Làm tương tự và cộng theo vế ta được:
$$\frac{1}{a^4}+\frac{1}{b^4}+\frac{1}{c^4} \ge \frac{1}{a^3b}+\frac{1}{b^3c}+\frac{1}{c^3a} \quad (2).$$
Mặt khác $\dfrac{1}{a^4}+1 \ge \dfrac{2}{a^2}$. Làm tương tự và cộng lại ta được:
$$\frac{1}{a^2}+\frac{1}{b^2}+\frac{1}{c^2} \le \frac{1}{2}\left(\frac{1}{a^4}+\frac{1}{b^4}+\frac{1}{c^4}\right)+\frac{3}{2} \quad (3).$$
Áp dụng bất đẳng thức rã mẫu ta được:
$$\frac{1}{a^3b+2c^2+1} = \frac{1}{a^3b+c^2+c^2+1} \le \frac{1}{16}\left(\frac{1}{a^3b}+\frac{1}{c^2}+\frac{1}{c^2}+1\right) = \frac{1}{16}\left(\frac{1}{a^3b}+\frac{2}{c^2}+1\right).$$
Tương tự:
$$\frac{1}{b^3c+2a^2+1} \le \frac{1}{16}\left(\frac{1}{b^3c}+\frac{2}{a^2}+1\right); \qquad \frac{1}{c^3a+2b^2+1} \le \frac{1}{16}\left(\frac{1}{c^3a}+\frac{2}{b^2}+1\right).$$
Cộng theo vế ta được:
$$\frac{1}{a^3b+2c^2+1} + \frac{1}{b^3c+2a^2+1} + \frac{1}{c^3a+2b^2+1} \le \frac{1}{16}\left(\frac{1}{a^3b}+\frac{1}{b^3c}+\frac{1}{c^3a}\right) + \frac{1}{8}\left(\frac{1}{a^2}+\frac{1}{b^2}+\frac{1}{c^2}\right) + \frac{3}{16}.$$
Từ (1), (2), (3) suy ra:
$$\begin{aligned}
\frac{1}{a^3b+2c^2+1} + \frac{1}{b^3c+2a^2+1} + \frac{1}{c^3a+2b^2+1} &\le \frac{1}{16}\left(\frac{1}{a^4}+\frac{1}{b^4}+\frac{1}{c^4}\right) + \frac{1}{16}\left(\frac{1}{a^4}+\frac{1}{b^4}+\frac{1}{c^4}+3\right) + \frac{3}{16} \\
&= \frac{3}{16} + \frac{6}{16} + \frac{3}{16} = \frac{3}{4}.
\end{aligned}$$
Dấu "$=$" xảy ra khi $a = b = c = 1$.

**Thí dụ 2.2.5.** *Cho ba số $a, b, c$ dương bất kỳ. Chứng minh*
$$\frac{a^2}{5a^2+(b+c)^2} + \frac{b^2}{5b^2+(c+a)^2} + \frac{c^2}{5c^2+(a+b)^2} \le \frac{1}{3}.$$

*Lời giải.* Áp dụng bất đẳng thức rã mẫu tổng quát $\dfrac{(a+b)^2}{x+y} \le \dfrac{a^2}{x}+\dfrac{b^2}{y}$ ta có:
$$\begin{aligned}
\frac{a^2}{5a^2+(b+c)^2} &= \frac{1}{9}\cdot\frac{[(1+2)a]^2}{(a^2+b^2+c^2)+2(2a^2+bc)} \\
&\le \frac{1}{9}\left(\frac{a^2}{a^2+b^2+c^2}+\frac{4a^2}{2(2a^2+bc)}\right) = \frac{1}{9}\left(\frac{a^2}{a^2+b^2+c^2}+\frac{2a^2}{2a^2+bc}\right).
\end{aligned}$$
Tương tự:
$$\frac{b^2}{5b^2+(c+a)^2} \le \frac{1}{9}\left(\frac{b^2}{a^2+b^2+c^2}+\frac{2b^2}{2b^2+ac}\right); \qquad \frac{c^2}{5c^2+(a+b)^2} \le \frac{1}{9}\left(\frac{c^2}{a^2+b^2+c^2}+\frac{2c^2}{2c^2+ab}\right).$$
Cộng ba bất đẳng thức trên, vế theo vế ta được:
$$\frac{a^2}{5a^2+(b+c)^2} + \frac{b^2}{5b^2+(c+a)^2} + \frac{c^2}{5c^2+(a+b)^2} \le \frac{1}{9}\left(1 + \frac{2a^2}{2a^2+bc} + \frac{2b^2}{2b^2+ac} + \frac{2c^2}{2c^2+ab}\right).$$
Ta sẽ chứng minh:
$$\begin{aligned}
\frac{1}{9}\left(1 + \frac{2a^2}{2a^2+bc} + \frac{2b^2}{2b^2+ac} + \frac{2c^2}{2c^2+ab}\right) \le \frac{1}{3} &\Leftrightarrow \frac{2a^2}{2a^2+bc} + \frac{2b^2}{2b^2+ac} + \frac{2c^2}{2c^2+ab} \le 2 \\
&\Leftrightarrow \frac{2a^2}{2a^2+bc}-1 + \frac{2b^2}{2b^2+ac}-1 + \frac{2c^2}{2c^2+ab}-1 \le -1 \\
&\Leftrightarrow \frac{-bc}{2a^2+bc} + \frac{-ac}{2b^2+ac} + \frac{-ab}{2c^2+ab} \le -1 \\
&\Leftrightarrow \frac{bc}{2a^2+bc} + \frac{ac}{2b^2+ac} + \frac{ab}{2c^2+ab} \ge 1.
\end{aligned}$$
Tiếp tục áp dụng bất đẳng thức cộng mẫu, ta có:
$$\frac{bc}{2a^2+bc} + \frac{ac}{2b^2+ac} + \frac{ab}{2c^2+ab} = \frac{b^2c^2}{2a^2bc+b^2c^2} + \frac{a^2c^2}{2b^2ac+a^2c^2} + \frac{a^2b^2}{2c^2ab+a^2b^2} \ge \frac{(ab+bc+ca)^2}{a^2b^2+b^2c^2+c^2a^2+2abc(a+b+c)} = 1.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b = c$.

**Thí dụ 2.2.6 (Chuyên Toán tỉnh Phú Thọ 2011–2012).** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\frac{2ab}{3a+8b+6c} + \frac{3bc}{3b+6c+a} + \frac{3ca}{9c+4a+4b} \le \frac{a+2b+3c}{9}.$$

*Lời giải.* Đặt $x = a, y = 2b, z = 3c$, khi đó bất đẳng thức trên được viết thành:
$$\frac{xy}{3x+4y+2z} + \frac{yz}{3y+4z+2x} + \frac{zx}{3z+4x+2y} \le \frac{x+y+z}{9}.$$
Ta có:
$$\begin{aligned}
\frac{xy}{3x+4y+2z} &= \frac{xy}{(x+2y)+(x+y+z)+(x+y+z)} \le \frac{xy}{9}\left(\frac{1}{x+2y}+\frac{1}{x+y+z}+\frac{1}{x+y+z}\right) \\
&\le \frac{xy}{9}\left(\frac{1}{9x}+\frac{2}{9y}+\frac{2}{x+y+z}\right) = \frac{2x+y}{81} + \frac{2xy}{9(x+y+z)}.
\end{aligned}$$
Tương tự:
$$\frac{yz}{3y+4z+2x} \le \frac{2y+z}{81} + \frac{2yz}{9(x+y+z)}, \qquad \frac{zx}{3z+4x+2y} \le \frac{2z+x}{81} + \frac{2zx}{9(x+y+z)}.$$
Cộng theo vế các bất đẳng thức trên ta được:
$$\frac{xy}{3x+4y+2z} + \frac{yz}{3y+4z+2x} + \frac{zx}{3z+4x+2y} \le \frac{x+y+z}{27} + \frac{2(xy+yz+zx)}{9(x+y+z)}.$$
Lại có $xy+yz+zx \le \dfrac{(x+y+z)^2}{3}$. Do đó:
$$\frac{x+y+z}{27} + \frac{2(xy+yz+zx)}{9(x+y+z)} \le \frac{x+y+z}{27} + \frac{2(x+y+z)}{27} = \frac{x+y+z}{9}.$$
Vậy $\dfrac{xy}{3x+4y+2z} + \dfrac{yz}{3y+4z+2x} + \dfrac{zx}{3z+4x+2y} \le \dfrac{x+y+z}{9}$.

Dấu "$=$" xảy ra khi $a = 2b = 3c$.

---

## 3. Bài tập rèn luyện

**Bài 1 (Chuyên Thừa Thiên Huế, 2018–2019).** Cho $a, b, c$ là ba số dương thỏa mãn $\sqrt{ab}+\sqrt{bc}+\sqrt{ca} = 1$. Tìm GTNN của biểu thức
$$A = \frac{a^2}{a+b} + \frac{b^2}{b+c} + \frac{c^2}{c+a}.$$

**Bài 2 (Chuyên Ninh Thuận, 2016–2017).** Cho $a, b, c$ là ba số dương thỏa mãn $\dfrac{1}{a+b}+\dfrac{1}{b+c}+\dfrac{1}{c+a} = 12$ *(bản in ghi $\frac{1}{c+1}$)*. Chứng minh rằng
$$\frac{1}{2a+3b+3c} + \frac{1}{2b+3c+3a} + \frac{1}{2c+3a+3b} \le 3.$$

**Bài 3 (Chuyên Lam Sơn, 2016–2017).** Cho $a, b, c$ là ba số dương thỏa mãn $a+b+c \le \dfrac{3}{2}$. Tìm GTNN của biểu thức
$$B = \frac{a(bc+1)^2}{c^2(ca+1)} + \frac{b(ca+1)^2}{a^2(ab+1)} + \frac{c(ab+1)^2}{b^2(bc+1)}.$$

**Bài 4 (Chuyên Nam Định, 2015–2016).** Cho $a, b, c$ là ba số dương. Chứng minh rằng
$$\frac{4a^2+(b-c)^2}{2a^2+b^2+c^2} + \frac{4b^2+(c-a)^2}{a^2+2b^2+c^2} + \frac{4c^2+(a-b)^2}{a^2+b^2+2c^2} \ge 3.$$

**Bài 5 (Chuyên Cần Thơ, 2015–2016).** Cho $a, b, c$ là ba số dương thỏa mãn $ab+bc+ca = 2abc$. Tìm GTNN của biểu thức
$$D = \frac{a}{c(c+a)} + \frac{b}{a(a+b)} + \frac{c}{b(b+c)}.$$

**Bài 6 (Chuyên Vũng Tàu, 2011–2012).** Cho $a, b, c$ là ba số dương thỏa mãn $3a+4b+5c = 12$. Tìm GTLN của biểu thức
$$E = \frac{ab}{ab+a+b} + \frac{bc}{bc+b+c} + \frac{ca}{ac+c+a}.$$

**Bài 7 (Chuyên KHTN Hà Nội vòng 2, 2017–2018).** Với $a, b, c$ là các số thực dương thỏa mãn $ab+bc+ca+abc = 2$. Tìm GTLN của biểu thức
$$M = \frac{a+1}{a^2+2a+2} + \frac{b+1}{b^2+2b+2} + \frac{c+1}{c^2+2c+2}.$$

**Bài 8 (Chuyên Toán Tỉnh Phú Thọ 2011–2012).** Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{2ab}{3a+8b+6c} + \frac{3bc}{3b+6c+a} + \frac{3ca}{9c+4a+4b} \le \frac{a+2b+3c}{9}.$$

**Bài 9 (Chuyên Toán Vĩnh Phúc 2012–2013).** Cho $a, b, c$ là các số thực dương thỏa mãn $a+b+c = 1$. Tìm GTNN của biểu thức
$$P = \frac{1}{abc} + \frac{1}{1-2(ab+bc+ca)}.$$

**Bài 10 (Chuyên Thái Bình 2014–2015).** Cho các số dương $x, y, z$ thỏa mãn $x(x+1)+y(y+1)+z(z+1) \le 18$. Tìm GTNN của biểu thức
$$B = \frac{1}{x+y+1} + \frac{1}{y+z+1} + \frac{1}{z+x+1}.$$

**Bài 11 (Chuyên Thanh Hóa 2014–2015).** Cho $x, y, z$ là các số thực dương thỏa mãn $\sqrt{x^2+y^2}+\sqrt{y^2+z^2}+\sqrt{z^2+x^2} = 2014$. Tìm GTNN của biểu thức
$$P = \frac{x^2}{y+z} + \frac{y^2}{z+x} + \frac{z^2}{x+y}.$$

**Bài 12 (Chuyên Toán Bình Thuận 2015–2016).** Cho $x, y, z$ là các số dương thỏa mãn $x+y+z = 3\sqrt{2}$. Chứng minh rằng
$$\frac{1}{\sqrt{x(3y+5z)}} + \frac{1}{\sqrt{y(3z+5x)}} + \frac{1}{\sqrt{z(3x+5y)}} \ge \frac{3}{4}.$$

**Bài 13 (Chuyên toán Bình Phước 2015–2016).** Cho $a, b$ là các số thực dương thỏa mãn $a+b = ab$. Tìm giá trị nhỏ nhất của biểu thức
$$P = \frac{1}{a^2+2a} + \frac{1}{b^2+2b} + \sqrt{(1+a^2)(1+b^2)}.$$

**Bài 14 (Chuyên Toán Bắc Giang 2015–2016).** Cho $a, b, c$ là các số dương thỏa mãn điều kiện $a+b+c \ge 3$. Chứng minh rằng
$$\frac{a^4}{(a+2)(b+2)} + \frac{b^4}{(b+2)(c+2)} + \frac{c^4}{(c+2)(a+2)} \ge \frac{1}{3}.$$
