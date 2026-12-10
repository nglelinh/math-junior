---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/119 – Bài 10/119)"
slug: "02-giai-bai-ky-truoc-119"
section: "Giải bài kỳ trước"
category: "Giải bài kỳ trước"
issue: 122
month: "11–12"
year: 1981
magazine_pages: "4–9"
pages: "4–9"
lang: vi
permalink: /thtt/122/02-giai-bai-ky-truoc-119/
prev_url: /thtt/122/01-mo-rong-duong-tron-ole-da-giac-noi-tiep/
next_url: /thtt/122/03-de-ra-ky-nay-122/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/122/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 122, tr. 4)</figcaption>
</figure>

## Bài 1/119

**Đề bài.** Hãy tìm tất cả các số chính phương có sáu chữ số mà tận cùng của nó là ba chữ số khác không giống nhau.

*Lời giải (của Nguyễn Duy Thái Sơn, 80B Nguyễn Huệ, Huế).*

Trước hết ta có vài nhận xét:

1. Số chính phương có tận cùng là $1, 9$ sẽ có chữ số hàng chục là số chẵn. Thật vậy, số chính phương ấy sẽ có dạng:
   $$(10a \pm 1)^2 = 100a^2 \pm 20a + 1, \qquad (10a \pm 3)^2 = 100a^2 \pm 60a + 9; \quad a = 0, 1, 2, \dots$$
   Từ hai đẳng thức này suy ra đpcm.
2. Dễ dàng thấy rằng số chính phương có tận cùng là $5$ sẽ có chữ số hàng chục là $2$.
3. Số chính phương có tận cùng là $6$ sẽ có chữ số hàng chục là số lẻ. Thật vậy, số chính phương ấy có dạng:
   $$(10a \pm 4)^2 = 100a^2 \pm 80a + 16; \quad a = 0, 1, 2, \dots$$
   Từ đây dễ dàng suy ra đpcm.

Trở lại bài toán: Giả sử số phải tìm, viết dưới dạng thập phân là $A^2 = \overline{mnpxxx}$ ($m, n, p, x \in \{0, 1, 2, \dots, 9\}$ và $mx \ne 0$).

Vì $A^2$ là số chính phương và do $x \ne 0$ nên $x$ chỉ có thể nhận các giá trị $1, 4, 5, 6, 9$. Lại do $3$ nhận xét trên nên ta chỉ có $x = 4$. Do vậy số phải tìm có dạng:

$$A^2 = \overline{mnp444}.$$

Suy ra $A = 10a + 2$ hoặc $A = 10a - 2$.

Xét hai trường hợp:

1. $A = 10a + 2$. Khi đó: $A^2 = 100a^2 + 40a + 4$.
   Suy ra $40a + 4 \equiv 44 \pmod{100} \Leftrightarrow 40(a - 1) \equiv 0 \pmod{100} \Rightarrow 2(a - 1) \equiv 0 \pmod{5} \Rightarrow a = 5b + 1$.
   Vậy $A = 10a + 2 = 50b + 12$. Suy ra $A^2 = 2500b^2 + 1200b + 144 \equiv 444 \pmod{1000} \Rightarrow 100b(5b + 2) \equiv 300 \pmod{1000} \Rightarrow b(5b + 2) \equiv 3 \pmod{10}$.

   Do đó $b$ phải là số lẻ. Đặt $b = 2k + 1$, khi đó $(2k + 1)(10k + 7) \equiv 3 \pmod{10} \Rightarrow 4k + 7 \equiv 3 \pmod{10} \Rightarrow 4k \equiv 6 \pmod{10} \Rightarrow k \equiv 4 \pmod{10}$ hoặc $k \equiv 9 \pmod{10}$. Cả hai trường hợp đều dẫn đến $b = 2k + 1 \equiv 9 \pmod{10}$, tức $b$ có dạng $b = 10c - 1$.

   Suy ra $A = 50b + 12 = 500c - 38$.

   Ta có $10^5 < A^2 = (500c - 38)^2 < 10^6 \Rightarrow 100\sqrt{10} < 500c - 38 < 10^3 \Rightarrow c = 1$ hoặc $c = 2$.
   - Với $c = 1$, tìm ra $A^2 = 462^2 = 213444$.
   - Với $c = 2$, tìm ra $A^2 = 962^2 = 925444$.

2. $A = 10a - 2$. Bằng các phép biến đổi tương tự như trên, ta sẽ có $A = 500c + 38$.
   Ta có $10^5 < A^2 = (500c + 38)^2 < 10^6 \Rightarrow 100\sqrt{10} < 500c + 38 < 10^3 \Rightarrow c = 1$.
   Khi đó $A^2 = 538^2 = 289444$.

Vậy có $3$ số thỏa mãn đề ra là: $213444,\; 289444$ và $925444$.

*Nhận xét:* Bạn Đặng Hoàng An (10T Ngô Sĩ Liên, Bắc Giang, Hà Bắc) cũng có lời giải đúng, tuy nhiên trình bày còn rườm rà.

<p style="text-align:right"><strong>N. K. M.</strong></p>

## Bài 2/119

**Đề bài.** Tìm bốn số tự nhiên có tính chất sau: Bình phương của mỗi số trong chúng cộng với ba số còn lại là số chính phương.

*Lời giải (của Nguyễn Duy Thái Sơn).*

Giả sử bốn số tự nhiên $a, b, c, d$ cần tìm thỏa mãn

$$a \ge b \ge c \ge d \tag{*}$$

và

$$A = a^2 + b + c + d, \quad B = a + b^2 + c + d, \quad C = a + b + c^2 + d, \quad D = a + b + c + d^2$$

là các số chính phương.

Từ điều kiện (*) ta có:

$$a^2 < A \le a^2 + 3a < (a + 2)^2.$$

Vậy $A = a^2 + b + c + d = (a + 1)^2$ hay

$$a = \frac{b + c + d - 1}{2}. \tag{1}$$

Từ (1) và (*) suy ra $a < \frac{3b}{2}$, và

$$b^2 < B < \frac{3b}{2} + b^2 + 2b = b^2 + \frac{7b}{2} < (b + 2)^2.$$

Vậy $B = a + b^2 + c + d = (b + 1)^2$ hay

$$b = \frac{a + c + d - 1}{2}. \tag{2}$$

Trừ (1) cho (2) vế với vế ta được:

$$a = b \quad \text{và} \quad a = c + d - 1. \tag{3}$$

Vấn đề đặt ra là tìm các số tự nhiên $a, c, d$ ($a \ge c \ge d$) để các số $C = 2a + c^2 + d$, $D = 2a + c + d^2$ là chính phương.

Xét hai trường hợp:

1. $d = 1$. Từ (3) ta có $a = c$ và do đó $C = (a + 1)^2$ là chính phương.
   Để $D$ là số chính phương thì $D = 3a + 1 = (3k \pm 1)^2$. Khi đó $a = b = c = 3k^2 \pm 2k$.

2. $d > 1$. Từ (3) ta có $c \le a < 2c$, và $(c + 1)^2 = 2c + c^2 + 1 < C < 4c + c^2 + c < (c + 3)^2$. Vậy $C = (c + 2)^2$, tức là $2a + c^2 + d = (c + 2)^2$ hay

   $$2a + d = 4c + 4. \tag{4}$$

   Giải hệ (3), (4) ta được:

   $$a = \frac{5d}{2} - 4, \qquad c = \frac{3d}{2} - 3.$$

   Từ đây ta thấy $d = 2m$ và $a = 5m - 4 \ge c = 3m - 3 \ge d = 2m$. Suy ra $m \ge 3$.
   Khi đó $D = 2a + c + d^2 = 4m^2 + 13m - 11 \ge (2m + 2)^2$ (do $m \ge 3$), và $4m^2 + 13m - 11 < (2m + 4)^2$.

   Vậy chỉ có thể:
   - a) $D = 4m^2 + 13m - 11 = (2m + 2)^2 \Leftrightarrow m = 3$. Suy ra $a = b = 5m - 4 = 11,\; c = 3m - 3 = 6,\; d = 2m = 6$.
   - b) $D = (2m + 3)^2 \Leftrightarrow m = 20$. Suy ra $a = b = 5m - 4 = 96,\; c = 3m - 3 = 57,\; d = 2m = 40$.

Tóm lại các bộ bốn số tự nhiên tìm được là:
- $a = b = c = 3k^2 + 2k$ ($k$ là số tự nhiên), $d = 1$;
- $a = b = c = 3k^2 - 2k$ ($k$ là số tự nhiên), $d = 1$;
- $a = b = 11,\; c = d = 6$;
- $a = b = 96,\; c = 57,\; d = 40$.

## Bài 3/119

**Đề bài.** Ký hiệu $a_n$ là số nguyên gần $\sqrt[3]{n}$ nhất. Hãy tính tổng

$$S = \frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_{1981}}.$$

*Lời giải (của Ngô Duy Ninh – 57 Trần Phú, Quy Nhơn).*

Do $\sqrt[3]{n}$ là một số tự nhiên hoặc một số vô tỷ, nên cách xác định $a_n$ của bài ra là duy nhất.

Ta nhận xét mọi số tự nhiên $n$ thỏa mãn $(k + \frac{1}{2})^3 > n > (k - \frac{1}{2})^3$ đều có $a_n = k$. Mà giữa số $(k + \frac{1}{2})^3$ và $(k - \frac{1}{2})^3$ có tất cả là $\left[(k + \frac{1}{2})^3\right] - \left[(k - \frac{1}{2})^3\right]$ số tự nhiên.

Ta lại có $(13 + \frac{1}{2})^3 > 1981 > \dots > 1954 > (13 - \frac{1}{2})^3 = (12 + \frac{1}{2})^3 > 1953$, nên:

$$\begin{aligned}
S &= \sum_{i=1}^{1981} \frac{1}{a_i} = \sum_{k=1}^{12} \frac{\left[(k + 1/2)^3\right] - \left[(k - 1/2)^3\right]}{k} + \frac{1981 - 1954 + 1}{13} \\
  &= 3 + \frac{12}{2} + \frac{27}{3} + \frac{49}{4} + \frac{75}{5} + \frac{108}{6} + \frac{147}{7} + \frac{193}{8} + \frac{243}{9} + \frac{300}{10} + \frac{363}{11} + \frac{433}{12} + \frac{28}{13} \\
  &= 3\sum_{m=1}^{12} m + \frac{1}{4}\left(1 + \frac{1}{2} + \frac{1}{3}\right) + \frac{28}{13} = 236\frac{191}{312}.
\end{aligned}$$

*Nhận xét:* Cách giải trên của bạn Ngô Duy Ninh gặp phải một sự tính toán khá cồng kềnh. Việc tính toán sẽ trở nên nhẹ nhàng và đơn giản hơn nhiều, nếu để ý rằng:

$$\left[\left(k + \frac{1}{2}\right)^3\right] - \left[\left(k - \frac{1}{2}\right)^3\right] = \begin{cases} 3k^2 & \text{nếu } k \equiv i \pmod{4};\; i = 1, 2, 3 \\ 3k^2 + 1 & \text{nếu } k \equiv 0 \pmod{4}. \end{cases}$$

Khi đó ta có ngay:

$$S = \sum_{k=1}^{12} \frac{3k^2}{k} + \frac{1}{4} + \frac{1}{8} + \frac{1}{12} + \frac{28}{13} = 3\sum_{k=1}^{12} k + \frac{1}{4} + \frac{1}{8} + \frac{1}{12} + \frac{28}{13} = 236\frac{191}{312}.$$

<p style="text-align:right"><strong>N. K. M.</strong></p>

## Bài 4/119

**Đề bài.** Chứng minh rằng với mọi cách chia tập hợp $\{1, 2, \dots, 9\}$ (gồm $9$ số tự nhiên đầu tiên) thành ra hai tập hợp con luôn luôn có một tập hợp con chứa ba số lập thành một cấp số cộng.

*Lời giải (của Ngô Duy Ninh).*

Giả sử ngược lại: tồn tại một cách chia tập đã cho thành hai tập con $A$ và $B$ sao cho trong $A$ cũng như trong $B$ không có $3$ số nào lập thành một cấp số cộng.

Xét $3$ cấp số cộng $(1, 3, 5)$; $(3, 4, 5)$ và $(3, 5, 7)$. Ta thấy cặp số $(3, 5)$ không thể nằm trong $1$ tập hợp, vì nếu ngược lại thì các số $1, 4, 7$ lập thành một cấp số cộng và cùng thuộc một tập hợp, mâu thuẫn với giả thiết.

Tương tự, xét các cấp số cộng $(3, 5, 7)$; $(5, 6, 7)$ và $(5, 7, 9)$, $(2, 4, 6)$; $(4, 5, 6)$ và $(4, 6, 8)$ ta có: cặp $(5, 7)$ cũng như cặp $(4, 6)$ không thể nằm trong một tập hợp.

Do cặp $(3, 5)$ cũng như cặp $(5, 7)$ không thể nằm trong một tập hợp nên $3, 7$ cùng thuộc một tập hợp và $5$ thuộc tập hợp kia.

Không mất tổng quát, giả sử $3, 7 \in A$ và $5 \in B$.

Xét hai trường hợp:

1. $4 \in A$. Vì $3, 4 \in A$ nên $2 \in B$. Vì $4, 7 \in A$ nên $1 \in B$. Vì $2, 5 \in B$ nên $8 \in A$. Vì $7, 8 \in A$ nên $9 \in B$. Nhưng khi đó $1, 5, 9 \in B$ và lập thành một cấp số cộng, mâu thuẫn với giả thiết.
2. $4 \in B$, khi đó $6 \in A$. Vì $3, 6 \in A$ nên $9 \in B$. Vì $5, 9 \in B$ nên $1 \in A$. Vì $1, 3 \in A$ nên $2 \in B$; và vì $2, 5 \in B$ nên $8 \in A$. Nhưng khi đó $6, 7, 8 \in A$ và lập thành một cấp số cộng, mâu thuẫn với giả thiết.

Các mâu thuẫn trên chứng tỏ kết luận của bài toán là đúng.

<p style="text-align:right"><strong>N. K. M.</strong></p>

## Bài 5/119

**Đề bài.** Trong dãy các số chính phương $1^2, 2^2, 3^2, \dots, n^2, \dots$ hãy lấy ra tất cả các bộ ba số, sao cho mỗi bộ ba số ấy lập thành một cấp số cộng.

*Lời giải.* Bài toán tương đương với việc tìm tất cả các nghiệm nguyên dương $(x; y; z)$ ($x < y < z$) của phương trình

$$x^2 + z^2 = 2y^2. \tag{1}$$

Dĩ nhiên ta chỉ việc tìm các nghiệm nguyên dương $(x; y; z)$ thỏa mãn thêm điều kiện phụ: $x, y, z$ nguyên tố cùng nhau, tức là

$$(x, y, z) = 1. \tag{2}$$

Từ (1) suy ra rằng $x^2 + z^2$ phải là một số chẵn, như vậy $x, z$ phải đồng thời chẵn hay lẻ. Nhưng nếu $x, z$ đồng thời chẵn, thì $x^2 + z^2$ chia hết cho $4$, do đó theo (1), $y$ chẵn, khi đó $2$ là một ước chung của $x, y, z$, trái với (2). Thành thử với giả thiết (2), ta có: $x, z$ là những số lẻ. Khi đó nếu $p$ là một số nguyên tố, ước của $x$ và $z$ thì $p$ lẻ, và theo (1), $p$ là ước của $y^2$, vậy $p$ là một ước của $y$, do đó nó là một ước chung của $x, y, z$. Thành thử với giả thiết (2), ta suy ra rằng: $x, z$ là những số lẻ, nguyên tố cùng nhau.

Từ kết quả này ta thấy rằng $x + z$ và $z - x$ là những số chẵn, do đó có thể viết (1) dưới dạng

$$\left(\frac{x + z}{2}\right)^2 + \left(\frac{z - x}{2}\right)^2 = y^2,$$

hay

$$u^2 + v^2 = y^2 \tag{3}$$

với $u = (z + x)/2$, $v = (z - x)/2$ là những số nguyên dương. Nếu $d$ là ước chung lớn nhất của $u$ và $v$, thì $2d$ là một ước chung của $z + x$ và $z - x$, do đó $d$ là một ước chung của $x$ và $z$; như đã thấy, ta phải có $d = 1$, tức là $u, v$ nguyên tố cùng nhau.

Như đã biết (xem chẳng hạn bài toán 25 trong cuốn *Tuyển tập những bài toán sơ cấp*, tập I, đại số), nghiệm tổng quát của phương trình (3), với điều kiện $u, v$ nguyên tố cùng nhau được cho bởi công thức:

$$\text{hoặc } \begin{cases} u = 2pq \\ v = p^2 - q^2 \\ y = p^2 + q^2 \end{cases}, \qquad \text{hoặc } \begin{cases} u = p^2 - q^2 \\ v = 2pq \\ y = p^2 + q^2 \end{cases}$$

trong đó $p, q$ là hai số nguyên dương tùy ý, thỏa mãn điều kiện: $p, q$ nguyên tố cùng nhau và $p > q$.

Nếu chọn $u = 2pq$, $v = p^2 - q^2$, thì đi đến

$$\begin{cases} x = q^2 + 2pq - p^2 \\ y = p^2 + q^2 \\ z = p^2 + 2pq - q^2; \end{cases} \tag{4}$$

còn nếu chọn $u = p^2 - q^2$, $v = 2pq$, thì đi đến

$$\begin{cases} x = p^2 - 2pq - q^2 \\ y = p^2 + q^2 \\ z = p^2 + 2pq - q^2. \end{cases} \tag{5}$$

Để ý rằng các biểu thức của $x$ trong (4) và trong (5) chỉ khác nhau bởi dấu, mà ta phải chọn $x > 0$, thành thử ta đi đến kết luận: nghiệm nguyên dương tổng quát của phương trình (1), thỏa mãn điều kiện (2), được cho bởi

$$\begin{cases} x = \left|(p + q)^2 - 2p^2\right| \\ y = p^2 + q^2 \\ z = (p + q)^2 - 2q^2, \end{cases}$$

với $p, q$ là hai số nguyên dương tùy ý, thỏa mãn điều kiện: $(p, q) = 1$ và $p > q$ (và $p, q$ khác tính chẵn lẻ).

Trong số các bạn gửi bài giải, không bạn nào giải đúng bài này.

<p style="text-align:right"><strong>N. K. M.</strong></p>

## Bài 6/119

**Đề bài.** $a, b, c, d$ là bốn số dương khác nhau, với $a + b = c + d$. Giải phương trình

$$\sqrt{x + a^2} + \sqrt{x + b^2} = \sqrt{x + c^2} + \sqrt{x + d^2}.$$

*Lời giải.* Có thể coi rằng $a < c < d < b$. Ta hãy viết phương trình đã cho dưới dạng

$$\sqrt{x + a^2} - a + \sqrt{x + b^2} - b = \sqrt{x + c^2} - c + \sqrt{x + d^2} - d$$

hay

$$\frac{x}{\sqrt{x + a^2} + a} + \frac{x}{\sqrt{x + b^2} + b} = \frac{x}{\sqrt{x + c^2} + c} + \frac{x}{\sqrt{x + d^2} + d}. \tag{1}$$

Từ đây trước hết ta suy ra $x = 0$: nghiệm này chấp nhận được vì nó làm cho các căn bậc hai có nghĩa.

Ta hãy tìm các nghiệm $x \ne 0$ (nếu có) của phương trình đã cho. Từ (1) suy ra:

$$\frac{1}{\sqrt{x + a^2} + a} + \frac{1}{\sqrt{x + b^2} + b} = \frac{1}{\sqrt{x + c^2} + c} + \frac{1}{\sqrt{x + d^2} + d}. \tag{2}$$

Đặt

$$A = \sqrt{x + a^2} + a, \quad B = \sqrt{x + b^2} + b, \quad C = \sqrt{x + c^2} + c, \quad D = \sqrt{x + d^2} + d.$$

Khi đó (2) có dạng $\frac{1}{A} + \frac{1}{B} = \frac{1}{C} + \frac{1}{D}$ hay $\frac{A + B}{AB} = \frac{C + D}{CD}$.

Nhưng hiển nhiên từ phương trình đã cho, ta có

$$A + B = C + D, \tag{3}$$

do vậy

$$AB = CD. \tag{4}$$

Từ (3) và (4) suy ra: hoặc $A = C$, hoặc $A = D$. Nhưng do giả thiết $a < c < d$, ta có $A < C < D$ (với giả thiết các căn có nghĩa), và đi đến mâu thuẫn. Thành thử (2) không thể xảy ra, nói cách khác phương trình đã cho có nghiệm duy nhất là $x = 0$.

Bạn *Ngô Duy Ninh* (Qui Nhơn) giải theo cách sau đây: có thể coi $a < c < d < b \Rightarrow (b - c)(b - d) > 0 \Rightarrow b^2 - b(c + d) + cd > 0 \Rightarrow cd > b(c + d - b)$, tức $cd > ba$.

Bình phương hai vế của phương trình đã cho, chú ý $a^2 + b^2 - (c^2 + d^2) = 2(cd - ab)$ đi đến phương trình

$$cd - ab + \sqrt{(x + a^2)(x + b^2)} = \sqrt{(x + c^2)(x + d^2)}.$$

Tiếp tục bình phương hai vế và ước lược các số hạng đồng dạng sẽ đi đến

$$ab - x = \sqrt{(x + a^2)(x + b^2)}.$$

Phương trình chỉ có nghiệm $x \le ab$; bình phương hai vế và ước lược sẽ đi đến

$$(a + b)^2 x = 0 \Leftrightarrow x = 0.$$

## Bài 7/119

**Đề bài.** Cho $n$ số dương $x_1, x_2, \dots, x_n$. Chứng minh bất đẳng thức

$$\left(1 + \frac{x_1}{nx_2}\right)\left(1 + \frac{x_2}{nx_3}\right)\dots\left(1 + \frac{x_{n-1}}{nx_n}\right)\left(1 + \frac{x_n}{nx_1}\right) \ge \left(1 + \frac{1}{n}\right)^n.$$

*Lời giải (của nhiều bạn).*

Các số $x_i$ và $nx_i$ ($i = 1, 2, \dots, n$) đều là các số dương, áp dụng bất đẳng thức Côsi, ta có:

$$\begin{aligned}
nx_2 + x_1 &\ge (n + 1)\sqrt[n+1]{x_2^n x_1}, \\
nx_3 + x_2 &\ge (n + 1)\sqrt[n+1]{x_3^n x_2}, \\
&\vdots \\
nx_n + x_{n-1} &\ge (n + 1)\sqrt[n+1]{x_n^n x_{n-1}}, \\
nx_1 + x_n &\ge (n + 1)\sqrt[n+1]{x_1^n x_n}.
\end{aligned}$$

Nhân tất cả các bất đẳng thức trên, vế với vế, và chia cả hai vế của bất đẳng thức nhận được cho $n^n x_1 x_2 \dots x_n$, ta được:

$$\frac{(nx_2 + x_1)(nx_3 + x_2)\dots(nx_n + x_{n-1})(nx_1 + x_n)}{nx_2 \cdot nx_3 \dots nx_n \cdot nx_1} \ge \frac{(n + 1)^n x_1 x_2 \dots x_n}{n^n x_1 x_2 \dots x_n} = \left(1 + \frac{1}{n}\right)^n$$

$$\Leftrightarrow \left(1 + \frac{x_1}{nx_2}\right)\left(1 + \frac{x_2}{nx_3}\right)\dots\left(1 + \frac{x_{n-1}}{nx_n}\right)\left(1 + \frac{x_n}{nx_1}\right) \ge \left(1 + \frac{1}{n}\right)^n.$$

## Bài 8/119

**Đề bài.** Cho một đường tròn. Gọi $S_m$ là diện tích đa giác đều $m$ cạnh nội tiếp đường tròn đó. Chứng minh rằng ta luôn có

$$2S_{2n} > S_{n-1} + S_{4n+2} \quad (n \ge 4).$$

*Lời giải.* Không mất tổng quát, ta giả sử đường tròn đã cho có bán kính bằng $1$. Khi đó diện tích đa giác đều $m$ cạnh nội tiếp là

$$S_m = \frac{m}{2}\sin\frac{2\pi}{m}$$

(bằng tổng diện tích $m$ tam giác cân có cạnh bên bằng $1$ và góc ở đỉnh bằng $2\pi/m$).

Xét hàm số

$$f(x) = \frac{x}{2}\sin\frac{2\pi}{x}, \quad \text{với } x \ge 3.$$

Ta chứng minh

$$2f(2x) > f(x) + f(4x). \tag{1}$$

Ta có:

$$\begin{aligned}
f(x) &= \frac{x}{2}\sin\frac{2\pi}{x} = x\sin\frac{\pi}{x}\cos\frac{\pi}{x} = 2x\sin\frac{\pi}{2x}\cos\frac{\pi}{2x}\cos\frac{\pi}{x}, \\
f(2x) &= 2x\sin\frac{\pi}{2x}\cos\frac{\pi}{2x}, \\
f(4x) &= 2x\sin\frac{\pi}{2x}.
\end{aligned}$$

Bất đẳng thức (1) cần chứng minh trở thành:

$$\begin{aligned}
4x\sin\frac{\pi}{2x}\cos\frac{\pi}{2x} &> 2x\sin\frac{\pi}{2x}\cos\frac{\pi}{2x}\cos\frac{\pi}{x} + 2x\sin\frac{\pi}{2x} \\
\Leftrightarrow 2\cos\frac{\pi}{2x} &> \cos\frac{\pi}{2x}\cos\frac{\pi}{x} + 1 \\
\Leftrightarrow 2\cos\frac{\pi}{2x} &> \cos\frac{\pi}{2x}\left(1 - 2\sin^2\frac{\pi}{2x}\right) + 1 \\
\Leftrightarrow \cos\frac{\pi}{2x} &> 1 - 2\sin^2\frac{\pi}{2x}\cos\frac{\pi}{2x} \\
\Leftrightarrow 1 - 2\sin^2\frac{\pi}{4x} &> 1 - \sin\frac{\pi}{x}\sin\frac{\pi}{2x} \\
\Leftrightarrow 2\sin^2\frac{\pi}{4x} &< \sin\frac{\pi}{x}\sin\frac{\pi}{2x}. \tag{1'}
\end{aligned}$$

Vì $\sin\frac{\pi}{2x} = 2\sin\frac{\pi}{4x}\cos\frac{\pi}{4x} = \sqrt{2}\sin\frac{\pi}{4x}\cdot\sqrt{2}\cos\frac{\pi}{4x} > \sqrt{2}\sin\frac{\pi}{4x}$ (với $x \ge 3$ thì $\sqrt{2}\cos\frac{\pi}{4x} > 1$), và $\sin\frac{\pi}{x} > \sin\frac{\pi}{2x} > \sqrt{2}\sin\frac{\pi}{4x}$, nên $(1')$ được nghiệm đúng và do đó (1) được chứng minh.

Thay $x = n$ vào (1) ta được, với $n \ge 4$:

$$2S_{2n} > S_n + S_{4n}$$

hay

$$S_{2n} - S_n > S_{4n} - S_{2n}. \tag{*}$$

Tính đạo hàm bậc hai của $f(x)$ ta được

$$f''(x) = -\frac{2\pi^2}{x^3}\sin\frac{2\pi}{x} < 0.$$

Vậy $f(x)$ là hàm số lõm, suy ra

$$f\left(\frac{x_1 + x_2}{2}\right) > \frac{f(x_1) + f(x_2)}{2}$$

hay

$$f\left(\frac{x_1 + x_2}{2}\right) - f(x_1) > f(x_2) - f\left(\frac{x_1 + x_2}{2}\right). \tag{2}$$

*(Xem bài «Một phương pháp chứng minh và sáng tạo bất đẳng thức» — THvTT số 1 năm 1981. Ở đây lấy $q_1 = q_2 = 1/2$, dấu bất đẳng thức ứng với hàm lõm trái chiều với dấu ứng với hàm lồi).*

Bây giờ ta chứng minh

$$S_n - S_{n-1} > S_{4n+2} - S_{4n}. \tag{**}$$

Vì $S_m = f(m)$ nên từ (2) suy ra

$$S_n - S_{n-1} > S_{n+1} - S_n > S_{n+2} - S_{n+1} > \dots > S_{2n} - S_{2n-1} \Rightarrow S_n - S_{n-1} > \frac{S_{2n} - S_n}{n}. \tag{a}$$

Và

$$S_{4n+2} - S_{4n} < S_{4n} - S_{4n-2} < S_{4n-2} - S_{4n-4} < \dots < S_{2n+2} - S_{2n}$$

$$\Rightarrow S_{4n+2} - S_{4n} < \frac{S_{4n} - S_{2n}}{n}. \tag{b}$$

So sánh (a) và (b), chú ý đến (*), ta được bất đẳng thức (**).

Từ (*) và (**) ta có

$$2S_{2n} > S_n + S_{4n} > S_{n-1} + S_{4n+2}.$$

Bất đẳng thức nêu trong đầu bài được chứng minh.

## Bài 9/119

**Đề bài.** Cho hình thang cân $ABCD$ ($AD = BC$) nội tiếp trong đường tròn tâm $O$. Một dây $XY$ thay đổi cắt $AD$ tại $P$, $BC$ tại $Q$, sao cho $XP = QY$. Tìm quỹ tích điểm giữa của $PQ$.

*Lời giải.* Từ giả thiết $XP = QY$ suy ra $O$ nằm trên trung trực của $PQ$. Như vậy $OPQ$ là tam giác cân.

Dựng đường trung bình $MN$ của hình thang, giả sử $MN$ cắt $XY$ tại $I$. Tam giác $OMN$ cũng là tam giác cân.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/122/figures/fig-02-bai9-h1.svg' | relative_url }}" alt="Hình 1: Hình thang cân ABCD nội tiếp đường tròn (O), đường trung bình MN cắt dây XY tại I">
  <figcaption>Hình 1</figcaption>
</figure>

Hai tam giác vuông $OMP$ và $ONQ$ bằng nhau vì $OM = ON$, $OP = OQ$. Vậy $\widehat{POM} = \widehat{QON}$.

Từ đó: $\widehat{POQ} = \widehat{MON}$.

Hai tam giác cân $OMN$ và $OPQ$ có góc ở đỉnh bằng nhau nên đồng dạng. Vậy

$$\widehat{QPO} = \widehat{NMO}$$

và do đó bốn điểm $M, I, P, O$ nằm trên một đường tròn.

Suy ra $OI \perp PQ$, vậy $I$ là điểm giữa của $PQ$.

Ta đã chứng minh được điểm giữa $I$ của $PQ$ nằm trên $MN$. Dễ dàng thấy rằng $I$ chỉ nằm trên đoạn $RS$ trên $MN$ giới hạn bởi hai đường chéo của hình thang (h. 2).

*Phần đảo:* Lấy $I'$ trên $RS$. Nếu $I'$ là điểm giữa của $RS$ thì dây $XY$ chứa $MN$, $P$ trùng với $M$, $Q$ trùng với $N$, sẽ có $XP = QY$. Nếu $I'$ không phải là điểm giữa của $RS$, ta dựng $OI'$, dựng $XY \perp OI'$ cắt $AD$ ở $P$ và cắt $BC$ ở $Q$. Các tứ giác $MPI'O$ và $NQI'O$ nội tiếp được, suy ra

$$\widehat{NMO} = \widehat{QPO}, \qquad \widehat{PQO} = \widehat{MNO}$$

$$\Rightarrow \widehat{QPO} = \widehat{PQO} \Leftrightarrow \triangle OPQ \text{ cân} \Rightarrow XP = QY.$$

Dễ thấy rằng trong trường hợp đường trung bình $MN$ của hình thang không cắt $XY$, tức là trường hợp $XY \parallel MN$ thì trung điểm của $PQ$ nằm trên trục đối xứng $KL$ của hình thang.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/122/figures/fig-02-bai9-h2.svg' | relative_url }}" alt="Hình 2: Quỹ tích trung điểm của PQ là hai đoạn thẳng RS và KL">
  <figcaption>Hình 2</figcaption>
</figure>

Tóm lại quỹ tích điểm giữa của $PQ$ là hai đoạn $RS$ và $KL$ ở hình 2.

Bạn *Nguyễn Duy Thái Sơn* (Huế) có lời giải tốt.

## Bài 10/119

**Đề bài.** Cho một tứ giác $T$ có diện tích $S$. Ta chia mỗi cạnh của nó thành $3$ phần bằng nhau rồi nối các cặp điểm chia tương ứng ở các cạnh đối diện. Làm như vậy, tứ giác $T$ được chia thành $9$ ô hình tứ giác, trong đó có một ô không kề với cạnh nào của $T$ mà ta gọi là ô trung tâm. Nói rằng diện tích của ô trung tâm bằng $S/9$ có đúng không?

*Lời giải.* Với những ký hiệu như hình 3 ta có

$$S_{DAE} = \frac{1}{3}S_{DAB}, \qquad S_{BCG} = \frac{1}{3}S_{BCD}.$$

Từ đó có $S_{DAE} + S_{BCG} = \frac{1}{3}(S_{DAB} + S_{BCD}) = \frac{S}{3} \Rightarrow S_{EBGD} = \frac{2S}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/122/figures/fig-02-bai10-h3.svg' | relative_url }}" alt="Hình 3: Chia hai cạnh đối AB, CD thành ba phần bằng nhau để chứng minh S_EFGH = S/3">
  <figcaption>Hình 3</figcaption>
</figure>

Mặt khác $S_{EDH} = S_{EHG}$, $S_{GEF} = S_{GFB} \Rightarrow S_{EFGH} = \frac{S_{EBGD}}{2}$ hay $S_{EFGH} = \frac{S}{3}$.

Bây giờ ta chứng minh rằng $PS$ và $QR$ cắt $EH$ tại những điểm $K, L$ chia đoạn $EH$ thành $3$ phần bằng nhau. Thật vậy (xem hình 4) ta có $PE = DB/3$, $HS = (2/3)DB \Rightarrow PE = HS/2 \Rightarrow KE = KH/2 \Rightarrow EK = EH/3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/122/figures/fig-02-bai10-h4.svg' | relative_url }}" alt="Hình 4: Chia mỗi cạnh tứ giác ABCD thành ba phần bằng nhau tạo thành 9 ô với ô trung tâm KLMN">
  <figcaption>Hình 4</figcaption>
</figure>

Tương tự $HL = EH/3$. Tức là $K, L$ chia đoạn $EH$ thành $3$ phần bằng nhau. Tương tự $M, N$ chia đoạn $FG$ thành $3$ phần bằng nhau. Theo phần trên ta có:

$$S_{KLMN} = \frac{1}{3}S_{EFGH} = \frac{S}{9}.$$

Vậy diện tích ô trung tâm đúng bằng $1/9$ diện tích của tứ giác đã cho.
