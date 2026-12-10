---
layout: thtt_article
title: "Một cách chứng minh công thức Héron bằng kiến thức PTCS"
slug: "10-chung-minh-cong-thuc-heron"
section: "Dành cho các bạn Trung học cơ sở"
author: "Trần Lương Công Khanh (Sở Giáo dục và Đào tạo Bình Thuận)"
issue: 210
month: 12
year: 1994
magazine_pages: "16"
lang: vi
permalink: /thtt/210/10-chung-minh-cong-thuc-heron/
---

1) Chúng ta biết rằng có thể tính diện tích $S$ của một tam giác với độ dài ba cạnh là $a, b, c$ theo công thức Héron:
$$S = \sqrt{p(p - a)(p - b)(p - c)} \tag{1}$$
trong đó $p = \dfrac{a + b + c}{2}$ là nửa chu vi.

Trong sách Hình học lớp 10 do GS Trần Văn Hạo chủ biên, NXBGD xuất bản, công thức $(1)$ được chứng minh nhờ một số hệ thức lượng trong tam giác. Phần lớn các hệ thức lượng này lại được chứng minh bằng công cụ vectơ.

Sau đây là một cách chứng minh công thức $(1)$ chỉ bằng kiến thức PTCS.

2) Trong tam giác $ABC$, tồn tại một đỉnh mà chân đường cao hạ từ đỉnh đó thuộc cạnh đối diện. Không mất tổng quát, giả sử đỉnh đó là $A$. Gọi $AH = h_a$ là đường cao của tam giác $ABC$. Ta có:
$$BH + HC = BC. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-10-h1.svg' | relative_url }}" alt="Hình chứng minh công thức Héron: Tam giác ABC với đường cao AH = ha">
  <figcaption>Tam giác $ABC$ với đường cao $AH = h_a$</figcaption>
</figure>

Đặt $BH = x$ ($0 \le x \le a$). Từ $(2)$ ta có $HC = a - x$. Áp dụng định lý Pythagore cho các tam giác vuông $AHB$ và $AHC$, ta có hệ:
$$\begin{cases} h_a^2 + x^2 = c^2 & (3) \\ h_a^2 + (a - x)^2 = b^2 & (4) \end{cases}$$

Lấy $(3)$ trừ $(4)$ vế theo vế, ta được:
$$2ax - a^2 = c^2 - b^2 \Rightarrow x = \frac{a^2 - b^2 + c^2}{2a}. \tag{5}$$

Thay $(5)$ vào $(3)$, ta được:
$$\begin{aligned}
&h_a^2 + \left(\frac{a^2 - b^2 + c^2}{2a}\right)^2 = c^2 \\
\Rightarrow\;& h_a^2 = \left(c + \frac{a^2 - b^2 + c^2}{2a}\right)\left(c - \frac{a^2 - b^2 + c^2}{2a}\right) \\
&= \frac{2ac + a^2 - b^2 + c^2}{2a}\cdot\frac{2ac - a^2 + b^2 - c^2}{2a} \\
&= \frac{(a + c)^2 - b^2}{2a}\cdot\frac{b^2 - (a - c)^2}{2a} \\
&= \frac{(a + c + b)(a + c - b)(b + a - c)(b - a + c)}{4a^2}.
\end{aligned}$$

Vì $p$ là nửa chu vi của tam giác nên $a + b + c = 2p$, $a + c - b = 2(p - b)$, $b + a - c = 2(p - c)$, $b - a + c = 2(p - a)$. Do đó:
$$h_a^2 = \frac{4p(p - a)(p - b)(p - c)}{a^2} \Rightarrow h_a = \frac{2}{a}\sqrt{p(p - a)(p - b)(p - c)}. \tag{6}$$

Vậy, diện tích của tam giác $ABC$ là:
$$S = \frac{1}{2}ah_a = \sqrt{p(p - a)(p - b)(p - c)}.$$

Công thức $(1)$ đã được chứng minh.

3) Công thức $(6)$ thu được nhờ đặt thêm ẩn số $x$ và giải hệ $2$ phương trình với $2$ ẩn $h_a$ và $x$.

Từ $(6)$, bằng cách thay đổi vai trò của $a, b, c$, ta được:
$$h_b = \frac{2}{b}\sqrt{p(p - a)(p - b)(p - c)}, \qquad h_c = \frac{2}{c}\sqrt{p(p - a)(p - b)(p - c)}.$$

Rất mong được đọc bài của các bạn trong những số báo sau với một cách chứng minh công thức $(1)$ bằng công cụ sơ cấp hơn.
