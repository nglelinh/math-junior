---
layout: thtt_article
title: "Giải các bài toán thi quốc tế năm 1980 tại Phần Lan"
slug: "02-giai-cac-bai-toan-thi-quoc-te-nam-1980-tai-phan-lan"
section: "Thi toán quốc tế"
author: "T. S."
issue: 129
month: "1–2"
year: 1983
magazine_pages: "3–6"
lang: vi
permalink: /thtt/129/02-giai-cac-bai-toan-thi-quoc-te-nam-1980-tai-phan-lan/
---

Trên báo *Toán học và Tuổi trẻ* số 2 năm 1982 đã giới thiệu và đăng đề toán của các kỳ thi toán quốc tế năm 1980 tại Phần Lan và Lúc-xem-bua. Tòa soạn nhận được không nhiều bài giải của các bạn gửi đến. Riêng đối với các bài toán thi ở Phần Lan, chỉ có bạn *Nguyễn Văn Minh* (lớp 12/1 trường Phan Châu Trinh, Đà Nẵng) gửi lời giải nhiều bài, trong đó giải tốt các bài số 2, 3 và 6.

Dưới đây là đầu đề và lời giải các bài toán thi ở Phần Lan.

## Bài 1

*Trong tam giác $ABC$, các đường trung trực của các cạnh $AB$ và $AC$ cắt đường thẳng $BC$ tại $X, Y$. Chứng minh rằng để $BC = XY$, một điều kiện đủ là $\operatorname{tg} B \operatorname{tg} C = 3$. Hãy chứng tỏ rằng điều kiện này không phải là cần và hãy tìm điều kiện cần và đủ để $BC = XY$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với trung trực cạnh AB, AC cắt BC tại X, Y">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Vì $X, Y$ là những điểm trên đường thẳng $BC$, nên để lập luận không phụ thuộc vào hình vẽ, ta hãy định hướng đường thẳng $BC$ từ $B$ đến $C$ như trên Hình 1. Đồng thời ta cũng định hướng các góc $B$ và $C$ như trên hình ấy, khi đó dù góc $B$ hay $C$ là nhọn hay tù, ta luôn luôn có

$$\overline{BX} = \frac{c}{2\cos B}, \qquad \overline{YC} = \frac{b}{2\cos C},$$

vậy

$$\overline{BC} = \overline{BX} + \overline{XY} + \overline{YC} = \overline{XY} + \frac{c}{2\cos B} + \frac{b}{2\cos C}. \qquad (1)$$

1) Nếu $\overline{BC} = \overline{XY}$, thì từ $(1)$ và từ định lý hàm số sin, suy ra

$$\begin{aligned}
0 &= \frac{\sin C}{\cos B} + \frac{\sin B}{\cos C} = \frac{\sin B\cos B + \sin C\cos C}{\cos B\cos C} \\
&= \frac{\sin 2B + \sin 2C}{2\cos B\cos C} = \frac{\sin(B + C)\cos(B - C)}{\cos B\cos C} = \frac{\sin A\cos(B - C)}{\cos B\cos C}.
\end{aligned}$$

Vì $\sin A \ne 0$, nên

$$0 = \frac{\cos(B - C)}{\cos B\cos C} = \frac{\cos B\cos C + \sin B\sin C}{\cos B\cos C} = 1 + \operatorname{tg} B\operatorname{tg} C,$$

hay

$$\operatorname{tg} B\operatorname{tg} C = -1.$$

(Dĩ nhiên kết quả này còn tương đương với $|B - C| = \pi/2$.)

2) Nếu $\overline{BC} = \overline{YX} = a$, thì từ $(1)$ suy ra

$$2a = \frac{c}{2\cos B} + \frac{b}{2\cos C},$$

do đó theo định lý hàm số sin, và sử dụng phép biến đổi ở trên:

$$4\sin A = \frac{\sin C}{\cos B} + \frac{\sin B}{\cos C} = \frac{\sin A\cos(B - C)}{\cos B\cos C}.$$

Vì $\sin A \ne 0$, nên suy ra

$$4 = \frac{\cos(B - C)}{\cos B\cos C} = \frac{\cos B\cos C + \sin B\sin C}{\cos B\cos C} = 1 + \operatorname{tg} B\operatorname{tg} C,$$

hay

$$\operatorname{tg} B\operatorname{tg} C = 3.$$

Thành thử điều kiện cần và đủ để $BC = XY$ là hoặc $\operatorname{tg} B\operatorname{tg} C = -1$ hoặc $\operatorname{tg} B\operatorname{tg} C = 3$.

Như vậy $\operatorname{tg} B\operatorname{tg} C = 3$ chỉ là một điều kiện đủ để $BC = XY$, nhưng không phải là điều kiện cần.

Một vài bạn có cách giải khác, nhưng lời giải còn sai sót. Có bạn viết kết luận

$$BC = XY \iff \begin{cases} \operatorname{tg} B\operatorname{tg} C = 3 \\ |B - C| = \pi/2 \end{cases}$$

là một sai lầm nghiêm trọng (do thiếu chữ «hoặc»); chỉ có thể hiểu cách viết đó là hai đẳng thức phải đồng thời thỏa mãn.

## Bài 2

*Dãy $a_0, a_1, a_2, \dots, a_n$ được xác định như sau:*

$$a_0 = \frac{1}{2}, \qquad a_{k+1} = a_k + \frac{1}{n}a_k^2 \qquad (0 \le k < n).$$

*Chứng minh rằng $1 - \dfrac{1}{n} < a_n < 1$.*

**Lời giải.** Để ý rằng

$$\frac{1}{2} = a_0 < a_1 < a_2 < \dots < a_n.$$

Có thể viết quy luật xác định dãy số dưới dạng

$$a_{k+1} = a_k + \frac{a_k^2}{n} = \frac{a_k(n + a_k)}{n},$$

do đó

$$\frac{1}{a_{k+1}} = \frac{n}{a_k(n + a_k)} = \frac{1}{a_k} - \frac{1}{n + a_k}. \qquad (1)$$

1) Do $a_k > 0$, nên từ $(1)$ suy ra

$$\frac{1}{a_{k+1}} > \frac{1}{a_k} - \frac{1}{n}.$$

Viết các bất đẳng thức này với $k = 0, 1, 2, \dots, n - 1$, rồi cộng lại thì được

$$\frac{1}{a_n} > \frac{1}{a_0} - \frac{n}{n} = 2 - 1 = 1,$$

vậy $a_n < 1$.

2) Với $0 \le k \le n$, ta có $a_k < 1$, nên lại từ $(1)$ suy ra

$$\frac{1}{a_{k+1}} < \frac{1}{a_k} - \frac{1}{n + 1}.$$

Viết các bất đẳng thức này với $k = 0, 1, \dots, n - 1$, rồi cộng lại thì được

$$\frac{1}{a_n} < \frac{1}{a_0} - \frac{n}{n + 1} = 2 - \frac{n}{n + 1} = \frac{n + 2}{n + 1},$$

vậy

$$a_n > \frac{n + 1}{n + 2} = 1 - \frac{1}{n + 2},$$

và dĩ nhiên $a_n > 1 - \dfrac{1}{n}$.

*Nhận xét.* Bạn *Nguyễn Văn Minh* có lời giải tốt, bằng cách đưa ra bất đẳng thức kép

$$\frac{n}{2n + 1 - k} < a_k < \frac{n}{2n - k} \qquad (k = 1, 2, \dots, n). \qquad (2)$$

Để chứng tỏ rằng bất đẳng thức kép này đúng, bạn Minh nhận xét nó đúng cho $k = 1$, sau đó dùng phép quy nạp theo $k$. Tuy nhiên về mặt phương pháp, việc đưa ra bất đẳng thức $(2)$ có phần «không tự nhiên», thực chất là kết quả của một quá trình đoán mò.

Bài toán 2 ở trên cũng là một phương án đơn giản hóa của bài toán cùng kiểu loại — một bài toán do Thụy Điển đề nghị làm đề thi trong kỳ thi Toán thế giới lần 16 (1974) nhưng lần ấy Hội đồng giám khảo cho rằng bài ấy quá khó:

*«Cho $a$ là một số thực, $0 < a < 1$, và $n$ là một số tự nhiên tùy ý. Với mỗi $n$ lập dãy số $a_0, a_1, a_2, \dots, a_n$ theo quy luật $a_0 = a,\ a_{k+1} = a_k + a_k^2/n$ ($0 \le k < n$). Hãy chứng minh rằng tồn tại một số thực $A$ (phụ thuộc vào $a$) sao cho $0 < n(A - a_n) < A^3$.»*

## Bài 3

*Xem phương trình*

$$x^n + 1 = y^{n+1},$$

*trong đó $n$ là một số tự nhiên lớn hơn $1$. Chứng minh rằng phương trình không có nghiệm nguyên dương $(x, y)$ với $x$ và $n + 1$ nguyên tố cùng nhau.*

**Lời giải** *(của bạn Nguyễn Văn Minh).* Giả sử ngược lại, phương trình có nghiệm nguyên dương $(x_0, y_0)$ mà $(x_0, n + 1) = 1$, ta có

$$x_0^n = (y_0 - 1)(y_0^n + y_0^{n-1} + \dots + 1). \qquad (1)$$

Ta biểu diễn $A = y_0^n + y_0^{n-1} + \dots + 1 = k(y_0 - 1) + n + 1$.

Nếu $A$ và $y_0 - 1$ có cùng một ước số nguyên tố $p > 1$ thì $p$ cũng là ước số của $n + 1$, và theo $(1)$ thì $p$ cũng là ước số của $x_0^n$, do đó $p$ là ước số của $x_0$. Mâu thuẫn vì $(x_0, n + 1) = 1$. Vậy $(y_0 - 1,\ y_0^n + y_0^{n-1} + \dots + 1) = 1$. Từ đây và từ $(1)$ suy ra

$$y_0^n + y_0^{n-1} + \dots + 1 = x_1^n. \qquad (2)$$

Từ $(2)$ suy ra $x_1 > y_0$ (vì $n > 1$) $\implies x_1 \ge y_0 + 1$:

$$x_1^n \ge (y_0 + 1)^n = y_0^n + ny_0^{n-1} + \dots + ny_0 + 1 > y_0^n + y_0^{n-1} + \dots + 1,$$

mâu thuẫn với $(2)$. Vậy điều giả sử ngược lại là sai $\implies$ đ.p.c.m.

## Bài 4

*Một đa giác lồi $2n$ cạnh nội tiếp trong hình tròn, có $n - 1$ cặp cạnh đối song song. Với những giá trị nào của $n$ thì hai cạnh đối còn lại cũng song song?*

**Lời giải.** 1) Ta chứng minh nếu $n$ lẻ thì đa giác lồi $2n$ cạnh nội tiếp đã có $n - 1$ cặp cạnh đối song song thì cặp cạnh đối còn lại cũng song song. Giả sử đa giác $A_1A_2\dots A_{2n}$ có $A_iA_{i+1} \parallel A_{n+i}A_{n+i+1}$ với $i = 1, 2, \dots, n - 1$; ta chứng minh $A_1A_{2n} \parallel A_nA_{n+1}$. Gọi độ dài cung $A_iA_{i+1}$ là $a_i$ với $i = 1, 2, \dots, 2n - 1$ và độ dài cung $A_{2n}A_1$ là $a_{2n}$. Từ $A_1A_2 \parallel A_{n+1}A_{n+2}$ suy ra

$$a_2 + a_3 + \dots + a_n = a_{n+2} + a_{n+3} + \dots + a_{2n}. \qquad (1)$$

Tương tự, từ $A_iA_{i+1} \parallel A_{n+i}A_{n+i+1}$, $i = 2, \dots, n - 1$, suy ra

$$\begin{aligned}
a_3 + a_4 + \dots + a_{n+1} &= a_{n+3} + \dots + a_{2n} + a_1 \qquad (2) \\
a_4 + a_5 + \dots + a_{n+2} &= a_{n+4} + \dots + a_{2n} + a_1 + a_2 \qquad (3) \\
&\;\;\vdots \\
a_n + a_{n+1} + \dots + a_{2n-2} &= a_{2n} + a_1 + \dots + a_{n-2}. \qquad (n - 1)
\end{aligned}$$

Với các đẳng thức trên, lấy $(1)$ trừ $(2)$, $(3)$ trừ $(4)$, ..., $(n - 2)$ trừ $(n - 1)$ vế với vế rồi cộng tất cả kết quả lại thì được

$$a_1 + a_2 + \dots + a_{n-1} = a_{n+1} + \dots + a_{2n-1}.$$

Đẳng thức này chứng tỏ $A_1A_{2n} \parallel A_nA_{n+1}$.

2) Với $n$ chẵn thì có đa giác $2n$ cạnh nội tiếp có duy nhất cặp cạnh đối không song song.

Thật vậy, từ một đa giác $2(n - 1)$ cạnh, $n - 1$ lẻ, có tất cả các cặp cạnh đối song song và không bằng nhau (chẳng hạn đa giác chia đường tròn ngoại tiếp thành các cung có độ dài $\dfrac{\pi}{3(n - 1)}$, $\dfrac{2\pi}{3(n - 1)}$ xen kẽ nhau), ta gọi một cặp cạnh đối là $AB, CD$. Lấy $E$ trên cung $AB$ và $F$ trên cung $CD$ sao cho $\widehat{EAB} = \widehat{FDC}$.

Khi đó sẽ có $AE \parallel DF$. Dễ dàng chứng minh được $EB$ và $CF$ không song song với nhau. Đa giác $2n$ cạnh có các đỉnh là các đỉnh của đa giác $2(n - 1)$ cạnh này và hai đỉnh là $E$ và $F$ sẽ có duy nhất cặp cạnh đối $EB, CF$ không song song với nhau.

Bạn *Nguyễn Văn Minh* dựng đa giác $2n$ cạnh có duy nhất cặp cạnh đối không song song xuất phát từ một hình thang nội tiếp chứa tâm hình tròn có cạnh bên không song song. Thiếu sót của bạn Minh là không hạn chế độ dài cạnh bên hình thang (theo $n$) để đảm bảo dựng được đa giác theo yêu cầu.

## Bài 5

*Một đường thẳng song song với trục hoành được gọi là «có tính tam giác» đối với đường cong*

$$y = x^4 + px^3 + qx^2 + rx + s,$$

*nếu nó cắt đường cong này tại $4$ điểm khác nhau $A, B, C, D$ (theo thứ tự ấy) và từ các đoạn $AB, AC, AD$ có thể lập được một tam giác.*

*Chứng minh rằng với đường cong trên thì mọi đường thẳng song song với trục hoành, cắt đường cong tại $4$ điểm khác nhau, hoặc đồng thời có tính tam giác, hoặc đồng thời không có tính tam giác.*

**Lời giải.** Đường thẳng $y = m$ cắt đường cong

$$y = x^4 + px^3 + qx^2 + rx + s$$

tại $4$ điểm $A, B, C, D$ có hoành độ tương ứng là $a, b, c, d$ ($a < b < c < d$) thì $a, b, c, d$ là nghiệm của phương trình

$$x^4 + px^3 + qx^2 + rx + s - m = 0.$$

$y = m$ có tính tam giác nếu $AB + AC > AD$

$$\iff a + d < b + c. \qquad (1)$$

$y = m$ không có tính tam giác nếu $AB + AC \le AD$

$$\iff a + d \ge b + c. \qquad (2)$$

Đổi biến $X = x + p/4 \iff x = X - p/4$. Phương trình trên trở thành

$$X^4 + tX^3 + uX^2 + vX + w = 0.$$

Dễ thấy được $t = 0$ và $v = \dfrac{p^3 - 4pq + 8r}{8}$. Tất nhiên nghiệm của phương trình này là $\alpha = a + p/4$, $\beta = b + p/4$, $\gamma = c + p/4$, $\eta = d + p/4$, và

$$(1) \iff \alpha + \eta < \beta + \gamma, \qquad (1')$$
$$(2) \iff \alpha + \eta \ge \beta + \gamma. \qquad (2')$$

Theo Vi-ét ta có

$$\alpha + \beta + \gamma + \eta = t = 0 \qquad (3)$$

và

$$v = -(\alpha\beta\gamma + \alpha\beta\eta + \alpha\gamma\eta + \beta\gamma\eta).$$

Theo $(3)$ thì $\alpha = -(\beta + \gamma + \eta)$, nên

$$v = -\big[-(\beta + \gamma + \eta)(\beta\gamma + \beta\eta + \gamma\eta) + \beta\gamma\eta\big],$$

hay

$$v = (\beta + \gamma)(\beta + \eta)(\gamma + \eta). \qquad (4)$$

Từ biểu thức của $v$ tính theo $p, q, r$ ở trên, ta thấy với mỗi đường cong thì $v$ được xác định duy nhất. Ta chứng minh: nếu $v > 0$ thì mọi đường $y = m$ cắt đường cong tại $4$ điểm đều có tính tam giác, nếu $v \le 0$ thì trái lại.

Do $a < b < c < d$ nên $\alpha < \beta < \gamma < \eta$

$$\implies \beta + \gamma < \beta + \eta < \gamma + \eta \qquad (5)$$

và

$$\beta + \eta > \alpha + \gamma \implies \beta + \eta > 0 \qquad (6)$$

(suy ra $(6)$ do $(3)$).

- Nếu $v > 0$ thì từ $(4), (5), (6)$ suy ra

$$\beta + \gamma > 0. \qquad (7)$$

Từ $(7)$ và $(3)$ suy ra $(1') \iff (1) \implies$ đ.p.c.m.

- Nếu $v \le 0$ thì từ $(4), (5), (6)$ suy ra

$$\beta + \gamma \le 0. \qquad (8)$$

Từ $(8)$ và $(3)$ suy ra $(2') \iff (2) \implies$ đ.p.c.m.

## Bài 6

*Trong dạng thập phân của số $(\sqrt{2} + \sqrt{3})^{1980}$, hãy tìm chữ số hàng đơn vị và chữ số đầu tiên sau dấu phẩy.*

**Lời giải.** Ta có bổ đề:

*Bổ đề.* Với $a$ và $n$ là các số tự nhiên, thì tồn tại số tự nhiên $N$ để cho

$$(a + \sqrt{a^2 - 1})^n = N + \sqrt{N^2 - 1}.$$

*Chứng minh:*

$$(a + \sqrt{a^2 - 1})^n = a^n + C_n^1 a^{n-1}\sqrt{a^2 - 1} + C_n^2 a^{n-2}(\sqrt{a^2 - 1})^2 + \dots + (\sqrt{a^2 - 1})^n.$$

Đặt

$$N = a^n + C_n^2 a^{n-2}(\sqrt{a^2 - 1})^2 + C_n^4 a^{n-4}(\sqrt{a^2 - 1})^4 + \dots$$

bằng tổng tất cả các số hạng nguyên của khai triển trên. Đặt tổng tất cả các số hạng còn lại bằng $V$, ta chứng minh $V = \sqrt{N^2 - 1}$. Ta có

$$(a + \sqrt{a^2 - 1})^n = N + V, \qquad (1)$$
$$(a - \sqrt{a^2 - 1})^n = N - V. \qquad (2)$$

Nhân $(1)$ và $(2)$ vế với vế sẽ được $N^2 - V^2 = 1 \implies V = \sqrt{N^2 - 1}$ (đ.p.c.m.).

Trở lại bài toán, ta có

$$(\sqrt{2} + \sqrt{3})^{1980} = (\sqrt{2} + \sqrt{3})^{2 \cdot 990} = (5 + \sqrt{24})^{990} = (5 + \sqrt{25 - 1})^{990}.$$

$$N = 5^{990} + \dots + C_{990}^{2k}\, 5^{990 - 2k}(25 - 1)^k + \dots + (25 - 1)^{495}$$

có chữ số hàng đơn vị là $9$ (vì mọi số hạng trước số hạng cuối đều tận cùng bằng $5$ hoặc $0$, cụ thể chia hết cho $5$ và $25$, còn số hạng cuối $24^{495} \equiv 4 \pmod{10}$, và tổng tất cả các số hạng chia hết cho $5$ ở trên có tính chẵn lẻ là lẻ nên tận cùng bằng $5$, cộng $4$ được $9$).

Chữ số hàng đơn vị của $(\sqrt{2} + \sqrt{3})^{1980} = N + \sqrt{N^2 - 1}$ là chữ số hàng đơn vị của $N + (N - 1)$, là $7$.

Chữ số đầu tiên sau dấu phẩy là chữ số hàng đơn vị của $10\sqrt{N^2 - 1} = \sqrt{100N^2 - 100}$.

Do $N > 101/20$ nên

$$\sqrt{100N^2 - 100} > 10N - 1.$$

Hiển nhiên $\sqrt{100N^2 - 100} < 10N$.

Vậy chữ số đầu tiên sau dấu phẩy của $(\sqrt{2} + \sqrt{3})^{1980}$ là chữ số hàng đơn vị của $10N - 1$, là $9$.
