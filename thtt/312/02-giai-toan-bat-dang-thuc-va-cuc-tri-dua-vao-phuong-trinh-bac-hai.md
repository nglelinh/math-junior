---
layout: thtt_article
title: "Giải toán bất đẳng thức và cực trị dựa vào phương trình bậc hai"
slug: "02-giai-toan-bat-dang-thuc-va-cuc-tri-dua-vao-phuong-trinh-bac-hai"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Hải Dương (GV THCS Chu Mạnh Trinh, Văn Giang, Hưng Yên)"
issue: 312
month: "06"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/312/02-giai-toan-bat-dang-thuc-va-cuc-tri-dua-vao-phuong-trinh-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong chương trình toán THCS, các bài tập về bất đẳng thức (BĐT) và cực trị luôn là những bài toán khó, gây lúng túng cho nhiều học sinh bởi vì kiến thức toán THCS rất ít đề cập trực tiếp đến vấn đề này. Bài viết này trình bày một số bài toán chứng minh BĐT và cực trị dựa vào dấu hiệu có nghiệm của phương trình (PT) bậc hai.

## Một số bài toán chứng minh bất đẳng thức

**Bài toán 1.** *Giả sử cho ba số thực $a, b, c$ thỏa mãn các điều kiện: $a > 0$, $bc = 2a^2$, $a + b + c = abc$. Chứng minh rằng:*
$$a \ge \sqrt{\frac{1 + 2\sqrt{2}}{2}}.$$

**Lời giải.** Ta có $bc = 2a^2$ và $b + c = abc - a = 2a^3 - a$. Theo hệ thức Vi-ét thì $b, c$ là nghiệm của phương trình:
$$x^2 - (2a^3 - a)x + 2a^2 = 0.$$
Phương trình có nghiệm khi $\Delta = a^2(4a^4 - 4a^2 - 7) \ge 0 \implies a^2 \ge \dfrac{1 + 2\sqrt{2}}{2}$, kết hợp với $a > 0$ được $a \ge \sqrt{\dfrac{1 + 2\sqrt{2}}{2}}$.

**Bài toán 2.** *Giả sử ba số thực $a, b, c$ thỏa mãn các điều kiện:*
$$\begin{cases} a^2 + b^2 + c^2 = 2 & (1) \\ ab + bc + ca = 1 & (2) \end{cases}$$
*Chứng minh rằng $-4 < a + b + c < 4$.*

**Lời giải.** Từ (1) và (2) được:
$$a^2 + b^2 + c^2 + 2(ab + bc + ca) = 4 \iff (a + b + c)^2 = 4 \iff a + b + c = \pm 2.$$
- *Trường hợp 1:* Nếu $a + b + c = 2$. Kết hợp với (2) có $bc = 1 - a(b + c) = (a - 1)^2$. Theo hệ thức Vi-ét thì $b, c$ là nghiệm của phương trình:
$$x^2 + (a - 2)x + (a - 1)^2 = 0.$$
Phương trình có nghiệm khi $\Delta \ge 0 \implies a(4 - 3a) \ge 0 \implies 0 \le a \le \dfrac{4}{3}$. Tương tự $0 \le b, c \le \dfrac{4}{3}$, do đó $0 \le a + b + c \le 4$ nhưng đẳng thức không thể xảy ra nên $0 < a + b + c < 4$.
- *Trường hợp 2:* Nếu $a + b + c = -2$. Xét tương tự trường hợp 1 có $-4 < a + b + c < 0$.

Kết hợp cả 2 trường hợp ta có đpcm.

**Bài toán 3.** *Cho các số $a, b, c$ thỏa mãn $(a + c)(a + b + c) < 0$ $(3)$. Chứng minh rằng $(b - c)^2 > 4a(a + b + c)$ $(4)$.*

**Lời giải.**
1) Nếu $a = 0$, từ (3) có $c(b + c) < 0$. Nếu $b = c$ thì $2c^2 < 0$, điều này không xảy ra. Vậy $b \ne c \implies (b - c)^2 > 0$.
2) Nếu $a \ne 0$. Xét tam thức bậc hai $f(x) = ax^2 + (b - c)x + a + b + c$, có $f(0) = a + b + c$, $f(-1) = 2(a + c)$. Từ đó $f(0)f(-1) = 2(a + c)(a + b + c) < 0$ nên phương trình $f(x) = 0$ có hai nghiệm phân biệt $\implies \Delta = (b - c)^2 - 4a(a + b + c) > 0 \implies (b - c)^2 > 4a(a + b + c)$ (đpcm).

**Bài toán 4.** *Giả sử phương trình $ax^3 + bx^2 + cx + d = 0$ ($a \ne 0$) $(5)$ có hai nghiệm khác nhau là $x_1, x_2$. Chứng minh rằng:*
$$x_1x_2 \ge \frac{4ac - b^2}{4a^2}.$$

**Lời giải.** Vì $x_1, x_2$ là nghiệm của (5) nên ta có:
$$\begin{cases} ax_1^3 + bx_1^2 + cx_1 + d = 0 \\ ax_2^3 + bx_2^2 + cx_2 + d = 0. \end{cases}$$
Trừ theo từng vế của hai đẳng thức trên được $a(x_1^3 - x_2^3) + b(x_1^2 - x_2^2) + c(x_1 - x_2) = 0$. Vì $x_1 \ne x_2$ nên:
$$a(x_1 + x_2)^2 + b(x_1 + x_2) + c - ax_1x_2 = 0.$$
Ta nhận thấy $x_1 + x_2$ là nghiệm của phương trình bậc hai $at^2 + bt + c - ax_1x_2 = 0$. Để phương trình này có nghiệm thì:
$$\Delta = b^2 - 4ac + 4a^2x_1x_2 \ge 0 \iff x_1x_2 \ge \frac{4ac - b^2}{4a^2} \quad (\text{đpcm}).$$

## Một số bài toán cực trị

**Bài toán 5.** *Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $a = \dfrac{2x^2 + 4x + 5}{x^2 + 1}$.*

**Lời giải.** Biểu thức nhận giá trị $a \iff$ phương trình $a = \dfrac{2x^2 + 4x + 5}{x^2 + 1}$ $(6)$ có nghiệm. Do $x^2 + 1 > 0$ nên (6) $\iff x^2(a - 2) - 4x + a - 5 = 0$ $(7)$.
1) Nếu $a = 2$ thì (7) có nghiệm $x = -\dfrac{3}{4}$.
2) Nếu $a \ne 2$, PT (7) có nghiệm $\iff \Delta' = 4 - (a - 2)(a - 5) \ge 0 \iff a^2 - 7a + 6 \le 0 \iff 1 \le a \le 6$ ($a \ne 2$).
- Với $a = 1$ thì $x = -2$.
- Với $a = 6$ thì $x = \dfrac{1}{2}$.

Kết hợp cả hai trường hợp, ta có giá trị nhỏ nhất (GTNN) của $a$ là $1$ khi $x = -2$, giá trị lớn nhất (GTLN) của $a$ là $6$ khi $x = \dfrac{1}{2}$.

**Bài toán 6.** *Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $b = 2x^2 + 4xy + 5y^2$, biết rằng $x^2 + y^2 = a$ với $a$ là hằng số lớn hơn hoặc bằng $1$.*

**Lời giải.** Vì $a \ge 1$ nên có $\dfrac{b}{a} = \dfrac{2x^2 + 4xy + 5y^2}{x^2 + y^2}$.
1) Nếu $y = 0 \implies \dfrac{b}{a} = 2$.
2) Nếu $y \ne 0$, đặt $t = \dfrac{x}{y}$ thì $\dfrac{b}{a} = \dfrac{2t^2 + 4t + 5}{t^2 + 1}$.

Theo bài toán 5 điều kiện để phương trình ẩn $t$ trên có nghiệm là $1 \le \dfrac{b}{a} \le 6 \implies a \le b \le 6a$ (vì $a \ge 1$). Từ đó suy ra:
- GTLN của $b$ là $6a$ khi $\dfrac{x}{y} = \dfrac{1}{2} \iff y = 2x$, hay $(x, y) \in \left\{\left(\dfrac{\sqrt{5a}}{5}, \dfrac{2\sqrt{5a}}{5}\right); \left(\dfrac{-\sqrt{5a}}{5}, \dfrac{-2\sqrt{5a}}{5}\right)\right\}$.
- GTNN của $b$ là $a$ khi $\dfrac{x}{y} = -2 \iff x = -2y$, hay $(x, y) \in \left\{\left(\dfrac{2\sqrt{5a}}{5}, \dfrac{-\sqrt{5a}}{5}\right); \left(\dfrac{-2\sqrt{5a}}{5}, \dfrac{\sqrt{5a}}{5}\right)\right\}$.

**Bài toán 7.** *Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $c = 2\sqrt{x} + \dfrac{3}{2}\sqrt{1 - x} + \dfrac{7}{2}$.*

**Lời giải.** Điều kiện $0 \le x \le 1$. Đặt $z = \sqrt{x}$, $y = \sqrt{1 - x}$ thì $z^2 + y^2 = 1$ $(8)$. Ta cần tìm GTLN và GTNN của $d = 4z + 3y$ với $2c = d + 7$. Điều kiện $0 \le z, y \le 1$ và $0 < d < 7$.

Thay $9y^2 = (d - 4z)^2$ vào (8) được $25z^2 - 8dz + d^2 - 9 = 0$. Để PT này có nghiệm $z$ thì $\Delta' \ge 0 \implies d^2 \le 25 \implies d \le 5$.
- GTLN của $d$ là $5 \iff$ GTLN của $c$ là $6$, đạt được khi $z = \dfrac{4d}{25} = \dfrac{4}{5} \implies x = z^2 = \dfrac{16}{25}$ (thỏa mãn $0 \le x \le 1$).
- Ngoài ra, với $z, y \ge 0$ và $z^2 + y^2 = 1$:
$$d = 4z + 3y \ge 3z + 3y = 3\sqrt{(z + y)^2} = 3\sqrt{1 + 2zy} \ge 3,$$
đạt dấu bằng khi $z = 0, y = 1 \iff x = 0$, khi đó $d = 3$ và GTNN của $c$ là $\dfrac{3 + 7}{2} = 5$. *(Ghi chú biên tập: Trong bản in gốc của tác giả có nhầm lẫn ở bước đánh giá GTNN khi dùng Cô-si $4z + 3y \ge 2\sqrt{12yz}$ trong khi $yz$ thay đổi; thực tế GTNN của $d$ là $3$ khi $x = 0$, ứng với $c_{\min} = 5$.)*

## Bài tập

Với cách sử dụng điều kiện có nghiệm của phương trình bậc hai, các bạn hãy làm tiếp các bài tập dưới đây:
1) Chứng minh rằng $3x + 4\sqrt{1 - x^2} \le 5$.
2) Tìm GTLN và GTNN của biểu thức $\dfrac{\sqrt{x - 1} - 2\sqrt{2 - x} + 3}{\sqrt{x - 1} + 2\sqrt{2 - x} + 3}$.
3) Tìm GTLN và GTNN của biểu thức $x + \sqrt{x^2 + \dfrac{1}{x^2}}$ với $x > 0$.
