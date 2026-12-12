---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 520 (Theo cách dạy của thầy mà!) & Max P = ?"
slug: "13-sai-lam-o-dau-max-p"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Quang Minh"
issue: 524
month: 2
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/524/13-sai-lam-o-dau-max-p/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Theo cách dạy của thầy mà!
*(Đề đăng trên TH&TT số 520, tháng 10 năm 2020)*

**Phân tích sai lầm.** Lời giải sai ngay từ phần xét đạo hàm để lập bảng biến thiên, đó là việc bỏ đi miền nửa khoảng $[-2; 0)$ (được tô đậm).

**Lời giải đúng.** Miền xác định của hàm số: $D = [-2; 2]$.

Ta có: $y' = 1 - \dfrac{x}{\sqrt{4 - x^2}},\ \forall x \in (-2; 2)$.

Khi $x < 0 \Rightarrow y' = 1 - \dfrac{x}{\sqrt{4 - x^2}} > 0$. Khi $x \ge 0$, ta có:
$$y' = 0 \Leftrightarrow \sqrt{4 - x^2} = x \Leftrightarrow \begin{cases} x \ge 0 \\ x = \sqrt{2} \end{cases} \Leftrightarrow x = \sqrt{2}.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-13-1.svg' | relative_url }}" alt="Bảng biến thiên của hàm số y trên [-2; 2]">
</figure>

Vậy: $\max y = 2\sqrt{2}$, khi $x = \sqrt{2}$; $\min y = -2$, khi $x = -2$.

*Nhận xét.* Hai bạn Lê Ngô Nhật Huy (Bến Tre) và Nguyễn Hùng Cường (Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

*KIHIVI*

## Max $P$ = ?

Trong giờ Toán thầy giáo ra đề bài như sau:

**Bài toán.** *Cho $x, y$ thỏa mãn*
$$\log_3 \frac{x + y}{x^2 + y^2 + xy + 2} = x(x - 9) + y(y - 9) + xy.$$
*GTLN của biểu thức $P = \dfrac{3x + 2y - 9}{x + y + 10}$ khi $x, y$ thay đổi gần nhất với số nào dưới đây?*

A. $2$ &emsp; B. $3$ &emsp; C. $1$ &emsp; D. $0$

Sau một lúc, nhiều bạn học sinh cùng có lời giải sau:
$$\log_3 \frac{x + y}{x^2 + y^2 + xy + 2} = x(x - 9) + y(y - 9) + xy$$
$$\Leftrightarrow \log_3(x + y) - \log_3(x^2 + y^2 + xy + 2) + 2 = x^2 + y^2 + xy + 2 - 9x - 9y \quad (x + y > 0)$$
$$\Leftrightarrow \log_3(9x + 9y) + (9x + 9y) = \log_3(x^2 + y^2 + xy + 2) + x^2 + y^2 + xy + 2 \quad (*).$$

Xét hàm số $f(t) = \log_3 t + t,\ (t > 0)$, ta có: $f'(t) = \dfrac{1}{t\ln 3} + 1 > 0,\ \forall t > 0 \Rightarrow$ hàm số đồng biến trên $(0; +\infty)$. Từ $(*)$ suy ra:
$$f(9x + 9y) = f(x^2 + y^2 + xy + 2) \Leftrightarrow 9x + 9y = x^2 + y^2 + xy + 2$$
$$\Leftrightarrow 9(x + y) = (x + y)^2 - xy + 2 \Leftrightarrow xy = (x + y)^2 - 9(x + y) + 2 \quad (1).$$

Ta có: $x = x + xy - xy = x(y + 1) - xy \le \left(\dfrac{x + y + 1}{2}\right)^2 - xy \Rightarrow xy \le \left(\dfrac{x + y + 1}{2}\right)^2 - x\ (2)$. Từ đó:
$$xy = (x + y)^2 - 9(x + y) + 2 \le \left(\frac{x + y + 1}{2}\right)^2 - x \Leftrightarrow x \le \left(\frac{x + y + 1}{2}\right)^2 - (x + y)^2 + 9(x + y) - 2.$$

Đặt $t = x + y > 0$ thì
$$P = \frac{x + 2(x + y) - 9}{x + y + 10} = \frac{x + 2t - 9}{t + 10} \le \frac{\dfrac{(t + 1)^2}{4} - t^2 + 9t - 2 + 2t - 9}{t + 10} = \frac{t^2 + 2t + 1 - 4t^2 + 44t - 44}{4t + 40} = \frac{-3t^2 + 46t - 43}{4t + 40}.$$

Xét hàm số $f(t) = \dfrac{-3t^2 + 46t - 43}{4t + 40}$ trên $(0; +\infty)$. Ta có:
$$f'(t) = \frac{1}{4}\cdot \frac{-3t^2 - 60t + 503}{(t + 10)^2} = 0 \Leftrightarrow t = -\frac{30 + \sqrt{2409}}{3}\ (\text{loại}),\quad t = \frac{-30 + \sqrt{2409}}{3}.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-13-2.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) trên (0; +∞)">
</figure>

Từ BBT ta tìm được $\max P \approx 2$. Chọn A.

*Theo em, lời giải trên đã đúng chưa?*

*NGUYỄN QUANG MINH (GV THPT Hai Bà Trưng, thị xã Buôn Hồ, Đắk Lắk)*
