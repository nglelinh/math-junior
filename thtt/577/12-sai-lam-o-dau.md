---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 573 – Kết quả đã đúng chưa?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 577
month: 7
year: 2025
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/577/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Giá trị $$x$$ nào?

*(Đề đăng trên TH&TT số 573, tháng 3 năm 2025 — Kihivi)*

**Phân tích sai lầm.**
- Bạn Thái sai khi cho rằng "ba số $$a, b, c$$ là ba số hạng liên tiếp của một cấp số nhân **khi và chỉ khi** $$ac = b^2$$". Chiều thuận đúng nhưng chiều đảo sai (chẳng hạn $$a = 0, b = 0, c = 1$$ thỏa $$ac = b^2$$ nhưng không phải cấp số nhân).
- Bạn Cường sai khi khẳng định "nếu $$a, b, c$$ là cấp số nhân và $$a = b$$ thì công bội $$q = 1$$" (chẳng hạn $$a = b = c = 0$$ có thể lấy công bội $$q = 2$$).

**Lời giải đúng.** Nếu $$x^2 + x - 2,\; x^2 + x - 2,\; 2x^2 + 4x$$ là ba số hạng liên tiếp của một cấp số nhân thì

$$(x^2 + x - 2)^2 = (x^2 + x - 2)(2x^2 + 4x) \Leftrightarrow (x^2 + x - 2)(x^2 + 3x + 2) = 0 \Leftrightarrow x \in \{-2; -1; 1\}.$$

Thử lại:
- Với $$x = -2$$: ba số là $$0, 0, 0$$ (cấp số nhân, thỏa mãn).
- Với $$x = -1$$: ba số là $$-2, -2, -2$$ (cấp số nhân, thỏa mãn).
- Với $$x = 1$$: ba số là $$0, 0, 6$$ (không là cấp số nhân, loại).

Vậy có hai giá trị thỏa mãn là $$x = -2$$ và $$x = -1$$. *(Hoan nghênh bạn Nguyễn Hùng Cường, Bình Định đã phát hiện sai lầm và giải đúng).*

## Kết quả đã đúng chưa?

*Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)*

Trong đề kiểm tra có câu hỏi trắc nghiệm:

*Tìm tất cả số thực $$m$$ sao cho $$\dfrac{4^a}{4^a + m} + \dfrac{4^b}{4^b + m} = 1$$ với mọi $$a, b$$ thỏa mãn $$a + b = 1$$.*

- **A.** $$m = \pm 2$$
- **B.** $$m = 4$$
- **C.** $$m = 2$$
- **D.** $$m = 16$$

**Lời giải của bạn Minh:** Vì $$b = 1 - a$$ nên

$$\frac{4^a}{4^a + m} + \frac{4^{1-a}}{4^{1-a} + m} = 1 \Leftrightarrow \frac{4 + m\cdot 4^a + 4 + m\cdot 4^{1-a}}{4 + m\cdot 4^a + m\cdot 4^{1-a} + m^2} = 1 \Leftrightarrow m^2 = 4 \Leftrightarrow m = \pm 2.$$

Bạn Minh chọn **A**. Theo bạn, kết quả Minh chọn đã đúng chưa?
