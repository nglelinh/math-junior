---
layout: thtt_article
title: "Phương pháp viết phương trình đường phân giác"
slug: "07-phuong-phap-viet-phuong-trinh-duong-phan-giac"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Tuấn Lâm (GV THPT Thành Nhân, TP. Hồ Chí Minh)"
issue: 412
month: "10"
year: 2011
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/412/07-phuong-phap-viet-phuong-trinh-duong-phan-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Khi lập phương trình đường phân giác của một góc trong mặt phẳng tọa độ, điểm then chốt là phân biệt phân giác trong với phân giác ngoài, cũng như phân giác góc nhọn với phân giác góc tù. Bài viết giới thiệu bốn phương pháp cho góc trong tam giác và ba cách xử lí cho góc giữa hai đường thẳng.

### I. Viết phương trình đường phân giác trong tam giác

#### Phương pháp 1. Tìm chân đường phân giác
*Kiến thức cần nhớ:* $AM, AN$ lần lượt là phân giác trong và ngoài của $\triangle ABC$ khi và chỉ khi $\dfrac{AB}{AC} = \dfrac{\overline{NB}}{\overline{NC}} = -\dfrac{\overline{MB}}{\overline{MC}}$.

**Thí dụ 1.** *Cho $A(2; 6), B(-3; -4), C(5; 0)$. Viết phương trình phân giác trong góc $BAC$.*
*Lời giải.* Có $AB = 5\sqrt{5}, AC = 3\sqrt{5}$, nên $\overrightarrow{MB} = -\dfrac{5}{3}\overrightarrow{MC}$. Suy ra $x_M = \dfrac{x_B + \frac{5}{3}x_C}{1 + \frac{5}{3}} = 2$, $y_M = -\dfrac{3}{2}$, tức $M\left(2; -\dfrac{3}{2}\right)$. Đường thẳng $AM$ có PT $x - 2 = 0$. $\blacksquare$

#### Phương pháp 2. Dùng khoảng cách và tính chất miền mặt phẳng
*Kiến thức cần nhớ:* Với $\Delta : ax + by + c = 0$, hai điểm $M, N$ cùng phía $\Leftrightarrow (ax_M + by_M + c)(ax_N + by_N + c) > 0$, khác phía $\Leftrightarrow$ tích đó $< 0$.

**Thí dụ 2.** *Cho $A(-2; 1), B(2; 3), C(1; -5)$. Viết PT $AB, AC$ và phân giác trong góc $BAC$.*
*Lời giải.* $AB : x - 2y + 4 = 0$, $AC : 2x + y + 3 = 0$. Từ $d(M, AB) = d(M, AC)$ được hai phân giác $\Delta_1 : x + 3y - 1 = 0$ và $\Delta_2 : 3x - y + 7 = 0$. Vì $(x_B + 3y_B - 1)(x_C + 3y_C - 1) = -150 < 0$ nên $B, C$ nằm khác phía đối với $\Delta_1$. Vậy phân giác trong là $\Delta_1 : x + 3y - 1 = 0$ (còn $\Delta_2$ là phân giác ngoài). $\blacksquare$

#### Phương pháp 3. Sử dụng góc giữa hai vectơ
*Kiến thức cần nhớ:* $M$ thuộc phân giác trong góc $BAC \Leftrightarrow \cos(\overrightarrow{AB}, \overrightarrow{AM}) = \cos(\overrightarrow{AC}, \overrightarrow{AM})$; thuộc phân giác ngoài $\Leftrightarrow \cos(\overrightarrow{AB}, \overrightarrow{AM}) = -\cos(\overrightarrow{AC}, \overrightarrow{AM})$.

**Thí dụ 3.** *Cho $A(2; 4), B(4; 8), C(13; 2)$. Viết PT phân giác ngoài góc $BAC$.*
*Lời giải.* $\overrightarrow{AB} = (2; 4) \Rightarrow AB = 2\sqrt{5}$; $\overrightarrow{AC} = (11; -2) \Rightarrow AC = 5\sqrt{5}$. Điều kiện phân giác ngoài:

$$\frac{2(x - 2) + 4(y - 4)}{2\sqrt{5}} = -\frac{11(x - 2) - 2(y - 4)}{5\sqrt{5}} \Leftrightarrow 2x + y - 8 = 0.$$

*(Từ tính vuông góc, suy ra ngay phân giác trong là $x - 2y + 6 = 0$.)* $\blacksquare$

#### Phương pháp 4. Tìm vectơ chỉ phương của đường phân giác
*Kiến thức cần nhớ:* Phân giác trong có VTCP cùng phương với $\dfrac{1}{AB}\overrightarrow{AB} + \dfrac{1}{AC}\overrightarrow{AC}$; phân giác ngoài cùng phương với $\dfrac{1}{AB}\overrightarrow{AB} - \dfrac{1}{AC}\overrightarrow{AC}$.

**Thí dụ 4.** *Cho $A(-3; -4), B(2; 6), C(5; 0)$. Viết PT phân giác trong góc $BAC$.*
*Lời giải.* $\overrightarrow{AB} = (5; 10), AB = 5\sqrt{5}$; $\overrightarrow{AC} = (8; 4), AC = 4\sqrt{5}$. Ta có $\dfrac{1}{AB}\overrightarrow{AB} + \dfrac{1}{AC}\overrightarrow{AC} = \dfrac{1}{\sqrt{5}}(3; 3)$, chọn VTCP $\vec{u} = (3; 3)$. PT phân giác trong là $x - y - 1 = 0$. $\blacksquare$

### II. Lập phương trình đường phân giác của góc nhọn, góc tù

**Thí dụ 5.** *Lập PT đường phân giác của góc nhọn tạo bởi $d_1 : x - y + 4 = 0$ và $d_2 : x + 7y - 12 = 0$.*

- *Cách 1 (Khoảng cách):* Hai đường phân giác là $\Delta_1 : x - 3y + 8 = 0$ và $\Delta_2 : 3x + y + 4 = 0$. Lấy $K(0; 4) \in d_1 \setminus d_2$, tính được $d(K, \Delta_1) = \dfrac{4}{\sqrt{10}} < \dfrac{8}{\sqrt{10}} = d(K, \Delta_2)$, nên phân giác góc nhọn là $\Delta_1 : x - 3y + 8 = 0$.
- *Cách 2 (Tích vô hướng):* Giao điểm $I(-2; 2)$. Lấy $A(0; 4) \in d_1$, $B(12; 0) \in d_2$, có $\overrightarrow{IA}\cdot\overrightarrow{IB} = 24 > 0$ nên $\widehat{AIB}$ nhọn. Giải $\cos(\overrightarrow{IA}, \overrightarrow{IM}) = \cos(\overrightarrow{IB}, \overrightarrow{IM})$ được $x - 3y + 8 = 0$.
- *Cách 3 (Dấu tích vô hướng hai vectơ pháp tuyến):* Với $\vec{n}_1 = (1; -1), \vec{n}_2 = (1; 7)$ có $\vec{n}_1\cdot\vec{n}_2 = -6 < 0$. Theo quy tắc: với hai phân giác $\Delta_1$ (dấu $+$) và $\Delta_2$ (dấu $-$), nếu $\vec{n}_1\cdot\vec{n}_2 > 0$ thì $\Delta_1$ là phân giác góc nhọn, còn nếu $\vec{n}_1\cdot\vec{n}_2 < 0$ thì $\Delta_2$ là phân giác góc nhọn. Ở đây $\Delta_2 : \dfrac{x - y + 4}{\sqrt{2}} = -\dfrac{x + 7y - 12}{5\sqrt{2}}$ *(bản in ghi dấu $+$ cho $x - 3y + 8 = 0$; thực tế rút gọn dấu $+$ cho $x - 3y + 8 = 0$ do $\frac{x-y+4}{\sqrt{2}} = \frac{x+7y-12}{5\sqrt{2}} \Leftrightarrow 5x-5y+20 = x+7y-12 \Leftrightarrow x-3y+8=0$ — tức khi $\vec{n}_1\cdot\vec{n}_2 < 0$ thì dấu $+$ là phân giác góc nhọn!)*. $\blacksquare$

### Bài tập

1. Cho $A\left(\dfrac{7}{4}; 3\right), B(1; 2), C(-4; 3)$. Viết PT phân giác trong góc $BAC$.
2. Cho $\triangle ABC$ có $AB : 7x + y - 10 = 0$, $AC : x - y - 6 = 0$, $BC : x + 7y - 6 = 0$. a) Viết PT phân giác trong góc $BAC$ và $ABC$. b) Tìm tâm đường tròn nội tiếp $\triangle ABC$.
3. Cho $\triangle ABC$ có $C(-2; -4)$, trọng tâm $G(0; 4)$, trung điểm $AC$ là $M(2; 0)$. Tìm tâm nội tiếp $\triangle ABC$.
4. Cho $\triangle ABC$ có chân phân giác trong, ngoài góc $A$ là $M(1; 2), N(2; 4)$ và cạnh $AC : x - y - 4 = 0$. Tìm các đỉnh của tam giác.
5. Cho $d_1 : x - 2y + 5 = 0$, $d_2 : 2x - y - 2 = 0$. a) Viết PT phân giác góc tù giữa $d_1, d_2$. b) Viết PT đường thẳng qua $M(1; 1)$ cùng $d_1, d_2$ tạo tam giác cân có đỉnh tại giao điểm $d_1 \cap d_2$.
6. Cho $d_1 : y - 3 = 0$, $d_2 : x - y + 2 = 0$. Tìm tập hợp các điểm cách đều $d_1$ và $d_2$.
