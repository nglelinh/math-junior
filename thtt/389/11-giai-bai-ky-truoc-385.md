---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 385)"
slug: "11-giai-bai-ky-truoc-385"
section: "Giải bài kì trước"
author: "Ban Giải toán THTT (Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Phan Thị Minh Nguyệt, Nguyễn Anh Dũng, Nguyễn Văn Mậu, Hồ Quang Vinh, Nguyễn Xuân Quang, Nguyễn Văn Thuận)"
issue: 389
month: "11"
year: 2009
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/389/11-giai-bai-ky-truoc-385/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/385

*Kí hiệu $S(n)$ là tổng các chữ số của $n$. Tìm số nguyên dương $n$ sao cho*

$$S(n) = n^2 - 2009n + 11.$$

**Lời giải.** Với số nguyên dương $n$ bất kì viết trong hệ thập phân thì

$$n = a_m \cdot 10^m + a_{m-1} \cdot 10^{m-1} + \dots + a_1 \cdot 10 + a_0 \ge a_m + a_{m-1} + \dots + a_1 + a_0 = S(n).$$

Giả sử $S(n) = n^2 - 2009n + 11$ thì từ $S(n) \le n$ ta có

$$n^2 - 2009n + 11 \le n \Rightarrow n^2 + 11 \le 2010n \Rightarrow n + \frac{11}{n} \le 2010 \Rightarrow n < 2010. \qquad (1)$$

Mặt khác $S(n) > 0$ nên

$$n^2 - 2009n + 11 > 0 \Rightarrow n^2 + 11 > 2009n \Rightarrow n + \frac{11}{n} > 2009 \Rightarrow n \ge 2009. \qquad (2)$$

Từ $(1)$ và $(2)$ phải xảy ra $2009 \le n < 2010$.

Thử với $n = 2009$ ta thấy $2009^2 - 2009 \cdot 2009 + 11 = 11 = 2 + 9 = S(2009)$.

*Đáp số.* $n = 2009$. $\square$

*Nhận xét.* Nhiều bạn giải đến $(1)$ và $(2)$ đã kết luận ngay $n = 2009$ mà không thử xem $n = 2009$ có thỏa mãn đề bài hay không. Nhiều bạn chia ra hai trường hợp $n \le 2008$, $n \ge 2010$ và sử dụng $0 < S(n) < n$ để lập luận cũng dẫn đến kết quả. Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Sơn La, Hải Phòng, Ninh Bình, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Bình Định *(Việt Hải)*.

---

### Bài T2/385

*Trong hình vuông $ABCD$ lấy hai điểm $P, Q$ sao cho $BP$ song song với $DQ$ và $BP^2 + DQ^2 = PQ^2$. Hãy tính độ lớn góc $\widehat{PAQ}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-11-t2-385.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/385">
  <figcaption>Bài T2/385 — Dựng điểm $E$ sao cho $BE \perp BP$ và $BE = DQ$.</figcaption>
</figure>

**Lời giải.** Trên nửa mặt phẳng bờ $BC$ chứa $A$ lấy điểm $E$ sao cho $BE \perp BP$ và $BE = DQ$. Ta có

$$BP^2 + BE^2 = BP^2 + DQ^2 = PE^2 \quad (\text{giả thiết}), \quad \text{suy ra } PE = PQ. \qquad (1)$$

Gọi $F$ là giao điểm của $BP$ với $AD$, do $BP \parallel DQ$ suy ra $\widehat{ADQ} = \widehat{AFB}$.

Mà $\widehat{AFB} + \widehat{ABF} = 90^\circ = \widehat{PBA} + \widehat{ABE} \Rightarrow \widehat{ADQ} = \widehat{ABE}$.

Xét $\triangle ABE$ và $\triangle ADQ$ có $AB = AD$, $\widehat{ABE} = \widehat{ADQ}$, $BE = DQ$ nên $\triangle ABE = \triangle ADQ$ (c.g.c).

Suy ra

$$\begin{cases} AE = AQ & (2) \\ \widehat{BAE} = \widehat{DAQ} \Rightarrow \widehat{QAE} = 90^\circ. & (3) \end{cases}$$

Từ $(1)$ và $(2)$ suy ra $\triangle APQ = \triangle APE$ (c.c.c) $\Rightarrow \widehat{PAQ} = \widehat{PAE} \quad (4)$.

Từ $(3)$ và $(4)$ suy ra $\widehat{PAQ} = 45^\circ$. $\square$

*Nhận xét.* Tất cả các bạn tham gia gửi bài đều cho lời giải đúng với phương pháp vẽ thêm đường phụ; có nhiều bạn giải tốt ở Hải Dương và Nghệ An *(Nguyễn Xuân Bình)*.

---

### Bài T3/385

*So sánh $2008$ với tổng $S$ gồm $2009$ số hạng sau:*

$$S = \frac{2008 + 2007}{2009 + 2008} + \frac{2008^2 + 2007^2}{2009^2 + 2008^2} + \dots + \frac{2008^{2009} + 2007^{2009}}{2009^{2009} + 2008^{2009}}.$$

**Lời giải.** Với $n \in \mathbb{N}^*$, ta có

$$\frac{2008^n + 2007^n}{2009^n + 2008^n} - \frac{2008^n}{2009^n} = \frac{(2009 \cdot 2007)^n - 2008^{2n}}{2009^n(2009^n + 2008^n)} = \frac{(2008^2 - 1)^n - (2008^2)^n}{2009^n(2009^n + 2008^n)} < 0.$$

Do đó

$$\frac{2008^n + 2007^n}{2009^n + 2008^n} < \frac{2008^n}{2009^n} < \frac{2008}{2009}.$$

Vậy với $n = 1, 2, \dots, 2009$, ta có

$$S < \frac{2008}{2009} \cdot 2009 = 2008. \quad \square$$

*Nhận xét.* Nhiều bạn đã chứng minh rằng với $n \in \mathbb{N}^*$ thì $\dfrac{2008^n + 2007^n}{2009^n + 2008^n} < \dfrac{2008 + 2007}{2009 + 2008}$, từ đó dẫn đến $S < 2009 \cdot \dfrac{2008 + 2007}{2009 + 2008}$, và cũng dẫn đến $S < 2008$. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Nghệ An, Hà Tĩnh, Quảng Trị *(Trần Hữu Nam)*.

---

### Bài T4/385

*Cho ba số dương $a, b, c$ thỏa mãn $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{9}{1 - 2(ab + bc + ca)} + \frac{2}{abc}.$$

**Lời giải.** Theo giả thiết $a + b + c = 1$ ta có

$$P = \frac{9}{(a + b + c)^2 - 2(ab + bc + ca)} + \frac{2(a + b + c)}{ab + ac + bc} = \frac{9}{a^2 + b^2 + c^2} + 2\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right).$$

Sử dụng BĐT quen thuộc $\dfrac{x^2}{a} + \dfrac{y^2}{b} \ge \dfrac{(x + y)^2}{a + b} \; (*)$ trong đó $a, b$ là các số dương (đẳng thức xảy ra khi và chỉ khi $\dfrac{x}{a} = \dfrac{y}{b}$), (THTT số 328, 10/2004) ta có

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge \frac{4}{ab + bc} + \frac{1}{ca} \ge \frac{9}{ab + bc + ca}.$$

Vậy, lại sử dụng BĐT $(*)$ cho các số dương ta có

$$P \ge \frac{9}{a^2 + b^2 + c^2} + \frac{36}{2(ab + bc + ca)} \ge \frac{9^2}{(a + b + c)^2} = 81.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. Do đó giá trị nhỏ nhất của $P$ là $81$, đạt được khi và chỉ khi $a = b = c = \dfrac{1}{3}$. $\square$

*Nhận xét.* Đa số các bạn tham gia đều cho lời giải đúng. Bạn Đinh Uýt Nây (9B, THCS Lê Hữu Lập, Hậu Lộc, Thanh Hóa) đã nêu và giải bài toán tổng quát sau, xin dành cho bạn đọc:

*Cho $a, n \in \mathbb{N}^*$ và $n$ số thực dương $x_1, x_2, \dots, x_n$ thỏa mãn $x_1 + x_2 + \dots + x_n = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{n^2}{1 - a\left(\dfrac{x_1x_2\dots x_n}{x_1} + \dfrac{x_1x_2\dots x_n}{x_2} + \dots + \dfrac{x_1x_2\dots x_n}{x_n}\right)} + \frac{a}{x_1x_2\dots x_n}.$$

*(Đáp số: $\min P = (a + 1)^2 n^2$, đạt được khi $x_1 = x_2 = \dots = x_n = \dfrac{1}{n}$.)* Ngoài bạn Đinh Uýt Nây, nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh, Thái Bình, Quảng Trị, Quảng Ngãi, Thanh Hóa, Bình Phước có lời giải tốt *(Phạm Thị Bạch Ngọc)*.

---

### Bài T5/385

*Cho đường tròn $(\omega)$ và $B, C$ là hai điểm cố định trên đường tròn sao cho $BC$ không đi qua tâm của $(\omega)$. $A$ là điểm bất kì nằm trên cung lớn $BC$ ($A$ không trùng với $B$ và $C$). $M$ là điểm di động trên đoạn thẳng $BC$. Các đường thẳng qua $M$ lần lượt song song với $AB$ và $AC$ cắt các đường thẳng $AC$ và $AB$ tại $F$ và $E$ tương ứng. Khi $M$ thay đổi trên đoạn $BC$, với mỗi điểm $A$ ta đặt $x$ là độ dài ngắn nhất của đoạn $EF$. Xác định vị trí của $A$ và $M$ để $x$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-11-t5-385.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/385">
  <figcaption>Bài T5/385 — Dựng điểm $D$ đối xứng với $B$ qua $A$ để quy $EF$ về $AI$.</figcaption>
</figure>

**Lời giải.**

- *Với mỗi điểm $A$, ta đi xác định $x$.* Gọi $D$ là điểm đối xứng với $B$ qua $A$. Kéo dài $MF$ cắt $CD$ tại $I$ thì $F$ là trung điểm của $MI$. Mặt khác, $AEMF$ là hình bình hành nên $AE$ song song và bằng $FM$. Từ đó $AE$ song song và bằng $IF$ hay $AEFI$ là hình bình hành, suy ra $EF = AI$. Nếu gọi $I_0$ là hình chiếu của $A$ trên $CD$ thì $EF = AI \ge AI_0$. Dấu bằng xảy ra khi $M$ là giao điểm của $BC$ với đường thẳng qua $I_0$ và song song với $AB$ (lưu ý vì $BC$ không là đường kính của $(\omega)$ và $A$ thuộc cung lớn $\widehat{BC}$ nên góc $\widehat{BAC}$ nhọn, do đó góc $\widehat{CAD}$ tù, suy ra $I_0$ nằm trên đoạn $CD$, do đó $M$ nằm trên đoạn $BC$). Vậy $x = AI_0$.
- *Xác định vị trí của $A$ để $x = AI_0$ lớn nhất.* Gọi $B_0$ là hình chiếu của $B$ trên $CD$. Ta có
  $$x = AI_0 = \frac{1}{2}BB_0 \le \frac{1}{2}BC.$$
  Đẳng thức xảy ra khi $A$ là điểm chính giữa cung $BC$.
- *Kết luận:* $x$ đạt giá trị lớn nhất (bằng $\dfrac{1}{2}BC$) khi $A$ là điểm chính giữa cung lớn $BC$ và $M$ là trung điểm của đoạn $BC$. $\square$

*Nhận xét.* Bài toán này đi tìm "cực trị lồng trong cực trị" nên khá hay và khó. Có ít bạn tham gia giải bài này và rất tiếc không có bạn nào giải đúng *(Phan Thị Minh Nguyệt)*.

---

### Bài T6/385

*Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $A = \dfrac{y^2}{25} + \dfrac{t^2}{144}$ với $x, y, z, t$ thỏa mãn hệ phương trình*

$$\begin{cases} x^2 + y^2 + 2x + 4y - 20 = 0 \\ t^2 + z^2 - 2t - 143 = 0 \\ xt + yz - x + t + 2z - 61 \ge 0. \end{cases}$$

**Lời giải.** Hệ đã cho tương đương với

$$\begin{cases} (x + 1)^2 + (y + 2)^2 = 25 & (1) \\ (t - 1)^2 + z^2 = 144 & (2) \\ (x + 1)(t - 1) + z(y + 2) \ge 60. & (3) \end{cases}$$

Từ $(1)$ và $(2)$ suy ra tồn tại các góc $\alpha, \beta$ thỏa mãn

$$x + 1 = 5\cos\alpha, \; y + 2 = 5\sin\alpha, \; 0 \le \alpha < 2\pi; \qquad t - 1 = 12\cos\beta, \; z = 12\sin\beta, \; 0 \le \beta < 2\pi.$$

Thay vào BPT $(3)$ ta được

$$60\cos\alpha\cos\beta + 60\sin\alpha\sin\beta \ge 60 \Rightarrow \cos(\alpha - \beta) \ge 1.$$

Do đó $\cos(\alpha - \beta) = 1$, mà $0 \le \alpha, \beta < 2\pi \Rightarrow \alpha = \beta$.

Ta có

$$A = \frac{1}{25}(5\sin\alpha - 2)^2 + \frac{1}{144}(12\cos\alpha + 1)^2 = \frac{4201}{3600} - \frac{4}{5}\sin\alpha + \frac{1}{6}\cos\alpha.$$

Áp dụng bất đẳng thức Bunyacovski, ta có

$$\left(-\frac{4}{5}\sin\alpha + \frac{1}{6}\cos\alpha\right)^2 \le \frac{601}{900} \Rightarrow -\frac{\sqrt{601}}{30} \le -\frac{4}{5}\sin\alpha + \frac{1}{6}\cos\alpha \le \frac{\sqrt{601}}{30}$$

$$\Rightarrow \frac{4201}{3600} - \frac{\sqrt{601}}{30} \le A \le \frac{4201}{3600} + \frac{\sqrt{601}}{30}.$$

Đẳng thức xảy ra khi và chỉ khi $-\dfrac{5}{4}\sin\alpha = 6\cos\alpha \Leftrightarrow \cos\alpha = \pm\dfrac{5}{\sqrt{601}}$; $\sin\alpha = \mp\dfrac{24}{\sqrt{601}}$. Vậy:

- $\max A = \dfrac{4201}{3600} + \dfrac{\sqrt{601}}{30}$ khi $\cos\alpha = \dfrac{5}{\sqrt{601}}$, $\sin\alpha = -\dfrac{24}{\sqrt{601}}$;
- $\min A = \dfrac{4201}{3600} - \dfrac{\sqrt{601}}{30}$ khi $\cos\alpha = -\dfrac{5}{\sqrt{601}}$, $\sin\alpha = \dfrac{24}{\sqrt{601}}$.

Từ đó dễ dàng chỉ ra $(x, y, z, t)$ tương ứng với giá trị lớn nhất và nhỏ nhất của $A$. $\square$

*Nhận xét.* Rất nhiều bạn tham gia gửi lời giải và làm theo cách trên; các bạn có bài giải tốt đến từ Hải Dương, Quảng Ninh, Nghệ An, Hà Tĩnh, Phú Yên, Bình Định, Cần Thơ *(Nguyễn Anh Dũng)*.

---

### Bài T7/385

*Dãy số $(u_n)$ được xác định bởi: $u_0 = 9$, $u_1 = 161$ và $u_n = 18u_{n-1} - u_{n-2}$ với $n = 2, 3, \dots$. Chứng minh rằng $\dfrac{u_n^2 - 1}{5}$ là số chính phương với mọi số tự nhiên $n$.*

**Lời giải** *(theo đa số các bạn).* Nhận xét rằng mọi số hạng của dãy đã cho đều nguyên.

Với $n = 0$, ta có $\dfrac{u_0^2 - 1}{5} = \dfrac{9^2 - 1}{5} = 16 = 4^2$.

Với $n = 1$, ta có $\dfrac{u_1^2 - 1}{5} = \dfrac{161^2 - 1}{5} = 5184 = 72^2$.

Vậy bài toán đúng với $n = 0, 1$. Xét $n \ge 2$, ta có

$$u_n = 18u_{n-1} - u_{n-2} \Leftrightarrow u_n - 9u_{n-1} = 9u_{n-1} - u_{n-2}.$$

Từ đây suy ra $(u_n - 9u_{n-1})^2 = (9u_{n-1} - u_{n-2})^2$, hay

$$u_n^2 - 18u_nu_{n-1} = u_{n-2}^2 - 18u_{n-1}u_{n-2}. \qquad (1)$$

Lần lượt thay $n = 2, 3, \dots, n$ vào $(1)$ rồi cộng theo vế $n - 1$ đẳng thức thu được, ta có

$$u_n^2 + u_{n-1}^2 - 18u_nu_{n-1} = u_1^2 + u_0^2 - 18u_1u_0. \qquad (2)$$

Thay giá trị $u_0 = 9$, $u_1 = 161$ vào $(2)$ được $u_n^2 + u_{n-1}^2 - 18u_nu_{n-1} = -80$, hay

$$\frac{(9u_n - u_{n-1})^2}{80} = u_n^2 - 1.$$

Do các số hạng của dãy đều nguyên nên $(9u_n - u_{n-1})^2 \;\vdots\; 4^2 \cdot 5$ nên $9u_n - u_{n-1} \;\vdots\; 4 \cdot 5$ và vì vậy $9u_n - u_{n-1} = 20a$, $a \in \mathbb{Z}$. Suy ra $\dfrac{u_n^2 - 1}{5} = a^2$, đpcm. $\square$

*Nhận xét.* Ngoài cách giải trên, một số bạn còn sử dụng phương trình đặc trưng $\lambda^2 - 18\lambda + 1 = 0$ để viết dạng tường minh $u_n = \dfrac{1}{2}\bigl((9 + \sqrt{80})^{n+1} + (9 - \sqrt{80})^{n+1}\bigr)$, từ đó suy ra $\dfrac{u_n^2 - 1}{5} = \dfrac{1}{5}\cdot\dfrac{1}{4}\bigl((9 + \sqrt{80})^{n+1} - (9 - \sqrt{80})^{n+1}\bigr)^2$ và dùng khai triển nhị thức Newton để chứng minh *(Nguyễn Văn Mậu)*.

---

### Bài T8/385

*Cho tam giác $ABC$ và điểm $P$ bất kì nằm trong tam giác. Gọi $A', B', C'$ lần lượt là hình chiếu của $P$ xuống đoạn $BC, CA, AB$. Gọi $I$ và $r$ lần lượt là tâm và bán kính đường tròn nội tiếp tam giác $ABC$. Hãy tìm giá trị nhỏ nhất của biểu thức*

$$PA' + PB' + PC' + \frac{PI^2}{2r}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-11-t8-385.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/385">
  <figcaption>Bài T8/385 — Tam giác tiếp điểm $A_1B_1C_1$ và các hình chiếu $A', B', C'$ của $P$.</figcaption>
</figure>

**Lời giải.** Gọi $A_1, B_1$ và $C_1$ theo thứ tự là hình chiếu vuông góc của điểm $I$ lên $BC, CA$ và $AB$. Trong tam giác $A_1B_1C_1$ có

$$\widehat{B_1A_1C_1} = \frac{B + C}{2} < 90^\circ; \qquad \widehat{C_1B_1A_1} = \frac{A + C}{2} < 90^\circ; \qquad \widehat{A_1C_1B_1} = \frac{A + B}{2} < 90^\circ.$$

Suy ra tam giác $A_1B_1C_1$ nhọn, từ đó trực tâm $H$ của $\triangle A_1B_1C_1$ nằm trong $\triangle A_1B_1C_1$, nghĩa là $H$ nằm trong $\triangle ABC$. Cũng lưu ý rằng $I$ là tâm đường tròn ngoại tiếp $\triangle A_1B_1C_1$ nên $\overrightarrow{IA_1} + \overrightarrow{IB_1} + \overrightarrow{IC_1} = \overrightarrow{IH}$.

Đặt $T = PA' + PB' + PC' + \dfrac{PI^2}{2r}$. Từ công thức hình chiếu ta có

$$\begin{aligned}
T &= \frac{1}{r}\left(\overrightarrow{PA'}\cdot\overrightarrow{IA_1} + \overrightarrow{PB'}\cdot\overrightarrow{IB_1} + \overrightarrow{PC'}\cdot\overrightarrow{IC_1} + \frac{PI^2}{2}\right) \\
&= \frac{1}{r}\left(\overrightarrow{PA_1}\cdot\overrightarrow{IA_1} + \overrightarrow{PB_1}\cdot\overrightarrow{IB_1} + \overrightarrow{PC_1}\cdot\overrightarrow{IC_1} + \frac{PI^2}{2}\right) \\
&= \frac{1}{r}\left((\overrightarrow{PI} + \overrightarrow{IA_1})\cdot\overrightarrow{IA_1} + (\overrightarrow{PI} + \overrightarrow{IB_1})\cdot\overrightarrow{IB_1} + (\overrightarrow{PI} + \overrightarrow{IC_1})\cdot\overrightarrow{IC_1} + \frac{PI^2}{2}\right) \\
&= \frac{1}{r}\left((\overrightarrow{IA_1} + \overrightarrow{IB_1} + \overrightarrow{IC_1})\cdot\overrightarrow{PI} + 3r^2 + \frac{PI^2}{2}\right) \\
&= 3r + \frac{1}{2r}\left(IP^2 - 2\overrightarrow{IP}\cdot\overrightarrow{IH}\right) = 3r + \frac{1}{2r}(\overrightarrow{IP} - \overrightarrow{IH})^2 - \frac{IH^2}{2r} \ge 3r - \frac{IH^2}{2r}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{IP} = \overrightarrow{IH}$, hay $P$ trùng $H$ (thỏa mãn điều kiện $P$ nằm trong tam giác $ABC$). Vậy giá trị nhỏ nhất của biểu thức $T$ bằng $3r - \dfrac{IH^2}{2r}$, đạt được khi và chỉ khi $P$ là trực tâm tam giác $A_1B_1C_1$. $\square$

*Nhận xét.* Số lời giải gửi về Tòa soạn không nhiều; các bạn có lời giải đúng và gọn hơn cả đến từ Vĩnh Phúc, Bắc Ninh, Hải Dương, Hà Nam, Hà Tĩnh, Quảng Nam, Quảng Ngãi, Phú Yên, Bến Tre *(Hồ Quang Vinh)*.

---

### Bài L1/385

*Một chiếc vòng khối lượng $m = 30\text{ g}$ trượt không ma sát trên một thanh thẳng đứng. Vòng được buộc vào đầu một sợi dây nhẹ vắt qua một ròng rọc lí tưởng cố định ở khoảng cách $l = 0{,}8\text{ m}$ đến thanh. Đầu còn lại của dây buộc vào một trọng vật khối lượng $M = 50\text{ g}$. Ban đầu vòng được giữ ở cùng độ cao với ròng rọc (như hình vẽ). Thả nhẹ vòng, hãy xác định:*

1) *Quãng đường mà vòng đã trượt cho đến khi nó dừng lại lần thứ nhất.*
2) *Vận tốc của vòng khi nó đi qua vị trí cân bằng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-11-l1-385.svg' | relative_url }}" alt="Hình vẽ Bài L1/385">
  <figcaption>Bài L1/385 — Vòng $m$ trượt trên thanh thẳng đứng nối dây qua ròng rọc với trọng vật $M$.</figcaption>
</figure>

**Lời giải.**

1) Khi vận tốc của vòng bằng $0$ thì vận tốc của vật $M$ cũng bằng $0$. Theo định luật bảo toàn cơ năng thì độ tăng thế năng của vật $M$ bằng độ giảm thế năng của vòng. Khi vòng đi xuống được một đoạn $x$ thì vật $M$ đi lên một đoạn $h = \sqrt{l^2 + x^2} - l$. Ta có

$$Mgh = mgx \iff M\left(\sqrt{l^2 + x^2} - l\right) = mx \Rightarrow l^2 + x^2 = \left(\frac{m}{M}x + l\right)^2.$$

Thay số ta được $l^2 + x^2 = \dfrac{9}{25}x^2 + \dfrac{6}{5}xl + l^2 \Rightarrow x = \dfrac{15}{8}l = 1{,}5\text{ m}$.

2) Gọi lực căng dây là $T$. Tại vị trí cân bằng của vòng thì dây hợp với phương ngang góc $\theta$, ta có $T\sin\theta = mg$ và $T = Mg$, suy ra $\sin\theta = \dfrac{m}{M} = \dfrac{3}{5}$.

- Độ cao của vòng bị giảm một lượng: $h_1 = l\tan\theta = \dfrac{3}{4}l = 0{,}6\text{ m}$.
- Độ cao của vật tăng một lượng: $h_2 = \dfrac{l}{\cos\theta} - l = \dfrac{l}{4} = 0{,}2\text{ m}$.
- Độ giảm thế năng của hệ: $\Delta W_t = mgh_1 - Mgh_2. \qquad (1)$

Gọi $v_1$ và $v_2$ lần lượt là vận tốc của vật $M$ và vòng khi đi qua vị trí cân bằng. Do dây không giãn nên

$$v_1 = v_2\sin\theta = \frac{3v_2}{5}. \qquad (2)$$

Độ tăng động năng của hệ:

$$\Delta W_đ = \frac{1}{2}Mv_1^2 + \frac{1}{2}mv_2^2. \qquad (3)$$

Từ $(1), (2), (3)$ ta tìm được $v_2 = \sqrt{\dfrac{10}{3}}\text{ m/s}$. $\square$

*Nhận xét.* Các bạn có lời giải tốt đến từ Thái Nguyên và Nghệ An *(Nguyễn Xuân Quang)*.

---

### Bài L2/385

*Cho hai điện trở $R_1, R_2$, vôn kế $V$, ampe kế $A$ và một hiệu điện thế $U_{BC}$ không thay đổi. Lần lượt mắc các linh kiện điện trên theo ba sơ đồ như hình vẽ. Các số chỉ trên ampe kế $A$ và vôn kế $V$ là:*

- *Ở sơ đồ 1: ampe kế $A$ chỉ $12{,}6\text{ A}$, vôn kế $V$ chỉ $42\text{ V}$.*
- *Ở sơ đồ 2: ampe kế $A$ chỉ $12\text{ A}$, vôn kế $V$ chỉ $48\text{ V}$.*
- *Ở sơ đồ 3: ampe kế $A$ chỉ $1\text{ A}$, vôn kế $V$ chỉ $96{,}5\text{ V}$.*

*Hãy tính điện trở $r$ của ampe kế $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-11-l2-385-circuits.svg' | relative_url }}" alt="Ba sơ đồ mạch điện Bài L2/385">
  <figcaption>Bài L2/385 — Ba sơ đồ mắc $R_1, R_2$, ampe kế $A$ và vôn kế $V$.</figcaption>
</figure>

**Lời giải.**

Ở sơ đồ 1:

$$I_1 = I_{R_2} + I_V = \frac{U_1}{R_2} + \frac{U_1}{R_V} = U_1\left(\frac{1}{R_2} + \frac{1}{R_V}\right). \qquad (1)$$

Ở sơ đồ 2: $U_2 = I_2(R_2 + r). \qquad (2)$

Ở sơ đồ 3: $U_3 = I_3 R_V. \qquad (3)$

Từ $(2)$ và $(3)$ suy ra $R_2 = \dfrac{U_2}{I_2} - r \quad (4)$; $R_V = \dfrac{U_3}{I_3} \quad (5)$.

Thay $(4)$ và $(5)$ vào $(1)$ ta được

$$I_1 = \frac{U_1 I_2}{U_2 - rI_2} + \frac{U_1 I_3}{U_3}, \quad \text{hay } \frac{U_1 I_2}{U_2 - rI_2} = I_1 - \frac{U_1 I_3}{U_3} = \frac{U_3 I_1 - U_1 I_3}{U_3}.$$

$$U_1 U_3 I_2 = U_2 U_3 I_1 - U_1 U_2 I_3 - rI_2(U_3 I_1 - U_1 I_3).$$

Suy ra

$$r = \frac{U_2 U_3 I_1 - U_1 U_2 I_3 - U_1 U_3 I_2}{I_2(U_3 I_1 - U_1 I_3)} = \frac{U_2}{I_2} - \frac{U_1 U_3}{U_3 I_1 - U_1 I_3}, \quad \text{hay } r = \frac{1}{\dfrac{I_2}{U_2}} - \frac{1}{\dfrac{I_1}{U_1} - \dfrac{I_3}{U_3}}.$$

Thay số ta có $r = 0{,}547\,\Omega$. $\square$

*Nhận xét.* Nhiều bạn trên cả nước (Lào Cai, Thái Nguyên, Phú Thọ, Hà Nội, Hà Nam, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Khánh Hòa, TP. Hồ Chí Minh, Bến Tre, Bà Rịa – Vũng Tàu, Bình Định, Cần Thơ) có lời giải tốt *(Nguyễn Văn Thuận)*.
