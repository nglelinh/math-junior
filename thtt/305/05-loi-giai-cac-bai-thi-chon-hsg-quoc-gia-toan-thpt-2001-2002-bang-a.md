---
layout: thtt_article
title: "Lời giải các bài thi chọn học sinh giỏi quốc gia môn Toán THPT năm học 2001–2002 (Bảng A)"
slug: "05-loi-giai-cac-bai-thi-chon-hsg-quoc-gia-toan-thpt-2001-2002-bang-a"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học Phổ thông)"
issue: 305
month: "11"
year: 2002
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/305/05-loi-giai-cac-bai-thi-chon-hsg-quoc-gia-toan-thpt-2001-2002-bang-a/
---

## Bài 1

*Giải phương trình:*
$$\sqrt{4 - 3\sqrt{10 - 3x}} = x - 2.$$

**Lời giải.** Tập xác định của phương trình là $X = \left[\dfrac{74}{27};\; \dfrac{10}{3}\right]$.

Trên $X$, phương trình tương đương với:
$$\begin{aligned}
4 - 3\sqrt{10 - 3x} = x^2 - 4x + 4 &\iff 9(10 - 3x) = x^2(4 - x)^2 \\
&\iff x^4 - 8x^3 + 16x^2 + 27x - 90 = 0 \\
&\iff (x - 3)(x + 2)(x^2 - 7x + 15) = 0 \\
&\iff x = 3
\end{aligned}$$
(do $x^2 - 7x + 15 > 0\;\forall x \in \mathbb{R}$ và $x + 2 > 0\;\forall x \in X$).

Vậy phương trình có duy nhất nghiệm $x = 3$.

## Bài 2

*Trong mặt phẳng, cho tam giác $ABC$ cân tại $A$. Xét đường tròn $(O)$ thay đổi đi qua $A$, không tiếp xúc với các đường thẳng $AB, AC$ và có tâm $O$ nằm trên đường thẳng $BC$. Gọi $M, N$ tương ứng là giao điểm thứ hai của đường tròn $(O)$ với các đường thẳng $AB, AC$. Hãy tìm quỹ tích trực tâm $H$ của tam giác $AMN$.*

**Lời giải** *(Bạn đọc tự vẽ hình)*. Xét các trường hợp sau:

1. **Trường hợp 1:** $\widehat{A} = 90^\circ$. Dễ thấy quỹ tích của $H$ là tập $\{A\}$.

2. **Trường hợp 2:** $\widehat{A} \ne 90^\circ$.
   - *a) Phần thuận:* Lấy điểm $D$ đối xứng với $A$ qua $BC$. Vì $O \in BC$ nên $D \in (O)$. Hơn nữa, do $\triangle ABC$ cân tại $A$ nên $D$ là trung điểm của cung $MN$ không chứa $A$. Gọi $E$ là điểm xuyên tâm đối của $D$, ta có $AE \parallel BC$ và $DE \perp MN$. Lấy điểm $K$ đối xứng với $D$ qua $MN$, ta có $K \in DE$.

     Gọi $G$ là giao điểm thứ hai của đường thẳng $AH$ với $(O)$. Do $H$ là trực tâm $\triangle AMN$ nên $H$ và $G$ đối xứng với nhau qua $MN$. Suy ra $GD$ và $HK$ đối xứng với nhau qua $MN$ $(*)$.

     Vì $AG \parallel ED$ (cùng vuông góc với $MN$) và $A, G, D, E \in (O)$ nên $GD$ và $AE$ đối xứng với nhau qua đường trung trực $l$ của $DE$ $(**)$.

     Vì $MN \parallel l$ (cùng vuông góc với $DE$) nên từ $(*)$ và $(**)$ suy ra $HK \parallel AE$, dẫn tới $HK \parallel BC \qquad (1)$.

     Gọi $I$ là trung điểm $MN$, ta có $DI = DN\sin\dfrac{A}{2}$. Áp dụng định lí hàm số sin cho $\triangle DEN$, ta được $DN = 2DO\sin\dfrac{A}{2}$. Suy ra $DI = 2DO\sin^2\dfrac{A}{2}$, do đó:
     $$\frac{DK}{DO} = \frac{2DI}{DO} = 4\sin^2\frac{A}{2} \qquad (2).$$

     Từ $(1)$ và $(2)$, lưu ý $\overrightarrow{DK}$ cùng hướng $\overrightarrow{DO}$, suy ra đường thẳng $HK$ là ảnh của đường thẳng $BC$ qua phép vị tự tâm $D$ tỉ số $4\sin^2\dfrac{A}{2}$. Nói cách khác, $H$ thuộc đường thẳng $d$ — ảnh của đường thẳng $BC$ qua phép vị tự tâm $D$ tỉ số $4\sin^2\dfrac{A}{2}$.

   - *b) Phần đảo:* Lấy điểm $H$ bất kì thuộc $d$. Từ $D$ kẻ đường thẳng song song với $AH$ cắt $BC$ tại $O$. Vẽ đường tròn $(O)$ tâm $O$ bán kính $OA$. Dễ thấy nếu $H \notin \{H_1, H_2\}$, với $H_1, H_2$ là các điểm trên $d$ sao cho $DH_1 \perp DB$ và $DH_2 \perp DC$, thì $(O)$ cắt lại $AB, AC$ tương ứng tại $M, N$.

     Giả sử $H \notin \{H_1, H_2\}$. Khi đó ta có $\triangle AMN$. Vì $AD$ là phân giác góc $\widehat{MAN}$ nên $OD$ là trung trực của $MN$, suy ra $AH \perp MN$. Do đó nếu $H'$ là trực tâm $\triangle AMN$ thì $H' \in AH$. Theo lập luận phần thuận thì $H' \in d$. Suy ra $H' \equiv H$, tức $H$ là trực tâm $\triangle AMN$.

   - *c) Kết luận:* Quỹ tích điểm $H$ là tập $d \setminus \{H_1, H_2\}$ được xác định như trên.

## Bài 3

*Cho các số nguyên dương $m, n$ với $m < 2001$, $n < 2002$. Cho $2001 \times 2002$ số thực đôi một khác nhau. Điền các số đã cho vào các ô vuông con của bảng ô vuông kích thước $2001 \times 2002$ (gồm $2001$ hàng và $2002$ cột) sao cho mỗi số được điền vào một ô và mỗi ô được điền một số. Ta gọi một ô vuông con của bảng là ô "xấu" nếu số nằm trong ô đó bé hơn ít nhất $m$ số nằm cùng cột với nó và đồng thời bé hơn ít nhất $n$ số nằm cùng hàng với nó.*

*Với mỗi cách điền số nói trên, gọi $s$ là số ô "xấu" của bảng số nhận được. Hãy tìm giá trị nhỏ nhất của $s$.*

**Lời giải.** Ta giải bài toán tổng quát khi thay $2001$ bởi $p$ và $2002$ bởi $q$. Bằng quy nạp theo $p + q$, ta chứng minh:
$$s \ge (p - m)(q - n) \qquad (*).$$

Dễ dàng kiểm tra $(*)$ đúng với $p + q = 2; 3; 4$. Giả sử $(*)$ đúng với mọi bảng $p \times q$ có $p + q = k$. Xét bảng $p \times q$ với $p + q = k + 1$. Nếu $m = p$ hoặc $n = q$ thì $(*)$ hiển nhiên đúng.

Xét trường hợp $m < p$ và $n < q$. Gọi một ô là ô "xấu theo hàng" ("xấu theo cột") nếu số trong ô đó bé hơn ít nhất $n$ số cùng hàng (tương ứng $m$ số cùng cột). Mỗi hàng có $q - n$ ô xấu theo hàng, mỗi cột có $p - m$ ô xấu theo cột.

Nếu mọi ô xấu theo hàng cũng đồng thời xấu theo cột và ngược lại thì $s = (p - m)(q - n)$, có điều phải chứng minh. Giả sử tồn tại các ô chỉ xấu theo hàng (không theo cột) hoặc chỉ xấu theo cột (không theo hàng). Gọi $a$ là số nhỏ nhất trong tất cả các số nằm ở các ô như vậy. Không mất tổng quát, giả sử ô chứa $a$ là ô "xấu theo hàng". Khi đó cả $(p - m)$ ô "xấu theo cột" của cột chứa $a$ đều đồng thời là $(p - m)$ ô "xấu" của bảng. Bỏ cột chứa $a$, ta thu được bảng $p \times (q - 1)$ mà mỗi ô "xấu" của bảng này cũng là ô "xấu" của bảng $p \times q$. Do $p + (q - 1) = k$, theo giả thiết quy nạp bảng $p \times (q - 1)$ có ít nhất $(p - m)(q - 1 - n)$ ô xấu. Do đó số ô xấu của bảng $p \times q$ không ít hơn:
$$(p - m)(q - 1 - n) + (p - m) = (p - m)(q - n).$$
Theo nguyên lí quy nạp, $(*)$ được chứng minh.

*Chỉ ra dấu bằng:* Sắp xếp $p \times q$ số theo thứ tự tăng dần rồi điền lần lượt vào các ô theo quy tắc từ trên xuống dưới, từ trái qua phải. Dễ thấy bảng số nhận được có đúng $(p - m)(q - n)$ ô "xấu".

Vậy $s_{\min} = (p - m)(q - n)$. Áp dụng cho bài đã ra: $s_{\min} = (2001 - m)(2002 - n)$.

## Bài 4

*Giả sử $a, b, c$ là các số thực sao cho đa thức $P(x) = x^3 + ax^2 + bx + c$ có ba nghiệm thực (không nhất thiết đôi một khác nhau). Chứng minh rằng:*
$$12ab + 27c \le 6a^3 + 10(a^2 - 2b)^{3/2}.$$
*Hỏi dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Viết lại bất đẳng thức cần chứng minh dưới dạng:
$$-6a(a^2 - 2b) \le -27c + 10(a^2 - 2b)^{3/2} \qquad (1).$$

Gọi $\alpha, \beta, \gamma$ là ba nghiệm thực của $P(x)$. Theo định lí Vi-ét ta có $\alpha + \beta + \gamma = -a$, $\alpha\beta\gamma = -c$ và $\alpha^2 + \beta^2 + \gamma^2 = (\alpha + \beta + \gamma)^2 - 2(\alpha\beta + \beta\gamma + \gamma\alpha) = a^2 - 2b$. Do đó:
$$(1) \iff 6(\alpha + \beta + \gamma)(\alpha^2 + \beta^2 + \gamma^2) \le 27\alpha\beta\gamma + 10(\alpha^2 + \beta^2 + \gamma^2)^{3/2} \qquad (2).$$

Tiếp theo, xem *Lời giải bài 4 Bảng B* (Tạp chí THTT số 304 tháng 10/2002, tr. 11).

## Bài 5

*Hãy tìm tất cả các số nguyên dương $n$ sao cho phương trình*
$$x + y + u + v = n\sqrt{xyuv}$$
*có nghiệm nguyên dương $x, y, u, v$.*

**Lời giải.** Với $x, y, u, v \in \mathbb{Z}^+$, phương trình tương đương với:
$$(x + y + u + v)^2 = n^2 xyuv \iff x^2 + 2(y + u + v)x + (y + u + v)^2 = n^2 xyuv \qquad (1).$$

Giả sử $n$ là số nguyên dương để $(1)$ có nghiệm nguyên dương. Chọn nghiệm $(x_0, y_0, u_0, v_0)$ có tổng $x_0 + y_0 + u_0 + v_0$ nhỏ nhất. Không mất tổng quát, giả sử $x_0 \ge y_0 \ge u_0 \ge v_0$. Dễ thấy:
- (i) $(y_0 + u_0 + v_0)^2$ chia hết cho $x_0$.
- (ii) $x_0$ là nghiệm nguyên dương của tam thức bậc hai:
  $$f(x) = x^2 - n^2 y_0 u_0 v_0 x + 2(y_0 + u_0 + v_0)x + (y_0 + u_0 + v_0)^2.$$

Theo định lí Vi-ét, ngoài nghiệm $x_0$, tam thức $f(x)$ còn có nghiệm nguyên dương $x_1 = \dfrac{(y_0 + u_0 + v_0)^2}{x_0}$. Điều này chứng tỏ $(x_1, y_0, u_0, v_0)$ cũng là một nghiệm nguyên dương của $(1)$. Do tính nhỏ nhất của $x_0 + y_0 + u_0 + v_0$, ta có:
$$x_1 \ge x_0 \ge y_0 \ge u_0 \ge v_0 \qquad (2).$$

Từ $(2)$, theo định lí về dấu tam thức bậc hai:
$$0 \le f(y_0) = y_0^2 - n^2 y_0^2 u_0 v_0 + 2(y_0 + u_0 + v_0)y_0 + (y_0 + u_0 + v_0)^2 \le 16y_0^2 - n^2 y_0^2 u_0 v_0.$$
Suy ra $n^2 y_0^2 u_0 v_0 \le 16y_0^2 \Rightarrow n^2 \le n^2 u_0 v_0 \le 16 \Rightarrow n \in \{1; 2; 3; 4\}$.

Kiểm tra trực tiếp:
- Với $n = 1$: có nghiệm $x = y = u = v = 4$.
- Với $n = 2$: có nghiệm $x = y = u = v = 2$.
- Với $n = 3$: có nghiệm $x = y = 1, u = v = 2$.
- Với $n = 4$: có nghiệm $x = y = u = v = 1$.

Vậy tất cả các giá trị nguyên dương $n$ cần tìm là $n \in \{1; 2; 3; 4\}$.

## Bài 6

*Xét phương trình:*
$$\frac{1}{x - 1} + \frac{1}{4x - 1} + \dots + \frac{1}{k^2 x - 1} + \dots + \frac{1}{n^2 x - 1} = \frac{1}{2},$$
*trong đó $n$ là tham số nguyên dương.*
*1. Chứng minh rằng với mỗi số nguyên dương $n$, phương trình nêu trên có duy nhất nghiệm lớn hơn $1$; kí hiệu nghiệm đó là $x_n$.*
*2. Chứng minh rằng dãy số $\{x_n\}$ có giới hạn bằng $4$ khi $n \to +\infty$.*

**Lời giải.** Viết lại phương trình dưới dạng:
$$-\frac{1}{2} + \frac{1}{x - 1} + \frac{1}{4x - 1} + \dots + \frac{1}{n^2 x - 1} = 0 \qquad (1).$$
Kí hiệu $f_n(x)$ là hàm số ở vế trái của $(1)$.

1. Với mỗi $n \in \mathbb{N}^*$, hàm $f_n(x)$ liên tục và nghịch biến trên $(1; +\infty)$. Hơn nữa $\lim_{x \to 1^+} f_n(x) = +\infty$ và $\lim_{x \to +\infty} f_n(x) = -\dfrac{1}{2}$. Do đó phương trình $(1)$ có duy nhất nghiệm $x_n > 1$.

2. Với mỗi $n \in \mathbb{N}^*$, ta có:
$$\begin{aligned}
f_n(4) &= -\frac{1}{2} + \frac{1}{2^2 - 1} + \frac{1}{4^2 - 1} + \dots + \frac{1}{(2k)^2 - 1} + \dots + \frac{1}{(2n)^2 - 1} \\
&= \frac{1}{2}\left(-1 + 1 - \frac{1}{3} + \frac{1}{3} - \frac{1}{5} + \dots + \frac{1}{2n - 1} - \frac{1}{2n + 1}\right) \\
&= \frac{-1}{2(2n + 1)} < 0 = f_n(x_n).
\end{aligned}$$
Do $f_n(x)$ nghịch biến trên $(1; +\infty)$, suy ra $x_n < 4\;\forall n \in \mathbb{N}^* \qquad (2)$.

Mặt khác, vì $f_n(x)$ khả vi trên $[x_n; 4]$, theo định lí Lagrange, tồn tại $t \in (x_n; 4)$ sao cho:
$$\frac{f_n(4) - f_n(x_n)}{4 - x_n} = f_n'(t) = \frac{-1}{(t - 1)^2} + \frac{-4}{(4t - 1)^2} + \dots + \frac{-n^2}{(n^2 t - 1)^2} < \frac{-1}{9} \quad \forall n \in \mathbb{N}^*.$$
Hay:
$$\frac{-1}{2(2n + 1)(4 - x_n)} < \frac{-1}{9} \implies x_n > 4 - \frac{9}{2(2n + 1)} \quad \forall n \in \mathbb{N}^* \qquad (3).$$

Từ $(2)$ và $(3)$ thu được:
$$4 - \frac{9}{2(2n + 1)} < x_n < 4 \quad \forall n \in \mathbb{N}^*.$$
Theo định lí kẹp về giới hạn dãy số, ta có $\lim_{n \to +\infty} x_n = 4$ (đpcm).
