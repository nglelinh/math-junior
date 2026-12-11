---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/148 – Bài 12/148)"
slug: "03-giai-bai-ky-truoc-148"
section: "Giải bài kỳ trước"
issue: 151
month: "9–10"
year: 1986
magazine_pages: "4–8"
lang: vi
permalink: /thtt/151/03-giai-bai-ky-truoc-148/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/151/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/148

*Tìm các số nguyên dương nhỏ nhất $v, x, y, z$ sao cho các số: $2v, v + x, v + y, 2x, x + y, v + z, 2y, x + z, 2z$ theo thứ tự giảm dần thực sự.*

**Lời giải:** Theo giả thiết $2v > v + x > v + y > 2x > x + y > v + z > 2y > x + z > 2z$, ta có $v > x > y > z$; $v + y > 2x$, $v + z > 2y$, $v + z < x + y$, từ đó có:

$$v > x > y > z, \quad v - x > x - y, \quad y - z > v - x, \quad (v - x) + (x - y) > y - z.$$

Vậy đặt $v - x = a$, $x - y = b$, $y - z = c$, ta có $a, b, c > 0$; $c > a > b$ và $a + b > c$.

- Nếu $b = 1$ thì $c \ge a + 1 = a + b$ (vô lý).
- Nếu $b \ge 2$ thì có $a \ge 3$ và $c \ge 4$, hay cụ thể là: $v - x \ge 3$, $x - y \ge 2$, $y - z \ge 4$, $z \ge 1$. Từ đó ta có $z \ge 1$, $y \ge 5$, $x \ge 7$ và $v \ge 10$. Rõ ràng 4 số $z = 1, y = 5, x = 7$ và $v = 10$ thỏa mãn các điều kiện của đề bài.

Vậy các số nguyên dương nhỏ nhất cần tìm: $z = 1$, $y = 5$, $x = 7$ và $v = 10$.

*Nhận xét:* Các bạn Hà Thái Sơn (9CT, Trường chuyên Văn Toán, TX. Quảng Ngãi) và Nguyễn Việt Trung (11CT, Lam Sơn, Thanh Hóa) có lời giải tốt. *(T.V.T)*

## Bài 2/148

*Với mọi số tự nhiên $n$ ta đặt $f(n) = [n + \sqrt{n}]$, trong đó $[\cdot]$ là phần nguyên. Chứng minh rằng với mọi số tự nhiên $m$, dãy $m, f(m), f(f(m)), \dots$ chứa vô hạn số chính phương.*

**Lời giải:** Trước hết ta nhận xét rằng với mọi $m$ cố định, dãy số $m, f(m), f(f(m)), \dots$ là dãy số tăng thực sự.

Nếu $m$ là số không chính phương, ta gọi $d^2$ là số chính phương lớn nhất nhỏ hơn $m$, hay là $d = [\sqrt{m}]$ và đặt $m = d^2 + k$, trong đó $0 < k < 2d + 1$. Ta có:

$$f(m) = d^2 + k + d.$$

Bây giờ ta xét $f(f(m))$. Nếu $k < d + 1$ thì $[\sqrt{f(m)}] = d$ và

$$f(f(m)) = d^2 + k + 2d = (d + 1)^2 + (k - 1).$$

Suy ra nếu có

$$m - [\sqrt{m}]^2 \le [\sqrt{m}] \tag{1}$$

thì độ lệch giữa $f(f(m))$ và số chính phương lớn nhất trong các số nhỏ hơn $f(f(m))$ sẽ giảm đi $1$ so với độ lệch tương ứng với $m$. Áp dụng lập luận trên cho số $f(f(m))$ (mà ta thấy ngay là cũng thỏa mãn $(1)$). Vì vậy sau hữu hạn bước, độ lệch đó sẽ bằng $0$, hay nó là số chính phương.

Nếu $m$ không thỏa mãn $(1)$ thì ta có $d + 1 \le k < 2d + 1$. Khi đó:

$$f(m) = d^2 + k + d = (d + 1)^2 + (k - d - 1).$$

Và có $f(m)$ thỏa mãn $(1)$, vì

$$f(m) - [\sqrt{f(m)}]^2 = k - d - 1 < d < [\sqrt{f(m)}].$$

Áp dụng lập luận trên cho $f(m)$ ta được điều cần chứng minh. Nếu $m$ là số chính phương thì như lập luận trên ta thấy hoặc dãy $m, f(m), \dots$ có vô hạn số chính phương, hoặc là có 1 số trong dãy thỏa mãn điều kiện $(1)$.

Từ đó dễ suy ra rằng $m, f(m), f(f(m)), \dots$ có vô hạn số chính phương (đpcm).

*Nhận xét:* Bài này ít bạn giải. Bạn Lê Đạt (11A Trần Phú – Hà Nội) có lời giải, nhưng còn chưa chính xác. *(V.Đ.H)*

## Bài 3/148

*Cho dãy vô hạn các số thực $\{a_n\}$ thỏa mãn các điều kiện:*

1. $0 \le a_n \le 2$.
2. $a_n - 2a_{n+1} + a_{n+2} \ge 0$, $n = 1, 2, \dots$

*Chứng minh rằng $0 \le n(a_n - a_{n+1}) \le 2$ với mọi $n$.*

**Lời giải:** Từ giả thiết $a_i - 2a_{i+1} + a_{i+2} \ge 0$ cho mọi $i$, ta suy ra:

$$a_1 - a_2 \ge a_2 - a_3 \ge \dots \ge a_n - a_{n+1} \ge \dots \ge a_m - a_{m+1}$$

cho $m \ge n \ge 1$ tùy ý. Từ đó suy ra:

$$\begin{aligned}
a_1 - a_{n+1} &\ge n(a_n - a_{n+1}) \tag{1} \\
(m - n + 1)(a_n - a_{n+1}) &\ge a_n - a_{m+1} \tag{2}
\end{aligned}$$

Do $0 \le a_1 \le 2$ và $0 \le a_{n+1} \le 2$, từ $(1)$ suy ra vế phải của bất đẳng thức cần phải chứng minh:

$$n(a_n - a_{n+1}) \le 2.$$

Mặt khác từ $(2)$ có:

$$a_n - a_{n+1} \ge \frac{1}{m - n + 1}(a_n - a_{m+1}) \ge \frac{-2}{m - n + 1}$$

(do $0 \le a_n \le 2$, $0 \le a_{m+1} \le 2$). Do $m \ge n$ tùy ý, suy ra vế trái của bất đẳng thức:

$$a_n - a_{n+1} \ge \lim_{m \to \infty} \frac{-2}{m - n + 1} = 0. \qquad (\text{đpcm})$$

*Nhận xét:* Bạn Vũ Anh Sơn (12 Hà Nội – Amstecđam) có lời giải gọn; các bạn Nguyễn Quang Hưng (Quang Trung – Quy Nhơn), Lê Đạt, Trần Minh (Trần Phú – Hà Nội) và Đoàn Quốc Chiến (ĐHTH) có lời giải đúng. *(V.Đ.H)*

## Bài 4/148

*Giải và biện luận phương trình:*

$$x^3 + (2 - a^2)a = 2\sqrt[3]{2x + (a^2 - 2)a}.$$

**Lời giải:** Đặt $y = \sqrt[3]{2x + (a^2 - 2)a}$. Từ đề bài ta có:

$$\begin{cases}
x^3 + (2 - a^2)a = 2y \\
y^3 + (2 - a^2)a = 2x
\end{cases}$$

Vậy có $x^3 - y^3 = 2(y - x) \Leftrightarrow (x - y)(x^2 + xy + y^2 + 2) = 0 \Leftrightarrow x = y$ hoặc $x^2 + xy + y^2 + 2 = 0$.

Với $x^2 + xy + y^2 + 2 = 0$ thì do $x^2 + xy + y^2 + 2 = \left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4} + 2 > 0$ nên phương trình $x^2 + xy + y^2 + 2 = 0$ vô nghiệm.

Với $x = y$, có $x = \sqrt[3]{2x + (a^2 - 2)a}$

$$\Leftrightarrow x^3 - 2x - (a^2 - 2)a = 0 \Leftrightarrow (x - a)(x^2 + ax + a^2 - 2) = 0$$

$$\Leftrightarrow x = a \quad \text{hoặc} \quad x^2 + ax + a^2 - 2 = 0.$$

Xét phương trình $x^2 + ax + a^2 - 2 = 0$ có $\Delta = 8 - 3a^2$ nên có $x = -a/2$ nếu $|a| = \sqrt{8/3}$, $x = \dfrac{-a \pm \sqrt{8 - 3a^2}}{2}$ nếu $|a| < \sqrt{8/3}$ và vô nghiệm nếu $|a| > \sqrt{8/3}$.

Tóm lại phương trình đề bài có các nghiệm sau:
- $|a| > \sqrt{8/3}$: phương trình có một nghiệm $x_1 = a$.
- $|a| = \sqrt{8/3}$: phương trình có 2 nghiệm $x_1 = a$, $x_2 = -a/2$.
- $|a| < \sqrt{8/3}$: phương trình có 3 nghiệm $x_1 = a$, $x_{2,3} = \dfrac{-a \pm \sqrt{8 - 3a^2}}{2}$.

*Nhận xét:* Các bạn Đoàn Quốc Chiến (ĐHTH HN), Nguyễn Tuấn Anh, Hoàng Thế Hiền (Hà Nội – Amstecđam) và Hà Thái Sơn (Quảng Ngãi) có lời giải tốt. *(T.V.T)*

## Bài 5/148

*Chứng minh rằng $\sin 1986^\circ$ là số vô tỷ.*

**Lời giải** *(Lê Đạt, Đoàn Quốc Chiến, Nguyễn Lê Dũng, Phạm Văn Phương...)*: Ta có

$$\sin 1986^\circ = \sin(11 \cdot 180^\circ + 6^\circ) = -\sin 6^\circ$$

$$\sin 18^\circ = 3\sin 6^\circ - 4\sin^3 6^\circ.$$

Vậy nếu $\sin 1986^\circ$ là số hữu tỷ thì $\sin 6^\circ$ là số hữu tỷ, do vậy $\sin 18^\circ$ cũng là số hữu tỷ. Ta chứng minh điều này không thể xảy ra. Thật vậy:

$$\sin(2 \cdot 18^\circ) = \cos(3 \cdot 18^\circ)$$

hay $2\sin 18^\circ \cos 18^\circ = 4\cos^3 18^\circ - 3\cos 18^\circ$, hay

$$4\sin^2 18^\circ + 2\sin 18^\circ - 1 = 0.$$

Vì $\sin 18^\circ > 0$ nên $\sin 18^\circ = \dfrac{-1 + \sqrt{5}}{4}$. Vậy $\sin 18^\circ$ là một số vô tỷ (mâu thuẫn). Suy ra $\sin 1986^\circ$ là số vô tỷ. *(N.V.M)*

## Bài 6/148

*Xét tập hợp $M$ gồm tất cả các tam thức bậc hai $f(x) = ax^2 + bx + c$ sao cho $a > 0$, $\Delta = b^2 - 4ac \le 0$. Tìm điều kiện cần và đủ để với mọi $f$ thuộc $M$ ta đều có*

$$g(x) = f(x) + \alpha(ax + b) + \beta(bx + c) + \gamma(cx + a)$$

*thuộc $M$.*

**Lời giải:** Xét $f(x) = (x + \lambda)^2 = x^2 + 2\lambda x + \lambda^2$ thuộc $M$. Khi đó

$$g(x) = (1 + \beta + \gamma x)\lambda^2 + 2(x + \alpha + \beta x)\lambda + x^2 + \alpha x + \gamma \ge 0 \quad \forall x, \lambda.$$

Vậy $1 + \beta + \gamma x \ge 0\ \forall x$. Suy ra $\gamma = 0$ và $1 + \beta \ge 0$.

Lấy $\lambda = 0$ thì $g(x) = x^2 + \alpha x + \gamma = x^2 + \alpha x \ge 0\ \forall x$, suy ra $\alpha = 0$. Vậy $g(x)$ có dạng:

$$g(x) = (1 + \beta)\lambda^2 + 2(x + \beta x)\lambda + x^2 \ge 0 \quad \forall \lambda, x.$$

Từ đó suy ra $-1 \le \beta \le 0$. Vậy, điều kiện cần để $g(x)$ thuộc $M$ là:

$$\alpha = \gamma = 0; \qquad -1 \le \beta \le 0. \tag{1}$$

Ngược lại, với điều kiện $(1)$ thì $\forall f(x) = ax^2 + bx + c \in M$, ta có:

$$g(x) = ax^2 + bx + c + b\beta x + \beta c = ax^2 + b(1 + \beta)x + c(1 + \beta).$$

Do $\Delta = b^2 - 4ac \le 0$ nên $ac \ge 0$. Do vậy $g(x)$ có biệt thức

$$\Delta_g = b^2(1 + \beta)^2 - 4ac(1 + \beta) = (b^2 - 4ac)(1 + \beta)^2 + 4ac\beta(1 + \beta) \le 0$$

nên $g(x)$ thuộc $M$.

*Nhận xét:* Bạn Nguyễn Đức Minh và Nguyễn Việt Trung có lời giải tốt nhưng thiếu kiểm tra chi tiết điều kiện đủ. *(N.V.M)*

## Bài 7/148

*Hãy xây dựng một hàm số không là hằng số thỏa mãn điều kiện:*

$$(f(x) - f(y))^2 \le |x - y|$$

*với mọi cặp số thực $(x, y)$.*

**Lời giải:** Xét hàm số

$$f(x) = \begin{cases} \sqrt{x} & \text{khi } x > 0 \\ 0 & \text{khi } x \le 0 \end{cases}$$

- Khi $x, y > 0$ thì $(f(x) - f(y))^2 = |\sqrt{x} - \sqrt{y}|^2 \le |\sqrt{x} - \sqrt{y}|(\sqrt{x} + \sqrt{y}) = |x - y|$. Vậy $(f(x) - f(y))^2 \le |x - y|$.
- Khi $x > 0, y \le 0$ có $(f(x) - f(y))^2 = (\sqrt{x})^2 = x \le |x - y|$.
- Khi $x \le 0, y > 0$ chứng minh tương tự ta cũng có $(f(x) - f(y))^2 \le |x - y|$.
- Khi $x \le 0, y \le 0$ thì $(f(x) - f(y))^2 = 0 \le |x - y|$.

Tóm lại ta luôn có $(f(x) - f(y))^2 \le |x - y|$ với mọi cặp số thực $(x, y)$ nên hàm số $f(x)$ xét ở trên là hàm số cần xây dựng.

*Nhận xét:* Các bạn Nguyễn Đức Minh (11A Lý Thường Kiệt, Hà Nội) và Đoàn Quốc Chiến (A10, ĐHTH HN) có lời giải gần giống trên. Một số bạn khác chứng minh các hàm số $f(x) = |x|$ khi $|x| \le 1/2$ và $f(x) = 0$ khi $|x| > 1/2$, hoặc $f(x) = \frac{1}{2}\cos x$ cũng thỏa mãn các điều kiện của đề bài. *(T.V.T)*

## Bài 8/148

*Cho tam giác $ABC$ và một điểm $O$ ở trong tam giác đó. Ở bên ngoài tam giác kẻ các đường thẳng song song với các cạnh, cách chúng một khoảng bằng khoảng cách từ $O$ đến cạnh đó. Mỗi đường thẳng đó tạo với một cạnh của tam giác và các phần kéo dài của hai cạnh kia một hình thang. Xác định vị trí của điểm $O$ để tổng diện tích ba hình thang đó là nhỏ nhất.*

**Lời giải** *(theo Hoàng Công Bảo Đàm — Quốc học Huế, Nguyễn Việt Trung — Lam Sơn Thanh Hóa, Phạm Văn Phương — PTNK Hải Hưng, Lê Đạt — Trần Phú Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/151/figures/fig-01-bai-8-148.svg' | relative_url }}" alt="Hình vẽ Bài 8/148: Tam giác ABC và ba hình thang ngoài">
  <figcaption>Hình vẽ Bài 8/148: Các hình thang $BCC_1B_1, CAA_2C_2, ABB_2A_3$.</figcaption>
</figure>

Ký hiệu diện tích các tam giác $ABC, OBC, OCA, OAB$ và các hình thang $BCC_1B_1, CAA_2C_2, ABB_2A_3$ lần lượt là $S, S_1, S_2, S_3, S_1', S_2', S_3'$.

Do tính đồng dạng của $\triangle ABC$ và $\triangle AB_1C_1$ ta có:

$$\frac{S + S_1'}{S} = \left(\frac{AH'}{AH}\right)^2 = \left(\frac{AH + OK}{AH}\right)^2.$$

Ta lại có $\dfrac{S_1}{S} = \dfrac{OK}{AH}$. Vậy $\dfrac{S + S_1'}{S} = \left(1 + \dfrac{S_1}{S}\right)^2$, từ đó suy ra:

$$S_1' = 2S_1 + \frac{S_1^2}{S}.$$

Tương tự $S_2' = 2S_2 + \dfrac{S_2^2}{S}$, $S_3' = 2S_3 + \dfrac{S_3^2}{S}$, và

$$S_1' + S_2' + S_3' = 2(S_1 + S_2 + S_3) + \frac{S_1^2 + S_2^2 + S_3^2}{S} = 2S + \frac{S_1^2 + S_2^2 + S_3^2}{S}$$

(do $S_1 + S_2 + S_3 = S$). Tổng diện tích $S_1' + S_2' + S_3'$ nhỏ nhất khi $S_1^2 + S_2^2 + S_3^2$ nhỏ nhất, tức là khi $S_1 = S_2 = S_3 = S/3$. Vậy **trọng tâm của $\triangle ABC$** là vị trí cần xác định của $O$. *(N.Q.T)*

## Bài 9/148

*Tìm điều kiện mà hình chóp tứ giác $S.ABCD$ phải thỏa mãn để có một mặt cầu đi qua các đỉnh $A, B, C, D$ của đáy và các hình chiếu (vuông góc) $B', C', D'$ của đỉnh $A$ trên các cạnh $SB, SC, SD$.*

**Lời giải** *(của bạn Lê Đạt, 11A Trần Phú Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/151/figures/fig-02-bai-9-148.svg' | relative_url }}" alt="Hình vẽ Bài 9/148: Hình chóp tứ giác S.ABCD và các hình chiếu B', C', D'">
  <figcaption>Hình vẽ Bài 9/148: Hình chóp $S.ABCD$ với các trung điểm $K, L, M$ và tâm $O$.</figcaption>
</figure>

**Điều kiện cần:** Giả sử có mặt cầu tâm $O$ đi qua $A, B, C, D, B', C', D'$. Khi đó giao của mặt cầu này và mặt phẳng đáy là đường tròn đi qua $A, B, C, D$. Vậy đáy $ABCD$ là tứ giác nội tiếp.

Gọi $K, L, M$ lần lượt là trung điểm của $AB, AC, AD$. Ta thấy $K, L, M$ không thẳng hàng vì $B, C, D$ không thẳng hàng.

Mặt cầu tâm $O$ cắt mặt phẳng $(SAB)$ theo đường tròn ngoại tiếp tam giác vuông $ABB'$, có tâm $K$. Vậy $OK \perp (SAB)$, do đó $OK \perp SA$. Tương tự $OL \perp SA$, $OM \perp SA$. Vậy $O, K, L, M$ nằm trên cùng một mặt phẳng vuông góc với $SA$. Nhưng vì $K, L, M$ không thẳng hàng nên mặt phẳng đó chính là mặt phẳng đáy của chóp, nói khác đi $SA$ là đường cao của chóp.

**Điều kiện đủ:** Giả sử $ABCD$ nội tiếp được trong một đường tròn (tâm $O$) và $SA \perp (ABCD)$.

Ta có $OK \perp AB$ lại có $OK \perp SA$ nên $OK \perp (SAB)$. Do $KA = KB = KB'$ nên $OA = OB = OB'$, vậy $B'$ nằm trên mặt cầu tâm $O$ đi qua $A, B, C, D$. Tương tự $C', D'$ cũng nằm trên mặt cầu đó. *(N.Q.T)*

## Bài 10/148

*Trong mặt phẳng cho một đa giác lồi 1986 cạnh. Xét tất cả các tam giác có các đỉnh là đỉnh của đa giác đã cho. Giả sử $P$ là một điểm của mặt phẳng, nằm trong đa giác nhưng không nằm trên cạnh của các tam giác nói trên. Chứng minh rằng số các tam giác chứa điểm $P$ ở trong là một số chẵn.*

**Lời giải** *(của Đoàn Quốc Chiến, 10CT Đại học Tổng hợp Hà Nội)*: Ta sẽ chứng minh trong trường hợp tổng quát hơn: Xét đa giác lồi $2n$ cạnh.

1. Dễ thấy rằng với $n = 2$ thì số tam giác chứa $P$ sẽ là $2$ (số chẵn) nếu $P$ nằm trong tứ giác.
2. Với $n$ bất kỳ, gọi đa giác $2n$ cạnh đã cho là $A_1A_2\dots A_{2n}$.

Xét $\triangle A_iA_jA_k$ bất kỳ ($i, j, k \in \overline{1, 2n}$). Ta thấy $\triangle A_iA_jA_k$ là tam giác chung của $2n - 3$ tứ giác có 3 đỉnh là $A_i, A_j, A_k$ và đỉnh thứ tư là một đỉnh khác của đa giác đã cho.

Như vậy, trong đa giác $A_1\dots A_{2n}$ có một số hữu hạn các tứ giác chứa điểm $P$ mà mỗi tứ giác đều có một số chẵn các tam giác chứa điểm $P$ ở trong $\Rightarrow$ số các tam giác chứa điểm $P$ trong đa giác $A_1\dots A_{2n}$ (kể cả lặp) là 1 số chẵn, ta gọi là $2a$ ($a \in \mathbb{N}$). Mặt khác theo nhận xét trên suy ra mỗi tam giác chứa điểm $P$ đều được tính $2n - 3$ lần vì mọi tam giác đó đều là tam giác chung của $2n - 3$ tứ giác khác nhau. Vậy số tam giác khác nhau chứa điểm $P$ ở trong chính là $\dfrac{2a}{2n - 3}$ phải là 1 số chẵn (đpcm). Bài toán của ta là trường hợp riêng với $n = 993$.

*Nhận xét:* Ngoài bạn Chiến các bạn gửi bài đến đều sai. *(Đ.B.K)*

## Bài 11/148

*Giả sử $n = x_1^2 + x_2^2 + x_3^2$ với $x_1, x_2, x_3$ là các số nguyên ($n > 0$). Chứng minh rằng $n$ không thể có dạng $4^a(8b + 7)$ với $a, b$ nguyên không âm.*

**Lời giải** *(của Bùi Công Minh, 9CT Trần Quốc Toản, Nha Trang)*:

Ta để ý rằng: Với $m$ là một số nguyên bất kỳ thì $m^2$ chia cho $8$ hoặc dư $1$, hoặc dư $4$, hoặc dư $0$.

Giả sử tồn tại số nguyên dương $n = x_1^2 + x_2^2 + x_3^2 = 4^a(8b + 7)$.

- Nếu $a = 0 \Rightarrow n = x_1^2 + x_2^2 + x_3^2 = 8b + 7$: vô lý, vì từ nhận xét trên thì $x_1^2 + x_2^2 + x_3^2$ chia cho $8$ chỉ dư nhiều nhất là $6$.
- Nếu $a \ne 0 \Rightarrow n = x_1^2 + x_2^2 + x_3^2 = 4^a(8b + 7) \mathrel{\vdots} 4$. Cũng theo nhận xét trên $x^2$ chia cho $4$ chỉ dư $1$ hoặc $0$ nên:

$$x_1^2 + x_2^2 + x_3^2 \mathrel{\vdots} 4 \Leftrightarrow \begin{cases} x_1^2 \mathrel{\vdots} 4 \\ x_2^2 \mathrel{\vdots} 4 \\ x_3^2 \mathrel{\vdots} 4 \end{cases} \Leftrightarrow \begin{cases} x_1 = 2x_4 \\ x_2 = 2x_5 \\ x_3 = 2x_6 \end{cases}$$

$$\Rightarrow 4x_4^2 + 4x_5^2 + 4x_6^2 = 4^a(8b + 7) \Rightarrow x_4^2 + x_5^2 + x_6^2 = 4^{a-1}(8b + 7).$$

Cứ làm như vậy sau hữu hạn bước ta có $x_{3k+1}^2 + x_{3k+2}^2 + x_{3k+3}^2 = 8b + 7$ ($k \in \mathbb{N}$). Điều này là vô lý theo chứng minh trên.

Vậy $n = x_1^2 + x_2^2 + x_3^2$ không thể có dạng $4^a(8b + 7)$.

*Nhận xét:* Bài này có thể chứng minh bằng quy nạp theo $a$. Các lời giải khác hoặc lập luận dài dòng hoặc thiếu chính xác. *(Đ.B.K)*

## Bài 12/148

*Cho điểm $P$ nằm trong $\triangle ABC$. Hạ $PA_1 \perp BC$, $PB_1 \perp CA$, $PC_1 \perp AB$. Xét $\triangle A_1B_1C_1$, hạ $PA_2 \perp B_1C_1$, $PB_2 \perp C_1A_1$, $PC_2 \perp A_1B_1$. Xét $\triangle A_2B_2C_2$, hạ $PA_3 \perp B_2C_2$, $PB_3 \perp C_2A_2$, $PC_3 \perp A_2B_2$. Chứng minh rằng $\triangle A_3B_3C_3$ có 3 góc bằng 3 góc của $\triangle ABC$.*

**Lời giải** *(của nhiều bạn)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/151/figures/fig-03-bai-12-148.svg' | relative_url }}" alt="Hình vẽ Bài 12/148: Ba tam giác bàn đạp liên tiếp từ điểm P">
  <figcaption>Hình vẽ Bài 12/148: Các tam giác bàn đạp $A_1B_1C_1$, $A_2B_2C_2$ và $A_3B_3C_3$.</figcaption>
</figure>

Do tính chất: tổng 2 góc đối bằng $2v$ thì tứ giác là nội tiếp, ta có các tứ giác $PA_3C_2B_3$, $PA_2B_1C_2$ và $PB_1AC_1$ nội tiếp, suy ra:

$$\widehat{PA_3B_3} = \widehat{PC_2A_2} = \widehat{PB_1A_2} = \widehat{PAC_1}.$$

Tương tự $\widehat{PA_3C_3} = \widehat{PAB_1}$. Cộng hai đẳng thức theo vế ta được:

$$\widehat{B_3A_3C_3} = \widehat{B_1AC_1} = \widehat{BAC}.$$

Tương tự ta có $\widehat{A_3B_3C_3} = \widehat{ABC}$, $\widehat{A_3C_3B_3} = \widehat{ACB}$. Vậy $\triangle ABC$ và $\triangle A_3B_3C_3$ có các góc tương ứng bằng nhau.

*Nhận xét:* Các bạn Phan Ngọc Hiền (Tuy Hòa, Phú Khánh), Nguyễn Xuân Hương (Đông Sơn, Thanh Hóa), Nguyễn Thị Nguyệt (Hoằng Hóa, Thanh Hóa), Nguyễn Lê Dũng, Bùi Công Minh (Nha Trang) và Hà Thái Sơn (Quảng Ngãi) có lời giải tốt. *(Đ.B.K)*
