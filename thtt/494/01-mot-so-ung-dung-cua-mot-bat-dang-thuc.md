---
layout: thtt_article
title: "Một số ứng dụng của một bất đẳng thức"
slug: 01-mot-so-ung-dung-cua-mot-bat-dang-thuc
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du số 1, Bắc Ninh)"
issue: 494
month: "08"
year: 2018
magazine_pages: "1–4"
pages: [3, 4, 5, 6]
lang: vi
permalink: /thtt/494/01-mot-so-ung-dung-cua-mot-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/494/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

**Nội dung bất đẳng thức như sau:** Cho $t, m, g, h$ là các số thực thỏa mãn $t \le m; g \le h$ và $0 < (m + g)(m + h)$. Khi đó:

$$\frac{t + g}{m + g} \le \frac{t + h}{m + h}. \qquad (*)$$

**Chứng minh.** Ta có: $(*) \Leftrightarrow \dfrac{t + g}{m + g} - \dfrac{t + h}{m + h} \le 0$

$$\Leftrightarrow \frac{(t + g)(m + h) - (t + h)(m + g)}{(m + g)(m + h)} \le 0 \Leftrightarrow \frac{th + mg - mh - tg}{(m + g)(m + h)} \le 0 \Leftrightarrow \frac{(m - t)(g - h)}{(m + g)(m + h)} \le 0$$

(luôn đúng). Đẳng thức xảy ra khi và chỉ khi $t = m$ hoặc $g = h$.

Sau đây là một số ứng dụng của bất đẳng thức $(*)$. Đặc biệt việc kiểm tra điều kiện $0 < (m + g)(m + h)$ trong các thí dụ xin dành cho bạn đọc.

## Ứng dụng 1. Chứng minh bất đẳng thức

### Thí dụ 1
*Cho $x, y, z$ là các số thực dương. Chứng minh rằng:*

$$\frac{3x^3 + xy^2}{3x^2 + 2xy + 3y^2} + \frac{3y^3 + yz^2}{3y^2 + 2yz + 3z^2} + \frac{3z^3 + zx^2}{3z^2 + 2zx + 3x^2} \ge \frac{x^2 + y^2}{2x + 2y} + \frac{y^2 + z^2}{2y + 2z} + \frac{z^2 + x^2}{2z + 2x}.$$

**Lời giải.** Ta có: $(x - y)^2 \ge 0 \Rightarrow x^2 + y^2 \ge 2xy$. Áp dụng BĐT $(*)$ với $t = 2x^2 < m = 2x^2 + 2xy + 2y^2$ và $g = 2xy \le h = x^2 + y^2$, ta có:

$$\frac{3x^2 + y^2}{3x^2 + 2xy + 3y^2} = \frac{2x^2 + x^2 + y^2}{2x^2 + 2xy + 2y^2 + x^2 + y^2} \ge \frac{2x^2 + 2xy}{2x^2 + 2xy + 2y^2 + 2xy} = \frac{2x(x + y)}{2(x + y)^2} = \frac{x}{x + y}.$$

Do đó $\dfrac{3x^2 + y^2}{3x^2 + 2xy + 3y^2} \ge \dfrac{x}{x + y}$. Nhân hai vế của BĐT trên với $x$ ta được

$$\frac{3x^3 + xy^2}{3x^2 + 2xy + 3y^2} \ge \frac{x^2}{x + y}. \qquad (1)$$

Đẳng thức của $(1)$ xảy ra khi và chỉ khi $x = y$. Tương tự ta có

$$\frac{3y^3 + yz^2}{3y^2 + 2yz + 3z^2} \ge \frac{y^2}{y + z}, \quad (2) \qquad \frac{3z^3 + zx^2}{3z^2 + 2zx + 3x^2} \ge \frac{z^2}{z + x}. \quad (3)$$

Cộng vế với vế $(1)$, $(2)$ và $(3)$ ta được:

$$\frac{3x^3 + xy^2}{3x^2 + 2xy + 3y^2} + \frac{3y^3 + yz^2}{3y^2 + 2yz + 3z^2} + \frac{3z^3 + zx^2}{3z^2 + 2zx + 3x^2} \ge P \qquad (4)$$

với $P = \dfrac{x^2}{x + y} + \dfrac{y^2}{y + z} + \dfrac{z^2}{z + x}$. Xét $Q = \dfrac{y^2}{x + y} + \dfrac{z^2}{y + z} + \dfrac{x^2}{z + x}$. Ta có:

$$P - Q = \frac{x^2 - y^2}{x + y} + \frac{y^2 - z^2}{y + z} + \frac{z^2 - x^2}{z + x} = x - y + y - z + z - x = 0.$$

$$P + Q = \frac{x^2 + y^2}{x + y} + \frac{y^2 + z^2}{y + z} + \frac{z^2 + x^2}{z + x}.$$

Suy ra $P = Q = \dfrac{x^2 + y^2}{2x + 2y} + \dfrac{y^2 + z^2}{2y + 2z} + \dfrac{z^2 + x^2}{2z + 2x}$ $(5)$.

Từ $(4)$, $(5)$ suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

### Thí dụ 2
*Cho $a, b, c$ là các số thực không âm. Chứng minh rằng:*

$$\sqrt{\frac{a(2 + 3bc)}{2 + a^2 + 2bc}} + \sqrt{\frac{b(2 + 3ca)}{2 + b^2 + 2ca}} + \sqrt{\frac{c(2 + 3ab)}{2 + c^2 + 2ab}} \le \sqrt{3(a + b + c)}. \qquad (1)$$

**Lời giải.** Áp dụng BĐT Bunyakovsky dạng $x_1y_1 + x_2y_2 + x_3y_3 \le \sqrt{(x_1^2 + x_2^2 + x_3^2)(y_1^2 + y_2^2 + y_3^2)}$ ta được:

$$\text{VT}(1) = \sqrt{a}\cdot\sqrt{\frac{2 + 3bc}{2 + a^2 + 2bc}} + \sqrt{b}\cdot\sqrt{\frac{2 + 3ca}{2 + b^2 + 2ca}} + \sqrt{c}\cdot\sqrt{\frac{2 + 3ab}{2 + c^2 + 2ab}} \le \sqrt{(a + b + c)\cdot H} \qquad (2)$$

với $H = \dfrac{2 + 3bc}{2 + a^2 + 2bc} + \dfrac{2 + 3ca}{2 + b^2 + 2ca} + \dfrac{2 + 3ab}{2 + c^2 + 2ab}$.

Ta có $\dfrac{2 + 3bc}{2 + a^2 + 2bc} = \dfrac{3}{2}\cdot\dfrac{4 + 6bc}{6 + 3a^2 + 6bc}$. Do $(b - c)^2 \ge 0 \Rightarrow 6bc \le 3(b^2 + c^2)$. Lại có $4 < 6 + 3a^2$. Áp dụng BĐT $(*)$ với $t = 4; m = 6 + 3a^2$ và $g = 6bc; h = 3(b^2 + c^2)$. Ta được

$$\frac{4 + 6bc}{6 + 3a^2 + 6bc} \le \frac{4 + 3b^2 + 3c^2}{6 + 3a^2 + 3b^2 + 3c^2} \Rightarrow \frac{2 + 3bc}{2 + a^2 + 2bc} \le \frac{4 + 3b^2 + 3c^2}{4 + 2a^2 + 2b^2 + 2c^2}. \qquad (3)$$

Tương tự

$$\frac{2 + 3ca}{2 + b^2 + 2ca} \le \frac{4 + 3c^2 + 3a^2}{4 + 2a^2 + 2b^2 + 2c^2}, \quad (4) \qquad \frac{2 + 3ab}{2 + c^2 + 2ab} \le \frac{4 + 3a^2 + 3b^2}{4 + 2a^2 + 2b^2 + 2c^2}. \quad (5)$$

Cộng vế với vế $(3)$, $(4)$, $(5)$ ta được $H \le \dfrac{12 + 6a^2 + 6b^2 + 6c^2}{4 + 2a^2 + 2b^2 + 2c^2} = 3 \quad (6)$.

Từ $(2)$ và $(6)$ suy ra $\text{VT}(1) \le \sqrt{3(a + b + c)}$.

## Ứng dụng 2. Tìm giá trị lớn nhất, nhỏ nhất

### Thí dụ 3
*Cho $a, b, c$ là các số thực thỏa mãn $0 \le a, b, c \le 1$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức*

$$P = \frac{5 + a}{7 + b + c} + \frac{5 + b}{7 + c + a} + \frac{5 + c}{7 + a + b}.$$

**Lời giải.** Áp dụng BĐT $(*)$:
- Với $t_1 = 4 + a < 6 + b + c = m_1; g_1 = a \le 1 = h_1$ ta được: $\dfrac{4 + a + a}{6 + b + c + a} \le \dfrac{4 + a + 1}{6 + b + c + 1} \quad (1)$.
- Với $t_2 = 5 + a < 7 + b + c = m_2; g_2 = 0 \le a = h_2$ ta được: $\dfrac{5 + a + 0}{7 + b + c + 0} \le \dfrac{5 + a + a}{7 + b + c + a} \quad (2)$.

Từ $(1)$ và $(2)$ ta có

$$\frac{4 + 2a}{6 + a + b + c} \le \frac{5 + a}{7 + b + c} \le \frac{5 + 2a}{7 + a + b + c}. \qquad (3)$$

Tương tự

$$\frac{4 + 2b}{6 + a + b + c} \le \frac{5 + b}{7 + c + a} \le \frac{5 + 2b}{7 + a + b + c}, \quad (4) \qquad \frac{4 + 2c}{6 + a + b + c} \le \frac{5 + c}{7 + a + b} \le \frac{5 + 2c}{7 + a + b + c}. \quad (5)$$

Cộng vế với vế $(3)$, $(4)$, $(5)$ ta được: $2 \le P \le \dfrac{15 + 2(a + b + c)}{7 + a + b + c}$.

Do $a, b, c \ge 0$ nên có: $a + b + c \ge 0$ suy ra $\dfrac{15 + 2(a + b + c)}{7 + a + b + c} = 2 + \dfrac{1}{7 + a + b + c} \le 2 + \dfrac{1}{7}$.

Vậy $\max P = \dfrac{15}{7} \Leftrightarrow a = b = c = 0$; $\min P = 2 \Leftrightarrow a = b = c = 1$.

## Ứng dụng 4. So sánh các số

### Thí dụ 4
*So sánh 2 số $\dfrac{6}{10^6}$ và $L = \dfrac{2^2 + 1}{2^2 + 3\cdot 2 + 4}\cdot\dfrac{3^2 + 1}{3^2 + 3\cdot 3 + 4}\dots\dfrac{98^2 + 1}{98^2 + 3\cdot 98 + 4}$.*

**Lời giải.** Với $k \ge 2$ thì $t = k^2 - 1 < k^2 + 3k + 2 = m$. Áp dụng BĐT $(*)$ với $g = 0 < 2 = h$ ta được:

$$\frac{k^2 + 1}{k^2 + 3\cdot k + 4} = \frac{k^2 - 1 + 2}{k^2 + 3\cdot k + 2 + 2} > \frac{k^2 - 1 + 0}{k^2 + 3\cdot k + 2 + 0} = \frac{(k - 1)(k + 1)}{(k + 1)(k + 2)} = \frac{k - 1}{k + 2}. \qquad (1)$$

Thay $k$ lần lượt bằng $2, 3, \dots, 98$ vào $(1)$ rồi nhân vế với vế các BĐT đó lại được

$$L > \frac{1}{4}\cdot\frac{2}{5}\cdot\frac{3}{6}\dots\frac{97}{100} = \frac{1\cdot 2\cdot 3}{98\cdot 99\cdot 100} > \frac{6}{10^6}.$$

Ngoài ra sử dụng BĐT $(*)$ với $t = k^2 < k^2 + 3k + 3 = m$ và $g = 1 < k = h$, ta có $\dfrac{k^2 + 1}{k^2 + 3\cdot k + 4} = \dfrac{k^2 + 1}{k^2 + 3\cdot k + 3 + 1} < \dfrac{k^2 + k}{k^2 + 3\cdot k + 3 + k} = \dfrac{k}{k + 3}$. Suy ra $L < \dfrac{2}{5}\cdot\dfrac{3}{6}\cdot\dfrac{4}{7}\dots\dfrac{98}{101} = \dfrac{2\cdot 3\cdot 4}{99\cdot 100\cdot 101} = \dfrac{2}{83325}$.

## Ứng dụng 5. Giải phương trình, hệ phương trình

### Thí dụ 5
*Giải phương trình*

$$\frac{x^2 + x + \dfrac{4}{x^2}}{3x^2 + 4x + 4 + \dfrac{4}{x^2}} + \frac{3x^2 + x - 8 + \dfrac{8}{x^2}}{4x^2 + 4x + \dfrac{8}{x^2}} = \frac{1}{2}.$$

**Lời giải.** ĐK: $x \neq 0$. PT đã cho tương đương với:

$$\frac{x + 4 + \left(x - \dfrac{2}{x}\right)^2}{2x^2 + 4x + 8 + \left(x - \dfrac{2}{x}\right)^2} + \frac{x^2 + x + 2\left(x - \dfrac{2}{x}\right)^2}{2x^2 + 4x + 8 + 2\left(x - \dfrac{2}{x}\right)^2} = \frac{1}{2}. \qquad (1)$$

Ta có $2\left(x + \dfrac{3}{4}\right)^2 + \dfrac{23}{8} > 0 \Rightarrow t_1 = x + 4 < 2x^2 + 4x + 8 = m_1$. Mà $h_1 = \left(x - \dfrac{2}{x}\right)^2 \ge 0 = g_1$.

Tương tự $\left(x + \dfrac{3}{2}\right)^2 + \dfrac{23}{4} > 0 \Rightarrow t_2 = x^2 + x < 2x^2 + 4x + 8 = m_2$. Lại có $h_2 = 2\left(x - \dfrac{2}{x}\right)^2 \ge 0 = g_2$.

Áp dụng BĐT $(*)$ ta có: $\text{VT}(1) \ge \dfrac{x + 4}{2x^2 + 4x + 8} + \dfrac{x^2 + x}{2x^2 + 4x + 8} = \dfrac{1}{2}$.

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} h_1 = g_1 \\ h_2 = g_2 \end{cases} \Leftrightarrow \left(x - \dfrac{2}{x}\right)^2 = 0 \Leftrightarrow x^2 = 2 \Leftrightarrow x = \pm\sqrt{2}$.

Vậy PT đã cho có 2 nghiệm $x = \pm\sqrt{2}$.

### Thí dụ 6
*Giải hệ phương trình*

$$\begin{cases} x^2 + y^2 + z^2 = 1 \\ \left(\dfrac{2 + 4yz}{3 + 4yz - 2x^2 + x^4}\right)^2 + \left(\dfrac{1 - 8x^4z^2 + 16z^4}{1 + 8x^4z^2 + 16z^4}\right)^2 = 1. \end{cases}$$

**Lời giải.** Dễ thấy $z = 0$ không thỏa mãn hệ PT đã cho. Xét $z \neq 0$ và do $x^2 + y^2 + z^2 = 1$ nên PT thứ hai của hệ PT đã cho trở thành:

$$\left(\frac{2x^2 + 2(y + z)^2}{1 + x^4 + 2(y + z)^2}\right)^2 + \left(\frac{\dfrac{1}{8z^2} + 2z^2 - x^4}{\dfrac{1}{8z^2} + 2z^2 + x^4}\right)^2 = 1. \qquad (1)$$

Do $(x^2 - 1)^2 \ge 0 \Rightarrow t_1 = 2x^2 \le 1 + x^4 = m_1$. Mà $h_1 = 2(y + z)^2 \ge 0 = g_1$. Áp dụng BĐT $(*)$ được:

$$\frac{2x^2 + 2(y + z)^2}{1 + x^4 + 2(y + z)^2} \ge \frac{2x^2}{1 + x^4} \ge 0. \qquad (2)$$

Do $x^4 \ge 0$ nên $t_2 = -x^4 \le x^4 = m_2$. Áp dụng BĐT Cauchy ta có: $h_2 = \dfrac{1}{8z^2} + 2z^2 \ge 2\sqrt{\dfrac{1}{8z^2}\cdot 2z^2} = 1 = g_2$. Áp dụng BĐT $(*)$ được:

$$\frac{\dfrac{1}{8z^2} + 2z^2 - x^4}{\dfrac{1}{8z^2} + 2z^2 + x^4} \ge \frac{1 - x^4}{1 + x^4}. \qquad (3)$$

Do $x^2 = 1 - y^2 - z^2 \le 1 \Rightarrow x^4 \le 1$. Vì thế $\dfrac{1 - x^4}{1 + x^4} \ge 0$. Từ $(2)$ và $(3)$ suy ra

$$\text{VT}(1) \ge \left(\frac{2x^2}{1 + x^4}\right)^2 + \left(\frac{1 - x^4}{1 + x^4}\right)^2 = 1.$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} x^2 + y^2 + z^2 = 1 \\ 2x^2 = 1 + x^4 \text{ hoặc } 2(y + z)^2 = 0 \\ -x^4 = x^4 \text{ hoặc } \dfrac{1}{8z^2} = 2z^2. \end{cases} \qquad \text{(I)}$$

Hệ PT (I) có 6 nghiệm $(x; y; z)$ là: $\left(0; \dfrac{\sqrt{2}}{2}; \dfrac{-\sqrt{2}}{2}\right)$; $\left(0; \dfrac{-\sqrt{2}}{2}; \dfrac{\sqrt{2}}{2}\right)$; $\left(\dfrac{\sqrt{2}}{2}; \dfrac{1}{2}; \dfrac{-1}{2}\right)$; $\left(\dfrac{\sqrt{2}}{2}; \dfrac{-1}{2}; \dfrac{1}{2}\right)$; $\left(\dfrac{-\sqrt{2}}{2}; \dfrac{1}{2}; \dfrac{-1}{2}\right)$; $\left(\dfrac{-\sqrt{2}}{2}; \dfrac{-1}{2}; \dfrac{1}{2}\right)$, và đó cũng là tất cả các nghiệm của hệ PT đã cho.

**Chú ý.** Nếu $t \ge m; g \le h$ và $0 < (m + g)(m + h)$ thì ta có $\dfrac{t + g}{m + g} \ge \dfrac{t + h}{m + h}$. Các ứng dụng của bất đẳng thức này cũng tương tự BĐT $(*)$.

## Bài tập

**Bài 1.** Cho $x, y, z$ là các số thực thỏa mãn $x^2 + y^2 + z^2 = 1$. Tìm giá trị nhỏ nhất của biểu thức:

$$\frac{x^2(1 - yz)}{(y - z)^2 + \sqrt{1 + 3x^2}} + \frac{y^2(1 - zx)}{(z - x)^2 + \sqrt{1 + 3y^2}} + \frac{z^2(1 - xy)}{(x - y)^2 + \sqrt{1 + 3z^2}}.$$

**Bài 2.** Cho $x, y, z \ge 0$ và $x + y + z = 1$. Chứng minh $\dfrac{x^5 + yz}{x^3 + y + z} + \dfrac{y^5 + zx}{y^3 + z + x} + \dfrac{z^5 + xy}{z^3 + x + y} \le 1 + xy + yz + zx$.

**Bài 3.** Cho biểu thức $P = \dfrac{2\cdot 1 + 1}{1^3 + 1^2 + 1} + \dfrac{2\cdot 2 + 1}{2^3 + 2^2 + 1} + \dots + \dfrac{2\cdot n + 1}{n^3 + n^2 + 1}$. Chứng minh rằng: $\dfrac{2n}{n + 1} \le P < \dfrac{3n}{n + 1}$.

**Bài 4.** So sánh hai số $\dfrac{1}{2}$ và $\dfrac{1}{2^3 - 2 - 1} + \dfrac{1}{3^3 - 3 - 1} + \dots + \dfrac{1}{99^3 - 99 - 1}$.

**Bài 5.** Giải phương trình:
a) $\dfrac{x^2 + 6 + 14\sqrt{x - 1}}{x^2 + x + 7 + 14\sqrt{x - 1}} = \dfrac{2x^2 + 2x + 4}{x^2 + 7x}$.
b) $\dfrac{2x^2 + x + 1 + \sqrt{2x^2 + 2x + 1}}{3x^2 - x + 5 + \sqrt{2x^2 + 2x + 1}} + \dfrac{x^2 + 4 + \sqrt{8x^2 + 8x + 4}}{3x^2 + 5 + \sqrt{8x^2 + 8x + 4}} = 1$.

**Bài 6.** Tìm các số thực dương $x, y, z$ thỏa mãn:

$$\begin{cases} xyz = 1 \\ \dfrac{x + (y - 8z)^2}{x + y + (y - 8z)^2} + \dfrac{y^2z + (z - x)^2}{1 + y^2z + (z - x)^2} = 1. \end{cases}$$

**Bài 7.** Cho $a, b, c$ là các số thực dương thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$. Tìm giá trị nhỏ nhất của biểu thức:

$$\frac{a^2 + b^2 + 2a}{(a + 1)^2 + (b + 1)^2} + \frac{b^2 + c^2 + 2b}{(b + 1)^2 + (c + 1)^2} + \frac{c^2 + a^2 + 2c}{(c + 1)^2 + (a + 1)^2}.$$

**Bài 8.** Giải hệ phương trình:

$$\begin{cases} x^4 + y^4 + z^4 = 2 \\ \dfrac{1 + x^4}{7 + \sqrt{2x^8 + 2y^8}} + \dfrac{1 + y^4}{7 + \sqrt{2x^8 + 2y^8}} = \dfrac{4 + z^4}{9}. \end{cases}$$

*Đính chính (TH&amp;TT):* Trên Tạp chí số 493, T7.2018, ở trang 11, cột trái: dòng 14 đã viết $p \ge 1$, cần sửa thành $p = 1$; dòng 17 đã viết $x + y + z \ge 1$, cần sửa thành $x + y + z = 1$ thì bài toán 5 mới đúng. Thành thật xin lỗi bạn đọc.
