---
layout: thtt_article
title: "Linh hoạt để đưa bài toán về sử dụng hệ thức Viète"
slug: "02-linh-hoat-de-dua-bai-toan-ve-su-dung-he-thuc-viete"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Thuật (GV THCS Nguyễn Trực, Thanh Oai, Hà Nội)"
issue: 456
month: "06"
year: 2015
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/456/02-linh-hoat-de-dua-bai-toan-ve-su-dung-he-thuc-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong đề thi vào THPT luôn có bài toán áp dụng hệ thức Viète. Nhiều biểu thức không đối xứng trực tiếp đòi hỏi sự biến đổi linh hoạt thông qua chính phương trình bậc hai ban đầu.

## Dạng 1: Phương trình bậc hai có tham số

**Bài 1.** Cho phương trình $8x^2 - 8x + m^2 + 1 = 0$ $(*)$. Tìm $m$ để $(*)$ có hai nghiệm $x_1, x_2$ thỏa mãn $x_1^4 - x_2^4 = x_1^3 - x_2^3$.

*Lời giải.* $\Delta' = 8 - 8m^2 \ge 0 \Leftrightarrow -1 \le m \le 1$. Theo Viète: $x_1 + x_2 = 1$, $x_1 x_2 = \dfrac{m^2 + 1}{8}$. Vì $8x_i^2 - 8x_i = -(m^2 + 1)$ ($i = 1, 2$), ta biến đổi hệ thức đã cho:

$$x_1^2(8x_1^2 - 8x_1) - x_2^2(8x_2^2 - 8x_2) = 0 \Leftrightarrow (x_1^2 - x_2^2)(-m^2 - 1) = 0 \Leftrightarrow x_1 - x_2 = 0.$$

Do đó $x_1 = x_2 = \dfrac{1}{2}$, suy ra $\dfrac{m^2 + 1}{8} = \dfrac{1}{4} \Rightarrow m = \pm 1$ (thỏa mãn).

**Bài 2.** Cho phương trình $x^2 - 2mx + m^2 - m + 1 = 0$ (1). Tìm $m$ để (1) có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $x_1^2 + 2mx_2 = 9$.

*Lời giải.* $\Delta' = m - 1 > 0 \Leftrightarrow m > 1$. Theo Viète: $x_1 + x_2 = 2m$, $x_1 x_2 = m^2 - m + 1$. Từ (1) suy ra $x_1^2 = 2mx_1 - m^2 + m - 1$, thế vào điều kiện:

$$2m(x_1 + x_2) - m^2 + m - 1 = 9 \Leftrightarrow 3m^2 + m - 10 = 0 \Leftrightarrow m = -2 \text{ (loại) hoặc } m = \frac{5}{3} \text{ (chọn)}.$$

**Bài 3.** Cho phương trình $x^2 - 2(m + 1)x + m^2 + 4 = 0$. Tìm $m$ để phương trình có hai nghiệm $x_1, x_2$ thỏa mãn $x_1^2 + 2(m + 1)x_2 \le 3m^2 + 16$.

*Lời giải.* $\Delta' \ge 0 \Leftrightarrow m \ge \dfrac{3}{2}$. Thay $x_1^2 = 2(m + 1)x_1 - m^2 - 4$ vào bất đẳng thức:

$$2(m + 1)(x_1 + x_2) - 4m^2 - 20 \le 0 \Leftrightarrow 4(m + 1)^2 - 4m^2 - 20 \le 0 \Leftrightarrow 8m - 16 \le 0 \Leftrightarrow m \le 2.$$

Kết hợp điều kiện, ta có $\dfrac{3}{2} \le m \le 2$.

**Bài 4.** Cho phương trình $x^2 - 2(m - 1)x + 2m - 5 = 0$ (1). Tìm $m$ để (1) có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $(x_1^2 - 2mx_1 + 2m - 1)(x_2^2 - 2mx_2 + 2m - 1) < 0$ (2).

*Lời giải.* $\Delta' = (m - 2)^2 + 2 > 0, \forall m$. Theo Viète: $x_1 + x_2 = 2(m - 1), x_1 x_2 = 2m - 5$. Từ (1) suy ra $x_i^2 - 2mx_i + 2m - 1 = 4 - 2x_i$. Khi đó (2) trở thành:

$$(4 - 2x_1)(4 - 2x_2) < 0 \Leftrightarrow 4x_1 x_2 - 8(x_1 + x_2) + 16 < 0 \Leftrightarrow 4(2m - 5) - 16(m - 1) + 16 < 0 \Leftrightarrow m > \frac{3}{2}.$$

**Bài 5.** Cho phương trình $x^2 + (m - 1)x - 6 = 0$ (1). Tìm $m$ để (1) có hai nghiệm phân biệt $x_1, x_2$ sao cho $B = (x_1^2 - 9)(x_2^2 - 4)$ đạt GTLN.

*Lời giải.* Vì $ac = -6 < 0$, (1) luôn có hai nghiệm phân biệt thỏa mãn $x_1 x_2 = -6 \Rightarrow x_2 = -\dfrac{6}{x_1}$ và $x_1 + x_2 = 1 - m$. Ta có:

$$B = x_1^2 x_2^2 - (4x_1^2 + 9x_2^2) + 36 = 36 - \left(4x_1^2 + \frac{324}{x_1^2}\right) + 36 \le 72 - 2\sqrt{4x_1^2 \cdot \frac{324}{x_1^2}} = 0.$$

Dấu bằng xảy ra khi $4x_1^2 = \dfrac{324}{x_1^2} \Leftrightarrow x_1 = \pm 3$: với $x_1 = 3 \Rightarrow x_2 = -2 \Rightarrow m = 0$; với $x_1 = -3 \Rightarrow x_2 = 2 \Rightarrow m = 2$. Vậy $\max B = 0$ khi $m = 0$ hoặc $m = 2$. *(Bản in dòng kết luận in nhầm $\min B = 0$).*

## Dạng 2: Tương giao của parabol và đường thẳng

**Bài 1.** Cho $(P): y = \dfrac{1}{2}x^2$ và $(d): y = 2x - m + 1$. Tìm $m$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $(x_1; y_1), (x_2; y_2)$ sao cho $x_1 x_2(y_1 + y_2) = -48$.

*Lời giải.* Phương trình hoành độ giao điểm: $\dfrac{1}{2}x^2 - 2x + m - 1 = 0$, có hai nghiệm phân biệt $\Leftrightarrow \Delta' > 0 \Leftrightarrow m < 3$. Với $x_1 + x_2 = 4$, $x_1 x_2 = 2(m - 1)$ và $y_i = 2x_i - m + 1$:

$$x_1 x_2[2(x_1 + x_2) - 2m + 2] = -48 \Leftrightarrow 2(m - 1)(10 - 2m) = -48 \Leftrightarrow m^2 - 6m - 7 = 0 \Leftrightarrow m = -1 \text{ (chọn) hoặc } m = 7 \text{ (loại)}.$$

**Bài 2.** Cho $(P): y = -x^2$ và $(d): y = (3 - m)x + 2 - 2m$. Tìm $m$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $A, B$ thỏa mãn $|y_A - y_B| = 2$.

*Lời giải.* Phương trình hoành độ giao điểm: $x^2 + (3 - m)x + 2 - 2m = 0$ có $\Delta = (m + 1)^2 > 0 \Leftrightarrow m \neq -1$. Do $|y_A - y_B| = |(3 - m)(x_A - x_B)| = 2$ nên:

$$(3 - m)^2[(x_A + x_B)^2 - 4x_A x_B] = 4 \Leftrightarrow (m - 3)^2(m + 1)^2 = 4 \Leftrightarrow m = 1 \pm \sqrt{6} \text{ hoặc } m = 1 \pm \sqrt{2}.$$

**Bài 3.** Cho $(d): y = (k - 1)x + 4$ và $(P): y = x^2$. Tìm $k$ để $(d)$ cắt $(P)$ tại hai điểm phân biệt $(x_1; y_1), (x_2; y_2)$ thỏa mãn $y_1 + y_2 = y_1 y_2$.

*Lời giải.* Phương trình hoành độ giao điểm $x^2 - (k - 1)x - 4 = 0$ luôn có hai nghiệm phân biệt với $x_1 + x_2 = k - 1$, $x_1 x_2 = -4$. Khi đó:

$$y_1 + y_2 = y_1 y_2 \Leftrightarrow x_1^2 + x_2^2 = x_1^2 x_2^2 \Leftrightarrow (k - 1)^2 + 8 = 16 \Leftrightarrow k = 1 \pm 2\sqrt{2}.$$
