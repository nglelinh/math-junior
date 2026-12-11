---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/104 – Bài 10/104)"
slug: "05-giai-bai-ky-truoc-104"
section: "Giải bài kỳ trước"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "6–10"
lang: vi
permalink: /thtt/107/05-giai-bai-ky-truoc-104/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 107, tr. 6)</figcaption>
</figure>

### Bài 1/104

**Đề bài.** Cho $3$ số tự nhiên $k, l, m$ đôi một không có cùng số dư trong phép chia cho $5$. Chứng minh rằng trong $3$ số:

$$\begin{aligned}
A &= 3k + l + m, \\
B &= 3l + k + m, \\
C &= 2k + 2l + m
\end{aligned}$$

có một và chỉ một số chia hết cho $5$.

**Lời giải** *(của bạn Nguyễn Văn Tiện, Yên Phong, Hà Bắc)*. Nhận thấy rằng hai số tự nhiên $a, b$ không cùng số dư trong phép chia cho $5$ khi và chỉ khi $a - b$ không chia hết cho $5$. (Nhận xét này tương đối đơn giản, bạn đọc tự chứng minh).

Theo nhận xét này và từ các điều kiện đã cho ta có $k - l$, $m - k$, $m - l$ đều không chia hết cho $5$.

Cùng với $3$ số $A, B, C$ đã cho, ta xét thêm $2$ số $D = 4k + m$ và $E = 4l + m$. Ta có:

$$\begin{aligned}
A - B &= 2(k - l), & B - D &= 3(l - k), \\
A - C &= k - l,    & B - E &= k - l, \\
A - D &= l - k,    & C - D &= 2(l - k), \\
A - E &= 3(k - l), & C - E &= 2(k - l), \\
B - C &= l - k,    & D - E &= 4(k - l).
\end{aligned}$$

Vì $k - l$ không chia hết cho $5$, nên các số $A - B, A - C, \dots, D - E$ đều không chia hết cho $5$. Từ đây, áp dụng nhận xét trên, suy ra năm số $A, B, C, D, E$ từng đôi một không có cùng số dư trong phép chia cho $5$. Tức là, khi chia $A, B, C, D, E$ cho $5$ sẽ cho ta những số dư khác nhau. Mặt khác, các số dư trong phép chia các số tự nhiên cho $5$ chỉ có thể là $0, 1, 2, 3, 4$. Vì vậy, trong năm số $A, B, C, D, E$ phải có một và chỉ một số chia hết cho $5$. Nhưng hai số $D = 4k + m = 5k + m - k$ và $E = 4l + m = 5l + m - l$ không chia hết cho $5$ (do $m - k$ và $m - l$ không chia hết cho $5$) cho nên, trong ba số $A, B, C$ có một và chỉ một số chia hết cho $5$ (đpcm).

### Bài 2/104

**Đề bài.** Giải phương trình

$$\overline{abc} = \sqrt[3]{\overline{abcbcba}}.$$

**Lời giải** *(của nhiều bạn)*. Rõ ràng $a = b = c = 0$ là nghiệm của phương trình đã cho. Chúng ta sẽ chứng minh rằng ngoài nghiệm đó phương trình không có nghiệm nào khác.

Từ phương trình đã cho ta có:

$$\overline{abc}^3 = \overline{abcbcba}. \tag{*}$$

- Nếu $a \ge 3$, thì $\overline{abc}^3 \ge 27 \cdot 10^6 > \overline{abcbcba}$, với mọi $b$ và $c$.
- Nếu $a = 2$, thì $\overline{abc}^3 \ge 8 \cdot 10^6 > \overline{2bcbcb2} = \overline{abcbcba}$, với mọi $b, c$.
- Xét trường hợp $a = 1$, khi đó, từ (*) suy ra $c = 1$. Ta có phương trình:

$$\overline{1b1}^3 = \overline{1b1b1b1}. \tag{**}$$

Với mọi $b > 2$, ta được:

$$\overline{1b1}^3 \ge 130^3 > 2\,000\,000 > \overline{1b1b1b1}.$$

Thay $b = 0, 1, 2$ vào (**) ta được $\overline{1b1}^3 \ne \overline{1b1b1b1}$.

Vậy phương trình đã cho chỉ có một nghiệm $a = b = c = 0$. *(C.T.)*

### Bài 3/104

**Đề bài.** Tìm nghiệm nguyên dương của phương trình:

$$8(2 - x) + y^2 - z^2 = 0$$

với điều kiện $y < x < 10$.

**Lời giải.**

*Cách 1.* Phương trình đã cho tương đương với:

$$\begin{aligned}
8(2 - x) + x^2 - z^2 &= x^2 - y^2 \\
\Leftrightarrow (x - 4)^2 - z^2 &= x^2 - y^2. \tag{1}
\end{aligned}$$

Dễ thấy phương trình có nghiệm $x = 2, y = 1, z = 1$.

Nếu $x = 3, 4, 5$ thì vế trái của (1) sẽ $\le 0$, trong khi đó vế phải $> 0$, vậy các giá trị đó không phải là nghiệm; suy ra $x \ge 6$.

Ta có $x^2 - y^2 \ge 6^2 - 5^2 = 11$. Như vậy vế trái của (1) cũng phải $\ge 11 \Rightarrow x - 4 > 3 \Rightarrow x > 7$.

- Nếu $x = 8$ thì chỉ có $z = 1, y = 7$ thỏa mãn (1).
- Nếu $x = 9$ thì vế trái của (1) $< 25$, do đó từ vế phải của (1) suy ra $y > 7$. Nhưng thay $x = 9, y = 8$ vào (1) ta không tìm được giá trị thích hợp cho $z$.

Tóm lại phương trình có hai bộ nghiệm: $x = 2, y = 1, z = 1$ và $x = 8, y = 7, z = 1$.

*Cách 2* *(của Trần Anh Tuấn – lớp 11C trường Lê Quý Đôn, TP. Hồ Chí Minh)*. Từ điều kiện $y < x$ ta có

$$8(2 - y) + y^2 - z^2 > 8(2 - x) + y^2 - z^2 = 0$$

hay $(y - 4)^2 > z^2$. Từ đó:

- Nếu $y - 4 > 0$ thì $y - z > 4$. $\qquad (1)$
- Nếu $y - 4 < 0$ thì $4 > y + z$. $\qquad (2)$

Từ phương trình đã cho ta có $y^2 - z^2 = 8(x - 2)$, vì vậy $y$ và $z$ phải cùng chẵn hoặc cùng lẻ. Từ điều kiện (1) và điều kiện của đầu bài chỉ có thể $y - z = 6$. Từ đây có hai khả năng: $y = 8, z = 2$ và $y = 7, z = 1$. Từ (2) chỉ có thể $y = 1, z = 1$.

Thử lại ta có hai bộ nghiệm của phương trình là $x = 8, y = 7, z = 1$ và $x = 2, y = 1, z = 1$.

*Cách 3* *(của Nguyễn Duy Quân – 10N Hồng Quang, Hải Hưng)*. Viết phương trình đã cho dưới dạng

$$y^2 + 16 = z^2 + 8x. \tag{1}$$

Vì $x \ge y + 1$ và $z \ge 1$ nên từ (1) suy ra

$$\begin{aligned}
y^2 + 16 &\ge 1 + 8(y + 1) \\
\Leftrightarrow y^2 - 8y + 7 &\ge 0 \\
\Leftrightarrow (y - 1)(y - 7) &\ge 0 \\
\Rightarrow y \le 1 &\text{ hoặc } y \ge 7.
\end{aligned} \tag{2}$$

Vậy chỉ có thể $y = 1, 7, 8$.

- Nếu $y = 1$ hay $y = 7$ thì do (2) trở thành đẳng thức nên $z = 1$; thay vào (1) ta được tương ứng $x = 2$ và $x = 8$.
- Nếu $y = 8$ thì $x = 9$, thay vào (1) ta không được giá trị của $z$ thỏa mãn.

*Cách 4* *(của Trần Ngọc Toàn – 10CT Thái Phiên, Hải Phòng)*. Giải tương tự cách 3 bằng cách lập luận $y \le x - 1$ để đi đến điều kiện $(x - 2)(x - 8) \ge 0\dots$

Ngoài ra các bạn khác còn giải theo nhiều cách khác nữa.

### Bài 4/104

**Đề bài.** Cho một bảng vuông gồm $16$ ô vuông. Điền các số từ $1$ đến $15$ theo thứ tự vào các ô của bảng: điền từ hàng thứ $1$ đến hàng thứ tư, ô cuối cùng trống. Bây giờ thay đổi vị trí các số bằng cách mỗi lần đẩy số ở một ô lân cận (ô có chung cạnh) với ô trống vào ô trống. Hãy chứng minh dù ta thực hiện cách làm đó bao nhiêu lần thì cũng không bao giờ sắp xếp được các số theo thứ tự ngược lại (ô cuối trống).

**Lời giải** *(của Nguyễn Mạnh Hùng, 8CT ĐHSP Hà Nội)*. Ta tô màu các ô vuông bằng hai màu xen kẽ nhau. Chú ý là sau một lần dịch chuyển thì số được dịch chuyển sẽ chuyển sang ô khác màu với ô xuất phát. Vì vậy giả sử từ hình 1 chuyển được thành hình 2 thì mỗi số phải dịch chuyển một số lẻ lần. Do vậy tổng số lần dịch chuyển là lẻ. Nhưng như vậy sẽ không khớp với số lần dịch chuyển của ô trống, vì ô trống trở về vị trí cũ chỉ sau một số chẵn lần dịch chuyển. Vậy không bao giờ ta có vị trí các số như hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Bảng 4x4 điền các số từ 1 đến 15 theo thứ tự xuôi với ô cuối trống, tô màu xen kẽ bàn cờ">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Bảng 4x4 điền các số từ 15 đến 1 theo thứ tự ngược lại với ô cuối trống, tô màu xen kẽ bàn cờ">
  <figcaption>Hình 2</figcaption>
</figure>

### Bài 5/104

**Đề bài.** Cho dãy số $a_1, a_2, a_3, \dots$ thỏa mãn điều kiện $a_1 = 1$, $a_n = a_{n-1} + 1/a_{n-1}$. Hãy chứng minh

$$125 < a_{1964} + a_{1979} < 155.$$

**Lời giải.** Theo đầu bài ta có:

$$a_n^2 = a_{n-1}^2 + \frac{1}{a_{n-1}^2} + 2,$$

suy ra $a_{n-1}^2 + 3 \ge a_n^2 > a_{n-1}^2 + 2$ (và dấu $>$ chặt với mọi $n \ge 3$). Do đó ta được:

$$\begin{aligned}
a_1^2 + 3 &\ge a_2^2 > a_1^2 + 2 \\
a_2^2 + 3 &> a_3^2 > a_2^2 + 2 \\
&\cdots \\
a_{n-1}^2 + 3 &> a_n^2 > a_{n-1}^2 + 2.
\end{aligned}$$

Cộng tất cả các bất đẳng thức trên vế với vế ta được:

$$a_1^2 + 3(n - 1) > a_n^2 > a_1^2 + 2(n - 1) > 0$$

hay

$$\sqrt{a_1^2 + 3(n - 1)} > a_n > \sqrt{a_1^2 + 2(n - 1)}.$$

Ta có:

$$\begin{aligned}
77 > \sqrt{1 + 3\cdot 1963} > a_{1964} > \sqrt{1 + 2\cdot 1963} > 62, \tag{*} \\
78 > \sqrt{1 + 3\cdot 1978} > a_{1979} > \sqrt{1 + 2\cdot 1978} > 63. \tag{**}
\end{aligned}$$

Cộng (*) và (**) lại ta được:

$$125 < a_{1964} + a_{1979} < 155.$$

*(L.H.)*

### Bài 6/104

**Đề bài.** Trong không gian, cho một tứ giác ghềnh $ABCD$, điểm $E$ ở trên $BC$, $F$ ở trên $AD$ sao cho $AB, EF, CD$ cùng song song với một mặt phẳng.

a) Chứng minh rằng tồn tại một số $k > 0$ sao cho $EF < k\,AB + (1 - k)CD$.

b) Từ đó suy ra $EF < \max(AB, CD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Tứ giác ghềnh ABCD với E trên BC, F trên AD, I trên BD sao cho EI song song CD và FI song song AB">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.**

a) Từ $E$ kẻ $EI \parallel CD \Rightarrow CD \parallel (EIF) \Rightarrow AB \parallel (EIF)$. Do đó suy ra $AB \parallel FI$.

Nếu gọi $\dfrac{DI}{DB} = k$ thì ta có:

$$\frac{FI}{AB} = \frac{DI}{DB} = k \Rightarrow FI = k\cdot AB.$$

Đồng thời do $EI \parallel CD$ nên

$$\frac{IE}{CD} = \frac{BI}{DB} = \frac{DB - DI}{DB} = 1 - k \quad \text{hay} \quad IE = (1 - k)CD.$$

Vì $EF < FI + IE$ nên $EF < k\,AB + (1 - k)CD$.

b) Ta có:

$$EF < k\,AB + (1 - k)CD \le k\max(AB, CD) + (1 - k)\max(AB, CD) = \max(AB, CD).$$

*(L.H.)*

### Bài 7/104

**Đề bài.** Trong không gian cho một số hữu hạn điểm sao cho bốn điểm bất kỳ trong chúng là đỉnh của một tứ diện có thể tích không vượt quá $1$. Chứng minh rằng tất cả các điểm đã cho đều nằm trong một tứ diện có thể tích không vượt quá $27$.

**Lời giải.** Gọi $ABCD$ là một tứ diện có thể tích lớn nhất trong tất cả các tứ diện tạo thành từ bốn điểm bất kỳ trong các điểm đã cho. Từ các điểm $A, B, C, D$ lần lượt dựng các mặt phẳng $\alpha, \beta, \gamma, \delta$ song song với các mặt phẳng $BCD, CDA, DAB, ABC$. Vì các mặt phẳng $\alpha, \beta, \gamma, \delta$ song song với các mặt của tứ diện $ABCD$ nên các giao tuyến đôi một của chúng (tương ứng song song với các cạnh của tứ diện $ABCD$) cắt nhau và tạo thành tứ diện $A'B'C'D'$ đồng dạng với tứ diện $ABCD$ (hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Tứ diện A'B'C'D' ngoại tiếp tứ diện ABCD với A, B, C, D là trọng tâm các mặt của A'B'C'D'">
  <figcaption>Hình 4</figcaption>
</figure>

Ta chứng minh:

a) Tất cả các điểm đã cho đều nằm trong tứ diện $A'B'C'D'$.

b) Thể tích của tứ diện $A'B'C'D'$ không vượt quá $27$.

Thật vậy:

a) Một điểm $P$ bất kỳ trong tập hợp các điểm đã cho có tính chất: đường cao hạ từ $P$ xuống mặt $BCD$ không lớn hơn đường cao hạ từ $A$ xuống mặt đó. Điều này suy ra từ cách chọn tứ diện $ABCD$. Do đó $P$ nằm cùng phía với tứ diện $ABCD$ so với mặt phẳng $B'C'D'$ (qua $A$ và song song với $BCD$) ($P$ cũng có thể nằm trong mặt phẳng $B'C'D'$). Bằng cách lập luận tương tự ta thấy $P$ cũng nằm cùng phía với tứ diện $ABCD$ so với các mặt phẳng $C'D'A', D'A'B', A'B'C'$. Như thế $P$ nằm trong tứ diện $A'B'C'D'$.

b) Các mặt phẳng $ABA'B', ACA'C', ADA'D'$ cắt tương ứng $C'D', B'D', B'C'$ ở $E, G, H$ thì tam giác $EGH$ có các cạnh song song với các cạnh của tam giác $BCD$ cũng phải song song với các cạnh của tam giác $B'C'D'$. Các điểm $E, G, H$ là các điểm giữa của các cạnh tam giác $B'C'D'$, vì nếu trái lại giả sử chẳng hạn nếu $HC' < HB'$ thì $GD' < GB' \Rightarrow ED' < EC' \Rightarrow HB' < HC'$, mâu thuẫn! Từ đó suy ra $A$ là trọng tâm tam giác $B'C'D'$.

Ta có $AB / A'B' = AE / B'E = 1/3$.

Vậy hai tứ diện $ABCD$ và $A'B'C'D'$ đồng dạng với nhau theo tỷ số $1/3$. Vì thế thể tích $A'B'C'D'$ bằng $3^3 = 27$ lần thể tích $ABCD$. Theo đầu bài thể tích $ABCD$ không vượt quá $1$ nên thể tích $A'B'C'D'$ không vượt quá $27$. *(T.T.)*

### Bài 8/104

**Đề bài.** Gọi $G$ là tập hợp các giá trị $(x_1, x_2)$ thỏa mãn các điều kiện sau:

$$\begin{cases}
2x_1 + 3x_2 \le 6 \\
2x_1 + x_2 \le 4 \\
x_1 \ge 0,\; x_2 \ge 0.
\end{cases}$$

Hãy tìm giá trị nhỏ nhất của hàm $y = -2x_1 - x_2 + x_1^2$ trên miền $G$ nói trên.

**Lời giải** *(của các bạn Nguyễn Văn Tiện, Phí Ngọc Sơn, Nguyễn Duy Quân, Nguyễn Mạnh Hùng)*.

Từ bất đẳng thức thứ nhất ở đầu bài ta có:

$$x_2 \le 2 - \frac{2}{3}x_1 \quad \text{hay} \quad -x_2 \ge \frac{2}{3}x_1 - 2. \tag{1}$$

Như vậy, với mọi cặp $(x_1, x_2)$ thuộc $G$ ta có:

$$\begin{aligned}
y &= -2x_1 - x_2 + x_1^2 \ge x_1^2 - 2x_1 + \frac{2}{3}x_1 - 2 \\
  &= x_1^2 - \frac{4}{3}x_1 - 2 = \left(x_1 - \frac{2}{3}\right)^2 - 2 - \frac{4}{9} \\
  &= \left(x_1 - \frac{2}{3}\right)^2 - \frac{22}{9} \ge -\frac{22}{9},
\end{aligned}$$

do

$$\left(x_1 - \frac{2}{3}\right)^2 \ge 0. \tag{2}$$

Bất đẳng thức này chứng tỏ giá trị của hàm $y$ trên miền $G$ không nhỏ hơn $-22/9$.

Mặt khác, bất đẳng thức trở thành đẳng thức khi cả (1) và (2) đều là đẳng thức. Khi đó $x_1 = 2/3$ và $x_2 = 2 - \frac{2}{3}x_1$, nghĩa là $x_1 = 2/3$ và $x_2 = 14/9$.

Dễ dàng kiểm tra lại rằng cặp $(x_1 = 2/3,\; x_2 = 14/9)$ thỏa mãn các điều kiện nêu ở đầu bài, nghĩa là thuộc $G$.

Vậy giá trị nhỏ nhất của hàm $y$ trên miền $G$ đã cho là $-22/9$ (ứng với $x_1 = 2/3,\; x_2 = 14/9$).

*Ghi chú:* Bài toán trên thuộc lớp bài toán cực trị có tên gọi là «bài toán quy hoạch lồi». Các bài toán loại này thường có nhiều ứng dụng trong kinh tế và kỹ thuật. Trong trường hợp đã cho bài toán được giải tương đối đơn giản. Người ta đã nghiên cứu những phương pháp giải riêng cho từng trường hợp của bài toán tổng quát. *(T.T.)*

### Bài 9/104

**Đề bài.** Tìm tất cả các số tự nhiên $A$ sao cho khi ta nâng chữ số hàng đơn vị của $A$ lên lũy thừa bậc $4$ thì ta được chính số $A$.

**Lời giải.** Để tìm các số thỏa mãn tính chất nêu trong đầu bài ta chỉ việc tìm lũy thừa bậc $4$ của các số từ $1$ đến $9$ (cùng với $0$) và chọn những kết quả có chữ số hàng đơn vị bằng chính cơ số.

Kết quả ta tìm được ba số dương: $1$, $625$, $1296$ *(và $0$ nếu kể số tự nhiên bằng $0$)*.

### Bài 10/104

**Đề bài.** Cho $a_1, a_2, \dots, a_n$ là $n$ số dương và $S = a_1 + a_2 + \dots + a_n$. Chứng minh rằng

$$\frac{2S + a_1}{S + a_1} + \frac{2S + a_2}{S + a_2} + \dots + \frac{2S + a_n}{S + a_n} \ge \frac{3}{2}n.$$

**Lời giải** *(của bạn Nguyễn Văn Tiện, Ngô Duy Ninh và nhiều bạn khác)*.

Nếu $n = 1$ thì ta có đẳng thức đúng. Nếu $n > 1$ thì $S > a_i$ với mọi $i = 1, 2, \dots, n$. Từ đó: $4S + 2a_i > 3S + 3a_i$ hay

$$\frac{2S + a_i}{S + a_i} > \frac{3}{2}, \quad i = 1, 2, \dots, n.$$

Cộng $n$ bất đẳng thức này với nhau ta được:

$$\frac{2S + a_1}{S + a_1} + \frac{2S + a_2}{S + a_2} + \dots + \frac{2S + a_n}{S + a_n} > \frac{3}{2}n.$$

Đó là điều phải chứng minh.

Như vậy bất đẳng thức cần chứng minh trở thành đẳng thức khi và chỉ khi $n = 1$.

*Nhận xét:* Nhiều bạn có lời giải đúng nhưng trong chứng minh phải dùng bất đẳng thức Cô-si nên không gọn. *(T.T.)*
