---
layout: thtt_article
title: "Đề và đáp án thi chọn học sinh giỏi quốc gia môn Toán – lớp 12 THPT năm học 2002–2003 (Bảng B)"
slug: "08-de-va-dap-an-thi-chon-hsg-quoc-gia-toan-12-2002-2003-bang-b"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 319
month: "01"
year: 2004
magazine_pages: "8–10, tiếp tr. 24"
pages: "8–10, tiếp tr. 24"
lang: vi
permalink: /thtt/319/08-de-va-dap-an-thi-chon-hsg-quoc-gia-toan-12-2002-2003-bang-b/
---

## I. ĐỀ THI

### Ngày thi thứ nhất (12/3/2003)

**Bài 1.** Cho hàm số $f$ xác định trên tập hợp số thực $\mathbb{R}$, lấy giá trị trên $\mathbb{R}$ và thỏa mãn điều kiện
$$f(\cot x) = \sin 2x + \cos 2x$$
với mọi $x$ thuộc khoảng $(0; \pi)$. Hãy tìm giá trị nhỏ nhất và giá trị lớn nhất của hàm số $g(x) = f(\sin^2 x)\cdot f(\cos^2 x)$ trên $\mathbb{R}$.

**Bài 2.** Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$. Trên đường thẳng $AC$ lấy các điểm $M, N$ sao cho $\overrightarrow{MN} = \overrightarrow{AC}$. Gọi $D$ là hình chiếu vuông góc của $M$ trên đường thẳng $BC$, $E$ là hình chiếu vuông góc của $N$ trên đường thẳng $AB$.
1. Chứng minh rằng trực tâm $H$ của tam giác $ABC$ nằm trên đường tròn tâm $O'$ ngoại tiếp tam giác $BED$.
2. Chứng minh rằng trung điểm của đoạn thẳng $AN$ đối xứng với $B$ qua trung điểm của đoạn thẳng $OO'$.

**Bài 3.** Xét số nguyên $n > 1$. Người ta muốn tô tất cả các số tự nhiên bởi hai màu xanh, đỏ sao cho các điều kiện sau được đồng thời thỏa mãn:
- i) Mỗi số được tô bởi một màu, và mỗi màu đều được dùng để tô vô số số;
- ii) Tổng của $n$ số đôi một khác nhau cùng màu là số có cùng màu đó.

Hỏi có thể thực hiện được phép tô màu nói trên hay không, nếu:
1. $n = 2002$?
2. $n = 2003$?

### Ngày thi thứ hai (13/3/2003)

**Bài 4.** Hỏi có tồn tại hay không các số nguyên $x, y, u, v, t$ thỏa mãn điều kiện sau:
$$x^2 + y^2 = (x + 1)^2 + u^2 = (x + 2)^2 + v^2 = (x + 3)^2 + t^2.$$

**Bài 5.** Hãy tìm tất cả các đa thức $P(x)$ với hệ số thực, thỏa mãn hệ thức
$$(x^3 + 3x^2 + 3x + 2)P(x - 1) = (x^3 - 3x^2 + 3x - 2)P(x)$$
với mọi số thực $x$.

**Bài 6.** Cho số thực $\alpha \ne 0$, và cho dãy số thực $\{x_n\}$, $n = 1, 2, 3, \dots$, xác định bởi:
$$x_1 = 0 \quad \text{và} \quad x_{n+1}(x_n + \alpha) = \alpha + 1 \quad \text{với mọi } n = 1, 2, 3, \dots$$
1. Hãy tìm số hạng tổng quát của dãy $\{x_n\}$.
2. Chứng minh rằng dãy $\{x_n\}$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn đó.

## II. ĐÁP ÁN

### Bài 1

Ta có:
$$f(\cot x) = \sin 2x + \cos 2x \quad \forall x \in (0; \pi)$$
$$\iff f(\cot x) = \frac{2\cot x}{\cot^2 x + 1} + \frac{\cot^2 x - 1}{\cot^2 x + 1} = \frac{\cot^2 x + 2\cot x - 1}{\cot^2 x + 1} \quad \forall x \in (0; \pi).$$

Từ đó, với lưu ý rằng với mỗi $t \in \mathbb{R}$ đều tồn tại $x \in (0; \pi)$ sao cho $\cot x = t$, ta được:
$$f(t) = \frac{t^2 + 2t - 1}{t^2 + 1} \quad \forall t \in \mathbb{R}.$$

Dẫn tới:
$$g(x) = f(\sin^2 x)\cdot f(\cos^2 x) = \frac{\sin^4 2x + 32\sin^2 2x - 32}{\sin^4 2x - 8\sin^2 2x + 32} \quad \forall x \in \mathbb{R}. \qquad (1)$$

Đặt $u = \dfrac{1}{4}\sin^2 2x$. Dễ thấy, khi $x$ chạy qua $\mathbb{R}$ thì $u$ chạy qua $[0; 1/4]$. Vì vậy, từ $(1)$ ta được:
$$\min_{x \in \mathbb{R}} g(x) = \min_{0 \le u \le 1/4} h(u) \quad \text{và} \quad \max_{x \in \mathbb{R}} g(x) = \max_{0 \le u \le 1/4} h(u),$$
trong đó $h(u) = \dfrac{u^2 + 8u - 2}{u^2 - 2u + 2}$.

Ta có: $h'(u) = \dfrac{2(-5u^2 + 4u + 6)}{(u^2 - 2u + 2)^2}$.

Dễ dàng chứng minh được $h'(u) > 0$ $\forall u \in [0; 1/4]$. Suy ra hàm $h(u)$ đồng biến trên $[0; 1/4]$. Vì vậy, trên $[0; 1/4]$ ta có: $\min h(u) = h(0) = -1$ và $\max h(u) = h(1/4) = 1/25$.

Vậy: $\min g(x) = -1$, đạt được chẳng hạn khi $x = 0$; $\max g(x) = 1/25$, đạt được chẳng hạn khi $x = \pi/4$.

*Chú ý:* Đối với bài làm của thí sinh, yêu cầu trình bày chi tiết việc chứng minh $h'(u) > 0$ $\forall u \in [0; 1/4]$.

### Bài 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/hsg-qg-2003-bang-b-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 thi chọn HSG Quốc gia 2002–2003 Bảng B">
</figure>

**1/** Gọi $K$ là giao điểm của các đường thẳng $MD$ và $NE$. Dễ thấy, đường tròn đường kính $BK$ ngoại tiếp $\triangle BED$.

Ta có:
- $AH \parallel MK$ (vì cùng vuông góc với $BC$).
- $CH \parallel NK$ (vì cùng vuông góc với $AB$).

Suy ra: $\angle HAC = \angle KMN$ và $\angle ACH = \angle MNK$.

Từ các đẳng thức trên và giả thiết $AC = MN$ suy ra $\triangle AHC = \triangle MKN$. Do đó $d(K, AC) = d(H, AC)$. Mà $K$ và $H$ nằm cùng phía đối với đường thẳng $AC$, nên $KH \parallel AC$. Suy ra $KH \perp BH$. Do đó $H$ nằm trên đường tròn đường kính $BK$ ngoại tiếp $\triangle BED$.

**2/** Từ chứng minh của phần trên hiển nhiên có $O'$ là trung điểm của đoạn thẳng $BK$. Gọi $I$ là trung điểm của đoạn thẳng $AN$. Dễ thấy, hình chiếu vuông góc của $I$ trên $BA$ và trên $BC$ tương ứng là trung điểm của $EA$ và $DC$. Do đó, hình chiếu vuông góc của vectơ $\overrightarrow{O'I}$ trên $BA$ và trên $BC$ tương ứng bằng $\dfrac{1}{2}$ vectơ $\overrightarrow{BA}$ và $\dfrac{1}{2}$ vectơ $\overrightarrow{BC}$. Suy ra $\overrightarrow{O'I} = \overrightarrow{BO}$. Do đó, tứ giác $BO'IO$ là hình bình hành. Vì thế, các điểm $B$ và $I$ đối xứng với nhau qua trung điểm của đoạn thẳng $OO'$.

### Bài 3

**1/** Xét $n = 2002$. Ta sẽ chứng minh rằng câu trả lời cho câu hỏi của bài toán trong trường hợp này là *"không"*.

Thật vậy, giả sử, ngược lại, ta có thể tô tất cả các số tự nhiên bằng hai màu xanh, đỏ sao cho mỗi số được tô bởi một màu, mỗi màu được dùng để tô vô số số, và tổng của $2002$ số đôi một khác nhau cùng màu là số có cùng màu đó. Khi đó, do có vô số số được tô bởi màu xanh và có vô số số được tô bởi màu đỏ nên:
- Tồn tại số $a_1$ mà $a_1$ được tô bởi màu xanh và số $b_1 = a_1 + 1$ được tô bởi màu đỏ;
- Tồn tại số $b_2 > b_1$ mà $b_2$ được tô bởi màu đỏ và số $a_2 = b_2 + 1$ được tô bởi màu xanh;
- Tồn tại số $a_3 > a_2$ mà $a_3$ được tô bởi màu xanh và số $b_3 = a_3 + 1$ được tô bởi màu đỏ;
- Tồn tại số $b_4 > b_3$ mà $b_4$ được tô bởi màu đỏ và số $a_4 = b_4 + 1$ được tô bởi màu xanh;
- $\dots$
- Tồn tại số $a_{2001} > a_{2000}$ mà $a_{2001}$ được tô bởi màu xanh và số $b_{2001} = a_{2001} + 1$ được tô bởi màu đỏ;
- Tồn tại số $b_{2002} > b_{2001}$ mà $b_{2002}$ được tô bởi màu đỏ và số $a_{2002} = b_{2002} + 1$ được tô bởi màu xanh.

Tóm lại, tồn tại $2002$ số $a_1, a_2, \dots, a_{2001}, a_{2002}$ đôi một khác nhau và $2002$ số $b_1, b_2, \dots, b_{2001}, b_{2002}$ đôi một khác nhau thỏa mãn đồng thời các điều kiện sau:
- (i) $2002$ số $a_1, a_2, \dots, a_{2001}, a_{2002}$ được tô bởi màu xanh; và $2002$ số $b_1, b_2, \dots, b_{2001}, b_{2002}$ được tô bởi màu đỏ.
- (ii) $b_{2k-1} = a_{2k-1} + 1$ và $b_{2k} = a_{2k} - 1$ với mọi $k = 1, 2, \dots, 1001$.

Từ điều kiện (i) suy ra số $a = a_1 + a_2 + \dots + a_{2001} + a_{2002}$ được tô bởi màu xanh, và số $b = b_1 + b_2 + \dots + b_{2001} + b_{2002}$ được tô bởi màu đỏ.

Từ điều kiện (ii) dễ dàng suy ra $a = b$. Do đó $a$ và $b$ phải được tô cùng màu, mâu thuẫn với điều vừa nhận được ở trên. Từ đó suy ra điều cần chứng minh.

**2/** Với $n = 2003$, xét cách tô màu sau: Tô tất cả các số chẵn bởi màu xanh và tô tất cả các số lẻ bởi màu đỏ. Dễ thấy, cách tô màu vừa nêu thỏa mãn tất cả các yêu cầu của bài toán. Vậy, trong trường hợp này câu trả lời cho câu hỏi của bài ra là *"có"*.

### Bài 4

Dễ thấy, với $a$ là một số nguyên tùy ý, ta có:
$$a^2 \equiv \begin{cases} 1 \pmod 8 & \text{nếu } a \equiv \pm 1 \pmod 4, \\ 0 \pmod 8 & \text{nếu } a \equiv 0 \pmod 4, \\ 4 \pmod 8 & \text{nếu } a \equiv 2 \pmod 4. \end{cases}$$

Suy ra, với $a, b$ là hai số nguyên tùy ý, ta có:
$$a^2 + b^2 \equiv \begin{cases} 2; 1; 5 \pmod 8 & \text{nếu } a \equiv \pm 1 \pmod 4, \\ 1; 0; 4 \pmod 8 & \text{nếu } a \equiv 0 \pmod 4, \\ 5; 4; 0 \pmod 8 & \text{nếu } a \equiv 2 \pmod 4. \end{cases}$$

Giả sử tồn tại các số nguyên $x, y, u, v, t$ thỏa mãn các hệ thức của đề bài. Khi đó, do $x, x + 1, x + 2, x + 3$ lập thành một hệ thặng dư đầy đủ modulo $4$ nên, theo trên, phải tồn tại số nguyên $m$ sao cho
$$m \in \{2; 1; 5\} \cap \{1; 0; 4\} \cap \{5; 4; 0\} = \varnothing.$$
Điều vô lý vừa nhận được cho thấy giả sử nêu trên là sai, nghĩa là *không tồn tại* các số nguyên $x, y, u, v, t$ thỏa mãn các hệ thức của đề bài.

### Bài 5

Ta có:
$$(x^3 + 3x^2 + 3x + 2)P(x - 1) = (x^3 - 3x^2 + 3x - 2)P(x) \quad \forall x \in \mathbb{R} \qquad (2)$$
$$\iff (x + 2)(x^2 + x + 1)P(x - 1) = (x - 2)(x^2 - x + 1)P(x) \quad \forall x \in \mathbb{R}. \qquad (3)$$

- Thay $x = -2$ vào $(3)$ ta được $0 = -28P(-2) \Rightarrow P(-2) = 0$.
- Thay $x = 2$ vào $(3)$ ta được $28P(1) = 0 \Rightarrow P(1) = 0$.

Từ đó:
- Thay $x = -1$ vào $(2)$ ta được $0 = -9P(-1) \Rightarrow P(-1) = 0$.
- Thay $x = 1$ vào $(2)$ ta được $9P(0) = 0 \Rightarrow P(0) = 0$.

Từ các kết quả trên suy ra
$$P(x) = (x - 1)x(x + 1)(x + 2)Q(x) \quad \forall x \in \mathbb{R} \qquad (4)$$
trong đó $Q(x)$ là một đa thức với hệ số thực của biến $x$. Dẫn tới:
$$P(x - 1) = (x - 2)(x - 1)x(x + 1)Q(x - 1) \quad \forall x \in \mathbb{R}. \qquad (5)$$

Từ $(3), (4)$ và $(5)$ ta được:
$$(x - 2)(x - 1)x(x + 1)(x + 2)(x^2 + x + 1)Q(x - 1) = (x - 2)(x - 1)x(x + 1)(x + 2)(x^2 - x + 1)Q(x) \quad \forall x \in \mathbb{R}.$$

Suy ra: $(x^2 + x + 1)Q(x - 1) = (x^2 - x + 1)Q(x)$ $\forall x \ne 0; \pm 1; \pm 2$.

Do mỗi vế của đẳng thức trên là một đa thức của biến $x$ nên
$$(x^2 + x + 1)Q(x - 1) = (x^2 - x + 1)Q(x) \quad \forall x \in \mathbb{R}. \qquad (6)$$

Từ đó, do $(x^2 + x + 1, x^2 - x + 1) = 1$, suy ra:
$$Q(x) = (x^2 + x + 1)R(x) \quad \forall x \in \mathbb{R} \qquad (7)$$
trong đó $R(x)$ là một đa thức với hệ số thực của $x$. Dẫn tới:
$$Q(x - 1) = (x^2 - x + 1)R(x - 1) \quad \forall x \in \mathbb{R}. \qquad (8)$$

Từ $(6), (7)$ và $(8)$ ta được:
$$(x^2 + x + 1)(x^2 - x + 1)R(x - 1) = (x^2 - x + 1)(x^2 + x + 1)R(x) \quad \forall x \in \mathbb{R}.$$

Từ đó, do $(x^2 - x + 1)(x^2 + x + 1) \ne 0$ $\forall x \in \mathbb{R}$, ta được $R(x - 1) = R(x)$ $\forall x \in \mathbb{R}$. Suy ra $R(x)$ là đa thức hằng. Từ đây và $(7), (4)$ ta được:
$$P(x) = c(x - 1)x(x + 1)(x + 2)(x^2 + x + 1) \quad \forall x \in \mathbb{R},$$
trong đó $c$ là một hằng số thực tùy ý.

Phép thử trực tiếp cho thấy các đa thức $P(x)$ vừa tìm được ở trên thỏa mãn hệ thức của đề bài, và do đó chúng là tất cả các đa thức cần tìm.

### Bài 6

**1/**
- Với $\alpha = -1$, dễ thấy $x_n = 0$ $\forall n = 1, 2, 3, \dots$
- Xét $\alpha \ne -1$. Khi đó $x_n \ne -\alpha$ $\forall n = 1, 2, 3, \dots$ Vì vậy, có thể viết lại hệ thức xác định dãy $\{x_n\}$ dưới dạng tương đương sau:
$$x_{n+1} = \frac{\alpha + 1}{x_n + \alpha} \quad \forall n = 1, 2, 3, \dots \qquad (9)$$

Vì $x_1 = 0$ nên từ hệ thức trên ta được $x_2 = \dfrac{\alpha + 1}{\alpha}$.

Đặt $p_1 = 0, p_2 = \alpha + 1, q_1 = 1, q_2 = \alpha$; ta có $x_1 = \dfrac{p_1}{q_1}$ và $x_2 = \dfrac{p_2}{q_2}$. Giả sử $x_k$ có dạng $x_k = \dfrac{p_k}{q_k}$. Khi đó từ $(9)$ suy ra $x_{k+1}$ có dạng $x_{k+1} = \dfrac{p_{k+1}}{q_{k+1}}$, trong đó $p_{k+1} = (\alpha + 1)q_k$ và $q_{k+1} = \alpha q_k + p_k$. Vì vậy, theo nguyên lí quy nạp, $x_n$ có dạng $x_n = \dfrac{p_n}{q_n}$ $\forall n = 1, 2, 3, \dots$; trong đó $\{p_n\}$ và $\{q_n\}$ xác định bởi: $p_1 = 0$, $q_1 = 1, q_2 = \alpha$ và $p_{n+1} = (\alpha + 1)q_n$, $q_{n+1} = \alpha q_n + p_n$ $\forall n = 1, 2, 3, \dots$

Từ các hệ thức xác định $\{p_n\}$ và $\{q_n\}$ suy ra dãy $\{q_n\}$ xác định bởi:
$$q_1 = 1, q_2 = \alpha \quad \text{và} \quad q_{n+1} = \alpha q_n + (\alpha + 1)q_{n-1} \quad \forall n = 2, 3, \dots \qquad (10)$$

Từ $(10)$ ta có phương trình đặc trưng của dãy $\{q_n\}$ là: $x^2 - \alpha x - (\alpha + 1) = 0$. Phương trình trên có hai nghiệm $x_1 = -1$ và $x_2 = \alpha + 1$. Do đó:
- Nếu $\alpha = -2$ thì $q_n = (-1)^{n-1} + (-1)^{n-1}(n - 1) = (-1)^{n-1}n$ $\forall n = 1, 2, 3, \dots$
- Nếu $\alpha \ne -2$ thì $q_n = \dfrac{(-1)^{n-1} + (\alpha + 1)^n}{\alpha + 2}$ $\forall n = 1, 2, 3, \dots$

Suy ra:
- Nếu $\alpha = -2$ thì $p_1 = 0$ và $p_n = -\bigl[(-1)^{n-2} + (-1)^{n-2}(n - 2)\bigr] = (-1)^{n-1}(n - 1)$ $\forall n \ge 2$.
- Nếu $\alpha \ne -2$ thì $p_1 = 0$ và $p_n = \dfrac{(-1)^{n-2} + (\alpha + 1)^{n-1}}{\alpha + 2}(\alpha + 1)$ $\forall n \ge 2$.

Do đó:
- Nếu $\alpha = -2$ thì $x_n = \dfrac{n - 1}{n}$ $\forall n = 1, 2, 3, \dots$
- Nếu $\alpha \ne -2$ thì
$$x_n = \frac{\bigl[(-1)^{n-2} + (\alpha + 1)^{n-1}\bigr](\alpha + 1)}{(-1)^{n-1} + (\alpha + 1)^n} \quad \forall n = 1, 2, \dots$$

**2/** Dễ thấy:
- Nếu $\alpha = -1$ thì $\lim x_n = 0$.
- Nếu $\alpha = -2$ thì $\lim x_n = 1$.
- Xét $\alpha \ne -2$. Khi đó ta có:
$$x_{2k-1} = \frac{(\alpha + 1)^{2k-1} - (\alpha + 1)}{1 + (\alpha + 1)^{2k-1}} \quad \forall k = 1, 2, 3, \dots$$
$$x_{2k} = \frac{(\alpha + 1) + (\alpha + 1)^{2k}}{(\alpha + 1)^{2k} - 1} \quad \forall k = 1, 2, 3, \dots$$

Suy ra:
- Nếu $|\alpha + 1| > 1$ thì $\lim x_{2k-1} = 1$ và $\lim x_{2k} = 1$.
- Nếu $|\alpha + 1| < 1$ thì $\lim x_{2k-1} = -(\alpha + 1)$ và $\lim x_{2k} = -(\alpha + 1)$.

Vì vậy dãy $\{x_n\}$ là dãy hội tụ và:
- Nếu $|\alpha + 1| > 1$ thì $\lim x_n = 1$.
- Nếu $|\alpha + 1| < 1$ thì $\lim x_n = -(\alpha + 1)$.
