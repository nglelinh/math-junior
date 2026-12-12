---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 101 – Đề bài toán 103)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-101-103"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Tri Phương – Như Hoàng – Trần Văn Hạnh"
issue: 581
month: 11
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/581/nhieu-cach-giai-cho-mot-bai-toan-101-103/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 101

*Giải phương trình nghiệm nguyên:* $$x^2 + xy - 2y + 1 = 0$$.

**Cách 1. Đưa về phương trình ước số.** Với $$x, y \in \mathbb{Z}$$ ta có:

$$x^2 + xy - 2y + 1 = 0 \Leftrightarrow x^2 - 4 + y(x-2) = -5 \Leftrightarrow (x-2)(x+y+2) = -5 \quad (*).$$

Xét $$4$$ trường hợp ước của $$-5$$:
- $$(x-2, x+y+2) = (-1, 5) \Rightarrow (x;y) = (1; 2)$$;
- $$(x-2, x+y+2) = (1, -5) \Rightarrow (x;y) = (3; -10)$$;
- $$(x-2, x+y+2) = (-5, 1) \Rightarrow (x;y) = (-3; 2)$$;
- $$(x-2, x+y+2) = (5, -1) \Rightarrow (x;y) = (7; -10)$$.

Vậy tất cả các nghiệm nguyên của phương trình là $$(1;2),\; (-3;2),\; (3;-10),\; (7;-10)$$.

**Cách 2. Đưa về phương trình ước số (nhân 4).**

$$x^2 + xy - 2y + 1 = 0 \Leftrightarrow (4x^2 + 4xy + y^2) - (y^2 + 8y + 16) = -20 \Leftrightarrow (2x+y)^2 - (y+4)^2 = -20 \Leftrightarrow (x-2)(x+y+2) = -5.$$

Đến đây giải tiếp như cách 1.

**Cách 3. Sử dụng điều kiện chính phương của biệt thức $$\Delta$$.** Xem $$x^2 + xy - 2y + 1 = 0$$ $$(1)$$ là phương trình bậc hai theo ẩn $$x$$, ta có $$\Delta = y^2 + 8y - 4$$. Để $$(1)$$ có nghiệm nguyên thì $$\Delta = k^2$$ ($$k \in \mathbb{N}$$), tức là:

$$(y+4)^2 - k^2 = 20 \Leftrightarrow (y - k + 4)(y + k + 4) = 20.$$

Do $$y-k+4 \le y+k+4$$ và cùng chẵn nên chỉ có hai trường hợp:
- TH1: $$y-k+4 = -10,\; y+k+4 = -2 \Leftrightarrow y = -10, k = 4$$. Khi đó $$x^2 - 10x + 21 = 0 \Leftrightarrow x \in \{3; 7\}$$.
- TH2: $$y-k+4 = 2,\; y+k+4 = 10 \Leftrightarrow y = 2, k = 4$$. Khi đó $$x^2 + 2x - 3 = 0 \Leftrightarrow x \in \{1; -3\}$$.

Vậy nghiệm nguyên là $$(1;2),\; (-3;2),\; (3;-10),\; (7;-10)$$.

**Cách 4. Biểu diễn ẩn này theo ẩn kia.** Phương trình tương đương $$y(2-x) = x^2 + 1$$. Với $$x=2$$ vô nghiệm. Với $$x \ne 2$$:

$$y = \frac{x^2+1}{2-x} = -x - 2 - \frac{5}{x-2}.$$

Để $$y \in \mathbb{Z}$$ thì $$x-2$$ là ước của $$5$$, suy ra $$x \in \{-3; 1; 3; 7\}$$, thu được các nghiệm $$(1;2),\; (-3;2),\; (3;-10),\; (7;-10)$$.

**Cách 5. Vận dụng định lí Viète.** Xem $$(1)$$ là phương trình bậc hai ẩn $$x$$ có hai nghiệm $$x_1, x_2 \in \mathbb{Z}$$. Theo Viète $$\begin{cases} x_1 + x_2 = -y \\ x_1 x_2 = -2y + 1 \end{cases}$$, suy ra $$x_1 x_2 - 2(x_1 + x_2) = 1 \Leftrightarrow (x_1 - 2)(x_2 - 2) = 5$$. Xét hai trường hợp $$(x_1-2, x_2-2) \in \{(-1,-5), (1,5)\}$$ ta được $$y = 2$$ (với $$x \in \{1; -3\}$$) và $$y = -10$$ (với $$x \in \{3; 7\}$$).

— *Nguyễn Tri Phương (GV THCS Nhơn Mỹ, An Nhơn, Bình Định) & Như Hoàng (Hà Nội)*

## Đề bài toán 103

*Giải phương trình:*

$$\frac{x^4 + 4}{x^2 - 2} - 5x = 0.$$

— *Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)*
