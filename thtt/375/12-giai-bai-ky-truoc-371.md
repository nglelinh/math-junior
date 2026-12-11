---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 371) & Đọc lại cho đúng"
slug: "12-giai-bai-ky-truoc-371"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 375
month: "09"
year: 2008
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/375/12-giai-bai-ky-truoc-371/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/371
*So sánh hai số $A = \dfrac{1}{2006}$ và*

$$B = \frac{1}{2008} + \left(\frac{1}{2008} + \frac{1}{2008^2}\right)^2 + \dots + \left(\frac{1}{2008} + \frac{1}{2008^2} + \dots + \frac{1}{2008^{2007}}\right)^{2007}.$$

**Lời giải.** Trước hết ta tính tổng $S_n = \dfrac{1}{a} + \dfrac{1}{a^2} + \dots + \dfrac{1}{a^n}$ với các số tự nhiên $a, n > 1$. Ta có

$$(a - 1)S_n = aS_n - S_n = 1 - \frac{1}{a^n} < 1 \Rightarrow S_n < \frac{1}{a - 1}. \qquad (1)$$

Áp dụng bất đẳng thức $(1)$ cho $a = 2008$ và mọi $n = 2, 3, \dots, 2007$ ta được

$$B < \frac{1}{2007} + \left(\frac{1}{2007}\right)^2 + \dots + \left(\frac{1}{2007}\right)^{2007}. \qquad (2)$$

Lại áp dụng bất đẳng thức $(1)$ cho $a = 2007$ và $n = 2007$, ta được

$$\frac{1}{2007} + \frac{1}{2007^2} + \dots + \frac{1}{2007^{2007}} < \frac{1}{2006} = A. \qquad (3)$$

Từ $(2)$ và $(3)$ suy ra $B < A$.

*Nhận xét (Việt Hải).* Các bạn tiêu biểu có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hải Dương, Thanh Hóa, Hà Tĩnh, Đắk Lắk và TP. Hồ Chí Minh (như Tô Thị Thu Hà, Nguyễn Như Ngọc, Trần Xuân Thắng, Phạm Tuấn Huy...).

## Bài T2/371
*Cho tam giác $ABC$ có đường cao $AD$ thỏa mãn $AD = DC = 3BD$. Gọi $O$ và $H$ theo thứ tự là giao điểm của ba đường trung trực và trực tâm của tam giác $ABC$. Chứng minh rằng $\dfrac{OH}{BC} = \dfrac{1}{4}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-t2-371.svg' | relative_url }}" alt="Hình vẽ Bài T2/371">
  <figcaption>Hình vẽ Bài T2/371</figcaption>
</figure>

**Lời giải.** Gọi $E$ và $F$ theo thứ tự là trung điểm của $BC$ và $AC$, $BH$ cắt $AC$ tại $K$. Ta có $OE \perp BC$, $BK \perp AC$, ba điểm $D, O, F$ thẳng hàng và $DF \perp AC$ (do $\triangle ADC$ vuông cân tại $D$). Suy ra $\widehat{D_1} = \widehat{D_2} = 45^\circ$. Vì $BK \parallel DF$ nên $\triangle BDH$ vuông cân tại $D$, dẫn đến $DB = DH$ $(1)$.

Theo giả thiết $BD = \dfrac{1}{4}BC$, $BE = \dfrac{1}{2}BC \Rightarrow BD = \dfrac{1}{2}BE$ hay $BD = DE$ $(2)$. Từ $(1)$ và $(2)$ suy ra $DH = DE$ $(3)$.

Hai tam giác $HDO$ và $EDO$ có $DO$ chung, $\widehat{D_1} = \widehat{D_2}$, $DH = DE$, do đó $\triangle HDO = \triangle EDO$ (c.g.c) $\Rightarrow OH = OE$. Mà $OE = DE$ (do $\triangle DEO$ vuông cân) nên $OH = DE = BD$. Vậy $\dfrac{OH}{BC} = \dfrac{1}{4}$.

*Nhận xét (Nguyễn Xuân Bình).* Một số bạn phát hiện đề bài cần thêm giả thiết $\widehat{ABC} < 90^\circ$ ($D$ nằm giữa $B$ và $C$) thì kết quả mới đúng. Nhiều bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Hải Phòng, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi, Đắk Lắk, Khánh Hòa, Bạc Liêu.

## Bài T3/371
*Tìm các số tự nhiên $x, y$ thỏa mãn điều kiện*

$$x^3 = y^3 + 2(x^2 + y^2) + 3xy + 17. \qquad (1)$$

**Lời giải.**
*Cách 1.* Biến đổi $(1)$ thành

$$(x - y)(x^2 + xy + y^2) = 2(x^2 + xy + y^2) + xy + 17 \Leftrightarrow (x - y - 2)(x^2 + xy + y^2) = xy + 17.$$

Do $x, y \in \mathbb{N}$ nên $xy + 17 > 0$ và $x^2 + xy + y^2 = \left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4} > 0$. Suy ra $x - y - 2 > 0$, vì vậy $x \ge y + 3 \ge 3$ $(2)$.

Lại có $x^2 + xy + y^2 \le xy + 17$ nên $x^2 + y^2 \le 17$ $(3)$. Từ $(2)$ và $(3)$ suy ra $3 \le x \le 4$, nên $x \in \{3; 4\}$.
- Nếu $x = 3$ thì từ $(2)$ suy ra $y = 0$ (không thỏa $(1)$).
- Nếu $x = 4$ thì từ $(2)$ suy ra $y = 0$ hoặc $y = 1$. Thử lại chỉ có $(x; y) = (4; 1)$ thỏa mãn $(1)$.

*Cách 2.* Biến đổi $(1)$ thành $(x - y)^3 + 3xy(x - y) = 2(x - y)^2 + 7xy + 17$ $(4)$. Do $x, y \in \mathbb{N}$ nên $x - y \in \mathbb{N}^*$.
- Nếu $0 < x - y \le 2$ thì $(x - y)^3 \le 2(x - y)^2$ và $3xy(x - y) \le 6xy$ nên $\text{VT}(4) < \text{VP}(4)$ (loại).
- Nếu $x - y \ge 4$ thì $(x - y)^3 \ge 2(x - y)^2 + 2(x - y)^2 \ge 2(x - y)^2 + 32$ và $3xy(x - y) \ge 12xy$, suy ra $\text{VT}(4) > \text{VP}(4)$ (loại).
- Vậy $x - y = 3$, từ $(4)$ suy ra $xy = 4$. Kết hợp $x, y \in \mathbb{N}$ ta được $x = 4, y = 1$.

*Nhận xét (Phạm Thị Bạch Ngọc).* Ngoài cách trên, một số bạn đặt ẩn phụ $a = x - y$, $b = xy$ ($a \ge 3$) đưa về $b = \dfrac{-a^3 + 2a^2 + 17}{3a - 7}$ để tìm $a, b$.

## Bài T4/371
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{a^2 - b^2}{\sqrt{b + c}} + \frac{b^2 - c^2}{\sqrt{c + a}} + \frac{c^2 - a^2}{\sqrt{a + b}} \ge 0. \qquad (1)$$

*Đẳng thức xảy ra khi nào?*

**Lời giải** *(Theo bạn Trương Thành Công, 9A, THCS Nguyễn Khuyến, EaKar, Đắk Lắk)*. Do vế trái không đổi trong phép hoán vị vòng quanh $a, b, c$, nên có thể giả thiết $a \ge b \ge c > 0$. Khi đó $a^2 - b^2 \ge 0$, $b^2 - c^2 \ge 0$ và

$$\frac{1}{\sqrt{b + c}} \ge \frac{1}{\sqrt{a + b}}, \qquad \frac{1}{\sqrt{c + a}} \ge \frac{1}{\sqrt{a + b}}.$$

Ta có

$$\frac{a^2 - b^2}{\sqrt{b + c}} + \frac{b^2 - c^2}{\sqrt{c + a}} + \frac{c^2 - a^2}{\sqrt{a + b}} \ge \frac{a^2 - b^2}{\sqrt{a + b}} + \frac{b^2 - c^2}{\sqrt{a + b}} + \frac{c^2 - a^2}{\sqrt{a + b}} = 0.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét (Trần Hữu Nam).* Bạn Trịnh Đăng Sơn (THCS Thị trấn Quán Lào, Yên Định, Thanh Hóa) còn nêu bài toán tổng quát: với $a, b, c, m, n > 0$, ta luôn có

$$\frac{a^m - b^m}{(b + c)^n} + \frac{b^m - c^m}{(c + a)^n} + \frac{c^m - a^m}{(a + b)^n} \ge 0.$$

## Bài T5/371
*Giả sử đường tròn $(S_1)$ đi qua các đỉnh $A$ và $B$ của tam giác $ABC$ cắt cạnh $BC$ lần nữa ở $D$. Đường tròn $(S_2)$ đi qua các đỉnh $B$ và $C$, cắt cạnh $AB$ lần nữa ở $E$ và cắt đường tròn $(S_1)$ ở $F$. Chứng minh rằng nếu bốn điểm $A, C, D$ và $E$ cùng nằm trên đường tròn tâm $O$ thì $\widehat{BFO} = 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-t5-371.svg' | relative_url }}" alt="Hình vẽ Bài T5/371">
  <figcaption>Hình vẽ Bài T5/371</figcaption>
</figure>

**Lời giải.** Tứ giác $BEFC$ nội tiếp đường tròn $(S_2)$ nên $\widehat{BCF} = \widehat{AEF}$ (cùng bù với $\widehat{BEF}$). Tương tự, $\widehat{BAF} = \widehat{FDC}$ (cùng bù với $\widehat{BDF}$). Suy ra $\triangle AEF \backsim \triangle DCF$.

Do đó, nếu gọi $K, H$ lần lượt là trung điểm của $AE$ và $DC$ thì $\triangle KAF \backsim \triangle HDF$ (do $\widehat{KAF} = \widehat{HDF}$ và $\dfrac{AK}{DH} = \dfrac{AE}{DC} = \dfrac{AF}{DF}$). Suy ra $\widehat{AKF} = \widehat{FHB}$, hay bốn điểm $B, K, F, H$ cùng nằm trên một đường tròn.

Mặt khác, do các điểm $A, E, D, C$ nằm trên đường tròn tâm $O$ nên $OK \perp AB$, $OH \perp BC$, suy ra $B, K, O, H$ nằm trên đường tròn đường kính $BO$. Như vậy năm điểm $B, K, O, H, F$ cùng nằm trên đường tròn đường kính $BO$, do đó $\widehat{BFO} = 90^\circ$.

*Nhận xét (Phan Thị Minh Nguyệt).* Bài toán vẫn đúng nếu $D, E$ nằm trên đường thẳng chứa các cạnh $BC, AB$. Đa số các bạn còn chứng minh $BO_1OO_2$ là hình bình hành rồi suy ra $O_1O_2$ đi qua trung điểm $BO$ và vuông góc $BF$.

## Bài T6/371
*Giải hệ phương trình*

$$\begin{cases}
\dfrac{x}{a - 30} + \dfrac{y}{a - 4} + \dfrac{z}{a - 14} + \dfrac{t}{a - 10} = 1 \\[6pt]
\dfrac{x}{b - 30} + \dfrac{y}{b - 4} + \dfrac{z}{b - 14} + \dfrac{t}{b - 10} = 1 \\[6pt]
\dfrac{x}{c - 30} + \dfrac{y}{c - 4} + \dfrac{z}{c - 14} + \dfrac{t}{c - 10} = 1 \\[6pt]
\dfrac{x}{d - 30} + \dfrac{y}{d - 4} + \dfrac{z}{d - 14} + \dfrac{t}{d - 10} = 1
\end{cases}$$

*trong đó $a, b, c, d$ là các tham số đôi một khác nhau và không thuộc $\{4; 10; 14; 30\}$.*

**Lời giải.** Giả sử $(x; y; z; t)$ là nghiệm của hệ, kí hiệu

$$f(u) = \frac{x}{u - 30} + \frac{y}{u - 4} + \frac{z}{u - 14} + \frac{t}{u - 10} - 1$$

với $u \notin \{4; 10; 14; 30\}$. Từ hệ phương trình suy ra $f(a) = f(b) = f(c) = f(d) = 0$. Quy đồng mẫu số ta viết

$$f(u) = \frac{G(u)}{(u - 30)(u - 4)(u - 14)(u - 10)},$$

trong đó $G(u)$ là đa thức bậc bốn có hệ số của $u^4$ bằng $-1$ và $G(a) = G(b) = G(c) = G(d) = 0$, nên $G(u) = -(u - a)(u - b)(u - c)(u - d)$. Do đó

$$\frac{x}{u - 30} + \frac{y}{u - 4} + \frac{z}{u - 14} + \frac{t}{u - 10} - 1 = \frac{-(u - a)(u - b)(u - c)(u - d)}{(u - 30)(u - 4)(u - 14)(u - 10)}. \qquad (1)$$

Nhân cả hai vế của $(1)$ với $u - 30$ rồi thay $u = 30$, ta được $x = -\dfrac{(30 - a)(30 - b)(30 - c)(30 - d)}{8320}$. Làm tương tự cho $u - k$ với $k \in \{4; 10; 14\}$, ta được nghiệm duy nhất của hệ:

$$\begin{cases}
x = -\dfrac{(30 - a)(30 - b)(30 - c)(30 - d)}{8320}, \\[8pt]
y = \dfrac{(4 - a)(4 - b)(4 - c)(4 - d)}{1560}, \\[8pt]
z = \dfrac{(14 - a)(14 - b)(14 - c)(14 - d)}{640}, \\[8pt]
t = -\dfrac{(10 - a)(10 - b)(10 - c)(10 - d)}{480}.
\end{cases}$$

*Nhận xét (Nguyễn Anh Dũng).* Bạn Trần Thị Hồng Vân (11A, THPT chuyên Lê Hồng Phong, Nam Định) đã mở rộng cho hệ tổng quát $n$ ẩn $\sum\limits_{j=1}^{n} \dfrac{x_j}{a_i - m_j} = k$ ($i = 1, \dots, n$).

## Bài T7/371
*Cho các số dương $a, b, c$. Chứng minh rằng $a^{b+c} + b^{c+a} + c^{a+b} \ge 1$.*

**Lời giải** *(Theo bạn Lê Chí Tâm, 10 Toán, THPT Quốc học Huế, Thừa Thiên – Huế)*. Nếu một trong ba số $a, b, c$ lớn hơn hoặc bằng $1$ thì bất đẳng thức hiển nhiên đúng. Xét $0 < a, b, c < 1$, giả sử $c = \min\{a, b, c\}$. Xét hai trường hợp:

- **Nếu $a + b < 1$** thì $b + c < 1$ và $c + a < 1$. Áp dụng bất đẳng thức Bernoulli ta có

$$\left(\frac{1}{a}\right)^{b+c} = \left(1 + \frac{1 - a}{a}\right)^{b+c} < 1 + \frac{(b + c)(1 - a)}{a} < \frac{a + b + c}{a}.$$

Do đó $a^{b+c} > \dfrac{a}{a + b + c}$. Tương tự $b^{c+a} > \dfrac{b}{a + b + c}$ và $c^{a+b} > \dfrac{c}{a + b + c}$. Cộng vế theo vế suy ra $a^{b+c} + b^{c+a} + c^{a+b} > 1$.

- **Nếu $a + b \ge 1$** (với $a + b > 1$, trường hợp $a + b = 1$ kiểm tra trực tiếp cho $a^{b+c} + b^{c+a} + c > a + b = 1$), do $c = \min\{a, b, c\}$ suy ra $a^{b+c} + b^{c+a} + c^{a+b} > a^{b+c} + b^{c+a} \ge a^{a+b} + b^{a+b}$. Áp dụng bất đẳng thức Bernoulli:

$$a^{a+b} = (1 + (a - 1))^{a+b} > 1 + (a + b)(a - 1), \qquad b^{a+b} = (1 + (b - 1))^{a+b} > 1 + (a + b)(b - 1).$$

Từ đó

$$a^{b+c} + b^{c+a} + c^{a+b} > 2 + (a + b)(a + b - 2) = (a + b - 1)^2 + 1 \ge 1.$$

Bất đẳng thức được chứng minh (đẳng thức không xảy ra).

*Nhận xét (Nguyễn Thanh Hồng).* Cần chú ý chiều của bất đẳng thức Bernoulli: với $a > -1, a \ne 0$, nếu $x > 1$ hoặc $x < 0$ thì $(1 + a)^x > 1 + ax$; còn nếu $0 < x < 1$ thì $(1 + a)^x < 1 + ax$.

## Bài T8/371
*Trên đường tròn tâm $O$ bán kính $R$ lấy sáu điểm $D, E, F, G, H, K$ theo thứ tự đó sao cho $DE = FG = HK = R$. Các đường thẳng $KD$ và $EF$ cắt nhau tại $A$, $EF$ và $GH$ cắt nhau tại $B$, $GH$ và $KD$ cắt nhau tại $C$. Chứng minh rằng*

$$OA \cdot BC = OB \cdot CA = OC \cdot AB.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-t8-371.svg' | relative_url }}" alt="Hình vẽ Bài T8/371">
  <figcaption>Hình vẽ Bài T8/371</figcaption>
</figure>

**Lời giải.** Vì tứ giác $DEFK$ nội tiếp đường tròn $(O)$ nên $\widehat{ADE} = \widehat{AFK}$ $(1)$. Do tứ giác $KFGH$ là hình thang cân suy ra $KF \parallel BC \Rightarrow \widehat{AFK} = \widehat{ABC}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\widehat{ADE} = \widehat{ABC}$, do đó $\triangle ADE \backsim \triangle ABC$.

Tương tự $\triangle HKC \backsim \triangle ABC$ và $\triangle GBF \backsim \triangle ABC$. Do đó $\triangle ADE \backsim \triangle HKC$, suy ra $\dfrac{AD}{DE} = \dfrac{HK}{KC}$. Từ giả thiết $DE = DO = OK = HK = R$, dẫn đến $\dfrac{AD}{DO} = \dfrac{OK}{KC}$. Kết hợp với $\widehat{ADO} = \widehat{OKC}$, ta nhận thấy $\triangle ADO \backsim \triangle OKC$, do đó

$$\frac{OA}{OC} = \frac{AD}{OK} = \frac{AD}{DE}. \qquad (3)$$

Lại vì $\triangle ADE \backsim \triangle ABC$ nên $\dfrac{AD}{DE} = \dfrac{AB}{BC}$ $(4)$. Từ $(3)$ và $(4)$ thu được $\dfrac{OA}{OC} = \dfrac{AB}{BC}$, hay $OA \cdot BC = OC \cdot AB$. Chứng minh tương tự ta có $OC \cdot AB = OB \cdot CA$. Vậy $OA \cdot BC = OB \cdot CA = OC \cdot AB$.

*Nhận xét (Hồ Quang Vinh).* Một số bạn còn giải bằng phép quay vectơ, phương tích của một điểm với đường tròn hoặc định lí côsin.

## Bài T9/371
*Cho tứ giác $ABCD$ ngoại tiếp đường tròn tâm $I$. Chứng minh rằng*

$$(AI + DI)^2 + (BI + CI)^2 \le (AB + CD)^2.$$

*Khi nào xảy ra đẳng thức?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-t9-371.svg' | relative_url }}" alt="Hình vẽ Bài T9/371">
  <figcaption>Hình vẽ Bài T9/371</figcaption>
</figure>

**Lời giải** *(Theo bạn Trần Bá Trung, 11A1, THPT chuyên Vĩnh Phúc)*. Gọi $r$ là bán kính đường tròn $(I)$. Từ $AB + CD = AD + BC$, bất đẳng thức cần chứng minh tương đương với $(AI + DI)^2 + (BI + CI)^2 \le (AD + BC)^2$, hay

$$AI^2 + DI^2 - AD^2 + BI^2 + CI^2 - BC^2 + 2AI \cdot DI + 2BI \cdot CI \le 2AD \cdot BC.$$

Theo định lí côsin, điều này tương đương với

$$2AI \cdot DI \cos\widehat{AID} + 2BI \cdot CI \cos\widehat{BIC} + 2AI \cdot DI + 2BI \cdot CI \le 2AD \cdot BC$$

$$\Leftrightarrow AI \cdot DI\left(1 + \cos\left(180^\circ - \frac{A}{2} - \frac{D}{2}\right)\right) + BI \cdot CI\left(1 + \cos\left(180^\circ - \frac{B}{2} - \frac{C}{2}\right)\right) \le AD \cdot BC$$

$$\Leftrightarrow \frac{r}{\sin\frac{A}{2}} \cdot \frac{r}{\sin\frac{D}{2}} \cdot 2\sin^2\frac{A+D}{4} + \frac{r}{\sin\frac{B}{2}} \cdot \frac{r}{\sin\frac{C}{2}} \cdot 2\sin^2\frac{B+C}{4} \le r\left(\cot\frac{A}{2} + \cot\frac{D}{2}\right) r\left(\cot\frac{B}{2} + \cot\frac{C}{2}\right).$$

Rút gọn $r^2$ và biến đổi $\cot\frac{A}{2} + \cot\frac{D}{2} = \dfrac{\sin\frac{A+D}{2}}{\sin\frac{A}{2}\sin\frac{D}{2}}$, bất đẳng thức tương đương với

$$2\sin^2\frac{A+D}{4}\sin\frac{B}{2}\sin\frac{C}{2} + 2\sin^2\frac{B+C}{4}\sin\frac{A}{2}\sin\frac{D}{2} \le \sin\frac{A+D}{2}\sin\frac{B+C}{2}. \qquad (1)$$

Ta có

$$\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{4}\left(\sin\frac{B}{2} + \sin\frac{C}{2}\right)^2 \le \sin^2\frac{B+C}{4}, \qquad \sin\frac{A}{2}\sin\frac{D}{2} \le \sin^2\frac{A+D}{4}.$$

Suy ra vế trái của $(1)$ không vượt quá $4\sin^2\dfrac{A+D}{4}\sin^2\dfrac{B+C}{4}$ $(2)$. Vì $\cos\left(\dfrac{A+D}{4} + \dfrac{B+C}{4}\right) = \cos\dfrac{\pi}{2} = 0$ nên $\sin\dfrac{A+D}{4}\sin\dfrac{B+C}{4} = \cos\dfrac{A+D}{4}\cos\dfrac{B+C}{4}$, do đó

$$4\sin^2\frac{A+D}{4}\sin^2\frac{B+C}{4} = \sin\frac{A+D}{2}\sin\frac{B+C}{2}. \qquad (3)$$

Từ $(1), (2), (3)$ có điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $\widehat{B} = \widehat{C}$ và $\widehat{A} = \widehat{D}$, tức là $ABCD$ là hình thang cân với hai đáy $AD$ và $BC$.

*Nhận xét (Nguyễn Minh Hà).* Ngoài lời giải lượng giác, có thể giải thuần túy hình học qua bổ đề: nếu tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$ thì $IB^2 + \dfrac{IA}{ID} \cdot IB \cdot IC = AB \cdot BC$.

## Bài T10/371
*Cho phương trình $x^2 - ax - 1 = 0$ với $a$ là số nguyên dương. Gọi $\alpha$ là nghiệm dương của phương trình. Dãy số $(x_n)$ được xác định như sau: $x_0 = a$, $x_{n+1} = [\alpha x_n]$, $n = 0, 1, 2, \dots$. Chứng minh rằng tồn tại vô hạn số tự nhiên $n$ sao cho $x_n$ chia hết cho $a$.*

**Lời giải** *(Theo bạn Đào Trọng Anh, 10A4, THPT Nguyễn Gia Thiều, Long Biên, Hà Nội)*. Đầu tiên ta chứng minh $\alpha$ là số vô tỉ: nếu $\alpha$ hữu tỉ thì $\alpha$ phải là số nguyên và là ước của $1$, suy ra $\alpha = 1 \Rightarrow a = 0$ (vô lí).

Do đó $[\alpha x_{n-1}] < \alpha x_{n-1} < [\alpha x_{n-1}] + 1 \Leftrightarrow x_n < \alpha x_{n-1} < x_n + 1$, suy ra

$$\frac{x_n}{\alpha} < x_{n-1} < \frac{x_n}{\alpha} + \frac{1}{\alpha} \Rightarrow x_{n-1} - \frac{1}{\alpha} < \frac{x_n}{\alpha} < x_{n-1} \Rightarrow \left[\frac{x_n}{\alpha}\right] = x_{n-1} - 1. \qquad (1)$$

Lại có $\alpha^2 - a\alpha - 1 = 0 \Rightarrow \alpha = a + \dfrac{1}{\alpha}$, nên

$$x_{n+1} = \left[ax_n + \frac{x_n}{\alpha}\right] = ax_n + \left[\frac{x_n}{\alpha}\right] = ax_n + x_{n-1} - 1 \quad (\text{do } (1)).$$

Vậy $x_{n+1} \equiv x_{n-1} - 1 \pmod{a}$. Quy nạp theo $k \in \mathbb{N}^*$ (với $n \ge 2k + 1$) ta có

$$x_{n+1} \equiv x_{n - (2k+1)} - (k + 1) \pmod{a}. \qquad (2)$$

Chọn $k + 1 = la$ ($l \in \mathbb{N}^*$), $n + 1 = 2la$, từ $(2)$ có $x_{2la} \equiv x_0 - la = a - la \equiv 0 \pmod{a}$. Vậy $x_{2la}$ chia hết cho $a$ với mọi $l \in \mathbb{N}^*$.

*Nhận xét (Đặng Hùng Thắng).* Rất nhiều bạn quên bước chứng minh $\alpha$ là số vô tỉ trước khi viết bất đẳng thức nghiêm ngặt $[\alpha x_{n-1}] < \alpha x_{n-1}$.

## Bài T11/371
*Xét hàm số $f : \mathbb{N} \to \mathbb{N}$ sao cho*

$$\begin{cases}
(f(2n) + f(2n+1) + 1)(f(2n+1) - f(2n) - 1) = 3(1 + 2f(n)) & (1) \\
f(2n) \ge f(n), \quad \forall n \in \mathbb{N}. & (2)
\end{cases}$$

*Gọi $M = \{m \in f(\mathbb{N}) : m \le 2008\}$. Hỏi tập hợp $M$ có bao nhiêu phần tử?*

**Lời giải.** Viết lại $(1)$ dưới dạng $(f(2n+1))^2 + 6(f(2n) - f(n)) = (f(2n))^2 + 8f(2n) + 4$. Kết hợp với $(2)$ được

$$(f(2n) + 4)^2 > (f(2n))^2 + 8f(2n) + 4 \ge (f(2n+1))^2 \Rightarrow f(2n) + 4 > f(2n+1), \quad \forall n \in \mathbb{N}.$$

Lại viết $(1)$ dưới dạng $(f(2n+1))^2 = (f(2n) + 1)^2 + 6f(n) + 3 > (f(2n) + 1)^2$, hay $f(2n+1) > f(2n) + 1$. Vậy

$$f(2n) + 4 > f(2n+1) > f(2n) + 1, \quad \forall n \in \mathbb{N}. \qquad (3)$$

Từ $(1)$ thấy $f(2n)$ và $f(2n+1)$ cùng tính chẵn lẻ nên từ $(3)$ suy ra

$$f(2n+1) = f(2n) + 2, \quad \forall n \in \mathbb{N}. \qquad (4)$$

Thay $(4)$ vào $(1)$ thu được $f(2n) = 3f(n)$, $\forall n \in \mathbb{N}$ $(5)$.

Bằng quy nạp ta chứng minh $f$ tăng thực sự: từ $(4)$ và $(5)$ có $f(0) = 0, f(1) = 2 > f(0)$. Giả sử $f(m+1) > f(m)$ với $m = 0, 1, \dots, n$:
- Với $n = 2k + 1$: $f(n+2) = f(2k+3) = f(2k+2) + 2 > f(2k+2) = f(n+1)$.
- Với $n = 2k$: do $f(k+1) \ge f(k) + 1$ nên $f(n+2) = f(2k+2) = 3f(k+1) \ge 3(f(k) + 1) > 3f(k) + 2 = f(2k) + 2 = f(2k+1) = f(n+1)$.

Vậy $0 = f(0) < f(1) < f(2) < \dots$. Tính trực tiếp từ $(4)$ và $(5)$ thu được $f(107) = 2006$ và $f(108) = 2016 > 2008$. Do đó tập hợp $M$ có $108$ phần tử.

*Nhận xét (Nguyễn Văn Mậu).* Rất nhiều học sinh gửi lời giải chính xác cho bài toán dãy số hay này.

## Bài T12/371
*Hãy xác định dạng của tam giác $ABC$, biết rằng các góc và các cạnh của tam giác thỏa mãn đẳng thức*

$$\frac{bc}{b + c}(1 + \cos A) + \frac{ca}{c + a}(1 + \cos B) + \frac{ab}{a + b}(1 + \cos C) = \frac{3}{16}(a + b + c)^2 + \cos^2 A + \cos^2 B + \cos^2 C.$$

**Lời giải.** Từ định lí côsin $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ ta có

$$\frac{bc}{b + c}(1 + \cos A) = \frac{(b + c)^2 - a^2}{2(b + c)} = \frac{b + c}{2} - \frac{a^2}{2(b + c)}$$

$$= \frac{5(b + c)}{8} - \frac{a}{2} - \left(\frac{a^2}{2(b + c)} + \frac{b + c}{8} - \frac{a}{2}\right) = \frac{5(b + c)}{8} - \frac{a}{2} - \frac{(2a - b - c)^2}{8(b + c)} \le \frac{5(b + c)}{8} - \frac{a}{2}.$$

Tương tự cho hai số hạng còn lại rồi cộng vế theo vế ta được

$$\frac{bc}{b + c}(1 + \cos A) + \frac{ca}{c + a}(1 + \cos B) + \frac{ab}{a + b}(1 + \cos C) \le \frac{3}{4}(a + b + c). \qquad (1)$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. Mặt khác, sử dụng bất đẳng thức quen thuộc $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$, suy ra

$$\frac{3}{16}(a + b + c)^2 + \cos^2 A + \cos^2 B + \cos^2 C \ge \frac{3}{4}\left(\frac{(a + b + c)^2}{4} + 1\right) \ge \frac{3}{4}(a + b + c). \qquad (2)$$

Đẳng thức ở $(2)$ xảy ra khi và chỉ khi $\triangle ABC$ đều và $a + b + c = 2$. Từ $(1)$ và $(2)$ suy ra $\triangle ABC$ là tam giác đều với cạnh bằng $\dfrac{2}{3}$.

*Nhận xét (Nguyễn Minh Đức).* Rất đông các bạn tham gia giải bài này và tất cả đều giải đúng.

## Bài L1/371
*Cho mạch điện như hình vẽ. $R_1, R_2$ là điện trở thuần với $R_1 = R_2 = R$. Điốt lí tưởng, ampe kế nhiệt có điện trở không đáng kể. Đặt vào $A, B$ một hiệu điện thế xoay chiều. Biết rằng khi khóa $K$ mở thì ampe kế chỉ $I_1$. Tìm số chỉ của ampe kế khi khóa $K$ đóng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-l1-371.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/371">
  <figcaption>Sơ đồ mạch điện Bài L1/371</figcaption>
</figure>

**Lời giải.**
- *Khi khóa $K$ mở:* Trong một chu kì, nhiệt lượng tỏa ra trên $R_1$ bằng $Q_1 = \dfrac{U^2}{R} \cdot \dfrac{T}{2}$.
- *Khi khóa $K$ đóng:* Trong nửa chu kì đầu dòng điện chỉ chạy qua $R_1$, trong nửa chu kì còn lại dòng điện chạy qua cả hai điện trở mắc nối tiếp ($R_1 + R_2 = 2R$). Nhiệt lượng tỏa ra trên $R_1$ trong một chu kì bằng

$$Q_1' = \frac{U^2}{R} \cdot \frac{T}{2} + \frac{U^2}{4R} \cdot \frac{T}{2} = \frac{5}{4}Q_1. \qquad (1)$$

Mặt khác $Q_1 = I_1^2 R T$ và $Q_1' = I_2^2 R T$ $(2)$. Từ $(1)$ và $(2)$ tìm được $I_2 = \dfrac{\sqrt{5}}{2}I_1$.

*Nhận xét (Nguyễn Xuân Quang).* Tòa soạn nhận được nhiều bài giải, tuy nhiên không bạn nào giải đúng bài này.

## Bài L2/371
*Trên mặt phẳng nằm ngang có một hình trụ thẳng đứng, cố định, bán kính đáy $R$ và một vòng nhỏ $A$ nối với hình trụ bằng sợi dây nằm ngang $AB$ có độ dài $l_0$ (hình vẽ nhìn từ trên xuống). Vòng nhỏ $A$ nhận vận tốc ban đầu $\vec{v}_0$ theo phương ngang vuông góc với dây. Tính thời gian chuyển động trong mặt phẳng của $A$ cho đến khi nó gặp hình trụ. Bỏ qua ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-l2-371-de.svg' | relative_url }}" alt="Hình đề bài L2/371">
  <figcaption>Hình vẽ đề Bài L2/371</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-l2-371-giai.svg' | relative_url }}" alt="Hình minh họa lời giải Bài L2/371">
  <figcaption>Hình vẽ lời giải Bài L2/371</figcaption>
</figure>

**Lời giải.** Trong quá trình chuyển động, vận tốc của vòng $A$ luôn vuông góc với dây nên lực căng dây vuông góc với vận tốc; do đó độ lớn vận tốc $v_0$ không đổi.

Giả sử ban đầu điểm tiếp xúc là $B$. Sau khoảng thời gian vô cùng nhỏ $dt$, điểm tiếp xúc là $B_1$ với độ dài cung $\widehat{BB_1} = dl$, góc $\widehat{BOB_1} = d\theta$. Khi đó $v_0\,dt = l\,d\theta$ và $R\,d\theta = dl$, suy ra $Rv_0\,dt = l\,dl$. Tích phân hai vế:

$$\int_0^t Rv_0\,dt = \int_0^{l_0} l\,dl \Rightarrow Rv_0 t = \frac{l_0^2}{2} \Rightarrow t = \frac{l_0^2}{2Rv_0}.$$

*Nhận xét (Nguyễn Văn Thuận).* Các bạn có lời giải tốt gồm Hoàng Cao Tú, Nguyễn Bá Tuấn Anh, Nguyễn Quang Dũng (Nghệ An), Nguyễn Ngọc Duy (Quảng Ngãi), Nguyễn Mạnh Quân (Hà Nội), Trần Hoàng Bá (Hải Phòng), Phạm Văn Tâm (Bình Phước).

## Đọc lại cho đúng

Trên THTT số 374 (tháng 8/2008) có một số lỗi in ấn, xin đính chính lại như sau:
- **Trang 17 (dòng 3 từ trên xuống), cột trái:** $f(f(x) + y^2) = f^2(y) - f(x)f(y) + xy + x$.
- **Thay hình vẽ trong đề bài L2/374** bằng sơ đồ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/12-doc-lai-l2-374.svg' | relative_url }}" alt="Hình đính chính Bài L2/374">
  <figcaption>Sơ đồ đính chính cho Bài L2/374</figcaption>
</figure>

*Thành thật xin lỗi các tác giả và bạn đọc — THTT.*
