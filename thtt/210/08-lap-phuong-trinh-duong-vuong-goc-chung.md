---
layout: thtt_article
title: "Về bài toán «Lập phương trình đường vuông góc chung của hai đường thẳng chéo nhau»"
slug: "08-lap-phuong-trinh-duong-vuong-goc-chung"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Nguyễn Mộng Hy (ĐHSP TP Hồ Chí Minh)"
issue: 210
month: 12
year: 1994
magazine_pages: "14, 16"
lang: vi
permalink: /thtt/210/08-lap-phuong-trinh-duong-vuong-goc-chung/
---

Đây là bài toán thuộc nội dung chương trình Hình học 12 CCGD. Có một số cách giải bài toán này và để minh họa chúng ta hãy lấy đề toán 63 trong bộ *«Đề thi tuyển sinh Toán»* năm 1993 của Bộ GD–ĐT làm thí dụ.

**Đề toán:** *Lập phương trình đường vuông góc chung của hai đường thẳng:*
$$(d_1)\;\frac{x - 7}{1} = \frac{y - 3}{2} = \frac{z - 9}{-1},$$
$$(d_2)\;\frac{x - 3}{-7} = \frac{y - 1}{2} = \frac{z - 1}{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-08-h1.svg' | relative_url }}" alt="Hình minh họa: Hai đường thẳng chéo nhau (d1), (d2) và đường vuông góc chung Delta">
  <figcaption>Minh họa đường vuông góc chung $\Delta$ của $(d_1)$ và $(d_2)$</figcaption>
</figure>

**Giải:** Qua phương trình chính tắc của $(d_1)$ và $(d_2)$ chúng ta biết rằng đường thẳng $(d_1)$ đi qua điểm $A(7, 3, 9)$ nhận vectơ $\vec{a} = (1, 2, -1)$ làm vectơ chỉ phương và đường thẳng $(d_2)$ đi qua điểm $B(3, 1, 1)$ nhận vectơ $\vec{b} = (-7, 2, 3)$ làm vectơ chỉ phương.

Gọi $\vec{c}$ là vectơ chỉ phương của đường vuông góc chung $\Delta$, ta có $\vec{c} \perp \vec{a}$ và $\vec{c} \perp \vec{b}$. Do đó:
$$\vec{c} = \left(\begin{vmatrix} 2 & -1 \\ 2 & 3 \end{vmatrix},\; \begin{vmatrix} -1 & 1 \\ 3 & -7 \end{vmatrix},\; \begin{vmatrix} 1 & 2 \\ -7 & 2 \end{vmatrix}\right) = (8, 4, 16).$$

Ta lấy $\vec{c}' = (2, 1, 4)$ cùng phương với $\vec{c}$ và dùng $\vec{c}'$ làm vectơ chỉ phương của đường thẳng $\Delta$ cần tìm. Ta có các cách giải sau đây:

### Cách 1

Ta lập phương trình tổng quát của mặt phẳng $(\alpha)$ đi qua điểm $A$ thuộc $(d_1)$ và nhận $(\vec{a}, \vec{c}')$ làm cặp vectơ chỉ phương. Gọi $\vec{n}_\alpha$ là pháp vectơ của mặt phẳng $\alpha$, dựa vào tọa độ của $\vec{a}$ và $\vec{c}'$ ta tính được tọa độ của $\vec{n}_\alpha$ như sau:
$$\vec{n}_\alpha = \left(\begin{vmatrix} 2 & -1 \\ 1 & 4 \end{vmatrix},\; \begin{vmatrix} -1 & 1 \\ 4 & 2 \end{vmatrix},\; \begin{vmatrix} 1 & 2 \\ 2 & 1 \end{vmatrix}\right) = (9, -6, -3).$$

Lấy $\vec{n}'_\alpha = (3, -2, -1)$ cùng phương với $\vec{n}_\alpha$, làm pháp vectơ của $(\alpha)$ ta được phương trình tổng quát của $(\alpha)$ có dạng:
$$3x - 2y - z + D = 0.$$

Vì $A(7, 3, 9) \in (\alpha)$ nên ta có $21 - 6 - 9 + D = 0 \Rightarrow D = -6$. Vậy $(\alpha)$ có phương trình tổng quát là:
$$3x - 2y - z - 6 = 0.$$

Tương tự ta lập phương trình tổng quát của mặt phẳng $(\beta)$ đi qua điểm $B$ thuộc $(d_2)$ và nhận $(\vec{b}, \vec{c}')$ làm cặp vectơ chỉ phương. Gọi $\vec{n}_\beta$ là pháp vectơ của mặt phẳng $(\beta)$ ta có:
$$\vec{n}_\beta = \left(\begin{vmatrix} 2 & 3 \\ 1 & 4 \end{vmatrix},\; \begin{vmatrix} 3 & -7 \\ 4 & 2 \end{vmatrix},\; \begin{vmatrix} -7 & 2 \\ 2 & 1 \end{vmatrix}\right) = (5, 34, -11).$$

Vì $B(3, 1, 1) \in (\beta)$ và tương tự như trên ta lập được phương trình tổng quát của mặt phẳng $(\beta)$ là:
$$5x + 34y - 11z - 38 = 0.$$

Đường vuông góc chung $\Delta$ cần tìm là giao tuyến của $(\alpha)$ và $(\beta)$ nên có phương trình tổng quát là:
$$(\Delta):\;\begin{cases} 3x - 2y - z - 6 = 0 \\ 5x + 34y - 11z - 38 = 0. \end{cases}$$

### Cách 2

Ta lập phương trình của mặt phẳng $(\alpha)$ như ở cách 1 và tìm giao điểm của $(d_2)$ với $(\alpha)$. Ta có thể chuyển phương trình đường thẳng $(d_2)$ về dạng tham số như sau:
$$\begin{cases} x = 3 - 7t \\ y = 1 + 2t \\ z = 1 + 3t. \end{cases}$$

Giao điểm của $(d_2)$ với $(\alpha)$ được xác định bởi phương trình:
$$3(3 - 7t) - 2(1 + 2t) - (1 + 3t) - 6 = 0 \iff 28t = 0 \Rightarrow t = 0.$$

Vậy giao điểm của $(d_2)$ với $(\alpha)$ chính là điểm $B(3, 1, 1) \in (d_2)$. Ta lập phương trình đường thẳng $\Delta$ cần tìm đi qua điểm $B$ và nhận $\vec{c}' = (2, 1, 4)$ làm vectơ chỉ phương. Đường thẳng $\Delta$ có phương trình chính tắc là:
$$(\Delta):\;\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 1}{4}.$$

### Cách 3

Ta lập phương trình mặt phẳng $(\beta)$ như ở cách 1 và tìm giao điểm của $(d_1)$ với $(\beta)$. Đường thẳng $(d_1)$ có phương trình tham số là:
$$\begin{cases} x = 7 + u \\ y = 3 + 2u \\ z = 9 - u. \end{cases}$$

Giao điểm của $(d_1)$ với $(\beta)$ được xác định bởi phương trình:
$$5(7 + u) + 34(3 + 2u) - 11(9 - u) - 38 = 0 \iff 84u = 0 \Rightarrow u = 0.$$

Vậy giao điểm của $(d_1)$ với $(\beta)$ chính là điểm $A(7, 3, 9) \in (d_1)$. Ta lập phương trình đường thẳng $\Delta$ cần tìm đi qua điểm $A$ và nhận $\vec{c}' = (2, 1, 4)$ làm vectơ chỉ phương:
$$(\Delta):\;\frac{x - 7}{2} = \frac{y - 3}{1} = \frac{z - 9}{4}.$$

*Chú thích:* Cách giải này cho kết quả giống như kết quả ghi trong sách *«Hướng dẫn giải đề thi tuyển sinh»* của Bộ GDĐT.

### Cách 4

Ta có phương trình của $(d_1)$ và $(d_2)$ dưới dạng tham số:
$$(d_1):\;\begin{cases} x = 7 + u \\ y = 3 + 2u \\ z = 9 - u \end{cases} \qquad (d_2):\;\begin{cases} x = 3 - 7t \\ y = 1 + 2t \\ z = 1 + 3t. \end{cases}$$

Một điểm $M$ trên đường thẳng $(d_1)$ có tọa độ là $M(7 + u, 3 + 2u, 9 - u)$. Một điểm $N$ trên đường thẳng $(d_2)$ có tọa độ là $N(3 - 7t, 1 + 2t, 1 + 3t)$. Ta có:
$$\overrightarrow{NM} = (4 + u + 7t,\; 2 + 2u - 2t,\; 8 - u - 3t).$$

Muốn $\overrightarrow{NM}$ là vectơ chỉ phương của đường vuông góc chung $\Delta$ thì ta phải có điều kiện $\overrightarrow{NM}\cdot\vec{a} = 0$ và $\overrightarrow{NM}\cdot\vec{b} = 0$ với $\vec{a}, \vec{b}$ lần lượt là các vectơ chỉ phương của $(d_1)$ và $(d_2)$.
$$\overrightarrow{NM}\cdot\vec{a} = 4 + u + 7t + 4 + 4u - 4t - 8 + u + 3t = 0 \iff 6t + 6u = 0, \tag{1}$$
$$\overrightarrow{NM}\cdot\vec{b} = -28 - 7u - 49t + 4 + 4u - 4t + 24 - 3u - 9t = 0 \iff -6u - 62t = 0. \tag{2}$$

Từ $(1)$ và $(2)$ ta suy ra $t = 0$ và $u = 0$. Vậy điểm $M$ chính là điểm $A$ và điểm $N$ chính là điểm $B$. Đường vuông góc chung $\Delta$ cần tìm là đường thẳng $AB$. Ta có $\overrightarrow{BA} = (4, 2, 8)$ là vectơ chỉ phương của $\Delta$. Ta có thể lấy vectơ $\vec{v} = (2, 1, 4)$ cùng phương với $\overrightarrow{BA}$ làm vectơ chỉ phương của $\Delta$. Do đó đường thẳng $\Delta$ có phương trình chính tắc là:
$$\frac{x - 7}{2} = \frac{y - 3}{1} = \frac{z - 9}{4} \quad \text{hoặc} \quad \frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 1}{4}.$$

**Nhận xét:**
- a) Từ các phương trình chính tắc của $\Delta$ ta có thể chuyển về dạng phương trình tham số hay phương trình tổng quát của $\Delta$.
- b) Việc lập phương trình theo cách 4 này giúp ta dễ dàng tính được độ dài đoạn vuông góc chung của $(d_1)$ và $(d_2)$ vì ta có khoảng cách giữa $(d_1)$ và $(d_2)$ bằng $|\overrightarrow{NM}|$ ($= |\overrightarrow{BA}|$).
