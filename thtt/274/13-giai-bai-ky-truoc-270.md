---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 270)"
slug: "13-giai-bai-ky-truoc-270"
section: "Giải bài kì trước"
author: "Tố Nguyên, Lê Thống Nhất, Vũ Đình Hòa, Vũ Kim Thủy, Việt Hải, Nguyễn Văn Mậu, Nguyễn Minh Đức, Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Đăng Phát, Mai Anh"
issue: 274
month: "04"
year: 2000
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/274/13-giai-bai-ky-truoc-270/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/270

*Tìm tất cả các số nguyên dương $x, y, z$ sao cho*
$$3^x + 4^y = 7^z.$$

**Lời giải.** *(của Nguyễn Văn Bằng, 9A2, THCS Mĩ Đức, huyện Mỹ Đức, Hà Tây).*

Dễ thấy $x = y = z = 1$ là một nghiệm của phương trình
$$3^x + 4^y = 7^z. \qquad (1)$$
Ta sẽ chứng minh đó là nghiệm *duy nhất*. Thật vậy, ta xét với $x \ge 2, y \ge 2, z \ge 2$.

- Nếu $x = 2k$ ($k \in \mathbb{N}^*$) thì phương trình $(1)$ tương đương với
$$3^{2k} + 4^y = 7^z \iff 9^k + 4^y = 7^z.$$
Vì $9 \equiv 1 \pmod 8$ và $4^y \equiv 0 \pmod 8$ với $y \ge 2$ nên
$$9^k + 4^y \equiv 1 \pmod 8. \qquad (2)$$
Mặt khác $7^z \equiv (-1)^z \pmod 8$. $(3)$

Từ $(2)$ và $(3)$ suy ra $z$ chẵn: đặt $z = 2t$ ($t \in \mathbb{N}$), khi đó $(1)$ tương đương với
$$3^x + 4^y = 7^z \iff 3^x = 7^{2t} - 2^{2y} = (7^t + 2^y)(7^t - 2^y)$$
$$\iff \begin{cases} 3^u = 7^t + 2^y \\ 3^v = 7^t - 2^y \end{cases} \quad (u, v \in \mathbb{N},\; u + v = x). \qquad (4)$$
Từ $(4)$ ta có:
$$3^u + 3^v = 2 \cdot 7^t. \qquad (5)$$
Từ $7 \equiv 1 \pmod 3$ có $2 \cdot 7^t \equiv 2 \pmod 3$. $(6)$
  - Nếu $v = 0$ từ $(5)$ ta có $2 \cdot 7^t = 3^u + 1 \equiv 1 \pmod 3$, trái với $(6)$. Vậy phương trình đã cho vô nghiệm với $v = 0$.
  - Nếu $v > 0$ thì $2 \cdot 7^t = 3^u + 3^v \equiv 0 \pmod 3$, trái với $(6)$. Vậy phương trình đã cho vô nghiệm với $v > 0$.

Vậy với $x = 2k$ ($k \in \mathbb{N}^*$) thì phương trình đã cho vô nghiệm.

- Nếu $x = 2k + 1$ ($k \in \mathbb{N}$) thì phương trình $(1)$ tương đương với
$$3^{2k+1} + 4^y = 7^z \iff 3 \cdot 9^k + 4^y = 7^z.$$
Vì $9^k \equiv 1 \pmod 8 \implies 3 \cdot 9^k + 4^y \equiv 3 \pmod 8$ ($4^y \equiv 0 \pmod 8$ khi $y \ge 2$). Mặt khác $7^z \equiv (-1)^z \equiv \pm 1 \pmod 8$. Vậy phương trình $(1)$ vô nghiệm với $x = 2k + 1$.

Tóm lại nghiệm duy nhất của phương trình đã cho là $x = y = z = 1$.

*Nhận xét:* Các bạn có lời giải đúng thuộc các tỉnh, thành: Hà Tây, Hà Nội, Hải Dương, Nam Định, Nghệ An. — *Tố Nguyên*

## Bài T2/270

*Chứng minh rằng*
$$\left(1 - \frac{a}{b + c}\right)\left(1 - \frac{b}{c + a}\right)\left(1 - \frac{c}{a + b}\right) \le \frac{1}{8}$$
*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Trong $3$ thừa số $1 - \dfrac{a}{b + c}$, $1 - \dfrac{b}{c + a}$, $1 - \dfrac{c}{a + b}$ không thể có quá $1$ thừa số không dương. Thật vậy, do vai trò bình đẳng của $3$ thừa số, giả sử:
$$\begin{cases} 1 - \dfrac{a}{b + c} \le 0 \\ 1 - \dfrac{b}{a + c} \le 0 \end{cases} \implies \begin{cases} b + c - a \le 0 \\ a + c - b \le 0 \end{cases} \implies c \le 0,$$
mâu thuẫn với giả thiết.

- Nếu trong $3$ thừa số có $1$ thừa số không dương và $2$ thừa số dương thì bất đẳng thức là đúng.
- Nếu $3$ thừa số đều dương thì $b + c - a > 0$; $c + a - b > 0$ và $a + b - c > 0$. Khi đó bất đẳng thức cần chứng minh tương đương với:
$$8(b + c - a)(c + a - b)(a + b - c) \le (b + c)(c + a)(a + b). \qquad (*)$$
Áp dụng bất đẳng thức Côsi ta có:
$$(b + c)(c + a)(a + b) \ge 8abc. \qquad (1)$$
Mặt khác có nhiều cách để chứng minh:
$$(b + c - a)(c + a - b)(a + b - c) \le abc. \qquad (2)$$

*Cách 1.* Áp dụng bất đẳng thức Côsi:
$$\sqrt{(b + c - a)(c + a - b)} \le \frac{(b + c - a) + (c + a - b)}{2} = c.$$
Tương tự: $\sqrt{(c + a - b)(a + b - c)} \le a$, $\sqrt{(a + b - c)(b + c - a)} \le b$. Nhân từng vế của $3$ bất đẳng thức trên ta có bất đẳng thức $(2)$.

*Cách 2.* Ta có:
$$\begin{aligned}
b^2 - (a - c)^2 &= (b + a - c)(b + c - a) \le b^2, \\
c^2 - (a - b)^2 &= (c + a - b)(c + b - a) \le c^2, \\
a^2 - (b - c)^2 &= (a + b - c)(a + c - b) \le a^2.
\end{aligned}$$
Từ đó cũng dẫn đến $(2)$.

*Cách 3.* Các bạn THPT có thể thấy $(2)$ là một bài toán quen thuộc trong Bộ đề thi tuyển sinh Đại học với $a, b, c$ chính là độ dài $3$ cạnh của tam giác. Khi đó:
$$\frac{(b + c - a)(c + a - b)(a + b - c)}{abc} = \frac{8(p - a)(p - b)(p - c)}{abc} = \frac{8S^2}{pabc} = \frac{8(pr) \cdot \dfrac{abc}{4R}}{pabc} = \frac{2r}{R}.$$
Dựa vào $R \ge 2r$ dẫn tới $(2)$. Tất nhiên cách này dài dòng hơn $2$ cách trên.

*Nhận xét:*
1. Một số bạn quên xét tình huống trong $3$ thừa số có một thừa số không dương (có bạn tự cho thêm giả thiết $a, b, c$ là độ dài $3$ cạnh của một tam giác để «tự nhiên quên» trường hợp này). Từ đó đã nhân từng vế của các bất đẳng thức kể cả khi có vế nhận giá trị âm.
2. Có bạn đã chứng minh và sử dụng bất đẳng thức Nasơbit:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$
Sau đó áp dụng bất đẳng thức Côsi để có:
$$\left(1 - \frac{a}{b + c}\right)\left(1 - \frac{b}{c + a}\right)\left(1 - \frac{c}{a + b}\right) \le \frac{1}{27}\left[3 - \left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)\right]^3 \le \frac{1}{27}\left(3 - \frac{3}{2}\right)^3 = \frac{1}{8}.$$
3. Một ít bạn đã mở rộng một cách tự nhiên bài toán, xin dành để các bạn thử suy nghĩ.
4. Đa số các bạn có lời giải đúng, trình bày tốt và gửi về sớm (tiêu biểu từ Yên Bái, Hà Tây, Phú Thọ, Đà Nẵng, Hà Tĩnh, Khánh Hòa, Quảng Trị, Nam Định, Hải Phòng, Bình Thuận, Hà Giang, TP Hồ Chí Minh, Đồng Tháp, Bến Tre, Đồng Nai, Hưng Yên, Ninh Thuận, Quảng Ngãi, Tây Ninh, Vĩnh Phúc, Kon Tum, Hà Nội, Thái Nguyên...). — *Lê Thống Nhất*

## Bài T3/270

*Tìm giá trị nhỏ nhất của biểu thức sau:*
$$\frac{(x^2 + 16|x| + 48)(x^2 + 12|x| + 27)}{x^2}.$$

**Lời giải.** *(của bạn Trần Thanh Hải, THCS Việt Trì, Phú Thọ và của một số bạn).*
$$\begin{aligned}
\frac{(x^2 + 16|x| + 48)(x^2 + 12|x| + 27)}{x^2}
&= \frac{(|x| + 12)(|x| + 4)(|x| + 9)(|x| + 3)}{|x|^2} \\
&= \frac{(|x| + 12)(|x| + 3)(|x| + 9)(|x| + 4)}{|x|^2} \\
&= \frac{(x^2 + 15|x| + 36)(x^2 + 13|x| + 36)}{|x|^2} \\
&= \left(|x| + 15 + \frac{36}{|x|}\right)\left(|x| + 13 + \frac{36}{|x|}\right) \\
&\ge (15 + 12)(13 + 12) = 675,
\end{aligned}$$
do $|x| + \dfrac{36}{|x|} \ge 12$ theo bất đẳng thức Côsi.

Đẳng thức chỉ xảy ra khi $|x| = 6$. Vậy giá trị nhỏ nhất cần tìm của biểu thức là $675$ ứng với $x = \pm 6$.

*Nhận xét:* Đây không phải là bài toán quá khó nhưng có một số bạn làm sai. Trong đó có vài bạn ra điều kiện đúng là giá trị nhỏ nhất ứng với $|x| = 6$, nhưng tính nhầm kết quả. Rất nhiều bạn làm đúng; tiêu biểu có lời giải đặc biệt gọn đến từ Nam Định, Quảng Ngãi, Buôn Ma Thuột, Kon Tum, Tây Ninh, Đồng Nai, Quảng Trị, Đồng Tháp, Ninh Thuận, Yên Bái, Bắc Giang, Bến Tre. — *Vũ Đình Hòa*

## Bài T4/270

*Chứng minh rằng điều kiện cần và đủ để một tứ giác nội tiếp trong một đường tròn là các đường thẳng đi qua trung điểm mỗi cạnh của tứ giác và vuông góc với cạnh đối diện thì đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-13-t4-270.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với các đường thẳng qua trung điểm cạnh vuông góc cạnh đối diện đồng quy tại O'">
  <figcaption>Hình vẽ bài T4/270</figcaption>
</figure>

*Điều kiện cần.* Giả sử $ABCD$ là tứ giác nội tiếp đường tròn $(O)$. Gọi $O'$ là giao của hai đường vuông góc hạ từ $M$ và $P$ xuống cạnh đối diện (hình vẽ). Dễ thấy $OM \perp AB$, $OP \perp CD$ nên $MOPO'$ là hình bình hành. Suy ra $O'O$ cắt $MP$ tại điểm giữa $I$ của $MP$. Mặt khác $MNPQ$ là hình bình hành nên $QN$ cắt $MP$ cũng tại $I$ và $I$ là trung điểm của $QN$, của $OO'$. Do vậy $QO'NO$ là hình bình hành. Suy ra $QO' \perp BN$ và $NO' \perp AD$ tức các đường thẳng đi qua trung điểm mỗi cạnh và vuông góc với cạnh đối diện thì đồng quy.

*Điều kiện đủ.* Giả sử $MM', NN', PP', QQ'$ (qua trung điểm mỗi cạnh và vuông góc với cạnh đối diện) là đồng quy tại $O'$. Gọi $O$ là giao của $2$ đường trung trực của $AB$ và $CD$. ($O$ tồn tại, vì nếu trái lại thì hoặc $O'$ không tồn tại hoặc $MM' \equiv PP'$. Trong trường hợp sau thì $ABCD$ là hình chữ nhật hoặc là hình thang cân. Nếu là hình chữ nhật thì điều kiện đủ hiển nhiên đúng. Trường hợp còn lại chứng minh cũng dễ dàng). Ta có $OPO'M$ là hình bình hành, suy ra $OO'$ cắt $MP$ tại trung điểm $I$ của $OO', MP$. Tương tự phần chứng minh điều kiện đủ, $MNPQ$ là hình bình hành nên $I$ lại là trung điểm của $QN$. Vậy $QONO'$ là hình bình hành. Suy ra $ON \perp BC$, $OQ \perp AD$ nên $O$ là tâm đường tròn đi qua $4$ đỉnh $A, B, C, D$, tức $ABCD$ nội tiếp được.

*Nhận xét:* Giải tốt bài này có các bạn ở Phú Thọ, Hà Tây, Nam Định, Nghệ An, Bến Tre. — *Vũ Kim Thủy*

## Bài T5/270

*Cho hai đường thẳng $xx'$ và $yy'$ vuông góc với nhau tại điểm $A$. Trên $yy'$ lấy điểm $B$ (khác $A$) cố định. Với mỗi điểm $N$ trên $xx'$ lấy điểm $M$ trên $yy'$ sao cho $BM = AN$. Tìm quỹ tích trung điểm $I$ của $MN$ khi $N$ di động trên $xx'$.*

**Lời giải.** Ta xét bài toán tổng quát hơn khi $\angle xAy = \alpha$ ($0^\circ < \alpha < 180^\circ$). Không mất tính tổng quát coi $B$ thuộc tia $Ay$ (xem hình vẽ). Khi $N \equiv A$ thì $M \equiv B$ và $I$ trùng với trung điểm $E$ của đoạn thẳng $AB$, do đó chỉ cần xét với $N$ khác $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-13-t5-270.svg' | relative_url }}" alt="Quỹ tích trung điểm I của MN là hai đường thẳng t't và v'v vuông góc tại E">
  <figcaption>Hình vẽ bài T5/270</figcaption>
</figure>

a) *Trường hợp điểm $N$ thuộc tia $Ax$, điểm $M$ thuộc tia $By$.*

*Thuận:* Dựng hình bình hành $AMPN$ thì $BM = AN = PM \implies \angle PBM = \angle BPM = \angle PMy/2 = \alpha/2$.

Vì $EI$ là đường trung bình của $\triangle ABP$ nên $\angle IEB = \angle PBM = \alpha/2$. Vậy điểm $I$ nằm trên tia $Et$ với gốc $E$ và $\angle tEy = \alpha/2$.

*Đảo:* Lấy điểm $I$ (khác $E$) thuộc tia $Et$. Lấy điểm $P$ đối xứng với điểm $A$ qua điểm $I$. Dựng hình bình hành $AMPN$ sao cho $N \in Ax$ và $M \in Ay$ thì $I$ là trung điểm $MN$. Hơn nữa, $EI$ là đường trung bình của $\triangle ABP$ nên $\angle PBy = \angle tEy = \alpha/2$ mà $\angle PMy = \alpha$ nên $M$ phải thuộc tia $By$ và $BM = PM = AN$.

*Kết luận:* Quỹ tích trung điểm $I$ của $MN$ thỏa mãn $N \in Ax$, $M \in By$, $AN = BM$ là tia $Et$ có gốc $E$ là trung điểm của $AB$ và $\angle tEy = \angle xAy / 2 = \alpha / 2$.

b) Lập luận tương tự khi cho $N$ chạy trên $xx'$ và $M$ chạy trên $yy'$ với $AN = BM$ thì quỹ tích trung điểm $I$ của $MN$ là hai đường thẳng $t't$ và $v'v$ vuông góc với nhau tại trung điểm $E$ của $AB$ và $\angle tEy = \alpha/2$.

*Nhận xét:*
1. Có nhiều cách giải bài này. Nếu dùng phương pháp tọa độ thì không cần có phần đảo vì đã biến đổi tương đương.
2. Một số bạn chứng minh dài, hoặc quên phần đảo, hoặc trình bày phần đảo không chặt chẽ. Có đến 58 bạn cho rằng quỹ tích chỉ là $1$ đường thẳng, hoặc là $2$ tia chung gốc.
3. Một số bạn có nhận xét là bài toán có thể tổng quát hóa khi $xx'$ và $yy'$ không vuông góc: Trần Bình Minh (Yên Bái), Nguyễn Trung Hoàng (Hà Nội), Nguyễn Thành Nam, Hoàng Trung Trí (Hải Dương). Nhiều bạn khác trên cả nước cũng có lời giải tốt. — *Việt Hải*

## Bài T6/270

*Tìm số các nghiệm của hệ phương trình*
$$\begin{cases} x^2 = y^3 \\ x + y^2 + 988\sqrt[8]{x^2 y} = 2000. \end{cases}$$

**Lời giải.** *(của đa số các bạn).*

Điều kiện: $y \ge 0$. Đặt $x = t^3$. Từ phương trình đầu của hệ ta được $y = t^2$.

Thế vào phương trình thứ $2$ của hệ ta được phương trình:
$$t^4 + t^3 + 988t - 2000 = 0. \qquad (1)$$
Vì sự tương ứng giữa $(x, y)$ và $t$ là $1-1$ nên số nghiệm của phương trình $(1)$ cũng là số nghiệm của hệ đã cho. Viết vế trái của $(1)$ là $f(t)$ dưới dạng
$$f(t) = (t - 2)g(t), \quad g(t) = t^3 + 3t^2 + 6t + 1000.$$
Ta có: $g'(t) = 3t^2 + 6t + 6 > 0$ $\forall t$, $g(0) = 1000 > 0$, nên phương trình $g(t) = 0$ có $1$ nghiệm âm duy nhất $t_0 \ne 2$.

Vậy hệ phương trình đã cho có $2$ hệ nghiệm (ứng với $t = 2$ và $t_0$).

*Nhận xét:*
1. Một số các bạn khác giải theo cách tương tự như đã trình bày theo các kiểu đặt ẩn phụ khác.
2. Nghiệm của phương trình $g(t) = 0$ có thể tìm được theo cách đặt $t = 2v - 1$. Khi đó ta được phương trình:
$$4v^3 + 3v = -498.$$
Vì vậy nghiệm của $(1)$ có dạng: $t = 2$, $t = 2v - 1$ với $v = \dfrac{1}{2}\left(a^{1/3} + \dfrac{1}{a^{1/3}}\right)$ với $a$ là nghiệm của phương trình bậc hai: $\dfrac{1}{2}\left(a + \dfrac{1}{a}\right) = -498$.
3. Tòa soạn nhận được gần 200 bài giải. Các tỉnh có số bài gửi nhiều là Vĩnh Phúc, Hải Dương, Hà Nội (cùng nhiều bạn có lời giải tốt ở Phú Thọ, Nam Định, Hưng Yên, Thanh Hóa, Nghệ An, Quảng Trị, Lâm Đồng). — *Nguyễn Văn Mậu*

## Bài T7/270

*Dãy số $(u_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi:*
$$u_0 = 1, \quad u_1 = -1, \quad u_{n+1} = ku_n - u_{n-1} \quad \text{với mọi } n = 1, 2, 3, \dots$$
*Tìm tất cả các giá trị hữu tỉ của $k$ để dãy $(u_n)$ là tuần hoàn.*

**Lời giải.** *(của bạn Lê Tâm, 9G, THCS Kỳ Anh, Hà Tĩnh và một số bạn khác).* Ta xét ba trường hợp sau:

*Trường hợp 1:* $|k| > 2$.

Dùng bất đẳng thức $|u_{n+1}| \ge |k| \cdot |u_n| - |u_{n-1}| > 2|u_n| - |u_{n-1}| \ge |u_n|$ nếu $|u_n| \ge |u_{n-1}| > 0$.

Ta suy ra $|u_0| = |u_1| < |u_2| < |u_3| < \dots$ Do đó $(u_n)$ không là dãy số tuần hoàn.

*Trường hợp 2:* $|k| \le 2$, $k$ là số hữu tỉ nhưng $k$ không là số nguyên, tức là $k = \dfrac{p}{q}$, $p \in \mathbb{Z}$, $q \in \mathbb{N}^*$, $q \ge 2$, $(p, q) = 1$.

Ta có $u_2 = \dfrac{p}{q}u_1 - u_0 = \dfrac{-p - q}{q}$.

Quy nạp theo $n$, giả sử $u_i = \dfrac{p_i}{q^{i-1}}$, $p_i \in \mathbb{Z}$, $(p_i, q) = 1$ với mọi $i = 1, 2, \dots, n$. $(1)$

Khi đó
$$u_{n+1} = \frac{p}{q} \cdot u_n - u_{n-1} = \frac{p \cdot p_n - q^2 \cdot p_{n-1}}{q^n} = \frac{p_{n+1}}{q^n},$$
trong đó $p_{n+1} = p \cdot p_n - q^2 \cdot p_{n-1} \in \mathbb{Z}$ thỏa mãn $(p_{n+1}, q) = 1$.

Do $q \ge 2$, từ $(1)$ ta suy ra $u_n \ne u_m$ với mọi $n \ne m$. Nói riêng $(u_n)$ không là dãy số tuần hoàn.

*Trường hợp 3:* $|k| \le 2$, $k \in \mathbb{Z}$. Có $5$ giá trị của $k$ như vậy:

1. $k = 2$: $u_{n+1} = 2u_n - u_{n-1}$ với mọi $n = 1, 2, \dots$, tức là $(u_n)$ là cấp số cộng có công sai bằng $u_1 - u_0 = -2$. Nói riêng ta có $u_0 > u_1 > u_2 > \dots$ Hệ quả: $(u_n)$ không là dãy số tuần hoàn.
2. $k = 1$: $u_2 = -2, u_3 = -1, u_4 = 1, u_5 = 2, u_6 = 1, u_7 = -1, \dots$, $(u_n)$ là dãy số tuần hoàn với chu kì bằng $6$.
3. $k = 0$: $(u_n)$ là dãy số tuần hoàn với chu kì bằng $4$ có dạng: $1, -1, -1, 1, 1, -1, \dots$
4. $k = -1$: $(u_n)$ là dãy số tuần hoàn với chu kì bằng $3$ có dạng: $1, -1, 0, 1, -1, 0, \dots$
5. $k = -2$: $(u_n)$ là dãy số tuần hoàn với chu kì bằng $2$ có dạng: $1, -1, 1, -1, \dots$

Vậy có bốn giá trị hữu tỉ của $k$ là $-2, -1, 0, 1$ để $(u_n)$ là dãy số tuần hoàn.

*Nhận xét:*
1. Có 34 bạn có lời giải đúng.
2. Một số bạn đã giải đúng khi dùng kết quả của lí thuyết đa thức để lập luận cho trường hợp 2: giả sử $t$ là chu kì của dãy số $(u_n)$, ta có $u_t - u_0 = 0$. Nhận xét rằng $t \ge 2$ và $u_t - u_0$ là một đa thức với hệ số nguyên của biến số $k$, đa thức này có bậc bằng $(t - 1)$ và hệ số cao nhất bằng $u_1 = -1$. Theo một kết quả đã biết trong lí thuyết đa thức, từ $k$ là số hữu tỉ suy ra $k$ là số nguyên. — *Nguyễn Minh Đức*

## Bài T8/270

*Tìm tất cả các hàm số tăng thực sự $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn đồng thời hai điều kiện sau:*

*a) $f(2n) = f(n) + n$ với mọi $n \in \mathbb{N}^*$.*

*b) Nếu $f(n)$ là số chính phương thì $n$ là số chính phương.*

**Lời giải.** *(của bạn Bùi Ngọc Hân, lớp 10T, trường THPT Lam Sơn, Thanh Hóa; Phạm Đăng Khoa, 11, PTCT, ĐHSP Vinh).*

Do $f$ là tăng thực sự nên
$$f(n) < f(n + 1) < \dots < f(2n) = f(n) + n.$$
Thành thử $f(n + 1) = f(n) + 1$.

Đặt $f(1) = a$ ta có $f(n) = a + n - 1$.

Thay $n = a^2 + a + 2$ ta suy ra
$$f(a^2 + a + 2) = a + a^2 + a + 1 = (a + 1)^2 \implies a^2 + a + 2 \text{ là số chính phương.}$$
Mặt khác $a^2 < a^2 + a + 2 < (a + 2)^2 \implies a^2 + a + 2 = (a + 1)^2 \implies a = 1$.

Vậy $f(n) = n$. Thử lại ta thấy thỏa mãn.

*Nhận xét:* Bài toán này được khá đông các bạn tham gia giải và tất cả các bạn đều chứng minh rằng $f(n) = n$ là hàm duy nhất cần tìm. Tuy nhiên có một số bạn lập luận không chính xác hoặc quá dài dòng. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Thái Nguyên, Yên Bái, Sơn La, Phú Thọ, Hà Nội, Hải Dương, Hà Giang, Khánh Hòa, TP Hồ Chí Minh, Thừa Thiên – Huế, Nghệ An. — *Đặng Hùng Thắng*

## Bài T9/270

*Cho tam giác $ABC$ có ba góc nhọn với trực tâm $H$. Gọi diện tích các tam giác $HAB, HBC, HCA$ lần lượt là $S_1, S_2, S_3$. Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi*
$$\frac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} = \frac{4R}{r}.$$

**Lời giải.** *(của bạn Nguyễn Trung Lập, 12A1, chuyên Vĩnh Phúc).*

Ta có:
$$\frac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} = \frac{1}{S_1 S_2 S_3}\left[\frac{(S_1 + S_2) + (S_2 + S_3) + (S_3 + S_1)}{3}\right]^3 \ge \frac{S_1 + S_2}{S_3} \cdot \frac{S_2 + S_3}{S_1} \cdot \frac{S_3 + S_1}{S_2} \qquad (1)$$
(Bất đẳng thức Côsi).

Gọi $A_1, B_1, C_1$ là hình chiếu của $H$ trên $BC, CA, AB$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-13-t9-270.svg' | relative_url }}" alt="Tam giác nhọn ABC với trực tâm H và ba đường cao AA1, BB1, CC1">
  <figcaption>Hình vẽ bài T9/270</figcaption>
</figure>

Ta có:
$$\frac{S_1 + S_2}{S_3} = \frac{HB}{HB_1} = \frac{HB}{HA} \cdot \frac{HA}{HB_1} = \frac{\sin HAB}{\sin HBA} \cdot \frac{1}{\sin HAC} = \frac{\cos B}{\cos A \cos C} \quad (\text{định lí hàm số sin}).$$

Tương tự với các tỉ số khác ta có:
$$\begin{aligned}
\frac{S_1 + S_2}{S_3} \cdot \frac{S_2 + S_3}{S_1} \cdot \frac{S_3 + S_1}{S_2}
&= \frac{1}{\cos A \cos B \cos C} \\
&\ge \frac{8}{(\cos B + \cos C)(\cos C + \cos A)(\cos A + \cos B)} \\
&= \frac{1}{\cos\dfrac{B + C}{2}\cos\dfrac{B - C}{2}\cos\dfrac{C + A}{2}\cos\dfrac{C - A}{2}\cos\dfrac{A + B}{2}\cos\dfrac{A - B}{2}} \\
&\ge \frac{1}{\cos\dfrac{B + C}{2}\cos\dfrac{C + A}{2}\cos\dfrac{A + B}{2}} \\
&= \frac{1}{\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}} = \frac{4R}{r}. \qquad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra: $\dfrac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} \ge \dfrac{4R}{r}$.

Đẳng thức xảy ra $\iff \begin{cases} S_1 = S_2 = S_3 \\ A = B = C \end{cases} \iff \triangle ABC$ đều.

Vậy $\dfrac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} = \dfrac{4R}{r} \iff \triangle ABC$ đều (đpcm).

*Nhận xét:*
1. Bài này có 180 bạn tham gia giải. Không dưới 20 bạn giải sai. Sai lầm cơ bản thể hiện như sau: Ta có các bất đẳng thức hiển nhiên $\dfrac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} \ge 8$ $(3)$ (Côsi) và $\dfrac{4R}{r} \ge 8$ $(4)$; từ đầu bài $\dfrac{8(S_1 + S_2 + S_3)^3}{27 S_1 S_2 S_3} = \dfrac{4R}{r}$ suy ra đẳng thức xảy ra ở $(3), (4)$!!
2. Nhiều bạn chuyển $(3)$ thành bất đẳng thức tương đương: $\operatorname{tg} A \operatorname{tg} B \operatorname{tg} C \ge 3\sqrt{3}\dfrac{R}{2r}$. Chú ý rằng bất đẳng thức này mạnh hơn bất đẳng thức thông thường: $\operatorname{tg} A \operatorname{tg} B \operatorname{tg} C \ge 3\sqrt{3}$.
3. Các bạn có lời giải tốt đến từ Quảng Trị, Hải Phòng, Vĩnh Phúc, Khánh Hòa, Huế, Hà Nội... — *Nguyễn Minh Hà*

## Bài T10/270

*Một điểm $P$ nằm trong tứ diện $ABCD$. Kí hiệu $d_1, d_2, d_3, d_4$ là khoảng cách từ $P$ đến các đỉnh của tứ diện và $h_1, h_2, h_3, h_4$ là khoảng cách từ $P$ đến các mặt của tứ diện. Chứng minh rằng:*
$$d_1 + d_2 + d_3 + d_4 \ge 2\left(\sqrt{h_1 h_2} + \sqrt{h_1 h_3} + \sqrt{h_1 h_4} + \sqrt{h_2 h_3} + \sqrt{h_2 h_4} + \sqrt{h_3 h_4}\right). \qquad (*)$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Dựa theo Dương Hà Phú, 11A1, THPT chuyên Vĩnh Phúc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-13-t10-270-h1.svg' | relative_url }}" alt="Tứ diện ABCD với điểm P, khoảng cách d1, h1 và đường cao c1">
  <figcaption>Hình 1 (Bài T10/270)</figcaption>
</figure>

Gọi $c_1, c_2, c_3, c_4$ lần lượt là độ dài các đường cao của tứ diện hạ từ các đỉnh $A, B, C, D$; thế thì dễ thấy rằng
$$d_i + h_i \ge c_i \quad (i = 1, 2, 3, 4) \qquad (1)$$
và đẳng thức xảy ra, chẳng hạn $d_1 + h_1 = c_1$, khi và chỉ khi $P$ thuộc đường cao $AA'$.

Ngoài ra, bằng phương pháp thể tích, ta thiết lập được hệ thức sau:
$$\frac{h_1}{c_1} + \frac{h_2}{c_2} + \frac{h_3}{c_3} + \frac{h_4}{c_4} = 1. \qquad (2)$$

Mặt khác, áp dụng BĐT Bunhicốpki, ta được:
$$\frac{h_1}{c_1} + \frac{h_2}{c_2} + \frac{h_3}{c_3} + \frac{h_4}{c_4} \ge \frac{\left(\sqrt{h_1} + \sqrt{h_2} + \sqrt{h_3} + \sqrt{h_4}\right)^2}{c_1 + c_2 + c_3 + c_4}. \qquad (3)$$

Từ $(2)$ và $(3)$, ta được:
$$c_1 + c_2 + c_3 + c_4 \ge h_1 + h_2 + h_3 + h_4 + 2\left(\sum_{1 \le i < j \le 4} \sqrt{h_i h_j}\right). \qquad (4)$$

Cuối cùng, từ các BĐT $(1)$ và $(4)$, ta thu được BĐT $(*)$ cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-13-t10-270-h2.svg' | relative_url }}" alt="Tứ diện trực tâm ABCD với trực tâm P và đường vuông góc chung MN">
  <figcaption>Hình 2 (Bài T10/270)</figcaption>
</figure>

Đẳng thức xảy ra ở $(*)$ khi và chỉ khi đẳng thức đồng thời xảy ra ở các hệ thức $(1)$ và $(3)$.

Các đẳng thức $(1)$ xảy ra khi và chỉ khi $P$ là điểm chung của cả $4$ đường cao của tứ diện, nghĩa là $ABCD$ là một *tứ diện trực tâm* và $P$ trùng với trực tâm $H$ của nó.

Còn đẳng thức xảy ra ở BĐT $(3)$ khi và chỉ khi
$$\frac{h_1}{c_1^2} = \frac{h_2}{c_2^2} = \frac{h_3}{c_3^2} = \frac{h_4}{c_4^2}; \qquad (5)$$
hay là, khi và chỉ khi:
$$S_1^2 h_1 = S_2^2 h_2 = S_3^2 h_3 = S_4^2 h_4, \qquad (6)$$
trong đó $S_1, S_2, S_3, S_4$ lần lượt là diện tích các tam giác $BCD, CDA, DAB, ABC$.

Như vậy, đẳng thức xảy ra ở $(*)$ khi và chỉ khi $ABCD$ là một tứ diện trực tâm, đồng thời thỏa mãn thêm các đẳng thức $(5)$, hoặc $(6)$.

Vì $ABCD$ là tứ diện trực tâm có trực tâm là điểm $P$ nên các mặt phẳng $(ABP)$ và $(CDP)$ cắt nhau theo đường vuông góc chung $MN$ (đi qua $P$) của cặp cạnh đối diện $CD$ và $AB$, $M$ trên $CD$ và $N$ trên $AB$. Lại vì $P$ nằm trong tứ diện nên $P$ cũng là trực tâm các tam giác (nhọn) $ABM, CDN$. Xét tam giác $ABM$ vuông góc với $CD$ ở $M$; đặt $\angle AMN = \angle PMB' = \alpha$ và $\angle BMN = \angle PMA' = \beta$, $\left(\alpha, \beta \in \left(0, \dfrac{\pi}{2}\right)\right)$. Ta được các hệ thức sau:
$$\frac{AM}{BM} = \frac{S_2}{S_1}, \quad \frac{h_1}{h_2} = \frac{PA'}{PB'} = \frac{\sin\beta}{\sin\alpha} \quad \text{và} \quad \frac{AM}{BM} = \frac{\cos\beta}{\cos\alpha}.$$

Từ đó và từ $(6)$, ta suy ra:
$$\frac{h_1}{h_2} = \frac{S_2^2}{S_1^2} \iff \frac{\sin\beta}{\sin\alpha} = \frac{\cos^2\beta}{\cos^2\alpha} = \frac{1 - \sin^2\beta}{1 - \sin^2\alpha}$$
$$\iff (\sin\alpha - \sin\beta)(1 + \sin\alpha\sin\beta) = 0 \quad \left(\text{vì } 0 < \alpha, \beta < \frac{\pi}{2} \text{ nên } 1 + \sin\alpha\sin\beta \ne 0\right)$$
$$\iff \sin\alpha = \sin\beta \iff \alpha = \beta \iff \triangle MAB \text{ cân ở } M \iff PA = PB \quad (\text{vì } P \in MN).$$

Chứng minh tương tự, ta đi đến kết luận: $(5) \implies PA = PB = PC = PD$ và do đó $P \equiv O$ (tâm cầu ngoại tiếp $ABCD$).

Vậy: Đẳng thức xảy ra ở $(*)$ khi và chỉ khi $ABCD$ là một tứ diện trực tâm, đồng thời trực tâm trùng với tâm $O$ mặt cầu ngoại tiếp và điểm $P$ là tâm của nó. Từ đây, dễ dàng chứng minh được rằng $ABCD$ là một *tứ diện đều* và $P \equiv O$.

*Nhận xét:*
1. Hầu hết các bạn chỉ giải đúng phần đầu của bài toán, nghĩa là chứng minh đúng BĐT $(*)$. Đa số không chỉ ra được hoặc không chứng minh chặt chẽ khi nào và chỉ khi nào xảy ra đẳng thức ở $(*)$. Cũng còn nhiều bạn chỉ đưa ra $ABCD$ là tứ diện đều mà không chứng minh!
2. Có nhiều cách lập luận để đi đến kết luận: Đẳng thức xảy ra ở $(*)$ khi và chỉ khi $ABCD$ là tứ diện đều. Chẳng hạn, bạn *Ngụy Đức Thuận*, 11T, THPT thị xã Cao Lãnh, Đồng Tháp đã chứng minh đúng: Đẳng thức xảy ra ở $(*) \iff ABCD$ là một tứ diện trực tâm nhận $P$ làm trực tâm và
$$\frac{\sqrt{h_1}}{d_1 + h_1} = \frac{\sqrt{h_2}}{d_2 + h_2} = \frac{\sqrt{h_3}}{d_3 + h_3} = \frac{\sqrt{h_4}}{d_4 + h_4}.$$
Sau đó, chứng minh dễ dàng rằng: $d_1 h_1 = d_2 h_2 = d_3 h_3 = d_4 h_4$ $(7)$. Rồi từ đó thiết lập được hệ thức:
$$\frac{\sqrt{h_1}}{\sqrt{h_2}} = \frac{d_1 + h_1}{d_2 + h_2} = \frac{\sqrt{d_2}}{\sqrt{d_1}},$$
rồi đưa đến:
$$\sqrt{d_1 h_1}\left(\sqrt{h_1} - \sqrt{h_2}\right) = \left(\sqrt{d_2} - \sqrt{d_1}\right)\left(d_1 + \sqrt{d_1 d_2} + d_2\right). \qquad (8)$$
Nếu $d_1 \ne d_2$ thì từ $(7)$ và $(8)$, suy ra $\sqrt{h_1 h_2} = \sqrt{d_1 d_2} + d_1 + d_2$ và do đó dẫn đến mâu thuẫn (vì $h_1 < d_2$ và $h_2 < d_1$ nên $\sqrt{h_1 h_2} < \sqrt{d_1 d_2}$). Vậy phải có: $d_1 = d_2$ và $h_1 = h_2$. Chứng minh tương tự, ta được $d_1 = d_2 = d_3 = d_4$ và $h_1 = h_2 = h_3 = h_4$; do đó $d_1 + h_1 = d_2 + h_2 = d_3 + h_3 = d_4 + h_4$. Từ đó điểm $P \equiv H \equiv O \equiv I$ và $ABCD$ là một tứ diện trực tâm và trực tâm $P$ trùng với tâm các mặt cầu nội và ngoại tiếp, do đó suy ra $ABCD$ là một tứ diện đều.
3. Ngoài hai bạn trên, nhiều bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Hải Dương, Hưng Yên, Hải Phòng, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đà Nẵng, TP Hồ Chí Minh. — *Nguyễn Đăng Phát*

## Bài L1/270

*Một vệ tinh có khối lượng $m$, bay vòng quanh Trái đất (có khối lượng $M$ và bán kính $R$) trên một quỹ đạo ổn định ở độ cao $h$. Người ta cần phải thay đổi quỹ đạo sao cho độ cao của quỹ đạo tăng thêm một lượng $\Delta h$ ($\Delta h \ll h$).*

*1) Hãy xác định sự biến thiên động năng và thế năng của vệ tinh.*

*2) Cần phải cung cấp cho vệ tinh một năng lượng bằng bao nhiêu để thực hiện sự di chuyển quỹ đạo đó bằng cách phóng một tên lửa phụ?*

*Cho biết: $m = 1{,}20 \cdot 10^3\text{ kg}$; $M = 5{,}58 \cdot 10^{24}\text{ kg}$; $h = 900 \cdot 10^3\text{ m}$; $\Delta h = 50 \cdot 10^3\text{ m}$; $G = 6{,}67 \cdot 10^{-11}\text{ N}\cdot\text{m}^2/\text{kg}^2$; $R = 6{,}37 \cdot 10^6\text{ m}$.*

**Hướng dẫn giải.** Trước hết xác định mối liên hệ giữa động năng với thế năng của vệ tinh: $F_{\text{hấp dẫn}} = F_{\text{hướng tâm}}$, suy ra $mv^2 = \dfrac{GmM}{r}$ và do đó $E_đ = \dfrac{mv^2}{2} = \dfrac{GmM}{2r}$.

Mặt khác $E_t = -\dfrac{GmM}{r}$, suy ra $E_đ = -\dfrac{1}{2}E_t$ $(1)$, và từ đó $E = E_đ + E_t = \dfrac{1}{2}E_t$ $(2)$.

1) $\Delta E_đ = \dfrac{mv_2^2}{2} - \dfrac{mv_1^2}{2} = \dfrac{GmM}{2}\left(\dfrac{1}{R + h + \Delta h} - \dfrac{1}{R + h}\right) \approx -2{,}1 \cdot 10^8\text{ J}$ (khi chuyển sang quỹ đạo mới, động năng của vệ tinh giảm đi $2{,}1 \cdot 10^8\text{ J}$).

Theo $(1)$: $\Delta E_t = -2\Delta E_đ = 4{,}2 \cdot 10^8\text{ J}$ (khi chuyển sang quỹ đạo mới thế năng của vệ tinh tăng lên).

2) Theo $(2)$, ta có: $\Delta E = \dfrac{1}{2}\Delta E_t = 2{,}1 \cdot 10^8\text{ J}$. Cần phải cung cấp cho vệ tinh một năng lượng bằng $2{,}1 \cdot 10^8\text{ J}$.

*Nhận xét:* Các em có lời giải đúng và gọn đến từ Hà Nội, Tây Ninh, Quảng Bình, Quảng Ngãi, Nam Định, Hải Phòng, Hà Tĩnh, Thanh Hóa, Quảng Nam, Vĩnh Phúc. — *Mai Anh*

## Bài L2/270

*Một đĩa compac có đường rãnh ghi là một đường xoắn ốc mà bán kính trong là $R_1 = 2{,}5\text{ cm}$ và bán kính ngoài là $R_2 = 5{,}8\text{ cm}$, khoảng cách giữa hai đoạn xoắn ốc kế tiếp nhau là $a = 1{,}6\,\mu\text{m}$. Hãy tính:*

*a) Độ dài của đường rãnh ghi;*

*b) Thời gian phát lại đĩa, nếu đĩa được quét với vận tốc dài không đổi $v = 130\text{ cm/s}$.*

**Hướng dẫn giải.**

a) Có thể tính độ dài $s$ bằng cách lấy tích phân
$$s = \int_{R_1}^{R_2} \frac{2\pi}{a} R\,dR = \frac{\pi}{a}\left(R_2^2 - R_1^2\right) \approx 5378\text{ m}.$$

Hoặc bằng lập luận sau: Vì $a \ll R_1$ nên có thể coi gần đúng đường xoắn ốc là các đường tròn liên tiếp mà bán kính lập thành một cấp số cộng với số công sai là $a$:
$$r_1 = R_1; \;\dots;\; r_{i+1} = r_i + a; \;\dots;\; r_n = R_2;$$
số đường tròn $n = \dfrac{R_2 - R_1}{a}$ và
$$s = 2\pi \sum_{i=1}^n r_i = 2\pi \frac{(R_1 + R_2)n}{2} = \frac{\pi}{a}\left(R_2^2 - R_1^2\right).$$

b) Thời gian phát lại:
$$t = \frac{s}{v} \approx 4137\text{ s} = 1\text{h}8\text{m}57\text{s}.$$

*Nhận xét:* Đáng tiếc là nhiều em không biết làm tròn số, chẳng hạn đã viết $s = 537801{,}4\text{ cm}$! Các em có lời giải đúng và gọn đến từ Hà Nội, Vĩnh Phúc, Nghệ An, Quảng Nam, Hà Tây. — *Mai Anh*

> **Cùng bạn đọc:** *Những gương mặt, những tấm lòng dành cho Toán học và Tuổi trẻ* xuất hiện như một chuyên mục từ số 1.1999 nhân chuẩn bị kỉ niệm 35 năm ngày THTT ra số đầu tiên. Đến nay đã giới thiệu được 64 nhà toán học, nhà giáo là những sáng lập viên, ủy viên hội đồng biên tập, cộng tác viên từng có bài trên THTT. Một số nhà toán học hay cộng tác viên khác, vì một số lí do, chưa có bài giới thiệu trên 16 số tạp chí vừa qua. Sau này tạp chí sẽ tiếp tục giới thiệu các tác giả cùng với bài viết. Do khuôn khổ tờ báo, chúng tôi không thể giới thiệu được kĩ hơn tiểu sử và các công trình nghiên cứu như một số độc giả đã đề nghị. THTT chân thành cảm ơn các quý vị đã gửi ảnh và bài giới thiệu cho Tòa soạn. — *THTT*
