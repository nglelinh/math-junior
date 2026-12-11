---
layout: thtt_article
title: "Tìm tập hợp các điểm không thuộc đồ thị họ hàm số (Cm)"
slug: "07-giai-dap-thac-mac"
section: "Giải đáp thắc mắc"
author: "Ngọc Thảo"
issue: 370
month: "04"
year: 2008
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/370/07-giai-dap-thac-mac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/photos/banner-giai-dap-thac-mac.webp' | relative_url }}" alt="Chuyên mục Giải đáp thắc mắc">
</figure>

**CÂU HỎI** *(Hoàng Vũ Diễm My, 12A2, THPT Chu Văn An, Q. Tây Hồ, Hà Nội)*:

Cho hàm số

$$y = \frac{x^2 - (2m + 3)x + m + 3}{x - m} \qquad (C_m)$$

Tìm tập hợp các điểm trên mặt phẳng toạ độ sao cho không có đồ thị nào của họ $(C_m)$ đi qua.

**TRẢ LỜI:**

Giả sử với mọi $m$, đồ thị $(C_m)$ không đi qua điểm có toạ độ $(x; y)$, thế thì PT với ẩn số $m$ sau đây vô nghiệm:

$$y = \frac{x^2 - (2m + 3)x + m + 3}{x - m} \qquad (1)$$

Với $m \ne x$, PT có thể viết thành:

$$m(y - 2x + 1) - xy + x^2 - 3x + 3 = 0 \qquad (2)$$

PT (1) vô nghiệm trong hai trường hợp sau:

1. PT (2) ẩn $m$ vô nghiệm, khi đó:

$$\begin{cases} y - 2x + 1 = 0 \\ -xy + x^2 - 3x + 3 \ne 0. \end{cases}$$

Giải ra, ta được $\begin{cases} y = 2x - 1 \\ x \ne -3, \; x \ne 1. \end{cases}$

2. PT (2) có nghiệm duy nhất $m = x$, khi đó:

$$\begin{cases} y - 2x + 1 \ne 0 \\ x(y - 2x + 1) - xy + x^2 - 3x + 3 = 0. \end{cases}$$

Giải ra, ta được $\begin{cases} x = 1 \\ y \ne 1 \end{cases}$ hoặc $\begin{cases} x = -3 \\ y \ne -7. \end{cases}$ *(Lưu ý: từ $-x^2 - 2x + 3 = 0 \Leftrightarrow x = 1$ hoặc $x = -3$, kết hợp $y \ne 2x - 1$.)*

Vậy tập hợp các điểm $(x; y)$ mà đồ thị $(C_m)$ không đi qua là tập hợp các điểm thuộc ba đường thẳng $y = 2x - 1$, $x = -3$, $x = 1$ trừ hai giao điểm $(1; 1)$ và $(-3; -7)$ của chúng.
