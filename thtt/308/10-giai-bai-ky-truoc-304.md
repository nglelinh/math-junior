---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 304)"
slug: "10-giai-bai-ky-truoc-304"
section: "Giải bài kì trước"
author: "Các tác giả & Ban biên tập THTT"
issue: 308
month: "02"
year: 2003
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/308/10-giai-bai-ky-truoc-304/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/304 *(bản in ghi T1/303)*

*Tìm tất cả các số nguyên dương $N$ có ba chữ số sao cho cộng các chữ số của $N$ với $N$ và với số được viết bởi các chữ số của $N$ theo thứ tự ngược lại, ta được một số chính phương.*

**Lời giải.** Đặt $N = \overline{abc}$ với $0 \le b \le 9$, $1 \le a, c \le 9$. Theo đề bài có:
$$\overline{abc} + \overline{cba} + a + b + c = m^2 \iff 102(a + b + c) - 81b = m^2. \qquad (1)$$
Từ đó phải có $m \;\vdots\; 3 \implies m^2 \;\vdots\; 9 \implies (a + b + c) \;\vdots\; 3$. Đặt $m = 3k$ và $a + b + c = 3h$ ($1 \le h \le 9$) thay vào $(1)$ được:
$$34h - 9b = k^2. \qquad (2)$$
Đặt $k = 9p + r$ thì $k^2 = 9t + s$, trong đó có sự tương ứng $r = 0, 1, 2, 3, 4, 5, 6, 7, 8$ với $s = 0, 1, 4, 0, 7, 7, 0, 4, 1$. Vì $k^2 = 9(3h - b) + 7h$ chia cho 9 có dư $s$ bằng $1, 4, 7, 0$ nên $h$ chỉ có thể là $1, 4, 7, 9$ tương ứng với $s$ bằng $7, 1, 4, 0$.

Xét 4 trường hợp:
1) $h = 1 \implies a + b + c = 3$ mà $a + c \ge 2 \implies b = 1$. Có $N = 111$ thỏa mãn đề bài.
2) $h = 4 \implies a + b + c = 12$ và $k^2 = 9t + 1 \implies k = 9p + r$ với $r$ bằng $1, 8 \quad (3)$. Từ $(2)$ có $k^2 = 136 - 9b \implies 8 \le k \le 11$. Từ đó và $(3)$, suy ra hoặc $k = 8 \implies b = 8, a + c = 4$, hoặc $k = 10 \implies b = 4, a + c = 8$. Ta có các số $N$ bằng $183, 381, 282, 147, 741, 246, 642, 345, 543, 444$ thỏa mãn đề bài.
3) $h = 7 \implies a + b + c = 21$ và $k^2 = 9t + 4 \implies k = 9p + r$ với $r$ bằng $2, 7 \quad (4)$. Từ $(2)$ có $k^2 = 238 - 9b \implies 13 \le k \le 15$: không có $k$ thỏa mãn $(4)$.
4) $h = 9 \implies a + b + c = 27 \implies a = b = c = 9, k = 15$. Có $N = 999$ thỏa mãn đề bài.

Tóm lại có tất cả 12 số $N$ phải tìm là $111, 183, 381, 282, 147, 741, 246, 642, 345, 543, 444, 999$.

*Nhận xét (Việt Hải):* Nhiều bạn không chú ý xét $k^2 = 9t + s$ nên lời giải dài dòng; cụm "số được viết theo thứ tự ngược lại" ngụ ý $c \ne 0$. Nhiều bạn THCS trên cả nước có lời giải đúng, đầy đủ.

## Bài T2/304

*Giải phương trình:*
$$\sqrt{x - 2} + \sqrt{4 - x} = 2x^2 - 5x - 1. \qquad (1)$$

**Lời giải.** Điều kiện để căn có nghĩa là $2 \le x \le 4$.
$$\begin{aligned}
\text{PT } (1) &\iff 2x^2 - 5x - 1 - \sqrt{x - 2} - \sqrt{4 - x} = 0 \\
&\iff 2x^2 - 5x - 3 - (\sqrt{x - 2} - 1) - (\sqrt{4 - x} - 1) = 0 \\
&\iff (2x + 1)(x - 3) - \frac{x - 3}{\sqrt{x - 2} + 1} - \frac{3 - x}{\sqrt{4 - x} + 1} = 0 \\
&\iff (x - 3)\left(2x + 1 - \frac{1}{\sqrt{x - 2} + 1} + \frac{1}{\sqrt{4 - x} + 1}\right) = 0 \\
&\iff x - 3 = 0
\end{aligned}$$
vì theo điều kiện $x \ge 2$ thì biểu thức trong ngoặc bên phải là dương. Phương trình đã cho chỉ có nghiệm duy nhất là $x = 3$.

*Nhận xét (Vũ Đình Hòa):* Bạn Ngô Vĩnh Thái (9A1, THCS Giấy Phong Châu, Phú Thọ) giải bài toán tổng quát với $a + 2 < b$:
$$\sqrt{x - a} + \sqrt{b - x} = (b - a)x^2 - \left(\frac{b^2 - a^2}{2} - \sqrt{\frac{b - a}{2}}\right)x - \left(\frac{a + b}{2} - 2\right)\sqrt{\frac{b - a}{2}}.$$

## Bài T3/304

*Tìm giá trị nhỏ nhất của biểu thức $x^4 + y^4$, trong đó $x, y$ là hai số thực thỏa mãn các điều kiện $x \ge a$ và $x + y \ge a + 1$ với số $a \ge 1$ cho trước.*

**Lời giải.** Ta giải bài toán với điều kiện tổng quát hơn: $x \ge a$ và $x + y \ge a + b$ với các số $a \ge b > 0$ đã cho.

*Cách 1.* Từ điều kiện trên có:
$$ax + by = (a - b)x + b(x + y) \ge (a - b)a + b(a + b) = a^2 + b^2. \qquad (1)$$
Áp dụng bất đẳng thức Bunhiacôpxki được:
$$(ax + by)^2 \le (a^2 + b^2)(x^2 + y^2). \qquad (2)$$
Từ $(1), (2)$ suy ra $x^2 + y^2 \ge a^2 + b^2 \quad (3)$.

Từ điều kiện $x^2 \ge a^2$ và $(3)$ lại lập luận như trên ta được $x^4 + y^4 \ge a^4 + b^4 \quad (4)$. Khi $x = a, y = b$ thì đẳng thức xảy ra ở $(3)$ và $(4)$, do đó giá trị nhỏ nhất của $x^4 + y^4$ là $a^4 + b^4$ (với $b = 1$ là $a^4 + 1$).

*Cách 2.* Áp dụng bất đẳng thức Côsi cho 4 số dương ta có:
$$x^4 + 3a^4 \ge 4a^3 x \quad (5), \qquad y^4 + 3b^4 \ge 4b^3|y| \ge 4b^3 y. \quad (6)$$
Cộng theo từng vế $(5)$ và $(6)$ và từ điều kiện bài toán có:
$$x^4 + y^4 + 3a^4 + 3b^4 \ge 4(a^3 - b^3)x + 4b^3(x + y) \ge 4(a^3 - b^3)a + 4b^3(a + b) \iff x^4 + y^4 \ge a^4 + b^4.$$

*Nhận xét (Việt Hải):* Một số bạn tổng quát hóa bằng quy nạp $x^{2^n} + y^{2^n} \ge a^{2^n} + b^{2^n}$. Khá nhiều bạn kết luận nhầm là $x^4 + y^4 \ge 2$ (chỉ đúng khi $a = 1$) hoặc quên $y$ có thể âm.

## Bài T4/304

*Cho tam giác đều $ABC$. Hãy dựng một đường thẳng đi qua tâm của tam giác, cắt các cạnh $AB, AC$ và tia $BC$ theo thứ tự tại $D, E$ và $F$ sao cho $DE = EF$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/t4-304.svg' | relative_url }}" alt="Hình Bài T4/304">
  <figcaption>Hình Bài T4/304</figcaption>
</figure>

*Phân tích.* Giả sử đã dựng được đường thẳng $DF$ thỏa mãn qua $G$ và $DE = EF$. Gọi $M$ là trung điểm của $BC$, đặt $AB = a$. Kẻ $DI \parallel BC, GH \parallel BC$. Ta có $CF = DI = AD$ và $\dfrac{GH}{MC} = \dfrac{2}{3}$. Suy ra:
$$\frac{GE}{EF} = \frac{GH}{CF} = \frac{2MC}{3CF} = \frac{a}{3CF} = \frac{a}{3AD}. \qquad (1)$$
Theo tính chất đường phân giác có $\dfrac{DG}{GF} = \dfrac{BD}{BF}$. Từ đó:
$$\frac{DG}{DF} = \frac{BD}{BD + BF} = \frac{BD}{BD + a + CF} = \frac{BD}{BD + a + AD} = \frac{BD}{2a} \implies \frac{DG}{EF} = \frac{BD}{a}. \qquad (2)$$
Từ $(1)$ và $(2)$ có $\dfrac{DE}{EF} = \dfrac{GE}{EF} + \dfrac{GD}{EF} = \dfrac{a}{3AD} + \dfrac{BD}{a} = 1$ nên $\dfrac{a}{3AD} + 1 - \dfrac{AD}{a} = 1$. Do đó $AD = \dfrac{a}{\sqrt{3}}$. Vậy $AD = AG$.

*Cách dựng.* Lấy $A$ làm tâm vẽ đường tròn bán kính $AG$, cắt $AB$ ở $D$. Đường thẳng $DG$ cắt $AB, AC$ và tia $BC$ theo thứ tự tại $D, E, F$ là đường cần dựng.

*Chứng minh.* Kẻ $AK \perp DG$, kẻ $DN \parallel AC$. Ta có $\widehat{KAG} = 15^\circ$, $\widehat{AGD} = 75^\circ = \widehat{ADG}$. Mặt khác $BD = BN$, $\widehat{GBD} = \widehat{GBN}$, $BG$ chung nên $\triangle GBD = \triangle GBN$. Suy ra $\widehat{GND} = \widehat{GDN} = 180^\circ - 60^\circ - 75^\circ = 45^\circ$. Do đó $\widehat{DGN} = 90^\circ$. Ta có $\widehat{GNF} = 180^\circ - \widehat{GND} - \widehat{DNB} = 75^\circ$. Do đó $\triangle AKG \backsim \triangle FGN$. Suy ra $\dfrac{AG}{NF} = \dfrac{KG}{GN}$. Nên $\dfrac{AD}{NF} = \dfrac{KG}{DG} = \dfrac{1}{2}$ hay $NF = 2AD = 2NC$. Vậy $NC = CF$. Cùng với $CE \parallel DN$ suy ra $DE = EF$.

*Biện luận.* Đường tròn tâm $A$ bán kính $AG$ cắt $AB$ tại 1 điểm $D$ duy nhất nên bài toán có một nghiệm hình.

*Nhận xét (Vũ Kim Thủy):* Một số bạn dùng định lí Mênêlauýt làm bài toán này. Các bạn giải tốt đến từ Bắc Giang, Phú Thọ, Hải Phòng, Thanh Hóa, Quảng Trị, Tp. Hồ Chí Minh.

## Bài T5/304

*Cho tam giác $ABC$ với các đường cao $AD, BE, CF$. Gọi $C_1$ và $B_1$, $A_2$ và $C_2$, $A_3$ và $B_3$ theo thứ tự là hình chiếu vuông góc của $D$ lên $AB$ và $AC$, của $E$ lên $BC$ và $BA$, của $F$ lên $CB$ và $CA$. Gọi giao điểm của $BC$ và $B_1 C_1$, $AC$ và $A_2 C_2$, $AB$ và $A_3 B_3$ là $M, N, P$ theo thứ tự. Chứng minh rằng $M, N, P$ thẳng hàng.*

**Lời giải** *(Theo bạn Nguyễn Trung Kiên A, 9A, THCS Giấy Phong Châu, Phú Thọ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/t5-304.svg' | relative_url }}" alt="Hình Bài T5/304">
  <figcaption>Hình Bài T5/304</figcaption>
</figure>

Áp dụng định lí Mênêlauýt cho $\triangle ABC$ với cát tuyến $MB_1$ ta có:
$$\frac{MB}{MC} \cdot \frac{B_1 C}{B_1 A} \cdot \frac{C_1 A}{C_1 B} = 1. \qquad (1)$$
Xét $\triangle ADB$ vuông có $\dfrac{C_1 A}{C_1 B} = \dfrac{C_1 A \cdot AB}{C_1 B \cdot AB} = \dfrac{AD^2}{BD^2}$; tương tự xét $\triangle ADC$ vuông có $\dfrac{B_1 C}{B_1 A} = \dfrac{CD^2}{AD^2}$.

Từ $(1)$ suy ra $\dfrac{MB}{MC} = \dfrac{BD^2}{CD^2}$. Lặp lại quá trình trên ta cũng có $\dfrac{NC}{NA} = \dfrac{CE^2}{AE^2}$; $\dfrac{PA}{PB} = \dfrac{AF^2}{BF^2}$. Vậy:
$$\frac{MB}{MC} \cdot \frac{NC}{NA} \cdot \frac{PA}{PB} = \left(\frac{BD}{CD} \cdot \frac{CE}{AE} \cdot \frac{AF}{BF}\right)^2. \qquad (2)$$
Sử dụng định lí Xêva cho $\triangle ABC$ với bộ ba đường thẳng đồng quy $AD, BE, CF$ thì có $\dfrac{BD}{CD} \cdot \dfrac{CE}{AE} \cdot \dfrac{AF}{BF} = 1 \quad (3)$. Từ $(2), (3)$ có $\dfrac{MB}{MC} \cdot \dfrac{NC}{NA} \cdot \dfrac{PA}{PB} = 1$, theo định lí Mênêlauýt đảo cho $\triangle ABC$ suy ra $M, N, P$ thẳng hàng (đpcm).

Chứng minh trên đúng trong cả 2 trường hợp $\triangle ABC$ nhọn và tù, còn nếu $\triangle ABC$ vuông thì kết quả là hiển nhiên.

*Nhận xét (Hồ Quang Vinh):* Chú ý bài toán chỉ đúng với $\triangle ABC$ không cân vì khi đó mới tồn tại các giao điểm như đề bài yêu cầu.

## Bài T6/304

*Cho bảng hình vuông gồm $13 \times 13$ ô vuông. Người ta tô màu đỏ ở $S$ ô vuông của bảng sao cho không có 4 ô đỏ nào nằm ở 4 góc của một hình chữ nhật. Hỏi giá trị lớn nhất của $S$ có thể là bao nhiêu?*

**Lời giải** *(của bạn Lê Tôn Chánh, 11T, Lê Quý Đôn, Tp. Quy Nhơn, Bình Định).* Gọi $x_i$ là số ô được tô đỏ ở dòng thứ $i$. Ta có $S = \displaystyle\sum_{i=1}^{13} x_i$. Ở hàng thứ $i$ số các cặp ô đỏ là $C_{x_i}^2 = \dfrac{x_i(x_i - 1)}{2}$. Vậy tổng số các cặp ô đỏ là $A = \displaystyle\sum_{i=1}^{13} \frac{x_i(x_i - 1)}{2}$.

Chiếu các cặp ô đỏ xuống một hàng ngang nào đó. Do giả thiết thì không có cặp ô đỏ nào có hình chiếu trùng nhau. Vậy:
$$C_{13}^2 = 78 \ge A = \sum_{i=1}^{13} \frac{x_i(x_i - 1)}{2} \iff \sum_{i=1}^{13} x_i^2 - \sum_{i=1}^{13} x_i \le 156.$$
Theo bất đẳng thức Bunhiacôpxki: $\left(\displaystyle\sum_{i=1}^{13} x_i\right)^2 \le 13\left(\sum_{i=1}^{13} x_i^2\right)$ ta suy ra:
$$\frac{S^2}{13} - S \le \sum_{i=1}^{13} x_i^2 - \sum_{i=1}^{13} x_i \le 156 \iff S^2 - 13S - 2028 \le 0 \implies S \le 52.$$
Đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_{13} = 4$: mỗi dòng có 4 ô tô đỏ. Ta có thể dễ dàng thực hiện được cách tô màu như vậy. Vậy $S_{\max} = 52$.

*Nhận xét (Đặng Hùng Thắng):* Nhiều bạn mở rộng cho bảng $m \times m$; một số bạn chỉ chứng minh $S \le 52$ mà không chỉ ra cách tô 52 ô thỏa mãn đã vội kết luận $S_{\max} = 52$.

## Bài T7/304

*Dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $u_n = \dfrac{\sqrt{n} \cdot \sqrt[n]{7n + 10}}{(n + 1) \cdot 3^n}$ với mọi $n = 1, 2, 3, \dots$. Chứng minh rằng $u_1 + u_2 + \dots + u_n < 4$ với mỗi giá trị của $n$.*

**Lời giải** *(của các bạn Nguyễn Kim Liên, 8D, THCS Gio Mai; Dương Bảo Nhân, 9, THCS Đại Hòa, Quảng Trị và một số bạn khác).*

Với mỗi số tự nhiên $k \ge 3$, áp dụng bất đẳng thức Côsi cho $k$ số, $k - 1$ số 1 và một số $7k + 10$ ta có:
$$\sqrt[k]{7k + 10} < \frac{k - 1 + 7k + 10}{k} = \frac{8k + 9}{k} < \frac{9(k + 1)}{k}.$$
Do đó:
$$u_k < \frac{\sqrt{k}}{(k + 1) \cdot 3^k} \cdot \frac{9(k + 1)}{k} = \frac{9}{\sqrt{k} \cdot 3^k} < \frac{8}{3^k} = 4\left(\frac{1}{3^{k-1}} - \frac{1}{3^k}\right).$$
Bởi vậy:
$$\sum_{k=3}^{n} u_k < 4\sum_{k=3}^{n}\left(\frac{1}{3^{k-1}} - \frac{1}{3^k}\right) = 4\left(\frac{1}{3^2} - \frac{1}{3^n}\right) < \frac{4}{9}.$$
Chú ý $u_1 = \dfrac{17}{6}$, $u_2 = \dfrac{\sqrt{48}}{27} < \dfrac{7}{27}$. Như vậy:
$$\sum_{k=1}^{n} u_k < \frac{17}{6} + \frac{7}{27} + \frac{4}{9} < 4 \text{ (đpcm)}.$$

*Nhận xét (Nguyễn Minh Đức):* Tòa soạn nhận được hơn 120 bài, hầu hết giải đúng, trong đó có nhiều học sinh THCS.

## Bài T8/304

*Tìm mọi hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện:*
$$f(x - f(y)) = f(x + y^{2002}) + f(f(y) + y^{2002}) + 1 \qquad (1)$$
*với mọi $x, y$ thuộc $\mathbb{R}$.*

**Lời giải.** Với $y = 0$ thì từ $(1)$ ta có:
$$f(x - f(0)) = f(x) + f(f(0)) + 1, \quad \forall x \in \mathbb{R}. \qquad (2)$$
Nếu $f(0) = 0$ thì từ $(2)$ suy ra $f(x) = f(x) + 1 \implies$ không tồn tại $f(x)$ như thế. Do vậy $f(0) = c \ne 0$.

Với $x = f(y)$ thì từ $(1)$ ta thu được:
$$f\left(f(y) + y^{2002}\right) = \frac{c - 1}{2}, \quad \forall y \in \mathbb{R}.$$
Do vậy, từ $(1)$ ta thu được:
$$f(x - f(y)) = f(x + y^{2002}) + b \quad \text{với } b = \frac{c + 1}{2}. \qquad (3)$$
Trong $(3)$ thay $x$ bởi $x + f(y)$, ta được:
$$f(x) = f(x + f(y) + y^{2002}) + b, \quad \forall x, y \in \mathbb{R}. \qquad (4)$$
Đặt $f(y) + y^{2002} = g(y)$ thì $g(0) = c \ne 0$ và $(4)$ có dạng $f(x) = f(x + g(y)) + b \quad (5)$.

Xét $h(y) = g(y + g(0)) - g(y)$. Khi đó:
$$h(y) = f(y + g(0)) + [y + g(0)]^{2002} - f(y) - y^{2002} = f(y) - b + [y + g(0)]^{2002} - f(y) - y^{2002} = (y + c)^{2002} - y^{2002} - b.$$
Vậy $h(y)$ là một đa thức bậc 2001 có miền giá trị $(-\infty, +\infty)$.

Mặt khác từ $(5)$ ta cũng có:
$$f(x + h(y)) = f(x + h(y) + g(y)) + b = f(x + g(y + g(0))) + b = f(x), \quad \forall x, y \in \mathbb{R}$$
do vậy $f(x + t) = f(x), \forall x, t \in \mathbb{R}$ và suy ra $f(x) = a, \forall x$. Thế vào phương trình ta thu được $a = -1$.

*Kết luận:* $f(x) \equiv -1,\; \forall x \in \mathbb{R}$.

*Nhận xét (Nguyễn Văn Mậu):* Đa số các bạn có lời giải như trên.

## Bài T9/304

*Cho hai đường tròn đồng tâm $(O, r)$ và $(O, R)$ với $r < R$. Tam giác $ABC$ nội tiếp đường tròn $(O, r)$ và tam giác $A_1 B_1 C_1$ nội tiếp đường tròn $(O, R)$ sao cho các điểm $A_1, B_1, C_1$ theo thứ tự thuộc các tia $BC, CA, AB$. Chứng minh rằng $\dfrac{S(A_1 B_1 C_1)}{S(ABC)} \ge \left(\dfrac{R}{r}\right)^2$, trong đó $S(XYZ)$ kí hiệu diện tích của tam giác $XYZ$.*

**Lời giải** *(của bạn Phạm Văn Thắng, 12T, PTNK Tp. Hồ Chí Minh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/t9-304.svg' | relative_url }}" alt="Hình Bài T9/304">
  <figcaption>Hình Bài T9/304</figcaption>
</figure>

Ta có:
$$\begin{cases} A_1 B \cdot A_1 C = \mathcal{P}_{A_1/(O, r)} = R^2 - r^2 \\ B_1 C \cdot B_1 A = \mathcal{P}_{B_1/(O, r)} = R^2 - r^2 \\ C_1 A \cdot C_1 B = \mathcal{P}_{C_1/(O, r)} = R^2 - r^2. \end{cases} \qquad (1)$$
Mặt khác, trong tam giác $ABC$, ta có:
$$\sin A \cdot \sin B \cdot \sin C \le \frac{3\sqrt{3}}{8} \implies BC \cdot CA \cdot AB \le 3\sqrt{3} r^3. \qquad (2)$$
Vậy:
$$\begin{aligned}
\frac{S(A_1 B_1 C_1)}{S(ABC)} &= \frac{S(ABC) + S(AB_1 C_1) + S(BC_1 A_1) + S(CA_1 B_1)}{S(ABC)} \\
&= 1 + \frac{AB_1 \cdot AC_1}{AB \cdot AC} + \frac{BC_1 \cdot BA_1}{BC \cdot BA} + \frac{CA_1 \cdot CB_1}{CA \cdot CB} \\
&\ge 1 + 3\sqrt[3]{\frac{AB_1 \cdot AC_1}{AB \cdot AC} \cdot \frac{BC_1 \cdot BA_1}{BC \cdot BA} \cdot \frac{CA_1 \cdot CB_1}{CA \cdot CB}} \quad \text{(BĐT Côsi)} \\
&= 1 + 3\sqrt[3]{\frac{A_1 B \cdot A_1 C \cdot B_1 C \cdot B_1 A \cdot C_1 A \cdot C_1 B}{(BC \cdot CA \cdot AB)^2}} \\
&\ge 1 + 3\frac{R^2 - r^2}{3r^2} = 1 + \frac{R^2 - r^2}{r^2} = \frac{R^2}{r^2} \quad \text{(theo (2))}.
\end{aligned}$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều.

*Nhận xét (Nguyễn Minh Hà):* Bạn Nguyễn Chí Hiệp còn đề xuất bất đẳng thức $\dfrac{P(A_1 B_1 C_1)}{P(ABC)} \ge \dfrac{R}{r}$ với $P(\cdot)$ là chu vi tam giác.

## Bài T10/304

*Cho một hình cầu tâm $O$ bán kính $r$. Một tứ diện $A_1 A_2 A_3 A_4$ ngoại tiếp hình cầu. Các mặt phẳng tiếp xúc với hình cầu và song song với các mặt của tứ diện $A_1 A_2 A_3 A_4$ cắt tứ diện này thành 4 tứ diện nhỏ. Gọi $r_1, r_2, r_3, r_4$ và $h_1, h_2, h_3, h_4$ theo thứ tự là bán kính hình cầu nội tiếp tứ diện nhỏ đỉnh $A_1, A_2, A_3, A_4$ và đường cao hạ từ đỉnh $A_1, A_2, A_3, A_4$ của các tứ diện nhỏ. Chứng minh rằng tổng $\dfrac{r_1}{h_1} + \dfrac{r_2}{h_2} + \dfrac{r_3}{h_3} + \dfrac{r_4}{h_4}$ là một số không đổi khi $A_1 A_2 A_3 A_4$ thay đổi nhưng vẫn luôn ngoại tiếp hình cầu.*

**Lời giải.** Giả sử tiếp diện song song với mặt phẳng chứa mặt $A_j A_k A_l$ của tứ diện $A_1 A_2 A_3 A_4$ (ngoại tiếp mặt cầu $(O, r)$) cắt các cạnh $A_i A_j, A_i A_k$ và $A_i A_l$ theo thứ tự ở các điểm $A_{ij}, A_{ik}, A_{il}$, $\{i, j, k, l\} = \{1, 2, 3, 4\}$. Kí hiệu $l_i$ là độ dài đường cao $A_i H_i$ ($i = 1, 2, 3, 4$) hạ từ đỉnh $A_i$ của tứ diện $A_1 A_2 A_3 A_4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/t10-304.svg' | relative_url }}" alt="Hình Bài T10/304 — Tứ diện ngoại tiếp mặt cầu">
  <figcaption>Hình Bài T10/304</figcaption>
</figure>

Phép vị tự tâm $A_i$, tỉ số $k_i = \dfrac{h_i}{l_i}$ biến tứ diện $A_i A_j A_k A_l$ thành tứ diện $A_i A_{ij} A_{ik} A_{il}$ (hình vẽ tương ứng với $i = 4$ và $j = 1, k = 2, l = 3$); do đó cũng biến mặt cầu $(O, r)$ nội tiếp tứ diện $A_1 A_2 A_3 A_4$ thành mặt cầu $(O'_i, r_i)$ nội tiếp tứ diện nhỏ đỉnh $A_i$ và tỉ số hai bán kính bằng tỉ số đồng dạng $k_i = \dfrac{r_i}{r} = \dfrac{h_i}{l_i}$.

Từ đó suy ra $\dfrac{r_i}{h_i} = \dfrac{r}{l_i} \quad (1)$. Vậy ta được $T = \displaystyle\sum_{i=1}^{4} \frac{r_i}{h_i} = \sum_{i=1}^{4} \frac{r}{l_i} \quad (2)$.

Mặt khác, ta lại có $\dfrac{r}{l_i} = \dfrac{v(O A_j A_k A_l)}{V(A_1 A_2 A_3 A_4)} \quad (3)$. Vì $\displaystyle\sum_{i=1}^{4} v(O A_j A_k A_l) = V(A_1 A_2 A_3 A_4)$ nên từ $(1), (2)$ và $(3)$ ta được:
$$T = \sum_{i=1}^{4} \frac{r_i}{h_i} = 1.$$
Giá trị $T = 1$ đúng với mọi tứ diện $A_1 A_2 A_3 A_4$ ngoại tiếp hình cầu $(O, r)$ đã cho.

*Nhận xét (Nguyễn Đăng Phất):* Kết quả vẫn đúng khi các mặt phẳng cắt không nhất thiết tiếp xúc với mặt cầu mà chỉ cần song song với một mặt của tứ diện. Ngoài ra còn thu được hệ thức $\displaystyle\sum_{i=1}^{4} r_i = 2r$.

## Bài L1/304

*Trong mặt phẳng thẳng đứng có một đường trượt cấu tạo từ 2 phần: đường parabol với phương trình $y = \dfrac{5}{49}x^2$, nối tiếp là đường tròn có bán kính $R = 3{,}6\text{m}$. Một vật nhỏ nằm ở đỉnh $A$ của đường trượt và được truyền vận tốc đầu $\vec{v}_0$ theo phương ngang (hình vẽ). Tìm điều kiện của $v_0$ để vật đi hết vòng tròn của đường trượt. Bỏ qua ma sát. Lấy $g = 10\text{m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/l1-304.svg' | relative_url }}" alt="Hình Bài L1/304 — Đường trượt parabol nối đường tròn">
  <figcaption>Hình Bài L1/304</figcaption>
</figure>

**Lời giải.** Nếu không có đường trượt, vật nhỏ được ném ngang từ $A$ với vận tốc ban đầu $\vec{v}_0$ sẽ chuyển động theo đường parabol có phương trình $y_1 = \dfrac{g}{2v_0^2}x^2$. Muốn vật trượt hết phần trượt $AD$ (có PT: $y = \dfrac{5}{49}x^2$) để sau đó có thể trượt hết vòng tròn, thì vật phải luôn bám $AD$, nghĩa là, với mọi hoành độ $x$ của vật, tung độ $y$ của vật trên $AD$ phải thỏa mãn điều kiện $y \le y_1$ hay:
$$\frac{5}{49}x^2 \le \frac{g}{2v_0^2}x^2 \implies v_0 \le 7\text{m/s}.$$
Để vật trượt hết máng tròn thì vật phải tới được điểm $C$ mà không rời máng, nghĩa là tại $C$ phản lực $N \ge 0$. Áp dụng định luật II Niutơn tại $C$ ta có:
$$N + mg = \frac{mv_C^2}{R} \implies N = m\left(\frac{v_C^2}{R} - g\right).$$
Vì điểm $C$ có cùng độ cao như $A$ nên $v_C = v_A = v_0$, và $N = m\left(\dfrac{v_0^2}{R} - g\right)$. Vì $N \ge 0 \implies v_0 \ge \sqrt{gR} = 6\text{m/s}$.

Suy ra điều kiện $6 \le v_0 \le 7\text{ (m/s)}$.

*Nhận xét (Mai Anh):* Nhiều bạn THPT trên cả nước có lời giải đúng và lập luận chặt chẽ.

## Bài L2/304

*Cho mạch điện có sơ đồ như hình vẽ. Các vôn kế có điện trở rất lớn. Biết $u_{AB} = 120\sin 100\pi t \text{ (V)}$; $R = 30\,\Omega$; $r = 10\,\Omega$; $L = \dfrac{1}{10\pi}\text{H}$. Cần điều chỉnh cho điện dung của tụ điện có giá trị là bao nhiêu để:*
a) *Số chỉ của vôn kế $V_1$ đạt cực đại.*
b) *Số chỉ của vôn kế $V_2$ đạt cực trị. Đó là cực đại hay cực tiểu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/l2-304.svg' | relative_url }}" alt="Hình Bài L2/304 — Sơ đồ mạch điện RLC">
  <figcaption>Hình Bài L2/304</figcaption>
</figure>

**Lời giải.**
a) Số chỉ vôn kế $V_1$:
$$U_1 = U\sqrt{\frac{R^2 + Z_C^2}{(R + r)^2 + (Z_L - Z_C)^2}} = U\sqrt{y(Z_C)}.$$
$U_1$ đạt cực đại khi $\dfrac{dy}{dZ_C} = 0 \implies$:
$$Z_{C_1} = \frac{(2Rr + r^2 + Z_L^2) + \sqrt{(2Rr + r^2 + Z_L^2)^2 + 4R^2 Z_L^2}}{Z_L} \implies Z_{C_1} = 90\,(\Omega) \implies C_1 = \frac{10^{-3}}{9\pi}\text{ (F)} \approx 35{,}4\,\mu\text{F}.$$

b) Số chỉ vôn kế $V_2$:
$$U_2 = U\sqrt{\frac{r^2 + (Z_L - Z_C)^2}{(R + r)^2 + (Z_L - Z_C)^2}} = U\sqrt{\frac{1}{1 + \dfrac{R^2 + 2Rr}{r^2 + (Z_L - Z_C)^2}}}.$$
Ta thấy $U_2$ đạt cực tiểu khi $Z_L = Z_{C_2} = 10\,(\Omega) \implies C_2 = \dfrac{10^{-3}}{\pi} \approx 318\,\mu\text{F}$.

*Nhận xét (Mai Anh):* Các em ở Yên Bái, Bình Định, Hưng Yên, Thanh Hóa, Hòa Bình, Bạc Liêu, Bắc Giang, Vĩnh Long, Phú Thọ, Nghệ An, Quảng Bình, Bắc Ninh, Vĩnh Phúc có lập luận đầy đủ và kết quả đúng.
