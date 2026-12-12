---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 519 & Lời giải đã chính xác chưa?"
slug: "15-sai-lam-o-dau-523"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Lý Minh Phương"
issue: 523
month: 1
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/523/15-sai-lam-o-dau-523/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu? *(Đề đăng trên TH&TT số 519, tháng 9 năm 2020)*

**Phân tích sai lầm.** Lời giải của bạn *Diễm Quỳnh* chưa đúng. *Diễm Quỳnh* đã mắc hai chỗ sai sau: Thứ nhất, đặt $t = 4x - 2y$, mà không tìm miền giá trị của $t$. Thứ hai, khi xác định được $\dfrac{1}{3} \le P = f(t) \le 3$, không kiểm tra có tồn tại $x, y$ để đẳng thức xảy ra không, mà đi kết luận luôn $M = 3, m = \dfrac{1}{3}$. Từ hai chỗ sai trên dẫn đến kết luận sai.

**Lời giải đúng.** Ta có:
$$(x - 2)^2 + (y + 1)^2 = 5 \Leftrightarrow x^2 + y^2 = 4x - 2y.$$

Khi đó,
$$P = \frac{12x^2 - 16xy + 20x - 10y + 1}{(x^2 + y^2)^2 - 4x + 2y + 1} = \frac{16x^2 - 16xy + 4y^2 - 4x^2 - 4y^2 + 20x - 10y + 1}{(4x - 2y)^2 - (4x - 2y) + 1} = \frac{(4x - 2y)^2 + 4x - 2y + 1}{(4x - 2y)^2 - (4x - 2y) + 1}.$$

Đặt $t = 4x - 2y$, khi đó $P = \dfrac{t^2 + t + 1}{t^2 - t + 1}$. Ta có:
$$t = 4x - 2y = 4(x - 2) - 2(y + 1) + 10 \Leftrightarrow t - 10 = 4(x - 2) - 2(y + 1).$$

Áp dụng BĐT Bunyakovsky, ta có:
$$|t - 10| \le \sqrt{[4^2 + (-2)^2][(x - 2)^2 + (y + 1)^2]} = 10 \Leftrightarrow 0 \le t \le 20.$$

Đẳng thức xảy ra $\Leftrightarrow \dfrac{x - 2}{4} = \dfrac{y + 1}{-2} \Leftrightarrow x = -2y$. Với $x = -2y$, ta có:
$$(x - 2)^2 + (y + 1)^2 = 5 \Leftrightarrow \left[\begin{array}{l} y = 0 \\ y = -2. \end{array}\right.$$
Suy ra tương ứng $x = 0$ và $x = 4$. Vậy $t = 0 \Leftrightarrow x = y = 0$; $t = 20 \Leftrightarrow x = 4, y = -2$.

Xét hàm số $f(t) = \dfrac{t^2 + t + 1}{t^2 - t + 1}$ trên $[0; 20]$. Ta có:
$$f'(t) = \frac{-2t^2 + 2}{(t^2 - t + 1)^2}, \qquad f'(t) = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = -1. \end{array}\right.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-15-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) trên [0; 20]">
</figure>

Suy ra: $M = \max_{[0; 20]} f(t) = f(1) = 3$, $m = \min_{[0; 20]} f(t) = f(0) = 1$.

Vậy $M + m = 4$. **Chọn A.**

*Nhận xét.* Các bạn tham gia đều phát hiện được sai lầm, tuy nhiên lời giải của một số bạn vẫn không đưa ra chính xác điều kiện của $t$ (mặc dù kết quả vẫn đúng). KIHIVI tuyên dương các bạn đọc tại Thừa Thiên Huế, Bến Tre, Hưng Yên.

— **KIHIVI**

## Lời giải đã chính xác chưa?

**Bài toán:** *Tìm giá trị của $m$ để hàm số*
$$f(x) = -x^4 + (m^2 - 4)x^2 + (m + 2)x - 3m + 5$$
*đạt cực tiểu tại $x_0 = 0$.*

**Sau đây là lời giải của một bạn học sinh:**

TXĐ: $D = \mathbb{R}$; $f'(x) = -4x^3 + 2(m^2 - 4)x + m + 2$; $f''(x) = -12x^2 + 2(m^2 - 4)$.

Hàm số đạt cực đại tại $x_0 = 0 \Leftrightarrow \begin{cases} f'(0) = 0 \\ f''(0) < 0 \end{cases} \Leftrightarrow \begin{cases} m + 2 = 0 \\ m^2 - 4 < 0 \end{cases} \Leftrightarrow \begin{cases} m = -2 \\ -2 < m < 2 \end{cases} \Leftrightarrow m \in \varnothing.$

Vậy không có giá trị của $m$ để hàm số đạt cực đại tại $x_0 = 0$.

*Theo các bạn, bài giải của bạn học sinh đó có đúng không? Vì sao?*

— **Lý Minh Phương** *(GV THPT Phước Thiền, Nhơn Trạch, Đồng Nai)*
