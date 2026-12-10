---
layout: thtt_article
title: "Các phương pháp viết phương trình phân giác một góc của tam giác"
slug: "08-dien-dan-phan-giac"
section: "Diễn đàn dạy và học Toán"
author: "Trần Lương Công Khanh (Sở GD–ĐT Bình Thuận)"
issue: 259
month: 1
year: 1999
magazine_pages: "17–18"
lang: vi
permalink: /thtt/259/08-dien-dan-phan-giac/
---

Sách Hình học lớp 12 (không chuyên ban) và lớp 10 (ban KHTN) có trình bày về phương trình phân giác của góc tạo bởi hai đường thẳng cắt nhau $(d_1): a_1 x + b_1 y + c_1 = 0$ và $(d_2): a_2 x + b_2 y + c_2 = 0$:

$$\frac{a_1 x + b_1 y + c_1}{\sqrt{a_1^2 + b_1^2}} = \pm \frac{a_2 x + b_2 y + c_2}{\sqrt{a_2^2 + b_2^2}}. \tag{1}$$

Trong thực hành, học sinh thường lúng túng trong việc chọn một trong hai dấu $\pm$ ở công thức $(1)$. Bài viết trình bày $4$ phương pháp thông qua một ví dụ chung:

> **Ví dụ.** Trong mặt phẳng $Oxy$, cho $A(19,\;\sqrt{35})$, $B(2,\;0)$, $C(18,\;0)$. Viết phương trình phân giác trong góc $A$.

## Phương pháp 1: Dùng tính chất phân giác và điểm chia đoạn thẳng theo tỉ số $k$

Nếu $T$ là giao điểm của phân giác trong góc $A$ với cạnh $BC$ thì $\dfrac{TB}{TC} = \dfrac{AB}{AC} = \dfrac{18}{6} = 3$, nên $\overrightarrow{TB} = -3\overrightarrow{TC}$ ($T$ chia đoạn $BC$ theo tỉ số $-3$). Do đó:

$$x_T = \frac{x_B + 3x_C}{1 + 3} = 14, \qquad y_T = \frac{y_B + 3y_C}{1 + 3} = 0.$$

Vậy phương trình phân giác trong $AT$ là:

$$\frac{x - 19}{14 - 19} = \frac{y - \sqrt{35}}{0 - \sqrt{35}} \iff \sqrt{35}x - 5y - 14\sqrt{35} = 0 \iff 7x - \sqrt{35}y - 98 = 0.$$

*Chú ý:* Giao điểm $S$ của phân giác ngoài góc $A$ với $BC$ có tọa độ $S(26,\;0)$, cho phương trình phân giác ngoài $(AS): 5x + \sqrt{35}y - 130 = 0$.

## Phương pháp 2: Tìm vectơ chỉ phương của đường phân giác

Ta có $\overrightarrow{AB} = (-17,\; -\sqrt{35})$ với $|\overrightarrow{AB}| = 18$, và $\overrightarrow{AC} = (-1,\; -\sqrt{35})$ với $|\overrightarrow{AC}| = 6$.

Đặt $\vec{a} = \dfrac{6}{18}\overrightarrow{AB} = \left(-\dfrac{17}{3},\; -\dfrac{\sqrt{35}}{3}\right)$ và $\vec{b} = \overrightarrow{AC} = (-1,\; -\sqrt{35})$. Vì $|\vec{a}| = |\vec{b}| = 6$ nên $\vec{v} = \vec{a} + \vec{b} = \left(-\dfrac{20}{3},\; -\dfrac{4\sqrt{35}}{3}\right)$ là vectơ chỉ phương của phân giác trong góc $A$; rút gọn thành $(5,\;\sqrt{35})$.

Phương trình tham số của phân giác trong góc $A$:

$$\begin{cases} x = 19 + 5t \\ y = \sqrt{35} + \sqrt{35}t \end{cases} (t \in \mathbb{R}) \iff 7x - \sqrt{35}y - 98 = 0.$$

*(Vectơ $\vec{a} - \vec{b}$ là vectơ chỉ phương của phân giác ngoài góc $A$.)*

## Phương pháp 3: Dùng tính chất miền định bởi đường thẳng

Phương trình các cạnh là $(AB): \sqrt{35}x - 17y - 2\sqrt{35} = 0$ và $(AC): \sqrt{35}x - y - 18\sqrt{35} = 0$. Phương trình phân giác có dạng:

$$\frac{\sqrt{35}x - 17y - 2\sqrt{35}}{18} = \alpha \frac{\sqrt{35}x - y - 18\sqrt{35}}{6} \quad (\alpha \in \{\pm 1\}).$$

Hay $\sqrt{35}(1 - 3\alpha)x + (3\alpha - 17)y + \sqrt{35}(54\alpha - 2) = 0$. Vì $B$ và $C$ nằm khác phía đối với phân giác trong nên giá trị vế trái tại $B$ ($48\alpha\sqrt{35}$) và tại $C$ ($16\sqrt{35}$) phải trái dấu $\implies \alpha = -1$, cho $7x - \sqrt{35}y - 98 = 0$. (Còn phân giác ngoài ứng với $\alpha = 1$: $5x + \sqrt{35}y - 130 = 0$.)

## Phương pháp 4: Đưa về phân giác góc nhọn (hoặc góc tù)

Với $(d_1), (d_2)$ có vectơ pháp tuyến $\vec{n}_1, \vec{n}_2$ và $t_1, t_2$ là khoảng cách đại số từ $M(x, y)$ đến $(d_1), (d_2)$:

| Điều kiện | Phân giác góc nhọn | Phân giác góc tù |
| --- | --- | --- |
| $\vec{n}_1 \cdot \vec{n}_2 > 0$ | $t_1 = -t_2$ | $t_1 = t_2$ |
| $\vec{n}_1 \cdot \vec{n}_2 < 0$ | $t_1 = t_2$ | $t_1 = -t_2$ |

Áp dụng: $\overrightarrow{AB}\cdot\overrightarrow{AC} = 17 + 35 > 0 \implies \angle BAC$ nhọn. Hai vectơ pháp tuyến $\vec{n}_1 = (\sqrt{35},\,-17)$ và $\vec{n}_2 = (\sqrt{35},\,-1)$ có $\vec{n}_1 \cdot \vec{n}_2 = 35 + 17 > 0$, nên phân giác góc nhọn $\angle BAC$ là $t_1 = -t_2$:

$$\frac{\sqrt{35}x - 17y - 2\sqrt{35}}{18} = -\frac{\sqrt{35}x - y - 18\sqrt{35}}{6} \iff 7x - \sqrt{35}y - 98 = 0.$$

*(Phương pháp này không áp dụng khi góc $\angle BAC = 90^\circ$.)*
