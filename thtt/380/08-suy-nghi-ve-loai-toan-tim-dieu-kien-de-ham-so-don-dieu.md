---
layout: thtt_article
title: "Suy nghĩ về loại toán tìm điều kiện để hàm số đơn điệu trong một khoảng"
slug: "08-suy-nghi-ve-loai-toan-tim-dieu-kien-de-ham-so-don-dieu"
section: "Diễn đàn dạy học toán"
author: "Lê Viết Hòa (GV THPT Vinh Xuân, Phú Vang, Thừa Thiên – Huế)"
issue: 380
month: "02"
year: 2009
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/380/08-suy-nghi-ve-loai-toan-tim-dieu-kien-de-ham-so-don-dieu/
---

Trong chương trình Giải tích 12 hiện hành không còn dạy *Định lí đảo về dấu của tam thức bậc hai*. Bài viết trình bày cách giải bài toán tìm tham số $m$ để hàm số đơn điệu trên khoảng $I$ chỉ bằng phép đổi biến tịnh tiến và định lí Viète.

### 1. Cơ sở lí thuyết

Với phương trình bậc hai $ax^2 + bx + c = 0$ ($a \ne 0$), đặt $S = -\dfrac{b}{a}$ và $P = \dfrac{c}{a}$. Các hệ quả quen thuộc của định lí Viète:
1. $x_1 < 0 < x_2 \Leftrightarrow P < 0$.
2. Hai nghiệm cùng dấu $\Leftrightarrow \Delta \ge 0$ và $P > 0$.
3. $x_1 \le x_2 < 0 \Leftrightarrow \Delta \ge 0, S < 0, P > 0$.
4. $0 < x_1 \le x_2 \Leftrightarrow \Delta \ge 0, S > 0, P > 0$.

**Nhận xét.** Cho $f(x) = ax^2 + bx + c$ ($a \ne 0$) và số thực $\alpha$. Đặt $t = x - \alpha$ và $g(t) = f(t + \alpha)$:
1. $x_1 < \alpha < x_2 \Leftrightarrow g(t) = 0$ có hai nghiệm trái dấu $\Leftrightarrow P_g < 0$.
2. $x_1 \le x_2 < \alpha \Leftrightarrow g(t) = 0$ có hai nghiệm cùng âm $\Leftrightarrow \Delta_g \ge 0, S_g < 0, P_g > 0$.
3. $\alpha < x_1 \le x_2 \Leftrightarrow g(t) = 0$ có hai nghiệm cùng dương $\Leftrightarrow \Delta_g \ge 0, S_g > 0, P_g > 0$.

### 2. Thí dụ minh họa

**Thí dụ 1.** *Tìm $m$ để hàm số $y = \dfrac{x^2 + mx - 1}{x - 1}$ $(1)$ đồng biến trên khoảng $(1; +\infty)$.*

**Lời giải.** Tập xác định $D = \mathbb{R} \setminus \{1\}$, đạo hàm $y' = \dfrac{x^2 - 2x - m + 1}{(x - 1)^2}$. Đặt $f(x) = x^2 - 2x - m + 1$. Hàm số đồng biến trên $(1; +\infty) \Leftrightarrow f(x) \ge 0, \forall x \in (1; +\infty)$, tương đương với:
- $\Delta'_f = m < 0$, hoặc
- $f(x) = 0$ có hai nghiệm thỏa $x_1 \le x_2 \le 1$.

Đặt $t = x - 1$, $g(t) = f(t + 1) = t^2 - m$. Điều kiện $t_1 \le t_2 \le 0$ ứng với $\Delta'_g = m \ge 0$, $S_g = 0 \le 0$ và $P_g = -m \ge 0 \Leftrightarrow m = 0$.

Kết hợp hai trường hợp ta được $m \in (-\infty; 0]$.

**Thí dụ 2.** *Tìm $m$ để hàm số $y = \dfrac{1}{3}(m - 2)^2 x^3 - \dfrac{3}{2}(m - 6)x^2 - (m + 1)x$ $(2)$ nghịch biến trên $(-1; 0)$.*

**Lời giải.** Ta có $y' = f(x) = (m - 2)^2 x^2 - 3(m - 6)x - (m + 1)$.
- Khi $m = 2$: $y' = 12x - 1 \le 0 \Leftrightarrow x \le \dfrac{1}{12}$, đúng với mọi $x \in (-1; 0)$ (nhận $m = 2$).
- Khi $m \ne 2$: vì $(m - 2)^2 > 0$, yêu cầu $y' \le 0, \forall x \in (-1; 0)$ tương đương $f(x) = 0$ có hai nghiệm $x_1, x_2$ thỏa mãn đồng thời $x_1 \le -1 \le x_2$ (a) và $x_1 \le 0 \le x_2$ (b).
  - (a) Đặt $t = x + 1$, $g(t) = f(t - 1) = (m - 2)^2 t^2 - (2m^2 - 5m - 10)t + (m^2 - 2m - 15)$. Điều kiện $t_1 \le 0 \le t_2 \Leftrightarrow \dfrac{m^2 - 2m - 15}{(m - 2)^2} \le 0 \Leftrightarrow m \in [-3; 5] \setminus \{2\}$.
  - (b) Tương tự $x_1 \le 0 \le x_2 \Leftrightarrow \dfrac{-(m + 1)}{(m - 2)^2} \le 0 \Leftrightarrow m \ge -1, m \ne 2$.

Kết hợp các trường hợp thu được $m \in [-1; 5]$.

**Thí dụ 3.** *Tìm $m$ để hàm số $y = -\dfrac{1}{3}m x^3 + (m - 1)x^2 + 3(2 - m)x - \dfrac{1}{3}$ $(3)$ nghịch biến trên $(-\infty; -2]$.*

**Lời giải.** Ta có $y' = f(x) = -m x^2 + 2(m - 1)x + 3(2 - m)$.
- Khi $m = 0$: $y' = -2x + 6 \le 0 \Leftrightarrow x \ge 3$ (loại).
- Khi $m \ne 0$: $y' \le 0, \forall x \in (-\infty; -2]$ tương đương $m > 0$ và hoặc (a) $\Delta' = -2m^2 + 4m + 1 \le 0$, hoặc (b) $y' = 0$ có hai nghiệm thỏa $-2 \le x_1 \le x_2$.
  - Trường hợp (a) với $m > 0$ cho $m \ge \dfrac{2 + \sqrt{6}}{2}$.
  - Trường hợp (b): đặt $t = x + 2$, $g(t) = f(t - 2) = -m t^2 + 2(3m - 1)t + (10 - 11m) = 0$ có hai nghiệm $0 \le t_1 \le t_2$, tương đương $m > 0$, $\Delta'_g = -2m^2 + 4m + 1 > 0$, $S_g = \dfrac{2(3m - 1)}{m} \ge 0$ và $P_g = \dfrac{11m - 10}{m} \ge 0 \Leftrightarrow \dfrac{10}{11} \le m < \dfrac{2 + \sqrt{6}}{2}$.

Kết hợp lại được $m \in \left[\dfrac{10}{11}; +\infty\right)$.

### 3. Bài tập

1. Tìm $a$ để hàm số $y = -\dfrac{1}{3}x^3 + (a - 1)x^2 + (a + 3)x - 4$ đồng biến trên khoảng $(0; 3)$.
2. Tìm $m$ để hàm số $y = \dfrac{x^2 - 2mx + 3m^2}{x - 2m}$ đồng biến trên khoảng $(1; +\infty)$.
3. Tìm $m$ để hàm số $y = x^3 - 3(2m + 1)x^2 + (12m + 5)x + 2$ đồng biến trên mỗi khoảng $(-\infty; -1)$ và $(2; +\infty)$.
