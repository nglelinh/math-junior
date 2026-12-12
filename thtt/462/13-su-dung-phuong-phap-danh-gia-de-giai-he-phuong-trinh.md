---
layout: thtt_article
title: "Sử dụng phương pháp đánh giá để giải hệ phương trình"
slug: "13-su-dung-phuong-phap-danh-gia-de-giai-he-phuong-trinh"
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Văn Quốc Tuấn (K112, Đại học Y Hà Nội)"
issue: 462
month: "12"
year: 2015
magazine_pages: "31–34"
pages: "31–34"
lang: vi
permalink: /thtt/462/13-su-dung-phuong-phap-danh-gia-de-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Diễn đàn dạy học Toán">
</figure>

Để giải hệ phương trình bằng phương pháp đánh giá, ta thường sử dụng hai bất đẳng thức cơ bản:

- **Bất đẳng thức Cauchy:** Với $n$ số thực không âm $a_1, a_2, \dots, a_n$, ta có $a_1 + a_2 + \dots + a_n \ge n\sqrt[n]{a_1 a_2 \cdots a_n}$. Dấu bằng xảy ra khi $a_1 = a_2 = \dots = a_n$.
- **Bất đẳng thức Bunhiacovsky:** Với hai bộ số $(a_1, a_2, \dots, a_n)$ và $(b_1, b_2, \dots, b_n)$, ta có $(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2$. Dấu bằng xảy ra khi tồn tại $t \in \mathbb{R}$ sao cho $a_i = t b_i$ (hoặc $b_i = t a_i$), $i = \overline{1, n}$.

**Thí dụ 1** *(ĐH – A – 2014).* *Giải hệ phương trình*

$$\begin{cases} x\sqrt{12 - y} + \sqrt{y(12 - x^2)} = 12 & (1) \\ x^3 - 8x - 1 = 2\sqrt{y - 2} & (2) \end{cases} \quad (x, y \in \mathbb{R}).$$

**Lời giải.** ĐK: $-2\sqrt{3} \le x \le 2\sqrt{3}$; $2 \le y \le 12$.

Với hai số thực $a, b$ bất kỳ ta có $\dfrac{a^2 + b^2}{2} \ge ab$ $(*)$. Áp dụng $(*)$ ta được:

$$\begin{cases} x\sqrt{12 - y} \le \dfrac{x^2 - y + 12}{2} \\ \sqrt{y(12 - x^2)} = \sqrt{y}\cdot\sqrt{12 - x^2} \le \dfrac{12 - x^2 + y}{2}. \end{cases}$$

Suy ra $x\sqrt{12 - y} + \sqrt{y(12 - x^2)} \le 12$, do đó $(1) \Leftrightarrow \begin{cases} x \ge 0 \\ y = 12 - x^2. \end{cases}$

Thay vào $(2)$ ta được:

$$x^3 - 8x - 1 = 2\sqrt{10 - x^2} \Leftrightarrow x^3 - 8x - 3 + 2(1 - \sqrt{10 - x^2}) = 0 \Leftrightarrow (x - 3)\left[x^2 + 3x + 1 + \frac{2(x + 3)}{1 + \sqrt{10 - x^2}}\right] = 0 \quad (3).$$

Do $x \ge 0 \Rightarrow x^2 + 3x + 1 + \dfrac{2(x + 3)}{1 + \sqrt{10 - x^2}} > 0$, nên $(3) \Leftrightarrow x = 3 \Rightarrow y = 3$ (thỏa mãn).

Vậy nghiệm của hệ PT là $(x; y) = (3; 3)$.

**Thí dụ 2.** *Giải hệ phương trình*

$$\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} & (1) \\ \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9} & (2). \end{cases}$$

**Lời giải.** ĐK: $0 \le x \le \dfrac{1}{2}$, $0 \le y \le \dfrac{1}{2}$.

Áp dụng BĐT Bunhiacovsky ta có:

$$\left(\frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}}\right)^2 \le 2\left(\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2}\right) \qquad (*).$$

Dấu bằng xảy ra $\Leftrightarrow \sqrt{1 + 2x^2} = \sqrt{1 + 2y^2} \Leftrightarrow x = y$. Ta lại có:

$$\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2} - \frac{2}{1 + 2xy} = \frac{2(x - y)^2(2xy - 1)}{(1 + 2x^2)(1 + 2y^2)(1 + 2xy)} \le 0 \Rightarrow \frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2} \le \frac{2}{1 + 2xy} \quad (**).$$

Từ $(*)$ và $(**)$ suy ra $\dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} \le \dfrac{2}{\sqrt{1 + 2xy}}$. Dấu bằng xảy ra $\Leftrightarrow x = y$.

Thay $x = y$ vào $(2)$ ta được:

$$\sqrt{x(1 - 2x)} + \sqrt{x(1 - 2x)} = \frac{2}{9} \Leftrightarrow x = \frac{9 \pm \sqrt{73}}{36} \Rightarrow y = \frac{9 \pm \sqrt{73}}{36}.$$

Vậy nghiệm $(x; y)$ của hệ PT là $\left(\dfrac{9 + \sqrt{73}}{36}; \dfrac{9 + \sqrt{73}}{36}\right)$ và $\left(\dfrac{9 - \sqrt{73}}{36}; \dfrac{9 - \sqrt{73}}{36}\right)$.

**Thí dụ 3.** *Giải hệ phương trình*

$$\begin{cases} x^3 - 3x + 2 = y^3 + 3y^2 & (1) \\ \sqrt{x - 2} + \sqrt{x^3 - 3x^2 + y + 2} = x^2 - 3y & (2). \end{cases}$$

**Lời giải.** ĐK: $\begin{cases} x \ge 2 \\ x^3 - 3x^2 + y + 2 \ge 0. \end{cases}$

Ta có $(1) \Leftrightarrow x^3 - 3x = (y + 1)^3 - 3(y + 1) \Leftrightarrow x^3 - (y + 1)^3 = 3(x - y - 1)$

$$\Leftrightarrow (x - y - 1)\big[x^2 + x(y + 1) + (y + 1)^2\big] = 3(x - y - 1) \Leftrightarrow \left[\begin{array}{l} y = x - 1 \\ \dfrac{3}{4}x^2 + \left(\dfrac{x}{2} + y + 1\right)^2 = 3. \end{array}\right.$$

Với $x \ge 2 \Rightarrow \dfrac{3}{4}x^2 \ge 3$, nên $\dfrac{3}{4}x^2 + \left(\dfrac{x}{2} + y + 1\right)^2 = 3 \Leftrightarrow x = 2, y = -2$ (không thỏa mãn ĐK).

Với $y = x - 1$, thay vào $(2)$ ta được:

$$\sqrt{x - 2} + \sqrt{x^3 - 3x^2 + x + 1} = x^2 - 3x + 3 \Leftrightarrow \begin{cases} x \ge 1 + \sqrt{2} \\ \sqrt{x - 2} + \sqrt{(x - 1)(x^2 - 2x - 1)} = x^2 - 3x + 3 \end{cases} (*).$$

Áp dụng BĐT Cauchy ta có:

$$\begin{cases} \sqrt{x - 2} \le \dfrac{x - 1}{2} \\ \sqrt{(x - 1)(x^2 - 2x - 1)} \le \dfrac{x^2 - x - 2}{2} \end{cases} \Rightarrow \sqrt{x - 2} + \sqrt{(x - 1)(x^2 - 2x - 1)} \le \frac{x^2 - 3}{2}.$$

Mặt khác $x^2 - 3x + 3 \ge \dfrac{x^2 - 3}{2} \Leftrightarrow (x - 3)^2 \ge 0$. Do đó $(*) \Leftrightarrow x = 3 \Rightarrow y = 2$.

Vậy nghiệm của hệ PT là $(x; y) = (3; 2)$.

**Thí dụ 4.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{\dfrac{x^2 + xy + y^2}{3}} + \sqrt[3]{\dfrac{x^3 + y^3}{2}} = 2 \\ \sqrt{2 - x} + \sqrt{2x + 2} + xy = 4. \end{cases}$$

**Lời giải.** ĐK: $-1 \le x \le 2$. Ta có $x^2 + xy + y^2 \ge \dfrac{3}{4}(x + y)^2$ và $x^3 + y^3 \ge \dfrac{1}{4}(x + y)^3$. Suy ra

$$2 = \sqrt{\frac{x^2 + xy + y^2}{3}} + \sqrt[3]{\frac{x^3 + y^3}{2}} \ge x + y \Leftrightarrow x + y \le 2.$$

Áp dụng BĐT Cauchy ta có $2\sqrt{2 - x} \le 3 - x$ và $2\cdot 2\sqrt{2x + 2} \le 2x + 6$, suy ra $\sqrt{2 - x} + \sqrt{2x + 2} \le 3$.

Do $xy \le \dfrac{(x + y)^2}{4} \le 1$, suy ra $\sqrt{2 - x} + \sqrt{2x + 2} + xy \le 4$. Dấu bằng xảy ra khi $x = y = 1$. Thử lại thỏa mãn. Vậy nghiệm của hệ là $(x; y) = (1; 1)$.

**Thí dụ 5.** *Giải hệ phương trình*

$$\begin{cases} \dfrac{\sqrt{2x - 1}}{x} + 6y^2 + 8 = 3x + \dfrac{3}{x} + y^4 + 8y & (1) \\ 2x^3 + 3y + 4 = 3x^2 + 6\sqrt{y} & (2). \end{cases}$$

**Lời giải.** ĐK: $x \ge \dfrac{1}{2}$; $y \ge 0$.

Ta có $(2) \Leftrightarrow 2x^3 - 3x^2 + 1 = -3(\sqrt{y} - 1)^2 \le 0$. Mà $2x^3 - 3x^2 + 1 = (2x + 1)(x - 1)^2 \ge 0$, $\forall x \ge \dfrac{1}{2}$, do đó $x = y = 1$. Thay lại vào $(1)$ thấy thỏa mãn. Vậy nghiệm của hệ là $(x; y) = (1; 1)$.

**Thí dụ 6.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{x - y + 2} + 2\sqrt{y - x} = \dfrac{3\sqrt{3}}{\sqrt{x - y + 4}} & (1) \\ x^3 + \sqrt{2x - 1} = 2 - \sqrt{y - 2} & (2). \end{cases}$$

**Lời giải.** ĐK: $y \ge x$; $x - y + 2 \ge 0$; $x \ge \dfrac{1}{2}$; $y \ge 2$.

Đặt $\sqrt{y - x} = a$ ($a \ge 0$) $\Rightarrow -a^2 = x - y$. Khi đó $(1)$ trở thành:

$$\sqrt{2 - a^2} + 2a = \frac{3\sqrt{3}}{\sqrt{4 - a^2}} \Leftrightarrow \sqrt{6 - 3a^2}\cdot\sqrt{4 - a^2} + 2a\sqrt{3}\cdot\sqrt{4 - a^2} = 9 \qquad (*).$$

Áp dụng BĐT Cauchy ta có $\sqrt{6 - 3a^2}\cdot\sqrt{4 - a^2} \le 5 - 2a^2$ và $2a\sqrt{3}\cdot\sqrt{4 - a^2} \le 2a^2 + 4$, suy ra vế trái $(*) \le 9$. Dấu bằng xảy ra $\Leftrightarrow a = 1 \Rightarrow y = x + 1$.

Thay vào $(2)$ ta được $x^3 + \sqrt{2x - 1} + \sqrt{x - 1} - 2 = 0$ $(3)$. Xét $f(x) = x^3 + \sqrt{2x - 1} + \sqrt{x - 1} - 2$, ta có $f'(x) = 3x^2 + \dfrac{1}{\sqrt{2x - 1}} + \dfrac{1}{2\sqrt{x - 1}} > 0$ *(bản in gốc in nhầm $2x^2$)*, mà $f(1) = 0$ nên $x = 1$ là nghiệm duy nhất của $(3)$, suy ra $y = 2$ (thỏa mãn ĐK). Vậy nghiệm của hệ là $(x; y) = (1; 2)$.

**Thí dụ 7.** *Giải hệ phương trình*

$$\begin{cases} \dfrac{1}{\sqrt{4x^2 + y}} + \dfrac{1}{\sqrt{4y^2 + x}} = \dfrac{2\sqrt{2}}{\sqrt{2(x + y)^2 + x + y}} \\ x\sqrt{y - 1} + y\sqrt{x - 1} = \dfrac{x^2 + 4(y - 1)}{2}. \end{cases}$$

**Lời giải.** ĐK: $x \ge 1; y \ge 1$. Theo BĐT Cauchy ta có:

$$\frac{2\sqrt{2}}{\sqrt{2(x + y)^2 + x + y}} = \frac{1}{\sqrt{4x^2 + y}} + \frac{1}{\sqrt{4y^2 + x}} \ge \frac{2}{\sqrt[4]{(4x^2 + y)(4y^2 + x)}}$$

$$\Leftrightarrow 4(4x^2 + y)(4y^2 + x) \ge \big[2(x + y)^2 + x + y\big]^2 \Leftrightarrow (x - y)^2\left[(x + y)^2 - 3(x + y) + 4xy + \frac{1}{4}\right] \le 0 \Leftrightarrow x = y$$

(vì với $x, y \ge 1$ thì $(x + y)^2 - 3(x + y) + 4xy + \dfrac{1}{4} \ge (x + y)^2 - 3(x + y) + 4 + \dfrac{1}{4} > 0$).

Thay $y = x$ vào PT thứ hai ta được $2x\sqrt{x - 1} = \dfrac{x^2 + 4(x - 1)}{2} \Leftrightarrow (x - 2\sqrt{x - 1})^2 = 0 \Leftrightarrow x = 2 \Rightarrow y = 2$ (thỏa mãn). Vậy hệ PT có nghiệm duy nhất $(x; y) = (2; 2)$.

**Thí dụ 8.** *Giải hệ phương trình*

$$\begin{cases} x + \dfrac{2xy}{\sqrt[3]{x^2 - 2x + 9}} = x^2 + y & (1) \\ y + \dfrac{2xy}{\sqrt[3]{y^2 - 2y + 9}} = y^2 + x & (2). \end{cases}$$

**Lời giải.** Với $x = 0 \Rightarrow y = 0$ thỏa mãn hệ PT. Với $x, y \ne 0$, cộng $(1)$ và $(2)$ ta được:

$$2xy\left(\frac{1}{\sqrt[3]{x^2 - 2x + 9}} + \frac{1}{\sqrt[3]{y^2 - 2y + 9}}\right) = x^2 + y^2 \qquad (3).$$

Suy ra $xy > 0$. Mặt khác $\dfrac{1}{\sqrt[3]{x^2 - 2x + 9}} = \dfrac{1}{\sqrt[3]{(x - 1)^2 + 8}} \le \dfrac{1}{2}$ và tương tự với $y$, nên

$$2xy\left(\frac{1}{\sqrt[3]{x^2 - 2x + 9}} + \frac{1}{\sqrt[3]{y^2 - 2y + 9}}\right) \le 2xy \le x^2 + y^2 \qquad (4).$$

Từ $(3)$ và $(4)$ suy ra $x = y = 1$ (thỏa mãn). Vậy nghiệm của hệ là $(0; 0), (1; 1)$.

**Thí dụ 9.** *Giải hệ phương trình:*

$$\begin{cases} \dfrac{2x^2}{x^2 + 1} = y \\ \dfrac{2y^2}{y^2 + 1} = z \\ \dfrac{2z^2}{z^2 + 1} = x. \end{cases}$$

**Lời giải.** Ta thấy $x = y = z = 0$ là một nghiệm. Nếu $x, y, z \ne 0$ thì $x, y, z > 0$. Nhân các vế của hệ ta có $(x^2 + 1)(y^2 + 1)(z^2 + 1) = 8xyz$. Theo BĐT Cauchy, $(x^2 + 1)(y^2 + 1)(z^2 + 1) \ge 2\sqrt{x^2}\cdot 2\sqrt{y^2}\cdot 2\sqrt{z^2} = 8xyz$. Dấu bằng xảy ra $\Leftrightarrow x = y = z = 1$ (thỏa mãn). Vậy hệ có nghiệm $(0; 0; 0)$ và $(1; 1; 1)$.

**Thí dụ 10.** *Giải hệ PT*

$$\begin{cases} (x - 1)^2 + y^2 = \sqrt[3]{x(2x + 1)} \\ 3x^2 - x + \dfrac{1}{2} = y\sqrt{x^2 + x}. \end{cases}$$

**Lời giải.** ĐK: $x > 0, y > 0$. Ta viết lại hệ:

$$\begin{cases} (x - 1)^2 + y^2 = \sqrt[3]{x(2x + 1)} \\ 5x^2 + (x - 1)^2 = 2y\sqrt{x^2 + x}. \end{cases}$$

Mặt khác $\sqrt[3]{2\cdot 4x\cdot (2x + 1)} \le \dfrac{2 + 4x + (2x + 1)}{3} = 2x + 1 \Rightarrow (x - 1)^2 + y^2 \le \dfrac{2x + 1}{2} \Leftrightarrow 2x^2 - 6x + 1 + 2y^2 \le 0$.

Lại theo BĐT Cauchy thì $5x^2 + (x - 1)^2 = 2y\sqrt{x^2 + x} \le y^2 + x^2 + x \Leftrightarrow 5x^2 - 3x + 1 - y^2 \le 0$. Kết hợp lại:

$$2(5x^2 - 3x + 1 - y^2) + (2x^2 - 6x + 1 + 2y^2) \le 0 \Leftrightarrow 3(2x - 1)^2 \le 0 \Leftrightarrow x = \frac{1}{2} \Rightarrow y = \frac{\sqrt{3}}{2}.$$

Vậy nghiệm của hệ PT là $(x; y) = \left(\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$.

### Bài tập

Giải các hệ phương trình sau:

1. $\begin{cases} a + b = \sqrt[3]{24} \\ (\sqrt{a} + \sqrt{b})\left(\dfrac{1}{\sqrt{a + 3b}} + \dfrac{1}{\sqrt{3a + b}}\right) = 2. \end{cases}$
2. $\begin{cases} \sqrt{x} + \sqrt[4]{32 - x} - y^2 = -3 \\ \sqrt[4]{x} + \sqrt{32 - x} + 6y = 24. \end{cases}$
3. $\begin{cases} y = -x^3 + 3x + 4 \\ x = 2y^3 - 6y - 2. \end{cases}$
4. $\begin{cases} \sqrt{8 - xy^2(xy^2 + 2)} = x^6 + x^3 y^3 + \dfrac{1}{2} \\ -\sqrt{x^2 + y^2 + 2(xy + 2)} = y^6 + x^3 y^3 + \dfrac{1}{2}. \end{cases}$
5. $\begin{cases} y^2 + (4x - 1)^2 = \sqrt[3]{4x(8x + 1)} \\ 40x^2 + x = y\sqrt{14x - 1}. \end{cases}$
6. $\begin{cases} x^2 + xy = 3y^2 - y\sqrt{xy} \\ \dfrac{y^2}{1 + \sqrt{2 - x}} + \dfrac{(2 - x)^2}{1 + y} = 1. \end{cases}$
7. $\begin{cases} \dfrac{2x^2 + 4y^2}{xy} = 4\sqrt{\left(\dfrac{2}{y} - \dfrac{3}{x}\right)(x + y)} - 1 \\ \sqrt{(x + 1)^2 + xy + 3x + 2y + 5 - 2x\sqrt{x(y + 3)}} = \sqrt{x} + \sqrt{y + 3}. \end{cases}$
