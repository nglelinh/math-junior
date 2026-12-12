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
pages: "38–40, 42"
lang: vi
permalink: /thtt/547/09-suy-nghi-sau-hon-tu-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

**Lời mở đầu.** Trong quá trình làm Toán, việc mở rộng hay phát triển một vấn đề nào đó là điều cần thiết đối với những người muốn tìm hiểu sâu về chúng, điều đó giúp ta cảm nhận được cái hay ở bên trong mỗi bài toán. Trong bài viết này, tác giả sẽ bắt đầu từ một bài toán sau:

**Bài toán.** *Cho $a, b > 0$ thỏa mãn $a + \dfrac{1}{b} \le 1$. Tìm giá trị nhỏ nhất của $P = \dfrac{a^2 + b^2}{ab}$.*

**Lời giải.** Từ BĐT Cauchy cho $2$ số dương ta có $1 \ge a + \dfrac{1}{b} \ge 2\sqrt{\dfrac{a}{b} } \Rightarrow \dfrac{a}{b} \le \dfrac{1}{4}$. Từ đó:
$$P = \frac{a^2 + b^2}{ab} = \frac{a}{b} + \frac{b}{a} = \left(\frac{16a}{b} + \frac{b}{a}\right) - \frac{15a}{b} \ge 2\sqrt{\frac{16a}{b}\cdot\frac{b}{a} } - 15\cdot\frac{1}{4} = \frac{17}{4}.$$
Vậy $\min P = \dfrac{17}{4}$ khi $a = \dfrac{1}{2},\ b = 2$.

Sau đây là một số bài toán mở rộng cụ thể:

**Bài toán 1.** *Cho các số thực dương $a, b$ thỏa mãn $a^2b + 2 \le \dfrac{3b}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{4a^2 + b^2}{ab}$.*

**Lời giải.** Ta có $a^2b + 2 \le \dfrac{3b}{4} \Leftrightarrow a^2 + \dfrac{2}{b} \le \dfrac{3}{4}$. Theo BĐT Cauchy cho $3$ số thực dương:
$$\frac{3}{4} \ge a^2 + \frac{1}{b} + \frac{1}{b} \ge 3\sqrt[3]{\left(\frac{a}{b}\right)^2} \Rightarrow \frac{a}{b} \le \frac{1}{8}.$$
Từ đó:
$$P = \frac{4a}{b} + \frac{b}{a} = \left(\frac{64a}{b} + \frac{b}{a}\right) - 60\cdot\frac{a}{b} \ge 2\sqrt{64} - 60\cdot\frac{1}{8} = \frac{17}{2}.$$
Vậy $\min P = \dfrac{17}{2}$ khi $a = \dfrac{1}{2},\ b = 4$.

**Bài toán 2.** *Cho các số thực dương $x, y$ thỏa mãn $x^3y + 3 \le 4y$. Tìm giá trị nhỏ nhất của biểu thức $Q = \dfrac{x^3 + 3y^3}{x^2y}$.*

**Lời giải.** Ta có $x^3 + \dfrac{3}{y} \le 4$. Theo BĐT Cauchy cho $4$ số thực dương:
$$4 \ge x^3 + \frac{1}{y} + \frac{1}{y} + \frac{1}{y} \ge 4\sqrt[4]{\left(\frac{x}{y}\right)^3} \Rightarrow \frac{x}{y} \le 1.$$
Từ đó:
$$Q = \frac{x}{y} + 3\left(\frac{y}{x}\right)^2 = 3\left(\frac{y^2}{x^2} + \frac{x}{y} + \frac{x}{y}\right) - 5\cdot\frac{x}{y} \ge 3\cdot 3\sqrt[3]{\frac{y^2}{x^2}\cdot\frac{x}{y}\cdot\frac{x}{y} } - 5\cdot 1 = 4.$$
Vậy $\min Q = 4$ khi $x = y = 1$.

**Bài toán 3.** *Cho các số thực dương $x, y$ thỏa mãn $x^2y^2 + 4 \le y^2$. Tìm giá trị nhỏ nhất của biểu thức $T = \dfrac{2x^3 + y^3}{xy(2x + y)}$.*

**Lời giải.** Ta có $x^2 + \dfrac{4}{y^2} \le 1$. Theo BĐT Cauchy: $1 \ge x^2 + \dfrac{4}{y^2} \ge 4\dfrac{x}{y} \Rightarrow \dfrac{x}{y} \le \dfrac{1}{4}$. Đặt $0 < t = \dfrac{x}{y} \le \dfrac{1}{4}$, ta có $T = \dfrac{2t^3 + 1}{t(2t + 1)}$.

Ta chứng minh $\dfrac{2t^3 + 1}{t(2t + 1)} \ge \dfrac{11}{4} \Leftrightarrow 8t^3 - 22t^2 - 11t + 4 \ge 0 \Leftrightarrow (1 - 4t)(4 + 5t - 2t^2) \ge 0$. BĐT này đúng vì $0 < t \le \dfrac{1}{4}$ nên $1 - 4t \ge 0$ và $4 + 5t - 2t^2 > 4 - 2\left(\dfrac{1}{4}\right)^2 = \dfrac{31}{8} > 0$.

Vậy $\min T = \dfrac{11}{4}$ khi $x = \dfrac{1}{\sqrt{2} },\ y = 2\sqrt{2}$.

**Bài toán 4.** *Cho các số thực dương $a, b$ thỏa mãn $a^3b^2 + a^3b + 1 \le 3a^3$. Tìm giá trị nhỏ nhất của biểu thức $S = \dfrac{a^4 + 2b^4}{ab^3}$.*

**Lời giải.** Ta có $b^2 + b + \dfrac{1}{a^3} \le 3$. Theo BĐT Cauchy cho $3$ số thực dương: $3 \ge b^2 + b + \dfrac{1}{a^3} \ge 3\dfrac{b}{a} \Rightarrow \dfrac{b}{a} \le 1$. Từ đó:
$$S = \left(\frac{a}{b}\right)^3 + 2\cdot\frac{b}{a} = \left[\left(\frac{a}{b}\right)^3 + \frac{b}{a} + \frac{b}{a} + \frac{b}{a}\right] - \frac{b}{a} \ge 4\sqrt[4]{\left(\frac{a}{b}\right)^3\cdot\left(\frac{b}{a}\right)^3} - 1 = 3.$$
Vậy $\min S = 3$ khi $a = b = 1$.

**Bài toán 5.** *Cho các số thực dương $a, b$ thỏa mãn $3a^3b^2 - 5a^3 + 2 \le 0$. Tìm giá trị nhỏ nhất của biểu thức $M = \dfrac{a^5 + 2b^5}{a^2b^3}$.*

**Lời giải.** Ta có $3b^2 + \dfrac{2}{a^3} \le 5 \Rightarrow 12 \ge 2\left(\dfrac{1}{a^3} + 1 + 1\right) + 3(b^2 + 1) \ge 6\left(\dfrac{1}{a} + b\right) \ge 12\sqrt{\dfrac{b}{a} } \Rightarrow \dfrac{b}{a} \le 1$ (hay $\dfrac{a}{b} \ge 1$? Lưu ý: bản gốc xét $t = \dfrac{a}{b}$: $M = t^3 + \dfrac{2}{t^2} = (t^3 + 1 + 1) + 2\left(\dfrac{1}{t^2} + 1\right) - 4 \ge 3t + \dfrac{4}{t} - 4 = 3\left(t + \dfrac{1}{t}\right) + \dfrac{1}{t} - 4 \ge 6 + 1 - 4 = 3$ với $0 < t \le 1$).
Vậy $\min M = 3$ khi $a = b = 1$.

**Bài toán 6.** *Cho các số thực dương $x, y$ thỏa mãn $x^3y^3 + 12xy^2 + 8 \le 8y^3$. Tìm giá trị nhỏ nhất của biểu thức $N = \dfrac{x^4 + 3x^2y^2 + 2y^4}{xy^3}$.*

**Lời giải.** Áp dụng hằng đẳng thức $m^3 + n^3 + p^3 - 3mnp = (m + n + p)(m^2 + n^2 + p^2 - mn - np - pm)$, giả thiết tương đương với:
$$(xy + 2 - 2y)(x^2y^2 + 4y^2 + 4 - 2xy + 4y + 2xy^2) \le 0 \quad (1).$$
Do nhân tử thứ hai dương với mọi $x, y > 0$, nên $xy + 2 \le 2y \Rightarrow 2 \ge x + \dfrac{2}{y} \ge 2\sqrt{\dfrac{2x}{y} } \Rightarrow \dfrac{x}{y} \le \dfrac{1}{2}$.

Theo BĐT Cauchy:
$$N = \left(\frac{x}{y}\right)^3 + 3\frac{x}{y} + 2\frac{y}{x} = \left[\left(\frac{x}{y}\right)^3 + \frac{1}{8} + \frac{1}{8}\right] + 3\frac{x}{y} + 2\frac{y}{x} - \frac{1}{4} \ge \frac{15}{4}\frac{x}{y} + 2\frac{y}{x} - \frac{1}{4}$$
$$= 2\left(\frac{y}{x} + \frac{4x}{y}\right) - \frac{17}{4}\frac{x}{y} - \frac{1}{4} \ge 4\sqrt{4} - \frac{17}{8} - \frac{1}{4} = \frac{45}{8}.$$
Vậy $\min N = \dfrac{45}{8}$ khi $x = 1,\ y = 2$.

**Bài toán 7.** *Cho các số thực dương $a, b$ thỏa mãn $a^5 + 1 \le a^3 + 8b^2 + 2ab$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{a^3 - 7a^2b + 16b^3}{ab^2}$.*

**Lời giải.** Ta có $a^5 - a^3 - a^2 + 1 = (a - 1)^2(a + 1)(a^2 + a + 1) \ge 0,\ \forall a > 0 \Rightarrow a^5 + 1 \ge a^3 + a^2$. Kết hợp giả thiết suy ra $a^2 - 2ab - 8b^2 \le 0 \Leftrightarrow (a - 4b)(a + 2b) \le 0 \Leftrightarrow 0 < \dfrac{a}{b} \le 4$.

Theo BĐT Cauchy:
$$P = \left(\frac{a}{b}\right)^2 - 7\frac{a}{b} + 16\frac{b}{a} = \left[\left(\frac{a}{b}\right)^2 + 16\right] - 7\frac{a}{b} + 16\frac{b}{a} - 16 \ge \frac{a}{b} + \frac{16b}{a} - 16 \ge 2\sqrt{16} - 16 = -8.$$
Vậy $\min P = -8$ khi $a = 1,\ b = \dfrac{1}{4}$.

**Bài toán tự luyện.** *Cho các số thực dương $x, y$ thỏa mãn điều kiện $x^3y^3 + 27x^2y + 2xy + 33 \le 27x^3 + 6x$. Tìm giá trị nhỏ nhất của biểu thức $H = \dfrac{x^6 - 2x^3y^3 + 3y^6}{x^4y^2}$.*
