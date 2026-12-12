---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 97 – Đề bài toán 99)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-97-99"
section: "Nhiều cách giải cho một bài toán"
author: "Như Hoàng – Nguyễn Hữu Văn – Hoàng Thành Đạt"
issue: 577
month: 7
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/577/nhieu-cach-giai-cho-mot-bai-toan-97-99/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 97

**Đề bài** *(HSG Toán 9 quận 3, TP. Hồ Chí Minh, năm học 2024–2025).* Cho $$a, b > 0$$ thỏa mãn $$a^2 + b^2 = 6$$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{2ab}{a + b + 1}.$$

**Cách 1.** Có $$(a+b)^2 \le 2(a^2+b^2) = 12 \Rightarrow a + b \le 2\sqrt{3}$$ và $$4ab \le (a+b)^2$$. Do đó

$$P \le \frac{(a+b)^2}{2(a+b+1)} = \frac{(a+b - 2\sqrt{3})\left[11(a+b) - (2\sqrt{3} - 12)\right]}{22(a+b+1)} + \frac{6(2\sqrt{3}-1)}{11} \le \frac{6(2\sqrt{3}-1)}{11}.$$

Đẳng thức khi $$a = b = \sqrt{3}$$.

**Cách 2.** Viết $$a + b = \sqrt{2ab + 6} \le 2\sqrt{3}$$ rồi tách $$P - \dfrac{6(2\sqrt{3}-1)}{11}$$ thành nhân tử $$(\sqrt{2ab+6} - 2\sqrt{3})$$:

$$P = \frac{(\sqrt{2ab+6} - 2\sqrt{3})(11\sqrt{2ab+6} + 10\sqrt{3} + 6)}{11(\sqrt{2ab+6} + 1)} + \frac{6(2\sqrt{3}-1)}{11} \le \frac{6(2\sqrt{3}-1)}{11}.$$

**Cách 3.** Đặt $$t = \sqrt{2ab + 6} \le 2\sqrt{3}$$:

$$P = \frac{t^2 - 6}{t + 1} = t - 1 - \frac{5}{t + 1} \le 2\sqrt{3} - 1 - \frac{5}{2\sqrt{3} + 1} = \frac{6(2\sqrt{3}-1)}{11}.$$

**Cách 4.** Thay $$2ab = (a+b)^2 - 6$$ với $$t = a + b \le 2\sqrt{3}$$:

$$P = \frac{(a+b)^2 - 6}{a + b + 1} = (a+b) - 1 - \frac{5}{a + b + 1} \le 2\sqrt{3} - 1 - \frac{5}{2\sqrt{3} + 1} = \frac{6(2\sqrt{3}-1)}{11}.$$

**Cách 5.** Đánh giá nghịch đảo của $$P$$:

$$\frac{a+b+1}{ab} = \left(\frac{1}{a} + \frac{1}{b}\right) + \frac{1}{ab} \ge \frac{4}{a+b} + \frac{4}{(a+b)^2} \ge \frac{4}{2\sqrt{3}} + \frac{4}{12} = \frac{2\sqrt{3}+1}{3} \Rightarrow P \le \frac{6(2\sqrt{3}-1)}{11}.$$

**Cách 6.** Với $$t = a + b \in (0; 2\sqrt{3}]$$, tam thức bậc hai $$f(t) = t^2 - Pt - P - 6$$ có nghiệm thuộc $$(0; 2\sqrt{3}]$$, từ đó suy ra $$\max P = \dfrac{6(2\sqrt{3}-1)}{11}$$.

**Cách 7.** Khảo sát hàm số $$f(t) = \dfrac{t^2 - 6}{t + 1}$$ trên $$(0; 2\sqrt{3}]$$: $$f'(t) = \dfrac{t^2 + 2t + 6}{(t+1)^2} > 0$$, nên $$f(t)$$ đồng biến và $$\max P = f(2\sqrt{3}) = \dfrac{6(2\sqrt{3}-1)}{11}$$ tại $$a = b = \sqrt{3}$$.

*(5 cách đầu của Nguyễn Đức Tấn; cách 6 và 7 của Nguyễn Hùng Cường, Bình Định).*

## Đề Bài toán 99

**Bài toán 99.** Cho hình chóp $$S.ABCD$$ có đáy $$ABCD$$ là hình thang cân, $$AD \parallel BC$$, $$AD = 2a$$, $$AB = BC = CD = a$$, $$SA \perp (ABCD)$$. Biết $$d(A, (SBD)) = \dfrac{a\sqrt{2}}{2}$$. Tính côsin góc giữa hai mặt phẳng $$(SAB)$$ và $$(SCD)$$.

*Nguyễn Hữu Văn (GV THPT Quỳ Châu, Nghệ An) – Hoàng Thành Đạt (GV THPT Thanh Chương 3, Nghệ An)*
