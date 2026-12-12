---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 431)"
slug: "10-giai-bai-ky-truoc-431"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 435
month: "09"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/435/10-giai-bai-ky-truoc-431/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/431
*So sánh $A$ và $B$, biết*

$$A = \left(1 + \frac{1}{2013}\right)\left(1 + \frac{1}{2013^2}\right) \cdots \left(1 + \frac{1}{2013^n}\right)$$

*với $n$ là số nguyên dương và $B = \dfrac{2013^2 - 1}{2012^2 - 1}$.*

**Lời giải.**

$$B = \frac{2013^2 - 1}{2012^2 - 1} = \frac{(2013 + 1)(2013 - 1)}{2012^2 - 1} > \frac{2014 \cdot 2012}{2012^2} = \frac{2014}{2012} = C.$$

Ta sẽ so sánh $A$ với $C$. Nếu $A < C$ thì do $C < B$ nên $A < B$.

- Với $n = 1$ thì $A = 1 + \dfrac{1}{2013} = \dfrac{2014}{2013} < \dfrac{2014}{2012} = C$, suy ra $A < B$.
- Với $n \ge 2$ thì $A = \left(1 + \dfrac{1}{2013}\right)D = \dfrac{2014}{2013}D$ với $D = \left(1 + \dfrac{1}{2013^2}\right)\left(1 + \dfrac{1}{2013^3}\right) \cdots \left(1 + \dfrac{1}{2013^n}\right)$.

Đặt $a = 2013$. Với $m \ge 2$ ta sẽ chứng tỏ rằng

$$\frac{1}{a^m} < \frac{a - 1}{a^m - a}. \tag{1}$$

Thật vậy, $\dfrac{a - 1}{a^m - a} - \dfrac{1}{a^m} = \dfrac{a^m(a - 1) - a^m + a}{a^m(a^m - a)} = \dfrac{a^m(a - 2) + a}{a^m(a^m - a)} > 0$ (do $a = 2013$ và $m \ge 2$).

Từ $(1)$ ta có

$$1 + \frac{1}{a^m} < 1 + \frac{a - 1}{a^m - a} = \frac{a^m - a + a - 1}{a^m - a} = \frac{a^m - 1}{a(a^{m-1} - 1)}. \tag{2}$$

Thay $(2)$ vào biểu thức $D$ khi cho $m$ bằng $2, 3, \dots, n$ và $a = 2013$, ta được

$$D = \left(1 + \frac{1}{a^2}\right)\left(1 + \frac{1}{a^3}\right)\cdots\left(1 + \frac{1}{a^n}\right) < \frac{a^2 - 1}{a(a - 1)} \cdot \frac{a^3 - 1}{a(a^2 - 1)} \cdots \frac{a^n - 1}{a(a^{n-1} - 1)} = \frac{a^n - 1}{a^{n-1}(a - 1)} = \frac{(a^n - 1)a}{a^n(a - 1)} < \frac{a}{a - 1} = \frac{2013}{2012}.$$

Từ đó $A = \dfrac{2014}{2013}D < \dfrac{2014}{2013} \cdot \dfrac{2013}{2012} = \dfrac{2014}{2012} = C$, suy ra $A < B$, với mỗi số nguyên dương $n$. $\blacksquare$

*Nhận xét.* Nhiều bạn biến đổi biểu thức không chính xác. Hai bạn có lời giải đúng ở Nghệ An. *(Việt Hải)*

### Bài T2/431
*Trong mặt phẳng cho bốn điểm, trong đó không có hai điểm nào có khoảng cách nhỏ hơn $\sqrt{2}\text{ cm}$. Chứng minh rằng trong bốn điểm đó tồn tại hai điểm có khoảng cách lớn hơn hoặc bằng $2\text{ cm}$.*

**Lời giải.** Gọi bốn điểm đã cho là $A, B, C, D$.

*Trường hợp 1.* Trong bốn điểm $A, B, C, D$ có ít nhất ba điểm thẳng hàng. Giả sử $A, B, C$ thẳng hàng ($B$ nằm giữa $A$ và $C$). Khi đó $AC = AB + BC \ge \sqrt{2} + \sqrt{2} > 2$.

*Trường hợp 2.* Trong bốn điểm $A, B, C, D$ không có ba điểm nào thẳng hàng. Ta xét hai khả năng:

a) Tứ giác $ABCD$ lồi. Khi đó trong các góc $\widehat{ABC}, \widehat{BCD}, \widehat{CDA}, \widehat{DAB}$ tồn tại ít nhất một góc lớn hơn hoặc bằng $90^\circ$. Giả sử $\widehat{DAB} \ge 90^\circ$ (h.1). Khi đó $BD^2 \ge AB^2 + AD^2 \ge (\sqrt{2})^2 + (\sqrt{2})^2 = 4 \Rightarrow BD \ge 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-t2-h1.svg' | relative_url }}" alt="Hình 1 — Bài T2/431">
  <figcaption>Hình 1 (Bài T2/431)</figcaption>
</figure>

b) Tứ giác $ABCD$ không lồi. Khi đó trong bốn điểm $A, B, C, D$ tồn tại một điểm nằm trong tam giác mà các đỉnh là ba điểm còn lại. Giả sử $D$ nằm trong tam giác $ABC$ (h.2). Khi đó trong các góc $\widehat{ADB}, \widehat{BDC}, \widehat{CDA}$ tồn tại ít nhất một góc lớn hơn hoặc bằng $90^\circ$. Giả sử $\widehat{BDC} \ge 90^\circ$. Ta có $BC^2 \ge DB^2 + DC^2 \ge (\sqrt{2})^2 + (\sqrt{2})^2 = 4 \Rightarrow BC \ge 2$. Bài toán được chứng minh. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-t2-h2.svg' | relative_url }}" alt="Hình 2 — Bài T2/431">
  <figcaption>Hình 2 (Bài T2/431)</figcaption>
</figure>

*Nhận xét.* Nhiều bạn xét thiếu trường hợp ba trong bốn điểm thẳng hàng hoặc bốn điểm tạo thành tứ giác không lồi. Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Nghệ An, Quảng Ngãi. *(Nguyễn Xuân Bình)*

### Bài T3/431
*Tìm hai chữ số tận cùng của số $2003^{2004^{\dots^{2013}}}$.*

**Lời giải.** Đặt $A = 2003^{2004^{\dots^{2013}}}, \; B = 2004^{2005^{\dots^{2013}}}$.

Do $2004 \vdots 4$ nên $B \vdots 4$. Mà $2004 \equiv -1 \pmod{5}$ nên $B \equiv -1 \pmod{5}$ suy ra $B = 5k + 4$ ($k \in \mathbb{N}^*$).

Do $B \vdots 4$ nên $5k \vdots 4 \Rightarrow k \vdots 4 \Rightarrow k = 4t$ ($t \in \mathbb{N}^*$). Vậy

$$B = 20t + 4, \; t \in \mathbb{N}^*. \tag{1}$$

Do $2003 \equiv 3 \pmod{100}$ nên $A = 2003^B \equiv 3^{20t + 4} \equiv (3^{20})^t \cdot 3^4 \equiv 1 \cdot 81 \equiv 81 \pmod{100}$.

Vậy hai chữ số tận cùng của số $A$ là $81$. $\blacksquare$

*Nhận xét.* Để chứng minh $(1)$ có thể dùng $2004 \equiv 4 \pmod{20}$ và $4^{2k+1} \equiv 4 \pmod{20}$ với mọi $k \in \mathbb{N}^*$. Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Quảng Nam, Quảng Ngãi. *(Trần Hữu Nam)*

### Bài T4/431
*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = 27\sqrt{x} + 8\sqrt{y}$, trong đó $x, y$ là các số thực không âm thỏa mãn $x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = x^2 + y^2$.*

**Lời giải.** Điều kiện $0 \le x \le 1; \; 0 \le y \le 1$. Ta có

$$x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = x^2 + y^2 \Leftrightarrow x(x - \sqrt{1 - y^2}) + y(y - \sqrt{1 - x^2}) = 0$$

$$\Leftrightarrow \frac{x(x^2 + y^2 - 1)}{x + \sqrt{1 - y^2}} + \frac{y(x^2 + y^2 - 1)}{y + \sqrt{1 - x^2}} = 0 \Leftrightarrow (x^2 + y^2 - 1)\left(\frac{x}{x + \sqrt{1 - y^2}} + \frac{y}{y + \sqrt{1 - x^2}}\right) = 0$$

$$\Leftrightarrow \left[\begin{aligned} x^2 + y^2 &= 1 \\ x = y &= 0. \end{aligned}\right.$$

- Với $x = y = 0$ thì $P = 0$. Mà $P \ge 0$ với $x, y$ không âm. Vậy $\min P = 0$.
- Với $x^2 + y^2 = 1$, áp dụng BĐT Bunyakovsky ta có:

$$P^2 = (9 \cdot 3\sqrt{x} + 4 \cdot 2\sqrt{y})^2 \le (9^2 + 4^2)(9x + 4y) = 97(9x + 4y). \tag{1}$$

Lại có

$$(9x + 4y)^2 \le (9^2 + 4^2)(x^2 + y^2) = 97. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $P^2 \le 97\sqrt{97} \Leftrightarrow P \le \sqrt[4]{97^3}$; đẳng thức xảy ra khi $x = \dfrac{9}{\sqrt{97}}, \; y = \dfrac{4}{\sqrt{97}}$.

Vậy $\max P = \sqrt[4]{97^3}$. $\blacksquare$

*Nhận xét.* Một số bạn nhầm tưởng điều kiện tương đương $x^2 + y^2 = 1$ nên tính nhầm $\min P = 8$. Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Hà Nam, Nghệ An, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh. *(Phạm Thị Bạch Ngọc)*

### Bài T5/431
*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $I$ và $J$ theo thứ tự là trung điểm của $BD$ và $AC$. Chứng minh rằng $BD$ là phân giác của góc $AIC$ khi và chỉ khi $AC$ là phân giác góc $BJD$.*

**Lời giải.** (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/431">
  <figcaption>Hình vẽ Bài T5/431</figcaption>
</figure>

Kẻ $CM \parallel BD$ ($M \in (O)$), khi đó $BM = CD, \; \widehat{DBM} = \widehat{BDC}$. Kết hợp với giả thiết $ID = IB$ ta thấy $\triangle BIM = \triangle DIC$ (c.g.c). Từ đó suy ra $\widehat{BIM} = \widehat{DIC}$.

- Nếu $BD$ là phân giác của góc $AIC$ thì $\widehat{AID} = \widehat{DIC}$, do đó $\widehat{BIM} = \widehat{AID}$, suy ra ba điểm $A, I, M$ thẳng hàng.

Gọi $R$ là bán kính đường tròn $(O)$, ta có $S_{ABM} = \dfrac{AB \cdot BM \cdot AM}{4R}; \; S_{ADM} = \dfrac{AD \cdot DM \cdot AM}{4R}$.

Vì $I$ là trung điểm của $BD$ nên $S_{ABM} = S_{ADM}$ suy ra $AB \cdot BM = AD \cdot DM$ $(1)$.

Ta có $CD = BM, BC = DM$, từ $(1)$ suy ra

$$AB \cdot CD = AD \cdot BC. \tag{2}$$

Kẻ $DN \parallel AC$ ($N \in (O)$) thì $AD = CN, AN = CD$. Từ $(2)$ suy ra $AB \cdot AN = BC \cdot CN$ $(3)$.

Lại do $S_{ABN} = \dfrac{AB \cdot AN \cdot BN}{4R}; \; S_{CBN} = \dfrac{BC \cdot CN \cdot BN}{4R}$ nên từ $(3)$ ta có $S_{ABN} = S_{CBN}$.

Điều này chứng tỏ rằng $BN$ đi qua trung điểm $J$ của $AC$. Lúc đó do $AD = NC, \widehat{DAJ} = \widehat{NCJ}$ nên $\triangle DJA = \triangle NCJ$ (c.g.c). Từ đó $\widehat{AJD} = \widehat{CJN} = \widehat{AJB}$. Nghĩa là $AC$ là phân giác của góc $BJD$.

- Nếu $AC$ là phân giác của góc $BJD$ thì chứng minh tương tự như phần trên ta được $BD$ là phân giác của góc $AIC$ (đpcm). $\blacksquare$

*Nhận xét.* Kết quả bài toán trên là một tính chất đặc trưng của *tứ giác điều hòa* ($AB \cdot CD = AD \cdot BC$). Tuyên dương các bạn có lời giải tốt nhất ở Hà Nam, Thanh Hóa, TP. Hồ Chí Minh. *(Hồ Quang Vinh)*

### Bài T6/431
*Giải hệ phương trình*

$$\begin{cases} x^3(1 - x) + y^3(1 - y) = 12xy + 18 & (1) \\ |3x - 2y + 10| + |2x - 3y| = 10 & (2) \end{cases}$$

**Lời giải.** Ta có PT $(1) \Leftrightarrow x^3 + y^3 = x^4 + y^4 + 12xy + 18 \Leftrightarrow x^3 + y^3 = (x^2 - y^2)^2 + 2(xy + 3)^2$ $(3)$.

Do vế phải của PT $(3)$ luôn không âm, suy ra $x^3 + y^3 \ge 0 \Leftrightarrow x^3 \ge (-y)^3 \Leftrightarrow x \ge -y \Leftrightarrow x + y \ge 0$.

Áp dụng BĐT $|A| + |B| \ge |A - B|$ $(*)$ (đẳng thức xảy ra khi và chỉ khi $AB \le 0$), ta có

$$|3x - 2y + 10| + |2x - 3y| \ge |3x - 2y + 10 - 2x + 3y| = |x + y + 10| \ge 10.$$

Do đó PT $(2)$ tương đương với

$$\begin{cases} (3x - 2y + 10)(2x - 3y) \le 0 \\ x + y = 0 \end{cases} \Leftrightarrow \begin{cases} (5x + 10)5x \le 0 \\ y = -x \end{cases} \Leftrightarrow \begin{cases} -2 \le x \le 0 \\ y = -x. \end{cases}$$

Thay $y = -x$ vào PT $(3)$, ta được $2(-x^2 + 3)^2 = 0 \Leftrightarrow x^2 = 3 \Leftrightarrow x = \pm\sqrt{3}$. Mà $-2 \le x \le 0$ nên chọn được $x = -\sqrt{3}$, suy ra $y = \sqrt{3}$.

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (-\sqrt{3}; \sqrt{3})$. $\blacksquare$

*Nhận xét.* Tuyên dương nhiều bạn ở Hà Nam, Bắc Ninh, Hải Phòng, Hưng Yên, Hà Nội, Nghệ An, Thanh Hóa, Phú Yên, Trà Vinh, TP. Hồ Chí Minh, Long An, Vĩnh Long, Đăk Lăk, Cà Mau có lời giải chặt chẽ. *(Đinh Gia Linh)*

### Bài T7/431
*Tìm giá trị lớn nhất của biểu thức $E = a^{2013} + b^{2013} + c^{2013}$, trong đó $a, b, c$ là các số thực thỏa mãn các điều kiện $a + b + c = 0$ và $a^2 + b^2 + c^2 = 1$.*

**Lời giải.** Giả sử $a \le b \le c$ suy ra $a \le 0 \le c$.

- *TH 1.* $b \ge 0$. Ta có $a + b + c = 0 \Rightarrow a = -(b + c) \Rightarrow E = -(b + c)^{2013} + b^{2013} + c^{2013} = -\sum_{k=1}^{2012} b^k c^{2013 - k} \le 0$.
- *TH 2.* $b < 0$. Đặt $x = -a, \; y = -b$ thì $x > 0, y > 0$ và $c = x + y > 0$. Ta có $E = -(x^{2013} + y^{2013}) + c^{2013}$.

Áp dụng bất đẳng thức Cauchy cho $2013$ số thực dương: $1$ số bằng $\dfrac{x^{2013}}{(x + y)^{2013}}$ và $2012$ số bằng $\dfrac{1}{2^{2013}}$ ta có

$$\frac{x^{2013}}{(x + y)^{2013}} + \frac{2012}{2^{2013}} \ge \frac{2013 x}{x + y} \cdot \left(\frac{1}{2}\right)^{2012}.$$

Tương tự $\dfrac{y^{2013}}{(x + y)^{2013}} + \dfrac{2012}{2^{2013}} \ge \dfrac{2013 y}{x + y} \cdot \left(\dfrac{1}{2}\right)^{2012}$. Suy ra

$$\frac{x^{2013} + y^{2013}}{(x + y)^{2013}} + \frac{2012}{2^{2013}} \ge \frac{2013}{2^{2012}} \Rightarrow \frac{x^{2013} + y^{2013}}{(x + y)^{2013}} \ge \frac{1}{2^{2012}} \Rightarrow E \le c^{2013}\left(1 - \frac{1}{2^{2012}}\right).$$

Ta có $1 = x^2 + y^2 + c^2 \ge \dfrac{(x + y)^2}{2} + c^2 = \dfrac{3c^2}{2} \Rightarrow 0 < c \le \sqrt{\dfrac{2}{3}} \Rightarrow E \le \left(\dfrac{2}{3}\right)^{1006}\left(1 - \dfrac{1}{2^{2012}}\right)\sqrt{\dfrac{2}{3}}$.

Đẳng thức xảy ra khi và chỉ khi trong ba số $a, b, c$ có một số bằng $\dfrac{\sqrt{6}}{3}$ và hai số còn lại bằng $-\dfrac{\sqrt{6}}{6}$. Vậy giá trị lớn nhất của $E$ là $\left(\dfrac{2}{3}\right)^{1006}\left(1 - \dfrac{1}{2^{2012}}\right)\sqrt{\dfrac{2}{3}}$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Hà Nam, Hà Nội, Hòa Bình. *(Tạ Ngọc Trí)*

### Bài T8/431
*Cho hình chóp $S.ABC$ có $G$ là trọng tâm của tam giác $ABC$, $O$ là trung điểm của $SG$. Một mặt phẳng $(\alpha)$ thay đổi qua điểm $O$ và cắt các cạnh $SA, SB, SC$ của hình chóp lần lượt tại các điểm $A', B', C'$. Chứng minh rằng*

$$\frac{SA'^2}{AA'^2} + \frac{SB'^2}{BB'^2} + \frac{SC'^2}{CC'^2} \ge \frac{AA'^2}{SA'^2} + \frac{BB'^2}{SB'^2} + \frac{CC'^2}{SC'^2}.$$

**Lời giải.** *(Theo bạn Lê Thế Sơn, 11B8, THPT Bỉm Sơn, Thanh Hóa)* (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/431">
  <figcaption>Hình vẽ Bài T8/431</figcaption>
</figure>

Đặt $\overrightarrow{SA} = \vec{a}, \overrightarrow{SB} = \vec{b}, \overrightarrow{SC} = \vec{c}$, $\dfrac{AA'}{SA'} = m, \dfrac{BB'}{SB'} = n, \dfrac{CC'}{SC'} = p$ ($m, n, p > 0$). Khi đó, BĐT cần chứng minh tương đương với

$$\frac{1}{m^2} + \frac{1}{n^2} + \frac{1}{p^2} \ge m^2 + n^2 + p^2. \tag{1}$$

Ta có $\vec{a} + \vec{b} + \vec{c} = 3\overrightarrow{SG} \Leftrightarrow (m + 1)\overrightarrow{SA'} + (n + 1)\overrightarrow{SB'} + (p + 1)\overrightarrow{SC'} = 6\overrightarrow{SO}$.

Do $O$ thuộc mặt phẳng $(A'B'C')$ nên $(m + 1) + (n + 1) + (p + 1) = 6 \Leftrightarrow m + n + p = 3$.

Sử dụng BĐT Cauchy cho các số dương ta có

$$\frac{1}{m^2} + \frac{1}{n^2} + \frac{1}{p^2} \ge \frac{1}{mn} + \frac{1}{np} + \frac{1}{pm} = \frac{3}{mnp}. \tag{2}$$

$$(mn + np + pm)^2 \ge 3mnp(m + n + p) = 9mnp. \tag{3}$$

Mặt khác,

$$(mn + np + pm)^2(m^2 + n^2 + p^2) \le \left(\frac{(m + n + p)^2}{3}\right)^3 = 27. \tag{4}$$

Từ $(3)$ và $(4)$ suy ra $m^2 + n^2 + p^2 \le \dfrac{3}{mnp}$. Kết hợp với $(2)$ ta có BĐT $(1)$ được chứng minh. Đẳng thức xảy ra khi $m = n = p = 1$, tức $A', B', C'$ thứ tự là trung điểm $SA, SB, SC$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Thái Bình, Thái Nguyên, Nghệ An, Quảng Bình, Long An. *(Nguyễn Thanh Hồng)*

### Bài T9/431
*Tìm số tự nhiên $n$ sao cho $A = \left[\dfrac{n + 3}{4}\right] + \left[\dfrac{n + 5}{4}\right] + \left[\dfrac{n}{2}\right] + n^2 + 3n - 1$ là số nguyên tố, trong đó kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** *(Theo bạn Nguyễn Long Duy, 10T, THPT chuyên Hưng Yên; Trần Minh Hiếu, 6C, THCS Văn Lang, Việt Trì, Phú Thọ)*

Đặt $B = \left[\dfrac{n + 3}{4}\right] + \left[\dfrac{n + 5}{4}\right] + \left[\dfrac{n}{2}\right]$.

- Nếu $n = 4k$ thì $B = k + k + 1 + 2k = 4k + 1 = n + 1$.
- Nếu $n = 4k + 1$ thì $B = k + 1 + k + 1 + 2k = 4k + 2 = n + 1$.
- Nếu $n = 4k + 2$ thì $B = k + 1 + k + 1 + 2k + 1 = 4k + 3 = n + 1$.
- Nếu $n = 4k + 3$ thì $B = k + 1 + k + 2 + 2k + 1 = 4k + 4 = n + 1$.

Vậy $B = n + 1$. Do đó $A = n + 1 + n^2 + 3n - 1 = n(n + 4)$. *(Lưu ý bản in ghi $n(n+1)$ ở dòng cuối nhưng tính đúng $A = n(n+4)$ đều chia hết cho $n$ và $n=1 \Rightarrow A=5$).*

Do đó $A \vdots n$. Để $A$ là số nguyên tố thì điều kiện cần là $n = 1$. Nếu $n = 1$ thì $A = 5$ là số nguyên tố. Vậy $n = 1$ là đáp số của bài toán. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Hà Nam, Phú Thọ, Thanh Hóa, Nghệ An, Gia Lai, TP. Hồ Chí Minh, Bến Tre. *(Đặng Hùng Thắng)*

### Bài T10/431
*Cho hàm số $y = a\sin(x + 2013) + \cos 2014x$, trong đó $a$ là số thực cho trước. Gọi $M, m$ lần lượt là giá trị lớn nhất, giá trị nhỏ nhất của hàm số trên $\mathbb{R}$. Chứng minh rằng $M^2 + m^2 \ge 2$.*

**Lời giải.** Lần lượt xét hàm số tại các điểm $x = 0, \; x = \pi, \; x = \dfrac{\pi}{2}$ và $x = -\dfrac{\pi}{2}$, ta có:

$f(0) = 1 + a\sin 2013, \; f(\pi) = 1 - a\sin 2013$. Do đó $f(0) + f(\pi) = 2$ và $\max\{f(0), f(\pi)\} \ge 1$, nên $M \ge \max\{f(0), f(\pi)\} \ge 1$. Suy ra $M^2 \ge 1$ $(1)$.

Tương tự, ta có $f\left(\dfrac{\pi}{2}\right) = -1 + a\cos 2013, \; f\left(-\dfrac{\pi}{2}\right) = -1 - a\cos 2013$. Do đó $f\left(\dfrac{\pi}{2}\right) + f\left(-\dfrac{\pi}{2}\right) = -2$ và $\min\left\{f\left(\dfrac{\pi}{2}\right), f\left(-\dfrac{\pi}{2}\right)\right\} \le -1$ nên $m \le -1$. Suy ra $m^2 \ge 1$ $(2)$.

Từ $(1)$ và $(2)$ ta thu được $M^2 + m^2 \ge 2$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng ở Hưng Yên, Hà Nội, Hòa Bình, Thanh Hóa, Phú Yên, Bình Định, Long An. *(Nguyễn Văn Mậu)*

### Bài T11/431
*Cho dãy số $(a_n)$ xác định bởi $a_1 = \dfrac{1}{2}$ và $a_{n+1} = \dfrac{a_n^2}{a_n^2 - a_n + 1}, \; n = 1, 2, \dots$*

a) *Chứng minh dãy số $(a_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*
b) *Đặt $b_n = a_1 + a_2 + \dots + a_n$ với mỗi số nguyên dương $n$. Tìm phần nguyên $[b_n]$ và giới hạn $\lim_{n \to +\infty} b_n$.*

**Lời giải.**

a) Ta có $a_n^2 - a_n + 1 = \left(a_n - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0 \Rightarrow a_n > 0, \; \forall n \ge 1$. Mặt khác

$$a_{n+1} - a_n = \frac{a_n^2}{a_n^2 - a_n + 1} - a_n = -\frac{a_n(a_n - 1)^2}{a_n^2 - a_n + 1} \le 0. \tag{1}$$

Do đó chứng minh bằng quy nạp theo $n$ ta có $0 < a_n < a_{n-1} < \dots < a_1 = \dfrac{1}{2}$.

Như vậy $(a_n)$ là dãy số giảm bị chặn dưới bởi $0$, suy ra tồn tại $\lim_{n \to +\infty} a_n = a$. Do đó từ $(1)$ suy ra $a(a - 1)^2 = 0 \Rightarrow a = 0$ (vì $0 \le a < \dfrac{1}{2}$). Vậy $\lim_{n \to \infty} a_n = 0$.

b) Ta có

$$a_{n+1} - 1 = \frac{a_n^2}{a_n^2 - a_n + 1} - 1 = \frac{a_n - 1}{a_n(a_n - 1) + 1} \Rightarrow \frac{1}{a_{n+1} - 1} = a_n + \frac{1}{a_n - 1} \Rightarrow a_n = \frac{1}{a_{n+1} - 1} - \frac{1}{a_n - 1}, \quad \forall n \ge 1.$$

Do đó

$$b_n = \sum_{i=1}^n a_i = \sum_{i=1}^n \left(\frac{1}{a_{i+1} - 1} - \frac{1}{a_i - 1}\right) = \frac{1}{a_{n+1} - 1} - \frac{1}{a_1 - 1} = 2 - \frac{1}{1 - a_{n+1}}.$$

Chú ý $0 < a_{n+1} < \dfrac{1}{2} \Rightarrow 2 > \dfrac{1}{1 - a_{n+1}} > 1 \Rightarrow 1 > b_n > 0 \Rightarrow [b_n] = 0$ và $\lim_{n \to +\infty} a_n = 0 \Rightarrow \lim_{n \to +\infty} b_n = 2 - 1 = 1$. $\blacksquare$

*Nhận xét.* Hoan nghênh các bạn lớp 10 ở Hà Nội, Nghệ An, Quảng Bình, Bến Tre, Bình Định, Tiền Giang có lời giải đúng. *(Nguyễn Minh Đức)*

### Bài T12/431
*Cho bốn điểm $A, B, C$ và $D$ cùng nằm trên một đường tròn $(ABC)$. $M$ là một điểm không nằm trên đường tròn này. Gọi $T_i$ là các tam giác có $3$ đỉnh là $3$ trong $4$ điểm đã cho, trừ điểm $i$ ($i = A, B, C, D$). Gọi $H_i$ theo thứ tự là tam giác có $3$ đỉnh là hình chiếu vuông góc của $M$ xuống các cạnh (hoặc cạnh kéo dài) của tam giác $T_i$ ($i = A, B, C, D$). Chứng minh rằng:*

1) *Tâm đường tròn ngoại tiếp các tam giác $H_i$ ($i = A, B, C, D$) cùng nằm trên một đường tròn tâm $O'$.*
2) *Khi chỉ $D$ thay đổi trên đường tròn $(ABC)$ thì tâm $O'$ nằm trên một đường tròn cố định.*

**Lời giải.**

1) Gọi $X, Y, Z, T, U, V$ theo thứ tự là hình chiếu của $M$ trên các đường thẳng $AB, CD, AC, DB, AD, BC$; $(O_a), (O_b), (O_c), (O_d)$ là đường tròn ngoại tiếp các tam giác $H_A, H_B, H_C, H_D$; $A', B', C', D'$ theo thứ tự là trung điểm của $MA, MB, MC, MD$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/431">
  <figcaption>Hình vẽ Bài T12/431</figcaption>
</figure>

Rõ ràng $H_A, H_B, H_C, H_D$ theo thứ tự là các tam giác $YTV, UZY, XTU, VZX$.

Dễ thấy các bộ năm điểm $(A, M, X, Z, U)$; $(B, M, V, T, X)$; $(C, M, V, Z, Y)$; $(D, M, U, T, Y)$ cùng thuộc một đường tròn và các đường tròn đó theo thứ tự có tâm là $A', B', C', D'$ $(1)$.

Gọi $N$ là giao điểm thứ hai của $(O_a), (O_b)$, chú ý tới $(1)$, ta có

$$(NT, NU) \equiv (NT, NY) + (NY, NU) \equiv (VT, VY) + (ZY, ZU) \equiv (VT, VM) + (VM, VY) + (ZY, ZM) + (ZM, ZU)$$

$$\equiv (XT, XM) + (ZM, ZY) + (ZY, ZM) + (XM, XU) \equiv (XT, XU) \pmod{\pi}.$$

Do đó $N$ thuộc $(O_c)$. Tương tự $N$ thuộc $(O_d)$. Vậy $(O_a), (O_b), (O_c), (O_d)$ cùng đi qua $N$.

Nói cách khác, các bộ bốn điểm $(N, Y, T, V)$; $(N, U, Z, Y)$; $(N, X, T, U)$; $(N, V, Z, X)$ cùng thuộc một đường tròn và các đường tròn đó theo thứ tự có tâm là $O_a, O_b, O_c, O_d$ $(2)$.

Suy ra $O_a O_c, O_a O_d, O_b O_c, O_b O_d$ theo thứ tự vuông góc với $NT, NV, NU, NZ$.

Kết hợp với $(1)$ và $(2)$, chú ý rằng $A, B, C, D$ cùng thuộc một đường tròn, ta có

$$(O_a O_c, O_a O_d) - (O_b O_c, O_b O_d) \equiv (NT, NV) - (NU, NZ) \equiv (YT, YV) - (YU, YZ) \equiv (YT, YU) - (YV, YZ)$$

$$\equiv (DT, DU) - (CV, CZ) \equiv (DB, DA) - (CB, CA) \equiv 0 \pmod{\pi}.$$

Điều đó có nghĩa là $O_a, O_b, O_c, O_d$ cùng thuộc một đường tròn (tâm $O'$) $(3)$.

2) Gọi $O_1, O_2, O_3$ theo thứ tự là tâm các đường tròn $(O_d B' C'), (O_d C' A'), (O_d A' B')$, chú ý tới $(1)$ và $(2)$, ta có $O_a B' \perp VT, \; O_a C' \perp VY, \; O_d B' \perp VX, \; O_d C' \perp VZ$.

Kết hợp với $(1)$, chú ý rằng $A, B, C, D$ cùng thuộc một đường tròn, ta có

$$(O_a B', O_a C') - (O_d B', O_d C') \equiv (VT, VX) - (VY, VX) \equiv (BT, BX) - (CY, CX) \equiv (BD, BA) - (CD, CA) \equiv 0 \pmod{\pi}.$$

Do đó $O_a$ thuộc đường tròn $(O_d B' C')$. Tương tự $O_b, O_c$ theo thứ tự thuộc các đường tròn $(O_d C' A'), (O_d A' B')$.

Vậy các bộ bốn điểm $(B', C', O_d, O_a)$; $(C', A', O_d, O_b)$; $(A', B', O_d, O_c)$ cùng thuộc một đường tròn và các đường tròn đó theo thứ tự có tâm là $O_1, O_2, O_3$ $(4)$.

Từ $(1)$ và $(2)$ suy ra $VZ \perp C' O_d, \; O_1 O_2 \perp C' O_d$; $VX \perp B' O_d, \; O_1 O_3 \perp B' O_d$. Do đó $VZ \parallel O_1 O_2; \; VX \parallel O_1 O_3$.

Từ $(2), (3)$ và $(4)$ suy ra $NZ \perp O_b O_d, \; O' O_2 \perp O_b O_d$; $NX \perp O_c O_d, \; O' O_3 \perp O_c O_d$. Do đó $NZ \parallel O' O_2, \; NX \parallel O' O_3$.

Từ $(2)$ có $(O_1 O_2, O_1 O_3) \equiv (VZ, VX) \equiv (NZ, NX) \equiv (O' O_2, O' O_3) \pmod{\pi}$.

Do đó $O'$ thuộc đường tròn cố định $(O_1 O_2 O_3)$. $\blacksquare$

*Nhận xét.* Bài toán này khó, Tòa soạn chỉ nhận được lời giải của bạn Nguyễn Trung Hiếu (11T1, THPT chuyên Hưng Yên). Không cần giả thiết $A, B, C, D$ cùng thuộc một đường tròn, các đường $(O_a), (O_b), (O_c), (O_d)$ vẫn cùng đi qua một điểm (xem bài T12/404, TH&amp;TT Số 404, tháng 2 năm 2011). *(Nguyễn Minh Hà)*

### Bài L1/431
*Dưới pit tông trong một xi lanh có một mol khí hêli. Người ta đốt nóng chậm khí, khi đó thể tích của khí tăng nhưng tần số va chạm của các nguyên tử vào đáy bình không đổi. Tìm nhiệt dung của khí trong quá trình đó.*

**Lời giải.** Tần số va chạm của các nguyên tử với đáy bình phụ thuộc vào vận tốc trung bình $v$ của các nguyên tử và mật độ nguyên tử khí $n$. Mà $v \approx \sqrt{T}$, còn $n = \dfrac{N}{V}$, trong đó $N$ là số nguyên tử khí. Do tần số va chạm của nguyên tử khí với đáy bình là không đổi nên $\dfrac{\sqrt{T}}{V} = \text{const}$, hay $T = aV^2$ với $a$ là hằng số.

Áp dụng nguyên lí I nhiệt động lực học: $\mathrm{d}Q = \mathrm{d}A + \mathrm{d}U = p\mathrm{d}V + C_V\mathrm{d}T$.

Theo phương trình trạng thái của khí lí tưởng $pV = RT \Rightarrow p = aRV$. Mặt khác $\mathrm{d}T = 2aV\mathrm{d}V$ nên

$$\mathrm{d}Q = aV \cdot \frac{R\mathrm{d}T}{2aV} + C_V\mathrm{d}T$$

suy ra $C = \dfrac{\mathrm{d}Q}{\mathrm{d}T} = \dfrac{R}{2} + C_V = \dfrac{R}{2} + \dfrac{3}{2}R = 2R$.

Vậy nhiệt dung của khí là $C = 2R$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn ở Thái Nguyên, Nghệ An, Đăk Lăk. *(Nguyễn Xuân Quang)*

### Bài L2/431
*Một vật chịu tác động đồng thời của hai lực $\vec{F}_1$ và $\vec{F}_2$ không đổi có độ lớn bằng nhau $F_1 = F_2 = 0,4\text{N}$ và đang chuyển động tròn đều với vận tốc dài $v_0 = 2\text{m/s}$, bán kính quỹ đạo $R = 1\text{m}$. Nếu tại một thời điểm nào đó ta ngừng tác dụng lực $\vec{F}_1$ thì sau thời điểm đó $4\text{s}$ vật có tốc độ bằng bao nhiêu? Biết vật có khối lượng $m = 0,1\text{kg}$.*

**Lời giải.** Do vật chuyển động tròn đều nên vật chịu tác dụng của hợp lực hướng vào tâm quỹ đạo và có độ lớn $F = \dfrac{mv^2}{R} = 0,4\text{ (N)}$.

Theo đầu bài $|\vec{F}_1| = |\vec{F}_2| = |\vec{F}| \Rightarrow (\vec{F}_1, \vec{F}_2) = 120^\circ; \; (\vec{F}_1, \vec{F}) = 60^\circ, \; (\vec{F}_2, \vec{F}) = 60^\circ$.

Chọn hệ trục tọa độ $Oxy$ có gốc $O$ là vị trí của vật lúc ngừng tác dụng lực $\vec{F}_1$, trục $Ox$ theo chiều $\vec{v}_0$, trục $Oy$ theo hướng của hợp lực $\vec{F}$ (Hình vẽ). Tại thời điểm $t = 0$ là lúc ngừng tác dụng của lực $\vec{F}_1$. Ta thấy sẽ xảy ra hai trường hợp:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-10-l2.svg' | relative_url }}" alt="Hình vẽ Bài L2/431">
  <figcaption>Hình vẽ Bài L2/431</figcaption>
</figure>

1) Trường hợp $(\vec{v}_0, \vec{F}_2) = 30^\circ$. Ta có

$$a_x = \frac{F_{2x}}{m} = \frac{F_2 \cos 30^\circ}{m} = 2\sqrt{3}\text{ m/s}^2 \Rightarrow v_x = v_{0x} + a_x t = 2 + 2\sqrt{3}t\text{ (m/s)}.$$

$$a_y = \frac{F_{2y}}{m} = \frac{F_2 \sin 30^\circ}{m} = 2\text{ m/s}^2 \Rightarrow v_y = v_{0y} + a_y t = 2t\text{ (m/s)}.$$

Tốc độ của vật tại thời điểm $t = 4\text{s}$ là $v = \sqrt{v_x^2 + v_y^2} = \sqrt{(2 + 8\sqrt{3})^2 + 8^2} \approx 17,8\text{ (m/s)}$.

2) Trường hợp $(\vec{v}_0, \vec{F}_2) = 120^\circ$. Ta có

$$a_x = \frac{F_{2x}}{m} = \frac{-F_2 \cos 30^\circ}{m} = -2\sqrt{3}\text{ (m/s}^2) \Rightarrow v_x = 2 - 2\sqrt{3}t\text{ (m/s)}, \qquad a_y = 2\text{ (m/s}^2) \Rightarrow v_y = 2t\text{ (m/s)}.$$

Tốc độ của vật tại thời điểm $t = 4\text{s}$ là $v = \sqrt{v_x^2 + v_y^2} = \sqrt{(2 - 8\sqrt{3})^2 + 8^2} \approx 14,3\text{ (m/s)}$. $\blacksquare$

*Nhận xét.* Tuyên dương bạn Bùi Vũ Hoàn (10 Lí, THPT chuyên Lê Khiết, Quảng Ngãi) có lời giải đúng cho cả hai trường hợp. *(Đặng Thanh Hải)*
