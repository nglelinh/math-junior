---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/103 – 10/103)"
slug: "04-giai-bai-ky-truoc-103"
section: "Giải bài kỳ trước"
issue: 106
month: 1
year: 1979
magazine_pages: "10–14"
lang: vi
permalink: /thtt/106/04-giai-bai-ky-truoc-103/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/photos/header-giai-bai.webp' | relative_url }}" alt="Măng-sét Giải bài kỳ trước">
</figure>

## Bài 1/103

*Chứng minh rằng hệ phương trình*

$$\begin{cases} x^k + y^k = 15^{1964} & (1) \\ xy = 1979^{15} & (2) \end{cases}$$

*không có nghiệm nguyên với mọi số tự nhiên $k$.*

**Lời giải.** Hệ phương trình trên không có nghiệm nguyên với mọi số tự nhiên $k$. Thật vậy, giả sử tồn tại cặp số nguyên $(x, y)$ thỏa mãn phương trình (2) thì $x$ và $y$ đều là các số lẻ, $x^k$ và $y^k$ cũng là các số lẻ, vì vậy cặp $(x, y)$ đó không thể là nghiệm của phương trình (1) được.

## Bài 2/103

*Chứng minh rằng với mọi số tự nhiên $n$ thì số*

$$T = 3^{2^{4n+1}} + 2^{3^{4n+1}} + 5$$

*luôn là hợp số.*

**Lời giải.** Ở đây ý của người ra đề bài là chứng minh $T \;\vdots\; 11$ và $T > 11$, song lại không chú ý đến $T$ luôn là số chẵn lớn hơn $2$ nên tất nhiên là hợp số (lũy thừa của $3$ bao giờ cũng là số lẻ, lũy thừa bậc lớn hơn $0$ của $2$ bao giờ cũng là số chẵn).

Nếu sửa lại đầu bài như sau thì bài toán trở nên không quá dễ:

*Chứng minh rằng với mọi số tự nhiên $n$ thì số*

$$T = 3^{2^{4n+1}} + 2^{3^{4n+1}} + 5$$

*luôn chia hết cho $22$.*

**Cách chứng minh như sau (của tác giả):**

Ta có $2^{4n+1} = 2 \cdot 4^{2n} \equiv 2 \pmod{5}$ vì $4 \equiv -1 \pmod{5}$. Vậy $2^{4n+1} = 2 + 5k$ với $k$ là số tự nhiên. Đặt $N = 3^{2^{4n+1}} + 2$ thì

$$N = 3^{2+5k} + 2 = 9 \cdot 243^k + 2 \equiv 0 \pmod{11}$$

vì $243 \equiv 1 \pmod{11}$. Như vậy $N \;\vdots\; 11$.

Ta lại có $3^{4n+1} = 3 \cdot 9^{2n} \equiv 3 \pmod{10}$ vì $9 \equiv -1 \pmod{10}$. Vậy $3^{4n+1} = 3 + 10l$ với $l$ là số tự nhiên. Đặt $M = 2^{3^{4n+1}} + 3$ thì

$$M = 2^{3+10l} + 3 = 8 \cdot 32^{2l} + 3 \equiv 0 \pmod{11}$$

vì $32 \equiv -1 \pmod{11}$. Như vậy $M \;\vdots\; 11$.

Từ các kết quả trên ta suy ra $T = N + M$ phải chia hết cho $11$. Nhưng dễ thấy rằng $T$ là số chẵn, do đó $T \;\vdots\; 22$.

*T.S.*

## Bài 3/103

*Tìm tất cả các số tự nhiên $p$ sao cho $13^p - 1 \;\vdots\; 53$.*

*Lời giải của Trần Minh, lớp 7A trường cấp 2 Trưng Vương Hà Nội và nhiều bạn khác.*

Ta dễ dàng thử nghiệm $p = 13$ là số nguyên nhỏ nhất để $13^p - 1$ chia hết cho $53$. Từ đó suy ra $13^{13k} - 1$ cũng chia hết cho $53$ ($k$ là số nguyên bất kỳ). (Vì $13^{13k} - 1$ có một thừa số bằng $13^{13} - 1$).

Với $p$ là số nguyên bất kỳ bao giờ ta cũng có thể biểu diễn $p$ dưới dạng $p = 13k + r$ trong đó $k$ là số nguyên và $0 \le r < 13$. Ta có:

$$13^p - 1 = 13^{13k+r} - 1 = 13^r (13^{13k} - 1) + (13^r - 1)$$

Ta đã biết $13^{13k} - 1 \;\vdots\; 53$, vậy muốn $13^p - 1 \;\vdots\; 53$ thì bắt buộc $13^r - 1$ phải chia hết cho $53$. Nhưng $r < 13$ nên $r = 0$.

Tóm lại các số nguyên $p$ để cho $13^p - 1 \;\vdots\; 53$ phải có dạng $p = 13k$ ($k$ nguyên bất kỳ).

*L.H.*

## Bài 4/103

*Xem tất cả các dãy số (gồm một số hữu hạn số hạng) có tính chất sau đây: Tổng của $11$ số hạng liên tiếp tùy ý là một số dương, và tổng của $7$ số hạng liên tiếp tùy ý là một số âm. Hỏi một dãy số với tính chất trên và dài nhất gồm bao nhiêu số hạng?*

**Lời giải.** Dãy số phải tìm gồm $16$ số hạng.

Quả vậy, dãy số sau đây gồm $16$ số hạng có tính chất đã nêu:

$$5,\; 5,\; -13,\; 5,\; 5,\; 5,\; -13,\; 5,\; 5,\; -13,\; 5,\; 5,\; 5,\; -13,\; 5,\; 5.$$

(Bạn đọc hãy phát hiện quy luật dựng dãy số này để giải bài toán tổng quát). Ta chỉ còn phải chứng tỏ rằng nếu một dãy số gồm từ $17$ số hạng trở lên không thể có tính chất đã nêu.

Giả thiết trái lại rằng dãy số $a_1, a_2, \dots, a_{16}, a_{17}, \dots$ có tính chất đã nêu. Ta có:

$$\begin{aligned}
S &= (a_1 + a_2 + \dots + a_{10} + a_{11}) + \\
  &\quad + (a_2 + a_3 + \dots + a_{11} + a_{12}) + \\
  &\quad \cdots \\
  &\quad + (a_7 + a_8 + \dots + a_{16} + a_{17}) > 0 \quad (\text{tổng của 7 số hạng dương}).
\end{aligned}$$

Và:

$$\begin{aligned}
S &= (a_1 + a_2 + \dots + a_7) + \\
  &\quad + (a_2 + a_3 + \dots + a_8) + \\
  &\quad \cdots \\
  &\quad + (a_{11} + a_{12} + \dots + a_{17}) < 0 \quad (\text{tổng của 11 số hạng âm}).
\end{aligned}$$

Do đó gặp mâu thuẫn.

Một cách tổng quát, cho $m$ và $n$ là hai số tự nhiên nguyên tố cùng nhau, $m < n$, khi đó trong tất cả các dãy số với tính chất: tổng của $n$ số hạng liên tiếp tùy ý là một số dương và tổng của $m$ số hạng liên tiếp tùy ý là một số âm, thì dãy số dài nhất gồm đúng $n + m - 2$ số hạng.

Các bạn: *Quỳnh Nguyễn* (88 Cầu Đất Hải Phòng), *Trần Việt Hà* (10E C3 Nguyễn Huệ Hà Sơn Bình), *Đặng Thái Minh* (8A trường C3 Vinh), *Đặng Thanh Hải* (10 CT ĐH Sư phạm Vinh), *Nguyễn Hoàng Minh* và *Bùi Minh Hải* ($\text{A}_69$ ĐHTH), *Dương Đức Long* (9E, Hùng Vương, Vĩnh Phú) có lời giải tốt.

*L.H.*

## Bài 5/103

*Cho dãy số $x_1, x_2, \dots, x_n$ theo quy luật sau:*

$$\begin{aligned}
x_1 &= \sin \alpha_1 \\
x_2 &= \cos \alpha_1 \sin \alpha_2 \\
x_3 &= \cos \alpha_1 \cos \alpha_2 \sin \alpha_3 \\
&\;\;\vdots \\
x_{n-1} &= \cos \alpha_1 \cos \alpha_2 \dots \cos \alpha_{n-2} \sin \alpha_{n-1} \\
x_n &= \cos \alpha_1 \cos \alpha_2 \dots \cos \alpha_{n-2} \cos \alpha_{n-1}.
\end{aligned}$$

*Chứng minh rằng $x_1^4 + x_2^4 + \dots + x_n^4 \ge \dfrac{1}{n}$.*

*Lời giải (của nhiều bạn).*

Theo giả thiết ta có:

$$\begin{aligned}
x_n^2 + x_{n-1}^2 &= \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-2} \cos^2 \alpha_{n-1} + \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-2} \sin^2 \alpha_{n-1} \\
&= \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-2} (\cos^2 \alpha_{n-1} + \sin^2 \alpha_{n-1}) \\
&= \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-2}.
\end{aligned}$$

$$\begin{aligned}
x_n^2 + x_{n-1}^2 + x_{n-2}^2 &= \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-3} (\cos^2 \alpha_{n-2} + \sin^2 \alpha_{n-2}) \\
&= \cos^2 \alpha_1 \cos^2 \alpha_2 \dots \cos^2 \alpha_{n-3}
\end{aligned}$$

$$\cdots \qquad \cdots \qquad \cdots$$

$$x_n^2 + x_{n-1}^2 + \dots + x_2^2 + x_1^2 = 1.$$

Theo bất đẳng thức Bunhiacốpski cho $2n$ số thực $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thì

$$\left(\sum_{i=1}^{n} a_i b_i\right)^2 \le \sum_{i=1}^{n} a_i^2 \sum_{i=1}^{n} b_i^2$$

dấu đẳng thức xảy ra khi và chỉ khi $a_i = k b_i$, $i = 1, 2, \dots, n$.

Thay $a_i = 1$, $b_i = x_i^2$ vào bất đẳng thức ta được

$$(x_1^2 + x_2^2 + \dots + x_n^2)^2 \le (x_1^4 + x_2^4 + \dots + x_n^4)(1 + 1 + \dots + 1)$$

hay

$$1 \le n(x_1^4 + x_2^4 + \dots + x_n^4) \implies x_1^4 + x_2^4 + \dots + x_n^4 \ge \frac{1}{n} \quad (\text{đ.p.c.m.}).$$

*L.H.*

## Bài 6/103

*Cho hai phương trình*

$$x^2 + mx + 1 = 0 \tag{1}$$

*và*

$$\frac{x^2 + x + m}{x - m} = 0 \tag{2}$$

*Tìm điều kiện của $m$ để hai phương trình đó tương đương.*

**Lời giải.**

1. Hai phương trình (1) và (2) tương đương nếu chúng có cùng một tập hợp nghiệm rỗng, tức là phương trình (1) và phương trình (2') sau đây cùng vô nghiệm:

$$x^2 + x + m = 0 \tag{2'}$$

Phương trình (1) vô nghiệm khi và chỉ khi $\Delta_1 = m^2 - 4 < 0$ hay $-2 < m < 2$.

Phương trình (2') vô nghiệm khi và chỉ khi $\Delta_2 = 1 - 4m < 0$ hay $m > 1/4$.

Vậy (1) và (2) vô nghiệm khi và chỉ khi

$$\frac{1}{4} < m < 2.$$

2. Hai phương trình (1) và (2) tương đương nếu chúng có cùng một tập hợp nghiệm không rỗng tức là (1) và (2') có cùng một tập hợp nghiệm $x \ne m$. Muốn vậy thì

$$x^2 + mx + 1 = x^2 + x + m = 0 \implies x = 1, \; m = -2.$$

Vậy chỉ với $m = -2$ thì (1) và (2') mới có cùng một tập hợp nghiệm; nghiệm chung của chúng là $x = 1 \ne m$ nên (1) và (2) tương đương.

Tóm lại điều kiện của $m$ để (1) và (2) tương đương là:

$$\frac{1}{4} < m < 2 \quad \text{và} \quad m = -2.$$

*Nhận xét.* Rất nhiều bạn không chú ý đến điều kiện để hai phương trình vô nghiệm, do đó lời giải không đầy đủ.

*T.S.*

## Bài 7/103

*Cho mặt cầu $(O)$ và mặt phẳng $\alpha$ cố định. Lấy $A$ là điểm tùy ý trên mặt phẳng $\alpha$ ($A$ nằm ngoài mặt cầu) và gọi $c$ là đường tròn tiếp xúc của mặt cầu $(O)$ và mặt nón ngoại tiếp có đỉnh $A$.*

*Chứng minh rằng mặt phẳng chứa đường tròn $c$ luôn đi qua một điểm cố định.*

**Lời giải.**

1. Giả sử $\alpha$ không đi qua tâm $O$ của mặt cầu. Hạ $OH$ vuông góc với $\alpha$. Mặt phẳng $OHA$ cắt đường tròn $c$ tại $M$ và $N$ thì $AM$ và $AN$ là hai tiếp tuyến của đường tròn lớn trên mặt phẳng đó. Ta vẽ riêng mặt phẳng $OHA$ như hình 1. Gọi $I$ là giao điểm của $MN$ và $OH$ thì $I$ nằm trên mặt phẳng chứa đường tròn $c$. Ta chỉ cần chứng minh $I$ cố định là xong.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-103-bai7.svg' | relative_url }}" alt="Hình 1 Bài 7/103: Thiết diện qua O, H, A với tiếp tuyến AM, AN và điểm cố định I">
  <figcaption>Hình 1</figcaption>
</figure>

Hai tam giác vuông $OKI$ và $OHA$ đồng dạng nên

$$\frac{OI}{OK} = \frac{OA}{OH} \implies OI = \frac{OA \cdot OK}{OH}.$$

Mặt khác từ tam giác vuông $ONA$ ta có

$$OA \cdot OK = ON^2.$$

Do đó $OI = \dfrac{ON^2}{OH} = \text{const}$. Vậy $I$ là điểm cố định.

Chú ý là lý luận trên đây cũng đúng trong cả các trường hợp $\alpha$ cắt hoặc tiếp xúc với mặt cầu. Riêng trong trường hợp $\alpha$ tiếp xúc với mặt cầu thì thấy ngay mặt phẳng của đường tròn $c$ luôn đi qua tiếp điểm $H$ ($I$ trùng với $H$).

2. Trường hợp $\alpha$ đi qua tâm $O$ của mặt cầu. Trong trường hợp này kết luận của bài toán không đúng, vì nếu lấy $A$ ở các vị trí khác nhau trên một đường thẳng đi qua $O$ thì các mặt phẳng chứa các đường tròn $c$ sẽ song song với nhau.

Các bạn: *Đào Xuân Nghiệp* và *Nguyễn Duy Quân* (10N Hồng Quang, Hải Hưng), *Đặng Ngọc Thủy* (10C K3 ĐHSP Vinh), *Nguyễn Văn Tiện* (Yên Phong, Hà Bắc), *Đào Xuân Dũng* (Mộc Châu, Sơn La) có lời giải tốt.

*T.S.*

## Bài 8/103

*Cho khối tứ diện $ABCD$; các đường phân giác ứng với các đỉnh $B, C, D$ (các đường cách đều ba mặt mỗi góc tam diện $B, C, D$) cắt các mặt đối diện tương ứng tại $B', C', D'$. Chứng minh rằng một điểm $M$ bất kỳ thuộc tam giác $B'C'D'$ có khoảng cách tới mặt $BCD$ bằng nửa tổng các khoảng cách từ đó tới ba mặt còn lại.*

**Lời giải. Cách 1 (của tác giả).** Gọi khoảng cách từ $M$ tới các mặt đối diện với $A, B, C, D$ tương ứng là $d_A, d_B, d_C, d_D$. Ta cần chứng minh

$$d_A = \frac{d_B + d_C + d_D}{2} \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-103-bai8-h2.svg' | relative_url }}" alt="Hình 2 Bài 8/103: Phép vị tự tâm D' biến tứ diện ABCD thành A1B1C1D1">
  <figcaption>Hình 2</figcaption>
</figure>

Xét ba trường hợp:

a) $M \equiv B'$ (hoặc $C', D'$) thì $d_B = 0$, $d_A = d_C = d_D$. Rõ ràng (1) thỏa mãn.

b) $M$ thuộc cạnh của $B'C'D'$, ví dụ $M$ thuộc $D'B'$ (hình 2). Dùng phép vị tự tâm $D'$, tỉ số $D'M : D'B'$; lúc đó $ABCD$ trở thành $A_1B_1C_1D_1$, $B'$ trở thành $M$; nên $B_1M$ là đường phân giác góc tam diện đỉnh $B_1$. Áp dụng trường hợp a), gọi khoảng cách từ $M$ tới các mặt tứ diện $A_1B_1C_1D_1$ là $d_{A_1}, d_{B_1}, d_{C_1}, d_{D_1}$, ta có

$$d_{A_1} = \frac{d_{B_1} + d_{C_1} + d_{D_1}}{2} \tag{2}$$

Gọi khoảng cách từ $D_1$ tới ba mặt của tứ diện chứa $D$, đối diện $A, B, C$ là $x_A, x_B, x_C$, ta có

$$x_A = x_B = x_C = \frac{x_B + x_C}{2}$$

là khoảng cách giữa các mặt tương ứng của hai tứ diện. Cộng từng vế biểu thức này với (2) ta có

$$d_A = d_{A_1} + x_A = \frac{(d_{B_1} + x_B) + (d_{C_1} + x_C) + d_D}{2} = \frac{d_B + d_C + d_D}{2} \quad (\text{đ.p.c.m.})$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-103-bai8-h3.svg' | relative_url }}" alt="Hình 3 Bài 8/103: Điểm M nằm trong tam giác B'C'D'">
  <figcaption>Hình 3</figcaption>
</figure>

c) $M$ trong tam giác $B'C'D'$ (hình 3). Cũng các kí hiệu như trên. Áp dụng b) ta có

$$d_{A_1} = \frac{d_{B_1} + d_{C_1} + d_D}{2} \tag{3}$$

Đồng thời ta lại có

$$x_A = x_B = x_C = \frac{x_B + x_C}{2}.$$

Cộng từng vế với (3) ta được đ.p.c.m.

**Cách 2.** Nhiều bạn gửi bài đã giải bài toán theo trình tự sau đây. Trước tiên chứng minh một điều đơn giản và dễ nhận thấy như sau:

Giả sử $P, Q$ là hai điểm nằm trong khối tứ diện $ABCD$ và mỗi điểm đều có khoảng cách tới mặt $BCD$ bằng nửa tổng các khoảng cách từ điểm đó tới ba mặt còn lại. Khi đó mọi điểm thuộc đoạn $PQ$ đều có tính chất như $P$ và $Q$.

Tiếp đó ta nhận thấy rằng (như ở cách 1) các điểm $B', C', D'$ có tính chất cần phải chứng minh. Bây giờ giả sử $M$ là một điểm bất kỳ thuộc tam giác $B'C'D'$ nhưng khác $B', C', D'$. Giả sử $N$ là giao điểm của $B'M$ và $C'D'$ ($M$ có thể trùng với $N$). Khi đó, áp dụng điều khẳng định trên, suy ra điểm $N$ có tính chất cần phải chứng minh và do đó, điểm $M$ thuộc $NB'$ cũng có tính chất đó (đ.p.c.m).

*C.T.*

## Bài 9/103

*Hãy tìm giá trị của các chữ cái $V, M, I, A, N, T, E$ thỏa mãn các đẳng thức:*

$$\overline{VM} + \overline{IA} = \overline{NT} \tag{1}$$

$$\overline{AN} - \overline{TI} = \overline{VI} \tag{2}$$

$$\overline{AN} - \overline{VM} = \overline{EM} \tag{3}$$

*Với điều kiện mỗi chữ cái có một giá trị khác nhau.* *(Ghi chú: bản in gốc ở phương trình (1) in nhầm thành $\overline{NI}$, đúng là $\overline{NT}$ như trong phương trình (1') của lời giải).*

**Lời giải.** Các đẳng thức (1), (2), (3) tương đương với:

$$\overline{VM} + \overline{IA} = \overline{NT}$$

$$\overline{VI} + \overline{TI} = \overline{AN}$$

$$\overline{VM} + \overline{EM} = \overline{AN}$$

hay

$$10(V + I) + M + A = 10N + T \tag{1'}$$

$$10(V + T) + 2I = 10A + N \tag{2'}$$

$$10(V + E) + 2M = 10A + N \tag{3'}$$

Từ đẳng thức (1'), chú ý hàng chục, suy ra $N > I$. Từ (2') và (3'), chú ý hàng đơn vị, ta nhận thấy rằng trong hai số $2I$ và $2M$ có một số bằng $N$ và số kia bằng $10 + N$ (vì $I \ne M$).

Do $N > I$, nên chỉ có thể $2I = N$ và $2M = 10 + N$. Từ hai đẳng thức này suy ra

$$M = 5 + I \tag{4}$$

Từ (2') và từ đẳng thức $2I = N$, ta có

$$A = V + T \tag{5}$$

Trong đẳng thức (1') ta nhận thấy $V + I \le N$. Nhưng vì $V \ne I$ và $2I = N$, cho nên

$$M + A = 10 + T \tag{6}$$

$$V + I + 1 = N \tag{7}$$

Thay $N = 2I$ vào (7) ta được

$$V + 1 = I \tag{8}$$

Kết hợp (4), (5) với (6) suy ra

$$V + I = 5 \tag{9}$$

Từ (8) và (9) ta có: $V = 2$, $I = 3$. Khi đó, từ (4) ta được $M = 8$, từ đẳng thức $2I = N$ ta được $N = 6$.

Bây giờ thay $2M = 10 + N$ vào (3') ta có $V + E + 1 = A$. Từ đây và từ (5) suy ra $E + 1 = T$, tức là $E$ và $T$ là hai số liên tiếp (khác $2, 3, 6, 8$). Vậy $E = 4$, $T = 5$. Thay giá trị của $V$ và $T$ vào (5) ta được $A = 7$.

Vậy nghiệm của bài toán tìm được là: $V = 2$, $M = 8$, $I = 3$, $A = 7$, $N = 6$, $T = 5$, $E = 4$. Nếu xếp các chữ cái này theo thứ tự các giá trị tương ứng của chúng tăng dần, ta thấy một điều thú vị: $V I E T N A M = 2345678$.

*C.T.*

## Bài 10/103

*Chứng minh rằng với mọi $n$ nguyên dương ta luôn có*

$$\frac{1!\,2! + 2!\,3! + \dots + n!\,(n+1)!}{\sqrt[n]{(1!)^2 (2!)^2 \dots (n!)^2}} \ge 2\sqrt[2n]{n!} \tag{1}$$

*Lời giải (của nhiều bạn).*

Nhận thấy rằng $k!(k+1)! = (k!)^2 + k(k!)^2$, $1 \le k \le n$. Áp dụng đẳng thức này để biến đổi tử số ở vế trái của (1) thành tổng của $2n$ số, sau đó áp dụng bất đẳng thức Côsi cho $2n$ số đó, ta được:

$$\begin{aligned}
1!\,2! + 2!\,3! + \dots + n!\,(n+1)! &= (1!)^2 + (2!)^2 + \dots + (n!)^2 + 1(1!)^2 + 2(2!)^2 + \dots + n(n!)^2 \\
&\ge 2n \sqrt[2n]{(1!)^4 (2!)^4 \dots (n!)^4 \cdot n!}
\end{aligned}$$

hay

$$\frac{1!\,2! + 2!\,3! + \dots + n!\,(n+1)!}{\sqrt[n]{(1!)^2 (2!)^2 \dots (n!)^2}} \ge 2\sqrt[2n]{n!}$$

(dấu «$=$» xảy ra khi và chỉ khi $n = 1$), đ.p.c.m.

*C.T.*
