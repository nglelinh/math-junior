---
layout: thtt_article
title: "Dùng phương pháp đặt ẩn phụ để giải một dạng phương trình vô tỷ đặc biệt"
slug: "01-dung-phuong-phap-dat-an-phu-de-giai-mot-dang-phuong-trinh-vo-ty-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong"
issue: 459
month: "09"
year: 2015
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/459/01-dung-phuong-phap-dat-an-phu-de-giai-mot-dang-phuong-trinh-vo-ty-dac-biet/
---

*VŨ HỒNG PHONG (GV THPT Tiên Du 1, Tiên Du, Bắc Ninh)*

Khi gặp một phương trình có dạng

$$u\sqrt[m]{P} + v\sqrt[n]{Q} = w$$

(với $u, v, w, P, Q$ là các biểu thức chứa ẩn) mà ta nhẩm được các hằng số $e, f$ và các biểu thức $P_0, Q_0$ chứa ẩn thỏa mãn:

$$\begin{cases} u \cdot P_0 + v \cdot Q_0 = w \\ e \cdot (P_0)^m + f \cdot (Q_0)^n = e \cdot P + f \cdot Q \end{cases} \tag{*}$$

thì ta có thể giải PT đó như sau:

Đặt $\sqrt[m]{P} = a$; $\sqrt[n]{Q} = b$ suy ra $a^m = P$; $b^n = Q$.

Ta có hệ PT:

$$\begin{cases} u \cdot a + v \cdot b = w \\ e \cdot a^m + f \cdot b^n = e \cdot P + f \cdot Q. \end{cases} \tag{**}$$

Giải $(**)$ để tìm $(a; b)$, từ đó việc tìm nghiệm của PT đã cho sẽ trở nên đơn giản hơn!

*Lưu ý:* Từ $(*)$ ta thấy $(**)$ luôn có nghiệm $(a; b) = (P_0; Q_0)$. Sau đây là các thí dụ:

### Thí dụ 1. Giải phương trình

$$\sqrt{2 + 4x - x^2} + \sqrt[3]{2x^2 - 6x + 7} = x + 1.$$

**Phân tích.** Ta có:

$$\begin{cases} (x - 1) + 2 = x + 1 \\ (x - 1)^2 + 2^3 = (2 + 4x - x^2) + (2x^2 - 6x + 7). \end{cases}$$

Như vậy $e = f = 1$ và $(P_0; Q_0) = (x - 1; 2)$.

**Lời giải.** Đặt $\sqrt{2 + 4x - x^2} = a$; $\sqrt[3]{2x^2 - 6x + 7} = b$.

Suy ra $a^2 + b^3 = x^2 - 2x + 9$ (1). Từ PT đã cho ta có $a + b = x + 1 \Rightarrow a = x + 1 - b$ (2). Thay vào (1) ta được:

$$(x + 1 - b)^2 + b^3 = x^2 - 2x + 9$$

$$\Leftrightarrow x^2 + 1 + b^2 + 2x - 2b - 2bx + b^3 = x^2 - 2x + 9$$

$$\Leftrightarrow b^3 - 8 + b^2 - 2b - 2bx + 4x = 0$$

$$\Leftrightarrow (b - 2)(b^2 + 3b + 4 - 2x) = 0$$

$$\Leftrightarrow b = 2 \text{ hoặc } b^2 + 3b + 4 = 2x. \tag{3}$$

- Với $b^2 + 3b + 4 = 2x$, từ (2) có $x = a + b - 1$, thay vào (3) được $b^2 + 3b + 4 = 2(a + b - 1)$

$$\Leftrightarrow b^2 + b + 6 = 2a. \tag{4}$$

$\text{VT}(4) = \left(b + \dfrac{1}{2}\right)^2 + \dfrac{23}{4} > 5$,

$\text{VP}(4) = 2\sqrt{2 + 4x - x^2} = 2\sqrt{6 - (x - 2)^2} \le 2\sqrt{6} < 5$.

Suy ra (4) không xảy ra và do đó (3) không xảy ra.

- Với $b = 2$, thay vào (2) được $a = x - 1$.

Suy ra

$$\begin{cases} \sqrt{2 + 4x - x^2} = x - 1 \\ \sqrt[3]{2x^2 - 6x + 7} = 2 \end{cases} \Leftrightarrow \begin{cases} x - 1 \ge 0 \\ 2 + 4x - x^2 = (x - 1)^2 \\ 2x^2 - 6x + 7 = 8 \end{cases}$$

$$\Leftrightarrow \begin{cases} x \ge 1 \\ 2x^2 - 6x - 1 = 0 \end{cases} \Leftrightarrow x = \frac{3 + \sqrt{11}}{2}.$$

Vậy PT đã cho có nghiệm duy nhất: $x = \dfrac{3 + \sqrt{11}}{2}$.

### Thí dụ 2. Giải phương trình:

$$\sqrt{7x^2 + 20x - 86} + x\sqrt{31 - 4x - x^2} = 3x + 2.$$

**Phân tích.** Ta nhẩm được $e = 1; f = 3$ và $(P_0; Q_0) = (2x + 2; 1)$ vì

$$\begin{cases} 2x + 2 + x \cdot 1 = 3x + 2 \\ (2x + 2)^2 + 3 \cdot 1^2 = (7x^2 + 20x - 86) + 3(31 - 4x - x^2). \end{cases}$$

**Lời giải.** Đặt $a = \sqrt{7x^2 + 20x - 86}$, $b = \sqrt{31 - 4x - x^2}$.

Suy ra $a^2 + 3b^2 = 4x^2 + 8x + 7$ (1).

Từ PT đã cho ta có: $a + xb = 3x + 2 \Rightarrow a = 3x + 2 - bx$.

Thay vào (1) ta được:

$$(3x + 2 - bx)^2 + 3b^2 = 4x^2 + 8x + 7$$

$$\Leftrightarrow 9x^2 + 4 + b^2x^2 + 12x - 4bx - 6bx^2 + 3b^2 = 4x^2 + 8x + 7$$

$$\Leftrightarrow (x^2 + 3)b^2 - (6x^2 + 4x)b + 5x^2 + 4x - 3 = 0$$

$$\Leftrightarrow (b - 1)\left[(x^2 + 3)b - 5x^2 - 4x + 3\right] = 0$$

$$\Leftrightarrow \left[\begin{aligned} b &= 1 \\ b &= \frac{5x^2 + 4x - 3}{x^2 + 3}. \end{aligned}\right.$$

- Với $b = 1$ thì $a = 2x + 2$, khi đó ta có hệ

$$\begin{cases} \sqrt{7x^2 + 20x - 86} = 2x + 2 \\ \sqrt{31 - 4x - x^2} = 1 \end{cases} \Leftrightarrow \begin{cases} 2x + 2 \ge 0,\; 31 - 4x - x^2 \ge 0 \\ 7x^2 + 20x - 86 = (2x + 2)^2 \\ 31 - 4x - x^2 = 1 \end{cases}$$

$$\Leftrightarrow \begin{cases} -1 \le x \le -2 + \sqrt{35} \\ x^2 + 4x - 30 = 0 \end{cases} \Leftrightarrow \begin{cases} -1 \le x \le -2 + \sqrt{35} \\ x = -2 \pm \sqrt{34} \end{cases} \Leftrightarrow x = -2 + \sqrt{34}.$$

- Với $b = \dfrac{5x^2 + 4x - 3}{x^2 + 3}$ thì ta có

$$\sqrt{31 - 4x - x^2} = \frac{5x^2 + 4x - 3}{x^2 + 3} \Leftrightarrow \sqrt{16 - (x^2 + 4x - 15)} = 4 + \frac{x^2 + 4x - 15}{x^2 + 3}. \tag{2}$$

  - Nếu $x^2 + 4x - 15 > 0$ thì $\text{VT}(2) < 4 < \text{VP}(2)$.
  - Nếu $x^2 + 4x - 15 < 0$ thì $\text{VT}(2) > 4 > \text{VP}(2)$.
  - Nếu $x^2 + 4x - 15 = 0$ thì $\text{VT}(2) = 4 = \text{VP}(2)$, khi đó

$$\begin{cases} b = 4 \\ a = 3x + 2 - 4x \end{cases} \Leftrightarrow \begin{cases} \sqrt{31 - 4x - x^2} = 4 \\ \sqrt{7x^2 + 20x - 86} = 2 - x \end{cases}$$

$$\Leftrightarrow \begin{cases} 2 - x \ge 0,\; 31 - 4x - x^2 \ge 0 \\ 31 - 4x - x^2 = 16 \\ 7x^2 + 20x - 86 = (2 - x)^2 \end{cases} \Leftrightarrow \begin{cases} -2 - \sqrt{35} \le x \le 2 \\ -x^2 - 4x + 15 = 0 \\ 6(x^2 + 4x - 15) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} -2 - \sqrt{35} \le x \le 2 \\ x = -2 \pm \sqrt{19} \end{cases} \Leftrightarrow x = -2 - \sqrt{19}.$$

Vậy PT đã cho có hai nghiệm là $x = -2 + \sqrt{34}$ và $x = -2 - \sqrt{19}$.

### Thí dụ 3. Giải hệ phương trình:

$$\begin{cases} 20x^3 - 11x = 4y^2 & (1) \\ \sqrt{1 - 2xy} + y\sqrt[3]{x^2 + y^2} = x. & (2) \end{cases}$$

**Phân tích.** Với (2) ta nhẩm được $e = f = 1$ và $(P_0; Q_0) = (x - y; 1)$ vì

$$\begin{cases} x - y + y \cdot 1 = x \\ (x - y)^2 + 1^3 = (1 - 2xy) + (x^2 + y^2). \end{cases}$$

**Lời giải.** ĐK: $1 - 2xy \ge 0$.

Đặt $\sqrt{1 - 2xy} = a$; $\sqrt[3]{x^2 + y^2} = b$.

Suy ra $a^2 + b^3 = x^2 + y^2 - 2xy + 1$ (3).

Từ (2) ta có $a + yb = x \Rightarrow a = x - yb$ (4).

Thay (4) vào (3) ta được:

$$(x - by)^2 + b^3 = x^2 + y^2 - 2xy + 1$$

$$\Leftrightarrow b^3 - 1 - 2xy(b - 1) + y^2(b^2 - 1) = 0$$

$$\Leftrightarrow (b - 1)\left[b^2 + b + 1 - 2xy + y^2(b + 1)\right] = 0$$

$$\Leftrightarrow b = 1 \text{ hoặc } b^2 + b + 1 - 2xy + y^2(b + 1) = 0. \tag{5}$$

- Ta có $\sqrt[3]{x^2 + y^2} = b \ge 0$ nên $b^2 + b \ge 0$; $b + 1 > 0$. Nếu $1 - 2xy = y^2(b + 1) = 0$ thì $\begin{cases} xy = \dfrac{1}{2} \\ y = 0 \end{cases}$ (vô lý). Vậy hai số không âm $1 - 2xy$ và $y^2(b + 1)$ không đồng thời bằng $0$ nên $1 - 2xy + y^2(b + 1) > 0$, do đó $\text{VT}(5) > 0$, suy ra (5) không xảy ra.
- Với $b = 1$, thay vào (4) ta được $a = x - y$. Suy ra

$$\begin{cases} \sqrt{1 - 2xy} = x - y \\ \sqrt[3]{x^2 + y^2} = 1 \end{cases} \Leftrightarrow \begin{cases} x - y \ge 0 \\ 1 - 2xy = (x - y)^2 \\ x^2 + y^2 = 1 \end{cases} \Leftrightarrow \begin{cases} x \ge y \\ y^2 = 1 - x^2. \end{cases} \tag{*}$$

Kết hợp $(*)$ với (1) ta có:

$$\begin{cases} x \ge y \\ 20x^3 - 11x = 4y^2 \\ y^2 = 1 - x^2 \end{cases} \Leftrightarrow \begin{cases} x \ge y \\ 20x^3 - 11x = 4(1 - x^2) \\ y^2 = 1 - x^2 \end{cases}$$

$$\Leftrightarrow \begin{cases} x \ge y \\ 20x^3 + 4x^2 - 11x - 4 = 0 \\ y^2 = 1 - x^2 \end{cases} \Leftrightarrow \begin{cases} x \ge y \\ (2x + 1)^2(5x - 4) = 0 \\ y^2 = 1 - x^2 \end{cases}$$

$$\Leftrightarrow \begin{cases} x \ge y \\ x = \dfrac{-1}{2} \\ y^2 = \dfrac{3}{4} \end{cases} \text{ (I)} \quad \text{hoặc} \quad \begin{cases} x \ge y \\ x = \dfrac{4}{5} \\ y^2 = \dfrac{9}{25}. \end{cases} \text{ (II)}$$

Nghiệm $(x, y)$ của (I) và (II) cũng là nghiệm của hệ PT đã cho, là: $\left(\dfrac{-1}{2}; \dfrac{-\sqrt{3}}{2}\right)$, $\left(\dfrac{4}{5}; \dfrac{3}{5}\right)$ và $\left(\dfrac{4}{5}; \dfrac{-3}{5}\right)$.

---

### BÀI TẬP LUYỆN TẬP

**1.** Giải các phương trình sau:

a) $\sqrt[3]{\dfrac{12x^2 + 12x + 9}{4}} = x + \sqrt[4]{\dfrac{4x^3 - 2}{3}}$.

b) $\sqrt{\dfrac{3}{2} - 6x^2} - x\sqrt[3]{7x^2 + 2x + \dfrac{1}{2}} = 1$.

c) $\sqrt{3x^2 - 5x + 6} = x + (x - 1)\sqrt{x^2 + x - 4}$.

d) $\sqrt{2x^2 + 48x - 27} + x\sqrt{2x^2 - 24x + 67} = 4x + 6$.

**2.** Giải các hệ phương trình sau:

a) $\begin{cases} x^3 + y^3 = \dfrac{65}{8} \\ \sqrt{x^2 + y^2 + 2} - y\sqrt{2xy - 1} = x. \end{cases}$

b) $\begin{cases} 3x^3 + 3y^3 + x^3y^3 = 35 \\ \sqrt{x^2 + y^2 - 4} = \sqrt{x^2 - 2xy + 4} - y. \end{cases}$

c) $\begin{cases} 8xy^2 - 2x = 1 \\ \sqrt{3 + 4x - y^2} - x\sqrt[3]{\dfrac{x^2 + y^2 + 2}{3}} = 2. \end{cases}$
