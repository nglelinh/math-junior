---
layout: thtt_article
title: "Về bài toán thiết lập phương trình đường thẳng"
slug: "05-ve-bai-toan-thiet-lap-phuong-trinh-duong-thang"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Thanh Cảnh (GV trường CĐSP Hưng Yên)"
issue: 378
month: "12"
year: 2008
magazine_pages: "5–6, 13"
pages: "5–6, 13"
lang: vi
permalink: /thtt/378/05-ve-bai-toan-thiet-lap-phuong-trinh-duong-thang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Để học sinh thấy được cách giải nhất quán của dạng toán lập phương trình đường thẳng chứa cạnh tam giác, chúng ta cần làm nổi bật yếu tố **giải tích** trong việc giải quyết bài tập **hình**. Bài viết này nhằm mục đích giúp học sinh lập phương trình đường thẳng với công việc ban đầu là xác định tọa độ các điểm (đỉnh, trọng tâm tam giác, ...). Muốn vậy, học sinh cần nắm vững một số tính chất hình học sau:

1. Cho điểm $M$ và đường thẳng $(\Delta)$. Điểm $M'$ đối xứng với điểm $M$ qua $(\Delta)$ khi và chỉ khi đoạn $MM'$ vuông góc với $(\Delta)$ tại trung điểm của nó.
2. Tam giác $ABC$ có đỉnh $A(x_0 ; y_0)$, $(\Delta)$ là đường thẳng chứa trung tuyến $BB'$. Khi đó $C(x_1 ; y_1)$ là đỉnh của tam giác khi và chỉ khi trung điểm của đoạn thẳng $AC$ nằm trên $(\Delta)$.
3. Điểm $D$ là giao điểm của tia phân giác trong (ngoài) của góc $BAC$ với đường thẳng $BC$ khi và chỉ khi $D$ chia đoạn $BC$ theo tỉ số $k = \dfrac{AB}{AC}$ đối với phân giác trong ($k = -\dfrac{AB}{AC}$ đối với phân giác ngoài). Từ công thức đó tính được tọa độ $D$ qua tọa độ các điểm $B, C$.

Khi người học đã nắm được định nghĩa, tính chất của các đường đặc biệt trong tam giác như: đường cao, trung tuyến, phân giác, trung trực bằng việc cho biết tọa độ ba điểm không thẳng hàng; tọa độ của một điểm cùng với phương trình của hai đường thẳng giao nhau; phương trình của ba đường thẳng đôi một giao nhau ta có thể tổ hợp được nhiều bài toán bằng cách gán điểm đã biết tọa độ vào vị trí đặc biệt trong tam giác. Đường thẳng đã biết phương trình sẽ là đường thẳng chứa các đường đặc biệt kể trên. Sau đây, tôi xin đơn cử một vài thí dụ cùng với hướng giải quyết để minh họa cho ý kiến của mình.

### Thí dụ 1

*Lập phương trình các cạnh của tam giác $ABC$ nếu biết đỉnh $A(2 ; 1)$, trực tâm $H(-6 ; 3)$ và trung điểm cạnh $BC$ là $D(2 ; 2)$.*

**Hướng giải.**
- Viết được phương trình đường thẳng $BC$ là $2x + y - 6 = 0$.
- Giả sử $B(x ; y)$ thì $C(4 - x ; 4 - y)$ và $\overrightarrow{AB} = (x - 2 ; y - 1)$, $\overrightarrow{CH} = (x - 10 ; y - 7)$.
- Ta xác định được $x ; y$ bằng việc giải hệ PT:
$$\begin{cases} 2x + y - 6 = 0 \\ (x - 2)(x - 10) + (y - 1)(y - 7) = 0. \end{cases} \quad \square$$

### Thí dụ 2

*Lập phương trình các cạnh của tam giác $ABC$ nếu biết $C(-4 ; 1)$; phương trình các đường trung tuyến $AA'$, đường phân giác $BB'$ của tam giác đó lần lượt là $2x - y + 3 = 0$, $x + y - 6 = 0$.*

**Hướng giải.**
- Gọi $B(x ; y)$ thì $x + y - 6 = 0$ và trung điểm của $BC$ là $A'\left(\dfrac{x - 4}{2} ; \dfrac{y + 1}{2}\right) \in (AA')$. Suy ra $2x - y - 3 = 0$. Giải hệ $\begin{cases} x + y - 6 = 0 \\ 2x - y - 3 = 0 \end{cases}$ tìm được $B(3 ; 3)$.
- Gọi $C'(x ; y)$ là điểm đối xứng của $C$ qua $BB'$ ($C' \in AB$), tính được $\overrightarrow{CC'} = (x + 4 ; y - 1)$ và trung điểm $CC'$ là $J\left(\dfrac{x - 4}{2} ; \dfrac{y + 1}{2}\right) \in (BB')$.
- Lập hệ phương trình
$$\begin{cases} x - y + 5 = 0 & (\text{do } \overrightarrow{CC'} \cdot \vec{u}_{BB'} = 0) \\ x + y - 15 = 0 & (\text{do } J \in BB'). \end{cases}$$
Tính được tọa độ $C'(5 ; 10)$ từ đó lập được PT các đường thẳng chứa các cạnh của tam giác. $\square$

### Thí dụ 3

*Lập phương trình các cạnh của tam giác $ABC$ biết $A(5 ; 2)$. Phương trình đường trung trực cạnh $BC$, đường trung tuyến $CC'$ lần lượt là $(d_1) : x + y - 6 = 0$, $(d_2) : 2x - y + 3 = 0$.*

**Hướng giải.**
- Giả sử $B(x ; y)$, $C(z ; 2z + 3)$. Lần lượt tính được trung điểm $AB$ là điểm $C'\left(\dfrac{x + 5}{2} ; \dfrac{y + 2}{2}\right) \in (d_2)$. Trung điểm $BC$ là điểm $A'\left(\dfrac{x + z}{2} ; \dfrac{y + 2z + 3}{2}\right) \in (d_1)$ và $\overrightarrow{BC} = (x - z ; y - 2z - 3)$ (cùng phương với vectơ pháp tuyến của $d_1$).
- Từ những tính chất đã nêu lập được hệ phương trình
$$\begin{cases} x + y + 3z - 9 = 0 \\ x - y + z + 3 = 0 \\ 2x - y + 14 = 0. \end{cases}$$
Bài toán được giải quyết trọn vẹn khi ta tìm được nghiệm của hệ phương trình trên. $\square$

### Thí dụ 4

*Cho tam giác $ABC$ biết các đường trung tuyến $AA'$, đường cao $CH$ lần lượt có phương trình $(d_1) : x + 2y - 7 = 0$, $(d_2) : -x + y + 2 = 0$. Điểm $M(1 ; -2)$ thuộc đường thẳng $AB$. Lập phương trình đường thẳng chứa cạnh $BC$.*

**Hướng giải.**
- Ta thiết lập được phương trình đường thẳng $(AB)$ là $x + y + 1 = 0$.
- Gọi $B(x ; -x - 1) \in (AB)$, $C(y + 2 ; y) \in (d_2)$. Tọa độ trung điểm của $BC$ là $A'\left(\dfrac{x + y + 2}{2} ; \dfrac{-x + y - 1}{2}\right) \in (d_1)$. Suy ra $-x + 3y - 14 = 0$.
- Dễ thấy bài toán có vô số nghiệm hình. $\square$

Việc hướng dẫn học sinh quy bài toán lập PT đường thẳng về việc xác định tọa độ các điểm sẽ thuận lợi hơn khi giải quyết các bài toán thuộc dạng này trong không gian ba chiều. Chẳng hạn ta xét bài toán sau đây.

### Thí dụ 5

*Trong không gian với hệ tọa độ Descartes $Oxyz$ cho tam giác $ABC$ với $C(0 ; 2 ; 3)$, phương trình hai đường cao là*
$$(d_1) : \frac{x - 2}{7} = \frac{y - 1}{-1} = \frac{z - 1}{-5}; \qquad (d_2) : \frac{x + 1}{13} = \frac{y}{16} = \frac{z - 2}{5}.$$
*Lập phương trình đường thẳng chứa cạnh $AB$.*

**Hướng giải.**
- Giả sử $A(2 + 7t ; 1 - t ; 1 - 5t)$; $B(-1 + 13s ; 16s ; 2 + 5s)$. Tính được tọa độ các vectơ $\overrightarrow{CA} = (7t + 2 ; -t - 1 ; -5t - 2)$, $\overrightarrow{CB} = (13s - 1 ; 16s - 2 ; 5s - 1)$.
- Tọa độ các vectơ chỉ phương của $(d_1), (d_2)$ theo thứ tự là $\vec{u}_1 = (7 ; -1 ; -5)$; $\vec{u}_2 = (13 ; 16 ; 5)$.
- Sử dụng tính chất hai vectơ vuông góc ($\overrightarrow{CA} \perp \vec{u}_2$, $\overrightarrow{CB} \perp \vec{u}_1$) ta tìm được tọa độ $A, B$, từ đó sẽ lập được phương trình cạnh $AB$. $\square$

## Bài tập tham khảo

1. Tam giác $ABC$ có $A(-2 ; 1)$, tâm đường tròn ngoại tiếp là $I(-1 ; 3)$ và điểm $M(5 ; 3)$ thuộc $(BC)$. Lập phương trình các cạnh tam giác nếu biết độ dài cạnh $BC = 8$.
2. Cho tam giác $ABC$, điểm $D(0 ; 5 ; 2)$ là trung điểm cạnh $BC$. Đường cao $BH$, đường phân giác trong góc $C$ lần lượt có phương trình $x - 2y + 3 = 0$; $y = 3$ (trong mặt phẳng tọa độ). Hãy lập phương trình các cạnh của tam giác đó.
3. Lập phương trình các cạnh của tam giác $ABC$ nếu biết $A(-3 ; 1 ; 1)$ và phương trình hai đường trung tuyến theo thứ tự là
$$\frac{x + 3}{2} = \frac{y - 1}{4} = \frac{z - 1}{1}; \qquad \frac{x}{3} = \frac{y - 2}{1} = \frac{z - 3}{2}.$$
4. Lập phương trình các cạnh của tam giác $ABC$ nếu biết $B(-2 ; 4 ; 1)$ và phương trình các đường cao, trung tuyến kẻ từ $A$ theo thứ tự là
$$\begin{cases} x + y - 2z - 4 = 0 \\ 2x + y - 2z - 1 = 0 \end{cases}; \qquad \frac{x}{3} = \frac{y - 2}{1} = \frac{z - 3}{2}.$$
5. Tam giác $ABC$ có $M(3 ; 2 ; 0)$ nằm trên đường thẳng $BC$. Phương trình tia phân giác góc $B$, đường trung trực cạnh $BC$ lần lượt là
$$\frac{x - 2}{2} = \frac{y - 1}{-3} = \frac{z - 1}{2}; \qquad \frac{x - 1}{3} = \frac{y}{-2} = \frac{z - 2}{1}.$$
Lập phương trình đường thẳng chứa cạnh $AB$.
