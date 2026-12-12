---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 412)"
slug: "10-giai-bai-ky-truoc-412"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 416
month: "02"
year: 2012
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/416/10-giai-bai-ky-truoc-412/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/412

*Trong 100 số tự nhiên từ 1 đến 100 hãy chọn $n$ số ($n \ge 2$) sao cho hai số phân biệt bất kì được chọn có tổng chia hết cho 6. Hỏi có thể chọn $n$ số thỏa mãn điều kiện trên với $n$ lớn nhất bằng bao nhiêu?*

**Lời giải.** Gọi $a_1, a_2, \dots, a_n$ là $n$ số thỏa mãn đề bài. Vì $6, 12, 18$ thỏa mãn đề bài nên chỉ cần xét $n \ge 3$. Theo giả thiết thì $a_1 + a_2, a_1 + a_3, a_2 + a_3$ đều chia hết cho 6 nên $2a_1 + a_2 + a_3 \,\vdots\, 6$, suy ra $2a_1 \,\vdots\, 6$ do đó $a_1 \,\vdots\, 3$. Lập luận tương tự thì mọi số $a_1, a_2, a_3, \dots, a_n$ đều chia hết cho 3, nghĩa là khi chia cho 6 chúng có dạng $6k$ hoặc $6k + 3$ ($k$ là số tự nhiên).

Trong $n$ số đang xét không thể có hai số thuộc cả hai dạng trên, vì lúc đó tổng của chúng không chia hết cho 6.

Vậy chỉ có hai dãy số ($n \ge 3$) thỏa mãn đề bài là:

1) Các số có dạng $6k$, với $1 \le k \le 16$, gồm 16 số.
2) Các số có dạng $6k + 3$ với $0 \le k \le 16$, gồm 17 số.

**Kết luận.** Có thể chọn dãy với $n$ lớn nhất là $n = 17$ số thỏa mãn đề bài. $\blacksquare$

**Nhận xét.** Nhiều bạn chỉ xét hai dạng $6k$ và $6k + 3$ mà không lập luận để loại trừ các trường hợp khác. *(Tòa soạn biểu dương các bạn có lời giải với lập luận chính xác đến từ Vĩnh Phúc, Bắc Ninh, Hà Nội, Nghệ An và Hà Tĩnh.)*
*Nguyễn Việt Hải*

## Bài T2/412

*Cho $A = \frac{5^a}{5^{b+c}}$ và $B = \frac{5^a + 2011}{5^{b+c} + 2011}$ với $a, b, c$ là độ dài ba cạnh của một tam giác. So sánh $A$ và $B$.*

**Lời giải.** Xét các tích

$$5^a(5^{b+c} + 2011) = 5^{a+b+c} + 5^a \cdot 2011 \tag{1}$$

$$5^{b+c}(5^a + 2011) = 5^{a+b+c} + 5^{b+c} \cdot 2011 \tag{2}$$

Vì $a, b, c$ là ba cạnh của tam giác nên $a < b + c$, suy ra $5^a < 5^{b+c} \Rightarrow 5^a \cdot 2011 < 5^{b+c} \cdot 2011$ (3).

Từ (1), (2), (3) suy ra

$$5^a(5^{b+c} + 2011) < 5^{b+c}(5^a + 2011) \Rightarrow \frac{5^a}{5^{b+c}} < \frac{5^a + 2011}{5^{b+c} + 2011}.$$

Vậy $A < B$. $\blacksquare$

**Nhận xét.** 1) Ngoài cách chứng minh trực tiếp trên đây, ta có thể chứng minh dựa vào tính chất: *"Cho $m, n, p, q$ là các số dương. Nếu $\frac{m}{n} < \frac{p}{q}$ thì $\frac{m}{n} < \frac{m + p}{n + q} < \frac{p}{q}$."* (Bạn đọc tự chứng minh tính chất này).
2) Rất đông các bạn tham gia giải bài toán này và đều cho kết quả đúng. *(Tòa soạn biểu dương các bạn có lời giải ngắn gọn, rõ ràng đến từ Phú Thọ, Vĩnh Phúc, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi và Quảng Trị.)*
*Nguyễn Xuân Bình*

## Bài T3/412

*Có hay không các số nguyên $x, y, z$ thỏa mãn điều kiện*

$$|x - 2005y| + |y - 2007z| + |z - 2009x| = 2011^x + 2013^y + 2015^z? \tag{1}$$

**Lời giải.** Đặt vế trái của (1) là $A$, vế phải của (1) là $B$.

Do $a + |a| \in \{0; 2a\}$ nên với mọi số nguyên $a$ thì $|a| + a$ là số nguyên chẵn. Suy ra với $x, y, z$ nguyên thì

$$|x - 2005y| + |y - 2007z| + |z - 2009x| + (x - 2005y) + (y - 2007z) + (z - 2009x)$$

là số chẵn $\Leftrightarrow A - (2008x + 2004y + 2006z)$ là số chẵn $\Leftrightarrow A$ là số chẵn.

1) Nếu $x, y, z$ đều là các số nguyên âm thì

$$0 < B = \frac{1}{2011^{-x}} + \frac{1}{2013^{-y}} + \frac{1}{2015^{-z}} < \frac{1}{3} + \frac{1}{3} + \frac{1}{3} = 1.$$

Suy ra $B$ không là số nguyên.

2) Nếu trong $x, y, z$ có đúng hai số nguyên âm, chẳng hạn là $x, y$ thì

$$2015^z < B = \frac{1}{2011^{-x}} + \frac{1}{2013^{-y}} + 2015^z < \frac{1}{2} + \frac{1}{2} + 2015^z = 1 + 2015^z.$$

Suy ra $B$ không là số nguyên.

3) Nếu trong $x, y, z$ có đúng một số nguyên âm, chẳng hạn là $x$ thì $B = \frac{1}{2011^{-x}} + 2013^y + 2015^z$. Suy ra $B$ không là số nguyên.

4) Nếu $x, y, z$ đều là số tự nhiên thì $2011^x, 2013^y, 2015^z$ là số lẻ nên $B$ là số lẻ.

Vậy với mọi $x, y, z$ nguyên thì $B$ là số không nguyên hoặc là số lẻ, trong khi $A$ là số chẵn. Do đó không tồn tại các số $x, y, z$ để đẳng thức (1) xảy ra. $\blacksquare$

**Nhận xét.** 1) Có rất nhiều bạn tham gia giải bài này. Đa số các bạn đều quan niệm nhầm $x, y, z$ là số tự nhiên nên chỉ phân chia trường hợp $x, y, z$ tự nhiên chẵn hoặc lẻ. Một số bạn lập luận trường hợp $B$ không nguyên còn quá vắn tắt, không rõ ràng.
2) *(Tòa soạn biểu dương các bạn có lời giải tốt đến từ Nam Định, Nghệ An, Thanh Hóa, Hà Tĩnh và TP. Hồ Chí Minh.)*
*Phạm Thị Bạch Ngọc*

## Bài T4/412

*Tính tổng gồm 2011 số hạng*

$$S = \frac{1}{1^4 + 1^2 + 1} + \frac{2}{2^4 + 2^2 + 1} + \frac{3}{3^4 + 3^2 + 1} + \dots + \frac{n}{n^4 + n^2 + 1} + \dots + \frac{2011}{2011^4 + 2011^2 + 1}.$$

**Lời giải.** Ta có

$$\frac{n}{n^4 + n^2 + 1} = \frac{1}{2}\left(\frac{1}{n^2 - n + 1} - \frac{1}{n^2 + n + 1}\right). \tag{*}$$

Áp dụng $(*)$ với $n$ lấy lần lượt từ 1 đến 2011, ta có

$$S = \frac{1}{2}\left(1 - \frac{1}{3} + \frac{1}{3} - \frac{1}{7} + \frac{1}{7} - \frac{1}{13} + \dots + \frac{1}{4042111} - \frac{1}{4046133}\right)$$

$$= \frac{1}{2}\left(1 - \frac{1}{4046133}\right) = \frac{2023066}{4046133}. \quad \blacksquare$$

**Nhận xét.** 1) Chìa khóa của bài toán này chính là công thức $(*)$.
2) Có rất nhiều bạn tham gia giải bài này, cách giải của các bạn tương tự như lời giải trên. *(Tòa soạn biểu dương các bạn có lời giải gọn gàng hơn đến từ Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh và Vĩnh Long.)*
*Trần Hữu Nam*

## Bài T5/412

*Cho đường tròn $(O)$ và dây cung $BC$ cố định ($BC$ khác đường kính). $A$ là điểm chuyển động trên cung lớn $BC$. Vẽ đường tròn $(O_1)$ đi qua $B$ và tiếp xúc với $AC$ tại $A$; vẽ đường tròn $(O_2)$ đi qua $C$ và tiếp xúc với $AB$ tại $A$. Các đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại điểm thứ hai $D$ khác $A$. Chứng minh rằng đường thẳng $AD$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/412">
  <figcaption>Hình vẽ minh họa Bài T5/412</figcaption>
</figure>

**Lời giải.** Vẽ đường tròn $(O_3)$ qua ba điểm $B, C, D$. Đường thẳng $AD$ cắt lại $(O_3)$ tại $E$. Ta sẽ chứng minh $E$ là điểm cố định.

Ta có $\widehat{BDE} = \widehat{DBA} + \widehat{DAB}$ mà $\widehat{DBA} = \widehat{DAC}$ (cùng chắn cung $\stackrel{\frown}{AD}$ của $(O_1)$) nên

$$\widehat{BDE} = \widehat{DAC} + \widehat{DAB} = \widehat{BAC}.$$

Hoàn toàn tương tự, ta cũng có $\widehat{CDE} = \widehat{BAC}$.

Từ đó suy ra $\widehat{BDC} = 2\widehat{BAC}$ (không đổi), tức đường tròn $(O_3)$ là cố định. Ngoài ra, do $\widehat{BDE} = \widehat{CDE}$ nên $E$ là điểm chính giữa của cung $\stackrel{\frown}{BC}$. Vậy điểm $E$ cố định (đpcm). $\blacksquare$

**Nhận xét.** 1) Dễ thấy đường tròn $(O_3)$ cũng đi qua điểm $O$, các đường $BE$ và $CE$ chính là hai tiếp tuyến của đường tròn $(O)$. Nhiều bạn đưa ra cách chứng minh xuất phát từ các ý tưởng này.
2) *(Tòa soạn biểu dương các bạn có lời giải tốt đến từ Phú Thọ, Nghệ An và Quảng Ngãi.)*
*Phan Thị Minh Nguyệt*

## Bài T6/412

*Cho tứ giác $ABCD$ thay đổi thỏa mãn $AC \perp BD$ và luôn nội tiếp trong một đường tròn $(O; R)$ cố định. Gọi $p$ là chu vi của tứ giác $ABCD$. Chứng minh rằng*

$$\frac{AB^2}{p - AB} + \frac{BC^2}{p - BC} + \frac{CD^2}{p - CD} + \frac{DA^2}{p - DA} \ge \frac{4R\sqrt{2}}{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-t6.svg' | relative_url }}" alt="Hình vẽ Bài T6/412">
  <figcaption>Hình vẽ minh họa Bài T6/412</figcaption>
</figure>

**Lời giải.** Kẻ đường kính $AE$ của đường tròn $(O)$. Khi đó $CE \perp AC$, nên $BD \parallel CE$. Vậy tứ giác $BDEC$ là hình thang cân, dẫn đến $CD = BE$. Từ định lí Pythagore trong tam giác vuông $ABE$ có $AE^2 = AB^2 + BE^2$ nên $AB^2 + CD^2 = 4R^2$. Tương tự có $BC^2 + AD^2 = 4R^2$.

Đặt $AB = a, BC = b, CD = c, DA = d$ thì $p = a + b + c + d$ và $a^2 + c^2 = b^2 + d^2 = 4R^2$.

*Nhận xét.* Ta có bất đẳng thức

$$2\left(\frac{a^2}{p - a} + \frac{c^2}{p - c}\right) \ge (a^2 + c^2)\left(\frac{1}{p - a} + \frac{1}{p - c}\right). \tag{1}$$

Thật vậy, BĐT (1) tương đương với

$$(a^2 - c^2)\left(\frac{1}{p - a} - \frac{1}{p - c}\right) \ge 0 \Leftrightarrow (a - c)^2\left(\frac{a + c}{(p - a)(p - c)}\right) \ge 0 \quad \text{(BĐT đúng)}.$$

Lại có

$$\frac{1}{p - a} + \frac{1}{p - c} \ge \frac{4}{(p - a) + (p - c)} = \frac{4}{a + c + 2(b + d)} \ge \frac{4}{\sqrt{2(a^2 + c^2)} + 2\sqrt{2(b^2 + d^2)}} = \frac{\sqrt{2}}{3R}. \tag{2}$$

Từ (1) và (2) ta thấy

$$\frac{a^2}{p - a} + \frac{c^2}{p - c} \ge \frac{1}{2}(a^2 + c^2)\frac{\sqrt{2}}{3R} = \frac{2R\sqrt{2}}{3}. \tag{3}$$

Tương tự cũng có

$$\frac{b^2}{p - b} + \frac{d^2}{p - d} \ge \frac{2R\sqrt{2}}{3}. \tag{4}$$

Từ (3) và (4) suy ra

$$\frac{a^2}{p - a} + \frac{b^2}{p - b} + \frac{c^2}{p - c} + \frac{d^2}{p - d} \ge \frac{4R\sqrt{2}}{3}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = d = R\sqrt{2}$, hay $ABCD$ là hình vuông cạnh bằng $R\sqrt{2}$. $\blacksquare$

**Nhận xét.** Tất cả các lời giải gửi về tòa soạn đều đúng. Hầu hết các bạn đều sử dụng *Bất đẳng thức Chebyshev* cho hai dãy đơn điệu cùng chiều để chứng minh bất đẳng thức đã cho. *(Tòa soạn biểu dương các bạn có lời giải gọn hơn đến từ Hà Nội, Vĩnh Phúc, Hưng Yên, Thái Bình, Nghệ An, Hà Tĩnh, Đà Nẵng, Bình Định, Bà Rịa - Vũng Tàu, Đồng Nai, Cần Thơ và TP. Hồ Chí Minh.)*
*Hồ Quang Vinh*

## Bài T7/412

*Giải hệ phương trình*

$$\begin{cases} (17 - 3x)\sqrt{5 - x} + (3y - 14)\sqrt{4 - y} = 0 & (1) \\ 2\sqrt{2x + y + 5} + 3\sqrt{3x + 2y + 11} = x^2 + 6x + 13. & (2) \end{cases}$$

**Lời giải.** Điều kiện $x \le 5; y \le 4; 2x + y + 5 \ge 0; 3x + 2y + 11 \ge 0$.

Phương trình (1) tương đương với

$$(3(5 - x) + 2)\sqrt{5 - x} = (3(4 - y) + 2)\sqrt{4 - y}. \tag{3}$$

Xét hàm $f(t) = (3t + 2)\sqrt{t}$ với $t \ge 0$, ta có

$$f'(t) = 3\sqrt{t} + \frac{3t + 2}{2\sqrt{t}} > 0, \quad \forall t > 0.$$

Kết hợp với (3) ta có

$$f(5 - x) = f(4 - y) \Leftrightarrow 5 - x = 4 - y \Leftrightarrow y = x - 1.$$

Thay vào PT (2) của hệ, ta được

$$2\sqrt{3x + 4} + 3\sqrt{5x + 9} = x^2 + 6x + 13, \quad \text{với } x \ge -\frac{4}{3}$$

$$\Leftrightarrow \left(2\sqrt{3x + 4} - 2(x + 2)\right) + \left(3\sqrt{5x + 9} - 3(x + 3)\right) = x^2 + x$$

$$\Leftrightarrow \frac{-2x(x + 1)}{\sqrt{3x + 4} + (x + 2)} + \frac{-3x(x + 1)}{\sqrt{5x + 9} + (x + 3)} = x(x + 1)$$

$$\Leftrightarrow x(x + 1)\left(\frac{2}{\sqrt{3x + 4} + (x + 2)} + \frac{3}{\sqrt{5x + 9} + (x + 3)} + 1\right) = 0$$

$$\Leftrightarrow x = 0 \text{ hoặc } x = -1 \quad \left(\text{vì } \frac{2}{\sqrt{3x + 4} + (x + 2)} + \frac{3}{\sqrt{5x + 9} + (x + 3)} + 1 > 1\right).$$

- Với $x = 0$ thì $y = -1$.
- Với $x = -1$ thì $y = -2$.

Thử lại ta thấy tập nghiệm của HPT đã cho là $(x; y) \in \{(0; -1); (-1; -2)\}$. $\blacksquare$

**Nhận xét.** Bài toán này có rất nhiều bạn tham gia và đa số cho lời giải đúng. Một số bạn sử dụng đạo hàm cấp 2 để đánh giá số nghiệm tối đa của hệ phương trình đã cho, từ đó nhẩm và kết luận nghiệm. *(Tòa soạn biểu dương các bạn có lời giải gọn đến từ Cà Mau, Quảng Ngãi, Đồng Tháp, Hậu Giang, Nghệ An, Thái Bình và Phú Thọ.)*
*Nguyễn Thanh Hồng*

## Bài T8/412

*Chứng minh bất đẳng thức sau đúng với mọi tam giác $ABC$:*

$$\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} \ge 24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

**Lời giải.** Ta có

$$\cos\frac{A - B}{2} - \cos\frac{A + B}{2} = 2\sin\frac{A}{2}\sin\frac{B}{2} \quad \text{và} \quad \cos\frac{A + B}{2} = \sin\frac{C}{2}$$

nên $\cos\frac{A - B}{2} = \sin\frac{C}{2} + 2\sin\frac{A}{2}\sin\frac{B}{2}$.

Áp dụng bất đẳng thức quen thuộc $(a + b)^2 \ge 4ab$, ta được

$$\cos^2\frac{A - B}{2} = \left(\sin\frac{C}{2} + 2\sin\frac{A}{2}\sin\frac{B}{2}\right)^2 \ge 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \tag{1}$$

Tương tự

$$\cos^2\frac{B - C}{2} \ge 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}, \tag{2}$$

$$\cos^2\frac{C - A}{2} \ge 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \tag{3}$$

Từ (1), (2) và (3) ta được

$$\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} \ge 24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \quad \text{(đpcm)}.$$

Dấu đẳng thức xảy ra khi và chỉ khi

$$\cos^2\frac{A - B}{2} = \cos^2\frac{B - C}{2} = \cos^2\frac{C - A}{2} = 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \Leftrightarrow A = B = C \text{ (tam giác } ABC \text{ đều)}. \quad \blacksquare$$

**Nhận xét.** 1) Có thể chứng minh BĐT (1) bằng cách biến đổi

$$\cos^2\frac{A - B}{2} - 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \left(\cos\frac{A - B}{2} - 2\cos\frac{A + B}{2}\right)^2 \ge 0.$$

Một số bạn đã sử dụng hệ thức $\cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$ để chứng minh BĐT (1), làm như vậy dài và phức tạp.
2) *(Tòa soạn biểu dương các bạn có lời giải tốt đến từ Thái Bình, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Trị, Thừa Thiên Huế, Đồng Nai, Lâm Đồng và Tiền Giang.)*
*Nguyễn Anh Dũng*

## Bài T9/412

*Cho hai đường tròn $(C_1), (C_2)$ sao cho tâm $O$ của $(C_2)$ nằm trên $(C_1)$. Gọi $C, D$ là hai giao điểm của $(C_1)$ và $(C_2)$. Gọi $A$ là điểm nằm trên $(C_1)$, $B$ là điểm nằm trên $(C_2)$ sao cho $AC$ tiếp xúc với $(C_2)$ tại $C$ và $BC$ tiếp xúc với $(C_1)$ tại $C$. Đường thẳng chứa đoạn $AB$ lần nữa cắt $(C_2)$ tại $E$ và $(C_1)$ tại $F$. Đường thẳng $CE$ cắt $(C_1)$ lần nữa tại $G$, $CF$ cắt $GD$ tại $H$. Chứng minh rằng giao điểm của $GO$ và $EH$ là tâm đường tròn ngoại tiếp tam giác $DEF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/412">
  <figcaption>Hình vẽ minh họa Bài T9/412</figcaption>
</figure>

**Lời giải.** Vì $CA, CB$ theo thứ tự tiếp xúc với $(C_2), (C_1)$ nên

$$\widehat{CEF} = \widehat{ECA} + \widehat{EAC} = \widehat{CBE} + \widehat{FCB} = \widehat{CFE}.$$

Do đó $CE = CF$. (1)

Ta thấy $\widehat{CEF} = \widehat{CFE}$ (chứng minh trên) $= \widehat{CFA} = \widehat{COA} = \widehat{DOA}$ (vì $AO$ là trung trực của $CD$) $= \widehat{DFA}$. Do đó $FD \parallel CG$.

Từ đó tứ giác $FCGD$ là hình thang cân. Có nghĩa là $CF = GD$ và $CH = GH$. (2)

Gọi $I$ là tâm của đường tròn $(C_1)$. Vì $AC$ tiếp xúc với $(C_2)$ nên $\widehat{ACO} = 90^\circ$. Do đó $I$ là trung điểm của $AO$. Suy ra $IO$ là đường trung trực của $CD$.

Ta thấy $\widehat{DEG} = \widehat{DBC}$ (vì tứ giác $EDBC$ nội tiếp) $= \frac{1}{2}\widehat{DOC} = \widehat{AOC}$ (vì $AO$ là đường trung trực của $DC$).

Mặt khác $\widehat{DGE} = \widehat{DGC} = \frac{1}{2}\widehat{DIC} = \widehat{OIC}$ (vì $IO$ là đường trung trực của $DC$). Suy ra $\triangle GED \backsim \triangle ICO$.

Kết hợp với $IO = IC$, ta có $GD = GE$. (3)

Từ (1), (2) và (3) suy ra $CE = GE$.

Từ (2) suy ra $EH$ là đường trung trực của $GC$. Do $FCGD$ là hình thang cân nên $EH$ là đường trung trực của $DF$. (4)

Vì $AO$ là đường trung trực của $CD$ nên $O$ là trung điểm của cung $\stackrel{\frown}{CD}$. Do đó $GO$ là phân giác của góc $\widehat{CGD}$.

Từ (3) suy ra $GO$ là đường trung trực của $ED$. (5)

Từ (4) và (5) suy ra đpcm. $\blacksquare$

**Nhận xét.** 1) Đây là bài toán cơ bản, nhiều bạn tham gia giải và cùng cho lời giải đúng.
2) *(Tòa soạn biểu dương các bạn có lời giải tốt đến từ Phú Thọ, Nam Định, Thái Bình, Nghệ An, Quảng Trị, Quảng Nam, Bình Định, Đồng Nai và Hà Nội.)*
*Nguyễn Minh Hà*

## Bài T10/412

*Cho $n$ số dương $a_1, a_2, \dots, a_n$ thỏa mãn điều kiện*

$$a_1^2 + a_2^2 + \dots + a_k^2 \le \frac{k(2k - 1)(2k + 1)}{3}$$

*với mọi $k = 1, 2, \dots, n$. Tìm giá trị lớn nhất của biểu thức $P = a_1 + 2a_2 + \dots + na_n$.*

**Lời giải.** *(Theo bạn Lê Hoàng Hiệp, 11A1, THPT Thái Hòa, Nghệ An).*

**Bổ đề.** *Cho $2n$ số thực dương $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thỏa mãn đồng thời hai điều kiện:*
*1) $b_i \le b_{i+1}$, $i = 1, 2, \dots, n - 1$.*
*2) $\sum_{i=1}^{k} a_i^2 \le \sum_{i=1}^{k} b_i^2$ với mọi $k = 1, 2, \dots, n$.*
*Khi đó $\sum_{i=1}^{n} a_i \le \sum_{i=1}^{n} b_i$.*

*Chứng minh.* Áp dụng BĐT Cauchy–Schwarz

$$(a_1 + a_2 + \dots + a_n)^2 \le \left(\sum_{i=1}^{n} \frac{a_i^2}{b_i}\right)\left(\sum_{i=1}^{n} b_i\right).$$

Do vậy ta chỉ cần chứng minh $\sum_{i=1}^{n} \frac{a_i^2}{b_i} \le \sum_{i=1}^{n} b_i$.

Đặt $A_k = \sum_{i=1}^{k} a_i^2$, $B_k = \sum_{i=1}^{k} b_i^2$ (quy ước $A_0 = B_0 = 0$). Theo giả thiết $A_k \le B_k$ với mọi $k = 1, 2, \dots, n$. Ta có

$$\sum_{i=1}^{n} \frac{a_i^2}{b_i} = \sum_{i=1}^{n} \frac{1}{b_i}(A_i - A_{i-1}) = \sum_{i=1}^{n-1} \left(\frac{1}{b_i} - \frac{1}{b_{i+1}}\right)A_i + \frac{A_n}{b_n}$$

$$\le \sum_{i=1}^{n-1} \left(\frac{1}{b_i} - \frac{1}{b_{i+1}}\right)B_i + \frac{B_n}{b_n} = \sum_{i=1}^{n} \frac{1}{b_i}(B_i - B_{i-1}) = \sum_{i=1}^{n} b_i.$$

Vậy bổ đề được chứng minh. Chú ý rằng

$$\sum_{i=1}^{k} (2i - 1)^2 = \frac{k(2k - 1)(2k + 1)}{3}$$

nên áp dụng bổ đề với $b_i = 2i - 1$ ($i = 1, 2, \dots, n$) ta có

$$\sum_{i=1}^{n} a_i \le \sum_{i=1}^{n} (2i - 1) = n^2.$$

Trở lại bài toán. Ta có

$$P + \frac{n(n + 1)}{2} = \sum_{i=1}^{n} (a_k + 1)k \quad \left(\text{do } \sum_{k=1}^{n} k = \frac{n(n + 1)}{2}\right).$$

Do đó từ BĐT Cauchy–Schwarz ta có

$$\left(P + \frac{n(n + 1)}{2}\right)^2 \le \left(\sum_{k=1}^{n} k^2\right)\sum_{k=1}^{n} (a_k + 1)^2 = \frac{n(n + 1)(2n + 1)}{6}\left(\sum_{k=1}^{n} a_k^2 + 2\sum_{k=1}^{n} a_k + n\right)$$

$$\le \frac{n(n + 1)(2n + 1)}{6}\left(\frac{n(2n - 1)(2n + 1)}{3} + 2n^2 + n\right) = \frac{1}{9}\left(n(n + 1)(2n + 1)\right)^2.$$

Từ đó $P \le \frac{n(n + 1)(4n - 1)}{6}$. Dấu bằng xảy ra khi $a_k = 2k - 1$, với mọi $k = 1, 2, \dots, n$. $\blacksquare$

**Nhận xét.** 1) Đây là một bài toán khó nếu không biết sử dụng bổ đề đã nêu (nhiều bạn học sinh chuyên toán đã biết bổ đề này, tuy nhiên trong lời giải vẫn cần phải nêu lại phép chứng minh).
2) *(Tòa soạn biểu dương các bạn có lời giải tốt đến từ Bắc Ninh, Nghệ An, Hà Nội, Cần Thơ và Hà Tĩnh.)*
*Đặng Hùng Thắng*

## Bài T11/412

*Cho dãy số $(x_n)$ được xác định bởi $x_n = 2n + a\sqrt[3]{8n^3 + 1}$, $\forall n = 1, 2, \dots$, ở đây $a$ là tham số thực.*
*a) Tìm $a$ sao cho dãy số đã cho có giới hạn hữu hạn.*
*b) Tìm $a$ sao cho dãy số $(x_n)$ là dãy số tăng (kể từ số hạng nào đó).*

**Lời giải.** a) Ta có $x_n = (a + 1)2n + a \cdot y_n$, trong đó

$$y_n = \sqrt[3]{8n^3 + 1} - 2n = \frac{8n^3 + 1 - (2n)^3}{\sqrt[3]{(8n^3 + 1)^2} + 2n\sqrt[3]{8n^3 + 1} + 4n^2} \to 0 \quad \text{khi } n \to +\infty. \tag{1}$$

Do đó tồn tại giới hạn hữu hạn $\lim_{n \to +\infty} x_n$ khi và chỉ khi $a = -1$.

b) Từ lí luận ở phần a) ta suy ra

$$\lim_{n \to +\infty} x_n = \begin{cases} +\infty & \text{nếu } a > -1 \\ 0 & \text{nếu } a = -1 \\ -\infty & \text{nếu } a < -1. \end{cases}$$

Bởi vậy điều kiện cần để tồn tại $m \in \mathbb{N}^*$ sao cho $x_m < x_{m+1} < x_{m+2} < \dots$ là $a \ge -1$.

Ta chứng minh $a \ge -1$ là điều kiện đủ để có kết luận trên. Thật vậy với $a \ge -1$:

$$x_{n+1} - x_n = 2(n + 1) + a\sqrt[3]{8(n + 1)^3 + 1} - 2n - a\sqrt[3]{8n^3 + 1}$$

$$= 2 + a\left(\sqrt[3]{8(n + 1)^3 + 1} - \sqrt[3]{8n^3 + 1}\right)$$

$$\ge 2 - \left(\sqrt[3]{8(n + 1)^3 + 1} - \sqrt[3]{8n^3 + 1}\right) = 2 + \sqrt[3]{8n^3 + 1} - \sqrt[3]{8(n + 1)^3 + 1} > 0,$$

vì

$$\left(2 + \sqrt[3]{8n^3 + 1}\right)^3 = 8 + 12\sqrt[3]{8n^3 + 1} + 6\left(\sqrt[3]{8n^3 + 1}\right)^2 + 8n^3 + 1$$

$$> 8 + 12 \cdot 2n + 6(2n)^2 + 8n^3 + 1 = 8(1 + 3n + 3n^2 + n^3) + 1 = 8(n + 1)^3 + 1.$$

Suy ra $x_1 < x_2 < x_3 < \dots$

Vậy dãy số $(x_n)$ là dãy số tăng kể từ số hạng nào đó khi và chỉ khi $a \ge -1$ và trong trường hợp đó $(x_n)$ là dãy số tăng ngay từ số $x_1$. $\blacksquare$

**Nhận xét.** Rất nhiều bạn nhầm lẫn trong lí luận cho phần cuối của bài toán. Chỉ có hai bạn có lời giải đúng: Phạm Tuấn Anh (Quảng Nam) và Hoàng Công Đức (TP. Cần Thơ).
*Nguyễn Minh Đức*

## Bài T12/412

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^3 + y^3) = x^2 f(x) + y^2 f(y) \tag{1}$$

*với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** *(Theo đa số các bạn).* Từ (1) cho $y = 0$, ta được

$$f(x^3) = x^2 f(x), \quad \forall x \in \mathbb{R}. \tag{2}$$

Từ đó suy ra $f(x^3 + y^3) = f(x^3) + f(y^3), \forall x, y \in \mathbb{R}$, hay

$$f(x + y) = f(x) + f(y), \quad \forall x, y \in \mathbb{R}. \tag{3}$$

Từ (3) cho $x = 0, y = 0$, ta được $f(0) = 0$ và vì vậy

$$f(-x) = -f(x), \quad \forall x \in \mathbb{R}. \tag{4}$$

Bằng phương pháp quy nạp toán học, ta thu được $f(nx) = nf(x), \forall n \in \mathbb{Z}$.

Sử dụng hệ thức $(x + 1)^3 + (x - 1)^3 = 2x^3 + 6x$ và (2) thu được

$$f\left((x + 1)^3 + (x - 1)^3\right) = f(2x^3 + 6x) = 2f(x^3) + 6f(x) = 2x^2 f(x) + 6f(x), \quad \forall x \in \mathbb{R}. \tag{5}$$

Mặt khác, sử dụng (2), (3) và (4) ta có

$$f\left((x + 1)^3 + (x - 1)^3\right) = f\left((x + 1)^3\right) + f\left((x - 1)^3\right) = (x + 1)^2 f(x + 1) + (x - 1)^2 f(x - 1)$$

$$= (x + 1)^2\left(f(x) + f(1)\right) + (x - 1)^2\left(f(x) + f(-1)\right) = (2x^2 + 2)f(x) + 4xf(1), \quad \forall x \in \mathbb{R}. \tag{6}$$

Từ (5) và (6) suy ra $f(x) = xf(1)$ hay $f(x) = ax$, $a \in \mathbb{R}$ tùy ý.

Thử lại, ta thấy hàm số này thỏa mãn điều kiện bài ra.

**Kết luận.** Vậy hàm số cần tìm là $f(x) = ax$, $a \in \mathbb{R}$ tùy ý. $\blacksquare$

**Nhận xét.** Đây là dạng toán quen biết về phương trình hàm nên có số lượng lớn các bài giải gửi đến Tòa soạn. Các bạn đều có lời giải đúng và cách giải tương tự như cách đã trình bày trên đây. Một số bạn sử dụng các đẳng thức khác như $(x + 1)^3 - x^3 = 3x^2 + 3x + 1$ và $x^3 - (x - 1)^3 = 3x^2 - 3x + 1 \dots$ để thiết lập hệ thức $f(x) = xf(1)$.
*Nguyễn Văn Mậu*

## Bài L1/412

*Đường kính góc của Mặt Trời nhìn từ Trái Đất là $\alpha = 10^{-2}\,\text{rad}$. Xác định tỉ số mật độ trung bình (khối lượng riêng) của Trái Đất và Mặt Trời. Cho biết độ dài năm của Trái Đất là $T = 10^7\pi\,(\text{s})$, gia tốc trọng trường của Trái Đất là $g = 9{,}8\,\text{m/s}^2$, mà bán kính Trái Đất là $R_1 = 6400\,\text{km}$.*

**Lời giải.** Khi Trái Đất quay quanh Mặt Trời thì chịu lực hấp dẫn $F = G\frac{MM_1}{L^2}$ trong đó $M, M_1$ lần lượt là khối lượng Mặt Trời và Trái Đất. Lực này truyền cho Trái Đất một gia tốc hướng tâm $a = \omega^2 L = \frac{4\pi^2}{T^2}L$.

Từ định luật II Newton ta có

$$G\frac{MM_1}{L^2} = M_1\frac{4\pi^2}{T^2}L. \tag{1}$$

Thay $\frac{GM_1}{R_1^2} = g$ vào (1) ta được

$$\frac{M_1}{M} = \frac{gR_1^2 T^2}{4\pi^2 L^3}. \tag{2}$$

Thay $M_1 = \frac{4}{3}\pi R_1^3 D_1$; $M = \frac{4}{3}\pi R^3 D$ vào (2) ta được

$$\frac{D_1}{D} = \frac{gT^2}{32\pi^2 R_1}\left(\frac{2R}{L}\right)^3. \tag{3}$$

Thay $\frac{2R}{L} = \alpha$ vào (3) ta được

$$\frac{D_1}{D} = \frac{gT^2 \alpha^3}{32\pi^2 R_1}.$$

Thay số ta tính được $\frac{D_1}{D} \approx 4{,}79$. $\blacksquare$

**Nhận xét.** *(Tòa soạn biểu dương các bạn có lời giải đúng đến từ Thái Bình, Nam Định, Hà Nam, Nghệ An và Tiền Giang.)*
*Nguyễn Xuân Quang*

## Bài L2/412

*Một nguồn điện có suất điện động $\mathcal{E} = 9\,\text{V}$ và điện trở trong $r = 0{,}5\,\Omega$ được dùng để thắp sáng một bóng đèn ghi $6\,\text{V} - 6\,\text{W}$ ở mạch ngoài. Để bóng đèn sáng bình thường, người ta phải mắc bóng đèn với một biến trở có con chạy. Tìm các cách mắc bóng đèn với biến trở (vẽ hình) và nêu cách chọn giá trị của biến trở ứng với mỗi cách mắc. Cách mắc đèn nào là có lợi nhất?*

**Lời giải.** Có 6 cách mắc (tương ứng với các hình 1, 2, 3, 4, 5, 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h1.svg' | relative_url }}" alt="Hình 1 — Cách mắc 1">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h2.svg' | relative_url }}" alt="Hình 2 — Cách mắc 2">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h3.svg' | relative_url }}" alt="Hình 3 — Cách mắc 3">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h4.svg' | relative_url }}" alt="Hình 4 — Cách mắc 4">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h5.svg' | relative_url }}" alt="Hình 5 — Cách mắc 5">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-10-l2-h6.svg' | relative_url }}" alt="Hình 6 — Cách mắc 6">
  <figcaption>Hình 6</figcaption>
</figure>

- **Cách 1** (hình 1). Dễ dàng tính được $R_{AC} = 2{,}5\,(\Omega)$, do đó điện trở toàn phần của biến trở là $R \ge 2{,}5\,(\Omega)$.
- **Cách 2** (hình 2). Dễ dàng tính được $R_{AC} = 1{,}2\,(\Omega)$, do đó điện trở toàn phần của biến trở là $R \ge 1{,}2\,(\Omega)$.
- **Cách 3** (hình 3). Ta chọn biến trở có điện trở toàn phần $R = R_1 + R_2$ và con chạy $C$ ở vị trí chia biến trở thành các phần thỏa mãn điều kiện $R_1 \ge 1{,}2\,(\Omega)$ (1) và $R_2 = \frac{2{,}5R_1 - 3}{6 + R_1}\,(\Omega)$. Cho $R_1$ một giá trị nào đó thỏa mãn (1), ta tìm được giá trị $R_2$ tương ứng. Ví dụ cho $R_1 = 2\,(\Omega) \Rightarrow R_2 = 0{,}25\,(\Omega)$ và $R = 2{,}25\,(\Omega)$.
- **Cách 4** (hình 4). Tương tự cách 1, nhưng ở đây ta chọn biến trở có con chạy $C$ nằm ở vị trí chia biến trở thành các phần thỏa mãn điều kiện $R_{\text{tđ}} = \frac{R_1 R_2}{R_1 + R_2} = 2{,}5\,(\Omega)$. Cho $R_1$ một giá trị nào đó ta tìm được giá trị $R_2$ tương ứng. Điện trở toàn phần của biến trở là $R = R_1 + R_2$. Ví dụ cho $R_1 = 5\,(\Omega) \Rightarrow R_2 = 5\,(\Omega)$ và $R = 10\,(\Omega)$.
- **Cách 5** (hình 5). Tương tự cách 2, nhưng ở đây ta chọn biến trở có con chạy $C$ nằm ở vị trí chia biến trở thành các phần thỏa mãn điều kiện $R_{\text{tđ}} = \frac{R_1 R_2}{R_1 + R_2} = 1{,}2\,(\Omega)$. Cho $R_1$ một giá trị nào đó ta tìm được giá trị $R_2$ tương ứng. Điện trở toàn phần của biến trở là $R = R_1 + R_2$. Ví dụ cho $R_1 = 2{,}4\,(\Omega) \Rightarrow R_2 = 2{,}4\,(\Omega)$ và $R = 4{,}8\,(\Omega)$.
- **Cách 6** (hình 6). Ta chọn biến trở có con chạy $C$ nằm ở vị trí chia biến trở thành các phần thỏa mãn điều kiện $0 \le R_2 < 2{,}5\,(\Omega)$ (2) và $R_1 = \frac{R_2 + 6}{5 - 2R_2}\,(\Omega)$. Cho $R_2$ một giá trị nào đó trong khoảng (2), ta tìm được giá trị $R_1$ tương ứng. Điện trở toàn phần của biến trở là $R = R_1 + R_2$. Ví dụ cho $R_2 = 2\,(\Omega) \Rightarrow R_1 = 8\,(\Omega)$ và $R = 10\,(\Omega)$.

*Cách mắc đèn có lợi nhất khi tổng công suất tiêu thụ trên biến trở và trong nguồn điện là nhỏ nhất. Dễ dàng thấy rằng mắc theo cách 1 có lợi nhất.* $\blacksquare$

**Nhận xét.** *(Tòa soạn biểu dương các bạn có lời giải khá tốt đến từ Hà Nam, Nam Định, Thái Bình, Nghệ An và Quảng Bình.)*
*Nguyễn Văn Thuận*
