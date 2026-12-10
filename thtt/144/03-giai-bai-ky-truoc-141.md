---
layout: thtt_article
title: "Giải các bài toán số 141 (Bài 1/141 – Bài 10/141)"
slug: "03-giai-bai-ky-truoc-141"
section: "Giải bài kỳ trước"
issue: 144
month: "7–8"
year: 1985
magazine_pages: "6–11"
lang: vi
permalink: /thtt/144/03-giai-bai-ky-truoc-141/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 144, tr. 6)</figcaption>
</figure>

## Bài 1/141

*Cho $k, l$ là hai số tự nhiên, $k > l$, thỏa mãn điều kiện sau: Với mọi số tự nhiên $m$ đều có $(11m - 1, k) = (11m - 1, l)$. Chứng minh rằng tồn tại số tự nhiên $n$ sao cho $k = 11^n \cdot l$ ($(a, b)$ ký hiệu ước chung lớn nhất của $a$ và $b$).*

**Lời giải** *(Nguyễn Quảng Cường, lớp 11CT Đại học Tổng hợp Hà Nội).* Ta chứng minh bài toán tổng quát: $k, l, q \in \mathbb{N}$ ($\mathbb{N}$ là tập hợp các số tự nhiên), $p$ nguyên tố, $(p, q) = 1$ sao cho $\forall m \in \mathbb{N}$, $(pm - q, k) = (pm - q, l)$ thì $\exists n \in \mathbb{N}$ để $k = p^n l$. Với $p = 11, q = 1$ ta có bài toán của ta.

1. Trước hết ta chứng minh rằng $a, b, c \in \mathbb{N}$: $(a, c) = 1$ thì $(a, b) = (a, bc)$.

Quả vậy đặt $(a, b) = d$; $a = da_1, b = db_1$; $d, a_1, b_1 \in \mathbb{N}$ và $(a_1, b_1) = 1$. Ta có $(a, bc) = d(a_1, b_1 c) = dd_1$ với $d_1 = (a_1, b_1 c)$. Giả sử $d_1 \ne 1$, khi đó có số nguyên tố $p_1$ để $d_1 \vdots p_1$. Ta suy ra $a_1 \vdots p_1$; $b_1 c \vdots p_1$, vậy $b_1 \vdots p_1$ hoặc $c \vdots p_1$.

Nếu $b_1 \vdots p_1$ thì $(a_1, b_1) \ne 1$ (vô lý). Nếu $c \vdots p_1$ thì do $a_1 \vdots p_1$ ta có $(a, c) \vdots p_1$ (vô lý). Vậy $d_1 = 1$.

2. Thứ hai ta chứng minh rằng nếu $a \in \mathbb{N}$, $(a, p) = 1$ thì tồn tại $m$ để $pm - q \vdots a$.

Quả vậy với $a = 1$ thì mệnh đề đúng hiển nhiên, với $a > 1$ ta hãy xét tập hợp $a$ số sau $\{pj - q \mid j = 1, 2, \dots, a\}$. Nếu trong $a$ số đó không có số nào chia hết cho $a$ thì có hai số $a_1, a_2$ ($a_1 > a_2$) để $pa_1 - q \equiv pa_2 - q \pmod{a}$. Do $(p, a) = 1$ nên $a_1 - a_2 \vdots a$. Điều này không thể xảy ra vì $1 \le a_2 < a_1 \le a$.

3. Bây giờ ta chứng minh bài toán. Ta có $k = p^{k_1} k_0$, $l = p^{l_1} l_0$; $k_1, l_1$ nguyên không âm, $k_0, l_0 \in \mathbb{N}$ và $(p, k_0) = (p, l_0) = 1$, do đó $(k_0 l_0, p) = 1$. Theo (2), $\exists m \in \mathbb{N}$: $pm - q \vdots k_0 l_0$. Do $(p, q) = 1$ nên $(pm - q, p^{k_1}) = 1$. Theo (1), $(pm - q, p^{k_1} k_0) = (pm - q, k_0)$ hay $(pm - q, k) = k_0$. Tương tự $(pm - q, l) = l_0$. Vậy $k_0 = l_0$. Do $k > l$ nên $k_1 > l_1$. Vậy $k = p^{k_1 - l_1} l$, ta lấy $n = k_1 - l_1$.

*NQT.*

## Bài 2/141

*$a, b, c, d$ là bốn số dương thỏa mãn $a \le b \le c \le d$ và $bd \le 1$. Chứng minh rằng*

$$\frac{4}{1 + \sqrt[4]{abcd}} \ge \frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} + \frac{1}{1 + d}.$$

**Lời giải** *(Cao Vi Ba, lớp 11CT Đại học Tổng hợp Hà Nội).* Trước hết ta chứng minh rằng với hai số dương $x, y$ thỏa mãn $xy \le 1$ thì

$$\frac{2}{1 + \sqrt{xy}} \ge \frac{1}{1 + x} + \frac{1}{1 + y}.$$

Thực vậy, bất đẳng thức trên tương đương với các bất đẳng thức sau:

$$(2 + x + y)(1 + \sqrt{xy}) \le 2(1 + x)(1 + y)$$

hay

$$(\sqrt{x} - \sqrt{y})^2 (1 - \sqrt{xy}) \ge 0,$$

đây là bất đẳng thức đúng, dấu bằng xảy ra khi $x = y$ hoặc $xy = 1$.

Áp dụng bất đẳng thức trên cho ba trường hợp: $x = a, y = c$ ($ac \le bd \le 1$); $x = b, y = d$; và $x = \sqrt{ac}, y = \sqrt{bd}$ ($\sqrt{abcd} \le bd \le 1$), ta được:

$$\begin{aligned}
\frac{1}{1 + a} + \frac{1}{1 + c} &\le \frac{2}{1 + \sqrt{ac}}, \\
\frac{1}{1 + b} + \frac{1}{1 + d} &\le \frac{2}{1 + \sqrt{bd}}, \\
\frac{1}{1 + \sqrt{ac}} + \frac{1}{1 + \sqrt{bd}} &\le \frac{2}{1 + \sqrt[4]{abcd}}.
\end{aligned}$$

Suy ra

$$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} + \frac{1}{1 + d} \le \frac{4}{1 + \sqrt[4]{abcd}}.$$

Có dấu «$=$» khi:

$$\begin{cases}
a = c \text{ hoặc } ac = 1, \\
b = d \text{ hoặc } bd = 1, \\
ac = bd \text{ hoặc } abcd = 1.
\end{cases}$$

Chú ý rằng $a \le b \le c \le d$; $ac \le bd \le 1$. Do đó nếu $abcd = 1$ thì $ac = bd = 1$. Nếu $abcd < 1$ thì $ac = bd < 1$ nên $a = c, b = d$, do đó $a = b = c = d$.

Vậy có dấu «$=$» chỉ trong hai trường hợp:

(1) $ac = bd = 1$ với $a = b, c = d$;

(2) $a = b = c = d < 1$.

*NQT.*

## Bài 3/141

*Cho dãy số thực $x_0, x_1, \dots, x_n$ với $x_0 = 0, x_n \le 1$ thỏa mãn hệ thức:*

$$x_{k+1} = x_k + \frac{1}{1191}\sqrt{1 - x_k^2}, \qquad k = 0, 1, 2, \dots, n - 1.$$

*Hỏi có thể $n = 1985$ hay không?*

**Lời giải.** Từ điều kiện của đề bài dễ dàng chứng minh được:

$$1 \ge x_n \ge x_{n-1} \ge \dots \ge x_2 \ge x_1 > x_0 = 0. \tag{1}$$

Ta xét hai trường hợp sau:

1) *Trường hợp 1:* $x_n = 1$. Ta có:

$$\begin{aligned}
x_1 &= x_0 + \frac{1}{1191}\sqrt{1 - x_0^2} = \frac{1}{1191} < 1, \\
x_2 &= x_1 + \frac{1}{1191}\sqrt{1 - x_1^2} = \frac{1}{1191} + \frac{\sqrt{1191^2 - 1}}{1191^2} < 1.
\end{aligned}$$

Nhận xét thấy rằng $x_2$ nhận giá trị vô tỷ. Từ đây kết hợp với hệ thức của đề ra ta thấy: $\forall k, 2 \le k \le n$, $x_k$ nhận các giá trị vô tỷ. Mà $1$ là số hữu tỷ nên $x_n$ không thể nhận giá trị bằng $1$ được. Và do vậy việc giải bài toán chỉ qui về việc xét:

2) *Trường hợp 2:* $x_n < 1$. Khi đó (1) trở nên chặt chẽ hơn:

$$1 > x_n > x_{n-1} > \dots > x_2 > x_1 > x_0 = 0. \tag{2}$$

Đặt $x_i = \sin\alpha_i$, $0 \le \alpha_i < \pi/2$, $i = \overline{0, n}$. Lúc đó hệ thức của đề ra trở thành:

$$\begin{aligned}
\sin\alpha_{k+1} &= \sin\alpha_k + \frac{1}{1191}\cos\alpha_k \\
\iff \sin\alpha_{k+1} - \sin\alpha_k &= \frac{1}{1191}\cos\alpha_k \\
\iff 2\sin\frac{\alpha_{k+1} - \alpha_k}{2}\cos\frac{\alpha_{k+1} + \alpha_k}{2} &= \frac{1}{1191}\cos\alpha_k. \tag{3}
\end{aligned}$$

Do trong khoảng $[0, \pi/2)$ hàm $\sin x$ là hàm đồng biến nên từ (2) suy ra $\pi/2 > \alpha_n > \alpha_{n-1} > \dots > \alpha_2 > \alpha_1 > \alpha_0 = 0$. Từ đây ta có:

$$\frac{\pi}{2} > \frac{\alpha_{k+1} + \alpha_k}{2} > \alpha_k \ge 0, \qquad k = \overline{0, n - 1} \tag{4}$$

và

$$0 < \frac{\alpha_{k+1} - \alpha_k}{2} < \frac{\pi}{2}, \qquad k = \overline{0, n - 1}. \tag{5}$$

Từ (4) suy ra $\cos\dfrac{\alpha_{k+1} + \alpha_k}{2} \ne 0$. Và do trong khoảng $[0, \pi/2)$ hàm $\cos x$ là hàm nghịch biến nên cũng từ (4) ta có:

$$\cos\frac{\alpha_{k+1} + \alpha_k}{2} < \cos\alpha_k.$$

Bởi vậy:

$$(3) \iff 2\sin\frac{\alpha_{k+1} - \alpha_k}{2} > \frac{1}{1191}. \tag{6}$$

Vì $\sin x < x$ trong khoảng $(0, \pi/2)$ nên từ (5) suy ra $\sin\dfrac{\alpha_{k+1} - \alpha_k}{2} < \dfrac{\alpha_{k+1} - \alpha_k}{2}$. Do đó:

$$\begin{aligned}
(6) &\implies \alpha_{k+1} - \alpha_k > \frac{1}{1191} \implies \sum_{k=0}^{n-1} (\alpha_{k+1} - \alpha_k) > \frac{n}{1191} \\
&\iff \alpha_n > \frac{n}{1191} \implies \frac{\pi}{2} > \frac{n}{1191} \quad (\text{do } \alpha_n < \pi/2) \\
&\implies \frac{n}{1191} < \frac{5}{3} \quad (\text{do } \pi/2 < 5/3) \iff n < \frac{5 \cdot 1191}{3} = 1985.
\end{aligned}$$

Vậy $n$ không thể bằng $1985$ được!

*Nhận xét:* Hầu hết các bạn gửi lời giải tới đều không đặt điều kiện khác $0$ cho $\cos\dfrac{\alpha_{k+1} + \alpha_k}{2}$ khi làm bước chuyển tiếp từ (3) sang (6). Do vậy các bạn đều bỏ sót trường hợp 1 khi giải bài. Riêng bạn *Phùng Hồ Hải* ($A_010$ ĐHTH Hà Nội) có đề cập tới trường hợp đó, nhưng cũng chưa giải quyết được trọn vẹn.

*N.K.M.*

## Bài 4/141

*Các số $a, b, c$ phải thỏa mãn điều kiện gì để hệ phương trình sau*

$$\begin{cases}
ax^3 - bx + c = 0 \\
x^6 + x^4 + x^2 + a^2 + b^2 + ab + c = 0
\end{cases}$$

*có nghiệm?*

**Lời giải** *(của nhiều bạn).* Trước hết ta tìm điều kiện cần để hệ có nghiệm. Giả sử hệ có nghiệm $x = x_0$. Bằng cách đặt $x_0^3 = y_0$ ta có thể viết:

$$x_0^6 = y_0^2; \qquad x_0^4 = x_0 y_0; \qquad x_0^3 = y_0.$$

Vì vậy hệ đã cho trở thành hệ các đẳng thức:

$$\begin{cases}
ay_0 - bx_0 + c = 0 \\
y_0^2 + x_0 y_0 + x_0^2 + a^2 + b^2 + ab + c = 0.
\end{cases}$$

Khử $c$ ta được:

$$ay_0 - bx_0 = y_0^2 + x_0 y_0 + x_0^2 + a^2 + b^2 + ab$$

hay:

$$2y_0^2 + 2x_0^2 + 2a^2 + 2b^2 + 2ab + 2x_0 y_0 + 2bx_0 - 2ay_0 = 0$$

hay:

$$(y_0 + x_0)^2 + (a + b)^2 + (b + x_0)^2 + (a - y_0)^2 = 0.$$

Do vậy $y_0 = a = -b = x_0 = -y_0$. Từ đó suy ra $x_0 = a = b = 0$, do đó $c = 0$.

Vậy điều kiện cần để hệ có nghiệm là $a = b = c = 0$. Ngược lại, với điều kiện $a = b = c = 0$ ta được hệ có một nghiệm $x = 0$.

*N.V.M.*

## Bài 5/141

*Chứng minh rằng:*

$$\sum_{k=0}^{n} \frac{u_{k+1}}{C_n^k} = \frac{u_1 + u_{n+1}}{2} \cdot \frac{n + 1}{2^{n+1}} \sum_{k=1}^{n+1} \frac{2^k}{k}.$$

*Ở đó $C_n^k$ là tổ hợp chập $k$ của $n$; $\{u_k\}$ là cấp số cộng.*

**Lời giải.** Do $\{u_k\}$ là cấp số cộng ta có: $u_{k+1} + u_{n-k+1} = u_1 + u_{n+1}$ với mọi $k = \overline{0, n}$. Lại có:

$$2\sum_{k=0}^{n} \frac{u_{k+1}}{C_n^k} = \sum_{k=0}^{n} \left(\frac{u_{k+1}}{C_n^k} + \frac{u_{n-k+1}}{C_n^{n-k}}\right) = \sum_{k=0}^{n} \frac{u_{k+1} + u_{n-k+1}}{C_n^k} = (u_1 + u_{n+1})\sum_{k=0}^{n} \frac{1}{C_n^k},$$

nên điều phải chứng minh tương đương với:

$$\sum_{k=0}^{n} \frac{1}{C_n^k} = \frac{n + 1}{2^{n+1}} \sum_{k=1}^{n+1} \frac{2^k}{k}.$$

Ta sẽ chứng minh bằng quy nạp. Với $n = 1$ hiển nhiên đúng. Giả sử đúng với $p$, tức là:

$$\sum_{k=0}^{p} \frac{1}{C_p^k} = \frac{p + 1}{2^{p+1}} \sum_{k=1}^{p+1} \frac{2^k}{k}$$

hay

$$\sum_{k=0}^{p} \frac{u_{k+1}}{C_p^k} = \frac{u_1 + u_{p+1}}{2} \cdot \frac{p + 1}{2^{p+1}} \sum_{k=1}^{p+1} \frac{2^k}{k}.$$

Ta phải chứng minh bài toán đúng với $(p + 1)$. Thực vậy:

$$\begin{aligned}
\sum_{k=0}^{p+1} \frac{1}{C_{p+1}^k} &= \frac{1}{C_{p+1}^0} + \sum_{k=0}^{p} \frac{1}{C_{p+1}^{k+1}} \\
&= 1 + \frac{1}{p + 1} \sum_{k=0}^{p} \frac{k + 1}{C_p^k} \\
&= 1 + \frac{1}{p + 1} \cdot \frac{p + 2}{2} \cdot \frac{p + 1}{2^{p+1}} \sum_{k=1}^{p+1} \frac{2^k}{k} \\
&= \frac{p + 2}{2^{p+2}} \sum_{k=1}^{p+2} \frac{2^k}{k}.
\end{aligned}$$

*Nhận xét:* Các bạn *Nguyễn Phương Tuấn*, *Nguyễn Quang Thái* (ĐHSP Hà Nội 1), *Đặng Vũ Sơn* (11 CT, ĐHTH Hà Nội), *Nguyễn Thục Vân* (11, PTTH Thăng Long, Hà Nội), *Nguyễn Ngọc Văn Khoa* (11 CT, Phan Châu Trinh, Đà Nẵng) và bạn *Nguyễn Gia Bảo* (11 CT, Lê Hồng Phong, HCM) có lời giải tốt.

*T.V.T.*

## Bài 6/141

*Xét các tứ giác phẳng có các cạnh $a, b, c, d$ thỏa mãn điều kiện:*

$$\max(ab + cd,\; ac + bd,\; ad + bc) = 1.$$

*Tìm tứ giác có diện tích lớn nhất.*

**Lời giải** *(của nhiều bạn).* Xét trường hợp khi $ABCD$ là tứ giác lồi.

1) Giả sử $ab + cd = 1$. Khi đó (h. 1):

$$S_{ABCD} = \frac{1}{2}ab\sin B + \frac{1}{2}cd\sin D \le \frac{1}{2}ab + \frac{1}{2}cd = \frac{1}{2}(ab + cd) = \frac{1}{2}.$$

Vậy $\max S_{ABCD} = \dfrac{1}{2}$ khi $\widehat{B} = \widehat{D} = 1\text{v}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-03-bai6-h1.svg' | relative_url }}" alt="Hình 1: Tứ giác lồi ABCD với đường chéo AC">
  <figcaption>Hình 1</figcaption>
</figure>

2) Tương tự, nếu $ad + bc = 1$ thì (xem hình 2):

$$S_{ABCD} = \frac{1}{2}ad\sin A + \frac{1}{2}bc\sin C \le \frac{1}{2}ad + \frac{1}{2}bc = \frac{1}{2}(ad + bc) = \frac{1}{2}.$$

Vậy $\max S_{ABCD} = \dfrac{1}{2}$ khi $\widehat{A} = \widehat{C} = 1\text{v}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-03-bai6-h2.svg' | relative_url }}" alt="Hình 2: Tứ giác lồi ABCD với đường chéo BD">
  <figcaption>Hình 2</figcaption>
</figure>

3) Xét các tứ giác thỏa mãn điều kiện $ac + bd = 1$ (xem hình 3).

Gọi $M$ là điểm giữa của $BD$. Qua $M$ dựng đường thẳng $\Delta$ vuông góc với $BD$. Gọi $A'$ là điểm đối xứng của $A$ qua $\Delta$. Khi đó:

$$S_{ABCD} = S_{A'BCD} = \frac{1}{2}ac\sin\widehat{A'DC} + \frac{1}{2}bd\sin\widehat{A'BC} \le \frac{1}{2}(ac + bd) = \frac{1}{2}.$$

Vậy trong trường hợp này $\max S_{ABCD} = \dfrac{1}{2}$ khi $\widehat{A'DC} = \widehat{A'BC} = 1\text{v}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-03-bai6-h3.svg' | relative_url }}" alt="Hình 3: Tứ giác ABCD, đường trung trực Delta của BD và điểm A' đối xứng của A qua Delta">
  <figcaption>Hình 3</figcaption>
</figure>

Nhận xét rằng khi $ABCD$ là tứ giác lõm thì $S_{ABCD} < \dfrac{1}{2}$. Vậy $\max S_{ABCD} = \dfrac{1}{2}$ đạt được, chẳng hạn khi $ABCD$ là hình vuông có cạnh $= \dfrac{\sqrt{2}}{2}$.

*Nhận xét:* Rất nhiều bạn giải trường hợp 3 bằng cách sử dụng bất đẳng thức Ptôlêmê và không chỉ ra được trường hợp xảy ra đẳng thức.

*N.V.M.*

## Bài 7/141

*Tìm các giá trị của $k$ để tồn tại một hàm số liên tục $f(x)$ sao cho $f(f(x)) = k \cdot x^{25}$ với mọi giá trị thực của $x$.*

**Lời giải.**

+) *Điều kiện cần:* Vì với $k = 0$ ta luôn có thể chọn $f(x) \equiv 0$ nên ta chỉ cần xét $k \ne 0$.

Vì $f(f(x)) = k \cdot x^{25}$ với $k \ne 0$, nên ta suy ra $f(x) \ne f(y)$ khi $x \ne y$. Nhưng hàm $f$ liên tục nên $f$ phải là hàm đơn điệu $\implies f \circ f$ là hàm đơn điệu tăng chặt $\implies k > 0$.

+) *Điều kiện đủ:* Đảo lại, nếu $k > 0$ ta có thể lấy:

$$f(x) = \sqrt[6]{k} \cdot x^5.$$

*Nhận xét:* Đa số các bạn tham gia đều gửi lời giải đúng, tuy vậy do không nhận xét về tính đơn điệu tăng của hàm $f \circ f$ nên lời giải dài dòng.

*Đ.B.K.*

## Bài 8/141

*Cho $6$ điểm trên mặt phẳng. Chứng minh rằng tỷ số giữa khoảng cách lớn nhất với khoảng cách bé nhất giữa các điểm đó không nhỏ hơn $\sqrt{3}$.*

**Lời giải.** Nếu có $3$ điểm nào thẳng hàng thì dễ dàng thấy tỷ số phải xét $\ge 2 > \sqrt{3}$.

Giả sử không có $3$ điểm nào thẳng hàng, ta sẽ chứng minh tồn tại $3$ điểm là đỉnh $1$ tam giác có một góc $\ge 120^\circ$. Khi đó gọi $a, b, c$ là $3$ cạnh tam giác ($a \ge b \ge c$) ta có:

$$a^2 \ge b^2 + c^2 + bc \ge 3c^2 \implies a/c \ge \sqrt{3}$$

và tỷ số phải xét $\ge a/c \ge \sqrt{3}$.

Nếu $6$ điểm đã cho là $6$ đỉnh $1$ lục giác lồi thì phải có $1$ trong $6$ góc ở đỉnh lục giác $\ge 120^\circ$. Nếu không, trong số $6$ điểm có thể chọn ra $3, 4$, hoặc $5$ điểm là đỉnh của $1$ tam giác, tứ giác hay ngũ giác lồi chứa tất cả các điểm còn lại. Trong cả $3$ trường hợp đều chọn được $4$ điểm $A, B, C, D$ sao cho $D$ nằm trong tam giác $ABC$. Khi đó trong $3$ tam giác $ABD, BCD, CAD$, phải có $1$ tam giác có góc (ở $D$) $\ge 120^\circ$. Bài toán được chứng minh.

*Đ.B.K.*

## Bài 9/141

*Trong hình vuông cạnh $1$ cho $1985$ điểm. Chứng minh rằng từ mỗi điểm trong số các điểm đã cho có một con đường đi qua tất cả các điểm còn lại rồi trở về điểm xuất phát với độ dài nhỏ hơn $100$.*

**Lời giải.** Ta chia mỗi cạnh hình vuông thành $k$ phần bằng nhau (số $k$ sẽ chọn sau), rồi từ các điểm chia vẽ các đường song song với các cạnh của hình vuông. Kết quả, hình vuông đã cho được chia thành $k^2$ hình vuông nhỏ cạnh $1/k$. Tiếp theo, đánh số các hình vuông nhỏ theo chiều như hình vẽ bằng các số từ $1$ đến $k^2$. Đặt tên hình vuông thứ $i$ là $P_i$. Nhận xét rằng chứng minh sẽ kết thúc nếu ta chỉ ra một đường gấp khúc khép kín đi qua các điểm đã cho với độ dài nhỏ hơn $100$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-03-bai9-h4.svg' | relative_url }}" alt="Hình vuông chia thành 4x4 ô vuông nhỏ với đường xoắn ốc (k = 4)">
  <figcaption>Cách chia hình vuông và đánh số các ô vuông nhỏ ($k = 4$)</figcaption>
</figure>

$1985$ điểm đã cho được phân bố trọn vẹn vào $k^2$ hình vuông con (với mỗi điểm nằm trên cạnh chung của $2$ hình vuông con ta qui định nó thuộc vào $1$ trong $2$ hình vuông đó). Khi đó, ta ký hiệu số điểm có trong $P_i$ là $n_i$ (có thể xảy ra $n_i = 0$). Ta xây dựng đường gấp khúc như sau:

1) Nếu $n_1 \ge 1$ ta chọn một điểm bất kỳ trong số đó, rồi từ đó dựng đường gấp khúc nối $(n_1 - 1)$ điểm còn lại. Vì đường chéo của $P_1$ có độ dài $\sqrt{2}/k$ và số cạnh của đường gấp khúc là $(n_1 - 1)$ nên độ dài của đường gấp khúc vừa dựng không vượt quá $(n_1 - 1)\sqrt{2}/k$. Nếu $n_1 = 0$ ta chọn một điểm tùy ý của $P_1$ làm điểm đầu của đường gấp khúc.

2) Nối điểm cuối của đoạn gấp khúc vừa dựng được với một điểm đã cho nằm trong $P_2$ (đoạn thẳng này có độ dài không vượt quá $\sqrt{5}/k$ — là độ dài đường chéo của hình chữ nhật tạo bởi $2$ hình vuông con). Tiếp theo, xây dựng đoạn gấp khúc nối các điểm đã cho nằm trong $P_2$. Nếu $n_2 = 0$ ta nối điểm cuối của đoạn gấp khúc đã dựng trong $P_1$ với một điểm tùy ý của $P_2$ và chuyển sang bước sau.

3) Ta lại nối điểm cuối của đường gấp khúc vừa dựng với một điểm của $P_3$, ...

Cứ như thế quá trình trên sẽ kết thúc ở một điểm của $P_{k^2}$. Nối điểm đó với điểm đầu nằm trong $P_1$. Đoạn nối này có độ dài không vượt quá $\sqrt{2}$ là độ dài của đường chéo hình vuông $ABCD$.

Kết quả ta nhận được một đường gấp khúc khép kín đi qua $1985$ điểm đã cho có độ dài $l$ thỏa mãn:

$$\begin{aligned}
l &\le \sum_{i=1}^{k^2} (n_i - 1)\frac{\sqrt{2}}{k} + k^2 \cdot \frac{\sqrt{5}}{k} + \sqrt{2} \\
&= (1985 - k^2)\frac{\sqrt{2}}{k} + k\sqrt{5} + \sqrt{2} \\
&= \frac{1985\sqrt{2}}{k} + k(\sqrt{5} - \sqrt{2}) + \sqrt{2} \\
&< \frac{1985 \cdot 1{,}42}{k} + 0{,}9k + 1{,}42.
\end{aligned}$$

Từ đây suy ra, nếu chọn $k = 50$ thì

$$l < \frac{1985 \cdot 1{,}42}{50} + 0{,}9 \cdot 50 + 1{,}42 < 100 \quad (\text{đpcm}).$$

*Nhận xét:* Không bạn nào có lời giải hoàn chỉnh. Bạn *Cao Vi Ba* ($A_011$ ĐHTH Hà Nội) có lời giải tương đối tốt hơn cả.

*N.K.M.*

## Bài 10/141

*a) Chứng minh rằng trong một hình hộp, trung điểm các cạnh không xuất phát từ hai đầu mút của một đường chéo cho trước là các đỉnh của một lục giác phẳng có tâm đối xứng.*

*b) Tìm tất cả những hình hộp có tính chất là tất cả các lục giác phẳng ứng với tất cả các đường chéo là lục giác đều.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-03-bai10-h5.svg' | relative_url }}" alt="Hình hộp ABCD.A'B'C'D' và lục giác phẳng MNPQRS có tâm đối xứng O">
  <figcaption>Hình hộp $ABCD.A'B'C'D'$ và lục giác phẳng $MNPQRS$ có tâm đối xứng $O$</figcaption>
</figure>

a) Ta có $BD \parallel B'D'$; $BA' \parallel C'D$ nên mặt phẳng $(BDA') \parallel$ mặt phẳng $(B'CD')$. Theo định lý Talét, mặt phẳng song song cách đều hai mặt phẳng $(BDA')$ và $(B'CD')$ sẽ chứa $6$ trung điểm $M, N, P, Q, R, S$ (xem hình vẽ). Vậy lục giác $MNPQRS$ là phẳng. Với chú ý $O$ là tâm đối xứng của hình hộp ($O$ — giao điểm của $4$ đường chéo của hình hộp) nên $M$ và $Q$; $R$ và $N$; $S$ và $P$ đối xứng với nhau qua $O$. Từ đó suy ra lục giác $MNPQRS$ có tâm đối xứng là $O$.

b) Sử dụng tính chất đường trung bình trong tam giác ta dễ dàng có lục giác phẳng ứng với đường chéo $AC'$ là đều $\iff A'B = A'D = BD$; lục giác phẳng ứng với đường chéo $A'C$ là đều $\iff AB' = AD' = B'D' = BD$; lục giác phẳng ứng với đường chéo $BD'$ là đều $\iff AB' = B'C = AC$. Từ đó suy ra: $AB' = A'B$; $AD' = A'D$; $AC = BD$. Vậy hình hộp thỏa mãn đề bài là *hình hộp chữ nhật*. Gọi $x = AB$; $y = AD$; $z = AA'$, từ $A'D = BD = A'B$ ta có $x^2 + y^2 = y^2 + z^2 = z^2 + x^2 \iff x = y = z$. Tóm lại hình hộp thỏa mãn yêu cầu của đề bài là *hình lập phương*.

*Nhận xét:* Đa số các lời giải gửi tới tòa soạn là rườm rà. Bạn *Lâm Tùng Giang* (11CT, Phan Châu Trinh, Đà Nẵng) có lời giải tốt hơn cả. Đặc biệt, có rất nhiều bạn, thậm chí học ở các lớp chuyên toán, đã tỏ ra nắm không chắc các kiến thức về các mặt phẳng song song, về đường thẳng và mặt phẳng song song khi chứng minh lục giác phẳng.

*T.V.T.*
