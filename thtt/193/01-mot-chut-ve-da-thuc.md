---
layout: thtt_article
title: "Một chút về đa thức"
slug: "01-mot-chut-ve-da-thuc"
section: "Dành cho các bạn PTCS"
author: "Nguyễn Đức Tấn"
issue: 193
month: "7"
year: 1993
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/193/01-mot-chut-ve-da-thuc/
---

Nếu biết vận dụng khéo léo những tính chất của đa thức được học ở PTCS chúng ta sẽ tìm được lời giải đẹp của một số bài toán và hơn nữa chúng ta còn có thể giải được một số bài toán khó thường gặp trong các kỳ thi chọn học sinh giỏi toán.

Xin trao đổi cùng bạn đọc «Một chút về đa thức».

Nhắc lại một số tính chất đã học:

Giả sử $f(x)$ và $g(x)$ là hai đa thức biến $x$.

1. $f(a) = 0, a \in \mathbb{Q} \Rightarrow f(x)$ có nghiệm $x = a$.
2. Dư khi $f(x)$ chia cho $x - a$ là $f(a)$ (định lí Bezout).
3. $f(x) \vdots g(x)$, $\text{bậc } f(x) < \text{bậc } g(x) \Rightarrow f(x) \equiv 0$.
4. $f(x) \equiv g(x) \Leftrightarrow$ các hệ số tương ứng bằng nhau.
5. Số nghiệm của một đa thức bậc $n$ không quá $n$ ($n \in \mathbb{Z}^+$).

## Một số bài toán áp dụng

### Bài 1

Phân tích thành nhân tử $P = (x + y + z)^3 - x^3 - y^3 - z^3$.

**Giải:** Xem $P$ là một đa thức biến $x$. Khi $x = -y$ thì $P = 0 \Rightarrow P \vdots (x + y)$. Trong $P$ vai trò $x, y, z$ như nhau nên cũng có $P \vdots (x + z)$, $P \vdots (y + z)$. Như vậy

$$P = (x + y)(x + z)(y + z)Q.$$

Mà $P$ là đa thức bậc $2$ đối với $x, y$ và $z$ (tổng bậc bằng $3$) nên $Q$ là hằng số. Với $x = 0, y = z = 1$ ta có $Q = 3$. Vậy

$$P = 3(x + y)(x + z)(y + z).$$

### Bài 2

Tìm tất cả các đa thức $P(x)$ thỏa mãn

$$xP(x - 1) \equiv (x - 26)P(x).$$

*(Vô địch Toán Matxcơva 1963)*

**Giải:** Dễ thấy $P(0) = 0 \Rightarrow P(1) = 0 \Rightarrow P(2) = 0 \Rightarrow \dots \Rightarrow P(25) = 0$.

Vậy $P(x) = x(x - 1)\dots(x - 25)Q(x)$.

Suy ra $P(x - 1) = (x - 1)(x - 2)\dots(x - 26)Q(x - 1)$.

Thay vào $xP(x - 1) = (x - 26)P(x)$ ta được:

$$Q(x - 1) = Q(x) \Rightarrow Q(x) = a \text{ (hằng số)}.$$

Vậy $P(x) = ax(x - 1)\dots(x - 25)$.

*(Chú thích biên tập: Bản in gốc ở dòng kết luận có lỗi in thừa nhân tử $(x - 26)$; theo đúng phép thế ngay phía trên thì $P(x) = ax(x - 1)\dots(x - 25)$.)*

### Bài 3

Cho hai đa thức với hệ số nguyên $f_1(x), f_2(x)$ thỏa mãn $f(x) = f_1(x^3) + xf_2(x^3) \vdots (x^2 + x + 1)$. Chứng minh rằng $\text{USCLN}(f_1(1984), f_2(1984)) \ge 1983$.

*(Toán học và Tuổi trẻ, Bài 2/134)*

**Giải:** Ta viết

$$f(x) = [f_1(x^3) - f_1(1)] + x[f_2(x^3) - f_2(1)] + xf_2(1) + f_1(1).$$

Dễ thấy $f_1(x^3) - f_1(1) \vdots (x^3 - 1) \vdots (x^2 + x + 1)$ và $f_2(x^3) - f_2(1) \vdots (x^2 + x + 1)$.

Suy ra $xf_2(1) + f_1(1) \vdots (x^2 + x + 1)$. Nhờ tính chất (3) suy ra $f_1(1) = f_2(1) = 0$.

Vậy $f_1(x) \vdots (x - 1)$ và $f_2(x) \vdots (x - 1)$, do đó $\text{USCLN}(f_1(1984), f_2(1984)) = k \cdot 1983$ ($k \in \mathbb{N}^*$, và $k = 1$ khi $f_1(x) = f_2(x) = x - 1$).

*(Chú thích biên tập: Bản in gốc in nhầm $k \cdot 1984$ thay vì $k \cdot 1983$ do $x - 1 = 1984 - 1 = 1983$.)*

### Bài 4

Cho $f(x)$ là một đa thức có hệ số nguyên và $f(0), f(1)$ là những số lẻ. Chứng minh rằng $f(x)$ không thể có nghiệm số nguyên.

**Giải:** Giả sử đa thức $f(x)$ có nghiệm số nguyên $c$ thì $f(x) \vdots (x - c)$, do đó $f(x) = (x - c)g(x)$ (trong đó $g(x)$ là đa thức có hệ số nguyên).

Ta có $f(0) = -cg(0)$ là một số lẻ $\Rightarrow c$ là số lẻ (vì $g(x)$ có hệ số nguyên nên $g(0)$ là một số nguyên).

Tương tự $f(1) = (1 - c)g(1)$ lẻ $\Rightarrow 1 - c$ là số lẻ $\Rightarrow c$ là số chẵn.

Điều này mâu thuẫn $\Rightarrow$ đpcm.

### Bài 5

Cho đa thức $f(x)$ bậc $5$ có hệ số nguyên. Biết rằng $f(x)$ nhận giá trị $1975$ với $4$ giá trị nguyên khác nhau của $x$. Chứng minh rằng với mọi $x \in \mathbb{Z}$ thì $f(x)$ không thể có số trị bằng $1992$.

**Giải:** Gọi $x_1, x_2, x_3, x_4$ là $4$ giá trị nguyên khác nhau của $x$ mà $f(x_1) = f(x_2) = f(x_3) = f(x_4) = 1975 \Rightarrow x_1, x_2, x_3, x_4$ là $4$ nghiệm khác nhau của đa thức $f(x) - 1975$. Suy ra

$$f(x) - 1975 = (x - x_1)(x - x_2)(x - x_3)(x - x_4)g(x)$$

($g(x)$ là đa thức có hệ số nguyên).

Giả sử tồn tại $a \in \mathbb{Z}$ mà $f(a) = 1992$, ta có:

$$(a - x_1)(a - x_2)(a - x_3)(a - x_4)g(a) = 17. \qquad (*)$$

Do $x_1, x_2, x_3, x_4 \in \mathbb{Z}$ khác nhau nên $a - x_1, a - x_2, a - x_3, a - x_4$ là $4$ số nguyên khác nhau và $g(a) \in \mathbb{Z}$, mà $17$ chỉ có thể phân tích thành một tích có nhiều nhất ở $3$ thừa số nguyên khác nhau $17 = 1 \cdot (-1) \cdot (-17)$, nên $(*)$ không xảy ra $\Rightarrow$ đpcm.

### Bài 6

Với $a, b, c$ là ba số khác nhau, hãy tính

$$a^k \frac{(x - b)(x - c)}{(a - b)(a - c)} + b^k \frac{(x - a)(x - c)}{(b - a)(b - c)} + c^k \frac{(x - a)(x - b)}{(c - a)(c - b)}$$

với $k = 0; 1; 2$.

**Giải:** Đặt

$$f(x) = a^k \frac{(x - b)(x - c)}{(a - b)(a - c)} + b^k \frac{(x - a)(x - c)}{(b - a)(b - c)} + c^k \frac{(x - a)(x - b)}{(c - a)(c - b)} - x^k.$$

Dễ thấy $f(a) = f(b) = f(c) = 0$.

Vậy $a, b, c$ là $3$ nghiệm khác nhau của $f(x)$, nhưng $\text{bậc } f(x) \le 2$.

Do đó $f(x) \equiv 0$. Vậy:

$$a^k \frac{(x - b)(x - c)}{(a - b)(a - c)} + b^k \frac{(x - a)(x - c)}{(b - a)(b - c)} + c^k \frac{(x - a)(x - b)}{(c - a)(c - b)} = x^k.$$

### Bài 7

Đa thức $P(x)$ bậc $n$ thỏa mãn đẳng thức $P(k) = \dfrac{k}{k + 1}$ với $k = 0; 1; 2; \dots; n$. Tìm $P(n + 1)$?

*(Vô địch Toán Mỹ 1975)*

**Giải:** Đa thức $P(x)$ thỏa mãn điều kiện trên là duy nhất. Vì nếu có đa thức khác $Q(x) \not\equiv P(x)$ cũng thỏa mãn thì bậc đa thức $P(x) - Q(x) \le n$ nhưng có số nghiệm $\ge n + 1$.

Xét đa thức

$$R(x) = x + \frac{(0 - x)(1 - x)\dots(n - x)}{(n + 1)!}.$$

Vì $R(-1) = 0$ nên $R(x) \vdots (x + 1)$, do đó $S(x) = \dfrac{R(x)}{x + 1}$ là đa thức bậc $n$ và $S(k) = \dfrac{k}{k + 1}$ với $k = 0; 1; \dots; n$, nên $S(x)$ thỏa mãn điều kiện bài toán, nghĩa là $P(x) \equiv S(x)$ và

$$P(n + 1) = \frac{R(n + 1)}{n + 2} = \frac{n + 1 + (-1)^{n + 1}}{n + 2}.$$

### Bài 8

Chứng tỏ rằng đa thức $f(x) = (x - a_1)(x - a_2)\dots(x - a_n) - 1$ ($a_1; a_2; \dots; a_n \in \mathbb{Z}$ khác nhau) không phân tích được thành nhân tử.

**Giải:** Giả sử $f(x) = g(x)h(x)$ với $g(x), h(x)$ có hệ số nguyên. Ta có $f(a_i) = -1$ ($i = \overline{1, n}$), nên hoặc $g(a_i) = 1, h(a_i) = -1$ hoặc $g(a_i) = -1, h(a_i) = 1$.

Do đó $g(a_i) + h(a_i) = 0$ ($i = \overline{1, n}$).

Đa thức $g(x) + h(x)$ có $n$ nghiệm khác nhau nhưng bậc $< n$, do đó $g(x) + h(x) \equiv 0$. Vì vậy $f(x) = -h^2(x)$, điều này không thể được vì hệ số cao nhất của $f(x)$ là $1$ là số dương.

---

## Một số bài toán thêm để các bạn tự luyện

1. Phân tích thành nhân tử:
   $$(x + y)^4(x - y) + (y + z)^4(y - z) + (z + x)^4(z - x).$$
2. Tìm tất cả các đa thức $P(x)$ thỏa mãn điều kiện:
   $$(x - 1992)P(x) = xP(x - 1) \quad \text{và} \quad P(1993) = 1993!$$
3. Chứng minh rằng đa thức $f(x) = (x - a_1)^2(x - a_2)^2\dots(x - a_n)^2 + 1$ (với $a_1, a_2, \dots, a_n$ là những số nguyên khác nhau) không phân tích được thành nhân tử.
4. $a$ và $b$ là hai số khác nhau. Phần dư trong phép chia đa thức $f(x)$ cho $x - a$ bằng $A$ và phần dư trong phép chia $f(x)$ cho $x - b$ bằng $B$. Tìm phần dư trong phép chia $f(x)$ cho $(x - a)(x - b)$.
