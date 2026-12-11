---
layout: thtt_article
title: "Vài ước lượng hình học"
slug: "04-vai-uoc-luong-hinh-hoc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Đức Chính"
issue: 115
month: "9"
year: 1980
magazine_pages: "10–12"
lang: vi
permalink: /thtt/115/04-vai-uoc-luong-hinh-hoc/
---

Khi học môn Hình học, trong chứng minh và tính toán, ta thường dùng đến những kết quả chính xác (chẳng hạn định lý về sự đồng quy của ba đường cao của một tam giác,...) và những công thức, tức là những hệ thức biểu diễn bằng đẳng thức (chẳng hạn, công thức tính diện tích một tam giác qua ba cạnh của nó,...).

Tuy nhiên, như mọi môn Toán khác, môn Hình học không thể tránh được các bất đẳng thức, chẳng hạn: điều kiện để ba số dương là độ dài ba cạnh của một tam giác, hoặc tính chất quen biết: tổng các góc phẳng ở đỉnh một góc tam diện phải nhỏ hơn $360^\circ$.... Đặc biệt trong thực tiễn, khi áp dụng các kết quả hình học, người ta rất cần đến các bất đẳng thức để ước lượng.

Đã có rất nhiều sách viết về các ước lượng hình học. Và có nhiều bài toán về ước lượng trong Hình học sơ cấp, cho đến nay chưa có lời giải thỏa đáng.

Trong bài báo này, chúng tôi đề cập đến vài ước lượng, tuy đơn giản nhưng khá lý thú, liên quan đến hai đối tượng hình học đơn giản nhất: tam giác trong mặt phẳng và tứ diện trong không gian.

## I. Vài ước lượng các yếu tố của một tam giác

Ta để ý rằng một tam giác đều với cạnh bằng $1$, có ba đường cao bằng $\frac{\sqrt{3}}{2}$, diện tích bằng $\frac{\sqrt{3}}{4}$, và bán kính (hình tròn) nội tiếp bằng $\frac{1}{2\sqrt{3}}$. Nhận xét này là xuất phát điểm của bài toán sau đây về ước lượng.

**Bài toán 1.** *Cho một tam giác, độ dài mỗi cạnh của nó không vượt quá $1$. Chứng minh rằng tam giác ấy có:*

*a) Ít nhất hai đường cao với độ dài $\le \frac{\sqrt{3}}{2}$,*

*b) Diện tích $\le \frac{\sqrt{3}}{4}$,*

*c) Bán kính nội tiếp $\le \frac{1}{2\sqrt{3}}$.*

**Giải.** a) Trong một tam giác, đường cao có độ dài không vượt quá độ dài của trung tuyến xuất phát cùng đỉnh, nên để chứng minh a) ta chứng minh kết quả mạnh hơn: *một tam giác thỏa mãn điều kiện của bài toán, phải có ít nhất hai trung tuyến với độ dài $\le \frac{\sqrt{3}}{2}$.*

Quả vậy, gọi các độ dài các cạnh của tam giác đã cho là $a, b, c$. Luôn luôn có thể coi rằng

$$0 < c \le b \le a \le 1.$$

Gọi $m_a, m_b, m_c$ là các độ dài của các trung tuyến ứng với các cạnh ấy. Theo công thức tính trung tuyến, ta có

$$\begin{aligned}
2m_a^2 &= b^2 + c^2 - \frac{a^2}{2} \le b^2 + \frac{c^2}{2} \le 1 + \frac{1}{2} = \frac{3}{2}, \\
2m_b^2 &= a^2 + c^2 - \frac{b^2}{2} \le a^2 + \frac{b^2}{2} \le 1 + \frac{1}{2} = \frac{3}{2},
\end{aligned}$$

từ đó suy ra $m_a \le \frac{\sqrt{3}}{2}$ và $m_b \le \frac{\sqrt{3}}{2}$.

*Nhận xét.* Tam giác cân với độ dài ba cạnh bằng $1, 1, 2c$ có một đường cao (đồng thời là trung tuyến) có độ dài $\sqrt{1 - c^2} > \frac{\sqrt{3}}{2}$, khi $c$ khá nhỏ. Điều đó chứng tỏ không thể cải tiến hơn kết quả đã phát biểu ở a).

b) $S = \frac{a\cdot h_a}{2} \le \frac{\sqrt{3}}{4}$.

c) Để đơn giản phép chứng minh và hình vẽ, trước hết ta nhận xét rằng một tam giác được chứa trong một tam giác (lớn hơn) đồng dạng với nó, với tỷ số đồng dạng $k \ge 1$; hơn nữa, nếu một tam giác được chứa trong một tam giác khác (không cần đồng dạng), thì bán kính nội tiếp của tam giác thứ nhất không vượt quá bán kính nội tiếp của tam giác thứ hai, bởi vì hình tròn nội tiếp của một tam giác là hình tròn lớn nhất được chứa trong tam giác ấy (bạn đọc tự chứng minh điều đó, lưu ý không... ngụy biện!).

Như vậy ta hãy ước lượng bán kính nội tiếp $r$ của một tam giác $ABC$ thỏa mãn điều kiện của bài toán. Nếu cạnh lớn nhất $a = BC$ nhỏ hơn $1$, thì ta sẽ xét tam giác đồng dạng với $ABC$ theo tỷ số đồng dạng $k = \frac{1}{a} > 1$. Thành thử ta có thể coi rằng $a = BC = 1$, $b = AC \le 1$, $c = AB \le 1$.

Khi đó (xem hình 1) tam giác $ABC$ được chứa trong tam giác «cong» $BCD$ chắn bởi đoạn $BC$ và hai cung $BD, CD$ của hai đường tròn tâm $B, C$ và bán kính $BC = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC nằm trong tam giác cong BCD chắn bởi đoạn BC và hai cung tròn BD, CD bán kính bằng 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $I$ là trung điểm đoạn $BC$, $A'$ là hình chiếu vuông góc của $A$ lên $DI$, $r'$ là bán kính nội tiếp của tam giác $A'BC$. Tam giác $A'BC$ được chứa trong tam giác đều $BCD$ (có bán kính nội tiếp bằng $\frac{1}{2\sqrt{3}}$), nên $r' \le \frac{1}{2\sqrt{3}}$. Vì vậy, để chứng minh c), ta chỉ việc chứng tỏ rằng $r \le r'$.

Để ý rằng $A'BC$ là tam giác cân có cùng đáy $BC$ và cùng độ dài đường cao $A'I = AH$ như tam giác $ABC$. Bất đẳng thức $r \le r'$ là hệ quả của bài toán 2 sau đây:

**Bài toán 2.** *Chứng minh rằng trong tất cả các tam giác có cùng đáy $a$ và chiều cao $h_a$ tương ứng, thì tam giác cân có:*
- *Chu vi nhỏ nhất.*
- *Bán kính nội tiếp lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2: Phép đối xứng C' của C qua đường thẳng d song song BC chứng minh tam giác cân có chu vi nhỏ nhất">
  <figcaption>Hình 2</figcaption>
</figure>

**Giải.** Với các ký hiệu ở hình 1 và hình 2, ta phải chứng minh rằng:

$$A'B + A'C \le AB + AC.$$

Lấy $C'$ là điểm đối xứng của $C$ qua đường thẳng $d$ (đi qua $A'$ và song song với $BC$), thì các điểm $B, A', C'$ là thẳng hàng, và $AC = AC'$, $A'C = A'C'$, do đó

$$A'B + A'C = A'B + A'C' = BC' \le AB + AC' = AB + AC.$$

Gọi $p, p'$ là nửa chu vi của các tam giác $ABC$ và $A'BC$. Các tam giác này có cùng diện tích $S$, và ta đã chứng minh rằng $p' \le p$. Vì

$$S = pr = p'r',$$

nên với $p' \le p$, ta suy ra $r \le r'$.

Bài toán 1 được chứng minh xong.

Suy nghĩ về bài toán 1, ta thấy mục đích bài toán ấy có thể diễn tả dưới dạng sơ đồ:

$$\text{ước lượng cạnh} \longrightarrow \begin{cases} \text{ước lượng diện tích,} \\ \text{ước lượng đường cao,} \\ \text{ước lượng bán kính nội tiếp.} \end{cases}$$

Ta có thể đặt những bài toán kiểu:

$$\text{ước lượng diện tích} \longrightarrow \begin{cases} \text{ước lượng cạnh?} \\ \text{ước lượng đường cao?} \\ \text{ước lượng bán kính nội tiếp?} \end{cases}$$

hoặc

$$\text{ước lượng đường cao} \longrightarrow \begin{cases} \text{ước lượng cạnh?} \\ \text{ước lượng diện tích?} \\ \text{ước lượng bán kính nội tiếp?} \end{cases}$$

vân, vân...

Đó là nội dung của các bài toán sau:

**Bài toán 3.** *Giả sử tam giác $ABC$ có diện tích $S \le \frac{\sqrt{3}}{4}$. Chứng minh rằng tam giác ấy có:*

*a) Ít nhất một đường cao $\le \frac{\sqrt{3}}{2}$,*

*b) Bán kính nội tiếp $r \le \frac{1}{2\sqrt{3}}$.*

**Giải.** a) Với các ký hiệu thường lệ, ta có

$$S^2 = p(p-a)(p-b)(p-c) \le p\left(\frac{(p-a) + (p-b) + (p-c)}{3}\right)^3 = \frac{p^4}{27}.$$

Mặt khác ta có

$$6S = ah_a + bh_b + ch_c \ge (a + b + c)\min(h_a, h_b, h_c) = 2p\min(h_a, h_b, h_c),$$

do đó

$$S^2 \ge \frac{1}{9}p^2\min^2(h_a, h_b, h_c) \ge \frac{3\sqrt{3}}{9}S\min^2(h_a, h_b, h_c),$$

từ đây suy ra

$$\min^2(h_a, h_b, h_c) \le \sqrt{3}\,S \le \sqrt{3}\cdot\frac{\sqrt{3}}{4} = \frac{3}{4},$$

vậy

$$\min(h_a, h_b, h_c) \le \frac{\sqrt{3}}{2},$$

thành thử trong tam giác đã cho, đường cao nhỏ nhất có độ dài $\le \frac{\sqrt{3}}{2}$.

*Nhận xét.* Tam giác vuông cân với cạnh góc vuông bằng $0{,}9$ có diện tích bằng $0{,}405 < \frac{\sqrt{3}}{4}$, nhưng có hai đường cao là hai cạnh góc vuông bằng $0{,}9 > \frac{\sqrt{3}}{2}$, do đó không thể cải tiến hơn kết quả a).

b) Ta có:

$$S^2 = p^2 r^2 \ge 3\sqrt{3}\,S r^2,$$

do đó

$$r^2 \le \frac{S}{3\sqrt{3}} \le \frac{1}{3\sqrt{3}}\cdot\frac{\sqrt{3}}{4} = \frac{1}{12},$$

hay

$$r \le \frac{1}{\sqrt{12}} = \frac{1}{2\sqrt{3}}.$$

Bạn đọc lưu ý rằng xuất phát từ ước lượng diện tích, không thể ước lượng được các cạnh hay chu vi của tam giác ấy (lấy phản ví dụ).

**Bài toán 4.** *Chứng minh rằng nếu cả ba đường cao của một tam giác là $\le \frac{\sqrt{3}}{2}$, thì tam giác ấy có bán kính nội tiếp $\le \frac{1}{2\sqrt{3}}$.*

**Giải.** Kết quả của bài toán là hệ quả của bất đẳng thức

$$r \le \frac{1}{3}\max(h_a, h_b, h_c). \tag{1}$$

Để chứng minh $(1)$, ta để ý rằng

$$6S = ah_a + bh_b + ch_c \le (a + b + c)\max(h_a, h_b, h_c) = 2p\max(h_a, h_b, h_c),$$

và do $S = pr$, ta suy ra bất đẳng thức $(1)$.

*Nhận xét.* Bạn đọc hãy tìm ví dụ chứng tỏ rằng một tam giác có thể có cả ba đường cao rất nhỏ, nhưng có diện tích và các cạnh lớn tùy ý (đây là nội dung của một bài toán trong một kỳ thi toán ở Liên Xô). Bất đẳng thức $(1)$ còn có thể coi là hệ quả của bất đẳng thức sau

$$r \le \frac{1}{9}(h_a + h_b + h_c). \tag{2}$$

Để chứng minh $(2)$, ta có thể coi rằng $c \le b \le a$, khi đó $h_a \le h_b \le h_c$, khi đó theo bất đẳng thức Trê-bư-sép, ta có

$$6S = ah_a + bh_b + ch_c \le \frac{1}{3}(a + b + c)(h_a + h_b + h_c) = \frac{2}{3}p(h_a + h_b + h_c)$$

và do $S = pr$, từ đó suy ra $(2)$.

Bên cạnh bất đẳng thức $(2)$, bạn đọc hãy chứng minh bất đẳng thức

$$r < \frac{1}{2}\min(h_a, h_b, h_c).$$

**Bài toán 5.** *Chứng minh rằng nếu một tam giác có bán kính nội tiếp $r \le \frac{1}{2\sqrt{3}}$, thì nó có ít nhất một đường cao $h \le \frac{\sqrt{3}}{2}$.*

**Giải.** Kết quả nêu trong bài toán 5 chỉ là hệ quả của bất đẳng thức

$$\frac{1}{3}\min(h_a, h_b, h_c) \le r. \tag{3}$$

Để chứng minh bất đẳng thức này, ta để ý rằng trong bài toán 3, ta đã gặp bất đẳng thức

$$3S \ge p\cdot\min(h_a, h_b, h_c),$$

mà $S = pr$, từ đó suy ra bất đẳng thức $(3)$.

*Nhận xét.* Tam giác vuông cân, với cạnh góc vuông bằng

$$a = \frac{2 + \sqrt{2}}{2\sqrt{3}},$$

có bán kính nội tiếp $r = \frac{1}{2\sqrt{3}}$, có hai đường cao là hai cạnh góc vuông $a > \frac{\sqrt{3}}{2}$, vậy không thể cải tiến hơn kết quả bài toán 5.

Bạn đọc hãy suy nghĩ về những bài toán tương tự với các bài toán trên, nhưng với dấu bất đẳng thức ngược chiều.

*(còn nữa)*
