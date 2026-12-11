---
layout: thtt_article
title: "Một số chú ý khi giải toán tìm cực trị đại số"
slug: "05-mot-so-chu-y-khi-giai-toan-tim-cuc-tri-dai-so"
section: "Dành cho Trung học cơ sở"
author: "Huỳnh Văn Trọng (Bình Định)"
issue: 271
month: "01"
year: 2000
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/271/05-mot-so-chu-y-khi-giai-toan-tim-cuc-tri-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong đại số, các bài toán cực trị có một vị trí khá quan trọng. Đã có rất nhiều tài liệu, sách, báo nói về vấn đề này. Bài này trình bày một số sai lầm thường thấy của học sinh khi tìm cực trị của biểu thức chứa biến và một vài dạng toán tìm cực trị đại số.

Xét biểu thức chứa biến $P(x), P(x, y)\dots$ Ta kí hiệu giá trị lớn nhất của biểu thức $P$ trên tập xác định của biến là $\text{GTLN}(P)$ hay $\max P$, còn giá trị nhỏ nhất của $P$ là $\text{GTNN}(P)$ hay $\min P$.

## I. Các kiến thức thường dùng

1. Cho $P = A + B$ thì $\max P = \max A + \max B$ ($\min P = \min A + \min B$), trong đó $A$ và $B$ là các biểu thức chứa các biến độc lập với nhau, hoặc nếu $A$ và $B$ chứa cùng biến thì cùng đạt GTLN (GTNN) tại một giá trị xác định $x = x_0$, tức là $\max P = P(x_0)$, $\max A = A(x_0)$, $\max B = B(x_0)$.

2. Cho $P = \dfrac{1}{A}$ với $A > 0$ thì $\max P = \dfrac{1}{\min A}$.

3. a) $\displaystyle\sum_{i=1}^{n} \bigl[f(x_i)\bigr]^{2k} + m \ge m$

   b) $M - \displaystyle\sum_{i=1}^{n} \bigl[f(x_i)\bigr]^{2k} \le M$

   với $\forall k \in \mathbb{N},\; m \in \mathbb{R},\; M \in \mathbb{R}$.

4. $A \ge 0$ thì $\max(A^2) = (\max A)^2$ và $\min(A^2) = (\min A)^2$.

5. Các dạng của bất đẳng thức Côsi:
   - a) $a + b \ge 2\sqrt{ab}$ ($a \ge 0, b \ge 0$); Đẳng thức xảy ra $\iff a = b$.
   - b) $\dfrac{a}{b} + \dfrac{b}{a} \ge 2$ ($ab > 0$); Đẳng thức xảy ra $\iff a = b$.

6. Bất đẳng thức Bunhiacốpxki:
   $$(ax + by)^2 \le (a^2 + b^2)(x^2 + y^2); \quad \text{Đẳng thức xảy ra} \iff ay = bx.$$

Cần chú ý rằng sau khi tìm được giá trị của biến để biểu thức $P$ đạt cực trị cần thử lại xem $P$ có đạt cực trị tại đúng giá trị đó không và giá trị đó của biến có thỏa mãn các điều kiện giả thiết không.

## II. Những sai sót thường gặp khi giải toán tìm cực trị đại số

### Bài toán 1
Giả sử hai số thực $x, y$ thỏa mãn $x > y$ và $xy = 1$. Tìm giá trị nhỏ nhất của biểu thức:
$$\frac{x^2 + y^2}{x - y}.$$

**Giải.** Ta có: $A = \dfrac{x^2 + y^2}{x - y} = \dfrac{(x - y)^2 + 2xy}{x - y}$.

Do $x > y$ và $xy = 1$ nên:
$$A = \frac{(x - y)^2}{x - y} + \frac{2xy}{x - y} = x - y + \frac{2}{x - y}.$$

Theo (5b), $A = \dfrac{x - y}{2} + \dfrac{2}{x - y} + \dfrac{x - y}{2} \ge 2 + \dfrac{x - y}{2} \quad (*)$.

Vậy $A$ có giá trị nhỏ nhất khi:
$$\frac{x - y}{2} + \frac{2}{x - y} = 2 \iff (x - y)^2 + 4 = 4(x - y) \iff (x - y)^2 - 4(x - y) + 4 = 0.$$
Giải phương trình được nghiệm là $x = 1 \pm \sqrt{2}$, $y = -1 \pm \sqrt{2} \implies \min A = \dfrac{x - y}{2} + 2 = \dfrac{2}{2} + 2 = 3$.

Bài giải trên là **sai**. Có thể biến đổi như sau:
$$A = x - y + \frac{2}{x - y} = \sqrt{2}\left(\frac{x - y}{\sqrt{2}} + \frac{\sqrt{2}}{x - y}\right) \ge 2\sqrt{2}.$$
Kết quả đúng là $\min A = 2\sqrt{2}$ khi $(x, y)$ là $\left(\dfrac{\sqrt{2} + \sqrt{6}}{2};\; \dfrac{-\sqrt{2} + \sqrt{6}}{2}\right)$ hoặc $\left(\dfrac{\sqrt{2} - \sqrt{6}}{2};\; \dfrac{-\sqrt{2} - \sqrt{6}}{2}\right)$ *(bản in ghi nhầm mẫu số $6$ ở tọa độ cuối)*.

Vậy sai lầm của bài giải trên là biến đổi đến $(*)$ thì $2 + \dfrac{x - y}{2}$ không phải là hằng số mà còn phụ thuộc vào biến $x, y$.

### Bài toán 2
Tìm giá trị nhỏ nhất của biểu thức:
$$P = x^4 + 2x^3 + 3x^2 + 2x + 1.$$

Có học sinh đã giải $P = (x^2 + x + 1)^2 \ge 0 \iff \min P = 0$. Điều này không xảy ra vì không có giá trị nào của $x$ làm cho $P(x) = 0$.

Có học sinh khác đã giải:
$$P = x^2(x^2 + 2x + 1) + 2x^2 + 2x + 1 = x^2(x + 1)^2 + 2\left(x + \frac{1}{2}\right)^2 + \frac{1}{2} \ge \frac{1}{2}$$
$$\implies \min P = \frac{1}{2} \text{ khi } x = -1;\; x = -\frac{1}{2}.$$

Dễ thấy cách giải này sai vì lúc đó $x$ đồng thời bằng $-1$ và bằng $-\dfrac{1}{2}$. Cách giải đúng như sau:

Vì $x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} \ge \dfrac{3}{4}$ mà $x^2 + x + 1 > 0$ nên $\min(x^2 + x + 1) = \dfrac{3}{4} \iff x = -\dfrac{1}{2}$. Vậy:
$$\min P = \left(\frac{3}{4}\right)^2 = \frac{9}{16} \iff x = -\frac{1}{2}.$$

### Bài toán 3
Tìm giá trị nhỏ nhất của biểu thức sau với $x \ge 0,\; y \ge 0$:
$$P = x - 2\sqrt{xy} + 3y - 2\sqrt{x} + 1977.$$

Có học sinh đã giải như sau:
$$P = \frac{1}{3}\Bigl[(\sqrt{x} - 3\sqrt{y})^2 + (\sqrt{x} - 2)^2 + (\sqrt{x} - 1)^2\Bigr] + \frac{5986}{3} \implies \min P = \frac{5986}{3}$$
(không thể đồng thời $x = 1$ và $x = 4$).

Cách giải đúng như sau:
$$3P = 3x - 6\sqrt{xy} + 9y - 6\sqrt{x} + 5931 \iff P = \frac{1}{3}\left[(\sqrt{x} - 3\sqrt{y})^2 + 2\left(\sqrt{x} - \frac{3}{2}\right)^2\right] + \frac{3951}{2} \ge \frac{3951}{2}$$
*(ghi chú: bản in ghi $5991$ và $\dfrac{3991}{2}$ do nhầm số hạng tự do $1997$ với $1977$).*
$$\implies \min P = \frac{3991}{2} \text{ (với } 1997\text{) khi } \begin{cases} \sqrt{x} - \dfrac{3}{2} = 0 \\ \sqrt{x} - 3\sqrt{y} = 0 \end{cases} \iff \begin{cases} x = \dfrac{9}{4} \\ y = \dfrac{1}{4}. \end{cases}$$

## III. Biến đổi một bài toán cực trị

Khi giải một bài toán tìm cực trị ta có thể quy về bài toán gốc đơn giản hơn, hoặc ngược lại từ một bài toán gốc có thể sáng tạo ra bài toán mới phức tạp hơn.

### Bài toán 1
Cho $x, y \in \mathbb{R}$ thỏa mãn điều kiện $x^2 + y^2 = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $x + y$.

**Giải.** Từ $(x + y)^2 = x^2 + y^2 + 2xy \le 2(x^2 + y^2) \le 2$ dẫn đến:
$$\max(x + y) = \sqrt{2} \iff x = y = \frac{\sqrt{2}}{2} \quad \text{và} \quad \min(x + y) = -\sqrt{2} \iff x = y = -\frac{\sqrt{2}}{2}.$$

Từ bài toán trên có thể biến đổi thành các bài toán khác như sau:

- **Bài toán 1.1.** Cho $x^2 + 4y^2 = 2$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $S = x + 2y$.
- **Bài toán 1.2.** Cho $4x^2 + 9y^2 = 2$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $S = 2x + 3y$ nếu $x \ge 0,\; y \ge 0$.

### Bài toán 2
Tìm giá trị lớn nhất của biểu thức: $A = \sqrt{x - 2} + \sqrt{4 - x}$.

**Hướng dẫn.** Xét $A^2$ với $2 \le x \le 4$.

- **Bài toán 2.1.** Tìm giá trị lớn nhất của biểu thức: $B = \sqrt{x - 2} \cdot \sqrt{6 - 2x}$.
  *Hướng dẫn.* $B$ xác định $\iff 2 \le x \le 3$; xét $B = \sqrt{2}\cdot \sqrt{x - 2}\cdot \sqrt{3 - x}$.
- **Bài toán 2.2.** Giải phương trình: $\sqrt{x - 2} + \sqrt{4 - x} = x^2 - 6x + 11$.
  *Giải.* Điều kiện: $2 \le x \le 4$. Từ bài toán 2, ta có: $\sqrt{x - 2} + \sqrt{4 - x} \le 2$. Mặt khác: $x^2 - 6x + 11 = (x - 3)^2 + 2 \ge 2$. Suy ra $x = 3$ là nghiệm duy nhất.

### Bài toán 3
Tìm giá trị lớn nhất của hàm số:
$$f(x, y, z) = \frac{yz\sqrt{x - 1} + xz\sqrt{y - 2} + xy\sqrt{z - 3}}{xyz}$$
trên miền $D = \{(x, y, z): x \ge 1,\; y \ge 2,\; z \ge 3\}$.

**Giải.**
$$f(x, y, z) = \frac{\sqrt{x - 1}}{x} + \frac{\sqrt{y - 2}}{y} + \frac{\sqrt{z - 3}}{z}.$$
Vận dụng bất đẳng thức Côsi cho từng biến:
$$\sqrt{x - 1}\cdot 1 \le \frac{x}{2} \implies \frac{\sqrt{x - 1}}{x} \le \frac{1}{2};$$
$$\sqrt{y - 2}\cdot \sqrt{2} \le \frac{y}{2} \implies \frac{\sqrt{y - 2}}{y} \le \frac{1}{2\sqrt{2}};$$
$$\sqrt{z - 3}\cdot \sqrt{3} \le \frac{z}{2} \implies \frac{\sqrt{z - 3}}{z} \le \frac{1}{2\sqrt{3}}.$$
Đẳng thức xảy ra khi $x = 2,\; y = 4,\; z = 6$. Do đó:
$$\max_{(x, y, z) \in D} f(x, y, z) = \frac{1}{2}\left(1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}}\right).$$

## Bài tập

**Bài 1.** Tìm giá trị nhỏ nhất của mỗi biểu thức sau:
- a) $A = \dfrac{x^4 + y^4}{x^2 - y^2}$ với $x > y$ và $xy = 1$.
- b) $B = x^4 - x^3 + \dfrac{9}{4}x^2 - x + 1$.
- c) $C = x - 2\sqrt{xy} + 2y - \sqrt{x}$ với $x \ge 0,\; y \ge 0$.

**Bài 2.** Tìm giá trị lớn nhất của biểu thức: $P = \sqrt{2x - 1}\cdot \sqrt{2 - x}$.

**Bài 3.** Giải phương trình: $\sqrt{x - 2} + \sqrt{4 - x} = 2 + \sqrt{(x - 2)(4 - x)}$.
