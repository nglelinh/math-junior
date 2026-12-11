---
layout: thtt_article
title: "Hướng dẫn giải bài thi học sinh giỏi toán PTTH (3-1998) — Bảng B"
slug: "10-huong-dan-giai-bai-thi-hoc-sinh-gioi-toan-ptth-3-1998"
section: "Các kì thi toán"
author: "Việt Hải"
issue: 260
month: "02"
year: 1999
magazine_pages: "17–18"
pages: "17–18"
lang: vi
permalink: /thtt/260/10-huong-dan-giai-bai-thi-hoc-sinh-gioi-toan-ptth-3-1998/
---

*(Đề bài đăng số 252)*

## Bảng B

### Bài 1
Xét dãy: $x_1 = a$,
$$x_{n+1} = \frac{x_n(x_n^2 + 3)}{3x_n^2 + 1} \qquad (1) \quad (n = 1, 2, 3, \dots)$$

a) Nếu $a = 0 \Rightarrow x_n = 0\; (\forall n) \Rightarrow \lim_{n \to \infty} x_n = 0$.

b) Nếu $a = 1 \Rightarrow x_n = 1\; (\forall n) \Rightarrow \lim_{n \to \infty} x_n = 1$.

c) Xét $\begin{cases} a > 0 \\ a \ne 1 \end{cases} \Rightarrow$ Theo $(1)$ thì $x_{n+1}$ cùng dấu với $x_n\; (\forall n) \Rightarrow x_n > 0\; (\forall n)$.

So sánh $x_{n+1}$ và $1$:
$$x_{n+1} - 1 = \frac{(x_n - 1)^3}{3x_n^2 + 1} \qquad (2)$$

Từ $(2)$ suy ra $x_{n+1} - 1$ và $x_n - 1$ cùng dấu ($\forall n$):
- Nếu $0 < a < 1 \Rightarrow x_n < 1\; (\forall n)$ $(2\text{a})$.
- Nếu $a > 1 \Rightarrow x_n > 1\; (\forall n)$ $(2\text{b})$.

So sánh $x_{n+1}$ và $x_n$:
$$x_{n+1} - x_n = \frac{2x_n(1 - x_n^2)}{3x_n^2 + 1} \qquad (3)$$

- Từ $(3)$ và từ $(2\text{a})$ suy ra $x_{n+1} > x_n\; (\forall n)$. Vậy nếu $0 < a < 1$ thì dãy $(x_n)$ là dãy đơn điệu tăng và bị chặn trên bởi $1 \Rightarrow$ dãy $(x_n)$ có giới hạn.
- Từ $(3)$ và từ $(2\text{b})$ suy ra $x_{n+1} < x_n\; (\forall n)$. Vậy nếu $a > 1$ thì dãy $(x_n)$ là dãy đơn điệu giảm và bị chặn dưới bởi $1 \Rightarrow$ dãy $(x_n)$ có giới hạn.

Giả sử $\exists \lim_{n \to \infty} x_n = b$. Qua giới hạn $(1)$ được:
$$b = \frac{b(b^2 + 3)}{3b^2 + 1} \iff 2b(b^2 - 1) = 0, \quad \text{suy ra } b = 1 \text{ (vì } b > 0\text{)}.$$
Vậy $\lim_{n \to \infty} x_n = 1$.

d) Nếu $a < 0$. Xét dãy $(y_n)$ xác định bởi $y_n = -x_n\; (\forall n)$ $(4)$ thì ta đưa về trường hợp (c). Lúc đó kết luận được dãy $(y_n)$ có giới hạn và $\lim_{n \to \infty} y_n = 1$. Từ $(4)$ kết luận được dãy $(x_n)$ có giới hạn và $\lim_{n \to \infty} x_n = -1$.

### Bài 2
a) Gọi $E$ là trung điểm $BC$. Kẻ đường thẳng $Ex \parallel PA$ thì $Ex \perp \text{mp}(PBC)$ và mọi điểm trên $Ex$ cách đều $3$ điểm $P, B, C$. Lấy điểm $O$ trên $Ex$ sao cho $\overrightarrow{EO} = \frac{1}{2}\overrightarrow{PA}$ thì $OA = OB = OC = OP \Rightarrow O$ là tâm mặt cầu $(S)$ ngoại tiếp tứ diện $ABCP$.

Trên $\text{mp}(APEO)$ lấy $F$ là giao điểm của $AE$ và $PO$. Vì $EO \parallel PA$ nên
$$\frac{PF}{FO} = \frac{AP}{OE} = 2 \Rightarrow PF = 2FO \Rightarrow \overrightarrow{PF} = \frac{2}{3}\overrightarrow{PO} \Rightarrow \text{điểm } F \text{ cố định thuộc } \text{mp}(ABC).$$

b) Đặt $PA = a,\; PB = b,\; PC = c$. Kẻ $AK \perp BC \Rightarrow PK \perp BC$ (định lí 3 đường vuông góc). Tính $S = S_{ABC} = \frac{1}{2} BC \cdot AK \Rightarrow$:
$$S^2 = \frac{1}{4} BC^2 \cdot AK^2 = \frac{1}{4}\left((PB^2 + PC^2)PA^2 + (BC \cdot PK)^2\right) = \frac{1}{4}(a^2 b^2 + a^2 c^2 + b^2 c^2)$$
trong đó $a^2 + b^2 + c^2 = a^2 + BC^2 = 4OE^2 + 4BE^2 = 4R^2$.

Áp dụng bất đẳng thức $xy + yz + zx \le \dfrac{(x + y + z)^2}{3}$ ta có:
$$4S^2 = a^2 b^2 + a^2 c^2 + b^2 c^2 \le \frac{(a^2 + b^2 + c^2)^2}{3} = \frac{16R^4}{3} \Rightarrow S^2 \le \frac{4}{3} R^4 \Rightarrow S \le \frac{2}{\sqrt{3}} R^2.$$

$S_{\max} = \dfrac{2}{\sqrt{3}} R^2$ xảy ra khi $a^2 = b^2 = c^2 = \dfrac{4R^2}{3} \Rightarrow a = b = c = \dfrac{2R}{\sqrt{3}}$ *(bản gốc in nhầm $\frac{2R}{3}$, giá trị đúng là $\frac{2R}{\sqrt{3}}$)*.

### Bài 3
a) Từ điều kiện đề bài có $a_{n+3} - a_{n+2} = 2(a_{n+2} - a_{n+1}) - (a_{n+1} - a_n)$ $(2)$.

Đặt $b_n = a_{n+1} - a_n\; (\forall n)$ thì $(2)$ trở thành:
$$b_{n+2} = 2b_{n+1} - b_n \Rightarrow b_{n+2} - b_{n+1} = b_{n+1} - b_n = \dots = b_1 - b_0 = a_2 - 2a_1 + a_0 = 2$$
$$\Rightarrow b_{n+1} = b_n + 2 \Rightarrow b_n = b_0 + 2n = 2n + b - a.$$

Từ đó:
$$a_n - a_0 = \sum_{k=0}^{n-1} (a_{k+1} - a_k) = \sum_{k=0}^{n-1} b_k = 2\sum_{k=0}^{n-1} k + n(b - a) = n(n - 1) + n(b - a).$$
Vậy $a_n = n^2 + n(b - a - 1) + a$.

b) Giả sử $a_n = n^2 + n(b - a - 1) + a = u^2$ ($\forall n \ge 1998$), $u > 0$.
$$\Rightarrow 4u^2 = 4n^2 + 4n(b - a - 1) + 4a = [2n + (b - a - 1)]^2 + 4a - (b - a - 1)^2.$$

Đặt $v = 2n + b - a - 1$ và $D = 4a - (b - a - 1)^2$, có $D = 4u^2 - v^2 = (2u - v)(2u + v)$.

Với $n$ đủ lớn thì $v = 2n + b - a - 1 > 0$. Nếu $D \ne 0 \Rightarrow 2u - v \ne 0$ và $|D| = |(2u - v)(2u + v)| \ge |2u + v| \ge 2u + v \ge v = 2n + b - a - 1$. Vì $D$ là hằng số thì điều này không thể xảy ra khi $n$ đủ lớn. Vậy $D = 0 \Rightarrow 4a = (b - a - 1)^2$. Đặt $b - a - 1 = 2t$ thì $a = t^2$ và $b = a + 1 + 2t = t^2 + 2t + 1 = (t + 1)^2$.

Đảo lại, nếu $a = t^2$ và $b = (t + 1)^2$ thì $a_n = n^2 + n(b - a - 1) + a = n^2 + 2tn + t^2 = (n + t)^2$.

**Kết luận:** $a_n = u^2 \iff a = t^2$ và $b = (t + 1)^2$.

### Bài 4
Đẳng thức đề bài tương đương với:
$$\frac{1998}{x_1 + 1998} + \frac{1998}{x_2 + 1998} + \dots + \frac{1998}{x_n + 1998} = 1 \qquad (1)$$

Đặt $y_i = \dfrac{x_i}{1998}$ ($i = 1, 2, \dots, n$) thì $(1)$ trở thành:
$$\frac{1}{1 + y_1} + \frac{1}{1 + y_2} + \dots + \frac{1}{1 + y_n} = 1 \qquad (2)$$

Chú ý: $x_i > 0$ và $y_i > 0\; (\forall i)$.

Cần chứng minh: $\sqrt[n]{x_1 x_2 \dots x_n} \ge 1998(n - 1) \iff x_1 x_2 \dots x_n \ge 1998^n (n - 1)^n$ hay $y_1 y_2 \dots y_n \ge (n - 1)^n$ $(3)$.

Bài toán trở thành: cho $n$ số thực dương $y_1, y_2, \dots, y_n$ thỏa mãn $(2)$, hãy chứng minh $(3)$.

Đặt $a_i = \dfrac{1}{1 + y_i}$ ($i = 1, 2, \dots, n$) $(4)$ thì $(2)$ trở thành $\sum_{i=1}^n a_i = 1$ với $0 < a_i < 1\; (\forall i)$. Đặt $A = \prod_{i=1}^n a_i$.

Từ $(4)$ có $y_i = \dfrac{1 - a_i}{a_i}$ mà $1 - a_i = \sum_{\substack{j=1 \\ j \ne i}}^n a_j \ge (n - 1)\sqrt[n-1]{\prod_{\substack{j=1 \\ j \ne i}}^n a_j} = (n - 1)\left(\dfrac{A}{a_i}\right)^{\frac{1}{n-1}}$ (Bất đẳng thức Côsi).

Từ đó:
$$\prod_{i=1}^n y_i = \prod_{i=1}^n \frac{1 - a_i}{a_i} = \frac{1}{\prod_{i=1}^n a_i} \prod_{i=1}^n (1 - a_i) \ge \frac{1}{A} \prod_{i=1}^n (n - 1)\left(\frac{A}{a_i}\right)^{\frac{1}{n-1}} = \frac{1}{A}(n - 1)^n \frac{A^{\frac{n}{n-1}}}{\prod_{i=1}^n a_i^{\frac{1}{n-1}}} = (n - 1)^n \frac{A^{\frac{1}{n-1}}}{A^{\frac{1}{n-1}}} = (n - 1)^n.$$

Vậy $\prod_{i=1}^n y_i \ge (n - 1)^n$ $(3) \Rightarrow \sqrt[n]{x_1 \dots x_n} \ge 1998(n - 1)$.

Dấu bằng xảy ra khi $a_1 = a_2 = \dots = a_n \iff y_1 = y_2 = \dots = y_n \iff x_1 = x_2 = \dots = x_n = 1998(n - 1)$.

### Bài 5
Trên hệ trục tọa độ Đềcác vuông góc $Oxy$ lấy các điểm $A(0, -1)$ và $B(0, 3)$. Bài toán trở thành tìm giá trị nhỏ nhất của tổng khoảng cách từ điểm $M(x, y)$ trên đường thẳng $y = 2x - 2$ đến hai điểm $A$ và $B$, nghĩa là tìm giá trị nhỏ nhất của $F(x, y) = F(M) = MA + MB$.

Giải bài toán này bằng hình học: Lấy điểm $B'$ đối xứng với điểm $B$ qua đường thẳng $y = 2x - 2$, được $B'(4, 1)$. Điểm $M$ phải tìm là giao điểm của $2$ đường thẳng $AB'$ và $y = 2x - 2$. Tính được $M\left(\frac{2}{3}, -\frac{2}{3}\right) \Rightarrow F(x, y)_{\min} = 2\sqrt{5}$.

### Bài 6
Xét sự tồn tại đa thức $P(x)$ bậc $m$ thỏa mãn:
$$P\left(x - \frac{1}{x}\right) = x^n - \frac{1}{x^n} \quad (\forall x \ne 0) \qquad (*)$$

Ở bài 6 bảng A đã chứng minh:
- $m = n$ và $n$ phải lẻ.
- Tồn tại đa thức bậc $n$ thỏa mãn $(*)$.

Chỉ còn chứng minh đa thức bậc $n$ thỏa mãn $(*)$ là duy nhất.

Giả sử tồn tại các đa thức $P(x)$ và $Q(x)$ thỏa mãn $(*)$. Với số thực $x$ bất kì, chọn $t \in \mathbb{R}$ sao cho
$$t - \frac{1}{t} = x \iff t^2 - xt - 1 = 0,$$
nghĩa là chọn được $t = \dfrac{x + \sqrt{x^2 + 4}}{2}$, khi đó
$$\begin{cases} P(x) = P\left(t - \dfrac{1}{t}\right) = t^n - \dfrac{1}{t^n} \\ Q(x) = Q\left(t - \dfrac{1}{t}\right) = t^n - \dfrac{1}{t^n} \end{cases} \Rightarrow P(x) = Q(x)\; (\forall x).$$
