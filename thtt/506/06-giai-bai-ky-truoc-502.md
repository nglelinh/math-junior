---
layout: thtt_article
title: "Giải bài kỳ trước (số 502)"
slug: 06-giai-bai-ky-truoc-502
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 506
month: "08"
year: 2019
magazine_pages: "20–27"
pages: [23, 24, 25, 26, 27, 28, 29, 30]
lang: vi
permalink: /thtt/506/06-giai-bai-ky-truoc-502/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/502

*Chứng minh rằng $A = 10^{10} + 10^{10^2} + 10^{10^3} + \cdots + 10^{10^{10}} - 5$ chia hết cho $7$.*

**Lời giải.** Chú ý rằng $10^3 + 1 = 1001 = 7 \cdot 11 \cdot 13$ nên $10^3$ có dạng $7k - 1$ với số nguyên dương $k$. Với các số nguyên dương $k$ và $h$ thì

$$(7k - 1)(7h - 1) = 7(7kh - k - h) + 1 \quad \text{và} \quad (7k - 1)(7h + 1) = 7(7kh + k - h) - 1.$$

Từ đó suy ra $(7k - 1)^{2t} = 7m + 1$ và $(7k - 1)^{2t+1} = 7n - 1$ với các số nguyên dương $t, m, n$.

Số $10^{10} = 10^{3\cdot 3 + 1} = 10(10^3)^3 = 10(7n - 1) = 70n - 14 + 4 = 7r_1 + 4$ với các số nguyên dương $n, r_1$.

Số $10^{10^2} = 10^{3\cdot 33 + 1} = 10(10^3)^{33} = 10(7k - 1)^{33} = 10(7q - 1) = 70q - 14 + 4 = 7r_2 + 4$ với các số nguyên dương $q, r_2$.

Tương tự, $10^3 = 3 \cdot 333 + 1$, $10^4 = 3 \cdot 3333 + 1, \ldots$ nên $10^{10^3} = 7r_3 + 4, \ldots, 10^{10^{10}} = 7r_{10} + 4$. Như vậy

$$A = (7r_1 + 4) + (7r_2 + 4) + \cdots + (7r_{10} + 4) - 5 = 7(r_1 + r_2 + \cdots + r_{10}) + 4 \cdot 10 - 5 = 7(r_1 + r_2 + \cdots + r_{10}) + 35$$

chia hết cho $7$. $\square$

*Nhận xét.* Cách giải khác: Do $10^6 - 1 = 999999 = 9 \cdot 7 \cdot 15873 \;\vdots\; 7$ nên quy nạp suy ra $10^{6n} - 1 \;\vdots\; 7$. Các số $10, 10^2, 10^3, \ldots$ đều chia $6$ dư $4$. Với $m = 6n + 4$ thì $10^{6n+4} - 10^4 = 10^4(10^{6n} - 1) \;\vdots\; 7$, do đó $10^{6n+4} = 7h + 10^4 = 7r + 4$, từ đó tính tổng $A$ như trên. *(Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Hà Nội, Nghệ An, Quảng Trị, Quảng Ngãi, Sóc Trăng.)*

*NGUYỄN VIỆT HẢI*

## Bài T2/502

*Cho $a, b, c$ là các số nguyên. Tìm số tự nhiên $d$ sao cho $|a - b| + |b - c| + |c - a| = 2018^d + 2019$.*

**Lời giải.**

- **Cách 1.** Theo định nghĩa giá trị tuyệt đối, $|x| + x$ chia hết cho $2$ với mọi $x \in \mathbb{Z}$. Áp dụng điều này ta có

  $$|a - b| + |b - c| + |c - a| = (|a - b| + a - b) + (|b - c| + b - c) + (|c - a| + c - a)$$

  chia hết cho $2$. Do đó $2018^d + 2019$ là số chẵn $\Rightarrow 2018^d$ là số lẻ $\Rightarrow d = 0$.
- **Cách 2.** Nhận xét $|a - b|$ và $a - b$ cùng tính chẵn lẻ, tương tự cho $|b - c|, |c - a|$. Do đó $|a - b| + |b - c| + |c - a|$ cùng tính chẵn lẻ với $(a - b) + (b - c) + (c - a) = 0$ nên là số chẵn $\Rightarrow d = 0$.
- **Cách 3.** Không mất tổng quát giả sử $a \ge b \ge c$, khi đó $|a - b| + |b - c| + |c - a| = 2(a - c)$ chẵn $\Rightarrow d = 0$.

*(Tuyên dương nhiều bạn ở Hà Nội, Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải tốt.)*

*NHƯ HOÀNG*

## Bài T3/502

*Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = \dfrac{3}{4}$. Tìm giá trị lớn nhất của biểu thức $P = \left(1 - \dfrac{1}{a}\right)\left(1 - \dfrac{1}{b}\right)\left(1 - \dfrac{1}{c}\right)$.*

**Lời giải.** Từ giả thiết suy ra $a^2 + b^2 + c^2 + \dfrac{1}{4} = 1$ và $P = -\dfrac{(1 - a)(1 - b)(1 - c)}{abc}$. Xét

$$2(1 - a)(1 - b) = 2(1 + ab - a - b) = a^2 + b^2 + c^2 + \frac{1}{4} + 2ab - 2(a + b) + 1 = (a + b - 1)^2 + c^2 + \frac{1}{4} \ge c.$$

Suy ra $(1 - a)(1 - b) \ge \dfrac{c}{2} > 0$, dấu "$=$" xảy ra khi $a + b = 1$ và $c = \dfrac{1}{2}$. Mặt khác lại có

$$1 - c = a^2 + b^2 + c^2 + \frac{1}{4} - c = a^2 + b^2 + \left(c - \frac{1}{2}\right)^2 \ge 2ab,$$

dấu "$=$" xảy ra khi $a = b$ và $c = \dfrac{1}{2}$. Do đó

$$(1 - a)(1 - b)(1 - c) \ge \frac{c}{2} \cdot 2ab = abc \Rightarrow P = -\frac{(1 - a)(1 - b)(1 - c)}{abc} \le -1.$$

Khi $a = b = c = \dfrac{1}{2}$ thì $P = -1$. Vậy $\max P = -1$. $\square$

*Nhận xét.* Một số bạn đã nhầm khi mặc nhiên coi ba số $1 - \frac{1}{a}, 1 - \frac{1}{b}, 1 - \frac{1}{c}$ không âm để áp dụng BĐT Cauchy dù thực tế chúng có thể âm. *(Tuyên dương các bạn ở Hà Nội, Nghệ An, Bình Phước có lời giải tốt.)*

*TRẦN HỮU NAM*

## Bài T4/502

*Cho tam giác $ABC$ và $M$ là điểm nằm trong tam giác $ABC$ sao cho $\widehat{ABM} = \widehat{ACM}$. Gọi $D$ là điểm đối xứng với $M$ qua đường thẳng $AC$. Vẽ hình bình hành $BMCE$. Tia $BM$ cắt cạnh $AC$ tại $I$. Tia $DI$ cắt đường thẳng $BE$ ở $F$. Chứng tỏ rằng các điểm $A, D, C, E, F$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-08-t4-502.svg' | relative_url }}" alt="Hình vẽ bài T4/502">
<figcaption>Hình vẽ bài T4/502.</figcaption>
</figure>

**Lời giải.** Xét trường hợp $F$ nằm giữa $B$ và $E$ (các trường hợp khác làm tương tự).

- Ta có $\widehat{FDC} = \widehat{IMC}$ (tính chất đối xứng). Lại có $BI \parallel EC$ nên $\widehat{IMC} = \widehat{MCE} = 180^\circ - \widehat{CEB}$. Suy ra $\widehat{FDC} + \widehat{CEF} = 180^\circ \Rightarrow$ tứ giác $CDFE$ nội tiếp (1).
- Mặt khác, $\widehat{ABF} = \widehat{ABM} + \widehat{MBE} = \widehat{ACM} + \widehat{MCE} = \widehat{ACE}$. Từ $BI \parallel CE$ và tính chất đối xứng ta có $\widehat{AID} = \widehat{AIM} = \widehat{ACE} = \widehat{ABF}$, nên tứ giác $ABFI$ nội tiếp. Từ đó $\widehat{AFI} = \widehat{ABI} = \widehat{ACM} = \widehat{ACD}$, do đó tứ giác $ADCF$ nội tiếp (2).

Từ (1) và (2) suy ra các điểm $A, D, C, E, F$ cùng thuộc một đường tròn. $\square$

*(Tuyên dương các bạn ở Bắc Ninh, Thanh Hóa, Phú Thọ, Nghệ An, Hà Nội có lời giải tốt.)*

*NGUYỄN THANH HỒNG*

## Bài T5/502

*Giải phương trình $x^6 - 7x^2 + \sqrt{6} = 0$.*

**Lời giải.** Đặt $t = x^2$ ($t \ge 0$), phương trình trở thành

$$t^3 - 7t + \sqrt{6} = 0 \Leftrightarrow t(t^2 - 6) - (t - \sqrt{6}) = 0 \Leftrightarrow (t - \sqrt{6})(t^2 + \sqrt{6}t - 1) = 0.$$

- Nếu $t - \sqrt{6} = 0 \Rightarrow x^2 = \sqrt{6} \Leftrightarrow x = \pm\sqrt[4]{6}$.
- Nếu $t^2 + \sqrt{6}t - 1 = 0 \Leftrightarrow t = \dfrac{-\sqrt{6} \pm \sqrt{10}}{2}$. Vì $t = x^2 \ge 0$ nên $x^2 = \dfrac{-\sqrt{6} + \sqrt{10}}{2}$, ta được

  $$x = \pm\sqrt{\frac{-\sqrt{6} + \sqrt{10}}{2}} = \pm\sqrt[4]{4 - \sqrt{15}}.$$

Vậy tập nghiệm của phương trình là $\left\{-\sqrt[4]{6},\; \sqrt[4]{6},\; -\sqrt[4]{4 - \sqrt{15}},\; \sqrt[4]{4 - \sqrt{15}}\right\}$. $\square$

*Nhận xét.* Cách khác: Đặt $a = \sqrt{6} \Rightarrow 7x^2 = a^2x^2 + x^2$, phương trình thành $x^2a^2 - a - x^6 + x^2 = 0$; coi đây là phương trình bậc hai ẩn $a$ được $a = x^2$ hoặc $a = \dfrac{1 - x^4}{x^2}$. *(Tuyên dương nhiều bạn ở Nghệ An, Thanh Hóa, Quảng Ngãi, Sóc Trăng, Vĩnh Phúc, Hà Nội, Bến Tre.)*

*NGUYỄN ANH DŨNG*

## Bài T6/502

*Giải hệ phương trình*

$$\begin{cases} \log_{\frac{1}{4}} x = \left(\dfrac{1}{4}\right)^y + 1 & (1) \\ 128x^3\sqrt{4x^2 + y^2} = y^3\sqrt{64x^2 + y^2}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x > 0, y > 0$.

- **Cách 1.** Chia hai vế của (2) cho $64x^2y^2$, ta có

  $$\frac{2x}{y}\sqrt{1 + \left(\frac{2x}{y}\right)^2} = \frac{y}{8x}\sqrt{1 + \left(\frac{y}{8x}\right)^2}. \qquad (3)$$

  Xét hàm số $f(t) = t\sqrt{1 + t^2}$ trên $(0; +\infty)$. Ta có $f'(t) = \sqrt{1 + t^2} + \dfrac{t^2}{\sqrt{1 + t^2}} > 0$ nên $f(t)$ đồng biến trên $(0; +\infty)$. Từ (3) suy ra $\dfrac{2x}{y} = \dfrac{y}{8x} \Rightarrow y = 4x$. Thay vào (1) được

  $$\log_{\frac{1}{4}} \frac{y}{4} = \left(\frac{1}{4}\right)^y + 1 \Leftrightarrow \log_{\frac{1}{4}} y = \left(\frac{1}{4}\right)^y.$$

  Xét $g(y) = \log_{\frac{1}{4}} y - \left(\dfrac{1}{4}\right)^y$ với $y > 0$: $g'(y) = \dfrac{1}{y\ln\frac{1}{4}} + \dfrac{\ln 4}{4^y} = \dfrac{-4^y + y(\ln 4)^2}{y \cdot 4^y \cdot \ln 4} < 0$ (với $y > 0$), nên $g(y)$ nghịch biến. Lại có $g\!\left(\dfrac{1}{2}\right) = 0$ nên $y = \dfrac{1}{2} \Rightarrow x = \dfrac{1}{8}$.
- **Cách 2.** Từ (2) viết lại $(4x)^2\sqrt{(4x)^4 + 4(4x)^2y^2} = y^2\sqrt{4(4x)^2y^2 + y^4}$ (4). Xét $4x > y > 0 \Rightarrow \text{VT}(4) > \text{VP}(4)$ và $0 < 4x < y \Rightarrow \text{VT}(4) < \text{VP}(4)$, suy ra $4x = y$. Thay vào (1) được $\log_{\frac{1}{4}} y = \left(\frac{1}{4}\right)^y$, hai đồ thị cắt nhau tại duy nhất $y = \dfrac{1}{2}$.

Vậy hệ có nghiệm duy nhất $(x; y) = \left(\dfrac{1}{8}; \dfrac{1}{2}\right)$. $\square$

*(Tuyên dương các bạn ở Hà Nội, Nam Định, Vĩnh Phúc, Quảng Bình, Vĩnh Long.)*

*PHẠM THỊ BẠCH NGỌC*

## Bài T7/502

*Cho khai triển $(1 + x + x^2 + \cdots + x^{2018})^{2019} = a_0 + a_1x + a_2x^2 + \cdots + a_{4074342}x^{4074342}$ (1). Chứng minh đẳng thức*

$$C_{2019}^0 a_{2019} - C_{2019}^1 a_{2018} + C_{2019}^2 a_{2017} - C_{2019}^3 a_{2016} + \cdots + C_{2019}^{2018} a_1 - C_{2019}^{2019} a_0 = -2019.$$

**Lời giải.** Với $x \ne 1$, nhân hai vế của (1) với $(x - 1)^{2019}$ suy ra

$$(x^{2019} - 1)^{2019} = (x - 1)^{2019}\left(a_{4074342}x^{4074342} + \cdots + a_2x^2 + a_1x + a_0\right). \qquad (2)$$

Sử dụng nhị thức Newton:

$$(x^{2019} - 1)^{2019} = \sum_{k=0}^{2019} C_{2019}^k x^{2019k}(-1)^{2019-k}, \qquad (3)$$

$$(x - 1)^{2019}\sum_{j=0}^{4074342} a_j x^j = \left(\sum_{l=0}^{2019} C_{2019}^l x^l (-1)^{2019-l}\right)\left(a_{4074342}x^{4074342} + \cdots + a_1x + a_0\right). \qquad (4)$$

Đồng nhất hệ số của $x^{2019}$ ở (3) và (4):
- Ở (3), ứng với $k = 1$, hệ số của $x^{2019}$ là $C_{2019}^1(-1)^{2018} = 2019$.
- Ở (4), hệ số của $x^{2019}$ là

  $$\sum_{l=0}^{2019} C_{2019}^l (-1)^{2019-l} a_{2019-l} = -\left(C_{2019}^0 a_{2019} - C_{2019}^1 a_{2018} + C_{2019}^2 a_{2017} - \cdots + C_{2019}^{2018} a_1 - C_{2019}^{2019} a_0\right).$$

Từ (2) suy ra đpcm. $\square$

*(Tuyên dương các bạn ở Hà Nội, Hưng Yên có lời giải đúng.)*

*NGUYỄN VĂN MẬU*

## Bài T8/502

*Cho tam giác nhọn $ABC$, $(O)$ là đường tròn ngoại tiếp, $H$ là trực tâm, $P$ là điểm chính giữa cung nhỏ $\overset{\frown}{BC}$. $E$ là giao điểm của $BH$ và $AC$, $F$ là giao điểm của $CH$ và $AB$. $Q, R$ thứ tự là giao điểm thứ hai của $PE, PF$ và $(O)$. $K$ là giao điểm của $BQ$ và $CR$. Chứng minh rằng $KH \parallel AP$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-09-t8-502.svg' | relative_url }}" alt="Hình vẽ bài T8/502">
<figcaption>Hình vẽ bài T8/502.</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Pascal cho 6 điểm $\begin{pmatrix} R & A & Q \\ B & P & C \end{pmatrix}$ với $F = RP \cap AB$, $E = PQ \cap AC$, $K = BQ \cap CR$, suy ra ba điểm $K, E, F$ thẳng hàng. Ta có

$$\frac{KF}{KE} = \frac{S_{FBQ}}{S_{EBQ}} = \frac{S_{ABQ} \cdot \dfrac{BF}{AB}}{S_{BPQ} \cdot \dfrac{QE}{PQ}} = \frac{AB \cdot AQ \cdot \dfrac{BF}{AB}}{PB \cdot PQ \cdot \dfrac{QE}{PQ}} = \frac{BF}{PB} \cdot \frac{AQ}{QE} \qquad (1)$$

(lưu ý rằng $\sin\widehat{BAQ} = \sin\widehat{BPQ}$). Mặt khác $\triangle AQE \sim \triangle PCE$ (g.g) $\Rightarrow \dfrac{AQ}{QE} = \dfrac{PC}{CE}$, mà $PB = PC$ nên

$$\frac{BF}{PB} \cdot \frac{AQ}{QE} = \frac{BF}{CE} = \frac{HF}{HE} \quad (\text{do } \triangle BFH \sim \triangle CEH\text{ (g.g)}). \qquad (2)$$

Từ (1) và (2) suy ra $\dfrac{KF}{KE} = \dfrac{HF}{HE}$, do đó $HK$ là đường phân giác góc $\widehat{FHE}$. Gọi $I$ là giao điểm của $AP$ và $BE$, khi đó $\widehat{AIE} = 90^\circ - \dfrac{1}{2}\widehat{BAC} = \widehat{KHE}$, dẫn đến $KH \parallel AP$ (đpcm). $\square$

*(Tuyên dương các bạn ở Hà Nội, Phú Thọ, Bắc Ninh, Thừa Thiên Huế, Đồng Tháp, Bình Phước có lời giải đúng.)*

*HỒ QUANG VINH*

## Bài T9/502

*Cho $a, b, c$ là ba số thực không âm thỏa mãn không có hai số nào đồng thời bằng $0$. Chứng minh rằng*

$$\frac{a^3}{b^2 - bc + c^2} + \frac{b^3}{c^2 - ca + a^2} + \frac{c^3}{a^2 - ab + b^2} \ge a + b + c.$$

**Lời giải.** Nhận xét $2(x^2 - xy + y^2) = x^2 + (x - y)^2 + y^2 > 0$ nếu $x^2 + y^2 > 0$. Không mất tổng quát giả sử $a \ge b \ge c \ge 0$, $b > 0$. Ta có $a^3 + b^3 \ge c^3 + a^3 \ge b^3 + c^3 > 0$, và

$$a^3(b + c) = a^3b + ca^3 \ge ab^3 + c^3a = a(b^3 + c^3), \qquad c^3(b + c) = c^3a + bc^3 \le ca^3 + b^3c = c(a^3 + b^3).$$

Do đó

$$\begin{aligned}
\frac{a^3}{b^2 - bc + c^2} + \frac{b^3}{c^2 - ca + a^2} + \frac{c^3}{a^2 - ab + b^2} - (a + b + c) &= \frac{a^3(b + c) - a(b^3 + c^3)}{b^3 + c^3} + \frac{b^3(c + a) - b(c^3 + a^3)}{c^3 + a^3} + \frac{c^3(a + b) - c(a^3 + b^3)}{a^3 + b^3} \\
&\ge \frac{a^3(b + c) - a(b^3 + c^3) + b^3(c + a) - b(c^3 + a^3) + c^3(a + b) - c(a^3 + b^3)}{c^3 + a^3} = 0.
\end{aligned}$$

Suy ra bất đẳng thức cần chứng minh. Chú ý $a^3(b + c) = a(b^3 + c^3) \Rightarrow a = b = c$ hoặc $a = b > 0, c = 0$. Vậy đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc trong ba số có một số bằng $0$ và hai số còn lại bằng nhau, lớn hơn $0$. $\square$

*Nhận xét.* Lời giải trên chỉ sử dụng tính chất của phân số, gọn hơn nhiều so với dùng bất đẳng thức cổ điển.

*NGUYỄN MINH ĐỨC*

## Bài T10/502

*Đặt $S_n = \sum_{k=2}^n k\cos\dfrac{\pi}{k}$. Hãy tìm $\lim \dfrac{S_n}{n^2}$.*

**Lời giải** *(dựa trên lời giải của bạn Lê Chí Cường, 10A8, THPT Cam Lộ, Quảng Trị)*. Trước hết ta chứng minh $1 - x \le \cos x \le 1$, $\forall x \in \left[0, \dfrac{\pi}{2}\right]$. Bất đẳng thức $\cos x \le 1$ hiển nhiên. Xét $f(x) = \cos x - 1 + x$ có $f'(x) = 1 - \sin x \ge 0$ trên $\left[0, \dfrac{\pi}{2}\right]$, nên $f(x) \ge f(0) = 0 \Leftrightarrow \cos x \ge 1 - x$.

Do đó $1 - \dfrac{\pi}{k} \le \cos\dfrac{\pi}{k} \le 1$, $\forall k \ge 2$. Từ đó

$$\sum_{k=2}^n k\left(1 - \frac{\pi}{k}\right) \le S_n \le \sum_{k=2}^n k \Leftrightarrow \frac{(n + 2)(n - 1)}{2n^2} - \frac{(n - 1)\pi}{n^2} < \frac{S_n}{n^2} < \frac{(n + 2)(n - 1)}{2n^2}.$$

Dễ thấy $\lim \dfrac{(n + 2)(n - 1)}{2n^2} = \lim\left[\dfrac{(n + 2)(n - 1)}{2n^2} - \dfrac{(n - 1)\pi}{n^2}\right] = \dfrac{1}{2}$. Theo nguyên lí kẹp suy ra $\lim\dfrac{S_n}{n^2} = \dfrac{1}{2}$. $\square$

*(Tuyên dương các bạn ở Hà Nội, Hưng Yên, Quảng Bình, Bến Tre giải tốt bằng kiến thức phổ thông.)*

*ĐẶNG HÙNG THẮNG*

## Bài T11/502

*Có $100$ hòn đá được xếp thành $k$ đống. Một cách xếp được gọi là đặc biệt nếu $2$ đống khác nhau thì có số đá khác nhau, nhưng nếu chia tùy ý $1$ đống thành $2$ đống nhỏ thì trong $k + 1$ đống mới có những đống có số đá bằng nhau. Tìm giá trị $k$ lớn nhất, nhỏ nhất sao cho có cách xếp đặc biệt.*

**Lời giải** *(của bạn Đinh Đoàn Xuân Phương, lớp 11 Toán, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*. Ký hiệu $1 \le a_1 < a_2 < \cdots < a_k$ là số đá của $k$ đống, $a_1 + a_2 + \cdots + a_k = 100$.

- **Giá trị $k$ lớn nhất là $13$.** Thật vậy, dễ thấy $a_i \ge i$, nên
  $$100 = a_1 + a_2 + \cdots + a_k \ge 1 + 2 + \cdots + k = \frac{k(k + 1)}{2} \Rightarrow k \le 13.$$
  Giá trị $k = 13$ đạt được với $13$ đống đá $1, 2, \ldots, 11, 12, 22$.
- **Giá trị $k$ nhỏ nhất là $10$.** Thật vậy, với mỗi $i$, nếu chia $a_i$ thành $2$ đống $a_i - t$ và $t$ cho mọi $1 \le t \le \left[\dfrac{a_i - 1}{2}\right]$, thì trong mỗi cách chia phải có một đống bằng đống $a_j$ nào đó với $j < i$. Do tất cả số đá trong $\left[\dfrac{a_i - 1}{2}\right]$ cách chia trên đôi một khác nhau, suy ra có ít nhất $\left[\dfrac{a_i - 1}{2}\right]$ đống có số lượng đá ít hơn $a_i$, tức $\left[\dfrac{a_i - 1}{2}\right] \le i - 1 \Rightarrow a_i \le 2i$. Từ đó
  $$100 = a_1 + a_2 + \cdots + a_k \le 2 + 4 + \cdots + 2k = k(k + 1) \Rightarrow k \ge 10.$$
  Giá trị $k = 10$ đạt được với $10$ đống $1, 3, 5, 7, 9, 11, 13, 15, 17, 19$. $\square$

*(Tuyên dương các bạn ở Quảng Bình, Thanh Hóa, Vĩnh Phúc có đáp số đúng.)*

*VŨ ĐÌNH HÒA*

## Bài T12/502

*Về phía ngoài tứ giác nội tiếp $ABCD$, dựng các hình vuông $ABMN, BCPQ, CDRS, DAUV$. Gọi $B'$ là giao điểm của $PQ$ và $MN$, $D'$ là giao điểm của $UV$ và $RS$. Chứng minh rằng trung điểm của $B'D'$ thuộc $BD$.*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$ không vuông tại $A$, $(O)$ là đường tròn ngoại tiếp, $S$ là giao điểm của các tiếp tuyến với $(O)$ tại $B$ và $C$. Vẽ ra phía ngoài $ABC$ các hình vuông $ABXY, ACZT$. $K$ là giao điểm của $XY$ và $ZT$. Khi đó: (1) $A, S, K$ thẳng hàng; (2) $\dfrac{\overline{AS}}{\overline{AK}} = -\dfrac{1}{2}\tan A$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-10a-t12-502-bo-de.svg' | relative_url }}" alt="Hình (h.1) và (h.2) chứng minh bổ đề bài T12/502">
<figcaption>Hình (h.1) và (h.2) minh họa bổ đề bài T12/502.</figcaption>
</figure>

*Chứng minh.*

1) Gọi $L = AK \cap BC$ (h.1, h.2). Dễ thấy

$$\frac{LB}{LC} = \frac{S(AKB)}{S(AKC)} = \frac{S(AXB)}{S(AZC)} = \frac{AB \cdot XB}{AC \cdot ZC} = \frac{AB^2}{AC^2}.$$

Do đó $AL$ là đường đối trung của $\triangle ABC$. Vậy $A, S, K$ thẳng hàng.

2) Có hai trường hợp:
- *Trường hợp 1: $\widehat{A} < 90^\circ$ (h.1).*
  $$\frac{\overline{AS}}{\overline{AK}} = -\frac{AS}{AK} = -\frac{AS}{AB} \cdot \frac{AY}{AK} = -\frac{\sin\widehat{ABS}}{\sin\widehat{ASB}} \cdot \cos\widehat{YAK} = -\sin C \cdot \frac{\sin\widehat{BAS}}{\sin\widehat{ASB}} = -\sin C \cdot \frac{BS}{2R\sin C} = -\frac{1}{2}\tan\widehat{BOS} = -\frac{1}{2}\tan A.$$
- *Trường hợp 2: $\widehat{A} > 90^\circ$ (h.2).*
  $$\frac{\overline{AS}}{\overline{AK}} = \frac{AS}{AK} = \frac{\sin\widehat{ABS}}{\sin\widehat{ASB}} \cdot \cos\widehat{YAK} = \sin C \cdot \frac{\sin\widehat{BAS}}{\sin\widehat{ASB}} = \frac{1}{2}\tan\widehat{BOS} = \frac{1}{2}\tan(180^\circ - A) = -\frac{1}{2}\tan A.$$

**Trở lại bài toán T12 (h.3, h.4).** Gọi $W$ là giao điểm của $BD$ và $B'D'$. Có ba trường hợp xảy ra.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-10b-t12-502-tu-giac.svg' | relative_url }}" alt="Hình (h.3) và (h.4) bài T12/502">
<figcaption>Hình (h.3) và (h.4) giải bài T12/502.</figcaption>
</figure>

- *Trường hợp 1: $\widehat{B} = \widehat{D} = 90^\circ$ (h.3).* Dùng phép quay $Q^{90^\circ}$:
  $$Q^{90^\circ}\!\left(\overrightarrow{BB'} + \overrightarrow{DD'}\right) = Q^{90^\circ}\!\left(\overrightarrow{BM} + \overrightarrow{BQ} + \overrightarrow{DR} + \overrightarrow{DV}\right) = \overrightarrow{BA} + \overrightarrow{CB} + \overrightarrow{DC} + \overrightarrow{AD} = \overrightarrow{0}.$$
  Suy ra $\overrightarrow{BB'} + \overrightarrow{DD'} = \overrightarrow{0}$, nên $W$ là trung điểm chung của $BD$ và $B'D'$.
- *Trường hợp 2: $\widehat{B} > 90^\circ; \widehat{D} < 90^\circ$ (h.4).* Gọi $T$ là giao điểm của các tiếp tuyến với $(O)$ tại $A$ và $C$. Theo bổ đề, $B \in TB'$ và $D \in TD'$. Áp dụng định lí Menelaus cho $\triangle TB'D'$:
  $$1 = \frac{\overline{WB'}}{\overline{WD'}} \cdot \frac{\overline{DD'}}{\overline{DT}} \cdot \frac{\overline{BT}}{\overline{B'T}} = \frac{\overline{WB'}}{\overline{WD'}} \cdot \left(-\frac{2}{\tan D}\right) \cdot \left(-\frac{\tan B}{2}\right) = \frac{\overline{WB'}}{\overline{WD'}} \cdot \frac{\tan B}{\tan(180^\circ - B)} = -\frac{\overline{WB'}}{\overline{WD'}}.$$
  Do đó $W$ là trung điểm của $B'D'$, tức trung điểm của $B'D'$ thuộc $BD$.
- *Trường hợp 3: $\widehat{B} < 90^\circ; \widehat{D} > 90^\circ$.* Tương tự trường hợp 2. $\square$

*(Tuyên dương hai bạn ở Hà Nội và Phú Thọ tham gia giải bài toán khó này.)*

*NGUYỄN MINH HÀ*

## Bài L1/502

*Một con lắc lò xo gồm vật nặng có khối lượng $m = 200\text{ g}$ dao động điều hòa. Chọn gốc tọa độ $O$ tại vị trí cân bằng. Sự phụ thuộc của thế năng của con lắc theo thời gian được cho như trên đồ thị. Lấy $\pi^2 = 10$. Biên độ dao động của con lắc bằng bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-11-l1-502.svg' | relative_url }}" alt="Đồ thị thế năng bài L1/502">
<figcaption>Đồ thị $W_t(t)$ bài L1/502.</figcaption>
</figure>

**Hướng dẫn giải.** Tại $t = 0$: $W_t = \dfrac{kx^2}{2} = 0{,}01 \Rightarrow x = \pm\sqrt{\dfrac{0{,}02}{k}}$. Tại $t = \dfrac{1}{12}\text{ s}$: $W_t = \dfrac{kA^2}{2} = 0{,}04 \Rightarrow A = \sqrt{\dfrac{0{,}08}{k}}$. Ta có

$$\cos\alpha = \frac{\sqrt{\dfrac{0{,}02}{k}}}{\sqrt{\dfrac{0{,}08}{k}}} = \frac{1}{2} \Rightarrow \alpha = \frac{\pi}{3}.$$

Từ $t = 0$ đến $t = \dfrac{1}{12}\text{ s}$, góc quét được là $\alpha = \dfrac{\pi}{3} \Rightarrow \Delta t = \dfrac{\pi}{3} \cdot \dfrac{T}{2\pi} = \dfrac{T}{6} = \dfrac{1}{12} \Rightarrow T = 0{,}5\text{ s} \Rightarrow \omega = 4\pi\text{ (rad/s)}$. Suy ra

$$k = m\omega^2 = 0{,}2(4\pi)^2 = 32\text{ N/m} \Rightarrow A = \sqrt{\frac{0{,}08}{32}} = 0{,}05\text{ m} = 5\text{ cm}.$$

*(Chúc mừng ba bạn ở Ninh Bình, Thừa Thiên Huế, Hà Nội có lời giải đúng.)*

*ĐINH THỊ THÁI QUỲNH*

## Bài L2/502

*Đặt điện áp xoay chiều ổn định vào hai đầu đoạn mạch mắc nối tiếp theo thứ tự gồm cuộn cảm thuần $L$ có cảm kháng $Z_L$ thay đổi được, điện trở $R$ và tụ điện $C$. Hình bên là đồ thị biểu diễn sự phụ thuộc của điện áp hiệu dụng trên $L$, trên $C$, trên đoạn chứa $RL$ và trên đoạn chứa $RC$ theo $Z_L$. Đường biểu diễn sự phụ thuộc điện áp hiệu dụng trên đoạn chứa $RL$ theo $Z_L$ là đường nào?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-12-l2-502.svg' | relative_url }}" alt="Đồ thị điện áp bài L2/502">
<figcaption>Đồ thị $U_{RL}, U_L, U_C, U_{RC}$ theo $Z_L$ bài L2/502.</figcaption>
</figure>

**Lời giải.** Khi $Z_L = 0$ chỉ có $U_L = 0$ và $U_{RC}$ lớn nhất nên đường số (3) biểu diễn $U_L$, còn đường số (2) biểu diễn $U_{RC}$. Khi $Z_L$ tăng, đường $U_{RL}$ có cực đại nên đường số (4) là đường biểu diễn $U_{RL}$.

*NGUYỄN XUÂN QUANG*
