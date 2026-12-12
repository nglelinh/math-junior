---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 514 (Điều kiện để có cực tiểu!) & Sai ở đâu?"
slug: "13-sai-lam-o-dau-dieu-kien-de-co-cuc-tieu"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Khắc Toàn (Hải Phòng)"
issue: 518
month: 8
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/518/13-sai-lam-o-dau-dieu-kien-de-co-cuc-tieu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: ĐIỀU KIỆN ĐỂ CÓ CỰC TIỂU!
*(Đề đăng trên TH&TT số 514, tháng 4 năm 2020)*

**Phân tích.** Nếu $\begin{cases} f'(x_0) = 0 \\ f''(x_0) > 0 \end{cases}$ thì $x = x_0$ là điểm cực tiểu của hàm số $f(x)$ nhưng điều ngược lại không đúng. Do đó lời giải của bạn *Vân* bị sai.

**Lời giải đúng.**

Hàm số có tập xác định $\mathbb{R}$ và
$$f'(x) = 4(m + 1)x^3 + 9mx^2.$$
- Nếu $m = -1$ thì hàm số trở thành
$$f(x) = -3x^3 + 2022$$
có $f'(x) = -9x^2 \le 0, \forall x \in \mathbb{R}$ nên $f(x)$ không có cực trị.
- Nếu $m = 0$ thì hàm số trở thành
$$f(x) = x^4 + 2020$$
có $f'(x) = 4x^3, \forall x \in \mathbb{R}$ nên dễ kiểm tra thấy $f(x)$ có cực tiểu tại $x = 0$.
- Xét $x \ne 0$ và $m \ne 0, m \ne -1$. Khi đó
$$f'(x) = x^2\bigl(4(m + 1)x + 9m\bigr).$$
Lúc này $f'(x) = 0 \Leftrightarrow x = 0, x = \frac{-9m}{4(m + 1)}$.

Lập bảng biến thiên ta thấy $f(x)$ chỉ có một điểm cực trị $x = \frac{-9m}{4(m + 1)} \ne 0$ ($f'(x)$ đổi dấu khi $x$ chạy qua $x = \frac{-9m}{4(m + 1)}$ nhưng không đổi dấu khi $x$ chạy qua $x = 0$).

Vậy hàm số đã cho đạt cực tiểu tại $x = 0$ khi và chỉ khi $m = 0$.

*Nhận xét:* Tuyên dương hai bạn đã phát hiện ra sai lầm trong lời giải của bạn *Vân*, đó là các bạn: *Lê Ngô Nhật Huy* (Bến Tre) và *Ngô Văn Minh Thắng* (Hà Nội). — *KIHIVI*

## SAI Ở ĐÂU?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/photo-13-sai-o-dau.webp' | relative_url }}" alt="Minh họa Sai ở đâu?">
</figure>

Thầy giáo gọi *An* lên bảng làm một bài toán ôn tập thi vào lớp 10 như sau:

*Tìm giá trị lớn nhất của biểu thức:*
$$\frac{x}{x^2 + 4} \quad \text{với } x \ge 3.$$

Lời giải của *An* như sau:

Ta có: $\frac{x}{x^2 + 4} = \frac{1}{x + \frac{4}{x}}$ (do $x \ge 3$).

Theo bất đẳng thức Cauchy ta có:
$$x + \frac{4}{x} \ge 2\sqrt{4} = 4 \Rightarrow \frac{1}{x + \frac{4}{x}} \le \frac{1}{4} \quad \text{hay} \quad \frac{x}{x^2 + 4} \le \frac{1}{4}.$$
Dấu "$=$" xảy ra $\Leftrightarrow x = \frac{4}{x} \Leftrightarrow x = \pm 2$ loại (do $x \ge 3$).

Vậy biểu thức $\frac{x}{x^2 + 4}$ không có giá trị lớn nhất với $x \ge 3$.

*Các bạn thấy lời giải của An có đúng không? Lời giải của bạn thế nào?*

*NGUYỄN KHẮC TOÀN (36 Đào Nhuận, Hải Phòng)*
