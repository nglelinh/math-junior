---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 320)"
slug: "12-giai-bai-ky-truoc-320"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 324
month: "06"
year: 2004
magazine_pages: "16–25"
pages: "16–25"
lang: vi
permalink: /thtt/324/12-giai-bai-ky-truoc-320/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/320. (Lớp 6)

*Tổng $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{17} + \dfrac{1}{18}$ bằng $\dfrac{a}{b}$ với $\dfrac{a}{b}$ là phân số tối giản (các mẫu số ở các số hạng của tổng là các số tự nhiên liên tiếp từ $2$ đến $18$). Chứng minh rằng $b$ chia hết cho $2431$.*

**Lời giải.** Ta kí hiệu $M$ là BSCNN của các số tự nhiên liên tiếp $2, 3, \dots, 17, 18$ và lần lượt đặt:

$$M = k_1 = 2k_2 = 3k_3 = \dots = 17k_{17} = 18k_{18}.$$

Quy đồng mẫu số của tổng ta được:

$$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{17} + \frac{1}{18} = \frac{k_1 + k_2 + \dots + k_{17} + k_{18}}{M} \qquad (1)$$

Vì $11$ là số nguyên tố và các bội số khác của nó đều lớn hơn $18$ nên trong các thừa số phụ $k_1, k_2, \dots, k_{17}, k_{18}$ chỉ có duy nhất $k_{11}$ là không chia hết cho $11$ còn tất cả các số còn lại đều chia hết cho $11$. Do đó tổng $(k_1 + k_2 + \dots + k_{17} + k_{18})$ không chia hết cho $11$.

Cũng lí luận hoàn toàn tương tự, ta được tổng $(k_1 + k_2 + \dots + k_{17} + k_{18})$ không chia hết cho $13$ và $17$. Mặt khác, hiển nhiên mẫu số chung $M$ chia hết cho $11, 13, 17$. Do đó khi rút gọn phân số trong vế phải của $(1)$ đến tối giản ta được $\dfrac{a}{b}$, nghĩa là $k_1 + \dots + k_{18} = ta$, $M = tb$ thì $t$ không chia hết cho $11, 13, 17$ nên $b$ vẫn chia hết cho mỗi số nguyên tố $11, 13, 17$. Điều đó có nghĩa là $b$ chia hết cho tích $11 \cdot 13 \cdot 17 = 2431$.

*Nhận xét.*
1. Một số bạn đã mắc sai lầm khi cho rằng $b$ là $M$ (BSCNN của các số tự nhiên liên tiếp $2, 3, \dots, 17, 18$) nên $b$ chia hết cho $11, 13, 17$ (!). Thực tế, sau khi quy đồng mẫu và rút gọn đến tối giản thì $b < M$.
2. Có thể đưa ra nhận xét tổng quát: nếu $p$ là số nguyên tố, $n$ là số tự nhiên thỏa mãn $p < n < 2p$ và tổng $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n-1} + \dfrac{1}{n}$ bằng $\dfrac{a}{b}$ với $\dfrac{a}{b}$ là phân số tối giản thì $b$ chia hết cho $p$.
3. *(Tuyên dương các bạn có lời giải tốt đến từ Nghệ An, Nam Định, Yên Bái, Vĩnh Phúc, Đắk Lắk.)*

*Nguyễn Anh Dũng*

## Bài T2/320. (Lớp 7)

*Tam giác $ABC$ có $AB > AC$, chân đường cao $AH$ nằm trong cạnh $BC$. Đường phân giác của góc $ABC$ và góc $ACB$ cắt $AH$ theo thứ tự tại $E$ và $F$. Chứng minh rằng $BE > EF + FC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/t2-320-phan-giac-cat-duong-cao.svg' | relative_url }}" alt="Hình vẽ Bài T2/320">
</figure>

**Lời giải.** Gọi $I$ là giao điểm của $BE$ và $CF$ thì $\widehat{BAI} = \widehat{CAI} = \dfrac{\widehat{A}}{2}$.

Trong $\triangle ABC$ có $AB > AC$ nên $\widehat{C} > \widehat{B} \Rightarrow 90^\circ - \widehat{C} < 90^\circ - \widehat{B} \Rightarrow \widehat{CAH} < \widehat{BAH} \Rightarrow \widehat{CAH} + \widehat{BAH} < 2\widehat{BAH} \Rightarrow \widehat{BAC} < 2\widehat{BAH} \Rightarrow \dfrac{\widehat{A}}{2} < \widehat{BAH}$. Vậy $\widehat{BAI} < \widehat{BAH}$. Do đó tia $AI$ cắt đoạn thẳng $BE$ tại $I$, ta có $BE = BI + IE$. Cũng từ lập luận trên suy ra $B$ và $I$ nằm ở cùng phía đối với đường thẳng $AH$ còn $B$ và $C$ nằm khác phía đối với $AH$ (gt) nên $I$ và $C$ nằm khác phía đối với $AH$. Do đó $F$ nằm giữa $I$ và $C$, tức là $IC = IF + FC$.

Từ $\widehat{B} < \widehat{C}$ suy ra $\widehat{B}_1 < \widehat{C}_1 \Rightarrow BI > IC \Rightarrow BI + IE > IC + IE = (IF + FC) + IE$ hay

$$BE > (IE + IF) + FC \qquad (1)$$

Theo bất đẳng thức tam giác ta có:

$$IF + IE > EF \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $BE > EF + FC$ (đpcm).

*Nhận xét.* Bài này không khó, nhưng hầu hết các bạn thiếu lập luận chặt chẽ khi viết $BI + IE = BE$ và $IF + FC = IC$. *(Tuyên dương các bạn có lời giải đúng và chặt chẽ đến từ Phú Thọ, Hải Phòng, Hà Tây, Hà Tĩnh, Đắk Lắk, Bình Định, Quảng Ngãi, Thanh Hóa.)*

*Nguyễn Xuân Bình*

## Bài T3/320

*Tìm hai bộ ba số nguyên dương $a \ge b \ge c$ và $x \ge y \ge z$ sao cho tổng ba số của bộ này bằng tích ba số của bộ kia.*

**Lời giải.** Từ giả thiết dẫn đến giải hệ phương trình

$$\begin{cases} a + b + c = xyz & (1) \\ x + y + z = abc & (2) \end{cases}$$

trong đó $a, b, c, x, y, z$ nguyên dương với $a \ge b \ge c$ và $x \ge y \ge z$ $(*)$.

So sánh $a + b + c$ và $abc$ có 3 trường hợp xảy ra:

**1)** Nếu $a + b + c = abc$ $(4)$ thì từ $(*)$ và $(4)$ có $abc \le 3a \Rightarrow bc \le 3$.
- Với $c = 1, b = 1$ thay vào $(4)$ được $a + 2 = a \Rightarrow$ vô nghiệm.
- Với $c = 1, b = 3$ thay vào $(4)$ được $a + 4 = 3a \Rightarrow a = 2 \Rightarrow a < b$ không thỏa mãn.
- Với $c = 1, b = 2$ thay vào $(4)$ được $a + 3 = 2a \Rightarrow a = 3$. Thay vào $(1), (2)$ được $x + y + z = 6 = xyz$. Lập luận như đối với $a, b, c$ ta có nghiệm $z = 1, y = 2, x = 3$.

**2)** Nếu $a + b + c > abc$ thì từ đó và $(*)$ có $abc < 3a \Rightarrow bc < 3$. Xảy ra các khả năng sau:

a) Với $c = 1, b = 1$ thì từ $(1)$ và $(2)$ có

$$x + y + z + 2 = xyz \qquad (5)$$

Nếu $x = y = z = 1$ thì $(5)$ không xảy ra nên $x \ge 2$. Từ đó và $(5), (*)$ có $4x \ge xyz \Rightarrow yz \le 4$. Trong các trường hợp sau, thay giá trị $y, z$ vào $(5)$ để suy ra giá trị $x$ rồi thay vào $(1)$ để tìm được $a$:
- $yz = 1 \Rightarrow y = z = 1 \Rightarrow$ vô nghiệm.
- $yz = 2 \Rightarrow y = 2, z = 1 \Rightarrow x = 5 \Rightarrow a = 8$.
- $yz = 3 \Rightarrow y = 3, z = 1 \Rightarrow x = 3 \Rightarrow a = 7$.
- $yz = 4$. Nếu $y = 4, z = 1$ thì vô nghiệm. Nếu $y = 2, z = 2$ thì $x = 2 \Rightarrow a = 6$.

b) Với $c = 1, b = 2$ thì $x \ge 2$, từ $(1)$ và $(2)$ có

$$x + y + z + 6 = 2xyz \qquad (6)$$

Từ $(6), (*)$ có $6x \ge 2xyz \Rightarrow yz \le 3$. Trong các trường hợp sau thay giá trị $y, z$ vào $(6)$ để suy ra giá trị $x$ rồi thay vào $(1)$ để tìm được $a$:
- $yz = 1 \Rightarrow y = z = 1 \Rightarrow x = 8 \Rightarrow a = 5$.
- $yz = 2 \Rightarrow y = 2, z = 1 \Rightarrow x = 3 \Rightarrow a = 3$.
- $yz = 3 \Rightarrow y = 3, z = 1 \Rightarrow$ vô nghiệm.

**3)** Nếu $a + b + c < abc \Leftrightarrow x + y + z > xyz$. Nếu thay thế bộ ba số $(x, y, z)$ bởi $(a, b, c)$ thì ta gặp lại trường hợp 2 khi giải hệ phương trình $(1), (2)$, nghĩa là tráo đổi hai bộ nghiệm $(a, b, c)$ và $(x, y, z)$ cho nhau ta được nghiệm khác.

Tóm lại hệ phương trình $(1), (2)$ với $a \ge b \ge c$, $x \ge y \ge z$ có $7$ nghiệm $(a, b, c, x, y, z)$ như sau:

$$(3, 2, 1, 3, 2, 1), \; (8, 1, 1, 5, 2, 1), \; (7, 1, 1, 3, 3, 1), \; (6, 1, 1, 2, 2, 2), \; (5, 2, 1, 8, 1, 1), \; (3, 3, 1, 7, 1, 1), \; (2, 2, 2, 6, 1, 1).$$

*Nhận xét.* *(Tuyên dương các bạn có lời giải gọn, đầy đủ đến từ Vĩnh Phúc, Hà Tây, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Bạc Liêu.)*

*Việt Hải*

## Bài T4/320

*Giải phương trình $(x - 2)\sqrt{x - 1} - \sqrt{2}x + 2 = 0 \quad (1)$.*

**Lời giải.** Điều kiện để phương trình $(1)$ có nghĩa là $x \ge 1$ $(*)$.

Đặt $\sqrt{x - 1} = y$ ($y \ge 0$) $\Rightarrow x = y^2 + 1$. Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow (y^2 - 1)y - \sqrt{2}(y^2 + 1) + 2 = 0 \\
&\Leftrightarrow y^3 - \sqrt{2}y^2 - y + 2 - \sqrt{2} = 0 \\
&\Leftrightarrow (y^3 - \sqrt{2}y^2 + y^2) - (y^2 - \sqrt{2}y + y) - (\sqrt{2}y - 2 + \sqrt{2}) = 0 \\
&\Leftrightarrow y^2(y - \sqrt{2} + 1) - y(y - \sqrt{2} + 1) - \sqrt{2}(y - \sqrt{2} + 1) = 0 \\
&\Leftrightarrow (y - \sqrt{2} + 1)(y^2 - y - \sqrt{2}) = 0.
\end{aligned}$$

Xảy ra 2 trường hợp:
- $y - \sqrt{2} + 1 = 0 \Leftrightarrow y = \sqrt{2} - 1 \Rightarrow x = (\sqrt{2} - 1)^2 + 1 = 4 - 2\sqrt{2}$ thỏa mãn $(*)$.
- $y^2 - y - \sqrt{2} = 0$. Giải PT này với $y \ge 0$ được $y = \dfrac{1 + \sqrt{1 + 4\sqrt{2}}}{2}$, suy ra

$$x = \left(\frac{1 + \sqrt{1 + 4\sqrt{2}}}{2}\right)^2 + 1 = \frac{3 + 2\sqrt{2} + \sqrt{1 + 4\sqrt{2}}}{2}$$

thỏa mãn $(*)$.

Vậy phương trình $(1)$ có hai nghiệm là $x = 4 - 2\sqrt{2}$ và $x = \dfrac{3 + 2\sqrt{2} + \sqrt{1 + 4\sqrt{2}}}{2}$.

*Nhận xét.* *(Hầu hết các bạn đều giải đúng. Tuyên dương các bạn có lời giải tốt đến từ Bắc Giang, Vĩnh Phúc, Hà Tây, Hà Nam, Thanh Hóa, Nghệ An, Đắk Lắk, Khánh Hòa, TP. Hồ Chí Minh.)*

*Trần Hữu Nam*

## Bài T5/320

*Tìm giá trị lớn nhất của biểu thức $\sqrt{4x - x^3} + \sqrt{x + x^3}$ với $0 \le x \le 2$.*

**Lời giải.** Gọi $A$ là biểu thức đã cho, với $0 \le x \le 2$, ta có $A$ là xác định và không âm. Viết $2A = \sqrt{2}\sqrt{8x - 2x^3} + 2\sqrt{x + x^3}$ và áp dụng bất đẳng thức Bu-nhi-a-cốp-xki cho các cặp số $(\sqrt{2}, 2)$ và $(\sqrt{8x - 2x^3}, \sqrt{x + x^3})$ ta được:

$$4A^2 \le 6(9x - x^3) \qquad (1)$$

Viết $B = 9x - x^3 = x(9 - x^2)$, ta có $B^2 = \dfrac{1}{2} \cdot 2x^2(9 - x^2)^2$. Áp dụng BĐT Cô-si cho ba số không âm $2x^2, 9 - x^2, 9 - x^2$, ta được:

$$B^2 \le 3 \cdot 6^2 \qquad (2)$$

Suy ra $4A^2 \le 6B \le 36\sqrt{3}$ hay $A \le 3\sqrt[4]{3}$. Đẳng thức cuối cùng xảy ra khi và chỉ khi đẳng thức xảy ra ở $(1)$ và $(2)$, nghĩa là:

$$\begin{cases} 0 \le x \le 2 \\ \dfrac{\sqrt{8x - 2x^3}}{\sqrt{2}} = \dfrac{\sqrt{x + x^3}}{2} \\ 2x^2 = 9 - x^2 \end{cases} \Leftrightarrow x = \sqrt{3}.$$

Vậy giá trị lớn nhất của biểu thức $A$ là $3\sqrt[4]{3}$, đạt được tại $x = \sqrt{3}$.

*Nhận xét.* *(Hầu hết các bạn giải đúng; một số bạn chưa chỉ ra giá trị của $x$ đạt cực đại. Tuyên dương các bạn có lời giải tốt đến từ Hà Tĩnh, Phú Thọ, Hải Phòng, Vĩnh Phúc, Nam Định, Thanh Hóa, Đắk Lắk, Tiền Giang.)*

*Phan Doãn Thoại*

## Bài T6/320

*Hai đường tròn tâm $O$ và tâm $O'$ cắt nhau tại $P$ và $Q$. Tiếp tuyến chung của chúng gần $P$ tiếp xúc với đường tròn $(O)$ tại $A$ và với đường tròn $(O')$ tại $B$. Tiếp tuyến của $(O)$ tại $P$ cắt $(O')$ tại $C$ và tiếp tuyến của $(O')$ tại $P$ cắt $(O)$ tại $D$. Gọi $M$ là điểm đối xứng của $P$ qua điểm giữa của $AB$. Đường thẳng $AP$ cắt $BC$ tại $E$ và đường thẳng $BP$ cắt $AD$ tại $F$. Chứng minh rằng $AMBEQF$ là lục giác nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/t6-320-luc-giac-noi-tiep.svg' | relative_url }}" alt="Hình vẽ Bài T6/320">
</figure>

**Lời giải.** Do $AB$ là tiếp tuyến chung của 2 đường tròn nên: $\widehat{PAB} = \widehat{AQP}$, $\widehat{PBA} = \widehat{PQB}$. Suy ra $\widehat{AQB} = \widehat{PAB} + \widehat{PBA} = 180^\circ - \widehat{APB}$.

Mà $\widehat{APB} = \widehat{AMB}$ (vì $P$ đối xứng với $M$ qua trung điểm $AB$ nên $APBM$ là hình bình hành). Do đó $\widehat{AQB} + \widehat{AMB} = 180^\circ$, suy ra tứ giác $AMBQ$ nội tiếp được hay $A, M, B, Q$ là 4 điểm đồng viên $(1)$.

Vì $CP$ là tiếp tuyến của đường tròn tâm $O$ nên $\widehat{PDQ} = \widehat{CPQ}$. Lại có $\widehat{PDQ} = \widehat{QAP}$, $\widehat{QPC} = \widehat{QBC}$ nên $\widehat{QAE} = \widehat{QBE}$ tức 4 điểm $Q, A, B, E$ đồng viên $(2)$.

Tương tự có 4 điểm $A, F, Q, B$ đồng viên $(3)$.

Vì với 3 điểm không thẳng hàng có 1 đường tròn duy nhất đi qua nên 6 điểm $A, M, B, E, Q, F$ đồng viên (do $(1), (2), (3)$ và vì dễ thấy 3 đường tròn trên là một). Vậy $AMBEQF$ là lục giác nội tiếp.

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Hà Tây, Hà Nam, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Khánh Hòa, Đắk Lắk.)*

*Vũ Kim Thủy*

## Bài T7/320

*Dựng tam giác $ABC$ biết ba điểm $P, Q, R$ trong đó $P$ là điểm đối xứng của $A$ qua $B$, $Q$ là điểm đối xứng của $B$ qua $C$, $R$ là điểm đối xứng của $C$ qua $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/t7-320-dung-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ Bài T7/320">
</figure>

**Lời giải.** *(Của bạn Ngô Phan Xuân Thi, 9A1, THCS Lí Tự Trọng, Tam Kỳ, Quảng Nam).*

*Phân tích.* Giả sử đã dựng được tam giác $ABC$ thỏa mãn điều kiện đề bài. Gọi $M$ là trung điểm của $PQ$, $N$ là giao điểm của $RM$ và $AP$. Ta thấy: $CM$ là đường trung bình của $\triangle BPQ$ nên $CM \parallel BP \Rightarrow NM = NR$ (vì $AC = AR$) $(1)$ và $CM = \dfrac{AP}{4}$ (vì $BP = BA$).

Vì $M, B, P$ nằm cùng phía đối với đường thẳng $AC$ nên tia $RM$ cắt đoạn $AP$ tại $N$. Vì $AN$ là đường trung bình của $\triangle RCM$ nên $CM = 2AN$.

Vậy: $\dfrac{1}{4} AP = 2AN \Rightarrow \dfrac{1}{8} AP = AN \Rightarrow \dfrac{1}{7} PN = AN$ $(2)$.

Từ $(1), (2)$ suy ra cách dựng điểm $A$ và từ đó dựng được tam giác $ABC$.

*Cách dựng:*
- Dựng $M$ là trung điểm $PQ$.
- Dựng $N$ là trung điểm $RM$.
- Dựng $A$ thuộc tia đối của tia $NP$ sao cho $NA = \dfrac{1}{7} NP$.
- Dựng $B$ là trung điểm $AP$.
- Dựng $C$ là trung điểm $BQ$.

*Chứng minh:* Theo cách dựng $NR = NM$ $(3)$ và $AN = \dfrac{1}{8} AP = \dfrac{1}{4} BP = \dfrac{1}{2} CM$ $(4)$. Từ $(3), (4)$ với chú ý rằng $MC \parallel AN$ ta có: $A$ là trung điểm của $CR$. Đương nhiên $B, C$ là trung điểm của $AP, BQ$.

*Biện luận:* Bài toán có một nghiệm hình duy nhất. Chú ý rằng $A, B, C$ không thẳng hàng $\Leftrightarrow P, Q, R$ không thẳng hàng.

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt đến từ Hà Nam, Thanh Hóa, Vĩnh Phúc, Nam Định, Hải Phòng, Bà Rịa – Vũng Tàu.)*

*Nguyễn Minh Hà*

## Bài T8/320

*Chứng minh các đẳng thức sau với số nguyên dương $n$:*

a) $\displaystyle\sum_{k=1}^n \frac{(-1)^{k-1}}{2k - 1} C_n^k \cdot C_{n+k-1}^{k-1} = 1$

b) $\displaystyle\sum_{k=1}^n \frac{(-1)^{k-1} \cdot k^n}{2k - 1} C_n^k = \frac{(n!)^2 \cdot 2^n}{(2n)!}$

**Lời giải.** *(Của bạn Lương Xuân Bách, 11 Toán, THPT chuyên Hưng Yên).*

Giả sử $\alpha_1, \alpha_2, \dots, \alpha_n$ là các hằng số cho trước. Xét

$$F(x) = \frac{(x - \alpha_1)(x - \alpha_2)\dots(x - \alpha_n)}{(x + 1)(x + 2)\dots(x + n)(2x + 1)} \qquad (1)$$

Ta biểu diễn $F(x)$ dưới dạng

$$F(x) = \frac{a_1}{x + 1} + \frac{a_2}{x + 2} + \dots + \frac{a_n}{x + n} + \frac{a_{n+1}}{2x + 1} \qquad (2)$$

Quy đồng mẫu số và cho $x$ lần lượt các giá trị $x = -1, -2, \dots, -n, -\dfrac{1}{2}$ ta thu được (với $1 \le k \le n$):

$$a_1 = \frac{(\alpha_1 + 1)\dots(\alpha_n + 1)(-1)^{n-1}}{(n - 1)!}, \quad a_2 = \frac{(\alpha_1 + 2)\dots(\alpha_n + 2)(-1)^{n-2}}{1!(n - 2)! \cdot 3}, \quad \dots$$

$$a_k = \frac{(\alpha_1 + k)(\alpha_2 + k)\dots(\alpha_n + k)}{(k - 1)!(n - k)!} \cdot \frac{(-1)^{n-k}}{2k - 1}$$

và

$$a_{n+1} = \frac{(2\alpha_1 + 1)\dots(2\alpha_n + 1)(-1)^n}{1 \cdot 3 \cdot 5 \cdots (2n - 1)}.$$

Đặt $\varphi(x) = \displaystyle\prod_{i=1}^n (x + \alpha_i) = \prod_{i=1}^n (\alpha_i + x)$.

Từ $(1)$ và $(2)$ cho $x = 0$ ta được:

$$\frac{\varphi(1)(-1)^{n-1}}{(n - 1)!} + \frac{\varphi(2)(-1)^{n-2}}{2!(n - 2)! \cdot 3} + \dots + \frac{\varphi(n)}{n!} \cdot \frac{1}{2n - 1} + \frac{(2\alpha_1 + 1)(2\alpha_2 + 1)\dots(2\alpha_n + 1)(-1)^n}{1 \cdot 3 \cdot 5 \cdots (2n - 1)} = \frac{(-1)^n \alpha_1 \dots \alpha_n}{n!}$$

$$\Leftrightarrow -C_n^1 \varphi(1) + \frac{1}{3} C_n^2 \varphi(2) - \dots + \frac{(-1)^n}{2n - 1} C_n^n \varphi(n) + n! \frac{(2\alpha_1 + 1)\dots(2\alpha_n + 1)}{1 \cdot 3 \cdot 5 \cdots (2n - 1)} = \alpha_1 \alpha_2 \dots \alpha_n \qquad (3)$$

a) Ở $(3)$ cho $\alpha_1 = 0, \alpha_2 = 1, \alpha_3 = 2, \dots, \alpha_n = n - 1$ ta thu được:

$$\sum_{k=1}^n \frac{(-1)^k}{2k - 1} C_n^k C_{n+k-1}^{k-1} + 1 = 0 \Leftrightarrow \text{đẳng thức a)}$$

(chú ý rằng $\dfrac{\varphi(k)}{k!} = C_{n+k-1}^{k-1}$).

b) Ở $(3)$ cho $\alpha_1 = \alpha_2 = \dots = \alpha_n = 0$ ta thu được:

$$\sum_{k=1}^n \frac{(-1)^k}{2k - 1} k^n C_n^k + \frac{n!}{1 \cdot 3 \cdot 5 \cdots (2n - 1)} = 0.$$

Vì $\dfrac{n!}{1 \cdot 3 \cdot 5 \cdots (2n - 1)} = \dfrac{(n!)^2 \cdot 2^n}{(2n)!}$ nên ta thu được đẳng thức b).

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt: Trần Hữu Hiếu – Phú Thọ, Lê Công Tuyến – Vĩnh Phúc, Trần Quốc Ngân – TP. HCM, Nguyễn Minh Trường – Hải Phòng, Đỗ Hoàng Khiêm – ĐHSP Hà Nội.)*

*Đặng Hùng Thắng*

## Bài T9/320

*Giải hệ phương trình $n$ ẩn sau với số nguyên dương $n$:*

$$\begin{cases} \sqrt{x_1} + \sqrt{x_2} + \dots + \sqrt{x_n} = n \\ \sqrt{x_1 + 8} + \sqrt{x_2 + 8} + \dots + \sqrt{x_n + 8} = 3n \end{cases}$$

*Hãy tổng quát hóa bài toán.*

**Lời giải.** Điều kiện của hệ phương trình (HPT) là $x_i \ge 0$ với mọi $i = 1, 2, \dots, n$.

**Cách 1.** Nhận xét: Với mọi $x \in \mathbb{R}, x \ge 0$, $3\sqrt{x + 8} \ge \sqrt{x} + 8$. Thật vậy $9(x + 8) - (\sqrt{x} + 8)^2 = 8(\sqrt{x} - 1)^2 \ge 0$. Đẳng thức xảy ra khi $x = 1$.

Áp dụng vào bài toán: $3\displaystyle\sum_{i=1}^n \sqrt{x_i + 8} \ge \sum_{i=1}^n (\sqrt{x_i} + 8)$. Nhưng ta thấy cả hai vế đều bằng $9n$. Do đó $x_1 = x_2 = \dots = x_n = 1$ là nghiệm duy nhất của HPT.

**Cách 2.** HPT đã cho tương đương với:

$$\begin{cases} \displaystyle\sum_{i=1}^n (\sqrt{x_i + 8} + \sqrt{x_i}) = 4n \\ \displaystyle\sum_{i=1}^n (\sqrt{x_i + 8} - \sqrt{x_i}) = 2n \end{cases}$$

PT sau tương đương với $\displaystyle\sum_{i=1}^n \frac{8}{\sqrt{x_i + 8} + \sqrt{x_i}} = 2n$.

Nhưng theo BĐT Bu-nhi-a-cốp-xki:

$$8n^2 = \left(\sum_{i=1}^n (\sqrt{x_i + 8} + \sqrt{x_i})\right)\left(\sum_{i=1}^n \frac{8}{\sqrt{x_i + 8} + \sqrt{x_i}}\right) \ge (2\sqrt{2}n)^2 = 8n^2.$$

Do đó $\sqrt{x_1 + 8} + \sqrt{x_1} = \sqrt{x_2 + 8} + \sqrt{x_2} = \dots = \sqrt{x_n + 8} + \sqrt{x_n}$. Chú ý nếu $y > x \ge 0$ thì $\sqrt{y + 8} + \sqrt{y} > \sqrt{x + 8} + \sqrt{x}$. Bởi vậy $x_1 = x_2 = \dots = x_n = 1$.

Một số bạn giải theo cách thứ ba: dựa vào tính chất "đối với mọi đường gấp khúc $A_0 A_1 A_2 \dots A_n$: $A_0 A_1 + A_1 A_2 + \dots + A_{n-1} A_n \ge A_0 A_n$".

**Tổng quát hóa:** Hệ phương trình

$$\begin{cases} \displaystyle\sum_{i=1}^n \sqrt{x_i} = n \\ \displaystyle\sum_{i=1}^n \sqrt{x_i + b^2 - 1} = bn \end{cases} \qquad (1)$$

trong đó $n \in \mathbb{N}^*$, $b \in \mathbb{R}$, $b > 1$, có nghiệm duy nhất $x_1 = x_2 = \dots = x_n = 1$.

*Nhận xét.*
1. Nếu $m$ là số tự nhiên chẵn, $m \ge 4$ và $\alpha, a, b$ là các số thực dương thỏa mãn $\alpha \sqrt[m]{x + a} \ge \sqrt[m]{x} + b$ với mọi $x \ge 0$ (đẳng thức khi và chỉ khi $x = u$), thì HPT $\sum \sqrt[m]{x_i} = \sqrt[m]{u} \cdot n$, $\sum \sqrt[m]{x_i + a} = \sqrt[m]{u + a} \cdot n$ có nghiệm duy nhất $x_1 = \dots = x_n = u$.
2. HPT tổng quát dạng $\sum \sqrt{x_i + a} = pn$, $\sum \sqrt{x_i + c} = qn$ (với $p > q > 0$, $a - c = p^2 - q^2$) khi đổi biến $t_i = \dfrac{x_i + c}{q^2}$, $b = \dfrac{p}{q}$ sẽ trở về HPT $(1)$.
3. *(Tòa soạn nhận được lời giải của gần 200 bạn. Tuyên dương các bạn THCS có lời giải tốt đến từ Vĩnh Phúc, Hà Tây, Hải Phòng, Thanh Hóa, Nghệ An, TP Hồ Chí Minh, Đắk Lắk.)*

*Nguyễn Minh Đức*

## Bài T10/320

*Tìm giá trị lớn nhất của hàm số $f(x) = \sqrt{2}\sin x + \sqrt{15 - 10\sqrt{2}\cos x}$.*

**Lời giải.**

**Cách 1.** *(Của đa số các bạn).* Nhận xét rằng hàm số đã cho xác định trên toàn trục thực $\mathbb{R}$ và $f(x) = \sqrt{2}\sin x + \sqrt{5}\sqrt{3 - 2\sqrt{2}\cos x}$. Tiếp theo, áp dụng BĐT Bu-nhi-a-cốp-xki cho hai bộ số $(1, \sqrt{5})$ và $(\sqrt{2}\sin x, \sqrt{3 - 2\sqrt{2}\cos x})$, ta thu được:

$$[f(x)]^2 \le (1 + 5)(2\sin^2 x + 3 - 2\sqrt{2}\cos x) = 6\left[6 - (\sqrt{2}\cos x + 1)^2\right] \le 6^2.$$

Do đó $f(x) \le 6$. Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases} \sqrt{2}\cos x + 1 = 0 \\ \dfrac{\sqrt{2}\sin x}{1} = \dfrac{\sqrt{3 - 2\sqrt{2}\cos x}}{\sqrt{5}} \end{cases} \text{ hay } \begin{cases} \cos x = -\dfrac{1}{\sqrt{2}} \\ \sin x = \dfrac{1}{\sqrt{2}} \end{cases} \text{ hay } x = \frac{3\pi}{4} + 2k\pi \; (k \in \mathbb{Z}).$$

*(Chú ý: bản in ghi nhầm $-\dfrac{\pi}{4} + 2k\pi$ ở Cách 1; giá trị đúng như ở Cách 2 là $x = \dfrac{3\pi}{4} + 2k\pi$.)*

**Cách 2.** *(Cao Thị Tĩnh, 11A2 Toán, ĐHKHTN, ĐHQG Hà Nội và của nhiều bạn).* Đặt $\sqrt{2}\cos x = t$ thì $-\sqrt{2} \le t \le \sqrt{2}$ và $|\sqrt{2}\sin x| = \sqrt{2 - t^2}$. Dễ thấy, để xác định giá trị lớn nhất của $f(x)$ chỉ cần xét các giá trị $x$ để $\sin x \ge 0$. Khi đó, xét hàm số $g(t) = \sqrt{2 - t^2} + \sqrt{15 - 10t}$.

Khi đó $g'(t) = \dfrac{-t}{\sqrt{2 - t^2}} - \dfrac{5}{\sqrt{15 - 10t}}$ *(bản in ghi nhầm $\sqrt{1 - t^2}$ ở mẫu)*.

$g'(t) = 0$ khi $\dfrac{-t}{\sqrt{2 - t^2}} = \dfrac{5}{\sqrt{15 - 10t}}$ hay

$$\begin{cases} t < 0, \; t \ne \pm\sqrt{2}, \; t \ne \dfrac{15}{10} \\ t\sqrt{15 - 10t} = -5\sqrt{2 - t^2} \end{cases} \Leftrightarrow t = -1.$$

Ta thấy $g'(t) > 0$ khi $t \in (-\sqrt{2}, -1)$ và $g'(t) < 0$ khi $t \in (-1, \sqrt{2})$. Vậy $g(t)$ đạt giá trị lớn nhất (trùng với giá trị cực đại) tại $t = -1$ và $g(-1) = 6$. Suy ra giá trị lớn nhất của $f(x)$ bằng $6$ khi $x = \dfrac{3\pi}{4} + 2k\pi$ ($k \in \mathbb{Z}$).

*Nhận xét.* *(Tuyên dương các bạn nhỏ tuổi giải đúng bài này đến từ Hà Nội, Thanh Hóa, Phú Thọ, Vĩnh Phúc.)*

*Nguyễn Văn Mậu*

## Bài T11/320

*Gọi $r$ và $R$ lần lượt là bán kính các đường tròn nội tiếp và ngoại tiếp của một tam giác $ABC$. Gọi $p$ và $p'$ lần lượt là chu vi $\triangle ABC$ và $\triangle A'B'C'$, trong đó $A', B', C'$ là các tiếp điểm của đường tròn nội tiếp với các cạnh của $\triangle ABC$. Chứng minh rằng $\dfrac{r}{R} \le \dfrac{p'}{p} \le \dfrac{1}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/t11-320-tam-giac-tiep-diem.svg' | relative_url }}" alt="Hình vẽ Bài T11/320">
</figure>

**Lời giải.**

a) Đặt $BC = a, AC = b, AB = c$, ta có $AC' = AB' = \dfrac{b + c - a}{2} = \dfrac{p - 2a}{2}$;

$$B'C' = 2AB' \sin(A/2) = (p - 2a)\sin(A/2); \quad A'C' = (p - 2b)\sin(B/2); \quad A'B' = (p - 2c)\sin(C/2).$$

Sử dụng định lí hàm số côsin cho $\triangle ABC$, công thức $\cos A = 1 - 2\sin^2(A/2)$, đồng thời áp dụng BĐT Cô-si cho hai số dương ta được:

$$\sin(A/2) = \sqrt{\frac{1 - \cos A}{2}} = \sqrt{\frac{(p - 2b)(p - 2c)}{4bc}} \le \frac{1}{2}\left(\frac{p - 2b}{2b} + \frac{p - 2c}{2c}\right).$$

Từ đó:

$$B'C' + C'A' + A'B' \le \frac{1}{2}\left[\left(\frac{p - 2b}{2b} + \frac{p - 2c}{2c}\right)(p - 2a) + \left(\frac{p - 2c}{2c} + \frac{p - 2a}{2a}\right)(p - 2b) + \left(\frac{p - 2a}{2a} + \frac{p - 2b}{2b}\right)(p - 2c)\right]$$

$$\Leftrightarrow p' \le \frac{p}{2} \Leftrightarrow \frac{p'}{p} \le \frac{1}{2} \qquad (1)$$

b) Mặt khác: $B'C'^2 = 2r^2 - 2r^2 \cos\widehat{B'IC'} = 2r^2(1 + \cos A) = 4r^2 \cos^2\dfrac{A}{2}$ $(2)$.

Sử dụng BĐT $\dfrac{1}{2}(\sin x + \sin y) \le \sin\left(\dfrac{x + y}{2}\right)$ với mọi $x, y \in (0, \pi)$ ta thu được:

$$\sin A + \sin B + \sin C \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \Leftrightarrow \frac{a + b + c}{2R} \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \Leftrightarrow p \le 2R\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right).$$

Từ $(2)$ suy ra:

$$\frac{pr}{R} \le 2r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) = B'C' + C'A' + A'B' = p'.$$

Do đó $\dfrac{p'}{p} \ge \dfrac{r}{R}$ $(3)$. Từ $(1), (3)$ suy ra điều phải chứng minh. Đẳng thức ở $(1)$ hay $(3)$ xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét.* Một số bạn giải bằng định lí L. Euler ($S_{A'B'C'} = \dfrac{1}{4} S_{ABC}\left(1 - \dfrac{OI^2}{R^2}\right)$, $OI^2 = R^2 - 2Rr$); từ đó hai bạn Lưu Đức Minh và Lưu Bá Tâm (Thanh Hóa) đề xuất mở rộng cho điểm $M$ bất kì trong $\triangle ABC$. *(Tuyên dương các bạn có lời giải gọn đến từ Hà Nội, Bắc Giang, Vĩnh Phúc, Hưng Yên, Hải Phòng, Điện Biên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Đà Nẵng, Khánh Hòa, Đồng Nai, TP. Hồ Chí Minh.)*

*Hồ Quang Vinh*

## Bài T12/320

*Cho hình lập phương $ABCDA_1 B_1 C_1 D_1$ cạnh $AB = a$. Qua điểm $E$ trên cạnh $CD$ ($E$ khác $C, D$) dựng đường thẳng cắt các đường thẳng $AA_1$ và $B_1 C_1$ tại $M$ và $N$ theo thứ tự. Qua điểm $M$ dựng đường thẳng cắt các đường thẳng $BC$ và $C_1 D_1$ lần lượt tại $F$ và $P$. Hãy xác định vị trí điểm $E$ sao cho tam giác $MNP$ có chu vi nhỏ nhất và tính chu vi đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/t12-320-hinh-lap-phuong-mnp.svg' | relative_url }}" alt="Hình vẽ Bài T12/320">
</figure>

**Lời giải.** *(Dựa theo Nguyễn Tuyết Mai, 12A, THPT NK Ngô Sĩ Liên, Bắc Giang).*

Vị trí của điểm $E$ cần tìm trên cạnh $CD$ của hình lập phương đã cho hoàn toàn được xác định bởi tỉ số $\dfrac{EC}{ED} = x$ ($x > 0$). Ta tính tỉ số này.

Sử dụng tính chất một mặt phẳng cắt hai mặt phẳng song song theo hai giao tuyến song song, từ các cặp mặt phẳng song song $ADD_1 A_1, BCC_1 D_1$; $A_1 B_1 C_1 D_1, ABCD$ và $ABB_1 A_1, DCC_1 D_1$ ta được: $DM \parallel CN$, $MD_1 \parallel FC_1$, $AE \parallel A_1 N$, $AF \parallel A_1 P$, $MB_1 \parallel EC_1$.

Từ đó, theo định lí Ta-lét ta được:

$$x = \frac{EC}{ED} = \frac{EN}{EM} = \frac{AA_1}{AM} = \frac{FP}{FM} = \frac{C_1 N}{C_1 B_1} = \frac{C_1 P}{C_1 D_1} \qquad (1)$$

Lại vì $AA_1 = C_1 B_1 = C_1 D_1 = a$, thay vào $(1)$, ta được:

$$x = \frac{a}{AM} = \frac{C_1 N}{a} = \frac{C_1 P}{a} \qquad (2)$$

Từ $(2)$ ta được các hệ thức sau:

$$AM = \frac{a}{x}; \qquad C_1 N = C_1 P = ax \qquad (3)$$

Nhận xét thêm rằng, với mọi vị trí của $E$ trên đoạn $CD$ và nói chung, với điểm $E$ bất kì thuộc đường thẳng $CD$ ta luôn có: $AM \cdot C_1 N = AM \cdot C_1 P = a^2$ (không đổi) $(4)$.

Ngoài ra, trong mặt phẳng $A_1 B_1 C_1 D_1$ ta có $\triangle A_1 C_1 N = \triangle A_1 C_1 P$ (c.g.c) nên ta được $A_1 N = A_1 P$; suy ra $MN = MP$ $(5)$.

Tam giác $C_1 NP$ vuông cân ở $C_1$ nên ta được:

$$NP = \sqrt{C_1 N^2 + C_1 P^2} = ax\sqrt{2} \qquad (6)$$

Vì $E$ thuộc đoạn $CD$, $AE \parallel A_1 N$ nên $N$ thuộc tia đối của tia $C_1 B_1$, $M$ thuộc tia đối của tia $AA_1$ và $MD_1 \parallel FC_1$ nên ta suy ra $F$ thuộc đoạn $BC$ và $P$ thuộc tia đối của tia $C_1 D_1$.

Theo định lí Pi-ta-go, ta được:

$$MP^2 = MA_1^2 + A_1 P^2 = (AA_1 + AM)^2 + (A_1 D_1^2 + D_1 P^2) = A_1 D_1^2 + (AA_1 + AM)^2 + (D_1 C_1 + C_1 P)^2.$$

Thay $AA_1 = D_1 C_1 = a$ và đối chiếu với $(3)$, ta được:

$$MP^2 = a^2 + \left(a + \frac{a}{x}\right)^2 + (a + ax)^2 = a^2\left(1 + x + \frac{1}{x}\right)^2.$$

Sau đó, đối chiếu với $(5)$, ta được:

$$MN = MP = a\left(1 + x + \frac{1}{x}\right) \qquad (7)$$

Cuối cùng, từ $(6)$ và $(7)$ ta được biểu thức của chu vi $p(x)$ của tam giác $MNP$ (tính theo $a$ và $x$):

$$p(x) = ax\sqrt{2} + 2a\left(1 + x + \frac{1}{x}\right) = a\left[(2 + \sqrt{2})x + \frac{2}{x} + 2\right] \qquad (8)$$

Áp dụng BĐT về trung bình cộng và trung bình nhân, ta được:

$$p(x) \ge 2a\left(1 + \sqrt{4 + 2\sqrt{2}}\right) \qquad (9)$$

Đẳng thức xảy ra ở $(9)$ khi và chỉ khi:

$$(2 + \sqrt{2})x = \frac{2}{x} > 0 \Leftrightarrow x = \frac{EC}{ED} = \sqrt{2 - \sqrt{2}}.$$

Vậy chu vi nhỏ nhất của $\triangle MNP$ là $2a\left(1 + \sqrt{4 + 2\sqrt{2}}\right)$.

*Chú thích:* Ta có thể dựng các điểm $N, M$ và $F, P$ theo trình tự sau:
- Nối $AE$ rồi trong $\text{mp}(A_1 B_1 C_1 D_1)$ qua $A_1$ dựng đường thẳng song song với $AE$ cắt đường thẳng $B_1 C_1$ ở $N$. Sau đó, trong mặt phẳng $(EAA_1 N)$ dựng giao điểm $M$ của $AA_1$ và $EN$.
- Trong mặt phẳng $(BCC_1 B_1)$ qua $C_1$ dựng đường thẳng song song với $MD_1$, cắt $BC$ tại $F$, sau đó trong $\text{mp}(C_1 D_1 MF)$ dựng giao điểm $P$ của $C_1 D_1$ và $MF$.

*Nhận xét.* *(Chỉ có 55% các bạn tham gia cho lời giải đúng. Tuyên dương các bạn có lời giải tốt đến từ Bắc Giang, Vĩnh Phúc, Phú Thọ, Hải Dương, Thanh Hóa, Nghệ An.)*

*Nguyễn Đăng Phất*

## Bài L1/320

*Cho mạch điện như hình vẽ:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/l1-320-mach-dien-rlc-khoa-k.svg' | relative_url }}" alt="Hình vẽ Bài L1/320 — Mạch điện RLC có khóa K">
</figure>

*$u_{AB} = 180\sqrt{2}\sin\omega t \text{ (V)}$, $L = 0{,}4\text{ (H)}$. Khi khóa $K$ đóng và khi $K$ mở biểu thức của dòng điện lần lượt là:*

$$i_{\text{đ}} = 2\sqrt{2}\sin\left(\omega t + \frac{\pi}{3}\right) \text{ (A)}, \qquad i_m = 2\sqrt{6}\sin\left(\omega t - \frac{\pi}{6}\right) \text{ (A)}.$$

*1) Chứng minh rằng $r = 0$. 2) Xác định $R, Z_L, Z_C$. 3) Xác định chu kì của dòng xoay chiều.*

**Lời giải.**

1) Khi $K$ đóng:

$$Z_{AB} = \frac{U_{AB}}{I} = Z_{RC} = 90\text{ (}\Omega\text{)}; \qquad R = Z_{AB}\cos\varphi = 90\cos\left(-\frac{\pi}{3}\right) = 45\text{ (}\Omega\text{)} \qquad (1)$$

Khi $K$ mở: $Z_{AB} = \dfrac{U_{AB}}{I} = 30\sqrt{3}\text{ (}\Omega\text{)} \Rightarrow R + r = Z_{AB}\cos\varphi = 45\text{ (}\Omega\text{)}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra phải có $r = 0$.

2) Khi $K$ đóng, theo trên $Z_{AB} = Z_{RC} = 90\text{ (}\Omega\text{)}$, mà $R = 45\,\Omega$ nên tìm được:

$$Z_C = \sqrt{Z_{RC}^2 - R^2} = 45\sqrt{3}\text{ (}\Omega\text{)}.$$

Khi $K$ mở: $\tan\varphi = \dfrac{Z_L - Z_C}{R} = \tan\dfrac{\pi}{6} \Rightarrow Z_L - Z_C = 15\sqrt{3} \Rightarrow Z_L = 15\sqrt{3} + Z_C = 60\sqrt{3}\text{ (}\Omega\text{)}$.

3) Ta có $\omega = \dfrac{Z_L}{L} = \dfrac{60\sqrt{3}}{0{,}4}\text{ (rad/s)} \Rightarrow T = \dfrac{2\pi}{\omega} \approx 0{,}024\text{ (s)}$.

*Nhận xét.* *(Tuyên dương các bạn có lời giải gọn và đáp số đúng đến từ Vĩnh Phúc, Bắc Ninh, Phú Thọ, Bắc Giang, Hải Phòng, Bắc Kạn, Bình Định, Quảng Ngãi, Hải Dương, Hưng Yên, Nam Định, Hà Nội, Nghệ An, Tiền Giang, TP. Hồ Chí Minh, Đắk Lắk.)*

*Mai Anh*

## Bài L2/320

*Một điện tích điểm $q$, khối lượng $m$ được treo vào một điểm cố định qua một sợi dây nhẹ, không giãn và cách điện, chiều dài $l$. Ở vị trí cân bằng, điện tích $q$ nằm ở tâm của một vòng tròn tích điện đều với điện tích $Q$ cùng dấu với $q$. Vòng cố định nằm ngang và có bán kính $R$. Tìm chu kì dao động nhỏ của $q$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/l2-320-vong-tron-tich-dien.svg' | relative_url }}" alt="Hình vẽ Bài L2/320 — Điện tích q dao động trong vòng tròn tích điện Q">
</figure>

**Lời giải.** Chọn trục $OA$ như hình vẽ. Xét điện tích $q$ ở vị trí có li độ $x$ ($x = OA \ll R$). Dây treo lệch góc $\beta$ so với phương thẳng đứng. Lực tĩnh điện do phần tử $dQ = \dfrac{Q}{2\pi}\,d\alpha$ tác dụng lên điện tích $q$ là:

$$dF = k\frac{q\,dQ}{r^2}.$$

Do $x \ll R$ nên $\alpha \approx \varphi$ và $d\alpha \approx d\varphi$. Từ đó:

$$dF = \frac{kqQ}{2\pi}\frac{d\alpha}{R^2 + x^2 - 2Rx\cos\alpha} \approx \frac{kqQ}{2\pi}\frac{d\varphi}{R^2 - 2Rx\cos\varphi} \Rightarrow dF \approx \frac{kqQ}{2\pi R^2}\left(1 + \frac{2x}{R}\cos\varphi\right), \quad \text{và } dF_x = -dF\cos\varphi.$$

Lực điện tổng hợp tác dụng lên $q$ theo phương $OA$ là:

$$F_x = \int_0^{2\pi} dF_x = -k\frac{Qq}{R^3}x.$$

Như vậy ta có:

$$mx'' = -\left(mg\sin\beta + \frac{kQq}{R^3}x\right) = -\left(mg\frac{x}{l} + \frac{kQq}{R^3}x\right) \Rightarrow x'' + \left(\frac{g}{l} + \frac{kQq}{mR^3}\right)x = 0.$$

Điện tích $q$ dao động điều hòa với chu kì:

$$T = \frac{2\pi}{\sqrt{\dfrac{g}{l} + \dfrac{kQq}{mR^3}}}.$$

*Nhận xét.* *(Tuyên dương các bạn có lời giải đúng: Chu Thanh Bình, Trần Văn Hòa – Bắc Ninh; Lê Quốc Hương – Hà Tĩnh; Lưu Xuân Bách – Đắk Lắk; Trần Tuấn Anh – Hà Nội.)*

*Mai Anh*
