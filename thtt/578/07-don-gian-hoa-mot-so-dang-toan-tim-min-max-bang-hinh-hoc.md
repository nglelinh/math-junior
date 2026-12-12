---
layout: thtt_article
title: "Đơn giản hóa một số dạng toán tìm min, max bằng hình học"
slug: "don-gian-hoa-mot-so-dang-toan-tim-min-max-bang-hinh-hoc"
section: "Phương pháp giải toán"
author: "Nguyễn Hữu Trí (GV THPT số 2 Phù Cát, Bình Định)"
issue: 578
month: 8
year: 2025
magazine_pages: "30–40"
pages: "30–40"
lang: vi
permalink: /thtt/578/don-gian-hoa-mot-so-dang-toan-tim-min-max-bang-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-phuongphap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết trình bày cách chuyển các bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất (GTLN, GTNN) đại số – giải tích sang mô hình hình học tọa độ $$Oxy$$, giúp trực quan hóa lời giải qua khoảng cách, đường tròn, parabol và phép đối xứng.

## Mô hình 1. Một điểm cố định và một điểm di động

### 1. Điểm di động thuộc đường thẳng hoặc đoạn thẳng

**Thí dụ 1.** Cho $$x, y \in \mathbb{R}$$ thỏa mãn $$2x - y + 1 = 0$$. Tìm GTNN của $$P = \sqrt{x^2 + y^2}$$.

**Lời giải.** Gọi $$M(x; y)$$ thuộc đường thẳng $$\Delta: 2x - y + 1 = 0$$. Khi đó $$P = OM \ge d(O; \Delta) = \frac{\lvert 1 \rvert}{\sqrt{2^2 + (-1)^2}} = \frac{1}{\sqrt{5}}$$. Dấu bằng đạt được khi $$M$$ là hình chiếu vuông góc của $$O$$ lên $$\Delta$$. Vậy $$\min P = \frac{1}{\sqrt{5}}$$.

**Thí dụ 2.** Cho $$x, y \in \mathbb{R}$$ thỏa mãn $$x - y = 2$$ và $$0 \le x \le 4$$. Tìm GTNN, GTLN của

$$
P = \sqrt{x^2 + y^2 + 4x + 2y + 5}.
$$

**Lời giải.** Ta viết $$P = \sqrt{(x + 2)^2 + (y + 1)^2} = MN$$, với $$N(-2; -1)$$ cố định và $$M(x; y)$$ chạy trên đoạn thẳng $$AB$$ thuộc đường thẳng $$x - y = 2$$, trong đó $$A(0; -2)$$ và $$B(4; 2)$$.

Chân đường vuông góc $$H$$ hạ từ $$N$$ xuống đường thẳng $$x - y = 2$$ có tọa độ $$H\left(-\frac{1}{2}; -\frac{5}{2}\right)$$, nằm ngoài đoạn $$AB$$ (vì $$-\frac{1}{2} < 0$$). Do đó $$NM$$ đồng biến theo $$x \in [0; 4]$$, suy ra:

- $$\min P = NA = \sqrt{5}$$, đạt khi $$x = 0, y = -2$$.
- $$\max P = NB = 3\sqrt{5}$$, đạt khi $$x = 4, y = 2$$.

### 2. Điểm di động thuộc đường tròn hoặc cung tròn

**Thí dụ 3.** Cho $$x, y \in \mathbb{R}$$ thỏa mãn $$(x - 3)^2 + (y - 2)^2 = 1$$. Tìm GTNN, GTLN của $$P = \sqrt{x^2 + y^2}$$.

**Lời giải.** Điểm $$M(x; y)$$ chạy trên đường tròn $$(C)$$ tâm $$I(3; 2)$$, bán kính $$R = 1$$. Ta có $$OI = \sqrt{13} > R$$, nên $$OI - R \le OM \le OI + R$$. Vậy $$\min P = \sqrt{13} - 1$$ và $$\max P = \sqrt{13} + 1$$.

**Thí dụ 4.** Cho $$x, y \in \mathbb{R}$$ thỏa mãn $$(x + 5)^2 + y^2 = 4$$ và $$y \ge 0$$. Tìm GTNN, GTLN của

$$
P = \frac{x^2 + y^2}{2} - 3x - 4y + 15.
$$

**Lời giải.** Ta biến đổi:

$$
P = \frac{(x - 3)^2 + (y - 4)^2 + 5}{2} = \frac{MN^2 + 5}{2},
$$

với $$N(3; 4)$$ và $$M(x; y)$$ thuộc nửa đường tròn phía trên tâm $$I(-5; 0)$$, bán kính $$R = 2$$ (hai đầu mút $$A(-7; 0)$$ và $$B(-3; 0)$$).

Ta có $$IN = \sqrt{8^2 + 4^2} = 4\sqrt{5}$$. Giao điểm của đoạn $$IN$$ với đường tròn nằm trên nửa trên ($$y > 0$$), nên $$\min MN = IN - R = 4\sqrt{5} - 2$$. Mặt khác $$NA = \sqrt{10^2 + 4^2} = 2\sqrt{29}$$ và $$NB = \sqrt{6^2 + 4^2} = 2\sqrt{13}$$, nên $$\max MN = NA = 2\sqrt{29}$$. Suy ra:

$$
\min P = \frac{(4\sqrt{5} - 2)^2 + 5}{2} = \frac{89 - 16\sqrt{5}}{2}, \qquad \max P = \frac{116 + 5}{2} = \frac{121}{2}.
$$

---

## Mô hình 2. Hai điểm cùng di động

### 1. Một điểm thuộc đường thẳng (hoặc đoạn/tia), một điểm thuộc đường tròn

**Thí dụ 5.** Cho $$x, y, z, t \in \mathbb{R}$$ thỏa mãn $$y - x = 2$$, $$(z - 6)^2 + (t - 3)^2 = 4$$ và $$0 \le x \le z \le 8$$. Tìm GTNN, GTLN của

$$
P = \sqrt{(x - z)^2 + (y - t)^2 + 1}.
$$

**Lời giải.** Xét $$M(x; y)$$ thuộc đoạn thẳng $$AB$$ trên $$\Delta: x - y + 2 = 0$$ ($$x \in [0; 8]$$) và $$N(z; t)$$ thuộc đường tròn $$(C)$$ tâm $$I(6; 3)$$, bán kính $$R = 2$$. Khi đó $$P = \sqrt{MN^2 + 1}$$.

- Khoảng cách $$d(I; \Delta) = \frac{\lvert 6 - 3 + 2 \rvert}{\sqrt{2}} = \frac{5\sqrt{2}}{2} > 2$$, chân đường vuông góc hạ từ $$I$$ lên $$\Delta$$ thuộc đoạn $$AB$$. Do đó $$\min MN = \frac{5\sqrt{2}}{2} - 2$$, suy ra:

$$
\min P = \sqrt{\left(\frac{5\sqrt{2}}{2} - 2\right)^2 + 1} = \frac{\sqrt{70 - 40\sqrt{2}}}{2}.
$$

- So sánh khoảng cách từ $$I$$ tới hai đầu mút $$A(0; 2)$$ và $$B(8; 10)$$: $$IA = \sqrt{37}$$, $$IB = \sqrt{53}$$ (lưu ý ràng buộc $$x \le z$$, xét miền đạt cực đại tại $$A(0; 2)$$ cho $$IA = \sqrt{37}$$), thu được $$\max MN = \sqrt{37} + 2$$ và $$\max P = \sqrt{(\sqrt{37} + 2)^2 + 1} = \sqrt{42 + 4\sqrt{37}}$$.

**Thí dụ 6.** Cho các số thực $$a, b, c, d$$ với $$b \in [0; 2], a \ge 0$$ thỏa mãn:

$$
\frac{a^3 + 3a}{8b^3 + 12b^2 + 12b + 4} = 3^{2b - a + 1}, \qquad (c - 3)^2 + (d + 3)^2 = 4.
$$

Tìm GTNN, GTLN của $$P = \sqrt{(b - c)^2 + (a - d)^2}$$.

**Lời giải.** Phương trình thứ nhất tương đương:

$$
(a^3 + 3a) \cdot 3^a = \left[(2b + 1)^3 + 3(2b + 1)\right] \cdot 3^{2b + 1}.
$$

Hàm $$g(t) = (t^3 + 3t) \cdot 3^t$$ đồng biến trên $$[0; +\infty)$$, nên $$a = 2b + 1$$.

Gọi $$M(b; a)$$ thuộc đoạn thẳng $$AB$$ trên $$\Delta: 2x - y + 1 = 0$$ với $$A(0; 1), B(2; 5)$$, và $$N(c; d)$$ thuộc đường tròn $$(C)$$ tâm $$I(3; -3)$$, bán kính $$R = 2$$. Khi đó $$P = MN$$.

Ta có $$IA = 5$$, $$IB = \sqrt{65}$$ và hình chiếu của $$I$$ lên $$\Delta$$ nằm ngoài đoạn $$AB$$ về phía $$A$$, nên:

- $$\min P = IA - R = 5 - 2 = 3$$.
- $$\max P = IB + R = \sqrt{65} + 2$$.

**Thí dụ 7.** Cho $$a, b, c, d$$ thỏa mãn $$\log_{a^2 + b^2 + 20}(6a - 8b - 4) = 1$$ và $$\sqrt{c^2 + c + \log_2\frac{c}{d} - 7} = \sqrt{2(2d^2 + d - 3)}$$. Đặt $$e = c - 1$$ và $$P = \sqrt{(a - e)^2 + (b - d)^2}$$. Biết $$\min P = \sqrt{u} + v$$ ($$u, v \in \mathbb{Z}$$), tính $$u \cdot v$$.

**Lời giải.** Từ điều kiện đầu: $$a^2 + b^2 + 20 = 6a - 8b - 4 \Leftrightarrow (a - 3)^2 + (b + 4)^2 = 1$$, nên $$M(a; b)$$ thuộc đường tròn $$(C)$$ tâm $$I(3; -4)$$, bán kính $$R = 1$$.

Từ điều kiện thứ hai (với $$c, d > 0$$ và $$2d^2 + d - 3 \ge 0 \Leftrightarrow d \ge 1$$):

$$
c^2 + c + \log_2 c = (2d)^2 + 2d + \log_2(2d) \Leftrightarrow c = 2d.
$$

Vì $$e = c - 1$$ nên $$d = \frac{e + 1}{2}$$ với $$d \ge 1$$, tức điểm $$N(e; d)$$ thuộc tia $$AB$$ trên đường thẳng $$\Delta: y = \frac{x + 1}{2}$$ xuất phát từ $$A(1; 1)$$.

Hình chiếu vuông góc $$H$$ của $$I(3; -4)$$ xuống $$\Delta$$ là nghiệm hệ $$y = \frac{x+1}{2}$$ và $$2x + y - 2 = 0$$, được $$H\left(\frac{3}{5}; \frac{4}{5}\right)$$ nằm ngoài tia $$AB$$ (vì $$y_H = \frac{4}{5} < 1$$). Do đó $$IN \ge IA$$, suy ra:

$$
\min P = IA - R = \sqrt{(1 - 3)^2 + (1 + 4)^2} - 1 = \sqrt{29} - 1.
$$

Vậy $$u = 29, v = -1$$, suy ra $$u \cdot v = -29$$.

### 2. Một điểm thuộc đường thẳng, một điểm thuộc parabol

**Thí dụ 8.** Cho hàm số $$f(x)$$ liên tục trên $$[0; +\infty)$$, có đạo hàm $$f'(x) = \frac{16}{9}x - \frac{8}{3}$$ ($$\forall x \in [0; +\infty)$$) và $$f(3) = 3$$. Xét các số thực $$a, b$$ thỏa mãn $$2a - 3b - 6 = 0$$. Tìm GTNN của

$$
P = \sqrt{(x - a)^2 + [b - f(x)]^2}.
$$

**Lời giải.** Ta có:

$$
f(x) = \int \left(\frac{16}{9}x - \frac{8}{3}\right)dx = \frac{8}{9}x^2 - \frac{8}{3}x + C.
$$

Từ $$f(3) = 3$$ suy ra $$C = 3$$, nên $$f(x) = \frac{8}{9}x^2 - \frac{8}{3}x + 3$$.

Trong mặt phẳng $$Oxy$$, gọi $$A(x; f(x))$$ thuộc parabol $$(P): y = \frac{8}{9}x^2 - \frac{8}{3}x + 3$$ và $$B(a; b)$$ thuộc đường thẳng $$\Delta: 2x - 3y - 6 = 0$$. Khi đó $$P = AB$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art07-fig01.svg' | relative_url }}" alt="Khoảng cách từ parabol tới đường thẳng ở Thí dụ 8">
  <figcaption>Hình 1. GTNN của \(AB\) bằng khoảng cách giữa \(\Delta\) và tiếp tuyến \(\Delta' \parallel \Delta\) của \((P)\).</figcaption>
</figure>

$$AB$$ nhỏ nhất khi $$A$$ là tiếp điểm của tiếp tuyến $$\Delta'$$ của $$(P)$$ song song với $$\Delta$$. Điều kiện $$\Delta' \parallel \Delta$$ là $$f'(x_0) = \frac{2}{3} \Leftrightarrow \frac{16}{9}x_0 - \frac{8}{3} = \frac{2}{3} \Leftrightarrow x_0 = \frac{15}{8}$$.

Khi đó phương trình $$\Delta'$$ là $$2x - 3y - \frac{3}{8} = 0$$, và:

$$
\min P = d(\Delta; \Delta') = \frac{\left\lvert \frac{3}{8} - 6 \right\rvert}{\sqrt{2^2 + (-3)^2}} = \frac{45\sqrt{13}}{104}.
$$

---

## Mô hình 3. Hai điểm di động và một điểm cố định – Bài toán "đường gấp khúc"

**Thí dụ 9.** Xét các số thực $$a, b, c$$ sao cho $$b = a + 1$$. Tìm GTNN của biểu thức

$$
P = \sqrt{a^2 + b^2} + \sqrt{c^2 + 4} + \sqrt{(a - 2)^2 + (b - c)^2}.
$$

**Lời giải.** Gọi $$M(a; b)$$ thuộc $$\Delta: x - y + 1 = 0$$ và $$N(2; c)$$ thuộc $$\Delta': x = 2$$. Khi đó $$P = OM + ON + MN$$.

Lấy $$O'$$ đối xứng với $$O$$ qua $$\Delta$$ và $$O''$$ đối xứng với $$O$$ qua $$\Delta'$$. Ta tính được $$O'(-1; 1)$$ và $$O''(4; 0)$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art07-fig02.svg' | relative_url }}" alt="Phép đối xứng đường gấp khúc Thí dụ 9">
  <figcaption>Hình 2. Biến đổi \(OM + MN + ON = O'M + MN + NO'' \ge O'O''\).</figcaption>
</figure>

Áp dụng bất đẳng thức tam giác hai lần liên tiếp:

$$
P = O'M + MN + NO'' \ge O'N + NO'' \ge O'O'' = \sqrt{(4 + 1)^2 + (0 - 1)^2} = \sqrt{26}.
$$

Dấu bằng xảy ra khi $$O', M, N, O''$$ thẳng hàng theo thứ tự đó. Vậy $$\min P = \sqrt{26}$$.

**Thí dụ 10\*.** Cho hàm số $$f(x)$$ có đạo hàm cấp 1 liên tục trên $$\mathbb{R}$$, đạo hàm luôn là hằng số dương, đồ thị đi qua gốc tọa độ và $$f(1) = \frac{1}{3}$$. Xét các số thực $$a, b$$ thỏa mãn:

$$
2 \cdot 2^a - \left(\frac{2}{2^b}\right)^2 + a^3 + 3a(a + 1) - 24b(b - 1) = 7 - 8b^3.
$$

Tìm GTNN của

$$
Q = \sqrt{10x^2 + 48x + 90} + 3\sqrt{5b^2 - 18b + 17} + \sqrt{10x^2 + 45b^2 + 30xb - 18x - 36b + 9}.
$$

**Lời giải.**
- *Xử lý $$f(x)$$:* Vì $$f'(x) = m > 0$$, $$f(0) = 0$$ và $$f(1) = \frac{1}{3}$$ nên $$f(x) = \frac{x}{3}$$, hay $$x - 3f(x) = 0$$.
- *Xử lý $$a, b$$:* Đẳng thức giả thiết tương đương:

$$
2^{a + 1} + (a + 1)^3 = 2^{2 - 2b} + (2 - 2b)^3.
$$

Hàm $$g(t) = 2^t + t^3$$ đồng biến trên $$\mathbb{R}$$, nên $$a + 1 = 2 - 2b \Leftrightarrow a = 1 - 2b$$ hay $$a + 2b - 1 = 0$$.

- *Biến đổi $$Q$$:* Tách thành tổng các bình phương trong từng căn bậc hai:

$$
Q = 3\left[\sqrt{(x + 3)^2 + \left(\frac{x}{3} - 1\right)^2} + \sqrt{(4 - 2b)^2 + (b - 1)^2} + \sqrt{(x + 2b - 1)^2 + \left(\frac{x}{3} - b\right)^2}\right].
$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art07-fig03.svg' | relative_url }}" alt="Phép đối xứng trong Thí dụ 10">
  <figcaption>Hình 3. Đưa \(Q = 3(AC + AB + BC)\) về đường gấp khúc \(A''C + CB + BA'\).</figcaption>
</figure>

Đặt $$A(-3; 1)$$ cố định, $$C(x; f(x))$$ chạy trên $$\Delta: x - 3y = 0$$, và $$B(a; b)$$ chạy trên $$\Delta': x + 2y - 1 = 0$$ (với $$a = 1 - 2b$$, nên $$a + 3 = 4 - 2b$$ và $$x - a = x + 2b - 1$$). Khi đó $$Q = 3(AC + AB + BC)$$.

Lấy $$A'$$ đối xứng với $$A$$ qua $$\Delta'$$ (chân đường vuông góc $$H\left(-\frac{13}{5}; \frac{9}{5}\right)$$) và $$A''$$ đối xứng với $$A$$ qua $$\Delta$$ (chân đường vuông góc $$K\left(-\frac{12}{5}; -\frac{4}{5}\right)$$).

Ta có $$Q = 3(A''C + CB + BA') \ge 3A'A''$$. Vì $$HK$$ là đường trung bình của $$\triangle AA'A''$$, ta có $$A'A'' = 2HK = \frac{2\sqrt{170}}{5}$$. Vậy $$\min Q = \frac{6\sqrt{170}}{5}$$.

---

## Tổng hợp – Ứng dụng phương pháp

**Bài 1 (THPT 2020).** Xét tất cả các số thực $$x, y$$ thỏa mãn $$2^{x^2 + y^2 + 1} \le (x^2 + y^2 - 2x + 2) \cdot 4^x$$. Tìm GTLN của biểu thức $$P = \frac{8x + 4}{2x - y + 1}$$.

**Lời giải.** Bất phương trình tương đương $$2^{(x - 1)^2 + y^2} \le (x - 1)^2 + y^2 + 1$$. Đặt $$t = (x - 1)^2 + y^2 \ge 0$$, ta được $$2^t - (t + 1) \le 0$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art07-fig04.svg' | relative_url }}" alt="Đồ thị y=2^x và y=x+1 trong Bài 1">
  <figcaption>Hình 4. So sánh đồ thị \(y = 2^t\) và \(y = t + 1\) suy ra \(0 \le t \le 1\).</figcaption>
</figure>

Suy ra $$0 \le t \le 1$$, tức điểm $$(x; y)$$ thuộc hình tròn $$(C)$$ tâm $$I(1; 0)$$, bán kính $$R = 1$$.

Biến đổi $$P = \frac{8x + 4}{2x - y + 1} \Rightarrow \Delta: (2P - 8)x - Py + P - 4 = 0$$. Điều kiện để $$(C)$$ và $$\Delta$$ có điểm chung là:

$$
d(I; \Delta) \le 1 \Leftrightarrow \frac{\lvert 3P - 12 \rvert}{\sqrt{(2P - 8)^2 + P^2}} \le 1 \Leftrightarrow 5 - \sqrt{5} \le P \le 5 + \sqrt{5}.
$$

Vậy $$\max P = 5 + \sqrt{5}$$.

**Bài 2 (THPT 2022).** Xét tất cả các số thực $$x, y$$ sao cho $$a^{4x - \log_5 a^2} \le 25^{40 - y^2}$$ với mọi số thực dương $$a$$. Tìm GTLN của $$P = x^2 + y^2 + x - 3y$$.

**Lời giải.** Lấy logarit cơ số $$5$$ hai vế và đặt $$t = \log_5 a \in \mathbb{R}$$, bất đẳng thức trở thành:

$$
t^2 - 2xt + 40 - y^2 \ge 0, \quad \forall t \in \mathbb{R} \Leftrightarrow \Delta' \le 0 \Leftrightarrow x^2 + y^2 \le 40.
$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art07-fig05.svg' | relative_url }}" alt="Hai đường tròn (C) và (C') trong Bài 2">
  <figcaption>Hình 5. Đường tròn \((C')\) có bán kính lớn nhất khi tiếp xúc trong với \((C)\).</figcaption>
</figure>

Miền nghiệm là hình tròn $$(C)$$ tâm $$O(0; 0)$$, bán kính $$R = 2\sqrt{10}$$. Mặt khác:

$$
\left(x + \frac{1}{2}\right)^2 + \left(y - \frac{3}{2}\right)^2 = P + \frac{5}{2}
$$

là đường tròn $$(C')$$ tâm $$I\left(-\frac{1}{2}; \frac{3}{2}\right)$$, bán kính $$R' = \sqrt{P + \frac{5}{2}}$$ (với $$P > -\frac{5}{2}$$). Để $$(C)$$ và $$(C')$$ có điểm chung:

$$
R' \le R + OI \Leftrightarrow \sqrt{P + \frac{5}{2}} \le 2\sqrt{10} + \frac{\sqrt{10}}{2} = \frac{5\sqrt{10}}{2} \Leftrightarrow P \le 60.
$$

Vậy $$\max P = 60$$.

**Bài 3.** Xét các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 - 2x - 6y + 9 = 0$$. Tìm GTNN, GTLN của $$P = \frac{x - 2y + 3}{2x - y + 4}$$.

**Lời giải.** Giả thiết là đường tròn $$(C): (x - 1)^2 + (y - 3)^2 = 1$$ tâm $$I(1; 3)$$, $$R = 1$$; biểu thức $$P$$ cho đường thẳng $$\Delta: (2P - 1)x + (2 - P)y - 3 + 4P = 0$$. Điều kiện $$d(I; \Delta) \le 1$$:

$$
\frac{\lvert 3P + 2 \rvert}{\sqrt{5P^2 - 8P + 5}} \le 1 \Leftrightarrow 4P^2 + 20P - 1 \le 0 \Leftrightarrow \frac{-5 - \sqrt{26}}{2} \le P \le \frac{-5 + \sqrt{26}}{2}.
$$

Vậy $$\max P = \frac{-5 + \sqrt{26}}{2}$$ và $$\min P = \frac{-5 - \sqrt{26}}{2}$$.

**Bài 4 (TH&TT, phát triển bài 3).** Xét các số thực $$a, b$$ thỏa mãn $$a^2 + 5b^2 + 4ab + 2a - 4 = 0$$. Tìm GTLN và GTNN của $$T = \frac{2a - b + 1}{a + b - 2}$$.

**Lời giải.** Ta viết lại giả thiết thành $$(a + 2b + 1)^2 + (b - 2)^2 = 9$$. Đặt $$x = a + 2b + 1$$, $$y = b - 2$$, suy ra $$a = x - 2y - 5$$, $$b = y + 2$$. Khi đó $$x^2 + y^2 = 9$$ (đường tròn tâm $$O(0; 0)$$, $$R = 3$$) và:

$$
T = \frac{2x - 5y - 11}{x - y - 5} \Leftrightarrow (T - 2)x + (5 - T)y - 5T + 11 = 0.
$$

Điều kiện đường thẳng cắt đường tròn là:

$$
d(O; \Delta) \le 3 \Leftrightarrow \frac{\lvert -5T + 11 \rvert}{\sqrt{(T - 2)^2 + (5 - T)^2}} \le 3 \Leftrightarrow 7T^2 + 16T - 140 \le 0 \Leftrightarrow \frac{-8 - 6\sqrt{29}}{7} \le T \le \frac{-8 + 6\sqrt{29}}{7}.
$$

Vậy $$\max T = \frac{-8 + 6\sqrt{29}}{7}$$ và $$\min T = \frac{-8 - 6\sqrt{29}}{7}$$.
