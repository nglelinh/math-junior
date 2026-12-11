---
layout: thtt_article
title: "Về bài toán đường tròn trong hệ phương trình có tham số"
slug: "04-ve-bai-toan-duong-tron-trong-he-phuong-trinh-co-tham-so"
section: "Phương pháp giải toán"
author: "Nguyễn Đễ (Hải Phòng)"
issue: 374
month: "08"
year: 2008
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/374/04-ve-bai-toan-duong-tron-trong-he-phuong-trinh-co-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong bài báo này chúng tôi xin giới thiệu một cách biện luận số nghiệm của hệ phương trình (PT) hai ẩn có chứa tham số, một vấn đề mà nhiều bạn đọc quan tâm. Cụ thể là một số hệ có dạng sau:

- **Dạng 1.** Cả hai PT của hệ đều là PT của một đường tròn trong hệ trục tọa độ $Oxy$.
- **Dạng 2.** Một PT của hệ là phương trình một đường tròn. PT còn lại của hệ là PT của một đường thẳng hoặc PT của một đường cong bậc hai trong hệ trục $Oxy$.

Đối với dạng 1 thì việc biện luận số nghiệm của hệ PT được quy về việc xét vị trí tương đối của hai đường tròn. Đối với dạng 2 thì chúng ta xét vị trí tương đối của đường tròn với đường thẳng hoặc với đường cong bậc hai. Sau đây là một số thí dụ minh họa.

### Thí dụ 1

*Với những giá trị nào của tham số $m$ thì hệ phương trình*

$$\begin{cases} (x - 1 - 4m)^2 + (y - 1 - 3m)^2 = 9m^2 \\ (x - 5)^2 + (y - 3)^2 = 4 \end{cases}$$

*có nghiệm duy nhất?*

**Lời giải.** PT thứ nhất của hệ đã cho là PT đường tròn $(C_1)$ có tâm $I_1(1 + 4m; 1 + 3m)$, bán kính $R_1 = 3|m|$; PT thứ hai của hệ là đường tròn $(C_2)$ có tâm $I_2(5; 3)$, bán kính $R_2 = 2$.

Để hệ PT có nghiệm duy nhất thì $(C_1)$ và $(C_2)$ phải tiếp xúc với nhau.

*Trường hợp 1.* Hai đường tròn $(C_1)$ và $(C_2)$ tiếp xúc ngoài với nhau. Ta có $I_1 I_2 = R_1 + R_2$ hay

$$\sqrt{(5 - 1 - 4m)^2 + (3 - 1 - 3m)^2} = 3|m| + 2.$$

Bình phương hai vế, đi đến

$$4m^2 - 11m - 3|m| + 4 = 0. \qquad (1)$$

- Nếu $m > 0$, thì $(1)$ có dạng $2m^2 - 7m + 2 = 0 \Leftrightarrow m = \dfrac{7 \pm \sqrt{33}}{4} > 0$.
- Nếu $m < 0$, thì $(1)$ có dạng $m^2 - 2m + 1 = 0 \Leftrightarrow (m - 1)^2 = 0 \Leftrightarrow m = 1 > 0$ (loại).

*Trường hợp 2.* Hai đường tròn $(C_1)$ và $(C_2)$ tiếp xúc trong với nhau, lúc đó có $I_1 I_2 = |R_1 - R_2| \Leftrightarrow \sqrt{(4 - 4m)^2 + (2 - 3m)^2} = |2 - 3|m||$.

Bình phương hai vế, ta được

$$4m^2 - 11m + 3|m| + 4 = 0. \qquad (2)$$

- Nếu $m > 0$, thì $(2)$ có dạng $m^2 - 2m + 1 = 0 \Leftrightarrow (m - 1)^2 = 0 \Leftrightarrow m = 1 > 0$.
- Nếu $m < 0$, thì $(2)$ có dạng $4m^2 - 14m + 4 = 0 \Leftrightarrow m = \dfrac{7 \pm \sqrt{33}}{4} > 0$ (loại).

**Đáp số.** $m = 1$, $m = \dfrac{7 \pm \sqrt{33}}{4}$. $\square$

### Thí dụ 2

*Tìm tất cả giá trị của tham số $a$, sao cho hệ phương trình*

$$\begin{cases} x^2 + y^2 + 4 = 4(x + y) \\ (x - 3)^2 + (y - 4)^2 = a^2 \end{cases}$$

*có nghiệm duy nhất.*

**Lời giải.** Hệ đã cho được viết lại dưới dạng

$$\begin{cases} (x - 2)^2 + (y - 2)^2 = 4 \\ (x - 3)^2 + (y - 4)^2 = a^2. \end{cases}$$

Rõ ràng, hai PT của hệ đều là PT đường tròn lần lượt có tâm và bán kính: $I_1(2; 2)$, $R_1 = 2$; $I_2(3; 4)$, $R_2 = |a|$.

Vậy với mỗi giá trị của $a$, hệ PT có nghiệm duy nhất chỉ khi hai đường tròn đó tiếp xúc trong, hoặc tiếp xúc ngoài.

Áp dụng cách giải Thí dụ 1 ta tìm được giá trị của $a$ thỏa mãn điều kiện bài toán là: $a = \pm(\sqrt{5} - 2)$; $a = \pm(\sqrt{5} + 2)$. $\square$

### Thí dụ 3

*Hãy xác định giá trị của tham số $b$, sao cho với giá trị bất kì của tham số $a$, hệ PT*

$$\begin{cases} x^2 + y^2 - 5x + 6y + 4 = 0 \\ ax + y + ab = 0 \end{cases}$$

*có hai nghiệm phân biệt.*

**Lời giải.** Hệ đã cho được viết lại dưới dạng

$$\begin{cases} \left(x - \dfrac{5}{2}\right)^2 + (y + 3)^2 = \dfrac{45}{4} & (1) \\ ax + y + ab = 0. & (2) \end{cases}$$

PT $(1)$ là PT đường tròn có tâm $I\left(\dfrac{5}{2}; -3\right)$, bán kính $R = \dfrac{3\sqrt{5}}{2}$; PT $(2)$ là PT đường thẳng $(d)$ đi qua điểm $M(-b; 0)$. Vậy để hệ PT có hai nghiệm phân biệt với $a$ bất kì, thì điều kiện cần và đủ là điểm $M$ nằm trong đường tròn, nghĩa là

$$MI < R \Leftrightarrow \left(-b - \frac{5}{2}\right)^2 + 3^2 < \frac{45}{4} \Leftrightarrow -\frac{3}{2} < b + \frac{5}{2} < \frac{3}{2} \Leftrightarrow -4 < b < -1. \quad \square$$

### Thí dụ 4

*Tìm tất cả giá trị của tham số $a$, sao cho hệ PT*

$$\begin{cases} 2xy - ax - 2ay + a^2 - 2 = 0 \\ 4x^2 + 4y^2 - 8ax - 4ay - 7a^2 - 20a = 0 \end{cases}$$

*có hai nghiệm phân biệt.*

**Lời giải.** Hệ đã cho tương đương với

$$\begin{cases} (2y - a)(x - a) = 2 \\ 4(x - a)^2 + (2y - a)^2 = 12a^2 + 20a \end{cases} \Leftrightarrow \begin{cases} \left(y - \dfrac{a}{2}\right)(x - a) = 1 \\ (x - a)^2 + \left(y - \dfrac{a}{2}\right)^2 = 3a^2 + 5a \end{cases} \Leftrightarrow \begin{cases} x'y' = 1 & (1) \\ x'^2 + y'^2 = 3a^2 + 5a & (2) \end{cases}$$

ở đây ta đặt $x' = x - a$, $y' = y - \dfrac{a}{2}$.

Để ý rằng PT $(1)$ là PT đường hyperbol, còn PT $(2)$ là PT đường tròn có tâm $O(0; 0)$, bán kính $R = \sqrt{3a^2 + 5a}$. Bởi vậy hệ PT có hai nghiệm phân biệt khi và chỉ khi đường tròn tiếp xúc với hyperbol tại hai điểm $(1; 1)$ và $(-1; -1)$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường tròn tiếp xúc với hyperbol x'y' = 1">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $3a^2 + 5a = 2$. Tìm được $a = -2$ hoặc $a = \dfrac{1}{3}$. $\square$

### Thí dụ 5

*Tìm tất cả giá trị của các tham số $a$ và $b$, sao cho với các giá trị đó hệ PT*

$$\begin{cases} x^2 + y^2 + 5 = b^2 + 2x - 4y \\ x^2 + (12 - 2a)x + y^2 = 2ay + 12a - 2a^2 - 27 \end{cases}$$

*có hai nghiệm phân biệt $(x_1; y_1)$ và $(x_2; y_2)$ thỏa mãn điều kiện*

$$\frac{x_1 + x_2}{y_2 - y_1} = \frac{y_1 + y_2}{x_1 - x_2}.$$

**Lời giải.** Hệ đã cho được viết lại dưới dạng:

$$\begin{cases} (x - 1)^2 + (y + 2)^2 = b^2 & (1) \\ (x + 6 - a)^2 + (y - a)^2 = 3^2. & (2) \end{cases}$$

Từ hệ PT trên ta thấy $(1)$ là PT đường tròn có tâm $I_1(1; -2)$, bán kính $R_1 = |b|$, còn $(2)$ là PT đường tròn có tâm $I_2(a - 6; a)$, bán kính $R_2 = 3$.

Từ ĐK bài ra ta thấy hai đường tròn phải cắt nhau tại hai điểm $A(x_1; y_1)$, $B(x_2; y_2)$. Mặt khác lại có

$$x_1^2 - x_2^2 = y_2^2 - y_1^2 \Leftrightarrow x_1^2 + y_1^2 = x_2^2 + y_2^2.$$

Vậy nếu $O$ là gốc tọa độ thì $OA = \sqrt{x_1^2 + y_1^2}$; $OB = \sqrt{x_2^2 + y_2^2}$. Nhưng $x_1^2 + y_1^2 = x_2^2 + y_2^2$, nên $OA = OB$.

Vì $I_1 I_2$ là trung trực của đoạn $AB$, bởi vậy ba điểm $I_1, O, I_2$ thẳng hàng.

Xét tam giác $I_1 I_2 A$ có $|I_1 I_2 - R_2| < R_1 < I_1 I_2 + R_2$, ở đây $I_1 I_2 = \sqrt{(a - 6 - 1)^2 + (a + 2)^2}$ hay $I_1 I_2 = \sqrt{2a^2 - 10a + 53}$.

Dễ thấy các đường thẳng $I_1 O$ và $O I_2$ có PT: $I_1 O: y = -2x$, $O I_2: (6 - a)y + ax = 0$ hay $y = -\dfrac{a}{6 - a}x$.

Vì hai đường thẳng $I_1 O$ và $O I_2$ trùng nhau, nên có $\dfrac{a}{6 - a} = 2 \Leftrightarrow a = 4$. Dẫn đến $I_1 I_2 = \sqrt{45}$. Suy ra

$$\sqrt{45} - 3 < |b| < \sqrt{45} + 3. \qquad (*)$$

Vậy với $a = 4$ và từ $(*)$ ta có kết quả:

$$b \in (-3 - \sqrt{45}; 3 - \sqrt{45}) \cup (-3 + \sqrt{45}; 3 + \sqrt{45}). \quad \square$$

### Thí dụ 6

*Với giá trị nào của $a$ thì hệ PT*

$$\begin{cases} 2|x| + 3|y| = 6 \\ x^2 + y^2 = a \end{cases}$$

*có số nghiệm lớn nhất?*

**Lời giải.** Ta có $2|x| + 3|y| = 6 \Leftrightarrow |y| = -\dfrac{2}{3}|x| + 2$. $(1)$

Trong mặt phẳng $Oxy$, ta vẽ đồ thị của $(1)$, đồ thị này là hình thoi $ABCD$ có tâm $O(0; 0)$, $OA = 2$, $OB = 3$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình thoi ABCD biểu diễn phương trình 2|x| + 3|y| = 6">
  <figcaption>Hình 2</figcaption>
</figure>

Rõ ràng nếu $a > 0$ thì PT thứ hai của hệ là PT đường tròn tâm $O(0; 0)$, bán kính $R = \sqrt{a}$. Vậy để hệ có số nghiệm lớn nhất thì đường tròn trên phải cắt mỗi cạnh của hình thoi tại hai điểm. Điều này xảy ra chỉ khi bán kính $R$ của đường tròn lớn hơn khoảng cách từ $O$ đến $AB$, nhưng bé hơn nửa đường chéo $AC$ của hình thoi.

Giả sử khoảng cách từ $O$ đến $AB$ là $h = OH$, ở đây $H$ là chân đường vuông góc hạ từ $O$ xuống $AB$. Ta có

$$h = \frac{OA \cdot OB}{AB} = \frac{2 \cdot 3}{\sqrt{13}} = \frac{6}{\sqrt{13}}.$$

Suy ra $\dfrac{6}{\sqrt{13}} < \sqrt{a} < 2$, hay $\dfrac{36}{13} < a < 4$. $\square$

### BÀI TẬP

**1.** Tìm tất cả giá trị của tham số $a$, sao cho hệ PT

$$\begin{cases} (x - 2a - 5)^2 + (y - 3a + 5)^2 = 16 \\ (x - a - 2)^2 + (y - 2a + 1)^2 = 81 \end{cases}$$

có nghiệm duy nhất.

**2.** Tìm tất cả giá trị của $a$, sao cho hệ PT

$$\begin{cases} \sqrt{x^2 + y^2 + 64 - 16x} + \sqrt{x^2 + y^2 + 12y + 36} = 10 \\ x^2 + y^2 = a^2 \end{cases}$$

có nghiệm duy nhất.

**3.** Chứng minh rằng hệ PT sau đây có hai nghiệm phân biệt:

$$\begin{cases} x^2 + y^2 + 2x - 14y - 14 = 0 \\ \sqrt{x^2 + y^2 - 18x + 4y + 85} + \sqrt{x^2 + y^2 + 6x - 12y + 45} = 4\sqrt{13}. \end{cases}$$

**4.** Cho hệ PT $\begin{cases} x + ay - a = 0 \\ x^2 + y^2 - x = 0. \end{cases}$

a) Tìm tất cả giá trị của $a$ để hệ PT đã cho có hai nghiệm phân biệt.

b) Gọi $(x_1; y_1)$, $(x_2; y_2)$ là các nghiệm của hệ PT đã cho. Chứng minh rằng $(x_2 - x_1)^2 + (y_2 - y_1)^2 \le 1$.

**5.** Tìm tất cả giá trị của $a$, sao cho hệ PT sau đây có đúng bốn nghiệm:

$$\begin{cases} x^2 + y^2 = 1 \\ y + |x| - a = 0. \end{cases}$$
