---
layout: thtt_article
title: "English through Math Problems and Solutions — Unit 8 (Problem Solving Corner)"
slug: "14-tieng-anh-qua-cac-bai-toan-unit-8"
section: "Tiếng Anh qua các bài toán và lời giải"
author: "Phạm Văn Thuận (Hanoi University of Science)"
issue: 369
month: "03"
year: 2008
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/369/14-tieng-anh-qua-cac-bai-toan-unit-8/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-english.webp' | relative_url }}" alt="English through Math Problems and Solutions">
</figure>

### UNIT 8 — PROBLEM SOLVING CORNER

**Problem.** A primitive Pythagorean triangle (PPT) is a right triangle whose sides have lengths which are integers with a greatest common divisor of $1$. Among all pairs of non-congruent PPTs which have congruent incircles with an integer radius, find a pair for which this radius is minimized.

**Solution.** It is known that a PPT has hypotenuse of length $m^2 + n^2$ and legs of length $2mn$ and $m^2 - n^2$, where $m$ and $n$ are integers of different parity with $\gcd(m, n) = 1$. Let $ABC$ be a PPT, and let $r$ be its inradius.

Let $p = \dfrac{1}{2}(a + b + c)$, the semi-perimeter of triangle $ABC$. On the other hand, the area of triangle $ABC$ is $\dfrac{1}{2}(2mn)(m^2 - n^2)$; beside, the area is also $pr$. Thus

$$r = \frac{mn(m^2 - n^2)}{p} = \frac{mn(m^2 - n^2)}{\dfrac{1}{2}(2mn + m^2 - n^2 + m^2 + n^2)} = \frac{mn(m^2 - n^2)}{mn + m^2} = n(m - n).$$

Searching for pair of PPTs with minimal $r$, we find that:
1. If $r = 1$, then $n(m - n) = 1$, which implies that $n = 1$, and $m = 2$. Therefore we have only one PPT when $r = 1$.
2. If $r = 2$, then $n(m - n) = 2$, which implies that $(m, n) = (3, 1)$ or $(m, n) = (3, 2)$. Since $1$ and $3$ have the same parity, we again have only one PPT when $r = 2$.
3. If $r = 3$, then $n(m - n) = 3$, which implies that $(m, n) = (4, 1)$ or $(m, n) = (4, 2)$ *(lưu ý: $4$ và $2$ không nguyên tố cùng nhau; với $r = 3$ ta còn $(m, n) = (4, 3)$ và $(m, n) = (4, 1)$ đều khác tính chẵn lẻ và $\gcd = 1$, cho hai tam giác $(8, 15, 17)$ và $(7, 24, 25)$)*. This leads to the required pair of PPTs.

Therefore, the pair of PPTs having congruent incircles with minimal integer radius are the triangle with side lengths $8, 15, 17$ and the triangle with side lengths $7, 24, 25$.

### New words

- **PPT** = tam giác Pythagore nguyên thủy
- **parity** = tính chẵn lẻ
- **greatest common divisor (gcd)** = ước chung lớn nhất
- **congruent** = bằng nhau
- **hypotenuse** = cạnh huyền
