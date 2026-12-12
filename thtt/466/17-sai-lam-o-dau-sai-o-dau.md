---
layout: thtt_article
title: "Giải đáp «Phương trình Lôgarit có hai đáp án?» (Số 462) & Sai ở đâu?"
slug: 17-sai-lam-o-dau-sai-o-dau
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 466
month: "04"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/466/17-sai-lam-o-dau-sai-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Phương trình Lôgarit có hai đáp án?

*(Đề đăng trên TH&TT số 462, tháng 12 năm 2015)*

**Nhận xét.** 1) Bạn *Bình* đã sai ở bước biến đổi:

$$\frac{3}{2}\log_{\frac{1}{4}}(x + 2)^2 = \log_{\frac{1}{4}}\left((x + 2)^2\right)^{\frac{3}{2}} = \log_{\frac{1}{4}}(x + 2)^3$$

vì với ĐK $\begin{cases} x \ne -2 \\ -6 < x < 4 \end{cases}$ thì $x + 2 < 0$, do đó $(x + 2)^3 < 0$. Khi đó $\log_{\frac{1}{4}}(x + 2)^3$ không có nghĩa.

Cần nhớ rằng công thức: $\alpha\log_a x = \log_a x^\alpha$ chỉ đúng với điều kiện $x > 0$.

Còn cách giải của bạn *Phương* đúng vì bạn đã thực hiện phép biến đổi chính xác:

$$\frac{3}{2}\log_{\frac{1}{4}}(x + 2)^2 = 3\log_{\frac{1}{4}}|x + 2|.$$

Và bạn *Phương* đã tìm đúng được nghiệm của PT đã cho là $x = 2$ và $x = 1 - \sqrt{33}$. Tuy nhiên bạn *Phương* đã viết nhầm $-2 < x < 4$ thành $-2 < x < -4$ ở hai phép biến đổi cuối.

2) Các bạn ở Hà Nội, Nam Định, Hải Dương, Hưng Yên, Nghệ An đã tìm đúng sai lầm và gửi bài sớm về Tòa soạn.

*KIHIVI*

## Sai ở đâu?

Trong giờ bài tập ứng dụng tích phân để tính diện tích hình phẳng ở lớp 12A3, Thầy giáo có nêu bài tập sau: *Tính diện tích hình phẳng giới hạn bởi các đường $y = x^2 - 2x - 2$ và $y = \dfrac{4 - x}{x - 2}$.*

Sau khi ghi bài tập trên bảng, bạn *Tính* liền xung phong lên bảng giải. Sau đây là lời giải của bạn *Tính*:

Phương trình hoành độ giao điểm của hai đường $y = x^2 - 2x - 2$ và $y = \dfrac{4 - x}{x - 2}$ là:

$$x^2 - 2x - 2 = \frac{4 - x}{x - 2} \Leftrightarrow (x^2 - 2x - 2)(x - 2) = 4 - x \quad (x \ne 2)$$

$$\Leftrightarrow x^3 - 4x^2 + 3x = 0 \Leftrightarrow x(x^2 - 4x + 3) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 1 \\ x = 3 \end{array}\right.$$

Diện tích hình phẳng cần tìm là:

$$S = \int_0^1 \left|x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right|dx + \int_1^3 \left|x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right|dx$$

$$= \left|\int_0^1 \left(x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right)dx\right| + \left|\int_1^3 \left(x^2 - 2x - 2 - \frac{4 - x}{x - 2}\right)dx\right|$$

$$= \left|\int_0^1 \left(x^2 - 2x - 1 - \frac{2}{x - 2}\right)dx\right| + \left|\int_1^3 \left(x^2 - 2x - 1 - \frac{2}{x - 2}\right)dx\right|$$

$$= \left|\left.\left(\frac{x^3}{3} - x^2 - x - 2\ln|x - 2|\right)\right|_0^1\right| + \left|\left.\left(\frac{x^3}{3} - x^2 - x - 2\ln|x - 2|\right)\right|_1^3\right|$$

$$= \left|\frac{-5}{3} + 2\ln 2\right| + \left|-3 + \frac{5}{3}\right| = 3 - \ln 4\text{ (đvdt).}$$

Sau khi bài giải được trình bày xong, cả lớp đều công nhận lời giải trên là đúng. Thầy giáo khẳng định lời giải trên chưa đúng. Các bạn hãy chỉ giúp các bạn lớp 12A3 chỗ sai của lời giải trên!

*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
