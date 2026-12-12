---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 388) & Thông báo"
slug: "11-giai-bai-ky-truoc-388"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 392
month: "02"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/392/11-giai-bai-ky-truoc-388/
---

### Bài T1/388

*Chứng minh rằng số có dạng $(\overline{33\dots 3})^2$, trong đó có $k$ ($k > 0$) chữ số $3$, luôn viết được dưới dạng hiệu của số tự nhiên viết bởi toàn chữ số $1$ và số tự nhiên viết bởi toàn chữ số $2$.*

**Lời giải.** Đặt $a = \overline{\underbrace{1\dots 1}_{k\text{ chữ số } 1}}$ thì $9a = \overline{\underbrace{9\dots 9}_{k\text{ chữ số } 9}} = 10^k - 1$ và $10^k \cdot a + a = \overline{\underbrace{1\dots 1}_{k}\underbrace{0\dots 0}_{k}} + \overline{\underbrace{1\dots 1}_{k}} = \overline{\underbrace{1\dots 1}_{2k\text{ chữ số } 1}}$. Ta có:

$$(\overline{\underbrace{3\dots 3}_{k\text{ chữ số } 3}})^2 = (3a)^2 = 9a \cdot a = (10^k - 1)a = 10^k a - a = 10^k a + a - 2a = \overline{\underbrace{1\dots 1}_{2k\text{ chữ số } 1}} - \overline{\underbrace{2\dots 2}_{k\text{ chữ số } 2}}. \quad \blacksquare$$

*VIỆT HẢI*

---

### Bài T2/388

*Tìm tất cả các số thực $a$ sao cho $|3a - 2| \le 1$ và $A = \dfrac{3a - 1}{4a^4 + a^2}$ là số nguyên.*

**Lời giải.** Từ giả thiết $|3a - 2| \le 1$ suy ra $\dfrac{1}{3} \le a \le 1$ $(*)$.

Khi đó $A = \dfrac{3a - 1}{4a^4 + a^2} \ge 0$. Đẳng thức xảy ra khi và chỉ khi $a = \dfrac{1}{3}$.

Xét $1 - A = 1 - \dfrac{3a - 1}{4a^4 + a^2} = \dfrac{4a^4 + a^2 - 3a + 1}{4a^4 + a^2} = \dfrac{(a^2 + a + 1)(2a - 1)^2}{4a^4 + a^2} \ge 0$, suy ra $A \le 1$. Đẳng thức xảy ra khi và chỉ khi $a = \dfrac{1}{2}$.

Như vậy $0 \le A \le 1$. Vì $A$ là số nguyên nên chỉ có thể $A = 0$ (khi $a = \dfrac{1}{3}$) hoặc $A = 1$ (khi $a = \dfrac{1}{2}$). Cả hai đều thỏa mãn $(*)$. Vậy $a = \dfrac{1}{3}$ và $a = \dfrac{1}{2}$. $\blacksquare$

*NGUYỄN XUÂN BÌNH*

---

### Bài T3/388

*Tìm giá trị lớn nhất của biểu thức $P = 3\sqrt{x} + 8\sqrt{y}$ trong đó $x, y$ là hai số không âm thỏa mãn $17x^2 - 72xy + 90y^2 - 9 = 0$ $(1)$.*

**Lời giải.** Ta có $(1) \Leftrightarrow (4x - 9y)^2 + x^2 + 9y^2 - 9 = 0$. Do $(4x - 9y)^2 \ge 0$ nên $x^2 + 9y^2 \le 9$ $(2)$.

Từ $(2)$, áp dụng BĐT Bunyakovsky, ta có:

$$P^4 = (3\sqrt{x} + 4 \cdot 2\sqrt{y})^4 \le \big(25(x + 4y)\big)^2 \le 25^2 \cdot (x^2 + 9y^2)\left(1 + \frac{16}{9}\right) \le 25^3.$$

Vậy $P \le 5\sqrt{5}$. Đẳng thức xảy ra khi $\begin{cases} x \ge 0, y \ge 0 \\ 4x = 9y \\ x^2 + 9y^2 = 9 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{9}{5} \\[4pt] y = \dfrac{4}{5}. \end{cases}$ $\blacksquare$

*TRẦN HỮU NAM*

---

### Bài T4/388

*Giải phương trình $\sqrt{x - 2} + \sqrt{4 - x} + \sqrt{2x - 5} = 2x^2 - 5x$ $(1)$.*

**Lời giải.** Điều kiện xác định $\dfrac{5}{2} \le x \le 4$.

**Cách 1.** $(1) \Leftrightarrow (\sqrt{x - 2} - 1) + (\sqrt{4 - x} - 1) + (\sqrt{2x - 5} - 1) = 2x^2 - 5x - 3$

$$\Leftrightarrow (x - 3)\left(\frac{1}{\sqrt{x - 2} + 1} - \frac{1}{\sqrt{4 - x} + 1} + \frac{2}{\sqrt{2x - 5} + 1}\right) = (2x + 1)(x - 3).$$

- Với $x - 3 = 0 \Leftrightarrow x = 3$ (thỏa mãn).
- Nếu $x - 3 \ne 0$ thì $\dfrac{1}{\sqrt{x - 2} + 1} + \dfrac{2}{\sqrt{2x - 5} + 1} = \dfrac{1}{\sqrt{4 - x} + 1} + 2x + 1$ $(2)$. Với $\dfrac{5}{2} \le x \le 4$, vế phải của $(2) > 2x + 1 > 6$, còn vế trái của $(2) < 1 + 2 = 3$, nên $(2)$ vô nghiệm.

**Cách 2.** Xét hai khoảng $\dfrac{5}{2} \le x < 3$ và $3 < x \le 4$ đều dẫn đến mâu thuẫn khi so sánh $\sqrt{2x - 5}, \sqrt{x - 2}, \sqrt{4 - x}$. Thử trực tiếp $x = 3$ thỏa mãn. Vậy PT $(1)$ có nghiệm duy nhất $x = 3$. $\blacksquare$

*PHẠM THỊ BẠCH NGỌC*

---

### Bài T5/388

*Từ một điểm $A$ ở ngoài đường tròn tâm $O$, kẻ hai tiếp tuyến $AB$ và $AC$ với $B, C$ là các tiếp điểm. Trên đoạn $OB$ lấy điểm $N$ sao cho $BN = 2ON$. Đường trung trực của đoạn thẳng $CN$ cắt $OA$ tại $M$. Hãy tính tỉ số $\dfrac{AM}{AO}$.*

**Lời giải** *(Theo bạn Phạm Huy Hoàng, 9A5, THCS Giảng Võ, Ba Đình, Hà Nội)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/11-hinh-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/388">
  <figcaption>Hình vẽ bài T5/388</figcaption>
</figure>

Gọi $K$ là trung điểm của $BN$. Vì $AB, AC$ tiếp xúc với $(O)$ nên $OA$ là trung trực của $BC$. Do $M$ thuộc $OA$ nên $MB = MC$. Mặt khác $M$ thuộc trung trực của $CN$ nên $MC = MN$. Suy ra $MB = MN$. Do đó, tam giác $MBN$ cân tại $M$. Suy ra $MK \perp BN$. Vậy $MK \parallel AB$ (vì $AB \perp BN$).

Từ đó, theo định lí Thales, chú ý rằng $BN = 2ON$, ta có $\dfrac{AM}{AO} = \dfrac{BK}{BO} = \dfrac{1}{3}$. $\blacksquare$

*NGUYỄN MINH HÀ*

---

### Bài T6/388

*Tìm giá trị nhỏ nhất của biểu thức*

$$A = \frac{1}{a^4(b + 1)(c + 1)} + \frac{1}{b^4(c + 1)(a + 1)} + \frac{1}{c^4(a + 1)(b + 1)},$$

*trong đó $a, b, c$ là các số thực dương thỏa mãn $abc = 1$.*

**Lời giải** *(Theo đa số các bạn)*. Đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$. Ta có:

$$A = \frac{x^3}{(y + 1)(z + 1)} + \frac{y^3}{(z + 1)(x + 1)} + \frac{z^3}{(x + 1)(y + 1)}.$$

Áp dụng BĐT Cauchy cho các số dương ta có $\dfrac{x^3}{(y + 1)(z + 1)} + \dfrac{y + 1}{8} + \dfrac{z + 1}{8} \ge \dfrac{3x}{4}$, cùng hai BĐT tương tự. Cộng theo vế rồi rút gọn được $A \ge \dfrac{x + y + z}{2} - \dfrac{3}{4}$ $(1)$.

Lại vì $abc = 1$ nên $xyz = 1$, ta có $x + y + z \ge 3\sqrt[3]{xyz} = 3$ $(2)$. Từ $(1)$ và $(2)$ suy ra $A \ge \dfrac{3}{4}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\blacksquare$

**Nhận xét.** Bài toán có thể tổng quát cho $a, b, c > 0$, $abc \le 1$, $m, n > 0$, $k \ge 4$: $\sum \dfrac{1}{a^k(mb + n)(mc + n)} \ge \dfrac{3}{(m + n)^2}$; và cho $n$ biến $a_1 a_2 \dots a_n \le 1$: $\sum_{i=1}^{n} \dfrac{1}{a_i^{n+1}\prod_{j \ne i}(a_j + 1)} \ge \dfrac{n}{2^{n-1}}$.

*NGUYỄN THANH HỒNG*

---

### Bài T7/388

*Cho $a, b$ là hai số thực thuộc khoảng $(0; 1)$. Dãy số $(u_n)$, ($n = 0, 1, 2, \dots$) được xác định như sau: $u_0 = a, u_1 = b$,*

$$u_{n+2} = \frac{1}{2010}u_{n+1}^4 + \frac{2009}{2010}\sqrt[4]{u_n}, \quad \text{với mọi } n \in \mathbb{N}.$$

*Chứng minh rằng dãy $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Xét dãy số $(v_n)$ xác định bởi $v_0 = \min(a, b)$, $v_{n+1} = \dfrac{1}{2010}v_n^4 + \dfrac{2009}{2010}\sqrt[4]{v_n}$ ($\forall n \in \mathbb{N}$). Bằng quy nạp ta có $0 < v_n < 1$ với mọi $n \in \mathbb{N}$. Do đó:

$$2010(v_{n+1} - v_n) = (v_n^4 - v_n) - 2009(v_n - \sqrt[4]{v_n}) = (v_n - \sqrt[4]{v_n})\big((v_n + \sqrt[4]{v_n})(v_n^2 + \sqrt{v_n}) - 2009\big) > 0 \Rightarrow v_{n+1} > v_n.$$

Như vậy $(v_n)$ tăng, bị chặn trên bởi $1$ nên hội tụ về $c \in (0; 1]$. Qua giới hạn được $(c - \sqrt[4]{c})\big((c + \sqrt[4]{c})(c^2 + \sqrt{c}) - 2009\big) = 0 \Rightarrow c = 1$.

Trở lại dãy $(u_n)$, dễ thấy $0 < u_n < 1$ ($\forall n \in \mathbb{N}$). Bằng quy nạp chứng minh được $v_n \le \min(u_{2n}, u_{2n+1})$ với mọi $n \in \mathbb{N}$. Vì $v_n \le u_{2n} < 1$, $v_n \le u_{2n+1} < 1$ và $\lim v_n = 1$, theo nguyên lí kẹp ta có $\lim u_n = 1$. $\blacksquare$

*NGUYỄN ANH DŨNG*

---

### Bài T8/388

*Cho tam giác $ABC$. Gọi $l_a, l_b, l_c$ theo thứ tự là độ dài các đường phân giác trong hạ từ $A, B, C$; $R$ là bán kính đường tròn ngoại tiếp tam giác đó. Chứng minh rằng:*

$$\frac{l_a + l_b + l_c}{R} \le 2\left(\cos\frac{A}{2}\cos\frac{B}{2} + \cos\frac{B}{2}\cos\frac{C}{2} + \cos\frac{C}{2}\cos\frac{A}{2}\right).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Ta có $l_a = \dfrac{2bc}{b + c}\cos\dfrac{A}{2} \le \dfrac{b + c}{2}\cos\dfrac{A}{2} = R(\sin B + \sin C)\cos\dfrac{A}{2}$, nên:

$$\frac{l_a}{R} \le (\sin B + \sin C)\cos\frac{A}{2} = 2\sin\frac{B}{2}\cos\frac{B}{2}\cos\frac{A}{2} + 2\sin\frac{C}{2}\cos\frac{C}{2}\cos\frac{A}{2}$$

$$= \left(\cos\frac{A + B}{2} + \cos\frac{A - B}{2}\right)\sin\frac{B}{2} + \left(\cos\frac{A + C}{2} + \cos\frac{A - C}{2}\right)\sin\frac{C}{2}$$

$$\le \left(\sin\frac{C}{2} + 1\right)\sin\frac{B}{2} + \left(\sin\frac{B}{2} + 1\right)\sin\frac{C}{2} = \sin\frac{B}{2} + \sin\frac{C}{2} + 2\sin\frac{B}{2}\sin\frac{C}{2}$$

$$= \sin\frac{B}{2} + \sin\frac{C}{2} - 2\sin\frac{A}{2} + 2\cos\frac{B}{2}\cos\frac{C}{2}.$$

Viết hai bất đẳng thức tương tự cho $\dfrac{l_b}{R}, \dfrac{l_c}{R}$ rồi cộng theo vế ta được điều phải chứng minh. Đẳng thức xảy ra khi $\triangle ABC$ đều. $\blacksquare$

**Nhận xét.** Từ kết quả trên, suy ra $l_a + l_b + l_c \le 4R + r = r_a + r_b + r_c$.

*PHAN THỊ MINH NGUYỆT*

---

### Bài T9/388

*Cho đường tròn $(O)$ và một dây cung $AB$ của $(O)$. Điểm $C$ nằm trên đường tròn đó. Điểm $M$ thuộc đường gấp khúc $ACB$ (gồm hai đoạn thẳng $AC$ và $CB$) và chia đường gấp khúc này thành hai phần có độ dài bằng nhau. Tìm tập hợp điểm $M$ khi điểm $C$ di chuyển trên đường tròn $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/11-hinh-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/388 — Tập hợp điểm M gồm 4 cung tròn">
  <figcaption>Hình vẽ bài T9/388</figcaption>
</figure>

**Lời giải.** Kẻ đường kính $DE$ của đường tròn $(O)$ vuông góc với $AB$ tại $H$. Trước tiên ta xét trường hợp $C$ thuộc cung nhỏ $\overparen{DB}$.

- **Phần thuận.** Trên tia đối của tia $CA$ lấy điểm $F$ sao cho $CF = CB$. Khi đó $\widehat{DCB} = \widehat{DCF}$ (cùng bù với $\widehat{DAB}$), kết hợp với $CD$ chung suy ra $\triangle CDB = \triangle CDF$ (c.g.c), do đó $DA = DB = DF$ $(*)$. Vì $M$ chia đường gấp khúc $ACB$ thành hai phần bằng nhau nên $M$ là trung điểm $AF$. Từ $(*)$ suy ra $DM \perp AF$, hay $\widehat{DMA} = 90^\circ$. Vậy $M$ thuộc cung $\overparen{DaH}$ của đường tròn đường kính $DA$.
- **Phần đảo.** Lấy điểm $M$ bất kì thuộc $\overparen{DaH}$, đường thẳng $AM$ cắt cung nhỏ $\overparen{DB}$ tại $C$. Tương tự trên ta có $DM \perp AF$ và $DA = DF$, nên $M$ là trung điểm $AF$, suy ra $M$ thỏa mãn đề bài.

Xét tương tự cho ba cung nhỏ còn lại $\overparen{DA}, \overparen{EA}, \overparen{EB}$, kết luận: Tập hợp các điểm $M$ cần tìm là hình hợp bởi bốn cung $\overparen{DaH}, \overparen{DbH}, \overparen{EcH}, \overparen{EdH}$ (một phần của các đường tròn đường kính $DA, DB, EB, EA$ theo thứ tự). $\blacksquare$

*HỒ QUANG VINH*

---

### Bài T10/388

*Cho $m, n, d$ là các số nguyên dương thỏa mãn các điều kiện $m < n$ và $(d, m) = 1$, $(d, n) = 1$. Chứng minh rằng trong một dãy gồm $n$ số nguyên bất kì tạo thành một cấp số cộng với công sai $d$ luôn tồn tại hai số khác nhau mà tích của chúng chia hết cho $m \cdot n$.*

**Lời giải.** Xét cấp số cộng $a_1, a_2, \dots, a_n$ $(*)$ với $a_i = a + id$ ($i = \overline{1, n}$).

*Nhận xét.* Với mọi số nguyên dương $k \le n$ và $(k, d) = 1$ thì trong $k$ số hạng liên tiếp của dãy $(*)$ luôn có đúng một số chia hết cho $k$ (vì hiệu hai số bất kì có dạng $jd$ với $0 < j \le k - 1$ không chia hết cho $k$).

Từ nhận xét suy ra trong $(*)$ có đúng một số $a_i \vdots n$ và ít nhất một số $a_j \vdots m$.
- Nếu $i \ne j$ thì $a_i a_j \vdots mn$ (đpcm).
- Nếu $i = j$ thì $a_i \vdots u$ với $u = \operatorname{BCNN}(m, n)$. Vì $m < n$ nên $v = \operatorname{ƯCLN}(m, n) \le \dfrac{n}{2}$. Do đó trong $(*)$ sẽ có $v$ số hạng liên tiếp không chứa $a_i$. Theo nhận xét trên, trong $v$ số hạng đó có một số $a_t \vdots v$ ($t \ne i$). Vậy $a_i a_t \vdots uv = mn$ (đpcm). $\blacksquare$

*THANH LOAN*

---

### Bài T11/388

*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn: a) $f(0) = 1$; b) $f(x) \le 1$ với $\forall x \in \mathbb{R}$; c) $f\left(x + \dfrac{11}{24}\right) + f(x) = f\left(x + \dfrac{1}{8}\right) + f\left(x + \dfrac{1}{3}\right)$. Đặt $F(x) = \displaystyle\sum_{n=0}^{2009} f(x + n)$. Hãy tính $F(2009)$.*

**Lời giải** *(Theo Âu Dương Kim Sơn, Bắc Ninh; Tô Đình Dương, Quảng Ngãi)*.

Từ c) suy ra $f(x) - f\left(x + \dfrac{1}{3}\right) = f\left(x + \dfrac{1}{8}\right) - f\left(x + \dfrac{11}{24}\right)$ $(*)$. Viết $(*)$ cho $x$, $x + \dfrac{1}{3}$, $x + \dfrac{2}{3}$ rồi cộng lại ta được:

$$f(x) - f(x + 1) = f\left(x + \frac{1}{8}\right) - f\left(x + \frac{9}{8}\right) \Leftrightarrow f(x) - f\left(x + \frac{1}{8}\right) = f(x + 1) - f\left(x + \frac{9}{8}\right) \qquad (**)$$

Áp dụng $(**)$ liên tiếp 8 lần từ $x$ đến $x + \dfrac{7}{8}$ rồi cộng lại ta được:

$$f(x) - f(x + 1) = f(x + 1) - f(x + 2) \qquad (***)$$

Trong $(***)$ cho $x = -1$ và do $f(0) = 1$ thu được $f(-1) + f(1) = 2$, kết hợp với $f(x) \le 1$ suy ra $f(-1) = f(1) = 1$. Do đó $f(0) = f(1) = f(2) = \dots = f(2 \cdot 2009) = 1$, và vì vậy $F(2009) = 2010$. $\blacksquare$

*NGUYỄN VĂN MẬU*

---

### Bài T12/388

*Cho hai đa thức với hệ số thực ($m, n$ là các số nguyên dương): $P(x) = x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$ và $Q(x) = x^m + b_1 x^{m-1} + \dots + b_{m-1}x + b_m$. Biết rằng $Q(x)$ có $m$ nghiệm thực và $P(x)$ chia hết cho $Q(x)$. Chứng minh rằng nếu tồn tại $k \in \{1, 2, \dots, m\}$ sao cho $|b_k| > C_m^k \cdot 2009^k$ thì cũng tồn tại $i \in \{1, 2, \dots, n\}$ sao cho $|a_i| > 2008$.*

**Lời giải.** Giả sử $m$ nghiệm thực của $Q(x)$ là $x_1, x_2, \dots, x_m$. Theo định lí Viète, $|b_k| = \left|\sum_{1 \le i_1 < \dots < i_k \le m} x_{i_1} \dots x_{i_k}\right| > C_m^k \cdot 2009^k$, nên tồn tại $j \in \{1, 2, \dots, m\}$ thỏa mãn $|x_j| > 2009$.

Vì $P(x) \vdots Q(x)$ và $Q(x_j) = 0$ suy ra $P(x_j) = 0$, nên với $M = \max_{1 \le i \le n} |a_i|$:

$$|x_j|^n = |a_1 x_j^{n-1} + \dots + a_{n-1}x_j + a_n| \le M(|x_j|^{n-1} + \dots + |x_j| + 1) = M \cdot \frac{|x_j|^n - 1}{|x_j| - 1} \le M \cdot \frac{|x_j|^n}{|x_j| - 1}.$$

Suy ra $1 \le \dfrac{M}{|x_j| - 1} \Rightarrow 2008 < |x_j| - 1 \le M$. Vậy tồn tại $i \in \{1, 2, \dots, n\}$ mà $|a_i| > 2008$. $\blacksquare$

*NGUYỄN MINH ĐỨC*

---

### Bài L1/388

*Một thấu kính hội tụ $L$, quang tâm $O$, trục chính $Ox$, tiêu cự $f$ tạo ảnh $A_1' B_1'$ của một vật sáng $A_1 B_1 \perp Ox$ ($A_1$ nằm trên $Ox$). Dịch chuyển $A_1$ trên $Ox$ và $A_1 B_1$ song song với chính nó, tới vị trí $A_2 B_2$ thì thu được ảnh $A_2' B_2'$ với $\overline{A_2' B_2'} = -2\overline{A_1' B_1'}$. Trên hình vẽ chỉ cho ba điểm $B_1', O$ và $B_2'$.*

1. *Hãy vẽ trục chính $Ox$ và các tiêu điểm của thấu kính $L$.*
2. *Cho $A_1 A_2 = 12\text{ cm}$ và $A_1' A_2' = 54\text{ cm}$, hãy tính tiêu cự $f$ của $L$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/11-hinh-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/388 — Ba điểm B'2, O, B'1">
  <figcaption>Hình vẽ bài L1/388</figcaption>
</figure>

**Lời giải.** 1) Do tia tới song song với trục chính sẽ cho tia ló đi qua tiêu điểm chính $F'$ nên ta nối $B_1'$ với $B_2'$ và trên đoạn thẳng đó lấy điểm $F'$ sao cho $B_1' F' = \dfrac{1}{2} B_2' F'$. Đường thẳng $OF'$ chính là trục chính $Ox$.

2) Dễ thấy $A_1' B_1'$ là ảnh thật còn $A_2' B_2'$ là ảnh ảo. Khoảng cách giữa hai ảnh: $d_1' - d_2' = \dfrac{-f^2(d_1 - d_2)}{(f - d_1)(f - d_2)} = 54\text{ (cm)}$ $(1)$. Độ phóng đại $k_1 = \dfrac{f}{f - d_1}$, $k_2 = \dfrac{f}{f - d_2}$. Theo bài ra $k_2 = -2k_1 \Rightarrow f - d_1 = -2(f - d_2)$ $(2)$. Từ $(1)$ và $(2)$ với $d_1 - d_2 = 12\text{ cm}$ ta được $\dfrac{f^2}{(f - d_2)^2} = 9 \Rightarrow d_2 = \dfrac{2f}{3}$, suy ra $d_1 = \dfrac{5f}{3}$. Do đó $d_1 - d_2 = f = 12\text{ cm}$. $\blacksquare$

*NGUYỄN XUÂN QUANG*

---

### Bài L2/388

*Một thanh đồng chất, tiết diện đều, khối lượng $m$ được treo nằm ngang bằng hai sợi dây nhẹ, dài, thẳng đứng ở hai đầu.*

*a) Lực căng một dây bằng bao nhiêu ngay sau khi dây kia bị cắt đứt?*

*b) Lực căng dây treo còn lại bằng bao nhiêu khi thanh tạo với phương ngang một góc $\alpha$?*

**Lời giải.** a) Khi một dây vừa đứt, phương trình chuyển động của khối tâm $G$ (h. 1) của thanh là $mg - T_0 = m a_0$ $(1)$. Phương trình chuyển động quay của thanh quanh điểm treo đầu thanh $A$ là $\dfrac{1}{2}mgl = I\gamma_0$ $(2)$ với $I = \dfrac{1}{3}ml^2$, $a_0 = \dfrac{1}{2}\gamma_0 l$. Từ $(1)$ và $(2)$, suy ra $T_0 = \dfrac{1}{4}mg$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/11-hinh-l2-1.svg' | relative_url }}" alt="Hình 1 Bài L2/388 — Thanh nằm ngang ngay khi đứt dây">
  <figcaption>Hình 1 (Bài L2/388)</figcaption>
</figure>

b) Khi thanh tạo với phương ngang một góc $\alpha$, phương trình chuyển động của khối tâm $G$ (h. 2) là $mg - T = ma$ $(3)$. Phương trình chuyển động quay quanh $A$ là $\dfrac{1}{2}mgl\cos\alpha = I\gamma$ $(4)$ với $I = \dfrac{1}{3}ml^2$, $a = \dfrac{1}{2}\gamma l\cos\alpha$. Từ $(3)$ và $(4)$, ta suy ra:

$$T = mg\left(1 - \frac{3}{4}\cos^2\alpha\right). \quad \blacksquare$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/11-hinh-l2-2.svg' | relative_url }}" alt="Hình 2 Bài L2/388 — Thanh tạo với phương ngang góc alpha">
  <figcaption>Hình 2 (Bài L2/388)</figcaption>
</figure>

*NGUYỄN VĂN THUẬN*

---

### Thông báo

- Tạp chí THTT đang phát hành cuốn **TOÁN HỌC & TUỔI TRẺ TRỌN BỘ NĂM 2009** (bìa cứng, giá bán lẻ 88.000 đồng).
- Cuốn sách **TUYỂN CHỌN THEO CHUYÊN ĐỀ TOÁN HỌC & TUỔI TRẺ QUYỂN 5** sẽ ra mắt bạn đọc vào quý II năm 2010 (gồm các bài toán về nhị thức Newton, công thức tổ hợp, bất đẳng thức, phương pháp vectơ và phương pháp tọa độ). — *THTT*
