---
layout: thtt_article
title: "Một tính chất thú vị của tam thức bậc hai và nhị thức bậc nhất"
slug: "04-mot-tinh-chat-thu-vi-cua-tam-thuc-bac-hai-va-nhi-thuc-bac-nhat"
section: "Chuyên đề"
author: "Võ Quốc Bá Cẩn (Hà Nội)"
issue: 444
month: "06"
year: 2014
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/444/04-mot-tinh-chat-thu-vi-cua-tam-thuc-bac-hai-va-nhi-thuc-bac-nhat/
---

Tam thức bậc hai và nhị thức bậc nhất là những kiến thức quen thuộc nhưng nếu vận dụng khéo léo tính chất đạt cực trị tại biên, ta có thể giải quyết nhiều bài bất đẳng thức Olympic Toán Quốc tế một cách gọn gàng.

**Định lý.** *Xét hàm số $f(x) = ax^2 + bx + c$ trên miền $D = [x_1; x_2]$. Đặt $m = \min\{f(x_1), f(x_2)\}$ và $M = \max\{f(x_1), f(x_2)\}$. Khi đó:*

a) *Nếu $a = 0$ thì $m \le f(x) \le M$;*
b) *Nếu $a > 0$ thì $f(x) \le M$;*
c) *Nếu $a < 0$ thì $f(x) \ge m$.*

Nói cách khác: với nhị thức bậc nhất, cả giá trị lớn nhất và nhỏ nhất đều đạt tại hai biên $x_1, x_2$; với tam thức bậc hai có hệ số bậc cao nhất dương ($a > 0$), giá trị lớn nhất đạt tại $x_1$ hoặc $x_2$; ngược lại với $a < 0$, giá trị nhỏ nhất đạt tại $x_1$ hoặc $x_2$.

**Thí dụ 1.** *Cho $a, b, c \in [1, 2]$. Chứng minh rằng $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le 10$.*

**Lời giải.** Quy đồng và khử mẫu, BĐT tương đương $f(a) = (a + b + c)(ab + bc + ca) - 10abc \le 0$. Cố định $b, c$, $f(a)$ là tam thức bậc hai của $a$ có hệ số bậc cao nhất dương nên chỉ cần xét $a \in \{1; 2\}$. Tương tự với $b, c \in \{1; 2\}$. Do tính đối xứng, chỉ cần kiểm tra 4 bộ $(1, 1, 1)$, $(1, 1, 2)$, $(1, 2, 2)$, $(2, 2, 2)$ — cả bốn đều thỏa mãn.

**Thí dụ 2.** *Cho $x_1, x_2, \dots, x_n \in [0, 1]$. Chứng minh rằng*

$$(1 + x_1 + x_2 + \dots + x_n)^2 \ge 4(x_1^2 + x_2^2 + \dots + x_n^2).$$

**Lời giải.** Cố định $x_2, \dots, x_n$, xét $f(x_1) = 4(x_1^2 + \dots + x_n^2) - (x_1 + \dots + x_n + 1)^2$. Đây là tam thức bậc hai theo $x_1$ với hệ số bậc cao nhất bằng $3 > 0$, nên $f(x_1)$ đạt GTLN tại $x_1 = 0$ hoặc $x_1 = 1$. Lập luận tương tự cho các biến còn lại và nhờ tính đối xứng, ta chỉ cần xét $x_1 = \dots = x_k = 1$, $x_{k+1} = \dots = x_n = 0$ ($0 \le k \le n$). Khi đó BĐT trở thành $(k + 1)^2 \ge 4k \Leftrightarrow (k - 1)^2 \ge 0$ (đúng).

**Thí dụ 3 (Toán học &amp; Tuổi trẻ).** *Cho $a, b, c \in [1, 2]$. Chứng minh rằng $a^3 + b^3 + c^3 \le 5abc$.*

**Lời giải.** Giả sử $a \ge b \ge c$, khi đó $2c \ge a \ge b \ge c$, suy ra $a^3 + b^3 + c^3 - 5abc \le 2ca^2 + b^3 + c^3 - 5abc$. Xét $f(a) = 2ca^2 + b^3 + c^3 - 5abc$ trên $[b, 2c]$ (hệ số bậc cao nhất $2c > 0$). Ta có:

- $f(b) = b^2(b - 2c) + c(c^2 - b^2) \le 0$;
- $f(2c) = b^3 + 9c^3 - 10bc^2 = (b - c)(b^2 + bc - 9c^2) \le (b - c)(4c^2 + 2c^2 - 9c^2) = -3c^2(b - c) \le 0$.

Suy ra $f(a) \le 0$ (đpcm).

**Thí dụ 4 (IMO Shortlist 1993).** *Cho $a, b, c, d \ge 0$ có tổng bằng $1$. Chứng minh rằng*

$$abc + bcd + cda + dab \le \frac{1}{27} + \frac{176}{27}abcd.$$

**Lời giải.** Cố định $c, d$ (suy ra $c + d$ và $a + b$ cố định). Đặt $x = ab \in \left[0; \dfrac{(a + b)^2}{4}\right]$, BĐT viết thành nhị thức bậc nhất

$$f(x) = \left(c + d - \frac{176}{27}cd\right)x + cd(a + b) - \frac{1}{27} \le 0.$$

Chỉ cần xét $x = 0$ ($ab = 0$) hoặc $x = \dfrac{(a + b)^2}{4}$ ($a = b$). Tương tự chỉ cần xét $cd = 0$ hoặc $c = d$. Nhờ tính đối xứng có hai trường hợp:

- *Trường hợp 1:* Có một số bằng $0$, giả sử $d = 0$. Ta cần $abc \le \dfrac{1}{27}$, đúng theo AM-GM.
- *Trường hợp 2:* $a = b$ và $c = d$. Khi đó $a + c = \dfrac{1}{2}$, BĐT thành $2ac(a + c) \le \dfrac{1}{27} + \dfrac{176}{27}a^2c^2 \Leftrightarrow (1 - 16ac)(1 - 11ac) \ge 0$, đúng vì $ac \le \left(\dfrac{a + c}{2}\right)^2 = \dfrac{1}{16}$.

**Thí dụ 5 (IMO 1983).** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$a^2b(a - b) + b^2c(b - c) + c^2a(c - a) \ge 0.$$

**Lời giải.** Viết lại thành $a^3b + b^3c + c^3a \ge a^2b^2 + b^2c^2 + c^2a^2$. Chỉ cần xét $a \ge c \ge b$. Theo AM-GM, $a^2 \ge 2ac - c^2$, nên đủ chứng minh

$$f(a) = -(b - c)^2 a^2 + (c - b)ac^2 + b^2c(b - c) \ge 0$$

với $a \in [c; b + c]$. Hệ số bậc cao nhất không dương, ta kiểm tra hai biên: $f(c) = bc(b - c)^2 \ge 0$ và $f(b + c) = b^3(c - b) \ge 0$ (đpcm).

**Thí dụ 6 (Moldova TST 2006).** *Cho $a, b, c$ là ba cạnh của một tam giác. Chứng minh rằng*

$$a^2\left(\frac{b}{c} - 1\right) + b^2\left(\frac{c}{a} - 1\right) + c^2\left(\frac{a}{b} - 1\right) \ge 0.$$

**Lời giải.** Chỉ cần xét $a \ge c \ge b$. Theo AM-GM, $\dfrac{c}{a} \ge 2 - \dfrac{a}{c}$, nên đủ chứng minh

$$f(a) = \left(\frac{b}{c} - 1\right)a^2 + \left(\frac{c^2}{b} - \frac{b^2}{c}\right)a + b^2 - c^2 \ge 0$$

trên $[c; b + c]$. Do $\dfrac{b}{c} - 1 \le 0$, chỉ cần kiểm tra: $f(c) = \dfrac{c(b - c)^2}{b} \ge 0$ và $f(b + c) = \dfrac{(b + c)(b - c)^2}{b} \ge 0$.

**Thí dụ 7 (VMO 2012).** *Cho các cấp số cộng $(a_n), (b_n)$ và số nguyên $m > 2$. Xét $m$ tam thức bậc hai $P_k(x) = x^2 + a_k x + b_k$ ($k = 1, 2, \dots, m$). Chứng minh rằng nếu $P_1(x)$ và $P_m(x)$ đều không có nghiệm thực thì tất cả các đa thức còn lại cũng không có nghiệm thực.*

**Lời giải.** Gọi $d_1, d_2$ là công sai của $(a_n), (b_n)$, ta có $a_k = a_1 + (k - 1)d_1$, $b_k = b_1 + (k - 1)d_2$. Xét $f(k) = a_k^2 - 4b_k = [a_1 + (k - 1)d_1]^2 - 4[b_1 + (k - 1)d_2]$ trên $[1; m]$. Vì $f(k)$ là tam thức bậc hai theo $k$ có hệ số bậc cao nhất $d_1^2 \ge 0$, nên từ $f(1) = a_1^2 - 4b_1 < 0$ và $f(m) = a_m^2 - 4b_m < 0$ suy ra $f(k) < 0$ với mọi $1 \le k \le m$.

**Thí dụ 8 (VMO 1996).** *Cho $a, b, c \ge 0$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh rằng $a + b + c \ge ab + bc + ca$.*

**Lời giải.** Từ giả thiết, $ab + bc + ca = 4 - abc$ và $c = \dfrac{4 - ab}{a + b + ab}$. BĐT tương đương $a + b + \dfrac{(ab + 1)(4 - ab)}{a + b + ab} \ge 4$.

Đặt $S = a + b$ và $P = ab$, ta có $0 \le P \le \min\left\{4, \dfrac{S^2}{4}\right\}$ và BĐT thành

$$f(P) = (P + 1)(4 - P) + (S - 4)(S + P) \ge 0.$$

Cố định $S$, $f(P)$ là tam thức bậc hai hệ số bậc cao nhất bằng $-1 < 0$. Kiểm tra tại hai biên:

- $f(0) = (S - 2)^2 \ge 0$.
- Nếu $S \ge 4$: $f(4) = (S + 4)(S - 4) \ge 0$.
- Nếu $S \le 4$: $f\left(\dfrac{S^2}{4}\right) = \dfrac{(16 - S^2)(S - 2)^2}{4} \ge 0$.

Bài toán được chứng minh xong.

## Bài tập

1. Cho $a, b, c, d \in [0, 1]$. Chứng minh rằng $a^2(b - d) + b^2(c - a) + c^2(d - b) + d^2(a - c) \le \dfrac{8}{27}$.
2. Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng $3\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} - 1\right) \ge 2\left(\dfrac{b}{a} + \dfrac{c}{b} + \dfrac{a}{c}\right)$.
3. *(AMM)* Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng $3\left(\dfrac{a^2}{b^2} + \dfrac{b^2}{c^2} + \dfrac{c^2}{a^2}\right) \ge (a^2 + b^2 + c^2)\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}\right)$.
4. Cho $a, b, c, d \ge 0$ có tổng bằng $4$. Chứng minh rằng $(1 + 3a)(1 + 3b)(1 + 3c)(1 + 3d) \le 125 + 131abcd$.
5. Cho $a, b, c, d \ge 0$ có tổng bằng $4$. Chứng minh rằng $3(a^2 + b^2 + c^2 + d^2) + 4abcd \ge 16$.
6. Chứng minh rằng với mọi $a, b, c, d \ge 0$: $a^4 + b^4 + c^4 + d^4 + 2abcd \ge a^2b^2 + a^2c^2 + a^2d^2 + b^2c^2 + c^2d^2$.
7. *(Mongolia TST 2008)* Tìm hằng số $k$ lớn nhất để BĐT sau đúng với mọi $x, y, z \ge 0$:
   $$x^3 + y^3 + z^3 + k(xy^2 + yz^2 + zx^2) \ge (k + 1)(x^2y + y^2z + z^2x).$$
8. *(Vietnam TST 2009)* Tìm tất cả các số thực $k$ để BĐT sau đúng với mọi $a, b, c > 0$:
   $$\left(\frac{a}{b + c} + k\right)\left(\frac{b}{c + a} + k\right)\left(\frac{c}{a + b} + k\right) \ge \left(\frac{1}{2} + k\right)^3.$$
