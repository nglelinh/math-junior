---
layout: thtt_article
title: "Tứ diện gần đều"
slug: "08-tu-dien-gan-deu"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Nguyễn Anh Dũng (Trường PTTH Lam Sơn)"
issue: 254
month: "08"
year: 1998
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/254/08-tu-dien-gan-deu/
---

Trong chương trình hình học phổ thông, tứ diện gần đều có nhiều tính chất phong phú và lí thú. Vì vậy đã có nhiều bài tập hay khai thác cho các kì thi học sinh giỏi trong nước và quốc tế. Ta nhắc lại định nghĩa:

> Một tứ diện có các mặt là tam giác bằng nhau gọi là **tứ diện gần đều**. Hiển nhiên tứ diện gần đều đồng nhất với tứ diện có các cặp cạnh đối diện bằng nhau từng đôi một.

Sau đây là một số tính chất đặc trưng của tứ diện gần đều hay các điều kiện cần và đủ để một tứ diện gần đều là:

1. Tổng các mặt ở mỗi đỉnh tam diện bằng $180^\circ$.
2. Bốn mặt là các tam giác có diện tích bằng nhau.
3. Bốn đường cao của tứ diện bằng nhau.
4. Mỗi đường nối các trung điểm của các cặp cạnh đối diện là đường vuông góc chung của cặp cạnh đó.
5. Có hai trục đối xứng (thực chất có $3$ trục đối xứng).
6. Tâm mặt cầu nội tiếp và ngoại tiếp trùng nhau.
7. Tâm mặt cầu ngoại tiếp và trọng tâm tứ diện trùng nhau.
8. Tâm mặt cầu nội tiếp và trọng tâm tứ diện trùng nhau.
9. Tổng các côsin của các góc phẳng nhị diện chứa cùng một mặt bất kì bằng $1$.
10. Các góc phẳng nhị diện ứng với các cặp cạnh đối diện bằng nhau.

Việc chứng minh một tứ diện gần đều có các tính chất trên không có gì khó khăn. Ta chứng minh tóm tắt điều ngược lại, một tứ diện có một trong các điều kiện trên là tứ diện gần đều.

### Chứng minh các điều kiện đủ

**1.** Giả sử tứ diện $ABCD$ có tổng các mặt ở mỗi đỉnh tam diện bằng $180^\circ$. Trải các mặt $DAB, DBC, DCA$ lên mặt phẳng $ABC$ (xem hình 1) thành các tam giác $D_1 AB,\; D_2 BC,\; D_3 CA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1 — Trải các mặt tứ diện gần đều">
  <figcaption>Hình 1</figcaption>
</figure>

Vì tổng các mặt ở mỗi đỉnh tam diện bằng $180^\circ$ nên các điểm $A, B, C$ thuộc các cạnh của tam giác $D_1 D_2 D_3$ và là trung điểm của các cạnh này. Từ đó có $AB = \dfrac{1}{2}D_2 D_3 = DC,\; BC = \dfrac{1}{2}D_1 D_2 = DA,\; CA = \dfrac{1}{2}D_1 D_3 = DB$. Vậy $ABCD$ là tứ diện gần đều.

**2.** Giả sử $ABCD$ có diện tích $4$ mặt bằng nhau. Gọi $E$ là trung điểm $CD$, kẻ $CM,\; DN,\; EF$ cùng vuông góc với $AB$, thế thì $CM = DN$ (hình 2). Chiếu toàn bộ tứ diện lên một mặt phẳng $P$ vuông góc với $AB$. Gọi $O$ là ảnh chung của các điểm $A, N, F, M, B$ và $C', D', E'$ là ảnh của $C, D, E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2 — Tứ diện ABCD và hình chiếu vuông góc">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $CM, DN, EF$ cùng song song với $P$ nên tam giác $OC'D'$ cân do đó $OE' \perp C'D'$, vì cạnh $EF$ của góc $FEC$ song song với $(P)$ nên $EF \perp CD$. Nghĩa là đường vuông góc chung của $CD$ và $AB$ qua trung điểm $CD$. Nhưng do vai trò các cạnh như nhau nên $F$ cũng là trung điểm của $AB$. Vậy $EF$ là trục đối xứng của tứ diện. Từ đó có $AC = BD,\; AD = BC$. Cũng tương tự có $AB = CD$.

**3.** Tứ diện có $4$ đường cao bằng nhau thì diện tích các mặt bằng nhau.

**4.** Nếu mỗi đường nối trung điểm hai cạnh đối diện là đường vuông góc chung của chúng thì nó là một trục đối xứng nên ta có các cặp cạnh đối của tứ diện bằng nhau.

**5.** Lưu ý một trục đối xứng của tứ diện phải là đường nối trung điểm hai cạnh đối diện, đưa về trường hợp 4.

**6.** Tứ diện có tâm mặt cầu ngoại tiếp và nội tiếp trùng nhau thì các mặt cách đều tâm mặt cầu ngoại tiếp nên có bán kính đường tròn ngoại tiếp bằng nhau. Từ đó suy ra các góc của hai mặt cùng chắn một cạnh chung thì bằng nhau, do vậy tổng các mặt ở mỗi đỉnh tam diện bằng $180^\circ$.

**7.** Tứ diện có tâm mặt cầu ngoại tiếp và trọng tâm trùng nhau thì đường nối trung điểm của mỗi cặp cạnh đối là đường vuông góc chung của chúng.

**8.** Tứ diện có tâm mặt cầu nội tiếp và trọng tâm trùng nhau thì mỗi mặt phẳng qua một cạnh và trung điểm cạnh đối diện là mặt phẳng phân giác góc nhị diện tương ứng. Theo kí hiệu của hình 3 ta có $I$ cách đều hai mặt $BCD$ và $ACD$. Nhưng hai tứ diện $IACD$ và $IBCD$ có thể tích bằng nhau nên hai mặt $BCD$ và $ACD$ có diện tích bằng nhau. Tương tự ta được $4$ mặt của tứ diện có diện tích bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-08-h3.svg' | relative_url }}" alt="Hình 3 — Mặt phẳng qua một cạnh và trung điểm cạnh đối diện">
  <figcaption>Hình 3</figcaption>
</figure>

Các phần 9 và 10 đề nghị bạn đọc tự thực hiện. Lưu ý có thể sử dụng công thức diện tích của hình chiếu một hình phẳng lên một mặt phẳng.

### Bài tập ứng dụng

Để kết thúc bài viết mời các bạn giải hai bài tập sau có ứng dụng tứ diện gần đều:

1. Cho tứ diện trong đó các cặp cạnh đối diện bằng nhau từng đôi một và theo thứ tự bằng $a, b, c$ ($a < b < c$). Một mặt phẳng cắt tứ diện đã cho theo một tứ giác. Hãy tìm vị trí của mặt phẳng sao cho tứ giác thiết diện có chu vi bé nhất. Trong điều kiện trên hãy tìm quỹ tích trọng tâm của các tứ giác thiết diện. *(Đề thi HS giỏi năm 1983)*
2. Cho góc tam diện $Oxyz$ gọi $\alpha, \beta, \gamma$ *(bản gốc in $a, b, c$)* là các góc phẳng nhị diện cạnh $Ox, Oy, Oz$. Chứng minh điều kiện cần và đủ để tổng các mặt của góc tam diện bằng $180^\circ$ là:
   $$\cos a + \cos b + \cos c = 1.$$
