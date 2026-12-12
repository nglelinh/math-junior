---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 103 – Đề bài toán 105)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-103-105"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh – Như Hoàng – Nguyễn Quang Nam"
issue: 583
month: 1
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/583/nhieu-cach-giai-cho-mot-bai-toan-103-105/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 103

**Bài toán 103.** *Giải phương trình $$\dfrac{x^4 + 4}{x^2 - 2} - 5x = 0$$ $$(1)$$.*

**Lời giải.** Điều kiện: $$x^2 - 2 \ne 0 \Leftrightarrow x \ne \pm\sqrt{2}$$ $$(*)$$.

**Cách 1 (Phương pháp đặt ẩn phụ).** Với ĐK $$(*)$$, biến đổi:

$$\frac{(x^2 - 2)^2 + 4x^2}{x^2 - 2} - 5x = 0 \Leftrightarrow x^2 - 2 + 4\frac{x^2}{x^2 - 2} - 5x = 0.$$

Vì $$x = 0$$ không là nghiệm, chia hai vế cho $$x$$ được $$\dfrac{x^2 - 2}{x} + 4\dfrac{x}{x^2 - 2} - 5 = 0$$. Đặt $$t = \dfrac{x^2 - 2}{x}$$ ($$t \ne 0$$), ta có $$t + \dfrac{4}{t} - 5 = 0 \Leftrightarrow t^2 - 5t + 4 = 0 \Leftrightarrow t = 1$$ hoặc $$t = 4$$.
- Với $$t = 1$$: $$x^2 - x - 2 = 0 \Leftrightarrow x = -1$$ hoặc $$x = 2$$.
- Với $$t = 4$$: $$x^2 - 4x - 2 = 0 \Leftrightarrow x = 2 \pm \sqrt{6}$$.

**Cách 2 (Phương pháp đưa về phương trình tích).** Với ĐK $$(*)$$, $$(1) \Leftrightarrow x^4 - 5x^3 + 10x + 4 = 0$$ $$(2)$$. Phân tích nhân tử:

$$x^4 + x^3 - 6x^3 + 6x + 4x + 4 = 0 \Leftrightarrow (x + 1)(x^3 - 6x^2 + 6x + 4) = 0$$

$$\Leftrightarrow (x + 1)(x - 2)(x^2 - 4x - 2) = 0 \Leftrightarrow x \in \{-1, 2, 2 - \sqrt{6}, 2 + \sqrt{6}\}.$$

**Cách 3 (Phương pháp đưa về phương trình bậc hai).** Chia hai vế của $$(2)$$ cho $$x^2 \ne 0$$:

$$x^2 + \frac{4}{x^2} - 5\left(x - \frac{2}{x}\right) = 0 \Leftrightarrow \left(x - \frac{2}{x}\right)^2 - 5\left(x - \frac{2}{x}\right) + 4 = 0.$$

Đặt $$u = x - \dfrac{2}{x}$$ ta được $$u^2 - 5u + 4 = 0 \Leftrightarrow u \in \{1, 4\}$$, giải tương tự Cách 1.

**Cách 4 (Phương pháp hệ số bất định).** Giả sử $$x^4 - 5x^3 + 10x + 4 = (x^2 + ax + b)(x^2 + cx + d)$$ ($$a, b, c, d \in \mathbb{Z}$$). Đồng nhất hệ số tìm được $$a = -1, b = -2, c = -4, d = -2$$, nên $$(x^2 - x - 2)(x^2 - 4x - 2) = 0$$.

**Cách 5 (Phương pháp tìm nghiệm hữu tỉ).** Tách $$(x + 1)g(x) = 0$$ với $$g(x) = x^3 - 6x^2 + 6x + 4$$. Thử nghiệm hữu tỉ $$x = 2$$ bằng sơ đồ Horner được $$g(x) = (x - 2)(x^2 - 4x - 2)$$.

**Cách 6 (Phương pháp Ferrari giải phương trình bậc 4 tổng quát).** Viết $$(2)$$ dưới dạng $$\left(x^2 - \dfrac{5x}{2}\right)^2 = \dfrac{25}{4}x^2 - 10x - 4$$. Cộng hai vế với $$\left(x^2 - \dfrac{5x}{2}\right)y + \dfrac{y^2}{4}$$:

$$\left(x^2 - \frac{5x}{2} + \frac{y}{2}\right)^2 = \left(\frac{25}{4} + y\right)x^2 - 5\left(\frac{y}{2} + 2\right)x + \frac{y^2}{4} - 4.$$

Chọn $$y$$ để vế phải là bình phương của một nhị thức: $$\Delta = 25\left(\dfrac{y}{2} + 2\right)^2 - 4\left(\dfrac{25}{4} + y\right)\left(\dfrac{y^2}{4} - 4\right) = 0 \Leftrightarrow y^3 - 66y - 200 = 0$$. Chọn nghiệm $$y = -4$$, ta được $$\left(x^2 - \dfrac{5x}{2} - 2\right)^2 = \dfrac{9}{4}x^2$$, suy ra $$(x^2 - x - 2)(x^2 - 4x - 2) = 0$$.

Vậy phương trình $$(1)$$ có $$4$$ nghiệm: $$x = -1$$, $$x = 2$$, $$x = 2 - \sqrt{6}$$, $$x = 2 + \sqrt{6}$$.

*Trần Văn Hạnh (GV Trường Đại học Phạm Văn Đồng, Quảng Ngãi). Nhận xét (Như Hoàng): Hoan nghênh các bạn ở Thanh Hóa, Hà Tĩnh, Gia Lai, TP. Hồ Chí Minh, Đồng Tháp, Quảng Bình, Quảng Ninh đã đóng góp lời giải.*

## Đề bài toán 105

*Mời các bạn gửi lời giải Bài toán 105 về Tòa soạn Tạp chí TH&TT trước ngày 28/2/2026.*

**Bài toán 105.** Cho hình chóp $$S.ABCD$$ có đáy $$ABCD$$ là hình thang cân, $$AB = BC = CD = 2$$, $$AD = 4$$, cạnh bên $$SA = 2\sqrt{6}$$ và vuông góc với mặt phẳng $$(ABCD)$$. Tính côsin góc phẳng nhị diện $$[B; SC; D]$$.

*Nguyễn Quang Nam (GV Trường THPT Quỳ Hợp 2, Nghệ An)*
