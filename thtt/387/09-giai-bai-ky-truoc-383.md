---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 383)"
slug: "09-giai-bai-ky-truoc-383"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 387
month: "09"
year: 2009
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/387/09-giai-bai-ky-truoc-383/
---

### ★ Bài T1/383

*Cho $a, b, c$ là các số nguyên sao cho*

$$A = \frac{a^2 + b^2 + c^2 - ab - bc - ca}{2}$$

*là số chính phương. Chứng minh rằng $a = b = c$.*

**Lời giải.** Biến đổi điều kiện đề bài như sau:

$$4A = a^2 + b^2 - 2ab + b^2 + c^2 - 2bc + a^2 + c^2 - 2ac \iff 4A = (a - b)^2 + (b - c)^2 + (a - c)^2. \qquad (1)$$

Do vai trò $a, b, c$ như nhau, không giảm tính tổng quát giả sử $a \ge b \ge c$. Đặt $a - b = x \ge 0$; $b - c = y \ge 0$ thì $a - c = x + y$.

$$(1) \iff 4A = x^2 + y^2 + (x + y)^2 \iff 2A = x^2 + y^2 + xy. \qquad (2)$$

Nếu hai số $x, y$ đều lẻ hoặc khác tính chẵn lẻ thì vế phải của $(2)$ là số lẻ, trong khi vế trái là số chẵn, vì vậy để có $(2)$ thì cả hai số $x, y$ đều là số chẵn. Xét hai trường hợp sau:

1) Nếu $A = 0$ thì do $x \ge 0, y \ge 0$ nên từ $(2)$ suy ra $x = y = 0$, lúc đó $a = b = c$.
2) Nếu $A = k^2$ với $k > 0$ thì ít nhất một trong hai số $x, y$ phải lớn hơn $0$. Đặt $x = 2x_1, y = 2y_1$ thì vế phải của $(2)$ chia hết cho $4$ nên $A = k^2$ phải chẵn, suy ra $k = 2k_1$ với $k_1 > 0$. Từ $(2)$ ta có

$$2^3 k_1^2 = 2^2 x_1^2 + 2^2 y_1^2 + 2^2 x_1 y_1 \iff 2k_1^2 = x_1^2 + y_1^2 + x_1 y_1. \qquad (3)$$

Với $A = k^2 = n$, lập luận như trên $n$ lần ($n \ge 1$) dẫn đến $2^{2n+1} k_n^2 = 2^{2n} x_n^2 + 2^{2n} y_n^2 + 2^{2n} x_n y_n$, trong đó $k_n$ là số nguyên dương nhưng đẳng thức trên không thể xảy ra, vì lúc đó $2n = 2k^2 = 2 \cdot 2^n k_n^2 \Rightarrow n = 2^n k_n^2$ (vô lí).

Vậy số $A = \dfrac{a^2 + b^2 + c^2 - ab - bc - ca}{2}$ chỉ có thể là số chính phương khi $a = b = c$, lúc đó $A = 0$. $\square$

*Nhận xét (Việt Hải):* Các bạn giải bài này đều lập luận không chặt chẽ.

---

### ★ Bài T2/383

*Cho tam giác $ABC$ có góc $\widehat{BAC} = 75^\circ$. Kẻ đường cao $AH$, biết $AH = \dfrac{BC}{2}$. Chứng minh rằng tam giác $ABC$ là tam giác cân.*

**Lời giải.** Dễ thấy tam giác $ABC$ không cân tại $A$ và góc $B$ nhọn nên có thể giả sử $AB < AC$. Vẽ các tam giác $ABE$ và $CBD$ vuông cân tại $B$ ($E$ nằm khác phía $C$ so với $AB$ và $D$ nằm cùng phía $A$ so với $BC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-t2.svg' | relative_url }}" alt="Hình minh họa Bài T2/383">
  <figcaption>Hình minh họa Bài T2/383</figcaption>
</figure>

Khi đó $\triangle EBD = \triangle ABC$ (c.g.c) $\Rightarrow \widehat{DEB} = 75^\circ$ và do đó $\widehat{AED} = 30^\circ$. Kéo dài $CA$ cắt $DE$ tại $K$, dễ thấy $\widehat{EAK} = 60^\circ \Rightarrow \widehat{AKE} = 90^\circ$. Hạ $AF \perp BD$, có $BF = AH = \dfrac{BC}{2} = \dfrac{BD}{2} \Rightarrow BF = FD \Rightarrow AB = AD$.

Không ảnh hưởng đến kết quả của bài toán, đặt $AB = AD = BE = 1$. Dễ thấy $AE = \sqrt{2}$, $AK = \dfrac{1}{2}AE = \dfrac{\sqrt{2}}{2}$,

$$KD = \sqrt{AD^2 - AK^2} = \sqrt{1 - \frac{1}{2}} = \frac{\sqrt{2}}{2} = AK,$$

nên tam giác $AKD$ vuông cân tại $K$. Do đó $\widehat{DAK} = 45^\circ$ và $\widehat{DAB} = 45^\circ + 60^\circ + 45^\circ = 150^\circ \Rightarrow \widehat{ABD} = 15^\circ$. Từ đó suy ra $\widehat{ABC} = 75^\circ$. Vậy tam giác $ABC$ cân tại $C$ (đpcm). *(Lưu ý: Nếu $AB > AC$ thì $\triangle ABC$ cân tại $B$.)* $\square$

*Nhận xét (Nguyễn Xuân Bình):* 1) Số các bạn tham giải không nhiều. Hầu hết các lời giải đều nhầm lẫn giả thiết $\widehat{ABC} = 75^\circ$. 2) Bằng cách dựng hình vuông $BCEG$ (cùng phía với $\triangle ABC$ đối với $BC$) ta thấy bài toán đã cho có liên quan đến bài toán quen thuộc: "Trong hình vuông $BCEG$ lấy điểm $A$ sao cho $\widehat{AGB} = \widehat{ABG} = 15^\circ$. Chứng minh rằng $\triangle AEC$ là tam giác đều" (từ đó suy ra $\widehat{BAC} = 75^\circ$).

---

### ★ Bài T3/383

*Cho hai số nguyên dương $x, y$ với $x > 1$ và thỏa mãn điều kiện $2x^2 - 1 = y^{15}$. Chứng minh rằng $x$ chia hết cho $15$.*

**Lời giải.**

1) Trước tiên, ta chứng minh $x \;\vdots\; 3$. Đặt $y^5 = a$, $a \in \mathbb{N}^*$, ta có

$$2x^2 - 1 = y^{15} \iff 2x^2 = a^3 + 1 \iff 2x^2 = (a + 1)(a^2 - a + 1). \qquad (1)$$

Gọi $d = \text{ƯCLN}(a + 1; a^2 - a + 1)$, ta có $a + 1 \;\vdots\; d$, $a^2 - a + 1 \;\vdots\; d$. Suy ra

$$(a^2 - a + 1) - (a + 1)(a - 2) = 3 \;\vdots\; d \Rightarrow d = 1 \text{ hoặc } d = 3.$$

- Nếu $d = 1$ thì từ $(1)$ ta có hoặc $\begin{cases} a + 1 = 2 \\ a^2 - a + 1 = x^2 \end{cases}$ hoặc $\begin{cases} a + 1 = x^2 \\ a^2 - a + 1 = 2 \end{cases}$ (loại vì $a \notin \mathbb{N}^*$ hay cho $a = 1 \Rightarrow x = 1$, loại vì $x > 1$).
- Nếu $d = 3$ thì từ $(1)$ ta có $2x^2 \;\vdots\; 9$. Vì $\text{ƯCLN}(2, 9) = 1$ nên $x^2 \;\vdots\; 9 \Rightarrow x \;\vdots\; 3$. $(*)$

2) Bây giờ ta chứng minh $x \;\vdots\; 5$. Đặt $y^3 = b$, $b \in \mathbb{N}^*$, ta có

$$2x^2 - 1 = b^5 \iff 2x^2 = b^5 + 1 \iff 2x^2 = (b + 1)(b^4 - b^3 + b^2 - b + 1). \qquad (2)$$

Gọi $k = \text{ƯCLN}(b + 1; b^4 - b^3 + b^2 - b + 1)$, ta có

$$(b^4 - b^3 + b^2 - b + 1) - (b + 1)(b^3 - 2b^2 + 3b - 4) = 5 \;\vdots\; k \Rightarrow k = 1 \text{ hoặc } k = 5.$$

- Nếu $k = 1$ thì từ $(2)$ tương tự suy ra $b = 1, x = 1$ (loại vì $x > 1$).
- Nếu $k = 5$ thì từ $(2)$ ta có $2x^2 \;\vdots\; 25$. Vì $\text{ƯCLN}(2, 25) = 1$ nên $x^2 \;\vdots\; 25 \Rightarrow x \;\vdots\; 5$. $(**)$

Từ $(*)$ và $(**)$ suy ra $x \;\vdots\; 15$. $\square$

*Nhận xét (Trần Hữu Nam):* Các bạn có lời giải tốt: Lý Phụng Hoàng (Hà Nội), Trần Đại Dương, Nguyễn Văn Thắng (Nghệ An).

---

### ★ Bài T4/383

*Cho hình bình hành $ABCD$. Trên nửa mặt phẳng bờ $CD$ không chứa điểm $B$ vẽ tia $Dx$ vuông góc với $DC$ tại $D$. Trên tia $Dx$ lấy điểm $E$ sao cho $DE = DC$. Vẽ tam giác $BEF$ vuông cân tại $F$ sao cho $F, D$ nằm cùng một nửa mặt phẳng bờ $BC$. Kẻ $EH$ vuông góc với $BC$ tại $H$. Chứng minh ba điểm $F, D$ và $H$ thẳng hàng.*

**Lời giải.** Đối với bài toán này ta cần xét các trường hợp sau:

- **Trường hợp 1.** $\widehat{BAD} = 45^\circ$. Lúc đó $H \equiv C$. Vì $\widehat{BCD} = \widehat{BCF} = \widehat{BHF} = 45^\circ$ nên ba điểm $F, D$ và $H$ thẳng hàng.
- **Trường hợp 2.** Góc $\widehat{BAD}$ nhọn, khác $45^\circ$ (Hình 1). Do tam giác $CDE$ vuông cân tại $D$, nên $\widehat{C_1} = \widehat{E_1} = 45^\circ$. Tứ giác $CDEH$ nội tiếp, nên $\widehat{H_1} = \widehat{CHD} = \widehat{E_1} = 45^\circ$ (cùng chắn cung $CD$). $(1)$ Mặt khác, tứ giác $BFEH$ nội tiếp, suy ra $\widehat{E_2} = \widehat{BHF} = 45^\circ$ (cùng chắn cung $BF$). $(2)$ Từ $(1)$ và $(2)$ suy ra $\widehat{H_1} = \widehat{BHF} = 45^\circ$, do đó hai tia $HD$ và $HF$ trùng nhau, nghĩa là ba điểm $F, D, H$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-t4-1.svg' | relative_url }}" alt="Hình 1 — Bài T4/383 trường hợp góc BAD nhọn khác 45 độ">
  <figcaption>Hình 1 (Bài T4/383)</figcaption>
</figure>

- **Trường hợp 3.** $\widehat{BAD} = 90^\circ$. Chứng minh tương tự trường hợp 2.
- **Trường hợp 4.** $\widehat{BAD} = 135^\circ$ (Hình 2). Trong trường hợp này $B, C, E$ thẳng hàng và $H \equiv E$. Suy ra $\widehat{CHD} = \widehat{CHF} = 45^\circ$, dẫn đến ba điểm $F, D, H$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-t4-2.svg' | relative_url }}" alt="Hình 2 — Bài T4/383 trường hợp góc BAD = 135 độ">
  <figcaption>Hình 2 (Bài T4/383)</figcaption>
</figure>

- **Trường hợp 5.** Góc $\widehat{BAD}$ tù, khác $135^\circ$ (Hình 3). Vì tứ giác $CDHE$ nội tiếp nên $\widehat{H_1} = \widehat{CED} = 45^\circ$. $(3)$ Tứ giác $BFHE$ nội tiếp nên $\widehat{BEF} = \widehat{BHF} = 45^\circ$. $(4)$ Từ $(3)$ và $(4)$ suy ra $\widehat{H_1} = \widehat{BHF} = 45^\circ$. Do đó ba điểm $F, D, H$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-t4-3.svg' | relative_url }}" alt="Hình 3 — Bài T4/383 trường hợp góc BAD tù khác 135 độ">
  <figcaption>Hình 3 (Bài T4/383)</figcaption>
</figure>

*Kết luận.* Trong mọi trường hợp ta luôn có ba điểm $F, D, H$ thẳng hàng. $\square$

*Nhận xét (Quang Phúc):* Một số bạn nhận xét đúng: Đề bài thừa giả thiết $ABCD$ là hình bình hành. Đa số các bạn không xét đầy đủ các trường hợp. Các bạn giải tương đối tốt: Nguyễn Thế Bảo (Vĩnh Phúc), Phan Thanh Tùng (Nghệ An), Cao Xuân Thắng (Bình Định), Vũ Ngọc Cương (Khánh Hòa).

---

### ★ Bài T5/383

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác vuông có cạnh huyền là $a$. Chứng minh rằng phương trình $-ax^2 + bx + c = 0$ có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn điều kiện $-\sqrt{2} < x_1 < x_2 < \sqrt{2}$.*

**Lời giải.** Từ điều kiện đã cho ta thấy $a, b, c$ là các số dương, $a > c$ và $a^2 = b^2 + c^2$ (Định lí Pythagore). Do đó $-ac < 0$. Vì vậy phương trình $-ax^2 + bx + c = 0$ có hai nghiệm phân biệt $x_1, x_2$ trái dấu. Giả sử $x_1 < 0 < x_2$. $(1)$

- **Cách 1.** Theo định lí Viète ta có $x_1 + x_2 = \dfrac{b}{a}$; $x_1 x_2 = -\dfrac{c}{a}$ nên

$$x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = \frac{b^2 + 2ac}{a^2} < \frac{b^2 + a^2 + c^2}{a^2} = 2.$$

Suy ra $x_1^2 < 2$ và $x_2^2 < 2$. $(2)$ Từ $(1)$ và $(2)$ dẫn đến $-\sqrt{2} < x_1 < x_2 < \sqrt{2}$ (đpcm).

- **Cách 2.** Giả sử $x_0 \in \{x_1, x_2\}$ thì $-ax_0^2 + bx_0 + c = 0 \iff ax_0^2 = bx_0 + c$. Bình phương hai vế và áp dụng BĐT Bunyakovsky ta được

$$a^2 x_0^4 = (bx_0 + c)^2 \le (b^2 + c^2)(x_0^2 + 1) = a^2(x_0^2 + 1),$$

suy ra $x_0^4 \le x_0^2 + 1 \Rightarrow x_0^4 < x_0^2 + 2 \iff (x_0^2 - 2)(x_0^2 + 1) < 0 \iff x_0^2 - 2 < 0 \iff -\sqrt{2} < x_0 < \sqrt{2}$. $(3)$

Từ $(1)$ và $(3)$ ta có $-\sqrt{2} < x_1 < x_2 < \sqrt{2}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bạn Nguyễn Thế Bảo (9A1, THCS Yên Lạc, Vĩnh Phúc) đã nêu và chứng minh được bài toán tổng quát: với $m, n, p > 0$, phương trình $-ax^2 + bx + c = 0$ (hoặc dạng tổng quát tương ứng) cho $-\dfrac{1}{mn}\sqrt{n^4 + m^2p^2} < x_1 < x_2 < \dfrac{1}{mn}\sqrt{n^4 + m^2p^2}$. Một số bạn giải tốt khác đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Nghệ An, Quảng Ngãi, Quảng Trị.

---

### ★ Bài T6/383

*Trong đa giác lồi $2009$ đỉnh người ta cắt theo tất cả các đường chéo của đa giác chia đa giác thành các phần, mỗi phần là một đa giác lồi nhỏ. Hỏi rằng trong những đa giác con thu được bằng cách này, số đỉnh của đa giác có nhiều cạnh nhất là bao nhiêu?*

**Lời giải.** *(Theo đa số các bạn).* Xét bài toán với đa giác lồi ban đầu là $P$ có $n$ đỉnh ($n$ lẻ, $n \ge 5$) và các đa giác tạo thành sau khi thực hiện phép cắt đa giác là $A(P)$. Nhận xét rằng, mỗi đường thẳng chứa cạnh của $A(P)$ đi qua hai đỉnh của $P$ và qua mỗi đỉnh của $P$ có không quá hai đường thẳng chứa cạnh của $A(P)$. Do đó, số cạnh của $A(P)$ không thể nhiều hơn số cạnh của $P$ hay $A(P)$ có không quá $n$ đỉnh.

Với $n$ ($n \ge 5$) lẻ, ta chọn $P$ là đa giác đều thì các đường chéo của $P$ không đồng quy. Xét đa giác $A^*(P)$ chứa tâm của $P$. Từ tính chất của đa giác đều, từ một đỉnh của $P$ có hai đường chéo chứa hai cạnh khác nhau của $A^*(P)$ nên đa giác $A^*(P)$ có $n$ cạnh và $n$ đỉnh.

Vậy với $n = 2009$ thì đa giác con thu được sau khi cắt có nhiều nhất là $2009$ cạnh, $2009$ đỉnh. $\square$

*Nhận xét (Nguyễn Văn Mậu):* 1) Khi $n$ chẵn ($n \ge 6$) thì $A(P)$ có nhiều nhất là $n - 1$ đỉnh. 2) Nhiều bạn giải tốt đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Hà Nam, Quảng Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, An Giang, Cần Thơ, Vĩnh Long.

---

### ★ Bài T7/383

*Tìm giá trị nhỏ nhất của biểu thức*

$$T = \frac{ab + bc}{a^2 - b^2 + c^2} + \frac{bc + ca}{b^2 - c^2 + a^2} + \frac{ca + ab}{c^2 - a^2 + b^2}$$

*trong đó $a, b, c$ là độ dài ba cạnh của một tam giác $ABC$ và $abc = 1$.*

**Lời giải.** Nhận xét rằng $T$ chỉ đạt giá trị nhỏ nhất trong trường hợp $\triangle ABC$ là tam giác nhọn. Thật vậy:

- Nếu tam giác $ABC$ vuông (chẳng hạn tại $A$) thì $c^2 - a^2 + b^2 = 0$, biểu thức $T$ không xác định.
- Nếu tam giác $ABC$ tù (chẳng hạn tại $A$). Chọn $b = c = \dfrac{1}{\sqrt[6]{2}} - \alpha$ (với $\alpha \in \mathbb{R}$ đủ nhỏ), $a = \dfrac{1}{bc}$. Khi đó rõ ràng $T \to -\infty$ khi $\alpha \to 0$. Lúc này $T$ không đạt giá trị nhỏ nhất.
- Xét trường hợp tam giác $ABC$ nhọn. Khi đó $a^2 - b^2 + c^2, b^2 - c^2 + a^2, c^2 - a^2 + b^2$ là các số dương. Áp dụng BĐT quen thuộc $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ ($\forall x, y > 0$), ta thấy

$$T = ab\left(\frac{1}{a^2 - b^2 + c^2} + \frac{1}{c^2 - a^2 + b^2}\right) + bc\left(\frac{1}{b^2 - c^2 + a^2} + \frac{1}{a^2 - b^2 + c^2}\right) + ca\left(\frac{1}{c^2 - a^2 + b^2} + \frac{1}{b^2 - c^2 + a^2}\right)$$

$$\ge 2\left(\frac{ab}{c^2} + \frac{bc}{a^2} + \frac{ca}{b^2}\right).$$

Áp dụng BĐT Cauchy cho ba số dương ta có

$$\frac{ab}{c^2} + \frac{bc}{a^2} + \frac{ca}{b^2} \ge 3\sqrt[3]{\frac{ab}{c^2} \cdot \frac{bc}{a^2} \cdot \frac{ca}{b^2}} = 3.$$

Do đó $T \ge 6$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. Lúc này $\triangle ABC$ là tam giác đều. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* 1) Nhiều bạn lập luận không chính xác khi nhận xét rằng các số $a^2 - b^2 + c^2, b^2 - c^2 + a^2, c^2 - a^2 + b^2$ luôn dương, điều này chỉ đúng khi tam giác $ABC$ nhọn. 2) Nhiều bạn giải tốt đến từ Hải Dương, Hà Nội, Bắc Ninh, Bến Tre, Quảng Ngãi, Hà Tĩnh, Thái Bình, Cà Mau, Vĩnh Phúc.

---

### ★ Bài T8/383

*Cho hình lập phương $ABCD.A_1B_1C_1D_1$. Trên ba cạnh đôi một chéo nhau của hình lập phương thứ tự lấy ba điểm $M, N, P$. Xác định vị trí $M, N, P$ để tam giác $MNP$ có:*

1) *Chu vi nhỏ nhất.*
2) *Diện tích nhỏ nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-t8.svg' | relative_url }}" alt="Hình minh họa Bài T8/383 — Hệ trục tọa độ Oxyz trên hình lập phương với M, N, P">
  <figcaption>Hình minh họa Bài T8/383</figcaption>
</figure>

1) **Bổ đề.** Với mọi số thực $x_i, y_i, z_i$ ($i = 1, 2, 3$):

$$\sqrt{x_1^2 + y_1^2 + z_1^2} + \sqrt{x_2^2 + y_2^2 + z_2^2} + \sqrt{x_3^2 + y_3^2 + z_3^2} \ge \sqrt{(x_1 + x_2 + x_3)^2 + (y_1 + y_2 + y_3)^2 + (z_1 + z_2 + z_3)^2}.$$

*Chứng minh.* Xét các vectơ $\vec{u}_1 = (x_1; y_1; z_1)$, $\vec{u}_2 = (x_2; y_2; z_2)$, $\vec{u}_3 = (x_3; y_3; z_3)$. Từ bất đẳng thức $|\vec{u}_1| + |\vec{u}_2| + |\vec{u}_3| \ge |\vec{u}_1 + \vec{u}_2 + \vec{u}_3|$ suy ra bất đẳng thức trong bổ đề. Đẳng thức xảy ra khi và chỉ khi $\vec{u}_2 = k\vec{u}_1$; $\vec{u}_3 = m\vec{u}_1$ ($k, m \in \mathbb{R}^+$).

Không mất tính tổng quát, giả thiết cạnh của hình lập phương bằng $1$. Chọn hệ trục tọa độ như hình vẽ và giả sử các điểm $M, N, P$ là $M(x; 1; 0)$, $N(0; y; 1)$, $P(1; 0; z)$ với $x, y, z \in [0; 1]$. Ta có chu vi tam giác $MNP$ là

$$Q = \sqrt{x^2 + (1 - y)^2 + 1} + \sqrt{y^2 + (1 - z)^2 + 1} + \sqrt{z^2 + (1 - x)^2 + 1}.$$

Áp dụng bổ đề và bất đẳng thức quen thuộc $a^2 + b^2 \ge \dfrac{1}{2}(a + b)^2$ ($a, b \in \mathbb{R}$), ta được

$$Q \ge \sqrt{(x + y + z)^2 + (3 - x - y - z)^2 + 3^2} \ge \sqrt{\frac{9}{2} + 9} = \frac{3\sqrt{6}}{2}.$$

Do đó chu vi của tam giác $MNP$ có giá trị nhỏ nhất bằng $\dfrac{3\sqrt{6}}{2}$, đạt được khi $x = y = z = \dfrac{1}{2}$ hay $M, N, P$ là trung điểm của ba cạnh đôi một chéo nhau của hình lập phương.

2) Ta có $\overrightarrow{MN} = (-x; y - 1; 1)$, $\overrightarrow{MP} = (1 - x; -1; z)$. Diện tích tam giác $MNP$:

$$S_{MNP} = \frac{1}{2}\left|\left[\overrightarrow{MN}, \overrightarrow{MP}\right]\right| = \frac{1}{2}\sqrt{(xy - y + 1)^2 + (yz - z + 1)^2 + (zx - x + 1)^2}.$$

Ta có $x, y, z \in [0; 1] \Rightarrow xyz + (1 - x)(1 - y)(1 - z) \ge 0 \Rightarrow x + y + z - (xy + yz + zx) \le 1$. Dấu đẳng thức xảy ra khi và chỉ khi trong ba số $x, y, z$ có một số bằng $0$, một số bằng $1$, số còn lại tùy ý trong $[0; 1]$.

Đặt $t = x + y + z - (xy + yz + zx)$ suy ra $0 \le t \le 1$ và $t = y(1 - x) + z(1 - y) + x(1 - z)$. Gọi biểu thức trong dấu căn là $R$, ta có

$$R = (1 - y(1 - x))^2 + (1 - z(1 - y))^2 + (1 - x(1 - z))^2$$

$$= 3 - 2t + \left(y(1 - x)\right)^2 + \left(z(1 - y)\right)^2 + \left(x(1 - z)\right)^2$$

$$= 3 - 2t + t^2 - 2\Big(y(1 - x)z(1 - y) + z(1 - y)x(1 - z) + x(1 - z)y(1 - x)\Big).$$

Lưu ý rằng với mọi số thực $a$, $a(1 - a) \le \dfrac{1}{4}$ (đẳng thức khi $a = \dfrac{1}{2}$). Ta được

$$y(1 - x)z(1 - y) + z(1 - y)x(1 - z) + x(1 - z)y(1 - x) \le \frac{1}{4}\big(z(1 - x) + x(1 - y) + y(1 - z)\big) = \frac{t}{4}.$$

Suy ra

$$R \ge 3 - \frac{5t}{2} + t^2 = \frac{(1 - t)(3 - 2t)}{2} + \frac{3}{2} \ge \frac{3}{2}.$$

Do đó $S_{MNP} = \dfrac{1}{2}\sqrt{R} \ge \dfrac{1}{2}\sqrt{\dfrac{3}{2}} = \dfrac{\sqrt{6}}{4}$. Vậy $\min S_{MNP} = \dfrac{\sqrt{6}}{4}$. Giá trị đó đạt được khi trong ba số $x, y, z$ có một số bằng $0$, một số bằng $1$ và số còn lại bằng $\dfrac{1}{2}$ (hai trong ba điểm $M, N, P$ là hai đỉnh đối diện của hình lập phương; điểm còn lại là trung điểm của cạnh không xuất phát từ hai đỉnh kia). $\square$

*Nhận xét (Nguyễn Anh Dũng):* Đây là bài toán khó nên có rất ít bạn tham gia gửi lời giải.

---

### ★ Bài L1/383

*Cho mạch điện như hình vẽ. Các điện trở $R_1 = R_2 = R_3 = R$, điôt $Đ$ coi là lí tưởng. Đặt vào $A, B$ một điện áp xoay chiều có giá trị hiệu dụng $U$. Tìm điện áp hiệu dụng ở hai đầu điện trở $R_1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-l1.svg' | relative_url }}" alt="Hình minh họa Bài L1/383 — Mạch điện gồm R1, R2, R3 và điôt Đ">
  <figcaption>Hình minh họa Bài L1/383</figcaption>
</figure>

**Lời giải.** Ta xét trong khoảng thời gian $t \gg T$, ở đây $T$ là chu kì dòng điện.

- Trong khoảng thời gian $t_1 = \dfrac{t}{2}$ thì $Đ$ mở nên nhiệt tỏa ra trên điện trở $R_1$ là

$$Q_1 = I_1^2 R t_1 = \left(\frac{U}{\dfrac{3R}{2}}\right)^2 R t_1 = \frac{4U^2}{9R} t_1 = \frac{2U^2}{9R} t.$$

- Trong khoảng thời gian $t_2 = \dfrac{t}{2}$ thì $Đ$ đóng nên nhiệt tỏa ra trên điện trở $R_1$ là

$$Q_2 = I_2^2 R t_2 = \left(\frac{U}{2R}\right)^2 R t_2 = \frac{U^2}{8R} t.$$

- Gọi $I$ là cường độ dòng điện hiệu dụng qua $R_1$ thì nhiệt tỏa ra trên điện trở $R_1$ trong thời gian $t$ là

$$Q = Q_1 + Q_2 = \frac{2U^2}{9R} t + \frac{U^2}{8R} t = I^2 R t.$$

Suy ra $I = \dfrac{5U}{6\sqrt{2}R}$. Vậy điện áp hiệu dụng hai đầu điện trở $R_1$ là

$$U_1 = IR_1 = \frac{5U}{6\sqrt{2}}. \quad \square$$

*Nhận xét (Nguyễn Văn Thuận):* Bạn Hồ Trọng Hùng (10A3K37, THPT chuyên Phan Bội Châu, Nghệ An) có lời giải tốt.

---

### ★ Bài L2/383

*Một chiếc thước thợ mỏng, đồng chất hình dấu cộng được đặt trên sàn ngang nhẵn. Thước có thể quay tự do quanh trục cố định là trục đối xứng của thước. Chiều dài mỗi cạnh của thước là $l = 30\text{cm}$, khối lượng mỗi cạnh là $m = 600\text{g}$. Thước đang nằm yên thì một hòn bi nhỏ có khối lượng $m_0 = 800\text{g}$ bay theo phương ngang với vận tốc $v_0 = 1{,}885\text{m/s}$ đến va chạm đàn hồi với một đầu cạnh của thước (hình vẽ). Cho biết mômen quán tính của thanh mỏng đối với một trục đi qua đầu thanh và vuông góc với thanh là $\dfrac{1}{3}ml^2$. Tính thời gian và góc quay của thước.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/09-hinh-l2.svg' | relative_url }}" alt="Hình minh họa Bài L2/383 — Thước hình dấu cộng và viên bi va chạm đàn hồi">
  <figcaption>Hình minh họa Bài L2/383</figcaption>
</figure>

**Lời giải.** Mômen quán tính của thước đối với trục $\Delta$ đi qua tâm và vuông góc với các cạnh là

$$I = 4 \cdot \frac{ml^2}{3} = 0{,}8 l^2.$$

Do không có ngoại lực tác dụng gây ra mômen đối với trục $\Delta$ nên mômen động lượng của hệ được bảo toàn:

$$m_0 v_0 l = m_0 v l + I\omega \iff 0{,}8 v_0 = 0{,}8 v + 0{,}8 \cdot 0{,}3\omega \iff v_0 = v + 0{,}3\omega. \qquad (1)$$

Do va chạm tuyệt đối đàn hồi nên cơ năng bảo toàn:

$$\frac{m_0 v_0^2}{2} = \frac{m_0 v^2}{2} + \frac{I\omega^2}{2} \iff v_0^2 = v^2 + 0{,}3^2 \omega^2. \qquad (2)$$

Từ hai phương trình $(1)$ và $(2)$ ta tìm được $v = 0$ và $\omega = \dfrac{v_0}{0{,}3} = 2\pi$ (rad/s).

Ta thấy sau va chạm vật $m_0$ dừng lại còn thước quay đều với vận tốc góc $\omega$. Sau khi thước quay được $\dfrac{1}{4}$ vòng thì nó lại va chạm với vật $m_0$. Kết quả sau va chạm lần 2 này thì thước dừng lại không quay còn vật $m_0$ sẽ chuyển động theo hướng ban đầu với vận tốc bằng $v_0$.

Vậy thước quay được $\dfrac{1}{4}$ vòng trong thời gian

$$\Delta t = \frac{\dfrac{\pi}{2}}{2\pi} = 0{,}25\text{ (s).} \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc không có bạn nào giải đúng bài toán này.
