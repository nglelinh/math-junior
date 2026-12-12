---
layout: thtt_article
title: "Giải bài kỳ trước (Số 530)"
slug: giai-bai-ky-truoc-530
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 534
month: 12
year: 2021
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/534/giai-bai-ky-truoc-530/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/530

*Tìm các số tự nhiên $x, y, z$ thỏa mãn điều kiện: $35(xyz + x + z) = 52(xy + 1) \quad (1)$.*

**Lời giải.**

*Cách 1.* Nếu $x = 0$ thì $(1)$ trở thành $35z = 52$, nhưng $z$ không là số nguyên, vì vậy $x \ge 1$. Nếu $z = 0$ thì điều kiện $(1)$ trở thành $35x = 52xy + 52$ nên $35x > 52xy$, giản ước cho $x \ge 1$ được $35 > 52y$, suy ra số nguyên $y = 0$, lúc đó $35x = 52$, nhưng $x$ không là số nguyên, vì vậy $z \ge 1$. Biến đổi $(1)$ thành

$$35(xyz + z) + 35x = 52(xy + 1), \quad \text{hay} \quad 35z(xy + 1) + 35x = 52(xy + 1).$$

Do $x \ge 1$ nên $35z(xy + 1) < 52(xy + 1)$, giản ước cho $xy + 1 \ge 1$ được $35z < 52$, mà $z \ge 1$ nên chỉ có thể xảy ra $z = 1$. Thay $z = 1$ vào điều kiện $(1)$ được

$$35(xy + 1) + 35x = 52(xy + 1), \quad \text{hay là} \quad 35x = 17(xy + 1).$$

Từ đó có $35x = 17xy + 17$ nên $y > 0$ và $35x > 17xy$, giản ước cho $x \ge 1$ được $35 > 17y$, do đó chỉ có thể là $y = 1$ hoặc $y = 2$. Nếu $y = 1$ thì có $35x = 17x + 17$, hay là $18x = 17$, nhưng $x$ không là số nguyên.

Nếu $y = 2$ thì có $35x = 34x + 17$, nên $x = 17$. Vậy $x = 17, y = 2, z = 1$ là bộ số duy nhất thỏa mãn điều kiện bài toán.

*Cách 2.* Biến đổi $(1)$ thành

$$35[(xy + 1)z + x] = 52(xy + 1) \quad (2).$$

Do $35 = 5 \cdot 7$ và $52 = 4 \cdot 13$ là hai số nguyên tố cùng nhau nên $35$ là ước số của $xy + 1$.

Đặt $xy + 1 = 35t > 0 \;(3)$, thay vào $(2)$ và giản ước cho $35$ được $35tz + x = 52t \;(4)$, nên $35tz \le 52t$, giản ước cho $t > 0$ được $35z \le 52$ nên $z = 0$ hoặc $z = 1$. Nếu $z = 0$ từ $(4)$ có $x = 52t$, thay vào $(3)$ được $t(35 - 52y) = 1$ nên $t = 1$, nhưng $y$ không là số nguyên. Nếu $z = 1$ thay vào $(4)$ được $35t + x = 52t$, hay là $x = 17t$, thay vào $(3)$ được $17ty + 1 = 35t$, hay là $t(35 - 17y) = 1$, từ đó $t = 1, x = 17, y = 2, z = 1$.

*Nhận xét.* Các bạn có lời giải đúng: Lê Tuấn Hiệp (6C, THCS Đoàn Thị Điểm, Hưng Yên); Đinh A Na, Nguyễn Thái Triệu, Bùi Thị Thùy Linh, Phạm Xuân Hoàng, Nguyễn Thị Băng Tâm (THCS Lý Nhật Quang, Đô Lương, Nghệ An).

*Nguyễn Việt Hải*

## Bài T2/530

*Quanh đường tròn viết $n$ số thực khác nhau ($n \ge 3$) sao cho mỗi số bằng tích của hai số đứng kề nó. Tìm $n$ và tìm các số được viết nếu hai số đầu tiên được viết là $a$ và $b$.*

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Ngọc Tú).* Ta đánh số các số được viết một cách hình thức lần lượt là $a_1, a_2, \dots$ kể cả khi lặp lại số đầu tiên. Do các số $a_1, a_2, \dots, a_n$ đôi một khác nhau cho nên rõ ràng $a \neq b$ và cả hai số khác $0$. Từ giả thiết đầu bài dễ dàng có

$$a_1 = a, \; a_2 = b, \; a_3 = \frac{b}{a}, \; a_4 = \frac{1}{a}, \; a_5 = \frac{1}{b}, \; a_6 = \frac{a}{b}, \; a_7 = a.$$

Vì các số $a_1, a_2, \dots, a_n$ đôi một khác nhau, cho nên $n \le 6$. Ta xét các trường hợp:

Nếu $n = 3$ suy ra $a_1^2 = a_2^2 = a_3^2 = 1$ và phải có $2$ trong $3$ số này bằng nhau, trái với giả thiết bài toán là $3$ số này đôi một khác nhau. Với $n = 4$ và $n = 5$ ta có mâu thuẫn tương tự.

Với $n = 6$, các số được viết là:

$$a_1 = a, \; a_2 = b, \; a_3 = \frac{b}{a}, \; a_4 = \frac{1}{a}, \; a_5 = \frac{1}{b}, \; a_6 = \frac{a}{b}.$$

Dễ kiểm tra điều kiện chúng đôi một khác nhau là $ab \neq 0, \; a \neq b, \; a \neq 1, \; b \neq 1, \; b \neq a^2, \; a \neq \dfrac{1}{b}, \; a \neq b^2$.

*Nhận xét:* Chỉ có một bạn có lời giải đúng là bạn Nguyễn Ngọc Tú (thôn Bản Tùy, xã Ngọc Dương, TP. Hà Giang, Hà Giang).

*Vũ Đình Hòa*

## Bài T3/530

*Với $a, b, c$ là các số nguyên dương thỏa mãn $a < b < c$ và $\dfrac{1}{[a; b]} + \dfrac{1}{[b; c]} = \dfrac{1}{2020}$. Tìm giá trị lớn nhất của $a$.*

**Lời giải.** Do $[a, b]$ chia hết cho $a$ và $b$ nên ta có thể đặt $[a, b] = mb = pa$ ($m, p$ nguyên dương và $m < p$). Khi đó $p = \dfrac{mb}{a} \ge m + 1$ (do $b > a$), suy ra

$$a \le \frac{m}{m + 1}b \quad (1).$$

Tương tự, đặt $[b, c] = nb$ ($n$ nguyên dương). Do $b < c$ nên $n \ge 2$. Khi đó:

$$\frac{1}{[a, b]} + \frac{1}{[b, c]} = \frac{1}{mb} + \frac{1}{nb} = \frac{1}{2020} \Rightarrow b = \frac{2020(m + n)}{mn} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:

$$a \le \frac{m}{m + 1} \cdot \frac{2020(m + n)}{mn} \Rightarrow a \le \frac{2020(m + n)}{n(m + 1)}.$$

Ta sẽ chứng minh $\dfrac{m + n}{n(m + 1)} \le \dfrac{3}{4} \;(3)$. Thật vậy:

$$(3) \Leftrightarrow 4m + 4n \le 3mn + 3n \Leftrightarrow n(3m - 1) \ge 4m.$$

Vì $n \ge 2$ nên $n(3m - 1) \ge 2(3m - 1) = 4m + 2(2m - 1) \ge 4m$ (luôn đúng, do $m$ là số nguyên dương).

Do đó $a \le 2020 \cdot \dfrac{3}{4} = 1515$. Vậy giá trị lớn nhất của $a$ là $1515$ khi $m = 1, n = 2$. Lúc đó ta chọn $a = 1515, b = 2a = 3030, c = 2b = 6060$ (thỏa mãn điều kiện bài toán).

*Nhận xét.* Rất tiếc là không có bạn nào giải đúng bài này.

*Phạm Thị Bạch Ngọc*

## Bài T4/530

*Cho tam giác $ABC$ là tam giác nhọn và nội tiếp đường tròn $(O)$. Gọi $H$ là trực tâm tam giác $ABC$. Đường trung trực của đoạn thẳng $AH$ lần lượt cắt các cạnh $AB, AC$ tại $P$ và $Q$. Trên tia đối của tia $AO$ lấy điểm $D$ ($D$ không trùng $A$). Các tia $DB, DC$ lần lượt cắt đường tròn $(O)$ tại các điểm khác là $E$ và $F$. Qua $D$ kẻ đường thẳng vuông góc với $DO$, đường thẳng này lần lượt cắt các tia $BF, CE, OP, OQ$ tại $M, N, S, T$. Chứng minh $MT = NS$.*

**Lời giải.** Ta sẽ chứng minh $DS = DT$ và $DM = DN$, từ đó ta có điều phải chứng minh.

- Ta có kết quả quen thuộc $\widehat{BAH} = \widehat{OAC}, \; \widehat{CAH} = \widehat{OAB}$. Từ đó suy ra $\triangle APH \sim \triangle AOC$ (g-g), ta có:

$$\frac{AP}{AO} = \frac{AH}{AC} \Leftrightarrow \frac{AP}{AH} = \frac{AO}{AC}.$$

Do đó $\triangle APO \sim \triangle AHC$ (c.g.c), suy ra:

$$\widehat{AOP} = \widehat{ACH} = 90^\circ - \widehat{BAC} \quad (1).$$

Tương tự, $\triangle AQO \sim \triangle AHB$ (c.g.c), suy ra:

$$\widehat{AOQ} = \widehat{ABH} = 90^\circ - \widehat{BAC} \quad (2).$$

Từ $(1), (2)$ suy ra $\widehat{AOP} = \widehat{AOQ}$. Tam giác $OST$ là tam giác cân do $OD$ là đường cao đồng thời là phân giác, từ đó ta có $DS = DT \;(*)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t4a.svg' | relative_url }}" alt="Hình vẽ phần 1 Bài T4/530">
</figure>

- Gọi $I, J$ lần lượt là trung điểm của $BF, CE$, suy ra $OI \perp BF, \; OJ \perp CE$ (tính chất đường kính, dây cung).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t4b.svg' | relative_url }}" alt="Hình vẽ phần 2 Bài T4/530">
</figure>

Vì $\widehat{EBF} = \widehat{ECF}$ (góc nội tiếp cùng chắn cung $EF$), suy ra $\triangle DEC \sim \triangle DFB$ (g.g). Từ đó suy ra $\triangle DJC \sim \triangle DIB$ (vì $DJ, DI$ là các đường trung tuyến tương ứng của hai tam giác $DEC, DFB$). Do đó $\widehat{DJE} = \widehat{DIF} \;(3)$.

Vì $\widehat{OJN} = \widehat{ODN} = 90^\circ$ nên tứ giác $OJDN$ nội tiếp, ta có $\widehat{DON} = \widehat{DJN} \;(4)$.

Tương tự, tứ giác $OIDM$ nội tiếp, ta có: $\widehat{DOM} = \widehat{DIM} \;(5)$.

Từ $(3), (4), (5)$ suy ra $\widehat{DOM} = \widehat{DON}$. Tam giác $OMN$ cân vì có $OD$ là đường cao đồng thời là phân giác góc $\widehat{MON}$, từ đó ta có: $DM = DN \;(**)$.

Từ $(*), (**)$ suy ra điều phải chứng minh.

*Nhận xét.* Không có bạn nào có lời giải tốt cho bài toán trên.

*Nguyễn Thanh Hồng*

## Bài T5/530

*Tìm các cặp số nguyên $(x; y)$ thỏa mãn phương trình: $x^2 - 2xy + 2\sqrt{2xy - y^2} = 1$.*

**Lời giải.** Điều kiện $2xy - y^2 \ge 0$, suy ra $x, y$ không trái dấu với nhau.

Nếu $x$ là số nguyên chẵn thì vế trái là một số chẵn, phương trình không thỏa mãn. Do đó $x$ là số lẻ. Nhận thấy nếu $(x, y)$ thỏa mãn phương trình thì $(-x, -y)$ cũng thỏa mãn phương trình.

Ta xét trường hợp $x > 0; \; y \ge 0$. Lưu ý rằng $x^2 - 2xy$ là số lẻ nên $x^2 - 2xy \neq 0$.

- Nếu $x^2 - 2xy > 0$ thì vì $x^2 - 2xy$ và $2\sqrt{2xy - y^2}$ là các số tự nhiên nên chỉ có thể

$$\begin{cases} x^2 - 2xy = 1 & (1) \\ 2xy - y^2 = 0 & (2). \end{cases}$$

Ta có $(1) \Leftrightarrow x(x - 2y) = 1$. Vì $x$ là số tự nhiên lẻ nên $\begin{cases} x = 1 \\ x - 2y = 1 \end{cases} \Leftrightarrow (x; y) = (1; 0)$: thỏa mãn $(2)$.

Như vậy $(x; y) = (1; 0)$ thỏa mãn phương trình trong đầu bài. Theo nhận xét trên, cũng có $(x; y) = (-1; 0)$ thỏa mãn phương trình.

- Nếu $x^2 - 2xy < 0$ thì vì $x > 0$ nên $x < 2y$. Có $2xy - y^2 \le x^2 + y^2 - y^2 = x^2$ nên

$$0 < 1 = x^2 - 2xy + 2\sqrt{2xy - y^2} \le x^2 - 2xy + 2x \Rightarrow 2xy < x^2 + 2x \Rightarrow 2y < x + 2.$$

Như vậy $x < 2y < x + 2 \Rightarrow 2y = x + 1$. Thay vào phương trình, ta được:

$$x^2 - x(x + 1) + 2\sqrt{x(x + 1) - \frac{(x + 1)^2}{4}} = 1 \Leftrightarrow -x + \sqrt{3x^2 + 2x - 1} = 1 \Leftrightarrow 3x^2 + 2x - 1 = (x + 1)^2 \Leftrightarrow x^2 = 1.$$

Ta được $x = 1 \Rightarrow y = 1$. Cặp số $(x; y) = (1; 1)$ thỏa mãn phương trình. Theo nhận xét trên cũng có $(x; y) = (-1; -1)$ thỏa mãn phương trình.

Vậy các cặp số nguyên $(x, y)$ thỏa mãn phương trình là: $(1; 0), (-1; 0), (1; 1), (-1; -1)$.

*Nhận xét.* Chỉ có một bạn có lời giải đúng: Đỗ Ngọc Tiến (9A3, THCS Lâm Thao, Phú Thọ).

*Nguyễn Anh Dũng*

## Bài T6/530

*Cho các số thực $a, b, c$ thay đổi thỏa mãn điều kiện $a \ge 0; b \ge 0; c \ge 1$ và $a + b + c = 2$. Tìm giá trị lớn nhất của biểu thức*

$$P = (ab + bc + ca)(a^2 b^2 + b^2 c^2 + c^2 a^2 + 1).$$

**Lời giải.**

*Cách 1* *(của bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).* Áp dụng BĐT Cauchy ta có:

$$bc + ca = c(a + b) \le \frac{(c + a + b)^2}{4} = 1.$$

Lại có: $c \ge 1 \Rightarrow a + b \le 1 \Rightarrow ab \le \dfrac{(a + b)^2}{4} \le \dfrac{1}{4} < 1$. Từ đó:

$$P = (ab + bc + ca)\big(a^2 b^2 + b^2 c^2 + c^2 a^2 + 1\big) \le (ab + 1)\big[a^2 b^2 + (bc + ca)^2 - 2c^2 ab + 1\big]$$

$$\le (ab + 1)\big[a^2 b^2 + 1 - 2ab + 1\big] = a^3 b^3 - a^2 b^2 + 2 = a^2 b^2(ab - 1) + 2 \le 2.$$

$P = 2$ khi $(a, b, c) \in \{(0; 1; 1), (1; 0; 1)\}$. Vậy $\max P = 2$.

*Cách 2* *(của bạn Phạm Ngọc Long, 12 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).* Ta có:

$$(a + b)c \le \frac{(a + b + c)^2}{4} = 1 \Leftrightarrow ac + bc - 1 \le 0.$$

Mà $1 \le c \Leftrightarrow ab \le abc$, do đó: $ab + bc + ca - 1 \le abc$. Vì vậy:

$$P = (ab + bc + ca)\big[(ab + bc + ca)^2 - 2abc(a + b + c) + 1\big] = (ab + bc + ca)\big[(ab + bc + ca)^2 - 4abc + 1\big]$$

$$\le (ab + bc + ca)\big[(ab + bc + ca)^2 - 4(ab + bc + ca) + 5\big].$$

Đặt $t = ab + bc + ca$. Khi đó $0 \le t \le \dfrac{(a + b + c)^2}{3} = \dfrac{4}{3}$. Xét hàm số $f(t) = t(t^2 - 4t + 5)$, ta có $f'(t) = 3t^2 - 8t + 5$; $f'(t) = 0 \Leftrightarrow t = 1$ hoặc $t = \dfrac{5}{3}$.

$f(0) = 0, \; f(1) = 2, \; f\left(\dfrac{4}{3}\right) = \dfrac{52}{27}$. Do đó $\max_{[0; 4/3]} f(t) = 2$. Vậy $\max P = 2$ khi $(a, b, c) \in \{(0, 1, 1), (1, 0, 1)\}$.

*Nhận xét.* Ngoài hai bạn trên, nhiều bạn có lời giải tốt đến từ Hưng Yên, Bình Định, Hà Nội, Lâm Đồng, Thừa Thiên Huế, Bà Rịa – Vũng Tàu.

*Trần Hữu Nam*

## Bài T7/530

*Chứng minh rằng trong tam giác $ABC$ bất kỳ ta luôn có:*

$$|m_a - m_b| + |m_b - m_c| + |m_c - m_a| \ge \sqrt{a^2 + b^2 + c^2 - ab - bc - ca}$$

*với $a, b, c, m_a, m_b, m_c$ thứ tự là độ dài các cạnh $BC, CA, AB$ và độ dài các đường trung tuyến vẽ từ các đỉnh $A, B, C$.*

**Lời giải** *(của Đào Quang Anh).* Gọi $G$ là trọng tâm tam giác $ABC$. Ta có:

$$GB + GC < AB + AC; \quad GB + GA < CB + CA; \quad GC + GA < BC + BA.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t7.svg' | relative_url }}" alt="Tam giác ABC với trọng tâm G">
</figure>

Do đó: $m_a + m_b = \dfrac{3}{2}(GA + GB) < \dfrac{3}{2}(CA + CB) = \dfrac{3}{2}(a + b)$. Suy ra:

$$|m_a - m_b| = \frac{|m_a^2 - m_b^2|}{m_a + m_b} = \frac{\left|\dfrac{2(b^2 + c^2) - a^2}{4} - \dfrac{2(c^2 + a^2) - b^2}{4}\right|}{m_a + m_b} = \frac{\dfrac{3}{4}|a^2 - b^2|}{m_a + m_b} \ge \frac{|a - b|}{2}.$$

Tương tự, $|m_b - m_c| \ge \dfrac{|b - c|}{2}, \; |m_c - m_a| \ge \dfrac{|c - a|}{2}$. (*Lưu ý:* Dấu "$=$" xảy ra khi tam giác cân, khi đó cả hai vế bằng nhau và bằng $0$.)

Không mất tổng quát, coi $a \ge b \ge c$. Khi ấy

$$|m_a - m_b| + |m_b - m_c| + |m_c - m_a| \ge \frac{|a - b| + |b - c| + |c - a|}{2} = \frac{(a - b) + (b - c) + (a - c)}{2} = a - c.$$

Ta sẽ chứng minh:

$$a - c \ge \sqrt{a^2 + b^2 + c^2 - ab - ac - bc} \quad (2).$$

Ta có $(2) \Leftrightarrow (a - c)^2 \ge a^2 + b^2 + c^2 - ab - ac - bc \Leftrightarrow ab - ac + bc - b^2 \ge 0 \Leftrightarrow (a - b)(b - c) \ge 0$. BĐT cuối cùng đúng, vậy $(2)$ đúng. Dấu "$=$" xảy ra khi và chỉ khi $ABC$ là tam giác đều.

*Nhận xét.* Có 4 bạn gửi bài và đều giải đúng: Đào Quang Anh (Hà Nội), Trần Minh Hoàng (Hà Tĩnh), Trần Văn Quân (Hưng Yên), Phan Trung Kiên (Bà Rịa – Vũng Tàu).

*Tạ Duy Phượng*

## Bài T8/530

*Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn tâm $O$, có các đường cao $BE, CF$. Đường thẳng $EF$ cắt đường thẳng $BC$ tại $S$, $OA$ cắt $EF$ tại $K$. Gọi $N$ là trung điểm của $FC$. Chứng minh rằng $\widehat{SAC} = \widehat{NKF}$.*

**Lời giải.**

*Cách 1* *(Theo bạn Phan Vĩnh Tiến, 11QT3, THPT Duy Tân, Phú Yên).* Ta có:

$$\widehat{KAE} + \widehat{AEK} = \frac{180^\circ - \widehat{AOC}}{2} + \widehat{ABC} = 90^\circ - \widehat{ABC} + \widehat{ABC} = 90^\circ.$$

Như vậy $\widehat{AKE} = 90^\circ$ hay $OA \perp EF$ tại $K$. Từ $C$ kẻ đường thẳng song song với $KN$, đường thẳng này cắt $EF$ tại $M$, khi đó $K$ là trung điểm của $FM$. Do đó $F$ và $M$ đối xứng nhau qua $OA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t8a.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài T8/530">
</figure>

Vì tam giác $AFM$ cân tại $A$ nên $\widehat{AFM} = \widehat{AMF} \Rightarrow \widehat{AMS} = \widehat{AFE} = \widehat{ACS}$. Suy ra bốn điểm $A, M, C, S$ cùng thuộc một đường tròn. Từ đó $\widehat{SAC} = \widehat{SMC} = \widehat{NKF}$ (đpcm).

*Cách 2.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t8b.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài T8/530">
</figure>

Gọi $T$ là giao điểm của $NK$ với $AC$. Kết luận của bài toán được chứng minh nếu ta chỉ ra được bốn điểm $S, T, A, K$ cùng thuộc một đường tròn. Mặt khác, như cách 1 ta thấy $\widehat{AKS} = 90^\circ$ nên ta chỉ cần chứng minh $\widehat{STE} = 90^\circ$.

Kẻ đường cao $AD$ của tam giác $ABC$. Khi đó từ $(SD, BC) = -1 \Rightarrow \dfrac{DB}{DC} = \dfrac{SB}{SC} \;(1)$.

Lại có tam giác $AEF$ và tam giác $ABC$ đồng dạng ngược hướng nên $\dfrac{KE}{KF} = \dfrac{DB}{DC} \;(2)$.

Sử dụng định lí Menelaus cho tam giác $FEC$ với $T, K, N$ thẳng hàng ta có $\dfrac{KE}{KF} = \dfrac{TE}{TC} \;(3)$.

Từ $(1), (2)$ và $(3)$ suy ra $\dfrac{SB}{SC} = \dfrac{TE}{TC}$ dẫn đến $BE \parallel ST \Rightarrow \widehat{STE} = 90^\circ$. Ta có điều cần chứng minh.

*Nhận xét.* Nhiều bạn từ Hưng Yên, Hà Tĩnh, Quảng Bình, Lâm Đồng, Bình Định, Thừa Thiên Huế, Sóc Trăng có lời giải tốt theo một trong hai cách trên.

*Hồ Quang Vinh*

## Bài T9/530

*Cho $a, b$ là hai số thực thỏa mãn $\sin a + \sqrt{3}\cos b = 2$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \sin b + \sqrt{3}\cos a$.*

**Lời giải.** Ta có:

$$(\sin^2 a + \cos^2 b)(1 + 3) = (\sin a + \sqrt{3}\cos b)^2 + (\sqrt{3}\sin a - \cos b)^2 \ge (\sin a + \sqrt{3}\cos b)^2 = 4$$

$$\Rightarrow \sin^2 a + \cos^2 b \ge 1 \Rightarrow 1 - \cos^2 a + 1 - \sin^2 b \ge 1 \Rightarrow 1 \ge \cos^2 a + \sin^2 b.$$

Do đó:

$$4 \ge (\sin^2 b + \cos^2 a)(1 + 3) = (\sin b + \sqrt{3}\cos a)^2 + (\sqrt{3}\sin b - \cos a)^2 \ge (\sin b + \sqrt{3}\cos a)^2 = P^2.$$

Suy ra: $2 \ge P \ge -2$.

- $P = 2 \Leftrightarrow \begin{cases} \sqrt{3}\sin a = \cos b \\ \sqrt{3}\sin b = \cos a \\ \sin a + \sqrt{3}\cos b = 2 \\ \sin b + \sqrt{3}\cos a = 2 \end{cases} \Leftrightarrow \sin a = \dfrac{1}{2}, \cos b = \dfrac{\sqrt{3}}{2}, \cos a = \dfrac{\sqrt{3}}{2}, \sin b = \dfrac{1}{2} \Leftrightarrow a = \dfrac{\pi}{6} + 2k\pi, \; b = \dfrac{\pi}{6} + 2l\pi \; (k, l \in \mathbb{Z})$.
- $P = -2 \Leftrightarrow \sin a = \dfrac{1}{2}, \cos b = \dfrac{\sqrt{3}}{2}, \sin b = -\dfrac{1}{2}, \cos a = -\dfrac{\sqrt{3}}{2} \Leftrightarrow a = \dfrac{5\pi}{6} + 2k\pi, \; b = -\dfrac{\pi}{6} + 2l\pi \; (k, l \in \mathbb{Z})$.

Vậy giá trị lớn nhất của $P$ bằng $2$, giá trị nhỏ nhất của $P$ bằng $-2$.

*Nhận xét.* Các bạn có lời giải đúng: Nguyễn Huy Hoàng (Hà Nội), Trần Minh Hoàng (Hà Tĩnh), Phạm Ngọc Long (Thừa Thiên Huế), Phan Trung Kiên (Bà Rịa – Vũng Tàu), Vũ Tiến Đạt (Bình Định).

*Nguyễn Minh Đức*

## Bài T10/530

*Cho $x, y, z$ là các số nguyên dương và $p$ là số nguyên tố thỏa mãn $0 < x < y < z < p$. Biết $x^3, y^3, z^3$ có cùng số dư khi chia cho $p$, chứng minh $x^2 + y^2 + z^2$ chia hết cho $x + y + z$.*

**Lời giải** *(của bạn Vũ Tiến Đạt, 11T, THPT chuyên Lê Quý Đôn, TP. Quy Nhơn, Bình Định).* Giả sử $p > x > y > z$. Suy ra $p > 3$. Theo giả thiết ta có:

$$x^3 \equiv y^3 \pmod{p} \Rightarrow (x - y)(x^2 + xy + y^2) \equiv 0 \pmod{p}.$$

Vì $p > x - y$ nên $x^2 + xy + y^2 \equiv 0 \pmod{p}$. Tương tự: $y^2 + yz + z^2 \equiv 0 \pmod{p}$.

Do đó $(x^2 + xy + y^2) - (y^2 + yz + z^2) \equiv 0 \pmod{p} \Rightarrow (x - z)(x + y + z) \equiv 0 \pmod{p} \Rightarrow x + y + z \equiv 0 \pmod{p}$ (vì $p > x - z$).

Suy ra: $x + y \equiv -z \pmod{p} \Rightarrow x^2 + 2xy + y^2 \equiv z^2 \pmod{p} \Rightarrow x^2 + xy + y^2 + xy + yz + zx \equiv z(x + y + z) \pmod{p}$.

Vì $x^2 + xy + y^2 \equiv 0 \pmod{p}$, $x + y + z \equiv 0 \pmod{p}$ nên $xy + yz + zx \equiv 0 \pmod{p}$. Suy ra:

$$x^2 + y^2 + z^2 = (x + y + z)^2 - 2(xy + yz + zx) \equiv 0 \pmod{p} \quad (1).$$

Vì $x + y + z \equiv 0 \pmod{p}$ và $x + y + z < 3p$ nên có hai trường hợp sau:

- $x + y + z = p$. Theo $(1)$, $x^2 + y^2 + z^2$ chia hết cho $p = x + y + z$.
- $x + y + z = 2p$. Khi đó $x^2 + y^2 + z^2 = (x + y + z)^2 - 2(xy + yz + zx)$ chia hết cho $2$. Mà $(2, p) = 1$ nên $x^2 + y^2 + z^2$ chia hết cho $2p = x + y + z$.

Vậy ta luôn có $x^2 + y^2 + z^2$ chia hết cho $x + y + z$.

*Nhận xét.* Nhiều bạn từ Thừa Thiên Huế, Hà Nội, Hà Tĩnh, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh có lời giải tốt.

*Đặng Hùng Thắng*

## Bài T11/530

*Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ sao cho $(x - y)f(x + y) - (x + y)f(x - y) = 4xy(x^2 - y^2) \;(1)$ với mọi số thực $x, y$.*

**Lời giải** *(Theo đa số các bạn).* Thay $x = 1, y = 1$ vào $(1)$, ta được $f(0) = 0$. Thực hiện phép đổi biến $x + y = u, \; x - y = v$ suy ra $x = \dfrac{u + v}{2}, \; y = \dfrac{u - v}{2}$. Thế các giá trị này vào $(1)$, ta thu được:

$$vf(u) - uf(v) = uv(u^2 - v^2), \quad \forall u, v \in \mathbb{R} \quad (2).$$

Với $u \neq 0, v \neq 0$ thì

$$(2) \Leftrightarrow \frac{f(u)}{u} - \frac{f(v)}{v} = u^2 - v^2 \Leftrightarrow \frac{f(u)}{u} - u^2 = \frac{f(v)}{v} - v^2, \quad \forall u, v \in \mathbb{R} \setminus \{0\}$$

$$\Leftrightarrow \frac{f(x)}{x} - x^2 = c, \quad \forall x \in \mathbb{R} \setminus \{0\}$$

với $c$ là hằng số thực tùy ý. Kết hợp với điều kiện $f(0) = 0$, ta thu được $f(x) = x^3 + cx, \; \forall x \in \mathbb{R}$ với $c$ là hằng số thực tùy ý. Thử lại thấy thỏa mãn điều kiện bài ra.

*Nhận xét.* Đông đảo bạn đọc từ Bình Định, Hà Nội, Hà Tĩnh, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh, Thừa Thiên Huế, Hưng Yên, Lâm Đồng, Phú Yên, Quảng Bình, Sóc Trăng, Tiền Giang, Tây Ninh có lời giải đúng.

*Nguyễn Văn Mậu*

## Bài T12/530

*Cho hình vuông $ABCD$, trên cạnh $AB$ lấy điểm $K$ bất kỳ; phân giác của các góc $\widehat{ADK}$ và $\widehat{BCK}$ cắt $AB$ lần lượt tại $E$ và $F$. Trên $AC$ lấy điểm $M$ sao cho $MF$ song song với $BD$. Từ $M$ kẻ đường thẳng song song với $AB$ cắt $DE$ tại $N$. Chứng minh rằng $AE^2 + BF^2 = 2MN^2$.*

**Lời giải.** Gọi $P$ là giao điểm của $MN$ và $AD$. Không mất tính tổng quát giả sử $ABCD$ có cạnh bằng $1$. Đặt $\widehat{ADK} = \alpha; \; \widehat{BCK} = \beta$. Dễ thấy:

$$AK = \tan\alpha; \quad BK = \tan\beta; \quad AE = \tan\frac{\alpha}{2} = x; \quad BF = \tan\frac{\beta}{2} = y.$$

Do đó:

$$\frac{2x}{1 - x^2} + \frac{2y}{1 - y^2} = \tan\alpha + \tan\beta = AK + BK = AB = 1;$$

$$AP = MP = AM \cdot \sin 45^\circ = AF \cdot \sin 45^\circ \cdot \sin 45^\circ = (1 - BF) \cdot \frac{1}{\sqrt{2}} \cdot \frac{1}{\sqrt{2}} = \frac{1 - y}{2};$$

$$NP = DP \cdot \tan\frac{\alpha}{2} = (1 - AP) \cdot \tan\frac{\alpha}{2} = \left(1 - \frac{1 - y}{2}\right) x = \frac{(1 + y)x}{2};$$

$$MN = MP - NP = \frac{1 - y}{2} - \frac{(1 + y)x}{2} = \frac{1 - x - y - xy}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vuông ABCD trong Bài T12/530">
</figure>

Vậy các điều kiện sau tương đương:

1) $AE^2 + BF^2 = 2MN^2$.
2) $x^2 + y^2 = 2\left(\dfrac{1 - x - y - xy}{2}\right)^2$.
3) $2(x^2 + y^2) = 1 + x^2 + y^2 + x^2 y^2 - 2x - 2y + 2x^2 y + 2y^2 x$.
4) $2x + 2y - 2x^2 y - 2y^2 x = 1 - x^2 - y^2 + x^2 y^2$.
5) $2x(1 - y^2) + 2y(1 - x^2) = (1 - x^2)(1 - y^2)$.
6) $\dfrac{2x}{1 - x^2} + \dfrac{2y}{1 - y^2} = 1$ (đúng).

*Nhận xét.* Bài toán khá khó, có 4 bạn tham gia giải đúng: Hoàng Đình Quân, Trần Văn Quân (Hưng Yên); Nguyễn Quang Huy (Thừa Thiên Huế); Phan Vĩnh Tiến (Phú Yên).

*Nguyễn Minh Hà*

## Bài L1/530

*Hai chất điểm $A$ và $B$ dao động điều hòa với cùng biên độ. Ở thời điểm ban đầu ($t = 0$), hai chất điểm đều đi qua vị trí cân bằng theo chiều dương. Biết chu kì dao động của các chất điểm $A$ và $B$ lần lượt là $T$ và $0{,}5T$. Tính tỉ số giữa tốc độ của chất điểm $A$ và tốc độ của chất điểm $B$ tại thời điểm $t = \dfrac{T}{12}$.*

**Lời giải.** Áp dụng công thức độc lập thời gian giữa li độ và vận tốc:

$$\frac{x^2}{A^2} + \frac{v^2}{\omega^2 A^2} = 1 \Rightarrow |v| = \omega\sqrt{A^2 - x^2}; \qquad \left|\frac{v_A}{v_B}\right| = \frac{\omega_A\sqrt{A^2 - x_A^2}}{\omega_B\sqrt{A^2 - x_B^2}} = \frac{T_B\sqrt{A^2 - x_A^2}}{T_A\sqrt{A^2 - x_B^2}}.$$

Vì khi $t = 0$ các chất điểm $A, B$ đều đi qua vị trí cân bằng, do đó vị trí của chúng sau $t = \dfrac{T}{12}$ là:

$$\begin{cases} x_A = \dfrac{A}{2} \\ x_B = \dfrac{A\sqrt{3}}{2} \end{cases} \Rightarrow \left|\frac{v_A}{v_B}\right| = \frac{0{,}5 T_A \sqrt{A^2 - \left(\dfrac{A}{2}\right)^2}}{T_A \sqrt{A^2 - \left(\dfrac{A\sqrt{3}}{2}\right)^2}} = \frac{\sqrt{3}}{2}.$$

*Nhận xét.* Các bạn có lời giải đúng đến từ Đồng Tháp, Hà Tĩnh, Thừa Thiên Huế, Hưng Yên.

*Đinh Thị Thái Quỳnh*

## Bài L2/530

*Đặt một điện áp xoay chiều vào hai đầu đoạn mạch $AMNB$. Trong đó, đoạn mạch $AM$ chứa điện trở thuần $R$, đoạn $MN$ chứa cuộn dây không thuần cảm có độ tự cảm $L$ và điện trở $r$ hoạt động. Biểu thức điện áp giữa hai đầu các đoạn mạch $AN, MB$ và $NB$ lần lượt là*

$$u_{AN} = 2\sqrt{2}U\cos(\omega t + \varphi); \quad u_{MB} = 2U\cos(\omega t + \varphi); \quad u_{NB} = U'\cos\left(\omega t + \varphi - \frac{2\pi}{3}\right).$$

*Xác định tỉ số $\dfrac{r}{R}$.*

**Lời giải.** Sử dụng phương pháp giản đồ vectơ ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-07-l2.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/530">
</figure>

Vì $u_{AN}$ cùng pha với $u_{MB}$, do vậy $\vec{U}_{AN}$ song song với $\vec{U}_{MB}$. Từ giản đồ vectơ, áp dụng định lí Thales trong tam giác ta có:

$$\frac{r}{R} = \frac{U_r}{U_R} = \frac{U_{MB}}{U_{AN}} = \frac{2}{2\sqrt{2}} = \frac{1}{\sqrt{2}}.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.

*Nguyễn Xuân Quang*
