---
layout: thtt_article
title: "Đa thức nhiều biến"
slug: da-thuc-nhieu-bien
section: "Phương pháp giải toán"
author: "Nguyễn Quang Minh (Hwa Chong Institution, Singapore)"
issue: 542
month: 8
year: 2022
magazine_pages: "31–41"
pages: "33–43"
lang: vi
permalink: /thtt/542/da-thuc-nhieu-bien/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Bài viết sơ lược lại một số dạng toán và kĩ thuật thường dùng đối với các bài toán Olympic về đa thức nhiều biến. Để bài viết ngắn gọn, những vấn đề hay, nhưng rất khó của đa thức nhiều biến, như định lý không điểm tổ hợp, hay ứng dụng của đa thức nhiều biến trong tổ hợp, lý thuyết đồ thị, đã được lược bỏ. Hi vọng rằng, kết thúc của mỗi lời giải, nhận xét sẽ là mở đầu của một quá trình tìm tòi mới cho bạn đọc!

## 1. MỘT SỐ TÍNH CHẤT CƠ BẢN

**Tính chất 1.** Nếu $f \in \mathbb{R}[x, y]$ thì $f(x, y) \vdots (x - y)$ khi và chỉ khi $f(x, x) = 0$.

**Tính chất 2.** Cho $f \in \mathbb{R}[x, y], f(x, y) \ne 0$. Ta gọi $f$ là *đa thức thuần nhất bậc $n$* nếu $f(tx, ty) = t^n f(x, y), \forall x, y \in \mathbb{R}$. Ta có được, $f$ thuần nhất bậc $n$ khi và chỉ khi tồn tại $n + 1$ số $b_i$ không đồng thời bằng $0$ sao cho
$$f(x, y) = b_0 x^n + b_1 x^{n-1} y + \dots + b_{n-1} x y^{n-1} + b_n y^n.$$

**Tính chất 3** *(Định lý Bézout cho đa thức $f(x, y)$ thuần nhất bậc $n$).* Nếu $a, b$ không đồng thời bằng $0$ và $f(a, b) = 0$ thì tồn tại đa thức thuần nhất bậc $n - 1$ là $g(x, y)$ sao cho
$$f(x, y) = (bx - ay)g(x, y), \quad \forall x, y \in \mathbb{R}.$$

Các tính chất này có thể chứng minh hoàn toàn sơ cấp. Việc vận dụng chúng linh hoạt có thể giúp ta giải được một số bài toán về đa thức nhiều biến.

**Bài toán 1.** *Tìm tất cả các đa thức $P(x, y)$ thỏa mãn $P(x^2, y^2) = P\left(\dfrac{(x + y)^2}{2}, \dfrac{(x - y)^2}{2}\right), \forall x, y \in \mathbb{R}$.* *(Iran TST 2009)*

**Lời giải.** Phương trình có thể viết lại thành
$$P(x + y, x - y) = P\left(x + \sqrt{x^2 - y^2}, x - \sqrt{x^2 - y^2}\right), \quad \forall x, y, x \ge |y|.$$
Nhằm đơn giản hóa đẳng thức, ta đặt $Q(x, y) = P(x + y, x - y)$ thì $Q(x, y) = Q\left(x, \sqrt{x^2 - y^2}\right), \forall x, y, x \ge |y|$.

Vì vậy $Q(x, y) = Q(x, -y), \forall x, y$ nên tồn tại đa thức $R(x, y)$ thỏa mãn $Q(x, y) = R(x, y^2)$ và $R(x, y^2) = R(x, x^2 - y^2), \forall x, y$. Nghiệm tổng quát của phương trình này là
$$R(x, y) = H(x, y) + H(x, x^2 - y)$$
với $H(x, y)$ là đa thức tùy ý. Vậy nghiệm của phương trình ban đầu là:
$$P(x, y) = H\left(\frac{x + y}{2}, \left(\frac{x - y}{2}\right)^2\right) + H\left(\frac{x + y}{2}, \left(\frac{x + y}{2}\right)^2 - \left(\frac{x - y}{2}\right)^2\right).$$
Vì $H$ là đa thức tùy ý nên ta có thể viết lại:
$$P(x, y) = H\big(x + y, (x - y)^2\big) + H(x + y, 4xy).$$

**Nhận xét.** Ở bài này, ta đã sử dụng tính chất $Q$ là hàm chẵn theo $y$ để suy ra rằng $Q$ là đa thức theo $x$ và $y^2$.

---

**Bài toán 2.** *Cho hàm hữu tỉ $F(x, y)$ theo biến $x$ và $y$ với hệ số thực. Chứng minh rằng tồn tại ba đa thức $P(x, y), Q(x, y), R(x, y)$ với hệ số thực và đối xứng theo $x, y$ sao cho*
$$F(x, y) = \frac{P(x, y) + (x - y)Q(x, y)}{R(x, y)}.$$
*(Gazeta Matematică)*

**Lời giải.** Theo định nghĩa thì $F(x, y) = \dfrac{f(x, y)}{g(x, y)}$, trong đó $f, g \in \mathbb{R}[x, y]$. Ta xét
$$F(x, y) + F(y, x) = \frac{f(x, y)g(y, x) + f(y, x)g(x, y)}{g(x, y)g(y, x)}$$
và
$$F(x, y) - F(y, x) = \frac{f(x, y)g(y, x) - f(y, x)g(x, y)}{g(x, y)g(y, x)}.$$
Đặt $R(x, y) = g(x, y)g(y, x)$, ta được $R$ là đa thức đối xứng. Ta cũng có thể đặt $f(x, y)g(y, x) + f(y, x)g(x, y) = 2P(x, y)$, trong đó $P$ cũng là đa thức đối xứng. Viết lại $F(x, y) + F(y, x) = \dfrac{2P(x, y)}{R(x, y)}$.

Mặt khác, đa thức $f(x, y)g(y, x) - f(y, x)g(x, y)$ phản đối xứng và chia hết cho $x - y$. Vậy ta có thể viết
$$f(x, y)g(y, x) - f(y, x)g(x, y) = 2(x - y)Q(x, y).$$
Do cả đa thức ở vế trái lẫn $x - y$ đều phản đối xứng, ta suy ra $Q(x, y)$ là đa thức đối xứng. Vậy $F(x, y) - F(y, x) = \dfrac{2(x - y)Q(x, y)}{R(x, y)}$.

Kết luận:
$$F(x, y) = \frac{1}{2}\big(F(x, y) + F(y, x)\big) + \frac{1}{2}\big(F(x, y) - F(y, x)\big) = \frac{P(x, y) + (x - y)Q(x, y)}{R(x, y)}.$$

**Nhận xét.** Ý tưởng đối xứng/phản đối xứng cùng với định lý Bézout như trên khá thông dụng, và ta lại thấy một lần nữa trong bài toán sau.

---

**Bài toán 3.** *Ta gọi đa thức ba biến $P$ là cyclic nếu $P(x, y, z) = P(y, z, x)$. Chứng minh rằng tồn tại $4$ đa thức cyclic ba biến $P_1, P_2, P_3$ và $P_4$ sao cho, với mọi đa thức cyclic ba biến $P$, tồn tại một đa thức bốn biến $Q$ sao cho*
$$P(x, y, z) = Q\big(P_1(x, y, z), P_2(x, y, z), P_3(x, y, z), P_4(x, y, z)\big).$$
*(Iran MO 2012)*

**Lời giải.** Xét hai đa thức
$$h(x, y, z) = P(x, y, z) + P(y, x, z) \quad \text{và} \quad k(x, y, z) = P(x, y, z) - P(y, x, z).$$
Đa thức $h(x, y, z)$ đối xứng, còn $k(x, y, z)$ là đa thức phản đối xứng. Khi $x = y$, ta thấy $k(x, y, z) = 0$, suy ra $k(x, y, z)$ chia hết cho $x - y$. Tương tự, ta suy ra được
$$k(x, y, z) = (x - y)(y - z)(z - x)s(x, y, z),$$
trong đó $s(x, y, z)$ là đa thức đối xứng. Ta biểu diễn
$$P(x, y, z) = \frac{1}{2}h(x, y, z) + \frac{1}{2}(x - y)(y - z)(z - x)s(x, y, z).$$
Ta nhớ rằng mọi đa thức đối xứng đều là đa thức của các đa thức cyclic $P_1(x, y, z) = x + y + z$, $P_2(x, y, z) = xy + yz + zx$, $P_3(x, y, z) = xyz$ và xét thêm $P_4(x, y, z) = (x - y)(y - z)(z - x)$.

Đặt $\dfrac{1}{2}h(x, y, z) = H(P_1, P_2, P_3)$ và $\dfrac{1}{2}s(x, y, z) = S(P_1, P_2, P_3)$. Vậy ta chỉ cần đặt $Q(u, v, t, w) = H(u, v, t) + wS(u, v, t)$ là có điều cần chứng minh.

---

**Bài toán 4.** *Tìm tất cả các đa thức $P(x, y)$ với hệ số thực, có bậc không vượt quá $2018$ và $P(x, y) = \dfrac{x}{1 + y}$ với mọi số nguyên dương $x, y$ mà $x + y \le 2020$.*

**Lời giải.** *Bổ đề.* Giả sử $f(x, y)$ và $g(x, y)$ là hai đa thức có bậc không quá $2018$. Khi đó, nếu giá trị của $f(x, y)$ và $g(x, y)$ bằng nhau tại $2019 \times 1010$ điểm $(x, y)$, với $x, y$ là các số nguyên dương thỏa mãn điều kiện $x + y \le 2020$ thì $f(x, y) \equiv g(x, y)$.

*Chứng minh.* Xét đa thức $h(x, y) = f(x, y) - g(x, y)$. Từ giả thiết, dễ thấy $h(x, 1)$ là đa thức có bậc không quá $2018$ và triệt tiêu tại $2019$ điểm, vậy $h(x, y) = (y - 1)h_1(x, y)$. Tiếp theo, do $h(x, 2)$ bằng $0$ tại $2018$ điểm theo giả thiết, nên $h_1(x, 2)$ triệt tiêu tại $2018$ điểm, mà bậc của nó không quá $2017$ nên $h_1(x, y) = (y - 2)h_2(x, y)$. Tiếp tục như vậy, ta suy ra
$$h(x, y) = (y - 1)(y - 2)\dots(y - 2019)h_{2019}(x, y).$$
Vì bậc của $h(x, y)$ không quá $2018$, suy ra $h(x, y) \equiv 0$. Bổ đề được chứng minh.

*Trở lại bài toán.* Xét đa thức
$$Q(x, y) = x - \frac{1}{2019}\left(1 - \frac{y}{1}\right)\left(1 - \frac{y}{2}\right)\dots\left(1 - \frac{y}{2018}\right)\left(x - \frac{y + 1}{2020}\right).$$
Rõ ràng $Q(x, y)$ có bậc bằng $2019$, hơn nữa $Q(x, -1) = 0$ nên $Q(x, y)$ chia hết cho $y + 1$. Xét đa thức $P(x, y) = \dfrac{Q(x, y)}{y + 1}$, ta thấy $P(x, y)$ có bậc bằng $2018$ và thỏa mãn điều kiện đề bài. Vậy đa thức $P(x, y)$ là đa thức duy nhất cần tìm.

**Nhận xét.** Xây dựng $Q(x, y)$ là một việc tinh tế, nhưng không phải là hoàn toàn may rủi. Nói chung ta cần điều chỉnh sao cho $Q$ triệt tiêu nhiều nhất có thể khi $x + y \le 2020$ để đưa về dạng $\dfrac{x}{1 + y}$, đồng thời nhận $y + 1$ là một thừa số. Ngoài ra, việc chứng minh bổ đề là vô cùng cần thiết, vì nó đảm bảo tính duy nhất của đa thức tìm được.

Ta có công thức nội suy Lagrange cho đa thức nhiều biến số. Chẳng hạn, giả sử đa thức $P(x, y)$ có bậc $d$. Khi đó $P(x, y)$ có $\dfrac{(d + 1)(d + 2)}{2}$ hệ số cần xác định. Nếu ta có hai tập hợp $\{x_0, \dots, x_d\}, \{y_0, \dots, y_d\}$, và biết trước giá trị của $P(x_i, y_j)$ với mọi $0 \le i, j, i + j \le d$, thì tồn tại duy nhất đa thức $P(x, y)$ như sau:
$$P(x, y) = \sum_{0 \le i, j, i + j \le d} P(x_i, y_j)\frac{(x - x_0)\dots(x - x_{i-1})}{(x_i - x_0)\dots(x_i - x_{i-1})} \cdot \frac{(y - y_0)\dots(y - y_{j-1})}{(y_j - y_0)\dots(y_j - y_{j-1})}.$$
Ta cũng có thể phát biểu như sau: Cho $S \subset \mathbb{Z}^2$ là tập gồm $n$ điểm trên lưới nguyên. Khi đó tồn tại một đa thức hai biến $P$ có hệ số thực, bậc không quá $\sqrt{2n}$ sao cho $P(x, y) = 0$ với mọi $(x, y) \in S$.

---

## 2. SỐ HỌC

**Bài toán 5.** *Cho số nguyên tố $p$, và $f$ là đa thức đối xứng theo $p - 1$ biến có hệ số nguyên. Giả sử $f$ là đa thức thuần nhất bậc $d$ và $d$ không là bội của $p - 1$. Chứng minh rằng $p$ là ước của $f(1, 2, \dots, p - 1)$.* *(AMM 2019)*

**Lời giải.** Đặt $r$ là nghiệm nguyên thủy modulo $p$. Do $p - 1$ không chia hết $d$, nên $r^d \not\equiv 1 \pmod p$. Do $r$ nguyên tố cùng nhau với $p$ nên $(r, 2r, \dots, (p - 1)r)$ là một hệ thặng dư đầy đủ modulo $p$ (khác $0$). Do $f$ là đa thức thuần nhất bậc $d$:
$$f(1, 2, \dots, p - 1) \equiv f(r, 2r, \dots, (p - 1)r) \equiv r^d f(1, 2, \dots, p - 1) \pmod p.$$
Vậy $(r^d - 1)f(1, 2, \dots, p - 1) \equiv 0 \pmod p$, từ đó ta suy ra $f(1, 2, \dots, p - 1) \vdots p$.

---

**Bài toán 6.** *Cho đa thức hệ số nguyên $f(x_1, \dots, x_n)$ có bậc nhỏ hơn $n$. Chứng minh rằng số bộ có thứ tự $(x_1, \dots, x_n)$ với $0 \le x_i \le 12$ sao cho $f(x_1, \dots, x_n) \equiv 0 \pmod{13}$ chia hết cho $13$.* *(Turkey TST 1998)*

**Lời giải.** Để cho đơn giản, mọi đồng dư thức trong bài được xét theo modulo $13$. Ta chỉ ra rằng, với $0 \le k < 12$: $\sum_{x=0}^{12} x^k \equiv 0$.

Trường hợp $k = 0$ đúng. Xét $k > 0$. Gọi $g$ là căn nguyên thủy modulo $13$:
$$\sum_{x=0}^{12} x^k \equiv \sum_{x=0}^{12} (gx)^k \equiv g^k \sum_{x=0}^{12} x^k \Rightarrow \sum_{x=0}^{12} x^k \equiv 0.$$
Tiếp theo, đặt $S = \{(x_1, \dots, x_n) \mid 0 \le x_i \le 12\}$. Ta chỉ cần chứng minh số bộ $(x_1, \dots, x_n) \in S$ sao cho $f(x_1, \dots, x_n) \not\equiv 0$ chia hết cho $13$, do $|S| = 13^n$. Xét tổng $\sum_{(x_1, \dots, x_n) \in S} [f(x_1, \dots, x_n)]^{12}$.

Theo định lý Fermat nhỏ, ta thấy tổng này đếm số bộ $(x_1, \dots, x_n) \in S$ sao cho $f(x_1, \dots, x_n) \not\equiv 0$. Mặt khác, ta có thể khai triển:
$$[f(x_1, \dots, x_n)]^{12} = \sum_{j=1}^N c_j \prod_{i=1}^n x_i^{e_{ji}}$$
với số nguyên $N, c_j, e_{ji}$ nào đó. Do đa thức $f$ có bậc nhỏ hơn $n$ nên $e_{j1} + e_{j2} + \dots + e_{jn} < 12n$ với mọi $j$, nên với mỗi $j$, tồn tại $i$ sao cho $e_{ji} < 12$. Theo kết quả trên:
$$\sum_{(x_1, \dots, x_n) \in S} c_j \prod_{i=1}^n x_i^{e_{ji}} = c_j \prod_{i=1}^n \sum_{x=0}^{12} x^{e_{ji}} \equiv 0.$$
Do đó
$$\sum_{(x_1, \dots, x_n) \in S} [f(x_1, \dots, x_n)]^{12} = \sum_{(x_1, \dots, x_n) \in S} \sum_{j=1}^N c_j \prod_{i=1}^n x_i^{e_{ji}} \equiv 0.$$

**Nhận xét.** Yếu tố thuần nhất của đa thức cho phép ta phân phối ra nhân tử chung, từ đó dẫn đến ý tưởng sử dụng nghiệm nguyên thủy modulo một số nguyên tố thích hợp trong hai bài toán trên.

---

**Bài toán 7.** *Cho đa thức $f(x)$ hệ số thực có bậc $n$. Biết rằng $\dfrac{f(k) - f(m)}{k - m}$ là số nguyên với mọi số nguyên $0 \le k < m \le n$. Chứng minh rằng $a - b$ chia hết $f(a) - f(b)$ với mọi cặp số nguyên phân biệt $a$ và $b$.* *(IMC 2011)*

**Lời giải.** Bài toán là hiển nhiên khi áp dụng bổ đề sau cho đa thức $g(x, y) = \dfrac{f(x) - f(y)}{x - y}$.

*Bổ đề.* Cho đa thức hai biến $g(x, y)$ hệ số thực có bậc nhỏ hơn $n$. Giả sử rằng $g(k, m)$ là số nguyên với mọi số nguyên $0 \le k < m \le n$. Khi đó $g(k, m)$ là số nguyên với mọi cặp số nguyên $k, m$.

*Chứng minh.* Ta chứng minh bằng quy nạp theo $n$. Dễ kiểm tra trường hợp $n = 1$. Giả sử $n \ge 2$ và mệnh đề đúng với $n - 1$. Ta xét hai đa thức
$$g_1(x, y) = g(x + 1, y + 1) - g(x, y + 1) \quad \text{và} \quad g_2(x, y) = g(x, y + 1) - g(x, y).$$
Với mọi cặp số nguyên $0 \le k < m \le n - 1$ thì $g(k, m), g(k, m + 1), g(k + 1, m + 1)$ là các số nguyên, nên $g_1(k, m), g_2(k, m)$ cũng vậy. Ta cũng thấy rằng $\deg g_1, \deg g_2 < \deg g$. Vậy ta có thể áp dụng giả thuyết quy nạp cho các đa thức $g_1, g_2$ và có được $g_1(k, m), g_2(k, m) \in \mathbb{Z}$ với mọi $k, m \in \mathbb{Z}$.

Từ cách định nghĩa $g_1, g_2$, với mọi $k, m \in \mathbb{Z}$ thì:
- (a) $g(0, 1) \in \mathbb{Z}$;
- (b) $g(k, m) \in \mathbb{Z} \Leftrightarrow g(k + 1, m + 1) \in \mathbb{Z}$;
- (c) $g(k, m) \in \mathbb{Z} \Leftrightarrow g(k, m + 1) \in \mathbb{Z}$.

Vậy, với mọi số nguyên $k, m$, ta áp dụng (b) $|k|$ lần rồi áp dụng (c) $|m - k - 1|$ lần thì
$$g(k, m) \in \mathbb{Z} \Leftrightarrow \dots \Leftrightarrow g(0, m - k) \in \mathbb{Z} \Leftrightarrow \dots \Leftrightarrow g(0, 1) \in \mathbb{Z}.$$
Vậy $g(k, m) \in \mathbb{Z}$.

**Nhận xét.** Phương pháp xét sai phân như trên tỏ ra rất hữu dụng, đặc biệt khi ta muốn dùng phương pháp quy nạp. Ta sẽ còn gặp lại phương pháp này trong bài toán 18 ở bài viết này.

---

**Bài toán 8.** *Tồn tại hay không một đa thức ba biến $P(x, y, z)$ với hệ số nguyên sao cho: số nguyên dương $n$ không là số chính phương khi và chỉ khi tồn tại một bộ ba $(x, y, z)$ các số nguyên dương sao cho $P(x, y, z) = n$?* *(USA TST 2013)*

**Lời giải.** Câu trả lời là có, và một đa thức như vậy là $P(x, y, z) = z^2(x^2 - zy^2 - 1)^2 + z$.

Nếu $n$ không là số chính phương, phương trình Pell $x^2 - ny^2 = 1$ có nghiệm không tầm thường. Chọn $z = n$ và ta được $P(x, y, z) = n$. Mặt khác, nếu $P(x, y, z) = n$ với $x, y, z$ là các số nguyên dương, khi đó $n$ không thể là số chính phương dựa vào bất đẳng thức:
$$\big[z(x^2 - zy^2 - 1)\big]^2 < n < \big(z|x^2 - zy^2 - 1| + 1\big)^2.$$

**Nhận xét.** Câu hỏi lớn đầu tiên khi gặp bài toán là liệu rằng câu trả lời là có hay không. Ở bài này, việc $n$ có là số chính phương hay không gợi đến mối liên hệ với phương trình Pell, từ đó dẫn đến việc xét đa thức có chứa $x^2 - zy^2 - 1$. Để có chiều ngược lại, ta vận dụng phương pháp kẹp. Lưu ý rằng đa thức này không là duy nhất.

---

**Bài toán 9.** *Cho số nguyên $n \ge 2$. Một chuỗi $n$ số nguyên có thứ tự được gọi là nguyên thủy nếu ước chung lớn nhất của $n$ thành phần trong chuỗi đó là $1$. Chứng minh rằng với mọi tập hữu hạn $H$ gồm các chuỗi nguyên thủy, tồn tại một đa thức $n$ biến thuần nhất $f(X_1, \dots, X_n)$ với hệ số nguyên, bậc không nhỏ hơn $1$, sao cho $f(x_1, \dots, x_n) = 1$ với mọi $(x_1, \dots, x_n)$ thuộc $H$.* *(KöMaL 2017; tổng quát từ IMO 2017 bài 6)*

**Lời giải.** Cố định một số tự nhiên $d$ đủ lớn. Ta sẽ xây dựng hai đa thức phụ (bậc $d$): với mỗi $v \in H$, xây dựng $Q_v(x_1, \dots, x_n)$ có giá trị là $M_v > 0$ tại $v$ nhưng bằng $0$ tại mọi điểm thuộc $H \setminus \{v\}$; sau đó xây dựng $T(x_1, \dots, x_n)$ đồng dư với $1$ modulo $M_v$ với mỗi $v \in H$. Khi đó một tổ hợp của $T$ và $Q_v$ sẽ cho ta đa thức thỏa mãn đề bài.

*Bước 1 (Xây dựng $Q_v$):* Xét $v \in H$ bất kì. Xét đa thức
$$P_v(x_1, \dots, x_n) := \prod_{(a_1, \dots, a_n) \in H \setminus \{v\}} \left(\sum_{i=1}^n (x_i - a_i)^2\right).$$
Ta được $P_v(v) = M_v > 0$, nhưng $P_v$ triệt tiêu tại mọi điểm khác trong $H \setminus \{v\}$. Hơn nữa, do các điểm $v = (v_1, \dots, v_n)$ là nguyên thủy, theo định lý Bézout, tồn tại $a_i \in \mathbb{Z}$ sao cho $\sum_{i=1}^n a_i v_i = 1$. Đặt $L_v(x_1, \dots, x_n) = \sum_{i=1}^n a_i x_i$. Khi đó với mỗi bậc $d > \deg P_v$, ta chọn $Q_v = P_v \cdot L_v^{d - \deg P_v}$ là đa thức thuần nhất hệ số nguyên, bằng $M_v$ tại $v$ và bằng $0$ trên $H \setminus \{v\}$. *(Lưu ý: $P_v$ cần được thuần nhất hóa tương ứng hoặc chọn dạng thuần nhất thích hợp).*

*Bước 2 (Xây dựng $T(x_1, \dots, x_n)$):* Đặt $M = 2\prod_{v \in H} M_v$. Giả sử $M$ có phân tích ra thừa số nguyên tố là $M = p_1^{k_1} \dots p_s^{k_s}$. Giả sử $d$ là bội số của $d_0 = n! \prod_{i=1}^s k_i \varphi(p_i^{k_i})$.

Cố định $i \in \{1, \dots, s\}$, đặt $q = p_i^{k_i} = p^k$. Với mỗi $j = 1, \dots, n$, kí hiệu
$$T_j(x_1, \dots, x_n) = \sum_{1 \le i_1 < i_2 < \dots < i_j \le n} x_{i_1}^{d/j} x_{i_2}^{d/j} \dots x_{i_j}^{d/j}.$$
Do $d$ là bội của $n! k \varphi(q)$, định lý Euler cho biết $x^{d/j} \equiv 1 \pmod q$ nếu $p \nmid x$ và $x^{d/j} \equiv 0 \pmod q$ nếu $p \mid x$. Vậy nếu có đúng $\nu$ số trong $x_1, \dots, x_n$ không chia hết cho $p$ thì $T_j(x_1, \dots, x_n) \equiv \binom{\nu}{j} \pmod q$.

Với $\nu = 1, 2, \dots, n$, ta biết $(1 - 1)^\nu = 1 - \binom{\nu}{1} + \binom{\nu}{2} - \dots \pm \binom{\nu}{n}$, do đó đa thức $T[q] = T_1 - T_2 + \dots \pm T_n$ đồng dư với $1$ modulo $q$ khi $x_1, \dots, x_n$ không cùng chia hết cho $p$. Nhờ định lý thặng dư Trung Hoa, chọn $T$ có các hệ số đồng dư với hệ số tương ứng của $T[p_i^{k_i}]$ modulo $p_i^{k_i}$ với mọi $i = 1, \dots, s$. Vậy $T(x_1, \dots, x_n) \equiv 1 \pmod M$ nếu $(x_1, \dots, x_n) \in H$.

*Bước 3:* Chọn $d$ là bội số của $d_0$ lớn hơn bậc của tất cả các $P_v$. Ta biết $T(v) = 1 + M_v l_v$ với $l_v \in \mathbb{Z}$ với mọi $v \in H$. Cuối cùng, đa thức
$$f(x_1, \dots, x_n) = T(x_1, \dots, x_n) - \sum_{v \in H} l_v Q_v(x_1, \dots, x_n)$$
thỏa mãn đề bài.

---

## 3. ĐA THỨC BẤT KHẢ QUY

Không như đa thức một biến, đa thức nhiều biến có thể bất khả quy kể cả trên trường số phức (chẳng hạn như đa thức $x^2 + y^2 - 1$). Vì vậy, khi nói đến tính khả quy của chúng, ta cần nói rõ trường đang xét.

**Bài toán 10.** *Cho $n$ là số nguyên dương. Chứng minh rằng đa thức $P(x, y) = x^n + xy + y^n$ không thể viết được dưới dạng $P(x, y) = G(x, y)H(x, y)$, trong đó $G(x, y)$ và $H(x, y)$ là các đa thức với hệ số thực, khác đa thức hằng.* *(Đề thi HSG Quốc gia năm 2012)*

Tuy nhiên, vẫn có những tiêu chuẩn bất khả quy cho đa thức nhiều biến.

**Bài toán 11.** *Tìm tất cả các số nguyên dương $n \ge 2$ sao cho đa thức*
$$P(a_1, a_2, \dots, a_n) = a_1^n + a_2^n + \dots + a_n^n - n a_1 a_2 \dots a_n$$
*theo $n$ biến $a_1, a_2, \dots, a_n$ là đa thức bất khả quy trên tập số thực.* *(ELMO Shortlist 2014)*

**Lời giải.** Dễ thấy khi $n = 2$ và $n = 3$ thì đa thức trên khả quy. Ta sẽ chứng minh các số cần tìm là $n \ge 4$. Xem đa thức đã cho như đa thức một biến theo $a_n$, ta chỉ cần chứng minh hệ số tự do của nó – đa thức $a_1^n + a_2^n + \dots + a_{n-1}^n$ – bất khả quy. Lại xét đa thức này như đa thức một biến theo $a_{n-1}$, và cứ thế, ta chỉ cần chứng minh rằng $a_1^n + a_2^n + a_3^n$ bất khả quy khi $n \ge 4$.

Đặt $a_1 = a, a_2 = b, a_3 = c$, ta có:
$$a^n + b^n + c^n = \prod_{i=1}^n \left(a + \omega_i \sqrt[n]{b^n + c^n}\right),$$
trong đó $\omega_i$ là các căn bậc $n$ của $-1$ (hoặc căn đơn vị tương ứng). Giả sử ta có thể tách $a^n + b^n + c^n$ thành hai đa thức hệ số thực. Khi đó hệ số tự do của một trong hai đa thức này có dạng $\omega (b^n + c^n)^{k/n}$ với $0 < k < n$ và $\omega$ là hằng số khác $0$. Vậy biểu thức này phải là một đa thức, gọi là $Q(b, c)$. Nhưng khi đó $(b^n + c^n)^k = \omega^{-n} Q(b, c)^n$. Ở vế phải, mỗi nhân tử bất khả quy có số bội chia hết cho $n$, trong khi $b^n + c^n$ không có nghiệm kép, nên mọi nhân tử bên vế trái đều có số bội là $k < n$, vô lý. Ta hoàn tất chứng minh.

**Nhận xét.** Tổng quát hơn, *tiêu chuẩn Ehrenfeucht* phát biểu rằng: Giả sử $f_1(x_1), f_2(x_2), \dots, f_r(x_r)$ là các đa thức hệ số phức. Khi đó đa thức $f_1(x_1) + f_2(x_2) + \dots + f_r(x_r) \in \mathbb{C}[x_1, \dots, x_r]$ luôn bất khả quy trên trường số phức khi $\deg f_i \ge 1$ và $r \ge 3$. Khi $r = 2$ thì đa thức này vẫn bất khả quy nếu ta có $\gcd(\deg f_1, \deg f_2) = 1$.

---

## 4. GIẢI TÍCH

Hai bài toán được giới thiệu dưới đây có lời giải ngắn, nhưng không đồng nghĩa với việc nó dễ nghĩ ra. Điểm chung của chúng nằm ở việc vận dụng tính liên tục của hàm đa thức trong không gian.

**Bài toán 12.** *Cho đa thức ba biến có hệ số nguyên $P(x, y, z)$ sao cho với mọi số thực $a, b, c$, $P(a, b, c) = 0 \Leftrightarrow a = b = c$. Tìm số nguyên $r$ lớn nhất sao cho với mọi đa thức $P(x, y, z)$ có tính chất như trên và các số nguyên $m, n$ thì $m^r \mid P(n, n + m, n + 2m)$.* *(Singapore MO 2019)*

**Lời giải.** Xét đa thức $P(x, y, z) = (x - y)^2 + (y - z)^2$, ta có $r \le 2$. Ta sẽ chứng minh $r = 2$.

Để ý rằng, nếu tồn tại hai điểm trong $\mathbb{R}^3$ sao cho giá trị $P$ tại hai điểm đó trái dấu, ta có thể vẽ một đường liên tục nối hai điểm đó mà không cắt đường thẳng $x = y = z$. Do tính liên tục của $P$ nên ít nhất một điểm trên đường này có giá trị $P$ là $0$, trái giả thiết. Vậy đa thức $P$ luôn không dương hoặc luôn không âm. Giả sử $P \ge 0$. Xét đa thức hệ số nguyên $Q(t) = P(n, n + t, n + 2t)$ với mọi $n$ cố định. $Q$ có đúng một nghiệm tại $t = 0$ và nhận giá trị dương tại mọi điểm khác, do đó $Q$ có nghiệm kép $t = 0$, hay $Q(t) \vdots t^2$.

**Nhận xét.** Đặt $u = y - x, v = z - y$. Khi đó
$$P(x, y, z) = Q(x, u, v) = uv Q_1 + u^2 Q_2 + v^2 Q_3 + u R_1 + v R_2 + R_3,$$
trong đó $Q_1, Q_2, Q_3$ là các đa thức theo $x, u, v$, còn $R_1, R_2, R_3$ là các đa thức theo $x$. Thay $u = v = 0, x = 0$ (và mọi $x$) ta được $R_3 \equiv 0$. Thay $v = 0, x = a$ ta có $Q(a, u, 0) = u^2 Q_2(a, u, 0) + u R_1(a)$. Mặt khác, $P \ge 0$ nên với mọi $a$ cố định, $Q$ có nghiệm kép $u = 0$. Vậy $R_1 \equiv 0$, tương tự $R_2 \equiv 0$. Do đó $P(x, y, z) = uv Q_1 + u^2 Q_2 + v^2 Q_3$.

---

**Bài toán 13.** *Cho đa thức hai biến $P(x, y)$ với hệ số thực. Kí hiệu $Q(x, y)$ là tổng của các đơn thức có bậc lớn nhất trong $P(x, y)$. Biết rằng tồn tại các số thực $x_1, y_1, x_2, y_2$ sao cho $Q(x_1, y_1) > 0$ và $Q(x_2, y_2) < 0$. Chứng minh rằng không tồn tại số dương $M$ sao cho khoảng cách từ mọi điểm thuộc tập hợp $\{(x, y) \mid P(x, y) = 0\}$ đến gốc tọa độ đều bị chặn trên bởi $M$.* *(Iran MO 2010)*

**Lời giải.** Giả sử tồn tại chặn trên $M$ như vậy. Ta có thể giả sử $(x_i, y_i) \ne (0, 0), i \in \{1, 2\}$ vì $Q$ liên tục. Hàm số $P(tx_i, ty_i), i \in \{1, 2\}$ là hai đa thức theo $t$ có cùng bậc với $Q$ và theo giả thuyết, chúng lần lượt có hệ số của số hạng cao nhất là số dương và số âm. Vậy tồn tại $s > 0$ sao cho hai điểm $(sx_i, sy_i), i \in \{1, 2\}$ nằm ngoài đường tròn có tâm tại gốc tọa độ và bán kính $M$, ngoài ra $P(sx_1, sy_1) > 0$ và $P(sx_2, sy_2) < 0$.

Mặt khác, tồn tại một đường đi $C$ đi từ $(sx_1, sy_1)$ đến $(sx_2, sy_2)$ mà không đi qua đường tròn. Do $P$ liên tục, suy ra tồn tại điểm $(x, y) \in C$ nằm ngoài đường tròn mà $P(x, y) = 0$, mâu thuẫn.

---

## 5. CÁC DẠNG TOÁN KHÁC

**Bài toán 14.** *Cho $f, g$ là các đa thức hệ số thực một biến, còn $a$ là đa thức hai biến sao cho $f(x) - f(y) = a(x, y)\big(g(x) - g(y)\big), \forall x, y \in \mathbb{R}$. Chứng minh rằng tồn tại đa thức $h(x)$ sao cho $f(x) = h(g(x)), \forall x \in \mathbb{R}$.* *(IMO Shortlist 1992)*

**Lời giải.** Ta chứng minh bằng quy nạp theo bậc của $f$. Nếu bậc của $f$ nhỏ hơn bậc của $g$ thì bậc của $f(x) - f(y)$ theo $x$ nhỏ hơn bậc của $g(x) - g(y)$ theo $x$, suy ra $f$ là hàm hằng. Xét khi bậc của $f$ không nhỏ hơn bậc của $g$. Tịnh tiến $f'(x) = f(x) - f(0)$ và $g'(x) = g(x) - g(0)$, ta có thể giả sử $f(0) = g(0) = 0$. Từ điều kiện đề bài, cho $y = 0$, ta được $f(x) = f_1(x)g(x)$, trong đó $f_1(x) = a(x, 0)$ có bậc nhỏ hơn $f$. Ta có
$$a(x, y)\big[g(x) - g(y)\big] = f(x) - f(y) = f_1(x)g(x) - f_1(y)g(y) = \big[f_1(x) - f_1(y)\big]g(x) + f_1(y)\big[g(x) - g(y)\big].$$
Do $g(x)$ nguyên tố cùng nhau với $g(x) - g(y)$ nên tồn tại đa thức $b(x, y)$ sao cho $f_1(x) - f_1(y) = b(x, y)\big(g(x) - g(y)\big)$. Theo giả thiết quy nạp thì tồn tại đa thức $h_1$ sao cho $f_1(x) = h_1(g(x))$, khi đó $f(x) = g(x)h_1(g(x)) = h(g(x))$ với $h(x) = x h_1(x)$.

---

**Bài toán 15.** *Cho số nguyên $n \ge 2$. Gọi $P(x_1, x_2, \dots, x_n)$ là một đa thức khác không $n$ biến với hệ số thực. Giả sử rằng khi $r_1, r_2, \dots, r_n$ là các số thực, sao cho ít nhất hai trong chúng bằng nhau, thì $P(r_1, r_2, \dots, r_n) = 0$. Chứng minh rằng $P(x_1, x_2, \dots, x_n)$ là tổng của ít nhất $n!$ đơn thức.* *(USAJMO 2020)*

**Lời giải.** Ta có nhận xét đơn giản sau: với $1 \le i < j \le n$, mọi đơn thức của $P$ đều chứa ít nhất một trong hai thừa số $x_i$ và $x_j$. Điều này có được nhờ dựa vào giả thuyết $P$ đồng nhất với $0$ nếu ta xét $x_i = x_j = 0$.

Ta sẽ chứng minh bài toán bằng quy nạp theo $n$, với trường hợp $n = 2$ là dễ thấy. Không mất tính tổng quát, giả sử $P$ không chia hết cho $x_1, \dots, x_n$, vì nếu có, ta chỉ cần chia phần tử này ra. Ở bước quy nạp, ta thấy rằng $n$ đa thức $P(x_1, \dots, x_{i-1}, 0, x_{i+1}, \dots, x_n)$ ($1 \le i \le n$) đều thỏa mãn điều kiện quy nạp và không đồng nhất với $0$ do $x_i$ không chia hết $P$. Vậy theo giả thuyết quy nạp, mỗi đa thức như vậy có $(n - 1)!$ đơn thức. Theo nhận xét đầu bài thì các đơn thức này được suy ra từ các đơn thức đôi một khác nhau trong đa thức $P$ ban đầu. Vậy $P$ có ít nhất $n \cdot (n - 1)! = n!$ đơn thức.

**Nhận xét.** Quan sát đầu bài không còn đúng nữa nếu thay $\mathbb{R}$ bằng một trường hữu hạn $\mathbb{F}_p$. Đa thức Vandermonde $P = \prod_{1 \le i < j \le n}(x_i - x_j)$ gồm đúng $n!$ đơn thức và thỏa mãn đề bài.

Trước khi đi đến bài toán tiếp theo, ta thử quan sát xem phép chia đa thức khi làm việc với hai biến số trông như thế nào. Giả sử muốn chia $x^2 y + xy^2 + y^2$ cho $xy - 1$. Xem chúng như đa thức một biến theo $x$, ta được:
$$x^2 y + xy^2 + y^2 = \left(x + y + \frac{1}{y}\right)(xy - 1) + \left(y^2 + y + \frac{1}{y}\right).$$
Thương và số dư là đa thức theo $x$ có hệ số là các hàm hữu tỉ theo $y$, với $\deg_x(xy - 1) > \deg_x\left(y^2 + y + \frac{1}{y}\right)$.

---

**Bài toán 16.** *Cho $A = A(x, y)$ và $B = B(x, y)$ là các đa thức hai biến với hệ số thực. Giả sử rằng $\dfrac{A(x, y)}{B(x, y)}$ là một đa thức theo $x$ với vô hạn các giá trị của $y$, và là một đa thức theo $y$ với vô hạn các giá trị của $x$. Chứng minh rằng $A$ chia hết cho $B$.* *(USA TSTST 2016)*

**Lời giải.** Dùng thuật toán chia trên $(\mathbb{R}(y))[x]$ ta thu được $A = Q \cdot B + R$, với $Q, R \in (\mathbb{R}(y))[x]$ và $\deg_x B > \deg_x R$. Theo giả thuyết có vô hạn giá trị $y_0$ sao cho $B(x, y_0) \mid A(x, y_0)$, tức là $B(x, y_0) \mid R(x, y_0)$ như các đa thức theo $x$. Hơn nữa $\deg_x B(x, y_0) > \deg_x R(x, y_0)$ ngoại trừ hữu hạn giá trị $y_0$, tức có vô hạn giá trị $y_0$ sao cho $R(x, y_0) \equiv 0$. Vậy mỗi hệ số của $x^i$ trong $\mathbb{R}(y)$ có vô số nghiệm, nên $R \equiv 0$.

Vậy ta viết được $\dfrac{A}{B} = \dfrac{F(x, y)}{M(y)}$ với $F \in \mathbb{R}[x, y]$ và $M \in \mathbb{R}[y]$. Lập luận tương tự, $\dfrac{A}{B} = \dfrac{F(x, y)}{M(y)} = \dfrac{G(x, y)}{N(x)}$. Dựa vào tính phân tích duy nhất của đa thức trên $\mathbb{R}[x, y]$, giả sử $\gcd(F, M) = \gcd(G, N) = 1$. Hơn nữa $\gcd(M, N) = 1$. Mà $F \cdot N = G \cdot M$, suy ra $M \mid F \cdot N$, tức $M$ là đa thức hằng, cho ta kết quả bài toán.

---

**Bài toán 17.** *Cho đa thức ba biến $P(x, y, z)$ có hệ số thực thỏa mãn đồng nhất thức*
$$P(x, y, z) = P(x, y, xy - z) = P(x, zx - y, z) = P(yz - x, y, z).$$
*Chứng minh rằng tồn tại đa thức một biến $F(t)$ sao cho $P(x, y, z) = F(x^2 + y^2 + z^2 - xyz)$.* *(IMO Shortlist 2019)*

**Lời giải.** Gọi một đa thức $P(x, y, z)$ là *đối xứng yếu* nếu $P(x, y, z) = P(x, y, xy - z)$, và là *đối xứng* nếu thỏa mãn điều kiện đề bài.

*Bước 1:* Mọi đa thức đối xứng yếu đều là đa thức theo $x, y$ và $z(xy - z)$. Thật vậy, xét $P_1(x, y, z) := P\left(x, y, z + \frac{1}{2}xy\right)$ thỏa mãn $P_1(x, y, z) = P_1(x, y, -z)$, do đó là đa thức theo $x, y$ và $z^2$. Vậy $P$ là đa thức theo $x, y$ và $\left(z - \frac{1}{2}xy\right)^2 = -z(xy - z) + \frac{1}{4}x^2 y^2$, tức theo $x, y$ và $-z(xy - z)$.

*Bước 2:* Giả sử $P$ đối xứng yếu. Xét đơn thức $\mu x^a y^b z^c$ có bậc cao nhất trong $P(x, y, z)$, ta chứng minh $a, b \ge c$. Xét khai triển $P(x, y, z) = \sum_{i, j, k} \mu_{ijk} x^i y^j [z(xy - z)]^k$. Đặt $m = \max_{i, j, k: \mu_{ijk} \ne 0}(i + j + 3k)$. Với mỗi $i, j, k$ thỏa $i + j + 3k = m$ thì số hạng $\mu_{ijk} x^i y^j [z(xy - z)]^k$ có số hạng bậc cao nhất là $\mu_{ijk} x^{i+k} y^{j+k} z^k$. Vậy $\deg P = m$ và các đơn thức bậc lớn nhất trong $P$ là $\sum_{i+j+3k=m} \mu_{ijk} x^{i+k} y^{j+k} z^k$, suy ra $a, b \ge c$.

*Bước 3:* Quy nạp theo $m = \deg P$. Với $m = 0$ đúng. Với $m > 0$, áp dụng bước 2 cho cả ba phép đối xứng, $P$ có đúng một đơn thức bậc lớn nhất dạng $\mu (xyz)^c$. Đa thức $P_0(x, y, z) = P(x, y, z) - \mu(xyz - x^2 - y^2 - z^2)^c$ có bậc nhỏ hơn $m$ và cũng đối xứng nên theo giả thiết quy nạp là đa thức theo $xyz - x^2 - y^2 - z^2$, suy ra đpcm.

**Nhận xét.** Điều kiện bài toán gợi nhớ đến phương trình nghiệm nguyên Markov $a^2 + b^2 + c^2 = 3abc$. Tổng quát hơn, với $n > 2$ hoặc $n = 1$, đa thức thỏa $P(x_1, \dots, x_n) = P(x_1, \dots, x_{n-1}, x_1 x_2 \dots x_{n-1} - x_n)$ (và các hoán vị) là đa thức theo $x_1 x_2 \dots x_n - x_1^2 - \dots - x_n^2$; riêng $n = 2$ có phản ví dụ $P(x, y) = x^6 + y^6 + (x - y)^6$.

---

**Bài toán 18.** *Cho các số nguyên $m, n \ge 2$. Cho $f(x_1, \dots, x_n)$ là đa thức hệ số thực sao cho*
$$f(x_1, \dots, x_n) = \left\lfloor \frac{x_1 + \dots + x_n}{m} \right\rfloor$$
*(bản in thiếu dấu phần nguyên $\lfloor \cdot \rfloor$)* *với mọi $x_1, \dots, x_n \in \{0, 1, \dots, m - 1\}$. Chứng minh rằng bậc của $f$ không nhỏ hơn $n$.* *(IMO Shortlist 2018)*

**Lời giải.** Ta đưa bài toán về một biến qua bổ đề sau:

*Bổ đề.* Cho các số nguyên không âm $a_1, \dots, a_n$ và đa thức khác không $G(x)$ với $\deg G \le a_1 + \dots + a_n$. Giả sử đa thức $F(x_1, \dots, x_n)$ thỏa mãn $F(x_1, \dots, x_n) = G(x_1 + \dots + x_n)$ với mọi $(x_1, \dots, x_n) \in \{0, 1, \dots, a_1\} \times \dots \times \{0, 1, \dots, a_n\}$. Khi đó $F$ không là đa thức không và $\deg F \ge \deg G$.

*Chứng minh.* Định nghĩa $(\Delta p)(x) = p(x + 1) - p(x)$ và $(\Delta_k p)(x_1, \dots, x_n) = p(x_1, \dots, x_k + 1, \dots, x_n) - p(x_1, \dots, x_n)$. Ta quy nạp theo $\deg G$. Với $\deg G = 0$ dễ thấy. Giả sử $\deg G \ge 1$; do $a_1 + \dots + a_n \ge \deg G \ge 1$, không mất tổng quát giả sử $a_1 \ge 1$. Xét $F_1 = \Delta_1 F$ và $G_1 = \Delta G$. Trên lưới $\{0, \dots, a_1 - 1\} \times \dots \times \{0, \dots, a_n\}$ ta có $F_1(x_1, \dots, x_n) = G_1(x_1 + \dots + x_n)$, với $\deg G_1 = \deg G - 1 \le (a_1 - 1) + a_2 + \dots + a_n$. Theo giả thiết quy nạp, $F_1 \not\equiv 0$ và $\deg F_1 \ge \deg G_1$, suy ra $\deg F \ge \deg F_1 + 1 \ge \deg G_1 + 1 = \deg G$.

*Trở lại bài toán.* Dùng công thức nội suy Lagrange xác định duy nhất đa thức $g(x)$ sao cho $g(x) = \lfloor x/m \rfloor$ với $x \in \{0, 1, \dots, n(m - 1)\}$ và $\deg g \le n(m - 1)$. Do $g(0) = g(1) = 0, g(m) = 1$ nên $\deg g \ge 2$. Áp dụng bổ đề cho $a_1 = \dots = a_n = m - 1$ ta được $\deg f \ge \deg g$. Xét đa thức $h(x) = g(x + m) - g(x) - 1$. Ta có $\deg h = \deg g - 1 \ge 1$. Mặt khác $h$ triệt tiêu tại các điểm $0, 1, \dots, n(m - 1) - m$, nên $h$ có ít nhất $(n - 1)(m - 1)$ nghiệm. Vậy
$$\deg f \ge \deg g = \deg h + 1 \ge (n - 1)(m - 1) + 1 \ge n.$$

---

## 6. BÀI TẬP

1. Xác định tất cả các đa thức hai biến $P(x, y)$ thỏa mãn: với mọi số thực $a, b, c$, ta có
$$P(ab, c^2 + 1) + P(bc, a^2 + 1) + P(ca, b^2 + 1) = 0.$$
*(Iran TST 2010)*

2. Cho đa thức $P(x, y)$ là đa thức hai biến có hệ số thực. Biết rằng $P(x, y) = P(x + 2y, x + y)$. Chứng minh rằng $P(x, y)$ có thể viết thành đa thức một biến theo $(x^2 - 2y^2)^2$. *(Tuymaada Olympiad 2015)*

3. Đặt $N$ là số các đa thức $P(x_1, x_2, \dots, x_{2016})$ có bậc không lớn hơn $2015$ và hệ số thuộc tập hợp $\{0, 1, 2\}$ sao cho $P(a_1, \dots, a_{2016}) \equiv 1 \pmod 3$ với mọi $(a_1, \dots, a_{2016}) \in \{0, 1\}^{2016}$. Tìm số dư trong phép chia $v_3(N)$ cho $2011$, trong đó $v_3(N)$ là số nguyên lớn nhất sao cho $3^{v_3(N)} \mid N$. *(OMO 2016)*

4. Tồn tại hay không vô hạn các điểm $(x_1, y_1), (x_2, y_2), \dots$ sao cho với mọi dãy vô hạn các số thực $b_1, b_2, \dots$ đều tồn tại một đa thức $P(x, y) \in \mathbb{R}[x, y]$ sao cho với mọi $i \in \mathbb{Z}^+$: $P(x_i, y_i) = b_i$? *(Iran MO 2016)*

5. Một cặp số $(a, b)$ được gọi là nghiệm của đa thức $f \in \mathbb{R}[x, y]$ nếu $f(a, b) = 0$. Nếu hai đa thức $p, q \in \mathbb{R}[x, y]$ có vô số nghiệm chung, liệu ta có kết luận được rằng tồn tại một đa thức khác hằng $r \in \mathbb{R}[x, y]$ sao cho $r$ là ước chung của $p$ và $q$? *(KöMaL 2018)*

6. Một đa thức $f \in \mathbb{Z}[X, Y]$ có hệ số nguyên, và với mọi cặp số nguyên tố $p, q$ phân biệt, số $f(p, q)$ chia hết cho $p$ hoặc $q$. Chứng minh rằng $f(X, Y) = Xg(X, Y)$ hoặc $f(X, Y) = Yg(X, Y)$ với một đa thức hệ số nguyên $g$ nào đó.

7. Cho hai đa thức $f, g \in \mathbb{R}[x]$. Chứng minh rằng tồn tại đa thức khác đa thức không $P \in \mathbb{R}[x, y]$ sao cho $P(f, g) = 0$. *(Mathematical Reflections 2008)*

## TÀI LIỆU THAM KHẢO

- [1] Titu Andreescu, Gabriel Dospinescu, and Oleg Mushkarov, *Number Theory: Concepts and Problems*, XYZ Press, 2017.
- [2] Titu Andreescu, Gabriel Dospinescu, *Problems from the Book*, XYZ Press, 2017.
- [3] Tạp chí *Gazeta Matematică*.
- [4] Tạp chí *Mathematical Reflections*.
- [5] Tạp chí *American Mathematical Monthly*.
- [6] Tạp chí *KöMaL*.
- [7] Trang web *Art of Problem Solving*: artofproblemsolving.com.
- [8] *IMO Shortlists 1992, 2018, 2019*.
