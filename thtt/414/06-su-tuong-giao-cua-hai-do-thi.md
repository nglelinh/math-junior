---
layout: thtt_article
title: "Sự tương giao của hai đồ thị"
slug: "06-su-tuong-giao-cua-hai-do-thi"
section: "Chuẩn bị thi vào đại học"
author: "Trịnh Xuân Tình (GV THPT Phú Xuyên B, Hà Nội)"
issue: 414
month: "12"
year: 2011
magazine_pages: "8–9, 5"
pages: "8–9, 5"
lang: vi
permalink: /thtt/414/06-su-tuong-giao-cua-hai-do-thi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

### A. Một số kiến thức cơ bản

- Cho hàm số $y = f(x)$ có đồ thị là $(C_1)$ và hàm số $y = g(x)$ có đồ thị là $(C_2)$. Tọa độ giao điểm của $(C_1)$ và $(C_2)$ là nghiệm của hệ $\begin{cases} y = f(x) \\ y = g(x). \end{cases}$ Phương trình (PT) hoành độ giao điểm của $(C_1)$ và $(C_2)$ là $f(x) = g(x)$. Số giao điểm của $(C_1)$ và $(C_2)$ chính là số nghiệm của PT $f(x) = g(x)$.
- Trên mặt phẳng tọa độ $Oxy$, giả sử $A(x_A; y_A), \; B(x_B; y_B)$. Khi đó $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- Phương trình $ax^2 + bx + c = 0 \; (a \ne 0)$ có hai nghiệm $x_1, x_2$ thì $|x_2 - x_1| = \dfrac{\sqrt{\Delta}}{|a|}$. Nếu $b = 2b'$ thì $|x_2 - x_1| = \dfrac{2\sqrt{\Delta'}}{|a|}$.

---

### B. Một số bài toán

#### 1. Bài toán về giao điểm của đồ thị hàm số $y = ax^3 + bx^2 + cx + d \; (a \ne 0)$ và đường thẳng $y = mx + n$

**Thí dụ 1.** *Cho hàm số $y = x^3 - 3x + 2$ có đồ thị là $(C)$. Gọi $d$ là đường thẳng đi qua điểm $A(3; 20)$ và có hệ số góc $m$. Tìm $m$ để đường thẳng $d$ cắt $(C)$ tại ba điểm phân biệt có hoành độ lớn hơn $-2$.*

**Lời giải.** Đường thẳng $d$ có PT $y = m(x - 3) + 20$. PT hoành độ giao điểm của $d$ và $(C)$ là

$$x^3 - 3x + 2 = m(x - 3) + 20 \Leftrightarrow (x - 3)(x^2 + 3x + 6 - m) = 0 \Leftrightarrow \left[\begin{array}{l} x = 3 \\ x^2 + 3x + 6 - m = 0. \quad (1) \end{array}\right.$$

Để $d$ cắt $(C)$ tại ba điểm phân biệt có hoành độ lớn hơn $-2$ thì PT (1) phải có hai nghiệm phân biệt lớn hơn $-2$ và khác $3$. Đặt $t = x + 2$ thì PT (1) trở thành $f(t) = t^2 - t + 4 - m = 0 \quad (2)$.

PT (1) có hai nghiệm phân biệt lớn hơn $-2$ và khác $3$ khi PT (2) có hai nghiệm dương phân biệt khác $5$

$$\Leftrightarrow \begin{cases} \Delta = 4m - 15 > 0 \\ S = 1 > 0 \\ P = 4 - m > 0 \\ f(5) = 24 - m \ne 0 \end{cases} \Leftrightarrow \frac{15}{4} < m < 4. \quad \blacksquare$$

**Thí dụ 2.** *Cho hàm số $y = x^3 - 2x^2 + (1 - m)x + m$ có đồ thị $(C)$ và $m$ là tham số thực. Tìm $m$ để đồ thị $(C)$ cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3$ thỏa mãn điều kiện $x_1^2 + x_2^2 + x_3^2 < 4$.*

**Lời giải.** PT hoành độ giao điểm của đồ thị với trục hoành có dạng

$$x^3 - 2x^2 + (1 - m)x + m = 0 \Leftrightarrow (x - 1)(x^2 - x - m) = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x^2 - x - m = 0. \end{array}\right.$$

Đồ thị $(C)$ cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3 \Leftrightarrow g(x) = x^2 - x - m = 0$ có hai nghiệm phân biệt $x_1, x_2$ khác $1 \Leftrightarrow \begin{cases} \Delta = 1 + 4m > 0 \\ g(1) = -m \ne 0 \end{cases} \Leftrightarrow -\dfrac{1}{4} < m \ne 0$.

$$x_1^2 + x_2^2 + x_3^2 = 1 + x_1^2 + x_2^2 < 4 \Leftrightarrow 1 + (x_1 + x_2)^2 - 2x_1x_2 < 4 \Leftrightarrow m < 1.$$

Vậy $-\dfrac{1}{4} < m < 1 \; (m \ne 0)$ là các giá trị cần tìm. $\blacksquare$

#### 2. Bài toán về giao điểm của đồ thị hàm số $y = ax^4 + bx^2 + c \; (a \ne 0)$ với trục hoành

**Thí dụ 3.** *Cho hàm số $y = x^4 - (3m + 2)x^2 + 3m + 1$ có đồ thị là $(C_m)$, $m$ là tham số thực. Tìm $m$ để $(C_m)$ cắt trục hoành tại bốn điểm phân biệt có hoành độ nhỏ hơn $2$.*

**Lời giải.** PT hoành độ giao điểm giữa $(C_m)$ và $Ox$ là

$$x^4 - (3m + 2)x^2 + 3m + 1 = 0 \Leftrightarrow (x^2 - 1)(x^2 - 3m - 1) = 0 \Leftrightarrow \left[\begin{array}{l} x = \pm 1 \\ x^2 - 3m - 1 = 0. \end{array}\right.$$

$(C_m)$ cắt trục hoành tại bốn điểm phân biệt có hoành độ nhỏ hơn $2$ khi và chỉ khi PT $x^2 - 3m - 1 = 0$ có hai nghiệm phân biệt nhỏ hơn $2$ và khác $\pm 1$, tức

$$\begin{cases} 0 < 3m + 1 < 4 \\ 3m + 1 \ne 1 \end{cases} \Leftrightarrow m \in \left(-\frac{1}{3}; 1\right) \setminus \{0\}. \quad \blacksquare$$

**Thí dụ 4.** *Cho hàm số $y = x^4 - 2mx^2 + 2m - 1$ có đồ thị là $(C_m)$. Tìm $m$ để $(C_m)$ cắt trục hoành tại bốn điểm phân biệt có hoành độ lập thành một cấp số cộng.*

**Lời giải.** PT hoành độ giao điểm của $(C_m)$ với trục hoành là $x^4 - 2mx^2 + 2m - 1 = 0 \Leftrightarrow (x^2 - 1)(x^2 - 2m + 1) = 0$.

Để $(C_m)$ cắt trục hoành tại bốn điểm phân biệt thì $\begin{cases} 2m - 1 > 0 \\ 2m - 1 \ne 1 \end{cases} \Leftrightarrow \dfrac{1}{2} < m \ne 1$.

- Nếu $m > 1$ thì bốn hoành độ tăng dần là $x_1 = -\sqrt{2m - 1}, \; x_2 = -1, \; x_3 = 1, \; x_4 = \sqrt{2m - 1}$. Lập thành cấp số cộng khi $x_1 + x_3 = 2x_2 \Leftrightarrow -\sqrt{2m - 1} + 1 = -2 \Leftrightarrow m = 5$.
- Nếu $\dfrac{1}{2} < m < 1$ thì bốn hoành độ tăng dần là $x_1 = -1, \; x_2 = -\sqrt{2m - 1}, \; x_3 = \sqrt{2m - 1}, \; x_4 = 1$. Lập thành cấp số cộng khi $x_1 + x_3 = 2x_2 \Leftrightarrow -1 + \sqrt{2m - 1} = -2\sqrt{2m - 1} \Leftrightarrow 3\sqrt{2m - 1} = 1 \Leftrightarrow m = \dfrac{5}{9}$.

Vậy với $m = 5$ hoặc $m = \dfrac{5}{9}$ thì $(C_m)$ cắt trục hoành tại bốn điểm phân biệt có hoành độ lập thành một cấp số cộng. $\blacksquare$

#### 3. Bài toán về giao điểm của đồ thị hàm số $y = \dfrac{ax + b}{cx + d}$ với đường thẳng $y = mx + n$

**Thí dụ 5.** *Cho hàm số $y = \dfrac{2x + 1}{x - 2}$ có đồ thị là $(C)$. Tìm tất cả các giá trị của $m$ để đường thẳng $d_m : y = m(x - 2) + 2$ cắt đồ thị $(C)$ tại hai điểm phân biệt $A, B$ thuộc hai nhánh của đồ thị hàm số sao cho độ dài đoạn $AB$ nhỏ nhất.*

**Lời giải.** PT hoành độ giao điểm giữa $(C)$ và $d_m$ là

$$\frac{2x + 1}{x - 2} = m(x - 2) + 2 \Leftrightarrow mx^2 - 4mx + 4m - 5 = 0 \quad (x \ne 2). \tag{2}$$

*Nhận xét.* Khi $x = 2$ thì PT (2) thành $-5 = 0$ (vô lí) nên không nhận $x = 2$ làm nghiệm. Đường thẳng $d_m$ luôn đi qua tâm đối xứng $I(2; 2)$ của $(C)$, nên nếu $d_m$ cắt $(C)$ tại hai điểm phân biệt $A, B$ thì $A, B$ thuộc hai nhánh của $(C)$ và PT (2) có hai nghiệm phân biệt $\Leftrightarrow \begin{cases} m \ne 0 \\ \Delta' = 5m > 0 \end{cases} \Leftrightarrow m > 0$.

Gọi $x_1, x_2$ là hai nghiệm của PT (2) thì $A\bigl(x_1; m(x_1 - 2) + 2\bigr), \; B\bigl(x_2; m(x_2 - 2) + 2\bigr)$:

$$AB = \sqrt{(1 + m^2)(x_2 - x_1)^2} = \sqrt{1 + m^2}\,|x_2 - x_1| = \frac{\sqrt{1 + m^2}\cdot 2\sqrt{\Delta'}}{m} = 2\sqrt{5}\sqrt{\frac{1 + m^2}{m}} \ge 2\sqrt{10}$$

(do $m > 0$ và $\dfrac{1 + m^2}{m} \ge 2$). Đẳng thức xảy ra khi và chỉ khi $m = 1$.

Vậy với $m = 1$ thì $d_m$ cắt $(C)$ tại hai điểm phân biệt $A, B$ thuộc hai nhánh và $AB_{\min} = 2\sqrt{10}$. $\blacksquare$

---

### C. Bài tập tự luyện

1. Cho hàm số $y = (x + 1)^2(x - 2)$. Gọi $d$ là đường thẳng đi qua $M(2; 0)$ và có hệ số góc $k$. Tìm $k$ để đường thẳng $d$ cắt đồ thị hàm số tại ba điểm phân biệt.
2. Cho hàm số $y = -x^3 + mx^2 - m$ có đồ thị $(C)$.
   a) Chứng minh rằng đường thẳng $d : y = nx + n + 1$ luôn cắt $(C)$ tại một điểm cố định.
   b) Tìm $n$ để $d$ cắt $(C)$ tại ba điểm phân biệt.
3. Cho hàm số $y = x^4 - 2(m + 1)x^2 + 2m + 1$ có đồ thị là $(C_m)$. Tìm $m$ để $(C_m)$ cắt trục hoành tại bốn điểm phân biệt có hoành độ lập thành một cấp số cộng.
4. Cho hàm số $y = \dfrac{2x + 1}{x + 1}$ có đồ thị $(C)$. Tìm $m$ để đường thẳng $y = -2x + m$ cắt đồ thị $(C)$ tại hai điểm phân biệt $A, B$ sao cho tam giác $AOB$ có diện tích bằng $\sqrt{3}$ ($O$ là gốc tọa độ). *(Đề thi Đại học Khối B năm 2010)*
