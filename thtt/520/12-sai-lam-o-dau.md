---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 516 & Theo cách dạy của thầy mà!"
slug: "12-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Lái"
issue: 520
month: 10
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/520/12-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Thể tích khối tròn xoay!

*(Đề đăng trên TH&TT số 516, tháng 6 năm 2020)*

**Phân tích sai lầm.** Ta có công thức tính thể tích khối tròn xoay được sinh ra khi quay hình phẳng giới hạn bởi các đường: $x = g(y)$, trục $Oy$, hai đường thẳng $y = c, \; y = d \; (c < d)$ quanh trục $Oy$ là
$$V = \pi \int_c^d g^2(y)\,dy.$$
Bạn Như Hà đã quên mất rằng $x^2 = y^3 - y^2 = y^2(y-1) \ge 0$. Nên khi tính tích phân ta chỉ lấy cận dưới là $y = 1$ và cận trên là $y = 2$ chứ không phải lấy tích phân từ $0$ đến $2$ vì không tồn tại tích phân $\displaystyle\int_0^1 (y^3 - y^2)\,dy$ cho $x^2 \ge 0$.

**Lời giải đúng.** Ta có $y^3 - x^2 - y^2 = 0 \Leftrightarrow x^2 = y^3 - y^2$. Giải phương trình tung độ giao điểm giữa $(C)$ với trục tung: $y^3 - y^2 = 0$ dễ dàng tìm được hai giao điểm là $y = 0$ và $y = 1$. Nhưng vì
$$x^2 = y^3 - y^2 = y^2(y-1) \ge 0 \Leftrightarrow \left[\begin{aligned} y &= 0 \\ y &\ge 1 \end{aligned}\right.$$
nên thể tích khối tròn xoay được tính theo công thức:
$$V = \pi \int_1^2 (y^3 - y^2)\,dy = \pi \left.\left(\frac{y^4}{4} - \frac{y^3}{3}\right)\right|_1^2 = \frac{17}{12}\pi.$$

*Nhận xét.* Chỉ có bạn Ngô Văn Minh Thắng, 12 Toán 1, THPT chuyên Nguyễn Huệ, Hà Nội phát hiện được sai lầm và cho lời giải đúng. — **KIHIVI**

---

## Theo cách dạy của thầy mà!

Kiểm tra 1 tiết ở lớp Toán, về phần ứng dụng đạo hàm để tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số có câu hỏi sau:

**Đề:** Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y = x + \sqrt{4 - x^2}$.

**Giải.** Miền xác định của hàm số: $D = [-2; 2]$.

Ta có:
$$y' = 1 - \frac{x}{\sqrt{4 - x^2}} = \frac{\sqrt{4 - x^2} - x}{\sqrt{4 - x^2}}.$$
$$y' = 0 \Leftrightarrow \sqrt{4 - x^2} = x \Leftrightarrow \begin{cases} x \ge 0 \\ x = \sqrt{2} \end{cases} \Leftrightarrow x = \sqrt{2}.$$

**Bảng biến thiên:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art12-fig1-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên trong bài Theo cách dạy của thầy mà!">
</figure>

Từ bảng biến thiên ta có: Giá trị lớn nhất của $y$ là $2\sqrt{2}$ khi $x = \sqrt{2}$, giá trị nhỏ nhất của $y$ là $2$ khi $x = 0, \; x = 2$.

Hơn nửa lớp đã giải như vậy, Thầy nói không đúng. Các em phản ứng lại: *Giải như Thầy dạy mà Thầy?*

**Vậy các bạn cho biết lời giải trên sai đúng ở chỗ nào nhé!**

— *Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên)*
