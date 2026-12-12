---
layout: thtt_article
title: "Phương trình đường tròn trong mặt phẳng"
slug: 04-phuong-trinh-duong-tron-trong-mat-phang
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Lê Hồ Quý, Phạm Lê Thành Đạt (GV THPT Lê Lợi, Kon Tum)"
issue: 473
month: "11"
year: 2016
magazine_pages: "6–9"
pages: [8, 9, 10, 11]
lang: vi
permalink: /thtt/473/04-phuong-trinh-duong-tron-trong-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Trong những năm gần đây, mỗi đề thi vào Đại học, Cao đẳng thường có một câu liên quan đến phương trình (PT) đường tròn trong mặt phẳng. Nhằm giúp các bạn học sinh làm tốt phần này, bài viết này xin giới thiệu một số dạng toán cơ bản liên quan đến PT đường tròn và phương pháp giải chúng.

## A. Kiến thức cơ bản

### I. Phương trình đường tròn
1. Phương trình đường tròn tâm $I(a; b)$, bán kính $R$ là $(x - a)^2 + (y - b)^2 = R^2$.
2. Phương trình dạng $x^2 + y^2 + 2ax + 2by + c = 0$ với điều kiện $a^2 + b^2 - c > 0$ là PT của đường tròn tâm $I(-a; -b)$, bán kính $R = \sqrt{a^2 + b^2 - c}$.

### II. Điều kiện để đường thẳng tiếp xúc với đường tròn
Cho đường thẳng $\Delta$ và đường tròn $(C)$ tâm $I$, bán kính $R$. Khi đó $\Delta$ tiếp xúc với $(C) \Leftrightarrow d(I, \Delta) = R$.

## B. Một số dạng toán cơ bản

### Dạng 1. Viết phương trình đường tròn thỏa mãn điều kiện cho trước

Trong phần này, ta đi xét các bài toán viết PT đường tròn dựa vào vị trí tương đối của đường tròn với điểm, đường thẳng và đường tròn.

**Cách giải.** Ta có thể sử dụng một trong các cách sau:
- Tìm tọa độ tâm $I(a; b)$ và bán kính $R$ của đường tròn.
- Giả sử PT đường tròn có dạng $x^2 + y^2 + 2ax + 2by + c = 0$ (hoặc $(x - a)^2 + (y - b)^2 = R^2$). Từ điều kiện cho trước dẫn đến hệ PT để tìm $a, b, c$ (hoặc $a, b, R$).

#### Thí dụ 1
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho $\triangle ABC$ với $A(2; -3), B(3; -2)$; trọng tâm $G$ của $\triangle ABC$ nằm trên đường thẳng $\Delta: 3x - y - 8 = 0$ và diện tích của tam giác bằng $\dfrac{3}{2}$. Viết phương trình đường tròn $(T)$ qua ba điểm $A, B, C$.*

**Phân tích.** Trước hết, ta tìm tọa độ điểm $C$: Từ giả thiết $G \in \Delta$, ta có thể viết tọa độ của $G$ chỉ phụ thuộc một tham số $x_G$. Sử dụng công thức tính tọa độ trọng tâm của tam giác, ta tìm được tọa độ của $C$ cũng chỉ phụ thuộc một tham số $x_G$. Viết PT đường thẳng $AB$. Tính $S_{ABC} = \dfrac{1}{2}AB \cdot d(C, AB)$, buộc diện tích này bằng $\dfrac{3}{2}$, tìm được $x_G$, từ đó suy ra được tọa độ của $C$.

**Lời giải.** Giả sử $G(x_G; 3x_G - 8) \in \Delta$, $C(x_C; y_C)$. Vì $G$ là trọng tâm của $\triangle ABC$ nên

$$\begin{cases} x_G = \dfrac{2 + 3 + x_C}{3} \\ 3x_G - 8 = \dfrac{-3 - 2 + y_C}{3} \end{cases} \Rightarrow \begin{cases} x_C = 3x_G - 5 \\ y_C = 9x_G - 19 \end{cases}$$

$\Rightarrow C(3x_G - 5; 9x_G - 19)$. PT $AB: x - y - 5 = 0$. Ta có

$$\frac{3}{2} = S_{ABC} = \frac{1}{2}AB \cdot d(C, AB) = \frac{|9 - 6x_G|}{2} \Leftrightarrow |3 - 2x_G| = 1 \Leftrightarrow x_G = 2 \text{ hoặc } x_G = 1$$

$\Rightarrow C(1; -1)$ hoặc $C(-2; -10)$.

Giả sử $(T): x^2 + y^2 + 2ax + 2by + c = 0$. Do $(T)$ đi qua $A, B$ và $C(1; -1)$ nên

$$\begin{cases} 4 + 9 + 4a - 6b + c = 0 \\ 9 + 4 + 6a - 4b + c = 0 \\ 1 + 1 + 2a - 2b + c = 0. \end{cases}$$

Giải hệ trên được $a = -\dfrac{11}{6}, b = \dfrac{11}{6}, c = \dfrac{16}{3}$. Lúc đó

$$(T): x^2 + y^2 - \frac{11}{3}x + \frac{11}{3}y + \frac{16}{3} = 0.$$

Tương tự, với $C(-2; -10)$ ta có

$$(T): x^2 + y^2 - \frac{91}{3}x + \frac{91}{3}y + \frac{416}{3} = 0. \quad \square$$

#### Thí dụ 2 (Dự bị Khối A – 2004)
*Viết phương trình đường tròn $(C)$ đi qua hai điểm $A(-1; 1)$, gốc tọa độ $O(0; 0)$ và tiếp xúc với đường thẳng $\Delta: x - y + 1 - \sqrt{2} = 0$.*

**Phân tích.** Vì $(C)$ đi qua $A, O$, ta có $IA = IO = R$ (với $I(a; b)$ là tâm đường tròn cần tìm) và giả thiết còn lại giúp ta tìm được $R = d(I; \Delta)$.

**Lời giải.** Ta có $IA = IO = d(I; \Delta) = \dfrac{|a - b + 1 - \sqrt{2}|}{\sqrt{2}} = R$

$$\Leftrightarrow \begin{cases} IA = IO \\ IO = d(I; \Delta) \end{cases} \Leftrightarrow \begin{cases} (-1 - a)^2 + (1 - b)^2 = a^2 + b^2 \\ \sqrt{a^2 + b^2} = \dfrac{|a - b + 1 - \sqrt{2}|}{\sqrt{2}} \end{cases}$$

$\Leftrightarrow a = 0, b = 1$ hoặc $a = -1, b = 0 \Rightarrow R = 1$.  
Vậy $(C): x^2 + (y - 1)^2 = 1$ hoặc $(C): (x + 1)^2 + y^2 = 1$. $\square$

*Nhận xét.* Có thể giải theo cách khác như sau:
- Viết PT đường trung trực $d$ của đoạn thẳng $AO$, khi đó tâm $I$ của $(C)$ sẽ thuộc $d$. Từ đó, ta tìm được tọa độ của $I$ chỉ phụ thuộc một tham số $x_I$. Tìm $x_I$ từ hệ thức $IA = d(I, \Delta)$, tìm được tọa độ của $I$ và tính được $IA$.
- Viết PT đường tròn $(C)$ có tâm $I$ và bán kính $IA$.

#### Thí dụ 3
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 - 2x + 4y + 2 = 0$. Viết phương trình đường tròn $(C')$ tâm $M(5; 1)$ biết rằng $(C')$ cắt $(C)$ tại hai điểm $A, B$ sao cho $AB = \sqrt{3}$.*

**Phân tích.**
- Tìm tâm $I$ và bán kính $R$ của $(C)$.
- Viết PT đường thẳng $IM$. Tìm tọa độ trung điểm $H$ của đoạn $AB$ từ

$$\begin{cases} H \in IM \\ IH = \sqrt{R^2 - AH^2} = \dfrac{3}{2}. \end{cases}$$

- Viết PT đường tròn $(C')$ tâm $M$, bán kính $MA = \sqrt{MH^2 + AH^2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/duong-tron-td3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 — Hai đường tròn (C) và (C') cắt nhau tại A, B">
  <figcaption>Hình minh họa Thí dụ 3</figcaption>
</figure>

**Lời giải.** $(C)$ có tâm $I(1; -2)$, bán kính $R = \sqrt{3}$.  
PT $IM: 3x - 4y - 11 = 0$. Gọi $H(x; y)$ là trung điểm của $AB$. Ta có

$$\begin{cases} H \in IM \\ IH = \sqrt{R^2 - AH^2} = \dfrac{3}{2} \end{cases} \Leftrightarrow \begin{cases} 3x - 4y - 11 = 0 \\ (x - 1)^2 + (y + 2)^2 = \dfrac{9}{4} \end{cases}$$

$$\Leftrightarrow \begin{cases} x = -\dfrac{1}{5} \\ y = -\dfrac{29}{10} \end{cases} \text{ hoặc } \begin{cases} x = \dfrac{11}{5} \\ y = -\dfrac{11}{10}. \end{cases}$$

Suy ra $H\left(-\dfrac{1}{5}; -\dfrac{29}{10}\right)$ hoặc $H\left(\dfrac{11}{5}; -\dfrac{11}{10}\right)$.

- Với $H\left(-\dfrac{1}{5}; -\dfrac{29}{10}\right)$, ta có $MA = \sqrt{MH^2 + AH^2} = \sqrt{43}$. Lúc đó $(C'): (x - 5)^2 + (y - 1)^2 = 43$.
- Với $H\left(\dfrac{11}{5}; -\dfrac{11}{10}\right)$, ta có $MA = \sqrt{MH^2 + AH^2} = \sqrt{13}$. Lúc đó $(C'): (x - 5)^2 + (y - 1)^2 = 13$. $\square$

### Dạng 2. Viết phương trình tiếp tuyến và cát tuyến của đường tròn $(C)$

#### Bài toán 1
*Viết PT tiếp tuyến với đường tròn $(I; R)$, biết:*
a) Tiếp điểm $M_0(x_0; y_0)$.  
b) Tiếp tuyến đi qua $M_1(x_1; y_1)$ cho trước, $M_1$ nằm ngoài $(I; R)$.  
c) Tiếp tuyến song song (hoặc vuông góc) với đường thẳng cho trước.  
d) Tiếp tuyến tạo với đường thẳng $d$ cho trước một góc $\alpha$ ($0^\circ < \alpha < 90^\circ$) cho trước.

**Cách giải.**  
a) Viết PT đường thẳng vuông góc với $IM_0$ tại $M_0$.  
b) Ta có thể sử dụng một trong các cách sau:
- Viết PT đường tròn $(C')$ đường kính $M_1I$. Tìm các giao điểm $A, B$ của $(C')$ và $(C)$. Viết PT các đường thẳng $M_1A, M_1B$.
- Hoặc giả sử $I(x_I; y_I)$ và $\Delta: ax + by + c = 0$ (với điều kiện $a^2 + b^2 > 0$) là tiếp tuyến cần tìm. Để tìm $a, b, c$ ta cần giải hệ PT

$$\begin{cases} \dfrac{|ax_I + by_I + c|}{\sqrt{a^2 + b^2}} = R \\ ax_1 + by_1 + c = 0. \end{cases}$$

c) Từ ĐK cho trước ta suy ra dạng PT đường thẳng, sau đó sử dụng ĐK tiếp xúc giữa đường thẳng và đường tròn.  
d) Viết PT đường thẳng $d'$ qua $I$ và tạo với $d$ một góc $\alpha$. Viết PT đường thẳng $d_1 \parallel d'$ và tiếp xúc với $(I; R)$.

#### Thí dụ 4
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 - 2x - 2y - 8 = 0$ và đường thẳng $\ell: 2x - y - 2 = 0$. Viết PT tiếp tuyến với $(C)$, biết tiếp tuyến đó tạo với $\ell$ một góc $45^\circ$.*

**Phân tích.** Tìm tâm $I$, bán kính $R$ của $(C)$. Giả sử $\Delta: ax + by + c = 0$ (với $a^2 + b^2 > 0$) là tiếp tuyến cần tìm. Tìm các hệ số $a, b, c$ của $\Delta$ từ hệ ĐK $\begin{cases} d(I, \Delta) = R \\ \cos(\ell, \Delta) = \cos 45^\circ. \end{cases}$

**Lời giải.** $(C)$ có tâm $I(1; 1)$, bán kính $R = \sqrt{10}$. Giả sử $\Delta: ax + by + c = 0$ ($a^2 + b^2 > 0$) là tiếp tuyến cần tìm. Từ giả thiết, ta có:

$$\begin{cases} d(I, \Delta) = \sqrt{10} \\ \cos(\ell, \Delta) = \dfrac{\sqrt{2}}{2} \end{cases} \Rightarrow \begin{cases} a = 3, b = 1, c = 6 \text{ (hoặc } c = -14) \\ a = 1, b = -3, c = -8 \text{ (hoặc } c = 12). \end{cases}$$

Vậy có bốn tiếp tuyến cần tìm là: $3x + y + 6 = 0$, $3x + y - 14 = 0$, $x - 3y - 8 = 0$ và $x - 3y + 12 = 0$. $\square$

#### Bài toán 2
*Viết PT tiếp tuyến chung của hai đường tròn $(I_1; R_1)$ và $(I_2; R_2)$.*

**Cách giải.** Ta có thể sử dụng một trong các cách sau:
- Giả sử $\Delta: ax + by + c = 0$ ($a^2 + b^2 > 0$) là tiếp tuyến chung của $(I_1; R_1)$ và $(I_2; R_2)$. Khi đó $\begin{cases} d(I_1, \Delta) = R_1 \\ d(I_2, \Delta) = R_2. \end{cases}$ ĐK này dẫn đến hệ tìm $a, b, c$.
- Viết PT đường thẳng $\Delta$ tiếp xúc với $(I_1; R_1)$ tại $M_0(x_0; y_0) \in (I_1; R_1)$ (với ẩn $x_0, y_0$). Từ ĐK $\Delta$ tiếp xúc với $(I_2; R_2)$, ta suy ra $x_0, y_0$, tìm được PT của $\Delta$.

#### Thí dụ 5
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho hai đường tròn $(C_1): x^2 + y^2 - 2x + 4y - 4 = 0$ và $(C_2): x^2 + y^2 + 2x - 2y - 14 = 0$. Viết phương trình các tiếp tuyến chung của $(C_1)$ và $(C_2)$.*

**Phân tích.** Tìm tâm $I_1$, bán kính $R_1$ của $(C_1)$; tâm $I_2$, bán kính $R_2$ của $(C_2)$. Giả sử $\Delta: ax - y + b = 0$ là tiếp tuyến chung của $(C_1)$ và $(C_2)$. Tìm các hệ số $a, b$ của $\Delta$ từ hệ điều kiện $\begin{cases} d(I_1; \Delta) = R_1 \\ d(I_2; \Delta) = R_2. \end{cases}$

**Lời giải.** Đường tròn $(C_1)$ có tâm $I_1(1; -2)$ và bán kính $R_1 = 3$; đường tròn $(C_2)$ có tâm $I_2(-1; 1)$ và bán kính $R_2 = 4$. Xét đường thẳng $\Delta$ có dạng: $ax - y + b = 0$. Để $\Delta$ là tiếp tuyến chung của hai đường tròn thì

$$\begin{cases} d(I_1; \Delta) = R_1 \\ d(I_2; \Delta) = R_2 \end{cases} \Leftrightarrow \begin{cases} \dfrac{|a + 2 + b|}{\sqrt{a^2 + 1}} = 3 \\ \dfrac{|-a - 1 + b|}{\sqrt{a^2 + 1}} = 4 \end{cases}$$

$$\Leftrightarrow (a; b) = \left(\frac{-6 + 2\sqrt{3}}{3}; \frac{9 - 14\sqrt{3}}{3}\right) \text{ hoặc } (a; b) = \left(\frac{-6 - 2\sqrt{3}}{3}; \frac{9 + 14\sqrt{3}}{3}\right).$$

Vậy có hai tiếp tuyến chung cần tìm là:

$$\Delta: (-6 + 2\sqrt{3})x - 3y + 9 - 14\sqrt{3} = 0 \quad \text{và} \quad \Delta: (-6 - 2\sqrt{3})x - 3y + 9 + 14\sqrt{3} = 0. \quad \square$$

*Nhận xét.* Đối với cách giải trên, ta xét PT của $\Delta$ dạng $ax - y + b = 0$ là đã xem đường thẳng này có hệ số góc bằng $a$, nhưng trong thực tế giải toán vẫn có thể tồn tại đường thẳng dạng $x = x_0$ là tiếp tuyến chung của hai đường tròn. Vì vậy, sau khi làm xong cần kiểm tra xem có đủ số tiếp tuyến chung hay chưa, nếu chưa đủ ta phải xét thêm trường hợp tiếp tuyến $\Delta$ có PT dạng $x = x_0$.

*Lưu ý.* Cho hai đường tròn $(C_1)$ và $(C_2)$:
- Nếu $(C_1)$ và $(C_2)$ chứa trong nhau ($I_1I_2 < |R_1 - R_2|$) thì số tiếp tuyến chung là $0$.
- Nếu $(C_1)$ và $(C_2)$ tiếp xúc trong ($I_1I_2 = |R_1 - R_2|$) thì số tiếp tuyến chung là $1$.
- Nếu $(C_1)$ và $(C_2)$ cắt nhau ($|R_1 - R_2| < I_1I_2 < R_1 + R_2$) thì số tiếp tuyến chung là $2$.
- Nếu $(C_1)$ và $(C_2)$ tiếp xúc ngoài ($I_1I_2 = R_1 + R_2$) thì số tiếp tuyến chung là $3$.
- Nếu $(C_1)$ và $(C_2)$ ở ngoài nhau ($I_1I_2 > R_1 + R_2$) thì số tiếp tuyến chung là $4$.

#### Bài toán 3
*Viết PT đường thẳng $\Delta$ đi qua một điểm $M$ cho trước, cắt đường tròn $(C)$ cho trước tại hai điểm $A, B$ sao cho $AB = k$ ($k > 0$).*

**Cách giải.** Tìm tâm $I$, bán kính $R$ của $(C)$. Gọi $H$ là trung điểm của $AB$ thì $IH = \sqrt{R^2 - \left(\dfrac{k}{2}\right)^2}$.  
Giả sử $\Delta: ax + by + c = 0$ ($a^2 + b^2 > 0$) là đường thẳng cần tìm. Từ các điều kiện $M \in \Delta$ và $d(I, \Delta) = IH$ ta tìm được $a, b, c$.

#### Thí dụ 6
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 - 8x - 2y - 8 = 0$ và điểm $M(9; 6)$. Viết PT đường thẳng cắt đường tròn $(C)$ tại hai điểm $A, B$ sao cho $AB = 4\sqrt{5}$.*

**Lời giải.** $(C)$ có tâm $I(4; 1)$, bán kính $R = 5$. Gọi $H$ là trung điểm của $AB$ thì $IH = \sqrt{5}$.  
Giả sử $\Delta: ax + by + c = 0$ ($a^2 + b^2 > 0$) là đường thẳng cần tìm. Vì $M \in \Delta$ nên $c = -9a - 6b \Rightarrow \Delta: ax + by - 9a - 6b = 0$. Ta có

$$d(I, \Delta) = IH \Leftrightarrow \frac{5|a + b|}{\sqrt{a^2 + b^2}} = \sqrt{5} \Leftrightarrow 4a^2 + 10ab + 4b^2 = 0.$$

Do $a^2 + b^2 > 0$ nên nếu chọn $b = -1$ thì $a = 2$ hoặc $a = \dfrac{1}{2}$. Vậy có hai đường thẳng cần tìm, với PT là $2x - y - 12 = 0$; $x - 2y + 3 = 0$. $\square$

### Dạng 3. Tìm điểm thuộc đường tròn thỏa mãn điều kiện cho trước

**Cách giải.**
- Nếu giả thiết có điều kiện về góc thì dùng hệ thức lượng trong tam giác.
- Nếu điểm cần tìm trên đường tròn nằm trên một đường $(T)$ khác thì ta giải hệ PT, tìm giao điểm của đường tròn và $(T)$.

#### Thí dụ 7
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): (x - 2)^2 + y^2 = 4$. Gọi $I$ là tâm của $(C)$. Xác định tọa độ điểm $M$ có tung độ dương thuộc $(C)$ sao cho diện tích tam giác $OIM$ bằng $\sqrt{3}$ ($O$ là gốc tọa độ).*

**Phân tích.** Tìm tâm $I$ của $(C)$, suy ra PT của đường thẳng $OI$. Tìm tọa độ $(x; y)$ của điểm $M$ từ hệ điều kiện $M \in (C)$, $S_{OIM} = \dfrac{1}{2}OI \cdot d(M, OI) = \sqrt{3}$ và $y > 0$.

**Lời giải.** $(C)$ có tâm $I(2; 0)$. $OI = 2$, PT $OI: y = 0$. Giả sử $M(x; y)$ với $y > 0$ là điểm cần tìm.  
Ta có $d(M, OI) = |y| = y$; $\sqrt{3} = S_{OIM} = \dfrac{1}{2}OI \cdot d(M, OI) = \dfrac{1}{2} \cdot 2 \cdot y = y$. $M \in (C)$ nên có tọa độ thỏa mãn

$$\begin{cases} (x - 2)^2 + y^2 = 4 \\ y = \sqrt{3} \end{cases}$$

Vậy $M(3; \sqrt{3})$ hoặc $M(1; \sqrt{3})$. $\square$

#### Thí dụ 8 (Khối A – 2011)
*Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường thẳng $\Delta: x + y + 2 = 0$ và đường tròn $(C): x^2 + y^2 - 4x - 2y = 0$. Gọi $I$ là tâm của $(C)$, $M$ là điểm thuộc $\Delta$. Qua $M$ kẻ các tiếp tuyến $MA$ và $MB$ đến $(C)$ ($A$ và $B$ là các tiếp điểm). Tìm tọa độ điểm $M$, biết $S_{MAIB} = 10$.*

**Phân tích.** $\widehat{MAI} = \widehat{MBI} = 90^\circ$ và $MA = MB$ nên $S_{MAIB} = 2S_{MIB} = MB \cdot IB$. Tính được $MI$, ngoài ra $M \in \Delta$ nên $M$ có thể tìm được bằng cách tìm giao điểm của $\Delta$ và đường tròn tâm $I$, bán kính $IM$.

**Lời giải.** $(C)$ có tâm $I(2; 1)$ và bán kính $R = IB = \sqrt{5}$.  
Ta có $S_{MIB} = \dfrac{1}{2}S_{MAIB} = 5$, hay $MB \cdot IB = 10 \Leftrightarrow MB = 2\sqrt{5} \Rightarrow MI = 5$. Tọa độ của điểm $M$ là nghiệm của hệ

$$\begin{cases} x + y + 2 = 0 \\ (x - 2)^2 + (y - 1)^2 = 25 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = -3; y = 1 \\ x = 2; y = -4. \end{array}\right.$$

Vậy $M(-3; 1)$ hoặc $M(2; -4)$. $\square$

*Nhận xét.* Có thể giải theo cách khác như sau:
- Tìm tâm $I$, bán kính $R$ của $(C)$.
- Từ $S_{MAIB} = IA \cdot MA = 10$, tính được $MA, IM$.
- Do $M \in \Delta$ nên ta có thể viết được tọa độ của $M$ chỉ phụ thuộc một tham số $t$. Kết hợp với kết quả của việc tính $IM$ ở trên, ta suy ra được giá trị $t$.

## Bài tập

1. Trong mặt phẳng với hệ tọa độ $Oxy$, cho hai điểm $A(2; 0)$ và $B(6; 4)$. Viết PT đường tròn $(C)$ tiếp xúc với trục hoành tại điểm $A$ và khoảng cách từ tâm của $(C)$ đến $B$ bằng $5$ *(Khối B – 2005)*.
2. Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường thẳng $\Delta: x - y = 0$. Đường tròn $(C)$ có bán kính $R = \sqrt{10}$ cắt $\Delta$ tại hai điểm $A$ và $B$ sao cho $AB = 4\sqrt{2}$. Tiếp tuyến của $(C)$ tại $A$ và $B$ cắt nhau tại một điểm thuộc tia $Oy$. Viết PT đường tròn $(C)$ *(Khối A – 2013)*.
3. Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C_1): x^2 + y^2 = 4$, $(C_2): x^2 + y^2 - 12x + 18 = 0$ và đường thẳng $d: x - y - 4 = 0$. Viết PT đường tròn có tâm thuộc $(C_2)$, tiếp xúc với $d$ và cắt $(C_1)$ tại hai điểm phân biệt $A$ và $B$ sao cho $AB \perp d$ *(Khối B – 2012)*.
4. Trong mặt phẳng với hệ tọa độ $Oxy$, cho $\triangle ABC$ với $A(3; -7), B(9; -5)$ và $C(-5; 9)$. Viết phương trình tiếp tuyến với đường tròn ngoại tiếp $\triangle ABC$, biết tiếp tuyến đó đi qua điểm $M(-2; -7)$.
5. Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 + 2x - 6y + 9 = 0$ và đường thẳng $d: 3x - 4y + 5 = 0$. Tìm điểm $M$ thuộc $(C)$ và điểm $N$ thuộc $d$ sao cho đoạn $MN$ có độ dài nhỏ nhất.
6. Trong mặt phẳng với hệ tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 + 2x - 4y = 0$ và đường thẳng $d: x - y + 1 = 0$. Tìm tọa độ điểm $M$ thuộc đường thẳng $d$ mà qua đó kẻ được hai đường thẳng tiếp xúc với $(C)$ tại $A$ và $B$ sao cho $\widehat{AMB} = 60^\circ$.
