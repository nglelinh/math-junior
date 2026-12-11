---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 360)"
slug: "09-giai-bai-ky-truoc-360"
section: "Giải bài kì trước"
author: "Hoàng Trọng Hảo, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Nguyễn Anh Dũng, Việt Hải, Hồ Quang Vinh, Nguyễn Văn Mậu, Nguyễn Minh Đức, Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Đăng Phất, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 364
month: "10"
year: 2007
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/364/09-giai-bai-ky-truoc-360/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/360

*Cho dãy số $a_1 = 3, a_2 = 4, a_3 = 6, \ldots, a_{n+1} = a_n + n, \ldots$ a) Số 2006 có thuộc dãy không? b) Số thứ 2007 là số nào? c) Tính tổng 100 số hạng đầu tiên.*

**Lời giải.** *(Theo Nguyễn Bảo Nhi, 6/5, THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa.)*

Bằng quy nạp chứng minh được $a_n = 3 + \dfrac{n(n - 1)}{2}$ với mọi $n \ge 1$.
a) Vì $2006 = 3 + \dfrac{4006}{2}$ mà $63 \cdot 62 < 4006 < 64 \cdot 63$ nên $2006$ không thuộc dãy.
b) $a_{2007} = 3 + \dfrac{2007 \cdot 2006}{2} = 2013024$.
c) $S = 300 + \dfrac{1}{2}(100 \cdot 99 + 99 \cdot 98 + \cdots + 2 \cdot 1) = 300 + \dfrac{1}{6} \cdot 101 \cdot 100 \cdot 99 = 166950$. $\square$ *(Hoàng Trọng Hảo)*

## Bài T2/360

*Cho tam giác $ABC$ vuông tại $A$ có $\widehat{ACB} = 54^\circ$. Trên tia đối của tia $CA$ lấy điểm $E$ sao cho $\widehat{ABE} = 54^\circ$. Chứng minh $BC < AE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t2-360.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/360">
</figure>

**Lời giải.** Ta có $\widehat{ABC} = \widehat{AEB} = 36^\circ$. Kẻ tia phân giác $BD$ của $\widehat{ABC}$ ($D \in AC$) và kẻ $DH \perp BC$ ($H \in BC$). Khi đó $\widehat{ABD} = \widehat{DBC} = \widehat{CBE} = 18^\circ$, suy ra $\widehat{DBE} = \widehat{DEB} = 36^\circ \Rightarrow BD = DE$, mà $BD > BH \Rightarrow DE > BH$ (1).

Trong $\triangle DHC$ vuông tại $H$ có $\widehat{CDH} = 36^\circ < 54^\circ = \widehat{DCH} \Rightarrow DH > HC$; lại vì $DH = DA$ nên $DA > HC$ (2). Cộng (1) và (2) được $DE + DA > BH + HC \Leftrightarrow AE > BC$. $\square$ *(Nguyễn Xuân Bình)*

## Bài T3/360

*Cho tổng gồm 2006 số hạng $S = \sqrt{\dfrac{2 + 1}{2}} + \sqrt[3]{\dfrac{3 + 1}{3}} + \sqrt[4]{\dfrac{4 + 1}{4}} + \cdots + \sqrt[2007]{\dfrac{2007 + 1}{2007}}$. Hãy tính $[S]$.*

**Lời giải.** Mỗi số hạng đều lớn hơn $1$ nên $S > 2006$ (1). Bằng quy nạp chứng minh BĐT Bernoulli $(1 + x)^k > 1 + kx$ với $x > 0, k \ge 2$, suy ra $\sqrt[k]{1 + kx} < 1 + x$. Thay $x = \dfrac{1}{k^2}$ ta được $\sqrt[k]{\dfrac{k + 1}{k}} < 1 + \dfrac{1}{k^2}$. Do đó:

$$S < 2006 + \sum_{k=2}^{2007} \frac{1}{k^2} < 2006 + \sum_{k=2}^{2007}\frac{1}{(k - 1)k} = 2006 + \left(1 - \frac{1}{2007}\right) = 2007 - \frac{1}{2007} < 2007 \qquad (4)$$

Từ (1) và (4) suy ra $2006 < S < 2007 \Rightarrow [S] = 2006$. $\square$ *(Trần Hữu Nam — Tổng quát: $[S_n] = n - 1$.)*

## Bài T4/360

*Giải hệ phương trình*

$$\begin{cases} x - \dfrac{4}{x} = 2y - \dfrac{2}{y} & (1) \\ 2x = y^3 + 3 & (2) \end{cases}$$

**Lời giải.** Điều kiện $x, y \ne 0$. PT (1) tương đương với $(x - 2y)\left(1 + \dfrac{2}{xy}\right) = 0 \Leftrightarrow x = 2y$ hoặc $xy = -2$.

- Với $x = 2y$, thay vào (2): $y^3 - 4y + 3 = 0 \Leftrightarrow (y - 1)(y^2 + y - 3) = 0 \Leftrightarrow y = 1$ hoặc $y = \dfrac{-1 \pm \sqrt{13}}{2}$, tương ứng $x = 2$ hoặc $x = -1 \pm \sqrt{13}$.
- Với $xy = -2 \Leftrightarrow x = -\dfrac{2}{y}$, thay vào (2): $y^4 + 3y + 4 = \left(y^2 - \dfrac{1}{2}\right)^2 + \left(y + \dfrac{3}{2}\right)^2 + \dfrac{3}{2} > 0$, vô nghiệm.

Vậy hệ có 3 nghiệm: $(2; 1)$, $\left(-1 + \sqrt{13}; \dfrac{-1 + \sqrt{13}}{2}\right)$, $\left(-1 - \sqrt{13}; \dfrac{-1 - \sqrt{13}}{2}\right)$. $\square$ *(Phạm Thị Bạch Ngọc)*

## Bài T5/360

*Cho $a, b, c \ge -\dfrac{3}{2}$ thỏa mãn $abc + ab + bc + ca + a + b + c \ge 0$. Chứng minh $a + b + c \ge 0$.*

**Lời giải.** Giả thiết viết lại thành $(a + 1)(b + 1)(c + 1) \ge 1$. Đặt $x = a + 1, y = b + 1, z = c + 1$; ta có $x, y, z \ge -\dfrac{1}{2}$, $xyz \ge 1$, cần chứng minh $x + y + z \ge 3$.

- *Trường hợp 1:* $x, y, z > 0$. Theo AM–GM: $x + y + z \ge 3\sqrt[3]{xyz} \ge 3$.
- *Trường hợp 2:* Hai số âm, một số dương, giả sử $-\dfrac{1}{2} \le x, y < 0$ và $z > 0$. Khi đó $0 < xy \le \dfrac{1}{4} \Rightarrow z \ge \dfrac{1}{xy} \ge 4$, nên $x + y + z \ge -\dfrac{1}{2} - \dfrac{1}{2} + 4 = 3$.

Đẳng thức xảy ra khi $a = b = c = 0$ hoặc hai số bằng $-\dfrac{3}{2}$, số còn lại bằng $3$. $\square$ *(Nguyễn Anh Dũng)*

## Bài T6/360

*Lấy các điểm $M, N, P$ ở phía ngoài $\triangle ABC$ thỏa mãn $\widehat{CAN} = \widehat{CBM} = 30^\circ$, $\widehat{ACN} = \widehat{BCM} = 20^\circ$, $\widehat{PAB} = \widehat{PBA} = 40^\circ$. Chứng minh $\triangle MNP$ đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t6-360.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/360">
</figure>

**Lời giải.** Dựng tam giác đều $APQ$ sao cho $PQ$ cắt $AB$. Ta có $\widehat{BAQ} = 60^\circ - 40^\circ = 20^\circ$, $\widehat{QPB} = 100^\circ - 60^\circ = 40^\circ$. Do $PQ = AP = PB$ nên $\widehat{BQP} = \widehat{QBP} = 70^\circ \Rightarrow \widehat{QBA} = 70^\circ - 40^\circ = 30^\circ$.

Do đó $\triangle ANC \sim \triangle BMC \sim \triangle BQA$ (g.g), suy ra $\dfrac{AN}{AC} = \dfrac{BM}{BC} = \dfrac{BQ}{BA}$ (2). Lại có $\widehat{ABC} = \widehat{QBC} + 30^\circ = \widehat{QBM}$ kết hợp (2) cho $\triangle ABC \sim \triangle QBM \Rightarrow \dfrac{QM}{AC} = \dfrac{BM}{BC} \Rightarrow QM = AN$.

Xét $\triangle APN$ và $\triangle QPM$ có $AN = QM$, $AP = QP$, $\widehat{PAN} = \widehat{BAC} + 70^\circ = \widehat{BQM} + 70^\circ = \widehat{PQM}$, suy ra $\triangle APN = \triangle QPM \Rightarrow PN = PM$ và $\widehat{QPM} = \widehat{APN}$. Suy ra $\widehat{MPN} = \widehat{QPM} + \widehat{QPN} = \widehat{APN} + \widehat{QPN} = 60^\circ$. Vậy $\triangle PMN$ đều. $\square$ *(Việt Hải)*

## Bài T7/360

*Cho $\triangle ABC$ vuông tại $A$ có đường cao $AH$. Gọi $I, I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, AHB, AHC$. Chứng minh đường tròn ngoại tiếp $\triangle II_1I_2$ bằng đường tròn nội tiếp $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t7-360.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/360">
</figure>

**Lời giải.** Gọi $E = AI_1 \cap BC$, $F = AI_2 \cap BC$. Dễ thấy $\widehat{BAF} = \widehat{BFA} = \widehat{ACB} + \dfrac{1}{2}\widehat{HAC}$ nên $\triangle ABF$ cân tại $B$; tương tự $\triangle ACE$ cân tại $C$. Vậy $BI \perp AF$ và $CI \perp AE$.

Vì $A$ và $E$ đối xứng qua $CI_2$ nên $\widehat{I_2EC} = \widehat{I_2AC} = \widehat{IBC} \Rightarrow IB \parallel EI_2 \Rightarrow EI_2 \perp AF$ (1). Tương tự $FI_1 \perp AE$ (2). Hơn nữa $I$ là tâm đường tròn ngoại tiếp $\triangle AEF$ nên chân đường vuông góc $M$ của $I$ lên $BC$ là trung điểm $EF$, với $IM = r$ (3). Mặt khác $EF = AB + AC - BC = 2r$ (4). Từ (3) và (4) suy ra $\triangle IEF$ vuông cân tại $I$ (5).

Từ (1), (2), (5) nhận thấy $EF = 2r$ chính là đường kính đường tròn ngoại tiếp $\triangle II_1I_2$, nên bán kính đường tròn này bằng $r$. $\square$ *(Hồ Quang Vinh)*

## Bài T8/360

*Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $f(x)f(y) = f\big(x + yf(x)\big)$, $\forall x, y \in \mathbb{R}^+$ (1).*

**Lời giải.** Nếu tồn tại $x$ mà $f(x) \in (0; 1)$ thì thay $y = \dfrac{x}{1 - f(x)}$ vào (1) được $f(x)f(y) = f(y) \Rightarrow f(x) = 1$, mâu thuẫn. Vậy $f(x) \ge 1$ với mọi $x > 0$.

- Nếu tồn tại $a > 0$ sao cho $f(a) = 1$, từ (1) có $f(y + a) = f(y)$ $\forall y > 0$ (2). Mặt khác với mọi $x, h > 0$, chọn $y = \dfrac{h}{f(x)}$ được $f(x + h) = f(x)f(y) \ge f(x)$. Kết hợp tính tuần hoàn (2) suy ra $f(x) \equiv 1$ (thỏa mãn).
- Nếu $f(x) > 1$ $\forall x > 0$, thì $f(x + h) = f(x)f(y) > f(x)$, suy ra $f$ đồng biến (đơn ánh) trên $\mathbb{R}^+$. Đổi vai trò $x, y$ trong (1) và so sánh cho $f(y + xf(y)) = f(x + yf(x)) \Rightarrow y + xf(y) = x + yf(x) \Leftrightarrow \dfrac{f(x) - 1}{x} = \dfrac{f(y) - 1}{y} = \lambda > 0$.

Thử lại, $f(x) = \lambda x + 1$ ($\lambda \ge 0$) thỏa mãn đề bài. $\square$ *(Nguyễn Văn Mậu)*

## Bài T9/360

*Tìm số thực $m$ lớn nhất sao cho tồn tại $k \in [1; 2]$ để*

$$\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)^{2k} \ge (k + 1)(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + m \qquad (1)$$

*đúng với mọi $a, b, c > 0$.*

**Lời giải.** Cho $a = b = c$ suy ra $m \le 3^{2k} - 9(k + 1) = 9\big((1 + 8)^{k-1} - k - 1\big) \le 9\big(1 + 8(k - 1) - k - 1\big) = 9(7k - 8) \le 54$ (theo BĐT Bernoulli do $0 \le k - 1 \le 1$).

Chứng minh (1) đúng với $m = 54, k = 2$:

$$\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)^4 \ge 9\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)^2 = 9\left(\frac{a^2}{b^2} + \frac{b^2}{c^2} + \frac{c^2}{a^2} + 2\left(\frac{a}{c} + \frac{c}{b} + \frac{b}{a}\right)\right)$$

$$\ge 9\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{a}{c} + \frac{c}{b} + \frac{b}{a} + 3\right) = 9(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 3(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + 54.$$

Vậy $\max m = 54$. $\square$ *(Nguyễn Minh Đức)*

## Bài T10/360

*Cho dãy tăng $(u_k)$ ($k = 1, \ldots, n$). Lập tập $A_n$ gồm các số dương $u_i - u_j$ ($1 \le j < i \le n$). Chứng minh nếu $|A_n| < n$ thì $(u_k)$ là cấp số cộng.*

**Lời giải.** *(Theo Trịnh Quang Thanh, 10T, THPT chuyên Lam Sơn, Thanh Hóa.)*

Giả sử $|A_n| = m < n$, nên $m + 1 \le n$. Đặt $t_1 = u_2 - u_1 < t_2 = u_3 - u_1 < \cdots < t_m = u_{m+1} - u_1$; do chúng phân biệt và thuộc $A_n$ nên $A_n = \{t_1, \ldots, t_m\}$.

Vì $u_3 - u_2 < u_3 - u_1 = t_2$ nên $u_3 - u_2 = t_1 = u_2 - u_1$. Quy nạp theo $k \ge 3$: giả sử $u_k - u_2 = u_{k-1} - u_1 = t_{k-1}$; khi đó $t_{k-1} = u_k - u_2 < u_{k+1} - u_2 < u_{k+1} - u_1 = t_k$, suy ra $u_{k+1} - u_2 = t_k$? *(Cụ thể $u_{k+1} - u_2 = u_k - u_1$ khi $t_{k-1} < u_{k+1} - u_2 < t_{k+1}$, tức $u_{k+1} - u_2 = t_k = u_k - u_1$.)* Từ đó $u_{k+1} - u_k = u_2 - u_1$ với mọi $k$, tức $(u_k)$ là cấp số cộng. $\square$ *(Đặng Hùng Thắng)*

## Bài T11/360

*Cho tứ giác $ABCD$ có các cặp cạnh đối không song song, $AC \cap BD = O$. $(OAB) \cap (OCD) = \{O, X\}$; $(OAD) \cap (OCB) = \{O, Y\}$. Hai đường tròn đường kính $AC$ và $BD$ cắt nhau tại $Z, T$. Chứng minh bốn điểm $X, Y, Z, T$ thẳng hàng hoặc cùng thuộc một đường tròn.*

**Lời giải.**

- **Bổ đề:** Cho tứ giác $ABCD$, $E = AB \cap CD$, $F = AD \cap BC$. Khi đó các đường tròn đường kính $AC, BD, EF$ có cùng trục đẳng phương (đường thẳng đi qua trực tâm $H, K$ của $\triangle ECB, \triangle FCD$, do $\overline{HL}\cdot\overline{HC} = \overline{HM}\cdot\overline{HB} = \overline{HN}\cdot\overline{HE}$ và tương tự cho $K$, h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t11-360-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề trục đẳng phương ba đường tròn đường kính AC, BD, EF">
  <figcaption>Hình 1</figcaption>
</figure>

- **Chứng minh bài toán:** Xét phép nghịch đảo $N_O^{R^2}$ biến $A, B, C, D, X, Y, Z, T$ thành $A^*, B^*, C^*, D^*, X^*, Y^*, Z^*, T^*$ (h. 2). Khi đó $X^* = A^*B^* \cap C^*D^*$, $Y^* = A^*D^* \cap C^*B^*$, còn $Z^*, T^*$ là giao của hai đường tròn đường kính $A^*C^*$ và $B^*D^*$. Theo bổ đề cho tứ giác $A^*B^*C^*D^*$, đường thẳng $Z^*T^*$ là trục đẳng phương chung của ba đường tròn đường kính $A^*C^*, B^*D^*, X^*Y^*$, nên $X^*, Y^*, Z^*, T^*$ cùng thuộc một đường tròn (nếu $O$ không thuộc đường tròn đó thì qua nghịch đảo $X, Y, Z, T$ đồng viên; nếu $O$ thuộc đường tròn đó thì $X, Y, Z, T$ thẳng hàng). $\square$ *(Nguyễn Minh Hà)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t11-360-h2.svg' | relative_url }}" alt="Hình 2 — Phép nghịch đảo tâm O trong lời giải Bài T11/360">
  <figcaption>Hình 2</figcaption>
</figure>

## Bài T12/360

*Trong không gian cho đường gấp khúc đóng $A_1A_2\ldots A_n$ có các cạnh tiếp xúc mặt cầu $\mathscr{C}(O, R)$, trọng tâm $G$, góc $\widehat{A_i} = \widehat{A_{i-1}A_iA_{i+1}}$. Chứng minh*

$$\sum_{i=1}^n \frac{GA_i}{\sin\dfrac{A_i}{2}} \ge \frac{1}{nR}\sum_{1 \le i < j \le n} A_i A_j^2 \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-t12-360.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/360">
</figure>

**Lời giải.** Gọi $T_i$ là tiếp điểm của cạnh $A_iA_{i+1}$ với mặt cầu $\mathscr{C}(O, R)$. Đặt $\alpha_i = \widehat{OA_iA_{i-1}} = \widehat{OA_iA_{i+1}}$. Theo bất đẳng thức góc tam diện tại đỉnh $A_i$: $\widehat{A_i} \le 2\alpha_i < \pi \Rightarrow 0 < \sin\dfrac{A_i}{2} \le \sin\alpha_i = \dfrac{R}{OA_i}$. Suy ra:

$$\sum_{i=1}^n \frac{GA_i}{\sin\dfrac{A_i}{2}} \ge \frac{1}{R}\sum_{i=1}^n OA_i \cdot GA_i \ge \frac{1}{R}\sum_{i=1}^n \overrightarrow{OA_i}\cdot\overrightarrow{GA_i} = \frac{1}{R}\sum_{i=1}^n GA_i^2.$$

Mặt khác, từ $\left(\sum \overrightarrow{GA_i}\right)^2 = 0$ và $2\overrightarrow{GA_i}\cdot\overrightarrow{GA_j} = GA_i^2 + GA_j^2 - A_iA_j^2$ ta rút ra đẳng thức $\displaystyle\sum_{1 \le i < j \le n} A_i A_j^2 = n\sum_{i=1}^n GA_i^2$. Thay vào trên thu được (*). Đẳng thức xảy ra khi và chỉ khi $A_1A_2\ldots A_n$ là đa giác phẳng lồi ngoại tiếp một đường tròn lớn của mặt cầu và $G \equiv O$. $\square$ *(Nguyễn Đăng Phất)*

## Bài L1/360

*Một vòng nhẫn lồng vào thanh trụ dài bán kính $R$. Truyền cho vòng vận tốc góc $\omega_0$ thì vòng dừng sau thời gian $t_0$. Nếu đồng thời cấp vận tốc góc $\omega_0$ và vận tốc dài $v_0$ dọc trục thanh thì vòng đi được quãng đường dọc thanh bao nhiêu cho đến khi dừng hẳn?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-l1-360-h1.svg' | relative_url }}" alt="Hình 1 — Vòng nhẫn lồng trên thanh trụ (Bài L1/360)">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-l1-360-h2.svg' | relative_url }}" alt="Hình 2 — Giản đồ vận tốc và lực cản (Bài L1/360)">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Khi chỉ quay, gia tốc chậm dần của mỗi điểm là $a = \dfrac{\omega_0 R}{t_0}$. Khi vừa quay vừa tịnh tiến, vận tốc ban đầu mỗi điểm là $u_0 = \sqrt{v_0^2 + (\omega_0 R)^2}$; do lực cản luôn ngược chiều vận tốc và có độ lớn không đổi nên hướng vận tốc không đổi, thời gian chuyển động là $t_1 = \dfrac{u_0}{a} = \dfrac{t_0}{\omega_0 R}\sqrt{v_0^2 + (\omega_0 R)^2}$. Quãng đường dọc thanh với $\cos\alpha = \dfrac{v_0}{u_0}$ là:

$$S = v_0 t_1 - \frac{1}{2}a\cos\alpha \cdot t_1^2 = \frac{v_0 t_0}{2\omega_0 R}\sqrt{v_0^2 + (\omega_0 R)^2}. \quad \square$$

*(Nguyễn Xuân Quang)*

## Bài L2/360

*Một tụ điện dung $C$ nạp tới hiệu điện thế $3E$, sau đó mắc vào mạch điện (nguồn suất điện động $E$, khóa $K$, điện trở $R$) rồi đóng khóa $K$. Xác định nhiệt lượng tỏa ra trên $R$ (bỏ qua điện trở trong nguồn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/giai-l2-360.svg' | relative_url }}" alt="Hình vẽ mạch điện Bài L2/360">
</figure>

**Lời giải.** Năng lượng ban đầu của tụ $W_0 = \dfrac{1}{2}C(3E)^2 = \dfrac{9}{2}CE^2$, năng lượng lúc ổn định $W = \dfrac{1}{2}CE^2$.
- **Trường hợp 1 (bản trên mang điện dương):** Điện lượng qua nguồn từ cực âm sang cực dương là $\Delta q = 3CE - (-CE) = 4CE$, công của nguồn $A = \Delta q \cdot E = 4CE^2$. Nhiệt lượng tỏa ra trên $R$: $Q = W_0 + A - W = 8CE^2$.
- **Trường hợp 2 (bản dưới mang điện dương):** Điện lượng qua nguồn từ cực dương sang cực âm là $\Delta q' = 3CE - CE = 2CE$, công nguồn $A' = -2CE^2$. Nhiệt lượng tỏa ra trên $R$: $Q' = W_0 + A' - W = 2CE^2$. $\square$ *(Nguyễn Văn Thuận)*
