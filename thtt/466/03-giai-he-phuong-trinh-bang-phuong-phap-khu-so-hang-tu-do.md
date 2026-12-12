---
layout: thtt_article
title: "Giải hệ phương trình bằng phương pháp khử số hạng tự do"
slug: 03-giai-he-phuong-trinh-bang-phuong-phap-khu-so-hang-tu-do
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Trọng Thọ (GV THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)"
issue: 466
month: "04"
year: 2016
magazine_pages: "4–6"
pages: [6, 7, 8]
lang: vi
permalink: /thtt/466/03-giai-he-phuong-trinh-bang-phuong-phap-khu-so-hang-tu-do/
---

Hệ phương trình là một nội dung quan trọng được bắt đầu nghiên cứu trong chương trình Toán THCS. Chính vì thế trong các đề thi chọn HSG lớp 9, thi tuyển sinh lớp 10 THPT chuyên, ... các bài toán này thường được khai thác dưới nhiều dạng khác nhau. Trong quá trình nghiên cứu, chúng tôi thấy rằng nếu các phương trình của hệ đều xuất hiện số hạng tự do thì việc đánh giá để khử chúng là cách mà học sinh nên ưu tiên khi giải. Bài viết này sẽ giới thiệu cách giải hệ phương trình bằng phương pháp đó.

### Thí dụ 1
Giải hệ phương trình:

$$\begin{cases} x^2 - xy + y^2 = 1 & (1) \\ x^2 + xy + 2y^2 = 4 & (2) \end{cases}$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên KHTN, ĐHQG Hà Nội, năm học 2014 - 2015)*

*Nhận xét.* Ta thấy hai phương trình của hệ đều chứa số hạng tự do. Để khử số hạng này, ta nhân cả hai vế của phương trình $(1)$ với $4$, sau đó trừ cho phương trình $(2)$ vế theo vế.

**Lời giải.** Ta có:

$$\begin{cases} x^2 - xy + y^2 = 1 & (1) \\ x^2 + xy + 2y^2 = 4 \end{cases} \Leftrightarrow \begin{cases} 4x^2 - 4xy + 4y^2 = 4 \\ x^2 + xy + 2y^2 = 4 \end{cases}$$

Suy ra: $3x^2 - 5xy + 2y^2 = 0$

$$\Leftrightarrow 3x^2 - 3xy - 2xy + 2y^2 = 0$$

$$\Leftrightarrow 3x(x - y) - 2y(x - y) = 0 \Leftrightarrow (x - y)(3x - 2y) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x - y = 0 \\ 3x - 2y = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = y \\ x = \dfrac{2}{3}y \end{array}\right.$$

- Với $x = y$, kết hợp với $(1)$ ta có:

$$x^2 = 1 \Rightarrow \left[\begin{array}{l} x = 1;\ y = 1 \\ x = -1;\ y = -1 \end{array}\right. \text{ (thoả mãn)}$$

- Với $x = \dfrac{2}{3}y$, kết hợp với $(1)$ ta có:

$$y^2 = \frac{9}{7} \Rightarrow \left[\begin{array}{l} y = \dfrac{3\sqrt{7}}{7};\ x = \dfrac{2\sqrt{7}}{7} \\ y = \dfrac{-3\sqrt{7}}{7};\ x = \dfrac{-2\sqrt{7}}{7} \end{array}\right. \text{ (thoả mãn).}$$

Bằng nhận xét tương tự, ta có thể giải các hệ phương trình sau đây:

### Thí dụ 2
Giải hệ phương trình:

$$\begin{cases} x^2 + y^2 + 3 = 4x \\ x^3 + 12x + y^3 = 6x^2 + 9 \end{cases}$$

*(Đề thi chọn HSG Toán 9, tỉnh Hà Tĩnh năm học 2012 - 2013)*

**Lời giải.** Ta có:

$$\begin{cases} x^2 + y^2 + 3 = 4x & (1) \\ x^3 + 12x + y^3 = 6x^2 + 9 \end{cases} \Leftrightarrow \begin{cases} 3x^2 + 3y^2 + 9 = 12x \\ x^3 + 12x + y^3 = 6x^2 + 9 \end{cases}$$

$$\Rightarrow (3x^2 + 3y^2 + 9) + (x^3 + 12x + y^3) = 12x + (6x^2 + 9)$$

$$\Leftrightarrow x^3 + y^3 - 3x^2 + 3y^2 = 0$$

$$\Leftrightarrow (x + y)(x^2 - xy + y^2 - 3x + 3y) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x + y = 0 \\ x^2 - xy + y^2 - 3x + 3y = 0 \end{array}\right.$$

- Với $x = -y$, kết hợp với phương trình $(1)$ ta được:

$$2y^2 + 4y + 3 = 0 \Leftrightarrow 2(y + 1)^2 + 1 = 0 \text{ (vô nghiệm)}$$

- Với $x^2 - xy + y^2 - 3x + 3y = 0$, trừ theo từng vế với phương trình $(1)$ ta được:

$$xy - x - 3y + 3 = 0 \Leftrightarrow (x - 3)(y - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = 3;\ y = 0 \\ y = 1;\ x = 2 \end{array}\right. \text{ (thoả mãn).}$$

### Thí dụ 3
Giải hệ phương trình:

$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2 & (1) \\ \dfrac{2}{xy} - \dfrac{1}{z^2} = 4 \end{cases}$$

*(Đề thi chọn HSG Toán 9, TP. Hồ Chí Minh năm học 2004 - 2005)*

**Lời giải.** ĐK: $x, y, z \ne 0$. Từ hai phương trình của hệ suy ra:

$$\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - \left(\frac{2}{xy} - \frac{1}{z^2}\right) = 4 - 4$$

$$\Leftrightarrow \left(\frac{1}{x} + \frac{1}{z}\right)^2 + \left(\frac{1}{y} + \frac{1}{z}\right)^2 = 0 \qquad (*).$$

Ta có: $\left(\dfrac{1}{x} + \dfrac{1}{z}\right)^2 \ge 0$ và $\left(\dfrac{1}{y} + \dfrac{1}{z}\right)^2 \ge 0$, với mọi $x, y, z \ne 0$, kết hợp với $(*)$ ta được:

$$\frac{1}{x} + \frac{1}{z} = \frac{1}{y} + \frac{1}{z} = 0 \Leftrightarrow x = y = -z,$$

thay vào $(1)$ suy ra:

$$x = \frac{1}{2},\ y = \frac{1}{2},\ z = -\frac{1}{2} \text{ (thoả mãn).}$$

Vậy hệ phương trình đã cho có nghiệm $(x; y; z) = \left(\dfrac{1}{2}; \dfrac{1}{2}; -\dfrac{1}{2}\right)$.

### Thí dụ 4
Giải hệ phương trình:

$$\begin{cases} 2(1 + x\sqrt{y})^2 = 9y\sqrt{x} \\ 2(1 + y\sqrt{x})^2 = 9x\sqrt{y} \end{cases}$$

*(Đề thi vào lớp 10 trường PTNK, ĐHQG TP. Hồ Chí Minh, năm học 2014 - 2015)*

**Lời giải.** ĐK: $x \ge 0$, $y \ge 0$. Ta có:

$$\begin{cases} 2(1 + x\sqrt{y})^2 = 9y\sqrt{x} & (1) \\ 2(1 + y\sqrt{x})^2 = 9x\sqrt{y} & (2) \end{cases}$$

Từ $(1)$ và $(2)$ ta có:

$$2(1 + x\sqrt{y})^2 - 2(1 + y\sqrt{x})^2 = 9y\sqrt{x} - 9x\sqrt{y}$$

$$\Leftrightarrow 2x^2y - 2xy^2 + 11x\sqrt{y} - 11y\sqrt{x} = 0$$

$$\Leftrightarrow \sqrt{xy}(\sqrt{x} - \sqrt{y})(2x\sqrt{y} + 2y\sqrt{x} + 11) = 0 \qquad (3).$$

Ta thấy $x = 0, y = 0$ không thỏa mãn hệ, và do $x \ge 0, y \ge 0$ nên $2x\sqrt{y} + 2y\sqrt{x} + 11 > 0$, nên $(3) \Leftrightarrow x = y$, từ đó ta tìm được nghiệm của hệ là: $(\sqrt[3]{4}; \sqrt[3]{4})$ và $\left(\sqrt[3]{\dfrac{1}{4}}; \sqrt[3]{\dfrac{1}{4}}\right)$.

### Thí dụ 5
Giải hệ phương trình:

$$\begin{cases} x^2 - x + xy = 2 \\ 3x^2 - x + 3xy + y = 4 \end{cases}$$

*(Đề thi vào lớp 10 THPT chuyên Đại học Vinh, năm học 2014 - 2015)*

**Lời giải.** Ta có:

$$\begin{cases} x^2 - x + xy = 2 \\ 3x^2 - x + 3xy + y = 4 \end{cases} \Leftrightarrow \begin{cases} 2x^2 - 2x + 2xy = 4 \\ 3x^2 - x + 3xy + y = 4 \end{cases}$$

Suy ra:

$$(3x^2 - x + 3xy + y) - (2x^2 - 2x + 2xy) = 0$$

$$\Leftrightarrow x^2 + x + xy + y = 0 \Leftrightarrow (x + y)(x + 1) = 0.$$

- Với $x = -1 \Rightarrow y = 0$ (thỏa mãn).
- Với $x = -y$, thay vào phương trình thứ nhất của hệ ta được: $y = 2$, $x = -2$ (thỏa mãn).

Vậy hệ phương trình đã cho có nghiệm $(-1; 0)$ và $(-2; 2)$.

### Thí dụ 6
Giải hệ phương trình:

$$\begin{cases} 2 + 3x = \dfrac{8}{y^3} \\ x^3 - 2 = \dfrac{6}{y} \end{cases}$$

*(Đề thi vào lớp 10 THPT chuyên Phan Bội Châu tỉnh Nghệ An, năm học 2009 - 2010)*

**Lời giải.** ĐK: $y \ne 0$. Cộng hai phương trình của hệ ta được:

$$x^3 + 3x = \frac{6}{y} + \frac{8}{y^3}$$

$$\Leftrightarrow x^3 - \frac{8}{y^3} + 3x - \frac{6}{y} = 0$$

$$\Leftrightarrow \left(x - \frac{2}{y}\right)\left(x^2 + \frac{2x}{y} + \frac{4}{y^2}\right) + 3\left(x - \frac{2}{y}\right) = 0$$

$$\Leftrightarrow \left(x - \frac{2}{y}\right)\left[x^2 + \frac{2x}{y} + \frac{4}{y^2} + 3\right] = 0$$

$$\Leftrightarrow \left(x - \frac{2}{y}\right)\underbrace{\left[\left(x + \frac{1}{y}\right)^2 + \frac{3}{y^2} + 3\right]}_{> 0} = 0 \Leftrightarrow x = \frac{2}{y}$$

thay vào phương trình $x^3 - 2 = \dfrac{6}{y}$ suy ra: $x^3 - 3x - 2 = 0$. Từ đó ta tìm được nghiệm của hệ là: $(-1; -2)$ và $(2; 1)$.

### Thí dụ 7
Giải hệ phương trình:

$$\begin{cases} 3y = \dfrac{y^2 + 2}{x^2} \\ 3x = \dfrac{x^2 + 2}{y^2} \end{cases} \qquad \text{(I)}.$$

**Lời giải.** Từ hai phương trình của hệ ta suy ra: $x > 0$ và $y > 0$.

Khi đó:

$$\text{(I)} \Leftrightarrow \begin{cases} 3x^2y = y^2 + 2 & (*) \\ 3xy^2 = x^2 + 2 \end{cases}$$

$$\Rightarrow 3x^2y - 3xy^2 + x^2 - y^2 = 0$$

$$\Leftrightarrow 3xy(x - y) + (x - y)(x + y) = 0$$

$$\Leftrightarrow (x - y)(3xy + x + y) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = y \\ 3xy + x + y = 0 \text{ (vô nghiệm do } x, y > 0\text{)} \end{array}\right.$$

Với $x = y$ thay vào phương trình $(*)$ ta được:

$$3x^3 = x^2 + 2 \Leftrightarrow 3x^3 - x^2 - 2 = 0$$

$$\Leftrightarrow (x - 1)\left[3\left(x + \frac{1}{3}\right)^2 + \frac{5}{3}\right] = 0 \Rightarrow x = 1;\ y = 1 \text{ (thoả mãn).}$$

Vậy hệ phương trình đã cho có nghiệm $(1; 1)$.

### Thí dụ 8
Giải hệ phương trình:

$$\begin{cases} x^2 + y + x^3y + xy^2 + xy = -\dfrac{5}{4} \\ x^4 + y^2 + xy(1 + 2x) = -\dfrac{5}{4} \end{cases} \quad \text{(I)} \quad (x, y \in \mathbb{R}).$$

**Lời giải.** Ta có:

$$\text{(I)} \Leftrightarrow \begin{cases} (x^2 + y) + xy + xy(x^2 + y) = -\dfrac{5}{4} \\ (x^2 + y)^2 + xy = -\dfrac{5}{4} & (*) \end{cases}$$

$$\Rightarrow (x^2 + y)^2 - (x^2 + y) - xy(x^2 + y) = 0$$

$$\Leftrightarrow (x^2 + y)(x^2 + y - 1 - xy) = 0.$$

- Với $x^2 + y = 0 \Rightarrow xy = -\dfrac{5}{4}$. Ta tìm được

$$\begin{cases} x = \sqrt[3]{\dfrac{5}{4}} \\ y = -\sqrt[3]{\dfrac{25}{16}} \end{cases} \text{ (thoả mãn).}$$

- Với $x^2 + y - 1 - xy = 0$, kết hợp với $(*)$ ta có:

$$\begin{cases} x^2 + y - 1 - xy = 0 \\ (x^2 + y)^2 + xy = -\dfrac{5}{4} \end{cases} \Leftrightarrow \begin{cases} x^2 + y = 1 + xy \\ (1 + xy)^2 + xy = -\dfrac{5}{4} \end{cases}$$

$$\Leftrightarrow \begin{cases} x^2 + y = 1 + xy \\ (3 + 2xy)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} x^2 + y = -\dfrac{1}{2} \\ xy = -\dfrac{3}{2} \end{cases}$$

$$\Leftrightarrow \begin{cases} 2x^3 + x - 3 = 0 \\ y = -\dfrac{3}{2x} \end{cases} \Leftrightarrow \begin{cases} (x - 1)\left[2\left(x + \dfrac{1}{2}\right)^2 + \dfrac{5}{2}\right] = 0 \\ y = -\dfrac{3}{2x} \end{cases}$$

$$\Leftrightarrow \begin{cases} x = 1 \\ y = -\dfrac{3}{2} \end{cases} \text{ (thoả mãn).}$$

## Bài tập luyện tập

**1.** Giải các hệ phương trình sau:

a) $\begin{cases} x^2 + 2xy + 3y^2 = 9 \\ 2x^2 + 2xy + y^2 = 2 \end{cases}$ *(Đề thi vào lớp 10 THPT chuyên Hùng Vương, Phú Thọ, năm học 2002 - 2003)*

b) $\begin{cases} (x + y)(x^2 + y^2) = 15 \\ (x - y)(x^2 - y^2) = 3 \end{cases}$ *(Đề thi vào lớp 10, ĐH KHTN, ĐHQG Hà Nội, năm học 2004 - 2005)*

c) $\begin{cases} x^2y + xy^2 = 30 \\ x^3 + y^3 = 35 \end{cases}$

d) $\begin{cases} x + \dfrac{1}{\sqrt{y}} = 2 \\ y + \dfrac{1}{\sqrt{x}} = 2 \end{cases}$ *(Đề thi vào lớp 10 THPT chuyên Đại học Vinh, vòng 2, năm học 2005 - 2006)*

e) $\begin{cases} 2x^2 - 3y^2 + xy = 12 \\ 6x + x^2y = 12 + 6y + y^2x \end{cases}$ *(Đề thi vào lớp 10, ĐH KHTN–ĐHQG HN, vòng 2, năm học 2014 - 2015)*

f) $\begin{cases} (x - y)\left(1 - \dfrac{1}{xy}\right) = 2 \\ (x^2 - y^2)\left(1 - \dfrac{1}{x^2y^2}\right) = 12 \end{cases}$

**2.** Xác định các giá trị âm của $a$ để hệ phương trình: $\begin{cases} x^2y + a = y^2 \\ xy^2 + a = x^2 \end{cases}$ có nghiệm duy nhất.
