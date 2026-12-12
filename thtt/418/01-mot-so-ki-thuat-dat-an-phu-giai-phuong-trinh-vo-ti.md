---
layout: thtt_article
title: "Một số kĩ thuật đặt ẩn phụ để giải phương trình vô tỉ"
slug: "01-mot-so-ki-thuat-dat-an-phu-giai-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Phạm Trung Kiên (GV THCS Hồ Tùng Mậu, Ân Thi, Hưng Yên)"
issue: 418
month: "04"
year: 2012
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/418/01-mot-so-ki-thuat-dat-an-phu-giai-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Có rất nhiều dạng phương trình vô tỉ (chứa ẩn dưới dấu căn) và tương ứng có rất nhiều cách giải. Một trong những cách hay được áp dụng để giải chúng là phương pháp đặt ẩn phụ. Bài viết này xin giới thiệu một số kĩ thuật đặt ẩn phụ thường dùng để giải phương trình vô tỉ.

## Kĩ thuật 1. Đặt ẩn phụ đưa về phương trình bậc hai

- **Dạng 1.** $\alpha \cdot f(x) + \beta \cdot \sqrt{f(x)} + \gamma = 0$.
  Đặt $t = \sqrt{f(x)}$ ($t \ge 0$) thì $f(x) = t^2$. Phương trình đã cho trở thành $\alpha t^2 + \beta t + \gamma = 0$.

- **Dạng 2.** $\alpha (x-a)(x-b) + \beta (x-a)\sqrt{\dfrac{x-b}{x-a}} + \gamma = 0$.
  Đặt $t = (x-a)\sqrt{\dfrac{x-b}{x-a}}$ thì $t^2 = (x-a)(x-b)$. Phương trình đã cho trở thành $\alpha t^2 + \beta t + \gamma = 0$.

- **Dạng 3.** $\alpha(\sqrt{A} \pm \sqrt{B})^2 + \beta(\sqrt{A} \pm \sqrt{B}) + \gamma = 0$.
  Đặt $t = \sqrt{A} \pm \sqrt{B}$. Phương trình trở thành $\alpha t^2 + \beta t + \gamma = 0$.

**Thí dụ 1.** *Giải phương trình*

$$x^2 - 4x + 2 = 2\sqrt{x^2 - 4x + 5}. \tag{1}$$

**Lời giải.** Đặt $t = \sqrt{x^2 - 4x + 5}$ ($t \ge 0$). PT (1) trở thành

$$t^2 - 2t - 3 = 0 \Leftrightarrow \left[\begin{array}{l} t = -1 \text{ (loại)} \\ t = 3. \end{array}\right.$$

Với $t = 3$ thì $\sqrt{x^2 - 4x + 5} = 3 \Leftrightarrow x^2 - 4x - 4 = 0 \Leftrightarrow x = 2 \pm 2\sqrt{2}$ là hai nghiệm của PT (1). $\square$

**Thí dụ 2.** *Giải phương trình*

$$(x+5)(x-2) - 4(x+5)\sqrt{\dfrac{x-2}{x+5}} + 3 = 0. \tag{2}$$

**Lời giải.** ĐK: $x < -5$ hoặc $x \ge 2$.

Đặt $t = (x+5)\sqrt{\dfrac{x-2}{x+5}} \Rightarrow t^2 = (x+5)(x-2)$. PT (2) trở thành

$$t^2 - 4t + 3 = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = 3. \end{array}\right.$$

- Với $t = 1$ thì $(x+5)\sqrt{\dfrac{x-2}{x+5}} = 1 \Leftrightarrow \begin{cases} x+5 > 0 \\ (x+5)(x-2) = 1 \end{cases} \Leftrightarrow \begin{cases} x > -5 \\ x^2 + 3x - 11 = 0 \end{cases} \Leftrightarrow x = \dfrac{-3 + \sqrt{53}}{2}$ (tmđk).
- Với $t = 3$ thì $(x+5)\sqrt{\dfrac{x-2}{x+5}} = 3 \Leftrightarrow \begin{cases} x+5 > 0 \\ (x+5)(x-2) = 9 \end{cases} \Leftrightarrow \begin{cases} x > -5 \\ x^2 + 3x - 19 = 0 \end{cases} \Leftrightarrow x = \dfrac{-3 + \sqrt{85}}{2}$ (tmđk).

Tập nghiệm của PT (2) là $\left\{\dfrac{-3 + \sqrt{53}}{2}; \dfrac{-3 + \sqrt{85}}{2}\right\}$. $\square$

**Thí dụ 3.** *Giải phương trình*

$$\sqrt{7x+7} + \sqrt{7x-6} + 2\sqrt{49x^2 + 7x - 42} = 181 - 14x. \tag{3}$$

**Lời giải.** ĐK: $x \ge \dfrac{6}{7}$. Đặt $t = \sqrt{7x+7} + \sqrt{7x-6}$ ($t \ge 0$). PT (3) trở thành

$$t^2 + t - 182 = 0 \Leftrightarrow \left[\begin{array}{l} t = -14 \text{ (loại)} \\ t = 13. \end{array}\right.$$

Với $t = 13$ thì $\sqrt{7x+7} + \sqrt{7x-6} = 13 \Leftrightarrow \sqrt{49x^2 + 7x - 42} = 84 - 7x \Leftrightarrow x = 6$.

Vậy PT (3) có nghiệm duy nhất $x = 6$. $\square$

## Kĩ thuật 2. Đặt ẩn phụ không triệt để

Đối với phương trình có dạng

$$\sqrt{f(x)} \cdot Q(x) = f(x) + P(x).$$

Đặt $t = \sqrt{f(x)}$ ($t \ge 0$). PT đã cho trở thành $t^2 - t\cdot Q(x) + P(x) = 0$. Đến đây tìm $t$ theo $x$. Cuối cùng giải PT $\sqrt{f(x)} = t$ và kết luận nghiệm.

**Thí dụ 4.** *Giải phương trình*

$$2012x^2 - 4x + 3 = 2011x\sqrt{4x - 3}. \tag{4}$$

**Lời giải.** ĐK: $x \ge \dfrac{3}{4}$. Đặt $t = \sqrt{4x - 3}$ ($t \ge 0$). PT (4) trở thành

$$2012x^2 - 2011xt - t^2 = 0 \Leftrightarrow \left[\begin{array}{l} x = t \\ x = \dfrac{-t}{2012} \le 0 \text{ (loại)}. \end{array}\right.$$

Với $x = t$, ta có $x^2 - 4x + 3 = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 3. \end{array}\right.$

Vậy PT (4) có hai nghiệm $x = 1$ và $x = 3$. $\square$

**Thí dụ 5.** *Giải phương trình*

$$(x+1)\sqrt{x^2 - 2x + 3} = x^2 + 1. \tag{5}$$

**Lời giải.** Đặt $t = \sqrt{x^2 - 2x + 3}$ ($t \ge \sqrt{2}$). PT (5) trở thành

$$(x+1)t = x^2 + 1 \Leftrightarrow x^2 - 2x + 3 - (x+1)t + 2(x-1) = 0$$

$$\Leftrightarrow t^2 - (x+1)t + 2(x-1) = 0 \Leftrightarrow \left[\begin{array}{l} t = 2 \\ t = x - 1. \end{array}\right.$$

- Với $t = 2$, ta có $\sqrt{x^2 - 2x + 3} = 2 \Leftrightarrow x^2 - 2x - 1 = 0 \Leftrightarrow x = 1 + \sqrt{2};\, x = 1 - \sqrt{2}$.
- Với $t = x - 1$ thì dẫn đến $2 = 0$ (vô lí).

Vậy PT (5) có hai nghiệm $x = 1 + \sqrt{2};\, x = 1 - \sqrt{2}$. $\square$

## Kĩ thuật 3. Đặt ẩn phụ đưa về phương trình tích

**Thí dụ 6.** *Giải phương trình*

$$x = (2010 + \sqrt{x})(1 - \sqrt{1 - \sqrt{x}})^2. \tag{6}$$

**Lời giải.** ĐK: $0 \le x \le 1$. Đặt $t = \sqrt{1 - \sqrt{x}} \Rightarrow 0 \le t \le 1$.

Khi đó $\sqrt{x} = 1 - t^2 \Rightarrow x = (1 - t^2)^2$. PT (6) trở thành

$$(1 - t^2)^2 = (2011 - t^2)(1 - t)^2 \Leftrightarrow 2(1 - t)^2(t^2 + t - 1005) = 0$$

$$\Leftrightarrow (1 - t)^2 = 0 \quad (\text{vì } 0 \le t \le 1 \text{ nên } t^2 + t - 1005 < 0)$$

$$\Leftrightarrow t = 1 \Leftrightarrow 1 = \sqrt{1 - \sqrt{x}} \Leftrightarrow x = 0 \text{ (tmđk)}.$$

Vậy PT (6) có nghiệm duy nhất $x = 0$. $\square$

**Thí dụ 7.** *Giải phương trình*

$$2(x^2 + 2) = 5\sqrt{x^3 + 1}. \tag{7}$$

**Lời giải.** ĐK: $x \ge -1$. Đặt $u = \sqrt{x+1}$ ($u \ge 0$); $v = \sqrt{x^2 - x + 1}$ ($v \ge 0$). PT (7) trở thành

$$2(u^2 + v^2) = 5uv \Leftrightarrow (u - 2v)(2u - v) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} u = 2v \\ 2u = v \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 4x^2 - 5x + 3 = 0 \\ x^2 - 5x - 3 = 0 \end{array}\right. \Leftrightarrow x = \dfrac{5 - \sqrt{37}}{2};\, x = \dfrac{5 + \sqrt{37}}{2}.$$

Vậy PT (7) có hai nghiệm như trên. $\square$

**Thí dụ 8.** *Giải phương trình*

$$\sqrt[3]{7x+1} - \sqrt[3]{x^2 - x - 8} + \sqrt[3]{x^2 - 8x - 1} = 2. \tag{8}$$

**Lời giải.** Đặt $a = \sqrt[3]{7x+1};\, b = -\sqrt[3]{x^2 - x - 8};\, c = \sqrt[3]{x^2 - 8x - 1}$, ta có

$$a + b + c = 2 \Leftrightarrow (a + b + c)^3 = 8 \tag{8'}$$

$$a^3 + b^3 + c^3 = (7x+1) - (x^2 - x - 8) + (x^2 - 8x - 1) = 8. \tag{8''}$$

Từ (8') và (8'') ta có

$$(a + b + c)^3 - (a^3 + b^3 + c^3) = 3(a+b)(b+c)(c+a) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} a = -b \\ b = -c \\ c = -a \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt[3]{7x+1} = \sqrt[3]{x^2 - x - 8} \\ \sqrt[3]{x^2 - x - 8} = \sqrt[3]{x^2 - 8x - 1} \\ \sqrt[3]{x^2 - 8x - 1} = -\sqrt[3]{7x+1} \end{array}\right.$$

$$\Leftrightarrow \left[\begin{array}{l} x^2 - 8x - 9 = 0 \\ 7x - 7 = 0 \\ x^2 - x = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -1;\, x = 9 \\ x = 1 \\ x = 0;\, x = 1. \end{array}\right.$$

Vậy PT (8) có tập nghiệm là $S = \{-1; 0; 1; 9\}$. $\square$

## Kĩ thuật 4. Đặt ẩn phụ đưa về hệ phương trình đơn giản

**Thí dụ 9.** *Giải phương trình*

$$\sqrt[3]{24+x} + \sqrt{12-x} = 6. \tag{9}$$

**Lời giải.** ĐK: $x \le 12$. Đặt $u = \sqrt[3]{24+x};\, v = \sqrt{12-x} \Rightarrow u \le \sqrt[3]{36};\, v \ge 0$. Ta có HPT

$$\begin{cases} u + v = 6 \\ u^3 + v^2 = 36 \end{cases} \Leftrightarrow \begin{cases} v = 6 - u \\ u^3 + (6-u)^2 = 36 \end{cases} \Leftrightarrow \begin{cases} v = 6 - u \\ u(u^2 + u - 12) = 0 \end{cases} \Leftrightarrow \begin{cases} v = 6 - u \\ u = 0;\, u = -4;\, u = 3. \end{cases}$$

Từ đây ta tìm được $x = -24;\, x = -88;\, x = 3$.

Tập nghiệm của PT (9) là $\{-88; -24; 3\}$. $\square$

## Kĩ thuật 5. Đặt ẩn phụ đưa về hệ phương trình đối xứng loại 2

Đối với PT có dạng

$$(\alpha x + \beta)^n = p\sqrt[n]{ax + b} + \gamma \quad (\text{với } \alpha p = a;\, \beta p + \gamma = b).$$

Đặt $\alpha t + \beta = \sqrt[n]{ax + b}$, ta có hệ đối xứng loại 2:

$$\begin{cases} (\alpha x + \beta)^n = at + b \\ (\alpha t + \beta)^n = ax + b. \end{cases}$$

**Thí dụ 10.** *Giải phương trình*

$$x^3 + 1 = 2\sqrt[3]{2x - 1}. \tag{10}$$

**Lời giải.** Đặt $t = \sqrt[3]{2x - 1}$, ta có HPT

$$\begin{cases} x^3 + 1 = 2t \\ t^3 + 1 = 2x \end{cases} \Leftrightarrow \begin{cases} x^3 + 1 = 2t \\ x^3 - t^3 = 2(t - x) \end{cases} \Leftrightarrow \begin{cases} x^3 + 1 = 2t \\ (x - t)(x^2 + t^2 + tx + 2) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} x = t \\ x^3 - 2t + 1 = 0 \end{cases} \quad (\text{do } x^2 + t^2 + tx + 2 > 0).$$

Giải HPT ta được $x = 1;\, x = \dfrac{-1 \pm \sqrt{5}}{2}$.

Vậy tập nghiệm của PT (10) là $\left\{1; \dfrac{-1 \pm \sqrt{5}}{2}\right\}$. $\square$

**Thí dụ 11.** *Giải phương trình*

$$x^2 - 2x = 2\sqrt{2x - 1}. \tag{11}$$

**Lời giải.** ĐK: $x \ge \dfrac{1}{2}$. Đặt $y - 1 = \sqrt{2x - 1} \Rightarrow y \ge 1$. Ta có HPT

$$\begin{cases} x^2 - 2x = 2(y - 1) \\ y^2 - 2y = 2(x - 1) \end{cases} \Leftrightarrow \begin{cases} (x - y)(x + y) = 0 \\ x^2 - 2x = 2(y - 1) \end{cases}$$

$$\Leftrightarrow \begin{cases} x = y \\ x^2 - 2x = 2(y - 1) \; (*) \end{cases} \quad \text{hoặc} \quad \begin{cases} x = -y \\ x^2 - 2x = 2(y - 1). \end{cases}$$

- Thay $x = y$ vào PT $(*)$ có $x^2 - 4x + 2 = 0 \Leftrightarrow x = 2 \pm \sqrt{2}$. Do $y = x = 2 - \sqrt{2} < 1$ (loại), nên $x = 2 + \sqrt{2}$.
- Thay $x = -y$ vào PT $(*)$ có $x^2 = -2$ (vô nghiệm).

Vậy PT (11) có nghiệm duy nhất $x = 2 + \sqrt{2}$. $\square$

## Bài tập tự luyện

**1.** Giải các phương trình sau:

a) $(x+1)(x+4) = 5\sqrt{x^2 + 5x + 28}$.
b) $-4\sqrt{(4-x)(2+x)} = x^2 - 2x - 12$.
c) $5\sqrt{x} + \dfrac{5}{2\sqrt{x}} = 2x + \dfrac{1}{2x} + 4$.
d) $\sqrt{3x-2} + \sqrt{x-1} = 4x - 9 + 2\sqrt{3x^2 - 5x + 2}$.
e) $(x-3)(x+1) + 4(x-3)\sqrt{\dfrac{x+1}{x-3}} + 3 = 0$.

**2.** Giải các phương trình sau:

a) $x^2 + (3 - \sqrt{x^2 + 2})x = 1 + 2\sqrt{x^2 + 2}$.
b) $x^2 + x + 12\sqrt{x+1} = 36$.
c) $2(1-x)\sqrt{x^2 + 2x - 1} = x^2 - 2x - 1$.

**3.** Giải các phương trình sau:

a) $x + \sqrt{5 + \sqrt{x-1}} = 0$.
b) $x^2 + \sqrt{x + \dfrac{3}{2}} = \dfrac{9}{4}$.
c) $x(x+5) = 3\sqrt[3]{x^2 + 5x + 2} - 4$.
d) $\sqrt[4]{x - \sqrt{x^2 - 1}} + \sqrt{x + \sqrt{x^2 - 1}} = 2$.

**4.** Giải các phương trình sau:

a) $\sqrt{4x^2 + 5x + 1} - 2\sqrt{x^2 - x + 1} = 9x - 3$.
b) $2(x^2 - 3x + 2) = 3\sqrt{x^3 + 8}$.
c) $x^2 + 3\sqrt{x^2 - 1} = \sqrt{x^4 - x^2 + 1}$.
d) $\sqrt{5x^2 - 14x + 9} - \sqrt{x^2 - x - 20} = 5\sqrt{x + 1}$.

**5.** Giải các phương trình sau:

a) $\sqrt[3]{3x + 1} + \sqrt[3]{5 - x} + \sqrt[3]{2x - 9} - \sqrt[3]{4x - 3} = 0$.
b) $x = \sqrt{2-x}\cdot\sqrt{3-x} + \sqrt{3-x}\cdot\sqrt{5-x} + \sqrt{5-x}\cdot\sqrt{2-x}$.
c) $\sqrt[3]{3x^2 - x + 2011} - \sqrt[3]{3x^2 - 7x + 2012} - \sqrt[3]{6x - 2013} = \sqrt[3]{2012}$.

**6.** Giải các phương trình sau:

a) $x\sqrt[3]{25 - x}(x + \sqrt[3]{25 - x^3}) = 30$.
b) $\sqrt[4]{57 - x} + \sqrt[4]{x + 40} = 5$.
c) $x + \sqrt{2011 + \sqrt{x-1}} = 2012$.
d) $\sqrt[3]{\dfrac{1}{2} + x} + \sqrt{\dfrac{1}{2} - x} = 1$.
e) $x^2 + \sqrt{x + 5} = 5$.

**7.** Giải các phương trình sau:

a) $x = 2011 + \sqrt{2011 + \sqrt{x}}$.
b) $2x^2 - 6x - 1 = \sqrt{4x + 5}$.
c) $x^3 + 2 = 3\sqrt[3]{3x - 2}$.
d) $7x^2 + 7x = \sqrt{\dfrac{4x + 9}{28}}$.
