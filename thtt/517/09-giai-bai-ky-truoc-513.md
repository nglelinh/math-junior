---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/513 – T12/513, L1/513 – L2/513)"
slug: "09-giai-bai-ky-truoc-513"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 517
month: 7
year: 2020
magazine_pages: "24–32"
lang: vi
permalink: /thtt/517/09-giai-bai-ky-truoc-513/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/513
*Tìm các số nguyên tố $p, q, r$ thỏa mãn $p + q^2 + r^3 = 200$.*

**Lời giải.** Từ giả thiết $p + q^2 + r^3 = 200$ suy ra $r^3 < 200$, do đó $r \le 5$. Vì $r$ là số nguyên tố nên $r \in \{2, 3, 5\}$.
- Với $r = 5$: $p + q^2 = 75$ (lẻ), nên $p$ hoặc $q$ chẵn (bằng $2$). Nếu $p = 2 \Rightarrow q^2 = 73$ (loại). Nếu $q = 2 \Rightarrow p = 71$ (thỏa mãn).
- Với $r = 3$: $p + q^2 = 173$ (lẻ). Nếu $p = 2 \Rightarrow q^2 = 171$ (loại). Nếu $q = 2 \Rightarrow p = 169 = 13^2$ (loại).
- Với $r = 2$: $p + q^2 = 192$ (chẵn) $\Rightarrow p, q$ cùng lẻ, $q^2 < 192 \Rightarrow q \le 13$. Thử $q \in \{3, 5, 7, 11, 13\}$ cho các nghiệm $(p; q; r)$ là $(167; 5; 2)$, $(71; 11; 2)$, $(23; 13; 2)$.

Vậy bài toán có $4$ bộ nghiệm $(p; q; r)$ là $(71; 2; 5)$, $(167; 5; 2)$, $(71; 11; 2)$, $(23; 13; 2)$.

*NGUYỄN VIỆT HẢI*

---

### Bài T2/513
*Cho số thực $P = \dfrac{2^2 + 1}{2^2 + 3 \cdot 2 + 4} \cdot \dfrac{3^2 + 1}{3^2 + 3 \cdot 3 + 4} \cdots \dfrac{98^2 + 1}{98^2 + 3 \cdot 98 + 4}$ (tích $97$ phân số). Chứng minh $\dfrac{6}{10^6} < P < \dfrac{2}{83325}$.*

**Lời giải.** Với $a, b, k \in \mathbb{N}^*$ và $a > b > k$ thì $\dfrac{b}{a} > \dfrac{b - k}{a - k}$. Áp dụng với $k = 2$:
$$\frac{n^2 + 1}{n^2 + 3n + 4} > \frac{n^2 - 1}{n^2 + 3n + 2} = \frac{(n - 1)(n + 1)}{(n + 1)(n + 2)} = \frac{n - 1}{n + 2}.$$
Suy ra $P > \dfrac{1}{4} \cdot \dfrac{2}{5} \cdot \dfrac{3}{6} \cdots \dfrac{97}{100} = \dfrac{1 \cdot 2 \cdot 3}{98 \cdot 99 \cdot 100} > \dfrac{6}{10^6}$.

Mặt khác, $\dfrac{n^2 + 1}{n^2 + 3n + 4} < \dfrac{n}{n + 3}$ ($\forall n \ge 2$) vì $n^3 + 3n^2 + n + 3 < n^3 + 3n^2 + 4n \Leftrightarrow n > 1$.
Do đó $P < \dfrac{2}{5} \cdot \dfrac{3}{6} \cdot \dfrac{4}{7} \cdots \dfrac{98}{101} = \dfrac{2 \cdot 3 \cdot 4}{99 \cdot 100 \cdot 101} = \dfrac{2}{83325}$.

*TRẦN HỮU NAM*

---

### Bài T3/513
*Tìm tất cả các số nguyên dương $a, b, c, d$ thỏa mãn $\begin{cases} a + b + c + d - 3 = ab \\ a + b + c + d - 3 = cd. \end{cases}$*

**Lời giải.** Cộng vế theo vế thu được $(a - 2)(b - 2) + (c - 2)(d - 2) = 2 \quad (*)$. Giả sử $a = \min\{a, b, c, d\}$, từ $(*)$ suy ra $-1 \le a - 2 \le 1$.
1. $a = 1 \Rightarrow b = c = d = 1$, được bộ $(1, 1, 1, 1)$.
2. $a = 2 \Rightarrow (c - 2)(d - 2) = 2 \Rightarrow (c, d) \in \{(4, 3), (3, 4)\}$ và $b = 6$, được $(2, 6, 3, 4)$, $(2, 6, 4, 3)$.
3. $a = 3 \Rightarrow b = c = d = 3$, được $(3, 3, 3, 3)$.

Hoán vị $a$ với $b$, $c$ với $d$ và cặp $(a, b)$ với $(c, d)$, thu được $10$ nghiệm: $(1,1,1,1)$, $(3,3,3,3)$, $(2,6,4,3)$, $(6,2,4,3)$, $(2,6,3,4)$, $(6,2,3,4)$, $(3,4,6,2)$, $(3,4,2,6)$, $(4,3,6,2)$, $(4,3,2,6)$.

*VŨ ĐÌNH HÒA*

---

### Bài T4/513
*Cho tứ giác $ABCD$ có $AB = AD$, $CB = CD$ và $\widehat{ABC} = 90^\circ$. Gọi $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tứ giác $ABCD$. Chứng minh rằng $R \ge r\sqrt{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-09-t4.svg' | relative_url }}" alt="Tứ giác ABCD nội tiếp (O; R) và ngoại tiếp (I; r)">
</figure>

**Lời giải (tổng quát cho tứ giác lưỡng tâm $ABCD$).** Đặt $AB = a, BC = b, CD = c, DA = d$. Vì $ABCD$ ngoại tiếp $(I; r)$ nên $a + c = b + d$, và $S_{ABCD} = \frac{1}{2}(a + b + c + d)r = (a + c)r$.
Lại có $2S_{ABCD} \le ab + cd$ và $2S_{ABCD} \le ad + bc \Rightarrow 4S_{ABCD} \le (a + c)(b + d) = (a + c)^2$.
Suy ra $S_{ABCD}^2 \ge 4r^2 S_{ABCD} \Rightarrow S_{ABCD} \ge 4r^2$.
Mặt khác $S_{ABCD} \le \frac{1}{2}AC \cdot BD \le 2R^2$, nên $2R^2 \ge 4r^2 \Leftrightarrow R \ge r\sqrt{2}$. Đẳng thức xảy ra khi $ABCD$ là hình vuông.

*NGUYỄN THANH HỒNG*

---

### Bài T5/513
*Cho các số thực dương $x, y, z$ thỏa mãn $\sqrt{x^2 + y^2} + \sqrt{y^2 + z^2} + \sqrt{z^2 + x^2} = 2020$. Tìm giá trị nhỏ nhất của $T = \dfrac{x^2}{y + z} + \dfrac{y^2}{z + x} + \dfrac{z^2}{x + y}$.*

**Lời giải.** Áp dụng $a + b \le \sqrt{2(a^2 + b^2)}$ và đặt $a = \sqrt{x^2 + y^2},\; b = \sqrt{y^2 + z^2},\; c = \sqrt{z^2 + x^2}$ ($a + b + c = 2020$):
$$T \ge \frac{1}{\sqrt{2}}\left(\frac{x^2}{b} + \frac{y^2}{c} + \frac{z^2}{a}\right) = \frac{1}{2\sqrt{2}}\left(\frac{a^2 + c^2 - b^2}{b} + \frac{a^2 + b^2 - c^2}{c} + \frac{b^2 + c^2 - a^2}{a}\right)$$
$$= \frac{1}{2\sqrt{2}}\left(\frac{a^2 + c^2}{b} + \frac{a^2 + b^2}{c} + \frac{b^2 + c^2}{a} - 2020\right) \ge \frac{1}{2\sqrt{2}}\left(\frac{2ac}{b} + \frac{2ab}{c} + \frac{2bc}{a} - 2020\right).$$
Theo Cauchy: $\left(\frac{ac}{b} + \frac{ab}{c}\right) + \left(\frac{ab}{c} + \frac{bc}{a}\right) + \left(\frac{ac}{b} + \frac{bc}{a}\right) \ge 2(a + b + c) = 4040$, suy ra $T \ge \frac{2020}{2\sqrt{2}} = 505\sqrt{2}$.
Đẳng thức đạt khi $x = y = z = \frac{1010\sqrt{2}}{3}$.

*NGUYỄN ANH DŨNG*

---

### Bài T6/513
*Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\sqrt{\dfrac{ab}{bc^2 + 1}} + \sqrt{\dfrac{bc}{ca^2 + 1}} + \sqrt{\dfrac{ca}{ab^2 + 1}} \le \dfrac{a + b + c}{\sqrt{2}}$.*

**Lời giải.** Thay $1 = abc$, vế trái trở thành $P = \frac{1}{\sqrt{c}}\sqrt{\frac{a}{c + a}} + \frac{1}{\sqrt{a}}\sqrt{\frac{b}{a + b}} + \frac{1}{\sqrt{b}}\sqrt{\frac{c}{b + c}}$.
Theo Bunyakovsky và bất đẳng thức $\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}$:
$$P^2 \le \left(\frac{1}{c} + \frac{1}{a} + \frac{1}{b}\right)\left(\frac{a}{c + a} + \frac{b}{a + b} + \frac{c}{b + c}\right).$$
Ta có $\left(\frac{1}{c} + \frac{1}{a} + \frac{1}{b}\right)\frac{a}{c + a} \le \frac{a + c}{ca}\cdot\frac{a}{c + a} + \frac{a}{4bc} = \frac{1}{c} + \frac{1}{4b} + \frac{a}{4bc} = ab + \frac{ca}{4} + \frac{a^2}{4}$.
Cộng ba đánh giá tương tự:
$$P^2 \le \frac{5}{4}(ab + bc + ca) + \frac{1}{4}(a^2 + b^2 + c^2) = \frac{1}{2}(a + b + c)^2 - \frac{1}{8}[(a - b)^2 + (b - c)^2 + (c - a)^2] \le \frac{(a + b + c)^2}{2}.$$
Suy ra $P \le \frac{a + b + c}{\sqrt{2}}$. Đẳng thức xảy ra khi $a = b = c = 1$.

*NGUYỄN MINH ĐỨC*

---

### Bài T7/513
*Giải hệ phương trình trên tập số thực:*
$$\begin{cases} x \notin (-\pi; \pi) & (1) \\ \sin y - \sin x = \dfrac{2xy(\pi + x)}{\pi^2 + x^2} & (2) \\ y^3 + \pi^3 = x^3 - 3\pi xy & (3) \end{cases}$$

**Lời giải.** Phương trình $(3) \Leftrightarrow [(y + \pi)^3 - x^3] - 3\pi y(y + \pi) + 3\pi xy = 0 \Leftrightarrow (y + \pi - x)(y^2 + \pi^2 + x^2 - y\pi + x\pi + xy) = 0$.
- Nếu $y^2 + \pi^2 + x^2 - y\pi + x\pi + xy = 0 \Leftrightarrow \left(x + \frac{y + \pi}{2}\right)^2 + \frac{3}{4}(y - \pi)^2 = 0 \Leftrightarrow x = -\pi,\; y = \pi$ (thỏa mãn $(1), (2)$).
- Nếu $y = x - \pi$: thay vào $(2)$ được $\sin x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2} = 0 \quad (2')$. Đặt $f(x) = \sin x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2}$ (hàm lẻ). Với $x \ge \pi$, đặt $u = \pi - x \le 0 \Rightarrow \sin x = \sin(\pi - x) \ge \pi - x$, nên $f(x) \ge \pi - x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2} = \frac{\pi(\pi - x)^2}{\pi^2 + x^2} \ge 0$. Đẳng thức tại $x = \pi$ ($y = 0$), và do tính lẻ nên $x = -\pi$ ($y = -2\pi$) cũng là nghiệm.

Vậy hệ có $3$ nghiệm: $(-\pi; \pi),\; (\pi; 0),\; (-\pi; -2\pi)$.

*TẠ DUY PHƯỢNG*

---

### Bài T8/513
*Cho đường tròn $(O)$ và điểm $P$ nằm trong đường tròn không trùng $O$. Đường thẳng $\Delta$ di động qua $P$ (không qua $O$) cắt $(O)$ tại $E, F$. Tiếp tuyến tại $E, F$ của $(O)$ cắt nhau tại $T$. Gọi $S$ là giao điểm của đoạn thẳng $TP$ với $(O)$, $\omega$ là đường tròn qua $S, T$ đồng thời tiếp xúc với $(O)$. Chứng minh $\omega$ luôn đi qua một điểm cố định khi $\Delta$ di động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-09-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/513">
</figure>

**Lời giải.** Gọi $M$ là trung điểm $EF$, kẻ $ON \perp ST$ ($N \in ST$), $K = ON \cap EF$. Vì $P$ là trực tâm $\triangle TOK$ nên $OP \perp KT \quad (1)$.
Trong $\triangle OET$ vuông có $OE^2 = \overline{OM} \cdot \overline{OT} = \overline{ON} \cdot \overline{OK}$ và $OE = OS \Rightarrow OS^2 = \overline{ON} \cdot \overline{OK}$, suy ra $\triangle SOK$ vuông tại $S$, nên $KS$ tiếp xúc với $(O)$ và $\omega$ tại $S$.
Gọi $H$ là giao điểm thứ hai của $KT$ với $\omega$, ta có $KS^2 = \overline{KT} \cdot \overline{KH} = \overline{KN} \cdot \overline{KO} \Rightarrow ONHT$ nội tiếp $\Rightarrow \widehat{OHT} = \widehat{ONT} = 90^\circ \Rightarrow OH \perp TK \quad (2)$.
Từ $(1), (2)$ suy ra $O, P, H$ thẳng hàng. Tứ giác $MPHT$ nội tiếp nên $\overline{OP} \cdot \overline{OH} = \overline{OM} \cdot \overline{OT} = OE^2$ (không đổi), suy ra $H$ cố định.

*HỒ QUANG VINH*

---

### Bài T9/513
*Cho các số thực $x, y, z$ sao cho $x + y + z = 0$. Tìm giá trị nhỏ nhất của $S = \dfrac{1}{4e^{2x} - 2e^x + 1} + \dfrac{1}{4e^{2y} - 2e^y + 1} + \dfrac{1}{4e^{2z} - 2e^z + 1}$.*

**Lời giải.** Đặt $a = e^x, b = e^y, c = e^z > 0 \Rightarrow abc = 1$. Khi đó:
$$S = \sum \frac{1/a^2}{4 - \frac{2}{a} + \frac{1}{a^2}} \ge \frac{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2}{12 - 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}}.$$
Mà $\sum \left(a + \frac{1}{a}\right) \ge 6 \Leftrightarrow \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge 6 \Leftrightarrow \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 \ge 12 - 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} > 0$.
Suy ra $S \ge 1$. Đẳng thức xảy ra khi $x = y = z = 0$.

*PHẠM THỊ BẠCH NGỌC*

---

### Bài T10/513
*Cho ba dãy số $(a_n), (b_n), (c_n)$ xác định bởi $a_0 = 2, b_0 = 9, c_0 = 2020$ và:*
$$\begin{cases} a_n = -\frac{1}{4}a_{n-1} + \frac{1}{2}b_{n-1} + \frac{1}{2}c_{n-1} \\ b_n = \frac{1}{2}a_{n-1} - \frac{1}{4}b_{n-1} + \frac{1}{2}c_{n-1} \\ c_n = \frac{1}{2}a_{n-1} + \frac{1}{2}b_{n-1} - \frac{1}{4}c_{n-1} \end{cases} \quad \forall n = 1, 2, \dots$$
*Tìm $\lim a_n, \lim b_n, \lim c_n$ và tổng quát hóa bài toán.*

**Lời giải.** Xét $d_n = a_n^2 + b_n^2 + c_n^2$. Ta tính được $d_n = \frac{9}{16}(a_{n-1}^2 + b_{n-1}^2 + c_{n-1}^2) = \left(\frac{9}{16}\right)^n (2^2 + 9^2 + 2020^2) \to 0$, nên $\lim a_n = \lim b_n = \lim c_n = 0$.
(Cách 2: $a_n + b_n + c_n = \left(\frac{3}{4}\right)^n \cdot 2031$, từ đó tìm được công thức tổng quát $a_n = -675\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n$, $b_n = -675\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n$, $c_n = 1343\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n$).

*NGUYỄN VĂN MẬU*

---

### Bài T11/513
*Cho $h$ là số nguyên dương sao cho $2^h + 1 = p$ là số nguyên tố. Tìm số nguyên dương $k$ nhỏ nhất sao cho $2^k - 1$ chia hết cho $p$.*

**Lời giải.** Ta có $2^h \equiv -1 \pmod p \Rightarrow 2^{2h} \equiv 1 \pmod p$. Gọi $k = \text{ord}_p 2$, suy ra $k \mid 2h$.
- Nếu $k \le h$ thì $2^k - 1 < 2^h + 1 = p$ (loại), nên $k > h$.
- Nếu $k$ lẻ thì $k \mid h \Rightarrow 2^h \equiv 1 \pmod p \Rightarrow p = 2$ (loại).
Vậy $k = 2t$ với $t \mid h$. Khi đó $p \mid (2^t - 1)(2^t + 1)$, mà $2^t - 1 < p$ nên $p \mid 2^t + 1 \Rightarrow t = h \Rightarrow k = 2h$.

*ĐẶNG HÙNG THẮNG*

---

### Bài T12/513
*$(D)$ và $(O)$ là hai đường tròn tiếp xúc nhau tại $X$. Nếu tiếp xúc trong thì $(D)$ nằm trong $(O)$. $A \in (D)$ khác $X$ sao cho tiếp tuyến với $(D)$ tại $A$ cắt $(O)$ tại hai điểm (hoặc trùng nhau), $B$ là một trong các giao điểm đó. Chứng minh trục đẳng phương của $(O)$ và $(B, BA)$ là một tiếp tuyến của $(D)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-09-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/513">
</figure>

**Lời giải.** Gọi $P$ là giao điểm thứ hai của $XB$ và $(D)$; $Q$ là giao điểm thứ hai của $AP$ và $(B, BA)$; $\Delta$ là tiếp tuyến với $(D)$ tại $P$.
Vì $(O)$ và $(D)$ tiếp xúc nhau tại $X$ nên $OB \parallel DP$, suy ra $\Delta \perp OB$ tại $P \quad (1)$.
Vì $BQ = BA$ và $BA$ tiếp xúc với $(D)$ tại $A$ nên $(QA, QB) \equiv (AB, AQ) \equiv (AB, AP) \equiv (XA, XP) \equiv (XA, XB) \pmod{\pi}$, suy ra $A, X, B, Q$ đồng viên. Do đó $\mathcal{P}_{P/(O)} = \overline{PX} \cdot \overline{PB} = \overline{PA} \cdot \overline{PQ} = \mathcal{P}_{P/(B, BA)} \quad (2)$.
Từ $(1)$ và $(2)$ suy ra $\Delta$ là trục đẳng phương của $(O)$ và $(B, BA)$.

*NGUYỄN MINH HÀ*

---

### Bài L1/513
*Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua nguồn âm $S$ và ở cùng một phía so với nguồn âm. Nguồn âm đẳng hướng, môi trường không hấp thụ âm. Biết $L_A = 50\text{ dB}$, $L_B = 30\text{ dB}$, $C$ thuộc đoạn $AB$ sao cho $CB = 2CA$. Tính $L_C$.*

**Lời giải.** $L_A - L_B = 10\lg\left(\frac{SB}{SA}\right)^2 = 20 \Rightarrow SB = 10SA \Rightarrow SC = 4SA$.
Khi đó $L_A - L_C = 10\lg\left(\frac{SA}{SC}\right)^2 \approx 12\text{ dB} \Rightarrow L_C = L_A - 12 = 38\text{ dB}$.

*NGUYỄN XUÂN QUANG*

---

### Bài L2/513
*Trong thí nghiệm giao thoa Y-âng với $a = 2\text{ mm}$, $D = 2\text{ m}$, ánh sáng trắng có $\lambda \in [0{,}39\;\mu\text{m};\; 0{,}76\;\mu\text{m}]$. Khoảng cách gần nhất từ nơi có hai vân màu đơn sắc khác nhau trùng nhau đến vân sáng trung tâm là bao nhiêu?*

**Lời giải.** Vị trí trùng gần vân trung tâm nhất ứng với vân sáng bậc $(k + 1)$ của bức xạ tím ($\lambda_t = 0{,}39\;\mu\text{m}$) trùng với vân sáng bậc $k$ của bức xạ $\lambda$:
$$\lambda = \frac{k + 1}{k}\lambda_t \le 0{,}76\;\mu\text{m} \Rightarrow k \ge 1{,}05 \Rightarrow k_{\min} = 2.$$
Vậy $x_{\min} = (2 + 1)\frac{\lambda_t D}{a} = \frac{3 \cdot 0{,}39 \cdot 10^{-6} \cdot 2}{2 \cdot 10^{-3}} = 1{,}17 \cdot 10^{-3}\text{ m} = 1{,}17\text{ mm}$.

*ĐINH THỊ THÁI QUỲNH*
