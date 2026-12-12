---
layout: thtt_article
title: "Ứng dụng tâm tỉ cự của hệ điểm trong giải toán hình học giải tích"
slug: "04-ung-dung-tam-ti-cu-trong-giai-toan-hinh-hoc-giai-tich"
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Huỳnh Văn Minh (GV Trường PTDTNT Sa Thầy, Kon Tum)"
issue: 502
month: "04"
year: 2019
magazine_pages: "6–10"
lang: vi
permalink: /thtt/502/04-ung-dung-tam-ti-cu-trong-giai-toan-hinh-hoc-giai-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

## I. Mở đầu

Nối tiếp bài viết *"Ứng dụng từ hai định lý cơ bản"* đã đăng trên Tạp chí TH&TT tháng 7 năm 2014, tác giả tiếp tục phát triển kết quả trên hệ điểm $\{A_i\}_{i=\overline{1,n}}$ cùng với bộ số thực $\{k_i\}_{i=\overline{1,n}}$ sao cho $\sum_{i=1}^n k_i \ne 0$ được thể hiện thành một định lí toán học.

**Định lí.** *Cho hệ điểm $\{A_i\}_{i=\overline{1,n}}$ cùng với bộ số thực $\{k_i\}_{i=\overline{1,n}}$ sao cho $\sum_{i=1}^n k_i \ne 0$, bao giờ cũng tồn tại duy nhất điểm $I$ sao cho $\sum_{i=1}^n k_i \overrightarrow{IA_i} = \vec{0}$. Điểm $I$ được gọi là **tâm tỉ cự** của hệ điểm $\{A_i\}_{i=\overline{1,n}}$ cùng với bộ số thực $\{k_i\}_{i=\overline{1,n}}$, viết tắt là $\{A_i(k_i)\}_{i=\overline{1,n}}$.*

**Tính chất tâm tỉ cự của hệ điểm $\{A_i(k_i)\}_{i=\overline{1,n}}$.** Gọi $I$ là tâm tỉ cự của hệ điểm $\{A_i(k_i)\}_{i=\overline{1,n}}$. Khi đó, với mọi điểm $M$ ta có:
$$\sum_{i=1}^n k_i \overrightarrow{MA_i} = \left(\sum_{i=1}^n k_i\right)\overrightarrow{MI}.$$

Vận dụng tính chất tâm tỉ cự của hệ điểm ta có thể giải nhanh một số bài toán hình học giải tích trong đề thi THPT Quốc gia. Sau đây là một số thí dụ minh họa cho nhận định trên.

---

## II. Nội dung

### Bài toán với hệ hai điểm

Gọi $I$ là tâm tỉ cự hệ hai điểm $\{A; B\}$ cùng với bộ số thực $\{\alpha; \beta\}$, tức là $\alpha\overrightarrow{IA} + \beta\overrightarrow{IB} = \vec{0}$. Khi đó:

1. Với mọi điểm $M$ ta có phân tích:
$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} = \alpha(\overrightarrow{MI} + \overrightarrow{IA}) + \beta(\overrightarrow{MI} + \overrightarrow{IB}) = (\alpha + \beta)\overrightarrow{MI} + (\alpha\overrightarrow{IA} + \beta\overrightarrow{IB}) = (\alpha + \beta)\overrightarrow{MI}.$$

2. Với mọi điểm $M$ ta có phân tích:
$$\alpha MA^2 + \beta MB^2 = \alpha(\overrightarrow{MI} + \overrightarrow{IA})^2 + \beta(\overrightarrow{MI} + \overrightarrow{IB})^2 = \alpha IA^2 + \beta IB^2 + 2\overrightarrow{MI}(\alpha\overrightarrow{IA} + \beta\overrightarrow{IB}) + (\alpha + \beta)MI^2 = \alpha IA^2 + \beta IB^2 + (\alpha + \beta)MI^2.$$

Sau đây là một số thí dụ sử dụng phân tích 1, 2 để giải.

**Thí dụ 1.** *Trong mặt phẳng tọa độ $(Oxy)$, cho hai điểm $A(4; 3)$, $B(-3; -4)$ và đường thẳng $\Delta: 3x + 5y - 21 = 0$. Tìm trên $\Delta$ điểm $M$ sao cho vectơ $\vec{u} = 2\overrightarrow{MA} + 5\overrightarrow{MB}$ có môđun nhỏ nhất.*

*Phân tích.* Ta xét bài toán tìm tâm tỉ cự $I$ của hệ hai điểm $\{A; B\}$ cùng bộ số thực $\{2; 5\}$.

*Lời giải.* Gọi $I(x; y)$ là điểm thỏa mãn đẳng thức $2\overrightarrow{IA} + 5\overrightarrow{IB} = \vec{0}$. Khi đó:
$$\begin{cases} 7x = 2x_A + 5x_B = -7 \\ 7y = 2y_A + 5y_B = -14 \end{cases} \Leftrightarrow \begin{cases} x = -1 \\ y = -2 \end{cases} \Leftrightarrow I(-1; -2).$$

Áp dụng kết quả 1 ta có $\vec{u} = 2\overrightarrow{MA} + 5\overrightarrow{MB} = 7\overrightarrow{MI}$. Điểm $I(-1; -2)$ cố định, điểm $M \in \Delta$ nên $|\vec{u}|$ nhỏ nhất khi độ dài $MI$ nhỏ nhất, tức là $M$ là hình chiếu vuông góc của $I$ trên $\Delta$. Đường thẳng qua $I$ vuông góc với $\Delta$ có phương trình $\begin{cases} x = -1 + 3t \\ y = -2 + 5t. \end{cases}$

Điểm $M(x, y) = d \cap \Delta$: $\begin{cases} x = -1 + 3t,\; y = -2 + 5t \\ 3x + 5y - 21 = 0 \end{cases} \Rightarrow t = 1$. Tọa độ điểm $M(2; 3)$.

**Thí dụ 2.** *Trong không gian với hệ trục tọa độ Descartes $Oxyz$, cho hai điểm $A(-1; 3; -6)$, $B(6; -4; 8)$ và mặt phẳng có phương trình $(P): 2x - 3y + 2z - 5 = 0$. Tìm trên $(P)$ điểm $M$ sao cho vectơ $\vec{u} = 2\overrightarrow{MA} + 5\overrightarrow{MB}$ có môđun nhỏ nhất.*

*Phân tích.* Ta xét bài toán tìm tâm tỉ cự $I$ của hệ hai điểm $\{A; B\}$ cùng bộ số thực $\{2; 5\}$.

*Lời giải.* Gọi $I(x; y; z)$ thỏa mãn $2\overrightarrow{IA} + 5\overrightarrow{IB} = \vec{0}$. Khi đó:
$$\begin{cases} 2x_A + 5x_B = 7x = 28 \\ 2y_A + 5y_B = 7y = -14 \\ 2z_A + 5z_B = 7z = 28 \end{cases} \Rightarrow I(4; -2; 4).$$

Áp dụng kết quả 1 ta có $\vec{u} = 7\overrightarrow{MI}$, nên $|\vec{u}|$ nhỏ nhất khi $MI \perp (P)$. Phương trình đường thẳng $MI: \begin{cases} x = 4 + 2t \\ y = -2 - 3t \\ z = 4 + 2t. \end{cases}$

Giao điểm $M = MI \cap (P)$ thỏa mãn $17t + 17 = 0 \Rightarrow t = -1 \Rightarrow M(2; 1; 2)$.

**Thí dụ 3.** *Trong mặt phẳng tọa độ $(Oxy)$ cho hai điểm $A(7; 13)$, $B(5; 5)$ và $\Delta: 3x + 4y - 3 = 0$. Tìm trên đường thẳng $\Delta$ điểm $M$ sao cho $3MA^2 - 5MB^2$ lớn nhất.*

*Lời giải.* Gọi $I(x; y)$ thỏa mãn $3\overrightarrow{IA} - 5\overrightarrow{IB} = \vec{0} \Rightarrow \begin{cases} 3x_A - 5x_B = -2x \\ 3y_A - 5y_B = -2y \end{cases} \Rightarrow I(2; -7)$.

Áp dụng kết quả 2 ta có $3MA^2 - 5MB^2 = 3IA^2 - 5IB^2 - 2MI^2$, lớn nhất khi $MI$ bé nhất, tức $MI \perp \Delta$. Đường thẳng $d$ qua $I$ vuông góc với $\Delta$ có phương trình $\begin{cases} x = 2 + 3t \\ y = -7 + 4t. \end{cases}$ Giao với $\Delta: 3x + 4y - 3 = 0 \Rightarrow t = 1 \Rightarrow M(5; -3)$.

**Thí dụ 4.** *Trong mặt phẳng tọa độ $(Oxy)$, cho hai điểm $A(1; -5)$, $B(-3; -9)$ và $\Delta: 4x + 5y + 7 = 0$. Tìm trên đường thẳng $\Delta$ điểm $M$ sao cho $MA^2 + 3MB^2$ nhỏ nhất.*

*Lời giải.* Gọi $I(x; y)$ thỏa mãn $\overrightarrow{IA} + 3\overrightarrow{IB} = \vec{0} \Rightarrow \begin{cases} x_A + 3x_B = 4x = -8 \\ y_A + 3y_B = 4y = -32 \end{cases} \Rightarrow I(-2; -8)$.

Áp dụng kết quả 2: $MA^2 + 3MB^2 = IA^2 + 3IB^2 + 4MI^2$, nhỏ nhất khi $MI \perp \Delta$. Đường thẳng $MI: \begin{cases} x = -2 + 4t \\ y = -8 + 5t. \end{cases}$ Giao với $\Delta: 4x + 5y + 7 = 0 \Rightarrow t = 1 \Rightarrow M(2; -3)$.

**Thí dụ 5.** *Trong mặt phẳng tọa độ $(Oxy)$, cho $A(7; 8)$, $B(5; 6)$ và $\Delta: 3x + 5y - 39 = 0$, điểm $M$ thuộc $\Delta$. Tìm giá trị lớn nhất của $5MA^2 - 7MB^2$.*

*Lời giải.* Gọi $I(x; y)$ thỏa mãn $5\overrightarrow{IA} - 7\overrightarrow{IB} = \vec{0} \Rightarrow \begin{cases} 5x_A - 7x_B = -2x = 0 \\ 5y_A - 7y_B = -2y = -2 \end{cases} \Rightarrow I(0; 1)$.

Ta có $5MA^2 - 7MB^2 = 5IA^2 - 7IB^2 - 2MI^2$, lớn nhất khi $MI \perp \Delta$. Phương trình đường thẳng $MI: 5x - 3y + 3 = 0$. Giải hệ $\begin{cases} 5x - 3y + 3 = 0 \\ 3x + 5y - 39 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 6. \end{cases}$

Vậy $\max(5MA^2 - 7MB^2) = 72$.

**Thí dụ 6.** *Trong không gian với hệ tọa độ Descartes $Oxyz$, cho hai điểm $A(-1; -7; -7)$, $B(1; -5; -5)$ và đường thẳng $\Delta: \frac{x - 8}{3} = \frac{y - 9}{5} = \frac{z + 5}{-1}$, $M$ là điểm thay đổi thuộc $\Delta$. Tìm giá trị lớn nhất của $3MA^2 - 5MB^2$.*

*Lời giải.* Tâm tỉ cự $I(x; y; z)$ của $\{A(3), B(-5)\}$ thỏa mãn $\begin{cases} 3x_A - 5x_B = -2x = -8 \\ 3y_A - 5y_B = -2y = 4 \\ 3z_A - 5z_B = -2z = 4 \end{cases} \Rightarrow I(4; -2; -2)$.

Ta có $3MA^2 - 5MB^2 = 3IA^2 - 5IB^2 - 2MI^2$, lớn nhất khi $MI \perp \Delta$. Mặt phẳng qua $I$ vuông góc với $\Delta$ là $(P): 3x + 5y - z - 4 = 0$. Giao điểm $M = \Delta \cap (P)$ cho $t = -2 \Rightarrow M(2; -1; -3)$. Vậy $\max(3MA^2 - 5MB^2) = 78$.

**Thí dụ 7.** *Trong không gian với hệ trục tọa độ Descartes $Oxyz$ cho hai điểm $A(-1; 1; 3)$, $B(-5; 3; 5)$ và mặt phẳng $(P): 3x - y - 2z - 3 = 0$, điểm $M$ thay đổi thuộc $(P)$. Tìm giá trị nhỏ nhất của biểu thức $5MA^2 - 3MB^2$.*

*Lời giải.* Tâm tỉ cự $I(x; y; z)$ của $\{A(5), B(-3)\}$ thỏa mãn $5\overrightarrow{IA} - 3\overrightarrow{IB} = \vec{0} \Rightarrow I(5; -2; 0)$.

Ta có $5MA^2 - 3MB^2 = 5IA^2 - 3IB^2 + 2MI^2$, nhỏ nhất khi $MI \perp (P)$. Đường thẳng $MI: \begin{cases} x = 5 + 3t \\ y = -2 - t \\ z = -2t. \end{cases}$ Giao với $(P): 3x - y - 2z - 3 = 0 \Rightarrow t = -1 \Rightarrow M(2; -1; 2)$. Vậy $\min(5MA^2 - 3MB^2) = -152$.

---

### Bài toán với hệ ba điểm

Gọi $I$ là tâm tỉ cự hệ ba điểm $\{A; B; C\}$ cùng với bộ số thực $\{\alpha; \beta; \delta\}$, tức là $\alpha\overrightarrow{IA} + \beta\overrightarrow{IB} + \delta\overrightarrow{IC} = \vec{0}$. Khi đó:

3. Với mọi điểm $M$ ta có phân tích:
$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \delta\overrightarrow{MC} = (\alpha + \beta + \delta)\overrightarrow{MI}.$$

4. Với mọi điểm $M$ ta có phân tích:
$$\alpha MA^2 + \beta MB^2 + \delta MC^2 = \alpha IA^2 + \beta IB^2 + \delta IC^2 + (\alpha + \beta + \delta)MI^2.$$

**Thí dụ 8.** *Trong mặt phẳng tọa độ $(Oxy)$, cho ba điểm $A(-7; 1)$, $B(3; 2)$, $C(-4; -5)$ và đường thẳng $\Delta: 5x - 4y - 39 = 0$. Tìm trên đường thẳng $\Delta$ điểm $M$ sao cho vectơ $\vec{u} = \overrightarrow{MA} + 3\overrightarrow{MB} + 5\overrightarrow{MC}$ có môđun nhỏ nhất.*

*Lời giải.* Tâm tỉ cự $I(x; y)$ thỏa mãn $\overrightarrow{IA} + 3\overrightarrow{IB} + 5\overrightarrow{IC} = \vec{0} \Rightarrow I(-2; -2)$. Khi đó $\vec{u} = 9\overrightarrow{MI}$, môđun nhỏ nhất khi $MI \perp \Delta$. Đường thẳng $MI: \begin{cases} x = -2 + 5t \\ y = -2 - 4t \end{cases}$ cắt $\Delta$ tại $t = 1 \Rightarrow M(3; -6)$.

**Thí dụ 9.** *Trong không gian $Oxyz$, cho ba điểm $A(7; 4; -3)$, $B(2; 4; 2)$, $C(6; 2; 2)$ và mặt phẳng $(P): 3x + 2y - 2z - 2 = 0$. Tìm trên $(P)$ điểm $M$ sao cho vectơ $\vec{u} = 2\overrightarrow{MA} + 3\overrightarrow{MB} + 5\overrightarrow{MC}$ có môđun nhỏ nhất.*

*Lời giải.* Tâm tỉ cự $I$ của $\{A(2), B(3), C(5)\}$ là $I(5; 3; 1)$, ta có $\vec{u} = 10\overrightarrow{MI}$. Đường thẳng $MI \perp (P)$ có phương trình $\begin{cases} x = 5 + 3t \\ y = 3 + 2t \\ z = 1 - 2t \end{cases}$ cắt $(P)$ tại $t = -1 \Rightarrow M(2; 1; 3)$.

**Thí dụ 10.** *Trong không gian $Oxyz$, cho ba điểm $A(1; 2; 3)$, $B(2; 4; 3)$, $C(-5; 0; 8)$ và đường thẳng $\Delta: \frac{x - 6}{2} = \frac{y - 9}{5} = \frac{z + 1}{1}$. Tìm trên $\Delta$ điểm $M$ sao cho vectơ $\vec{u} = 5\overrightarrow{MA} - 3\overrightarrow{MB} - \overrightarrow{MC}$ có môđun nhỏ nhất.*

*Lời giải.* Tâm tỉ cự $I$ của $\{A(5), B(-3), C(-1)\}$ là $I(4; -2; -2)$ và $\vec{u} = \overrightarrow{MI}$. Mặt phẳng qua $I$ vuông góc với $\Delta$ là $(P): 2x + 5y + z + 4 = 0$. Giao điểm $M = \Delta \cap (P)$ cho $t = -2 \Rightarrow M(2; 1; -3)$.

**Thí dụ 11.** *Trong mặt phẳng tọa độ $(Oxy)$, cho ba điểm $A(-2; 11)$, $B(-4; -8)$, $C(2; 7)$ và đường thẳng $\Delta: 3x + 5y - 34 = 0$. Tìm trên đường thẳng $\Delta$ điểm $M$ sao cho $MA^2 - 3MB^2 - 5MC^2$ lớn nhất.*

*Lời giải.* Tâm tỉ cự $I$ thỏa mãn $\overrightarrow{IA} - 3\overrightarrow{IB} - 5\overrightarrow{IC} = \vec{0}$ là $I(0; 0)$. Ta có $MA^2 - 3MB^2 - 5MC^2 = IA^2 - 3IB^2 - 5IC^2 - 7IM^2$, lớn nhất khi $IM \perp \Delta$. Đường thẳng $IM: \begin{cases} x = 3t \\ y = 5t \end{cases}$ cắt $\Delta$ tại $34t - 34 = 0 \Rightarrow t = 1 \Rightarrow M(3; 5)$.

**Thí dụ 12.** *Trong mặt phẳng tọa độ $(Oxy)$ cho $A(3; 5)$, $B(1; -3)$, $C(3; 1)$ và $\Delta: 3x + 5y - 19 = 0$. Tìm trên $\Delta$ điểm $M$ mà $MA^2 + 3MB^2 - 2MC^2$ nhỏ nhất.*

*Lời giải.* Tâm tỉ cự $I$ của $\{A(1), B(3), C(-2)\}$ là $I(0; -3)$. Ta có $MA^2 + 3MB^2 - 2MC^2 = IA^2 + 3IB^2 - 2IC^2 + 2MI^2$, nhỏ nhất khi $MI \perp \Delta$. Đường thẳng $MI: \begin{cases} x = 3t \\ y = -3 + 5t \end{cases}$ cắt $\Delta$ tại $t = 1 \Rightarrow M(3; 2)$.

**Thí dụ 13.** *Trong không gian $Oxyz$, cho ba điểm $A(2; 4; 3)$, $B(1; 1; 1)$, $C(-5; -11; -2)$ và điểm $M$ thay đổi thuộc đường thẳng $\Delta: \frac{x - 7}{2} = \frac{y + 1}{-3} = \frac{z + 13}{-5}$. Tìm giá trị lớn nhất của $3MA^2 - 5MB^2 + MC^2$.*

*Lời giải.* Tâm tỉ cự $I$ của $\{A(3), B(-5), C(1)\}$ là $I(4; 4; -2)$. Ta có $3MA^2 - 5MB^2 + MC^2 = (3IA^2 - 5IB^2 + IC^2) - MI^2$, lớn nhất khi $MI \perp \Delta$. Mặt phẳng qua $I$ vuông góc với $\Delta$ là $2x - 3y - 5z - 6 = 0$, cắt $\Delta$ tại $t = -2 \Rightarrow M(3; 5; -3)$. Vậy $\max(3MA^2 - 5MB^2 + MC^2) = 255$.

**Thí dụ 14.** *Trong không gian $Oxyz$, cho ba điểm $A(1; 8; 2)$, $B(4; 3; 2)$, $C(4; 5; 4)$ và điểm $M$ thay đổi thuộc mặt phẳng $(P): 5x - y + 3z - 2 = 0$. Tìm giá trị nhỏ nhất của $2MA^2 + 3MB^2 - 4MC^2$.*

*Lời giải.* Tâm tỉ cự $I$ của $\{A(2), B(3), C(-4)\}$ là $I(-2; 5; -6)$. Ta có $2MA^2 + 3MB^2 - 4MC^2 = 2IA^2 + 3IB^2 - 4IC^2 + IM^2$, nhỏ nhất khi $MI \perp (P)$. Đường thẳng $MI: \begin{cases} x = -2 + 5t \\ y = 5 - t \\ z = -6 + 3t \end{cases}$ cắt $(P)$ tại $t = 1 \Rightarrow M(3; 4; -3)$. Vậy $\min(2MA^2 + 3MB^2 - 4MC^2) = -33$.

---

## Bài tập tự luyện

1. Trong mặt phẳng tọa độ $(Oxy)$, cho $A(3; 2)$, $B(7; -6)$ và đường thẳng $\Delta: 2x + 3y + 13 = 0$, điểm $M$ thay đổi thuộc đường thẳng $\Delta$. Tìm giá trị nhỏ nhất của $MA^2 + 3MB^2$.
2. Trong không gian $Oxyz$, cho hai điểm $A(5; -4; 3)$, $B(7; -4; 3)$ và đường thẳng $\Delta: \dfrac{x + 3}{3} = \dfrac{y - 2}{-2} = \dfrac{z - 4}{-1}$. Tìm trên $\Delta$ điểm $M$ sao cho $\vec{u} = 5\overrightarrow{MA} - 3\overrightarrow{MB}$ có môđun nhỏ nhất.
3. Trong mặt phẳng tọa độ $(Oxy)$, cho ba điểm $A(1; 3)$, $B(4; 8)$, $C(3; 4)$ và điểm $M$ thay đổi thuộc đường thẳng $\Delta: x + 2y + 7 = 0$. Tìm giá trị lớn nhất của $MA^2 + 3MB^2 - 5MC^2$.
4. Trong không gian với hệ trục tọa độ $Oxyz$, cho ba điểm $A(3; 4; -1)$, $B(-2; 1; 4)$, $C(-1; 2; 3)$, đường thẳng $\Delta: \dfrac{x + 1}{2} = \dfrac{y + 6}{5} = \dfrac{z + 9}{3}$ và điểm $M$ thuộc $\Delta$. Tìm giá trị nhỏ nhất của $2MA^2 + 3MB^2 - 4MC^2$.
5. Trong không gian với hệ trục tọa độ Descartes $Oxyz$, cho ba điểm $A(2; 2; -1)$, $B(1; 2; 1)$, $C(2; 3; -1)$ và $M$ thay đổi thuộc mặt phẳng $(P): 5x + y - 3z - 4 = 0$. Tìm giá trị lớn nhất của $MA^2 - 4MB^2 + 2MC^2$.
