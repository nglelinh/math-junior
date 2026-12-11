---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/122 – Bài 10/122)"
slug: "03-giai-bai-ky-truoc-122"
section: "Giải bài kỳ trước"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "4–10"
lang: vi
permalink: /thtt/125/03-giai-bai-ky-truoc-122/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/125/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/122

*Học sinh $A$ rất giỏi toán. Có lần thầy giáo đố $A$ đoán hai số nguyên dương, mà thầy đã viết bỏ trong phong bì dán kín, nhưng chỉ cho $A$ biết tổng bình phương hai số ấy. $A$ trả lời: «Em chịu, không đoán được». Thầy giáo cho biết thêm: «Hai số ấy có tổng lớn hơn $12$». Khi đó $A$ nói: «Em đoán ra rồi» và $A$ đưa ra kết quả đúng! Bạn hãy tìm hai số mà thầy giáo đố $A$, cần giải thích chặt chẽ lập luận của bạn.*

**Lời giải.** Gọi hai số phải tìm là $x$ và $y$. Lúc đầu thầy giáo cho $A$ biết tổng $S = x^2 + y^2$. Có những số $S'$ phân tích được theo cách duy nhất thành tổng bình phương của hai số tự nhiên, chẳng hạn $S' = 10$ ($= 1^2 + 3^2$), $S' = 25$ ($= 3^2 + 4^2$), v.v... Nếu thầy giáo cho $A$ một số $S'$ như vậy, hẳn $A$ sẽ tìm ra kết quả. Vì vậy, số $S$ đã cho phân tích được ít nhất theo hai cách thành tổng bình phương của hai số tự nhiên.

Nhưng khi thầy giáo cho biết $x + y > 12$ thì $A$ tìm ra kết quả. Điều đó có nghĩa rằng trong các cách phân tích số $S$ thành tổng bình phương hai số tự nhiên, có **đúng một** cách ứng với hai số có tổng lớn hơn $12$. Vì vậy mặc dù chúng ta không biết số $S$ mà thầy giáo đã cho $A$, nhưng do nhận xét vừa rồi, ta thấy rằng số $S$ cũng là tổng bình phương của hai số tự nhiên $a$ và $b$, với $a + b \le 12$.

Như vậy một mặt ta có $S = x^2 + y^2$, với $x$ và $y$ là hai số tự nhiên, $x + y \ge 13$. Từ đây suy ra:

$$S = x^2 + y^2 = \frac{1}{2}(x + y)^2 + \frac{1}{2}(x - y)^2 \ge \frac{1}{2}(x + y)^2 \ge \frac{169}{2}.$$

Vậy $S \ge 85$.

Mặt khác ta cũng có $S = a^2 + b^2$, với $a$ và $b$ là hai số tự nhiên, $a + b \le 12$. Do đó:

$$S = a^2 + b^2 = \frac{1}{2}(a + b)^2 + \frac{1}{2}(a - b)^2 \le 72 + \frac{1}{2}(a - b)^2.$$

Thành thử:

$$\frac{1}{2}(a - b)^2 + 72 \ge 85.$$

Từ đó suy ra (với giả thiết $a > b$):

$$a - b \ge 6.$$

Cùng với $a + b \le 12$, suy ra $b \le 3$.

- Với $b = 1$, từ $a + b \le 12$, $a^2 + b^2 \ge 85$, ta thấy chỉ có thể hoặc $a = 10$ hoặc $a = 11$. Nhưng các số $101$ ($= 10^2 + 1^2$), $122$ ($= 11^2 + 1^2$) chỉ phân tích được theo cách duy nhất thành tổng của hai số chính phương.
- Với $b = 2$, ta thấy chỉ có thể chọn hoặc $a = 9$, hoặc $a = 10$. Số $85 = 9^2 + 2^2$ còn có cách phân tích $85 = 6^2 + 7^2$, và không còn có cách phân tích khác nữa. Số $104 = 10^2 + 2^2$ không có cách phân tích khác thành tổng của hai số chính phương.
- Với $b = 3$, ta thấy chỉ có thể chọn $a = 9$. Nhưng số $90 = 9^2 + 3^2$ không có cách phân tích khác thành tổng của hai số chính phương.

Thành thử hai số phải tìm là $6$ và $7$.

---

## Bài 2/122

*Cho $2n$ số dương $a_1, a_2, \dots, a_n$, $b_1, b_2, \dots, b_n$ thỏa mãn các điều kiện:*

*i) $b_1 \le b_2 \le \dots \le b_n$.*

*ii) với mọi $k = 1, 2, \dots, n$, ta có $a_1^2 + a_2^2 + \dots + a_k^2 < b_1^2 + b_2^2 + \dots + b_k^2$.*

*Chứng minh rằng:*

*1) $a_1 + a_2 + \dots + a_n < b_1 + b_2 + \dots + b_n$;*

*2) $\displaystyle\sum_{1 \le i < j \le n} a_i a_j < \sum_{1 \le i < j \le n} b_i b_j$.*

**Lời giải.**

1) Ta chứng minh bằng quy nạp theo $k$ rằng:

$$a_1 + a_2 + \dots + a_k < b_1 + b_2 + \dots + b_k \quad (k \le n) \tag{1}$$

Quả vậy, với $k = 1$, do $a_1, b_1 > 0$ và $a_1^2 < b_1^2$, nên $a_1 < b_1$.

Giả sử $(1)$ đã đúng cho tới $k$, ta hãy chứng minh rằng nó cũng đúng cho $k + 1$ ($k + 1 \le n$). Ta có:

$$\sum_{i=1}^{k+1} a_i b_i \le \sqrt{\sum_{i=1}^{k+1} a_i^2} \, \sqrt{\sum_{i=1}^{k+1} b_i^2} < \sum_{i=1}^{k+1} b_i^2,$$

hay

$$0 < \sum_{i=1}^{k+1} b_i (b_i - a_i) \tag{2}$$

Mặt khác, do giả thiết quy nạp và do giả thiết i), ta có:

$$\begin{aligned}
0 &\le (b_2 - b_1)(b_1 - a_1) \\
0 &\le (b_3 - b_2)(b_1 - a_1 + b_2 - a_2) \\
&\;\;\vdots \\
0 &\le (b_{k+1} - b_k)(b_1 - a_1 + \dots + b_k - a_k).
\end{aligned}$$

Cộng các bất đẳng thức này cùng với $(2)$ thì được:

$$0 < b_{k+1} \left[ \sum_{i=1}^{k+1} (b_i - a_i) \right]$$

từ đó suy ra:

$$\sum_{i=1}^{k+1} a_i < \sum_{i=1}^{k+1} b_i.$$

*Nhận xét quan trọng:* Nếu ở điều kiện ii), thay các bất đẳng thức ngặt bằng các bất đẳng thức suy rộng $a_1^2 + a_2^2 + \dots + a_k^2 \le b_1^2 + b_2^2 + \dots + b_k^2$ ($1 \le k \le n$), thì lập luận trên chứng tỏ rằng ở kết luận 1), ta có $a_1 + a_2 + \dots + a_k \le b_1 + b_2 + \dots + b_k$ ($1 \le k \le n$).

2) Đặt $a'_1 = a_1, \dots, a'_{n-1} = a_{n-1}$, và lấy $a'_n > a_n$ sao cho:

$$a_1^2 + \dots + a_{n-1}^2 + {a'_n}^2 = {a'_1}^2 + {a'_2}^2 + \dots + {a'_n}^2 = b_1^2 + b_2^2 + \dots + b_n^2 \tag{3}$$

thì theo nhận xét trên, ta có:

$$a'_1 + a'_2 + \dots + a'_n \le b_1 + b_2 + \dots + b_n.$$

Hai vế bất đẳng thức đều dương, bình phương hai vế ta được:

$$\sum_{i=1}^{n} {a'_i}^2 + 2 \sum_{1 \le i < j \le n} a'_i a'_j \le \sum_{i=1}^{n} b_i^2 + 2 \sum_{1 \le i < j \le n} b_i b_j.$$

Vậy do $(3)$, ta suy ra:

$$\sum_{1 \le i < j \le n} a'_i a'_j \le \sum_{1 \le i < j \le n} b_i b_j.$$

Nhớ rằng $a'_i = a_i$ ($i = 1, 2, \dots, n - 1$), $a'_n > a_n$, nên:

$$\sum_{1 \le i < j \le n} a_i a_j < \sum_{1 \le i < j \le n} b_i b_j.$$

*P.Đ.C.*

---

## Bài 3/122

*Tìm tất cả các số nguyên tố có $3$ chữ số sao cho nếu ta thay đổi vị trí của các chữ số theo thứ tự bất kỳ ta vẫn có các số là những số nguyên tố.*

**Lời giải** *(của bạn Đặng Trường Sơn – 9 CT, ĐHTH Hà Nội)*:

Gọi số cần tìm là $\overline{abc}$, theo đầu bài $\overline{abc}, \overline{acb}, \overline{bac}, \overline{bca}, \overline{cab}, \overline{cba}$ đều là các số nguyên tố.

Ta nhận thấy rằng $a, b, c$ phải đồng thời lẻ và không có số nào chia hết cho $5$. Do đó $a, b, c$ chỉ có thể là một trong các số $1, 3, 7, 9$.

Hơn nữa ta thấy không thể $a = b = c$ vì nếu trái lại thì $\overline{abc} \vdots 3$. Do đó bộ $3$ số $(a, b, c)$ chỉ có thể là:

$$(1, 1, 3);\ (1, 1, 7);\ (1, 1, 9);\ (3, 3, 1);\ (3, 3, 7);\ (3, 3, 9);\ (7, 7, 1);\ (7, 7, 3);\ (7, 7, 9);\ (9, 9, 1);\ (9, 9, 3);\ (9, 9, 7);\ (1, 3, 7);\ (1, 3, 9);\ (1, 7, 9);\ (3, 7, 9).$$

Bằng phép thử trực tiếp (sử dụng các điều kiện chia hết cho $3, 7$ và $11$), ta có:

$$117 \vdots 3;\ 119 \vdots 7;\ 133 \vdots 7;\ 339 \vdots 3;\ 177 \vdots 3;\ 377 \vdots 13;\ 779 \vdots 19;\ 993 \vdots 3;\ 799 \vdots 17;\ 371 \vdots 7;\ 319 \vdots 11;\ 791 \vdots 7 \text{ và } 793 \vdots 13.$$

Còn các bộ số $(1, 1, 3)$; $(3, 3, 7)$; $(9, 9, 1)$ là thỏa mãn bài ra: hoán vị các chữ số ta sẽ có các số nguyên tố khác nhau.

*Ví dụ:* Đối với $(1, 1, 3)$, ta có các số: $113, 131, 311$. (Tương ứng với hai bộ còn lại là $337, 373, 733$ và $991, 919, 199$.)

---

## Bài 4/122

*Hãy tìm các bộ ba số nguyên $a, b, c$ sao cho hệ phương trình:*

$$\left\{
\begin{aligned}
ax^2 + bx + c &= 0 \qquad (1) \\
bx^2 + cx + a &= 26 \qquad (2) \\
cx^2 + ax + b &= -26 \qquad (3)
\end{aligned}
\right.$$

*có nghiệm nguyên.*

**Lời giải.** Cộng vế với vế của cả $3$ phương trình $(1), (2), (3)$ ta được:

$$(a + b + c)(x^2 + x + 1) = 0.$$

Nhưng do $x^2 + x + 1 = (x + 1/2)^2 + 3/4 > 0$ với mọi $x$ nên ta suy ra $a + b + c = 0$ $(*)$. Khi ấy rõ ràng $(1)$ có hai nghiệm là $1$ và $c/a$. Nhưng $1$ không phải là nghiệm của hệ vì không thỏa mãn $(2)$ và $(3)$. Vậy để hệ có nghiệm nguyên thì $c/a$ phải là nghiệm nguyên của hệ. Thay $x = c/a$ vào $(2)$ ta có:

$$b(c/a)^2 + c(c/a) + a = 26.$$

Kết hợp với $a + b + c = 0$, ta được:

$$a^3 - 26a^2 = c^3 \tag{4}$$

Do $c = ax$ nên $c^3 = a^3 x^3$, thay vào $(4)$ ta được:

$$a^3 - 26a^2 = a^3 x^3 \iff a^3(1 - x^3) = 26a^2 \implies a = \frac{26}{1 - x^3} \tag{5}$$

Vì $a$ và $x$ là nguyên nên $26 \vdots (1 - x^3)$. Vậy $1 - x^3 \in \{-1;\, 1;\, -2;\, 2;\, -13;\, 13;\, -26;\, 26\}$. Vậy $x^3$ chỉ có thể nhận các giá trị $0, -1, 27 \implies x$ nhận các giá trị nguyên là $-1, 0, 3$. Thay giá trị của $x$ vào $(5)$, và $x = c/a$, kết hợp với điều kiện $(*)$ ta nhận được các bộ $(a, b, c)$ tương ứng với giá trị của $x$ là $(13, 0, -13)$; $(26, -26, 0)$ và $(-1, 4, -3)$. Thay các giá trị tương ứng của $a, b, c$ tìm được vào hệ ta thấy thỏa mãn.

Vậy các bộ $3$ số nguyên $(a, b, c)$ thỏa mãn yêu cầu đầu bài là $(13, 0, -13)$; $(26, -26, 0)$ và $(-1, 4, -3)$.

*L.T.H.*

---

## Bài 5/122

*Lấy $9$ chữ số $1, 2, \dots, 9$ viết thành bốn số có $2$ hoặc $3$ chữ số sao cho chúng lập thành các cặp số có tích bằng nhau:*

$$\overline{ab} \times \overline{cd} = \overline{xyz} \times \overline{uv} \tag{*}$$

*Cho biết cách viết ứng với giá trị của tích ở mỗi vế của $(*)$ lớn nhất là:*

$$98 \times 76 = 532 \times 14 \ (= 7448)$$

*Hãy tìm tất cả các cách viết ứng với giá trị của tích có chữ số hàng đơn vị là $6$.*

**Lời giải.** Để chữ số hàng đơn vị của tích bằng $6$ thì $(b, d)$ cũng như $(z, v)$ mỗi cặp phải nhận một trong các cặp giá trị sau: $(1, 6)$, $(2, 3)$, $(2, 8)$, $(4, 9)$, $(7, 8)$.

Ta xét tất cả các trường hợp ứng với giá trị của $(b, d)$ và $(z, v)$:

1) $(1, 6)$ và $(2, 3)$
2) $(1, 6)$ và $(2, 8)$
3) $(1, 6)$ và $(4, 9)$
4) $(1, 6)$ và $(7, 8)$
5) $(2, 3)$ và $(4, 9)$
6) $(2, 3)$ và $(7, 8)$
7) $(2, 8)$ và $(4, 9)$
8) $(4, 9)$ và $(7, 8)$

- Trường hợp thứ nhất không thể có vì khi đó $\overline{xyz} \times \overline{uv} \ge \min(\overline{4yz} \times \overline{5v},\, \overline{5yz} \times \overline{4v}) > 7448$ (tích lớn nhất).
- Trường hợp thứ hai không thể có vì khi đó $\overline{xyz} \times \overline{uv} \ge \min(\overline{3yz} \times \overline{4v},\, \overline{4yz} \times \overline{3v}) > 7448$.
- Trường hợp thứ ba không thể có vì khi đó $\overline{xyz} \times \overline{uv} \ge \min(356 \times 21,\, 351 \times 26,\, 256 \times 31,\, 251 \times 36) > 7448$.
- Chứng minh tương tự, sẽ thấy trường hợp thứ tư không thể có.
- Xét trường hợp $(b, d)$, $(z, v)$ nhận các cặp giá trị $(2, 3)$, $(4, 9)$. Vì $\overline{16z} \times \overline{5v}$, $\overline{15z} \times \overline{6v}$, $\overline{65z} \times \overline{1v}$ đều lớn hơn $7448$, nên chỉ có thể $x = 5$, $u = 1$, $y = 6$. Thử trực tiếp ta thấy $(*)$ không thỏa mãn.
- Trường hợp $(b, d)$, $(z, v)$ nhận các cặp giá trị $(2, 3)$, $(7, 8)$. $(a, c)$ phải nhận cặp $(9, 6)$, vì nếu nhận cặp nhỏ hơn thì $\overline{ab} \times \overline{cd} < 6000$, mà $\overline{xyz} \times \overline{4v} \ge \min(152 \times 43,\, 153 \times 42) > 6000$. $x$ phải bằng $1$, vì nếu không thì $\overline{xyz} \times \overline{uv} > 7448$. Còn lại $(y, u)$ nhận cặp $(5, 4)$. Các trường hợp có thể của $\overline{ab} \times \overline{cd}$ là:
  $$92 \times 63 = 5796, \quad 93 \times 62 = 5766, \quad 97 \times 68 = 6596, \quad 98 \times 67 = 6566.$$
  Các trường hợp có thể của $\overline{xyz} \times \overline{uv}$ là:
  $$158 \times 47 = 7426, \quad 152 \times 43 = 6536, \quad 153 \times 42 = 6426, \quad 143 \times 52 = 7436.$$
  Như vậy không có trường hợp nào thỏa mãn $\overline{ab} \times \overline{cd} = \overline{xyz} \times \overline{uv}$.
- Trường hợp $(b, d)$, $(z, v)$ nhận các cặp giá trị $(2, 8)$, $(4, 9)$. Tương tự trường hợp trên, chứng minh được $(a, c)$ nhận cặp $(6, 7)$, $x = 1$, $(y, u)$ nhận cặp $(5, 3)$. Phép thử trực tiếp cho ta nghiệm:
  $$64 \times 79 = 158 \times 32 \ (= 5056).$$
- Trường hợp $(b, d)$, $(z, v)$ nhận các cặp giá trị $(4, 9)$, $(7, 8)$. Dễ chứng minh được $(a, c)$ nhận cặp $(5, 6)$, $x = 1$, $(y, u)$ nhận cặp $(3, 2)$. Phép thử trực tiếp cho ta hai nghiệm:
  $$54 \times 69 = 138 \times 27 \ (= 3726); \qquad 58 \times 67 = 134 \times 29 \ (= 3886).$$

Tóm lại có ba cách viết để tích mỗi vế đẳng thức $(*)$ có chữ số hàng đơn vị bằng $6$.

*Nhận xét:* Các bạn Phạm Thanh Phương và Đỗ Quang Đại, Trần Thanh Trúc, Bùi Hoàng Quân (chuyên toán ĐHSP 1 Hà Nội); Lương Anh Tuấn (11P2 Võ Thị Sáu, TP. HCM); Tô Thành Tuấn (7A4 – 279, TP. HCM); Nguyễn Anh Tuấn A (11 Thăng Long, Hà Nội) có lời giải tương đối tốt.

---

## Bài 6/122

*(Nguyên bản in nhầm là Bài 6/112.)*

*Trên đường tròn đường kính $AB$ ta lấy hai điểm $M$ và $N$ phân biệt. Gọi $E, F$ theo thứ tự là hình chiếu của $M$ và $N$ trên $AN$ và $AM$. Chứng minh $EF \perp AB$.*

**Lời giải.** Ta loại trừ các trường hợp làm cho đầu bài toán vô nghĩa; đó là trường hợp $M$ hoặc $N$ trùng với $A$ và trường hợp góc $MAN$ bằng $90^\circ$. Nếu $M$ hoặc $N$ trùng với $B$ thì kết quả là hiển nhiên, nên ta giả sử $M$ và $N$ không trùng với $B$.

Sau khi vẽ hình, các bạn dễ chứng minh được bốn điểm $M, N, E, F$ nằm trên cùng một đường tròn. Từ đó có:

$$\widehat{AFE} = \widehat{ANM}.$$

Mặt khác

$$\widehat{ANM} = \widehat{ABM}$$

vì cùng chắn cung $AM$ của đường tròn cho trước. Vậy:

$$\widehat{AFE} = \widehat{ABM}.$$

Vì $AF \perp BM$, nên suy ra $EF \perp AB$ (đpcm).

*Nhận xét:* Nếu trình bày chứng minh chi tiết thì phải xét ba trường hợp, trong mỗi trường hợp hình vẽ có đặc thù riêng; đó là các trường hợp:

- $M$ và $N$ cùng phía với nhau đối với $AB$,
- $M$ và $N$ khác phía nhau đối với $AB$ và $\widehat{MAN} < 90^\circ$,
- $\widehat{MAN} > 90^\circ$.

Nhiều bạn trình bày chứng minh chi tiết, nhưng xét thiếu trường hợp; hoặc chỉ vẽ ngẫu nhiên vị trí của $M$ và $N$ rồi chứng minh, song ngôn ngữ của chứng minh không phù hợp với hình vẽ trong trường hợp khác. Bạn Võ Đại Hoài Đức (9A1 Hà Huy Tập, quận Bình Thạnh, TP. Hồ Chí Minh) có lời giải hoàn chỉnh.

---

## Bài 7/122

*Cho góc $\widehat{xOy} = 90^\circ$. Một hình chữ nhật $OABC$ có chu vi không đổi, thay đổi sao cho các cạnh $OA, OC$ của nó luôn nằm trên các tia $Ox$ và $Oy$. Chứng minh rằng đường thẳng đi qua $B$ và vuông góc với $AC$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/125/figures/fig-03-bai7-122.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 7/122">
</figure>

**Lời giải.** Dựng hình vuông $OPQR$ có cạnh bằng nửa chu vi (không đổi) của hình chữ nhật $OABC$ và có $P, R$ nằm tương ứng trên $Ox, Oy$. Ta chứng minh đường thẳng đi qua $B$ và vuông góc với $AC$ luôn đi qua $Q$, tức là chứng minh $BQ \perp AC$. Thật vậy, giả sử $CB$ cắt $PQ$ ở $D$, ta dễ dàng chứng minh được hai tam giác $BDQ$ và $ABC$ bằng nhau. Vậy ta có:

$$\widehat{BQD} = \widehat{ACB}.$$

Vì $QD \perp CB$ nên $BQ \perp AC$ (đpcm).

*P.Q.G.*

---

## Bài 8/122

*Một điểm $C$ chuyển động trên đường tròn đường kính $AB$. Kẻ $CD \perp AB$. Gọi $(v_1)$ là đường tròn tiếp xúc với $DA, CD$ và cung $AC$, $(v_2)$ là đường tròn tiếp xúc với $DB, CD$ và cung $CB$. Các đường tròn $(v_1), (v_2)$ tiếp xúc với $AB$ tại $E_1, E_2$. Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $CE_1E_2$. Chứng minh rằng $CI$ luôn luôn đi qua $1$ điểm cố định.*

**Lời giải** *(của Đặng Trường Sơn – ĐHTH Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/125/figures/fig-03-bai8-122.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 8/122">
</figure>

Ta sẽ chứng minh $CI$ là phân giác của góc $ACB$, từ đó sẽ suy ra $CI$ đi qua điểm cố định $F$ là điểm giữa cung $AB$ khác phía với $C$.

Gọi $O_1, r_1$; $O_2, r_2$ và $O, R$ tương ứng là các cặp tâm và bán kính của $(v_1)$, $(v_2)$ và đường tròn có đường kính $AB$. Ta có:

$$OO_2^2 = OE_2^2 + O_2E_2^2$$

tức là:

$$(R - r_2)^2 = (AD + r_2 - R)^2 + r_2^2$$

hay

$$(AD + r_2)^2 = 2R \cdot AD.$$

Vậy ta có: $AE_2^2 = AB \cdot AD = AC^2 \implies$ tam giác $AE_2C$ cân $\implies \widehat{ACD} + \widehat{DCE_2} = \widehat{AE_2C} = \widehat{E_2BC} + \widehat{E_2CB}$. Nhưng $\widehat{ACD} = \widehat{E_2BC}$ nên $\widehat{DCE_2} = \widehat{E_2CB}$ hay:

$$\widehat{E_2CB} = \frac{\widehat{BCD}}{2} = \frac{\widehat{A}}{2} \tag{1}$$

Hoàn toàn tương tự ta có thể chứng minh $\widehat{ACE_1} = \widehat{E_1CD}$ hay:

$$\widehat{ACE_1} = \frac{\widehat{B}}{2} \tag{2}$$

Ta có:

$$\widehat{ICA} = \widehat{ACE_1} + \widehat{E_1CI} \tag{3}$$

Nhưng $\widehat{E_1CI} = 90^\circ - \widehat{CIE_1}/2 = 90^\circ - \widehat{CE_2E_1} = 90^\circ - (\widehat{E_2CB} + \widehat{B})$. Do $(1)$:

$$\widehat{E_1CI} = 90^\circ - \left(\frac{\widehat{A}}{2} + \widehat{B}\right) \tag{4}$$

Do $(2)$ và $(4)$ nên $(3)$ cho ta:

$$\widehat{ICA} = \frac{\widehat{B}}{2} + 90^\circ - \left(\frac{\widehat{A}}{2} + \widehat{B}\right) = 90^\circ - \frac{\widehat{A} + \widehat{B}}{2} = 45^\circ.$$

Từ đó suy ra điều phải chứng minh.

*L.T.H.*

---

## Bài 9/122

*Cho tam giác đều $ABC$. $D$ là một điểm bất kỳ nằm ngoài mặt phẳng của tam giác $ABC$. Chứng minh rằng:*

*1) Từ ba đoạn thẳng $DA, DB, DC$ có thể dựng được một tam giác $(T)$ nào đó.*

*2) Hai tam giác $(T)$ và $(T')$ có diện tích bằng nhau, trong đó $(T')$ đóng vai trò của tam giác $(T)$ ứng với điểm $D'$, đối xứng với điểm $D$ qua tâm $O$ của tam giác đều $ABC$.*

**Lời giải.**

1) **Cách 1.** Qua đỉnh $B$ ta dựng tia $Bx$ sao cho $\widehat{DBx} = \widehat{ABC} = 60^\circ$ và $\widehat{ABx} = \widehat{DBC}$. Điều này bao giờ cũng có thể thực hiện được bởi vì với tia đó ta sẽ có góc tam diện $B(DAx)$ bằng góc tam diện $B(ADC)$. (Dễ thấy rằng quay góc $180^\circ$ xung quanh đường phân giác $Bp$ của góc $\widehat{ABD}$ thì góc tam diện $B(DAx)$ sẽ đến trùng với góc tam diện $B(ADC)$.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/125/figures/fig-03-bai9-122.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 9/122">
</figure>

Sau đó trên tia $Bx$ ta lấy điểm $E$ sao cho $BE = BD$: thế thì $BDE$ là một tam giác đều và do đó $DE = DB$, đồng thời ta được $\triangle BAE = \triangle BCD$ (c.g.c) và do đó $EA = DC$. Tam giác $DAE$ là tam giác $(T)$ cần tìm, có ba cạnh bằng $DA, DB, DC$. *Cách giải này là của Bùi Hoàng Quân – Lớp 11CT ĐHSP Hà Nội 1.*

Sau đây là hai cách giải khác.

**Cách 2** *(Đặng Trường Sơn – 11CT ĐHTH Hà Nội)*:

Trên các tia $[DA)$, $[DB)$ và $[DC)$ ta lấy các điểm $A', B'$ và $C'$ sao cho $DA \cdot DA' = DB \cdot DB' = DC \cdot DC' = 1$. Dễ thấy rằng các cặp tam giác sau đây là đồng dạng: $DBC$ và $DC'B'$; $DCA$ và $DA'C'$; $DAB$ và $DB'A'$. Từ đó suy ra:

$$B'C' = \frac{BC}{DB \cdot DC} = \frac{BC \cdot DA}{DA \cdot DB \cdot DC}, \qquad C'A' = \frac{CA \cdot DB}{DA \cdot DB \cdot DC}, \qquad A'B' = \frac{AB \cdot DC}{DA \cdot DB \cdot DC}.$$

Do đó ta được:

$$\frac{DA}{B'C'} = \frac{DB}{C'A'} = \frac{DC}{A'B'}.$$

Các hệ thức này chứng tỏ rằng các cạnh $B'C', C'A'$ và $A'B'$ của tam giác $A'B'C'$ tỉ lệ với $DA, DB, DC$ và như vậy thì từ ba đoạn thẳng $DA, DB, DC$ ta luôn luôn dựng được một tam giác $(T)$ nào đó, đồng dạng với tam giác $A'B'C'$.

**Cách 3.** Chiếu vuông góc điểm $D$ lên mặt phẳng của tam giác đều $ABC$: $DP \perp (ABC)$. Trong mặt phẳng của tam giác đều $ABC$, dễ dàng chứng minh được rằng từ ba đoạn thẳng $PA, PB, PC$ luôn luôn dựng được một tam giác (chẳng hạn, sử dụng phép quay góc $60^\circ$ xung quanh điểm $B$, biến tam giác $BCP$ thành tam giác $BAQ$; thế thì $PQ = PB$, $QA = PC$ và $PAQ$ là tam giác có các cạnh bằng $PA, PB, PC$). Sau đó, chỉ việc áp dụng định lý Pi-ta-go vào các tam giác vuông $PDA, PDB$ và $PDC$ ta có ngay đ.p.c.m (mỗi đoạn thẳng $DA, DB, DC$ có độ dài nhỏ hơn tổng các độ dài của hai đoạn kia).

2) Gọi $D'$ là điểm đối xứng của điểm $D$ qua tâm $O$ của tam giác đều $ABC$ và đặt $DA = a$, $DB = b$, $DC = c$; $D'A = a'$, $D'B = b'$, $D'C = c'$.

Áp dụng định lý (thứ nhất) về đường trung tuyến vào các tam giác $DAA', DBB'$ và $DCC'$, ta có ngay các hệ thức sau:

$$\text{(i)} \quad a^2 + {a'}^2 = b^2 + {b'}^2 = c^2 + {c'}^2 \ (= 2OD^2 + 2R^2),$$

trong đó $R$ là bán kính đường tròn ngoại tiếp tam giác đều $ABC$. Mặt khác, gọi $A'$ là điểm đối xứng của điểm $A$ qua tâm $O$ của tam giác đều $ABC$; thế thì $A'$ cũng là đối xứng của $O$ qua cạnh $BC$. Áp dụng định lý về đường trung tuyến vào ba tam giác $DAA', DBC$ và $DOA'$, sau khi tính toán và rút gọn ta được hệ thức:

$$a^2 + b^2 + c^2 = 3(OD^2 + R^2).$$

Cũng có thể suy ra hệ thức trên nhanh chóng hơn bằng cách tính:

$$\begin{aligned}
a^2 + b^2 + c^2 &= \overrightarrow{DA}^2 + \overrightarrow{DB}^2 + \overrightarrow{DC}^2 \\
&= 3\overrightarrow{DO}^2 + \overrightarrow{OA}^2 + \overrightarrow{OB}^2 + \overrightarrow{OC}^2 + 2\overrightarrow{DO}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}) \\
&= 3(DO^2 + R^2), \qquad \text{vì } \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \vec{0}.
\end{aligned}$$

Cũng tính tương tự như trên, ta được kết quả:

$$\text{(ii)} \quad a^2 + b^2 + c^2 = {a'}^2 + {b'}^2 + {c'}^2 \ (= 3OD^2 + 3R^2).$$

Từ các hệ thức (i) và (ii), dễ dàng suy ra các hệ thức sau:

$$a^4 + b^4 + c^4 = {a'}^4 + {b'}^4 + {c'}^4,$$

$$b^2 c^2 + c^2 a^2 + a^2 b^2 = {b'}^2 {c'}^2 + {c'}^2 {a'}^2 + {a'}^2 {b'}^2.$$

Từ đó suy ra:

$$\begin{aligned}
&(b^2 + c^2 - a^2)a^2 + (c^2 + a^2 - b^2)b^2 + (a^2 + b^2 - c^2)c^2 \\
&\quad = ({b'}^2 + {c'}^2 - {a'}^2){a'}^2 + ({c'}^2 + {a'}^2 - {b'}^2){b'}^2 + ({a'}^2 + {b'}^2 - {c'}^2){c'}^2.
\end{aligned}$$

Hay là, viết cho gọn hơn thì như sau:

$$\text{(iii)} \quad \sum (b^2 + c^2 - a^2)a^2 = \sum ({b'}^2 + {c'}^2 - {a'}^2){a'}^2.$$

Vế trái và vế phải hệ thức (iii) này theo thứ tự biểu thị $16S^2$ và $16{S'}^2$ trong đó $S, S'$ là diện tích của các tam giác $(T)$ và $(T')$ (tương ứng với các điểm $D$ và $D'$ đối xứng nhau qua $O$ của tam giác đều $ABC$). Vậy $S = S'$ (đ.p.c.m).

*N.Đ.P.*

---

## Bài 10/122

*Chứng minh rằng từ $C_{2n}^n$ người tùy ý bao giờ ta cũng có thể chọn ra được $n + 1$ người hoặc đôi một quen biết nhau, hoặc đôi một không quen biết nhau.*

*(Trong đề bài in trong số báo 122, có đề bài in $C_{2n}^n$ thành $C_2^n$: có thể là do rụng chữ trong khi in. Vậy bài này không tính làm bài thi giải toán.)*

**Lời giải.** Với $a, b$ là hai số tự nhiên lớn hơn $1$ tùy ý, ta đặt $N(a, b)$ là số tự nhiên nhỏ nhất sao cho từ $N(a, b)$ người tùy ý bao giờ cũng có thể chọn được hoặc $a$ người đôi một quen biết nhau, hoặc $b$ người đôi một không quen biết nhau. Ta chứng minh bất đẳng thức:

$$N(a, b) \le N(a - 1, b) + N(a, b - 1) \tag{1}$$

với $a, b$ là hai số tự nhiên lớn hơn $2$.

Muốn vậy ta chứng minh: từ một tập hợp $S$ gồm $N(a - 1, b) + N(a, b - 1)$ người tùy ý bao giờ cũng chọn được hoặc $a$ người đôi một quen biết nhau, hoặc $b$ người đôi một không quen biết nhau. Ta chọn một người $A$ bất kỳ trong tập hợp $S$ và chia số người còn lại thành hai nhóm:

$$S_A = \{ x \in S,\ x \text{ quen biết } A \}, \qquad \overline{S}_A = \{ x \in S,\ x \text{ không quen } A \}.$$

Vì $|S_A| + |\overline{S}_A| = N(a - 1, b) + N(a, b - 1) - 1$, nên: hoặc $|S_A| \ge N(a - 1, b)$, hoặc $|\overline{S}_A| \ge N(a, b - 1)$.

- a) Nếu $|S_A| \ge N(a - 1, b)$ thì trong nhóm $S_A$ hoặc tìm được $b$ người đôi một không quen biết nhau, hoặc tìm được $a - 1$ người đôi một quen biết nhau; trong trường hợp thứ hai ta bổ sung $A$ vào nhóm $a - 1$ người quen biết nhau trong $S_A$ sẽ được $a$ người quen biết nhau trong $S$.
- b) Nếu $|\overline{S}_A| \ge N(a, b - 1)$ thì trong nhóm $\overline{S}_A$ hoặc tìm được $a$ người đôi một quen biết nhau, hoặc tìm được $b - 1$ người đôi một không quen biết nhau; trong trường hợp thứ hai ta bổ sung $A$ vào nhóm $b - 1$ người không quen biết nhau trong $\overline{S}_A$ sẽ được $b$ người không quen biết nhau trong $S$.

Bất đẳng thức $(1)$ được chứng minh xong.

Bây giờ ta chứng minh:

$$N(a, b) \le C_{a + b - 2}^{a - 1} \tag{2}$$

Ta chứng minh $(2)$ bằng quy nạp theo tổng $a + b$.

Trước hết ta có nhận xét:

$$N(2, b) = b, \quad C_b^1 = b; \qquad N(a, 2) = a, \quad C_a^{a - 1} = a.$$

Như vậy có thể viết $N(2, b) \le C_b^1$, $N(a, 2) \le C_a^{a - 1}$, tức là bất đẳng thức $(2)$ đúng với mọi $a, b$ mà một trong hai số đó bằng $2$. Từ nhận xét trên ta có ngay với $a + b = 4$ và $a + b = 5$ thì $(2)$ luôn đúng.

Bây giờ giả sử bất đẳng thức $(2)$ đã đúng với mọi $a, b$ mà $a + b = k - 1$, ta chứng minh $(2)$ cũng đúng với mọi $a, b$ mà $a + b = k$. Thật vậy, với $a$ và $b$ là hai số tự nhiên mà $a + b = k$ và $a, b \ge 3$ thì ta đã có bất đẳng thức $(1)$:

$$N(a, b) \le N(a - 1, b) + N(a, b - 1).$$

Theo giả thiết quy nạp ta có:

$$N(a - 1, b) \le C_{a + b - 3}^{a - 2}, \qquad N(a, b - 1) \le C_{a + b - 3}^{a - 1}$$

$$\implies N(a, b) \le C_{a + b - 3}^{a - 2} + C_{a + b - 3}^{a - 1} = C_{a + b - 2}^{a - 1}$$

tức là $(2)$ đúng với $a, b \ge 3$ và $a + b = k$. Với $a = 2$ hoặc $b = 2$ thì $(2)$ đúng như đã nhận xét ở trên. Vậy $(2)$ đúng với mọi $a, b$ mà $a + b = k$.

Bài toán của ta là trường hợp đặc biệt khi $a = b = n + 1$, khi đó $(2)$ cho ta:

$$N(n + 1, n + 1) \le C_{2n}^n.$$

Vì từ $N(n + 1, n + 1)$ người tùy ý bao giờ cũng chọn ra được $n + 1$ người hoặc đôi một quen biết nhau, hoặc đôi một không quen biết nhau, nên với một tập hợp tùy ý số người không ít hơn $N(n + 1, n + 1)$ gồm $C_{2n}^n$ người, cũng phải chọn ra được ít nhất $n + 1$ người hoặc đôi một quen biết nhau, hoặc đôi một không quen biết nhau.

*P.Q.G.*

---

## Danh sách học sinh gửi lời giải các bài toán ra trong số báo 122

Kỳ báo này tòa soạn ghi nhận **38 học sinh** gửi lời giải từ gần 20 tỉnh, thành phố và các khối chuyên toán trên cả nước: các khối chuyên toán Đại học Tổng hợp Hà Nội (Đặng Trường Sơn) và Đại học Sư phạm Hà Nội 1 (Bùi Hoàng Quân, Trần Tuấn Hiệp, Trần Thanh Trúc, Phạm Thanh Phương, Đỗ Quang Đại), cùng các bạn đến từ Hà Nội, TP. Hồ Chí Minh, Vĩnh Phú, Hà Bắc, Quảng Ninh, Hà Sơn Bình, Hải Phòng, Thái Bình, Thanh Hóa, Quảng Nam – Đà Nẵng, Nghĩa Bình, Gia Lai – Kon Tum, Phú Khánh, Đồng Nai, Sông Bé, Tiền Giang, Bến Tre, Hậu Giang và 2 bạn ghi chưa đủ địa chỉ.
