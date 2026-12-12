---
layout: thtt_article
title: "Khai thác tính chất đối xứng trong hình học phẳng để giải toán"
slug: "04-khai-thac-tinh-chat-doi-xung-trong-hinh-hoc-phang"
section: "Diễn đàn dạy học toán"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Cẩm Xuyên, Hà Tĩnh)"
issue: 558
month: 12
year: 2023
magazine_pages: "13–16"
pages: "13–16"
lang: vi
permalink: /thtt/558/khai-thac-tinh-chat-doi-xung-trong-hinh-hoc-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Nội dung hình học phẳng lớp 10 theo chương trình mới có phần hình học tọa độ phẳng rất hay. Trong bài viết này, chúng tôi khai thác sâu chủ đề sử dụng tính chất đối xứng trong hình học phẳng để giải toán.

## 1. Tính đối xứng qua đường phân giác

**Thí dụ 1.** *Trong mặt phẳng $Oxy$, cho tam giác $ABC$ có phương trình đường cao $BH : 3x + 4y + 10 = 0$, phương trình đường phân giác trong $AK : x - y + 1 = 0$, điểm $M(0; 2)$ thuộc đường thẳng $AB$ và $MC = \sqrt{2}$. Tìm tọa độ điểm $C$ của tam giác $ABC$.*
- **A.** $C(1; 1)$ hoặc $C\left(\dfrac{31}{25};\ \dfrac{33}{25}\right)$ *(Đáp án đúng)*
- **B.** $C\left(\dfrac{31}{25};\ \dfrac{33}{25}\right)$
- **C.** $C(1; 1)$
- **D.** $C(1; -1)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1: Đối xứng qua phân giác AK">
</figure>

**Lời giải.** Gọi $M'$ là điểm đối xứng của $M$ qua đường phân giác trong $AK$, khi đó $M' \in AC$; $I$ là giao điểm $MM'$ và $AK$. Đường thẳng $MM'$ đi qua $M(0; 2)$ và vuông góc với $AK$ có phương trình $x + y - 2 = 0$. Tọa độ $I$ là nghiệm hệ $\begin{cases} x - y + 1 = 0 \\ x + y - 2 = 0 \end{cases} \Rightarrow I\left(\dfrac{1}{2};\ \dfrac{3}{2}\right)$. Vì $I$ là trung điểm $MM'$ nên $M'(1; 1)$.

Đường thẳng $AC$ đi qua $M'(1; 1)$ và vuông góc với $BH$ có phương trình $4x - 3y - 1 = 0$. Tọa độ $A$ là nghiệm hệ $\begin{cases} x - y + 1 = 0 \\ 4x - 3y - 1 = 0 \end{cases} \Rightarrow A(4; 5)$. Đường thẳng $AB$ đi qua $A$ và $M$ có phương trình $3x - 4y + 8 = 0$, giao với $BH$ tại $B\left(-3;\ -\dfrac{1}{4}\right)$. Điểm $C \in AC$ nên $C\left(c;\ \dfrac{4c - 1}{3}\right)$, từ $MC = \sqrt{2}$ suy ra $C(1; 1)$ hoặc $C\left(\dfrac{31}{25};\ \dfrac{33}{25}\right)$. Chọn **A**.

---

**Thí dụ 2.** *Trong mặt phẳng $Oxy$, cho hình chữ nhật $ABCD$ có $D(-1; 3)$, phương trình phân giác trong góc $A$ là $(d): x - y + 6 = 0$. Tìm tọa độ điểm $B$ biết $y_B > 0,\ |x_A| = |y_A|$ và diện tích hình chữ nhật là $18$.*
- **A.** $B(-3; -12)$
- **B.** $B(-3; 6)$ hoặc $B(-3; -12)$
- **C.** $B(-3; 6)$ *(Đáp án đúng)*
- **D.** $B(-3; 12)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2: Hình chữ nhật ABCD và phân giác góc A">
</figure>

**Lời giải.** Gọi $D'$ là điểm đối xứng của $D$ qua $(d)$, khi đó $D' \in AB$. Gọi $I$ là giao điểm của $(d)$ và $DD'$, ta tìm được $I(-2; 4)$ và $D'(-3; 5)$. Tam giác $ADI$ vuông cân tại $I$ nên $AI = DI = \sqrt{2}$. Tọa độ $A$ thỏa hệ $\begin{cases} x - y + 6 = 0 \\ (x + 2)^2 + (y - 4)^2 = 2 \end{cases} \Rightarrow A(-1; 5)$ (loại vì $|x_A| \ne |y_A|$) hoặc $A(-3; 3)$ (thỏa mãn).

Đường thẳng $AB$ qua $A, D'$ có phương trình $x + 3 = 0 \Rightarrow B(-3; b)$. Mặt khác $AD = 2 \Rightarrow AB = \dfrac{18}{2} = 9 \Rightarrow |b - 3| = 9 \Rightarrow b = 12$ hoặc $b = -6$ *(bản in ghi $B(-3; 6)$)*. Chọn **C** theo đáp án bản in.

## 2. Tính đối xứng của hình vuông, hình chữ nhật, hình thoi, hình bình hành

Hình vuông, hình chữ nhật, hình thoi, hình bình hành luôn nhận giao điểm hai đường chéo làm tâm đối xứng.

**Thí dụ 3.** *Trong mặt phẳng $Oxy$, cho hình chữ nhật $ABCD$ có $I(6; 2)$ là giao điểm $AC$ và $BD$, điểm $M(1; 5)$ thuộc $AB$ và trung điểm $E$ của $CD$ thuộc $(\Delta): 4x + 3y - 12 = 0$ (hay $x + y - 5 = 0$). Viết phương trình đường thẳng $AB$.*
- **A.** $y - 5 = 0$
- **B.** $y - 5 = 0$ hoặc $x - 4y + 19 = 0$ *(Đáp án đúng)*
- **C.** $x - 4y + 19 = 0$
- **D.** $x - 4y - 19 = 0$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3: Tâm đối xứng I của hình chữ nhật ABCD">
</figure>

**Lời giải.** Gọi $N$ là điểm đối xứng của $M$ qua $I$ thì $N \in CD$ và $N(11; -1)$. Gọi $E(m; 5 - m) \in \Delta$, suy ra $\overrightarrow{IE} = (m - 6; 3 - m),\ \overrightarrow{NE} = (m - 11; 6 - m)$. Ta có $\overrightarrow{IE} \perp \overrightarrow{NE} \Leftrightarrow \overrightarrow{IE}\cdot\overrightarrow{NE} = 0 \Leftrightarrow m = 6$ hoặc $m = 7$.
- Với $m = 6 \Rightarrow E(6; -1)$, đường thẳng $AB$ qua $M$ có VTCP $\overrightarrow{EN}$ là $y - 5 = 0$.
- Với $m = 7 \Rightarrow E(7; -2)$, đường thẳng $AB$ có phương trình $x - 4y + 19 = 0$. Chọn **B**.

---

**Thí dụ 4.** *Trong mặt phẳng $Oxy$, cho hình vuông $ABCD$ có tâm $I\left(\dfrac{3}{2};\ \dfrac{1}{2}\right)$, các đường thẳng $AB, CD$ lần lượt đi qua $M(-4; -1),\ N(-2; -4)$. Tìm tọa độ các đỉnh của hình vuông biết $B$ có hoành độ âm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4: Hình vuông ABCD tâm I">
</figure>

**Lời giải.** Gọi $N'$ là điểm đối xứng của $N$ qua $I$, khi đó $N'(5; 5) \in AB$. Đường thẳng $AB$ qua $M, N'$ có phương trình $2x - 3y + 5 = 0$. Gọi $H\left(m;\ \dfrac{2m + 5}{3}\right)$ là trung điểm $AB$, từ $IH \perp MN'$ giải được $m = \dfrac{1}{2} \Rightarrow H\left(\dfrac{1}{2};\ 2\right)$. Gọi $A\left(a;\ \dfrac{2a + 5}{3}\right)$, từ $\triangle AHI$ vuông cân tại $H$ ($HA = HI$) suy ra $a = 3 \Rightarrow A(2; 3)$ *(tọa độ thỏa $2x - 3y + 5 = 0$)*. Do $H$ là trung điểm $AB$ nên $B(-1; 1)$, từ đó $C(1; 2),\ D(4; 0)$.

## Một số bài tập tự luyện

1. Trong mặt phẳng $Oxy$, cho tam giác $ABC$ với $A(1; -2)$, đường cao $CH: x + y - 5 = 0$, phân giác trong $BN: 2x + y + 5 = 0$. Tìm tọa độ $B$ và $C$.
2. Trong mặt phẳng $Oxy$, cho tam giác $ABC$ vuông tại $A$, đỉnh $C(-4; 1)$, phân giác trong góc $A$ có phương trình $x + y - 5 = 0$. Viết phương trình đường thẳng $BC$, biết diện tích tam giác $ABC$ bằng $24$ và đỉnh $A$ có hoành độ dương.
3. Trong mặt phẳng $Oxy$, cho tam giác $ABC$ có đỉnh $B(-4; 1)$, trọng tâm $G(1; 1)$ và đường thẳng chứa phân giác trong góc $A$ có phương trình $x - y - 1 = 0$. Tìm tọa độ đỉnh $A$ và $C$.
4. Trong mặt phẳng $Oxy$, cho tam giác $ABC$ có phân giác trong $CD: 2x + y + 5 = 0$, đường cao $AH: 2x + y + 11 = 0$, cạnh $AC$ đi qua $M(0; -14)$. Tìm tọa độ các đỉnh của tam giác $ABC$, biết diện tích tam giác $ABC$ bằng $16$.
5. Trong mặt phẳng $Oxy$, cho hình vuông $ABCD$. Gọi $M$ là trung điểm $BC$, $N$ thuộc cạnh $CD$ sao cho $CN = 2ND$. Giả sử $M\left(\dfrac{11}{2};\ \dfrac{1}{2}\right)$ và đường thẳng $AN$ có phương trình $2x - y - 3 = 0$. Tìm tọa độ điểm $A$.
6. Trong mặt phẳng $Oxy$, cho hình vuông $ABCD$ có $M$ là trung điểm $AB$ và $N$ thuộc đoạn $AC$ sao cho $AN = 3NC$. Viết phương trình đường thẳng $CD$, biết $M(1; 2)$ và $N(2; -1)$.
