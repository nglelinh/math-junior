---
layout: thtt_article
title: "Giải bài kỳ trước (Số 572)"
slug: "giai-bai-ky-truoc-572"
section: "Giải bài kỳ trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 576
month: 6
year: 2025
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/576/giai-bai-ky-truoc-572/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/572.** *Cho $x, y$ là hai số nguyên thỏa mãn $6x^2 - 3y^2 - 4xy + 5x - y + 1 = 0$. Chứng tỏ rằng $5x + y + 2$ là một số chính phương.*

**Lời giải.** Đề bài yêu cầu chỉ ra $5x + y + 2$ là một số chính phương, trong đó $5x + y + 2$ là một biểu thức bậc nhất của $x$ và $y$, vì thế ta tìm cách phân tích một vế của đẳng thức ở giả thiết thành tích của hai biểu thức bậc nhất của $x$ và $y$, còn vế kia là một số chính phương (biểu thức bậc hai đơn giản). Biến đổi như sau:

$$\begin{aligned}
y^2 &= 4x^2 - 4xy + 2(x^2 - y^2) + 5x - y + 1 \\
    &= 2x(2x - 2y) + (2x - 2y)(x + y) + 5x - y + 1 \\
    &= (2x - 2y)(3x + y) + 2x - 2y + 3x + y + 1 \\
    &= (2x - 2y)(3x + y + 1) + 3x + y + 1 \\
    &= (3x + y + 1)(2x - 2y + 1),
\end{aligned}$$

tức là $y^2 = (3x + y + 1)(2x - 2y + 1)$ $(1)$.

Xét ước số chung $a > 0$ của hai thừa số ở vế phải của $(1)$. Giả sử $3x + y + 1 = ab$ và $2x - 2y + 1 = ac$ với $a, b, c$ là các số nguyên mà $(b, c) = 1$ thì có $6x + 2y + 2 = 2ab$ và $6x - 6y + 3 = 3ac$. Trừ theo từng vế của hai đẳng thức này được $8y - 1 = a(2b - 3c)$, suy ra $a$ là ước số của $8y - 1$. Mặt khác từ $(1)$ có $y^2 = a^2bc$ nên $a^2$ là ước số của $y^2$, do đó $a$ là ước số của $y$. Từ đó và do $a$ là ước số của $8y - 1$ suy ra $a = 1$, dẫn đến $3x + y + 1 = b$ và $2x - 2y + 1 = c$, còn $y^2 = bc > 0$ với $(b, c) = 1$.

Nếu phân tích $b$ và $c$ thành tích các số nguyên tố thì do $(b, c) = 1$ nên $b, c$ không có ước số nguyên tố chung, từ $y^2 = bc$ thì mỗi ước số nguyên tố trong sự phân tích ra thừa số nguyên tố của $b$ và $c$ đều có số mũ chẵn, tức là $b = m^2$ và $c = n^2$, hoặc $b = -m^2$ và $c = -n^2$. Trong cả hai trường hợp thì $y^2 = bc = m^2n^2$ nên $y = mn$ hoặc $y = -mn$.

Ta thấy $5x + y + 2 = 3x + y + 1 + 2x - 2y + 1 + 2y = b + c + 2y$.

- Với $3x + y + 1 = b = m^2$ và $2x - 2y + 1 = c = n^2$ thì $5x + y + 2 = b + c + 2y = m^2 + n^2 + 2mn = (m + n)^2$ khi $y = mn$, hoặc $5x + y + 2 = b + c + 2y = m^2 + n^2 - 2mn = (m - n)^2$ khi $y = -mn$, lúc đó $5x + y + 2$ là số chính phương, thỏa mãn đề bài.
- Với $3x + y + 1 = -m^2$ và $2x - 2y + 1 = -n^2$ thì trừ theo từng vế của hai đẳng thức này được $x = n^2 - m^2 - 3y$. Nếu $y = mn$ thì có $x = n^2 - m^2 - 3mn$, từ đó và $2y = 2mn$ có $-n^2 = 2x - 2y + 1 = 2n^2 - 2m^2 - 8mn + 1$, hay là $3n^2 + 1 = 8mn + 2m^2$ $(2)$. Vế phải của $(2)$ có dạng $8k + 2$ nếu $m = 2r + 1$ và có dạng $8k$ nếu $m = 2r$. Xét vế trái của $(2)$ thì $n$ phải là số lẻ, đặt $n = 2t + 1$ thì $3n^2 + 1 = 3(2t + 1)^2 + 1 = 12t(t + 1) + 4$ có dạng $8k + 4$ (do $t(t + 1)$ là số chẵn), như thế đẳng thức $(2)$ không có nghiệm nguyên. Khi $y = -mn$ thì ta có $3n^2 + 1 = -8mn + 2m^2$, lập luận tương tự như trên, đẳng thức này không có nghiệm nguyên.

*Nhận xét.* Ta có thể chỉ ra rằng tồn tại các cặp số nguyên $x, y$ sao cho $5x + y + 2$ là số chính phương bằng cách biến đổi như sau. Khi trừ theo từng vế của hai đẳng thức $3x + y + 1 = m^2$ và $2x - 2y + 1 = n^2$ được $x = m^2 - n^2 - 3y$. Nếu $y = -mn$ thì có $x = m^2 - n^2 + 3mn$, từ đó $n^2 = 2x - 2y + 1 = 2m^2 - 2n^2 + 8mn + 1$, hay $2(m + 2n)^2 = 11n^2 - 1$ $(3)$. Đặt $n = 2t + 1$ thì $(m + 2n)^2 = 22t(t + 1) + 5$ $(4)$. Chọn $t = 1$ thì $n = 3$ và $(4)$ trở thành $(m + 6)^2 = 49 = 7^2$, suy ra $m = 1$ (cho $x = 1, y = -3$, $5x + y + 2 = 4 = 2^2$) hoặc $m = -13$ (cho $x = 43, y = 39$, $5x + y + 2 = 256 = 16^2$). Bài toán này khó nên không có bạn nào gửi bài giải về Tòa soạn.

*Nguyễn Việt Hải*

---

**Bài T2/572.** *Cho $a, b$ là các số nguyên và $p$ là số nguyên tố lẻ thỏa mãn $a^2 + b^2 \vdots p^4$ và $a(a^2 + 16ab + b^2) \vdots p^4$. Chứng minh rằng $a(a^9 + b^9) \vdots p^{20}$.*

**Lời giải.** Ta có:

$$16b(a^2 + b^2) - a(a^2 + 16ab + b^2) = 16b^3 - a(a^2 + b^2).$$

Mà $a^2 + b^2 \vdots p^4$ và $a(a^2 + 16ab + b^2) \vdots p^4$ (giả thiết), do đó $16b^3 \vdots p^4$, mà $p$ là số nguyên tố lẻ nên $b^3 \vdots p^4$, suy ra $b \vdots p$. Đặt $b = pt$ ($t \in \mathbb{Z}$). Nếu $t \not\vdots p$ ta có $b^3 = (tp)^3 = t^3p^3 \vdots p^4$, suy ra $t^3 \vdots p$ (vô lí). Vậy $t \vdots p$, suy ra $b \vdots p^2$, suy ra $b^2 \vdots p^4$ và $b^9 \vdots p^{18}$.

Ta có $a^2 + b^2 \vdots p^4$ và $b^2 \vdots p^4$, suy ra $a^2 \vdots p^4$ hay $a \vdots p^2$ nên suy ra $a^9 \vdots p^{18}$. Vì $a^9 \vdots p^{18}$, $b^9 \vdots p^{18}$ suy ra $a^9 + b^9 \vdots p^{18}$. Mà $a \vdots p^2$ nên $a(a^9 + b^9) \vdots p^{20}$.

*Nhận xét.* Bài này có nhiều cách chứng minh khác nhau; một số bạn ở Nghệ An, Hà Nội và Cộng hòa Áo có cách giải đúng và ngắn gọn.

*Trần Thị Kim Thanh*

---

**Bài T3/572.** *Chứng minh rằng*

$$P = \sqrt{1 + \sqrt{2 + \sqrt{3 + \sqrt{\dots + \sqrt{n}}}}}$$

*luôn là số vô tỷ với mọi $n$ là số tự nhiên lớn hơn $1$.*

**Lời giải.** Trước hết ta cần một bổ đề: *Nếu $n$ là số tự nhiên sao cho $\sqrt{n}$ là số hữu tỷ thì $n$ là số chính phương.* Thật vậy, giả sử $\sqrt{n} = \dfrac{a}{b}$ với $a, b \in \mathbb{N}$, $b > 0$, $(a, b) = 1$. Vì $(a, b) = 1$ và $n = \dfrac{a^2}{b^2} \in \mathbb{N}$ nên $a^2 \vdots b^2 \Rightarrow a \vdots b \Rightarrow b = 1$. Do đó $n = a^2$ là số chính phương. Bổ đề được chứng minh.

Trở lại bài toán, ta sử dụng phương pháp phản chứng. Giả sử tồn tại số tự nhiên $n > 1$ sao cho $P = \sqrt{1 + \sqrt{2 + \sqrt{3 + \sqrt{\dots + \sqrt{n}}}}} \in \mathbb{Q}$. Thế thì:

$$P^2 = 1 + \sqrt{2 + \sqrt{3 + \sqrt{\dots + \sqrt{n}}}} \in \mathbb{Q} \Rightarrow 2 + \sqrt{3 + \sqrt{\dots + \sqrt{n}}} = (P^2 - 1)^2 \in \mathbb{Q} \Rightarrow \sqrt{3 + \sqrt{\dots + \sqrt{n}}} \in \mathbb{Q}.$$

Cứ tiếp tục suy luận như trên, ta sẽ được:

$$\sqrt{n - 1 + \sqrt{n}} \in \mathbb{Q} \Rightarrow n - 1 + \sqrt{n} \in \mathbb{Q} \Rightarrow \sqrt{n} \in \mathbb{Q}.$$

Theo bổ đề, ta có $n$ là số chính phương. Đặt $n = a^2$ với $a$ là số tự nhiên lớn hơn $1$. Ta có $n - 1 + \sqrt{n} = a^2 + a - 1 \in \mathbb{N}$, $\sqrt{a^2 + a - 1} \in \mathbb{Q}$, lại theo bổ đề phải có $a^2 + a - 1$ là số chính phương. Mặt khác, dễ thấy với $a$ là số tự nhiên lớn hơn $1$ thì $a^2 < a^2 + a - 1 < (a + 1)^2$ nên $a^2 + a - 1$ không thể là số chính phương. Giả thiết $P \in \mathbb{Q}$ dẫn tới mâu thuẫn. Vậy $P$ luôn là số vô tỷ với mọi $n$ là số tự nhiên lớn hơn $1$.

*Nhận xét.* Điều then chốt của kết quả là chứng minh: nếu $n \in \mathbb{N}$ sao cho $\sqrt{n} \in \mathbb{Q}$ thì $n$ là số chính phương, và nếu $a > 1$ thì $a^2 + a - 1$ không thể là số chính phương. Nói chung, muốn chứng minh một số $P$ vô tỷ ta thường dùng phương pháp phản chứng. (Tuyên dương các bạn ở Hà Nội và Cộng hòa Áo có bài giải tốt).

*Nguyễn Anh Dũng*

---

**Bài T4/572.** *Cho hai đường tròn $(O_1)$, $(O_2)$ cắt nhau tại $A$ và $B$. Một đường thẳng qua $A$ cắt $(O_1)$, $(O_2)$ lần lượt tại $C$ và $D$. Trên các cung $\wideparen{BC}$, $\wideparen{BD}$ (không chứa $A$) của $(O_1)$ và $(O_2)$, ta lần lượt lấy các điểm $M, N$ sao cho $\widehat{BAM} + \widehat{DAN} = 90^\circ$. Kẻ $ME \perp BC$ ($E \in BC$), $NF \perp BD$ ($F \in BD$). Chứng minh $EF \parallel CD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art06-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/572">
</figure>

Theo giả thiết, $\widehat{MAB} + \widehat{NAD} = 90^\circ$ nên $\widehat{MAC} + \widehat{NAB} = 90^\circ$. Lại có $\widehat{MAC} = \widehat{MBC}$, suy ra $\widehat{BME} = \widehat{NAB} = \widehat{NDB}$. Từ đó suy ra $\triangle BME \sim \triangle NDF$ (g.g), ta có:

$$\frac{BE}{NF} = \frac{ME}{DF} \quad \text{hay} \quad BE \cdot DF = ME \cdot NF \qquad (1).$$

Tương tự: $\widehat{BNF} = \widehat{MAB} = \widehat{MCB}$. Suy ra $\triangle BNF \sim \triangle MCE$. Ta có:

$$\frac{BF}{ME} = \frac{NF}{CE} \quad \text{hay} \quad BF \cdot CE = ME \cdot NF \qquad (2).$$

Từ $(1)$ và $(2)$ suy ra $BE \cdot DF = BF \cdot CE$, do đó $\dfrac{FB}{FD} = \dfrac{EB}{EC}$. Theo định lí Thales đảo ta có $EF \parallel CD$.

*Nhận xét.* Chỉ có bạn Mai Thiện Ân (8B, THCS Chu Văn An, Nga Sơn, Thanh Hóa) cho lời giải đúng.

*Nguyễn Thanh Hồng*

---

**Bài T5/572.** *Giải phương trình*

$$x = \sqrt{2-x}\sqrt{3-x} + \sqrt{3-x}\sqrt{5-x} + \sqrt{5-x}\sqrt{2-x} \qquad (*).$$

**Lời giải.** Điều kiện xác định: $0 \le x \le 2$.

**Cách 1.** Nhận thấy

$$(\sqrt{2-x} + \sqrt{3-x} + \sqrt{5-x})^2 = 10 - 3x + 2\bigl(\sqrt{2-x}\sqrt{3-x} + \sqrt{3-x}\sqrt{5-x} + \sqrt{5-x}\sqrt{2-x}\bigr).$$

Kết hợp với $(*)$ suy ra:

$$(\sqrt{2-x} + \sqrt{3-x} + \sqrt{5-x})^2 = 10 - x \Leftrightarrow \sqrt{2-x} + \sqrt{3-x} + \sqrt{5-x} = \sqrt{10-x} \quad (\text{do } 0 \le x \le 2)$$

$$\Leftrightarrow \sqrt{2-x} + \sqrt{3-x} = \sqrt{10-x} - \sqrt{5-x} \qquad (1).$$

Bình phương hai vế của $(1)$ ta nhận được:

$$5 + 2\sqrt{(2-x)(3-x)} = 15 - 2\sqrt{(10-x)(5-x)} \Leftrightarrow \sqrt{(2-x)(3-x)} = 5 - \sqrt{(10-x)(5-x)}$$

$$\Leftrightarrow \begin{cases} 5 - \sqrt{(10-x)(5-x)} \ge 0 \\ (2-x)(3-x) = 25 + (10-x)(5-x) - 10\sqrt{(10-x)(5-x)} \end{cases} \qquad (2).$$

Biến đổi phương trình $(2)$ thành $10\sqrt{50 - 15x + x^2} = 69 - 10x$ (do $0 \le x \le 2$) $\Leftrightarrow 100(50 - 15x + x^2) = 4761 + 100x^2 - 1380x \Leftrightarrow x = \dfrac{239}{120}$. Đối chiếu với điều kiện ta thấy thỏa mãn. Vậy phương trình $(*)$ có nghiệm duy nhất $x = \dfrac{239}{120}$.

**Cách 2.** Đặt $\begin{cases} a = \sqrt{2-x} \ (a \ge 0) \\ b = \sqrt{3-x} \ (b \ge 0) \\ c = \sqrt{5-x} \ (c \ge 0) \end{cases}$, suy ra $\begin{cases} a^2 + x = 2 \\ b^2 + x = 3 \\ c^2 + x = 5 \end{cases}$ và phương trình $(*)$ trở thành $x = ab + bc + ca$. Từ đó ta có:

$$\begin{cases} (a+b)(a+c) = 2 & (1) \\ (a+b)(b+c) = 3 & (2) \\ (a+c)(b+c) = 5 & (3). \end{cases}$$

Nhân theo vế của $(1), (2), (3)$ ta được $\bigl[(a+b)(b+c)(c+a)\bigr]^2 = 30$. Vì $a, b, c \ge 0$ nên $(a+b)(b+c)(c+a) = \sqrt{30}$. Lần lượt kết hợp với $(1), (2), (3)$ ta nhận được $b+c = \dfrac{\sqrt{30}}{2}$, $a+c = \dfrac{\sqrt{30}}{3}$, $a+b = \dfrac{\sqrt{30}}{5}$.

Suy ra $a + b + c = \dfrac{1}{2}\left(\dfrac{\sqrt{30}}{2} + \dfrac{\sqrt{30}}{3} + \dfrac{\sqrt{30}}{5}\right) = \dfrac{31\sqrt{30}}{60}$. Khi đó $a = (a+b+c) - (b+c) = \dfrac{\sqrt{30}}{60}$, suy ra $x = 2 - a^2 = 2 - \left(\dfrac{\sqrt{30}}{60}\right)^2 = \dfrac{239}{120}$ (thỏa mãn ĐK). Vậy phương trình $(*)$ có nghiệm duy nhất $x = \dfrac{239}{120}$.

*Nhận xét.* Nhiều bạn tham gia gửi bài đều làm theo một trong hai cách trên, lập luận chặt chẽ và ngắn gọn (Hưng Yên, Nghệ An, Thái Bình, Hà Nội, Lâm Đồng, Sóc Trăng).

*Phạm Thị Bạch Ngọc*

---

**Bài T6/572.** *Cho $a, b, c$ là các số thực dương thỏa mãn $\dfrac{2}{a} + \dfrac{3}{b} + \dfrac{6}{c} < 6$ và $\dfrac{2}{b} + \dfrac{3}{c} + \dfrac{6}{a} < 6$. Chứng minh rằng $a + b + c < abc$.*

**Lời giải** *(của Vương Khánh Toàn).* Từ giả thiết ta có:

$$\begin{aligned}
72 &> \left(\frac{2}{a} + \frac{3}{b} + \frac{6}{c}\right)^2 + \left(\frac{2}{b} + \frac{3}{c} + \frac{6}{a}\right)^2 \\
   &= \frac{40}{a^2} + \frac{13}{b^2} + \frac{45}{c^2} + \frac{48}{bc} + \frac{60}{ac} + \frac{36}{ab} \\
   &= \left(\frac{36}{a^2} + \frac{9}{b^2}\right) + \left(\frac{4}{a^2} + \frac{9}{c^2}\right) + \left(\frac{36}{c^2} + \frac{4}{b^2}\right) + \frac{48}{bc} + \frac{60}{ac} + \frac{36}{ab} \\
   &\ge 2\sqrt{\frac{36}{a^2}\cdot\frac{9}{b^2}} + 2\sqrt{\frac{4}{a^2}\cdot\frac{9}{c^2}} + 2\sqrt{\frac{36}{c^2}\cdot\frac{4}{b^2}} + \frac{48}{bc} + \frac{60}{ac} + \frac{36}{ab} \\
   &= 72\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ac}\right).
\end{aligned}$$

Suy ra $1 > \dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ac}$ hay $a + b + c < abc$.

*Nhận xét.* Đây là bài dễ nên khá nhiều bạn giải theo nhiều cách khác nhau (đổi biến, biến đổi tương đương, phản chứng, sử dụng bất đẳng thức Cauchy); nhiều bài giải tốt gửi từ Gia Lai, Hà Nội, Kiên Giang, Lâm Đồng, Long An, Nghệ An, Phú Yên, Sóc Trăng, Quảng Bình, TP. Hồ Chí Minh.

*Tạ Duy Phượng*

---

**Bài T7/572.** *Cho tam giác $ABC$ có $BC = a$, $CA = b$, $AB = c$ thỏa mãn $\sqrt{a} + \sqrt{b} + \sqrt{c} = 6$. Tìm giá trị lớn nhất của biểu thức*

$$F = \frac{1}{a + 16} + \frac{1}{b + 16} + \frac{1}{c + 16}.$$

**Lời giải.** Đặt $x = \sqrt{a}$, $y = \sqrt{b}$, $z = \sqrt{c}$ ($x, y, z > 0$). Khi đó $x + y + z = 6$ và $F = \dfrac{1}{x^2 + 16} + \dfrac{1}{y^2 + 16} + \dfrac{1}{z^2 + 16}$.

Ta sẽ chứng minh $\dfrac{1}{x^2 + 16} \le \dfrac{7 - x}{100}$ $(1)$. Thật vậy:

$$(1) \Leftrightarrow 100 \le (x^2 + 16)(7 - x) \Leftrightarrow x^3 - 7x^2 + 16x - 12 \le 0 \Leftrightarrow (x - 3)(x - 2)^2 \le 0$$

(bất đẳng thức cuối cùng đúng vì $x = \sqrt{a} < \dfrac{\sqrt{a} + \sqrt{b+c}}{2} < \dfrac{\sqrt{a} + \sqrt{b} + \sqrt{c}}{2} = 3$).

Tương tự: $\dfrac{1}{y^2 + 16} \le \dfrac{7 - y}{100}$ $(2)$; $\dfrac{1}{z^2 + 16} \le \dfrac{7 - z}{100}$ $(3)$. Cộng theo vế $(1), (2), (3)$ ta thu được:

$$F \le \frac{21 - (x + y + z)}{100} = \frac{15}{100} = \frac{3}{20}.$$

Dấu bằng xảy ra khi $a = b = c = 4$. Vậy giá trị lớn nhất của $F$ là $\dfrac{3}{20}$.

*Nhận xét.* Đa số các bạn đều sử dụng phương pháp tiếp tuyến: với $f(x) = \dfrac{1}{x^2 + 16}$ tại $x_0 = 2$ có $f'(2) = -\dfrac{1}{100}$, $f(2) = \dfrac{1}{20}$, suy ra $f(x) \le f'(x_0)(x - x_0) + f(x_0) = \dfrac{7 - x}{100}$, hay $\dfrac{1}{a + 16} \le \dfrac{7 - \sqrt{a}}{100}$ (tương đương $\dfrac{a}{a + 16} \ge \dfrac{4\sqrt{a} - 3}{25}$). Nhiều bạn trên cả nước gửi lời giải đúng.

*Hoàng Ngọc Minh*

---

**Bài T8/572.** *Cho tam giác $ABC$ cân tại $A$. Giả sử trực tâm $H$ của tam giác nằm trên đường tròn nội tiếp tam giác. Tính tỷ số $\dfrac{AB}{BC}$.*

**Lời giải** *(của một số bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T8/572">
</figure>

Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Gọi $D, E$ lần lượt là tiếp điểm của $(I)$ với $BC, CA$. $BH$ giao $AC$ tại $K$. Gọi $L$ là hình chiếu vuông góc của $D$ trên $AC$.

Tam giác $ABC$ cân tại $A$ nên $DB = DC$. Mà $DL \parallel BK$ nên $L$ là trung điểm của $CK$. Mặt khác, $H$ nằm trên $(I)$ nên $I$ là trung điểm của $HD$. Lại có $HK, IE, DL$ đôi một song song nên $E$ là trung điểm của $KL$. Từ đó $CD = CE = \dfrac{3}{4}CK$.

Lại có $\triangle ADC \sim \triangle BKC$ nên $\dfrac{AB}{BC} = \dfrac{AC}{BC} = \dfrac{DC}{CK} = \dfrac{3}{4}$.

*Nhận xét.* Các bài giải gửi về Tòa soạn đều cho đáp số đúng; một số bạn dùng lượng giác hoặc tọa độ nên lời giải dài hơn. (Tuyên dương các bạn có lời giải tốt từ TP. Hồ Chí Minh, Hà Tĩnh, Lâm Đồng, Long An, Nghệ An, Hưng Yên).

*Nguyễn Văn Linh*

---

**Bài T9/572.** *Cho các số thực $a, b$ thỏa mãn $ab > 0$. Chứng minh rằng phương trình $x^4 + ax^3 + bx + m = 0$ $(1)$ có nhiều nhất là $3$ nghiệm thực với mọi số thực $m$.*

**Lời giải.** Giả sử phương trình $(1)$ có $4$ nghiệm thực $x_1, x_2, x_3, x_4$. Theo định lý Viète ta có:

$$\begin{cases}
x_1 + x_2 + x_3 + x_4 = -a & (2) \\
x_1x_2 + x_1x_3 + x_1x_4 + x_2x_3 + x_2x_4 + x_3x_4 = 0 & (3) \\
x_1x_2x_3 + x_1x_2x_4 + x_1x_3x_4 + x_2x_3x_4 = -b & (4) \\
x_1x_2x_3x_4 = m & (5).
\end{cases}$$

Vì $ab > 0$ nên ta có thể giả thiết $a > 0, b > 0$ (nếu không ta thay $x$ bởi $-x$). Xét các trường hợp sau:

- **TH1:** $m > 0$. Khi đó $(1) \Leftrightarrow x^4 + m = -x(ax^2 + b)$. Vì $x^4 + m > 0$ và $ax^2 + b > 0$ nên $-x > 0 \Rightarrow x < 0 \Rightarrow$ mọi nghiệm của $(1)$ đều âm $\Rightarrow x_1x_2 + x_1x_3 + x_1x_4 + x_2x_3 + x_2x_4 + x_3x_4 > 0$, mâu thuẫn với $(3)$.
- **TH2:** $m = 0$. Khi đó $(1) \Leftrightarrow x(x^3 + ax^2 + b) = 0 \Leftrightarrow \begin{bmatrix} x = 0 & (6) \\ x^3 + ax^2 + b = 0 & (7). \end{bmatrix}$ Vì $(1)$ có $4$ nghiệm nên $(7)$ có $3$ nghiệm. Ta có $(7) \Leftrightarrow x^3 = -(ax^2 + b) \Rightarrow$ phương trình $(7)$ có $3$ nghiệm đều âm. Giả sử $x_1, x_2, x_3$ là $3$ nghiệm của $(7)$, theo định lý Viète có $x_1x_2 + x_1x_3 + x_2x_3 = 0$, mâu thuẫn với $3$ nghiệm của $(7)$ đều âm.
- **TH3:** $m < 0$. Từ $(5)$ suy ra $(1)$ có $3$ nghiệm dương, $1$ nghiệm âm hoặc $1$ nghiệm dương, $3$ nghiệm âm.
  - Nếu $(1)$ có $3$ nghiệm dương, $1$ nghiệm âm, chẳng hạn $x_2, x_3, x_4 > 0$, $x_1 < 0$ thì từ $(2)$ suy ra $x_1 + x_2 + x_3 + x_4 < 0 \Rightarrow x_2 + x_3 + x_4 < -x_1 \Rightarrow (x_2 + x_3 + x_4)^2 < -x_1(x_2 + x_3 + x_4) \Rightarrow x_2x_3 + x_2x_4 + x_3x_4 < -x_1(x_2 + x_3 + x_4) \Rightarrow x_1x_2 + x_1x_3 + x_1x_4 + x_2x_3 + x_2x_4 + x_3x_4 < 0$, mâu thuẫn với $(3)$.
  - Nếu $(1)$ có $1$ nghiệm dương, $3$ nghiệm âm, chẳng hạn $x_1 > 0$, $x_2, x_3, x_4 < 0$ thì từ $(4)$ ta có:

$$x_1x_2x_3x_4\left(\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4}\right) < 0 \Rightarrow \frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4} > 0 \Rightarrow \frac{1}{x_1} > -\left(\frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4}\right) \qquad (8).$$

Từ $(3)$ ta có $-x_1(x_2 + x_3 + x_4) = x_2x_3 + x_2x_4 + x_3x_4 \Rightarrow -(x_2 + x_3 + x_4) = \dfrac{1}{x_1}(x_2x_3 + x_2x_4 + x_3x_4)$. Kết hợp với $(8)$ suy ra:

$$-(x_2 + x_3 + x_4) > -\left(\frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4}\right)(x_2x_3 + x_2x_4 + x_3x_4) = -\left(2(x_2 + x_3 + x_4) + \frac{x_3x_4}{x_2} + \frac{x_2x_4}{x_3} + \frac{x_2x_3}{x_4}\right)$$

$$\Rightarrow 0 > -\left(x_2 + x_3 + x_4 + \frac{x_3x_4}{x_2} + \frac{x_2x_4}{x_3} + \frac{x_2x_3}{x_4}\right),$$

vô lý vì $x_2, x_3, x_4$ đều âm. Vậy với mọi số thực $m$ thì phương trình đã cho có nhiều nhất $3$ nghiệm thực.

*Nhận xét.* 1) Tuyên dương bạn Nguyễn Đăng Khiêm (11 Toán 1, THPT chuyên Võ Nguyên Giáp, Quảng Bình) sử dụng định lý Viète cho phương trình bậc 4 chặt chẽ. 2) Với giả thiết của bài toán thậm chí có thể chứng minh $(1)$ có nhiều nhất $2$ nghiệm thực bằng định lý dấu Descartes.

*Trần Hữu Nam*

---

**Bài T10/572.** *Cho đa thức hệ số thực $P(x)$ có bậc $2022$ và hệ số cao nhất bằng $1$. Biết rằng $P(x)$ có đúng $2022$ nghiệm thực phân biệt không phải là số nguyên. Giả sử mỗi đa thức $P(x^2 - 2x - 1)$ và $P(-x^2 + 2x + 1)$ đều có $2696$ nghiệm thực phân biệt. Hỏi có bao nhiêu nghiệm của $P(x)$ thuộc khoảng $(-2; 2)$?*

**Lời giải** *(theo ý của đa số các bạn).* Gọi $x_1, x_2, \dots, x_{2022}$ là các nghiệm thực không nguyên của $P(x)$ thì $P(x) = (x - x_1)(x - x_2)\cdots(x - x_{2022})$. Khi đó:

$$P(x^2 - 2x - 1) = 0 \Leftrightarrow x^2 - 2x - 1 = x_k, \qquad k = 1, 2, \dots, 2022.$$

Nhận xét rằng các phương trình này có $\Delta' = 2 + x_k \ne 0$ nên chúng không có nghiệm kép, hoặc vô nghiệm hoặc có $2$ nghiệm phân biệt. Để ý rằng phương trình $P(x^2 - 2x - 1) = 0$ có $2696$ nghiệm phân biệt nên có tất cả $\dfrac{2696}{2} = 1348$ phương trình có $2$ nghiệm, tức là có đúng $1348$ nghiệm $x_k > -2$ và $674$ nghiệm $x_k < -2$.

Tương tự: $P(-x^2 + 2x + 1) = 0 \Leftrightarrow -x^2 + 2x + 1 = x_k$ ($k = 1, 2, \dots, 2022$) có $\Delta' = 2 - x_k$. Suy ra có $1348$ nghiệm $x_k < 2$ và $674$ nghiệm $x_k > 2$. Vậy có tất cả $1348 + 1348 - 2022 = 674$ nghiệm $x_k \in (-2; 2)$.

*Kết luận:* Có $674$ nghiệm của $P(x)$ trong khoảng $(-2; 2)$.

*Nhận xét.* Đây là dạng toán về phương trình đa thức liên quan đến tam thức bậc hai và phân tích đa thức ra thừa số; các bạn gửi lời giải (Bình Định, Thừa Thiên Huế, Hưng Yên, Lâm Đồng, Quảng Bình, Phú Yên) đều cho đáp số đúng.

*Nguyễn Văn Mậu*

---

**Bài T11/572.** *Tìm tất cả các bộ hai số nguyên dương $a, b$ sao cho $q^2 - r = 2007$ với $q$ là thương và $r$ là số dư khi chia $a^2 + b^2$ cho $a + b$.*

**Lời giải** *(dựa trên lời giải của 2 bạn Nguyễn Đăng Khiêm và Vương Khánh Toàn, 11T1, THPT chuyên Võ Nguyên Giáp, Quảng Bình).* Ta có:

$$\frac{(a+b)^2}{2} \le a^2 + b^2 = q(a+b) + r \qquad (1).$$

Lại có $q^2 - 2007 = r < a + b \Rightarrow q^2 < a + b + 2007 \Rightarrow a^2 + b^2 < \sqrt{a + b + 2007}\,(a+b) + a + b$ $(2)$. Vì $(a+b)^2 \le 2(a^2+b^2)$ nên từ $(1)$ và $(2)$ suy ra:

$$\frac{(a+b)^2}{2} \le \sqrt{a + b + 2007}\,(a+b) + a + b \Rightarrow (a+b) - 2 \le 2\sqrt{a + b + 2007} \Rightarrow (a+b)^2 - 4(a+b) + 4 \le 4(a + b + 2007).$$

Đặt $x = a + b \Rightarrow x(x - 8) < 8024 \Rightarrow x \le 93 \Rightarrow a + b \le 93 \Rightarrow r < 93$. Từ đó:

$$2007 = q^2 - r < q^2 = 2007 + r < 2007 + 93 = 2100 \Rightarrow 44 < q < 46 \Rightarrow q = 45 \Rightarrow r = q^2 - 2007 = 45^2 - 2007 = 18.$$

Vì $a^2 + b^2 = 45(a+b) + 18$ chia hết cho $3$ nên $a, b$ đều chia hết cho $3$. Đặt $a = 3u$, $b = 3v$ ta được $u^2 + v^2 = 15(u + v) + 2 \Rightarrow u(u - 15) + v(v - 15) = 2$.

Giả sử $u \ge v$. Nếu $v > 15$ thì $u > 15 \Rightarrow u(u - 15) + v(v - 15) > 2$. Vậy $v \le 15$. Xét phương trình $u^2 - 15u + v^2 - 15v - 2 = 0$ $(3)$ với ẩn $u$, tham số $v$. Thử các giá trị của $v \in \{1, 2, 3, \dots, 15\}$ ta được $v = 1, u = 16$ và $v = 14, u = 16$. Từ đó $b = 3, a = 48$ hoặc $b = 42, a = 48$.

Vậy có $4$ bộ số $(a, b)$ thỏa mãn là: $(48; 3)$, $(48; 42)$, $(3; 48)$, $(42; 48)$.

*Nhận xét.* Ngoài hai bạn Khiêm và Toàn, nhiều bạn ở Gia Lai, Long An, Lâm Đồng, Phú Yên cũng có lời giải đúng.

*Đặng Hùng Thắng*

---

**Bài T12/572.** *Cho tam giác $ABC$ không cân tại $A$, $(I)$ là đường tròn nội tiếp. $D, E, F$ theo thứ tự là tiếp điểm của $(I)$ với $BC, CA, AB$. Đường thẳng qua $A$ song song với $BC$ theo thứ tự cắt $DE, DF$ tại $M, N$. Các đường thẳng qua $M, N$ vuông góc với $MN$ theo thứ tự cắt $IF, IE$ tại $P, Q$. Chứng minh rằng:*

a) *Ba điểm $D, P, Q$ thẳng hàng.*

b) *Ba đường thẳng $DI, PE, QF$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art06-fig03.svg' | relative_url }}" alt="Hình vẽ Bài T12/572">
</figure>

Bỏ qua trường hợp tầm thường $AB = AC$. Gọi $K$ là giao điểm của $MF$ và $NE$. Vì các tam giác $BDF, CDE$ theo thứ tự cân tại $B, C$ và $BC \parallel MN$ nên các tam giác $ANF, AME$ cùng cân tại $A$. Do đó $AN = AF = AE = AM$ và $\widehat{NAM} = \widehat{NAB} + \widehat{BAC} + \widehat{CAM} = \widehat{ABC} + \widehat{BAC} + \widehat{ACB} = 180^\circ$.

Điều đó có nghĩa là các điểm $E, F, M, N$ cùng thuộc đường tròn tâm $A$, đường kính $MN$, kí hiệu là $(A)$. Do đó:
- $P$ là giao điểm của các tiếp tuyến với $(A)$ tại $F$ và $M$; $Q$ là giao điểm của các tiếp tuyến với $(A)$ tại $E$ và $N$ $(1)$.
- $K$ là trực tâm của tam giác $DMN$ $(2)$.

a) Gọi $R$ là giao điểm của $EF$ và $MN$. Từ $(1)$, áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} E & M & F \\ N & F & M \end{pmatrix}$, suy ra $R, D, P$ thẳng hàng. Tương tự $R, D, Q$ thẳng hàng. Vậy $D, P, Q$ thẳng hàng.

b) Gọi $T$ là trực tâm của tam giác $IBC$. Vì $ID \perp BC$ nên $D, I, T$ thẳng hàng $(3)$. Từ $(2)$, chú ý rằng $D, I, K$ thẳng hàng và tứ giác $IDCE$ nội tiếp, suy ra:

$$\widehat{AEN} = \widehat{ANE} = \widehat{MNE} = \widehat{KDM} = \widehat{IDM} = \widehat{IDE}.$$

Do đó $IC \parallel NE$. Kết hợp với $AQ \perp NE$, suy ra $AQ \perp IC$. Kết hợp với $IQ \perp AC$, suy ra $Q$ là trực tâm của tam giác $IAC$. Tương tự $P$ là trực tâm của tam giác $IAB$.

Vậy theo phần a), $F, Q, T$ thẳng hàng $(4)$; tương tự $E, P, T$ thẳng hàng $(5)$. Từ $(3), (4), (5)$ suy ra $DI, PE, QF$ đồng quy.

*Nhận xét.* Bài toán này có nhiều bạn tham gia giải (tuyên dương bạn Vũ Hoàng Sơn, 9A, THCS Văn Lang, Phú Thọ dùng kiến thức hình học lớp 9; lời giải phần b) của bạn Trần Tấn Triết, 11A1, THPT chuyên Lê Quý Đôn, Đà Nẵng; cùng các bạn từ Phú Thọ, Quảng Bình, Thừa Thiên Huế, Phú Yên, Gia Lai, Bình Phước, Vĩnh Long, Kiên Giang). Trong lời giải phần a), nếu dùng cực và đối cực thì không cần dùng điểm $R$.

*Nguyễn Minh Hà*

---

**Bài L1/572.** *Cho đồ thị biểu diễn sự thay đổi nhiệt độ của khối chất lỏng theo nhiệt lượng cung cấp có dạng như hình dưới. Biết nhiệt dung riêng của chất lỏng đó là $c = 2500\text{ J/(kg}\cdot\text{K)}$.*

a) *Xác định nhiệt hóa hơi của chất lỏng.*

b) *Hãy nêu cách xác định nhiệt hóa hơi của chất lỏng bất kì bằng thực nghiệm với các dụng cụ: cốc, bếp đun, nhiệt kế, đồng hồ bấm giây. Nhiệt dung riêng $c$ của chất lỏng xem như đã biết.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art06-fig04.svg' | relative_url }}" alt="Đồ thị nhiệt độ theo nhiệt lượng Bài L1/572">
</figure>

**Lời giải.** a) Nhìn trên đồ thị ta thấy:
- Đoạn $AB$: chất lỏng nhận một nhiệt lượng $Q_1 = 1{,}8 \cdot 10^5\text{ J}$ để tăng từ $20^\circ\text{C}$ đến $80^\circ\text{C}$. Gọi $m$ là khối lượng chất lỏng ta có:

$$Q_1 = m \cdot c(80 - 20) \Rightarrow m = \frac{Q_1}{c(80 - 20)} = \frac{1{,}8 \cdot 10^5}{2500 \cdot 60} = 1{,}2\text{ (kg)}.$$

- Đoạn $BC$: Chất lỏng hóa hơi. Trong giai đoạn này nó nhận một nhiệt lượng $\Delta Q = Q_2 - Q_1 = (12{,}6 - 1{,}8) \cdot 10^5 = 10{,}8 \cdot 10^5\text{ (J)}$. Và nhiệt lượng này dùng để chất lỏng hóa hơi hoàn toàn nên:

$$\Delta Q = L \cdot m \Rightarrow L = \frac{\Delta Q}{m} = \frac{10{,}8 \cdot 10^5}{1{,}2} = 9 \cdot 10^5\text{ (J/kg)}.$$

b) Dựa vào cách giải trên ta thấy để xác định được $L$ ta phải xác định được $\Delta Q$ và $m$. Ta có thể thực hiện thí nghiệm như sau:
- Lấy một cốc chất lỏng, dùng nhiệt kế để đo nhiệt độ ban đầu $t_1^\circ$.
- Đun cốc chất lỏng trên bếp cho đến khi sôi. Dùng nhiệt kế ta xác định được nhiệt độ sôi $t_2^\circ$. Nhờ đồng hồ bấm giây ta xác định được thời gian kể từ lúc đun cho đến khi sôi là $T_1$.
- Tiếp tục đun, ta xác định được thời gian $T_2$ kể từ lúc chất lỏng sôi cho đến khi hóa hơi hoàn toàn.

Bỏ qua sự thu nhiệt của cốc và xem bếp tỏa nhiệt một cách đều đặn ta có $Q_1 = kT_1 = m \cdot c \cdot (t_2^\circ - t_1^\circ)$ $(1)$ và $Q_2 = kT_2 = L \cdot m$ $(2)$ ($k$ là hệ số tỉ lệ). Từ $(1)$ và $(2)$ ta rút ra $L = \dfrac{c(t_2^\circ - t_1^\circ) \cdot T_2}{T_1}$.

*Nhận xét.* Rất tiếc là đã không có bạn nào giải đúng cho đề ra kỳ này.

*Đinh Thị Thái Quỳnh*

---

**Bài L2/572.** *Điện năng từ một máy phát điện được truyền đi dưới hiệu điện thế $2000\text{ V}$. Hiệu suất của quá trình truyền tải điện là $80\%$. Muốn hiệu suất truyền tải điện tăng thêm $15\%$ thì cần phải tăng hiệu điện thế nơi truyền đi thêm bao nhiêu? Biết hệ số công suất bằng $k = 1$ và công suất được xác định bằng công thức $\mathcal{P} = kUI$.*

**Lời giải.** Ta có:

$$H = \frac{\mathcal{P}_{\text{ci}}}{\mathcal{P}_{\text{tp}}} = \frac{\mathcal{P}_{\text{tp}} - \Delta\mathcal{P}}{\mathcal{P}_{\text{tp}}} = 1 - \frac{\Delta\mathcal{P}}{\mathcal{P}_{\text{tp}}} = 1 - \frac{\dfrac{\mathcal{P}_{\text{tp}}^2}{U^2}R}{\mathcal{P}_{\text{tp}}} = 1 - \frac{\mathcal{P}_{\text{tp}}}{U^2}R \Rightarrow U^2 = \frac{\mathcal{P}_{\text{tp}}R}{1 - H}.$$

Ứng với hai trường hợp ta có:

$$U_1^2 = \frac{\mathcal{P}_{\text{tp}}R}{1 - H_1}, \qquad U_2^2 = \frac{\mathcal{P}_{\text{tp}}R}{1 - H_2} \Rightarrow \frac{U_2^2}{U_1^2} = \frac{1 - H_1}{1 - H_2}$$

$$\Rightarrow U_2 = U_1\sqrt{\frac{1 - H_1}{1 - H_2}} = 2000\sqrt{\frac{1 - 0{,}8}{1 - 0{,}95}} = 4000\text{ (V)} \Rightarrow U_2 - U_1 = 2000\text{ (V)}.$$

Vậy cần phải tăng hiệu điện thế nơi truyền đi thêm $2000\text{ V}$.

*Nhận xét.* Rất tiếc là đã không có bạn nào giải đúng cho đề ra kỳ này.

*Nguyễn Xuân Quang*
