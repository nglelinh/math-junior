---
layout: thtt_article
title: "Sử dụng đạo hàm để chứng minh bất đẳng thức"
slug: "08-su-dung-dao-ham-de-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 417
month: "03"
year: 2012
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/417/08-su-dung-dao-ham-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

*Trong các kì thi tuyển sinh Đại học cũng như trong các kì thi Olympic Toán chúng ta thường gặp các bài toán chứng minh bất đẳng thức (BĐT). Trong bài viết này xin được giới thiệu với bạn đọc một số bài toán chứng minh BĐT trong các kì thi Olympic Toán mà chúng ta có thể giải được bằng cách sử dụng phương pháp đạo hàm.*

---

**Bài toán 1.** *Cho ba số thực $a, b, c$ thỏa mãn $a + b + c = 0$ và $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $a^2 b^2 c^2 \le \dfrac{1}{54}$.*
*(Đề thi Olympic Toán của Ailen năm 2009)*

**Lời giải.** Ta có $b + c = -a$,

$$bc = \frac{(b + c)^2 - (b^2 + c^2)}{2} = \frac{a^2 - (1 - a^2)}{2} = a^2 - \frac{1}{2}.$$

Vì $(b + c)^2 \ge 4bc$ nên $a^2 \ge 4a^2 - 2 \Rightarrow a^2 \le \dfrac{2}{3}$;

$$a^2 b^2 c^2 = a^2\left(a^2 - \frac{1}{2}\right)^2 = a^6 - a^4 + \frac{1}{4}a^2.$$

Xét hàm số $f(x) = x^3 - x^2 + \dfrac{1}{4}x$ $\left(0 \le x \le \dfrac{2}{3}\right)$. Ta có $f'(x) = 3x^2 - 2x + \dfrac{1}{4}$; $f'(x) = 0 \Leftrightarrow x = \dfrac{1}{2}$ hoặc $x = \dfrac{1}{6}$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-dao-ham-1.svg' | relative_url }}" alt="Bảng biến thiên Bài toán 1">
</figure>

Từ bảng biến thiên của hàm số $f(x)$ ta thấy $f(x) \le \dfrac{1}{54}$, $\forall x \in \left[0; \dfrac{2}{3}\right]$. Suy ra $f(a^2) \le \dfrac{1}{54} \Rightarrow a^6 - a^4 + \dfrac{1}{4}a^2 \le \dfrac{1}{54} \Rightarrow a^2 b^2 c^2 \le \dfrac{1}{54}$ (đpcm). $\blacksquare$

---

**Bài toán 2.** *Xét ba số thực $x, y, z$ thỏa mãn điều kiện $x^3 + y^3 + z^3 - 3xyz = 1$. Tìm giá trị nhỏ nhất của biểu thức $E = x^2 + y^2 + z^2$.*
*(Đề thi chọn đội tuyển Inđônêxia dự thi IMO năm 2009)*

**Lời giải.** Ta có

$$1 = x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) \quad (*)$$

suy ra $x^2 + y^2 + z^2 - xy - yz - zx \neq 0$. Vì $x^2 + y^2 + z^2 - xy - yz - zx \ge 0$ ($\forall x, y, z \in \mathbb{R}$), nên $x^2 + y^2 + z^2 - xy - yz - zx > 0 \Rightarrow x + y + z > 0$.

Đặt $x + y + z = t$ ($t > 0$) để ý đến $(*)$ có $E = \dfrac{t^2}{3} + \dfrac{2}{3t}$. Xét hàm số $f(t) = \dfrac{t^2}{3} + \dfrac{2}{3t}$ ($t > 0$). Ta có

$$f'(t) = \frac{2t}{3} - \frac{2}{3t^2} = \frac{2}{3t^2}(t^3 - 1), \quad f'(t) = 0 \Leftrightarrow t = 1.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-dao-ham-2.svg' | relative_url }}" alt="Bảng biến thiên Bài toán 2">
</figure>

Từ bảng biến thiên suy ra $f(t) \ge 1$, $\forall t > 0$. Do đó $E \ge 1$. Nếu trong ba số $x, y, z$ có một số bằng $1$ và hai số bằng $0$ thì $E = 1$. Vậy giá trị nhỏ nhất của $E$ là $1$. $\blacksquare$

---

**Bài toán 3.** *Cho ba số thực dương $a, b, c$ thỏa mãn điều kiện $a^3 + b^3 = c^3$. Chứng minh rằng $a^2 + b^2 - c^2 > 6(c - a)(c - b)$.*
*(Đề thi Olympic Toán của Ấn Độ năm 2009)*

**Lời giải.** Từ $a^3 + b^3 = c^3$ và $a, b, c \in \mathbb{R}^+$ suy ra $c > a$ và $c > b$. Ta có

$$a^3 + b^3 = c^3 \Leftrightarrow \left(\frac{a}{c}\right)^3 + \left(\frac{b}{c}\right)^3 = 1.$$

Đặt $x = \dfrac{a}{c}$; $y = \dfrac{b}{c}$ ($x, y > 0$) thì $x^3 + y^3 = 1$. Đặt $x + y = t$ ($1 < t \le \sqrt[3]{4}$). Ta có $t^3 - 3xyt = 1$ suy ra $xy = \dfrac{t^3 - 1}{3t}$ và $x^2 + y^2 = \dfrac{t^3 + 2}{3t}$. Do đó

$$\frac{a^2 + b^2 - c^2}{(c - a)(c - b)} = \frac{x^2 + y^2 - 1}{(1 - x)(1 - y)} = \frac{t^3 - 3t + 2}{(t - 1)^3} = \frac{t + 2}{t - 1}.$$

Xét hàm số $f(t) = \dfrac{t + 2}{t - 1}$ ($1 < t \le \sqrt[3]{4}$). Ta có $f'(t) = \dfrac{-3}{(t - 1)^2} < 0$, $\forall t \in (1; \sqrt[3]{4})$. Bảng biến thiên của hàm số $f(t)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-dao-ham-3.svg' | relative_url }}" alt="Bảng biến thiên Bài toán 3">
</figure>

Từ bảng biến thiên suy ra $f(t) \ge \dfrac{\sqrt[3]{4} + 2}{\sqrt[3]{4} - 1} > 6$, $\forall t \in (1; \sqrt[3]{4}]$. Từ đó suy ra điều cần phải chứng minh. $\blacksquare$

*Lưu ý.* Bằng phương pháp đã được trình bày ở trên chúng ta chứng minh được BĐT mạnh hơn: $a^2 + b^2 - c^2 \ge k(c - a)(c - b)$ trong đó $k = \dfrac{\sqrt[3]{4} + 2}{\sqrt[3]{4} - 1} > 6$.

---

**Bài toán 4.** *Xét các số thực dương $a, b, c$ thỏa mãn điều kiện $21ab + 2bc + 8ca \le 12$. Tìm giá trị nhỏ nhất của biểu thức $E = \dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c}$.*
*(Đề thi chọn đội tuyển Việt Nam dự thi IMO năm 2000)*

**Lời giải.** Đặt $x = \dfrac{1}{a}$, $y = \dfrac{2}{b}$, $z = \dfrac{3}{c}$. Khi đó $x, y, z$ là các số dương thỏa mãn điều kiện $2xyz \ge 2x + 4y + 7z$ $(1)$ và $E = x + y + z$.

Từ $(1)$ suy ra $z(2xy - 7) \ge 2x + 4y \Rightarrow 2xy > 7$ và $z \ge \dfrac{2x + 4y}{2xy - 7} \Rightarrow x + y + z \ge x + y + \dfrac{2x + 4y}{2xy - 7}$.

Áp dụng BĐT Cauchy ta có

$$x + y + \frac{2x + 4y}{2xy - 7} = x + \frac{11}{2x} + \left(\frac{2xy - 7}{2x}\right) + \frac{2x + \dfrac{14}{x}}{2xy - 7} \ge x + \frac{11}{2x} + 2\sqrt{1 + \frac{7}{x^2}}.$$

Xét hàm số $f(x) = x + \dfrac{11}{2x} + 2\sqrt{1 + \dfrac{7}{x^2}}$ ($x > 0$). Ta có

$$f'(x) = 1 - \frac{11}{2x^2} - \frac{14}{x^2\sqrt{x^2 + 7}}, \quad f'(x) = 0 \Leftrightarrow x = 3.$$

Bảng biến thiên của hàm số $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-dao-ham-4.svg' | relative_url }}" alt="Bảng biến thiên Bài toán 4">
</figure>

Từ bảng biến thiên ta thấy $E \ge \dfrac{15}{2}$. Đẳng thức xảy ra khi và chỉ khi $x = 3$, $y = \dfrac{5}{2}$, $z = 2 \Leftrightarrow a = \dfrac{1}{3}$, $b = \dfrac{4}{5}$, $c = \dfrac{3}{2}$. Vậy giá trị nhỏ nhất của $E$ là $\dfrac{15}{2}$. $\blacksquare$

---

**Bài toán 5.** *Cho tam giác $ABC$ với độ dài ba cạnh là $a, b, c$. Chứng minh rằng*

$$2\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge \frac{b}{a} + \frac{c}{b} + \frac{a}{c} + 3.$$

**Lời giải.** Không mất tính tổng quát, giả sử $a \le \min\{b, c\}$. Đặt $d = \min\{b, c\}$. Xét hàm số

$$f(x) = 2\left(\frac{x}{b} + \frac{b}{c} + \frac{c}{x}\right) - \left(\frac{b}{x} + \frac{c}{b} + \frac{x}{c}\right) \quad (0 < x \le d).$$

Ta có

$$f'(x) = \frac{2}{b} - \frac{2c}{x^2} + \frac{b}{x^2} - \frac{1}{c} = \frac{(2c - b)(x^2 - bc)}{x^2 bc}.$$

Ta có $a \le d \Rightarrow a \le c \Rightarrow 2c \ge a + c > b \Rightarrow 2c - b > 0 \Rightarrow f'(x) < 0$, $\forall x \in (0; d)$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-dao-ham-5.svg' | relative_url }}" alt="Bảng biến thiên Bài toán 5">
</figure>

Từ bảng biến thiên suy ra $f(a) \ge f(d)$.
- *Trường hợp 1.* $b \le c$ thì $d = b \Rightarrow f(d) = f(b)$. Mặt khác $f(b) = 1 + \dfrac{b}{c} + \dfrac{c}{b} \ge 3 \Rightarrow f(a) \ge 3$. Suy ra $2\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) \ge \left(\dfrac{b}{a} + \dfrac{c}{b} + \dfrac{a}{c}\right) + 3$.
- *Trường hợp 2.* $b > c$ thì $d = c \Rightarrow f(d) = f(c)$. Mặt khác $f(c) = 1 + \dfrac{b}{c} + \dfrac{c}{b} \ge 3$ suy ra $2\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) \ge \left(\dfrac{b}{a} + \dfrac{c}{b} + \dfrac{a}{c}\right) + 3$. $\blacksquare$

---

### Bài tập dành cho bạn đọc

**1.** Cho tam giác $ABC$. Chứng minh rằng

$$\sin\frac{3A}{2} + \sin\frac{3B}{2} + \sin\frac{3C}{2} \le \cos\frac{A - B}{2} + \cos\frac{B - C}{2} + \cos\frac{C - A}{2}.$$

*(Đề thi chọn đội tuyển Mỹ tham dự IMO năm 2002)*

**2.** Cho bốn số thực dương $a, b, c, d$. Chứng minh rằng

$$a^4 + b^4 + c^4 + d^4 + 2abcd \ge a^2 b^2 + a^2 c^2 + a^2 d^2 + b^2 c^2 + b^2 d^2 + c^2 d^2.$$

**3.** Cho bốn số thực dương $a, b, c, d \in [1; 2]$. Chứng minh rằng

$$\frac{a + b}{b + c} + \frac{c + d}{d + a} \le 4\left(\frac{a + c}{b + d}\right).$$

**4.** Cho số thực dương $a$. Xét các số thực $k$ sao cho bất đẳng thức $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{a}{x + y} \ge \dfrac{k}{\sqrt{xy}}$ đúng với mọi cặp số thực dương $(x; y)$. Tìm giá trị lớn nhất của $k$.

**5.** Cho ba số thực dương $a, b, c$. Chứng minh rằng

$$a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a).$$

*(Bất đẳng thức Schur)*
