---
layout: thtt_article
title: "Phương pháp quy nạp Toán học"
slug: "09-phuong-phap-quy-nap-toan-hoc"
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 518
month: 8
year: 2020
magazine_pages: "32–41"
pages: "32–41"
lang: vi
permalink: /thtt/518/09-phuong-phap-quy-nap-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Giới thiệu.** Phương pháp quy nạp là cách gọi tắt cho phương pháp quy nạp Toán học, một trong số những phương pháp chứng minh cơ bản nhất của Toán học. Nguyên lý nền tảng (nguyên lý quy nạp) và cách sử dụng phương pháp đã khá quen thuộc với bạn đọc học và làm Toán. Trong bài viết này ta sẽ nhìn lại phương pháp dưới góc độ kết hợp với các kỹ thuật, ý tưởng chứng minh khác, qua đó thấy được tính hiệu quả của phương pháp.

## 1. Nguyên lý quy nạp Toán học

### a) Nguyên lý quy nạp Toán học

*Với $P_n$ là một mệnh đề ($n$ là một số tự nhiên). Giả sử rằng:*
- *$P_1$ là một mệnh đề đúng.*
- *Nếu $k \ge 1$ và $P_k$ đúng thì $P_{k + 1}$ cũng đúng.*

*Khi đó $P_n$ đúng với mọi $n$.*

Cách chứng minh dựa trên nguyên lý quy nạp Toán học được gọi là phương pháp quy nạp. Nói cách khác phương pháp quy nạp bao gồm hai bước sau:
- **Bước cơ sở:** Kiểm tra mệnh đề đúng với $n = 1$ (có thể xuất phát là $n = n_0$ nào đó).
- **Bước quy nạp:** Giả sử mệnh đề đúng với $n = k$, cố gắng chứng minh nó cũng đúng với $n = k + 1$.

Khi đó mệnh đề sẽ đúng với mọi $n$.

### b) Thí dụ minh họa

**Bài toán 1.** *Với bảng kích thước $7^n \times 7^n$ ($n \in \mathbb{N}^*$) bị xóa một ô nào đó. Chứng minh rằng bảng có thể phủ được bởi các L-tromino.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-tromino.svg' | relative_url }}" alt="Hình L-tromino">
</figure>

**Lời giải.** Ta chứng minh bằng quy nạp.

Với $n = 1$, vì tính đối xứng của bảng nên ta có thể giả sử vị trí của ô bị xóa là $(i; j)$ (ô thuộc hàng $i$ cột $j$) với $1 \le i, j \le 4$. Ta chia bảng tùy theo vị trí ô bị xóa như các hình vẽ sau (mỗi phần hình chữ nhật nhỏ có kích thước là $2 \times 3$ hoặc $3 \times 2$, dễ dàng phủ được bởi $2$ L-tromino):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-hinh1-6.svg' | relative_url }}" alt="Hình 1 đến Hình 6: Cách chia bảng 7x7 với ô bị xóa ở (1;1), (1;2), (1;3), (1;4), (2;2), (2;3)">
  <figcaption>Hình 1–6: Các cách chia bảng $7 \times 7$ cho $(i; j) \in \{(1;1), (1;2), (1;3), (1;4), (2;2), (2;3)\}$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-hinh7-10.svg' | relative_url }}" alt="Hình 7 đến Hình 10: Cách chia bảng 7x7 với ô bị xóa ở (2;4), (3;3), (3;4), (4;4)">
  <figcaption>Hình 7–10: Các cách chia bảng $7 \times 7$ cho $(i; j) \in \{(2;4), (3;3), (3;4), (4;4)\}$.</figcaption>
</figure>

Giả sử kết luận đúng với $n = k$, ta chứng minh nó đúng với $n = k + 1$. Thật vậy, ta chia bảng $7^{k + 1} \times 7^{k + 1}$ thành $7^k \times 7^k$ hình vuông kích thước $7 \times 7$. Khi đó ô vuông đơn vị bị xóa sẽ thuộc về một hình $7 \times 7$ nào đó. Theo giả thiết quy nạp trong trường hợp $n = 1$, hình này có thể phủ được bởi các L-tromino.

Với phần còn lại của bảng, ta xem mỗi hình $7 \times 7$ như một ô vuông đơn vị, hình $7 \times 7$ chứa ô bị xóa đã phủ bên trên như một ô đơn vị bị xóa. Theo giả thiết quy nạp với $k$ bảng sẽ được phủ bởi các L-tromino mới (là L-tromino ghép bởi ba hình vuông $7 \times 7$).

Vấn đề còn lại là ta chứng minh L-tromino mới có thể phủ được bởi các L-tromino ban đầu. Để thực hiện được điều đó, ta đặt một L-tromino ban đầu lên phần giao của ba hình $7 \times 7$ như **hình 11**. Khi đó, theo trường hợp với $n = 1$ phần L-tromino mới này có thể phủ được bởi các L-tromino ban đầu. Bài toán được giải.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-hinh11.svg' | relative_url }}" alt="Hình 11: Phủ L-tromino ghép từ ba hình vuông 7x7 bằng cách đặt một L-tromino ở phần giao">
  <figcaption>Hình 11</figcaption>
</figure>

*Nhận xét 1.* Khi sử dụng phương pháp quy nạp ta cần lưu ý một số vấn đề, kỹ thuật sau:
- Bước cơ sở là quan trọng (dù kiểm tra không quá khó), đây là nền tảng để bước quy nạp có thể vận hành, bỏ qua bước này rất có thể dẫn đến sai sót.
- Trong bước quy nạp, đôi lúc ta cần áp dụng giả thiết quy nạp cho các trường hợp của $k, k - 1, k - 2, \dots$ mới có thể chứng minh được cho trường hợp $k + 1$.
- Bước quy nạp thường được kết hợp với một số kỹ thuật như là tách ghép, thêm bớt (với các bài toán đại số, số học), đánh giá (với các bài toán BĐT), chia hình, tô màu (với các bài toán tổ hợp), và các kỹ thuật khác nữa.

Để thấy rõ hơn về ba nhận xét trên mời bạn đọc đến với một số bài toán sau (điều này là cần thiết với bạn đọc mới tiếp cận với phương pháp quy nạp).

**Bài 1.** Với $n$ là một số tự nhiên. Chứng minh rằng $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$.

**Bài 2.** Với $\{F_n\}_{n \ge 0}$ là dãy số được xác định bởi $\begin{cases} F_0 = F_1 = 1 \\ F_{n + 1} = F_n + F_{n - 1}, n \ge 1. \end{cases}$ Chứng minh rằng
$$F_1 F_2 + F_2 F_3 + \dots + F_{2n - 1} F_{2n} = F_{2n}^2.$$

**Bài 3.** Với $\alpha$ là một số thực thỏa mãn $\alpha + \frac{1}{\alpha}$ là một số nguyên. Chứng minh rằng $\alpha^n + \frac{1}{\alpha^n}$ cũng là một số nguyên với mọi $n \in \mathbb{N}$.

**Bài 4.** Với $n$ là một số nguyên dương. Chứng minh rằng:
$$1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{n^2} \le 2 - \frac{1}{n}.$$

**Bài 5.** Với $n$ là một số tự nhiên và $n \ge 2$. Cho $2n$ điểm trong không gian, các điểm này được nối với nhau theo một cách nào đó bởi đúng $n^2 + 1$ đoạn thẳng khác nhau. Chứng minh rằng luôn tồn tại ba điểm nào đó được nối cạnh đôi một với nhau.

**Bài 6.** Với bảng ô vuông kích thước $2^n \times 2^n$ bị xóa một ô nào đó. Chứng minh rằng bảng có thể phủ được bởi các L-tromino, biết rằng các L-tromino có thể xoay.

**Bài 7.** Một hình lập phương kích thước $2 \times 2 \times 2$ (được ghép thành từ $8$ hình lập phương đơn vị) bị mất đi một hình lập phương đơn vị gọi là hình lập phương khuyết. Chứng minh rằng với $m$ nguyên dương thì khối lập phương $2^m \times 2^m \times 2^m$ bị mất đi một hình lập phương đơn vị có thể được ghép thành từ các hình lập phương khuyết.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-cube.svg' | relative_url }}" alt="Hình lập phương khuyết 2x2x2">
</figure>

## 2. Phương pháp quy nạp và một số kỹ thuật kết hợp

Trong mục này ta sẽ đến với một số kỹ thuật được kết hợp khi sử dụng phương pháp quy nạp. Qua đó, bạn đọc sẽ thấy tính đa dạng, linh hoạt của phương pháp quy nạp cũng như vẻ đẹp mà nó ẩn chứa. Tất cả chỉ phụ thuộc vào cách mà ta vận hành cho từng bài toán.

### a) Quy nạp nhảy bước

Ta đến với ví dụ điển hình thể hiện cho cách quy nạp nhảy bước: Quy nạp kiểu Cauchy.

**Bài toán 2 (AM–GM).** *Với $a_1, a_2, \dots, a_n$ là các số thực không âm. Chứng minh rằng:*
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}.$$

**Lời giải.** Trước tiên ta thấy rằng BĐT đúng với $n = 2$. Giả sử BĐT đúng với $n = 2^k$, ta chứng minh nó đúng với $n = 2^{k + 1}$. Xét các số $a_1, a_2, \dots, a_{2^{k + 1}}$. Áp dụng giả thiết quy nạp với $n = 2^k$, ta có:
$$\frac{a_1 + a_2 + \dots + a_{2^{k + 1}}}{2^{k + 1}} = \frac{a_1 + a_2 + \dots + a_{2^k}}{2^{k + 1}} + \frac{a_{2^k + 1} + a_{2^k + 2} + \dots + a_{2^{k + 1}}}{2^{k + 1}} \ge \frac{\sqrt[2^k]{a_1 a_2 \dots a_{2^k}} + \sqrt[2^k]{a_{2^k + 1} a_{2^k + 2} \dots a_{2^{k + 1}}}}{2}.$$
Áp dụng giả thiết quy nạp với $n = 2$, ta có:
$$\frac{a_1 + a_2 + \dots + a_{2^{k + 1}}}{2^{k + 1}} \ge \frac{\sqrt[2^k]{a_1 a_2 \dots a_{2^k}} + \sqrt[2^k]{a_{2^k + 1} a_{2^k + 2} \dots a_{2^{k + 1}}}}{2} \ge \sqrt{\sqrt[2^k]{a_1 a_2 \dots a_{2^k}} \cdot \sqrt[2^k]{a_{2^k + 1} a_{2^k + 2} \dots a_{2^{k + 1}}}} = \sqrt[2^{k + 1}]{a_1 a_2 \dots a_{2^{k + 1}}}.$$
Vậy BĐT đúng với $n = 2^{k + 1}$.

Tiếp theo, ta giả sử BĐT đúng với $n = k + 1$, ta chứng minh khi đó nó sẽ đúng với $n = k$. Thật vậy, xét $k$ số $a_1, a_2, \dots, a_k$. Áp dụng giả thiết quy nạp cho $n = k + 1$ số:
$$a_1, a_2, \dots, a_k \quad \text{và} \quad \frac{a_1 + a_2 + \dots + a_k}{k}$$
ta có:
$$\frac{a_1 + a_2 + \dots + a_k}{k} = \frac{a_1 + a_2 + \dots + a_k + \dfrac{a_1 + a_2 + \dots + a_k}{k}}{k + 1} \ge \sqrt[k + 1]{a_1 a_2 \dots a_k \cdot \frac{a_1 + a_2 + \dots + a_k}{k}}.$$
Suy ra:
$$\frac{a_1 + a_2 + \dots + a_k}{k} \ge \sqrt[k]{a_1 a_2 \dots a_k}.$$
Như vậy, BĐT đúng với $n = k$.

Tóm lại qua hai quá trình trên ta được:
- BĐT đúng với $n$ bằng $2, 2^2, 2^3, \dots, 2^n, \dots$ (quy nạp bước nhảy theo lũy thừa của hai).
- Vì BĐT đúng với $2^2$ nên theo bước quy nạp lùi (từ $k + 1$ về $k$) ta được BĐT đúng với $n = 2^2 - 1 = 3$. Tương tự vì BĐT đúng với $n = 2^3 = 8$ nên BĐT đúng với $n = 7, 6, 5$. Thực hiện quá trình như vậy, tất cả các trường hợp của $n$ BĐT đều đúng.

Bài toán được chứng minh.

*Nhận xét 2.* Trên là quy nạp nhảy bước, thường được gọi là quy nạp kiểu Cauchy, một cách quy nạp hay về mặt ý tưởng, tinh tế về mặt kỹ thuật. Chính vì vậy mà nhiều tài liệu về BĐT gọi đây là BĐT Cauchy (tuy nhiên một số tài liệu cho rằng BĐT này không do nhà Toán học Cauchy (1789–1857) phát hiện). Số hạng thứ $k + 1$ là $\frac{a_1 + a_2 + \dots + a_k}{k}$ có thể thay thế bằng $\sqrt[k]{a_1 a_2 \dots a_k}$, bạn đọc hãy làm thử.

**Bài toán 3.** *Cho $f(x) = x^{2019} + 2x^{2018} + 3x^{2017} + \dots + 2019x + 2020$ và $a_1, a_2, \dots, a_n$ là các số thực dương. Chứng minh rằng:*
$$\left[f(a_1 a_2 \dots a_n)\right]^n \le f(a_1^n) f(a_2^n) \dots f(a_n^n), \quad \forall n \in \mathbb{N}^*.$$

**Lời giải.** Với $n = 1$ thì BĐT hiển nhiên, với $n = 2$ thì BĐT đúng theo BĐT Bunyakovsky.

Giả sử BĐT đúng với $n = 2^k$, ta chứng minh nó đúng với $n = 2^{k + 1}$. Thật vậy,
$$\begin{aligned}
\left[f(a_1 a_2 \dots a_{2^{k + 1}})\right]^{2^{k + 1}} &= \left\{ \left[ f\left( \overbrace{a_1 a_2 \dots a_{2^k}}^{2^k \text{ số hạng}} \cdot \overbrace{a_{2^k + 1} a_{2^k + 2} \dots a_{2^{k + 1}}}^{2^k \text{ số hạng}} \right) \right]^2 \right\}^{2^k} \\
&\overset{\text{Áp dụng với } n = 2}{\le} \left\{ f\left[ \left( \overbrace{a_1 a_2 \dots a_{2^k}}^{2^k \text{ số hạng}} \right)^2 \right] \cdot f\left[ \left( \overbrace{a_{2^k + 1} a_{2^k + 2} \dots a_{2^{k + 1}}}^{2^k \text{ số hạng}} \right)^2 \right] \right\}^{2^k} \\
&= \left[ f\left( \overbrace{a_1^2 a_2^2 \dots a_{2^k}^2}^{2^k \text{ số hạng}} \right) \right]^{2^k} \cdot \left[ f\left( \overbrace{a_{2^k + 1}^2 a_{2^k + 2}^2 \dots a_{2^{k + 1}}^2}^{2^k \text{ số hạng}} \right) \right]^{2^k} \\
&\overset{\text{Áp dụng với } n = 2^k}{\le} f\left(a_1^{2^{k + 1}}\right) \cdot f\left(a_2^{2^{k + 1}}\right) \dots f\left(a_{2^{k + 1}}^{2^{k + 1}}\right).
\end{aligned}$$

Giả sử BĐT đúng với $n$, ta chứng minh nó đúng với $n - 1$. Thật vậy, với $a_1, a_2, \dots, a_{n - 1}$ là các số thực dương. Áp dụng giả thiết cho $b_1 = \sqrt[n]{a_1^{n - 1}}, b_2 = \sqrt[n]{a_2^{n - 1}}, \dots, b_{n - 1} = \sqrt[n]{a_{n - 1}^{n - 1}}$ và $b_n = \sqrt[n]{a_1 a_2 \dots a_{n - 1}}$, ta có:
$$\left[f(b_1 b_2 \dots b_n)\right]^n \le f(b_1^n) f(b_2^n) \dots f(b_n^n)$$
$$\Leftrightarrow \left[f(a_1 a_2 \dots a_{n - 1})\right]^n \le f(a_1^{n - 1}) f(a_2^{n - 1}) \dots f(a_{n - 1}^{n - 1}) f(a_1 a_2 \dots a_{n - 1})$$
$$\Leftrightarrow \left[f(a_1 a_2 \dots a_{n - 1})\right]^{n - 1} \le f(a_1^{n - 1}) f(a_2^{n - 1}) \dots f(a_{n - 1}^{n - 1}).$$
Vậy bài toán được chứng minh.

*Nhận xét 3.* Hàm số $y = f(x)$ trong bài toán chỉ mang hình thức. Khi ta chọn một hàm $f$ khác đi có thể che giấu được bản chất quy nạp của bài toán. Chẳng hạn, **USSR – năm 1990:** *Với $a, b, c$ là các số thực dương có tổng bằng $1$. Xét tam thức bậc hai $f(x) = ax^2 + bx + c$ và các số thực dương $x_1, x_2, \dots, x_n$ có tích bằng $1$. Chứng minh rằng:* $f(x_1) f(x_2) \dots f(x_n) \ge 1$.

### b) Quy nạp trên cấu hình đặc biệt

Trong bước quy nạp, không phải lúc nào cũng thuận lợi, nhất là các bài toán mà giả thiết quy nạp trở nên rời rạc với điều cần chứng minh. Khi đó, một ý tưởng đơn giản là sử dụng cấu hình đặc biệt của bài toán (lớn nhất, nhỏ nhất,...), cấu hình mà ta có thể sử dụng được giả thiết quy nạp.

**Bài toán 4.** *Trong một buổi tiệc có $n \ge 4$ người sao cho cứ mỗi nhóm nhỏ gồm $4$ người thì có $3$ người nào đó đôi một quen nhau hoặc đôi một không quen nhau. Một nhóm được gọi là nhóm loại 1 nếu mọi người thuộc nhóm đó đôi một quen nhau. Nhóm được gọi là loại 2 nếu mọi người thuộc nhóm đó đôi một không quen nhau. Chứng minh rằng ta có thể chia nhóm $n$ người dự tiệc bên trên thành $2$ nhóm sao cho có một nhóm là nhóm loại 1 và nhóm còn lại là nhóm loại 2 (quy ước rằng một nhóm rỗng hoặc nhóm có đúng một người thì có thể xem là nhóm loại 1 hoặc cũng có thể xem là nhóm loại 2).*

**Lời giải.** Trước tiên, ta diễn đạt lại bài toán dưới dạng đồ thị. Ta xét một đồ thị đầy đủ với tập đỉnh là tập $n$ người. Nếu hai người nào đó là quen nhau thì cạnh nối hai đỉnh tương ứng ta sẽ tô màu xanh. Ngược lại, ta tô cạnh bằng màu đỏ. Bài toán được chuyển đổi là chứng minh rằng ta có thể phân chia tập đỉnh thành hai tập (có thể rỗng) sao cho có một tập mà mỗi cạnh nối hai đỉnh của nó là các cạnh xanh (gọi là tập loại 1) và tập còn lại thỏa mãn mỗi cạnh (nếu có) nối hai đỉnh thuộc nó được tô màu đỏ (gọi là tập loại 2).

Với $n = 4$ kết luận bài toán là hiển nhiên. Giả sử kết luận đúng với $n$, ta chứng minh nó đúng với $n + 1$. Xét đỉnh $X_0$ tùy ý trong $n + 1$ đỉnh. Theo giả thiết quy nạp, tập $n$ đỉnh còn lại (gọi là $V'$) có thể phân hoạch thành hai tập $V_1$ và $V_2$ sao cho hai đỉnh tùy ý thuộc $V_1$ thì được nối cạnh là các cạnh xanh và hai đỉnh tùy ý thuộc $V_2$ thì được nối cạnh là các cạnh đỏ.

- **TH1:** Nếu là tập rỗng $V_1$ hoặc $V_2$, chẳng hạn $V_1 = \varnothing$ thì kết luận bài toán với $n + 1$ là đúng ứng với cách phân chia là $V = \{X_0\} \cup V_2$.
- **TH2:** Ngược lại $V_1$ và $V_2$ khác $\varnothing$, vì số cách phân chia trên là hữu hạn nên ta xét cách phân chia nào đó mà tổng số cạnh đỏ nối từ $X_0$ đến đỉnh thuộc $V_1$ với số cạnh xanh nối từ $X_0$ đến đỉnh thuộc $V_2$ là nhỏ nhất.

Giả sử ta không thể đặt $X_0$ thêm vào tập $V_1, V_2$ tức là tồn tại một đỉnh $Y \in V_1, Z \in V_2$ sao cho $X_0 Y$ là cạnh đỏ và $X_0 Z$ là cạnh xanh.

Không mất tính tổng quát, ta giả sử $YZ$ là cạnh đỏ. Vì số đỉnh của $V'$ là $n \ge 4$ nên ta có hai trường hợp sau:

- **TH2.1:** Với $V_2 = \{Z\}$, xét một đỉnh tùy ý khác thuộc $V_1$, giả sử là $X$. Vì nhóm $4$ đỉnh $X_0, X, Y, Z$ phải có ba đỉnh nào đó lập thành một tam giác xanh hoặc một tam giác đỏ. Điều này kéo theo $XX_0, XZ$ đều phải là cạnh xanh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-graph1.svg' | relative_url }}" alt="Đồ thị minh họa TH2.1 Bài toán 4">
</figure>

Vì tính tùy ý của $X \in V_1$ nên ta thu được kết quả: $X_0, Z$ nối đến tất cả các đỉnh thuộc $V_1 \setminus \{Y\}$ bởi cạnh xanh. Khi đó ta có một cách phân chia tập $V'$ là: $V' = (\{Z\} \cup V_1 \setminus \{Y\}) \cup \{Y\}$.

Với cách phân chia này, tổng số cạnh đỏ nối từ $X_0$ đến đỉnh thuộc $\{Z\} \cup V_1 \setminus \{Y\}$ bé hơn tổng khi ta tính với cách phân chia $V'$ ban đầu. Mâu thuẫn với cách ta chọn cách phân chia bên trên.

- **TH2.2:** Với $|V_2| > 1$. Xét một đỉnh $X$ tùy ý thuộc $V_2$. Khi đó $XY$ phải là cạnh đỏ vì nếu ngược lại bốn đỉnh $X_0, X, Y, Z$ không thỏa mãn giả thiết.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-graph2.svg' | relative_url }}" alt="Đồ thị minh họa TH2.2 Bài toán 4">
</figure>

Xét một cách phân chia khác cho tập $V'$ là $V' = (V_1 \setminus \{Y\}) \cup (V_2 \cup \{Y\})$. Ta thấy rằng với phân chia này thì tổng số cạnh đỏ nối từ $X_0$ đến đỉnh thuộc $V_1 \setminus \{Y\}$ với số cạnh xanh nối từ $X_0$ đến đỉnh thuộc $V_2 \cup \{Y\}$ là bé hơn tổng khi ta tính với cách phân chia $V'$ ban đầu. Điều này mâu thuẫn với cách ta chọn cách phân chia $V'$ bên trên.

Tóm lại cả hai trường hợp đều dẫn tới mâu thuẫn. Suy ra giả sử trên là sai, hay nói cách khác khẳng định bài toán đúng với $n + 1$. Theo nguyên lý quy nạp, bài toán được chứng minh.

**Bài toán 5 (Chọn đội dự thi VMO năm 2021 – Đồng Tháp).** *Viết $n$ số thực có tổng bằng $n - 1$ quanh một đường tròn. Chứng minh rằng ta có thể gắn nhãn cho các số đó theo chiều kim đồng hồ là $x_1, x_2, \dots, x_n$ sao cho:*
$$x_1 + x_2 + \dots + x_k \ge k - 1, \quad \forall 1 \le k \le n.$$

**Lời giải.** Ta chứng minh quy nạp theo $n$. Với $n = 1$ khẳng định trên là hiển nhiên. Giả sử khẳng định đúng với $n$, ta chứng minh nó đúng với $n + 1$. Xét $n + 1$ số thực có tổng bằng $n$. Trong các số này, xét số nhỏ nhất, gọi là $\alpha$. Suy ra $\alpha \le 1$, gọi $\beta$ là số kề với $\alpha$ theo ngược chiều kim đồng hồ. Thay hai số $\alpha, \beta$ bởi số $\alpha + \beta - 1$, ta được $n$ số có tổng bằng $n - 1$. Theo giả thiết quy nạp, ta có thể gắn nhãn cho các số này theo chiều kim đồng hồ sao cho: $x_1 + x_2 + \dots + x_k \ge k - 1, \forall 1 \le k \le n$.

Giả sử với cách đánh số đó số $\alpha + \beta - 1$ đang được đánh là $x_p$. Khi đó ta có một cách đánh thỏa mãn bài toán cho $n + 1$ số là:
$$y_1, y_2, \dots, y_{p - 1}, y_p, y_{p + 1}, y_{p + 2}, \dots, y_{n + 1}$$
với
$$\begin{cases} y_i = x_i, \ \forall i \le p - 1 \\ y_p = \beta \\ y_{p + 1} = \alpha \\ y_{p + 1 + i} = x_{p + i}, \ \forall i \le n - p. \end{cases}$$
Cách đánh này thỏa mãn yêu cầu bài toán. Tức khẳng định bài toán đúng với $n + 1$. Theo nguyên lý quy nạp, bài toán được chứng minh.

### c) Nửa quy nạp

Bước quy nạp trong một số bài toán ta không thể áp dụng ngay giả thiết quy nạp. Khi đó ý tưởng phân chia trường hợp có thể suy nghĩ đến. Có thể ở mỗi trường hợp giả thiết quy nạp được áp dụng một cách khác nhau, thậm chí có một số trường hợp giả thiết quy nạp không thể áp dụng mà phải xử lý theo một hướng khác đi.

**Bài toán 6.** *Trong mặt phẳng cho $n$ (với $n \ge 3$) điểm không đồng thời thẳng hàng. Chứng minh rằng ta có thể vẽ ít nhất $n$ đường thẳng phân biệt nhau sao cho mỗi đường thẳng đi qua ít nhất hai trong số $n$ điểm trên.*

**Lời giải.** Với $n = 3$ khẳng định bài toán là hiển nhiên. Giả sử khẳng định đúng với $n = k$, ta chứng minh nó đúng với $n = k + 1$. Giả sử ta có $k + 1$ điểm là $A_1, A_2, \dots, A_{k + 1}$. Theo định lý Sylvester–Gallai tồn tại một đường thẳng nào đó đi qua đúng hai điểm trong $k + 1$ điểm trên. Không mất tính tổng quát, ta giả sử đường thẳng đó là $\Delta$ và nó đi qua $A_{k + 1}, A_k$. Khi đó ta có hai trường hợp sau:
- **TH1:** Nếu $A_1, A_2, \dots, A_{k - 1}, A_k$ thẳng hàng nhau, giả sử chúng thuộc đường $l$. Khi đó các đường thẳng $A_{k + 1} A_i$ với $i = 1, 2, \dots, k$ là phân biệt nhau đôi một và phân biệt với $l$. Vậy ta có thể vẽ ít nhất $k + 1$ đường thẳng.
- **TH2:** Ngược lại $A_1, A_2, \dots, A_{k - 1}, A_k$ không đồng thời thẳng hàng. Theo giả thiết quy nạp, từ các điểm này ta có thể vẽ được ít nhất $k$ đường thẳng. Hiển nhiên các đường này phân biệt với $\Delta$ (chú ý cách ta chọn đường $\Delta$), do đó ta được $k + 1$ đường thẳng.

Vậy khẳng định trên đúng với $n = k + 1$. Theo nguyên lý quy nạp, bài toán được chứng minh.

### d) Quy nạp kết hợp với phản chứng

Cũng như các phương pháp chứng minh khác, để phương pháp quy nạp hiệu quả hơn ta thường kết hợp với một số phương pháp khác, phương pháp phản chứng là một kết hợp điển hình.

**Bài toán 7 (Canada MO – 2015).** *Tìm tất cả các hàm $f: \mathbb{N}^* \to \mathbb{N}^*$ sao cho*
$$(n - 1)^2 < f(n) f(f(n)) < n^2 + n, \quad \forall n \in \mathbb{N}^*.$$

**Lời giải.** Ta sẽ chứng minh $f(n) = n$ với mọi $n \in \mathbb{N}^*$ bằng phương pháp quy nạp.

Với $n = 1$, ta có $0 < f(1) f(f(1)) < 2$. Suy ra $f(1) = 1$. Giả sử $f(n) = n$ với mọi $n \le k$. Ta chứng minh $f(k + 1) = k + 1$. Giả sử ngược lại, ta có hai trường hợp sau:
- **TH1:** Nếu $f(k + 1) \le k$ khi đó theo giả thiết quy nạp ta được: $f(f(k + 1)) = f(k + 1)$. Kết hợp với điều kiện bài toán, ta được:
$$k^2 < f(k + 1) f(f(k + 1)) = [f(k + 1)]^2 \le k^2.$$
Điều trên là không thể.
- **TH2:** Nếu $f(k + 1) \ge k + 2$, giả sử $f(k + 1) = M \ge k + 2$. Ta được:
$$(k + 2) f(M) \le M \cdot f(M) = f(k + 1) f(f(k + 1)) < (k + 1)^2 + (k + 1) = (k + 1)(k + 2).$$
Vậy nên $f(M) < k + 1 \Rightarrow f(M) \le k$. Theo giả thiết quy nạp khi đó: $f(f(M)) = f(M)$. Kết hợp với điều kiện bài toán, ta được:
$$(M - 1)^2 < f(M) \cdot f(f(M)) = [f(M)]^2 \le k^2 \le (M - 2)^2.$$
Điều trên cũng không thể xảy ra.

Vậy cả hai trường hợp đều không thể, tức ta được $f(k + 1) = k + 1$. Theo nguyên lý quy nạp ta được điều phải chứng minh.

Ngược lại, không khó để có thể bắt gặp một bài toán mà ở đó phương pháp quy nạp quay trở lại hỗ trợ để thực hiện phản chứng. Điều này một mặt nhấn mạnh vai trò của phương pháp quy nạp, mặt khác thể hiện tính liên kết chặt chẽ giữa các phương pháp chứng minh với nhau.

**Bài toán 8.** *Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn hai điều kiện sau:*
- i) *Tồn tại số $k > 1$ sao cho $f(kx) = kf(x), \forall x \in \mathbb{R}$.*
- ii) *Tồn tại $m \ne 0$ sao cho $|f(x) - x| \le m^{2020}, \forall x \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại $x_0 \in \mathbb{R}$ sao cho $f(x_0) \ne x_0$. Đặt $f(x_0) = x_0 + \varepsilon$ ($\varepsilon \ne 0$).
- Ta chứng minh $f(k^n x) = k^n f(x), \forall x \in \mathbb{R}, n \in \mathbb{N}^*$. Thật vậy, với $n = 1$ điều này đúng theo giả thiết bài toán. Giả sử khẳng định đúng với $n$, ta chứng minh nó đúng với $n + 1$. Ta có:
$$f(k^{n + 1} x) = f(k \cdot k^n x) = kf(k^n x) = k^{n + 1} f(x)$$
(đẳng thức cuối có được nhờ giả thiết quy nạp). Vậy $f(k^n x) = k^n f(x), \forall x \in \mathbb{R}, n \in \mathbb{N}^*$.
- Áp dụng kết quả trên, ta được $f(k^n x_0) = k^n f(x_0) = k^n(x_0 + \varepsilon)$. Suy ra:
$$|k^n \varepsilon| = |k^n(x_0 + \varepsilon) - k^n x_0| = |f(k^n x_0) - k^n x_0| \le m^{2020}.$$
Vì $m$ là số hữu hạn nên khi $n$ đủ lớn ta được điều mâu thuẫn. Vậy $f(x) = x, \forall x \in \mathbb{R}$. Thử lại ta thấy hàm này thỏa mãn hai điều kiện bài toán.

### e) Quy nạp theo nhiều biến

**Bài toán 9.** *Với $m, n$ là các số nguyên dương. Chứng minh rằng:*
$$\sum_{i = 1}^{m} \sum_{j = 1}^{n} (i + j) = \frac{mn(m + n + 2)}{2}.$$

**Lời giải.** Đặt $S(m; n) = \sum_{i = 1}^{m} \sum_{j = 1}^{n} (i + j)$. Ta chứng minh bằng quy nạp hai lần.
- Trước tiên ta chứng minh $S(m, 1) = \frac{m(m + 1 + 2)}{2}$ đúng với mọi $m \in \mathbb{N}^*$. Thật vậy, với $m = 1$ đẳng thức là hiển nhiên. Giả sử đẳng thức đúng với $m$, ta chứng minh nó đúng với $m + 1$. Ta có:
$$S(m + 1; 1) = S(m; 1) + (m + 1 + 1) = \frac{m(m + 3)}{2} + m + 2 = \frac{m^2 + 5m + 4}{2} = \frac{(m + 1)(m + 4)}{2}.$$
Tức đẳng thức đúng với $m + 1$. Theo nguyên lý quy nạp, đẳng thức đúng với mọi $m$.
- Với mỗi $m_0$ cố định tùy ý. Ta chứng minh rằng $S(m_0, n)$ đúng với mọi $n$. Với $n = 1$ thì đẳng thức đúng theo chứng minh bên trên. Giả sử đẳng thức đúng với $n$ ta chứng minh nó đúng với $n + 1$. Ta có:
$$S(m_0; n + 1) = S(m_0; n) + \sum_{i = 1}^{m_0} (i + n + 1) = \frac{m_0 n(m_0 + n + 2)}{2} + \frac{m_0(m_0 + 1)}{2} + m_0(n + 1) = \frac{m_0(n + 1)(m_0 + n + 1 + 2)}{2}.$$
Tức đẳng thức đúng với $n + 1$. Vậy đẳng thức đúng với mọi $n$. Qua hai lần quy nạp trên ta được
$$S(m; n) = \sum_{i = 1}^{m} \sum_{j = 1}^{n} (i + j) = \frac{mn(m + n + 2)}{2}, \quad \forall m, n \in \mathbb{N}^*.$$

*Nhận xét 6.* Ý tưởng quy nạp cho nhiều biến là quy nạp theo từng biến các biến còn lại là cố định. Tuy nhiên, với một số bài toán mà kết quả mang tính liên kết nhau thì cách quy nạp trên tỏ ra không hiệu quả. Bài toán sau đây sẽ thể hiện điều đó, đồng thời qua đó ta có một cách quy nạp khác cho nhiều biến.

**Bài toán 10 (Chọn đội dự thi VMO – Quảng Bình năm 2019).** *Cho số nguyên dương $n \ge 2$, xét $2n$ điểm phân biệt trong mặt phẳng sao cho không có $3$ điểm nào thẳng hàng. Trong số các điểm trên ta nối $n^2 + 1$ cặp điểm lại với nhau. Chứng minh rằng:*
- a) *Có ít nhất $1$ tam giác tạo thành với ba đỉnh là ba trong số các đỉnh trên.*
- b) *Có ít nhất $n$ tam giác tạo thành với ba đỉnh là ba trong số các đỉnh trên.*

**Lời giải.** Xét một đồ thị có $2n$ đỉnh là $2n$ điểm đã cho. Hai đỉnh được nối cạnh với nhau nếu hai điểm đó được nối đoạn thẳng trong số $n^2 + 1$ đoạn được nối.

a) Khẳng định bài toán là hiển nhiên theo định lý Mantel.

b) Bài toán có thể thực hiện cách quy nạp thông thường (bạn đọc hãy thực hiện thử). Ở đây ta sẽ đến với lời giải tổng quát hơn và sử dụng phép quy nạp cho hai biến song song.

Ta chứng minh bằng quy nạp kết quả tổng quát hơn như sau: *Với một đồ thị có $|V| = 2n + x$ với $n \ge 2$ nguyên, $x \in \{0, 1\}$ và có $|E| = n(n + x) + 1$ thì đồ thị có ít nhất $n$ tam giác.*

Trước tiên ta thấy rằng trong đồ thị lúc bấy giờ luôn có một đỉnh có bậc không vượt quá $n$. Thật vậy, nếu mọi đỉnh có bậc từ $n + 1$ trở lên thì ta có:
$$(n + 1)(2n + x) = (n + 1)|V| \le \sum_{X \in V} \deg(X) = 2|E| = 2n(n + x) + 2.$$
Điều này kéo theo:
$$(n + 1)(2n + x) \le 2n(n + x) + 2 \Leftrightarrow (n - 1)(x - 2) \ge 0.$$
BĐT trên là không đúng vì $n \ge 2, x \le 1$.

Với mỗi $n \ge 2$ là số nguyên dương và $x \in \{0, 1\}$ ta gọi $P(n, x)$ là mệnh đề có dạng: *"Với mọi đồ thị $G(V, E)$ có $|V| = 2n + x$ với $n \ge 2$ nguyên, $x \in \{0, 1\}$ và có $|E| = n(n + x) + 1$ thì đồ thị có ít nhất $n$ tam giác"*.

- **TH1:** Với $x = 1$, ta giả sử $P(n, 0)$ là đúng. Đặt $X$ là đỉnh có bậc không vượt quá $n$ (theo nhận xét trên $X$ là tồn tại). Xét đồ thị $G'$ thu được từ $G$ bằng cách bỏ đi $X$ và các cạnh liên thuộc với $X$. Khi đó đồ thị $G'$ có $2n$ đỉnh và có số cạnh ít nhất là $n(n + 1) + 1 - \deg_G(X) \ge n(n + 1) + 1 - n = n(n + 0) + 1$. Vì $P(n, 0)$ đúng nên $G'$ chứa ít nhất $n$ tam giác. Suy ra $P(n, 1)$ đúng.
- **TH2:** Với $x = 0$, ta giả sử $P(n - 1, 1)$ đúng. Đặt $X$ là đỉnh có bậc không vượt quá $n$ (theo nhận xét trên $X$ là tồn tại). Xét đồ thị $G'$ thu được từ $G$ bằng cách bỏ đi $X$ và các cạnh liên thuộc với $X$. Khi đó đồ thị $G'$ có $2n - 1 = 2(n - 1) + 1$ đỉnh và có số cạnh ít nhất là:
$$n \times n + 1 - \deg_G(X) \ge n \times n + 1 - n = (n - 1)(n - 1 + 1) + 1.$$
Vì $P(n - 1, 1)$ đúng nên đồ thị $G'$ chứa ít nhất $n - 1$ tam giác. Ta lại có:
  - **TH2.1:** Nếu $\deg_G(X) < n$ thì số cạnh của $G'$ là lớn hẳn hơn $(n - 1)(n - 1 + 1) + 1$ cạnh. Vì $P(n - 1, 1)$ đúng nên $G'$ chứa ít nhất $n - 1 \ge 1$ tam giác. Gọi $ABC$ là một tam giác như vậy. Xét đồ thị mới $G''$ con của $G'$ thu được bằng cách xóa bớt đi cạnh $AB$. Khi đó $G''$ vẫn có $2(n - 1) + 1$ đỉnh và có ít nhất $(n - 1)(n - 1 + 1) + 1$ cạnh. Do đó $G''$ có ít nhất $n - 1$ tam giác. Hiển nhiên các tam giác này cũng là tam giác thuộc đồ thị $G'$. Kết hợp thêm tam giác $ABC$ ta được $G'$ thật sự có ít nhất là $n$ tam giác. Suy ra $G$ có ít nhất $n$ tam giác.
  - **Trường hợp 2.2:** Nếu $\deg_G(X) = n$, ta gọi $N(X)$ là tập các đỉnh liền kề với $X$ trong $G$ và $\overline{N(X)}$ là tập $n - 1$ đỉnh còn lại. Nếu có hai đỉnh nào đó trong $N(X)$ là liền kề nhau thì hai đỉnh đó kết hợp với $X$ tạo thành một tam giác (đương nhiên tam giác này không trùng với bất kỳ tam giác nào trong $n - 1$ tam giác của $G'$). Do đó $G$ có ít nhất $n$ tam giác.
  Ngược lại, $N(X)$ không có hai đỉnh nào liền kề nhau. Khi đó mọi đỉnh $Y \in N(X)$ thì $\deg_{G'}(Y) \le n - 1$. Nếu có một đỉnh $Z \in N(X)$ sao cho $\deg_{G'}(Z) \le n - 2$ thì $\deg_G(Z) \le n - 1$. Khi đó ta thay thế $X$ cho $Z$. Áp dụng trường hợp 2.1 ta được $G$ chứa ít nhất $n$ tam giác.
  Ngược lại, mọi đỉnh $Y \in N(X)$ thì $\deg_{G'}(Y) = n - 1$. Như vậy số cạnh của đồ thị $G'$ có đỉnh thuộc $N(X)$ và đỉnh còn lại thuộc $\overline{N(X)}$ chỉ là $n(n - 1) < n(n - 1) + 1$ (ta chú ý thêm là hai đỉnh thuộc $N(X)$ không nối cạnh nhau trong trường hợp này). Khi đó tồn tại một cạnh nào đó nối hai đỉnh của $\overline{N(X)}$. Cạnh này kết hợp tất cả các cạnh nối từ các đỉnh thuộc $N(X)$ ta được $n$ tam giác (Đồ thị con thu được từ $G'$ bằng cách bỏ đi tất cả các cạnh có hai đỉnh thuộc $\overline{N(X)}$ là đồ thị hai phe $K_{n - 1, n}$ đầy đủ).

Tóm lại $P(n, 0)$ đúng.

Để hoàn tất bài chứng minh, ta sẽ kết nối lại các bước chứng minh như sau (một kiểu quy nạp theo hai biến):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-09-induction-chain.svg' | relative_url }}" alt="Sơ đồ quy nạp song song hai biến P(n, 0) và P(n, 1)">
</figure>

Bước cơ sở ban đầu tức $P(2, 0)$ có đúng hay không là rất quan trọng. Kiểm tra trực tiếp một đồ thị $4$ đỉnh và có ít nhất $5$ cạnh, ta thấy $P(2, 0)$ đúng. Bài chứng minh hoàn tất.

Với các kỹ thuật thông dụng bên trên mời bạn đọc có thể thực hành với các bài toán sau:

**Bài 11.** Một phú hộ có $3^n$ (với $n$ là số nguyên dương) đồng tiền xu. Trong đó có đúng $1$ đồng tiền xu giả. Đồng xu giả thì có khối lượng nhẹ hơn so với đồng xu thật nhưng hình dáng của chúng thì giống nhau. Phú hộ có một cái cân đĩa không có quả cân (cân đĩa chỉ xác định được hai vật đặt lên hai bên cái cân, bên nào nặng hơn). Chứng minh rằng với $n$ lần cân ta có thể lấy ra được đồng tiền xu giả từ đống tiền trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/photo-09-balance.webp' | relative_url }}" alt="Minh họa chiếc cân đĩa trong Bài 11">
</figure>

**Bài 12 (Russia – 2000).** Cho dãy $a_1, a_2, \dots, a_n$ là các số thực thỏa mãn
$$a_1^3 + a_2^3 + \dots + a_n^3 = (a_1 + a_2 + \dots + a_n)^2$$
với mọi giá trị $n$ thỏa mãn $1 \le n \le 200$. Chứng minh rằng các số hạng $a_i$ của dãy trên là các số nguyên.

**Bài 14 (Canada MO – 2018).** Trên một đường thẳng cho $\frac{3^{100} + 1}{2}$ điểm cách đều nhau được đánh dấu. Chứng minh rằng ta có thể tô đỏ $2^{100}$ điểm trong số các điểm trên sao cho không có điểm đỏ nào có cùng khoảng cách đến hai điểm đỏ khác.

## 3. Quy nạp trong một số bài toán trò chơi

Khép lại bài viết ta đến với một số bài toán trò chơi với lời giải bằng phương pháp quy nạp.

**Bài toán 11.** *Trên bàn có $2024$ đồng xu. An và Bình cùng chơi một trò chơi luân phiên theo quy tắc sau:*
- *An là người thực hiện chơi trước.*
- *Với mỗi lượt chơi, người chơi sẽ lấy trên bàn $1$, $3$ hoặc $5$ đồng xu.*

*Ai đến lượt mình không còn đồng xu để lấy theo quy tắc trên là người thua cuộc.*
- a) *Hỏi ai là người có chiến lược thắng?*
- b) *Nếu ban đầu có $2025$ đồng xu thì ai là người có chiến lược thắng?*
- c) *Tìm tất cả các giá trị của $n$ sao cho bàn ban đầu có $n$ đồng xu thì An là người có chiến lược thắng.*

**Lời giải.** Bằng phương pháp quy nạp, ta sẽ chứng minh nếu ban đầu trên bàn có $m = 6n + 4, 6n + 2, 6n$ (với $n$ là số tự nhiên) đồng xu thì *Bình* là người có chiến lược thắng, ngược lại *An* là người có chiến lược thắng.

Với $m = 1, 2, 3, 4, 5, 6$ khẳng định trên là hiển nhiên. Giả sử khẳng định đúng với mọi $m \le T$ (với $T \ge 6$), ta chứng minh nó đúng với $T + 1$. Ta có các trường hợp sau:
- **TH1:** Với $T = 6n, 6n + 2, 6n + 4$ thì $T + 1 = 6n + 1, 6n + 3, 6n + 5$. Khi đó, *An* chỉ cần chọn ra $1$ đồng xu ở lượt chơi đầu, trên bàn còn lại $6n, 6n + 2, 6n + 4$ đồng xu. Lượt tiếp theo là của *Bình*. Theo giả thiết quy nạp (*Bình* lúc bấy giờ đóng vai trò như người chơi đầu) *An* là người có chiến lược thắng.
- **TH2:** Với $T = 6n + 1, 6n + 3, 6n + 5$ thì $T + 1 = 6n + 2, 6n + 4, 6n + 6$. Ta xét đơn cử với $T + 1 = 6n + 2$ (các trường hợp khác tương tự). Khi đó, nếu *An* lấy ra $1, 3, 5$ đồng xu thì số đồng xu còn lại trên bàn tương ứng lần lượt là $6n + 1, 6(n - 1) + 5, 6(n - 1) + 3$. Lượt tiếp theo là của *Bình*. Theo giả thiết quy nạp (*Bình* lúc bấy giờ đóng vai trò như người chơi đầu) *Bình* là người có chiến lược thắng.

Như vậy khẳng định trên đúng với $T + 1$. Theo nguyên lý quy nạp khẳng định trên được chứng minh. Từ đó ta có câu trả lời cho ý (a), (b) và (c).

**Bài toán 12 (Baltic Way năm 2013).** *Một số nguyên dương được viết lên bảng. An và Bình cùng tiến hành chơi một trò chơi luân phiên theo quy tắc sau:*
- *An là người chơi trước.*
- *Với mỗi lượt chơi, số trên bảng giả sử là $n$ thì người chơi sẽ thay thế nó bởi $n - m$ với $1 < m < n$ và $m$ là ước của $n$.*

*Ai đến lượt mình mà không thể thực hiện thay thế số theo quy tắc trên là người thua cuộc. Hỏi với số nguyên dương ban đầu như thế nào thì Bình là người có chiến lược thắng.*

**Lời giải.** Ta gọi một số nguyên dương là số "đẹp" nếu xuất phát ban đầu cho trò chơi bởi số đó thì *Bình* có chiến lược thắng. Ngược lại, các số nguyên dương nếu xuất phát ban đầu cho trò chơi bởi số đó thì *An* là người có chiến lược thắng thì được gọi là số "xấu".

Bằng phương pháp quy nạp, ta sẽ chứng minh $n$ là số đẹp khi và chỉ khi $n = 2^{2k - 1}$ với $k$ là số nguyên dương hoặc $n$ là số lẻ và các số còn lại là các số xấu.

Trước hết ta thấy rằng $n = 1, 2, 3$ khẳng định trên là đúng.

Giả sử khẳng định đúng với mọi số $\le n$ ($n \ge 3$), ta chứng minh nó đúng với $n + 1$ (đặt $N = n + 1$). Ta có các trường hợp sau:
- **TH1:** Với $N$ là số nguyên tố. Khi đó nó chỉ có $1$ và chính nó là ước nên *An* không thể thực hiện bước thay số. Do đó $N$ là số đẹp. Tức khẳng định đúng trong trường hợp này.
- **TH2:** Với $N = 2^{2k + 1}$ với $k$ là số nguyên dương nào đó. Ta sẽ chứng minh đây là số đẹp. Thật vậy, *An* chỉ có thể chọn $m$ có dạng $m = 2^j$ với $1 \le j \le 2k$. Số được thay thế là:
$$N - m = 2^j(2^{2k + 1 - j} - 1).$$
Số trên là số chẵn. Nó là một lũy thừa của $2$ khi và chỉ khi $j = 2k$ (các trường hợp khác $2^{2k + 1 - j} - 1$ là số lẻ lớn hơn $1$ nên $N - m$ không là một lũy thừa của $2$). Tuy nhiên, điều này xảy ra thì $N - m = 2^{2k}$ lũy thừa với số mũ chẵn. Lượt tiếp theo là của *Bình* (*Bình* đang đóng vai trò người chơi thứ nhất). Theo giả thiết quy nạp, số này là số "xấu" với người chơi thứ hai (tức là *An*). Do đó, *Bình* là người có chiến lược thắng. Vậy khẳng định đúng trong trường hợp này.
- **TH3:** Với $N$ là số lẻ không là nguyên tố. Khi đó *An* có thể thực hiện lượt chơi của mình (vì $N$ là hợp số). Giả sử $m$ là ước số mà *An* chọn, khi đó $N$ có thể viết lại là $N = mk$ với $m, k$ là các số lẻ. Số thay thế trên bảng sẽ là: $N - m = m(k - 1)$. Đây là một số chẵn và không là lũy thừa của $2$ vì $m$ là số lẻ. Theo giả thiết quy nạp, *Bình* là người có chiến lược thắng.
- **TH4:** Với $N$ là lũy thừa với số mũ chẵn của $2$. Giả sử $N = 2^{2k}$. Khi đó, *An* chỉ cần chọn $m = 2^{2k - 1}$ thì số được thay thế là $N - m = 2^{2k - 1}$. Theo giả thiết quy nạp, *An* là người có chiến lược thắng.
- **TH5:** Với $N$ là số chẵn và không là lũy thừa của $2$. Giả sử $N = 2^k l$ với $l > 1$ và là số lẻ. Khi đó, *An* chỉ cần chọn $m = l$ thì số được thay thế là $N - m = l(2^k - 1)$ (là số lẻ). Theo giả thiết quy nạp, *An* sẽ là người có chiến lược thắng.

Tóm lại, với $n + 1$ khẳng định trên là đúng. Theo nguyên lý quy nạp ta được điều phải chứng minh.

Bạn đọc có thể thực hành phương pháp quy nạp qua các bài toán sau:

**Bài 19.** Với bàn cờ kích thước $2021 \times 2021$. Ban đầu có một quân vua được đặt ở một ô nào đó của bảng khác ô ở tâm. An và Bình cùng chơi một trò chơi luân phiên nhau theo quy tắc sau:
- An là người thực hiện chơi trước.
- Mỗi lượt chơi, người chơi sẽ di chuyển quân vua theo nước đi của quân vua trong cờ vua thông thường và không đi vào các ô mà quân vua đã đi qua.

Người thắng cuộc là người đưa được quân vua về ô ở tâm của bàn cờ hoặc người còn lại không thể di chuyển quân vua thỏa mãn quy tắc trên. Xác định tất cả các vị trí đặt quân vua ban đầu để Bình là người có chiến lược thắng.

**Bài 20.** Cho bàn cờ vua kích thước $n \times n$. Một quân vua được đặt ở một ô nào đó của bàn cờ trừ ô dưới cùng bên trái của bàn cờ. An và Bình cùng chơi một trò chơi luân phiên theo quy tắc sau:
- An là người chơi đầu tiên.
- Với mỗi lượt chơi, người chơi sẽ di chuyển quân vua theo một trong ba cách đi sau: đi xuống, sang trái hoặc đi chéo ô hướng xuống bên trái.

Ai trong lượt chơi của mình có thể di chuyển quân vua đến góc dưới cùng bên trái của bàn cờ là người chiến thắng.
- a) Với bàn cờ $2021 \times 2021$. Ban đầu có một quân vua được đặt ở ô ở tâm của bàn cờ. Hỏi ai là người có chiến lược thắng?
- b) Xác định tất cả các ô trên bàn cờ sao cho khi ta đặt quân vua ban đầu tại một trong các ô đó thì An là người có chiến lược thắng.

## Tài liệu tham khảo

1. Nguyễn Hữu Điển, *Phương pháp quy nạp Toán học*, Nhà Xuất bản Giáo dục, 2000.
2. *Tạp chí Epsilon*, số 16, 2019.
3. Titu Andreescu – Vlad Crisan, *Mathematical Induction: A Powerful and Elegant Method of Proof (Xyz)*, Xyz Pr, 2017.
