---
layout: thtt_article
title: "Giải bài kỳ trước (Số 549)"
slug: "07-giai-bai-ky-truoc-549"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 553
month: 7
year: 2023
magazine_pages: "27–37"
pages: "27–37"
lang: vi
permalink: /thtt/553/07-giai-bai-ky-truoc-549/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/549

*Tìm các bộ số tự nhiên $(a, b, c, d)$ thỏa mãn: $a > b > c > d$; $b + c + d$ chia hết cho $a$; $2a + c$ chia hết cho $b + d$ và $\operatorname{ƯCLN}(b + d, c) = 1$.*

**Lời giải.** Từ giả thiết $a > b > c > d \ge 0$ suy ra $c \ge 1,\; b \ge 2,\; a \ge 3$, do đó $b + c + d < 3a$ và $b - d = (b - c) + (c - d) \ge 1 + 1 = 2$.

Từ $b + c + d < 3a$ và $b + c + d$ chia hết cho $a$ suy ra: hoặc $b + c + d = a$, hoặc $b + c + d = 2a$.
- **Nếu $b + c + d = a$** thì $2a + c = 2(b + c + d) + c = 2(b + d) + 3c$. Mà $2a + c$ chia hết cho $b + d$ nên $3c$ chia hết cho $b + d$. Do $(b + d, c) = 1$ nên $3$ phải chia hết cho $b + d$. Từ đó $b + d = 3$ và do $b - d \ge 2$ nên chỉ có thể là $b = 3$ và $d = 0$.
  - Khi $c = 1$ thì $a = b + c + d = 4$ và $2a + c = 9$ nên $2a + c$ chia hết cho $b + d = 3$, còn $(b + d, c) = (3, 1) = 1$, thỏa mãn.
  - Khi $c = 2$ thì $a = b + c + d = 5$ và $2a + c = 12$ nên $2a + c$ chia hết cho $b + d = 3$, còn $(b + d, c) = (3, 2) = 1$, thỏa mãn.
- **Nếu $b + c + d = 2a$** thì $2a + c = (b + c + d) + c = b + d + 2c$. Mà $2a + c$ chia hết cho $b + d$ nên $2c$ chia hết cho $b + d$. Do $(b + d, c) = 1$ thì $2$ phải chia hết cho $b + d$. Từ đó $b + d = 2$ và do $b - d \ge 2$ nên chỉ có thể là $b = 2$ và $d = 0$. Lúc đó $c = 1$ và $2a = b + c + d = 3$, suy ra số $a$ không là số nguyên.

Vậy bài toán có hai nghiệm là: $(a, b, c, d) = (4, 3, 1, 0)$ và $(5, 3, 2, 0)$.

*Nhận xét:* Các bạn có lời giải đúng gồm học sinh đến từ Nghệ An, TP. Hồ Chí Minh, Cần Thơ. — *Nguyễn Việt Hải*

## Bài T2/549

*Cho $x, y, z$ là các số nguyên thỏa mãn đẳng thức $xy + yz + zx = -7$. Chứng minh*
$$A = (x^2 + 2yz + 7)(y^2 + 2zx + 7)(-z^2 - 2xy - 7)$$
*là một số chính phương.*

**Lời giải.** Ta có:
$$x^2 + 2yz + 7 = x^2 + 2yz - (xy + yz + zx) = x^2 - x(y + z) + yz = (x - y)(x - z).$$
Tương tự: $y^2 + 2zx + 7 = (y - x)(y - z)$ và $-z^2 - 2xy - 7 = -(z - y)(z - x) = (y - z)(z - x)$. Từ đó có:
$$A = (x^2 + 2yz + 7)(y^2 + 2zx + 7)(-z^2 - 2xy - 7) = (x - y)(x - z)(y - x)(y - z)(y - z)(z - x) = [(x - y)(y - z)(z - x)]^2$$
là một số chính phương.

*Nhận xét:* Nhiều bạn ở Hưng Yên, TP. Hồ Chí Minh, Nghệ An, Quảng Trị, Phú Thọ đã gửi lời giải đúng. — *Vũ Đình Hòa*

## Bài T3/549

*Cho $a, b, c$ là các số nguyên tố lớn hơn $3$. Chứng minh*
$$(a - b)^{3n} + (b - c)^{3n} + (c - a)^{3n} \;\vdots\; 72$$
*với mọi số tự nhiên lẻ $n$.*

**Lời giải.** Gọi $A = (a - b)^{3n} + (b - c)^{3n} + (c - a)^{3n}$. Đặt $x = a - b,\; y = b - c,\; z = c - a$ thì $x + y + z = 0$. Suy ra $z = -(x + y)$ và từ đó $A = x^{3n} + y^{3n} + z^{3n}$.

Vì $n$ lẻ nên $x^{3n} + y^{3n}$ chia hết cho $x^3 + y^3 = (x + y)^3 - 3xy(x + y) = -z^3 + 3xyz$.

Vì $a, b, c$ là các số nguyên tố lớn hơn $3$ nên ba số này không chia hết cho $3$. Theo nguyên lý Dirichlet, tồn tại hai số có cùng số dư khi chia cho $3$. Không mất tính tổng quát, có thể giả sử $c, a$ có cùng số dư khi chia cho $3$, dẫn tới $z$ chia hết cho $3$. Do vậy $x^3 + y^3$ chia hết cho $9$. Từ đó $A$ chia hết cho $9$.

Mặt khác vì $a, b, c$ là các số nguyên tố lớn hơn $3$ nên cả ba số này đều lẻ, kéo theo $a - b, b - c, c - a$ là các số chẵn tức là $x, y, z$ đều chẵn. Suy ra $x^3, y^3, z^3$ đều chia hết cho $8$, dẫn tới $A$ chia hết cho $8$.

Từ các chứng minh trên với chú ý $(8, 9) = 1$ nên $A$ chia hết cho $72$.

*Nhận xét:* Bài toán này cơ bản, cần chú ý tính chất $a^n + b^n$ chia hết cho $a + b$ với mọi số tự nhiên $n$ lẻ ($a + b \neq 0$). Tuyên dương các bạn có lời giải đúng ở Nghệ An, Hà Nội, Phú Thọ, TP. Hồ Chí Minh, Sơn La, Cần Thơ. — *Nguyễn Tiến Lâm*

## Bài T4/549

*Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$ và trung tuyến $AM$. Gọi $I$ là trung điểm của $AH$, đường thẳng $BI$ cắt $AM$ tại $P$, qua $P$ kẻ $PK$ vuông góc với $BC$ ($K$ thuộc $BC$). Chứng minh rằng $KC = 2PM$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/549">
</figure>

**Cách 1.** Áp dụng hệ quả định lí Thales cho tam giác $AMH$ ta có:
$$\frac{MP}{MA} = \frac{MK}{MH} = \frac{PK}{AH} = \frac{PK}{2IH}. \tag{1}$$
Áp dụng định lí Thales cho tam giác $BKP$ ta có:
$$\frac{PK}{IH} = \frac{KB}{HB}. \tag{2}$$
Từ (1), (2) ta có:
$$\frac{MP}{MA} = \frac{KB + KM}{MH + 2BH} = \frac{MB}{MB + HB} = \frac{BC}{2(MB + HB)} = \frac{KB}{2HB} = \frac{BC - KB}{2(MB + HB) - 2HB} = \frac{KC}{2MA}.$$
Từ đó suy ra $\dfrac{MP}{MA} = \dfrac{KC}{2MA} \Rightarrow KC = 2PM$.

**Cách 2.** Kẻ $HD \parallel AM$ ($D \in BP$). Áp dụng hệ quả định lí Thales ta có $\dfrac{HD}{AP} = \dfrac{IH}{IA} = 1 \Rightarrow AP = HD$.

Áp dụng định lí Thales ta có $\dfrac{MP}{PA} = \dfrac{MP}{HD} = \dfrac{MB}{HB}$. Lại có $\dfrac{MP}{PA} = \dfrac{MK}{KH}$. Từ đó suy ra:
$$\frac{MP}{PA} = \frac{MK}{KH} = \frac{MB}{BH} = \frac{MK + MB}{KH + BH} = \frac{KC}{KB} \Rightarrow \frac{MP}{MP + PA} = \frac{KC}{KC + KB} \iff \frac{MP}{MA} = \frac{KC}{BC}.$$
Mà $BC = 2MA$ nên $KC = 2MP$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Nghệ An, Phú Thọ, TP. Hồ Chí Minh, Sơn La. — *Nguyễn Thanh Hồng*

## Bài T5/549

*Giải phương trình*
$$(x^2 + 6x + 10)^2 + (x + 3)(3x^2 + 20x + 36) = 0.$$

**Lời giải.** Đặt $t = x + 3 \Rightarrow 3x^2 + 20x + 36 = 3(x + 3)^2 + 2(x + 3) + 3 = 3t^2 + 2t + 3$. Phương trình trở thành:
$$(t^2 + 1)^2 + t(3t^2 + 2t + 3) = 0 \iff t^4 + 3t^3 + 4t^2 + 3t + 1 = 0 \quad (*)$$
$$\iff t^2(t^2 + t + 1) + 2t(t^2 + t + 1) + t^2 + t + 1 = 0 \iff (t + 1)^2(t^2 + t + 1) = 0$$
$$\iff t = -1 \quad \left(\text{vì } t^2 + t + 1 = \left(t + \frac{1}{2}\right)^2 + \frac{3}{4} > 0\right).$$
Ta được $x + 3 = -1 \iff x = -4$, thỏa mãn bài toán. Vậy phương trình đã cho có nghiệm duy nhất $x = -4$.

*Nhận xét:* Có thể giải bằng cách đặt $a = x^2 + 6x + 10,\; b = x + 3$ đưa về $a^2 + b(3a + 2b) = 0$, hoặc chia hai vế (*) cho $t^2$ rồi đặt $a = t + \dfrac{1}{t}$. Tuyên dương các bạn có bài giải tốt ở Hà Nội, Quảng Trị, Phú Thọ, TP. Hồ Chí Minh, Nghệ An, Hà Tĩnh, Sơn La. — *Nguyễn Anh Dũng*

## Bài T6/549

*Cho $a, b, c$ với $a < b < c$ là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$. Chứng minh rằng $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} = -6$.*

**Lời giải.** Áp dụng định lí Viète đối với phương trình bậc ba một ẩn, ta có:
$$a + b + c = 0;\quad ab + bc + ca = -3;\quad abc = -1.$$

**Cách 1.** Đặt $A = \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}$; $B = \dfrac{b}{a} + \dfrac{a}{c} + \dfrac{c}{b}$, ta có:
$$A + B = \frac{a + c}{b} + \frac{b + a}{c} + \frac{c + b}{a} = \frac{-b}{b} + \frac{-c}{c} + \frac{-a}{a} = -3.$$
$$AB = 3 + \frac{a^2}{bc} + \frac{c^2}{ab} + \frac{b^2}{ac} + \frac{bc}{a^2} + \frac{ab}{c^2} + \frac{ac}{b^2} = 3 - (a^3 + b^3 + c^3) + b^3 c^3 + c^3 a^3 + a^3 b^3 \quad (\text{do } abc = -1).$$
Vì $a, b, c$ là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$ nên $a^3 = 3a - 1;\; b^3 = 3b - 1;\; c^3 = 3c - 1$. Suy ra $a^3 + b^3 + c^3 = 3(a + b + c) - 3 = -3$, và:
$$b^3 c^3 + c^3 a^3 + a^3 b^3 = 9(ab + bc + ca) - 6(a + b + c) + 3 = 9(-3) + 3 = -24.$$
Vậy $AB = 3 + 3 - 24 = -18$. Từ $A + B = -3$ và $AB = -18$ suy ra $A$ và $B$ là nghiệm của phương trình $y^2 + 3y - 18 = 0$ (1), có hai nghiệm $y_1 = -6;\; y_2 = 3$.

Lại có $A - B = \dfrac{(a - b)(b - c)(c - a)}{abc} = -(a - b)(b - c)(c - a) < 0$ (do $a < b < c$), nên $A < B$ (2). Từ (1) và (2) suy ra $A = -6$ (đpcm).

**Cách 2.** Dễ thấy các nghiệm của phương trình đã cho thuộc $[-2; 2]$. Đặt $x = 2\cos t$ (với $t \in [0; \pi]$), ta có $8\cos^3 t - 6\cos t + 1 = 0 \iff \cos 3t = -\dfrac{1}{2} \iff t = \pm\dfrac{2\pi}{9} + k\dfrac{2\pi}{3}$ ($k \in \mathbb{Z}$). Do $t \in [0; \pi]$ nên có ba nghiệm $t_1 = \dfrac{2\pi}{9},\; t_2 = \dfrac{4\pi}{9},\; t_3 = \dfrac{8\pi}{9}$.

Vì $a < b < c$ nên $a = 2\cos\dfrac{8\pi}{9},\; b = 2\cos\dfrac{4\pi}{9},\; c = 2\cos\dfrac{2\pi}{9}$. Kết hợp với công thức hạ bậc ta có $a^2 = 2 + c;\; b^2 = 2 + a;\; c^2 = 2 + b$. Suy ra:
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} = \frac{a^2 c + b^2 a + c^2 b}{abc} = \frac{(2 + c)c + (2 + a)a + (2 + b)b}{abc} = \frac{2(a + b + c) + (a + b + c)^2 - 2(ab + bc + ca)}{abc} = \frac{2 \cdot 0 + 0^2 - 2(-3)}{-1} = -6.$$

*Nhận xét:* Tuyên dương các bạn có lời giải chặt chẽ ở Hà Tĩnh, TP. Hồ Chí Minh, Đà Nẵng, Bình Định, Sóc Trăng, Thừa Thiên Huế. — *Phạm Thị Bạch Ngọc*

## Bài T7/549

*Giải hệ phương trình*
$$\begin{cases}
x^3 y^3 \left(\dfrac{x^3 y^3 + 1}{2}\right) = \left(\dfrac{xy + 1}{2}\right)^9 & (1) \\
9^x + 4^{\frac{1}{x} } = 70x - 57\sqrt{xy}. & (2)
\end{cases}$$

**Lời giải.** Điều kiện: $xy \ge 0$. Khi đó, áp dụng bất đẳng thức Cauchy ta có:
$$x^3 y^3 \cdot \frac{x^3 y^3 + 1}{2} = xy \cdot xy \cdot xy(x^2 y^2 - xy + 1)\cdot\frac{xy + 1}{2} \le \left(\frac{xy + xy + xy + x^2 y^2 - xy + 1}{4}\right)^4 \cdot \frac{xy + 1}{2} = \left(\frac{(xy + 1)^2}{4}\right)^4 \cdot \frac{xy + 1}{2} = \left(\frac{xy + 1}{2}\right)^9.$$
Từ phương trình (1) suy ra dấu đẳng thức trong bất đẳng thức trên phải xảy ra $\iff x^2 y^2 - xy + 1 = xy \iff xy = 1 \Rightarrow y = \dfrac{1}{x}$.

Thay vào phương trình (2) ta được $9^x + 4^{\frac{1}{x} } = 70x - 57$ (3). Dễ thấy $x > 0$.

Xét hàm số $f(x) = 9^x + 4^{\frac{1}{x} } - 70x + 57$ với $x > 0$. Ta có:
$$f'(x) = 9^x \ln 9 - \frac{1}{x^2} 4^{\frac{1}{x} } \ln 4 - 70; \qquad f''(x) = 9^x \ln^2 9 + \frac{2}{x^3} 4^{\frac{1}{x} } \ln 4 + \frac{1}{x^4} 4^{\frac{1}{x} } \ln^2 4 > 0,\; \forall x > 0.$$
Do $f''(x) > 0,\; \forall x \in (0; +\infty)$ nên $f'(x)$ là hàm đồng biến trên $(0; +\infty)$, suy ra phương trình $f'(x) = 0$ có nhiều nhất một nghiệm trên $(0; +\infty)$. Theo định lý Rolle, phương trình $f(x) = 0$ có nhiều nhất hai nghiệm trên $(0; +\infty)$. Mặt khác ta có $f(1) = f(2) = 0$ nên phương trình (3) chỉ có hai nghiệm là $x = 1$ và $x = 2$.

Vậy hệ đã cho có hai nghiệm $(x; y)$ là $(1; 1)$ và $\left(2; \dfrac{1}{2}\right)$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Hà Nội, Quảng Bình, Bình Định, Bạc Liêu. — *Trần Hữu Nam*

## Bài T8/549

*Cho tam giác đều $ABC$ với tâm $G$. $M$ là điểm tùy ý nằm trong tam giác. Gọi $D, E, F$ lần lượt là trung điểm của $BC, CA, AB$ và $D', E', F'$ lần lượt là hình chiếu vuông góc của $M$ trên các cạnh $BC, CA, AB$. Chứng minh rằng trong ba tứ giác $MGEE', MGFF', MGDD'$ sẽ có một tứ giác có diện tích bằng tổng diện tích hai tứ giác còn lại.*

**Lời giải.** *(Của bạn La Đại Cương, tác giả đề toán)*

Không mất tính tổng quát, giả sử $M$ nằm trong (hoặc trên biên) tam giác $AGF$.

**Bổ đề:** *Khi $M$ nằm trong (hoặc trên biên) tam giác $AGF$ ta có: $EE' = FF' + DD'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ Bổ đề và lời giải bài T8/549">
</figure>

*Chứng minh:* Gọi $G$ là tâm của tam giác đều $ABC$; $P$ là giao điểm của $ME'$ và $GA$; $Q$ là hình chiếu vuông góc của $P$ trên $AB$; $H, K$ lần lượt là hình chiếu vuông góc của $M$ trên $PQ, PG$. Khi đó tam giác $MHK$ đều, vì $M$ thuộc $MP$ là phân giác của góc $\widehat{HPK}$ (lưu ý $\widehat{HPK} = 120^\circ$; $\widehat{HPM} = \widehat{KPM} = 60^\circ$). Từ đây ta suy ra được $F'Q = MH = MK = D'D$ (1). Vì $FQ, EE'$ đối xứng nhau qua $AD$ nên hiển nhiên $FQ = EE'$ (2). Từ (1) và (2) suy ra $EE' = FQ = FF' + F'Q = FF' + DD'$ (đpcm).

**Trở lại bài T8/549.** Gọi $M'$ là điểm đối xứng của $M$ qua $AD$, $T$ là giao điểm của $ME'$ và $AD$; $H, K$ lần lượt là hình chiếu vuông góc của $M'$ trên $AD, ME'$. Đặt $MF' = p;\; ME' = q;\; MD' = r$; $h$ là độ dài đường cao của tam giác đều $ABC$. Khi đó ta thấy:
- $p + q + r = h = 3GD$.
- $\widehat{MM'K} = 60^\circ$, $M'T$ là phân giác trong của $\triangle MM'K$. Gọi $E''$ là hình chiếu vuông góc của $M'$ trên $AC$.
- $MK = ME' - M'E'' = ME' - MF' = q - p$.
- $M'K = MK \cdot \tan 30^\circ = \dfrac{q - p}{\sqrt{3} }$; $TK = TH = \dfrac{M'K}{\tan 60^\circ} = \dfrac{q - p}{3}$; $MT = MK - TK = \dfrac{2(q - p)}{3}$.

Do đó:
$$S_{MGDD'} = \frac{MD' + GD}{2} \cdot DD' = \frac{r + GD}{2} \cdot DD';$$
$$S_{GMTM'} = \frac{1}{2}GT \cdot MM' = \frac{1}{2}(GH + HT) \cdot MM' = \left(GH + \frac{q - p}{3}\right) DD';$$
$$S_{TM'E'E''} = \frac{M'E'' + TE'}{2} \cdot E''E' = \frac{MF' + (ME' - MT)}{2} \cdot E''E' = \frac{5p + q}{6} \cdot DD'$$
(theo bổ đề trên: $EE' = FF' + DD'$, $E''E = FF'$ suy ra $E''E' = DD'$).

Từ những kết quả trên ta suy ra:
$$\frac{S_{MGDD'} - S_{GMTM'} - S_{TM'E'E''} }{DD'} = \frac{r + GD}{2} - \left(r - GD + \frac{q - p}{3}\right) - \frac{5p + q}{6} = \frac{3(3GD - p - q - r)}{6} = 0.$$
Vậy $S_{MGDD'} = S_{GMTM'} + S_{TM'E'E''}$, suy ra:
$$S_{MGEE'} = S_{GM'E''E} + (S_{GMTM'} + S_{TM'E'E''}) = S_{MGFF'} + S_{MGDD'}$$
vì $S_{MGFF'} = S_{GM'E''E}$.

*Nhận xét:* Hai bạn Trần Việt Anh (Hà Nội) và Đỗ Văn Dương (Bạc Liêu) cũng có lời giải đúng bằng tích có hướng. — *Hồ Quang Vinh*

## Bài T9/549

*Cho các số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 2$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = (a - b)^3 + (b - c)^3 + (c - a)^3 - (ab + bc + ca).$$

**Lời giải.** *(Của Trần Minh Hoàng và Ngô Văn Trường)*

Trước tiên ta có bổ đề: Nếu $x + y + z = 0$ thì $x^3 + y^3 + z^3 = 3xyz$.

Áp dụng: Vì $(a - b) + (b - c) + (c - a) = 0$ nên $(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a)$. Vậy $P = 3(a - b)(b - c)(c - a) - (ab + bc + ca)$. Không giảm tổng quát, có thể coi $a = \max\{a, b, c\}$.
- **Trường hợp 1:** $a \ge c \ge b$. Khi đó $(a - b)(b - c)(c - a) \ge 0$ và $ab + bc + ca \le a^2 + b^2 + c^2 = 2$ nên $P \ge -2$.
- **Trường hợp 2:** $a \ge b \ge c$. Áp dụng bất đẳng thức AM-GM ta có:
$$(a - b)(b - c) \le \left(\frac{(a - b) + (b - c)}{2}\right)^2 = \left(\frac{a - c}{2}\right)^2.$$
Vì $c - a \le 0$ nên $(a - b)(b - c)(c - a) \ge \dfrac{(c - a)^3}{4}$. Mặt khác:
$$2(a^2 + b^2 + c^2 - ab - bc - ca) = (a - b)^2 + (b - c)^2 + (c - a)^2 \ge \frac{((a - b) + (b - c))^2}{2} + (c - a)^2 = \frac{3}{2}(a - c)^2$$
hay $2(2 - ab - bc - ca) \ge \dfrac{3}{2}(a - c)^2$. Vậy $P \ge -\dfrac{3}{4}(a - c)^3 + \dfrac{3}{4}(a - c)^2 - 2$.

Đặt $t = a - c \ge 0$. Khi ấy $t^2 = (a - c)^2 \le 2(a^2 + c^2) \le 2(a^2 + b^2 + c^2) = 4 \Rightarrow t \le 2$. Do đó $t^2 - t^3 = (2 - t)(2 + t + t^2) - 4 \ge -4$. Suy ra:
$$P \ge \frac{3}{4}(t^2 - t^3) - 2 \ge \frac{3}{4}(-4) - 2 = -5.$$

Kết hợp cả hai trường hợp ta có $P \ge -5$. Đẳng thức xảy ra khi $a - c = t = 2,\; a - b = b - c$ và $a^2 + b^2 + c^2 = 2 \iff a = 1,\; b = 0,\; c = -1$.

*Kết luận:* $P$ nhỏ nhất bằng $-5$ khi $(a, b, c) = (1, 0, -1)$ và các hoán vị vòng quanh của chúng.

*Nhận xét:* Các bạn có lời giải tốt đến từ Bạc Liêu, Hà Nội, Hà Tĩnh, Hưng Yên, Nghệ An, Quảng Bình, Sóc Trăng, Sơn La. — *Tạ Duy Phượng*

## Bài T10/549

*Cho dãy số thực $(x_n)$ thỏa mãn*
$$\begin{cases}
x_1 = 0;\; x_2 = 3 \\
x_{n+2} = \dfrac{1}{3}\left(3^{-\frac{x_n}{2} + 1} + 5\right),\; \forall n = 1, 2, \dots
\end{cases}$$
*Tìm giới hạn $\lim x_n$.*

**Lời giải.** *(Của bạn Nguyễn Huy Hoàng, 12T, THPT chuyên Lê Quý Đôn, Bình Định)*

Dễ thấy $x_n > 0$ với $n > 1$. Ta có:
$$x_{n+2} - 2 = \frac{1}{3}\left(3^{-\frac{x_n}{2} + 1} - 1\right) = 3^{-\frac{x_n}{2} } - \frac{1}{3},\quad \forall n = 1, 2, \dots \tag{1}$$
Xét hàm số $f(x) = 3^{-\frac{x}{2} }$. Rõ ràng $f(x)$ liên tục và có đạo hàm trên $\mathbb{R}$. Vì $f(2) = \dfrac{1}{3}$ nên từ (1) ta có $|x_{n+2} - 2| = |f(x_n) - f(2)|$ (2).

Theo định lý Lagrange tồn tại $c_n$ nằm giữa $x_n$ và $2$ sao cho $f(x_n) - f(2) = f'(c_n)(x_n - 2)$ (3). Ta có:
$$f'(x) = -\frac{\ln 3}{2} 3^{-\frac{x}{2} } \implies |f'(x)| \le \frac{\ln 3}{2},\quad \forall x \ge 0. \tag{4}$$
Đặt $q = \dfrac{\ln 3}{2} < 1$. Từ (2), (3) và (4) suy ra $|x_{n+2} - 2| \le q|x_n - 2|$. Từ đó bằng quy nạp dễ thấy với mọi $n$ ta có:
$$|x_{2n} - 2| \le q^{n - 1}|x_2 - 2| \quad \text{và} \quad |x_{2n - 1} - 2| \le q^{n - 1}|x_1 - 2|. \tag{5}$$
Vì $q < 1$ nên $\lim q^{n - 1} = 0$. Từ đó và (5) suy ra $\lim x_{2n} = 2$ và $\lim x_{2n - 1} = 2$. Thành thử $\lim x_n = 2$.

*Nhận xét:* Các bạn có lời giải tốt ở Sóc Trăng, Hà Tĩnh, Thừa Thiên Huế, Vĩnh Long, Quảng Bình. — *Đặng Hùng Thắng*

## Bài T11/549

*Tìm các hàm liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn: $f(f(y)) + 2f(x) = f(f(x + y)),\; \forall x, y$.* (1)

**Lời giải.** *(Theo ý của đa số các bạn)*

Giả sử $f(x)$ thỏa mãn điều kiện (1). Thay $x = 0$ vào (1) ta thu được $f(f(y)) + 2f(0) = f(f(y)),\; \forall y \in \mathbb{R} \iff f(0) = 0$.

Thay $y = 0$ vào (1), ta được $2f(x) = f(f(x)),\; \forall x \in \mathbb{R}$ (2). Từ (1) và (2) suy ra:
$$2f(y) + 2f(x) = 2f(x + y),\; \forall x, y \in \mathbb{R} \quad \text{hay} \quad f(y) + f(x) = f(x + y),\; \forall x, y \in \mathbb{R}. \tag{3}$$
Nhận xét rằng (3) là phương trình hàm Cauchy trong lớp hàm liên tục nên $f(x) = ax$ với $a \in \mathbb{R}$. Tiếp tục thay $f(x) = ax$ vào (1), ta thu được $a^2 y + 2ax = a^2(x + y),\; \forall x, y \in \mathbb{R} \iff a(2 - a) = 0$. Suy ra $a = 0$ hoặc $a = 2$.

*Kết luận:* Phương trình hàm đã cho có 2 nghiệm $f(x) = 0$ và $f(x) = 2x$.

*Nhận xét:* Rất nhiều bạn ở Bình Định, Hưng Yên, Vĩnh Long, Phú Thọ, Sóc Trăng, Quảng Nam, Thừa Thiên Huế, Nghệ An, Hà Tĩnh đã giải đúng. — *Nguyễn Văn Mậu*

## Bài T12/549

*Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $M$ là điểm chính giữa cung $BC$ không chứa $A$. $K$ là điểm bất kỳ thuộc $AM$ ($K$ không là tâm đường tròn nội tiếp tam giác $ABC$). $U, V$ theo thứ tự là tâm đường tròn ngoại tiếp các tam giác $ABK, ACK$; $P, Q$ theo thứ tự là giao điểm thứ hai của $BK, CK$ và $(O)$. $N$ là giao điểm của $UQ$ và $VP$. $S$ là giao điểm của $PQ$ và $UV$. Chứng minh:*
1. *$N$ là điểm chính giữa cung $BC$ chứa $A$.*
2. *$SK$ song song với $BC$.*

**Lời giải.** *(Theo bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/549">
</figure>

**1)** Gọi $N'$ là điểm chính giữa của cung $BC$ chứa $A$ của $(O)$. Dễ thấy:
$$(\overrightarrow{UB}, \overrightarrow{UK}) \equiv 2(AB, AK) \equiv 2(AB, AM) \equiv 2(N'B, N'M) \equiv (\overrightarrow{N'B}, \overrightarrow{N'C}) \pmod{\pi}.$$
Từ đó, chú ý rằng $\dfrac{UB}{UK} = 1 = \dfrac{N'B}{N'C}$, suy ra các tam giác $UBK, N'BC$ đồng dạng cùng hướng. Do đó:
$$(N'B, N'U) \equiv (CB, CK) \equiv (CB, CQ) \equiv (N'B, N'Q) \pmod{\pi}.$$
Điều đó có nghĩa là $N', U, Q$ thẳng hàng. Tương tự $N', V, P$ thẳng hàng. Vậy $N' = UQ \cap VP = N$. Nói cách khác $N$ là điểm chính giữa của cung $BC$ chứa $A$ của $(O)$.

**2)** Chú ý rằng $UA = UB;\; AM \perp UV;\; NM \perp BC$; các tam giác $BKU, BCN$ đồng dạng cùng hướng, ta có:
$$\begin{aligned}
(UA, UV) &\equiv (UA, BA) + (AB, AM) + (AM, UV) \pmod{\pi} \\
&\equiv (BA, BU) + (NB, NM) + (NM, BC) \pmod{\pi} \\
&\equiv (BA, BP) + (BK, BU) + (NB, BC) \pmod{\pi} \\
&\equiv (NA, NP) + (BC, BN) + (NB, BC) \equiv (NA, NU) \pmod{\pi}.
\end{aligned}$$
Do đó $A, N, U, V$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $A, N, P, Q$ cùng thuộc một đường tròn, suy ra $A$ là điểm Miquel của tứ giác toàn phần xác định bởi các đường thẳng $UV, PQ, UQ, VP$. Do đó $A, U, Q, S$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $A, K$ đối xứng với nhau qua $UV$, suy ra:
$$(SK, SU) \equiv (SU, SA) \equiv (QU, QA) \equiv (QN, QA) \equiv (MN, MA) \pmod{\pi}.$$
Kết hợp với $SU \equiv UV \perp AM$, suy ra $SK \perp MN$. Điều đó có nghĩa là $SK \parallel BC$.

*Nhận xét:* Phần b) cũng có thể giải bằng cách gọi $S'$ là giao điểm của $PQ$ và tiếp tuyến tại $K$ của đường tròn $(KPQ)$, chứng minh $S'A = \sqrt{S'P \cdot S'Q} = S'K$ suy ra $S' \equiv S$. Ghi nhận các bạn tham gia giải ở Hưng Yên, Nghệ An, Thừa Thiên Huế, Đà Nẵng, Quảng Nam, Phú Yên. — *Nguyễn Minh Hà*

## Bài L1/549

*Trên bề mặt chất lỏng có hai nguồn phát sóng kết hợp $A, B$ ($AB = 16\text{ cm}$) dao động cùng biên độ, cùng tần số $25\text{ Hz}$, cùng pha, coi biên độ sóng không đổi. Biết tốc độ truyền sóng là $80\text{ cm/s}$. Xét các điểm ở mặt chất lỏng nằm trên đường thẳng vuông góc với $AB$ tại $B$, dao động với biên độ cực tiểu. Điểm cách $B$ xa nhất, gần nhất bằng bao nhiêu?*

**Lời giải.** Gọi $M$ là điểm ở mặt chất lỏng nằm trên đường thẳng vuông góc với $AB$ tại $B$, dao động với biên độ cực tiểu như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ lời giải bài L1/549">
</figure>

Bước sóng: $\lambda = \dfrac{v}{f} = \dfrac{80}{25} = 3{,}2\text{ cm}$. Với hai nguồn cùng pha:
- Cực tiểu xa $B$ nhất (gần $O$ nhất) ứng với $x_{\min} = \dfrac{\lambda}{4}$ nên:
$$\sqrt{z^2 + AB^2} - z = 2 \cdot 0{,}25\lambda \implies \sqrt{z^2 + 16^2} - z = 2 \cdot 0{,}25 \cdot 3{,}2 \implies z = 79{,}2\text{ cm}.$$
- Cực tiểu gần $B$ nhất (xa $O$ nhất) ứng với $x_{\max} = \dfrac{n\lambda}{2} + \dfrac{\lambda}{4}$ nên $\sqrt{z^2 + AB^2} - z = n\lambda + 0{,}5\lambda$ với $n$ là số nguyên lớn nhất thỏa mãn:
$$n < \frac{OB - x_{\min} }{0{,}5\lambda} = \frac{8 - 0{,}8}{0{,}5 \cdot 3{,}2} = 4{,}5 \implies n = 4 \implies \sqrt{z^2 + 16^2} - z = 4 \cdot 3{,}2 + 1{,}6 \implies z = 1{,}69\text{ cm}.$$

*Nhận xét:* Chúc mừng các bạn ở Cần Thơ, Đồng Tháp, Thừa Thiên Huế, Tiền Giang có lời giải đúng. — *Đinh Thị Thái Quỳnh*

## Bài L2/549

*Đoạn mạch điện $AB$ gồm đoạn mạch $AM$ mắc nối tiếp với đoạn mạch $MB$. Trên đoạn $AM$ chứa biến trở và cuộn dây thuần cảm, trên đoạn $MB$ chứa tụ điện. Mắc vào hai đầu đoạn mạch điện áp xoay chiều có tần số góc $\omega$ (với $2\omega^2 LC = 3$). Khi $R = R_0$ thì công suất tiêu thụ trên đoạn mạch đạt cực đại, và điện áp giữa hai đầu đoạn mạch $AM$ có biểu thức là $u_{AM} = 240\sqrt{2}\cos\omega t\text{ (V)}$. Viết biểu thức điện áp giữa hai đầu của đoạn mạch $AB$.*

**Lời giải.** Sơ đồ mạch điện được biểu diễn như hình a, từ đó ta có giản đồ vectơ như hình b.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ sơ đồ mạch điện và giản đồ vectơ bài L2/549">
</figure>

Với $2\omega^2 LC = 3 \Rightarrow Z_L = 1{,}5 Z_C$ (1). Khi công suất trên mạch $AB$ cực đại: $R_0 = Z_L - Z_C = 0{,}5 Z_C$ (2). Từ (1) và (2) ta có quan hệ $Z_L = 3R_0$ và $Z_L = 1{,}5 Z_C = 3R_0$.

Theo giản đồ vectơ, độ lệch pha giữa $u_{AM}$ và $u_R$ là $\varphi_{AM}$: $\tan\varphi_{AM} = \dfrac{Z_L}{R} = 3 \Rightarrow \varphi_{AM} \approx 72^\circ$. Độ lệch pha giữa $u_{AB}$ và $u_R$ là $\varphi_{AB}$: $\tan\varphi_{AB} = \dfrac{Z_L - Z_C}{R} = 1 \Rightarrow \varphi_{AB} = 45^\circ$.

Vậy $u_{AB}$ trễ pha hơn $u_{AM}$ góc $27^\circ = \dfrac{3\pi}{20}\text{ (rad)} \Rightarrow$ pha của $u_{AB}$ là $\omega t - \dfrac{3\pi}{20}\text{ (rad)}$.

Ta có:
$$\frac{U_{AB} }{U_{AM} } = \sqrt{\frac{R^2 + (Z_L - Z_C)^2}{R^2 + Z_L^2} } = \sqrt{\frac{1}{5} } \implies U_{0AB} = U_{0AM} \cdot \frac{1}{\sqrt{5} } = 240 \cdot \frac{\sqrt{2} }{\sqrt{5} } = 48\sqrt{10}\text{ (V)}.$$
Vậy điện áp giữa hai đầu của đoạn mạch $AB$ là:
$$u_{AB} = 48\sqrt{10}\cos\left(\omega t - \frac{3\pi}{20}\right)\text{ (V)}.$$

*Nhận xét:* Hoan nghênh các bạn lớp 11 Lý, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp có lời giải đúng. — *Nguyễn Xuân Quang*
