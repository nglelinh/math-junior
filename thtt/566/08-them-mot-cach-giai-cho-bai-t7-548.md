---
layout: thtt_article
title: "Thêm một cách giải cho bài T7/548"
slug: "them-mot-cach-giai-cho-bai-t7-548"
section: "Bạn đọc trao đổi"
author: "Nguyễn Văn Cảnh (GV THCS Long Hậu, Cần Giuộc, Long An)"
issue: 566
month: 8
year: 2024
magazine_pages: "42"
pages: "42"
lang: vi
permalink: /thtt/566/them-mot-cach-giai-cho-bai-t7-548/
---

Sau khi đọc lời giải của bài toán T7/548 trên tạp chí TH&TT số 552 tháng 6/2023, tôi xin phép góp thêm một cách giải khác là dùng tính chất biến thiên và cực trị của hàm số bậc ba để bạn đọc gần xa tham khảo.

**Bài T7/548.** *Cho phương trình*
$$x^6 - x^4 - 2(m - 1)x^3 + (m - 1)^2 = 0 \quad (1).$$
*Tìm $m$ để phương trình có $4$ nghiệm phân biệt.*

**Lời giải.** Xét hàm số $y = f(x) = x^6 - x^4 - 2(m - 1)x^3 + (m - 1)^2$. Ta có $f'(x) = 2x^2 \cdot g(x)$ với $g(x) = 3x^3 - 2x - 3(m - 1)$.

Ta có $g'(x) = 9x^2 - 2$; $g'(x) = 0 \Leftrightarrow x = \pm\dfrac{\sqrt{2} }{3}$.

Để phương trình (1) có $4$ nghiệm phân biệt thì điều kiện cần là hàm số $f(x)$ phải có $3$ cực trị, hay phương trình $g(x) = 0$ có $3$ nghiệm phân biệt $x_1, x_2, x_3$ khác $0$:
$$\Leftrightarrow g\left(-\frac{\sqrt{2} }{3}\right) \cdot g\left(\frac{\sqrt{2} }{3}\right) < 0 \text{ và } -3(m - 1) \neq 0 \Leftrightarrow \frac{1}{27}(27 - 4\sqrt{2}) < m < \frac{1}{27}(27 + 4\sqrt{2}),\ m \neq 1 \quad (2).$$

Ta có bảng biến thiên của $g(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-08-1.svg' | relative_url }}" alt="Bảng biến thiên của g(x)">
</figure>

Suy ra $f'(x) = 0 \Leftrightarrow x = 0$ (nghiệm bội) và $x = x_1, x = x_2, x = x_3$ (ba nghiệm đơn). Ta có bảng biến thiên của $y = f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-08-2.svg' | relative_url }}" alt="Bảng biến thiên của f(x)">
</figure>

Chia đa thức $f(x)$ cho $g(x)$ ta được đa thức dư $r(x) = -\dfrac{2}{3}x^2 - (m - 1)x$. Do $x_i$ ($i = 1, 2, 3$) là nghiệm của $g(x)$ nên $m - 1 = x_i^3 - \dfrac{2}{3}x_i$. Do đó:
$$f(x_i) = r(x_i) = -\frac{2}{3}x_i^2 - \left(x_i^3 - \frac{2}{3}x_i\right)x_i = \frac{x_i^2}{9}(4 - 9x_i^2).$$

Từ bảng biến thiên ta thấy điều kiện đủ để phương trình (1) có $4$ nghiệm phân biệt là $f(x_1) < 0$, $f(x_2) > 0$ và $f(x_3) < 0$:
- $f(x_2) > 0 \Leftrightarrow 4 - 9x_2^2 > 0$ (đúng do $-\dfrac{\sqrt{2} }{3} < x_2 < \dfrac{\sqrt{2} }{3}$).
- $f(x_1) < 0 \Leftrightarrow 4 - 9x_1^2 < 0 \Rightarrow x_1 < -\dfrac{2}{3} \Rightarrow g(x_1) < g\left(-\dfrac{2}{3}\right) \Rightarrow 0 < \dfrac{31}{9} - 3m \Rightarrow m < \dfrac{31}{27}$ (do hàm $g(x)$ tăng trên $\left(-\infty; -\dfrac{\sqrt{2} }{3}\right)$).
- $f(x_3) < 0 \Leftrightarrow 4 - 9x_3^2 < 0 \Rightarrow x_3 > \dfrac{2}{3} \Rightarrow g(x_3) > g\left(\dfrac{2}{3}\right) \Rightarrow \dfrac{23}{9} - 3m < 0 \Rightarrow m > \dfrac{23}{27}$ (do hàm $g(x)$ tăng trên $\left(\dfrac{\sqrt{2} }{3}; +\infty\right)$).

Kết hợp với (2) ta có điều kiện cần và đủ để phương trình (1) có $4$ nghiệm phân biệt là:
$$\frac{23}{27} < m < \frac{31}{27} \quad \text{và} \quad m \neq 1.$$

*Nhận xét:* Cách giải này còn cho ta thấy được hình dạng đồ thị của hàm số $f(x)$.
