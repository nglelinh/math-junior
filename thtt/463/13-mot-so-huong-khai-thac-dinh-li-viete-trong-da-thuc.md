---
layout: thtt_article
title: "Một số hướng khai thác định lí Viète trong đa thức"
slug: "13-mot-so-huong-khai-thac-dinh-li-viete-trong-da-thuc"
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Thành Nhân (GV THPT chuyên Hùng Vương, Bình Dương)"
issue: 463
month: "01"
year: 2016
magazine_pages: "33–38"
pages: "33–38"
lang: vi
permalink: /thtt/463/13-mot-so-huong-khai-thac-dinh-li-viete-trong-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-diendan-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán">
</figure>

Định lí Viète là một định lí rất quan trọng trong chương trình toán phổ thông. Định lí cho ta mối quan hệ giữa các tổng đối xứng sơ cấp của các nghiệm đa thức với các hệ số của nó. Trong bài viết này chúng ta sẽ cùng khai thác một số ứng dụng của định lí Viète trong các bài toán liên quan đến nghiệm của đa thức. Các dạng toán này cũng thường xuyên xuất hiện trong các đề thi học sinh giỏi, các đề thi Olympic trong nước, khu vực và quốc tế. Trước hết ta nhắc lại phát biểu của định lí Viète tổng quát.

**Định lí Viète thuận.** Cho đa thức $P(x) = a_0 x^n + a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_n$ ($a_0 \ne 0$) có $n$ nghiệm là $x_1, x_2, \dots, x_n$. Khi đó ta có:

$$\begin{cases}
S_1 = x_1 + x_2 + \dots + x_n = -\dfrac{a_1}{a_0} \\
S_2 = x_1 x_2 + x_1 x_3 + \dots + x_1 x_n + \dots + x_{n-1} x_n = \dfrac{a_2}{a_0} \\
\dots \\
S_n = x_1 x_2 \dots x_n = (-1)^n \dfrac{a_n}{a_0}.
\end{cases}$$

**Định lí Viète đảo.** Ngược lại nếu có các số $x_1, x_2, \dots, x_n$ thỏa mãn

$$\begin{cases}
x_1 + x_2 + \dots + x_n = S_1 \\
x_1 x_2 + x_1 x_3 + \dots + x_1 x_n + \dots + x_{n-1} x_n = S_2 \\
\dots \\
x_1 x_2 \dots x_n = S_n
\end{cases}$$

thì $x_1, x_2, \dots, x_n$ là các nghiệm của đa thức $P(x) = x^n - S_1 x^{n-1} + S_2 x^{n-2} + \dots + (-1)^n S_n$.

Bây giờ ta cùng xét một số hướng khai thác của định lí Viète trong đa thức.

## Hướng thứ nhất: Xác định đa thức

**Bài toán 1** *(Đề thi Gặp gỡ toán học 2015 – khối 11).* *Cho $a < b < c$ là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$ $(1)$.*

*a) Hãy tính giá trị của biểu thức $A = \dfrac{1 - a}{1 + a} + \dfrac{1 - b}{1 + b} + \dfrac{1 - c}{1 + c}$.*

*b) Lập phương trình bậc ba có ba nghiệm là $a^2 - 2, b^2 - 2, c^2 - 2$.*

*c) Chứng minh rằng $a^2 - c = b^2 - a = c^2 - b = 2$.*

**Lời giải.**

a) Ta có:

$$A = 3 - 2\left(\frac{a}{1 + a} + \frac{b}{1 + b} + \frac{c}{1 + c}\right) = 3 - 2\left(\frac{a + b + c + 2(ab + bc + ca) + 3abc}{1 + a + b + c + ab + bc + ca + abc}\right).$$

Áp dụng định lí Viète ta có $a + b + c = 0$, $ab + bc + ca = -3$, $abc = -1$. Thay vào ta tính được $A = -3$.

b) Ta có:

$$\begin{aligned}
S_1 &= a^2 - 2 + b^2 - 2 + c^2 - 2 = (a + b + c)^2 - 2(ab + bc + ca) - 6 = 0. \\
S_2 &= (a^2 - 2)(b^2 - 2) + (b^2 - 2)(c^2 - 2) + (c^2 - 2)(a^2 - 2) \\
    &= (a^2 b^2 + b^2 c^2 + c^2 a^2) - 4(a^2 + b^2 + c^2) + 12 \\
    &= (ab + bc + ca)^2 - 2abc(a + b + c) - 4\big[(a + b + c)^2 - 2(ab + bc + ca)\big] + 12 = -3. \\
S_3 &= (a^2 - 2)(b^2 - 2)(c^2 - 2) = (abc)^2 - 2(a^2 b^2 + b^2 c^2 + c^2 a^2) + 4(a^2 + b^2 + c^2) - 8 = -1.
\end{aligned}$$

Theo định lí Viète đảo thì $a^2 - 2, b^2 - 2, c^2 - 2$ cũng là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$.

c) Ta để ý là do các số $(a^2 - 2, b^2 - 2, c^2 - 2)$ cũng là nghiệm của $(1)$ nên ta suy ra bộ số $(a^2 - 2, b^2 - 2, c^2 - 2)$ là một hoán vị của bộ số $(a, b, c)$. Xét hàm số $f(x) = x^3 - 3x + 1$ thì $f(x)$ liên tục trên $\mathbb{R}$.

Ta có $f(-2) < 0$, $f\left(-\dfrac{9}{5}\right) > 0$, $f(0) > 0$, $f(1) < 0$, $f\left(\dfrac{8}{5}\right) > 0$ nên ta suy ra các nghiệm $a, b, c$ thỏa mãn $-2 < a < -\dfrac{9}{5} < 0 < b < 1 < c < \dfrac{8}{5}$. Từ cách chỉ ra nghiệm ở trên ta suy ra $b^2 < c^2 < a^2 \Rightarrow b^2 - 2 < c^2 - 2 < a^2 - 2$. Do đó $b^2 - 2 = a$, $c^2 - 2 = b$, $a^2 - 2 = c$. Suy ra $a^2 - c = b^2 - a = c^2 - b = 2$.

*Nhận xét.* Trong câu c) mấu chốt ở chỗ chỉ ra bộ số $(a^2 - 2, b^2 - 2, c^2 - 2)$ là một hoán vị của bộ số $(a, b, c)$. Áp dụng tính chất liên tục của hàm $f$ ta chỉ ra được các khoảng chứa nghiệm. Khi áp dụng định lí Viète kết hợp đánh giá bằng bất đẳng thức ta có nhiều bài toán thú vị.

**Bài toán 2** *(Olympic 30-4, THPT chuyên Tiền Giang đề nghị).* *Gọi $x_i,\; i = \overline{1; 2011}$ là các nghiệm của đa thức $P(x) = x^{2011} + 2011x^{2010} + a_{2009} x^{2009} + \dots + a_0$. Biết rằng ta có $x_1^{64} + x_2^{64} + \dots + x_{2011}^{64} = 2011$. Hãy xác định đa thức $P(x)$.*

**Lời giải.** Áp dụng định lí Viète ta có $\displaystyle\sum_{i=1}^{2011} x_i = -2011$.

Áp dụng bất đẳng thức Bunyakovsky ta có:

$$2011^2 = \left(\sum_{i=1}^{2011} x_i\right)^2 \le 2011\left(\sum_{i=1}^{2011} x_i^2\right) \Rightarrow 2011^4 \le 2011^2\left(\sum_{i=1}^{2011} x_i^2\right)^2.$$

Lại áp dụng BĐT Bunyakovsky ta có $\left(\displaystyle\sum_{i=1}^{2011} x_i^2\right)^2 \le 2011\left(\displaystyle\sum_{i=1}^{2011} x_i^4\right) \Rightarrow 2011^4 = \left(\displaystyle\sum_{i=1}^{2011} x_i\right)^4 \le 2011^3\left(\displaystyle\sum_{i=1}^{2011} x_i^4\right)$.

Biến đổi tương tự ta thu được $\left(\displaystyle\sum_{i=1}^{2011} x_i\right)^8 \le 2011^7\left(\displaystyle\sum_{i=1}^{2011} x_i^8\right)$.

Cuối cùng đi đến $\left(\displaystyle\sum_{i=1}^{2011} x_i\right)^{64} \le 2011^{63}\left(\displaystyle\sum_{i=1}^{2011} x_i^{64}\right) = 2011^{64}$ $(1)$.

Nhưng $\displaystyle\sum_{i=1}^{2011} x_i = -2011$ nên từ $(1)$ ta suy ra BĐT Bunyakovsky xảy ra dấu bằng. Chứng tỏ các nghiệm bằng nhau và bằng $-1$. Do đó đa thức cần tìm là $P(x) = (x + 1)^{2011}$.

*Nhận xét.* Trong bài toán trên điều cốt lõi là việc chỉ ra các nghiệm bằng nhau. Ta cũng có thể dùng bất đẳng thức Hölder để đánh giá bất đẳng thức $(1)$. Bây giờ ta sẽ xét một dạng toán mà dấu đẳng thức không xảy ra.

**Bài toán 3** *(Olympic 30-4, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam đề nghị).* *Cho đa thức $P(x) = a_0 x^{2008} + a_1 x^{2007} + a_2 x^{2006} + \dots + a_{2008}$ có $2008$ nghiệm phân biệt. Chứng minh rằng $2007 a_1^2 > 4016 a_0 a_2$.*

**Lời giải.** Vì đa thức có $2008$ nghiệm nên ta có $P(x) = a_0(x - x_1)(x - x_2)\dots(x - x_{2008})$ và $a_0 \ne 0$. BĐT tương đương với $2007\left(\dfrac{a_1}{a_0}\right)^2 > 4016\dfrac{a_2}{a_0}$ $(1)$.

Áp dụng định lí Viète ta có $S_1 = x_1 + x_2 + \dots + x_{2008} = \dfrac{-a_1}{a_0}$; $S_2 = x_1 x_2 + \dots + x_1 x_{2008} + \dots + x_{2007} x_{2008} = \dfrac{a_2}{a_0}$.

Như vậy ta có $S_1^2 = \displaystyle\sum_{i=1}^{2008} x_i^2 + 2S_2$. Dễ thấy:

$$(1) \Leftrightarrow 2007 S_1^2 > 4016 S_2 \Leftrightarrow 2007\left(\sum_{i=1}^{2008} x_i^2 + 2S_2\right) > 4016 S_2 \Leftrightarrow 2008\left(\sum_{i=1}^{2008} x_i^2\right) > \sum_{i=1}^{2008} x_i^2 + 2S_2$$

$$\Leftrightarrow \underbrace{(1 + 1 + \dots + 1)}_{2008\text{ số } 1}\left(\sum_{i=1}^{2008} x_i^2\right) > (x_1 + x_2 + \dots + x_{2008})^2.$$

BĐT cuối đúng theo BĐT Bunyakovsky và các nghiệm khác nhau nên dấu bằng không xảy ra.

*Nhận xét.* Ở bài toán trên ta sử dụng giả thiết các nghiệm phân biệt để suy ra dấu đẳng thức trong đánh giá không xảy ra. Ta có bài toán tổng quát hơn: *Cho đa thức $P(x) = a_0 x^n + a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_n$ có $n$ nghiệm thực phân biệt. Chứng minh rằng $\dfrac{n - 1}{n} > \dfrac{2a_0 a_2}{a_1^2}$ (với $a_1 \ne 0$).* (TH&amp;TT tháng 2 năm 2013).

**Bài toán 4** *(Áo – Ba Lan 1979).* *Hãy tìm tất cả các đa thức $P_n(x)$ có hệ số nguyên và dưới dạng $P_n(x) = n!\,x^n + a_{n-1}x^{n-1} + \dots + a_1 x + (-1)^n n(n + 1)$ có $n$ nghiệm thực $x_1, x_2, \dots, x_n$ thỏa mãn điều kiện $x_k \in [k; k + 1]$ với $k = 1, 2, \dots, n$ và $n \ge 1$.*

**Lời giải.** Với $n = 1$ đa thức có nghiệm $x = 2 \in [1; 2]$, nên $n = 1$ thỏa mãn (đa thức $P_1(x) = x - 2$). Với $n = 2$ đa thức có dạng $P_2(x) = 2x^2 + a_1 x + 6$. Ta phải tìm $a_1$ để phương trình có nghiệm thỏa mãn $1 \le x_1 \le 2 \le x_2 \le 3$.

Theo định lí Viète ta có $x_1 + x_2 = -\dfrac{a_1}{2}$, $x_1 x_2 = 3$. Ta suy ra $a_1 < 0$. Lại có:

$$0 \le x_2 - x_1 \le 2 \Rightarrow 0 \le (x_2 - x_1)^2 \le 4 \Rightarrow 0 \le \frac{a_1^2}{4} - 12 \le 4 \Leftrightarrow 48 \le a_1^2 \le 64.$$

Suy ra $a_1 = -7;\; a_1 = -8$. Vậy đa thức cần tìm là $P_2(x) = 2x^2 - 7x + 6$ hoặc $P_2(x) = 2x^2 - 8x + 6$. Thử lại ta thấy các đa thức này thỏa mãn.

Với $n \ge 3$, ta có $P_n(x) = n!(x - x_1)(x - x_2)\dots(x - x_n)$ do đa thức có $n$ nghiệm. Suy ra $P(0) = (-1)^n n(n + 1) = (-1)^n n!\, x_1 x_2 \dots x_n$. Do đó $x_1 x_2 \dots x_n = \dfrac{n(n + 1)}{n!} < n!$. Nhưng do $x_k \in [k; k + 1]$ nên $x_1 x_2 \dots x_n \ge n! > \dfrac{n(n + 1)}{n!}$. Mâu thuẫn này chứng tỏ khi $n \ge 3$ không tồn tại đa thức như thế.

*Nhận xét.* Ở lời giải trên trong khi đánh giá hệ số $a_1$ ta đã sử dụng định lí Viète. Ngoài ra ta cũng có thể sử dụng định lí đảo về dấu của tam thức bậc hai.

## Hướng thứ hai: Đánh giá hệ số đa thức

**Bài toán 5.** *Giả sử đa thức $P(x) = x^3 - x^2 + ax + b$ có ba nghiệm thực $x_1, x_2, x_3$ đều lớn hơn $-1$. Chứng minh rằng $\dfrac{2a - 3b + 1}{a - b + 2} \le \dfrac{3}{4}$ $(1)$.*

**Lời giải.** Theo định lí Viète ta có $x_1 + x_2 + x_3 = 1$, $x_1 x_2 + x_2 x_3 + x_3 x_1 = a$, $x_1 x_2 x_3 = -b$. Thay vào $(1)$ ta được:

$$\begin{aligned}
&\frac{2(x_1 x_2 + x_2 x_3 + x_3 x_1) + 3x_1 x_2 x_3 + x_1 + x_2 + x_3}{x_1 x_2 + x_2 x_3 + x_3 x_1 + x_1 x_2 x_3 + 1} \le \frac{3(x_1 + x_2 + x_3)}{3 + x_1 + x_2 + x_3} \\
\Leftrightarrow\;& \frac{x_1}{1 + x_1} + \frac{x_2}{1 + x_2} + \frac{x_3}{1 + x_3} \le \frac{3(x_1 + x_2 + x_3)}{3 + x_1 + x_2 + x_3} \\
\Leftrightarrow\;& 1 - \frac{1}{1 + x_1} + 1 - \frac{1}{1 + x_2} + 1 - \frac{1}{1 + x_3} \le 3 - \frac{9}{3 + x_1 + x_2 + x_3} \\
\Leftrightarrow\;& \frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \frac{1}{1 + x_3} \ge \frac{9}{3 + x_1 + x_2 + x_3}.
\end{aligned}$$

Áp dụng bất đẳng thức Schwarz ta có ngay điều phải chứng minh.

*Nhận xét.* Điểm đặc sắc trong lời giải ở trên đó là chuyển từ việc đánh giá các hệ số về đánh giá BĐT chứa các nghiệm. Trong một số bài toán ta cần thực hiện việc chia cho hệ số chứa số mũ cao nhất của đa thức rồi mới áp dụng định lí Viète.

**Bài toán 6.** *Giả sử đa thức $f(x) = ax^3 - x^2 + bx - 1$ có ba nghiệm thực dương. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{5a^2 - 3ab + 2}{a^2(b - a)}$.*

**Lời giải.** Ta giả sử các nghiệm dương lần lượt là $x_1, x_2, x_3$. Áp dụng định lí Viète ta có:

$$\begin{cases}
x_1 + x_2 + x_3 = \dfrac{1}{a} \\
x_1 x_2 + x_2 x_3 + x_3 x_1 = \dfrac{b}{a} \\
x_1 x_2 x_3 = \dfrac{1}{a}.
\end{cases}$$

Dễ thấy $(x_1 + x_2 + x_3)^2 \ge 3(x_1 x_2 + x_2 x_3 + x_3 x_1) \Leftrightarrow \dfrac{1}{a^2} \ge 3\dfrac{b}{a} \Leftrightarrow 0 < b \le \dfrac{1}{3a}$.

Tiếp tục áp dụng BĐT Cauchy ta được $x_1 + x_2 + x_3 \ge 3\sqrt[3]{x_1 x_2 x_3} \Leftrightarrow \dfrac{1}{a} \ge 3\sqrt[3]{\dfrac{1}{a}} \Leftrightarrow 0 < a \le \dfrac{1}{3\sqrt{3}}$.

Xét hàm số $P = \dfrac{5a^2 - 3ab + 2}{a^2(b - a)} = g(b)$, $b \in \left(0, \dfrac{1}{3a}\right]$. Ta có $g'(b) = \dfrac{-2a^2 - 2}{a^2(b - a)^2} < 0$, suy ra $g(b)$ là hàm số nghịch biến. Do đó $g(b) \ge g\left(\dfrac{1}{3a}\right) = \dfrac{3(5a^2 + 1)}{a(1 - 3a^2)} = h(a)$.

Ta lại có $h'(a) = \dfrac{3(15a^4 + 15a^2 - 1)}{a^2(1 - 3a^2)^2} < 0$ với $0 < a \le \dfrac{1}{3\sqrt{3}}$. Do đó $h(a)$ là hàm số nghịch biến. Nên $h(a) \ge h\left(\dfrac{1}{3\sqrt{3}}\right) = 12\sqrt{3}$, suy ra $P \ge 12\sqrt{3}$. Dấu đẳng thức xảy ra khi $a = \dfrac{1}{3\sqrt{3}}, b = \sqrt{3}$. Vậy giá trị nhỏ nhất của $P$ là $12\sqrt{3}$ khi $a = \dfrac{1}{3\sqrt{3}}, b = \sqrt{3}$.

**Bài toán 7** *(VMO 2002).* *Cho đa thức $P(x) = x^3 + ax^2 + bx + c$ có ba nghiệm thực. Chứng minh rằng ta có $12ab + 27c \le 6a^3 + 10\sqrt{(a^2 - 2b)^3}$ $(1)$.*

**Lời giải.** Giả sử ba nghiệm là $x_1, x_2, x_3$. Theo định lí Viète ta có $x_1 + x_2 + x_3 = -a$, $x_1 x_2 + x_2 x_3 + x_1 x_3 = b$, $x_1 x_2 x_3 = -c$. Từ đó ta thấy $a^2 - 2b = x_1^2 + x_2^2 + x_3^2$.

Ta có $(1) \Leftrightarrow -6a(a^2 - 2b) \le -27c + 10\sqrt{(a^2 - 2b)^3}$. Do đó:

$$6(x_1 + x_2 + x_3)(x_1^2 + x_2^2 + x_3^2) \le 27 x_1 x_2 x_3 + 10\sqrt{(x_1^2 + x_2^2 + x_3^2)^3}. \quad (2)$$

- Nếu $x_1^2 + x_2^2 + x_3^2 = 0$ thì BĐT $(2)$ hiển nhiên đúng.
- Nếu $x_1^2 + x_2^2 + x_3^2 \ne 0$ thì BĐT $(2)$ là thuần nhất nên ta có thể chuẩn hóa $x_1^2 + x_2^2 + x_3^2 = 9$ $(*)$. Khi đó $(2)$ trở thành $2(x_1 + x_2 + x_3) - x_1 x_2 x_3 \le 10$ $(3)$.

Ta cần chứng minh $(3)$ với điều kiện $(*)$. Không mất tính tổng quát ta có thể giả sử $x_1^2 \le x_2^2 \le x_3^2$. Khi đó ta có $x_3^2 \ge 3$ và $2x_1 x_2 \le x_1^2 + x_2^2 = 9 - x_3^2 \le 6$.

Áp dụng BĐT Bunyakovsky ta có:

$$\begin{aligned}
\left[2(x_1 + x_2 + x_3) - x_1 x_2 x_3\right]^2 &= \left[2(x_1 + x_2) + (2 - x_1 x_2)x_3\right]^2 \\
&\le \left(2^2 + (2 - x_1 x_2)^2\right)\left((x_1 + x_2)^2 + x_3^2\right) \\
&= 2(x_1 x_2)^3 + (x_1 x_2)^2 - 20(x_1 x_2) + 72 \\
&= 100 + (x_1 x_2 + 2)^2(2x_1 x_2 - 7) \le 100.
\end{aligned}$$

Đẳng thức xảy ra khi $x_1 = -1, x_2 = x_3 = 2 \Leftrightarrow a = -3, b = 0, c = 4$.

**Bài toán 8** *(HongKong MO 97).* *Cho $f(x) = x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$ là đa thức có bậc $n \ge 2$ với các nghiệm thực là $b_1, b_2, \dots, b_n$. Chứng minh rằng:*

$$f(x + 1)\left[\frac{1}{x - b_1} + \frac{1}{x - b_2} + \dots + \frac{1}{x - b_n}\right] \ge 2n^2,\quad \forall x > b_i,\; i = 1, \dots, n.$$

**Lời giải.** Từ giả thiết ta có $f(x) = (x - b_1)(x - b_2)\dots(x - b_n) \Rightarrow f(x + 1) = (x + 1 - b_1)(x + 1 - b_2)\dots(x + 1 - b_n)$.

Vì $x > b_i$ nên theo BĐT Cauchy ta có:

$$\begin{aligned}
f(x + 1)\left[\frac{1}{x - b_1} + \frac{1}{x - b_2} + \dots + \frac{1}{x - b_n}\right]
&\ge f(x + 1) \cdot n\sqrt[n]{\frac{1}{(x - b_1)(x - b_2)\dots(x - b_n)}} \\
&= n\sqrt[n]{\frac{(x + 1 - b_1)^n}{x - b_1} \cdot \frac{(x + 1 - b_2)^n}{x - b_2} \dots \frac{(x + 1 - b_n)^n}{x - b_n}}.
\end{aligned}$$

Đặt $t = x - b_i$, $i = \overline{1; n}$, ta đánh giá đại diện như sau:

$$(1 + t)^n \ge 1 + nt + \frac{n(n - 1)}{2}t^2 = \frac{1}{2}\left[n(n - 1)t^2 - 2nt + 2\right] + 2nt = \frac{1}{2}\left[\left(\sqrt{n(n - 1)}t - \frac{n}{\sqrt{n(n - 1)}}\right)^2 + \frac{n(n - 2)}{n(n - 1)}\right] + 2nt \ge 2nt.$$

Do đó $\dfrac{(x + 1 - b_i)^n}{x - b_i} \ge 2n$, $\forall i = \overline{1; n}$ $(*)$. Nhân vế theo vế các bất đẳng thức ở trong $(*)$ ta có:

$$f(x + 1)\left[\frac{1}{x - b_1} + \frac{1}{x - b_2} + \dots + \frac{1}{x - b_n}\right] \ge 2n^2.$$

## Hướng thứ ba: Thiết lập đa thức để chứng minh bất đẳng thức

Trong các dạng bài tập này ta thường sử dụng tới hai định lí quan trọng sau:
- **Định lí Lagrange.** Cho hàm số $f$ liên tục trên đoạn $[a; b]$ và có đạo hàm trên khoảng $(a; b)$. Khi đó tồn tại điểm $c \in (a; b)$ sao cho $f'(c) = \dfrac{f(b) - f(a)}{b - a}$.
- **Định lí Rolle** (là hệ quả của định lí Lagrange). Cho hàm số $f$ liên tục trên đoạn $[a; b]$, có đạo hàm trên khoảng $(a; b)$ và có $f(a) = f(b)$. Khi đó tồn tại số $c \in (a; b)$ sao cho $f'(c) = 0$.

*Nhận xét.* Nếu $f(a) = f(b) = 0$ tức $a, b$ là các nghiệm của $f$ thì theo định lí Rolle ta có giữa hai nghiệm của $f$ luôn tồn tại ít nhất một nghiệm của $f'$.

**Bài toán 9.** *Cho các số thực dương $a, b, c, d$. Chứng minh rằng:*

$$9(a + b + c + d)(abc + abd + acd + bcd) \le 4(ab + bc + cd + da + bd + ac)^2.$$

**Lời giải.** Xét đa thức $f(x) = (x - a)(x - b)(x - c)(x - d)$. Vì $f(x)$ có $4$ nghiệm dương là $a, b, c, d$ nên theo định lí Rolle ta có $f'(x)$ có $3$ nghiệm là $m, n, p$. Mà ta có:

$$f'(x) = 4x^3 - 3(a + b + c + d)x^2 + 2(ab + bc + cd + da + ca + bd)x - (abc + abd + acd + bcd)$$

nên theo định lí Viète ta có $m + n + p = \dfrac{3}{4}(a + b + c + d)$, $mn + mp + np = \dfrac{1}{2}(ab + ac + ad + bc + bd + cd)$, $mnp = \dfrac{1}{4}(abc + abd + acd + bcd)$.

Sử dụng BĐT quen thuộc $(x + y + z)^2 \ge 3(xy + yz + zx)$ ta có $(mn + np + mp)^2 \ge 3(mn^2 p + m^2 np + mnp^2) = 3mnp(m + n + p)$. Thay vào hệ thức Viète ta được:

$$\frac{1}{4}(ab + ac + ad + bc + bd + cd)^2 \ge \frac{9}{16}(a + b + c + d)(abc + abd + acd + bcd)$$

$$\Leftrightarrow 9(a + b + c + d)(abc + abd + acd + bcd) \le 4(ab + bc + cd + da + bd + ac)^2.$$

**Bài toán 10.** *Cho các số thực $a, b, c, d > 0$. Chứng minh rằng:*

$$3(a + b + c + d)(ab + ac + ad + bc + bd + cd) \le (a + b + c + d)^3 + 2(abc + abd + acd + bcd). \quad (1)$$

**Lời giải.** Tương tự như bài toán trên ta cũng xét đa thức $P(x) = (x - a)(x - b)(x - c)(x - d)$. Do $P(x)$ có $4$ nghiệm nên theo định lí Rolle ta có đa thức $P'(x)$ có ba nghiệm, kí hiệu là $m, n, p$. Ta tính được $P'(x) = 4x^3 - 3(a + b + c + d)x^2 + 2(ab + ac + ad + bc + bd + cd)x - (abc + abd + acd + bcd)$. Từ đa thức $P'(x)$ ta thấy rằng các nghiệm $m, n, p > 0$, nên áp dụng BĐT Cauchy, ta có:

$$(m + n)(n + p)(m + p) \le \left(\frac{m + n + n + p + m + p}{3}\right)^3 = \frac{8}{27}(m + n + p)^3. \quad (2)$$

Mặt khác ta có $(m + n + p)(mn + mp + np) = (m + n)(n + p)(m + p) + mnp$ $(3)$. Kết hợp $(2), (3)$ ta được:

$$(m + n + p)(mn + mp + np) - mnp \le \frac{8}{27}(m + n + p)^3.$$

Áp dụng định lí Viète ta có:

$$\frac{3(a + b + c + d)}{4} \cdot \frac{ab + ac + ad + bc + bd + cd}{2} - \frac{abc + abd + acd + bcd}{4} \le \frac{8}{27}\left[\frac{3}{4}(a + b + c + d)\right]^3$$

$$\Leftrightarrow 3(a + b + c + d)(ab + ac + ad + bc + bd + cd) \le (a + b + c + d)^3 + 2(abc + abd + acd + bcd).$$

Bất đẳng thức được chứng minh.

## Hướng thứ tư: Nghiệm thỏa mãn điều kiện cho trước

**Bài toán 11.** *Tìm $a, b$ nguyên để phương trình $x^4 + ax^3 + bx^2 + ax + 1 = 0$ có hai trong số các nghiệm của nó có tích bằng $-1$.*

**Lời giải.** Ta để ý rằng nếu phương trình có nghiệm là $x$ thì cũng có nghiệm là $\dfrac{1}{x}$. Gọi $u, v$ là các nghiệm mà có tích $uv \ne 1$ (vì nếu tích hai nghiệm bằng $1$ thì có thể chọn là $u$ và $\dfrac{1}{u}$). Do đó ta gọi các nghiệm là $u, v, \dfrac{1}{u}, \dfrac{1}{v}$. Ta sẽ chứng minh hai nghiệm có tích bằng $-1$ phải là $u, v$. Thật vậy, theo định lí Viète ta có:

$$\begin{cases} u + v + \dfrac{1}{u} + \dfrac{1}{v} = -a \\ uv + \dfrac{u}{v} + \dfrac{v}{u} + \dfrac{1}{uv} + 2 = b \end{cases} \Leftrightarrow \begin{cases} \dfrac{(u + v)(uv + 1)}{uv} = -a & (1) \\ uv + \dfrac{(u + v)^2 + 1}{uv} = b \quad (\text{khi } uv = -1 \text{ hoặc tương đương } \dfrac{(u + v)^2}{uv} + uv + \dfrac{1}{uv} = b). & (2) \end{cases}$$

Vì $a, b$ là số nguyên nên từ $(1)$ suy ra $u + v$ hữu tỉ, từ $(2)$ suy ra $(u + v)^2$ phải là số nguyên. Nên suy ra $u + v$ cũng là số nguyên. Vì $uv + 1$ không chia hết cho $uv$ nên từ $(1)$ ta có $u + v$ chia hết cho $uv$. Cũng từ $(2)$ ta có $(u + v)^2 + 1$ chia hết cho $uv$. Nhưng vì $u + v$ và $(u + v)^2 + 1$ có ước chung là $1$ hoặc $-1$ nên suy ra $uv = 1$ hoặc $uv = -1$. Vì ta giả sử $uv \ne 1$ nên suy ra $uv = -1$.

Từ $(1)$ suy ra $a = 0$. Từ $(2)$ ta có $b = -(u + v)^2 - 2 \le -2$. Thử lại với $a = 0, b \le -2, b \in \mathbb{Z}$, phương trình trở thành $x^4 + bx^2 + 1 = 0$ $(*)$. Phương trình có nghiệm là $u = \sqrt{\dfrac{-b + \sqrt{b^2 - 4}}{2}}$, $v = -\sqrt{\dfrac{-b - \sqrt{b^2 - 4}}{2}}$. Đây là 2 nghiệm thỏa mãn đề bài. Vậy ta được $a = 0, b \le -2, b \in \mathbb{Z}$.

*Nhận xét.* Xét đa thức $P(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) có ba nghiệm $x_1, x_2, x_3$. Ta đặt $S_n = x_1^n + x_2^n + x_3^n$. Bằng cách áp dụng định lí Viète ta có hệ thức truy hồi $aS_{n+3} + bS_{n+2} + cS_{n+1} + dS_n = 0$ $(1), n \ge 1$.

**Bài toán 12** *(VMO 2009).* *Cho 3 số $a, b, c$ thỏa mãn điều kiện: Với mỗi số nguyên dương $n$, $a^n + b^n + c^n$ là một số nguyên. Chứng minh rằng tồn tại các số nguyên $p, q, r$ sao cho $a, b, c$ là ba nghiệm của phương trình $x^3 + px^2 + qx + r = 0$.*

**Lời giải.** Đặt $T_n = a^n + b^n + c^n$ thì $T_n \in \mathbb{Z},\; \forall n \in \mathbb{N}^*$. Ta phải chứng minh các số $p = -(a + b + c)$, $q = ab + bc + ca$, $r = -abc$ cùng thỏa mãn điều kiện bài toán (đều là số nguyên). Thật vậy, theo định lí Viète đảo thì $a, b, c$ là ba nghiệm của phương trình $x^3 + px^2 + qx + r = 0$. Ta có $p = -T_1 \in \mathbb{Z}$. Ta sẽ chứng minh $q, r \in \mathbb{Z}$.

Ta có các biểu diễn $T_1 = -p$ $(1)$, $T_2 = p^2 - 2q$ $(2)$, $T_3 = -p^3 + 3pq - 3r$ $(3)$. Hơn nữa theo định lí Viète ta có hệ thức truy hồi $T_{n+3} + pT_{n+2} + qT_{n+1} + rT_n = 0$ hay $T_{n+3} = -pT_{n+2} - qT_{n+1} - rT_n$ $(4)$.

Vì $T_1, T_2 \in \mathbb{Z}$ nên từ $(2)$ ta suy ra $2q \in \mathbb{Z}$. Từ $(3)$ suy ra $2pT_3 = -2p^4 + 6p^2 q - 6pr$, kết hợp với $2q \in \mathbb{Z}$ ta suy ra $6pr \in \mathbb{Z}$ $(5)$. Trong $(4)$ cho $n = 1$ ta được $T_4 = -pT_3 - qT_2 - rT_1 = p^4 - 4p^2 q + 4pr + 2q^2$. Suy ra $3T_4 = 3p^4 - 12p^2 q + 12pr + 6q^2$. Kết hợp với $2q \in \mathbb{Z}$ và $(5)$ ta được $6q^2 \in \mathbb{Z} \Rightarrow q \in \mathbb{Z}$.

Từ $(3)$ suy ra $3r \in \mathbb{Z}$ nên $r = \dfrac{m}{3},\; m \in \mathbb{Z}$ $(6)$. Lại từ $(4)$ ta có $rT_n \in \mathbb{Z}$, suy ra $mT_n \equiv 0 \pmod 3$, $n \ge 1$. Đến đây ta xét hai trường hợp:
- *Trường hợp 1:* Nếu tồn tại số $n$ mà $(T_n, 3) = 1$ thì ta suy ra $m \equiv 0 \pmod 3$ nên $r \in \mathbb{Z}$.
- *Trường hợp 2:* Nếu $T_n \equiv 0 \pmod 3$, $n \ge 1$. Khi đó từ $(3)$ suy ra ngay $r \in \mathbb{Z}$. Bài toán chứng minh xong.

**Bài toán 13** *(VMS 2009).* *Cho các số thực $x, y, z$ thỏa mãn $\begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 2 \\ x^3 + y^3 + z^3 = 0. \end{cases}$ Chứng minh rằng với mọi số tự nhiên $n$ ta luôn có $x^{2n+1} + y^{2n+1} + z^{2n+1} = 0$ ($n \in \mathbb{N}$).*

**Lời giải.** Ta đặt $p = x + y + z, q = xy + yz + zx, r = xyz$. Từ giả thiết ta có:

$$\begin{cases} p = 0 \\ p^2 - 2q = 2 \\ p^3 - 3pq + 3r = 0 \end{cases} \Leftrightarrow \begin{cases} p = 0 \\ q = -1 \\ r = 0. \end{cases}$$

Theo định lí Viète đảo ta có $x, y, z$ là các nghiệm của phương trình $t^3 - t = 0 \Leftrightarrow \left[\begin{aligned} t &= 0 \\ t &= \pm 1. \end{aligned}\right.$ Do đó mỗi bộ $(x, y, z)$ là một hoán vị của bộ số $(0, -1, 1)$. Vậy nên $x^{2n+1} + y^{2n+1} + z^{2n+1} = 0$ ($n \in \mathbb{N}$).

*Nhận xét.* Một bài toán tương tự chính là bài toán VMS 2010: a) Chứng minh rằng với mỗi số nguyên dương $n$ thì biểu thức $S_n = x^n + y^n + z^n$ có thể biểu diễn dưới dạng đa thức $P_n(s, p, q)$ bậc không quá $n$ với $s = x + y + z, p = xy + yz + zx, q = xyz$. b) Hãy tìm tổng các hệ số của đa thức $P_{2010}(s, q, r)$.

**Bài toán 14** *(Canada 1982).* *Cho đa thức $P(x) = x^3 + ax^2 + bx + c$ có các hệ số nguyên. Chứng minh rằng nếu đa thức có một nghiệm bằng tích của hai nghiệm kia thì $2P(-1) \;\vdots\; \big[P(1) + P(-1) - 2(1 + P(0))\big]$.*

**Lời giải.** Giả sử đa thức có 3 nghiệm thỏa mãn như đề bài nêu. Ta gọi các nghiệm là $u, v, uv$. Áp dụng định lí Viète ta có:

$$\begin{cases} u + v + uv = -a & (1) \\ uv(1 + u + v) = b & (2) \\ u^2 v^2 = -c. & (3) \end{cases}$$

- Nếu $a = 1$ thì từ $(1)$ ta có $u + v + uv + 1 = 0 \Leftrightarrow (u + 1)(v + 1) = 0 \Leftrightarrow \left[\begin{aligned} u &= -1 \\ v &= -1. \end{aligned}\right.$ Phương trình có nghiệm là $-1$ nên hiển nhiên $2P(-1) = 0$, chia hết cho mọi số.
- Nếu $a \ne 1$, cộng vế theo vế $(2)$ và $(3)$ ta được $uv(1 + u + v + uv) = b - c = uv(1 - a)$ (do $(1)$). Suy ra $uv = \dfrac{b - c}{1 - a}$ là số hữu tỉ vì $a, b, c$ là các số nguyên. Lại do $(3)$ nên $u^2 v^2$ nguyên và $uv$ hữu tỉ nên $uv$ nguyên. Ta có $P(1) + P(-1) - 2(1 + P(0)) = 2(a - 1) = -2(u + v + uv + 1) = -2(u + 1)(v + 1) \ne 0$. Mặt khác vì $P(x) = (x - u)(x - v)(x - uv)$ nên $2P(-1) = 2(-1 - u)(-1 - v)(-1 - uv) = -2(1 + u)(1 + v)(1 + uv)$. Từ đó ta có điều phải chứng minh.

Trên đây là một số hướng khai thác định lí Viète trong bài toán đa thức. Dĩ nhiên sẽ còn những hướng khai thác khác mà bài viết chưa đề cập đến. Sau đây là một số bài tập đề nghị.

## Bài tập

1. *(Bungari 1984)* Cho đa thức $P(x) = ax^n - ax^{n-1} + c_2 x^{n-2} + \dots + c_{n-2} x^2 - n^2 bx + b$ ($a \ne 0$) có đúng $n$ nghiệm thực dương. Chứng minh rằng tất cả các nghiệm này đều bằng nhau.
2. *(Mỹ 1977)* Giả sử $a, b$ là hai trong 4 nghiệm của đa thức $P(x) = x^4 + x^3 - 1$. Chứng minh rằng khi đó tích $ab$ là nghiệm của đa thức $Q(x) = x^6 + x^4 + x^3 - x^2 - 1$.
3. *(TH&amp;TT tháng 12 năm 2007)* Chứng minh rằng nếu phương trình $x^3 + ax^2 + bx + c = 0$ có 3 nghiệm thực phân biệt thì phương trình $x^3 + ax^2 + (-a^2 + 4b)x - a^3 + 4ab - 8c = 0$ cũng có 3 nghiệm phân biệt.
4. Cho đa thức $P(x) = \displaystyle\sum_{i=0}^n a_i x^i$ ($n \ge 2, a_0 a_n \ne 0$) có $n$ nghiệm dương phân biệt. Chứng minh rằng $\left|\dfrac{a_{n-1} a_1}{a_n a_0}\right| \ge n^2$.
5. Cho đa thức $P(x) = x^n + a_1 x^{n-1} + \dots + a_{n-1} x + 1$ ($a_i \ge 0, i = \overline{1; n - 1}$) có $n$ nghiệm thực $x_k$ ($k = \overline{1, n}$). Chứng minh rằng $P(x) \ge (x + 1)^n,\; \forall x \ge 0$.
6. Cho đa thức $P(x) = x^3 + ax^2 + bx + c = 0$ có ba nghiệm phân biệt. Chứng minh rằng khi đó đa thức $Q(x) = x^3 + ax^2 + \dfrac{1}{4}(a^2 + b)x + \dfrac{ab - c}{8}$ cũng có ba nghiệm phân biệt.
7. *(Hungari 1983)* Cho đa thức $P(x) = x^n + a_1 x^{n-1} + \dots + a_{n-1} x + 1$ có các hệ số không âm và có $n$ nghiệm thực. Chứng minh rằng ta có $P(2) \ge 3^n$.
8. *(Đề thi đề nghị Olympic 30-4)* Cho đa thức $P(x) = ax^3 + bx^2 + cx + d$ có ba nghiệm thực là $x_1, x_2, x_3$. Chứng minh rằng $x_1^7 + x_2^7 + x_3^7 \ge -\dfrac{b^3 c^2}{81 a^5}$.
9. Cho đa thức $P(x) = x^3 - (a + b)x^2 + \dfrac{(a + b)^2 - 1}{2}x + 1$ với $a, b$ là các số thực có 3 nghiệm thực. Chứng minh rằng $-\dfrac{1}{2} \le \dfrac{a^2 + b^2 - 1}{2} + ab \le 1$.
10. *(Thổ Nhĩ Kỳ TST 2009)* Cho đa thức $P(x) = x^3 - ax^2 + bx - c$ với hệ số thực có ba nghiệm dương phân biệt. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1 + a + b + c}{3 + 2a + b} - \dfrac{c}{b}$.
