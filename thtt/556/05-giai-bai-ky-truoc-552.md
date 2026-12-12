---
layout: thtt_article
title: "Giải bài kỳ trước (Số 552)"
slug: "giai-bai-ky-truoc-552"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 556
month: 10
year: 2023
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/556/giai-bai-ky-truoc-552/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng chuyên mục Giải bài kỳ trước">
</figure>

## Các lớp THCS

### Bài T1/552

*Tìm các số nguyên tố $p$ sao cho $5^p + 4p^4$ là số chính phương.*

**Lời giải.** Giả sử $5^p + 4p^4 = a^2$ thì có

$$5^p = a^2 - 4p^4 \Leftrightarrow 5^p = (a + 2p^2)(a - 2p^2).$$

Xét hai trường hợp:

1) Với $a - 2p^2 > 1$ thì $a + 2p^2$ và $a - 2p^2$ đều là lũy thừa của $5$, tức là $a + 2p^2 = 5^m$ và $a - 2p^2 = 5^n$ với $m > n \ge 1$. Trừ theo từng vế hai đẳng thức trên được:

$$4p^2 = 5^m - 5^n \Leftrightarrow 4p^2 = 5^n(5^{m-n} - 1).$$

Do $4$ và $5$ nguyên tố cùng nhau nên $5$ là ước số của $p^2$, do đó $5$ là ước số của $p$, mà $p$ là số nguyên tố nên $p = 5$. Lúc đó:

$$5^p + 4p^4 = 5^5 + 4 \cdot 5^4 = 5^4(5 + 4) = 5^4 \cdot 3^2 = 75^2$$

là số chính phương.

2) Với $a - 2p^2 = 1$ thì $a + 2p^2 = 5^p$. Trừ theo từng vế hai đẳng thức trên được:

$$4p^2 = 5^p - 1 \Leftrightarrow 5^p - 4p^2 = 1.$$

Xét $4^p - 4p^2 = 4(4^{p-1} - p^2) = 4(2^{p-1} + p)(2^{p-1} - p)$.

Ta sẽ chứng tỏ rằng $2^{p-1} \ge p$ với bất kì số nguyên dương $p > 1$. Với $p = 2$ thì $2^{2-1} = 2$, khẳng định đúng. Với $p \ge 3$ thì

$$2^{p-1} - 1 = (2 - 1)(2^{p-2} + 2^{p-3} + \dots + 2 + 1) > p - 1$$

(vì tổng $2^{p-2} + 2^{p-3} + \dots + 2 + 1$ có $p - 1$ số hạng mà ngoài số hạng $1$ thì các số hạng còn lại đều lớn hơn $1$, do đó khẳng định đúng). Như vậy:

$$5^p - 4p^2 > 4^p - 4p^2 > 1$$

với bất kì số nguyên dương $p > 1$.

Vậy số nguyên tố thỏa mãn đề toán là $p = 5$.

*Nhận xét.* Có thể chứng minh trường hợp $4p^2 = 5^p - 1$ không xảy ra bằng hai cách khác: (1) Quy nạp theo $p$ chứng minh $4p^2 + 1 < 5^p$ với mọi $p > 1$; hoặc (2) Biến đổi $4p^2 - 4 = 5^p - 5$, theo Định lí Fermat nhỏ $5^p - 5 \ \vdots\ p$ nên $4p^2 - 4 \ \vdots\ p \Rightarrow 4 \ \vdots\ p$, mà $p = 2$ không thỏa mãn.

*NGUYỄN VIỆT HẢI*

### Bài T2/552

*Cho $I$ là một điểm trong hình vuông $MNPQ$, biết rằng $IM = 3\sqrt{2}\text{ cm}$, $IN = 5\text{ cm}$, $IQ = \sqrt{11}\text{ cm}$. Tính số đo góc $\widehat{MNI}$.*

**Lời giải.** *(Của các bạn gửi bài)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-1.svg' | relative_url }}" alt="Hình vuông MNPQ với điểm I bên trong và các khoảng cách a, b, c, d">
</figure>

Gọi $a, b, c$ và $d$ là khoảng cách từ $I$ xuống $4$ cạnh hình vuông $MNPQ$ (xem hình vẽ). Theo định lý Pythagore cho tam giác vuông, ta có:

$$\begin{aligned}
a^2 + b^2 &= (3\sqrt{2})^2 = 18 \quad (1); \\
c^2 + b^2 &= (\sqrt{11})^2 = 11 \quad (2); \\
a^2 + d^2 &= 5^2 = 25 \quad (3).
\end{aligned}$$

Đem $(1)$ trừ $(2)$ và $(3)$ trừ $(1)$, ta có: $a^2 - c^2 = 18 - 11 = 7$ và $d^2 - b^2 = 25 - 18 = 7$.

Lưu ý là $a + c = b + d \quad (*)$ bằng cạnh hình vuông và từ $a^2 - c^2 = d^2 - b^2 = 7$, suy ra:

$$a - c = d - b \quad (**).$$

Đẳng thức $(*)$ và $(**)$ cho ta $a = d, b = c$. Vậy $AIBN$ là hình vuông, do đó $\widehat{MNI} = 45^\circ$.

*Nhận xét.* Có $2$ bạn đọc giải đúng: Nguyễn Trịnh Phương Minh (TP. Hồ Chí Minh) và Dương Ngũ Kim Lân (Cần Thơ).

*VŨ ĐÌNH HÒA*

### Bài T3/552

*Cho đa thức bậc ba $f(x)$ với hệ số của $x^3$ là một số nguyên dương. Biết $f(5) - f(3) = 2022$. Chứng minh rằng $f(7) - f(1)$ là hợp số.*

**Lời giải.** Đặt $f(x) = ax^3 + bx^2 + cx + d$ với $a \in \mathbb{N}^*$, ta có:

$$f(5) - f(3) = (5^3 - 3^3)a + (5^2 - 3^2)b + (5 - 3)c + (d - d) = 98a + 16b + 2c.$$

Do $f(5) - f(3) = 2022$ nên $98a + 16b + 2c = 2022$, suy ra $16b + 2c = 2022 - 98a$. Lại có:

$$\begin{aligned}
f(7) - f(1) &= (7^3 - 1^3)a + (7^2 - 1^2)b + (7 - 1)c + (d - d) \\
&= 342a + 48b + 6c = 342a + 3(16b + 2c) \\
&= 342a + 3(2022 - 98a) = 48a + 6066 = 6(8a + 1011).
\end{aligned}$$

Do $a \in \mathbb{N}^*$ nên $8a + 1011$ là số tự nhiên lớn hơn $1$. Suy ra $f(7) - f(1)$ là số tự nhiên lớn hơn $1$ và chia hết cho $6$, nên có ít nhất $3$ ước số là $2, 3, 6$. Vậy $f(7) - f(1)$ là số hợp số.

*Nhận xét.* Một số bạn chỉ lập luận $f(7) - f(1)$ là số lớn hơn $1$ và chia hết cho $3$ thì chưa chặt chẽ (cần chỉ rõ chia hết cho $6$ hoặc lớn hơn $3$). Tuyên dương các bạn có lời giải chặt chẽ ở Phú Thọ, Nghệ An, TP. Hồ Chí Minh.

*PHẠM THỊ BẠCH NGỌC*

### Bài T4/552

*Trên đường tròn $(O)$ cho hai điểm $B, C$ cố định và điểm $A$ thay đổi. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Trên tiếp tuyến của $(O)$ tại $B$ lấy hai điểm $D, E$ sao cho $BD = BA$, $BE = CA$ và $A, D, E$ nằm cùng một nửa mặt phẳng có bờ là đường thẳng $BC$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $IDE$ luôn thuộc một đường thẳng cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-2.svg' | relative_url }}" alt="Đường tròn (O) ngoại tiếp tam giác ABC với các tiếp tuyến BD, BE và CF">
</figure>

Trên tiếp tuyến của đường tròn $(O)$ tại $C$ lấy điểm $F$ sao cho $CF = CA$ ($F$ và $A$ nằm cùng một nửa mặt phẳng bờ $BC$). Dễ chứng minh được $EFCB$ là hình thang cân, nên trung trực của $BC$ và trung trực của $EF$ trùng nhau. Ta có:

$$\widehat{BDA} = 90^\circ - \frac{\widehat{ABD} }{2} = 90^\circ - \frac{\widehat{ACB} }{2}.$$

Hơn nữa, $\widehat{AIB} = 90^\circ + \frac{\widehat{ACB} }{2}$ (kết quả quen thuộc).

Suy ra $\widehat{BDA} + \widehat{AIB} = 180^\circ$. Vậy tứ giác $ADBI$ nội tiếp. Tương tự ta có tứ giác $AICF$ nội tiếp. Ta có:

$$\widehat{BDI} = \widehat{BAI} = \frac{\widehat{BAC} }{2} = \widehat{IAC} = \widehat{IFC}.$$

Từ đó, theo tính chất góc tạo bởi tia tiếp tuyến và dây cung, ta có:

$$\widehat{EFC} = 180^\circ - \widehat{BCF} = 180^\circ - \frac{1}{2}\text{sđ}\widehat{BAC} = 180^\circ - \frac{1}{2}(360^\circ - \text{sđ}\widehat{BC}) = \frac{1}{2}\text{sđ}\widehat{BC} = \widehat{BAC},$$

do đó:

$$\widehat{EFI} = \widehat{EFC} - \widehat{IFC} = \widehat{BAC} - \frac{\widehat{BAC} }{2} = \frac{\widehat{BAC} }{2} = \widehat{BDI}.$$

Vậy tứ giác $EFID$ nội tiếp, do đó tâm của đường tròn ngoại tiếp tam giác $DEI$ thuộc trung trực của $BC$ cố định.

*Nhận xét.* Không có bạn nào giải đúng bài toán trên.

*NGUYỄN THANH HỒNG*

### Bài T5/552

*Giải phương trình $x^3 + 6x^2 + 12x = 16\sqrt[3]{x + 3}$.*

**Lời giải.** ĐK: $x \in \mathbb{R}$. Phương trình tương đương với $(x + 2)^3 - 8 = 8\sqrt[3]{8(x + 2) + 8}$.

Đặt $a = x + 2; \; b = \sqrt[3]{8(x + 2) + 8} \Rightarrow b = \sqrt[3]{8a + 8}$. Ta được hệ:

$$\begin{cases} a^3 - 8 = 8b \quad (1) \\ b^3 - 8 = 8a \quad (2). \end{cases}$$

Trừ theo vế của $(1)$ cho $(2)$ ta có:

$$a^3 - b^3 = 8(b - a) \Leftrightarrow (a - b)(a^2 + ab + b^2 + 8) = 0 \Leftrightarrow a = b$$

(vì $a^2 + ab + b^2 + 8 = \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4} + 8 > 0$).

Ta được:

$$\begin{aligned}
x^3 + 6x^2 + 4x - 16 = 0 &\Leftrightarrow x^3 + 4x^2 + 2x^2 + 8x - 4x - 16 = 0 \\
&\Leftrightarrow (x + 4)(x^2 + 2x - 4) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} x + 4 = 0 \\ x^2 + 2x - 4 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -4 \\ x = -1 \pm \sqrt{5} \end{array}\right.
\end{aligned}$$

(thỏa mãn ĐK). Vậy phương trình có tập hợp nghiệm là $S = \{-4; -1 - \sqrt{5}; -1 + \sqrt{5}\}$.

*Nhận xét.* Với $a = b$ thay vào $(1)$ ta được $a^3 - 8a - 8 = 0 \Leftrightarrow (a + 2)(a^2 - 2a - 4) = 0 \Leftrightarrow a = -2$ hoặc $a = 1 \pm \sqrt{5}$, từ đó suy ra $x$. Nhiều bạn đọc ở Nghệ An, Cần Thơ, TP. Hồ Chí Minh, Phú Thọ có lời giải tốt.

*NGUYỄN ANH DŨNG*

## Các lớp THPT

### Bài T6/552

*Cho các số $a, b, c$ dương thỏa mãn $\begin{cases} a + b + c = \dfrac{1 + 2\sqrt{2} }{3} \\ a \le \dfrac{1}{3}. \end{cases}$ Tìm giá trị nhỏ nhất của biểu thức $F = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$.*

**Lời giải.** *Nhận xét.* Với $x, y$ dương ta luôn có:

$$\frac{1}{x^2} + \frac{1}{y^2} \ge \frac{8}{(x + y)^2} \quad (1).$$

Dấu "$=$" xảy ra $\Leftrightarrow x = y$. Thật vậy, theo BĐT Cauchy ta có $(x + y)^2 \ge 4xy$ và $\frac{1}{x^2} + \frac{1}{y^2} \ge \frac{2}{xy}$, suy ra $(x + y)^2\left(\frac{1}{x^2} + \frac{1}{y^2}\right) \ge 8 \Rightarrow$ có $(1)$.

Áp dụng $(1)$ ta có:

$$\begin{aligned}
F &\ge \frac{1}{a^2} + \frac{8}{(b + c)^2} = \frac{1}{a^2} + \frac{1}{\left(\dfrac{b + c}{2\sqrt{2} }\right)^2} \ge \frac{8}{\left(a + \dfrac{b + c}{2\sqrt{2} }\right)^2} \\
&= \frac{8 \cdot 8}{(2\sqrt{2}a + b + c)^2} = \frac{8 \cdot 8}{\left((2\sqrt{2} - 1)a + \dfrac{1 + 2\sqrt{2} }{3}\right)^2} = \frac{64}{g(a)^2}
\end{aligned}$$

với $g(a) = (2\sqrt{2} - 1)a + \dfrac{1 + 2\sqrt{2} }{3}$.

Từ giả thiết $0 < a \le \frac{1}{3}$ suy ra:

$$0 < g(0) < g(a) \le g\left(\frac{1}{3}\right) \Rightarrow \frac{1}{g^2(a)} \ge \frac{1}{g^2\left(\frac{1}{3}\right)} = \frac{9}{32}.$$

Do đó: $F \ge 64 \cdot \frac{9}{32} = 18$.

Dấu bằng xảy ra:

$$F = 18 \Leftrightarrow \begin{cases} b = c \\ a = \dfrac{b + c}{2\sqrt{2} } \\ a + b + c = \dfrac{1 + 2\sqrt{2} }{3} \\ a = \dfrac{1}{3} \end{cases} \Leftrightarrow \begin{cases} b = c = \dfrac{\sqrt{2} }{3} \\ a = \dfrac{1}{3}. \end{cases}$$

Vậy $\min F = 18$.

*Nhận xét.* Một số bạn dùng Bunyakovsky và Schwarz ra $\min F = \frac{243}{9 + 4\sqrt{2} }$ khi $a = b = c = \frac{1 + 2\sqrt{2} }{9} \approx 0{,}43$, đã vi phạm giả thiết $a \le \frac{1}{3}$. Tuyên dương đông đảo bạn đọc trên cả nước giải đúng bài này.

*TRẦN HỮU NAM*

### Bài T7/552

*Tìm $m$ để hệ phương trình sau đây có bốn nghiệm phân biệt*

$$\begin{cases} \sqrt{x^2 + y^2 + 2x + 1} + \sqrt{(2x^2 - 2y^2 - 3x + 8)^2 + (4xy - 3y)^2} = m \quad (1) \\ (3x + 4y)^2 + (4x - 3y)^2 = 100 \quad (2). \end{cases}$$

**Lời giải.** *(Của tác giả và tất cả các bạn)* Ta có:

$$(2) \Leftrightarrow 25(x^2 + y^2) = 100 \Leftrightarrow y^2 = 4 - x^2 \Rightarrow y = \pm\sqrt{4 - x^2} \quad (2') \text{ với } -2 \le x \le 2.$$

Thay vào PT$(1)$ ta được:

$$\begin{aligned}
\sqrt{2x + 5} + \sqrt{(4x^2 - 3x)^2 + (4x - 3)^2(4 - x^2)} &= m \\
\Leftrightarrow \sqrt{2x + 5} + \sqrt{(4x - 3)^2 x^2 + (4x - 3)^2(4 - x^2)} &= m \\
\Leftrightarrow \sqrt{2x + 5} + 2|4x - 3| &= m \quad (1').
\end{aligned}$$

Để $(2')$ có nghiệm thì $-2 \le x \le 2$. Với $x = \pm 2$ thì $y_1 = y_2 = 0$. Với mỗi $-2 < x < 2$ ta có hai nghiệm phân biệt $y_{1,2} = \pm\sqrt{4 - x^2}$. Như vậy, để hệ $(1)$–$(2)$ có $4$ nghiệm thì $(1')$ phải có hai nghiệm thuộc khoảng $-2 < x < 2$. Xét hàm số

$$f(x) = \sqrt{2x + 5} + 2|4x - 3| = \begin{cases} \sqrt{2x + 5} + 2(4x - 3) & \text{khi } \dfrac{3}{4} \le x \le 2 \\ \sqrt{2x + 5} - 2(4x - 3) & \text{khi } -2 \le x \le \dfrac{3}{4}; \end{cases}$$

$$f'(x) = \begin{cases} \dfrac{1}{\sqrt{2x + 5} } + 8 > 0 & \text{khi } \dfrac{3}{4} < x \le 2 \\ \dfrac{1}{\sqrt{2x + 5} } - 8 < 0 & \text{khi } -2 \le x < \dfrac{3}{4}. \end{cases}$$

Chứng tỏ $f(x)$ nghịch biến khi $-2 \le x \le \frac{3}{4}$ và đồng biến khi $\frac{3}{4} \le x \le 2$. Tại $x = \frac{3}{4}$ thì $f\left(\frac{3}{4}\right) = \frac{\sqrt{26} }{2}$. Đạo hàm một phía tại $x_0 = \frac{3}{4}$ khác nhau nên hàm số không có đạo hàm tại $x_0 = \frac{3}{4}$.

Ta có $f(-2) = 23; \; f(2) = 13$. Vậy với $\dfrac{\sqrt{26} }{2} < m < 13$ thì $(1')$ có hai nghiệm $-2 < x_1 < \frac{3}{4} < x_2 < 2$. Khi ấy hệ $(1)$–$(2)$ có $4$ nghiệm phân biệt.

**Đáp số:** $\dfrac{\sqrt{26} }{2} < m < 13$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-3.svg' | relative_url }}" alt="Đồ thị hàm số f(x) = sqrt(2x+5) + 2|4x-3| trên [-2; 2] minh họa biện luận số nghiệm theo m">
</figure>

*Nhận xét.* PT$(1')$ có thể dễ dàng giải bằng phương pháp đồ thị (như trên GeoGebra) bằng cách vẽ đồ thị $f(x)$ và các đường thẳng $y = m$, $x = \pm 2$. Các bạn đọc ở Bình Định, Quảng Bình, Vĩnh Long có lời giải tốt.

*TẠ DUY PHƯỢNG*

### Bài T8/552

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, trực tâm $H$, trung tuyến $AM$ ($M$ thuộc cạnh $BC$). Đường thẳng qua $H$ vuông góc với $AM$ cắt $AM$ tại $N$, cắt $BC$ tại $T$. Đường tròn ngoại tiếp tam giác $OMN$ cắt lại $BC$ tại $G$ ($G$ khác $M$). Gọi $K$ là điểm đối xứng với $G$ qua $T$. Chứng minh rằng $KA = KN$.*

**Lời giải.** *(Theo bạn Nguyễn Tấn Nguyên Chương, 11 Toán 1, THPT chuyên Lương Văn Chánh, TP. Tuy Hòa, Phú Yên)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-4.svg' | relative_url }}" alt="Tam giác ABC nội tiếp (O), trực tâm H, phép vị tự quay tâm N góc 90 độ">
</figure>

Gọi $O'$ là điểm đối xứng với $O$ qua $BC$.

Vì $\triangle NTM \sim \triangle NAH$ (g.g) nên $\dfrac{NM}{NT} = \dfrac{NH}{NA}$.

Ta có $\widehat{ONG} = \widehat{OMG} = 90^\circ \Rightarrow \widehat{ONM} = \widehat{GNT}$ và $\widehat{OMN} = \widehat{NTG}$ nên $\triangle NOM \sim \triangle NGT$ (g.g) $\Rightarrow \dfrac{NO}{NG} = \dfrac{NM}{NT} = \dfrac{NH}{NA}$.

Lại có $\dfrac{OM}{OO'} = \dfrac{GT}{GK} = \dfrac{1}{2} \Rightarrow \triangle NO'O \sim \triangle NKG \Rightarrow \dfrac{NO'}{NK} = \dfrac{NO}{NG}$.

Như vậy $\dfrac{NO}{NG} = \dfrac{NM}{NT} = \dfrac{NH}{NA} = \dfrac{NO'}{NK} \quad (*)$.

Xét phép vị tự quay $S_N^{\frac{NO}{NG}, 90^\circ}$ (hợp của phép vị tự tâm $N$ tỉ số $\dfrac{NO}{NG}$ và phép quay tâm $N$ góc quay $90^\circ$). Khi đó từ $(*)$ ta thấy:

$$S_N^{\frac{NO}{NG}, 90^\circ}: O \mapsto G, \; M \mapsto T, \; O' \mapsto K, \; H \mapsto A.$$

Do đó $S_N^{\frac{NO}{NG}, 90^\circ}: HO' \mapsto AK \Rightarrow HO' \perp AK$, mà $HO' \parallel AO$ nên $AO \perp AK$.

Giả sử $AM$ cắt đường tròn $(O)$ tại $P$, $AO$ cắt đường tròn $(O)$ tại $A'$. Tứ giác $BHAC'$ (tức $BH A' C$) là hình bình hành, suy ra $H, M, A'$ thẳng hàng và $HM = A'M$. Kết hợp với $A'P \parallel HN$ thu được tứ giác $HNA'P$ là hình bình hành $\Rightarrow NM = MP \Rightarrow NOPO'$ là hình bình hành. Từ đó

$$\widehat{KNT} = \widehat{O'NM} = \widehat{OPM} = \widehat{OAP} \Rightarrow \widehat{KAN} = \widehat{KNA}.$$

Vậy tam giác $KAN$ cân tại $K \Rightarrow KN = KA$.

*Nhận xét.* Ngoài bạn Chương, có các bạn ở Điện Biên, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Bình Định có lời giải đúng.

*HỒ QUANG VINH*

### Bài T9/552

*Cho đa thức $P(x) \in \mathbb{Z}[x]$ thỏa mãn $P^2(x) - x - 1$ chia hết cho $x^{100}$. Tìm hệ số của $x^{99}$ trong khai triển của đa thức $(P(x) + 1)^{100}$.*

**Lời giải.** Từ đề bài, suy ra tồn tại đa thức $Q(x) \in \mathbb{R}[x]$ sao cho $P^2(x) - 1 = x^{100}Q(x) + x$. Suy ra $P(x) + 1$ hoặc $P(x) - 1$ chia hết cho $x$. Xét hai trường hợp:

- *Trường hợp 1.* Nếu $P(x) + 1$ chia hết cho $x$ thì $P(x) + 1 = xH(x)$, trong đó $H(x) \in \mathbb{R}[x]$. Suy ra $(P(x) + 1)^{100} = x^{100} H^{100}(x)$ nên hệ số của $x^{99}$ trong đa thức $(P(x) + 1)^{100}$ bằng $0$.
- *Trường hợp 2.* Nếu $P(x) - 1$ chia hết cho $x$ thì $P(x) - 1 = x G(x)$ trong đó $G(x) \in \mathbb{R}[x]$ thì tương tự như trường hợp $1$, hệ số của $x^{99}$ trong đa thức $(P(x) - 1)^{100}$ bằng $0$. Suy ra hệ số của $x^{99}$ trong đa thức $(P(x) + 1)^{100}$ bằng hệ số của $x^{99}$ trong đa thức

$$Q(x) = (P(x) + 1)^{100} + (P(x) - 1)^{100} = 2\sum_{i=0}^{50} C_{100}^{2i} P^{2i}(x).$$

Từ giả thiết, suy ra $P^2(x) \equiv (x + 1) \pmod{x^{100}}$ nên

$$Q(x) \equiv 2\sum_{i=0}^{50} C_{100}^{2i} (x + 1)^i \pmod{x^{100}}.$$

Chú ý là $\sum_{i=0}^{50} C_{100}^{2i}(x + 1)^i = a_{50} x^{50} + a_{49} x^{49} + \dots + a_1 x + a_0$ nên hệ số của $x^{99}$ trong $Q(x)$ bằng $0$. Như vậy, trong mọi trường hợp thì hệ số của $x^{99}$ trong đa thức $(P(x) + 1)^{100}$ bằng $0$.

*Nhận xét.* Vì lí do in ấn nên đề đúng phải là $P(x) \in \mathbb{R}[x]$ (khi chọn hệ số $a_0 = 1, a_1 = \frac{1}{2}, a_2 = -\frac{1}{8}, a_3 = \frac{1}{16}, \dots$). Tổng quát, nếu $(P(x) + 1)^n \equiv Q(x) \pmod{x^n}$ với $\deg Q \le \frac{n}{2}$ thì hệ số của $x^m$ với $m = \frac{n}{2} + 1, \dots, n - 1$ đều bằng $0$. Các bạn đọc ở Bình Định, Quảng Bình, Đồng Tháp, Thừa Thiên Huế giải đúng.

*NGUYỄN TIẾN LÂM*

## Tiến tới Olympic Toán

### Bài T10/552

*Với mỗi số nguyên dương $n$, ta ký hiệu $\tau(n)$ và $\sigma(n)$ lần lượt là số các ước số dương và tổng các ước số dương của $n$. Chứng minh với mọi $n > 1$ ta có*

$$\sum_{k=1}^n \frac{\sigma(2k - 1)}{\tau(2k - 1)} < \frac{n(n + 1)}{2} < \sum_{k=1}^n \frac{\sigma(k^2)}{\tau(k^2)}.$$

**Lời giải.** *(Dựa theo lời giải của bạn Phạm Thị Mỹ Hạnh, 12 Toán 2, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*

Đặt $h = \tau(n)$. Giả sử $d_1 < d_2 < \dots < d_h$ là tất cả ước dương của $n$.

**Bổ đề 1.** $\tau(n)\sqrt{n} < \sigma(n)$ *(với $n > 1$)*.

*Chứng minh.* Ta có $\frac{n}{d_1}, \dots, \frac{n}{d_h}$ cũng là tất cả ước dương của $n$. Áp dụng bất đẳng thức Cauchy ta có:

$$\sigma^2(n) = \sum_{i=1}^h d_i \sum_{i=1}^h \frac{n}{d_i} = n \sum_{i=1}^h d_i \sum_{i=1}^h \frac{1}{d_i} > n h^2 = n \tau^2(n)$$

(không xảy ra dấu bằng vì $d_1 < d_2 < \dots < d_h$).

**Bổ đề 2.** $\dfrac{\sigma(n)}{\tau(n)} \le \dfrac{n + 1}{2} \quad (1)$. Dấu bằng xảy ra $\Leftrightarrow n$ là số nguyên tố *(hoặc $n = 1$)*.

*Chứng minh.* Với mỗi $i = 1, \dots, h$ ta có $d_i + \dfrac{n}{d_i} \le n + 1 \quad (2)$, vì $(d_i - 1)(d_i - n) \le 0$ (luôn đúng; dấu "$=$" xảy ra $\Leftrightarrow d_i = 1$ hoặc $d_i = n$). Nếu $n$ là số nguyên tố thì $n$ chỉ có hai ước dương là $1$ và $n$ nên có dấu "$=$" ở $(1)$. Nếu $n$ là hợp số thì $n$ có ít nhất một ước $d_i$ với $1 < d_i < n$. Do $(2)$ ta có:

$$\frac{\sigma(n)}{\tau(n)} = \frac{\sum_{i=1}^h d_i + \sum_{i=1}^h \dfrac{n}{d_i} }{2h} = \frac{\sum_{i=1}^h \left(d_i + \dfrac{n}{d_i}\right)}{2h} < \frac{h(n + 1)}{2h} = \frac{n + 1}{2}.$$

*Trở lại bài toán:* Với $n = 2, 3, 4$ ta có $\sum_{k=1}^n \dfrac{\sigma(2k - 1)}{\tau(2k - 1)} = \dfrac{n(n + 1)}{2}$.

Với $n > 4$, do trong dãy số lẻ $1, 3, \dots, 2n - 1$ có ít nhất một hợp số (số $9$) nên áp dụng bổ đề 2 ta có:

$$\sum_{k=1}^n \frac{\sigma(2k - 1)}{\tau(2k - 1)} < \sum_{k=1}^n \frac{2k}{2} = \sum_{k=1}^n k = \frac{n(n + 1)}{2}.$$

Áp dụng bổ đề 1 ta có:

$$\sum_{k=1}^n \frac{\sigma(k^2)}{\tau(k^2)} > \sum_{k=1}^n k = \frac{n(n + 1)}{2}.$$

*Nhận xét.* Trong đề bài cần sửa "với $n > 1$" thành "với $n > 4$" hoặc sửa dấu "$<$" thành dấu "$\le$" ở vế trái. Hai bạn Phan Quốc Thắng (Thừa Thiên Huế) và Nguyễn Tuấn Kiệt (Vĩnh Long) có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

### Bài T11/552

*Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn: $P^2(x^2 + 2x - 3) = 4P(x) - 3, \; \forall x \in \mathbb{R} \quad (1)$.*

**Lời giải.** *(Theo ý của đa số các bạn)*

Nếu $P(x)$ là đa thức hằng, tức $P(x) \equiv c, \; c \in \mathbb{R}$, thì từ $(1)$ suy ra: $c^2 = 4c - 3 \Leftrightarrow c = 1, \; c = 3$.

Xét trường hợp $\deg(P) = m$ với $m \ge 1$. Từ $(1)$ suy ra:

$$P^2(x^2 + 2x - 3) - 4P(x) + 3 = 0, \quad \forall x \in \mathbb{R} \quad (2).$$

Nhận xét rằng vế trái của $(2)$ là đa thức có bậc $4m > 1$ nên nó không thể có vô số nghiệm thực.

**Kết luận:** Tất cả các đa thức cần tìm là $P(x) = 1$ và $P(x) = 3$.

*Nhận xét.* Đây là dạng toán đơn giản về phương trình hàm trong lớp hàm đa thức thực một biến. Các bạn đọc ở Hưng Yên, Bình Định, Đà Nẵng, Hà Tĩnh, Vĩnh Long, Quảng Bình đều cho kết quả đúng.

*NGUYỄN VĂN MẬU*

### Bài T12/552

*Cho tam giác $ABC$ với trọng tâm $G$; các đường cao $AD, BE$. Gọi $X, Y$ lần lượt là giao điểm của các tia $DG, EG$ với đường tròn $(O)$ ngoại tiếp tam giác $ABC$. $XY$ cắt $BC, AC$ lần lượt tại $P, Q$. Gọi $O_1, O_2$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $CXQ$ và $CYP$. Chứng minh rằng $CG$ vuông góc với $O_1O_2$.*

**Lời giải.** *(Theo bạn Nguyễn Tấn Nguyên Chương, 11T1, THPT chuyên Lương Văn Chánh, Phú Yên)*

Ta cần có một bổ đề.

**Bổ đề.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $M$ là trung điểm của $BC$, $D$ là hình chiếu của $A$ trên $BC$. $X$ là giao điểm thứ hai của $(O)$ và đường thẳng qua $A$ song song với $BC$, $G$ là giao điểm của $AM$ và $DX$. Khi đó $G$ là trọng tâm của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-5.svg' | relative_url }}" alt="Minh họa Bổ đề bài T12/552: hình thang cân ABCX và trọng tâm G">
</figure>

*Chứng minh.* Gọi $N$ là trung điểm của $AX$; $T$ là giao điểm của $MN$ và $DX$. Dễ thấy $ABCX$ là hình thang cân ($AX \parallel BC$). Do đó $MN \parallel DA$ và $\overline{MN} = \overline{DA}$. Từ đó, chú ý rằng $N$ là trung điểm của $AX$, suy ra:

$$\overline{MT} = \overline{TN} = \frac{1}{2}\overline{DA}.$$

Vậy $\dfrac{\overline{GM} }{\overline{GA} } = \dfrac{\overline{TM} }{\overline{DA} } = -\dfrac{\overline{MT} }{\overline{DA} } = -\dfrac{1}{2}$. Nói cách khác, $G$ là trọng tâm của tam giác $ABC$.

*Trở lại giải bài toán T12/552.* Trong lời giải này, kí hiệu $m\widehat{UV}$ chỉ số đo của cung định hướng $\widehat{UV}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-6.svg' | relative_url }}" alt="Hình vẽ chính bài T12/552 với hai đường tròn (O1), (O2) và trục đẳng phương CG">
</figure>

Gọi $R, S$ theo thứ tự là giao điểm của $CG$ và $PQ, DE$. Theo bổ đề trên $AX \parallel BC; \; BY \parallel AC$. Do đó:

$$\begin{aligned}
(PQ, PB) &\equiv (XY, BC) \equiv \frac{1}{2}m\widehat{XC} + \frac{1}{2}m\widehat{YB} \\
&\equiv \frac{1}{2}m\widehat{BA} + \frac{1}{2}m\widehat{YB} \pmod{\pi} \equiv \frac{1}{2}m\widehat{YA} \equiv \frac{1}{2}m\widehat{CB} \\
&\equiv (AC, AB) \equiv (AQ, AB) \pmod{\pi}.
\end{aligned}$$

Điều đó có nghĩa là $A, B, P, Q$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $A, B, D, E$ cùng thuộc một đường tròn, suy ra $PQ \parallel DE$.

Vậy, theo định lí Thales, ta có $\dfrac{\overline{RP} }{\overline{RQ} } = \dfrac{\overline{SD} }{\overline{SE} } = \dfrac{\overline{RX} }{\overline{RY} }$.

Do đó $\mathcal{P}_{R/(O_2)} = \overline{RP} \cdot \overline{RY} = \overline{RQ} \cdot \overline{RX} = \mathcal{P}_{R/(O_1)}$.

Kết hợp với $\mathcal{P}_{C/(O_2)} = 0 = \mathcal{P}_{C/(O_1)}$, suy ra $CG \equiv CR \perp O_1O_2$.

*Nhận xét.* Có $6$ bạn tham gia giải (ở Phú Yên, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Bình Định, Vĩnh Long), trong đó bạn Nguyễn Tấn Nguyên Chương có lời giải ngắn gọn nhất.

*NGUYỄN MINH HÀ*

## Vật lý

### Bài L1/552

*Một con lắc đơn dao động điều hòa trong một thang máy chuyển động thẳng đứng lên cao chia thành $3$ giai đoạn liên tục. Giai đoạn một, thang máy chuyển động nhanh dần đều từ trạng thái nghỉ được đoạn đường $h$. Giai đoạn hai, thang máy chuyển động thẳng đều với tốc độ bằng tốc độ cuối giai đoạn một và đi được đoạn đường $2h$. Giai đoạn ba thang máy chuyển động chậm dần đều với tốc độ đầu bằng tốc độ chuyển động thẳng đều, đồng thời đi được đoạn đường $h$ rồi dừng lại. Số dao động toàn phần trong giai đoạn một và hai tương ứng là $18$ lần và $17$ lần. Giai đoạn ba của thang máy thì con lắc thực hiện được số dao động toàn phần bằng bao nhiêu?*

**Lời giải.**

- *Giai đoạn 1:* Chu kì của con lắc $T_1 = 2\pi\sqrt{\dfrac{l}{g + a_1} }$ và vận tốc ở cuối giai đoạn: $v^2 = 2a_1 h$; thời gian chuyển động của thang máy: $t_1 = \sqrt{\dfrac{2h}{a_1} }$.
- *Giai đoạn 2:* Chu kì của con lắc $T_2 = 2\pi\sqrt{\dfrac{l}{g} }$ và thời gian chuyển động của thang máy: $t_2 = \dfrac{2h}{v} = \sqrt{\dfrac{2h}{a_1} } = t_1$.
- *Giai đoạn 3:* Chu kì của con lắc $T_3 = 2\pi\sqrt{\dfrac{l}{g - a_3} }$ và $a_3 = \dfrac{v^2}{2h} = a_1$; thời gian chuyển động của thang máy: $t_3 = \sqrt{\dfrac{2h}{a_3} } = \sqrt{\dfrac{2h}{a_1} } = t_1$.

Số dao động toàn phần: $N_1 = \dfrac{t_1}{T_1}; \; N_2 = \dfrac{t_1}{T_2}; \; N_3 = \dfrac{t_1}{T_3}$.

Ta có:

$$\frac{N_2}{N_1} = \frac{T_1}{T_2} = \sqrt{\frac{g}{g + a_1} } = \frac{17}{18}, \quad \text{suy ra: } \frac{a_1}{g} = \left(\frac{18}{17}\right)^2 - 1 = \frac{35}{289};$$

$$\frac{N_3}{N_1} = \frac{T_1}{T_3} = \sqrt{\frac{g - a_1}{g + a_1} } = \sqrt{\frac{1 - \dfrac{a_1}{g} }{1 + \dfrac{a_1}{g} } } = \frac{\sqrt{254} }{18} \Rightarrow N_3 \approx 16 \text{ lần.}$$

*Nhận xét.* Chúc mừng hai bạn giải đúng: Phạm Văn Anh (Đồng Tháp) và Đỗ Văn Dương (Cần Thơ).

*ĐINH THỊ THÁI QUỲNH*

### Bài L2/552

*Cho đoạn mạch điện xoay chiều $AMNB$. Trong đó đoạn mạch $AM$ chỉ chứa cuộn cảm thuần có độ tự cảm $L$, đoạn mạch $MN$ chỉ chứa điện trở thuần $R$ và đoạn mạch $NB$ chỉ chứa tụ điện có điện dung $C$. Đặt điện áp $u = U\sqrt{2}\cos(\omega t + \varphi)$ (trong đó $U, \omega, \varphi$ xác định) vào hai đầu đoạn mạch. Khi đó điện áp tức thời hai đầu đoạn mạch $AN$ là $u_{AN}$ và $MB$ là $u_{MB}$ được biểu thị ở hình dưới. Tính điện áp hiệu dụng hai đầu đoạn mạch $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-7.svg' | relative_url }}" alt="Đồ thị điện áp tức thời u_AN và u_MB theo thời gian t">
</figure>

**Lời giải.** Từ đồ thị điện áp ta có:

$$u_{AN} = 200\sqrt{2}\cos \omega t \text{ (V)}, \qquad u_{MB} = 100\sqrt{2}\cos\left(\omega t - \frac{2\pi}{3}\right) \text{ (V)}.$$

Độ lệch pha giữa $u_{AN}$ và $u_{MB}$ là: $\beta = \varphi_{u_{AN}/u_{MB} } = \dfrac{2\pi}{3}$.

Giản đồ vectơ điện áp như hình vẽ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-05-8.svg' | relative_url }}" alt="Giản đồ vectơ điện áp OPQ với OH = U_R">
</figure>

Xét tam giác $OPQ$. Áp dụng định lí hàm côsin ta có:

$$\begin{aligned}
PQ^2 &= OQ^2 + OP^2 - 2 \cdot OQ \cdot OP \cos\frac{2\pi}{3} \\
\Rightarrow (U_L + U_C)^2 &= U_{AN}^2 + U_{MB}^2 - 2U_{AN}U_{MB}\cos\frac{2\pi}{3} \\
&= 100^2 + 4 \cdot 100^2 + 2 \cdot 100^2 = 7 \cdot 100^2 \Rightarrow U_L + U_C = 100\sqrt{7} \text{ (V)}.
\end{aligned}$$

Áp dụng định lí hàm số sin ta có:

$$\frac{OQ}{\sin \alpha} = \frac{PQ}{\sin \dfrac{2\pi}{3} } \Rightarrow \sin \alpha = \frac{U_{MB}\sin\dfrac{2\pi}{3} }{U_L + U_C} = \frac{100 \cdot \dfrac{\sqrt{3} }{2} }{100\sqrt{7} } = \frac{\sqrt{3} }{2\sqrt{7} }.$$

Xét tam giác vuông $OPH$ có: $OH = OP \sin \alpha$, suy ra

$$U_R = U_{AN}\sin\alpha = \frac{100\sqrt{3} }{\sqrt{7} } \approx 65{,}46 \text{ (V)}.$$

*Nhận xét.* Chúc mừng bạn Phạm Văn Anh (Đồng Tháp) có lời giải đúng.

*NGUYỄN XUÂN QUANG*
