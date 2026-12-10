---
layout: thtt_article
title: "Giải đáp: Có đúng không? & Sai ở đâu?"
slug: "14-sai-lam-o-dau-sai-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Nguyễn Anh Vũ"
issue: 515
month: 5
year: 2020
magazine_pages: "47"
lang: vi
permalink: /thtt/515/14-sai-lam-o-dau-sai-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Có đúng không? *(Đề đăng trên TH&TT số 511, tháng 1/2020)*

**Phân tích sai lầm.** Lời giải của bạn Nam chưa chuẩn xác ở chỗ mới chỉ giải quyết điều kiện giá trị lớn nhất (nếu tồn tại) không vượt quá $2$, mà chưa xét điều kiện tồn tại giá trị lớn nhất của hàm số. Do đó bạn đã nhận cả giá trị $m = -1$, trong khi với $m = -1$ hàm số không có giá trị lớn nhất.

**Lời giải đúng.** Lấy $y$ thuộc tập giá trị của hàm số, khi đó tồn tại $x \in \mathbb{R}$ sao cho:
$$y = \frac{x^2 - mx - 3}{x^2 + x + 2} \iff (y - 1)x^2 + (y + m)x + y + 3 = 0.$$
- Nếu $y = 1$ thì $(1 + m)x = -4$, tồn tại $x$ khi $m \neq -1$.
- Nếu $y \neq 1$, phương trình có nghiệm $x$ khi $\Delta \ge 0 \iff 3y^2 + 2(4 - m)y - m^2 - 12 \le 0$:
$$\frac{m - 4 - 2\sqrt{m^2 - 2m + 13}}{3} \le y \le \frac{m - 4 + 2\sqrt{m^2 - 2m + 13}}{3}.$$
Suy ra giá trị lớn nhất của $y$ theo $m$ là $\frac{m - 4 + 2\sqrt{m^2 - 2m + 13}}{3} \le 2 \iff -2 - 2\sqrt{5} \le m \le -2 + 2\sqrt{5}$.
Kết hợp điều kiện $m \neq -1$, các giá trị nguyên $m$ thỏa mãn là $\{-6; -5; -4; -3; -2; 0; 1; 2\}$ (có $8$ giá trị nguyên, đáp án C).

*KIHIVI*

---

## Sai ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/ill-sai-o-dau.webp' | relative_url }}" alt="Minh họa Sai ở đâu?">
</figure>

Trong giờ ôn tập tích phân ở lớp 12T, thầy giáo cho bài tập trắc nghiệm:
*Cho hàm số $y = f(x)$ liên tục và là hàm số lẻ trên đoạn $[-2; 2]$. Biết $\int_{-1}^0 f(x)\,dx = -1, \; \int_{\frac{1}{2}}^1 f(-2x)\,dx = 2$. Khẳng định nào sau đây đúng?*

- **A.** $\int_0^1 f(x)\,dx = -1$;
- **B.** $\int_{\frac{1}{2}}^1 f(x)\,dx = -4$;
- **C.** $\int_{-2}^2 f(x)\,dx = 2\int_0^2 f(x)\,dx$;
- **D.** $\int_0^2 f(x)\,dx = -3$.

Bạn Nhật Khánh giải như sau:
1. Vì $f(x)$ lẻ trên $[-a; a]$ nên $\int_{-a}^0 f(x)\,dx = -\int_0^a f(x)\,dx$, suy ra $\int_0^1 f(x)\,dx = 1$ (A sai) và $\int_{-2}^2 f(x)\,dx = 0$ (C sai).
2. Từ $\int_{\frac{1}{2}}^1 f(-2x)\,dx = 2 \implies -2 = \int_{\frac{1}{2}}^1 f(2x)\,\frac{1}{2}d(2x) \implies \int_{\frac{1}{2}}^1 f(2x)\,d(2x) = -4$. Mà $\int_a^b f(x)\,dx = \int_a^b f(u)\,du$ nên $\int_{\frac{1}{2}}^1 f(x)\,dx = -4$ (B đúng).

Khi Xuân Hoài hỏi *"Đáp án D sai như thế nào?"*, Nhật Khánh lúng túng. Theo các bạn, Nhật Khánh giải đúng chưa?

*Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)*
