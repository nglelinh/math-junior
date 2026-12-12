---
layout: thtt_article
title: "Giải đáp «Sai ở đâu?» (Số 466) & Tìm Max, Min"
slug: 12-sai-lam-o-dau-tim-max-min
section: "Sai lầm ở đâu?"
author: "Kihivi & Thân Văn Dự (GV THPT Lạng Giang Số 1, Lạng Giang, Bắc Giang)"
issue: 470
month: "08"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/470/12-sai-lam-o-dau-tim-max-min/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu?
*(Đề đăng trên TH&amp;TT số 466, tháng 4 năm 2016)*

**Nhận xét.** Lời giải đã sai ở chỗ Bạn Bình đã sai ở chỗ tích phân

$$S = \int_1^3 \left(x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right)dx$$

không tồn tại, vì hàm số $y = \dfrac{4 - x}{x - 2}$ không liên tục trên đoạn $[1; 3]$. Về mặt hình học thì hình phẳng giới hạn bởi hai đường $y = x^2 - 2x - 2$ và $y = \dfrac{4 - x}{x - 2}$ được thể hiện như hình vẽ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/sai-lam-do-thi.svg' | relative_url }}" alt="Đồ thị hai hàm số y = x^2 - 2x - 2 và y = (4-x)/(x-2)">
</figure>

**Lời giải đúng:** Phương trình hoành độ giao điểm của hai đường $y = x^2 - 2x - 2$ và $y = \dfrac{4 - x}{x - 2}$ là

$$x^2 - 2x - 2 = \frac{4 - x}{x - 2} \Leftrightarrow (x^2 - 2x - 2)(x - 2) = 4 - x \quad (x \ne 2)$$

$$\Leftrightarrow x^3 - 4x^2 + 3x = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 1 \\ x = 3. \end{array}\right.$$

Do hàm số $y = \dfrac{4 - x}{x - 2}$ không liên tục trên đoạn $[1; 3]$, nên diện tích hình phẳng cần tìm là

$$S = \int_0^1 \left|x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right|dx = \left|\int_0^1 \left(x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right)dx\right|$$

$$= \left|\left.\left(\frac{x^3}{3} - x^2 - x - 2\ln|x - 2|\right)\right|_0^1\right| = \left|\frac{-5}{3} + 2\ln 2\right| = \frac{5}{3} - \ln 4 \text{ (đvdt)}.$$

Tòa soạn ghi nhận các bạn đã tìm đúng sai lầm và gửi bài sớm (Hà Nội, Bến Tre).

**Kihivi**

---

## Tìm Max, Min

Trong giờ bài tập toán, thầy giáo yêu cầu học sinh làm bài toán: *Tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số $y = \dfrac{x^2 - 1}{x^2 + 1}$.*

Một học sinh đã lên bảng trình bày lời giải như sau:

Tập xác định: $\mathbb{R}$.

$$y' = \frac{4x}{(x^2 + 1)^2};\; y' = 0 \Leftrightarrow x = 0;$$

$$y(0) = -1;\quad \lim_{x \to \pm\infty} \frac{x^2 - 1}{x^2 + 1} = 1.$$

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số y = (x^2 - 1)/(x^2 + 1)">
</figure>

Vậy $\max y = 1,\; \min y = -1$.

**Lời giải trên có đúng không, nếu không bạn sẽ giải bài toán trên thế nào?**

**Thân Văn Dự** *(GV THPT Lạng Giang Số 1, Lạng Giang, Bắc Giang)*
