---
layout: thtt_article
title: "Phương pháp đồng bậc giải hệ phương trình"
slug: 02-phuong-phap-dong-bac-giai-he-phuong-trinh
section: "Dành cho Trung học cơ sở"
author: "Dương Văn Duy (GV THPT Nguyên Hồng, TP. Bắc Giang, Bắc Giang)"
issue: 493
month: "07"
year: 2018
magazine_pages: "6"
pages: [8]
lang: vi
permalink: /thtt/493/02-phuong-phap-dong-bac-giai-he-phuong-trinh/
---

Trong tạp chí TH&amp;TT số 484 (tháng 10 - 2017) tác giả *Mai Văn Năm* đã giới thiệu phương pháp đồng bậc trong chứng minh bất đẳng thức. Trong bài viết này tôi xin đưa ra một ứng dụng nữa của phương pháp này trong việc giải các hệ phương trình.

### Thí dụ 1
*Giải hệ phương trình:*

$$\begin{cases} 2y^2 - x^2 = 1 \\ 2x^3 - y^3 = 2y - x. \end{cases}$$

**Lời giải.** Từ hệ PT

$$\Rightarrow 2x^3 - y^3 = (2y - x)(2y^2 - x^2)$$

$$\Leftrightarrow 2x^3 - y^3 = 4y^3 - 2xy^2 - 2x^2y + x^3$$

$$\Leftrightarrow x^3 + 2x^2y + 2xy^2 - 5y^3 = 0 \qquad (*)$$

- $y = 0 \Rightarrow x = 0$ không là nghiệm của hệ PT.
- $y \neq 0$ ta chia cả 2 vế của $(*)$ cho $y^3$ ta được:

$$\left(\frac{x}{y}\right)^3 + 2\left(\frac{x}{y}\right)^2 + 2\left(\frac{x}{y}\right) - 5 = 0.$$

Đặt $t = \dfrac{x}{y}$ ta có: $t^3 + 2t^2 + 2t - 5 = 0 \Leftrightarrow (t - 1)(t^2 + 3t + 5) = 0 \Leftrightarrow t = 1 \Rightarrow \dfrac{x}{y} = 1 \Rightarrow x = y$.

Vậy hệ trên có 2 nghiệm: $(x; y) = (1; 1)$ và $(-1; -1)$.

### Thí dụ 2
*Giải hệ phương trình:*

$$\begin{cases} x^3 + y^3 = 1 \\ x^2y + 2xy^2 + y^3 = 2. \end{cases}$$

**Lời giải.** Từ hệ PT $\Rightarrow x^3 + y^3 = \dfrac{x^2y + 2xy^2 + y^3}{2}$

$$\Leftrightarrow 2x^3 + y^3 - x^2y - 2xy^2 = 0 \Leftrightarrow (x^2 - y^2)(2x - y) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 = y^2 \\ y = 2x \end{array}\right. \Leftrightarrow \left[\begin{array}{l} y = \pm x \\ y = 2x. \end{array}\right.$$

- $y = -x$ thì hệ PT vô nghiệm.
- $y = x$ hệ PT có nghiệm duy nhất là $\left(\dfrac{1}{\sqrt[3]{2}}; \dfrac{1}{\sqrt[3]{2}}\right)$.
- $y = 2x$ hệ PT có nghiệm duy nhất là $\left(\dfrac{1}{\sqrt[3]{9}}; \dfrac{2}{\sqrt[3]{9}}\right)$.

### Thí dụ 3
*Giải hệ PT:*

$$\begin{cases} y^3 + y^2x + 3x - 6y = 0 \\ x^2 + xy = 3. \end{cases}$$

**Lời giải.** Từ hệ PT suy ra ta có:

$$y^3 + y^2x + x(x^2 + xy) - 2y(x^2 + xy) = 0$$

$$\Leftrightarrow x^3 + y^3 - x^2y - xy^2 = 0 \Leftrightarrow (x^2 - y^2)(x - y) = 0 \Leftrightarrow \left[\begin{array}{l} y = x \\ y = -x. \end{array}\right.$$

- $y = x$ thì hệ PT trên có hai nghiệm là: $\left(\sqrt{\dfrac{3}{2}}; \sqrt{\dfrac{3}{2}}\right)$ và $\left(-\sqrt{\dfrac{3}{2}}; -\sqrt{\dfrac{3}{2}}\right)$.
- $y = -x$ thì hệ PT trên vô nghiệm.

### Thí dụ 4
*Giải hệ phương trình:*

$$\begin{cases} x^2 + y^2 = 1 \\ x^3 + y^3 = 1. \end{cases}$$

**Lời giải.** Từ hệ PT $\Rightarrow (x^2 + y^2)^3 = (x^3 + y^3)^2$

$$\Leftrightarrow x^6 + y^6 + 3x^2y^2(x^2 + y^2) = x^6 + y^6 + 2x^3y^3$$

$$\Leftrightarrow 3x^2y^2(x^2 + y^2) = 2x^3y^3 \Leftrightarrow \left[\begin{array}{l} x^2y^2 = 0 \\ 3x^2 + 3y^2 - 2xy = 0. \end{array}\right.$$

- TH1: $x^2y^2 = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \Rightarrow y = 1 \\ y = 0 \Rightarrow x = 1. \end{array}\right.$
- TH2: $3x^2 + 3y^2 - 2xy = 0 \Leftrightarrow (x - y)^2 + 2x^2 + 2y^2 = 0 \Leftrightarrow x = y = 0$ thì hệ PT trên vô nghiệm.

Vậy hệ đã cho có 2 nghiệm $(1; 0)$ và $(0; 1)$.

## Bài tập tương tự

Giải các hệ phương trình sau:

1. $\begin{cases} x^3 + 2xy^2 + 12y = 0 \\ 8y^2 + x^2 = 12. \end{cases}$
2. $\begin{cases} x^3 + y^3 = 9 \\ xy^2 + 2x^2y + x^3 = 18. \end{cases}$
3. $\begin{cases} 8x^3y^3 + 27 = 18y^3 \\ 4x^2y + 6x = y^2. \end{cases}$
4. $\begin{cases} x^3 + y^3 = 1 \\ x^4 + y^4 = 1. \end{cases}$
5. $\begin{cases} y^2 + x^2 = 4 \\ x^3 + y^3 = 8. \end{cases}$
