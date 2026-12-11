---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/123 – Bài 10/123)"
slug: "03-giai-bai-ky-truoc-123"
section: "Giải bài kỳ trước"
issue: 126
month: "7–8"
year: 1982
magazine_pages: "6–11"
lang: vi
permalink: /thtt/126/03-giai-bai-ky-truoc-123/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/123

*Cho tập hợp $A$ gồm $992$ số tự nhiên phân biệt, mỗi số chưa vượt quá $k$.*

*Tìm giá trị lớn nhất của $k$ sao cho trong $A$ có ít nhất một số là bội của số khác.*

**Lời giải.** Ta xét tất cả các tập hợp $A_i$ ($i = 1, 2, 3, \dots, 991$) với $A_i$ gồm $992$ số tự nhiên liên tiếp kể từ $i$ trở lên như sau:

$$\begin{aligned}
A_1 &= \{1, 2, 3, \dots, 992\}, \\
A_2 &= \{2, 3, 4, \dots, 993\}, \\
&\dots \\
A_{990} &= \{990, 991, \dots, 1981\}, \\
A_{991} &= \{991, 992, \dots, 1982\}.
\end{aligned}$$

Dễ thấy rằng trong mỗi tập hợp $A_i$ trên đều tồn tại ít nhất một số là bội số của số khác cũng thuộc $A_i$. Vậy đến đây ta đã tìm thấy số $k$ thỏa mãn đầu bài là $1982$. Ta chứng minh rằng $1982$ chính là giá trị lớn nhất trong các số $k$ phải tìm.

Thật vậy, giả sử $k > 1982$ tức $k = 1982 + a$ ($a$ nguyên dương). Xét tập hợp gồm $992$ số hạng sau, mỗi số chưa vượt quá $k$:

$$A = \{991 + a,\ 992 + a,\ \dots,\ 1981 + a,\ 1982 + a\},$$

có $1982 + a < 2(991 + a)$, tức số lớn nhất thuộc $A$ luôn nhỏ hơn $2$ lần số nhỏ nhất thuộc $A$. Từ đây suy ra trong $A$ không tồn tại một số nào là bội số của số khác thuộc $A$, trái với yêu cầu của đầu bài.

Tóm lại số lớn nhất phải tìm là $1982$.

*L. H.*

## Bài 2/123

*Tìm tất cả các nghiệm nguyên dương $(x, y, z)$ của hệ phương trình*

$$\begin{cases} x^2 + y^2 + z^2 = 1982 \\ x + y + z = 68. \end{cases}$$

**Lời giải.** Bình phương của số tự nhiên $n$, khi chia cho $8$, cho số dư $1$ (nếu $n$ lẻ), hoặc $0$ (nếu $n$ có dạng $4k$), hoặc $4$ (nếu $n$ có dạng $4k + 2$). Vì $1982 \equiv 6 \pmod{8}$ nên từ phương trình thứ nhất, ta suy ra rằng trong ba số $x, y, z$, phải có hai số lẻ và một số dạng $4k + 2$.

Mặt khác, bình phương của số tự nhiên $n$, khi chia cho $3$, cho số dư $0$ (nếu $n$ chia hết cho $3$), hoặc $1$ (nếu $n$ không chia hết cho $3$). Vì $1982 \equiv 2 \pmod{3}$ nên từ phương trình đầu, ta suy ra rằng trong ba số $x, y, z$, phải có một số chia hết cho $3$ và hai số không chia hết cho $3$, tức là hai số này có dạng $3k + 1$ hoặc $3k + 2$. Trong phương trình thứ hai, ta có $68 \equiv 2 \pmod{3}$; vậy hai số ấy phải đồng thời có dạng $3k + 1$.

Tóm lại, ta đã chứng tỏ rằng trong ba số $x, y, z$, có hai số lẻ và hai số dạng $3k + 1$, như vậy phải có một số vừa lẻ, vừa có dạng $3k + 1$, tức là có dạng $6k + 1$. Có thể coi rằng $z = 6k + 1$.

Vì $z^2 < 1982 < 45^2$, nên $z$ chỉ có thể lấy một trong $8$ giá trị: $1, 7, 13, 19, 25, 31, 37, 43$.

Như vậy ta phải tìm nghiệm nguyên dương của hệ phương trình

$$\begin{cases} x^2 + y^2 = 1982 - z^2 \\ x + y = 68 - z, \end{cases}$$

với $z$ lấy các giá trị ở trên. Muốn vậy, để ý rằng

$$\begin{aligned}
(x - y)^2 &= 2(x^2 + y^2) - (x + y)^2 \\
&= 2(1982 - z^2) - (68 - z)^2 \\
&= -3z^2 + 136z - 660. \tag{1}
\end{aligned}$$

Bằng phép thử, cho $z$ lần lượt $8$ giá trị đã nêu, ta thấy rằng chỉ với giá trị $z = 19$ thì vế cuối cùng ở $(1)$ mới là một số chính phương, và ta đi đến nghiệm của hệ đã cho: $(10, 19, 39)$ (cùng các hoán vị của bộ số này).

## Bài 3/123

*Giải hệ phương trình*

$$\begin{cases} x^2 = |x| + y \\ y^2 = |y| + x. \end{cases}$$

*Lời giải của Nguyễn Hoành Cường (Trưng Vương, Qui Nhơn).*

Xét hệ phương trình qua các trường hợp sau:

a) $x \le 0,\ y \le 0$. Hệ đã cho trở thành

$$\begin{cases} x^2 = -x + y \\ y^2 = -y + x. \end{cases}$$

Cộng hai phương trình ta được $x^2 + y^2 = 0$ vậy $x = 0,\ y = 0$. Từ đây và hệ phương trình đã cho, ta thấy chỉ cần xét thêm các trường hợp cả $x$ và $y$ đều khác không.

b) $x > 0,\ y > 0$. Hệ đã cho trở thành

$$\begin{cases} x^2 = x + y \\ y^2 = y + x, \end{cases}$$

tức ta có $x = y$ và $x^2 = 2x$. Ta thấy ngay hệ có nghiệm $x = y = 2$.

c) $x > 0,\ y < 0$. Hệ đã cho trở thành

$$\begin{cases} x^2 = x + y \\ y^2 = -y + x. \end{cases}$$

Cộng hai phương trình ta được $x^2 + y^2 - 2x = 0$.

Nếu $|y| > 1$ thì $\Delta' = 1 - y^2 < 0$, tức hệ vô nghiệm.

Nếu $|y| \le 1$ thì từ phương trình thứ 2 của hệ ta có

$$x = y^2 + y = y(y + 1) \le 0,$$

trái với điều kiện $x > 0$.

Như vậy trong trường hợp này hệ cũng vô nghiệm.

d) $x < 0,\ y > 0$. Vì trong hệ đã cho vai trò của $x$ và $y$ là như nhau nên trường hợp này cũng giống như trường hợp c).

Tóm lại hệ phương trình đã cho chỉ có hai nghiệm

$$x = y = 0 \quad \text{và} \quad x = y = 2.$$

*L. H.*

## Bài 4/123

*Tìm tất cả các cặp số tự nhiên $(m, n)$ để $|(p + 1)^{2m} - p^n|$ đạt giá trị nhỏ nhất, trong đó $p$ là số nguyên tố.*

*Lời giải của Nguyễn Hoành Cường (Qui Nhơn).*

**1. Nếu $n$ chẵn.**

$$|(p + 1)^{2m} - p^n| = |(p + 1)^m - p^{n/2}| \cdot [(p + 1)^m + p^{n/2}] \ge (p + 1)^m + p^{n/2} \ge 2p + 1$$

(vì $p$ và $p + 1$, một số là chẵn, một số là lẻ, nên hiệu các lũy thừa của chúng $\ge 1$).

Vậy nếu chỉ xét $n$ chẵn thì giá trị nhỏ nhất của $|(p + 1)^{2m} - p^n| = 2p + 1$, đạt được khi $m = 1,\ n = 2$.

**2. Nếu $n$ lẻ.**

Chỉ cần tìm $(m, n)$ để $|(p + 1)^{2m} - p^n| \le 2p + 1$.

a) Trường hợp $(p + 1)^{2m} - p^n < 0$. Ta có $p > 1$, và

$$\begin{aligned}
1 \le p^n - (p + 1)^{2m} &\le 2p + 1 \\
\Leftrightarrow 2 \le p^n - p^{2m} - \dots - 2mp &\le 2p + 2 \\
\Leftrightarrow \frac{2}{p} \le p^{n-1} - p^{2m-1} - \dots - 2m &\le \frac{2p + 2}{p} \le 3. \tag{*}
\end{aligned}$$

Đặt $A = p^{n-1} - p^{2m-1} - \dots - 2m$ thì $A$ chỉ có thể bằng $1, 2, 3$.

Ta có $p^n - (p + 1)^{2m} = Ap - 1$.

- Nếu $A = 1 \Rightarrow p^n - (p + 1)^{2m} = p - 1$. Vế trái lẻ nên $p = 2$, ta có

$$2^n - 3^{2m} = 1.$$

Vế trái là bội số của $4$ trừ $1$ khi $n > 1$ nên không thể bằng vế phải; còn nếu $n = 1$ thì vế trái $< 0$ cũng không thể bằng vế phải.

- Nếu $A = 2 \Rightarrow p^n - (p + 1)^{2m} = 2p - 1 \Leftrightarrow (p^n + 1) + 2 - (p + 1)^{2m} = 2(p + 1)$.

Vì $n$ lẻ nên $p^n + 1 \;\vdots\; (p + 1)$. Nhưng $2$ không chia hết cho $p + 1$. Vậy $A \ne 2$.

- Nếu $A = 3$. Từ $(*)$ suy ra $p = 2$, trở về trường hợp $A = 1$ (do $p^n - (p+1)^{2m} = 3 \cdot 2 - 1 = 5$, kiểm tra với $p = 2$: $2p + 1 = 5$ nhưng $A = 3$ cho $2^n - 9^m = 5$, xét mod 4 không thỏa mãn khi $n \ge 2$). Vậy trường hợp này cũng không có nghiệm.

b) Trường hợp $(p + 1)^{2m} - p^n > 0$. Ta có

$$\begin{aligned}
1 \le (p + 1)^{2m} - p^n &\le 2p + 1 \\
\Leftrightarrow 0 \le p^{2m} + \dots + 2mp - p^n &\le 2p \\
\Leftrightarrow 0 \le B = p^{2m-1} + \dots + 2m - p^{n-1} &\le 2.
\end{aligned}$$

$B$ nguyên nên chỉ có thể bằng $0, 1, 2$. Ta có

$$(p + 1)^{2m} - p^n = Bp + 1.$$

- $B = 0 \Rightarrow (p + 1)^{2m} - p^n = 1 \Leftrightarrow [(p + 1)^m - 1][(p + 1)^m + 1] = p^n \Rightarrow (p + 1)^m - 1 = p^r$, $(p + 1)^m + 1 = p^s$ với $r, s$ nguyên và $r + s = n$. Suy ra $p^s - p^r = 2$, chỉ xảy ra khi $p = 2,\ r = 1,\ s = 2 \Rightarrow n = 3$.

Giá trị bé nhất của $|(2 + 1)^{2m} - 2^n|$ bằng $1$, khi $m = 1,\ n = 3$.

- $B = 1 \Rightarrow (p + 1)^{2m} - p^n = p + 1$. Vế trái lẻ, vế phải chẵn (với $p$ lẻ; với $p = 2$ đã có giá trị nhỏ hơn là $1$). Vậy $B \ne 1$.

- $B = 2 \Rightarrow (p + 1)^{2m} - p^n = 2p + 1 \Leftrightarrow (p + 1)^{2m} - p^n + p^2 = (p + 1)^2$. $(**)$

Ta có $|p^n - p^2|$ không thể là bội của $(p + 1)^2$, vì nếu vậy thì $n > 1$ và $|p^n - p^2| = p^n - p^2 = p^2(p^{n-2} - 1)$; nhưng $p^{n-2} - 1$ với $n - 2$ lẻ không chia hết cho $p + 1$. Vậy không thể có $(**)$.

**Tóm lại:** Với $p = 2$ thì $|(p + 1)^{2m} - p^n|$ đạt giá trị nhỏ nhất bằng $1$, khi $m = 1,\ n = 3$. Với $p$ là số nguyên tố lẻ thì $|(p + 1)^{2m} - p^n|$ đạt giá trị nhỏ nhất bằng $2p + 1$, khi $m = 1,\ n = 2$.

*P. Q. G.*

## Bài 5/123

*Giải và biện luận theo $k$ bất phương trình*

$$x + \sqrt{k + \sqrt{x}} < k.$$

**Lời giải.** Viết bất phương trình đã cho dưới dạng

$$\sqrt{k + \sqrt{x}} < k - x,$$

ta thấy rằng để các căn thức có nghĩa, và do vế phải lớn hơn vế trái, cần đặt điều kiện cho nghiệm $x$ và tham số $k$:

$$x \ge 0,\quad k + \sqrt{x} \ge 0,\quad k - x > 0,$$

tức là

$$k > x \ge 0. \tag{*}$$

Với các điều kiện đã đặt, ta có thể bình phương hai vế và được

$$k + \sqrt{x} < k^2 - 2kx + x^2$$

hay

$$0 < k^2 - (2x + 1)k + (x^2 - \sqrt{x}).$$

Coi vế phải là một tam thức bậc hai đối với $k$, ta phân tích được

$$0 < (x + \sqrt{x} + 1 - k)(x - \sqrt{x} - k). \tag{1}$$

Do điều kiện $(*)$, ta có $x - \sqrt{x} - k < 0$, vậy với điều kiện ấy, bất phương trình $(1)$ tương đương với

$$x + \sqrt{x} + 1 - k < 0,$$

hay, với $t = \sqrt{x} \ge 0$,

$$t^2 + t + (1 - k) < 0. \tag{2}$$

Trước hết, để $(2)$ có nghiệm, ta phải có

$$\Delta = 1 - 4(1 - k) = 4k - 3 > 0,$$

hay $k > 3/4$.

Khi đó vế trái của $(2)$ có hai nghiệm phân biệt $t_1 < t_2$, và bất phương trình $(2)$ có nghiệm

$$t_1 < t < t_2.$$

Vì $t = \sqrt{x} \ge 0$, nên để bất phương trình đã cho có nghiệm, ta cần phải có $t_2 > 0$. Theo hệ thức Viét, $t_1 + t_2 = -1$, vậy $t_1 < 0$, thành thử $t_1, t_2$ có dấu trái nhau, do đó lại theo hệ thức Viét $0 > t_1 t_2 = 1 - k$, từ đó suy ra $k > 1$. Ngược lại, nếu $k > 1$, thì $t_1 t_2 = 1 - k < 0$, vậy $t_1, t_2$ khác dấu, mà $t_1 < t_2$, do đó $t_1 < 0 < t_2$, và bất phương trình $(2)$ có nghiệm

$$0 \le \sqrt{x} < t_2,$$

hay

$$0 \le x < k - \frac{1 + \sqrt{4k - 3}}{2}. \tag{3}$$

**Tóm lại:**

- Nếu $k \le 1$: bất phương trình vô nghiệm.
- Nếu $k > 1$: bất phương trình có nghiệm $(3)$.

## Bài 6/123

*Giả sử $a, b, c$ là ba số không âm, liên hệ với nhau bằng biểu thức: $a + b + c = 1$.*

*Tìm tập hợp tất cả các giá trị có thể có được của biểu thức sau đây*

$$S = \frac{a}{1 + b - a} + \frac{b}{1 + c - b} + \frac{c}{1 + a - c}.$$

*Lời giải của bạn Nguyễn Hoành Cường (Quy Nhơn).*

Do $1 \ge 1 - (a - b)^2$ nên $\dfrac{a}{1 + b - a} \ge a(1 + a - b)$. Cũng vậy, ta có $\dfrac{b}{1 + c - b} \ge b(1 + b - c)$, $\dfrac{c}{1 + a - c} \ge c(1 + c - a)$. Suy ra:

$$\begin{aligned}
S &\ge a(1 + a - b) + b(1 + b - c) + c(1 + c - a) \\
&= a + b + c + a^2 + b^2 + c^2 - ab - bc - ca \\
&= 1 + \frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{2} \ge 1.
\end{aligned}$$

Dấu bằng chỉ xảy ra khi $a = b = c$.

Ta chứng tỏ $S$ nhận mọi giá trị thực lớn hơn hay bằng $1$.

Lấy $k$ tùy ý, $k \in [1, +\infty)$. Có 2 trường hợp:

**1) $k \ge \sqrt{2}$.**

Ta chọn $c = 0$, còn phải tìm $a, b$ sao cho $a + b = 1$ và $\dfrac{a}{2b} + \dfrac{b}{a} = k$.

Dễ dàng suy ra được:

$$a = \frac{k + 2 - \sqrt{k^2 - 2}}{3 + 2k}, \qquad b = \frac{k + 1 + \sqrt{k^2 - 2}}{3 + 2k}.$$

Với các giá trị này, rõ ràng $a, b, c$ không âm và $a + b + c = 1$.

**2) $1 \le k < \sqrt{2}$.**

Ta chọn $c = 1/3$; $a, b$ được tính từ hệ phương trình: $a + b = 2/3$ và

$$\frac{a}{1 + b - a} + \frac{b}{1 + 1/3 - b} + \frac{1/3}{1 + a - 1/3} = k.$$

Từ đó ta có:

$$a^2(27 + 18k) - (27 + 3k)a + 15 - 10k = 0.$$

Chọn nghiệm $a$ là

$$a = \frac{9 + k - 3\sqrt{(k - 1)(9k + 11)}}{18 + 12k}.$$

Do $k < \sqrt{2} \Rightarrow k < 3/2$, vì vậy ta có

$$k^2 < \frac{9}{4} = \frac{180}{80} \Leftrightarrow (9 + k)^2 > 9(k - 1)(9k + 11),$$

hay $a > 0$, và

$$b = \frac{3 + 7k + 3\sqrt{(9k + 11)(k - 1)}}{18 + 12k} > 0.$$

Dễ thấy $a + b + c = 1$.

Tóm lại, ta luôn luôn tìm được $a, b, c$ không âm, tổng bằng $1$, để có $S = k$. Đây là điều phải chứng minh.

*L. H.*

## Bài 7/123

*Hãy tìm các tứ diện có thể tích lớn nhất nằm trọn bên trong một khối lập phương cho trước.*

**Lời giải.**

**1.** Trước hết tìm tứ diện có thể tích lớn nhất nằm trọn bên trong một mặt cầu cho trước. Ta thấy tứ diện đó:

- Các đỉnh phải nằm trên mặt cầu, vì nếu không thì có tứ diện lớn hơn bao lấy nó cũng nằm trọn trong mặt cầu.
- Phải là tứ diện đều vì nếu tứ diện $MNPQ$ không đều (có các đỉnh nằm trên mặt cầu) thì có ít nhất hai cạnh kề nhau không bằng nhau, chẳng hạn $NP > NQ$. Trong đường tròn ngoại tiếp tam giác $NPQ$ (đường tròn nằm trên mặt cầu), dựng tam giác cân $N'PQ$ nội tiếp, ta có diện tích $N'PQ >$ diện tích $NPQ \Rightarrow$ tứ diện $MN'PQ$ có thể tích lớn hơn thể tích tứ diện $MNPQ \Rightarrow MNPQ$ không phải là tứ diện có thể tích lớn nhất trong các tứ diện nằm trọn bên trong mặt cầu.

Dễ thấy rằng tất cả các tứ diện đều, có các đỉnh trên mặt cầu, đều bằng nhau nên đều là các tứ diện có thể tích lớn nhất.

**2.** Cho lập phương $ABCDEFGH$. Dựng mặt cầu $(O)$ ngoại tiếp lập phương đó. Các tứ diện đều $ACFH$ và $BEDG$ là các tứ diện có thể tích lớn nhất nằm trọn trong mặt cầu $(O)$ nên phải là các tứ diện có thể tích lớn nhất trong các tứ diện nằm trọn trong lập phương. Ngoài ra trong lập phương, bất kỳ tứ diện nào khác cũng là tứ diện có đỉnh không nằm trên mặt cầu, hoặc là tứ diện không đều, nên sẽ có thể tích nhỏ hơn thể tích hai tứ diện nói trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/figures/fig-03-bai7-123.svg' | relative_url }}" alt="Hình lập phương ABCDEFGH và tứ diện đều ACFH">
</figure>

Tóm lại chỉ có hai tứ diện $ACFH$ và $BEDG$ là có thể tích lớn nhất trong các tứ diện nằm trọn trong lập phương $ABCDEFGH$.

## Bài 8/123

*Trong không gian cho bốn điểm phân biệt $A, B, C, D$. Hỏi bốn điểm đã cho phải thỏa mãn điều kiện gì để bốn đường tròn, mỗi đường đi qua ba trong bốn điểm đó, bằng nhau?*

**Lời giải.**

**1. Bốn điểm $A, B, C, D$ đồng phẳng.**

a) $A, B, C, D$ lập thành tứ giác lồi. Giả sử $BC$ là một cạnh của tứ giác, vì đường tròn đi qua $B, C, D$ bằng đường tròn đi qua $B, C, A$ nên hai đường tròn đó phải trùng nhau. Vậy trong trường hợp này, điều kiện bốn điểm $A, B, C, D$ phải thỏa mãn là *bốn điểm đó phải nằm trên một đường tròn*.

b) Một trong bốn điểm nằm trong tam giác lập bởi ba điểm còn lại. Giả sử $D$ nằm trong tam giác $ABC$. Dễ thấy rằng nếu $D$ là trực tâm của tam giác $ABC$ thì các đường tròn nói trong đầu bài bằng nhau. Điểm $D$ không thể ở vị trí khác vì ba đường tròn bằng nhau chỉ có thể cắt nhau ở duy nhất điểm. Vậy trong trường hợp này, điều kiện bốn điểm $A, B, C, D$ phải thỏa mãn là *mỗi điểm là trực tâm của tam giác lập bởi ba điểm còn lại*.

**2. Bốn điểm $A, B, C, D$ không đồng phẳng.**

Bốn đường tròn, mỗi đường đi qua ba trong bốn điểm $A, B, C, D$ đều nằm trên mặt cầu ngoại tiếp tứ diện $ABCD$; các đường tròn đó bằng nhau nên mặt phẳng chứa các đường tròn đó phải cách đều tâm mặt cầu ngoại tiếp tứ diện. Vậy tâm hai mặt cầu nội tiếp và ngoại tiếp tứ diện $ABCD$ phải trùng nhau.

Các tam giác mặt của tứ diện không thể có góc tù, vì nếu trái lại chẳng hạn tam giác $ABC$ có góc tù thì đường vuông góc với mặt phẳng chứa $ABC$, kẻ từ tâm đường tròn ngoại tiếp tứ diện sẽ cắt mặt phẳng đó tại điểm ngoài tam giác, điểm đó không phải là tiếp điểm của đường tròn nội tiếp tứ diện với mặt $ABC$, trái với kết quả trên.

Các đường tròn ngoại tiếp các mặt của tứ diện bằng nhau nên hai góc của hai mặt đối diện với cùng một cạnh bất kỳ phải bằng nhau (không bù nhau vì các góc đều không tù).

Ta chứng minh các cạnh đối nhau của tứ diện $ABCD$ phải bằng nhau. Thật vậy, giả sử trái lại chẳng hạn

$$AB > CD, \tag{1}$$

thế thì do góc $BAC$ bằng góc $BDC$ nên suy ra

$$BD > AC. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/figures/fig-03-bai8-123.svg' | relative_url }}" alt="Tứ diện ABCD trong lời giải bài 8/123">
</figure>

Từ $(1)$ và $(2)$ suy ra góc $ABD$ nhỏ hơn góc $ACD$, mâu thuẫn (!).

**3. Kết luận:** Điều kiện bốn điểm $A, B, C, D$ phải thỏa mãn là: hoặc bốn điểm nằm trên một đường tròn, hoặc chúng là đỉnh của một tứ điểm trực tâm, hoặc chúng lập thành một tứ diện có các cạnh đối bằng nhau.

## Bài 9/123

*Cho hình chóp đều $S.ABCDEF$. Từ một điểm $O$ trên đường cao $SH$ của hình chóp ta dựng mặt phẳng $\pi$, cắt $SA, SB, SC, SD, SE, SF$ tại $A_1, B_1, C_1, D_1, E_1, F_1$. Chứng minh các hệ thức:*

1) $\dfrac{1}{SA_1} + \dfrac{1}{SD_1} = \dfrac{1}{SB_1} + \dfrac{1}{SE_1} = \dfrac{1}{SC_1} + \dfrac{1}{SF_1}$;

2) $\dfrac{1}{SA_1} + \dfrac{1}{SC_1} + \dfrac{1}{SE_1} = \dfrac{1}{SB_1} + \dfrac{1}{SD_1} + \dfrac{1}{SF_1}$.

**Lời giải.** Nếu $\pi$ song song với đáy hình chóp thì các hệ thức phải chứng minh là hiển nhiên, nên ta giả sử $\pi$ không song song với đáy hình chóp. Trước hết ta chứng minh bổ đề: Nếu $AD$ là phân giác của góc $A$ trong tam giác $ABC$, $\widehat{A} = 2\alpha$, thì

$$\frac{1}{AB} + \frac{1}{AC} = \frac{2\cos\alpha}{AD}.$$

Thật thế, ta có diện tích tam giác $ABC$ bằng diện tích tam giác $ABD$ cộng với diện tích tam giác $ADC$, suy ra

$$AB \cdot AC \cdot \sin 2\alpha = AB \cdot AD \cdot \sin\alpha + AC \cdot AD \cdot \sin\alpha \Leftrightarrow \frac{AB + AC}{AB \cdot AC} = \frac{\sin 2\alpha}{AD \cdot \sin\alpha} \Leftrightarrow \frac{1}{AC} + \frac{1}{AB} = \frac{2\cos\alpha}{AD} \quad (\text{đpcm}).$$

**1)** Gọi $\alpha$ là góc giữa đường cao của hình chóp với các cạnh bên, áp dụng bổ đề trên, ta có

$$\frac{1}{SA_1} + \frac{1}{SD_1} = \frac{1}{SB_1} + \frac{1}{SE_1} = \frac{1}{SC_1} + \frac{1}{SF_1} = \frac{2\cos\alpha}{SO}.$$

**2)** Ta tính $\dfrac{1}{SA_1} + \dfrac{1}{SC_1} + \dfrac{1}{SE_1}$.

Qua $O$ dựng mặt phẳng song song với đáy hình chóp, cắt $SA, SC, SE$ tương ứng tại $A_2, C_2, E_2$. Không mất tổng quát, ta có thể giả sử vị trí của các điểm $A_i, C_i, E_i$ ($i = 1, 2$) như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/figures/fig-03-bai9-123.svg' | relative_url }}" alt="Hình chóp S.ACE và các mặt phẳng cắt qua O">
</figure>

Mặt phẳng $A_2 E_1 O$ cắt $SC$ tại $P$, cắt $A_1 C_1$ tại $I$, cắt $C_2 E_2$ tại $J$. $I$ nằm trên hai mặt phẳng $A_1 C_1 E_1$ và $A_2 E_1 O$ nên phải nằm trên giao tuyến $E_1 O$ của hai mặt phẳng đó, suy ra $SI$ là phân giác của góc $ASC$ (do tính đối xứng của chóp đều, mặt phẳng qua $SO$ và $SE$ là mặt phẳng phân giác của góc nhị diện tương ứng và giao tuyến với mặt $(SAC)$ là phân giác góc $ASC$). Chứng minh tương tự, ta có $SJ$ là phân giác của góc $CSE$.

Áp dụng bổ đề trên, ta có:

$$\frac{1}{SA_1} + \frac{1}{SC_1} = \frac{1}{SA_2} + \frac{1}{SP}, \qquad \frac{1}{SP} + \frac{1}{SE_1} = \frac{1}{SC_2} + \frac{1}{SE_2}$$

$$\Rightarrow \frac{1}{SA_1} + \frac{1}{SC_1} + \frac{1}{SE_1} = \frac{1}{SA_2} + \frac{1}{SC_2} + \frac{1}{SE_2} = \frac{3\cos\alpha}{SO}.$$

Bằng cách tương tự ta tính được

$$\frac{1}{SB_1} + \frac{1}{SD_1} + \frac{1}{SF_1} = \frac{3\cos\alpha}{SO}.$$

Từ đó suy ra điều phải chứng minh.

Bạn *Nguyễn Hoành Cường (Qui Nhơn)* có lời giải tốt.

*P. Q. G.*

## Bài 10/123

*Giải phương trình*

$$\sqrt{x - 1 + \sqrt[3]{(x^2 - 1)(x - 1)}} + \sqrt{x + 1 + \sqrt[3]{(x^2 - 1)(x + 1)}} = \sqrt{2x^3}.$$

**Lời giải.** Điều kiện nghiệm phương trình phải thỏa mãn: $x \ge 0$. Ta biến đổi vế trái của phương trình; để cho gọn, ta đặt $x - 1 = a,\ x + 1 = b$, vế trái bằng:

$$\begin{aligned}
\sqrt{a + \sqrt[3]{a^2 b}} + \sqrt{b + \sqrt[3]{ab^2}} &= \sqrt{a + \sqrt[3]{a^2 b} + b + \sqrt[3]{ab^2} + 2\sqrt{(a + \sqrt[3]{a^2 b})(b + \sqrt[3]{ab^2})}} \\
&= \sqrt{a + \sqrt[3]{a^2 b} + b + \sqrt[3]{ab^2} + 2\sqrt{ab + a\sqrt[3]{ab^2} + b\sqrt[3]{a^2 b} + ab}} \\
&= \sqrt{a + \sqrt[3]{a^2 b} + b + \sqrt[3]{ab^2} + 2(\sqrt[3]{a^2 b} + \sqrt[3]{ab^2})} \\
&= \sqrt{(\sqrt[3]{a} + \sqrt[3]{b})^3}.
\end{aligned}$$

Trở lại biến $x$, ta phải giải phương trình:

$$\sqrt{(\sqrt[3]{x - 1} + \sqrt[3]{x + 1})^3} = \sqrt{2x^3} \tag{*}$$

$$\Leftrightarrow (\sqrt[3]{x - 1} + \sqrt[3]{x + 1})^3 = 2x^3$$

$$\Leftrightarrow 2x + 3\sqrt[3]{(x - 1)(x + 1)}\,(\sqrt[3]{x - 1} + \sqrt[3]{x + 1}) = 2x^3.$$

Nhưng do $(*)$: $\sqrt[3]{x - 1} + \sqrt[3]{x + 1} = \sqrt[3]{2}\cdot x$; phương trình trở thành:

$$2x + 3\sqrt[3]{x^2 - 1}\,\sqrt[3]{2}\, x = 2x^3$$

$$\Leftrightarrow x\left[3\sqrt[3]{2}\,\sqrt[3]{x^2 - 1} - 2(x^2 - 1)\right] = 0$$

$$\Leftrightarrow x\sqrt[3]{x^2 - 1}\left[3\sqrt[3]{2} - 2\sqrt[3]{(x^2 - 1)^2}\right] = 0.$$

Ta có:

1. $x = 0$;
2. $\sqrt[3]{x^2 - 1} = 0 \Leftrightarrow x = 1$ (loại nghiệm $x = -1$);
3. $3\sqrt[3]{2} - 2\sqrt[3]{(x^2 - 1)^2} = 0 \Leftrightarrow 8(x^2 - 1)^2 = 27 \cdot 2 \Leftrightarrow x^2 - 1 = \dfrac{\sqrt{27}}{2} \Leftrightarrow x^2 = \dfrac{2 + \sqrt{27}}{2} \Rightarrow x = \sqrt{\dfrac{2 + 3\sqrt{3}}{2}}$ (loại nghiệm âm).

Vậy phương trình có $3$ nghiệm:

$$x_1 = 0, \qquad x_2 = 1, \qquad x_3 = \sqrt{\frac{2 + 3\sqrt{3}}{2}}.$$

*P. Q. G.*
