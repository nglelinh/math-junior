---
layout: thtt_article
title: "Giải bài kỳ trước (T1/517 – T12/517, L1/517 – L2/517) & Đính chính số 520"
slug: "07-giai-bai-ky-truoc-517"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 521
month: 11
year: 2020
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/521/07-giai-bai-ky-truoc-517/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/517 *(Nguyễn Việt Hải)*

**Đề bài.** *Tìm tất cả các số nguyên tố $p$ để $2^p + p^2$ là số nguyên tố.*

**Lời giải.**
- Khi $p = 2$: $2^2 + 2^2 = 8$ là hợp số.
- Khi $p = 3$: $2^3 + 3^2 = 17$ là số nguyên tố.
- Khi $p > 3$: $p$ là số lẻ và có dạng $3k+1$ hoặc $3k+2$ ($k \in \mathbb{Z}^+$). Viết $2^p + p^2 = (2^p + 1) + (p^2 - 1) = (2^p + 1) + (p-1)(p+1)$.
  - Vì $p \equiv \pm 1 \pmod 3$ nên $(p-1)(p+1) \;\vdots\; 3$.
  - Đặt $p = 2t+1$ ($t \in \mathbb{Z}^+$). Khi đó $2^p + 1 = 2^{2t+1} + 1 = 4^t \cdot 2 + 1 = (3+1)^t \cdot 2 + 1$. Do tích hai số dạng $3u+1$ và $3v+1$ vẫn có dạng $3y+1$, nên $(3+1)^t = 3y+1$, suy ra $2^p + 1 = (3y+1)\cdot 2 + 1 = 3(2y+1) \;\vdots\; 3$.

Do đó với $p > 3$, $2^p + p^2$ chia hết cho $3$ và lớn hơn $3$ nên là hợp số. Vậy $p = 3$ là giá trị duy nhất (khi đó $2^p + p^2 = 17$).

*Nhận xét:* Tòa soạn ghi nhận nhiều bạn đọc giải đúng đến từ Phú Thọ, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị, Bình Định và Quảng Ngãi.

---

### Bài T2/517 *(Vũ Đình Hòa)*

**Đề bài.** *Cho tam giác $ABC$ vuông cân tại $A$. Điểm $D$ nằm bên trong tam giác $ABC$ sao cho $\widehat{ABD} = \widehat{BCD} = 30^\circ$. Tính số đo góc $\widehat{CAD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/t2-517.svg' | relative_url }}" alt="Hình vẽ giải bài T2/517">
  <figcaption>Hình vẽ bài T2/517</figcaption>
</figure>

**Lời giải.** Dựng tam giác đều $BCE$ sao cho $E$ cùng phía với $A$ đối với đường thẳng $BC$. Theo tính đối xứng của trục $EA$, ta có $\widehat{BEA} = 30^\circ = \widehat{BCD}$. Mặt khác $\widehat{EBA} = 60^\circ - 45^\circ = 15^\circ = 45^\circ - 30^\circ = \widehat{CBD}$. Suy ra $\Delta BEA = \Delta CBD$ (g.c.g) *(bản in gốc gõ nhầm $\Delta BCA$)*, dẫn đến $BA = BD$. Do đó $\Delta BAD$ cân tại $B$ với $\widehat{ABD} = 30^\circ$, nên $\widehat{BAD} = 75^\circ$. Suy ra $\widehat{CAD} = 90^\circ - 75^\circ = 15^\circ$.

*Nhận xét:* Các bạn có lời giải đúng đến từ Vĩnh Phúc, Quảng Trị, Phú Thọ, Nghệ An, Sóc Trăng, Thanh Hóa, Hà Nội và Hưng Yên.

---

### Bài T3/517 *(Phạm Thị Bạch Ngọc)*

**Đề bài.** *Cho các số thực dương $a, b, c$ thỏa mãn $a+b+c = 1$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{1}{a+3} + \frac{1}{b+3} + \frac{1}{c+3} - \frac{1}{3(ab+bc+ca)}.$$

**Lời giải.**

**Cách 1.** Nhân hai vế với $3$:
$$3P = 3 - \left(\frac{a}{a+3} + \frac{b}{b+3} + \frac{c}{c+3} + \frac{1}{ab+bc+ca}\right)$$
$$\Leftrightarrow 3 - 3P = \frac{a^2}{a^2+3a} + \frac{b^2}{b^2+3b} + \frac{c^2}{c^2+3c} + \frac{(1/5)^2}{2(ab+bc+ca)} + \frac{49}{50(ab+bc+ca)}.$$
Áp dụng bất đẳng thức Cauchy–Schwarz, bất đẳng thức $ab+bc+ca \le \dfrac{(a+b+c)^2}{3} = \dfrac{1}{3}$ và giả thiết $a+b+c = 1$:
$$3 - 3P \ge \frac{\left(a+b+c+\dfrac{1}{5}\right)^2}{(a+b+c)^2 + 3(a+b+c)} + \frac{49}{50 \cdot \dfrac{1}{3}} = \frac{36/25}{4} + \frac{147}{50} = \frac{33}{10} \Leftrightarrow P \le -\frac{1}{10}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. Vậy $\max P = -\dfrac{1}{10}$.

**Cách 2.** Từ $3(ab+bc+ca) \le (a+b+c)^2 = 1$, suy ra
$$P \le \frac{1}{a+3} + \frac{1}{b+3} + \frac{1}{c+3} - 1.$$
Với mọi $x \in (0;\; 1)$, ta có $\dfrac{1}{x+3} \le \dfrac{33-9x}{100} \Leftrightarrow -(3x-1)^2 \le 0$ (luôn đúng, dấu bằng khi $x = \dfrac{1}{3}$). Cộng theo vế với $x = a, b, c$:
$$P \le \frac{99 - 9(a+b+c)}{100} - 1 = -\frac{1}{10}.$$
Vậy $\max P = -\dfrac{1}{10}$ khi $a = b = c = \dfrac{1}{3}$.

*Nhận xét:* Tuyên dương các bạn có lời giải tốt đến từ Hưng Yên, Hà Nội, Quảng Trị, Hà Tĩnh và Tây Ninh.

---

### Bài T4/517 *(Nguyễn Thanh Hồng)*

**Đề bài.** *Cho hình thoi $ABCD$ có $\widehat{BAD} = 60^\circ$ (bản in ghi $\widehat{BAC} = 60^\circ$). Gọi $M$ là điểm nằm trên cạnh $BC$ ($M$ không trùng $B, C$), đường thẳng $AM$ cắt $CD$ tại $N$ và $E$ là giao điểm của $DM$ và $BN$. Chứng minh đường thẳng $BC$ tiếp xúc với đường tròn ngoại tiếp tam giác $CEN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/t4-517.svg' | relative_url }}" alt="Hình vẽ giải bài T4/517">
  <figcaption>Hình vẽ bài T4/517</figcaption>
</figure>

**Lời giải.** Do $AD \parallel BC$ nên $\widehat{DAM} = \widehat{AMB}$, và do $ABCD$ là hình thoi nên $\widehat{ADN} = \widehat{ABM}$. Suy ra $\Delta ADN \sim \Delta MBA$ (g.g), nên $\dfrac{AD}{MB} = \dfrac{DN}{AB}$.

Vì $\Delta ABD$ đều nên $AD = AB = BD$, suy ra $\dfrac{BD}{BM} = \dfrac{DN}{DB}$. Lại có $\Delta BCD$ đều nên $\widehat{BDN} = \widehat{DBM}$, suy ra $\Delta DBM \sim \Delta NDB$ (c.g.c), dẫn đến $\widehat{BDM} = \widehat{DNB}$.

Từ đó $\Delta BDE \sim \Delta BND$ (g.g), suy ra $\dfrac{BD}{BN} = \dfrac{BE}{BD}$, hay $\dfrac{BC}{BN} = \dfrac{BE}{BC}$ (do $BC = BD$). Do đó $\Delta BCE \sim \Delta BNC$ (c.g.c), suy ra $\widehat{BCE} = \widehat{CNB}$. Vậy $BC$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $NCE$.

*Nhận xét:* Hai bạn có lời giải đúng là Ngô Thị An Bình (Nghệ An) và Nguyễn Anh Thư (Sóc Trăng).

---

### Bài T5/517 *(Như Hoàng)*

**Đề bài.** *Giải phương trình $8x^2 - 11x + 1 = (1-x)\sqrt{4x^2-6x+5} \quad (1)$.*

**Lời giải.**

**Cách 1.** Bình phương hai vế phương trình $(1)$:
$$(8x^2-11x+1)^2 = (1-x)^2(4x^2-6x+5) \Leftrightarrow 60x^4 - 162x^3 + 116x^2 - 6x - 4 = 0$$
$$\Leftrightarrow 2(5x^2-6x-1)(6x^2-9x+2) = 0 \Leftrightarrow \left[\begin{aligned} & x = \frac{3 \pm \sqrt{14}}{5} \\ & x = \frac{9 \pm \sqrt{33}}{12}. \end{aligned}\right.$$
Thử lại vào $(1)$, tập nghiệm là $S = \left\{\dfrac{3-\sqrt{14}}{5};\; \dfrac{9+\sqrt{33}}{12}\right\}$.

**Cách 2.** Viết lại $(1)$ thành phương trình bậc hai theo $t = \sqrt{4x^2-6x+5}$:
$$-t^2 + (x-1)t + 12x^2 - 17x + 6 = 0 \quad (2).$$
Có $\Delta = (x-1)^2 + 4(12x^2-17x+6) = (7x-5)^2$, suy ra
$$\left[\begin{aligned} & \sqrt{4x^2-6x+5} = -3x + 2 \quad (3) \\ & \sqrt{4x^2-6x+5} = 4x - 3 \quad (4). \end{aligned}\right.$$
Giải $(3)$ và $(4)$ thu được hai nghiệm $\dfrac{3-\sqrt{14}}{5}$ và $\dfrac{9+\sqrt{33}}{12}$.

*Nhận xét:* Nhiều bạn đọc giải đúng đến từ Hải Phòng, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị và Sóc Trăng.

---

### Bài T6/517 *(Trần Hữu Nam)*

**Đề bài.** *Cho $x, y, z, t$ là các số thực thỏa mãn $x^2+y^2+z^2+t^2 \le 2$. Tìm giá trị lớn nhất của biểu thức*
$$P(x, y, z, t) = (x+3y)^2 + (z+3t)^2 + (x+y+z)^2 + (x+z+t)^2.$$

**Lời giải.**

*Bổ đề:* Với các số thực dương $a_1, \dots, a_n$ và các số thực $x_1, \dots, x_n$, theo bất đẳng thức Bunyakovsky ta có:
$$(a_1 + \dots + a_n)(a_1x_1^2 + \dots + a_nx_n^2) \ge (a_1x_1 + \dots + a_nx_n)^2.$$

Với hai số dương $a, b$ tùy ý, áp dụng bổ đề cho từng bình phương:
$$(x+3y)^2 \le (a+3b)\left(\frac{x^2}{a} + \frac{3y^2}{b}\right), \quad (z+3t)^2 \le (a+3b)\left(\frac{z^2}{a} + \frac{3t^2}{b}\right),$$
$$(x+y+z)^2 \le (2a+b)\left(\frac{x^2}{a} + \frac{y^2}{b} + \frac{z^2}{a}\right), \quad (x+z+t)^2 \le (2a+b)\left(\frac{x^2}{a} + \frac{z^2}{a} + \frac{t^2}{b}\right).$$
Cộng vế theo vế thu được:
$$P(x, y, z, t) \le \frac{5a+5b}{a}(x^2+z^2) + \frac{5a+10b}{b}(y^2+t^2).$$
Chọn $a, b > 0$ sao cho $\dfrac{5a+5b}{a} = \dfrac{5a+10b}{b} \Leftrightarrow a^2 + ab - b^2 = 0$. Chọn $b = 1 \Rightarrow a = \dfrac{\sqrt{5}-1}{2}$. Khi đó:
$$P(x, y, z, t) \le \frac{5(3+\sqrt{5})}{2}(x^2+y^2+z^2+t^2) \le 5(3+\sqrt{5}).$$
Dấu bằng xảy ra khi $\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{a} = \dfrac{t}{b}$ và $x^2+y^2+z^2+t^2 = 2$, tức là
$$\left(x = z = \sqrt{\frac{5-\sqrt{5}}{10}},\; y = t = \sqrt{\frac{5+\sqrt{5}}{10}}\right) \quad \text{hoặc} \quad \left(x = z = -\sqrt{\frac{5-\sqrt{5}}{10}},\; y = t = -\sqrt{\frac{5+\sqrt{5}}{10}}\right).$$

*Nhận xét:* Các bạn có lời giải đúng đến từ Hà Nội, Lâm Đồng, Đồng Tháp và Sóc Trăng.

---

### Bài T7/517 *(Tạ Duy Phượng)*

**Đề bài.** *Tìm tất cả các số thực $x$ sao cho $\left\{ \dfrac{2x^2-5x+2}{x^2-x+1} \right\} = \dfrac{1}{2} \quad (1)$, trong đó $\{a\}$ là phần lẻ của số thực $a$.*

**Lời giải.** Theo định nghĩa $\{a\} = a - [a]$ và $a - 1 < [a] \le a$, phương trình $(1)$ tương đương với
$$\left[\frac{2x^2-5x+2}{x^2-x+1}\right] = \frac{2x^2-5x+2}{x^2-x+1} - \frac{1}{2} = \frac{3x^2-9x+3}{2(x^2-x+1)},$$
tức là $y = \dfrac{3x^2-9x+3}{2(x^2-x+1)} \in \mathbb{Z}$ và $y \le \dfrac{2x^2-5x+2}{x^2-x+1} < y + 1$.

Bất đẳng thức kép tương đương $0 \le \dfrac{1}{2} < 1$ (luôn đúng với mọi $x \in \mathbb{R}$ vì $x^2-x+1 > 0$). Do đó bài toán quy về tìm $x \in \mathbb{R}$ sao cho $y = \dfrac{3x^2-9x+3}{2(x^2-x+1)} \in \mathbb{Z}$, tức phương trình $(3-2y)x^2 - (9-2y)x + (3-2y) = 0$ có nghiệm thực:
$$\Delta = (9-2y)^2 - 4(3-2y)^2 = -3(4y^2 - 4y - 15) \ge 0 \Leftrightarrow -\frac{3}{2} \le y \le \frac{5}{2}.$$
Vì $y \in \mathbb{Z}$ nên $y \in \{-1,\; 0,\; 1,\; 2\}$. Thay lần lượt từng giá trị của $y$:
- $y = -1 \Rightarrow 5x^2 - 11x + 5 = 0 \Leftrightarrow x_{1,2} = \dfrac{11 \pm \sqrt{21}}{10}$.
- $y = 0 \Rightarrow x^2 - 3x + 1 = 0 \Leftrightarrow x_{3,4} = \dfrac{3 \pm \sqrt{5}}{2}$.
- $y = 1 \Rightarrow x^2 - 7x + 1 = 0 \Leftrightarrow x_{5,6} = \dfrac{7 \pm 3\sqrt{5}}{2}$.
- $y = 2 \Rightarrow x^2 + 5x + 1 = 0 \Leftrightarrow x_{7,8} = \dfrac{-5 \pm \sqrt{21}}{2}$.

Vậy phương trình có $8$ nghiệm như trên.

*Nhận xét:* Bài toán quy về dạng cơ bản $[f(x)] = g(x)$. Nhiều bạn đọc giải đúng đến từ Bà Rịa – Vũng Tàu, Bình Định, Cần Thơ, Hà Nội, Quảng Bình và Sóc Trăng.

---

### Bài T8/517 *(Hồ Quang Vinh)*

**Đề bài.** *Cho tứ giác lồi $ABCD$ có hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Gọi $M, N, P, Q$ lần lượt là hình chiếu vuông góc của $O$ trên $AB, BC, CD, DA$. Chứng minh $AC \perp BD$ khi và chỉ khi*
$$\frac{1}{OM^2} + \frac{1}{OP^2} = \frac{1}{ON^2} + \frac{1}{OQ^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/t8-517.svg' | relative_url }}" alt="Hình vẽ giải bài T8/517">
  <figcaption>Hình vẽ bài T8/517</figcaption>
</figure>

**Lời giải.** Đặt $OA = a,\; OB = b,\; OC = c,\; OD = d$ và $\widehat{AOB} = \alpha$. Trong $\Delta OAB$, theo định lý côsin $AB^2 = a^2+b^2-2ab\cos\alpha$ và diện tích $S_{OAB} = \dfrac{1}{2}OM \cdot AB = \dfrac{1}{2}ab\sin\alpha$, suy ra:
$$\frac{1}{OM^2} = \frac{AB^2}{a^2b^2\sin^2\alpha} = \frac{1}{\sin^2\alpha}\left(\frac{1}{a^2} + \frac{1}{b^2} - \frac{2\cos\alpha}{ab}\right).$$
Vì $\widehat{COD} = \alpha$ và $\widehat{BOC} = \widehat{AOD} = 180^\circ - \alpha$, tương tự ta có:
$$\frac{1}{ON^2} = \frac{1}{\sin^2\alpha}\left(\frac{1}{b^2} + \frac{1}{c^2} + \frac{2\cos\alpha}{bc}\right), \quad \frac{1}{OP^2} = \frac{1}{\sin^2\alpha}\left(\frac{1}{c^2} + \frac{1}{d^2} - \frac{2\cos\alpha}{cd}\right),$$
$$\frac{1}{OQ^2} = \frac{1}{\sin^2\alpha}\left(\frac{1}{d^2} + \frac{1}{a^2} + \frac{2\cos\alpha}{da}\right).$$
Suy ra:
$$\frac{1}{OM^2} + \frac{1}{OP^2} = \frac{1}{ON^2} + \frac{1}{OQ^2} \Leftrightarrow \left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{cd} + \frac{1}{da}\right)\cos\alpha = 0 \Leftrightarrow \cos\alpha = 0 \Leftrightarrow \alpha = 90^\circ \Leftrightarrow AC \perp BD.$$

*Nhận xét:* Tất cả các lời giải gửi về đều đúng; tuyên dương các bạn đến từ Hà Nội, Hưng Yên, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Quảng Nam, Lâm Đồng và Bình Định.

---

### Bài T9/517 *(Nguyễn Minh Đức)*

**Đề bài.** *Cho $a, b, c$ là các số thực dương thỏa mãn $a+b+c = 3$. Tìm giá trị nhỏ nhất của*
$$P = \frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{6abc}{ab+bc+ca}.$$

**Lời giải.** Ta có:
$$3(ab+bc+ca) = (a+b+c)(ab+bc+ca) = (a+b)(b+c)(c+a) + abc$$
$$= (a+b)(b+c)(c+a) + \sqrt{ab}\cdot\sqrt{bc}\cdot\sqrt{ca} \le (a+b)(b+c)(c+a) + \frac{a+b}{2}\cdot\frac{b+c}{2}\cdot\frac{c+a}{2} = \frac{9}{8}(a+b)(b+c)(c+a).$$
Suy ra $\dfrac{(a+b)(b+c)(c+a)}{ab+bc+ca} \ge \dfrac{8}{3}$.

Áp dụng bất đẳng thức AM–GM cho $4$ số dương:
$$P + 3 = \frac{a+b}{b} + \frac{b+c}{c} + \frac{c+a}{a} + \frac{6abc}{ab+bc+ca} \ge 4\sqrt[4]{\frac{6(a+b)(b+c)(c+a)}{ab+bc+ca}} \ge 4\sqrt[4]{6 \cdot \frac{8}{3}} = 8.$$
Suy ra $P \ge 5$, dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$. Vậy $\min P = 5$.

*Nhận xét:* Nhiều bạn giải đúng đến từ Hà Nội, Hưng Yên, Lâm Đồng, Đồng Tháp, Bình Định và Tây Ninh.

---

### Bài T10/517 *(Đặng Hùng Thắng)*

**Đề bài.** *Cho $p$ là số nguyên tố và $k$ là số nguyên dương. Tìm tất cả các cặp $(p, k)$ sao cho*
$$k! = (p^3 - 1)(p^3 - p)(p^3 - p^2).$$

**Lời giải.** *(Dựa theo ý của bạn Nguyễn Anh Đức và Lê Mỹ Duyên, THPT chuyên Võ Nguyên Giáp, Quảng Bình.)*

- Xét $p = 2$: $k! = 7 \cdot 6 \cdot 4 = 168$, không chia hết cho $5$, mà $5! = 120 < 168$ nên vô nghiệm.
- Xét $p \ge 3$: Phân tích vế phải thành $k! = p^3(p-1)^3(p+1)(p^2+p+1)$. Do đó $v_p(k!) = 3$. Theo công thức Legendre, $v_p(k!) = \sum_{i=1}^n \left[\dfrac{k}{p^i}\right]$ với $p^n \le k < p^{n+1}$. Nếu $n \ge 2$ thì $k \ge p^2 \ge 3p$; nếu $n = 1$ thì $\left[\dfrac{k}{p}\right] = 3 \Rightarrow k \ge 3p$.

Vì $k \ge 3p > 2(p+1)$ (với $p \ge 3$) nên $k!$ chia hết cho $(p+1)^2$, suy ra $p^3(p-1)^3(p^2+p+1)$ chia hết cho $p+1$. Do $\gcd(p^2+p+1,\; p+1) = 1$, ta được $p^3(p-1)^3 \equiv 0 \pmod{p+1}$. Mà $p \equiv -1$ và $p-1 \equiv -2 \pmod{p+1}$, nên
$$p^3(p-1)^3 \equiv (-1)^3(-2)^3 = 8 \equiv 0 \pmod{p+1} \Rightarrow (p+1) \mid 8 \Rightarrow p \in \{3,\; 7\}.$$
- Với $p = 3$: $k! = 11232$, không chia hết cho $5$ (vô nghiệm).
- Với $p = 7$: $k! = 2^4 \cdot 3^4 \cdot 7^3 \cdot 19$, không chia hết cho $5$ (vô nghiệm).

Vậy không tồn tại cặp $(p, k)$ nào thỏa mãn đề bài.

*Nhận xét:* Có 7/8 bạn gửi lời giải đúng.

---

### Bài T11/517 *(Nguyễn Văn Mậu)*

**Đề bài.** *Tìm tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f\bigl(2f(a) + f(b)\bigr) = 2a + b - 4 \quad (1),\; \forall a, b \in \mathbb{Z}$.*

**Lời giải.** Thay $b = 4$ vào $(1)$ được $f\bigl(2f(a) + f(4)\bigr) = 2a,\; \forall a \in \mathbb{Z} \quad (2)$.

Nếu $f(a_1) = f(a_2)$ thì theo $(2)$: $2a_1 = f\bigl(2f(a_1) + f(4)\bigr) = f\bigl(2f(a_2) + f(4)\bigr) = 2a_2 \Rightarrow a_1 = a_2$, nên $f$ đơn ánh trên $\mathbb{Z}$.

Nhận thấy $2a + b - 4 = 2(a-1) + (b+2) - 4$, nên từ $(1)$ suy ra $f\bigl(2f(a)+f(b)\bigr) = f\bigl(2f(a-1)+f(b+2)\bigr)$. Do $f$ đơn ánh:
$$2f(a) + f(b) = 2f(a-1) + f(b+2), \quad \forall a, b \in \mathbb{Z} \quad (4).$$
Chọn $b = a-2$ trong $(4)$ được $f(a) - f(a-1) = f(a-1) - f(a-2),\; \forall a \in \mathbb{Z}$. Suy ra dãy $\{f(a)\}$ là cấp số cộng, tức $f(a) = pa + q$ với $p, q \in \mathbb{Z}$.

Thay vào $(1)$:
$$\bigl(2(pa+q) + (pb+q)\bigr)p + q = 2a + b - 4 \Leftrightarrow 2(p^2-1)a + (p^2-1)b + 3pq + q + 4 = 0, \quad \forall a, b \in \mathbb{Z}.$$
Suy ra $\begin{cases} p^2 - 1 = 0 \\ 3pq + q + 4 = 0 \end{cases} \Leftrightarrow (p, q) = (1, -1)$ hoặc $(p, q) = (-1, 2)$.

Vậy có hai hàm số thỏa mãn: $f(x) = x - 1$ và $f(x) = -x + 2$ ($\forall x \in \mathbb{Z}$).

*Nhận xét:* Tòa soạn ghi nhận các bạn giải đúng đến từ Bà Rịa – Vũng Tàu, Bình Định, Hà Nội, Thừa Thiên Huế, Lâm Đồng, Quảng Bình và Sóc Trăng.

---

### Bài T12/517 *(Nguyễn Minh Hà)*

**Đề bài.** *Cho tam giác $ABC$ có $B, C$ cố định thuộc đường tròn $(O)$, điểm $A$ thay đổi trên $(O)$. Ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $(C_1), (C_2), (C_3)$ lần lượt là các đường tròn đường kính $AB, BC, CA$. $AH$ cắt $(C_2)$ tại $M \in AH$, $BH$ cắt $(C_3)$ tại $N \in BH$, $CH$ cắt $(C_1)$ tại $P \in CH$. $AN$ cắt $(C_1)$ tại $S \neq A$, $AP$ cắt $(C_3)$ tại $T \neq A$. Đường thẳng $NP$ cắt $(C_1)$ tại $X \neq P$, cắt $(C_3)$ tại $Y \neq N$; $XS \cap YT = Z$. Đường thẳng qua $A$ vuông góc với $NP$ cắt $(C_1)$ tại $J$, cắt $(C_3)$ tại $L$.*
- *a) Đường tròn tâm $A$ bán kính $AN$ cắt $(C_1)$ tại $V$, cắt $(C_3)$ tại $U$. Chứng minh $V, N, J$ thẳng hàng và $U, P, L$ thẳng hàng.*
- *b) Chứng minh tâm đường tròn nội tiếp tam giác $XYZ$ là điểm cố định khi $A$ thay đổi trên $(O)$.*

**Lời giải.** Ta dùng bổ đề sau *(của bạn Nguyễn Anh Đức)*:

*Bổ đề.* Cho tam giác nhọn $ABC$, đường cao $CF$, $M$ là trung điểm $BC$. $R$ là giao điểm của đoạn $CF$ và đường tròn đường kính $AB$; $S$ là giao điểm thứ hai của $AR$ và đường tròn đường kính $AC$. Khi đó $MR = MS$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/t12-517-bode.svg' | relative_url }}" alt="Hình vẽ Bổ đề bài T12/517">
  <figcaption>Hình vẽ Bổ đề bài T12/517</figcaption>
</figure>

*Chứng minh bổ đề.* Gọi $H$ là hình chiếu của $M$ trên $RS$. Dễ thấy $BR \perp RS$ và $CS \perp RS$, nên $MH \parallel CS \parallel BR$. Vì $M$ là trung điểm $BC$, theo định lý Thales $H$ là trung điểm $RS$, suy ra $MR = MS$.

*Trở lại bài toán T12/517:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/t12-517-main.svg' | relative_url }}" alt="Hình vẽ chính bài T12/517">
  <figcaption>Hình vẽ chính bài T12/517</figcaption>
</figure>

a) Ta có $\widehat{ANC} = \widehat{APB} = 90^\circ$, $NE \perp AC,\; PF \perp AB$ và $B, C, E, F$ đồng viên. Suy ra $AN^2 = \overline{AC}\cdot\overline{AE} = \overline{AB}\cdot\overline{AF} = AP^2$, tức $\Delta ANP$ cân tại $A$. Kết hợp $AJ \perp NP$, suy ra $J$ là điểm chính giữa cung $\widehat{PS}$ không chứa $A$ của $(C_1)$. Do đó:
$$(VN, VP) \equiv \frac{1}{2}(\overrightarrow{AN}, \overrightarrow{AP}) \equiv (AJ, AP) \equiv (NJ, VP) \pmod{\pi},$$
suy ra $V, N, J$ thẳng hàng. Tương tự $U, P, L$ thẳng hàng.

b) Gọi $I$ là trung điểm $BC$. Dễ thấy $\Delta XNS \sim \Delta ANP$, mà $\Delta ANP$ cân tại $A$ nên $\Delta XNS$ cân tại $X$. Theo phần a), $J$ là điểm chính giữa cung $\widehat{PS}$ của $(C_1)$, nên $XJ$ vừa là phân giác góc $\widehat{YXZ}$ vừa là trung trực đoạn $NS$. Mặt khác, theo bổ đề trên, $IN = IS$, nên phân giác góc $\widehat{YXZ}$ đi qua $I$. Tương tự phân giác góc $\widehat{XYZ}$ đi qua $I$. Vậy tâm đường tròn nội tiếp $\Delta XYZ$ là điểm cố định $I$ (trung điểm $BC$).

*Nhận xét:* Có 7 bạn tham gia giải đến từ Bắc Ninh, Hà Nội, Quảng Bình, Thừa Thiên Huế, Bình Định và Sóc Trăng.

---

### Bài L1/517 *(Đinh Thị Thái Quỳnh)*

**Đề bài.** *Một vật dao động điều hòa với chu kì $T$ và biên độ $A = 10\text{ cm}$. Tại thời điểm $t = t_1$ vật có li độ $x_1 = 5\text{ cm}$ và tốc độ $v_1$. Đến thời điểm $t_2 = t_1 + \dfrac{T}{4}$ vật có vận tốc $v_2 = 5\sqrt{3}\text{ cm/s}$. Xác định $v_1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/l1-517.svg' | relative_url }}" alt="Giản đồ vòng tròn lượng giác bài L1/517">
  <figcaption>Giản đồ bài L1/517</figcaption>
</figure>

**Lời giải.** Áp dụng công thức độc lập thời gian $x^2 + \left(\dfrac{v}{\omega}\right)^2 = A^2 \quad (1)$. Từ giản đồ vòng tròn: tại $t_1$ có $x_1 = 5\text{ cm} = \dfrac{A}{2}$, nên tại $t_2 = t_1 + \dfrac{T}{4}$ ta có $x_2 = \pm \dfrac{A\sqrt{3}}{2} = \pm 5\sqrt{3}\text{ cm}$.

Thay vào $(1)$:
$$25 + \frac{v_1^2}{\omega^2} = 100 \quad (2), \qquad 75 + \frac{75}{\omega^2} = 100 \quad (3).$$
Từ $(3)$ suy ra $\omega^2 = 3\;(\text{rad/s})^2$. Thay vào $(2)$ tìm được $v_1 = 15\text{ cm/s}$.

*Nhận xét:* Chúc mừng các bạn giải đúng đến từ Hưng Yên, Thừa Thiên Huế, Đồng Tháp và Hà Nội.

---

### Bài L2/517 *(Nguyễn Xuân Quang)*

**Đề bài.** *Có ba dụng cụ gồm điện trở thuần $R = 30\;\Omega$, cuộn cảm thuần $L$ và tụ điện $C$. Đặt điện áp xoay chiều $u = U_0\cos(\omega t + \varphi)$ (V) lần lượt vào đoạn mạch nối tiếp chứa $R, L$ và chứa $R, C$ thì cường độ dòng điện là $i_1 = 6\cos\!\left(\omega t + \dfrac{\pi}{7}\right)$ (A) và $i_2 = 6\cos\!\left(\omega t + \dfrac{10\pi}{21}\right)$ (A). Đặt điện áp trên vào đoạn mạch $R, L, C$ mắc nối tiếp thì công suất tiêu thụ bằng bao nhiêu?*

**Lời giải.** Vì cường độ dòng điện hiệu dụng hai trường hợp bằng nhau nên $Z_1 = Z_2 \Rightarrow Z_L = Z_C$. Do đó trong mạch $RL$ dòng điện chậm pha hơn $u$ một góc $\varphi_0$, còn trong mạch $RC$ dòng điện nhanh pha hơn $u$ đúng góc $\varphi_0$:
$$\varphi_0 = \frac{1}{2}\left(\frac{10\pi}{21} - \frac{\pi}{7}\right) = \frac{\pi}{6} \Rightarrow \tan\frac{\pi}{6} = \frac{Z_L}{R} \Rightarrow Z_L = \frac{30}{\sqrt{3}} = 10\sqrt{3}\;(\Omega).$$
Hiệu điện thế hiệu dụng của nguồn là:
$$U = I \cdot Z_{RL} = \frac{6}{\sqrt{2}}\sqrt{30^2 + (10\sqrt{3})^2} = 60\sqrt{6}\;\text{V}.$$
Khi cả 3 phần tử mắc nối tiếp, $Z_L = Z_C$ nên xảy ra cộng hưởng:
$$P = \frac{U^2}{R} = \frac{3600 \cdot 6}{30} = 720\;\text{W}.$$

*Nhận xét:* Chỉ có bạn Đặng Duy Hậu (11A1, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên) giải đúng bài này.

---

### Đính chính (THTT số 520, tháng 10/2020)

1. Trong mục *Đề ra kỳ này* số 520, bài T1/520 in trùng với bài T1/517. Tòa soạn thay bằng **Bài T1/520 mới** *(Phùng Chí Tự, GV THCS Phương Liệt, Thanh Xuân, Hà Nội)*: *Tìm tất cả các số tự nhiên $n$ sao cho $2^8 + 2^{11} + 2^n$ là số chính phương.*
2. Trong **Bài T10/520**, công thức truy hồi xin sửa thành:
$$u_n = 4u_{n-1} + 3n^3 - 12n^2 + 12n - 4.$$
