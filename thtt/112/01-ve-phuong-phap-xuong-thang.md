---
layout: thtt_article
title: "Về phương pháp xuống thang"
slug: "01-ve-phuong-phap-xuong-thang"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Phan Đức Thành"
issue: 112
month: "1–2"
year: 1980
magazine_pages: "1–4"
lang: vi
permalink: /thtt/112/01-ve-phuong-phap-xuong-thang/
---

Mọi người đều biết điều khẳng định của nhà toán học P. Fecma rằng với $n$ nguyên $\ge 3$ phương trình

$$x^n + y^n = z^n \tag{1}$$

không có nghiệm nguyên dương (mệnh đề đó thường được gọi là Định lý lớn Fecma).

Mặc dầu Fecma đã quả quyết rằng «ông đã tìm được cách chứng minh kỳ lạ định lý lớn của ông nhưng ông không viết vì không đủ chỗ» (ghi chú đó Fecma viết trên lề cuốn sách của Điôphăng). Cho đến nay Định lý lớn Fecma vẫn chưa được chứng minh ở dạng tổng quát (và cũng không phủ định được). Định lý lớn Fecma mới chứng minh với các số mũ riêng biệt hay một nhóm số mũ, chẳng hạn với mọi $n \le 4002$. Định lý lớn Fecma hiện nay vẫn là vấn đề rất thú vị vì việc giải quyết đòi hỏi phải sáng lập ra nhiều phương pháp mới.

Phương pháp chứng minh sẽ giới thiệu trong bài này (thường được gọi là phương pháp xuống thang) có cơ sở vững chắc để nhiều người nghĩ rằng đó chính là cách chứng minh mà Fecma đã dùng «nhưng ông không viết vì không đủ chỗ». Nhưng điều quan trọng muốn đề cập đến trong bài này là phương pháp xuống thang còn là phương pháp có hiệu quả để giải một lớp khá rộng những bài toán liên quan đến *phương trình nguyên*. Sau đây xin giới thiệu một số bài toán điển hình được giải bằng phương pháp xuống thang.

### Bài toán 1 (Định lý lớn Fecma khi $n = 4$)

Chứng minh rằng phương trình Fecma

$$x^4 + y^4 = z^4 \tag{2}$$

không có nghiệm nguyên $x, y, z$, $xyz \ne 0$.

Trước khi chứng minh định lý trên, ta sẽ chứng minh một định lý mạnh hơn, cụ thể là:

**Định lý.** Phương trình

$$x^4 + y^4 = z^2 \tag{3}$$

không có nghiệm nguyên $x, y, z$, $xyz \ne 0$.

Dễ dàng nhận thấy rằng từ sự không tồn tại nghiệm nguyên $x, y, z$, $xyz \ne 0$ của phương trình $(3)$ suy ra sự không tồn tại nghiệm nguyên của phương trình $(2)$. Thực vậy nếu $[x, y, z]$ là nghiệm của $(2)$ thì $[x, y, z^2]$ là nghiệm của $(3)$.

Bây giờ ta chú ý rằng nếu phương trình $(3)$ có nghiệm nguyên $x, y, z$, $xyz \ne 0$ thì có thể giả thiết rằng các số $x, y, z$ từng cặp nguyên tố cùng nhau. Thực vậy nếu $x, y$ (thuộc nghiệm) có ước chung lớn nhất $d > 1$ thì

$$x = d x_1, \quad y = d y_1, \quad (x_1, y_1) = 1.$$

Sau khi chia cả hai vế của $(3)$ cho $d^4$ ta có

$$x_1^4 + y_1^4 = \left(\frac{z}{d^2}\right)^2 = z_1^2. \tag{4}$$

Nhưng $x_1$ và $y_1$ nguyên nên $z_1 = z/d^2$ cũng nguyên.

Nếu $z_1$ và $y_1$ có ước chung $k > 1$ thì $x_1^2 \mathrel{\vdots} k$, có nghĩa là $x_1$ và $k$ không thể nguyên tố cùng nhau. Như vậy chúng ta đã chứng minh được rằng nếu tồn tại nghiệm nguyên khác không của $(3)$ thì tồn tại nghiệm nguyên khác không và từng cặp nguyên tố cùng nhau. Do đó ta cần chứng minh rằng phương trình $(3)$ không có nghiệm nguyên khác không và từng cặp nguyên tố cùng nhau. Để đơn giản cách nói ta quy ước: khi nói phương trình $(3)$ có nghiệm thì điều đó có nghĩa là nó có nghiệm nguyên dương và từng cặp nguyên tố cùng nhau.

Dễ dàng nhận thấy rằng tất cả các nghiệm của phương trình

$$x^2 + y^2 = z^2 \tag{5}$$

nguyên dương, từng cặp nguyên tố cùng nhau thì $x, y$ chẵn lẻ khác nhau, nếu $x$ lẻ thì nghiệm có dạng:

$$x = uv, \quad y = \frac{u^2 - v^2}{2}, \quad z = \frac{u^2 + v^2}{2} \tag{6}$$

trong đó $u, v$ — mọi số dương, lẻ, nguyên tố cùng nhau. Nếu đặt

$$\frac{u + v}{2} = a, \quad \frac{u - v}{2} = b \tag{7}$$

hay

$$u = a + b, \quad v = a - b \tag{8}$$

ta có dạng khác của $(6)$:

$$x = a^2 - b^2, \quad y = 2ab, \quad z = a^2 + b^2 \tag{9}$$

trong đó $a, b$ — nguyên tố cùng nhau bất kỳ và chẵn lẻ khác nhau và $x > 0$.

Nếu $(3)$ có nghiệm $[x_0, y_0, z_0]$ thì

$$(x_0^2)^2 + (y_0^2)^2 = z_0^2.$$

Từ đó $[x_0^2, y_0^2, z_0]$ là nghiệm của $(5)$. Khi đó tồn tại $a, b$ ($a > b$) nguyên tố cùng nhau, chẵn lẻ khác nhau sao cho

$$x_0^2 = a^2 - b^2, \quad y_0^2 = 2ab, \quad z_0 = a^2 + b^2. \tag{10}$$

Do bình phương một số lẻ chia cho $4$ dư $1$ nên từ

$$x_0^2 = a^2 - b^2 \tag{11}$$

suy ra $a$ lẻ, $b$ chẵn. Vì $a$ lẻ, $(a, b) = 1$ nên $(a, 2b) = 1$. Khi ấy từ đẳng thức $y_0^2 = 2ba$ suy ra

$$a = t^2, \quad 2b = s^2 \tag{12}$$

trong đó $t, s$ — nguyên. Từ $(11)$ suy ra $[x_0^2, b, a]$ là nghiệm của $(5)$. Có nghĩa là

$$x_0^2 = m^2 - n^2, \quad b = 2mn, \quad a = m^2 + n^2$$

trong đó $m, n$ — nguyên tố cùng nhau, chẵn lẻ khác nhau. Từ $(12)$ ta có

$$mn = \frac{b}{2} = \left(\frac{s}{2}\right)^2.$$

Từ đó theo tính nguyên tố cùng nhau của $m$ và $n$ suy ra

$$m = p^2, \quad n = q^2$$

trong đó $p, q$ — nguyên khác không.

Vì $a = t^2$, $a = m^2 + n^2$ nên

$$p^4 + q^4 = t^2.$$

Nhưng $z_0 = a^2 + b^2 > a^2$, do đó

$$0 < t = \sqrt{a} < \sqrt[4]{z_0} < z_0.$$

Sau khi đặt $p = x_1$, $q = y_1$, $t = z_1$ ta thấy rằng nếu tồn tại nghiệm $[x_0, y_0, z_0]$ thì cũng tồn tại nghiệm khác $[x_1, y_1, z_1]$ trong đó $0 < z_1 < z_0$. Quá trình nhận được nghiệm đó của phương trình $(3)$ có thể tiếp tục vô hạn và ta thu được dãy các nghiệm

$$[x_0, y_0, z_0],\ [x_1, y_1, z_1],\ \dots,\ [x_n, y_n, z_n],\ \dots$$

trong đó các số nguyên dương $z_0, z_1, \dots, z_n, \dots$ đơn điệu giảm:

$$z_0 > z_1 > \dots > z_n > \dots$$

Nhưng các số nguyên dương không thể lập nên dãy đơn điệu giảm vô hạn vì trong dãy đó không thể có quá $z_0$ số hạng. Ta đi đến mâu thuẫn do giả thiết rằng phương trình $(3)$ có ít nhất một nghiệm nguyên $x, y, z$, $xyz \ne 0$. Điều đó chứng tỏ rằng phương trình $(3)$ không có nghiệm.

Thực chất của phương pháp chứng minh mà ta đã tiến hành là: *xuất phát từ một nghiệm ta xây dựng dãy vô số nghiệm có tính chất nguyên dương, giảm vô hạn*. Ta gọi đó là *phương pháp xuống thang*.

Bằng phương pháp xuống thang ta cũng chứng minh được rằng phương trình

$$x^{4n} + y^{4n} = z^{2n}$$

không có nghiệm nguyên.

### Bài toán 2

Chứng minh rằng phương trình sau không có nghiệm nguyên dương:

$$x^2 + y^2 + z^2 + u^2 = 2xyzu.$$

**Giải.** Giả sử phương trình có nghiệm $(x, y, z, u)$. Vì $x^2 + y^2 + z^2 + u^2$ chẵn nên trong các số $x, y, z, u$ có một số chẵn các số lẻ (hoặc $0$ hoặc $2$ hoặc $4$).

Nếu tất cả đều lẻ thì $x^2 + y^2 + z^2 + u^2 \mathrel{\vdots} 4$ trong khi đó $2xyzu$ không chia hết cho $4$. Nếu chỉ có hai số lẻ thì $x^2 + y^2 + z^2 + u^2$ không chia hết cho $4$, trong khi đó $2xyzu \mathrel{\vdots} 4$. Vậy tất cả các số $x, y, z, u$ phải chẵn:

$$x = 2x_1, \quad y = 2y_1, \quad z = 2z_1, \quad u = 2u_1.$$

Thay chúng vào phương trình đã cho ta được

$$x_1^2 + y_1^2 + z_1^2 + u_1^2 = 8x_1 y_1 z_1 u_1.$$

Cũng lý luận tương tự như trên, tất cả các nghiệm của phương trình này phải chẵn:

$$x_1 = 2x_2, \quad y_1 = 2y_2, \quad z_1 = 2z_2, \quad u_1 = 2u_2.$$

Từ đó đi đến

$$x_2^2 + y_2^2 + z_2^2 + u_2^2 = 32x_2 y_2 z_2 u_2.$$

Một cách tổng quát, xuất phát từ nghiệm $(x, y, z, u)$ bằng phương pháp xuống thang ta đi đến phương trình

$$x_s^2 + y_s^2 + z_s^2 + u_s^2 = 2^{2s+1} x_s y_s z_s u_s$$

trong đó $x_k = 2x_{k+1}$, $y_k = 2y_{k+1}$, $z_k = 2z_{k+1}$, $u_k = 2u_{k+1}$ ($k \ge 1$), tức là với mọi $s$ tự nhiên: $x/2^s, y/2^s, z/2^s, u/2^s$ là các số nguyên.

Đó là điều không thể có được với các số $x, y, z, u$ tự nhiên.

### Bài toán 3

Chứng minh rằng phương trình sau không có nghiệm nguyên dương:

$$8x^4 + 4y^4 + 2z^4 = u^4.$$

**Giải.** Giả sử phương trình có nghiệm nguyên dương $[x, y, z, u]$ với $x$ có giá trị nhỏ nhất trong những giá trị có thể của nó.

Từ phương trình đã cho ta nhận thấy $u$ chẵn: $u = 2u_1$.

Thế nghiệm này vào phương trình và chia $2$ ta có:

$$4x^4 + 2y^4 + z^4 = 8u_1^4.$$

Từ phương trình suy ra $z$ chẵn: $z = 2z_1$. Thay vào phương trình ta đi đến

$$2x^4 + y^4 + 8z_1^4 = 4u_1^4.$$

Tương tự $y = 2y_1$:

$$\Rightarrow x^4 + 8y_1^4 + 4z_1^4 = 2u_1^4.$$

Cuối cùng $x = 2x_1$:

$$\Rightarrow 8x_1^4 + 4y_1^4 + 2z_1^4 = u_1^4.$$

Vậy $[x_1, y_1, z_1, u_1]$ cũng là nghiệm của phương trình đã cho. Nhưng ở nghiệm này $x_1 < x$, mâu thuẫn với cách chọn nghiệm ban đầu có $x$ bé nhất.

### Bài toán 4

Cho một tờ giấy kẻ ô vuông. Chứng minh rằng với $n \ne 4$ không tồn tại đa giác đều $n$ cạnh có đỉnh tại các điểm nút.

**Giải.** Trước hết ta chứng minh điều khẳng định khi $n = 3$, tức là không tồn tại tam giác đều có đỉnh tại các nút. Thực vậy giả sử $a$ là cạnh của tam giác đó. Khi ấy $a^2$ là số nguyên theo định lý Pitago. Diện tích của tam giác này bằng $\dfrac{a^2\sqrt{3}}{4}$ là một số vô tỷ.

Mặt khác diện tích của mọi đa giác có đỉnh tại các nút là số hữu tỷ. Vậy đi đến mâu thuẫn.

Điều khẳng định trên cũng được chứng minh cho trường hợp $n = 6$ vì mọi tam giác đều có thể nội tiếp trong một lục giác đều tại các đỉnh của nó.

Bây giờ ta chứng minh điều khẳng định trên cho trường hợp $n \ne 3, 4, 6$.

Giả sử $P_1 P_2 \dots P_n$ là một đa giác đều $n$ cạnh có đỉnh ở các nút. Xuất phát từ các điểm $P_1, P_2, \dots, P_n$ ta đặt các vectơ tương ứng bằng các vectơ $\overrightarrow{P_2 P_3}, \overrightarrow{P_3 P_4}, \dots, \overrightarrow{P_1 P_2}$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-01-h1.svg' | relative_url }}" alt="Ngũ giác đều P1P2P3P4P5 và ngũ giác đều nhỏ hơn tạo bởi phép tịnh tiến các cạnh">
  <figcaption>Minh họa phép xuống thang trên đa giác đều $n$ cạnh có đỉnh tại các điểm nút</figcaption>
</figure>

Các điểm mới lại rơi vào các nút và lập thành đa giác đều $n$ cạnh trong đa giác đã cho. Đối với đa giác đều $n$ cạnh mới ta cũng làm như trên. Chú ý rằng bình phương độ dài cạnh của đa giác $n$ cạnh là một số nguyên.

Theo cách xây dựng của ta các số nguyên đó luôn luôn giảm xuống mãi! Đó là điều không thể được.

Phương pháp xuống thang còn cho phép ta giải một số bài toán về hình học tổ hợp. Chẳng hạn:

### Bài toán 5

Có thể chia cắt một khối lập phương thành một số lập phương nhỏ khác nhau hay không?

**Giải.** Trước hết ta hãy nêu lên một chú ý dĩ nhiên: nếu một hình vuông $P$ phân chia được thành một số hữu hạn hình vuông khác nhau thì hình vuông bé nhất không dính với biên của hình vuông $P$.

Bây giờ ta giả thiết rằng có thể chia cắt lập phương $Q$ thành các lập phương khác nhau $Q_i$ và gọi $P$ là một trong những mặt bên của $Q$.

Các lập phương $Q_i$ dính với $P$ tạo nên một sự phân chia $P$ thành các hình vuông từng cặp khác nhau. Gọi $P_1$ là hình vuông bé nhất trong các hình vuông đó và $Q_1$ là lập phương tương ứng. $P_1$ không dính với biên của $P$ do đó bị bao bọc bởi các hình vuông lớn hơn. Các lập phương tương ứng tạo thành một «cái giếng» có $Q_1$ nằm trong đó.

Giả sử $P_1'$ là mặt đối diện với $P_1$ của lập phương $Q_1$. Các lập phương dính với $P_1'$ tạo nên một sự phân hoạch $P_1'$ thành một số hình vuông khác nhau. Gọi $P_2$ là hình vuông bé nhất trong chúng.

Vì $P_2$ đặt trong $P_1'$ nên những lập phương bao bọc lập phương $Q_2$ lớn hơn $Q_2$ và tạo thành «giếng». Tiếp tục quá trình xây dựng đó nhận được một «cái tháp» vô hạn gồm tất cả các lập phương bé dần. Đó là điều không thể có được.

### Bài tập tự giải

Để kết thúc bài này chúng tôi xin giới thiệu một số bài tập có thể giải bằng phương pháp xuống thang:

1. Chứng minh rằng không thể biểu diễn số $7$ dưới dạng tổng bình phương của $3$ số hữu tỷ.
   *Hướng dẫn:* Bài toán đưa về giải phương trình nguyên $x^2 + y^2 + z^2 = 7u^2$.
2. Chứng minh rằng các phương trình
   $$x^2 + y^2 + z^2 = 2xyz, \qquad x^4 + 2y^4 = z^2$$
   không có nghiệm nguyên dương.
3. Giải các phương trình nguyên:
   - a) $x^3 - 3y^3 - 9z^3 = 0$,
   - b) $5x^3 + 11y^3 + 13z^3 = 0$.
   *Hướng dẫn:* Bài a) Dùng tính chia hết cho $3$. Bài b) Dùng tính chia hết cho $13$.
4. Chứng minh rằng số có dạng $4^k(8n + 7)$ (trong đó $k$ và $n$ — tự nhiên) không thể là số chính phương và không thể biểu diễn dưới dạng tổng của hai hay ba bình phương của các số nguyên.
