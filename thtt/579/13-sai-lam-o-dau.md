---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 575 – Biểu diễn bởi bao nhiêu điểm?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 579
month: 9
year: 2025
magazine_pages: "47, 43"
pages: "47, 43"
lang: vi
permalink: /thtt/579/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả có đúng không? *(Kỳ 575, tháng 5/2025)*

**Phân tích sai lầm.** Biểu thức $$\left(x + \frac{7}{2}\right)^2 + \left(y - \frac{9}{2}\right)^2 - \frac{21}{2}$$ đạt $$-\frac{21}{2}$$ khi $$x = -\frac{7}{2}$$ và $$y = \frac{9}{2}$$, nhưng cặp giá trị này không thỏa mãn điều kiện $$x^2 + y^2 + 4x - 8y + 13 = 0$$. Tương tự, hệ điều kiện để đạt $$\frac{17}{2}$$ (với $$x = -\frac{1}{2}, y = \frac{7}{2}$$) cũng vô nghiệm. Do đó cả hai kết luận về GTLN và GTNN của bạn Hữu Thắng đều sai.

**Lời giải đúng.** Từ $$P = 3x - y + 9 \Rightarrow y = 3x - P + 9$$, thế vào $$x^2 + y^2 + 4x - 8y + 13 = 0$$ ta thu được phương trình bậc hai theo $$x$$:

$$10x^2 + 2(17 - 3P)x + P^2 - 10P + 22 = 0. \quad (*)$$

Điều kiện để $$(*)$$ có nghiệm là $$\Delta' \ge 0$$:

$$(17 - 3P)^2 - 10(P^2 - 10P + 22) \ge 0 \Leftrightarrow P^2 + 2P - 69 \le 0 \Leftrightarrow -1 - \sqrt{70} \le P \le -1 + \sqrt{70}.$$

- $$\min P = -1 - \sqrt{70}$$, đạt khi $$x = \frac{-3\sqrt{70} - 20}{10}$$, $$y = 4 + \frac{\sqrt{70}}{10}$$.
- $$\max P = -1 + \sqrt{70}$$, đạt khi $$x = \frac{3\sqrt{70} - 20}{10}$$, $$y = 4 - \frac{\sqrt{70}}{10}$$.

*Người giải đáp:* Kihivi. *(Hoan nghênh các bạn Đinh Gia Kỳ, Trần Gia Phú, Vũ Đức Duy, Nguyễn Hùng Cường có lời giải đúng.)*

## Đề kỳ này: Biểu diễn bởi bao nhiêu điểm?

Trong đề kiểm tra có câu hỏi trắc nghiệm: *Nghiệm của phương trình $$\sin 4x + \sin 2x + 2\cos x = 0$$ biểu diễn trên đường tròn lượng giác bởi bao nhiêu điểm?*

A. 3 $$\qquad$$ B. 4 $$\qquad$$ C. 5 $$\qquad$$ D. 6.

Bạn Hùng chọn **C** và trình bày như sau:

$$\sin 4x + \sin 2x + 2\cos x = 0 \Leftrightarrow 2\sin 3x \cos x + 2\cos x = 0 \Leftrightarrow 2\cos x(\sin 3x + 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \cos x = 0 \\ \sin 3x = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k\pi \\ x = -\dfrac{\pi}{6} + \dfrac{k2\pi}{3} \end{array}\right. \quad (k \in \mathbb{Z}).$$

Họ nghiệm $$x = \frac{\pi}{2} + k\pi$$ biểu diễn trên đường tròn lượng giác bởi 2 điểm; họ nghiệm $$x = -\frac{\pi}{6} + \frac{k2\pi}{3}$$ biểu diễn bởi 3 điểm. Do đó nghiệm của phương trình biểu diễn bởi 5 điểm. Chọn C.

*Theo em lời giải của Hùng đã đúng chưa, nghiệm của phương trình biểu diễn trên đường tròn lượng giác bởi bao nhiêu điểm?*

*Người nêu vấn đề:* Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên).
