---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 31 & Bài dịch số 27"
slug: 08-tieng-anh-qua-cac-bai-toan-bai-so-31
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 490
month: "04"
year: 2018
magazine_pages: "32"
pages: "32"
lang: vi
permalink: /thtt/490/08-tieng-anh-qua-cac-bai-toan-bai-so-31/
---

## BÀI SỐ 31

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi)*

**Problem.** Suppose $f: \mathbb{R} \to \mathbb{R}$ is a continuous function satisfying $f(x + y) = f(x) + f(y), \forall x, y \in \mathbb{R}$. Show that $f(x) = a\cdot x$ for some constant $a$.

**Solution.** We have $f(2) = f(1) + f(1) = f(1) \times 2$, and then $f(3) = f(2) + f(1) = f(1) \times 3, \dots$ Therefore we have $f(n) = a \cdot n$ for any positive integers $n$ ($a = f(1)$).

We also have $f(0) = f(0 + 0) = 2f(0)$, thus $f(0) = 0$. This fact together with the equality $f[n + (-n)] = f(n) + f(-n)$ imply that $f(n) = a \cdot n$ for any integers $n$.

Since $f(1) = f\left(\dfrac{1}{2} + \dfrac{1}{2}\right) = 2f\left(\dfrac{1}{2}\right)$, we get $f\left(\dfrac{1}{2}\right) = f(1)\cdot\left(\dfrac{1}{2}\right) = a\cdot\left(\dfrac{1}{2}\right)$. Similarly, we have $f\left(\dfrac{1}{n}\right) = a\cdot\left(\dfrac{1}{n}\right)$ for any non-zero integer $n$. And we can show $f\left(\dfrac{m}{n}\right) = a\cdot\left(\dfrac{m}{n}\right)$ for any integer $m, n$ ($n$ is non-zero). Hence $f(r) = a\cdot r$ for any rational number $r$.

Consider the function $g(x) = f(x) - ax$. It is continuous and it is zero at all rational points. Using the definition of continuity and the fact that any irrational number can be the limit of some rational sequence, we have $g(x) = 0$ everywhere. In other words, $f(x) = a\cdot x$ for all $x$ ($a = f(1)$).

### TỪ VỰNG
- **continuous**: liên tục
- **rational**: hữu tỉ
- **irrational**: vô tỉ

## BÀI DỊCH SỐ 27

*Hồ Hải (Hà Nội)*

**Bài toán.** Tìm số hạng tổng quát của dãy số $(x_n)$ có các số hạng thỏa mãn:
$$\begin{cases} x_0 = 1;\; x_1 = 4 \\ x_{n+2} = 3x_{n+1} - 2x_n,\; \forall n \ge 0. \end{cases}$$

**Lời giải.** Ta thấy $x_{n+2} - x_{n+1} = 2x_{n+1} - 2x_n = 2(x_{n+1} - x_n), \forall n \ge 0$. Do đó nếu đặt $y_n = x_n - x_{n-1}, \forall n \ge 1$ thì dãy số $(y_n)$ là một cấp số nhân với số hạng đầu $y_1 = x_1 - x_0 = 3$ và công bội $r = 2$. Từ đó, ta có:
$$x_n = (x_n - x_{n-1}) + (x_{n-1} - x_{n-2}) + \dots + (x_1 - x_0) + x_0 = 3(2^{n-1} + 2^{n-2} + \dots + 1) + 1 = 3\cdot\frac{2^n - 1}{2 - 1} + 1 = 3\cdot 2^n - 2.$$
