---
layout: thtt_article
title: "Đa thức hệ số nguyên"
slug: "08-da-thuc-he-so-nguyen"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Anh Dũng (Thanh Hóa)"
issue: 268
month: "10"
year: 1999
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/268/08-da-thuc-he-so-nguyen/
---

Hệ số, giá trị và nghiệm số của đa thức là những vấn đề chứa nhiều nội dung phong phú, hấp dẫn. Đa thức hệ số nguyên kết hợp được các tính chất chung của đa thức và cái riêng của tập hợp số nguyên nên các bài toán loại này có nhiều nét độc đáo.

## I. Một số tính chất của đa thức hệ số nguyên

Xét đa thức có mọi hệ số nguyên:
$$P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n \quad \text{với } a_0 \ne 0$$
là hệ số đầu của nó.

1. Nếu $P(x)$ có nghiệm hữu tỉ $x = p/q$ mà $(p, q) = 1$ thì $p$ là ước của $a_n$ và $q$ là ước của $a_0$. Đặc biệt nếu $a_0 = \pm 1$ thì nghiệm hữu tỉ đó là nguyên.
2. Nếu $P(x)$ có nghiệm nguyên $x = a$ thì $P(x) = (x - a) \cdot Q(x)$ với $Q(x)$ có hệ số nguyên.
3. Nếu các số $a, b$ nguyên và $a > b$ thì $P(a) - P(b)$ chia hết cho $a - b$.
4. Nếu $a, b, c$ là các số nguyên (hoặc hữu tỉ), $\sqrt{c}$ là số vô tỉ thì $P(a \pm b\sqrt{c})$ có dạng $P(a + b\sqrt{c}) = k + m\sqrt{c}$ và $P(a - b\sqrt{c}) = k - m\sqrt{c}$, trong đó $k, m$ là các số nguyên (hoặc hữu tỉ). Đặc biệt nếu $P(x)$ có nghiệm $x = a + b\sqrt{c}$ thì nó cũng có cả nghiệm $x = a - b\sqrt{c}$.

**Hướng dẫn chứng minh các tính chất:**
- *(2)* Do $P(x) = (x - a)Q(x) + r$ và $P(a) = 0$.
- *(3)* Áp dụng $a^n - b^n$ chia hết cho $a - b$ với mọi $n \in \mathbb{N}$.
- *(4)* Chứng minh qui nạp: nếu $(a + b\sqrt{c})^n = d + e\sqrt{c}$ thì $(a - b\sqrt{c})^n = d - e\sqrt{c}$ trong đó $a, b, d, e$ là các số nguyên (hoặc hữu tỉ), $n \in \mathbb{N}^*$. Sau đó thay vào $P(x)$.

## II. Các bài toán

Ta hãy vận dụng các tính chất trên để giải một số bài toán về đa thức hệ số nguyên.

### Bài toán 1

Cho đa thức hệ số nguyên $P(x)$, chứng minh rằng không tồn tại 3 số nguyên phân biệt $a, b, c$ sao cho: $P(a) = b$, $P(b) = c$, $P(c) = a$.

**Giải.** Giả sử có các số nguyên phân biệt $a, b, c$ sao cho $P(a) = b, P(b) = c, P(c) = a$ thì $P(a) - P(b) = b - c$ chia hết cho $|a - b| \implies |b - c| \ge |a - b|$. Tương tự có $|a - b| \ge |c - a|$, $|c - a| \ge |b - c|$.

Từ đó có $|a - b| = |b - c| = |c - a|$ nhưng $|a - b| = |a - c + c - b| \le |a - c| + |c - b| \implies$ mâu thuẫn *(vì hai trong ba hiệu cùng dấu nên độ dài hiệu thứ ba gấp đôi, không thể bằng nhau)*.

### Bài toán 2

Tìm đa thức hệ số nguyên bậc nhỏ nhất có nghiệm là $1 + \sqrt{2} + \sqrt{3}$. Hãy chỉ ra các nghiệm còn lại của đa thức đó.

**Giải.** Từ $x = 1 + \sqrt{2} + \sqrt{3}$ ta có $x - 1 - \sqrt{2} = \sqrt{3}$. Bình phương 2 vế được $(x - 1)^2 - 2\sqrt{2}(x - 1) + 2 = 3$ hay $x^2 - 2x = 2\sqrt{2}(x - 1)$. Lại bình phương 2 vế:
$$x^4 - 4x^3 + 4x^2 = 8(x^2 - 2x + 1) \implies x^4 - 4x^3 - 4x^2 + 16x - 8 = 0.$$
Hiển nhiên đa thức hệ số nguyên
$$P(x) = x^4 - 4x^3 - 4x^2 + 16x - 8$$
có nghiệm là $1 + \sqrt{2} + \sqrt{3}$.

Dễ thấy rằng nếu $n$ là số tự nhiên bất kì ta có $(1 + \sqrt{2} + \sqrt{3})^n = a + b\sqrt{2} + c\sqrt{3} + d\sqrt{6}$ với $a, b, c, d$ nguyên. Khi đó ta cũng có:
$$(1 - \sqrt{2} + \sqrt{3})^n = a - b\sqrt{2} + c\sqrt{3} - d\sqrt{6},$$
$$(1 + \sqrt{2} - \sqrt{3})^n = a + b\sqrt{2} - c\sqrt{3} - d\sqrt{6}$$
và
$$(1 - \sqrt{2} - \sqrt{3})^n = a - b\sqrt{2} - c\sqrt{3} + d\sqrt{6}.$$

Từ đó vì $P(1 + \sqrt{2} + \sqrt{3}) = 0$ nên $P(1 - \sqrt{2} + \sqrt{3}) = 0$, $P(1 + \sqrt{2} - \sqrt{3}) = 0$ và $P(1 - \sqrt{2} - \sqrt{3}) = 0$ nghĩa là $P(x)$ có 4 nghiệm. Vì mọi đa thức hệ số nguyên có nghiệm $1 + \sqrt{2} + \sqrt{3}$ thì nó có cả 3 nghiệm nữa là $1 - \sqrt{2} + \sqrt{3}$, $1 + \sqrt{2} - \sqrt{3}$ và $1 - \sqrt{2} - \sqrt{3}$ nên bậc thấp nhất của nó là 4. Vậy $P(x)$ là đa thức phải tìm.

### Bài toán 3

Chứng minh rằng nếu $a_1, a_2, \dots, a_n$ là các số nguyên phân biệt thì đa thức $P(x) = (x - a_1)(x - a_2)\dots(x - a_n) - 1$ không thể phân tích được thành tích của hai đa thức hệ số nguyên.

**Giải.** Hiển nhiên hệ số đầu của $P(x)$ bằng $1$. Giả sử phân tích được $P(x) = h(x)\cdot g(x)$ trong đó $h(x), g(x)$ là các đa thức hệ số nguyên có bậc nhỏ hơn $n$. Ta có $P(a_i) = h(a_i)\cdot g(a_i) = -1$ với $i = 1, 2, \dots, n$.

Vì $h(a_i), g(a_i)$ là các số nguyên nên điều đó chỉ có thể xảy ra khi trong hai số $h(a_i)$ và $g(a_i)$ có một số bằng $1$ và số kia bằng $-1$, lúc đó $h(a_i) + g(a_i) = 0$. Như vậy đa thức $h(x) + g(x)$ có bậc nhỏ hơn $n$ lại có $n$ nghiệm là $a_1, a_2, \dots, a_n$ nên nó phải đồng nhất bằng $0$ hay $h(x) = -g(x)$. Từ đó $P(x) = -[g(x)]^2$, nghĩa là hệ số đầu của $P(x)$ là số âm, mâu thuẫn. Đpcm.

Để xét giá trị của biểu thức nào đó là số nguyên hay số hữu tỉ, có thể biểu diễn nó qua các đa thức hệ số nguyên.

### Bài toán 4

Chứng minh rằng với $a$ là số hữu tỉ nếu $\cos(a\pi)$ là số hữu tỉ thì nó chỉ có thể nhận một trong các giá trị sau: $0, \pm 1/2, \pm 1$.

**Giải.** Trước hết ta nhận xét rằng nếu đặt $x = 2\cos t$ thì với mỗi số tự nhiên $n$ ta có $2\cos nt = P_n(x)$ là một đa thức bậc $n$ của $x$ có hệ số đầu bằng $1$.

Thật vậy, ta có $P_0(x) = 2$, $P_1(x) = x$, $P_2(x) = 2\cos 2t = 4\cos^2 t - 2 = x^2 - 2$. Nhờ công thức $2\cos nt = -2\cos(n - 2)t + (2\cos t)\cdot 2\cos(n - 1)t = -P_{n-2}(x) + xP_{n-1}(x)$, theo nguyên lí quy nạp ta có $P_n(x)$ là đa thức bậc $n$ có hệ số đầu bằng $1$ với mọi số tự nhiên $n$.

Trở lại bài toán. Giả sử $a = m/n$ là số hữu tỉ trong đó $m, n \in \mathbb{N}$ *(hoặc $m \in \mathbb{Z}$)*, $n > 0$ và $(m, n) = 1$, ta có $\cos(m\pi) = \pm 1$. Theo nhận xét trên $2\cos nt = P_n(2\cos t) \implies 2\cos(m\pi) = P_n(2\cos a\pi)$, trong đó $P_n(x)$ là đa thức bậc $n$ có hệ số đầu bằng $1$ nên $x_0 = 2\cos(a\pi)$ là nghiệm của đa thức hệ số nguyên $P_n(x) - 2\cos(m\pi)$. Vì $|2\cos(a\pi)| \le 2$ nên từ giả thiết $2\cos(a\pi)$ là số hữu tỉ thì nó phải là số nguyên, theo tính chất (1) $\implies \cos(a\pi)$ chỉ có thể nhận một trong các giá trị sau $0, \pm 1/2, \pm 1$. Đpcm.

### Bài toán 5

Giả sử $x, y$ là các số thực khác nhau sao cho biểu thức $\dfrac{x^n - y^n}{x - y}$ là số nguyên khi $n$ lấy giá trị 4 số tự nhiên liên tiếp nào đó. Chứng minh rằng $\dfrac{x^n - y^n}{x - y}$ nhận giá trị nguyên với mọi số tự nhiên $n$.

**Giải.** Giả sử $t_n = \dfrac{x^n - y^n}{x - y}$. Dễ dàng thấy rằng $t_0 = 0$, $t_1 = 1$ và $t_{n+2} - (x + y)t_{n+1} + (xy)t_n = 0$.

Đặt $b = -(x + y)$ và $c = xy$ ta được:
$$t_{n+2} + bt_{n+1} + ct_n = 0. \tag{1}$$
Ta sẽ chứng minh rằng $b, c$ là các số nguyên. Thật vậy, giả sử $t_n$ nguyên với 4 giá trị liên tiếp của $n$ là $m, m + 1, m + 2, m + 3$. Từ $c^n = (xy)^n = t_{n+1}^2 - t_n \cdot t_{n+2}$ suy ra $c^m$ và $c^{m+1}$ là các số nguyên nên $c = \dfrac{c^{m+1}}{c^m}$ là số hữu tỉ, kết hợp với $c^m$ là số nguyên ta có $c$ là số nguyên.

Bây giờ ta chứng minh $b$ là số nguyên. Thật vậy ta có $t_1 = 1$ và $t_2 = x + y = -b$ và từ $(1)$ suy ra:
$$t_{n+1} = -bt_n - ct_{n-1} \tag{2}$$
nên theo quy nạp ta dễ dàng có $t_{n+1} = P_n(b)$ trong đó $P_n(x)$ là một đa thức hệ số nguyên bậc $n$ có hệ số đầu bằng $\pm 1$ với mọi $n$. Mặt khác dễ kiểm tra rằng:
$$b = \frac{t_m t_{m+3} - t_{m+1} t_{m+2}}{c^m}$$
nên $b$ là số hữu tỉ. Như vậy $b$ là nghiệm hữu tỉ của đa thức $P_m(x) - t_{m+1}$. Vì theo giả thiết $t_{m+1}$ là số nguyên và $P_m(x)$ là đa thức hệ số nguyên với hệ số đầu bằng $\pm 1$ nên theo tính chất (1) $b$ phải là một số nguyên.

Bây giờ từ $(2)$ theo nguyên lí quy nạp ta có ngay $t_n$ là số nguyên với mọi số tự nhiên $n$. Đpcm.

Việc sử dụng tính chất của đa thức hệ số nguyên để chứng minh rằng nếu $2\cos(a\pi)$ là số hữu tỉ thì nó là số nguyên (BT4) và chứng minh $b, c$ nguyên (BT5) thật độc đáo và thú vị.

Bạn đọc sẽ tìm thấy nhiều điều lí thú tương tự khi giải các bài tập sau. Hi vọng rằng các bạn sẽ tìm ra nhiều điều bổ ích nữa của các đa thức hệ số nguyên.

## III. Các bài tập

1. Chứng minh rằng nếu đa thức hệ số nguyên $P(x)$ nhận giá trị lẻ khi $x = a$ và $x = b$ với $a, b$ là 2 số nguyên khác tính chẵn lẻ thì $P(x)$ không có nghiệm nguyên.
2. Giả sử $P(x)$ là đa thức bậc 4 hệ số nguyên. Biết rằng $P(x)$ chia hết cho 7 với mọi $x$ nguyên, chứng minh rằng tất cả các hệ số của đa thức đều chia hết cho 7.
3. Giả sử $P(x)$ là đa thức hệ số nguyên, biết rằng $P(x)$ không chia hết cho 3 với 3 giá trị nguyên liên tiếp nào đó của $x$. Chứng minh rằng $P(x)$ không có nghiệm nguyên.
4. Giả sử $P(x)$ là đa thức hệ số nguyên, chứng minh rằng nếu có 4 giá trị nguyên phân biệt $a, b, c, d$ sao cho $P(a) = P(b) = P(c) = P(d) = 1$ thì phương trình $P(x) = 1998$ không có nghiệm nguyên.
5. Giả sử $P(x)$ là đa thức có hệ số nguyên không âm. Chứng minh rằng nếu với mọi số tự nhiên $n$ ta có $[P(n)]^{1/k}$ là các số nguyên thì tồn tại một đa thức hệ số nguyên $Q(x)$ sao cho $P(x) = [Q(x)]^{1/k}$ *(thực tế là $[Q(x)]^k$)* trong đó $k$ là một số tự nhiên cho trước.
6. Đa thức $P(x)$ gọi là *"tốt"* nếu mỗi hệ số của nó bằng một trong các giá trị $0, 1, 2, 3$. Đối với một số tự nhiên $n$ đã cho hãy tìm số các đa thức tốt thỏa mãn điều kiện $P(2) = n$.
7. Chứng minh rằng nếu $a$ là một số nguyên không chia hết cho 5 thì đa thức $P(x) = x^5 - x + a$ không thể phân tích được thành tích của 2 đa thức hệ số nguyên.
8. Giả sử $a_1, a_2, \dots, a_n$ là các số nguyên phân biệt, chứng minh rằng đa thức $P(x) = (x - a_1)^2(x - a_2)^2\dots(x - a_n)^2 + 1$ không thể phân tích được thành tích hai đa thức hệ số nguyên.
9. Tìm đa thức hệ số nguyên với bậc nhỏ nhất có nghiệm là $\sqrt{2} + \sqrt[3]{3}$. Chứng minh rằng không thể phân tích đa thức thu được thành tích của 2 đa thức hệ số nguyên.

*Ghi chú:* Khi nói phân tích một đa thức thành tích của 2 đa thức nào đó thì các đa thức nhân tử này có bậc khác $0$.
