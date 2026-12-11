---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 348)"
slug: "11-giai-bai-ky-truoc-348"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 352
month: "10"
year: 2006
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/352/11-giai-bai-ky-truoc-348/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/348

*Tìm tất cả các số có bốn chữ số $\overline{abcd}$ thỏa mãn điều kiện*
$$\overline{abcd} = a^2 + 2b^2 + 3c^2 + 4d^2 + 2006. \qquad (1)$$

**Lời giải.** Từ điều kiện $(1)$ suy ra $a \ge 2$. Mặt khác, vì $b, c, d$ đều không lớn hơn $9$ nên
$$\overline{abcd} \le 2006 + 9^2(1 + 2 + 3 + 4)$$
hay $\overline{abcd} \le 2816$, suy ra $a = 2$.

Thay $a = 2$ vào $(1)$ được
$$\overline{bcd} = 2b^2 + 3c^2 + 4d^2 + 10. \qquad (2)$$
Lập luận như trên từ $(2)$ có $\overline{bcd} \le 9^2(2 + 3 + 4) + 10$ hay $\overline{bcd} \le 739$, suy ra $b \le 7$.

- Nếu $b = 7$ thì từ $(2)$ có
$$\overline{7cd} = 3c^2 + 4d^2 + 108. \qquad (3)$$
Vế phải của $(3)$ không lớn hơn $9^2 \cdot 7 + 108 = 675$, điều này mâu thuẫn.
- Nếu $b = 6$ thì từ $(2)$ có
$$\overline{6cd} = 3c^2 + 4d^2 + 82. \qquad (4)$$
Vế phải của $(4)$ không lớn hơn $9^2 \cdot 7 + 82 = 649$, suy ra $c \le 4$, lúc đó vế phải của $(4)$ không lớn hơn $3 \cdot 4^2 + 4 \cdot 9^2 + 82 = 454$, điều này mâu thuẫn.

Từ đây về sau ta thường gặp biểu thức $3c^2 + 4d^2 - 10c - d = c(3c - 10) + d(4d - 1)$, nên để tiện kiểm tra kết quả tính toán ta lập các bảng như sau:

| $c$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $c(3c - 10)$ | $0$ | $-7$ | $-8$ | $-3$ | $8$ | $25$ | $48$ | $77$ | $112$ | $153$ |

| $d$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $d(4d - 1)$ | $0$ | $3$ | $14$ | $33$ | $60$ | $95$ | $138$ | $189$ | $248$ | $315$ |

*Nhận xét:* Từ $(2)$ dễ thấy $c, d$ cùng chẵn hoặc cùng lẻ.

- Nếu $b = 5$ thì từ $(2)$ có
$$3c^2 + 4d^2 - 10c - d = 440. \qquad (5)$$
Với $d \le 7$ thì $3c^2 \ge 244$, nhưng điều này không xảy ra với $c \le 9$; vì vậy chỉ thay $d$ bằng $8$ hoặc $9$ vào $(5)$ rồi sử dụng nhận xét và hai bảng trên, dẫn đến $(5)$ vô nghiệm.
- Nếu $b$ bằng $4, 3, 0$ lập luận như trên đều dẫn đến vô nghiệm.
- Nếu $b = 2$ thì từ $(2)$ có $3c^2 + 4d^2 - 10c - d = 182$. Lập luận như trên được nghiệm $d = 7, c = 1$.
- Nếu $b = 1$ thì từ $(2)$ có $3c^2 + 4d^2 - 10c - d = 88$. Lập luận như trên được nghiệm $d = 5, c = 1$.

Vậy bài toán có hai nghiệm là $\overline{abcd}$ bằng $2217$ và $2115$. $\square$

*Nhận xét.* Khi giải bài này cần biết sơ bộ đánh giá các giá trị $a = 2$ và $b \le 7$ để đỡ tính toán. Bạn *Nguyễn Bảo Nhi* (lớp 6, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa) giải tốt bài này. — *Việt Hải*

## Bài T2/348

*Cho tam giác $ABC$ vuông tại $A$. Trên cạnh $AC$ lấy điểm $E$ sao cho $\widehat{EBC} = 2\widehat{ABE}$. Trên tia $BE$ lấy điểm $M$ sao cho $EM = BC$. Hãy so sánh số đo các góc $\widehat{MBC}$ và $\widehat{BMC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t2-348.svg' | relative_url }}" alt="Hình vẽ giải bài T2/348">
  <figcaption>Hình vẽ bài T2/348</figcaption>
</figure>

**Lời giải.** Dễ thấy $BE < BC < BM$. Trên tia $BE$ lấy điểm $K$ sao cho $BK = BC$ ($K \in EM$). Ta có
$$\widehat{BCK} = \widehat{BKC} = \frac{180^\circ - \widehat{KBC}}{2} = 90^\circ - \widehat{ABE} = \widehat{AEB} = \widehat{KEC},$$
suy ra $\triangle CEK$ cân tại $C$, do đó $CE = CK$ và $\widehat{CEB} = \widehat{CKM}$. Mặt khác, theo cách dựng điểm $K$ ta có $BK = EM \Rightarrow BE = KM$, suy ra $\triangle CEB = \triangle CKM$ (c.g.c). Vậy $\widehat{MBC} = \widehat{BMC}$. $\square$

*Nhận xét.* 1) Bài toán này tương đối dễ và có nhiều cách giải. Xin nêu thêm hai hướng giải mà đa số các bạn đã làm:
- *Cách 2.* Kẻ $MH \perp AC$ ($H \in AC$), $MH$ cắt tia phân giác của góc $EBC$ tại $I$, ta chứng minh được $IE = IC$, suy ra tam giác $MEC$ cân tại $M$.
- *Cách 3.* Trên tia đối của tia $AB$ lấy điểm $D$ sao cho $AD = AB$. Trên tia đối của tia $ED$ lấy điểm $N$ sao cho $EN = EM$. Đặt $\widehat{ABE} = x$, $\widehat{EBC} = 2x$ rồi chứng minh $\widehat{BMC} = 2x$.

2) Các bạn có lời giải ngắn gọn, chính xác thuộc các tỉnh, thành phố: Bắc Ninh, Phú Thọ, Hà Tây, Hà Nội, Hải Phòng, Quảng Ninh, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh, Trà Vinh. — *Nguyễn Xuân Bình*

## Bài T3/348

*Giải phương trình*
$$\frac{1}{4x - 2006} + \frac{1}{5x + 2004} = \frac{1}{15x - 2007} - \frac{1}{6x - 2005}.$$

**Lời giải.** Điều kiện $x \ne \dfrac{1003}{2}$; $x \ne -\dfrac{2004}{5}$; $x \ne \dfrac{669}{5}$; $x \ne \dfrac{2005}{6}$.

Nhận thấy $(4x - 2006) + (5x + 2004) + (6x - 2005) = 15x - 2007$, điều đó gợi cho ta đặt:
$$a = 4x - 2006; \quad b = 5x + 2004; \quad c = 6x - 2005. \qquad (1)$$
Thay vào phương trình ban đầu được
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{a + b + c}.$$
Ta biến đổi hệ thức trên như sau:
$$\begin{aligned}
\frac{a + b}{ab} + \frac{a + b}{c(a + b + c)} &= 0 \\
(a + b)\bigl[c(a + b + c) + ab\bigr] &= 0 \\
(a + b)(b + c)(c + a) &= 0.
\end{aligned}$$
Từ đó $a + b = 0$ hoặc $b + c = 0$ hoặc $c + a = 0$, thay vào $(1)$ ta được phương trình có ba nghiệm là $\dfrac{2}{9}$; $\dfrac{1}{11}$; $\dfrac{4011}{10}$. $\square$

*Nhận xét.* 1) Bản chất lời giải là nhận thấy phương trình có thể quy về dạng $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c}$ và từ đó phân tích thành tích $(a + b)(b + c)(c + a) = 0$. Một số bạn có cách trình bày khác, song thực chất vẫn là biến đổi phương trình về dạng tích như trên.
2) Nhiều bạn ở các tỉnh, thành phố (Hòa Bình, Bắc Ninh, Hà Nội, Hải Dương, Nam Định, Hưng Yên, Thái Bình, Hải Phòng, Nghệ An, Quảng Trị, Quảng Ngãi, Bình Thuận, Đắk Lắk, Sóc Trăng, TP. Hồ Chí Minh, Kiên Giang) có lời giải tốt. — *Nguyễn Anh Dũng*

## Bài T4/348

*Chứng minh rằng*
$$a(b + c) + b(c + a) + c(a + b) + 2\left(\frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2}\right) \ge 6 \qquad (1)$$
*trong đó $a, b, c$ là các số không nhỏ hơn $1$.*

**Lời giải.** Đặt vế trái của $(1)$ là $A$. Ta sẽ chứng minh kết quả «mạnh» hơn là $A \ge 9$.

**Cách 1.** Từ $a \ge 1, b \ge 1, c \ge 1$ có $a^2 \ge 1, b^2 \ge 1, c^2 \ge 1$
$$\Rightarrow \frac{1}{1 + a^2} \ge \frac{1}{2a^2}, \quad \frac{1}{1 + b^2} \ge \frac{1}{2b^2}, \quad \frac{1}{1 + c^2} \ge \frac{1}{2c^2}. \qquad (2)$$
Do $(2)$ và bất đẳng thức Cauchy, ta có
$$A \ge ab + ac + bc + ba + ca + cb + \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge 9\sqrt[9]{\frac{a^4 b^4 c^4}{a^2 b^2 c^2}} = 9\sqrt[9]{a^2 b^2 c^2} \ge 9.$$
Dấu «$=$» xảy ra $\Leftrightarrow a = b = c = 1$.

**Cách 2.** Từ $a \ge 1, b \ge 1, c \ge 1$, suy ra
$$a(b + c) + b(c + a) + c(a + b) = 2(ab + bc + ca) \ge 2(a + b + c) \ge a + b + c + 3.$$
Ta có $1 + a^2 \ge 2a \Rightarrow a \ge \dfrac{2a^2}{1 + a^2}$. Tương tự $b \ge \dfrac{2b^2}{1 + b^2}$; $c \ge \dfrac{2c^2}{1 + c^2}$.

Do đó
$$a(b + c) + b(c + a) + c(a + b) \ge 2\left(\frac{a^2}{1 + a^2} + \frac{b^2}{1 + b^2} + \frac{c^2}{1 + c^2}\right) + 3.$$
Vì vậy
$$A \ge 2\left(\frac{a^2}{1 + a^2} + \frac{1}{1 + a^2} + \frac{b^2}{1 + b^2} + \frac{1}{1 + b^2} + \frac{c^2}{1 + c^2} + \frac{1}{1 + c^2}\right) + 3 = 9.$$
Dấu «$=$» xảy ra $\Leftrightarrow a = b = c = 1$. $\square$

*Nhận xét.* 1) Đa số các bạn đã chứng minh bất đẳng thức «mạnh» hơn là $A \ge 9 > 6$ và chỉ ra dấu đẳng thức trong $(1)$ là không xảy ra.
2) Ngoài hai cách trình bày trên, còn nhiều hướng giải khác cũng được các bạn đưa ra và đều cho kết quả đúng. Chẳng hạn, có thể chứng minh bất đẳng thức $\dfrac{1}{1 + x^2} + \dfrac{1}{1 + y^2} \ge \dfrac{2}{1 + xy}$ rồi thay $(x, y)$ lần lượt bằng $(a, b); (b, c); (c, a)$. Nhiều bạn đã có những mở rộng bài toán đã cho như sau:
- Chứng minh rằng $2(a_1a_2 + a_2a_3 + \dots + a_na_1) + 2\left(\dfrac{1}{1 + a_1^2} + \dfrac{1}{1 + a_2^2} + \dots + \dfrac{1}{1 + a_n^2}\right) \ge 3n$, trong đó $a_i \ge 1$ với $i = 1, 2, \dots, n$.
- Cho $a_i, m$ là các số không nhỏ hơn $1$ ($i = 1, 2, \dots, n$). Chứng minh rằng $2(a_1^m a_2 + \dots + a_{n-1}^m a_n + a_n^m a_1) + (m + 1)\left(\dfrac{m}{m + a_1^{m+1}} + \dots + \dfrac{m}{m + a_n^{m+1}}\right) \ge n(m + 2)$.
3) Các bạn có lời giải tốt đến từ Hải Dương, Yên Bái, Nam Định, Thanh Hóa, Nghệ An, Kiên Giang. — *Trần Hữu Nam*

## Bài T5/348

*Tìm giá trị lớn nhất của biểu thức $P = 3xy + 3yz + 3zx - xyz$, trong đó $x, y, z$ là ba số dương thỏa mãn $x^3 + y^3 + z^3 = 3$.*

**Lời giải.** Áp dụng bất đẳng thức Cauchy cho ba số dương ta có
$$x^3 + 1 + 1 \ge 3x; \qquad y^3 + 1 + 1 \ge 3y; \qquad z^3 + 1 + 1 \ge 3z.$$
Suy ra $x^3 + y^3 + z^3 + 6 \ge 3(x + y + z)$. Do $x^3 + y^3 + z^3 = 3$ nên
$$0 < x + y + z \le 3. \qquad (1)$$
Lại có
$$x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx). \qquad (2)$$
Chú ý vế phải của $(2)$ không âm, từ $(1)$ và $(2)$ suy ra
$$1 - xyz \le x^2 + y^2 + z^2 - xy - yz - zx. \qquad (3)$$
Từ $(3)$ và $(1)$ dẫn đến
$$P \le x^2 + y^2 + z^2 + 2xy + 2yz + 2zx - 1 = (x + y + z)^2 - 1 \le 3^2 - 1 = 8$$
và $P = 8 \Leftrightarrow x = y = z = 1$.

Vậy giá trị lớn nhất của $P$ bằng $8$ đạt được khi $x = y = z = 1$. $\square$

*Nhận xét.* 1) Ngoài lời giải trên đây, nhiều bạn còn giải bằng cách sử dụng các bất đẳng thức Schur (đăng trong THTT số 348), bất đẳng thức Chebyshev, bất đẳng thức Bunhiacovski song dài hơn.
2) Có một số bạn khi biến đổi vẫn nhầm lẫn như: trừ hai bất đẳng thức cùng chiều cho kết quả là một bất đẳng thức cùng chiều (!) hoặc đánh giá $3xy + 3yz + 3zx \le 9$ có dấu bằng xảy ra khi $x = y = z = 1$ rồi thay vào $P$ để suy ra $P \le 9 - 1 = 8$ (!).
3) Các bạn có lời giải tốt đến từ Vĩnh Phúc, Nam Định, Hưng Yên, Hà Tĩnh, Nghệ An, Thanh Hóa, Quảng Bình, Đà Nẵng, Kiên Giang. — *Phạm Thị Bạch Ngọc*

## Bài T6/348

*Cho tam giác $ABC$. $P$ là điểm nằm trên đường thẳng $BC$. Trên tia đối của tia $AP$ lấy điểm $D$ sao cho $AD = \dfrac{BC}{2}$. Gọi $E$ và $F$ theo thứ tự là trung điểm của $DB$ và $DC$. Chứng minh rằng đường tròn đường kính $EF$ luôn đi qua một điểm cố định khi $P$ di động trên đường thẳng $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t6-348.svg' | relative_url }}" alt="Hình vẽ giải bài T6/348">
  <figcaption>Hình vẽ bài T6/348</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm của $BC$. Tứ giác $DEMF$ là hình bình hành do $EM, FM$ là hai đường trung bình của tam giác $DBC$, suy ra $DM$ và $EF$ cắt nhau tại trung điểm $O$ của mỗi đường.

Gọi $I$ là trung điểm của $AM$ thì $I$ cố định.

$OI$ là đường trung bình của tam giác $AMD$ nên
$$OI = \frac{1}{2}AD = \frac{1}{4}BC \quad \text{(giả thiết)}. \qquad (1)$$
Lại có $EF$ là đường trung bình của tam giác $DBC$ nên
$$EF = \frac{1}{2}BC. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $OI = \dfrac{1}{2}EF$. Vậy, đường tròn đường kính $EF$ (tâm $O$, bán kính $\dfrac{1}{4}BC$) luôn đi qua điểm cố định $I$ khi $P$ thay đổi trên đường thẳng $BC$. $\square$

*Nhận xét.* 1) Bạn *Nguyễn Duy Cương* (9A, THCS Tô Hiệu, Nghĩa Lộ, Yên Bái) có nhận xét là «Bài toán vẫn đúng nếu lấy $D$ thuộc tia $AP$ chứ không nhất thiết phải là tia đối của tia $AP$».
2) Bài toán trên có nhiều cách giải và đa số các bạn đều giải đúng. Tuy nhiên, một số bạn mắc sai lầm vì đã lập luận như sau: «Nếu tam giác $ABC$ có $M$ là trung điểm của $AB$, $N$ là điểm trên cạnh $AC$ sao cho $MN = \frac{1}{2}BC$ thì $MN$ là đường trung bình của tam giác $ABC$».
3) Ngoài bạn Cương, nhiều bạn ở Hà Tây, Quảng Ngãi, Đắk Lắk, Bắc Giang, Kiên Giang, Nghệ An, Thái Bình, Hải Phòng cũng có lời giải ngắn gọn. — *Phan Thị Minh Nguyệt*

## Bài T7/348

*Cho tam giác $ABC$ có $AB = AC = a$, đường cao $AH$. Vẽ đường tròn tâm $A$, bán kính $R$ với $R < a$. Từ $B, C$ lần lượt kẻ các tiếp tuyến $BM, CN$ ($M, N$ là các tiếp điểm) với đường tròn trên sao cho chúng không đối xứng với nhau qua $AH$. Gọi giao điểm của các đường thẳng $BM$ và $CN$ là $I$.*
*1) Tìm tập hợp điểm $I$ khi $R$ thay đổi.*
*2) Chứng minh rằng $IB \cdot IC = |a^2 - d^2|$ với $AI = d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t7-348.svg' | relative_url }}" alt="Hình vẽ giải bài T7/348">
  <figcaption>Hình vẽ bài T7/348</figcaption>
</figure>

**Lời giải.**

**1)** *Phần thuận:*
- Nếu $R < AH$ thì $A$ và $I$ nằm cùng phía đối với đường thẳng $BC$ (xem hình vẽ). Hai tam giác vuông $ABM$ và $ACN$ có $AB = AC$, $AM = AN$ nên $\triangle ABM = \triangle ACN$. Suy ra $\widehat{ABM} = \widehat{ACN}$. Do đó $I$ thuộc đường tròn ngoại tiếp $\triangle ABC$.
- Nếu $AH < R < a$ thì $A$ và $I$ nằm về hai phía của đường thẳng $BC$. Lúc đó $\triangle ABM = \triangle ACN$ và $\widehat{BIC} + \widehat{MAN} = 180^\circ$ suy ra $\widehat{BIC} + \widehat{BAC} = 180^\circ$ nên tứ giác $ABIC$ nội tiếp.

Tóm lại trong mọi trường hợp $I$ đều thuộc đường tròn ngoại tiếp $\triangle ABC$.

*Giới hạn:* Nếu $R = AH$ thì $I \equiv B$ hoặc $I \equiv C$ nhưng đây là trường hợp các tiếp tuyến $BM, CN$ đối xứng nhau qua $AH$. Vậy $I \ne B, I \ne C$. $I$ chỉ có thể trùng $A$ khi $R = 0$ tức là đường tròn suy biến thành điểm $A$. Vậy $I$ thuộc đường tròn ngoại tiếp $\triangle ABC$ trừ các điểm $B, C, A$.

*Phần đảo:* Lấy $I'$ bất kì thuộc đường tròn ngoại tiếp $\triangle ABC$ khác $B, C, A$. Ta phải chứng minh rằng $BI', CI'$ là hai tiếp tuyến của một đường tròn tâm $A$, bán kính $R < a$.
- Nếu $I'$ thuộc cung $\widehat{AC}$ không chứa $B$ thì $\widehat{AI'B} = \widehat{ACB}$, $\widehat{AI'x} = \widehat{ABC}$ (cùng bù với $\widehat{AI'C}$). Mà $\widehat{ACB} = \widehat{ABC}$ nên $\widehat{AI'B} = \widehat{AI'x}$. Kẻ $AM' \perp BI'$, $AN' \perp Cx$ thì $AM' = AN'$. Do đó đường tròn tâm $A$ bán kính $AM'$ tiếp xúc với $BI', CI'$. Đường tròn này có bán kính $AM' < AB = a$.
- Nếu $I'$ thuộc cung $\widehat{AB}$ không chứa $C$ hoặc cung $\widehat{BC}$ không chứa $A$ ta chứng minh tương tự.

*Kết luận:* Tập hợp điểm $I$ là đường tròn ngoại tiếp $\triangle ABC$ trừ các điểm $B, C, A$.

**2)** Giả sử đường tròn tâm $A$ bán kính $AB$ cắt đường thẳng $BI$ lần nữa tại $P$ và cắt đường thẳng $AI$ tại $E$ và $F$ ($E$ thuộc tia $AI$). Ta có $\triangle AIP = \triangle AIC$ (do đối xứng qua trục $AI$) nên $IC = IP$. Dễ thấy $\triangle IBF \backsim \triangle IEP$ suy ra $\dfrac{IB}{IF} = \dfrac{IE}{IP}$. Từ đó $IB \cdot IC = IB \cdot IP = IF \cdot IE$.

- Xét trường hợp $I$ thuộc cung $\widehat{BC}$ chứa $A$. Lúc đó $IB \cdot IC = IF \cdot IE = (AF + AI)(AE - AI) = (a + d)(a - d) = a^2 - d^2$.
- Xét trường hợp $I$ thuộc cung $\widehat{BC}$ không chứa $A$. Lúc đó $IB \cdot IC = IF \cdot IE = (AI + AF)(AI - AE) = (d + a)(d - a) = d^2 - a^2$.

Vậy $IB \cdot IC = |a^2 - d^2|$. $\square$

*Nhận xét.* 1) Nhiều bạn chưa làm đủ các bước của một bài quỹ tích.
2) Các bạn có lời giải tốt đến từ Phú Thọ, Hưng Yên, Bắc Giang, Vĩnh Phúc, Hà Nội, Hà Nam, Nam Định, Nghệ An, Hà Tĩnh, Đắk Lắk, Kiên Giang. — *Vũ Kim Thủy*

## Bài T8/348

*Cho $n$ số thực dương $a_1, a_2, \dots, a_n$ thỏa mãn điều kiện $\displaystyle\sum_{i=1}^k a_i \le \sum_{i=1}^k i(i + 1)$ với $k = 1, 2, \dots, n$. Chứng minh rằng*
$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} \ge \frac{n}{n + 1}.$$

**Lời giải.** *(Theo bạn Đặng Anh Tuấn, 11A2, chuyên ĐHSP Hà Nội).*

Ta chứng minh bài toán tổng quát hơn: *Cho $2n$ số thực dương $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thỏa mãn đồng thời hai điều kiện sau:*
1. $b_i \le b_{i+1}$ *với $i = 1, 2, \dots, n - 1$.*
2. $\displaystyle\sum_{i=1}^k a_i \le \sum_{i=1}^k b_i$ *với $k = 1, 2, \dots, n$.*

*Khi đó*
$$\sum_{i=1}^n \frac{1}{a_i} \ge \sum_{i=1}^n \frac{1}{b_i}. \qquad (1)$$

*Chứng minh $(1)$.* Áp dụng bất đẳng thức Bunhiacovski ta có
$$\left(\sum_{i=1}^n \frac{1}{a_i}\right)\left(\sum_{i=1}^n \frac{a_i}{b_i^2}\right) \ge \left(\sum_{i=1}^n \frac{1}{b_i}\right)^2.$$
Do đó ta chỉ cần chứng minh
$$\sum_{i=1}^n \frac{a_i}{b_i^2} \le \sum_{i=1}^n \frac{1}{b_i}. \qquad (2)$$
Đặt $B_k = \displaystyle\sum_{i=1}^k \frac{a_i}{b_i}$, $B_0 = 0$, ta có
$$\sum_{i=1}^n \frac{a_i}{b_i^2} = \sum_{i=1}^n \frac{1}{b_i}(B_i - B_{i-1}) = \sum_{i=1}^{n-1} \left(\frac{1}{b_i} - \frac{1}{b_{i+1}}\right) B_i + \frac{1}{b_n} B_n. \qquad (3)$$
Lại có
$$B_k = \sum_{i=1}^k \frac{a_i}{b_i} = \sum_{l=1}^{k-1} \left(\frac{1}{b_l} - \frac{1}{b_{l+1}}\right) A_l + \frac{A_k}{b_k}$$
ở đó $A_l = \displaystyle\sum_{i=1}^l a_i$. Vì $A_l \le \displaystyle\sum_{i=1}^l b_i$ nên đặt $S_l = \displaystyle\sum_{i=1}^l b_i$, ta có
$$B_k \le \sum_{l=1}^{k-1} \left(\frac{1}{b_l} - \frac{1}{b_{l+1}}\right) S_l + \frac{S_k}{b_k} = \sum_{i=1}^k \frac{b_i}{b_i} = k. \qquad (4)$$
Thành thử từ $(3)$ và $(4)$ ta được
$$\sum_{i=1}^n \frac{a_i}{b_i^2} \le \sum_{i=1}^{n-1} \left(\frac{1}{b_i} - \frac{1}{b_{i+1}}\right) i + \frac{n}{b_n} = \sum_{i=1}^n \frac{1}{b_i}.$$
Vậy $(2)$ được chứng minh.

Áp dụng với $b_i = i(i + 1)$ ($i = 1, 2, \dots, n$) được
$$\sum_{i=1}^n \frac{1}{a_i} \ge \sum_{i=1}^n \frac{1}{i(i + 1)} = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}. \qquad \square$$

*Nhận xét.* 1) Trong lời giải ta đã nhiều lần sử dụng phép biến đổi Abel sau: $\displaystyle\sum_{i=1}^n x_i y_i = \sum_{i=1}^{n-1} (x_i - x_{i+1}) Y_i + x_n Y_n$, ở đó $Y_i = \displaystyle\sum_{l=1}^i y_l$.
2) Khá nhiều bạn đã giải sai khi cho rằng $\displaystyle\sum_{l=1}^n a_l \le n(n + 1)$ hoặc cho rằng $a_i \le i(i + 1)$ ($i = 1, 2, \dots, n$).
3) Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Thái Bình, Quảng Ninh, Hải Phòng, Quảng Trị, Gia Lai, Cần Thơ. — *Đặng Hùng Thắng*

## Bài T9/348

*Xác định số nghiệm thực phân biệt nằm trong khoảng $(0; 2\pi)$ của phương trình*
$$e^{2\cos^2 x}(8\sin^6 x - 12\sin^4 x + 10\sin^2 x) = e + \frac{5}{2}. \qquad (1)$$

**Lời giải.** Đặt $\sin^2 x = t$. Ta có $0 \le t \le 1$ và phương trình trên trở thành
$$e^{2(1-t)}(8t^3 - 12t^2 + 10t) = e + \frac{5}{2}. \qquad (2)$$
Xét hàm số $f(t) = e^{2(1-t)}(8t^3 - 12t^2 + 10t)$, $0 \le t \le 1$. Ta có
$$f'(t) = e^{2(1-t)}\bigl(24t^2 - 24t + 10 - 2(8t^3 - 12t^2 + 10t)\bigr) = -2e^{2(1-t)} g(t),$$
với $g(t) = 8t^3 - 24t^2 + 22t - 5$.

Chú ý $g'(t) = 2(12t^2 - 24t + 11)$, $g'(t) = 0$ có hai nghiệm $t_1 = 1 - \dfrac{\sqrt{3}}{6}$, $t_2 = 1 + \dfrac{\sqrt{3}}{6}$.

Lập bảng biến thiên của hàm số $g(t)$ ta thấy $g(t)$ đồng biến trên $[0; t_1]$ và nghịch biến trên $[t_1; 1]$, với $g(0) = -5$, $g(1) = 1$ do đó phương trình $g(t) = 0$, $0 \le t \le 1$ có nghiệm duy nhất $t = u$, $0 < u < t_1$.

Lập bảng biến thiên của hàm số $f(t)$ ta thấy $f(t)$ đồng biến trên $[0; u]$ và nghịch biến trên $[u; 1]$ với $f(0) = 0$, $f(1) = 6$. Chú ý rằng $0 < e + \dfrac{5}{2} < 6$, suy ra phương trình $(2)$ có nghiệm duy nhất $t = v$, $0 < v < u$. Vì có bốn giá trị $x \in (0; 2\pi)$ để $\sin x = \pm\sqrt{v}$, nên phương trình $(1)$ có đúng bốn nghiệm thực phân biệt thuộc khoảng $(0; 2\pi)$. $\square$

*Nhận xét.* Đây là bài toán dạng cơ bản, khá quen thuộc với các bạn học sinh THPT. Các bạn có lời giải tốt đến từ Bắc Ninh, Thanh Hóa, Nghệ An, Hậu Giang. — *Nguyễn Minh Đức*

## Bài T10/348

*Tìm tất cả các đa thức $P(x)$ có hệ số thực thỏa mãn điều kiện*
$$P(x) \cdot P(2x^2) = P(x^3 + x) \quad \text{với mọi } x \in \mathbb{R}.$$

**Lời giải.** Với đa thức hằng $P(x) \equiv a$, ta có $a^2 = a$ nên $a = 0$ hoặc $a = 1$. Ta thấy $P(x) \equiv 0$ và $P(x) \equiv 1$ thỏa mãn bài ra.

Xét trường hợp $P(x)$ khác hằng số:
$$P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n, \quad a_0 \ne 0,\; n \in \mathbb{N}^*.$$
Với $x = 0$ ta thu được $P(0) = a_n = 0$ hoặc $P(0) = a_n = 1$. Nếu $a_n = 0$ thì
$$P(x) = x^m Q(x), \quad Q(0) \ne 0,\; m \in \mathbb{N}^*.$$
Thay vào điều kiện bài ra, ta thu được
$$(2x^2)^m Q(x) Q(2x^2) = (x^2 + 1)^m Q(x^3 + x)$$
và $Q(0) = 0$, trái với giả thiết. Vậy nên $a_n = 1$. Đồng nhất hệ số bậc cao nhất ta thu được $a_0 = \dfrac{1}{2^n}$.

Từ điều kiện bài ra ta thấy nếu $P(x_0) = 0$ thì $P(x_0^3 + x_0) = 0$. Xét dãy số $x_{n+1} = x_n^3 + x_n$ ($n = 0, 1, 2, \dots$), $x_0 \ne 0$, ta thấy $\{x_n\}$ là dãy số đơn điệu tăng khi $x_0 > 0$ và là dãy số đơn điệu giảm khi $x_0 < 0$. Từ đó suy ra nếu đa thức đã cho có một nghiệm thực khác $0$ thì nó sẽ có vô số nghiệm thực. Điều này không thể xảy ra. Vậy $P(x) \ne 0$ với mọi $x \in \mathbb{R}$.

Suy ra $P(x)$ chỉ có nghiệm phức $z_1, z_2, \dots, z_n$ và $|z_1||z_2|\dots|z_n| = 2^n$. Vậy nên tồn tại $z_k$ với $|z_k| \ge 2$. Điều này dẫn đến $|z_k^2 + 1| \ge |z_k|^2 - 1 \ge 3$ và vì vậy $|z_k^3 + z_k| > |z_k|$. Ta thu được $P(x)$ có vô số nghiệm, điều này không thể xảy ra. Vậy chỉ có hai đa thức $P(x) \equiv 0$ và $P(x) \equiv 1$ thỏa mãn bài ra. $\square$

*Nhận xét.* Đây là đề toán khó liên quan đến định lí cơ bản của đại số và cần có kiến thức về số phức. Các bạn chưa quen với việc sử dụng số phức nên gặp nhiều khó khăn trong cách trình bày. Đặc biệt, đa số đều suy luận sai rằng $|z_k^2 + 1| \ge 1$. Các bạn có lời giải đúng: *Nguyễn Hồng Phong* (12T, THPT chuyên Thái Nguyên), *Lê Phúc Thịnh* (10C3, THPT Hùng Vương, Pleiku, Gia Lai), *Lê Văn Chánh* (11T, THPT Bến Tre). — *Nguyễn Văn Mậu*

## Bài T11/348

*Gọi $O$ là giao điểm hai đường chéo $AC, BD$ của một tứ giác lồi $ABCD$; $G_1, G_2$ tương ứng là trọng tâm các tam giác $OAB, OCD$; $H_1, H_2$ tương ứng là trực tâm các tam giác $OBC, ODA$. Chứng minh rằng $G_1 G_2$ vuông góc với $H_1 H_2$.*

**Lời giải.**

**Cách 1.** Gọi $A', C'$ là hình chiếu tương ứng của $A, C$ trên $BD$; $B', D'$ là hình chiếu tương ứng của $B, D$ trên $AC$. Gọi $M, N$ theo thứ tự là trung điểm của $AB, CD$. Kí hiệu $(M), (N)$ tương ứng là các đường tròn đường kính $AB, CD$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t11-348-hinh-1.svg' | relative_url }}" alt="Hình 1 — Giải bài T11/348 cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy $G_1 G_2 \parallel MN$. $\qquad (1)$

Từ sự đồng dạng của các tam giác ta có:
$$\begin{cases} \overline{H_1 B} \cdot \overline{H_1 B'} = \overline{H_1 C} \cdot \overline{H_1 C'} \\ \overline{H_2 A} \cdot \overline{H_2 A'} = \overline{H_2 D} \cdot \overline{H_2 D'} \end{cases} \Rightarrow \begin{cases} \mathscr{P}_{H_1/(M)} = \mathscr{P}_{H_1/(N)} \\ \mathscr{P}_{H_2/(M)} = \mathscr{P}_{H_2/(N)} \end{cases}$$
$\Rightarrow H_1 H_2$ là trục đẳng phương của hai đường tròn $(M), (N)$ nên $MN \perp H_1 H_2$. $\qquad (2)$

Từ $(1), (2)$ suy ra $G_1 G_2 \perp H_1 H_2$.

**Cách 2.** *Nhận xét:* $A_1 A_2 \perp CD$, $B_1 B_2 \perp CD \Rightarrow \overrightarrow{A_1 B_1} \cdot \overrightarrow{CD} = \overrightarrow{A_2 B_2} \cdot \overrightarrow{CD}$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t11-348-hinh-2.svg' | relative_url }}" alt="Hình 2 — Giải bài T11/348 cách 2">
  <figcaption>Hình 2</figcaption>
</figure>

Trở lại bài toán. Vẫn dùng các kí hiệu trong lời giải 1. Ta có
$$\begin{aligned}
\overrightarrow{G_1 G_2} \cdot \overrightarrow{H_1 H_2} &= \frac{2}{3} \overrightarrow{MN} \cdot \overrightarrow{H_1 H_2} = \frac{1}{3} (\overrightarrow{AC} + \overrightarrow{BD}) \cdot \overrightarrow{H_1 H_2} \\
&= \frac{1}{3} (\overrightarrow{AC} \cdot \overrightarrow{H_1 H_2} + \overrightarrow{BD} \cdot \overrightarrow{H_1 H_2}) = \frac{1}{3} (\overrightarrow{AC} \cdot \overrightarrow{BD} + \overrightarrow{BD} \cdot \overrightarrow{CA}) = 0 \quad \text{(theo nhận xét)}.
\end{aligned}$$
Suy ra $G_1 G_2 \perp H_1 H_2$. $\square$

*Nhận xét.* 1) Bài toán này không khó và quen thuộc, nhiều bạn tham gia giải và đều giải đúng. Nhiều bạn sử dụng tích vô hướng chưa tốt, lời giải quá dài. Có thể giải bằng tam giác đồng dạng.
2) Các bạn có lời giải tốt đến từ Yên Bái, Bắc Giang, Bắc Ninh, Hà Nội, Vĩnh Phúc, Hải Phòng, Vĩnh Long, Thanh Hóa, Đồng Tháp. — *Nguyễn Minh Hà*

## Bài T12/348

*Gọi $I$ và $r$ theo thứ tự là tâm và bán kính mặt cầu nội tiếp tứ diện $ABCD$. Kí hiệu $r_A, r_B, r_C, r_D$ theo thứ tự là bán kính mặt cầu nội tiếp các tứ diện $IBCD, IACD, IABD, IABC$. Chứng minh bất đẳng thức*
$$\frac{1}{r_A} + \frac{1}{r_B} + \frac{1}{r_C} + \frac{1}{r_D} \le \frac{4 + 2\sqrt{6}}{r}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-t12-348.svg' | relative_url }}" alt="Hình vẽ giải bài T12/348">
  <figcaption>Hình vẽ bài T12/348</figcaption>
</figure>

**Lời giải.** Kí hiệu $\widehat{XY}$ là góc phẳng nhị diện cạnh $XY$; $S_A, S_B, S_C, S_D$ là diện tích các mặt đối diện với các đỉnh $A, B, C, D$. Dựng $IJ \perp \mathrm{mp}(BCD)$ thì $IJ = r$. Gọi $H$ là chân đường vuông góc kẻ từ $I$ lên cạnh $CD$.

Vì $V_{IBCD} = \dfrac{1}{3} r \cdot S_A = \dfrac{1}{3} r_A (S_A + S_{ICD} + S_{IBD} + S_{IBC})$, nên
$$\frac{r}{r_A} = 1 + \frac{S_{ICD} + S_{IBD} + S_{IBC}}{S_A}. \qquad (1)$$
Mặt khác $r = IH \sin\widehat{IHJ} = IH \sin\dfrac{\widehat{CD}}{2}$. Từ đó và từ công thức $V_{ABCD} = \dfrac{2 S_A \cdot S_B \cdot \sin\widehat{CD}}{3 CD}$ suy ra
$$\frac{S_{ICD}}{S_A} = \frac{2r \cdot S_B \cdot \cos\dfrac{\widehat{CD}}{2}}{3 V_{ABCD}}.$$
Lập luận tương tự đối với hai tỉ số $\dfrac{S_{IBD}}{S_A}, \dfrac{S_{IBC}}{S_A}$ thì từ $(1)$ ta đi đến
$$\frac{r}{r_A} = 1 + \frac{2r}{3 V_{ABCD}} \left(S_B \cdot \cos\frac{\widehat{CD}}{2} + S_C \cdot \cos\frac{\widehat{BD}}{2} + S_D \cdot \cos\frac{\widehat{BC}}{2}\right).$$
Thực hiện như trên đối với các tỉ số $\dfrac{r}{r_B}, \dfrac{r}{r_C}, \dfrac{r}{r_D}$ và lưu ý rằng
$$\cos\frac{x}{2} \le \frac{\sqrt{6}}{8}\cos x + \frac{7\sqrt{6}}{24}, \quad x \in [0; \pi]$$
(bất đẳng thức này tương đương với $\left(\cos\dfrac{x}{2} - \dfrac{2}{\sqrt{6}}\right)^2 \ge 0$), ta nhận được
$$\begin{aligned}
P = \frac{1}{r_A} + \frac{1}{r_B} + \frac{1}{r_C} + \frac{1}{r_D} &\le \frac{4}{r} + \frac{2}{3 V_{ABCD}} \Bigg[\frac{\sqrt{6}}{8}\Bigl((S_A + S_B)\cos\widehat{CD} + (S_A + S_C)\cos\widehat{BD} \\
&\quad + (S_A + S_D)\cos\widehat{BC} + (S_C + S_D)\cos\widehat{AB} \\
&\quad + (S_B + S_D)\cos\widehat{AC} + (S_B + S_C)\cos\widehat{AD}\Bigr) \\
&\quad + \frac{7\sqrt{6}}{8}(S_A + S_B + S_C + S_D)\Bigg]. \qquad (3)
\end{aligned}$$
Sử dụng *định lí hình chiếu* cho tứ diện $ABCD$:
$$S_A = S_B \cdot \cos\widehat{CD} + S_C \cdot \cos\widehat{BD} + S_D \cdot \cos\widehat{BC}$$
và tương tự cho $S_B, S_C, S_D$, sau đó thế vào vế phải của $(3)$ có
$$P \le \frac{4}{r} + \frac{2}{3 V_{ABCD}} \bigl[\sqrt{6}(S_A + S_B + S_C + S_D)\bigr] = \frac{4}{r} + \left(\frac{2\sqrt{6}}{3 V_{ABCD}}\right)\left(\frac{3 V_{ABCD}}{r}\right) = \frac{4 + 2\sqrt{6}}{r} \quad \text{(đpcm)}.$$
Đẳng thức xảy ra khi và chỉ khi
$$\cos\frac{\widehat{AB}}{2} = \cos\frac{\widehat{AC}}{2} = \cos\frac{\widehat{AD}}{2} = \cos\frac{\widehat{BC}}{2} = \cos\frac{\widehat{CD}}{2} = \cos\frac{\widehat{BD}}{2} = \frac{2}{\sqrt{6}}$$
hay $\cos\widehat{AB} = \cos\widehat{AC} = \cos\widehat{AD} = \cos\widehat{BC} = \cos\widehat{CD} = \cos\widehat{BD} = \dfrac{1}{3}$, nghĩa là lúc đó tứ diện $ABCD$ là tứ diện đều. $\square$

*Nhận xét.* Đây là một đề toán được kết hợp giữa công thức tính thể tích tứ diện $V_{ABCD} = \dfrac{2 S_{ABC} \cdot S_{ABD} \cdot \sin\widehat{AB}}{3 AB}$, bất đẳng thức lượng giác $\cos\dfrac{x}{2} \le \dfrac{\sqrt{6}}{8}\cos x + \dfrac{7\sqrt{6}}{24}$ ($0 \le x \le \pi$) và định lí hình chiếu của một hình tứ diện (chẳng hạn, xem cuốn *Các bài toán hình học không gian*, V.V. Praxolov – I.F. Sarigin). Chỉ có bạn *Đặng Anh Tuấn* (11A2, khối THPT chuyên ĐHSP Hà Nội) giải đúng bài này. — *Hồ Quang Vinh*

## Bài L1/348

*Một vật nhỏ được treo vào đầu một lò xo nhẹ để tạo thành một con lắc lò xo. Tại thời điểm $t = 0\text{ (s)}$ người ta đưa vật tới vị trí lò xo giãn $\Delta l = 4\text{ (cm)}$ rồi truyền cho vật một vận tốc $v = 20\sqrt{15}\text{ (cm/s)}$ hướng thẳng đứng xuống dưới thì thấy vật dao động điều hòa và có vận tốc cực đại $v_0 = 40\sqrt{5}\text{ (cm/s)}$. Chọn trục tọa độ $Ox$ theo phương thẳng đứng, gốc $O$ ở vị trí bắt đầu thả vật, chiều dương hướng xuống dưới. Viết phương trình dao động của vật. Cho $g = 10\text{ (m/s}^2\text{)}$.*

**Lời giải.** Gọi $\Delta l_0$ là độ giãn của lò xo khi vật ở vị trí cân bằng thì vị trí cân bằng có tọa độ
$$x_0 = \Delta l_0 - \Delta l. \qquad (1)$$
Phương trình dao động của vật có dạng
$$x = A\sin(\omega t + \varphi) + x_0 \text{ (cm)} \qquad (2)$$
$\Rightarrow v = A\omega\cos(\omega t + \varphi)\text{ (cm/s)}$ với
$$v_0 = A\omega = A\sqrt{\frac{k}{m}} = A\sqrt{\frac{g}{\Delta l_0}}. \qquad (3)$$
Theo đề bài, lúc $t = 0$ thì $x = 0$ và $v = 20\sqrt{15}\text{ (cm/s)}$, $v_0 = 40\sqrt{5}\text{ (cm/s)}$, nên từ $(1)$, $(2)$ và $(3)$ và thay số suy ra
$$\frac{(x - x_0)^2}{A^2} + \frac{v^2}{A^2\omega^2} = 1 \Rightarrow \frac{x_0^2}{A^2} + \frac{v^2}{A^2\omega^2} = 1 \Rightarrow \Delta l_0^2 - 10\Delta l_0 + 16 = 0 \Rightarrow \Delta l_0 = 2\text{ (cm)} \text{ hoặc } \Delta l_0 = 8\text{ (cm)}.$$

- Với $\Delta l_0 = 2\text{ (cm)}$ thì $\omega_1 = \sqrt{\dfrac{g}{\Delta l_0}} = 10\sqrt{5}\text{ (rad/s)}$, $x_0 = \Delta l_0 - \Delta l = -2\text{ (cm)}$ và $A = \dfrac{v_0}{\omega_1} = 4\text{ (cm)}$, $\sin\varphi = -\dfrac{x_0}{A} = \dfrac{1}{2}$ (cùng $v(0) > 0 \Rightarrow \cos\varphi > 0$) $\Rightarrow \varphi = \dfrac{\pi}{6}$. Phương trình dao động là
$$x = 4\sin\left(10\sqrt{5}t + \frac{\pi}{6}\right) - 2 \text{ (cm)}.$$
- Với $\Delta l_0 = 8\text{ (cm)}$ thì $\omega_2 = 5\sqrt{5}\text{ (rad/s)}$; $x_0 = 4\text{ (cm)}$, $A = 8\text{ (cm)}$ và $\varphi = -\dfrac{\pi}{6}$. Phương trình dao động là
$$x = 8\sin\left(5\sqrt{5}t - \frac{\pi}{6}\right) + 4 \text{ (cm)}. \qquad \square$$

*Nhận xét.* Các bạn có lời giải đầy đủ và đáp số đúng đến từ Vĩnh Phúc, Thái Nguyên, Nghệ An, Quảng Ngãi, Hải Dương, Nam Định, Hà Tĩnh, Thanh Hóa. — *Mai Anh*

## Bài L2/348

*Cho mạch điện như hình vẽ. Hiệu điện thế đặt vào hai điểm $A, B$ là $U$ không đổi. Số chỉ các vôn kế $V_1, V_2, V_5$ theo thứ tự là $9{,}6\text{ (V)}$, $\dfrac{24}{7}\text{ (V)}$, $12\text{ (V)}$. Gọi số chỉ các ampe kế $A_1, A_2, A_3$ tương ứng là $I_1, I_2, I_3$ thì $I_1 = 2{,}8 I_2 = 0{,}4 I_3$. Hỏi nếu đặt hai điểm $C, D$ vào hiệu điện thế trên thì số chỉ các vôn kế là bao nhiêu? Cho rằng các ampe kế có điện trở không đáng kể.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-l2-348-mach-1.svg' | relative_url }}" alt="Sơ đồ mạch điện ban đầu bài L2/348">
  <figcaption>Sơ đồ mạch điện ban đầu (đặt $U$ vào $A, B$)</figcaption>
</figure>

**Lời giải.** Gọi điện trở các vôn kế $V_1, V_2, V_3, V_4, V_5$ lần lượt là $R_1, R_2, R_3, R_4, R_5$; hiệu điện thế đặt vào hai điểm $A, B$ là $U$. Vì điện trở của các ampe kế không đáng kể nên $U_{AB} = U = 12\text{ (V)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/giai-l2-348-mach-2.svg' | relative_url }}" alt="Sơ đồ mạch điện vẽ lại bài L2/348">
  <figcaption>Sơ đồ mạch điện vẽ lại khi đặt $U$ vào $C, D$</figcaption>
</figure>

Ta có:
$$\begin{aligned}
I_1 &= \frac{U}{R_1 + R_3} = \frac{9{,}6}{R_1} \Rightarrow R_1 = 4R_3, \qquad (1) \\
I_2 &= \frac{U}{R_2 + R_4} = \frac{24}{7 R_2} \Rightarrow R_2 = \frac{2}{5} R_4, \qquad (2) \\
I_1 &= 2{,}8 I_2 \Rightarrow \frac{9{,}6}{R_1} = 2{,}8 \cdot \frac{24}{7 R_2} \Rightarrow R_1 = R_2, \qquad (3) \\
I_3 &= \frac{U}{R_5} \Rightarrow R_5 = \frac{12 \cdot 0{,}4}{I_1} = \frac{12 \cdot 0{,}4}{9{,}6} R_1 = \frac{1}{2} R_1. \qquad (4)
\end{aligned}$$
Từ $(1), (2), (3), (4)$ ta có: $R_1 = 4R_3$, $R_2 = 4R_3$, $R_4 = 10R_3$, $R_5 = 2R_3$.

Khi đặt hiệu điện thế $U$ vào hai điểm $C, D$; vì các ampe kế có điện trở không đáng kể, nên mạch điện được vẽ lại. Giả sử chiều dòng điện trong mạch điện như hình vẽ. Chọn điện thế tại $D$ là $0\text{ (V)}$ thì điện thế tại $C$ là $12\text{ (V)}$.

- Tại $A$: $I'_1 + I'_5 = I'_2$; $\dfrac{V_C - V_A}{R_1} + \dfrac{V_B - V_A}{R_5} = \dfrac{V_A}{R_2}$
$$\Rightarrow \frac{12 - V_A}{4R_3} + \frac{V_B - V_A}{2R_3} = \frac{V_A}{4R_3} \Rightarrow 2V_A - V_B = 6. \qquad (5)$$
- Tại $B$: $I'_3 = I'_5 + I'_4$; $\dfrac{V_C - V_B}{R_3} = \dfrac{V_B - V_A}{R_5} + \dfrac{V_B}{R_4}$
$$\Rightarrow \frac{12 - V_B}{R_3} = \frac{V_B - V_A}{2R_3} + \frac{V_B}{10R_3} \Rightarrow 16V_B - 5V_A = 120. \qquad (6)$$

Từ $(5)$ và $(6)$ ta tìm được $V_A = 8\text{ (V)}$, $V_B = 10\text{ (V)}$.

Vậy số chỉ của các vôn kế như sau:
- $V_1$ là $V_C - V_A = 4\text{ (V)}$;
- $V_2$ là $V_A - V_D = 8\text{ (V)}$;
- $V_3$ là $V_C - V_B = 2\text{ (V)}$;
- $V_4$ là $V_B - V_D = 10\text{ (V)}$;
- $V_5$ là $V_B - V_A = 2\text{ (V)}$. $\square$

*Nhận xét.* Các bạn có lời giải tốt và gọn đến từ Bắc Ninh, Vĩnh Phúc, Hải Dương, Hải Phòng, Quảng Ninh, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Bình Định, Quảng Ngãi, Phú Yên. — *Nguyễn Văn Thuận*

> **Lưu ý của Tòa soạn:** Các bạn gửi bài giải Đề ra kì này chú ý: Ghi đầy đủ họ tên và địa chỉ vào mỗi bài giải; không viết chung nhiều bài giải trên một tờ giấy; thời hạn nhận bài giải là hai tháng tính từ ngày ra báo. — *THTT*
