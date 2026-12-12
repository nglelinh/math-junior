---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 113 – Đề bài toán 115)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-113-115"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 585
month: 3
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/585/du-lich-the-gioi-qua-cac-bai-toan-hay-113-115/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>
## Giải bài toán 113

**BÀI TOÁN 113 (IMO 1968).** *Cho hệ phương trình với $$x_1, x_2, \dots, x_n$$ là các ẩn số:*

$$\begin{cases}
ax_1^2 + bx_1 + c = x_2 \\
ax_2^2 + bx_2 + c = x_3 \\
\dots \\
ax_{n-1}^2 + bx_{n-1} + c = x_n \\
ax_n^2 + bx_n + c = x_1
\end{cases}$$

*trong đó $$a, b, c$$ là các số thực và $$a \ne 0$$. Chứng minh rằng:*
*a) hệ không có nghiệm thực nếu $$(b - 1)^2 - 4ac < 0$$.*
*b) hệ có một nghiệm duy nhất nếu $$(b - 1)^2 - 4ac = 0$$.*
*c) hệ có hơn một nghiệm thực nếu $$(b - 1)^2 - 4ac > 0$$.*

**Lời giải.** Trước hết ta xét trường hợp $$a > 0$$. Xét tam thức bậc hai $$f(t) = at^2 + (b - 1)t + c$$.

Biến đổi hệ đã cho thành hệ tương đương:

$$\begin{cases}
ax_1^2 + (b - 1)x_1 + c = x_2 - x_1 \\
ax_2^2 + (b - 1)x_2 + c = x_3 - x_2 \\
\dots \\
ax_n^2 + (b - 1)x_n + c = x_1 - x_n
\end{cases} \quad (1).$$

Đặt $$y_1 = x_2 - x_1$$, $$y_2 = x_3 - x_2$$, $$\dots$$, $$y_n = x_1 - x_n$$, thì hệ $(1)$ có thể viết dưới dạng $$y_i = f(x_i), \; i = 1, 2, \dots, n$$ $(2)$, và ta luôn có $$y_1 + y_2 + \dots + y_n = 0$$ $(3)$.

a) Nếu $$(b - 1)^2 - 4ac < 0$$ thì $$\Delta < 0$$, suy ra $$f(t) > 0, \; \forall t \in \mathbb{R}$$ (do $$a > 0$$), mâu thuẫn với $(3)$. Vì vậy hệ không thể có nghiệm thực.

b) Nếu $$(b - 1)^2 - 4ac = 0$$ thì $$f(t)$$ có nghiệm duy nhất $$t_0 = \dfrac{1 - b}{2a}$$ và $$f(t) > 0$$ khi $$t \ne t_0$$. Từ $(2)$ ta có $$y_i \ge 0$$ với mọi $$i$$, nên $(3)$ chỉ xảy ra khi $$y_1 = y_2 = \dots = y_n = 0$$, tức $$f(x_i) = 0$$ với mọi $$i$$, hay $$x_1 = x_2 = \dots = x_n = \dfrac{1 - b}{2a}$$. Vậy hệ có nghiệm duy nhất.

c) Nếu $$(b - 1)^2 - 4ac > 0$$ thì $$f(t)$$ có hai nghiệm phân biệt:

$$t_1 = \frac{1 - b - \sqrt{(b - 1)^2 - 4ac}}{2a}, \qquad t_2 = \frac{1 - b + \sqrt{(b - 1)^2 - 4ac}}{2a}.$$

Rõ ràng hệ được nghiệm đúng khi $$x_1 = x_2 = \dots = x_n = t_1$$ hoặc $$x_1 = x_2 = \dots = x_n = t_2$$, nên hệ có ít nhất hai nghiệm thực.

Trường hợp $$a < 0$$ được xét tương tự.

*Nhận xét:* Hoan nghênh bạn Vũ Đức Duy (phường Bình Lợi Trung, TP. Hồ Chí Minh) và bạn Nguyễn Hùng Cường (phường An Nhơn, Gia Lai) đã có lời giải đúng cho bài toán này. — **Như Hoàng (Hà Nội)**

---

## Đề bài toán 115

**BÀI TOÁN 115.** *Tìm tất cả các số tự nhiên $$a, b, c$$ khác $0$ sao cho các nghiệm của các phương trình:*

$$x^2 - 2ax + b = 0; \qquad x^2 - 2bx + c = 0; \qquad x^2 - 2cx + a = 0$$

*đều là số tự nhiên.*

*Khánh Hữu (Hà Nội)*
