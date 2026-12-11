---
layout: thtt_article
title: "Vài ước lượng hình học (Tiếp theo)"
slug: "04-vai-uoc-luong-hinh-hoc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Đức Chính"
issue: 116
month: "12"
year: 1980
magazine_pages: "11–14"
lang: vi
permalink: /thtt/116/04-vai-uoc-luong-hinh-hoc/
---

## II. Vài ước lượng các yếu tố của một tứ diện

Trong không gian, tứ diện đều với độ dài cạnh bằng $1$, có bốn đường cao bằng $\sqrt{6}/3$, thể tích bằng $\sqrt{2}/12$ và bán kính (hình cầu) nội tiếp bằng $\sqrt{6}/12$. Từ nhận xét ấy, ta hãy đề ra bài toán sau đây.

### Bài toán 6

*Cho một tứ diện với độ dài mỗi cạnh không vượt quá $1$. Chứng minh rằng tứ diện ấy có:*

a) *ít nhất hai đường cao $\le \sqrt{6}/3$,*

b) *thể tích $\le \sqrt{2}/12$,*

c) *bán kính nội tiếp $\le \sqrt{6}/12$.*

**Giải.**

**a)** Ta gọi một *trung tuyến* của một tứ diện là đoạn thẳng nối một đỉnh với trọng tâm của mặt đối. Độ dài của một trung tuyến không nhỏ hơn độ dài của đường cao xuất phát từ cùng đỉnh, vì vậy để chứng minh a), ta chứng minh kết quả mạnh hơn:

*Một tứ diện thỏa mãn điều kiện của bài toán, phải có ít nhất hai trung tuyến với độ dài $\le \sqrt{6}/3$.*

Phép chứng minh chia làm hai bước.

*Bước 1.* Tính độ dài trung tuyến $AG$ của tứ diện $ABCD$, với $G$ là trọng tâm tam giác $BCD$ (hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3: Tứ diện ABCD với trọng tâm G của đáy BCD và trung điểm I của CD">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $I$ là trung điểm đoạn $CD$. Vấn đề quy về việc tính đoạn $AG$ trong tam giác $ABI$, với $BG = 2GI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4: Tam giác ABI với đường cao AH và điểm G thỏa mãn BG = 2GI">
  <figcaption>Hình 4</figcaption>
</figure>

Theo hình 4, gọi $H$ là hình chiếu vuông góc của $A$ lên đường thẳng $BI$. Vì $H$ có thể nằm trong hay ngoài đoạn $BI$, nên ta sẽ dùng khoảng cách đại số. Ta có một mặt:

$$\begin{aligned}
AH^2 &= AB^2 - BH^2 = AB^2 - (\overline{BG} + \overline{GH})^2 \\
     &= AB^2 - BG^2 - GH^2 - 2\overline{BG}\cdot\overline{GH},
\end{aligned}$$

từ đó suy ra

$$AG^2 = AB^2 - (4/9)BI^2 - 2\overline{BG}\cdot\overline{GH}, \tag{4}$$

và mặt khác ta có

$$\begin{aligned}
AH^2 &= AI^2 - HI^2 = AI^2 - (\overline{HG} + \overline{GI})^2 \\
     &= AI^2 - HG^2 - GI^2 - 2\overline{HG}\cdot\overline{GI},
\end{aligned}$$

từ đó suy ra

$$AG^2 = AI^2 - (1/9)BI^2 - 2\overline{HG}\cdot\overline{GI}. \tag{5}$$

Vì $\overline{BG} = 2\overline{GI}$, $\overline{HG} = -\overline{GH}$, nên từ $(4)$ và $(5)$ suy ra

$$3AG^2 = 2AI^2 + AB^2 - (2/3)BI^2. \tag{6}$$

Vì $AI$ là trung tuyến của tam giác $ACD$, $BI$ là trung tuyến của tam giác $BCD$, nên ta có theo công thức tính trung tuyến của một tam giác

$$2AI^2 = AC^2 + AD^2 - (1/2)CD^2, \tag{7}$$

$$2BI^2 = BC^2 + BD^2 - (1/2)CD^2, \tag{8}$$

vậy cuối cùng, từ $(6)$, $(7)$, $(8)$, ta suy ra

$$3AG^2 = (AB^2 + AC^2 + AD^2) - (1/3)(BC^2 + CD^2 + DB^2). \tag{9}$$

Đó là công thức tính trung tuyến của một tứ diện theo các cạnh của tứ diện ấy (suy rộng công thức tính trung tuyến của một tam giác, bạn đọc hãy tự giải thích điều đó). Trong công thức này, để ý rằng

$$d(A) = AB^2 + AC^2 + AD^2$$

là tổng bình phương các cạnh xuất phát từ đỉnh $A$, còn

$$s(A) = BC^2 + CD^2 + DB^2$$

là tổng bình phương các cạnh của mặt đối đỉnh $A$.

*Bước 2.* Cũng như trên, ta ký hiệu $d(B), d(C), d(D)$ lần lượt là các tổng bình phương các cạnh xuất phát từ các đỉnh $B, C, D$, và ký hiệu $s(B), s(C), s(D)$ lần lượt là các tổng bình phương các cạnh của các mặt đối các đỉnh $B, C, D$. Chẳng hạn

$$d(B) = BA^2 + BC^2 + BD^2, \qquad s(B) = AC^2 + CD^2 + DA^2, \dots$$

Ký hiệu $2k$ là tổng bình phương của $6$ cạnh của tứ diện, tức là

$$2k = AB^2 + AC^2 + AD^2 + BC^2 + CD^2 + DB^2,$$

dĩ nhiên ta có

$$d(A) + s(A) = d(B) + s(B) = d(C) + s(C) = d(D) + s(D) = 2k,$$

và

$$d(A) + d(B) + d(C) + d(D) = s(A) + s(B) + s(C) + s(D) = 4k.$$

Đặt

$$d(A) = k + \alpha, \quad d(B) = k + \beta, \quad d(C) = k + \gamma, \quad d(D) = k + \delta,$$

thì ta có

$$s(A) = k - \alpha, \quad s(B) = k - \beta, \quad s(C) = k - \gamma, \quad s(D) = k - \delta,$$

và

$$\alpha + \beta + \gamma + \delta = 0.$$

Nếu cần, ta đổi tên các đỉnh của tứ diện đã cho, nên có thể coi rằng

$$d(A) \le d(B) \le d(C) \le d(D),$$

tức là

$$\alpha \le \beta \le \gamma \le \delta.$$

Thế thì

$$4\alpha \le \alpha + \beta + \gamma + \delta = 0, \tag{10}$$

và

$$\alpha + 3\beta \le \alpha + \beta + \gamma + \delta = 0,$$

do đó

$$4\beta \le \beta - \alpha. \tag{11}$$

Gọi $m_A$ và $m_B$ là độ dài các trung tuyến của tứ diện, xuất phát từ các đỉnh $A$ và $B$. Theo $(9)$ và $(10)$, ta có

$$3m_A^2 = d(A) - (1/3)s(A) = (k + \alpha) - (1/3)(k - \alpha) = (2/3)k + (4/3)\alpha \le (2/3)k \le 2, \tag{12}$$

bởi vì theo giả thiết, độ dài của mỗi cạnh của tứ diện là $\le 1$, vậy $2k \le 6$. Từ $(12)$ ta suy ra

$$m_A \le \sqrt{6}/3.$$

Ta lại có, theo $(9)$ và $(11)$:

$$\begin{aligned}
3m_B^2 &= d(B) - (1/3)s(B) = (k + \beta) - (1/3)(k - \beta) \\
       &= (2/3)k + (4/3)\beta \le (2/3)k + (1/3)(\beta - \alpha) \\
       &= (1/3)(k + \beta) + (1/3)(k - \alpha) \\
       &= (1/3)d(B) + (1/3)s(A) \le 2,
\end{aligned}$$

bởi vì do giả thiết của bài toán, ta có $d(B) \le 3$ và $s(A) \le 3$. Thành thử ta có

$$m_B \le \sqrt{6}/3.$$

Tóm lại, ta đã chứng minh được rằng nếu mỗi cạnh của tứ diện là $\le 1$, thì tứ diện ấy phải có ít nhất hai trung tuyến (và do đó có hai đường cao) với độ dài $\le \sqrt{6}/3$.

Bạn đọc hãy kiểm nghiệm rằng tứ diện có $5$ cạnh bằng $1$, cạnh thứ sáu bằng $a$, với $a > 0$ khá nhỏ, có hai đường cao $> \sqrt{6}/3$; vậy không thể cải tiến hơn kết quả đã nêu ở phần a) của bài toán.

**b)** Theo bài toán 1, mỗi mặt của tứ diện có diện tích $\le \sqrt{3}/4$, do đó nếu lấy mặt ứng với một đường cao $\le \sqrt{6}/3$, thì ta ước lượng được thể tích của tứ diện đã cho:

$$V \le \frac{1}{3} \cdot \frac{\sqrt{3}}{4} \cdot \frac{\sqrt{6}}{3} = \frac{\sqrt{2}}{12}.$$

**c)** Gọi $S$ là diện tích toàn phần của tứ diện đã cho, thế thì

$$3V = rS,$$

với $r$ là bán kính (hình cầu) nội tiếp của tứ diện ấy. Trong bài toán 9 dưới đây, ta sẽ chứng minh rằng với một tứ diện tùy ý, với thể tích $V$ và diện tích toàn phần $S$, ta có bất đẳng thức

$$216\sqrt{3}\, V^2 \le S^3 \tag{13}$$

(mở rộng bất đẳng thức $3\sqrt{3}\,S \le p^2$ liên hệ diện tích $S$ và nửa chu vi $p$ của một tam giác, bạn đọc hãy tự giải thích điều đó). Theo b), ta có $V \le \sqrt{2}/12$, vì vậy

$$216\sqrt{3}\, V^2 \le S^3 = 27V^3 / r^3,$$

do đó

$$r^3 \le V / 8\sqrt{3} \le 1 / 48\sqrt{6} = (1 / 2\sqrt{6})^3,$$

$$r \le \sqrt{6}/12.$$

Để đi đến bất đẳng thức $(13)$, trước hết ta hãy giải quyết:

### Bài toán 7

*Trong tất cả các tứ diện có cùng thể tích $V$ và có cùng đáy $ABC$ cho trước, hãy xác định tứ diện có diện tích toàn phần nhỏ nhất.*

**Giải.** Gọi $O$ là đỉnh thứ tư của tứ diện, $H$ là chân đường cao hạ từ $O$ xuống đáy $ABC$ (hình 5). Vì $H$ có thể nằm trong hay ngoài tam giác $ABC$, nên hãy xác định các khoảng cách «đại số» từ $H$ đến các đường thẳng $BC, CA, AB$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5: Tứ diện OABC với đường cao OH và hình chiếu A' của H lên BC">
  <figcaption>Hình 5</figcaption>
</figure>

$$|x| = HA', \qquad |y| = HB', \qquad |z| = HC',$$

với $A', B', C'$ là các hình chiếu vuông góc của $H$ lên $BC, CA, AB$. Đối với dấu của $x$, ta coi rằng:

- $x > 0$ nếu $H$ và $A$ ở cùng về một phía đối với đường thẳng $BC$,
- $x = 0$ nếu $H$ nằm trên đường thẳng $BC$,
- $x < 0$ nếu $H$ và $A$ ở về hai phía đối với đường thẳng $BC$.

Dấu của $y$ và của $z$ được xác định theo cách tương tự.

Với quy ước ấy, và với

$$a = BC, \qquad b = CA, \qquad c = AB,$$

có thể thấy rằng trong mọi trường hợp, ta luôn luôn có

$$ax + by + cz = 2s \tag{14}$$

với $s$ là diện tích tam giác $ABC$.

Theo giả thiết của bài toán, $h = OH$ là không đổi; hơn nữa

$$\begin{aligned}
2\operatorname{dt}(OBC) &= BC \cdot OA' = a\sqrt{h^2 + x^2} = \sqrt{a^2 h^2 + a^2 x^2}, \\
2\operatorname{dt}(OCA) &= CA \cdot OB' = b\sqrt{h^2 + y^2} = \sqrt{b^2 h^2 + b^2 y^2}, \\
2\operatorname{dt}(OAB) &= AB \cdot OC' = c\sqrt{h^2 + z^2} = \sqrt{c^2 h^2 + c^2 z^2}.
\end{aligned}$$

Như vậy ta phải xác định $x, y, z$, thỏa mãn điều kiện $(14)$, sao cho biểu thức

$$T = \sqrt{a^2 h^2 + a^2 x^2} + \sqrt{b^2 h^2 + b^2 y^2} + \sqrt{c^2 h^2 + c^2 z^2}$$

đạt giá trị nhỏ nhất.

Trong mặt phẳng tọa độ $Ouv$, xem các điểm

$$\begin{aligned}
P\,(ah, ax), \\
Q\,(ah + bh, ax + by), \\
R\,(ah + bh + ch, ax + by + cz),
\end{aligned}$$

do $(14)$, ta thấy rằng $R$ là một điểm cố định (không phụ thuộc $x, y, z$), và

$$T = OP + PQ + QR \ge OR$$

(bạn đọc tự vẽ hình), dấu đẳng thức chỉ xảy ra khi $P, Q$ nằm trên đường thẳng $OR$, tức là khi

$$ax/ah = by/bh = cz/ch,$$

tức là khi $x = y = z$; khi đó $T$ đạt giá trị nhỏ nhất

$$T_{\min} = \sqrt{(a + b + c)^2 h^2 + (ax + by + cz)^2} = 2\sqrt{p^2 h^2 + s^2},$$

với $p$ là nửa chu vi tam giác $ABC$.

Nhưng với $x = y = z$, ta thấy rằng $H$ cách đều các cạnh của tam giác $ABC$, vậy $H$ là tâm nội tiếp của tam giác ấy.

Tóm lại ta kết luận:

*Trong tất cả các tứ diện $OABC$ có cùng thể tích $V$, và có cùng đáy $ABC$ cho trước, tứ diện có diện tích toàn phần nhỏ nhất là tứ diện có chân $H$ của đường cao $OH$ trùng với tâm nội tiếp của tam giác $ABC$. Diện tích toàn phần nhỏ nhất ấy bằng*

$$S_0 = s + \sqrt{p^2 h^2 + s^2},$$

*trong đó $s, p$ là diện tích và nửa chu vi tam giác $ABC$, và $h = OH = 3V/s$.*

Từ bài toán 7, ta chuyển sang:

### Bài toán 8

*Trong tất cả các tứ diện có cùng thể tích $V$, và có đáy có cùng diện tích $s$ cho trước, hãy xác định tứ diện có diện tích toàn phần nhỏ nhất.*

**Giải.** Bài toán 8 chỉ khác bài toán 7 ở chỗ: không đòi hỏi đáy $ABC$ là cố định, mà chỉ đòi hỏi diện tích $s$ của đáy ấy là cố định.

Với các ký hiệu ở bài toán 7, ta có, như đã biết

$$p^2 \ge 3\sqrt{3}\, s,$$

dấu đẳng thức chỉ xảy ra khi đáy $ABC$ là tam giác đều. Khi đó

$$p^2 = 3\sqrt{3}\, s, \qquad h^2 = 9V^2 / s^2,$$

vì vậy ta có thể kết luận:

*Trong tất cả các tứ diện có cùng thể tích $V$ cho trước, và có đáy có cùng diện tích $s$ cho trước, tứ diện có diện tích toàn phần nhỏ nhất là tứ diện có:*

- *đáy là tam giác đều (với diện tích $s$),*
- *đường cao $h = 3V/s$, có chân trùng với trọng tâm (trực tâm, tâm nội tiếp, tâm ngoại tiếp) của đáy.*

Diện tích toàn phần nhỏ nhất ấy bằng

$$(S_0)_{\min} = s + \sqrt{27\sqrt{3}\, V^2/s + s^2}.$$

Dựa vào kết quả trên, bây giờ ta có thể giải quyết:

### Bài toán 9

*Chứng minh rằng nếu một tứ diện có thể tích $V$ và diện tích toàn phần $S$, thì ta có*

$$S^3 \ge 216\sqrt{3}\, V^2,$$

*và dấu đẳng thức chỉ xảy ra đối với tứ diện đều.*

**HỆ QUẢ.**

a) *Trong tất cả các tứ diện có cùng thể tích $V$ cho trước, tứ diện đều có diện tích toàn phần nhỏ nhất.*

b) *Trong tất cả các tứ diện có cùng diện tích toàn phần $S$ cho trước, tứ diện đều có thể tích lớn nhất.* *(Nguyên bản in nhầm là «nhỏ nhất».)*

**Giải.** Xem tất cả các tứ diện có cùng thể tích $V$. Lấy $s > 0$ tùy ý. Theo bài toán 8, diện tích toàn phần nhỏ nhất của tứ diện thể tích $V$, diện tích đáy $s$, bằng

$$f(s) = s + \sqrt{27\sqrt{3}\, V^2/s + s^2}. \tag{15}$$

Ta hãy tìm giá trị nhỏ nhất của hàm số $f(s)$ khi $s > 0$. Dùng phương pháp đạo hàm (đây là một bài tập không đơn giản, bạn đọc tự giải quyết), ta thấy rằng với $s > 0$, hàm $f(s)$ đạt giá trị nhỏ nhất khi

$$s = \sqrt[3]{27\sqrt{3}\, V^2} / 2 = (3/2)\sqrt[3]{\sqrt{3}\, V^2}. \tag{16}$$

Để ý rằng trong công thức $(15)$,

$$\sqrt{27\sqrt{3}\, V^2/s + s^2}$$

là tổng diện tích của $3$ mặt bên (bằng nhau, do đó có cùng diện tích $s'$), nhưng với giá trị $(16)$ của $s$, ta có thể kiểm lại rằng

$$s = s'.$$

Mỗi mặt bên là một tam giác cân, có một cạnh chung với tam giác đều ở đáy, và có cùng diện tích với tam giác đều ấy, vì vậy với giá trị $(16)$ của $s$, ta thấy rằng mỗi mặt bên là một tam giác đều bằng tam giác đều ở đáy, thành thử khi đó tứ diện là đều.

Với giá trị $(16)$ của $s$, hàm $f(s)$ đạt giá trị nhỏ nhất bằng

$$4s = 6\sqrt[3]{\sqrt{3}\, V^2},$$

đó là diện tích toàn phần nhỏ nhất của một tứ diện có thể tích $V$ cho trước. Vì vậy, nếu $S$ là diện tích toàn phần của tứ diện đã cho, thì ta có

$$S \ge 6\sqrt[3]{\sqrt{3}\, V^2},$$

nâng cả hai vế của bất đẳng thức này lên lũy thừa bậc $3$, thì được bất đẳng thức $(13)$.

Dựa vào bất đẳng thức $(13)$, ta có thể giải bài toán sau đây, mở rộng bài toán 3 cho không gian:

### Bài toán 10

*Một tứ diện có thể tích $\le \sqrt{2}/12$. Chứng minh rằng tứ diện ấy có:*

a) *ít nhất một đường cao $h \le \sqrt{6}/3$,*

b) *bán kính nội tiếp $r \le \sqrt{6}/12$.*

**Giải.**

**a)** Gọi $h$ là đường cao ngắn nhất của tứ diện. Ta có:

$$4V \ge (1/3)Sh,$$

với $S$ là diện tích toàn phần của tứ diện. Vì vậy theo $(13)$

$$12^3 V^3 \ge S^3 h^3 \ge 216\sqrt{3}\, V^2 h^3,$$

từ đây suy ra

$$h^3 \le (8/\sqrt{3})V.$$

Với $V \le \sqrt{2}/12$, ta được $h \le \sqrt{6}/3$.

*Nhận xét.* Tứ diện $OABC$ có $3$ góc vuông ở đỉnh $O$ và có các cạnh

$$a = OA = OB = OC = \sqrt[3]{\sqrt{2}/2},$$

nhận $OA, OB, OC$ làm ba đường cao với độ dài $a > \sqrt{6}/3$, và có thể tích $V = \sqrt{2}/12$, thành thử không thể cải tiến hơn kết quả ở a).

**b)** Tương tự, do $3V = Sr$, ta có

$$27V^3 = S^3 r^3 \ge 216\sqrt{3}\, V^2 r^3,$$

hay

$$r^3 \le V / 8\sqrt{3}.$$

Với $V \le \sqrt{2}/12$, ta được $r \le \sqrt{6}/12$.

Dựa vào bất đẳng thức Trê-bư-sép, bạn đọc hãy chứng minh rằng nếu $h_1, h_2, h_3, h_4$ là độ dài bốn đường cao của một tứ diện, thì ta có

$$r \le (1/16)(h_1 + h_2 + h_3 + h_4)$$

(từ đó suy ra rằng nếu cả bốn đường cao đều $\le \sqrt{6}/3$, thì $r \le \sqrt{6}/12$).

Ta cũng có các bất đẳng thức

$$r \ge (1/4)\min(h_1, h_2, h_3, h_4)$$

và

$$r < (1/2)\min(h_1, h_2, h_3, h_4).$$
