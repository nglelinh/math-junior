---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/527 – T12/527, L1/527 – L2/527)"
slug: "07-giai-bai-ky-truoc-527"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 531
month: 9
year: 2021
magazine_pages: "24–32"
pages: "24–32"
lang: vi
permalink: /thtt/531/07-giai-bai-ky-truoc-527/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## CÁC LỚP THCS

### Bài T1/527
*Tìm hai số tự nhiên $a$ và $b$ biết tổng kết quả của bốn số: $a + b,\ a - b,\ ab,\ a : b$ bằng $1575$.*

**Lời giải.** Tổng kết quả của bốn số $a + b,\ a - b,\ ab,\ a : b$ là:
$$(a + b) + (a - b) + ab + (a : b) = 2a + ab + (a : b) = 1575,$$
hay $1575b = 2ab + ab^2 + a$, hay $a(2b + b^2 + 1) = 1575b$, hay $a(b + 1)^2 = 1575b$.

Do tổng kết quả của bốn số là số nguyên dương $1575$ nên $a : b$ là số nguyên $k$, hay $a = bk$ với số $b$ nguyên dương. Thay $a = bk$ vào đẳng thức trên được:
$$bk(b + 1)^2 = 1575b \Rightarrow k(b + 1)^2 = 3^2 \cdot 5^2 \cdot 7.$$
Xét số chính phương $(b + 1)^2 > 1$, xảy ra ba trường hợp sau:
1) $(b + 1)^2 = 3^2$ và $k = 5^2 \cdot 7 = 175$, lúc đó $b = 2$ và $a = 2 \cdot 175 = 350$;
2) $(b + 1)^2 = 5^2$ và $k = 3^2 \cdot 7 = 63$, lúc đó $b = 4$ và $a = 4 \cdot 63 = 252$;
3) $(b + 1)^2 = 15^2$ và $k = 7$, lúc đó $b = 14$ và $a = 14 \cdot 7 = 98$.

Bài toán có $3$ nghiệm như trên.

*Nhận xét.* Một số bạn thiếu nghiệm thứ ba. Các bạn tại Nghệ An (THCS Lý Nhật Quang, Đô Lương) có lời giải đúng. — *NGUYỄN VIỆT HẢI*

### Bài T2/527
*Cho tam giác $ABC$ có $\widehat{A} = 120^\circ;\ \widehat{B} = 40^\circ$. Trên cạnh $AC$ lấy điểm $M$ sao cho $AB = AM$. Trên tia đối của tia $AB$ lấy điểm $N$ sao cho $\widehat{AMN} = 40^\circ$. Tính số đo góc $\widehat{BNC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/527">
</figure>

**Lời giải (của nhiều bạn).** Ta lấy $E$ trên cạnh $BC$ *(bản in ghi nhầm $AC$)* sao cho $AE \perp BM$. Do tam giác $AMB$ cân tại $A$, cho nên $AE$ là phân giác góc $A$ và là trung trực của $BM$.

Từ sự đối xứng qua $AE$, ta có $\widehat{AME} = \widehat{B} = 40^\circ$ và $\widehat{BAE} = \widehat{EAC} = \widehat{CAN} = 60^\circ$.

Từ $\widehat{A} = 120^\circ,\ \widehat{B} = 40^\circ,\ AB = AM,\ \widehat{AMN} = 40^\circ$, tam giác $BAE$ và tam giác $MAN$ bằng nhau (g.c.g). Suy ra $AE = AN,\ BE = NM$. Vì $EM = BE$ nên $ME = MN$. Do $AN = AE$ và $ME = MN$, suy ra $AC$ là trung trực $NE$, do đó $\widehat{NCA} = \widehat{C}$. Do $\widehat{C} = 180^\circ - 120^\circ - 40^\circ = 20^\circ$, cho nên $\widehat{NCA} = 20^\circ$.

Vậy $\widehat{BNC} = \widehat{A} - \widehat{NCA} = 120^\circ - 20^\circ = 100^\circ$.

*Nhận xét.* Nhiều bạn tại Hà Tĩnh, Nghệ An, Bình Định, Quảng Trị, Điện Biên có đáp số đúng. — *VŨ ĐÌNH HÒA*

### Bài T3/527
*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn đồng thời các điều kiện:*
$$0 \le x + y \le 6 \quad \text{và} \quad x - \frac{1}{x^3} = y - \frac{1}{y^3}.$$

**Lời giải.** ĐK: $x \ne 0;\ y \ne 0$. Nhận thấy:
$$x - \frac{1}{x^3} = y - \frac{1}{y^3} \Leftrightarrow x - y = \frac{1}{x^3} - \frac{1}{y^3} \Leftrightarrow x - y = -\frac{(x - y)(x^2 + xy + y^2)}{x^3 y^3} \quad (1).$$
- Nếu $x - y = 0$ thì $x = y$. Kết hợp với $0 \le x + y \le 6$ và điều kiện $x \ne 0;\ y \ne 0$ ta tìm được $(x; y) = (1; 1),\ (2; 2),\ (3; 3)$.
- Nếu $x - y \ne 0$ thì:

*Cách 1.* Từ (1) ta có $\dfrac{x^2 + xy + y^2}{x^3 y^3} = -1$; mà $x^2 + xy + y^2 = \left(x + \dfrac{1}{2}y\right)^2 + \dfrac{3}{4}y^2 > 0$ (do $y \ne 0$) suy ra $xy < 0$. Biến đổi:
$$\frac{x^2 + xy + y^2}{x^3 y^3} = -1 \Leftrightarrow x^2 + xy + y^2 + x^3 y^3 = 0 \Leftrightarrow (x + y)^2 + x^3 y^3 - xy = 0 \Leftrightarrow xy(xy - 1)(xy + 1) = -(x + y)^2 \quad (2).$$
Do $x, y$ là các số nguyên nên $xy(xy - 1)(xy + 1)$ là tích của ba số nguyên liên tiếp nên chia hết cho $6$. Từ (2) suy ra $(x + y)^2\ \vdots\ 6$, do đó $(x + y)\ \vdots\ 6$, mà $0 \le x + y \le 6$ nên $x + y \in \{0; 6\}$.
- Nếu $x + y = 0$, từ (2) suy ra $xy(xy - 1)(xy + 1) = 0$. Kết hợp với $xy < 0$, tìm được $xy = -1$. Từ đó ta có $(x; y) = (1; -1),\ (-1; 1)$.
- Nếu $x + y = 6$, từ (2) suy ra với $t = xy$: $t(t - 1)(t + 1) = -36 \Leftrightarrow t^3 - t + 36 = 0$ (3). Do $x, y$ nguyên và $xy < 0$ nên $t$ là ước nguyên âm của $36$, tức $t \in \{-1; -2; -3; -4; -6; -9; -12; -18; -36\}$, thay vào (3) đều không thỏa mãn.

*Cách 2.* Từ (1) suy ra $x^2 + xy + y^2 + x^3 y^3 = 0$ (4), mà $x^2 + y^2 > 0$ nên $xy(1 + x^2 y^2) < 0 \Leftrightarrow xy < 0$. Không mất tính tổng quát, giả sử $x > 0$:
- Nếu $x = 1$ thì thay vào (4) tìm được $y = -1$.
- Xét $x \ge 2$, do $xy < 0$ nên $y \le -1$, suy ra $x - y \ge 3$. Lại có $\dfrac{1}{x^3} - \dfrac{1}{y^3} < \dfrac{1}{2^3} + 1 < 2$, mâu thuẫn với $x - y = \dfrac{1}{x^3} - \dfrac{1}{y^3}$ (loại).

Vậy các cặp số nguyên $(x, y)$ nghiệm đúng phương trình đã cho là: $(-1; 1),\ (1; -1),\ (1; 1),\ (2; 2),\ (3; 3)$.

*Nhận xét.* Tuyên dương các bạn tại Hưng Yên, Điện Biên, Phú Thọ, Nghệ An có lời giải tốt. — *PHẠM THỊ BẠCH NGỌC*

### Bài T4/527
*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O; R)$, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $M$ là trung điểm của $AH$, kẻ tia $MN$ vuông góc với $BM$, $N$ thuộc $AC$. Chứng minh rằng $ON \parallel BC$ và $EM = R\cos A$.*

**Lời giải.** Gọi $L$ là trung điểm của $BC$. Dễ thấy $ME = \dfrac{1}{2}AH = OL = R\cos A$. Ta chỉ còn cần chứng minh $ON \parallel BC$.

**Cách 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-t4-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài T4/527">
</figure>

Gọi $H'$ là điểm đối xứng với $H$ qua $BC$ thì theo kết quả quen thuộc có $H' \in (O)$. Ta có $\widehat{H'ME} = 2\widehat{HAE} = 2\widehat{HBC} = \widehat{H'BE}$. Suy ra tứ giác $BMEH'$ nội tiếp. Lại có tứ giác $BMEN$ nội tiếp đường tròn đường kính $BN$, suy ra $\widehat{BH'N} = 90^\circ$. Kẻ đường kính $BB'$ của $(O)$, suy ra $H', N, B'$ thẳng hàng, và $B'C \perp BC \Rightarrow B'C \parallel AH'$, nên $AH'CB'$ là hình thang cân. Vậy $ON$ là trung trực của $AH'$, do đó $ON \parallel BC$.

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-t4-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài T4/527">
</figure>

Hạ $NK \perp BC$ tại $K$. Dễ thấy các điểm $B, E, M, N, K$ thuộc đường tròn đường kính $BN$. Tứ giác $MENK$ nội tiếp nên $\widehat{MKN} = \widehat{MEA}$ (1). Lại có $\widehat{MEA} = \widehat{MAE}$ (tính chất) (2) và $\widehat{MAE} = \widehat{KNC}$ (đồng vị) (3). Từ (1), (2), (3) suy ra $\widehat{MKN} = \widehat{KNC} \Rightarrow KM \parallel AC$. Vậy $AMKN$ là hình bình hành, do đó $NK = AM = \dfrac{1}{2}AH = OL$. Do đó $OLKN$ là hình chữ nhật, dẫn tới $ON \parallel BC$.

*Nhận xét.* Các bạn tại Nghệ An, Hưng Yên, Hà Tĩnh, Hà Nội có lời giải tốt. — *NGUYỄN THANH HỒNG*

### Bài T5/527
*Giải phương trình: $x^2 \sqrt[4]{2 - x^4} - x^4 + x^3 - 1 = 0$.*

**Lời giải.** ĐK: $2 - x^4 \ge 0$. Từ bất đẳng thức quen thuộc $(a + b)^2 \le 2(a^2 + b^2),\ a, b \in \mathbb{R}$, suy ra:
$$\frac{1}{4}(a + b)^4 \le (a^2 + b^2)^2 \le 2(a^4 + b^4) \Rightarrow (a + b)^4 \le 8(a^4 + b^4) \quad (1).$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b$. Phương trình đã cho tương đương với:
$$x^2\left(\sqrt[4]{2 - x^4} + x\right) = 1 + x^4 \quad (2).$$
Áp dụng bất đẳng thức (1) ta có:
$$\left(\sqrt[4]{2 - x^4} + x\right)^4 \le 8(2 - x^4 + x^4) = 16 \Rightarrow \sqrt[4]{2 - x^4} + x \le 2.$$
Do đó:
$$\text{VT}(2) = x^2\left(\sqrt[4]{2 - x^4} + x\right) \le 2x^2 \le 1 + x^4 = \text{VP}(2).$$
Như vậy phương trình (2) thỏa mãn khi và chỉ khi dấu đẳng thức của các bất đẳng thức trên xảy ra, nghĩa là:
$$\begin{cases} \sqrt[4]{2 - x^4} = x \\ x^4 = 1 \end{cases} \Leftrightarrow x = 1 \text{ (thỏa mãn ĐK)}.$$
Vậy phương trình đã cho có nghiệm duy nhất $x = 1$.

*Nhận xét.* Điều then chốt của lời giải là chứng minh $\sqrt[4]{2 - x^4} + x \le 2$. Tổng quát của (1): nếu $a, b \ge 0$ thì $(a + b)^n \le 2^{n-1}(a^n + b^n),\ n \ge 2, n \in \mathbb{N}$ (với $n$ chẵn thì đúng với mọi $a, b \in \mathbb{R}$). Các bạn tại Hưng Yên, Hà Nội, Nghệ An, Hà Tĩnh, Lâm Đồng có bài giải tốt. — *NGUYỄN ANH DŨNG*

## CÁC LỚP THPT

### Bài T6/527
*Cho các số thực $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 3$. Chứng minh rằng:*
$$8(2 - x)(2 - y)(2 - z) \ge (x + yz)(y + xz)(z + xy).$$

**Lời giải.** Tất cả các bất đẳng thức được dùng trong lời giải này được suy ra từ bất đẳng thức Cauchy cho hai số thực không âm. Đặt $a = \lvert x \rvert,\ b = \lvert y \rvert,\ c = \lvert z \rvert$, ta có:
- $2(2 - y)(2 - z) = 8 - 4(y + z) + 2yz = (2 - y - z)^2 + 4 - (y + z)^2 + 2yz \ge 4 - y^2 - z^2$ (1).
- $\lvert (y + zx)(z + xy) \rvert \le (b + ca)(c + ab) \le \dfrac{(b + ca + c + ab)^2}{4} = \dfrac{(b + c)^2(1 + a)^2}{4} \le (b^2 + c^2)(1 + a^2) = (3 - a^2)(1 + a^2)$.
- $\lvert x + yz \rvert \le a + bc \le a + \dfrac{b^2 + c^2}{2} = a + \dfrac{3 - a^2}{2} = \dfrac{4 - (a - 1)^2}{2} \le 2$.

Do đó:
$$(x + yz)(y + zx)(z + xy) \le \lvert x + yz \rvert \lvert (y + zx)(z + xy) \rvert \le 2(3 - a^2)(1 + a^2) = 2(3 - x^2)(1 + x^2) \quad (2).$$
Chú ý rằng $x^2 + y^2 + z^2 = 3$ nên $x^2 \le 3$, suy ra $x < 2$. Bởi vậy kết hợp với (1) và (2) ta suy ra:
$$8(2 - x)(2 - y)(2 - z) \ge 4(2 - x)(1 + x^2) = 2\left[3 + (x - 1)^2 - x^2\right](1 + x^2) \ge 2(3 - x^2)(1 + x^2) \ge (x + yz)(y + zx)(z + xy).$$
Bất đẳng thức đã cho được chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

*Nhận xét.* Đây là bài toán bất đẳng thức cơ bản, hay. Các bạn tại Bắc Ninh, Hà Nội, Hưng Yên, Phú Yên, Thừa Thiên Huế có lời giải tốt. — *NGUYỄN MINH ĐỨC*

### Bài T7/527
*Cho tam giác $ABC$ có các góc thỏa mãn $A \le B \le C \le 90^\circ$ và*
$$\begin{cases} \dfrac{1}{\sin A} + \dfrac{\sqrt{3}}{\sin B} + \dfrac{2}{\sin C} \ge 6, & (a) \\[6pt] \dfrac{\sqrt{3}}{2}\sin C - \cos A \ge \cos(B - C) - \sin B. & (b) \end{cases}$$
*Chứng minh rằng $\sin^4 A + \sin^4 B + \sin^4 C \le \dfrac{13}{8}$.*

**Lời giải (của tác giả Nguyễn Văn Thông).** Áp dụng bất đẳng thức Bunyakovsky ta có:
$$x^4 + y^4 \ge \frac{(x + y)^4}{8} \quad (1) \qquad \text{và} \qquad x^4 + y^4 + z^4 \ge \frac{(x + y + z)^4}{27} \quad (2).$$
Từ giả thiết (a) ta có $\dfrac{1}{2\sin A} + \dfrac{\sqrt{3}}{2\sin B} + \dfrac{1}{\sin C} \ge 3$. Áp dụng (2) ta được:
$$X := \frac{1}{16\sin^4 A} + \frac{9}{16\sin^4 B} + \frac{1}{\sin^4 C} \ge \frac{\left(\dfrac{1}{2\sin A} + \dfrac{\sqrt{3}}{2\sin B} + \dfrac{1}{\sin C}\right)^4}{27} \ge \frac{3^4}{27} = 3 \quad (3).$$
Từ điều kiện (b) ta có:
$$(b) \Leftrightarrow \frac{\sqrt{3}}{2}\sin C + \sin B \ge \cos(B - C) + \cos A = 2\cos\frac{A + B - C}{2}\cos\frac{A - B + C}{2} = 2\sin C \sin B$$
$$\Leftrightarrow \frac{\sqrt{3}}{2\sin B} + \frac{1}{\sin C} \ge 2.$$
Áp dụng (1) ta được:
$$Y := \frac{9}{16\sin^4 B} + \frac{1}{\sin^4 C} \ge \frac{\left(\dfrac{\sqrt{3}}{2\sin B} + \dfrac{1}{\sin C}\right)^4}{8} \ge \frac{2^4}{8} = 2 \quad (4).$$
Từ (3) và (4) suy ra:
$$\begin{aligned}
&X\sin^4 A + (\sin^4 B - \sin^4 A)Y + (\sin^4 C - \sin^4 B)\frac{1}{\sin^4 C} \\
&= \left(\frac{1}{16\sin^4 A} + \frac{9}{16\sin^4 B} + \frac{1}{\sin^4 C}\right)\sin^4 A + (\sin^4 B - \sin^4 A)\left(\frac{9}{16\sin^4 B} + \frac{1}{\sin^4 C}\right) + (\sin^4 C - \sin^4 B)\frac{1}{\sin^4 C} \\
&= \frac{1}{16} + \frac{9}{16} + 1 = \frac{13}{8}.
\end{aligned}$$
Do $X \ge 3,\ Y \ge 2,\ 0 < \sin C \le 1$ nên:
$$\frac{13}{8} = X\sin^4 A + (\sin^4 B - \sin^4 A)Y + (\sin^4 C - \sin^4 B)\frac{1}{\sin^4 C} \ge 3\sin^4 A + 2(\sin^4 B - \sin^4 A) + \sin^4 C - \sin^4 B = \sin^4 A + \sin^4 B + \sin^4 C.$$
Bất đẳng thức được chứng minh. Dấu bằng xảy ra khi và chỉ khi $\dfrac{1}{2\sin A} = \dfrac{\sqrt{3}}{2\sin B} = \dfrac{1}{\sin C} = 1$, hay $\widehat{A} = 30^\circ,\ \widehat{B} = 60^\circ,\ \widehat{C} = 90^\circ$.

*Nhận xét.* Bài toán khó, đòi hỏi kỹ thuật khéo léo; các bạn Nguyễn Trần Hoàng (Quảng Bình) và Tô Gia Bảo (Lâm Đồng) có lời giải tốt. — *TẠ DUY PHƯỢNG*

### Bài T8/527
*Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, $I_a, I_b, I_c$ tương ứng là tâm đường tròn bàng tiếp các góc $A, B, C$ của tam giác $ABC$. $AI_a$ cắt $(O)$ tại $D$ khác $A$. Trên $I_b D, I_c D$ lần lượt lấy các điểm $E, F$ sao cho $\widehat{ABC} = 2\widehat{I_a BE},\ \widehat{ACB} = 2\widehat{I_a CF}$, $E, F$ nằm trong tam giác $I_a BC$. Chứng minh rằng $EF$ cắt $I_b I_c$ tại một điểm nằm trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/527">
</figure>

**Lời giải.** Vì $A, B, C$ là chân ba đường cao của tam giác $I_a I_b I_c$, nên $(O)$ là đường tròn Euler của tam giác $I_a I_b I_c$. Do đó nếu gọi $M$ là trung điểm của $I_b I_c$ thì $M$ thuộc đường tròn $(O)$. Ta sẽ chứng minh $EF$ đi qua $M$.

Thật vậy, do $2\widehat{I_a BE} = \widehat{ABC} = 2\widehat{ABI_b}$ nên $\widehat{ABE} = \widehat{I_b BI_a} = 90^\circ$. Tương tự, $\widehat{ACF} = 90^\circ$. Gọi $G$ là giao điểm của $BE$ và $CF$ thì $G$ thuộc đường tròn $(O)$ và $G$ đối xứng với $A$ qua $O$, do đó $DG \parallel I_b I_c$. Chú ý rằng $M$ là trung điểm của $I_b I_c$, theo dấu hiệu nhận biết của chùm điều hòa thì $D(GM, FE) = -1$.

Mặt khác, dễ thấy $DB = DC,\ MB = MC$ suy ra $DB \cdot MC = DC \cdot MB$, dẫn đến $MBDC$ là tứ giác điều hòa. Do vậy $G(DM, FE) = -1 = D(GM, FE)$. Từ đó ba điểm $E, F, M$ thẳng hàng. Ta có điều cần chứng minh.

*Nhận xét.* 1) Cũng có thể giải bằng cách gọi $N$ là trung điểm $BC$, chỉ ra $I_a N$ và $I_a E$ đẳng giác đối với góc $\widehat{I_b I_a I_c}$. 2) Tất cả các bài gửi về đều đúng; tuyên dương các bạn tại Hưng Yên, Hà Tĩnh, Thừa Thiên Huế, Phú Yên, Bình Định, Bà Rịa – Vũng Tàu, Sóc Trăng, TP. Hồ Chí Minh. — *HỒ QUANG VINH*

### Bài T9/527
*Cho hàm số $f(x) = \dfrac{x^2 + ax + b}{x^2 + 1}$ với $a, b$ là các số nguyên. Biết rằng giá trị lớn nhất và giá trị nhỏ nhất của hàm số $f(x)$ đều là những số nguyên và tập giá trị của hàm số đã cho có chứa đúng $11$ số nguyên. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $M = a^2 + b^2$.*

**Lời giải (của tác giả đề toán).** Hàm số $f(x)$ xác định trên $\mathbb{R}$. Gọi $m$ là một giá trị thuộc miền giá trị của $f(x)$. Khi đó phương trình
$$\frac{x^2 + ax + b}{x^2 + 1} = m \Leftrightarrow (m - 1)x^2 - ax + m - b = 0 \quad (*) \text{ có nghiệm.}$$
- Với $m = 1$ thì phương trình trở thành $-ax + 1 - b = 0 \Leftrightarrow ax = 1 - b$. Phương trình có nghiệm khi $a \ne 0$ hoặc $a = 0, b = 1$.
- Với $m \ne 1$ thì phương trình $(*)$ có nghiệm khi và chỉ khi $\Delta = a^2 - 4(m - 1)(m - b) \ge 0 \Leftrightarrow 4m^2 - 4(b + 1)m - a^2 + 4b \le 0$
$$\Leftrightarrow \frac{b + 1 - \sqrt{a^2 + (b - 1)^2}}{2} \le m \le \frac{b + 1 + \sqrt{a^2 + (b - 1)^2}}{2}.$$
Kết hợp hai trường hợp, tập giá trị của hàm số $f(x)$ (khi $a \ne 0$) là
$$T = \left[\frac{b + 1 - \sqrt{a^2 + (b - 1)^2}}{2};\ \frac{b + 1 + \sqrt{a^2 + (b - 1)^2}}{2}\right].$$
Vì giá trị lớn nhất, giá trị nhỏ nhất là các số nguyên và tập giá trị chứa đúng $11$ số nguyên nên:
$$\frac{b + 1 + \sqrt{a^2 + (b - 1)^2}}{2} - \frac{b + 1 - \sqrt{a^2 + (b - 1)^2}}{2} = 10 \Leftrightarrow \sqrt{a^2 + (b - 1)^2} = 10.$$
Suy ra $T = \left[\dfrac{b - 9}{2};\ \dfrac{b + 11}{2}\right]$. Do GTLN và GTNN là các số nguyên nên $b$ là số lẻ. Ta có $a^2 + (b - 1)^2 = 100$ thì xảy ra $4$ trường hợp:
- TH1: $\begin{cases} a^2 = 100 \\ (b - 1)^2 = 0 \end{cases} \Rightarrow a^2 + b^2 = 101$.
- TH2: $\begin{cases} a^2 = 0 \\ (b - 1)^2 = 100 \end{cases}$. Trường hợp này không có đồng thời giá trị lớn nhất và giá trị nhỏ nhất.
- TH3: $\begin{cases} a^2 = 36 \\ (b - 1)^2 = 64 \end{cases} \Rightarrow a^2 + b^2 \in \{117; 85\}$.
- TH4: $\begin{cases} a^2 = 64 \\ (b - 1)^2 = 36 \end{cases} \Rightarrow a^2 + b^2 \in \{113; 89\}$.

Suy ra $a^2 + b^2 \in \{85; 89; 101; 113; 117\}$. Vậy $\max(a^2 + b^2) = 117$ và $\min(a^2 + b^2) = 85$.

*Nhận xét.* Một số bạn nhầm lấy $\max M = 221$ vì với $a = 0, b = 11$ thì $f(x)$ không có đồng thời GTLN và GTNN. Các bạn tại Hưng Yên, Bình Định, Bà Rịa – Vũng Tàu, Hà Nội có lời giải tốt. — *TRẦN HỮU NAM*

## TIẾN TỚI OLYMPIC TOÁN

### Bài T10/527
*Với mỗi số nguyên dương $n$, ta kí hiệu $f(n) = (n^2 + n + 1)^2 + 1$. Tìm số nguyên dương $k$ nhỏ nhất để tồn tại số nguyên dương $n$ sao cho $f(n) f(n + 1) \cdots f(n + k - 1)$ là số chính phương.*

**Lời giải (dựa trên ý của bạn Trần Minh Hoàng, 8E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).** Ta có:
$$f(n) = (n^2 + n + 1)^2 + 1 = (n^2 + 1)\left[(n + 1)^2 + 1\right].$$
Do đó $A = f(n) f(n + 1) \cdots f(n + k - 1) = (n^2 + 1)\left[(n + k)^2 + 1\right] \cdot T$, ở đó $T = \left[(n + 1)^2 + 1\right]^2 \left[(n + 2)^2 + 1\right]^2 \cdots \left[(n + k - 1)^2 + 1\right]^2$.

Do đó $A$ là số chính phương khi và chỉ khi $M = (n^2 + 1)\left[(n + k)^2 + 1\right]$ là số chính phương.

Ta có $M = \left[n(n + k) + 1\right]^2 + k^2$. Nếu $k$ lẻ thì $n(n + k) + 1$ lẻ nên $M \equiv 1 + 1 = 2 \pmod 4$, không là số chính phương. Do đó $k$ chẵn.
- Với $k = 2$, đặt $M = c^2$. Ta có $c^2 = (n^2 + 2n + 1)^2 + 4 \Rightarrow \left[c - (n^2 + 2n + 1)\right]\left[c + (n^2 + 2n + 1)\right] = 4 \Rightarrow c - (n^2 + 2n + 1) = 2,\ c + (n^2 + 2n + 1) = 2 \Rightarrow n^2 + 2n + 1 = 0$: vô lý.
- Với $k = 4$. Ta có $c^2 = (n^2 + 4n + 1)^2 + 16 \Rightarrow \left[c - (n^2 + 4n + 1)\right]\left[c + (n^2 + 4n + 1)\right] = 16 \Rightarrow c - (n^2 + 4n + 1) = 2,\ c + (n^2 + 4n + 1) = 8 \Rightarrow n^2 + 4n - 2 = 0$: không tồn tại $n$ nguyên dương thỏa mãn.
- Với $k = 6$. Chọn $n = 1$ thì $M = 100$ là số chính phương.

Vậy $k$ nhỏ nhất là $k = 6$.

*Nhận xét.* Các bạn tại Hà Nội, Phú Yên, Hưng Yên, Bà Rịa – Vũng Tàu có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

### Bài T11/527
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(f(x) + y) = f(f(x)) - y f(x) + f(-y) - 2,\ \forall x, y \in \mathbb{R} \quad (1).$$

**Lời giải (theo đa số các bạn).** Giả sử $f(x)$ là nghiệm của bài toán thì $a := f(0) \ne 0$. Thật vậy, nếu $f(0) = 0$ thì khi thay $x = 0, y = 0$ vào (1) sẽ dẫn đến $0 = -2$: vô lý.

Thay $x = 0$ vào (1), ta được:
$$f(a + y) = f(a) - ay + f(-y) - 2,\ \forall y \in \mathbb{R} \Leftrightarrow f(a + y) - f(-y) = f(a) - ay - 2,\ \forall y \in \mathbb{R} \quad (2).$$
Nhận xét rằng vế phải của (2) là đa thức bậc nhất nên vế phải là ánh xạ toàn ánh lên $\mathbb{R}$. Suy ra tập hợp $\{f(x) - f(y),\ \forall x, y \in \mathbb{R}\} = \mathbb{R}$.

Thay $y$ bởi $-f(y)$ vào (1), ta được:
$$f[f(x) - f(y)] = f(f(x)) + f(y)f(x) + f(f(y)) - 2,\ \forall x, y \in \mathbb{R} \quad (3).$$
Thay $y = x$ vào (3), ta được:
$$a = f(f(x)) + f(x)f(x) + f(f(x)) - 2,\ \forall x \in \mathbb{R} \Leftrightarrow f(f(x)) = \frac{a - f^2(x)}{2} + 1 \quad (4).$$
Thế (4) vào (3), ta thu được:
$$f[f(x) - f(y)] = \frac{a - f^2(x)}{2} + 1 + f(y)f(x) + \frac{a - f^2(y)}{2} + 1 - 2 = a - \frac{[f(x) - f(y)]^2}{2},\ \forall x, y \in \mathbb{R}.$$
Suy ra $f(x) = a - \dfrac{x^2}{2},\ \forall x \in \mathbb{R}$. Thay vào (1) ta thu được $a = 2$.

Vậy hàm số cần tìm là $f(x) = 2 - \dfrac{x^2}{2},\ \forall x \in \mathbb{R}$.

*Nhận xét.* Đa số các bạn đều giải theo cách trên; các bạn tại Bà Rịa – Vũng Tàu, Bình Định, Thừa Thiên Huế, Hưng Yên, Hà Tĩnh, Quảng Nam có lời giải đúng. — *NGUYỄN VĂN MẬU*

### Bài T12/527
*Cho tam giác $ABC$ cân tại $A$ nội tiếp đường tròn $(O)$ với $AD$ là đường kính của $(O)$. Các điểm $E, F$ lần lượt thuộc $DC, DB$. $G$ thuộc $EF$ sao cho $\dfrac{GF}{GE} = \dfrac{FB}{CE}$. Chứng minh rằng $CG$ và $AF$ cắt nhau trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/527">
</figure>

**Lời giải (theo bạn Thái Quang Phát, 11T1, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).** Gọi $H$ là giao điểm thứ hai của $AF$ và $(O)$; $G'$ là giao điểm $CH$ và $EF$. Dễ thấy:
$$\widehat{CG'E} = \widehat{HG'F};\qquad \widehat{G'HF} = \widehat{CHA};\qquad \triangle FDH \sim \triangle FAB.$$
Từ đó, áp dụng định lí sin cho các tam giác $G'CE,\ G'HF$, suy ra:
$$\begin{aligned}
\frac{G'E}{G'F} &= \frac{G'E}{CE} \cdot \frac{HF}{G'F} \cdot \frac{CE}{HF} = \frac{\sin\widehat{G'CE}}{\sin\widehat{CG'E}} \cdot \frac{\sin\widehat{HG'F}}{\sin\widehat{G'HF}} \cdot \frac{CE}{HF} \\
&= \frac{\sin\widehat{G'CE}}{\sin\widehat{G'HF}} \cdot \frac{CE}{HF} = \frac{\sin\widehat{HCD}}{\sin\widehat{CHA}} \cdot \frac{CE}{HF} = \frac{HD}{CA} \cdot \frac{CE}{HF} = \frac{HD}{BA} \cdot \frac{CE}{HF} = \frac{HF}{BF} \cdot \frac{CE}{HF} = \frac{CE}{BF} = \frac{GE}{GF}.
\end{aligned}$$
Lại có $G$ và $G'$ cùng thuộc đoạn $EF$. Vậy $G$ trùng $G'$ (đpcm).

*Nhận xét.* Có $10$ bạn tham gia giải bài (tại Hưng Yên, Quảng Nam, Bình Định, Thừa Thiên Huế, Phú Yên). Bạn Nguyễn Huy Hoàng đề nghị đề bài cần nói rõ các điểm $E, F, G$ theo thứ tự thuộc các đoạn $CD, BD, EF$. — *NGUYỄN MINH HÀ*

## VẬT LÝ

### Bài L1/527
*Một con lắc lò xo nằm ngang gồm vật nặng có khối lượng $m = 0,1\ \text{kg}$, lò xo có độ cứng $k = 10\ \text{N/m}$, hệ số ma sát giữa vật và mặt phẳng ngang là $\mu = 0,1$. Kéo con lắc tới vị trí sao cho lò xo dãn $5\ \text{cm}$ rồi thả nhẹ. Xác định khoảng thời gian từ lúc dao động đến khi lò xo không biến dạng lần đầu tiên. Lấy $g = 10\ \text{m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-07-l1.svg' | relative_url }}" alt="Sơ đồ con lắc lò xo nằm ngang có ma sát Bài L1/527">
</figure>

**Lời giải.** Khi vật đi từ $P$ về $O$, lực ma sát hướng ngược lại nên tâm dao động dịch chuyển từ $O$ đến $I$ sao cho:
$$OI = \frac{F_{\text{ms}}}{k} = \frac{\mu m g}{k} = \frac{0,1 \cdot 0,1 \cdot 10}{10} = 0,01\ \text{m} = 1\ \text{cm}.$$
Biên độ so với $I$ là $A = OP - OI = 4\ \text{cm}$.

Chu kì: $T = 2\pi\sqrt{\dfrac{m}{k}} = \dfrac{\pi}{5}\ (\text{s})$. Tần số góc: $\omega = \dfrac{2\pi}{T} = 10\ \text{rad/s}$.

Thời gian đi từ $P$ đến $O$:
$$t = \frac{T}{4} + \frac{1}{\omega}\arcsin\frac{IO}{IP} = \frac{\pi}{20} + \frac{1}{10}\arcsin\frac{1}{4} \approx 0,1823\ \text{s}.$$

*Nhận xét.* Chúc mừng các bạn tại Đồng Tháp và Thừa Thiên Huế đã có lời giải đúng. — *ĐINH THỊ THÁI QUỲNH*

### Bài L2/527
*Một đoạn mạch điện $AB$ gồm hai đoạn $AM$ và $MB$ mắc nối tiếp. Trên đoạn $AM$ có điện trở $R = 200\ \Omega$ và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu của đoạn mạch một điện áp xoay chiều có giá trị hiệu dụng $U$ và có tần số thay đổi được. Điều chỉnh tần số để cho điện áp hiệu dụng trên đoạn mạch $MB$ đạt cực đại thì thấy điện áp trên đoạn mạch $AM$ lệch pha $\dfrac{\pi}{4}$ so với cường độ dòng điện. Xác định tổng trở của đoạn mạch.*

**Lời giải.** Ta có:
$$U_C = I \cdot Z_C = \frac{U}{\omega C \sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}} = \frac{U}{\sqrt{L^2 C^2 \omega^4 - \left(R^2 C^2 - 2LC\right)\omega^2 + 1}}.$$
Khi tần số dòng điện thay đổi, để $U_C$ đạt cực đại ta có:
$$\omega = \frac{1}{L}\sqrt{\frac{L}{C} - \frac{R^2}{2}} \Rightarrow \frac{Z_L}{R} \cdot \frac{Z_C - Z_L}{R} = \frac{1}{2} \quad (1).$$
Theo bài ra hiệu điện thế giữa $2$ điểm $A, M$ lệch pha $\dfrac{\pi}{4}$ so với dòng điện nên:
$$\tan\frac{\pi}{4} = \frac{Z_L}{R} = 1 \quad (2).$$
Từ (1) và (2) suy ra $Z_C - Z_L = \dfrac{R}{2}$. Do đó tổng trở của mạch bằng:
$$Z = \sqrt{R^2 + (Z_L - Z_C)^2} = \sqrt{\frac{5R^2}{4}} = \frac{\sqrt{5}}{2}R \approx 223,6\ \Omega.$$

*Nhận xét.* Rất tiếc là không có bạn nào gửi bài giải cho bài vật lý này. — *NGUYỄN XUÂN QUANG*
