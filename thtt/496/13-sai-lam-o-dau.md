---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp số 492 & Bài mới kỳ này)"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KHHVI & Nguyễn Xuân Bình"
issue: 496
month: 10
year: 2018
magazine_pages: "47"
lang: vi
permalink: /thtt/496/13-sai-lam-o-dau/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Bài toán số 492 (tháng 6 năm 2018)

**Phân tích.** Bạn học sinh đó đã giải xác định phần thực, phần ảo sai. Cụ thể ta luôn có

$$a + bi = c + di \Leftrightarrow \begin{cases} a = c \\ b = d \end{cases}$$

với $a, b, c, d$ là số thực.

Trong lời giải của bạn học sinh thì vì $z$ là số phức nên $z^3 - 3z^2 + 5z,\; z^2 - 3z + 5$ là các số phức (có thể không là các số thực) nên không áp dụng được kết quả trên. Do đó lời giải là không đúng (dẫn đến thiếu nghiệm).

**Lời giải đúng.** Biến đổi phương trình:

$$\begin{aligned}
z^3 - (3 + i)z^2 + (5 + 3i)z - 5i &= 0 \\
\Leftrightarrow z^3 - 3z^2 + 5z - i(z^2 - 3z + 5) &= 0 \\
\Leftrightarrow (z - i)(z^2 - 3z + 5) &= 0 \Leftrightarrow \left[\begin{aligned} z &= i \\ z &= \frac{3 \pm i\sqrt{11}}{2}. \end{aligned}\right.
\end{aligned}$$

Vậy phương trình đã cho có ba nghiệm:

$$z_1 = i, \qquad z_{2,3} = \frac{3}{2} \pm \frac{\sqrt{11}}{2}i.$$

*KHHVI*

---

## Sai ở đâu? Sửa cho đúng!

Trong tiết học hình ở lớp 11A, thầy giáo ra đề toán:

> **Bài toán:** Cho tứ diện $ABCD$ có $CD = \sqrt{2}$; $AC = AD = BC = BD = 1$. Hãy xác định độ dài cạnh $AB$ để diện tích toàn phần của tứ diện $ABCD$ đạt giá trị lớn nhất.

Một bạn đã giải bài này như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-13-tu-dien.svg' | relative_url }}" alt="Sai lầm ở đâu?: Tứ diện ABCD có CD = căn 2 và AC = AD = BC = BD = 1">
  <figcaption>Hình minh họa tứ diện ABCD</figcaption>
</figure>

*Lời giải.* Các tam giác $ACD$ và $BCD$ có diện tích không đổi nên diện tích toàn phần của tứ diện $ABCD$ lớn nhất khi $S_{ABC} + S_{ABD}$ lớn nhất. Đặt $AB = 2x$ ($0 < x < 1$). Gọi $K$ là trung điểm của $AB$. Ta có $\triangle ABC$ cân tại $C$ nên $CK$ cũng là đường cao. Do đó:

$$CK^2 = AC^2 - AK^2 = 1 - x^2.$$

Vì vậy:

$$S_{ABC} + S_{ABD} = \frac{1}{2}AB \cdot CK \cdot 2 = 2x\sqrt{1 - x^2} \le x^2 + (1 - x^2) = 1$$

*(trong bản gốc in $S_{ABC} = \dfrac{1}{2}AB \cdot CK = x\sqrt{1 - x^2} \le \dfrac{x^2 + (1 - x^2)}{2} = \dfrac{1}{2}$)*.

Dấu "$=$" xảy ra khi và chỉ khi $x = \dfrac{\sqrt{2}}{2}$ (thỏa mãn điều kiện $0 < x < 1$). Vậy diện tích toàn phần của tứ diện $ABCD$ đạt giá trị lớn nhất khi $x = \dfrac{\sqrt{2}}{2}$.

**Theo bạn lời giải trên đúng chưa? Nếu chưa thì lời giải của bạn thế nào?**

*Nguyễn Xuân Bình*
