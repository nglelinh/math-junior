---
layout: thtt_article
title: "Tư tưởng giảm biến trong giải toán bất đẳng thức"
slug: "09-tu-tuong-giam-bien-trong-giai-toan-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Quốc Luật (GV THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh)"
issue: 562
month: 4
year: 2024
magazine_pages: "34–43"
pages: "34–43"
lang: vi
permalink: /thtt/562/09-tu-tuong-giam-bien-trong-giai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bất đẳng thức càng ít biến thì càng dễ chứng minh (với trường hợp 1 biến ta có công cụ đạo hàm hoặc biến đổi tương đương). Bài viết trình bày tư tưởng **giảm biến** qua các bài toán từ đề thi Đại học (ĐH), THPT Quốc gia (THPTQG), Học sinh giỏi Quốc gia (VMO) và Chọn Đội tuyển dự IMO (VN TST, China TST).

---

**Bài 1 (THPTQG 2015).** *Cho các số thực $a, b, c \in [1; 3]$ thỏa mãn $a + b + c = 6$. Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{a^2b^2 + b^2c^2 + c^2a^2 + 12abc + 72}{ab + bc + ca} - \frac{abc}{2}.$$

**Lời giải.** Đặt $a = 1+x$, $b = 1+y$, $c = 1+z$ thì $0 \le x, y, z \le 2$ và $x + y + z = 3$. Đặt $t = xy + yz + zx$, ta có:
$$ab + bc + ca = t + 9, \qquad abc = xyz + t + 4, \qquad a^2b^2 + b^2c^2 + c^2a^2 = t^2 - 12xyz + 6t + 33.$$
Do vậy:
$$\mathbb{P} = \frac{t^2 + 18t + 153}{t+9} - \frac{xyz + t + 4}{2} \le \frac{t^2 + 18t + 153}{t+9} - \frac{t+4}{2}.$$
Ta có $3t \le (x+y+z)^2 = 9 \Rightarrow t \le 3$. Giả sử $x \ge y \ge z$ thì $0 \le z \le 1$, và từ $(x-2)(y-2) \ge 0$ suy ra:
$$t \ge 2(x+y) - 4 + z(x+y) = (2+z)(3-z) - 4 = 2 + z(1-z) \ge 2.$$
Vậy $t \in [2; 3]$. Xét $h(t) = \dfrac{t^2 + 18t + 153}{t+9} - \dfrac{t+4}{2}$ trên $[2; 3]$ thu được $\max_{[2; 3]} h(t) = \dfrac{160}{11}$. Khi $a=1, b=2, c=3$ thì $\mathbb{P} = \dfrac{160}{11}$. Vậy $\max \mathbb{P} = \dfrac{160}{11}$.

---

**Bài 2 (ĐH A, A1 – 2014).** *Cho các số thực không âm $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 2$. Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{x^2}{x^2 + yz + x + 1} + \frac{y+z}{x+y+z+1} - \frac{1+yz}{9}.$$

**Lời giải.** Đặt $S = y+z$, $P = yz$ thì $S^2 - 2P = y^2 + z^2 = 2 - x^2$. Ta viết lại:
$$\mathbb{P} = \frac{2x^2}{3x^2 + 2x + S^2} + \frac{S}{S+x+1} - \frac{x^2 + S^2}{18} \le \frac{2x^2}{3x^2 + 2x + S^2} + \frac{S}{S+x+1} - \frac{(x+S)^2}{36}.$$
Đặt $t = S + x \in [\sqrt{2}; \sqrt{6}]$ thì $S = t - x$, suy ra:
$$\mathbb{P} \le \frac{2x^2}{4x^2 + 2(1-t)x + t^2} + \frac{t-x}{t+1} - \frac{t^2}{36} = x \cdot \frac{f(x)}{(t+1)(4x^2 + 2(1-t)x + t^2)} + g(t),$$
với $f(x) = 2x(t+1) - (4x^2 + 2(1-t)x + t^2)$ và $g(t) = \dfrac{t}{t+1} - \dfrac{t^2}{36}$. Ta có $f'(x) = -8x + 4t = 0 \Leftrightarrow x = \dfrac{t}{2}$, nên $f(x) \le f\left(\dfrac{t}{2}\right) = 0$. Do đó $\mathbb{P} \le g(t)$. Lại có $g'(t) = \dfrac{1}{(t+1)^2} - \dfrac{t}{18} \le 0 \Leftrightarrow t \ge 2$, nên $\mathbb{P} \le g(t) \le g(2) = \dfrac{5}{9}$. Khi $x = y = 1, z = 0$ thì $\mathbb{P} = \dfrac{5}{9}$. Vậy $\max \mathbb{P} = \dfrac{5}{9}$.

---

**Bài 3 (ĐH A, A1 – 2013).** *Cho các số thực dương $a, b, c$ thỏa mãn $(a+c)(b+c) = 4c^2$. Tìm giá trị nhỏ nhất của biểu thức*
$$\mathbb{P} = \frac{32a^3}{(b+3c)^3} + \frac{32b^3}{(a+3c)^3} - \frac{\sqrt{a^2+b^2}}{c}.$$

**Lời giải.** Đặt $x = \dfrac{a}{c} > 0$, $y = \dfrac{b}{c} > 0$ ta có $(x+1)(y+1) = 4$ và
$$\mathbb{P} = \frac{32x^3}{(y+3)^3} + \frac{32y^3}{(x+3)^3} - \sqrt{x^2+y^2}.$$
Đặt $S = x+y > 0$, $T = xy > 0$ ($S^2 \ge 4T$) thì $T = 3 - S$ và $S \in [2; 3)$. Khi đó:
$$\mathbb{P} = 32\left[\frac{x^3(x+3)^3 + y^3(y+3)^3}{(x+3)^3(y+3)^3}\right] - \sqrt{x^2+y^2} = 4(S-1)^3 + 24\frac{(S-3)(S-1)}{S+6} - \sqrt{S^2+2S-6}.$$
Xét $f(S) = \mathbb{P}$ trên $[2; 3)$, ta có $f'(S) > 12 - \dfrac{S+1}{\sqrt{S^2+2S-6}} > 0$ với mọi $S \in [2; 3)$. Suy ra $\mathbb{P} \ge f(2) = 1 - \sqrt{2}$, đạt được khi $a = b = c$. Vậy $\min \mathbb{P} = 1 - \sqrt{2}$.

---

**Bài 4 (ĐH A, A1 – 2012).** *Cho các số thực $x, y, z$ thỏa mãn $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức*
$$\mathbb{P} = 3^{\lvert x-y \rvert} + 3^{\lvert y-z \rvert} + 3^{\lvert z-x \rvert} - \sqrt{6x^2 + 6y^2 + 6z^2}.$$

**Lời giải.** Giả sử $x \ge y \ge z$ thì $x \ge 0 \ge z$ và $y = -z - x$. Đặt $-z = t \ge 0$, ta có:
$$\mathbb{P} = 3^{2x-t} + 3^{2t-x} + 3^{x+t} - \sqrt{12(x^2 + t^2 - xt)}.$$
Áp dụng bất đẳng thức $e^u \ge 1 + u$ ($\forall u \in \mathbb{R}$):
$$\mathbb{P} = e^{(2x-t)\ln 3} + e^{(2t-x)\ln 3} + e^{(x+t)\ln 3} - \sqrt{12(x^2+t^2-xt)} \ge 3 + 2\left[(x+t)\ln 3 - \sqrt{3(x^2+t^2-xt)}\right] \ge 3$$
(do $(x+t)^2 - 3(x^2+t^2-xt) = (x-y)(y-z) \ge 0$ và $\ln 3 > 1$). Khi $x = y = z = 0$ thì $\mathbb{P} = 3$. Vậy $\min \mathbb{P} = 3$.

---

**Bài 5 (ĐH A, A1 – 2011).** *Cho $x, y, z \in [1; 4]$ thỏa mãn $x \ge y, x \ge z$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{x}{2x+3y} + \frac{y}{y+z} + \frac{z}{z+x}.$$

**Lời giải.** Xét $f(x) = \dfrac{x}{2x+3y} + \dfrac{y}{y+z} + \dfrac{z}{z+x}$ với $x \in [y; 4]$. Ta có:
$$f'(x) = \frac{3y}{(2x+3y)^2} - \frac{z}{(x+z)^2} \le \frac{3y}{24xy} - \frac{z}{(z+x)^2} = \frac{1}{8x} - \frac{z}{(z+x)^2} = \frac{x^2 - 6xz + z^2}{8x(x+z)^2} < 0$$
(vì $x^2 - 6xz + z^2 = x(x-4z) + z(z-x) - xz < 0$ do $1 \le z \le x \le 4 \le 4z$). Do đó $f(x)$ nghịch biến, suy ra:
$$\frac{6}{5} = f(y) \ge f(x) \ge f(4) = \frac{4}{3y+8} + \frac{y}{y+z} + \frac{z}{z+4}.$$
Xét $g(y) = \dfrac{4}{3y+8} + \dfrac{y}{y+z} + \dfrac{z}{z+4}$ trên $[1; 4]$, ta có $g'(y) = \dfrac{z}{(y+z)^2} - \dfrac{12}{(3y+8)^2} \ge \dfrac{4}{25y} - \dfrac{12}{(3y+8)^2} > 0$, nên $g(y)$ đồng biến:
$$g(y) \ge g(1) = \frac{4}{11} + \frac{1}{z+1} + \frac{z}{z+4} = h(z) \ge h(2) = \frac{34}{33}.$$
Khi $x = 4, y = 1, z = 2$ thì $\mathbb{P} = \dfrac{34}{33}$; khi $x = y$ thì $\mathbb{P} = \dfrac{6}{5}$. Vậy $\min \mathbb{P} = \dfrac{34}{33}$ và $\max \mathbb{P} = \dfrac{6}{5}$.

---

**Bài 6 (VMO 2015).** *Cho các số thực $a, b, c \ge 0$. Chứng minh rằng*
$$3(a^2+b^2+c^2) \ge (a+b+c)(\sqrt{ab}+\sqrt{bc}+\sqrt{ca}) + (a-b)^2 + (b-c)^2 + (c-a)^2 \ge (a+b+c)^2.$$

**Lời giải.** Vế trái hiển nhiên vì $3(a^2+b^2+c^2) = (a+b+c)^2 + (a-b)^2 + (b-c)^2 + (c-a)^2$ và $a+b+c \ge \sqrt{ab}+\sqrt{bc}+\sqrt{ca}$. Ta chỉ cần chứng minh vế phải. Đặt $x=\sqrt{a}, y=\sqrt{b}, z=\sqrt{c} \ge 0$, bất đẳng thức trở thành:
$$x^4 + y^4 + z^4 + (x^2+y^2+z^2)(xy+yz+zx) \ge 4(x^2y^2+y^2z^2+z^2x^2).$$
Nếu $z = 0$ thì bất đẳng thức hiển nhiên đúng. Khi $z > 0$, đặt $m = \dfrac{x}{z}$, $n = \dfrac{y}{z}$ để giảm về 2 biến:
$$m^4 + n^4 + 1 + (m^2+n^2+1)(mn+m+n) \ge 4(m^2n^2+m^2+n^2).$$
Đặt $S = m+n$, $P = mn$ ($0 \le P \le \dfrac{S^2}{4}$) để giảm về 1 biến $P$, bất đẳng thức trở thành $f(P) \le 0$ với
$$f(P) = 4P^2 + (3S^2+2S-9)P - (S-1)^2(S^2+3S+1).$$
Do hệ số của $P^2$ dương và $f(0) = -(S-1)^2(S^2+3S+1) \le 0$, $f\!\left(\dfrac{S^2}{4}\right) = -\dfrac{(S-2)^2(2S+1)}{4} \le 0$ nên $f(P) \le 0$ với mọi $P \in \left[0; \dfrac{S^2}{4}\right]$ (đpcm).

---

**Bài 7 (VMO 2014).** *Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{T} = \frac{x^3y^4z^3}{(x^4+y^4)(xy+z^2)^3} + \frac{y^3z^4x^3}{(y^4+z^4)(yz+x^2)^3} + \frac{z^3x^4y^3}{(z^4+x^4)(zx+y^2)^3}$$
*với $x, y, z$ là các số thực dương.*

**Lời giải.** Dùng AM–GM ở mẫu đưa mỗi số hạng về 2 biến:
$$\mathbb{T} \le \frac{x^3y^4z^3}{(x^4+y^4)(2z\sqrt{xy})^3} + \frac{y^3z^4x^3}{(y^4+z^4)(2x\sqrt{yz})^3} + \frac{z^3x^4y^3}{(z^4+x^4)(2y\sqrt{zx})^3} = \frac{\mathbb{Q}}{8},$$
với $\mathbb{Q} = \dfrac{a^3b^5}{a^8+b^8} + \dfrac{b^3c^5}{b^8+c^8} + \dfrac{c^3a^5}{c^8+a^8}$ ($a=\sqrt{x}, b=\sqrt{y}, c=\sqrt{z} > 0$). Đặt $m = \dfrac{a}{b}, n = \dfrac{b}{c}, p = \dfrac{c}{a} > 0$ ($mnp = 1$), ta cần chứng minh:
$$\mathbb{Q} = \frac{m^3}{m^8+1} + \frac{n^3}{n^8+1} + \frac{p^3}{p^8+1} \le \frac{3}{2}.$$

*Hướng 1.* Giả sử $m \ge n \ge p > 0$. Nếu $m \le 2$, áp dụng bất đẳng thức phụ $\dfrac{x^3}{x^8+1} \le \dfrac{1 - \ln x}{2}$ ($\forall x \in (0; 2]$) ta có ngay đpcm. Nếu $m > 2$ thì $\dfrac{m^3}{m^8+1} < \dfrac{8}{257}$, $p < \dfrac{1}{\sqrt{2}}$ nên $\dfrac{p^3}{p^8+1} < \dfrac{4\sqrt{2}}{17}$, và $\dfrac{n^3}{n^8+1} \le \dfrac{\sqrt[8]{3^3 5^5}}{8}$ ($\forall n > 0$). Cộng lại:
$$\mathbb{Q} < \frac{8}{257} + \frac{4\sqrt{2}}{17} + \frac{\sqrt[8]{3^3 5^5}}{8} < \frac{8}{257} + \frac{4}{17}\cdot\frac{3}{2} + 1 \le \frac{3}{2} \Rightarrow \mathbb{T} \le \frac{3}{16}.$$

*Hướng 2.* Dùng bất đẳng thức Vasc $\dfrac{1}{a^2+a+1} + \dfrac{1}{b^2+b+1} + \dfrac{1}{c^2+c+1} \ge 1$ ($abc=1$) và đánh giá $\dfrac{m^3}{m^8+1} \le \dfrac{3}{4} \cdot \dfrac{m^2+1}{m^4+m^2+1}$ ($\forall m > 0$, tìm được bằng cách chọn $k = -2$ trong $\dfrac{m^{2k}+m^k}{m^{2k}+m^k+1}$). Cộng ba bất đẳng thức tương tự:
$$\mathbb{Q} \le \frac{3}{4}\left(3 - \frac{1}{m^{-4}+m^{-2}+1} - \frac{1}{n^{-4}+n^{-2}+1} - \frac{1}{p^{-4}+p^{-2}+1}\right) \le \frac{3}{2} \Rightarrow \mathbb{T} \le \frac{3}{16}.$$
Khi $x = y = z$ thì $\mathbb{T} = \dfrac{3}{16}$. Vậy $\max \mathbb{T} = \dfrac{3}{16}$.

---

**Bài 8 (VMO 2008).** *Cho $x, y, z$ là các số thực không âm, đôi một khác nhau. Chứng minh rằng*
$$(xy+yz+zx)\left(\frac{1}{(x-y)^2} + \frac{1}{(y-z)^2} + \frac{1}{(z-x)^2}\right) \ge 4.$$

**Lời giải.** Giả sử $x > y > z$, đặt $t = \dfrac{x}{y} > 1$. Ta có:
$$(xy+yz+zx)\left(\frac{1}{(x-y)^2} + \frac{1}{(y-z)^2} + \frac{1}{(z-x)^2}\right) \ge xy\left(\frac{1}{(x-y)^2} + \frac{1}{y^2} + \frac{1}{x^2}\right) = \frac{t}{(t-1)^2} + t + \frac{1}{t} := f(t).$$
Ta có $f'(t) = \dfrac{1-t^2}{(t-1)^4} + \dfrac{t^2-1}{t^2} \ge 0 \Leftrightarrow t \ge \dfrac{3+\sqrt{5}}{2}$, nên $f(t) \ge f\!\left(\dfrac{3+\sqrt{5}}{2}\right) = 4$ (đpcm).

---

**Bài 9.** *Cho các số thực $x, y, z$ thỏa mãn*
$$\begin{cases} (x-1)^3 + (z-3)^3 = (2-y)^3 \\ (x-1)^5 + (y-2)^5 = (3-z)^5. \end{cases}$$
*Chứng minh rằng $(x-1)^{2017} + (y-2)^{2017} + (z-3)^{2017} + (xyz-6)^{2018} \ge 0$.*

**Lời giải.** Nếu $z = 3$ thì $x + y = 3$, bất đẳng thức hiển nhiên đúng. Ngược lại, đặt $a = -\dfrac{x-1}{z-3}$, $b = -\dfrac{y-2}{z-3}$ ta có $a^3 + b^3 = 1$ và $a^5 + b^5 = 1$.

*Cách 1.* Đặt $S = a+b$, $P = ab$ thì $S^2 \ge 4P$ và $P = \dfrac{S^3-1}{3S}$, suy ra $0 < S \le \sqrt[3]{4}$. Từ $a^5 + b^5 = 1$ thu được $(S^2 - 2P) - P^2 S = 1$, thay $P$ vào được:
$$S^6 - 5S^3 + 9S - 5 = 0 \Leftrightarrow (S-1)^3(S^3 + 3S^2 + 6S + 5) = 0 \Leftrightarrow S = 1.$$

*Cách 2.* Từ $a^3 + b^3 = 1 > 0 \Rightarrow a + b > 0$. Nếu $ab > 0$ thì $0 < a, b < 1 \Rightarrow a^5 + b^5 < a^3 + b^3 = 1$ (vô lý). Nếu $ab = 0$ thì $a + b = 1$. Nếu $ab < 0$, giả sử $a > 0 > b$ và đặt $c = -b > 0$ thì $a > c > 0$, $a^3 - c^3 = 1$, $a^5 - c^5 = 1$, suy ra $a > 1$. Nếu $c < 1$ thì $a^5 - c^5 > a^3 - c^3 = 1$ (vô lý); nếu $a > c > 1$ thì $a^5 - c^5 = (a-c)(a^4+c^4+ac(a^2+c^2)+a^2c^2) > (a-c)(a^2+ac+c^2) = 1$ (vô lý).

Vậy $a + b = 1$, suy ra $x + y + z = 6$ và $(x-1)^{2017} + (y-2)^{2017} + (z-3)^{2017} + (xyz-6)^{2018} = (xyz-6)^{2018} \ge 0$ (đpcm).

---

**Bài 10 (VN TST 2015).** *Tìm số nguyên dương $n$ nhỏ nhất sao cho tồn tại $n$ số thực thỏa mãn đồng thời: (i) tổng của $n$ số đó dương; (ii) tổng lập phương của $n$ số đó âm; (iii) tổng lũy thừa bậc 5 của $n$ số đó dương.*

**Lời giải.** Rõ ràng $n = 1, 2$ không thỏa mãn.
- Với $n = 3$: giả sử $a \ge b \ge c$ ($a > 0$). Nếu $b > 0 > c$, đặt $c' = -c > 0$, $x = a/c', y = b/c'$ ta có $x+y > 1, x^3+y^3 < 1, x^5+y^5 > 1$, vô lý vì $0 < x, y < 1 \Rightarrow x^5+y^5 < x^3+y^3 < 1$. Nếu $c < b < 0$, đặt $b' = -b, c' = -c$, $x = b'/a, y = c'/a$ ta có $x+y < 1, x^3+y^3 > 1$, vô lý. Vậy $n = 3$ loại.
- Với $n = 4$: giả sử $a \ge b \ge c \ge d$ ($a > 0$). Tương tự hai trường hợp 3 dương 1 âm và 1 dương 3 âm đều dẫn đến vô lý. Xét trường hợp $a \ge b > 0 > c \ge d$, đặt $c' = -c, d' = -d$, $x = a/d', y = b/d', z = c'/d' \in (0; 1]$ ta có $x+y > z+1$, $x^3+y^3 < z^3+1$, $x^5+y^5 > z^5+1$. Đặt $t = x+y > z+1$, ta có $xy > \dfrac{t^3 - z^3 - 1}{3t} > 0$, nên $x^2+y^2 < \dfrac{t^3 + 2z^3 + 2}{3t}$, suy ra:
$$x^5 + y^5 = (x^3+y^3)(x^2+y^2) - x^2y^2(x+y) < (z^3+1)\frac{t^3+2z^3+2}{3t} - \frac{(t^3-z^3-1)^2}{9t} < 1 + z^5,$$
vì biến đổi tương đương cho $f(t) = t^6 - 5(z^3+1)t^3 + 9(z^5+1)t - 5(z^3+1)^2 > 0$ với $t > z+1$ (chú ý $f(z+1) = 0$, $f'(z+1) = 45z^2(z+1) > 0$, $f''(t) = 30t^4 - 30(z^3+1)t > 0$ do $t^3 > (z+1)^3 > z^3+1$). Mâu thuẫn với $x^5+y^5 > 1+z^5$.
- Với $n = 5$: bộ $(-7; -7; 2; 5; 8)$ thỏa mãn. Vậy giá trị nhỏ nhất là $n = 5$.

---

**Bài 11 (VN TST 2013).** *Tìm hằng số nguyên dương $k$ lớn nhất thỏa mãn*
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{k}{a+b+c+1} \ge 3 + \frac{k}{4}$$
*với mọi $a, b, c > 0$ mà $abc = 1$.*

**Lời giải.** Chọn $b = c = \dfrac{2}{3}, a = \dfrac{9}{4}$ ta được $\dfrac{4}{9} + \dfrac{12k}{55} \ge \dfrac{k}{4} \Leftrightarrow k \le \dfrac{880}{63} < 14 \Rightarrow k \le 13$. Ta chứng minh $k = 13$ đúng:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{13}{a+b+c+1} \ge \frac{25}{4}.$$
Giả sử $a \ge b \ge c$ thì $a \ge 1$. Đặt $S = b+c, P = bc$ thì $S \ge 2\sqrt{P} = \dfrac{2}{\sqrt{a}}$. Xét $f(S) = \dfrac{1}{a} + Sa + \dfrac{13}{a+S+1}$, ta có:
$$f'(S) = a - \frac{13}{(a+S+1)^2} > 0 \quad \left(\text{vì } a(a+S+1)^2 \ge (a\sqrt{a}+2+\sqrt{a})^2 \ge 16 > 13\right).$$
Suy ra $f(S) \ge f\!\left(\dfrac{2}{\sqrt{a}}\right) = h(x)$ với $x = \sqrt{a} \ge 1$. Khảo sát $h(x)$ trên $[1; +\infty)$ được $\min_{[1; +\infty)} h(x) = \dfrac{25}{4}$. Vậy $k = 13$.

---

**Bài 12 (VN TST 2012).** *Cho các số dương $a_1, a_2, \dots, a_{17}$ thỏa mãn $\sum_{i=1}^{17} a_i^2 = 24$ và $\sum_{i=1}^{17} a_i^3 + \sum_{i=1}^{17} a_i < 20\sqrt{6}$. Chứng minh rằng với mọi $1 \le i < j < k \le 17$, $a_i, a_j, a_k$ là độ dài ba cạnh của một tam giác.*

**Lời giải.** Đặt $a_i = \sqrt{24} x_i$ ta có $\sum_{i=1}^{17} x_i^2 = 1$ và $24\sum_{i=1}^{17} x_i^3 + \sum_{i=1}^{17} x_i < 10$. Điều kiện cần và đủ để $a, b, c > 0$ là 3 cạnh một tam giác là $(a^2+b^2+c^2)^2 > 2(a^4+b^4+c^4)$.
Với $x \in (0; 1)$, ta có bất đẳng thức $x^4 \le \dfrac{1}{16}(24x^3 + x) - \dfrac{9}{16}x^2$. Áp dụng cho $x_1, \dots, x_{17}$ rồi cộng lại:
$$\sum_{i=1}^{17} x_i^4 < \frac{10 - 9}{16} = \frac{1}{16} \Rightarrow 16\sum_{i=1}^{17} x_i^4 < \left(\sum_{i=1}^{17} x_i^2\right)^2.$$
Giảm từ 17 biến về 3 biến bất kỳ (chẳng hạn $x_1, x_2, x_3$) bằng bất đẳng thức Cauchy–Schwarz:
$$\left(\sum_{i=1}^{17} x_i^2\right)^2 > 16\sum_{i=1}^{17} x_i^4 = (2 + 14)\sum_{i=1}^{17} x_i^4 \ge \left(\sqrt{2(x_1^4+x_2^4+x_3^4)} + x_4^2 + \dots + x_{17}^2\right)^2,$$
suy ra $(x_1^2 + x_2^2 + x_3^2)^2 > 2(x_1^4 + x_2^4 + x_3^4)$ (đpcm).

---

**Bài 13 (VN TST 2011).** *Cho số nguyên $n \ge 3$ và $n$ số thực $x_1 \ge x_2 \ge \dots \ge x_n$ thỏa mãn $\sum_{i=1}^n x_i = 0$ và $\sum_{i=1}^n x_i^2 = n(n-1)$. Tìm GTLN và GTNN của $\mathbb{S} = x_1 + x_2$.*

**Lời giải.**
- *Tìm GTLN:* Theo bất đẳng thức Bunyakovsky:
$$n(n-1) = \sum_{i=1}^n x_i^2 \ge \frac{(x_1+x_2)^2}{2} + \frac{(x_3+\dots+x_n)^2}{n-2} = \frac{n}{2(n-2)}\mathbb{S}^2 \Rightarrow \mathbb{S} \le \sqrt{2(n-1)(n-2)}.$$
Dấu bằng đạt tại $x_1 = x_2 = \sqrt{\dfrac{(n-1)(n-2)}{2}}$, $x_3 = \dots = x_n = -\sqrt{\dfrac{2(n-1)}{n-2}}$. Vậy $\max \mathbb{S} = \sqrt{2(n-1)(n-2)}$.
- *Tìm GTNN:*
  - Với $n = 3$: khử $c$ ta có $a^2+b^2+ab=3$, $P = ab = \mathbb{S}^2 - 3$. Do $(2a+b)(a+2b) \ge 0 \Leftrightarrow 3\mathbb{S}^2 - 3 \ge 0 \Leftrightarrow \mathbb{S} \ge 1$ (đạt khi $a=2, b=c=-1$). Vậy $\min \mathbb{S} = 1$.
  - Với $n = 4$: khử $d$ được $a^2+b^2+c^2+ab+bc+ca = 6$; tiếp tục khử $c$ suy ra $3\mathbb{S}^2 \ge 2(a^2+2ab+3b^2) \ge 12 \Rightarrow \mathbb{S} \ge 2$ (đạt khi $a=b=c=1, d=-3$).
  - Với $n \ge 5$: khử $x_n$ rồi giảm biến dần bằng đạo hàm $f(x_{n-2}), h(x_{n-3}), \dots$ cho đến khi còn 2 biến $x_1, x_2$, ta cần chứng minh:
  $$\frac{n^2-n-8}{2}x_1^2 + (n^2-5n+8)x_1x_2 - \frac{3n^2-11n+8}{2}x_2^2 \ge 0 \Leftrightarrow (x_1-x_2)\{n(n-4)x_1 + (3n-8)[x_1+(n-1)x_2]\} \ge 0,$$
  hiển nhiên đúng do $x_1 \ge 0$ và $x_1 + (n-1)x_2 \ge 0$. Do đó $\mathbb{S} \ge 2$, đạt tại $x_1 = \dots = x_{n-1} = 1, x_n = 1-n$. Vậy $\min \mathbb{S} = 2$ (với $n \ge 4$).

---

**Bài 14.** *Cho $a, b, c > 0$ thỏa mãn $\min\{a+b; b+c; c+a\} > \sqrt{2}$ và $a^2+b^2+c^2 = 3$. Chứng minh rằng*
$$\frac{a}{(b+c-a)^2} + \frac{b}{(c+a-b)^2} + \frac{c}{(a+b-c)^2} \ge 3(a^3+b^3+c^3-2).$$

**Hướng dẫn giải.** Từ giả thiết, $a^2+b^2 \ge \dfrac{1}{2}(a+b)^2 > 1 \Rightarrow c < \sqrt{2} < a+b$, nên $a, b, c$ là 3 cạnh của một tam giác. Chuẩn hóa $a+b+c = 3$ và dùng bất đẳng thức phụ $\dfrac{1}{a(3-2a)^2} \ge 3a - 2$, ta chứng minh được:
$$\frac{a}{(b+c-a)^2} + \frac{b}{(c+a-b)^2} + \frac{c}{(a+b-c)^2} \ge 27 \cdot \frac{9(a^3+b^3+c^3) - 2(a^2+b^2+c^2)(a+b+c)}{(a+b+c)^4}.$$
Kết hợp với $a+b+c \le 3$ suy ra vế phải $\ge 3(a^3+b^3+c^3-2)$ (đpcm).

---

**Bài 15.** *Tìm số thực dương $k$ lớn nhất sao cho bất đẳng thức sau luôn đúng với mọi $x, y, z > 0$:*
$$\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + 3k \ge (k+1)\frac{x+y+z}{\sqrt[3]{xyz}}.$$

**Lời giải.** Chuẩn hóa $xyz = 1$ rồi đổi biến $(x, y, z) = \left(\dfrac{b}{a}, \dfrac{c}{b}, \dfrac{a}{c}\right)$, bất đẳng thức tương đương với:
$$a^3 + b^3 + c^3 + 3kabc \ge (k+1)(a^2b + b^2c + c^2a).$$
Cho $c \to 0$ được $\dfrac{1+t^3}{t} - 1 \ge k+1$ với mọi $t = \dfrac{b}{a} > 0$, suy ra $k \le M - 1$ với $M = \dfrac{3}{\sqrt[3]{4}} < 3$. Ta chứng minh $a^3+b^3+c^3 - 3abc \ge M(a^2b+b^2c+c^2a - 3abc)$. Giả sử $c = \min\{a, b, c\}$, chuẩn hóa $c = 1$ và đặt $a = 1+x, b = 1+y$ ($x, y \ge 0$), bất đẳng thức trở thành:
$$x^3 + y^3 - Mx^2y + (3-M)(x^2+y^2-xy) \ge 0,$$
luôn đúng. Vậy $k_{\max} = \dfrac{3}{\sqrt[3]{4}} - 1$.

---

**Bài 16.** *Cho $a, b, c > 0$ thỏa mãn $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$. Tìm số nguyên dương $l$ lớn nhất sao cho*
$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge a^{l/2} + b^{l/2} + c^{l/2}.$$

**Lời giải.** Đổi biến để khử căn, ta tìm $l \in \mathbb{Z}^+$ lớn nhất sao cho $\dfrac{1}{a^2b^2} + \dfrac{1}{b^2c^2} + \dfrac{1}{c^2a^2} \ge a^l + b^l + c^l$ với mọi $a, b, c > 0, a+b+c=3$. Cho $a = b = x, c = 3-2x$ và lấy giới hạn khi $x \to 1$ ta được $24 \ge 3l(l-1) \Rightarrow l \le 3$.
Với $l = 3$, ta cần chứng minh $a^2+b^2+c^2 \ge a^2b^2c^2(a^3+b^3+c^3)$. Dùng bổ đề 2 biến: nếu $x, y > 0, x+y=2$ thì $x^2+y^2 \ge x^2y^2(x^3+y^3)$. Giả sử $a \le b \le c$, đặt $t = \dfrac{a+b}{2} \le 1 \le c$. Áp dụng bổ đề cho $x = \dfrac{2a}{a+b}, y = \dfrac{2b}{a+b}$ ta đưa về chứng minh $2t^2(1 - c^2t^5) + c^2 \ge t^4c^5$. Thay $c = 3 - 2t$ thu được:
$$(t-1)^2(8t^7 - 56t^6 + 114t^5 - 76t^4 + 4t^3 + 3t^2 + 2t + 3) \ge 0,$$
hiển nhiên đúng. Vậy $l = 3$.

---

**Bài 17 (China TST 2015).** *Cho $n \ge 2$ và $n$ số thực dương $x_1 \le x_2 \le \dots \le x_n$ sao cho $x_1 \ge \dfrac{x_2}{2} \ge \dots \ge \dfrac{x_n}{n}$. Tìm GTLN và GTNN của*
$$\mathbb{R} = \frac{x_1 + x_2 + \dots + x_n}{n\sqrt[n]{x_1 x_2 \dots x_n}}.$$

**Lời giải.** Theo AM–GM, $\mathbb{R} \ge 1$ nên $\min \mathbb{R} = 1$ (khi $x_1 = \dots = x_n$). Ta dự đoán $\max \mathbb{R} = \dfrac{n+1}{2\sqrt[n]{n!}}$ (khi $x_i/i$ là dãy hằng). Đặt $y_i = \dfrac{x_i}{i}$ thì $y_1 \ge y_2 \ge \dots \ge y_n > 0$ và $y_1 \le 2y_2 \le \dots \le ny_n$. Ta chứng minh quy nạp:
$$y_1 + 2y_2 + \dots + ny_n \le \frac{n(n+1)}{2}\sqrt[n]{y_1 y_2 \dots y_n}. \quad (*)$$
Với $n = 2$, $(*)$ đúng. Giả sử $(*)$ đúng đến $n = k$. Xét hàm
$$f(t) = y_1 + 2y_2 + \dots + ky_k + (k+1)t - \frac{(k+1)(k+2)}{2}\sqrt[k+1]{y_1 y_2 \dots y_k t}$$
trên $\left[\dfrac{\sqrt[k]{k! y_1 \dots y_k}}{k+1}; \sqrt[k]{y_1 \dots y_k}\right]$. Do $f''(t) > 0$, $f(t)$ đạt cực đại tại hai đầu mút. Tại đầu mút phải, $f\!\left(\sqrt[k]{y_1\dots y_k}\right) \le 0$ theo giả thiết quy nạp. Tại đầu mút trái, đặt $u = \sqrt[k+1]{\dfrac{\sqrt[k]{k!}}{k+1}} < 1$, ta cần chứng minh $u + u^2 + \dots + u^k \ge \dfrac{k}{2}$, điều này suy từ AM–GM và bất đẳng thức quy nạp $4^k k! \ge (k+1)^k$ (do $\left(1+\dfrac{1}{k+1}\right)^{k+1} < 4$). Vậy $\max \mathbb{R} = \dfrac{n+1}{2\sqrt[n]{n!}}$.

---

**Bài 18 (China TST 2009).** *Cho số nguyên dương $n \ge 2$. Tìm hằng số $k(n)$ tốt nhất sao cho nếu dãy $(a_n)$ thỏa mãn $0 = a_0 \le a_1 \le \dots \le a_n$ và $a_i \ge \dfrac{a_{i+1}+a_{i-1}}{2}$ ($\forall i \in [1; n-1]$) thì*
$$(a_1 + 2a_2 + \dots + na_n)^2 \ge k(n)(a_1^2 + a_2^2 + \dots + a_n^2).$$

**Lời giải.** Cho $a_i = 1$ ($\forall i$) ta được $k(n) \le \dfrac{n(n+1)^2}{4}$. Ta chứng minh quy nạp:
$$(a_1 + 2a_2 + \dots + na_n)^2 \ge \frac{n(n+1)^2}{4}(a_1^2 + a_2^2 + \dots + a_n^2).$$
Giả sử đúng với $n = k$. Đặt $T = a_1 + 2a_2 + \dots + ka_k$, ta cần chứng minh:
$$(T + (k+1)a_{k+1})^2 \ge \frac{(k+1)(k+2)^2}{4}\left[\frac{4T^2}{k(k+1)^2} + a_{k+1}^2\right] \Leftrightarrow \frac{k^2(k+1)}{2(3k+4)}a_{k+1} \le T \le \frac{k(k+1)}{2}a_{k+1}.$$
Bất đẳng thức vế phải hiển nhiên (do $a_i \le a_{k+1}$), còn vế trái đúng nhờ tính lõm $\dfrac{a_i}{i} \ge \dfrac{a_{k+1}}{k+1}$. Vậy $k(n) = \dfrac{n(n+1)^2}{4}$.

## Bài tập vận dụng

**Bài 1.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a+b+c=0$. Tìm GTLN của $\mathbb{Q} = 24(a^3+b^3+c^3) - (a^2+b^2+c^2)^3$.

**Bài 2.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a+b+c=3$. Tìm GTNN của $\mathbb{Q} = a^2b^2 + b^2c^2 + c^2a^2 - 12abc$.

**Bài 3.** Cho $a, b, c > 0$ thỏa mãn $abc = ab+bc+ca$. Tìm GTNN của
$$\mathbb{Q} = 2(a+b+c) - abc + \frac{(a-b)^2+(b-c)^2+(c-a)^2}{2}.$$

**Bài 4.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a+b+c=0$. Tìm GTLN của:
$$\mathbb{P} = (2a^2+bc)(2b^2+ca)(2c^2+ab), \quad \mathbb{Q} = (a^3+b^3+c^3)\left(\frac{1}{a^3}+\frac{1}{b^3}+\frac{1}{c^3}\right), \quad \mathbb{R} = 4(ab+bc+ca)^3 + 27a^2b^2c^2.$$

**Bài 5.** Cho $a, b, c > 0$ thỏa mãn $a+b+c = \dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}$. Chứng minh rằng
$$\frac{1}{(2a+b+c)^2} + \frac{1}{(2b+c+a)^2} + \frac{1}{(2c+a+b)^2} \le \frac{3}{16}.$$

**Bài 6.** Cho $a, b, c$ là độ dài 3 cạnh tam giác thỏa mãn $a^2+b^2+c^2=3$. Chứng minh rằng
$$\frac{a+b}{\sqrt{a+b-c}} + \frac{b+c}{\sqrt{b+c-a}} + \frac{c+a}{\sqrt{c+a-b}} \ge 6.$$

**Bài 7.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a^2+b^2+c^2 = ab+bc+ca+1$. Tìm GTNN của $\mathbb{Q} = (ab+bc+ca)^2 + 6abc - a^2 - b^2 - c^2$.

**Bài 8.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a+b+c=1$. Tìm GTNN của $\mathbb{Q} = (ab+bc+ca)^2 - 2abc$.

**Bài 9.** Cho $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng
$$\sqrt[3]{\frac{x+y}{2z}} + \sqrt[3]{\frac{y+z}{2x}} + \sqrt[3]{\frac{z+x}{2y}} \le \frac{5(x+y+z)+9}{8}.$$

**Bài 10.** Cho $a, b, c > 0$ thỏa mãn $ab+bc+ca \le 3abc$. Chứng minh rằng
$$\sqrt{\frac{a^2+b^2}{a+b}} + \sqrt{\frac{b^2+c^2}{b+c}} + \sqrt{\frac{c^2+a^2}{c+a}} + 3 \le \sqrt{2}\left(\sqrt{a+b}+\sqrt{b+c}+\sqrt{c+a}\right).$$

**Bài 11.** Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a^4+1} + \dfrac{1}{b^4+1} = \dfrac{c^4}{c^4+1}$. Tìm GTNN của $\mathbb{F} = \dfrac{abc(a+b+c)}{ab+bc+ca}$.
