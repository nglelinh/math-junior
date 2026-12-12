---
layout: thtt_article
title: "Giải bài kỳ trước — Số 534"
slug: "08-giai-bai-ky-truoc-534"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 538
month: 4
year: 2022
magazine_pages: "27–35"
pages: "27–35"
lang: vi
permalink: /thtt/538/08-giai-bai-ky-truoc-534/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-gbkt.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/534

Cho số tự nhiên $A = 2021^{xy} + y^5 + 3y^4 + 4y + 12$, với $x, y \in \mathbb{N}$. Tìm giá trị nhỏ nhất (nếu có) của tổng các chữ số của $A$.

*Lời giải.* Xét tính chẵn lẻ của $A$: với mọi $y \in \mathbb{N}$ thì $4y + 12$ chẵn và $y^5 + 3y^4 = y^4(y + 3)$ cũng chẵn, còn $2021^{xy}$ luôn lẻ. Suy ra $A$ luôn lẻ. Vì $A > 12$ nên $A$ có ít nhất hai chữ số; chữ số đầu tiên từ trái sang tối thiểu là $1$ và chữ số tận cùng (lẻ) cũng tối thiểu là $1$, nên tổng các chữ số của $A$ tối thiểu bằng $2$ (đạt được khi $A$ có dạng $101, 1001, \dots$). Thử với $x = 0, y = 2$ ta có $A = 1 + 2^5 + 3\cdot 2^4 + 4\cdot 2 + 12 = 101$. Vậy giá trị nhỏ nhất của tổng các chữ số của $A$ bằng $2$ (khi $x = 0, y = 2$).

*Ghi nhận lời giải đúng:* Lê Tuấn Hiệp (Hưng Yên), Đặng Ngọc Duy (Sóc Trăng). — *Nguyễn Việt Hải*

## Bài T2/534

Cho tam giác đều $ABC$, $M$ là trung điểm $AB$. Trên tia đối của tia $CM$ lấy $D$ sao cho $CD = CA$, và trên tia $BC$ lấy $E$ sao cho $BE$ là tia phân giác góc $\widehat{AED}$. Tính $\widehat{AED}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-08-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/534">
</figure>

*Lời giải.* Lấy $F$ đối xứng với $D$ qua $BE$; vì $EB$ phân giác $\widehat{AED}$ nên $F \in AE$. Do $M$ là trung điểm $AB$ nên $CM$ là phân giác $\widehat{ACB}$, suy ra $\widehat{MCB} = \widehat{DCE} = 30^\circ$. Vì $CF$ đối xứng $CD$ qua $CE$ nên $\widehat{DCF} = 2\widehat{ECD} = 60^\circ$ và $\widehat{ECF} = \widehat{DCE} = 30^\circ$. Suy ra $\widehat{FCA} = 180^\circ - \widehat{ACM} - \widehat{DCF} = 90^\circ$. Tam giác $CFA$ vuông cân tại $C$ (vì $CD = AC$ và $CD = CF$), nên $\widehat{AFC} = 45^\circ$. Từ đó $\widehat{FEC} = \widehat{AFC} - \widehat{ECF} = 45^\circ - 30^\circ = 15^\circ$, suy ra $\widehat{AED} = \widehat{FED} = 2\widehat{FEC} = 30^\circ$.

*Ghi nhận đáp số đúng:* 9 học sinh từ Nghệ An và Sóc Trăng. — *Vũ Đình Hòa*

## Bài T3/534

Tính tổng $S$ các số lẻ nhỏ hơn $2022$ không chia hết cho $5$ và không chia hết cho $9$.

*Lời giải.* Dãy số lẻ nhỏ hơn $2022$ là $1, 3, 5, \dots, 2021$ gồm $1011$ số, có tổng $S_1 = \dfrac{(1 + 2021)\cdot 1011}{2} = 1022121$.
- Các số lẻ chia hết cho $5$: $5, 15, \dots, 2015$ gồm $202$ số, tổng $S_2 = \dfrac{(5 + 2015)\cdot 202}{2} = 204020$.
- Các số lẻ chia hết cho $9$: $9, 27, \dots, 2007$ gồm $112$ số, tổng $S_3 = \dfrac{(9 + 2007)\cdot 112}{2} = 112896$.
- Các số lẻ chia hết cho cả $5$ và $9$ (bội lẻ của $45$): $45, 135, \dots, 1935$ gồm $22$ số, tổng $S_4 = \dfrac{(45 + 1935)\cdot 22}{2} = 21780$.

Theo nguyên lý bù trừ: $S = S_1 - S_2 - S_3 + S_4 = 1022121 - 204020 - 112896 + 21780 = 726985$.

*Ghi nhận lời giải tốt:* 12 học sinh từ Nghệ An và Điện Biên. — *Nguyễn Anh Dũng*

## Bài T4/534

Cho $\triangle ABC$ nội tiếp $(O)$. Gọi $D$ là điểm chính giữa cung $BC$ không chứa $A$, $E$ là điểm chính giữa cung $AC$ không chứa $B$. $ED$ cắt $AC, BC$ tại $F, G$. Đường thẳng qua $F$ vuông góc $AD$ cắt đường thẳng qua $G$ vuông góc $BE$ tại $H$. Gọi $O', O''$ là tâm đường tròn ngoại tiếp $\triangle AFE$ và $\triangle BGD$. Chứng minh $HO \parallel O'O''$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/534">
</figure>

*Lời giải.* Gọi $I = AD \cap BE$. Ta có $\widehat{BID} = \dfrac{1}{2}(\text{sđ}\widehat{BD} + \text{sđ}\widehat{AE}) = \dfrac{1}{2}(\text{sđ}\widehat{BD} + \text{sđ}\widehat{CE}) = \widehat{BGD}$, nên tứ giác $BIGD$ nội tiếp $(O'')$. Tương tự $AIFE$ nội tiếp $(O')$. Gọi $P$ là giao điểm thứ hai của $(O')$ và $(O'')$.

Ta có $\widehat{GPF} = 360^\circ - \widehat{IPF} - \widehat{IPG} = \dfrac{\widehat{A}}{2} + \dfrac{\widehat{B}}{2}\ (1)$, và do $GH \perp BE,\ FH \perp AD$ nên $\widehat{GHF} = \widehat{BID} = \dfrac{\widehat{A}}{2} + \dfrac{\widehat{B}}{2}\ (2)$. Từ $(1)$ và $(2)$ suy ra $GPHF$ nội tiếp. Mặt khác $\widehat{APB} = \widehat{API} + \widehat{BPI} = \widehat{AEB} + \widehat{ADB} = 2\widehat{ACB} = \widehat{AOB}$, nên $APOB$ nội tiếp. Từ đó:
$$\widehat{IPH} = \widehat{IPF} - \widehat{FPH} = 180^\circ - \frac{\widehat{A}}{2} - \widehat{HGF} = 180^\circ - \frac{\widehat{A}}{2} - (90^\circ - \widehat{DEB}) = 90^\circ \Rightarrow IP \perp PH \quad (3).$$
Tương tự: $\widehat{IPO} = \widehat{APO} - \widehat{API} = 180^\circ - \widehat{ABO} - \widehat{AEI} = 180^\circ - \dfrac{180^\circ - \widehat{AOB}}{2} - \widehat{AEB} = 90^\circ\ (4)$.

Từ $(3), (4)$ suy ra $O, P, H$ thẳng hàng và $HO \perp IP\ (5)$. Vì $O'O'' \perp IP\ (6)$, ta kết luận $O'O'' \parallel HO$.

*Ghi nhận lời giải đúng:* Nguyễn Anh Thư (Sóc Trăng). — *Nguyễn Thanh Hồng*

## Bài T5/534

Cho $a, b, c > 0$ thỏa $a^2 + b^2 + c^2 = 12$. Tìm giá trị nhỏ nhất của $P = \dfrac{1}{4 - a} + \dfrac{1}{4 - b} + \dfrac{1}{4 - c}$.

*Lời giải.* Trước hết, với mọi $0 < x < 4$, ta có $4 - x > 0$ nên:
$$\frac{1}{4 - x} \ge \frac{x^2 + 4}{16} \Leftrightarrow 16 \ge (4 - x)(x^2 + 4) \Leftrightarrow x(x - 2)^2 \ge 0 \quad (\text{đúng}).$$
Do $a, b, c > 0$ và $a^2 + b^2 + c^2 = 12$ nên $a, b, c \in (0; 2\sqrt{3}) \subset (0; 4)$. Áp dụng bất đẳng thức trên cho $a, b, c$ rồi cộng vế theo vế:
$$P \ge \frac{a^2 + 4}{16} + \frac{b^2 + 4}{16} + \frac{c^2 + 4}{16} = \frac{a^2 + b^2 + c^2 + 12}{16} = \frac{3}{2}.$$
Vậy $\min P = \dfrac{3}{2}$ đạt được khi $a = b = c = 2$.

*Ghi nhận lời giải tốt:* 8 học sinh từ Hà Nội, Nghệ An, Hà Tĩnh, Vĩnh Long, Sóc Trăng. — *Phạm Thị Bạch Ngọc*

## Bài T6/534

Giải phương trình $\sqrt{1 - 2x} + \sqrt{x^2 - 3x + 1} + \sqrt{7x^2 - 5x + 1} = x^2 - 5x + 3$.

*Lời giải.* Điều kiện $x \le \dfrac{3 - \sqrt{5}}{2}$. Theo bất đẳng thức Bunyakovsky:
$$\sqrt{x^2 - 3x + 1} + \sqrt{7x^2 - 5x + 1} \le \sqrt{2(8x^2 - 8x + 2)} = 2|2x - 1| = 2(1 - 2x).$$
Theo bất đẳng thức Cauchy: $\sqrt{1 - 2x} \le \dfrac{1 + 1 - 2x}{2} = 1 - x$. Cộng lại được vế trái $\le 1 - x + 2(1 - 2x) = -5x + 3$. Do đó $x^2 - 5x + 3 \le -5x + 3 \Leftrightarrow x^2 \le 0 \Leftrightarrow x = 0$. Thử lại thấy $x = 0$ là nghiệm duy nhất.

*Ghi nhận lời giải tốt:* 13 học sinh từ Hưng Yên, Hà Nội, Điện Biên, Hà Tĩnh, Thừa Thiên Huế, Sóc Trăng. — *Trần Hữu Nam*

## Bài T7/534

Cho $a_k, b_k > 0\ (k = \overline{1, n},\ n \ge 2)$. Chứng minh rằng:
$$\frac{1}{\dfrac{1}{\sum_{k=1}^{n} a_k} + \dfrac{1}{\sum_{k=1}^{n} b_k}} \ge \sum_{k=1}^{n} \frac{1}{\dfrac{1}{a_k} + \dfrac{1}{b_k}}.$$

*Lời giải.* Chứng minh bằng quy nạp theo $n$. Với $n = 2$, xét hiệu:
$$\frac{(a_1 + a_2)(b_1 + b_2)}{a_1 + a_2 + b_1 + b_2} - \left(\frac{a_1 b_1}{a_1 + b_1} + \frac{a_2 b_2}{a_2 + b_2}\right) = \frac{F}{a_1 + a_2 + b_1 + b_2},$$
trong đó rút gọn được $F = \dfrac{(a_2 b_1 - a_1 b_2)^2}{(a_2 + b_2)(a_1 + b_1)} \ge 0$ (đẳng thức khi $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2}$).

Giả sử bất đẳng thức đúng với $n = k \ge 2$. Khi $n = k + 1$, áp dụng trường hợp $n = 2$ cho hai cặp $\left(\sum_{i=1}^k a_i,\ \sum_{i=1}^k b_i\right)$ và $(a_{k+1}, b_{k+1})$, rồi áp dụng giả thiết quy nạp:
$$\frac{1}{\dfrac{1}{\sum_{i=1}^{k+1} a_i} + \dfrac{1}{\sum_{i=1}^{k+1} b_i}} \ge \frac{1}{\dfrac{1}{\sum_{i=1}^{k} a_i} + \dfrac{1}{\sum_{i=1}^{k} b_i}} + \frac{1}{\dfrac{1}{a_{k+1}} + \dfrac{1}{b_{k+1}}} \ge \sum_{i=1}^{k+1} \frac{1}{\dfrac{1}{a_i} + \dfrac{1}{b_i}}.$$
Đẳng thức xảy ra khi và chỉ khi $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n}$.

*Ghi nhận lời giải đúng:* 12 học sinh từ Hà Nội, Hưng Yên, Thừa Thiên Huế, Lâm Đồng, TP. Hồ Chí Minh, Bình Định, Bà Rịa – Vũng Tàu, Sóc Trăng. — *Nguyễn Minh Đức*

## Bài T8/534

Cho $\triangle ABC$ với trọng tâm $G$. Các đường thẳng $AG, BG, CG$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại $A_1, B_1, C_1$. Chứng minh:
a) $AB_1 \cdot AC_1 \cdot BC_1 \cdot BA_1 \cdot CA_1 \cdot CB_1 \le 4R^4 r^2$;
b) $BA_1 \cdot CA_1 + CB_1 \cdot AB_1 + AC_1 \cdot BC_1 \le 2R(2R - r)$,
với $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp $\triangle ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-08-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/534">
</figure>

*Lời giải.*

a) Áp dụng định lý sin cho $\triangle BAA_1$ và $\triangle CAA_1$:
$$BA_1 \cdot CA_1 = 4R^2 \sin\widehat{BAA_1}\sin\widehat{CAA_1} = 2R^2\left[\cos(\widehat{BAA_1} - \widehat{CAA_1}) - \cos A\right] \le 2R^2(1 - \cos A).$$
Tương tự $CB_1 \cdot AB_1 \le 2R^2(1 - \cos B)$ và $AC_1 \cdot BC_1 \le 2R^2(1 - \cos C)$. Nhân ba bất đẳng thức:
$$AB_1 \cdot AC_1 \cdot BC_1 \cdot BA_1 \cdot CA_1 \cdot CB_1 \le 8R^6(1 - \cos A)(1 - \cos B)(1 - \cos C) = 64R^6 \sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}.$$
Mặt khác $r = \dfrac{bc\sin A}{a + b + c} = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \Rightarrow \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \dfrac{r}{4R}$. Suy ra $AB_1 \cdot AC_1 \cdot BC_1 \cdot BA_1 \cdot CA_1 \cdot CB_1 \le 4R^4 r^2$. Đẳng thức xảy ra khi $\triangle ABC$ đều.

b) Dùng hệ thức $\cos A + \cos B + \cos C = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = 1 + \dfrac{r}{R}$, cộng ba bất đẳng thức ở câu a:
$$BA_1 \cdot CA_1 + CB_1 \cdot AB_1 + AC_1 \cdot BC_1 \le 2R^2(3 - \cos A - \cos B - \cos C) = 2R^2\left(2 - \frac{r}{R}\right) = 2R(2R - r).$$
Đẳng thức xảy ra khi $\triangle ABC$ đều.

*Ghi nhận lời giải đúng:* 4 học sinh từ Hà Nội, Hưng Yên, Thừa Thiên Huế. — *Hồ Quang Vinh*

## Bài T9/534

Cho $a, b, c$ là ba cạnh một tam giác có nửa chu vi $p$. Chứng minh rằng:
$$\frac{\sqrt{bc}}{p - a} + \frac{\sqrt{ca}}{p - b} + \frac{\sqrt{ab}}{p - c} \ge 6 \quad (1).$$

*Lời giải.* Theo bất đẳng thức Cauchy:
$$0 < \sqrt{(p - a)(p - b)} \le \frac{(p - a) + (p - b)}{2} = \frac{c}{2},$$
và hai bất đẳng thức tương tự với $\dfrac{a}{2}, \dfrac{b}{2}$. Nhân vế theo vế thu được bất đẳng thức Padoa: $abc \ge 8(p - a)(p - b)(p - c)\ (2)$. Kết hợp $(2)$ với Cauchy ba số:
$$\frac{\sqrt{bc}}{p - a} + \frac{\sqrt{ca}}{p - b} + \frac{\sqrt{ab}}{p - c} \ge 3\sqrt[3]{\frac{abc}{(p - a)(p - b)(p - c)}} \ge 3\sqrt[3]{8} = 6.$$
Dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Ghi nhận lời giải đúng:* 25 học sinh từ Bắc Ninh, Bình Định, Hà Nội, Hà Tĩnh, Hưng Yên, Lâm Đồng, Nghệ An, Quảng Trị, Sóc Trăng, Thừa Thiên Huế. — *Tạ Duy Phượng*

## Bài T10/534

Tìm tất cả các số nguyên không âm $a, b, c$ sao cho $a^2 + 1,\ b^2 + 2$ là các số nguyên tố, $c$ không chia hết cho $5$, và $(a^2 + 1)(b^2 + 2) = c^2 + 9$.

*Lời giải (Nguyễn Văn Khiêm, THPT chuyên Hưng Yên).*
- Nếu $b = 0$: $(a^2 + 1)\cdot 2 = c^2 + 9\ (1)$. Vì $5 \nmid c$ nên $c^2 \equiv \pm 1 \pmod 5 \Rightarrow c^2 + 9 \equiv 0 \text{ hoặc } 3 \pmod 5\ (2)$. Trong khi đó $2(a^2 + 1) \equiv 0, 2 \text{ hoặc } 4 \pmod 5$. Kết hợp $(1)$ và $(2)$ suy ra $a^2 + 1 \equiv 0 \pmod 5$; vì $a^2 + 1$ nguyên tố nên $a^2 + 1 = 5 \Rightarrow a = 2 \Rightarrow c = 1$. Thu được $(a, b, c) = (2, 0, 1)$.
- Nếu $b > 0$: $b^2 + 2$ là số nguyên tố (nên $b$ lẻ, $b^2 + 2 \equiv 3 \pmod 4$) và $b^2 + 2 \mid c^2 + 3^2$. Theo bổ đề về ước nguyên tố dạng $4k + 3$ của tổng hai bình phương, $b^2 + 2 \mid 3$ và $b^2 + 2 \mid c$, suy ra $b^2 + 2 = 3$ và $3 \mid c$. Khi đó $3(a^2 + 1) = c^2 + 9 \vdots 9 \Rightarrow a^2 + 1 \equiv 0 \pmod 3$, vô lý vì $a^2 + 1$ nguyên tố kéo theo $a^2 = 2$.

Kết luận duy nhất $(a, b, c) = (2, 0, 1)$.

*Ghi nhận lời giải tốt:* 4 học sinh từ Thừa Thiên Huế, Hưng Yên, Hà Nội, Sóc Trăng. — *Đặng Hùng Thắng*

## Bài T11/534

Cho số nguyên dương chẵn $n$ và số nguyên tố $p > n^n$. Chứng minh $Q(x) = (x - 1)(x - 2)\cdots(x - n) + p$ bất khả quy trên $\mathbb{Z}[x]$.

*Lời giải.* Giả sử $Q(x) = f(x)g(x)$ với $f, g \in \mathbb{Z}[x]$ có bậc $\ge 1$. Do $n$ chẵn nên $Q(x) > 0$ khi $x < 0$ hoặc $x > n$; còn với $x \in [0, n]$, do $p > n^n$ nên $(x - 1)\cdots(x - n) + p \ge -n^n + p > 0$. Vậy $Q(x) > 0\ (\forall x \in \mathbb{R})$, không mất tổng quát coi $f(x), g(x) > 0\ (\forall x \in \mathbb{R})$.

Với mọi $k \in \{1, 2, \dots, n\}$ ta có $f(k)g(k) = p$, nên $\{f(k), g(k)\} = \{1, p\}$ và $f(k) + g(k) = p + 1$. Khi đó đa thức $P(x) = f(x) + g(x) - p - 1$ có $0 < \deg P \le n - 1$ nhưng có ít nhất $n$ nghiệm phân biệt $1, 2, \dots, n$, mâu thuẫn. Vậy $Q(x)$ bất khả quy.

*Ghi nhận lời giải đúng:* 4 học sinh từ Hưng Yên, Hà Tĩnh, Lâm Đồng, Bình Định. — *Nguyễn Văn Mậu*

## Bài T12/534

Cho tam giác không vuông $ABC$ nội tiếp $(O)$, các đường cao $AD, BE, CF$. Gọi $A_b, A_c$ đối xứng với $B, C$ qua $F, E$; $A_a = EF \cap A_b A_c$. Xác định tương tự $B_b, C_c$. Chứng minh $AA_a, BB_b, CC_c$ đồng quy tại một điểm thuộc $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/534">
</figure>

*Lời giải.* Gọi $X = BC \cap EF,\ Y = CA \cap FD,\ Z = AB \cap DE$. Do $AD, BE, CF$ đồng quy tại $H$, theo định lý Desargues thì $X, Y, Z$ thẳng hàng. Theo định lý điểm Miquel, bốn đường tròn $(O), (AYZ), (BZX), (CXY)$ đồng quy tại một điểm $S$.

Vì $B, A_b$ đối xứng qua $CF$ và $BC \perp HA,\ BA \perp HC$ nên $(A_b A, A_b C) \equiv (A_b B, A_b C) \equiv (BC, BA_b) \equiv (BC, BA) \equiv (HA, HC) \pmod\pi$, suy ra $A_b \in (HAC)\ (1)$. Tương tự $A_c \in (HAB)\ (2)$.

Xét phép nghịch đảo tâm $A$, phương tích $k = \overline{AB}\cdot\overline{AF} = \overline{AC}\cdot\overline{AE} = \overline{AH}\cdot\overline{AD}$, kí hiệu $N_A^k$. Phép nghịch đảo này biến $H, B, C \mapsto D, F, E$ và biến $(HAC), (HAB)$ thành $DE, DF\ (3)$. Từ $(1), (3)$ có $N_A^k(A_b) = Z$; tương tự $N_A^k(A_c) = Y$. Do đó:
$$N_A^k(\{A_a, \infty\}) = N_A^k(EF \cap A_b A_c) = (ACB) \cap (AZY) = \{S, A\} \Rightarrow N_A^k(A_a) = S.$$
Suy ra $S, A, A_a$ thẳng hàng. Tương tự $S, B, B_b$ và $S, C, C_c$ thẳng hàng. Vậy $AA_a, BB_b, CC_c$ đồng quy tại $S \in (O)$.

*Ghi nhận lời giải đúng:* Trần Minh Hoàng (Hà Tĩnh) và 3 bạn từ Hưng Yên, Lâm Đồng, Sóc Trăng. — *Nguyễn Minh Hà*

## Bài L1/534

Ba con lắc đơn cùng chiều dài, cùng khối lượng treo trong điện trường đều thẳng đứng. Con lắc 1 và 2 tích điện $q_1, q_2$, con lắc 3 không tích điện, biết $|qE| < mg$. Chu kì dao động nhỏ thỏa $T_1 = \dfrac{T_3}{3},\ T_2 = \dfrac{5T_3}{3}$. Tính tỉ số $\dfrac{q_1}{q_2}$.

*Lời giải.* Vì $T_1 < T_3$ nên gia tốc hiệu dụng tăng ($g_1 = g + \dfrac{|q_1|E}{m}$), còn $T_2 > T_3$ nên gia tốc giảm ($g_2 = g - \dfrac{|q_2|E}{m}$); do đó $q_1, q_2$ trái dấu. Từ công thức $T = 2\pi\sqrt{\dfrac{l}{g'}}$:
$$\begin{cases} 3 = \dfrac{T_3}{T_1} = \sqrt{1 + \dfrac{|q_1|E}{mg}} \Rightarrow \dfrac{|q_1|E}{mg} = 8 \\[8pt] 0{,}6 = \dfrac{T_3}{T_2} = \sqrt{1 - \dfrac{|q_2|E}{mg}} \Rightarrow \dfrac{|q_2|E}{mg} = 0{,}64 \end{cases} \Rightarrow \frac{|q_1|}{|q_2|} = 12{,}5 \Rightarrow \frac{q_1}{q_2} = -12{,}5.$$

*Ghi nhận lời giải đúng duy nhất:* Phạm Ngọc Long (Thừa Thiên Huế). — *Đinh Thị Thái Quỳnh*

## Bài L2/534

Đoạn mạch xoay chiều $AMNB$ gồm: $AM$ chỉ có điện trở thuần $R = 120\sqrt{3}\ \Omega$, $MN$ chỉ có cuộn cảm độ tự cảm $L$ và điện trở $r = 30\sqrt{3}\ \Omega$, $NB$ chỉ có tụ điện $C$. Biết $u_{AB} = U_0 \cos 100\pi t\text{ (V)}$, $U_{AN} = 300\text{ V}$, $U_{MB} = 60\sqrt{3}\text{ V}$, và $u_{AN}$ lệch pha $\dfrac{\pi}{2}$ so với $u_{MB}$. Xác định $U_0, L, C$ và viết biểu thức dòng điện.

*Lời giải.* Ta có hệ:
$$\begin{cases} \dfrac{\sqrt{(R + r)^2 + Z_L^2}}{\sqrt{r^2 + (Z_L - Z_C)^2}} = \dfrac{U_{AN}}{U_{MB}} = \dfrac{300}{60\sqrt{3}} \\[10pt] \dfrac{Z_L}{R + r}\cdot\dfrac{Z_L - Z_C}{r} = -1 \end{cases} \Rightarrow \begin{cases} Z_L = 150\ \Omega \\ Z_C = 240\ \Omega. \end{cases}$$
Suy ra $I = \dfrac{U_{AN}}{Z_{AN}} = 1\text{ A}$, $L = \dfrac{1{,}5}{\pi}\text{ (H)}$, $C = \dfrac{10^{-3}}{24\pi}\text{ (F)}$, và
$$U_0 = I Z_{AB}\sqrt{2} = \sqrt{2}\sqrt{(150\sqrt{3})^2 + 90^2} = 60\sqrt{42}\text{ (V)}.$$
Độ lệch pha: $\tan\varphi_{AB} = \dfrac{Z_L - Z_C}{R + r} = -\dfrac{\sqrt{3}}{5} \Rightarrow \varphi_{AB} \approx -0{,}106\pi$, nên $\varphi_i = \varphi_u - \varphi_{AB} = 0{,}106\pi$. Biểu thức dòng điện:
$$i = \sqrt{2}\cos(100\pi t + 0{,}106\pi)\text{ (A)}.$$
*(Bản in ghi nhầm $\varphi_{AB} \approx -1{,}06\pi$ và $\sin$ thay vì $\cos$ ở dòng cuối.)* — *Nguyễn Xuân Quang*
