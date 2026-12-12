---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/518 – T12/518, L1/518 – L2/518)"
slug: "07-giai-bai-ky-truoc-518"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 522
month: 12
year: 2020
magazine_pages: "24–32"
pages: "24–32"
lang: vi
permalink: /thtt/522/07-giai-bai-ky-truoc-518/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-gbkt.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/518

*Tìm các số nguyên tố $x, y, z$ thỏa mãn đẳng thức $x^5 + y^3 - (x + y)^2 = 3z^3$.*

**Lời giải.** Ta biến đổi như sau:
$$\begin{aligned}
0 &= x^5 + y^3 - (x + y)^2 - 3z^3 \\
&= x^5 + y^3 - x^2 - y^2 - 2xy - 3z^3 \\
&= x^2(x^3 - 1) + y^2(y - 1) - 2xy - 3z^3.
\end{aligned}$$
Ta thấy: $x(x^3 - 1)$ là số chẵn dù $x$ là số chẵn hay số lẻ (vì khi $x$ lẻ thì $x^3 - 1$ là số chẵn), tích hai số nguyên liên tiếp $y(y - 1)$ là số chẵn, tích $2xy$ là số chẵn mà $x^2(x^3 - 1) + y^2(y - 1) - 2xy - 3z^3 = 0$, do đó $3z^3$ phải là số chẵn, suy ra $z^3$ là số chẵn, do đó $z$ là số chẵn. Theo giả thiết $z$ là số nguyên tố nên chỉ xảy ra $z = 2$. Thay vào đẳng thức trên được:
$$x^2(x^3 - 2) + y^2(y - 2) + x^2 + y^2 - 2xy - 24 = 0$$
hay $x^2(x^3 - 2) + y^2(y - 2) + (x - y)^2 - 24 = 0$.

Các số $x, y$ đều là số nguyên tố nên $x \ge 2$, $y \ge 2$ và $(x - y)^2 \ge 0$.

- Nếu $x = 2, \ y \ge 2$ thì có:
  $$2^2(2^3 - 2) + y^2(y - 2) + (y - 2)^2 - 24 = 24 + y^2(y - 2) + (y - 2)^2 - 24 = (y - 2)(y^2 + y - 2) = 0,$$
  do $y \ge 2$ nên đẳng thức này xảy ra chỉ khi $y = 2$. Thử lại thấy $2^2(2^3 - 2) + 2^2(2 - 2) + (2 - 2)^2 - 24 = 0$, thỏa mãn.
- Nếu $x \ge 3, \ y \ge 2$ thì do $y^2(y - 2) + (x - y)^2 \ge 0$ và
  $$x^5 - 2x^2 - 24 = x^3 x^2 - 2x^2 - 24 \ge 27x^2 - 2x^2 - 24 = 25x^2 - 24 > 0$$
  vì $x \ge 3$, do đó đẳng thức $x^2(x^3 - 2) + y^2(y - 2) + (x - y)^2 - 24 = 0$ không xảy ra.

Vậy bài toán chỉ có một nghiệm là $x = y = z = 2$.

*Nhận xét.* Một số bạn chỉ ra đúng đáp số nhưng lập luận không chặt chẽ, hoặc chia nhiều trường hợp nên lời giải dài. Có 4 bạn ở Nghệ An, Hà Nội có lời giải đúng.  
**NGUYỄN VIỆT HẢI**

---

### Bài T2/518 (Lớp 7)

*Cho tam giác $ABC$, $M$ là điểm trên cạnh $AB$ sao cho $MB = \dfrac{1}{4}AB$, $I$ là điểm trên cạnh $BC$ sao cho $IC = \dfrac{3}{8}BC$, $N$ là điểm đối xứng với điểm $A$ qua $I$. Chứng minh rằng $MN \parallel AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t2-518.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/518">
</figure>

**Lời giải.** Từ $N$ kẻ song song với $AC$, cắt $BC$ tại $Q$ và $AB$ tại $M'$. Ta có $IQ = IC$. Do $N$ đối xứng với $A$ qua $I$, cho nên $ACNQ$ là hình bình hành. Từ $IC = \dfrac{3}{8}BC$, ta có $QC = \dfrac{3}{4}BC$, và $BQ = BC - QC = \dfrac{1}{4}BC$. Vì $QM' \parallel AC$, cho nên $M'B = \dfrac{1}{4}AB$ theo định lý Thales. Do $MB = \dfrac{1}{4}AB$, cho nên $M$ trùng $M'$. Vậy $NM \parallel AC$.

*Nhận xét.* Quá ít bạn gửi lời giải bài này. Một số bạn xét trung điểm của $AM$ hoặc chọn $Q$ sao cho $QI = IC$ đều có lời giải đúng và tương đối ngắn gọn (tuyên dương 9 bạn ở Vĩnh Phúc, Hà Nội, Quảng Ngãi, Nghệ An).  
**VŨ ĐÌNH HÒA**

---

### Bài T3/518

*Giải phương trình*
$$\sqrt[3]{x + 2020} + \sqrt[3]{x + 2021} + \sqrt[3]{x + 2022} = 0.$$

**Lời giải.** Từ hệ thức quen thuộc $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$ ta có: nếu $a + b + c = 0$ thì
$$a^3 + b^3 + c^3 - 3abc = 0 \quad (1).$$
Đặt $t = x + 2021$, phương trình trở thành $\sqrt[3]{t - 1} + \sqrt[3]{t} + \sqrt[3]{t + 1} = 0$.

Áp dụng (1), suy ra:
$$t - 1 + t + t + 1 - 3\sqrt[3]{(t - 1)t(t + 1)} = 0 \Leftrightarrow 3t = 3\sqrt[3]{t^3 - t} \Leftrightarrow t^3 = t^3 - t \Leftrightarrow t = 0.$$
Nghĩa là: $x + 2021 = 0 \Leftrightarrow x = -2021$.

Thử lại, ta thấy $x = -2021$ thỏa mãn đầu bài. Vậy phương trình có nghiệm duy nhất $x = -2021$.

*Nhận xét.*  
1) Điều then chốt trong cách giải trên là sử dụng nhận xét: Nếu $a + b + c = 0$ thì $a^3 + b^3 + c^3 - 3abc = 0$.  
2) Có thể giải bài toán bằng cách khác như sau: Đặt $f(x) = \sqrt[3]{x + 2020} + \sqrt[3]{x + 2021} + \sqrt[3]{x + 2022}$, với mọi số $a, b$ ta có: $a > b \Leftrightarrow f(a) > f(b)$. Dễ thấy $f(-2021) = 0$: PT thỏa mãn; nếu $x < -2021 \Rightarrow f(x) < 0$; nếu $x > -2021 \Rightarrow f(x) > 0$. Vậy phương trình có nghiệm duy nhất $x = -2021$. Tổng quát: nếu $f(x)$ là hàm số luôn đồng biến (hoặc luôn nghịch biến) và $f(x_0) = 0$ thì PT $f(x) = 0$ có nghiệm duy nhất $x = x_0$.  
(Tuyên dương 8 bạn ở Vĩnh Phúc, Hà Nội, Hà Tĩnh, Nghệ An, Sóc Trăng, Hải Phòng có bài giải tốt.)  
**NGUYỄN ANH DŨNG**

---

### Bài T4/518

*Cho tam giác $ABC$ nhọn ($AB > BC$) nội tiếp đường tròn $(O)$. Vẽ hai đường cao $AD$ và $CE$ của tam giác $ABC$. Gọi $I$ là trung điểm của $DE$. Tia $AI$ cắt $(O)$ tại $K$ ($K \ne A$). Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $IDK$ nằm trên $BD$.*

**Lời giải. Cách 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t4-518-c1.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/518 Cách 1">
</figure>

Gọi $F$ là chân đường cao đỉnh $B$ của $\triangle ABC$ và $J$ là giao điểm thứ hai của $BH$ với đường tròn $(O)$. Dễ thấy các tứ giác $ACDE, DHFC$ nội tiếp, ta có:
$$\widehat{HDF} = \widehat{HCF} = \widehat{EDA}, \quad \widehat{DHF} = 180^\circ - \widehat{DCF} = \widehat{DEA}.$$
$$\Rightarrow \triangle DHF \sim \triangle DEA \text{ (g.g)} \Rightarrow \frac{HD}{ED} = \frac{HF}{EA} \quad (1).$$
Mặt khác, $F$ là trung điểm $HJ$ (kết quả quen thuộc) và $I$ là trung điểm $ED$, kết hợp với (1) ta có:
$$\frac{2HD}{ED} = \frac{2HF}{EA} \Leftrightarrow \frac{HD}{EI} = \frac{HJ}{EA}.$$
Suy ra $\triangle HDJ \sim \triangle EIA$ (c.g.c), nên $\widehat{HJD} = \widehat{EAI}$, mà $\widehat{HJD} = \widehat{BJK}$ (chắn cung $BK$), do đó $J, D, K$ thẳng hàng. Từ đó:
$$\widehat{DKI} = \widehat{JKA} = \widehat{JBA} = \widehat{EBH} = \widehat{EDH} = \widehat{IDH}.$$
Suy ra $AD$ là tiếp tuyến của đường tròn $(IDK)$. Vậy tâm của đường tròn $(IDK)$ nằm trên $BD$.

**Cách 2.** *(Dựa theo bạn Trần Minh Hoàng, 8E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t4-518-c2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/518 Cách 2">
</figure>

Hạ $DL \perp AB$ tại $L$, ta có $IE = ID = IL$. Ta có:
$$\widehat{ILE} = \widehat{IEL} = \widehat{ACB} = \widehat{AKB} = \widehat{IKB}.$$
Suy ra tứ giác $BLIK$ nội tiếp. Sử dụng phương tích ta có: $AI \cdot AK = AL \cdot AB$.

Mặt khác, áp dụng hệ thức trong tam giác vuông $ADB$ ta có $AL \cdot AB = AD^2$, dẫn đến $AI \cdot AK = AD^2$.

Suy ra $AD$ là tiếp tuyến của đường tròn $(IDK)$, từ đó ta có điều phải chứng minh.

*Nhận xét.* Ngoài bạn Hoàng, các bạn tham gia giải đều cho lời giải dài và trình bày chưa tốt.  
**NGUYỄN THANH HỒNG**

---

### Bài T5/518

*Tìm giá trị nhỏ nhất của biểu thức*
$$\frac{a^3}{1 - a^2} + \frac{b^3}{1 - b^2} + \frac{c^3}{1 - c^2}$$
*trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $a + b + c = 1$.*

**Lời giải.** Trước hết ta chứng minh bất đẳng thức: Với $a, b, c, x, y, z$ là các số dương thì
$$\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} \ge \frac{(a + b + c)^2}{x + y + z} \quad (*).$$
Thật vậy, áp dụng BĐT Bunyakovsky, ta có:
$$\left(\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z}\right)(x + y + z) \ge \left(\frac{a}{\sqrt{x}} \cdot \sqrt{x} + \frac{b}{\sqrt{y}} \cdot \sqrt{y} + \frac{c}{\sqrt{z}} \cdot \sqrt{z}\right)^2 = (a + b + c)^2$$
$$\Leftrightarrow \frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} \ge \frac{(a + b + c)^2}{x + y + z}.$$
Đẳng thức xảy ra khi $\dfrac{a}{x} = \dfrac{b}{y} = \dfrac{c}{z}$.

Trở lại bài toán: Áp dụng BĐT $(*)$ ta có:
$$\frac{a^3}{1 - a^2} + \frac{b^3}{1 - b^2} + \frac{c^3}{1 - c^2} = \frac{a^4}{a - a^3} + \frac{b^4}{b - b^3} + \frac{c^4}{c - c^3} \ge \frac{(a^2 + b^2 + c^2)^2}{(a + b + c) - (a^3 + b^3 + c^3)}.$$
Lại áp dụng BĐT Bunyakovsky và $a + b + c = 1$, ta có:
$$\begin{aligned}
a^3 + b^3 + c^3 &= (a^3 + b^3 + c^3)(a + b + c) \ge (\sqrt{a^3}\cdot\sqrt{a} + \sqrt{b^3}\cdot\sqrt{b} + \sqrt{c^3}\cdot\sqrt{c})^2 \\
&= (a^2 + b^2 + c^2)^2 \ge \left(\frac{1}{3}(a + b + c)^2\right)^2 = \frac{1}{9}(a + b + c)^4 = \frac{1}{9}.
\end{aligned}$$
Suy ra: $a^2 + b^2 + c^2 \ge \dfrac{1}{3}$. Do đó:
$$\frac{a^3}{1 - a^2} + \frac{b^3}{1 - b^2} + \frac{c^3}{1 - c^2} \ge \left(\frac{1}{3}\right)^2 : \left(1 - \frac{1}{9}\right) = \frac{1}{8}.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$.

Vậy GTNN của biểu thức $\dfrac{a^3}{1 - a^2} + \dfrac{b^3}{1 - b^2} + \dfrac{c^3}{1 - c^2}$ là $\dfrac{1}{8}$ xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

*Nhận xét.* Đa số các bạn gửi bài đều làm theo cách tương tự như trên (tuyên dương 8 bạn ở Hà Nội, Vĩnh Phúc, Hải Phòng, Nghệ An, Hà Tĩnh, Tây Ninh, Sóc Trăng).  
**PHẠM THỊ BẠCH NGỌC**

---

### Bài T6/518

*Giải hệ phương trình*
$$\begin{cases} \dfrac{1}{\sqrt{4x^2 + 8x + 5}} + \dfrac{1}{\sqrt{4y^2 - 8y + 5}} = \dfrac{2}{\sqrt{(x + y)^2 + 1}} \\ \dfrac{1}{\sqrt{x - 1}} + \dfrac{1}{\sqrt{y - 3}} = \dfrac{2\sqrt{5}}{5}. \end{cases}$$

**Lời giải.** ĐK: $x > 1, \ y > 3$. Phương trình thứ nhất tương đương với
$$\frac{1}{\sqrt{4(x + 1)^2 + 1}} + \frac{1}{\sqrt{4(y - 1)^2 + 1}} = \frac{4}{\sqrt{4(x + y)^2 + 4}} \Leftrightarrow \frac{1}{\sqrt{a^2 + 1}} + \frac{1}{\sqrt{b^2 + 1}} = \frac{4}{\sqrt{(a + b)^2 + 4}},$$
trong đó $a = 2(x + 1), \ b = 2(y - 1), \ a > 4, \ b > 4$.

Áp dụng BĐT Cauchy cho hai số thực dương ta có: $\dfrac{1}{\sqrt{a^2 + 1}} + \dfrac{1}{\sqrt{b^2 + 1}} \ge \dfrac{2}{\sqrt[4]{(a^2 + 1)(b^2 + 1)}}$.

Ta sẽ chứng minh
$$\frac{2}{\sqrt[4]{(a^2 + 1)(b^2 + 1)}} \ge \frac{4}{\sqrt{(a + b)^2 + 4}} \Leftrightarrow ((a + b)^2 + 4)^2 \ge 16(a^2 + 1)(b^2 + 1) \quad (1).$$
Thật vậy ta có:
$$\begin{aligned}
((a + b)^2 + 4)^2 - 16(a^2 + 1)(b^2 + 1) &= (a + b)^4 + 8(a + b)^2 + 16 - 16a^2 b^2 - 16a^2 - 16b^2 - 16 \\
&= a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4 + 8a^2 + 16ab + 8b^2 - 16a^2 b^2 - 16a^2 - 16b^2 \\
&= (a^4 - 2a^2 b^2 + b^4) + 4ab(a^2 - 2ab + b^2) - 8(a^2 - 2ab + b^2) \\
&= (a^2 - b^2)^2 + 4ab(a - b)^2 - 8(a - b)^2 \\
&= (a - b)^2((a + b)^2 + 4ab - 8) \ge 0,
\end{aligned}$$
vì $(a + b)^2 + 4ab > 8$ do $a > 4, \ b > 4$.

Như vậy BĐT (1) đúng. Dấu bằng xảy ra khi $a = b \Leftrightarrow x + 1 = y - 1 \Leftrightarrow x - 1 = y - 3$. Do đó từ phương trình thứ hai:
$$\frac{1}{\sqrt{x - 1}} + \frac{1}{\sqrt{y - 3}} = \frac{2\sqrt{5}}{5} \Rightarrow x - 1 = y - 3 = 5 \Rightarrow x = 6, \ y = 8.$$
Vậy hệ phương trình có nghiệm duy nhất $x = 6, \ y = 8$.

*Nhận xét.* Hệ phương trình trên thuộc loại hệ phương trình mà một bất đẳng thức nào đó có đẳng thức xảy ra (có 11 bạn ở Vĩnh Phúc, Hưng Yên, Nam Định, Quảng Bình, Quảng Nam, Vĩnh Long, Đồng Tháp, Bình Định, Bình Dương có lời giải đúng).  
**NGUYỄN MINH ĐỨC**

---

### Bài T7/518

*Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh rằng*
$$8abc - 8 \le (ab + bc + ca + 1)^2 \quad (1).$$

**Lời giải. Cách 1.** Đặt $ab + bc + ca = q$, $abc = r$, ta quy về chứng minh: $8r - 8 \le (q + 1)^2$. Bất đẳng thức này tương đương với $(q + 5)^2 \ge 8(q + r + 2)$.

Đặt $1 + a = x, \ 1 + b = y, \ 1 + c = z$, ta được: $x + y + z = 4$ và
$$q + 5 = ab + bc + ca + 2(a + b + c) + 3 = xy + yz + zx;$$
$$q + r + 2 = abc + ab + bc + ca + a + b + c + 1 = xyz.$$
Từ đó ta có điều cần chứng minh vì
$$(q + 5)^2 - 8(q + r + 2) = (xy + yz + zx)^2 - 2(x + y + z)xyz = x^2 y^2 + y^2 z^2 + z^2 x^2 \ge 0.$$

**Cách 2.**
- **TH1:** Nếu các số $a, b, c$ không dương. Khi đó $abc \le 0$ nên $\text{VT} < 0$, mà $\text{VP} \ge 0$ nên (1) luôn đúng.
- **TH2:** Nếu các số $a, b, c$ không âm. Khi đó theo BĐT Cauchy ta có: $abc \le \dfrac{(a + b + c)^3}{27} = \dfrac{1}{27}$. Khi đó $\text{VT} < 0$ nên (1) đúng.
- **TH3:** Hai trong 3 số $a, b, c$ là các số không âm, số còn lại là số không dương. Khi đó $abc \le 0$ nên $\text{VT} < 0$, do đó (1) đúng.
- **TH4:** Hai trong 3 số $a, b, c$ là các số không dương, số còn lại là số không âm. Không mất tính tổng quát, giả sử $c \ge 0, \ a \le 0, \ b \le 0$. Đặt $a = -p, \ b = -q$. Khi đó $p, c, q \ge 0$, $a + b + c = 1 \Leftrightarrow c = 1 + p + q$ và
  $$\text{VT} = 8pq(1 + p + q) - 8; \quad \text{VP} = ((p + q)^2 + p + q - pq - 1)^2.$$
  Đặt $p + q = x \ge 0, \ pq = y \ge 0$. Theo BĐT Cauchy thì $x^2 \ge 4y$. Ta cần chứng minh:
  $$8y(x + 1) - 8 \le (x^2 + x - y - 1)^2$$
  $$\Leftrightarrow x^4 + 2x^3 - x^2 - 2x^2 y - 2x - 10xy + 9 + y^2 - 6y \ge 0$$
  $$\Leftrightarrow (y - 1)^2 + (x^2 - 4y) + x^4 + 2x^3 - 2x^2 - 2x^2 y - 2x - 10xy + 8 \ge 0.$$
  Ta có:
  $$x^4 + 2x^3 - 2x^2 - 2x^2 y - 2x - 10xy + 8 \ge x^4 + 2x^3 - 2x^2 - \frac{2x^2 \cdot x^2}{4} - 2x - \frac{10x \cdot x^2}{4} + 8 = \frac{(x - 2)^2(x^2 + 3x + 4)}{2} \ge 0.$$
  Mặt khác $(y - 1)^2 \ge 0, \ x^2 - 4y \ge 0$ nên (1) đúng.

Dấu "$=$" xảy ra khi $x = 2, \ y = 1$ hay $p = q = 1$ hay $a = b = -1, \ c = 3$ và các hoán vị.

*Nhận xét.* Cách 1 là lời giải của tác giả đề toán. Cách thứ 2 là cách giải của đa số các bạn, dài hơn nhưng cho biết khi nào dấu "$=$" trong (1) xảy ra (có 8 bạn ở Hưng Yên, Hà Nội, Hải Phòng, Thừa Thiên Huế, Đồng Tháp, Sóc Trăng, Bà Rịa – Vũng Tàu có lời giải đúng).  
**TRẦN HỮU NAM**

---

### Bài T8/518

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có trực tâm $H$. Gọi $X, Y, Z$ lần lượt là giao điểm thứ hai của các đường tròn $(AOH), (BOH), (COH)$ với $(O)$. Chứng minh rằng $H$ là tâm đường tròn nội tiếp tam giác $XYZ$. (Kí hiệu $(UVW)$ chỉ đường tròn ngoại tiếp tam giác $UVW$).*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và có trực tâm là $H$. $AH$ cắt lại đường tròn $(O)$ tại $D$. Đường tròn ngoại tiếp tam giác $AOH$ cắt đường tròn $(O)$ tại điểm thứ hai $X$. Khi đó $OH$ là đường trung trực của đoạn thẳng $XD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t8-518-bd.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài T8/518">
</figure>

*Chứng minh.* Xét trường hợp $AB < AC$. Các trường hợp khác ta chứng minh tương tự.

Do bốn điểm $A, X, H, O$ cùng nằm trên một đường tròn, nên:
$$\widehat{OXH} = \widehat{OAH} = \widehat{ODH}; \quad \widehat{XOH} = \widehat{XAH} = \frac{1}{2}\widehat{XOD} \Rightarrow \widehat{XOH} = \widehat{DOH}.$$
Kết hợp với $OX = OD$ ta thấy $\triangle OXH = \triangle ODH$ (g.c.g), suy ra $HX = HD$. Từ đó $OH$ là đường trung trực của đoạn thẳng $XD$. Bổ đề được chứng minh.

**Trở lại bài T8/518.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t8-518-main.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/518">
</figure>

Giả sử $AH, BH, CH$ cắt lại đường tròn $(O)$ theo thứ tự tại $D, E, F$. Từ bổ đề trên suy ra $OH$ là đường trung trực chung của ba đoạn thẳng $DX, EY, FZ$. Để ý rằng $H, D$ đối xứng với nhau qua $BC$; $H, F$ đối xứng với nhau qua $AB$ nên $BH = BD$; $BH = BF$ dẫn đến $BD = BF$. Từ đây dễ thấy $EH$ là phân giác của góc $FED$. Tương tự, $DH$ là phân giác của góc $EDF$. Vậy $H$ là tâm đường tròn nội tiếp tam giác $DEF$.

Xét phép đối xứng trục $OH$ (kí hiệu là $\text{Đ}_{OH}$) thì $\text{Đ}_{OH}: X \mapsto D; \ Y \mapsto E; \ Z \mapsto F$. Vì phép đối xứng trục bảo toàn góc, nên $\widehat{HXY} = \widehat{HDE} = \widehat{HDF} = \widehat{HXZ}$. Nghĩa là $XH$ là phân giác của góc $ZXY$. Tương tự $YH$ là phân giác của góc $XYZ$. Do đó $H$ là tâm đường tròn nội tiếp tam giác $XYZ$.

*Nhận xét.* Mấu chốt của bài toán là kết quả ở bổ đề. Tất cả các lời giải gửi về Tòa soạn đều đúng với lời giải tương tự như cách giải trên (tuyên dương 7 bạn ở Bắc Ninh, Nam Định, Quảng Bình, Đồng Tháp, Bình Định, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh).  
**HỒ QUANG VINH**

---

### Bài T9/518

*Tìm tất cả các số thực $x, y, z$ thỏa mãn phương trình*
$$2^{x^2 - 3y + z} + 2^{y^2 - 3z + x} + 2^{z^2 - 3x + y} = \frac{3}{2} \quad (1).$$

**Lời giải.** *(Của tác giả và của tất cả các bạn).* Vì $2^t > 0$ với mọi $t \in \mathbb{R}$ nên theo BĐT Cauchy, ta có:
$$2^{x^2 - 3y + z} + 2^{y^2 - 3z + x} + 2^{z^2 - 3x + y} \ge 3\sqrt[3]{2^{x^2 - 3y + z} \cdot 2^{y^2 - 3z + x} \cdot 2^{z^2 - 3x + y}}$$
hay $2^{x^2 - 3y + z} + 2^{y^2 - 3z + x} + 2^{z^2 - 3x + y} \ge 3\sqrt[3]{2^{(x^2 + y^2 + z^2) - 2(x + y + z)}} \quad (2)$.

Mà $(x^2 + y^2 + z^2) - 2(x + y + z) = (x - 1)^2 + (y - 1)^2 + (z - 1)^2 - 3 \ge -3$, do đó:
$$2^{(x^2 + y^2 + z^2) - 2(x + y + z)} \ge 2^{-3} = \frac{1}{8} \quad (3).$$
Từ (2) và (3) suy ra với mọi $(x, y, z)$ ta có:
$$2^{x^2 - 3y + z} + 2^{y^2 - 3z + x} + 2^{z^2 - 3x + y} \ge \frac{3}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

Vậy có duy nhất một bộ ba số $(x, y, z)$ thỏa mãn phương trình (1) là $(1, 1, 1)$.

*Nhận xét.* Bài dễ nên tất cả các bạn giải đúng (tuyên dương 9 bạn ở Bà Rịa – Vũng Tàu, Bình Định, Đồng Tháp, Hà Nội, Thừa Thiên Huế, Sóc Trăng).  
**TẠ DUY PHƯỢNG**

---

### Bài T10/518

*Các số nguyên từ 51 đến 150 được xếp thành một bảng ô vuông kích thước $10 \times 10$. Tồn tại hay không cách xếp để với mọi cặp $(a; b)$ đứng kề nhau trong một hàng hoặc một cột thì có ít nhất một trong hai phương trình*
$$x^2 - ax + b = 0 \quad \text{và} \quad x^2 - bx + a = 0$$
*có nghiệm nguyên?*

**Lời giải.** *(Của bạn Nguyễn Thị Mỹ Lệ, 11T2, THPT chuyên Quốc học Huế, Thừa Thiên Huế và bạn Nguyễn Thiên Lý, 11T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp).*

Đặt $S = \{51, 52, \dots, 150\}$. Giả sử $a, b \in S$ với $b$ là số nguyên tố.

i) Nếu phương trình $x^2 - ax + b = 0$ có nghiệm $x_1, x_2$ nguyên thì do $x_1 + x_2 = a \in \mathbb{N}^*$, $x_1 x_2 = b$ nên $\{x_1, x_2\} = \{1, b\}$. Vậy $a = x_1 + x_2 = b + 1$.

ii) Nếu phương trình $x^2 - bx + a = 0$ có nghiệm $x_1, x_2$ nguyên thì do $x_1 + x_2 = b \in \mathbb{N}^*$ nên
$$\{x_1; x_2\} \in \left\{\{1; b - 1\}, \{2; b - 2\}, \dots, \left\{\left[\frac{b}{2}\right]; b - \left[\frac{b}{2}\right]\right\}\right\}.$$
Suy ra $a = x_1 x_2 \in \left\{b - 1, 2(b - 2), \dots, \left[\dfrac{b}{2}\right]\left(b - \left[\dfrac{b}{2}\right]\right)\right\}$.

Lại có: $b - 1 \le 2(b - 2) \le \dots \le \left[\dfrac{b}{2}\right]\left(b - \left[\dfrac{b}{2}\right]\right)$.

Nếu $b > 77$ thì $2(b - 2) > 150$. Do đó $a = b - 1$. Như vậy nếu tồn tại cách xếp thỏa mãn điều kiện đề bài thì mỗi số nguyên tố $b > 77$ chỉ có tối đa hai số đứng kề với nó là $b + 1$ và $b - 1$. Vậy chỉ có thể xếp số nguyên tố $b$ với $b > 77$ vào một trong bốn góc của lưới vuông. Nhưng $S$ có 14 số nguyên tố $b > 77$ nên không thể xếp hết chúng vào lưới vuông. Từ đó không tồn tại cách xếp thỏa mãn điều kiện đề bài.

*Nhận xét.* Tòa soạn chỉ nhận được hai lời giải trên của bạn Mỹ Lệ và Thiên Lý.  
**ĐẶNG HÙNG THẮNG**

---

### Bài T11/518

*Cho dãy số $(a_n) \ (n \in \mathbb{N}^*)$ được xác định bởi:*
$$a_1 = 1, \quad a_2 = 2 \quad \text{và} \quad a_{n+2} = 2a_{n+1} - pa_n, \quad n \in \mathbb{N}^*,$$
*trong đó $p$ là số nguyên tố. Tìm tất cả các giá trị của $p$ sao cho tồn tại số nguyên dương $m$ thỏa mãn $a_m = -3$.*

**Lời giải.** *(Theo đa số các bạn).* Từ giả thiết suy ra mọi số hạng $a_n$ của dãy là các số nguyên. Để ý rằng khi $p = 2$ thì mọi $a_n$ với $n = 2, 3, \dots$ đều chia hết cho $2$ nên $a_n \ne -3, \ \forall n \in \mathbb{N}^*$.

Giả sử $p$ là số nguyên tố sao cho tồn tại số nguyên dương $m$ để $a_m = -3$ thì $p \ne 2$ và $m \ge 3$.

Từ hệ thức $a_{n+2} = 2a_{n+1} - pa_n, \ \forall n \in \mathbb{N}^* \ (1)$ suy ra: $a_{n+2} \equiv 2a_{n+1} \pmod{p}, \ \forall n \in \mathbb{N}^*$.

Vậy nên $a_{n+2} \equiv 2^n a_2 \pmod{p} = 2^{n+1} \pmod{p}, \ \forall n \in \mathbb{N}^*$.

Ta có: $(1) \Leftrightarrow a_{n+2} = 2a_{n+1} - a_n - (p - 1)a_n, \ \forall n \in \mathbb{N}^*$ nên $a_{n+2} \equiv 2a_{n+1} - a_n \pmod{p - 1}, \ \forall n \in \mathbb{N}^*$ hay $a_{n+2} - a_{n+1} \equiv a_{n+1} - a_n \pmod{p - 1}, \ \forall n \in \mathbb{N}^*$.

Suy ra: $a_{n+2} - a_{n+1} \equiv a_{n+1} - a_n \equiv \dots \equiv a_2 - a_1 = 1 \pmod{p - 1}, \ \forall n \in \mathbb{N}^*$. Suy ra
$$a_{n+2} - a_1 \equiv n + 1 \pmod{p - 1}, \ \forall n \in \mathbb{N}^* \quad \text{hay} \quad a_n \equiv n \pmod{p - 1}, \ \forall n \ge 3.$$
Do đó: $a_m = -3 \Leftrightarrow -3 \equiv m \pmod{p - 1}$ hay $m + 3$ chia hết cho $p - 1$. Theo định lý nhỏ Fermat thì $2^{p-1} \equiv 1 \pmod{p}$ nên từ kết luận $m + 3$ chia hết cho $p - 1$, suy ra
$$2^{m+3} \equiv 1 \pmod{p}.$$
Mặt khác thì $2^{m+3} = 16 \cdot 2^{m-1} \equiv 16 a_m = -48 \pmod{p}$. Suy ra $49$ chia hết cho $p$, tức $p = 7$.

Ngược lại, với $p = 7$ thì $a_3 = -3$. Vậy $p = 7$ là số nguyên tố duy nhất để tồn tại số nguyên dương $m$ để $a_m = -3$.

*Nhận xét.* Đây là dạng toán quen về dãy số nguyên trong số học, thuộc loại khó nên có ít lời giải gửi tới Tòa soạn (có 4 bạn ở Bình Định, Đồng Tháp, Lâm Đồng, Quảng Nam có lời giải đúng).  
**NGUYỄN VĂN MẬU**

---

### Bài T12/518

*Gọi $I, J$ lần lượt là tâm đường tròn nội tiếp, bàng tiếp góc $A$ của tam giác $ABC$ không cân. $D$ là giao điểm thứ hai của đường tròn đường kính $AI$ và đường tròn ngoại tiếp tam giác $ABC$. $E$ là giao điểm của $AI$ và $BC$. $P$ là điểm chính giữa cung tròn $\widehat{BAC}$. Chứng minh $PJ$ và $DE$ cắt nhau trên đường tròn ngoại tiếp tam giác $ABC$.*

**Lời giải.** *(Theo bạn Nguyễn Huy Hoàng, 11T, THPT chuyên Lê Quý Đôn, Bình Định).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-t12-518.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/518">
</figure>

Gọi $Q$ là giao điểm thứ hai của $DE$ và đường tròn ngoại tiếp tam giác $ABC$. Dễ thấy $B, C, I, J$ cùng thuộc một đường tròn. Do đó
$$\overline{EI} \cdot \overline{EJ} = \overline{EB} \cdot \overline{EC} = \overline{ED} \cdot \overline{EQ}.$$
Điều đó có nghĩa là $D, I, Q, J$ cùng thuộc một đường tròn (1).

Vì $P$ là điểm chính giữa cung tròn $\widehat{BAC}$ nên $AP$ là phân giác ngoài của góc $\widehat{BAC}$. Từ đó, chú ý rằng $AI$ là phân giác trong của góc $\widehat{BAC}$, suy ra $AP \perp AI$.

Vậy $AP$ tiếp xúc với đường tròn đường kính $AI$, để cho đơn giản ta kí hiệu $AP$ bởi $AA$ (2). Từ (1) và (2) suy ra:
$$(QJ, QP) \equiv (QJ, QD) + (QD, QP) \equiv (IJ, ID) + (AD, AP) \equiv (IJ, ID) + (AD, AA) \equiv (IJ, ID) + (ID, IA) \equiv (IJ, IA) \equiv 0 \pmod{\pi}.$$
Do đó $Q, J, P$ thẳng hàng. Vậy $PJ$ và $DE$ cắt nhau tại một điểm thuộc đường tròn ngoại tiếp tam giác $ABC$.

*Nhận xét.*  
1) Bài toán này không khó, khá nhiều bạn tham gia giải, nhưng đa số các lời giải gửi tới tòa soạn đều trình bày quá phức tạp.  
2) Trong lời giải trên, không có vấn đề LỜI GIẢI PHỤ THUỘC HÌNH VẼ nhưng bạn Hoàng vẫn sử dụng góc định hướng với mục đích LỜI GIẢI ĐẸP.  
3) Bạn Hoàng còn nhận xét đúng rằng: Nếu thay giả thiết $I, J$ theo thứ tự là tâm đường tròn nội tiếp và tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$ bởi giả thiết $I, J$ là các giao điểm của một đường tròn bất kì đi qua $B, C$ và phân giác trong của góc $\widehat{BAC}$ thì $PJ$ và $DE$ vẫn cắt nhau tại một điểm thuộc đường tròn ngoại tiếp tam giác $ABC$.  
4) Tuyên dương 5 bạn ở Bắc Ninh, Hà Nội, Quảng Bình, TP. Hồ Chí Minh có lời giải tương đối tốt.  
**NGUYỄN MINH HÀ**

---

### Bài L1/518

*Trên bề mặt chất lỏng có hai nguồn sóng kết hợp $A, B$ cách nhau $12\text{ cm}$ dao động ngược pha. Biết sóng do mỗi nguồn phát ra có tần số $f = 10\text{ Hz}$, tốc độ truyền sóng là $40\text{ cm/s}$. Gọi $M$ là một điểm nằm trên đường vuông góc với $AB$ tại $A$, gần $A$ nhất dao động với biên độ cực tiểu. Xác định độ dài đoạn $AM$.*

**Lời giải.** Vì hai nguồn dao động ngược pha nhau nên tại $M$ có cực tiểu giao thoa khi:
$$MB - MA = k\lambda; \qquad \lambda = v/f = 4\text{ cm}, \quad AB = 3\lambda$$
chứng tỏ cực tiểu gần $A$ nhất ứng với $k = 2$.

Theo bài ra tam giác $ABM$ vuông nên: $MB = \sqrt{AM^2 + AB^2}$.

Do đó ta có: $\sqrt{AM^2 + AB^2} - AM = 2\lambda = 8\text{ cm}$. Suy ra $AM = 5\text{ cm}$.

*Nhận xét.* Có 5 bạn ở Đồng Tháp, Bạc Liêu, Thừa Thiên Huế, Hưng Yên có lời giải đúng.  
**NGUYỄN XUÂN QUANG**

---

### Bài L2/518

*Trên đoạn mạch điện xoay chiều có bốn điểm theo đúng thứ tự $A, M, N$ và $B$. Giữa hai điểm $A$ và $M$ chỉ có điện trở thuần, giữa hai điểm $M$ và $N$ chỉ có cuộn dây, giữa hai điểm $N$ và $B$ chỉ có tụ điện. Đặt vào hai đầu đoạn mạch một điện áp xoay chiều $175\text{ V} - 50\text{ Hz}$ thì điện áp hiệu dụng trên đoạn $AM$ là $25\text{ V}$, trên đoạn $MN$ là $25\text{ V}$ và trên đoạn $NB$ là $175\text{ V}$. Xác định hệ số công suất của toàn mạch.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-07-l2-518.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/518">
</figure>

Nếu cuộn dây là cuộn cảm thuần thì: $U_{AB}^2 = U_{AM}^2 + (U_{MN} - U_{NB})^2$. Theo đề bài, hệ thức này không được thỏa mãn, chứng tỏ cuộn dây $MN$ có điện trở thuần $r$ hoạt động. Vì $U_{AM} = U_{MN}$, nên $Z_{AM} = Z_{MN}$ hay
$$Z_L^2 + r^2 = R^2 \quad (1).$$
Vì $U_{AB} = U_{NB} = 7U_{AM}$ nên $Z = Z_{NB} = 7Z_{AM}$ hay $Z_C^2 = Z^2 \Leftrightarrow (R + r)^2 + (Z_L - Z_C)^2 = 49R^2 \quad (2)$.

Từ (1) và (2), ta có: $r = \dfrac{24}{25}R; \ Z_L = \dfrac{7}{25}R$.

Từ đó:
$$\cos\varphi = \frac{R + r}{Z} = \frac{R + \dfrac{24}{25}R}{7R} = \frac{7}{25}.$$

*Nhận xét.* Chúc mừng bạn Võ Hoàng Khôi Nguyên, 11T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp đã có lời giải đúng cho đề ra kì này.  
**ĐINH THỊ THÁI QUỲNH**
