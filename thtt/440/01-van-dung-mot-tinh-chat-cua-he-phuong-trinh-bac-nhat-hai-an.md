---
layout: thtt_article
title: "Vận dụng một tính chất của hệ phương trình bậc nhất hai ẩn"
slug: "01-van-dung-mot-tinh-chat-cua-he-phuong-trinh-bac-nhat-hai-an"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh)"
issue: 440
month: "02"
year: 2014
magazine_pages: "1–2, 14"
pages: "1–2, 14"
lang: vi
permalink: /thtt/440/01-van-dung-mot-tinh-chat-cua-he-phuong-trinh-bac-nhat-hai-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bằng phương pháp cộng đại số ta dễ dàng chứng minh được tính chất sau.

**Tính chất.** *Cho hệ phương trình*

$$\begin{cases} a_1 x + b_1 y = c_1 \\ a_2 x + b_2 y = c_2 \end{cases} \tag{*}$$

*với $x, y$ là các ẩn số; $a_1, b_1, c_1, a_2, b_2, c_2$ là các tham số. Nếu $a_1 b_2 - a_2 b_1 \ne 0$ thì hệ PT $(*)$ có nghiệm duy nhất*

$$\begin{cases} x = \dfrac{c_1 b_2 - c_2 b_1}{a_1 b_2 - a_2 b_1} \\ y = \dfrac{a_1 c_2 - a_2 c_1}{a_1 b_2 - a_2 b_1}. \end{cases} \tag{**}$$

Như vậy $x$ và $y$ đều biểu thị qua các tham số bởi hệ thức $(**)$. Do đó nếu trong bài toán có hai hệ thức bậc nhất đối với hai ẩn nào đó thì ta có thể áp dụng kết quả trên để giải quyết bài toán. Sau đây là một số thí dụ.

**Thí dụ 1.** *Cho $x, y, m$ là các số thực thoả mãn*

$$\begin{cases} mx + y = 1 \\ x - 2my = \dfrac{2m^3}{m^2 + 1}. \end{cases} \tag{1}$$

*Chứng minh rằng $x^2 + y^2 = 1$.*

**Lời giải.** Ta coi (1) là hệ phương trình bậc nhất hai ẩn $x, y$ với $m$ là tham số. Do $a_1 b_2 - a_2 b_1 = m(-2m) - 1 \cdot 1 = -2m^2 - 1 \ne 0$ nên áp dụng công thức $(**)$ ta có

$$\begin{cases} x = \dfrac{1 \cdot (-2m) - \dfrac{2m^3}{m^2 + 1} \cdot 1}{-2m^2 - 1} = \dfrac{2m}{m^2 + 1} \\ y = \dfrac{m \cdot \dfrac{2m^3}{m^2 + 1} - 1 \cdot 1}{-2m^2 - 1} = \dfrac{1 - m^2}{m^2 + 1}. \end{cases}$$

Suy ra

$$x^2 + y^2 = \left(\frac{2m}{m^2 + 1}\right)^2 + \left(\frac{1 - m^2}{m^2 + 1}\right)^2 = \frac{m^4 + 2m^2 + 1}{(m^2 + 1)^2} = 1. \quad \blacksquare$$

**Thí dụ 2.** *Cho $x, y, z$ là các số thực thoả mãn*

$$\begin{cases} xz + yz + 2y = 1 \\ 2xz + yz + x + 3y = 2. \end{cases} \tag{1}$$

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = xy(1 + z)$.*

**Lời giải.** Biến đổi (1) về dạng hệ phương trình bậc nhất hai ẩn $x, y$ với $z$ là tham số:

$$\begin{cases} zx + (z + 2)y = 1 \\ (2z + 1)x + (z + 3)y = 2. \end{cases}$$

Vì $a_1 b_2 - a_2 b_1 = z(z + 3) - (2z + 1)(z + 2) = -z^2 - 2z - 2 = -(z + 1)^2 - 1 \ne 0$, áp dụng công thức $(**)$ ta có

$$\begin{cases} x = \dfrac{1 \cdot (z + 3) - 2(z + 2)}{-z^2 - 2z - 2} = \dfrac{z + 1}{z^2 + 2z + 2} \\ y = \dfrac{z \cdot 2 - (2z + 1) \cdot 1}{-z^2 - 2z - 2} = \dfrac{1}{z^2 + 2z + 2}. \end{cases}$$

Suy ra $P = xy(1 + z) = \dfrac{(z + 1)^2}{\big((z + 1)^2 + 1\big)^2}$.

Do $\big((z + 1)^2 - 1\big)^2 \ge 0$ nên $(z + 1)^2 \le \dfrac{1}{4}\big((z + 1)^2 + 1\big)^2$. Mặt khác $(z + 1)^2 \ge 0$, nên

$$0 \le P = \frac{(z + 1)^2}{\big((z + 1)^2 + 1\big)^2} \le \frac{1}{4}.$$

Vậy GTNN của $P$ là $0$ khi và chỉ khi $(x; y; z) = (0; 1; -1)$; GTLN của $P$ là $\dfrac{1}{4}$ khi và chỉ khi $(x; y; z) \in \left\{\left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right);\; \left(-\dfrac{1}{2}; \dfrac{1}{2}; -2\right)\right\}$. $\blacksquare$

**Thí dụ 3.** *Cho $x, y$ là các số thực thoả mãn $(3x + 7y + 1)^2 + (x + 4y + 1)^2 \le 9$. Chứng minh rằng $\dfrac{-14}{5} \le x + y \le \dfrac{16}{5}$.*

**Lời giải.** Đặt $3x + 7y + 1 = a$; $x + 4y + 1 = b$, ta có hệ PT bậc nhất hai ẩn $x, y$:

$$\begin{cases} 3x + 7y = a - 1 \\ x + 4y = b - 1. \end{cases} \tag{1}$$

Do $3 \cdot 4 - 1 \cdot 7 = 5 \ne 0$ nên áp dụng $(**)$:

$$\begin{cases} x = \dfrac{4a - 7b + 3}{5} \\ y = \dfrac{3b - a - 2}{5}. \end{cases}$$

Khi đó $a^2 + b^2 \le 9$ và $x + y = \dfrac{3a - 4b + 1}{5}$.

Áp dụng bất đẳng thức $|mp + nq| \le \sqrt{(m^2 + n^2)(p^2 + q^2)}$ (2) ta có

$$|3a - 4b| \le \sqrt{\big(3^2 + (-4)^2\big)(a^2 + b^2)} \le \sqrt{25 \cdot 9} = 15 \Leftrightarrow -15 \le 3a - 4b \le 15.$$

Suy ra $\dfrac{-14}{5} = \dfrac{-15 + 1}{5} \le x + y = \dfrac{3a - 4b + 1}{5} \le \dfrac{15 + 1}{5} = \dfrac{16}{5}$. $\blacksquare$

**Thí dụ 4.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{(x + 2y + 1)^3} + 4\sqrt{(2x - y + 5)^3} = 1 \\ \dfrac{\sqrt{x + 2y + 1} + 2\sqrt{2x - y + 5}}{5x + 11} = 9x - 2y + 21. \end{cases}$$

**Lời giải.** Đặt $\sqrt{x + 2y + 1} = a \ge 0$, $\sqrt{2x - y + 5} = b \ge 0$. Khi đó

$$\begin{cases} x + 2y + 1 = a^2 \\ 2x - y + 5 = b^2 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{a^2 + 2b^2 - 11}{5} \\ y = \dfrac{2a^2 - b^2 + 3}{5}. \end{cases} \tag{1}$$

Do đó $5x + 11 = a^2 + 2b^2$ và $9x - 2y + 21 = a^2 + 4b^2$. Thay vào hệ PT đã cho:

$$\begin{cases} a^3 + 4b^3 = 1 \\ \dfrac{a + 2b}{a^2 + 2b^2} = a^2 + 4b^2 \end{cases} \Leftrightarrow \begin{cases} a^3 + 4b^3 = 1 \\ a + 2b = (a^2 + 2b^2)(a^2 + 4b^2). \end{cases} \tag{2}$$

Nhân vế với vế hai PT của hệ (2) được

$$(a + 2b)(a^3 + 4b^3) = (a^2 + 2b^2)(a^2 + 4b^2) \Leftrightarrow ab(a - b)(a - 2b) = 0$$

$$\Leftrightarrow a = 0 \text{ hoặc } b = 0 \text{ hoặc } a = b \text{ hoặc } a = 2b.$$

Thay từng trường hợp vào (2) ta được nghiệm $(a; b)$ là $\left(0; \sqrt[3]{\dfrac{1}{4}}\right)$, $(1; 0)$, $\left(\sqrt[3]{\dfrac{1}{5}}; \sqrt[3]{\dfrac{1}{5}}\right)$, $\left(\sqrt[3]{\dfrac{2}{3}}; \sqrt[3]{\dfrac{1}{12}}\right)$.

Thay vào (1) ta được các nghiệm $(x; y)$ của hệ PT đã cho là

$$\left(\frac{\sqrt[3]{\dfrac{1}{2}} - 11}{5};\; \frac{3 - \sqrt[3]{\dfrac{1}{16}}}{5}\right),\; (-2; 1),\; \left(\frac{\sqrt[3]{\dfrac{27}{25}} - 11}{5};\; \frac{\sqrt[3]{\dfrac{1}{25}} + 3}{5}\right),\; \left(\frac{\sqrt[3]{\dfrac{3}{2}} - 11}{5};\; \frac{\sqrt[3]{\dfrac{343}{144}} + 3}{5}\right). \quad \blacksquare$$

**Thí dụ 5.** *Giải hệ phương trình*

$$\begin{cases} (x + y)\sqrt{x^2 + 7} + y\sqrt{2y^2 + 1} = xy + 2y^2 \\ 2x\sqrt{x^2 + 7} + (x + y)\sqrt{2y^2 + 1} = 3xy - x^2. \end{cases}$$

**Lời giải.** Đặt $\sqrt{x^2 + 7} = u$; $\sqrt{2y^2 + 1} = v$. Khi đó hệ đã cho trở thành

$$\begin{cases} (x + y)u + yv = xy + 2y^2 \\ 2xu + (x + y)v = 3xy - x^2. \end{cases} \tag{1}$$

Ta có $a_1 b_2 - a_2 b_1 = (x + y)^2 - 2xy = x^2 + y^2$. Dễ thấy $x = y = 0$ là nghiệm của hệ PT đã cho. Khi $x, y$ không đồng thời bằng $0$ thì $x^2 + y^2 > 0$ nên hệ (1) có nghiệm duy nhất

$$\begin{cases} u = \dfrac{(xy + 2y^2)(x + y) - (3xy - x^2)y}{x^2 + y^2} = 2y \\ v = \dfrac{(x + y)(3xy - x^2) - 2x(xy + 2y^2)}{x^2 + y^2} = -x. \end{cases}$$

Suy ra

$$\begin{cases} \sqrt{x^2 + 7} = 2y \\ \sqrt{2y^2 + 1} = -x \end{cases} \Leftrightarrow \begin{cases} x \le 0,\; y \ge 0 \\ x^2 + 7 = 4y^2 \\ 2y^2 + 1 = x^2 \end{cases} \Leftrightarrow \begin{cases} x = -3 \\ y = 2. \end{cases}$$

Vậy hệ phương trình đã cho có hai nghiệm $(x; y)$ là $(0; 0)$ và $(-3; 2)$. $\blacksquare$

## Bài tập

1. Cho $x, y, m$ là các số thực thoả mãn $\begin{cases} 2x - my = m \\ mx + y = \dfrac{3m^2 + 4}{m^2 + 4}. \end{cases}$
   a) Tìm một hệ thức liên hệ giữa $x$ và $y$ không phụ thuộc vào $m$;
   b) Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $P = x^3 + y^3$.
2. Cho $x, y$ là các số thực thoả mãn $(11x + 3y - 1)^2 + (5x + 2y + 1)^2 \le 4$. Chứng minh $|x + y + 3| \le \dfrac{2\sqrt{73}}{7}$.
3. Giải hệ phương trình:
   a) $\begin{cases} \sqrt[3]{9x + 7y + 2} + \sqrt[3]{5x + 4y - 6} = 3 \\ \sqrt[3]{(9x + 7y + 2)(5x + 4y - 6)} = 3x + 6y - 31. \end{cases}$
   b) $\begin{cases} (z + 1)x + (z^2 + 4z)y = z^3 + 5z^2 - 1 \\ x + (z + 3)y = z^2 + 4z - 1 \\ x^2 + y^2 + z^2 = 9. \end{cases}$
   c) $\begin{cases} (x + y)\sqrt{2xy + 5} = 4xy - 3y + 1 \\ (x + 2y)\sqrt{2xy + 5} = 6xy + x - 7y - 6. \end{cases}$
