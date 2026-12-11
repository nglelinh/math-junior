---
layout: thtt_article
title: "Một số tính chất thú vị của hình vuông"
slug: "07-mot-so-tinh-chat-thu-vi-cua-hinh-vuong"
section: "Chuẩn bị thi vào Đại học"
author: "Lê Quốc Hán (GV khoa Toán, ĐH Vinh)"
issue: 338
month: "08"
year: 2005
magazine_pages: "9 & 8"
pages: "9 & 8"
lang: vi
permalink: /thtt/338/07-mot-so-tinh-chat-thu-vi-cua-hinh-vuong/
---

*Nhân đề thi vào Đại học năm 2005*

Hình vuông là một tứ giác đều, tức là một tứ giác có bốn cạnh bằng nhau và bốn góc bằng nhau (mỗi góc bằng $90^\circ$). Tuy nhiên, khi giải các bài toán liên quan đến hình vuông, người ta lại sử dụng các tính chất của hình vuông nhiều hơn các dấu hiệu đặc trưng theo định nghĩa. Các tính chất này có thể được giới thiệu trong sách giáo khoa lớp 8 dưới dạng Lí thuyết hoặc Bài tập, cũng có thể chúng được "giấu kín" trong các kiến thức quen thuộc, buộc người học phải tự tìm tòi, phát hiện.

### 1) Tính chất về hai đường chéo

Tính chất quen thuộc nhất của hình vuông liên quan đến hai đường chéo: *Trong một hình vuông, hai đường chéo bằng nhau, vuông góc với nhau và cắt nhau tại trung điểm mỗi đường.*

Dựa vào tính chất này, có thể giải dễ dàng câu III (phần 1), Đề thi vào Đại học Khối A, năm 2005:

> *"Trong mặt phẳng với hệ tọa độ vuông góc $Oxy$ cho hai đường thẳng $(d_1): x - y = 0$ và $(d_2): 2x + y - 1 = 0$. Tìm tọa độ các đỉnh hình vuông $ABCD$ biết đỉnh $A \in (d_1)$, đỉnh $C \in (d_2)$ và các đỉnh $B, D$ thuộc trục hoành."*

### 2) Tâm đối xứng của hình vuông

Tính chất thứ hai có thể ít quen thuộc hơn với một số học sinh: *Giao điểm hai đường chéo là tâm đối xứng của hình vuông và khoảng cách từ nó tới cạnh hình vuông bằng nửa cạnh hình vuông đó.*

Tính chất này giúp chúng ta giải một lớp khá rộng các bài toán liên quan đến hình vuông. Sau đây là một thí dụ.

**Thí dụ 1.** *Trong mặt phẳng với hệ tọa độ vuông góc $Oxy$ cho ba điểm $I(1, 1)$, $M(-2, 2)$ và $N(2, -2)$. Tìm tọa độ các đỉnh của hình vuông $ABCD$ sao cho $I$ là tâm hình vuông, $M$ nằm trên cạnh $AB$ và $N$ nằm trên cạnh $CD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/hinh-vuong-hinh-1.svg' | relative_url }}" alt="Hình 1 — Minh họa Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $P$ là giao điểm của $NI$ với $AB$. Vì $N$ và $P$ đối xứng nhau qua $I$ nên $P(0, 4)$. Do đó PT đường thẳng $AB$ (đi qua $M$ và $P$) là: $x - y + 4 = 0$. Kẻ $IH \perp AB$. Khi đó $HI = d(I, AB) = 2\sqrt{2}$ và $H(-1, 3)$. Vì $HA = HB = HI$, nên $A$ và $B$ nằm trên đường tròn $(\gamma)$ tâm $H$, bán kính $HI = 2\sqrt{2}$.

Vậy $A$ và $B$ là giao điểm của đường thẳng $AB: x - y + 4 = 0$ và đường tròn $(\gamma): (x + 1)^2 + (y - 3)^2 = 8$. Từ đó $A(1, 5)$, $B(-3, 1)$. Vì $C$ và $A$ đối xứng nhau qua $I$ nên $C(1, -3)$; $B$ và $D$ đối xứng nhau qua $I$ nên $D(5, 1)$ (h. 1). Nếu lấy $A(-3, 1)$ và $B(1, 5)$ thì có $C(5, 1)$ và $D(1, -3)$.

### 3) Tính chất hai đoạn nối các cạnh đối vuông góc và bằng nhau

Tính chất sau đây ít quen thuộc với nhiều học sinh: *Cho hình vuông $ABCD$ và các điểm $M, N, P, Q$ nằm trên các cạnh $AB, CD, AD$ và $BC$ theo thứ tự. Khi đó $MN = PQ$ khi và chỉ khi $MN \perp PQ$.* Chứng minh tính chất này khá đơn giản, độc giả có thể tự làm xem như một bài tập nhỏ. Thí dụ sau đây chứng tỏ tính chất trên rất "lợi hại" trong việc giải các bài toán liên quan đến hình vuông.

**Thí dụ 2.** *Trong mặt phẳng với hệ tọa độ vuông góc $Oxy$ cho các điểm $I(1, -1)$, $M(2, 3)$ và $N(5, 0)$. Tìm tọa độ các đỉnh của hình vuông $ABCD$ sao cho $I$ là tâm của hình vuông, $M$ thuộc cạnh $AB$ và $N$ thuộc cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/hinh-vuong-hinh-2.svg' | relative_url }}" alt="Hình 2 — Minh họa Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $P$ là điểm đối xứng của $M$ qua tâm $I$ thì $P(0, -5)$ là giao điểm của $MI$ với $CD$. Gọi $Q$ là điểm đối xứng của $N$ qua tâm $I$ thì $Q(-3, -2)$ là giao điểm của $NI$ với $AD$. Đường thẳng kẻ từ $N$, vuông góc với $MP$, cắt $MP$ tại $H$ và cắt $AD$ tại $R$. Khi đó $H\left(\dfrac{25}{17},\ \dfrac{15}{17}\right)$.

*(Tiếp trang 8)* Dựa vào tính chất $NR \perp MP \Rightarrow NR = MP$ và các véctơ $\overrightarrow{NH}$ và $\overrightarrow{NR}$ cùng chiều, ta tìm được $R(-3, 2)$. Do đó đường thẳng $AD$ đi qua $R$ và $Q$ có PT là: $x + 3 = 0$. Kẻ $IK \perp AD$ tính được $K(-3, -1)$ và $IK = 4$. Vì $KA = KD = KI$ nên $A$ và $D$ nằm trên đường tròn $(\gamma)$ tâm $K$, bán kính bằng $4$. Do đó tọa độ $A$ và $D$ là nghiệm của hệ:

$$\begin{cases} (x + 3)^2 + (y + 1)^2 = 16 \\ x + 3 = 0 \end{cases}$$

*(Lưu ý: bản in ghi $(x+1)^2+(y+1)^2=16$, nhưng tâm $K(-3, -1)$ nên đúng là $(x+3)^2 + (y+1)^2 = 16$, vẫn cho cùng nghiệm)* Suy ra $\begin{cases} A(-3, 3) \\ D(-3, -5). \end{cases}$ Từ đó $C(5; -5)$; $B(5, 3)$. Nếu $A(-3, -5)$ và $D(-3, 3)$ thì dẫn đến $M$ thuộc $CD$, không thỏa mãn.

### Bài tập

**BT1.** Trong mặt phẳng với hệ tọa độ vuông góc $Oxy$ tìm tọa độ các đỉnh $B, C, D$ của hình vuông $ABCD$, biết $A(-4, 5)$ và phương trình đường chéo $(BD): 7x - y + 8 = 0$.

**BT2.** Trong mặt phẳng với hệ tọa độ vuông góc $Oxy$ cho hai điểm $A(-1, -1)$, $C(3, 5)$.
a) Tìm tọa độ $B$ và $D$ sao cho $ABCD$ là hình vuông và tung độ điểm $B$ dương.
b) Tính diện tích hình vuông $ABCD$.
c) Gọi $M, N, P, Q$ là trung điểm của $BC, CD, DA$ và $AB$. Tính diện tích của tứ giác tạo bởi $AM, BN, CP$ và $DQ$.

**BT3.** Cho elip $(E): \dfrac{x^2}{8} + \dfrac{y^2}{6} = 1$. Tính độ dài mỗi cạnh của các hình vuông nội tiếp elip đó.
