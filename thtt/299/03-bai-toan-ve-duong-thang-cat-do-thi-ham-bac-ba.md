---
layout: thtt_article
title: "Bài toán về đường thẳng cắt đồ thị hàm bậc ba"
slug: "03-bai-toan-ve-duong-thang-cat-do-thi-ham-bac-ba"
section: "Chuẩn bị thi vào đại học"
author: "Trần Xuân Bang (GV THPT Đào Duy Từ, Quảng Bình)"
issue: 299
month: "05"
year: 2002
magazine_pages: "3–4, 8"
pages: "3–4, 8"
lang: vi
permalink: /thtt/299/03-bai-toan-ve-duong-thang-cat-do-thi-ham-bac-ba/
---

Trong Bộ "Đề thi tuyển sinh vào các trường đại học, cao đẳng và trung học chuyên nghiệp môn Toán" (Bộ ĐTTS) cũng như một số đề thi vào các trường đại học và cao đẳng gần đây có những bài toán về đường thẳng cắt đồ thị hàm bậc ba:
$$y = ax^3 + bx^2 + cx + d \quad (a \ne 0) \qquad (1)$$
Gọi $f(x)$ là vế phải của $(1)$.

Bài viết này xin trình bày một số tính chất (TC) của đồ thị hàm số nhằm mục đích cung cấp thêm công cụ cho các bạn chuẩn bị thi vào đại học khi giải các bài toán thuộc loại này.

**TC1:** *Đồ thị hàm số $(1)$ có một tâm đối xứng duy nhất là điểm uốn của nó.*

**Chứng minh.** Bổ đề sau cần để chứng minh TC1.

*Bổ đề:* Đồ thị hàm số $y = f(x)$ xác định trên $\mathbb{R}$ có tâm đối xứng $T(u, v)$ khi và chỉ khi $f(x) + f(2u - x) = 2v$ với mọi $x \in \mathbb{R}$.

Thật vậy với mỗi điểm $A(x_1, f(x_1))$ bất kì thì luôn tồn tại điểm $B(x_2, f(x_2))$ cũng thuộc đồ thị là điểm đối xứng của điểm $A$ qua điểm $T$ thỏa mãn
$$\begin{cases} x_1 + x_2 = 2u \\ f(x_1) + f(x_2) = 2v \end{cases} \iff f(x_1) + f(2u - x_1) = 2v \quad \text{với mọi } x_1 \in \mathbb{R} \qquad (*)$$
Bổ đề được chứng minh.

Chú ý rằng khi $u$ thuộc tập xác định của $y = f(x)$ thì $f(u) = v$ (theo $(*)$) nên $T$ thuộc đồ thị.

Áp dụng bổ đề trên ta thấy $T(x_0, y_0)$ là tâm đối xứng của đồ thị hàm số $(1)$ khi và chỉ khi:
$$\begin{aligned}
&f(x) + f(2x_0 - x) = 2y_0, \quad \forall x \in \mathbb{R} \\
&\iff ax^3 + bx^2 + cx + d + a(2x_0 - x)^3 + b(2x_0 - x)^2 + c(2x_0 - x) + d = 2y_0, \quad \forall x \in \mathbb{R} \\
&\iff (b + 3ax_0)x^2 - 4x_0(b + 3ax_0)x + 2f(x_0) - 2y_0 = 0, \quad \forall x \in \mathbb{R} \\
&\iff \begin{cases} x_0 = -\dfrac{b}{3a} \\ y_0 = f(x_0). \end{cases}
\end{aligned}$$

Vậy đồ thị hàm số $(1)$ có tâm đối xứng duy nhất chính là điểm uốn của nó (đpcm).

Qua phép biến đổi $\begin{cases} x = x_0 + X \\ y = y_0 + Y \end{cases}$ trong đó $T(x_0, y_0)$ là tâm đối xứng của đồ thị hàm số $(1)$ thì PT hàm số này đối với hệ trục $TXY$ có dạng:
$$Y = aX^3 + \left(c - \frac{b^2}{3a}\right)X \qquad (2)$$
và đồ thị của hàm số $(2)$ có tâm đối xứng $T$ với tọa độ mới là $X = 0, Y = 0$.

**TC2:** *Điều kiện cần và đủ để một đường thẳng có hệ số góc $k$ đi qua điểm uốn của đồ thị hàm số $(1)$ và cắt đồ thị hàm số $(1)$ tại ba điểm phân biệt là:*
$$\left[\begin{aligned} k &> c - \frac{b^2}{3a} \quad \text{nếu } a > 0 \\ k &< c - \frac{b^2}{3a} \quad \text{nếu } a < 0. \end{aligned}\right.$$

**Chứng minh:** Tịnh tiến hệ trục $Oxy$ đến hệ trục $TXY$, trong đó $T(x_0, y_0)$ là điểm uốn của đồ thị hàm số $(1)$ thì đối với hệ trục mới, hàm số $(1)$ có phương trình dạng $(2)$.

Hoành độ giao điểm của đồ thị hàm số $(2)$ với đường thẳng $Y = kX$ là nghiệm của phương trình (PT):
$$aX^3 + \left(c - \frac{b^2}{3a}\right)X = kX \iff X\left(aX^2 + c - \frac{b^2}{3a} - k\right) = 0 \qquad (3)$$

Đường thẳng $Y = kX$ cắt đồ thị hàm số $(1)$ tại ba điểm phân biệt khi và chỉ khi PT $aX^2 + \left(c - \dfrac{b^2}{3a} - k\right) = 0$ có hai nghiệm phân biệt khác $0$, nghĩa là:
$$\frac{1}{a}\left(k - c + \frac{b^2}{3a}\right) > 0.$$
Từ đó suy ra đpcm. (Ta cũng có thể chứng minh TC2 bằng cách so sánh $k$ với đạo hàm của hàm số $(2)$).

**TC3:** *Với ba điểm $A, B, C$ phân biệt thẳng hàng cùng thuộc đồ thị hàm số $(1)$, điều kiện cần và đủ để $AB = BC$ là $B$ trùng với điểm uốn của đồ thị hàm số đó.*

**Chứng minh:** Qua phép biến đổi trục: $x = x_0 + X$, $y = y_0 + Y$ thì độ dài đoạn thẳng không đổi, nên chỉ cần chứng minh TC3 đối với đồ thị hàm số dạng $Y = aX^3 + eX$ $(2')$ là đủ. Vì $A(X_1, Y_1), B(X_2, Y_2), C(X_3, Y_3)$ (với $X_1 \ne X_3$) thuộc đồ thị hàm số $(2')$ nên:
$$Y_1 = aX_1^3 + eX_1, \quad Y_2 = aX_2^3 + eX_2, \quad Y_3 = aX_3^3 + eX_3 \qquad (4)$$

$AB = BC \iff 2X_2 = X_1 + X_3; \; 2Y_2 = Y_1 + Y_3$, thay vào $(4)$ suy ra:
$$(X_1 + X_3)^3 = 4(X_1^3 + X_3^3) \iff (X_1 + X_3)(X_1 - X_3)^2 = 0 \implies X_1 + X_3 = 0; \; Y_1 + Y_3 = 0.$$
Từ đó $X_2 = Y_2 = 0$ nghĩa là $B$ trùng với điểm uốn $T$. Đảo lại nếu các điểm $A, C$ khác $B(0, 0)$ là giao của đường thẳng $Y = kX$ với đồ thị hàm số $(2')$ thì từ $(4)$ suy ra:
$$aX_1^2 + e = k = aX_3^2 + e \implies X_1^2 = X_3^2 \implies X_3 = -X_1 \implies Y_1 = -Y_3$$
nên $X_1 + X_3 = Y_1 + Y_3 = 0$, nghĩa là $AB = BC$.

Từ TC2 và TC3 cho ta:

**TC4:** *Điều kiện cần và đủ để một đường thẳng có hệ số góc $k$ cắt đồ thị hàm số $(1)$ tại ba điểm phân biệt $A, B, C$ sao cho $AB = BC$ là đường thẳng đó đi qua điểm uốn của đồ thị hàm số $(1)$ với $k > c - \dfrac{b^2}{3a}$ khi $a > 0$, hoặc $k < c - \dfrac{b^2}{3a}$ khi $a < 0$.*

**TC5:** *Nếu $y = f(x)$ mà $f(x) = f'(x)q(x) + r(x)$ thì các điểm cực trị (nếu có) của đồ thị hàm số trên thuộc đường thẳng $y = r(x)$.*

**Chứng minh.** Giả sử $M_1(x_1, y_1), M_2(x_2, y_2)$ là các điểm cực trị của đồ thị hàm số $y = f(x)$. Khi đó $f'(x_1) = f'(x_2) = 0$. Mặt khác do $M_1, M_2$ thuộc đồ thị hàm số $(1)$ nên:
$$\begin{cases} y_1 = f(x_1) = f'(x_1)q(x_1) + r(x_1) \\ y_2 = f(x_2) = f'(x_2)q(x_2) + r(x_2) \end{cases} \iff \begin{cases} y_1 = r(x_1) \\ y_2 = r(x_2) \end{cases} \iff M_1, M_2 \text{ thuộc đường thẳng } y = r(x) \text{ (đpcm).}$$

Việc vận dụng các tính chất của đồ thị hàm số $(1)$ vào các bài toán khảo sát sự tương giao giữa một đường thẳng và đồ thị hàm số đó thực sự có hiệu quả. Các bạn thử so sánh hai cách giải cho các bài toán sau.

**Bài toán 1.** *Cho hàm số $y = x^3 - \dfrac{3}{2}mx^2 + \dfrac{1}{2}m^3$ với $m$ là tham số thực. Xác định $m$ để đường thẳng $y = x$ cắt đồ thị hàm số tại ba điểm phân biệt $A, B, C$ sao cho $AB = BC$. (Đề thi ĐH Huế – 2000)*

**Lời giải.** *Cách 1.* Gọi $x_1, x_2, x_3$ theo thứ tự là hoành độ của các điểm $A, B, C$. Ta có $2x_2 = x_1 + x_3$ và $x_1, x_2, x_3$ là các nghiệm của PT $x^3 - \dfrac{3}{2}mx^2 + \dfrac{1}{2}m^3 = x$.

Ta có:
$$\begin{aligned}
2x^3 - 3mx^2 - 2x + m^3 &= 2(x - x_1)(x - x_2)(x - x_3) \\
&= 2x^3 - 2(x_1 + x_2 + x_3)x^2 + 2(x_1x_2 + x_1x_3 + x_2x_3)x - 2x_1x_2x_3.
\end{aligned}$$
Từ đó $x_1 + x_2 + x_3 = \dfrac{3m}{2}$; $x_1x_2 + x_1x_3 + x_2x_3 = -1$; $x_1x_2x_3 = -\dfrac{m^3}{2}$.

Kết hợp với $2x_2 = x_1 + x_3$ suy ra $m = 0$; $m = \pm\sqrt{2}$.

*Cách 2.* Đường thẳng $y = x$ có hệ số góc $k = 1 > -\dfrac{3m^2}{4} = c - \dfrac{b^2}{3a}$ ($a = 1 > 0$). Điểm uốn của đồ thị hàm số là $T\!\left(\dfrac{m}{2}, \dfrac{m^3}{4}\right)$. Áp dụng tính chất 4 suy ra $T$ thuộc đường thẳng $y = x$. Từ đó:
$$\frac{m^3}{4} = \frac{m}{2} \iff m = 0; \quad m = \pm\sqrt{2}.$$

**Bài toán 2.** *Cho hàm số $y = x^3 - 3(m+1)x^2 + 2(m^2 + 7m + 2)x - 2m(m + 2)$ ($m$ là tham số). Tìm $m$ để hàm số có cực đại, cực tiểu. Viết PT đường thẳng đi qua điểm cực đại và điểm cực tiểu đó. (Đề thi HV Kĩ thuật Mật mã – 1999)*

**Lời giải.** Hàm số có cực đại, cực tiểu khi và chỉ khi PT $y' = 0$ có hai nghiệm phân biệt hay:
$$\Delta' = 9(m+1)^2 - 6(m^2 + 7m + 2) > 0 \iff m^2 - 8m - 1 > 0 \iff m < 4 - \sqrt{17} \text{ hoặc } m > 4 + \sqrt{17}.$$

Đặt $y = f(x) = x^3 - 3(m+1)x^2 + 2(m^2 + 7m + 2)x - 2m(m+2)$. Thực hiện phép chia đa thức $f(x)$ cho $f'(x)$ ta được $f(x) = f'(x)q(x) + r(x)$.

Trong đó $r(x) = -\dfrac{2}{3}(m^2 - 8m - 1)x + \dfrac{2}{3}(m^3 + 5m^2 + 3m + 2)$ là PT đường thẳng đi qua 2 điểm cực trị (theo TC5).

**Bài toán 3.** *Viết PT Parabol đi qua các điểm cực trị của hàm số $y = (x - 1)^2(x + 1)^2$.*

**Lời giải.** Ta có $y = f(x) = x^4 - 2x^2 + 1$, $y' = f'(x) = 4x^3 - 4x$. Dễ thấy hàm số có ba điểm cực trị. Thực hiện phép chia đa thức $f(x)$ cho $f'(x)$ ta được $f(x) = f'(x)q(x) + r(x)$, trong đó $r(x) = -x^2 + 1$.

Từ đó suy ra Parabol đi qua ba điểm cực trị là $y = -x^2 + 1$.

Mời các bạn hãy sử dụng các tính chất của đồ thị hàm số $(1)$ để giải các bài tập (BT) sau:

- **BT1:** Cho hàm số $y = x^3 - 3x^2 + m^2 x + m$. Tìm tất cả các giá trị của tham số $m$ để hàm số có cực đại, cực tiểu và các điểm cực đại, cực tiểu của đồ thị hàm số thì đối xứng nhau qua đường thẳng $y = \dfrac{x}{2} - \dfrac{5}{2}$. *(Đề thi ĐHQG Hà Nội – 2001)*
- **BT2:** Cho hàm số $y = x^3 - 3x^2 - 9x + m$. Xác định $m$ để đồ thị hàm đã cho cắt trục hoành tại ba điểm phân biệt có hoành độ lập thành một cấp số cộng. *(Đề số 4 – Bộ ĐTTS)*
- **BT3:** Cho hàm số $y = x^3 - 3mx^2 + 4m^3$. Xác định $m$ để đường thẳng $y = x$ cắt đồ thị tại ba điểm phân biệt $A, B, C$ với $AB = BC$. *(Đề số 142 – Bộ ĐTTS)*
