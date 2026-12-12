---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Bài toán lũy thừa!» & Tìm cực trị của hàm đa thức!"
slug: 16-sai-lam-o-dau-tim-cuc-tri-cua-ham-da-thuc
section: "Sai lầm ở đâu?"
author: "Kihivi, Lý Minh Phương"
issue: 484
month: "10"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/484/16-sai-lam-o-dau-tim-cuc-tri-cua-ham-da-thuc/
---

## Giải đáp: Bài toán lũy thừa!
*(Đề đăng trên TH&TT số 480, tháng 6/2017 — Kihivi)*

**Phân tích sai lầm:** Lời giải của bạn Tân sai ở bước:
$$\left[\left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^2\right]^{-\frac{3}{2}} = \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^{-3},$$
vì với số mũ $\alpha$ hoặc $\beta$ không nguyên, công thức $(a^\alpha)^\beta = a^{\alpha\beta}$ chỉ đúng khi $a > 0$; ở đây chưa biết dấu của $x^{\frac{1}{3}} - y^{\frac{1}{3}}$.

**Lời giải đúng:**
$$K = \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left[\left(1 - \left(\frac{x}{y}\right)^{\frac{1}{3}}\right)^2\right]^{-\frac{3}{2}} = y\left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left(\left|y^{\frac{1}{3}} - x^{\frac{1}{3}}\right|\right)^{-3} = \pm y.$$
*(Khen ngợi các bạn đã phát hiện sai lầm và giải đúng từ Hưng Yên, Vĩnh Phúc, Thừa Thiên Huế, Bến Tre, Vĩnh Long, Lâm Đồng.)*

---

## Tìm cực trị của hàm đa thức!
*(Lý Minh Phương — GV THPT Phước Thiền, Nhơn Trạch, Đồng Nai)*

**Bài toán:** Tìm các giá trị của $m$ để hàm số
$$f(x) = -x^4 + (m^2 - 4)x^2 + (m + 2)x - 3m + 5$$
đạt cực đại tại $x_0 = 0$.

**Lời giải của Minh:** TXĐ $D = \mathbb{R}$. Ta có $f'(x) = -4x^3 + 2(m^2 - 4)x + m + 2$ *(bản in gốc ghi nhầm $x^2$)*, $f''(x) = -12x^2 + 2(m^2 - 4)$ *(bản in gốc ghi $4(m^2 - 4)x$)*.
Hàm số đạt cực đại tại $x_0 = 0$:
$$\begin{cases} f'(0) = 0 \\ f''(0) < 0 \end{cases} \Leftrightarrow \begin{cases} m + 2 = 0 \\ m^2 - 4 < 0 \end{cases} \Leftrightarrow \begin{cases} m = -2 \\ -2 < m < 2 \end{cases} \Leftrightarrow m \in \varnothing.$$

**Lời giải của Hoàng:** TXĐ $D = \mathbb{R}$. Hàm số đạt cực đại tại $x_0 = 0 \Rightarrow f'(0) = 0 \Leftrightarrow m + 2 = 0 \Leftrightarrow m = -2$.
Thử lại với $m = -2$: $f(x) = -x^4 + 11$, $f'(x) = -4x^3 = 0 \Leftrightarrow x = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-41-sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) = -x^4 + 11 trong lời giải của Hoàng">
  <figcaption>Bảng biến thiên trong lời giải của Hoàng</figcaption>
</figure>

Từ bảng biến thiên, hàm số đạt cực đại tại $x_0 = 0$. Vậy $m = -2$ là giá trị cần tìm.

*Theo bạn, lời giải của bạn nào đúng, bạn nào sai, tại sao? Lời giải của bạn thế nào?*
