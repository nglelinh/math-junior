---
layout: thtt_article
title: "Sử dụng vectơ đơn vị để giải toán hình học"
slug: su-dung-vecto-don-vi-de-giai-toan-hinh-hoc
section: Diễn đàn dạy học toán
author: Phạm Đăng Long (GV ĐHKHTN, ĐHQG Hà Nội)
issue: 504
month: "06"
year: 2019
magazine_pages: "28–30, 46"
pages: [30, 31, 32, 48]
lang: vi
permalink: /thtt/504/su-dung-vecto-don-vi-de-giai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/photos/header-dien-dan.webp' | relative_url }}" alt="Tiêu đề mục Diễn đàn dạy học toán">
</figure>

Trong quá trình giải các bài toán hình học, không dùng vectơ, đôi khi ta phải vẽ thêm nhiều đường phụ hoặc phải xét nhiều trường hợp rắc rối. Trong bài báo này, chúng ta sẽ xét một số bài toán được giải ngắn gọn hơn, nhờ sử dụng vectơ đơn vị.

## I. Khái niệm cơ sở

**Vectơ đơn vị** (kí hiệu là VTĐV) của một vectơ khác $\overrightarrow{0}$ là vectơ có độ dài bằng $1$ (đvđd). Mỗi vectơ khác $\overrightarrow{0}$ chỉ có duy nhất một VTĐV.

Dễ thấy, với mỗi vectơ $\overrightarrow{v} \ne \overrightarrow{0}$ thì VTĐV $\overrightarrow{e_v}$ của nó được xác định theo công thức:
$$\overrightarrow{e_v} = \frac{1}{|\overrightarrow{v}|} \cdot \overrightarrow{v}, \quad \text{hay } \overrightarrow{v} = |\overrightarrow{v}| \cdot \overrightarrow{e_v}.$$

Trong mặt phẳng với hệ tọa độ $Oxy$, thì với $\overrightarrow{v} = (x_v, y_v)$, ta có: $\overrightarrow{e_v} = \dfrac{1}{\sqrt{x_v^2 + y_v^2}} \cdot (x_v; y_v)$.

*Thí dụ.* $\overrightarrow{v} = (3; 4)$ có vectơ đơn vị là $\overrightarrow{e_v} = \left(\dfrac{3}{5}; \dfrac{4}{5}\right)$.

Trong không gian với hệ tọa độ $Oxyz$, thì với $\overrightarrow{v} = (x_v, y_v, z_v)$, ta có:
$$\overrightarrow{e_v} = \frac{1}{\sqrt{x_v^2 + y_v^2 + z_v^2}} \cdot (x_v, y_v, z_v).$$

*Thí dụ.* $\overrightarrow{v} = (3; 4; -5)$ có vectơ đơn vị là $\overrightarrow{e_v} = \left(\dfrac{3}{5\sqrt{2}}; \dfrac{4}{5\sqrt{2}}; \dfrac{-5}{5\sqrt{2}}\right)$.

**Vectơ chỉ phương** (kí hiệu là VTCP) của một đường thẳng $d$ là một vectơ khác $\overrightarrow{0}$ có giá song song hoặc trùng với đường thẳng $d$. Mỗi đường thẳng có rất nhiều VTCP.

## II. Một số thí dụ áp dụng

**Bài toán 1.** Một tam giác $ABC$ (trong mặt phẳng hay trong không gian) được cho bởi tọa độ các đỉnh.
1. Viết phương trình tia phân giác trong của góc $\widehat{BAC}$.
2. Viết phương trình tia phân giác ngoài của góc $\widehat{BAC}$.

*Hướng dẫn.* Theo SGK Hình học 11, trong mặt phẳng với hệ tọa độ $Oxy$, ta có các phương trình các đường thẳng $(AB)$ và $(AC)$ của tam giác $ABC$ là: $(AB): ax + by + c = 0$, $(AC): a'x + b'y + c' = 0$. Sử dụng công thức viết phương trình các đường phân giác: $\dfrac{ax + by + c}{\sqrt{a^2 + b^2}} = \pm \dfrac{a'x + b'y + c'}{\sqrt{a'^2 + b'^2}}$, rồi phải xét vị trí của $B$ và $C$ để phân biệt phân giác trong/ngoài, đó là chưa nói tới yêu cầu "tia phân giác".

Còn dùng khái niệm VTĐV thì ta viết được ngay. Phương trình phân giác trong (ngoài) của góc $\widehat{BAC}$ là tia qua $A$ với VTCP là tổng (hiệu) hai VTĐV của hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{AC}$ là $\overrightarrow{AE_1} \pm \overrightarrow{AE_2}$ (hình vẽ). Ở đây đã áp dụng tính chất đường chéo của hình thoi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-22-vtdv-h1.svg' | relative_url }}" alt="Hình 1: Vectơ đơn vị xác định tia phân giác">
  <figcaption>Hình 1: Dùng tổng, hiệu hai vectơ đơn vị xác định phân giác trong và ngoài</figcaption>
</figure>

*Thí dụ 1.* Trong mặt phẳng tọa độ, cho biết $\triangle ABC$ có $A(1; 2),\; B(4; 6)$ và $C(6; -10)$.

Ta có: $\overrightarrow{AB} = (3; 4)$ và VTĐV $\overrightarrow{AE_1} = \left(\dfrac{3}{5}; \dfrac{4}{5}\right)$; $\overrightarrow{AC} = (5; -12)$ và VTĐV $\overrightarrow{AE_2} = \left(\dfrac{5}{13}; \dfrac{-12}{13}\right)$.

- VTCP đường phân giác trong của $\widehat{BAC}$ là $\overrightarrow{AE_1} + \overrightarrow{AE_2} = \left(\dfrac{3}{5}; \dfrac{4}{5}\right) + \left(\dfrac{5}{13}; \dfrac{-12}{13}\right) = \left(\dfrac{14}{65}; \dfrac{-8}{65}\right)$. Từ đó, phương trình tia phân giác trong của $\widehat{BAC}$ dạng tham số là:
$$\begin{cases} x = 1 + \dfrac{14}{65}t \\[6pt] y = 2 - \dfrac{8}{65}t \end{cases} \quad (t \ge 0).$$

- VTCP của phân giác ngoài là $\overrightarrow{AE_1} - \overrightarrow{AE_2} = \left(\dfrac{14}{65}; \dfrac{112}{65}\right)$. Phương trình tia phân giác ngoài của $\widehat{BAC}$ dạng tham số là:
$$\begin{cases} x = 1 + \dfrac{14}{65}t \\[6pt] y = 2 + \dfrac{112}{65}t \end{cases} \quad (t \ge 0).$$

Cách giải này cũng áp dụng được cho trường hợp $\triangle ABC$ trong không gian ba chiều!

*Thí dụ 2.* Trong không gian với hệ tọa độ $Oxyz$, cho $\triangle ABC$ có $A(1; 2; 3),\; B(3; 5; 8)$ và $C(4; 7; 10)$.

Ta có: $\overrightarrow{AB} = (2; 3; 5)$ có độ dài là $c = \sqrt{38}$ và VTĐV $\overrightarrow{AE_1} = \left(\dfrac{2}{c}; \dfrac{3}{c}; \dfrac{5}{c}\right)$; $\overrightarrow{AC} = (3; 5; 7)$ có độ dài là $b = \sqrt{83}$ và VTĐV $\overrightarrow{AE_2} = \left(\dfrac{3}{b}; \dfrac{5}{b}; \dfrac{7}{b}\right)$.

VTCP đường phân giác trong của $\widehat{BAC}$ là $\overrightarrow{AE_1} + \overrightarrow{AE_2} = \left(\dfrac{2b + 3c}{bc}; \dfrac{3b + 5c}{bc}; \dfrac{5b + 7c}{bc}\right)$. Từ đó, phương trình tia phân giác trong và tia phân giác ngoài của $\widehat{BAC}$ dạng tham số lần lượt là (với $b = \sqrt{83},\; c = \sqrt{38},\; t \ge 0$):
$$\begin{cases} x = 1 + \dfrac{2b + 3c}{bc}t \\[6pt] y = 2 + \dfrac{3b + 5c}{bc}t \\[6pt] z = 3 + \dfrac{5b + 7c}{bc}t \end{cases}, \qquad \begin{cases} x = 1 + \dfrac{2b - 3c}{bc}t \\[6pt] y = 2 + \dfrac{3b - 5c}{bc}t \\[6pt] z = 3 + \dfrac{5b - 7c}{bc}t \end{cases}.$$

**Bài toán 2.** Một tam giác $ABC$ (trong mặt phẳng hay không gian) được cho bởi các tọa độ các đỉnh.
1. Tìm tọa độ tâm các đường tròn nội tiếp của tam giác $ABC$.
2. Tìm tọa độ tâm các đường tròn bàng tiếp góc $\widehat{BAC}$ của tam giác $ABC$.

*Hướng dẫn.*
1. Dùng VTĐV để viết các phương trình đường phân giác trong của hai góc $\widehat{BAC}$ và góc $\widehat{CBA}$ rồi tìm giao điểm của chúng.
2. Dùng VTĐV để viết phương trình đường phân giác trong của góc $\widehat{BAC}$ và đường phân giác ngoài góc $\widehat{CBA}$ rồi tìm giao điểm của chúng.

**Bài toán 3.** Cho một tam giác $ABC$. Các điểm $A_1, B_1$ và $C_1$ chuyển động trên các cạnh $AB, BC$ và $CA$ tương ứng, sao cho độ dài của $AA_1, BB_1$ và $CC_1$ luôn bằng nhau. Tìm quỹ tích trọng tâm $G_1$ của tam giác $A_1B_1C_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-23-vtdv-bt3.svg' | relative_url }}" alt="Hình minh họa Bài toán 3">
  <figcaption>Minh họa Bài toán 3: Quỹ tích trọng tâm $G_1$</figcaption>
</figure>

*Hướng dẫn.* Gọi $\overrightarrow{AE_A},\; \overrightarrow{BE_B}$ và $\overrightarrow{CE_C}$ lần lượt là các VTĐV của các vectơ $\overrightarrow{AB},\; \overrightarrow{BC}$ và $\overrightarrow{CA}$. Gọi $G$ là trọng tâm $\triangle ABC$. Khi đó ta có:
$$\overrightarrow{GG_1} = \frac{1}{3}\left(\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1}\right) = \frac{t}{3}\left(\overrightarrow{AE_A} + \overrightarrow{BE_B} + \overrightarrow{CE_C}\right),$$
ở đây $t$ là độ dài chung của các vectơ $\overrightarrow{AA_1},\; \overrightarrow{BB_1}$ và $\overrightarrow{CC_1}$. Đặt $\overrightarrow{v} = \dfrac{1}{3}\left(\overrightarrow{AE_A} + \overrightarrow{BE_B} + \overrightarrow{CE_C}\right)$ thì $\overrightarrow{GG_1} = t \cdot \overrightarrow{v}$. Khi đó:
- Nếu $\overrightarrow{v} \ne \overrightarrow{0}$ thì quỹ tích cần tìm là đoạn thẳng $GG_2$ xuất phát từ $G$ với VTCP là $\overrightarrow{v}$, trong đó $G_2$ được xác định bởi $\overrightarrow{GG_2} = t_{\max} \cdot \overrightarrow{v}$ với $t_{\max} = \min(AB; BC; CA)$.
- Nếu $\overrightarrow{v} = \overrightarrow{0}$ thì điểm $G_1 \equiv G$, quỹ tích là tập hợp có đúng một điểm $G$. Trường hợp này xảy ra, chẳng hạn khi tam giác $ABC$ đều.

**Bài toán 4.** Cho một $n$-giác $A_1A_2 \dots A_n$. Các điểm $B_1, B_2, \dots, B_n$ chuyển động trên các cạnh $A_1A_2, A_2A_3, \dots, A_nA_1$ tương ứng sao cho $A_1B_1 = A_2B_2 = \dots = A_nB_n$. Tìm quỹ tích trọng tâm $G_1$ của đa giác $B_1B_2 \dots B_n$.

*Hướng dẫn.* Cách giải là sự khái quát từ tam giác lên đa giác, rất đơn giản!

**Bài toán 5.** Cho hai mặt phẳng giao nhau $(\alpha)$ và $(\beta)$. Viết phương trình mặt phẳng phân giác của các góc nhị diện tạo ra bởi các mặt phẳng đã cho.

*Hướng dẫn.*
- Lấy một điểm $I$ trên giao tuyến $d$ của hai mặt phẳng đã cho.
- Gọi $\overrightarrow{a}, \overrightarrow{b}$ là các vectơ pháp tuyến của $(\alpha)$ và $(\beta)$.
- Tính các VTĐV $\overrightarrow{e_a}$ và $\overrightarrow{e_b}$ của chúng.
- Ta tính được tọa độ điểm $C$ và $D$ sao cho $\overrightarrow{IC} = \overrightarrow{e_a} + \overrightarrow{e_b}$ và $\overrightarrow{ID} = \overrightarrow{e_a} - \overrightarrow{e_b}$.
- Khi đó các mặt phẳng $(d, C)$ và $(d, D)$ là các mặt phẳng cần tìm.

**Bài toán 6.** Cho một góc tam diện tạo bởi ba tia $Sa, Sb, Sc$. Viết phương trình đường thẳng $Sd$ thuộc phần trong góc tam diện sao cho với mọi điểm trên $Sd$ luôn cách đều các mặt của góc tam diện đã cho.

*Hướng dẫn.* Đường thẳng cần tìm là giao hai mặt phẳng phân giác trong của hai góc nhị diện, chẳng hạn nhị diện cạnh $Sa$ và nhị diện cạnh $Sb$. Phương trình $Sd$ là hệ hai phương trình mặt phẳng phân giác đó.

**Bài toán 7.** Trên đường thẳng $d$ cho hai điểm $A$ và $B$ không trùng nhau. Tìm điểm $M$ sao cho
$$MA \cdot \overrightarrow{MA} = 9MB \cdot \overrightarrow{MB}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-24-vtdv-bt7.svg' | relative_url }}" alt="Hình minh họa Bài toán 7">
  <figcaption>Minh họa Bài toán 7 dùng vectơ đơn vị $\overrightarrow{e}$</figcaption>
</figure>

*Hướng dẫn.* Có thể có nhiều cách giải. Nhưng sau đây là cách giải dùng VTĐV: gọi $\overrightarrow{e}$ là VTĐV của $\overrightarrow{AB}$. Khi đó ta có $\overrightarrow{MA} = MA \cdot \overrightarrow{e},\; \overrightarrow{MB} = MB \cdot \overrightarrow{e}$ (hoặc ngược dấu cùng nhau):
$$MA \cdot \overrightarrow{MA} = 9MB \cdot \overrightarrow{MB} \Leftrightarrow MA^2 \cdot \overrightarrow{e} = 9MB^2 \cdot \overrightarrow{e} \Leftrightarrow MA^2 = 9MB^2.$$
Từ đây suy ra $M$ chia $AB$ theo tỉ số $3 : 1$. Nhưng do hai vectơ $\overrightarrow{MA}$ và $\overrightarrow{MB}$ cùng chiều nên $M$ phải là điểm chia ngoài $AB$ theo tỉ số $3 : 1$.

## III. Một số bài tập

**Bài tập 1.** Cho hai nửa đường thẳng $Ax$ và $By$. Hai điểm $M$ và $N$ chuyển động trên $Ax$ và $By$ tương ứng.
a) Giả sử $\dfrac{AM}{BN} = k$ cho trước ($k > 0$). Chứng minh rằng trung điểm $I$ của đoạn thẳng $MN$ luôn chạy trên một nửa đường thẳng cố định.
b) Giả sử $Ax$ và $By$ chéo nhau, điểm $M$ và $N$ chuyển động tự do trên $Ax$ và $By$ tương ứng. Chứng minh rằng trung điểm $I$ của đoạn thẳng $MN$ luôn thuộc một góc phẳng cố định.

**Bài tập 2.** Cho khối tứ diện $ABCD$, các điểm $M, N, P, Q$ lần lượt di chuyển trên các cạnh $AB, BC, CA$ và $DA$ tương ứng. Giả sử ta luôn có $AM = BN = CP = DQ$. Tìm quỹ tích trọng tâm của hệ bốn điểm $\{M, N, P, Q\}$.

**Bài tập 3.** Trong không gian cho tam giác $\triangle ABC$ với $A(0; 0; 0),\; B(3; 4; 0)$ và $C(3; 16; 5)$.
a) Viết phương trình các đường phân giác trong, phân giác ngoài của góc $\widehat{ABC}$ của $\triangle ABC$.
b) Tìm tọa độ tâm các đường tròn nội tiếp và bàng tiếp góc $B$ của $\triangle ABC$.

**Bài tập 4.** Cho ba đường thẳng phân biệt tùy ý $a, b$ và $c$. Tìm quỹ tích trọng tâm của tam giác $ABC$ mà $A, B$ và $C$ thay đổi trên $a, b$ và $c$ tương ứng.
