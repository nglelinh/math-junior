---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 365)"
slug: "11-giai-bai-ky-truoc-365"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 369
month: "03"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/369/11-giai-bai-ky-truoc-365/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/365

*Viết số $2005^{2006}$ thành tổng của các số tự nhiên rồi đem cộng tổng các chữ số của chúng lại. Hỏi kết quả nhận được có thể là $2006$ hoặc $2007$ được không? Vì sao?*

**Lời giải.**
- Chú ý rằng nếu hai số chia $3$ dư $1$ thì tích của chúng cũng chia $3$ dư $1$. Ta có $2005 = 3 \cdot 668 + 1$ nên

$$2005^{2006} = (3u + 1)^{2006} = 3x + 1. \qquad (1)$$

- Giả sử $2005^{2006} = a_1 + a_2 + \cdots + a_n$ với $a_1, a_2, \ldots, a_n$ là các số nguyên dương. Gọi $b_i \ (i = 1, 2, \ldots, n)$ là tổng các chữ số của số $a_i$ thì theo dấu hiệu chia hết cho $3$ ta có $a_i - b_i = 3t_i$ hay $a_i = 3t_i + b_i \ (i = 1, 2, \ldots, n)$. Từ đó và $(1)$ có

$$B = b_1 + b_2 + \cdots + b_n = a_1 + a_2 + \cdots + a_n - 3(t_1 + t_2 + \cdots + t_n) = 3x + 1 - 3(t_1 + t_2 + \cdots + t_n) = 3y + 1. \qquad (2)$$

- Vì $2006 = 3 \cdot 668 + 2$ và $2007 = 3 \cdot 669$ đều không có dạng $3y + 1$ nên $B$ không thể là $2006$ hoặc $2007$. $\square$

*Nhận xét (Việt Hải).* Một số bạn chỉ xét tổng các chữ số của số $2005^{2006}$ rồi kết luận ngay mà không xét tổng các chữ số của các số hạng $a_1, a_2, \ldots, a_n$. Nhiều học sinh ở Vĩnh Phúc, Thái Bình, Thanh Hóa, Hà Tĩnh có lời giải đúng.

---

### Bài T2/365

*Cho tam giác $ABC$ vuông cân tại $A$. Lấy điểm $D$ thuộc nửa mặt phẳng bờ $AB$ không chứa $C$ sao cho tam giác $DAB$ vuông cân tại $D$; điểm $E$ (khác $A$) thuộc đoạn $AD$. Đường thẳng qua $E$, vuông góc với $BE$ cắt $AC$ tại $F$. Chứng minh rằng $EF = EB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-t2-365.svg' | relative_url }}" alt="Hình vẽ giải bài T2/365">
</figure>

**Lời giải.** Trên đoạn $BD$ lấy điểm $K$ sao cho $BK = EA. \quad (1)$

Vì tam giác $DAB$ vuông cân tại $D$ nên $\triangle DKE$ vuông cân tại $D$, suy ra $\widehat{DKE} = 45^\circ$, do đó $\widehat{BKE} = 180^\circ - 45^\circ = 135^\circ$, mà $\widehat{EAF} = 45^\circ + 90^\circ = 135^\circ$ nên

$$\widehat{BKE} = \widehat{EAF}. \qquad (2)$$

Mặt khác, $\widehat{KBE} = 90^\circ - \widehat{DEB} = \widehat{AEF}$ (do $\widehat{BEF} = 90^\circ$). $\qquad (3)$

Từ $(1), (2), (3)$ suy ra $\triangle BKE = \triangle EAF$ (g.c.g), từ đó $EF = EB$. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Ngoài cách giải trên, có thể lấy trung điểm $O$ của $BF$ để chứng minh tam giác $BEF$ vuông cân tại $E$, hoặc từ $E$ hạ các đường vuông góc $EM, EN$ xuống $AB, AC$ ($EM = EN$). Bài toán vẫn đúng chỉ cần tam giác $ABC$ vuông ở $A$.

---

### Bài T3/365

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*

$$\frac{x - y}{x^4 + y^4 + 6}. \qquad (1)$$

**Lời giải.** Ta có $x^4 + 1 \ge 2x^2$; $y^4 + 1 \ge 2y^2$. Do đó

$$x^4 + y^4 + 6 \ge 2x^2 + 2y^2 + 4 = (x + y)^2 + (x - y)^2 + 4 \ge (x - y)^2 + 4 \ge 2\sqrt{(x - y)^2 \cdot 4} = 4|x - y|.$$

Suy ra

$$-\frac{1}{4} \le \frac{x - y}{x^4 + y^4 + 6} \le \frac{1}{4}.$$

Với $x = 1, y = -1$ thì $\dfrac{x - y}{x^4 + y^4 + 6} = \dfrac{1}{4}$; với $x = -1, y = 1$ thì $\dfrac{x - y}{x^4 + y^4 + 6} = -\dfrac{1}{4}$.

Vậy biểu thức $(1)$ có giá trị lớn nhất là $\dfrac{1}{4}$, có giá trị nhỏ nhất là $-\dfrac{1}{4}$. $\square$

*Nhận xét (Trần Hữu Nam).* Vì đổi dấu $(x, y) \mapsto (-x, -y)$ thì giá trị biểu thức $(1)$ đổi dấu nên giá trị lớn nhất và nhỏ nhất đối nhau.

---

### Bài T4/365

*Giải phương trình*

$$\sqrt{2}(x^2 + 8) = 5\sqrt{x^3 + 8}. \qquad (1)$$

**Lời giải.** Điều kiện: $x \ge -2. \quad (*)$

**Cách 1.** Với điều kiện $(*)$ cả hai vế của $(1)$ đều không âm nên

$$(1) \Leftrightarrow 2(x^2 + 8)^2 = 25(x^3 + 8) \Leftrightarrow 2x^4 - 25x^3 + 32x^2 - 72 = 0 \Leftrightarrow (2x^2 - 5x + 6)(x^2 - 10x - 12) = 0. \qquad (2)$$

Nhận thấy $2x^2 - 5x + 6 = 2\left(x^2 - \dfrac{5}{4}\right)^2 + \dfrac{23}{8} > 0$ *(chính xác là $2\left(x - \dfrac{5}{4}\right)^2 + \dfrac{23}{8} > 0$)* với mọi $x$. Do đó $(2) \Leftrightarrow x^2 - 10x - 12 = 0$.

Phương trình này có hai nghiệm $x_1 = 5 - \sqrt{37}$ và $x_2 = 5 + \sqrt{37}$ đều thỏa mãn $(*)$. Vậy tập nghiệm của phương trình $(1)$ là $\{5 + \sqrt{37}; 5 - \sqrt{37}\}$.

**Cách 2.** Đặt $u = \sqrt{x + 2}$, $v = \sqrt{x^2 - 2x + 4}$ ($u \ge 0, v > 0$). Khi đó $u^2 = x + 2$, $v^2 = x^2 - 2x + 4$, $u^2 v^2 = x^3 + 8$, $2u^2 + v^2 = x^2 + 8$. Phương trình $(1)$ có dạng

$$\sqrt{2}(2u^2 + v^2) = 5uv \Leftrightarrow (2\sqrt{2}u - v)(u - \sqrt{2}v) = 0 \Leftrightarrow 2\sqrt{2}u = v \text{ hoặc } u = \sqrt{2}v.$$

- Với $u = \sqrt{2}v$ thì $\sqrt{x + 2} = \sqrt{2x^2 - 4x + 8} \Leftrightarrow 2x^2 - 5x + 6 = 0$. Phương trình này vô nghiệm.
- Với $2\sqrt{2}u = v$ thì $2\sqrt{2x + 4} = \sqrt{x^2 - 2x + 4} \Leftrightarrow x^2 - 10x - 12 = 0$. Phương trình này có hai nghiệm là $5 \pm \sqrt{37}$ đều thỏa mãn $(*)$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Bài toán cơ bản, nhiều bạn làm đúng nhưng lưu ý cần đặt và đối chiếu điều kiện $x \ge -2$.

---

### Bài T5/365

*Hai đường chéo $AC$ và $BD$ của tứ giác nội tiếp $ABCD$ cắt nhau tại $O$. Đường tròn $(S_1)$ ngoại tiếp tam giác $ABO$ và đường tròn $(S_2)$ ngoại tiếp tam giác $CDO$ cắt nhau tại $O$ và $K$. Đường thẳng qua $O$ song song với $AB$ cắt $(S_1)$ tại $N$ và đường thẳng qua $O$ song song với $CD$ cắt $(S_2)$ tại $M$. Gọi $P$ và $Q$ theo thứ tự là các điểm thuộc $ON$ và $OM$ sao cho $\dfrac{OP}{PN} = \dfrac{MQ}{QO}$. Chứng minh rằng bốn điểm $O, K, P, Q$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-t5-365.svg' | relative_url }}" alt="Hình vẽ giải bài T5/365">
</figure>

**Lời giải.** Không mất tính tổng quát, giả sử rằng $\widehat{ABO} \ge \widehat{BAO}$. Từ giả thiết tứ giác $ABCD$ nội tiếp và $ON \parallel AB$; $OM \parallel CD$ ta có

$$\widehat{NOA} = \widehat{OAB} = \widehat{ODC} = \widehat{DOM} = \widehat{DCM} = \widehat{CMO}.$$

Mặt khác $\widehat{KMC} = 180^\circ - \widehat{KOC} = \widehat{KOA}$. Từ đó $\widehat{KMO} = \widehat{KON}$.

Tương tự ta cũng chứng minh được $\widehat{KNO} = \widehat{KOM}$.

Do đó $\triangle KOM \backsim \triangle KNO$, suy ra

$$\frac{KM}{OM} = \frac{KO}{ON}. \qquad (1)$$

Lại từ giả thiết $\dfrac{OP}{PN} = \dfrac{MQ}{QO} \Rightarrow \dfrac{OM}{MQ} = \dfrac{ON}{OP}. \qquad (2)$

Từ $(1)$ và $(2)$ thu được $\dfrac{KM}{MQ} = \dfrac{KO}{OP}$, kết hợp với $\widehat{KMQ} = \widehat{KOP}$ ta nhận thấy $\triangle KMQ \backsim \triangle KOP$, dẫn đến $\widehat{KPO} = \widehat{KQM} = 180^\circ - \widehat{KQO}$.

Vậy bốn điểm $O, K, P, Q$ cùng nằm trên một đường tròn (đpcm). $\square$

*Nhận xét (Hồ Quang Vinh).* Điểm căn bản của bài toán là phát hiện cặp tam giác đồng dạng $KMQ$ và $KOP$.

---

### Bài T6/365

*Một hộp đựng chín thẻ được đánh số từ $1$ đến $9$. Hỏi phải rút ra ít nhất bao nhiêu thẻ để xác suất có ít nhất một thẻ ghi số chia hết cho $4$ phải lớn hơn $\dfrac{5}{6}$?*

**Lời giải.** Nhận thấy trong chín thẻ đã cho có hai thẻ ghi số chia hết cho $4$ (các thẻ ghi số $4$ hoặc $8$); bảy thẻ còn lại ghi số không chia hết cho $4$.

Giả sử ta rút ra $x$ thẻ ($1 \le x \le 9, \, x \in \mathbb{N}$); số cách chọn $x$ từ $9$ thẻ trong hộp là $C_9^x$; số phần tử của không gian mẫu là $n(\Omega) = C_9^x$.

Gọi $A$ là biến cố *"trong số $x$ thẻ rút ra, có ít nhất một thẻ ghi số chia hết cho $4$"*, thế thì biến cố đối của $A$ là $\overline{A}$: *"trong số $x$ thẻ rút ra, không có thẻ nào ghi số chia hết cho $4$"*.

Số cách chọn tương ứng với biến cố $\overline{A}$ là $n(\overline{A}) = C_7^x$. Ta có

$$P(\overline{A}) = \frac{n(\overline{A})}{n(\Omega)} = \frac{C_7^x}{C_9^x} = \frac{(9 - x)(8 - x)}{72}.$$

Do đó

$$P(A) = 1 - P(\overline{A}) > \frac{5}{6} \Leftrightarrow P(\overline{A}) = \frac{(9 - x)(8 - x)}{72} < \frac{1}{6}$$

hay $x^2 - 17x + 60 < 0 \Leftrightarrow 5 < x < 12$; suy ra $6 \le x \le 9$ (vì $1 \le x \le 9, \, x \in \mathbb{N}$).

Giá trị nhỏ nhất của $x$ là $6$. Vậy số thẻ phải rút ra ít nhất mà ta phải tìm là $6$. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Dùng biến cố đối $P(A) = 1 - P(\overline{A})$ giúp lời giải ngắn gọn hơn nhiều so với tính trực tiếp.

---

### Bài T7/365

*Cho $n$ số thực $x_1, x_2, \ldots, x_n$ thuộc $[a; b]$. Chứng minh rằng*

$$\sum_{i=1}^n \left(x_i - \frac{a + b}{2}\right)^2 \ge \sum_{i=1}^n \left(x_i - \frac{1}{n}\sum_{j=1}^n x_j\right)^2.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải** *(theo đa số bạn).* Bất đẳng thức đã cho tương đương với

$$\sum_{i=1}^n \left(x_i^2 - (a + b)x_i + \frac{(a + b)^2}{4}\right) \ge \sum_{i=1}^n \left(x_i^2 - \frac{2}{n}x_i\sum_{j=1}^n x_j + \left(\frac{1}{n}\sum_{j=1}^n x_j\right)^2\right)$$

$$\Leftrightarrow n\cdot\frac{(a + b)^2}{4} - (a + b)\sum_{i=1}^n x_i + \frac{1}{n}\left(\sum_{i=1}^n x_i\right)^2 \ge 0$$

$$\Leftrightarrow \left(\sqrt{n}\frac{a + b}{2} - \frac{1}{\sqrt{n}}\sum_{i=1}^n x_i\right)^2 \ge 0 \quad (\text{luôn đúng}).$$

Vậy bất đẳng thức đã cho luôn đúng. Đẳng thức xảy ra khi và chỉ khi $\dfrac{1}{n}\displaystyle\sum_{i=1}^n x_i = \dfrac{a + b}{2}$. $\square$

*Nhận xét (Nguyễn Thanh Hồng).* Bài toán không cần dùng giả thiết $x_i \in [a; b]$; thực chất $\displaystyle\sum_{i=1}^n (x_i - \alpha)^2 \ge \sum_{i=1}^n \left(x_i - \frac{1}{n}\sum_{j=1}^n x_j\right)^2$ đúng với mọi $\alpha, x_i \in \mathbb{R}$.

---

### Bài T8/365

*Gọi $H$ là trực tâm của một tam giác nhọn $ABC$ có độ dài các cạnh $BC = a$, $CA = b$ và $AB = c$. Chứng minh bất đẳng thức*

$$\frac{HA^2 + HB^2 + HC^2}{a^2 + b^2 + c^2} \le (\cot A \cdot \cot B)^2 + (\cot B \cdot \cot C)^2 + (\cot C \cdot \cot A)^2.$$

**Lời giải.** Trước hết, xin phát biểu không chứng minh bốn nhận xét đơn giản (kí hiệu $\sum$ là tổng được lấy dưới dạng hoán vị vòng quanh):
- *Nhận xét 1.* Cho tam giác $ABC$, điểm $M$ và các số $\alpha, \beta, \gamma$. Ta có $(\sum \alpha)(\sum \alpha MA^2) \ge \sum \beta\gamma BC^2$. Đẳng thức xảy ra khi và chỉ khi $\sum \alpha\overrightarrow{MA} = \vec{0}$.
- *Nhận xét 2.* Cho tam giác $ABC$ nhọn, các đường cao $AA_1, BB_1, CC_1$ đồng quy tại $H$. Ta có $\dfrac{HA_1}{AA_1} = \cot B \cot C$; $\dfrac{HB_1}{BB_1} = \cot C \cot A$; $\dfrac{HC_1}{CC_1} = \cot A \cot B$.
- *Nhận xét 3.* Cho tam giác $ABC$ nhọn, các đường cao $AA_1, BB_1, CC_1$ đồng quy tại $H$. Ta có $\sum B_1C_1\overrightarrow{HA_1} = \vec{0}$.
- *Nhận xét 4.* Cho tam giác $ABC$ nhọn, $H$ là trực tâm, $R$ là bán kính đường tròn ngoại tiếp. Ta có $HA = 2R\cos A$; $HB = 2R\cos B$; $HC = 2R\cos C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-t8-365.svg' | relative_url }}" alt="Hình vẽ giải bài T8/365">
</figure>

Trở lại việc chứng minh bài toán. Áp dụng nhận xét 1 cho tam giác $A_1B_1C_1$, điểm $H$ và các số $a^2, b^2, c^2$, ta có

$$\left(\sum a^2\right)\left(\sum a^2 HA_1^2\right) \ge \sum b^2 c^2 B_1C_1^2.$$

Từ đó, với chú ý rằng $B_1C_1 = HA\sin A$, $C_1A_1 = HB\sin B$, $A_1B_1 = HC\sin C$, ta thấy

$$\left(\sum a^2\right)\left(\sum a^2 HA_1^2\right) \ge \sum HA^2 b^2 c^2 \sin^2 A.$$

Suy ra $\left(\sum a^2\right)\left(\sum 4S_a^2\right) \ge \sum HA^2 \cdot 4S^2$ ($S_a, S_b, S_c, S$ theo thứ tự là diện tích của các tam giác $HBC, HCA, HAB, ABC$). Do đó, theo nhận xét 2,

$$\frac{\sum HA^2}{\sum a^2} \le \sum \left(\frac{S_a}{S}\right)^2 = \sum \left(\frac{HA_1}{AA_1}\right)^2 = \sum (\cot B \cot C)^2.$$

Đẳng thức xảy ra khi và chỉ khi

$$\sum a^2\overrightarrow{HA_1} = \vec{0} \Leftrightarrow \frac{B_1C_1}{a^2} = \frac{C_1A_1}{b^2} = \frac{A_1B_1}{c^2} \quad (\text{theo nhận xét 3})$$

$$\Leftrightarrow \frac{2R\cos A \sin A}{4R^2\sin^2 A} = \frac{2R\cos B \sin B}{4R^2\sin^2 B} = \frac{2R\cos C \sin C}{4R^2\sin^2 C} \quad (\text{theo nhận xét 4})$$

$$\Leftrightarrow \cot A = \cot B = \cot C \Leftrightarrow A = B = C \Leftrightarrow \text{Tam giác } ABC \text{ đều}. \quad \square$$

*Nhận xét (Nguyễn Minh Hà).* Bạn Vũ Minh Thắng (10T1, Khối THPT chuyên ĐHSP Hà Nội) đã chuyển về bất đẳng thức đại số tương đương $16S^2 \sum a^2(b^2 + c^2 - a^2) \le (\sum a^2)\sum (c^2 + a^2 - b^2)(a^2 + b^2 - c^2)$ và dùng công thức Heron, bất đẳng thức Schur để mở rộng bài toán cho mọi tam giác (không cần giả thiết tam giác nhọn).

---

### Bài T9/365

*Cho $p$ là số nguyên tố lớn hơn $3$ và $k = \left[\dfrac{2p}{3}\right]$. (Kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$). Chứng minh rằng $\displaystyle\sum_{i=1}^k C_p^i$ chia hết cho $p^2$.*

**Lời giải** *(theo bạn Hoàng Nghĩa Đức, 12A1, THPT chuyên Phan Bội Châu, Nghệ An).* Ta có $C_p^i = \dfrac{p(p - 1)\cdots(p - i + 1)}{i!} = px_i$, ở đó $x_i = \dfrac{(p - 1)\cdots(p - i + 1)}{i!} \in \mathbb{Z}$ (do $1 \le i < p$).

Vậy $i! x_i = (p - 1)\cdots(p - i + 1) \equiv (-1)^{i-1}(i - 1)! \pmod{p}$. Suy ra

$$ix_i \equiv (-1)^{i-1} \pmod{p}. \qquad (1)$$

Đặt $y_i = \dfrac{(p - 1)!}{i}$ thì $iy_i = (p - 1)!$. $\qquad (2)$

Theo định lí Wilson ta có $(p - 1)! \equiv -1 \pmod{p}$ nên từ $(2)$ suy ra $iy_i \equiv -1 \pmod{p}. \quad (3)$

Từ $(1)$ và $(3)$ ta có $x_i \equiv (-1)^i y_i \pmod{p}$. Bài toán quy về chứng minh $\displaystyle\sum_{i=1}^k x_i \equiv 0 \pmod{p}$ hay $S = \displaystyle\sum_{i=1}^k (-1)^{i-1} y_i \equiv 0 \pmod{p}$.

Ta có

$$S = \sum_{i=1}^k y_i - 2\sum_{2i \le k} y_{2i} = \sum_{i=1}^k y_i - \sum_{2i \le k} y_i \quad (\text{vì } 2y_{2i} = y_i).$$

- *Trường hợp $p = 6l + 1$.* Khi đó $k = 4l$. Ta có $\displaystyle\sum_{i=1}^{4l} y_i - \sum_{i=1}^{2l} y_i = \sum_{i=2l+1}^{4l} y_i$. Chú ý rằng $y_t + y_{p-t} = \dfrac{(p - 1)!p}{t(p - t)} \mathrel{\vdots} p$ nên $y_{2l+1} + y_{4l} \equiv y_{2l+2} + y_{4l-1} \equiv \cdots \equiv y_{3l} + y_{3l+1} \equiv 0 \pmod{p}$. Do đó $S \equiv 0 \pmod{p}$.
- *Trường hợp $p = 6l + 5$.* Khi đó $k = 4l + 3$. Ta có $S = \displaystyle\sum_{i=1}^{4l+3} y_i - \sum_{i=1}^{2l+1} y_i = \sum_{i=2l+2}^{4l+3} y_i$. Vì $y_{2l+2} + y_{4l+3} \equiv y_{2l+3} + y_{4l+2} \equiv \cdots \equiv y_{3l+2} + y_{3l+3} \equiv 0 \pmod{p}$ nên $S \equiv 0 \pmod{p}$. $\square$

*Nhận xét (Đặng Hùng Thắng).* Đây là bài toán A5 kì thi Putnam 1996 (Mỹ). Các bạn Mạc Thế Trường (Vĩnh Phúc), Trần Tuấn An (Nghệ An), Võ Thành Văn (Thừa Thiên – Huế), Lương Thu Hương (Thái Bình) có lời giải tốt.

---

### Bài T10/365

*Hãy xác định các góc của tam giác $ABC$, biết rằng*

$$\cos\frac{5A}{2} + \cos\frac{5B}{2} + \cos\frac{5C}{2} = \frac{3\sqrt{3}}{2}.$$

**Lời giải.** Trước hết ta có các nhận xét sau:
1. $\cos\dfrac{5A}{2} + \cos\dfrac{5B}{2} + \cos\dfrac{5C}{2} = \dfrac{3\sqrt{3}}{2} > 2$, suy ra cả ba $\cos\dfrac{5A}{2}, \cos\dfrac{5B}{2}, \cos\dfrac{5C}{2}$ đều là các số dương.
2. Với $0 < x < \pi$ và $\cos\dfrac{5x}{2} > 0$ thì hoặc $0 < x < \dfrac{\pi}{5}$ hoặc $\dfrac{3\pi}{5} < x < \pi$. Do vai trò của ba góc $A, B, C$ là như nhau, không mất tính tổng quát ta giả sử $A \ge B, A \ge C$. Từ hai nhận xét trên suy ra $0 < B, C < \dfrac{\pi}{5}$ và $\dfrac{3\pi}{5} < A < \pi$.
3. Nếu $-\dfrac{\pi}{2} < x, y, z, t < \dfrac{\pi}{2}$ thì

$$\cos x + \cos y + \cos z + \cos t = 2\cos\frac{x + y}{2}\cos\frac{x - y}{2} + 2\cos\frac{z + t}{2}\cos\frac{z - t}{2}$$

$$\le 2\cos\frac{x + y}{2} + 2\cos\frac{z + t}{2} = 4\cos\frac{x + y + z + t}{4}\cos\frac{x + y - z - t}{4} \le 4\cos\frac{x + y + z + t}{4}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = t$ (đây là trường hợp riêng của bất đẳng thức Jensen cho hàm lõm $\cos x$ trên $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$).

Áp dụng nhận xét 3 với $x = \dfrac{5B}{2}$, $y = \dfrac{5C}{2}$, $z = \dfrac{5A}{2} - 2\pi$, $t = \dfrac{\pi}{6}$ ta có

$$\cos\frac{5A}{2} + \cos\frac{5B}{2} + \cos\frac{5C}{2} + \cos\frac{\pi}{6} = \cos z + \cos x + \cos y + \cos t \le 4\cos\frac{x + y + z + t}{4} = 4\cos\frac{\pi}{6}.$$

Do đó $\cos\dfrac{5A}{2} + \cos\dfrac{5B}{2} + \cos\dfrac{5C}{2} \le 3\cos\dfrac{\pi}{6} = \dfrac{3\sqrt{3}}{2}$.

Như vậy theo giả thiết thì đẳng thức xảy ra. Bởi vậy $\dfrac{5A}{2} - 2\pi = \dfrac{5B}{2} = \dfrac{5C}{2} = \dfrac{\pi}{6}$, tức là $A = \dfrac{13\pi}{15}$, $B = C = \dfrac{\pi}{15}$.

**Kết luận.** Trong ba góc $A, B, C$ có một góc có số đo bằng $\dfrac{13\pi}{15}$ và hai góc còn lại có số đo bằng $\dfrac{\pi}{15}$. $\square$

*Nhận xét (Nguyễn Minh Đức).* Đây là bài đề nghị của kì thi Olympic 30-4 lần thứ XII năm 2006.

---

### Bài T11/365

*Cho $(x_n), \, (n = 1, 2, \ldots)$ là một dãy số bị chặn trên và thỏa mãn điều kiện $x_{n+2} \ge \dfrac{1}{4}x_{n+1} + \dfrac{3}{4}x_n$ với mọi $n = 1, 2, \ldots$. Chứng minh rằng dãy số $(x_n), \, (n = 1, 2, \ldots)$ có giới hạn khi $n$ tăng lên vô hạn.*

**Lời giải** *(theo đa số các bạn).* Gọi $A$ là cận trên của dãy $(x_n)$ và xét dãy $(A_n)$ với $A_n = \min\{x_n, x_{n+1}\}$. Khi đó hiển nhiên dãy $(A_n)$ cũng bị chặn trên bởi $A$. Do

$$A_n = \min\{x_n, x_{n+1}\} = \min\left\{x_n, x_{n+1}, \frac{1}{4}x_{n+1} + \frac{3}{4}x_n\right\} \le \min\left\{x_{n+1}, \frac{1}{4}x_{n+1} + \frac{3}{4}x_n\right\} \le \min\{x_{n+1}, x_{n+2}\} = A_{n+1}.$$

Ta thấy dãy $(A_n)$ là đơn điệu tăng và bị chặn trên nên nó có giới hạn $\displaystyle\lim_{n \to +\infty} A_n = B$. Ta chứng minh dãy đã cho cũng có giới hạn bằng $B$. Theo định nghĩa thì từ $\displaystyle\lim_{n \to +\infty} A_n = B$ suy ra với mọi $\varepsilon > 0$ đều tồn tại $N_0 \in \mathbb{N}$ sao cho với mọi $n > N_0$ ta đều có $B - \dfrac{\varepsilon}{7} < A_n < B + \dfrac{\varepsilon}{7}$.

Xét các chỉ số $m > N_0 + 1$ thì $x_{m-1} \ge A_{m-1} > B - \dfrac{\varepsilon}{7}$. Xét hai trường hợp:
1. Nếu $x_m < B + \dfrac{\varepsilon}{7}$ thì $B - \dfrac{\varepsilon}{7} < A_m \le x_m < B + \dfrac{\varepsilon}{7}$. $\qquad (1)$
2. Nếu $x_m \ge B + \dfrac{\varepsilon}{7}$ thì từ định nghĩa dãy $(A_n)$ ta có $x_{m+1} < B + \dfrac{\varepsilon}{7}$. Suy ra

$$x_m \text{ (hay từ } 4x_{m+1} \ge x_m + 3x_{m-1}\text{)} \Rightarrow x_m \le 4x_{m+1} - 3x_{m-1} < 4\left(B + \frac{\varepsilon}{7}\right) - 3\left(B - \frac{\varepsilon}{7}\right) = B + \varepsilon,$$

nên $B - \varepsilon < B + \dfrac{\varepsilon}{7} \le x_m < B + \varepsilon$. $\qquad (2)$

Từ $(1)$ và $(2)$ suy ra với mọi $m > N_0 + 1$, ta đều có $B - \varepsilon < x_m < B + \varepsilon$, điều phải chứng minh. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Có thể mở rộng bài toán bằng cách thay $\dfrac{1}{4}, \dfrac{3}{4}$ bởi cặp số dương bất kì có tổng bằng $1$.

---

### Bài T12/365

*Gọi $\alpha, \alpha'; \beta, \beta'$ và $\gamma, \gamma'$ tương ứng là số đo các cặp góc nhị diện đối diện cạnh $BC, DA; CA, DB$ và $AB, DC$ của một tứ diện $ABCD$. Chứng minh rằng*

$$\sin\alpha + \sin\alpha' + \sin\beta + \sin\beta' + \sin\gamma + \sin\gamma' \le 4\sqrt{2}. \qquad (*)$$

*Đẳng thức xảy ra khi nào?*

**Lời giải** *(theo bạn Châu Tuấn Kiệt, 11T1, THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long và Nguyễn Thị Cẩm Hằng, 12 Toán, THPT chuyên Hà Tĩnh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-t12-365.svg' | relative_url }}" alt="Hình vẽ giải bài T12/365">
</figure>

Kí hiệu $a, b, c, d$ lần lượt là diện tích các mặt đối diện với các đỉnh $A, B, C, D$ của tứ diện $ABCD$. Đặt $u = \sum \cos^2\alpha$ và $v = \sum \sin^2\alpha$ (tổng lấy theo cả $6$ góc nhị diện).

Theo công thức hình chiếu (về diện tích), ta có $d = a\cos\alpha + b\cos\beta + c\cos\gamma. \quad (1)$

Áp dụng bất đẳng thức Bunyakovsky, ta được

$$d^2 \le (a^2 + b^2 + c^2)(\cos^2\alpha + \cos^2\beta + \cos^2\gamma). \qquad (2)$$

Từ $(2)$ suy ra

$$1 + \cos^2\alpha + \cos^2\beta + \cos^2\gamma \ge \frac{a^2 + b^2 + c^2 + d^2}{a^2 + b^2 + c^2}. \qquad (3)$$

Sau đó, cộng vế đối vế bốn bất đẳng thức có dạng $(3)$ ta thu được bất đẳng thức sau

$$2(u + 2) \ge \frac{1}{3}(x + y + z + t)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z} + \frac{1}{t}\right) \ge \frac{16}{3} \qquad (4)$$

trong đó $x, y, z, t$ được xác định bởi $x + a^2 = y + b^2 = z + c^2 = t + d^2 = a^2 + b^2 + c^2 + d^2$.

Đến đây, từ $(4)$ và $u + v = 6$ ta đánh giá được

$$u \ge \frac{2}{3} \quad \text{và} \quad v \le \frac{16}{3}. \qquad (5)$$

Để đánh giá $s = \sin\alpha + \sin\alpha' + \sin\beta + \sin\beta' + \sin\gamma + \sin\gamma' = \sum \sin\alpha$, ta dựa vào bất đẳng thức Bunyakovsky / trung bình cộng – trung bình nhân. Từ $(5)$ có

$$s^2 = \left(\sum \sin\alpha\right)^2 \le 6\left(\sum \sin^2\alpha\right) = 6v \le 6 \cdot \frac{16}{3} = 32. \qquad (6)$$

Từ đó ta thu được $s \le 4\sqrt{2}$ (đpcm).

Dấu đẳng thức ở $(*)$ xảy ra khi và chỉ khi đồng thời xảy ra ở $(2), (4), (5)$ và $(6)$, nghĩa là $a : b : c = \cos\alpha : \cos\beta : \cos\gamma$, v.v...; $x = y = z = t \Leftrightarrow a = b = c = d \Leftrightarrow ABCD$ là tứ diện đều ($\alpha = \alpha' = \beta = \beta' = \gamma = \gamma'$, $u = \dfrac{2}{3}, v = \dfrac{16}{3}$, $\sin\alpha = \cdots = \dfrac{2\sqrt{2}}{3}$). Vậy $s = 4\sqrt{2} \Leftrightarrow ABCD$ là tứ diện đều. $\square$

*Nhận xét (Nguyễn Đăng Phất).* Ngoài cách trên, có thể xuất phát từ định lí "con nhím" $\displaystyle\sum_i a_i\vec{n}_i = \vec{0}$ để thu được bất đẳng thức kép $\dfrac{1}{4}\left(\sum a^2\right)^2 \le \left(\sum a^2 b^2\right)u \le \dfrac{3}{8}\left(\sum a^2\right)^2 u$, từ đó suy ra $(5)$ và $(6)$.

---

### Bài L1/365

*Đặt vật $AB$ vuông góc với trục chính $O_1O_2$ của thấu kính $L$ và gương cầu lõm $G$ như hình vẽ. Thấu kính $L$ có tiêu cự $f_1 = 20\text{ cm}$, gương cầu lõm $G$ có tiêu cự $f_2 = 12\text{ cm}$.*
1. *Xác định giá trị $a = O_1O_2$ để ảnh của $AB$ tạo bởi hệ có chiều cao không đổi khi dịch chuyển vật $AB$ dọc theo trục chính trước thấu kính $L$.*
2. *Nếu lấy thấu kính $L$ đi thì ảnh của $AB$ hứng được trên một màn ảnh $E$ cao $0{,}9\text{ cm}$. Sau khi lấy thấu kính $L$ đi và thay vào đó một bản thủy tinh có hai mặt song song dày $e = 2\text{ cm}$ thì phải dịch chuyển màn $E$ ra xa hệ thêm một đoạn $13\text{ cm}$ ta mới hứng được ảnh rõ nét của $AB$ và ảnh này cao $1{,}2\text{ cm}$. Hãy tính chiết suất $n$ của thủy tinh làm bản mặt song song.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-l1-365-a.svg' | relative_url }}" alt="Hình vẽ đề bài L1/365">
</figure>

**Lời giải** *(theo bạn Trần Thế Minh, K33A1, THPT Nguyễn Huệ, Kì Anh, Hà Tĩnh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-l1-365-b.svg' | relative_url }}" alt="Sơ đồ quang học giải bài L1/365">
</figure>

1. Khi dịch chuyển $AB$ dọc theo trục chính của quang hệ, thì tia tới từ $B$ song song với trục chính tới quang hệ luôn không đổi. Do đó để ảnh của $AB$ tạo bởi quang hệ có chiều cao không đổi thì tia ló khỏi quang hệ của tia tới nói trên phải song song với trục chính. Như vậy có thể có hai trường hợp:
   - Đỉnh gương $O_2$ trùng với tiêu điểm $F_1$ của $L$. Khi đó $a = f_1 = 20\text{ cm}$.
   - Quang tâm (tâm cầu) $C$ của gương $G$ trùng với tiêu điểm $F_1$ của $L$. Khi đó $a = f_1 + 2f_2 = 44\text{ cm}$.

2. Khi chưa đặt bản mặt song song, sơ đồ tạo ảnh: $AB \xrightarrow[d, d']{G} A'B'$. Ta có

$$d' = \frac{df_2}{d - f_2}; \qquad (1)$$

$$K_1 = \frac{f_2}{f_2 - d}; \quad |K_1| = \frac{A'B'}{AB} = \frac{0{,}9}{AB}. \qquad (2)$$

Khi đặt bản mặt song song, sơ đồ tạo ảnh:

$$AB \xrightarrow{\text{bản mặt}} A_1B_1 \xrightarrow[(d - \Delta d)]{G} A_2B_2 \xrightarrow[(d' + b - \Delta d)]{\text{bản mặt}} A_3B_3$$

với $b = 13\text{ cm}$ và $\Delta d$ là độ dịch chuyển so với vật của ảnh tạo bởi bản mặt song song:

$$\Delta d = \frac{e(n - 1)}{n}. \qquad (3)$$

Ta có

$$d' + b - \Delta d = \frac{(d - \Delta d)f_2}{d - \Delta d - f_2}. \qquad (4)$$

Lại có

$$K_2 = \frac{f_2}{f_2 - (d - \Delta d)}; \quad |K_2| = \frac{A_2B_2}{AB} = \frac{A_3B_3}{AB} = \frac{1{,}2}{AB}. \qquad (5)$$

Từ $(2)$ và $(5)$, ta thấy $\dfrac{|K_1|}{|K_2|} = \dfrac{0{,}9}{1{,}2} = \dfrac{3}{4} \Rightarrow \dfrac{f_2 - (d - \Delta d)}{f_2 - d} = \dfrac{3}{4} \Rightarrow f_2 = d - 4\Delta d. \quad (6)$

Từ $(1), (4)$ và $(6)$, rút ra

$$(\Delta d)^2 - 13(\Delta d) + 12 = 0 \Rightarrow \left[\begin{array}{l} \Delta d = 12 \\ \Delta d = 1. \end{array}\right.$$

- Với $\Delta d = 12$, từ $(3)$ được $n = -\dfrac{1}{5}$ (loại).
- Với $\Delta d = 1$, từ $(3)$ được $n = 2$ (nhận).

Vậy chiết suất của chất làm bản mặt song song là $n = 2$. $\square$ *(Nguyễn Xuân Quang)*

---

### Bài L2/365

*Hai hạt có cùng khối lượng $m$, mang điện tích là $q$ và $-q$ bắt đầu chuyển động với vận tốc ban đầu bằng $0$ trong một từ trường đều $\vec{B}$, vuông góc với đoạn thẳng nối chúng có độ dài $R$ (hình vẽ).*
1. *Tìm giá trị cực tiểu $B_0$ của cảm ứng từ (từ trường tới hạn) để hai hạt không va chạm với nhau.*
2. *Tính khoảng cách $r$ khi hai hạt tiến gần nhau nhất trong trường hợp $B > B_0$.*
3. *Tìm vận tốc các hạt và khoảng cách giữa chúng tại thời điểm hai hạt tiến đến gần nhau nhất trong từ trường tới hạn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-l2-365-a.svg' | relative_url }}" alt="Hình vẽ đề bài L2/365">
</figure>

**Lời giải.** Quỹ đạo chuyển động của hai hạt điện tích có dạng như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/giai-l2-365-b.svg' | relative_url }}" alt="Quỹ đạo chuyển động hai điện tích trong từ trường đều">
</figure>

1. Do tính đối xứng của quỹ đạo chuyển động của hai hạt điện tích nên chỉ cần xét chuyển động của một điện tích (chẳng hạn điện tích $q$). Theo hình vẽ, khi khoảng cách giữa hai điện tích có giá trị nhỏ nhất thì thành phần vận tốc theo phương $Ox$ bằng $0$.

Phương trình định luật II Newton cho hạt điện tích $q$ có dạng $\vec{f} + \vec{F} = m\vec{a} \ (1)$, trong đó $\vec{f}$ là lực điện, $\vec{F}$ là lực Lorentz tác dụng lên hạt mang điện $q$ có khối lượng $m$, còn $\vec{a}$ là gia tốc của hạt điện tích.

Chiếu phương trình $(1)$ lên các phương $Ox, Oy$ ta được

$$f - qv_y B = ma_x = m\frac{dv_x}{dt}, \qquad (2)$$

$$F_y = qv_x B = ma_y = m\frac{dv_y}{dt}. \qquad (3)$$

Phương trình $(3)$ viết lại dưới dạng $qv_x B\,dt = m\,dv_y$ hay $qB\,dx = m\,dv_y. \quad (4)$

Tích phân hai vế phương trình $(4)$ thu được $qBx = mv_y + C$. Từ điều kiện ban đầu $x = 0, v_y = 0$ nên $C = 0$, vậy $qBx = mv_y. \quad (5)$

Khi khoảng cách giữa hai điện tích nhỏ nhất thì $v_x = 0$, kí hiệu vận tốc và hoành độ của hạt tương ứng là $v_1$ và $x_1$, phương trình $(5)$ viết lại là $qBx_1 = mv_1. \quad (6)$

Áp dụng định luật bảo toàn năng lượng ta có

$$-\frac{kq^2}{R} = 2 \cdot \frac{mv_1^2}{2} + \left(-\frac{kq^2}{R - 2x_1}\right). \qquad (7)$$

Từ các phương trình $(6)$ và $(7)$ qua vài phép biến đổi ta được

$$2RB^2 x_1^2 - R^2 B^2 x_1 + 2mk = 0. \qquad (8)$$

Phương trình $(8)$ có nghiệm khi $\Delta \ge 0$, hay $B \ge \dfrac{4}{R}\sqrt{\dfrac{mk}{R}}$. Từ đây dễ dàng thấy rằng giá trị cực tiểu của $B$ để hai hạt không va chạm với nhau là

$$B_0 = \frac{4}{R}\sqrt{\frac{mk}{R}} = \frac{2}{R}\sqrt{\frac{m}{\pi\varepsilon_0 R}}, \qquad (9)$$

ở đây ta đã thay $k = \dfrac{1}{4\pi\varepsilon_0}$.

2. Khi $B > B_0$, phương trình $(8)$ có hai nghiệm, ta lấy nghiệm $x_1$ nhỏ hơn (hoặc nghiệm ứng với điểm tới gần đầu tiên khi $x_1$ tăng từ $0$; *lưu ý: bản in lấy dấu $+$ ở $x_1$ và viết $r = R - x_1$, thực tế do đối xứng hai hạt dịch chuyển mỗi hạt một đoạn $x_1$ nên khoảng cách giữa chúng là $r = R - 2x_1$*). Theo bản in tạp chí:

$$x_1 = \frac{R^2 B^2 + \sqrt{R^4 B^4 - 16mkRB^2}}{4RB^2}, \qquad r = R - x_1 = \frac{3R^2 B^2 - \sqrt{R^4 B^4 - 16mkRB^2}}{4RB^2}.$$

3. Khi $B = B_0$ thì $\Delta = 0$, suy ra $x_1 = \dfrac{R}{4}. \quad (10)$ Trong trường hợp này, khoảng cách nhỏ nhất giữa hai hạt theo bản in là $r = R - x_1 = \dfrac{3R}{4}$ *(và nếu tính đúng $R - 2x_1$ thì $r = \dfrac{R}{2}$)*. Từ $(6), (9), (10)$ ta tìm được

$$v_1 = q\sqrt{\frac{k}{mR}} = \frac{q}{2}\sqrt{\frac{1}{\pi\varepsilon_0 mR}}. \quad \square$$

*(Nguyễn Văn Thuận)*
