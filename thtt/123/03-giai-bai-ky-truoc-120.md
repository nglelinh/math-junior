---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/120 – Bài 10/120)"
slug: "03-giai-bai-ky-truoc-120"
section: "Giải bài kỳ trước"
issue: 123
month: "1–2"
year: 1982
magazine_pages: "7–11"
lang: vi
permalink: /thtt/123/03-giai-bai-ky-truoc-120/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 123, tr. 7)</figcaption>
</figure>

## Bài 1/120

**Đề bài.** *Bốn bạn $A, B, C, D$ cùng đưa nhận xét về tính chất của một số nguyên dương cho trước. Mỗi bạn đưa ra ba mệnh đề về các tính chất đó, nhưng trong ba mệnh đề đó có ít nhất một mệnh đề đúng và ít nhất một mệnh đề sai.*

*Bạn $A$ nhận xét:*
- *Số đó chia hết cho $4$.*
- *Số đó chia hết cho $9$.*
- *$11$ lần số đó nhỏ hơn $1000$.*

*Bạn $B$ nhận xét:*
- *Số đó chia hết cho $10$.*
- *Số đó lớn hơn $100$.*
- *$12$ lần số đó lớn hơn $1000$.*

*Bạn $C$ nhận xét:*
- *Đó là một số nguyên tố.*
- *Số đó chia hết cho $7$.*
- *Số đó nhỏ hơn $20$.*

*Bạn $D$ nhận xét:*
- *Số đó không chia hết cho $7$.*
- *Số đó nhỏ hơn $12$.*
- *$5$ lần số đó nhỏ hơn $70$.*

*Hỏi số đó là số nào?*

**Lời giải** *(của Hồ Tiến Đạt, 8A Chu Văn An, Hà Nội).* Gọi số cần tìm là $a$. Kí hiệu các mệnh đề do $A, B, C, D$ đưa ra theo thứ tự tương ứng là $A_1, A_2, A_3$; $B_1, B_2, B_3$; $C_1, C_2, C_3$; $D_1, D_2, D_3$. Ta thấy rằng:

Nếu $D_2$ đúng ($a < 12$) thì $D_3$ cũng đúng $\Rightarrow D_1$ sai, tức là $a \;\vdots\; 7 \Rightarrow a = 7$. Song khi đó cả ba mệnh đề $B$ đưa ra đều sai. Vậy $D_2$ sai, tức $a \geqslant 12$.

Cả ba mệnh đề $B$ đưa ra đều sai nếu $a = 12$ hoặc $a = 13$. Vậy $D_3$ sai. $D_2$ và $D_3$ sai nên $D_1$ đúng, tức $a$ không chia hết cho $7$.

Ta đã có $C_2$ sai. Nếu $C_3$ đúng thì do $D_2$ sai nên cả ba mệnh đề $B$ đưa ra đều sai. Vậy $C_3$ sai và do đó $C_1$ đúng, tức $a$ là số nguyên tố.

$A_1$ và $A_2$ đều sai nên $A_3$ đúng, suy ra $a < 91$.

Vì $A_3$ và $C_1$ đúng nên $B_1$ và $B_2$ sai. Vậy $B_3$ đúng, suy ra $a > 83$.

Kết hợp các kết luận trên ta tìm được $a = 89$.

*Nhận xét:* Các bạn *Phạm Xuân Hải* (8A Chu Văn An, Hà Nội), *Trần Kỳ Phúc* (11A Quang Trung, Qui Nhơn) và một số bạn khác cũng giải tương tự như cách giải trên.

*N.K.M.*

## Bài 2/120

**Đề bài.** *Chứng minh rằng*

$$1936^{1982} + 44^{1982} + 1 \;\vdots\; 1981.$$

**Lời giải.** Bằng nhiều cách chứng minh khác nhau, đa số các bạn tham gia giải bài này đã có lời giải đúng. Xin nêu cách giải của bạn *Nguyễn Thanh Dương* (lớp 11/1 trường Phan Châu Trinh, Đà Nẵng) và một số bạn cùng lớp.

Đặt $A = 1936^{1982} + 44^{1982} + 1$, thế thì

$$A = 44^{2 \cdot 1982} + 44^{1982} + 1 = 44^{3a+1} + 44^{3b+2} + 1$$

(ở đây $a = 1321,\; b = 660$).

Để ý rằng $44^3 \equiv 1 \pmod{1981}$, do $44^3 - 1 = (44 - 1) \times (44^2 + 44 + 1) = 43 \cdot 1981$. Vậy có thể viết

$$\begin{aligned}
A &= (1981k + 1)44 + (1981l + 1)44^2 + 1 \\
&= 1981q + 44^2 + 44 + 1 \\
&= 1981q + 1981 = 1981(q + 1)
\end{aligned}$$

(ở đây $k$ và $l$ là hai số nguyên thích hợp và $q = 44k + 44^2 l$).

Vậy $A \;\vdots\; 1981$.

*Nhận xét:* Với cách giải cơ bản như trên, dễ dàng giải được bài toán tổng quát:

«Chứng minh rằng $m^{2n} + m^n + 1$ chia hết cho $m^2 + m + 1$, với $m$ và $n$ là các số nguyên dương và $n$ không chia hết cho $3$.»

Các bạn *Trần Tiến Đạt* (8A Chu Văn An, Hà Nội) và *Nguyễn Hoành Cường* (10B Trưng Vương, Qui Nhơn) đã giải bài toán tổng quát, nhưng giải bằng đường lối khác.

*P.Q.G.*

## Bài 3/120

**Đề bài.** *Chứng minh rằng nếu $a, b, c$ là ba cạnh của một tam giác thì*

$$a^3 + b^3 + c^3 - 3abc \geqslant a(b - c)^2 + b(c - a)^2 + c(a - b)^2.$$

*Khi nào xảy ra đẳng thức?*

**Lời giải** *(của Đỗ Quang Đại và Phạm Thanh Phương — lớp 10 chuyên toán trường ĐHSP 1 Hà Nội).* Ta có:

$$\begin{aligned}
a^3 + b^3 + c^3 - 3abc &= (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) \\
&= (a + b + c) \cdot \frac{1}{2}\left[(a^2 - 2ab + b^2) + (b^2 - 2bc + c^2) + (c^2 - 2ca + a^2)\right] \\
&= \frac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right].
\end{aligned}$$

Vì $a, b, c$ là ba cạnh của một tam giác nên $\frac{1}{2}(a + b + c)$ lớn hơn mỗi cạnh $a, b, c$. Vậy ta có

$$\frac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \geqslant a(b - c)^2 + b(c - a)^2 + c(a - b)^2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$, tức là khi tam giác đã cho là tam giác đều.

Các bạn *Nguyễn Thanh Dương* (lớp 11/1 trường Phan Châu Trinh, Đà Nẵng) và *Nguyễn Trọng Tuấn* (lớp 12C trường An Khê, Gia Lai – Kon Tum) cũng có lời giải tốt.

*N.K.M.*

## Bài 4/120

**Đề bài.** *Xác định các số dương $A, B, C$ sao cho*

$$f(x) = Ax^5 + Bx^3 + Cx$$

*có giá trị nguyên với mọi $x$ nguyên, và $f(1), f(2), f(3)$ có giá trị nhỏ nhất.*

**Lời giải.** Do $A, B, C$ dương và $f(x)$ có giá trị nguyên khi $x$ nguyên, nên $f(1), f(2), f(3)$ phải là những số nguyên dương. Ta có

$$\begin{aligned}
f(1) &= A + B + C, \\
f(2) &= 32A + 8B + 2C, \\
f(3) &= 243A + 27B + 3C.
\end{aligned}$$

Có thể coi đây là hệ phương trình đối với các ẩn $A, B, C$. Từ hai phương trình đầu, suy ra

$$30A + 6B = f(2) - 2f(1), \tag{1}$$

sau đó tiếp tục giải hệ, ta được

$$\begin{aligned}
A &= \frac{1}{120}\left[f(3) - 4f(2) + 5f(1)\right], \tag{2} \\
B &= \frac{1}{24}\left[-f(3) + 8f(2) - 13f(1)\right], \tag{3} \\
C &= \frac{1}{30}\left[f(3) - 9f(2) + 45f(1)\right]. \tag{4}
\end{aligned}$$

Vì $f(1)$ nguyên dương, nên

$$f(1) \geqslant 1. \tag{*}$$

Từ $(1)$, do $A$ và $B$ dương, $f(2)$ và $f(1)$ nguyên dương, suy ra $f(2) - 2f(1) \geqslant 1$, do đó

$$f(2) \geqslant 3. \tag{**}$$

Từ $(2)$ suy ra

$$f(3) = 120A + 4f(2) - 5f(1) = 120A + 4\left[f(2) - 2f(1)\right] + 3f(1).$$

Vậy $f(3) > 4\left[f(2) - 2f(1)\right] + 3f(1) \geqslant 4 + 3$, do đó

$$f(3) \geqslant 8. \tag{***}$$

Thành thử với $A, B, C$ dương và $f(x)$ nguyên khi $x$ nguyên, ta phải có các bất đẳng thức $(*)$, $(**)$, $(***)$ (điều kiện cần).

Nếu lấy $f(1) = 1,\; f(2) = 3,\; f(3) = 8$, thì từ $(2), (3), (4)$, suy ra

$$A = \frac{1}{120}, \qquad B = \frac{1}{8}, \qquad C = \frac{13}{15}. \tag{5}$$

Ta hãy chứng tỏ rằng với các giá trị $(5)$ của $A, B, C$, thì $f(x)$ nguyên khi $x$ nguyên (điều kiện đủ).

Quả vậy, khi đó ta có

$$f(x) = \frac{x^5}{120} + \frac{x^3}{8} + \frac{13x}{15} = \frac{1}{120}\left[x(x^2 - 1)(x^2 - 4)\right] + \frac{1}{6}\left[x(x^2 - 1)\right] + x. \tag{6}$$

Có thể chứng minh dễ dàng rằng tích của ba số nguyên liên tiếp chia hết cho $6$, và tích của năm số nguyên liên tiếp chia hết cho $120$. Ta có

$$x(x^2 - 1) = (x - 1)x(x + 1)$$

là tích của ba số nguyên liên tiếp khi $x$ nguyên và

$$x(x^2 - 1)(x^2 - 4) = (x - 2)(x - 1)x(x + 1)(x + 2)$$

là tích của năm số nguyên liên tiếp khi $x$ nguyên, từ đó suy ra rằng đa thức $(6)$ có giá trị nguyên với mọi $x$ nguyên.

*Nhận xét:* Đây là một bài toán kết hợp giữa «Số học» và «Đại số». Sai lầm của nhiều bạn là:

1. Chưa thấm rõ điều kiện của bài toán (có những bạn, sau hồi lập luận phức tạp, đi đến kết luận $A = B = C = 0$!!!).
2. Nhiều bạn có ý hay trong việc chứng minh điều kiện cần (điển hình: bạn *Trần Văn Tin* — 11A Thuận An, Thanh Hóa), nhưng thiếu quan tâm đến điều kiện đủ.
3. Bạn *Nguyễn Văn Minh* (11/1 Phan Châu Trinh, Đà Nẵng) đã đưa ra lời giải hợp lý nhất trong các bài giải gửi đến tòa soạn. Bạn *Trần Tuấn Hiệp* (11CT ĐHSP 1 Hà Nội) đã gửi một lời giải rất chặt chẽ, nhưng quá cầu kỳ (sử dụng đến định lý Fecma nhỏ).

## Bài 5/120

**Đề bài.** *a) Giả sử $|a_i| \leqslant 1$ ($i = 1, 2, \ldots, n$). Chứng minh rằng*

$$(1 + a_1)(1 + a_2)\cdots(1 + a_n) + (1 - a_1)(1 - a_2)\cdots(1 - a_n) \leqslant 2^n.$$

*b) Giả sử $0 \leqslant x_i \leqslant 1$ ($i = 1, 2, \ldots, n$) và $0 \leqslant y_j \leqslant 1$ ($j = 1, 2, \ldots, m$). Chứng minh rằng*

$$(1 + x_1)\cdots(1 + x_n)(1 - y_1)\cdots(1 - y_m) + (1 - x_1)\cdots(1 - x_n)(1 + y_1)\cdots(1 + y_m) \leqslant 2^{\max(n,\, m)}.$$

**Lời giải** *(của các bạn Nguyễn Văn Minh, Nguyễn Thanh Dương — 11/1 Phan Châu Trinh, Đà Nẵng).* Trước hết, để ý rằng nếu $A_1, A_2, \ldots, A_n$, $B_1, B_2, \ldots, B_n$ là $2n$ số không âm, thì bằng cách khai triển biểu thức $(A_1 + B_1)(A_2 + B_2)\cdots(A_n + B_n)$ ta được

$$(A_1 + B_1)(A_2 + B_2)\cdots(A_n + B_n) \geqslant A_1A_2\cdots A_n + B_1B_2\cdots B_n. \tag{1}$$

a) Vì $|a_i| \leqslant 1$, nên $1 \pm a_i \geqslant 0$, do đó bằng cách lấy $A_i = 1 + a_i$, $B_i = 1 - a_i$ ($i = 1, 2, \ldots, n$), thì từ $(1)$ suy ra bất đẳng thức cần chứng minh.

b) Có thể coi rằng $m \leqslant n$, tức là $n = m + k$, với $k$ nguyên $\geqslant 0$. Đặt

$$\begin{aligned}
A_i &= (1 + x_i)(1 - y_i) = 1 + x_i - y_i - x_iy_i, \\
B_i &= (1 - x_i)(1 + y_i) = 1 - x_i + y_i - x_iy_i, \quad (i = 1, 2, \ldots, m), \\
A_j &= 1 + x_j, \quad B_j = 1 - x_j, \quad (j = m + 1, \ldots, m + k = n),
\end{aligned}$$

thì từ $(1)$ suy ra

$$\begin{aligned}
&(1 + x_1)\cdots(1 + x_n)(1 - y_1)\cdots(1 - y_m) + (1 - x_1)\cdots(1 - x_n)(1 + y_1)\cdots(1 + y_m) \\
&\leqslant 2^{m+k}(1 - x_1y_1)(1 - x_2y_2)\cdots(1 - x_my_m) \\
&\leqslant 2^{m+k} = 2^n = 2^{\max(n,\, m)}.
\end{aligned}$$

*Nhận xét:* Bài toán này chỉ có vẻ phức tạp về hình thức. Có những bạn quá cầu kỳ, phải vận dụng đến bất đẳng thức Côsi, Bunhiakôpxki.

*Phan Đức Chính*

## Bài 6/120

**Đề bài.** *Cho đa thức hệ số thực $f(x) = ax^3 + bx^2 + cx + d$ và một số $\alpha > 0$. Biết rằng với $|x| \leqslant 1$ có bất đẳng thức $|f(x)| \leqslant \alpha$, tìm giá trị lớn nhất của $|a|, |b|, |c|, |d|$.*

**Lời giải.** Theo giả thiết ta có

$$|f(\pm 1)| \leqslant \alpha, \qquad |f(\pm 1/2)| \leqslant \alpha. \tag{1}$$

Hơn nữa

$$\begin{aligned}
A &= f(-1) = -a + b - c + d, \\
B &= f(-1/2) = -a/8 + b/4 - c/2 + d, \\
C &= f(1/2) = a/8 + b/4 + c/2 + d, \\
D &= f(1) = a + b + c + d.
\end{aligned}$$

Từ bốn hệ thức trên, rút ra

$$\begin{aligned}
a &= (-2/3)A + (4/3)B + (-4/3)C + (2/3)D, \\
c &= (1/6)A + (-8/6)B + (8/6)C + (-1/6)D.
\end{aligned}$$

Kết hợp với $(1)$ ta được

$$\begin{aligned}
|a| &\leqslant (2/3)|A| + (4/3)|B| + (4/3)|C| + (2/3)|D| \leqslant 4\alpha, \tag{3} \\
|c| &\leqslant (1/6)|A| + (8/6)|B| + (8/6)|C| + (1/6)|D| \leqslant 3\alpha. \tag{4}
\end{aligned}$$

Xét đa thức $f(x) = 4\alpha x^3 - 3\alpha x$, với $a = 4\alpha,\; c = -3\alpha$. Ta thấy $f'(x) = 12\alpha x^2 - 3\alpha = 0$ khi $x = \pm 1/2$; $f''(x) = 24\alpha x$, $f''(1/2) = 12\alpha$, $f''(-1/2) = -12\alpha$. Do đó trong khoảng $[-1, 1]$ ta có

$$f_{\max} = f(-1/2) = \alpha, \qquad f_{\min} = f(1/2) = -\alpha.$$

Như vậy $|f(x)| \leqslant \alpha$ khi $|x| \leqslant 1$. Kết hợp với $(3), (4)$, ta được $|a|_{\max} = 4\alpha$ và $|c|_{\max} = 3\alpha$.

Cũng từ giả thiết, ta có

$$|f(\pm 1)| \leqslant \alpha, \qquad |f(1/2)| \leqslant \alpha, \qquad |f(0)| \leqslant \alpha. \tag{5}$$

Vậy

$$\begin{aligned}
E &= f(-1) = -a + b - c + d, \qquad F = f(0) = d, \\
G &= f(1/2) = a/8 + b/4 + c/2 + d, \qquad H = f(1) = a + b + c + d.
\end{aligned}$$

Ta rút ra

$$b = (1/2)E + (1/2)H - F, \qquad d = F.$$

Kết hợp với $(5)$ ta được

$$\begin{aligned}
|b| &\leqslant (1/2)|E| + (1/2)|H| + |F| \leqslant 2\alpha, \tag{6} \\
|d| &= |F| \leqslant \alpha. \tag{7}
\end{aligned}$$

Xét đa thức $f(x) = 2\alpha x^2 - \alpha$, với $b = 2\alpha,\; d = -\alpha$. Ta thấy trong khoảng $[-1, 1]$, $f_{\max} = f(\pm 1) = \alpha$, $f_{\min} = f(0) = -\alpha$. Vậy trong khoảng $|x| \leqslant 1$ thì $|f(x)| \leqslant \alpha$. Kết hợp $(6), (7)$ sẽ được

$$|b|_{\max} = 2\alpha, \qquad |d|_{\max} = \alpha.$$

*Nhận xét:* Hầu hết các bạn gửi bài tìm ra đáp số đúng, song lý luận còn thiếu chặt chẽ.

*N.K.M.*

## Bài 7/120

**Đề bài.** *Một đường thẳng đi qua trực tâm $H$ của tam giác $ABC$, cắt các đường thẳng $(AB), (AC)$ tại $P, Q$. Chứng minh rằng nếu $H$ là trung điểm của đoạn thẳng $PQ$, thì $PQ \perp MH$, trong đó $M$ là trung điểm cạnh $BC$.*

**Lời giải.** Các bạn gửi bài dự thi đã giải theo nhiều cách khác nhau. Cách giải sau đây của bạn *Trần Tuấn Hiệp* (11CT trường ĐHSP 1, Hà Nội) là một cách giải gọn và dùng hình vẽ đơn giản.

Ta thay việc chứng minh $PQ \perp MH$ ($M$ là trung điểm của $BC$) bằng việc chứng minh: nếu đường vuông góc với $PQ$ kẻ từ $H$ cắt $BC$ tại $M$, thì $M$ là trung điểm của $BC$.

Tam giác $AHP$ đồng dạng với tam giác $CMH$ (các góc tương ứng là các góc có các cạnh tương ứng vuông góc nên bằng nhau), vậy ta có

$$\frac{MC}{HM} = \frac{AH}{PH}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-03-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7/120: Tam giác ABC có trực tâm H, đường thẳng PQ qua H và đường vuông góc MH cắt BC tại M">
  <figcaption>Hình minh họa Bài 7/120</figcaption>
</figure>

Tam giác $AHQ$ đồng dạng với tam giác $BMH$, vậy ta có

$$\frac{MB}{HM} = \frac{AH}{QH}. \tag{2}$$

Từ $(1)$ và $(2)$, vì $PH = QH$, nên $MC = MB$, tức là $M$ là trung điểm cạnh $BC$.

## Bài 8/120

**Đề bài.** *Trên các cung $BC, CA, AB$ không chứa các đỉnh $A, B, C$ của đường tròn ngoại tiếp tam giác $ABC$ ta lấy tương ứng các điểm $A_1, B_1, C_1$. Chứng minh rằng điều kiện cần và đủ để $AA_1, BB_1, CC_1$ đồng quy là*

$$AB_1 \cdot BC_1 \cdot CA_1 = A_1B \cdot B_1C \cdot C_1A.$$

**Lời giải** *(của Phạm Quốc Thắng — 11CT Thái Phiên, Hải Phòng và Đoàn Quang Mạnh — 31 Lê Lai, Hải Phòng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-03-bai8.svg' | relative_url }}" alt="Hình vẽ Bài 8/120: Đường tròn ngoại tiếp tam giác ABC với AA1, BB1, CC1 đồng quy tại I">
  <figcaption>Hình minh họa Bài 8/120</figcaption>
</figure>

1. *Điều kiện cần.* Dễ thấy tam giác $AIB_1$ đồng dạng với tam giác $BIA_1$, từ đó có

$$\frac{AB_1}{A_1B} = \frac{IA}{IB}. \tag{1}$$

Tương tự, tam giác $BIC_1$ đồng dạng với tam giác $CIB_1$, ta có

$$\frac{BC_1}{B_1C} = \frac{IB}{IC}. \tag{2}$$

Tam giác $CIA_1$ đồng dạng với tam giác $AIC_1$, ta có

$$\frac{CA_1}{C_1A} = \frac{IC}{IA}. \tag{3}$$

Nhân các đẳng thức $(1), (2), (3)$ vế với vế, ta được

$$\frac{AB_1 \cdot BC_1 \cdot CA_1}{A_1B \cdot B_1C \cdot C_1A} = 1$$

hay

$$AB_1 \cdot BC_1 \cdot CA_1 = A_1B \cdot B_1C \cdot C_1A. \tag{*}$$

2. *Điều kiện đủ.* Giả sử có $(*)$. Gọi $I$ là giao của $BB_1$ với $CC_1$, ta chứng minh $AA_1$ đi qua $I$. Nếu trái lại thì $AI$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại $A_2$ khác $A_1$. Theo phần 1), ta có

$$AB_1 \cdot BC_1 \cdot CA_2 = A_2B \cdot B_1C \cdot C_1A. \tag{**}$$

Từ $(*)$ và $(**)$ suy ra

$$\frac{CA_1}{CA_2} = \frac{A_1B}{A_2B}.$$

Như vậy thì hai tam giác $A_1BC$ và $A_2BC$ đồng dạng với nhau, suy ra $A_2 \equiv A_1$, đi đến mâu thuẫn. Vậy $AA_1$ đi qua $I$.

*Nhận xét:* Nhiều bạn khác cũng giải tương tự như cách giải trên, song phần 2) có chỗ khác.

## Bài 9/120

**Đề bài.** *Trong mặt phẳng $\pi$ cho một góc $xAy$ quay xung quanh một điểm $A$ cố định. $O$ là một điểm ở ngoài $\pi$ sao cho $OA$ không vuông góc với $\pi$. Các đường thẳng kẻ từ $O$ vuông góc với các mặt phẳng $(OAx), (OAy)$ cắt $\pi$ tại $M, N$. Chứng minh rằng $MN$ là một đường thẳng cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-03-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9/120: Góc xAy trong mặt phẳng pi, điểm O ngoài pi và đường thẳng MN cố định">
  <figcaption>Hình minh họa Bài 9/120</figcaption>
</figure>

**Lời giải.** Rõ ràng mặt phẳng $(OMN)$ vuông góc với $OA$. Như vậy $M$ và $N$ luôn nằm trên mặt phẳng chứa $O$ vuông góc với $OA$ và mặt phẳng $\pi$. Vậy $M$ và $N$ nằm trên giao tuyến của hai mặt phẳng cố định đó. Do đó $MN$ là một đường thẳng cố định.

*Nhận xét:* Đối với các bạn đã được học hình học không gian thì bài này là một bài rất dễ. Song số bạn tham gia giải bài này cũng không nhiều.

*P.Q.G.*

## Bài 10/120

**Đề bài.** *Trên một mặt cầu cho $n$ điểm $A_1, A_2, \ldots, A_n$ ($n > 1$). Tìm quỹ tích của điểm $M$, sao cho*

$$\sum_{i=1}^n \frac{\overline{A_i M}}{\overline{MA_i'}} = n \tag{1}$$

*trong đó $A_i'$ là giao điểm của $MA_i$ với mặt cầu ($i = 1, 2, \ldots, n$).*

**Lời giải.** Gọi $O$ là tâm và $R$ là bán kính của mặt cầu. Vì $A_i, A_i'$ ($i = 1, 2, \ldots, n$) thuộc mặt cầu và mọi $A_i A_i'$ đồng qui tại $M$, nên

$$OM^2 - R^2 = \overline{MA_i} \cdot \overline{MA_i'}.$$

Do đó $(1)$ tương đương với

$$\begin{aligned}
\sum_{i=1}^n MA_i^2 &= n(R^2 - OM^2) \\
\iff \sum_{i=1}^n \left(\overrightarrow{MO} + \overrightarrow{OA_i}\right)^2 &= n(R^2 - OM^2) \\
\iff nMO^2 + \sum_{i=1}^n OA_i^2 + 2\overrightarrow{MO} \sum_{i=1}^n \overrightarrow{OA_i} &= n(R^2 - OM^2) \\
\iff nMO^2 + \overrightarrow{MO} \sum_{i=1}^n \overrightarrow{OA_i} &= 0 \quad \text{(vì } OA_i^2 = R^2\text{)}.
\end{aligned}$$

Đặt

$$\sum_{i=1}^n \overrightarrow{OA_i} = n\overrightarrow{OG}. \tag{2}$$

Khi đó ta có

$$(1) \iff 0 = nMO^2 + \overrightarrow{MO} \sum_{i=1}^n \overrightarrow{OA_i} = n\left(MO^2 + \overrightarrow{MO} \cdot \overrightarrow{OG}\right) = n\overrightarrow{MO}\left(\overrightarrow{MO} + \overrightarrow{OG}\right) = n\overrightarrow{MO} \cdot \overrightarrow{MG} \iff MO \perp MG.$$

Vì $O$ cố định, $A_i$ cố định, nên $G$ cũng cố định. Do các phép biến đổi trên là tương đương, nên có thể kết luận rằng quỹ tích các điểm $M$ thỏa mãn $(1)$ là mặt cầu có đường kính $OG$.

*Nhận xét:*

- Điểm $G$ thỏa mãn $(2)$ chính là trọng tâm của hệ điểm $A_1, A_2, \ldots, A_n$, tức là điểm thỏa mãn hệ thức

$$\sum_{i=1}^n \overrightarrow{GA_i} = \vec{0}.$$

- Các bạn *Trần Tuấn Hiệp* (11CT ĐHSP 1 Hà Nội), *Đỗ Quang Đại* và *Phạm Thanh Phương* (10CT ĐHSP 1 Hà Nội) cũng tìm ra quỹ tích, song cách giải quá cồng kềnh.

*N.K.M.*

## Danh sách các bạn gửi lời giải các bài toán ra trong số báo 120

Đào Phúc Đảm (Hùng Vương, Vĩnh Phú); Hồ Tiến Đạt, Phạm Xuân Hải (Chu Văn An, Hà Nội); Nguyễn Chí Sơn, Phạm Quốc Thắng (Thái Phiên, Hải Phòng); Phạm Khương (chuyên toán Hòn Gai, Quảng Ninh); Trần Văn Tin (Di An, Thuận An, Thanh Hóa); Trần Nam Dũng, Nguyễn Văn Minh, Nguyễn Thanh Dương, Trần Hữu Huân, Nguyễn Đức Minh, Nguyễn Văn Mơ (Phan Châu Trinh, Đà Nẵng); Trần Kỳ Phúc, Đặng Vĩnh Hưng (Quang Trung, Qui Nhơn); Nguyễn Hoành Cường (Trưng Vương, Qui Nhơn); Tống Châu Nghị (Pleiku); Nguyễn Trọng Tuấn (An Khê, Gia Lai – Kon Tum); Đặng Trung Lai (Nguyễn Trãi, T.p. Hồ Chí Minh); Ngô Đình Long (Lê Hồng Phong, T.p. Hồ Chí Minh); Đặng Trường Sơn (chuyên toán ĐHTH Hà Nội); Nguyễn Quang Dũng, Nguyễn Tiến Ban, Đỗ Quang Đại, Phạm Thanh Phương, Trần Tuấn Hiệp, Trần Thanh Trúc (chuyên toán ĐHSP 1 Hà Nội); Nguyễn Linh Vũ (11P5 Trưng Vương).

Các bạn sau đây hiện không phải là học sinh phổ thông cũng gửi bài giải đến tòa soạn:

Đoàn Quang Mạnh (Hải Phòng), Nguyễn Viết Cường (Sơn La), Mai Văn Xuyên (Thanh Hóa), Đoàn Thế Vinh (Bình Trị Thiên), Phạm Xuân Sơn (Thành phố Hồ Chí Minh), Trần Hải (Cửu Long).
