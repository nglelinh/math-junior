---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 109 – Đề bài toán 111)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-109-111"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 581
month: 11
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/581/du-lich-the-gioi-qua-cac-bai-toan-hay-109-111/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 109 (Kvant)

*Giải hệ phương trình:*

$$\begin{cases} x + \dfrac{3x - y}{x^2 + y^2} = 3 \\ y - \dfrac{x + 3y}{x^2 + y^2} = 0. \end{cases}$$

**Lời giải.**

**Cách 1.** Nhân hai vế của phương trình thứ hai với $$i$$ và cộng vào phương trình thứ nhất ta được:

$$x + iy + \frac{3x - y - (x + 3y)i}{x^2 + y^2} = 3 \Leftrightarrow x + iy + \frac{3(x - iy)}{x^2 + y^2} - \frac{i(x - iy)}{x^2 + y^2} = 3 \quad (*).$$

Đặt $$z = x + iy$$, thì $$\dfrac{1}{z} = \dfrac{x - iy}{x^2 + y^2}$$. Khi đó phương trình $$(*)$$ trở thành:

$$z + \frac{3 - i}{z} = 3 \Leftrightarrow z^2 - 3z + (3 - i) = 0.$$

Vì vậy:

$$z = \frac{3 \pm \sqrt{-3 + 4i}}{2} = \frac{3 \pm (1 + 2i)}{2},$$

hay $$z = 2 + i \Rightarrow (x;y) = (2; 1)$$, hoặc $$z = 1 - i \Rightarrow (x;y) = (1; -1)$$.

Vậy hệ phương trình có hai nghiệm $$(x;y) = (2; 1)$$ và $$(x;y) = (1; -1)$$.

**Cách 2.** Nhân phương trình thứ nhất với $$y$$ và phương trình thứ hai với $$x$$ rồi cộng lại ta được:

$$2xy + \frac{(3x-y)y - (x+3y)x}{x^2 + y^2} = 3y \Leftrightarrow 2xy - 1 = 3y.$$

Suy ra $$y \ne 0$$ và $$x = \dfrac{3y+1}{2y}$$. Thay vào phương trình thứ hai của hệ ta có:

$$\begin{aligned}
y - \frac{\dfrac{3y+1}{2y} + 3y}{\left(\dfrac{3y+1}{2y}\right)^2 + y^2} = 0 &\Leftrightarrow y\left(\frac{9y^2+6y+1}{4y^2} + y^2\right) - \frac{6y^2+3y+1}{2y} = 0 \\
&\Leftrightarrow \frac{4y^4+9y^2+6y+1}{4y} - \frac{6y^2+3y+1}{2y} = 0 \\
&\Leftrightarrow 4y^4 - 3y^2 - 1 = 0 \Leftrightarrow y^2 = 1 \Leftrightarrow y = \pm 1.
\end{aligned}$$

Với $$y = 1$$ ta có $$x = 2$$; với $$y = -1$$ ta có $$x = 1$$. Vậy hệ có hai nghiệm $$(x;y) = (2;1)$$ và $$(x;y) = (1;-1)$$. — *Như Hoàng (Hà Nội)*

## Đề bài toán 111

*Gọi $$(L)$$ là tiếp tuyến của đường tròn $$(C)$$ và $$M$$ là một điểm trên $$(L)$$. Hãy tìm quỹ tích các điểm $$P$$ thỏa mãn tính chất: tồn tại hai điểm $$R, Q$$ trên $$(L)$$ sao cho $$RM = QM$$ và tam giác $$PQR$$ nhận $$(C)$$ là đường tròn nội tiếp.* — *Khánh Hữu (Hà Nội)*
