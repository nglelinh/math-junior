---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 350) & Đọc lại cho đúng"
slug: "10-giai-bai-ky-truoc-350"
section: "Giải bài kì trước"
author: "THTT"
issue: 354
month: "12"
year: 2006
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/354/10-giai-bai-ky-truoc-350/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/350 (Lớp 6)

*Chứng minh rằng $A = 2005^{2007^{2006}} + 2006^{2005^{2007}} + 2007^{2006^{2005}}$ chia hết cho $102$.*

**Lời giải.** Với $a, m, n$ nguyên, ta có các đẳng thức:
- $(am + 1)(an + 1) = ak + 1$ (1);
- $(am - 1)(an - 1) = ah + 1$ (2);
- $(am + 1)(an - 1) = at - 1$ (3) ($k, h, t \in \mathbb{Z}$).

Vì $102 = 3 \cdot 34$ và $(3, 34) = 1$, ta chứng minh $A$ chia hết cho $3$ và $34$:
- **Chia hết cho $3$:** Với $a = 3$, $2007 = 3 \cdot 669 = 3n$, nên $2007^{2006^{2005}} = 3r$ (4); $2005^{2007^{2006}} = (3(n - 1) + 1)^{2007^{2006}} = 3k + 1$ (5); và với $2005^{2007} = 2s + 1$, $2006^{2005^{2007}} = (3n - 1)^{2s+1} = 3u - 1$ (6). Suy ra $A = 3(k + u + r) \;\vdots\; 3$ $(*)$.
- **Chia hết cho $34$:** Với $a = 34$, $2006 = 34 \cdot 59 = 34n$, nên $2006^{2005^{2007}} = 34r$ (7); $2007^{2006^{2005}} = (34n + 1)^{2006^{2005}} = 34k + 1$ (8); và với $2007^{2006} = 2m + 1$, $2005^{2007^{2006}} = (34n - 1)^{2m+1} = 34v - 1$ (9). Suy ra $A = 34(v + r + k) \;\vdots\; 34$ $(**)$.

Từ $(*)$ và $(**)$ suy ra $A \;\vdots\; 102$. $\blacksquare$

*— Việt Hải*

### Bài T2/350 (Lớp 7)

*Xét tổng gồm $n$ số hạng $S_n = 1 + \dfrac{1}{1 + 2} + \dfrac{1}{1 + 2 + 3} + \dots + \dfrac{1}{1 + 2 + \dots + n}$ với $n \in \mathbb{N}^*$. Tìm số hữu tỉ $a$ nhỏ nhất để $S_n < a,\; \forall n \in \mathbb{N}^*$.*

**Lời giải.** Với mọi $k \in \mathbb{N}^*$ ta có $\dfrac{1}{1 + 2 + \dots + k} = \dfrac{2}{k(k + 1)} = 2\left(\dfrac{1}{k} - \dfrac{1}{k + 1}\right)$. Thay $k = 1, 2, \dots, n$ rồi cộng lại:

$$S_n = 2\left(1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{n} - \frac{1}{n + 1}\right) = 2\left(1 - \frac{1}{n + 1}\right) = 2 - \frac{2}{n + 1} < 2.$$

Ta chứng minh $a = 2$ là số hữu tỉ nhỏ nhất thỏa mãn. Giả sử tồn tại số hữu tỉ $b < 2$ sao cho $S_n < b,\; \forall n \in \mathbb{N}^*$. Khi đó $2 - \dfrac{2}{n + 1} < b \implies n + 1 < \dfrac{2}{2 - b},\; \forall n \in \mathbb{N}^*$, vô lí (chọn $n > \dfrac{2}{2 - b}$). Vậy $a = 2$. $\blacksquare$

*— Nguyễn Xuân Bình*

### Bài T3/350

*Tìm các nghiệm tự nhiên $(x; y)$ của phương trình $(x^2 + 4y^2 + 28)^2 = 17(x^4 + y^4 + 14y^2 + 49)$.*

**Lời giải.** Biến đổi phương trình về dạng:

$$[x^2 + 4(y^2 + 7)]^2 = 17[x^4 + (y^2 + 7)^2] \iff 16x^4 - 8x^2(y^2 + 7) + (y^2 + 7)^2 = 0$$

$$\iff [4x^2 - (y^2 + 7)]^2 = 0 \iff 4x^2 - y^2 = 7 \iff (2x + y)(2x - y) = 7. \qquad (1)$$

Vì $x, y \in \mathbb{N}$ nên $2x + y \ge 2x - y$ và $2x + y \ge 0$, từ (1) suy ra $\begin{cases} 2x + y = 7 \\ 2x - y = 1 \end{cases} \iff \begin{cases} x = 2 \\ y = 3. \end{cases}$

Vậy phương trình có nghiệm tự nhiên duy nhất $(x; y) = (2; 3)$. $\blacksquare$

*— Nguyễn Anh Dũng*

### Bài T4/350

*Giải hệ phương trình:*

$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y + z} = \dfrac{1}{2} \\ \dfrac{1}{y} + \dfrac{1}{x + z} = \dfrac{1}{3} \\ \dfrac{1}{z} + \dfrac{1}{x + y} = \dfrac{1}{4}. \end{cases} \qquad (I)$$

**Lời giải.** Điều kiện: $x, y, z \ne 0$ và $x \ne -y,\; y \ne -z,\; z \ne -x$ (1). Khi đó:

$$(I) \iff x + y + z = \frac{xy + xz}{2} = \frac{yz + yx}{3} = \frac{zx + zy}{4}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\frac{xy + xz}{2} = \frac{yz + yx}{3} = \frac{zx + zy}{4} = \frac{xy + yz + zx}{4{,}5} = \frac{yz}{2{,}5} = \frac{zx}{1{,}5} = \frac{xy}{0{,}5}.$$

Do $y, z \ne 0$ suy ra $y = \dfrac{5}{3}x,\; z = 5x$. Thay vào phương trình đầu của $(I)$:

$$\frac{1}{x} + \frac{1}{\frac{5}{3}x + 5x} = \frac{1}{2} \implies x = \frac{23}{10},\; y = \frac{23}{6},\; z = \frac{23}{2}.$$

Nghiệm thỏa mãn (1). Vậy hệ có nghiệm duy nhất $(x; y; z) = \left(\dfrac{23}{10};\; \dfrac{23}{6};\; \dfrac{23}{2}\right)$. $\blacksquare$

*— Trần Hữu Nam*

### Bài T5/350

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \sqrt{2x + 1} + \sqrt{3y + 1} + \sqrt{4z + 1}$, trong đó $x, y, z$ là ba số thực không âm thỏa mãn $x + y + z = 4$.*

**Lời giải.**
- **Tìm GTLN:** Áp dụng BĐT Bunhiacovski:
  $$P^2 = \left(\sqrt{2}\sqrt{x + \frac{1}{2}} + \sqrt{3}\sqrt{y + \frac{1}{3}} + \sqrt{4}\sqrt{z + \frac{1}{4}}\right)^2 \le (2 + 3 + 4)\left(x + y + z + \frac{1}{2} + \frac{1}{3} + \frac{1}{4}\right) = \frac{183}{4}.$$
  Suy ra $P \le \dfrac{\sqrt{183}}{2}$. Đẳng thức xảy ra khi $x = \dfrac{17}{27},\; y = \dfrac{49}{36},\; z = \dfrac{217}{108}$.
- **Tìm GTNN:** Đặt $a = \sqrt{2x + 1},\; b = \sqrt{3y + 1},\; c = \sqrt{4z + 1}$ thì $a, b, c \ge 1$. Ta có $a^2 + b^2 + c^2 = 3 + 2(x + y + z) + (y + 2z) \ge 3 + 2 \cdot 4 = 11$; và $(a - 1)(b - 1) + (b - 1)(c - 1) + (c - 1)(a - 1) \ge 0 \iff ab + bc + ca \ge 2P - 3$.
  Suy ra $P^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca) \ge 11 + 2(2P - 3) \implies (P + 1)(P - 5) \ge 0 \implies P \ge 5$. Đẳng thức xảy ra khi $x = 4,\; y = z = 0$. $\blacksquare$

*— Phạm Thị Bạch Ngọc*

### Bài T6/350

*Giả sử $M$ là một điểm nằm trong tam giác nhọn $ABC$ thỏa mãn điều kiện $\widehat{MBA} = \widehat{MCA}$. Gọi $K, L$ theo thứ tự là chân đường vuông góc hạ từ $M$ tới $AB, AC$. Chứng minh rằng hai điểm $K, L$ cách đều trung điểm của cạnh $BC$ và trung tuyến xuất phát từ $M$ của tam giác $MKL$ luôn đi qua một điểm cố định khi $M$ thay đổi bên trong tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-t6-350.svg' | relative_url }}" alt="Hình vẽ giải bài T6/350">
  <figcaption>Hình vẽ bài T6/350</figcaption>
</figure>

**Lời giải.**
- Gọi $P, Q, I$ lần lượt là trung điểm của $BM, CM, BC$. Tứ giác $IPMQ$ là hình bình hành, nên $IP = MQ,\; MP = QI$ và $\widehat{MPI} = \widehat{MQI}$ (1).
  Trong các tam giác vuông $\triangle KMB$ và $\triangle LMC$, ta có $KP = \dfrac{1}{2}MB = IQ$, $LQ = \dfrac{1}{2}MC = IP$, đồng thời $\widehat{KPM} = 2\widehat{ABM} = 2\widehat{ACM} = \widehat{LQM}$ (2). Từ (1) và (2) suy ra $\widehat{KPI} = \widehat{LQI}$, dẫn đến $\triangle KPI = \triangle IQL$ (c.g.c) $\implies KI = LI$.
- Gọi $H$ là trực tâm $\triangle ABC$, $S = CH \cap ML$, $R = BH \cap MK$. Ta có $\triangle BKM \backsim \triangle CLM \implies \dfrac{BK}{CL} = \dfrac{KM}{LM}$ và $\triangle BKR \backsim \triangle CLS \implies \dfrac{BK}{CL} = \dfrac{KR}{LS}$. Do đó $\dfrac{KR}{KM} = \dfrac{LS}{LM} \implies RS \parallel KL$. Vì $MRHS$ là hình bình hành nên $MH$ đi qua trung điểm của $RS$, suy ra $MH$ đi qua trung điểm của $KL$. Vậy trung tuyến xuất phát từ $M$ của $\triangle MKL$ luôn đi qua trực tâm $H$ cố định của $\triangle ABC$. $\blacksquare$

*— Vũ Kim Thủy*

### Bài T7/350

*Cho tam giác $ABC$ vuông ở $A$ và đường cao $AH$. Một đường tròn đi qua $B$ và $C$ cắt $AB$ và $AC$ lần lượt ở $M$ và $N$. Vẽ hình chữ nhật $AMDC$. Chứng minh rằng $HN$ vuông góc với $HD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-t7-350.svg' | relative_url }}" alt="Hình vẽ giải bài T7/350">
  <figcaption>Hình vẽ bài T7/350</figcaption>
</figure>

**Lời giải.** Do tứ giác $BMNC$ nội tiếp nên $\widehat{AMN} = \widehat{ACB}$, dẫn đến $\triangle AMN \backsim \triangle HCA$. Vậy $\dfrac{AM}{CH} = \dfrac{AN}{AH} \implies \dfrac{CD}{CH} = \dfrac{AN}{AH}$ (1) (vì $AMDC$ là hình chữ nhật). Mặt khác $\widehat{HCD} = \widehat{HAN}$ (hai góc có cạnh tương ứng vuông góc) (2). Từ (1) và (2) suy ra $\triangle HAN \backsim \triangle HCD$, do đó $\widehat{AHN} = \widehat{CHD}$. Mà $\widehat{AHN} + \widehat{CHN} = 90^\circ$ nên $\widehat{CHD} + \widehat{CHN} = 90^\circ$, hay $HN \perp HD$. $\blacksquare$

*— Hồ Quang Vinh*

### Bài T8/350

*Cho $a$ là một số tự nhiên lớn hơn $1$. Xét tập hợp khác rỗng $A \subset \mathbb{N}$ thỏa mãn điều kiện: Nếu $k \in A$ thì $k + 2a \in A$ và $\left[\dfrac{k}{a}\right] \in A$. Chứng minh rằng $A = \mathbb{N}$.*

**Lời giải (Theo bạn Hoàng Đức Ý, 11T, THPT chuyên Lam Sơn, Thanh Hóa).**
- Trước hết chứng minh $0 \in A$: Nếu trái lại, gọi $k > 0$ là phần tử bé nhất của $A$ thì $\left[\dfrac{k}{a}\right] \le \dfrac{k}{a} < k$ (do $a > 1$) và $\left[\dfrac{k}{a}\right] \in A$, mâu thuẫn. Do $0 \in A$ nên quy nạp suy ra $2ka \in A,\; \forall k \in \mathbb{N}$, từ đó $2k = \left[\dfrac{2ka}{a}\right] \in A$, tức $A$ chứa mọi số chẵn.
- Với $n \in \mathbb{N}$ bất kì, trong hai số $na$ và $na + 1$ có một số chẵn $2k \in A$. Vì $na \le 2k < (n + 1)a$ nên $n = \left[\dfrac{2k}{a}\right] \in A$. Vậy $A = \mathbb{N}$. $\blacksquare$

*— Đặng Hùng Thắng*

### Bài T9/350

*Tìm tất cả các hàm số liên tục $f : \mathbb{R} \to \mathbb{R}$ sao cho $9f(8x) - 9f(4x) + 2f(2x) = 100x,\; \forall x \in \mathbb{R}$ (1).*

**Lời giải.** Viết (1) dưới dạng $3[3f(8x) - 2f(4x) - 40x] = 3f(4x) - 2f(2x) - 20x$, tức $3g(2x) = g(x)$ (2) với $g(x) = 3f(4x) - 2f(2x) - 20x$ (3). Bằng quy nạp từ (2) thu được $g(x) = \dfrac{1}{3^n} g\left(\dfrac{x}{2^n}\right)$. Do $f$ liên tục nên $g$ liên tục trên $\mathbb{R}$; cho $n \to \infty$ suy ra $g(x) \equiv 0$.

Từ (3) ta có $3f(4x) - 2f(2x) - 20x = 0 \iff 3h(2x) = 2h(x)$ với $h(x) = f(2x) - 5x$. Quy nạp tiếp được $h(x) = \left(\dfrac{2}{3}\right)^n h\left(\dfrac{x}{2^n}\right)$; cho $n \to \infty$ suy ra $h(x) \equiv 0$, tức $f(x) = \dfrac{5}{2}x$. Thử lại thỏa mãn. $\blacksquare$

*— Nguyễn Văn Mậu*

### Bài T10/350

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = a(b - c)^3 + b(c - a)^3 + c(a - b)^3$, trong đó $a, b, c$ là các số thực không âm có tổng bằng $1$.*

**Lời giải.** Phân tích thành nhân tử:

$$P = (a - b)(b - c)(c - a)(a + b + c) = (a - b)(b - c)(c - a).$$

Vì $P(a, c, b) = -P(a, b, c)$ nên GTLN và GTNN là hai số đối nhau. Để tìm GTLN, do tính đối xứng hoán vị vòng quanh, giả sử $a > c > b \ge 0$. Đặt $d = a + b$ thì $d + c = 1$, và:

$$P = (a - b)(c - b)(a - c) \le (a + b) \cdot c \cdot (a + b - c) = d \cdot c(d - c).$$

Với $u, v > 0$ chọn sao cho $u + 1 = v - 1$ và $ud = vc = d - c$, ta tìm được $u = \sqrt{3} - 1,\; v = \sqrt{3} + 1$ ($uv = 2$). Áp dụng BĐT Cauchy ba số:

$$P \le \frac{1}{uv} \cdot ud \cdot vc \cdot (d - c) \le \frac{1}{2}\left(\frac{\sqrt{3}(d + c)}{3}\right)^3 = \frac{\sqrt{3}}{18}.$$

Đẳng thức xảy ra khi $a = \dfrac{3 + \sqrt{3}}{6},\; b = 0,\; c = \dfrac{3 - \sqrt{3}}{6}$. Vậy GTLN và GTNN của $P$ lần lượt là $\dfrac{\sqrt{3}}{18}$ và $-\dfrac{\sqrt{3}}{18}$. $\blacksquare$

*— Nguyễn Minh Đức*

### Bài T11/350

*Cho tam giác $ABC$ có tâm đường tròn nội tiếp $I$ và trọng tâm $G$. Gọi $R_1, R_2, R_3$ thứ tự là bán kính đường tròn ngoại tiếp các tam giác $IBC, ICA, IAB$; $R'_1, R'_2, R'_3$ tương ứng là bán kính đường tròn ngoại tiếp các tam giác $GBC, GCA, GAB$. Chứng minh rằng $R'_1 + R'_2 + R'_3 \ge R_1 + R_2 + R_3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-t11-350.svg' | relative_url }}" alt="Hình vẽ giải bài T11/350">
  <figcaption>Hình vẽ bài T11/350</figcaption>
</figure>

**Lời giải.** Trước hết chứng minh **Bổ đề:** *Với mọi điểm $M$ trong mặt phẳng tam giác $ABC$, ta có:*

$$\frac{MB \cdot MC}{AB \cdot AC} + \frac{MC \cdot MA}{BC \cdot BA} + \frac{MA \cdot MB}{CA \cdot CB} \ge 1. \qquad (1)$$

- *Trường hợp 1:* $M$ thuộc đường tròn ngoại tiếp $\triangle ABC$ (dùng diện tích $S_{ABMC} > S_{ABC}$ khi $M$ không trùng đỉnh).
- *Trường hợp 2:* $M$ không thuộc đường tròn ngoại tiếp $\triangle ABC$. Gọi $A', B', C'$ là giao điểm thứ hai của $AM, BM, CM$ với đường tròn ngoại tiếp $\triangle ABC$. Từ hai cặp tam giác đồng dạng $\triangle MAB \backsim \triangle MB'A'$ và $\triangle MAC \backsim \triangle MC'A'$ suy ra $\dfrac{MB \cdot MC}{AB \cdot AC} = \dfrac{MA'^2}{A'B' \cdot A'C'}$. Từ đó vế trái của (1) bằng $\dfrac{B'C' \cdot MA'^2 + C'A' \cdot MB'^2 + A'B' \cdot MC'^2}{B'C' \cdot C'A' \cdot A'B'} \ge \dfrac{B'C' \cdot I'A'^2 + C'A' \cdot I'B'^2 + A'B' \cdot I'C'^2}{B'C' \cdot C'A' \cdot A'B'} = 1$ (với $I'$ là tâm nội tiếp $\triangle A'B'C'$).

Áp dụng bổ đề cho $M \equiv G$ ta thu được **Hệ quả:** $\dfrac{m_b m_c}{bc} + \dfrac{m_c m_a}{ca} + \dfrac{m_a m_b}{ab} \ge \dfrac{9}{4}$.

Trở lại bài toán:
- Theo định lí sin, $R_1 = \dfrac{a}{2\sin(90^\circ + A/2)} = 2R\sin\dfrac{A}{2}$, tương tự cho $R_2, R_3$. Suy ra $R_1 + R_2 + R_3 = 2R\left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right) \le 3R$ (2).
- Mặt khác $R'_1 = \dfrac{a \cdot GB \cdot GC}{4 S_{GBC}} = \dfrac{\frac{4}{9} a m_b m_c}{\frac{4}{3} S_{ABC}} = \dfrac{4}{3}R\dfrac{m_b m_c}{bc}$, tương tự cho $R'_2, R'_3$. Do đó theo hệ quả:
  $$R'_1 + R'_2 + R'_3 = \frac{4}{3}R\left(\frac{m_b m_c}{bc} + \frac{m_c m_a}{ca} + \frac{m_a m_b}{ab}\right) \ge \frac{4}{3}R \cdot \frac{9}{4} = 3R. \qquad (3)$$

Từ (2) và (3) suy ra $R'_1 + R'_2 + R'_3 \ge R_1 + R_2 + R_3$. Đẳng thức xảy ra $\iff \triangle ABC$ đều. $\blacksquare$

*— Nguyễn Minh Hà*

### Bài T12/350

*Cho tứ diện $ABCD$ có độ dài các cạnh $BC = a,\; DA = a_1,\; CA = b,\; DB = b_1,\; AB = c,\; DC = c_1$. Gọi $G$ là trọng tâm tứ diện; $A_1, B_1, C_1, D_1$ là giao điểm của $AG, BG, CG, DG$ với mặt cầu ngoại tiếp tứ diện bán kính $R$. Chứng minh rằng:*

$$\frac{4}{R} \le \frac{1}{GA_1} + \frac{1}{GB_1} + \frac{1}{GC_1} + \frac{1}{GD_1} \le \frac{4\sqrt{6}}{9}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{a_1} + \frac{1}{b_1} + \frac{1}{c_1}\right). \qquad (*)$$

*(Ghi chú: Sửa hệ số vế phải từ $\dfrac{2\sqrt{3}}{3}$ ở đề in trước thành $\dfrac{4\sqrt{6}}{9}$.)*

**Lời giải (Dựa theo Nguyễn Thanh Long, 12A0, THPT Nguyễn Huệ, Kỳ Anh, Hà Tĩnh).** Gọi $O$ là tâm mặt cầu ngoại tiếp và $OG = d$.
1. Từ công thức Leibniz $\sum GA^2 = 4(R^2 - d^2)$ (1) và $GA \cdot R \ge \overrightarrow{GA} \cdot \overrightarrow{OA} = GA^2 + \overrightarrow{OG} \cdot \overrightarrow{GA}$, cộng bốn đỉnh suy ra $(\sum GA)R \ge \sum GA^2$ (2). Lại có $GA \cdot GA_1 = R^2 - d^2$ nên $\sum \dfrac{1}{GA_1} = \dfrac{1}{R^2 - d^2}\sum GA$ (3). Từ (1), (2), (3) suy ra $\sum \dfrac{1}{GA_1} \ge \dfrac{4}{R}$ (dấu bằng khi $O \equiv G$, tứ diện gần đều).
2. Ta có $\sum a^2 = 4\sum GA^2 = 16(R^2 - d^2)$. Theo BĐT Cauchy–Bunhiacovski, $\sum GA \le \sqrt{4\sum GA^2} = 4\sqrt{R^2 - d^2}$, nên từ (3) có $\sum \dfrac{1}{GA_1} \le \dfrac{4}{\sqrt{R^2 - d^2}}$. Kết hợp $6(\sum a^2) \ge (\sum a)^2$ và $(\sum a)\left(\sum \dfrac{1}{a}\right) \ge 36 \implies \sqrt{\sum a^2}\left(\sum \dfrac{1}{a}\right) \ge 6\sqrt{6}$, suy ra $\sum \dfrac{1}{GA_1} \le \dfrac{4\sqrt{6}}{9}\left(\sum \dfrac{1}{a}\right)$. Đẳng thức đồng thời xảy ra $\iff ABCD$ là tứ diện đều. $\blacksquare$

*— Nguyễn Đăng Phất*

### Bài L1/350

*Cho sơ đồ mạch điện như hình vẽ. Đặt vào $B$ và $O$ hiệu điện thế $U_{BO} = 3\text{ V}$ thì vôn kế mắc vào $D$ và $O$ chỉ $U_1 = 2\text{ V}$. Nếu thay vôn kế bằng ampe kế thì ampe kế chỉ $I_3 = 0{,}12\text{ A}$. Nếu bỏ ampe kế, đặt vào $D$ và $O$ hiệu điện thế $U_{DO} = 3\text{ V}$, còn vôn kế mắc vào $B$ và $O$ thì vôn kế chỉ $U_2 = 2\text{ V}$. Xác định $R_1, R_2, R_3$ (vôn kế lí tưởng, ampe kế lí tưởng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-l1-350.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/350">
  <figcaption>Sơ đồ mạch điện bài L1/350</figcaption>
</figure>

**Lời giải.**
- Khi đặt $U_{DO} = 3\text{ V}$ vào $D, O$ và vôn kế ở $B, O$ chỉ $U_2 = 2\text{ V}$: $U_{CO} = U_2 = 2\text{ V}$, suy ra $\dfrac{U_{DO}}{U_{CO}} = \dfrac{3}{2} = \dfrac{R_3 + R_2}{R_2} \implies R_2 = 2R_3$.
- Khi đặt $U_{BO} = 3\text{ V}$ vào $B, O$ và vôn kế ở $D, O$ chỉ $U_1 = 2\text{ V}$: tương tự $\dfrac{U_{BO}}{U_{CO}} = \dfrac{3}{2} = \dfrac{R_1 + R_2}{R_2} \implies R_2 = 2R_1$.
- Khi mắc ampe kế vào $D, O$: mạch gồm $R_1 \text{ nt } (R_2 \parallel R_3)$ với $R_{CO} = \dfrac{R_2 R_3}{R_2 + R_3} = \dfrac{2}{3}R_3 = \dfrac{2}{3}R_1$. Từ đó $U_{CO} = \dfrac{R_{CO}}{R_1 + R_{CO}} U_{BO} = \dfrac{6}{5}\text{ V}$. Vì $I_3 = I_A = 0{,}12\text{ A}$ nên $R_3 = \dfrac{U_{CO}}{I_3} = 10\,\Omega$. Vậy $R_1 = R_3 = 10\,\Omega$ và $R_2 = 20\,\Omega$. $\blacksquare$

*— Mai Anh*

### Bài L2/350

*Một người bắn cung bắn trúng đích cách xa $100\text{ m}$ khi không có gió. Khi có gió thổi vuông góc với đường bay, người đó phải nhắm vào điểm cách đích một đoạn $D$ ngược chiều gió. Khi treo mũi tên vào thanh cứng, gió làm lệch thanh một góc nhỏ $\theta$ khỏi phương thẳng đứng. a) Lập biểu thức $D$ theo thời gian bay $t$, góc $\theta$ và gia tốc $g$. b) Tính $D$ với $t = 2\text{ s},\; \theta = 0{,}05\text{ rad},\; g = 9{,}8\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-l2-350-hinh-1.svg' | relative_url }}" alt="Hình 1 — Phân tích lực gió tác dụng vào mũi tên">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/gbkt-l2-350-hinh-2.svg' | relative_url }}" alt="Hình 2 — Quỹ đạo bay của mũi tên trong gió ngang">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**
- **a)** Từ hình 1, lực gió $F_{\text{gió}} = mg\tan\theta$, gây gia tốc ngang $a = \dfrac{F_{\text{gió}}}{m} = g\tan\theta$ (1). Chọn hệ tọa độ $xOy$ như hình 2, mũi tên bắn với vận tốc đầu $\vec{v}_0$ hợp với $Oy$ góc $\alpha$:
  $$y = v_0 \cos\alpha \cdot t \quad (2), \qquad x = v_0 \sin\alpha \cdot t - \frac{1}{2}at^2 \quad (3).$$
  Khi trúng đích ($y = L,\; x = 0$), từ (2) và (3) suy ra $D = L\tan\alpha = \dfrac{1}{2}at^2 = \dfrac{1}{2}g\tan\theta \cdot t^2$.
- **b)** Với $\theta = 0{,}05\text{ rad}$ nhỏ, $\tan\theta \approx \theta$, nên $D \approx \dfrac{1}{2} \cdot 9{,}8 \cdot 0{,}05 \cdot 2^2 = 0{,}98\text{ m}$. $\blacksquare$

*— Nguyễn Văn Thuận*

---

### Đọc lại cho đúng

Trong lời giải bài **T11/349** THTT số 353 (11.2006) đã in thiếu đôi chỗ, xin giải thích lại:
1. Trong bổ đề 1 (trang 24, cột phải) kí hiệu $\alpha = S_{MBC},\; \beta = S_{MCA},\; \gamma = S_{MAB}$.
2. Để tính $\dfrac{S}{S_2}$ (trang 25, cột phải) dùng bổ đề 1 với $M$ là giao điểm của $AA_2, BB_2, CC_2$ rồi sử dụng bổ đề 2.

Thành thật xin lỗi tác giả và bạn đọc. — **THTT**
