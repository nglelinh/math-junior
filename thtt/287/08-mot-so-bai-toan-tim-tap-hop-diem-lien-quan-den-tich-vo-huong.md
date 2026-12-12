---
layout: thtt_article
title: "Một số bài toán tìm tập hợp điểm liên quan đến tích vô hướng"
slug: "08-mot-so-bai-toan-tim-tap-hop-diem-lien-quan-den-tich-vo-huong"
section: "Diễn đàn dạy học toán"
author: "Lê Quang Trung (GV CĐSP Bạc Liêu)"
issue: 287
month: "05"
year: 2001
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/287/08-mot-so-bai-toan-tim-tap-hop-diem-lien-quan-den-tich-vo-huong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/photos/banner-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy và học toán">
</figure>

Trong nhiều kì, tạp chí Toán học và Tuổi trẻ đã đề cập phương pháp tọa độ trong mặt phẳng để giải quyết các bài toán hình học và đại số. Trong bài viết này, tôi trao đổi tiếp với bạn đọc về việc sử dụng triệt để biểu thức tọa độ của tích vô hướng trong việc giải quyết các bài toán tìm tập hợp điểm.

Ta biết nếu $\vec{a} = (a_1, a_2)$, $\vec{b} = (b_1, b_2)$ thì $\vec{a} \cdot \vec{b} = a_1 b_1 + a_2 b_2$.

**Bài toán 1.** Cho tam giác $ABC$. Tìm tập hợp các điểm $M$ thỏa mãn mỗi điều kiện sau:
a) $\overrightarrow{AM} \cdot \overrightarrow{AB} = \overrightarrow{AC} \cdot \overrightarrow{AB} \qquad (1)$
b) $(\overrightarrow{MA} + \overrightarrow{MB})(\overrightarrow{MA} + \overrightarrow{MC}) = 0 \qquad (2)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p09-tap-hop-diem.svg' | relative_url }}" alt="Hệ tọa độ Oxy với tam giác ABC và đường thẳng (d)">
</figure>

*Giải.*
a) Lập hệ tọa độ $Oxy$: $B, C \in Ox$, $OB = OC$. Giả sử $A(a_1, a_2)$, $B(-b, 0)$, $C(b, 0)$, $M(x, y)$.

$$\begin{aligned}
(1) &\iff (x - a_1)(-b - a_1) - a_2(y - a_2) = (-b - a_1)(b - a_1) + a_2^2 \\
&\iff (b + a_1)x + a_2 y - a_1 b - b^2 = 0. \qquad (3)
\end{aligned}$$

$(3)$ là phương trình đường thẳng $(d)$ có véctơ chỉ phương $\vec{a} = (-a_2, b + a_1)$, $\overrightarrow{AB} = (-b - a_1, -a_2)$.
Dễ thấy $\vec{a} \perp \overrightarrow{AB}$ và $(d)$ đi qua $C$.
Vậy tập hợp $M$ là đường thẳng $(d)$ đi qua $C$ vuông góc với $AB$.

b) Chọn hệ tọa độ như trên:
$$\overrightarrow{MA} = (a_1 - x, a_2 - y),\quad \overrightarrow{MB} = (-b - x, -y),\quad \overrightarrow{MC} = (b - x, -y),$$
$$\overrightarrow{MA} + \overrightarrow{MB} = (a_1 - b - 2x, a_2 - 2y),\qquad \overrightarrow{MA} + \overrightarrow{MC} = (a_1 + b - 2x, a_2 - 2y).$$

$$\begin{aligned}
(2) &\iff (a_1 - b - 2x)(a_1 + b - 2x) + (a_2 - 2y)(a_2 - 2y) = 0 \\
&\iff x^2 - a_1 x + \frac{a_1^2 - b^2}{4} + \left(y - \frac{a_2}{2}\right)^2 = 0 \\
&\iff \left(x - \frac{a_1}{2}\right)^2 + \left(y - \frac{a_2}{2}\right)^2 = \frac{b^2}{4}
\end{aligned}$$
$\iff M$ thuộc đường tròn tâm $I\left(\dfrac{a_1}{2}, \dfrac{a_2}{2}\right)$, bán kính $R = \dfrac{b}{2}$.

Dễ thấy $I$ là trung điểm $EF$. Vậy tập hợp $M$ là đường tròn đường kính $EF$ ($E, F$ là trung điểm $AB, AC$ tương ứng).

**Bài toán 2.** Cho tam giác $ABC$. Tìm tập hợp những điểm $M$ sao cho $\overrightarrow{AB} \cdot \overrightarrow{AM} = \overrightarrow{AC} \cdot \overrightarrow{AM} = 0$.

*Giải.* Chọn hệ trục tọa độ như trên ta có: $\overrightarrow{AB} = (-c - a_1, -a_2)$, $\overrightarrow{AC} = (c - a_1, -a_2)$, $\overrightarrow{AM} = (x - a_1, y - a_2)$,
$$\begin{cases} \overrightarrow{AB} \cdot \overrightarrow{AM} = 0 \\ \overrightarrow{AC} \cdot \overrightarrow{AM} = 0 \end{cases} \iff \begin{cases} -(c + a_1)(x - a_1) - a_2(y - a_2) = 0 \\ (c - a_1)(x - a_1) - a_2(y - a_2) = 0 \end{cases} \iff \begin{cases} x = a_1 \\ y = a_2 \end{cases}.$$

Vậy tập hợp những điểm $M$ sao cho $\overrightarrow{AB} \cdot \overrightarrow{AM} = \overrightarrow{AC} \cdot \overrightarrow{AM} = 0$ là điểm $A$.

## Bài tập áp dụng

Sau đây là một số bài tập để các bạn thử áp dụng:

**Bài 1.** Cho tam giác $ABC$, tìm tập hợp các điểm $M$ thỏa mãn:
$$(\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC})(2\overrightarrow{MA} + \overrightarrow{MC}) = 0.$$

**Bài 2.** Giả sử $A, B, C$ cố định, $M$ thay đổi sao cho: $\overrightarrow{AB} \cdot \overrightarrow{CM} + \overrightarrow{AC} \cdot \overrightarrow{MB} = 0$. Tìm tập hợp các điểm $M$.

**Bài 3.** Cho tam giác $ABC$. Tìm tập hợp các điểm $M$ sao cho $\overrightarrow{AB} \cdot \overrightarrow{BM} = \overrightarrow{AC} \cdot \overrightarrow{CM} = 0$.

**Bài 4.** Giả sử $A, B, C$ cố định, $M$ thay đổi sao cho $\overrightarrow{AB} \cdot \overrightarrow{CM} + \overrightarrow{AC} \cdot \overrightarrow{MB} = 0$. Tìm tập hợp các điểm $M$.
