---
layout: thtt_article
title: "Nét đẹp của một dãy bất đẳng thức đồng bậc bậc ba"
slug: "07-net-dep-cua-mot-day-bat-dang-thuc-dong-bac-bac-ba"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 436
month: "10"
year: 2013
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/436/07-net-dep-cua-mot-day-bat-dang-thuc-dong-bac-bac-ba/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-bandoc.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

## I. Dãy bất đẳng thức đồng bậc bậc ba

Với hai số thực dương $x, y$, ta luôn có

$$\frac{xy(x + y)}{2} \le \left(\frac{x + y}{2}\right)^3 \le \frac{(x + y)(x^2 + xy + y^2)}{6} \le \frac{x^3 + y^3}{2} \le \frac{(x^2 + y^2)^3}{(x + y)^3}. \tag{1}$$

Đây là một dãy bất đẳng thức (BĐT) khá đơn giản dành cho học sinh THCS. Tuy nhiên, chúng ta sẽ thấy nó nhiều ứng dụng giá trị trong chứng minh BĐT. Trước hết ta chứng minh dãy BĐT này:

- $\left(\dfrac{x + y}{2}\right)^3 = \dfrac{(x + y)^2(x + y)}{8} \ge \dfrac{xy(x + y)}{2}$ (do $(x + y)^2 \ge 4xy$).
- $\dfrac{x^3 + y^3}{2} = \dfrac{(x + y)(3x^2 - 3xy + 3y^2)}{6} = \dfrac{(x + y)\bigl(2(x - y)^2 + (x^2 + xy + y^2)\bigr)}{6} \ge \dfrac{(x + y)(x^2 + xy + y^2)}{6}$.
- $\dfrac{(x + y)(x^2 + xy + y^2)}{6} = \dfrac{(x + y)(4x^2 + 4xy + 4y^2)}{24} = \dfrac{(x + y)\bigl(3(x + y)^2 + (x - y)^2\bigr)}{24} \ge \left(\dfrac{x + y}{2}\right)^3$.
- Sử dụng BĐT AM–GM, ta có

$$\frac{x^3 + y^3}{2} = \frac{(x + y)^4(4x^2 - 4xy + 4y^2)}{8(x + y)^3} \le \frac{\bigl((x + y)^2 + (x + y)^2 + (4x^2 - 4xy + 4y^2)\bigr)^3}{27 \cdot 8(x + y)^3} = \frac{(x^2 + y^2)^3}{(x + y)^3}.$$

Dễ thấy dãy BĐT $(1)$ trở thành đẳng thức khi và chỉ khi $x = y$.

## II. Một số ứng dụng

**Bài toán 1.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3. \tag{2}$$

**Lời giải.** Sử dụng BĐT $(1)$, với mọi số thực dương $d$, ta có $\dfrac{a^3 + b^3}{2} \ge \left(\dfrac{a + b}{2}\right)^3$ và $\dfrac{c^3 + d^3}{2} \ge \left(\dfrac{c + d}{2}\right)^3$. Cộng theo vế và tiếp tục áp dụng $(1)$:

$$\frac{a^3 + b^3 + c^3 + d^3}{2} \ge \left(\frac{a + b}{2}\right)^3 + \left(\frac{c + d}{2}\right)^3 \ge 2\left(\frac{1}{2}\left(\frac{a + b}{2} + \frac{c + d}{2}\right)\right)^3 = \frac{1}{32}(a + b + c + d)^3.$$

Chọn $d = \dfrac{a + b + c}{3}$, ta thu được

$$\frac{a^3 + b^3 + c^3 + \left(\dfrac{a + b + c}{3}\right)^3}{2} \ge \frac{1}{32}\left(a + b + c + \frac{a + b + c}{3}\right)^3 = 2\left(\frac{a + b + c}{3}\right)^3 \Rightarrow \frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

**Bài toán 2.** *Cho $a, b, c > 0$. Chứng minh rằng*

$$\frac{a^3 + b^3 + c^3}{3abc} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2.$$

**Lời giải.** Từ BĐT AM–GM và $(2)$ ta có

$$\frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3 = \left(\frac{(a + b) + (b + c) + (c + a)}{6}\right)^3 \ge \frac{1}{6^3}\left(3\sqrt[3]{(a + b)(b + c)(c + a)}\right)^3 = \frac{(a + b)(b + c)(c + a)}{8}.$$

Kết hợp với BĐT $\dfrac{x}{y} + \dfrac{y}{x} \ge 2$ ($\forall x, y > 0$), ta được

$$\frac{a^3 + b^3 + c^3}{3abc} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge \frac{(a + b)(b + c)(c + a)}{8abc} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

**Bài toán 3.** *Cho $a, b, c > 0$. Chứng minh rằng*

$$\frac{b + c}{a + \sqrt[3]{4(b^3 + c^3)}} + \frac{c + a}{b + \sqrt[3]{4(c^3 + a^3)}} + \frac{a + b}{c + \sqrt[3]{4(a^3 + b^3)}} \le 2.$$

**Lời giải.** Từ $(1)$ có $\sqrt[3]{4(b^3 + c^3)} \ge b + c \Rightarrow a + \sqrt[3]{4(b^3 + c^3)} \ge a + b + c$. Suy ra $\dfrac{b + c}{a + \sqrt[3]{4(b^3 + c^3)}} \le \dfrac{b + c}{a + b + c}$. Thiết lập hai BĐT tương tự rồi cộng theo vế ta được vế trái $\le \dfrac{2(a + b + c)}{a + b + c} = 2$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

**Bài toán 4.** *Cho $x, y, z > 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \sqrt[3]{4(x^3 + y^3)} + \sqrt[3]{4(y^3 + z^3)} + \sqrt[3]{4(z^3 + x^3)} + 2\left(\frac{x}{y^2} + \frac{y}{z^2} + \frac{z}{x^2}\right).$$

**Lời giải.** Từ $\dfrac{x^3 + y^3}{2} \ge \left(\dfrac{x + y}{2}\right)^3$ suy ra $\sqrt[3]{4(x^3 + y^3)} \ge x + y$. Do đó

$$P \ge 2\left(x + \frac{x}{y^2}\right) + 2\left(y + \frac{y}{z^2}\right) + 2\left(z + \frac{z}{x^2}\right) \ge 4\left(\frac{x}{y} + \frac{y}{z} + \frac{z}{x}\right) \ge 12.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$. Vậy $\min P = 12$. $\blacksquare$

**Bài toán 5.** *Cho $a, b, c > 0$. Chứng minh rằng*

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{abc}.$$

**Lời giải.** Từ $(1)$ có $a^3 + b^3 \ge ab(a + b) \Rightarrow a^3 + b^3 + abc \ge ab(a + b + c) \Rightarrow \dfrac{1}{a^3 + b^3 + abc} \le \dfrac{1}{ab(a + b + c)}$. Cộng ba BĐT tương tự ta được

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{a + b + c}\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) = \frac{1}{abc}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

**Bài toán 6.** *Cho $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\frac{x^9 + y^9}{x^6 + x^3 y^3 + y^6} + \frac{y^9 + z^9}{y^6 + y^3 z^3 + z^6} + \frac{z^9 + x^9}{z^6 + z^3 x^3 + x^6} \ge 2.$$

**Lời giải.** Đặt $a = x^3, b = y^3, c = z^3$ thì $abc = 1$. BĐT trở thành $\sum \dfrac{a^3 + b^3}{a^2 + ab + b^2} \ge 2$. Sử dụng $(1)$, ta có $\dfrac{x^3 + y^3}{x^2 + xy + y^2} \ge \dfrac{x + y}{3}$, suy ra

$$\frac{a^3 + b^3}{a^2 + ab + b^2} + \frac{b^3 + c^3}{b^2 + bc + c^2} + \frac{c^3 + a^3}{c^2 + ca + a^2} \ge \frac{a + b}{3} + \frac{b + c}{3} + \frac{c + a}{3} = \frac{2}{3}(a + b + c) \ge \frac{2}{3} \cdot 3\sqrt[3]{abc} = 2.$$

Đẳng thức xảy ra khi $x = y = z = 1$. $\blacksquare$

**Bài toán 7.** *Cho $a, b, c, d > 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d} = 4$. Chứng minh rằng*

$$\sqrt[3]{\frac{a^3 + b^3}{2}} + \sqrt[3]{\frac{b^3 + c^3}{2}} + \sqrt[3]{\frac{c^3 + d^3}{2}} + \sqrt[3]{\frac{d^3 + a^3}{2}} \le 2(a + b + c + d) - 4. \tag{3}$$

**Lời giải.** Sử dụng $(1)$, ta có $\sqrt[3]{\dfrac{x^3 + y^3}{2}} \le \dfrac{x^2 + y^2}{x + y}$. Do đó ta chỉ cần chứng minh

$$\frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + d^2}{c + d} + \frac{d^2 + a^2}{d + a} \le 2(a + b + c + d) - 4. \tag{4}$$

Nhận xét $a + b - \dfrac{a^2 + b^2}{a + b} = \dfrac{2ab}{a + b} = \dfrac{2}{\dfrac{1}{a} + \dfrac{1}{b}}$. Đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}, t = \dfrac{1}{d}$ thì $x + y + z + t = 4$, và $(4)$ trở thành

$$\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + t} + \frac{1}{t + x} \ge 2.$$

Theo BĐT Cauchy–Schwarz:

$$\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + t} + \frac{1}{t + x} \ge \frac{4^2}{(x + y) + (y + z) + (z + t) + (t + x)} = 2.$$

Đẳng thức xảy ra khi $a = b = c = d = 1$. $\blacksquare$

### Bài tập

1. Cho $a, b, c > 0$ và $k \ge \dfrac{2}{3}$. Chứng minh rằng $\left(\dfrac{a}{b + c}\right)^k + \left(\dfrac{b}{c + a}\right)^k + \left(\dfrac{c}{a + b}\right)^k \ge \dfrac{3}{2^k}$.
2. Cho $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng $\dfrac{x^2}{x + y + y^3 z} + \dfrac{y^2}{y + z + z^3 x} + \dfrac{z^2}{z + x + x^3 y} \ge 1$. *(Bản in ghi $\ge 3$, bạn đọc kiểm tra lại với $x=y=z=1$).*
3. Cho $a, b, c > 0$. Chứng minh rằng:
   1) $(a^3 + b^3 + c^3)\left(\dfrac{1}{a^3} + \dfrac{1}{b^3} + \dfrac{1}{c^3}\right) \ge \dfrac{3}{2}\left(\dfrac{b + c}{a} + \dfrac{c + a}{b} + \dfrac{a + b}{c}\right)$.
   2) $\dfrac{a^3}{b^2} + \dfrac{b^3}{c^2} + \dfrac{c^3}{a^2} \ge \dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a}$.
   3) $\sqrt[3]{4a^3 + 4b^3} + \sqrt[3]{4b^3 + 4c^3} + \sqrt[3]{4c^3 + 4a^3} \le \dfrac{4a^2}{a + b} + \dfrac{4b^2}{b + c} + \dfrac{4c^2}{c + a}$.
