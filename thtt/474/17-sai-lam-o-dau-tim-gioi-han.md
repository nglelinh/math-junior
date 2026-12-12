---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Tìm max, min» (Số 470) & Tìm giới hạn!"
slug: 17-sai-lam-o-dau-tim-gioi-han
section: "Sai lầm ở đâu?"
author: "Kihivi & Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 474
month: "12"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/474/17-sai-lam-o-dau-tim-gioi-han/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Tìm max, min
*(Đề đăng trên TH&TT số 470, tháng 8 năm 2016)*

**Phân tích.** Bạn học sinh đó mắc sai lầm khi kết luận $\max\limits_{(-\infty; +\infty)} y = 1$. Vì từ $\lim\limits_{x \to \pm\infty} \dfrac{x^2 - 1}{x^2 + 1} = 1$ và bảng biến thiên của hàm số ta suy ra với $x \in \mathbb{R}$ ta có $-1 \le y < 1$, $y = -1$ tại $x = 0$, không tồn tại $x_0$ để $y(x_0) = 1$. Vậy ta phải kết luận $\min y = -1$ và hàm số không có giá trị lớn nhất.

**Lời giải đúng.** Tập xác định: $\mathbb{R}$.

$$y' = \frac{4x}{(x^2 + 1)^2}; \quad y' = 0 \Leftrightarrow x = 0; \quad y(0) = -1; \quad \lim_{x \to \pm\infty} \frac{x^2 - 1}{x^2 + 1} = 1.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-20-bbt-sai-lam.svg' | relative_url }}" alt="Bảng biến thiên hàm số y = (x^2 - 1)/(x^2 + 1)">
  <figcaption>Bảng biến thiên của $y = \dfrac{x^2 - 1}{x^2 + 1}$</figcaption>
</figure>

Vậy $\min y = -1$ khi $x = 0$, hàm số không có giá trị lớn nhất.

*Nhận xét.* *(Tòa soạn tuyên dương các bạn phân tích đúng sai lầm và đưa ra lời giải đúng ở Hà Nội, Vĩnh Phúc, Đồng Tháp.)* — **Kihivi**

## Bài kỳ này: Tìm giới hạn!

Trong giờ bài tập tính giới hạn hàm số ở lớp 11A1, thầy giáo gọi bạn *Văn* lên bảng tính giới hạn sau:

$$\lim_{x \to -\infty} (2x + 1)\sqrt{\frac{2x + 3}{x^3 + x + 1}}.$$

Bạn *Văn* đã làm như sau:

$$\lim_{x \to -\infty} (2x + 1)\sqrt{\frac{2x + 3}{x^3 + x + 1}} = \lim_{x \to -\infty} \sqrt{\frac{(2x + 1)^2(2x + 3)}{x^3 + x + 1}}$$

$$= \lim_{x \to -\infty} \sqrt{\frac{x^3\left(2 + \dfrac{1}{x}\right)^2\left(2 + \dfrac{3}{x}\right)}{x^3\left(1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}\right)}} = \lim_{x \to -\infty} \sqrt{\frac{\left(2 + \dfrac{1}{x}\right)^2\left(2 + \dfrac{3}{x}\right)}{1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}}} = \sqrt{8} = 2\sqrt{2}.$$

Thầy giáo yêu cầu các bạn ở dưới lớp nhận xét. Cả lớp xôn xao, râm ran “đúng”, “sai”, “chưa chắc”,….

*Các em hãy đưa ra nhận xét đúng đắn nhất cho lời giải trên giúp các bạn lớp 11A1 nhé!*

*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
