---
layout: thtt_article
title: "Ứng dụng từ một đẳng thức quen thuộc trong các đề thi vào lớp 10, THPT chuyên"
slug: "01-ung-dung-tu-mot-dang-thuc-quen-thuoc-de-thi-lop-10-chuyen"
section: "Dành cho Trung học Cơ sở"
author: "Vương Đức Thuận (GV THCS Bình Minh, TP. Hải Dương)"
issue: 550
month: 4
year: 2023
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/550/01-ung-dung-tu-mot-dang-thuc-quen-thuoc-de-thi-lop-10-chuyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong kì thi vào các trường THPT chuyên vừa qua chúng tôi nhận thấy có một đẳng thức quen thuộc đã được sử dụng rất nhiều để giải những bài toán trong các đề thi. Bài viết này xin giới thiệu một vài ứng dụng của đẳng thức đó thông qua một số thí dụ.

### 1. Đẳng thức cơ bản và các hệ quả

$$a(a + b + c) + bc = a^2 + ab + ac + bc = (a + b)(a + c).$$

- **Hệ quả 1:** Nếu $a + b + c = 1$ thì $a + bc = (a + b)(a + c)$.
- **Hệ quả 2:** Nếu $a + b + c = k$ thì $ka + bc = (a + b)(a + c)$.
- **Hệ quả 3:** Nếu $ab + bc + ca = 1$ thì $a^2 + 1 = (a + b)(a + c)$.
- **Hệ quả 4:** Nếu $ab + bc + ca = k$ thì $a^2 + k = (a + b)(a + c)$.

Và các hệ quả khác tương tự như các hệ quả trên.

### 2. Ứng dụng

#### 2.1. Chứng minh đẳng thức

**Bài 1 (Đề thi vào THPT chuyên tỉnh Lào Cai năm học 2022–2023).** *Cho $x$, $y$, $z$ là các số thực dương thoả mãn $xy + yz + zx = 12$. Chứng minh:*
$$x\sqrt{\frac{(12 + y^2)(12 + z^2)}{12 + x^2} } + y\sqrt{\frac{(12 + x^2)(12 + z^2)}{12 + y^2} } + z\sqrt{\frac{(12 + x^2)(12 + y^2)}{12 + z^2} } = 24.$$

**Lời giải.** Theo hệ quả 4 ta có:
$$12 + x^2 = (x + y)(z + x);\qquad 12 + y^2 = (x + y)(y + z);\qquad 12 + z^2 = (z + x)(y + z).$$
Khi đó:
$$\begin{aligned}
\text{VT} &= x\sqrt{\frac{(x + y)(y + z)^2(z + x)}{(x + y)(z + x)} } + y\sqrt{\frac{(x + y)(z + x)^2(y + z)}{(x + y)(y + z)} } + z\sqrt{\frac{(x + y)^2(y + z)(z + x)}{(z + x)(y + z)} } \\
&= x(y + z) + y(z + x) + z(x + y) = 2(xy + yz + zx) = 2 \cdot 12 = 24.
\end{aligned}$$

**Bài 2.** *Cho $x$, $y$, $z$ là các số thực dương thoả mãn điều kiện $x + y + z = xyz$. Chứng minh:*
$$\frac{x}{1 + x^2} + \frac{2y}{1 + y^2} + \frac{3z}{1 + z^2} = \frac{xyz(5x + 4y + 3z)}{(x + y)(y + z)(z + x)}.$$

**Lời giải.** Ta có:
$$\frac{x}{1 + x^2} = \frac{xyz}{yz + x \cdot xyz} = \frac{xyz}{yz + x(x + y + z)} = \frac{xyz}{(x + y)(z + x)}.$$
Tương tự: $\dfrac{2y}{1 + y^2} = \dfrac{2xyz}{(x + y)(y + z)}$; $\dfrac{3z}{1 + z^2} = \dfrac{3xyz}{(y + z)(z + x)}$. Suy ra:
$$\begin{aligned}
\frac{x}{1 + x^2} + \frac{2y}{1 + y^2} + \frac{3z}{1 + z^2} &= \frac{xyz}{(x + y)(z + x)} + \frac{2xyz}{(x + y)(y + z)} + \frac{3xyz}{(z + x)(y + z)} \\
&= \frac{xyz(y + z + 2z + 2x + 3x + 3y)}{(x + y)(y + z)(z + x)} = \frac{xyz(5x + 4y + 3z)}{(x + y)(y + z)(z + x)}.
\end{aligned}$$

#### 2.2. Tính giá trị biểu thức

**Bài 3 (Đề thi vào THPT chuyên Hà Nội năm học 2022–2023).** *Cho các số thực $a$, $b$, $c$ thoả mãn $ab + bc + ca = 1$. Tính giá trị biểu thức:*
$$P = \frac{a}{1 + a^2} + \frac{b}{1 + b^2} + \frac{c}{1 + c^2} - \frac{2}{a + b + c - abc}.$$

**Lời giải.** Ta có $1 + a^2 = (a + b)(c + a)$; $1 + b^2 = (a + b)(b + c)$; $1 + c^2 = (c + a)(b + c)$. Suy ra:
$$\begin{aligned}
P &= \frac{a}{(a + b)(a + c)} + \frac{b}{(b + c)(b + a)} + \frac{c}{(c + a)(c + b)} - \frac{2}{a + b + c - abc} \\
&= \frac{a(b + c) + b(c + a) + c(a + b)}{(a + b)(b + c)(a + c)} - \frac{2}{a + b + c - abc} = 2\left[\frac{1}{(a + b)(b + c)(a + c)} - \frac{1}{a + b + c - abc}\right].
\end{aligned}$$
Xét:
$$\begin{aligned}
(a + b)(b + c)(c + a) - a - b - c + abc &= (a^2b + a^2c + abc) + (ab^2 + abc + b^2c) + (ac^2 + bc^2 + abc) - a - b - c \\
&= (a + b + c)(ab + bc + ca) - a - b - c = 0.
\end{aligned}$$
Vậy $P = 0$.

**Bài 4 (Đề thi vào THPT chuyên Hà Nội năm học 2022–2023).** *Cho 3 số thực $a$, $b$, $c$ dương thoả mãn $abc = 3$. Tính giá trị biểu thức:*
$$P = \frac{1}{a^2(b + c) + 3} + \frac{1}{b^2(c + a) + 3} + \frac{1}{c^2(a + b) + 3}.$$

**Lời giải.** Ta có $a^2(b + c) + 3 = a^2(b + c) + abc = a(ab + ac + bc)$. Tương tự $b^2(c + a) + 3 = b(ab + ac + bc)$, $c^2(a + b) + 3 = c(ab + ac + bc)$. Suy ra:
$$P = \frac{1}{a(ab + bc + ca)} + \frac{1}{b(ab + bc + ca)} + \frac{1}{c(ab + bc + ca)} = \frac{ab + bc + ca}{abc(ab + bc + ca)} = \frac{1}{abc} = \frac{1}{3}.$$

#### 2.3. Chứng minh bất đẳng thức

**Bài 5 (Đề thi vào THPT chuyên Thái Nguyên năm học 2022–2023).** *Cho các số thực dương $a$, $b$, $c$ thoả mãn $ab + bc + ca = abc$. Tìm GTLN của biểu thức $P = \sqrt{\dfrac{a}{a + bc} } + \sqrt{\dfrac{b}{b + ac} } + \sqrt{\dfrac{c}{c + ab} }$.*

**Lời giải.** Ta có $\dfrac{a}{a + bc} = \dfrac{a^2}{a^2 + abc} = \dfrac{a^2}{a^2 + ab + bc + ca} = \dfrac{a^2}{(a + b)(a + c)}$. Tương tự với hai số hạng còn lại. Khi đó:
$$P = \frac{a}{\sqrt{(a + b)(a + c)} } + \frac{b}{\sqrt{(a + b)(b + c)} } + \frac{c}{\sqrt{(a + c)(b + c)} }.$$
Áp dụng BĐT Cauchy cho 2 số dương ta có:
$$P \le \frac{1}{2}\left(\frac{a}{a + b} + \frac{a}{a + c} + \frac{b}{b + a} + \frac{b}{b + c} + \frac{c}{c + a} + \frac{c}{c + b}\right) = \frac{3}{2}.$$
Dấu "=" xảy ra khi $a = b = c = 3$. Vậy $\max P = \dfrac{3}{2} \Leftrightarrow a = b = c = 3$.

**Bài 6 (Đề thi vào THPT chuyên Đăk Lăk năm học 2022–2023).** *Cho 3 số thực $a$, $b$, $c$ dương thoả mãn $a + 2b + 3c = 24abc$. Chứng minh:*
$$\frac{2b}{a\sqrt{16b^2 + 1} } + \frac{3c}{2b\sqrt{36c^2 + 1} } + \frac{a}{3c\sqrt{4a^2 + 1} } \ge \frac{3}{2}.$$

**Lời giải.** Ta biến đổi giả thiết: $a + 2b + 3c = 24abc \Leftrightarrow \dfrac{1}{6bc} + \dfrac{1}{3ac} + \dfrac{1}{2ab} = 4$.

Đặt $x = \dfrac{1}{a}$; $y = \dfrac{1}{2b}$; $z = \dfrac{1}{3c} \Rightarrow xy + yz + zx = 4$. Biến đổi vế trái:
$$P = \frac{\frac{1}{a} }{\sqrt{4 + \frac{1}{4b^2} } } + \frac{\frac{1}{2b} }{\sqrt{4 + \frac{1}{9c^2} } } + \frac{\frac{1}{3c} }{\sqrt{4 + \frac{1}{a^2} } } = \frac{x}{\sqrt{y^2 + 4} } + \frac{y}{\sqrt{z^2 + 4} } + \frac{z}{\sqrt{x^2 + 4} }.$$
Áp dụng hệ quả 4 ta được:
$$\begin{aligned}
P &= \frac{x}{\sqrt{(x + y)(y + z)} } + \frac{y}{\sqrt{(z + x)(y + z)} } + \frac{z}{\sqrt{(x + y)(z + x)} } \\
&\overset{\text{Cauchy} }{\ge} \frac{2x}{x + 2y + z} + \frac{2y}{x + y + 2z} + \frac{2z}{2x + y + z} \\
&= \frac{2x^2}{x^2 + 2xy + zx} + \frac{2y^2}{xy + y^2 + 2yz} + \frac{2z^2}{2zx + yz + z^2} \\
&\overset{\text{Schwarz} }{\ge} \frac{2(x + y + z)^2}{(x + y + z)^2 + (xy + yz + zx)} \ge \frac{2(x + y + z)^2}{(x + y + z)^2 + \frac{(x + y + z)^2}{3} } = \frac{3}{2}.
\end{aligned}$$

### Một số bài tập tương tự

**Bài 1 (Đề thi vào THPT chuyên Thái Nguyên, năm học 2022–2023).** Cho $a$, $b$, $c$ là các số thực dương thoả mãn $ab + bc + ca = 2022$. Tính giá trị biểu thức:
$$Q = \frac{(2022 + a^2)(2022 + b^2)(2022 + c^2)}{(a + b)^2(b + c)^2(c + a)^2}.$$

**Bài 2 (Đề thi HSG tỉnh Đăk Lăk, năm học 2015–2016).** Cho $x$, $y$, $z$ là các số thực dương thoả mãn $\sqrt{x} + \sqrt{y} + \sqrt{z} = 2$ và $x + y + z = 2$. Tính giá trị biểu thức:
$$P = \sqrt{(x + 1)(y + 1)(z + 1)}\left(\frac{\sqrt{x} }{x + 1} + \frac{\sqrt{y} }{y + 1} + \frac{\sqrt{z} }{z + 1}\right).$$

**Bài 3 (Đề thi HSG tỉnh Phú Thọ, năm học 2015–2016).** Cho các số thực $a$, $b$, $c$ dương thoả mãn $a + b + c = 5$ và $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$. Chứng minh:
$$\frac{\sqrt{a} }{a + 2} + \frac{\sqrt{b} }{b + 2} + \frac{\sqrt{c} }{c + 2} = \frac{4}{\sqrt{(a + 2)(b + 2)(c + 2)} }.$$

**Bài 4 (Đề thi vào THPT chuyên Lào Cai, năm học 2022–2023).** Cho các số thực dương $a$, $b$, $c$ thoả mãn $ab + bc + ca = abc$. Tìm GTLN của biểu thức $\sqrt{\dfrac{a}{a + bc} } + \sqrt{\dfrac{b}{b + ac} } + \sqrt{\dfrac{c}{c + ab} }$.

**Bài 5 (Đề thi vào THPT chuyên Hưng Yên, năm học 2022–2023).** Cho 3 số thực dương $x$, $y$, $z$ thoả mãn $4xy + 2yz + 3xz = 24$. Tìm GTLN của biểu thức $P = \dfrac{2x}{\sqrt{x^2 + 4} } + \dfrac{y}{\sqrt{y^2 + 9} } + \dfrac{z}{\sqrt{z^2 + 16} }$.
