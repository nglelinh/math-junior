---
layout: thtt_article
title: "Bất đẳng thức Minkowski và một số ứng dụng trong giải toán Trung học cơ sở"
slug: 01-bat-dang-thuc-minkowski-va-mot-so-ung-dung-trong-giai-toan-thcs
section: "Dành cho Trung học cơ sở"
author: "Bùi Minh Trung (GV THCS Mỹ Long Nam, Trà Vinh)"
issue: 512
month: "02"
year: 2020
magazine_pages: "1–3, 19"
pages: [3, 4, 5, 21]
lang: vi
permalink: /thtt/512/01-bat-dang-thuc-minkowski-va-mot-so-ung-dung-trong-giai-toan-thcs/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

## I. Giới thiệu sơ lược về Minkowski

<figure class="thtt-fig thtt-portrait">
<img src="{{ '/public/thtt/512/photos/portrait-minkowski.webp' | relative_url }}" alt="Chân dung nhà toán học Hermann Minkowski">
<figcaption>Hermann Minkowski (1864–1909).</figcaption>
</figure>

*Hermann Minkowski* (sinh ngày 22 tháng 6 năm 1864 tại Kaunas, Litva – mất ngày 12 tháng 1 năm 1909 tại Göttingen) là một *nhà toán học Đức* gốc Litva, người đã phát triển *hình học của các số* và đã sử dụng phương pháp hình học để giải các bài toán khó trong *Lý thuyết số*, *Vật lý toán* và *Lý thuyết tương đối*.

*Hermann Minkowski* học ở Đại học *Berlin* và *Königsberg*, nơi ông nhận học vị tiến sĩ năm 1885 dưới sự hướng dẫn của *Ferdinand von Lindemann*. Khi còn là sinh viên tại Königsberg, năm 1883 ông đã được nhận giải thưởng toán học của Viện Hàn lâm khoa học Pháp cho các công trình về lý thuyết các *dạng toàn phương*.

*Hermann Minkowski* đã dạy tại Đại học Bonn, Göttingen, Königsberg và Zurich. Tại Viện Bách khoa Liên bang (Federal Polytechnic Institute), nay là *ETH Zurich*, ông là một trong những thầy giáo của *Einstein*.

## II. Bất đẳng thức Minkowski

- **Dạng tổng quát:** Cho hai bộ số thực $(a_1, a_2, \ldots, a_n)$ và $(b_1, b_2, \ldots, b_n)$ thì ta luôn có:

$$\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \cdots + \sqrt{a_n^2 + b_n^2} \ge \sqrt{(a_1 + a_2 + \cdots + a_n)^2 + (b_1 + b_2 + \cdots + b_n)^2}.$$

Đẳng thức xảy ra khi tồn tại $t \in \mathbb{R}$ sao cho $a_i = t \cdot b_i$ ($i = 1, 2, \ldots, n$) hoặc $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \cdots = \dfrac{a_n}{b_n}$ (với $b_i \ne 0$).

- **Dạng cụ thể:**
  - Cho hai bộ số thực $(a, b); (c, d)$, ta có:

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}.$$

Đẳng thức xảy ra khi tồn tại $k \in \mathbb{R}$ sao cho $a = kb, c = kd$ hoặc $\dfrac{a}{b} = \dfrac{c}{d}$ (với $bd \ne 0$).

  - Cho hai bộ số thực $(a, b, c); (d, e, f)$, ta có:

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} + \sqrt{e^2 + f^2} \ge \sqrt{(a + c + e)^2 + (b + d + f)^2}.$$

Đẳng thức xảy ra khi tồn tại $r \in \mathbb{R}$ sao cho $a = rb, c = rd, e = rf$ hoặc $\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f}$ (với $bdf \ne 0$).

Để chứng minh các BĐT trên ta có thể sử dụng BĐT Bunyakovsky.

## III. Một số ứng dụng của bất đẳng thức Minkowski

### 1. Giải phương trình

**Thí dụ 1.1.** *Giải phương trình:*

$$\sqrt{x^2 + 12x + 61} + \sqrt{x^2 - 14x + 113} = \sqrt{338}.$$

**Lời giải.** ĐK:

$$\begin{cases} x^2 + 12x + 61 \ge 0 \\ x^2 - 14x + 113 \ge 0 \end{cases} \Leftrightarrow \begin{cases} (x + 6)^2 + 25 \ge 0 \\ (x - 7)^2 + 64 \ge 0 \end{cases} \Leftrightarrow D = \mathbb{R}.$$

PT đã cho tương đương với:

$$\sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} = \sqrt{338}.$$

Áp dụng BĐT Minkowski ta được:

$$\text{VT} = \sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} \ge \sqrt{(x + 6 + 7 - x)^2 + (5 + 8)^2} = \sqrt{338} = \text{VP}.$$

Đẳng thức xảy ra khi:

$$(x + 6) \cdot 8 = 5(7 - x) \Leftrightarrow x = -1.$$

Do đó $x = -1$ là nghiệm duy nhất của PT.

**Thí dụ 1.2.** *Giải phương trình:*

$$\sqrt{8x^2 - 16x + 10} + \sqrt{2x^2 - 4x + 4} = \sqrt{7 - x^2 + 2x}.$$

**Lời giải.** ĐK:

$$\begin{cases} 8x^2 - 16x + 10 \ge 0 \\ 2x^2 - 4x + 4 \ge 0 \\ 7 - x^2 + 2x \ge 0 \end{cases} \Leftrightarrow \begin{cases} 8(x - 1)^2 + 2 \ge 0 \\ 2(x - 1)^2 + 2 \ge 0 \\ (x - 1)^2 \le 8 \end{cases} \Leftrightarrow 1 - 2\sqrt{2} \le x \le 1 + 2\sqrt{2}.$$

PT đã cho tương đương với:

$$\sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} = \sqrt{8 - (x - 1)^2} \quad (*).$$

Áp dụng BĐT Minkowski ta được:

$$\sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} \ge \sqrt{(2x - 1 + 2 - x)^2 + (3 - 2x + x)^2} = \sqrt{2x^2 - 4x + 10} = \sqrt{2(x - 1)^2 + 8} \ge \sqrt{8}.$$

Kết hợp với $(*)$ ta có:

$$\sqrt{8 - (x - 1)^2} \ge \sqrt{8} \Leftrightarrow 8 - (x - 1)^2 \ge 8 \Leftrightarrow (x - 1)^2 \le 0.$$

Đẳng thức xảy ra:

$$\Leftrightarrow \begin{cases} x - 1 = 0 \\ (2x - 1) \cdot x = (3 - 2x)(2 - x) \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ 2x^2 - x = 2x^2 - 7x + 6 \end{cases} \Leftrightarrow x = 1.$$

Vậy $x = 1$ là nghiệm duy nhất của PT đã cho.

### 2. Giải hệ phương trình

**Thí dụ 2.1.** *Giải hệ phương trình:*

$$\begin{cases} x^2 + xy + y^2 = 12 \\ \sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} = 2\sqrt{3} \end{cases}$$

**Lời giải.** Áp dụng BĐT Minkowski ta có:

$$\sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} = \sqrt{\left(1 - \frac{x}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}x\right)^2} + \sqrt{\left(\frac{y}{2} - 1\right)^2 + \left(\frac{\sqrt{3}}{2}y\right)^2}$$

$$\ge \sqrt{\left(1 - \frac{x}{2} + \frac{y}{2} - 1\right)^2 + \left(\frac{\sqrt{3}x}{2} + \frac{\sqrt{3}y}{2}\right)^2} = \sqrt{x^2 + xy + y^2} = 2\sqrt{3}.$$

Đẳng thức xảy ra khi:

$$\left(1 - \frac{x}{2}\right)\frac{\sqrt{3}}{2}y = \frac{\sqrt{3}}{2}x\left(\frac{y}{2} - 1\right) \Leftrightarrow x + y = xy,$$

kết hợp với PT đầu của hệ ta được $x = y = 2$.

Vậy nghiệm của hệ PT đã cho là $(x; y) = (2; 2)$.

**Thí dụ 2.2.** *Giải hệ phương trình:*

$$\begin{cases} \sqrt{x^2 + y^2} + \sqrt{\dfrac{1}{x^2} + \dfrac{1}{y^2}} = \dfrac{5\sqrt{2}}{2} \\ x - \sqrt{y - 2} = 2 \end{cases}$$

**Lời giải.** ĐK: $x \ge 2, y \ge 2$. Áp dụng BĐT Minkowski ta có:

$$\sqrt{x^2 + y^2} + \sqrt{\frac{1}{x^2} + \frac{1}{y^2}} \ge \sqrt{\left(x + \frac{1}{x}\right)^2 + \left(y + \frac{1}{y}\right)^2}.$$

Vì $x \ge 2, y \ge 2$ nên theo BĐT Cauchy:

$$x + \frac{1}{x} = \left(x + \frac{4}{x}\right) - \frac{3}{x} \ge 4 - \frac{3}{2} = \frac{5}{2}; \qquad y + \frac{1}{y} \ge \frac{5}{2}.$$

Suy ra:

$$\sqrt{\left(x + \frac{1}{x}\right)^2 + \left(y + \frac{1}{y}\right)^2} \ge \frac{5\sqrt{2}}{2}.$$

Do đó $\sqrt{x^2 + y^2} + \sqrt{\dfrac{1}{x^2} + \dfrac{1}{y^2}} \ge \dfrac{5\sqrt{2}}{2}$. Đẳng thức xảy ra khi $x = 2, y = 2$.

Thay vào PT thứ hai ta thấy thỏa mãn. Vậy nghiệm của hệ PT đã cho là $(x; y) = (2; 2)$.

### 3. Chứng minh bất đẳng thức

**Thí dụ 3.1.** *Cho $x, y, z \in \mathbb{R}$. Chứng minh rằng:*

$$\sqrt{x^2 - xy + y^2} + \sqrt{y^2 - yz + z^2} \ge \sqrt{z^2 + zx + x^2}.$$

**Lời giải.** Ta có:

$$x^2 - xy + y^2 = \left(\frac{\sqrt{3}}{2}x\right)^2 + \left(\frac{x}{2} - y\right)^2; \qquad y^2 - yz + z^2 = \left(\frac{\sqrt{3}}{2}z\right)^2 + \left(y - \frac{z}{2}\right)^2.$$

Áp dụng BĐT Minkowski ta được:

$$\text{VT} = \sqrt{\left(\frac{\sqrt{3}}{2}x\right)^2 + \left(\frac{x}{2} - y\right)^2} + \sqrt{\left(\frac{\sqrt{3}}{2}z\right)^2 + \left(y - \frac{z}{2}\right)^2} \ge \sqrt{\left(\frac{\sqrt{3}}{2}x + \frac{\sqrt{3}}{2}z\right)^2 + \left(\frac{x}{2} - \frac{z}{2}\right)^2} = \text{VP}.$$

**Thí dụ 3.2 (Đề thi vào ĐH Quốc gia Hà Nội, 2000).** *Cho $a, b, c > 0$ và $ab + bc + ca = abc$. Chứng minh rằng:*

$$\frac{\sqrt{b^2 + 2a^2}}{ab} + \frac{\sqrt{c^2 + 2b^2}}{bc} + \frac{\sqrt{a^2 + 2c^2}}{ca} \ge \sqrt{3}.$$

**Lời giải.** Áp dụng BĐT Minkowski ta có:

$$\text{VT} = \sqrt{\frac{1}{a^2} + \frac{2}{b^2}} + \sqrt{\frac{1}{b^2} + \frac{2}{c^2}} + \sqrt{\frac{1}{c^2} + \frac{2}{a^2}} \ge \sqrt{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 + \left(\frac{\sqrt{2}}{a} + \frac{\sqrt{2}}{b} + \frac{\sqrt{2}}{c}\right)^2}$$

$$= \sqrt{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \sqrt{3} = \text{VP}$$

(vì $a, b, c > 0$ và $ab + bc + ca = abc$ nên $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$).

**Thí dụ 3.3 (Đề thi tuyển sinh vào ĐH khối A, năm 2003).** *Cho $x, y, z > 0$ và $x + y + z \le 1$. Chứng minh rằng:*

$$P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

**Lời giải.** Áp dụng BĐT Minkowski ta được:

$$P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}.$$

Mặt khác theo BĐT Cauchy ta có:

$$(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 = 81(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 80(x + y + z)^2$$

$$\ge 2\sqrt{81 \cdot (x + y + z)^2 \cdot \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} - 80 \ge 82.$$

Vậy $P = \sqrt{x^2 + \dfrac{1}{x^2}} + \sqrt{y^2 + \dfrac{1}{y^2}} + \sqrt{z^2 + \dfrac{1}{z^2}} \ge \sqrt{82}$. Đẳng thức xảy ra khi $x = y = z = \dfrac{1}{3}$.

### 4. Tìm giá trị nhỏ nhất (GTNN) và giá trị lớn nhất (GTLN)

**Thí dụ 4.1.** *Tìm GTNN của biểu thức:*

$$Y = 2\sqrt{9x^2 - 6x + 2} + 3\sqrt{4x^2 + 4x + 2}.$$

**Lời giải.** Ta có:

$$Y = 2\sqrt{9x^2 - 6x + 2} + 3\sqrt{4x^2 + 4x + 2} = \sqrt{(2 - 6x)^2 + 2^2} + \sqrt{(6x + 3)^2 + 3^2}.$$

Sử dụng BĐT Minkowski, ta được:

$$Y = \sqrt{(2 - 6x)^2 + 2^2} + \sqrt{(6x + 3)^2 + 3^2} \ge \sqrt{(2 - 6x + 6x + 3)^2 + (2 + 3)^2} = 5\sqrt{2}.$$

Đẳng thức xảy ra khi $\dfrac{2 - 6x}{2} = \dfrac{6x + 3}{3} \Leftrightarrow x = 0$. Vậy $\min Y = 5\sqrt{2}$.

**Thí dụ 4.2.** *Cho $a, b, c$ là các số thực bất kì. Tìm GTNN của biểu thức:*

$$P = \sqrt{a^2 + (1 - b)^2} + \sqrt{b^2 + (1 - c)^2} + \sqrt{c^2 + (1 - a)^2}.$$

**Lời giải.** Sử dụng BĐT Minkowski, ta được:

$$P = \sqrt{a^2 + (1 - b)^2} + \sqrt{b^2 + (1 - c)^2} + \sqrt{c^2 + (1 - a)^2} \ge \sqrt{(a + b + c)^2 + (3 - a - b - c)^2}.$$

Mặt khác ta có:

$$(a + b + c)^2 + (3 - a - b - c)^2 = 2(a + b + c)^2 - 6(a + b + c) + 9 = 2\left(a + b + c - \frac{3}{2}\right)^2 + \frac{9}{2} \ge \frac{9}{2}.$$

Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{2}$. Vậy $\min P = \dfrac{3\sqrt{2}}{2}$.

**Thí dụ 4.3 (Trích đề thi tuyển sinh vào lớp 10, Hà Tĩnh năm học 2018 – 2019).** *Cho $a, b$ là các số thực thỏa mãn $(a + 2)(b + 2) = \dfrac{25}{4}$. Tìm GTNN của biểu thức:*

$$F = \sqrt{1 + a^4} + \sqrt{1 + b^4}.$$

**Lời giải.** Sử dụng BĐT Minkowski, ta có:

$$F = \sqrt{1 + a^4} + \sqrt{1 + b^4} = \sqrt{1 + (a^2)^2} + \sqrt{1 + (b^2)^2} \ge \sqrt{(1 + 1)^2 + (a^2 + b^2)^2} = \sqrt{(a^2 + b^2)^2 + 4}.$$

Theo giả thiết ta có:

$$(a + 2)(b + 2) = \frac{25}{4} \Leftrightarrow 2(a + b) + ab = \frac{9}{4}.$$

Từ đó ta xét các BĐT:

$$\begin{cases} 2\left(a - \dfrac{1}{2}\right)^2 + 2\left(b - \dfrac{1}{2}\right)^2 \ge 0 \\ ab \le \dfrac{a^2 + b^2}{2} \end{cases} \Leftrightarrow \begin{cases} 2(a + b) \le 2(a^2 + b^2) + 1 \\ ab \le \dfrac{a^2 + b^2}{2} \end{cases}.$$

Cộng theo vế hai BĐT trên với nhau, ta được:

$$\frac{9}{4} = 2(a + b) + ab \le \frac{5}{2}(a^2 + b^2) + 1 \Leftrightarrow a^2 + b^2 \ge \frac{1}{2} \Rightarrow F = \sqrt{1 + a^4} + \sqrt{1 + b^4} \ge \frac{\sqrt{17}}{2}.$$

Đẳng thức xảy ra khi $a = b = \dfrac{1}{2}$. Vậy $\min F = \dfrac{\sqrt{17}}{2}$.
