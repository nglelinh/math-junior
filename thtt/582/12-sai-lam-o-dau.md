---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 578 – Lời giải có đúng không?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Trần Đức Phương"
issue: 582
month: 12
year: 2025
magazine_pages: "47, 18"
pages: "47, 18"
lang: vi
permalink: /thtt/582/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả đã đúng chưa? *(Đề đăng trên TH&TT số 578, tháng 8 năm 2025)*

**Phân tích.** Ta thấy rằng đẳng thức $$\left(x + \dfrac{7}{2}\right)^2 + \left(y - \dfrac{9}{2}\right)^2 - \dfrac{21}{2} = -\dfrac{21}{2}$$ xảy ra khi $$x = -\dfrac{7}{2},\; y = \dfrac{9}{2}$$. Tuy nhiên $$(x;y) = \left(-\dfrac{7}{2}; \dfrac{9}{2}\right)$$ không thỏa mãn điều kiện $$x^2 + y^2 + 4x - 8y + 13 = 0$$ $$(*)$$, nên đẳng thức $$P = -\dfrac{21}{2}$$ không xảy ra. Tương tự, $$P = \dfrac{17}{2}$$ cũng không xảy ra. Kết luận về giá trị nhỏ nhất và giá trị lớn nhất của bạn Hữu Thắng đều không đúng.

**Lời giải đúng.** Từ $$P = 3x - y + 9$$ ta có $$y = 3x - P + 9$$, thế vào $$(*)$$ thu được:

$$10x^2 + 2(17 - 3P)x + P^2 - 10P + 22 = 0 \quad (*).$$

Phương trình bậc hai ẩn $$x$$ có nghiệm khi và chỉ khi:

$$(17 - 3P)^2 - 10(P^2 - 10P + 22) \ge 0 \Leftrightarrow P^2 + 2P - 69 \le 0 \Leftrightarrow -1 - \sqrt{10} \le P \le -1 + \sqrt{10}.$$

- $$\min P = -1 - \sqrt{10}$$, đạt được khi $$x = \dfrac{-3\sqrt{10} - 20}{10},\; y = 4 + \dfrac{\sqrt{10}}{10}$$.
- $$\max P = -1 + \sqrt{10}$$, đạt được khi $$x = \dfrac{3\sqrt{10} - 20}{10},\; y = 4 - \dfrac{\sqrt{10}}{10}$$.

— *Kihivi*

## Lời giải có đúng không?

**Bài toán.** *Trong hệ tọa độ $$Oxy$$, cho bất phương trình $$2x + y \ge 2$$ có miền nghiệm $$(H)$$. Dựng hình vuông $$ABCO$$ có cạnh $$a$$ nằm trong góc phần tư thứ nhất ($$x \ge 0, y \ge 0$$). Tìm $$a$$ để diện tích phần chung giữa miền nghiệm $$(H)$$ và miền hình vuông $$ABCO$$ bằng $$\dfrac{1}{4}$$.*

**Một học sinh đã giải bài toán như sau:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art12-fig01.svg' | relative_url }}" alt="Hình vẽ minh họa miền nghiệm 2x + y >= 2 và hình vuông ABCO">
</figure>

Miền nghiệm của bất phương trình $$2x + y \ge 2$$ là nửa mặt phẳng không bị gạch kể cả đường thẳng $$d: 2x+y=2$$. Diện tích phần chung giữa miền nghiệm $$(H)$$ và miền hình vuông $$ABCO$$ là:

$$S = S_{ABCO} - S_{\triangle OEF} = OA^2 - \frac{1}{2}OE \cdot OF = a^2 - \frac{1}{2} \cdot 1 \cdot 2 = a^2 - 1.$$

Vậy $$a^2 - 1 = \dfrac{1}{4} \Leftrightarrow a^2 = \dfrac{5}{4} \Leftrightarrow a = \dfrac{\sqrt{5}}{2}$$.

*Theo em lời giải trên có đúng không?* — *Trần Đức Phương (GV THPT Giao Thủy, Ninh Bình)*
