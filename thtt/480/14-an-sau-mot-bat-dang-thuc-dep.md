---
layout: thtt_article
title: "Ẩn sau một bất đẳng thức đẹp"
slug: 14-an-sau-mot-bat-dang-thuc-dep
section: "Phương pháp giải toán"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 480
month: "06"
year: 2017
magazine_pages: "34–37"
pages: [36, 37, 38, 39]
lang: vi
permalink: /thtt/480/14-an-sau-mot-bat-dang-thuc-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Bất đẳng thức (BĐT) với ba biến số dương là một đối tượng thường hay gặp các kì thi học sinh giỏi. Trong bài viết này, chúng tôi xin nhấn mạnh một kết quả đẹp có nhiều ứng dụng trong lớp các bài toán BĐT với ba biến dương và có tích bằng $1$.

## 1. Một kết quả đẹp

Cho $a, b, c$ là các số thực dương. Khi đó ta có các BĐT sau:

a) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a + b + c}{\sqrt[3]{abc}}$ (0.1)

b) $\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a} \ge \dfrac{a + b + c}{\sqrt[3]{abc}}$ (0.2)

**Chứng minh.** Áp dụng BĐT Cauchy, ta có

$$\frac{a}{b} + \frac{a}{b} + \frac{b}{c} \ge 3\sqrt[3]{\frac{a^2}{bc}} = \frac{3a}{\sqrt[3]{abc}}.$$

Tương tự ta cũng chứng minh được

$$\frac{b}{c} + \frac{b}{c} + \frac{c}{a} \ge \frac{3b}{\sqrt[3]{abc}} \quad \text{và} \quad \frac{c}{a} + \frac{c}{a} + \frac{a}{b} \ge \frac{3c}{\sqrt[3]{abc}}.$$

Cộng các BĐT trên, ta thu được BĐT

$$3\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge 3 \cdot \frac{a + b + c}{\sqrt[3]{abc}} \quad \text{hay} \quad \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge \frac{a + b + c}{\sqrt[3]{abc}}.$$

Sử dụng ý tưởng trên để chứng minh kết quả (0.2) xin dành cho bạn đọc như bài tập tự luyện.

Trong trường hợp đặc biệt, $a, b, c$ là các số thực dương thoả mãn điều kiện $abc = 1$. Khi đó ta có các BĐT sau:

a) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge a + b + c$ (1)

b) $\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a} \ge a + b + c$ (2)

Ngoài ra khi $a, b, c$ là các số thực dương thoả mãn điều kiện $abc = 1$, ta còn các kết quả sau:

a) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge ab + bc + ca$ (3)

b) $\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a} \ge ab + bc + ca$ (4)

**Chứng minh.** Áp dụng BĐT Cauchy, ta có

$$\frac{a}{b} + \frac{b}{c} + \frac{b}{c} \ge 3\sqrt[3]{\frac{ab}{c^2}} = 3\sqrt[3]{a^3b^3} = 3ab.$$

Tương tự ta cũng chứng minh được $\dfrac{b}{c} + \dfrac{c}{a} + \dfrac{c}{a} \ge 3bc$ và $\dfrac{c}{a} + \dfrac{a}{b} + \dfrac{a}{b} \ge 3ca$.

Cộng các BĐT trên, ta thu được BĐT

$$3\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge 3(ab + bc + ca) \quad \text{hay} \quad \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge ab + bc + ca.$$

Kết quả (4) được chứng minh tương tự.

Trong tất cả các BĐT (1), (2), (3), (4), đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Bây giờ ta sẽ tìm hiểu những thú vị ẩn sau các kết quả đẹp như trên.

## 2. Ứng dụng

**Bài toán 1. [APMO, 1998]** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right) \ge 2\left(1 + \frac{a + b + c}{\sqrt[3]{abc}}\right).$$

**Lời giải.** BĐT cần chứng minh tương đương BĐT:

$$\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) + \left(\frac{a}{c} + \frac{b}{a} + \frac{c}{b}\right) \ge 2\frac{a + b + c}{\sqrt[3]{abc}}.$$

Sử dụng kết quả (0.1) và (0.2) ta suy ra BĐT cần chứng minh.

**Bài toán 2.** *Cho tam giác $ABC$ có độ dài các cạnh là $a, b, c$; $R, r, p$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp và nửa chu vi của tam giác. Chứng minh các BĐT sau*

a) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{2p}{\sqrt[3]{4prR}}$.

b) $\dfrac{b + c - a}{c + a - b} + \dfrac{c + a - b}{a + b - c} + \dfrac{a + b - c}{b + c - a} \ge \dfrac{p}{\sqrt[3]{pr^2}}$.

c) $\dfrac{\tan\frac{A}{2}}{\tan\frac{B}{2}} + \dfrac{\tan\frac{B}{2}}{\tan\frac{C}{2}} + \dfrac{\tan\frac{C}{2}}{\tan\frac{A}{2}} \ge \dfrac{4R + r}{\sqrt[3]{p^2 r}}$.

**Lời giải.** Sử dụng kết quả (0.1) kết hợp với các kết quả dưới đây ta sẽ được các BĐT cần chứng minh.

a) $a + b + c = 2p$, $abc = 4SR = 4prR$.

b) $(b + c - a) + (c + a - b) + (a + b - c) = 2p$ và

$$(a + b - c)(b + c - a)(c + a - b) = \frac{16S^2}{a + b + c} = \frac{16p^2 r^2}{2p} = 8pr^2.$$

c) $\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} = \dfrac{4R + r}{p}$ và $\tan\dfrac{A}{2}\tan\dfrac{B}{2}\tan\dfrac{C}{2} = \dfrac{r}{p}$.

Suy ra

$$\frac{\tan\frac{A}{2}}{\tan\frac{B}{2}} + \frac{\tan\frac{B}{2}}{\tan\frac{C}{2}} + \frac{\tan\frac{C}{2}}{\tan\frac{A}{2}} \ge \frac{\dfrac{4R + r}{p}}{\sqrt[3]{\dfrac{r}{p}}} = \frac{4R + r}{\sqrt[3]{p^2 r}}.$$

**Bài toán 3.** *Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{3}{a + b + c} \ge 4.$$

**Lời giải.** Sử dụng BĐT Cauchy, ta có $a + b + c \ge 3\sqrt[3]{abc} = 3$.

Sử dụng kết quả (1), tiếp tục kết hợp BĐT Cauchy, ta có

$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{3}{a + b + c} \ge a + b + c + \frac{3}{a + b + c} = \frac{a + b + c}{3} + \frac{a + b + c}{3} + \frac{a + b + c}{3} + \frac{3}{a + b + c}$$

$$\ge 4\sqrt[4]{\frac{(a + b + c)^3}{3^3} \cdot \frac{3}{a + b + c}} = 4\sqrt[4]{\frac{(a + b + c)^2}{3^2}} \ge 4\sqrt[4]{\frac{3^2}{3^2}} = 4.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

**Bài toán 4.** *Cho $x, y, z$ là các số thực dương. Chứng minh rằng $\dfrac{x}{y + z} + \dfrac{y}{z + x} + \dfrac{z}{x + y} \ge \dfrac{3}{2}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$.*

BĐT này được A.M. Nesbitt phát biểu lần đầu tiên vào năm 1903 trên tạp chí *"Educational Times"* và người ta thường gọi là BĐT Nesbitt. Đây là một kết quả rất đẹp, và là một ví dụ kinh điển cho việc thể hiện ứng dụng của các phương pháp chứng minh BĐT. BĐT Nesbitt đã được rất nhiều người quan tâm và tìm các cách giải; hiện đã có trên 50 cách chứng minh khác nhau cho bài toán này. Trên Tạp chí Toán Học Tuổi Trẻ số 358 (tháng 4 – 2007), tác giả Vũ Đình Hòa cũng đã giới thiệu cho bạn đọc một tổng quát của BĐT Nesbitt, đó chính là BĐT Shapiro được phát biểu dưới dạng sau:

*Với mọi $x_i \ge 0, x_i + x_{i+1} > 0$ ($i = 1, 2, \ldots, n$), $x_{n+i} = x_i$ thì ta có $\displaystyle\sum_{i=1}^{n} \dfrac{x_i}{x_{i+1} + x_{i+2}} \ge \dfrac{n}{2}$. Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \ldots = x_n$.*

Sau đây ta sẽ cùng tìm hiểu một cách chứng minh rất đẹp cho BĐT Nesbitt.

**Lời giải.** Đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x}$ thì $a, b, c > 0, abc = 1$. BĐT Nesbitt được viết lại là

$$\frac{a}{ac + 1} + \frac{b}{ba + 1} + \frac{c}{cb + 1} \ge \frac{3}{2}$$

$$\Leftrightarrow 2(a^2b + b^2c + c^2a) \ge (a + b + c) + (ab + bc + ca)$$

$$\Leftrightarrow 2\left(\frac{a}{c} + \frac{b}{a} + \frac{c}{b}\right) \ge (a + b + c) + (ab + bc + ca).$$

BĐT này luôn đúng theo các BĐT (2) và (4).

**Bài toán 5.** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng*

$$a^3 + b^3 + c^3 + 3 \ge 2(ab + bc + ca).$$

**Lời giải.** Trước hết, áp dụng BĐT Schur, ta có

$$a^3 + b^3 + c^3 + 3abc \ge (a^2b + b^2c + c^2a) + (a^2c + c^2b + b^2a).$$

Với $abc = 1$, ta thu được

$$a^3 + b^3 + c^3 + 3 \ge \left(\frac{a}{c} + \frac{b}{a} + \frac{c}{b}\right) + \left(\frac{a}{b} + \frac{c}{a} + \frac{b}{c}\right).$$

Nhưng theo các BĐT (2) và (4) ta có:

$$\left(\frac{a}{c} + \frac{b}{a} + \frac{c}{b}\right) + \left(\frac{a}{b} + \frac{c}{a} + \frac{b}{c}\right) \ge 2(ab + bc + ca).$$

**Bài toán 6.** *Cho $x, y, z$ là các số thực dương. Chứng minh rằng $(x^2 + 2yz)(y^2 + 2zx)(z^2 + 2xy) \ge xyz(x + 2z)(y + 2x)(z + 2y)$.*

**Lời giải.** Chia hai vế của BĐT trên cho $x^2y^2z^2$, ta được

$$\left(1 + 2\frac{yz}{x^2}\right)\left(1 + 2\frac{zx}{y^2}\right)\left(1 + 2\frac{xy}{z^2}\right) \ge \left(1 + 2\frac{z}{x}\right)\left(1 + 2\frac{y}{z}\right)\left(1 + 2\frac{x}{y}\right).$$

Đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x}$ thì $a, b, c > 0$ và $abc = 1$. BĐT trên trở thành

$$\left(1 + 2\frac{c}{a}\right)\left(1 + 2\frac{a}{b}\right)\left(1 + 2\frac{b}{c}\right) \ge (1 + 2a)(1 + 2b)(1 + 2c)$$

$$\Leftrightarrow \left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) + 2\left(\frac{a}{c} + \frac{c}{b} + \frac{b}{a}\right) \ge (a + b + c) + 2(ab + bc + ca).$$

Theo các BĐT (1) và (4), suy ra BĐT cuối đúng.

**Bài toán 7.** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 3$. Chứng minh rằng*

$$\frac{a}{b^2 + b} + \frac{b}{c^2 + c} + \frac{c}{a^2 + a} \ge \frac{3}{2}.$$

**Lời giải.** Áp dụng BĐT Cauchy, ta có $3 = a + b + c \ge 3\sqrt[3]{abc} \Rightarrow abc \le 1$.

Kết hợp BĐT Schwarz và các BĐT (1), (2) ta có

$$\frac{a}{b^2 + b} + \frac{b}{c^2 + c} + \frac{c}{a^2 + a} = \frac{\left(\dfrac{a}{b}\right)^2}{a + \dfrac{a}{b}} + \frac{\left(\dfrac{b}{c}\right)^2}{b + \dfrac{b}{c}} + \frac{\left(\dfrac{c}{a}\right)^2}{c + \dfrac{c}{a}} \ge \frac{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)^2}{(a + b + c) + \left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)}$$

$$\ge \frac{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)^2}{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) + \left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)} = \frac{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}}{2} \ge \frac{3\sqrt[3]{\dfrac{a}{b} \cdot \dfrac{b}{c} \cdot \dfrac{c}{a}}}{2} = \frac{3}{2}.$$

**Bài toán 8.** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng*

$$\frac{a}{b^2(c + 1)} + \frac{b}{c^2(a + 1)} + \frac{c}{a^2(b + 1)} \ge \frac{3}{2}.$$

**Lời giải.** Kết hợp BĐT Schwarz và các BĐT (1), (2), ta nhận được

$$\frac{a}{b^2(c + 1)} + \frac{b}{c^2(a + 1)} + \frac{c}{a^2(b + 1)} \ge \frac{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)^2}{a(c + 1) + b(a + 1) + c(b + 1)}$$

$$= \frac{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)^2}{(a + b + c) + (ab + bc + ca)} \ge \frac{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)^2}{\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) + \left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right)} = \frac{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}}{2} \ge \frac{3\sqrt[3]{\dfrac{a}{b} \cdot \dfrac{b}{c} \cdot \dfrac{c}{a}}}{2} = \frac{3}{2}.$$

**Bài toán 9.** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng $a^{\frac{a}{b}} b^{\frac{b}{c}} c^{\frac{c}{a}} \ge 1$.*

**Lời giải.** BĐT cần chứng minh tương đương với

$$\frac{1}{b} \cdot a\ln a + \frac{1}{c} \cdot b\ln b + \frac{1}{a} \cdot c\ln c \ge 0.$$

Xét hàm số $f(x) = x\ln x, x \in (0, +\infty)$. Khi đó $f'(x) = \ln x + 1$, $f''(x) = \dfrac{1}{x}$.

Suy ra $f$ là hàm lồi trên $(0, +\infty)$. Áp dụng BĐT Jensen tổng quát, ta có

$$\frac{\dfrac{1}{b} \cdot a\ln a + \dfrac{1}{c} \cdot b\ln b + \dfrac{1}{a} \cdot c\ln c}{\dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{a}} \ge \frac{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}}{\dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{a}}\ln\left(\frac{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}}{\dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{a}}\right)$$

hay

$$\frac{1}{b} \cdot a\ln a + \frac{1}{c} \cdot b\ln b + \frac{1}{a} \cdot c\ln c \ge \left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)\ln\left(\frac{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}}{ca + ab + bc}\right) \ge \left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)\ln 1 = 0.$$

**Bài toán 10.** *Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $xyz = 8$. Chứng minh rằng*

$$\frac{x + y + z}{2} \ge \frac{x + 2}{y + 2} + \frac{y + 2}{z + 2} + \frac{z + 2}{x + 2}.$$

**Lời giải.** Bằng cách đặt $a = \dfrac{x}{2}, b = \dfrac{y}{2}, c = \dfrac{z}{2}$ thì $a, b, c > 0, abc = 1$ và BĐT trở thành

$$a + b + c \ge \frac{a + 1}{b + 1} + \frac{b + 1}{c + 1} + \frac{c + 1}{a + 1}$$

hay $(a + b + c)(a + 1)(b + 1)(c + 1) \ge (a + 1)^2(c + 1) + (b + 1)^2(a + 1) + (c + 1)^2(b + 1)$.

Sử dụng phép biến đổi đại số, ta đưa về dạng tương đương là

$$abc(a + b + c) + (a^2b + b^2c + c^2a) - 2(a + b + c) + 3abc - 3 \ge 0.$$

Vì $abc = 1$ nên BĐT trên có thể đưa về dạng

$$\frac{a}{c} + \frac{b}{a} + \frac{c}{b} \ge a + b + c.$$

BĐT cuối cùng chính là BĐT (2). Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$ hay $x = y = z = 2$.

**Bài toán 11.** *Tìm giá trị lớn nhất của số thực dương $T$ sao cho với mọi $a, b, c$ dương và thỏa mãn điều kiện $abc = 1$ thì BĐT sau luôn đúng*

$$\frac{a + b}{b(2 + a)} + \frac{b + c}{c(2 + b)} + \frac{c + a}{a(2 + c)} \ge T.$$

**Lời giải.** Cho $a = b = c = 1$, ta có $T \le 2$. Ta sẽ chứng minh $2$ là giá trị lớn nhất có thể có của số thực dương $T$, hay ta phải chứng minh với $a, b, c > 0$ và $abc = 1$ thì bất đẳng thức sau đúng

$$\frac{a + b}{b(2 + a)} + \frac{b + c}{c(2 + b)} + \frac{c + a}{a(2 + c)} \ge 2.$$

Sử dụng BĐT Cauchy, ta có

$$\frac{a + b}{b(2 + a)} + \frac{b + c}{c(2 + b)} + \frac{c + a}{a(2 + c)} \ge 3\sqrt[3]{\frac{a + b}{b(2 + a)} \cdot \frac{b + c}{c(2 + b)} \cdot \frac{c + a}{a(2 + c)}} = 3\sqrt[3]{\frac{(a + b)(b + c)(c + a)}{(a + 2)(b + 2)(c + 2)}}.$$

Để kết thúc bài toán, ta chỉ cần phải chứng minh

$$3\sqrt[3]{\frac{(a + b)(b + c)(c + a)}{(a + 2)(b + 2)(c + 2)}} \ge 2 \quad \text{hay} \quad 27(a + b)(b + c)(c + a) \ge 8(a + 2)(b + 2)(c + 2).$$

$$\Leftrightarrow 46abc + 27(a^2b + b^2c + c^2a) + 27(ab^2 + bc^2 + ca^2) - 16(ab + bc + ca) - 32(a + b + c) - 64 \ge 0$$

$$\Leftrightarrow 27(a^2b + b^2c + c^2a) + 27(ab^2 + bc^2 + ca^2) - 16(ab + bc + ca) - 32(a + b + c) - 18 \ge 0$$

$$\Leftrightarrow 27\left(\frac{a}{c} + \frac{c}{b} + \frac{b}{a}\right) + 27\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) - 16(ab + bc + ca) - 32(a + b + c) - 18 \ge 0.$$

Sử dụng các kết quả (1), (2), (4) và BĐT Cauchy, ta có:

- $27\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) \ge 27(a + b + c)$
- $5\left(\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a}\right) \ge 5(a + b + c)$
- $16\left(\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a}\right) \ge 16(ab + bc + ca)$
- $6\left(\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a}\right) \ge 18$.

Cộng các BĐT trên ta thu được điều phải chứng minh.

## Bài tập

1. Cho tam giác $ABC$ có độ dài các cạnh là $a, b, c$; $R, r, p$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp và nửa chu vi của tam giác. Chứng minh các BĐT sau:
   a) $\dfrac{\cot\frac{A}{2}}{\cot\frac{B}{2}} + \dfrac{\cot\frac{B}{2}}{\cot\frac{C}{2}} + \dfrac{\cot\frac{C}{2}}{\cot\frac{A}{2}} \ge \sqrt[3]{\dfrac{p^2}{r^2}}$.
   b) $\dfrac{\sin^2\frac{A}{2}}{\sin^2\frac{B}{2}} + \dfrac{\sin^2\frac{B}{2}}{\sin^2\frac{C}{2}} + \dfrac{\sin^2\frac{C}{2}}{\sin^2\frac{A}{2}} \ge (2R - r)\sqrt[3]{\dfrac{2}{Rr^2}}$.
2. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$ và số thực $n \le 3$. Chứng minh rằng $\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a} + \dfrac{3n}{a + b + c} \ge 3 + n$.
3. Cho $a, b, c$ là các số thực dương thỏa điều kiện $abc = 1$. Chứng minh rằng $\dfrac{a}{b^3 + b} + \dfrac{b}{c^3 + c} + \dfrac{c}{a^3 + a} \ge \dfrac{3}{2}$.
4. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$ và $n$ là một số nguyên dương. Chứng minh rằng $a^{n+1}b + b^{n+1}c + c^{n+1}a \ge a^n b + b^n c + c^n a$.
5. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng $5 + \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge (1 + a)(1 + b)(1 + c)$.
6. **[Moldova, 1999]** Cho $a, b, c$ là các số thực dương. Chứng minh rằng $\dfrac{ab}{c(c + a)} + \dfrac{bc}{a(a + b)} + \dfrac{ca}{b(b + c)} \ge \dfrac{a}{c + a} + \dfrac{b}{b + a} + \dfrac{c}{c + b}$.
7. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng $\sqrt{\dfrac{a + b}{b + 1}} + \sqrt{\dfrac{b + c}{c + 1}} + \sqrt{\dfrac{c + a}{a + 1}} \ge 3$.
8. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng $\sqrt{\dfrac{a}{b + 3}} + \sqrt{\dfrac{b}{c + 3}} + \sqrt{\dfrac{c}{a + 3}} \ge \dfrac{3}{2}$.
9. **[T7/375, THTT]** Cho $k$ là số nguyên dương và $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc \le 1$. Chứng minh rằng $\dfrac{a}{b^k} + \dfrac{b}{c^k} + \dfrac{c}{a^k} \ge a + b + c$.
10. **[T4/376, TH&amp;TT]** Cho $a, b, c$ là các số thực dương thoả mãn điều kiện $abc = 1$. Chứng minh rằng $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{3}{2}(a + b + c - 1)$.
