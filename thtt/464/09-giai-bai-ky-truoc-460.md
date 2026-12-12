---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 460)"
slug: 09-giai-bai-ky-truoc-460
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 464
month: "02"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/464/09-giai-bai-ky-truoc-460/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/460
Cho $a$ là một số tự nhiên gồm các chữ số khác nhau và $b$ là số gồm các chữ số của $a$ nhưng theo một thứ tự khác. Biết $a - b = \underbrace{111\dots 1}_{n}$ ($n$ chữ số $1$, $n$ là số nguyên dương), tìm giá trị lớn nhất của $n$.

**Lời giải.** Gọi tổng các chữ số của $a$ và $b$ tương ứng là $s(a)$ và $s(b)$. Do tổng các chữ số của một số có cùng số dư với số đó nên $a - s(a) = 9r$ và $b - s(b) = 9t$. Theo giả thiết có $s(a) = s(b)$ nên $a - b = 9(r - t)$ chia hết cho $9$, do đó số $\overline{11\dots 11}$ chia hết cho $9$, mà tổng các chữ số của số $\overline{11\dots 11}$ bằng $n$ nên $n$ chia hết cho $9$. Do $a$ gồm các chữ số khác nhau nên $n \le 10$. Suy ra $n = 9$. Điều này xảy ra, chẳng hạn với $a = 9087654321$ và $b = 8976543210$, hoặc $a = 1987654320$ và $b = 1876543209$. $\square$

*Nhận xét.* Một số bạn khi giải đã đưa thêm yêu cầu sắp thứ tự các chữ số của $a$, hoặc tìm được $n = 9$ nhưng không chỉ ra sự tồn tại của các số $a$ và $b$ như thế. Các bạn có lời giải tốt đến từ Hà Tĩnh, Phú Yên, TP. Hồ Chí Minh *(Ngô Đức Hoàng, Nguyễn Thị Thùy Trang, Thiều Thị Hạnh Nguyên, Nguyễn Trần Gia Mỹ, Ngô Võ Hoàng Việt)*.

*Việt Hải*

---

## Bài T2/460
Tìm các số nguyên dương $x, y, z$ sao cho: $(x - y)^3 + (y - z)^3 + 3|z - x| = 27$.

**Lời giải.** Vì $(x - y) + (y - z) + (z - x) = 0$ là số chẵn nên trong ba số $(x - y), (y - z), (z - x)$ hoặc là cùng chẵn, hoặc là có hai số lẻ và một số chẵn. Mặt khác, $(x - y)^3$ và $(x - y)$; $(y - z)^3$ và $(y - z)$; $3|z - x|$ và $(z - x)$ cùng có tính chẵn lẻ nên vế trái của đẳng thức đã cho, tức $(x - y)^3 + (y - z)^3 + |z - x|$ luôn là số chẵn, trong khi đó $27$ (vế phải) là số lẻ. Vậy không tồn tại các số nguyên $x, y, z$ thỏa mãn đề bài. $\square$

*Nhận xét.* Bài toán rất đơn giản nhưng nhiều bạn chia trường hợp không hợp lý, lập luận chưa rõ ràng. Nhiều bạn từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi có lời giải tốt.

*Nguyễn Xuân Bình*

---

## Bài T3/460
Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng

$$2\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge \frac{a}{c} + \frac{c}{b} + \frac{b}{a} + 3. \qquad (*)$$

**Lời giải.**

*Cách 1.* (Của bạn *Tạ Kim Thanh Hiền*, 7A4, THCS Yên Lạc, Vĩnh Phúc). Ta có:

$$(*) \Leftrightarrow 4\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \ge 2\left(\frac{a}{c} + \frac{c}{b} + \frac{b}{a} + 3\right)$$

$$\Leftrightarrow 3\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a} - \frac{a}{c} - \frac{c}{b} - \frac{b}{a}\right) + \left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{a}{c} + \frac{c}{b} + \frac{b}{a} - 6\right) \ge 0$$

$$\Leftrightarrow 3(a - b)(b - c)(c - a) + \left[a(b - c)^2 + b(c - a)^2 + c(a - b)^2\right] \ge 0$$

(do $a, b, c$ dương, quy đồng và bỏ mẫu số).

Mặt khác, dễ thấy với mọi $x, y, z$ thỏa mãn $x + y + z = 0$ thì $3xyz = x^3 + y^3 + z^3$. Suy ra:

$$3(a - b)(b - c)(c - a) = (a - b)^3 + (b - c)^3 + (c - a)^3.$$

Do đó

$$(*) \Leftrightarrow (a - b)^2(a - b + c) + (b - c)^2(b - c + a) + (c - a)^2(c - a + b) \ge 0.$$

BĐT trên luôn đúng với mọi $a, b, c$ là ba cạnh của một tam giác. Đẳng thức xảy ra khi $a = b = c$. Vậy $(*)$ được chứng minh.

*Cách 2.* (Của bạn *Lê Tuấn Tú*, 8T, THPT Dân Lập Lương Thế Vinh, Hà Nội). Ta có $(*)$ tương đương với:

$$2(a^2c + b^2a + c^2b) \ge a^2b + c^2a + b^2c + 3abc$$

$$\Leftrightarrow a^2(c - b) + b^2(a - c) + c^2(b - a) \ge ac(b - a) + ab(c - b) + bc(a - c)$$

$$\Leftrightarrow a(c - b)(a - b) + b(a - c)(b - c) + c(b - a)(c - a) \ge 0.$$

Mặt khác, do $a, b, c$ là độ dài ba cạnh của một tam giác nên tồn tại ba số dương $x, y, z$ thỏa mãn:

$$\begin{cases} a + b - c = 2z > 0 \\ b + c - a = 2x > 0 \\ c + a - b = 2y > 0 \end{cases} \Rightarrow \begin{cases} a = y + z \\ b = z + x \\ c = x + y. \end{cases}$$

Thay vào BĐT trên ta được:

$$(y + z)(y - z)(y - x) + (x + z)(z - x)(z - y) + (x + y)(x - y)(x - z) \ge 0$$

$$\Leftrightarrow (y^2 - z^2)(y - x) + (z^2 - x^2)(z - y) + (x^2 - y^2)(x - z) \ge 0$$

$$\Leftrightarrow x^3 + y^3 + z^3 - 2yz^2 - 2xy^2 - 2x^2z + xz^2 + x^2y + y^2z \ge 0$$

$$\Leftrightarrow x(x - z)^2 + y(y - x)^2 + z(z - y)^2 \ge 0,$$

BĐT đúng với mọi $x, y, z$ dương, đẳng thức xảy ra khi $x = y = z$ (khi đó $a = b = c$). Vậy $(*)$ được chứng minh. $\square$

*Nhận xét.* Có nhiều bạn tham gia giải bài toán này nhưng chỉ có hai bạn *Thanh Hiền* và *Tuấn Tú* giải đúng. Các bạn khác đã mắc phải một trong các sai lầm cơ bản sau:
- $a, b, c$ chỉ có vai trò hoán vị vòng quanh, không có vai trò như nhau nên không thể giả thiết $a \le b \le c$.
- Do $B \ge C$ nên $A \ge B \Leftrightarrow A \ge C$ (thực chất đây chỉ là "bắc cầu" nên chỉ có thể "suy ra" mà không thể "tương đương").
- $A \ge B;\; C \ge D \Rightarrow A - C \ge B - D$.
- $(a - b)(b - c)(c - a) \ge 0$ luôn đúng do $a, b, c$ là độ dài ba cạnh của một tam giác.

*Nguyễn Anh Quân*

---

## Bài T4/460
Xét tam giác $ABC$ thay đổi, cân tại $A$, nội tiếp đường tròn $(O; R)$ cho trước. Kẻ $BH$ vuông góc với $AC$ tại $H$. Tìm giá trị lớn nhất của độ dài đoạn thẳng $BH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/t4-460.svg' | relative_url }}" alt="Hình vẽ Bài T4/460">
  <figcaption>Hình vẽ Bài T4/460</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Gọi $I$ là trung điểm của $BC$. Kẻ đường kính $AD$. Ta có

$$BH = BC\sin C = 2BI\cos\frac{A}{2} = 2AB\sin\frac{A}{2}\cos\frac{A}{2} = 2AD\cos\frac{A}{2} \cdot \sin\frac{A}{2} \cdot \cos\frac{A}{2} = 4R \cdot \cos^2\frac{A}{2} \cdot \sin\frac{A}{2}.$$

Mặt khác, sử dụng bất đẳng thức Cauchy cho các số dương, ta có

$$1 = \sin^2\frac{A}{2} + \frac{1}{2}\cos^2\frac{A}{2} + \frac{1}{2}\cos^2\frac{A}{2} \ge 3\sqrt[3]{\frac{1}{4}\sin^2\frac{A}{2} \cdot \cos^4\frac{A}{2}}.$$

Suy ra $\cos^2\dfrac{A}{2} \cdot \sin\dfrac{A}{2} \le \dfrac{2\sqrt{3}}{9}$, từ đó $BH \le \dfrac{8R\sqrt{3}}{9}$.

Vậy độ dài $BH$ lớn nhất bằng $\dfrac{8R\sqrt{3}}{9}$, xảy ra khi $\sin\dfrac{A}{2} = \dfrac{\sqrt{2}}{2}\cos\dfrac{A}{2}$, hay $\tan\dfrac{A}{2} = \dfrac{\sqrt{2}}{2}$.

*Cách 2.* (Theo bạn *Bùi Thị Liễu Dương*, 9A4, THCS Yên Lạc, Vĩnh Phúc). Kẻ đường kính $AD$, gọi $I, K$ lần lượt là trung điểm của $BC, HC$. Dễ thấy $IK = \dfrac{1}{2}BH$.

Đặt $AI = x$. Dễ thấy $IK \parallel DC$, áp dụng định lí Thalès cho tam giác $ACD$, ta có $\dfrac{IK}{CD} = \dfrac{AI}{AD}$.

Suy ra $BH = 2IK = \dfrac{2 \cdot CD \cdot AI}{AD}$.

Mặt khác, tam giác $ACD$ vuông tại $C$ có $CI$ là đường cao, nên $CD^2 = DI \cdot DA = 2R(2R - x)$.

Vậy $BH^2 = \dfrac{8R(2R - x)x^2}{(2R)^2} = \dfrac{8}{R} \cdot \dfrac{x}{2} \cdot \dfrac{x}{2} \cdot (2R - x)$.

Áp dụng BĐT Cauchy cho các số dương ta có

$$BH^2 \le \frac{8}{R} \cdot \frac{\left(\dfrac{x}{2} + \dfrac{x}{2} + 2R - x\right)^3}{27} = \frac{64R^2}{27}.$$

Vậy $BH \le \dfrac{8R\sqrt{3}}{9}$, đẳng thức xảy ra khi và chỉ khi $\dfrac{x}{2} = 2R - x$, hay $x = \dfrac{4R}{3}$. $\square$

*Nhận xét.* Đa số các bạn gửi lời giải về Tòa soạn đều cho lời giải chưa chặt chẽ, phụ thuộc vào hình vẽ (bỏ sót trường hợp góc $BAC$ tù). Ngoài bạn *Dương*, bạn *Lê Tuấn Tú* (8T, THPT DL Lương Thế Vinh, Hà Nội) cũng cho lời giải tốt.

*Nguyễn Thanh Hồng*

---

## Bài T5/460
Giải hệ phương trình:

$$\begin{cases} \dfrac{7}{2} + \dfrac{3y}{x + y} = \sqrt{x} + 4\sqrt{y} & (1) \\ (x^2 + y^2)(x + 1) = 4 + 2xy(x - 1) & (2) \end{cases}$$

**Lời giải.** ĐK: $x \ge 0,\; y \ge 0$ và $x + y \ne 0$ $(*)$. Ta có

$$(2) \Leftrightarrow x^3 - 2x^2y + xy^2 + x^2 + y^2 + 2xy = 4 \Leftrightarrow x(x - y)^2 + (x + y)^2 = 4.$$

Từ điều kiện $(*)$ suy ra $x(x - y)^2 \ge 0,\; x + y > 0$. Do đó $(x + y)^2 \le 4 \Rightarrow 0 < x + y \le 2$.

Từ đó suy ra $\dfrac{7}{2} + \dfrac{3y}{x + y} \ge \dfrac{7 + 3y}{2}$ $(3)$.

Áp dụng bất đẳng thức Cauchy với hai số không âm, ta có: $\sqrt{x} \le \dfrac{x + 1}{2};\; 4\sqrt{y} \le 2(y + 1)$.

Cộng theo vế hai bất đẳng thức trên, ta được

$$\sqrt{x} + 4\sqrt{y} \le \frac{x + 1}{2} + 2(y + 1) = \frac{(x + y) + 5 + 3y}{2} \le \frac{7 + 3y}{2} \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra: $\sqrt{x} + 4\sqrt{y} \le \dfrac{7}{2} + \dfrac{3y}{x + y}$.

Kết hợp với $(1)$ thì đẳng thức phải xảy ra, tức là

$$\begin{cases} x + y = 2 \\ x = 1 \\ y = 1 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1 \end{cases} \quad (\text{thỏa mãn } (*)).$$

Vậy hệ phương trình có nghiệm duy nhất $\begin{cases} x = 1 \\ y = 1. \end{cases}$

*Nhận xét.* Đa số các bạn tham gia đều vận dụng bất đẳng thức Cauchy hoặc Bunyakovsky và cho đáp số đúng. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Vĩnh Phúc, Phú Thọ, Nghệ An, Kon Tum.

*Phạm Thị Bạch Ngọc*

---

## Bài T6/460
Chứng minh rằng với mọi $m > 1$, phương trình sau có nghiệm duy nhất

$$x^3 - 3\sqrt[3]{3x + 2m} = 2m \qquad (1)$$

**Lời giải.** Đặt $\sqrt[3]{3x + 2m} = y$, ta có: $\begin{cases} x^3 - 3y = 2m \\ y^3 - 3x = 2m. \end{cases}$

Trừ từng vế hai phương trình ta được:

$$(x - y)(x^2 + xy + y^2 + 3) = 0 \Leftrightarrow x - y = 0 \Leftrightarrow x = y$$

(vì $x^2 + xy + y^2 + 3 > 0\;\; \forall x, y$). Do đó

$$(1) \Leftrightarrow x^3 - 3x = 2m \qquad (2).$$

Đặt $y = f(x) = x^3 - 3x$. Khi đó: $f'(x) = 3x^2 - 3 = 0 \Leftrightarrow x = \pm 1$, ta có bảng biến thiên của $f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/t6-460-bbt.svg' | relative_url }}" alt="Bảng biến thiên của f(x) = x^3 - 3x trong Bài T6/460">
  <figcaption>Bảng biến thiên của hàm số $f(x) = x^3 - 3x$</figcaption>
</figure>

Từ bảng biến thiên ta thấy, với $m > 1$ thì $2m > 2$ nên đường thẳng $y = 2m$ cắt đồ thị $(C)$ của $f(x)$ tại đúng một điểm. Do đó PT $(2)$ có nghiệm duy nhất, vậy PT $(1)$ có nghiệm duy nhất. $\square$

*Nhận xét.*
1. Có thể chứng minh $\sqrt[3]{3x + 2m} = x$ như sau: Viết $(1)$ dưới dạng $x^3 + 3x = 3x + 2m + 3\sqrt[3]{3x + 2m}$ $(3)$. Xét hàm $g(t) = t^3 + 3t$, có $g'(t) = 3t^2 + 3 > 0\;\; \forall t$, suy ra $g(t)$ đồng biến trên $\mathbb{R}$. Do đó $(3) \Leftrightarrow g(x) = g\left(\sqrt[3]{3x + 2m}\right) \Leftrightarrow x = \sqrt[3]{3x + 2m}$.
2. Có thể chứng minh $(2)$ có nghiệm duy nhất bằng cách: Do $(2)$ là PT bậc ba nên có ít nhất $1$ nghiệm. Giả sử $x_1$ và $x_2$ đều là nghiệm của $(2)$, ta được hai đẳng thức, trừ từng vế hai đẳng thức này, ta cũng suy ra được $x_1 = x_2$.
3. Rất đông các bạn từ nhiều tỉnh, thành phố gửi lời giải ngắn gọn và chính xác.

*Trần Hữu Nam*

---

## Bài T7/460
Tìm tất cả các giá trị của tham số $p$ và $q$ sao cho với các giá trị đó hệ phương trình

$$\begin{cases} x^2 + y^2 + 5 = q^2 + 2x - 4y & (1) \\ x^2 + (12 - 2p)x + y^2 = 2py + 12p - 2p^2 - 27 & (2) \end{cases}$$

có hai nghiệm $(x_1; y_1)$ và $(x_2; y_2)$ thỏa mãn điều kiện $x_1^2 + y_1^2 = x_2^2 + y_2^2$.

**Lời giải.** *(Theo đa số các bạn).* Vì $(x_1; y_1)$ và $(x_2; y_2)$ là nghiệm của hệ thỏa mãn điều kiện $x_1^2 + y_1^2 = x_2^2 + y_2^2$ nên thay vào $(1)$, ta thu được

$$\begin{cases} x_1^2 + y_1^2 + 5 = q^2 + 2x_1 - 4y_1 & (3) \\ x_2^2 + y_2^2 + 5 = q^2 + 2x_2 - 4y_2 & (4) \end{cases}$$

Trừ vế theo vế $(3)$ và $(4)$, ta thu được

$$q^2 + 2x_1 - 4y_1 - q^2 - 2x_2 + 4y_2 = 0 \Leftrightarrow \frac{x_1 - x_2}{y_1 - y_2} = 2 \qquad (5)$$

Tương tự, thay $(x_1; y_1)$ và $(x_2; y_2)$ vào $(2)$, ta thu được

$$\begin{cases} x_1^2 + (12 - 2p)x_1 + y_1^2 = 2py_1 + 12p - 2p^2 - 27 & (6) \\ x_2^2 + (12 - 2p)x_2 + y_2^2 = 2py_2 + 12p - 2p^2 - 27 & (7) \end{cases}$$

Trừ vế theo vế $(6)$ và $(7)$, ta thu được

$$(x_1 - x_2)(12 - 2p) = 2p(y_1 - y_2) \qquad (8)$$

Từ $(5)$ và $(8)$ suy ra $\dfrac{x_1 - x_2}{y_1 - y_2} = 2 = \dfrac{p}{6 - p} \Leftrightarrow p = 4$.

Thay $p = 4$ vào hệ đã cho, ta thu được

$$\begin{cases} (x - 1)^2 + (y + 2)^2 = q^2 & (9) \\ (x + 2)^2 + (y - 4)^2 = 9 & (10) \end{cases}$$

Nhận xét rằng $(9)$ là phương trình đường tròn tâm $I(1, -2)$ bán kính $|q|$, còn $(10)$ là phương trình đường tròn tâm $J(-2, 4)$ bán kính $3$. Để hệ $(9)$–$(10)$ có hai nghiệm thì hai đường tròn này phải cắt nhau tại hai điểm hay

$$||q| - 3| < IJ < |q| + 3 \Leftrightarrow ||q| - 3| < \sqrt{(-2 - 1)^2 + (4 + 2)^2} < |q| + 3$$

$$\Leftrightarrow 3\sqrt{5} - 3 < |q| < 3 + 3\sqrt{5}.$$

*Kết luận.* Các giá trị của tham số $p$ và $q$ sao cho ứng với các giá trị đó, hệ phương trình có hai nghiệm $(x_1, y_1)$ và $(x_2, y_2)$ thỏa mãn điều kiện $x_1^2 + y_1^2 = x_2^2 + y_2^2$ là $p = 4$ và $|q| \in (3\sqrt{5} - 3,\; 3\sqrt{5} + 3)$. $\square$

*Nhận xét.* Nhiều bạn từ Bắc Giang, Đồng Tháp, Hà Nội, Hà Tĩnh, Hưng Yên, Long An, Nam Định, Nghệ An, Phú Thọ, Thái Nguyên, Thanh Hóa có lời giải đúng.

*Nguyễn Văn Mậu*

---

## Bài T8/460
Cho tam giác $ABC$ có $BC = a,\; CA = b,\; AB = c$. Gọi $R, r, p$ lần lượt là bán kính đường tròn ngoại tiếp, bán kính đường tròn nội tiếp, nửa chu vi của tam giác đó. Chứng minh rằng:

$$\frac{ab + bc + ca}{p^2 + 9Rr} \ge \frac{4}{5}.$$

Đẳng thức xảy ra khi nào?

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/t8-460.svg' | relative_url }}" alt="Hình vẽ Bài T8/460">
  <figcaption>Hình vẽ Bài T8/460</figcaption>
</figure>

Giả sử $I$ là tâm đường tròn nội tiếp tam giác $ABC$. $M, N$ là tiếp điểm của đường tròn $(I)$ với các cạnh $CA$ và $CB$ tương ứng. Khi đó $CM = CN = p - c$. Xét tam giác vuông $ICM$ có $IC^2 = \dfrac{(p - c)^2}{\cos^2 \dfrac{C}{2}} = \dfrac{2(p - c)^2}{1 + \cos C}$. Sử dụng định lý côsin cho tam giác $ABC$ ta có:

$$1 + \cos C = 1 + \frac{a^2 + b^2 - c^2}{2ab} = \frac{2p(p - c)}{ab}.$$

Do đó $IC^2 = \dfrac{(p - c)ab}{p} = ab - \dfrac{abc}{p}$.

Mặt khác $abc = 4RS_{ABC} = 4Rpr$, suy ra $IC^2 = ab - 4Rr$. Tương tự ta cũng có:

$$IB^2 = ac - 4Rr;\qquad IA^2 = bc - 4Rr \qquad (1)$$

Áp dụng định lý Leibniz cho $\triangle ABC$ ta được

$$IG^2 = \frac{1}{3}(IA^2 + IB^2 + IC^2) - \frac{1}{9}(a^2 + b^2 + c^2) \qquad (2)$$

(với $G$ là trọng tâm $\triangle ABC$).

Từ $(1)$ và $(2)$ suy ra

$$IG^2 = \frac{1}{3}(ab + bc + ca) - 4Rr - \frac{1}{9}(a^2 + b^2 + c^2)$$

$$\Rightarrow 9IG^2 = 3(ab + bc + ca) - 36Rr - (4p^2 - 2ab - 2bc - 2ca) = 5(ab + bc + ca) - 4(p^2 + 9Rr) \ge 0.$$

Từ đó $5(ab + bc + ca) \ge 4(p^2 + 9Rr)$, dẫn đến $\dfrac{ab + bc + ca}{p^2 + 9Rr} \ge \dfrac{4}{5}$ (đpcm).

Đẳng thức xảy ra khi và chỉ khi $I \equiv G$, hay $\triangle ABC$ là tam giác đều. $\square$

*Nhận xét.* Đa số các bài giải gửi về Tòa soạn đều sử dụng BĐT Schur bậc ba hoặc sử dụng phương pháp chuẩn hóa bất đẳng thức. Rất nhiều bạn ở Hà Nội, Vĩnh Phúc, Bắc Ninh, Phú Thọ, Hưng Yên, Hà Nam, Nam Định, Nghệ An, Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Quảng Nam, Bình Định, Phú Yên, Vĩnh Long, Bà Rịa – Vũng Tàu có lời giải gọn đẹp.

*Hồ Quang Vinh*

---

## Bài T9/460
Cho ba số thực dương $a, b, c$ thỏa mãn $abc \ge 1$. Chứng minh rằng

$$\frac{a^4b^2c^2}{bc + 1} + \frac{b^4c^2a^2}{ca + 1} + \frac{c^4a^2b^2}{ab + 1} \ge \frac{3}{2}.$$

**Lời giải.** Vì $abc \ge 1$ nên

$$S = (abc)^2\left(\frac{a^2}{bc + 1} + \frac{b^2}{ca + 1} + \frac{c^2}{ab + 1}\right) \ge \frac{a^2}{bc + 1} + \frac{b^2}{ca + 1} + \frac{c^2}{ab + 1}.$$

Áp dụng bất đẳng thức Bunyakovsky cho hai dãy số thực $\dfrac{a}{\sqrt{bc + 1}};\; \dfrac{b}{\sqrt{ca + 1}};\; \dfrac{c}{\sqrt{ab + 1}}$ và $\sqrt{bc + 1};\; \sqrt{ca + 1};\; \sqrt{ab + 1}$, ta được

$$(a + b + c)^2 \le \left(\frac{a^2}{bc + 1} + \frac{b^2}{ca + 1} + \frac{c^2}{ab + 1}\right)(ab + bc + ca + 3).$$

Do đó và theo bất đẳng thức Schwarz, ta có:

$$S \ge \frac{a^2}{bc + 1} + \frac{b^2}{ca + 1} + \frac{c^2}{ab + 1} \ge \frac{(a + b + c)^2}{ab + bc + ca + 3}.$$

Lại có $(a + b + c)^2 \ge 3(ab + bc + ca)$, dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Mặt khác áp dụng bất đẳng thức Cauchy cho ba số dương, ta có: $ab + bc + ca \ge 3\sqrt[3]{(abc)^2} \ge 3$, suy ra: $ab + bc + ca + 3 \le 2(ab + bc + ca)$, đẳng thức xảy ra khi và chỉ khi $\begin{cases} abc = 1 \\ a = b = c \end{cases} \Leftrightarrow a = b = c = 1$.

Ta được

$$S \ge \frac{(a + b + c)^2}{ab + bc + ca + 3} \ge \frac{3(ab + bc + ca)}{2(ab + bc + ca)} = \frac{3}{2}.$$

Bất đẳng thức trong đầu bài được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét.*
1. Từ bất đẳng thức hiển nhiên $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ dễ dàng suy ra $(a + b + c)^2 \ge 3(ab + bc + ca)$; đẳng thức xảy ra khi và chỉ khi $a = b = c$.
2. Với $x; y; z$ dương, áp dụng bất đẳng thức Bunyakovsky cho hai dãy số thực $\dfrac{a}{\sqrt{x}};\; \dfrac{b}{\sqrt{y}};\; \dfrac{c}{\sqrt{z}}$ và $\sqrt{x};\; \sqrt{y};\; \sqrt{z}$, ta được bất đẳng thức Schwarz $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} \ge \dfrac{(a + b + c)^2}{x + y + z}$; đẳng thức xảy ra khi và chỉ khi $\dfrac{a}{x} = \dfrac{b}{y} = \dfrac{c}{z}$.

*Nguyễn Anh Dũng*

---

## Bài T10/460
Tìm tất cả các số $k$ nguyên dương sao cho tồn tại $2015$ số nguyên dương phân biệt thỏa mãn tổng của $2015$ số này chia hết cho tổng của $k$ số phân biệt bất kỳ trong $2015$ số đó.

**Lời giải.** Ta thấy ngay $k \le 2015$.
- Với $k = 2015$ thì hiển nhiên thỏa mãn.
- Với $k = 1$. Ta chứng minh bằng quy nạp theo $n$ rằng: Với mọi $n \ge 3$ luôn tồn tại $n$ số nguyên dương phân biệt sao cho tổng của chúng chia hết cho bất kỳ số nào trong $n$ số đó.
  Thật vậy với $n = 3$ thì $3$ số $1, 2, 3$ thỏa mãn. Giả sử khẳng định đúng với $n$: tồn tại $n$ số $a_1, a_2, \dots, a_n$ sao cho $S = \sum_{i=1}^n a_i$ chia hết cho $a_i$ $\forall i = 1, 2, \dots, n$. Xét $n + 1$ số: $a_1, a_2, \dots, a_n, S$ thì tổng $n + 1$ số này là $2S$ chia hết cho $a_1, a_2, \dots, a_n$ và $S$. Vậy khẳng định đúng với $n + 1$.
- Với $2 \le k \le 2014$. Ta chứng minh không tồn tại. Giả sử tồn tại và giả sử $a_1 < a_2 < \dots < a_{2015}$.
  Đặt $t = \min\{a_2 - a_1,\; a_3 - a_2,\; \dots,\; a_{2014} - a_{2013}\}$ và $i_0$ là chỉ số mà $t = a_{i_0 + 1} - a_{i_0}$.
  Xét $2012$ số $a_i$ khác $a_{2015}, a_{i_0}, a_{i_0 + 1}$. Chọn $k - 2$ số $a_i$ trong các số này chẳng hạn $a_{i_1}, \dots, a_{i_{k-2}}$ (lưu ý rằng $k \le 2014$).
  Đặt $A = a_{i_1} + \dots + a_{i_{k-2}} + a_{i_0} + a_{2015}$, $B = a_{i_1} + \dots + a_{i_{k-2}} + a_{i_0 + 1} + a_{2015}$ và $M = \text{BCNN}(A, B)$. Theo giả thiết $S \vdots A,\; S \vdots B$ nên $S \vdots M$, suy ra $S \ge M$ $(1)$. Lại có

$$M = \frac{AB}{(A, B)} \ge \frac{AB}{B - A} \ge \frac{(a_{2015} + a_{i_0})(a_{2015} + a_{i_0 + 1})}{a_{i_0 + 1} - a_{i_0}} \qquad (2)$$

Chú ý rằng

$$a_{2015} > a_{2014} = a_{2014} - a_{2013} + a_{2013} - a_{2012} + \dots + a_2 - a_1 + a_1 \ge 2013t + a_1 > 2013t$$

và $a_{i_0 + 1} = t + a_{i_0} > t$. Do đó $a_{2015} + a_{i_0 + 1} > 2014t$ $(3)$.

Thành thử từ $(2)$ và $(3)$ ta được

$$M > \frac{(a_{2015} + a_{i_0}) \cdot 2014t}{t} = 2014(a_{2015} + a_{i_0}) > \underbrace{a_{2015} + \dots + a_{2015}}_{2014\text{ số}} + a_{i_0} > a_1 + a_2 + \dots + a_{2015} = S \qquad (4).$$

Điều này mâu thuẫn với $(1)$.

*Đáp số:* $k = 1$ hoặc $k = 2015$. $\square$

*Nhận xét.* Chỉ có $4$ bạn tham gia giải bài toán này, các bạn đều cho đáp số đúng tuy nhiên lời giải chưa chặt chẽ. Lời giải ở trên là của tác giả bài toán.

*Đặng Hùng Thắng*

---

## Bài T11/460
Tìm hằng số $k$ lớn nhất để bất đẳng thức

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + 1 + 2k \ge (k + 2)\sqrt{a + b + c + 1}$$

luôn đúng với mọi số thực dương $a, b, c$ và $abc = 1$.

**Lời giải.** Giả sử $k$ là số thực thỏa mãn bài toán.

Xét $a = b = n,\; c = \dfrac{1}{n^2}$ với $n \in \mathbb{R}^+$.

Ta có $\dfrac{2}{n} + n^2 + 1 + 2k \ge (k + 2)\sqrt{2n + \dfrac{1}{n^2} + 1}$. Suy ra

$$f(n) = \frac{\dfrac{2}{n} + n^2 + 1 + 2k}{\sqrt{2n + \dfrac{1}{n^2} + 1}} \ge k + 2 \quad \text{đúng với mọi } n \in \mathbb{R}^+.$$

Mặt khác $\lim\limits_{n \to 0^+} f(n) = 2$. Do đó $2 \ge k + 2$, suy ra $k \le 0$.

Ta chứng minh $k = 0$ là số thỏa mãn bài toán, tức là

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + 1 \ge 2\sqrt{a + b + c + 1} \qquad (a, b, c \in \mathbb{R}^+,\; abc = 1) \qquad (1)$$

Không mất tính tổng quát ta giả sử $a \ge b \ge c$.

Ta có: $a^3 \ge abc \ge c^3 \Rightarrow a^3 \ge 1 \ge c^3 \Rightarrow a \ge 1 \ge c \Rightarrow (a - 1)(c - 1) \le 0 \Leftrightarrow a + c \ge ac + 1 \Rightarrow ab + bc \ge abc + b = 1 + b$.

Do đó:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + 1 = bc + ca + ab + 1 = (ab + bc) + (ca + 1) \ge 2\sqrt{(ab + bc)(ca + 1)}$$

$$= 2\sqrt{a^2bc + abc^2 + ab + bc} = 2\sqrt{a + c + ab + bc} \ge 2\sqrt{a + c + 1 + b}. \quad \square$$

Bất đẳng thức $(1)$ đúng. Vậy số $k$ lớn nhất bằng $0$.

*Nhận xét.* Bài toán bất đẳng thức trên hay, có dùng đến các kĩ thuật sâu sắc trong bất đẳng thức. Hoan nghênh các bạn học sinh lớp $10$ từ Vĩnh Phúc, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Quảng Ngãi đã tham gia và có lời giải đúng.

*Nguyễn Minh Đức*

---

## Bài T12/460
Cho $\triangle ABC$ và điểm $D$ chạy trên cạnh $BC$. Gọi $(I_1), (I_2)$ theo thứ tự là đường tròn nội tiếp của các tam giác $ABD, ACD$; $(I_1)$ theo thứ tự tiếp xúc với $AB, BD$ tại $E, X$; $(I_2)$ theo thứ tự tiếp xúc với $AC, CD$ tại $F, Y$. $AI_1, AI_2$ theo thứ tự cắt $EX, FY$ tại $Z, T$. Chứng minh rằng:
1. $X, Y, Z, T$ cùng thuộc một đường tròn tâm $K$.
2. $K$ chạy trên một đường thẳng cố định.

**Lời giải.** Trước hết xin phát biểu không chứng minh một bổ đề quen thuộc (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/t12-460-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề cho Bài T12/460">
  <figcaption>Hình 1</figcaption>
</figure>

**Bổ đề.** Đường tròn nội tiếp $(I)$ của tam giác $ABC$ theo thứ tự tiếp xúc với $AC, AB$ tại $E, F$; $K$ là giao điểm của $BI$ và $EF$; $N$ là trung điểm của $AC$. Khi đó: 1) $\widehat{BKC} = 90^\circ$. 2) $NK = NE$.

**Trở lại giải bài toán T12/460.**

1) Trên tia đối của tia $BA$ lấy điểm $G$ sao cho $BG = BX$. Gọi $H$ là trung điểm của $GX$.

Dễ thấy $TY \perp I_2C;\; TD \perp I_2A$ $(1)$.

Theo bổ đề trên, $\widehat{AZD} = 90^\circ = \widehat{ATD}$. Do đó $A, D, Z, T$ cùng thuộc một đường tròn $(2)$.

Theo giả thiết $\widehat{CAI_2} = \dfrac{1}{2}\widehat{CAD};\; \widehat{DAZ} = \dfrac{1}{2}\widehat{DAB};\; \widehat{XBH} = \dfrac{1}{2}\widehat{XBG}$ $(3)$. Dễ thấy $BH \parallel XZ$ $(4)$. Vậy

$$(TY, TZ) \equiv (TY, TD) + (TD, TZ) \pmod{\pi}$$

$$\equiv (I_2C, I_2A) + (AD, AZ) \pmod{\pi} \qquad (\text{vì } (1) \text{ và } (2))$$

$$\equiv (I_2C, AC) + (AC, AI_2) + (AD, AZ) \pmod{\pi}$$

$$\equiv \frac{1}{2}(\overrightarrow{BC}, \overrightarrow{AC}) + \frac{1}{2}(\overrightarrow{AC}, \overrightarrow{AD}) + \frac{1}{2}(\overrightarrow{AD}, \overrightarrow{AB}) \pmod{\pi} \qquad (\text{vì } (3))$$

$$\equiv \frac{1}{2}(\overrightarrow{BC}, \overrightarrow{AB}) \pmod{\pi} \equiv \frac{1}{2}(\overrightarrow{BX}, \overrightarrow{BG}) \pmod{\pi}$$

$$\equiv (BX, BH) \pmod{\pi} \quad (\text{vì } (3)) \equiv (XY, XZ) \pmod{\pi} \quad (\text{vì } (4)).$$

Điều đó có nghĩa là $X, Y, Z, T$ cùng thuộc một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/t12-460-h2.svg' | relative_url }}" alt="Hình 2 — Bài T12/460">
  <figcaption>Hình 2</figcaption>
</figure>

2) Gọi $M, N, P, Q, R, S$ theo thứ tự là trung điểm của $BD, CD, I_1D, I_2D, BI, CI$; $V_D^{\frac{1}{2}}$ là phép vị tự tâm $D$ tỉ số $\dfrac{1}{2}$. Vì $\widehat{I_1XD} = \widehat{I_1ZD} = 90^\circ = \widehat{I_2YD} = \widehat{I_2TD}$; $PI_1 = PD;\; QI_2 = QD$ nên $PX = PZ;\; QY = QT$. Do đó $MX = MZ;\; NY = NT$. Theo bổ đề trên, ta có $MX = MZ;\; NY = NT$.

Vậy, chú ý rằng $KX = KZ;\; KY = KT$ và $M, N, P, Q, R, S$ theo thứ tự là trung điểm của $BD, CD, I_1D, I_2D, BI, CI$, ta có

$$K = MP \cap NQ = V_D^{\frac{1}{2}}(BI_1) \cap V_D^{\frac{1}{2}}(CI_2) = V_D^{\frac{1}{2}}(BI_1 \cap CI_2) = V_D^{\frac{1}{2}}(I) \in RS.$$

Điều đó có nghĩa là $K$ chạy trên một đường thẳng cố định, đó là đường thẳng $RS$. $\square$

*Nhận xét.* Bài toán này khá khó, số bạn tham gia giải không nhiều, chỉ có bạn *Phạm Ngọc Khánh* (11T1, THPT chuyên ĐHSP Hà Nội) khắc phục được tình trạng phép chứng minh phụ thuộc hình vẽ trong câu 1. Các bạn khác có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Long An, Đà Nẵng, Cần Thơ.

*Nguyễn Minh Hà*

---

## Bài L1/460
Cho mạch điện xoay chiều như hình vẽ. Chứng minh rằng chỉ số ở ampe kế $A$ không phụ thuộc $C_2$, khi $Z_L = Z_{C_1}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/l1-460-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ véc-tơ Bài L1/460">
  <figcaption>Sơ đồ mạch điện và giản đồ véc-tơ Bài L1/460</figcaption>
</figure>

**Lời giải.**
- Khi $Z_{C_2} = Z_L$ thì $I = 0 \Rightarrow u_{MB} = u_{AB} \Rightarrow I_2 = \dfrac{U}{Z_L}$.
- Khi $Z_{C_2} > Z_L$, $I = I_1 - I_2 \Rightarrow Z_{MB} = \dfrac{Z_L Z_{C_2}}{Z_{C_2} - Z_L} > Z_L$,

$$I = I_1 - I_2 = \frac{Z_{C_2}}{Z_L}I_2 - I_2 = I_2\left(\frac{Z_{C_2} - Z_L}{Z_L}\right).$$

$$u_{AB} = u_{MB} - u_{AM} = Z_{C_2}I_2 - Z_{C_1}I_2\left(\frac{Z_{C_2} - Z_L}{Z_L}\right) = I_2 Z_L.$$

Khi $Z_L = Z_{C_1} \Rightarrow I_2 = \dfrac{U}{Z_L}$.
- Khi $Z_{C_2} < Z_L$, tương tự ta có $I_2 = \dfrac{U}{Z_L}$.

Vậy $I_2$ không phụ thuộc $C_2$. $\square$

*Nhận xét.* Chúc mừng hai bạn có lời giải đúng: *Trần Hữu Hoàng* (11A1 Lý, THPT chuyên KHTN, ĐHQG Hà Nội) và *Ngô Văn Khoa* (12A2, THPT Bắc Đông Quan, H. Đông Hưng, Thái Bình).

*Đinh Thị Thái Quỳnh*

---

## Bài L2/460
Một quả bóng được ném với vận tốc $\overrightarrow{v_0}$ theo phương ngang, va chạm đàn hồi với một mặt nghiêng góc $\alpha$ so với phương ngang. Sau va chạm quả bóng nẩy lên, sau đó lại va chạm với mặt nghiêng. Tại thời điểm va chạm lần thứ $N + 1$, vận tốc quả bóng có phương vuông góc với mặt nghiêng.

a) Xác định góc $\alpha$ theo $N$.
b) Xác định khoảng cách từ điểm va chạm thứ $1$ đến điểm va chạm thứ $N + 1$.

**Lời giải.**

**a)** Phân tích $\overrightarrow{v_0}$ theo $2$ phương: $\overrightarrow{v_1}$ dọc theo mặt phẳng nghiêng; $\overrightarrow{v_2}$ vuông góc mặt phẳng nghiêng. Ta có: $v_1 = v_0\cos\alpha;\; v_2 = v_0\sin\alpha$.
- Dọc theo mặt phẳng nghiêng vật chuyển động với vận tốc đầu $\overrightarrow{v_1}$ và gia tốc $-g\sin\alpha$: $v_{1t} = v_1 - g\sin\alpha \cdot t$.
- Theo phương vuông góc, vật chuyển động tuần hoàn với gia tốc $a = g\cos\alpha$. Thời gian giữa hai lần va chạm liên tiếp là: $T = \dfrac{2v_2}{a}$.
- Như vậy, sau $N + 1$ va chạm thì $t = T \cdot N$.

Khi đó vận tốc bóng vuông góc với mặt phẳng nghiêng, chứng tỏ $v_{1t} = 0$ hay $v_1 = g\sin\alpha \cdot t$

$$\Rightarrow v_0\cos\alpha = g\sin\alpha \cdot N \cdot \frac{2v_0\sin\alpha}{g\cos\alpha} \Rightarrow \tan\alpha = \sqrt{\frac{1}{2N}} \qquad (1)$$

**b)** Khoảng cách giữa lần va chạm thứ nhất và thứ $N + 1$ là $S$. Ta có: $v_1^2 = 2(g\sin\alpha)S$, suy ra

$$S = \frac{v_1^2}{2g\sin\alpha} = \frac{v_0^2\cos^2\alpha}{2g\sin\alpha}.$$

Từ $(1) \Rightarrow \cos\alpha = \sqrt{\dfrac{2N}{2N + 1}}$

$$\Rightarrow S = \frac{v_0^2}{2g} \cdot \cot\alpha \cdot \cos\alpha = \frac{v_0^2}{2g} \cdot \frac{2N}{\sqrt{2N + 1}} = \frac{v_0^2 \cdot N}{g\sqrt{2N + 1}}. \quad \square$$

*Nhận xét.* Các bạn có lời giải đúng: *Nguyễn Nam Khánh* (Nam Định), *Ngô Văn Khoa* (Thái Bình), *Trần Hữu Hoàng* (Hà Nội).

*Nguyễn Xuân Quang*

---

## Mừng Xuân Thân *(Xuân Bính Thân)*

> *Năm Mùi đi khỏi, đến năm Thân,*  
> *Làng Khỉ tưng bừng Hội đón Xuân.*  
> *Khoe giỏi, **Khỉ Vàng** đu vút vút.*  
> *Dầu mồi, **Mặt Đỏ** ngó trân trân.*  
> ***Đuôi Dài** chí choé tranh lên ngọn.*  
> ***Đuôi Lợn** lồm ngồm quậy dưới sân.*  
> ***Khỉ Mốc** vẫy tay như muốn gởi*  
> *Lời mừng Xuân đến bạn xa gần.*  
> — **Lý Văn Toán** *(Hà Nội)*

*Chú giải:* Trên thế giới có rất nhiều loài Khỉ, nhưng ở Việt Nam, theo Trung tâm Giáo dục Thiên nhiên, có 5 loài Khỉ: Khỉ Mặt đỏ, Khỉ Vàng, Khỉ đuôi dài, Khỉ đuôi lợn và Khỉ Mốc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/nam-loai-khi.webp' | relative_url }}" alt="Năm loài khỉ ở Việt Nam: Khỉ Mặt đỏ, Khỉ Vàng, Khỉ Đuôi Dài, Khỉ Đuôi Lợn, Khỉ Mốc">
  <figcaption>Năm loài Khỉ ở Việt Nam: Khỉ Mặt đỏ, Khỉ Vàng, Khỉ Đuôi Dài, Khỉ Đuôi Lợn, Khỉ Mốc</figcaption>
</figure>
