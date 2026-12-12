---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 353)"
slug: "10-giai-bai-ky-truoc-353"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 357
month: "03"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/357/10-giai-bai-ky-truoc-353/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/353

*Tìm số tự nhiên có $2n$ chữ số dạng $\overline{a_1 a_2 \dots a_{2n-1} a_{2n}}$ thỏa mãn hệ thức*

$$\overline{a_1 a_2 \dots a_{2n-1} a_{2n}} = a_1 a_2 + \dots + a_{2n-1} a_{2n} + 2006 \qquad (1).$$

**Lời giải.** Đặt $T = \overline{a_1 a_2 \dots a_{2n-1} a_{2n}}$ và $P = a_1 a_2 + a_3 a_4 + \dots + a_{2n-1} a_{2n} + 2006$.

Ta thấy

$$T > a_1 10^{2n-1} > 10^{2n-1} \qquad (2)$$

$$P \le 81n + 2006 < 100n + 2100 = 100(n + 21) \qquad (3).$$

Theo giả thiết (1) thì từ (2) và (3) có

$$10^{2n-1} < 100(n + 21) \qquad (4).$$

Dễ dàng chứng minh bằng quy nạp rằng BĐT (4) không đúng với mọi $n \ge 3$. Suy ra $n \le 2$ nên từ (1) có

$$\overline{a_1 a_2 a_3 a_4} = a_1 a_2 + a_3 a_4 + 2006 \qquad (5).$$

- Nếu $a_1 = 1$ thì ở (5) vế trái nhỏ hơn $2000$ nên nhỏ hơn vế phải;
- Nếu $a_1 \ge 3$ thì ở (5) vế phải nhỏ hơn $2\cdot 100 + 2006 = 2206$ nên nhỏ hơn vế trái.

Vậy $a_1 = 2$, từ (5) có $\overline{a_2 a_3 a_4} = 2a_2 + a_3 a_4 + 6$ hay $98a_2 + a_3(10 - a_4) + a_4 = 6$ nên chỉ có thể $a_2 = 0$, lúc đó có

$$a_3(10 - a_4) + a_4 = 6 \qquad (6).$$

Nếu $a_3 \ge 1$ thì ở (6) vế trái không nhỏ hơn $10$, suy ra $a_3 = 0$ và $a_4 = 6$. Số phải tìm là $2006$, thử lại đúng. $\square$

*Nhận xét:* Có 6 bạn gửi lời giải đúng (Bắc Ninh, Hà Nội, Hải Dương, Khánh Hòa). — *VIỆT HẢI*

## Bài T2/353

*Có hay không ba số $a, b, c$ thỏa mãn*

$$\frac{a}{b^2 - ca} = \frac{b}{c^2 - ab} = \frac{c}{a^2 - bc}\,?$$

**Lời giải.** Giả sử tồn tại các số $a, b, c$ thỏa mãn dãy đẳng thức đã cho. Ta phải có điều kiện

$$b^2 - ca \neq 0,\quad c^2 - ab \neq 0,\quad a^2 - bc \neq 0 \qquad (*).$$

Đặt $\dfrac{a}{b^2 - ca} = \dfrac{b}{c^2 - ab} = \dfrac{c}{a^2 - bc} = \dfrac{1}{k}$ ($k \neq 0$). Ta có

$$\begin{cases} ak = b^2 - ca \\ bk = c^2 - ab \\ ck = a^2 - bc \end{cases} \Rightarrow \begin{cases} a^2 k = ab^2 - ca^2 & (1) \\ b^2 k = bc^2 - ab^2 & (2) \\ c^2 k = ca^2 - bc^2. & (3) \end{cases}$$

Cộng từng vế các đẳng thức (1), (2), (3) ta được

$$(a^2 + b^2 + c^2)k = ab^2 - ca^2 + bc^2 - ab^2 + ca^2 - bc^2 = 0,$$

suy ra $a^2 + b^2 + c^2 = 0 \Rightarrow a = b = c = 0$ trái với điều kiện (*). Vậy không tồn tại ba số $a, b, c$ thỏa mãn yêu cầu bài toán. $\square$

*Nhận xét:* 1) Rất đông các bạn tham gia giải và đều cho câu trả lời đúng: "không tồn tại". Tuy nhiên, nhiều bạn có mắc sai lầm về lập luận lôgic. Chẳng hạn, trong bước đặt điều kiện: $a^2 \neq bc, c^2 \neq ab, b^2 \neq ca \Rightarrow a^2 + b^2 + c^2 \neq ab + bc + ca$. 2) Các bạn cần lưu ý khi áp dụng tính chất của dãy tỉ số bằng nhau: $\dfrac{a}{m} = \dfrac{b}{n} = \dfrac{a \pm b}{m \pm n}$ chỉ đúng khi mẫu của phân số mới phải khác $0$. 3) Nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Nam Định, Hải Dương, Hải Phòng, Quảng Ninh, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Trị, Bình Định có lời giải tốt. — *NGUYỄN XUÂN BÌNH*

## Bài T3/353

*Tìm tất cả các số nguyên dương $x, y, z$ thỏa mãn đồng thời hai điều kiện sau:*
(i) $\dfrac{x - y\sqrt{2006}}{y - z\sqrt{2006}}$ *là một số hữu tỉ,*
(ii) $x^2 + y^2 + z^2$ *là một số nguyên tố.*

**Lời giải.** Từ điều kiện (i) suy ra

$$\frac{x - y\sqrt{2006}}{y - z\sqrt{2006}} = \frac{m}{n} \qquad (1)$$

trong đó $m, n$ là các số nguyên thỏa mãn $n > 0$, $(m, n) = 1$. Hệ thức (1) có thể viết thành

$$nx - my = (ny - mz)\sqrt{2006} \qquad (2).$$

Vì $\sqrt{2006}$ là số vô tỉ và $m, n, x, y, z$ là các số nguyên nên từ (2) suy ra $nx - my = ny - mz = 0$. Từ đó

$$\begin{cases} nx = my \\ ny = mz \end{cases} \Rightarrow \frac{x}{y} = \frac{m}{n} = \frac{y}{z} \Rightarrow xz = y^2.$$

Ta được $x^2 + y^2 + z^2 = (x + z)^2 - 2xz + y^2 = (x + z)^2 - y^2 = (x + z + y)(x + z - y)$.

Vì $x^2 + y^2 + z^2$ là số nguyên tố và $x + z + y$ là số nguyên lớn hơn $1$ nên $x + z - y = 1$. Do đó

$$x^2 + y^2 + z^2 = x + z + y \qquad (3).$$

Nhưng $x, y, z$ đều là các số nguyên dương nên $x^2 \ge x, y^2 \ge y, z^2 \ge z$. Đẳng thức (3) xảy ra khi và chỉ khi $x^2 = x, y^2 = y, z^2 = z$. Ta được $x = y = z = 1$.

Khi đó $\dfrac{x - y\sqrt{2006}}{y - z\sqrt{2006}} = 1$ và $x^2 + y^2 + z^2 = 3$. Các điều kiện của đầu bài thỏa mãn.

Vậy có một bộ số $(x; y; z) = (1; 1; 1)$ thỏa mãn bài toán. $\square$

*Nhận xét:* 1) Một số bạn khi tìm ra $x = y = z = 1$, không thử lại các điều kiện của đầu bài đã kết luận nghiệm; một số bạn từ phân tích $x^2 + y^2 + z^2 = (x+z+y)(x+z-y)$ đã vội kết luận $x^2 + y^2 + z^2$ là một hợp số (!). 2) Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, TP Huế, Quảng Ngãi, TP Cần Thơ, Khánh Hòa có bài giải tốt. — *NGUYỄN ANH DŨNG*

## Bài T4/353

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = xyz$, trong đó $x, y, z$ là các số thực thỏa mãn*

$$\frac{8 - x^4}{16 + x^4} + \frac{8 - y^4}{16 + y^4} + \frac{8 - z^4}{16 + z^4} \ge 0 \qquad (1).$$

**Lời giải.** Ta có

$$(1) \Leftrightarrow \left(\frac{8 - x^4}{16 + x^4} + 1\right) + \left(\frac{8 - y^4}{16 + y^4} + 1\right) + \left(\frac{8 - z^4}{16 + z^4} + 1\right) \ge 3 \Leftrightarrow \frac{1}{16 + x^4} + \frac{1}{16 + y^4} + \frac{1}{16 + z^4} \ge \frac{1}{8} \qquad (2).$$

Từ (2) suy ra

$$\frac{1}{16 + x^4} \ge \left(\frac{1}{16} - \frac{1}{16 + y^4}\right) + \left(\frac{1}{16} - \frac{1}{16 + z^4}\right) = \frac{1}{16}\left(\frac{y^4}{16 + y^4} + \frac{z^4}{16 + z^4}\right) \ge \frac{1}{8}\cdot\frac{y^2 z^2}{\sqrt{(16 + y^4)(16 + z^4)}} \quad \text{(BĐT Cauchy)} \qquad (3).$$

Tương tự ta có

$$\frac{1}{16 + y^4} \ge \frac{1}{8}\cdot\frac{x^2 z^2}{\sqrt{(16 + x^4)(16 + z^4)}} \qquad (4), \qquad \frac{1}{16 + z^4} \ge \frac{1}{8}\cdot\frac{x^2 y^2}{\sqrt{(16 + x^4)(16 + y^4)}} \qquad (5).$$

Nhân theo từng vế của các BĐT (3), (4), (5) và rút gọn, ta được

$$x^4 y^4 z^4 \le 8^3 \Leftrightarrow |xyz| \le 4\sqrt[4]{2} \Leftrightarrow -4\sqrt[4]{2} \le xyz \le 4\sqrt[4]{2}.$$

Giá trị lớn nhất của $P$ là $4\sqrt[4]{2}$ đạt được khi trong ba số $x, y, z$ có hai số bằng $-\sqrt[4]{8}$, số còn lại bằng $\sqrt[4]{8}$ hoặc cả ba số đều bằng $\sqrt[4]{8}$. Giá trị nhỏ nhất của $P$ là $-4\sqrt[4]{2}$ đạt được khi trong ba số $x, y, z$ có hai số bằng $\sqrt[4]{8}$, số còn lại bằng $-\sqrt[4]{8}$ hoặc cả ba số đều bằng $-\sqrt[4]{8}$. $\square$

*Nhận xét:* 1) Một số bạn đã không thận trọng khi viết $\max P = 4\sqrt[4]{2} \Leftrightarrow x = y = z = \sqrt[4]{8}$; $\min P = -4\sqrt[4]{2} \Leftrightarrow x = y = z = -\sqrt[4]{8}$. 2) Một số bạn đã mở rộng, tổng quát bài toán: *"Cho $n$ số thực $x_i$ thỏa mãn $\displaystyle\sum_{i=1}^n \dfrac{a - x_i^{2k}}{b + x_i^{2k}} \ge 0$, trong đó $k \in \mathbb{N}^*$, $a + b = na$, $a > 0$, $n \in \mathbb{N}, n \ge 2$. Chứng minh rằng $-\sqrt[2k]{a^n} \le x_1 x_2 \dots x_n \le \sqrt[2k]{a^n}$."* 3) Khen ngợi các bạn mở rộng đúng ở Thái Bình, Thanh Hóa, Nghệ An, Bến Tre. — *TRẦN HỮU NAM*

## Bài T5/353

*Cho $a, b, c$ là độ dài các cạnh của một tam giác có chu vi bằng $1$. Chứng minh rằng*

$$\frac{2}{9} \le a^3 + b^3 + c^3 + 3abc < \frac{1}{4}.$$

**Lời giải.** Đặt $T = a^3 + b^3 + c^3 + 3abc$. Do $a + b + c = 1$ nên

$$T = (a+b)^3 + c^3 + 3abc - 3ab(a+b) = (a+b+c)^3 - 3c(a+b)(a+b+c) + 3abc - 3ab(a+b) = 1 - 3c(a+b) + 3abc - 3ab(1-c).$$

Vậy

$$T = 1 - 3(ab + bc + ca) + 6abc \qquad (1).$$

Lại có $a^2 \ge a^2 - (b - c)^2 = (a + b - c)(a - b + c)$, $b^2 \ge b^2 - (a - c)^2 = (a + b - c)(-a + b + c)$, $c^2 \ge c^2 - (a - b)^2 = (a - b + c)(-a + b + c)$.

Hơn nữa $a, b, c$ là độ dài ba cạnh của tam giác nên $a+b-c > 0, a-b+c > 0, -a+b+c > 0$;

$$abc \ge (a+b-c)(a-b+c)(-a+b+c) = (1-2c)(1-2b)(1-2a) = 1 + 4(ab+bc+ca) - 2(a+b+c) - 8abc = -1 + 4(ab+bc+ca) - 8abc > 0.$$

Do đó

$$6abc \ge -\frac{2}{3} + \frac{8}{3}(ab + bc + ca) \qquad (2)$$

và

$$ab + bc + ca - 2abc > \frac{1}{4} \qquad (3).$$

- Từ (1), (2) và áp dụng BĐT $(a+b+c)^2 \ge 3(ab+bc+ca)$ ta có

$$T \ge \frac{1}{3} - \frac{1}{3}(ab+bc+ca) \ge \frac{1}{3} - \frac{1}{9}(a+b+c)^2 = \frac{1}{3} - \frac{1}{9} = \frac{2}{9};$$

$T = \dfrac{2}{9}$ khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

- Từ (1) và (3) dẫn đến $T = 1 - 3[(ab+bc+ca) - 2abc] < 1 - 3\cdot\dfrac{1}{4} = \dfrac{1}{4}$. $\square$

*Nhận xét:* 1) Bài toán có thể tổng quát hóa: Cho $a, b, c$ là độ dài các cạnh của một tam giác có chu vi bằng $2p$. Chứng minh rằng $\dfrac{16p^3}{9} \le a^3 + b^3 + c^3 + 3abc < 2p^3$. 2) Nhiều bạn ở Thái Nguyên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Phú Yên, Khánh Hòa, TP. Hồ Chí Minh có lời giải tốt. — *PHẠM THỊ BẠCH NGỌC*

## Bài T6/353

*Cho tứ giác lồi $AA'C'C$ có hai đường thẳng $AC$ và $A'C'$ cắt nhau tại $I$. Lấy điểm $B$ trên cạnh $AC$ và điểm $B'$ trên cạnh $A'C'$. Gọi $O$ là giao điểm của $AC'$ và $A'C$; $P$ là giao điểm của $AB'$ và $A'B$; $Q$ là giao điểm của $BC'$ và $B'C$. Chứng minh rằng ba điểm $P, O, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-t6-353.svg' | relative_url }}" alt="Hình bài T6/353 — Định lí Pappus">
  <figcaption>Hình bài T6/353</figcaption>
</figure>

**Lời giải.** Gọi $R$ là giao điểm của $A'C$ và $BC'$. Áp dụng định lí Menelaus cho:

- Tam giác $BA'I$ với cát tuyến $(PAB')$, ta có $\dfrac{PA'}{PB}\cdot\dfrac{AB}{AI}\cdot\dfrac{B'I}{B'A'} = 1$ (1).
- Tam giác $CA'I$ với cát tuyến $(AOC')$, ta có $\dfrac{OC}{OA'}\cdot\dfrac{C'A'}{C'I}\cdot\dfrac{AI}{AC} = 1$ (2).
- Tam giác $CRB$ với cát tuyến $(OAC')$, ta có $\dfrac{OR}{OC}\cdot\dfrac{AC}{AB}\cdot\dfrac{C'B}{C'R} = 1$ (3).
- Tam giác $B'QC'$ với cát tuyến $(BIC)$, ta có $\dfrac{BQ}{BC'}\cdot\dfrac{IC'}{IB'}\cdot\dfrac{CB'}{CQ} = 1$ (4).
- Tam giác $B'QC'$ với cát tuyến $(RCA')$, ta có $\dfrac{RC'}{RQ}\cdot\dfrac{CQ}{CB'}\cdot\dfrac{A'B'}{A'C'} = 1$ (5).

Nhân theo vế các đẳng thức (1), (2), (3), (4), (5) và rút gọn, ta thu được $\dfrac{PA'}{PB}\cdot\dfrac{QB}{QR}\cdot\dfrac{OR}{OA'} = 1$.

Áp dụng định lí Menelaus đảo cho tam giác $RA'B$, ta thấy ba điểm $P, O, Q$ thẳng hàng. $\square$

*Nhận xét:* 1) Thật ra, giả thiết $AC$ cắt $A'C'$ tại $I$ là không cần thiết. Bài toán này chính là nội dung của định lí Pappus (xem H.S.M. Coxeter and S.L. Greitzer, *Geometry Revisited*, MAA, 1967, p. 67). 2) Số lời giải gửi về tòa soạn không nhiều; khen ngợi các bạn có lời giải tốt ở Phú Thọ, Thái Bình, Thanh Hóa, Nghệ An. — *HỒ QUANG VINH*

## Bài T7/353

*Cho tam giác $ABC$ cân tại $A$. Lấy điểm $D$ trên cạnh $AB$ và điểm $E$ trên cạnh $AC$ sao cho $DE = BD + CE$. Tia phân giác của góc $BDE$ cắt cạnh $BC$ tại $I$.*
*a) Tính độ lớn của góc $DIE$.*
*b) Chứng minh rằng đường thẳng $DI$ luôn đi qua một điểm cố định khi $D$ và $E$ di động trên các cạnh $AB$ và $AC$ tương ứng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-t7-353.svg' | relative_url }}" alt="Hình bài T7/353 — Tam giác cân ABC">
  <figcaption>Hình bài T7/353</figcaption>
</figure>

**Lời giải.**
a) Lấy $F \in DE$ sao cho $FD = BD$ thì $FE = CE$. Ta có $\triangle BDI = \triangle FDI$. Suy ra $\widehat{BID} = \widehat{FID}$ (1).

Đồng thời $\widehat{DFI} = \widehat{DBI} = \widehat{ECI}$. Suy ra tứ giác $FECI$ nội tiếp đường tròn. Lại có $FE = CE$ nên $\widehat{FIE} = \widehat{CIE}$ (2). Từ (1) và (2) suy ra $\widehat{DIE} = 90^\circ$.

b) Gọi $K$ là giao điểm của $DI$ và đường thẳng vuông góc với $AC$ tại $C$. Suy ra $IKCE$ là tứ giác nội tiếp đường tròn. Do đó $I, K, C, E, F$ cùng thuộc một đường tròn. Suy ra $\widehat{DFK} = \widehat{KCA} = 90^\circ$. Lại có $\triangle KBD = \triangle KFD$ (c.g.c) nên $\widehat{DBK} = \widehat{DFK} = 90^\circ$. Như vậy $K$ là một điểm cố định và ta có điều phải chứng minh. $\square$

*Nhận xét:* Các bạn giải tốt bài này đến từ Vĩnh Phúc, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Phú Yên, Cần Thơ. — *VŨ KIM THỦY*

## Bài T8/353

*Tìm tất cả các số nguyên dương $n$ lớn hơn $1$ thỏa mãn điều kiện: Với mọi $k$ thỏa mãn $1 < k < n$ và $(k, n) = 1$ thì $k$ là số nguyên tố.*

**Lời giải** *(Theo bạn Nguyễn Văn Hùng, 10 Toán, THPT chuyên Hà Nam, TX. Phủ Lý, Hà Nam).*

- Nếu $(n, 2) = 1$ thì $n < 2^2$, vì nếu $n > 2^2$ thì $(n, 2^2) = 1$ nhưng $2^2$ không là số nguyên tố, trái với điều kiện bài ra. Vậy $n = 3$.
- Nếu $n \vdots 2$ và $(n, 3) = 1$. Lí luận tương tự như trên ta có $n < 3^2$. Khi đó bằng cách thử ta tìm được $n \in \{2; 4; 8\}$.
- Nếu $n \vdots 2, n \vdots 3$ và $(n, 5) = 1$ ta có $n < 5^2$. Bằng cách thử ta tìm được $n \in \{6; 12; 18; 24\}$.
- Nếu $n \vdots 2, n \vdots 3, n \vdots 5$ và $(n, 7) = 1$ ta có $n < 7^2$. Bằng cách thử ta tìm được $n = 30$.

Kí hiệu $p_m$ là số nguyên tố thứ $m$, với $p_1 = 2; p_2 = 3, p_3 = 5, p_4 = 7, \dots$, ta có bổ đề sau: *Với mọi $m \ge 4$ thì $p_{m+1}^2 < p_1 p_2 \dots p_m$.*

Chứng minh bổ đề bằng quy nạp. Với $m = 4$ bổ đề đúng, vì $p_5^2 = 11^2 = 121 < 2\cdot 3\cdot 5\cdot 7 = 210$. Giả sử bổ đề đúng với $m \ge 4$. Ta chứng minh bổ đề đúng với $m + 1$. Theo định lí Bertrand–Chebyshev giữa $p_{m+1}$ và $2p_{m+1}$ có ít nhất một số nguyên tố. Do đó $p_{m+2} < 2p_{m+1}$. Vậy

$$p_{m+2}^2 < 4p_{m+1}^2 < 4 p_1 p_2 \dots p_m < p_1 p_2 \dots p_m p_{m+1}.$$

Giả sử $n \vdots p_1, n \vdots p_2, \dots, n \vdots p_m$ và $(n, p_{m+1}) = 1$ ($m \ge 4$). Khi đó $n \vdots p_1 p_2 \dots p_m$ nên $n \ge p_1 p_2 \dots p_m$. Mặt khác ta phải có $n < p_{m+1}^2$, vì nếu $p_{m+1}^2 < n$ thì do $(n, p_{m+1}) = 1$ nên $p_{m+1}^2$ là số nguyên tố, vô lí. Ta có $p_1 p_2 \dots p_m \le n < p_{m+1}^2$, điều này trái với bổ đề.

Thành thử tất cả các giá trị $n$ cần tìm là $n \in \{2, 3, 4, 6, 8, 12, 18, 24, 30\}$. $\square$

*Nhận xét:* 1) Có thể chứng minh bổ đề trực tiếp không sử dụng định lí Bertrand–Chebyshev. 2) Ta vẫn nên coi $n = 2$ là một nghiệm (dù là nghiệm tầm thường, vì trong lôgic mệnh đề $P \Rightarrow Q$ luôn đúng nếu $P$ sai). 3) Khá nhiều bạn có lời giải sai hoặc không chính xác; khen ngợi 5 bạn giải tốt ở Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Bến Tre. — *ĐẶNG HÙNG THẮNG*

## Bài T9/353

*Tìm tất cả các đa thức $P(x)$ thỏa mãn điều kiện*

$$P(x^{2006} + y^{2006}) = (P(x))^{2006} + (P(y))^{2006} \qquad (1)$$

*với mọi số thực $x, y$.*

**Lời giải** *(Theo đa số các bạn).* Xét trường hợp khi $P(x)$ là đa thức hằng: $P(x) \equiv c$. Thế vào (1), ta thu được $c = 2c^{2006}$ hay $c = 0$ hoặc $c = \sqrt[2005]{\dfrac{1}{2}}$. Vậy ta được hai đa thức hằng $P(x) \equiv 0$ và $P(x) \equiv \sqrt[2005]{\dfrac{1}{2}}$.

Xét trường hợp $P(x)$ khác hằng số, giả sử $P(x) = a_n x^n + \dots + a_1 x + a_0$, $a_n \neq 0$. Khi đó $n = \deg P(x) \ge 1$. Từ (1), lần lượt thay $x = t, y = t$ và $x = t, y = 0$, ta nhận được

$$\begin{cases} P(2t^{2006}) = 2(P(t))^{2006} \\ P(t^{2006}) = (P(t))^{2006} + (P(0))^{2006}. \end{cases} \qquad (2)$$

So sánh hệ số bậc cao nhất trong (2), ta có

$$\begin{cases} 2^n \cdot a_n = 2\cdot a_n^{2006} \\ a_n = a_n^{2006} \end{cases} \text{ hay } \begin{cases} a_n = 1, \\ n = 1. \end{cases}$$

Tiếp theo, so sánh hệ số tự do trong (2), ta thu được $a_0 = 2a_0^{2006}$ hay $a_0 = 0$ hoặc $a_0 = \sqrt[2005]{\dfrac{1}{2}}$. Vậy chỉ có thể xảy ra hai khả năng: $P(x) = x$ hoặc $P(x) = x + \sqrt[2005]{\dfrac{1}{2}}$. Dễ thấy $P(x) = x$ thỏa mãn điều kiện bài ra; còn $P(x) = x + \sqrt[2005]{\dfrac{1}{2}}$ không thỏa mãn (thay $x = 1, y = 0$ vào (1)).

*Kết luận:* Có ba đa thức thỏa mãn điều kiện bài ra là $P(x) = 0$, $P(x) = \sqrt[2005]{\dfrac{1}{2}}$, $P(x) = x$. $\square$

*Nhận xét:* Bài toán thuộc loại trung bình, rất nhiều bạn giải đúng. Bạn Đinh Ngọc Thái (11T, THPT chuyên Lê Quý Đôn, Vũng Tàu) đề xuất bài toán mở rộng: *"Tìm tất cả các đa thức $P(x)$ thỏa mãn điều kiện $P(\sqrt[m]{x^n + y^n}) = \sqrt[m]{(P(x))^n + (P(y))^n}$ với mọi số thực $x, y$, trong đó $m, n$ là các số nguyên dương phân biệt và $n$ lẻ."* — *NGUYỄN VĂN MẬU*

## Bài T10/353

*Giải phương trình*

$$2\sqrt{x^2 - \frac{1}{4} + \sqrt{x^2 - \frac{1}{4} + \sqrt{\dots + \sqrt{x^2 - \frac{1}{4} + \sqrt{x^2 + x + \frac{1}{4}}}}}} = 2x^3 + 3x^2 + 3x + 1 \qquad (1)$$

*trong đó biểu thức vế trái có cả thảy $2006$ dấu căn thức bậc hai.*

**Lời giải.** Giả sử $x$ là một nghiệm của phương trình, ta suy ra $2x^3 + 3x^2 + 3x + 1 \ge 0$. Mặt khác $2x^3 + 3x^2 + 3x + 1 = (2x + 1)(x^2 + x + 1)$, $x^2 + x + 1 > 0$. Do đó $2x + 1 \ge 0$, tức là

$$x \ge -\frac{1}{2} \qquad (2).$$

Với $x \ge -\dfrac{1}{2}$, ta có

$$\sqrt{x^2 + x + \frac{1}{4}} = \left|x + \frac{1}{2}\right| = x + \frac{1}{2}$$

$$\Rightarrow \sqrt{x^2 - \frac{1}{4} + \sqrt{x^2 + x + \frac{1}{4}}} = \sqrt{x^2 - \frac{1}{4} + \left(x + \frac{1}{2}\right)} = \sqrt{x^2 + x + \frac{1}{4}} = x + \frac{1}{2}, \dots$$

Bởi vậy biểu thức ở vế trái của phương trình (1) bằng $2\left(x + \dfrac{1}{2}\right) = 2x + 1$. Kết hợp với (2), phương trình (1) tương đương với

$$\begin{cases} 2x + 1 = (2x + 1)(x^2 + x + 1) \\ x \ge -\dfrac{1}{2} \end{cases} \Leftrightarrow \begin{cases} x(x + 1)(2x + 1) = 0 \\ x \ge -\dfrac{1}{2} \end{cases} \Leftrightarrow x \in \left\{-\frac{1}{2}; 0\right\}.$$

*Kết luận:* Phương trình (1) có hai nghiệm $x = -\dfrac{1}{2}$ và $x = 0$. $\square$

*Nhận xét:* Hầu hết các bạn giải đúng, hoan nghênh các bạn lớp 6, lớp 7 ở Bắc Ninh, Hải Dương, Nam Định, Thanh Hóa, Quảng Bình tham gia và có lời giải tốt. — *NGUYỄN MINH ĐỨC*

## Bài T11/353

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $R$. Các đường thẳng $AB$ và $CD$ cắt nhau tại $P$, $AD$ và $BC$ cắt nhau tại $Q$. Chứng minh rằng $\overrightarrow{OP}\cdot\overrightarrow{OQ} = R^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-t11-353.svg' | relative_url }}" alt="Hình bài T11/353 — Tứ giác nội tiếp ABCD">
  <figcaption>Hình bài T11/353</figcaption>
</figure>

**Lời giải** *(Theo bạn Trần Văn Hạnh, 10A5, THPT Ninh Giang, Hải Dương).*

Lấy $E$ trên $PQ$ sao cho tứ giác $PBCE$ nội tiếp. Ta có $\widehat{PEC} = \widehat{ABC} = \widehat{QDC}$ nên tứ giác $QDCE$ nội tiếp. Suy ra

$$PO^2 - R^2 + QO^2 - R^2 = \mathcal{P}_{P/(O)} + \mathcal{P}_{Q/(O)} = \overline{PC}\cdot\overline{PD} + \overline{QC}\cdot\overline{QB} = \overline{PE}\cdot\overline{PQ} + \overline{QE}\cdot\overline{QP}$$

$$= \overline{PQ}(\overline{PE} - \overline{QE}) = \overline{PQ}^2 = (\overrightarrow{OP} - \overrightarrow{OQ})^2 = OP^2 + OQ^2 - 2\overrightarrow{OP}\cdot\overrightarrow{OQ}.$$

Vậy $\overrightarrow{OP}\cdot\overrightarrow{OQ} = R^2$. $\square$

*Nhận xét:* 1) Rất nhiều bạn giải đúng. 2) Đặt $R = AC \cap BD$. Tương tự ta có $\mathcal{P}_{Q/(O)} + \mathcal{P}_{R/(O)} = QR^2$, $\mathcal{P}_{R/(O)} + \mathcal{P}_{P/(O)} = RP^2$, từ đó suy ra kết quả thú vị: $O$ là trực tâm tam giác $PQR$. 3) Khen ngợi các bạn giải tốt ở Hải Dương, Vĩnh Phúc, Hà Nội, Thái Bình, Thanh Hóa, Nghệ An, Bình Định. — *NGUYỄN MINH HÀ*

## Bài T12/353

*Cho tứ diện $ABCD$ và $M$ là một điểm nằm trong tứ diện. Các đường thẳng $MA, MB, MC, MD$ cắt các mặt $BCD, CDA, DAB, ABC$ tương ứng tại $A', B', C', D'$. Chứng minh rằng thể tích của tứ diện $A'B'C'D'$ không vượt quá $\dfrac{1}{27}$ thể tích của tứ diện $ABCD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-t12-353.svg' | relative_url }}" alt="Hình bài T12/353 — Tứ diện ABCD và tứ diện A'B'C'D'">
  <figcaption>Hình bài T12/353</figcaption>
</figure>

**Lời giải** *(Theo Đinh Ngọc Thái, 11 Toán, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu, Bà Rịa – Vũng Tàu).*

Trước hết, để biểu thị các giao điểm $A', B', C', D'$ chính xác trên hình biểu diễn ta lưu ý rằng $AD' \cap DA' = P \in BC$; $BD' \cap DB' = Q \in CA$; $CD' \cap DC' = R \in AB$,...

Đặt $\dfrac{AM}{AA'} = x$, $\dfrac{BM}{BB'} = y$, $\dfrac{CM}{CC'} = z$, $\dfrac{DM}{DD'} = t$. Gọi $V, V'$; $v_1, v_2, v_3, v_4$; $v'_1, v'_2, v'_3, v'_4$ lần lượt là thể tích các tứ diện $ABCD, A'B'C'D'$; $MBCD, MCDA, MDAB, MABC$; $MB'C'D', MC'D'A', MD'A'B', MA'B'C'$. Thế thì ta có:

$$\frac{v'_1}{v_1} = \frac{MB'}{MB}\cdot\frac{MC'}{MC}\cdot\frac{MD'}{MD} = \frac{1-y}{y}\cdot\frac{1-z}{z}\cdot\frac{1-t}{t} \qquad (1)$$

$$\frac{v_1}{V} = \frac{MA'}{AA'} = 1 - x \qquad (2).$$

Từ (1) và (2) suy ra $\dfrac{v'_1}{V} = \dfrac{(1-x)(1-y)(1-z)(1-t)}{yzt}$. Tương tự ta có ba hệ thức cho $\dfrac{v'_2}{V}, \dfrac{v'_3}{V}, \dfrac{v'_4}{V}$. Cộng theo vế bốn tỉ số ta thu được:

$$\frac{V'}{V} = \frac{v'_1 + v'_2 + v'_3 + v'_4}{V} = \frac{(1-x)(1-y)(1-z)(1-t)}{xyzt}(x + y + z + t) \qquad \text{(i)}.$$

Mặt khác, $\dfrac{v_1 + v_2 + v_3 + v_4}{V} = 1$, từ đó suy ra

$$x + y + z + t = 3 \qquad \text{(ii)}$$

*(suy từ $(1-x) + (1-y) + (1-z) + (1-t) = 1$)*. Do $M$ nằm trong tứ diện $ABCD$ nên $1-x > 0, 1-y > 0, 1-z > 0, 1-t > 0$. Áp dụng BĐT Cauchy rồi rút gọn nhờ (ii), ta được

$$(1-x)(1-y)(1-z) \le \left(\frac{1-x + 1-y + 1-z}{3}\right)^3 = \left(\frac{3-x-y-z}{3}\right)^3 = \left(\frac{t}{3}\right)^3$$

và ba BĐT tương tự (nhờ hoán vị vòng quanh): $(1-y)(1-z)(1-t) \le \left(\dfrac{x}{3}\right)^3$, $(1-z)(1-t)(1-x) \le \left(\dfrac{y}{3}\right)^3$, $(1-t)(1-x)(1-y) \le \left(\dfrac{z}{3}\right)^3$. Nhân theo vế rồi lấy căn bậc 3:

$$\frac{(1-x)(1-y)(1-z)(1-t)}{xyzt} \le \frac{1}{81} \qquad \text{(iii)}.$$

Đối chiếu (i), (ii) và (iii) ta thu được $\dfrac{V'}{V} \le \dfrac{1}{27}$ hay $V' \le \dfrac{1}{27}V$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = t$, tức $M$ là trọng tâm của tứ diện $ABCD$. $\square$

*Nhận xét:* 1) Cần coi trọng khâu vẽ hình biểu diễn chính xác. 2) Bài toán tương tự trong hình học phẳng cho $S' \le \dfrac{1}{4}S$. Một số bạn còn thiết lập được hệ thức $V' = \dfrac{3V\cdot v_1 v_2 v_3 v_4}{(V-v_1)(V-v_2)(V-v_3)(V-v_4)}$. 3) Khen ngợi thêm 4 bạn giải tốt ở Vĩnh Phúc, Hải Dương, Bà Rịa – Vũng Tàu. — *NGUYỄN ĐĂNG PHÁT*

## Bài L1/353

*Cho một nguồn sáng điểm $S$ đứng yên, nằm trên quang trục chính của hệ thấu kính đồng trục gồm thấu kính hội tụ $L_1$ có tiêu cự $f_1$ và thấu kính phân kì $L_2$ có tiêu cự $f_2 = -2f_1$. Khi hai thấu kính đặt sát nhau thì $S$ cách thấu kính $L_1$ một khoảng $d = 3f_1$, và có ảnh tạo bởi hệ là $S'$. Sau đó cả hai thấu kính bắt đầu chuyển động theo hướng ngược chiều nhau với cùng độ lớn vận tốc $v$ (hình vẽ). Hãy xác định độ lớn vận tốc và hướng chuyển động của ảnh $S'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-l1-353.svg' | relative_url }}" alt="Hình bài L1/353 — Hệ hai thấu kính đồng trục L1, L2">
  <figcaption>Hình bài L1/353</figcaption>
</figure>

**Lời giải.** Sơ đồ tạo ảnh: $S \xrightarrow[d_1 \quad d'_1]{L_1} S_1 \xrightarrow[d_2 \quad d'_2]{L_2} S'$.

Khi mỗi thấu kính chuyển động được một khoảng $x$, tại thời điểm $t$ kể từ khi chuyển động, ta có:

$$d_1 = d - x,\quad d'_1 = \frac{d_1 f_1}{d_1 - f_1} = \frac{(d - x)f_1}{d - x - f_1},$$

$$d_2 = 2x - d'_1 = 2x - \frac{(d - x)f_1}{d - x - f_1}, \qquad d'_2 = \frac{d_2 f_2}{d_2 - f_2} = \frac{\left[2x - \dfrac{(d-x)f_1}{d-x-f_1}\right]f_2}{2x - \dfrac{(d-x)f_1}{d-x-f_1} - f_2}.$$

Vì vị trí $S$ cố định nên gọi khoảng cách từ $S$ đến ảnh của hệ $S'$ là $y = SS'$ thì vận tốc của ảnh là $V = y'(t)$. Ta có $y = SS' = d_1 + 2x + d'_2$:

$$y = d + x + \frac{\left[2x - \dfrac{(d-x)f_1}{d-x-f_1}\right]f_2}{2x - \dfrac{(d-x)f_1}{d-x-f_1} - f_2} \Rightarrow y'(t=0) = x'(t)\left\{1 + \frac{1 - 2\left(\dfrac{d}{f_1} - 1\right)^2}{\left[d\left(\dfrac{1}{f_1} + \dfrac{1}{f_2}\right) - 1\right]^2}\right\}$$

(tại $t = 0$ thì $x = 0$). Mà vận tốc chuyển động của thấu kính là $v = x'(t)$, thay $d = 3f_1, f_2 = -2f_1$ vào ta được $V = -27v$.

Vậy vận tốc dịch chuyển của ảnh tại thời điểm ban đầu là $V = 27v$ và ảnh chuyển động theo chiều lại gần điểm $S$ (khoảng cách $y = SS'$ giảm). $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hưng Yên, Nghệ An. — *NGUYỄN XUÂN QUANG*

## Bài L2/353

*Một đoạn mạch điện gồm một điện trở $R$ mắc nối tiếp với một linh kiện $X$ mà hiệu điện thế giữa hai cực của $X$ là $U_X = U_{CB} = a\sqrt{I}$, với $a$ là một hằng số, $I$ là cường độ dòng điện trong mạch (hình vẽ). Biết hiệu điện thế đặt vào hai đầu đoạn mạch có trị số không đổi $U_0$, hãy xác định cường độ dòng điện $I$ trong mạch. Áp dụng với: $U_0 = 24\text{V}$, $R = 5\,\Omega$; $a = 2\,\text{V}/\text{A}^{1/2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/gbkt-l2-353.svg' | relative_url }}" alt="Hình bài L2/353 — Mạch điện R nối tiếp linh kiện X">
  <figcaption>Hình bài L2/353</figcaption>
</figure>

**Lời giải.** Theo bài ra ta có $U_0 = IR + U_X = IR + a\sqrt{I}$. Suy ra

$$IR + a\sqrt{I} - U_0 = 0 \qquad (1).$$

Phương trình (1) có các nghiệm

$$\sqrt{I_1} = \frac{-a + \sqrt{a^2 + 4U_0 R}}{2R} \qquad (2), \qquad \sqrt{I_2} = \frac{-a - \sqrt{a^2 + 4U_0 R}}{2R} \qquad (3).$$

Nghiệm (3) loại vì $\sqrt{I_2} < 0$. Từ (2) suy ra

$$I = \left(\sqrt{I_1}\right)^2 = \frac{\left(-a + \sqrt{a^2 + 4U_0 R}\right)^2}{4R^2}.$$

Thay số với $U_0 = 24\text{V}$; $R = 5\,\Omega$; $a = 2\,\text{V}/\text{A}^{1/2}$ thì

$$I = \frac{\left(-2 + \sqrt{2^2 + 4\cdot 24\cdot 5}\right)^2}{4\cdot 5^2} = 4\text{ (A)}.$$

Vậy cường độ dòng điện trong mạch bằng $I = 4\text{A}$. $\square$

*Nhận xét:* Đông đảo các bạn có lời giải ngắn gọn từ Yên Bái, Bắc Giang, Bắc Ninh, Vĩnh Phúc, Hà Tây, Hà Nội, Hải Dương, Hưng Yên, Quảng Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đắk Lắk, Bà Rịa – Vũng Tàu, Tiền Giang, Bình Định. — *NGUYỄN VĂN THUẬN*
