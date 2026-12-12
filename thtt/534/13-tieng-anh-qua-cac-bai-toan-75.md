---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 75, Bài dịch số 72 & Problems in this issue)"
slug: tieng-anh-qua-cac-bai-toan-75
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
issue: 534
month: 12
year: 2021
magazine_pages: "22, 44–45"
pages: "22, 44–45"
lang: vi
permalink: /thtt/534/tieng-anh-qua-cac-bai-toan-75/
---

## Bài số 75

**PROBLEM.** *Show that for any natural number $n$, the product $P = n(n + 1)(2n + 1)$ is divisible by $6$.*

**Solution.** We will show that $P$ is divisible by $2$ and $3$, and hence it is divisible by $6$.

Either $n$ or $n + 1$ must be even. Thus $P$ is divisible by $2$.

If $n$ is divisible by $3$ then so is $P$.

If $n = 3m + 1$, for some natural number $m$, then $n + 2$ is divisible by $3$. And so is $2n + 1$ since $2n + 1 = 2(n + 2) - 3$. Therefore, $P$ is a multiple of $3$.

If $n = 3m + 2$, for some natural number $m$, then $n + 1$ is divisible by $3$. Therefore, $P$ is a multiple of $3$.

Thus $P$ is divisible by $2$ and $3$ and we are done.

### Từ vựng

- *divisible*: chia hết cho
- *so is*: cũng thế
- *multiple*: bội

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 72

**Bài toán.** *Chứng minh bằng quy nạp rằng:*

$$1^2 - 2^2 + 3^2 - 4^2 + \dots + (-1)^{n+1} n^2 = (-1)^{n+1}\frac{n(n + 1)}{2} \quad (1).$$

**Lời giải.** Với $n = 1$ rõ ràng $(1)$ đúng. Cả hai vế đều bằng $1$. Giả sử rằng $(1)$ đúng với $n = k$, tức là:

$$1^2 - 2^2 + 3^2 - 4^2 + \dots + (-1)^{k+1} k^2 = (-1)^{k+1}\frac{k(k + 1)}{2} \quad (2).$$

Ta cần chứng minh rằng $(1)$ đúng với $n = k + 1$. Xét

$$S = 1^2 - 2^2 + 3^2 - 4^2 + \dots + (-1)^{k+1} k^2 + (-1)^{k+2}(k + 1)^2.$$

Từ $(2)$ ta có

$$S = (-1)^{k+1}\frac{k(k + 1)}{2} + (-1)^{k+2}(k + 1)^2 = (-1)^{k+1}(k + 1)\left(\frac{k}{2} - (k + 1)\right)$$

$$= (-1)^{k+1}(k + 1)\left(\frac{-k - 2}{2}\right) = (-1)^{k+2}\frac{(k + 1)(k + 2)}{2}.$$

Chúng ta đã chỉ ra rằng $(1)$ đúng với $n = k + 1$. Theo nguyên lý quy nạp ta có điều cần chứng minh.

*Câu hỏi:* Bạn có thể tìm được cách chứng minh khác mà không sử dụng đến quy nạp không?

*Nhận xét.* Nhiều bạn từ Phú Thọ, Hưng Yên, Thừa Thiên Huế, Bình Định có bài dịch tốt gửi sớm về Tòa soạn. — *Hồ Hải (Hà Nội)*

## Problems in This Issue

### For Secondary School

**Problem T1/534 (For 6th grade).** Consider the number $A = 2021^{xy} + y^5 + 3y^4 + 4y + 12$, where $x$ and $y$ are non-negative integers. Find the minimum value, if exists, of the sum of all digits of $A$.

**Problem T2/534 (For 7th grade).** Given an equilateral triangle $ABC$. Let $M$ be the midpoint of $AB$. On the opposite ray of the ray $CM$, choose the point $D$ so that $CD = CA$ and on the ray $BC$, choose the point $E$ so that $EB$ is the angle bisector of $\widehat{AED}$. Find the measurement of $\widehat{AED}$.

**Problem T3/534.** Find the sum $S$ of all odd numbers which are less than $2022$, are not divisible by $5$ and are not divisible by $9$.

**Problem T4/534.** Given a triangle $ABC$ inscribed in a circle $(O)$. Let $D$ be the midpoint of the arc $BC$ which does not contain $A$, and $E$ the midpoint of the arc $AC$ which does not contain $B$. $ED$ intersects $AC, BC$ respectively at $F$ and $G$. The line which passes through $F$ and is perpendicular to $AD$ intersects the line passing through $G$ and perpendicular to $BE$ at $H$. Let $O', O''$ respectively be the circumcenters of the triangles $AFE$ and $BGD$. Show that $HO \parallel O'O''$.

**Problem T5/534.** Given positive numbers $a, b, c$ satisfying $a^2 + b^2 + c^2 = 12$. Find the minimum value of the expression $P = \dfrac{1}{4 - a} + \dfrac{1}{4 - b} + \dfrac{1}{4 - c}$.

### For High School

**Problem T6/534.** Solve the equation $\sqrt{1 - 2x} + \sqrt{x^2 - 3x + 1} + \sqrt{7x^2 - 5x + 1} = x^2 - 5x + 3$.

**Problem T7/534.** Given $a_k, b_k > 0, \; k = \overline{1, n}, \; n \in \mathbb{N}, \; n \ge 2$. Prove that

$$\frac{1}{\dfrac{1}{\displaystyle\sum_{k=1}^n a_k} + \dfrac{1}{\displaystyle\sum_{k=1}^n b_k}} \ge \sum_{k=1}^n \frac{1}{\dfrac{1}{a_k} + \dfrac{1}{b_k}}.$$

**Problem T8/534.** Given a triangle $ABC$ with the centroid $G$. The lines $AG, BG, CG$ intersect the circumcircle of $ABC$ at $A_1, B_1, C_1$. Show that:
a) $AB_1 \cdot AC_1 \cdot BC_1 \cdot BA_1 \cdot CA_1 \cdot CB_1 \le 4R^4 r^2$;
b) $BA_1 \cdot CA_1 + CB_1 \cdot AB_1 + AC_1 \cdot BC_1 \le 2R(2R - r)$
(where $R, r$ respectively are the circumradius and inradius of the triangle $ABC$).

**Problem T9/534.** Suppose that $a, b, c$ are the lengths of $3$ sides of a triangle and $p$ is the triangle's half perimeter. Show that

$$\frac{\sqrt{bc}}{p - a} + \frac{\sqrt{ca}}{p - b} + \frac{\sqrt{ab}}{p - c} \ge 6.$$

### Towards Mathematical Olympiad

**Problem T10/534.** Find all non-negative integers $a, b, c$ satisfying $a^2 + 1, b^2 + 2$ are prime numbers, $c$ is not divisible by $5$, and $(a^2 + 1)(b^2 + 2) = c^2 + 9$.

**Problem T11/534.** Given an even positive integer $n$ and a prime number $p > n^n$. Show that the polynomial $Q(x) = (x - 1)(x - 2)\dots(x - n) + p$ cannot be presented as a product of two non-constant polynomials with integral coefficients.

**Problem T12/534.** Given an oblique triangle $ABC$ and $(O)$ is its circumcircle. $AD, BE, CF$ are the altitudes. $A_b, A_c$ respectively are the points of reflection of $B, C$ on $F, E$. $A_a$ is the intersection between $EF$ and $A_b A_c$. The points $B_b, C_c$ are determined similarly. Show that $AA_a, BB_b, CC_c$ are concurrent at a point on $(O)$.

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*
