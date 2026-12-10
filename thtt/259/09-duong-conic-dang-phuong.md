---
layout: thtt_article
title: "Đường cônic đẳng phương của hai đường cônic"
slug: "09-duong-conic-dang-phuong"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đạo Phương (GV trường PTTH Hà Nội – Amsterdam)"
issue: 259
month: 1
year: 1999
magazine_pages: "19–20"
lang: vi
permalink: /thtt/259/09-duong-conic-dang-phuong/
---

Trong tạp chí THTT số 248 (2/1998) đã trình bày về phương tích của một điểm đối với một đường cônic. Bài báo này tiếp tục nghiên cứu vấn đề: *Tập hợp các điểm có cùng phương tích đối với hai đường cônic là đường gì?*

## I. Đường cônic đẳng phương của hai đường cônic

### 1) Phương tích của điểm $M(x_0, y_0)$ đối với đường cônic

Trên mặt phẳng tọa độ trực chuẩn $Oxy$, phương tích của điểm $M(x_0, y_0)$ đối với đường cônic tổng quát $\Gamma(x, y): Ax^2 + 2Bxy + Cy^2 + 2Dx + 2Ey + F = 0$ là:

$$\mathbf{P}_{M/\Gamma(x, y)} = Ax_0^2 + 2Bx_0 y_0 + Cy_0^2 + 2Dx_0 + 2Ey_0 + F.$$

### 2) Đường cônic đẳng phương của hai đường cônic

Cho hai đường cônic:

$$\Gamma_1: A_1 x^2 + 2B_1 xy + C_1 y^2 + 2D_1 x + 2E_1 y + F_1 = 0,$$

$$\Gamma_2: A_2 x^2 + 2B_2 xy + C_2 y^2 + 2D_2 x + 2E_2 y + F_2 = 0.$$

Tập hợp các điểm $M(x_0, y_0)$ có cùng phương tích đối với $\Gamma_1$ và $\Gamma_2$, nghĩa là $\mathbf{P}_{M/\Gamma_1} = \mathbf{P}_{M/\Gamma_2} \iff \Gamma_1(x_0, y_0) - \Gamma_2(x_0, y_0) = 0$, là đường cônic có phương trình:

$$A_3 x^2 + 2B_3 xy + C_3 y^2 + 2D_3 x + 2E_3 y + F_3 = 0 \quad (\Gamma_3),$$

với $A_3 = A_1 - A_2$, $B_3 = B_1 - B_2$, $C_3 = C_1 - C_2$, $D_3 = D_1 - D_2$, $E_3 = E_1 - E_2$, $F_3 = F_1 - F_2$. Đường $(\Gamma_3)$ được gọi là **đường cônic đẳng phương** của $\Gamma_1$ và $\Gamma_2$, và có thể là elip, hypebol, parabol, đường tròn, một điểm, một cặp đường thẳng trùng nhau, song song, cắt nhau, hoặc đường ảo.

## II. Một số thí dụ

**1.** Cho $\Gamma_1: x^2 - y = 0$ và $\Gamma_2: x^2 + x + 1 - y = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: x + 1 = 0$ *(một đường thẳng)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h1.svg' | relative_url }}" alt="Hình 1: Hai parabol và đường thẳng đẳng phương x+1=0">
  <figcaption>Hình 1: $\Gamma_1: x^2 - y = 0$, $\Gamma_2: x^2 + x + 1 - y = 0$, và đường thẳng đẳng phương $\Gamma_3: x + 1 = 0$</figcaption>
</figure>

**2.** Cho $\Gamma_1: x^2 + 4y^2 - 4 = 0$ và $\Gamma_2: x^2 + 4y^2 + 2x - 8y + 1 = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: 2x - 8y + 5 = 0$ *(một đường thẳng)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h2.svg' | relative_url }}" alt="Hình 2: Hai elip và đường thẳng đẳng phương 2x-8y+5=0">
  <figcaption>Hình 2: Hai elip $\Gamma_1, \Gamma_2$ và đường thẳng đẳng phương $\Gamma_3: 2x - 8y + 5 = 0$</figcaption>
</figure>

**3.** Cho $\Gamma_1: 5x^2 + 4xy + 2y^2 - 24x - 12y + 18 = 0$ và $\Gamma_2: 5x^2 + 4xy + 8y^2 - 24x - 24y = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: 6y^2 - 12y - 18 = 0 \iff y = -1$ hoặc $y = 3$ *(cặp đường thẳng song song)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h3.svg' | relative_url }}" alt="Hình 3: Cặp đường thẳng song song y=-1 và y=3">
  <figcaption>Hình 3: Cặp đường thẳng song song $\Gamma_3: y = -1$ và $y = 3$</figcaption>
</figure>

**4.** Cho $\Gamma_1: x^2 + 4y^2 - 3x + 8y = 0$ và $\Gamma_2: 4x^2 + y^2 + 8x - 3y = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: (x - y)(3x + 3y - 11) = 0$ *(cặp đường thẳng cắt nhau)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h4.svg' | relative_url }}" alt="Hình 4: Cặp đường thẳng cắt nhau y-x=0 và 3x+3y-11=0">
  <figcaption>Hình 4: Cặp đường thẳng cắt nhau $\Gamma_3: y - x = 0$ và $3x + 3y - 11 = 0$</figcaption>
</figure>

**5.** Cho $\Gamma_1: x^2 + 3y^2 - 2x = 0$ và $\Gamma_2: x^2 - y^2 + 2y = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: x^2 + y^2 - x + y = 0$ *(đường tròn tâm $I\left(\dfrac{1}{2}, -\dfrac{1}{2}\right)$, bán kính $R = \dfrac{\sqrt{2}}{2}$)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h5.svg' | relative_url }}" alt="Hình 5: Đường tròn đẳng phương tâm I(1/2,-1/2)">
  <figcaption>Hình 5: Đường tròn đẳng phương $\Gamma_3$ tâm $I(1/2, -1/2)$, $R = \sqrt{2}/2$</figcaption>
</figure>

**6.** Cho $\Gamma_1: x^2 + 4y^2 - 4 = 0$ và $\Gamma_2: -4x + y^2 = 0$.
Đường cônic đẳng phương của chúng là $\Gamma_3: x^2 + 4x + 3y^2 - 4 = 0$ hay:

$$\frac{(x + 2)^2}{(2\sqrt{2})^2} + \frac{y^2}{\left(\frac{2\sqrt{6}}{3}\right)^2} = 1.$$

Vậy $\Gamma_3$ là một đường elip.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-conic-h6.svg' | relative_url }}" alt="Hình 6: Đường elip đẳng phương Γ3">
  <figcaption>Hình 6: Đường elip đẳng phương $\Gamma_3$ của elip $\Gamma_1$ và parabol $\Gamma_2$</figcaption>
</figure>

<figure class="thtt-fig" style="max-width: 320px;">
  <img src="{{ '/public/thtt/259/photos/minh-hoa-doc-sach.webp' | relative_url }}" alt="Minh họa trang 20 THTT 259">
</figure>
