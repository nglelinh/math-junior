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
lang: vi
permalink: /thtt/562/09-tu-tuong-giam-bien-trong-giai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-ppgiaitoan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bất đẳng thức là một dạng toán phổ biến và hấp dẫn bởi sự đơn giản, đẹp đẽ về hình thức cũng như bởi sự ngắn gọn bất ngờ trong lời giải. Vì vậy đây là một dạng toán nhận được sự quan tâm lớn của nhiều giáo viên và học sinh yêu toán. Trong các đề thi học sinh giỏi ở Việt Nam cũng như khu vực, quốc tế các bài toán bất đẳng thức thường xuyên xuất hiện. Trong bài viết này, tác giả xin trao đổi về một tư tưởng mà trong quá trình làm toán và dạy toán tác giả thường sử dụng, đó là tư tưởng giảm biến. Nhìn chung, bất đẳng thức càng ít biến thì càng dễ chứng minh (trường hợp $1$ biến thì có công cụ đạo hàm hoặc biến đổi tương đương), vì vậy trong quá trình tìm lời giải, nếu ta cố gắng "giảm biến" được để đưa bất đẳng thức cần chứng minh về ít biến hơn thì lời giải sẽ dễ dàng được tìm ra hơn. Chúng ta hãy bắt đầu từ các bài toán trong Kỳ thi Đại học (ĐH), Kỳ thi Trung học phổ thông Quốc gia (THPTQG) sau đó là các bài toán trong Kỳ thi Học sinh giỏi Quốc gia (VMO), Kỳ thi Chọn Đội tuyển Việt Nam dự thi Olympic Quốc tế (VN TST).

### Bài 1 (THPTQG, 2015)

*Cho các số thực $a, b, c \in [1; 3]$ thỏa mãn điều kiện $a + b + c = 6$. Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{a^2b^2 + b^2c^2 + c^2a^2 + 12abc + 72}{ab + bc + ca} - \frac{abc}{2}.$$

**Lời giải.** Đặt $a = 1 + x;\; b = 1 + y;\; c = 1 + z$ ta có: $0 \le x, y, z \le 2$ và $x + y + z = 3$.
Ta có:
$$\begin{aligned}
ab + bc + ca &= xy + yz + zx + 9 = t + 9; \\
abc &= xyz + xy + yz + zx + 4 = xyz + t + 4; \\
a^2b^2 + b^2c^2 + c^2a^2 &= t^2 - 12xyz + 6t + 33
\end{aligned}$$
với $t = xy + yz + zx$. Do vậy:
$$\mathbb{P} = \frac{t^2 + 18t + 153}{t + 9} - \frac{xyz + t + 4}{2} \le \frac{t^2 + 18t + 153}{t + 9} - \frac{t + 4}{2}.$$
Chú ý rằng $3t \le (x + y + z)^2 = 9 \Rightarrow t \le 3$.
Giả sử $x \ge y \ge z$ thì $0 \le z \le 1$. Khi đó:
$$t \ge 2(x + y) - 4 + z(x + y) = (2 + z)(3 - z) - 4 = 2 + z(1 - z) \ge 2 \quad (\text{do } (x - 2)(y - 2) \ge 0).$$
Do vậy $t \in [2; 3]$. Xét $h(t) = \dfrac{t^2 + 18t + 153}{t + 9} - \dfrac{t + 4}{2}$ trên $[2; 3]$ được $\max_{[2; 3]} h(t) = \dfrac{160}{11}$. Suy ra $\mathbb{P} \le \dfrac{160}{11}$.
Khi $a = 1,\; b = 2,\; c = 3$ thì $\mathbb{P} = \dfrac{160}{11}$. Vậy $\max \mathbb{P} = \dfrac{160}{11}$.

### Bài 2 (ĐH A, A1, 2014)

*Cho các số thực không âm $x, y, z$ thỏa mãn điều kiện $x^2 + y^2 + z^2 = 2$. Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{x^2}{x^2 + yz + x + 1} + \frac{y + z}{x + y + z + 1} - \frac{1 + yz}{9}.$$

**Lời giải.** Đặt $S = y + z;\; P = yz$ thì $S^2 - 2P = y^2 + z^2 = 2 - x^2$.
Ta viết lại biểu thức thành:
$$\mathbb{P} = \frac{2x^2}{3x^2 + 2x + S^2} + \frac{S}{S + x + 1} - \frac{x^2 + S^2}{18}.$$
Do đó: $\mathbb{P} \le \dfrac{2x^2}{3x^2 + 2x + S^2} + \dfrac{S}{S + x + 1} - \dfrac{(x + S)^2}{36}$.
Đặt $t = S + x$ thì $S = t - x$ và $t \in [\sqrt{2}; \sqrt{6}]$. Ta có:
$$\mathbb{P} \le \frac{2x^2}{3x^2 + 2x + (t - x)^2} + \frac{t - x}{t + 1} - \frac{t^2}{36}.$$
Suy ra:
$$\mathbb{P} \le \frac{2x^2}{4x^2 + 2(1 - t)x + t^2} + \frac{t - x}{t + 1} - \frac{t^2}{36} = x \cdot \frac{f(x)}{(t + 1)\left(4x^2 + 2(1 - t)x + t^2\right)} + g(t)$$
với $f(x) = 2x(t + 1) - \left(4x^2 + 2(1 - t)x + t^2\right)$ và $g(t) = \dfrac{t}{t + 1} - \dfrac{t^2}{36}$.
Ta có $f'(x) = -8x + 4t = 0 \Leftrightarrow x = \dfrac{t}{2}$. Khi đó $f(x) \le f\left(\dfrac{t}{2}\right) = 0$. Do đó $\mathbb{P} \le g(t)$.
Ta lại có $g'(t) = \dfrac{1}{(t + 1)^2} - \dfrac{t}{18} \le 0 \Leftrightarrow t \ge 2$.
Do vậy $\mathbb{P} \le g(t) \le g(2) = \dfrac{5}{9}$. Khi $x = y = 1;\; z = 0$ thì $\mathbb{P} = \dfrac{5}{9}$. Vậy $\max \mathbb{P} = \dfrac{5}{9}$.

### Bài 3 (ĐH A, A1, 2013)

*Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $(a + c)(b + c) = 4c^2$. Tìm giá trị nhỏ nhất của biểu thức*
$$\mathbb{P} = \frac{32a^3}{(b + 3c)^3} + \frac{32b^3}{(a + 3c)^3} - \frac{\sqrt{a^2 + b^2}}{c}.$$

**Lời giải.** Đặt $x = \dfrac{a}{c} > 0,\; y = \dfrac{b}{c} > 0$ ta có:
$$(x + 1)(y + 1) = 4 \quad \text{và} \quad \mathbb{P} = \frac{32x^3}{(y + 3)^3} + \frac{32y^3}{(x + 3)^3} - \sqrt{x^2 + y^2}.$$
Đặt $S = x + y > 0;\; T = xy > 0$ ($S^2 \ge 4T$) ta có $T = 3 - S$. Do $0 < 4T \le S^2$ nên $S \in [2; 3)$. Khi đó:
$$\mathbb{P} = 32\left[\frac{x^3(x + 3)^3 + y^3(y + 3)^3}{(x + 3)^3(y + 3)^3}\right] - \sqrt{x^2 + y^2} = 4(S - 1)^3 + 24\frac{(S - 3)(S - 1)}{S + 6} - \sqrt{S^2 + 2S - 6}.$$
Xét hàm số $\mathbb{P} = f(S)$ trên $[2; 3)$. Ta có:
$$f'(S) > 12 - \frac{S + 1}{\sqrt{S^2 + 2S - 6}} > 0;\; \forall S \in [2; 3).$$
Do đó $\mathbb{P} = f(S) \ge f(2) = 1 - \sqrt{2}$. Khi $a = b = c$ thì $\mathbb{P} = 1 - \sqrt{2}$. Vậy giá trị nhỏ nhất của $\mathbb{P}$ là $1 - \sqrt{2}$.

### Bài 4 (ĐH A, A1, 2012)

*Cho các số thực $x, y, z$ thỏa mãn điều kiện $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức*
$$\mathbb{P} = 3^{|x - y|} + 3^{|y - z|} + 3^{|z - x|} - \sqrt{6x^2 + 6y^2 + 6z^2}.$$

**Lời giải.** Giả sử $x \ge y \ge z$. Khi đó $x \ge 0 \ge z$ và $y = -z - x$. Ta có:
$$\mathbb{P} = 3^{2x + z} + 3^{-2z - x} + 3^{x - z} - \sqrt{12(x^2 + z^2 + xz)}$$
với $x \ge 0 \ge z$. Đặt $-z = t \ge 0$, ta có:
$$\mathbb{P} = 3^{2x - t} + 3^{2t - x} + 3^{x + t} - \sqrt{12(x^2 + t^2 - xt)}$$
với $x, t \ge 0$. Áp dụng bất đẳng thức quen thuộc $e^u \ge 1 + u,\; \forall u \ge 0$ ta có:
$$\mathbb{P} = e^{(2x - t)\ln 3} + e^{(2t - x)\ln 3} + e^{(x + t)\ln 3} - \sqrt{12(x^2 + t^2 - xt)} \ge 3 + 2\left[(x + t)\ln 3 - \sqrt{3(x^2 + t^2 - xt)}\right] \ge 3$$
(do $(x + t)^2 - 3(x^2 + t^2 - xt) = (x - y)(y - z) \ge 0$).
Khi $x = y = z = 0$ thì $\mathbb{P} = 3$. Vậy $\min \mathbb{P} = 3$.

### Bài 5 (ĐH A, A1, 2011)

*Cho $x, y, z$ là các số thực thuộc đoạn $[1, 4]$ và $x \ge y,\; x \ge z$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức*
$$\mathbb{P} = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x}.$$

**Lời giải.** Xét hàm số $f(x) = \dfrac{x}{2x + 3y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$ với $x \in [y, 4]$.
Ta có:
$$f'(x) = \frac{3y}{(2x + 3y)^2} - \frac{z}{(x + z)^2} \le \frac{3y}{24xy} - \frac{z}{(z + x)^2} = \frac{1}{8x} - \frac{z}{(z + x)^2} = \frac{x^2 - 6xz + z^2}{8x(x + z)^2} < 0$$
(vì $x^2 - 6xz + z^2 = x(x - 4z) + z(z - x) - xz < 0$, do $1 \le z \le x \le 4 \le 4z$).
Do đó hàm số $f(x)$ nghịch biến, và ta suy ra:
$$\frac{6}{5} = f(y) \ge f(x) \ge f(4) = \frac{4}{3y + 8} + \frac{y}{y + z} + \frac{z}{z + 4}.$$
Xét hàm số $g(y) = \dfrac{4}{3y + 8} + \dfrac{y}{y + z} + \dfrac{z}{z + 4}$ với $y \in [1, 4]$, ta có:
$$g'(y) = \frac{z}{(y + z)^2} - \frac{12}{(3y + 8)^2} \ge \frac{4}{25y} - \frac{12}{(3y + 8)^2} > 0.$$
Vậy $g(y)$ đồng biến, suy ra:
$$g(y) \ge g(1) = \frac{4}{11} + \frac{1}{z + 1} + \frac{z}{z + 4} = h(z) \ge h(2) = \frac{34}{33}$$
với $z \in [1, 4]$.
Khi $x = 4,\; y = 1$ và $z = 2$ thì $P = \dfrac{34}{33}$ và khi $x = y = z$ thì $P = \dfrac{6}{5}$. Vậy $\min P = \dfrac{34}{33}$ và $\max P = \dfrac{6}{5}$.

### Bài 6 (VMO 2015)

*Cho các số thực $a, b, c \ge 0$. Chứng minh rằng*
$$3(a^2 + b^2 + c^2) \ge (a + b + c)(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) + (a - b)^2 + (b - c)^2 + (c - a)^2 \ge (a + b + c)^2.$$

**Lời giải.** Trước hết chú ý rằng
$$3(a^2 + b^2 + c^2) = (a + b + c)^2 + (a - b)^2 + (b - c)^2 + (c - a)^2 \ge (a + b + c)(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) + (a - b)^2 + (b - c)^2 + (c - a)^2.$$
Do vậy ta chỉ cần chứng minh
$$(a + b + c)(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) + (a - b)^2 + (b - c)^2 + (c - a)^2 \ge (a + b + c)^2.$$
Đặt $x = \sqrt{a};\; y = \sqrt{b};\; z = \sqrt{c}$ thì $x, y, z \ge 0$ và ta cần chứng minh
$$x^4 + y^4 + z^4 + (x^2 + y^2 + z^2)(xy + yz + zx) \ge 4(x^2y^2 + y^2z^2 + z^2x^2).$$
Đây là một bất đẳng thức $3$ biến, ta sẽ giảm về $2$ biến. Nếu $z = 0$ thì bất đẳng thức trên hiển nhiên đúng.
Khi $z > 0$, đặt $m = \dfrac{x}{z};\; n = \dfrac{y}{z}$ thì bất đẳng thức cần chứng minh trở thành:
$$m^4 + n^4 + 1 + (m^2 + n^2 + 1)(mn + m + n) \ge 4(m^2n^2 + m^2 + n^2).$$
Đây là một bất đẳng thức $2$ biến, ta sẽ giảm về $1$ biến. Đặt $S = m + n;\; P = mn$ thì $0 \le P \le \dfrac{S^2}{4}$ và bất đẳng thức cần chứng minh trở thành $f(P) \le 0$, với
$$f(P) = 4P^2 + (3S^2 + 2S - 9)P - (S - 1)^2(S^2 + 3S + 1).$$
Ta có $f(P)$ là một hàm số bậc hai theo biến $P$ có hệ số của $P^2$ dương và
$$f(0) = -(S - 1)^2(S^2 + 3S + 1) \le 0;\quad f\left(\frac{S^2}{4}\right) = -\frac{(S - 2)^2(2S + 1)}{4} \le 0$$
nên $f(P) \le 0;\; \forall P \in \left[0; \dfrac{S^2}{4}\right]$. Bất đẳng thức đã cho được chứng minh.

### Bài 7 (VMO 2014)

*Tìm giá trị lớn nhất của biểu thức*
$$\mathbb{T} = \frac{x^3y^4z^3}{(x^4 + y^4)(xy + z^2)^3} + \frac{y^3z^4x^3}{(y^4 + z^4)(yz + x^2)^3} + \frac{z^3x^4y^3}{(z^4 + x^4)(zx + y^2)^3}$$
*với $x, y, z$ là các số thực dương.*

**Lời giải.** Mỗi số hạng trong $\mathbb{T}$ gồm $3$ biến. Ta sẽ thực hiện đánh giá để đưa chúng về $2$ biến. Thật vậy:
$$\mathbb{T} \le \frac{x^3y^4z^3}{(x^4 + y^4)(2z\sqrt{xy})^3} + \frac{y^3z^4x^3}{(y^4 + z^4)(2x\sqrt{yz})^3} + \frac{z^3x^4y^3}{(z^4 + x^4)(2y\sqrt{zx})^3} = \frac{\mathbb{Q}}{8}$$
với $\mathbb{Q} = \dfrac{a^3b^5}{a^8 + b^8} + \dfrac{b^3c^5}{b^8 + c^8} + \dfrac{c^3a^5}{c^8 + a^8}$ trong đó $a = \sqrt{x} > 0;\; b = \sqrt{y} > 0;\; c = \sqrt{z} > 0$.
Mỗi hạng tử trong $\mathbb{Q}$ chứa $2$ biến, ta sẽ giảm về $1$ biến. Thật vậy, đặt $m = \dfrac{a}{b};\; n = \dfrac{b}{c};\; p = \dfrac{c}{a}$ thì $m, n, p > 0;\; mnp = 1$ và cần chứng minh:
$$\mathbb{Q} = \frac{m^3}{m^8 + 1} + \frac{n^3}{n^8 + 1} + \frac{p^3}{p^8 + 1} \le \frac{3}{2}.$$

**Hướng 1.** Giả sử $m \ge n \ge p > 0$. Nếu $m \le 2$, áp dụng BĐT phụ $\dfrac{x^3}{x^8 + 1} \le \dfrac{1 - \ln x}{2};\; \forall x \in (0; 2]$ ta có ngay đpcm. Ngược lại nếu $m > 2$, thì $\dfrac{m^3}{m^8 + 1} < \dfrac{8}{257};\; \forall m > 2$. Lại có $p < \dfrac{1}{\sqrt{2}}$ nên $\dfrac{p^3}{p^8 + 1} < \dfrac{4\sqrt{2}}{17}$. Mặt khác $\dfrac{n^3}{n^8 + 1} \le \dfrac{\sqrt[8]{3^3 5^5}}{8};\; \forall n > 0$. Cộng lại ta được:
$$\mathbb{Q} < \frac{8}{257} + \frac{4\sqrt{2}}{17} + \frac{\sqrt[8]{3^3 5^5}}{8} < \frac{8}{257} + \frac{4}{17} \cdot \frac{3}{2} + 1 \le \frac{3}{2}.$$
Do vậy $\mathbb{T} \le \dfrac{3}{16}$.

**Hướng 2.** Ta đã biết với $a, b, c > 0;\; abc = 1$ thì luôn có $\dfrac{1}{a^2 + a + 1} + \dfrac{1}{b^2 + b + 1} + \dfrac{1}{c^2 + c + 1} \ge 1$ (bất đẳng thức Vasc quen thuộc). Do vậy ta cần đánh giá:
$$\frac{m^3}{m^8 + 1} \le \frac{3}{4} \cdot \frac{m^{2k} + m^k}{m^{2k} + m^k + 1};\; \forall m > 0.$$
Lấy đạo hàm $2$ vế rồi thay $x = 1$ vào ta được $k = -2$. Khi đó bất đẳng thức đúng là:
$$\frac{m^3}{m^8 + 1} \le \frac{3}{4} \cdot \frac{m^2 + 1}{m^4 + m^2 + 1};\; \forall m > 0.$$
Cộng các bất đẳng thức tương tự ta được:
$$\mathbb{Q} \le \frac{3}{4}\left(3 - \frac{1}{m^{-4} + m^{-2} + 1} - \frac{1}{n^{-4} + n^{-2} + 1} - \frac{1}{p^{-4} + p^{-2} + 1}\right) \le \frac{3}{2}$$
do $m^{-2} \cdot n^{-2} \cdot p^{-2} = 1$. Vậy $\mathbb{T} \le \dfrac{3}{16}$. Khi $x = y = z$ thì $\mathbb{T} = \dfrac{3}{16}$. Do đó $\max \mathbb{T} = \dfrac{3}{16}$.

### Bài 8 (VMO 2008)

*Cho $x, y, z$ là các số thực không âm, đôi một khác nhau. Chứng minh rằng*
$$(xy + yz + zx)\left(\frac{1}{(x - y)^2} + \frac{1}{(y - z)^2} + \frac{1}{(z - x)^2}\right) \ge 4.$$

**Lời giải.** Giả sử $x > y > z;\; t = \dfrac{x}{y} > 1$. Ta có:
$$(xy + yz + zx)\left(\frac{1}{(x - y)^2} + \frac{1}{(y - z)^2} + \frac{1}{(z - x)^2}\right) \ge xy\left(\frac{1}{(x - y)^2} + \frac{1}{y^2} + \frac{1}{x^2}\right) = \frac{t}{(t - 1)^2} + t + \frac{1}{t} := f(t).$$
Ta có $f'(t) = \dfrac{1 - t^2}{(t - 1)^4} + \dfrac{t^2 - 1}{t^2} \ge 0 \Leftrightarrow t \ge \dfrac{3 + \sqrt{5}}{2}$. Do đó $f(t) \ge f\left(\dfrac{3 + \sqrt{5}}{2}\right) = 4$. Suy ra đpcm.

### Bài 9

*Cho các số thực $x, y, z$ thỏa mãn điều kiện*
$$\begin{cases} (x - 1)^3 + (z - 3)^3 = (2 - y)^3 \\ (x - 1)^5 + (y - 2)^5 = (3 - z)^5. \end{cases}$$
*Chứng minh rằng*
$$(x - 1)^{2017} + (y - 2)^{2017} + (z - 3)^{2017} + (xyz - 6)^{2018} \ge 0.$$

**Lời giải.** Bài toán này chứa $3$ biến. Ta sẽ dùng ẩn phụ để đưa về $2$ biến. Thật vậy, nếu $z = 3$ thì $x + y = 3$, khi đó bất đẳng thức cần chứng minh hiển nhiên đúng. Ngược lại, đặt $a = -\dfrac{x - 1}{z - 3};\; b = -\dfrac{y - 2}{z - 3}$ ta có $\begin{cases} a^3 + b^3 = 1 \\ a^5 + b^5 = 1. \end{cases}$

**Cách 1.** Ta sẽ đưa về $1$ biến, đặt $S = a + b;\; P = ab$ thì $S^2 \ge 4P$ và $S^3 - 3SP = 1 \Leftrightarrow P = \dfrac{S^3 - 1}{3S}$. Thay vào ta có $S^2 \ge 4\dfrac{S^3 - 1}{3S} \Leftrightarrow 0 < S \le \sqrt[3]{4}$. Ta lại có $(S^2 - 2P) - P^2S = 1$. Thay $P = \dfrac{S^3 - 1}{3S}$ vào ta được:
$$S^2 - 2\frac{S^3 - 1}{3S} - \frac{(S^3 - 1)^2}{9S} = 1 \Leftrightarrow S^6 - 5S^3 + 9S - 5 = 0 \Leftrightarrow (S - 1)^3(S^3 + 3S^2 + 6S + 5) = 0 \Leftrightarrow S = 1.$$
Suy ra $a + b = 1$.

**Cách 2.** Ta có $1 = a^3 + b^3 > 0 \Rightarrow a + b > 0$. Nếu $ab > 0$ thì $a > 0,\; b > 0$. Khi đó $0 < a^3 < 1 \Leftrightarrow 0 < a < 1$. Do vậy $a^5 + b^5 < a^3 + b^3 = 1$, vô lý.
Nếu $ab = 0$ thì $a + b = 1$.
Nếu $ab < 0$, giả sử $a > 0 > b$ thì đặt $-b = c$ ta có $a > c > 0;\; a^3 - c^3 = 1;\; a^5 - c^5 = 1$. Khi đó $a > 1$.
- Nếu $c < 1$ thì $a^5 - c^5 > a^3 - c^3 = 1$, vô lý.
- Nếu $a > c > 1$ thì $a^5 - c^5 = (a - c)(a^4 + c^4 + ac(a^2 + c^2) + a^2c^2) > (a - c)(a^2 + ac + c^2) = 1$, vô lý.

Suy ra $a + b = 1$. Do vậy $x + y + z = 6$. Từ đó:
$$(x - 1)^{2017} + (y - 2)^{2017} + (z - 3)^{2017} + (xyz - 6)^{2018} = (xyz - 6)^{2018} \ge 0 \quad \text{(đpcm)}.$$

### Bài 10 (VN TST 2015)

*Tìm số nguyên dương $n$ nhỏ nhất sao cho tồn tại $n$ số thực thỏa mãn đồng thời các điều kiện:*
- i) *Tổng của $n$ số đó dương.*
- ii) *Tổng lập phương của $n$ số đó âm.*
- iii) *Tổng lũy thừa bậc $5$ của $n$ số đó dương.*

**Lời giải.** Tư tưởng để giải quyết bài toán này là giảm biến bằng cách chia $2$ loại biến âm dương. Cụ thể, rõ ràng $n = 1,\; n = 2$ không thỏa mãn.

- **Xét $n = 3$.** Giả sử $a + b + c > 0,\; a^3 + b^3 + c^3 < 0,\; a^5 + b^5 + c^5 > 0$ và $a \ge b \ge c$ (hệ quả là $a > 0$).
  - Nếu $b > 0;\; c < 0$ (chú ý nếu $1$ biến bằng không thì quy về $n = 2$, loại) thì đặt $c' = -c > 0$ ta được $x + y > 1,\; x^3 + y^3 < 1,\; x^5 + y^5 > 1$ với $x = \dfrac{a}{c'};\; y = \dfrac{b}{c'}$. Ta có $0 < x, y < 1$ nên $x^5 + y^5 < x^3 + y^3 < 1$, vô lý.
  - Nếu $c < b < 0$ thì đặt $b' = -b,\; c' = -c$ ta được $x + y < 1,\; x^3 + y^3 > 1,\; x^5 + y^5 < 1$ với $x = \dfrac{b'}{a} > 0;\; y = \dfrac{c'}{a} > 0$. Ta có $0 < x, y < 1$ nên $x^3 + y^3 < x + y < 1$, vô lý.
  Tóm lại $n = 3$ không thỏa mãn.

- **Với $n = 4$.** Giả sử $a + b + c + d > 0,\; a^3 + b^3 + c^3 + d^3 < 0,\; a^5 + b^5 + c^5 + d^5 > 0$ và $a \ge b \ge c \ge d$ (hệ quả là $a > 0$).
  - Nếu $b > 0;\; c > 0 > d$ (chú ý nếu $1$ biến bằng không thì quy về $n = 3$, loại) thì đặt $d' = -d > 0$ ta được $x + y + z > 1,\; x^3 + y^3 + z^3 < 1,\; x^5 + y^5 + z^5 > 1$ với $x = \dfrac{a}{d'} \ge y = \dfrac{b}{d'} \ge z = \dfrac{c}{d'} > 0$. Do $0 < x, y, z < 1$ nên $x^5 < x^3,\; y^5 < y^3,\; z^5 < z^3$. Suy ra $x^5 + y^5 + z^5 < x^3 + y^3 + z^3 < 1$, vô lý.
  - Nếu $d < c < b < 0$ thì đặt $b' = -b,\; c' = -c,\; d' = -d$ ta được $x + y + z < 1,\; x^3 + y^3 + z^3 > 1,\; x^5 + y^5 + z^5 < 1$ với $x = \dfrac{b'}{a} > 0;\; y = \dfrac{c'}{a} > 0;\; z = \dfrac{d'}{a} > 0$. Do $0 < x, y, z < 1$ nên $x^3 < x,\; y^3 < y,\; z^3 < z$. Suy ra $x^3 + y^3 + z^3 < x + y + z < 1$, vô lý.
  - Xét trường hợp $a \ge b > 0 > c \ge d$. Đặt $c' = -c,\; d' = -d$ ta có $x + y > z + 1,\; x^3 + y^3 < z^3 + 1,\; x^5 + y^5 > z^5 + 1$ với $x = \dfrac{a}{d'} \ge y = \dfrac{b}{d'} > 0;\; z = \dfrac{c'}{d'} \in (0; 1]$.
    Ta có $xy > \dfrac{t^3 - z^3 - 1}{3t} > 0$ (với $t = x + y > z + 1$) nên $x^2 + y^2 < \dfrac{t^3 + 2z^3 + 2}{3t}$. Khi đó:
    $$x^5 + y^5 = (x^3 + y^3)(x^2 + y^2) - x^2y^2(x + y) < (z^3 + 1)\frac{t^3 + 2z^3 + 2}{3t} - \frac{(t^3 - z^3 - 1)^2}{9t} < 1 + z^5$$
    vì biến đổi tương đương điều này được $t^6 - 5(z^3 + 1)t^3 + 9(z^5 + 1)t - 5(z^3 + 1)^2 > 0 \quad (*)$, vô lý do $x^5 + y^5 > 1 + z^5$.
    Bài toán sẽ được giải quyết nếu chứng minh được $(*)$ với $t > z + 1$. Thật vậy $(*)$ tương đương với $f(t) > 0$ với $f(t) = t^6 - 5(z^3 + 1)t^3 + 9(z^5 + 1)t - 5(z^3 + 1)^2$. Chú ý $f(z + 1) = 0$ và $f'(t) = 6t^5 - 15(z^3 + 1)t^2 + 9(1 + z^5)$ và $f'(z + 1) = 45z^2(z + 1) > 0$. Lại có $f''(t) = 30t^4 - 30(z^3 + 1)t > 0$ do $t^3 > (z + 1)^3 > z^3 + 1$ nên $(*)$ được chứng minh.

- **Khi $n = 5$** ta có bộ $(-7; -7; 2; 5; 8)$ thỏa mãn. Bài toán kết thúc, giá trị $n$ cần tìm là $n = 5$.

### Bài 11 (VN TST 2013)

*Tìm hằng số $k$ nguyên dương lớn nhất thỏa mãn*
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{k}{a + b + c + 1} \ge 3 + \frac{k}{4}$$
*với mọi $a, b, c > 0$ mà $abc = 1$.*

**Lời giải.** Giả sử $k$ là số nguyên dương sao cho bất đẳng thức đúng với mọi $a, b, c$ dương mà $abc = 1$. Lấy $b = c = \dfrac{2}{3},\; a = \dfrac{9}{4}$, thì bất đẳng thức trở thành:
$$\frac{4}{9} + 2 \cdot \frac{3}{2} + \frac{k}{\dfrac{9}{4} + 2 \cdot \dfrac{2}{3} + 1} \ge 3 + \frac{k}{4} \Leftrightarrow \frac{4}{9} + \frac{12k}{55} \ge \frac{k}{4} \Leftrightarrow k \le \frac{880}{63} < 14.$$
Do $k \in \mathbb{Z}^+$ nên $k \le 13$.

Ta sẽ chứng minh rằng với $k = 13$ thì bất đẳng thức đã cho đúng, tức là:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{13}{a + b + c + 1} \ge \frac{25}{4} \quad (1).$$
Giả sử $a \ge b \ge c$ thì $a \ge 1$. Đặt $S = b + c,\; P = bc$ thì $S^2 \ge 4P$ nên $S \ge 2\sqrt{P} = \dfrac{2}{\sqrt{a}}$.
Ta có $\text{VT}(1) = \dfrac{1}{a} + Sa + \dfrac{13}{a + S + 1} := f(S)$.
Ta có $f'(S) = a - \dfrac{13}{(a + S + 1)^2} > 0$ với $S \ge \dfrac{2}{\sqrt{a}}$ do $a(a + S + 1)^2 \ge (a\sqrt{a} + 2 + \sqrt{a})^2 \ge 16 > 13$. Suy ra $f(S) \ge f\left(\dfrac{2}{\sqrt{a}}\right) = h(x)$ với $x = \sqrt{a} \ge 1$. Khảo sát hàm số $h(x)$ trên $[1; +\infty)$ được $\min_{[1; +\infty)} h(x) = \dfrac{25}{4}$. Suy ra $(1)$ đúng. Vậy giá trị $k$ cần tìm là $k = 13$.

### Bài 12 (VN TST 2012)

*Cho các số dương $a_1, a_2, \dots, a_{17}$ thỏa mãn*
$$\sum_{i=1}^{17} a_i^2 = 24;\quad \sum_{i=1}^{17} a_i^3 + \sum_{i=1}^{17} a_i < 20\sqrt{6}.$$
*Chứng minh với mọi $i, j, k$ thỏa mãn $1 \le i < j < k \le 17$ ta luôn có $a_i, a_j, a_k$ là độ dài ba cạnh của $1$ tam giác.*

**Lời giải.** Bài toán này chứa $17$ biến, ta sẽ đưa về $3$ biến tương đương với $3$ cạnh của một tam giác.
Đặt $a_i = \sqrt{24}x_i$ ta có:
$$\sum_{i=1}^{17} x_i^2 = 1;\quad 24\sum_{i=1}^{17} x_i^3 + \sum_{i=1}^{17} x_i < 10.$$
Điều kiện để $3$ số dương $a, b, c$ là $3$ cạnh của một tam giác là giữa chúng có mối liên hệ bất đẳng thức đồng bậc dạng $(a + b - c)(a - b + c)(-a + b + c) > 0$, nhưng để cho gọn và biểu diễn được dưới dạng các biểu thức đối xứng theo $a, b, c$ ta nhân thêm $a + b + c$ và được điều kiện cần và đủ là $(a^2 + b^2 + c^2)^2 > 2(a^4 + b^4 + c^4)$. Như vậy ta cần chặn trên cho tổng các lũy thừa bậc $4$ của các biến, tức là ta cần đánh giá $x^4 \le a(24x^3 + x) + bx^2 + c$ với mọi $0 < x < 1$. Cho $x = 0,\; x = 1$ ta được $c = 0;\; 25a + b = 1$. Do đó ta cần:
$$x^3 \le a(24x^2 + 1) + (1 - 25a)x \Leftrightarrow (1 - x)\left[a(1 - 24x) + x(1 + x)\right] \ge 0 \Leftrightarrow a = \frac{1}{16}.$$
Khi đó $b = -\dfrac{9}{16}$. Tóm lại ta đã có:
$$x^4 \le \frac{1}{16}(24x^3 + x) - \frac{9}{16}x^2;\quad \forall x \in (0; 1).$$
Áp dụng BĐT trên với $x = x_i,\; i = 1, \dots, 17$ ta có:
$$\sum_{i=1}^{17} x_i^4 < \frac{10 - 9}{16} = \frac{1}{16} \quad \text{hay} \quad 16\sum_{i=1}^{17} x_i^4 < \left(\sum_{i=1}^{17} x_i^2\right)^2.$$
Tóm lại ta đã có $1$ hệ thức liên hệ đồng bậc giữa $17$ biến. Ta cần giảm chúng về $3$ biến. Thật vậy, ta có:
$$\left(\sum_{i=1}^{17} x_i^2\right)^2 > 16\sum_{i=1}^{17} x_i^4 \ge \left(\sqrt{2(x_1^4 + x_2^4 + x_3^4)} + x_4^2 + \cdots + x_{17}^2\right)^2$$
$$\Leftrightarrow (x_1^2 + x_2^2 + x_3^2)^2 > 2(x_1^4 + x_2^4 + x_3^4).$$
Đây chính là ràng buộc cần tìm. Bài toán được giải quyết trọn vẹn.

### Bài 13 (VN TST 2011)

*Cho số nguyên $n \ge 3$. Xét $n$ số thực $x_1, x_2, \dots, x_n$ thỏa mãn đồng thời các điều kiện sau:*
- i) $x_1 \ge x_2 \ge x_3 \ge \cdots \ge x_n$
- ii) $x_1 + x_2 + \cdots + x_n = 0$
- iii) $x_1^2 + x_2^2 + \cdots + x_n^2 = n(n - 1)$.

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của tổng $\mathbb{S} = x_1 + x_2$.*

**Lời giải.** Bài toán này chứa $n$ biến, ta sẽ đưa về $2$ biến tương đương với số biến của $\mathbb{S}$. Sử dụng giả thiết và bất đẳng thức Bunyakovsky ta có:
$$n(n - 1) = x_1^2 + x_2^2 + \cdots + x_n^2 \ge \frac{(x_1 + x_2)^2}{2} + \frac{(x_3 + \cdots + x_n)^2}{n - 2} = \frac{n}{2(n - 2)}\mathbb{S}^2$$
$$\Leftrightarrow \mathbb{S} \le \sqrt{2(n - 1)(n - 2)}.$$
Khi $x_1 = x_2 = \sqrt{\dfrac{(n - 1)(n - 2)}{2}};\; x_3 = \cdots = x_n = -\sqrt{\dfrac{2(n - 1)}{n - 2}}$ thì $\mathbb{S} = \sqrt{2(n - 1)(n - 2)}$.
Vậy $\max \mathbb{S} = \sqrt{2(n - 1)(n - 2)}$.

Việc tìm giá trị nhỏ nhất của $\mathbb{S}$ ta cần giải quyết trong trường hợp $n = 3$ để cảm nhận bài toán.
- Khi $n = 3$: $a \ge b \ge c;\; a + b + c = 0;\; a^2 + b^2 + c^2 = 6$ và $\mathbb{S} = a + b$. Khử $c$ để giảm về $2$ biến $a, b$ ta được $a^2 + b^2 + ab = 3$. Đặt $P = ab$ thì $P = \mathbb{S}^2 - 3$. Chú ý $\mathbb{S}^2 \ge 4P = 4(\mathbb{S}^2 - 3) \Leftrightarrow 0 \le \mathbb{S} \le 2$. Ta có $a + 2b \ge a + b + c = 0;\; 2a + b \ge a + b + c = 0$. Do đó:
$$(2a + b)(a + 2b) \ge 0 \Leftrightarrow 2\mathbb{S}^2 + P \ge 0 \Leftrightarrow 3\mathbb{S}^2 - 3 \ge 0 \Leftrightarrow \mathbb{S} \ge 1.$$
Khi $a = 2;\; b = -1;\; c = -1$ thì $\mathbb{S} = 1$. Vậy $\min \mathbb{S} = 1$.

- Với $n = 4$: ta có $a \ge b \ge c \ge -a - b - c;\; a^2 + b^2 + c^2 + ab + bc + ca = 6$ và $\mathbb{S} = a + b$. Khử $c$ được $a \ge b \ge \dfrac{\sqrt{24 - 3(a^2 + b^2) - 2ab} - a - b}{2} \Rightarrow a^2 + 2ab + 3b^2 \ge 6 \Rightarrow 3\mathbb{S}^2 \ge 2(a^2 + 2ab + 3b^2) \ge 12$.
Khi $a = 1;\; b = 1;\; c = 1;\; d = -3$ thì $\mathbb{S} = 2$. Vậy $\min \mathbb{S} = 2$.

- Với $n \ge 5$: ta thử làm tiếp tương tự như trường hợp $n = 4$. Trước hết khử $x_{n-1}$ để đưa về $n - 1$ biến, cụ thể $x_1 \ge x_2 \ge \cdots \ge x_{n-1} \ge -x_1 - x_2 - \cdots - x_{n-1}$ và $x_1^2 + \cdots + x_{n-1}^2 + \sum_{1 \le i < j \le n-1} x_ix_j = \dfrac{n(n - 1)}{2}$. Khi đó ta có:
$$x_{n-1} = \frac{\sqrt{2n(n - 1) - 2\sum_{1 \le i < j \le n-2} x_ix_j - 3\sum_{k=1}^{n-2} x_k^2} - \sum_{i=1}^{n-2} x_i}{2}.$$
Suy ra:
$$\sum_{i=1}^{n-3} x_i + 3x_{n-2} \ge \sqrt{2n(n - 1) - 2\sum_{1 \le i < j \le n-2} x_ix_j - 3\sum_{k=1}^{n-2} x_k^2}$$
$$\Leftrightarrow 4\sum_{k=1}^{n-3} x_k^2 + 12x_{n-2}^2 + 6x_{n-2}\sum_{i=1}^{n-3} x_i + 2\sum_{1 \le i < j \le n-2} x_ix_j + 2\sum_{1 \le i < j \le n-3} x_ix_j \ge 2n(n - 1).$$
Do vậy ta cần chứng minh:
$$\frac{n(n - 1)}{2}(x_1 + x_2)^2 \ge 4\sum_{k=1}^{n-3} x_k^2 + 12x_{n-2}^2 + 8x_{n-2}\sum_{i=1}^{n-3} x_i + 4\sum_{1 \le i < j \le n-3} x_ix_j \ge 2n(n - 1).$$
Chẳng hạn $n = 5$, bất đẳng thức trên có dạng $3(x_1^2 + x_2^2) + 8x_1x_2 \ge 6x_3^2 + 4x_3(x_1 + x_2)$.
Nếu $x_3 \ge 0$ thì kết luận là hiển nhiên, ngược lại do $x_1 + x_2 + 3x_3 \ge 0$ nên $x_1 + x_2 \ge 0$. Ta sẽ giảm biến bằng đạo hàm, thật vậy xét $f(x_3) = 6x_3^2 + 4x_3(x_1 + x_2) - 3(x_1^2 + x_2^2) - 8x_1x_2$ thì $f'(x_3) = 12x_3 + 4(x_1 + x_2) \ge 0$. Do vậy:
$$f(x_3) \le f(x_2) = 6x_2^2 + 4x_2(x_1 + x_2) - 3(x_1^2 + x_2^2) - 8x_1x_2 = (x_2 - x_1)(7x_2 + 3x_1) \le 0$$
vì $3x_1 + 7x_2 \ge \dfrac{5}{4}x_1 + \dfrac{7}{4}(x_1 + 4x_3) \ge 0$. Tóm lại trường hợp $n = 5$ đã xong.

Trở lại trường hợp tổng quát, xét:
$$f(x_{n-2}) = 4\sum_{k=1}^{n-3} x_k^2 + 12x_{n-2}^2 + 8x_{n-2}\sum_{i=1}^{n-3} x_i + 4\sum_{1 \le i < j \le n-3} x_ix_j - \frac{n(n - 1)}{2}(x_1 + x_2)^2.$$
Ta có $f'(x_{n-2}) = 24x_{n-2} + 8\sum_{i=1}^{n-3} x_i \ge 0$ nên:
$$f(x_{n-2}) \le f(x_{n-3}) = 4\sum_{k=1}^{n-4} x_k^2 + 24x_{n-3}^2 + 12x_{n-3}\sum_{i=1}^{n-4} x_i + 4\sum_{1 \le i < j \le n-4} x_ix_j - \frac{n(n - 1)}{2}(x_1 + x_2)^2 = h(x_{n-3}).$$
Chú ý $h'(x_{n-3}) = 48x_{n-3} + 12\sum_{i=1}^{n-4} x_i \ge 0$ nên:
$$h(x_{n-3}) \le h(x_{n-4}) = 4\sum_{k=1}^{n-5} x_k^2 + 40x_{n-4}^2 + 16x_{n-4}\sum_{i=1}^{n-5} x_i + 4\sum_{1 \le i < j \le n-5} x_ix_j - \frac{n(n - 1)}{2}(x_1 + x_2)^2.$$
Công việc cứ tiếp tục như vậy, sau mỗi lần số biến giảm đi một. Cuối cùng ta phải chứng minh một điều khá đơn giản là:
$$\frac{n^2 - n - 8}{2}x_1^2 + (n^2 - 5n + 8)x_1x_2 - \frac{3n^2 - 11n + 8}{2}x_2^2 \ge 0$$
$$\Leftrightarrow (x_1 - x_2)\left[(n^2 - n - 8)x_1 + (3n^2 - 11n + 8)x_2\right] \ge 0$$
$$\Leftrightarrow (x_1 - x_2)\left\{n(n - 4)x_1 + (3n - 8)\left[x_1 + (n - 1)x_2\right]\right\} \ge 0.$$
Điều này hiển nhiên đúng do $x_1 \ge 0$ và $x_1 + (n - 1)x_2 \ge 0$. Suy ra $\mathbb{S} \ge 2$.
Khi $x_1 = \cdots = x_{n-1} = 1,\; x_n = 1 - n$ thì $\mathbb{S} = 2$. Vậy $\min \mathbb{S} = 2$.

### Bài 14

*Cho $a, b, c > 0$ thỏa mãn $\min\{a + b; b + c; c + a\} > \sqrt{2}$ và $a^2 + b^2 + c^2 = 3$. Chứng minh*
$$\frac{a}{(b + c - a)^2} + \frac{b}{(c + a - b)^2} + \frac{c}{(a + b - c)^2} \ge 3(a^3 + b^3 + c^3 - 2).$$

**HD giải.** Từ giả thiết $a^2 + b^2 \ge \dfrac{1}{2}(a + b)^2 > 1$. Do đó $c < \sqrt{2} < a + b$. Tương tự $b + c > a;\; c + a > b$.
Ta chỉ cần chứng minh với $a, b, c$ là độ dài $3$ cạnh của $1$ tam giác thì luôn có:
$$\frac{a}{(b + c - a)^2} + \frac{b}{(c + a - b)^2} + \frac{c}{(a + b - c)^2} \ge 27 \cdot \frac{9(a^3 + b^3 + c^3) - 2(a^2 + b^2 + c^2)(a + b + c)}{(a + b + c)^4} \quad (1).$$
Bởi lẽ, do BĐT $(1)$ đúng nên với giả thiết đã cho, ta có $a + b + c \le 3$, do vậy:
$$27 \cdot \frac{9(a^3 + b^3 + c^3) - 2(a^2 + b^2 + c^2)(a + b + c)}{(a + b + c)^4} \ge 3(a^3 + b^3 + c^3 - 2).$$
Kết hợp $2$ BĐT trên, ta có đpcm.
*Chú ý:* Để chứng minh $(1)$ ta chuẩn hóa $a + b + c = 3$ và sử dụng BĐT phụ $\dfrac{1}{a(3 - 2a)^2} \ge 3a - 2$ sẽ được đpcm.

### Bài 15

*Tìm số thực dương $k$ lớn nhất sao cho bất đẳng thức sau luôn đúng với mọi $x, y, z > 0$*
$$\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + 3k \ge (k + 1)\frac{x + y + z}{\sqrt[3]{xyz}}.$$

**Lời giải.** Chuẩn hóa $xyz = 1$. Ta cần $xy^2 + yz^2 + zx^2 + 3k \ge (k + 1)(x + y + z);\; \forall x, y, z > 0$.
Đổi biến $(x; y; z) = \left(\dfrac{b}{a}; \dfrac{c}{b}; \dfrac{a}{c}\right)$ ta cần:
$$a^3 + b^3 + c^3 + 3kabc \ge (k + 1)(a^2b + b^2c + c^2a);\quad \forall a, b, c > 0.$$
Cho $c \to 0$ ta được $\dfrac{1 + t^3}{t} - 1 \ge k + 1$ với mọi $t = \dfrac{b}{a} > 0$. Khi đó $k \le M - 1$ với $M = \dfrac{3}{\sqrt[3]{4}} < 3$. Ta cần chứng minh:
$$a^3 + b^3 + c^3 - 3abc \ge M(a^2b + b^2c + c^2a - 3abc);\quad \forall a, b, c > 0.$$
Giả sử $c = \min\{a; b; c\}$. Ta sẽ giảm biến bằng cách chuẩn hóa $c = 1$. Đặt $a = 1 + x;\; b = 1 + y$ với $x, y \ge 0$. Thay vào biến đổi BĐT trên ta được:
$$x^3 + y^3 - Mx^2y + (3 - M)(x^2 + y^2 - xy) \ge 0,$$
đúng.

### Bài 16

*Cho các số thực dương thay đổi $a, b, c$ thỏa mãn $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$. Tìm số nguyên dương $l$ lớn nhất sao cho bất đẳng thức sau luôn đúng*
$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge a^{l/2} + b^{l/2} + c^{l/2}.$$

**Lời giải.** Đổi biến để khử căn ta đưa bài toán về dạng tìm số nguyên dương $l$ lớn nhất sao cho
$$\frac{1}{a^2b^2} + \frac{1}{b^2c^2} + \frac{1}{c^2a^2} \ge a^l + b^l + c^l \quad (*)$$
với mọi $a, b, c > 0$ mà $a + b + c = 3$.
Do $(*)$ đúng với mọi $a, b, c > 0$ mà $a + b + c = 3$ nên nó cũng đúng khi $a = b = x;\; c = 3 - 2x$ với mọi $x \in \left(0; \dfrac{3}{2}\right)$. Khi đó:
$$\frac{\dfrac{6x^2 - 12x + 9}{x^4(3 - 2x)^2} - 3}{(x - 1)^2} \ge \frac{2(x^l - 1) + (3 - 2x)^l - 1}{(x - 1)^2};\; \forall x \in \left(0; \frac{3}{2}\right).$$
Cho $x \to 1$ ta được:
$$24 \ge \frac{2l(l - 1) + 4l(l - 1)}{2} \Rightarrow l \le 3 \quad \text{do } l \in \mathbb{Z}^+.$$

Ta sẽ chứng minh $l = 3$ là giá trị tốt nhất cần tìm. Thật vậy, ta cần chứng minh (với $a + b + c = 3$):
$$a^2 + b^2 + c^2 \ge a^2b^2c^2(a^3 + b^3 + c^3) \quad (**).$$
Ta sẽ giảm về $2$ biến qua bổ đề sau:
**Bổ đề** *(dạng $2$ biến của BĐT trên): Nếu $x, y > 0$ mà $x + y = 2$ thì $x^2 + y^2 \ge x^2y^2(x^3 + y^3)$.*
Ta sẽ dùng Bổ đề dạng $2$ biến này để chứng minh bất đẳng thức dạng $3$ biến. Giả sử $a \le b \le c$. Đặt $x = \dfrac{2a}{a + b};\; y = \dfrac{2b}{a + b}$ ta được:
$$a^2b^2(a^3 + b^3) \le (a^2 + b^2)\left(\frac{a + b}{2}\right)^5.$$
Do vậy:
$$\text{VP}(**) \le c^2\left[(a^2 + b^2)\left(\frac{a + b}{2}\right)^5 + a^2b^2c^3\right].$$
Ta chỉ cần phải chứng minh $a^2 + b^2 + c^2 \ge c^2\left[(a^2 + b^2)t^5 + t^4c^3\right]$ với $t = \dfrac{a + b}{2} \le 1 \le c$. Dễ thấy $t^5c^2 \le (t^2c)^2 \le 1$ nên ta chỉ cần chứng minh $2t^2(1 - c^2t^5) + c^2 \ge t^4c^5$. Thay $c = 3 - 2t$ vào biến đổi tương đương thấy BĐT trên chính là:
$$(t - 1)^2(8t^7 - 56t^6 + 114t^5 - 76t^4 + 4t^3 + 3t^2 + 2t + 3) \ge 0.$$
Điều này hiển nhiên đúng. Vậy giá trị tốt nhất của $l$ cần tìm là $l = 3$.

### Bài 17 (China TST 2015)

*Cho $n \ge 2$ và $n$ số thực dương $x_1, x_2, \dots, x_n$ lập thành $1$ dãy đơn điệu không giảm thỏa mãn $x_1, \dfrac{x_2}{2}, \dots, \dfrac{x_n}{n}$ là một dãy đơn điệu không tăng. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*
$$\mathbb{R} = \frac{x_1 + x_2 + \cdots + x_n}{n\sqrt[n]{x_1x_2\cdots x_n}}.$$

**Lời giải.** Rõ ràng $\mathbb{R} \ge 1$. Vậy giá trị nhỏ nhất của $\mathbb{R}$ là $1$, đạt được khi $\{x_k\}$ là dãy hằng.
Ta dự đoán $\mathbb{R}$ đạt GTLN khi $\left\{\dfrac{x_i}{i}\right\}$ là dãy hằng, tức là ta sẽ đi chứng minh $\mathbb{R} \le \dfrac{n + 1}{2\sqrt[n]{n!}}$.
Đổi biến $y_i = \dfrac{x_i}{i};\; \forall i$ ta có $y_1 \ge y_2 \ge \cdots \ge y_n > 0$ và $y_1 \le 2y_2 \le \cdots \le ny_n$. Ta sẽ chứng minh:
$$y_1 + 2y_2 + \cdots + ny_n \le \frac{n(n + 1)}{2}\sqrt[n]{y_1y_2\cdots y_n} \quad (*).$$
Dễ kiểm tra với $n = 2$. Giả sử $(*)$ đúng với $n = k$, tức $y_1 + 2y_2 + \cdots + ky_k \le \dfrac{k(k + 1)}{2}\sqrt[k]{y_1y_2\cdots y_k}$.
Ta cần chứng minh $(*)$ đúng với $n = k + 1$, tức
$$y_1 + 2y_2 + \cdots + ky_k + (k + 1)y_{k+1} \le \frac{(k + 1)(k + 2)}{2}\sqrt[k+1]{y_1y_2\cdots y_ky_{k+1}}.$$
Thật vậy, xét hàm số:
$$f(t) = y_1 + 2y_2 + \cdots + ky_k + (k + 1)t - \frac{(k + 1)(k + 2)}{2}\sqrt[k+1]{y_1y_2\cdots y_k t}$$
với $t \in \left[\dfrac{\sqrt[k]{k! y_1y_2\cdots y_k}}{k + 1}; \sqrt[k]{y_1y_2\cdots y_k}\right]$. Ta có:
$$f'(t) = k + 1 - \frac{k + 2}{2}\sqrt[k+1]{\frac{y_1y_2\cdots y_k}{t^k}} \ge 0 \Leftrightarrow t \ge t_0.$$
Do vậy:
$$f(t) \le \max\left\{f\left(\frac{\sqrt[k]{k! y_1y_2\cdots y_k}}{k + 1}\right);\; f\left(\sqrt[k]{y_1y_2\cdots y_k}\right)\right\}.$$
Rõ ràng $f\left(\sqrt[k]{y_1y_2\cdots y_k}\right) \le 0$ vì điều này tương đương với giả thiết quy nạp. Việc chứng minh $f\left(\dfrac{\sqrt[k]{k! y_1y_2\cdots y_k}}{k + 1}\right) \le f\left(\sqrt[k]{y_1y_2\cdots y_k}\right)$ không hề dễ dàng, điều này tương đương với:
$$(k + 1)u^{k+1} - \frac{(k + 1)(k + 2)}{2}u \le k + 1 - \frac{(k + 1)(k + 2)}{2}$$
với $u = \sqrt[k+1]{\dfrac{\sqrt[k]{k!}}{k + 1}} < \sqrt[k+1]{\dfrac{1}{2}} < 1$.
Biến đổi tương đương, ta thấy BĐT trên tương đương với $u + u^2 + \cdots + u^k \ge \dfrac{k}{2}$.
Ta sẽ chứng minh điều này, thật vậy:
$$u + u^2 + \cdots + u^k \ge k\sqrt[k]{u^{\frac{k(k+1)}{2}}} = k\sqrt{u^{k+1}}.$$
Vấn đề còn lại là chứng minh:
$$u^{k+1} \ge \frac{1}{4} \Leftrightarrow \frac{\sqrt[k]{k!}}{k + 1} \ge \frac{1}{4} \Leftrightarrow 4^k k! \ge (k + 1)^k \quad (*).$$
Ta sẽ chứng minh $(*)$ bằng quy nạp, thật vậy mấu chốt là ta phải chứng minh:
$$4(k + 1) \cdot (k + 1)^k \ge (k + 2)^{k+1} \Leftrightarrow \left(1 + \frac{1}{k + 1}\right)^{k+1} < 4,$$
đúng.

### Bài 18 (China TST 2009)

*Cho số nguyên dương $n \ge 2$. Tìm hằng số $k(n)$ tốt nhất thỏa mãn nếu một dãy số $(a_n)$ thỏa mãn*
$$0 = a_0 \le a_1 \le a_2 \le \cdots \le a_n \quad \text{và} \quad a_i \ge \frac{a_{i+1} + a_{i-1}}{2};\; \forall i \in [1; n - 1]$$
*thì ta luôn có $(a_1 + 2a_2 + \cdots + na_n)^2 \ge k(n)(a_1^2 + a_2^2 + \cdots + a_n^2)$.*

**Lời giải.** Cho $a_i = 1;\; \forall i \in [1; n]$ ta được $k(n) \le \dfrac{n(n + 1)^2}{4}$. Ta sẽ chứng minh:
$$(a_1 + 2a_2 + \cdots + na_n)^2 \ge \frac{n(n + 1)^2}{4}(a_1^2 + a_2^2 + \cdots + a_n^2) \quad (*)$$
bằng phương pháp quy nạp. Với $n = 2$ thì $(*)$ đúng. Giả sử $(*)$ đúng với $n = k$, tức là:
$$(a_1 + 2a_2 + \cdots + ka_k)^2 \ge \frac{k(k + 1)^2}{4}(a_1^2 + a_2^2 + \cdots + a_k^2).$$
Ta cần chứng minh $(*)$ cũng đúng với $n = k + 1$, tức là:
$$(a_1 + 2a_2 + \cdots + ka_k + (k + 1)a_{k+1})^2 \ge \frac{(k + 1)(k + 2)^2}{4}(a_1^2 + a_2^2 + \cdots + a_k^2 + a_{k+1}^2).$$
Ta chỉ cần chứng minh:
$$(a_1 + 2a_2 + \cdots + ka_k + (k + 1)a_{k+1})^2 \ge \frac{(k + 1)(k + 2)^2}{4}\left[\frac{4}{k(k + 1)^2}(a_1 + \cdots + ka_k)^2 + a_{k+1}^2\right].$$
Đặt $T = a_1 + 2a_2 + \cdots + ka_k$, ta cần chứng minh:
$$(T + (k + 1)a_{k+1})^2 \ge \frac{(k + 1)(k + 2)^2}{4}\left[\frac{4T^2}{k(k + 1)^2} + a_{k+1}^2\right].$$
Bất đẳng thức này tương đương với:
$$\frac{k^2(k + 1)}{2(3k + 4)}a_{k+1} \le T \le \frac{k(k + 1)}{2}a_{k+1}.$$
BĐT vế phải là hiển nhiên, BĐT vế trái đúng do $\dfrac{a_i}{i} \ge \dfrac{a_{i+1}}{i + 1} \ge \cdots \ge \dfrac{a_{k+1}}{k + 1};\; \forall i \in [1; k]$. Bài toán kết thúc.

### Bài tập vận dụng

- **Bài 1.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 0$. Tìm giá trị lớn nhất của biểu thức $\mathbb{Q} = 24(a^3 + b^3 + c^3) - (a^2 + b^2 + c^2)^3$.
- **Bài 2.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 3$. Tìm giá trị nhỏ nhất của biểu thức $\mathbb{Q} = a^2b^2 + b^2c^2 + c^2a^2 - 12abc$.
- **Bài 3.** Cho các số thực dương $a, b, c$ thỏa mãn $abc = ab + bc + ca$. Tìm giá trị nhỏ nhất của $\mathbb{Q} = 2(a + b + c) - abc + \dfrac{(a - b)^2 + (b - c)^2 + (c - a)^2}{2}$.
- **Bài 4.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 0$. Tìm giá trị lớn nhất của:
  - $\mathbb{P} = (2a^2 + bc)(2b^2 + ca)(2c^2 + ab)$;
  - $\mathbb{Q} = (a^3 + b^3 + c^3)\left(\dfrac{1}{a^3} + \dfrac{1}{b^3} + \dfrac{1}{c^3}\right)$;
  - $\mathbb{R} = 4(ab + bc + ca)^3 + 27a^2b^2c^2$.
- **Bài 5.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Chứng minh rằng $\dfrac{1}{(2a + b + c)^2} + \dfrac{1}{(2b + c + a)^2} + \dfrac{1}{(2c + a + b)^2} \le \dfrac{3}{16}$.
- **Bài 6.** Cho $a, b, c$ là độ dài $3$ cạnh của $1$ tam giác thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh $\dfrac{a + b}{\sqrt{a + b - c}} + \dfrac{b + c}{\sqrt{b + c - a}} + \dfrac{c + a}{\sqrt{c + a - b}} \ge 6$.
- **Bài 7.** Cho các số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = ab + bc + ca + 1$. Tìm giá trị nhỏ nhất của $\mathbb{Q} = (ab + bc + ca)^2 + 6abc - a^2 - b^2 - c^2$.
- **Bài 8.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 1$. Tìm giá trị nhỏ nhất của $\mathbb{Q} = (ab + bc + ca)^2 - 2abc$.
- **Bài 9.** Cho các số thực dương $x, y, z$ thay đổi sao cho $xyz = 1$. Chứng minh rằng $\sqrt[3]{\dfrac{x + y}{2z}} + \sqrt[3]{\dfrac{y + z}{2x}} + \sqrt[3]{\dfrac{z + x}{2y}} \le \dfrac{5(x + y + z) + 9}{8}$.
- **Bài 10.** Cho $a, b, c > 0$ thỏa $ab + bc + ca \le 3abc$. Chứng minh rằng $\sqrt{\dfrac{a^2 + b^2}{a + b}} + \sqrt{\dfrac{b^2 + c^2}{b + c}} + \sqrt{\dfrac{c^2 + a^2}{c + a}} + 3 \le \sqrt{2}\left(\sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}\right)$.
- **Bài 11.** Cho các số thực dương $a, b, c$ thay đổi sao cho $\dfrac{1}{a^4 + 1} + \dfrac{1}{b^4 + 1} = \dfrac{c^4}{c^4 + 1}$. Tìm giá trị nhỏ nhất của biểu thức $\mathbb{F} = \dfrac{abc(a + b + c)}{ab + bc + ca}$.
