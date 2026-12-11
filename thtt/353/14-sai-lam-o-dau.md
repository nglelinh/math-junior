---
layout: thtt_article
title: "Giải đáp bài «Có thiếu sót không?»"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển"
issue: 353
month: "11"
year: 2006
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/353/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

*(Đề đăng trên THTT số 345, tháng 3.2006)*

Các nhà "Dọn vườn toán" đều chỉ ra:

Phép biến đổi từ

$$y_0 \ne \frac{x_0^2 + m x_0 - 6}{x_0 - m} \quad \forall m \qquad (1)$$

đến $y_0 x_0 - m y_0 - x_0^2 - m x_0 + 6 \ne 0,\; \forall m$ tương đương là sai lầm dẫn đến đáp số cuối cùng của bài toán là không đúng! Lưu ý rằng phương trình (ẩn $m$): $y_0 = \dfrac{f(x_0, m)}{g(x_0, m)}$ vô nghiệm ở một trong hai khả năng: $g(x_0, m) = 0$ hoặc $f(x_0, m) - y_0 g(x_0, m) = 0$ (ẩn $m$) vô nghiệm.

Ta có thể giải lại bài toán đã cho như sau:

Điều kiện (1) tương đương với $y_0 x_0 - m y_0 - x_0^2 - m x_0 + 6 \ne 0$ với mọi $m \ne x_0$, hay phương trình ẩn $m$:

$$(-y_0 - x_0)m + x_0 y_0 - x_0^2 + 6 = 0 \qquad (2)$$

vô nghiệm hoặc nó có nghiệm $m = x_0$.

- **Trường hợp 1.** Phương trình (2) vô nghiệm, giải như cách đã trình bày, ta tìm được những điểm cần tìm trong trường hợp này là đường thẳng $y = -x$, bỏ đi hai điểm $M(\sqrt{3}; -\sqrt{3})$ và $N(-\sqrt{3}; \sqrt{3})$.
- **Trường hợp 2.** Phương trình (2) có nghiệm $m = x_0$. Điều này xảy ra khi:
  $$\begin{cases} -x_0 - y_0 \ne 0 \\ (-x_0 - y_0)x_0 + x_0 y_0 - x_0^2 + 6 = 0 \end{cases} \iff \begin{cases} x_0 \ne -y_0 \\ x_0 = \pm\sqrt{3}. \end{cases}$$
  Trường hợp này các điểm cần tìm nằm trên hai đường thẳng $x = \sqrt{3}$, bỏ điểm $M(\sqrt{3}; -\sqrt{3})$ và đường thẳng $x = -\sqrt{3}$, bỏ điểm $N(-\sqrt{3}; \sqrt{3})$.

Vậy các điểm thỏa mãn yêu cầu bài toán là các điểm nằm trên ba đường thẳng $y = -x$, $x = \sqrt{3}$, $x = -\sqrt{3}$, bỏ đi hai điểm $M(\sqrt{3}; -\sqrt{3})$ và $N(-\sqrt{3}; \sqrt{3})$.

**Những bạn có đáp án tốt hơn cả:** Nguyễn Văn Huyên, Lê Tiến Thành (Bắc Ninh); Vũ Nam Phong (Quảng Ninh); Chu Quốc Hùng (Nghệ An); Dương Văn An (Bà Rịa – Vũng Tàu).
