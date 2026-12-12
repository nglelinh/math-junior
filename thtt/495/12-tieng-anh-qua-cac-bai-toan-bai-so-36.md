---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 36 & Bài dịch số 33"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-36
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 495
month: "09"
year: 2018
magazine_pages: "43"
pages: [45]
lang: vi
permalink: /thtt/495/12-tieng-anh-qua-cac-bai-toan-bai-so-36/
---

## Bài số 36

**Problem.** *Given the graph of a cubic function $y = f(x) = ax^3 + bx^2 + cx + d$ ($a$ is non-zero). Compute the number of real solutions of the equation $f(f(x)) = 0$. (1)*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-24-tieng-anh-do-thi-bac-3.svg' | relative_url }}" alt="Đồ thị hàm số bậc ba y = f(x) cắt trục hoành tại 0, c0 và -c0">
<figcaption>Đồ thị hàm số bậc ba $y = f(x)$.</figcaption>
</figure>

**Solution.** Consider the equation $f(t) = 0$ (2). From the graph we see that (2) has $3$ distinct solutions $t = 0$, $t = c_0$, $t = -c_0$ (where $c_0$ is about $1.7$). Thus the number of real solutions of the equation $f(f(x)) = 0$ is equal to the number of distinct real solutions of $3$ equations $f(x) = 0$, $f(x) = c_0$, $f(x) = -c_0$. But it is not difficult to see that the $3$ horizontal lines $y = 0$, $y = c_0$, $y = -c_0$ intersect the graph at $9$ different points. Therefore (1) has $9$ distinct real solutions.

**Remarks.**
- I collected the problem, the picture of the graph on from some study group.
- We can use the increasing/decreasing properties of a cubic function to see clearly why $3$ horizontal lines $y = 0$, $y = c_0$, $y = -c_0$ intersect the graph at $9$ different points.

### Từ vựng
- *Cubic function*: hàm đa thức bậc 3
- *Solution*: nghiệm
- *Horizontal*: nằm ngang

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 33

**Bài toán.** *Tìm tất cả đường tiệm cận đứng của đồ thị $(C)$ của hàm số $y = \dfrac{1}{x\sin\dfrac{1}{x}}$.*

**Lời giải.** Tất cả các nghiệm của phương trình $x\sin\dfrac{1}{x} = 0$ là $x = 0$ hoặc $x = \dfrac{1}{k\pi},\ k \in \mathbb{Z}^*$. Từ đó chúng ta nhận thấy các đường tiệm cận đứng của $(C)$ có thể là $x = 0$ hoặc $x = \dfrac{1}{k\pi},\ k \in \mathbb{Z}^*$. Đường thẳng có phương trình $x = 0$ không thể là đường tiệm cận đứng của $(C)$. Xét dãy số $x_n = \dfrac{1}{\dfrac{\pi}{2} + 2n\pi}$. Dãy số này tiến tới $0^+$, và dãy số tương ứng

$$y_n = \frac{\dfrac{\pi}{2} + 2n\pi}{\sin\left(\dfrac{\pi}{2} + 2n\pi\right)} \to +\infty.$$

Mặt khác, nếu ta chọn $x_n = \dfrac{1}{-\dfrac{\pi}{2} + 2n\pi}$, dãy này tiến tới $0^+$, dãy số tương ứng

$$y_n = \frac{-\dfrac{\pi}{2} + 2n\pi}{\sin\left(-\dfrac{\pi}{2} + 2n\pi\right)} \to -\infty.$$

Do đó giới hạn là không tồn tại khi $x$ tiến tới $0$ về phía bên phải ($x \to 0^+$). Tương tự đối với phía bên trái ($x \to 0^-$). Bây giờ ta chứng minh các đường thẳng còn lại đúng là các đường tiệm cận đứng của $(C)$. Xét trường hợp $x = \dfrac{1}{\pi}$. Ta có

$$\lim_{x \to \left(\frac{1}{\pi}\right)^+} y = \lim_{x \to \left(\frac{1}{\pi}\right)^+} \frac{\pi}{\sin\dfrac{1}{x}} \to +\infty.$$

Chú ý rằng mẫu số tiến tới $0$ nhưng luôn dương, do đó giới hạn là dương vô cùng. Tương tự cho các đường thẳng đứng khác. $\blacksquare$

**Kết luận.** Tất cả các đường tiệm cận đứng của $(C)$ là $x = \dfrac{1}{k\pi},\ k \in \mathbb{Z}^*$.

*Hồ Hải (Hà Nội)*
