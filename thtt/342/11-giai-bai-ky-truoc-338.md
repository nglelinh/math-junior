---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 338)"
issue: 342
order: 11
section: "Giải bài kì trước"
author: "Nguyễn Anh Dũng, Nguyễn Xuân Bình, Việt Hải, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Nguyễn Minh Hà, Vũ Kim Thủy, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Đăng Phất, Hồ Quang Vinh, Mai Anh, Nguyễn Văn Thuận"
magazine_pages: "18–26"
lang: vi
permalink: /thtt/342/11-giai-bai-ky-truoc-338/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/338 (Lớp 6)

*Hỏi biểu thức $x^4 + y^4 + z^4$, trong đó $x, y, z$ là các phân số dương, có thể lấy giá trị $2004$ không?*

**Lời giải.** Trước hết ta chứng minh *nhận xét* sau:

Nếu $n$ là một số nguyên thì $n^4$ chia cho $16$ chỉ có các số dư là $0$ hoặc $1$.

Thật vậy:
- Nếu $n$ là một số chẵn thì $n^4$ là số chia hết cho $16$.
- Nếu $n$ là một số lẻ thì $n = 2k + 1$ ($k \in \mathbb{Z}$) nên
$$n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 4k(k + 1) + 1.$$
Vì $k(k + 1)$ là tích của hai số nguyên liên tiếp nên nó luôn luôn là số chẵn. Do đó số $n^2$ chia cho $8$ dư $1$.

Ta được $n^4 = (8m + 1)^2 = 64m^2 + 16m + 1$ là số chia cho $16$ dư $1$.

Vậy $n^4$ chia $16$ chỉ có các số dư là $0$ (khi $n$ chẵn) hoặc là $1$ (khi $n$ lẻ).

Ta trở lại bài toán.

Giả sử $x, y, z$ là các phân số dương thỏa mãn
$$x^4 + y^4 + z^4 = 2004 \qquad (1)$$
Giả sử $x = \dfrac{m}{p},\; y = \dfrac{n}{p},\; z = \dfrac{k}{p}$ với $m, n, k, p$ là các số tự nhiên không có cùng ước số chung (ƯSC) nào lớn hơn $1$.

Từ $(1)$ suy ra
$$m^4 + n^4 + k^4 = 2004 p^4 \qquad (2)$$
Nếu $p$ là một số chẵn thì $2004 p^4$ là một số chia hết cho $16$ nên $m^4 + n^4 + k^4$ chia hết cho $16$.

Do đó theo nhận xét trên, ta có $m, n, k$ phải là các số cùng chẵn (nếu ngược lại thì số $m^4 + n^4 + k^4$ khi chia cho $16$ chỉ có các số dư $1, 2, 3$ nên không chia hết cho $16$).

Như vậy $m, n, k, p$ là các số cùng chẵn, trái với giả thiết chúng không có cùng ƯSC lớn hơn $1$.

Do đó $p$ là một số lẻ. Nhưng khi đó $2004 p^4$ là số chia cho $16$ dư $4$ còn $m^4 + n^4 + k^4$ là số chia cho $16$ chỉ có thể dư $0, 1, 2, 3$ nên $(2)$ không thỏa mãn.

Vậy không có các phân số dương $x, y, z$ thỏa mãn bài toán.

**Nhận xét.**
1) Với cách giải trên, trong đề bài có thể thay $2004$ bằng một số tự nhiên bất kì mà khi chia cho $16$ có số dư lớn hơn $3$.
2) Đối với bài này, ta có thể chỉ cần chứng minh nhận xét nhẹ hơn là: Nếu $n$ là một số nguyên thì $n^4$ chia cho $4$ chỉ có các số dư là $0$ hoặc $1$. Sau đó từ $(2)$ có thể suy ra ba số $m, n, k$ cùng chẵn. Khi đó $m^4 + n^4 + k^4$ chia hết cho $16$ nên $p$ phải là số chẵn. Mâu thuẫn với giả thiết $m, n, k, p$ là các số tự nhiên không có cùng ƯSC lớn hơn $1$.

*Danh sách học sinh có lời giải tốt:* tiêu biểu gồm các bạn ở Hà Nội, Quảng Trị, Vĩnh Phúc.

*NGUYỄN ANH DŨNG*

## Bài T2/338 (Lớp 7)

*Cho tam giác $ABC$, lấy điểm $D$ thuộc nửa mặt phẳng không chứa điểm $C$ bờ $AB$ sao cho $DA \perp AB$ và $AD = AB$. Lấy điểm $E$ thuộc nửa mặt phẳng không chứa điểm $B$ bờ $AC$ sao cho $EA \perp AC$ và $AE = AC$. So sánh diện tích tam giác $ADE$ với diện tích tam giác $ABC$.*

**Lời giải.** *(Của đa số các bạn)*

Kí hiệu $S_{ABC}$ là diện tích $\triangle ABC$.

Trên tia đối của tia $AB$ lấy điểm $B'$ sao cho $AB' = AB$, ta có $\triangle ADB'$ vuông cân, suy ra $AD = AB'$ và $AD \perp AB'$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/t2-338-tam-giac.svg' | relative_url }}" alt="Hình 1 — Bài T2/338">
  <figcaption>Hình 1</figcaption>
</figure>

Xét hai tam giác $DAE$ và $B'AC$, có $AD = AB'$, $AE = AC$ (gt), $\widehat{DAE} = \widehat{B'AC}$ (đẳng thức này đúng khi góc $A$ là nhọn, vuông hay tù). Do đó $\triangle DAE = \triangle B'AC$. Suy ra
$$S_{DAE} = S_{B'AC} \qquad (1)$$
Mặt khác, hai tam giác $B'AC$ và $ABC$ có $AB' = AB$, cùng đường cao hạ từ đỉnh $C$, do đó
$$S_{B'AC} = S_{ABC} \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $S_{ADE} = S_{ABC}$.

**Nhận xét.**
1) Ngoài cách giải trên đây, nhiều bạn chứng minh hai tam giác $ADE$ và $ABC$ có các đường cao hạ từ đỉnh $D$ và $B$ xuống cạnh đối diện bằng nhau hoặc dựng điểm $B''$ sao cho $AB''$ đi qua trung điểm $M$ của $BC$ và $AB'' = 2AM$ rồi chứng minh $\triangle AB''C = \triangle EDA$.
2) Một số bạn còn nêu được nhận xét: Với điều kiện của đề toán, khi $D$ và $C$ cùng thuộc nửa mặt phẳng bờ $AB$ (hoặc $E$ và $B$ cùng thuộc nửa mặt phẳng bờ $AC$), ta vẫn có $S_{ADE} = S_{ABC}$. Ta có thể đưa ra bài toán tổng quát hơn: *"Nếu hai tam giác có hai cặp cạnh tương ứng bằng nhau, các góc xen giữa chúng bù nhau thì hai tam giác này có diện tích bằng nhau."*

*Danh sách học sinh có lời giải tốt hơn cả:* tiêu biểu gồm các bạn ở Vĩnh Phúc, Bắc Ninh, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Khánh Hòa, Bình Định.

*NGUYỄN XUÂN BÌNH*

## Bài T3/338

*Tìm mọi nghiệm nguyên của phương trình:*
$$(2x - y - 2)^2 = 7(x - 2y - y^2 - 1) \qquad (1)$$

**Lời giải.** PT $(1)$ tương đương với
$$2(2x - y - 2)^2 - 7(2x - y - 2) + 7(2y^2 + 3y) = 0 \qquad (2)$$
Đặt $t = 2x - y - 2$ thì PT $(2)$ trở thành
$$2t^2 - 7t + 7(2y^2 + 3y) = 0 \qquad (3)$$
Đến đây có thể giải theo một trong hai cách sau đây:

**Cách 1.**
$$(3) \iff 16t^2 - 56t + 49 + 7(16y^2 + 24y + 9) = 112 \iff (4t - 7)^2 + 7(4y + 3)^2 = 112.$$
Suy ra $7(4y + 3)^2 < 112 \Rightarrow -4 < 4y + 3 < 4 \Rightarrow -7 < 4y < 1$.

Vì $y$ là số nguyên nên từ trên suy ra $y$ chỉ có thể là $-1$ hoặc $0$.
- Nếu $y = -1$ thay vào PT $(2)$ được $(2x - 1)^2 = 7x$. Ta có $x \in \mathbb{N}$ và $(x, 2x - 1) = 1$ nên chỉ có thể $x = 1$, nhưng $x = 1$ không thỏa mãn PT này.
- Nếu $y = 0$ thay vào PT $(2)$ được $4(x - 1)^2 - 7(x - 1) = 0$ nên $(x - 1)(4x - 11) = 0$. PT có nghiệm nguyên $x = 1$. Thử thấy $(x, y) = (1, 0)$ thỏa mãn PT $(1)$ nên là nghiệm duy nhất của PT $(1)$.

**Cách 2.** Nếu $y = -1$ xét như trên dẫn đến PT $(1)$ vô nghiệm.

Nếu $y \le -2$ hoặc $y \ge 0$ thì $2y^2 + 3y = y(2y + 3) \ge 0$.

Từ PT $(3)$ suy ra $2t^2 - 7t \le 0$ nên $t(2t - 7) \le 0$. Do đó $0 \le t \le 3$.

Mặt khác theo PT $(3)$ thì $t$ phải chia hết cho $7$ nên $t = 0 \Rightarrow y(2y + 3) = 0 \Rightarrow y = 0$. Thử thấy $(x, y) = (1, 0)$ thỏa mãn PT $(1)$.

**Nhận xét.** Hầu hết các bạn giải bằng cách xét điều kiện để phương trình bậc hai theo ẩn $x$ (hoặc ẩn $y$) có nghiệm. Hai cách giải nêu trên không cần sử dụng đến khái niệm căn thức ở lớp 9 mà chỉ cần biến đổi biểu thức, biết hạn chế miền giá trị của biểu thức và xét dấu của biểu thức bậc nhất.

*Danh sách học sinh có lời giải gọn:* tiêu biểu gồm các bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Bắc Ninh, Bắc Giang, Hải Dương, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh.

*VIỆT HẢI*

## Bài T4/338

*Giải phương trình*
$$\sqrt{5x - 1} + \sqrt[3]{9 - x} = 2x^2 + 3x - 1 \qquad (1)$$

**Lời giải.**

**Cách 1.** *(Của bạn Dương Phúc Thưởng, 9A, THCS Thuận Sơn, Đô Lương, Nghệ An)*

Điều kiện: $5x - 1 \ge 0 \iff x \ge \dfrac{1}{5}$. Ta có:
$$\begin{aligned}
(1) &\iff (\sqrt{5x - 1} - 2) + (\sqrt[3]{9 - x} - 2) = 2x^2 + 3x - 5 \\
&\iff \frac{5(x - 1)}{\sqrt{5x - 1} + 2} + \frac{1 - x}{\sqrt[3]{(9 - x)^2} + 2\sqrt[3]{9 - x} + 4} = (x - 1)(2x + 5) \\
&\iff \left[\begin{array}{l}
x = 1 \\
\dfrac{5}{\sqrt{5x - 1} + 2} = \dfrac{1}{\sqrt[3]{(9 - x)^2} + 2\sqrt[3]{9 - x} + 4} + 2x + 5 \quad (2)
\end{array}\right.
\end{aligned}$$
Đặt vế trái của $(2)$ là $T_2$, vế phải của $(2)$ là $P_2$. Do $x \ge \dfrac{1}{5}$ nên $T_2 \le \dfrac{5}{2}$.

Áp dụng $a^2 + ab + b^2 = \left(a + \dfrac{b}{2}\right)^2 + \dfrac{3}{4}b^2 > 0$, ta có $P_2 > 2\cdot \dfrac{1}{5} + 5 = \dfrac{27}{5}$.

Suy ra PT $(2)$ vô nghiệm. Vậy PT $(1)$ có nghiệm duy nhất $x = 1$.

**Cách 2.** *(Của bạn Trần Anh Ngọc, 9A, THCS Lê Hữu Lập, Hậu Lộc, Thanh Hóa)*

Đặt vế trái của $(1)$ là $T_1$, vế phải của $(1)$ là $P_1$. Điều kiện: $x \ge \dfrac{1}{5}$. Xét các trường hợp:
- Với $x > 1$ thì $\sqrt[3]{9 - x} < 2 < \sqrt{5x - 1}$. Khi đó:
$$T_1 < 2\sqrt{5x - 1} < 5x - 1 < 5x - 1 + 2x(x - 1) = 2x^2 + 3x - 1 = P_1.$$
- Với $\dfrac{1}{5} \le x < 1$ thì $\sqrt[3]{9 - x} > 2 > \sqrt{5x - 1}$. Khi đó:
$$T_1 > 2\sqrt{5x - 1} > 5x - 1 > 5x - 1 + 2x(x - 1) = 2x^2 + 3x - 1 = P_1.$$
- Với $x = 1$ thì $T_1 = P_1 = 4$.

Vậy PT $(1)$ có nghiệm duy nhất là $x = 1$.

**Nhận xét.** Đa số các bạn đều giải theo hai cách: biến đổi tương đương (cách 1) và đánh giá giá trị hai vế của PT (cách 2 hoặc một số cách đánh giá khác). Vẫn còn một số bạn nhầm lẫn khi tính toán.

*Các bạn khác có lời giải tốt:* tiêu biểu gồm các bạn ở Bắc Ninh, Nam Định, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Bình, Khánh Hòa.

*TRẦN HỮU NAM*

## Bài T5/338

*Chứng minh bất đẳng thức*
$$\frac{a}{pb + qc} + \frac{b}{pc + qd} + \frac{c}{pd + qa} + \frac{d}{pa + qb} \ge \frac{4}{p + q}$$
*trong đó $a, b, c, d, p, q$ là các số dương và $p \ge q$. Bất đẳng thức trên còn đúng không với $p < q$?*

**Lời giải.**

a) Đặt vế trái của bất đẳng thức (BĐT) cần chứng minh là $A$.

Áp dụng BĐT Bunhiacốpxki ta có
$$\begin{aligned}
&\left(\sqrt{\frac{a}{pb + qc}}\sqrt{a(pb + qc)} + \sqrt{\frac{b}{pc + qd}}\sqrt{b(pc + qd)}\right. \\
&\quad + \left.\sqrt{\frac{c}{pd + qa}}\sqrt{c(pd + qa)} + \sqrt{\frac{d}{pa + qb}}\sqrt{d(pa + qb)}\right)^2 \\
&\le A\bigl[a(pb + qc) + b(pc + qd) + c(pd + qa) + d(pa + qb)\bigr]
\end{aligned}$$
Suy ra:
$$A \ge \frac{(a + b + c + d)^2}{p(ab + bc + cd + da) + 2q(ac + bd)} \qquad (1)$$
Mặt khác, do $p \ge q > 0$ nên
$$\begin{aligned}
&(p + q)(a + b + c + d)^2 - 4\bigl[p(ab + bc + cd + da) + 2q(ac + bd)\bigr] \\
&= p(a - b + c - d)^2 + q(a + b + c + d)^2 - 8q(ac + bd) \\
&\ge q(a - b + c - d)^2 + q(a + b + c + d)^2 - 8q(ac + bd) \\
&= q\bigl[2(a^2 + b^2 + c^2 + d^2) - 4(ac + bd)\bigr] \\
&= 2q\bigl[(a - c)^2 + (b - d)^2\bigr] \ge 0.
\end{aligned}$$
Suy ra
$$\frac{(a + b + c + d)^2}{p(ab + bc + cd + da) + 2q(ac + bd)} \ge \frac{4}{p + q} \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra BĐT cần chứng minh.

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases}
a - c = 0 \\
b - d = 0 \\
\dfrac{1}{pb + qc} = \dfrac{1}{pc + qd} = \dfrac{1}{pd + qa} = \dfrac{1}{pa + qb}
\end{cases} \iff \left[\begin{array}{l}
a = b = c = d \\
a = c;\; b = d;\; p = q.
\end{array}\right.$$

b) Khi $p < q$, chọn $a = 1, b = 2, c = 1, d = 2, p = 1, q = 2$ thì $A = \dfrac{13}{10}$; $\dfrac{4}{p + q} = \dfrac{4}{3}$ và $\dfrac{13}{10} < \dfrac{4}{3}$. Lúc đó BĐT trên không còn đúng nữa.

**Nhận xét.** Đa số các bạn giải bài này đã nhầm lẫn khi coi vai trò của $a, b, c, d$ là như nhau và giả sử $a \le b \le c \le d$. Một số bạn còn đưa ra nhận xét sai là vai trò của $p, q$ như nhau nên khi $p < q$ thì BĐT vẫn đúng.

*Hai bạn có lời giải tốt:* Võ Văn Tuấn (8A5, THCS Nguyễn Du, Krông Buk, Đăk Lăk) và Nguyễn Việt Dũng (9C, THCS Nam Cao, Lý Nhân, Hà Nam).

*PHẠM THỊ BẠCH NGỌC*

## Bài T6/338

*Trong mặt phẳng cho hai đường thẳng $d_1$ và $d_2$ cắt nhau tại điểm $K$ và một điểm $M$ nằm ngoài $d_1, d_2$. Một đường thẳng $d$ đi qua $M$ cắt $d_1$ và $d_2$ lần lượt tại $A$ và $B$ (khác $K$). Kẻ $AP \perp d_2$ tại $P$, kẻ $BQ \perp d_1$ tại $Q$. Chứng minh rằng đường thẳng $PQ$ luôn đi qua một điểm cố định khi đường thẳng $d$ thay đổi nhưng luôn đi qua $M$.*

**Lời giải.** *(Của bạn Phạm Thanh Nga, 8B, THCS Phú Thái, Kim Thành, Hải Dương)*

Khi $d_1 \perp d_2$ thì $P, Q$ trùng với điểm $K$ cố định.

Xét $d_1$ không vuông góc với $d_2$. Kẻ $ME \perp d_1$ tại $E$, $MF \perp d_2$ tại $F$. Qua $E$, kẻ $EN \parallel AP$, cắt đường thẳng $PQ$ tại $N$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/t6-338-hai-duong-thang.svg' | relative_url }}" alt="Hình vẽ bài T6/338">
</figure>

Vì $AP \parallel MF$ nên $EN \parallel MF$ $(1)$.

Mặt khác, theo định lí Thalès, ta có:
$$\frac{MF}{AP} = \frac{MB}{AB} \text{ (vì } MF \parallel AP\text{)}, \qquad \frac{MB}{AB} = \frac{EQ}{AQ} \text{ (vì } ME \parallel BQ\text{)}, \qquad \frac{EQ}{AQ} = \frac{EN}{AP} \text{ (vì } EN \parallel AP\text{)}.$$
Suy ra $MF = EN$ $(2)$.

Từ $(1), (2)$ suy ra tứ giác $MENF$ là hình bình hành. Vì $M, E, F$ cố định nên $N$ cố định.

Vậy $PQ$ luôn đi qua điểm cố định $N$ khi đường thẳng $d$ thay đổi nhưng luôn đi qua $M$.

**Nhận xét.**
1) Tất cả các bạn đều giải đúng, tuy nhiên, một số lời giải khá dài.
2) Bạn Đỗ Thị Thu (9A, THCS Hải Hậu, Nam Định) còn đưa ra một lời giải khác, khá hay nhờ nhận xét $\triangle KAB \sim \triangle KPQ$.

*Danh sách học sinh có lời giải tốt:* tiêu biểu gồm các bạn ở TP Hồ Chí Minh, Vĩnh Phúc, Hải Dương, Phú Thọ, Nghệ An, Quảng Nam, Bắc Giang.

*NGUYỄN MINH HÀ*

## Bài T7/338

*Cho tam giác $ABC$ vuông tại $C$ với đường cao $CD$ và có diện tích $S$. Vẽ đường tròn tâm $O$ đường kính $AB$. Hai đường tròn tâm $O_1$ và $O_2$ tiếp xúc với đoạn $AB$ lần lượt tại $E$ và $F$, tiếp xúc với đoạn $CD$ và tiếp xúc với đường tròn tâm $O$. Chứng minh rằng*
$$S = \frac{AD \times BD \times AE \times BF}{2 \times ED \times FD}.$$

**Lời giải.** Kí hiệu $(O)$ chỉ đường tròn tâm $O$, gọi $R, R_1, R_2$ tương ứng là bán kính của các đường tròn $(O), (O_1), (O_2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/t7-338-ba-duong-tron.svg' | relative_url }}" alt="Hình vẽ bài T7/338">
</figure>

Ta có $OO_2^2 = OF^2 + O_2F^2$. Từ đó suy ra lần lượt các đẳng thức:
$$\begin{aligned}
(R - R_2)^2 &= (AD + R_2 - R)^2 + R_2^2 \\
\Rightarrow 2AD \times R &= (AD + R_2)^2 \\
\Rightarrow AD \times AB &= AF^2 \\
\Rightarrow AC^2 &= AF^2 \quad (\text{vì } AD \times AB = AC^2) \\
\Rightarrow AC &= AF.
\end{aligned}$$
Suy ra $\widehat{ACF} = \widehat{AFC}$. Mà $\widehat{ACF} + \widehat{BCF} = 90^\circ$ và $\widehat{AFC} + \widehat{DCF} = 90^\circ$ nên $\widehat{BCF} = \widehat{DCF}$.

Nên
$$\frac{FB}{FD} = \frac{CB}{CD} \qquad (3)$$
Tương tự $\dfrac{EA}{ED} = \dfrac{CA}{CD}$ suy ra
$$\frac{EA}{ED} \times \frac{FB}{FD} = \frac{CA \times CB}{CD^2}.$$
Từ đó
$$S = \frac{1}{2} CA \times CB = \frac{1}{2} CD^2 \times \frac{CA \times CB}{CD^2} = \frac{AD \times BD \times AE \times BF}{2ED \times FD} \quad (\text{do } CD^2 = AD \times BD).$$
Vậy $S = \dfrac{AD \times BD \times AE \times BF}{2ED \times FD}$.

**Nhận xét.** Có lẽ nhiều bạn thấy có ba đường tròn nên ngại làm bài này vì vậy số bài giải không nhiều.

*Các bạn giải tốt bài này:* tiêu biểu gồm các bạn ở Hải Dương, Vĩnh Phúc, Hà Tây, Hà Nội, Quảng Nam, Khánh Hòa, Đăk Lăk.

*VŨ KIM THỦY*

## Bài T8/338

*Tìm giá trị nhỏ nhất của số nguyên dương $n$ sao cho tồn tại đa thức $P(x)$ bậc $n$ với hệ số nguyên và thỏa mãn các điều kiện:*
- *a) $P(0) = 0, \; P(1) = 1$;*
- *b) Với số nguyên dương $m$ bất kì thì số dư trong phép chia $P(m)$ cho $2003$ là $0$ hoặc $1$.*

**Lời giải.** *(Của bạn Lê Công Truyền, 12A1, THPT chuyên Vĩnh Phúc)*

Ta giải bài toán tổng quát với số nguyên tố lẻ $p$ thay cho số $2003$.

Giả sử $P(x)$ là đa thức bậc $n$ thỏa mãn các điều kiện đã nêu. Ta chứng minh $n \ge p - 1$.

Giả sử $n \le p - 2$. Theo công thức nội suy Lagrange thì
$$P(x) = \sum_{k=0}^{p-2} P(k) \left(\frac{\displaystyle\prod_{i=0,\, i \ne k}^{p-2} (x - i)}{k!\, (-1)^{p-k} (p - 2 - k)!}\right).$$
Suy ra
$$P(p - 1) = \sum_{k=0}^{p-2} P(k) (-1)^{p-k} C_{p-1}^k \qquad (1)$$
Do $p$ là số nguyên tố nên dễ chứng minh được $C_{p-1}^k \equiv (-1)^k \pmod{p}$ với $k = 0, 1, \dots, p - 2$.

Do $p$ lẻ, từ $(1)$ suy ra
$$\sum_{k=0}^{p-1} P(k) \equiv 0 \pmod{p} \qquad (2)$$
Gọi $S = \{0 \le k \le p - 1 : P(k) \equiv 1 \pmod{p}\}$ và số phần tử của $S$ là $h$.

Theo điều kiện a) và b) của đề bài thì $1 \le h \le p - 1$ nhưng từ $(2)$ lại có $h \equiv 0 \pmod{p}$. Điều mâu thuẫn này chứng tỏ giả sử $n \le p - 2$ là sai, nghĩa là phải có $n \ge p - 1$.

Khi $n = p - 1$, xét đa thức $P(x) = x^{p-1}$. Rõ ràng $P(0) = 0, P(1) = 1$, $P(x) \equiv 0 \pmod{p}$ với mọi $x \in \mathbb{Z}, x \equiv 0 \pmod{p}$ và $P(x) \equiv 1 \pmod{p}$ với mọi $x \in \mathbb{Z}, x \not\equiv 0 \pmod{p}$.

Vậy giá trị nhỏ nhất của $n$ là $p - 1$. Bài T8/338 là trường hợp riêng của bài trên khi $p = 2003$ và giá trị nhỏ nhất của $n$ lúc này là $2002$.

**Nhận xét.**
1) Do sơ suất nên điều kiện $P(0) = 0$ đã in nhầm thành $P(0) = 1$ thành thử bài toán đã trở nên tầm thường. Tuy nhiên, nhiều bạn đã tự sửa điều kiện trước khi có đính chính và đã giải đúng (tiêu biểu ở Hà Tĩnh, Hải Dương, Hưng Yên, ĐHKHTN – ĐHQG Hà Nội).
2) Với điều kiện $P(0) = P(1) = 1$, bạn Bùi Văn Ngọc (12A, THPT Chu Văn An, Lạng Sơn) đã giải như sau: Giả sử $n_0$ là số nguyên dương nhỏ nhất thỏa mãn điều kiện bài toán. Với $n_0 = 1$ thì $P(x) = ax + b$ ($a, b \in \mathbb{Z}, a \ne 0$). Do $P(0) = 1, P(1) = 1$ suy ra $b = 1, a + b = 1$ nên $a = 0, b = 1$ (loại). Vậy $n_0 \ge 2$. Chọn đa thức $P(x) = 2003x(x - 1) + 1$ ta thấy đa thức này thỏa mãn điều kiện của bài toán. Kết luận $n_0 = 2$.
3) Bạn Lê Công Truyền đã đề nghị thêm vào điều kiện a) (giữ nguyên điều kiện b)) khiến bài toán trở nên hay hơn như sau:
   - a') $P(0) = P(1) = 1$ và tồn tại ít nhất một số tự nhiên $a$ để $P(a)$ chia hết cho $2003$.

   Với $p$ là số nguyên tố lẻ và nếu giả sử $n \le p - 2$, trong lời giải nêu trên khi có công thức $(2)$ thì sử dụng điều kiện (a') cũng dẫn tới mâu thuẫn. Với $n = p - 1$ thì đa thức
   $$P(x) = \frac{x^p + 1}{x + 1} = x^{p-1} - x^{p-2} + \dots + x^2 - x + 1$$
   thỏa mãn $P(0) = P(1) = 1$. Với mọi $m \in \mathbb{Z}, m \ge 0$ ta có $P(mp - 1) \equiv P(-1) \equiv 0 \pmod{p}$, và $P(mp + r) \equiv P(r) \equiv 1 \pmod{p}$ với mọi $r = 0, 1, \dots, p - 2$ vì theo định lí nhỏ Fermat thì $P(r) - 1 = \dfrac{r^p - r}{r + 1} \equiv 0 \pmod{p}$. Vậy $P(x)$ thỏa mãn điều kiện a') và b).

*ĐẶNG HÙNG THẮNG*

## Bài T9/338

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện:*
$$f(x^2 + f(y)) = y + xf(x) \quad \text{với mọi số thực } x, y.$$

**Lời giải.** *(Của đa số các bạn)*

Nhận xét rằng, nếu $f(x)$ là hàm số thỏa mãn bài toán thì $f(x)$ là một đơn ánh. Thật vậy, giả sử $f(x) = f(y)$ thì
$$x + xf(x) = f(x^2 + f(x)) = f(x^2 + f(y)) = y + xf(x)$$
nên suy ra $x = y$.

Đặt $f(0) = a$. Từ giả thiết, ứng với $x = 0$, ta có
$$f(f(y)) = y, \quad \forall y \in \mathbb{R} \qquad (1)$$
nên $f(a) = f(f(0)) = 0$ và ứng với $x = 0, y = 0$ ta có $f(a^2 + a) = af(a) = 0$.

Từ đây suy ra $a^2 + a = f(f(a^2 + a)) = f(0) = a$, nên $a = 0$, tức $f(0) = 0$.

Vậy nên, từ giả thiết và $(1)$ ta thu được
$$f(x^2) = f(x^2 + f(0)) = 0 + xf(x) = 0 + f(x)f(f(x)) = f\bigl[(f(x))^2 + f(0)\bigr] = f\bigl[(f(x))^2\bigr], \quad \forall x \in \mathbb{R}.$$
Suy ra $f(x^2) = f\bigl[(f(x))^2\bigr], \; \forall x \in \mathbb{R}$ và do $f(x)$ là đơn ánh nên
$$[f(x)]^2 = x^2, \quad \forall x \in \mathbb{R}. \qquad (2)$$
Tiếp theo, ta chứng minh rằng xảy ra chỉ một trong hai khả năng: hoặc $f(x) \equiv x$ hoặc $f(x) \equiv -x$.

Thật vậy, giả sử ứng với $x_0 \ne 0$ nào đó, ta có $f(x_0) = -x_0$. Khi đó, nếu tồn tại giá trị $y \ne 0$ để $f(y) = y$, thì
$$f(y + x_0^2) = f(x_0^2 + y) = f(x_0^2 + f(y)) = y - x_0^2,$$
mâu thuẫn với $(2)$ do không thể xảy ra đẳng thức $(y + x_0^2)^2 = (y - x_0^2)^2$ với $x_0 \ne 0, y \ne 0$.

Vậy nên $f(x) = x, \; \forall x \in \mathbb{R}$ hoặc $f(x) = -x, \; \forall x \in \mathbb{R}$.

Thử lại, ta thấy hai hàm số này thỏa mãn điều kiện bài ra.

**Nhận xét.** Đây là một bài toán thuộc loại trung bình và thuộc dạng quen thuộc nên có rất nhiều bạn tham gia giải. Đa số các bạn đều giải tương tự như cách đã trình bày ở trên, tuy nhiên một số bạn lập luận chưa thật chính xác.

*NGUYỄN VĂN MẬU*

## Bài T10/338

*Giả sử $(F_n)$ ($n = 1, 2, \dots$) là dãy Fibonacci ($F_1 = F_2 = 1;\; F_{n+1} = F_n + F_{n-1}$ với $n = 2, 3, 4, \dots$). Chứng minh rằng nếu $a \ne -\dfrac{F_{n+1}}{F_n}$ với mọi $n = 1, 2, 3, \dots$ thì dãy số $(x_n)$, trong đó $x_1 = a,\; x_{n+1} = \dfrac{1}{1 + x_n}$ ($n = 1, 2, 3, \dots$), là xác định và nó có giới hạn hữu hạn khi $n$ tăng lên vô hạn. Tìm giới hạn đó.*

**Lời giải.** *(Của các bạn Hoàng Vũ Hạnh, 11T, THPT Lam Sơn, Thanh Hóa; Đỗ Hoàng Sơn, 12A1, THPT Nguyễn Tất Thành, Hà Nội)*

Giả sử $x_1, x_2, \dots, x_m$ đã được xác định. Khi đó $x_{m+1}$ được xác định khi $x_m \ne -1$.

Nếu $x_m = -1$ thì do $x_m = \dfrac{1}{1 + x_{m-1}}$ nên $x_{m-1} = -2$.

Ta viết $x_m = -\dfrac{F_2}{F_1}, \; x_{m-1} = -\dfrac{F_3}{F_2}$.

Giả sử $x_{m-i} = -\dfrac{F_{i+2}}{F_{i+1}}$, với $i$ nào đó, $0 \le i \le m - 2$. Vì $x_{m-i} = \dfrac{1}{1 + x_{m-i-1}}$ nên
$$x_{m-i-1} = \frac{1}{x_{m-i}} - 1 = -\frac{F_{i+1}}{F_{i+2}} - 1 = -\frac{F_{i+3}}{F_{i+2}}.$$
Khi đó $x_1 = -\dfrac{F_{m+1}}{F_m}$. Mâu thuẫn với giả thiết $x_1 \ne -\dfrac{F_{m+1}}{F_m}$. Như vậy $(x_n)$ là dãy số xác định.

Phương trình $x = \dfrac{1}{1 + x} \iff x^2 + x - 1 = 0$ có hai nghiệm $u = \dfrac{\sqrt{5} - 1}{2},\; v = \dfrac{-\sqrt{5} - 1}{2}$.

Có hai trường hợp xảy ra:

*Trường hợp 1:* $x_1 = v$. Khi đó $x_n = x_1, \; \forall n \ge 1$. Do đó $\lim\limits_{n \to +\infty} x_n = \dfrac{-\sqrt{5} - 1}{2}$.

*Trường hợp 2:* $x_1 \ne v$. Chú ý $\dfrac{1}{1 + x_n} = v \iff x_n = \dfrac{1 - v}{v} \iff x_n = v$. Do đó $x_n \ne v, \; \forall n \ge 1$.

Đặt $z_n = \dfrac{x_n - u}{x_n - v}$, ta có
$$z_{n+1} = \frac{x_{n+1} - u}{x_{n+1} - v} = \frac{\dfrac{1}{1 + x_n} - u}{\dfrac{1}{1 + x_n} - v} = \frac{(1 - u) - ux_n}{(1 - v) - vx_n} = \frac{u^2 - ux_n}{v^2 - vx_n} = \frac{u}{v} \cdot \frac{x_n - u}{x_n - v} = \frac{u}{v} \cdot z_n.$$
Từ đó có $z_{n+1} = \left(\dfrac{u}{v}\right)^n \cdot z_1$ nên $z_n \to 0$ khi $n \to +\infty$ (vì $\left|\dfrac{u}{v}\right| < 1$).

Từ $z_n = \dfrac{x_n - u}{x_n - v}$ suy ra $x_n = \dfrac{u - vz_n}{1 - z_n}$ dần tới $u$ khi $n \to +\infty$ (do $z_n \to 0$).

Tức là trong trường hợp này $\lim\limits_{n \to +\infty} x_n = \dfrac{\sqrt{5} - 1}{2}$.

**Nhận xét.** Lời giải của rất nhiều bạn phải dùng đến công thức tổng quát của dãy số Fibonacci. Cách giải trên (xét $z_n = \dfrac{x_n - u}{x_n - v}$) khá mới mẻ với đa số bạn đọc.

*NGUYỄN MINH ĐỨC*

## Bài T11/338

*Tam giác $ABC$ có $BC = a, CA = b, AB = c$ với diện tích $S$. Gọi $m_a, m_b, m_c$ lần lượt là độ dài các đường trung tuyến xuất phát từ $A, B, C$. Chứng minh rằng*
$$S \le \frac{a^2 m_a^2 + b^2 m_b^2 + c^2 m_c^2}{\sqrt{3}\,(a^2 + b^2 + c^2)} \qquad (1)$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** BĐT $(1)$ cần chứng minh tương đương với BĐT sau:
$$4(a^2 m_a^2 + b^2 m_b^2 + c^2 m_c^2) \ge 4S\sqrt{3}\,(a^2 + b^2 + c^2) \qquad (2)$$
Sử dụng công thức đường trung tuyến $4m_a^2 = 2(b^2 + c^2) - a^2$ và tương tự với $m_b, m_c$; công thức tính diện tích tam giác $ABC$: $16S^2 = 2(a^2 b^2 + b^2 c^2 + c^2 a^2) - (a^4 + b^4 + c^4)$, ta được
$$4(a^2 m_a^2 + b^2 m_b^2 + c^2 m_c^2) = 4v - u, \qquad 16S^2 = 2v - u, \qquad (a^2 + b^2 + c^2)^2 = 2v + u,$$
trong đó ta đã đặt $a^4 + b^4 + c^4 = u$ và $a^2 b^2 + b^2 c^2 + c^2 a^2 = v$.

Bình phương hai vế của $(2)$ ta được:
$$(1) \iff (4v - u)^2 \ge 3(2v - u)(2v + u) \iff u^2 - 2uv + v^2 = (u - v)^2 \ge 0.$$
Vậy BĐT $(1)$ đã được chứng minh.

Đẳng thức ở $(1)$ xảy ra khi và chỉ khi $u = v$, tức là:
$$a^4 + b^4 + c^4 = a^2 b^2 + b^2 c^2 + c^2 a^2 \iff \frac{1}{2}\bigl[(a^2 - b^2)^2 + (b^2 - c^2)^2 + (c^2 - a^2)^2\bigr] = 0 \iff a = b = c$$
hay $\triangle ABC$ là tam giác đều.

**Nhận xét.** Số bạn tham gia giải khá đông và đều giải đúng. Tuy nhiên, lời giải của đa số các bạn còn dài dòng hoặc sử dụng quá nhiều kiến thức không cần thiết trong khi lời giải trên đây chỉ sử dụng hai công thức hình học và một BĐT đại số cơ bản nhất $(u - v)^2 \ge 0$.

*Danh sách học sinh có lời giải gọn gàng hơn cả:* tiêu biểu gồm các bạn ở Hà Nội, Bắc Ninh, Vĩnh Phúc, Hải Dương, Hưng Yên, Thanh Hóa, Hà Tĩnh, Thừa Thiên – Huế, Phú Yên, Bến Tre.

*NGUYỄN ĐĂNG PHẤT*

## Bài T12/338

*Gọi $R$ và $r$ lần lượt là bán kính mặt cầu ngoại tiếp và nội tiếp tứ diện gần đều $ABCD$ ($AB = CD,\; AC = BD,\; BC = AD$). Chứng minh bất đẳng thức*
$$\frac{\sin A + \sin B + \sin C}{\sqrt{\cos A \cdot \cos B \cdot \cos C}} > \frac{3R}{2r}$$
*trong đó $A, B, C$ là các góc của tam giác $ABC$.*

**Lời giải.** *(Của bạn Hoàng Khắc Hiếu, 12A1, THPT Nguyễn Xuân Ôn, Diễn Châu, Nghệ An)*

Với giả thiết của bài toán trên chúng ta chứng minh bất đẳng thức mạnh hơn:
$$2\left(\frac{R}{r}\right) < \frac{\sin A + \sin B + \sin C}{\sqrt{\cos A \cdot \cos B \cdot \cos C}} \le \sqrt{6}\left(\frac{R}{r}\right) \qquad (*)$$
Thật vậy, gọi $O$ là tâm mặt cầu ngoại tiếp tứ diện $ABCD$, $(O_1, R_1)$ là đường tròn ngoại tiếp tam giác $BCD$. Đặt $a = BC, b = BD, c = CD$. Vì $ABCD$ là tứ diện gần đều nên $O$ cũng là trọng tâm, tâm mặt cầu nội tiếp của tứ diện đó, đồng thời các mặt của nó là các tam giác nhọn bằng nhau (bạn đọc tự chứng minh).

Từ $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \vec{0}$, dẫn đến
$$R^2 = \frac{a^2 + b^2 + c^2}{8} \qquad (1)$$
Mặt khác, sử dụng định lí Pythagore cho tam giác $OO_1B$ vuông tại $O_1$ ta có:
$$r^2 = R^2 - R_1^2 \qquad (2)$$
Từ $(1), (2)$ ta được
$$\frac{R^2}{r^2} = \frac{a^2 + b^2 + c^2}{a^2 + b^2 + c^2 - 8R_1^2} \qquad (3)$$
Vì $b + c > a$ nên $(b + c)a > a^2$. Tương tự có $(c + a)b > b^2$; $(a + b)c > c^2$, suy ra $2(ab + bc + ca) > a^2 + b^2 + c^2$, hay
$$(a + b + c)^2 > 2(a^2 + b^2 + c^2) \qquad (4)$$
Áp dụng BĐT Bunhiacốpxki ta có
$$(a + b + c)^2 \le 3(a^2 + b^2 + c^2) \qquad (5)$$
Để ý rằng
$$a^2 + b^2 + c^2 - 8R_1^2 = 4R_1^2(\sin^2 A + \sin^2 B + \sin^2 C - 2) = 8R_1^2 \cos A \cos B \cos C > 0$$
nên từ $(4), (5)$ ta suy ra
$$\frac{2(a^2 + b^2 + c^2)}{a^2 + b^2 + c^2 - 8R_1^2} < \frac{(a + b + c)^2}{a^2 + b^2 + c^2 - 8R_1^2} \le \frac{3(a^2 + b^2 + c^2)}{a^2 + b^2 + c^2 - 8R_1^2}$$
$$\iff \frac{2(a^2 + b^2 + c^2)}{a^2 + b^2 + c^2 - 8R_1^2} < \frac{(\sin A + \sin B + \sin C)^2}{2 \cos A \cos B \cos C} \le \frac{3(a^2 + b^2 + c^2)}{a^2 + b^2 + c^2 - 8R_1^2} \qquad (6)$$
Từ $(3)$ và $(6)$ ta chứng minh được BĐT $(*)$.

**Nhận xét.** Bài T12/338 còn có thể giải bằng cách sử dụng kết quả sau: *Giả sử $a_i$ ($i = 1, 2, \dots, 6$) là độ dài các cạnh của một khối tứ diện có chứa tâm $O$ mặt cầu ngoại tiếp nó thì ta có BĐT $\sum\limits_{i=1}^6 a_i > 6R$ (trong đó $R$ là bán kính của mặt cầu).*

*Các bạn có lời giải gọn:* tiêu biểu gồm các bạn ở Hà Nội, Vĩnh Phúc, Hà Tây, Hưng Yên, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Bạc Liêu, Đồng Nai.

*HỒ QUANG VINH*

## Bài L1/338

*Trong buồng thang máy đang đi lên nhanh dần đều với gia tốc $a_0 = 1\text{ m/s}^2$ có gắn một ròng rọc, khối lượng không đáng kể. Một sợi dây nhẹ, không dãn vắt qua ròng rọc, một đầu dây treo vật $m = 40\text{ kg}$, đầu kia có một người nặng $M = 40\text{ kg}$ trèo lên với gia tốc $a = 0{,}5\text{ m/s}^2$ đối với dây. Ở thời điểm $t_0 = 0$ vật cách sàn thang máy $0{,}5\text{ m}$ và đứng yên đối với thang máy. Khi $t = 1\text{ s}$ thì dây treo vật bị đứt đột ngột, vật rơi xuống tấm kim loại mỏng đặt ở sàn thang máy. Tính nhiệt độ tăng lên của tấm kim loại do va chạm. Giả sử khi va chạm, toàn bộ động năng của vật đều biến thành nhiệt truyền cho tấm kim loại. Lấy $g = 10\text{ m/s}^2$, nhiệt dung của kim loại là $300\text{ J/K}$.*

**Lời giải.** Ở thời điểm $t_0 = 0$ vật đứng yên đối với thang máy, người chưa trèo lên. Khi người bắt đầu trèo lên, người tác dụng vào dây lực $\vec{F}$ và gây ra lực căng $T$ kéo vật lên với $T = F$. Chọn hệ quy chiếu gắn với thang máy, trục $Ox$ hướng lên và gọi $a_1$ là gia tốc của vật đối với thang. Áp dụng định luật II Newton cho vật và người:
$$\begin{aligned}
-mg - ma_0 + T &= ma_1 \qquad (1) \\
-Mg - Ma_0 + T &= M(a - a_1) \qquad (2)
\end{aligned}$$
Với $M = m$, từ $(1)$ và $(2)$ tìm được:
$$a_1 = \frac{Ma}{M + m} = 0{,}25\text{ m/s}^2.$$
Khi dây đứt vật cách sàn $h = 0{,}5 + \dfrac{a_1 t^2}{2} = 0{,}625\text{ m}$ và vật có vận tốc $v = a_1 t = 0{,}25\text{ m/s}$.

Kí hiệu $\Delta T$ là độ tăng nhiệt độ của tấm kim loại khi vật va chạm, áp dụng định luật bảo toàn năng lượng:
$$C \cdot \Delta T = m(g + a_0)h + \frac{mv^2}{2},$$
với $C$ là nhiệt dung tấm kim loại. Từ đó: $\Delta T \approx 0{,}92^\circ\text{C}$.

*Các bạn có lời giải đúng:* tiêu biểu gồm các bạn ở Quảng Nam, Bình Định, Vĩnh Phúc, Tuyên Quang, Quảng Ngãi, Hải Dương, Hưng Yên, Thanh Hóa.

*MAI ANH*

## Bài L2/338

*Cho hệ gồm $N$ lò xo nhẹ và $(N - 1)$ vật nhỏ ghép nối tiếp như hình vẽ (với $N \ge 2$). Các lò xo có cùng chiều dài tự nhiên $l_0$ và độ cứng $K$; các vật nhỏ đều có khối lượng $m$. Biết rằng các vật đứng cân bằng và các lò xo thẳng đứng. $A, B$ cố định và khoảng cách $AB = N \cdot l_0$.*
- *a) Tìm độ biến dạng của lò xo thứ $n$ nào đó.*
- *b) Tìm điều kiện để lò xo thứ $n$ không biến dạng.*

**Lời giải.**

a) Gọi $\Delta l_n$ là độ biến dạng của lò xo thứ $n$ nào đó. Ta quy ước: $\Delta l_n > 0$ khi lò xo đó giãn, còn $\Delta l_n < 0$ khi lò xo đó nén. Chọn trục $Ox$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/l2-338-n-lo-xo.svg' | relative_url }}" alt="Hình vẽ bài L2/338 — Hệ N lò xo nối tiếp">
</figure>

Xét điều kiện cân bằng của $(N - 1)$ vật, ta có hệ phương trình $(1)$ sau:
$$\begin{cases}
K\Delta l_1 - K\Delta l_2 - P = 0 \\
K\Delta l_2 - K\Delta l_3 - P = 0 \\
\dots\dots\dots\dots\dots\dots\dots \\
K\Delta l_n - K\Delta l_{n+1} - P = 0 \\
\dots\dots\dots\dots\dots\dots\dots \\
K\Delta l_{N-1} - K\Delta l_N - P = 0
\end{cases}$$
Ta có:
$$\Delta l_1 + \Delta l_2 + \dots + \Delta l_N = AB - N \cdot l_0 = 0 \qquad (2)$$
Hệ $(1)$ được biến đổi thành hệ $(3)$:
$$\begin{cases}
K\Delta l_2 = K\Delta l_1 - P \\
K\Delta l_3 = K\Delta l_2 - P = K\Delta l_1 - 2P \\
\dots\dots\dots\dots\dots\dots\dots \\
K\Delta l_n = K\Delta l_{n-1} - P = K\Delta l_1 - (n - 1)P \\
\dots\dots\dots\dots\dots\dots\dots \\
K\Delta l_N = K\Delta l_{N-1} - P = K\Delta l_1 - (N - 1)P
\end{cases}$$
Cộng từng vế các phương trình của hệ, ta được:
$$K(\Delta l_2 + \dots + \Delta l_N) = (N - 1)K\Delta l_1 - \bigl[1 + 2 + \dots + (N - 1)\bigr]P.$$
Suy ra
$$K(\Delta l_1 + \Delta l_2 + \dots + \Delta l_N) = N \cdot K\Delta l_1 - \frac{N(N - 1)P}{2}.$$
Kết hợp với điều kiện $(2)$, ta tìm được:
$$N \cdot K\Delta l_1 - \frac{N(N - 1)P}{2} = 0 \quad \text{hay} \quad \Delta l_1 = \frac{(N - 1)P}{2K} \qquad (4)$$
Thay $(4)$ vào $(3)$, ta có
$$\Delta l_n = \frac{(N - 2n + 1)P}{2K} \quad \text{hay} \quad \Delta l_n = \frac{(N - 2n + 1)mg}{2K}.$$
Ở đây ta đã thay $P = mg$ với $g$ là gia tốc trọng trường.

b) Để lò xo thứ $n$ không biến dạng thì $\Delta l_n = 0$. Từ kết quả ở câu a), ta tìm được:
$$n = \frac{N + 1}{2}.$$
Vì $n$ là số tự nhiên, nên $N$ phải là số lẻ ($N = 3, 5, \dots$). Khi đó, lò xo nằm chính giữa không biến dạng.

**Nhận xét.** Một số bạn đã giải được câu a), nhưng rất tiếc lại giải sai câu b) khi tìm điều kiện để lò xo thứ $n$ không biến dạng; hoặc không đưa ra được điều kiện $N$ phải là số lẻ ($N = 3, 5, \dots$).

*Một số bạn có lời giải đúng:* tiêu biểu gồm các bạn ở Vĩnh Phúc, Hải Phòng, TP. Hồ Chí Minh, Hải Dương, Hà Tĩnh, Thanh Hóa, Bắc Ninh, Yên Bái, Tiền Giang, Hưng Yên, Thái Bình, Nghệ An.

*NGUYỄN VĂN THUẬN*
