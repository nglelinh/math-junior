---
layout: thtt_article
title: "Thử không dùng đạo hàm"
slug: "05-thu-khong-dung-dao-ham"
section: "Chuẩn bị thi Đại học"
author: "Lưu Văn Biên (GV THPT Hiệp Hòa số 3, Bắc Giang)"
issue: 444
month: "06"
year: 2014
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/444/05-thu-khong-dung-dao-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài viết giới thiệu cách tìm GTLN và GTNN của biểu thức nhiều biến bằng cách đưa về hàm một biến $f(t)$ nhưng dùng các bất đẳng thức cơ bản thay cho đạo hàm. Hai BĐT sử dụng trong bài:

1. $(ax + by)^2 \le (a^2 + b^2)(x^2 + y^2)$ $(*)$ với $a, b, x, y \in \mathbb{R}$ (đẳng thức $\Leftrightarrow ay = bx$).
2. $\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$ $(**)$ với $a \ge 0, b \ge 0, ab \le 1$ (đẳng thức $\Leftrightarrow a = b$).

**Bài toán 1.** *Cho các số thực không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm GTNN của $P = x^2 + y^2 + z^2 + 4xyz$.*

**Lời giải.** Không mất tính tổng quát, giả sử $z \in \left[0; \dfrac{1}{3}\right]$. Ta có $x + y = 1 - z$ và $xy = \dfrac{P - 2z^2 + 2z - 1}{2(2z - 1)}$.

Áp dụng $(x + y)^2 \ge 4xy$ (chú ý $2z - 1 < 0$), ta được $2P \ge 2z^3 - z^2 + 1 = f(z)$.

Dự đoán dấu bằng tại $z = \dfrac{1}{3}$, áp dụng BĐT Cauchy cho $2z^3$ và $\dfrac{2}{9}z$:

$$f(z) = \left(2z^3 + \frac{2}{9}z\right) - z^2 - \frac{2}{9}z + 1 \ge \frac{4}{3}z^2 - z^2 - \frac{2}{9}z + 1 = \frac{1}{3}\left(z - \frac{1}{3}\right)^2 + \frac{26}{27} \ge \frac{26}{27} \Rightarrow P \ge \frac{13}{27}.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = \dfrac{1}{3}$. Vậy GTNN của $P$ là $\dfrac{13}{27}$. $\blacksquare$

**Bài toán 2.** *Xét ba số thực $0 < x \le y \le z \le 4$ thỏa mãn $xyz = 1$. Tìm GTLN của $P = \dfrac{1}{\sqrt{1 + x^2}} + \dfrac{1}{\sqrt{1 + y^2}} + \dfrac{1}{\sqrt{1 + z^2}}$.*

**Lời giải.** Vì $1 \le z \le 4$ nên $xy = \dfrac{1}{z} \le 1$. Áp dụng $(*)$ và $(**)$:

$$\left(\frac{1}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + y^2}}\right)^2 \le 2\left(\frac{1}{1 + x^2} + \frac{1}{1 + y^2}\right) \le \frac{4}{1 + xy} \Rightarrow \frac{1}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + y^2}} \le \frac{2}{\sqrt{1 + xy}}.$$

Suy ra $P \le \dfrac{2}{\sqrt{1 + \frac{1}{z}}} + \dfrac{1}{\sqrt{1 + z}} = \dfrac{2\sqrt{z} + 1}{\sqrt{1 + z}} = f(z)$ với $1 \le z \le 4$.

Theo $(*)$, $(2\sqrt{z} + 1)^2 \le (4 + 1)(z + 1) \Rightarrow 2\sqrt{z} + 1 \le \sqrt{5(z + 1)} \Rightarrow P \le \sqrt{5}$.

Đẳng thức xảy ra khi $x = y = \dfrac{1}{2}; z = 4$. Vậy GTLN của $P$ là $\sqrt{5}$. $\blacksquare$

**Bài toán 3 (Đề thi ĐH khối B năm 2013).** *Cho $a, b, c > 0$. Tìm GTLN của*

$$P = \frac{4}{\sqrt{a^2 + b^2 + c^2 + 4}} - \frac{9}{(a + b)\sqrt{(a + 2c)(b + 2c)}}.$$

**Lời giải.** Ta có $a^2 + b^2 + c^2 + 4 \ge \dfrac{1}{2}(a + b)^2 + \dfrac{1}{2}(c + 2)^2 \ge \dfrac{1}{4}(a + b + c + 2)^2 \Rightarrow \sqrt{a^2 + b^2 + c^2 + 4} \ge \dfrac{1}{2}(a + b + c + 2)$ (1).

Theo Cauchy: $(a + b)\sqrt{(a + 2c)(b + 2c)} \le \dfrac{1}{2}(a + b)(a + b + 4c) = \dfrac{1}{6}(3a + 3b)(a + b + 4c) \le \dfrac{2}{3}(a + b + c)^2$ (2).

Đặt $t = a + b + c > 0$, từ (1) và (2) ta có $P \le \dfrac{8}{t + 2} - \dfrac{27}{2t^2} = f(t)$.

Dự đoán dấu bằng tại $a = b = c = 2$ ($t = 6$), dùng $\dfrac{1}{x + y} \le \dfrac{1}{4}\left(\dfrac{1}{x} + \dfrac{1}{y}\right)$:

$$f(t) = 8\left(\frac{1}{\frac{2t}{3} + \left(\frac{t}{3} + 2\right)}\right) - \frac{27}{2t^2} \le 2\left[\frac{3}{2t} + \frac{1}{4}\left(\frac{3}{t} + \frac{1}{2}\right)\right] - \frac{27}{2t^2} = -\frac{3}{2}\left(\frac{3}{t} - \frac{1}{2}\right)^2 + \frac{5}{8} \le \frac{5}{8}.$$

Đẳng thức xảy ra khi $a = b = c = 2$. Vậy GTLN của $P$ là $\dfrac{5}{8}$. $\blacksquare$

**Bài toán 4 (Đề thi ĐH khối A năm 2013).** *Cho $a, b, c > 0$ thỏa mãn $(a + c)(b + c) = 4c^2$. Tìm GTNN của*

$$P = \frac{32a^3}{(b + 3c)^3} + \frac{32b^3}{(a + 3c)^3} - \frac{\sqrt{a^2 + b^2}}{c}.$$

**Lời giải.** Đặt $x = \dfrac{a}{c}, y = \dfrac{b}{c}$ ($x, y > 0, xy + x + y = 3$), ta chứng minh được $P \ge (x + y - 1)^3 - \sqrt{x^2 + y^2}$. Đặt $t = x + y \ge 2$, có $P \ge (t - 1)^3 - \sqrt{t^2 + 2t - 6} = f(t)$.

Theo Cauchy: $(t - 1)^3 = (t^3 + 4t) - 3t^2 - t - 1 \ge 4t^2 - 3t^2 - t - 1 = (t^2 + 4) - t - 5 \ge 3t - 5$.

Suy ra

$$f(t) \ge 3t - 5 - \sqrt{t^2 + 2t - 6} = \left(3 - \frac{t + 4}{\sqrt{2} + \sqrt{t^2 + 2t - 6}}\right)(t - 2) + 1 - \sqrt{2} = A(t - 2) + 1 - \sqrt{2}.$$

Ta có $A > 0 \Leftrightarrow 3\sqrt{t^2 + 2t - 6} > t + 4 - 3\sqrt{2} \Leftrightarrow 4t^2 + (5 + 3\sqrt{2})t + 12\sqrt{2} - 44 > 0$, luôn đúng với $t \ge 2$. Do đó $f(t) \ge 1 - \sqrt{2}$. Đẳng thức khi $a = b = c$. Vậy GTNN của $P$ là $1 - \sqrt{2}$. $\blacksquare$

**Bài toán 5.** *Cho $x, y > 0$ thỏa mãn $x^4 + y^4 + \dfrac{1}{xy} = xy + 2$. Tìm GTLN của $P = \dfrac{2}{1 + x^2} + \dfrac{2}{1 + y^2} - \dfrac{3}{1 + 2xy}$.*

**Lời giải.** Ta có $xy + 2 = x^4 + y^4 + \dfrac{1}{xy} \ge \dfrac{1}{2}(x^2 + y^2)^2 + \dfrac{1}{xy} \ge 2(xy)^2 + \dfrac{1}{xy}$. Đặt $t = xy > 0$, suy ra $2t^3 - t^2 - 2t + 1 \le 0 \Leftrightarrow (t + 1)(t - 1)(2t - 1) \le 0 \Leftrightarrow \dfrac{1}{2} \le t \le 1$.

Áp dụng $(**)$: $P \le \dfrac{4}{1 + t} - \dfrac{3}{1 + 2t} = \dfrac{5t + 1}{2t^2 + 3t + 1} = f(t)$.

Theo Cauchy: $2t^2 + 3t + 1 = \left(2t^2 + \dfrac{1}{2}\right) + 3t + \dfrac{1}{2} \ge 2t + 3t + \dfrac{1}{2} = \dfrac{10t + 1}{2}$.

Suy ra $f(t) \le \dfrac{2(5t + 1)}{10t + 1} = 1 + \dfrac{1}{10t + 1} \le 1 + \dfrac{1}{10 \cdot \frac{1}{2} + 1} = \dfrac{7}{6}$. Đẳng thức khi $x = y = \dfrac{1}{\sqrt{2}}$. Vậy GTLN của $P$ là $\dfrac{7}{6}$. $\blacksquare$

## Bài tập

1. Cho $x, y, z \ge 0$, $x + y + z = 1$. Tìm GTNN của $P = x^3 + y^3 + z^3 + 6xyz$.
2. Cho $x, y, z \ge 0$, $x + y + z = 1$. Tìm GTLN của $P = 7(xy + yz + zx) - 9xyz$.
3. Cho $x, y, z \ge 0$, $x + y + z = 1$. Tìm GTLN của $P = 5(x^2 + y^2 + z^2) - 6(x^3 + y^3 + z^3)$.
4. *(ĐH khối B 2010)* Cho $a, b, c \ge 0$, $a + b + c = 1$. Tìm GTNN của $P = 3(a^2b^2 + b^2c^2 + c^2a^2) + 3(ab + bc + ca) + 2\sqrt{a^2 + b^2 + c^2}$.
5. *(ĐH khối B 2009)* Cho $x, y \in \mathbb{R}$, $(x + y)^3 + 4xy \ge 2$. Tìm GTNN của $P = 3(x^4 + y^4 + x^2y^2) - 2(x^2 + y^2) + 1$.
6. Cho $x, y > 0$, $xy + x + y = 3$. Tìm GTLN của $P = \dfrac{3x}{y + 1} + \dfrac{3y}{x + 1} + \dfrac{xy}{x + y} - (x^2 + y^2)$.
7. Cho $x, y > 0$, $x + y + 1 = 3xy$. Tìm GTLN của $P = \dfrac{3x}{y(x + 1)} + \dfrac{3y}{x(y + 1)} - \dfrac{1}{x^2} - \dfrac{1}{y^2}$.
8. Cho $x, y, z > 0$, $x + y + z = 1$. Tìm GTNN của $P = x^2 + y^2 + z^2 + \dfrac{xy + yz + zx}{x^2 + y^2 + z^2}$.
