---
layout: thtt_article
title: "Một số dạng toán về khoảng cách lớn nhất, nhỏ nhất liên quan đến hàm số"
slug: "03-mot-so-dang-toan-ve-khoang-cach-lon-nhat-nho-nhat-lien-quan-den-ham-so"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 401
month: "11"
year: 2010
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/401/03-mot-so-dang-toan-ve-khoang-cach-lon-nhat-nho-nhat-lien-quan-den-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

### A. MỘT SỐ KIẾN THỨC CƠ BẢN

- Trên mặt phẳng tọa độ $Oxy$, giả sử $A(x_A; y_A)$, $B(x_B; y_B)$. Khi đó

$$AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}.$$

- Khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $(\Delta): ax + by + c = 0$ ($a^2 + b^2 \ne 0$) là

$$d(M; \Delta) = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}.$$

- Hai đường thẳng $y = a_1 x + b_1$ và $y = a_2 x + b_2$ vuông góc với nhau khi và chỉ khi $a_1\cdot a_2 = -1$.

### B. MỘT SỐ DẠNG TOÁN

Trong phần này, ta nêu các dạng toán liên quan đến hàm phân thức $y = \dfrac{mx + n}{px + q}$. Đối với hàm số $y = \dfrac{mx^2 + nx + k}{px + q}$ cách giải hoàn toàn tương tự.

#### I. Khoảng cách nhỏ nhất giữa hai điểm thuộc hai nhánh của đồ thị hàm số phân thức

**Bài toán 1.** *Giả sử $A, B$ là hai điểm trên hai nhánh của đồ thị hàm số $y = \dfrac{mx + n}{px + q}$. Tìm giá trị nhỏ nhất của khoảng cách $AB$.*

**Cách giải.** Giả sử $A(x_A; y_A)$ và $B(x_B; y_B)$ là hai điểm thuộc hai nhánh của đồ thị hàm số đã cho sao cho $x_A < x_0 < x_B$ với $x_0 = -\dfrac{q}{p}$.

Đặt $x_A = x_0 - a$; $x_B = x_0 + b$ ($a > 0$; $b > 0$). Tính $AB^2$ theo $a, b$; áp dụng bất đẳng thức Cauchy cho hai số dương để suy ra kết quả.

Độ dài đoạn $AB$ nhỏ nhất khi $AB$ đi qua giao điểm hai đường tiệm cận và là phân giác của góc tạo bởi hai đường tiệm cận của đồ thị. $\square$

**Thí dụ 1.** *Giả sử $A, B$ là hai điểm nằm trên hai nhánh của đồ thị hàm số $y = \dfrac{x + 1}{x + 2}$. Tìm giá trị nhỏ nhất của khoảng cách $AB$.*

**Lời giải.** Đồ thị hàm số có tiệm cận đứng $x = -2$. Giả sử $A(x_A; y_A)$, $B(x_B; y_B)$ là hai điểm thuộc hai nhánh của đồ thị hàm số đã cho, với $x_A < -2 < x_B$.

Đặt $x_A = -2 - a$; $x_B = -2 + b$ với $a > 0, b > 0$.

Ta có $y_A = 1 + \dfrac{1}{a}$; $y_B = 1 - \dfrac{1}{b}$;

$$AB^2 = (a + b)^2 + \left(\frac{1}{a} + \frac{1}{b}\right)^2 = (a + b)^2\left(1 + \frac{1}{a^2 b^2}\right).$$

Từ BĐT Cauchy cho hai số dương, ta được

$$AB^2 = (a + b)^2\left(1 + \frac{1}{a^2 b^2}\right) \ge 4ab\left(1 + \frac{1}{a^2 b^2}\right) = 4\left(ab + \frac{1}{ab}\right) \ge 8.$$

Từ đó $\min AB = 2\sqrt{2}$ khi $a = b = 1$, tương ứng với hai điểm $A(-3; 2)$ và $B(-1; 0)$. $\square$

---

#### II. Khoảng cách nhỏ nhất giữa hai giao điểm của một đường thẳng với đồ thị của hàm số phân thức

**Bài toán 2.** *Cho hàm số $y = \dfrac{mx + n}{px + q}$ (1) và đường thẳng $y = ax + b$ (2), trong đó $a, b$ có chứa tham số. Chứng minh rằng đường thẳng có PT (2) luôn cắt đồ thị của hàm số (1) tại hai điểm phân biệt $A, B$ thuộc hai nhánh. Tìm giá trị nhỏ nhất độ dài đoạn $AB$.*

**Cách giải.** Xét PT hoành độ giao điểm $\dfrac{mx + n}{px + q} = ax + b$; biến đổi về một PT bậc hai $f(x) = 0$; chứng tỏ rằng $\Delta > 0$; $f(x_0) \ne 0$ ($x_0 = -\dfrac{q}{p}$) với mọi giá trị của tham số; áp dụng định lí Viète để chứng minh rằng $(px_1 + q)(px_2 + q) < 0$, dẫn đến $x_1 < x_0 < x_2$, suy ra đường thẳng có PT (2) luôn cắt đồ thị tại hai điểm phân biệt $A(x_1; y_1)$, $B(x_2; y_2)$ thuộc hai nhánh của đồ thị hàm số và có $y_1 = ax_1 + b$, $y_2 = ax_2 + b$; tính $AB^2$ theo tham số rồi tìm giá trị nhỏ nhất của biểu thức $AB^2$. $\square$

**Thí dụ 2.** *Chứng minh rằng với mọi giá trị của $m$, đường thẳng $(d_m): y = -x + m$ luôn cắt đồ thị của hàm số $y = \dfrac{3x - 1}{2x + 1}$ tại hai điểm phân biệt $A, B$ thuộc hai nhánh của đồ thị hàm số đó. Tìm giá trị nhỏ nhất độ dài đoạn $AB$.*

**Lời giải.** Xét PT $\dfrac{3x - 1}{2x + 1} = -x + m \Leftrightarrow f(x) = 2x^2 - 2(m - 2)x - m - 1 = 0$ $\left(x \ne -\dfrac{1}{2}\right)$.

Ta có $\Delta' = m^2 - 2m + 6 > 0$, $\forall m$ và $f\left(-\dfrac{1}{2}\right) = -\dfrac{5}{2} \ne 0$ ($\forall m$), nên họ đường thẳng $(d_m)$ luôn cắt đồ thị tại hai điểm phân biệt $A(x_1; y_1)$ và $B(x_2; y_2)$.

Áp dụng định lí Viète, ta có

$$(2x_1 + 1)(2x_2 + 1) = 4x_1 x_2 + 2(x_1 + x_2) + 1 = -5 < 0$$

$$\Rightarrow x_1 < -\frac{1}{2} < x_2,$$

nên hai điểm $A, B$ thuộc hai nhánh của đồ thị và $y_1 = -x_1 + m$; $y_2 = -x_2 + m \Rightarrow y_1 - y_2 = -(x_1 - x_2)$.

Ta được

$$AB^2 = 2(x_1 - x_2)^2 = 2\big((x_1 + x_2)^2 - 4x_1 x_2\big).$$

Dễ dàng tính được $AB^2 = 2(m - 1)^2 + 10 \ge 10$. Suy ra $\min AB = \sqrt{10}$ đạt được khi $m = 1$. $\square$

---

#### III. Khoảng cách lớn nhất từ một điểm đến một tiếp tuyến của hàm số phân thức

**Bài toán 3.** *Gọi $I$ là giao điểm hai đường tiệm cận, $(\Delta)$ là một tiếp tuyến bất kì của đồ thị hàm số $y = \dfrac{mx + n}{px + q}$. Tìm giá trị lớn nhất khoảng cách từ $I$ đến $(\Delta)$.*

**Cách giải.** Giao điểm hai đường tiệm cận là điểm $I\left(-\dfrac{q}{p}; \dfrac{m}{p}\right)$; viết PT tiếp tuyến tại điểm $(x_0; y_0)$ bất kì thuộc đồ thị dưới dạng $ax + by + c = 0$ $(\Delta)$; tính khoảng cách $d(I; \Delta)$ theo $x_0$, rồi tìm giá trị lớn nhất của biểu thức này. $\square$

**Thí dụ 3.** *Gọi $I$ là giao điểm hai đường tiệm cận, $(\Delta)$ là một tiếp tuyến bất kì của đồ thị hàm số $y = \dfrac{x + 2}{x + 1}$. Tìm giá trị lớn nhất khoảng cách từ $I$ đến $(\Delta)$.*

**Lời giải.** Ta có $y' = \dfrac{-1}{(x + 1)^2}$; giao điểm của hai đường tiệm cận là điểm $I(-1; 1)$.

Giả sử điểm $M\left(x_0; \dfrac{x_0 + 2}{x_0 + 1}\right)$ thuộc đồ thị hàm số. PT tiếp tuyến $(\Delta)$ với đồ thị hàm số tại $M$ là

$$y = \frac{-1}{(x_0 + 1)^2}(x - x_0) + \frac{x_0 + 2}{x_0 + 1} \Leftrightarrow x + (x_0 + 1)^2 y - (x_0 + 1)(x_0 + 2) = 0.$$

Ta có

$$d(I; \Delta) = \frac{2|x_0 + 1|}{\sqrt{1 + (x_0 + 1)^4}} = \frac{2}{\sqrt{\dfrac{1}{(x_0 + 1)^2} + (x_0 + 1)^2}} \le \sqrt{2}$$

(Áp dụng BĐT Cauchy).

Từ đó $\max d(I; \Delta) = \sqrt{2}$ khi $(x_0 + 1)^2 = 1 \Leftrightarrow x_0 = 0$; $x_0 = -2$. $\square$

---

#### IV. Khoảng cách lớn nhất từ một điểm đến một đường thẳng đi qua điểm cố định

**Thí dụ 4.** *Cho hàm số $y = x^3 - 3x^2 + mx + 1$. Tìm $m$ để hàm số có cực đại, cực tiểu. Gọi $(\Delta)$ là đường thẳng đi qua hai điểm cực đại cực tiểu. Tìm giá trị lớn nhất khoảng cách từ điểm $I\left(\dfrac{1}{2}; \dfrac{11}{4}\right)$ đến đường thẳng $(\Delta)$.*

**Lời giải.** Ta có $y' = 3x^2 - 6x + m$.

Hàm số có cực đại, cực tiểu khi PT $y' = 0$ có hai nghiệm phân biệt. Tức là cần có $\Delta' = 9 - 3m > 0 \Leftrightarrow m < 3$.

Chia đa thức $y$ cho $y'$, ta được

$$y = y'\cdot\left(\frac{x}{3} - \frac{1}{3}\right) + \left(\frac{2m}{3} - 2\right)x + \frac{m}{3} + 1.$$

Giả sử hàm số có cực đại, cực tiểu tại các điểm $(x_1; y_1)$, $(x_2; y_2)$. Vì $y'(x_1) = 0$; $y'(x_2) = 0$ nên PT đường thẳng $(\Delta)$ qua hai điểm cực đại, cực tiểu là

$$y = \left(\frac{2m}{3} - 2\right)x + \frac{m}{3} + 1 \quad \text{hay} \quad y = \frac{m}{3}(2x + 1) - 2x + 1.$$

Với $x = -\dfrac{1}{2}$ ta có $y = 2$. Do đó đường thẳng $(\Delta)$ luôn đi qua điểm cố định $A\left(-\dfrac{1}{2}; 2\right)$. Hệ số góc của đường thẳng $IA$ là $k = \dfrac{3}{4}$. Kẻ $IH \perp (\Delta)$ ta thấy $d(I; \Delta) = IH \le IA = \dfrac{5}{4}$.

Đẳng thức xảy ra khi $IA \perp (\Delta) \Leftrightarrow \dfrac{2m}{3} - 2 = -\dfrac{1}{k} = -\dfrac{4}{3} \Leftrightarrow m = 1$ (thỏa mãn bài toán).

Vậy $\max d(I; \Delta) = \dfrac{5}{4}$ khi $m = 1$. $\square$

**Lưu ý.** Cho điểm cố định $I$ và một đường thẳng $(\Delta)$ thay đổi. Nếu $(\Delta)$ luôn đi qua điểm cố định $A$ thì $\max d(I; \Delta) = IA$, khi $IA \perp (\Delta)$.

### Bài tập

1. Giả sử $I$ là giao điểm của hai đường tiệm cận và $M$ là điểm bất kì thuộc đồ thị của hàm số $y = \dfrac{2x + 3}{x - 1}$. Tìm giá trị nhỏ nhất độ dài $IM$.
2. Giả sử $A, B$ là hai điểm trên hai nhánh của đồ thị hàm số $y = \dfrac{x^2 + x - 1}{x - 1}$. Tìm giá trị nhỏ nhất của khoảng cách $AB$.
3. Cho hàm số $y = \dfrac{2x - 1}{x - 1}$. Một tiếp tuyến bất kì của đồ thị cắt hai đường tiệm cận tại $A, B$. Tìm giá trị nhỏ nhất độ dài $AB$.
4. Cho hàm số $y = x^3 + 3x^2 - mx + 2$. Tìm $m$ để hàm số có cực đại cực tiểu. Gọi $(\Delta)$ là đường thẳng đi qua hai điểm cực đại cực tiểu. Tìm giá trị lớn nhất khoảng cách từ gốc tọa độ đến đường thẳng $(\Delta)$.
