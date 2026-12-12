---
layout: thtt_article
title: "Một số tính chất của lục giác cân xoay tròn"
slug: "08-mot-so-tinh-chat-cua-luc-giac-can-xoay-tron"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Anh Tuyến (HS lớp 11 Toán, THPT chuyên Thái Bình)"
issue: 396
month: "06"
year: 2010
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/396/08-mot-so-tinh-chat-cua-luc-giac-can-xoay-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Nếu dựng ra bên ngoài một tam giác cho trước các tam giác cân có đáy là các cạnh của tam giác ban đầu, ta được một lục giác có các cạnh liên tiếp đôi một bằng nhau, tạm gọi là *lục giác cân xoay tròn*. Quanh lục giác này có khá nhiều tính chất thú vị. Chúng tôi xin nói về điều đó trong bài viết này thông qua các bài toán sau.

### Bài toán 1

*Cho lục giác $AZBXCY$ có $XB = XC$, $YC = YA$, $ZA = ZB$. Chứng minh rằng*
$$\frac{XB}{XA} + \frac{YC}{YB} + \frac{ZA}{ZC} \ge \frac{3}{2}.$$
*(Đề nghị IMO 1997, Singapore TST 1997–1998)*

**Lời giải.** *(h. 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Lục giác cân xoay tròn AZBXCY">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $BC = a$, $AC = b$, $AB = c$. Sử dụng BĐT Ptolemy cho tứ giác $ABXC$, ta có
$$XB\cdot CA + XC\cdot AB \ge XA\cdot BC \Leftrightarrow XB(AB + CA) \ge XA\cdot BC \Leftrightarrow \frac{XB}{XA} \ge \frac{BC}{AB + CA} = \frac{a}{b + c}.$$
Tương tự $\dfrac{YC}{YB} \ge \dfrac{b}{c + a}$; $\dfrac{ZA}{ZC} \ge \dfrac{c}{a + b}$. Suy ra
$$\frac{XB}{XA} + \frac{YC}{YB} + \frac{ZA}{ZC} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$
Đẳng thức xảy ra khi và chỉ khi lục giác $AZBXCY$ đều. $\blacksquare$

Từ bài toán trên ta có bài toán hệ quả sau:

### Bài toán 2

*Chứng minh rằng:*
1) *Nếu mỗi cạnh của một lục giác lồi có độ dài lớn hơn $1$ thì luôn tìm được một đường chéo có độ dài lớn hơn $2$.*
2) *Nếu độ dài của các đường chéo chính trong một lục giác lồi đều lớn hơn $2$ thì luôn tìm được một cạnh của lục giác có độ dài lớn hơn $1$.*

Sử dụng định lí Ptolemy và tính chất của đường phân giác, ta có kết quả bài toán sau.

### Bài toán 3

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường phân giác trong góc $\widehat{BAC}$ cắt $BC$ tại $A_1$, cắt đường tròn $(O)$ tại $A_2$. Các điểm $B_1, B_2; C_1, C_2$ được định nghĩa tương tự như $A_1, A_2$. Chứng minh rằng*
$$\frac{A_1A_2}{BA_2 + CA_2} + \frac{B_1B_2}{AB_2 + CB_2} + \frac{C_1C_2}{AC_2 + BC_2} \ge \frac{3}{4}.$$
*(Olympic Toán học Belarus, 1999)*

### Bài toán 4

*Cho tam giác $ABC$. Dựng các tam giác cân $BCX, CAY, ABZ$ với các đỉnh $X, Y, Z$ theo thứ tự và đồng dạng với nhau bên ngoài tam giác $ABC$. Gọi $T$ là điểm đối xứng với $Y$ qua $CA$. Chứng minh rằng tứ giác $TXBZ$ là hình bình hành.*

**Lời giải.** *(h. 2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác TXBZ là hình bình hành">
  <figcaption>Hình 2</figcaption>
</figure>

Ta thấy $\triangle AZB \sim \triangle ATC \Rightarrow \dfrac{AB}{AC} = \dfrac{AZ}{AT}$, do đó $\triangle ZAT \sim \triangle BAC$. Tương tự, $\triangle XTC \sim \triangle BAC$. Suy ra $\triangle XTC \sim \triangle ZAT$. Mà tỉ số đồng dạng của chúng bằng $\dfrac{TC}{AT} = 1$ nên $\triangle XTC = \triangle ZAT \Rightarrow XT = ZA = ZB$.

Tương tự, $ZT = XB$. Suy ra tứ giác $TXBZ$ là hình bình hành. $\blacksquare$

### Bài toán 5

*Cho tam giác $ABC$. Dựng các tam giác cân $BCX, CAY, ABZ$ với các đỉnh $X, Y, Z$ theo thứ tự và đồng dạng với nhau bên ngoài tam giác $ABC$. Chứng minh rằng ba đường thẳng $AX, BY, CZ$ đồng quy.* *(Chọn đội tuyển IMO Hồng Kông lần I, 1998)*

**Lời giải.** *(h. 3)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Ba đường thẳng AX, BY, CZ đồng quy">
  <figcaption>Hình 3</figcaption>
</figure>

Đặt $\widehat{XBC} = \widehat{XCB} = \widehat{YCA} = \widehat{YAC} = \widehat{ZAB} = \widehat{ZBA} = \alpha$.

Sử dụng định lí sin cho tam giác $ABX$, ta có $\dfrac{BX}{\sin\widehat{BAX}} = \dfrac{AX}{\sin\widehat{ABX}} \Leftrightarrow \sin\widehat{BAX} = \dfrac{BX}{AX}\cdot\sin\widehat{ABX}$.

Tương tự, $\sin\widehat{CAX} = \dfrac{CX}{AX}\cdot\sin\widehat{ACX}$. Suy ra $\dfrac{\sin\widehat{BAX}}{\sin\widehat{CAX}} = \dfrac{\sin\widehat{ABX}}{\sin\widehat{ACX}} = \dfrac{\sin(B + \alpha)}{\sin(C + \alpha)}$.

Tương tự $\dfrac{\sin\widehat{CBY}}{\sin\widehat{ABY}} = \dfrac{\sin(C + \alpha)}{\sin(A + \alpha)}$; $\dfrac{\sin\widehat{ACZ}}{\sin\widehat{BCZ}} = \dfrac{\sin(A + \alpha)}{\sin(B + \alpha)}$.

Do vậy $\dfrac{\sin\widehat{BAX}}{\sin\widehat{CAX}}\cdot\dfrac{\sin\widehat{CBY}}{\sin\widehat{ABY}}\cdot\dfrac{\sin\widehat{ACZ}}{\sin\widehat{BCZ}} = 1$. Theo định lí Ceva dạng lượng giác thì $AX, BY, CZ$ đồng quy. $\blacksquare$

### Bài toán 6

*Cho lục giác $AZBXCY$ có $XB = XC$, $YC = YA$, $ZA = ZB$. Chứng minh rằng các đường vuông góc kẻ từ $A, B, C$ tương ứng xuống $YZ, ZX, XY$ đồng quy.* *(USAMO)*

**Lời giải.** Gọi $(O_1)$ là đường tròn tâm $X$, bán kính $XB$; $(O_2)$ là đường tròn tâm $Y$, bán kính $YC$ và $(O_3)$ là đường tròn tâm $Z$, bán kính $ZA$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/08-hinh-4.svg' | relative_url }}" alt="Hình 4 — Trục đẳng phương và đồng quy AD, BE, CF">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $D, E, F$ lần lượt là chân đường cao hạ từ $A$ xuống $YZ$, $B$ xuống $ZX$, $C$ xuống $XY$. Dễ thấy có $AD, BE, CF$ lần lượt là trục đẳng phương của các cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$. Do đó $AD, BE, CF$ đồng quy. $\blacksquare$

### Bài toán 7

*Cho lục giác $AZBXCY$ có $XB = XC$, $YC = YA$, $ZA = ZB$. Gọi $A_1, B_1, C_1$ lần lượt là trung điểm của $BC, CA, AB$; $\Delta_x, \Delta_y, \Delta_z$ là các đường thẳng qua $A_1, B_1, C_1$ tương ứng vuông góc với $YZ, ZX, XY$. Chứng minh rằng ba đường thẳng $\Delta_x, \Delta_y, \Delta_z$ đồng quy.*

**Lời giải.** *(h. 5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/08-hinh-5.svg' | relative_url }}" alt="Hình 5 — Định lí Carnot cho Δx, Δy, Δz">
  <figcaption>Hình 5</figcaption>
</figure>

Giả sử $\Delta_x, \Delta_y, \Delta_z$ cắt $YZ, ZX, XY$ lần lượt tại $M, N, P$. Ta có
$$\begin{aligned}
(MY^2 - MZ^2) + (NZ^2 - NX^2) + (PX^2 - PY^2) &= (A_1Y^2 - A_1Z^2) + (B_1Z^2 - B_1X^2) + (C_1X^2 - C_1Y^2) \\
&= (XC_1^2 - XB_1^2) + (YA_1^2 - YC_1^2) + (ZB_1^2 - ZA_1^2) \\
&= (A_1C_1^2 - A_1B_1^2) + (B_1A_1^2 - B_1C_1^2) + (C_1B_1^2 - C_1A_1^2) = 0
\end{aligned}$$
(do $XA_1 \perp B_1C_1$, $YB_1 \perp C_1A_1$, $ZC_1 \perp A_1B_1$). Theo định lí Carnot ta có ba đường thẳng $\Delta_x, \Delta_y, \Delta_z$ đồng quy. $\blacksquare$

### Bài toán 8 *(Định lí Napoleon)*

*Cho tam giác $ABC$. Dựng các tam giác đều $BCX, CAY, ABZ$ bên ngoài tam giác $ABC$. Chứng minh rằng tâm của các tam giác đó tạo thành một tam giác đều.*

**Lời giải.** Gọi $A_0, B_0, C_0$ lần lượt là tâm của các tam giác $BCX, CAY, ABZ$. Dễ thấy rằng $A_0BC$; $B_0CA$; $C_0AB$ là các tam giác cân đồng dạng có góc ở đáy $30^\circ$.

Xét các phép đồng dạng thuận
$$Z_1 = Z(C, 30^\circ, \sqrt{3}), \qquad Z_2 = Z\left(B, 30^\circ, \frac{1}{\sqrt{3}}\right).$$
Ta có $Z_1: A_0 \mapsto X, B_0 \mapsto A$ và $Z_2: X \mapsto A_0, A \mapsto C_0$. Suy ra $Z_2 \circ Z_1: B_0 \mapsto C_0, A_0 \mapsto A_0$.

Mặt khác, $k_1k_2 = \sqrt{3}\cdot\dfrac{1}{\sqrt{3}} = 1$ và $\varphi_1 + \varphi_2 = 60^\circ$ nên $Z_2 \circ Z_1$ là một phép dời hình, cụ thể là phép quay góc $60^\circ$, tâm $A_0$ biến $B_0$ thành $C_0$. Vậy tam giác $A_0B_0C_0$ là tam giác đều. Bài toán đã được chứng minh. $\blacksquare$

### Bài toán dành cho bạn đọc

**Bài toán 9.** *Cho tam giác $ABC$. Dựng các tam giác đều $BCX, CAY, ABZ$ bên ngoài tam giác $ABC$. Chứng minh rằng $S_{XYZ} \ge S_{ABC}$. Đẳng thức xảy ra khi nào?*
