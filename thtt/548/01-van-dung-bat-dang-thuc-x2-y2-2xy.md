---
layout: thtt_article
title: "Vận dụng bất đẳng thức x² + y² ≥ 2xy (*) để chứng minh bất đẳng thức"
slug: "01-van-dung-bat-dang-thuc-x2-y2-2xy"
section: "Dành cho Trung học cơ sở"
author: "Trần Anh Tuấn (GV THCS Anh Sơn, H. Anh Sơn, Nghệ An)"
issue: 548
month: 2
year: 2023
magazine_pages: "1–7, 16"
pages: "1–7, 16"
lang: vi
permalink: /thtt/548/01-van-dung-bat-dang-thuc-x2-y2-2xy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Đây là một bất đẳng thức (BĐT) quen thuộc với đại đa số các em học sinh đặc biệt là học sinh khá giỏi và với cách trình bày trong bài viết này thì đa số học sinh có thể tiếp cận được với bất đẳng thức một cách nhẹ nhàng, dễ hiểu:
$$x^2 + y^2 \ge 2xy \Leftrightarrow x^2 - 2xy + y^2 \ge 0 \Leftrightarrow (x - y)^2 \ge 0 \quad (*)$$
đúng với mọi $x, y$ và dấu "$=$" xảy ra khi $x = y$. Sau đây là một số vận dụng để khai thác BĐT này:

**Bài 1.** *Chứng minh rằng với mọi $a, b, c$ ta có $a^2 + b^2 + c^2 \ge ab + bc + ca$.*
*Hướng dẫn:* Cộng theo vế $a^2 + b^2 \ge 2ab;\ b^2 + c^2 \ge 2bc;\ c^2 + a^2 \ge 2ca$ suy ra đpcm.

**Bài 2.** *Chứng minh rằng với mọi $a, b, c, d$ ta có $a^2 + b^2 + c^2 + d^2 + 4 \ge 2(a + b + c + d)$.*
*Hướng dẫn:* Cộng $a^2 + 1 \ge 2a;\ b^2 + 1 \ge 2b;\ c^2 + 1 \ge 2c;\ d^2 + 1 \ge 2d$.

**Bài 3.** *Chứng minh rằng $a^4 + b^4 + c^4 + d^4 \ge 4abcd$.*
*Hướng dẫn:* $a^4 + b^4 + c^4 + d^4 \ge 2(a^2b^2 + c^2d^2) \ge 4abcd$.

**Bài 4.** *Với $a, b, c$ khác $0$, chứng minh rằng $\dfrac{a^2}{b^2} + \dfrac{b^2}{c^2} + \dfrac{c^2}{a^2} \ge \dfrac{c}{b} + \dfrac{b}{a} + \dfrac{a}{c}$.*
*Hướng dẫn:* Cộng $\dfrac{a^2}{b^2} + \dfrac{b^2}{c^2} \ge 2\dfrac{a}{c};\ \dfrac{b^2}{c^2} + \dfrac{c^2}{a^2} \ge 2\dfrac{b}{a};\ \dfrac{c^2}{a^2} + \dfrac{a^2}{b^2} \ge 2\dfrac{c}{b}$.

**Bài 5.** *Với mọi $a, b, c$, chứng minh $(a^2 + b^2)(b^2 + c^2)(c^2 + a^2) \ge 8a^2b^2c^2$.*
*Hướng dẫn:* Nhân theo vế $a^2 + b^2 \ge 2ab;\ b^2 + c^2 \ge 2bc;\ c^2 + a^2 \ge 2ca$.

**Bài 6.** *Với mọi $a, b, c, d$, chứng minh $(a^2 + b^2)(b^2 + c^2)(c^2 + d^2)(d^2 + a^2) \ge 16a^2b^2c^2d^2$.*
*Hướng dẫn:* Nhân theo vế bốn BĐT $a^2 + b^2 \ge 2ab, \ldots, d^2 + a^2 \ge 2da$.

**Bài 7.** *Với mọi $a, b, c, d$, chứng minh rằng $(a^2 + 1)(b^2 + 1)(c^2 + 1)(d^2 + 1) \ge 16abcd$.*
*Hướng dẫn:* Nhân theo vế $a^2 + 1 \ge 2a, \ldots, d^2 + 1 \ge 2d$.

**Bài 8.** *Cho $a, b, c$ khác $0$, chứng minh $\left(\dfrac{a^2}{b^2} + \dfrac{b^2}{c^2}\right)\left(\dfrac{b^2}{c^2} + \dfrac{c^2}{a^2}\right)\left(\dfrac{c^2}{a^2} + \dfrac{a^2}{b^2}\right) \ge 8$.*
*Hướng dẫn:* Nhân ba BĐT từ Bài 4 được tích $\ge 2\dfrac{a}{c}\cdot 2\dfrac{b}{a}\cdot 2\dfrac{c}{b} = 8$.

**Bài 9.** *Với mọi $a, b, c, d$ thỏa mãn $a + b + c + d = 2$. Chứng minh $a^2 + b^2 + c^2 + d^2 \ge 1$.*
*Hướng dẫn:* Cộng $6$ BĐT dạng $a^2 + b^2 \ge 2ab$ suy ra $3(a^2 + b^2 + c^2 + d^2) \ge 2(ab + ac + ad + bc + bd + cd) \Rightarrow 4(a^2 + b^2 + c^2 + d^2) \ge (a + b + c + d)^2 = 4 \Rightarrow a^2 + b^2 + c^2 + d^2 \ge 1$.

**Bài 10.** *Với mọi $a, b, c$, chứng minh rằng $a^2 + b^2 + c^2 \ge a(b + c)$.*
*Hướng dẫn:* Từ $a^2 + b^2 \ge 2ab;\ a^2 + c^2 \ge 2ac \Rightarrow 2a^2 + b^2 + c^2 \ge 2ab + 2ac$. Cộng hai vế với $b^2 + c^2$ suy ra $2(a^2 + b^2 + c^2) \ge 2a(b + c) + b^2 + c^2 \ge 2a(b + c)$.

**Bài 11.** *Cho $x, y, z$ thỏa mãn $\begin{cases} x + y + z = 5 \\ x^2 + y^2 + z^2 = 9. \end{cases}$ Chứng minh rằng $1 \le x, y, z \le \dfrac{7}{3}$.*
*Hướng dẫn:* Ta có $2(x^2 + y^2) \ge (x + y)^2 \Rightarrow 18 - 2z^2 \ge (5 - z)^2 \Rightarrow 3z^2 - 10z + 7 \le 0 \Rightarrow (z - 1)(3z - 7) \le 0 \Rightarrow 1 \le z \le \dfrac{7}{3}$. Tương tự cho $x, y$.

**Bài 12.** *Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{1}{a^2 + b^2} + \dfrac{1}{b^2 + c^2} + \dfrac{1}{c^2 + a^2} \le \dfrac{a + b + c}{2}$.*
*Hướng dẫn:* $\dfrac{1}{a^2 + b^2} + \dfrac{1}{b^2 + c^2} + \dfrac{1}{c^2 + a^2} \le \dfrac{1}{2ab} + \dfrac{1}{2bc} + \dfrac{1}{2ca} = \dfrac{a + b + c}{2abc} = \dfrac{a + b + c}{2}$.

**Bài 13.** *Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng $\dfrac{1}{a^2 + b^2} + \dfrac{1}{b^2 + c^2} + \dfrac{1}{c^2 + a^2} \le \dfrac{1}{2abc}$.*
*Hướng dẫn:* Tương tự Bài 12, $\text{VT} \le \dfrac{a + b + c}{2abc} = \dfrac{1}{2abc}$.

**Bài 14.** *Cho $x, y > 0$ và $xy = 1$. Chứng minh rằng $\dfrac{x}{x^4 + y^2} + \dfrac{y}{x^2 + y^4} \le 1$.*
*Hướng dẫn:* $x^4 + y^2 \ge 2x^2y \Rightarrow \dfrac{x}{x^4 + y^2} \le \dfrac{1}{2xy}$. Tương tự $\dfrac{y}{x^2 + y^4} \le \dfrac{1}{2xy}$. Cộng lại được $\le \dfrac{1}{xy} = 1$.

**Bài 15.** *Cho hai số thực $x, y$ thỏa mãn $x^4 + y^4 \le 2$. Chứng minh $xy \le 1$.*
*Hướng dẫn:* $xy \le \dfrac{x^2 + y^2}{2}$, mà $(x^2 + y^2)^2 \le 2(x^4 + y^4) \le 4 \Rightarrow x^2 + y^2 \le 2 \Rightarrow xy \le 1$.

**Bài 16.** *Cho $x \ge 2$, chứng minh rằng $A = \dfrac{2}{(x - 2)^2 + x^2 - 2} + x^2 + 2 \ge 7$.*
*Hướng dẫn:* $A = \dfrac{1}{(x - 1)^2} + (x - 1)^2 + 2x + 1 \ge 2 + 2\cdot 2 + 1 = 7$.

Từ Bài 1 ta có $(x + y + z)^2 \ge 3(xy + yz + zx)\ (**)$.

**Bài 17.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng $1 + \dfrac{3}{ab + bc + ca} \ge \dfrac{6}{a + b + c}$.*
*Hướng dẫn:* Từ $(**)$ có $\dfrac{(a + b + c)^2}{3} \ge ab + bc + ca$. Mặt khác $(3t - 1)^2 \ge 0$ với $t = \dfrac{1}{a + b + c}$ cho $1 + \dfrac{9}{(a + b + c)^2} \ge \dfrac{6}{a + b + c}$. Kết hợp hai BĐT suy ra đpcm (dấu bằng khi $a = b = c = 1$).

**Bài 18.** *Cho $a, b, c$ là các số thực không âm. Chứng minh rằng $\dfrac{(a + b + c)^2}{3} \ge a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}$.*
*Hướng dẫn:* $\dfrac{(a + b + c)^2}{3} \ge ab + bc + ca = a\dfrac{b + c}{2} + b\dfrac{c + a}{2} + c\dfrac{a + b}{2} \ge a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}$.

**Bài 19.** *Cho $a, b, c$ không âm thỏa mãn $a + b + c = 1$. Chứng minh rằng $a^2 + b^2 + c^2 + 2\sqrt{3abc} \le 1$.*
*Hướng dẫn:* Áp dụng $(**)$ cho $(ab, bc, ca)$: $(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3abc \Rightarrow ab + bc + ca \ge \sqrt{3abc}$. Kết hợp $a^2 + b^2 + c^2 + 2(ab + bc + ca) = 1$ suy ra đpcm (dấu bằng khi $a = b = c = \dfrac{1}{3}$).

**Bài 20.** *Cho $a, b, c$ không âm thỏa mãn $abc = 1$. Chứng minh rằng $(ab + bc + ca)^3 \ge 9(a + b + c)$.*
*Hướng dẫn:* Ta có $(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3(a + b + c)$ và $ab + bc + ca \ge 3\sqrt[3]{a^2b^2c^2} = 3$. Nhân hai BĐT lại suy ra đpcm.

**Bài 21.** *Cho $a, b, c$ không âm thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $a^2bc + b^2ca + c^2ab \le \dfrac{1}{3}$.*
*Hướng dẫn:* $3(a^2bc + b^2ca + c^2ab) \le (ab + bc + ca)^2 \le (a^2 + b^2 + c^2)^2 = 1$ (dấu bằng khi $a = b = c = \dfrac{1}{\sqrt{3} }$).

**Bài 22.** *Cho $a, b, c$ không âm thỏa mãn $a + b + c = \sqrt{abc}$. Chứng minh rằng $ab + bc + ca \ge 9(a + b + c)$.*
*Hướng dẫn:* $(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3(a + b + c)^3 \Rightarrow ab + bc + ca \ge (a + b + c)\sqrt{3(a + b + c)}$. Mặt khác $a + b + c = \sqrt{abc} \le \sqrt{\dfrac{(a + b + c)^3}{27} } = \dfrac{1}{9}(a + b + c)\sqrt{3(a + b + c)} \Rightarrow \sqrt{3(a + b + c)} \ge 9$, suy ra đpcm (dấu bằng khi $a = b = c = 9$).

**Bài 23.** *Cho $a, b, c$ dương thỏa mãn $abc \ge ab + bc + ca$. Chứng minh rằng $abc \ge 3(a + b + c)$.*
*Hướng dẫn:* $a^2b^2c^2 \ge (ab + bc + ca)^2 \ge 3abc(a + b + c) \Rightarrow abc \ge 3(a + b + c)$ (dấu bằng khi $a = b = c = 3$).

Từ $x^2 + y^2 \ge 2xy$ ($x, y > 0$) ta suy ra BĐT:
$$\frac{1}{x^2} + \frac{1}{y^2} \ge \frac{2}{xy} = \frac{8}{4xy} \ge \frac{8}{(x + y)^2} \quad (1^*).$$

**Bài 24.** *Cho $a, b, c$ dương thỏa mãn $a + b + c = 4$. Chứng minh $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{8}{c^2} \ge 4$.*
*Hướng dẫn:* Áp dụng $(1^*)$ hai lần: $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{8}{c^2} \ge \dfrac{8}{(a + b)^2} + \dfrac{8}{c^2} \ge \dfrac{64}{(a + b + c)^2} = 4$ (dấu bằng khi $a = b = 1,\ c = 2$).

**Bài 25.** *Cho $a, b, c$ dương thỏa mãn $2a + b + 2c = 8$. Chứng minh $\dfrac{1}{a^2} + \dfrac{4}{b^2} + \dfrac{8}{c^2} \ge 4$.*
*Hướng dẫn:* Viết $\dfrac{4}{b^2} = \dfrac{1}{(b/2)^2}$ và áp dụng $(1^*)$ hai lần: $\text{VT} \ge \dfrac{64}{(a + b/2 + c)^2} = \dfrac{256}{(2a + b + 2c)^2} = 4$ (dấu bằng khi $a = 1,\ b = c = 2$).

**Bài 26.** *Cho $x, y, z$ dương thỏa mãn $2x + y + 2z = 6$. Chứng minh $\dfrac{1}{(x + 1)^2} + \dfrac{4}{(y + 2)^2} + \dfrac{8}{(z + 3)^2} \ge 1$.*
*Hướng dẫn:* Thay $a = x + 1,\ b = y + 2,\ c = z + 3$ vào Bài 25: $\text{VT} \ge \dfrac{256}{(2x + y + 2z + 10)^2} = 1$ (dấu bằng khi $x = 1,\ y = 2,\ z = 1$).

**Bài 27.** *Cho $x, y, z$ dương thỏa mãn $x^2 + y^2 + z^2 \le 3y$. Chứng minh $\dfrac{1}{(x + 1)^2} + \dfrac{4}{(y + 2)^2} + \dfrac{8}{(z + 3)^2} \ge 1$.*
*Hướng dẫn:* Dùng $x^2 + 1 \ge 2x;\ y^2 + 4 \ge 4y;\ z^2 + 1 \ge 2z \Rightarrow 2x + 4y + 2z \le x^2 + y^2 + z^2 + 6 \le 3y + 6 \Leftrightarrow 2x + y + 2z \le 6$, rồi giải tương tự Bài 26.
