---
layout: thtt_article
title: "Hướng dẫn giải Đề thi chọn học sinh giỏi lớp 9 tỉnh Nam Định, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-tinh-nam-dinh-2022-2023"
section: "Dành cho Trung học cơ sở"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định) giới thiệu"
issue: 553
month: 7
year: 2023
magazine_pages: "4–8"
lang: vi
permalink: /thtt/553/02-huong-dan-giai-de-thi-hsg-lop-9-tinh-nam-dinh-2022-2023/
---

### Câu 1
1) *Cho $a, b, c$ là các số thực dương thoả mãn $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{abc}$. Chứng minh*
$$\frac{bc+1}{a^2+1} + \frac{ac+1}{b^2+1} + \frac{ba+1}{c^2+1} = 3.$$

2) *Cho đa thức*
$$P(x) = (x+1)(x+2)(x+3)\ldots(x+2022).$$
*Khi khai triển đa thức $P(x)$ ta được*
$$P(x) = a_0 + a_1x + a_2x^2 + \ldots + a_{2021}x^{2021} + a_{2022}x^{2022}.$$
*Tính giá trị của biểu thức*
$$S = \frac{a_1 + a_3 + a_5 + \ldots + a_{2021}}{a_0 + a_2 + a_4 + \ldots + a_{2022}} - \frac{a_0}{2(a_1 + a_3 + a_5 + \ldots + a_{2021})}.$$

**Lời giải.**

1) Ta có: $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{abc} \iff ab + bc + ac = 1$.

Khi đó:
$$\frac{bc+1}{a^2+1} = \frac{bc + ab + bc + ac}{a^2 + ab + bc + ac} = \frac{b(a+c) + c(a+b)}{(a+c)(a+b)} = \frac{b}{a+b} + \frac{c}{a+c}.$$

Chứng minh tương tự:
$$\frac{ac+1}{b^2+1} = \frac{a}{a+b} + \frac{c}{b+c} \quad \text{và} \quad \frac{ab+1}{c^2+1} = \frac{a}{a+c} + \frac{b}{b+c}.$$

Do đó:
$$\begin{aligned}
\frac{bc+1}{a^2+1} + \frac{ac+1}{b^2+1} + \frac{ba+1}{c^2+1} &= \frac{b}{a+b} + \frac{c}{a+c} + \frac{a}{a+b} + \frac{c}{b+c} + \frac{a}{a+c} + \frac{b}{b+c} \\
&= \left(\frac{b}{a+b} + \frac{a}{a+b}\right) + \left(\frac{c}{a+c} + \frac{a}{a+c}\right) + \left(\frac{b}{b+c} + \frac{c}{b+c}\right) \\
&= 1 + 1 + 1 = 3.
\end{aligned}$$

Vậy $\frac{bc+1}{a^2+1} + \frac{ac+1}{b^2+1} + \frac{ba+1}{c^2+1} = 3$ khi $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{abc}$ và $a, b, c > 0$.

2) Ta có:
$$\begin{aligned}
P(x) &= a_0 + a_1x + a_2x^2 + \ldots + a_{2022}x^{2022} \\
&= (x+1)(x+2)(x+3)\ldots(x+2022) \\
\Rightarrow P(1) &= a_0 + a_1\cdot 1 + a_2\cdot 1^2 + \ldots + a_{2022}\cdot 1^{2022} \\
&= (1+1)(1+2)(1+3)\ldots(1+2022) \\
\Rightarrow P(1) &= a_0 + a_1 + a_2 + \ldots + a_{2022} = 2023!
\end{aligned}$$

Lại có:
$$\begin{aligned}
P(-1) &= a_0 + a_1\cdot(-1) + a_2\cdot(-1)^2 + \ldots + a_{2022}\cdot(-1)^{2022} \\
&= (-1+1)(-1+2)\ldots(-1+2022) \\
\Rightarrow P(-1) &= a_0 - a_1 + a_2 - \ldots + a_{2022} = 0 \\
\Rightarrow a_0 + a_2 + \ldots + a_{2022} &= a_1 + a_3 + a_5 + \ldots + a_{2021}.
\end{aligned}$$

Mà $a_0 + a_1 + a_2 + \ldots + a_{2022} = 2023!$ nên:
$$a_0 + a_2 + \ldots + a_{2022} = a_1 + a_3 + \ldots + a_{2021} = \frac{2023!}{2}.$$

Ta có:
$$P(0) = a_0 + a_1\cdot 0 + a_2\cdot 0^2 + \ldots + a_{2022}\cdot 0^{2022} = (0+1)(0+2)\ldots(0+2022) \Rightarrow P(0) = a_0 = 2022!$$

Do đó:
$$S = \frac{a_1 + a_3 + a_5 + \ldots + a_{2021}}{a_0 + a_2 + a_4 + \ldots + a_{2022}} - \frac{a_0}{2(a_1 + a_3 + a_5 + \ldots + a_{2021})} = 1 - \frac{2022!}{2\cdot \dfrac{2023!}{2}} = 1 - \frac{2022!}{2023!} = 1 - \frac{1}{2023} = \frac{2022}{2023}.$$

### Câu 2
1) *Giải phương trình*
$$(x+1)\left(3x + \sqrt{x+1} - 3\right) = 4\sqrt{x^3} - 2.$$

2) *Giải hệ phương trình*
$$\begin{cases} x(y+1) + y = 3 \\ \sqrt{5 - 2(x+y)} + \sqrt{2 - x^2y^2} = 2. \end{cases}$$

**Lời giải.**

1) Điều kiện xác định: $\begin{cases} x+1 \ge 0 \\ x^3 \ge 0 \end{cases} \iff x \ge 0$.

Khi đó phương trình đã cho tương đương với:
$$\begin{aligned}
&3x^2 + 3x - 3x - 3 + (x+1)\sqrt{x+1} = 4x\sqrt{x} - 2 \\
\iff{} &3x^2 - 4x\sqrt{x} + x + (x+1)\sqrt{x+1} - (x+1) = 0 \\
\iff{} &x\left(3x - 4\sqrt{x} + 1\right) + (x+1)\left(\sqrt{x+1} - 1\right) = 0 \\
\iff{} &x\left(3x - 4\sqrt{x} + 1\right) + \frac{(x+1)x}{\sqrt{x+1} + 1} = 0 \\
\iff{} &x\left(3x - 4\sqrt{x} + 1 + \frac{x+1}{\sqrt{x+1} + 1}\right) = 0 \\
\iff{} &\left[\begin{array}{l} x = 0 \\ 3x - 4\sqrt{x} + 1 + \dfrac{x+1}{\sqrt{x+1} + 1} = 0. \end{array}\right.
\end{aligned}$$

Ta thấy:
$$\begin{aligned}
3x - 4\sqrt{x} + 1 + \frac{x+1}{\sqrt{x+1}+1} &= 3x - 4\sqrt{x} + \frac{x + 2 + \sqrt{x+1}}{\sqrt{x+1}+1} \\
&= 3\left(\sqrt{x} - \frac{2}{3}\right)^2 + \frac{x + 2 + \sqrt{x+1}}{\sqrt{x+1}+1} - \frac{4}{3} \\
&= 3\left(\sqrt{x} - \frac{2}{3}\right)^2 + \frac{6x + 4 - 2\sqrt{x+1}}{6\left(\sqrt{x+1}+1\right)} \\
&= 3\left(\sqrt{x} - \frac{2}{3}\right)^2 + \frac{\left(\sqrt{x+1} - 1\right)^2 + 5x + 2}{6\left(\sqrt{x+1}+1\right)} > 0.
\end{aligned}$$

Ta thấy $x = 0$ thỏa mãn điều kiện. Vậy tất cả các nghiệm của phương trình đã cho là $x = 0$.

2) Điều kiện: $\begin{cases} 5 - 2(x+y) \ge 0 \\ 2 - x^2y^2 \ge 0 \end{cases} \iff \begin{cases} x+y \le \dfrac{5}{2} \\ x^2y^2 \le 2. \end{cases}$

Kết hợp với phương trình đầu trong hệ ta được điều kiện $\frac{1}{2} \le xy \le \sqrt{2}$.

Từ phương trình $x(y+1) + y = 3 \iff xy + x + y = 3 \iff x + y = 3 - xy$ thế vào phương trình $\sqrt{5 - 2(x+y)} + \sqrt{2 - x^2y^2} = 2$ ta được:
$$\begin{aligned}
&\sqrt{5 - 2(3 - xy)} + \sqrt{2 - x^2y^2} = 2 \\
\iff{} &\sqrt{5 - 6 + 2xy} + \sqrt{2 - x^2y^2} = 2 \\
\iff{} &\sqrt{2xy - 1} + \sqrt{2 - x^2y^2} = 2 \\
\iff{} &4 - 2\sqrt{2xy - 1} - 2\sqrt{2 - x^2y^2} = 0 \\
\iff{} &\left(2xy - 1 - 2\sqrt{2xy - 1} + 1\right) + \left(2 - x^2y^2 - 2\sqrt{2 - x^2y^2} + 1\right) + (x^2y^2 - 2xy + 1) = 0 \\
\iff{} &\left(\sqrt{2xy - 1} - 1\right)^2 + \left(\sqrt{2 - x^2y^2} - 1\right)^2 + (xy - 1)^2 = 0.
\end{aligned}$$

Với $\frac{1}{2} \le xy \le \sqrt{2}$ thì $\left(\sqrt{2xy - 1} - 1\right)^2 \ge 0$, $\left(\sqrt{2 - x^2y^2} - 1\right)^2 \ge 0$, $(xy - 1)^2 \ge 0$. Do đó:
$$\left(\sqrt{2xy - 1} - 1\right)^2 + \left(\sqrt{2 - x^2y^2} - 1\right)^2 + (xy - 1)^2 = 0 \iff \begin{cases} \sqrt{2xy - 1} = 1 \\ \sqrt{2 - x^2y^2} = 1 \\ xy = 1 \end{cases} \iff xy = 1.$$

Với $xy = 1$ kết hợp với $x + y = 3 - xy$ ta được:
$$\begin{cases} x + y = 2 \\ xy = 1 \end{cases} \iff \begin{cases} x = 2 - y \\ (2-y)y = 1 \end{cases} \iff \begin{cases} x = 2 - y \\ (y - 1)^2 = 0 \end{cases} \iff x = y = 1.$$

Ta thấy $x = y = 1$ thỏa mãn điều kiện. Vậy hệ phương trình có nghiệm duy nhất là $(x; y) = (1; 1)$.

### Câu 3
1) *Tìm tất cả các số nguyên tố $p, q$ sao cho $p^4 - q^2(p^2 + q^2 + 1) = (q^2 + 1)^2$.*

2) *Cho $m, n, p, q$ là các số nguyên thỏa mãn $(m + n + p + q) \;\vdots\; 30$. Chứng minh rằng $(m^5 + n^5 + p^5 + q^5) \;\vdots\; 30$.*

**Lời giải.**

1) Ta có:
$$\begin{aligned}
p^4 - q^2(p^2 + q^2 + 1) = (q^2 + 1)^2 &\iff p^4 - (q^2 + 1)^2 - q^2(p^2 + q^2 + 1) = 0 \\
&\iff (p^2 + q^2 + 1)(p^2 - q^2 - 1) - q^2(p^2 + q^2 + 1) = 0 \\
&\iff (p^2 + q^2 + 1)(p^2 - 2q^2 - 1) = 0 \\
&\iff p^2 - 2q^2 - 1 = 0 \quad (\text{do } p, q \text{ là các số nguyên tố}) \\
&\iff p^2 - 1 = 2q^2 \iff (p-1)(p+1) = 2q^2.
\end{aligned}$$

Nếu $p = 2 \Rightarrow (2-1)(2+1) = 2q^2 \iff q^2 = \frac{3}{2}$ (loại do $q$ là số nguyên tố).

Nếu $p \ge 3$ mà $p$ nguyên tố thì $p - 1$ và $p + 1$ là các số chẵn, do đó $(p-1)(p+1) \;\vdots\; 4 \Rightarrow 2q^2 \;\vdots\; 4 \Rightarrow q^2 \;\vdots\; 2$, mà $q$ nguyên tố $\Rightarrow q = 2$.

Thay $q = 2$ vào $p^2 - 1 = 2q^2 \Rightarrow p^2 = 9 \Rightarrow p = 3$ thỏa mãn.

Vậy tất cả các số nguyên tố $p, q$ là $\begin{cases} p = 3 \\ q = 2. \end{cases}$

2) Ta có:
$$\begin{aligned}
m^5 - m &= m(m^4 - 1) = m(m-1)(m+1)(m^2+1) \\
&= m(m-1)(m+1)(m^2 - 4 + 5) \\
&= m(m-1)(m+1)(m-2)(m+2) + 5m(m-1)(m+1).
\end{aligned}$$

Ta có $m(m-1)(m+1)(m-2)(m+2)$ là tích của 5 số nguyên liên tiếp nên chia hết cho $2, 3$ và $5$.

$5m(m-1)(m+1)$ là tích của $5$ và $3$ số nguyên liên tiếp nên chia hết cho $2, 3$ và $5$.

Vì $(2, 3) = 1$ và $(5, 6) = 1$ nên $m(m-1)(m+1)(m-2)(m+2) \;\vdots\; 30$ và $5m(m-1)(m+1) \;\vdots\; 30$.

Do đó: $m(m-1)(m+1)(m-2)(m+2) + 5m(m-1)(m+1) \;\vdots\; 30 \Rightarrow (m^5 - m) \;\vdots\; 30$.

Chứng minh tương tự ta được: $n^5 - n \;\vdots\; 30$, $p^5 - p \;\vdots\; 30$, $q^5 - q \;\vdots\; 30$.

Do đó $(m^5 + n^5 + p^5 + q^5) - (m + n + p + q) \;\vdots\; 30$, mà $(m + n + p + q) \;\vdots\; 30$, vậy:
$$m^5 + n^5 + p^5 + q^5 \;\vdots\; 30.$$

### Câu 4
*Cho tam giác nhọn $ABC$ với $AB < AC$ nội tiếp đường tròn $(O)$. Gọi $BH$ và $CQ$ là hai đường cao của tam giác $ABC$. Tiếp tuyến tại $B$ và tại $C$ của đường tròn $(O)$ cắt nhau tại $M$. Đoạn thẳng $OM$ cắt $BC$ và cắt đường tròn $(O)$ lần lượt tại $N$ và $D$. Tia $AD$ cắt $BC$ tại $F$; $AM$ cắt $BC$ tại $E$ và cắt đường tròn $(O)$ tại điểm thứ hai là $K$ ($K$ khác $A$).*

*1) Chứng minh rằng: $AB \cdot KC = AC \cdot KB$ và $\widehat{ABM} = \widehat{AHN}$.*

*2) Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $AFN$. Chứng minh $\widehat{IOM} + \widehat{ADN} = 180^\circ$.*

*3) Qua $E$ kẻ đường thẳng vuông góc với $BC$ cắt $QH$ tại $G$. Chứng minh ba điểm $A, G, N$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-02-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4 — Đề thi chọn HSG lớp 9 tỉnh Nam Định">
  <figcaption>Hình vẽ Câu 4</figcaption>
</figure>

1) Trong đường tròn $(O)$ có $\widehat{MBK} = \widehat{BAK}$ (góc nội tiếp và góc tạo bởi tia tiếp tuyến và dây cung chắn $\overset{\frown}{BK}$).

Xét $\triangle MBK$ và $\triangle MAB$ có $\widehat{MBK} = \widehat{BAK}$ và chung $\widehat{BMK}$ $\Rightarrow \triangle MBK \sim \triangle MAB \Rightarrow \frac{BK}{AB} = \frac{MB}{MA} \quad (1)$.

Tương tự ta chứng minh được $\triangle MCK \sim \triangle MAC \Rightarrow \frac{CK}{AC} = \frac{MC}{MA} \quad (2)$.

Do $MB, MC$ là tiếp tuyến của đường tròn $(O)$ nên $MB = MC \quad (3)$.

Từ $(1), (2)$ và $(3)$ suy ra: $\frac{BK}{AB} = \frac{CK}{AC} \Rightarrow AB \cdot CK = AC \cdot BK$.

Trong $(O)$ có: $\widehat{ACB} = \widehat{ABx}$ (góc nội tiếp và góc tạo bởi tia tiếp tuyến và dây cung chắn $\overset{\frown}{AB}$);

$MB = MC; OB = OC \Rightarrow OM$ là đường trung trực của $BC \Rightarrow N$ là trung điểm của $BC$.

Do $BH$ là đường cao của $\triangle ABC$ nên $\triangle BHC$ vuông tại $H$, mà $N$ là trung điểm của $BC$ nên $NB = NC = NH$ nên $\triangle NHC$ cân tại $N \Rightarrow \widehat{NHC} = \widehat{ACB}$. Do đó $\widehat{NHC} = \widehat{ABx}$.

Ta có: $\widehat{NHC} + \widehat{AHN} = 180^\circ$; $\widehat{ABx} + \widehat{ABM} = 180^\circ$; $\widehat{NHC} = \widehat{ABx} \Rightarrow \widehat{AHN} = \widehat{ABM}$.

2) Kẻ tia $MO$ cắt đường tròn $(O)$ tại điểm thứ hai là $S$ khác điểm $D \Rightarrow SN \perp BC \Rightarrow \widehat{FNS} = 90^\circ \Rightarrow N$ thuộc đường tròn đường kính $FS$.

Trong $(O)$ có: $\widehat{DAS} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) hay $\widehat{FAS} = 90^\circ \Rightarrow A$ thuộc đường tròn đường kính $FS$.

Do đó 4 điểm $A, F, N, S$ cùng thuộc đường tròn đường kính $FS$. Suy ra tâm $I$ của đường tròn ngoại tiếp $\triangle AFN$ là trung điểm của $FS$.

Trong $\triangle DFS$ có $I$ là trung điểm của $FS$; $O$ là trung điểm của $DS \Rightarrow OI$ là đường trung bình $\Rightarrow OI \parallel DF \Rightarrow OI \parallel AD \Rightarrow \widehat{IOM} + \widehat{ADN} = 180^\circ$.

3) Gọi $G'$ là giao điểm của $AN$ và $QH$.

Chứng minh được $\triangle ABH \sim \triangle BMN \Rightarrow \frac{AH}{BN} = \frac{AB}{BM}$, mà $NB = NH \Rightarrow \frac{AH}{NH} = \frac{AB}{BM}$, mà $\widehat{AHN} = \widehat{ABM}$ suy ra $\triangle AHN \sim \triangle ABM$. Do đó $\widehat{NAH} = \widehat{MAB}$ hay $\widehat{G'AH} = \widehat{EAB} \quad (4)$.

Chứng minh được $\triangle AQC \sim \triangle AHB \Rightarrow \frac{AQ}{AH} = \frac{AC}{AB}$, suy ra $\triangle AQH \sim \triangle ACB$. Do đó $\widehat{AHQ} = \widehat{ABC}$ hay $\widehat{AHG'} = \widehat{ABE} \quad (5)$.

Từ $(4)$ và $(5)$ suy ra $\triangle AHG' \sim \triangle ABE \Rightarrow \frac{AG'}{AE} = \frac{AH}{AB}$ mà $\frac{AH}{AB} = \frac{AN}{AM}$ (do $\triangle AHN \sim \triangle ABM$) $\Rightarrow \frac{AG'}{AE} = \frac{AN}{AM}$.

Theo định lí Thales đảo suy ra $EG' \parallel MN$.

Ta có $EG \parallel MN$ (vì cùng vuông góc với $BC$). Do đó $E, G, G'$ thẳng hàng, mà $G, G' \in QH$, suy ra $G, G'$ trùng nhau. Vậy ba điểm $A, G, N$ thẳng hàng.

### Câu 5
1) *Lấy $2018$ điểm phân biệt ở miền trong của một ngũ giác lồi cùng với $5$ đỉnh của ngũ giác đó ta được $2023$ điểm phân biệt sao cho không có ba điểm nào thẳng hàng. Biết diện tích của ngũ giác là $1$ đơn vị. Chứng minh rằng tồn tại một tam giác có $3$ đỉnh lấy từ $2023$ điểm đã cho có diện tích không vượt quá $\frac{1}{4039}$ đơn vị.*

2) *Xét $a, b, c$ là các số thực dương thỏa mãn $a + b + c \ge 3$. Hãy tìm giá trị lớn nhất của biểu thức*
$$Q = \frac{1}{a^2+b+c} + \frac{1}{a+b^2+c} + \frac{1}{a+b+c^2}.$$

**Lời giải.**

1) Nối các điểm trong $2023$ điểm đã cho tạo thành các tam giác đôi một chỉ chung nhiều nhất một cạnh, phủ vừa kín ngũ giác. Giả sử có $n$ tam giác được tạo thành. Khi đó tổng tất cả các góc của $n$ tam giác này là $n \cdot 180^\circ$.

Tổng trên có thể tính thông qua những tổng sau:
- Tổng các góc xung quanh một điểm trong ngũ giác là $360^\circ$ mà có $2018$ điểm trong ngũ giác nên tổng số đo các góc xung quanh $2018$ điểm đó là $2018 \cdot 360^\circ$.
- Tổng các góc trong của ngũ giác là $3 \cdot 180^\circ$.

Do đó ta có:
$$n \cdot 180^\circ = 3 \cdot 180^\circ + 2018 \cdot 360^\circ \Rightarrow n = 4039.$$

Như vậy ta có $4039$ tam giác đôi một chỉ chung nhiều nhất một cạnh tạo thành từ $2023$ điểm phân biệt như đề bài phủ kín hình ngũ giác. Vì diện tích của ngũ giác là $1$ đơn vị nên luôn tồn tại một tam giác có diện tích không vượt quá $\frac{1}{4039}$ đơn vị.

2) Ta có: $x(y-1)^2 \ge 0$ với $x, y > 0$
$$\begin{aligned}
&\Rightarrow xy^2 - 2xy + x \ge 0 \Rightarrow xy^2 + x \ge 2xy \\
&\Rightarrow x^2 + y^2 + xy^2 + x \ge (x+y)^2 \\
&\Rightarrow y^2(x+1) + x(x+1) \ge (x+y)^2 \\
&\Rightarrow (y^2 + x)(x + 1) \ge (x+y)^2 \\
&\Rightarrow \frac{1}{y^2 + x} \le \frac{x+1}{(x+y)^2}.
\end{aligned}$$
Đẳng thức xảy ra khi $y = 1$.

Vậy $\frac{1}{y^2 + x} \le \frac{x+1}{(x+y)^2} \quad (*)$ với $x, y > 0$.

Áp dụng BĐT $(*)$ ta có:
$$\frac{1}{a^2+b+c} \le \frac{b+c+1}{(a+b+c)^2}; \qquad \frac{1}{a+b^2+c} \le \frac{a+c+1}{(a+b+c)^2}; \qquad \frac{1}{a+b+c^2} \le \frac{b+a+1}{(a+b+c)^2}.$$

Cộng theo vế ba bất đẳng thức trên ta được:
$$Q = \frac{1}{a^2+b+c} + \frac{1}{a+b^2+c} + \frac{1}{a+b+c^2} \le \frac{2(a+b+c) + 3}{(a+b+c)^2}.$$

Ta chứng minh: $\frac{2(a+b+c) + 3}{(a+b+c)^2} \le 1$.

Thật vậy:
$$\begin{aligned}
\frac{2(a+b+c) + 3}{(a+b+c)^2} \le 1 &\iff (a+b+c)^2 - 2(a+b+c) - 3 \ge 0 \\
&\iff (a+b+c+1)(a+b+c-3) \ge 0,
\end{aligned}$$
luôn đúng do $a + b + c \ge 3$. Suy ra:
$$Q = \frac{1}{a^2+b+c} + \frac{1}{a+b^2+c} + \frac{1}{a+b+c^2} \le \frac{2(a+b+c)+3}{(a+b+c)^2} \le 1.$$

Vậy $\max Q = 1$ khi $\begin{cases} a+b+c-3 = 0 \\ a = 1 \\ b = 1 \\ c = 1 \end{cases} \iff a = b = c = 1$.
