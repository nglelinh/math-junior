---
layout: thtt_article
title: "Từ một bài toán quen thuộc"
slug: "01-tu-mot-bai-toan-quen-thuoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn"
issue: 219
month: "9"
year: 1995
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/219/01-tu-mot-bai-toan-quen-thuoc/
---

Trong việc học toán có những điều thật đơn giản, thật quen thuộc nhưng nếu chúng ta tiếp tục suy nghĩ và không ngừng suy nghĩ thì chắc chắn sẽ đem đến cho chúng ta nhiều điều thú vị.

Bài viết này xin cùng bạn đọc về với một bài toán quen thuộc.

### Bài toán

Cho hình vuông $ABCD$. Đặt một hình vuông $A'B'C'D'$ sao cho tâm hai hình vuông đó trùng nhau.

Chứng minh trung điểm của $AA'$, $BB'$, $CC'$, $DD'$ là đỉnh của một hình vuông khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-01-hinh-vuong-dong-tam.svg' | relative_url }}" alt="Hai hình vuông ABCD và A'B'C'D' đồng tâm O cùng các trung điểm M, N, P, Q">
  <figcaption>Hình vẽ minh họa bài toán hai hình vuông đồng tâm $O$</figcaption>
</figure>

Xin được nêu 3 cách giải trong số các cách giải:

#### Cách 1

Gọi $O$ là tâm chung của hai hình vuông, và $M, N, P, Q$ lần lượt là trung điểm của $BB', CC', DD', AA'$.

Ta có $\triangle BOB' = \triangle AOA'$ (c.g.c) $\Rightarrow BB' = AA'$.

Xét tương tự ta có:
$$AA' = BB' = CC' = DD' \Rightarrow OM = ON = OP = OQ.$$

Tứ giác $BB'DD'$ là hình bình hành (vì $B'D'$ và $BD$ cắt nhau tại trung điểm mỗi đường) $\Rightarrow BB' \parallel DD' \Rightarrow BMDP$ là hình bình hành $\Rightarrow O$ là trung điểm $MP$.

Tương tự trên, $O$ là trung điểm $QN$. Vậy $MNPQ$ là hình chữ nhật.

Lại có $\triangle CON = \triangle DOP$ (c.c.c) $\Rightarrow \widehat{CON} = \widehat{DOP} \Rightarrow \widehat{NOP} = 90^\circ$.

Do đó tứ giác $MNPQ$ là hình vuông.

#### Cách 2

Nối $B'C$, $C'D$, $AD'$, $A'B$. Gọi $E, F, G, H$ lần lượt là các trung điểm của các đoạn thẳng ấy. Từ đó vận dụng kiến thức đường trung bình của tam giác và tam giác bằng nhau $\Rightarrow MNPQ$ là hình vuông.

#### Cách 3

Thực hiện phép quay tâm $O$, góc quay $90^\circ$ cùng chiều kim đồng hồ thì các đoạn $AA', BB', CC', DD'$ sẽ lần lượt trùng với $BB', CC', DD', AA'$; do đó các điểm $M, N, P, Q$ lần lượt trùng với $N, P, Q, M$. Từ đó $OM = ON = OP = OQ$ và $\widehat{MON} = \widehat{NOP} = \widehat{POQ} = \widehat{QOM} = 90^\circ$. Vậy $MNPQ$ là hình vuông.

---

### Các bài toán mở rộng

Với lời giải theo cách 3, chúng ta giải được bài toán rất độc đáo — bài toán tổng quát của bài toán trên:

**Bài 1:** Cho đa giác đều $n$ cạnh $A_1 A_2 \dots A_n$ ($n \in \mathbb{N}, n > 3$), đặt một đa giác đều $n$ cạnh $A'_1 A'_2 \dots A'_n$ sao cho tâm hai đa giác đều đó trùng nhau. Gọi $A''_1, A''_2, \dots, A''_n$ lần lượt là trung điểm của $A_1 A'_1, A_2 A'_2, \dots, A_n A'_n$. Chứng minh rằng đa giác $A''_1 A''_2 \dots A''_n$ là đa giác đều.

Và chắc chắn rằng với cách giải này, nếu «đứng ở vị trí này hoặc nọ» ta sẽ có các bài toán mới khác nữa.

Nhưng với cách giải 1, 2 có tìm được điều gì lí thú không? Với cách giải chứng minh $MNPQ$ là hình bình hành không cần đến $O$ là tâm chung mà cách giải 3 «bị hạn chế», ta «nảy» ra bài toán 2 sau đây:

**Bài toán 2:** Cho hình bình hành $ABCD$. Đặt một hình bình hành $A'B'C'D'$ nằm trong hình bình hành $ABCD$. Chứng minh rằng trung điểm của $AA', BB', CC', DD'$ (theo đúng thứ tự đỉnh tương ứng) là các đỉnh của một hình bình hành.

Bây giờ đến lượt các bạn nhé. Hãy giải bài toán trên bằng cách khác và tìm các bài toán mới suy từ bài toán này. Chúc các bạn gặp nhiều điều thú vị.
