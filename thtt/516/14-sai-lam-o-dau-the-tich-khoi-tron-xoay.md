---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Đúng hay sai? & Thể tích khối tròn xoay!"
slug: "14-sai-lam-o-dau-the-tich-khoi-tron-xoay"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Vũ Nguyên Duy"
issue: 516
month: 6
year: 2020
magazine_pages: "47"
lang: vi
permalink: /thtt/516/14-sai-lam-o-dau-the-tich-khoi-tron-xoay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: ĐÚNG HAY SAI?

*(Đề đăng trên TH&TT số 512, tháng 2 năm 2020)*

*Phân tích.* Để $F = \dfrac{6\sqrt{5}}{5}$ thì ở cả hai bất đẳng thức $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}|$ và $20x^2 - 48x + 36 \ge \dfrac{36}{5}$ cùng phải trở thành đẳng thức. Đẳng thức ở $20x^2 - 48x + 36 \ge \dfrac{36}{5}$ xảy ra khi $x = \dfrac{6}{5}$. Đẳng thức ở $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}|$ xảy ra khi $\vec{u}, \vec{v}$ cùng hướng. Mà $\vec{u} = (x; 2x - 1)$, $\vec{v} = (x; 2x - 5)$, nên $\vec{u}, \vec{v}$ cùng hướng khi và chỉ khi $2x - 1 = 2x - 5$ (vô nghiệm). Do đó $F > \dfrac{6\sqrt{5}}{5}, \forall x \in \mathbb{R}$. Chứng tỏ $\dfrac{6\sqrt{5}}{5}$ không phải giá trị nhỏ nhất của $F$.

*Lời giải đúng.* Từ $2x - y = 2$ suy ra $y = 2x - 2$.

Ta có:

$$F = \sqrt{5x^2 - 4x + 1} + \sqrt{5x^2 - 20x + 25} = \sqrt{\left(\sqrt{5}x - \frac{2}{\sqrt{5}}\right)^2 + \frac{1}{5}} + \sqrt{\left(\sqrt{5}x - 2\sqrt{5}\right)^2 + 5}.$$

Chọn $\vec{u} = \left(\sqrt{5}x - \dfrac{2}{\sqrt{5}}; \dfrac{1}{\sqrt{5}}\right)$, $\vec{v} = \left(2\sqrt{5} - \sqrt{5}x; \sqrt{5}\right)$

$$\Rightarrow \vec{u} + \vec{v} = \left(2\sqrt{5} - \frac{2}{\sqrt{5}}; \sqrt{5} + \frac{1}{\sqrt{5}}\right).$$

$$F = \sqrt{\left(\sqrt{5}x - \frac{2}{\sqrt{5}}\right)^2 + \frac{1}{5}} + \sqrt{\left(\sqrt{5}x - 2\sqrt{5}\right)^2 + 5} = |\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}| = 2\sqrt{5}.$$

Đẳng thức xảy ra khi $\vec{u}, \vec{v}$ cùng hướng

$$\Leftrightarrow \left(\sqrt{5}x - \frac{2}{\sqrt{5}}\right) \cdot 5 = 2\sqrt{5} - \sqrt{5}x \Leftrightarrow x = \frac{2}{3} \Rightarrow y = -\frac{2}{3}.$$

Vậy $\min F = 2\sqrt{5}$, đạt được khi $x = \dfrac{2}{3}, y = -\dfrac{2}{3}$.

*Nhận xét.* Hoan nghênh bạn *Ngô Văn Minh Thắng*, 12 Toán 1, THPT chuyên Nguyễn Huệ, **Hà Nội** đã phát hiện được sai lầm và đưa ra lời giải đúng.

*KIHIVI*

---

## THỂ TÍCH KHỐI TRÒN XOAY!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/ill-the-tich-khoi-tron-xoay.webp' | relative_url }}" alt="Minh họa Thể tích khối tròn xoay">
</figure>

Trong tiết Đại số ở lớp 12A, Thầy giáo ra đề bài:

*Bài toán.* *Tính thể tích khối tròn xoay khi quay quanh trục tung của hình phẳng giới hạn bởi đường cong $(C): y^3 - x^2 - y^2 = 0$ trong miền $x \ge 0$, trục tung và đường thẳng $y = 2$.*

Bạn *Như Hà* xung phong lên bảng trình bày lời giải như sau:

Ta có: $y^3 - x^2 - y^2 = 0 \Leftrightarrow x^2 = y^3 - y^2$.

Giải phương trình tung độ giao điểm giữa $(C)$ với trục tung: $y^3 - y^2 = 0$ dễ dàng tìm được hai giao điểm là $y = 0$ và $y = 1$. Vậy thể tích khối tròn xoay được tính theo công thức:

$$V = \pi \int_0^1 (y^3 - y^2)\,dy + \pi \int_1^2 (y^3 - y^2)\,dy = \pi \int_0^2 (y^3 - y^2)\,dy$$

thì

$$= \pi \left.\left(\frac{y^4}{4} - \frac{y^3}{3}\right)\right|_0^2 = \frac{4}{3}\pi.$$

**Em hãy cho biết lời giải của bạn Như Hà đúng hay sai, nếu sai thì lời giải của em thế nào!**

*VŨ NGUYÊN DUY (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)*
