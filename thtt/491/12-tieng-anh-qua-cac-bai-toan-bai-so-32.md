---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 32 & Bài dịch số 29"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-32
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (ĐHKHTN – ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 491
month: "05"
year: 2018
magazine_pages: "42"
pages: [44]
lang: vi
permalink: /thtt/491/12-tieng-anh-qua-cac-bai-toan-bai-so-32/
---

## Bài số 32

**Problem.** Given a right cone with the height $2$ and the radius of the base $1$. A right circular cylinder is inscribed in the cone. When does the cylinder have maximal volume?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-35-tieng-anh-bai32.svg' | relative_url }}" alt="Hình trụ nội tiếp hình nón và mặt cắt tam giác ABC">
</figure>

**Solution.** Let the height of the cylinder be $h$. Then the radius of the base of the cylinder will be $r = 1 - \dfrac{h}{2}$ (using Thales's theorem, see picture). Hence the volume of the cylinder is

$$V(h) = h \cdot S_{\text{base}} = h \cdot \pi\left(1 - \frac{h}{2}\right)^2.$$

Since $h + \left(1 - \dfrac{h}{2}\right) + \left(1 - \dfrac{h}{2}\right) = 2 = \text{const}$, we see that $V(h)$ obtains its maximal value when $h = 1 - \dfrac{h}{2}$ or $h = \dfrac{2}{3}$ (using Cauchy's equality).

**Remark.** We can use derivative test to find the (local) maximal point of the function $V(h) = h \cdot \pi\left(1 - \dfrac{h}{2}\right)^2$.

### Từ vựng
- *Right circular cone:* khối nón đứng, đáy là hình tròn
- *Right circular cylinder:* khối trụ đứng, đáy là hình tròn
- *Inscribe:* nội tiếp
- *Volume:* thể tích
- *Derivative:* đạo hàm
- *Local maximal point:* cực đại địa phương

*Translated by Nguyễn Phú Hoàng Lân (College of Science – Vietnam National University, Hanoi).*

## Bài dịch số 29

**Bài toán.** Tìm biểu thức tọa độ của phép biến hình $\begin{cases} x' = ax + by + c \\ y' = dx + ey + f \end{cases}$ biến tam giác $ABC$ thành tam giác $A'B'C'$ với $A(1; 2)$, $B(2; 2)$, $C(1; 4)$, $A'(4; 3)$, $B'(6; 3)$, $C'(4; 7)$.

**Lời giải.** Ta có thể sử dụng phép vị tự tâm $M$, tỉ số $2$ (với $M = AA' \cap BB'$) biến $\triangle ABC$ thành $\triangle A'B'C'$. Để dễ tìm biểu thức tọa độ, ta kết hợp phép vị tự tâm $O(0; 0)$, tỉ số $2$ biến $\triangle ABC$ thành $\triangle A''B''C''$ với $A''(2; 4), B''(4; 4), C''(2; 8)$ (biểu thức $x' = 2x, y' = 2y$), sau đó tịnh tiến theo vectơ $\overrightarrow{B''B'} = (2; -1)$ (biểu thức $x' = x + 2, y' = y - 1$). Do đó biểu thức tọa độ của phép biến hình biến $\triangle ABC$ thành $\triangle A'B'C'$ là:

$$\begin{cases} x' = 2x + 2 \\ y' = 2y - 1. \end{cases}$$

*(Hồ Hải — Tuyên dương các bạn có bài dịch tốt từ Hưng Yên, Nghệ An, Bến Tre).*
