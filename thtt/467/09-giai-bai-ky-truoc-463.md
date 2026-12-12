---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 463)"
slug: 09-giai-bai-ky-truoc-463
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 467
month: "05"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/467/09-giai-bai-ky-truoc-463/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/463
Cho $a_1, a_2, \dots, a_{1964}$ là các số nguyên thỏa mãn $a_{1964}^2 + a_{1963}^2 = a_{1962}^2 - a_{1961}^2 + a_{1960}^2 - a_{1959}^2 + \dots + a_2^2 - a_1^2$. Chứng minh rằng $a_1 a_2 \dots a_{1964} + 2015$ viết được dưới dạng hiệu của hai số chính phương.

**Lời giải.** *Nhận xét.* Bình phương của một số lẻ chia cho $4$ dư $1$. Thực vậy, với số nguyên $n$ thì có $(2n + 1)^2 = 4n^2 + 4n + 1 = 4n(n + 1) + 1$.

Từ nhận xét suy ra:
- Tổng các bình phương của hai số lẻ chia cho $4$ dư $2$.
- Hiệu các bình phương của hai số lẻ chia hết cho $4$.

Xét $a_{1964}^2 + a_{1963}^2 = a_{1962}^2 - a_{1961}^2 + a_{1960}^2 - a_{1959}^2 + \dots + a_2^2 - a_1^2$, nếu mỗi số trong $1964$ số $a_1, a_2, \dots, a_{1962}, a_{1963}, a_{1964}$ đều lẻ thì vế trái của đẳng thức chia cho $4$ dư $2$, còn vế phải chia hết cho $4$. Điều này không xảy ra, do vậy trong $1964$ số đã cho trên phải có ít nhất một số chẵn. Lúc đó $a_1 a_2 \dots a_{1964} + 2015$ là số lẻ, chẳng hạn $a_1 a_2 \dots a_{1964} + 2015 = 2k + 1$. Ta viết được $2k + 1 = k^2 + 2k + 1 - k^2 = (k + 1)^2 - k^2$, tức là $a_1 a_2 \dots a_{1964} + 2015 = (k + 1)^2 - k^2$. $\square$

*Nhận xét (Việt Hải):* Nhiều bạn đọc ở Nghệ An, Hà Tĩnh đã gửi lời giải đúng.

---

### Bài T2/463
Cho tam giác $ABC$ không cân tại $A$, cạnh $BC$ cố định, đỉnh $A$ di động. Vẽ phân giác trong $AD$ của tam giác. Trên tia $CA$ lấy điểm $E$ sao cho $CE = AB$. Gọi $I$ là trung điểm của $AE$. Chứng minh rằng đường thẳng đi qua $I$ và song song với $AD$ luôn đi qua một điểm cố định.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t2-463.svg' | relative_url }}" alt="Hình vẽ Bài T2/463">
  <figcaption>Bài T2/463</figcaption>
</figure>

Xét trường hợp $AB > AC$, trường hợp $AB < AC$ chứng minh tương tự.

Gọi $G, F$ lần lượt là trung điểm của $BC$ và $BE$. Trên tia đối của tia $FI$ lấy điểm $H$ sao cho $HF = FI$. Vì $\triangle HFB = \triangle IFE$ (c.g.c) nên $HB = EI$ và $\widehat{BHF} = \widehat{EIF} \Rightarrow HB = IA$ và $HB \parallel IA \Rightarrow \triangle AHI = \triangle HAB$ (c.g.c) $\Rightarrow \widehat{IHA} = \widehat{BAH}$ và $HI = AB$. Mà $F$ là trung điểm của $IH$ nên $FI \parallel AB$ và $FI = \dfrac{1}{2}AB$.

Chứng minh tương tự ta có $FG \parallel CE$ và $FG = \dfrac{1}{2}CE$. Theo giả thiết ta có $AB = CE \Rightarrow FI = FG \Rightarrow \triangle FGI$ cân tại $F \Rightarrow \widehat{FIG} = \widehat{FGI}$, mà $\widehat{FGI} = \widehat{GIC}$ (so le trong) $\Rightarrow \widehat{FIG} = \widehat{GIC} = \dfrac{1}{2}\widehat{FIC}$.

Lại có $\widehat{CAD} = \dfrac{1}{2}\widehat{BAC}$ và $\widehat{FIC} = \widehat{BAC}$ (đồng vị) $\Rightarrow \widehat{GIC} = \widehat{CAD} \Rightarrow IG \parallel AD$.

Vì $BC$ cố định nên $G$ cố định. Vậy đường thẳng qua $I$ và song song với $AD$ luôn đi qua một điểm cố định là trung điểm của $BC$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán không khó, dễ dàng dự đoán được điểm cố định để đưa ra cách chứng minh. Một số bạn dùng khái niệm "đường trung bình" của tam giác, chưa được giới thiệu ở lớp 7. Nhiều bạn ở Phú Thọ, Hà Nội, Hà Tĩnh, Quảng Ngãi, Quảng Nam có lời giải tốt.

---

### Bài T3/463
Tìm tất cả các số tự nhiên $x, y$ thỏa mãn $x^5 = y^5 + 10y^3 + 20y + 1$.

**Lời giải.**
- Với $y = 0$, ta tìm được $x = 1$ thỏa mãn;
- Với $y = 1$, ta tìm được $x = 2$ thỏa mãn;
- Với $y > 1$, ta có $5y < 5y^4$; $10y < 10y^2$, suy ra $20y < 5y^4 + 10y^2 + 5y$

$$\Rightarrow y^5 < x^5 = y^5 + 10y^3 + 20y + 1 < y^5 + 5y^4 + 10y^3 + 10y^2 + 5y + 1 = (y + 1)^5.$$

Không tồn tại $x, y \in \mathbb{N}$ thỏa mãn $y^5 < x^5 < (y + 1)^5$.

Vậy có hai cặp số $(x; y)$ thỏa mãn bài toán là: $(1; 0)$ và $(2; 1)$. $\square$

*Nhận xét (Nguyễn Anh Quân):* Cách giải trên của một số bạn là một cách giải tự nhiên, đơn giản và ngắn gọn. Nhiều bạn ở Kon Tum, Quảng Ngãi, Bắc Ninh, Hà Nội, Vĩnh Phúc, Phú Thọ, Nghệ An được khen kì này.

---

### Bài T4/463
Cho tam giác $PQR$ nội tiếp đường tròn $(O)$. Gọi $S$ là điểm chính giữa của cung $QR$ không chứa $P$. Vẽ đường tròn tâm $O'$ qua $P, S$ và đường tròn này cắt $PQ$ ở $M$, cắt $PR$ ở $N$. Gọi trung điểm của $MN, QR$ thứ tự là $H, K$. Chứng minh rằng $HK$ vuông góc với $PS$.

**Lời giải.**

*Cách 1.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t4-463-c1.svg' | relative_url }}" alt="Hình vẽ Bài T4/463 — Cách 1">
  <figcaption>Bài T4/463 — Cách 1</figcaption>
</figure>

Dễ thấy $S, K, O$ thẳng hàng và $S, H, O'$ thẳng hàng. Ta có

$$\frac{OK}{OS} = \frac{OK}{OQ} = \cos\widehat{QOS}, \qquad \frac{O'H}{O'S} = \frac{O'H}{O'M} = \cos\widehat{MO'S}.$$

Lại có $\widehat{QOS} = 2\widehat{QPS} = 2\widehat{MPS} = \widehat{MO'S}$. Suy ra $\dfrac{OK}{OS} = \dfrac{O'H}{O'S}$. Áp dụng định lí Thales đảo ta có $HK \parallel OO'$, dẫn đến $HK \perp PS$.

*Cách 2.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t4-463-c2.svg' | relative_url }}" alt="Hình vẽ Bài T4/463 — Cách 2">
  <figcaption>Bài T4/463 — Cách 2</figcaption>
</figure>

Gọi $D, E$ lần lượt là trung điểm của $QN$ và $MR$, $F$ là giao điểm của $DE$ và $PR$. Vì $S$ là điểm chính giữa cung $QR$ của đường tròn $(O)$ nên $PS$ là phân giác của góc $QPR$. Do đó $S$ cũng là điểm chính giữa cung $MN$ của đường tròn $(O')$. Suy ra

$$SQ = SR \quad \text{và} \quad SM = SN \quad (1).$$

Hơn nữa, $\widehat{MSN} = 180^\circ - \widehat{MPN} = \widehat{QSR}$, suy ra $\widehat{MSQ} = \widehat{NSR}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\triangle MSQ = \triangle NSR$ (c.g.c), nên $MQ = NR$ $(3)$.

Ta có $DH = EK = \dfrac{1}{2}MQ$, $DK = EH = \dfrac{1}{2}NR$ $(4)$.

Từ $(3), (4)$ suy ra $DHEK$ là hình thoi, do đó $HK \perp DE$ $(5)$. Mặt khác, ta có

$$\widehat{RFD} = \widehat{HED} = \frac{1}{2}\widehat{HEK} = \frac{1}{2}\widehat{QPR} = \widehat{RPS}.$$

Suy ra $PS \parallel DE$ $(6)$. Từ $(5)$ và $(6)$ suy ra $HK \perp PS$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* 1) Gọi $U, V$ lần lượt là hình chiếu của $S$ trên $PQ, PR$, khi đó các điểm $U, K, H, V$ thẳng hàng (đường thẳng Simson). Từ đó, để ý rằng $UV \perp PS$, ta cũng có điều phải chứng minh. 2) Nhiều bạn ở Hà Nội, Phú Thọ, Nghệ An, Kon Tum, Vĩnh Phúc cho lời giải tốt.

---

### Bài T5/463
Giải hệ phương trình:

$$\begin{cases} x^3 - x^2 + x(y^2 + 1) = y^2 - y + 1 \\ 2y^3 + 12y^2 + 18y - 2 + z = 0 \\ 3z^3 - 9z + x - 7 = 0 \end{cases} \quad (x, y, z \in \mathbb{R}).$$

**Lời giải.** Hệ phương trình đã cho tương đương với

$$\begin{cases} x^2(x - 1) + x(y^2 + 1) = (y^2 + 1) - y \\ 2y(y^2 + 6y + 9) = 2 - z \\ 3z^3 - 9z - 6 = 1 - x \end{cases} \Leftrightarrow \begin{cases} (x^2 + y^2 + 1)(1 - x) = y & (1) \\ 2y(y + 3)^2 = 2 - z & (2) \\ 3(z + 1)^2(z - 2) = 1 - x & (3). \end{cases}$$

*Cách 1.* Nhận thấy $x^2 + y^2 + 1 > 0$; $(y + 3)^2 \ge 0$; $(z + 1)^2 \ge 0$ với mọi $x, y, z \in \mathbb{R}$.
- Xét $x < 1$, từ $(1)$ suy ra $y > 0$. Nên từ $(2)$ suy ra $2 - z > 0 \Leftrightarrow z - 2 < 0$. Do đó từ $(3)$ suy ra $1 - x \le 0 \Leftrightarrow x \ge 1$. Điều này mâu thuẫn với $x < 1$.
- Xét $x > 1$, từ $(1)$ suy ra $y < 0$. Nên từ $(2)$ suy ra $2 - z < 0 \Leftrightarrow z - 2 > 0$. Do đó từ $(3)$ suy ra $1 - x \ge 0 \Leftrightarrow x \le 1$. Điều này mâu thuẫn với $x > 1$.
- Xét $x = 1$, từ $(1)$ suy ra $y = 0$. Thay $y = 0$ vào $(2)$ tìm được $z = 2$. Dễ thấy $x = 1$ và $z = 2$ nghiệm đúng PT $(3)$.

Vậy hệ phương trình có nghiệm duy nhất $(x, y, z) = (1, 0, 2)$.

*Cách 2.* Nhân theo vế của ba phương trình trong hệ, ta có

$$6(x^2 + y^2 + 1)(y + 3)^2(z + 1)^2(1 - x)y(z - 2) = (1 - x)y(2 - z)$$

$$\Leftrightarrow \left[6(x^2 + y^2 + 1)(y + 3)^2(z + 1)^2 + 1\right](1 - x)y(z - 2) = 0 \Leftrightarrow \left[\begin{array}{l} 1 - x = 0 \\ y = 0 \\ z - 2 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1 \\ y = 0 \\ z = 2. \end{array}\right.$$

Với $x = 1$, thay vào $(1)$ tìm được $y = 0$. Thay $y = 0$ vào $(2)$ tìm được $z = 2$. Tương tự với $y = 0$, tìm được $x = 1, z = 2$; với $z = 2$, tìm được $x = 1, y = 0$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Các bạn tham gia đều giải tương tự theo hai cách trên. Một số bạn lập luận từ $(2)$ suy ra $y$ và $2 - z$ cùng dấu, từ $(3)$ suy ra $z - 2$ và $x - 1$ cùng dấu là chưa chính xác (chẳng hạn khi $y = -3, z = 2$ hay $x = 1, z = -1$). Tuyên dương các bạn có lời giải tốt ở Hà Nội, Phú Thọ, Nghệ An, Quảng Ngãi, Kon Tum.

---

### Bài T6/463
Cho các số thực dương $x, y, z$ thỏa mãn $(x + y)(y + z)(z + x) = 1$. Chứng minh rằng

$$\frac{\sqrt{x^2 + xy + y^2}}{\sqrt{xy} + 1} + \frac{\sqrt{y^2 + yz + z^2}}{\sqrt{yz} + 1} + \frac{\sqrt{z^2 + zx + x^2}}{\sqrt{zx} + 1} \ge \sqrt{3} \quad (1).$$

**Lời giải.** Ta có $\sqrt{x^2 + xy + y^2} = \sqrt{\dfrac{3}{4}(x + y)^2 + \dfrac{1}{4}(x - y)^2} \ge \dfrac{\sqrt{3}}{2}(x + y)$. Đẳng thức xảy ra khi $x = y$. Lại có $\sqrt{xy} + 1 \le \dfrac{x + y}{2} + 1$. Đẳng thức xảy ra khi $x = y$.

Do đó $\dfrac{\sqrt{x^2 + xy + y^2}}{\sqrt{xy} + 1} \ge \dfrac{\sqrt{3}(x + y)}{x + y + 2}$. Tương tự cho hai phân thức còn lại. Cộng các vế của các BĐT trên ta được

$$\text{VT}(1) \ge \sqrt{3}\left(\frac{x + y}{x + y + 2} + \frac{y + z}{y + z + 2} + \frac{z + x}{z + x + 2}\right) \quad (2).$$

Ta sẽ chứng minh

$$\frac{x + y}{x + y + 2} + \frac{y + z}{y + z + 2} + \frac{z + x}{z + x + 2} \ge 1 \quad (3)$$

từ đó kết hợp với $(2)$ ta sẽ có BĐT $(1)$. Vì $x, y, z$ dương thỏa mãn $(x + y)(y + z)(z + x) = 1$ nên tồn tại các số dương $a, b, c$ sao cho $x + y = \dfrac{a}{b}$, $y + z = \dfrac{b}{c}$, $z + x = \dfrac{c}{a}$. Khi đó $(3)$ trở thành:

$$\frac{a}{a + 2b} + \frac{b}{b + 2c} + \frac{c}{c + 2a} \ge 1 \Leftrightarrow \frac{a^2}{a^2 + 2ab} + \frac{b^2}{b^2 + 2bc} + \frac{c^2}{c^2 + 2ca} \ge 1.$$

Theo BĐT Schwarz, ta có:

$$\frac{a^2}{a^2 + 2ab} + \frac{b^2}{b^2 + 2bc} + \frac{c^2}{c^2 + 2ca} \ge \frac{(a + b + c)^2}{a^2 + 2ab + b^2 + 2bc + c^2 + 2ca} = \frac{(a + b + c)^2}{(a + b + c)^2} = 1.$$

Vậy $(1)$ được chứng minh. Đẳng thức trong $(1)$ xảy ra khi $x = y = z = \dfrac{1}{2}$.

*Nhận xét (Nguyễn Anh Dũng):* Các bạn tham gia giải bài này đều có lời giải đúng; một số bạn đặt $m = x + y, n = y + z, p = z + x$ rồi chứng minh $\dfrac{m}{m + 2} + \dfrac{n}{n + 2} + \dfrac{p}{p + 2} \ge 1$ bằng BĐT Cauchy với $mnp = 1$. Rất nhiều bạn đọc trên cả nước có lời giải ngắn gọn.

---

### Bài T7/463
Giải phương trình:

$$\left(\lg(x^2(2 - x))\right)^3 + (\lg x)^2 \cdot \lg(x(2 - x)^2) = 0 \quad (1).$$

**Lời giải** *(của bạn Nghiêm Chi, 11A1, THPT Yên Phong Số 2, Bắc Ninh).*

ĐK: $0 < x < 2$.

$$(1) \Leftrightarrow [2\lg x + \lg(2 - x)]^3 + \lg^2 x (\lg x + 2\lg(2 - x)) = 0 \quad (2).$$

Đặt $a = \lg x, b = \lg(2 - x)$, ta có:

$$(2) \Leftrightarrow (2a + b)^3 + a^2(a + 2b) = 0 \Leftrightarrow (a + b)(9a^2 + 5ab + b^2) = 0.$$

Ta có $9a^2 + 5ab + b^2 = \left(3a + \dfrac{5b}{6}\right)^2 + \dfrac{11b^2}{36}$ $(3)$. Do đó $(3) \Leftrightarrow \left[\begin{array}{l} a + b = 0 \\ a = b = 0. \end{array}\right.$
- Nếu $a + b = 0 \Rightarrow \lg x + \lg(2 - x) = 0 \Leftrightarrow \begin{cases} 0 < x < 2 \\ x(2 - x) = 1 \end{cases} \Leftrightarrow x = 1$.
- Nếu $a = b = 0 \Rightarrow \lg x = 0, \ \lg(2 - x) = 0 \Rightarrow x = 1$.

Vậy phương trình có nghiệm duy nhất là $x = 1$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Bài toán này được nhiều bạn tham gia giải và tất cả các lời giải đều đúng. Tuyên dương các bạn có lời giải tốt ở Cà Mau, Đồng Nai, Hưng Yên, Vĩnh Long, Long An, Bến Tre, Thanh Hóa.

---

### Bài T8/463
Gọi $d_a, d_b, d_c$ lần lượt là khoảng cách từ trực tâm $H$ của tam giác nhọn $ABC$ đến các cạnh $BC, CA, AB$ và $r, R$ lần lượt là bán kính của đường tròn nội tiếp, ngoại tiếp tam giác $ABC$. Chứng minh rằng

$$d_a + d_b + d_c \le \frac{3}{4} \cdot \frac{R^2}{r}.$$

**Lời giải** *(theo bạn Vũ Tuấn Đạt, 10 Toán 1, THPT chuyên Hưng Yên, tỉnh Hưng Yên).*

**Bổ đề (Bất đẳng thức Erdős – Mordell).** Cho $\triangle ABC$ và $M$ là điểm bất kỳ nằm trong tam giác. Kẻ $MD \perp BC, ME \perp AC, MF \perp AB$ ($D \in BC, E \in AC, F \in AB$). Đặt $MD = k, ME = g, MF = p$. Khi đó $MA + MB + MC \ge 2(k + g + p)$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều và $M$ là tâm của tam giác đều này.

*Chứng minh.* (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t8-463-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh BĐT Erdős–Mordell">
  <figcaption>Hình 1</figcaption>
</figure>

Trên nửa mặt phẳng bờ $AB$ chứa $C$ kẻ tia $Ax$ sao cho $\widehat{BAx} = \widehat{MAE} \Rightarrow \widehat{CAx} = \widehat{MAF}$. Dựng $BB' \perp Ax, CC' \perp Ax$. Đặt $BC = a, AC = b, AB = c$. Khi đó

$$BC \ge BB' + CC' = AB \cdot \sin\widehat{BAx} + AC \cdot \sin\widehat{CAx} = AB \cdot \sin\widehat{MAE} + AC \cdot \sin\widehat{MAF} = AB \cdot \frac{ME}{MA} + AC \cdot \frac{MF}{MA}$$

$$\Rightarrow MA \ge ME \cdot \frac{AB}{BC} + MF \cdot \frac{AC}{BC}, \quad \text{hay } MA \ge g \cdot \frac{c}{a} + p \cdot \frac{b}{a}.$$

Tương tự có $MB \ge k \cdot \dfrac{c}{b} + p \cdot \dfrac{a}{b}$; $MC \ge k \cdot \dfrac{b}{c} + g \cdot \dfrac{a}{c}$. Từ đó

$$MA + MB + MC \ge k\left(\frac{b}{c} + \frac{c}{b}\right) + g\left(\frac{c}{a} + \frac{a}{c}\right) + p\left(\frac{b}{a} + \frac{a}{b}\right) \ge 2(k + g + p)$$

(theo BĐT Cauchy cho hai số dương). Bổ đề được chứng minh.

*Trở lại bài toán.* (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t8-463-h2.svg' | relative_url }}" alt="Hình 2 — Trực tâm H của tam giác nhọn ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $\triangle ABC$ nhọn, nên trực tâm $H$ của nó nằm trong $\triangle ABC$. Kẻ $AP \perp BC, BQ \perp AC, CR \perp AB$. Ta có $\triangle AHQ \sim \triangle BCQ$ (g.g) $\Rightarrow \dfrac{HA}{BC} = \dfrac{AQ}{BQ} \Rightarrow HA = BC \cdot \dfrac{AQ}{BQ} = BC \cdot \cot A \Rightarrow HA = 2R\cos A$.

Tương tự $HB = 2R\cos B, HC = 2R\cos C$. Vậy

$$HA + HB + HC = 2R(\cos A + \cos B + \cos C) \le 2R \cdot \frac{3}{2} = 3R \quad \left(\text{do } \cos A + \cos B + \cos C \le \frac{3}{2}\right) \quad (1).$$

Đặt $p = \dfrac{a + b + c}{2}$. Áp dụng BĐT Cauchy ta thấy $(p - a)(p - b) \le \left[\dfrac{(p - a) + (p - b)}{2}\right]^2 = \dfrac{c^2}{4}$. Tương tự $(p - b)(p - c) \le \dfrac{a^2}{4}$; $(p - c)(p - a) \le \dfrac{b^2}{4}$. Suy ra

$$(p - a)(p - b)(p - c) \le \frac{abc}{8} \Rightarrow S_{ABC}^2 \le \frac{p \cdot r \cdot abc}{8r} \Rightarrow 2r \le \frac{abc}{4S_{ABC}} = R \quad (2).$$

Từ $(1)$ và $(2)$, kết hợp với BĐT Erdős – Mordell cho điểm $H$ ta có

$$d_a + d_b + d_c = HP + HQ + HR \le \frac{HA + HB + HC}{2} \le \frac{3R}{2} \le \frac{3}{4} \cdot \frac{R^2}{r} \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét (Hồ Quang Vinh):* Một số bạn sử dụng định lý Carnot, hoặc BĐT Chebyshev cho hai dãy đơn điệu cùng chiều, kết hợp với hệ thức Euler $OI^2 = R^2 - 2Rr$ cũng cho lời giải đúng. Rất nhiều bạn đọc trên cả nước có lời giải gọn.

---

### Bài T9/463
Giải hệ phương trình:

$$\begin{cases} x(x - 2) + (y - 2)(2z + 1) = 0 & (1) \\ x(y + 1) + (y - 2)(5z + 1) = 0 & (2) \\ \sqrt{(y + 1)^2 + (5z + 1)^2} = 2\sqrt{(x - 2)^2 + (2z + 1)^2} & (3). \end{cases}$$

**Lời giải** *(của nhiều bạn).* Trong mặt phẳng $Oxy$, đặt $\vec{a} = (x; y - 2)$, $\vec{b} = (x - 2; 2z + 1)$, $\vec{c} = (y + 1; 5z + 1)$. Hệ phương trình trở thành

$$\begin{cases} \vec{a} \cdot \vec{b} = 0 \\ \vec{a} \cdot \vec{c} = 0 \\ |\vec{c}| = 2|\vec{b}| \end{cases} \quad (\text{I}).$$

- Nếu $\vec{a} = \vec{0}$ thì $x = 0, y = 2$. Thay vào $(3)$ ta được:

$$\sqrt{9 + (5z + 1)^2} = 2\sqrt{4 + (2z + 1)^2} \Leftrightarrow 9z^2 - 6z - 10 = 0 \Leftrightarrow z = \frac{1 \pm \sqrt{11}}{3}.$$

- Nếu $\vec{a} \ne \vec{0}$ thì từ hai phương trình đầu của hệ $(\text{I})$ suy ra $\vec{b}$ và $\vec{c}$ cùng phương. Kết hợp với phương trình thứ ba của $(\text{I})$ suy ra $\vec{c} = 2\vec{b}$ hoặc $\vec{c} = -2\vec{b}$.
  - Với $\vec{c} = 2\vec{b} \Rightarrow \begin{cases} y + 1 = 2(x - 2) \\ 5z + 1 = 2(2z + 1) \end{cases} \Leftrightarrow \begin{cases} z = 1 \\ y = 2x - 5. \end{cases}$ Thay vào $(1)$ ta được: $x^2 + 4x - 21 = 0 \Leftrightarrow \left[\begin{array}{l} x = 3 \\ x = -7. \end{array}\right.$ Với $x = 3$ thì $y = 1$; với $x = -7$ thì $y = -19$.
  - Với $\vec{c} = -2\vec{b} \Rightarrow \begin{cases} y + 1 = -2(x - 2) \\ 5z + 1 = -2(2z + 1) \end{cases} \Leftrightarrow \begin{cases} z = -\dfrac{1}{3} \\ y = 3 - 2x. \end{cases}$ Thay vào $(1)$ ta được: $3x^2 - 8x + 1 = 0 \Leftrightarrow x = \dfrac{4 \pm \sqrt{13}}{3} \Rightarrow y = \dfrac{1 \mp 2\sqrt{13}}{3}$.

Thử lại, ta thấy các bộ số:

$$\left(0; 2; \frac{1 + \sqrt{11}}{3}\right), \quad \left(0; 2; \frac{1 - \sqrt{11}}{3}\right), \quad (3; 1; 1), \quad (-7; -19; 1),$$

$$\left(\frac{4 + \sqrt{13}}{3}; \frac{1 - 2\sqrt{13}}{3}; -\frac{1}{3}\right), \quad \left(\frac{4 - \sqrt{13}}{3}; \frac{1 + 2\sqrt{13}}{3}; -\frac{1}{3}\right)$$

đều là nghiệm của hệ đã cho.

*Nhận xét (Trần Hữu Nam):* Cũng dùng phương pháp vectơ để giải hệ nhưng một số bạn đã để mất nghiệm vì quên xét trường hợp $\vec{a} = \vec{0}$. Rất nhiều bạn ở các tỉnh thành có lời giải ngắn gọn.

---

### Bài T10/463
Tìm hằng số $m$ lớn nhất để bất đẳng thức sau đúng với mọi số thực không âm $a, b, c, d$:

$$(ab + cd)^2 + (ac + bd)^2 + (ad + bc)^2 \ge ma(b + c)(b + d)(c + d).$$

**Lời giải.** Xét $a = 1, b = 0, c = d = \sqrt{2}$ thì ta có $2^2 + 2 + 2 \ge m \cdot \sqrt{2} \cdot \sqrt{2} \cdot 2\sqrt{2} \Rightarrow \sqrt{2} \ge m$.

Ta sẽ chứng minh bất đẳng thức

$$(ab + cd)^2 + (ac + bd)^2 + (ad + bc)^2 \ge \sqrt{2} \cdot a(b + c)(b + d)(c + d) \quad (1)$$

đúng với mọi số thực không âm $a, b, c, d$.

Thật vậy, theo nguyên lý Dirichlet, trong ba số $a - b, a - c, a - d$ tồn tại hai số có tích không âm. Không mất tính tổng quát, ta giả sử $(a - b)(a - c) \ge 0$. Suy ra

$$d(a - b)(a - c) \ge 0 \Rightarrow d(a^2 + bc) \ge d(ab + ac)$$

$$\Rightarrow a^2d + bcd + ad^2 + abc \ge abd + acd + ad^2 + abc \Rightarrow (a + d)(ad + bc) \ge a(b + d)(c + d).$$

Do đó, áp dụng bất đẳng thức Cauchy, ta có

$$(ab + cd)^2 + (ac + bd)^2 + (ad + bc)^2 \ge \frac{1}{2}(ab + cd + ac + bd)^2 + (ad + bc)^2$$

$$= \frac{1}{2}(a + d)^2(b + c)^2 + (ad + bc)^2 \ge \sqrt{2}(a + d)(b + c)(ad + bc) \ge \sqrt{2}a(b + c)(b + d)(c + d).$$

Như vậy $m = \sqrt{2}$ là số thực lớn nhất thỏa mãn bài toán. $\square$

*Nhận xét (Nguyễn Minh Đức):* Các bạn đã chỉ ra BĐT $(1)$ là bài toán T6/452 (với $x = b/a, y = c/a, z = d/a$ sau khi chia cả hai vế cho $a^4$ nếu $a > 0$; nếu $a = 0$ rõ ràng $(1)$ đúng). Nhiều bạn ở Vĩnh Phúc, Hà Nội, Hưng Yên, Thanh Hóa, Hà Tĩnh, Quảng Bình, Quảng Nam, Long An có lời giải đúng.

---

### Bài T11/463
Cho số nguyên dương $m > 2$. Chứng minh rằng với mọi số tự nhiên $n \ge 3$ thì số $\dfrac{m^{2^n - 1} - 1}{m - 1} - m^n$ luôn có một ước số có dạng $m^a + 1$ (ở đây $a$ là số nguyên không âm).

**Lời giải** *(theo đa số các bạn).* Ta có

$$\frac{m^{2^n - 1} - 1}{m - 1} - m^n = \frac{m^{2^n - 1} - m^{n + 1} + m^n - 1}{m - 1}.$$

Đặt $n + 1 = 2^r s$, trong đó $r, s \in \mathbb{N}$, $s$ lẻ và $r < n$. Xét đa thức

$$P(m) = m^{2^n - 1} - m^{n + 1} + m^n - 1 = m^n\left(m^{2^r(2^{n - r} - s)} + 1\right) - \left(m^{2^r s} + 1\right).$$

Do $s$ và $(2^{n - r} - s)$ là các số lẻ nên $P(m)$ chia hết cho $m^{2^r} + 1$. Suy ra $P(m) = (m^{2^r} + 1)Q(m)$ $(1)$, trong đó $Q(m)$ là đa thức với hệ số nguyên. Vì $P(1) = 0$ nên $Q(1) = 0$ và $Q(m) = (m - 1)T(m)$ $(2)$, trong đó $T(m)$ là đa thức với hệ số nguyên. Từ $(1)$ và $(2)$ suy ra

$$\frac{m^{2^n - 1} - 1}{m - 1} - m^n = (m^{2^r} + 1)T(m)$$

hay số $\dfrac{m^{2^n - 1} - 1}{m - 1} - m^n$ luôn có một ước số có dạng $m^a + 1$ với $a$ là số nguyên không âm. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Trên đây là cách giải của hai bạn Trần Bá Khôi (11T2, THPT chuyên ĐHSP Hà Nội) và Trần Nhật Quang (11T, THPT chuyên KHTN, ĐHQG Hà Nội).

---

### Bài T12/463
Cho tam giác nhọn $ABC$ với $O$ là tâm đường tròn ngoại tiếp tam giác. Gọi $D, E, F$ theo thứ tự là trung điểm của $BC, CA, AB$. Điểm $M$ thuộc đường thẳng $BC$. $N$ là giao điểm của $AM$ và $EF$. $P$ là giao điểm thứ hai của $ON$ và đường tròn ngoại tiếp tam giác $ODM$. $Q$ là điểm đối xứng với $M$ qua trung điểm của $DP$. Chứng minh rằng $Q$ thuộc đường tròn ngoại tiếp tam giác $DEF$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-t12-463.svg' | relative_url }}" alt="Hình vẽ Bài T12/463">
  <figcaption>Bài T12/463</figcaption>
</figure>

Trong lời giải này, kí hiệu $S_I$ chỉ phép đối xứng tâm $I$. Gọi $(O')$ là đường tròn ngoại tiếp $\triangle DEF$; $H$ là điểm đối xứng của $D$ qua $O'$; $I$ là giao điểm của $AD$ và $EF$; $R = S_I(N)$.

Vì $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$ và $D, E, F$ theo thứ tự là trung điểm của $BC, CA, AB$ nên $O$ là trực tâm của $\triangle DFE$ $(1)$.

Vì $O' \in DH$ và $D, E, F$ theo thứ tự là trung điểm của $BC, CA, AB$ nên $EH \perp ED \parallel AB \equiv AF$; $FH \perp FD \parallel AC \equiv AE$. Do đó $H$ là trực tâm của $\triangle AEF$ $(2)$.

Từ $(1)$ và $(2)$, chú ý rằng $\triangle AEF = S_I(\triangle DFE)$, suy ra $H = S_I(O)$ $(3)$.

Vì $Q$ là điểm đối xứng của $M$ qua trung điểm của $DP$ nên $\overrightarrow{PQ} = \overrightarrow{MD}$.

Vì $R = S_I(N)$ và $E, F$ theo thứ tự là trung điểm của $CA, AB$ nên $\overrightarrow{NR} = 2\overrightarrow{NI} = \overrightarrow{MD}$ $(4)$.

Vậy $\overrightarrow{PQ} = \overrightarrow{NR}$. Điều đó có nghĩa là $RQ \parallel NP \equiv NO$.

Từ $(3)$ và $(4)$ ta có $HNOR$ là hình bình hành $\Rightarrow HR \parallel NO$, suy ra $H \in RQ$. Chú ý rằng $HQ \equiv RQ \parallel NP \equiv OP \perp MP \parallel DQ$, suy ra $Q$ thuộc đường tròn đường kính $DH$. Nói cách khác $Q$ thuộc $(O')$ (đpcm). $\square$

*Nhận xét (Nguyễn Minh Hà):* Khá nhiều bạn tham gia giải bài toán này, đa số đều sử dụng phép đối xứng tâm $I$. Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Long An.

---

### Bài L1/463
Bốn mặt phẳng vô hạn tích điện đều với mật độ điện mặt là $-\sigma$, giao nhau, tạo thành một hình chóp đều có cạnh đáy là $a$, cạnh bên là $b$. Tại một điểm nằm trên đường cao của hình chóp cách đáy một đoạn $h$ người ta đặt một quả cầu khối lượng nhỏ $m$, điện tích $+q$. Buông quả cầu không vận tốc ban đầu. Tìm vận tốc của quả cầu khi nó tới va chạm vào mặt hình chóp. Xét các tình huống có thể xảy ra. Giả thiết điện tích trên mặt hình chóp không dịch chuyển.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-l1-463-h1.svg' | relative_url }}" alt="Hình 1 — Hình chóp đều S.ABC">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/giai-l1-463-h2.svg' | relative_url }}" alt="Hình 2 — Thiết diện ASD">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử $S.ABC$ là hình chóp đều (là giao của bốn mặt phẳng tích điện đều), $SH$ là đường cao, $SD$ là đường cao của mặt bên $CSB$ (h.1). Mỗi mặt phẳng tích điện tạo ra một điện trường đều có phương vuông góc với mặt đó và có độ lớn bằng $E = \dfrac{\sigma}{2\varepsilon_0}$. Vì hình chóp là đều nên trong hình chóp, tổng các hình chiếu lên mặt đáy $ABC$ của bốn vectơ cường độ điện trường bằng $0$, còn tổng các hình chiếu lên đường cao $SH$ của các vectơ cường độ điện trường bằng $E_x = E - 3E\cos\alpha$ $(1)$, trong đó $\alpha$ là góc giữa đường cao $SH$ và đường cao của một mặt bên bất kì của hình chóp (h.2). Xét trục $Ox$ hướng dọc theo $SH$. Trên h.2 có tam giác $ASD$; $\vec{E}$ là vectơ cường độ điện trường tạo bởi mặt phẳng $BCS$; $O$ là điểm đặt điện tích $+q$. Ta có:

$$\sin\alpha = \frac{DH}{DS} = \frac{\dfrac{1}{3}DA}{DS} = \frac{\dfrac{1}{3}\dfrac{\sqrt{3}}{2}a}{\sqrt{b^2 - \left(\dfrac{a}{2}\right)^2}} = \frac{a}{\sqrt{3(4b^2 - a^2)}} \quad (2).$$

Từ $(1)$ và $(2)$ ta có:

$$E_x = E - 3E\cos\alpha = E\left(1 - \frac{\sqrt{3}a}{\sqrt{4b^2 - a^2}}\right) \quad (3).$$

Có ba trường hợp sau:
1. $E_x > 0$, tức là khi $b > a$. Khi được buông ra, quả cầu chuyển động theo hướng va chạm mặt đáy hình chóp. Vì điện trường là đều, nên lực tác dụng lên quả cầu là $F_x = qE_x$. Áp dụng định luật bảo toàn năng lượng ta có:

$$\frac{mv^2}{2} = F_x h = qE_x h \Rightarrow v = \sqrt{\frac{\sigma q h}{m\varepsilon_0}\left(1 - \frac{\sqrt{3}a}{\sqrt{4b^2 - a^2}}\right)} \quad (4).$$

2. $E_x = 0$, tức là $b = a$. Khi đó, bên trong hình chóp, cường độ điện trường bằng $0$ và quả cầu không chuyển động.
3. $E_x < 0$, tức là $b < a$. Khi đó quả cầu chuyển động về phía đỉnh hình chóp và va chạm vào đỉnh. Vì $SH = \sqrt{b^2 - \dfrac{a^2}{3}}$ nên $b > \dfrac{a}{\sqrt{3}}$ (h.2). Như vậy phải có $\dfrac{a}{\sqrt{3}} < b < a$. Áp dụng định luật bảo toàn năng lượng ta có $\dfrac{mv^2}{2} = -qE_x(SH - h)$. Từ đó:

$$v = \sqrt{\frac{\sigma q}{m\varepsilon_0}\left(\sqrt{b^2 - \frac{a^2}{3}} - h\right)\left(\frac{\sqrt{3}a}{\sqrt{4b^2 - a^2}} - 1\right)}. \quad \square$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng hai bạn có lời giải đúng: Lê Cao Anh (10F, THPT chuyên Lam Sơn, Thanh Hóa) và Trần Hữu Hoàng (11A1 Lý, THPT chuyên KHTN, ĐHQG Hà Nội).

---

### Bài L2/463
Một khối lập phương đặc, đồng chất, cạnh $2a$, trượt đều không ma sát, vận tốc $v_0$ trên mặt bàn nhẵn – nằm ngang, ở cạnh bàn có một gờ nhỏ. Với điều kiện nào của $v_0$ để vật có thể rơi khỏi bàn. Giả sử kích thước gờ rất nhỏ, không làm sai lệch đáng kể chuyển động quay của vật.

**Lời giải.** Mômen quán tính của khối đối với trục đi qua tâm của hai mặt đối diện là: $I_0 = \dfrac{2}{3}ma^2$.

Mômen quán tính của khối đối với trục $\Delta$ nằm ngang đi qua gờ:

$$I_\Delta = I_0 + m(a\sqrt{2})^2 = \frac{8}{3}ma^2 \quad (1).$$

Ngay sau va chạm, khối sẽ quay quanh trục $\Delta$ với tốc độ góc $\omega$. Áp dụng định luật bảo toàn mômen động lượng đối với trục $\Delta$:

$$mav_0 = I_\Delta \omega \quad (2).$$

Động năng của khối ngay sau va chạm:

$$E_k = \frac{1}{2}I_\Delta \omega^2 \quad (3).$$

Khi khối quay quanh trục $\Delta$ một góc $90^\circ$, thế năng của khối đã tăng một lượng:

$$E_t = mga(\sqrt{2} - 1) \quad (4).$$

Để khối rơi khỏi bàn được thì $E_k \ge E_t$ $(5)$. Thay $E_k, E_t$ ở $(3)$ và $(4)$ vào $(5)$, kết hợp với $(1)$ và $(2)$ ta tìm được:

$$v_0 \ge 4\sqrt{\frac{(\sqrt{2} - 1)ag}{3}}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Có 3 bạn gửi lời giải tới tòa soạn, trong đó chỉ có bạn Trần Hữu Hoàng (11A1 Lý, THPT chuyên KHTN, ĐHQG Hà Nội) có lời giải đúng.
