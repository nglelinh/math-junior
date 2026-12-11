---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 4/114 – 10/114 và Bài 1/115 – 3/115)"
slug: "03-giai-bai-ky-truoc-114-115"
section: "Giải bài kỳ trước"
author: "Phan Đức Chính, Nguyễn Đăng Phất và bạn đọc"
issue: 118
month: "3–4"
year: 1981
magazine_pages: "6–12"
lang: vi
permalink: /thtt/118/03-giai-bai-ky-truoc-114-115/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/118/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 118, tr. 6)</figcaption>
</figure>

## Bài 4/114

**Đề bài.** Cho $n$ là một số tự nhiên lớn hơn $1$, và giả sử có tất cả $k$ phân số tối giản dạng $a/b$ với $1 \le a \le b \le n$. Chứng minh rằng nếu

$$\frac{1}{n} = \frac{a_1}{b_1} < \frac{a_2}{b_2} < \dots < \frac{a_k}{b_k} = 1, \qquad (D_n)$$

thì ta có:

1. $a_{i+1} b_i - a_i b_{i+1} = 1$ với $1 \le i < k$,
2. $\dfrac{a_{i-1} + a_{i+1}}{b_{i-1} + b_{i+1}} = \dfrac{a_i}{b_i}$ với $2 \le i \le k - 1$,
3. $\dfrac{1}{b_1 b_2} + \dfrac{1}{b_2 b_3} + \dots + \dfrac{1}{b_{k-1} b_k} = 1 - \dfrac{1}{n}$.

**Lời giải.**

**(1)** Ta chứng minh bằng quy nạp theo $n$.

Khi $n = 2$, bài toán là hiển nhiên, vì khi đó dãy $(D_2)$ là $\frac{1}{2} < \frac{1}{1}$.

Giả thiết bài toán đã đúng cho $n$ ($n \ge 2$); ta chứng minh bài toán cho $n + 1$. Để ý rằng khi đó dãy $(D_{n+1})$ (ứng với $n + 1$) được suy ra từ dãy $(D_n)$ bằng cách bổ sung thêm tất cả các phân số tối giản dạng $r/(n+1)$, với $1 \le r < n + 1$.

Phân số đầu tiên của dãy $(D_{n+1})$ là $1/(n+1)$, phân số cuối cùng của dãy $(D_{n+1})$ là $1/1$, phân số này đã có mặt trong dãy $(D_n)$. Phân số thứ hai của dãy $(D_{n+1})$ là $1/n$ (phân số đầu tiên của dãy $(D_n)$). Quả vậy, trong trường hợp trái lại, phân số thứ hai của dãy $(D_{n+1})$ phải có dạng $r/(n+1)$, với $r \ge 2$ do đó $r/(n+1) < 1/n$, vậy $rn < n + 1$, điều này vô lý vì $n \ge 2$.

Bây giờ ta hãy xét một phân số tối giản dạng $r/(n+1)$ với $2 \le r < n + 1$. Như đã thấy, nó phải lọt vào giữa hai phân số $a_i/b_i$, $a_{i+1}/b_{i+1}$ của dãy $(D_n)$. Như vậy:

$$\frac{a_i}{b_i} < \frac{r}{n+1} < \frac{a_{i+1}}{b_{i+1}}. \tag{1}$$

Ta có theo giả thiết quy nạp:

$$\begin{aligned}
\frac{1}{b_i b_{i+1}} &= \frac{a_{i+1} b_i - a_i b_{i+1}}{b_i b_{i+1}} = \frac{a_{i+1}}{b_{i+1}} - \frac{a_i}{b_i} \\
&= \left(\frac{a_{i+1}}{b_{i+1}} - \frac{r}{n+1}\right) + \left(\frac{r}{n+1} - \frac{a_i}{b_i}\right) \\
&= \frac{a_{i+1}(n+1) - r b_{i+1}}{(n+1)b_{i+1}} + \frac{r b_i - a_i(n+1)}{(n+1)b_i} \\
&= \frac{A}{(n+1)b_{i+1}} + \frac{B}{(n+1)b_i},
\end{aligned} \tag{2}$$

với $A = a_{i+1}(n+1) - r b_{i+1}$, $B = r b_i - a_i(n+1)$ là những số nguyên. Do $(1)$, ta thấy rằng $A, B$ là những số dương, vậy $A \ge 1$, $B \ge 1$. Nếu $A > 1$ hoặc $B > 1$, thì từ $(2)$ suy ra:

$$n + 1 = A b_i + B b_{i+1} > b_i + b_{i+1}$$

hay

$$b_i + b_{i+1} \le n. \tag{3}$$

Để ý rằng do $a_i/b_i < a_{i+1}/b_{i+1}$, ta có:

$$\frac{a_i}{b_i} < \frac{a_i + a_{i+1}}{b_i + b_{i+1}} < \frac{a_{i+1}}{b_{i+1}},$$

như vậy do $(3)$ ta có phân số tối giản $a/b = (a_i + a_{i+1})/(b_i + b_{i+1})$ với $1 \le a < b \le n$, tức là phân số này phải có mặt trong dãy $(D_n)$, điều này vô lý vì trong dãy $(D_n)$, $a_i/b_i$ và $a_{i+1}/b_{i+1}$ là hai phân số đứng liền nhau.

Thành thử ta phải có $A = B = 1$, hay:

$$\begin{aligned}
a_{i+1}(n+1) - r b_{i+1} &= 1 \tag{4} \\
-a_i(n+1) + r b_i &= 1, \tag{5}
\end{aligned}$$

từ đây suy ra (nhớ rằng $a_{i+1} b_i - a_i b_{i+1} = 1$):

$$r = a_i + a_{i+1}, \qquad n + 1 = b_i + b_{i+1},$$

tức là

$$\frac{r}{n+1} = \frac{a_i + a_{i+1}}{b_i + b_{i+1}}.$$

Như vậy nếu một phân số tối giản dạng $r/(n+1)$ với $2 \le r < n + 1$ được xếp vào giữa hai phân số $a_i/b_i$, $a_{i+1}/b_{i+1}$ của dãy $(D_n)$, thì nó là phân số duy nhất được xếp vào giữa hai phân số ấy. Từ các hệ thức $(4)$ và $(5)$, và do giả thiết quy nạp, ta thấy rằng dãy $(D_{n+1})$ thỏa mãn điều kiện (1) của bài toán.

**(2)** Từ $a_{i+1} b_i - a_i b_{i+1} = a_i b_{i-1} - a_{i-1} b_i = 1$ suy ra ngay $a_i / b_i = (a_{i-1} + a_{i+1}) / (b_{i-1} + b_{i+1})$.

**(3)** Do $\dfrac{1}{b_i b_{i+1}} = \dfrac{a_{i+1}}{b_{i+1}} - \dfrac{a_i}{b_i}$ nên

$$\frac{1}{b_1 b_2} + \frac{1}{b_2 b_3} + \dots + \frac{1}{b_{k-1} b_k} = 1 - \frac{1}{n}.$$

*Nhận xét.* Dãy $(D_n)$ nêu trong bài toán được gọi là **dãy Fa-rây (Farey)** ứng với số tự nhiên $n$. Nó liên quan đến lý thuyết xấp xỉ các số vô tỷ bằng những số hữu tỷ, và lý thuyết các liên phân số. Gọi $\varphi(k)$ là số các số tự nhiên nguyên tố với $k$ và nhỏ hơn $k$ (hàm Ơle của $k$), thì có thể thấy ngay do lập luận trên rằng số các phân số trong dãy $(D_n)$ bằng $1 + \varphi(2) + \varphi(3) + \dots + \varphi(n)$.

## Bài 5/114

**Đề bài.** Tìm các giá trị nhỏ nhất và lớn nhất của hàm số

$$f(x, y) = \frac{a\sin^4 x + b\cos^4 y}{c\sin^2 x + d\cos^2 y} + \frac{a\cos^4 x + b\sin^4 y}{c\cos^2 x + d\sin^2 y}$$

trong đó $a, b, c, d$ là những hằng số dương.

**Lời giải** *(của nhiều bạn).* Đặt $f(x, y) = a f_1(x, y) + b f_2(x, y)$ với:

$$\begin{aligned}
f_1(x, y) &= \frac{\sin^4 x}{c\sin^2 x + d\cos^2 y} + \frac{\cos^4 x}{c\cos^2 x + d\sin^2 y}, \\
f_2(x, y) &= \frac{\cos^4 y}{c\sin^2 x + d\cos^2 y} + \frac{\sin^4 y}{c\cos^2 x + d\sin^2 y}.
\end{aligned}$$

**a) Giá trị lớn nhất.** Ta có:

$$f_1(x, y) \le \frac{\sin^4 x}{c\sin^2 x} + \frac{\cos^4 x}{c\cos^2 x} = \frac{1}{c}(\sin^2 x + \cos^2 x) = \frac{1}{c},$$

dấu đẳng thức đạt được khi và chỉ khi:

- hoặc $\cos^2 y = \cos^2 x = 0$,
- hoặc $\sin^2 y = \sin^2 x = 0$.

Tương tự $f_2(x, y) \le 1/d$, dấu đẳng thức cũng xảy ra trong điều kiện trên.

Thành thử giá trị lớn nhất của $f(x, y)$ bằng $\dfrac{a}{c} + \dfrac{b}{d}$.

**b) Giá trị nhỏ nhất.** Vì $c + d = c(\sin^2 x + \cos^2 x) + d(\cos^2 y + \sin^2 y)$ nên theo bất đẳng thức Côsi–Bunhiakôpxki, ta có:

$$(c + d) f_1(x, y) = \left[(c\sin^2 x + d\cos^2 y) + (c\cos^2 x + d\sin^2 y)\right]\left(\frac{\sin^4 x}{c\sin^2 x + d\cos^2 y} + \frac{\cos^4 x}{c\cos^2 x + d\sin^2 y}\right) \ge (\sin^2 x + \cos^2 x)^2 = 1.$$

Vậy:

$$f_1(x, y) \ge \frac{1}{c + d}.$$

Dấu đẳng thức chỉ xảy ra khi:

$$\frac{\sin^2 x}{c\sin^2 x + d\cos^2 y} = \frac{\cos^2 x}{c\cos^2 x + d\sin^2 y} = \frac{\sin^2 x + \cos^2 x}{c\sin^2 x + d\cos^2 y + c\cos^2 x + d\sin^2 y} = \frac{1}{c + d},$$

tức là

$$c + d = \frac{c\sin^2 x + d\cos^2 y}{\sin^2 x} = \frac{c\cos^2 x + d\sin^2 y}{\cos^2 x}$$

hay

$$\sin^2 x = \cos^2 y.$$

Tương tự, $f_2(x, y)$ đạt giá trị nhỏ nhất bằng $1/(c+d)$ khi $\sin^2 x = \cos^2 y$. Thành thử giá trị nhỏ nhất của $f(x, y)$ là $\dfrac{a + b}{c + d}$.

## Bài 6/114

**Đề bài.** Cho hàm số $f(x, y)$ của hai biến thực $x, y$, thỏa mãn các tính chất sau:

1. $f(x, y) = f(y, x)$ với mọi $x, y$,
2. $z f(x, y) = f(zx, zy)$ với mọi $x, y, z$,
3. $z + f(x, y) = f(z + x, z + y)$ với mọi $x, y, z$.

Hãy tính $f(1930, 1980)$.

**Lời giải** *(của nhiều bạn).* Ta có theo (1) và (2):

$$f(x, -x) = -f(-x, x) = -f(x, -x),$$

từ đó suy ra $f(x, -x) = 0$ với mọi $x$.

Từ kết quả này và từ (3), ta được:

$$f(x, y) = f\left(\frac{x + y}{2} + \frac{x - y}{2}, \; \frac{x + y}{2} - \frac{x - y}{2}\right) = \frac{x + y}{2} + f\left(\frac{x - y}{2}, \; -\frac{x - y}{2}\right) = \frac{x + y}{2}.$$

Thành thử

$$f(1930, 1980) = 1955.$$

*Nhận xét.* Có nhiều bạn đi đến kết quả trên, nhưng không gọt giũa lời giải, nên đã lập luận quá dài, có những chi tiết thừa.

## Bài 7/114

**Đề bài.** Cho đa thức $f(x) = a x^3 + b x^2 + c x + d$, thỏa mãn điều kiện:

$$|f(x)| \le 1 \quad \text{khi } |x| \le 1.$$

Chứng minh rằng khi $|x| \le 1$, ta có

$$|3ax^2 + 2bx + c| \le 9,$$

và không thể thay số $9$ bởi một số nhỏ hơn.

**Lời giải.** Ta chứng minh kết luận của bài toán với giả thiết nhẹ hơn, tức là chỉ giả thiết rằng:

$$|f(\pm 1)| \le 1, \qquad |f(\pm 1/2)| \le 1.$$

Đặt:

$$\begin{aligned}
A &= f(-1) = -a + b - c + d, \\
B &= f(-1/2) = -a/8 + b/4 - c/2 + d, \\
C &= f(1/2) = a/8 + b/4 + c/2 + d, \\
D &= f(1) = a + b + c + d.
\end{aligned}$$

Coi đây là một hệ $4$ phương trình bậc nhất của $4$ ẩn $a, b, c, d$, ta giải ra thì được:

$$\begin{aligned}
a &= -2A/3 + 4B/3 - 4C/3 + 2D/3, \\
b &= 2A/3 - 2B/3 - 2C/3 + 2D/3, \\
c &= A/6 - 4B/3 + 4C/3 - D/6, \\
d &= -A/6 + 2B/3 + 2C/3 - D/6,
\end{aligned}$$

do đó

$$\begin{aligned}
3ax^2 + 2bx + c &= (-2A + 4B - 4C + 2D)x^2 + (4A/3 - 4B/3 - 4C/3 + 4D/3)x + (A/6 - 4B/3 + 4C/3 - D/6) \\
&= (-A/6)(12x^2 - 8x - 1) + (4B/3)(3x^2 - x - 1) - (4C/3)(3x^2 + x - 1) + (D/6)(12x^2 + 8x - 1).
\end{aligned}$$

Theo giả thiết $A, B, C, D$ có giá trị tuyệt đối nhỏ hơn hay bằng $1$, vậy:

$$|3ax^2 + 2bx + c| \le \frac{1}{6}|12x^2 - 8x - 1| + \frac{4}{3}|3x^2 - x - 1| + \frac{4}{3}|3x^2 + x - 1| + \frac{1}{6}|12x^2 + 8x - 1|.$$

Có thể chứng minh dễ dàng rằng

$$|a + b| + |a - b| = 2\max(|a|, |b|).$$

Sử dụng kết quả này, ta thấy rằng khi $|x| \le 1$:

$$\begin{aligned}
|12x^2 - 8x - 1| + |12x^2 + 8x - 1| &= 2\max(|12x^2 - 1|, |8x|) \le 2 \cdot 11 = 22, \\
|3x^2 - x - 1| + |3x^2 + x - 1| &= 2\max(|3x^2 - 1|, |x|) \le 2 \cdot 2 = 4,
\end{aligned}$$

do đó khi $|x| \le 1$:

$$|3ax^2 + 2bx + c| \le \frac{22}{6} + \frac{16}{3} = 9.$$

Đa thức $f(x) = 4x^3 - 3x$ (đa thức Trêbưsép bậc $3$) thỏa mãn các điều kiện của bài toán và ta có trong trường hợp này $3ax^2 + 2bx + c = 12x^2 - 3$; trên đoạn $[-1, 1]$ biểu thức này có trị tuyệt đối lớn nhất bằng $9$ (khi $x = \pm 1$), vì vậy không thể thay số $9$ bởi một số nhỏ hơn.

*Nhận xét.* Bài toán trên là một trường hợp riêng (khi $n = 3$) của **định lý A. A. Mackôp (Markov)** sau đây:

*«Nếu $f(x)$ là một đa thức bậc $n$ và $|f(x)| \le 1$ khi $|x| \le 1$, thì $|f'(x)| \le n^2$ khi $|x| \le 1$; hơn nữa với các giả thiết ấy, $\max |f'(x)| = n^2$ trên đoạn $[-1, 1]$ chỉ khi $f(x) = \pm T_n(x)$, với $T_n(x)$ là đa thức Trêbưsép bậc $n$»* (Đa thức Trêbưsép bậc $n$ được xác định bởi hệ thức $T_n(\cos u) = \cos nu$ với mọi số thực $u$).

Phép chứng minh định lý Mackôp tổng quát khá phức tạp và vượt ngoài chương trình phổ thông. Nhiều bạn học sinh ở Hà Nội, TP. Hồ Chí Minh, Nghĩa Bình và Quốc học Huế đã có lời giải đúng cho bài toán này.

*Phan Đức Chính*

## Bài 8/114

**Đề bài.** Trong mặt phẳng cho bốn điểm $A, B, C, D$ trong đó không có ba điểm nào thẳng hàng. Gọi $A', B', C'$ lần lượt là hình chiếu vuông góc của điểm $D$ trên các đường thẳng $(BC), (CA), (AB)$ chứa các cạnh của tam giác $ABC$. Tam giác $A'B'C'$ gọi là *tam giác chiếu* của điểm $D$ trên tam giác $ABC$.

a) Chứng minh rằng bốn tam giác chiếu của bốn điểm đã cho trên các tam giác xác định bởi ba điểm còn lại là bốn tam giác đồng dạng.

b) Bốn điểm phẳng $A, B, C, D$ phải thỏa mãn điều kiện gì để bốn tam giác chiếu của mỗi điểm đó trên các tam giác xác định bởi ba điểm còn lại bằng nhau?

**Lời giải.**

**a) Cách 1** *(Tính độ dài các cạnh của tam giác chiếu của điểm $D$ trên tam giác $ABC$).*

Tam giác $A'B'C'$ nội tiếp đường tròn đường kính $AD$ (đối với tứ giác $AB'DC'$ nội tiếp đường tròn đường kính $AD$), do đó theo định lý hàm số sin ta có (hình 1):

$$\frac{B'C'}{\sin A} = DA, \quad \text{hay là: } B'C' = DA \cdot \sin A.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/118/figures/fig-03-h1.svg' | relative_url }}" alt="Hình 1: Tam giác chiếu A'B'C' của điểm D trên tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Mặt khác, cũng theo định lý hàm số sin, trong tam giác $ABC$ ta lại có $\dfrac{BC}{\sin A} = 2R$, hay $\sin A = \dfrac{BC}{2R}$ trong đó $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Từ đó suy ra:

$$B'C' = \frac{1}{2R} BC \cdot DA, \quad \text{hay là } B'C' = \frac{aa'}{2R_D} = k_D \cdot aa'; \tag{1}$$

Tương tự, ta có hai hệ thức nữa (xác định độ dài tất cả các cạnh của tam giác chiếu $T_D$ của điểm $D$ trên tam giác $ABC$):

$$C'A' = \frac{bb'}{2R_D} = k_D \cdot bb'; \tag{2}$$

$$A'B' = \frac{cc'}{2R_D} = k_D \cdot cc'. \tag{3}$$

(Trong đó ta đã đặt $BC = a$, $CA = b$, $AB = c$, $DA = a'$, $DB = b'$, $DC = c'$ và $R_A, R_B, R_C, R_D$ theo thứ tự là bán kính đường tròn ngoại tiếp các tam giác $BCD, CDA, DAB$ và $ABC$; $k_A = \dfrac{1}{2R_A}$, v.v...)

Từ $(1), (2), (3)$ suy ra điều phải chứng minh:

$$T_A \sim T_B \sim T_C \sim T_D \quad \text{với các tỷ số đồng dạng } k_A : k_B : k_C : k_D.$$

**Cách 2** *(Tính độ lớn các góc $A', B', C'$ của tam giác chiếu của điểm $D$ trên tam giác $ABC$).*

Đặt $\widehat{B'A'D} = \widehat{A_1}$, $\widehat{DA'C'} = \widehat{A_2}$; $\widehat{B'CD} = \widehat{C_1}$, $\widehat{C'BD} = \widehat{B_2}, \dots$ (hình 1).

Vì $DA'CB'$ và $DA'BC'$ là các tứ giác nội tiếp, nên ta có:

$$\widehat{A_1} = \widehat{C_1}, \quad \widehat{A_2} = \widehat{B_2}, \quad \text{suy ra: } \widehat{B'A'C'} = \widehat{C_1} + \widehat{B_2}.$$

Theo hình vẽ, ta có:

$$\widehat{C_1} + \widehat{B_2} = (\widehat{C} - \widehat{C_2}) + (\widehat{B} - \widehat{B_1}) = (\widehat{B} + \widehat{C}) - (\widehat{B_1} + \widehat{C_2}).$$

Mặt khác, trong tam giác $DBC$, ta có $\widehat{B_1} + \widehat{C_2} = 180^\circ - \widehat{BDC}$.

Do đó, ta được:

$$\widehat{B'A'C'} = \widehat{B} + \widehat{C} - (180^\circ - \widehat{BDC}),$$

tức là:

$$\widehat{A'} = \widehat{BDC} + (\widehat{B} + \widehat{C} - 180^\circ) = \widehat{BDC} - \widehat{BAC}.$$

Tương tự, ta được:

$$\widehat{B'} = \widehat{CDA} - \widehat{CBA}; \qquad \widehat{C'} = \widehat{ADB} - \widehat{ACB}.$$

Nếu để ý đến hướng của các tam giác $ABC, A'B'C'$ và ký hiệu $a, b, c, a', b', c'$ là các đường thẳng $(BC), (CA), (AB), (DA), (DB), (DC)$ và đưa vào góc định hướng của hai đường thẳng trong mặt phẳng thì ta có thể viết độ lớn (đại số) của các góc của tam giác chiếu $T_D$ của điểm $D$ trên tam giác $ABC$ như sau:

$$\widehat{A'} = (b', c') + (b, c); \quad \widehat{B'} = (c', a') + (c, a); \quad \widehat{C'} = (a', b') + (a, b)$$

(trong đó $(b, c) = -(c, b) = \widehat{(AC, AB)}$, v.v...).

Từ đó suy ra $T_A \sim T_B \sim T_C \sim T_D$ với độ lớn các góc được xác định bằng các hệ thức trên theo $6$ góc định hướng giữa các đường thẳng nối hai điểm một trong bốn điểm phẳng $A, B, C, D$ đã cho.

**b)** Từ câu a) (cách giải thứ nhất) suy ra ngay rằng:

$$T_A = T_B = T_C = T_D \iff k_A = k_B = k_C = k_D \iff R_A = R_B = R_C = R_D.$$

Nghĩa là: Các tam giác chiếu của mỗi điểm $A, B, C, D$ trên các tam giác xác định bởi ba điểm còn lại sẽ bằng nhau (toàn đẳng) khi và chỉ khi các đường tròn đi qua ba trong $4$ điểm phẳng đã cho bằng nhau: $(BCD) = (CDA) = (DAB) = (ABC)$ (trong đó $(ABC)$ là ký hiệu đường tròn đi qua ba điểm $A, B, C$).

Để cho gọn, ta ký hiệu $v_A, v_B, v_C, v_D$ theo thứ tự là các đường tròn $(BCD), (CDA), (DAB)$ và $(ABC)$. Có $2$ trường hợp xảy ra:

1. Nếu $v_A \neq v_B \neq v_C \neq v_D$ nghĩa là bốn điểm phẳng $A, B, C, D$ không cùng nằm trên một đường tròn, từ $v_A = v_D$ ta suy ra $(BCD)$ đối xứng với $(ABC)$ qua đường thẳng $(BC)$. Nói khác đi, điểm $D_A$ đối xứng của $D$ qua $(BC)$ nằm trên đường tròn $(ABC)$.

   Từ đó suy ra: $\widehat{(DB, DC)} = -\widehat{(AB, AC)}$.

   Tương tự, ta có: $\widehat{(DC, DA)} = -\widehat{(BC, BA)}$; $\widehat{(DA, DB)} = -\widehat{(CA, CB)}$.

   Vậy $D$ trùng với trực tâm của tam giác $ABC$. Từ đó suy ra bốn điểm phẳng $A, B, C, D$ có tính chất sau đây: mỗi điểm là trực tâm của tam giác xác định bởi ba điểm còn lại. Bộ bốn điểm phẳng có tính chất này gọi là một **tứ điểm trực tâm**. Ngoài ra, lưu ý thêm rằng, trong trường hợp này (bốn điểm $A, B, C, D$ không cùng thuộc một đường tròn), các tam giác chiếu không những bằng nhau mà còn *trùng nhau*.

2. Nếu bốn điểm $A, B, C, D$ cùng nằm trên một đường tròn: $D \in v_D(A, B, C)$, thế thì ba điểm $A', B', C'$ thẳng hàng (định lý về đường thẳng Simson); nói khác đi là: các tam giác chiếu của mỗi điểm đó *suy biến* thành đoạn thẳng. Hơn nữa, theo lý luận trên, bốn đoạn thẳng (bốn tam giác suy biến) này bằng nhau.

*Nhận xét.* Về câu b), hầu hết các bạn đều biện luận thiếu chặt chẽ, bỏ sót trường hợp bốn điểm phẳng $A, B, C, D$ cùng thuộc một đường tròn.

## Bài 9/114

**Đề bài.** Cho mặt cầu tâm $O$ bán kính $R$ và một điểm $P$ cố định nằm trong mặt cầu ($OP = d < R$). Ba dây cung thay đổi $AA', BB', CC'$ của mặt cầu luôn luôn đi qua điểm $P$ và vuông góc đôi một tại $P$, tạo nên một khối tám mặt $(K)$ nội tiếp mặt cầu đã cho, nhận các đầu nút $AA', BB', CC'$ của ba dây cung đó làm các đỉnh. Hỏi trong số những khối tám mặt $(K)$ nội tiếp mặt cầu đã cho tạo thành bằng cách nêu trên, khối nào có thể tích lớn nhất, khối nào có thể tích nhỏ nhất? Tính các giá trị lớn nhất và nhỏ nhất đó của thể tích khối tám mặt $(K)$ nội tiếp mặt cầu đã cho theo $R$ và $d = OP$.

**Lời giải.** Trước hết ta chứng minh bổ đề sau đây:

$$AA'^2 + BB'^2 + CC'^2 = \text{const}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/118/figures/fig-03-h2.svg' | relative_url }}" alt="Hình 2: Mặt cầu tâm O với ba dây cung vuông góc đi qua P và hình hộp chữ nhật dựng từ các trung điểm và hình chiếu">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy, gọi $A'', B'', C''$ lần lượt là trung điểm của các dây cung $AA', BB'$ và $CC'$; $O_a, O_b, O_c$ lần lượt là hình chiếu (vuông góc) của $O$ trên các mặt phẳng $(BB', CC')$, $(CC', AA')$ và $(AA', BB')$. Thế thì $O, P$; $O_a, A''$; $O_b, B''$; $O_c, C''$ là $4$ cặp đỉnh đối diện của một hình hộp chữ nhật (hình 2).

Đặt $OO_a = d_a$, $OO_b = d_b$, $OO_c = d_c$, ta được:

$$d^2 = d_a^2 + d_b^2 + d_c^2.$$

Ta có $AA'^2 = 4(R^2 - d_b^2 - d_c^2) = 4(R^2 - d^2 + d_a^2)$. Tương tự, ta được:

$$BB'^2 = 4(R^2 - d^2 + d_b^2); \qquad CC'^2 = 4(R^2 - d^2 + d_c^2).$$

Từ đó suy ra:

$$AA'^2 + BB'^2 + CC'^2 = 4(3R^2 - 2d^2) = k \quad \text{(không đổi)}.$$

Bổ đề đã được chứng minh xong.

Bây giờ ta tính thể tích khối tám mặt $(K)$ ($ABC A'B'C'$) nội tiếp mặt cầu đã cho. $(K)$ có thể xem là hình tạo bởi hai hình chóp tứ giác $C(ABA'B')$ và $C'(ABA'B')$ có chung đáy $ABA'B'$ và úp đáy vào nhau. Do đó:

$$V = V(K) = \frac{1}{3} S_{ABA'B'} \times CC' = \frac{1}{6} AA' \cdot BB' \cdot CC'.$$

**a)** $V = \max \iff 36V^2 = \max \iff AA'^2 \cdot BB'^2 \cdot CC'^2 = \max$.

Mặt khác, theo bổ đề trên thì $AA'^2 + BB'^2 + CC'^2 = k = \text{const}$. Bởi vậy, theo bất đẳng thức Côsi, ta có:

$$\sqrt[3]{AA'^2 \cdot BB'^2 \cdot CC'^2} \le \frac{AA'^2 + BB'^2 + CC'^2}{3} = \frac{4(3R^2 - 2d^2)}{3} = \text{const}.$$

Dấu $=$ xảy ra khi và chỉ khi $AA'^2 = BB'^2 = CC'^2$, tức là khi $AA' = BB' = CC'$.

Vậy ta được:

$$V = \max \iff AA' = BB' = CC'.$$

Đồng thời:

$$36V_{\max}^2 = AA'^2 \cdot BB'^2 \cdot CC'^2 = (AA'^2)^3 = \left[4\left(R^2 - \frac{2}{3}d^2\right)\right]^3 = 64\left(R^2 - \frac{2}{3}d^2\right)^3$$

$$\implies V_{\max}^2 = \frac{64}{36}\left(R^2 - \frac{2}{3}d^2\right)^3 \implies V_{\max} = \frac{4}{3}\sqrt{\left(R^2 - \frac{2}{3}d^2\right)^3}.$$

$(K)$ có $V = \max$ khi và chỉ khi các dây cung $AA', BB', CC'$ bằng nhau và chứa các cạnh của một hình lập phương nhận $OP$ làm một đường chéo, nghĩa là khi các dây cung $AA', BB', CC'$ đi qua $P$ tạo với đường thẳng $(PO)$ một góc $\varphi = \arccos\sqrt{\dfrac{1}{3}}$.

**b)** $V(K) = \min \iff 36V^2 = \min \iff AA'^2 \cdot BB'^2 \cdot CC'^2 = \min$.

*Cách 1.*

$$V = \min \iff 36V^2 = AA'^2 \cdot BB'^2 \cdot CC'^2 = 4^3(R^2 - d^2 + d_a^2)(R^2 - d^2 + d_b^2)(R^2 - d^2 + d_c^2) = \min.$$

Khai triển ra, ta được:

$$\begin{aligned}
(R^2 - d^2 + d_a^2)(R^2 - d^2 + d_b^2)(R^2 - d^2 + d_c^2) &= (R^2 - d^2)^3 + (R^2 - d^2)^2(d_a^2 + d_b^2 + d_c^2) \\
&\quad + (R^2 - d^2)(d_a^2 d_b^2 + d_b^2 d_c^2 + d_c^2 d_a^2) + d_a^2 d_b^2 d_c^2 \\
&\ge (R^2 - d^2)^3 + (R^2 - d^2)^2 d^2 = R^2(R^2 - d^2)^2.
\end{aligned}$$

Từ đó suy ra: $V \ge \dfrac{4}{3} R(R^2 - d^2)$.

$$\begin{aligned}
V = \min = \frac{4}{3} R(R^2 - d^2) &\iff (d_a d_b)^2 + (d_b d_c)^2 + (d_c d_a)^2 = 0 \\
&\iff d_a d_b = d_b d_c = d_c d_a = 0 \\
&\iff \text{hai trong ba giá trị } d_a, d_b, d_c \text{ phải bằng } 0 \text{ và giá trị còn lại phải bằng } d.
\end{aligned}$$

Nghĩa là một trong ba dây cung $AA', BB', CC'$ là đường kính của mặt cầu, hai dây kia nằm trong mặt phẳng vuông góc với $OP$ tại $P$ đồng thời là hai đường kính vuông góc tại $P$ của thiết diện của mặt cầu vuông góc với $OP$ tại $P$.

*Cách 2.* Đặt $AA'^2 = \alpha$, $BB'^2 = \beta$, $CC'^2 = \gamma$. Khi đó:

$$\min(\alpha, \beta, \gamma) = m = 4(R^2 - d^2) \le \alpha, \beta, \gamma \le M = 4R^2 = \max(\alpha, \beta, \gamma),$$

đồng thời $\alpha + \beta + \gamma = M + 2m = k$, và $V(K) = \min \iff 36V^2 = \min \iff \alpha\beta\gamma = \min$.

Đặt $\alpha = m + \alpha'$, $\beta = m + \beta'$, $\gamma = m + \gamma'$ (trong đó $\alpha', \beta', \gamma' \ge 0$ và $\alpha' + \beta' + \gamma' = M - m = 4d^2$). Khi đó:

$$\begin{aligned}
\alpha\beta\gamma &= (m + \alpha')(m + \beta')(m + \gamma') \\
&= m^3 + m^2(\alpha' + \beta' + \gamma') + m(\alpha'\beta' + \beta'\gamma' + \gamma'\alpha') + \alpha'\beta'\gamma' \\
&\ge m^3 + m^2(\alpha' + \beta' + \gamma').
\end{aligned}$$

Suy ra:

$$\min(\alpha\beta\gamma) = 4^3\left[(R^2 - d^2)^3 + (R^2 - d^2)^2 d^2\right] = 4^3 R^2 (R^2 - d^2)^2,$$

đạt được khi $\alpha'\beta' = \beta'\gamma' = \gamma'\alpha' = 0 \iff 2$ trong $3$ giá trị $\alpha', \beta', \gamma'$ phải bằng $0$. Từ đó cũng đi tới kết luận như đã nêu ở trên (cách 1).

*Nguyễn Đăng Phất*

## Bài 10/114

**Đề bài.** Gọi $V$ là thể tích, $S$ là diện tích toàn phần của một tứ diện tùy ý trong không gian. Chứng minh rằng

$$S^3 \ge 216\sqrt{3}\, V^2.$$

Dấu đẳng thức chỉ xảy ra đối với tứ diện đều.

Các bạn xem lời giải bài toán này trong bài *«Vài ước lượng hình học»* (phần hình học không gian) đã đăng trong báo *Toán học và Tuổi trẻ* số 5+6/1980.

*Nhận xét.* Có lẽ đây là một trong những bài toán khó nhất trong kỳ thi này. Nhiều bạn đã thấy thực chất đây là một bài toán đại số, nhưng do sự lẫn lộn giữa trực quan hình học với suy luận chặt chẽ, nên không bạn nào đã có lời giải gửi đến thật hoàn chỉnh.

## Bài 1/115

**Đề bài.** Chứng minh rằng số

$$A = 3^{2^{1930}} + 2^{9^{1945}} - 19^{5^{1890}}$$

chia hết cho $7$. Tìm chữ số cuối cùng của số thương.

**Lời giải.** Ta có:

- $3^6 \equiv 1 \pmod{7}$ nên $3^{2^{1930}} = 3^{6n + 4} \equiv 4 \pmod{7}$,
- $2^3 \equiv 1 \pmod{7}$ nên $2^{9^{1945}} \equiv 1 \pmod{7}$,
- $5^{1890} = (6 - 1)^{1890} = 3m + 1$ nên $-19^{5^{1890}} \equiv 2^{5^{1890}} = 2^{3m + 1} \equiv 2 \pmod{7}$.

Vậy

$$A = 3^{2^{1930}} + 2^{9^{1945}} - 19^{5^{1890}} \equiv 4 + 1 + 2 \equiv 0 \pmod{7},$$

tức là $A \vdots 7$.

Ta tìm chữ số cuối cùng của $A$.

- Vì $3^2 \equiv -1 \pmod{5}$ nên $3^{2^{1930}} \equiv 1 \pmod{5}$,
- $2^4 \equiv 1 \pmod{5}$ nên $2^{9^{1945}} = 2^{4k + 1} \equiv 2 \pmod{5}$,
- $19^{5^{1890}} = (20 - 1)^{5^{1890}} \equiv -1 \pmod{5}$.

Vậy $A \equiv 1 + 2 + 1 \equiv 4 \pmod{5}$. Vì $A$ là số chẵn nên $A$ có chữ số cuối cùng là $4$.

Từ đó suy ra chữ số tận cùng của số thương là **$2$**.

## Bài 2/115

**Đề bài.** Giả sử $a, b, c$ là ba số nguyên sao cho các tam thức $ax^2 + bx + c$ và $ax^2 + bx - c$ phân tích được thành tích của hai nhị thức với hệ số nguyên. Chứng minh rằng $abc$ chia hết cho $30$.

**Lời giải** *(của Nguyễn Văn Kỳ Châu, Quảng Nam – Đà Nẵng).*

Các tam thức nói trong đầu bài phân tích được thành tích hai nhị thức với hệ số nguyên nên chúng có nghiệm hữu tỷ, vậy các biệt số của chúng là các số chính phương:

$$\begin{aligned}
b^2 - 4ac &= m^2, \\
b^2 + 4ac &= n^2.
\end{aligned}$$

**a)** Nếu $b \vdots 2$ thì $abc \vdots 2$. Nếu $b = 2k + 1$ thì $b^2 = 4k(k + 1) + 1 \equiv 1 \pmod{8}$.

Vậy $4ac \equiv 0 \pmod{8} \implies ac \vdots 2$, tức $abc \vdots 2$.

**b)** Nếu $b \vdots 3$ thì $abc \vdots 3$. Nếu $b$ không chia hết cho $3$ thì $b^2 = (3l \pm 1)^2 \equiv 1 \pmod{3}$:

- Nếu $ac \equiv 1 \pmod{3}$ thì $m^2 \equiv 2 \pmod{3}$,
- Nếu $ac \equiv 2 \pmod{3}$ thì $n^2 \equiv 2 \pmod{3}$.

Các điều kiện trên không thể có vì bình phương của một số nguyên chỉ có thể $\equiv 0, 1 \pmod{3}$.

Vậy $ac \vdots 3$, tức $abc \vdots 3$.

**c)** Nếu $b \vdots 5$ thì $abc \vdots 5$. Nếu $b$ không chia hết cho $5$ thì $b^2 \equiv \pm 1 \pmod{5}$.

Giả sử $ac$ không chia hết cho $5$, ta có $4ac \equiv \pm 1 \pmod{5}$ hoặc $4ac \equiv \pm 2 \pmod{5}$. Khi đó một trong hai biệt số nói ở trên có dạng $5p \pm 2$, không là số chính phương. Vậy $ac \vdots 5$, tức $abc \vdots 5$.

Tóm lại, tích $abc$ chia hết cho các số nguyên tố $2, 3, 5$ nên $abc \vdots 30$.

## Bài 3/115

**Đề bài.** Giả sử $a, b, c$ là ba số nguyên đôi một nguyên tố cùng nhau, thỏa mãn phương trình

$$x^2 + y^2 = z^2.$$

Xác định xem trong dãy $\{u_k\}$ với số hạng tổng quát

$$u_k = \frac{a^{2^k} + b^{2^k} + c^{2^k}}{(ab)^{2^k} + (bc)^{2^k} + (ca)^{2^k}}$$

có bao nhiêu phân số tối giản.

**Lời giải** *(của Quang Đại và Trường Sơn, lớp 8 chuyên toán, trường Đại học Tổng hợp Hà Nội).*

Trong dãy $\{u_k\}$, vai trò của $a, b, c$ như nhau, nên có thể giả thử $a^2 + b^2 = c^2$.

Từ đẳng thức đó và từ giả thiết $a, b, c$ đôi một nguyên tố cùng nhau, suy ra trong ba số $a, b, c$ phải có một số chẵn và hai số lẻ. Trong phân số $u_k$, ta đặt tử số bằng $A_k$ và mẫu số bằng $B_k$.

**1)** $u_1 = \dfrac{a^2 + b^2 + c^2}{(ab)^2 + (bc)^2 + (ca)^2} = \dfrac{2c^2}{(ab)^2 + c^4}$.

Mẫu số $B_1$ là lẻ, $c^4 \vdots c^2$, $(ab)^2$ nguyên tố cùng nhau với $c^2$, vậy $u_1$ là phân số tối giản.

**2)** Với $k \ge 2$, đặt $D = (a^4 + b^4 + c^4)/2$, ta chứng minh $A_k \vdots D$ và $B_k \vdots D$.

Ta có:

$$\begin{aligned}
A_2 &= a^4 + b^4 + c^4 = 2D \vdots D, \\
B_2 &= (ab)^4 + (bc)^4 + (ca)^4 = a^4 b^4 + c^4(a^4 + b^4 + c^4) - c^8 \\
&= 2D c^4 + (a^2 b^2 - c^4)(a^2 b^2 + c^4).
\end{aligned}$$

Nhưng $a^4 + b^4 = (a^2 + b^2)^2 - 2a^2 b^2 = c^4 - 2a^2 b^2$, tức là

$$a^2 b^2 - c^4 = \frac{c^4 - (a^4 + b^4)}{2} - c^4 = -D.$$

Vậy $B_2 \vdots D$.

Giả thử $A_k$ và $B_k$ đều chia hết cho $D$, ta chứng minh $A_{k+1}$ và $B_{k+1}$ cũng chia hết cho $D$. Ta có:

$$A_{k+1} = a^{2^{k+1}} + b^{2^{k+1}} + c^{2^{k+1}} = \left(a^{2^k} + b^{2^k} + c^{2^k}\right)^2 - \left[2(ab)^{2^k} + 2(bc)^{2^k} + 2(ca)^{2^k}\right],$$

tức là

$$A_{k+1} = A_k^2 - 2B_k. \tag{1}$$

Tương tự:

$$B_{k+1} = (ab)^{2^{k+1}} + (bc)^{2^{k+1}} + (ca)^{2^{k+1}} = \left[(ab)^{2^k} + (bc)^{2^k} + (ca)^{2^k}\right]^2 - \left[2(ab^2 c)^{2^k} + 2(bc^2 a)^{2^k} + 2(ca^2 b)^{2^k}\right],$$

tức là

$$B_{k+1} = B_k^2 - 2(abc)^{2^k} A_k. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

Như vậy với $k \ge 2$ thì $A_k \vdots D$ và $B_k \vdots D$. $D$ là số nguyên vì $(a^4 + b^4 + c^4)$ là số chẵn (và $D > 1$). Vậy với mọi $k \ge 2$ thì $u_k$ không tối giản.

Tóm lại trong dãy $\{u_k\}$ chỉ có $u_1$ là phân số tối giản.
