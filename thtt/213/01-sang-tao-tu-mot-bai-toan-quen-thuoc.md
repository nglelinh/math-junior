---
layout: thtt_article
title: "Sáng tạo từ một bài toán quen thuộc"
slug: "01-sang-tao-tu-mot-bai-toan-quen-thuoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP Hồ Chí Minh)"
issue: 213
month: "3"
year: 1995
magazine_pages: "1, 12"
pages: "1, 12"
lang: vi
permalink: /thtt/213/01-sang-tao-tu-mot-bai-toan-quen-thuoc/
---

Trong việc học toán có những điều thật đơn giản, thật quen thuộc nhưng nếu chúng ta tiếp tục suy nghĩ thì chắc chắn chúng sẽ đem đến cho chúng ta nhiều điều không đơn giản.

Xin được cùng bạn đọc đi từ một bài toán rất quen thuộc sau:

> **Bài toán (*):** Cho hình vuông $ABCD$. Đặt một hình vuông $A'B'C'D'$ bên trong hình vuông $ABCD$ sao cho hai tâm hình vuông đó trùng nhau.
>
> Chứng minh rằng trung điểm của $AA'$, $BB'$, $CC'$, $DD'$ là đỉnh của một hình vuông khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/figures/fig-01-sang-tao-hinh-vuong.svg' | relative_url }}" alt="Hình vuông ABCD và A'B'C'D' đồng tâm O với trung điểm M, N, P, Q">
  <figcaption>Hình vuông $ABCD$ và $A'B'C'D'$ đồng tâm $O$; $M, N, P, Q$ lần lượt là trung điểm của $BB', CC', DD', AA'$.</figcaption>
</figure>

Xin được nêu 3 cách giải trong số các cách giải.

### Cách 1

Ta có $\triangle BOB' = \triangle AOA'$ (c.g.c) $\Rightarrow BB' = AA'$.

Tương tự ta có $AA' = BB' = CC' = DD'$. Suy ra $OM = ON = OP = OQ$.

$BB'DD'$ là hình bình hành, do đó $BB' \parallel DD'$. Suy ra $BMDP$ là hình bình hành nên $O$ là trung điểm của $MP$. Tương tự $O$ là trung điểm của $QN$. Vậy $MNPQ$ là hình chữ nhật.

Lại có $\triangle CON = \triangle DOP$ (c.c.c) $\Rightarrow \widehat{CON} = \widehat{DON} \Rightarrow \widehat{NOP} = 90^\circ$. Do đó $MNPQ$ là hình vuông.

### Cách 2

Thực hiện phép quay tâm $O$, góc quay $90^\circ$, cùng chiều kim đồng hồ thì các đoạn thẳng $AA'$, $BB'$, $CC'$, $DD'$ sẽ lần lượt trùng với nhau.

Từ đó $OM = ON = OP = OQ$ và $\widehat{MON} = \widehat{NOP} = \widehat{POQ} = \widehat{QOM} = 90^\circ$. Vậy $MNPQ$ là hình vuông.

### Cách 3

Nối $B'C$, $C'D$, $D'A$, $B'A$. Gọi $E, F, G, H$ lần lượt là trung điểm các đoạn thẳng đó *(đề nghị các bạn tự vẽ hình)*. Ta có:

$$\triangle MHQ = \triangle NFP \text{ (c.g.c)} \Rightarrow MQ = NP,$$

$$\triangle MEN = \triangle NFP \text{ (c.g.c)} \Rightarrow MN = NP,$$

$$\triangle MHQ = \triangle PGQ \text{ (c.g.c)} \Rightarrow MQ = PQ.$$

Suy ra $MN = NP = PQ = MQ$, nên $MNPQ$ là hình thoi.

Mặt khác $\widehat{HME} = \widehat{ABC}$ (góc có cạnh tương ứng song song), mà $\widehat{ABC} = 90^\circ$ (giả thiết), suy ra $\widehat{HME} = 90^\circ$ và $\widehat{QMN} = 90^\circ$. Vậy $MNPQ$ là hình vuông.

---

### Mở rộng và sáng tạo các bài toán mới

Dễ thấy rằng nếu cho

$$\frac{AA'}{AQ} = \frac{BB'}{BM} = \frac{CC'}{CN} = \frac{DD'}{DP} = m \quad (m > 0)$$

và áp dụng định lí Talet, ta có bài toán sau đây, bài toán tổng quát hơn bài toán (*):

**Bài toán 1:** Cho hình vuông $ABCD$. Đặt một hình vuông $A'B'C'D'$ bên trong hình vuông $ABCD$ sao cho hai tâm hình vuông đó trùng nhau. Gọi $M, N, P, Q$ là các điểm sao cho

$$\frac{BB'}{BM} = \frac{CC'}{CN} = \frac{DD'}{DP} = \frac{AA'}{AQ} = m \quad (m > 0).$$

Chứng minh rằng $MNPQ$ là hình vuông. *(Với $m = 2$, ta có bài toán (*).)*

Mặt khác, khai thác cách giải 2 giúp ta tìm đến bài toán tổng quát sang hướng khác như sau:

**Bài toán 2:** Cho đa giác đều $A_1 A_2 \dots A_n$, đặt bên trong đa giác này một đa giác đều $A'_1 A'_2 \dots A'_n$ sao cho hai tâm đa giác đều đó trùng nhau. Gọi $A''_1, A''_2, \dots, A''_n$ là các điểm nằm trên các đoạn thẳng $A_1 A'_1, A_2 A'_2, \dots, A_n A'_n$ sao cho

$$\frac{A_1 A'_1}{A_1 A''_1} = \frac{A_2 A'_2}{A_2 A''_2} = \dots = \frac{A_n A'_n}{A_n A''_n} = m \quad (m > 0).$$

Chứng minh rằng $A''_1 A''_2 \dots A''_n$ là đa giác đều. *(Với $m = 2$, $n = 4$ là bài toán (*).)*

Chắc rằng với cách giải 1, 2 nếu "đứng ở vị trí này hoặc nọ" ta còn có thể tìm thêm các bài toán mới nữa. Nhưng với cách giải 3 có tìm được điều gì lí thú không? Với cách giải 3, khi chứng minh $MNPQ$ là hình bình hành ta không cần đến tâm $O$ chung mà các cách giải 1, 2 phải sử dụng. Ta tìm được bài toán sau:

**Bài toán 3:** Cho hình bình hành $ABCD$. Đặt một hình bình hành $A'B'C'D'$ sao cho các đỉnh $A', B', C', D'$ nằm trong hình bình hành $ABCD$. Chứng minh rằng trung điểm của $AA', BB', CC', DD'$ là các đỉnh của một hình bình hành.

Cũng khai thác như trên từ bài toán 3 ta lại "xuất hiện" bài toán 4 sau:

**Bài toán 4:** Cho hình bình hành $ABCD$. Đặt một hình bình hành $A'B'C'D'$ sao cho các đỉnh $A', B', C', D'$ nằm trong hình bình hành $ABCD$. Gọi $M, N, P, Q$ lần lượt là các điểm nằm trên các đoạn thẳng $AA', BB', CC', DD'$ sao cho

$$\frac{AA'}{AM} = \frac{BB'}{BN} = \frac{CC'}{CP} = \frac{DD'}{DQ} = m \quad (m > 0).$$

Chứng minh rằng $MNPQ$ là hình bình hành. *(Với $m = 2$ là bài toán 3.)*

Và... liệu ta có 2 bài toán sau không?

**Bài toán 5:** Trên mặt phẳng cho hai hình bình hành $ABCD$ và $A'B'C'D'$. Gọi $M, N, P, Q$ là những điểm nằm trên các đoạn thẳng $AA', BB', CC', DD'$ sao cho

$$\frac{AA'}{AM} = \frac{BB'}{BN} = \frac{CC'}{CP} = \frac{DD'}{DQ} = m \quad (m > 0).$$

Chứng minh rằng $MNPQ$ là hình bình hành.

**Bài toán 6:** Cho hai mặt phẳng $(P)$ và $(Q)$ song song với nhau. Trên $(P)$ cho hình bình hành $ABCD$, trên $(Q)$ cho hình bình hành $A'B'C'D'$. Gọi $M, N, P, Q$ là những điểm nằm trên các đoạn thẳng $AA', BB', CC', DD'$ sao cho

$$\frac{AA'}{AM} = \frac{BB'}{BN} = \frac{CC'}{CP} = \frac{DD'}{DQ} = m \quad (m > 0).$$

Chứng minh rằng $MNPQ$ là hình bình hành.

Từ bài toán (*) có lẽ còn nhiều bài toán mới độc đáo và thú vị nữa. Mời các bạn tiếp tục!
