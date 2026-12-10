---
layout: thtt_article
title: "Giải các bài toán số 149 (Bài 1/149 – Bài 12/149)"
slug: "03-giai-bai-ky-truoc-149"
section: "Giải bài kỳ trước"
issue: 152
month: "11–12"
year: 1986
magazine_pages: "5–10"
lang: vi
permalink: /thtt/152/03-giai-bai-ky-truoc-149/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 152, tr. 5)</figcaption>
</figure>

## Bài 1/149

**Đề bài.** Gọi $T(n)$ là số ước số của số tự nhiên $n$. $[x]$: ký hiệu số nguyên lớn nhất không vượt quá $x$. Chứng minh rằng với mọi số tự nhiên $n$ ta có:

$$T(1) + T(2) + \dots + T(n) = [n/1] + [n/2] + \dots + [n/n].$$

*Lời giải (dựa theo Nguyễn Hữu Phương, 10CT, Quốc học Huế).*

Gọi $A$ là tập tất cả các cặp số $(x, d)$ trong đó $x \vdots d$ và $x, d$ là các số tự nhiên: $1 \le x, d \le n$. Với mỗi $x$ cố định thì rõ ràng có $T(x)$ cặp số $(x, d)$. Vậy khi cho $x$ lần lượt nhận các giá trị từ $1$ đến $n$ ta có số phần tử của $A$ chính là

$$T(1) + T(2) + \dots + T(n).$$

Mặt khác $A$ chính là tập tất cả các cặp số $(kd, d)$ trong đó $k, d$ là các số tự nhiên: $1 \le kd \le n$ hay $1 \le k \le n/d$ hay $1 \le k \le [n/d]$ (do $k$ là số tự nhiên). Với mỗi $d$ cố định thì rõ ràng ta có $[n/d]$ cặp số $(kd, d)$. Vậy khi cho $d$ lần lượt nhận các giá trị từ $1$ đến $n$ ta có số phần tử của $A$ chính là

$$[n/1] + [n/2] + [n/3] + \dots + [n/n].$$

Vậy $T(1) + T(2) + \dots + T(n) = [n/1] + [n/2] + \dots + [n/n]$.

*Nhận xét:*
- Các bạn Lê Đình Thông (10CT Quốc học Huế), Đoàn Quốc Chiến ($A_0$10 ĐHTH Hà Nội), Trần Trọng Hùng (11CT ĐHSP Hà Nội I), Phạm Quỳnh Thư (11CT PTTH Lê Quý Đôn, Nha Trang), Trương Văn Đại (11T PTTH Nguyễn Trung Trực, Rạch Giá, Kiên Giang), Đoàn Anh Trung (11 PTTH Phan Bội Châu, Nghệ Tĩnh), Nguyễn Quang Hưng (12A PTTH Quang Trung, Quy Nhơn) có lời giải tương tự nhưng chỉ bạn Phương có cách diễn đạt sáng rõ nhất.
- Đa số các bạn khác giải theo phương pháp quy nạp.
- Nếu xét cả các ước nguyên âm thì phải nhân vế phải với $2$.

*Đ.B.K*

## Bài 2/149

**Đề bài.** Khi viết $\sqrt{2}$ dưới dạng số thập phân, trong $1986$ chữ số thập phân đầu của nó liệu có thể có $1000$ chữ số liền nhau có cùng một giá trị $c$ nào đó hay không?

*Lời giải.*

Giả sử trong biểu diễn thập phân của $\sqrt{2}$ có $l$ số $c$ đứng liền nhau:

$$\sqrt{2} = 1, a_1 a_2 \dots a_k \underbrace{c\, c \dots c}_{l} \dots$$

Ta chứng minh $k \ge l - 2$.

Thật vậy, đặt $\alpha = 1, a_1 a_2 \dots a_k + \dfrac{c}{9} \cdot 10^{-k}$.

Vì $1/9 = 0,11\dots$ nên bắt đầu từ vị trí $k + 1$ trở đi chữ số thập phân của $\alpha$ là $c$.

Suy ra, $\sqrt{2}$ và $\alpha$ chỉ có thể khác nhau từ vị trí thập phân thứ $k + l + 1$ trở đi. Do đó

$$|\sqrt{2} - \alpha| \le 10^{-(k+l)}.$$

Nhân hai vế với $\sqrt{2} + \alpha$ và chú ý rằng $\sqrt{2} + \alpha < 4$ ta được:

$$|2 - \alpha^2| < 4 \cdot 10^{-(k+l)}. \tag{1}$$

Nhận xét rằng $9 \cdot 10^k \alpha$ là một số nguyên nên nếu nhân hai vế của $(1)$ với $81 \cdot 10^{2k}$ ta được:

$$|162 \cdot 10^{2k} - (9 \cdot 10^k \cdot \alpha)^2| < 364 \cdot 10^{k-l}. \tag{2}$$

*(Ghi chú: $81 \times 4 = 324 < 364$, bất đẳng thức $(2)$ vẫn đúng.)*

Nếu $k - l \le -3$ thì từ $(2)$ suy ra $162 \cdot 10^{2k} = (9 \cdot 10^k \cdot \alpha)^2$ hay $162$ là một số chính phương, điều này mâu thuẫn. Vậy phải có $k - l > -3$ hay $k \ge l - 2$. Áp dụng vào bài toán trong trường hợp $k + l \le 1986$ thì $2l - 2 \le k + l \le 1986$, do vậy $l \le 994 < 1000$. Bài toán được giải đáp.

*Nhận xét:* Bạn Đoàn Quốc Chiến ($A_0$10 ĐHTH Hà Nội) có lời giải đúng.

*N.V.M*

## Bài 3/149

**Đề bài.** Chứng minh rằng, nếu: $a\sin x + b\cos\sqrt{2}x \ge 0$ với mọi giá trị của $x$ thì $a = b = 0$.

*Lời giải — Cách 1 (của nhiều bạn).*

Đặt $f(x) = a\sin x + b\cos\sqrt{2}x$.

Theo bài ra ta có:

$$f(0) = b \ge 0. \tag{1}$$

Mặt khác:

$$f(\pi) = b\cos\sqrt{2}\pi \ge 0. \tag{2}$$

Do $\pi < \sqrt{2}\pi < 3\pi/2$ nên $\cos\sqrt{2}\pi < 0$ và vì thế từ $(2)$ suy ra $b \le 0$ $(3)$. Kết hợp $(1)$ và $(3)$ ta được $b = 0$. Khi đó $f(x) = a\sin x \ge 0$ với mọi giá trị của $x$. Từ đây dễ dàng suy ra $a = 0$.

Tóm lại ta có $a = b = 0$ (đpcm).

*Cách 2 (của Nguyễn Thanh Hoàn, 10 chuyên lý, PTTH Lê Quý Đôn, Nha Trang).*

Theo bài ra ta có:

$$a\sin x + b\cos\sqrt{2}x \ge 0$$

và $a\sin(-x) + b\cos[\sqrt{2}(-x)] \ge 0$ với mọi giá trị của $x$.

Cộng vế với vế hai bất đẳng thức trên ta được

$$2b\cos\sqrt{2}x \ge 0 \quad \text{với mọi giá trị của } x.$$

Khi $x$ thay đổi trên trục số, $\cos\sqrt{2}x$ có dấu biến thiên nên bất đẳng thức trên chỉ xảy ra khi $b = 0$. Khi đó ta có $a\sin x \ge 0$ với mọi $x$ và từ đây dễ dàng suy ra $a = 0$.

*N.K.M*

## Bài 4/149

**Đề bài.** Cho dãy $\{x_n\}$ thỏa mãn các điều kiện $0 < x_n \le x_{n+1}$; $n = 1, 2, \dots$; $\lim_{n \to \infty} x_n = +\infty$.

Chứng minh rằng tồn tại dãy $\{y_n\}$ sao cho

$$y_n > 0 \;\; \forall n; \qquad \sum_{n=1}^{\infty} y_n < \infty; \qquad \sum_{n=1}^{\infty} x_n y_n = \infty.$$

*Lời giải (của Đoàn Quốc Chiến, $A_0$10 ĐHTH Hà Nội).*

Vì $\lim_{n \to \infty} x_n = +\infty$ nên với mọi $n$ thuộc $\mathbb{N}$ có $k_n$ để $x_{k_n} > n^2$.

Suy ra: tồn tại dãy $k_1 < k_2 < \dots$ mà $x_{k_n} > n^2$ với $n = 1, 2, \dots$

Chọn dãy $y_1, y_2, \dots$ như sau:

$$y_i = \begin{cases} 1/j^2 & \text{nếu } i = k_j, \\ 1/2^i & \text{nếu } i \neq k_j, \; \forall j. \end{cases}$$

Khi đó rõ ràng dãy $\{y_i\}$ thỏa mãn các điều kiện bài ra.

Thật vậy, với mọi $i$, $y_i > 0$ và:

$$\sum_{i=1}^{\infty} y_i < \sum_{n=1}^{\infty} \frac{1}{n^2} + \sum_{n=1}^{\infty} \frac{1}{2^n} < 1 + \sum_{n=1}^{\infty} \frac{1}{n(n+1)} + 1 < 4,$$

$$\sum_{n=1}^{\infty} x_n y_n > \sum_{n=1}^{\infty} x_{k_n} y_{k_n} = \infty.$$

*Nhận xét:* Các bạn Nguyễn Công Đào (Kon Tum), Nguyễn Hữu Phương (Quốc học Huế), Lê Đình Thông (Quốc học Huế) có lời giải đúng.

*N.V.M*

## Bài 5/149

**Đề bài.** Cho parabol $y = x^2$, đường thẳng $\Delta$ vuông góc và cắt trục tung của hệ trục tọa độ tại điểm $I$. Qua $I$ kẻ hai đường thẳng cắt parabol tại các điểm $A, B$ và $C, D$. Các đường $AC$ và $BD$ cắt $\Delta$ tại $M$ và $N$. Chứng minh rằng $IM = IN$.

*Lời giải.*

Vì $I$ nằm trên trục tung; $A, B, C, D$ nằm trên parabol $y = x^2$; và $M, N$ nằm trên đường thẳng $\Delta$ có các tính chất nêu trong đề bài, nên tọa độ của chúng có thể viết được: $I(0, i)$; $A(a, a^2)$; $B(b, b^2)$; $C(c, c^2)$; $D(d, d^2)$; $M(m, i)$; $N(n, i)$.

Khi đó phương trình đường thẳng $AC$ là:

$$\frac{x - a}{c - a} = \frac{y - a^2}{c^2 - a^2} \iff y = (a + c)x - ac.$$

Do $M$ nằm trên $AC$ nên: $i = (a + c)m - ac$,

$$\implies m = \frac{i + ac}{a + c}. \tag{1}$$

Xét tương tự với điểm $N$ và đường thẳng $BD$ ta sẽ được:

$$n = \frac{i + bd}{b + d}. \tag{2}$$

Phương trình của các đường thẳng $AB$ và $CD$ tương ứng là:

$$y = (a + b)x - ab \tag{3}$$

và

$$y = (c + d)x - cd. \tag{4}$$

Do $I$ nằm trên $AB$ và $CD$ nên từ $(3)$ và $(4)$ rút ra: $i = -ab = -cd$. Suy ra:

$$b = -\frac{i}{a} \quad \text{và} \quad d = -\frac{i}{c}. \tag{5}$$

Thay $(5)$ vào $(2)$ ta có:

$$n = -\frac{i + i^2/(ac)}{i/a + i/c} = -\frac{i + ac}{a + c}. \tag{6}$$

Từ $(1)$ và $(6)$ suy ra: $m + n = 0$. Điều này chứng tỏ $IM = IN$, vì $m = \overline{IM}$ và $n = \overline{IN}$.

*Nhận xét:* Lời giải của các bạn gửi đến đều có ý tưởng như trong lời giải trên, nhưng đa số các bạn mắc chung một nhược điểm là vấp vào những tính toán cồng kềnh, thậm chí có bạn chọn những cách tính toán quá phức tạp. Các bạn có lời giải tốt hơn cả: Phan Long An, Châu Minh Trí (PTTH Lê Quý Đôn, Nha Trang), Bùi Thanh An (PTTH Phan Bội Châu, Nghệ Tĩnh) và Đỗ Ngọc Minh Châu (PTTH Pleiku I, Gia Lai – Kon Tum).

*N.K.M*

## Bài 6/149

**Đề bài.** Cho $0 \le x_i \le 2$; $i = \overline{1, n}$. Chứng minh rằng:

$$x_1 + x_2 + \dots + x_n - x_1 x_2 - x_2 x_3 - \dots - x_{n-1} x_n - x_n x_1 \le n.$$

Dấu bằng xảy ra khi nào?

*Lời giải.*

Do $0 \le x_i \le 2$ ta có $(2 - x_i)(x_{i+1} - 2) \le 0$ và $-3x_i x_{i+1} \le 0$. Vậy:

$$(2 - x_i)(x_{i+1} - 2) - 3x_i x_{i+1} \le 0 \quad (\text{với } x_{n+1} = x_1)$$

hay:

$$2x_i + 2x_{i+1} - 4x_i x_{i+1} \le 4, \qquad i = \overline{1, n}.$$

Cộng vế với vế $n$ bất đẳng thức trên ta có:

$$4\sum_{i=1}^{n} x_i - 4\sum_{i=1}^{n} x_i x_{i+1} \le 4n \iff x_1 + x_2 + \dots + x_n - x_1 x_2 - x_2 x_3 - \dots - x_n x_1 \le n.$$

Dấu bằng xảy ra khi và chỉ khi $2n$ bất đẳng thức trên xảy ra dấu bằng, tức là:

$$\begin{cases}
(2 - x_i)(x_{i+1} - 2) = 0 \\
x_i x_{i+1} = 0 \\
i = \overline{1, n}
\end{cases} \iff \begin{cases}
x_1 = x_3 = x_5 = \dots = 0 \\
x_2 = x_4 = x_6 = \dots = 2 \\
n \text{ chẵn}
\end{cases} \quad \text{hoặc} \quad \begin{cases}
x_1 = x_3 = \dots = 2 \\
x_2 = x_4 = \dots = 0 \\
n \text{ chẵn.}
\end{cases}$$

*Nhận xét:* Các bạn Phan Văn Hòa (11CT ĐHSP HN I), Đoàn Quốc Chiến ($A_0$10 ĐHTH Hà Nội), Lê Đình Thông (10CT, Quốc học Huế), Nguyễn Việt Trung, Lê Hữu Hùng (CT Lam Sơn, Thanh Hóa), Nguyễn Anh Quân (8A Chu Văn An, Hà Nội) và Vũ Hữu Viên (Toán I ĐHSP Hồ Chí Minh) có lời giải tốt.

*T.V.T*

## Bài 7/149

**Đề bài.** Giải phương trình:

$$\sqrt[4]{4\sin^2 x - 4\sin x + 2} + \sqrt{8\sin^2 x - 8\sin x + 11} = 1 - 12\sin^2 x + 12\sin x.$$

*Lời giải.*

Phương trình được viết lại là:

$$\sqrt[4]{4(\sin x - 1/2)^2 + 1} + \sqrt{8(\sin x - 1/2)^2 + 9} = 4 - 12(\sin x - 1/2)^2.$$

Vậy vế trái luôn không nhỏ hơn $4$ còn vế phải luôn không lớn hơn $4$. Từ đó nghiệm của phương trình là (trường hợp xảy ra đẳng thức):

$$\sin x = 1/2 \iff x_1 = \pi/6 + 2k\pi, \qquad x_2 = 5\pi/6 + 2k\pi \qquad (k \text{ nguyên}).$$

*Nhận xét:* Các bạn Phan Văn Hòa, Trần Trọng Hùng (CT ĐHSP HN I), Đoàn Quốc Chiến ($A_0$10 ĐHTH Hà Nội), Phan Phương Đạt (PTTH Hà Nội – Amsterdam), Lê Đình Thông (10CT, Quốc học Huế) và Vũ Hữu Viên (Toán I, ĐHSP, Hồ Chí Minh) có lời giải tốt.

*T.V.T*

## Bài 8/149

**Đề bài.** Cho chóp tam giác có các cạnh bên đôi một vuông góc với nhau. Gọi $\alpha, \beta, \gamma$ là các góc giữa đường cao xuất phát từ đỉnh và các cạnh bên của hình chóp. Chứng minh rằng

$$\frac{1}{2} < \frac{\cos^2 \alpha}{\sin^2 \beta + \sin^2 \gamma} + \frac{\cos^2 \beta}{\sin^2 \alpha + \sin^2 \gamma} + \frac{\cos^2 \gamma}{\sin^2 \alpha + \sin^2 \beta} < 1.$$

*Giải (Mọi bài gửi đến đều giải được. Các bạn Nguyễn Hữu Phương, 10CT Quốc học Huế; Đoàn Anh Trung, 11 PTTH Phan Bội Châu Nghệ Tĩnh; Võ Nguyễn Đình Nguyên, 11CT Phan Châu Trinh Đà Nẵng; và Trương Kim Minh Châu, 12/1 PTTH Phan Châu Trinh Đà Nẵng đã nhận ra bất đẳng thức mạnh hơn. Sau đây là lời giải của bạn Trung).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-03-bai8.svg' | relative_url }}" alt="Hình chóp tam giác S.ABC có các cạnh bên đôi một vuông góc, đường cao SH và AH cắt BC tại D">
  <figcaption>Hình chóp tam giác vuông $S.ABC$ trong Bài 8/149</figcaption>
</figure>

Đặt tên như hình vẽ: $\widehat{ASH} = \alpha$, $\widehat{BSH} = \beta$, $\widehat{CSH} = \gamma$; $AH$ cắt $BC$ tại $D$.

Ta có tam giác $ASD$ vuông tại $S$:

$$\frac{1}{SH^2} = \frac{1}{SA^2} + \frac{1}{SD^2}.$$

Do $SA$ và $SH$ cùng vuông góc với $BC$ nên $SD \perp BC$. Ta có $\dfrac{1}{SD^2} = \dfrac{1}{SB^2} + \dfrac{1}{SC^2}$.

Vậy $\dfrac{1}{SH^2} = \dfrac{1}{SA^2} + \dfrac{1}{SB^2} + \dfrac{1}{SC^2}$.

Vì $\cos\alpha = SH/SA$, $\cos\beta = SH/SB$, $\cos\gamma = SH/SC$, suy ra:

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 \qquad \text{và} \qquad \sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2.$$

Đặt $\sin^2\beta + \sin^2\gamma = m$, $\sin^2\gamma + \sin^2\alpha = n$, $\sin^2\alpha + \sin^2\beta = p$.

Như vậy $m + n + p = 4$. Ta lại có:

$$\cos^2\alpha = 1 - \sin^2\alpha = (2 - \sin^2\alpha) - 1 = \sin^2\beta + \sin^2\gamma - 1 = m - 1.$$

Bất đẳng thức cần chứng minh là

$$\frac{1}{2} < \frac{m-1}{m} + \frac{n-1}{n} + \frac{p-1}{p} < 1 \iff \frac{1}{2} < 3 - \left(\frac{1}{m} + \frac{1}{n} + \frac{1}{p}\right) < 1.$$

Do $m, n, p < 2$ nên $\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p} > \dfrac{3}{2}$.

Vậy $3 - \left(\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p}\right) < 3 - \dfrac{3}{2}$? *(Chú ý: do $m, n, p < 2$ nên $\frac{1}{m} + \frac{1}{n} + \frac{1}{p} > \frac{3}{2}$ chưa đủ chứng minh $> 1/2$, còn theo bất đẳng thức Cauchy–Schwarz bên dưới ta có chặn trên $3/4$:)*

Ta có:

$$(m + n + p)\left(\frac{1}{m} + \frac{1}{n} + \frac{1}{p}\right) = 3 + \left(\frac{m}{n} + \frac{n}{m}\right) + \left(\frac{n}{p} + \frac{p}{n}\right) + \left(\frac{p}{m} + \frac{m}{p}\right) \ge 3 + 2 + 2 + 2 = 9$$

hay $4\left(\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p}\right) \ge 9 \implies \dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p} \ge \dfrac{9}{4}$.

Vậy $3 - \left(\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p}\right) \le 3 - \dfrac{9}{4} = \dfrac{3}{4}$.

Chỉ có dấu bằng khi $m = n = p$ tức là $\cos\alpha = \cos\beta = \cos\gamma$ hay $\alpha = \beta = \gamma$ hay $SA = SB = SC$. Vậy ta có:

$$\frac{1}{2} < \frac{\cos^2 \alpha}{\sin^2 \beta + \sin^2 \gamma} + \frac{\cos^2 \beta}{\sin^2 \gamma + \sin^2 \alpha} + \frac{\cos^2 \gamma}{\sin^2 \alpha + \sin^2 \beta} \le \frac{3}{4}.$$

*N.Q.T.*

## Bài 9/149

**Đề bài.** Cho hai nửa đường thẳng $Ax$ và $By$ chéo nhau, hai điểm $C$ và $D$ lần lượt chạy trên $Ax$ và $By$ sao cho

$$\frac{a}{AC} + \frac{b}{BD} = k,$$

trong đó $a, b$ là hai độ dài cho trước, $k$ là một số dương cho trước.

a) Chứng minh rằng đoạn $CD$ luôn luôn cắt một đoạn thẳng cố định.
b) Tìm vị trí của $C$ và $D$ sao cho thể tích của tứ diện $ABCD$ là nhỏ nhất.

*Lời giải (Lê Đình Thông, 10CT Quốc học Huế).*

a) Kẻ $Ay' \parallel By$, $DD' \parallel BA$ với $D'$ trên $Ay'$. Khi đó $AD' = BD$ và

$$\frac{a}{AC} + \frac{b}{AD'} = k.$$

Gọi $I$ là điểm chia trong $D'C$ theo tỷ lệ $a : b$. Kẻ hình bình hành $AMIN$ ($M$ trên $Ay'$, $N$ trên $Ax$). Ta có:

$$\frac{AM}{AD'} = \frac{NI}{AD'} = \frac{IC}{CD'} = \frac{IC}{ID' + IC} = \frac{b}{a + b}.$$

Tương tự:

$$\frac{AN}{AC} = \frac{a}{b + a}.$$

Vậy

$$\frac{AM}{AD'} + \frac{AN}{AC} = 1.$$

Do đó $AM = b/k$, $AN = a/k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-03-bai9.svg' | relative_url }}" alt="Hai nửa đường thẳng chéo nhau Ax, By với hình bình hành AMIN và đoạn cố định IJ cắt DC">
  <figcaption>Hình minh họa Bài 9/149</figcaption>
</figure>

Vậy $M, N$ và do đó $I$ là những điểm cố định. Gọi $IJ$ là đoạn thẳng thuộc đường thẳng qua $I$, song song với $AB$ và bị chắn bởi hai mặt phẳng song song, một mặt chứa $Ax$, một mặt chứa $By$. Khi đó đoạn $IJ$ cố định và nằm trong mặt phẳng $(DD'C)$ cắt $DC$.

b) Hai tam giác $ABD$ và $AD'D$ bằng nhau. Vậy thể tích chóp $C.ABD$ bằng thể tích chóp $C.AD'D$. Do đường cao hạ từ $D$ của tứ diện $CAD'D$ là không đổi nên thể tích tứ diện đó nhỏ nhất khi diện tích $AD'C$ nhỏ nhất. Vậy thể tích $ABCD$ nhỏ nhất khi diện tích $AD'C$ nhỏ nhất.

Ta có:

$$\frac{S_{AMN}}{S_{AD'C}} = \frac{AM}{AD'} \cdot \frac{AN}{AC} \le \left(\frac{AM/AD' + AN/AC}{2}\right)^2 = \frac{1}{4}$$

và có dấu bằng khi $AM/AD' = AN/AC$ hay $AN/AC = 1/2$, $AC = 2AN = 2a/k$ (do đó $BD = AD' = 2b/k$).

*N.Q.T.*

## Bài 10/149

**Đề bài.** Cho tam giác $ABC$ có $\widehat{BCA} = 90^\circ$. Hãy tìm trong không gian tất cả các điểm $P$ sao cho $PA^2 + PB^2 \le PC^2$.

*Lời giải — Cách 1 (của bạn Phạm Quỳnh Thư, lớp 11CT Lê Quý Đôn, Nha Trang).*

Gọi điểm $M$ là trung điểm $AB$. Kéo dài $CM$ về phía $M$ một đoạn $MD = MC$. Ta có tứ giác $ABCD$ là hình chữ nhật. Với $P$ là điểm bất kỳ trong không gian ta có:

$$PC^2 + PD^2 = 2PM^2 + \frac{CD^2}{2} = 2PM^2 + \frac{AB^2}{2} = PB^2 + PA^2.$$

Suy ra:

$$0 \le PC^2 - PB^2 - PA^2 = -PD^2 \iff PD = 0.$$

Vậy với điểm $P$ trong không gian thỏa mãn $PC^2 \ge PA^2 + PB^2$ thì $P \equiv D$.

*Cách 2 (của bạn Trịnh Đào Hương Đỉnh, PTTH Pleiku 1, Gia Lai – Kon Tum).*

Dựng hệ trục tọa độ Đề-các vuông góc $Oxyz$ trong không gian sao cho $O \equiv C$, $Ox = (CA)$, $Oy = (CB)$. Đặt $A(a, 0, 0)$, $B(0, b, 0)$ và gọi $P(x, y, z)$ là điểm tùy ý trong không gian ta có:

$$\begin{aligned}
PA^2 + PB^2 \le PC^2 &\iff [(x - a)^2 + y^2 + z^2] + [x^2 + (y - b)^2 + z^2] \le [x^2 + y^2 + z^2] \\
&\iff (x - a)^2 + (y - b)^2 + z^2 \le 0 \\
&\iff \begin{cases} x = a \\ y = b \\ z = 0. \end{cases}
\end{aligned}$$

Điều này chứng tỏ rằng tập hợp cần tìm chỉ chứa một phần tử duy nhất là đỉnh thứ tư của hình chữ nhật $ACBP_0$, ở đó $P_0$ có tọa độ là $P_0(a, b, 0)$.

*Nhận xét:* Trừ có một bạn có lời giải sai, còn các bạn khác đều giải đúng và hay hơn đáp án ra.

*V.Đ.H*

## Bài 11/147

*(Nguyên văn báo in số hiệu Bài 11/147 trong mục Giải bài kỳ trước số 152.)*

**Đề bài.** Chứng minh rằng tích của $8$ số tự nhiên liên tiếp không bao giờ là số chính phương.

*Lời giải.*

Ta xét tích của $8$ số tự nhiên liên tiếp:

$$\begin{aligned}
T_n &= n(n+1)(n+2)(n+3)(n+4)(n+5)(n+6)(n+7) \\
    &= [n(n+7)][(n+1)(n+6)][(n+2)(n+5)][(n+3)(n+4)] \\
    &= (n^2+7n)(n^2+7n+6)(n^2+7n+10)(n^2+7n+12).
\end{aligned}$$

Dễ thấy là $T_n$ là số chẵn, ngoài ra ta có:

$$(A^2 + 2A - 22)^2 < T_n < (A^2 + 2A - 20)^2 \tag{*}$$

với $A = n^2 + 7n + 6$ ($A$ hiển nhiên là số chẵn), vì $(*)$ tương đương với hệ:

$$\begin{cases}
-4A^2 + 56A + 484 < 0 & (1) \\
0 < 64A + 400. & (2)
\end{cases}$$

Bất đẳng thức $(2)$ là hiển nhiên do $A > 0$, còn bất đẳng thức $(1)$ thì tương đương với

$$-A^2 + 14A + 121 < 0$$

*(Ghi chú: với $n \ge 1$ thì $A = n^2 + 7n + 6 \ge 14$, khi đó $A^2 - 14A - 121 = A(A - 14) - 121$; riêng với $n = 1, 2$ kiểm tra trực tiếp $T_1 = 8!$, $T_2 = 9!/1$ đều không chính phương, còn với $n \ge 3$ thì $A \ge 36$ nên $A^2 - 14A - 121 > 0$. Ở bản in báo có nhầm dấu trong tính biệt thức $\Delta'$.)*

Vậy $T_n$ không thể là chính phương.

*Nhận xét:* Các bạn gửi bài đều có ý giải tốt. Tuy nhiên nhiều bạn không ghi rõ bước giải cụ thể. Có bạn quên không cho biết tên trong bài giải.

*V.Đ.H*

## Bài 12/149

**Đề bài.** Cho 2 đường thẳng $d \perp d'$ và đường tròn $(O)$. $OA$ và $OB$ là hai bán kính thay đổi vuông góc với nhau. Qua $A$ kẻ đường thẳng $\parallel d$, qua $B$ kẻ đường thẳng $\parallel d'$ cắt nhau tại $M$. Tìm quỹ tích $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-03-bai12.svg' | relative_url }}" alt="Quỹ tích điểm M là hai đường chéo hình vuông PQRS ngoại tiếp đường tròn (O)">
  <figcaption>Quỹ tích điểm $M$ trong Bài 12/149</figcaption>
</figure>

*Lời giải.*

**Thuận.** Theo giả thiết đầu bài ta luôn có tứ giác $OAMB$ (hoặc tứ giác $OABM$) nội tiếp

$$\implies \widehat{AMO} = \widehat{ABO} = 45^\circ \quad (\text{vì } \triangle AOB \text{ vuông cân ở } O) \quad (\text{hoặc } \widehat{AMO} = 135^\circ)$$

$$\implies OM \text{ lập với } d \text{ góc } 45^\circ$$

$$\implies M \text{ nằm trên 2 đường thẳng đi qua } O \text{ và tạo với } d \text{ góc } 45^\circ.$$

*Giới hạn:* $M$ chỉ nằm trong hình vuông $PQRS$ ngoại tiếp $(O)$ và có các cạnh $\parallel d$ và $\parallel d'$.

Vậy $M$ nằm trên 2 đường chéo của hình vuông $PQRS$.

**Đảo.** Lấy điểm $M$ bất kỳ trên đường chéo $PR$ (hoặc trên $QS$), qua $M$ kẻ đường thẳng $\parallel d$ cắt $(O)$ ở $A$, kẻ bán kính $OB \perp OA$. Ta phải chứng minh $MB \parallel d'$.

Thật vậy, tứ giác $OAMB$ nội tiếp vì $\widehat{AMO} = \widehat{ABO} = 45^\circ \implies \widehat{AMB} = \widehat{AOB} = 1v$, mà $AM \parallel d$, $d \perp d' \implies MB \parallel d'$.

**Kết luận:** Quỹ tích của $M$ là 2 đường chéo hình vuông ngoại tiếp đường tròn $(O)$ và có các cạnh $\parallel d$ và $\parallel d'$.

*Nhận xét:*
- Đa số các bạn gửi bài đến đều giải đúng trừ vài trường hợp chỉ kết luận quỹ tích là 1 đường chéo thôi.
- Kỹ năng trình bày 1 bài toán quỹ tích của phần lớn các bạn còn yếu, thiếu chính xác.

*Đ.B.K*
