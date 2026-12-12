---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức"
slug: "01-ung-dung-cua-mot-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Hoàng Lê Nhật Tùng (SV K61 ngành SP Toán, ĐHQG Hà Nội)"
issue: 528
month: 6
year: 2021
magazine_pages: "1–4, 12"
pages: "1–4, 12"
lang: vi
permalink: /thtt/528/01-ung-dung-cua-mot-bat-dang-thuc/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/528/photos/sec-thcs.webp' | relative_url }}" alt="Dành cho Trung học Cơ sở">
</figure>

Trong bài viết này, tác giả đưa ra việc chứng minh các bài toán bất đẳng thức dựa trên ứng dụng từ một bài toán quen thuộc sau:

**Bài toán.** Với $x, y, z > 0$, ta có BĐT sau:

$$(x+y)(y+z)(z+x) \ge \frac{8}{9}(x+y+z)(xy+yz+zx) \quad (*).$$

*Thật vậy:*

$$\begin{aligned}
(*) &\iff 9(x+y)(y+z)(z+x) \ge 8(x+y+z)(xy+yz+zx) \\
&\iff 9\left(x^2y + xy^2 + y^2z + yz^2 + zx^2 + z^2x + 2xyz\right) \\
&\qquad \ge 8\left(x^2y + xy^2 + y^2z + yz^2 + zx^2 + z^2x + 3xyz\right) \\
&\iff x^2y + xy^2 + y^2z + yz^2 + zx^2 + z^2x \ge 6xyz \\
&\iff x(y^2 - 2yz + z^2) + y(z^2 - 2zx + x^2) + z(x^2 - 2xy + y^2) \ge 0 \\
&\iff x(y-z)^2 + y(z-x)^2 + z(x-y)^2 \ge 0
\end{aligned}$$

(luôn đúng $\forall x, y, z > 0$). Từ đó BĐT $(*)$ đúng và dấu đẳng thức xảy ra khi

$$x - y = y - z = z - x = 0 \iff x = y = z > 0.$$

Qua một số tìm hiểu và khai thác, tác giả nhận thấy bất đẳng thức này có rất nhiều ứng dụng trong các bài toán chứng minh bất đẳng thức. Sau đây xin đi vào một số thí dụ.

---

**Thí dụ 1.** Cho $a, b, c > 0$; $ab + bc + ca = 3$. Chứng minh rằng $(a+b)(b+c)(c+a) \ge 8$.

*Lời giải.* Áp dụng BĐT $(*)$ ta được:

$$(a+b)(b+c)(c+a) \ge \frac{8}{9}(a+b+c)(ab+bc+ca) = \frac{8}{9}(a+b+c) \cdot 3 = \frac{8}{3}(a+b+c) \quad (1).$$

Kết hợp với BĐT $(a+b+c)^2 \ge 3(ab+bc+ca) \iff \frac{1}{2}\left[(a-b)^2 + (b-c)^2 + (c-a)^2\right] \ge 0$ (luôn đúng), từ $(1)$ suy ra:

$$(a+b)(b+c)(c+a) \ge \frac{8}{3}(a+b+c) \ge \frac{8}{3}\sqrt{3(ab+bc+ca)} = \frac{8}{3}\sqrt{3 \cdot 3} = \frac{8}{3} \cdot 3 = 8.$$

Dấu đẳng thức xảy ra khi $a = b = c = 1$.

---

**Thí dụ 2.** Cho $a, b, c > 0$ thỏa mãn $abc(a+b+c)^3 = 27$. Chứng minh rằng

$$(a^2+b^2)(b^2+c^2)(c^2+a^2) \ge 8.$$

*Lời giải.* Từ BĐT quen thuộc $x^2 + y^2 \ge \frac{(x+y)^2}{2}$, ta có:

$$A = (a^2+b^2)(b^2+c^2)(c^2+a^2) \ge \frac{(a+b)^2}{2} \cdot \frac{(b+c)^2}{2} \cdot \frac{(c+a)^2}{2} = \frac{\left[(a+b)(b+c)(c+a)\right]^2}{8} \quad (2).$$

Do đó từ BĐT $(*)$ và từ $(2)$ suy ra:

$$\begin{aligned}
A &\ge \frac{\left[\frac{8}{9}(a+b+c)(ab+bc+ca)\right]^2}{8} = \frac{8}{81}(a+b+c)^2(ab+bc+ca)^2 \\
&\ge \frac{8}{81}(a+b+c)^2 \cdot 3abc(a+b+c) = \frac{8}{27}abc(a+b+c)^3.
\end{aligned}$$

Vậy $(a^2+b^2)(b^2+c^2)(c^2+a^2) \ge \frac{8}{27} \cdot 27 = 8$. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

---

**Thí dụ 3.** Cho $a, b, c > 0$ thỏa mãn $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 1$. Chứng minh rằng

$$(2a+b+c)(2b+c+a)(2c+a+b) \ge \frac{64}{27}.$$

*Lời giải.* Từ BĐT Cauchy cho 2 số thực dương ta có:

$$\begin{aligned}
B &= (2a+b+c)(2b+c+a)(2c+a+b) \\
&= \left[(a+b)+(a+c)\right]\left[(b+c)+(b+a)\right]\left[(c+a)+(c+b)\right] \\
&\ge 2\sqrt{(a+b)(a+c)} \cdot 2\sqrt{(b+c)(b+a)} \cdot 2\sqrt{(c+a)(c+b)} \\
&= 8(a+b)(b+c)(c+a).
\end{aligned}$$

Suy ra $B \ge 8(a+b)(b+c)(c+a)$ $(3)$. Từ $(3)$ và BĐT $(*)$ suy ra:

$$B \ge \frac{64}{9}(a+b+c)(ab+bc+ca) \quad (4).$$

Theo BĐT Bunyakovsky ta có:

$$1 = \left(\sqrt{ab} \cdot 1 + \sqrt{bc} \cdot 1 + \sqrt{ca} \cdot 1\right)^2 \le 3(ab+bc+ca) \implies ab+bc+ca \ge \frac{1}{3}.$$

Kết hợp với BĐT quen thuộc $(a+b+c)^2 \ge 3(ab+bc+ca)$, từ $(4)$ suy ra:

$$B \ge \frac{64}{9}\sqrt{3(ab+bc+ca)} \cdot (ab+bc+ca) \ge \frac{64}{9}\sqrt{3 \cdot \frac{1}{3}} \cdot \frac{1}{3} = \frac{64}{27}.$$

Dấu đẳng thức xảy ra khi $\begin{cases} a = b = c \\ \sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 1 \end{cases} \iff a = b = c = \frac{1}{3}$.

---

**Thí dụ 4.** Cho các số thực dương $x, y, z$ thỏa mãn $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1$. Chứng minh rằng

$$(3x+2y+z)(3y+2z+x)(3z+2x+y) \ge 24xyz(x+y+z).$$

*Lời giải.* Từ giả thiết có $xy + yz + zx = xyz$. Theo BĐT Cauchy cho 3 số dương ta có:

$$3x + 2y + z = (x+y) + (x+y) + (x+z) \ge 3\sqrt[3]{(x+y)^2(x+z)}.$$

Tương tự:

$$3y + 2z + x \ge 3\sqrt[3]{(y+z)^2(y+x)}; \qquad 3z + 2x + y \ge 3\sqrt[3]{(z+x)^2(z+y)}.$$

Nhân theo vế các BĐT trên và thu gọn, kết hợp với BĐT $(*)$, suy ra:

$$\begin{aligned}
C &= (3x+2y+z)(3y+2z+x)(3z+2x+y) \\
&\ge 27(x+y)(y+z)(z+x) \ge 27 \cdot \frac{8}{9}(x+y+z)(xy+yz+zx) \\
&= 24(x+y+z)(xy+yz+zx) = 24(x+y+z) \cdot xyz = 24xyz(x+y+z).
\end{aligned}$$

Do đó $C \ge 24xyz(x+y+z)$. Dấu đẳng thức xảy ra khi $x = y = z = 3$.

---

**Thí dụ 5.** Cho các số thực dương $x, y, z$ thỏa mãn $(x+y)(y+z)(z+x) = 1$. Chứng minh rằng

$$\frac{1}{x(y^2+yz+z^2)} + \frac{1}{y(z^2+zx+x^2)} + \frac{1}{z(x^2+xy+y^2)} \ge 8.$$

*Lời giải.* Áp dụng BĐT $\frac{1}{m} + \frac{1}{n} + \frac{1}{p} \ge \frac{9}{m+n+p}$ với $\forall m, n, p > 0$, ta có:

$$\begin{aligned}
D &= \frac{1}{x(y^2+yz+z^2)} + \frac{1}{y(z^2+zx+x^2)} + \frac{1}{z(x^2+xy+y^2)} \\
&\ge \frac{9}{x(y^2+yz+z^2) + y(z^2+zx+x^2) + z(x^2+xy+y^2)} \\
&= \frac{9}{xy(x+y+z) + yz(x+y+z) + zx(x+y+z)}.
\end{aligned}$$

Suy ra $D \ge \frac{9}{(x+y+z)(xy+yz+zx)}$. Kết hợp với BĐT $(*)$, suy ra:

$$D \ge \frac{9}{\frac{9}{8}(x+y)(y+z)(z+x)} = \frac{9}{\frac{9}{8} \cdot 1} = 8.$$

Dấu đẳng thức xảy ra khi $\begin{cases} x = y = z > 0 \\ (x+y)(y+z)(z+x) = 1 \end{cases} \iff x = y = z = \frac{1}{2}$.

---

**Thí dụ 6.** Với $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$. Chứng minh rằng

$$\frac{a}{a^2+3} + \frac{b}{b^2+3} + \frac{c}{c^2+3} \le \frac{3}{4}.$$

*Lời giải.* Từ BĐT $(m+n+p)^2 \ge 3(mn+np+pm)$ ta có:

$$9 = 3^2 = (a+b+c)^2 \ge 3(ab+bc+ca) \implies 3 \ge ab+bc+ca.$$

Mặt khác:

$$\begin{cases}
a^2 + ab + bc + ca = a(a+b) + c(a+b) = (a+b)(a+c) \\
b^2 + ab + bc + ca = b(b+a) + c(b+a) = (b+c)(b+a) \\
c^2 + ab + bc + ca = c(c+a) + b(c+a) = (c+a)(c+b)
\end{cases}$$

Từ đó:

$$\begin{aligned}
E &= \frac{a}{a^2+3} + \frac{b}{b^2+3} + \frac{c}{c^2+3} \\
&\le \frac{a}{(a+b)(a+c)} + \frac{b}{(b+c)(b+a)} + \frac{c}{(c+a)(c+b)} \\
&= \frac{a(b+c) + b(c+a) + c(a+b)}{(a+b)(b+c)(c+a)} = \frac{2(ab+bc+ca)}{(a+b)(b+c)(c+a)} \quad (5).
\end{aligned}$$

Kết hợp $(5)$ và BĐT $(*)$ suy ra:

$$E \le \frac{2(ab+bc+ca)}{\frac{8}{9}(a+b+c)(ab+bc+ca)} = \frac{9}{4(a+b+c)} = \frac{9}{4 \cdot 3} = \frac{3}{4}.$$

Dấu đẳng thức xảy ra khi $a = b = c = 1$.

---

**Thí dụ 7 (Turkey 2012).** Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca \le 1$. Chứng minh rằng

$$a + b + c + \sqrt{3} \ge 8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right).$$

*Lời giải.* Ta có:

$$\begin{cases}
a^2 + ab + bc + ca = a(a+b) + c(a+b) = (a+b)(a+c) \\
b^2 + ab + bc + ca = b(b+a) + c(b+a) = (b+c)(b+a) \\
c^2 + ab + bc + ca = c(c+a) + b(c+a) = (c+a)(c+b)
\end{cases}$$

Từ $ab + bc + ca \le 1$, ta có:

$$\begin{aligned}
\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1} &\le \frac{1}{a^2+ab+bc+ca} + \frac{1}{b^2+ab+bc+ca} + \frac{1}{c^2+ab+bc+ca} \\
&= \frac{1}{(a+b)(a+c)} + \frac{1}{(b+c)(b+a)} + \frac{1}{(c+a)(c+b)} \\
&= \frac{2(a+b+c)}{(a+b)(b+c)(c+a)}.
\end{aligned}$$

Kết hợp với BĐT $(*)$, suy ra:

$$8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right) \le \frac{16abc(a+b+c)}{(a+b)(b+c)(c+a)} \le \frac{16abc(a+b+c)}{\frac{8}{9}(a+b+c)(ab+bc+ca)} = \frac{18abc}{ab+bc+ca}.$$

Theo BĐT Cauchy cho 3 số thực dương ta lại có:

$$ab + bc + ca \ge 3\sqrt[3]{ab \cdot bc \cdot ca} = 3\sqrt[3]{(abc)^2} \iff abc \le \sqrt{\frac{(ab+bc+ca)^3}{27}} \iff \frac{abc}{ab+bc+ca} \le \sqrt{\frac{ab+bc+ca}{27}}.$$

Từ đó, suy ra:

$$8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right) \le \frac{18abc}{ab+bc+ca} \le 18\sqrt{\frac{ab+bc+ca}{27}} = 2\sqrt{3(ab+bc+ca)} \quad (6).$$

Do $1 \ge ab + bc + ca$ nên $\sqrt{3} \ge \sqrt{3(ab+bc+ca)}$. Từ đó:

$$a + b + c + \sqrt{3} \ge \sqrt{3(ab+bc+ca)} + \sqrt{3(ab+bc+ca)} = 2\sqrt{3(ab+bc+ca)} \quad (7).$$

Từ $(6)$, $(7)$ suy ra:

$$a + b + c + \sqrt{3} \ge 8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right).$$

Dấu đẳng thức xảy ra khi $\begin{cases} a = b = c \\ ab + bc + ca = 1 \end{cases} \iff a = b = c = \frac{1}{\sqrt{3}}$.

---

**Thí dụ 8.** Với $x, y, z$ là các số thực dương thỏa mãn $xy + yz + zx = 1$. Chứng minh rằng

$$\frac{1}{(2x+y+z)^2} + \frac{1}{(x+2y+z)^2} + \frac{1}{(x+y+2z)^2} \le \frac{9}{16}.$$

*Lời giải.* Từ BĐT Cauchy cho 2 số dương ta có:

$$\begin{aligned}
F &= \frac{1}{(2x+y+z)^2} + \frac{1}{(x+2y+z)^2} + \frac{1}{(x+y+2z)^2} \\
&= \frac{1}{\left[(x+y)+(x+z)\right]^2} + \frac{1}{\left[(x+y)+(y+z)\right]^2} + \frac{1}{\left[(x+z)+(y+z)\right]^2} \\
&\le \frac{1}{4(x+y)(x+z)} + \frac{1}{4(x+y)(y+z)} + \frac{1}{4(x+z)(y+z)} \\
&= \frac{x+y+z}{2(x+y)(y+z)(z+x)}.
\end{aligned}$$

Từ BĐT $(*)$, kết hợp với giả thiết $xy + yz + zx = 1$, suy ra:

$$F \le \frac{x+y+z}{2 \cdot \frac{8}{9}(x+y+z)(xy+yz+zx)} = \frac{9}{16}.$$

Dấu đẳng thức xảy ra khi $x = y = z = \frac{1}{\sqrt{3}}$.

---

**Thí dụ 9.** Cho $a, b, c$ là các số thực dương và $ab + bc + ca = 3$. Chứng minh rằng

$$\frac{a^3+b^3}{b^2-bc+c^2} + \frac{b^3+c^3}{c^2-ca+a^2} + \frac{c^3+a^3}{a^2-ab+b^2} \ge 6.$$

*Lời giải.* Áp dụng BĐT Cauchy cho 3 số dương ta có:

$$\begin{aligned}
G &= \frac{a^3+b^3}{b^2-bc+c^2} + \frac{b^3+c^3}{c^2-ca+a^2} + \frac{c^3+a^3}{a^2-ab+b^2} \\
&\ge 3\sqrt[3]{\frac{a^3+b^3}{b^2-bc+c^2} \cdot \frac{b^3+c^3}{c^2-ca+a^2} \cdot \frac{c^3+a^3}{a^2-ab+b^2}} \\
&= 3\sqrt[3]{(a+b)(b+c)(c+a)} \quad (8).
\end{aligned}$$

Từ BĐT $(*)$ ta có:

$$(a+b)(b+c)(c+a) \ge \frac{8}{9}(a+b+c)(ab+bc+ca) \ge \frac{8}{9}\sqrt{3(ab+bc+ca)}(ab+bc+ca).$$

Suy ra $(a+b)(b+c)(c+a) \ge \frac{8}{9}\sqrt{3 \cdot 3} \cdot 3 = 8$. Kết hợp với $(8)$, ta có $G \ge 3\sqrt[3]{8} = 6$.

Dấu đẳng thức xảy ra khi $\begin{cases} a = b = c > 0 \\ ab + bc + ca = 3 \end{cases} \iff a = b = c = 1$.

---

**Thí dụ 10.** Cho $a, b, c$ là các số thực dương thỏa mãn $(a+b)(b+c)(c+a) = 1$. Chứng minh rằng

$$\frac{a}{b(b+2c)^2} + \frac{b}{c(c+2a)^2} + \frac{c}{a(a+2b)^2} \ge \frac{4}{3}.$$

*Lời giải.* Theo BĐT Schwarz ta có:

$$\begin{aligned}
P &= \frac{a}{b(b+2c)^2} + \frac{b}{c(c+2a)^2} + \frac{c}{a(a+2b)^2} \\
&= \frac{\left(\frac{a}{b+2c}\right)^2}{ab} + \frac{\left(\frac{b}{c+2a}\right)^2}{bc} + \frac{\left(\frac{c}{a+2b}\right)^2}{ca} \\
&\ge \frac{\left(\frac{a}{b+2c} + \frac{b}{c+2a} + \frac{c}{a+2b}\right)^2}{ab+bc+ca} \quad (9).
\end{aligned}$$

Mặt khác:

$$\begin{aligned}
\frac{a}{b+2c} + \frac{b}{c+2a} + \frac{c}{a+2b} &= \frac{a^2}{ab+2ac} + \frac{b^2}{bc+2ba} + \frac{c^2}{ca+2cb} \\
&\ge \frac{(a+b+c)^2}{3(ab+bc+ca)} \ge \frac{3(ab+bc+ca)}{3(ab+bc+ca)} = 1.
\end{aligned}$$

Kết hợp với $(9)$ suy ra $P \ge \frac{1}{ab+bc+ca}$.

Từ BĐT $(*)$ ta có:

$$1 = (a+b)(b+c)(c+a) \ge \frac{8}{9}(a+b+c)(ab+bc+ca) \ge \frac{8}{9}\sqrt{3(ab+bc+ca)}(ab+bc+ca).$$

Từ đó:

$$1 \ge \left(\frac{8}{9}\right)^2 \cdot 3(ab+bc+ca)^3 \iff (ab+bc+ca)^3 \le \frac{27}{64} \iff ab+bc+ca \le \frac{3}{4} \implies P \ge \frac{1}{ab+bc+ca} \ge \frac{4}{3}.$$

Dấu đẳng thức xảy ra khi $a = b = c = \frac{1}{2}$.

---

**Thí dụ 11.** Cho $x, y, z > 0$ thỏa mãn $(2x+y+z)(2y+z+x)(2z+x+y) = 8$. Chứng minh rằng

$$\frac{x}{y(z+1)(y+z)^2} + \frac{y}{z(x+1)(z+x)^2} + \frac{z}{x(y+1)(x+y)^2} \ge 2.$$

*Lời giải.* Từ BĐT Schwarz ta có:

$$\begin{aligned}
Q &= \frac{x}{y(z+1)(y+z)^2} + \frac{y}{z(x+1)(z+x)^2} + \frac{z}{x(y+1)(x+y)^2} \\
&= \frac{\left(\frac{x}{y+z}\right)^2}{xy(z+1)} + \frac{\left(\frac{y}{z+x}\right)^2}{yz(x+1)} + \frac{\left(\frac{z}{x+y}\right)^2}{zx(y+1)} \\
&\ge \frac{\left(\frac{x}{y+z} + \frac{y}{z+x} + \frac{z}{x+y}\right)^2}{xy(z+1) + yz(x+1) + zx(y+1)} = \frac{\left(\frac{x}{y+z} + \frac{y}{z+x} + \frac{z}{x+y}\right)^2}{3xyz + xy + yz + zx}.
\end{aligned}$$

Mặt khác,

$$\frac{x}{y+z} + \frac{y}{z+x} + \frac{z}{x+y} = \frac{x^2}{xy+xz} + \frac{y^2}{yz+yx} + \frac{z^2}{zx+zy} \ge \frac{(x+y+z)^2}{2(xy+yz+zx)} \ge \frac{3}{2}.$$

Suy ra

$$Q \ge \frac{9}{4(3xyz + xy + yz + zx)} \quad (10).$$

Theo đề bài, từ BĐT Cauchy ta lại có:

$$\begin{aligned}
8 &= \left[(x+y)+(x+z)\right]\left[(y+z)+(y+x)\right]\left[(z+x)+(z+y)\right] \\
&\ge 2\sqrt{(x+y)(x+z)} \cdot 2\sqrt{(y+z)(y+x)} \cdot 2\sqrt{(z+x)(z+y)} = 8(x+y)(y+z)(z+x)
\end{aligned}$$

$\iff (x+y)(y+z)(z+x) \le 1$. Kết hợp với $(*)$, suy ra:

$$1 \ge (x+y)(y+z)(z+x) \ge \frac{8}{9}(x+y+z)(xy+yz+zx) \ge \frac{8}{9}\sqrt{3(xy+yz+zx)}(xy+yz+zx)$$

$$\iff 1^2 \ge \frac{64}{81} \cdot 3(xy+yz+zx)^3 \iff (xy+yz+zx)^3 \le \frac{27}{64} \iff xy+yz+zx \le \frac{3}{4}.$$

Mặt khác $1 \ge (x+y)(y+z)(z+x) \ge 2\sqrt{xy} \cdot 2\sqrt{yz} \cdot 2\sqrt{zx} = 8xyz \implies xyz \le \frac{1}{8}$. Từ $(10)$ suy ra:

$$Q \ge \frac{9}{4\left(3 \cdot \frac{1}{8} + \frac{3}{4}\right)} = 2.$$

Dấu đẳng thức xảy ra khi $x = y = z = \frac{1}{2}$.

---

**Thí dụ 12.** Cho $x, y, z > 0$ thỏa mãn $(x^2+y^2)(y^2+z^2)(z^2+x^2) = 8$. Chứng minh rằng

$$\frac{x^2y}{x^3-x+y+1} + \frac{y^2z}{y^3-y+z+1} + \frac{z^2x}{z^3-z+x+1} \le \frac{3}{2}.$$

*Lời giải.* Ta có:

$$x^3 - x^2 - x + 1 = x^2(x-1) - (x-1) = (x-1)(x^2-1) = (x-1)^2(x+1) \ge 0, \quad \forall x > 0$$

$$\implies x^3 - x + 1 \ge x^2 \implies x^3 - x + y + 1 \ge x^2 + y \ge 2\sqrt{x^2y} = 2x\sqrt{y}$$

$$\iff \frac{1}{x^3-x+y+1} \le \frac{1}{2x\sqrt{y}} \iff \frac{x^2y}{x^3-x+y+1} \le \frac{x^2y}{2x\sqrt{y}} = \frac{x\sqrt{y}}{2}.$$

Tương tự: $\frac{y^2z}{y^3-y+z+1} \le \frac{y\sqrt{z}}{2}$; $\frac{z^2x}{z^3-z+x+1} \le \frac{z\sqrt{x}}{2}$.

Suy ra:

$$\frac{x^2y}{x^3-x+y+1} + \frac{y^2z}{y^3-y+z+1} + \frac{z^2x}{z^3-z+x+1} \le \frac{x\sqrt{y} + y\sqrt{z} + z\sqrt{x}}{2} \quad (11).$$

Mặt khác, từ BĐT Bunyakovsky, kết hợp với BĐT $(*)$, ta lại có:

$$\left(\sqrt{xy}\cdot\sqrt{x} + \sqrt{yz}\cdot\sqrt{y} + \sqrt{zx}\cdot\sqrt{z}\right)^2 \le (xy+yz+zx)(x+y+z) \le \frac{9}{8}(x+y)(y+z)(z+x).$$

Suy ra $x\sqrt{y} + y\sqrt{z} + z\sqrt{x} \le \sqrt{\frac{9}{8}(x+y)(y+z)(z+x)}$. Kết hợp với $(11)$, ta có:

$$\frac{x^2y}{x^3-x+y+1} + \frac{y^2z}{y^3-y+z+1} + \frac{z^2x}{z^3-z+x+1} \le \frac{1}{2}\sqrt{\frac{9}{8}(x+y)(y+z)(z+x)} \quad (12).$$

Từ giả thiết:

$$8 = (x^2+y^2)(y^2+z^2)(z^2+x^2) \ge \frac{(x+y)^2}{2} \cdot \frac{(y+z)^2}{2} \cdot \frac{(z+x)^2}{2} = \frac{\left[(x+y)(y+z)(z+x)\right]^2}{8}.$$

Suy ra $64 \ge \left[(x+y)(y+z)(z+x)\right]^2$ hay $(x+y)(y+z)(z+x) \le 8$. Từ $(12)$, suy ra:

$$\frac{x^2y}{x^3-x+y+1} + \frac{y^2z}{y^3-y+z+1} + \frac{z^2x}{z^3-z+x+1} \le \frac{1}{2}\sqrt{\frac{9}{8} \cdot 8} = \frac{3}{2}.$$

Dấu đẳng thức xảy ra khi $x = y = z = 1$.

---

**Lời kết.** Qua các thí dụ trên, có thể thấy, việc sử dụng bất đẳng thức phụ, một vấn đề quen thuộc luôn mang lại một sự thú vị riêng đối với mỗi bài toán. Nó giúp ta rèn luyện tư duy, sự nhạy bén qua mỗi bước làm, và hơn hết có thể khai thác sâu về vấn đề đó. Cuối cùng, xin đưa ra một số bài toán để bạn đọc giải quyết.

1. Cho $a, b, c > 0$; $abc(a+b+c)^3 = 1$. Tìm GTNN của $T = (a^3+b^3)(b^3+c^3)(c^3+a^3)$.
2. Cho $a, b, c > 0$ thỏa mãn $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 1$. Tìm GTNN của $Q = (3a+b+c)(3b+c+a)(3c+a+b)$.
3. Với các số thực dương $x, y, z$ thỏa mãn $(x+y)(y+z)(z+x) = 64$. Chứng minh rằng

$$\frac{x}{(y+z)(x+2y)^2} + \frac{y}{(z+x)(y+2z)^2} + \frac{z}{(x+y)(z+2x)^2} \ge \frac{1}{24}.$$

4. Cho các số thực dương $x, y, z$ thỏa mãn $16xyz(x+y+z) = 3$. Chứng minh rằng

$$\frac{x^3+y^3}{2y^2-yz+2z^2} + \frac{y^3+z^3}{2z^2-zx+2x^2} + \frac{z^3+x^3}{2x^2-xy+2y^2} \ge 1.$$

5. Cho $a, b, c > 0$ *(bản in ghi nhầm là $x, y, z > 0$)* thỏa mãn $(2a+b+c)(a+2b+c)(a+b+2c) = 64$. Chứng minh

$$\sqrt{\frac{2a^4b^3}{a^5-a+b^2+1}} + \sqrt{\frac{2b^4c^3}{b^5-b+c^2+1}} + \sqrt{\frac{2c^4a^3}{c^5-c+a^2+1}} \le 3.$$
