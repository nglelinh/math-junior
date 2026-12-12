---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 282 & Về lời giải Bài T1/281)"
slug: "10-giai-bai-ky-truoc-282"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 286
month: "04"
year: 2001
magazine_pages: "14–21, 3"
pages: "14–21, 3"
lang: vi
permalink: /thtt/286/10-giai-bai-ky-truoc-282/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/282

*Tìm tất cả cặp số nguyên dương $x, y$ sao cho $\dfrac{x^3 + x}{xy - 1}$ là số nguyên dương.*

**Lời giải.** *(của Vương Anh Quyền, 8A, NK Trần Phú, Hải Phòng).*

Trước hết ta giải bài toán: *Tìm tất cả các nghiệm nguyên dương của phương trình $x + y + z = xyz$ $(1)$.*

*Giải:* Không hạn chế tính tổng quát ta giả sử $x \ge y \ge z$. Khi đó ta có $x + y + z \le 3x \implies 3x \ge xyz \implies 3 \ge yz \ge z^2 \implies z = 1$. Từ $3 \ge yz$ suy ra $3 \ge y$ hay $y \in \{1, 2, 3\}$.
- Nếu $y = 1$: từ $(1) \implies x + 2 = x$ (loại).
- Nếu $y = 2$: từ $(1) \implies x + 3 = 2x \implies x = 3$.
- Nếu $y = 3$: từ $(1) \implies x + 4 = 3x \implies x = 2 < y$ (loại).

Vậy phương trình $(1)$ có nghiệm $x = 3,\; y = 2,\; z = 1$ và các hoán vị của nó.

Trở lại bài toán của ta:
$$\frac{x^3 + x}{xy - 1} \in \mathbb{Z}^+ \implies x(x^2 + 1) \vdots (xy - 1) \implies (x^2 + 1) \vdots (xy - 1) \quad (\text{vì } (x, xy - 1) = 1)$$
$$\implies (x^2 + 1 + xy - 1) \vdots (xy - 1) \implies x(x + y) \vdots (xy - 1) \implies (x + y) \vdots (xy - 1)$$
hay $x + y = (xy - 1)z$ ($z \in \mathbb{Z}^+$) $\iff x + y + z = xyz$. $\qquad (2)$

Đây là dạng phương trình $(1)$ đã xét trên. Vậy ta có các cặp số $x, y$ nguyên dương sao cho $\dfrac{x^3 + x}{xy - 1}$ là số nguyên dương là $(x, y) = (3, 2),\; (3, 1),\; (2, 1),\; (2, 3),\; (1, 2),\; (1, 3)$. — *BÌNH PHƯƠNG*

## Bài T2/282

*Cho các số thực dương $x, y, z, t$ thỏa mãn $xyzt = 1$. Chứng minh rằng:*
$$\frac{1}{x^3(yz + zt + ty)} + \frac{1}{y^3(xz + zt + tx)} + \frac{1}{z^3(xt + ty + yx)} + \frac{1}{t^3(xy + yz + zx)} \ge \frac{4}{3}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $a = \dfrac{1}{x},\; b = \dfrac{1}{y},\; c = \dfrac{1}{z},\; d = \dfrac{1}{t}$ để đưa về chứng minh:
$$S = \frac{a^2}{b+c+d} + \frac{b^2}{c+d+a} + \frac{c^2}{d+a+b} + \frac{d^2}{a+b+c} \ge \frac{4}{3}$$
với $abcd = 1$ và $a, b, c, d$ là các số dương.

Áp dụng bất đẳng thức Bunhiacôpxki ta có:
$$S\left[(b+c+d) + (c+d+a) + (d+a+b) + (a+b+c)\right] \ge (a+b+c+d)^2 \implies S \ge \frac{(a+b+c+d)^2}{3(a+b+c+d)} = \frac{1}{3}(a+b+c+d). \qquad (1)$$
Áp dụng bất đẳng thức Côsi ta có:
$$\frac{1}{4}(a+b+c+d) \ge \sqrt[4]{abcd} = 1 \implies \frac{1}{3}(a+b+c+d) \ge \frac{4}{3}. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $S \ge \dfrac{4}{3}$ (đpcm). Đẳng thức xảy ra $\iff a = b = c = d = 1 \iff x = y = z = t = 1$.

*Nhận xét:* Tổng quát với $n$ số dương $a_1, \dots, a_n$ có $\prod_{i=1}^n a_i = 1$ và $S = \sum_{i=1}^n a_i$ thì $\sum_{i=1}^n \dfrac{a_i^2}{S - a_i} \ge \dfrac{n}{n-1}$. — *LTN*

## Bài T3/282

*Tìm tất cả các đa thức $P(x)$ với hệ số nguyên và thỏa mãn hai điều kiện sau:*
a) $P(x) > x$ *với mọi số tự nhiên $x$;*
b) *Với mỗi số nguyên dương $d$ tùy ý thì trong dãy số $(b_k)$ ($k = 1, 2, \dots$) xác định bởi $b_1 = 1$, $b_{k+1} = P(b_k)$ với mọi $k = 1, 2, \dots$, bao giờ cũng tìm được số hạng chia hết cho $d$.*

**Lời giải.** Xét dãy $(b_k)$ nói trên. Ta có $b_{k+1} > b_k \implies b_{k+1} \ge b_k + 1$.
- Nếu $b_{k+1} = b_k + 1$ ($\forall k$) thì $P(b_k) = b_k + 1 \implies P(x) - x - 1 = 0$ tại vô số giá trị $b_k$, thành thử $P(x) = x + 1$ với mọi $x$. Đa thức $P(x) = x + 1$ thỏa mãn điều kiện đầu bài.
- Giả sử tồn tại $n$ để $b_{n+1} > b_n + 1$. Gọi $m$ là số nguyên dương nhỏ nhất để $b_{m+1} > b_m + 1$. Khi đó $b_1 = 1,\; b_2 = 2, \dots, b_m = m,\; b_{m+1} > m + 1$.

  Gọi $d = b_{m+1} - 1 > m$. Ta có $b_{m+1} \equiv 1 \pmod{d} \implies b_{m+2} = P(b_{m+1}) \equiv P(1) = P(b_1) = b_2 = 2 \pmod{d}$. Tương tự $b_{m+3} \equiv b_3 = 3 \pmod{d}, \dots, b_{2m} \equiv m \pmod{d}$. Ta có dãy $(b_k) \pmod{d}$ tuần hoàn với chu kì $(1, 2, \dots, m)$. Vậy không có số hạng nào của dãy chia hết cho $d$.

Thành thử $P(x) = x + 1$ là đa thức duy nhất thỏa mãn điều kiện đầu bài.

*Nhận xét:* Hai bạn *Ngô Ngọc Khiêm* (Quảng Ngãi) và *Nguyễn Thành Tùng* (Hà Nội) có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

## Bài T4/282

*Cho tam giác $ABC$ vuông ở $A$ và $\angle ABC = 60^\circ$. Trên các cạnh $AB$ và $AC$ lần lượt lấy các điểm $M$ và $N$ sao cho $\angle MCB = \angle NBA = 20^\circ$. Gọi số đo bằng độ của các góc $AMN, ANM, CMN$ tương ứng là $\alpha, \beta, \gamma$. Chứng minh rằng $\alpha^2 = \beta^2 + \gamma^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-14-t4-282.svg' | relative_url }}" alt="Hình vẽ Bài T4/282">
  <figcaption>Hình vẽ lời giải Bài T4/282</figcaption>
</figure>

**Lời giải.** Gọi $P$ là giao điểm của $BN$ và $CM$, $I$ là giao điểm của 3 đường phân giác trong của $\triangle BPC$. Ta có:
$$\angle BPC = 180^\circ - (\angle PBC + \angle PCB) = 120^\circ.$$
Suy ra $\angle MPB = \angle IPB = 60^\circ \implies \angle PBC = 40^\circ$. Mặt khác từ giả thiết và cách dựng điểm $I$ suy ra $\angle MBP = \angle IBP = \angle IBC = 20^\circ$. Do đó $\triangle MPB = \triangle IPB$ (gcg). Từ đó $PM = PI$. Tương tự ta có $PN = PI$. Suy ra tam giác $PMN$ cân tại $P$. Vì vậy $\gamma = \dfrac{1}{2}\angle MPB = 30^\circ$.

Mặt khác $\alpha + \beta = \angle MBC + \angle BCM = 80^\circ$ (thực tế $\alpha + \beta = 90^\circ$ trong tam giác vuông $AMN$; ở đây từ $\triangle PMN$ cân có $\angle PMN = \angle PNM = 30^\circ \implies \alpha = 180^\circ - 100^\circ - 30^\circ = 50^\circ$, $\beta = 90^\circ - \alpha = 40^\circ$). Vậy $\alpha = 50^\circ,\; \beta = 40^\circ,\; \gamma = 30^\circ$, do đó $\alpha^2 = \beta^2 + \gamma^2$. — *VŨ KIM THỦY*

## Bài T5/282

*Tam giác $ABC$ có chu vi $2p$ và bán kính đường tròn ngoại tiếp bằng $R$. Gọi $D, E, F$ lần lượt là tâm các đường tròn bàng tiếp tam giác tương ứng với các góc đỉnh $A, B, C$. Chứng minh rằng diện tích tam giác $DEF$ bằng $2pR$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-15-t5-282.svg' | relative_url }}" alt="Hình vẽ Bài T5/282">
  <figcaption>Hình vẽ lời giải Bài T5/282</figcaption>
</figure>

**Lời giải.** Vì $EF, FD, DE$ là các đường phân giác ngoài của góc $A, B, C$ tương ứng nên $DA, EB, FC$ là các đường cao của tam giác $DEF$ và chúng đều đi qua tâm $I$ của đường tròn nội tiếp $\triangle ABC$. Điểm $I$ nằm trong $\triangle ABC$ nên $\triangle DEF$ có ba góc nhọn. Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$.

**Cách 1.** Gọi $Q$ là tâm đường tròn ngoại tiếp $\triangle DEF$. Ta có $\angle QDE = 90^\circ - \dfrac{1}{2}\angle DQE = 90^\circ - \angle DFE = \angle FDA = \angle FEB = \angle FCB$ (tứ giác $FBCE$ nội tiếp). Suy ra $\angle QDE + \angle BCD = 90^\circ$ nên $DQ \perp BC$. Tương tự $EQ \perp AC$, $FQ \perp AB$. Từ đó:
$$S(DEF) = S(BDCQ) + S(CEAQ) + S(AFBQ) = \frac{1}{2}(DQ\cdot BC + EQ\cdot CA + FQ\cdot AB) = DQ\cdot p. \qquad (1)$$
Lấy $A_1, B_1, C_1$ đối xứng với điểm $I$ lần lượt qua $EF, FD, DE$ thì $\angle A_1EF = \angle FEB = \angle FDA_1$ nên $A_1$ nằm trên đường tròn tâm $Q$ ngoại tiếp $\triangle DEF$. Tương tự $B_1, C_1$ cũng thuộc đường tròn tâm $Q$. Dễ thấy hai tam giác $ABC$ và $A_1B_1C_1$ đồng dạng theo tỉ số $1/2$ nên $DQ = 2R$. $\qquad (2)$
Từ $(1)$ và $(2)$ có $S = 2pR$.

**Cách 2.** Gọi $M, N, P$ lần lượt là giao điểm của $ID, IE, IF$ với đường tròn ngoại tiếp $\triangle ABC$ thì $M, N, P$ là trung điểm các cung $BC, CA, AB$ tương ứng. Ta có $\angle BIM = \angle BAM + \angle ABI = \angle CBM + \angle IBC = \angle IBM$. Từ đó và từ $\angle IBD = 90^\circ$ suy ra $IM = ID$. $(*)$

Vậy $S(BID) = 2S(BIM)$. Lập luận tương tự với các tam giác $DIC, CIE, EIA, AIF, FIB$ ta được:
$$S(DEF) = S(BICD) + S(CIAE) + S(AIBF) = 2S(BMCNAP) = 2\left(S(BMCO) + S(CNAO) + S(APBO)\right) = R(BC + CA + AB) = 2pR.$$

**Cách 3.** Chứng minh như ở phần đầu cách 2 được $IM = ID$. Lấy điểm $Q$ đối xứng với $I$ qua điểm $O$ thì $OM$ là đường trung bình của $\triangle IQD$ nên $QD = 2OM = 2R$. Lập luận tương tự có $QE = QF = 2R$. Từ đó $S(DEF) = S(BQCD) + S(CQAE) + S(AQBF) = \dfrac{1}{2}(BC\cdot 2R + AC\cdot 2R + AB\cdot 2R) = 2pR$. — *VIỆT HẢI*

## Bài T6/282

*Hai dãy số $(a_n)$ và $(b_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $a_1 = 3,\; b_1 = 2$, $a_{n+1} = a_n^2 + 2b_n^2$ và $b_{n+1} = 2a_nb_n$ với mọi $n = 1, 2, 3, \dots$ Tìm $\displaystyle\lim_{n\to\infty} \sqrt[2^n]{b_n}$ và $\displaystyle\lim_{n\to\infty} \sqrt[2^n]{a_1a_2\dots a_n}$.*

**Lời giải.** Với mọi $n = 1, 2, \dots$ ta có:
$$a_{n+1} + b_{n+1}\sqrt{2} = a_n^2 + 2b_n^2 + 2\sqrt{2}\,a_nb_n = (a_n + b_n\sqrt{2})^2.$$
Do đó $a_n + b_n\sqrt{2} = (a_1 + b_1\sqrt{2})^{2^{n-1}} = (3 + 2\sqrt{2})^{2^{n-1}} = (\sqrt{2} + 1)^{2^n}$. Tương tự $a_n - b_n\sqrt{2} = (\sqrt{2} - 1)^{2^n}$. Từ đó:
$$a_n = \frac{1}{2}\left((\sqrt{2}+1)^{2^n} + (\sqrt{2}-1)^{2^n}\right), \qquad b_n = \frac{1}{2\sqrt{2}}\left((\sqrt{2}+1)^{2^n} - (\sqrt{2}-1)^{2^n}\right).$$
Chú ý $\sqrt[2^n]{\dfrac{(\sqrt{2}+1)^{2^n}}{4\sqrt{2}}} < \sqrt[2^n]{b_n} < \sqrt[2^n]{a_n} < \sqrt{2} + 1$ và $\displaystyle\lim_{n\to\infty} \sqrt[2^n]{\dfrac{(\sqrt{2}+1)^{2^n}}{4\sqrt{2}}} = \sqrt{2} + 1$, nên theo định lí kẹp ta có:
$$\lim_{n\to\infty} \sqrt[2^n]{a_n} = \lim_{n\to\infty} \sqrt[2^n]{b_n} = \sqrt{2} + 1.$$
Mặt khác $b_{n+1} = 2a_nb_n$ hay $a_n = \dfrac{b_{n+1}}{2b_n}$ ($\forall n \ge 1$). Suy ra:
$$a_1a_2\dots a_n = \frac{b_2}{2b_1}\cdot\frac{b_3}{2b_2}\cdots\frac{b_{n+1}}{2b_n} = \frac{b_{n+1}}{2^{n+1}} \quad \left(\text{vì } b_1 = 2;\; \text{nên } \sqrt[2^n]{a_1a_2\dots a_n} \to (\sqrt{2}+1)^2 = 3 + 2\sqrt{2}\right).$$
Do đó $\displaystyle\lim_{n\to\infty} \sqrt[2^n]{a_1a_2\dots a_n} = \lim_{n\to\infty} \sqrt[2^n]{b_{n+1}} = (\sqrt{2} + 1)^2 = 3 + 2\sqrt{2}$. — *NGUYỄN MINH ĐỨC*

## Bài T7/282

*Cho các số nguyên dương $k, n$ và các số thực dương $a_1, a_2, \dots, a_k$ thỏa mãn $a_1 + a_2 + \dots + a_k \ge k$. Tìm giá trị lớn nhất của biểu thức:*
$$\frac{a_1^n + a_2^n + \dots + a_k^n}{a_1^{n+1} + a_2^{n+1} + \dots + a_k^{n+1}}.$$

**Lời giải.** *(của bạn Nguyễn Minh Hải, 10A1, THPT chuyên Trần Hưng Đạo, Bình Thuận và bạn Đặng Quốc Trang, 11 Lý, THPT NK Hà Tĩnh).*

Cho mọi số thực dương $a$ ta có $(a^n - 1)(a - 1) \ge 0$ và do đó $a^{n+1} - a^n \ge a - 1$ với đẳng thức xảy ra khi và chỉ khi $a = 1$. Sử dụng bất đẳng thức này cho các số thực $a_i$ đã cho và cộng tất cả các bất đẳng thức thu được theo từng vế ta có:
$$(a_1^{n+1} + a_2^{n+1} + \dots + a_k^{n+1}) - (a_1^n + a_2^n + \dots + a_k^n) \ge a_1 + a_2 + \dots + a_k - k.$$
Do giả thiết ban đầu của bài toán đã cho là $a_1 + a_2 + \dots + a_k - k \ge 0$ suy ra:
$$\frac{a_1^n + a_2^n + \dots + a_k^n}{a_1^{n+1} + a_2^{n+1} + \dots + a_k^{n+1}} \le 1.$$
Đẳng thức đạt được khi và chỉ khi $a_1 = a_2 = \dots = a_k = 1$. Vậy giá trị lớn nhất của biểu thức là $1$. — *VŨ ĐÌNH HÒA*

## Bài T8/282

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:*
a) $f(x) \ge e^x$ *với mọi $x \in \mathbb{R}$;*
b) $f(x + y) \ge f(x)\cdot f(y)$ *với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** *(của đa số các bạn).*

Ta có $f(x) \ge e^x > 0$. Với $x = 0,\; y = 0$ thì $\begin{cases} f(0) \ge 1 \\ f(0) \ge f(0)f(0) \end{cases} \implies \begin{cases} f(0) \ge 1 \\ f(0) \le 1 \end{cases} \implies f(0) = 1$.

Đặt $y = -x$. Khi đó với mọi $x \in \mathbb{R}$:
$$f(0) \ge f(x)f(-x) \implies 1 \ge f(x)f(-x) \implies 1 \ge f(x)\cdot e^{-x} \implies f(x) \le e^x.$$
Kết hợp với giả thiết $f(x) \ge e^x$ ($\forall x$) suy ra $f(x) = e^x$ ($\forall x$). Thử lại thấy thỏa mãn. — *NGUYỄN VĂN MẬU*

## Bài T9/282

*Cho tam giác $ABC$. Các đường trung tuyến xuất phát từ các đỉnh $A, B, C$ của tam giác cắt đường tròn ngoại tiếp $\triangle ABC$ lần nữa tại $A', B', C'$. Chứng minh rằng:*
$$AB + BC + CA \le A'B' + B'C' + C'A'.$$

**Lời giải.** *(Dựa theo lời giải của bạn Lưu Tiến Đức, 12A1, PTCT, ĐHSP Hà Nội).*

Trước hết ta phát biểu và chứng minh hai bổ đề sau:

- **Bổ đề 1.** Cho bốn số $x, y, z, t$ thỏa mãn $\begin{cases} \pi > x \ge y,\; z \ge t > 0 \\ x + t = y + z. \end{cases}$ $(*)$ Khi đó $\sin y + \sin z \ge \sin x + \sin t$.
  *Chứng minh:* Theo giả thiết $0 \le \left|\dfrac{y-z}{2}\right| \le \dfrac{x-t}{2} < \dfrac{\pi}{2} \implies \cos\dfrac{y-z}{2} \ge \cos\dfrac{x-t}{2}$. Vậy $\sin y + \sin z = 2\sin\dfrac{y+z}{2}\cos\dfrac{y-z}{2} \ge 2\sin\dfrac{x+t}{2}\cos\dfrac{x-t}{2} = \sin x + \sin t$.

- **Bổ đề 2.** Cho hai tam giác $A_1B_1C_1$ và $A_2B_2C_2$ thỏa mãn:
  $$\begin{cases} \max\{A_1, B_1, C_1\} \ge \max\{A_2, B_2, C_2\} \\ \min\{A_1, B_1, C_1\} \le \min\{A_2, B_2, C_2\}. \end{cases}$$
  Khi đó $\sin A_1 + \sin B_1 + \sin C_1 \le \sin A_2 + \sin B_2 + \sin C_2$.
  *Chứng minh:* Giả sử $A_1 \ge B_1 \ge C_1;\; A_2 \ge B_2 \ge C_2$. Xét hai trường hợp $A_2 \ge B_1$ và $A_2 < B_1$, áp dụng hai lần Bổ đề 1 đều thu được $\sin A_1 + \sin B_1 + \sin C_1 \le \sin A_2 + \sin B_2 + \sin C_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-16-t9-282.svg' | relative_url }}" alt="Hình vẽ Bài T9/282">
  <figcaption>Hình vẽ lời giải Bài T9/282</figcaption>
</figure>

*Trở lại bài toán:* Không mất tính tổng quát giả sử $A \ge B \ge C \implies BC \ge CA \ge AB$. Gọi $G$ là trọng tâm tam giác $ABC$, ta có $GA \le GB \le GC$. Từ các góc nội tiếp ta có:
- $A' = A'_1 + A'_2 = B_1 + C_2 \le A_2 + A_1 = A$,
- $B' = B'_1 + B'_2 = C_1 + A_2 \le C_2 + A_2 \le A_1 + A_2 = A$,
- $C' = C'_1 + C'_2 = A_1 + B_2 \le A_1 + B_1 \le A_1 + A_2 = A$.
Vậy $\max\{A, B, C\} \ge \max\{A', B', C'\}$. $\qquad (1)$

Tương tự $A', B', C' \ge C$, nên $\min\{A, B, C\} \le \min\{A', B', C'\}$. $\qquad (2)$

Từ $(1), (2)$ theo Bổ đề 2 ta có $\sin A + \sin B + \sin C \le \sin A' + \sin B' + \sin C'$. Theo định lí hàm số sin suy ra $BC + CA + AB \le B'C' + C'A' + A'B'$. Đẳng thức xảy ra $\iff \triangle ABC$ đều. — *NGUYỄN MINH HÀ*

## Bài T10/282

*Tìm điều kiện cần và đủ đối với tứ diện $ABCD$ sao cho tổng khoảng cách từ một điểm $M$ bất kì nằm trong tứ diện đến các mặt của nó là không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-17-t10-282.svg' | relative_url }}" alt="Hình vẽ Bài T10/282">
  <figcaption>Hình vẽ lời giải Bài T10/282</figcaption>
</figure>

**Lời giải 1.** *(Dựa theo Tạ Việt Tôn, 12T, THPT chuyên Vĩnh Phúc).*

Đổi tên $A, B, C, D$ thành $A_1, A_2, A_3, A_4$. Gọi $h_i = A_iA'_i,\; m_i = MM'_i,\; p_i = PP'_i$ là khoảng cách từ $A_i, M, P$ đến mặt đối diện đỉnh $A_i$ và đặt $m = \sum_{i=1}^4 m_i$, $p = \sum_{i=1}^4 p_i$. Nếu $P$ là trung điểm $A_jM$ thì $2p_j = m_j + h_j$, $2p_i = m_i$ ($i \ne j$), do đó $2p = m + h_j$. Mặt khác theo giả thiết $p = m$, suy ra $m = h_j$ ($j = 1, 2, 3, 4$). Do đó $S_1 = S_2 = S_3 = S_4$, suy ra tứ diện là *gần đều* (các cạnh đối diện bằng nhau).

**Lời giải 2.** *(Nguyễn Vũ Nam Phương, 11A1, THPT Phan Bội Châu, Nghệ An).*

Kí hiệu $\overrightarrow{n_1}, \overrightarrow{n_2}, \overrightarrow{n_3}, \overrightarrow{n_4}$ là pháp vectơ đơn vị ngoài của các mặt $BCD, CDA, DAB, ABC$. Với hai điểm $M, N$ bất kì trong tứ diện ta có:
$$\overrightarrow{MN}\cdot\left(\sum_{i=1}^4 \overrightarrow{n_i}\right) = 0 \quad (\forall M, N) \iff \sum_{i=1}^4 \overrightarrow{n_i} = \overrightarrow{0}. \qquad (1)$$
Mặt khác theo định lí "con nhím" có $\sum_{i=1}^4 S_i\overrightarrow{n_i} = \overrightarrow{0}$. $(2)$ Đối chiếu $(1)$ và $(2)$ suy ra $S_1 = S_2 = S_3 = S_4$, nghĩa là $ABCD$ là tứ diện gần đều.

**Lời giải 3.** *(Nguyễn Dư Thái, 12CT, ĐHKH Huế).*

Gọi $G, I$ là trọng tâm và tâm mặt cầu nội tiếp tứ diện; $d(G) = \dfrac{1}{4}(h_a + h_b + h_c + h_d)$, $d(I) = 4r$. Ta có $\dfrac{1}{r} = \dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} + \dfrac{1}{h_d}$ và theo Côsi $h_a + h_b + h_c + h_d \ge 16r$. Do $d(G) = d(I)$ nên $h_a + h_b + h_c + h_d = 16r \iff h_a = h_b = h_c = h_d \iff S_1 = S_2 = S_3 = S_4$. — *NGUYỄN ĐĂNG PHÁT*

## Bài L1/282

*Một mol khí lí tưởng đơn nguyên tử thực hiện một quá trình biến đổi $1 - 2$ được biểu diễn trên đồ thị $P - V$ như hình vẽ (đường biểu diễn $1 - 2$ là một nửa vòng tròn). Tính nhiệt lượng mà mol khí nhận vào trong quá trình trên theo $P_1, P_0, V_1, V_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-18-l1-282-do-thi-pv.svg' | relative_url }}" alt="Đồ thị P-V của Bài L1/282">
  <figcaption>Đồ thị $P-V$ của Bài L1/282</figcaption>
</figure>

**Hướng dẫn giải.** Áp dụng nguyên lí I nhiệt động lực học $Q = \Delta U + A$. Ta có:
$$\Delta U = U_2 - U_1 = \frac{3R}{2}(T_2 - T_1) = \frac{3}{2}P_1(V_2 - V_1).$$
Theo đồ thị, công mà $1\,\text{mol}$ khí thực hiện trong quá trình đó (đảm bảo đúng thứ nguyên) là:
$$A = P_1(V_2 - V_1) - \frac{\pi}{2}(P_1 - P_0)\left(\frac{V_2 - V_1}{2}\right).$$
Do đó:
$$Q = \frac{V_2 - V_1}{4}\left[(10 - \pi)P_1 + \pi P_0\right].$$
— *MAI ANH*

## Bài L2/282

*Một mạch điện có sơ đồ như hình bên. Nguồn điện không đổi có suất điện động $E = 10\,\text{V}$; cuộn cảm có độ tự cảm $L = 5\,\text{H}$ và điện trở $R_1 = 15\,\Omega$. Các đại lượng sau được coi như nhỏ không đáng kể so với $R_1$: điện trở $R_C$ của cầu chì, điện trở trong của nguồn điện, điện trở thuần của cuộn cảm, điện trở của khóa $K$ và của các dây dẫn nối. Tại thời điểm $t = 0$ người ta đóng khóa $K$. Hỏi sau bao lâu cầu chì $C$ sẽ bị đứt, biết rằng cầu chì chỉ chịu được một dòng điện lớn nhất là $I = 3\,\text{A}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-19-l2-282-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/282">
  <figcaption>Sơ đồ mạch điện Bài L2/282</figcaption>
</figure>

**Hướng dẫn giải.** Có thể xem như $R_C \approx 0$, điện trở mạch ngoài $R = \dfrac{R_CR_1}{R_C + R_1} \approx 0$ và dòng điện chạy qua $R_C$ khi đóng mạch có cường độ bằng dòng điện mạch chính $I$. Khi đóng $K$ ta có:
$$U_{MN} = E - L\frac{\Delta I}{\Delta t} = R_{MN}\cdot I \approx 0 \implies \frac{\Delta I}{\Delta t} = \frac{E}{L} \implies I = \frac{E}{L}t \quad (\text{lúc } t = 0,\; I = 0).$$
Cầu chì bị đứt khi $I = 3\,\text{A}$. Suy ra thời gian từ lúc đóng $K$ đến khi đứt cầu chì:
$$t = \frac{IL}{E} = 1{,}5\,\text{s}.$$
— *MAI ANH*

## Về lời giải Bài T1/281 *(Hiệu đính)*

*Lời Tòa soạn:* Trong THTT số 285 (3/2001) đã đăng 2 lời giải bài T1/281 của hai bạn, nhưng các lời giải này có chỗ suy luận chưa chặt chẽ (đề nghị các bạn tự kiểm tra). Thành thật xin lỗi bạn đọc. Xin đăng lời giải chính xác của tác giả bài toán:

**Bài T1/281.** *Tìm tất cả các nghiệm nguyên của phương trình $54x^3 + 1 = y^3$. $(1)$*

**Lời giải.**
$$(1) \iff 4\cdot 54x^3(54x^3 + 1) = 4\cdot 54x^3y^3 \iff (4\cdot 27x^3 + 1)^2 - 1 = (6xy)^3.$$
Đặt $6u = 4\cdot 27x^3$ và $v = 6xy$ thì phương trình trên trở thành:
$$(6u + 1)^2 - 1 = v^3. \qquad (2)$$
- Nếu $u = 0$ thì $v = 0$ thỏa mãn $(2)$ và $x = 0,\; y = 1$ là nghiệm của $(1)$.
- Nếu $u \ne 0$ thì $|6u + 1| \ge 5$, ta chỉ cần tìm nghiệm nguyên dương của phương trình $(2)$ với $v \ge 3$.

Giả sử $(2)$ có nghiệm nguyên dương $(u, v)$. Ta có:
$$(2) \iff (6u + 1)^2 = (v + 1)(v^2 - v + 1). \qquad (3)$$
Gọi $d$ là ước chung lớn nhất của $v + 1$ và $v^2 - v + 1 = v(v + 1) - 2(v + 1) + 3$ thì $d$ phải là ước của $3$, nhưng vế trái của $(3)$ không chia hết cho $3$ nên chỉ có thể $d = 1$. Từ $(3)$ tích hai số nguyên tố cùng nhau là số chính phương nên ta có:
$$v + 1 = m^2 \quad \text{và} \quad v^2 - v + 1 = n^2 \quad \text{với } m \ge 2.$$
Lúc đó:
$$n^2 = m^4 - 3m^2 + 3 \qquad (4)$$
hay $n^2 = (m^2 - 2)^2 + (m^2 - 1) = (m^2 - 1)^2 - (m^2 - 2)$. Suy ra với $m \ge 2$ thì $(m^2 - 2)^2 < n^2 < (m^2 - 1)^2 \implies (4)$ vô nghiệm.

Vậy phương trình $(3)$, $(2)$ không có nghiệm nguyên dương nên phương trình $(1)$ chỉ có $1$ nghiệm nguyên là $x = 0,\; y = 1$. — *THTT*
