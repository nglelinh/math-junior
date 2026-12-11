---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/143 – Bài 10/143)"
slug: "04-giai-bai-ky-truoc-143"
section: "Giải bài kỳ trước"
issue: 146
month: "11–12"
year: 1985
magazine_pages: "8–13"
lang: vi
permalink: /thtt/146/04-giai-bai-ky-truoc-143/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/143

*Giải phương trình*

$$\sqrt[3]{(x + a)^2} + \sqrt[3]{(x - a)^2} + \sqrt[3]{x^2 - a^2} = \sqrt[3]{a^2}.$$

**Lời giải** *(của nhiều bạn)*: Đặt $u = \sqrt[3]{x + a}$, $v = \sqrt[3]{x - a}$, phương trình đã cho tương đương với hệ

$$\begin{cases}
u^2 + v^2 + uv = \sqrt[3]{a^2} \\
u^3 - v^3 = 2a.
\end{cases}$$

Xét hai trường hợp:

**a)** $a \ne 0$. Chia 2 vế 2 phương trình cho nhau ta có

$$u - v = 2\sqrt[3]{a} \Rightarrow \left(\frac{u - v}{2}\right)^2 = \sqrt[3]{a^2} = u^2 + v^2 + uv \Leftrightarrow 3(u + v)^2 = 0 \Rightarrow u = -v.$$

Suy ra $\sqrt[3]{x + a} = -\sqrt[3]{x - a} \Rightarrow x = 0$.

**b)** $a = 0$. Từ $u^2 + v^2 + uv = (u + v/2)^2 + 3v^2/4 = 0$, suy ra $u = v = 0 \Rightarrow x = 0$.

Vậy trong mọi trường hợp, phương trình có một nghiệm $x = 0$. — *Đ.B.K*

## Bài 2/143

*Giải phương trình*

$$(\log_2 x)^2 + x\log_7(3 + x) = \log_2 x\left[\frac{x}{2} + 2\log_7(3 + x)\right].$$

**Lời giải:** Điều kiện đối với $x$: $x > 0$. Gọi $(*)$ là phương trình đã cho ta có:

$$\begin{aligned}
(*) &\Leftrightarrow \log_2 x\left(\log_2 x - \frac{x}{2}\right) - 2\log_7(3 + x)\left(\log_2 x - \frac{x}{2}\right) = 0 \\
&\Leftrightarrow \left(\log_2 x - \frac{x}{2}\right)\left[\log_2 x - 2\log_7(3 + x)\right] = 0 \\
&\Leftrightarrow \begin{cases} \log_2 x - \dfrac{x}{2} = 0 & (1) \\[6pt] \log_2 x - 2\log_7(3 + x) = 0. & (2) \end{cases}
\end{aligned}$$

**a)** Giải phương trình (1). Ta có:

$$(1) \Leftrightarrow x^2 = 2^x \Leftrightarrow \frac{\ln x}{x} = \frac{\ln 2}{2}. \tag{3}$$

(Dễ thấy $x = 2$ và $x = 4$ là các nghiệm của (3)).

Xét hàm số $f(x) = \frac{\ln x}{x}$. Ta có $f'(x) = \frac{1 - \ln x}{x^2}$. Suy ra $f'(x) > 0$ với $0 < x < e$, $f'(x) = 0$ với $x = e$, và $f'(x) < 0$ với $e < x < +\infty$.

Như thế vế trái của (3) là hàm đồng biến trong khoảng $(0, e]$ và nghịch biến trong khoảng $[e, +\infty)$. Trong khi vế phải của (3) là hàm hằng số. Suy ra (3) chỉ có nhiều nhất là $2$ nghiệm. Vì vậy ngoài các nghiệm $x = 2$ và $x = 4$ ra, (3) đồng thời cũng là (1), không còn nghiệm nào khác.

**b)** Giải phương trình (2). Đặt $y = \log_2 x$. Khi đó $x = 2^y$ và (2) trở thành:

$$y = 2\log_7(3 + 2^y) \Leftrightarrow \left(\frac{4}{7}\right)^y + 6\left(\frac{2}{7}\right)^y + 9\left(\frac{1}{7}\right)^y = 1. \tag{4}$$

Dễ thấy $y = 2$ là nghiệm của (4). Mặt khác, do vế trái của (4) là hàm nghịch biến trong toàn bộ miền xác định, trong khi vế phải là hàm hằng số, nên (4) chỉ có nhiều nhất là $1$ nghiệm. Do đó $y = 2$ là nghiệm duy nhất của (4). Khi đó $x = 4$ là nghiệm duy nhất của (2).

Tóm lại tất cả các nghiệm của phương trình đã cho là $x = 2$ và $x = 4$.

*Nhận xét:* Các bạn Mai Văn Huỳnh (Quy Nhơn), Dương Từ Bích Thảo (TP. Hồ Chí Minh), Nguyễn Tất Hiếu (Hà Nội) và Lưu Trọng Tuấn (TP. Hồ Chí Minh) có lời giải đúng. — *N.K.M*

## Bài 3/143

*Tìm giá trị lớn nhất của biểu thức:*

$$f(x, y, z) = \frac{|ab - xy|}{(x + y)z} + \frac{|ab - yz|}{(y + z)x} + \frac{|ab - zx|}{(z + x)y}$$

*khi $a \le x, y, z \le b$; $a > 0$.*

**Lời giải** *(của các bạn Nguyễn Tất Hiếu, 11A Tây Sơn, Hà Nội; Võ Kim Cương, 11K Lim Liên, Hà Nội; ...)*:

Trước hết, ta chứng minh bất đẳng thức:

$$\frac{|ab - xy|}{x + y} \le \frac{b - a}{2} \tag{1}$$

hay: $4(ab - xy)^2 \le (x + y)^2(b - a)^2$

$$\begin{aligned}
&\Leftrightarrow [2ab - 2xy - (x + y)(b - a)][2ab - 2xy + (x + y)(b - a)] \le 0 \\
&\Leftrightarrow [b(2a - x - y) + x(a - y) + y(a - x)][a(2b - x - y) + x(b - y) + y(b - x)] \le 0.
\end{aligned}$$

Thừa số thứ nhất ở vế trái là tổng của ba số nhỏ hơn hoặc bằng $0$. Thừa số thứ hai là tổng của ba số lớn hơn hoặc bằng $0$. Vậy (1) được chứng minh. Do $a > 0$ nên từ (1) suy ra:

$$\frac{|ab - xy|}{(x + y)z} \le \frac{b - a}{2z} \le \frac{b - a}{2a}.$$

Dấu $=$ xảy ra khi $x = y = z = a$ hoặc $x = y = b; z = a$.

Từ đó suy ra:

$$f(x, y, z) \le \frac{b - a}{2a} + \frac{b - a}{2a} + \frac{b - a}{2a} = \frac{3(b - a)}{2a}$$

hay $\max f(x, y, z) = \dfrac{3(b - a)}{2a}$ khi $x = y = z = a$. — *N.V.M*

## Bài 4/143

*Cho số $n$ tự nhiên. Đặt $b(n) = \min\{k + n/k : k \text{ tự nhiên}\}$. Chứng minh rằng $[b(n)] = [\sqrt{4n + 1}]$ (ở đây $[x]$ chỉ số nguyên lớn nhất không vượt quá $x$).*

**Lời giải** *(của bạn Trần Đình Nghĩa, lớp 12/6 Phan Châu Trinh, Đà Nẵng)*:

Xét hàm số $y = x + n/x$ với $x > 0$. Ta có $y' = 1 - n/x^2$ và bảng biến thiên sau:

| $x$ | $0$ | | $+\sqrt{n}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $y'$ | $\parallel$ | $-$ | $0$ | $+$ | |
| $y$ | $\parallel$ | $\searrow$ | | $\nearrow$ | |

Theo bảng biến thiên ta có:

$$\min_{k \in \mathbb{N}} \left\{k + \frac{n}{k}\right\} = \min\left\{[\sqrt{n}] + \frac{n}{[\sqrt{n}]},\; [\sqrt{n}] + 1 + \frac{n}{[\sqrt{n}] + 1}\right\}.$$

Mặt khác ta luôn chọn được số tự nhiên $a$ sao cho $(a + 1)^2 > n \ge a^2$ hay $[\sqrt{n}] = a$. Xét hai trường hợp:

**a)** Nếu $a^2 + a > n \ge a^2$ ta suy ra

$$b(n) = \min\left\{a + \frac{n}{a},\; a + 1 + \frac{n}{a + 1}\right\} = a + \frac{n}{a}$$

nên $[b(n)] = [a + n/a] = a + [n/a] = 2a$. Mặt khác khi đó $[\sqrt{4n + 1}] = 2a$.

**b)** Nếu $(a + 1)^2 > n \ge a^2 + a$ thì

$$b(n) = \min\left\{a + \frac{n}{a},\; a + 1 + \frac{n}{a + 1}\right\} = a + 1 + \frac{n}{a + 1}$$

nên $[b(n)] = [a + 1 + n/(a + 1)] = 2a + 1$. Mặt khác khi đó $[\sqrt{4n + 1}] = 2a + 1$.

Vậy với mọi giá trị của $n$ tự nhiên ta đều có $[b(n)] = [\sqrt{4n + 1}]$. — *Đ.B.K*

## Bài 5/143

*Tập $M = \{1, 2, \dots, 2n\}$ chia làm $k$ tập con rời nhau $M_1, M_2, \dots, M_k$, trong đó $k^3 + k < n$. Chứng minh rằng $\exists i, j \in \{1, 2, \dots, k\}$ ($i$ và $j$ có thể bằng nhau) và $k + 1$ số chẵn $2C_1, 2C_2, \dots, 2C_{k+1} \in M_i$ sao cho $2C_1 - 1, \dots, 2C_{k+1} - 1$ đều thuộc $M_j$.*

**Lời giải** *(Theo Mai Văn Huỳnh, 11A, trường PTTH Trưng Vương, Quy Nhơn)*:

Nhận thấy rằng tập $M$ chứa $n$ số chẵn. Các số chẵn đó được phân vào $k$ tập rời nhau $M_1, \dots, M_k$ và do $n > k$ (suy ra từ điều kiện đầu bài) nên theo nguyên lý Dirichlet phải tồn tại tập $M_i$ ($i \in \{1, 2, \dots, k\}$) chứa ít nhất $[n/k]$ số. Mặt khác do

$$[n/k] \ge [(k^3 + k)/k] = k^2 + 1$$

nên suy ra tập $M_i$ chứa ít nhất $k^2 + 1$ số chẵn. Xét $k^2 + 1$ số chẵn của $M_i$. Giả sử các số đó là $2C_1, 2C_2, \dots, 2C_{k^2+1}$. Xét $k^2 + 1$ số lẻ $2C_1 - 1, 2C_2 - 1, \dots, 2C_{k^2+1} - 1$. Các số lẻ này được phân vào $k$ tập rời nhau $M_1, \dots, M_k$ nên theo nguyên lý Dirichlet phải tồn tại tập $M_j$ ($j \in \{1, \dots, k\}$ và có thể $j = i$) chứa ít nhất $[(k^2 + 1)/k] + 1 = k + 1$ số (đpcm).

*Nhận xét:* Bạn Nguyễn Việt Trung (Lam Sơn, Thanh Hóa) cũng có lời giải đúng. — *N.K.M*

## Bài 6/143

*Cho cấp số cộng dương $a_1, a_2, \dots, a_n$; $n \ge 4$. Chứng minh rằng:*

$$\frac{a_1 + a_n}{\sqrt[n]{a_1 a_2 \dots a_n}} \ge \frac{2}{n}\left(\sqrt[n]{\frac{a_1^3}{a_2 a_3 a_4}} + \dots + \sqrt[n]{\frac{a_n^3}{a_1 a_2 a_3}}\right).$$

**Lời giải:** Với $a_i$, $i = \overline{1, n}$ là cấp số cộng ta có: $a_1 + a_2 + \dots + a_n = \frac{n}{2}(a_1 + a_n)$, nên bất đẳng thức cần chứng minh tương đương với bất đẳng thức:

$$\sum_{i=1}^{n} a_i \ge \sqrt[n]{a_1 a_2 \dots a_n}\left(\sqrt[n]{\frac{a_1^3}{a_2 a_3 a_4}} + \dots + \sqrt[n]{\frac{a_n^3}{a_1 a_2 a_3}}\right). \tag{1}$$

Theo bất đẳng thức Côsi cho $n$ số ta có:

$$\sqrt[n]{a_1 a_2 \dots a_n}\cdot\sqrt[n]{\frac{a_1^3}{a_2 a_3 a_4}} = \sqrt[n]{a_1^4 a_5 \dots a_n} \le \frac{4a_1 + a_5 + \dots + a_n}{n},$$

$$\dots$$

$$\sqrt[n]{a_1 a_2 \dots a_n}\cdot\sqrt[n]{\frac{a_n^3}{a_1 a_2 a_3}} = \sqrt[n]{a_4 a_5 \dots a_n^4} \le \frac{a_4 + a_5 + \dots + 4a_n}{n}.$$

Cộng vế với vế $n$ bất đẳng thức này, với chú ý tổng các vế phải bằng $\sum_{i=1}^{n} a_i$, nên bất đẳng thức (1) được chứng minh và do vậy bài toán đã được chứng minh xong.

*Nhận xét:* Các bạn Lê Quang Vịnh, Nguyễn Tuấn Khanh, Chu An Khoa (Hà Nội) và Đỗ Ngọc Minh Châu (Gia Lai Kon Tum) có lời giải tốt. — *T.V.T*

## Bài 7/143

*Chứng minh rằng trong tam giác bất kỳ tổng bán kính các đường tròn bàng tiếp không nhỏ hơn tổng ba đường cao.*

**Lời giải:** Gọi $S$ là diện tích; $a, b, c$ là các cạnh; $h_a, h_b, h_c$ là các đường cao tương ứng đỉnh $A, B, C$; $r_a, r_b, r_c$ là các bán kính của các đường tròn bàng tiếp tương ứng đỉnh $A, B, C$ và $p$ là nửa chu vi của $\triangle ABC$.

Vì $a, b, c$ là các cạnh của tam giác nên $(p - a)$, $(p - b)$, $(p - c)$ là các số dương nên, từ bất đẳng thức $[(p - a) + (p - b)]^2 \ge 4(p - a)(p - b)$ ta có:

$$\frac{(p - a) + (p - b)}{(p - a)(p - b)} \ge \frac{4}{p - a + p - b}$$

(chia cho các số dương), hay gọn hơn $\dfrac{1}{p - a} + \dfrac{1}{p - b} \ge \dfrac{4}{c}$.

Chứng minh tương tự ta cũng có: $\dfrac{1}{p - b} + \dfrac{1}{p - c} \ge \dfrac{4}{a}$ và $\dfrac{1}{p - a} + \dfrac{1}{p - c} \ge \dfrac{4}{b}$.

Cộng vế với vế $3$ bất đẳng thức trên ta có:

$$\frac{2}{p - a} + \frac{2}{p - b} + \frac{2}{p - c} \ge 2\left(\frac{2}{a} + \frac{2}{b} + \frac{2}{c}\right).$$

Nhân 2 vế với $S/2$ ta đi đến:

$$\frac{S}{p - a} + \frac{S}{p - b} + \frac{S}{p - c} \ge \frac{2S}{a} + \frac{2S}{b} + \frac{2S}{c}.$$

Vậy $r_a + r_b + r_c \ge h_a + h_b + h_c$. Dấu bằng xảy ra khi và chỉ khi $a = b = c$ tức là khi tam giác $ABC$ đều.

*Nhận xét:* Các bạn Nguyễn Tất Hiếu, Nguyễn Tuấn Khanh, Chu An Khoa (Hà Nội), Trần Đình Nghĩa (Đà Nẵng) và Nguyễn Trọng Tố (Thanh Hóa) có lời giải tốt. — *T.V.T*

## Bài 8/143

*Cho hai điểm $A$ và $B$ nằm ngoài đường tròn $O$. Dựng một đường tròn $K$ qua $A, B$ và cắt đường tròn $O$ theo một dây có chiều dài $d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-05-bai-8-143.svg' | relative_url }}" alt="Hình minh họa Bài 8/143">
  <figcaption>Hình minh họa Bài 8/143</figcaption>
</figure>

**Lời giải** *(Theo cách giải của nhiều bạn đọc)*:

Giả sử tâm $O$ của vòng tròn $(O)$ không nằm trên đường thẳng $(AB)$. Vẽ hai vòng tròn $(K_1)$ và $(K_2)$ tùy ý nhưng qua $A, B$ và cắt $(O)$ tương ứng ở $C, D$ và $E, F$. Khi đó các đường thẳng $AB, CD, EF$ phải đồng quy tại $S$ tâm đẳng phương của $(O), (K_1), (K_2)$. Nghĩa là các đường thẳng $CD$ và $EF$ luôn gặp nhau trên đường thẳng $AB$ cố định. Điều đó chứng tỏ $S$ phải cố định. (Vì nếu có $(K_3)$ cùng qua $A, B$ và cắt $(O)$ tại $G, H$ thì $GH$ cũng gặp $CD$ trên $AB$ tại chính điểm $S$ là giao của $AB$ và $CD$).

Do vậy $S$ hoàn toàn xác định, bằng cách dựng 1 vòng tròn $(K_1)$ tùy ý qua $A, B$ cắt $(O)$ ở $C, D$ rồi cho đường thẳng $CD$ cắt $AB$ ở $S$. Từ $S$ dựng 1 cát tuyến $(SEF)$ với $(O)$ sao cho $EF = d$ cho trước, là một bài toán quen biết ($(SEF)$ là tiếp tuyến vẽ từ $S$ với vòng tròn tâm $O$ bán kính $OI = \sqrt{R^2 - d^2/4} = \frac{1}{2}\sqrt{4R^2 - d^2}$ với $R$ là bán kính $(O)$). Cuối cùng vì $SA \cdot SB = SC \cdot SD = SE \cdot SF$ nên tứ giác $ABEF$ nội tiếp và đường tròn $(ABEF)$ chính là đường tròn $(K)$ phải dựng, thỏa mãn mọi điều kiện của bài toán. Rõ ràng là nếu $0 < d \le 2R$ thì trong trường hợp đó bài toán luôn có nghiệm (đặc biệt nếu $d = 2R$ thì chỉ có $1$ nghiệm).

Giả sử $O \in (AB)$ mà $OA \ne OB$ thì ta vẫn xác định được $S$ và bài toán cũng luôn có nghiệm với điều kiện $0 < d < 2R$. Còn $OA = OB$ thì $S$ ở vô tận (vì $CD \parallel AB$) do đó $EF$ cũng dựng được $\parallel AB$, với điều kiện $0 < d < 2R$, vì nếu $d = 2R$ thì $E, F, A, B$ thẳng hàng vì đường tròn suy biến thành đường thẳng. — *N.V.M*

## Bài 9/143

*Cho tứ diện $ABCD$ có thể tích là $V_1$. Một điểm $O$ tùy ý trong tứ diện đó. Trên $AO, BO, CO, DO$ kéo dài về phía $O$, ra ngoài tứ diện, lấy các điểm $A_1, B_1, C_1, D_1$ tương ứng, một cách tùy ý. Bốn mặt phẳng lần lượt qua $A_1, B_1, C_1, D_1$ và song song với các mặt $BCD, CDA, DAB, ABC$ cắt nhau tạo thành tứ diện mới có thể tích là $V_2$. Lần lượt nối $A_1, B_1, C_1, D_1$ với các đỉnh của các tam giác $BCD, CDA, DAB$ và $ABC$ tương ứng để được một thập nhị diện (các mặt đều là các tam giác) có thể tích là $V_3$. Chứng minh rằng $V_3^3 = V_1^2 \cdot V_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-06-bai-9-143-hinh-1.svg' | relative_url }}" alt="Hình 1 Bài 9/143: Khối đa diện ABCA'B'C'">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(của Nguyễn Tất Hiếu, lớp 11A, trường PTTH Tây Sơn, Hà Nội)*:

Trước tiên ta dễ dàng chứng minh được rằng: Hai tam giác $ABC$ và $A'B'C'$ đồng dạng phối cảnh trong không gian thì thể tích của khối đa diện $ABCA'B'C'$ tính được theo công thức:

$$V_{ABCA'B'C'} = \frac{1}{3} S_{ABC}\, h\, (k^2 + k + 1) \tag{1}$$

trong đó $k$ là tỷ số đồng dạng, $h$ là khoảng cách giữa hai mặt phẳng qua hai tam giác, $S_{ABC}$ là diện tích tam giác $ABC$ (hình 1).

Trở lại bài toán, ta gọi tứ diện mới tạo thành là $A'B'C'D'$; $S_{BCD}, S_{ACD}, S_{ABD}, S_{ABC}$ lần lượt là các diện tích của các tam giác $BCD, ACD, ABD, ABC$; $h_{BCD}, h_{ACD}, h_{ABD}, h_{ABC}$ lần lượt là các khoảng cách giữa các mặt phẳng qua các tam giác $BCD$ và $B'C'D'$, $ACD$ và $A'C'D'$, $ABD$ và $A'B'D'$, $ABC$ và $A'B'C'$. Ta nhận thấy hai tứ diện $ABCD$ và $A'B'C'D'$ là đồng dạng phối cảnh theo tỉ số $k$ nào đấy (có các mặt tương ứng song song). Vậy

$$V_2 = k^3 V_1. \tag{2}$$

Áp dụng công thức (1) ta có:

$$\begin{aligned}
V_{BCDB'C'D'} &= S_{BCD} h_{BCD} (k^2 + k + 1)/3, \\
V_{ACDA'C'D'} &= S_{ACD} h_{ACD} (k^2 + k + 1)/3, \\
V_{ABDA'B'D'} &= S_{ABD} h_{ABD} (k^2 + k + 1)/3, \\
V_{ABCA'B'C'} &= S_{ABC} h_{ABC} (k^2 + k + 1)/3.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-07-bai-9-143-hinh-2.svg' | relative_url }}" alt="Hình 2 Bài 9/143: Tứ diện ABCD và tứ diện ngoại tiếp A'B'C'D'">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đó ta tính được:

$$\begin{aligned}
V_2 &= V_1 + V_{BCDB'C'D'} + V_{ACDA'C'D'} + V_{ABDA'B'D'} + V_{ABCA'B'C'} \\
&= V_1 + (S_{BCD}h_{BCD} + S_{ACD}h_{ACD} + S_{ABD}h_{ABD} + S_{ABC}h_{ABC})(k^2 + k + 1)/3.
\end{aligned}$$

Kết hợp với (2) ta có:

$$V_1 k^3 = V_1 + (S_{BCD}h_{BCD} + S_{ACD}h_{ACD} + S_{ABD}h_{ABD} + S_{ABC}h_{ABC})(k^2 + k + 1)/3$$

hay

$$V_1(k - 1) = (S_{BCD}h_{BCD} + S_{ACD}h_{ACD} + S_{ABD}h_{ABD} + S_{ABC}h_{ABC})/3 = V_3 - V_1.$$

Vậy ta có $V_3 = V_1 k$. Từ đây và (2) ta sẽ có công thức cần chứng minh $V_3^3 = V_1^2 \cdot V_2$.

*Nhận xét:* Bạn Trần Đình Nghĩa (12/6 – Phan Châu Trinh, Đà Nẵng) cũng có lời giải tốt. Phần sau lời giải của bạn Hiếu hơi khác với lời giải ở đây. — *L.T.H*

## Bài 10/143

*Cho hình vuông $ABCD$, có tâm $O$ nằm trong mặt phẳng $[P]$ và hai nửa đường thẳng $Bx, Dy$ vuông góc với mặt phẳng $[P]$ và ở về cùng một phía của mặt phẳng ấy. Hai điểm $M, N$ chuyển động trên $Bx$ và $Dy$. Tìm quỹ tích các hình chiếu $I$ và $J$ của $O$ trên các mặt phẳng $[AMN]$ và $[CMN]$ trong trường hợp $BM + DN = MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-08-bai-10-143.svg' | relative_url }}" alt="Hình minh họa Bài 10/143">
  <figcaption>Hình minh họa Bài 10/143</figcaption>
</figure>

**Lời giải** *(của Mai Văn Huỳnh, lớp 11A, PTTH Trưng Vương, Quy Nhơn)*:

Hạ $OK \perp MN$, nối $AK$. Vì $[Bx, Dy] \perp [ABD]$ và $AO \perp BD$ nên $AO \perp [Bx, Dy] \Rightarrow MN \perp [AOK]$. Hạ $OI \perp AK$ thì $I$ là hình chiếu của $O$ lên $[AMN]$. Lấy $H$ là điểm giữa của $MN$ ta có $OH = (BM + DN)/2 = MN/2 = MH \Rightarrow \widehat{OMK} = \widehat{OMH} = \widehat{MOH}$.

Vì $OH$ là đường trung bình của hình thang $BMND$ nên $\widehat{BMO} = \widehat{MOH} = \widehat{OMK}$.

Vậy hai tam giác vuông $MBO$ và $MKO$ bằng nhau $\Rightarrow OK = OB$ (không đổi). Từ đó suy ra $K$ nằm trên nửa đường tròn đường kính $BD$ trong mặt phẳng $[Bx, Dy]$, trừ hai điểm $B$ và $D$.

Tam giác $AOK$ có $OK = OB = OA$ nên điểm $I$ là trung điểm của $AK$. Vậy $I$ nằm trên nửa đường tròn là ảnh của nửa đường tròn quỹ tích của $K$ qua phép vị tự tâm $A$ tỉ số $1/2$. Nửa đường tròn này có đường kính là đường trung bình $B_1D_1$ của tam giác $ABD$ (hình vẽ) và nằm trong mặt phẳng vuông góc với mặt phẳng của hình vuông $ABCD$ chứa $B_1D_1$.

Ngược lại, ta lấy bất kỳ điểm $I'$ nằm trên nửa đường tròn là ảnh của nửa đường tròn đường kính $BD$ qua phép vị tự tâm $A$, tỉ số $1/2$. Tia $AI'$ kéo dài gặp nửa đường tròn đường kính $BD$ trên $[Bx, Dy]$ tại điểm $K'$. Qua $K'$ vẽ tiếp tuyến với nửa đường tròn đường kính $BD$, lần lượt cắt $Bx$ và $Dy$ tại $M'$ và $N'$. Dễ dàng thấy $M'N' = BM' + DN'$ ($BM' = M'K'$, $DN' = K'N'$). Mặt khác $OK' = OB = OA$ và do $I'$ là ảnh của $K'$ qua phép vị tự tâm $A$, tỉ số $1/2$ cho nên $AI' = I'K'$. Từ đó thấy $OI' \perp AK'$. Ta lại có $M'N' \perp OK'$, $M'N' \perp OA \Rightarrow M'N' \perp [AOK'] \Rightarrow OI' \perp M'N'$.

Vậy $I'$ đúng là hình chiếu của $O$ lên mặt phẳng $[AM'N']$.

**Kết luận:** Quỹ tích của $I$ là nửa đường tròn, ảnh của nửa đường tròn đường kính $BD$ (trừ hai điểm $B, D$) trên $[Bx, Dy]$ qua phép vị tự tâm $A$ tỉ số $1/2$.

Một cách tương tự, quỹ tích của $J$ là nửa đường tròn đối xứng với nửa đường tròn quỹ tích của $I$ qua $[Bx, Dy]$.

*Nhận xét:* Nhiều bạn làm phần đảo không tốt. — *L.T.H*
