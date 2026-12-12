---
layout: thtt_article
title: "Một ứng dụng của phép chia đa thức"
slug: "02-mot-ung-dung-cua-phep-chia-da-thuc"
section: "Dành cho Trung học cơ sở"
author: "Phạm Thanh Nga (GV THCS Ngô Gia Tự, TP. Hải Dương)"
issue: 426
month: "12"
year: 2012
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/426/02-mot-ung-dung-cua-phep-chia-da-thuc/
---

Phép chia đa thức có nhiều ứng dụng. Trong bài viết này chúng ta cùng tìm hiểu một ứng dụng của nó vào bài toán tính giá trị của biểu thức thông qua một số thí dụ cụ thể.

## I. Kiến thức cần nhớ

1) Khi chia đa thức $f(x)$ cho đa thức $g(x)$ được đa thức thương $q(x)$ và đa thức dư $r(x)$ thì

$$f(x) = g(x)\cdot q(x) + r(x) \quad \text{với } \deg r(x) < \deg g(x).$$

Đặc biệt, khi $g(x) = 0$ thì $f(x) = r(x)$.

2) Nếu đa thức $f(x)$ nhận các số $a_1, a_2, \dots, a_n$ làm nghiệm thì $f(x)$ chia hết cho đa thức $(x - a_1)(x - a_2)\cdots(x - a_n)$.

## II. Một số thí dụ

**Thí dụ 1.** *(Đề thi vào lớp 10 THPT Hải Dương 2004 – 2005)*

*Tính giá trị của biểu thức $A = \dfrac{x^5 - 4x^3 - 3x + 9}{x^4 + 3x^2 + 11}$ với $\dfrac{x}{x^2 + x + 1} = \dfrac{1}{4}$.*

**Lời giải.** Ta có $\dfrac{x}{x^2 + x + 1} = \dfrac{1}{4} \Leftrightarrow x^2 + x + 1 = 4x \Leftrightarrow x^2 - 3x + 1 = 0$, suy ra $x \ne 0$.

Thực hiện phép chia đa thức $x^5 - 4x^3 - 3x + 9$ cho $x^2 - 3x + 1$ ta được thương là $x^3 + 3x^2 + 4x + 9$ và dư $20x$ nên

$$x^5 - 4x^3 - 3x + 9 = (x^3 + 3x^2 + 4x + 9)(x^2 - 3x + 1) + 20x = 20x \quad (\text{do } x^2 - 3x + 1 = 0).$$

Tiếp tục thực hiện phép chia đa thức $x^4 + 3x^2 + 11$ cho $x^2 - 3x + 1$ ta được thương là $x^2 + 3x + 11$ và dư $30x$, nên

$$x^4 + 3x^2 + 11 = (x^2 - 3x + 1)(x^2 + 3x + 11) + 30x = 30x \quad (\text{do } x^2 - 3x + 1 = 0).$$

Vậy $A = \dfrac{20x}{30x} = \dfrac{2}{3}$ (do $x \ne 0$). $\square$

**Thí dụ 2.** *(Đề thi vào lớp 10 THPT Hải Dương 2008 – 2009)*

*Cho biểu thức $B = (4x^5 + 4x^4 - 5x^3 + 5x - 2)^2 + 2008$. Tính giá trị của $B$ khi $x = \dfrac{1}{2}\sqrt{\dfrac{\sqrt{2} - 1}{\sqrt{2} + 1}}$.*

**Lời giải.** Ta có

$$x = \frac{1}{2}\sqrt{\frac{\sqrt{2} - 1}{\sqrt{2} + 1}} = \frac{1}{2}\sqrt{\frac{(\sqrt{2} - 1)^2}{2 - 1}} = \frac{\sqrt{2} - 1}{2}.$$

Dẫn đến $2x + 1 = \sqrt{2} \Rightarrow 4x^2 + 4x + 1 = 2 \Leftrightarrow 4x^2 + 4x - 1 = 0$.

Thực hiện phép chia đa thức $4x^5 + 4x^4 - 5x^3 + 5x - 2$ cho $4x^2 + 4x - 1$ ta được thương là $x^3 - x + 1$ và dư $-1$, nên

$$4x^5 + 4x^4 - 5x^3 + 5x - 2 = (4x^2 + 4x - 1)(x^3 - x + 1) + (-1) = -1 \quad (\text{do } 4x^2 + 4x - 1 = 0).$$

Do đó $B = (-1)^2 + 2008 = 2009$. $\square$

**Thí dụ 3.** *Cho $x$ là số thực thỏa mãn $x^3 - x^2 + x - 2 = 0$. Chứng minh rằng $\dfrac{x^6 + x^4 - 5x^3 + 2x^2 + 3}{x^2 - x + 2} < 2$.*

**Lời giải.** Thực hiện phép chia đa thức $x^6 + x^4 - 5x^3 + 2x^2 + 3$ cho $x^3 - x^2 + x - 2$ ta được thương là $x^3 + x^2 + x - 3$ và dư $5x - 3$ nên

$$x^6 + x^4 - 5x^3 + 2x^2 + 3 = (x^3 - x^2 + x - 2)(x^3 + x^2 + x - 3) + 5x - 3 = 5x - 3.$$

Bài toán đưa về chứng minh bất đẳng thức

$$\frac{5x - 3}{x^2 - x + 2} < 2. \tag{*}$$

Do $x^2 - x + 2 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{7}{4} > 0$ với mọi $x \in \mathbb{R}$ nên

$$(*) \Leftrightarrow 5x - 3 < 2x^2 - 2x + 4 \Leftrightarrow 2x^2 - 7x + 7 > 0 \Leftrightarrow x^2 - \frac{7}{2}x + \frac{7}{2} > 0 \Leftrightarrow \left(x - \frac{7}{4}\right)^2 + \frac{7}{16} > 0$$

luôn đúng $\forall x \in \mathbb{R}$. Vậy BĐT $(*)$ luôn đúng, suy ra đpcm. $\square$

**Thí dụ 4.** *Cho $f(x)$ là một đa thức bậc $2012$, thỏa mãn điều kiện $f(n) = \dfrac{n}{n + 1}$ với $n = 0, 1, 2, 3, \dots, 2012$. Tính $f(2013)$.*

**Lời giải.** Đặt $g(x) = (x + 1)f(x) - x$ $\quad (1)$ thì $g(x)$ là đa thức bậc $2013$ và nhận các số $0, 1, 2, 3, \dots, 2012$ làm các nghiệm của nó. Do đó $g(x) \vdots x(x - 1)(x - 2)(x - 3)\cdots(x - 2012)$.

Vì đa thức $x(x - 1)(x - 2)(x - 3)\cdots(x - 2012)$ có bậc $2013$ nên

$$g(x) = a x(x - 1)(x - 2)(x - 3)\cdots(x - 2012), \quad a \in \mathbb{R}. \tag{2}$$

Từ (1) có $g(-1) = (-1 + 1)f(-1) + 1 = 1$.

Từ (2) có $g(-1) = a(-1)(-2)(-3)(-4)\cdots(-2013) = -a \cdot (2013!)$.

Suy ra $1 = -a \cdot (2013!) \Rightarrow a = \dfrac{-1}{2013!}$.

Từ (2) có $g(2013) = \dfrac{-1}{2013!} \cdot (2013!) = -1$.

Từ (1) có $g(2013) = 2014 f(2013) - 2013$. Do đó

$$2014 f(2013) - 2013 = -1 \Leftrightarrow f(2013) = \frac{2012}{2014} = \frac{1006}{1007}. \quad \square$$

**Thí dụ 5.** *Cho $u$ là nghiệm của đa thức $x^3 - x - 1$. Hãy tìm các số hữu tỉ $a, b, c$ sao cho $\dfrac{1}{u^2 + u + 1} = au^2 + bu + c$.*

**Lời giải.** Do $u$ là nghiệm của đa thức $x^3 - x - 1$ nên $u^3 - u - 1 = 0 \Rightarrow u \ne 1$ và $u \ne 0$.

Thực hiện phép chia đa thức $u^3 - u - 1$ cho $u^2 + u + 1$ được thương $u - 1$ và dư $-u$, nên

$$u^3 - u - 1 = (u^2 + u + 1)(u - 1) - u \Rightarrow (u^2 + u + 1)(u - 1) = u \Rightarrow \frac{1}{u^2 + u + 1} = \frac{u - 1}{u}.$$

Lại có $u^3 - u - 1 = 0 \Rightarrow u - 1 = -u^3 + 2u$. Suy ra

$$\frac{1}{u^2 + u + 1} = \frac{-u^3 + 2u}{u} = -u^2 + 2.$$

Vậy $a = -1; b = 0; c = 2$ là các số hữu tỉ thỏa mãn $\dfrac{1}{u^2 + u + 1} = au^2 + bu + c$. $\square$

## Bài tập

1. Cho $\dfrac{x}{x^2 - x + 1} = \dfrac{1}{5}$. Tính giá trị của biểu thức

$$C = \frac{x^5 - 3x^4 - 16x^3 - 5x^2 + 63x - 2}{2x^4 - 15x^3 + 21x^2 + 61x + 1}.$$

2. Cho $x = \sqrt{3} - 1$. Tính giá trị của biểu thức $D = (x^5 + x^4 - 7x^3 - 4x^2 - 9x - 8)^2 + 2012$.

3. Cho $u$ là nghiệm của đa thức $x^3 - x + 1$.
   a) Tìm đa thức với hệ số hữu tỉ nhận: i) $u^2$ là nghiệm; ii) $u^2 - u + 1$ là nghiệm; iii) $u^4 + 1$ là nghiệm.
   b) Hãy biểu diễn $\dfrac{1}{u^2}; \dfrac{1}{u^2 - u + 1}; \dfrac{1}{u^4 + 1}$ dưới dạng $au^2 + bu + c$, với $a, b, c$ là các số hữu tỉ.

4. Cho $x = 1 + \sqrt[3]{2} + \sqrt[3]{4}$. Tính giá trị của biểu thức $S = \left(1 + \dfrac{1}{x}\right)^6$.

5. Cho $f(x)$ là một đa thức bậc $2000$ thỏa mãn $f(n) = \dfrac{1}{n}$ với $n = 1, 2, 3, \dots, 2001$. Tính $f(2002)$. *(Đề thi vào lớp 10 THPT chuyên Nguyễn Trãi, Hải Dương, năm 2002).*
