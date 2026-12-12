---
layout: thtt_article
title: "Một số bài toán cực trị hình học trong không gian"
slug: "05-mot-so-bai-toan-cuc-tri-hinh-hoc-trong-khong-gian"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Thị Thu Hương (GV THPT chuyên Hưng Yên)"
issue: 366
month: "12"
year: 2007
magazine_pages: "6–7, 15"
pages: "6–7, 15"
lang: vi
permalink: /thtt/366/05-mot-so-bai-toan-cuc-tri-hinh-hoc-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

Học sinh THPT thường lúng túng khi gặp các bài toán cực trị, nhất là cực trị hình học. Bài viết sau đây sẽ góp phần giúp các bạn tự tin hơn khi gặp các dạng toán này trong các kì thi tuyển sinh vào Đại học và Cao đẳng.

Các bài toán tổng quát được xét trong không gian với hệ trục tọa độ Descartes vuông góc $Oxyz$. Ở phần áp dụng, ngoài thí dụ 1, thí dụ 2 được giải chi tiết, các thí dụ khác chúng tôi chỉ hướng dẫn giải hoặc đưa ra kết quả để bạn đọc tự giải.

### Bài toán 1

*Trong không gian với hệ tọa độ Descartes vuông góc $Oxyz$ cho mặt phẳng $(\alpha)$ có phương trình (PT) $Ax + By + Cz + D = 0$ và hai điểm $M(x_1; y_1; z_1)$, $N(x_2; y_2; z_2)$ không thuộc $(\alpha)$. Tìm điểm $I$ trên mặt phẳng $(\alpha)$ sao cho:*

a) $IM + IN$ là nhỏ nhất;

b) $|IM - IN|$ là lớn nhất.

**Cách giải.** a) Trước hết ta xác định vị trí tương đối giữa $M$ và $N$ so với mặt phẳng $(\alpha)$ bằng cách xét

$$T = (Ax_1 + By_1 + Cz_1 + D)(Ax_2 + By_2 + Cz_2 + D).$$

- Nếu $T > 0$ thì $M, N$ cùng phía đối với $\text{mp}(\alpha)$. Khi $M, N$ cùng phía với nhau đối với $\text{mp}(\alpha)$ ta làm như sau: Xác định điểm $M'$ đối xứng với $M$ qua $\text{mp}(\alpha)$, lúc đó $IM = IM'$. Ta có $IM + IN = IM' + IN \ge M'N$. Đẳng thức xảy ra khi và chỉ khi $I, M', N$ thẳng hàng. Do đó điểm $I$ thỏa mãn a) là giao điểm của $M'N$ và $\text{mp}(\alpha)$.
- Nếu $T < 0$ thì $M, N$ khác phía đối với $\text{mp}(\alpha)$. Khi đó điểm $I$ cần tìm chính là giao điểm của đường thẳng $MN$ với $\text{mp}(\alpha)$.

b)
- Nếu $M$ và $N$ nằm về cùng một phía đối với $\text{mp}(\alpha)$ và $MN \not\parallel \text{mp}(\alpha)$ thì có $|IM - IN| \le MN$. Đẳng thức xảy ra khi và chỉ khi $I, M, N$ thẳng hàng. Điểm $I$ cần tìm là giao của $MN$ với $\text{mp}(\alpha)$. Còn nếu $MN \parallel \text{mp}(\alpha)$ thì không xác định được điểm $I$.
- Nếu $M$ và $N$ khác phía đối với $\text{mp}(\alpha)$ thì lấy điểm $M'$ đối xứng với $M$ qua $\text{mp}(\alpha)$. Khi đó $|IM - IN| = |IM' - IN| \le M'N$. Đẳng thức xảy ra khi và chỉ khi $I, M', N$ thẳng hàng. Điểm $I$ cần tìm là giao của $M'N$ với $\text{mp}(\alpha)$. $\square$

### Thí dụ 1

*Trong không gian với hệ tọa độ Descartes $Oxyz$ cho hai điểm $M(1; 2; 3)$ và $N(4; 4; 5)$. Tìm điểm $I$ thuộc mặt phẳng $(xOy)$ sao cho $IM + IN$ nhỏ nhất.*

**Lời giải.** PT mặt phẳng $(xOy)$ là $z = 0$ ($A = B = D = 0, C = 1$). Ta có $T = 3 \cdot 5 > 0$, do đó $M, N$ nằm về cùng một phía đối với mặt phẳng $(xOy)$. Ta xác định $I$ như sau:

Gọi $M'$ là điểm đối xứng với $M$ qua $\text{mp}(xOy)$. Đường thẳng $(d)$ qua $M$ vuông góc với $\text{mp}(xOy)$ có vectơ chỉ phương $\vec{u} = (0; 0; 1)$ nên PT tham số có dạng

$$\begin{cases} x = 1 \\ y = 2 \\ z = 3 + t \end{cases} \quad (t \in \mathbb{R}).$$

Giả sử $H = d \cap \text{mp}(xOy)$ thì $H(1; 2; 3 + t)$. Lúc đó $3 + t = 0$, suy ra $H(1; 2; 0)$. Do đó $M'(1; 2; -3) \Rightarrow \overrightarrow{M'N} = (3; 2; 8)$. Ta có $IM + IN = IM' + IN \ge M'N$. Đẳng thức xảy ra khi và chỉ khi $I = M'N \cap \text{mp}(xOy)$.

PT của $M'N$: $\dfrac{x - 1}{3} = \dfrac{y - 2}{2} = \dfrac{z + 3}{8}$. Điểm $I(1 + 3m; 2 + 2m; -3 + 8m)$ cần tìm thuộc $M'N$ và $\text{mp}(xOy)$ nên $-3 + 8m = 0$.

Vậy $I\left(\dfrac{17}{8};\, \dfrac{11}{4};\, 0\right)$. $\square$

### Thí dụ 2

*Trong không gian với hệ tọa độ Descartes vuông góc $Oxyz$, cho mặt phẳng $(\alpha)$ có PT $2x - y + z + 1 = 0$ và hai điểm $M(3; 1; 0)$, $N(-9; 4; 9)$. Tìm điểm $I$ trên $\text{mp}(\alpha)$ sao cho $|IM - IN|$ đạt giá trị lớn nhất.*

**Lời giải.** Ta có $T = 6 \cdot (-12) < 0$ nên $M, N$ nằm về hai phía của $\text{mp}(\alpha)$. Gọi $R$ là điểm đối xứng của $M$ qua $\text{mp}(\alpha)$, khi đó đường thẳng $MR$ qua $M(3; 1; 0)$ vuông góc với $\text{mp}(\alpha)$ có PT

$$\frac{x - 3}{2} = \frac{y - 1}{-1} = \frac{z}{1}.$$

Gọi $H = MR \cap \text{mp}(\alpha)$, suy ra $H(3 + 2t; 1 - t; t) \in MR$. Vì $H \in \text{mp}(\alpha)$ nên $H(1; 2; -1)$, suy ra $R(-1; 3; -2)$.

Ta có $|IM - IN| = |IR - IN| \le RN$. Đẳng thức xảy ra khi và chỉ khi $I, N, R$ thẳng hàng. Lại có $\overrightarrow{RN} = (-8; 1; 11)$, do đó $RN$ có PT tham số

$$\begin{cases} x = -1 - 8t \\ y = 3 + t \\ z = -2 + 11t \end{cases} \quad (t \in \mathbb{R}).$$

Điểm $I$ cần tìm là giao của $RN$ với $\text{mp}(\alpha)$. $I(-1 - 8t; 3 + t; -2 + 11t) \in \text{mp}(\alpha)$ suy ra $I(7; 2; -13)$. $\square$

### Bài toán 2

*Trong không gian với hệ trục tọa độ Descartes $Oxyz$ cho đường thẳng $d$ và các điểm $M(x_1; y_1; z_1)$ và $N(x_2; y_2; z_2)$ không thuộc $d$. Tìm điểm $I$ trên đường thẳng $d$ sao cho $IM + IN$ bé nhất.*

**Cách giải.**

- **Trường hợp 1.** $M, N$ và $d$ nằm trong một mặt phẳng. Khi đó ta thực hiện bài toán trong mặt phẳng: Nếu đoạn $MN$ cắt $d$ thì giao điểm đó chính là điểm $I$ cần tìm. Nếu đoạn $MN$ không cắt $d$ thì lấy $M'$ đối xứng với $M$ qua $d$, khi đó $IM = IM'$. Ta có $IM + IN = IM' + IN \ge M'N$. Đẳng thức xảy ra khi và chỉ khi $I, M', N$ thẳng hàng, khi đó $IM + IN$ bé nhất. Từ đó $I$ là giao điểm của $M'N$ và $d$, suy ra tọa độ điểm $I$.

- **Trường hợp 2.** $MN$ và $d$ chéo nhau. Có hai khả năng:

  \*) Nếu $MN \perp d$ (Hình 1) thì ta làm như sau: Gọi $(P)$ là mặt phẳng qua $MN$ vuông góc với $d$ tại $J$, khi đó $MJ \perp d$, $NJ \perp d$ và $MJ + NJ = k$ (không đổi). Với mọi $I \in d$: $IM \ge JM$; $IN \ge JN \Rightarrow IM + IN \ge JM + JN$. Đẳng thức xảy ra khi và chỉ khi $I \equiv J$, từ đó tìm được tọa độ điểm $I$, giao của $(P)$ và $d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/cuc-tri-khong-gian-h1.svg' | relative_url }}" alt="Hình 1 — Trường hợp MN vuông góc d">
  <figcaption>Hình 1</figcaption>
</figure>

  \*) Nếu $MN$ không vuông góc với $d$ ta chuyển bài toán về mặt phẳng để giải như sau (Hình 2):
  - Xác định hình chiếu vuông góc $H$ của $N$ xuống $d$.
  - Gọi $(R)$ là mặt phẳng $(N; d)$; $(P)$ là mặt phẳng qua $H$ vuông góc $d$; $(Q)$ là mặt phẳng chứa $d$ và điểm $M$; $\Delta = (P) \cap (Q) \Rightarrow \Delta \perp d$ tại $H$. Trên $\Delta$ lấy $K$ sao cho $KH = NH$ và $K, M$ nằm về hai phía so với mặt phẳng $(R)$. Khi đó với mọi $J \in d$ thì $\triangle NJH = \triangle KJH \Rightarrow JK = JN \Rightarrow JM + JN = JM + JK \ge MK$. Đẳng thức xảy ra khi $J, M, K$ thẳng hàng, từ đó tìm được tọa độ điểm $I \equiv J$ giao của $MK$ và $d$ là điểm cần tìm. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/cuc-tri-khong-gian-h2.svg' | relative_url }}" alt="Hình 2 — Trường hợp MN không vuông góc d">
  <figcaption>Hình 2</figcaption>
</figure>

### Thí dụ 3

*Trong không gian với hệ tọa độ Descartes vuông góc $Oxyz$, cho $M(1; 2; -1)$, $N(7; -2; 3)$ và đường thẳng $d$ có PT $\dfrac{x + 1}{3} = \dfrac{y - 2}{-2} = \dfrac{z - 2}{2}$. Tìm điểm $I$ thuộc $d$ sao cho $IM + IN$ nhỏ nhất.*

**Hướng dẫn.** Đường thẳng $d$ có vectơ chỉ phương $\vec{u} = (3; -2; 2)$; $\overrightarrow{MN} = (6; -4; 4) \Rightarrow \overrightarrow{MN} = 2\vec{u}$; $M \notin d$ nên $MN \parallel d$, do đó trên mặt phẳng $(d, MN)$ gọi $M'$ là điểm đối xứng của $M$ thì mặt phẳng $(\alpha)$ qua $M(1; 2; -1)$ với vectơ pháp tuyến $(3; -2; 2)$ có phương trình:

$$3x - 2y + 2z + 3 = 0.$$

Gọi $H = d \cap (\alpha) \Rightarrow H(-1; 2; 2) \Rightarrow M'(-3; 2; 5)$. $I = d \cap M'N \Rightarrow HI \parallel MN \Rightarrow I$ là trung điểm hình chiếu của $MN$, từ đó tìm được $I(2; 0; 4)$ là điểm cần tìm. $\square$

### Thí dụ 4

*Trong không gian với hệ tọa độ Descartes vuông góc $Oxyz$, cho $M(3; 1; 1)$, $N(4; 3; 4)$ và đường thẳng $d$ có PT $\dfrac{x - 7}{1} = \dfrac{y - 3}{-2} = \dfrac{z - 9}{1}$. Tìm $I$ thuộc $d$ sao cho $IM + IN$ nhỏ nhất.*

**Hướng dẫn.** Ta có $\overrightarrow{MN} = (1; 2; 3)$; $d$ có vectơ chỉ phương $\vec{u} = (1; -2; 1)$ nên $\overrightarrow{MN} \cdot \vec{u} = 1 \cdot 1 + 2 \cdot (-2) + 3 \cdot 1 = 0$, suy ra $MN \perp d$. Mặt phẳng $(P)$ qua $MN$ vuông góc với $d$ tại $I$ có PT $x - 2y + z - 2 = 0$. Điểm $I = (P) \cap d$ nên $I\left(\dfrac{17}{3};\, \dfrac{17}{3};\, \dfrac{23}{3}\right)$. $\square$

### Bài tập tương tự

Cuối cùng mời các bạn giải một số bài toán tương tự trên hệ trục tọa độ $Oxyz$:

1) Cho mặt phẳng $(\alpha)$ có PT $2x - y + z + 1 = 0$ và hai điểm $M(3; 1; 0)$, $N(-9; 4; 9)$.
   a) Tìm điểm $I$ thuộc mặt phẳng $(\alpha)$ sao cho $|\overrightarrow{IM} + \overrightarrow{IN}|$ đạt giá trị nhỏ nhất.
   b) Tìm điểm $I'$ thuộc mặt phẳng $(\alpha)$ sao cho $|I'M - I'N|$ đạt giá trị lớn nhất.

2) Cho $M(1; 1; 0)$, $N(3; -1; 4)$ và đường thẳng $d$ có PT $\dfrac{x + 1}{1} = \dfrac{y - 1}{-1} = \dfrac{z + 2}{2}$. Tìm điểm $I$ trên $d$ sao cho $IM + IN$ bé nhất.

3) Cho $M(-1; 3; -2)$, $N(-9; 4; 9)$ và mặt phẳng $(P)$ có PT $2x - y + z + 1 = 0$. Tìm điểm $I$ trên mặt phẳng $(P)$ sao cho $IM + IN$ bé nhất.
