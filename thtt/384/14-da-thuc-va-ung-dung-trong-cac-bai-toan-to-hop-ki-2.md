---
layout: thtt_article
title: "Đa thức và ứng dụng trong các bài toán tổ hợp (Tiếp theo kì trước)"
issue: 384
issue_title: "Toán học và Tuổi trẻ — Số 384 (06/2009)"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Nam Dũng (GV trường ĐHKHTN TP. Hồ Chí Minh)"
magazine_pages: "28–31"
lang: vi
permalink: /thtt/384/14-da-thuc-va-ung-dung-trong-cac-bai-toan-to-hop-ki-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

*(Tiếp theo kì trước)*

## II. Đa thức và công thức truy hồi

Với $P(x) = \sum_{i=0}^{m} a_i x^i$, $Q(x) = \sum_{j=0}^{n} b_j x^j$ thì

$$P(x) \cdot Q(x) = \sum_{k=0}^{m+n} c_k x^k \quad \text{trong đó } c_k = \sum_{i=0}^{k} a_i b_{k-i}.$$

Công thức cơ bản này là cơ sở để chúng ta có thể biểu diễn một số công thức truy hồi thông qua phép nhân đa thức. Dưới đây, chúng ta sẽ giới thiệu sơ lược về lí thuyết đa thức xe để minh hoạ cho ý này.

Nhiều bài toán tổ hợp có thể phát biểu dưới dạng tổng quát sau: *Cho bàn cờ $C$ kích thước $n \times n$ và bảng con $B \subset C$. Có bao nhiêu cách xếp $n$ con xe lên $C \setminus B$ sao cho không con nào ăn con nào?* Chẳng hạn, bài toán nổi tiếng về $n$ người và $n$ món quà chính là bài toán trên với $B$ là đường chéo.

Với mỗi $B$ khác nhau, ta có các bài toán khác nhau. Định lí dưới đây cho phép chúng ta chuyển bài toán trên về việc tính số cách xếp $r$ quân xe lên $B$ sao cho không con nào ăn con nào.

**Định lí 1.** *Gọi $r_k(B)$ là số cách xếp $k$ quân xe lên $B$ sao cho không con nào ăn con nào. Khi đó số cách xếp $n$ quân xe lên $C \setminus B$ sao cho không quân nào ăn quân nào được tính theo công thức*

$$N(B) = \sum_{k=0}^{n} (-1)^k (n-k)! \, r_k(B).$$

**Chứng minh.** Có $n!$ cách xếp $n$ quân xe lên $C$ sao cho không quân nào ăn quân nào. Bây giờ ta đếm xem trong các cách xếp này, có bao nhiêu cách xếp phạm luật, tức là các cách xếp có ít nhất $1$ quân xe nằm trên $1$ ô thuộc $B$. Đặt $B = \{b_1, b_2, \dots, b_m\}$, trong đó $b_i$ ($i = \overline{1, m}$) là các ô. Đặt $B_i = \{\text{các cách xếp } n \text{ quân xe lên } C \text{ sao cho không quân nào ăn quân nào và có } 1 \text{ quân xe ở ô } b_i\}$. Khi đó, tập các cách xếp không hợp lệ chính là $\bigcup_{i=1}^{m} B_i$. Dùng nguyên lí bù trừ, chú ý rằng $|B_{i_1} \cap B_{i_2} \cap \dots \cap B_{i_k}|$ sẽ bằng $(n-k)!$ nếu các quân xe ở $b_{i_1}, b_{i_2}, \dots, b_{i_k}$ đôi một không ăn nhau và bằng $0$ trong trường hợp ngược lại, ta suy ra đpcm. $\square$

Như vậy, điều quan trọng là tính được $r_k(B)$. Với mục đích tính $r_k(B)$, ta đưa vào khái niệm đa thức xe như sau:

**Định nghĩa 2.** *Giả sử $r_k(B)$ là số cách đặt $k$ quân xe lên $B$ sao cho không quân nào ăn quân nào, khi đó $r_B(x) = \sum_{k=0}^{n} r_k(B) x^k$ được gọi là đa thức xe của bảng con $B$, trong đó $r_0(B) = 1$.*

Các định lí dưới đây đưa ra các tính chất quan trọng của *đa thức xe*, giúp chúng ta có thể tính *đa thức xe* của một bảng con bất kì, từ đó tính được các hệ số $r_k(B)$ của nó và như thế, giải quyết hoàn toàn bài toán đặt ra ban đầu. Các tính chất này được chứng minh dựa vào định nghĩa của $r_k(B)$ và phép nhân đa thức. Các mối quan hệ truy hồi giữa $r_k$ được ẩn hoá dưới phép nhân và phép cộng đa thức.

**Định lí 2.**
1. *Giả sử $B$ và $B'$ là hai bảng con của $C$ có tính chất: Mọi quân xe đặt trên một ô của $B$ đều không ăn được một con xe đặt trên ô bất kì của $B'$. Khi đó*

   $$r_{B \cup B'}(x) = r_B(x) \cdot r_{B'}(x).$$

2. *Cho $a$ là một ô vuông tuỳ ý của bảng con $B$, $B_1$ là bảng con thu được từ $B$ bằng cách xoá đi hàng và cột chứa $a$, còn $B_2$ là bảng con thu được từ $B$ bằng cách xoá $a$. Khi đó*

   $$r_B(x) = x r_{B_1}(x) + r_{B_2}(x).$$

**Chứng minh.**
1) Muốn đặt $k$ quân xe lên $B \cup B'$ thì cần phải đặt $i$ quân xe lên $B$ và $k - i$ quân xe lên $B'$. Nếu $B$ và $B'$ thoả mãn tính chất đề bài thì rõ ràng từ mọi cách đặt $i$ quân xe lên $B$ và $k - i$ quân xe lên $B'$ đều có thể hợp lại thành $1$ cách đặt $k$ quân xe lên $B \cup B'$. Từ đó

$$r_k(B \cup B') = \sum_{i=0}^{k} r_i(B) r_{k-i}(B')$$

và đây chính là đẳng thức giữa các hệ số của $x^k$ trong đẳng thức $r_{B \cup B'}(x) = r_B(x) \cdot r_{B'}(x)$.

2) Xét một cách xếp $k$ quân xe lên $B$. Có hai khả năng xảy ra:
- a) Ô $a$ chứa quân xe. Khi đó, trên hàng và cột chứa $a$ không được chứa quân xe nào nữa, còn trên $B_1$ ta phải lấy $k - 1$ quân xe sao cho không con nào ăn con nào. Như vậy số cách xếp trong trường hợp này bằng $r_{k-1}(B_1)$.
- b) Ô $a$ không chứa quân xe. Khi đó, coi như ta xếp $k$ quân xe lên $B_2$ sao cho không quân nào ăn quân nào. Số cách xếp trong trường hợp này bằng $r_k(B_2)$. Từ đó

  $$r_k(B) = r_{k-1}(B_1) + r_k(B_2).$$

Đẳng thức này chuyển sang ngôn ngữ đa thức chính là $r_B(x) = x r_{B_1}(x) + r_{B_2}(x)$. $\square$

**Định nghĩa 3.** *Một ma trận $L$ loại $r \times n$ với $r \le n$ gọi là một khối chữ nhật La tinh $r \times n$ nếu mỗi một trong các số $1, 2, \dots, n$ xuất hiện trên mỗi dòng đúng một lần và xuất hiện trên mỗi cột không quá một lần. Nếu $r = n$ thì $L$ gọi là khối vuông La tinh.*

**Bài toán 5.** *Cho khối vuông La tinh $6 \times 6$ có hai dòng đầu là*

| 1 | 2 | 3 | 4 | 5 | 6 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 2 | 4 | 1 | 3 | 6 | 5 |

*Có bao nhiêu cách thêm vào dòng thứ ba?*

**Lời giải.** Số cách thêm vào dòng thứ ba chính là số hoán vị $\sigma \in S_6$ sao cho $\sigma(i)$ không ở trong ô bị cấm của bàn cờ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/14-ban-co-xe-6x6.svg' | relative_url }}" alt="Bàn cờ 6x6 với các ô bị cấm cho bài toán khối vuông La tinh">
  <figcaption>Bàn cờ $6 \times 6$ biểu diễn các ô bị cấm $B$ (tô đậm).</figcaption>
</figure>

Gọi $B$ là bảng gồm các ô cấm. Sử dụng các tính chất về đa thức xe, ta tính được

$$\begin{aligned}
r_B(x) &= (1 + 8x + 20x^2 + 16x^3 + 2x^4)(1 + 4x + 2x^2) \\
       &= 1 + 12x + 54x^2 + 112x^3 + 106x^4 + 40x^5 + 4x^6.
\end{aligned}$$

Từ đó, số cách thêm vào dòng thứ ba là

$$6! - 5!\,12 + 4!\,54 - 3!\,112 + 2!\,106 - 1!\,40 + 4 = 70.$$

## III. Định lí không điểm tổ hợp

Trong Kì thi Toán Quốc tế lần thứ 48 tổ chức tại Việt Nam tháng 7 năm 2007, bài toán số 6 được coi là bài toán khó nhất của kì thi. Bài toán này có cách phát biểu tổ hợp, nhưng lời giải lại sử dụng đến lí thuyết đa thức. Chỉ có 5 thí sinh làm được bài này, số còn lại đều sa lầy vào con đường tổ hợp thuần tuý.

**Bài toán 6.** *Cho $n > 1$ là số nguyên. Trong không gian, xét tập hợp*

$$S = \{(x, y, z) \mid x, y, z \in \{0, 1, \dots, n\},\; x + y + z > 0\}.$$

*Hãy tìm số mặt phẳng nhỏ nhất cùng chứa tất cả $(n+1)^3 - 1$ điểm của $S$ nhưng không đi qua gốc toạ độ.*

Chú ý là trường hợp 2 chiều của bài toán này có thể giải được bằng phương pháp quy nạp toán học, nhưng lời giải này không thể phát triển thành lời giải cho trường hợp 3 chiều.

Cho đến nay, dù có hai cách chứng minh khác nhau, nhưng cả hai cách đều dựa vào đa thức 3 biến như sau:

Nhận thấy các mặt phẳng có PT: $x + y + z - i = 0$ với $i = 1, 2, \dots, 3n$ chứa tất cả các điểm của $S$ và không chứa gốc toạ độ.

Giả sử $H_1, H_2, \dots, H_k$ là các mặt phẳng chứa tất cả các điểm của $S$ nhưng không qua gốc toạ độ. Giả sử mặt phẳng $H_i$ có PT

$$a_i x + b_i y + c_i z + d_i = 0.$$

Xét đa thức $P(x; y; z) = \prod_{i=1}^{k} (a_i x + b_i y + c_i z + d_i)$.

Ta có $P(x; y; z) = 0$ với $x, y, z$ thuộc $S$ và $P(0; 0; 0) \neq 0$. Ta sẽ chứng minh $\deg P \ge 3n$. Từ đó suy ra $3n$ là đáp số bài toán. Có hai cách tiếp cận chính như sau:

**Cách 1.** *(Theo lời giải của Peter Scholze (Đức)).* Giả sử $k < 3n$.

Với mỗi đa thức $Q(x; y; z)$ đặt $\Delta_x Q(x; y; z) = Q(x+1; y; z) - Q(x; y; z)$. Tương tự với $\Delta_y, \Delta_z$.

Từ tính chất của đa thức $P$, ta có thể chứng minh bằng quy nạp rằng

$$\Delta_x^h \Delta_y^l \Delta_z^m P(x; y; z) = 0 \quad \text{với } x \in \{0; \dots; n-h\},\; y \in \{0; \dots; n-l\},\; z \in \{0; \dots; n-m\},\; x + y + z > 0,$$

$$\Delta_x^h \Delta_y^l \Delta_z^m P(x; y; z) \neq 0 \quad \text{với } (x; y; z) = (0; 0; 0).$$

Từ đây $\Delta_x^n \Delta_y^n \Delta_z^n P(0; 0; 0) \neq 0$. Điều này mâu thuẫn, vì $\Delta_x^n \Delta_y^n \Delta_z^n P(x; y; z)$ có bậc nhỏ hơn $3n - 3n$, do đó nó là đa thức đồng nhất $0$.

Có một thí sinh khác người Italy cũng làm theo cách giải của Scholze. Cách giải này cũng tương tự với cách giải 2 của đáp án chính thức của kì thi.

**Cách 2.** Cách này là một áp dụng trực tiếp của định lí không điểm tổ hợp sau đây.

**Định lí 3 (Combinatorial Nullstellensatz).** *Cho $F$ là một trường bất kì, $f(x_1, x_2, \dots, x_n)$ là một đa thức thuộc $F[x_1, x_2, \dots, x_n]$. Giả sử bậc của $f$ là $\deg(f) = t_1 + t_2 + \dots + t_n$, trong đó $t_i$ là các số nguyên không âm và hệ số của đơn thức $x_1^{t_1} x_2^{t_2} \dots x_n^{t_n}$ trong $f$ là khác $0$. Khi đó, nếu $S_1, S_2, \dots, S_n$ là các tập con của $F$ sao cho $|S_i| > t_i$ thì tồn tại $s_1 \in S_1, s_2 \in S_2, \dots, s_n \in S_n$ sao cho $f(s_1, s_2, \dots, s_n) \neq 0$.*

Có ba thí sinh lần lượt đến từ Moldova, Ukraina và Nga đã chứng minh lại định lí này và áp dụng để giải quyết bài toán 6.

Thật vậy, giả sử $k < 3n$. Xét

$$Q(x; y; z) = P(x; y; z) - d(x-1)\dots(x-n)(y-1)\dots(y-n)(z-1)\dots(z-n),$$

trong đó $d \neq 0$ được chọn sao cho $Q(0; 0; 0) = 0$. Khi đó $Q(x; y; z) = 0$ với mọi $(x; y; z) \in S_x \times S_y \times S_z$. Vì $|S_x| = |S_y| = |S_z| > n$ và hệ số của $x^n y^n z^n$ trong $Q(x; y; z)$ bằng $-d$ khác $0$ nên theo định lí *Combinatorial Nullstellensatz*, tồn tại $(x_0; y_0; z_0) \in S_x \times S_y \times S_z$ sao cho $Q(x_0; y_0; z_0) \neq 0$. Mâu thuẫn. Vậy $k = 3n$.

Định lí *Combinatorial Nullstellensatz* là trường hợp rời rạc của định lí không điểm Hilbert nổi tiếng (*Hilbert Nullstellensatz*). Định lí này được *Noga Alon* chứng minh năm 1999 và có nhiều ứng dụng trong số học, tổ hợp và lí thuyết đồ thị.

**Bài toán 7 (Cauchy – Davenport).** *Với các tập hợp $A$ và $B$, định nghĩa $A + B = \{a + b \mid a \in A, b \in B\}$. Khi đó với mọi số nguyên tố $p$ và với mọi $A, B$ thuộc $\mathbb{Z}_p$, ta có*

$$|A + B| \ge \min \{p, |A| + |B| - 1\}.$$

**Lời giải.** Nếu $|A| + |B| > p$, kết luận bài toán là hiển nhiên: Trong trường hợp này $A + B = \mathbb{Z}_p$. Bây giờ giả sử rằng $|A| + |B| \le p$ và giả sử ngược lại rằng $|A + B| \le |A| + |B| - 2$. Khi đó trong $\mathbb{Z}_p$ có tập hợp $C$ sao cho $C \supseteq A + B$, $|C| = |A| + |B| - 2$.

Xét đa thức $f(x, y) = \prod_{c \in C} (x + y - c)$ trong $\mathbb{F}_p[x, y]$.

Nó có bậc $|A| + |B| - 2$ và có hệ số của $x^{|A|-1} y^{|B|-1}$ bằng $C_{|A|+|B|-2}^{|A|-1} \pmod p$. Vì $|A| + |B| - 2 < p$ nên hệ số này khác $0$. Theo định lí 3, tồn tại $a \in A$, $b \in B$ sao cho $f(a, b) \neq 0$, trái với định nghĩa của $f$. Vậy $|A + B| \ge |A| + |B| - 1$.

Định lí *Cauchy – Davenport* có rất nhiều ứng dụng. Chẳng hạn có thể dùng định lí này để chứng minh định lí *Erdős–Ginzburg–Zieve* (bài toán 4 ở phần 1).

## IV. Bài tập

1. Cho $p$ là một số nguyên tố lẻ, $n > p$ là số nguyên dương bất kì. Tìm số các tập con $A$ của tập hợp $\{1, 2, \dots, n\}$, biết rằng:
   (i) $A$ chứa đúng $p$ phần tử;
   (ii) Tổng các phần tử của $A$ chia hết cho $p$.

2. Cho $n$ là một số nguyên dương lớn hơn $1$, $S = \{1, 2, \dots, n\}$. Tô màu các phần tử của $S$ bằng hai màu xanh và đỏ, sao cho có $s$ số được tô màu xanh và $t$ số được tô màu đỏ. Hãy tìm số các bộ ba số $(x; y; z) \in S^3$ sao cho $x, y, z$ được tô cùng màu và $x + y + z$ chia hết cho $n$.

3. Cho $A$ là một tập hợp hữu hạn các số nguyên dương sao cho tất cả các tổng của một hay một số số của $A$ đều khác nhau đôi một. Chứng minh rằng tổng nghịch đảo các số thuộc $A$ nhỏ hơn $2$.

4. *(IMO 1990)* Chứng minh rằng tồn tại một đa giác lồi với $1990$ cạnh sao cho:
   i) Tất cả các góc trong của nó bằng nhau;
   ii) Độ dài các cạnh, theo một thứ tự nào đó, bằng $1^2, 2^2, 3^2, \dots, 1989^2, 1990^2$.

5. Người ta muốn phân phối $5$ món quà $A, B, C, D, E$ cho $5$ người $a, b, c, d, e$ sao cho $a$ không nhận $A$ hay $C$; $b$ không nhận $D$; $c$ không nhận $B$ hay $E$; $d$ không nhận $B$; $e$ không nhận $A$ hay $C$. Tính xác suất để:
   a) $a$ nhận $E$;
   b) $b$ hoặc $e$ nhận $E$.

6. Cho $S = \{(x; y) \mid 0 \le x \le m,\; 0 \le y \le n,\; x + y > 0\}$. Chứng minh rằng để phủ tất cả các điểm của $S$ bằng các đường thẳng không đi qua gốc toạ độ, ta cần ít nhất $m + n$ đường thẳng.

7. *(Vô địch Nga, 1991)* Cho $2n$ số thực phân biệt $a_1, a_2, \dots, a_n, b_1, b_2, \dots, b_n$. Bảng $n \times n$ được ghi các số theo quy tắc sau: Trong ô ở dòng $i$, cột $j$ ta ghi số $a_i + b_j$. Chứng minh rằng nếu tích các số ở tất cả các cột bằng nhau thì tích các số ở tất cả các hàng cũng bằng nhau.

8. Cho $p$ là một số nguyên tố và $G$ là một đồ thị có bậc không nhỏ hơn $2p - 1$. Chứng minh rằng tồn tại một tập không rỗng các đỉnh $U$ của $G$ sao cho số cạnh có ít nhất một đỉnh thuộc $U$ chia hết cho $p$.

9. *(Vô địch Saint-Petersburg 2003)* Cho $p$ là số nguyên tố và số nguyên dương $n \ge p$. Giả sử $a_1, a_2, \dots, a_n$ là bộ các số nguyên bất kì và $f_k$ là số các tập con $k$ phần tử của bộ này có tổng chia hết cho $p$. Chứng minh rằng

$$\sum_{k=0}^{n} (-1)^k f_k \text{ chia hết cho } p \quad (\text{ta quy ước } f_0 = 1).$$
