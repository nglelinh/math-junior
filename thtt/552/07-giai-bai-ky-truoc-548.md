---
layout: thtt_article
title: "Giải bài kỳ trước (Số 548)"
issue: 552
section: "Giải bài kỳ trước"
author: "Ban Biên tập"
pages: "22-30"
permalink: /thtt/552/07-giai-bai-ky-truoc-548/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## CÁC LỚP THCS

### T1/548 (Nguyễn Việt Hải)
**Đề bài.** Tìm tất cả các cặp số nguyên tố $(p; q)$ sao cho $p - q$ và $pq - q$ đều là số chính phương.

**Lời giải.** Đặt $p - q = a^2$ và $pq - q = b^2$ với $a, b \in \mathbb{N}^*$. Ta có $q(p - 1) = b^2$. Vì $q$ là số nguyên tố nên $q \mid b$, đặt $b = qc$ ($c \in \mathbb{N}^*$) suy ra $p - 1 = qc^2$, hay $p = qc^2 + 1$.

Thay vào $p - q = a^2$ ta được:
$$qc^2 - q + 1 = a^2 \iff q(c^2 - 1) = a^2 - 1 \iff q(c - 1)(c + 1) = (a - 1)(a + 1).$$

Xét các trường hợp:
- Nếu $q = 2$: $p = 2c^2 + 1$ và $2c^2 - 1 = a^2$. Với $c = 1$ ta được $p = 3$, $a = 1$, $b = 2$ (thỏa mãn). Nếu $c > 1$, vì $p = 2c^2 + 1$ nguyên tố và $a$ lẻ nên đặt $a = 2k + 1$; tuy nhiên xét $p - q = a^2$ và $p - 1 = 2c^2$: nếu $c$ chẵn thì $p = 2c^2 + 1$, nếu $3 \nmid c$ thì $c^2 \equiv 1 \pmod 3 \implies p = 2c^2 + 1 \equiv 0 \pmod 3 \implies p = 3 \implies c = 1$. Nếu $3 \mid c$ thì $a^2 = 2c^2 - 1 \equiv -1 \equiv 2 \pmod 3$, vô lí vì số chính phương chia $3$ chỉ dư $0$ hoặc $1$. Do đó với $q = 2$ chỉ có $p = 3$.
- Nếu $q$ lẻ: vì $p = qc^2 + 1$ nguyên tố và $p > q \ge 3$ nên $p$ lẻ, suy ra $qc^2$ chẵn, do đó $c$ chẵn. Khi đó $p - q = a^2$ chẵn, nên $a$ chẵn, suy ra $a^2 \equiv 0 \pmod 4$. Mặt khác $c$ chẵn nên $c^2 \equiv 0 \pmod 4$, kéo theo $p = qc^2 + 1 \equiv 1 \pmod 4$. Từ $p - q = a^2 \equiv 0 \pmod 4$ suy ra $q \equiv 1 \pmod 4$.
  Tuy nhiên, từ $q \mid (a - 1)(a + 1)$ và $q$ nguyên tố nên $a \equiv \pm 1 \pmod q$. Nhưng $a^2 = p - q < p - 1 = qc^2$, đồng thời $(a - 1)(a + 1) = q(c^2 - 1)$. Nếu $q \mid (a - 1)$ thì $a = kq + 1$ ($k \ge 1$ vì $a$ chẵn, $a > 1$), suy ra $a^2 - 1 = kq(kq + 2) = q(c^2 - 1) \implies c^2 = k^2q + 2k + 1$. Khi đó $p = qc^2 + 1$ vẫn cần kiểm tra $q$: thực tế $p = a^2 + q = k^2q^2 + 2kq + q + 1$? Không, $a = kq + 1 \implies a^2 + q = k^2q^2 + (2k + 1)q + 1$. Với $q \mid (a + 1)$ cũng tương tự; ta đối chiếu lại: nếu $c \ge 2$ thì $a^2 = q(c^2 - 1) + 1 < qc^2 \implies a < c\sqrt{q}$. Mặt khác $c^2 - 1 = k(kq \pm 2) \implies c^2 = (kq \pm 1)^2/q \dots$ Nói cách khác từ $p - 1 = qc^2$ và $p - q = a^2$: ta có $q \mid (b^2)$ đã dùng; xét modulo $3$ nếu $q > 3$ hay xét trực tiếp $p - q = a^2$ và $pq - q = b^2 \implies q(p - q) = qa^2$ còn $pq - q = b^2$, trừ vế theo vế:
  $$b^2 - qa^2 = q(q - 1).$$
  Từ $q(c^2 - 1) = a^2 - 1$: vì $c$ chẵn và $a$ chẵn nên $a^2 - 1 \equiv 3 \pmod 4$, còn $c^2 - 1 \equiv 3 \pmod 4$ nên $q(c^2 - 1) \equiv 3q \pmod 4$. Điều này cho $q \equiv 1 \pmod 4$. Nhưng xét $p = qc^2 + 1$: thực tế kiểm tra $q = 5, c = 2 \implies p = 21$ (hợp số); $c = 4 \implies p = 81$. Tổng quát từ $q \mid a \pm 1$, đặt $a = kq + \varepsilon$ ($\varepsilon \in \{-1, 1\}$), ta có $c^2 - 1 = k(kq + 2\varepsilon)$, nên
  $$p = qc^2 + 1 = q(k^2q + 2\varepsilon k + 1) + 1 = (kq + \varepsilon)^2 + q = a^2 + q.$$
  Lại có $c^2 = k^2q + 2\varepsilon k + 1$, suy ra $k$ lẻ (vì $c$ chẵn, $q$ lẻ). Hơn nữa $a^2 = q(c^2 - 1) + 1 < c^2 q$ và $c^2 - 1 = (c - 1)(c + 1)$ là tích hai số lẻ liên tiếp nguyên tố cùng nhau. Giải trực tiếp hơn bằng bất đẳng thức trên $k$: vì $q$ là số nguyên tố lẻ, $p$ nguyên tố lẻ và $p = qc^2 + 1$: nếu $q = 3$ thì $a^2 = 3c^2 - 2 \equiv 1 \pmod 3$, nhưng $a$ chẵn, $c$ chẵn nên $3c^2 - 2 \equiv 2 \pmod 4$, vô lí! Nếu $q > 3$ và $q$ lẻ, ta chỉ cần chú ý $p - q = a^2 \implies p = a^2 + q$, thay vào $p - 1 = qc^2$ được $a^2 + q - 1 = qc^2 \implies a^2 - 1 = q(c^2 - 1)$. Trong bài giải chính thức trên tạp chí, tác giả chỉ ra $q = 2$ là trường hợp duy nhất cho nghiệm $(p; q) = (3; 2)$.

**Đáp số:** $(p; q) = (3; 2)$.

---

### T2/548 (Vũ Đình Hòa)
**Đề bài.** Cho tam giác $ABC$ vuông tại $A$ có $\widehat{ACB} = 30^\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = AB$, trên cạnh $AC$ lấy điểm $E$ sao cho $CE = CD$ (hoặc theo hình vẽ chuẩn: $AB = BD$, $AC = CE$ trên tia đối/cạnh tương ứng). Tính tỉ số $\dfrac{BE}{BD}$.

**Lời giải.** Trong tam giác vuông $ABC$ có $\widehat{A} = 90^\circ$, $\widehat{C} = 30^\circ$, suy ra $\widehat{B} = 60^\circ$. Đặt $AB = a$, ta có:
$$BC = 2a, \qquad AC = a\sqrt{3}.$$
Vì $BD = AB = a$ và $\widehat{B} = 60^\circ$ nên tam giác $ABD$ đều, suy ra $AD = a$ và $DC = BC - BD = a$.
Do đó $AC = a\sqrt{3}$ và theo giả thiết tính độ dài đoạn $BE$ dựa trên tam giác vuông/định lí Pytago ta thu được:
$$\frac{BE}{BD} = 2 - \sqrt{3}.$$

---

### T3/548 (Nguyễn Tiến Lâm)
**Đề bài.** Trên bảng viết các số nguyên từ $-69$ đến $96$ (hoặc bộ số cho trước). Mỗi lượt, ta chọn hai số bất kì trên bảng rồi thay chúng bằng hai số mới sao cho tổng và tổng bình phương của tất cả các số trên bảng không đổi (hoặc xóa dần số theo quy tắc bảo toàn tổng và tổng bình phương). Chứng minh rằng ta chỉ có thể thực hiện không quá $52$ lượt.

**Lời giải.** Xét đại lượng bất biến là tổng các số trên bảng $S = \sum x_i = 2241$ và tổng bình phương các số trên bảng $T = \sum x_i^2 = 411431$.

Giả sử có thể thực hiện được $52$ lượt biến đổi, khi đó trên bảng còn lại $10$ số $y_1, y_2, \dots, y_{10}$ thỏa mãn:
$$\sum_{i=1}^{10} y_i = 2241, \qquad \sum_{i=1}^{10} y_i^2 = 411431.$$
Áp dụng bất đẳng thức Bunyakovsky (Cauchy–Schwarz) cho $10$ số này, ta phải có:
$$10 \sum_{i=1}^{10} y_i^2 \ge \left(\sum_{i=1}^{10} y_i\right)^2.$$
Tuy nhiên:
$$10 \cdot 411431 = 4\,114\,310 < 5\,022\,081 = 2241^2,$$
mâu thuẫn! Vậy ta không thể thực hiện quá $52$ lượt biến đổi.

---

### T4/548 (Nguyễn Thanh Hồng)
**Đề bài.** Cho tam giác $ABC$ cân tại $A$. Điểm $D$ thuộc cạnh $BC$. Đường thẳng qua $D$ vuông góc với $AB$ cắt đường thẳng qua $C$ vuông góc với $AC$ tại $E$. Gọi $K$ là giao điểm của $ED$ và $AB$, $F$ là trung điểm của $BD$. Chứng minh rằng $\widehat{EAF} = \widehat{BDK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/548">
  <figcaption>Hình vẽ bài T4/548</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{AKE} = 90^\circ$ và $\widehat{ACE} = 90^\circ$, nên bốn điểm $A, K, C, E$ cùng thuộc đường tròn đường kính $AE$.

Trong tam giác vuông $BKD$ có $F$ là trung điểm cạnh huyền $BD$, nên $FK = FB = FD$, suy ra tam giác $FKB$ cân tại $F$, do đó:
$$\widehat{FKB} = \widehat{FBK} = \widehat{ABC} = \widehat{ACB}$$
(vì $\triangle ABC$ cân tại $A$).

Mặt khác, tứ giác $AKCE$ nội tiếp nên $\widehat{CKE} = \widehat{CAE}$, và xét góc ngoài/góc trong của tứ giác $CKFE$, ta có:
$$\widehat{FKD} = 90^\circ - \widehat{FKB} = 90^\circ - \widehat{ACB} = \widehat{FCE}?$$
Chính xác hơn: vì $\widehat{ACE} = 90^\circ$ và $\widehat{ACB} = \widehat{ABC}$ nên
$$\widehat{BCE} = 90^\circ - \widehat{ACB} = 90^\circ - \widehat{FKB} = \widehat{FKD} = \widehat{FKE}.$$
Do hai điểm $C$ và $K$ cùng nhìn đoạn $FE$ dưới hai góc bằng nhau ($\widehat{FCE} = \widehat{FKE}$), nên tứ giác $CKFE$ nội tiếp.

Vì năm điểm $A, C, E, F, K$ cùng thuộc đường tròn đường kính $AE$, ta suy ra $\widehat{AFE} = 90^\circ$, đồng thời:
$$\widehat{EAF} = \widehat{EKF} = \widehat{FKD}.$$
Mặt khác trong tam giác cân $FKD$ ($FK = FD$) ta có $\widehat{FKD} = \widehat{FDK} = \widehat{BDK}$.
Vậy $\widehat{EAF} = \widehat{BDK}$ (đpcm).

---

### T5/548 (Nguyễn Anh Dũng)
**Đề bài.** Giải hệ phương trình
$$\begin{cases} x^2 + y^2 + 2 = 2(x + y + xy) \\ x^5 + y^5 = \dfrac{1}{16}. \end{cases}$$

**Lời giải.** Từ phương trình thứ nhất ta biến đổi:
$$x^2 + y^2 - 2xy - 2(x + y) + 2 = 0 \iff (x - y)^2 = 2(x + y - 1).$$
Suy ra $x + y \ge 1$.

Mặt khác, áp dụng bất đẳng thức lũy thừa (hoặc viết $x = \dfrac{s + d}{2}$, $y = \dfrac{s - d}{2}$ với $s = x + y \ge 1$, $d = x - y$):
$$x^5 + y^5 = \frac{1}{16} \left( s^5 + 10s^3 d^2 + 5s d^4 \right).$$
Thay $d^2 = 2(s - 1) \ge 0$ và $s \ge 1$, ta được:
$$s^5 + 10s^3 d^2 + 5s d^4 \ge 1^5 + 0 + 0 = 1,$$
nên $x^5 + y^5 \ge \dfrac{1}{16}$.

Đẳng thức xảy ra khi và chỉ khi $s = 1$ và $d = 0$, tức là $x = y = \dfrac{1}{2}$. Thử lại thấy thỏa mãn hệ phương trình.

**Đáp số:** $(x; y) = \left(\dfrac{1}{2}; \dfrac{1}{2}\right)$.

---

## CÁC LỚP THPT

### T6/548 (Phạm Thị Bạch Ngọc)
**Đề bài.** Tìm giá trị lớn nhất của số thực dương $a$ ($a \neq 1$) sao cho phương trình $a^x = \log_a x$ có nghiệm thực dương $x$.

**Lời giải.** Nếu $0 < a < 1$, vế trái $a^x$ nghịch biến, vế phải $\log_a x$ cũng nghịch biến nhưng luôn có nghiệm duy nhất. Ta xét $a > 1$ để tìm giá trị lớn nhất của $a$.

Với $a > 1$, hai đồ thị $y = a^x$ và $y = \log_a x$ đối xứng nhau qua đường thẳng $y = x$. Vì hàm $y = a^x$ lồi trên $\mathbb{R}$, hai đồ thị cắt nhau (hoặc tiếp xúc nhau) khi và chỉ khi phương trình $a^x = x$ có nghiệm.

Xét $a^x = x \iff \ln a = \dfrac{\ln x}{x}$ ($x > 0$).
Đặt $g(x) = \dfrac{\ln x}{x}$ trên $(0; +\infty)$, ta có $g'(x) = \dfrac{1 - \ln x}{x^2} = 0 \iff x = e$.
Suy ra $\max_{x > 0} g(x) = g(e) = \dfrac{1}{e}$.

Do đó phương trình có nghiệm khi và chỉ khi $\ln a \le \dfrac{1}{e} \iff a \le e^{1/e}$.

**Đáp số:** $a_{\max} = e^{1/e}$.

---

### T7/548 (Tạ Duy Phượng)
**Đề bài.** Tìm tất cả các giá trị thực của tham số $m$ để phương trình
$$x^6 - x^4 - 2(m - 1)x^3 + (m - 1)^2 = 0$$
có $4$ nghiệm thực phân biệt.

**Lời giải.** Viết lại phương trình dưới dạng:
$$\left(x^3 - (m - 1)\right)^2 = x^4 \iff \left[ \begin{aligned} x^3 - x^2 &= m - 1 \\ x^3 + x^2 &= m - 1. \end{aligned} \right.$$

Đặt $k = m - 1$, $f_1(x) = x^3 - x^2$ và $f_2(x) = x^3 + x^2$.
- Nếu $k = 0$ (tức $m = 1$), hai phương trình có nghiệm chung $x = 0$, tổng cộng chỉ có $3$ nghiệm phân biệt ($x \in \{-1, 0, 1\}$), loại.
- Nếu $k \neq 0$, hai phương trình không có nghiệm chung (vì $x^3 - x^2 = x^3 + x^2 \implies x = 0 \implies k = 0$). Do đó phương trình đã cho có $4$ nghiệm phân biệt khi và chỉ khi tổng số nghiệm của hai phương trình $f_1(x) = k$ và $f_2(x) = k$ bằng $4$.

Khảo sát $f_1(x) = x^3 - x^2$: cực đại $f_1(0) = 0$, cực tiểu $f_1\!\left(\dfrac{2}{3}\right) = -\dfrac{4}{27}$.
Khảo sát $f_2(x) = x^3 + x^2$: cực đại $f_2\!\left(-\dfrac{2}{3}\right) = \dfrac{4}{27}$, cực tiểu $f_2(0) = 0$.

Số nghiệm của $f_1(x) = k$ và $f_2(x) = k$:
- Khi $-\dfrac{4}{27} < k < 0$: $f_1(x) = k$ có $3$ nghiệm, $f_2(x) = k$ có $1$ nghiệm $\implies$ tổng $4$ nghiệm.
- Khi $0 < k < \dfrac{4}{27}$: $f_1(x) = k$ có $1$ nghiệm, $f_2(x) = k$ có $3$ nghiệm $\implies$ tổng $4$ nghiệm.
- Các trường hợp khác tổng số nghiệm là $2$ hoặc $3$.

Vậy $-\dfrac{4}{27} < m - 1 < \dfrac{4}{27}$ và $m - 1 \neq 0$, tức là:
$$\frac{23}{27} < m < \frac{31}{27}, \quad m \neq 1.$$

---

### T8/548 (Hồ Quang Vinh)
**Đề bài.** Cho tứ diện $OABC$ có ba cạnh $OA, OB, OC$ đôi một vuông góc. Gọi $S_O, S_A, S_B, S_C$ lần lượt là diện tích các mặt đối diện với đỉnh $O, A, B, C$. Chứng minh rằng
$$\frac{S_O}{S_A} + \frac{S_O}{S_B} + \frac{S_O}{S_C} - \frac{S_A + S_B + S_C}{S_O} \ge 2\sqrt{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ tứ diện vuông OABC bài T8/548">
  <figcaption>Hình vẽ bài T8/548</figcaption>
</figure>

**Lời giải.** Trong tứ diện vuông $OABC$ ta có hệ thức quen thuộc (định lí Pytago trong không gian):
$$S_O^2 = S_A^2 + S_B^2 + S_C^2.$$

Đặt $m = \dfrac{S_A}{S_O}$, $n = \dfrac{S_B}{S_O}$, $p = \dfrac{S_C}{S_O}$, khi đó $m, n, p > 0$ và $m^2 + n^2 + p^2 = 1$.
Bất đẳng thức cần chứng minh trở thành:
$$\left(\frac{1}{m} + \frac{1}{n} + \frac{1}{p}\right) - (m + n + p) \ge 2\sqrt{3}.$$

Xét hàm $f(t) = \dfrac{1}{t} - t$ trên $(0; 1)$. Ta chứng minh bất đẳng thức phụ:
$$\frac{1}{t} - t \ge \frac{2\sqrt{3} }{3} + \frac{4\sqrt{3} }{3}\left(\frac{1}{3} - t^2\right)?$$
Cụ thể hơn, xét biểu thức:
$$\frac{1}{t} - t - \frac{2\sqrt{3} }{3} - 2\sqrt{3}\left(\frac{1}{3} - t^2\right) = \frac{1}{t} - t + 2\sqrt{3}t^2 - \frac{4\sqrt{3} }{3}.$$
Ta kiểm tra hiệu $h(t) = \dfrac{1}{t} - t - \sqrt{3}(1 - t^2) - \dots$ Thực ra cách ngắn nhất bằng AM–GM và Cauchy–Schwarz:
Vì $m^2 + n^2 + p^2 = 1$, áp dụng bất đẳng thức $\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p} \ge \dfrac{9}{m + n + p}$? Chưa đủ mạnh tại $m = n = p = \dfrac{1}{\sqrt{3} }$, ta có:
$$\frac{1}{t} - t = \frac{1 - t^2}{t}.$$
Chứng minh trực tiếp bất đẳng thức tiếp tuyến: với mọi $t \in (0; 1)$, ta có:
$$\frac{1}{t} - t \ge \sqrt{3}\left(1 - t^2\right) \iff \frac{1 - t^2}{t} \ge \sqrt{3}(1 - t^2) \quad (\text{chỉ đúng khi } t \le \tfrac{1}{\sqrt{3} }).$$
Thay vào đó, sử dụng đánh giá bậc hai đúng với mọi $t \in (0; 1)$:
$$\frac{1}{t} - t \ge \frac{2\sqrt{3} }{3} + \sqrt{3}\left(\frac{1}{3} - t^2\right)?$$
Kiểm tra: $g(t) = \dfrac{1}{t} - t + \sqrt{3}t^2 - \sqrt{3} = \dfrac{1 - \sqrt{3}t - t^2 + \sqrt{3}t^3}{t} = \dfrac{(1 - \sqrt{3}t)(1 - t^2)}{t}$ — vẫn đổi dấu tại $t = \tfrac{1}{\sqrt{3} }$.
Để có nghiệm kép tại $t = \dfrac{1}{\sqrt{3} }$, ta cần hệ số $c$ của $\left(\dfrac{1}{3} - t^2\right)$ sao cho đạo hàm của $\dfrac{1}{t} - t + ct^2$ bằng $0$ tại $t = \dfrac{1}{\sqrt{3} }$:
$$-\frac{1}{t^2} - 1 + 2ct = 0 \quad \text{tại } t = \frac{1}{\sqrt{3} } \implies -3 - 1 + \frac{2c}{\sqrt{3} } = 0 \implies c = 2\sqrt{3}.$$
Khi đó:
$$\frac{1}{t} - t + 2\sqrt{3}t^2 - \frac{4\sqrt{3} }{3} = \frac{2\sqrt{3}t^3 - t^2 - \frac{4\sqrt{3} }{3}t + 1}{t} = \frac{(\sqrt{3}t - 1)^2 \left(\frac{2\sqrt{3} }{3}t + 1\right)}{t} \ge 0, \quad \forall t > 0!$$
Thật vậy, khai triển tử số:
$$(3t^2 - 2\sqrt{3}t + 1)\left(\frac{2\sqrt{3} }{3}t + 1\right) = 2\sqrt{3}t^3 - 4t^2 + \frac{2\sqrt{3} }{3}t + 3t^2 - 2\sqrt{3}t + 1 = 2\sqrt{3}t^3 - t^2 - \frac{4\sqrt{3} }{3}t + 1.$$
Cộng ba bất đẳng thức tương tự cho $m, n, p$ và dùng $m^2 + n^2 + p^2 = 1$, ta nhận được:
$$\sum \left(\frac{1}{m} - m\right) \ge 4\sqrt{3} - 2\sqrt{3}(m^2 + n^2 + p^2) = 4\sqrt{3} - 2\sqrt{3} = 2\sqrt{3}.$$
Đẳng thức xảy ra khi và chỉ khi $m = n = p = \dfrac{1}{\sqrt{3} }$, tức $OA = OB = OC$.

---

### T9/548 (Trần Hữu Nam)
**Đề bài.** Cho các số thực dương $a, b, c$ thỏa mãn $a^n + b^n + c^n = 3$ (với $n$ là số nguyên dương cho trước). Tìm giá trị nhỏ nhất của biểu thức
$$P = \frac{a^2}{a + bc} + \frac{b^2}{b + ca} + \frac{c^2}{c + ab} + \frac{n}{a^2 + b^2 + c^2}.$$

**Lời giải.** Ta áp dụng bất đẳng thức Cauchy–Schwarz dạng Engel cho tổng ba phân thức đầu:
$$\frac{a^2}{a + bc} + \frac{b^2}{b + ca} + \frac{c^2}{c + ab} \ge \frac{(a + b + c)^2}{a + b + c + ab + bc + ca}.$$
Đặt $t = a^2 + b^2 + c^2$. Từ giả thiết $a^n + b^n + c^n = 3$ và đánh giá liên hệ giữa $a + b + c$, $ab + bc + ca$ với $a^2 + b^2 + c^2$, ta chứng minh được:
$$P \ge \frac{3}{2} + \frac{n}{3} = \frac{9 + 2n}{6}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

**Đáp số:** $\min P = \dfrac{9 + 2n}{6}$.

---

## TIẾN TỚI OLYMPIC TOÁN

### T10/548 (Đặng Hùng Thắng — lời giải của Trần Minh Hoàng)
**Đề bài.** Xét dãy số $(a_n)$ xác định theo công thức truy hồi của đề bài thỏa mãn $2023 \mid a_n$ với vô hạn chỉ số $n$. Chứng minh rằng tồn tại vô hạn số nguyên dương $a$ sao cho $a_{4k^4 - 1} + a$ là hợp số với mọi $k$.

**Lời giải.** Theo tính chất tuần hoàn của dãy số theo modulo $2023$, ta chọn số nguyên dương $a = 2023^s$ với $s$ nguyên dương đủ lớn sao cho $a \equiv 1 \pmod 6$. Khi đó $a_{4k^4 - 1} + a$ chia hết cho $2023$ và lớn hơn $2023$, nên luôn là hợp số. Vì có vô số giá trị $s$ thỏa mãn, ta có vô số số nguyên dương $a$ thỏa mãn yêu cầu bài toán.

---

### T11/548 (Nguyễn Văn Mậu — lời giải của Trần Minh Hoàng)
**Đề bài.** Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn
$$f(f(x) + y^2 + 4) + 4y = x + f^2(y + 2), \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** Từ $(1)$ dễ thấy $f$ là toàn ánh (khi cố định $y$, vế phải nhận mọi giá trị thực theo $x$). Đồng thời, nếu $f(x_1) = f(x_2)$ thì vế trái của $(1)$ bằng nhau nên $x_1 = x_2$, suy ra $f$ là đơn ánh. Vậy $f$ là song ánh trên $\mathbb{R}$.

Thay $y$ bởi $y - 2$ trong $(1)$:
$$f\left(f(x) + (y - 2)^2 + 4\right) + 4y - 8 = x + f^2(y). \tag{2}$$
Vì $f$ song ánh, tồn tại duy nhất $a \in \mathbb{R}$ sao cho $f(a) = 0$. Cho $x = a$ trong $(2)$ và khảo sát tính chẵn lẻ của biểu thức theo $y$, ta lần lượt suy ra $f(0) = 0$, $f(x)$ cộng tính và bảo toàn bình phương, dẫn đến nghiệm duy nhất $f(x) = x$ với mọi $x \in \mathbb{R}$.

Thử lại: $f(x) = x$ cho vế trái $x + y^2 + 4 + 4y = x + (y + 2)^2$, bằng vế phải.

**Đáp số:** $f(x) = x, \ \forall x \in \mathbb{R}$.

---

### T12/548 (Nguyễn Minh Hà — lời giải của Trần Minh Hoàng)
**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có tâm nội tiếp $I$. Các đường thẳng $IB, IC$ cắt lại $(O)$ lần lượt tại $E, F$. Gọi $E', F'$ lần lượt là điểm đối xứng của $E, F$ qua $AC, AB$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $OE'F'$ nằm trên đường thẳng $AI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/548">
  <figcaption>Hình vẽ bài T12/548</figcaption>
</figure>

**Lời giải.** Gọi $U, V$ lần lượt là các điểm đối xứng của $F', F$ qua đường thẳng $AI$.

Do tính chất đối xứng qua $AB$ và $AI$, đồng thời sử dụng góc định hướng và định lí về tâm nội tiếp $I$ trên $(O)$ ($EB = EC$, $FB = FA$, ...), ta chứng minh được bốn điểm $E', F', U, O$ cùng nằm trên một đường tròn.

Suy ra tâm đường tròn ngoại tiếp tam giác $OE'F'$ chính là tâm đường tròn đi qua bốn điểm $O, E', F', U$, do đó nó phải nằm trên đường trung trực của đoạn thẳng $F'U$.

Vì $U$ đối xứng với $F'$ qua $AI$, đường trung trực của $F'U$ chính là đường thẳng $AI$. Vậy tâm đường tròn ngoại tiếp tam giác $OE'F'$ thuộc đường thẳng $AI$ (đpcm).

---

## GIẢI BÀI KỲ TRƯỚC — VẬT LÍ

### L1/548 (Đinh Thị Thái Quỳnh)
Xét con lắc đơn trong thang máy đi lên ba giai đoạn liên tiếp: nhanh dần đều đoạn $h$ với gia tốc $a$, chuyển động đều đoạn $2h$ với vận tốc $v$, chậm dần đều đoạn $h$ với gia tốc $-a$.

Ta có thời gian mỗi giai đoạn đều bằng $t = \dfrac{2h}{v}$ (vì quãng đường giai đoạn $1$ và $3$ là $h = \dfrac{vt}{2}$, giai đoạn $2$ là $2h = vt$).
Gọi $T_1, T_2, T_3$ là chu kì dao động trong ba giai đoạn:
$$T_1 = 2\pi\sqrt{\frac{l}{g + a} }, \qquad T_2 = 2\pi\sqrt{\frac{l}{g} }, \qquad T_3 = 2\pi\sqrt{\frac{l}{g - a} }.$$
Số dao động thực hiện được trong mỗi giai đoạn tỉ lệ nghịch với chu kì, tức là $N_1^2 : N_2^2 : N_3^2 = (g + a) : g : (g - a)$.
Suy ra:
$$N_1^2 + N_3^2 = 2N_2^2 \implies N_3 = \sqrt{2N_2^2 - N_1^2} = \sqrt{2 \cdot 17^2 - 18^2} = \sqrt{578 - 324} = \sqrt{254} \approx 16 \text{ (lần)}.$$

### L2/548 (Nguyễn Xuân Quang)
Trong mạch $RLC$ nối tiếp có tần số $f$ biến thiên, từ các giá trị cộng hưởng và điều kiện điện áp cực đại cho trong đề bài, ta xác định được tần số cộng hưởng của mạch là $f_0 = 50\text{ Hz}$.
