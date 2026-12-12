---
layout: thtt_article
title: "Đưa một số phương trình, hệ phương trình chứa căn thức về dạng đơn giản nhờ tính chất đơn điệu của hàm số"
slug: "03-dua-mot-so-phuong-trinh-he-phuong-trinh-chua-can-thuc-ve-dang-don-gian"
section: "Dành cho Trung học cơ sở"
author: "Chu Tuấn (GV THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: 445
month: "07"
year: 2014
magazine_pages: "3–6"
pages: "3–6"
lang: vi
permalink: /thtt/445/03-dua-mot-so-phuong-trinh-he-phuong-trinh-chua-can-thuc-ve-dang-don-gian/
---

Bài viết này xin trình bày một số phương trình, hệ phương trình chứa căn thức được đưa về dạng đơn giản nhờ tính chất đơn điệu của hàm số được giới thiệu ở lớp 9.

Với $x_1, x_2 \in \mathbb{R}$:

- Nếu $x_1 < x_2$ mà $f(x_1) < f(x_2)$ thì hàm số $y = f(x)$ đồng biến (tăng) trên $\mathbb{R}$.
- Nếu $x_1 < x_2$ mà $f(x_1) > f(x_2)$ thì hàm số $y = f(x)$ nghịch biến (giảm) trên $\mathbb{R}$.

Hàm số tăng hoặc giảm được gọi là hàm số đơn điệu.

Từ định nghĩa trên, ta có thể chứng minh được các kết quả sau:

- **Kết quả 1.** Nếu $f(x), g(x)$ là những hàm số tăng thì $f(x) + g(x)$, $f(g(x))$ cũng là những hàm số tăng còn $-f(x)$ là hàm số giảm.
- $y = \sqrt[2n+1]{x}$ là hàm số đơn điệu tăng ($n \in \mathbb{N}^*$), từ đó ta thu được:
  **Kết quả 2.** PT $\sqrt[2n+1]{x} + x = \sqrt[2n+1]{y} + y \Leftrightarrow x = y$.
  Thật vậy, với $x < y$ thì $\text{VT} < \text{VP}$; với $x > y$ thì $\text{VT} > \text{VP}$ nên các giá trị $x < y$ và $x > y$ không thỏa mãn PT, còn với $x = y$ thỏa mãn PT.
- $y = \sqrt[2n]{x}$ là hàm số đơn điệu tăng ($n \in \mathbb{N}^*$) với mọi $x \ge 0$, từ đó ta thu được:
  **Kết quả 3.** PT $\sqrt[2n]{x} + x = \sqrt[2n]{y} + y \Leftrightarrow x = y$ với mọi $x, y \ge 0$.
  Thật vậy, với $0 \le x < y$ thì $\text{VT} < \text{VP}$; với $x > y \ge 0$ thì $\text{VT} > \text{VP}$ nên các giá trị $0 \le x < y$ và $x > y \ge 0$ không thỏa mãn PT, còn với $x = y \ge 0$ thỏa mãn PT.

Nhờ các kết quả trên, ta có thể biến đổi đưa được một số phương trình, hệ phương trình chứa căn thức về dạng đơn giản. Chúng ta cùng theo dõi các thí dụ sau đây.

---

**Thí dụ 1.** *Áp dụng Kết quả 1, giải các phương trình sau:*
a) $\sqrt{x + 3} + \sqrt[4]{2x - 1} = 4 - x^3$;
b) $\sqrt[5]{x} + \sqrt{3x + 1} = 4 - \sqrt{2x - 1}$;
c) $\sqrt[3]{x + 1} + \sqrt[3]{x + 2} + \sqrt[3]{x + 3} = 0$.

**Lời giải.**

a) ĐKXĐ: $x \ge \dfrac{1}{2}$. Viết lại PT đã cho thành:

$$x^3 + \sqrt{x + 3} + \sqrt[4]{2x - 1} = 4. \tag{1}$$

Ta thấy $x = 1$ thỏa mãn (1); với $x > 1$ thì $\text{VT}(1) > 1 + \sqrt{4} + \sqrt[4]{1} = 4$; với $x < 1$ thì $\text{VT}(1) < 1 + \sqrt{4} + \sqrt[4]{1} = 4$. Điều này chứng tỏ các giá trị $x > 1$; $x < 1$ không là nghiệm của (1). Vậy $x = 1$ là nghiệm duy nhất của PT đã cho.

b) ĐKXĐ: $x \ge \dfrac{1}{2}$. Viết lại PT đã cho thành:

$$\sqrt{2x - 1} + \sqrt[5]{x} + \sqrt{3x + 1} = 4. \tag{2}$$

Ta thấy $x = 1$ thỏa mãn (2); với $x > 1$ thì $\text{VT}(2) > \sqrt{1} + \sqrt[5]{1} + \sqrt{4} = 4$; với $x < 1$ thì $\text{VT}(2) < \sqrt{1} + \sqrt[5]{1} + \sqrt{4} = 4$. Điều này chứng tỏ các giá trị $x > 1$; $x < 1$ không là nghiệm của (2). Vậy $x = 1$ là nghiệm duy nhất của PT đã cho.

c) $\sqrt[3]{x + 1} + \sqrt[3]{x + 2} + \sqrt[3]{x + 3} = 0$. (3)

Ta thấy $x = -2$ thỏa mãn (3); với $x > -2$ thì $\text{VT}(3) > \sqrt[3]{-1} + \sqrt[3]{0} + \sqrt[3]{1} = 0$; với $x < -2$ thì $\text{VT}(3) < \sqrt[3]{-1} + \sqrt[3]{0} + \sqrt[3]{1} = 0$. Điều này chứng tỏ các giá trị $x > -2$; $x < -2$ không là nghiệm của (3). Vậy $x = -2$ là nghiệm duy nhất của PT đã cho.

---

**Thí dụ 2.** *Giải phương trình:* $\sqrt[5]{2x - 1} - \sqrt[5]{5x - 2} = \sqrt{5x - 2} - \sqrt{2x - 1}$.

**Lời giải.** ĐKXĐ: $x \ge \dfrac{1}{2}$. Viết lại PT đã cho thành:

$$\sqrt{5x - 2} + \sqrt[5]{5x - 2} = \sqrt{2x - 1} + \sqrt[5]{2x - 1}. \tag{4}$$

Với $5x - 2 < 2x - 1$ thì $\text{VT}(4) < \text{VP}(4)$; với $5x - 2 > 2x - 1$ thì $\text{VT}(4) > \text{VP}(4)$. Điều này chứng tỏ các giá trị $x$ thỏa mãn ĐKXĐ và thỏa mãn $5x - 2 < 2x - 1$; $5x - 2 > 2x - 1$ không là nghiệm của (4).

Xét $5x - 2 = 2x - 1 \Leftrightarrow x = \dfrac{1}{3}$, không thỏa mãn ĐKXĐ. Vậy PT (4) vô nghiệm.

---

**Thí dụ 3.** *Giải phương trình:* $2x + \sqrt{2x + 1} = \sqrt{x + 3} + \sqrt{1 + \sqrt{x + 3}}$.

**Lời giải.** ĐKXĐ: $x \ge -\dfrac{1}{2}$. Thêm 1 vào hai vế, PT đã cho trở thành:

$$(2x + 1) + \sqrt{2x + 1} = (1 + \sqrt{x + 3}) + \sqrt{1 + \sqrt{x + 3}}. \tag{5}$$

Áp dụng *Kết quả 3*, ta có:

$$(5) \Leftrightarrow 2x + 1 = 1 + \sqrt{x + 3} \Leftrightarrow 2x = \sqrt{x + 3} \Leftrightarrow \begin{cases} x \ge 0 \\ 4x^2 - x - 3 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = -\dfrac{3}{4}. \end{array}\right.$$

Ta thấy $x = 1$ thỏa mãn ĐKXĐ. Vậy $x = 1$ là nghiệm duy nhất của PT đã cho.

---

**Thí dụ 4 (TH&amp;TT, Bài T5/425).** *Giải phương trình:* $x^2 - 2x + 7 + \sqrt{x + 3} = 2\sqrt{1 + 8x} + \sqrt{1 + \sqrt{1 + 8x}}$.

**Lời giải.** ĐKXĐ: $x \ge -\dfrac{1}{8}$. Viết lại PT đã cho thành:

$$(x + 3)^2 + \sqrt{x + 3} = (1 + \sqrt{1 + 8x})^2 + \sqrt{1 + \sqrt{1 + 8x}}. \tag{6}$$

Áp dụng *Kết quả 3*, ta có:

$$(6) \Leftrightarrow x + 3 = 1 + \sqrt{1 + 8x} \Leftrightarrow x + 2 = \sqrt{1 + 8x} \Leftrightarrow \begin{cases} x \ge -2 \\ x^2 - 4x + 3 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 3 \end{array}\right.$$

(thỏa mãn ĐKXĐ). Vậy $\{1; 3\}$ là tập nghiệm của PT đã cho.

---

**Thí dụ 5.** *Giải hệ phương trình:*

$$\begin{cases} x - \sqrt[3]{y^3 + y} = y - \sqrt[3]{x^3 + x} \\ x^5 + y^5 = 2. \end{cases}$$

**Lời giải.** Viết lại HPT đã cho thành:

$$\begin{cases} x + \sqrt[3]{x^3 + x} = y + \sqrt[3]{y^3 + y} & (7) \\ x^5 + y^5 = 2. & (8) \end{cases}$$

Áp dụng *Kết quả 2*, ta có $(7) \Leftrightarrow x = y$. Thế $x = y$ vào PT (8), ta có $2y^5 = 2 \Leftrightarrow y = 1$. Vậy HPT đã cho có nghiệm duy nhất $(x; y) = (1; 1)$.

---

**Thí dụ 6.** *Giải hệ phương trình:*

$$\begin{cases} x^5 - \sqrt[3]{y} = y^5 - \sqrt[3]{x} \\ \sqrt{x - 1} + \sqrt{3y - 2} = 3. \end{cases}$$

**Lời giải.** ĐKXĐ: $x \ge 1; y \ge \dfrac{2}{3}$. Viết lại HPT đã cho thành:

$$\begin{cases} x^5 + \sqrt[3]{x} = y^5 + \sqrt[3]{y} & (9) \\ \sqrt{x - 1} + \sqrt{3y - 2} = 3. & (10) \end{cases}$$

Áp dụng *Kết quả 2*, ta có $(9) \Leftrightarrow x = y$. Thế $x = y$ vào PT (10), ta có:

$$\sqrt{y - 1} + \sqrt{3y - 2} = 3. \tag{11}$$

Ta thấy $y = 2$ thỏa mãn (11); với $y > 2$ thì $\text{VT}(11) > 3$; với $1 \le y < 2$ thì $\text{VT}(11) < 3$. Suy ra $y = 2$ là nghiệm duy nhất của (11). Vậy HPT đã cho có nghiệm duy nhất $(x; y) = (2; 2)$.

---

**Thí dụ 7.** *Giải hệ phương trình:*

$$\begin{cases} \sqrt[4]{x} - \sqrt[4]{y} = (y - x)(xy + 2) & (12) \\ x^2 + y^2 = 2. & (13) \end{cases}$$

**Lời giải.** ĐKXĐ: $x \ge 0; y \ge 0$. Thay $2 = x^2 + y^2$ vào VP của (12) ta có:

$$\sqrt[4]{x} - \sqrt[4]{y} = (y - x)(x^2 + xy + y^2) \Leftrightarrow x^3 + \sqrt[4]{x} = y^3 + \sqrt[4]{y}. \tag{14}$$

Áp dụng *Kết quả 3*, ta có $(14) \Leftrightarrow x = y$. Thế $x = y$ vào PT (13), ta có $2y^2 = 2 \Leftrightarrow y = 1$ (do $y \ge 0$). Vậy HPT đã cho có nghiệm duy nhất $(x; y) = (1; 1)$.

---

**Thí dụ 8.** *Giải hệ phương trình:*

$$\begin{cases} x^3 + x = 2(y + 1)\sqrt{2y + 1} & (15) \\ x - 2\sqrt{2y + 1} + 1 = 0. & (16) \end{cases}$$

**Lời giải.** ĐKXĐ: $y \ge -\dfrac{1}{2}$. Đặt $\sqrt{2y + 1} = t \Leftrightarrow \begin{cases} t \ge 0 \\ 2y + 1 = t^2. \end{cases}$

Suy ra $2(y + 1)\sqrt{2y + 1} = (t^2 + 1)t = t^3 + t$. PT (15) trở thành $x^3 + x = t^3 + t$ (17).

Áp dụng *Kết quả 2*, ta có $(17) \Leftrightarrow x = t$, suy ra $x = \sqrt{2y + 1}$. Thế $x = \sqrt{2y + 1}$ vào PT (16), ta có $\sqrt{2y + 1} - 2\sqrt{2y + 1} + 1 = 0 \Leftrightarrow \sqrt{2y + 1} = 1 \Leftrightarrow y = 0$, suy ra $x = 1$.

Ta thấy $x = 1$ và $y = 0$ thỏa mãn ĐKXĐ. Vậy HPT đã cho có nghiệm duy nhất $(x; y) = (1; 0)$.

---

**Thí dụ 9 (Câu 3, Đề thi Đại học Khối A &amp; A1, năm 2013).** *Giải hệ phương trình:*

$$\begin{cases} \sqrt{x + 1} + \sqrt[4]{x - 1} - \sqrt{y^4 + 2} = y \\ x^2 + 2x(y - 1) + y^2 - 6y + 1 = 0. \end{cases}$$

**Lời giải.** ĐKXĐ: $x \ge 1$. Đặt $\sqrt[4]{x - 1} = t \Leftrightarrow \begin{cases} t \ge 0 \\ x - 1 = t^4. \end{cases}$

Suy ra $\sqrt{x + 1} = \sqrt{t^4 + 2}$, HPT đã cho trở thành:

$$\begin{cases} t + \sqrt{t^4 + 2} = y + \sqrt{y^4 + 2} & (18) \\ (x + y - 1)^2 = 4y. & (19) \end{cases}$$

ĐKXĐ của HPT này là $t \ge 0; y \ge 0$. Áp dụng *Kết quả 3*, ta có $(18) \Leftrightarrow t = y$. Suy ra $x = y^4 + 1$, thay vào PT (19) ta có:

$$(y^4 + y)^2 = 4y \Leftrightarrow y(y^7 + 2y^4 + y - 4) = 0 \Leftrightarrow y(y - 1)(y^6 + y^5 + y^4 + 3y^3 + 3y^2 + 3y + 4) = 0$$
$$\Leftrightarrow y = 0 \text{ hoặc } y = 1$$

(vì $y^6 + y^5 + y^4 + 3y^3 + 3y^2 + 3y + 4 \ge 4 > 0, \forall y \ge 0$). Do đó HPT (18), (19) tương đương với:

$$\begin{cases} x = y^4 + 1 \\ \left[\begin{array}{l} y = 0 \\ y = 1 \end{array}\right. \end{cases} \Leftrightarrow \left[\begin{array}{l} \begin{cases} x = 1 \\ y = 0 \end{cases} \\ \begin{cases} x = 2 \\ y = 1. \end{cases} \end{array}\right.$$

Vậy HPT đã cho có hai nghiệm $(x; y)$ là $(1; 0)$ và $(2; 1)$.

---

**Thí dụ 10.** *Giải hệ phương trình:*

$$\begin{cases} 2y^3 + y + 2x\sqrt{1 - x} = 3\sqrt{1 - x} & (20) \\ y + \sqrt{2y^2 + 1} = 4 + \sqrt{x + 4}. & (21) \end{cases}$$

**Lời giải.** ĐKXĐ: $-4 \le x \le 1$. Đặt $\sqrt{1 - x} = t \Leftrightarrow \begin{cases} t \ge 0 \\ 1 - x = t^2. \end{cases}$

Suy ra $2x\sqrt{1 - x} = 2t(1 - t^2) = 2t - 2t^3$. Do đó PT (20) trở thành $2y^3 + y = 2t^3 + t$ (22).

Áp dụng *Kết quả 2* ta có $(22) \Leftrightarrow y = t$, suy ra $y = \sqrt{1 - x} \Leftrightarrow \begin{cases} y \ge 0 \\ y^2 = 1 - x. \end{cases}$

Thế $y^2 = 1 - x$ và $y = \sqrt{1 - x}$ vào PT (21), ta có:

$$\sqrt{1 - x} + \sqrt{3 - 2x} = 4 + \sqrt{x + 4}$$
$$\Leftrightarrow (\sqrt{3 - 2x} - 3) + (\sqrt{1 - x} - 2) = \sqrt{x + 4} - 1$$
$$\Leftrightarrow (x + 3)\left(\frac{1}{\sqrt{x + 4} + 1} + \frac{1}{\sqrt{1 - x} + 2} + \frac{2}{\sqrt{3 - 2x} + 3}\right) = 0 \Leftrightarrow x = -3.$$

Từ đó suy ra $y = 2$. Vậy HPT đã cho có nghiệm duy nhất $(x; y) = (-3; 2)$.

## Bài tập

Giải các phương trình và hệ phương trình sau:

1. $x^3 - 6 = \sqrt[3]{x + 6}$
2. $\sqrt{5 - x} - \sqrt{3x + 1} = 8x^2 + 16x - 24$
3. $\sqrt{2x - 1} - \sqrt{5x - 2} = (5x - 2)^3 - (2x - 1)^3$
4. $\sqrt[3]{x^2 + 1} + \sqrt[5]{2x^2 + 2} = \sqrt[3]{x + 2} + \sqrt[5]{x + 3}$
5. $x + \sqrt{2x} = \dfrac{1}{x} + \sqrt{x + \dfrac{1}{x}}$
6. $4x^3 + x - (x + 1)\sqrt{2x + 1} = 0$
7. $\begin{cases} x^3 + 2x = 3(y + 1)\sqrt{3y + 1} \\ \sqrt{2x - 3} + \sqrt{3y - 2} = 2 \end{cases}$
8. $\begin{cases} 3y^3 + 2y + 3x\sqrt{2 - x} = 8\sqrt{2 - x} \\ \sqrt{5 - 4x} + \sqrt{3y + 1} = 3 \end{cases}$
9. $\begin{cases} \sqrt{x} + \sqrt{x + 2} + \sqrt{x + 4} = \sqrt{y - 1} + \sqrt{y - 3} + \sqrt{y - 5} \\ x + y + x^2 + y^2 = 44 \end{cases}$
10. $\begin{cases} x^3 + 12y + x + 2 = 8y^3 + 8y \\ \sqrt{x^2 + 8y^3} + 2y = 5x \end{cases}$
11. $\begin{cases} x^3 - 3x^2 + 2 = \sqrt{y^3 + 3y^2} \\ 3\sqrt{x - 2} = \sqrt{y^2 + 8y} \end{cases}$
