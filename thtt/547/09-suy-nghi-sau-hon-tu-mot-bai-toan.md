---
layout: thtt_article
title: "Suy nghĩ sâu hơn từ một bài toán"
slug: "09-suy-nghi-sau-hon-tu-mot-bai-toan"
section: "Bạn đọc tìm tòi"
author: "Hoàng Lê Nhật Tùng (GV THPT Khoa học Giáo dục, ĐHQG Hà Nội)"
issue: 547
month: 1
year: 2023
magazine_pages: "38–40, 42"
lang: vi
permalink: /thtt/547/09-suy-nghi-sau-hon-tu-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

**Lời mở đầu.** Trong quá trình làm Toán, việc mở rộng hay phát triển một vấn đề nào đó là điều cần thiết đối với những người muốn tìm hiểu sâu về chúng, điều đó giúp ta cảm nhận được cái hay ở bên trong mỗi bài toán. Trong bài viết này, tác giả sẽ bắt đầu từ một bài toán sau:

### Bài toán mở đầu
*Cho $a, b > 0$ thỏa mãn $a + \dfrac{1}{b} \le 1$. Tìm giá trị nhỏ nhất của $P = \dfrac{a^2 + b^2}{ab}$.*

**Lời giải.** Từ BĐT Cauchy cho $2$ số dương ta có:
$$1 \ge a + \frac{1}{b} \ge 2\sqrt{a \cdot \frac{1}{b}} = 2\sqrt{\frac{a}{b}} \Rightarrow \frac{a}{b} \le \frac{1}{4}.$$

Từ đó:
$$P = \frac{a^2 + b^2}{ab} = \frac{a}{b} + \frac{b}{a} = \left(\frac{16a}{b} + \frac{b}{a}\right) - \frac{15a}{b} \ge 2\sqrt{\frac{16a}{b} \cdot \frac{b}{a}} - 15 \cdot \frac{a}{b} \ge 2\sqrt{16} - 15 \cdot \frac{1}{4} = \frac{17}{4}.$$

$P = \dfrac{17}{4}$ khi $\begin{cases} a + \dfrac{1}{b} = 1;\ a = \dfrac{1}{b} \\[6pt] \dfrac{16a}{b} = \dfrac{b}{a} \end{cases} \iff \begin{cases} a + \dfrac{1}{b} = 1;\ ab = 1 \\[6pt] b = 4a \end{cases} \iff \begin{cases} a = \dfrac{1}{2} \\[4pt] b = 2. \end{cases}$

Vậy $\min P = \dfrac{17}{4}$ khi $a = \dfrac{1}{2},\ b = 2$.

Trong quá trình tìm hiểu, tác giả nhận thấy đây là một bài toán hay và có thể phát triển được chúng qua những dữ kiện khác nhau. Sau đây xin đi vào một số bài toán cụ thể sau.

---

### Bài toán 1
*Cho các số thực dương $a, b$ thỏa mãn $a^2 b + 2 \le \dfrac{3b}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{4a^2 + b^2}{ab}$.*

**Lời giải.** Ta có: $a^2 b + 2 \le \dfrac{3b}{4} \iff \dfrac{a^2 b + 2}{b} \le \dfrac{3}{4} \iff a^2 + \dfrac{2}{b} \le \dfrac{3}{4}$.

Theo BĐT Cauchy cho $3$ số thực dương thì:
$$\frac{3}{4} \ge a^2 + \frac{2}{b} = a^2 + \frac{1}{b} + \frac{1}{b} \ge 3\sqrt[3]{a^2 \cdot \frac{1}{b} \cdot \frac{1}{b}} = 3\sqrt[3]{\left(\frac{a}{b}\right)^2} \Rightarrow \sqrt[3]{\left(\frac{a}{b}\right)^2} \le \frac{1}{4} \iff \frac{a}{b} \le \frac{1}{8}.$$

Từ đó:
$$P = \frac{4a^2 + b^2}{ab} = \frac{4a}{b} + \frac{b}{a} = \left(\frac{64a}{b} + \frac{b}{a}\right) - 60 \cdot \frac{a}{b} \ge 2\sqrt{\frac{64a}{b} \cdot \frac{b}{a}} - 60 \cdot \frac{1}{8} = 2\sqrt{64} - \frac{15}{2} = \frac{17}{2}.$$

$P = \dfrac{17}{2}$ khi $\begin{cases} a^2 = \dfrac{1}{b} = \dfrac{1}{4} \\[6pt] \dfrac{64a}{b} = \dfrac{b}{a} \end{cases} \iff \begin{cases} a = \dfrac{1}{2} \\[4pt] b = 4. \end{cases}$

Vậy $\min P = \dfrac{17}{2}$ khi $a = \dfrac{1}{2},\ b = 4$.

---

### Bài toán 2
*Cho các số thực dương $x, y$ thỏa mãn $x^3 y + 3 \le 4y$. Tìm giá trị nhỏ nhất của biểu thức $Q = \dfrac{x^3 + 3y^3}{x^2 y}$.*

**Lời giải.** Ta có: $x^3 y + 3 \le 4y \iff \dfrac{x^3 y + 3}{y} \le 4 \iff x^3 + \dfrac{3}{y} \le 4$.

Theo BĐT Cauchy cho $4$ số thực dương thì:
$$4 \ge x^3 + \frac{3}{y} = x^3 + \frac{1}{y} + \frac{1}{y} + \frac{1}{y} \ge 4\sqrt[4]{x^3 \cdot \frac{1}{y} \cdot \frac{1}{y} \cdot \frac{1}{y}} = 4\sqrt[4]{\left(\frac{x}{y}\right)^3} \Rightarrow \sqrt[4]{\left(\frac{x}{y}\right)^3} \le 1 \iff \frac{x}{y} \le 1.$$

Từ đó:
$$\begin{aligned}
Q &= \frac{x^3 + 3y^3}{x^2 y} = \frac{x}{y} + 3\left(\frac{y}{x}\right)^2 = 3\left(\frac{y^2}{x^2} + \frac{x}{y} + \frac{x}{y}\right) - 5 \cdot \frac{x}{y} \\
&\ge 3\left(\frac{y^2}{x^2} + \frac{x}{y} + \frac{x}{y}\right) - 5 \cdot 1 \ge 3 \cdot 3\sqrt[3]{\frac{y^2}{x^2} \cdot \frac{x}{y} \cdot \frac{x}{y}} - 5 = 9\sqrt[3]{1} - 5 = 4.
\end{aligned}$$

$Q = 4$ khi $\begin{cases} x^3 = \dfrac{1}{y} = 1 \\[6pt] \dfrac{y^2}{x^2} = \dfrac{x}{y} \end{cases} \iff \begin{cases} x^3 = y = 1 \\ x = y \end{cases} \iff \begin{cases} x = 1 \\ y = 1. \end{cases}$

Vậy $\min Q = 4$ khi $x = y = 1$.

---

### Bài toán 3
*Cho các số thực dương $x, y$ thỏa mãn $x^2 y^2 + 4 \le y^2$. Tìm giá trị nhỏ nhất của biểu thức $T = \dfrac{2x^3 + y^3}{xy(2x + y)}$.*

**Lời giải.** Ta có: $x^2 y^2 + 4 \le y^2 \iff x^2 + \dfrac{4}{y^2} \le 1$.

Theo BĐT Cauchy cho $2$ số thực dương thì:
$$1 \ge x^2 + \frac{4}{y^2} \ge 2\sqrt{x^2 \cdot \frac{4}{y^2}} = 4\sqrt{\left(\frac{x}{y}\right)^2} = 4 \cdot \frac{x}{y} \Rightarrow \frac{x}{y} \le \frac{1}{4}.$$

Đặt $0 < t = \dfrac{x}{y} \le \dfrac{1}{4}$. Từ đó:
$$T = \frac{2x^3 + y^3}{xy(2x + y)} = \frac{2\left(\dfrac{x}{y}\right)^3 + 1}{\dfrac{x}{y}\left(2 \cdot \dfrac{x}{y} + 1\right)} = \frac{2t^3 + 1}{t(2t + 1)}.$$

Dấu đẳng thức xảy ra tại $t = \dfrac{1}{4}$ nên ta chứng minh:
$$\begin{aligned}
\frac{2t^3 + 1}{t(2t + 1)} \ge \frac{11}{4} &\iff 4(2t^3 + 1) \ge 11t(2t + 1) \\
&\iff 8t^3 - 22t^2 - 11t + 4 \ge 0 \\
&\iff 2t^2(4t - 1) - 5t(4t - 1) - 4(4t - 1) \ge 0 \\
&\iff (4t - 1)(2t^2 - 5t - 4) \ge 0 \\
&\iff (1 - 4t)(4 + 5t - 2t^2) \ge 0.
\end{aligned}$$

BĐT này đúng do $t \le \dfrac{1}{4}$ nên:
$$\begin{cases} 1 - 4t \ge 1 - 4 \cdot \dfrac{1}{4} = 0 \\[6pt] 4 + 5t - 2t^2 > 4 - 2t^2 \ge 4 - 2\left(\dfrac{1}{4}\right)^2 = \dfrac{31}{8} > 0. \end{cases}$$

$T = \dfrac{11}{4}$ khi $\begin{cases} x^2 = \dfrac{4}{y^2} = \dfrac{1}{2} \\[6pt] \dfrac{x}{y} = t = \dfrac{1}{4} \end{cases} \iff \begin{cases} xy = 2 \\ y = 4x \end{cases} \iff \begin{cases} x = \dfrac{1}{\sqrt{2}} \\[4pt] y = 2\sqrt{2}. \end{cases}$

Vậy $\min T = \dfrac{11}{4}$ khi $x = \dfrac{1}{\sqrt{2}},\ y = 2\sqrt{2}$.

---

### Bài toán 4
*Cho các số thực dương $a, b$ thỏa mãn $a^3 b^2 + a^3 b + 1 \le 3a^3$. Tìm giá trị nhỏ nhất của biểu thức $S = \dfrac{a^4 + 2b^4}{ab^3}$.*

**Lời giải.** Ta có: $a^3 b^2 + a^3 b + 1 \le 3a^3 \iff \dfrac{a^3 b^2 + a^3 b + 1}{a^3} \le 3 \iff b^2 + b + \dfrac{1}{a^3} \le 3$.

Theo BĐT Cauchy cho $3$ số thực dương thì:
$$3 \ge b^2 + b + \frac{1}{a^3} \ge 3\sqrt[3]{b^2 \cdot b \cdot \frac{1}{a^3}} = 3\sqrt[3]{\left(\frac{b}{a}\right)^3} = 3 \cdot \frac{b}{a} \Rightarrow \frac{b}{a} \le 1.$$

Từ đó:
$$S = \frac{a^4 + 2b^4}{ab^3} = \left(\frac{a}{b}\right)^3 + 2 \cdot \frac{b}{a} = \left[\left(\frac{a}{b}\right)^3 + \frac{b}{a} + \frac{b}{a} + \frac{b}{a}\right] - \frac{b}{a} \ge 4\sqrt[4]{\left(\frac{a}{b}\right)^3 \cdot \frac{b}{a} \cdot \frac{b}{a} \cdot \frac{b}{a}} - 1 = 3.$$

$S = 3$ khi $\begin{cases} b^2 = b = \dfrac{1}{a^3} = 1 \\[6pt] \dfrac{a}{b} = 1 \end{cases} \iff a = b = 1$.

Vậy $\min S = 3$ khi $a = b = 1$.

---

### Bài toán 5
*Cho các số thực dương $a, b$ thỏa mãn $3a^3 b^2 - 5a^3 + 2 \le 0$. Tìm giá trị nhỏ nhất của biểu thức $M = \dfrac{a^5 + 2b^5}{a^2 b^3}$.*

**Lời giải.** Ta có: $3a^3 b^2 - 5a^3 + 2 \le 0 \iff 3a^3 b^2 + 2 \le 5a^3 \iff \dfrac{3a^3 b^2 + 2}{a^3} \le 5 \iff 3b^2 + \dfrac{2}{a^3} \le 5$.

Theo BĐT Cauchy cho $2$ số, $3$ số thực dương thì:
$$5 \ge \frac{2}{a^3} + 3b^2 \Rightarrow 12 \ge 2\left(\frac{1}{a^3} + 1 + 1\right) + 3(b^2 + 1) \ge 2 \cdot 3\sqrt[3]{\frac{1}{a^3} \cdot 1 \cdot 1} + 3 \cdot 2b = 6\left(\frac{1}{a} + b\right) \ge 6 \cdot 2\sqrt{\frac{1}{a} \cdot b}.$$

Suy ra $12 \ge 12\sqrt{\dfrac{b}{a}} \iff \sqrt{\dfrac{b}{a}} \le 1 \iff \dfrac{b}{a} \le 1$ (hay $\dfrac{a}{b} \ge 1$). *(Ghi chú: đặt $t = \dfrac{b}{a} \in (0; 1]$ tương đương với bước sau trong bản in gốc viết $t = \dfrac{a}{b} \in (0; 1]$.)*

Với $t = \dfrac{a}{b} > 0$, ta có:
$$M = \frac{a^5 + 2b^5}{a^2 b^3} = \left(\frac{a}{b}\right)^3 + 2\left(\frac{b}{a}\right)^2 = t^3 + \frac{2}{t^2} = (t^3 + 1 + 1) + 2\left(\frac{1}{t^2} + 1\right) - 4 \ge 3t + 2 \cdot \frac{2}{t} - 4$$
hay
$$M \ge 3t + \frac{4}{t} - 4 = 3\left(t + \frac{1}{t}\right) + \frac{1}{t} - 4 \ge 3 \cdot 2\sqrt{t \cdot \frac{1}{t}} + \frac{1}{1} - 4 = 6 + 1 - 4 = 3 \Rightarrow M \ge 3.$$

$M = 3$ khi $a = b = 1$. Vậy $\min M = 3$ khi $a = b = 1$.

---

### Bài toán 6
*Cho các số thực dương $x, y$ thỏa mãn $x^3 y^3 + 12xy^2 + 8 \le 8y^3$. Tìm giá trị nhỏ nhất của biểu thức $N = \dfrac{x^4 + 3x^2 y^2 + 2y^4}{xy^3}$.*

**Lời giải.** Ta có hằng đẳng thức quen thuộc sau:
$$m^3 + n^3 + p^3 - 3mnp = (m + n + p)(m^2 + n^2 + p^2 - mn - np - pm).$$

Từ đó:
$$\begin{aligned}
x^3 y^3 + 12xy^2 + 8 \le 8y^3 &\iff x^3 y^3 + 12xy^2 + 8 - 8y^3 \le 0 \\
&\iff (xy)^3 + 2^3 + (-2y)^3 - 3 \cdot xy \cdot 2 \cdot (-2y) \le 0 \\
&\iff (xy + 2 - 2y)\left[(xy)^2 + 2^2 + (-2y)^2 - xy \cdot 2 - 2(-2y) - (-2y)xy\right] \le 0 \\
&\iff (xy + 2 - 2y)(x^2 y^2 + 4y^2 + 4 - 2xy + 4y + 2xy^2) \le 0. \quad (1)
\end{aligned}$$

Do $x^2 y^2 + 4y^2 + 4 - 2xy + 4y + 2xy^2 = (xy - 1)^2 + 4y^2 + 3 + 4y + 2xy^2 > 0,\ \forall x, y > 0$ nên từ $(1)$ suy ra:
$$xy + 2 - 2y \le 0 \iff xy + 2 \le 2y \Rightarrow 2 \ge x + \frac{2}{y} \ge 2\sqrt{x \cdot \frac{2}{y}} = 2\sqrt{\frac{2x}{y}} \Rightarrow \frac{x}{y} \le \frac{1}{2}.$$

Theo BĐT Cauchy cho $2$ số, $3$ số thực dương thì:
$$\begin{aligned}
N &= \frac{x^4 + 3x^2 y^2 + 2y^4}{xy^3} = \left(\frac{x}{y}\right)^3 + 3 \cdot \frac{x}{y} + 2 \cdot \frac{y}{x} \\
&= \left[\left(\frac{x}{y}\right)^3 + \frac{1}{8} + \frac{1}{8}\right] + 3 \cdot \frac{x}{y} + 2 \cdot \frac{y}{x} - \frac{1}{4} \\
&\ge 3\sqrt[3]{\left(\frac{x}{y}\right)^3 \cdot \frac{1}{8} \cdot \frac{1}{8}} + 3 \cdot \frac{x}{y} + 2 \cdot \frac{y}{x} - \frac{1}{4} \\
&= \frac{3}{4} \cdot \frac{x}{y} + 3 \cdot \frac{x}{y} + 2 \cdot \frac{y}{x} - \frac{1}{4} = \frac{15}{4} \cdot \frac{x}{y} + 2 \cdot \frac{y}{x} - \frac{1}{4} \\
&= 2\left(\frac{y}{x} + \frac{4x}{y}\right) - \frac{17}{4} \cdot \frac{x}{y} - \frac{1}{4} \\
&\ge 2 \cdot 2\sqrt{\frac{y}{x} \cdot \frac{4x}{y}} - \frac{17}{4} \cdot \frac{1}{2} - \frac{1}{4} = 4\sqrt{4} - \frac{19}{8} = \frac{45}{8}.
\end{aligned}$$

$N = \dfrac{45}{8}$ khi $\begin{cases} xy + 2 - 2y = 0 \\ y = 2x \end{cases} \iff \begin{cases} x = 1 \\ y = 2. \end{cases}$

Vậy $\min N = \dfrac{45}{8}$ khi $x = 1,\ y = 2$.

---

### Bài toán 7
*Cho các số thực dương $a, b$ thỏa mãn $a^5 + 1 \le a^3 + 8b^2 + 2ab$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{a^3 - 7a^2 b + 16b^3}{ab^2}$.*

**Lời giải.** Ta có:
$$a^5 - a^3 - a^2 + 1 = a^3(a^2 - 1) - (a^2 - 1) = (a^3 - 1)(a^2 - 1) = (a - 1)^2(a + 1)(a^2 + a + 1) \ge 0,\ \forall a > 0$$
$$\Rightarrow a^5 - a^3 - a^2 + 1 \ge 0 \iff a^5 + 1 \ge a^3 + a^2.$$

Từ giả thiết $a^5 + 1 \le a^3 + 8b^2 + 2ab$ suy ra:
$$a^3 + 8b^2 + 2ab \ge a^3 + a^2 \iff a^2 - 2ab - 8b^2 \le 0 \iff a(a - 4b) + 2b(a - 4b) \le 0$$
$$\iff (a - 4b)(a + 2b) \le 0 \iff a - 4b \le 0 \iff 0 < \frac{a}{b} \le 4.$$

Đặt $t = \dfrac{a}{b} > 0$ thì $0 < t \le 4$. Theo BĐT Cauchy cho $2$ số thực dương ta có:
$$\begin{aligned}
P = \frac{a^3 - 7a^2 b + 16b^3}{ab^2} &= \left(\frac{a}{b}\right)^2 - 7 \cdot \frac{a}{b} + 16 \cdot \frac{b}{a} \\
&= \left[\left(\frac{a}{b}\right)^2 + 16\right] - 7 \cdot \frac{a}{b} + 16 \cdot \frac{b}{a} - 16 \\
&\ge 2\sqrt{\left(\frac{a}{b}\right)^2 \cdot 16} - 7 \cdot \frac{a}{b} + 16 \cdot \frac{b}{a} - 16 \\
&= 8 \cdot \frac{a}{b} - 7 \cdot \frac{a}{b} + 16 \cdot \frac{b}{a} - 16 \\
&= \frac{a}{b} + \frac{16b}{a} - 16 \ge 2\sqrt{\frac{a}{b} \cdot \frac{16b}{a}} - 16 = 8 - 16 = -8.
\end{aligned}$$

$P = -8$ khi $a = 1,\ b = \dfrac{1}{4}$. Vậy $\min P = -8$.

---

Để kết thúc bài viết, các bạn hãy giải bài toán sau:

**Bài toán đề nghị.** *Cho các số thực dương $x, y$ thỏa mãn điều kiện $x^3 y^3 + 27x^2 y + 2xy + 33 \le 27x^3 + 6x$. Tìm giá trị nhỏ nhất của biểu thức:*
$$H = \frac{x^6 - 2x^3 y^3 + 3y^6}{x^4 y^2}.$$
