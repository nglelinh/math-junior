---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 373)"
slug: "10-giai-bai-ky-truoc-373"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 377
month: "11"
year: 2008
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/377/10-giai-bai-ky-truoc-373/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-gbkt.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/373

*Viết các số $1, 2, 3, \dots, 2007$ thành dãy theo thứ tự tuỳ ý ta được số $A$. Hỏi số $A + 2008^{2007} + 2009$ có phải là số chính phương không?*

**Lời giải.**

- Gọi $t_s$ là tổng các chữ số của số $s$ thì $s$ và $t_s$ có cùng số dư khi chia cho $9$, nghĩa là $s = t_s + 9a$ với $a$ là số tự nhiên. Do số $A$ được viết bởi các số $1, 2, 3, \dots, 2007$ nên
$$t_A = t_1 + t_2 + t_3 + \dots + t_{2007} = 1 + 2 + 3 + \dots + 2007 - 9k = B - 9k \quad \text{với } k \in \mathbb{N}. \qquad (1)$$

Vì tổng của $9$ số tự nhiên liên tiếp bằng $a + (a+1) + (a+2) + \dots + (a+8) = 9(a+4)$ là số chia hết cho $9$, nên tổng của $2007 = 9 \cdot 223$ số tự nhiên liên tiếp cũng chia hết cho $9$, nghĩa là
$$B = 1 + 2 + 3 + \dots + 2007 = 9h \quad \text{với } h \in \mathbb{N}. \qquad (2)$$

Từ $(1)$, $(2)$ có $t_A = 9h - 9k = 9(h - k)$, suy ra $A = 9m$ với $m \in \mathbb{N}$. $\qquad (3)$

- Do $(9u + 1)(9v + 1) = 9(9uv + u + v) + 1$ với $u, v$ là các số tự nhiên, nên số
$$C = 2008^{2007} + 2009 = (9 \cdot 223 + 1)^{2007} + 9 \cdot 223 + 2 = 9n + 3 \quad \text{với } n \in \mathbb{N}. \qquad (4)$$

- Từ $(3)$, $(4)$ suy ra số
$$A + C = A + 2008^{2007} + 2009 = 9(m + n) + 3. \qquad (5)$$

Nếu $A + C$ là số chính phương mà chia hết cho số nguyên tố $3$ thì nó phải chia hết cho $9$, nhưng điều này mâu thuẫn với $(5)$.

Vậy $A + C$ không thể là số chính phương. $\square$

**Nhận xét.** Nhiều bạn suy ra được $B = 9h$ bằng cách áp dụng công thức $B = 1 + 2 + 3 + \dots + 2007 = \dfrac{2007 \cdot 2008}{2} = 9 \cdot 223 \cdot 1004$. Một số bạn phát biểu không chuẩn xác khi xem $B$ là tổng các chữ số của $A$. *(Biểu dương các bạn gửi lời giải đúng và gọn đến từ Vĩnh Phúc, Bắc Ninh, Thanh Hóa, Nghệ An — Việt Hải)*

## Bài T2/373

*Cho hai đa thức $f(x) = (x - 2)^{2008} + (2x - 3)^{2007} + 2006x$ và $g(y) = y^{2009} - 2007y^{2008} + 2005y^{2007}$. Giả sử $f(x)$ sau khi khai triển và thu gọn ta tìm được tổng tất cả các hệ số của nó là $s$. Hãy tính $s$ và tính giá trị của $g(s)$.*

**Lời giải.** Dễ thấy rằng tổng các hệ số của $f(x)$ sau khi khai triển và thu gọn chính là giá trị của đa thức $f(x)$ tại $x = 1$. Ta có
$$s = f(1) = (1 - 2)^{2008} + (2 \cdot 1 - 3)^{2007} + 2006 \cdot 1 = (-1)^{2008} + (-1)^{2007} + 2006 = 1 - 1 + 2006 = 2006.$$

Khi đó, thay $2007 = s + 1$, $2005 = s - 1$ ta được
$$g(s) = s^{2009} - (s + 1)s^{2008} + (s - 1)s^{2007} = s^{2009} - s^{2009} - s^{2008} + s^{2008} - s^{2007} = -s^{2007} = -2006^{2007}.$$

Vậy $s = 2006$ và $g(s) = -2006^{2007}$. $\square$

**Nhận xét.** Các bạn tham gia gửi bài đều cho lời giải đúng. Ngoài cách giải trên đây, có thể tính $g(s)$ trực tiếp bằng cách phân tích $g(s)$ thành nhân tử: $g(s) = s^{2007}(s(s - 2007) + 2005)$ rồi thay $s = 2006$. *(Biểu dương các bạn gửi lời giải ngắn gọn từ Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Hải Dương, Thanh Hóa, Quảng Ngãi, Đắk Lắk, Bình Định, Quảng Trị, Bạc Liêu — Nguyễn Xuân Bình)*

## Bài T3/373

*Tìm nghiệm nguyên dương của hệ phương trình*
$$\begin{cases} x + y + z = 15 & (1) \\ x^3 + y^3 + z^3 = 495 & (2) \end{cases}$$

**Lời giải.**

- **Cách 1.** Do $x^3 + y^3 + z^3 = 495 < 8^3$ và $x, y, z$ nguyên dương nên $1 \le x, y, z \le 7$. Ta có
$$x^3 + y^3 + z^3 = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) - 3xyz. \qquad (3)$$

Từ $(1)$, $(2)$ và $(3)$ suy ra $5(x^2 + y^2 + z^2 - xy - yz - zx) - xyz = 165$. Do đó $xyz \;\vdots\; 5$. Vì vai trò của $x, y, z$ như nhau nên ta có thể giả sử $z \;\vdots\; 5$, lại có $1 \le z \le 7$ nên $z = 5$.

Thay $z = 5$ vào HPT được
$$\begin{cases} x + y = 10 \\ xy = 21. \end{cases}$$

Từ đó tìm được $x = 3 ; y = 7$ hoặc $x = 7 ; y = 3$.

Vậy hệ phương trình có $6$ nghiệm nguyên dương $(x ; y ; z)$ là $(3 ; 7 ; 5), (7 ; 3 ; 5), (5 ; 3 ; 7), (5 ; 7 ; 3), (3 ; 5 ; 7), (7 ; 5 ; 3)$.

- **Cách 2.** Vai trò của $x, y, z$ như nhau, giả sử ba số cần tìm là $3 + a, 5 + b, 7 + c$ (với $a + b + c = 0$; $a, b, c \in \mathbb{Z}$, $a > -3, b > -5, c > -7$). Khi đó
$$x^3 + y^3 + z^3 = (3 + a)^3 + (5 + b)^3 + (7 + c)^3 = 495 + 9(a^2 + b^2 + c^2) + 27(a + b + c) = 495 + 9(a^2 + b^2 + c^2).$$
(Chú ý: theo biểu thức khai triển chính xác, dùng phép đặt $x = 5 + a, y = 5 + b, z = 5 + c$ với $a + b + c = 0$ sẽ cho $x^3 + y^3 + z^3 = 375 + 15(a^2+b^2+c^2) + 3abc = 495$.) Để cho $x^3 + y^3 + z^3 = 495$ thì $a^2 + b^2 + c^2 = 0 \Leftrightarrow a = b = c = 0$. Do đó ba số cần tìm là $3, 5, 7$. Vậy hệ phương trình có $6$ nghiệm như ở cách 1. $\square$

**Nhận xét.** Rất nhiều bạn tham gia giải bài này. Tuy nhiên, một số bạn kết luận HPT chỉ có $1$ nghiệm mà quên vai trò $x, y, z$ bình đẳng nên HPT sẽ có $6$ nghiệm là hoán vị của bộ nghiệm tìm được. *(Biểu dương các bạn có lời giải gọn và sáng sủa từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Phú Thọ, Nghệ An, Quảng Bình, Quảng Nam — Phạm Thị Bạch Ngọc)*

## Bài T4/373

*Cho $a, b, c$ là các số thực không âm thoả mãn điều kiện $a^2 + b^2 + c^2 = 1$. Tìm giá trị lớn nhất của biểu thức*
$$(a + b + c)^3 + a(2bc - 1) + b(2ac - 1) + c(2ab - 1).$$

**Lời giải.** Ta có
$$A = (a + b + c)^3 + a(2bc - 1) + b(2ac - 1) + c(2ab - 1) = (a + b + c)^3 - (a + b + c) + 6abc.$$

Theo bất đẳng thức Bunyakovski:
$$(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 3 \qquad (1)$$
Suy ra $a + b + c \le \sqrt{3}$. $\qquad (2)$

Do $a, b, c$ không âm nên từ $(1)$ và $(2)$ ta suy ra $(a + b + c)^3 \le 3(a + b + c)$
$$\Rightarrow (a + b + c)^3 - (a + b + c) \le 2(a + b + c) \le 2\sqrt{3}. \qquad (3)$$

Áp dụng bất đẳng thức Cauchy và theo $(2)$ ta có
$$abc \le \left(\frac{a + b + c}{3}\right)^3 \le \left(\frac{\sqrt{3}}{3}\right)^3 = \frac{\sqrt{3}}{9}. \qquad (4)$$

Từ $(3)$ và $(4)$ ta thu được
$$A \le 2\sqrt{3} + 6 \cdot \frac{\sqrt{3}}{9} = \frac{8\sqrt{3}}{3}.$$

$A = \dfrac{8\sqrt{3}}{3} \Leftrightarrow$ đẳng thức ở $(1)$ và $(4)$ xảy ra $\Leftrightarrow a = b = c = \dfrac{1}{\sqrt{3}}$. Vậy $\max A = \dfrac{8\sqrt{3}}{3}$. $\square$

**Nhận xét.** Bằng cách giải tương tự như trên, ta dễ dàng có được kết quả tổng quát sau: Nếu $a_1, a_2, \dots, a_n$ là các số thực không âm thỏa mãn $a_1^2 + a_2^2 + \dots + a_n^2 = 1$, thì giá trị lớn nhất của biểu thức
$$B = (a_1 + a_2 + \dots + a_n)^3 + a_1(2a_2 a_3 \dots a_n - 1) + a_2(2a_1 a_3 \dots a_n - 1) + \dots + a_n(2a_1 a_2 \dots a_{n-1} - 1)$$
là $(n - 1)\sqrt{n} + \dfrac{2n}{\sqrt{n^n}}$, đạt được khi $a_1 = a_2 = \dots = a_n = \dfrac{1}{\sqrt{n}}$. *(Biểu dương các bạn có lời giải ngắn gọn từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Bình Định, Bình Thuận, Phú Yên — Trần Hữu Nam)*

## Bài T5/373

*Cho tam giác $ABC$ có góc $BAC$ khác $90^\circ$, đường cao $AH$ và trung tuyến $AM$. Trên các tia $AB$ và $AC$ theo thứ tự lấy các điểm $E$ và $F$ sao cho $ME = MF = MA$. Gọi $K$ là điểm đối xứng của $H$ qua $M$. Chứng minh rằng $E, M, K, F$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/373">
  <figcaption>Hình vẽ Bài T5/373</figcaption>
</figure>

**Lời giải.** Ta chứng minh cho trường hợp $\widehat{BAC} < 90^\circ$ (trường hợp $\widehat{BAC} > 90^\circ$ chứng minh tương tự).

Nếu $AB = AC$ thì $H \equiv M \equiv K$, ta có đpcm. Xét trường hợp $AB \ne AC$.

Vẽ đường tròn tâm $M$, bán kính $MA$, đường kính $AD$. Đường tròn này đi qua các điểm $E$ và $F$. Ta có $\widehat{AED} = \widehat{AFD} = 90^\circ$, $AHDK$ và $ABDC$ là hình bình hành. Từ đó suy ra $DK \perp BC$ (do $AH \perp BC$).

Do đó các tứ giác $BEDK$ và $DFCK$ nội tiếp; dẫn đến $\widehat{EKD} = \widehat{EBD} = \widehat{BAC}$, $\widehat{DKF} = \widehat{DCF} = \widehat{BAC}$. Do đó $\widehat{EKF} = \widehat{EKD} + \widehat{DKF} = 2\widehat{BAC}$.

Lại có $\widehat{EMF} = 2\widehat{EAF}$ (góc nội tiếp và góc ở tâm cùng chắn một cung).

Vậy $\widehat{EMF} = \widehat{EKF}$ hay $EMKF$ là tứ giác nội tiếp (đpcm). $\square$

*(Biểu dương các bạn có lời giải tốt từ Thái Nguyên, Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Hà Nam, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Phú Yên, Đà Nẵng, Bình Thuận — Phan Thị Minh Nguyệt)*

## Bài T6/373

*Giải phương trình*
$$\sqrt{x + \sqrt{x^2 - 1}} = \frac{9\sqrt{2}}{4}(x - 1)\sqrt{x - 1}.$$

**Lời giải.** Điều kiện $x \ge 1$. Phương trình có thể viết thành
$$2\sqrt{2}\sqrt{x + \sqrt{x^2 - 1}} = 9(x - 1)\sqrt{x - 1}. \qquad (1)$$

Nhận thấy
$$\sqrt{2}\sqrt{x + \sqrt{x^2 - 1}} = \sqrt{2x + 2\sqrt{x^2 - 1}} = \sqrt{x + 1 + 2\sqrt{(x + 1)(x - 1)} + x - 1} = \sqrt{(\sqrt{x + 1} + \sqrt{x - 1})^2} = \sqrt{x + 1} + \sqrt{x - 1}.$$

Thay vào $(1)$, ta được
$$2(\sqrt{x + 1} + \sqrt{x - 1}) = 9(x - 1)\sqrt{x - 1} \Leftrightarrow 2\sqrt{x + 1} = (9x - 11)\sqrt{x - 1}. \qquad (2)$$

Suy ra $9x - 11 > 0$. Với điều kiện đó, bình phương hai vế của $(2)$, ta được
$$4(x + 1) = (x - 1)(9x - 11)^2 \Leftrightarrow 81x^3 - 279x^2 + 315x - 125 = 0 \Leftrightarrow (3x - 5)(27x^2 - 48x + 25) = 0.$$

- Nếu $3x - 5 = 0$ thì $x = \dfrac{5}{3}$, thoả mãn các điều kiện của bài toán.
- Nếu $27x^2 - 48x + 25 = 0$ thì do $\Delta' = 24^2 - 27 \cdot 25 < 0$ nên phương trình vô nghiệm.

Vậy phương trình đã cho có nghiệm duy nhất $x = \dfrac{5}{3}$. $\square$

**Nhận xét.** Có thể giải bài toán bằng cách: Đặt $u = \sqrt{x + 1}, u \ge 0$; $v = \sqrt{x - 1}, v \ge 0$; đưa về hệ phương trình của $u, v$; tìm $u, v$ và suy ra $x$. *(Biểu dương đông đảo các bạn học sinh THCS có lời giải tốt từ nhiều tỉnh thành — Nguyễn Anh Dũng)*

## Bài T7/373

*Chứng minh rằng trong tam giác nhọn $ABC$ ta luôn có bất đẳng thức*
$$\frac{\tan A}{\tan B} + \frac{\tan B}{\tan C} + \frac{\tan C}{\tan A} \ge \frac{\sin 2A}{\sin 2B} + \frac{\sin 2B}{\sin 2C} + \frac{\sin 2C}{\sin 2A}.$$

**Lời giải.**

- **Cách 1.** Ta có
$$\frac{\tan B + \tan C}{\tan C + \tan A} = \frac{\sin A \cdot \cos A \cdot \cos C}{\sin B \cdot \cos B \cdot \cos C} = \frac{\sin 2A}{\sin 2B}.$$
Tương tự có $\dfrac{\tan C + \tan A}{\tan A + \tan B} = \dfrac{\sin 2B}{\sin 2C}$; $\dfrac{\tan A + \tan B}{\tan B + \tan C} = \dfrac{\sin 2C}{\sin 2A}$.

Đặt $a = \tan A, b = \tan B, c = \tan C$ ($a > 0, b > 0, c > 0$). BĐT cần chứng minh trở thành
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge \frac{b + c}{c + a} + \frac{c + a}{a + b} + \frac{a + b}{b + c}. \qquad (1)$$

Cộng $3$ vào hai vế ta được
$$\frac{a + b}{b} + \frac{b + c}{c} + \frac{c + a}{a} \ge \frac{b + c}{c + a} + \frac{c + a}{a + b} + \frac{a + b}{b + c} + 3$$
$$\Leftrightarrow (a + b)\left(\frac{1}{b} - \frac{1}{b + c}\right) + (b + c)\left(\frac{1}{c} - \frac{1}{c + a}\right) + (c + a)\left(\frac{1}{a} - \frac{1}{a + b}\right) \ge 3$$
$$\Leftrightarrow \frac{(a + b)c}{b(b + c)} + \frac{(b + c)a}{c(c + a)} + \frac{(c + a)b}{a(a + b)} \ge 3. \qquad (2)$$

Áp dụng BĐT Cauchy cho ba số dương suy ra BĐT $(2)$ đúng, từ đó ta có điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$, khi đó $ABC$ là tam giác đều.

- **Cách 2.** Đặt $BC = a, CA = b, AB = c$; $\tan A = x, \tan B = y, \tan C = z$ ($a, b, c, x, y, z > 0$). Giả sử $y = \max\{x, y, z\}$. Sử dụng định lí sin và định lí côsin trong tam giác $ABC$, ta được $\tan A = \dfrac{4S}{b^2 + c^2 - a^2}$ và $\sin 2A = 2\sin A\cos A = 2\cdot \dfrac{a}{2R}\cdot \dfrac{b^2 + c^2 - a^2}{2bc}$. Tương tự với $B$ và $C$, từ đó ta có BĐT cần chứng minh tương đương với
$$\frac{y}{x} + \frac{z}{y} + \frac{x}{z} \ge \frac{x(y + z)}{y(z + x)} + \frac{y(z + x)}{z(x + y)} + \frac{z(x + y)}{x(y + z)}$$
$$\Leftrightarrow (xy + yz + zx)\cdot T \ge 0, \qquad (3)$$
trong đó
$$T = \left(\frac{1}{x} - \frac{1}{y}\right)\frac{1}{z + x} + \left(\frac{1}{y} - \frac{1}{z}\right)\frac{1}{x + y} + \left(\frac{1}{z} - \frac{1}{x}\right)\frac{1}{y + z} = \frac{(y - x)(y - z)}{xy(x + z)(y + x)} + \frac{(z - x)^2}{xz(x + y)(y + z)} \ge 0.$$

Từ đây suy ra BĐT $(3)$ đúng. Đẳng thức xảy ra khi và chỉ khi $x = y = z$, tức là $ABC$ là tam giác đều. $\square$

**Nhận xét.** Một số bạn chứng minh được BĐT tổng quát cho BĐT $(1)$ như sau:
$$\frac{a_1}{a_2} + \frac{a_2}{a_3} + \dots + \frac{a_n}{a_1} \ge \frac{a_1 + a_2}{a_2 + a_3} + \frac{a_2 + a_3}{a_3 + a_4} + \dots + \frac{a_n + a_1}{a_1 + a_2}.$$
*(Biểu dương các bạn có lời giải gọn từ Hà Nội, Quảng Ngãi, Bắc Ninh, Hải Dương, Vĩnh Phúc, Quảng Nam, Vĩnh Long, Nghệ An, TP. Hồ Chí Minh — Nguyễn Thanh Hồng)*

## Bài T8/373

*Đường tròn tâm $I$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Gọi $p, S, R$ theo thứ tự là nửa chu vi, diện tích, bán kính đường tròn ngoại tiếp tam giác $ABC$; $p_1$ là nửa chu vi tam giác $A_1B_1C_1$. Chứng minh bất đẳng thức*
$$p_1^2 \le \frac{pS}{2R}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-10-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/373">
  <figcaption>Hình vẽ Bài T8/373</figcaption>
</figure>

**Lời giải.** Gọi $r$ là bán kính đường tròn tâm $I$. Theo định lí sin cho tam giác $A_1B_1C_1$, ta có
$$2r = \frac{B_1C_1}{\sin A_1} = \frac{C_1A_1}{\sin B_1} = \frac{A_1B_1}{\sin C_1} = \frac{2p_1}{\sin A_1 + \sin B_1 + \sin C_1}. \qquad (1)$$

Mặt khác, theo một kết quả quen thuộc $\sin A_1 + \sin B_1 + \sin C_1 \le \dfrac{3\sqrt{3}}{2}$, nên từ $(1)$ suy ra
$$2p_1 \le 3\sqrt{3}\,r, \quad \text{hay} \quad p_1^2 \le \frac{27r^2}{4}. \qquad (2)$$

Theo bất đẳng thức Cauchy cho ba số dương:
$$S_{ABC} = p \cdot r = \frac{BC \cdot CA \cdot AB}{4R} \le \frac{(2p)^3}{27 \cdot 4R}.$$
Từ đó $r^2 \le \dfrac{2p^2 r}{27R}$, suy ra $\dfrac{27r^2}{4} \le \dfrac{pS}{2R}$. $\qquad (3)$

Từ $(2)$ và $(3)$ ta thu được $p_1^2 \le \dfrac{27r^2}{4} \le \dfrac{pS}{2R}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

*(Biểu dương đông đảo các bạn gửi lời giải đúng và gọn từ khắp các tỉnh thành — Hồ Quang Vinh)*

## Bài T9/373

*Cho tập hợp khác rỗng $A$ ($A \subset \mathbb{N}^*$) thoả mãn điều kiện: Nếu $a$ thuộc $A$ thì $4a$ và $[\sqrt{a}]$ cũng thuộc $A$ (kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$). Chứng minh rằng $A = \mathbb{N}^*$.*

**Lời giải** *(theo bạn Trần Anh Tuấn, 11A1, THPT Thuận Thành 1, Bắc Ninh).*

Gọi $a_0$ là số nguyên dương bé nhất thuộc $A$. Nếu $a_0 > 1$ thì $[\sqrt{a_0}] \in A$ và $[\sqrt{a_0}] \le \sqrt{a_0} < a_0$, mâu thuẫn với cách chọn $a_0$.

Vậy $a_0 = 1$. Từ giả thiết suy ra $4^n \in A, \forall n \Rightarrow [\sqrt{4^n}] = 2^n \in A, \forall n \Rightarrow \left[(2^n)^{\frac{1}{2^m}}\right] \in A, \forall m, n$. $\qquad (1)$

Ta chứng minh nhận xét sau: Với mọi $k \in \mathbb{N}^*$ tồn tại $m, n \in \mathbb{N}^*$ sao cho $k^{2^m} \le 2^n < (k + 1)^{2^m}$.

Thật vậy, chọn $m \in \mathbb{N}^*$ để $2^m(\log_2(k + 1) - \log_2 k) \ge 2$, khi đó $\log_2(k + 1)^{2^m} - \log_2(k)^{2^m} \ge 2$. Vậy $\exists n \in \mathbb{N}^*$ để $\log_2 k^{2^m} \le n < \log_2(k + 1)^{2^m}$
$$\Rightarrow k^{2^m} \le 2^n < (k + 1)^{2^m} \Rightarrow k = \left[(2^n)^{\frac{1}{2^m}}\right].$$

Từ $(1)$ suy ra $k \in A$. Vậy $\mathbb{N}^* \subset A$. Lại có $A \subset \mathbb{N}^*$. Vậy $A = \mathbb{N}^*$. $\square$

**Nhận xét.** Một số bạn phát hiện đề bài in nhầm $\mathbb{N}^*$ thành $\mathbb{N}$ và đã sửa lại đề như trên. Xin cảm ơn các bạn. *(Biểu dương các bạn có lời giải tốt từ Hà Nội, Thái Nguyên, Thanh Hóa, Đà Nẵng, Bà Rịa – Vũng Tàu, Quảng Ngãi, Kiên Giang, TP. Hồ Chí Minh — Đặng Hùng Thắng)*

## Bài T10/373

*Cho $a$ là số tự nhiên không nhỏ hơn $3$. Xét dãy số $(u_n)$ ($n = 1, 2, \dots$) có tính chất $u_1 = a$ và $u_{n+1} = u_n - \left[\dfrac{u_n}{2}\right] + 1$ với mọi $n = 1, 2, \dots$. Chứng minh rằng tồn tại $k \in \mathbb{N}^*$ sao cho $u_n = u_k$ với mọi $n \ge k$.*

**Lời giải.** Trước hết ta chứng minh nhận xét sau: nếu $u \in \mathbb{N}^*$, $u \ge 4$ thì $u > u - \left[\dfrac{u}{2}\right] + 1 \ge 3$.

Thật vậy vì $u \ge 4$ suy ra $\dfrac{u}{2} \ge 2$. Do đó $\left[\dfrac{u}{2}\right] \ge 2 > 1$. Bởi vậy $u > u - \left[\dfrac{u}{2}\right] + 1$.

Cũng từ $u \ge 4$ ta có $u = \dfrac{u}{2} + \dfrac{u}{2} \ge \dfrac{u}{2} + 2 \ge \left[\dfrac{u}{2}\right] + 2$. Bởi vậy $u - \left[\dfrac{u}{2}\right] + 1 \ge 3$.

Theo nhận xét trên ta thấy: nếu $u_n \ge 4$ thì $u_n > u_{n+1} \ge 3$. Chú ý $u_n \in \mathbb{Z}$ với mọi $n \in \mathbb{N}^*$. Suy ra tồn tại $u_k = 3$. Khi đó ta thấy ngay $u_n = 3$ với mọi $n \ge k$. Khẳng định đã được chứng minh. $\square$

*(Biểu dương các bạn có lời giải tốt từ Bắc Ninh, Quảng Ninh, Hà Nội, Vĩnh Phúc, Đắk Lắk, Phú Yên, Cần Thơ — Nguyễn Minh Đức)*

## Bài T11/373

*Xác định tất cả các đa thức với hệ số thực $P(x), Q(x)$ và $R(x)$ thỏa mãn điều kiện $\sqrt{P(x)} - \sqrt{Q(x)} = R(x)$ với mọi số thực $x$.*

**Lời giải** *(theo đa số các bạn).* Ta viết điều kiện bài ra dưới dạng $\sqrt{P(x)} = \sqrt{Q(x)} + R(x)$
$$\Leftrightarrow \begin{cases} P(x) \ge 0, Q(x) \ge 0, \sqrt{Q(x)} + R(x) \ge 0, \forall x \in \mathbb{R} \\ P(x) = Q(x) + (R(x))^2 + 2R(x)\sqrt{Q(x)}, \forall x \in \mathbb{R}. \end{cases}$$

Từ đó $R(x)\sqrt{Q(x)}$ là một hàm đa thức. Vậy hoặc $R(x) \equiv 0$ hoặc $Q(x) \equiv (M(x))^2$ với $M(x)$ là một đa thức.

- **Trường hợp $R(x) \equiv 0$:** từ điều kiện $\sqrt{P(x)} = \sqrt{Q(x)} + R(x)$ suy ra $P(x) \equiv Q(x)$, ta thu được $(P(x), Q(x), R(x)) = (T(x), T(x), 0)$ với $T(x)$ là đa thức không âm tùy ý trên $\mathbb{R}$.
- **Trường hợp $Q(x) \equiv (M(x))^2$:** (có thể chọn $M(x) \ge 0$ nếu $M$ không đổi dấu, hoặc $|M(x)|$). Thế vào điều kiện $\sqrt{P(x)} = \sqrt{Q(x)} + R(x)$, ta thu được $\sqrt{P(x)} = M(x) + R(x)$ hay $P(x) = (M(x) + R(x))^2, \forall x \in \mathbb{R}$.

Vậy $P(x) \equiv (N(x))^2$, trong đó $N(x)$ là một đa thức. Từ các điều kiện $Q(x) \equiv (M(x))^2$ và $P(x) \equiv (N(x))^2$, ta thu được $R(x) = N(x) - M(x)$, tức là
$$(P(x), Q(x), R(x)) = \bigl((N(x))^2, (M(x))^2, N(x) - M(x)\bigr)$$
với $M(x), N(x)$ là các đa thức tuỳ ý (không âm trên $\mathbb{R}$) thỏa mãn điều kiện bài ra. $\square$

*(Biểu dương các bạn có lời giải đúng: Trần Thế Khải (Hà Nội), Tạ Minh Tùng (Thái Bình), Võ Thành Văn (Thừa Thiên – Huế), Dương Văn An (Bà Rịa – Vũng Tàu), Mai Quốc Thắng (TP. Hồ Chí Minh) — Nguyễn Văn Mậu)*

## Bài T12/373

*Cho tứ diện $ABCD$ có trọng tâm $G$, bán kính mặt cầu ngoại tiếp $R$. Chứng minh rằng*
$$GA + GB + GC + GD + 4R \ge \frac{2}{\sqrt{6}}(AB + AC + AD + BC + CD + DB).$$

**Lời giải.** Trước hết, xin giới thiệu hai bổ đề:

**Bổ đề 1.** Nếu $G$ là trọng tâm của tứ diện $ABCD$ thì
$$GA^2 = \frac{3(AB^2 + AC^2 + AD^2) - (CD^2 + DB^2 + BC^2)}{16}.$$

*Chứng minh.* Gọi $G_a$ là trọng tâm của tam giác $BCD$. Ta có
$$GA^2 = \frac{9}{16}AG_a^2 = \frac{9}{16} \cdot \frac{1}{9}(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD})^2$$
$$= \frac{3(\overrightarrow{AB}^2 + \overrightarrow{AC}^2 + \overrightarrow{AD}^2) - (\overrightarrow{AC} - \overrightarrow{AD})^2 - (\overrightarrow{AD} - \overrightarrow{AB})^2 - (\overrightarrow{AB} - \overrightarrow{AC})^2}{16}$$
$$= \frac{3(AB^2 + AC^2 + AD^2) - (CD^2 + DB^2 + BC^2)}{16}.$$

**Bổ đề 2.** Nếu $O, G$ theo thứ tự là tâm mặt cầu ngoại tiếp và trọng tâm của tứ diện $ABCD$ thì
$$R^2 - OG^2 = \frac{GA^2 + GB^2 + GC^2 + GD^2}{4} = \frac{AB^2 + AC^2 + AD^2 + CD^2 + DB^2 + BC^2}{16}.$$

*Chứng minh.* Theo hệ thức Leibnitz, với mọi điểm $M$, ta có $MA^2 + MB^2 + MC^2 + MD^2 = GA^2 + GB^2 + GC^2 + GD^2 + 4MG^2$. Cho $M \equiv O$, ta được $OA^2 + OB^2 + OC^2 + OD^2 = GA^2 + GB^2 + GC^2 + GD^2 + 4OG^2$, suy ra
$$R^2 - OG^2 = \frac{GA^2 + GB^2 + GC^2 + GD^2}{4}. \qquad (1)$$
Từ bổ đề 1, suy ra
$$\frac{GA^2 + GB^2 + GC^2 + GD^2}{4} = \frac{AB^2 + AC^2 + AD^2 + CD^2 + DB^2 + BC^2}{16}. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

**Trở lại việc giải bài toán T12/373.** Ta có
$$R \cdot GA = OA \cdot GA \ge \overrightarrow{OA} \cdot \overrightarrow{GA} = \frac{OA^2 + GA^2 - OG^2}{2} = \frac{GA^2 + R^2 - OG^2}{2}.$$
Từ đó, theo các bổ đề 1 và 2, ta có
$$R \cdot GA \ge \frac{AB^2 + AC^2 + AD^2}{8}.$$

Theo BĐT Cauchy và BĐT Bunyakovski, ta có
$$\sqrt{6}(R + GA) \ge 2\sqrt{6}\sqrt{R \cdot GA} = \sqrt{3}\sqrt{8R \cdot GA} \ge \sqrt{3(AB^2 + AC^2 + AD^2)} \ge \sqrt{(AB + AC + AD)^2} = AB + AC + AD.$$

Tương tự:
$$\begin{cases} \sqrt{6}(R + GB) \ge BC + BD + BA; \\ \sqrt{6}(R + GC) \ge CD + CA + CB; \\ \sqrt{6}(R + GD) \ge DA + DB + DC. \end{cases}$$

Suy ra
$$GA + GB + GC + GD + 4R \ge \frac{2}{\sqrt{6}}(AB + AC + AD + BC + CD + DB).$$
Đẳng thức xảy ra khi và chỉ khi tứ diện $ABCD$ là đều. $\square$

**Nhận xét.** Đa số các bạn giải theo hướng sau:
$$\sum GA + 4R \ge 2\sqrt{\left(\sum GA\right) 4R} = 2\sqrt{4\left(\sum OA \cdot GA\right)} \ge 2\sqrt{4\left(\sum \overrightarrow{OA}\cdot \overrightarrow{GA}\right)} = 2\sqrt{4\left(\sum (\overrightarrow{OG} + \overrightarrow{GA})\overrightarrow{GA}\right)}$$
$$= 2\sqrt{4\left(\overrightarrow{OG}\left(\sum \overrightarrow{GA}\right) + \sum GA^2\right)} \ge 2\sqrt{4\left(\sum GA^2\right)} = 2\sqrt{\sum AB^2} \ge 2\sqrt{\frac{1}{6}\left(\sum AB\right)^2} = \frac{2}{\sqrt{6}}\sum AB.$$
Ngoài ra $\sqrt{6}(R + GA) \ge AB + AC + AD$ là một bất đẳng thức đẹp. *(Biểu dương các bạn có lời giải tốt từ Bắc Ninh, Vĩnh Phúc, Nam Định, Hà Nội, Nghệ An, Bình Định, Quảng Ngãi, Vĩnh Long — Nguyễn Minh Hà)*

## Bài L1/373

*Cho hệ cơ học như hình vẽ. Các vật 1 và vật 2 có cùng khối lượng $M$, các vật 3 và vật 4 có cùng khối lượng $m$. Bỏ qua mọi ma sát. Khối lượng các ròng rọc không đáng kể. Tìm gia tốc của mỗi vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-10-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/373">
  <figcaption>Hình vẽ Bài L1/373</figcaption>
</figure>

**Lời giải.** Do tính đối xứng, gia tốc các vật 1 và vật 2 bằng nhau, gia tốc các vật 3 và vật 4 bằng nhau. Khi vật 1 và vật 2 dịch chuyển được một đoạn $S$ thì vật 3 và vật 4 cũng chuyển động theo phương thẳng đứng một đoạn bằng $S$. Gia tốc vật 3 và vật 4 theo phương ngang cũng bằng gia tốc của vật 1 và vật 2.

Chọn hệ trục tọa độ có trục $Ox$ nằm ngang, trục $Oy$ hướng thẳng đứng xuống. Ta có $a_1 = a_2 = a$; $a_{3y} = a_{4y} = a$.

Phương trình định luật 2 Newton cho vật 1 và vật 3 có dạng:
$$\begin{aligned} T - N &= Ma & (1) \\ N &= m a_{3x} = ma & (2) \\ mg - T &= m a_{3y} = ma & (3) \end{aligned}$$

Cộng theo vế ba phương trình trên ta được
$$a = \frac{m}{M + 2m}g.$$

Gia tốc của vật 3 và 4 có độ lớn: $a_3 = a_4 = a\sqrt{2}$. Vectơ gia tốc của vật 3 và vật 4 hợp với phương ngang một góc $\alpha$ với $\tan\alpha = \dfrac{a_{3y}}{a_{3x}} = 1 \Rightarrow \alpha = 45^\circ$. $\square$

*(Biểu dương các bạn có lời giải tốt từ Hải Dương, Đắk Lắk, Quảng Ngãi, Hà Tĩnh, Thanh Hóa, Vĩnh Phúc, Bình Định, TP. Hồ Chí Minh — Nguyễn Xuân Quang)*

## Bài L2/373

*Một gương cầu lõm có tiêu cự $f = 12\text{ cm}$, ảnh của vật $AB$ hứng được trên màn ảnh là $A_1B_1 = 9\text{ mm}$. Nếu đặt giữa vật và gương một bản mặt song song trong suốt có độ dày $e = 2\text{ cm}$ và có chiết suất $n$ thì phải dịch chuyển màn ảnh đi một đoạn $13\text{ cm}$ mới hứng được ảnh của vật là $A_2B_2 = 12\text{ mm}$. Hãy tính chiết suất $n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-10-l2.svg' | relative_url }}" alt="Hình vẽ Bài L2/373">
  <figcaption>Hình vẽ Bài L2/373</figcaption>
</figure>

**Lời giải** *(theo bạn Lê Văn Giang, 12F, THPT chuyên Lam Sơn, Thanh Hoá).*

Khi chưa đặt bản mặt song song, sơ đồ tạo ảnh: $AB \xrightarrow[d ;\, d']{G} A_1B_1$. Ta có
$$d' = \frac{df}{d - f}, \qquad (1)$$
$$K_1 = \frac{f}{f - d}; \qquad |K_1| = \frac{A_1B_1}{AB} = \frac{0{,}9}{AB}. \qquad (2)$$

Khi đặt bản mặt song song, sơ đồ tạo ảnh:
$$AB \xrightarrow{\text{BMSS}} A'_1B'_1 \xrightarrow[(d - \Delta d)]{G} A'_2B'_2 \xrightarrow[(d' + a - \Delta d)]{\text{BMSS}} A_2B_2$$
với $\Delta d$ là độ dịch chuyển so với vật của ảnh tạo bởi bản mặt song song:
$$\Delta d = e\left(1 - \frac{1}{n}\right), \qquad (3)$$
còn $a = 13\text{ cm}$.

Ta có
$$d' + a - \Delta d = \frac{(d - \Delta d)f}{d - \Delta d - f}, \qquad (4)$$
$$K_2 = \frac{f}{f - (d - \Delta d)}; \qquad |K_2| = \frac{A_2B_2}{AB} = \frac{1{,}2}{AB}. \qquad (5)$$

Từ $(2)$ và $(5)$ ta được $\left|\dfrac{K_1}{K_2}\right| = \dfrac{0{,}9}{1{,}2} = \dfrac{3}{4}$. Suy ra $\dfrac{f - (d - \Delta d)}{f - d} = \dfrac{3}{4}$ hay $d = f + 4\Delta d$. $\qquad (6)$

Từ $(1)$, $(4)$ và $(6)$ ta có phương trình
$$(\Delta d)^2 - 13(\Delta d) + 12 = 0.$$

Phương trình này cho $\Delta d = 12\text{ cm}$ và $\Delta d = 1\text{ cm}$.

- Với $\Delta d = 12\text{ cm}$, từ $(3)$ suy ra $n = -\dfrac{1}{5}$ (loại).
- Với $\Delta d = 1\text{ cm}$, từ $(3)$ suy ra $n = 2$.

Chiết suất của chất làm bản mặt song song là $n = 2$. $\square$

*(Biểu dương các bạn có lời giải tốt từ Vĩnh Phúc, Hải Dương, Thanh Hóa, Nghệ An, Đồng Tháp, TP. Hồ Chí Minh, Bình Định, Quảng Ngãi — Nguyễn Văn Thuận)*
