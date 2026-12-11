---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/142 – Bài 10/142)"
slug: "05-giai-bai-ky-truoc-142"
section: "Giải bài kỳ trước"
issue: 145
month: "9–10"
year: 1985
magazine_pages: "8–12"
lang: vi
permalink: /thtt/145/05-giai-bai-ky-truoc-142/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/142

*Chứng minh rằng nếu $n$ là số tự nhiên lẻ thì $n^3 + 1$ không thể là số chính phương.*

**Lời giải** *(của nhiều bạn)*:

Ta chứng minh bằng phương pháp phản chứng. Giả sử có số tự nhiên lẻ $n$ và số tự nhiên $k$ để $n^3 + 1 = k^2$. Từ đó có $n^3 = (k - 1)(k + 1)$. Do $n$ lẻ nên $(k - 1)$ và $(k + 1)$ là các số tự nhiên lẻ và do $(k - 1)$, $(k + 1)$ là hai số lẻ liên tiếp nên chúng nguyên tố cùng nhau. Vậy có hai số tự nhiên lẻ $a$ và $b$, $a > b$ để $k + 1 = a^3$; $k - 1 = b^3$. Từ đó $2 = a^3 - b^3 = (a - b)(a^2 + ab + b^2) > 2 \cdot 1$, vô lý!

Vậy không tồn tại số tự nhiên lẻ $n$ nào để $n^3 + 1$ là số chính phương.

*T. V. T.*

## Bài 2/142

*Tìm tất cả các số nguyên $x, y, z$ thỏa mãn phương trình:*

$$2^x - 5^y + 1960^z = 0.$$

**Lời giải** *(Dựa theo Nguyễn Quang Thái, 11CT – ĐHSP Hà Nội 1 và Đặng Trung Thọ, 12A4 PTTH Xuyên Mộc – Đồng Nai)*:

Từ phương trình đã cho ta có phương trình tương đương:

$$2^x + 1960^z = 5^y. \tag{1}$$

Từ đây dễ dàng nhận thấy nếu chỉ một trong các số nguyên $x, y, z$ thỏa mãn $(1)$ nhận giá trị âm thì hai số còn lại cũng buộc phải nhận các giá trị âm. Suy ra, các số $x, y, z$ thỏa mãn $(1)$ phải hoặc đồng thời nhận các giá trị nguyên âm hoặc đồng thời nhận các giá trị nguyên không âm.

1) Nếu $x, y, z$ đồng thời nhận các giá trị nguyên âm thì từ $(1)$ ta có:

$$\frac{1}{2^{|x|}} + \frac{1}{1960^{|z|}} = \frac{1}{5^{|y|}} \iff 2^{|x|}\cdot 5^{|y|} = 1960^{|z|}\left(2^{|x|} - 5^{|y|}\right). \tag{2}$$

Vì $1960 \mathrel{\vdots} 7$ nên từ $(2)$ suy ra $2^{|x|}\cdot 5^{|y|} \mathrel{\vdots} 7$. Điều này không thể xảy ra được, do $(2, 7) = 1$ và $(5, 7) = 1$.

Vậy $(1)$ không có nghiệm trong tập các số nguyên âm.

2) Xét trường hợp $x, y, z$ đồng thời nhận các giá trị nguyên không âm. Khi đó, do $5^y$ là số lẻ nên từ $(1)$ suy ra hoặc $(x = 0,\ z > 0)$ hoặc $(x > 0,\ z = 0)$.

Nếu $x = 0,\ z > 0$ thì từ $(1)$ ta có $1960^z + 1 = 5^y$. Điều này không thể có được, vì $1960^z + 1 \not\vdots 5$ trong khi $5^y \mathrel{\vdots} 5$. Như thế, nếu $(1)$ có nghiệm nguyên thì ta phải có $x > 0,\ y \ge 0,\ z = 0$. Khi đó từ $(1)$ ta được:

$$2^x + 1 = 5^y. \tag{3}$$

Từ $(3)$ suy ra $5^y > 1$, kéo theo $y \ge 1$.

Với $y \ge 2$ và $y$ chẵn, tức $y = 2k$, $k \ge 1$, ta có

$$2^x = 5^y - 1 = 25^k - 1 = 24\left(25^{k-1} + 25^{k-2} + \dots + 1\right).$$

Suy ra $2^x \mathrel{\vdots} 3$ — một điều không thể xảy ra do $(2, 3) = 1$.

Với $y \ge 2$ và $y$ lẻ, tức $y = 2k + 1$, $k \ge 1$, ta có

$$2^x = 5^y - 1 \ge 124 \implies x \ge 7. \tag{4}$$

Mặt khác:

$$2^x = 5^{2k+1} - 1 = 5\cdot 25^k - 1 = 5(25^k - 1) + 4 = 8M + 4$$

($M$ là một số nguyên dương). Suy ra $2^x \not\vdots 8 \implies x < 3$, mâu thuẫn với $(4)$.

Như vậy, chỉ có thể $y = 1$. Khi đó từ $(3)$ ta được $x = 2$. Vậy $x = 2,\ y = 1,\ z = 0$ là nghiệm duy nhất của phương trình đã cho.

*Nhận xét:* Các bạn Trần An Việt (12CT Phan Bội Châu – Nghệ Tĩnh) và Trần Quân (11CT Phan Châu Trinh – Quảng Nam Đà Nẵng) cũng có lời giải tốt.

*N. K. M.*

## Bài 3/142

*Chứng minh rằng nếu phương trình $x^4 + ax^3 + bx^2 + ax + 1 = 0$ có nghiệm thì $a^2 + (b - 2)^2 > 3$.*

**Lời giải** *(của các bạn Trần Văn Dũng, Lý Văn Thành, Trần Đình Nghĩa, Đặng Duy Thanh, Dương Minh Phương, Hùng Sơn, Phạm Quỳnh Thư, Cam Duy Nghĩa, Bùi Đức Thọ...)*:

Nếu $x_0$ là nghiệm của phương trình thì $x_0 \ne 0$ và:

$$x_0^4 + ax_0^3 + bx_0^2 + ax_0 + 1 = 0. \tag{1}$$

Chia hai vế của đẳng thức $(1)$ cho $x_0^2$ ta được:

$$\left(x_0^2 + \frac{1}{x_0^2}\right) + a\left(x_0 + \frac{1}{x_0}\right) + b = 0. \tag{2}$$

Đặt $x_0 + \dfrac{1}{x_0} = t$ thì

$$t^2 = x_0^2 + \frac{1}{x_0^2} + 2 \ge 4 \tag{3}$$

và $(2) \iff t^2 + at + b - 2 = 0$. Suy ra $t^4 = (at + b - 2)^2$.

Áp dụng bất đẳng thức Bunhiacôpski, sẽ được:

$$t^4 = (at + b - 2)^2 \le \left[a^2 + (b - 2)^2\right](t^2 + 1)$$

hay

$$a^2 + (b - 2)^2 \ge \frac{t^4}{t^2 + 1} = t^2 - 1 + \frac{1}{t^2 + 1} \ge 4 - 1 + \frac{1}{t^2 + 1} > 3 \quad (\text{theo } (3)).$$

Dấu đẳng thức không xảy ra.

*Nhận xét:* Nếu vận dụng bất đẳng thức $(3)$ một cách triệt để, có thể chứng minh được bất đẳng thức mạnh hơn sau đây:

$$a^2 + (b - 2)^2 \ge \frac{16}{5}.$$

Thật vậy, $a^2 + (b - 2)^2 \ge \dfrac{t^4}{t^2 + 1} \ge \dfrac{t^4}{t^2 + t^2/4} = \dfrac{4t^2}{5} \ge \dfrac{16}{5}$.

*N. V. M.*

## Bài 4/142

*Giải và biện luận hệ*

$$\begin{cases} \sqrt{x^2 + \sqrt[3]{x^4 y^2}} + \sqrt{y^2 + \sqrt[3]{x^2 y^4}} = a \\ \sqrt[3]{x^2} + \sqrt[3]{y^2} = b. \end{cases}$$

**Lời giải** *(của các bạn Trần Văn Dũng, Bùi Mạnh Tuân, Nguyễn Huy Toàn, Nguyễn Hoàng Nhân — Quy Nhơn; Lê Văn Dục, Phan Quốc Thanh, Lê Quang Khoa — Thanh Hóa; Nguyễn Hải Vinh, Nguyễn Quang Thái, Nguyễn Tất Hiếu — Hà Nội và nhiều bạn khác)*:

Viết hệ đã cho dưới dạng:

$$\begin{cases} \sqrt{\sqrt[3]{x^4}\left(\sqrt[3]{x^2} + \sqrt[3]{y^2}\right)} + \sqrt{\sqrt[3]{y^4}\left(\sqrt[3]{x^2} + \sqrt[3]{y^2}\right)} = a \\ \sqrt[3]{x^2} + \sqrt[3]{y^2} = b \end{cases}$$

$$\iff \begin{cases} \left(\sqrt[3]{x^2} + \sqrt[3]{y^2}\right)\sqrt{\sqrt[3]{x^2} + \sqrt[3]{y^2}} = a \\ \sqrt[3]{x^2} + \sqrt[3]{y^2} = b. \end{cases} \tag{1}$$

1. Nếu $b < 0$ hoặc $a < 0$ thì hệ đã cho vô nghiệm.

2. Xét $b \ge 0,\ a \ge 0$. Khi đó

$$(1) \iff \begin{cases} \sqrt{b^3} = a \\ \sqrt[3]{x^2} + \sqrt[3]{y^2} = b. \end{cases}$$

- a) Khi $a \ne \sqrt{b^3}$ hệ đã cho vô nghiệm.
- b) Khi $a = \sqrt{b^3}$ thì $(1) \iff \sqrt[3]{x^2} + \sqrt[3]{y^2} = b$ $(2)$.

Suy ra:

$$\begin{cases} \sqrt[3]{x^2} \le b \\ \sqrt[3]{y^2} \le b \end{cases} \iff \begin{cases} |x| \le \sqrt{b^3} \\ |y| \le \sqrt{b^3}. \end{cases}$$

Vậy có thể viết nghiệm của $(2)$ dưới dạng:

$$\begin{cases} x = \sqrt{b^3}\sin^3 t \\ y = \sqrt{b^3}\cos^3 t, \end{cases} \qquad t \text{ tùy ý}.$$

*N. V. M.*

## Bài 5/142

*Giải phương trình*

$$x^3 - 3a^2 x - 2a^3\cos 3A = 0$$

*với $a$ là tham số dương còn $A$ là góc cho trước.*

**Lời giải:** Áp dụng công thức $\cos 3A = 4\cos^3 A - 3\cos A$ ta biến đổi phương trình đã cho thành:

$$\begin{aligned}
&x^3 - 3a^2 x + 6a^3\cos A - 8a^3\cos^3 A = 0 \\
\iff &(x^3 - 8a^3\cos^3 A) - 3a^2(x - 2a\cos A) = 0 \\
\iff &(x - 2a\cos A)(x^2 + 2ax\cos A + 4a^2\cos^2 A - 3a^2) = 0 \\
\iff &(x - 2a\cos A)\left(x + a\cos A - \sqrt{3}\,a\sin A\right)\left(x + a\cos A + \sqrt{3}\,a\sin A\right) = 0 \\
\iff &(x - 2a\cos A)\left[x - 2a\cos(A + 120^\circ)\right]\left[x - 2a\cos(A - 120^\circ)\right] = 0.
\end{aligned}$$

*(Lưu ý: $\cos(A \pm 120^\circ) = -\cos(A \mp 60^\circ)$, nên ba nghiệm của phương trình là:)*

$$\begin{cases}
x_1 = 2a\cos A, \\
x_2 = 2a\cos(A + 120^\circ) = -2a\cos(A - 60^\circ), \\
x_3 = 2a\cos(A - 120^\circ) = -2a\cos(A + 60^\circ).
\end{cases}$$

*Nhận xét:* Một số bạn sử dụng công thức Cacđanô để giải nên phải biến đổi rườm rà.

*Đ. B. K.*

## Bài 6/142

*Tìm tất cả các bộ đa thức (của một biến số thực) $f, g, h$ thỏa mãn*

$$\begin{cases}
-f(x^2) + g(x) + h(x) = x^2 & (1) \\
f(x) - g(x^2) + h(x) = -x & (2) \\
f(x) + g(x) - h(x^2) = -x & (3)
\end{cases}$$

*với mọi $x$.*

**Lời giải** *(của Nguyễn Đức Hà, lớp 9A, PTCS Phổ Thuận 1, Đức Phổ, Nghĩa Bình)*:

Đặt $Q(x) = f(x) + g(x) + h(x)$ và cộng 3 phương trình hàm vế với vế ta được:

$$2Q(x) - Q(x^2) = x^2 - 2x. \tag{4}$$

Từ đó rút ra: $Q(x)$ là đa thức bậc nhất và có dạng $Q(x) = ax$. Thay vào $(4)$ ta được:

$$2ax - ax^2 = x^2 - 2x \quad \text{với mọi } x, \quad \text{hay có } a = -1.$$

Vậy $Q(x) = -x$ $(5)$.

Từ $(1)$ và $(5)$ ta có:

$$-f(x^2) - f(x) = x^2 + x.$$

Từ đây, biện luận như ở trên ta tìm được $f(x) = -x$ $(6)$.

$(2)$, $(5)$ và $(6)$ cho ta:

$$-g(x^2) - g(x) = 0 \implies g(x) = 0.$$

Cũng vậy, $(3)$, $(5)$ và $(6)$ cho ta $h(x) = 0$.

Vậy bộ đa thức duy nhất thỏa mãn hệ phương trình hàm $(1), (2), (3)$ với mọi $x$ là:

$$f(x) = -x, \qquad g(x) = h(x) = 0.$$

*Nhận xét:* Hầu hết các lời giải gửi đến Tòa soạn đều đúng.

*L. T. H.*

## Bài 7/142

*Trên các cạnh của tứ giác lồi có diện tích $S$, về phía ngoài dựng các hình vuông. Tâm các hình vuông đó tạo thành một tứ giác có diện tích $S_1$. Hãy chứng minh rằng:*

- *a) $S_1 \ge 2S$;*
- *b) $S_1 = 2S$ khi và chỉ khi các đường chéo của tứ giác ban đầu bằng nhau và vuông góc với nhau.*

**Lời giải:** Ký hiệu $M, N, P, Q$ lần lượt là tâm của các hình vuông dựng về phía ngoài tứ giác $ABCD$ trên các cạnh $AB, BC, CD, DA$. Ký hiệu trung điểm của các cạnh $AB, BC, CD, DA$ lần lượt là $E, F, G, H$. Khi đó:

$$S_1 = S_{MNPQ} = S_{EFGH} + S_{MEFN} + S_{NFGP} + S_{PGHQ} + S_{QHEM}. \tag{1}$$

Ta sẽ tìm $S_{MEFN}$. Đặt $\varphi = \widehat{ABC}$. Khi đó:

$$S_{MEFN} = S_{EBF} + S_{EBM} + S_{FBN} \pm S_{MBN} = S_{EBF} + \frac{AB^2}{8} + \frac{BC^2}{8} \pm \frac{1}{2}MB\cdot BN\cdot\sin\widehat{MBN}, \tag{2}$$

dấu «$+$» xảy ra khi $\dfrac{\pi}{2} \le \varphi < \pi$, lúc đó $\widehat{MBN} = \dfrac{3\pi}{2} - \varphi$; dấu «$-$» xảy ra khi $0 < \varphi \le \dfrac{\pi}{2}$, lúc đó $\widehat{MBN} = \varphi + \dfrac{\pi}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-03-bai-7-142.svg' | relative_url }}" alt="Hình vẽ Bài 7/142: Tứ giác lồi ABCD, trung điểm E, F, G, H và tâm các hình vuông dựng ngoài M, N, P, Q">
  <figcaption>Hình vẽ Bài 7/142</figcaption>
</figure>

Sau một số biến đổi lượng giác, cả hai trường hợp của $(2)$ đều đưa đến:

$$S_{MEFN} = S_{EBF} + \frac{1}{8}\left(AB^2 + BC^2 - 2AB\cdot BC\cdot\cos\varphi\right).$$

Áp dụng định lý hàm côsin cho $\triangle ABC$ ta có:

$$S_{MEFN} = S_{EBF} + \frac{1}{8}AC^2. \tag{3}$$

Lập luận tương tự đối với các tứ giác $NFGP$, $PGHQ$ và $QHEM$ ta cũng thu được:

$$S_{NFGP} = S_{FCG} + \frac{1}{8}BD^2, \tag{4}$$

$$S_{PGHQ} = S_{GDH} + \frac{1}{8}AC^2, \tag{5}$$

$$S_{QHEM} = S_{HAE} + \frac{1}{8}BD^2. \tag{6}$$

Thay $(3), (4), (5)$ và $(6)$ vào $(1)$ ta có:

$$\begin{aligned}
S_1 &= S_{EBF} + S_{FCG} + S_{GDH} + S_{HAE} + S_{EFGH} + \frac{1}{4}(AC^2 + BD^2) \\
&= S_{ABCD} + \frac{1}{4}(AC^2 + BD^2) \\
&= S + \frac{1}{4}(AC^2 + BD^2) \ge S + \frac{1}{2}AC\cdot BD \ge S + \frac{1}{2}AC\cdot BD\cdot\sin\alpha = 2S
\end{aligned}$$

($\alpha$ là góc giữa 2 đường chéo $AC$ và $BD$ của tứ giác $ABCD$). Dấu bằng xảy ra khi và chỉ khi $AC = BD$ và $\sin\alpha = 1$, hay $AC = BD$ và $\alpha = \dfrac{\pi}{2}$. Nói cách khác, $S_1 = 2S$ khi và chỉ khi các đường chéo của tứ giác $ABCD$ bằng nhau và vuông góc với nhau (đpcm).

*Nhận xét:* Các bạn Trần An Việt (12CT Phan Bội Châu, Nghệ Tĩnh) và Nguyễn Quang Thái (11CT, ĐHSP Hà Nội 1) có lời giải tương đối tốt.

*N. K. M.*

## Bài 8/142

*Trên mặt phẳng cho $m$ đường thẳng song song và $n$ đường thẳng cát tuyến đôi một cắt nhau. Biết rằng không có 3 đường thẳng nào đồng quy. Hỏi mặt phẳng được chia thành mấy phần?*

**Lời giải:** Cố định $m$ đường thẳng song song, ta ký hiệu $a_n$ là số phần bị chia ra từ mặt phẳng ứng với $n$ cát tuyến. Ta có $a_0 = m + 1$ và $a_1 = 2m + 2$. Giả sử ta đã có $n$ cát tuyến và mặt phẳng đã được chia thành $a_n$ phần. Xét cát tuyến thứ $n + 1$. Đường thẳng này có với $m + n$ đường thẳng đã cho $m + n$ giao điểm, các giao điểm đó chia đường thẳng này thành $m + n + 1$ phần (trong đó có 2 nửa đường thẳng và $m + n - 1$ đoạn thẳng). Vì mỗi đoạn hay nửa đường thẳng lại chia đúng 1 trong số $a_n$ phần mặt phẳng làm đôi nên với cát tuyến thứ $n + 1$ số phần mặt phẳng được tăng thêm là $m + n + 1$. Do đó:

$$a_{n+1} = a_n + m + n + 1. \tag{1}$$

Viết lại $(1)$ lần lượt với $n = 0, 1, 2, \dots, n - 1$ rồi cộng lại, để ý rằng $a_0 = m + 1$, ta thu được công thức:

$$a_n = mn + m + 1 + \frac{n(n + 1)}{2}.$$

*Đ. B. K.*

## Bài 9/142

*Cho hai vòng tròn $(O, R)$ và $(O', R')$ tiếp xúc trong với nhau. Giả sử $R > R'$. Từ các đỉnh của đa giác đều $A_1 A_2 \dots A_{1984}$ nội tiếp trong vòng tròn $O$ ta kẻ các tiếp tuyến $A_i B_i$ ($1 \le i \le 1984$) với đường tròn $O'$. Chứng minh các hệ thức:*

$$A_1 B_1^2 + A_{993} B_{993}^2 = A_2 B_2^2 + A_{994} B_{994}^2 = \dots = A_{992} B_{992}^2 + A_{1984} B_{1984}^2.$$

**Lời giải** *(của Châu Minh Trí, 10C, PTTH Nguyễn Văn Trỗi, Nha Trang, Phú Khánh)*:

Vì đa giác là đều và có một số chẵn cạnh nên ta dễ dàng thấy rằng các đỉnh $A_i$ và $A_{i+992}$, $i = \overline{1, 992}$, là xuyên tâm đối xứng với nhau qua $O$.

1) Trường hợp tất cả các đỉnh $A_k$, $k = \overline{1, 1984}$, không trùng với điểm tiếp xúc $T$ của 2 vòng tròn $O$ và $O'$. Khi đó với $k = \overline{1, 992}$ tùy ý ta có:

$$A_k B_k^2 + A_{k+992} B_{k+992}^2 = O'A_k^2 + O'A_{k+992}^2 - 2R'^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-04-bai-9-142-th1.svg' | relative_url }}" alt="Hình vẽ Bài 9/142 trường hợp 1: Các đỉnh đa giác không trùng tiếp điểm T">
  <figcaption>Trường hợp 1: Đỉnh $A_k$ không trùng điểm tiếp xúc $T$</figcaption>
</figure>

Nhưng theo công thức đường trung tuyến trong $\triangle O' A_k A_{k+992}$ (với $O$ là trung điểm $A_k A_{k+992}$):

$$O'A_k^2 + O'A_{k+992}^2 = 2O'O^2 + 2R^2 = 2(R - R')^2 + 2R^2 = 4R(R - R') + 2R'^2.$$

Nên

$$A_k B_k^2 + A_{k+992} B_{k+992}^2 = 4R(R - R') \quad (\text{hằng số không phụ thuộc } k). \tag{1}$$

2) Trường hợp điểm tiếp xúc $T$ trùng với một đỉnh $A_i$ nào đó của đa giác. Khi đó đối với các đỉnh $A_k$, $k \ne i$, ta đã có $(1)$. Riêng đối với đỉnh $A_i$ ta có:

$$A_i B_i^2 + A_{i+992} B_{i+992}^2 = A_{i+992} B_{i+992}^2 = O'A_{i+992}^2 - R'^2 = (2R - R')^2 - R'^2 = 4R(R - R').$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-05-bai-9-142-th2.svg' | relative_url }}" alt="Hình vẽ Bài 9/142 trường hợp 2: Đỉnh A_i trùng điểm tiếp xúc T">
  <figcaption>Trường hợp 2: Đỉnh $A_i \equiv T$</figcaption>
</figure>

Nghĩa là đối với $A_i$ ta cũng có $(1)$. Các đẳng thức được chứng minh hoàn toàn.

*Nhận xét:* Nhiều bạn không để ý trường hợp khi điểm tiếp xúc $T$ trùng với một đỉnh của đa giác.

*L. T. H.*

## Bài 10/142

*Cho 4 đường thẳng $d_1, d_2, d_3, d_4$ đồng quy tại $O$ và đánh số theo chiều ngược kim đồng hồ. Từ một điểm $B_1$ trên $d_1$ thỏa mãn $OB_1 = 1$ ta kẻ đường thẳng song song với $d_4$ cắt $d_2$ ở $B_2$, từ $B_2$ kẻ đường thẳng song song với $d_1$ cắt $d_3$ ở $B_3$, từ $B_3$ kẻ đường thẳng song song với $d_2$ cắt $d_4$ ở $B_4$, từ $B_4$ kẻ đường thẳng song song với $d_3$ cắt $d_1$ ở $B_5$, từ $B_5$ kẻ đường thẳng song song với $d_4$ cắt $d_2$ ở $B_6$...*

*Tiếp tục quá trình trên ta được một dãy các đoạn thẳng $OB_1, OB_2, OB_3, \dots$*

*Gọi $\alpha_1 = \widehat{B_1 O B_2}$, $\alpha_2 = \widehat{B_2 O B_3}$, $\alpha_3 = \widehat{B_3 O B_4}$, $S = OB_1 + OB_2 + \dots + OB_{4n}$,*

$$A = 1 + \frac{\sin(\alpha_1 + \alpha_2 + \alpha_3)}{\sin(\alpha_2 + \alpha_3)}\left[1 + \frac{\sin\alpha_1}{\sin(\alpha_1 + \alpha_2)} + \frac{\sin\alpha_1\sin\alpha_2}{\sin(\alpha_1 + \alpha_2)\sin(\alpha_2 + \alpha_3)}\right].$$

*Chứng minh rằng $S \le \dfrac{4^n - 1}{3\cdot 4^{n-1}}\cdot A$.*

*(Đề bài đăng trên báo số 142 chưa đầy đủ. Tòa soạn thành thật xin lỗi bạn đọc.)*

**Lời giải:** Kéo dài $B_2 B_3$ cắt $d_4$ ở $C$, từ $C$ vẽ đường thẳng song song $d_3$, cắt $d_1$ ở $D$. Ta có:

$$\frac{OB_5}{OD} = \frac{OB_4}{OC} = \frac{B_2 B_3}{CB_2} = \frac{B_2 B_3}{OB_1},$$

từ đó:

$$OB_5 \cdot OB_1 = OD \cdot B_2 B_3 = CB_3 \cdot B_2 B_3 \le \frac{1}{4}(B_2 B_3 + CB_3)^2 = \frac{1}{4}OB_1^2.$$

Vậy $OB_5 \le \dfrac{1}{4}OB_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-06-bai-10-142.svg' | relative_url }}" alt="Hình vẽ Bài 10/142: 4 đường thẳng d1, d2, d3, d4 đồng quy tại O và dãy điểm B1, B2, ..., B6">
  <figcaption>Hình vẽ Bài 10/142</figcaption>
</figure>

Chứng minh hoàn toàn tương tự, ta có:

$$OB_{4k+5} \le \frac{1}{4}OB_{4k+1} \le \left(\frac{1}{4}\right)^{k+1} OB_1. \tag{1}$$

Mặt khác áp dụng định lý hàm số sin vào $\triangle OB_1 B_2$ ta có:

$$\frac{OB_2}{\sin\widehat{B_2 B_1 O}} = \frac{OB_1}{\sin\widehat{OB_2 B_1}},$$

từ đó có:

$$OB_2 = \frac{OB_1\sin(\alpha_1 + \alpha_2 + \alpha_3)}{\sin(\alpha_2 + \alpha_3)}.$$

Tương tự từ $\triangle OB_2 B_3$ ta có:

$$OB_3 = \frac{\sin\alpha_1\sin(\alpha_1 + \alpha_2 + \alpha_3)OB_1}{\sin(\alpha_1 + \alpha_2)\sin(\alpha_2 + \alpha_3)},$$

từ $\triangle OB_3 B_4$ ta có:

$$OB_4 = \frac{\sin\alpha_1\sin\alpha_2\sin(\alpha_1 + \alpha_2 + \alpha_3)OB_1}{\sin(\alpha_1 + \alpha_2)\sin^2(\alpha_2 + \alpha_3)}.$$

Vậy $OB_1 + OB_2 + OB_3 + OB_4 = OB_1 \cdot A$. Chứng minh tương tự ta cũng có:

$$OB_{4k+1} + OB_{4k+2} + OB_{4k+3} + OB_{4k+4} = OB_{4k+1}\cdot A. \tag{2}$$

Theo $(1)$ và $(2)$ ta có:

$$S = \left(OB_1 + OB_5 + \dots + OB_{4(n-1)+1}\right)A \le \left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{n-1}}\right)A = \frac{4^n - 1}{3\cdot 4^{n-1}}\cdot A \quad (\text{đpcm}).$$

*Nhận xét:* Số bạn giải được bài toán này không nhiều. Các bạn Nguyễn Quang Thái (ĐHSP Hà Nội 1), Nguyễn Minh Tiến (11B PTTH Hàm Tân, Thuận Hải), Phan Quốc Thanh và Phùng Xuân Anh (11CT Lam Sơn, Thanh Hóa), Trần Hưng (12CT Ngô Sĩ Liên, Hà Bắc), Trần An Việt (12CT Phan Bội Châu, Nghệ Tĩnh), Nguyễn Thục Vân (11, trường Thăng Long, Hà Nội) có lời giải tốt hơn cả.

*T. V. T.*
