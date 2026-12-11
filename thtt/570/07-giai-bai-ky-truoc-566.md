---
layout: thtt_article
title: "Giải bài kỳ trước (T1/566 – T12/566, L1/566 – L2/566)"
slug: "07-giai-bai-ky-truoc-566"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 570
month: 12
year: 2024
magazine_pages: "22–31"
lang: vi
permalink: /thtt/570/07-giai-bai-ky-truoc-566/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-giaibaikytruoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/566

*Cho tổng $S = 3a^2 + 3a - 2027$, trong đó $a$ là số nguyên. Tìm $a$ để $S$ là lập phương của một số nguyên.*

**Lời giải.** Giả sử
$$S = 3a^2 + 3a - 2027 = 3(a^2 + a - 676) + 1 = b^3 \quad (1)$$
với $b$ là số nguyên. Từ đó số nguyên $b$ không chia hết cho $3$ và $b^3$ chia cho $3$ dư $1$.
- Nếu $b = 3n + 2$ với $n$ là số nguyên thì
  $$b^3 = (3n + 2)^3 = 27n^3 + 54n^2 + 36n + 8 = 3(9n^3 + 18n^2 + 12n + 2) + 2,$$
  không thỏa mãn $b^3$ chia cho $3$ dư $1$ (loại).
- Nếu $b = 3n + 1$ với $n$ là số nguyên thì
  $$b^3 = (3n + 1)^3 = 27n^3 + 27n^2 + 9n + 1.$$
  Thay vào $(1)$ và giản ước được:
  $$a^2 + a - 676 = 9n^3 + 9n^2 + 3n$$
  hay là $a(a + 1) = 3(3n^3 + 3n^2 + n + 225) + 1$, suy ra $a(a + 1)$ chia cho $3$ dư $1$ $(2)$.
  - Nếu $a = 3m$ thì $a(a + 1)$ chia hết cho $3$, không thỏa mãn $(2)$.
  - Nếu $a = 3m + 2$ thì $a + 1 = 3(m + 1)$ nên $a(a + 1)$ chia hết cho $3$, không thỏa mãn $(2)$.
  - Nếu $a = 3m + 1$ thì $a(a + 1) = (3m + 1)(3m + 2) = 3(3m^2 + 3m) + 2$ nên $a(a + 1)$ chia cho $3$ dư $2$, không thỏa mãn $(2)$.

Vậy không tồn tại số nguyên $a$ nào để $S$ là lập phương của một số nguyên.

**Nhận xét.** Cách giải khác: Nếu $b = 3n + 1$ thì $b^3 = (3n + 1)^3 = 9(3n^3 + 3n^2 + n) + 1$ chia cho $9$ dư $1$, trong khi với $a = 3m$ hoặc $a = 3m + 2$ thì $S$ chia cho $9$ dư $7$, với $a = 3m + 1$ thì $S$ chia cho $9$ dư $4$. *(Tòa soạn tuyên dương nhiều bạn học sinh giải đúng ở Nghệ An, TP. Hồ Chí Minh và Cộng hòa Áo.)*

*Nguyễn Việt Hải*

---

### Bài T2/566

*Cho tam giác nhọn $ABC$. $D$ là điểm nằm trong tam giác $ABC$. Đường thẳng qua $D$ song song với $AB$ cắt cạnh $AC$ ở $M$. Trên tia đối của tia $MD$ lấy điểm $E$ sao cho $ME = MD$. Chứng minh rằng $AE < AD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ giải bài T2/566 hai trường hợp (a) và (b)">
</figure>

Từ giả thiết $AB \parallel DM$ suy ra $\widehat{BAC} + \widehat{AMD} = 180^\circ$ (hai góc trong cùng phía). Lại vì $\widehat{BAC}$ là góc nhọn nên $\widehat{AMD}$ là góc tù. Từ đó tìm được điểm $H$ trên tia $ME$ sao cho $\widehat{AHM} = 90^\circ$. Có hai trường hợp xảy ra:
- **Trường hợp 1:** Điểm $E$ nằm giữa $M$ và $H$ (hình a). Khi đó rõ ràng là $HE < HD$. Suy ra $AE < AD$.
- **Trường hợp 2:** Điểm $H$ nằm giữa $M$ và $E$ (hình b). Vì $HE < ME$, mà $ME = MD$ và $MD < HD$ nên $HE < HD$. Dẫn tới $AE < AD$.

Tóm lại trong cả hai trường hợp ta đều có $AE < AD$.

**Nhận xét.** Đây là một bài toán yêu cầu so sánh độ dài hai đoạn thẳng có chung một đầu mút. Với dạng toán này, chúng ta thường so sánh độ dài các hình chiếu vuông góc của chúng trên một đường thẳng nào đó (sử dụng mối quan hệ giữa độ dài đường xiên và độ dài hình chiếu). *(Tòa soạn ghi nhận lời giải tốt của các bạn học sinh tại Vĩnh Phúc, Nghệ An, Quảng Ngãi.)*

*Hồ Hải*

---

### Bài T3/566

*Tìm các cặp số nguyên $(x; y)$ sao cho*
$$(|x - y| + |x + y|)^5 = x^5 + |y|^5 + 30 \quad (1).$$

**Lời giải.** Nếu $x = 0$ thì từ $(1)$ suy ra $31|y|^5 = 30$, do đó $y$ không là số nguyên.

Nếu $y = 0$ thì từ $(1)$ ta cũng suy ra $x$ không là số nguyên.

Vậy cặp số nguyên $(x, y)$ thỏa mãn $(1)$ thì cần có điều kiện $x \ne 0,\; y \ne 0$.

Áp dụng công thức $|a| + |b| \ge |a + b|$ và $|a| = |-a|$, ta có:
$$(|x - y| + |x + y|)^5 \ge |x - y + x + y|^5 = 32|x|^5;$$
$$(|x - y| + |x + y|)^5 \ge |y - x + x + y|^5 = 32|y|^5.$$

Từ đó suy ra $2(|x - y| + |x + y|)^5 \ge 32|x|^5 + 32|y|^5$ nên
$$(|x - y| + |x + y|)^5 \ge 16|x|^5 + 16|y|^5 \quad (2).$$

Do $|x|^5 \ge x^5$, kết hợp với $(1)$ và $(2)$, ta có:
$$|x|^5 + |y|^5 + 30 \ge x^5 + |y|^5 + 30 \ge 16|x|^5 + 16|y|^5.$$

Suy ra $|x|^5 + |y|^5 \le 2$ $(3)$.

Do $x, y$ là các số nguyên khác $0$ nên $|x| \ge 1;\; |y| \ge 1$, suy ra $|x|^5 + |y|^5 \ge 2$ $(4)$.

Từ $(3)$ và $(4)$ dẫn đến $|x|^5 + |y|^5 = 2$.

Từ đó $|x| = 1;\; |y| = 1$. Xảy ra các khả năng sau: $(x; y) \in \{(1; -1);\; (1; 1);\; (-1; 1);\; (-1; -1)\}$.

Thử vào $(1)$ chỉ có hai cặp số nguyên $(x; y)$ là $(1; 1)$ và $(1; -1)$ thỏa mãn.

**Nhận xét.** Bài toán này có nhiều bạn tham gia gửi bài và đều có lời giải tương tự như trên. *(Tòa soạn tuyên dương các bạn học sinh giải ngắn gọn, chính xác tại Vĩnh Phúc, Nghệ An, Sóc Trăng.)*

*Phạm Thị Bạch Ngọc*

---

### Bài T4/566

*Cho tam giác $ABC$ có các trung tuyến $BN$ và $CP$ vuông góc với nhau. Chứng minh*
$$3BC < AB + AC \le \sqrt{10}BC.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ giải bài T4/566 với hai trung tuyến vuông góc BN và CP">
</figure>

Gọi $M$ là trung điểm $BC$, $G$ là trọng tâm tam giác $ABC$.

Theo giả thiết, $BN \perp CP$ nên $2GM = BC$.

Lấy điểm $Q$ sao cho $M$ là trung điểm $AQ$. Khi đó, $ABQC$ là hình bình hành. Ta có:
$$AB + AC = AB + BQ > AQ = 6GM = 3BC \quad (1).$$

Lại có, tam giác $BGC$ vuông tại $G$, áp dụng định lí Pythagoras ta có:
$$BC^2 = GB^2 + GC^2 = 4GP^2 + 4GN^2.$$

Suy ra:
$$5BC^2 = 4(GB^2 + GP^2) + 4(GC^2 + GN^2) = 4BP^2 + 4CN^2 = AB^2 + AC^2.$$

Lại có $(AB - AC)^2 \ge 0$ nên $AB^2 + AC^2 \ge 2AB \cdot AC$. Từ đó suy ra:
$$(AB + AC)^2 \le 2(AB^2 + AC^2) = 10BC^2.$$

Do đó $AB + AC \le \sqrt{10}BC$ $(2)$.

Từ $(1)$ và $(2)$ ta có điều phải chứng minh.

*(Tòa soạn ghi nhận nhiều bạn THCS có lời giải tốt từ Nghệ An, Cộng hòa Áo, Phú Thọ, Hải Phòng.)*

*Nguyễn Thanh Hồng*

---

### Bài T5/566

*Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 2025$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca}.$$

**Lời giải.** Áp dụng bất đẳng thức quen thuộc $\frac{a^2 + b^2}{2} \ge ab$ hay $a^2 + b^2 + ab \le \frac{3}{2}(a^2 + b^2)$, ta có:
$$\frac{a^3}{a^2 + b^2 + ab} \ge \frac{2}{3} \cdot \frac{a^3}{a^2 + b^2} = \frac{2}{3} \cdot \frac{a^3 + ab^2 - ab^2}{a^2 + b^2} = \frac{2}{3}\left(a - \frac{ab^2}{a^2 + b^2}\right) \ge \frac{2}{3}\left(a - \frac{b}{2}\right) = \frac{2a - b}{3}.$$

Nghĩa là $\frac{a^3}{a^2 + b^2 + ab} \ge \frac{2a - b}{3}$ $(1)$, dấu đẳng thức xảy ra khi và chỉ khi $a = b$.

Tương tự có:
$$\frac{b^3}{b^2 + c^2 + bc} \ge \frac{2b - c}{3} \quad (2); \qquad \frac{c^3}{c^2 + a^2 + ca} \ge \frac{2c - a}{3} \quad (3).$$

Cộng theo vế của $(1), (2), (3)$, ta được:
$$P = \frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca} \ge \frac{2a - b}{3} + \frac{2b - c}{3} + \frac{2c - a}{3} = \frac{a + b + c}{3} = \frac{2025}{3} = 675.$$

Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = \frac{2025}{3} = 675$.

Vậy $\min P = 675$, giá trị đó đạt được khi $a = b = c = 675$.

**Nhận xét.**
1) Có thể chứng minh bất đẳng thức $(1)$ như sau:
   $$(1) \Leftrightarrow 3a^3 \ge (2a - b)(a^2 + b^2 + ab) \Leftrightarrow a^3 + b^3 - a^2b - ab^2 \ge 0 \Leftrightarrow (a - b)^2(a + b) \ge 0$$
   (bất đẳng thức cuối đúng).
2) Có thể giải bài toán bằng cách khác: Ta có $a - b + b - c + c - a = 0$
   $$\Rightarrow \frac{a^3 - b^3}{a^2 + b^2 + ab} + \frac{b^3 - c^3}{b^2 + c^2 + bc} + \frac{c^3 - a^3}{c^2 + a^2 + ca} = 0,$$
   suy ra
   $$P = \frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca} = \frac{b^3}{a^2 + b^2 + ab} + \frac{c^3}{b^2 + c^2 + bc} + \frac{a^3}{c^2 + a^2 + ca}$$
   $$\Rightarrow 2P = (a + b)\frac{a^2 + b^2 - ab}{a^2 + b^2 + ab} + (b + c)\frac{b^2 + c^2 - bc}{b^2 + c^2 + bc} + (c + a)\frac{c^2 + a^2 - ca}{c^2 + a^2 + ca};$$
   dễ dàng chứng minh $\frac{a^2 + b^2 - ab}{a^2 + b^2 + ab} \ge \frac{1}{3}$, suy ra $P \ge \frac{a + b + c}{3} = 675$.

*(Tòa soạn tuyên dương nhiều bạn học sinh có bài giải tốt từ Kiên Giang, Hà Tĩnh, TP. Hồ Chí Minh, Nghệ An, Lâm Đồng, Vĩnh Phúc, Hưng Yên, Sóc Trăng và Cộng hòa Áo.)*

*Nguyễn Anh Dũng*

---

### Bài T6/566

*Giải phương trình*
$$x\sqrt[3]{\frac{9(x^3 + 1)(2x^3 + 1)}{2}} = x^2 + x\sqrt{x} + 1.$$

**Lời giải.** ĐK: $x \ge 0$.

Ta thấy $x = 1$ là nghiệm của phương trình đã cho. Ta sẽ chứng minh đó là nghiệm duy nhất. Thật vậy:
- Nếu $0 \le x < 1$ thì $x^3 \le x^2 \le x\sqrt{x}$. Áp dụng bất đẳng thức Cauchy, ta có:
  $$\text{VT} = 3\sqrt[3]{x^3 \cdot \frac{x^3 + 1}{2} \cdot \frac{2x^3 + 1}{3}} \le x^3 + \frac{x^3 + 1}{2} + \frac{2x^3 + 1}{3} = \frac{13x^3 + 5}{6} < \frac{6x^2 + 6x\sqrt{x} + 6}{6} = x^2 + x\sqrt{x} + 1.$$
- Nếu $x > 1$ thì $x^3 > x^2 > x\sqrt{x}$. Khi đó:
  $$\text{VT} = \sqrt[3]{\frac{9x^3(x^3 + 1)}{2} \cdot (2x^3 + 1)} = \sqrt[3]{\left[(2x^3 + 1)^2 + \frac{1}{2}(x^3 - 1)(x^3 + 2)\right](2x^3 + 1)} > 2x^3 + 1 > x^2 + x\sqrt{x} + 1.$$

Vậy phương trình đã cho có nghiệm duy nhất $x = 1$.

**Nhận xét.** Có vài bạn giải bằng cách nhân liên hợp nhưng cho lời giải sai. Bài này cũng có thể giải bằng cách lũy thừa cả hai vế. *(Tòa soạn tuyên dương các bạn có lời giải đúng ở Thái Bình và TP. Hồ Chí Minh.)*

*Hoàng Ngọc Minh*

---

### Bài T7/566

*Chứng minh rằng đa thức $x^{9999} + x^{8888} + x^{7777} + x^{6666} + x^{5555}$ chia hết cho đa thức $x^4 + x^3 + x^2 + x + 1$.*

**Lời giải.** Ta giải bài toán tổng quát: *Với mọi số tự nhiên $a, b, c, d, e$ thì đa thức $P(x) = x^{5a+4} + x^{5b+3} + x^{5c+2} + x^{5d+1} + x^{5e}$ chia hết cho đa thức $Q(x) = x^4 + x^3 + x^2 + x + 1$.*

Thật vậy, ta có hằng đẳng thức sau:
$$a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + \dots + ab^{n-2} + b^{n-1}) \quad (*).$$

Xét hiệu:
$$\begin{aligned}
P(x) - Q(x) &= (x^{5a+4} - x^4) + (x^{5b+3} - x^3) + (x^{5c+2} - x^2) + (x^{5d+1} - x) + (x^{5e} - 1) \\
&= x^4(x^{5a} - 1) + x^3(x^{5b} - 1) + x^2(x^{5c} - 1) + x(x^{5d} - 1) + (x^{5e} - 1).
\end{aligned}$$

Theo hằng đẳng thức $(*)$ thì với $n$ là số nguyên dương bất kỳ thì $x^{5n} - 1 = (x^5)^n - 1^n = (x^5 - 1)M$ và $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$.

Suy ra $x^{5n} - 1$ chia hết cho đa thức $Q(x) = x^4 + x^3 + x^2 + x + 1$ với mọi số nguyên dương $n$. Áp dụng điều này ta suy ra đa thức $P(x) - Q(x)$ chia hết cho đa thức $Q(x)$, kéo theo đa thức $P(x)$ chia hết cho đa thức $Q(x)$.

Từ đây, chọn $a = 1999,\; b = 1777,\; c = 1555,\; d = 1333,\; e = 1111$ ta thu được điều phải chứng minh.

**Nhận xét.** Đây là bài toán dễ, nhiều bạn tham gia giải và giải đều đúng. *(Tòa soạn tuyên dương các bạn giải đúng từ nhiều tỉnh thành trong nước và Cộng hòa Áo.)*

*Nguyễn Tiến Lâm*

---

### Bài T8/566

*Cho tam giác $ABC$ nhọn. Qua các đỉnh $A, B, C$ lần lượt kẻ các đường thẳng $a, b, c$ sao cho $(a) \perp AB$, $(b) \perp BC$, $(c) \perp CA$. Biết rằng $D = (a) \cap (b)$, $E = (b) \cap (c)$, $F = (c) \cap (a)$. Chứng minh $S_{DEF} \ge 3S_{ABC}$, trong đó $S_{XYZ}$ là kí hiệu diện tích tam giác $XYZ$.*

**Lời giải** *(theo bạn Nguyễn Chánh Thiện, 10CT1, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ giải bài T8/566 với tam giác DEF tạo bởi ba đường vuông góc">
</figure>

Đặt $BC = a,\; CA = b,\; AB = c$. Gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Ta có:
$$S_{DEF} = S_{ABC} + S_{ABD} + S_{BCE} + S_{ACF}$$
nên để chứng minh bất đẳng thức trên, ta cần chỉ ra:
$$S_{ABD} + S_{BCE} + S_{ACF} \ge 2S_{ABC} = \frac{abc}{2R} \Leftrightarrow 2(S_{ABD} + S_{BCE} + S_{ACF}) \ge \frac{abc}{R} \quad (1).$$

Lại có: $2(S_{ABD} + S_{BCE} + S_{ACF}) = c \cdot AD + a \cdot BE + b \cdot CF$, và
$$AD = c\tan(90^\circ - B) = c\cot B,\quad BE = a\cot C,\quad CF = b\cot A$$
$$\Rightarrow 2(S_{ABD} + S_{BCE} + S_{ACF}) = a^2\cot C + b^2\cot A + c^2\cot B \quad (2).$$

Từ $(1)$ và $(2)$, ta cần chứng minh:
$$a^2\cot C + b^2\cot A + c^2\cot B \ge \frac{abc}{R} \quad (3).$$

Từ định lý hàm số sin và côsin trong tam giác $ABC$ ta thấy:
$$\cot A = \frac{\cos A}{\sin A} = \frac{R(b^2 + c^2 - a^2)}{abc}; \qquad \cot B = \frac{R(c^2 + a^2 - b^2)}{abc}; \qquad \cot C = \frac{R(a^2 + b^2 - c^2)}{abc}.$$

Từ đó, để chứng minh $(3)$, ta cần chỉ ra:
$$a^2(a^2 + b^2 - c^2) + b^2(b^2 + c^2 - a^2) + c^2(c^2 + a^2 - b^2) \ge \frac{a^2b^2c^2}{R^2}$$
$$\Leftrightarrow a^4 + b^4 + c^4 \ge \frac{a^2b^2c^2}{R^2} \Leftrightarrow \sin^4 A + \sin^4 B + \sin^4 C \ge 4\sin^2 A \sin^2 B \sin^2 C \quad (4).$$

Áp dụng bất đẳng thức Cauchy ta có:
$$\sin^4 A + \sin^4 B + \sin^4 C \ge 3(\sin A \sin B \sin C)^{\frac{4}{3}}$$
nên để chứng minh $(4)$, ta cần chứng minh:
$$3(\sin A \sin B \sin C)^{\frac{4}{3}} \ge 4\sin^2 A \sin^2 B \sin^2 C \Leftrightarrow (\sin A \sin B \sin C)^{\frac{2}{3}} \le \frac{3}{4} \Leftrightarrow \sin A \sin B \sin C \le \frac{3\sqrt{3}}{8} \quad (5).$$

Ta lại có bất đẳng thức quen thuộc $\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}$ nên theo bất đẳng thức Cauchy:
$$27\sin A \sin B \sin C \le (\sin A + \sin B + \sin C)^3 \Rightarrow \sin A \sin B \sin C \le \frac{3\sqrt{3}}{8}$$
(bất đẳng thức $(5)$ được chứng minh).

Vậy bài toán được chứng minh. Đẳng thức xảy ra $\Leftrightarrow A = B = C \Leftrightarrow \triangle ABC$ đều.

**Nhận xét.** Số bài giải gửi về Tòa soạn không nhiều. *(Tòa soạn ghi nhận thêm lời giải đúng từ Bà Rịa – Vũng Tàu, Long An, TP. Hồ Chí Minh.)*

*Hồ Quang Vinh*

---

### Bài T9/566

*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $3(4x^2 + 8xy + 3y^2 - 3x + 3)$ $(1)$ và $5(2x^2 + 4xy + 7y^2 - 7x + 7)$ $(2)$ đều là các số chính phương.*

**Lời giải.**

**Cách 1.** Trước hết ta chứng minh bổ đề:

*Bổ đề.* Với $a, b, k$ là các số nguyên dương. Nếu $p$ là số nguyên tố có dạng $4k + 3$ và $(a^2 + b^2) \vdots p$ thì $a \vdots p$ và $b \vdots p$.

*Chứng minh.* Vì $(a^2 + b^2) \vdots p$ nên không xảy ra trường hợp $a \vdots p$ và $b \not\vdots p$ hoặc $a \not\vdots p$ và $b \vdots p$. Giả sử $a \not\vdots p,\; b \not\vdots p$. Theo định lý Fermat bé ta có:
$$a^{p-1} \equiv 1 \pmod p,\quad b^{p-1} \equiv 1 \pmod p \Rightarrow a^{p-1} + b^{p-1} \equiv 2 \pmod p \Rightarrow a^{4k+2} + b^{4k+2} \equiv 2 \pmod p.$$
Mà $a^{4k+2} + b^{4k+2} = (a^2)^{2k+1} + (b^2)^{2k+1} \vdots (a^2 + b^2)$ và $a^2 + b^2 \equiv 0 \pmod p$, do đó $a^{4k+2} + b^{4k+2} \equiv 0 \pmod p$. Vậy $2 \equiv 0 \pmod p$, vô lý. Do đó $a \vdots p$ và $b \vdots p$.

Quay trở lại bài T9/566. Do $3(4x^2 + 8xy + 3y^2 - 3x + 3)$ và $5(2x^2 + 4xy + 7y^2 - 7x + 7)$ là các số chính phương nên ta đặt:
$$3(4x^2 + 8xy + 3y^2 - 3x + 3) = a^2,\qquad 5(2x^2 + 4xy + 7y^2 - 7x + 7) = b^2 \quad \text{với } a, b \in \mathbb{N}.$$

Ta có:
$$a^2 + b^2 = 22\left[(x + y - 1)^2 + (y + 1)^2\right] \quad (*).$$

Ta sẽ chứng minh $a, b, x + y - 1, y + 1 \vdots 11^n$ $(**)$ với $n \in \mathbb{N}$ bằng phương pháp quy nạp.
- Với $n = 0$ thì $(**)$ hiển nhiên đúng.
- Giả sử $(**)$ đúng với $n = k,\; k \in \mathbb{N}$, ta chứng minh $(**)$ đúng với $n = k + 1$. Thật vậy, đặt $a = 11^k m,\; b = 11^k n,\; x + y - 1 = 11^k p,\; y + 1 = 11^k q$ với $m, n, p, q \in \mathbb{Z}$. Thay vào $(*)$ ta thu được:
  $$11^{2k}(m^2 + n^2) = 22 \cdot 11^{2k}(p^2 + q^2) \Leftrightarrow m^2 + n^2 = 22(p^2 + q^2) \Rightarrow (m^2 + n^2) \vdots 11.$$
  Theo bổ đề trên thì $m \vdots 11,\; n \vdots 11 \Rightarrow m^2 \vdots 11^2,\; n^2 \vdots 11^2 \Rightarrow 22(p^2 + q^2) \vdots 11^2 \Rightarrow (p^2 + q^2) \vdots 11$. Cũng theo bổ đề trên suy ra $p \vdots 11,\; q \vdots 11$. Do đó $a, b, x + y - 1, y + 1 \vdots 11^{k+1}$.

Vậy $a, b, x + y - 1, y + 1 \vdots 11^n,\; \forall n \in \mathbb{N}$. Điều này chỉ xảy ra khi
$$a = b = x + y - 1 = y + 1 = 0 \Leftrightarrow x = 2,\; y = -1,\; a = b = 0.$$
Vậy cặp số nguyên $(x, y)$ cần tìm là $(2, -1)$.

**Cách 2** *(theo bạn Phan Trung Hiếu, 10A1, THPT Tây Tiền Hải, Thái Bình).* Ta có:
$$(2) = 10x^2 + 20xy + 35y^2 - 35x + 35 = 10x^2 + 5x(4y - 7) + 35y^2 + 35 \quad (3).$$

Xét tam thức $(3)$ ẩn $x$, tham số $y$ có:
$$\Delta_x = [5(4y - 7)]^2 - 4 \cdot 10 \cdot (35y^2 + 35) = -1000y^2 - 1400y - 175 = -25(40y^2 + 56y + 7).$$

Tam thức $(3)$ có nghiệm (tức biểu thức $(2)$ có thể nhận giá trị không âm) khi và chỉ khi
$$\Delta_x = -25(40y^2 + 56y + 7) \ge 0 \Leftrightarrow \frac{-14 - 3\sqrt{14}}{20} \approx -1,26 \le y \le \frac{-14 + 3\sqrt{14}}{20} \approx -0,14.$$
Do $y \in \mathbb{Z}$ nên $y = -1$.

Mặt khác: $(2) = 35y^2 + 20xy + 10x^2 - 35x + 35$ $(4)$. Xét tam thức $(4)$ ẩn $y$, tham số $x$ có:
$$\Delta'_y = (10x)^2 - 35(10x^2 - 35x + 35) = -250x^2 + 1225x - 1225 = -25(10x^2 - 49x + 49).$$
Tam thức $(4)$ có nghiệm khi và chỉ khi $\Delta'_y = -25(10x^2 - 49x + 49) \ge 0 \Leftrightarrow \frac{7}{5} = 1,4 \le x \le \frac{7}{2} = 3,5$.
Do $x \in \mathbb{Z}$ nên $x \in \{2; 3\}$.
- Với $x = 2$, kết hợp với $y = -1$, thay vào $(1)$ và $(2)$ ta được $3(4 \cdot 2^2 - 8 \cdot 2 + 3 \cdot 1 - 3 \cdot 2 + 3) = 0$ là số chính phương và $5(2 \cdot 2^2 - 4 \cdot 2 + 7 \cdot 1 - 7 \cdot 2 + 7) = 0$ là số chính phương.
- Với $x = 3$, kết hợp với $y = -1$, thay vào $(2)$ ta được $5(2 \cdot 3^2 - 4 \cdot 3 + 7 \cdot 1 - 7 \cdot 3 + 7) = -5$ không là số chính phương.

Vậy cặp số nguyên $(x, y)$ thỏa mãn bài toán là $(2, -1)$.

**Nhận xét.** Đây là bài toán số học hay. Mấu chốt trong cách giải 1 là phát hiện được tổng của hai số cần chứng minh là số chính phương chia hết cho số nguyên tố $11$ (là số nguyên tố có dạng $4k + 3$), sau đó sử dụng bổ đề để đánh giá. Lời giải của bạn Hiếu ở cách 2 khá thú vị vì chỉ dùng điều kiện có nghiệm của tam thức bậc hai (trong đại số) để giải bài toán số học. *(Tòa soạn tuyên dương các bạn giải đúng ở Hải Phòng, Thái Bình, Bình Định, Kiên Giang, TP. Hồ Chí Minh, Hưng Yên.)*

*Trần Hữu Nam*

---

### Bài T10/566

*Cho $(a_n)$ là dãy số xác định bởi $a_1 = 1$ và $a_{n+1} = \frac{(n + 1)^2}{n^2 + 2n} a_n + n^3 + 1,\; n = 1, 2, 3, \dots$ Tìm số hạng tổng quát $a_n$ của dãy và tính $\lim_{n \to +\infty} \frac{a_n}{n^4}$.*

**Lời giải** *(dựa trên lời giải của bạn Nguyễn Minh Hiếu, THPT Chi Lăng, Gia Lai).*

Đặt $v_k = \frac{k + 1}{k} a_k$. Khi đó:
$$v_{k+1} = v_k + (k + 2)(k^2 - k + 1) \Rightarrow v_{k+1} - v_k = k^3 + k^2 - k + 2 \quad (1).$$

Lấy tổng với $k$ chạy từ $1$ tới $n - 1$ ở $(1)$ ta được:
$$v_n - v_1 = \sum_{k=1}^{n-1} k^3 + \sum_{k=1}^{n-1} k^2 - \sum_{k=1}^{n-1} k + \sum_{k=1}^{n-1} 2 \quad (2).$$

Chú ý rằng:
$$\sum_{k=1}^{n-1} k^3 = \frac{(n - 1)^2 n^2}{4},\qquad \sum_{k=1}^{n-1} k^2 = \frac{(n - 1)n(2n - 1)}{6},\qquad \sum_{k=1}^{n-1} k = \frac{(n - 1)n}{2},\qquad \sum_{k=1}^{n-1} 2 = 2(n - 1).$$

Thay vào $(2)$ ta được:
$$v_n - v_1 = \frac{3n^4 - 2n^3 - 9n^2 + 32n - 24}{12}$$
$$\Rightarrow v_n = 2 + \frac{3n^4 - 2n^3 - 9n^2 + 32n - 24}{12} = \frac{n(3n^3 - 2n^2 - 9n + 32)}{12}$$
$$\Rightarrow a_n = \frac{n^2(3n^3 - 2n^2 - 9n + 32)}{12(n + 1)}.$$

Từ đó:
$$\lim \frac{a_n}{n^4} = \lim \frac{3n^3 - 2n^2 - 9n + 32}{12n^3 + 12n^2} = \lim \frac{3 - \frac{2}{n} - \frac{9}{n^2} + \frac{32}{n^3}}{12 + \frac{12}{n}} = \frac{3}{12} = \frac{1}{4}.$$

*(Tòa soạn ghi nhận thêm lời giải tốt của các bạn học sinh tại Phú Yên, TP. Hồ Chí Minh, Long An.)*

*Đặng Hùng Thắng*

---

### Bài T11/566

*Tìm hàm $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(x + yf(x)) + f(xy) = f(x) + f(2022y) \quad (1)$$
*với mọi số thực $x, y$.*

**Lời giải** *(theo đa số các bạn).* Giả sử $f(x)$ thỏa mãn $(1)$. Thay $y = 1$ vào $(1)$ ta được:
$$f(x + f(x)) = f(2022),\; \forall x \in \mathbb{R} \quad (2).$$

Thay $x = 2022$ vào $(1)$, ta được:
$$f(2022 + yf(2022)) = f(2022),\; \forall y \in \mathbb{R} \quad (3).$$

- Nếu $f(2022) \ne 0$ thì từ $(3)$ suy ra $f(x) \equiv C \in \mathbb{R},\; C \ne 0$ thỏa mãn. Mặt khác từ $(1)$ ta thấy hàm số $f(x) \equiv 0$ thỏa mãn nên mọi hàm hằng $f(x) = c,\; c \in \mathbb{R}$ thỏa mãn bài toán.
- Nếu $f(2022) = 0$ và $f(x) \not\equiv 0$, ta xét tập hợp $S = \{a : f(a) = 0\}$. Rõ ràng $S \ne \emptyset$.
  Nếu $|S| > 1$, lấy $a, b \in S$ tùy ý, thay $x = a$ vào $(1)$ ta được:
  $$f(ay) = f(2022y),\; \forall y \in \mathbb{R},\; a \in S \quad (4).$$
  Thay $x = 0$ vào $(2)$ được $f(f(0)) = f(2022) = 0$ nên $f(0) \in S$. Theo $(4)$ thì:
  $$f(f(0)y) = f(2022y) \quad (5).$$
  Với mọi $s \in \mathbb{R}$ thì theo $(4)$, ta có $f(as) = f(bs) = f(2022s)$.
  Từ đây, thay $x = as$ vào $(1)$, ta thu được:
  $$f(as + yf(2022s)) = f(as + yf(as)) = f(as) + f(2022y) - f(asy) = f(2022s) + f(2022y) - f(2022sy).$$
  Tương tự: $f(bs + yf(2022s)) = f(2022s) + f(2022y) - f(2022sy)$.
  Vậy $f(as + yf(2022s)) = f(bs + yf(2022s))$ nên
  $$f(as + yf(2022s)) = f(as + yf(2022s) + T) \quad (6)$$
  với $T = (b - a)s$.
  Thay $x = T$ vào $(1)$, ta có:
  $$f(T + yf(T)) + f(Ty) = f(T) + f(2022y) \quad (7).$$
  Do $f(T) = f(0) \in S$ nên $f(yf(T)) = f(2022y)$ và do $f(T + y) = f(y)$ nên từ $(7)$ suy ra $f(Ty) = f(0)$, tức $f(x) \equiv c$.
  Nếu xảy ra $f(s) = 0$ với mọi $s \ne 0$ thì ta thu được $f(0)$ nhận giá trị tùy ý.

**Kết luận.** Bài toán có các nghiệm:
1. $f(x) \equiv c$;
2. $f(x) = 0$ khi $x \ne 0$ và $f(0)$ tùy ý;
3. $f(x) = 2022 - x$.

**Nhận xét.** Đây là dạng toán khó về phương trình hàm trong lớp hàm hợp và tuần hoàn. Đây là đề bài trong RMN Master 2019. Các bạn gửi lời giải thường không đưa được đầy đủ hệ nghiệm của bài toán. *(Tòa soạn tuyên dương các bạn giải đúng ở Bình Định, TP. Hồ Chí Minh, Phú Yên, Long An.)*

*Nguyễn Văn Mậu*

---

### Bài T12/566

*Cho tam giác $ABC$, $O, I$ theo thứ tự là tâm đường tròn ngoại tiếp và nội tiếp tam giác. $K, L$ theo thứ tự là giao điểm của $IB, IC$ và $AC, AB$. $X$ là giao điểm của đường thẳng qua $K$ vuông góc với $OB$ và đường thẳng qua $L$ vuông góc với $OC$. $Y, Z$ theo thứ tự là điểm đối xứng của $X$ qua $CL, BK$. Chứng minh $OI$ đi qua trực tâm của tam giác $XYZ$.*

**Lời giải.** Ta cần có hai bổ đề.

- **Bổ đề 1.** Cho tam giác $ABC$, $O, I, H$ theo thứ tự là tâm đường tròn ngoại tiếp, tâm đường tròn nội tiếp và trực tâm tam giác $ABC$. Khi đó $(AO, AI) \equiv -(AH, AI) \pmod \pi$.
- **Bổ đề 2.** Cho tam giác $ABC$, $O$ là tâm đường tròn ngoại tiếp, $(I)$ là đường tròn nội tiếp. $D, E, F$ theo thứ tự là tiếp điểm của $(I)$ và $BC, CA, AB$. $S$ là trực tâm của tam giác $DEF$. Khi đó $S$ thuộc $OI$.

Phép chứng minh các bổ đề trên rất đơn giản, không trình bày ở đây.

Trở lại giải bài toán trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ giải bài T12/566 về phép vị tự giữa hai tam giác XYZ và DEF">
</figure>

Gọi $(I)$ là đường tròn nội tiếp tam giác $ABC$; $D, E, F$ theo thứ tự là tiếp điểm của $(I)$ và $BC, CA, AB$; $H, S, T$ theo thứ tự là trực tâm của các tam giác $ABC, DEF, XYZ$; $P, Q$ theo thứ tự là giao điểm của $XK, XL$ và $BC$.

Vì $X$ và $Y$ đối xứng với nhau qua $CL \equiv CI \perp DE$, suy ra $IX = IY$ và $XY \parallel DE$ $(1)$.

Tương tự $IX = IZ$ và $XZ \parallel DF$ $(2)$.

Vì $KP \perp BO;\; KB \perp DF;\; BD = BF;\; BH \perp AC$ nên, theo bổ đề 1, ta có:
$$(KP, KB) \equiv (BO, DF) \equiv (FD, BH) \equiv (KB, AC) \pmod \pi.$$

Điều đó có nghĩa là các đường thẳng $KP, KA$ đối xứng với nhau qua $KB$ $(3)$.

Từ $(3)$, chú ý rằng $KA$ tiếp xúc với $(I)$, suy ra $XP \equiv KP$ tiếp xúc với $(I)$.

Từ $(3)$, chú ý rằng các đường thẳng $BP, BA$ đối xứng với nhau qua $KB$, suy ra:
$$(PQ, PX) \equiv (PB, PK) \equiv -(AB, AK) \equiv -(AB, AC) \pmod \pi.$$

Tương tự $XQ \equiv LQ$ tiếp xúc với $(I)$ và $(QP, QX) \equiv -(AC, AB) \pmod \pi$.

Vậy $XP, XQ$ cùng tiếp xúc với $(I)$ và $(PQ, PX) \equiv -(QP, QX) \pmod \pi$.

Nói cách khác $(I)$ là đường tròn nội tiếp tam giác $XPQ$ và tam giác $XPQ$ cân tại $X$.

Do đó $X, I, D$ thẳng hàng.

Từ đó, chú ý rằng $Y, E$ là ảnh của $X, D$ qua phép đối xứng trục $CL$, suy ra $Y, I, E$ thẳng hàng $(4)$.

Tương tự $Z, I, F$ thẳng hàng $(5)$.

Từ $(1), (2), (4)$ và $(5)$ suy ra $\frac{\overline{IY}}{\overline{IE}} = \frac{\overline{IX}}{\overline{ID}} = \frac{\overline{IZ}}{\overline{IF}} = k$.

Từ $(1), (2), (4)$ và $(5)$, chú ý rằng $I$ cùng là tâm đường tròn ngoại tiếp của các tam giác $XYZ$ và $DEF$, suy ra tam giác $DEF$ là ảnh của tam giác $XYZ$ qua phép vị tự $V_I^k$.

Do đó $I, T, S$ thẳng hàng. Vậy, theo bổ đề 2, ta có $I, T, O$ thẳng hàng (đpcm).

**Nhận xét.**
1) Bài toán này không khó, chỉ có $5$ bạn tham gia giải.
2) Kết quả cơ bản trong lời giải là các tam giác $XYZ$ và $DEF$ là ảnh của nhau qua phép vị tự tâm $I$. Tuy nhiên cả $5$ bạn đều đi đến kết quả trên theo những cách khá phức tạp.
3) $Y, Z$ theo thứ tự thuộc $AB, AC$.
*(Tòa soạn nêu tên 5 bạn tham gia giải đến từ Thừa Thiên Huế, Quảng Nam, Đồng Nai, Bà Rịa – Vũng Tàu và Long An.)*

*Nguyễn Minh Hà*

---

### Bài L1/566

*Một vệ tinh địa tĩnh ở độ cao $36600\text{ km}$ so với đài phát hình trên mặt đất nằm trên đường thẳng nối vệ tinh và tâm Trái Đất. Coi Trái Đất là một hình cầu có bán kính $R = 6400\text{ km}$. Vệ tinh nhận sóng truyền hình từ đài phát rồi phát lại tức thời tín hiệu đó về Trái Đất. Biết sóng mang hình có bước sóng không đổi khi lan truyền ở $\lambda = 0,5\text{ m}$; tốc độ truyền sóng $c = 3 \cdot 10^8\text{ m/s}$. Tính khoảng thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất.*

**Lời giải.** Thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất chính là thời gian sóng đi từ đài phát đến vệ tinh sau đó từ vệ tinh truyền về Trái Đất theo phương tiếp tuyến với Trái Đất (hình dưới).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-5.svg' | relative_url }}" alt="Sơ đồ truyền sóng từ vệ tinh địa tĩnh Q tiếp tuyến với Trái Đất tâm O tại M">
</figure>

Khoảng cách lớn nhất đó là:
$$d = QM + 36600 = \sqrt{(36600 + 6400)^2 - 6400^2} + 36600 \approx 79121\text{ km}.$$

Khoảng thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất:
$$t = \frac{d}{c} = \frac{79121000}{3 \cdot 10^8} \approx 0,26\text{ s}.$$

*(Chúc mừng bạn học sinh có lời giải đúng tại Nghệ An.)*

*Nguyễn Xuân Quang*

---

### Bài L2/566

*Hiệu suất truyền tải điện năng một công suất $P$ từ máy phát điện đến nơi tiêu thụ là $35\%$. Dùng máy biến áp lí tưởng có tỉ số giữa cuộn thứ cấp và cuộn sơ cấp là $\frac{N_2}{N_1} = 5$ để tăng điện áp truyền tải. Hiệu suất truyền tải sau khi sử dụng máy biến áp là bao nhiêu?*

**Lời giải.** Theo đề bài: $\frac{U_2}{U_1} = \frac{N_2}{N_1} = 5$.
$$\begin{cases}
h_1 = 1 - H_1 = \frac{\mathcal{P}R}{U_1^2 \cos^2\varphi} \\
h_2 = 1 - H_2 = \frac{\mathcal{P}R}{U_2^2 \cos^2\varphi}
\end{cases} \Rightarrow \frac{1 - H_2}{1 - H_1} = \left(\frac{U_1}{U_2}\right)^2 \Rightarrow \frac{1 - H_2}{1 - 0,35} = \left(\frac{1}{5}\right)^2 \Rightarrow H_2 = 0,974 = 97,4\%.$$

*(Chúc mừng các bạn học sinh giải đúng tại TP. Hồ Chí Minh và Nghệ An.)*

*Đinh Thị Thái Quỳnh*
