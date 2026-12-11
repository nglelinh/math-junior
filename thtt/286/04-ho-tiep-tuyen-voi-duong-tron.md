---
layout: thtt_article
title: "Họ tiếp tuyến với đường tròn"
slug: "04-ho-tiep-tuyen-voi-duong-tron"
section: "Diễn đàn dạy học toán"
author: "Bùi Văn Viện (GV trường THPT bán công Nguyễn Thái Bình, TP. Hồ Chí Minh)"
issue: 286
month: "04"
year: 2001
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/286/04-ho-tiep-tuyen-voi-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Có nhiều cách tìm phương trình tiếp tuyến với đường tròn và tọa độ của tiếp điểm. Sau đây là một cách tương đối ngắn gọn.

Cho đường tròn $(C) : (x - a)^2 + (y - b)^2 = R^2$. Tiếp tuyến với $(C)$ tại $M_0(x_0, y_0) \in (C)$ có dạng:
$$(x - a)(x_0 - a) + (y - b)(y_0 - b) = R^2 \iff (x - a)\left(\frac{x_0 - a}{R}\right) + (y - b)\left(\frac{y_0 - b}{R}\right) = R.$$
Ta có $\left(\dfrac{x_0 - a}{R}\right)^2 + \left(\dfrac{y_0 - b}{R}\right)^2 = 1$ vì $M_0 \in (C)$.

Vì vậy có thể đặt $\dfrac{x_0 - a}{R} = \cos\alpha$, $\dfrac{y_0 - b}{R} = \sin\alpha$, $\alpha \in [0, 2\pi)$ và mọi tiếp tuyến $d_\alpha$ của $(C)$ có dạng:
$$(x - a)\cos\alpha + (y - b)\sin\alpha - R = 0.$$
Ta gọi các tiếp tuyến $d_\alpha$ với tham số $\alpha$ là *họ tiếp tuyến* của $(C)$. Tọa độ tiếp điểm của $(C)$ với $d_\alpha$ là $x_0 = a + R\cos\alpha$, $y_0 = b + R\sin\alpha$.

Ta áp dụng phương pháp này để giải các bài toán dưới đây.

**Bài toán 1.** *Cho đường tròn $(C) : (x - 1)^2 + (y - 1)^2 = 1$. Viết phương trình tiếp tuyến với $(C)$ đi qua $A(3, 2)$. Tìm tọa độ tiếp điểm.*

*Giải.* Họ tiếp tuyến với $(C)$ là $d_\alpha : (x - 1)\cos\alpha + (y - 1)\sin\alpha - 1 = 0$.

Do $A(3, 2) \in d_\alpha \implies 2\cos\alpha + \sin\alpha - 1 = 0 \implies \sin\alpha = 1 - 2\cos\alpha$, thay vào đẳng thức $\sin^2\alpha + \cos^2\alpha = 1 \implies (1 - 2\cos\alpha)^2 + \cos^2\alpha = 1 \implies 5\cos^2\alpha - 4\cos\alpha = 0 \implies \cos\alpha = 0$ hay $\cos\alpha = \dfrac{4}{5}$.

- $\cos\alpha = 0 \implies \sin\alpha = 1 \implies (d_\alpha) : y - 2 = 0$ và tiếp điểm $E(x_0, y_0)$ với $x_0 = 1 + \cos\alpha = 1$; $y_0 = 1 + \sin\alpha = 2$.
- $\cos\alpha = \dfrac{4}{5} \implies \sin\alpha = -\dfrac{3}{5} \implies (d_\alpha) : \dfrac{4}{5}(x - 1) - \dfrac{3}{5}(y - 1) - 1 = 0 \implies (d_\alpha) : 4x - 3y - 6 = 0$ và tiếp điểm $F(x_0, y_0)$ với $x_0 = 1 + \dfrac{4}{5} = \dfrac{9}{5}$; $y_0 = 1 - \dfrac{3}{5} = \dfrac{2}{5}$.

**Bài toán 2.** *Cho hai đường tròn $(C_1) : (x - 1)^2 + (y - 1)^2 = 1$ và $(C_2) : (x - 2)^2 + (y + 1)^2 = 4$. Viết phương trình tiếp tuyến chung của $(C_1)$ và $(C_2)$.*

*Giải.* Họ tiếp tuyến của $(C_1)$ là:
$$(d_1) : (x - 1)\cos\alpha + (y - 1)\sin\alpha - 1 = 0. \qquad (1)$$
Họ tiếp tuyến của $(C_2)$ là:
$$(d_2) : (x - 2)\cos\beta + (y + 1)\sin\beta - 2 = 0. \qquad (2)$$
Để tìm tiếp tuyến chung của $(C_1)$ và $(C_2)$, ta tìm $\alpha$ và $\beta$ sao cho $d_1$ trùng $d_2$ (các bạn tự giải), suy ra $\alpha = \beta$ và ta có:
$$\begin{cases} (x - 1)\cos\alpha + (y - 1)\sin\alpha - 1 = 0 & (1') \\ (x - 2)\cos\alpha + (y + 1)\sin\alpha - 2 = 0. & (2') \end{cases}$$
Thay $(x - 1)\cos\alpha + (y - 1)\sin\alpha = 1$ từ $(1')$ vào $(2')$, có $-\cos\alpha + 2\sin\alpha - 1 = 0 \iff \cos\alpha = -1 + 2\sin\alpha$. $\qquad (*)$

Thay vào đẳng thức $\sin^2\alpha + \cos^2\alpha = 1$ được:
$$\sin^2\alpha + (2\sin\alpha - 1)^2 = 1 \iff 5\sin^2\alpha - 4\sin\alpha = 0 \iff \sin\alpha = 0 \text{ hay } \sin\alpha = \frac{4}{5}.$$
- $\sin\alpha = 0 \implies \cos\alpha = -1 \implies (d_\alpha) : x = 0$.
- $\sin\alpha = \dfrac{4}{5} \implies \cos\alpha = \dfrac{3}{5}$, còn $\cos\alpha = -\dfrac{3}{5}$ không thỏa mãn $(*)$. Suy ra $(d_\alpha) : 3(x - 1) + 4(y - 1) - 5 = 0 \implies (d_\alpha) : 3x + 4y - 12 = 0$.

Vậy có hai tiếp tuyến chung của $(C_1)$ và $(C_2)$ với phương trình: $x = 0$ và $3x + 4y - 12 = 0$.
