---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 279)"
slug: "09-giai-bai-ky-truoc-279"
section: "Giải bài kì trước"
author: "THTT"
issue: 283
month: "01"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/283/09-giai-bai-ky-truoc-279/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/279

*Tìm mọi số tự nhiên $a$ ($a > 1$) sao cho nếu $p$ là ước số nguyên tố bất kì của $a$ thì số các ước của $a$ mà nguyên tố với $p$ bằng số các ước của $a$ mà không nguyên tố với $p$.*

**Lời giải** *(của Phạm Ngọc Lịch, 8D1, THCS Giao Hà, Giao Thủy, Nam Định)*.

Nếu $a = p^x$ nguyên tố thì chỉ có $a = p$ ($x = 1$) thỏa mãn.

Giả sử dạng phân tích ra thừa số nguyên tố của $a$ là:
$$a = p_1^{x_1} \cdot p_2^{x_2} \cdots p_n^{x_n} \quad (x_k \in \mathbb{N}^*,\; k = 1, 2, \dots, n,\; n \ge 2).$$

Các ước số của $a$ mà nguyên tố với $p_i$ có dạng $p_1^{\alpha_1} \cdots p_{i-1}^{\alpha_{i-1}} p_{i+1}^{\alpha_{i+1}} \cdots p_n^{\alpha_n}$. Các ước số của $a$ mà không nguyên tố với $p_i$ có dạng $p_1^{\alpha_1} \cdots p_{i-1}^{\alpha_{i-1}} p_i^{\alpha_i} p_{i+1}^{\alpha_{i+1}} \cdots p_n^{\alpha_n}$ với $1 \le \alpha_i \le x_i$, $0 \le \alpha_k \le x_k$ ($k \ne i$).

Kí hiệu $A_i$ là số các ước của $a$ mà nguyên tố với $p_i$ thì:
$$A_i = (x_1 + 1) \cdots (x_{i-1} + 1)(x_{i+1} + 1) \cdots (x_n + 1) \qquad (1)$$
trong đó $(x_k + 1)$ là số các ước của $p_k^{x_k}$. Gọi $B_i$ là số các ước của $a$ mà không nguyên tố với $p_i$ thì:
$$B_i = (x_1 + 1) \cdots (x_{i-1} + 1) x_i (x_{i+1} + 1) \cdots (x_n + 1). \qquad (2)$$

Ta thấy $A_i = B_i$ khi và chỉ khi $x_i = 1$ với bất kì $1 \le i \le n$. Vậy tất cả các số tự nhiên $a$ phải tìm là:
- Hoặc $a$ là một số nguyên tố bất kì;
- Hoặc $a = p_1 p_2 \cdots p_n$ với $n \ge 2$ và $p_k$ ($k = 1, 2, \dots, n$) là các số nguyên tố khác nhau.

*Nhận xét:* Hầu hết các lời giải đều bỏ sót trường hợp $a$ là một số nguyên tố bất kì. Các bạn có lời giải đầy đủ: Phạm Văn Hoàng (Vĩnh Phúc), Vũ Quang Thanh (Hà Nam), Nguyễn Anh Tuấn (Hải Dương), Đặng Hồng Trường (Nam Định), Trương Nho Đại (Thanh Hóa). — *Tố Nguyên*

---

## Bài T2/279

*Chứng minh rằng nếu các số thực $x, y, a, b$ thỏa mãn các điều kiện $x + y = a + b$ và $x^4 + y^4 = a^4 + b^4$ thì $x^n + y^n = a^n + b^n$ với mọi số nguyên dương $n$.*

**Lời giải.**

**Cách 1** *(của bạn Vũ Minh Triều, lớp 9A, trường THCS Hà Xuân Hương, Quỳnh Lưu, Nghệ An và nhiều bạn khác)*.

Từ $x^4 + y^4 + (x + y)^4 = a^4 + b^4 + (a + b)^4$ ta có:
$$\begin{aligned}
[(x + y)^2 - 2xy]^2 - 2x^2 y^2 + (x + y)^4 &= [(a + b)^2 - 2ab]^2 - 2a^2 b^2 + (a + b)^4 \\
\implies 2(x + y)^4 - 4(x + y)^2 xy + 2x^2 y^2 &= 2(a + b)^4 - 4(a + b)^2 ab + 2a^2 b^2 \\
\implies 2[(x + y)^2 - xy]^2 &= 2[(a + b)^2 - ab]^2 \\
\implies (x + y)^2 - xy &= (a + b)^2 - ab \qquad (1)
\end{aligned}$$
do $(x + y)^2 - xy \ge 0$ và $(a + b)^2 - ab \ge 0$.

Vì thế từ (1) và giả thiết suy ra $xy = ab$. Ta có hệ:
$$\begin{cases} x + y = a + b \\ xy = ab. \end{cases}$$

Theo định lí Viet thì $x, y$ là các nghiệm của phương trình $t^2 - (a + b)t + ab = 0 \iff t = a$ hoặc $t = b$. Vậy $(x, y)$ là hoán vị của $(a, b)$ nên dĩ nhiên $x^n + y^n = a^n + b^n$ ($\forall n$ nguyên dương) (đpcm).

**Cách 2** *(của bạn Nguyễn Đức Tâm, lớp 8C, trường THCS Giảng Võ, Ba Đình, Hà Nội và một số bạn khác)*.

Chỉ có hai khả năng sau xảy ra:
1) Nếu $a = b = 0$, thì từ giả thiết $x^4 + y^4 = a^4 + b^4 \implies x = y = 0 \implies x^n + y^n = a^n + b^n$ ($\forall$ số nguyên dương $n$).
2) Nếu $a, b$ không đồng thời bằng không. Đặt $t = x - a = b - y \implies x = a + t$; $y = b - t$. Từ đó ta có:
$$\begin{aligned}
0 &= x^4 + y^4 - a^4 - b^4 = (a + t)^4 + (b - t)^4 - a^4 - b^4 \\
&= t^4 + 4t^3 a + 6t^2 a^2 + 4a^3 t + t^4 - 4t^3 b + 6t^2 b^2 - 4b^3 t \\
&= 2t[t^3 + 2t^2(a - b) + 3t(a^2 + b^2) + 2(a^3 - b^3)] \\
&= 2t(t + a - b)\left[\left(t + \frac{a - b}{2}\right)^2 + \frac{5}{4}(a + b)^2 + \frac{a^2 + b^2}{2}\right]. \qquad (1)
\end{aligned}$$

Do $a$ và $b$ không đồng thời bằng $0$, nên $\left(t + \dfrac{a - b}{2}\right)^2 + \dfrac{5}{4}(a + b)^2 + \dfrac{a^2 + b^2}{2} > 0$. Vì thế từ (1) suy ra $t(t + a - b) = 0 \iff t = 0$ hoặc $t = b - a$.
- Nếu $t = 0$, thì $x = a$, $y = b \implies x^n + y^n = a^n + b^n$ ($\forall n$ nguyên dương).
- Nếu $t = b - a$, thì $x = b$, $y = a \implies x^n + y^n = a^n + b^n$ ($\forall n$ nguyên dương).

*Nhận xét:* Có tới 129 bạn gửi bài tới, hầu hết giải đúng (chỉ có 4 bạn giải sai). — *Phan Huy Khải*

---

## Bài T3/279

*Chứng minh rằng $(x^2 + y^2)^n \ge 2^n x^n y^n + (x^n - y^n)^2$ trong đó $x, y$ là các số dương và $n$ là số nguyên dương.*

**Lời giải** *(của bạn Phạm Huy, 6C, THCS Tam Đảo, Tam Dương, Vĩnh Phúc)*.

Ta chứng minh bằng phương pháp quy nạp toán học:
- Với $n = 1$, bất đẳng thức trở thành đẳng thức đúng.
- Giả sử bất đẳng thức đúng với $n = k \ge 1$, tức là $(x^2 + y^2)^k \ge 2^k x^k y^k + (x^k - y^k)^2$.

Ta chứng minh bất đẳng thức đúng với $n = k + 1$. Thật vậy, từ giả thiết quy nạp ta có:
$$\begin{aligned}
(x^2 + y^2)^{k+1} &= (x^2 + y^2)^k (x^2 + y^2) \ge (x^2 + y^2)[2^k x^k y^k + (x^k - y^k)^2] \\
&= (x^2 + y^2)[(2^k - 2)x^k y^k + x^{2k} + y^{2k}] \\
&= (2^k - 2)x^k y^k(x^2 + y^2) + x^{2(k+1)} + y^{2(k+1)} + (xy^k)^2 + (yx^k)^2 \\
&\ge 2(2^k - 2)x^{k+1} y^{k+1} + x^{2(k+1)} + y^{2(k+1)} + 2x^{k+1} y^{k+1} \\
&= 2^{k+1} x^{k+1} y^{k+1} + (x^{k+1} - y^{k+1})^2 \quad (\text{đpcm}).
\end{aligned}$$

Theo nguyên lí quy nạp thì bất đẳng thức đúng với mọi số $n$ nguyên dương. Đẳng thức xảy ra $\iff n = 1$, hoặc $n = 2$, hoặc $x = y$.

*Nhận xét:* Hầu hết các bạn dùng quy nạp; một số bạn dùng bất đẳng thức Cô-si suy rộng và $C_n^0 + C_n^1 + \dots + C_n^{n-1} + C_n^n = 2^n$. Bạn Doãn Trọng Hoàn (Thanh Hóa) phát hiện đây là bài 11 (câu c) trang 195 sách *Các chuyên đề môn toán cấp II – tập II* của Nguyễn Hữu Thảo và Trương Công Thành. — *Lê Thống Nhất*

---

## Bài T4/279

*Cho tam giác đều $ABC$. Tìm tập hợp tất cả các điểm $M$ nằm trong $\triangle ABC$ sao cho nếu hình chiếu của $M$ trên các cạnh $BC, CA, AB$ lần lượt là $D, E, F$ thì các đường thẳng $AD, BE, CF$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-09-t4-equilateral.svg' | relative_url }}" alt="Tam giác đều ABC với điểm M bên trong và hình chiếu D, E, F">
</figure>

**Lời giải.**

*Phần thuận:* Đặt $AB = BC = CA = 1$ đơn vị, $AF = x$, $BD = y$, $CE = z$ với $0 < x, y, z < 1$ (xem hình). Theo giả thiết:
$$\begin{aligned}
x^2 + y^2 + z^2 &= AM^2 - MF^2 + BM^2 - MD^2 + CM^2 - ME^2 \\
&= BM^2 - MF^2 + CM^2 - MD^2 + AM^2 - ME^2 \\
&= (1 - x)^2 + (1 - y)^2 + (1 - z)^2
\end{aligned}$$
suy ra $x + y + z = \dfrac{3}{2}$ (1).

Khi $AD, BE, CF$ đồng quy tại $P$, dễ dàng chứng minh được (định lí Xêva):
$$\frac{x}{1 - x}\cdot\frac{y}{1 - y}\cdot\frac{z}{1 - z} = \frac{S_{ACP}}{S_{BCP}}\cdot\frac{S_{ABP}}{S_{ACP}}\cdot\frac{S_{BCP}}{S_{ABP}} = 1. \qquad (2)$$

Từ (1) và (2) suy ra $8xyz + 2 = 4(xy + yz + zx)$ hay $(1 - 2x)(1 - 2y)(1 - 2z) = 0$.

Từ đó suy ra điểm $M$ phải thuộc một trong ba đường cao của tam giác đều $ABC$.

*Đảo lại:* Nếu $M$ thuộc một trong ba đường cao của tam giác đều $ABC$ thì do mỗi đường cao là một trục đối xứng của $\triangle ABC$ suy ra $AD, BE, CF$ đồng quy.

*Kết luận:* Tập hợp các điểm $M$ phải tìm là ba đường cao (không kể các điểm đầu mút) của $\triangle ABC$.

*Nhận xét:* Một số bạn giải cách khác bằng đường song song $MA_1 \parallel AB, MB_1 \parallel BC, MC_1 \parallel AC$ và định lí Xêva. — *Việt Hải*

---

## Bài T5/279

*Cho tam giác đều $ABC$ và $M$ là một điểm nằm trong tam giác. Gọi $X, Y, Z$ lần lượt là điểm đối xứng của $M$ qua $BC, CA, AB$. Chứng minh rằng các tam giác $ABC$ và $XYZ$ có cùng trọng tâm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-09-t5-reflections.svg' | relative_url }}" alt="Tam giác đều ABC và tam giác đối xứng XYZ có cùng trọng tâm G">
</figure>

**Lời giải.** Gọi $H$ là trung điểm của $BC$. Suy ra $AH \perp BC$ và $BH = \dfrac{1}{2}AB$ (1).

Gọi $I$ là trung điểm của $XZ$. Dễ thấy $\triangle XBZ$ cân và $\angle XBZ = 120^\circ$. Ta có $BI = \dfrac{1}{2}BZ$,
$$\angle IBH = 60^\circ - \angle ABI = \angle ABZ. \qquad (2)$$

Từ (1) và (2) ta suy ra $\triangle IBH \backsim \triangle ZBA$ nên $\dfrac{IH}{ZA} = \dfrac{1}{2}$ và suy ra $\dfrac{IH}{AY} = \dfrac{1}{2}$ (3).

Đồng thời $\angle IHB = \angle ZAB$. Do đó:
$$\angle HAY = \angle ZAY - (\angle ZAB + 30^\circ) = (\angle ZAY - 30^\circ) - \angle ZAB = 90^\circ - \angle IHB = \angle IHA$$
tức là $IH \parallel AY$ (4).

Gọi giao điểm của $AH$ và $IY$ là $G$. Từ (3) và (4) ta có $\dfrac{IG}{GY} = \dfrac{HG}{GA} = \dfrac{1}{2}$. Điều này chứng tỏ các tam giác $ABC$ và $XYZ$ có cùng trọng tâm (là $G$). — *Vũ Kim Thủy*

---

## Bài T6/279

*Tìm mọi số nguyên dương $n$ sao cho $n < t_n$ trong đó $t_n$ là số các ước nguyên dương của $n^2$.*

**Lời giải** *(của bạn Hoàng Ngọc Minh, 10A1, THPT chuyên Hùng Vương, Phú Thọ)*.

Giả sử $n = 2^\alpha 3^\beta p_1^{\alpha_1} \cdots p_k^{\alpha_k}$ là phân tích tiêu chuẩn của $n$ với $p_i \ge 5$. Khi đó $n^2 = 2^{2\alpha} 3^{2\beta} p_1^{2\alpha_1} \cdots p_k^{2\alpha_k}$ và $t_n = (2\alpha + 1)(2\beta + 1)(2\alpha_1 + 1) \cdots (2\alpha_k + 1)$.

Ta cần tìm $n$ để $(2\alpha + 1)(2\beta + 1) \cdots (2\alpha_k + 1) > 2^\alpha 3^\beta p_1^{\alpha_1} \cdots p_k^{\alpha_k}$.

Bằng quy nạp dễ dàng chứng minh được:
1) $2^n \ge \dfrac{2}{3}(2n + 1),\; \forall n \in \mathbb{N}$
2) $2^n > 2n + 1,\; \forall n \ge 3$
3) $3^n \ge 2n + 1,\; \forall n \ge 1$
4) $3^n > \dfrac{3}{2}(2n + 1),\; \forall n \ge 2$
5) $5^n > \dfrac{3}{2}(2n + 1),\; \forall n \ge 1$.

Ta thấy $n$ không thể có ước nguyên tố lớn hơn $3$. Thật vậy nếu trái lại ta có $n \ge 2^\alpha 3^\beta 5^{\alpha_1} \cdots 5^{\alpha_k} > \dfrac{2}{3}(2\alpha + 1)(2\beta + 1)\cdot\dfrac{3}{2}(2\alpha_1 + 1)\cdots(2\alpha_k + 1) = t_n$. Vậy $n = 2^\alpha \cdot 3^\beta$.

Nếu $\beta \ge 2$ thì $n > \dfrac{2}{3}(2\alpha + 1)\cdot\dfrac{3}{2}(2\beta + 1) = t_n$. Thành thử $\beta = 0$ hoặc $\beta = 1$.
- Nếu $\beta = 0$ thì $n = 2^\alpha$ và $t_n = 2\alpha + 1$. Khi đó $2^\alpha < 2\alpha + 1 \implies \alpha = 1$ hoặc $\alpha = 2$, tức là $n = 2$ hay $n = 4$.
- Nếu $\beta = 1$ thì $n = 3 \cdot 2^\alpha$ và $t_n = 3(2\alpha + 1)$. Từ $2^\alpha < 2\alpha + 1 \implies \alpha = 1$ hoặc $\alpha = 2 \iff n = 6$ hoặc $n = 12$.

Thử lại ta thấy: $n = 2, 4, 6, 12$ thỏa mãn đề bài. — *Đặng Hùng Thắng*

---

## Bài T7/279

*Tìm giá trị lớn nhất của biểu thức $P = \dfrac{x}{1 + x^2} + \dfrac{y}{1 + y^2} + \dfrac{z}{1 + z^2}$, trong đó $x, y, z$ là các số thực thỏa mãn điều kiện $x + y + z = 1$.*

**Lời giải** *(của Lê Văn Tâm, 10A1, THPT chuyên Hùng Vương, Phú Thọ và đa số các bạn)*.

*Nhận xét:* Khi $(t + v)(tv - 3) \le 0$ thì hàm số $f(t) = \dfrac{t}{1 + t^2}$ thỏa mãn điều kiện:
$$f(t) + f(v) \le 2f\!\left(\frac{t + v}{2}\right).$$

Thật vậy, ta có:
$$\frac{t}{1 + t^2} + \frac{v}{1 + v^2} \le 2\frac{\dfrac{t + v}{2}}{1 + \left(\dfrac{t + v}{2}\right)^2} \iff \frac{(t + v)(tv - 3)(t - v)^2}{(t^2 + 1)(v^2 + 1)\left(1 + \left(\dfrac{t + v}{2}\right)^2\right)} \le 0.$$

*Áp dụng:*
1) Nếu trong $3$ số $x, y, z$ có $1$ số thuộc $\left[-\dfrac{1}{3}, 1\right]$, giả sử $x \in \left[-\dfrac{1}{3}, 1\right]$, thì $x \le 1$, $y + z \ge 0$ và
$$yz \le \left(\frac{y + z}{2}\right)^2 = \left(\frac{1 - x}{2}\right)^2 \le \left(\frac{1 + 1/3}{2}\right)^2 < 3.$$

Suy ra $(y + z)(yz - 3) \le 0$ và $f(y) + f(z) \le 2f\!\left(\dfrac{y + z}{2}\right)$. Tương tự $\left(x + \dfrac{1}{3}\right)\left(\dfrac{x}{3} - 3\right) \le 0$ nên $f(x) + f(1/3) \le 2f\!\left(\dfrac{x + 1/3}{2}\right)$. Mặt khác ta cũng có:
$$\left(\frac{y + z}{2}\right)\left(\frac{x + 1/3}{2}\right) \le \left(\frac{x + y + z + 1/3}{4}\right)^2 = \frac{1}{9} < 3$$
nên:
$$f(y) + f(z) + f(x) + f(1/3) \le 2\left[f\!\left(\frac{z + y}{2}\right) + f\!\left(\frac{x + 1/3}{2}\right)\right] \le 4f\!\left(\frac{x + y + z + 1/3}{4}\right) = 4f\!\left(\frac{1}{3}\right) = \frac{12}{10}.$$

Suy ra $f(y) + f(z) + f(x) \le \dfrac{9}{10}$. Đẳng thức xảy ra khi $x = y = z = \dfrac{1}{3}$.

2) Khi cả $3$ số $x, y, z$ đều không thuộc $\left[-\dfrac{1}{3}, 1\right]$ thì do $x + y + z = 1$ nên phải có ít nhất $1$ số dương.
- Nếu có $1$ số dương (giả sử $x > 0$) và $2$ số âm thì $f(y) < 0$, $f(z) < 0$ và $\max f(x) = \dfrac{1}{2}$ nên $P < \dfrac{1}{2}$.
- Nếu có $2$ số dương (giả sử $y, z > 0$) và $1$ số âm ($x < 0$) thì do $x < -\dfrac{1}{3}$ ta có $(3x + 1)(3 + x) < 0$ và $\dfrac{x}{1 + x^2} < -\dfrac{3}{10}$. Do đó $P = f(x) + f(y) + f(z) \le \dfrac{1}{2} + \dfrac{1}{2} - \dfrac{3}{10} = \dfrac{7}{10}$.

*Kết luận:* Giá trị lớn nhất của biểu thức $P = \dfrac{x}{1 + x^2} + \dfrac{y}{1 + y^2} + \dfrac{z}{1 + z^2}$ bằng $\dfrac{9}{10}$. — *Nguyễn Văn Mậu*

---

## Bài T8/279

*Tìm giá trị lớn nhất của biểu thức $x^2 y + y^2 z + z^2 t + t^2 x - xy^2 - yz^2 - zt^2 - tx^2$ trong đó $x, y, z, t$ là các số thực thuộc $[0; 1]$.*

**Lời giải** *(của bạn Hoàng Ngọc Minh, 10A1, THPT chuyên Hùng Vương, Phú Thọ)*.

Gọi biểu thức trên là $S$. Từ tính hoán vị vòng quanh của các số $x, y, z, t$ trong $S$, không mất tính tổng quát giả sử $x = \max\{x, y, z, t\}$. Ta có:
$$S = y(x^2 - z^2 + yz - xy) + t(z^2 - x^2 + xt - zt) = y(x - z)(x + z - y) + t(z - x)(x + z - t).$$

Ta thấy $t(z - x)(x + z - t) \le 0$ và
$$y(x - z)(x + z - y) \le \left(\frac{y + x - z + x + z - y}{3}\right)^3 = \frac{8x^3}{27} \le \frac{8}{27}$$
(theo bất đẳng thức Côsi). Từ đó suy ra $S \le \dfrac{8}{27}$. Đẳng thức xảy ra khi $x = 1$, $y = \dfrac{2}{3}$, $z = \dfrac{1}{3}$, $t = 0$.

Vậy giá trị lớn nhất của $S$ là $\dfrac{8}{27}$.

*Nhận xét:* Tòa soạn nhận được lời giải của 148 bạn, hầu hết các bạn giải đúng. — *Nguyễn Minh Đức*

---

## Bài T9/279

*Trên mặt phẳng cho ba đường tròn đồng tâm $O$ với bán kính lần lượt là $r_1 = 1$, $r_2 = \sqrt{2}$, $r_3 = \sqrt{5}$. Gọi $A, B, C$ là ba điểm không thẳng hàng lần lượt nằm trên ba đường tròn đó. Gọi $S$ là diện tích $\triangle ABC$. Chứng minh rằng $S \le 3$. Tính độ dài các cạnh $\triangle ABC$ khi $S = 3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-09-t9-concentric.svg' | relative_url }}" alt="Ba đường tròn đồng tâm O bán kính 1, căn 2, căn 5 và tam giác A0B0C0">
</figure>

**Lời giải.**

**Cách 1** *(Dựa theo Phạm Tuấn Anh, 12T, ĐHKHTN–ĐHQG Tp Hồ Chí Minh)*.

Kí hiệu các đường tròn $(O, r_i)$ với $i = 1, 2, 3$ lần lượt là $(v_1), (v_2)$ và $(v_3)$. Cố định hai đỉnh $B$ và $C$, $B$ trên $(v_2)$ và $C$ trên $(v_3)$. Dễ thấy rằng khi cho $A$ chạy trên $(v_1)$ thì tam giác $ABC$ có diện tích lớn nhất khi đường cao $AA'$ của nó đi qua $O$ sao cho $O$ thuộc đoạn $AA'$. Lí luận tương tự đối với hai đỉnh còn lại, ta đi đến kết luận: Trong các tam giác $ABC$ có ba đỉnh $A, B, C$ theo thứ tự nằm trên ba đường tròn $(v_1), (v_2), (v_3)$, tam giác có diện tích lớn nhất phải là một trong những tam giác nhọn $A_0 B_0 C_0$ nhận $O$ làm trực tâm.

Bây giờ ta chỉ ra cách dựng một tam giác $A_0 B_0 C_0$ như thế. Chọn một hệ tọa độ Đềcác vuông góc $Oxy$ có gốc ở tâm chung của ba đường tròn sao cho đỉnh $A_0$ có tọa độ $A_0(1, 0)$ và hai đỉnh còn lại $B_0(x, y_1)$, $C_0(x, y_2)$ vì $BC \parallel Oy$, trong đó $x < 0$, $y_1 y_2 < 0$ (tức là nếu $y_1 > 0$ thì $y_2 < 0$ vì $O$ nằm trong $\triangle A_0 B_0 C_0$). Thế thì, muốn cho $O$ là trực tâm của tam giác $A_0 B_0 C_0$, cần và đủ là $OB_0 \perp C_0 A_0$ và do đó $x, y_1$ và $y_2$ phải là nghiệm của hệ phương trình:
$$\begin{cases}
\overrightarrow{OB_0} \cdot \overrightarrow{A_0 C_0} = x(x - 1) + y_1 y_2 = 0 \\
x^2 = 2 - y_1^2 = 5 - y_2^2
\end{cases} \quad (x < 0,\; y_1 y_2 < 0).$$

Khử $y_1$ và $y_2$ từ hệ ba phương trình trên, ta được $x$ là nghiệm âm của phương trình bậc ba sau đây:
$$x^3 - 4x^2 + 5 = (x + 1)(x^2 - 5x + 5) = 0, \quad (x < 0).$$

Ta được $x_0 = -1$ (hai nghiệm dương $x_{1,2} = \dfrac{5 \pm \sqrt{5}}{2}$ bị loại). Từ đó $y_1 = 1$ và $y_2 = -2$ (hoặc $y_1 = -1$ và $y_2 = 2$). Suy ra:
$$S(A_0 B_0 C_0) = S = 3,\quad B_0 C_0 = 3,\quad C_0 A_0 = 2\sqrt{2} \quad \text{và} \quad A_0 B_0 = \sqrt{5}$$
(hoặc $C_0 A_0 = \sqrt{5}$ và $A_0 B_0 = 2\sqrt{2}$).

Như vậy với điểm $A_0$ cố định thì tồn tại hai tam giác nhọn $A_0 B_0 C_0$ nhận $O$ làm trực tâm và do đó cũng là tam giác có diện tích lớn nhất nghĩa là $S(ABC) \le S(A_0 B_0 C_0) = 3$.

**Cách 2** *(của Nguyễn Huy Cung, 11T2, THPT Lê Khiết, Quảng Ngãi; Trần Võ Huy, 10T, Phạm Tuấn Anh, Lương Thế Nhân, 12T, ĐHKHTN–ĐHQG Tp Hồ Chí Minh)*.

Trên đường thẳng qua $O$ vuông góc với mặt phẳng $(ABC)$ ta lấy điểm $D$ sao cho $OD = 1$. Khi đó $DA = \sqrt{2}$, $DB = \sqrt{3}$, $DC = \sqrt{6}$ và $V(ABCD) = \dfrac{1}{3}S$ (1).

Mặt khác, ta lại có:
$$V(ABCD) \le \frac{1}{6} DA \cdot DB \cdot DC = 1. \qquad (2)$$

Từ (1) và (2) ta suy ra $S(ABC) = S \le 3$. Dấu đẳng thức xảy ra khi và chỉ khi $DA, DB$ và $DC$ đôi một vuông góc với nhau ở $D$. Điều này có thể xảy ra vì có đẳng thức:
$$\frac{1}{DA^2} + \frac{1}{DB^2} + \frac{1}{DC^2} = \frac{1}{DO^2} = 1.$$

Sau đó ta chỉ ra cách dựng một tam giác $ABC$ có diện tích lớn nhất như thế với độ dài các cạnh như ở cách giải 1. — *Nguyễn Đăng Phát*

---

## Bài T10/279

*Cho tứ diện $ABCD$ sao cho các cạnh $AB, BC, CA$ đều nhỏ hơn các cạnh $DA, DB, DC$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $PD$, trong đó điểm $P$ thỏa mãn điều kiện $PD^2 = PA^2 + PB^2 + PC^2$.*

**Lời giải.** Lấy điểm $O$ sao cho:
$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OD} = \vec{0}. \qquad (1)$$

(Như đã biết, có duy nhất một điểm $O$ thỏa mãn (1) và có nhiều cách xác định nó, chẳng hạn $DO$ là đường chéo của hình hộp có các đỉnh $A, B, C, D, O$.)

Ta thấy:
$$\begin{aligned}
2OD^2 - 2(OA^2 + OB^2 + OC^2) &= 3OD^2 - 2OD^2 + OD^2 - 2(OA^2 + OB^2 + OC^2) \\
&= 3OD^2 - 2\overrightarrow{OD}\cdot(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}) + (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2 - 2(OA^2 + OB^2 + OC^2) \\
&= (OD^2 - 2\overrightarrow{OD}\cdot\overrightarrow{OA} + OA^2) + (OD^2 - 2\overrightarrow{OD}\cdot\overrightarrow{OB} + OB^2) + (OD^2 - 2\overrightarrow{OD}\cdot\overrightarrow{OC} + OC^2) \\
&\quad - (OA^2 - 2\overrightarrow{OA}\cdot\overrightarrow{OB} + OB^2) - (OB^2 - 2\overrightarrow{OB}\cdot\overrightarrow{OC} + OC^2) - (OC^2 - 2\overrightarrow{OC}\cdot\overrightarrow{OA} + OA^2) \\
&= (DA^2 + DB^2 + DC^2) - (AB^2 + BC^2 + CA^2).
\end{aligned}$$

Đặt $x = DA^2 + DB^2 + DC^2$; $y = AB^2 + BC^2 + CA^2$. Theo giả thiết:
$$2OD^2 - 2(OA^2 + OB^2 + OC^2) = x - y > 0. \qquad (2)$$

Vậy:
$$\begin{aligned}
PD^2 = PA^2 + PC^2 + PB^2 &\iff PA^2 + PB^2 + PC^2 - PD^2 = 0 \\
&\iff (\overrightarrow{OA} - \overrightarrow{OP})^2 + (\overrightarrow{OB} - \overrightarrow{OP})^2 + (\overrightarrow{OC} - \overrightarrow{OP})^2 - (\overrightarrow{OD} - \overrightarrow{OP})^2 = 0 \\
&\iff 2OP^2 - 2\overrightarrow{OP}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OD}) = OD^2 - (OA^2 + OB^2 + OC^2) \\
&\iff 2OP^2 = OD^2 - (OA^2 + OB^2 + OC^2) \quad (\text{theo (1)}) \\
&\iff OP^2 = \frac{x - y}{4} \quad (\text{theo (2)}) \iff OP = \frac{1}{2}\sqrt{x - y}.
\end{aligned}$$

$\iff P \in$ mặt cầu $(\omega)$ tâm $O$, bán kính $\dfrac{1}{2}\sqrt{x - y}$.

Nhờ (1) dễ dàng tính được $OD^2 = \dfrac{1}{4}(3x - y) \implies D$ nằm ngoài $(\omega)$. Giả sử đường thẳng $OD$ giao với $(\omega)$ tại $P_1, P_2$ ($DP_1 < DP_2$) (xem hình).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-09-t10-sphere.svg' | relative_url }}" alt="Mặt cầu tâm O cắt đường thẳng OD tại P1, P2">
</figure>

Với mỗi $P \in (\omega)$ ta thấy:
$$DP \ge DO - PO \implies DP \ge DO - P_1 O \implies DP \ge DP_1 = \frac{\sqrt{3x - y} - \sqrt{x - y}}{2}.$$
Dấu bằng xảy ra $\iff P \equiv P_1$.

$$DP \le DO + OP \implies DP \le DO + OP_2 \implies DP \le DP_2 = \frac{\sqrt{3x - y} + \sqrt{x - y}}{2}.$$
Dấu bằng xảy ra $\iff P \equiv P_2$.

Tóm lại: $DP_{\min} \iff P \equiv P_1$; $DP_{\max} \iff P \equiv P_2$. — *Nguyễn Minh Hà*

---

## Bài L1/279

*Một xe chở cát chịu tác dụng theo phương ngang bởi một lực kéo $F$ không đổi có hướng trùng với hướng của vectơ vận tốc $\vec{v}$ của xe. Do một lỗ thủng ở sàn xe, cát chảy xuống với lưu lượng không đổi $c$ ($\text{kg/s}$). Xác định gia tốc và vận tốc của xe ở thời điểm $t$, nếu lúc $t = 0$ khối lượng của xe bằng $m_0$ và vận tốc của xe bằng không. Bỏ qua mọi ma sát.*

**Hướng dẫn giải.** Khối lượng của xe ở thời điểm $t$ là $m = m_0 - ct$. Áp dụng định luật II Niutơn theo phương chuyển động tìm được gia tốc mà xe ở thời điểm $t$ là:
$$a = \frac{F}{m} = \frac{F}{m_0 - ct}.$$

Vì $a = \dfrac{dv}{dt}$ ta có:
$$\int_{0}^{v} dv = \int_{0}^{t} \frac{F}{m_0 - ct}\,dt \implies v = \frac{F}{c}\ln\frac{m_0}{m_0 - ct}.$$

*Mai Anh*

---

## Bài L2/279

*Quả cầu nhỏ tích điện treo bằng dây nhẹ, không dãn, cách điện, dài $l = 1\,\text{m}$, trong một điện trường đều nằm ngang, dây treo lệch một góc $\alpha = 60^\circ$. Sau đó đổi đột ngột hướng điện trường (cường độ vẫn giữ nguyên). Khi dây treo lệch góc $\alpha_1 = 30^\circ$ (cùng phía lệch ban đầu so với phương thẳng đứng) thì vật va chạm đàn hồi vào một cọc cố định thẳng đứng. Biết rằng ngay trước va chạm, điện trường bị ngắt. Hỏi vật nẩy lên đến độ cao nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-09-l2-pendulum.svg' | relative_url }}" alt="Con lắc tích điện va chạm đàn hồi với cọc thẳng đứng tại D">
</figure>

**Hướng dẫn giải.** Khi vật nằm cân bằng trong điện trường, hợp lực $\vec{F} + \vec{P} + \vec{T} = \vec{0} \implies$ lực điện trường:
$$F = mg\operatorname{tg}\alpha. \qquad (1)$$

Đổi chiều điện trường, lực $F$ đổi ngược hướng nhưng vẫn có cường độ như trên. Khi quả cầu đến $D$ (bắt đầu va chạm với cọc) công do lực $F$ sinh ra:
$$A = F \cdot \Delta l, \quad \text{với } \Delta l = l(\sin\alpha - \sin\alpha_1). \qquad (2)$$

Áp dụng định luật bảo toàn năng lượng tìm được vận tốc $v$ của vật ngay trước va chạm:
$$mg\Delta h + F\cdot\Delta l = \frac{mv^2}{2} \implies 2g(\Delta h + \Delta l\operatorname{tg}\alpha) = v^2. \qquad (3)$$

Khi va chạm đàn hồi với cọc cố định, vận tốc $\vec{v'}$ của vật sau va chạm đối xứng với $\vec{v}$ đối với cọc. Phân tích $\vec{v'} = \vec{v_1} + \vec{v_2}$, tìm được thành phần $\vec{v_2}$ làm vật nẩy lên đến độ cao $h$ so với vị trí va chạm $D$:
$$v_2 = v\sin\beta. \qquad (4)$$

Ngay khi va chạm ngắt điện trường. Áp dụng định luật bảo toàn năng lượng sau va chạm:
$$\frac{mv_2^2}{2} = mgh \implies h = \frac{v_2^2}{2g}. \qquad (5)$$

Từ (2), (3), (4) và (5) tìm được:
$$h = \frac{l}{4} = 0{,}25\,\text{m}.$$

*Mai Anh*

---

### Điểm giao thừa

> *Điểm giao thừa, tôi là một lát cắt*  
> *Trong không gian trù mật của thời gian*  
> *Là điểm đầu, tôi cũng là điểm cuối*  
> *Hai vectơ nối tiếp của thời gian*  
> *Bên trái tôi một epxilon*  
> *Là năm mới với bao niềm mơ ước*  
> *Tôi đứng giữa nhưng không là trung điểm*  
> *Vì trước tôi là thời gian vô tận*  
> *Và sau tôi là vô tận thời gian*  
> *Hàm thời gian tại thời điểm giao thừa*  
> *Có bước nhảy giữa hai bờ mới, cũ./.*
>
> — **Phan Thanh Quang** *(Tp Hồ Chí Minh)*
