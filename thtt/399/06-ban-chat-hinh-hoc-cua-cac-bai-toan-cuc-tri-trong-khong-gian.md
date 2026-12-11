---
layout: thtt_article
title: "Bản chất hình học của các bài toán cực trị trong không gian"
slug: "06-ban-chat-hinh-hoc-cua-cac-bai-toan-cuc-tri-trong-khong-gian"
section: "Chuẩn bị thi vào đại học"
author: "Võ Trọng Trí (GV THPT Anh Sơn I, Nghệ An)"
issue: 399
month: "09"
year: 2010
magazine_pages: "9–11, 28"
pages: "9–11, 28"
lang: vi
permalink: /thtt/399/06-ban-chat-hinh-hoc-cua-cac-bai-toan-cuc-tri-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Như ta đã biết, có thể sử dụng công cụ giải tích để xét sự biến thiên và tìm cực trị của một số đại lượng như độ dài, khoảng cách, góc trong các bài toán tọa độ trong không gian. Mặc dù cách giải khá rõ ràng, nhưng lại phải tính toán phức tạp. Trong bài báo này chúng ta xét một số bài toán cực trị với bản chất hình học của nó, từ đó giải bài toán cụ thể bằng công cụ thuần túy hình học.

Trong bài viết này chúng tôi kí hiệu $\vec{u}_d$ là vectơ chỉ phương của đường thẳng $d$, $\vec{n}_{(\alpha)}$ là vectơ pháp tuyến của mặt phẳng $(\alpha)$ và các bài toán đều được xét trong không gian.

### 1. Bài toán cực trị về họ mặt phẳng, họ đường thẳng quay xung quanh một điểm cố định

**Bài toán 1.** *Cho hai điểm phân biệt $A$ và $B$. Tìm vị trí của mặt phẳng $(\alpha)$ chứa $B$ và cách $A$ một khoảng lớn nhất.*

**Lời giải.** *(Bạn đọc tự vẽ hình).* Gọi $H$ là hình chiếu vuông góc của $A$ trên mặt phẳng $(\alpha)$. Khi đó tam giác $ABH$ vuông tại $H$ và $d(A; (\alpha)) = AH \le AB$. Vậy khoảng cách đó lớn nhất khi $H$ trùng $B$, khi đó $(\alpha)$ là mặt phẳng đi qua $B$ và vuông góc với $AB$.

Bài toán tương tự là tìm đường thẳng qua $B$ và cách $A$ một khoảng lớn nhất. $\square$

**Thí dụ 1.** *Viết phương trình mặt phẳng đi qua điểm $B(1; 2; -1)$ và cách gốc tọa độ một khoảng lớn nhất.*

**Lời giải.** Theo Bài toán 1, mặt phẳng cần tìm có một vectơ pháp tuyến là $\overrightarrow{OB} = (1; 2; -1)$. Vậy PT mặt phẳng cần tìm là

$$1(x - 1) + 2(y - 2) - 1(z + 1) = 0 \Leftrightarrow x + 2y - z - 6 = 0. \quad \square$$

### 2. Bài toán cực trị về họ mặt phẳng quay xung quanh một đường thẳng cố định

**Bài toán 2.** *Cho điểm $A$ và đường thẳng $\Delta$ không đi qua $A$. Tìm vị trí của mặt phẳng $(\alpha)$ chứa $\Delta$ sao cho khoảng cách từ $A$ đến mặt phẳng đó là lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Khoảng cách từ A đến mặt phẳng alpha chứa Delta">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $H$ là hình chiếu vuông góc của $A$ trên $(\alpha)$, $K$ là hình chiếu vuông góc của $A$ trên đường thẳng $\Delta$ (Hình 1).

Ta thấy $d(A; (\alpha)) = AH \le AK$ (quan hệ giữa đường vuông góc và đường xiên).

Vậy $d(A; (\alpha))$ lớn nhất khi và chỉ khi $H \equiv K$, hay vị trí mặt phẳng $(\alpha)$ cần tìm là $(\alpha)$ chứa $\Delta$ và vuông góc với $AK$. $\square$

**Thí dụ 2a.** *Cho mặt phẳng $(\alpha)$ có phương trình $(m - 1)x + y + mz - 1 = 0$. Tìm $m$ để khoảng cách từ điểm $A(1; 1; 2)$ đến mặt phẳng $(\alpha)$ lớn nhất.*

**Lời giải.** Ta thấy mặt phẳng $(\alpha)$ chứa đường thẳng cố định $\Delta$ có PT $\begin{cases} x = t \\ y = 1 + t \\ z = -t \end{cases} (t \in \mathbb{R})$.

Gọi $K$ là hình chiếu vuông góc của $A$ trên đường thẳng $\Delta$ thì $K(t; 1 + t; -t)$; $\overrightarrow{AK} = (t - 1; t; -t - 2)$.

Vì $\overrightarrow{AK} \cdot \vec{u}_\Delta = 0$, nên $(t - 1)1 + t + t + 2 = 0 \Leftrightarrow t = -\dfrac{1}{3}$. Vậy $\overrightarrow{AK} = \left(-\dfrac{4}{3}; -\dfrac{1}{3}; -\dfrac{5}{3}\right)$.

Mặt phẳng cần tìm vuông góc với $AK$ nên $\dfrac{m - 1}{4} = \dfrac{1}{1} = \dfrac{m}{5} \Leftrightarrow m = 5$. $\square$

**Thí dụ 2b.** *Cho ba điểm $A(1; 1; 1)$, $B(2; 1; 0)$, $C(2; 0; 2)$. Viết phương trình mặt phẳng $(\alpha)$ đi qua hai điểm $B, C$ và cách điểm $A$ một khoảng lớn nhất.*

**Lời giải.** Theo Bài toán 2, mặt phẳng cần tìm chứa $BC$ và vuông góc với $\text{mp}(ABC)$.

Ta có $\overrightarrow{BC} = (0; -1; 2)$, $\overrightarrow{AB} = (1; 0; -1)$. Tọa độ vectơ pháp tuyến của $\text{mp}(ABC)$ là $\vec{n}_{(ABC)} = \left[\overrightarrow{BC}, \overrightarrow{AB}\right] = (1; 2; 1)$.

Suy ra $\text{mp}(\alpha)$ có một vectơ pháp tuyến là $\vec{n}_\alpha = \left[\overrightarrow{BC}, \vec{n}_{(ABC)}\right] = (-5; 2; 1)$.

Vậy PT $\text{mp}(\alpha)$ là $-5(x - 2) + 2(y - 1) + z = 0$, hay $-5x + 2y + z + 8 = 0$. $\square$

**Bài toán 3.** *Cho hai đường thẳng $\Delta_1, \Delta_2$ phân biệt và không song song với nhau. Viết phương trình mặt phẳng $(\alpha)$ chứa $\Delta_1$ và tạo với $\Delta_2$ một góc lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Mặt phẳng chứa Delta_1 tạo với Delta_2 góc lớn nhất">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Vẽ một đường thẳng bất kì $\Delta_3$ song song với $\Delta_2$ và cắt $\Delta_1$ tại $K$. Gọi $A$ là điểm cố định trên $\Delta_3$ và $H$ là hình chiếu của $A$ trên $\text{mp}(\alpha)$ (Hình 2). Ta có góc giữa $\Delta_2$ và $(\alpha)$ chính là góc $\widehat{AKH}$. Kẻ $AT \perp \Delta_1$ ($T \in \Delta_1$).

Khi đó tam giác $HKT$ vuông tại $T$, nên

$$\cos \widehat{AKH} = \frac{HK}{AK} \ge \frac{KT}{AK} \quad (\text{không đổi}).$$

Vậy góc $\widehat{AKH}$ lớn nhất khi và chỉ khi $HK = KT$, hay $H \equiv T$. Góc lớn nhất đó chính bằng góc $\widehat{AKT} = (\Delta_1, \Delta_2)$.

Khi đó mặt phẳng $(\alpha)$ cần tìm chứa $\Delta_1$ và vuông góc với mặt phẳng $(\Delta_1, \Delta_3)$ hay nó có một vectơ chỉ phương là $\left[\vec{u}_{\Delta_1}, \vec{u}_{\Delta_2}\right]$.

Do đó vectơ pháp tuyến của $\text{mp}(\alpha)$ là $\vec{n}_\alpha = \left[\vec{u}_{\Delta_1}, \left[\vec{u}_{\Delta_1}, \vec{u}_{\Delta_2}\right]\right]$. $\square$

**Thí dụ 3.** *Cho hai đường thẳng $\Delta_1: \dfrac{x}{1} = \dfrac{y - 1}{1} = \dfrac{z}{2}$; $\Delta_2: \dfrac{x - 1}{1} = \dfrac{y}{1} = \dfrac{z}{1}$. Viết phương trình mặt phẳng $(\alpha)$ chứa $\Delta_1$ và tạo với $\Delta_2$ một góc lớn nhất.*

**Lời giải.** Ta thấy hai đường thẳng trên phân biệt và không song song với nhau. Vậy theo kết quả Bài toán 3, thì do $\vec{u}_{\Delta_1} = (1; 1; 2)$, $\vec{u}_{\Delta_2} = (1; 1; 1)$, suy ra $\left[\vec{u}_{\Delta_1}, \vec{u}_{\Delta_2}\right] = (-1; 1; 0)$.

Do đó vectơ pháp tuyến của $\text{mp}(\alpha)$ là $\vec{n}_\alpha = \left[\vec{u}_{\Delta_1}, \left[\vec{u}_{\Delta_1}, \vec{u}_{\Delta_2}\right]\right] = (-2; -2; 2)$.

Vậy PT $\text{mp}(\alpha)$ là $-2x - 2(y - 1) + 2z = 0$, hay $x + y - z - 1 = 0$. $\square$

### 3. Bài toán cực trị về họ đường thẳng quay xung quanh một điểm cố định trong một mặt phẳng cố định

**Bài toán 4.** *Cho mặt phẳng $(\alpha)$ và điểm $A$ thuộc $(\alpha)$, điểm $B$ khác $A$. Tìm đường thẳng $\Delta$ nằm trong $(\alpha)$ đi qua $A$ và cách $B$ một khoảng nhỏ nhất, lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/06-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường thẳng Delta trong alpha đi qua A cách B cực trị">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $H$ là hình chiếu vuông góc của $B$ trên $\Delta$ (Hình 3). Ta thấy $d(B; \Delta) = BH \le AB$.

Vậy khoảng cách đó lớn nhất khi và chỉ khi $H \equiv A$. Khi đó $\Delta$ là đường thẳng qua $A$ và có một vectơ chỉ phương là $\vec{u}_\Delta = \left[\vec{n}_\alpha, \overrightarrow{AB}\right]$.

Gọi $T$ là hình chiếu của $B$ trên $(\alpha)$. Ta thấy $BH \ge BT$. Vậy khoảng cách $BH$ nhỏ nhất bằng $BT$ khi và chỉ khi $H \equiv T$ hay đường thẳng $\Delta$ đi qua $A$ và $T$.

Để viết PT đường thẳng $\Delta$ ta có hai cách:
- Tìm hình chiếu vuông góc $T$ của $B$ trên $(\alpha)$, từ đó viết PT đường thẳng $\Delta$ đi qua $A$ và $T$.
- Tìm tọa độ một vectơ chỉ phương của đường thẳng $\Delta$: $\vec{u}_\Delta = \left[\vec{n}_\alpha, \left[\vec{n}_\alpha, \overrightarrow{AB}\right]\right]$. $\square$

**Thí dụ 4.** *Viết phương trình đường thẳng $\Delta$ đi qua $A(1; 1; 1)$, vuông góc với đường thẳng $\Delta': \begin{cases} x = t \\ y = 1 + t \\ z = 1 + 2t \end{cases} (t \in \mathbb{R})$ và cách điểm $B(2; 0; 1)$ một khoảng lớn nhất.*

**Lời giải.** Gọi $(\alpha)$ là mặt phẳng đi qua $A$ và vuông góc với $\Delta'$. Khi đó đường thẳng $\Delta$ nằm trong mặt phẳng $(\alpha)$, đi qua $A$ và cách $B$ một khoảng lớn nhất. Theo Bài toán 4, ta có $\overrightarrow{AB} = (1; -1; 0)$, $\vec{n}_\alpha = (1; 1; 2)$, $\vec{u}_\Delta = \left[\vec{n}_\alpha, \overrightarrow{AB}\right] = (2; 2; -2)$.

Vậy PT đường thẳng $\Delta$ là $\begin{cases} x = 1 + t \\ y = 1 + t \\ z = 1 - t \end{cases} (t \in \mathbb{R})$. $\square$

**Bài toán 5.** *Cho mặt phẳng $(\alpha)$ và điểm $A$ thuộc $(\alpha)$, đường thẳng $d$ không song song hay nằm trên $(\alpha)$. Tìm đường thẳng $\Delta$ nằm trong $(\alpha)$ đi qua $A$ và tạo với đường thẳng $d$ góc bé nhất, lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/06-hinh-4.svg' | relative_url }}" alt="Hình 4 — Góc giữa Delta trong alpha và đường thẳng d">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Vẽ đường thẳng qua $A$ song song với $d$. Trên đường thẳng này lấy $B$ khác $A$ cố định. Hình chiếu vuông góc của $B$ trên $\Delta$ và $(\alpha)$ theo thứ tự là $H$ và $K$ (Hình 4).

Ta có $\widehat{(d, \Delta)} = \widehat{BAH}$; $\sin\widehat{(d, \Delta)} = \sin\widehat{BAH} = \dfrac{BH}{AB} \ge \dfrac{BK}{AB}$.

Vậy $\widehat{(d, \Delta)}$ nhỏ nhất khi và chỉ khi $H \equiv K$, hay $\Delta$ chính là đường thẳng $AK$.

Ta thấy một vectơ chỉ phương của $\Delta$ lúc đó là $\vec{u}_\Delta = \left[\vec{n}_\alpha, \left[\vec{n}_\alpha, \vec{u}_d\right]\right]$.

Còn đường thẳng $\Delta$ tạo với $d$ góc lớn nhất bằng $90^\circ$, và có vectơ chỉ phương là $\vec{u}_\Delta = \left[\vec{n}_\alpha, \vec{u}_d\right]$. $\square$

**Bài toán 6.** *Cho mặt phẳng $(\alpha)$ và điểm $A$ thuộc $(\alpha)$, đường thẳng $d$ không song song với $(\alpha)$, không nằm trên $(\alpha)$, không đi qua $A$. Tìm đường thẳng $\Delta$ nằm trong mặt phẳng $(\alpha)$ đi qua $A$ sao cho khoảng cách giữa $\Delta$ và đường thẳng $d$ là lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/06-hinh-5.svg' | relative_url }}" alt="Hình 5 — Khoảng cách lớn nhất giữa Delta và d">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Gọi $d'$ là đường thẳng qua $A$ và song song với $d$ và $B$ là giao điểm của $d$ với $\text{mp}(\alpha)$. Gọi $H$ là hình chiếu vuông góc của $B$ trên mặt phẳng $(d', \Delta)$ (Hình 5). Khoảng cách giữa $d$ và $\Delta$ bằng $BH$. Gọi $C$ là hình chiếu vuông góc của $B$ trên $d'$.

Ta thấy $BH \le BC$, nên $BH$ lớn nhất khi và chỉ khi $H \equiv C$.

Khi đó đường thẳng $\Delta$ có một vectơ chỉ phương $\vec{u}_\Delta = \left[\vec{n}_\alpha, \overrightarrow{BC}\right]$.

Có thể thay vectơ $\overrightarrow{BC}$ bằng $\overrightarrow{AT}$, trong đó $T$ là hình chiếu vuông góc của $A$ trên $d$.

### Bài tập (tiếp trang 28)

1. Cho mặt phẳng $(\alpha): x + y + z - 1 = 0$, điểm $A(1; 1; -1)$ và đường thẳng $d: \dfrac{x}{1} = \dfrac{y - 1}{2} = \dfrac{z}{1}$.
   a) Viết PT đường thẳng $\Delta$ đi qua $A$, nằm trong mặt phẳng $(\alpha)$ sao cho khoảng cách giữa $\Delta$ và $d$ lớn nhất;
   b) Viết PT đường thẳng $\Delta$ đi qua $A$, nằm trong mặt phẳng $(\alpha)$ sao cho góc giữa $\Delta$ và $d$ bé nhất;
   c) Viết PT mặt phẳng $(\beta)$ chứa đường thẳng $d$ và cách điểm $A$ một khoảng lớn nhất;
   d) Viết PT mặt phẳng $(\beta)$ chứa đường thẳng $d$ và tạo với mặt phẳng $(\alpha)$ một góc lớn nhất, nhỏ nhất.

2. Cho họ đường thẳng $\Delta_m: \begin{cases} x = 1 + t \\ y = 1 + (1 - m)t \\ z = 1 + mt \end{cases} (t \in \mathbb{R})$.
   a) Chứng minh họ đường thẳng $\Delta_m$ luôn nằm trong một mặt phẳng cố định và đi qua một điểm cố định;
   b) Tìm $m$ để khoảng cách từ gốc tọa độ đến $\Delta_m$ lớn nhất, nhỏ nhất;
   c) Tìm $m$ để $\Delta_m$ tạo với trục hoành một góc bé nhất, lớn nhất;
   d) Tìm $m$ để khoảng cách giữa $\Delta_m$ và trục $Oy$ lớn nhất.
