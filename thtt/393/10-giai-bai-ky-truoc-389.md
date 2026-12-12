---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 389)"
slug: "10-giai-bai-ky-truoc-389"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 393
month: "03"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/393/10-giai-bai-ky-truoc-389/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### ★ Bài T1/389
*Chứng minh rằng số các chữ số của hai số $2008^{2009} + 2^{2009}$ và $2008^{2009}$ bằng nhau.*

**Lời giải.** Giả sử số $a = 2008^{2009}$ có $n$ chữ số thì $10^{n-1} \le 2008^{2009} < 10^n$. Từ đó $10^n > 2008^{2009} \ge (10^3)^{2009}$ nên $n > 6027$.

Số $b = 2008^{2009} + 2^{2009} > a \ge 10^{n-1}$ nên số $b$ có ít nhất $n$ chữ số. Nếu số $b$ có ít nhất $n+1$ chữ số thì $b \ge 10^n$, do đó có

$$2008^{2009} < 10^n \le 2008^{2009} + 2^{2009} \Rightarrow (2\cdot 1004)^{2009} < (2\cdot 5)^n \le (2\cdot 1004)^{2009} + 2^{2009}$$

$$\Rightarrow 2^{2009}\cdot 1004^{2009} < 2^n \cdot 5^n \le 2^{2009}\cdot 1004^{2009} + 2^{2009}.$$

Do $n > 6027$ nên có $1004^{2009} < 2^{n-2009}\cdot 5^n \le 1004^{2009} + 1$.

$1004^{2009}$ và $1004^{2009} + 1$ là hai số tự nhiên liên tiếp mà $2^{n-2009}\cdot 5^n$ cũng là số tự nhiên lớn hơn $10$ nên chỉ có thể là $2^{n-2009}\cdot 5^n = 1004^{2009} + 1$, nhưng đẳng thức này không thể xảy ra vì vế trái là số chẵn còn vế phải là số lẻ.

Như vậy số $b$ có $n$ chữ số, nghĩa là hai số $2008^{2009}$ và $2008^{2009} + 2^{2009}$ có số các chữ số bằng nhau. $\square$

*Nhận xét (Việt Hải):* Nhiều bạn lớp 6 ở Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải đúng.

---

### ★ Bài T2/389
*Tìm giá trị nhỏ nhất của biểu thức $A = 1 - xy$; trong đó $x$ và $y$ là các số thực thỏa mãn điều kiện $x^{2009} + y^{2009} = 2x^{1004}y^{1004}$.*

**Lời giải.** Ta có $x^{2009} + y^{2009} = 2x^{1004}y^{1004}$ suy ra $(x^{2009} + y^{2009})^2 = 4x^{2008}y^{2008} \quad (1)$.

Lại có $(x^{2009} + y^{2009})^2 \ge 4x^{2009}y^{2009} \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $4x^{2008}y^{2008} \ge 4x^{2009}y^{2009} \Rightarrow 4x^{2008}y^{2008}(1 - xy) \ge 0 \Rightarrow A = 1 - xy \ge 0$.

Đẳng thức xảy ra, chẳng hạn khi $x = y = 1$. Vậy giá trị nhỏ nhất của $A$ bằng $0$, đạt được chẳng hạn khi $x = y = 1$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán tương đối dễ, chỉ việc áp dụng bất đẳng thức quen thuộc $(a+b)^2 \ge 4ab$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nam, Nghệ An có lời giải tốt.

---

### ★ Bài T3/389
*Có tồn tại hay không số nguyên dương $n$ sao cho $n^6 + 26^n = 21^{2009} \quad (1)$?*

**Lời giải.** *(Theo bạn Nguyễn Thị Hương Giang, 8B, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

Giả sử tồn tại $n \in \mathbb{N}^*$ sao cho có $(1)$. Ta có $26^n$ có tận cùng là $6$; $21^{2009}$ có tận cùng là $1$. Vậy $n^6$ có tận cùng là $5$, do đó $n$ có tận cùng là $5$.

Khi đó $(1)$ có dạng $(\overline{\dots 5})^6 + 26^{\overline{\dots 5}} = (21^5)^{401}\cdot 21^4 \Leftrightarrow \overline{\dots 25} + \overline{\dots 76} = (\overline{\dots 01})\cdot(\overline{\dots 81}) \Leftrightarrow \overline{\dots 01} = \overline{\dots 81}$, vô lí.

Vậy không tồn tại số nguyên dương $n$ thỏa mãn $(1)$. $\square$

*Nhận xét (Trần Hữu Nam):* 1) Có thể dùng định lí Fermat: từ $(1)$ suy ra $n$ lẻ, $n$ không chia hết cho $3$ và $n$ không chia hết cho $7$. Theo định lí Fermat, $n^6 \equiv 1 \pmod 7$; vì $n$ lẻ nên $26^n = (28-2)^n \equiv -2^n \pmod 7$. Suy ra $1 - 2^n \equiv 0 \pmod 7$, do đó $n$ chia hết cho $3$, mâu thuẫn. 2) Nhiều bạn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải ngắn gọn.

---

### ★ Bài T4/389
*Cho tam giác $ABC$ vuông tại $A$. Trên các cạnh $AB, BC, CA$ theo thứ tự lấy các điểm $D, E, F$ sao cho $DE \perp BC$ và $DE = DF$. Gọi $M$ là trung điểm của $EF$. Chứng minh rằng $\widehat{BCM} = \widehat{BFE}$.*

**Lời giải.** *(Theo bạn Nguyễn Thế Tiến, 9E, THCS Đặng Thai Mai, TP. Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/10-t4-389.svg' | relative_url }}" alt="Hình vẽ giải bài T4/389">
  <figcaption>Hình minh họa bài T4/389</figcaption>
</figure>

Kẻ $FH \perp BC$. Vì $M$ là trung điểm của $EF$ nên $ME = MF = MH$, suy ra $\triangle MFH$ và $\triangle MEH$ cân tại $M$

$$\Rightarrow \widehat{MEH} = \widehat{MHE} \Rightarrow 180^\circ - \widehat{MEH} = 180^\circ - \widehat{MHE} \Rightarrow \widehat{BEF} = \widehat{MHC} \qquad (1)$$

Mặt khác, do $DE \perp BC, FH \perp BC$ nên $DE \parallel FH \Rightarrow \widehat{DEF} = \widehat{MFH}$ (so le trong) $\Rightarrow \triangle DEF \sim \triangle MHF$ (hai tam giác cân đồng dạng) $\Rightarrow \dfrac{DE}{EF} = \dfrac{MH}{HF} \quad (*)$.

Lại có hai tam giác vuông $BED$ và $FHC$ đồng dạng ($\widehat{DBE} = \widehat{HFC}$ vì cùng phụ với $\widehat{ACB}$) nên $\dfrac{BE}{DE} = \dfrac{FH}{HC} \quad (**)$.

Nhân theo vế của $(*)$ và $(**)$, ta được $\dfrac{BE}{EF} = \dfrac{MH}{HC} \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle BEF \sim \triangle MHC$ (c.g.c) $\Rightarrow \widehat{BCM} = \widehat{BFE}$ (đpcm). $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Ngoài cách trên, một số bạn lấy $N$ là hình chiếu vuông góc của $D$ trên $BF$ và dùng tứ giác nội tiếp để suy ra $N, M, C$ thẳng hàng. Nhiều bạn ở Nghệ An, Vĩnh Phúc, Hà Nội, Bắc Ninh, Hải Phòng, Ninh Thuận, Hà Nam có lời giải tốt.

---

### ★ Bài T5/389
*Cho $x, y, z$ là các số thực thuộc khoảng $(0; 1)$. Chứng minh rằng*

$$\frac{1}{x(1-y)} + \frac{1}{y(1-z)} + \frac{1}{z(1-x)} \ge \frac{3}{xyz + (1-x)(1-y)(1-z)} \qquad (1)$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Do $x, y, z \in (0; 1)$ nên $x, y, z, 1-x, 1-y, 1-z$ đều dương. Khi đó BĐT $(1)$ tương đương với

$$\frac{xyz + (1-x)(1-y)(1-z)}{x(1-y)} + \frac{xyz + (1-x)(1-y)(1-z)}{y(1-z)} + \frac{xyz + (1-x)(1-y)(1-z)}{z(1-x)} \ge 3$$

$$\Leftrightarrow \frac{(1-y)(1-z-x)+zx}{x(1-y)} + \frac{(1-z)(1-x-y)+xy}{y(1-z)} + \frac{(1-x)(1-y-z)+yz}{z(1-x)} \ge 3$$

$$\Leftrightarrow \frac{1-z}{x} + \frac{z}{1-y} + \frac{1-x}{y} + \frac{x}{1-z} + \frac{1-y}{z} + \frac{y}{1-x} \ge 6 \qquad (2)$$

Áp dụng BĐT Cauchy cho hai số dương, ta có

$$\frac{1-z}{x} + \frac{x}{1-z} \ge 2 \quad (3), \qquad \frac{1-x}{y} + \frac{y}{1-x} \ge 2 \quad (4), \qquad \frac{1-y}{z} + \frac{z}{1-y} \ge 2 \quad (5).$$

Cộng theo vế của các BĐT $(3), (4), (5)$ nhận được BĐT $(2)$. Do đó BĐT $(1)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} 1-z = x \\ 1-x = y \\ 1-y = z \end{cases} \Leftrightarrow x = y = z = \frac{1}{2}. \quad \square$$

*Nhận xét (Phạm Thị Bạch Ngọc):* Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Hà Nội, Hải Phòng, Nghệ An, Ninh Thuận có lời giải tốt.

---

### ★ Bài T6/389
*Giải phương trình*

$$\sqrt[3]{x^2+4x+3} + \sqrt[3]{4x^2-9x-3} = \sqrt[3]{3x^2-2x+2} + \sqrt[3]{2x^2-3x-2}.$$

**Lời giải.**

**Cách 1.** Đặt $a = \sqrt[3]{x^2+4x+3}$; $b = \sqrt[3]{4x^2-9x-3}$; $c = \sqrt[3]{3x^2-2x+2}$; $d = \sqrt[3]{2x^2-3x-2}$. Ta có $a + b = c + d \quad (1)$ và $a^3 + b^3 = c^3 + d^3 \Leftrightarrow (a+b)^3 - 3ab(a+b) = (c+d)^3 - 3cd(c+d)$.

Kết hợp với $(1)$ ta có $(a+b)(ab-cd) = 0$.
- Với $a + b = 0$, suy ra $5x^2 - 5x = 0 \Leftrightarrow x = 0$ hoặc $x = 1$.
- Với $ab = cd$, ta có $(x^2+4x+3)(4x^2-9x-3) = (3x^2-2x+2)(2x^2-3x-2) \Leftrightarrow (x^2-7x-5)(2x^2-6x-1) = 0$. PT trên có bốn nghiệm: $x_1 = \dfrac{7-\sqrt{69}}{2}$; $x_2 = \dfrac{7+\sqrt{69}}{2}$; $x_3 = \dfrac{3-\sqrt{11}}{2}$; $x_4 = \dfrac{3+\sqrt{11}}{2}$.

Vậy PT đã cho có $6$ nghiệm phân biệt $x \in \left\{0; 1; \dfrac{7-\sqrt{69}}{2}; \dfrac{7+\sqrt{69}}{2}; \dfrac{3-\sqrt{11}}{2}; \dfrac{3+\sqrt{11}}{2}\right\}$.

**Cách 2.** Đặt $a = \sqrt[3]{x^2+4x+3}$; $b = \sqrt[3]{4x^2-9x-3}$; $c = \sqrt[3]{3x+2-2x^2}$; $d = \sqrt[3]{3x^2-2x+2}$. Ta có $a^3 + b^3 + c^3 = d^3 \quad (2)$. PT đã cho trở thành $a + b + c = d \Leftrightarrow (a+b+c)^3 = d^3 \Leftrightarrow a^3+b^3+c^3+3(a+b)(b+c)(c+a) = d^3$. Kết hợp với $(2)$ ta có $(a+b)(b+c)(c+a) = 0$. Giải ba phương trình $a+b=0$, $b+c=0$, $c+a=0$ ta cũng thu được $6$ nghiệm phân biệt trên. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Rất nhiều bạn tham gia giải, hầu hết đều cho kết quả đúng, trong đó có nhiều bạn nhỏ tuổi ở Phú Thọ, Vĩnh Phúc, Thái Bình, Nam Định, Thanh Hóa.

---

### ★ Bài T7/389
*Cho đa giác lồi $A_1A_2\dots A_n \; (n \ge 3)$ ngoại tiếp đường tròn tâm $J$. Chứng minh rằng với điểm $M$ bất kì thì*

$$\sum_{i=1}^n \cos\frac{A_i}{2}\,(MA_i - JA_i) \ge 0.$$

**Lời giải.** *(Theo bạn Nguyễn Văn Thắng, 10A1 Toán, Khối THPT chuyên ĐHKHTN, ĐHQG Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/10-t7-389.svg' | relative_url }}" alt="Hình vẽ giải bài T7/389">
  <figcaption>Hình minh họa bài T7/389</figcaption>
</figure>

Giả sử $r$ là bán kính đường tròn nội tiếp đa giác $A_1A_2\dots A_n$ và $B_i$ là tiếp điểm của đường tròn với cạnh $A_iA_{i+1}$ của đa giác đó ($i = 1, 2, \dots, n$; quy ước $A_{n+1} \equiv A_1$). Áp dụng *định lí Con Nhím* cho đa giác $B_1B_2\dots B_n$ với các vectơ đơn vị là $\dfrac{\overrightarrow{JA_i}}{JA_i}$ ($i = 1, 2, \dots, n$), ta có

$$\frac{1}{2r}\cdot\sum_{i=1}^n B_iB_{i+1}\frac{\overrightarrow{JA_{i+1}}}{JA_{i+1}} = \vec{0}, \quad \text{suy ra} \quad \sum_{i=1}^n \cos\frac{A_i}{2}\cdot\frac{\overrightarrow{JA_i}}{JA_i} = \vec{0} \qquad (1)$$

Mặt khác

$$\begin{aligned}
\sum_{i=1}^n \cos\frac{A_i}{2}\cdot MA_i &= \sum_{i=1}^n \cos\frac{A_i}{2}\cdot\frac{MA_i\cdot JA_i}{JA_i} \ge \sum_{i=1}^n \cos\frac{A_i}{2}\cdot\frac{\overrightarrow{MA_i}\cdot\overrightarrow{JA_i}}{JA_i} \\
&= \sum_{i=1}^n \cos\frac{A_i}{2}\cdot\frac{(\overrightarrow{MJ}+\overrightarrow{JA_i})\cdot\overrightarrow{JA_i}}{JA_i} = \overrightarrow{MJ}\cdot\sum_{i=1}^n \cos\frac{A_i}{2}\cdot\frac{\overrightarrow{JA_i}}{JA_i} + \sum_{i=1}^n \cos\frac{A_i}{2}\cdot JA_i \qquad (2)
\end{aligned}$$

Từ $(2)$ kết hợp với $(1)$ suy ra $\sum_{i=1}^n \cos\dfrac{A_i}{2}(MA_i - JA_i) \ge 0$. Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{MA_i} \uparrow\uparrow \overrightarrow{JA_i}$ ($\forall i = 1, \dots, n$), hay $M \equiv J$. $\square$

*Nhận xét (Hồ Quang Vinh):* Tất cả các lời giải gửi về đều đúng, hầu hết đều dùng định lí Con Nhím. Nhiều bạn ở Hà Nội, Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Bình Định, Phú Yên có lời giải gọn.

---

### ★ Bài T8/389
*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*

$$f(xy + f(z)) = \frac{xf(y) + yf(x)}{2} + z$$

*với mọi $x, y, z$ thuộc $\mathbb{R}$.*

**Lời giải.** Từ hệ thức trong đầu bài, thay $x = y = z = 0$, ta được $f(f(0)) = 0 \quad (1)$; thay $x = 1, y = z = 0$, ta được $f(f(0)) = \dfrac{f(0)}{2} \quad (2)$. Từ $(1)$ và $(2)$ suy ra $f(0) = 0$.

Lại thay $y = 1, z = 0, x \in \mathbb{R}$, ta được $f(x) = \dfrac{xf(1) + f(x)}{2} \Rightarrow f(x) = xf(1) \quad (3)$.

Thay $x = y = 0, z = 1$, ta được $f(f(1)) = 1 \quad (4)$.

Từ $(3), (4)$ suy ra $f^2(1) = 1 \Rightarrow f(1) = \pm 1$. Do đó $f(x) = x$ hoặc $f(x) = -x$. Thử lại, ta thấy cả hai hàm số trên thỏa mãn điều kiện của đầu bài. Vậy các hàm số cần tìm là $f(x) = x$ hoặc $f(x) = -x$ với $x \in \mathbb{R}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Lưu ý phải thử lại điều kiện đủ. Rất nhiều bạn trên cả nước có lời giải tốt.

---

### ★ Bài T9/389
*Cho các số dương $a, b, c$. Chứng minh rằng*

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge \sqrt{a^2-ab+b^2} + \sqrt{b^2-bc+c^2} + \sqrt{c^2-ca+a^2}.$$

**Lời giải.** Tất cả các bất đẳng thức trong lời giải dưới đều là áp dụng của bất đẳng thức Cauchy cho hai số thực dương:

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} + a + b + c = \left(\frac{a^2}{b} + b\right) + \left(\frac{b^2}{c} + c\right) + \left(\frac{c^2}{a} + a\right) \ge 2a + 2b + 2c.$$

Suy ra $\dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a} \ge a + b + c$. Do đó

$$\begin{aligned}
2\left(\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a}\right) &\ge \frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} + a + b + c \\
&= \left(\frac{a^2-ab+b^2}{b} + b\right) + \left(\frac{b^2-bc+c^2}{c} + c\right) + \left(\frac{c^2-ca+a^2}{a} + a\right) \\
&\ge 2\sqrt{a^2-ab+b^2} + 2\sqrt{b^2-bc+c^2} + 2\sqrt{c^2-ca+a^2}.
\end{aligned}$$

Chia hai vế cho $2$ ta nhận được bất đẳng thức cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Nhiều bạn học sinh THCS ở Vĩnh Phúc, Hà Nội, Nghệ An có lời giải gọn gàng.

---

### ★ Bài T10/389
*Cho tam giác $ABC$ nhọn, các đường cao $AD, BE, CF$ đồng quy tại $H$. Trên $DE$ lấy điểm $K$ sao cho $DK = DH$. Trên $DH$ lấy điểm $I$ sao cho $\widehat{IKD} = 90^\circ$. Chứng minh rằng đường tròn tâm $I$, bán kính $IK$ tiếp xúc với đường tròn đường kính $BC$.*

**Lời giải.**

**Cách 1.** *(Theo nhiều bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/10-t10-389-h1.svg' | relative_url }}" alt="Hình 1 — Giải bài T10/389 cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $M$ là trung điểm của $BC$; $N$ là hình chiếu của $M$ trên $BH$. Kí hiệu $(I, IK)$, $(BC)$ theo thứ tự là đường tròn tâm $I$ bán kính $IK$, đường tròn đường kính $BC$ (Hình 1). Ta thấy $(I, IK)$ tiếp xúc với $(BC)$

$$\begin{aligned}
&\Leftrightarrow MB - IK = IM \Leftrightarrow MB^2 + IK^2 - 2MB\cdot IK = IM^2 \\
&\Leftrightarrow MB^2 + ID^2 - DK^2 - 2MB\cdot IK = ID^2 + DM^2 \quad (\text{vì } \widehat{IKD}=90^\circ; \; \widehat{IDM}=90^\circ) \\
&\Leftrightarrow MB^2 - DH^2 - DM^2 = 2MB\cdot IK \quad (\text{vì } DK = DH) \\
&\Leftrightarrow MB^2 - MH^2 = 2MB\cdot DH\cdot\frac{IK}{DK} \quad (\text{vì } \widehat{HDM}=90^\circ) \\
&\Leftrightarrow NB^2 - NH^2 = 2MB\cdot DH\cdot\tan\widehat{ADK} \quad (\text{vì } MN \perp BH; \; \widehat{IKD}=90^\circ) \\
&\Leftrightarrow (NB-NH)(NB+NH) = 2MB\cdot DH\cdot\cot\widehat{BAC} \quad (\text{vì } 90^\circ-\widehat{ADK}=\widehat{EDC}=\widehat{BAC}) \\
&\Leftrightarrow (NE-NH)(NB+NH) = DH\cdot 2MB\cdot\cot\widehat{BOM} \quad (\text{vì } \widehat{BAC}=\widehat{BOM}; \; NE = NB) \\
&\Leftrightarrow HE\cdot HB = DH\cdot 2OM \Leftrightarrow HE\cdot HB = HD\cdot HA \quad (\text{vì } 2OM = HA) \Leftrightarrow ABDE \text{ nội tiếp (đúng)}.
\end{aligned}$$

**Cách 2.** *(Theo bạn Đồng Xuân Bách, 10 Toán, THPT chuyên Nguyễn Trãi, Hải Dương).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/10-t10-389-h2.svg' | relative_url }}" alt="Hình 2 — Giải bài T10/389 cách 2">
  <figcaption>Hình 2</figcaption>
</figure>

Qua $H$ kẻ đường thẳng $PQ$ song song với $BC$ ($P \in DE; Q \in DF$). Qua $P$ kẻ $PR$ song song với $HB$ ($R \in BC$). Qua $Q$ kẻ $QS$ song song với $HC$ ($S \in BC$) (Hình 2).

Dễ thấy $HP = BR$. Mặt khác, vì $DK = DH$ nên các tam giác vuông $DKI$ và $DHP$ bằng nhau. Do đó $KI = HP$. Vậy $IK = BR \quad (1)$.

Chú ý rằng $PR \parallel EB$; $QS \parallel FC$; $DI = DP = DQ$ (vì $\triangle DIK = \triangle DHP$; $\widehat{HDP} = \widehat{HDQ}$), để ý đến $\triangle DBF \sim \triangle DEC$, ta có

$$DR \cdot DS = \frac{DR}{DB}\cdot\frac{DS}{DC}\cdot DB\cdot DC = \frac{DP}{DE}\cdot\frac{DQ}{DF}\cdot DB\cdot DC = DI^2\cdot\frac{DB}{DF}\cdot\frac{DC}{DE} = DI^2.$$

Do đó, tam giác $IRS$ vuông tại $I \quad (2)$. Từ $(1), (2)$ suy ra $MI = MR = MB - BR = MB - IK \Rightarrow MB - MI = IK$ (đpcm). $\square$

*Nhận xét (Nguyễn Minh Hà):* Ngoài hai phương án trên còn có cách giải bằng lượng giác, tọa độ, phép nghịch đảo tâm $H$ phương tích $\overline{HA}\cdot\overline{HD} = \overline{HB}\cdot\overline{HE} = \overline{HC}\cdot\overline{HF}$, hoặc định lí Lyness mở rộng. Nhiều bạn trên cả nước có lời giải tốt.

---

### ★ Bài T11/389
*Cho $(u_n)$ là một dãy số dương. Đặt $S_n = u_1^3 + u_2^3 + u_3^3 + \dots + u_n^3$ với $n = 1, 2, \dots$ Giả sử $u_{n+1} \le ((S_n - 1)u_n + u_{n-1})\dfrac{1}{S_{n+1}}$, với mọi $n = 2, 3, \dots$ Tìm $\lim u_n$.*

**Lời giải.** *(Theo đa số các bạn).* Từ giả thiết ta có ngay $S_n - S_{n-1} = u_n^3 > 0$, với $n = 2, 3, \dots$, ta thu được $S_n$ là một dãy tăng.

Vậy nên, nếu dãy $S_n$ bị chặn trên thì $S_n$ là một dãy hội tụ và $\lim u_n^3 = \lim(S_n - S_{n-1}) = 0$.

Xét trường hợp dãy $S_n$ không bị chặn trên thì $\lim S_n = +\infty$. Từ giả thiết ta có $S_{n+1}u_{n+1} + u_n \le S_nu_n + u_{n-1}$, với $n = 2, 3, \dots$ Từ đây, ta thu được $S_nu_n + u_{n-1} \le S_2u_2 + u_1$, với $n = 2, 3, \dots$ Do đó

$$u_n + \frac{u_{n-1}}{S_n} \le \frac{S_2u_2 + u_1}{S_n}, \quad \text{suy ra} \quad 0 < u_n < \frac{S_2u_2 + u_1}{S_n}, \; n = 2, 3, \dots$$

kéo theo $\lim u_n = 0$. Vậy trong mọi trường hợp, ta đều có $\lim u_n = 0$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Đề toán quen biết về dãy đơn điệu và giới hạn nên có nhiều bạn giải đúng.

---

### ★ Bài T12/389
*Cho $p$ là một số nguyên tố, và các số tự nhiên $m, n, q$ thỏa mãn $2 \le n \le m$ và $(p, q) = 1$. Chứng minh rằng $C_{qp^m}^n$ chia hết cho $p^{m-n+1}$.*

**Lời giải.**

**Cách 1.** Viết số tự nhiên $n$ dưới dạng $n = k \cdot p^\alpha$ với $(k, p) = 1$; $k, \alpha \in \mathbb{N}^*$. Nếu $\alpha \ge n$ thì $n = kp^\alpha \ge k\cdot p^n \ge p^n$, vô lí. Vì vậy $\alpha \le n - 1$.

Ta có $C_n^k = \dfrac{n}{k}C_{n-1}^{k-1}$, nên $C_{q\cdot p^m}^n = C_{q\cdot p^m}^{kp^\alpha} = \dfrac{q}{k}p^{m-\alpha}C_{qp^m-1}^{kp^\alpha-1}$. Do $(k, p) = 1$ và $C_{qp^m-1}^{kp^\alpha-1}$ là số nguyên dương, suy ra $C_{q\cdot p^m}^n \;\vdots\; p^{m-\alpha}$. Mà $\alpha \le n - 1$ nên $p^{m-\alpha} \;\vdots\; p^{m-n+1}$. Từ đó ta có điều phải chứng minh. $\square$

**Cách 2.** Ta có $C_{qp^m}^n = \dfrac{qp^m(qp^m-1)\cdots(qp^m-n+1)}{n!} \quad (1)$. Gọi $a$ và $b$ thứ tự là số mũ cao nhất của $p$ trong phân tích tiêu chuẩn của tử và mẫu trong $(1)$ thì $C_{qp^m}^n \;\vdots\; p^{a-b}$. Nhận thấy $a \ge m$ và

$$b = \left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \dots + \left[\frac{n}{p^k}\right] \le n\left(\frac{1}{p} + \frac{1}{p^2} + \dots + \frac{1}{p^k}\right) < \frac{n}{p-1} \le n$$

(với $k \in \mathbb{N}^*$, $p^k \le n < p^{k+1}$), nên $a - b \ge m - n + 1$. Do vậy $C_{qp^m}^n \;\vdots\; p^{m-n+1}$. $\square$

*Nhận xét (Thanh Loan):* Một số bạn nhận xét giả thiết $(p, q) = 1$ là không cần thiết; đặc biệt bạn *Khổng Hữu Hiệp* (THPT chuyên Bến Tre) còn chứng minh kết quả mạnh hơn $C_{qp^m}^n \;\vdots\; p^{m-n+2}$.

---

### ★ Bài L1/389
*Một đoạn mạch điện $AC$ có các linh kiện: các điện trở thuần, các cuộn thuần cảm và các tụ điện mắc nối tiếp. $B$ là một điểm trên $AC$.*
*a) Cho biết $u_{AB} = 1\cdot\sin(1000t)\text{ (V)}$, $u_{BC} = \sqrt{3}\sin\left(1000t - \dfrac{\pi}{2}\right)\text{ (V)}$, $i = 10^{-3}\sin(1000t)\text{ (A)}$. Tìm biểu thức của $u_{AC}$.*
*b) Giữ nguyên các linh kiện của mạch điện, tăng tần số góc của dòng điện lên $2000\text{ s}^{-1}$ thì $i' = 10^{-3}\sin(2000t)\text{ (A)}$, $u'_{AB} = \dfrac{2}{\sqrt{3}}\sin\left(2000t + \dfrac{\pi}{6}\right)\text{ (V)}$, $u'_{BC} = \dfrac{2}{\sqrt{3}}\sin\left(2000t + \dfrac{\pi}{2}\right)\text{ (V)}$. Tìm biểu thức của $u'_{AC}$.*
*c) Trên $AB$ và $BC$ có các linh kiện gì? Xác định độ lớn của chúng.*

**Lời giải.**
a) Vẽ giản đồ vectơ, rồi từ đó dễ dàng tìm được $u_{AC} = 2\sin\left(1000t - \dfrac{\pi}{3}\right)\text{ (V)}$.

b) Vẽ giản đồ vectơ, rồi từ đó dễ dàng tìm được $u'_{AC} = 2\sin\left(2000t + \dfrac{\pi}{3}\right)\text{ (V)}$.

c) Trên $AB$ và $BC$ có các linh kiện: điện trở thuần, cuộn thuần cảm, và tụ điện với các giá trị được kí hiệu tương ứng là $(R_1; L_1; C_1)$ và $(R_2; L_2; C_2)$.

Ta có $Z_{AB} = \dfrac{U_{AB}}{I} = 1000\,\Omega$. Do $u_{AB}$ cùng pha với $i$ nên trong mạch có cộng hưởng điện (ứng với tần số góc $1000\text{ rad/s}$), khi đó $R_1 = 1000\,\Omega$, còn $L_1\omega_1 = \dfrac{1}{\omega_1 C_1} \quad (1)$.

Do $u'_{AB}$ nhanh pha hơn $i'$ góc $\dfrac{\pi}{6}$ nên $\dfrac{L_1\omega_2 - \dfrac{1}{\omega_2 C_1}}{R_1} = \tan\dfrac{\pi}{6} = \dfrac{1}{\sqrt{3}} \quad (2)$. Giải hệ $(1)$ và $(2)$ ta tìm được $C_1 \approx 2{,}6\,\mu\text{F}$; $L_1 \approx 385\text{ mH}$.

Từ đầu bài ta thấy cả $u_{BC}$ và $u'_{BC}$ đều lệch pha $\dfrac{\pi}{2}$ so với dòng điện nên $R_2 = 0$. Do đoạn mạch $BC$ lúc đầu có tính dung kháng nên $Z_{BC} = \dfrac{U_{BC}}{I} = 1000\sqrt{3} = \dfrac{1}{\omega_1 C_2} - \omega_1 L_2 \quad (3)$. Sau khi thay đổi tần số góc đoạn mạch $BC$ lại có tính cảm kháng ($u'_{BC}$ nhanh pha hơn $i'$) nên $Z'_{BC} = \dfrac{U'_{BC}}{I'} = \dfrac{2000}{\sqrt{3}} = \omega_2 L_2 - \dfrac{1}{\omega_2 C_2} \quad (4)$. Giải hệ $(3)$ và $(4)$ ta tìm được $C_2 \approx 0{,}325\,\mu\text{F}$; $L_2 \approx 1{,}34\text{ H}$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Nhiều bạn ở Hải Dương, Nghệ An, Quảng Nam, Long An, Cần Thơ, Vũng Tàu, Cà Mau có lời giải đúng.

---

### ★ Bài L2/389
*Một hình trụ đặc được gắn với một lò xo không khối lượng, nằm ngang, sao cho nó có thể lăn không trượt trên một mặt phẳng ngang (hình vẽ). Lò xo có độ cứng $k = 3{,}0\text{ N/m}$. Hệ được thả từ nghỉ ở một vị trí mà lò xo bị kéo giãn $0{,}25\text{ m}$.*
*a) Hãy tính động năng tịnh tiến và động năng quay của hình trụ khi nó đi qua vị trí cân bằng.*
*b) Chứng minh rằng, trong các điều kiện ấy, khối tâm của hình trụ thực hiện một chuyển động điều hòa với chu kì $T = 2\pi\sqrt{\dfrac{3m}{2k}}$ trong đó $m$ là khối lượng của hình trụ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/10-l2-389.svg' | relative_url }}" alt="Hình vẽ bài L2/389 — Hình trụ đặc gắn lò xo nằm ngang">
  <figcaption>Hình vẽ bài L2/389</figcaption>
</figure>

**Lời giải.**
a) Momen quán tính của hình trụ đặc là $I = \dfrac{1}{2}mR^2$. Thế năng của hình trụ $U$ ở vị trí được kéo giãn lúc đầu là $U = U_{\max} = \dfrac{1}{2}kx_m^2$.

Gọi $K_t$ và $K_q$ tương ứng là động năng tịnh tiến và động năng quay của hình trụ. Tổng động năng $K$ của hình trụ khi đi qua vị trí cân bằng là

$$K = K_{\max} = K_t + K_q = \frac{1}{2}mv_m^2 + \frac{1}{2}I\omega^2 = \frac{1}{2}mv_m^2 + \frac{1}{2}\cdot\frac{1}{2}mR^2\omega^2.$$

Vì $v = R\omega$, suy ra $K = K_{\max} = K_t + K_q = \dfrac{1}{2}mv_m^2 + \dfrac{1}{4}mv_m^2 = \dfrac{3}{4}mv_m^2 \quad (1)$. Như vậy $K_t = 2K_q \quad (2)$.

Theo định luật bảo toàn năng lượng thì $\dfrac{3}{4}mv_m^2 = \dfrac{1}{2}kx_m^2 = \dfrac{1}{2}\cdot 3\cdot (0{,}25)^2 = 0{,}09375\text{ (J)}$. Suy ra

$$K_q = \frac{1}{4}mv_m^2 = \frac{0{,}09375}{3} = 0{,}03125\text{ (J)}; \qquad K_t = \frac{1}{2}mv_m^2 = 2K_q = 0{,}0625\text{ (J)}.$$

b) Chọn gốc tọa độ ở vị trí cân bằng. Gọi $x$ là li độ của khối tâm của hình trụ. Do hệ lăn không trượt không ma sát lăn nên năng lượng của hệ bảo toàn. Ta có

$$W = \frac{1}{2}kx^2 + \frac{1}{2}mv^2 + \frac{1}{2}I\omega^2 = \frac{1}{2}kx^2 + \frac{3}{4}mv^2 = \text{const} \qquad (3)$$

Thay $v = x'$ (ở đây $x'$ là đạo hàm của $x$ theo thời gian $t$) vào $(3)$ ta được $W = \dfrac{1}{2}kx^2 + \dfrac{3}{4}m(x')^2 = \text{const} \quad (4)$.

Lấy đạo hàm hai vế của $(4)$ theo thời gian và rút gọn, ta có $x'' + \dfrac{2k}{3m}x = 0 \quad (5)$.

$(5)$ là phương trình của dao động điều hòa, với chu kì $T = 2\pi\sqrt{\dfrac{3m}{2k}}$. $\square$

*Nhận xét (Nguyễn Văn Thuận):* Nhiều bạn ở Hà Nam, Hải Dương, Hưng Yên, Nghệ An, Hà Tĩnh, Cần Thơ, Bến Tre, Quảng Ngãi, Vũng Tàu, Cà Mau có lời giải tốt.
