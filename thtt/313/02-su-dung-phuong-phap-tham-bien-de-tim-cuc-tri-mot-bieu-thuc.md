---
layout: thtt_article
title: "Sử dụng phương pháp tham biến để tìm cực trị một biểu thức"
slug: "02-su-dung-phuong-phap-tham-bien-de-tim-cuc-tri-mot-bieu-thuc"
section: "Dành cho Trung học cơ sở"
author: "Phạm Thị Việt Thái (GV THPT Hồng Lĩnh, Hà Tĩnh)"
issue: 313
month: "07"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/313/02-su-dung-phuong-phap-tham-bien-de-tim-cuc-tri-mot-bieu-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trên tạp chí Toán học và Tuổi trẻ số 303 tháng 9 năm 2002 có bài *Tìm cực trị một biểu thức bằng nhiều cách*. Bài viết này xin nêu thêm một cách giải theo một cách nhìn khác.

Giả sử cần tìm cực trị một biểu thức $Q(x)$. Để đơn giản ta chỉ xét biểu thức $Q(x)$ luôn xác định trên tập hợp số thực, nghĩa là nếu $Q(x)$ có mẫu thức thì mẫu thức luôn dương. Ta đưa thêm tham biến $t$ để xét biểu thức $f(x) = Q(x) - t$. Nếu $f(x) \ge 0$ (hoặc $f(x) \le 0$) với mọi $x$ thuộc tập xác định của $Q(x)$ và tồn tại giá trị $t_0$ để có $f(x) = 0$ (tức là có $Q(x) = t_0$) thì $t_0$ chính là giá trị nhỏ nhất (GTNN) (hoặc giá trị lớn nhất (GTLN)) của biểu thức $Q(x)$. Xin minh họa việc sử dụng phương pháp tham biến qua các ví dụ dưới đây.

**Ví dụ 1.** *Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $Q = \dfrac{x^2 + 8x + 7}{x^2 + 1}$.*

**Lời giải.** Xét
$$f(x) = Q(x) - t = \frac{x^2 + 8x + 7 - t(x^2 + 1)}{x^2 + 1}.$$
Vì $x^2 + 1 > 0$ với mọi số thực $x$ nên dấu của $f(x)$ chính là dấu của tử thức $g(x) = x^2 + 8x + 7 - t(x^2 + 1)$ hay
$$g(x) = (1 - t)x^2 + 8x + 7 - t \qquad (1)$$
Xét tam thức $g(x) = ax^2 + bx + c = a\left(x + \dfrac{b}{2a}\right)^2 + \dfrac{-\Delta}{4a}$ với $\Delta = b^2 - 4ac \qquad (*)$.
- Nếu $a = 0$ thì $g(x) = bx + c$ luôn cùng dấu khi $b = 0$ và $g(x) = 0$ khi $c = 0$.
- Nếu $a > 0$ thì $g(x) \ge 0$ với mọi $x$ khi $\Delta \le 0$ và $g(x) = 0$ chỉ khi $\Delta = 0$.
- Nếu $a < 0$ thì $g(x) \le 0$ với mọi $x$ khi $\Delta \le 0$ và $g(x) = 0$ chỉ khi $\Delta = 0$.

Áp dụng vào $(1)$ có:
$$\Delta' = 16 - (1 - t)(7 - t) = -t^2 + 8t + 9.$$
$\Delta' = 0$ khi $t = -1$ hoặc $t = 9$.
- Với $t = -1$ thì $a = 1 - t = 2 > 0$ nên $g(x) \ge 0 \Rightarrow f(x) \ge 0$, suy ra $Q(x)$ có GTNN là $-1$ và xảy ra khi $f(x) = 0 \iff g(x) = 0 \iff 2(x + 2)^2 = 0 \iff x = -2$.
- Với $t = 9$ thì $a = 1 - t = -8 < 0$ nên $g(x) \le 0 \Rightarrow f(x) \le 0$, suy ra $Q(x)$ có GTLN là $9$ và xảy ra khi $f(x) = 0 \iff g(x) = 0 \iff -2(2x - 1)^2 = 0 \iff x = 1/2$.

Như vậy phương pháp tham biến cho phép ta chuyển việc xét cực trị một biểu thức $Q(x)$ tức là xét một bất phương trình $Q(x) \ge t$ (hoặc $Q(x) \le t$) về việc xét một phương trình $\Delta(t) = 0$, nên có thể nói *phương pháp tham biến là chiếc cầu nối giữa bất phương trình và phương trình*.

Ta có thể mở rộng việc xét cực trị của biểu thức một biến $Q(x)$ sang biểu thức hai biến $Q(x, y)$ bằng phương pháp tham biến, lúc đó $f(x, y) = Q(x, y) - t$ và xét tử thức của $f(x, y)$ theo một biến nào đó sao cho tử thức luôn cùng dấu và tồn tại giá trị bằng $0$.

**Ví dụ 2.** *Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $Q = \dfrac{3y^2 - 4xy}{x^2 + y^2}$ với $(x, y)$ khác $(0, 0)$.*

**Lời giải.** Vì $x^2 + y^2$ luôn luôn dương trừ giá trị $x = y = 0$ nên dấu của $f(x, y)$ chính là dấu của tử thức $g(x, y) = 3y^2 - 4xy - t(x^2 + y^2)$ hay
$$g(x, y) = (3 - t)y^2 - 4xy - tx^2 \qquad (2)$$
Nếu $t = 3$ thì $g(x, y) = -3x^2 - 4yx$. Vì $\Delta'_x = 4y^2 \ge 0$ nên $g(x, y) = 0$ chỉ khi $y = 0, x = 0$ (đã loại trừ).

Xét $(2)$ theo biến $y$ có:
$$\Delta'_y = 4x^2 + t(3 - t)x^2 = (4 + 3t - t^2)x^2;$$
$\Delta'_y = 0$ với mọi $x$ khi $t = -1$ hoặc $t = 4$.
- Với $t = -1$ thì $a = 3 - t = 4 > 0$ nên $g(x, y) \ge 0 \Rightarrow f(x, y) \ge 0$, suy ra $Q(x, y)$ có GTNN là $-1$ và xảy ra khi $f(x, y) = 0 \iff g(x, y) = 0 \iff (2y - x)^2 = 0 \iff x = 2y \ (\ne 0)$.
- Với $t = 4$ thì $a = 3 - t = -1 < 0$ nên $g(x, y) \le 0 \Rightarrow f(x, y) \le 0$, suy ra $Q(x, y)$ có GTLN là $4$ và xảy ra khi $f(x, y) = 0 \iff g(x, y) = 0 \iff -(y + 2x)^2 = 0 \iff y = -2x \ (\ne 0)$.

Các bạn càng thấy ưu thế của phương pháp tham biến trong ví dụ sau.

**Ví dụ 3.** *Tìm $u, v$ để biểu thức $Q = \dfrac{ux + v}{x^2 + 1}$ đạt GTLN bằng $4$ và GTNN bằng $-1$.*

**Lời giải.** Đặt
$$f(x) = Q(x) - t = \frac{ux + v - t(x^2 + 1)}{x^2 + 1}.$$
Vì $x^2 + 1 > 0$ với mọi $x$ nên dấu của $f(x)$ chính là dấu của tử thức $g(x) = ux + v - t(x^2 + 1)$ hay $g(x) = -tx^2 + ux + v - t$.

Để GTLN $Q(x)$ là $t_1 = 4$ (lúc đó $a_1 = -4 < 0$) và GTNN $Q(x)$ là $t_2 = -1$ (lúc đó $a_2 = 1 > 0$) xảy ra đồng thời thì dựa vào $(*)$ phải có
$$\begin{cases} \Delta_1 = 0 \\ \Delta_2 = 0 \end{cases} \text{ hay } \begin{cases} u^2 + 16(v - 4) = 0 \\ u^2 - 4(v + 1) = 0 \end{cases} \iff \begin{cases} v = 3 \\ u^2 = 16 \end{cases}$$
nghĩa là $(u, v)$ bằng $(4, 3)$ hoặc $(-4, 3)$.

Mời các bạn áp dụng phương pháp trên (cùng các cách khác) để làm các bài tập sau:

**Bài tập 1.** Tìm GTLN, GTNN của biểu thức $Q$ sau đây:
1. $Q = \dfrac{x^2 + 4\sqrt{2}x + 3}{x^2 + 1}$
2. $Q = \dfrac{1 + x^4}{(1 + x^2)^2}$
3. $Q = (x - 2y + 1)^2 + (2x + ay + 5)^2$
4. $Q = \dfrac{x^2 - xy + y^2}{x^2 + xy + y^2}$
5. $Q = \dfrac{x + 2y + 1}{x^2 + y^2 + 7}$
6. $Q = \dfrac{2x - 1}{x^2 + x + 4}$
7. $Q = \dfrac{2x + 3}{x^2 + x + 1}$

**Bài tập 2.** Tìm $m$ để biểu thức $Q = \dfrac{x + m}{x^2 + x + 1}$ chỉ nhận giá trị thuộc $[-1; 1]$.
