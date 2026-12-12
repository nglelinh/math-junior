---
layout: thtt_article
title: "Tính giá trị của biểu thức bằng phương pháp tham số hóa"
slug: "tinh-gia-tri-cua-bieu-thuc-bang-phuong-phap-tham-so-hoa"
section: "Bạn đọc tìm tòi"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 568
month: 10
year: 2024
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/568/tinh-gia-tri-cua-bieu-thuc-bang-phuong-phap-tham-so-hoa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Dạng toán tính giá trị biểu thức rất phổ biến trong các kỳ thi tuyển sinh vào lớp 10 và thi học sinh giỏi. Thay vì biến đổi trực tiếp nhiều biến, bài viết trình bày phương pháp tham số hóa giúp giảm số ẩn để tìm lời giải gọn gàng và nhanh chóng hơn.

**Thí dụ 1.** *Cho các số dương $x > y > 0$ thỏa mãn $\dfrac{(x - 2y)^2}{xy} = \dfrac{8}{3}$. Tính giá trị biểu thức $M = \dfrac{x}{y}$ (Đề thi Tìm kiếm tài năng Toán học trẻ Việt Nam 2018).*

**Lời giải.** Đặt $x = ty$, ta thu được:
$$\frac{(t - 2)^2}{t} = \frac{8}{3} \Leftrightarrow 3t^2 - 20t + 12 = 0 \Leftrightarrow (t - 6)(3t - 2) = 0 \Leftrightarrow t = 6 \text{ hoặc } t = \frac{2}{3}.$$
Vì $x > y > 0$ nên $t = 6$, suy ra $M = \dfrac{x}{y} = 6$.

*Nhận xét.* Khi phương trình bậc hai theo $t$ có nghiệm hữu tỉ, việc giải rất nhanh. Trường hợp nghiệm vô tỉ được xử lí ở thí dụ tiếp theo.

**Thí dụ 2.** *Cho $a, b$ thỏa mãn $2a^2 + 7ab - 3b^2 = 0$ ($b \ne 2a$, $b \ne -2a$). Tính*
$$M = \frac{8a - 3b}{2a - b} - \frac{2a - 5b}{2a + b}.$$
*(Đề thi chọn HSG lớp 9 TP. Hồ Chí Minh, năm học 2021 – 2022)*

**Lời giải.** Đặt $a = tb$, ta có $2t^2 + 7t - 3 = 0$ và
$$M = \frac{8t - 3}{2t - 1} - \frac{2t - 5}{2t + 1} = \frac{12t^2 + 14t - 8}{4t^2 - 1} = \frac{6(3 - 7t) + 14t - 8}{2(3 - 7t) - 1} = \frac{2(5 - 14t)}{5 - 14t} = 2.$$

*Nhận xét.* Thay vì tìm trực tiếp nghiệm vô tỉ của $t$, ta dùng hệ thức $2t^2 = 3 - 7t$ để hạ bậc.

**Thí dụ 3.** *Cho $x, y$ thỏa mãn $\dfrac{2}{x} - \dfrac{1}{y} = \dfrac{1}{2x + y}$. Tính*
$$M = \frac{x^2}{y^2} + \frac{y^2}{x^2}.$$
*(Đề thi chọn HSG lớp 9 TP. Hồ Chí Minh, năm học 2019 – 2020)*

**Lời giải.** Đặt $x = ty$, ta có $\dfrac{2}{t} - 1 = \dfrac{1}{2t + 1} \Leftrightarrow t^2 - t - 1 = 0$. Do đó:
$$M = \frac{x^2}{y^2} + \frac{y^2}{x^2} = t^2 + \frac{1}{t^2} = \frac{t^4 + 1}{t^2} = \frac{(t^2 - 1)^2 + 2t^2}{t^2} = \frac{3t^2}{t^2} = 3.$$

**Thí dụ 4.** *Biết $0 < x \le y$ và*
$$\frac{(\sqrt{x} + \sqrt{y})^2 + (\sqrt{x} - \sqrt{y})^2}{(\sqrt{x} + \sqrt{y})(\sqrt{x} - \sqrt{y}) + 2(x + 2y)} + \frac{y}{\sqrt{x}(\sqrt{x} + \sqrt{y})} + \frac{x}{\sqrt{y}(\sqrt{x} + \sqrt{y})} = \frac{5}{3}.$$
*Tính $P = \dfrac{x}{y}$ (Đề thi tuyển sinh lớp 10 THPT Năng khiếu ĐHQG – TP. Hồ Chí Minh, 2018 – 2019).*

**Lời giải.** Đặt $x = ty$, phương trình trở thành:
$$\frac{2}{3} + \frac{1}{\sqrt{t}(\sqrt{t} + 1)} + \frac{t}{\sqrt{t} + 1} = \frac{5}{3} \Leftrightarrow (t - 1)(1 - \sqrt{t}) = 0 \Leftrightarrow t = 1.$$
Vậy $P = \dfrac{x}{y} = 1$.

**Thí dụ 5.** *Cho các số dương $x, y, z$ thỏa mãn $x + 3y + 4z = 0{,}8$ và $2x + 3y + 5z = 1$. Tính $P = 16x + 42y + 58z$.*

**Lời giải.**
*Cách 1.* Biểu diễn tuyến tính $m(x + 3y + 4z) + n(2x + 3y + 5z) = 16x + 42y + 58z$, ta có hệ:
$$\begin{cases} m + 2n = 16 \\ 3m + 3n = 42 \\ 4m + 5n = 58 \end{cases} \Leftrightarrow \begin{cases} m = 12 \\ n = 2. \end{cases}$$
Suy ra $P = 12(x + 3y + 4z) + 2(2x + 3y + 5z) = 12 \cdot 0{,}8 + 2 \cdot 1 = 11{,}6$.

*Cách 2.* Từ hệ giả thiết ta rút ra $\begin{cases} x + z = 0{,}2 \\ y + z = 0{,}2. \end{cases}$ Khi đó:
$$P = 16x + 42y + 58z = 16(x + z) + 42(y + z) = 16 \cdot 0{,}2 + 42 \cdot 0{,}2 = 11{,}6.$$

**Thí dụ 6.** *Cho $x, y \ne 0$ thỏa mãn $2x^3 + 3x^2 y = 5$ và $y^3 + 6xy^2 = 7$. Tính $P = 2x + y$.*

**Lời giải.**
*Cách 1.* Xét $P^3 = (2x + y)^3 = 8x^3 + 12x^2 y + 6xy^2 + y^3 = 4(2x^3 + 3x^2 y) + (y^3 + 6xy^2) = 4 \cdot 5 + 7 = 27$, suy ra $P = 3$.

*Cách 2.* Đặt $x = ty$, ta có $2t^3 y^3 + 3t^2 y^3 = 5$ và $y^3 + 6ty^3 = 7$. Chia vế theo vế:
$$\frac{2t^3 + 3t^2}{1 + 6t} = \frac{5}{7} \Leftrightarrow 14t^3 + 21t^2 - 30t - 5 = 0 \Leftrightarrow (t - 1)(14t^2 + 35t + 5) = 0 \Leftrightarrow t = 1 \text{ hoặc } t = \frac{-35 \pm 3\sqrt{105} }{28}.$$
- Với $t = 1$: $x = y = 1 \Rightarrow P = 2x + y = 3$.
- Với $t = \dfrac{-35 + 3\sqrt{105} }{28}$: $y^3 = \left(\dfrac{7 + \sqrt{105} }{4}\right)^3 \Rightarrow y = \dfrac{7 + \sqrt{105} }{4},\; x = \dfrac{5 - \sqrt{105} }{8} \Rightarrow P = 3$.
- Với $t = \dfrac{-35 - 3\sqrt{105} }{28}$: $y = \dfrac{7 - \sqrt{105} }{4},\; x = \dfrac{5 + \sqrt{105} }{8} \Rightarrow P = 3$.

Vậy luôn có $P = 3$.

## Bài tập tự luyện

**Bài 1.** Cho $x, y$ thỏa mãn $x^2 - 2y^2 = xy$ ($y \ne 0;\; x + y \ne 0$). Tính $A = \dfrac{x - y}{x + y}$.

**Bài 2.** Cho $x, y > 0$ ($x < y$) thỏa mãn $5(x^2 + y^2) = 26xy$. Tính $B = \dfrac{x + y}{y} + \dfrac{x}{x + y}$.

**Bài 3.** Cho $x, y, z > 0$ thỏa mãn $x + 3y + 4z = 0{,}05$ và $72x + 160y + 232z = 3{,}04$. Tính $C = 56x + 112y + 168z$.

**Bài 4.** Cho $x, y$ thỏa mãn $x^2 + 2xy + 3y^2 = 9$ và $2x^2 + 2xy + y^2 = 2$. Tính $D = \dfrac{x^2 - y^2}{x^2 + y^2}$.

**Bài 5.** Cho $x, y$ thỏa mãn $4x^2 y - xy^2 = 5$ và $64x^3 - y^3 = 61$. Tính $E = \dfrac{x - y}{x + y}$.

**Bài 6.** Cho $x, y$ thỏa mãn $2y^2 - x^2 = 1$ và $2x^3 - y^3 = 2y - x$. Tính $F = \dfrac{x^2 + y^2}{xy}$.

**Bài 7.** Cho $x, y$ thỏa mãn $x^2 - 3xy = 4y^2$ ($y \ne 0;\; x + y \ne 0$). Tính $A = \dfrac{2022x + y}{2023x - y}$.
