---
layout: thtt_article
title: "Đường cong hình con cá"
slug: "10-duong-cong-hinh-con-ca"
section: "Bìa 3"
author: "Trần Đình Viện (Hà Nội)"
issue: 312
month: "06"
year: 2003
magazine_pages: "Bìa 3, tiếp tr. 23"
pages: "Bìa 3, 23"
lang: vi
permalink: /thtt/312/10-duong-cong-hinh-con-ca/
---

Trong mặt phẳng với hệ tọa độ Đề-các vuông góc $Oxy$, xét đường cong $\mathscr{C}$ gồm các điểm $M(x, y)$ xác định bởi phương trình tham số:
$$\begin{cases} x = \cos 4t + 4\cos t \\ y = \sin 3t. \end{cases} \qquad (1)$$

## I. Các tính chất của đường cong $\mathscr{C}$

1. Từ phương trình (1) có $x(t) = x(t + 2\pi)$ và $y(t) = y(t + 2\pi)$ với mọi $t$ nên $\mathscr{C}$ có chu kì là $t_0 = 2\pi$. Vì vậy để thấy được hình dạng và các tính chất của $\mathscr{C}$ ta chỉ cần xét sự biến thiên của điểm $M(t)$ trong một chu kì, chẳng hạn $[-\pi; \pi]$.

2. Đường cong $\mathscr{C}$ nhận trục hoành $Ox$ làm trục đối xứng. Thực vậy, với mọi $t \in [-\pi; \pi]$ ta đều có $x(-t) = x(t)$ và $y(-t) = -y(t)$, nghĩa là lấy bất kì điểm $M(t) \in \mathscr{C}$ đều có điểm $M'(-t) \in \mathscr{C}$, $M$ và $M'$ đối xứng với nhau qua trục hoành. Điều này cho phép ta chỉ cần xét hình dạng của $\mathscr{C}$ ứng với tham số $t \in [0; \pi]$ sau đó lấy đối xứng qua trục hoành để có $M(t)$ với $t \in [-\pi; 0]$.

3. Tiếp tuyến (xem hình 1):
- Tiếp tuyến với $\mathscr{C}$ song song với trục hoành tại các điểm $B, B'\left(-\dfrac{\pi}{6}\right)$, $E, E'\left(-\dfrac{\pi}{2}\right)$, $H, H'\left(-\dfrac{5\pi}{6}\right)$.
- Tiếp tuyến với $\mathscr{C}$ song song với trục tung tại các điểm $A$, $D, D'\left(-\dfrac{2\pi}{5}\right)$, $G, G'\left(-\dfrac{4\pi}{5}\right)$, $J$.

4. $\mathscr{C}$ là một đường cong khép kín. Xuất phát từ $A$ ứng với $t = 0$, điểm $M(t)$ chạy qua các điểm $B, C, D, E, F, G, H, J, H', G', F, E', D', C, B'$ trở về $A$.

| $t$ | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{3}$ | $\dfrac{2\pi}{5}$ | $\dfrac{\pi}{2}$ | $\dfrac{2\pi}{3}$ | $\dfrac{4\pi}{5}$ | $\dfrac{5\pi}{6}$ | $\pi$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $x$ | $5$ | $2\sqrt{3} - 0{,}5$ | $1{,}5$ | $(\sqrt{5} - 1)\dfrac{5}{4}$ | $1$ | $-2{,}5$ | $-5\sqrt{\dfrac{3 + \sqrt{5}}{8}}$ | $-(0{,}5 + 2\sqrt{3})$ | $-3$ |
| $y$ | $0$ | $1$ | $0$ | $-\sqrt{\dfrac{5 - \sqrt{5}}{8}}$ | $-1$ | $0$ | $\dfrac{\sqrt{10 + 2\sqrt{5}}}{4}$ | $1$ | $0$ |
| **Điểm** | $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ | $H$ | $J$ |

Để chứng minh tính chất 3, ta chú ý rằng vectơ chỉ phương của tiếp tuyến tại điểm $M(t)$ thuộc $\mathscr{C}$ là $\vec{v}(t) = (x'(t); y'(t))$ với $x'(t)$ và $y'(t)$ theo thứ tự là đạo hàm của $x$ và $y$ tại $t$.

Đường cong $\mathscr{C}$ có hình dạng giống một con cá (xem hình 1) gồm ba phần:
- **Phần đầu** là đường cong đi qua các điểm $C, B', A, B$ trở về $C$ ứng với các giá trị tham số $t \in \left[-\dfrac{\pi}{3}; \dfrac{\pi}{3}\right]$. Phần này có chiều dài $3{,}5$ (đơn vị).
- **Phần thân** là đường cong đi qua các điểm $C, D, E, F$ ứng với $t \in \left[\dfrac{\pi}{3}; \dfrac{2\pi}{3}\right]$ và phần đối xứng qua trục hoành đi qua các điểm $F, E', D', C$ ứng với $t \in \left[-\dfrac{2\pi}{3}; -\dfrac{\pi}{3}\right]$. Phần này dài $4$ (đơn vị).
- **Phần đuôi** là đường cong đi qua các điểm $F, G, H, J$ ứng với $t \in \left[\dfrac{2\pi}{3}; \pi\right]$ và phần đối xứng qua trục hoành đi qua các điểm $J, H', G', F$ ứng với $t \in \left[-\pi; -\dfrac{2\pi}{3}\right]$. Phần đuôi dài gần bằng $1{,}54$ (đơn vị), còn mình cá chỗ lớn nhất là $2$ (đơn vị), chiều dài con cá gần bằng $9{,}045$ (đơn vị).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/duong-cong-con-ca-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường cong hình con cá (m = 4, k = 4)">
  <figcaption>Hình 1: Đường cong hình con cá với $m = 4, k = 4$</figcaption>
</figure>

## II. Một số đường cong tổng quát hóa từ $\mathscr{C}$

Đường cong $\mathscr{C}$ có phương trình (1) là trường hợp riêng của đường cong có phương trình tổng quát hơn:
$$\begin{cases} x = \cos mt + k\cos t \\ y = \sin(m - 1)t. \end{cases} \qquad (2)$$
- Với $m = 4, k = 4$ có đường cong ở hình 1.
- Với $m = 4, k = 3$ có đường cong ở hình 2.
- Với $m = 4, k = 4{,}5$ có đường cong ở hình 3.
- Với $m = 4, k = 2$ có đường cong ở hình 4.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/duong-cong-con-ca-hinh-234.svg' | relative_url }}" alt="Hình 2, 3, 4 — Các đường cong tổng quát hóa hình con cá">
  <figcaption>Các đường cong tổng quát hóa với $m = 4$ và $k = 3;\; 4{,}5;\; 2$</figcaption>
</figure>
