---
layout: thtt_article
title: "Nguyên tắc cực hạn trong hình học"
slug: "01-nguyen-tac-cuc-han-trong-hinh-hoc"
section: "Dành cho các bạn phổ thông cơ sở"
author: "Nguyễn Văn Vĩnh"
issue: 199
month: "1"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/199/01-nguyen-tac-cuc-han-trong-hinh-hoc/
---

Trong quá trình tìm kiếm lời giải nhiều bài toán hình học, sẽ rất có lợi nếu chúng ta xem xét phần tử biên, phần tử giới hạn nào đó, tức là phần tử mà tại đó mỗi đại lượng hình học có thể nhận giá trị lớn nhất hoặc giá trị nhỏ nhất, chẳng hạn như cạnh lớn nhất, cạnh nhỏ nhất của một tam giác; góc lớn nhất hoặc góc nhỏ nhất của một đa giác v.v...

Những tính chất của phần tử biên, phần tử giới hạn nhiều khi giúp chúng ta tìm được lời giải thu gọn của bài toán.

Phương pháp tiếp cận như vậy tới lời giải bài toán được gọi là *nguyên tắc cực hạn*.

### Ví dụ 1

Một nước có $80$ sân bay mà khoảng cách giữa hai sân bay nào cũng khác nhau. Mỗi máy bay cất cánh từ một sân bay và bay đến sân bay nào gần nhất. Chứng minh rằng trên bất kì sân bay nào cũng không thể có quá $5$ máy bay bay đến.

*(Đề thi chọn học sinh giỏi toán lớp 9 năm học 1992 – 1993, Bảng A).*

**Giải.** Từ giả thiết suy ra nếu các máy bay bay từ các sân bay $M$ và $N$ đến sân bay $O$ thì khoảng cách $MN$ là lớn nhất trong các cạnh của tam giác $MON$, do đó $\widehat{MON} > 60^\circ$. Giả sử rằng các máy bay bay từ các sân bay $M_1, M_2, \ldots, M_n$ tới sân bay $O$ thì một trong các góc $\widehat{M_i O M_j}$ không lớn hơn $\dfrac{360^\circ}{n}$ ($i, j, n = 1, 2, \ldots, 80$) vì tổng các góc đã cho bằng $360^\circ$. Vậy
$$\frac{360^\circ}{n} > 60^\circ, \quad \text{hay } n < 6.$$

### Ví dụ 2

Trong tam giác $ABC$ có ba góc nhọn, lấy một điểm $P$ bất kì. Chứng minh rằng khoảng cách lớn nhất trong các khoảng cách từ điểm $P$ đến các đỉnh $A, B, C$ của tam giác không nhỏ hơn $2$ lần khoảng cách bé nhất trong các khoảng cách từ điểm $P$ đến các cạnh của tam giác đó.

*(Đề thi chọn học sinh giỏi toán lớp 9 năm học 1992 – 1993, Bảng B).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-01-cuc-han-vd2.svg' | relative_url }}" alt="Tam giác nhọn ABC, điểm P và các chân đường vuông góc A1, B1, C1">
  <figcaption>Minh họa Ví dụ 2</figcaption>
</figure>

**Giải.** Dựng $PA_1, PB_1, PC_1$ tương ứng vuông góc với cạnh $BC, CA$ và $AB$. Vì tam giác $ABC$ có ba góc nhọn nên các điểm $A_1, B_1, C_1$ tương ứng nằm trong đoạn $BC, CA$ và $AB$. Nối $PA, PB, PC$ ta có:
$$\widehat{APC_1} + \widehat{C_1PB} + \widehat{BPA_1} + \widehat{A_1PC} + \widehat{CPB_1} + \widehat{B_1PA} = 360^\circ.$$

Suy ra góc lớn nhất trong $6$ góc này không thể nhỏ hơn $60^\circ$.

Không làm mất tính chất tổng quát ta có thể giả sử rằng góc $\widehat{APC_1}$ là lớn nhất, thế thì $\widehat{APC_1} \ge 60^\circ$.

Xét tam giác vuông $APC_1$, ta có
$$\frac{PC_1}{AP} = \cos\widehat{APC_1} \le \cos 60^\circ = \frac{1}{2}$$
(vì nếu góc tăng từ $0^\circ$ đến $90^\circ$ thì cosin góc đó giảm).

Từ đó ta có $AP \ge 2PC_1$.

Nếu thay $PA$ bằng khoảng cách lớn nhất trong các khoảng cách từ $P$ đến các đỉnh và thay $PC_1$ bằng khoảng cách ngắn nhất trong các khoảng cách từ $P$ đến các cạnh thì bất đẳng thức càng được thỏa mãn.

### Ví dụ 3

Tứ giác lồi $ABCD$ có hai đường chéo $AC$ và $BD$ cắt nhau ở $E$. Chứng minh rằng nếu các bán kính của bốn đường tròn nội tiếp các tam giác $EAB, EBC, ECD$ và $EDA$ mà bằng nhau thì tứ giác $ABCD$ là hình thoi.

*(Đề thi chọn học sinh giỏi toán lớp 9 năm học 1986 – 1987).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-02-cuc-han-vd3.svg' | relative_url }}" alt="Tứ giác lồi ABCD, giao điểm E và các điểm đối xứng B1, C1">
  <figcaption>Minh họa Ví dụ 3</figcaption>
</figure>

**Giải.** Không làm mất tính tổng quát, có thể giả sử rằng $AE \ge CE$ và $DE \ge BE$. Gọi $B_1$ và $C_1$ tương ứng là các điểm đối xứng của $B$ và $C$ qua tâm $E$, ta có tam giác $C_1EB_1$ nằm trong tam giác $AED$.

Giả sử đoạn $AD$ không trùng với đoạn $C_1B_1$. Khi đó đường tròn $\mathcal{C}$ nội tiếp tam giác $C_1EB_1$ nằm bên trong đường tròn nội tiếp tam giác $AED$ và đồng dạng phối cảnh với đường tròn này, với tâm đồng dạng $E$, hệ số đồng dạng lớn hơn $1$.

Như vậy $r_{AED} > r_{C_1EB_1} = r_{CEB}$ ($r_{AED}$ là bán kính đường tròn nội tiếp tam giác $AED$). Vô lí vì trái với giả thiết $r_{AED} = r_{CEB}$. Điều vô lí chứng tỏ rằng $A \equiv C_1$ và $D \equiv B_1$, suy ra tứ giác $ABCD$ là hình bình hành.

Trong hình bình hành $ABCD$ ta có: $p_1 \cdot r = S_{AEB} = S_{BEC} = p_2 \cdot r$ với $p_1, p_2$ tương ứng là nửa chu vi các tam giác $AEB$ và $BEC$.

Suy ra $p_1 = p_2$, do đó $AB = BC$ hay $ABCD$ là hình thoi.

### Ví dụ 4

Chứng minh rằng bốn hình tròn đường kính là bốn cạnh của một tứ giác lồi phủ kín tứ giác đã cho.

**Giải.** Giả sử $M$ là một điểm tùy ý nằm bên trong tứ giác lồi $ABCD$. Ta có: $\widehat{AMB} + \widehat{BMC} + \widehat{CMD} + \widehat{DMA} = 360^\circ$, do đó góc lớn nhất trong bốn góc này không nhỏ hơn $90^\circ$. Giả sử $\widehat{AMB} \ge 90^\circ$. Khi đó $M$ nằm bên trong đường tròn đường kính $AB$.

### Ví dụ 5

Trên mặt phẳng cho $1993$ điểm, khoảng cách giữa các điểm này đôi một khác nhau. Nối mỗi điểm trong số $1993$ điểm này với điểm gần nhất. Với cách nối đó có thể nhận được một đường gấp khúc khép kín hay không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-03-cuc-han-vd5.svg' | relative_url }}" alt="Đường gấp khúc C-A-B-D với mắt AB lớn nhất">
  <figcaption>Minh họa Ví dụ 5</figcaption>
</figure>

**Giải.** Giả sử nhận được một đường gấp khúc khép kín. Gọi $AB$ là mắt lớn nhất của đường gấp khúc này và $AC$, $BD$ là hai mắt kề với $AB$. Ta có $AC < AB$ nên $B$ không phải là điểm gần nhất của $A$, còn $BD < AB$ thì $A$ không phải là điểm gần nhất của $B$, như vậy các điểm $A$ và $B$ không thể được nối với nhau. Điều này chứng tỏ không thể nhận được một đường gấp khúc khép kín.

---

### Bài tập tự luyện

Dưới đây là một số bài toán thêm để các bạn tự luyện:

**Bài 1:** Giả sử $E$ là giao điểm hai đường chéo $AC$ và $BD$ của tứ giác lồi $ABCD$. Chứng minh rằng nếu chu vi các tam giác $EAB, EBC, ECD$ và $EDA$ bằng nhau thì $ABCD$ là hình thoi.

**Bài 2:** Cho $1994$ đường thẳng phân biệt, trong đó ba đường bất kì trong số chúng đồng quy. Chứng minh rằng $1994$ đường thẳng đã cho đồng quy tại một điểm.

**Bài 3:** Cho bốn điểm phân biệt $A, B, C, D$ trong đó không có ba điểm nào nằm trên cùng một đường thẳng. Chứng minh rằng có ít nhất là một trong số các tam giác tạo thành bởi ba trong bốn điểm $A, B, C, D$ không phải là tam giác có ba góc đều nhọn.

**Bài 4:** Trên mặt phẳng cho $1994$ điểm sao cho ba điểm bất kì trong số đó là thẳng hàng. Chứng minh rằng $1994$ điểm đã cho thẳng hàng.

**Bài 5:** Trên mặt phẳng cho $1994$ điểm không cùng nằm trên một đường thẳng. Chứng minh rằng tồn tại một đường tròn qua $3$ điểm sao cho nó không chứa bất kì điểm nào trong số $1991$ điểm còn lại.
