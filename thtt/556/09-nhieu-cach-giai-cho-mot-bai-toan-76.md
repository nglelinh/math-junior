---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Giải bài toán 76 – Đề bài toán 78"
slug: "nhieu-cach-giai-cho-mot-bai-toan-76"
section: "Nhiều cách giải cho một bài toán"
author: "Hoàng Ngọc Hùng, Lê Mai, Trương Quang An"
issue: 556
month: 10
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/556/nhieu-cach-giai-cho-mot-bai-toan-76/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Biểu trưng chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 76

**BÀI TOÁN 76.** *Cho lăng trụ đều $ABC.A'B'C'$ có cạnh đáy bằng $a$ và $AB' \perp BC'$. Tính thể tích của khối lăng trụ $ABC.A'B'C'$.*

### Cách 1. Dựng hình phụ bằng cách lấy $E$ là điểm đối xứng với $C$ qua điểm $B$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-09-1.svg' | relative_url }}" alt="Cách 1: Lấy E đối xứng với C qua B">
</figure>

Ta có: $AB = \dfrac{1}{2}CE = a$. Khi đó tam giác $ACE$ vuông tại $A \Rightarrow AE = \sqrt{CE^2 - AC^2} = a\sqrt{3}$.

Tứ giác $BEB'C'$ là hình bình hành suy ra $BC' \parallel EB'$. Do $AB' \perp BC'$ nên $AB' \perp B'E$.

Mặt khác, ta có: $BC' = EB' = AB'$ nên tam giác $AB'E$ vuông cân tại $B'$, suy ra $AB' = \dfrac{AE}{\sqrt{2} } = \dfrac{a\sqrt{3} }{\sqrt{2} }$.

Xét tam giác $AA'B'$ vuông tại $A'$ ta có:

$$AA' = \sqrt{AB'^2 - A'B'^2} = \frac{a\sqrt{2} }{2}.$$

Vậy $V = \dfrac{a^2\sqrt{3} }{4} \cdot \dfrac{a\sqrt{2} }{2} = \dfrac{a^3\sqrt{6} }{8}$.

### Cách 2. Dựng hình phụ bằng cách lấy $D$ đối xứng với $A'$ qua $B'$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-09-2.svg' | relative_url }}" alt="Cách 2: Lấy D đối xứng với A' qua B'">
</figure>

Xét hình chữ nhật bằng nhau $ABB'A'$ và $BCC'B'$, ta có $AB' = BC'$. Mặt khác: $AB = B'D$, $AB \parallel B'D$ nên $AB'DB$ là hình bình hành $\Rightarrow AB' \parallel BD$, suy ra $BC' \perp BD$. Từ đó $\triangle BDC'$ vuông cân tại $B$. Theo cách dựng điểm $D$, tam giác $A'C'D$ vuông tại $C'$ nên:

$$DC' = \sqrt{4a^2 - a^2} = a\sqrt{3}, \qquad BD = \frac{DC'}{\sqrt{2} } = \frac{a\sqrt{3} }{\sqrt{2} }.$$

Suy ra $BB' = \sqrt{BD^2 - B'D^2} = \dfrac{a\sqrt{2} }{2}$. Vậy $V = \dfrac{a^2\sqrt{3} }{4} \cdot \dfrac{a\sqrt{2} }{2} = \dfrac{a^3\sqrt{6} }{8}$.

### Cách 3. Dựng hình hộp $ABCD.A'B'C'D'$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-09-3.svg' | relative_url }}" alt="Cách 3: Dựng hình hộp ABCD.A'B'C'D'">
</figure>

Xét hai hình chữ nhật bằng nhau $ABB'A'$ và $BCC'B'$ ta có $AB' = BC'$. Từ cách dựng ta có $AB' = DC'$, suy ra $BC' = DC'$. Vì tứ giác $AB'C'D$ là hình bình hành nên $AB' \parallel DC'$, suy ra $BC' \perp C'D$. Từ đó $\triangle BDC'$ vuông cân tại $C'$. Xét hình thoi $ABCD$ có cạnh bằng $a$, $\widehat{ABC} = 60^\circ$ suy ra $BD = a\sqrt{3}$. Do tam giác $BDC'$ vuông cân tại $C'$ suy ra:

$$BC' = \frac{BD}{\sqrt{2} } = \frac{a\sqrt{3} }{\sqrt{2} } \Rightarrow CC' = \sqrt{BC'^2 - BC^2} = \frac{a\sqrt{2} }{2}.$$

Vậy $V = \dfrac{a^2\sqrt{3} }{4} \cdot \dfrac{a\sqrt{2} }{2} = \dfrac{a^3\sqrt{6} }{8}$.

### Cách 4. Phương pháp vectơ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-09-4.svg' | relative_url }}" alt="Cách 4: Phương pháp vectơ với x = BA, y = BC, z = BB'">
</figure>

Đặt $\overrightarrow{BA} = \vec{x}, \; \overrightarrow{BC} = \vec{y}, \; \overrightarrow{BB'} = \vec{z}$. Khi đó ta có $|\vec{x}| = |\vec{y}| = a$, $|\vec{z}| = BB'$ và $\vec{x} \cdot \vec{z} = 0$, $\vec{y} \cdot \vec{z} = 0$,

$$\begin{aligned}
\overrightarrow{AB'} \cdot \overrightarrow{BC'} = 0 &\Leftrightarrow (-\vec{x} + \vec{z})(\vec{y} + \vec{z}) = 0 \\
&\Leftrightarrow -\vec{x} \cdot \vec{y} + \vec{z}^2 = 0 \\
&\Leftrightarrow -a^2\cos(\vec{x}; \vec{y}) + BB'^2 = 0 \Leftrightarrow BB'^2 = a^2 \cos 60^\circ \\
&\Leftrightarrow BB'^2 = \frac{a^2}{2} \Leftrightarrow BB' = \frac{a\sqrt{2} }{2}.
\end{aligned}$$

Vậy $V = \dfrac{a^2\sqrt{3} }{4} \cdot \dfrac{a\sqrt{2} }{2} = \dfrac{a^3\sqrt{6} }{8}$.

### Cách 5. Phương pháp tọa độ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-09-5.svg' | relative_url }}" alt="Cách 5: Chọn hệ trục tọa độ Oxyz với A trùng O">
</figure>

Chọn hệ trục tọa độ $Oxyz$ với $A \equiv O \Rightarrow A(0; 0; 0)$, $C \in Oy \Rightarrow C(0; a; 0)$, $C'(0; a; h)$ ($h > 0$), $A' \in Oz \Rightarrow A'(0; 0; h)$. Do tam giác $\triangle ABC$ đều suy ra $B\left(\dfrac{a\sqrt{3} }{2}; \dfrac{a}{2}; 0\right)$, $B'\left(\dfrac{a\sqrt{3} }{2}; \dfrac{a}{2}; h\right)$.

Ta có: $\overrightarrow{AB'} = \left(\dfrac{a\sqrt{3} }{2}; \dfrac{a}{2}; h\right)$, $\overrightarrow{BC'} = \left(-\dfrac{a\sqrt{3} }{2}; \dfrac{a}{2}; h\right)$.

Do $\overrightarrow{AB'} \cdot \overrightarrow{BC'} = 0$ nên

$$-\frac{3a^2}{4} + \frac{a^2}{4} + h^2 = 0 \Leftrightarrow h = \frac{a\sqrt{2} }{2}.$$

Vậy $V = \dfrac{a^2\sqrt{3} }{4} \cdot \dfrac{a\sqrt{2} }{2} = \dfrac{a^3\sqrt{6} }{8}$.

*Chú ý.* Với mỗi bài toán, tìm ra được nhiều lời giải khác nhau mang lại niềm vui lớn, giúp học sinh rèn luyện tư duy hình học không gian sâu sắc hơn thay vì chỉ tìm đáp số trắc nghiệm.

*HOÀNG NGỌC HÙNG (GV THPT Kỳ Anh, Hà Tĩnh)*

*Nhận xét.* Kỳ này có các bạn đọc ở Đồng Tháp, TP. Hồ Chí Minh, Long An, Bình Định cũng đóng góp nhiều cách giải tốt tương tự như tác giả Hoàng Ngọc Hùng.

*LÊ MAI (Hà Nội)*

## Đề bài toán 78

*Mời các bạn gửi lời giải BÀI TOÁN 78 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.11.2023.*

**BÀI TOÁN 78.** *Cho tứ diện $ABCD$ có $AB = CD = a, \; AC = BD = b, \; AD = BC = c$ (tứ diện gần đều). Tính thể tích tứ diện $ABCD$.*

*TRƯƠNG QUANG AN (Xã Nghĩa Thắng, huyện Tư Nghĩa, Quảng Ngãi)*
