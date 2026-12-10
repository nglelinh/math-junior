---
layout: thtt_article
title: "Giải các bài Toán số 101 (Bài 1/101 – Bài 10/101)"
slug: "03-giai-bai-ky-truoc-101"
section: "Giải bài kỳ trước"
issue: 104
month: 10
year: 1978
magazine_pages: "5–9"
lang: vi
permalink: /thtt/104/03-giai-bai-ky-truoc-101/
---

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/photos/header-giai-bai.webp' | relative_url }}" alt="Tiêu đề chuyên mục Giải bài kỳ trước"><figcaption>Chuyên mục Giải bài kỳ trước — THTT Số 104</figcaption></figure>

## Bài 1/101

Cho tam giác $ABC$ có góc $A$ vuông, đường cao $AH$ có độ dài $z$. Đặt $HB = x$, $HC = y$. Chứng minh rằng nếu ta có $x + y + z = xyz$ thì $z \ge \sqrt{3}$.

*Lời giải.* Vì tam giác $ABC$ vuông nên ta có $z^2 = xy$. Từ đó $z^3 = xyz$.

Theo giả thiết, $xyz = x + y + z$ nên ta có

$$z^3 = x + y + z. \tag{1}$$

Nếu gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$ thì rõ ràng

$$x + y = 2R \ge 2z.$$

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig03-bai-1-101.svg' | relative_url }}" alt="Tam giác vuông ABC tại A, đường cao AH = z, HB = x, HC = y"><figcaption>Hình minh họa Bài 1/101</figcaption></figure>

Vì vậy

$$x + y + z \ge 3z. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra

$$z^3 \ge 3z \implies z^2 \ge 3 \implies z \ge \sqrt{3} \quad (\text{đ.p.c.m.}).$$

---

## Bài 2/101

Cho tam giác $ABC$, $O$ là một điểm trong tam giác. Các đường thẳng $AO, BO, CO$ cắt các cạnh của tam giác tương ứng tại $A_1, B_1, C_1$. Tìm vị trí của $O$ để biểu thức

$$P = \frac{OA}{OA_1} + \frac{OB}{OB_1} + \frac{OC}{OC_1}$$

đạt giá trị nhỏ nhất.

*Lời giải (của nhiều bạn).* Gọi $S$ là diện tích tam giác $ABC$; $S_1, S_2, S_3$ tương ứng là diện tích các tam giác $OBC, OCA, OAB$. Ta có

$$S = S_1 + S_2 + S_3.$$

Để tìm giá trị nhỏ nhất của $P$, ta tìm giá trị nhỏ nhất của $P + 3$:

$$\begin{aligned}
P + 3 &= \frac{AA_1}{OA_1} + \frac{BB_1}{OB_1} + \frac{CC_1}{OC_1} \\
&= \frac{S}{S_1} + \frac{S}{S_2} + \frac{S}{S_3} \\
&\ge \frac{3S}{\sqrt[3]{S_1 S_2 S_3}} = \frac{9S}{3\sqrt[3]{S_1 S_2 S_3}} \ge \frac{9S}{S_1 + S_2 + S_3} = \frac{9S}{S} = 9.
\end{aligned}$$

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig04-bai-2-101.svg' | relative_url }}" alt="Tam giác ABC, điểm O bên trong và các đường AO, BO, CO cắt cạnh tại A1, B1, C1"><figcaption>Hình minh họa Bài 2/101</figcaption></figure>

Vậy $P$ đạt giá trị nhỏ nhất bằng $6$ khi $S_1 = S_2 = S_3$, tức là khi $O$ là trọng tâm của tam giác $ABC$.

---

## Bài 3/101

Chứng minh rằng với một lục giác lồi bất kỳ thì bao giờ cũng có thể tìm được một đỉnh của nó sao cho ba đường chéo xuất phát từ đỉnh đó có thể lấy làm ba cạnh của một tam giác. Có thể tìm được hai đỉnh (của lục giác lồi bất kỳ) thỏa mãn điều kiện trên hay không?

*Lời giải.* Xét đường chéo dài nhất của lục giác. Có hai trường hợp.

**1. Trường hợp đường chéo dài nhất chia lục giác thành một tam giác và một ngũ giác.**

Chẳng hạn $A_1A_3$ là đường chéo dài nhất. Nếu giả sử $A_1$ không thỏa mãn tính chất các đường chéo xuất phát từ nó có thể lấy làm ba cạnh của một tam giác, ta chứng minh $A_3$ phải thỏa mãn tính chất đó. Tức là nếu

$$A_1A_5 + A_1A_4 < A_1A_3 \tag{*}$$

thì phải có $A_3A_5 + A_3A_6 > A_1A_3$.

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig05-bai-3-101-th1.svg' | relative_url }}" alt="Lục giác lồi A1A2A3A4A5A6 trường hợp đường chéo dài nhất A1A3"><figcaption>Trường hợp 1: đường chéo dài nhất là $A_1A_3$</figcaption></figure>

Thật vậy. Tứ giác $A_1A_3A_5A_6$ lồi nên các đường chéo của nó phải cắt nhau tại $I$ nằm trong tứ giác. Cũng vậy, các đường chéo của tứ giác $A_1A_3A_4A_5$ phải cắt nhau tại $K$ nằm trong tứ giác đó.

Ta có

$$A_1I + A_1K < A_1A_5 + A_1A_4.$$

Kết hợp với $(*)$ ta có

$$A_1I + A_1K < A_1A_3. \tag{1}$$

Vì $A_1I + IA_3 + A_1K + KA_3 > 2A_1A_3$ nên kết hợp với $(1)$ ta có

$$IA_3 + KA_3 > A_1A_3. \tag{2}$$

Do $A_3A_6 + A_3A_5 > IA_3 + KA_3$ nên kết hợp với $(2)$ ta được

$$A_3A_6 + A_3A_5 > A_1A_3 \quad (\text{đ.p.c.m.}).$$

**2. Trường hợp đường chéo dài nhất chia lục giác thành hai tứ giác.**

Chẳng hạn đường chéo dài nhất là $A_1A_4$. Nếu giả sử

$$A_1A_3 + A_1A_5 < A_1A_4 \tag{**}$$

ta phải chứng minh $A_2A_4 + A_6A_4 > A_1A_4$.

Gọi $M$ và $N$ là giao điểm của các đường chéo của các tứ giác $A_1A_2A_3A_4$ và $A_1A_4A_5A_6$ tương ứng.

Từ $(**)$ suy ra

$$A_1M + A_1N < A_1A_4.$$

Từ đó suy ra

$$MA_4 + NA_4 > A_1A_4,$$

do đó

$$A_2A_4 + A_6A_4 > A_1A_4 \quad (\text{đ.p.c.m.}).$$

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig06-bai-3-101-th2.svg' | relative_url }}" alt="Lục giác lồi A1A2A3A4A5A6 trường hợp đường chéo dài nhất A1A4"><figcaption>Trường hợp 2: đường chéo dài nhất là $A_1A_4$</figcaption></figure>

Nói chung đối với một lục giác lồi thì có thể có nhiều đỉnh thỏa mãn tính chất các đường chéo xuất phát từ đó có thể lấy làm ba cạnh của một tam giác. Tuy nhiên không thể kết luận đối với một lục giác lồi bất kỳ, có thể tìm được hai đỉnh thỏa mãn điều kiện trên. Ví dụ lục giác lồi cho dưới đây chỉ có duy nhất đỉnh $A_4$ thỏa mãn điều kiện nêu ra. Đó là lục giác $A_1A_2A_3A_4A_5A_6$ có $A_2, A_3, A_5, A_6$ lập thành hình vuông có cạnh bằng $2$; $A_1A_2A_6$ là tam giác cân có đường cao $A_1H = 3$; $A_4A_5A_3$ là tam giác cân có đường cao $A_4K = 6$.

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig07-bai-3-101-phan-vi-du.svg' | relative_url }}" alt="Phản ví dụ lục giác lồi chỉ có duy nhất đỉnh A4 thỏa mãn"><figcaption>Phản ví dụ lục giác lồi chỉ có duy nhất đỉnh $A_4$ thỏa mãn</figcaption></figure>

Bạn *Ngô Hữu Liêm* (lớp 11 trường Bùi Thị Xuân, T.P. Hồ Chí Minh) có lời giải tốt.

---

## Bài 4/101

Với điều kiện nào của $a$ thì các phương trình

$$6\sin x = a(7 + \cos 2x) \tag{1}$$
$$3a\sin x - 8 = a(4 + \sin 3x) \tag{2}$$

có nghiệm chung?

*Lời giải.* Trước tiên ta sẽ tìm những giá trị của $a$ để phương trình $(1)$ và $(2)$ có nghiệm.

Đối với phương trình $(1)$ ta có: Do $|6\sin x| \le 6$ và $|7 + \cos 2x| \ge 6$ nên $|a| \le 1$. Vì vậy, điều kiện để $(1)$ có thể có nghiệm là $-1 \le a \le 1$.

Đối với phương trình $(2)$ ta có:

$$3a\sin x - 8 = a(4 + \sin 3x) \iff a(3\sin x - \sin 3x) = 4a + 8 \iff 4a\sin^3 x = 4a + 8 \iff a(\sin^3 x - 1) = 2.$$

Do $-2 \le \sin^3 x - 1 \le 0$, cho nên để phương trình $(2)$ có nghiệm thì ta phải có $a \le -1$.

Vậy, để $(1)$ và $(2)$ cùng có nghiệm thì $a = -1$.

Bây giờ để xem với giá trị đó của $a$, các phương trình đã cho có nghiệm chung hay không, ta cần phải giải hệ hai phương trình $(1)$ và $(2)$ khi $a = -1$:

$$\begin{cases} 6\sin x = -7 - \cos 2x \\ -3\sin x - 8 = -4 - \sin 3x \end{cases} \iff \begin{cases} 2\sin^2 x - 6\sin x - 8 = 0 \\ 4\sin^3 x = -4 \end{cases} \iff \begin{cases} (\sin x + 1)(\sin x - 4) = 0 \\ \sin x = -1. \end{cases}$$

Ta được $x = \dfrac{3\pi}{2} + 2k\pi$ ($k$ nguyên) là nghiệm chung của $(1)$ và $(2)$.

Vậy, điều kiện để hai phương trình đã cho có nghiệm chung là $a = -1$.

*Nhận xét.* Trên đây là cách giải của bạn *Đặng Phước Lợi* (9CT Quốc học, Huế) và một số bạn khác. Các bạn: *Đào Xuân Nghiệp*, *Đỗ Đức Lưu* (9N, Hồng Quang, Hải Hưng); *Nguyễn Văn Tiện* (Yên Phong, Hà Bắc)... có cách giải tương tự và tương đối tốt. — **C.T.**

---

## Bài 5/101

Giả sử $a_1, a_2, \dots, a_n$, $b_1, b_2, \dots, b_n$, $c_1, c_2, \dots, c_n$ là những số dương và

$$\begin{aligned}
a_1 + a_2 + \dots + a_n &= A \\
b_1 + b_2 + \dots + b_n &= B \\
c_1 + c_2 + \dots + c_n &= C.
\end{aligned}$$

Chứng minh rằng

$$\min\{a_1b_1c_1, a_2b_2c_2, \dots, a_nb_nc_n\} \le \frac{ABC}{n^3}.$$

*Lời giải (của nhiều bạn).* Áp dụng bất đẳng thức Cô-si cho $n$ số dương $a_1, a_2, \dots, a_n$ ta được

$$\sqrt[n]{a_1 a_2 \dots a_n} \le \frac{1}{n}(a_1 + a_2 + \dots + a_n),$$

hay

$$a_1 a_2 \dots a_n \le \left(\frac{A}{n}\right)^n.$$

Tương tự

$$b_1 b_2 \dots b_n \le \left(\frac{B}{n}\right)^n, \qquad c_1 c_2 \dots c_n \le \left(\frac{C}{n}\right)^n.$$

Nhân từng vế của ba bất đẳng thức này với nhau và nhóm các số cùng chỉ số lại, ta được

$$(a_1b_1c_1)(a_2b_2c_2)\dots(a_nb_nc_n) \le \left(\frac{ABC}{n^3}\right)^n. \tag{*}$$

Giả sử $m = \min\{a_1b_1c_1, a_2b_2c_2, \dots, a_nb_nc_n\}$. Khi đó $m \le a_ib_ic_i$ với mọi $i = 1, 2, \dots, n$, vì vậy

$$m^n \le (a_1b_1c_1)(a_2b_2c_2)\dots(a_nb_nc_n). \tag{**}$$

Từ $(*)$ và $(**)$ suy ra $m^n \le \left(\dfrac{ABC}{n^3}\right)^n$, hay $m \le \dfrac{ABC}{n^3}$ (đpcm). — **C.T.**

---

## Bài 6/101

Cho đa thức bậc hai $f(x) = ax^2 + bx + c$ thỏa mãn điều kiện:

$$|f(-1)| \le 1, \qquad |f(0)| \le 1, \qquad |f(1)| \le 1.$$

Chứng minh rằng $|f'(x)| = |2ax + b| \le 4$ với mọi $|x| \le 1$.

*Lời giải.* Nhận thấy rằng, trên đoạn $[-1, 1]$ hàm số $|f'(x)| = |2ax + b|$ đạt giá trị lớn nhất tại điểm $x = -1$ hoặc $1$. Vì vậy để chứng tỏ rằng $|f'(x)| \le 4$ với mọi $x \in [-1, 1]$, ta chỉ cần chứng tỏ rằng $|f'(\pm 1)| \le 4$, tức là $|\pm 2a + b| \le 4$.

Từ giả thiết suy ra rằng

$$|a \pm b + c| \le 1 \quad \text{và} \quad |c| \le 1.$$

Ta có

$$2a + b = \frac{3}{2}(a + b + c) + \frac{1}{2}(a - b + c) - 2c,$$

do đó

$$|2a + b| \le \frac{3}{2}|a + b + c| + \frac{1}{2}|a - b + c| + 2|c| \le 4.$$

Tương tự ta có

$$-2a + b = -\frac{1}{2}(a + b + c) - \frac{3}{2}(a - b + c) + 2c,$$

do đó

$$|-2a + b| \le \frac{1}{2}|a + b + c| + \frac{3}{2}|a - b + c| + 2|c| \le 4.$$

— **C.T.**

---

## Bài 7/101

Với $n$ là số tự nhiên và $0 < (n + 1)x < \pi/2$, hãy chứng minh:

$$(1 - \cos^n x)(1 + \cos^n x) < \operatorname{tg} nx \operatorname{tg} x.$$

*Lời giải. Cách 1 (của Ngô Hữu Liêm, lớp 11 Bùi Thị Xuân, Hồ Chí Minh; Nguyễn Văn Tiện, Yên Phong, Hà Bắc và nhiều bạn khác).*

Trước hết ta nhận xét rằng từ $0 < (n+1)x < \pi/2$ suy ra $0 < nx < \pi/2$ và $0 < x < \pi/2$.

Bất đẳng thức cần chứng minh tương đương với

$$1 - \cos^{2n} x < \frac{\sin nx \sin x}{\cos nx \cos x}$$

hay (do $\cos nx \cos x > 0$)

$$\cos(n + 1)x < \cos^{2n+1} x \cos nx. \tag{1}$$

Ta chứng minh bất đẳng thức $(1)$ bằng qui nạp. Với $n = 1$ bất đẳng thức $(1)$ trở thành $\cos 2x < \cos^4 x$ hay $\cos^4 x - 2\cos^2 x + 1 > 0$, nghĩa là $\sin^4 x > 0$. Bất đẳng thức này đúng vì $0 < x < \pi/2$.

Giả sử rằng bất đẳng thức $(1)$ đúng với $n = k - 1$, tức là với $0 < kx < \pi/2$ ta có

$$\cos kx < \cos^{2k-1} x \cos(k - 1)x, \tag{2}$$

ta chứng minh $(1)$ cũng đúng với $n = k$, tức là với $0 < (k + 1)x < \pi/2$ thì

$$\cos(k + 1)x < \cos^{2k+1} x \cos kx.$$

Thật vậy, theo nhận xét ở trên do $0 < (k + 1)x < \pi/2$ nên ta có $0 < x < \pi/2$ và $0 < kx < \pi/2$ nghĩa là có $(2)$. Nhân hai vế của $(2)$ với $\cos x > 0$ ta có:

$$\begin{aligned}
\cos x \cos kx &< \cos^{2k} x \cos(k - 1)x, \\
\cos(k + 1)x + \sin x \sin kx &< \cos^{2k} x (\cos x \cos kx + \sin x \sin kx), \\
\cos^{2k+1} x \cos kx - \cos(k + 1)x &> \sin x \sin kx - \cos^{2k} x \sin x \sin kx \\
&= (1 - \cos^{2k} x)\sin x \sin kx > 0
\end{aligned}$$

do $\sin x > 0$, $\sin kx > 0$ và $\cos^{2k} x < 1$.

Vậy theo nguyên lý qui nạp ta có bất đẳng thức cần chứng minh.

*Cách 2 (của Đặng Ngọc Thủy, 10CT ĐHSP Vinh; Xuân Dũng, Sơn La).*

Bất đẳng thức cần chứng minh tương đương với

$$\operatorname{tg} nx \operatorname{tg} x + \cos^{2n} x > 1.$$

Ký hiệu $f(n) = \operatorname{tg} nx \operatorname{tg} x + \cos^{2n} x$. Ta chứng minh $f(k + 1) > f(k)$ với $k = 0, 1, \dots, n - 1$:

$$\begin{aligned}
\operatorname{tg} kx \operatorname{tg} x + \cos^{2k} x &< \operatorname{tg}(k + 1)x \operatorname{tg} x + \cos^{2k+2} x \\
\iff \cos^{2k} x - \cos^{2k+2} x &< \operatorname{tg} x [\operatorname{tg}(k + 1)x - \operatorname{tg} kx] \\
\iff \cos^{2k} x \sin^2 x &< \operatorname{tg} x \frac{\sin x}{\cos(k + 1)x \cos kx} \\
\iff \cos^{2k} x &< \frac{1}{\cos x \cos(k + 1)x \cos kx}.
\end{aligned}$$

Do giả thiết $0 < (n + 1)x < \pi/2$ nên các hàm số lượng giác ở vế phải đều có giá trị dương và nhỏ hơn $1$, vậy bất đẳng thức là đúng.

Thay $k = 0, 1, \dots, n - 1$ ta có

$$f(n) > f(n - 1) > \dots > f(0).$$

Nhưng $f(0) = 1$, vậy $f(n) > 1$ (đ.p.c.m.).

Bạn *Xuân Dũng* có nhận xét đúng rằng có thể mở rộng góc $x$ thành $0 < nx < \pi/2$. Đồng thời bất đẳng thức cần chứng minh có thể làm già hơn là

$$(1 - \cos^n x)(1 + \cos^n x) < \operatorname{tg} nx \sin x.$$

Chứng minh bất đẳng thức này tương tự cách giải 2 ở trên, chỉ cần thay $\operatorname{tg} x$ bằng $\sin x$. — **T.T.**

---

## Bài 8/101

Chứng minh rằng hai số $1978^n$ và $1978^n + 2^n$ có số chữ số bằng nhau với mọi số tự nhiên $n$.

*Lời giải (của Nguyễn Kim Giang, 8CT ĐH Tổng hợp Hà Nội).*

Giả sử số chữ số của $1978^n$ là $k$, khi đó $10^{k-1} < 1978^n < 10^k$. Nếu giả sử số chữ số của $1978^n + 2^n$ lớn hơn $k$ thì phải có:

$$1978^n + 2^n \ge 10^k. \tag{*}$$

Ta có $1978^n = 2^n \cdot 989^n$; $1978^n + 2^n = 2^n(989^n + 1)$; $10^k = 2^k 5^k$; nên từ các bất đẳng thức trên ta suy ra

$$989^n + 1 \ge 2^{k-n} 5^k > 989^n.$$

Vì $10^k > 1978^n > 1000^n = 10^{3n}$, nên $k > 3n$. Vì vậy $2^{k-n}5^k$ nguyên, suy ra

$$2^{k-n} 5^k = 989^n + 1.$$

Cũng do $k > 3n$ nên $2^{k-n} \vdots 2^2$, vậy $2^{k-n}5^k \vdots 4$. Trong khi đó $989^n + 1 = (4 \cdot 247 + 1)^n + 1 = 4p + 2$ không chia hết cho $4$.

Vậy đẳng thức $(*)$ không thể xảy ra, tức là số chữ số của $1978^n + 2^n$ cũng phải bằng $k$.

*Nhận xét:* Một vài bạn mắc sai lầm khi giả sử số chữ số của $1978^n + 2^n$ lớn hơn $k$ lại suy ra ngay $1978^n + 2^n > 10^k$. Nếu có *bất đẳng thức chặt* đó thì những suy luận tiếp theo rất dễ dàng. Tiếc thay, việc chứng minh dấu đẳng thức không xảy ra lại là việc rất khó.

---

## Bài 9/101

Tìm tất cả các số $x, y, z$ để đẳng thức

$$\sqrt{\underbrace{\overline{xx\dots x}}_{2n\text{ chữ số}} - \underbrace{\overline{yy\dots y}}_{n\text{ chữ số}}} = \underbrace{\overline{zz\dots z}}_{n\text{ chữ số}} \tag{1}$$

là đúng với mọi $n$ tự nhiên.

*Lời giải (của bạn Nguyễn Anh Minh lớp 9 chuyên toán ĐHSP Vinh và nhiều bạn khác).*

Ta để ý rằng $x = y = z = 0$ là một nghiệm tầm thường của $(1)$; còn với $x \neq 0$ và $y = 0$ thì như bài 9/83 đã cho thấy $\overline{xx\dots x}$ không chính phương. Vì thế ta có thể xem như $x, y, z$ nguyên và nhận một trong các giá trị từ $1$ đến $9$.

Từ $(1)$ ta có

$$x \cdot \underbrace{\overline{11\dots 1}}_{2n\text{ chữ số}} - y \cdot \underbrace{\overline{11\dots 1}}_{n\text{ chữ số}} = (\underbrace{\overline{zz\dots z}}_{n\text{ chữ số}})^2. \tag{2}$$

Vì $10^{k-1} + 10^{k-2} + \dots + 10 + 1 = \dfrac{10^k - 1}{10 - 1} = \dfrac{10^k - 1}{9}$ (tổng các số hạng của một cấp số nhân có số hạng đầu tiên là $1$ và công bội là $10$) nên $(2)$ có thể viết thành:

$$x \frac{10^{2n} - 1}{9} - y \frac{10^n - 1}{9} = z^2 \frac{(10^n - 1)^2}{9^2},$$

hay $9x(10^n + 1) - 9y = z^2(10^n - 1)$,

$$10^n (9x - z^2) = 9y - 9x - z^2. \tag{3}$$

Do giả thiết, $(3)$ đúng với mọi $n$ tự nhiên cho nên với $a, b$ là hai số tự nhiên, $a \neq b$ ta có:

$$\begin{aligned}
10^a (9x - z^2) &= 9y - 9x - z^2, \\
10^b (9x - z^2) &= 9y - 9x - z^2.
\end{aligned}$$

Trừ $2$ đẳng thức vế với vế:

$$(10^a - 10^b)(9x - z^2) = 0.$$

Do $a \neq b$ nên $10^a - 10^b \neq 0$, ta có:

$$9x - z^2 = 0 \tag{4}$$

thay $(4)$ vào $(3)$ ta có

$$9y - 9x - z^2 = 0. \tag{5}$$

$(4)$ cho thấy $x$ là số chính phương, đặt $x = k^2$, từ $(4)$ và $(5)$ suy ra $y = 2k^2$, $z = 3k$, với $k$ nguyên dương. Vì $x, y, z$ nhận các giá trị từ $1$ đến $9$ nên $k$ chỉ có thể là $1$ hay $2$.

- Với $k = 1$ ta có $x = 1, y = 2, z = 3$.
- Với $k = 2$ ta có $x = 4, y = 8, z = 6$.

Với mỗi cặp nghiệm trên thì đẳng thức $(3)$ được thỏa mãn với mọi $n$, nên đẳng thức $(1)$ đúng với mọi $n$ tự nhiên. — **T.T.**

---

## Bài 10/101

Cho các số dương $x_1, x_2, \dots, x_n$ nằm ngoài khoảng $(a, b)$ và $y_1, y_2, \dots, y_n$ nằm trong khoảng $(a, b)$ sao cho

$$x_1 + x_2 + \dots + x_n = y_1 + y_2 + \dots + y_n.$$

Chứng minh rằng:

$$x_1 x_2 \dots x_n < y_1 y_2 \dots y_n. \tag{1}$$

*Lời giải.* Bằng cách đánh số lại các số nếu cần ta có thể giả sử

$$x_1, x_2, \dots, x_k < y_1 \le y_2 \le \dots \le y_n < x_{k+1}, x_{k+2}, \dots, x_n.$$

Đặt

$$\begin{aligned}
m_i &= y_i - x_i \quad \text{với } i = 1, 2, \dots, k; \\
m_j &= x_j - y_j \quad \text{với } j = k + 1, \dots, n.
\end{aligned}$$

Từ giả thiết $\displaystyle\sum_{i=1}^n x_i = \sum_{i=1}^n y_i$, suy ra $\displaystyle\sum_{i=1}^k m_i = \sum_{j=k+1}^n m_j$.

Với cách đặt như trên, bất đẳng thức $(1)$ cần chứng minh trở thành

$$(y_1 - m_1)\dots(y_k - m_k)(y_{k+1} + m_{k+1})\dots(y_n + m_n) < y_1 y_2 \dots y_n$$

$$\iff \left(1 - \frac{m_1}{y_1}\right)\dots\left(1 - \frac{m_k}{y_k}\right)\left(1 + \frac{m_{k+1}}{y_{k+1}}\right)\dots\left(1 + \frac{m_n}{y_n}\right) < 1. \tag{2}$$

Ta chứng minh bất đẳng thức $(2)$. Áp dụng bất đẳng thức Cô-si cho $n$ số dương ta có

$$\begin{aligned}
\left(1 - \frac{m_1}{y_1}\right)\dots\left(1 - \frac{m_k}{y_k}\right)\left(1 + \frac{m_{k+1}}{y_{k+1}}\right)\dots\left(1 + \frac{m_n}{y_n}\right) &< \left[\frac{1}{n}\left(n - \sum_{i=1}^k \frac{m_i}{y_i} + \sum_{j=k+1}^n \frac{m_j}{y_j}\right)\right]^n \\
&\le \left[\frac{1}{n}\left(n - \sum_{i=1}^k \frac{m_i}{y_k} + \sum_{j=k+1}^n \frac{m_j}{y_k}\right)\right]^n = 1
\end{aligned}$$

$$\left(\text{vì } \sum_{i=1}^k m_i = \sum_{j=k+1}^n m_j\right).$$

Vậy $(2)$ được chứng minh và tức là $(1)$ được chứng minh.

*Chú ý:* Khi áp dụng bất đẳng thức Cô-si cho các số dương, ta thấy trong các số dương này có số lớn hơn $1$ và có số nhỏ hơn $1$, vì vậy dấu đẳng thức không xảy ra.

Các bạn: *Ngô Hữu Liêm* (lớp 11 trường Bùi Thị Xuân, Hồ Chí Minh), *Nguyễn Quang Chi* (lớp 8A trường Yên Thọ, Quảng Ninh) và *Xuân Dũng* (Sơn La) đã giải bài toán bằng phương pháp qui nạp. Cách giải đó muốn thật chặt chẽ thì lời giải hơi phức tạp và dài hơn lời giải trên đây. — **T.T.**
