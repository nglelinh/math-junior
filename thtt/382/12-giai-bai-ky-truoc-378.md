---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 378)"
slug: "12-giai-bai-ky-truoc-378"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 382
month: "04"
year: 2009
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/382/12-giai-bai-ky-truoc-378/
---

### Bài T1/378

*Tìm số tự nhiên $a$ sao cho $a + 593$ và $a - 159$ đều là số chính phương.*

**Lời giải.** Giả sử $a + 593 = m^2$ và $a - 159 = n^2$ ($m, n \in \mathbb{N}$, $m > n$). Từ đó

$$m^2 - n^2 = 752 \iff (m - n)(m + n) = 1 \cdot 752 = 2 \cdot 376 = 4 \cdot 188 = 8 \cdot 94 = 16 \cdot 47.$$

Do $(m - n) + (m + n) = 2m$ chẵn nên $m - n$ và $m + n$ cùng tính chẵn lẻ, suy ra có 3 trường hợp:

1. $m - n = 2, m + n = 376 \Rightarrow m = 189, n = 187 \Rightarrow a = 35128$.
2. $m - n = 4, m + n = 188 \Rightarrow m = 96, n = 92 \Rightarrow a = 8623$.
3. $m - n = 8, m + n = 94 \Rightarrow m = 51, n = 43 \Rightarrow a = 2008$.

Vậy $a \in \{35128;\; 8623;\; 2008\}$. $\square$

*(Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Bắc Ninh, Hà Nội, Hòa Bình, Nghệ An, Hà Tĩnh.)* — **Việt Hải**

---

### Bài T2/378

*Cho tam giác $ABC$ vuông tại $A$ với $\widehat{ACB} = 15^\circ$. Đặt $BC = a, AC = b, AB = c$. Chứng minh rằng $a^2 = 4bc$.*

**Lời giải.**

**Cách 1.** Trên cạnh $AC$ lấy điểm $D$ sao cho $\widehat{CBD} = 15^\circ$ (Hình 1). Khi đó $\widehat{ABD} = 60^\circ$. Tam giác $ABD$ vuông tại $A$ có $\widehat{ABD} = 60^\circ$ nên $BD = 2AB = 2c$ và $AD = c\sqrt{3}$. Do $\triangle BCD$ cân tại $D$ nên $DC = BD = 2c$, suy ra $b = AC = (2 + \sqrt{3})c$. Theo định lí Pythagore:

$$a^2 = b^2 + c^2 = (2 + \sqrt{3})^2 c^2 + c^2 = 4(2 + \sqrt{3})c^2 = 4bc. \quad \square$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-t2-hinh-1.svg' | relative_url }}" alt="Hình 1 Bài T2/378 — Cách 1 lấy điểm D trên AC">
  <figcaption>Hình 1 (Bài T2/378)</figcaption>
</figure>

**Cách 2.** Kẻ đường cao $AH = h$ và gọi $M$ là trung điểm $BC$ (Hình 2). Ta có $\triangle AMC$ cân tại $M$ nên $\widehat{AMH} = 2\widehat{ACM} = 30^\circ$. Tam giác vuông $AHM$ cho $h = \dfrac{1}{2}AM = \dfrac{1}{2}MC = \dfrac{a}{4} \Rightarrow a^2 = 4ah$. Lại có $2S_{ABC} = bc = ah$, suy ra $a^2 = 4bc$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-t2-hinh-2.svg' | relative_url }}" alt="Hình 2 Bài T2/378 — Cách 2 kẻ đường cao AH và trung tuyến AM">
  <figcaption>Hình 2 (Bài T2/378)</figcaption>
</figure>

*(Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Hải Dương, Hà Nội, Bắc Ninh, Nam Định, Hà Tĩnh, Nghệ An, Quảng Trị, Quảng Ngãi.)* — **Nguyễn Thanh Hồng**

---

### Bài T3/378

*Tìm tất cả các số nguyên $x, y, z, t$ thỏa mãn điều kiện $x^{2008} + y^{2008} + z^{2008} = 2007 t^{2008}$ $(1)$.*

**Lời giải.** Nhận xét: nếu $n$ chẵn thì $n^4 \vdots 8$; nếu $n$ lẻ thì $n^4 \equiv 1 \pmod 8$. Giả sử $(1)$ có nghiệm nguyên $(x_0; y_0; z_0; t_0)$, viết lại thành

$$x_0^{2008} + y_0^{2008} + z_0^{2008} + t_0^{2008} = 2008 t_0^{2008}. \qquad (2)$$

Vì vế phải chia hết cho $8$, nên bốn số $x_0, y_0, z_0, t_0$ không thể có $1, 2, 3$ hoặc $4$ số lẻ (nếu có $1, 2, 3, 4$ số lẻ thì vế trái chia $8$ dư $1, 2, 3, 4$). Vậy cả bốn số đều chẵn. Đặt $x_0 = 2x_1, y_0 = 2y_1, z_0 = 2z_1, t_0 = 2t_1$, chia hai vế cho $2^{2008}$ thấy $(x_1; y_1; z_1; t_1)$ cũng là nghiệm. Bằng quy nạp, $\left(\dfrac{x_0}{2^n}; \dfrac{y_0}{2^n}; \dfrac{z_0}{2^n}; \dfrac{t_0}{2^n}\right)$ nguyên với mọi $n \in \mathbb{N}$, suy ra $(x_0; y_0; z_0; t_0) = (0; 0; 0; 0)$.

Vậy phương trình có nghiệm duy nhất $(x; y; z; t) = (0; 0; 0; 0)$. $\square$

*(Tuyên dương các bạn đến từ Bắc Ninh, Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Trị.)* — **Trần Hữu Nam**

---

### Bài T4/378

*Chứng minh rằng $\left(\dfrac{4}{a^2 + b^2} + 1\right)\left(\dfrac{4}{b^2 + c^2} + 1\right)\left(\dfrac{4}{c^2 + a^2} + 1\right) \ge 3(a + b + c)^2$ $(*)$, trong đó $a, b, c$ là các số dương thỏa mãn $a^2 + b^2 + c^2 = 3$.*

**Lời giải.** BĐT $(*)$ tương đương $\left(\dfrac{4}{3 - c^2} + 1\right)\left(\dfrac{4}{3 - a^2} + 1\right)\left(\dfrac{4}{3 - b^2} + 1\right) \ge 3(a + b + c)^2$. Áp dụng BĐT Cauchy cho hai số dương:

$$\frac{4}{3 - a^2} + (3 - a^2) \ge 4 \implies \frac{4}{3 - a^2} + 1 \ge a^2 + 2.$$

Tương tự cho $b, c$, suy ra vế trái $(*) \ge (a^2 + 2)(b^2 + 2)(c^2 + 2)$ $(1)$. Lại áp dụng BĐT Bunyakovsky:

$$(a^2 + 2)(b^2 + 2) = (a^2 + 1)(b^2 + 1) + a^2 + b^2 + 3 \ge (a + b)^2 + \frac{1}{2}(a + b)^2 + 3 = \frac{3}{2}\bigl((a + b)^2 + 2\bigr).$$

Suy ra

$$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge \frac{3}{2}\bigl((a + b)^2 + 2\bigr)(2 + c^2) \ge \frac{3}{2}\bigl(\sqrt{2}(a + b) + \sqrt{2}c\bigr)^2 = 3(a + b + c)^2. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra đpcm. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

**Nhận xét.** Bạn *Vũ Ngọc Cương* (THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa) đã tổng quát cho $a^2 + b^2 + c^2 = k > 0$ với vế phải $\dfrac{9}{k}(a + b + c)^2$. *(Tuyên dương các bạn đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Nghệ An, Thanh Hóa, Hà Tĩnh, Nam Định, Thái Bình, Phú Thọ, Bình Định, Đồng Nai, Bình Phước, Đà Nẵng, Đăk Lăk.)* — **Phạm Thị Bạch Ngọc**

---

### Bài T5/378

*Trên cạnh $BC$ của tam giác nhọn $ABC$ lấy điểm $D$ khác $B$ và $C$. Chứng minh rằng điểm $A$ và tâm các đường tròn ngoại tiếp các tam giác $ABD, ACD, ABC$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-t5-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T5/378 — Bốn điểm A, O1, O2, O3 cùng nằm trên một đường tròn">
  <figcaption>Hình vẽ Bài T5/378</figcaption>
</figure>

**Lời giải.** Gọi $O_1, O_2, O_3$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $ABC, ABD, ACD$.

- Nếu $\widehat{ADB} = 90^\circ$ thì $O_2, O_3$ là trung điểm $AB, AC$, khi đó $\widehat{AO_2 O_1} = \widehat{AO_3 O_1} = 90^\circ$ nên $AO_2 O_1 O_3$ nội tiếp.
- Giả sử $\widehat{ADB} < 90^\circ$. Gọi $E = AB \cap O_1 O_2$, $F = AC \cap O_1 O_3$. Ta có $O_1 O_2$ là trung trực $AB$ nên $\widehat{AO_2 E} = \dfrac{1}{2}\widehat{AO_2 B} = \widehat{ADB}$ $(1)$. Còn $\widehat{AO_3 O_1} = \dfrac{1}{2}\widehat{AO_3 C} = \dfrac{1}{2}\text{sđ}\widehat{ADC} = 180^\circ - \widehat{ADC} = \widehat{ADB}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\widehat{AO_2 E} = \widehat{AO_3 O_1}$, do đó tứ giác $AO_2 O_1 O_3$ nội tiếp. $\square$

*(Tuyên dương bạn Đặng Duy Hiển — Hà Nam đề xuất mở rộng bán kính nhỏ nhất khi $\widehat{ADB} = 90^\circ$, cùng các bạn đến từ Thái Nguyên, Vĩnh Phúc, Bắc Ninh, Hà Nội, Hà Nam, Thái Bình, Thanh Hóa, Nghệ An, Đăk Lăk, Quảng Ngãi, Phú Yên, Khánh Hòa, Quảng Trị, Bình Định.)* — **Nguyễn Xuân Bình**

---

### Bài T6/378

*Tìm hệ số của $x^2$ sau khi khai triển biểu thức $(\dots(((x - 2)^2 - 2)^2 - \dots - 2)^2 - 2)^2$, biết rằng trong biểu thức trên có $1004$ số $2$ và $2008$ dấu ngoặc.*

**Lời giải.** Với mỗi $k \in \mathbb{N}^*$, đặt $Q_k(x)$ là biểu thức có $k$ số $2$ và $2k$ dấu ngoặc. Dễ thấy $Q_k(0) = 4$, nên viết $Q_k(x) = P_k(x) + A_k x^2 + B_k x + 4$ (với $P_k(x)$ gồm các số hạng bậc $> 2$). Với $k > 1$:

$$Q_k(x) = \bigl(Q_{k-1}(x) - 2\bigr)^2 = \bigl(P_{k-1}(x) + A_{k-1}x^2 + B_{k-1}x + 2\bigr)^2 = P_k(x) + (4A_{k-1} + B_{k-1}^2)x^2 + 4B_{k-1}x + 4.$$

Suy ra $B_k = 4B_{k-1}$ và $A_k = B_{k-1}^2 + 4A_{k-1}$. Với $Q_1(x) = (x - 2)^2 = x^2 - 4x + 4$ có $A_1 = 1, B_1 = -4$, nên $B_{k-1} = -4^{k-1}$. Từ đó

$$A_k = B_{k-1}^2 + 4B_{k-2}^2 + \dots + 4^{k-2}B_1^2 + 4^{k-1}A_1 = 4^{2k-2} + 4^{2k-3} + \dots + 4^k + 4^{k-1} = \frac{4^{2k-1} - 4^{k-1}}{3}.$$

Thay $k = 1004$, hệ số của $x^2$ là $A_{1004} = \dfrac{4^{2007} - 4^{1003}}{3}$. $\square$

*(Tuyên dương các bạn đến từ Phú Thọ, Vĩnh Phúc, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Phú Yên, Bến Tre, Hậu Giang, Cà Mau.)* — **Nguyễn Anh Dũng**

---

### Bài T7/378

*Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{\sqrt{a_1 + 2008} + \sqrt{a_2 + 2008} + \dots + \sqrt{a_n + 2008}}{\sqrt{a_1} + \sqrt{a_2} + \dots + \sqrt{a_n}}$, trong đó $n \in \mathbb{N}^*$ và $a_1, \dots, a_n \ge 0$ thỏa mãn $a_1 + \dots + a_n = n$.*

**Lời giải.** Áp dụng BĐT Bunyakovsky cho $2009$ số:

$$2009(a_i + 2008) = (\underbrace{1 + \dots + 1}_{2009})(a_i + \underbrace{1 + \dots + 1}_{2008}) \ge (\sqrt{a_i} + 2008)^2 \implies \sqrt{a_i + 2008} \ge \frac{\sqrt{a_i} + 2008}{\sqrt{2009}}.$$

Cộng theo $i = 1, \dots, n$: $\sum \sqrt{a_i + 2008} \ge \dfrac{1}{\sqrt{2009}}\left(\sum \sqrt{a_i} + 2008n\right)$ $(1)$. Lại theo Bunyakovsky: $n^2 = n\sum a_i \ge \left(\sum \sqrt{a_i}\right)^2 \Rightarrow n \ge \sum \sqrt{a_i}$ $(2)$. Từ $(1)$ và $(2)$ suy ra

$$\sum_{i=1}^n \sqrt{a_i + 2008} \ge \frac{2009}{\sqrt{2009}}\sum_{i=1}^n \sqrt{a_i} = \sqrt{2009}\sum_{i=1}^n \sqrt{a_i} \implies P \ge \sqrt{2009}.$$

Đẳng thức xảy ra khi $a_1 = \dots = a_n = 1$. Vậy $\min P = \sqrt{2009}$. $\square$

*(Tuyên dương các bạn THCS giải tốt đến từ Phú Thọ, Hà Nội, Vĩnh Phúc, Nghệ An, Quảng Trị, Bình Định, TP. Hồ Chí Minh.)* — **Nguyễn Minh Đức**

---

### Bài T8/378

*Cho đường tròn $(O)$ đường kính $AB$ cố định. Một đường thẳng $\Delta$ tiếp xúc với $(O)$ tại $A$. Gọi $M \in (O)$ ($M \neq A, B$). Tiếp tuyến của $(O)$ tại $M$ cắt $\Delta$ tại $C$. Xét đường tròn $(I)$ đi qua $M$ và tiếp xúc với $\Delta$ tại $C$, đường kính $CD$. Chứng minh rằng:*
1) *Tam giác $DOC$ cân;*
2) *Đường thẳng đi qua $D$ vuông góc với $BC$ luôn đi qua một điểm cố định khi $M$ di động trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-t8-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T8/378 — Đường tròn (O) đường kính AB và đường tròn (I) đường kính CD">
  <figcaption>Hình vẽ Bài T8/378</figcaption>
</figure>

**Lời giải.**

1) Vì $CM$ là tiếp tuyến của $(O)$ và $M \in (I)$ nên $\widehat{CMD} = \widehat{CMO} = 90^\circ$, do đó $D, M, O$ thẳng hàng. Vì $CA, CM$ là tiếp tuyến của $(O)$ nên $\widehat{MOC} = \widehat{AOC}$, mà $\widehat{AOC} = \widehat{DCO}$ (do $AB \parallel CD$), suy ra $\widehat{DOC} = \widehat{DCO}$ hay $\triangle DOC$ cân tại $D$.

2) **Cách 1** *(Nguyễn Thông Thắng, Nghệ An).* Gọi $F$ là trung điểm $AO$, $J$ là trung điểm $CO$, $E = DF \cap BC$. Do $DJ \perp CO$ và $JF \perp AO$ nên $\widehat{DJF} = \widehat{COB}$ $(1)$. Lại có $\triangle DJO \sim \triangle JFO$ (g.g) $\Rightarrow \dfrac{DJ}{JF} = \dfrac{JO}{FO} = \dfrac{CO}{AO} = \dfrac{CO}{OB}$ $(2)$. Từ $(1), (2)$ suy ra $\triangle DJF \sim \triangle COB$, dẫn đến $\widehat{JDE} = \widehat{JCE}$, suy ra $CDEJ$ nội tiếp $(I)$, nên $\widehat{CED} = 90^\circ$ hay $DF \perp BC$. Vậy đường thẳng luôn qua điểm cố định $F$ (trung điểm $OA$).

**Cách 2** *(Tạ Minh Hoằng, Hưng Yên).* Với $F$ là trung điểm $AO$ và $AB = 2R$:

$$\overrightarrow{DF} \cdot \overrightarrow{CB} = (\overrightarrow{DO} + \overrightarrow{OF})(\overrightarrow{CA} + \overrightarrow{AB}) = CA^2 + 2\overrightarrow{OD}\cdot\overrightarrow{OA} - R^2 = CA^2 - R^2 + (OD^2 + OA^2 - AD^2) = OD^2 - CD^2 = 0.$$

Vậy $DF \perp BC$. $\square$

*(Tuyên dương các bạn đến từ Đăk Lăk, Yên Bái, Bắc Ninh, Bắc Giang, Vĩnh Phúc, Hà Nội, Hà Nam, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Quảng Ngãi, Hậu Giang, Đà Nẵng, Bến Tre.)* — **Phan Thị Minh Nguyệt**

---

### Bài T9/378

*Hỏi có tồn tại hay không dãy hữu hạn các số nguyên dương $a_{2003} > a_{2002} > \dots > a_2 > a_1 = 2003$ thỏa mãn đồng thời:*
1) *Bất kì số nguyên nào thuộc $(2003; a_{2003})$ không thuộc dãy đều là hợp số;*
2) *$A = \dfrac{2004}{a_1} + \dfrac{2004}{a_2} + \dots + \dfrac{2004}{a_{2003}}$ là số nguyên?*

**Lời giải.** Giả sử tồn tại dãy như vậy. Gọi $S = \{a_i \mid a_i \text{ nguyên tố}\}$. Vì $a_1 = 2003$ nguyên tố nên $S \neq \emptyset$; gọi $a_m$ là phần tử lớn nhất của $S$.

Ta chứng minh $a_k \not\vdots a_m$ với mọi $k \neq m$ $(1)$: với $k < m$ thì $a_k < a_m$ nên đúng; nếu có $k > m$ sao cho $a_k \vdots a_m$ thì $a_k \ge 2a_m$. Theo định lí Chebyshev (Bertrand), tồn tại số nguyên tố $q$ sao cho $a_m < q < 2a_m \le a_k$. Vì $a_m$ lớn nhất trong $S$ nên $q$ không thuộc dãy, suy ra theo điều kiện 1) thì $q$ là hợp số, mâu thuẫn.

Trở lại bài toán, ta có

$$A - \frac{2004}{a_m} = \sum_{k \neq m} \frac{2004}{a_k} \iff \frac{A a_m - 2004}{a_m} = \frac{M}{\prod_{k \neq m} a_k} \quad (M \in \mathbb{Z}).$$

Vì $a_m \ge 2003 > 2004/2$ là số nguyên tố nên $\gcd(A a_m - 2004, a_m) = \gcd(2004, a_m) = 1$, suy ra $\prod_{k \neq m} a_k \vdots a_m$, nên tồn tại $k \neq m$ để $a_k \vdots a_m$, mâu thuẫn với $(1)$. Vậy **không tồn tại** dãy như vậy. $\square$

*(Tuyên dương các bạn đến từ Hà Nội, Hải Dương, Nghệ An, Bắc Ninh, Bắc Giang, Đà Nẵng, Thừa Thiên – Huế, Bến Tre, Thanh Hóa.)* — **Đặng Hùng Thắng**

---

### Bài T10/378

*Tìm tất cả các hàm số $f, g, h$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x + y) = g(x) + h(y)$ $(1)$ với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** Cho $y = 0$ và $x = 0$ trong $(1)$ thu được $g(x) = f(x) - a$ (với $a = h(0)$) và $h(y) = f(y) - b$ (với $b = g(0)$). Thay vào $(1)$ được $f(x + y) = f(x) + f(y) - (a + b)$. Đặt $\varphi(t) = f(t) - (a + b)$, ta có phương trình hàm Cauchy $\varphi(x + y) = \varphi(x) + \varphi(y)$ liên tục trên $\mathbb{R}$, nên $\varphi(x) = cx$.

Vậy $f(x) = cx + a + b$, $g(x) = cx + b$, $h(x) = cx + a$ với $a, b, c \in \mathbb{R}$ tùy ý. $\square$

— **Nguyễn Văn Mậu**

---

### Bài T11/378

*Cho tam giác $ABC$ với trực tâm $H$ và đường tròn ngoại tiếp $(O; R)$. Chứng minh rằng*

$$3R - 2OH \le HA + HB + HC \le 3R + OH.$$

**Lời giải.** Gọi $G$ là trọng tâm $\triangle ABC$, ta có $3\overrightarrow{OG} = \overrightarrow{OH}$, nên $OH = 3OG < 3R$ $(2)$. Ngoài ra

$$HA^2 + HB^2 + HC^2 = (\overrightarrow{HO} + \overrightarrow{OA})^2 + (\overrightarrow{HO} + \overrightarrow{OB})^2 + (\overrightarrow{HO} + \overrightarrow{OC})^2 = 3HO^2 + 3R^2 + 2\overrightarrow{HO}\cdot 3\overrightarrow{OG} = HO^2 + 3R^2. \quad (3)$$

Từ $(2)$ và $(3)$:

$$(3R + OH)^2 = 9R^2 + 6R\cdot OH + OH^2 \ge 9R^2 + 2OH^2 + OH^2 = 3(3R^2 + OH^2) = 3(HA^2 + HB^2 + HC^2) \ge (HA + HB + HC)^2,$$

suy ra $HA + HB + HC \le 3R + OH$.

Mặt khác, từ $(3)$ suy ra trong ba số $HA, HB, HC$ có một số $\ge R$, giả sử $HA \ge R$. Lại có $HB \ge OB - OH = R - OH$ và $HC \ge OC - OH = R - OH$, cộng lại được $HA + HB + HC \ge 3R - 2OH$. Đẳng thức ở cả hai vế xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*(Tuyên dương các bạn đến từ Hà Nội, Thái Bình, Đồng Tháp, Hậu Giang, Vĩnh Long.)* — **Nguyễn Minh Hà**

---

### Bài T12/378

*Cho hình lập phương $ABCD.A_1 B_1 C_1 D_1$ cạnh $a$. Lấy điểm $N$ trên $AB_1$ và $M$ trên $BC_1$ sao cho $MN$ tạo với $(ABCD)$ góc $60^\circ$. Chứng minh rằng $MN \ge 2a(\sqrt{3} - \sqrt{2})$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-t12-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T12/378 — Hình lập phương ABCD.A1B1C1D1 và đoạn MN">
  <figcaption>Hình vẽ Bài T12/378</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Hữu Tú, 12 Toán 1, khối THPT chuyên ĐHSP Hà Nội).* Gọi $M', N'$ là hình chiếu vuông góc của $M, N$ lên $(ABCD)$, $P = MN \cap M'N'$. Khi đó $M' \in BC, N' \in AB$ và $\widehat{MPM'} = 60^\circ$. Giả sử $MM' < NN'$. Ta có $MM' = BM'$, $NN' = AN' = a - BN'$. Khi đó:

$$MN\sin 60^\circ = NN' - MM' = a - (BM' + BN') \quad (1); \qquad MN\cos 60^\circ = M'N' = \sqrt{BM'^2 + BN'^2} \quad (2).$$

Áp dụng BĐT Bunyakovsky:

$$MN(\sqrt{2}\cos 60^\circ + \sin 60^\circ) = \sqrt{2(BM'^2 + BN'^2)} + a - (BM' + BN') \ge (BM' + BN') + a - (BM' + BN') = a.$$

Do đó $MN \ge \dfrac{a}{\frac{\sqrt{2} + \sqrt{3}}{2}} = 2a(\sqrt{3} - \sqrt{2})$. Đẳng thức xảy ra khi và chỉ khi $BM' = BN' = \dfrac{a}{2 + \sqrt{6}}$, hay $BM = B_1 N = \dfrac{a}{\sqrt{2} + \sqrt{3}}$. $\square$

*(Tuyên dương các bạn đến từ Hà Nội, Vĩnh Phúc, Hải Dương, Hà Nam, Nghệ An, Thừa Thiên – Huế, Đăk Lăk, An Giang, TP. Hồ Chí Minh.)* — **Hồ Quang Vinh**

---

### Bài L1/378

*Một quả bóng đàn hồi rơi từ độ cao $h = 2{,}0\text{ m}$ xuống sàn ngang. Sau mỗi va chạm với sàn, bóng mất $19\%$ cơ năng. Sau thời gian bao lâu bóng dừng lại? Quãng đường đi được là bao nhiêu?*

**Lời giải.** Sau mỗi va chạm, cơ năng còn lại $k = 81\% = 0{,}81$, nên độ cao sau va chạm thứ $i$ là $h_i = k^i h$. Thời gian rơi ban đầu là $t_0 = \sqrt{\dfrac{2h}{g}}$, thời gian giữa va chạm thứ $i$ và $i+1$ là $t_i = 2\sqrt{\dfrac{2h_i}{g}} = 2\sqrt{\dfrac{2h}{g}}(\sqrt{k})^i$. Khi $n \to +\infty$ (vì $\sqrt{k} = 0{,}9 < 1$):

$$t = \sqrt{\frac{2h}{g}}\left(1 + 2\sum_{i=1}^{+\infty} (\sqrt{k})^i\right) = \sqrt{\frac{2h}{g}} \cdot \frac{1 + \sqrt{k}}{1 - \sqrt{k}} \approx 12\text{ s};$$

$$S = h + 2\sum_{i=1}^{+\infty} h k^i = h\cdot \frac{1 + k}{1 - k} \approx 19{,}1\text{ m}. \quad \square$$

*(Tuyên dương các bạn đến từ Thanh Hóa, Quảng Ngãi, Bắc Giang, Bắc Kạn, Vĩnh Phúc, Nghệ An.)* — **Nguyễn Văn Thuận**

---

### Bài L2/378

*Một khối trụ đặt trên mặt bàn ráp nằm ngang. Một tấm ván đặt tựa vào khối trụ và nghiêng so với mặt ngang góc $60^\circ$ (Hình 1). Biết khối lượng và chiều dài tấm ván lần lượt bằng khối lượng và đường kính khối trụ. Hệ số ma sát tại ba điểm tiếp xúc như nhau.*
a) *Chứng tỏ lực ma sát ở ba điểm tiếp xúc bằng nhau.*
b) *Tìm giá trị nhỏ nhất của hệ số ma sát để hệ cân bằng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-l2-hinh-1.svg' | relative_url }}" alt="Hình 1 Bài L2/378 — Khối trụ và tấm ván nghiêng 60 độ">
  <figcaption>Hình 1 (Bài L2/378)</figcaption>
</figure>

**Lời giải.**

a) Các lực tác dụng lên mỗi vật như Hình 2. Gọi $M$ là điểm tiếp xúc giữa thanh và trụ; $\triangle AMC$ đều. Xét cả hệ theo phương ngang có $F_1 = F_2$. Xét cân bằng mômen của trụ đối với tâm $O$ được $F = F_1$. Vậy $F = F_1 = F_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/12-l2-hinh-2.svg' | relative_url }}" alt="Hình 2 Bài L2/378 — Phân tích các lực tác dụng lên thanh và trụ">
  <figcaption>Hình 2 (Bài L2/378)</figcaption>
</figure>

b) Do phản lực pháp tuyến $N < N_1, N_2$, điều kiện cân bằng là $\mu \ge \dfrac{F}{N}$. Xét cân bằng của thanh theo phương ngang:

$$F\cos 60^\circ + F_2 = N\cos 30^\circ \implies \frac{3}{2}F = \frac{\sqrt{3}}{2}N \implies F = \frac{N}{\sqrt{3}}.$$

Do vậy $\mu \ge \dfrac{1}{\sqrt{3}}$. $\square$

*(Tuyên dương các bạn đến từ Thái Nguyên, Vĩnh Phúc, Nghệ An, Quảng Ngãi.)* — **Nguyễn Xuân Quang**
