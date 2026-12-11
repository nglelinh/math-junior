---
layout: thtt_article
title: "Một số dạng toán về cực đại, cực tiểu của hàm số"
slug: "05-mot-so-dang-toan-ve-cuc-dai-cuc-tieu-cua-ham-so"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 357
month: "03"
year: 2007
magazine_pages: "7–8, 5"
pages: "7–8, 5"
lang: vi
permalink: /thtt/357/05-mot-so-dang-toan-ve-cuc-dai-cuc-tieu-cua-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

## I. Một số kiến thức chung về cực trị của các hàm số trong chương trình phổ thông

### 1) Hàm số $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$)

Ta có $y' = 3ax^2 + 2bx + c$, $\Delta' = b^2 - 3ac$.

- Nếu $\Delta' \le 0$ thì $y'$ không đổi dấu, HS không có cực trị.
- Nếu $\Delta' > 0$ thì PT $y' = 0$ có hai nghiệm phân biệt và $y'$ đổi dấu qua nghiệm nên hàm số có cực đại (CĐ) và cực tiểu (CT).
- Hai điểm CĐ và CT đối xứng với nhau qua điểm uốn.

Chia đa thức $y$ cho $y'$, ta được $y = y'\cdot q(x) + r(x)$, trong đó $q(x), r(x)$ là các nhị thức bậc nhất và lần lượt là thương, số dư của phép chia nói trên.

Giả sử đồ thị có điểm CĐ, CT là $(x_1; y_1), (x_2; y_2)$. Vì $y'(x_1) = y'(x_2) = 0$ nên tọa độ các điểm CĐ, CT thỏa mãn $y = r(x)$. Đó chính là PT đường thẳng đi qua hai điểm CĐ, CT của đồ thị.

### 2) Hàm số $y = ax^4 + bx^2 + c$ ($a \neq 0$)

Ta có $y' = 2x(2ax^2 + b)$.

- Nếu $ab \ge 0$, hàm số có một cực trị tại $x = 0$.
- Nếu $ab < 0$, hàm số có ba điểm cực trị. Vì đồ thị nhận trục tung làm trục đối xứng nên ba điểm cực trị luôn tạo thành một tam giác cân.

### 3) Hàm số $y = \dfrac{ax^2 + bx + c}{a'x + b'}$ ($a$ và $a' \neq 0$)

Ta có

$$y' = \frac{aa'x^2 + 2ab'x + bb' - a'c}{(a'x + b')^2}.$$

Gọi tam thức trên tử số của $y'$ là $f(x)$. Hàm số có cực trị khi PT $y' = 0$ có hai nghiệm phân biệt khác $x_0 = -\dfrac{b'}{a'}$. Ta được điều kiện

$$\begin{cases} \Delta' > 0 \\ f(x_0) \neq 0. \end{cases}$$

Hai điểm CĐ, CT đối xứng với nhau qua giao điểm của hai đường tiệm cận.

Với hàm số có dạng $y = \dfrac{u}{v}$ thì $y' = \dfrac{u'v - v'u}{v^2}$. Khi $y' = 0$ ta có $u'v = v'u$ hay $\dfrac{u}{v} = \dfrac{u'}{v'}$.

Do đó tọa độ các điểm CĐ, CT thỏa mãn

$$y = \frac{2a}{a'}\cdot x + \frac{b}{a'}.$$

Đó chính là PT đường thẳng đi qua hai điểm CĐ, CT của đồ thị.

Trong phần áp dụng dưới đây, các bước tìm điều kiện để hàm số có cực trị cũng như các tính toán chi tiết xin dành cho bạn đọc tự thực hiện.

## II. Áp dụng

### 1. Hàm số đa thức

**Thí dụ 1.** *Cho hàm số $y = x^3 - 3x^2 - mx + 2$. Tìm $m$ để hàm số có CĐ và CT đồng thời hai điểm CĐ, CT của đồ thị cách đều đường thẳng $(d)$ có phương trình $y = x - 1$.*

**Lời giải.** $y' = 3x^2 - 6x - m$. Hàm số có CĐ, CT khi $m > -3$.

Chia đa thức $y$ cho $y'$, ta được

$$y = y'\left(\frac{x}{3} - \frac{1}{3}\right) - 2\left(\frac{m}{3} + 1\right)x + 2 - \frac{m}{3}.$$

Giả sử đồ thị có điểm CĐ, CT là $A(x_1; y_1), B(x_2; y_2)$. PT đường thẳng đi qua hai điểm CĐ, CT là

$$y = -2\left(\frac{m}{3} + 1\right)x + 2 - \frac{m}{3} \qquad (d_1).$$

Các điểm CĐ, CT cách đều đường thẳng $(d)$ trong hai trường hợp sau:

*Trường hợp 1.* $(d_1) \parallel (d)$

$$\Leftrightarrow \begin{cases} -2\left(\dfrac{m}{3} + 1\right) = 1 \\[6pt] 2 - \dfrac{m}{3} \neq -1 \end{cases} \Leftrightarrow m = -\frac{9}{2} < -3 \text{ (loại)}.$$

*Trường hợp 2.* Trung điểm của đoạn $AB$ nằm trên $(d)$. Tọa độ trung điểm $AB$ là $E$:

$$\begin{cases} x = \dfrac{x_1 + x_2}{2} = 1 \\ y = -m. \end{cases}$$

Vì $E(1; -m) \in (d)$, suy ra $m = 0$. $\square$

**Thí dụ 2.** *Cho hàm số $y = x^4 - 2mx^2 + m - 1$. Tìm $m$ để đồ thị của hàm số có ba điểm cực trị tạo thành ba đỉnh của một tam giác đều.*

**Lời giải.** Ta có $y' = 4x(x^2 - m)$, $y' = 0 \Leftrightarrow x = 0; x^2 = m$. Hàm số có ba cực trị khi $m > 0$. Tọa độ ba điểm cực trị là $A(0; m-1)$, $B(-\sqrt{m}; -m^2+m-1)$, $C(\sqrt{m}; -m^2+m-1)$.

Ta luôn có $AB = AC$, nên tam giác $ABC$ đều khi $AB^2 = BC^2$. Lúc đó

$$m^4 + m = 4m \Leftrightarrow m = \sqrt[3]{3}. \quad \square$$

*Lưu ý.* Các bạn hãy tự đề xuất và giải bài toán trên trong trường hợp tam giác $ABC$ là vuông cân hoặc có góc bằng $120^\circ$.

### 2. Hàm số phân thức

**Thí dụ 3.** *Cho hàm số $y = \dfrac{x^2 - (3m+2)x + m + 4}{x - 1}$. Tìm $m$ để hàm số có CĐ và CT và khoảng cách giữa hai điểm CĐ, CT của đồ thị nhỏ hơn $3$.*

**Lời giải.** Ta có $y' = \dfrac{x^2 - 2x + 2m - 2}{(x - 1)^2}$. Hàm số có CĐ, CT khi $m < \dfrac{3}{2}$. Giả sử đồ thị có các điểm CĐ, CT là $A(x_1; y_1), B(x_2; y_2)$. Khi đó

$$y_1 = 2x_1 - 3m - 2; \qquad y_2 = 2x_2 - 3m - 2.$$

Theo định lí Viète $x_1 + x_2 = 2$; $x_1 x_2 = 2m - 2$. Ta có

$$AB^2 = (x_1 - x_2)^2 + (y_1 - y_2)^2 = 5(x_1 - x_2)^2 = 5\bigl[(x_1 + x_2)^2 - 4x_1 x_2\bigr] = 60 - 40m.$$

$$AB < 3 \Leftrightarrow AB^2 = 60 - 40m < 9 \Leftrightarrow m > \frac{51}{40}.$$

*Đáp số:* $\dfrac{51}{40} < m < \dfrac{3}{2}$. $\square$

**Thí dụ 4.** *Cho hàm số $y = \dfrac{x^2 + mx + 3}{x + 1}$. Tìm $m$ để hàm số có CĐ và CT đồng thời hai điểm CĐ, CT của đồ thị nằm về hai phía của đường thẳng $(d): 2x + y - 1 = 0$.*

**Lời giải.** $y' = \dfrac{x^2 + 2x + m - 3}{(x + 1)^2}$. Hàm số có CĐ, CT khi $m < 4$. Giả sử đồ thị có điểm CĐ, CT là $A(x_1; y_1), B(x_2; y_2)$. Ta có $y_1 = 2x_1 + m$; $y_2 = 2x_2 + m$.

$A, B$ nằm về hai phía của đường thẳng $(d)$ khi:

$$(2x_1 + y_1 - 1)(2x_2 + y_2 - 1) < 0 \Leftrightarrow (4x_1 + m - 1)(4x_2 + m - 1) < 0$$

$$\Leftrightarrow 16x_1 x_2 + 4(m - 1)(x_1 + x_2) + (m - 1)^2 < 0.$$

Theo định lí Viète $x_1 + x_2 = -2$; $x_1 x_2 = m - 3$. Thay vào BPT trên, ta được

$$m^2 + 6m - 39 < 0 \Rightarrow -3 - 4\sqrt{3} < m < -3 + 4\sqrt{3}. \quad \square$$

*Lưu ý.* Hai điểm $A, B$ nằm về hai phía của đường $f(x, y) = 0$ khi $f(x_1, y_1)\cdot f(x_2, y_2) < 0$.

**Thí dụ 5.** *Cho hàm số $y = \dfrac{x^2 - (m+3)x + 3m + 1}{x - 1}$. Tìm $m$ để hàm số có CĐ và CT và các giá trị CĐ, CT của hàm số cùng âm.*

**Lời giải.** $y' = \dfrac{x^2 - 2x - 2m + 2}{(x - 1)^2}$. Hàm số có CĐ và CT khi $m > \dfrac{1}{2}$. Giả sử đồ thị có điểm CĐ và CT là $(x_1; y_1), (x_2; y_2)$.

Ta có $y_1 = 2x_1 - m - 3$; $y_2 = 2x_2 - m - 3$. Theo định lí Viète $x_1 + x_2 = 2$; $x_1 x_2 = -2m + 2$. Từ đó

$$\begin{cases} y_1 + y_2 = -2m - 2 \\ y_1 y_2 = m^2 - 6m + 5. \end{cases}$$

Ta có $y_{\text{CĐ}} < 0, y_{\text{CT}} < 0$ khi

$$\begin{cases} y_1 + y_2 = -2m - 2 < 0 \\ y_1 y_2 = m^2 - 6m + 5 > 0. \end{cases}$$

Giải hệ trên và kết hợp với điều kiện $m > \dfrac{1}{2}$, ta được $\dfrac{1}{2} < m < 1$ hoặc $m > 5$. $\square$

## Bài tập làm thêm

**Bài 1.** Cho hàm số $y = (x - m)^2(x - 1)$. Tìm $m$ để hàm số có cực đại, cực tiểu và tìm quỹ tích điểm cực tiểu của đồ thị.

**Bài 2.** Cho hàm số $y = x^3 - x^2 + mx + 1$. Tìm $m$ để hàm số có cực đại, cực tiểu thỏa mãn $\dfrac{y_{\text{CĐ}}}{x_{\text{CĐ}}} + \dfrac{y_{\text{CT}}}{x_{\text{CT}}} < 3$.

**Bài 3.** Cho hàm số $y = \dfrac{x^2 - (2m+5)x + m + 3}{x + 1}$. Tìm $m$ để hàm số có cực trị tại điểm $x > 1$. Hãy xác định đó là điểm cực đại hay cực tiểu của đồ thị.
