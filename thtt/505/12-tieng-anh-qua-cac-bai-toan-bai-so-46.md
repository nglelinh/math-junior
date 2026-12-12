---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 46 & Bài dịch số 43"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-46
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 505
month: "07"
year: 2019
magazine_pages: "43"
pages: [45]
lang: vi
permalink: /thtt/505/12-tieng-anh-qua-cac-bai-toan-bai-so-46/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-tieng-anh.webp' | relative_url }}" alt="Mục Tiếng Anh qua các bài toán">
</figure>

## Bài số 46

*(Translated by Nguyen Phu Hoang Lan — College of Science, Vietnam National University, Hanoi)*

**Problem.** A function $f: X \to Y$ is called *one-to-one* if $f(x_1) = f(x_2)$ implies that $x_1 = x_2$. A function $f: X \to Y$ is called *onto* if $\forall y_0 \in Y, \exists x_0 \in X: f(x_0) = y_0$. Show that in the special case when $X = Y$ is a finite set, then a function $f: X \to X$ is one-to-one if and only if it is onto.

**Solution.** We can assume that $X = \{1, 2, \dots, n\}$ for some positive integer $n$.
First, suppose that the function $f: X \to X$ is one-to-one. By definition, the set $Z = \{f(1), f(2), \dots, f(n)\}$ is a set of $n$ different elements. But $Z$ is a subset of $X$ which is also a set of $n$ different elements. Therefore $Z = X$ and hence we can conclude directly that the function $f: X \to X$ is onto.

Now, suppose that the function $f: X \to X$ is onto. Then it is easy to see that we have $X = Z$ where $Z = \{f(1), f(2), \dots, f(n)\}$. But then $Z = \{f(1), f(2), \dots, f(n)\}$ is a set of $n$ different elements. Thus the function $f: X \to X$ is one-to-one.

**Từ vựng:**
- *one-to-one*: một–một (đơn ánh)
- *onto*: toàn ánh

## Bài dịch số 43

*(Hồ Hải — Hà Nội)*

**Bài toán.** Cho hình hộp (xiên) $ABCD.A'B'C'D'$ với $ABCD, A'B'C'D'$ là hình chữ nhật, $AB = a, AD = a\sqrt{3}$. Hình chiếu vuông góc của $A'$ trên mặt phẳng $(ABCD)$ là điểm $O$, giao điểm của $AC$ và $BD$. Tính khoảng cách từ $B'$ đến mặt phẳng $(A'BD)$.

**Lời giải.** Ta có thể tính khoảng cách từ $B'$ đến mặt phẳng $(A'BD)$ thông qua thể tích khối chóp $B'.A'BD$ và diện tích của tam giác $A'BD$. Vì khoảng cách này không phụ thuộc vào khoảng cách từ điểm $A'$ đến mặt phẳng $(ABCD)$, do đó ta có thể giả sử khoảng cách thứ hai bằng $a$. Ta có

$$V_{B'.A'BD} = \frac{1}{6}V_{\text{hình hộp}} = \frac{1}{6}a \cdot a\sqrt{3} \cdot a = \frac{a^3\sqrt{3}}{6} \quad \text{và} \quad S_{A'BD} = \frac{1}{2}A'O \cdot BD = \frac{1}{2}a \cdot 2a = a^2.$$

Từ đó: $d(B'; (A'BD)) = \dfrac{3V_{B'.A'BD}}{S_{A'BD}} = \dfrac{3a^3\sqrt{3}}{6} : a^2 = \dfrac{a\sqrt{3}}{2}$.

*Lưu ý:* Bài toán này được sưu tầm từ một đề kiểm tra toán của tỉnh Nam Định.
