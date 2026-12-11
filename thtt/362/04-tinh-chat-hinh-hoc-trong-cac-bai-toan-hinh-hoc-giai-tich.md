---
layout: thtt_article
title: "Tính chất hình học trong các bài toán hình học giải tích"
slug: "04-tinh-chat-hinh-hoc-trong-cac-bai-toan-hinh-hoc-giai-tich"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Văn Hiền (GV THPT chuyên Lê Quý Đôn, Quảng Trị)"
issue: 362
month: "08"
year: 2007
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/362/04-tinh-chat-hinh-hoc-trong-cac-bai-toan-hinh-hoc-giai-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*LST. Từ số 361, tháng 7 năm 2007 chúng tôi đã bắt đầu đăng chuyên đề ôn tập theo các chủ điểm. Theo dõi đều đặn các bạn sẽ có một bộ tài liệu ôn thi bổ ích để tiến tới kì thi Quốc gia THPT. Xin giới thiệu tiếp chuyên đề số 2.*

Khi giải các bài toán hình học giải tích, nhiều học sinh đôi khi quên chú ý đến *tính chất hình học* của nó, mà những tính chất đó giúp ta đơn giản trong việc tính toán. Nhiều lúc nó còn giúp chúng ta định hướng cách giải của bài toán. Để giúp các bạn ôn thi đại học có hiệu quả, chúng tôi xin đưa ra một số thí dụ minh họa để khi gặp dạng đó các bạn dễ nhận ra.

### Thí dụ 1

*Trong không gian với hệ tọa độ Descartes $Oxyz$ cho các điểm $A(3; 0; 0)$, $B(0; 2; 0)$, $C(0; 0; 1)$. Tìm tọa độ trực tâm $H$ của tam giác $ABC$ (Đề tự ôn thi số 1, THTT số 343, tháng 1 năm 2006).*

**Lời giải.** Vì các điểm $A, B, C$ lần lượt nằm trên các trục $Ox, Oy, Oz$ nên tứ diện $OABC$ có các góc phẳng ở đỉnh $O$ đều vuông. Vậy trực tâm tam giác $ABC$ là hình chiếu vuông góc của $O$ lên mặt phẳng $(ABC)$.

Mặt phẳng $(ABC)$ có phương trình $\dfrac{x}{3} + \dfrac{y}{2} + z = 1$ hay

$$2x + 3y + 6z - 6 = 0 \qquad (1)$$

nên nó có vectơ pháp tuyến $\vec{n} = (2; 3; 6)$. Đường thẳng $(d)$ qua $O$ vuông góc với $\text{mp}(ABC)$ có PT tham số $\begin{cases} x = 2t \\ y = 3t \\ z = 6t \end{cases}$ ($t \in \mathbb{R}$). Thay vào PT (1) ta có $4t + 9t + 36t - 6 = 0 \iff t = \dfrac{6}{49}$. Thay vào PT $(d)$ ta có trực tâm tam giác $ABC$ là $H\left(\dfrac{12}{49}; \dfrac{18}{49}; \dfrac{36}{49}\right)$. $\square$

### Thí dụ 2

*Trong không gian với hệ tọa độ Descartes $Oxyz$ cho các điểm $A(1; 1; 1)$, $B(5; 1; -2)$, $C(7; 9; 1)$. Viết phương trình chính tắc các đường phân giác trong và phân giác ngoài của góc $A$ của tam giác $ABC$.*

**Lời giải.** Ta biết đường chéo của hình thoi là phân giác của góc ở đỉnh hình thoi mà nó đi qua. Vậy đường phân giác trong của góc $A$ của tam giác $ABC$ có vectơ chỉ phương là

$$\vec{u} = \frac{1}{AB}\overrightarrow{AB} + \frac{1}{AC}\overrightarrow{AC} = \left(\frac{7}{5}; \frac{4}{5}; -\frac{3}{5}\right).$$

Do đó đường phân giác trong của góc $A$ có PT $\dfrac{x - 1}{7} = \dfrac{y - 1}{4} = \dfrac{z - 1}{-3}$.

Đường phân giác ngoài của góc $A$ có vectơ chỉ phương là

$$\vec{v} = \frac{1}{AB}\overrightarrow{AB} - \frac{1}{AC}\overrightarrow{AC} = \left(\frac{1}{5}; -\frac{4}{5}; -\frac{3}{5}\right).$$

Vậy đường phân giác ngoài của góc $A$ có PT $\dfrac{x - 1}{1} = \dfrac{y - 1}{-4} = \dfrac{z - 1}{-3}$. $\square$

### Thí dụ 3

*Trong không gian với hệ tọa độ Descartes $Oxyz$ cho các vectơ $\vec{v}_1 = (2; 2; 1)$, $\vec{v}_2 = (0; 3; 4)$, $\vec{v}_3 = (1; 0; 0)$. Lập phương trình đường thẳng $(d)$ đi qua $O$ có vectơ chỉ phương $\vec{v}$ tạo với $\vec{v}_1, \vec{v}_2, \vec{v}_3$ các góc bằng nhau.*

**Lời giải.** Một hình chóp có các cạnh bên bằng nhau thì chân đường cao trùng với tâm đường tròn ngoại tiếp đáy, và khi đó các cạnh bên tạo với đường cao đó các góc bằng nhau. Nhận thấy $|5\vec{v}_1| = |3\vec{v}_2| = |15\vec{v}_3| = 15$.

Vậy ta chọn các điểm $A, B, C$ sao cho $\overrightarrow{OA} = 5\vec{v}_1$, $\overrightarrow{OB} = 3\vec{v}_2$, $\overrightarrow{OC} = 15\vec{v}_3$. Suy ra $A(10; 10; 5)$, $B(0; 9; 12)$, $C(15; 0; 0)$. Khi đó đường thẳng $(d)$ cần tìm là đường cao của hình chóp $O.ABC$ hạ từ $O$. $(d)$ có vectơ chỉ phương là $\vec{v} = [\overrightarrow{AB}; \overrightarrow{AC}] = (75; -15; 105)$. Do đó $(d)$ có PT $\dfrac{x}{5} = \dfrac{y}{-1} = \dfrac{z}{7}$. $\square$

### Thí dụ 4

*Trong mặt phẳng $Oxy$ cho đường thẳng $(d): x - y + 1 = 0$ và đường tròn $(C): x^2 + y^2 + 2x - 4y = 0$. Tìm điểm $M$ thuộc $(d)$ mà qua $M$ kẻ được đường thẳng tiếp xúc với đường tròn $(C)$ tại $A$ và $B$ sao cho $\widehat{AMB} = 60^\circ$.*

**Lời giải.** Đường tròn $(C)$ có tâm $I(-1; 2)$ và bán kính $R = \sqrt{5}$. Ta thấy $\widehat{AMB} = 60^\circ \iff \widehat{AMI} = 30^\circ \iff MI = 2R = 2\sqrt{5}$ (vì $\triangle AMI$ vuông tại $A$).

Đặt $x_M = t$ thì $M(t; t+1)$. Khi đó $IM = 2\sqrt{5} \iff (t+1)^2 + (t-1)^2 = 20 \iff t^2 = 9 \iff t = \pm 3$. Suy ra $M(3; 4)$ hay $M(-3; -2)$. $\square$

### Thí dụ 5

*Cho hypebol $(H): \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ với hai tiêu điểm là $F_1$ và $F_2$. Chứng minh rằng tiếp tuyến của $(H)$ tại điểm $M$ thuộc $(H)$ là phân giác của góc $F_1 M F_2$.*

**Lời giải.** Tiếp tuyến của $(H)$ tại điểm $M(x_0; y_0)$ thuộc $(H)$ có phương trình $\dfrac{x_0 x}{a^2} - \dfrac{y_0 y}{b^2} = 1$.

Tiếp tuyến này cắt trục $Ox$ tại $D\left(\dfrac{a^2}{x_0}; 0\right)$, mà $F_1(-c; 0); \, F_2(c; 0)$ và $MF_1 = ex_0 + a; \, MF_2 = ex_0 - a$, nên ta có

$$\frac{DF_1}{DF_2} = \frac{a + ex_0}{-a + ex_0} = \frac{MF_1}{MF_2}.$$

Suy ra $MD$ là phân giác của góc $F_1 M F_2$. $\square$

### Thí dụ 6

*Trong mặt phẳng tọa độ $Oxy$ cho hai đường tròn $(C_1): x^2 + (y - 2)^2 = 1$ và $(C_2): (x - 6)^2 + (y - 4)^2 = 4$. Tìm điểm $A$ trên $(C_1)$, điểm $B$ trên $(C_2)$ và điểm $C$ trên trục $Ox$ sao cho tổng $AC + CB$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/hhgt-td6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6 — Đối xứng đường tròn qua trục Ox">
  <figcaption>Hình vẽ Thí dụ 6</figcaption>
</figure>

**Lời giải.** $(C_1)$ là đường tròn tâm $E(0; 2)$ bán kính $1$. $(C_2)$ là đường tròn tâm $F(6; 4)$ bán kính $2$. Gọi $D$ là điểm đối xứng của $A$ qua trục $Ox$ thì $AC + CB = DC + CB$.

Gọi $(C_3)$ là đường tròn đối xứng với $(C_1)$ qua $Ox$ thì $D$ nằm trên $(C_3)$, $E'(0; -2)$ là tâm của $(C_3)$, và dễ thấy $DC + CB$ ngắn nhất khi và chỉ khi $D$ và $B$ là giao của đoạn $E'F$ với $(C_3)$ và $(C_2)$. Do $\overrightarrow{E'F} = (6; 6)$ nên đường thẳng $E'F$ có PT $\begin{cases} x = t \\ y = -2 + t. \end{cases}$

Thay vào PT $(C_3)$, chú ý $x_D > x_{E'}$, ta được $D\left(\dfrac{1}{\sqrt{2}}; -2 + \dfrac{1}{\sqrt{2}}\right) \implies A\left(\dfrac{1}{\sqrt{2}}; 2 - \dfrac{1}{\sqrt{2}}\right)$, $C(2; 0)$. Thay vào PT $(C_2)$, chú ý $x_B < x_F$, thu được $B(6 - \sqrt{2}; 4 - \sqrt{2})$.

### Bài tập

**Bài 1.** Cho parabol $(P)$ có phương trình $y^2 = 2px$, tiêu điểm $F$. $M$ là một điểm trên $(P)$. Chứng minh rằng tiếp tuyến của $(P)$ tại $M$ tạo với $MF$ và với trục $Ox$ những góc bằng nhau.

**Bài 2.** Viết phương trình đường tròn đi qua điểm $A(4; 2)$, tiếp xúc với trục $Ox$ và tiếp xúc với đường thẳng $(d)$ có phương trình $y - x = 0$.

**Bài 3.** Trong mặt phẳng $Oxy$ cho đường thẳng $(d)$ có phương trình $3x - 4y - 12 = 0$ cắt trục $Ox$ tại $A$.
a) Viết phương trình đường tròn $(C)$ đi qua gốc tọa độ $O$ và tiếp xúc với đường thẳng $(d)$ tại $A$.
b) Đường tròn $(C)$ cắt trục $Oy$ tại $B$. Tìm tọa độ điểm $C$ trên $(C)$ sao cho tam giác $ABC$ cân.
