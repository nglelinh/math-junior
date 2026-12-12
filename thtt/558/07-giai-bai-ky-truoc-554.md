---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 554)"
author: "Nhiều tác giả"
section: "Giải bài kỳ trước"
issue: 558
order: 7
pages: "25–34"
permalink: /thtt/558/giai-bai-ky-truoc-554/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Giải bài kỳ 554 (Tháng 8-2023)

### Bài T1/554
*Tìm tất cả các cặp số nguyên $(m; n)$ sao cho*

$$n^4 + 2n^3 + 16n^2 + 30n + 15 = m^2.$$

**Lời giải.** Ta biến đổi phương trình đã cho như sau:

$$n^4 + 2n^3 + n^2 + 15(n^2 + 2n + 1) = m^2 \Leftrightarrow (n+1)^2(n^2 + 15) = m^2.$$

- Nếu $m = 0$ thì $(n+1)^2(n^2+15) = 0 \Leftrightarrow n = -1$ (vì $n^2 + 15 > 0$). Ta được cặp $(0; -1)$.
- Nếu $m \ne 0$ thì $n + 1 \ne 0$, suy ra $m$ chia hết cho $n + 1$. Đặt $m = (n+1)a$ với $a \in \mathbb{Z}^*$, phương trình trở thành:

$$n^2 + 15 = a^2 \Leftrightarrow (a - n)(a + n) = 15.$$

Vì $a, n \in \mathbb{Z}$ nên $a - n$ và $a + n$ là các ước của $15$. Xét các trường hợp $(a - n; a + n) \in \{(\pm 1; \pm 15), (\pm 15; \pm 1), (\pm 3; \pm 5), (\pm 5; \pm 3)\}$, ta thu được:

- $n = 1 \Rightarrow a = \pm 4 \Rightarrow m = \pm 8$;
- $n = -1$ (loại vì $m \ne 0$);
- $n = 7 \Rightarrow a = \pm 8 \Rightarrow m = \pm 64$;
- $n = -7 \Rightarrow a = \pm 8 \Rightarrow m = \pm 48$.

Vậy có 7 cặp số nguyên $(m; n)$ thỏa mãn bài toán là:

$$(0; -1),\ (8; 1),\ (-8; 1),\ (64; 7),\ (-64; 7),\ (48; -7),\ (-48; -7).$$

*Tổng kết:* Nhiều bạn học sinh THCS trên cả nước đã gửi lời giải đúng về Tòa soạn.

**NGUYỄN VIỆT HẢI**

---

### Bài T2/554
*Tìm $x$ sao cho*

$$|x - 2021| + |x - 2022| + |x - 2023| = 2(2022x + 1) - (x^2 + 2022^2).$$

**Lời giải.** Xét vế phải (VP) của phương trình:

$$\text{VP} = 2 - x^2 + 2\cdot 2022x - 2022^2 = 2 - (x - 2022)^2 \le 2.$$

Xét vế trái (VT) của phương trình:

$$\text{VT} = |x - 2021| + |x - 2022| + |2023 - x| \ge (x - 2021) + |x - 2022| + (2023 - x) = 2 + |x - 2022| \ge 2.$$

Do đó phương trình đã cho tương đương với $\text{VT} = \text{VP} = 2$, xảy ra khi và chỉ khi:

$$\begin{cases} x - 2022 = 0 \\ x - 2021 \ge 0 \\ 2023 - x \ge 0 \end{cases} \Leftrightarrow x = 2022.$$

Vậy nghiệm duy nhất của phương trình là $x = 2022$.

**VŨ ĐÌNH HÒA**

---

### Bài T3/554
*Cho số tự nhiên $a = 2^n \cdot p$ ($n \in \mathbb{N}^*$, $p$ là số nguyên tố lẻ). Gọi $S$ là tổng các ước số dương nhỏ hơn $a$ của $a$. Hãy so sánh $S$ và $a$.*

**Lời giải.** Các ước dương của $a = 2^n \cdot p$ là $1, 2, 2^2, \dots, 2^n$ và $p, 2p, 2^2p, \dots, 2^np$.

Tổng tất cả các ước dương của $a$ là:

$$(1 + 2 + 2^2 + \dots + 2^n)(1 + p) = (2^{n+1} - 1)(1 + p).$$

Do đó tổng các ước dương nhỏ hơn $a$ là:

$$S = (2^{n+1} - 1)(1 + p) - 2^n p = 2^{n+1} - 1 + (2^{n+1} - 1 - 2^n)p = 2^{n+1} - 1 + 2^n p - p = a + (2^{n+1} - 1 - p).$$

Suy ra $S - a = 2^{n+1} - 1 - p$. Vậy:
- Nếu $p = 2^{n+1} - 1$ thì $S = a$ (khi đó $a$ là số hoàn hảo).
- Nếu $p > 2^{n+1} - 1$ thì $S < a$.
- Nếu $p < 2^{n+1} - 1$ thì $S > a$.

**PHẠM THỊ BẠCH NGỌC**

---

### Bài T4/554
*Cho hình thang $ABCD$ ($AB \parallel CD$, $\frac{CD}{2} < AB < CD$). Gọi $E, F$ lần lượt là trung điểm của hai đường chéo $AC$ và $BD$. Qua $E$ kẻ đường thẳng $d_1 \perp AD$, qua $F$ kẻ đường thẳng $d_2 \perp BC$. Gọi $O$ là giao điểm của $d_1$ và $d_2$. Chứng minh rằng $OA = OB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ bài T4/554">
  <figcaption>Hình vẽ bài T4/554</figcaption>
</figure>

**Lời giải.** Gọi $I$ là trung điểm của $CD$. Gọi $M$ là giao điểm của $IE$ với $AB$, $N$ là giao điểm của $IF$ với $AB$.

Vì $AM \parallel CI$ và $E$ là trung điểm $AC$ nên $\triangle AME = \triangle CIE$ (g.c.g.), suy ra $AM = CI = DI$ và $E$ là trung điểm $IM$. Vì $AM \parallel DI$ và $AM = DI$ nên $ADIM$ là hình bình hành, suy ra $IM \parallel AD$. Do $OE \perp AD$ nên $OE \perp IM$. Lại có $E$ là trung điểm $IM$, nên $OE$ là đường trung trực của đoạn $IM$.

Tương tự, $\triangle BNF = \triangle DIF$ (g.c.g.), suy ra $BN = DI = CI$ và $F$ là trung điểm $IN$; $BCIN$ là hình bình hành nên $IN \parallel BC$, suy ra $OF \perp IN$, do đó $OF$ là đường trung trực của đoạn $IN$.

Trong $\triangle IMN$, $O$ là giao điểm của hai đường trung trực của $IM$ và $IN$ nên $O$ nằm trên đường trung trực của $MN$. Mặt khác, vì $AM = BN$ (cùng bằng $\frac{CD}{2}$) nên trung điểm của $MN$ cũng là trung điểm của $AB$. Vậy $O$ thuộc đường trung trực của $AB$, suy ra $OA = OB$.

**NGUYỄN THANH HỒNG**

---

### Bài T5/554
*Cho ba số thực dương $a, b, c$. Chứng minh rằng*

$$\sqrt{\frac{a^3}{a^3 + (b+c)^3} } + \sqrt{\frac{b^3}{b^3 + (c+a)^3} } + \sqrt{\frac{c^3}{c^3 + (a+b)^3} } \ge 1.$$

**Lời giải.** Với mọi $x > 0$, áp dụng bất đẳng thức AM–GM ta có:

$$\sqrt{1 + x^3} = \sqrt{(1 + x)(1 - x + x^2)} \le \frac{(1 + x) + (1 - x + x^2)}{2} = 1 + \frac{x^2}{2}.$$

Đặt $x = \frac{b+c}{a} > 0$, ta được:

$$\sqrt{\frac{a^3}{a^3 + (b+c)^3} } = \frac{1}{\sqrt{1 + x^3} } \ge \frac{1}{1 + \frac{(b+c)^2}{2a^2} } \ge \frac{1}{1 + \frac{b^2 + c^2}{a^2} } = \frac{a^2}{a^2 + b^2 + c^2}.$$

(ở đây sử dụng $(b + c)^2 \le 2(b^2 + c^2)$).

Thiết lập hai bất đẳng thức tương tự rồi cộng vế theo vế, ta được:

$$\sum \sqrt{\frac{a^3}{a^3 + (b+c)^3} } \ge \frac{a^2 + b^2 + c^2}{a^2 + b^2 + c^2} = 1.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**NGUYỄN ANH DŨNG**

---

### Bài T6/554
*Cho các số thực $x, y$ thỏa mãn $13x^2 + y^2 + 36x + y \le 0$. Tìm giá trị nhỏ nhất của biểu thức $P = y(y + 4x - 9)$.*

**Lời giải.**

**Cách 1.** Cộng bất đẳng thức giả thiết vào $P$, ta có:

$$\begin{aligned}
P &\ge y(y + 4x - 9) + (13x^2 + y^2 + 36x + y) \\
&= 13x^2 + 4xy + 2y^2 + 36x - 8y \\
&= (2x + y)^2 + (y - 4)^2 + 9(x + 2)^2 - 52 \ge -52.
\end{aligned}$$

**Cách 2.** Biến đổi tương tự:

$$P \ge 13x^2 + 4xy + 2y^2 + 36x - 8y = 2(x + y - 2)^2 + 11(x + 2)^2 - 52 \ge -52.$$

Đẳng thức xảy ra khi và chỉ khi $x = -2, y = 4$ (thỏa mãn $13(-2)^2 + 4^2 + 36(-2) + 4 = 0$). Vậy $\min P = -52$ đạt tại $x = -2, y = 4$.

**TRẦN HỮU NAM**

---

### Bài T7/554
*Giải phương trình*

$$x^3(x^6 - 27) = (9x^4 + x + 2)\sqrt{x + 2}.$$

**Lời giải.** Điều kiện: $x \ge -2$. Đặt $u = x^3$, $v = -3x$, $w = -\sqrt{x+2}$. Phương trình đã cho được viết lại thành:

$$x^9 - 27x^3 - (x+2)\sqrt{x+2} - 9x^4\sqrt{x+2} = 0 \Leftrightarrow u^3 + v^3 + w^3 - 3uvw = 0.$$

Vì $u^3 + v^3 + w^3 - 3uvw = \frac{1}{2}(u + v + w)\bigl[(u - v)^2 + (v - w)^2 + (w - u)^2\bigr] = 0$, và trường hợp $u = v = w$ vô nghiệm (vì $x^3 = -3x \Rightarrow x = 0 \Rightarrow w = -\sqrt{2} \ne 0$), nên phương trình tương đương với $u + v + w = 0$, tức là:

$$x^3 - 3x = \sqrt{x + 2}. \quad (*)$$

**Cách 1 (Đại số).** Từ $(*)$ suy ra $x^3 - 3x \ge 0 \Leftrightarrow x \in [-\sqrt{3}; 0] \cup [\sqrt{3}; +\infty)$. Bình phương hai vế của $(*)$:

$$x^6 - 6x^4 + 9x^2 - x - 2 = 0 \Leftrightarrow (x - 2)(x^2 + x - 1)(x^3 + x^2 - 2x - 1) = 0.$$

Kết hợp điều kiện $x^3 - 3x \ge 0$, ta thu được ba nghiệm: $x_1 = 2$, $x_2 = \frac{-1 - \sqrt{5} }{2}$, và một nghiệm $x_3 \approx -0{,}4450418679$ của phương trình $x^3 + x^2 - 2x - 1 = 0$.

**Cách 2 (Lượng giác).** Với $x > 2$, ta có $x^3 - 3x - \sqrt{x+2} = (x^3 - 3x - 2) + (2 - \sqrt{x+2}) > 0$ (vì $x^3 - 3x - 2 = (x-2)(x+1)^2 > 0$ và $\frac{2-x}{2+\sqrt{x+2} }$ có giá trị tuyệt đối nhỏ hơn). Do đó $-2 \le x \le 2$.

Đặt $x = 2\cos t$ với $t \in [0; \pi]$. Khi đó $x^3 - 3x = 2\cos 3t$ và $\sqrt{x+2} = \sqrt{2(1+\cos t)} = 2\cos\frac{t}{2}$ (vì $\frac{t}{2} \in [0; \frac{\pi}{2}]$). Phương trình $(*)$ trở thành:

$$\cos 3t = \cos\frac{t}{2} \Leftrightarrow \left[\begin{array}{l} 3t = \frac{t}{2} + k2\pi \\ 3t = -\frac{t}{2} + k2\pi \end{array}\right. \Leftrightarrow \left[\begin{array}{l} t = \frac{4k\pi}{5} \\ t = \frac{4k\pi}{7} \end{array}\right. \quad (k \in \mathbb{Z}).$$

Với $t \in [0; \pi]$, ta nhận được $t \in \left\{0, \frac{4\pi}{5}, \frac{4\pi}{7}\right\}$.

Vậy phương trình đã cho có 3 nghiệm: $x_1 = 2$, $x_2 = 2\cos\frac{4\pi}{5} = \frac{-1 - \sqrt{5} }{2}$, $x_3 = 2\cos\frac{4\pi}{7}$.

**TẠ DUY PHƯỢNG**

---

### Bài T8/554
*Cho hình vuông $ABCD$. Lấy điểm $E$ trên cạnh $BC$ ($E$ khác $B, C$). Gọi $F$ là chân đường cao hạ từ $D$ xuống $AE$. Tia $BF$ cắt đường thẳng $AD$ tại $G$. Đường thẳng $CG$ cắt đường thẳng $DF$ tại $H$. Chứng minh rằng $HE \parallel AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/554">
  <figcaption>Hình vẽ bài T8/554</figcaption>
</figure>

**Lời giải.** *(Theo bạn Hoàng Kim Lộc, 11 Toán 1, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*

Gọi $I$ là giao điểm của $DF$ và $BC$. Áp dụng định lý Menelaus cho $\triangle GBC$ với cát tuyến $I, F, H$:

$$\frac{FG}{FB}\cdot\frac{HC}{HG}\cdot\frac{IB}{IC} = 1 \Rightarrow \frac{FG}{FB}\cdot\frac{HC}{HG} = \frac{IC}{IB}. \quad (1)$$

Do $GD \parallel BC$ nên theo định lý Thales:

$$\frac{HC}{HG} = \frac{HI}{HD} \quad \text{và} \quad \frac{FG}{FB} = \frac{DG}{BC}.$$

Mặt khác, xét $\triangle DFG$ và $\triangle IFB$ có $DG \parallel BI$ nên $\frac{FG}{FB} = \frac{FD}{FI}$. Lại có $AF \perp DI$ và $AB \perp BI$ nên tứ giác $AFBI$ nội tiếp, suy ra $\widehat{FAI} = \widehat{FBI}$ và $\triangle ABE \backsim \triangle ICD$ (vì $AE \perp ID$, $AB \perp CD$). Do đó:

$$\frac{AB}{IC} = \frac{BE}{CD} \Rightarrow BC^2 = BE \cdot IC \Rightarrow \frac{IC}{IB} = \frac{IC}{IC - BC} = \frac{BC}{BC - BE} = \frac{BC}{EC}.$$

Hơn nữa, từ $\triangle FGA \backsim \triangle FBE$ và $\frac{FG}{FB} = \frac{BC}{IE}$, thay vào $(1)$ ta thu được:

$$\frac{HI}{HD} = \frac{EI}{EC}.$$

Theo định lý Thales đảo trong $\triangle ICD$, suy ra $HE \parallel CD$. Mà $CD \parallel AB$ nên $HE \parallel AB$.

**HỒ QUANG VINH**

---

### Bài T9/554
*Cho ba số thực $a, b, c \in \left[\frac{1}{2}; 2\right]$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{|ab(a - b) + bc(b - c) + ca(c - a)|}{abc}.$$

**Lời giải.** Do tính đối xứng của $P$ theo $a, b, c$, không mất tính tổng quát giả sử $\frac{1}{2} \le a \le b \le c \le 2$. Khi đó:

$$P = \frac{(b - a)(c - b)(c - a)}{abc} = \left(\frac{b}{a} - 1\right)\left(\frac{c}{b} - 1\right)\left(1 - \frac{a}{c}\right).$$

**Cách 1.** Đặt $x = \frac{b}{a} \ge 1$, $y = \frac{c}{b} \ge 1$, suy ra $xy = \frac{c}{a} \le 4$. Đặt $t = \sqrt{xy} \in [1; 2]$. Ta có:

$$(x - 1)(y - 1) = xy - (x + y) + 1 \le t^2 - 2t + 1 = (t - 1)^2.$$

Do đó:

$$P = (x - 1)(y - 1)\left(1 - \frac{1}{xy}\right) \le (t - 1)^2\left(1 - \frac{1}{t^2}\right) = \frac{(t - 1)^3(t + 1)}{t^2}.$$

Hàm $f(t) = (t - 1)^2\left(1 - \frac{1}{t^2}\right)$ đồng biến trên $[1; 2]$ nên $P \le f(2) = 1^2 \cdot \left(1 - \frac{1}{4}\right) = \frac{3}{4}$.

**Cách 2.** Vì $\frac{1}{2} \le a \le b \le c \le 2$ nên $\frac{b}{a} \le 2b$, $\frac{c}{b} \le \frac{2}{b}$ và $\frac{a}{c} \ge \frac{1}{4}$, suy ra:

$$P \le (2b - 1)\left(\frac{2}{b} - 1\right)\left(1 - \frac{1}{4}\right) = \frac{3}{4} \cdot \frac{-2b^2 + 5b - 2}{b} = \frac{3}{4} \cdot \frac{-2(b - 1)^2 + b}{b} \le \frac{3}{4}.$$

Đẳng thức xảy ra khi và chỉ khi $a = \frac{1}{2}, b = 1, c = 2$ (và các hoán vị). Vậy $\max P = \frac{3}{4}$.

**NGUYỄN TIẾN LÂM**

---

### Bài T10/554
*Tìm giá trị nhỏ nhất của biểu thức $E = a^2 + b^2$, trong đó $a, b$ là các số nguyên dương sao cho $a^2 + b^2$ chia hết cho $2023$.*

**Lời giải.** *(Theo bạn Nguyễn Thanh Hải, 12T1, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*

Ta phân tích $2023 = 7 \times 17^2 = 7 \times 289$. Vì $2023 \mid (a^2 + b^2)$ nên $7 \mid (a^2 + b^2)$ và $289 \mid (a^2 + b^2)$.

Ta chứng minh $7 \mid a$ và $7 \mid b$. Thật vậy, giả sử ít nhất một trong hai số $a, b$ không chia hết cho $7$; khi đó từ $7 \mid (a^2 + b^2)$ suy ra cả $a$ và $b$ đều không chia hết cho $7$. Theo định lý Fermat nhỏ, $a^6 \equiv 1 \pmod{7}$ và $b^6 \equiv 1 \pmod{7}$, suy ra $a^6 + b^6 \equiv 2 \pmod{7}$, mâu thuẫn vì $a^2 + b^2 \mid a^6 + b^6$ nên $7 \mid (a^6 + b^6)$.

Do đó $7 \mid a$ và $7 \mid b$, suy ra $49 \mid (a^2 + b^2)$. Vì $\gcd(49, 289) = 1$, ta có $49 \times 289 = 14161$ chia hết $a^2 + b^2$, tức là $E = a^2 + b^2 \ge 14161$.

Mặt khác, vì $289 = 8^2 + 15^2$ nên với $a = 7 \times 8 = 56$ và $b = 7 \times 15 = 105$, ta có $a^2 + b^2 = 56^2 + 105^2 = 14161$ chia hết cho $2023$.

Vậy giá trị nhỏ nhất của $E$ là $14161$.

**ĐẶNG HÙNG THẮNG**

---

### Bài T11/554
*Tìm tất cả các hàm số $f : \mathbb{Q} \to \mathbb{Q}$ thỏa mãn $f(1) = 3$ và*

$$f(xy) + 2f(x + y) = f(x)f(y) + 2, \quad \forall x, y \in \mathbb{Q}.$$

**Lời giải.** Thay $y = 1$ vào phương trình hàm, sử dụng $f(1) = 3$, ta được:

$$f(x) + 2f(x + 1) = 3f(x) + 2 \Leftrightarrow f(x + 1) = f(x) + 1, \quad \forall x \in \mathbb{Q}.$$

Bằng quy nạp theo $n \in \mathbb{Z}$, ta dễ dàng suy ra:

$$f(x + n) = f(x) + n, \quad \forall x \in \mathbb{Q},\ \forall n \in \mathbb{Z}.$$

Đặc biệt, với $x = 1$ ta có $f(n + 1) = n + 3$, tức là $f(n) = n + 2,\ \forall n \in \mathbb{Z}$.

Với mọi $n \in \mathbb{Z}^*$, thay $x = n, y = \frac{1}{n}$ vào phương trình hàm ban đầu:

$$f(1) + 2f\left(n + \frac{1}{n}\right) = f(n)f\left(\frac{1}{n}\right) + 2.$$

Vì $f(1) = 3$, $f\left(n + \frac{1}{n}\right) = f\left(\frac{1}{n}\right) + n$ và $f(n) = n + 2$, phương trình trên trở thành:

$$3 + 2\left(f\left(\frac{1}{n}\right) + n\right) = (n + 2)f\left(\frac{1}{n}\right) + 2 \Leftrightarrow n f\left(\frac{1}{n}\right) = 2n + 1 \Leftrightarrow f\left(\frac{1}{n}\right) = \frac{1}{n} + 2.$$

Cuối cùng, với mọi $m \in \mathbb{Z}$ và $n \in \mathbb{Z}^*$, thay $x = m, y = \frac{1}{n}$ vào phương trình hàm ban đầu:

$$f\left(\frac{m}{n}\right) + 2f\left(m + \frac{1}{n}\right) = f(m)f\left(\frac{1}{n}\right) + 2.$$

Sử dụng $f\left(m + \frac{1}{n}\right) = m + \frac{1}{n} + 2$, $f(m) = m + 2$, $f\left(\frac{1}{n}\right) = \frac{1}{n} + 2$, ta thu được:

$$f\left(\frac{m}{n}\right) + 2\left(m + \frac{1}{n} + 2\right) = (m + 2)\left(\frac{1}{n} + 2\right) + 2 \Leftrightarrow f\left(\frac{m}{n}\right) = \frac{m}{n} + 2.$$

Thử lại thấy hàm $f(x) = x + 2$ thỏa mãn tất cả điều kiện bài toán.

*Kết luận:* Tất cả các hàm cần tìm là $f(x) = x + 2,\ \forall x \in \mathbb{Q}$.

**NGUYỄN VĂN MẬU**

---

### Bài T12/554
*Cho tam giác nhọn không cân $ABC$ ngoại tiếp đường tròn $(I)$. $D, E, F$ lần lượt là tiếp điểm của $(I)$ và $BC, CA, AB$. $P$ là hình chiếu vuông góc của $D$ trên $EF$. $DP$ cắt $(I)$ tại điểm thứ hai $K$. $L$ là hình chiếu vuông góc của $A$ trên $IK$. Đường tròn ngoại tiếp các tam giác $LEC, LFB$ cắt $(I)$ lần thứ hai tương ứng tại $M, N$. Chứng minh rằng $M, N, P$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ bài T12/554">
  <figcaption>Hình vẽ bài T12/554</figcaption>
</figure>

**Lời giải.** *(Dựa trên lời giải của bạn Phan Trung Trực, 11T, THPT chuyên Lê Quý Đôn, Bình Định)*

Trong bài ký hiệu $(XYZ)$ là đường tròn đi qua ba điểm $X, Y, Z$. Gọi $X$ là giao điểm thứ hai (khác $I$) của đường tròn $(AEF)$ và $IP$; $Y$ là giao điểm thứ hai (khác $L$) của các đường tròn $(LFB), (LEC)$. $ME$ cắt $NF$ tại $Z$.

Dễ thấy các điểm $A, L, E, F$ cùng thuộc một đường tròn. Ta có:

$$(YL, YB) \equiv (FL, FB) \equiv (FL, FA) \equiv (EL, EA) \equiv (EL, EC) \equiv (YL, YC) \pmod{\pi}.$$

Suy ra $Y, B, C$ thẳng hàng. Ta có:

$$(KL, KD) \equiv (IL, IA) \equiv (FL, FA) \equiv (FL, FB) \equiv (YL, YB) \equiv (YL, YD) \pmod{\pi}.$$

Điều đó có nghĩa $Y, L, K, D$ cùng thuộc một đường tròn.

Vì $Z$ là tâm đẳng phương của các đường tròn $(LFB), (LEC), (I)$ nên các điểm $Z, Y, L$ thẳng hàng. Vì $Z$ là tâm đẳng phương của các đường tròn $(LYDK), (LEC), (I)$ nên các điểm $Z, K, D$ thẳng hàng. Ta có:

$$(YZ, YD) \equiv (YL, YD) \equiv (KL, KD) \equiv (KI, KD) \equiv (DK, DI) \equiv (IA, ID) \pmod{\pi}.$$

Chú ý rằng $YD \perp ID$, suy ra $YZ \perp IA$. Do đó $YZ \perp ZD \quad (1)$.

Vì $IK^2 = IE^2 = \overline{IP}\cdot\overline{IX}$ (kết quả quen thuộc), nên $IK$ tiếp xúc với đường tròn $(XKP)$. Ta có:

$$(XK, XI) \equiv (KI, KP) \equiv (IL, IA) \equiv (XL, XA) \pmod{\pi}.$$

Điều đó có nghĩa:

$$(XK, XL) \equiv (XI, XA) \equiv \frac{\pi}{2} \pmod{\pi}. \quad (2)$$

Từ $(1)$ và $(2)$, ta có $(ZL, ZK) \equiv (XL, XK) \pmod{\pi}$. Suy ra $L, X, Z, K$ cùng thuộc một đường tròn. Khi đó:

$$(XL, XZ) \equiv (KL, KZ) \equiv (IL, IA) \equiv (XL, XA) \pmod{\pi}.$$

Vậy $Z, K, P$ thẳng hàng *(thực chất $X, Z, A$ thẳng hàng và $Z, K, P$ thẳng hàng)*.

Xét cực và đối cực qua đường tròn $(I)$. Với mỗi điểm $T$, ký hiệu $\Delta_T$ là đường đối cực của điểm $T$ đối với đường tròn $(I)$.

Vì $\overline{IX}\cdot\overline{IP} = IE^2$ nên $X \in \Delta_P$. Mà $P \in EF \equiv \Delta_A$, nên $A \in \Delta_P$. Do đó $\Delta_P \equiv AX$.

Vì $Z \in AX \equiv \Delta_P$, nên $P \in \Delta_Z$. Chú ý rằng $EF, MN, \Delta_Z$ đồng quy, ta suy ra $P$ thuộc $MN$.

*Nhận xét:* Có 8 bạn gửi lời giải đúng cho bài T12/554 đến từ các tỉnh Hà Tĩnh, Quảng Bình, Bình Định, Kiên Giang và Bà Rịa – Vũng Tàu.

**LƯU CÔNG ĐÔNG**

---

### Bài L1/554
*Một vật dao động điều hoà có đồ thị của vận tốc theo thời gian như hình dưới. Hãy viết phương trình của gia tốc của vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-l1.svg' | relative_url }}" alt="Đồ thị vận tốc theo thời gian bài L1/554">
  <figcaption>Đồ thị $v(t)$ bài L1/554</figcaption>
</figure>

**Lời giải.** Phương trình dao động của vật có dạng: $x = A\cos(\omega t + \varphi)$. Từ đồ thị ta xác định được:

$$v_{\max} = \omega A = 10\pi \text{ cm/s}.$$

Tại thời điểm $t = 0$ vật có vận tốc $v = 5\pi\sqrt{3}\text{ cm/s}$. Vì $v > 0$ và đang tăng dần, do vậy vật đang ở phía âm của hệ trục và chuyển động về vị trí cân bằng. Điều này nghĩa là khi $t = 0$, ta có:

$$\begin{cases} x = A\cos\varphi < 0 \\ v = -A\omega\sin\varphi = 5\pi\sqrt{3} > 0 \end{cases} \Rightarrow \begin{cases} \cos\varphi < 0 \\ \sin\varphi = -\dfrac{\sqrt{3} }{2} \end{cases} \Rightarrow \varphi = -\frac{2\pi}{3}.$$

Khi đó $x = -\frac{A}{2}$ theo chiều dương. Sau $\frac{1}{3}\text{ s}$, vật tới vị trí $x = 0$ và $v = v_{\max}$. Ta suy ra:

$$\frac{1}{3} = \frac{T}{12} \Rightarrow T = 4\text{ s} \Rightarrow \omega = \frac{2\pi}{T} = \frac{\pi}{2}\text{ (rad/s)}.$$

Từ $v_{\max} = \omega A = 10\pi \Rightarrow A = \frac{10\pi}{\omega} = 20\text{ cm}$.

Suy ra phương trình dao động của vật: $x = 20\cos\left(\frac{\pi}{2}t - \frac{2\pi}{3}\right)\text{ (cm)}$.

Phương trình gia tốc:

$$a = -5\pi^2\cos\left(\frac{\pi}{2}t - \frac{2\pi}{3}\right)\text{ (cm/s}^2\text{)}.$$

**ĐINH THỊ THÁI QUỲNH**

---

### Bài L2/554
*Cho mạch điện xoay chiều như hình dưới. Biết điện trở thuần $R = 120\sqrt{3}\ \Omega$, điện trở thuần của cuộn dây $r = 30\sqrt{3}\ \Omega$. Điện áp hai đầu đoạn mạch có biểu thức $u_{AB} = U_0\cos 100\pi t\text{ (V)}$, hiệu điện thế hiệu dụng giữa hai điểm $A, N$ là $U_{AN} = 300\text{ V}$ và giữa hai điểm $M, B$ là $U_{MB} = 60\sqrt{3}\text{ V}$. Điện áp tức thời $u_{AN}$ lệch pha $\frac{\pi}{2}$ so với $u_{MB}$. Viết biểu thức điện áp giữa hai đầu mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/554">
  <figcaption>Sơ đồ mạch điện bài L2/554</figcaption>
</figure>

**Lời giải.** Ta có:

$$\begin{cases} Z_{AN} = \dfrac{U_{AN} }{I} \\ Z_{MB} = \dfrac{U_{MB} }{I} \\ \tan\varphi_{AN}\cdot\tan\varphi_{MB} = -1 \end{cases} \Rightarrow \begin{cases} \sqrt{(r+R)^2 + Z_L^2} = \dfrac{U_{AN} }{I} \\ \sqrt{r^2 + (Z_L - Z_C)^2} = \dfrac{U_{MB} }{I} \\ \dfrac{Z_L}{R+r}\cdot\dfrac{Z_L - Z_C}{r} = -1 \end{cases}$$

Suy ra:

$$\begin{cases} \dfrac{\sqrt{(r+R)^2 + Z_L^2} }{\sqrt{r^2 + (Z_L - Z_C)^2} } = \dfrac{U_{AN} }{U_{MB} } = \dfrac{300}{60\sqrt{3} } \\ \dfrac{Z_L}{150\sqrt{3} }\cdot\dfrac{Z_L - Z_C}{30\sqrt{3} } = -1 \end{cases} \Rightarrow \begin{cases} Z_L = 150\ \Omega \\ Z_C = 240\ \Omega \end{cases} \Rightarrow I = \frac{U_{AN} }{Z_{AN} } = 1\text{ A}.$$

Do đó:

$$U_0 = I \cdot Z_{AB}\sqrt{2} = \sqrt{2}\sqrt{(150\sqrt{3})^2 + (90)^2} = 60\sqrt{42}\text{ V}.$$

Suy ra biểu thức điện áp giữa hai đầu đoạn mạch:

$$u = 60\sqrt{42}\cos(100\pi t)\text{ (V)}.$$

**NGUYỄN XUÂN QUANG**
