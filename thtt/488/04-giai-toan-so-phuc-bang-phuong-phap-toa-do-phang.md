---
layout: thtt_article
title: "Giải toán số phức bằng phương pháp tọa độ phẳng"
slug: 04-giai-toan-so-phuc-bang-phuong-phap-toa-do-phang
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Huỳnh Văn Minh (GV PTDTNT Sa Thầy, Kon Tum)"
issue: 488
month: "02"
year: 2018
magazine_pages: "9–13"
pages: "9–13"
lang: vi
permalink: /thtt/488/04-giai-toan-so-phuc-bang-phuong-phap-toa-do-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

## I. MỞ ĐẦU

Mỗi số phức $z = a + bi$ ($a, b \in \mathbb{R}$) được biểu diễn bởi điểm $M(a; b)$ trong mặt phẳng tọa độ $(Oxy)$ và ngược lại. Khi diễn đạt bài toán số phức bằng ngôn ngữ tọa độ phẳng, ta có thể giải nhanh và trực quan bằng hình học giải tích.

## II. NỘI DUNG

**Thí dụ 1.** *Trong các số phức $z$ thỏa mãn $|z - 6 - 13i| = |z + 4 - 5i|$, tìm số phức $z$ có môđun nhỏ nhất.*
*Lời giải.* $M(x; y)$ biểu diễn $z$, $A(6; 13)$, $B(-4; 5)$. Ta có $MA = MB \Rightarrow M$ thuộc trung trực $\Delta: \begin{cases} x = 1 + 4t \\ y = 9 - 5t \end{cases}$ của $AB$. $OM$ nhỏ nhất $\Leftrightarrow OM \perp \Delta \Leftrightarrow \overrightarrow{OM}\cdot\vec{u}_\Delta = 0 \Leftrightarrow 41m - 41 = 0 \Leftrightarrow m = 1 \Rightarrow M(5; 4)$, tức $z = 5 + 4i$.

**Thí dụ 2.** *Trong các số phức $z$ thỏa mãn $|z - 10 - 8i| = \sqrt{41}$, tìm số phức $z$ có môđun nhỏ nhất.*
*Lời giải.* $M$ thuộc đường tròn $(I; \sqrt{41})$ với $I(10; 8)$. $OM$ nhỏ nhất khi $M = OI \cap (I; \sqrt{41})$ và $\overrightarrow{IM} \uparrow\uparrow \overrightarrow{IO}$. Thay $OI: x = 10t, y = 8t$ vào phương trình đường tròn được $t = \dfrac{1}{2}$ hoặc $t = \dfrac{3}{2}$, chọn $M_1(5; 4) \Rightarrow z = 5 + 4i$.

**Thí dụ 3.** *Trong các số phức $z$ thỏa mãn $|z + 5 + 2i| = 5$, tìm $z$ sao cho $|z - 4 - 10i|$ lớn nhất.*
*Lời giải.* $M \in (I; 5)$ với $I(-5; -2)$, $C(4; 10)$. $MC$ lớn nhất khi $M = CI \cap (I; 5)$ và $\overrightarrow{IM} \uparrow\downarrow \overrightarrow{IC}$. Giải giao điểm với $CI: x = -5 + 3t, y = -2 + 4t$ được $t = \pm 1$, chọn $M_2(-8; -6) \Rightarrow z = -8 - 6i$.

**Thí dụ 4.** *Trong các số phức $z$ thỏa mãn $|z - 1 + 6i| = |z + 5 - 4i|$, tìm $z$ sao cho $|z - 6 + 3i|$ nhỏ nhất.*
*Lời giải.* $M$ thuộc trung trực $\Delta: \begin{cases} x = -2 + 5t \\ y = -1 + 3t \end{cases}$ của $AB$ với $A(1; -6), B(-5; 4)$, và $C(6; -3)$. $MC$ nhỏ nhất $\Leftrightarrow CM \perp \Delta \Leftrightarrow 34m - 34 = 0 \Rightarrow m = 1 \Rightarrow M(3; 2) \Rightarrow z = 3 + 2i$.

**Thí dụ 5.** *Trong các số phức $z$ thỏa mãn $|z - 9 - 10i| = |z + 1 - 4i|$, tìm giá trị nhỏ nhất của $|z - 2 + i|$.*
*Lời giải.* Trung trực $\Delta$ của $A(9; 10), B(-1; 4)$ có phương trình $5x + 3y - 41 = 0$. Với $C(2; -1)$, $\min|z - 2 + i| = d(C, \Delta) = \dfrac{|5\cdot 2 + 3(-1) - 41|}{\sqrt{5^2 + 3^2}} = \sqrt{34}$.

**Thí dụ 6.** *Trong các số phức $z$ thỏa mãn $|z - 5 - 10i| = |z - 11|$, tìm $z$ để $|z - 6 + 3i| + |z + 10 - i|$ nhỏ nhất.*
*Lời giải.* $M \in \Delta: 3x - 5y + 1 = 0$ (trung trực $A(5; 10), B(11; 0)$). Đặt $C(6; -3), D(-10; 1)$; vì $f(C) = 34$ và $f(D) = -34$ trái dấu nên $C, D$ khác phía với $\Delta$. $MC + MD$ nhỏ nhất tại $M = CD \cap \Delta = (-2; -1) \Rightarrow z = -2 - i$.

**Thí dụ 7.** *Tìm số phức $z$ thỏa mãn $\begin{cases} |z - 14 - 7i| = |z - 8 + 7i| \\ |z + 16i| = |z - 10 + 12i|. \end{cases}$*
*Lời giải.* $M$ là giao điểm hai trung trực $a: 3x + 7y - 33 = 0$ và $b: 5x + 2y + 3 = 0$, được $M(-3; 6) \Rightarrow z = -3 + 6i$.

**Thí dụ 8.** *Tìm số phức $z$ thỏa mãn $\begin{cases} |z - 13 - 6i| = |z - 3 - 12i| \\ |z - 7 + 4i| = \sqrt{34}. \end{cases}$*
*Lời giải.* Giao của trung trực $a: x = 8 + 3t, y = 9 + 5t$ với đường tròn $(x - 7)^2 + (y + 4)^2 = 34$ cho $34t^2 + 136t + 136 = 0 \Leftrightarrow t = -2 \Rightarrow M(2; -1) \Rightarrow z = 2 - i$.

**Thí dụ 9.** *Tìm số phức $z$ thỏa mãn $\begin{cases} |z - 14 + 5i| = |z - 10 - 5i| \\ |z - 2 + 4i| = \sqrt{29}. \end{cases}$*
*Lời giải.* Giao của $a: x = 12 + 5t, y = 2t$ với $(x - 2)^2 + (y + 4)^2 = 29$ cho $29t^2 + 116t + 87 = 0 \Leftrightarrow t \in \{-1; -3\} \Rightarrow z_1 = 7 - 2i, z_2 = -3 - 6i$.

**Thí dụ 10.** *Tìm số phức $z$ thỏa mãn $|z - 2 + 4i| = |z - 12| = \sqrt{58}$.*
*Lời giải.* Giao của trung trực $a: x = 7 + 2t, y = -2 - 5t$ với $(x - 12)^2 + y^2 = 58$ cho $29t^2 = 29 \Leftrightarrow t = \pm 1 \Rightarrow z_1 = 9 - 7i, z_2 = 5 + 3i$.

**Thí dụ 11.** *Cho $|z - 8 - i| = \sqrt{34}$. Tìm $z$ để $|z + 7 - 10i|$ đạt giá trị nhỏ nhất (a) và lớn nhất (b).*
*Lời giải.* $M$ là giao của $AB$ ($A(8; 1), B(-7; 10)$): $x = 8 + 5t, y = 1 - 3t$ với $(x - 8)^2 + (y - 1)^2 = 34 \Rightarrow t = \pm 1$. a) $M(3; 4) \Rightarrow z = 3 + 4i$; b) $M(13; -2) \Rightarrow z = 13 - 2i$.

**Thí dụ 12.** *Cho $|z - 5 + 6i| = |z - 15|$. Tìm $z$ để $P = |z - 2 + i| + |z + 6 - i|$ nhỏ nhất.*
*Lời giải.* $M \in \Delta: 5x + 3y - 41 = 0$. Hai điểm $C(2; -1), D(-6; 1)$ cùng phía với $\Delta$ ($f(C) = -34, f(D) = -68$). Lấy $C'(12; 5)$ đối xứng $C$ qua $\Delta$, giao $DC' \cap \Delta$ cho $M\left(6; \dfrac{11}{3}\right) \Rightarrow z = 6 + \dfrac{11}{3}i$.

**Thí dụ 13.** *Cho $|z - 9 + 7i| = \sqrt{29}$. Đặt $M = \max|z - 5 - 3i|$, $m = \min|z - 5 - 3i|$. Tính $M + m$.*
*Lời giải.* Đường tròn $(I; \sqrt{29})$ với $I(9; -7)$ và $B(5; 3)$; giao $IB$ với đường tròn cho $K(7; -2)$ và $K(11; -12)$, suy ra $m = \sqrt{29}$, $M + m = 2m + 2R = 4\sqrt{29}$.

**Thí dụ 14.** *Tìm số phức $z$ có môđun $\dfrac{\sqrt{10}}{2}$ thỏa mãn $|z + \sqrt{3}| + |z - \sqrt{3}| = 4$.*
*Lời giải.* Hệ $\begin{cases} \dfrac{x^2}{4} + \dfrac{y^2}{1} = 1 \\ x^2 + y^2 = \dfrac{5}{2} \end{cases} \Rightarrow x = \pm\sqrt{2}, y = \pm\dfrac{1}{\sqrt{2}}$. Có $4$ số phức: $z = \pm\sqrt{2} \pm \dfrac{i}{\sqrt{2}}$.

**Thí dụ 15.** *Tìm số phức $z$ có môđun $\sqrt{5}$ thỏa mãn $|z + i\sqrt{5}| + |z - i\sqrt{5}| = 6$.*
*Lời giải.* Hệ $\begin{cases} \dfrac{x^2}{4} + \dfrac{y^2}{9} = 1 \\ x^2 + y^2 = 5 \end{cases} \Rightarrow x = \pm\dfrac{4}{\sqrt{5}}, y = \pm\dfrac{3}{\sqrt{5}}$. Có $4$ số phức: $z = \pm\dfrac{4}{\sqrt{5}} \pm \dfrac{3i}{\sqrt{5}}$.
