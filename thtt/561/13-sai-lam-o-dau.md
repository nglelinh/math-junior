---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp \"Đáp án nào?\" & Tiếp tuyến của đường tròn đi qua một điểm)"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Thân Văn Dự"
issue: 561
month: 3
year: 2024
magazine_pages: "47, 45"
pages: "47, 45"
lang: vi
permalink: /thtt/561/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đáp án nào? *(Đề đăng trên TH&TT số 557, tháng 11 năm 2023)*

**Phân tích sai lầm.** Với $m = \dfrac{1}{9}$, phương trình (1) có ba nghiệm phân biệt $x = 0, x = -\dfrac{7}{9}, x = \dfrac{10}{9}$ không lập thành một cấp số nhân. Vậy $m = \dfrac{1}{9}$ không thỏa mãn. Do đó khi thử lại, phải kiểm tra phương trình (1) có ba nghiệm phân biệt **khác $0$** hay không.

**Lời giải đúng.** Phương trình hoành độ giao điểm là:
$$x^3 - 3mx^2 + 2m(m - 4)x + 9m^2 - m = 0. \quad (1)$$

Giả sử (1) có ba nghiệm phân biệt $x_1, x_2, x_3$ lập thành cấp số nhân, khi đó $x_1 x_2 x_3 = -9m^2 + m$ và $x_1 x_3 = x_2^2 \Rightarrow x_2 = \sqrt[3]{-9m^2 + m}$. Thế vào (1) rút gọn được:
$$-m\sqrt[3]{-9m^2 + m}\left[3\sqrt[3]{-9m^2 + m} - 2(m - 4)\right] = 0.$$
Giải ra $m = 0$, $m = \dfrac{1}{9}$, hoặc $3\sqrt[3]{-9m^2 + m} = 2(m - 4) \Leftrightarrow 8m^3 + 147m^2 + 357m - 512 = 0 \Leftrightarrow m = 1$ hoặc $m = \dfrac{-155 \pm 3\sqrt{849} }{16}$.

Thử lại:
- $m = 0$: (1) có $1$ nghiệm (loại).
- $m = \dfrac{1}{9}$: (1) có nghiệm $x = 0$ (loại).
- $m = \dfrac{-155 + 3\sqrt{849} }{16}$: (1) có $1$ nghiệm (loại).
- $m = 1$ và $m = \dfrac{-155 - 3\sqrt{849} }{16}$: (1) có ba nghiệm phân biệt khác $0$ (thỏa mãn).

Vậy $m = 1$ hoặc $m = \dfrac{-155 - 3\sqrt{849} }{16}$.

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (Bình Định) đã phát hiện sai lầm và đưa ra lời giải đúng. — *KIHIVI*

## Đề kỳ này: Tiếp tuyến của đường tròn đi qua một điểm

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/photo-13-tiep-tuyen.webp' | relative_url }}" alt="Minh họa mục Sai lầm ở đâu?">
</figure>

**Bài toán.** *Viết phương trình tiếp tuyến của đường tròn $(C): (x - 2)^2 + (y + 3)^2 = 25$ biết tiếp tuyến đi qua điểm $A(-3; 7)$.*

**Lời giải của bạn Tuấn.** Đường tròn $(C)$ có tâm $I(2; -3)$, bán kính $R = 5$. Đường thẳng $\Delta$ có hệ số góc $k$ đi qua $A(-3; 7)$ có phương trình $y = k(x + 3) + 7 \Leftrightarrow kx - y + 3k + 7 = 0$. Điều kiện tiếp xúc:
$$d(I, \Delta) = R \Leftrightarrow \frac{\lvert 5k + 10 \rvert}{\sqrt{k^2 + 1} } = 5 \Leftrightarrow \lvert k + 2 \rvert = \sqrt{k^2 + 1} \Leftrightarrow k = -\frac{3}{4}.$$
Vậy $(C)$ có một tiếp tuyến đi qua $A(-3; 7)$ là $3x + 4y - 19 = 0$.

**Lời giải của bạn Dung.** Gọi $\vec{n} = (a; b)$ là vectơ pháp tuyến của $\Delta$ đi qua $A(-3; 7)$, phương trình $ax + by + 3a - 7b = 0$. Điều kiện tiếp xúc:
$$d(I, \Delta) = R \Leftrightarrow \frac{\lvert 5a - 10b \rvert}{\sqrt{a^2 + b^2} } = 5 \Leftrightarrow (a - 2b)^2 = a^2 + b^2 \Leftrightarrow -4ab + 3b^2 = 0 \Rightarrow -4a + 3b = 0.$$
Chọn $a = 3, b = 4$ được tiếp tuyến $3x + 4y - 19 = 0$.

*Theo em, lời giải của hai bạn Tuấn và Dung đã đúng chưa? Lời giải của em như thế nào?*

— *Thân Văn Dự (GV THPT Lạng Giang số 1, Bắc Giang)*
