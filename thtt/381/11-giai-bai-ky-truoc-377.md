---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 377)"
slug: "11-giai-bai-ky-truoc-377"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 381
month: "03"
year: 2009
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/381/11-giai-bai-ky-truoc-377/
---

### Bài T1/377

*Cho $A = \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dots + \dfrac{1}{2007} + \dfrac{1}{2008}$; $B = \dfrac{2007}{1} + \dfrac{2006}{2} + \dfrac{2005}{3} + \dots + \dfrac{2}{2006} + \dfrac{1}{2007}$. Tính $\dfrac{B}{A}$.*

**Lời giải.** Tách $2007$ bằng tổng của $2007$ số $1$ và biến đổi như sau:

$$\begin{aligned}
B &= \frac{2007}{1} + \frac{2006}{2} + \frac{2005}{3} + \dots + \frac{2}{2006} + \frac{1}{2007} \\
&= \left(1 + \frac{2006}{2}\right) + \left(1 + \frac{2005}{3}\right) + \dots + \left(1 + \frac{2}{2006}\right) + \left(1 + \frac{1}{2007}\right) + 1 \\
&= \frac{2008}{2} + \frac{2008}{3} + \dots + \frac{2008}{2006} + \frac{2008}{2007} + \frac{2008}{2008} \\
&= 2008\left(\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2006} + \frac{1}{2007} + \frac{1}{2008}\right) = 2008A.
\end{aligned}$$

Suy ra $\dfrac{B}{A} = 2008$. $\square$

**Nhận xét.** Có thể biến đổi mỗi số hạng của $B$ thành $\dfrac{2008 - n}{n} = \dfrac{2008}{n} - 1$ với $n = 1, 2, \dots, 2007$ rồi đặt $2008$ làm thừa số chung. *(Tuyên dương các bạn có lời giải đúng, gọn đến từ Phú Thọ, Vĩnh Phúc, Hà Nam, Nam Định, Hải Phòng, Nghệ An, Hà Tĩnh, Đà Nẵng.)* — **Việt Hải**

---

### Bài T2/377

*Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M$ là điểm tùy ý trên cạnh $BC$ ($M$ khác $B, C$ và $M$ không là trung điểm $BC$). Từ $B, C$ kẻ các đường thẳng theo thứ tự vuông góc với $AM$ tại $H$ và $K$. Qua $C$ kẻ đường thẳng song song với $AM$ cắt $BH$ tại $N$, $AN$ cắt $CK$ tại $P$, $BP$ cắt $AM$ tại $I$. Chứng minh rằng $IB = IP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-t2-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T2/377 — Tam giác vuông cân ABC và các điểm H, K, N, P, I">
  <figcaption>Hình vẽ Bài T2/377</figcaption>
</figure>

**Lời giải.** Có hai trường hợp xảy ra là $BM > CM$ và $BM < CM$. Cả hai trường hợp đó, ta đều chứng minh như sau:

Hai tam giác vuông $BHA$ và $AKC$ có $AB = AC$ (do $\triangle ABC$ vuông cân), $\widehat{BAH} = \widehat{ACK}$ (vì cùng phụ với $\widehat{CAH}$). Vậy $\triangle BHA = \triangle AKC$, suy ra $BH = AK$ và $AH = CK$ $(*)$.

Lại có tứ giác $CKHN$ là hình chữ nhật (vì có bốn góc vuông) nên $CK = HN$. Kết hợp với $(*)$, ta được $AH = HN$ hay tam giác $AHN$ vuông cân tại $H$, suy ra $\widehat{KAP} = 45^\circ$, do đó tam giác $AKP$ vuông cân tại $K$, dẫn đến $AK = KP$.

Kết hợp với $(*)$, suy ra $BH = KP$. Hai tam giác vuông $BHI$ và $PKI$ có $BH = PK$, $\widehat{BIH} = \widehat{PIK}$ (đối đỉnh) nên bằng nhau, do đó $BI = IP$. $\square$

**Nhận xét.** Cần vẽ hình chính xác và lưu ý thứ tự đỉnh tương ứng khi viết hai tam giác bằng nhau hoặc đồng dạng. *(Tuyên dương các bạn có lời giải tốt đến từ Hà Tĩnh, Phú Thọ, Bắc Giang, Bắc Ninh, Hà Nội, Nghệ An, Quảng Trị.)* — **Phan Thị Minh Nguyệt**

---

### Bài T3/377

*Cho $a, b, c, d, e$ là các số tự nhiên thỏa mãn $a^4 + b^4 + c^4 + d^4 + e^4 = 2009^{2008}$. Chứng minh rằng $abcde$ chia hết cho $10^4$.*

**Lời giải.** *(Theo một số bạn).* Dễ thấy rằng với số tự nhiên $n$ tùy ý thì:

- $n^2$ chia $8$ dư $0, 1$, hoặc $4$. Do đó $n^4$ chia $8$ dư $0$ hoặc $1$. $(1)$
- $n^2$ chia $5$ dư $0, 1$, hoặc $4$. Do đó $n^4$ chia $5$ dư $0$ hoặc $1$. $(2)$

Trở lại với bài toán, ta có: $2009$ chia $8$ dư $1$ nên $2009^{2008}$ chia $8$ dư $1$. Do đó $a^4 + b^4 + c^4 + d^4 + e^4$ chia $8$ dư $1$. Kết hợp với $(1)$ suy ra $4$ trong $5$ số $a^4, b^4, c^4, d^4, e^4$ chia hết cho $8$, số còn lại chia $8$ dư $1$. Vậy trong các số tự nhiên $a, b, c, d, e$ có $4$ số chẵn. Do đó $abcde \;\vdots\; 2^4$. $(3)$

Tương tự, vì $2009^{2008}$ chia $5$ dư $1$ nên $a^4 + b^4 + c^4 + d^4 + e^4$ chia $5$ dư $1$. Kết hợp với $(2)$ suy ra $4$ trong $5$ số chia hết cho $5$, số còn lại chia $5$ dư $1$. Vậy có $4$ số chia hết cho $5$, nên $abcde \;\vdots\; 5^4$. $(4)$

Do $(2^4, 5^4) = 1$, từ $(3)$ và $(4)$ suy ra $abcde \;\vdots\; 10^4$. $\square$

**Nhận xét.** Cũng có thể xét modulo $16$ ($n$ chẵn $\Rightarrow n^4 \vdots 16$; $n$ lẻ $\Rightarrow n^4 \equiv 1 \pmod{16}$) và modulo $5$. *(Tuyên dương các bạn có lời giải tốt đến từ Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hải Phòng, Nghệ An, Quảng Trị.)* — **Trần Hữu Nam**

---

### Bài T4/377

*Cho $a, b, c$ là các số thực dương thỏa mãn $a \ge b \ge c$. Chứng minh bất đẳng thức*

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

**Lời giải.**

**Cách 1** *(Theo đa số các bạn).* Nhận thấy

$$\begin{aligned}
(a^3 b + b^3 c + c^3 a) - (ab^3 + bc^3 + ca^3) &= ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - b^2 + b^2 - a^2) \\
&= (a^2 - b^2)(ab - ca) + (b^2 - c^2)(bc - ca) \\
&= (a - b)(b - c)(a^2 + ab) + (b - c)(b - a)(bc + c^2) \\
&= (a - b)(b - c)(a - c)(a + b + c).
\end{aligned}$$

Do $a \ge b \ge c > 0$ nên $(a - b)(b - c)(a - c)(a + b + c) \ge 0$, suy ra

$$a^3 b + b^3 c + c^3 a \ge ab^3 + bc^3 + ca^3. \qquad (1)$$

Áp dụng BĐT Cauchy cho hai số dương: $a^3 b + ab^3 \ge 2a^2 b^2$; $b^3 c + bc^3 \ge 2b^2 c^2$; $c^3 a + ca^3 \ge 2c^2 a^2$, nên

$$(a^3 b + b^3 c + c^3 a) + (ab^3 + bc^3 + ca^3) \ge 2(a^2 b^2 + b^2 c^2 + c^2 a^2). \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $2(a^3 b + b^3 c + c^3 a) \ge 2(a^2 b^2 + b^2 c^2 + c^2 a^2)$, tức $a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**Cách 2.** Ta có $a \ge b \ge c > 0$ nên $a^2 b(a - b) \ge ab^2(a - b)$ và $c^2 a(c - a) \ge abc(c - a)$. Do đó

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge ab^2(a - b) + b^2 c(b - c) + abc(c - a) = b(a - b)(b - c)(a - c) \ge 0. \quad \square$$

**Nhận xét.** Đặc biệt, bạn *Lê Văn Tú* (9A2, THPT Yên Lạc, Vĩnh Phúc) đã nêu và giải được bài toán tổng quát: *Với mọi số nguyên dương $n$ và $a \ge b \ge c > 0$, luôn có $a^n b(a - b) + b^n c(b - c) + c^n a(c - a) \ge 0$.* *(Tuyên dương các bạn có lời giải chặt chẽ đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nam Định, Nghệ An, Quảng Trị, Quảng Ngãi.)* — **Phạm Thị Bạch Ngọc**

---

### Bài T5/377

*Từ hai điểm $A$ và $B$ ($A \neq B$) nằm ngoài đường tròn $(O)$ kẻ các tiếp tuyến $AM, BN$ tới đường tròn ($M, N$ là các tiếp điểm, $M \neq N$). Chứng minh rằng, nếu $AM = BN$ thì đường thẳng $MN$ hoặc song song với $AB$ hoặc đi qua trung điểm của $AB$.*

**Lời giải.**

a) Xét trường hợp $AM \parallel BN$: Vì $AM = BN$ nên hoặc tứ giác $AMNB$ hoặc tứ giác $AMBN$ là hình bình hành, suy ra $MN$ hoặc song song với $AB$ hoặc đi qua trung điểm của $AB$ (Hình 1a, 1b).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-t5-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hai trường hợp AM song song BN">
  <figcaption>Hình 1 (Bài T5/377)</figcaption>
</figure>

b) Xét trường hợp $AM$ cắt $BN$ tại $C$. Nếu đường thẳng $MN$ không song song với $AB$ thì nó phải cắt $AB$, chẳng hạn tại $K$ (Hình 2). Trên tia $AM$ lấy điểm $D$ ($D \neq A$) sao cho $MD = MA$. Vì $MC = NC$ và $MD = BN = MA$ nên $CB = CD$, tức tam giác $BCD$ cân tại $C$, do đó $\widehat{B_1} = \widehat{D_1} = \widehat{CMN} = \widehat{CNM}$, suy ra $MN \parallel BD$.

Mặt khác, do $MA = MD$ nên $MK$ là đường trung bình của tam giác $ABD$. Vậy $K$ là trung điểm của $AB$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-t5-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp AM cắt BN tại C">
  <figcaption>Hình 2 (Bài T5/377)</figcaption>
</figure>

**Nhận xét.** Ngoài cách giải trên, ở trường hợp b) có thể kẻ qua $B$ đường thẳng song song với $MA$ cắt $MN$ tại $D$ rồi chứng minh $AMBD$ là hình bình hành. Một số bạn xét thiếu trường hợp $AM \parallel BN$ hoặc chỉ vẽ 1 trong 2 hình 1a, 1b. *(Tuyên dương các bạn có lời giải tốt đến từ Bắc Ninh, Vĩnh Phúc, Khánh Hòa, Quảng Ngãi, TP. Hồ Chí Minh, Bình Định, Kiên Giang.)* — **Nguyễn Xuân Bình**

---

### Bài T6/377

*Một số được gọi là số đẹp nếu nó là hợp số và không chia hết cho $2, 3, 5$ (ví dụ ba số $49, 77, 91$ là ba số đẹp nhỏ nhất). Hỏi có tất cả bao nhiêu số đẹp nhỏ hơn $1000$?*

**Lời giải.** Xét tập hợp các số tự nhiên nhỏ hơn $1000$ (từ $1$ đến $999$). Gọi $A, B, C$ tương ứng là tập hợp các số chia hết cho $2, 3, 5$. Khi đó:

$$|A| = \left\lfloor\frac{999}{2}\right\rfloor = 499;\qquad |B| = \left\lfloor\frac{999}{3}\right\rfloor = 333;\qquad |C| = \left\lfloor\frac{999}{5}\right\rfloor = 199;$$

$$|A \cap B| = \left\lfloor\frac{999}{6}\right\rfloor = 166;\qquad |A \cap C| = \left\lfloor\frac{999}{10}\right\rfloor = 99;\qquad |B \cap C| = \left\lfloor\frac{999}{15}\right\rfloor = 66;\qquad |A \cap B \cap C| = \left\lfloor\frac{999}{30}\right\rfloor = 33.$$

Số phần tử chia hết cho ít nhất một trong ba số $2, 3, 5$ là

$$|A \cup B \cup C| = 499 + 333 + 199 - 166 - 99 - 66 + 33 = 733.$$

Do đó số các số tự nhiên nhỏ hơn $1000$ không chia hết cho cả $2, 3, 5$ là $999 - 733 = 266$. Trong tập hợp $266$ số này có số $1$ và $165$ số nguyên tố nhỏ hơn $1000$ khác $2, 3, 5$. Vậy số *số đẹp* phải tìm là $266 - (165 + 1) = 100$. $\square$

*(Tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hà Nội, Ninh Bình, Hải Dương, Thanh Hóa, Nghệ An, Thừa Thiên Huế, Quảng Ngãi, Bình Định, Đồng Tháp, Bến Tre.)* — **Nguyễn Anh Dũng**

---

### Bài T7/377

*Cho tam giác $ABC$ và hai điểm $D, E$ trên cạnh $BC$ sao cho $\dfrac{BD}{CD} = 2\cdot\dfrac{CE}{BE}$. Đường tròn ngoại tiếp tam giác $ADE$ cắt $AB$ và $AC$ tương ứng tại $M$ và $N$. Chứng minh rằng trọng tâm tam giác $AMN$ luôn nằm trên một đường thẳng cố định khi $D, E$ di động trên cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-t7-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T7/377 — Đường tròn ngoại tiếp tam giác ADE và đường thẳng cố định chứa trọng tâm G">
  <figcaption>Hình vẽ Bài T7/377</figcaption>
</figure>

**Lời giải.** Từ hệ thức lượng trong đường tròn, ta có $BM \cdot BA = BD \cdot BE$; $CN \cdot CA = CD \cdot CE$. Kết hợp với giả thiết thấy

$$\frac{BM}{CN} \cdot \frac{BA}{CA} = \frac{BD}{CD} \cdot \frac{BE}{CE} = 2 \implies \frac{BM}{CN} = 2\left(\frac{CA}{BA}\right) = k \quad (\text{hằng số dương}).$$

Gọi $I, J, K$ theo thứ tự là trung điểm của $MN, BN, BC$. Khi đó $\dfrac{IJ}{JK} = \dfrac{BM}{CN} = k$ và $\widehat{IJK} = \widehat{BAC}$. Trên cạnh $AC$ lấy điểm $F$ sao cho $\dfrac{AB}{AF} = k$, lúc đó $\dfrac{IJ}{JK} = \dfrac{AB}{AF}$, suy ra $\triangle ABF \sim \triangle JIK$, dẫn đến $\widehat{JIK} = \widehat{ABF}$.

Trên cạnh $BC$ lấy điểm $H$ sao cho $\widehat{BAH} = \widehat{ABF}$ thì $\widehat{JIK} = \widehat{BAH}$, mà $IJ \parallel AB$ nên $IK \parallel AH$. Do đó $I$ nằm trên đường thẳng $d$ cố định đi qua $K$ và song song với $AH$. Gọi $G$ là trọng tâm $\triangle AMN$. Khi đó $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AI}$, suy ra $G$ nằm trên đường thẳng $d_1$, ảnh của $d$ qua phép vị tự tâm $A$, tỉ số $\dfrac{2}{3}$. Rõ ràng $d_1$ cố định. $\square$

**Nhận xét.** Kết quả vẫn đúng với điều kiện tổng quát $\dfrac{BD}{CD} = \lambda \cdot \dfrac{CE}{BE}$ ($\lambda > 0$). *(Tuyên dương các bạn có lời giải gọn đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Nam Định, Nghệ An, Đà Nẵng, Bình Định, Phú Yên, Tiền Giang, Bến Tre.)* — **Hồ Quang Vinh**

---

### Bài T8/377

*Tìm số thực $k$ nhỏ nhất sao cho với mọi số thực không âm $a, b, c$ ta luôn có bất đẳng thức*

$$\frac{a + b + c}{3} \le \sqrt[3]{abc} + k\max\{|a - b|, |b - c|, |c - a|\}. \qquad (1)$$

**Lời giải.** Vì BĐT $(1)$ đúng với mọi $a, b, c \ge 0$ nên chọn $a = b > 0$ và $c = 0$ thì $(1)$ trở thành $\dfrac{2a}{3} \le ka$, suy ra $k \ge \dfrac{2}{3}$.

Ta chứng minh $k = \dfrac{2}{3}$ là số nhỏ nhất cần tìm, tức với mọi $a, b, c \ge 0$:

$$\frac{a + b + c}{3} \le \sqrt[3]{abc} + \frac{2}{3}\max\{|a - b|, |b - c|, |c - a|\}. \qquad (2)$$

Không giảm tính tổng quát giả sử $a \ge b \ge c$. Khi đó $\max\{|a - b|, |b - c|, |c - a|\} = a - c$. BĐT $(2)$ tương đương với

$$\frac{a + b + c}{3} \le \sqrt[3]{abc} + \frac{2}{3}(a - c) \iff b + 3c \le a + 3\sqrt[3]{abc}$$

(đúng do $a \ge b \ge c$ nên $b \le a$ và $3c \le 3\sqrt[3]{abc}$). Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc có hai số bằng nhau, số còn lại bằng $0$. Vậy $k_{\min} = \dfrac{2}{3}$. $\square$

**Nhận xét.** Các bạn *Nguyễn Sơn Tùng* (Hà Nội), *Phan Tiến Dũng, Đinh Trung Đức* (Nghệ An), *Phan Thị Thu Hằng* (Vĩnh Phúc) đã mở rộng thành công cho $n$ số thực không âm với đáp số $k_{\min} = \dfrac{n - 1}{n}$. *(Tuyên dương các bạn đến từ Hải Phòng, Hà Nội, Hà Nam, Nam Định, Hà Tĩnh, Đồng Tháp.)* — **Nguyễn Thanh Hồng**

---

### Bài T9/377

*Tìm các số thực $x, y, z$ sao cho*

$$x^6 + y^6 + z^6 - 6(x^4 + y^4 + z^4) + 10(x^2 + y^2 + z^2) - 2(x^3 y + y^3 z + z^3 x) + 6(xy + yz + zx) = 0.$$

**Lời giải.** *(Theo bạn Hồ Phi Nhạn, 10CT, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).* Biến đổi vế trái thành

$$P = (x^3 - 3x - y)^2 + (y^3 - 3y - z)^2 + (z^3 - 3z - x)^2.$$

Do đó $P = 0 \iff \begin{cases} y = x^3 - 3x \\ z = y^3 - 3y \\ x = z^3 - 3z. \end{cases} \quad (A)$

Nếu $x > 2$ thì $y = x(x^2 - 3) > 2 \Rightarrow z = y(y^2 - 3) > 2$. Cộng theo vế ba phương trình của $(A)$ có $0 = x(x^2 - 4) + y(y^2 - 4) + z(z^2 - 4) > 0$, mâu thuẫn. Tương tự với $x < -2$ cũng mâu thuẫn.

Vậy $|x| \le 2$. Đặt $x = 2\cos t$ ($0 \le t \le \pi$). Suy ra $y = 2\cos 3t$, $z = 2\cos 9t$, và $x = 2\cos 27t$. Dẫn đến $\cos t = \cos 27t$, tức

$$t = \frac{k\pi}{13} \quad (k = 0, 1, 2, \dots, 13) \qquad \text{hoặc} \qquad t = \frac{i\pi}{14} \quad (i = 0, 1, 2, \dots, 14).$$

Thử lại đều thỏa mãn. Vậy các bộ số $(x; y; z)$ cần tìm là $(2\cos t;\; 2\cos 3t;\; 2\cos 9t)$ với các giá trị $t$ nêu trên. $\square$

*(Tuyên dương các bạn có lời giải đúng đến từ Vĩnh Phúc, Hà Nam, Hải Dương, Thái Bình, Đà Nẵng, Kon Tum, Cần Thơ.)* — **Đặng Hùng Thắng**

---

### Bài T10/377

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*

$$f(x^3 - y) + 2y\bigl(3f^2(x) + y^2\bigr) = f\bigl(y + f(x)\bigr), \qquad \forall x, y \in \mathbb{R}. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn).* Thay $y = x^3$ vào $(1)$ ta được

$$f(0) + 2x^3\bigl(3f^2(x) + x^6\bigr) = f\bigl(x^3 + f(x)\bigr), \qquad \forall x \in \mathbb{R}. \qquad (2)$$

Tiếp tục thay $y = -f(x)$ vào $(1)$, ta thu được $f\bigl(x^3 + f(x)\bigr) - 2f(x)\bigl(3f^2(x) + f^2(x)\bigr) = f(0)$, hay

$$f\bigl(x^3 + f(x)\bigr) = 8f^3(x) + f(0), \qquad \forall x \in \mathbb{R}. \qquad (3)$$

Từ $(2)$ và $(3)$ suy ra $2x^3\bigl(3f^2(x) + x^6\bigr) = 8f^3(x)$, hay

$$\bigl(f(x) - x^3\bigr)\bigl(4f^2(x) + f(x)x^3 + x^6\bigr) = 0, \qquad \forall x \in \mathbb{R}. \qquad (4)$$

Nhận xét $4f^2(x) + f(x)x^3 + x^6 = \left(2f(x) + \dfrac{x^3}{4}\right)^2 + \dfrac{15x^6}{16} > 0$, $\forall x \neq 0$. Do đó $(4) \iff f(x) = x^3$, $\forall x \in \mathbb{R}$. Thử lại thấy thỏa mãn. Vậy $f(x) = x^3$, $x \in \mathbb{R}$. $\square$

— **Nguyễn Văn Mậu**

---

### Bài T11/377

*Cho dãy số $(u_n)$ ($n = 1, 2, \dots$) xác định bởi $u_1 = u_2 = 1$, $u_{n+1} = 4u_n - 5u_{n-1}$ với mọi $n \ge 2$. Chứng minh rằng với mọi số thực $a > \sqrt{5}$, ta đều có $\lim_{n \to +\infty} \left(\dfrac{u_n}{a^n}\right) = 0$.*

**Lời giải.** Xét $0 < \varphi < \dfrac{\pi}{2}$ mà $\cos\varphi = \dfrac{1}{\sqrt{5}}$ (nên $\sin\varphi = \dfrac{2}{\sqrt{5}}$, $\cos 2\varphi = -\dfrac{3}{5}$, $\sin 2\varphi = \dfrac{4}{5}$). Đặt

$$v_n = (\sqrt{5})^{n-1}\bigl(\cos(n-1)\varphi - \sin(n-1)\varphi\bigr), \quad n \in \mathbb{N}^*.$$

Ta có $v_1 = 1$, $v_2 = \sqrt{5}\left(\dfrac{1}{\sqrt{5}} - \dfrac{2}{\sqrt{5}}\right)$ *(chú ý công thức quy nạp từ phương trình đặc trưng $x^2 - 4x + 5 = 0$ có nghiệm $2 \pm i = \sqrt{5}(\cos\theta \pm i\sin\theta)$ với $\cos\theta = \dfrac{2}{\sqrt{5}}$, $\sin\theta = \dfrac{1}{\sqrt{5}}$; khi đó $u_n = (\sqrt{5})^{n-1}\left(\cos(n-1)\theta - \sin(n-1)\theta\right)$ thỏa mãn $u_1 = u_2 = 1$ và $4v_n - 5v_{n-1} = v_{n+1}$).*

Với mọi $n \in \mathbb{N}^*$ ta có $u_n = v_n$. Bởi vậy với mọi $a > \sqrt{5}$:

$$\lim_{n \to +\infty} \frac{u_n}{a^n} = \lim_{n \to +\infty} \frac{1}{\sqrt{5}}\left(\frac{\sqrt{5}}{a}\right)^n \bigl(\cos(n-1)\theta - \sin(n-1)\theta\bigr) = 0. \quad \square$$

*(Tuyên dương các bạn nữ giải đúng nhân ngày Quốc tế Phụ nữ 8-3 đến từ Vĩnh Phúc, Nam Định, Hà Tĩnh, Vĩnh Long, Bến Tre.)* — **Nguyễn Minh Đức**

---

### Bài T12/377

*Trên các cạnh của tam giác $ABC$ lấy các điểm $A_1 \in BC, B_1 \in AC, C_1 \in AB$ sao cho $AA_1, BB_1, CC_1$ đồng quy. Trên các cạnh của tam giác $A_1 B_1 C_1$ lấy các điểm $A_2 \in B_1 C_1, B_2 \in A_1 C_1, C_2 \in A_1 B_1$. Chứng minh rằng $AA_2, BB_2, CC_2$ đồng quy khi và chỉ khi $A_1 A_2, B_1 B_2, C_1 C_2$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-t12-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T12/377 — Định lí Céva cho tam giác ABC và tam giác A1B1C1">
  <figcaption>Hình vẽ Bài T12/377</figcaption>
</figure>

**Lời giải.** Gọi $A_3, B_3, C_3$ lần lượt là giao điểm của $AA_2, BB_2, CC_2$ với $BC, CA, AB$. Chú ý rằng $AA_1, BB_1, CC_1$ đồng quy nên $\dfrac{CA_1}{BA_1} \cdot \dfrac{BC_1}{AC_1} \cdot \dfrac{AB_1}{CB_1} = 1$. Ta có

$$\begin{aligned}
\frac{A_3 B}{A_3 C} \cdot \frac{B_3 C}{B_3 A} \cdot \frac{C_3 A}{C_3 B} &= \frac{S_{A_2 AB}}{S_{A_2 AC}} \cdot \frac{S_{B_2 BC}}{S_{B_2 BA}} \cdot \frac{S_{C_2 CA}}{S_{C_2 CB}} \\
&= \frac{S_{A_2 AB}}{S_{A_2 AC_1}} \cdot \frac{S_{A_2 AC_1}}{S_{A_2 AB_1}} \cdot \frac{S_{A_2 AB_1}}{S_{A_2 AC}} \cdot \frac{S_{B_2 BC}}{S_{B_2 BA_1}} \cdot \frac{S_{B_2 BA_1}}{S_{B_2 BC_1}} \cdot \frac{S_{B_2 BC_1}}{S_{B_2 BA}} \cdot \frac{S_{C_2 CA}}{S_{C_2 CB_1}} \cdot \frac{S_{C_2 CB_1}}{S_{C_2 CA_1}} \cdot \frac{S_{C_2 CA_1}}{S_{C_2 CB}} \\
&= \frac{AB}{AC_1} \cdot \frac{A_2 C_1}{A_2 B_1} \cdot \frac{AB_1}{AC} \cdot \frac{BC}{BA_1} \cdot \frac{B_2 A_1}{B_2 C_1} \cdot \frac{BC_1}{BA} \cdot \frac{CA}{CB_1} \cdot \frac{C_2 B_1}{C_2 A_1} \cdot \frac{CA_1}{CB} \\
&= \frac{A_2 C_1}{A_2 B_1} \cdot \frac{B_2 A_1}{B_2 C_1} \cdot \frac{C_2 B_1}{C_2 A_1} \cdot \left(\frac{CA_1}{BA_1} \cdot \frac{BC_1}{AC_1} \cdot \frac{AB_1}{CB_1}\right) = \frac{A_2 C_1}{A_2 B_1} \cdot \frac{B_2 A_1}{B_2 C_1} \cdot \frac{C_2 B_1}{C_2 A_1}.
\end{aligned}$$

Vậy theo định lí Céva, $AA_2, BB_2, CC_2$ đồng quy khi và chỉ khi $A_1 A_2, B_1 B_2, C_1 C_2$ đồng quy. $\square$

*(Tuyên dương các bạn có lời giải tốt đến từ Phú Yên, Bắc Ninh, Đà Nẵng, Vĩnh Phúc, TP. Hồ Chí Minh, Nam Định, Thanh Hóa, Hà Nội.)* — **Nguyễn Minh Hà**

---

### Bài L1/377

*Cho ba tụ điện có điện dung và điện tích thứ tự là $C_1 = 2\,\mu\text{F}, Q_1 = 40\,\mu\text{C}$; $C_2 = 5\,\mu\text{F}, Q_2 = 30\,\mu\text{C}$; $C_3 = 4\,\mu\text{F}, Q_3 = 20\,\mu\text{C}$. Các bản cực $A, D$ và $G$ mang điện tích dương. Mắc các tụ điện trên theo Hình 1. Hãy tính các hiệu điện thế $U_{PR}, U_{RS}, U_{SP}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-l1-hinh-1.svg' | relative_url }}" alt="Hình 1 Bài L1/377 — Ba tụ điện C1, C2, C3 mắc thành vòng">
  <figcaption>Hình 1 (Bài L1/377)</figcaption>
</figure>

**Lời giải.** Từ Hình 2 ta có $U_{PS} = U_{PR} + U_{RS} \Rightarrow \dfrac{Q_A}{C_1} = \dfrac{Q_G}{C_3} + \dfrac{Q_D}{C_2}$ $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/11-l1-hinh-2.svg' | relative_url }}" alt="Hình 2 Bài L1/377 — Phân bố điện tích trên các bản tụ">
  <figcaption>Hình 2 (Bài L1/377)</figcaption>
</figure>

Theo định luật bảo toàn điện tích:

$$Q_A + Q_G = Q_1 + Q_3 = 40 + 20 = 60\,\mu\text{C}; \qquad Q_H + Q_D = Q_D - Q_G = Q_2 - Q_3 = 30 - 20 = 10\,\mu\text{C}.$$

Suy ra $Q_A = 60 - Q_G$ và $Q_D = 10 + Q_G$. Thay vào $(1)$:

$$\frac{60 - Q_G}{2} = \frac{Q_G}{4} + \frac{10 + Q_G}{5} \implies Q_G = \frac{560}{19} \approx 29{,}47\,\mu\text{C}; \quad Q_A \approx 30{,}53\,\mu\text{C}; \quad Q_D \approx 39{,}47\,\mu\text{C}.$$

Vậy

$$U_{PR} = \frac{Q_G}{C_3} \approx 7{,}37\text{ V};\qquad U_{RS} = \frac{Q_D}{C_2} \approx 7{,}89\text{ V};\qquad U_{PS} = \frac{Q_A}{C_1} \approx 15{,}26\text{ V} \implies U_{SP} \approx -15{,}26\text{ V}. \quad \square$$

*(Tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Kon Tum.)* — **Nguyễn Văn Thuận**

---

### Bài L2/377

*Một con tàu đi dọc Xích Đạo theo hướng Đông với vận tốc $45\text{ km/h}$. Hỏi đồng hồ quả lắc đặt trên con tàu sẽ chạy nhanh hay chậm bao nhiêu sau $3$ giờ? Giả thiết đồng hồ chạy đúng khi tàu đứng yên.*

**Lời giải.** Khi con tàu đứng yên, con lắc chịu tác dụng của trọng lực $mg$ và lực quán tính li tâm $\dfrac{mv_0^2}{R}$, trong đó $v_0$ là vận tốc của một điểm trên Xích Đạo do Trái Đất tự quay quanh trục, $R$ là bán kính Trái Đất. Chu kì dao động là

$$T = 2\pi\sqrt{\frac{l}{g - \dfrac{v_0^2}{R}}}.$$

Khi con tàu chuyển động dọc Xích Đạo theo hướng Đông với vận tốc $v$, chu kì dao động là

$$T' = 2\pi\sqrt{\frac{l}{g - \dfrac{(v_0 + v)^2}{R}}} \approx 2\pi\sqrt{\frac{l}{g - \dfrac{v_0^2 + 2v_0 v}{R}}}.$$

Ta có (với $v \ll v_0$ và $\dfrac{v_0 v}{gR} \ll 1$):

$$\frac{T'}{T} = \sqrt{\frac{g - \dfrac{v_0^2}{R}}{\left(g - \dfrac{v_0^2}{R}\right)\left(1 - \dfrac{2v_0 v}{gR}\right)}} \approx 1 + \frac{v_0 v}{gR}.$$

Nhận xét $T' > T$ nên đồng hồ chạy chậm đi. Sau $\Delta t = 3$ giờ, đồng hồ chạy chậm là

$$\tau = \frac{\Delta t}{T}(T' - T) = \Delta t \cdot \frac{v_0 v}{gR} = \Delta t \cdot \frac{2\pi v}{g T_0} = 3 \cdot \frac{2\pi \cdot 12{,}5}{10 \cdot 24} \approx 1\text{ s}. \quad \square$$

*(Tuyên dương hai bạn Nguyễn Tấn Đông, Trần Quốc Bảo — 11 Lí, THPT chuyên Lê Khiết, Quảng Ngãi.)* — **Nguyễn Xuân Quang**

---

> **Nhắn tin (THTT):** Các bạn đoạt giải của Cuộc thi Giải Toán và Vật lí trên tạp chí THTT năm học 2007 – 2008 (đặc biệt là các bạn lớp 9 và 12) nếu chưa gửi địa chỉ mới hãy gửi gấp tới Tòa soạn để nhận Giải thưởng và Giấy khen.
