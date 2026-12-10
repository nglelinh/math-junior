---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/133 – Bài 10/133)"
slug: "03-giai-bai-ky-truoc-133"
section: "Giải bài kỳ trước"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "4–9"
lang: vi
permalink: /thtt/136/03-giai-bai-ky-truoc-133/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 136, tr. 4)</figcaption>
</figure>

## Bài 1/133

**Đề bài.** $n$ đội bóng tranh giải, mỗi đội đấu một trận với mỗi đội khác. Đội thắng được $2$ điểm, đội hòa được $1$ điểm, đội thua được $0$ điểm. Nếu hai đội có cùng tổng số điểm thì được xếp hạng trên dưới theo một tiêu chuẩn nào đó. Kết quả là: đội xếp thứ nhất được $8$ điểm, đội xếp thứ hai được $6$ điểm, đội xếp thứ ba được $5$ điểm, các đội còn lại có số điểm khác nhau.

Hỏi số đội đã tham gia và số điểm của mỗi đội còn lại.

*Lời giải (của Phan Đức Bảo – 11 E An Nhơn 2, Nghĩa Bình).*

Tổng số điểm của $n$ đội bóng là $n(n - 1)$. Các đội còn lại, ngoài ba đội đứng đầu, có tổng số điểm trong các trận đấu với nhau là $(n - 3)(n - 4)$. Ta có:

$$\begin{cases}
n(n - 1) - 19 \ge (n - 3)(n - 4) \\
n(n - 1) - 19 < 5(n - 3)
\end{cases}
\iff
\begin{cases}
n \ge 6 \\
0 < n < 3 + \sqrt{13}.
\end{cases}$$

Vậy $n = 6$.

Ba đội còn lại có số điểm là $30 - 19 = 11$. Do có số điểm khác nhau nên số điểm của ba đội là $5, 4, 2$.

Tóm lại có $6$ đội bóng tham gia giải và số điểm của các đội lần lượt là $8, 6, 5, 5, 4, 2$.

*Đ.B.K.*

---

## Bài 2/133

**Đề bài.** Tìm nghiệm nguyên của phương trình

$$x(x^2 + y) + y(x - y^2) + x^2(y + 1) - y^2(x - 1) = 1964^{20}.$$

*Lời giải.* Dễ dàng biến đổi vế trái phương trình thành tích ba số hạng:

$$(x + y)(x + y)(x - y + 1).$$

Nếu $x, y$ nguyên thì $(x + y)$ và $(x - y + 1)$ nguyên, tổng hai số đó bằng $2x + 1$ là số lẻ nên hai số đó có tính chẵn lẻ khác nhau.

Như vậy, để tìm nghiệm nguyên của phương trình, ta phân tích $1964^{20}$ thành ba số nguyên, trong đó có hai số bằng nhau và có tính chẵn lẻ khác số thứ $3$. Vì khi phân tích $1964$ ra thừa số nguyên tố ta được:

$$1964 = 2 \cdot 2 \cdot 491$$

nên chỉ có thể phân tích $1964^{20}$ thỏa mãn yêu cầu trên theo các cách sau:

$$(1)\;\begin{cases}
x + y = 2^{20} \cdot 491^m \\
x - y + 1 = 491^{20 - 2m}
\end{cases} \quad (m = 0, 1, \dots, 10)$$

$$(2)\;\begin{cases}
x + y = -2^{20} \cdot 491^m \\
x - y + 1 = 491^{20 - 2m}
\end{cases} \quad (m = 0, 1, \dots, 10)$$

$$(3)\;\begin{cases}
x + y = 491^m \\
x - y + 1 = 491^{20 - 2m} \cdot 2^{40}
\end{cases} \quad (m = 0, 1, \dots, 10)$$

$$(4)\;\begin{cases}
x + y = -491^m \\
x - y + 1 = 491^{20 - 2m} \cdot 2^{40}
\end{cases} \quad (m = 0, 1, \dots, 10).$$

Giải các hệ phương trình trên (là công việc quá đơn giản) ta sẽ được $44$ nghiệm nguyên của phương trình đã cho.

*P.Q.G.*

---

## Bài 3/133

**Đề bài.** Tìm ba chữ số tận cùng của số

$$1983^{1984^{1985^{\cdot^{\cdot^{\cdot^{2000}}}}}}.$$

*Lời giải (của Nguyễn Tiến Dũng, $A_0 10$ ĐHTH Hà Nội).*

Vì $1985$ là một số lẻ và chia hết cho $5$ nên

$$N = 1985^{1986^{\cdot^{\cdot^{\cdot^{2000}}}}} = 5(2k + 1) \quad (k \in \mathbb{N}).$$

Suy ra

$$\begin{aligned}
M = 1984^N &= 1984^{5(2k + 1)} = (2000 - 16)^{5(2k + 1)} \\
&\equiv (-16)^{5(2k + 1)} \equiv (-1)^{2k + 1} \equiv -1 \pmod{25}.
\end{aligned}$$

Vì $1984 \vdots 4$, nên $M \equiv 24 \pmod{100}$, hay

$$1984^{1985^{\cdot^{\cdot^{\cdot^{2000}}}}} = 100h + 24 \quad (h \in \mathbb{N}).$$

Ta có:

$$1983^{1984^{\cdot^{\cdot^{\cdot^{2000}}}}} = 1983^{100h + 24} \equiv 17^{100h + 24} \pmod{1000}.$$

Ta thấy rằng

$$\begin{aligned}
17^2 &\equiv 289 \pmod{1000} \\
17^4 &\equiv 521 \pmod{1000} \\
17^8 &\equiv 441 \pmod{1000} \\
17^{16} &\equiv 481 \pmod{1000} \\
17^{20} &\equiv 601 \pmod{1000}
\end{aligned}$$

nên:

$$\begin{aligned}
17^{100h} &\equiv 1 \pmod{1000} \tag{1} \\
17^{24} &\equiv 121 \pmod{1000}. \tag{2}
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra

$$1983^{1984^{\cdot^{\cdot^{\cdot^{2000}}}}} \equiv 121 \pmod{1000},$$

tức là ba chữ số tận cùng của số đó là $121$.

*N.Đ.M.*

---

## Bài 4/133

**Đề bài.** Cho $n$ số tự nhiên $a_1, a_2, \dots, a_n$ thỏa mãn các tính chất:

1) $a_i \le 1983$ với mọi $i = 1, 2, \dots, n$;
2) $\operatorname{BSCNN}(a_i, a_j) > 1983$ với mọi $i, j = 1, \dots, n$ và $i \neq j$.

Chứng minh rằng:

$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} < \frac{3}{2}.$$

*Lời giải.* Ta thấy rằng, nếu số nguyên $a$ thỏa mãn $\dfrac{1983}{m} \ge a > \dfrac{1983}{m + 1}$, ở đó $m$ là số tự nhiên, thì có tất cả $m$ bội số của $a$ là $a, 2a, \dots, ma$ không vượt quá $1983$. Vì vậy nếu ký hiệu $k_j$ là số các số trong tập $A = \{a_1, a_2, \dots, a_n\}$ không vượt quá $1983/j$ và lớn hơn $1983/(j + 1)$, với $j = 1, 2, \dots, 1982$, thì khi đó theo trên ta có:

$$k_1 + 2k_2 + \dots + jk_j + \dots$$

là số các số là bội của ít nhất một số thuộc tập hợp $A$ mà không vượt quá $1983$. Nhưng do điều kiện $\operatorname{BSCNN}(a_i, a_j) > 1983$ nên các bội số này là khác nhau từng đôi một. Do vậy ta có:

$$k_1 + 2k_2 + \dots + jk_j + \dots \le 1983. \tag{1}$$

Rõ ràng có:

$$\begin{aligned}
\frac{1}{a_1} + \dots + \frac{1}{a_n} &< k_1 \frac{1}{\dfrac{1983}{2}} + \dots + k_j \frac{1}{\dfrac{1983}{j + 1}} + \dots \\
&= \frac{2k_1 + 3k_2 + \dots}{1983} \\
&= \frac{(k_1 + 2k_2 + \dots + jk_j + \dots) + (k_1 + k_2 + \dots)}{1983}
\end{aligned}$$

và chú ý $k_1 + k_2 + \dots + k_j + \dots = n$ và theo $(1)$ ta có:

$$\frac{1}{a_1} + \dots + \frac{1}{a_n} < \frac{1983 + n}{1983} = 1 + \frac{n}{1983}. \tag{2}$$

Bây giờ ta sẽ chứng minh $n \le 992$. Thực vậy, giả sử có $p$ số thuộc $A = \{a_1, \dots, a_n\}$ và $\{1, 2, \dots, 991\}$. Khi đó sẽ có $p$ bội số của các số này thuộc $\{992, \dots, 1983\}$ mà không thuộc tập hợp $A$ do tính chất $\operatorname{BSCNN}(a_i, a_j) > 1983$.

Vậy số phần tử $n$ của $A$ phải thỏa mãn: $n \le p + (992 - p) = 992$ (chú ý tập hợp $\{992, \dots, 1983\}$ có $992$ phần tử). Vậy theo $(2)$ ta có điều phải chứng minh.

*Nhận xét:* Các bạn Nguyễn Ngọc Văn Khoa (10 CT Phan Châu Trinh, Đà Nẵng), Nguyễn Tiến Dũng ($A_0 10$ ĐHTH, Hà Nội) có lời giải tốt hơn cả.

*T.V.T.*

---

## Bài 5/133

**Đề bài.** Tam thức bậc hai $f(x) = ax^2 + bx + c$ thỏa mãn điều kiện $|f(x)| \le 1$ khi $|x| \le 1$. Chứng minh rằng với mọi $M \ge 1$

$$|f(x)| \le 2M^2 - 1 \quad \text{khi } |x| \le M.$$

*Lời giải. Cách 1 (của Nguyễn Phú Quý – 10 CT Phan Châu Trinh, Đà Nẵng, và của nhiều bạn).*

Ta có:

$$|c| = |f(0)| \le 1, \quad |a + b + c| = |f(1)| \le 1, \quad |a - b + c| = |f(-1)| \le 1,$$

nên

$$|2a| = |2a + b - b + c + c - 2c| \le |a - b + c| + |a + b + c| + |2c| \le 4.$$

Vậy $|a| \le 2$.

1) Nếu $1 \le x \le M$ thì

$$\begin{aligned}
|f(x)| &= |ax^2 + bx + c| = |(a + b + c)x + ax(x - 1) + c(1 - x)| \\
&\le |a + b + c|\cdot |x| + |a|\cdot |x(x - 1)| + |c|\cdot |1 - x| \\
&\le M \cdot 1 + 2 \cdot M(M - 1) + 1 \cdot (M - 1) = 2M^2 - 1.
\end{aligned}$$

2) Nếu $-1 \le x \le 1$ thì $|f(x)| \le 1 \le 2M^2 - 1$.

3) Nếu $-M \le x \le -1$ thì

$$\begin{aligned}
|f(x)| &= |(-a + b - c)x + ax(x + 1) + c(x + 1)| \\
&\le |a - b + c|\cdot |x| + |a|\cdot |x(x + 1)| + |c|\cdot |x + 1| \\
&\le M \cdot 1 + 2 \cdot M(M - 1) + 1 \cdot (M - 1) = 2M^2 - 1.
\end{aligned}$$

Vậy bài toán được chứng minh.

*Cách 2 (của Đỗ Quang Đại – 12 CT ĐHSP Hà Nội và nhiều bạn khác).*

Theo công thức nội suy Lagrăng

$$f(x) = f(1)\frac{x^2 + x}{2} - f(0)(x^2 - 1) + f(-1)\frac{x^2 - x}{2},$$

có $|f(1)| \le 1,\; |f(0)| \le 1,\; |f(-1)| \le 1$.

1) Nếu $1 < |x| \le M$ thì

$$\begin{aligned}
|f(x)| &\le |f(1)|\left|\frac{x^2 + x}{2}\right| + |f(0)||x^2 - 1| + |f(-1)|\left|\frac{x^2 - x}{2}\right| \\
&\le \frac{x^2 + x}{2} + \frac{x^2 - x}{2} + |x^2 - 1| = 2x^2 - 1 \le 2M^2 - 1.
\end{aligned}$$

2) Nếu $|x| \le 1$ thì $|f(x)| \le 1 \le 2M^2 - 1$.

*N.Đ.M.*

---

## Bài 6/133

**Đề bài.** Giả sử $a$ là một số cho trước và $P(x)$ là một đa thức. Xét các số

$$|1 - P(0)|,\; |a - P(1)|,\; |a^2 - P(2)|,\; |a^3 - P(3)|. \tag{*}$$

1. Chứng minh nếu $a \ge 3$, thì với mọi đa thức $P(x)$ bậc không quá $2$, trong các số $(*)$ có ít nhất một số $\ge 1$.
2. Chứng tỏ rằng nếu $1 < a < 3$, thì tồn tại một đa thức $P(x)$ bậc không quá $2$ sao cho tất cả các số $(*)$ đều nhỏ hơn $1$.

*Lời giải (của Trần Duy Hinh – 11C Trưng Vương, Qui Nhơn).*

Đặt $P(x) = Ax^2 + Bx + C$, trong đó $A, B, C$ là các hệ số có thể nhận giá trị bằng $0$.

Ta có:

$$\begin{cases}
P(1) = A + B + C \\
P(2) = 4A + 2B + C \\
P(3) = 9A + 3B + C
\end{cases}
\Rightarrow
\begin{cases}
2B + 3C = 4P(1) - P(2) \\
6B + 8C = 9P(1) - P(3)
\end{cases}$$

$$\Rightarrow P(0) = C = 3P(1) - 3P(2) + P(3).$$

1. Nếu cả $4$ số trong $(*)$ đều nhỏ hơn $1$, ta có:

$$\begin{cases}
|a - P(1)| < 1 \\
|a^2 - P(2)| < 1 \\
|a^3 - P(3)| < 1
\end{cases}
\Rightarrow
\begin{cases}
P(1) > a - 1 \\
-P(2) > -1 - a^2 \\
P(3) > a^3 - 1
\end{cases}$$

$$\Rightarrow P(0) = 3P(1) - 3P(2) + P(3) > a^3 - 3a^2 + 3a - 7 = (a - 1)^3 - 6. \tag{1}$$

Lại có:

$$|1 - P(0)| < 1 \iff P(0) < 2. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $(a - 1)^3 - 6 < 2 \Rightarrow (a - 1)^3 < 8 \Rightarrow a - 1 < 2 \Rightarrow a < 3$. Vô lý (vì $a \ge 3$).

Vậy trong các số $(*)$ có ít nhất một số $\ge 1$.

2. Chọn $P(x)$ sao cho:

$$\begin{cases}
a^3 - P(3) = (a - 2)^3 \\
a^2 - P(2) = -(a - 2)^2 \\
1 - P(0) = -a + 2
\end{cases}
\iff
\begin{cases}
P(3) = 6a^2 - 12a + 8 \\
P(2) = 2a^2 - 4a + 4 \\
P(0) = a - 1.
\end{cases}$$

Từ $P(0) = 3P(1) - 3P(2) + P(3)$ ta có:

$$3P(1) = P(0) + 3P(2) - P(3) = 3 + a \Rightarrow a - P(1) = a - \frac{3 + a}{3} = \frac{2a - 3}{3}.$$

Như vậy với $1 < a < 3$, ta có:

$$\begin{cases}
|a^3 - P(3)| = |a - 2|^3 < 1^3 = 1 \\
|a^2 - P(2)| = |a - 2|^2 < 1^2 = 1 \\
|a - P(1)| = \dfrac{|2a - 3|}{3} < 1 \\
|1 - P(0)| = |a - 2| < 1.
\end{cases}$$

Khi đó đa thức $P(x)$ cần tìm có các hệ số $A, B, C$ là nghiệm của hệ:

$$\begin{cases}
9A + 3B + C = 6a^2 - 12a + 8 \\
4A + 2B + C = 2a^2 - 4a + 4 \\
C = a - 1
\end{cases}
\iff
\begin{cases}
C = a - 1 \\
6B + 5C = -6a^2 + 12a + 4 \\
4A + 2B + C = 2a^2 - 4a + 4
\end{cases}$$

$$\iff
\begin{cases}
C = a - 1 \\
B = (-6a^2 + 7a + 9)/6 \\
A = (6a^2 - 11a + 3)/6.
\end{cases} \tag{3}$$

Vậy đa thức $P(x) = Ax^2 + Bx + C$ với $A, B, C$ xác định bởi $(3)$ sẽ làm cho tất cả các số trong $(*)$ đều nhỏ hơn $1$.

*Đ.B.K.*

---

## Bài 7/133

**Đề bài.** Cho tam giác $ABC$. Tìm điểm $M$ ở trong tam giác sao cho $MA \cdot BC + MB \cdot CA + MC \cdot AB$ đạt giá trị nhỏ nhất.

*Lời giải (của Võ Tấn Phát – lớp 9E, PTCT, Quy Nhơn).*

a) Tam giác $ABC$ có ba góc nhọn hay là tam giác vuông. Ký hiệu $S$ là diện tích, $D$ là giao của $AM$ với $BC$, $H$ và $K$ tương ứng là chân đường vuông góc hạ từ $B$ và $C$ tới $AM$. Ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-03-bai7-h3.svg' | relative_url }}" alt="Hình 3: Tam giác nhọn ABC với điểm M bên trong và các đường vuông góc BH, CK xuống AM">
  <figcaption>Hình 3</figcaption>
</figure>

$$MA \cdot BC = MA(BD + DC) \ge MA(BH + CK)$$

hay

$$MA \cdot BC \ge 2(S_{ABM} + S_{ACM}). \tag{1}$$

Phân tích hoàn toàn tương tự ta cũng có:

$$MB \cdot CA \ge 2(S_{ABM} + S_{BCM}), \tag{2}$$

$$MC \cdot AB \ge 2(S_{BCM} + S_{ACM}). \tag{3}$$

Cộng $(1), (2), (3)$ vế theo vế ta được:

$$MA \cdot BC + MB \cdot CA + MC \cdot AB \ge 4S_{ABC},$$

đẳng thức xảy ra khi và chỉ khi $M$ là trực tâm của tam giác $ABC$. Vậy điểm cần tìm $M$ là trực tâm của tam giác $ABC$.

b) Tam giác $ABC$ có góc tù tại $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-03-bai7-h4.svg' | relative_url }}" alt="Hình 4: Tam giác ABC tù tại A, dựng AB' vuông góc AC với AB' = AB">
  <figcaption>Hình 4</figcaption>
</figure>

Kẻ $AB'$ vuông góc với $AC$ và $AB' = AB$. Giả sử $M$ khác $A$ và $M$ nằm trong tam giác $AB'C$ (nếu không thế ta kẻ $AC' \perp AB,\; AC' = AC$ và chứng minh tương tự).

Vì $\widehat{AB'B} = \widehat{ABB'}$ nên $\widehat{MB'B} > \widehat{MBB'} \Rightarrow MB > MB'$ và $\widehat{CB'B} > \widehat{CBB'} \Rightarrow CB > CB'$.

Vậy

$$MA \cdot BC + MB \cdot AC + MC \cdot AB > MA \cdot B'C + AC \cdot MB' + MC \cdot AB'.$$

Nhưng theo trường hợp a)

$$MA \cdot B'C + MB' \cdot AC + MC \cdot AB' > 4S_{AB'C} = 2AB' \cdot AC = 2AB \cdot AC.$$

Vậy trong trường hợp này điểm cần tìm $M$ là đỉnh $A$ của góc tù: khi $M \equiv A$ thì $MA \cdot BC + MB \cdot AC + MC \cdot AB = 2AB \cdot AC$.

*Nhận xét:* Rất nhiều bạn chỉ xét trường hợp a). Một số bạn chứng minh phần b) rất phức tạp hoặc thiếu sót.

*N.Đ.T.*

---

## Bài 8/133

**Đề bài.** Gọi $A_1, B_1, C_1$ là các điểm tiếp xúc của đường tròn nội tiếp tam giác $ABC$ với các cạnh $BC, CA, AB$ tương ứng. Đặt $CB = a,\; CA = b,\; AB = c,\; A_1B_1 = c_1,\; B_1C_1 = a_1,\; A_1C_1 = b_1$.

Chứng minh rằng

$$\left(\frac{a}{a_1}\right)^2 + \left(\frac{b}{b_1}\right)^2 + \left(\frac{c}{c_1}\right)^2 \ge 12.$$

*Lời giải (của Nguyễn Tiến Dũng (A) lớp 10 CT, ĐHTHHN).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-03-bai8-h5.svg' | relative_url }}" alt="Hình 5: Tam giác ABC và tam giác tiếp điểm A1B1C1 của đường tròn nội tiếp">
  <figcaption>Hình 5</figcaption>
</figure>

Từ giả thiết suy ra

$$a_1 = (b + c - a)\sin(A/2)$$

hay

$$\begin{aligned}
a_1^2 &= (b + c - a)^2 \sin^2(A/2) = (b + c - a)^2 (1 - \cos A)/2 \\
&= \frac{1}{2}(b + c - a)^2 \left(1 - \frac{b^2 + c^2 - a^2}{2bc}\right) \\
&= \frac{1}{4bc}(b + c - a)^2 (a + b - c)(a + c - b) \\
&= \frac{1}{4bc}\bigl[b^2 - (a - c)^2\bigr]\bigl[c^2 - (b - a)^2\bigr] \\
&\le \frac{b^2 c^2}{4bc} = \frac{bc}{4}.
\end{aligned}$$

Một cách hoàn toàn tương tự ta có:

$$b_1^2 \le \frac{ac}{4}, \qquad c_1^2 \le \frac{ba}{4}.$$

Khi đó:

$$\begin{aligned}
\left(\frac{a}{a_1}\right)^2 + \left(\frac{b}{b_1}\right)^2 + \left(\frac{c}{c_1}\right)^2 &\ge 3\sqrt[3]{\frac{a^2 b^2 c^2}{a_1^2 b_1^2 c_1^2}} \\
&\ge 3\sqrt[3]{\frac{a^2 b^2 c^2}{(bc/4)(ac/4)(ab/4)}} = 12.
\end{aligned}$$

*N.Đ.T.*

---

## Bài 9/133

**Đề bài.** Trong tam giác $ABC$, các đường phân giác cắt nhau tại $I$ và cắt đường tròn ngoại tiếp $\triangle ABC$ lần lượt tại $A_1, B_1, C_1$. Gọi $S, S_1$ và $d$ tương ứng là diện tích $\triangle ABC$, diện tích $\triangle A_1B_1C_1$ và khoảng cách từ $I$ đến tâm đường tròn ngoại tiếp $\triangle ABC$.

Hãy chứng minh rằng:

1) $\dfrac{S_1}{S} = \dfrac{IA_1}{IA} \cdot \dfrac{IB_1}{IB} \cdot \dfrac{IC_1}{IC}$;
2) $d = R\sqrt{1 - S_1/S}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-03-bai9-h6.svg' | relative_url }}" alt="Hình 6: Tam giác ABC nội tiếp đường tròn (O), các đường phân giác đồng quy tại I cắt (O) tại A1, B1, C1">
  <figcaption>Hình 6</figcaption>
</figure>

*Lời giải.*

1) Ta có:

$$S_1 = \frac{A_1B_1 \cdot B_1C_1 \cdot C_1A_1}{4R}, \qquad S = \frac{AB \cdot BC \cdot CA}{4R},$$

nên

$$\frac{S_1}{S} = \frac{A_1B_1}{AB} \cdot \frac{B_1C_1}{BC} \cdot \frac{C_1A_1}{CA}. \tag{1}$$

Dễ thấy $\triangle ABI \sim \triangle B_1A_1I \Rightarrow \dfrac{A_1B_1}{AB} = \dfrac{IB_1}{IA}$. Tương tự ta cũng có:

$$\frac{B_1C_1}{BC} = \frac{IC_1}{IB}, \qquad \text{và} \qquad \frac{C_1A_1}{CA} = \frac{IA_1}{IC}.$$

Vậy ta có:

$$\frac{S_1}{S} = \frac{IA_1}{IA} \cdot \frac{IB_1}{IB} \cdot \frac{IC_1}{IC}.$$

2) Ta có $\widehat{ICB_1} = (\widehat{B} + \widehat{C})/2 = \widehat{B_1IC} \Rightarrow IB_1 = B_1C$.

Lại có $\triangle OB_1C$ cân và có $\widehat{B_1OC} = \widehat{B}$.

Xét $\triangle IA_1C$ có $\widehat{CIA_1} = (\widehat{A} + \widehat{C})/2 = \widehat{A_1CI}$. Vậy $\triangle IA_1C$ cân, nên có $\widehat{IA_1C} = \widehat{B}$.

$$\Rightarrow \triangle IA_1C \sim \triangle B_1OC \Rightarrow \frac{B_1C}{OB_1} = \frac{IC}{IA_1} \iff \frac{IA_1}{R} = \frac{IC}{B_1C} = \frac{IC}{IB_1}. \tag{2}$$

Chú ý $\triangle B_1IC \sim \triangle C_1IB$:

$$\frac{IC}{IB_1} = \frac{IB}{IC_1}. \tag{3}$$

Từ $(2)$ và $(3)$ ta có:

$$\left(\frac{IA_1}{R}\right)^2 = \frac{IB \cdot IC}{IB_1 \cdot IC_1} \iff IA \cdot IA_1 = R^2 \frac{IA \cdot IB \cdot IC}{IA_1 \cdot IB_1 \cdot IC_1} = R^2 \frac{S}{S_1} \quad \text{(theo phần 1)}.$$

*(Chú ý: theo phương tích của $I$ với $(O)$ và định lý $S_1 \ge S$ hay $IA \cdot IA_1 = R^2 - d^2$, từ đẳng thức đúng ở $(2)$ là $B_1C / OB_1 = IA_1 / IC$ suy ra $IA \cdot IA_1 = R^2 \cdot S_1/S$.)*

Vì $IA \cdot IA_1 = R^2 - d^2$, nên $R^2 - d^2 = R^2 \cdot \dfrac{S_1}{S} \iff d = R\sqrt{1 - S_1/S}$ (đpcm).

*Nhận xét:* bạn Nguyễn Thanh Quân (12P, trường PTTH vừa học vừa làm Thủ Đức, TP Hồ Chí Minh) có lời giải tốt.

*T.V.T.*

---

## Bài 10/133

**Đề bài.** Cho hình chóp tứ giác đều $S.ABCD$. Trên cạnh $SC$ lấy điểm $C_1$.

Chứng minh rằng trong các thiết diện tạo thành do mặt phẳng đi qua $AC_1$, cắt $SB, SD$, thì thiết diện song song với $BD$ là thiết diện nhỏ nhất.

Tính diện tích thiết diện nhỏ nhất đó nếu cạnh đáy hình chóp bằng $1$, cạnh bên bằng $\sqrt{3}$ và $CC_1 = 2\sqrt{3}/3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-03-bai10-h7.svg' | relative_url }}" alt="Hình 7: Hình chóp tứ giác đều S.ABCD và thiết diện AB1C1D1 song song với BD">
  <figcaption>Hình 7</figcaption>
</figure>

*Lời giải.* Gọi $B_1$ và $D_1$ tương ứng là giao của mặt phẳng đi qua $AC_1$ với $SB$ và $SD$, $SH$ là đường cao của hình chóp và $H_1$ là giao của $SH$ với thiết diện. Dễ chứng minh được nếu thiết diện song song với $BD$ thì tam giác $SB_1D_1$ có diện tích nhỏ nhất, và do đó chóp $S.AB_1C_1D_1$ có thể tích nhỏ nhất. Trong khi đó đường cao của chóp này lớn nhất. Vậy đáy $AB_1C_1D_1$ có diện tích nhỏ nhất.

Xét trường hợp $AB_1C_1D_1$ có diện tích nhỏ nhất. Từ định lý hàm số côsin trong tam giác $ACC_1$ ta tính được $AC_1 = \sqrt{2}$.

Như vậy $AC_1 = AC$, và do đó $\widehat{B_1C_1D_1} = \widehat{BCD} = 90^\circ$. Suy ra $B_1D_1 = 2C_1H_1$.

Theo tính chất của đường phân giác $SH_1$ trong tam giác $SAC_1$, ta tính được $C_1H_1 = AC_1/4 = \sqrt{2}/4$.

Từ đó tính được diện tích $AB_1C_1D_1$ bằng $1/2$.

*Nhận xét:* Nhiều bạn giải được bài toán này song phần lớn các bạn có lời giải dài.

*P.Q.G.*
