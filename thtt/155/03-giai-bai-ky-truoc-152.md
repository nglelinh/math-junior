---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/152 – Bài 12/152)"
slug: "03-giai-bai-ky-truoc-152"
section: "Giải bài kỳ trước"
issue: 155
month: "5–6"
year: 1987
magazine_pages: "4–10"
lang: vi
permalink: /thtt/155/03-giai-bai-ky-truoc-152/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/152

*Cho 2 dãy số thực vô hạn $\{u_n\}$ và $\{v_n\}$ thỏa mãn các điều kiện:*

1. $u_1 = 1985$, $v_1 = 1987$.
2. $u_{n+1} = \dfrac{1}{2}(u_n + v_n)$, $v_{n+1} = \dfrac{2u_n v_n}{u_n + v_n}$, $n = 1, 2, \dots$

*Chứng minh rằng*

$$u_{n+1} - v_{n+1} \le \frac{2^{2^n}}{2^n} \qquad \text{với mọi } n.$$

**Lời giải:** Vì $u_1 > 0$, $v_1 > 0$ suy ra $u_n > 0$, $v_n > 0$ với mọi $n$.

Ta lại có

$$u_{n+1} - v_{n+1} = \frac{(u_n - v_n)^2}{2(u_n + v_n)} > 0, \qquad \forall n = 1, 2, \dots,$$

suy ra $u_k > v_k$, $\forall k = 2, 3, \dots$

Vậy $0 < \dfrac{u_k - v_k}{2(u_k + v_k)} < 1$, $\forall k = 2, 3, \dots$

Từ đó

$$u_{k+1} - v_{k+1} = \frac{(u_k - v_k)^2}{2(u_k + v_k)} < u_k - v_k.$$

Vậy $u_{n+1} - v_{n+1} < u_n - v_n < \dots < u_2 - v_2 = \dfrac{1}{1986} < 2$.

Mặt khác dễ thấy $2^n > 1 + n$, do đó

$$2^{2^n} \ge 2^{n+1} \Rightarrow \frac{2^{2^n}}{2^n} \ge 2.$$

Bởi vậy

$$u_{n+1} - v_{n+1} \le 2 \le \frac{2^{2^n}}{2^n}, \qquad \forall n = 1, 2, \dots$$

*Đ.H.T.*

## Bài 2/152

*Cho các số thực $x_1, \dots, x_n$: $0 < x_1 < x_2 < \dots < x_n < 1$. Ký hiệu $x_0 = 0$, $x_{n+1} = 1$. Giả sử các số này thỏa mãn*

$$\sum_{\substack{j = 0 \\ j \ne i}}^{n+1} \frac{1}{x_i - x_j} = 0$$

*trong đó $i = 1, 2, \dots, n$. Chứng minh rằng $x_{n+1-i} = 1 - x_i$ đối với $i = 1, 2, \dots, n$.*

**Lời giải:** Gọi $P(x) = (x - x_0)(x - x_1)\dots(x - x_n)(x - x_{n+1})$ và

$$P_k(x) = \prod_{\substack{i = 0 \\ i \ne k}}^{n+1} (x - x_i).$$

Dễ thấy

$$P'(x) = \sum_{k=0}^{n+1} P_k(x) \qquad \text{và} \qquad P''(x) = \sum_{\substack{j, k = 0 \\ k \ne j}}^{n+1} \frac{P_k(x)}{x - x_j}.$$

Từ đó

$$P''(x_i) = \sum_{\substack{j, k = 0 \\ k \ne j}}^{n+1} \frac{P_k(x_i)}{x_i - x_j} = \sum_{\substack{k = 0 \\ k \ne i}}^{n+1} \frac{P_i(x_i)}{x_i - x_k} = 0$$

do điều kiện của đầu bài với $i = 1, 2, \dots, n$.

Do đó

$$x(x - 1)P''(x) = (n + 2)(n + 1)P(x). \tag{1}$$

Dễ dàng thấy rằng chỉ tồn tại duy nhất một đa thức bậc $n + 2$ với hệ số cao nhất bằng $1$ thỏa mãn $(1)$.

Mặt khác đa thức $Q(x) = (-1)^n P(1 - x)$ thỏa mãn phương trình $(1)$. $Q(x)$ là đa thức bậc $n + 2$ với hệ số cao nhất bằng $1$. Vậy

$$(-1)^n P(1 - x) = P(x).$$

Từ đó và từ giả thiết $0 < x_1 < x_2 < \dots < x_n < 1$ ta suy ra điều phải chứng minh.

*Nhận xét:* Bài toán này chỉ có hai bạn gửi lời giải đến nhưng lời giải đều không đúng. — *Đ.H.T.*

## Bài 3/152

*Cho dãy số $x_n, y_n$ được xác định theo qui luật:*

$$\begin{cases} x_n = x_{n-1} + 2y_{n-1}\sin^2\alpha, \\ y_n = y_{n-1} + 2x_{n-1}\cos^2\alpha \end{cases}$$

*với $x_0 = 0$, $y_0 = \cos\alpha$. Chứng minh rằng:*

$$x_n y_n = \frac{1}{4} \sum_{i=1}^{n} C_{2n}^{2i-1} \sin^{2i}(2\alpha) \qquad \left(C_n^p = \frac{n!}{(n-p)!p!}\right).$$

**Lời giải** *(của Ngô Bảo Châu — $A_0 10$ ĐHTH)*:

Ta có

$$\begin{cases} x_n = x_{n-1} + 2y_{n-1}\sin^2\alpha, \\ y_n = y_{n-1} + 2x_{n-1}\cos^2\alpha. \end{cases}$$

Nhân 2 vế của đẳng thức trên với $\cos\alpha$, của đẳng thức dưới với $\sin\alpha$ ta được:

$$\begin{cases} x_n\cos\alpha = x_{n-1}\cos\alpha + y_{n-1}\sin\alpha \cdot \sin 2\alpha, \\ y_n\sin\alpha = y_{n-1}\sin\alpha + x_{n-1}\cos\alpha \cdot \sin 2\alpha \end{cases}$$

$$\Rightarrow \begin{cases} x_n\cos\alpha + y_n\sin\alpha = (x_{n-1}\cos\alpha + y_{n-1}\sin\alpha)(1 + \sin 2\alpha), \\ x_n\cos\alpha - y_n\sin\alpha = (x_{n-1}\cos\alpha - y_{n-1}\sin\alpha)(1 - \sin 2\alpha). \end{cases}$$

Truy hồi dần đến $x_0$ ta có:

$$\begin{cases} x_n\cos\alpha + y_n\sin\alpha = (x_0\cos\alpha + y_0\sin\alpha)(1 + \sin 2\alpha)^n, \\ x_n\cos\alpha - y_n\sin\alpha = (x_0\cos\alpha - y_0\sin\alpha)(1 - \sin 2\alpha)^n \end{cases}$$

$$\Rightarrow \begin{cases} (x_n\cos\alpha + y_n\sin\alpha)^2 = \dfrac{1}{4}\sin^2 2\alpha\,(1 + \sin 2\alpha)^{2n}, \\ (x_n\cos\alpha - y_n\sin\alpha)^2 = \dfrac{1}{4}\sin^2 2\alpha\,(1 - \sin 2\alpha)^{2n}. \end{cases}$$

Trừ 2 đẳng thức trên theo vế thì có:

$$\begin{aligned}
4x_n y_n \sin\alpha\cos\alpha &= \frac{1}{4}\sin^2 2\alpha \left[(1 + \sin 2\alpha)^{2n} - (1 - \sin 2\alpha)^{2n}\right] \\
&= \frac{1}{2}\sin^2 2\alpha \left[\sum_{i=1}^{n} C_{2n}^{2i-1} (\sin 2\alpha)^{2i-1}\right]
\end{aligned}$$

$$\Rightarrow x_n y_n = \frac{1}{4}\sin 2\alpha \left[\sum_{i=1}^{n} C_{2n}^{2i-1} (\sin 2\alpha)^{2i-1}\right] = \frac{1}{4}\left[\sum_{i=1}^{n} C_{2n}^{2i-1} (\sin 2\alpha)^{2i}\right] \quad (\text{đ.p.c.m.}).$$

*Nhận xét:* Các bạn gửi bài đến đều xuất phát từ việc tìm hệ số $\lambda$ sao cho $x_n + \lambda y_n = h(x_{n-1} + \lambda y_{n-1})$, nhưng tiếp đó một số bạn biến đổi còn dài. — *Đ.B.K.*

## Bài 4/152

*Hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:*

1. $f(0) = 0$.
2. $\lim\limits_{x \to 0} f(x) = 0$.
3. $f(x)\cdot f(2x^2) = f(2x^3 + x)$, $\forall x \in \mathbb{R}$.

*Chứng minh rằng $f(x) = 0$, $\forall x \in \mathbb{R}$.*

**Lời giải:** Từ 1) và 2) suy ra với mọi $a > 0$ bé tùy ý, $\exists \varepsilon > 0$ sao cho có

$$|f(x)| \le a \qquad \text{với } |x| \le \varepsilon. \tag{a}$$

Kí hiệu $T$ là số lớn nhất thuộc $[0, +\infty]$ thỏa mãn

$$|f(x)| \le a, \qquad \forall |x| < T. \tag{b}$$

Ta sẽ chứng minh $T = +\infty$.

Ta chứng minh bằng phản chứng. Giả sử $0 < T < +\infty$.

Từ 3) suy ra nếu $x \in (-T, T) \cap \left(-\sqrt{T/2}, \sqrt{T/2}\right)$ ta có:

$$|f(2x^3 + x)| = |f(x)\,f(2x^2)| \le a^2 \le a.$$

Đặt $m = \min\left(T, \sqrt{T/2}\right)$, ta có $|f(x)| \le a$ với tất cả $|x| < 2m^3 + m$. Theo định nghĩa của $T$ suy ra

$$2m^3 + m \le T. \tag{*}$$

Trong cả hai trường hợp $\min\left(T, \sqrt{T/2}\right) = T$ hoặc $\min\left(T, \sqrt{T/2}\right) = \sqrt{T/2}$ ta đều có $2m^3 + m > T$. Trong trường hợp $m = T$ bất đẳng thức $2m^3 + m > T$ là hiển nhiên; còn trong trường hợp $m = \sqrt{T/2}$ thì

$$2m^3 + m = 2 \cdot \frac{T}{2}\sqrt{\frac{T}{2}} + \sqrt{\frac{T}{2}} = \sqrt{\frac{T}{2}}(T + 1) \ge \sqrt{\frac{T}{2}} \cdot 2\sqrt{T} = \sqrt{2}\,T > T,$$

mâu thuẫn với $(*)$. Vậy $T = +\infty$.

Như vậy (b) đúng cho mọi $a > 0$ bé tùy ý và $x$ bất kỳ. Suy ra $f(x) = 0$, $\forall x \in \mathbb{R}$.

*V.Đ.H.*

## Bài 5/152

*Giải phương trình:*

$$\operatorname{tg}^2 x + \operatorname{tg}^2 2x + \operatorname{cotg}^2 3x = 1. \tag{*}$$

**Lời giải:** Điều kiện: $x \ne \frac{\pi}{2} + k\pi$, $x \ne \frac{\pi}{4} + \frac{k\pi}{2}$, $x \ne \frac{k\pi}{3}$.

Ta có

$$\operatorname{cotg} 3x = \frac{1 - \operatorname{tg} x \operatorname{tg} 2x}{\operatorname{tg} x + \operatorname{tg} 2x}$$

hay

$$\operatorname{tg} x \operatorname{tg} 2x + \operatorname{tg} 2x \operatorname{cotg} 3x + \operatorname{cotg} 3x \operatorname{tg} x = 1.$$

Vậy

$$\begin{aligned}
(*) &\Leftrightarrow \operatorname{tg}^2 x + \operatorname{tg}^2 2x + \operatorname{cotg}^2 3x = \operatorname{tg} x \operatorname{tg} 2x + \operatorname{tg} 2x \operatorname{cotg} 3x + \operatorname{cotg} 3x \operatorname{tg} x \\
&\Leftrightarrow (\operatorname{tg} x - \operatorname{tg} 2x)^2 + (\operatorname{tg} 2x - \operatorname{cotg} 3x)^2 + (\operatorname{cotg} 3x - \operatorname{tg} x)^2 = 0 \\
&\Leftrightarrow \operatorname{tg} x = \operatorname{tg} 2x = \operatorname{cotg} 3x.
\end{aligned}$$

Hệ phương trình này vô nghiệm. Vậy phương trình đã cho vô nghiệm.

*Nhận xét:* Đa số các bạn đều giải theo cách này và có lời giải đúng; một số bạn kết luận sai rằng $\operatorname{tg} x = \operatorname{tg} 2x = \operatorname{cotg} 3x = 0$. Bạn Hoàng Công Bảo Đàm (Quốc học Huế) dùng bất đẳng thức có hướng đúng nhưng còn nhầm lẫn. — *Đ.B.K.*

## Bài 6/152

*Cho $\triangle$ đều $ABC$ có cạnh bằng $86$. Trên cạnh $AB$ lấy một điểm $E$ cách $A$ một khoảng $x$. Từ $E$ vẽ ra phía ngoài tam giác một tia song song với $BC$. Tia này cắt cung chắn bởi $AB$ của đường tròn ngoại tiếp tam giác $ABC$ tại $D$. Hãy tính độ dài $y$ của $ED$, biết rằng $x$ và $y$ đều là các số nguyên dương.*

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-07-bai-6-152.svg' | relative_url }}" alt="Hình vẽ Bài 6/152: Tam giác đều ABC nội tiếp đường tròn và dây DF song song BC">
</figure>

$DE$ kéo dài cắt đường tròn ngoại tiếp $\triangle ABC$ tại $F$.

Đặt $AE = x$, $DE = y$ ta có $EB = 86 - x$, $EF = x + y$. Theo tính chất phương tích có:

$$x(86 - x) = y(x + y) \qquad \text{hay là} \qquad 86x = x^2 + xy + y^2. \tag{1}$$

Do $x, y$ là số tự nhiên, đặt $d = (x, y)$, suy ra tồn tại $x_1, y_1$ với $(x_1, y_1) = 1$ sao cho $x = dx_1$, $y = dy_1$. Thay vào $(1)$ ta có

$$86dx_1 = d^2(x_1^2 + x_1 y_1 + y_1^2) \qquad \text{hay là} \qquad 86x_1 = d(x_1^2 + x_1 y_1 + y_1^2). \tag{2}$$

Do $(x_1, y_1) = 1$ nên có $(x_1, x_1^2 + x_1 y_1 + y_1^2) = 1$ và $x_1^2 + x_1 y_1 + y_1^2$ là số lẻ $\ge 3$, từ $(2)$ có $86 \mathrel{\vdots} (x_1^2 + x_1 y_1 + y_1^2)$ nên có $43 = x_1^2 + x_1 y_1 + y_1^2$.

Bằng cách thử trực tiếp $x_1 = 1, 2, 3, 4, 5, 6$ ta có được 2 nghiệm $x_1 = 1, y_1 = 6$ và $x_1 = 6, y_1 = 1$. Thay vào $(2)$ ta có 2 nghiệm:

$$\begin{cases} x = 2, \\ y = 12 \end{cases} \qquad \text{và} \qquad \begin{cases} x = 72, \\ y = 12. \end{cases}$$

Trong cả hai trường hợp ta đều có $y = 12$.

*Nhận xét:* Các bạn Nguyễn Đức Thành, Đoàn Anh Trung, Bùi Thành An (Nghệ Tĩnh), Hà Huy Minh và Nguyễn Bảo Châu ($A_0 10$ ĐHTH Hà Nội) có lời giải tốt, tuy nhiên còn một vài thiếu sót nhỏ. — *V.Đ.H.*

## Bài 7/152

*Cho tam giác có độ dài ba cạnh là $a, b, c$ còn độ dài bán kính đường tròn nội, ngoại tiếp là $r, R$. Gọi $S$ và $p$ là diện tích và nửa chu vi của tam giác. Chứng minh rằng:*

$$4S^2 \le a^2(p - b)(p - c) + b^2(p - a)(p - c) + c^2(p - a)(p - b) \le p^2 R^2.$$

**Lời giải:** Các bạn Hà Huy Minh, Ngô Văn Minh (10 ĐHTH Hà Nội), Nguyễn Đức Thành (10 ĐHSP Vinh) có lời giải đúng. Lời giải sau dựa theo lời giải của hai bạn Minh.

Ta có $S = \dfrac{abc}{4R}$ và $S = \sqrt{p(p-a)(p-b)(p-c)}$ cho nên

$$p^2 R^2 = \frac{p a^2 b^2 c^2}{16(p-a)(p-b)(p-c)} = \frac{a^2 b^2 c^2 \cdot S^2}{16(p-a)^2(p-b)^2(p-c)^2},$$

còn

$$a^2(p - b)(p - c) = \frac{a^2 p(p - a)(p - b)(p - c)}{p(p - a)} = \frac{a^2 S^2}{p(p - a)} = S^2\left(\frac{a}{p - a} - \frac{a}{p}\right),$$

tương tự

$$b^2(p - a)(p - c) = S^2\left(\frac{b}{p - b} - \frac{b}{p}\right), \qquad c^2(p - a)(p - b) = S^2\left(\frac{c}{p - c} - \frac{c}{p}\right).$$

Đặt $X = \dfrac{a}{p - a}$; $Y = \dfrac{b}{p - b}$; $Z = \dfrac{c}{p - c}$, ta có bất đẳng thức cần chứng minh là:

$$4S^2 \le S^2\left(X + Y + Z - \frac{a + b + c}{p}\right) \le \frac{X^2 Y^2 Z^2 S^2}{16},$$

hay

$$4 \le X + Y + Z - 2 \le \frac{X^2 Y^2 Z^2}{16}.$$

Mặt khác do $\dfrac{a}{p - a} = X$ nên $\dfrac{a}{p} = \dfrac{X}{X + 1}$. Vậy

$$\frac{X}{X + 1} + \frac{Y}{Y + 1} + \frac{Z}{Z + 1} = \frac{a}{p} + \frac{b}{p} + \frac{c}{p} = 2.$$

Vậy

$$X(Y + 1)(Z + 1) + Y(Z + 1)(X + 1) + Z(X + 1)(Y + 1) = 2(X + 1)(Y + 1)(Z + 1),$$

suy ra $X + Y + Z + 2 = XYZ$.

Áp dụng bất đẳng thức Côsi cho 4 số dương $X, Y, Z, 2$ ta có:

$$2 + X + Y + Z \ge 4\sqrt[4]{2XYZ},$$

do đó $XYZ \ge 4\sqrt[4]{2XYZ}$ và $XYZ \ge 8$.

Vậy

$$X + Y + Z - 2 \ge 4. \tag{1}$$

Mặt khác $(XYZ - 8)^2 \ge 0$ nên $(XYZ)^2 - 16(XYZ) + 64 \ge 0$, hay

$$X^2 Y^2 Z^2 \ge 16(XYZ - 4) = 16(X + Y + Z + 2 - 4).$$

Vậy

$$\frac{X^2 Y^2 Z^2}{16} \ge X + Y + Z - 2. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra điều cần chứng minh.

Muốn có dấu «$=$» thì ta phải có $X = Y = Z = 2$, tức là $\dfrac{a}{p - a} = \dfrac{b}{p - b} = \dfrac{c}{p - c} = 2$ hay $2p = 3a = 3b = 3c$. Ta có tam giác đều. Ngược lại khi $a = b = c$ thì ta lại có $X = Y = Z = 2$, do đó $X + Y + Z - 2 = 4$ và $\dfrac{X^2 Y^2 Z^2}{16} = 4$.

*N.Q.T.*

## Bài 8/152

*Cho tứ diện $ABCD$ có các cạnh $AB = a_1$, $CD = b_1$, $AC = a_2$, $BD = b_2$, $AD = a_3$ và $BC = b_3$. Gọi các khoảng cách từ tâm $I$ hình cầu nội tiếp tứ diện đến các cạnh $a_i$ và $b_i$ tương ứng là $h_i$ và $d_i$ ($i = 1, 2, 3$). $V$ là thể tích tứ diện này. Chứng minh bất đẳng thức:*

$$a_1 b_1(h_1 + d_1) + a_2 b_2(h_2 + d_2) + a_3 b_3(h_3 + d_3) \ge 18V.$$

**Lời giải:** Kéo dài $AI$ cắt mặt phẳng $(BCD)$ tại $I'$. Gọi $M$ là giao điểm của $(AI'D)$ với $BC$. Hạ $BB_1 \perp (AMD)$ và $CC_1 \perp (AMD)$. Ta có $BM \ge BB_1$ và $CM \ge CC_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-08-bai-8-152.svg' | relative_url }}" alt="Hình vẽ Bài 8/152: Tứ diện ABCD với tâm hình cầu nội tiếp I">
</figure>

Suy ra:

$$BM + CM \ge BB_1 + CC_1 \Leftrightarrow b_3 \ge BB_1 + CC_1. \tag{*}$$

Dấu «$=$» xảy ra khi và chỉ khi $BC \perp (AMD)$. Điều này chỉ xảy ra khi $BC \perp AD$ và đường vuông góc chung của $BC$ và $AD$ đi qua $I$. Từ $(*)$ ta có:

$$\begin{aligned}
(*) &\Leftrightarrow b_3 \cdot S_{AID} \ge (BB_1 + CC_1) S_{AID} \\
&\Leftrightarrow b_3 \cdot S_{AID} \ge 3V_{IABD} + 3V_{IACD} \\
&\Leftrightarrow \frac{a_3 b_3 h_3}{2} \ge r(S_{ABD} + S_{ACD}) \tag{1}
\end{aligned}$$

($r$ là bán kính hình cầu nội tiếp).

Một cách tương tự ta cũng chứng minh được:

$$\frac{a_1 b_1 h_1}{2} \ge r(S_{ABC} + S_{ABD}), \tag{2}$$

$$\frac{a_2 b_2 h_2}{2} \ge r(S_{ACB} + S_{ACD}), \tag{3}$$

$$\frac{a_1 b_1 d_1}{2} \ge r(S_{CDA} + S_{CDB}), \tag{4}$$

$$\frac{a_2 b_2 d_2}{2} \ge r(S_{BDA} + S_{BDC}), \tag{5}$$

$$\frac{a_3 b_3 d_3}{2} \ge r(S_{BCA} + S_{BCD}). \tag{6}$$

Cộng vế với vế 6 bất đẳng thức trên ta được:

$$\frac{a_1 b_1(h_1 + d_1) + a_2 b_2(h_2 + d_2) + a_3 b_3(h_3 + d_3)}{2} \ge 3r(S_{ABC} + S_{BCD} + S_{CDA} + S_{ADB})$$

$$\Leftrightarrow a_1 b_1(h_1 + d_1) + a_2 b_2(h_2 + d_2) + a_3 b_3(h_3 + d_3) \ge 18V. \tag{7}$$

Dấu đẳng thức ở bất đẳng thức $(7)$ xảy ra khi và chỉ khi có dấu đẳng thức ở đồng thời $(1), (2), (3), (4), (5)$ và $(6)$. Điều cuối cùng xảy ra khi và chỉ khi $BC \perp AD$, $AB \perp CD$, $AC \perp BD$ và đường vuông góc chung của các cặp cạnh này đi qua $I$. Dễ dàng chứng minh được rằng điều kiện cần và đủ để xảy ra điều này là tứ diện $ABCD$ là tứ diện đều. Vậy dấu đẳng thức ở bất đẳng thức $(7)$ xảy ra khi và chỉ khi tứ diện $ABCD$ là tứ diện đều.

*Nhận xét:* Các lời giải gửi tới đều không hoàn chỉnh. Bạn Bùi Thanh An (12CT Phan Bội Châu, Nghệ Tĩnh) đã sử dụng một kết quả không có trong sách giáo khoa mà không chứng minh. — *N.K.M.*

## Bài 9/152

*Chứng minh rằng tổng các góc phẳng tại đỉnh bất kỳ của tứ diện bằng $180^\circ$ khi và chỉ khi các mặt của tứ diện là những tam giác bằng nhau.*

**Lời giải:** Cắt tứ diện $ABCD$ theo các cạnh $AB, AC$ và $AD$, rồi mở các mặt bên $BAC, CAD, DAB$ ra và trải chúng xuống mặt phẳng của mặt $BCD$ ta được các tam giác $BA_1C$, $CA_2D$, $DA_3B$ (xem hình vẽ). Ta có: $BA_1 = BA_3$, $CA_1 = CA_2$, $DA_2 = DA_3$ $(*)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-09-bai-9-152.svg' | relative_url }}" alt="Hình vẽ Bài 9/152: Trải phẳng tứ diện ABCD thành tam giác A1A2A3">
</figure>

**a) Điều kiện cần:** Ta phải chứng minh $\triangle BA_1C = \triangle DBA_3 = \triangle A_2CD = \triangle BDC$ xuất phát từ giả thiết tổng các góc phẳng tại 1 đỉnh bất kỳ của tứ diện $ABCD$ bằng $180^\circ$. Thật vậy, do các góc $\widehat{A_3BD}$, $\widehat{DBC}$, $\widehat{CBA_1}$ — là các góc phẳng tại đỉnh $B$ của tứ diện $ABCD$ — có tổng bằng $180^\circ$ nên 3 điểm $A_1, B, A_3$ thẳng hàng và từ $(*)$ suy ra $B$ là điểm giữa của $A_1 A_3$. Một cách tương tự, ta cũng có $A_3, D, A_2$ thẳng hàng và $D$ là điểm giữa của $A_3 A_2$; $A_2, C, A_1$ thẳng hàng và $C$ là điểm giữa của $A_2 A_1$. Từ đây dễ dàng suy ra điều cần chứng minh.

**b) Điều kiện đủ:** Ta phải chứng minh tổng các góc phẳng tại 1 đỉnh bất kỳ của tứ diện $ABCD$ bằng $180^\circ$ xuất phát từ giả thiết $\triangle BA_1C = \triangle DBA_3 = \triangle A_2CD = \triangle BDC$. Thật vậy, do $\triangle DBA_3 = \triangle A_2CD$ và $DA_2 = DA_3$ suy ra $\widehat{A_2CD} = \widehat{DBA_3}$. Do $\triangle A_2CD = \triangle BDC$ và 2 tam giác này có cạnh $CD$ chung nên suy ra $\widehat{CA_2D} = \widehat{DBC}$. Do $\triangle BA_1C = \triangle A_2CD$ và $CA_1 = CA_2$ nên suy ra $\widehat{CDA_2} = \widehat{CBA_1}$.

Từ đó suy ra các góc $\widehat{DBA_3}$, $\widehat{DBC}$, $\widehat{CBA_1}$ — là các góc phẳng tại đỉnh $B$ của tứ diện $ABCD$ — có tổng bằng tổng của các góc $\widehat{A_2CD}$, $\widehat{CA_2D}$, $\widehat{CDA_2}$ — là các góc trong của $\triangle A_2CD$. Vậy tổng các góc phẳng tại đỉnh $B$ của tứ diện $ABCD$ bằng $180^\circ$. Một cách tương tự ta cũng sẽ có tổng các góc phẳng tại mỗi đỉnh $A, C, D$ bằng $180^\circ$.

*Nhận xét:* Tất cả các bài giải gửi tới (trừ bài giải của Lê Hữu Hùng, 12A1 PTTH Lam Sơn – Thanh Hóa, chỉ chứng minh điều kiện cần) đều đúng, nhưng nhiều bạn chưa phân biệt rõ điều kiện cần và điều kiện đủ. — *N.K.M.*

## Bài 10/152

*Giả sử có $n$ ngôi nhà và một nhà máy điện. Hỏi có bao nhiêu cách mắc điện tới các ngôi nhà sao cho nhà nào cũng có điện, nhưng nếu bỏ đi một đoạn dây điện tùy ý, sẽ có nhà bị ngắt điện.*

**Lời giải:** Giả sử $A_1, \dots, A_n$ là các ngôi nhà của ta và $A_{n+1}$ là nhà máy điện. Như vậy nếu ta mắc điện sao cho mỗi nhà chỉ nhận điện từ nhiều nhất là một nhà khác, thì bao giờ cũng có một ngôi nhà $A_i$ ($i \le n$) chỉ được nối với đúng một nhà khác — chẳng hạn nếu ta xuất phát từ nhà máy điện, đi theo đường dây điện, thì ta sẽ đến một trong những ngôi nhà cuối cùng như vậy.

Bây giờ ta đem ứng một cách mắc điện với một bộ $(j_1, j_2, \dots, j_{n-1})$ theo qui tắc sau:

1. Trong các ngôi nhà ở cuối đường dây điện gọi $A_{i_1}$ là ngôi nhà có chỉ số nhỏ nhất. Chỉ số của ngôi nhà được nối với $A_{i_1}$ (chỉ có đúng một ngôi nhà như thế) được đặt là $j_1$.
2. Đem bỏ đi ngôi nhà $A_{i_1}$, gọi $A_{i_2}$ là ngôi nhà có chỉ số nhỏ nhất trong các ngôi nhà ở cuối đường dây. Đặt chỉ số của ngôi nhà được nối với $A_{i_2}$ là $j_2$. Giả sử ta có chỉ số $j_t$ rồi thì $j_{t+1}$ là chỉ số của ngôi nhà được nối với ngôi nhà $A_{i_{t+1}}$, là ngôi nhà có chỉ số nhỏ nhất trong tất cả các ngôi nhà ở cuối đường dây.

Như vậy thì với mỗi cách mắc điện ta có được một bộ $(j_1, j_2, \dots, j_{n-1})$ với $1 \le j_t \le n + 1$ ($t = 1, 2, \dots, n - 1$) được xác định một cách duy nhất. Ta thấy dễ dàng rằng:

$$\left.\begin{aligned}
i_1 &= \min\left(\{1, 2, \dots, n\} \setminus \{j_1, j_2, \dots, j_{n-1}\}\right) \\
i_2 &= \min\left(\{1, 2, \dots, n\} \setminus \{i_1, j_2, \dots, j_{n-1}\}\right) \\
&\dots \\
i_{n-1} &= \min\left(\{1, 2, \dots, n\} \setminus \{i_1, i_2, \dots, i_{n-2}, j_{n-1}\}\right)
\end{aligned}\right\} \tag{*}$$

Qua $(*)$ ta thấy ngay là ứng với hai cách mắc điện khác nhau là hai bộ $(j_1, j_2, \dots, j_{n-1})$ khác nhau.

Như vậy ta có số các cách mắc điện có thể $\le (n + 1)^{n-1}$. Mặt khác ta có thể xây dựng từ một bộ $(j_1, j_2, \dots, j_{n-1})$ cho trước một cách mắc điện tương ứng. Thực vậy nếu có một bộ $(j_1, j_2, \dots, j_{n-1})$ thì ta xác định một bộ $(i_1, i_2, \dots, i_{n-1})$ tương ứng bởi $(*)$. Ngoài ra đặt $j_n = n + 1$ và $i_n = \min\left(\{1, 2, \dots, n\} \setminus \{i_1, i_2, \dots, i_{n-1}\}\right)$. Ta cho nối dây từ nhà $A_{j_t}$ sang nhà $A_{i_t}$ ($t = 1, 2, \dots, n$) và kí hiệu ở trên sơ đồ các nhà bằng một véctơ đi từ điểm $A_{j_t}$ sang $A_{i_t}$ tương ứng. Cách mắc điện này thực hiện được và thấy:

- (a) Mỗi nhà có nhiều nhất là một véctơ dẫn đến nó.
- (b) Không tồn tại $s \le t$ để có $j_t = i_s$.

Bây giờ ta chứng minh rằng trên hệ thống dây mắc không tồn tại một vòng kín (các cạnh không xét hướng). Thực vậy nếu ta có điều ngược lại. Có thể giả thiết rằng $j_t$ là chỉ số nhỏ nhất mà khi nối $A_{j_t}$ với $A_{i_t}$ thì xuất hiện chu trình $C$. Từ (b) suy ra là $A_{j_t}$ dẫn sang 2 nhà bên cạnh nó ở trên $C$ (tức là theo chiều véctơ dẫn đi từ $A_{j_t}$ sang hai nhà bên cạnh). Nếu đi theo chiều từ $A_{j_t}$ theo 2 cạnh véctơ, ta dẫn đến một nhà $A_y$ nào đó nhận điện từ 2 nhà bên cạnh (tức là 2 véctơ dẫn đến nó). Điều này mâu thuẫn với (a).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-10-bai-10-152.svg' | relative_url }}" alt="Hình vẽ Bài 10/152: Chu trình có hướng C dẫn đến mâu thuẫn tại đỉnh Ay">
</figure>

Cuối cùng ta phải chỉ ra là từ nhà máy điện có thể tới mỗi nhà tùy ý. Chú ý rằng hệ thống của ta có $n$ đoạn dây dẫn. Giả sử rằng nếu nó chia thành khu vực $s$ và $t$ nhà không được nối với nhau bởi đoạn dây nào thì bằng quá trình đếm các nhà ở cuối đường dây và lần lượt vứt bỏ chúng, thì ta thấy số lượng dây ở trong mỗi cụm $\le s - 1$ và $\le t - 1$ tương ứng. Suy ra tổng số dây $\le s + t - 2 = n - 1$, vô lý. Suy ra $(n + 1)^{n-1}$ không lớn hơn số các cách mắc điện.

Vậy ta có tất cả $(n + 1)^{n-1}$ cách mắc điện khác nhau.

*Nhận xét:* Tòa soạn không nhận được bài giải nào cho bài toán này. — *V.Đ.H.*

## Bài 11/152

*Tìm các số $a, b, c$ trong các số từ $1$ đến $9$ thỏa mãn đẳng thức:*

$$\overline{aab} \cdot 2a = \overline{cca} \cdot (a - 1).$$

**Lời giải:** Các bạn Nguyễn Quang Minh (Hải Phòng), Hoàng Nhật Ngọc Anh (Hậu Giang), Phạm Xuân Du (Nam Định), Hoàng Long (Hải Phòng) và Lê Thị Hường (Thanh Hóa) có lời giải đúng. Sau đây là bài giải của bạn Hường (PTCS Đông Vệ, Thanh Hóa).

Từ giả thiết ta suy ra $a \ne 1$ và

$$(110a + b) \cdot 2a = (110c + a)(a - 1)$$

hay

$$2ab - a(a - 1) = 110\left[c(a - 1) - 2a^2\right].$$

Do đó $2ab - a(a - 1) \mathrel{\vdots} 110$.

Nhưng do

$$-a(a - 1) < 2ab - a(a - 1) = -(a - b)^2 + b^2 + a < b^2 + a$$

nên

$$-72 < 2ab - a(a - 1) < 81 + 9 = 90.$$

Vậy $2ab - a(a - 1) = 0$.

Do $a \ne 0$ nên $2b - a + 1 = 0$; $a = 2b + 1$ là số lẻ; đồng thời phải có $c(a - 1) - 2a^2 = 0$. Từ đó suy ra

$$c = \frac{2a^2}{a - 1} = 2(a + 1) + \frac{2}{a - 1}.$$

Vậy $a - 1$ là số tự nhiên là ước của $2$ và chẵn. Ta có $a - 1 = 2$ suy ra $a = 3$; $c = 9$; $b = 1$.

*N.Q.T.*

## Bài 12/152

*Cho tam giác $ABC$. Gọi $A_1, B_1, C_1$ là các tiếp điểm của các đường tròn bàng tiếp trong các góc $A, B, C$ tương ứng với các cạnh $BC, CA$ và $AB$. Chứng minh rằng, nếu $AA_1 = BB_1 = CC_1$ thì tam giác $ABC$ đều.*

**Lời giải** *(của Lê Thị Hường, lớp 8A PTCS Đông Vệ, Thanh Hóa)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-11-bai-12-152.svg' | relative_url }}" alt="Hình vẽ Bài 12/152: Tam giác ABC và đường tròn bàng tiếp trong góc B">
</figure>

Gọi $p$ là nửa chu vi $\triangle ABC$. Xét vòng tròn bàng tiếp trong một góc bất kỳ của $\triangle ABC$, chẳng hạn góc $B$. Gọi $M$ và $M_1$ lần lượt là tiếp điểm của vòng tròn này với các cạnh $BC$ và $BA$. Ta có $CB_1 = CM$ và $AB_1 = AM_1$, suy ra:

$$2p = AB + BC + CA = AB + AM_1 + BC + CM = BM_1 + BM. \tag{*}$$

Nhưng do $BM_1 = BM$ nên từ $(*)$ ta có $BM = BM_1 = p$.

Gọi $N$ là tiếp điểm của vòng tròn bàng tiếp trong góc $C$ với cạnh $BC$. Khi đó ta có $BM = CN$ (vì cùng bằng $p$). Suy ra $BN = CM$. Nhưng do $BN = BC_1$ và $CM = CB_1$ nên $BC_1 = CB_1$.

Xét 2 tam giác $BCC_1$ và $CBB_1$ ta có:

- $BC$ chung,
- $BC_1 = CB_1$ (theo chứng minh trên),
- $BB_1 = CC_1$ (theo giả thiết).

Do vậy $\triangle BCC_1 = \triangle CBB_1$ (c.c.c). Suy ra $\widehat{B} = \widehat{C}$.

Một cách tương tự ta cũng sẽ chứng minh được $\widehat{A} = \widehat{B}$.

Từ đó suy ra $\triangle ABC$ là tam giác đều (đ.p.c.m.).

*Nhận xét:* Các bạn Hoàng Long, Nguyễn Quang Minh (8A PTCS Hồng Bàng, Hải Phòng), Phạm Xuân Du (8CT Trần Đăng Ninh, Nam Định, Hà Nam Ninh) và Nguyễn Lê Dũng (9CT PTCS Trần Quốc Toản, Nha Trang) cũng có lời giải đúng. — *N.K.M.*
