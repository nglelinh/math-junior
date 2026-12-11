---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/134 – Bài 10/134)"
slug: "04-giai-bai-ky-truoc-134"
section: "Giải bài kỳ trước"
author: "Nhiều bạn đọc"
issue: 137
month: "5–6"
year: 1984
magazine_pages: "7–12"
pages: "7–12"
lang: vi
permalink: /thtt/137/04-giai-bai-ky-truoc-134/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/134

**Đề bài.** Tìm số tự nhiên $k$ nhỏ nhất sao cho $A = k \cdot 19^{1983} + 84^{1983}$ chia hết cho $13390$.

**Lời giải** *(của Lâm Đạt – lớp 10B, PTTH, thị xã Thủ Dầu Một, Sông Bé).*

Ta sẽ giải bài toán dạng tổng quát hơn: Tìm số tự nhiên $k$ nhỏ nhất sao cho $A = k \cdot 19^{2n+1} + 84^{2n+1}$ chia hết cho $13390$. (Muốn trở về bài toán của ta, chỉ việc lấy $n = 991$).

Trước tiên ta thấy: $13390 = 103 \times 13 \times 10$ và $103, 13, 10$ nguyên tố cùng nhau. Vậy $A$ phải chia hết cho $3$ số đó.

Do:

$$\begin{aligned}
4^{2n+1} &\equiv 4 \pmod{10} \implies 84^{2n+1} \equiv 4 \pmod{10}, \\
9^{2n+1} &\equiv 9 \pmod{10} \implies 19^{2n+1} \equiv 9 \pmod{10}.
\end{aligned}$$

Vậy muốn $A \;\vdots\; 10$ phải có

$$k \equiv 4 \pmod{10}. \tag{1}$$

Mặt khác

$$A = k \cdot 19^{2n+1} + (103 - 19)^{2n+1} = (k - 1)19^{2n+1} + 103 N \qquad (N \text{ nguyên dương}).$$

$$A \;\vdots\; 103 \implies k - 1 \equiv 0 \pmod{103}$$

hay

$$k = 103m + 1. \tag{2}$$

Từ $(1)$ và $(2)$ có $m = 10m' + 1 \implies k = 1030m' + 104$.

Tiếp theo,

$$A = (1030m' + 104)19^{2n+1} + (5 \cdot 13 + 19)^{2n+1} = (1030m' + 105)19^{2n+1} + 13M \quad (M \text{ nguyên dương}).$$

$$A \;\vdots\; 13 \implies 1030m' + 105 \equiv 0 \pmod{13}.$$

Vì $105 \equiv 1 \pmod{13}$ nên $1030m' \equiv 12 \pmod{13}$. Lại có $1030 \equiv 3 \pmod{13} \implies m' \equiv 4 \pmod{13}$, hay $m' = 13L + 4 \implies k = 1030(13L + 4) + 104 = 1030 \cdot 13L + 4224$.

$k$ nhỏ nhất khi $L = 0$. Vậy số $k$ cần tìm là $k = 4224$.

*N.Đ.T.*

---

## Bài 2/134

**Đề bài.** Cho hai đa thức với hệ số nguyên $f_1(x), f_2(x)$, thỏa mãn điều kiện: Đa thức $f(x) = f_1(x^3) + x f_2(x^3)$ chia hết cho $x^2 + x + 1$. Chứng minh rằng:

$$\operatorname{USCLN}\bigl(f_1(1984),\, f_2(1984)\bigr) \ge 1983.$$

**Lời giải** *(của nhiều bạn).*

$$f(x) = \bigl[f_1(x^3) - f_1(1)\bigr] + x\bigl[f_2(x^3) - f_2(1)\bigr] + x f_2(1) + f_1(1).$$

Dễ thấy

$$\bigl[f_1(x^3) - f_1(1)\bigr] \;\vdots\; (x^2 + x + 1), \qquad \bigl[f_2(x^3) - f_2(1)\bigr] \;\vdots\; (x^2 + x + 1).$$

Vậy theo giả thiết thì suy ra

$$\bigl[x f_2(1) + f_1(1)\bigr] \;\vdots\; (x^2 + x + 1).$$

Suy ra $f_2(1) = f_1(1) = 0$.

Hay $f_2(x)$ và $f_1(x)$ chia hết cho $x - 1$. Từ đó suy ra

$$\operatorname{USCLN}\bigl(f_1(1984),\, f_2(1984)\bigr) = k \cdot 1983 \qquad (k \text{ tự nhiên}).$$

Đẳng thức ($k = 1$) xảy ra khi $f_1(x) = f_2(x) = x - 1$.

*Nhận xét:* Hầu hết các bài giải không chỉ ra được trường hợp đẳng thức xảy ra.

*N.D.M.*

---

## Bài 3/134

**Đề bài.** Tìm phần nguyên của số

$$A = \bigl(\sqrt{n} + \sqrt{n+1}\bigr)^2 + \bigl(\sqrt{n+1} + \sqrt{n+2}\bigr)^2 + \bigl(\sqrt{n+2} + \sqrt{n}\bigr)^2.$$

**Lời giải.** Ta chứng minh

$$12n + 11 < A < 12n + 12 \quad (\text{với } n \ge 3).$$

1) Chứng minh $A < 12n + 12$:

$$\begin{aligned}
A < 12n + 12 &\iff 6n + 6 + 2\left(\sqrt{n(n+1)} + \sqrt{(n+1)(n+2)} + \sqrt{(n+2)n}\right) < 12n + 12 \\
&\iff B = \sqrt{n(n+1)} + \sqrt{(n+1)(n+2)} + \sqrt{(n+2)n} < 3n + 3.
\end{aligned}$$

Ta có:

$$\begin{cases}
\sqrt{n(n+1)} + \sqrt{(n+1)(n+2)} < 2(n+1) & (1) \\
\sqrt{(n+2)n} < n + 1 & (2)
\end{cases}$$

Thật vậy:

- $(1) \iff \sqrt{n} + \sqrt{n+2} < 2\sqrt{n+1} \iff 2n + 2 + 2\sqrt{n(n+2)} < 4(n+1) \iff \sqrt{n(n+2)} < n + 1$ (đúng).
- $(2) \iff n^2 + 2n < (n+1)^2$ (đúng).

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

2) Chứng minh $12n + 11 < A$:

$$\begin{aligned}
12n + 11 < A &\iff 6n + 6 + 2B > 12n + 11 \\
&\iff \sqrt{n(n+1)} + \sqrt{(n+1)(n+2)} + \sqrt{(n+2)n} > 3n + \frac{5}{2} \\
&\iff \sqrt{1 + \frac{1}{n}} + \sqrt{1 + \frac{3}{n} + \frac{2}{n^2}} + \sqrt{1 + \frac{2}{n}} > 3 + \frac{5}{2n}. \tag{3}
\end{aligned}$$

Ta có:

$$\sqrt{1 + \frac{1}{n}} > 1 + \frac{5}{12n} \iff 1 + \frac{1}{n} > 1 + \frac{5}{6n} + \frac{25}{144n^2} \iff n > \frac{25}{24}.$$

$$\sqrt{1 + \frac{3}{n} + \frac{2}{n^2}} > 1 + \frac{15}{12n} \iff 1 + \frac{3}{n} + \frac{2}{n^2} > 1 + \frac{5}{2n} + \frac{25}{16n^2}$$

đúng với mọi $n \ge 1$.

$$\sqrt{1 + \frac{2}{n}} > 1 + \frac{10}{12n} \iff 1 + \frac{2}{n} > 1 + \frac{10}{6n} + \frac{25}{36n^2} \iff n > \frac{25}{12}.$$

Vậy khi $n \ge 3$ thì vế trái của $(3)$ sẽ lớn hơn:

$$\left(1 + \frac{5}{12n}\right) + \left(1 + \frac{15}{12n}\right) + \left(1 + \frac{10}{12n}\right) = 3 + \frac{5}{2n}.$$

Vậy $(3)$ đúng. Suy ra $[A] = 12n + 11$ khi $n \ge 3$.

Trường hợp $n = 1, 2$ tính trực tiếp *(ta được với $n = 1$: $[A] = 23$, với $n = 2$: $[A] = 35$, đều khớp với $12n + 11$)*.

*N.D.M.*

---

## Bài 4/134

**Đề bài cũ (đã in ở số 134).** Bề mặt của khối lập phương Ru-bích được chia thành 54 ô vuông bằng nhau. Người ta dùng 54 số tự nhiên đầu tiên đánh số 54 ô vuông đó. Chứng minh rằng bất kỳ cách đánh số nào thỏa mãn điều kiện: hai số tự nhiên liền nhau được đánh số vào hai ô kề nhau (hai ô có cạnh chung), bao giờ cũng tìm thấy hai ô vuông kề nhau mà hiệu của hai số trong đó $> 12$. Hãy chỉ ra một cách đánh số sao cho hiệu hai số ở hai ô vuông kề nhau bao giờ cũng $\le 12$.

*LTS. Tất cả các bạn giải bài này đều không giải trọn vẹn. Tuy nhiên, do sơ suất tòa soạn đã đăng không chính xác đề ra của tác giả. Tòa soạn chân thành xin lỗi tác giả và bạn đọc. Dưới đây Tòa soạn xin đăng lại đề ra và lời giải của tác giả.*

**Đề bài (đính chính).** Bề mặt của khối lập phương Ru-bích được chia thành 54 ô vuông bằng nhau. Người ta dùng 54 số tự nhiên đầu tiên đánh số 54 ô vuông đó, theo nguyên tắc: hai số tự nhiên liền nhau được đánh số vào hai ô kề nhau (hai ô có cạnh chung).

Chứng minh rằng bất kỳ cách đánh số nào bao giờ cũng tìm thấy hai ô vuông kề nhau mà hiệu của hai số trong đó $\ge 13$.

Hãy chỉ ra một cách đánh số sao cho hiệu hai số ở hai ô vuông kề nhau bao giờ cũng $\le 13$.

**Lời giải.** Xác định đáy của lập phương, chia mặt xung quanh của lập phương thành ba lớp, mỗi lớp $12$ ô vuông. Xét lớp giữa và chọn ba ô cách đều nhau trên đó. Giả sử ba số $a, b, c$ với $a < b < c$ là ba số ghi trên ba ô vuông này. (Dưới đây ta gọi tên các ô bằng chính các số ghi trên đó). Ta xét $5$ ô gồm: ô $a$, ô $c$ và ba ô nằm giữa $a$ và $c$. Hiển nhiên trong $5$ ô đó có thể chọn được hai ô kề nhau $m, n$ sao cho $m < b < n$ ($m$ có thể trùng với $a$, $n$ có thể trùng với $c$). Vì các ô liên tiếp từ $m$ đến $n$ phải qua $b$ nên dễ thấy $n - m \ge 11$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-04-bai4-h1.svg' | relative_url }}" alt="Hình vẽ Bài 4/134: Lớp giữa 12 ô vuông của khối lập phương Ru-bích với các ô a, b, c, m, n">
  <figcaption>Lớp giữa của khối lập phương Ru-bích với các ô $a, b, c$ và hai ô kề nhau $m, n$</figcaption>
</figure>

Nếu $n - m \ge 13$ thì bài toán được chứng minh.

Nếu $n - m < 13$ thì rõ ràng các ô liên tiếp đi từ $m$ đến $n$ hoặc chỉ là các ô thuộc lớp giữa, hoặc thuộc lớp giữa và một trong hai lớp trên hoặc dưới. Ta giả sử các ô này không thuộc lớp trên. Khi đó các số ở lớp trên nằm ngoài đoạn $[m, n]$.

Xét hai ô $m_1, n_1$ ở lớp trên tương ứng kề với $m, n$:

- Nếu $n_1 < m$ thì $n_1 \le m - 2$, khi đó $n - n_1 \ge n - m + 2 \ge 13$; $n$ và $n_1$ là hai ô cần tìm.
- Nếu $m_1 > n$ thì $m_1 \ge n + 2$, khi đó $m_1 - m \ge n - m + 2 \ge 13$; $m$ và $m_1$ là hai ô cần tìm.
- Nếu $n_1 > n,\; m_1 < m$ thì $m_1$ và $n_1$ là hai ô cần tìm.

Cách đánh số thỏa mãn đề bài (hiệu hai ô kề nhau luôn $\le 13$) như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-04-bai4-h2.svg' | relative_url }}" alt="Hình vẽ Bài 4/134: Cách đánh số 54 ô vuông trên khai triển khối lập phương Ru-bích">
  <figcaption>Khai triển 54 ô vuông của khối lập phương Ru-bích với hiệu hai ô kề nhau không vượt quá 13</figcaption>
</figure>

> **Thông báo (tr. 9):** Bắt đầu từ số 4 năm 1984 trở đi giá mỗi số báo THVTT là 2 đồng.

---

## Bài 5/134

**Đề bài.** Tìm tất cả các nghiệm hữu tỷ của phương trình:

$$y^2 = 3x^2 + 2x - 5.$$

**Lời giải** *(của Đỗ Quang Đại – 12 CT ĐHSP Hà Nội).*

Phương trình đã cho tương đương với

$$y^2 = (x - 1)(3x + 5).$$

Đặt $y = k(x - 1)$. Vì $x, y$ hữu tỷ nên $k$ hữu tỷ (khi $x \ne 1$). Ta có:

$$k^2(x - 1)^2 = (x - 1)(3x + 5).$$

- Phương trình có nghiệm hữu tỷ $x = 1,\; y = 0$.
- Nếu $x - 1 \ne 0$ ta có

$$k^2(x - 1) = 3x + 5 \iff (k^2 - 3)x = k^2 + 5 \iff x = \frac{k^2 + 5}{k^2 - 3}.$$

Vậy tất cả các nghiệm hữu tỷ của phương trình là:

$$x = 1,\; y = 0; \qquad \text{và} \qquad x = \frac{k^2 + 5}{k^2 - 3},\; y = \frac{8k}{k^2 - 3}$$

với $k$ là số hữu tỷ bất kỳ *(vì $k \in \mathbb{Q}$ nên $k^2 \ne 3$ luôn thỏa mãn)*.

*Đ.B.K.*

---

## Bài 6/134

**Đề bài.** Cho số liệt $\{x_n\}$ thỏa mãn điều kiện

$$x_{n+2} = \frac{x_n \cdot x_{n+1}}{2x_n - x_{n+1}} \qquad (n = 1, 2, 3, \dots).$$

Hãy tìm điều kiện cần và đủ đối với $x_1$ và $x_2$ để trong số liệt có vô số số nguyên.

**Lời giải.** Đặt $r_n = \dfrac{1}{x_n}$; từ điều kiện của đầu bài ta suy ra

$$r_{n+2} = 2r_{n+1} - r_n \qquad \text{với mọi } n = 1, 2, 3, \dots$$

Vậy $\{r_n\}$ là cấp số cộng.

Nếu có vô số số $n$ sao cho $x_n$ nguyên, khác không, thì cũng với các số $n$ đó ta có

$$-1 \le r_n \le 1.$$

Khi đó cấp số cộng vô hạn $r_n$ phải có công sai bằng $0$, tức là $x_1 = x_2$ là số nguyên khác $0$.

Đảo lại nếu $x_1 = x_2$ là số nguyên khác $0$ thì $x_n = x_1$ nguyên với mọi $n$.

Vậy điều kiện cần và đủ phải tìm là: $x_1 = x_2$ là số nguyên khác $0$.

*Đ.B.K.*

---

## Bài 7/134

**Đề bài.** Tìm tất cả các giá trị $m$ sao cho

$$\left|mx^3 + (1 - m)x\right| \le 1 \qquad \text{khi } |x| \le 1.$$

**Lời giải** *(của Trang Lâm Bằng và Võ Thanh Hùng – 11 chuyên toán, Lê Hồng Phong, Hồ Chí Minh).*

Đặt $f(x) = mx^3 + (1 - m)x$. Ta thấy $f(x)$ là hàm lẻ, nên chỉ cần xét $x$ trong khoảng $0 \le x \le 1$. Nhưng khi $x = 0$ hoặc $x = 1$ thì thấy ngay $|f(x)| \le 1$, nên chỉ còn phải xét $x \in (0, 1)$.

Ta có:

$$\begin{aligned}
|f(x)| \le 1 &\iff -1 \le mx^3 + (1 - m)x \le 1 \\
&\iff -(x + 1) \le m(x^3 - x) \le -(x - 1) \\
&\iff -\frac{x + 1}{x^3 - x} \ge m \ge -\frac{x - 1}{x^3 - x} \qquad (\text{do } x^3 - x < 0) \\
&\iff -\frac{1}{x(x - 1)} \ge m \ge -\frac{1}{x(x + 1)}. \tag{1}
\end{aligned}$$

Bằng đạo hàm, tính cực đại và cực tiểu, ta có:

$$x(x - 1) \ge -\frac{1}{4} \iff -\frac{1}{x(x - 1)} \ge 4,$$

$$x(x + 1) < 2 \iff -\frac{1}{x(x + 1)} < -\frac{1}{2}.$$

Vậy với mọi $m$ trong đoạn $-\dfrac{1}{2} \le m \le 4$ thì với mọi $x \in (0, 1)$ ta đều có $(1)$, và do đó sẽ có $|f(x)| \le 1$.

Phương trình $x(x + 1) = 2 - \alpha$ luôn có nghiệm thực thuộc $(0, 1)$ với $\alpha > 0$ và nhỏ tùy ý, suy ra với $m < -1/2$ thì $(1)$ không thỏa mãn. Tương tự tại $x = 1/2$ ta cần $m \le 4$.

Tóm lại, các giá trị $m$ cần tìm là

$$-\frac{1}{2} \le m \le 4.$$

*Nhận xét:* Nhiều bạn đã gửi lời giải bài này, song không ít lời giải còn sai sót.

*P.H.*

---

## Bài 8/134

**Đề bài.** Hãy tính tổng

$$S = \sum_{i=0}^{n} \frac{4^i}{1 + \cos 2^i}.$$

**Lời giải.** Trước hết ta chứng minh đẳng thức sau:

$$\sum_{i=0}^{n} 2^i \operatorname{tg} 2^i x = \operatorname{cotg} x - 2^{n+1} \operatorname{cotg} 2^{n+1} x \tag{1}$$

với $x \ne \dfrac{2k\pi}{2^{n+1}},\; k$ nguyên. Thật vậy, từ công thức $\operatorname{tg} 2y = \dfrac{2\operatorname{tg} y}{1 - \operatorname{tg}^2 y}$, ta có $\operatorname{tg} y = \operatorname{cotg} y - 2\operatorname{cotg} 2y$.

Do vậy đặt $y = 2^i x$ ta có:

$$\sum_{i=0}^{n} 2^i \operatorname{tg} 2^i x = \sum_{i=0}^{n} \left(2^i \operatorname{cotg} 2^i x - 2^{i+1} \operatorname{cotg} 2^{i+1} x\right) = \operatorname{cotg} x - 2^{n+1} \operatorname{cotg} 2^{n+1} x.$$

$(1)$ đã được chứng minh.

Từ $(1)$ lấy đạo hàm hai vế theo $x$, ta được:

$$\sum_{i=0}^{n} \frac{4^i}{\cos^2 2^i x} = -\frac{1}{\sin^2 x} + \frac{4^{n+1}}{\sin^2 2^{n+1} x}.$$

Áp dụng công thức $\cos 2x = 2\cos^2 x - 1$, ta đi đến:

$$\sum_{i=0}^{n} \frac{4^i}{1 + \cos 2^{i+1} x} = \frac{1}{2}\left(-\frac{1}{\sin^2 x} + \frac{4^{n+1}}{\sin^2 2^{n+1} x}\right). \tag{2}$$

Cuối cùng, lấy $x = 1/2$ (độ đo radian) trong miền xác định của $(2)$ ta có:

$$S = \sum_{i=0}^{n} \frac{4^i}{1 + \cos 2^i} = \frac{1}{2}\left[\frac{4^{n+1}}{\sin^2(2^n)} - \frac{1}{\sin^2(1/2)}\right]$$

hay dạng khác là

$$S = \frac{1}{2}\left(4^{n+1} - 1\right) + 2 \cdot 4^n \operatorname{cotg}^2(2^n) - \frac{1}{2}\operatorname{cotg}^2(1/2).$$

*Nhận xét:* Các bạn giải tương đối tốt bài này gồm Nguyễn Đình Kim (Phú Nhuận, TP. HCM), Nguyễn Phú Quý (Phan Chu Trinh, Đà Nẵng), Vũ Quý Dương (ĐHTH Hà Nội), Trần Duy Hinh (Trưng Vương, Quy Nhơn).

*T.V.T.*

---

## Bài 9/134

**Đề bài.** Cho góc $xOy$ cố định. $A$ chạy trên $Ox$, $B$ chạy trên $Oy$ sao cho

$$\frac{a}{OA} + \frac{b}{OB} = k,$$

trong đó $a, b$ là các độ dài cho trước, $k$ là một số cho trước. Tìm vị trí của $A$ và $B$ để tam giác $AOB$ có chu vi nhỏ nhất.

**Lời giải** *(của Đặng Vũ Sơn – lớp 10 CT, Đại học Tổng hợp Hà Nội).*

Trước tiên ta chứng minh cát tuyến $AB$ thỏa mãn

$$\frac{a}{OA} + \frac{b}{OB} = k$$

sẽ luôn đi qua một điểm cố định $M$. Thật vậy, đặt $a/k = a_0,\; b/k = b_0$ ta có:

$$\frac{a_0}{OA} + \frac{b_0}{OB} = 1. \tag{1}$$

Lấy trên $Ox$ điểm $A_0$ sao cho $OA_0 = a_0$. Qua $A_0$ kẻ đường song song với $Oy$, đường này cắt $AB$ tại $M$. Qua $M$ kẻ đường song song với $Ox$, cắt $Oy$ tại $B_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-04-bai9-h1.svg' | relative_url }}" alt="Hình 1 Bài 9/134: Cát tuyến AB đi qua điểm cố định M">
  <figcaption>Xác định điểm cố định $M$ trên cát tuyến $AB$</figcaption>
</figure>

Ta có: $\dfrac{OA_0}{OA} = \dfrac{BM}{BA}$ và $\dfrac{OB_0}{OB} = \dfrac{AM}{AB} \implies \dfrac{OA_0}{OA} + \dfrac{OB_0}{OB} = 1$. Nhưng đã có $OA_0 = a_0$ và $(1) \implies OB_0 = b_0$, tức $M$ là điểm cố định trên $AB$.

Bài toán trở thành xác định cát tuyến $AB$ qua $M$ cố định sao cho chu vi $\triangle OAB$ nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-04-bai9-h2.svg' | relative_url }}" alt="Hình 2 Bài 9/134: Đường tròn (c) tiếp xúc với Ox, Oy và tiếp tuyến AB qua M">
  <figcaption>Tiếp tuyến $AB$ tại $M$ của đường tròn $(c)$ cho chu vi $\triangle OAB$ nhỏ nhất</figcaption>
</figure>

Qua $M$ vẽ đường tròn $(c)$ tâm $C$ tiếp xúc với $Ox$ tại $P$ và $Oy$ tại $Q$ (sao cho đoạn $OM$ nằm ngoài đường tròn $(c)$). Kẻ $A_1B_1$ bất kỳ qua $M$ và là cát tuyến của vòng tròn $(c)$. Kẻ $A_2B_2 \parallel A_1B_1$ và tiếp xúc với $(c)$ (về phía $O$). Ta thấy ngay chu vi của $\triangle OA_2B_2$ nhỏ hơn chu vi $\triangle OA_1B_1$ và bằng $OP + OQ$ hay $2OP$. Mặt khác $AB$ qua $M$ tiếp xúc với $(c)$ nên $\triangle OAB$ có chu vi bằng chu vi của $\triangle OA_2B_2$ bằng $2OP$. Vậy $A, B$ chính là hai điểm cần tìm.

Để xác định $A$ và $B$ ta làm như sau: Xác định điểm $M$ cố định bằng cặp điểm $A_0, B_0$. Vẽ vòng tròn $(c')$ tâm $C'$ tiếp xúc với $Ox, Oy$ sao cho đoạn $OM$ nằm ngoài $(c')$, $OM$ kéo dài cắt $(c')$ tại $M'$ (gần $O$ hơn). Qua $M$ kẻ đường song song với $M'C'$, cắt $OC'$ tại $C$. Dễ dàng chứng minh vòng tròn tâm $C$ bán kính $CM$ tiếp xúc với $Ox$ và $Oy$.

Qua $M$ vẽ tiếp tuyến của vòng tròn tâm $C$ này. Giao điểm của tiếp tuyến với $Ox$ và $Oy$ cho ta các điểm $A, B$ cần tìm.

*N.Đ.T.*

---

## Bài 10/134

**Đề bài.** Chứng minh rằng nếu một tứ giác ngoại tiếp có cạnh $a, b, c, d$ và diện tích $S = \sqrt{abcd}$ thì tứ giác đó là tứ giác nội tiếp.

**Lời giải.** Ta có $BD^2 = a^2 + b^2 - 2ab\cos A = c^2 + d^2 - 2cd\cos C$. Từ đó có:

$$\begin{aligned}
a^2 + b^2 - 2ab\left(1 - 2\sin^2\frac{A}{2}\right) &= c^2 + d^2 - 2cd\left(1 - 2\sin^2\frac{C}{2}\right) \\
\iff (a - b)^2 + 4ab\sin^2\frac{A}{2} &= (c - d)^2 + 4cd\sin^2\frac{C}{2} \\
\iff (a - b + c - d)(a - b - c + d) &= -4ab\sin^2\frac{A}{2} + 4cd\sin^2\frac{C}{2}.
\end{aligned}$$

Vì tứ giác là ngoại tiếp nên có $a + c = b + d$. Từ đó ta có:

$$\sqrt{cd}\sin\frac{C}{2} = \sqrt{ab}\sin\frac{A}{2}. \tag{1}$$

Mặt khác có $\sqrt{abcd} = S_{ABCD} = S_{ABD} + S_{BDC} = \dfrac{1}{2}ab\sin A + \dfrac{1}{2}cd\sin C$.

Chia hai vế đẳng thức này cho $ab$ ta có:

$$2\frac{\sqrt{cd}}{\sqrt{ab}} = \sin A + \frac{cd}{ab}\sin C.$$

Sử dụng $(1)$ ta đi đến:

$$\begin{aligned}
2\frac{\sin(A/2)}{\sin(C/2)} &= \sin A + \frac{\sin^2(A/2)}{\sin^2(C/2)}\sin C \\
\iff \frac{2}{\sin(C/2)} &= 2\cos\frac{A}{2} + 2\sin\frac{A}{2}\cdot\frac{\cos(C/2)}{\sin(C/2)} \\
\iff 1 &= \sin\frac{C}{2}\cos\frac{A}{2} + \sin\frac{A}{2}\cos\frac{C}{2} = \sin\frac{A+C}{2}.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-04-bai10.svg' | relative_url }}" alt="Hình vẽ Bài 10/134: Tứ giác ngoại tiếp ABCD với các cạnh a, b, c, d và đường chéo BD">
  <figcaption>Tứ giác ngoại tiếp $ABCD$ có các cạnh $a, b, c, d$</figcaption>
</figure>

Vì $A, B, C, D$ là các góc của một tứ giác nên ta có:

$$\frac{A + C}{2} = \frac{\pi}{2} \quad \text{hay} \quad A + C = \pi.$$

Vậy tứ giác $ABCD$ là tứ giác nội tiếp.

*Nhận xét:* Các bạn Huỳnh Đức Thắng, Lê Đức Tuấn (Trưng Vương, Quy Nhơn), Chế Quang Quyền (Long Thành, Đồng Nai), Huỳnh Văn Thành (Nguyễn Văn Trỗi, Phú Khánh) có lời giải tương đối tốt.

*T.V.T.*
