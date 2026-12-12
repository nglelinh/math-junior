---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 515 & Lời giải đã đúng chưa?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Tòa soạn & Nguyễn Anh Vũ"
issue: 519
month: 9
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/519/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu? *(Đề đăng trên TH&TT số 515, tháng 5/2020)*

**Phân tích sai lầm.** Bạn Nhật Khánh đã áp dụng sai tính chất không phụ thuộc biến của tích phân xác định $\displaystyle\int_a^b f(x)\,\mathrm{d}x = \int_a^b f(u)\,\mathrm{d}u$ khi suy ra từ $\displaystyle\int_{1/2}^{1} f(2x)\,\mathrm{d}(2x) = -4$ rằng $\displaystyle\int_{1/2}^{1} f(x)\,\mathrm{d}x = -4$.
Tính chất đổi tên biến chỉ đúng khi hai tích phân có cùng cận lấy tích phân theo biến vi phân. Ở tích phân $\displaystyle\int_{1/2}^{1} f(2x)\,\mathrm{d}(2x)$, cận dưới và cận trên là của biến $x \in \left[\dfrac{1}{2}; 1\right]$; khi đặt $u = 2x$ thì cận của $u$ phải đổi thành $[1; 2]$.

**Lời giải đúng.** Ta có $\displaystyle\int_0^1 f(x)\,\mathrm{d}x = 1$, và từ $\displaystyle\int_{1/2}^{1} f(2x)\,\mathrm{d}(2x) = -4$ suy ra $\displaystyle\int_1^2 f(x)\,\mathrm{d}x = -4$.
Do đó:
$$\int_0^2 f(x)\,\mathrm{d}x = \int_0^1 f(x)\,\mathrm{d}x + \int_1^2 f(x)\,\mathrm{d}x = 1 + (-4) = -3.$$
Chọn đáp án **D**.

---

## Lời giải đã đúng chưa?

*Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)*

Trong giờ ôn tập thi THPT lớp 12T, thầy giáo ra câu hỏi trắc nghiệm:
> Cho các số thực $x, y$ thỏa mãn $(x - 2)^2 + (y + 1)^2 = 5$ và $P = \dfrac{12x^2 - 16xy + 20x - 10y + 1}{(x^2 + y^2)^2 - 4x + 2y + 1}$. Gọi $M, m$ là GTLN và GTNN của $P$. Tính $M + m$.
> A. $4$ &emsp; B. $\dfrac{10}{3}$ &emsp; C. $\dfrac{41}{39}$ &emsp; D. $\dfrac{158}{39}$.

Bạn Diễm Quỳnh trình bày lời giải như sau:
Từ $(x - 2)^2 + (y + 1)^2 = 5 \iff x^2 + y^2 = 4x - 2y$. Thay vào $P$:
$$P = \frac{16x^2 - 16xy + 4y^2 - 4(x^2 + y^2) + 20x - 10y + 1}{(4x - 2y)^2 - (4x - 2y) + 1} = \frac{(4x - 2y)^2 + (4x - 2y) + 1}{(4x - 2y)^2 - (4x - 2y) + 1}.$$
Đặt $t = 4x - 2y$, xét hàm số $f(t) = \dfrac{t^2 + t + 1}{t^2 - t + 1}$ trên $\mathbb{R}$. Có:
$$f'(t) = \frac{-2t^2 + 2}{(t^2 - t + 1)^2} = 0 \iff t = \pm 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-13-sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(t) trong lời giải của bạn Diễm Quỳnh">
  <figcaption>Bảng biến thiên của hàm số $f(t) = \dfrac{t^2 + t + 1}{t^2 - t + 1}$.</figcaption>
</figure>

Từ bảng biến thiên, bạn kết luận $M = f(1) = 3$, $m = f(-1) = \dfrac{1}{3}$, nên $M + m = \dfrac{10}{3}$ và chọn **B**.

*Theo các bạn, lời giải của bạn Diễm Quỳnh đã đúng chưa?*
