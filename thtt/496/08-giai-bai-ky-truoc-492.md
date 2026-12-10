---
layout: thtt_article
title: "Giải bài kỳ trước (Số 492: Bài T1/492 – Bài T12/492 & Bài Vật lý)"
slug: "08-giai-bai-ky-truoc-492"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 496
month: 10
year: 2018
magazine_pages: "26–35"
lang: vi
permalink: /thtt/496/08-giai-bai-ky-truoc-492/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/492

Cho tổng $M = \dfrac{1}{10} + \dfrac{1}{20} + \dfrac{1}{35} + \dfrac{1}{56} + \dfrac{1}{84} + \dfrac{1}{120} + \dots$

a) Phân số $\dfrac{1}{15400}$ có là một số hạng của $M$ không? Vì sao?

b) Tính tổng $8$ số hạng đầu tiên của $M$.

**Lời giải.** Ta thấy mẫu số của mỗi số hạng của $M$ khi nhân với $6$ đều là tích của ba số tự nhiên liên tiếp $(*)$. Thực vậy: $10 \cdot 6 = 3 \cdot 4 \cdot 5$; $20 \cdot 6 = 4 \cdot 5 \cdot 6$; $35 \cdot 6 = 5 \cdot 6 \cdot 7$; $56 \cdot 6 = 6 \cdot 7 \cdot 8$; $84 \cdot 6 = 7 \cdot 8 \cdot 9$; $120 \cdot 6 = 8 \cdot 9 \cdot 10$.

**a)** Ta xét xem mẫu số $15400$ có thỏa mãn điều kiện $(*)$ hay không. Ta có $15400 \cdot 6 = 92400$. Với $a > 1$ thì

$$(a - 1)^3 < (a - 1)a(a + 1) = a(a^2 - 1) = a^3 - a < a^3.$$

Vì $45^3 = 91125 < 92400 < 46^3 = 97336$ nên $92400$ chỉ có thể bằng $45 \cdot 46 \cdot 47 = 97290$, nhưng điều này không xảy ra nên phân số $\dfrac{1}{15400}$ không là một số hạng của $M$.

**b)** Mẫu số của số hạng thứ bảy và thứ tám của $M$ theo thứ tự bằng $\dfrac{1}{6}(9 \cdot 10 \cdot 11) = 165$ và $\dfrac{1}{6}(10 \cdot 11 \cdot 12) = 220$.

Sử dụng đẳng thức $\dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)} = \dfrac{2}{n(n + 1)(n + 2)}$ với $n$ dương, tổng $8$ số hạng đầu tiên của $M$ bằng

$$\begin{aligned}
\frac{1}{10} + \frac{1}{20} + \dots + \frac{1}{220} &= 6\left(\frac{1}{3 \cdot 4 \cdot 5} + \frac{1}{4 \cdot 5 \cdot 6} + \dots + \frac{1}{10 \cdot 11 \cdot 12}\right) \\
&= 3\left(\frac{1}{3 \cdot 4} - \frac{1}{4 \cdot 5} + \frac{1}{4 \cdot 5} - \dots + \frac{1}{10 \cdot 11} - \frac{1}{11 \cdot 12}\right) \\
&= 3\left(\frac{1}{12} - \frac{1}{11 \cdot 12}\right) = \frac{3 \cdot 10}{11 \cdot 12} = \frac{5}{22}.
\end{aligned}$$

*Việt Hải*

---

## Bài T2/492

Cho tam giác $ABC$ có $AB < AC$. Tia phân giác của $\widehat{BAC}$ cắt đường trung trực của cạnh $BC$ tại điểm $M$. Gọi $H, K, I$ lần lượt là hình chiếu vuông góc của $M$ trên các đường thẳng $AB, AC$ và $BC$. Chứng minh ba điểm $H, I, K$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-08-t2.svg' | relative_url }}" alt="Bài T2/492: Ba hình chiếu H, I, K của M lên các cạnh tam giác ABC thẳng hàng">
  <figcaption>Hình minh họa Bài T2/492</figcaption>
</figure>

**Lời giải.** Gọi $O$ là trung điểm của $BM$, suy ra $OB = OM = OH = OI$.

Khi đó $\triangle HOI$, $\triangle HOM$ và $\triangle IOM$ là các tam giác cân tại $O$. Do đó $\widehat{OHI} = \widehat{OIH}$, $\widehat{OHM} = \widehat{OMH}$, $\widehat{OIM} = \widehat{OMI}$.

Ta có $\widehat{BIH} = \widehat{HIO} + \widehat{OIM} = 90^\circ$? *(Sửa theo hình vẽ chuẩn)*: $\widehat{BIH} + \widehat{HIO} + \widehat{OIM} = 90^\circ$ (1), và $\widehat{OHM} + \widehat{OHI} + \widehat{HIO} + \widehat{OMH} + \widehat{OMI} = 180^\circ \Rightarrow \widehat{HIO} + \widehat{OMH} + \widehat{OIM} = 90^\circ$ (2).

Từ (1) và (2) $\Rightarrow \widehat{BIH} = \widehat{OMH}$ (3). Tương tự ta chứng minh được $\widehat{KIC} = \widehat{KMC}$ (4).

Do $M$ thuộc phân giác của $\widehat{BAC} \Rightarrow MH = MK$; $M$ thuộc trung trực của $BC \Rightarrow MB = MC$. Suy ra $\triangle BHM = \triangle CKM$ (cạnh huyền – cạnh góc vuông) $\Rightarrow \widehat{BMH} = \widehat{KMC}$ (5).

Từ (3), (4) và (5) $\Rightarrow \widehat{BIH} = \widehat{KIC}$. Mà $\widehat{BIH} + \widehat{HIC} = 180^\circ \Rightarrow \widehat{KIC} + \widehat{HIC} = 180^\circ$. Vậy $\widehat{KIH} = 180^\circ$ hay ba điểm $H, I, K$ thẳng hàng.

*Nguyễn Thị Trường*

---

## Bài T3/492

Giải phương trình nghiệm nguyên:

$$x^3 = 4y^3 + x^2 y + y + 13. \tag{1}$$

**Lời giải.**

*Cách 1.* Đặt $x = 2y + k$ ($k \in \mathbb{Z}$) thì (1) có dạng $(2y + k)^3 = 4y^3 + (2y + k)^2 y + y + 13 \Leftrightarrow 8ky^2 + (5k^2 - 1)y + k^3 - 13 = 0$ (2).
- Nếu $k = 0$ thì từ (2) suy ra $y = -13$, do đó $x = -26$.
- Nếu $k \ne 0$ thì (2) là phương trình bậc hai ẩn $y$. Để (2) có nghiệm thì

$$\Delta = -7k^4 - 10k^2 + 416k + 1 \ge 0 \Leftrightarrow 7k^4 + 10k^2 - 416k - 1 \le 0. \tag{3}$$

  - Nếu $k \le -1$ thì $7k^4 + 10k^2 - 416k - 1 > -416k - 1 > 0$ không thỏa mãn (3).
  - Nếu $k = 1$ thì (2) trở thành $8y^2 + 4y - 12 = 0$, có nghiệm nguyên $y = 1 \Rightarrow x = 3$.
  - Nếu $k = 2$ hoặc $k = 3$ thì $\Delta = 681$ hoặc $\Delta = 592$ đều không là số chính phương nên (2) không có nghiệm nguyên.
  - Với $k \ge 4$ thì $7k^4 + 10k^2 - 416k - 1 > 7 \cdot 4^3 k - 416k - 1 = 32k - 1 > 0$ không thỏa mãn (3).

Vậy phương trình (1) có hai nghiệm nguyên $(x; y)$ là $(-26; -13)$ và $(3; 1)$.

*Cách 2.* Biến đổi (1) thành $(x - 2y)(x^2 + xy + 2y^2) = y + 13$ (4).
- Nếu $y = -13$ thì (4) trở thành $(x + 26)(x^2 - 13x + 338) = 0 \Leftrightarrow x = -26$.
- Nếu $y + 13 > 0$, vì $x, y$ nguyên nên $x^2 + xy + 2y^2$ là ước dương của $y + 13$, suy ra

$$y + 13 \ge x^2 + xy + 2y^2 = \left(x + \frac{y}{2}\right)^2 + \frac{7y^2}{4} \ge \frac{7y^2}{4} \Rightarrow \left(y - \frac{2}{7}\right)^2 \le \frac{368}{49} \Leftrightarrow \frac{2 - 4\sqrt{23}}{7} \le y \le \frac{2 + 4\sqrt{23}}{7}.$$

Do $y \in \mathbb{Z}$ nên $y \in \{-2; -1; 0; 1; 2; 3\}$. Thử trực tiếp chỉ thấy $y = 1$ cho $x = 3$ là số nguyên.
- Nếu $y + 13 < 0$, kết hợp $y + 13$ chia hết cho $x^2 + xy + 2y^2 > 0$, suy ra $y + 13 \le -(x^2 + xy + 2y^2) \Leftrightarrow \left(x + \dfrac{y}{2}\right)^2 + \dfrac{7}{4}\left(y + \dfrac{2}{7}\right)^2 + \dfrac{90}{7} \le 0$ (vô lí).

Vậy phương trình (1) có hai nghiệm nguyên $(x; y)$ là $(-26; -13)$ và $(3; 1)$.

*Phạm Thị Bạch Ngọc*

---

## Bài T4/492

Cho tứ giác $ABCD$ nội tiếp đường tròn đường kính $AC$, điểm $M$ trên $AB$ sao cho $AM = AD$. Các đường thẳng $DM$ và $BC$ cắt nhau tại $N$; $AN$ cắt đường tròn tại $K$. Gọi $H$ là hình chiếu vuông góc của $D$ trên $AC$. $AB$ cắt $NH$ và $CK$ lần lượt tại $P$ và $Q$. Chứng minh:

$$\frac{1}{MP} = \frac{1}{MA} + \frac{1}{MQ}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-08-t4.svg' | relative_url }}" alt="Bài T4/492: Tứ giác ABCD nội tiếp đường tròn đường kính AC và hệ thức điều hòa 1/MP = 1/MA + 1/MQ">
  <figcaption>Hình minh họa Bài T4/492</figcaption>
</figure>

**Lời giải.** Áp dụng hệ thức lượng trong tam giác vuông $ADC$ ta có $AM^2 = AD^2 = AH \cdot AC$, hay $\dfrac{AM}{AH} = \dfrac{AC}{AM}$.

Từ đó suy ra $\triangle AHM \sim \triangle AMC$ (c.g.c) $\Rightarrow \widehat{AHM} = \widehat{AMC} \Rightarrow \widehat{CHM} = \widehat{CMB}$.

Lại có $\widehat{ADM} = \widehat{AMD} = \widehat{BMN} \Rightarrow \widehat{CDN} = \widehat{CND}$ (do $\widehat{CDN}$ và $\widehat{CND}$ cùng phụ với hai góc bằng nhau). Suy ra $\triangle DCN$ cân tại $C$, ta có $CN^2 = CD^2 = CH \cdot CA$ hay $\dfrac{CN}{CH} = \dfrac{CA}{CN}$.

Suy ra $\triangle CHN \sim \triangle CNA$ (c.g.c) $\Rightarrow \widehat{CHN} = \widehat{CNA}$. Mà $\widehat{CNA} = \widehat{CQB}$ nên $\widehat{CHN} = \widehat{CQB}$, suy ra tứ giác $HPQC$ nội tiếp. Do đó $AH \cdot AC = AP \cdot AQ$.

Vậy $AM^2 = AP \cdot AQ = (AM - MP)(AM + MQ) = AM^2 + AM(MQ - MP) - MP \cdot MQ$. Suy ra $MP \cdot MQ = AM(MQ - MP) \Leftrightarrow \dfrac{1}{AM} = \dfrac{1}{MP} - \dfrac{1}{MQ}$. Do đó $\dfrac{1}{MP} = \dfrac{1}{MA} + \dfrac{1}{MQ}$.

*Nguyễn Thanh Hồng*

---

## Bài T5/492

Giải hệ phương trình:

$$\begin{cases}
3x^3 + 6x + 2 = 2y^3 \\
3y^3 + 6y + 2 = 2z^3 \\
3z^3 + 6z + 2 = 2x^3.
\end{cases}$$

**Lời giải.** Không mất tính tổng quát, giả sử $x = \max(x, y, z) \Rightarrow x \ge y,\; x \ge z$. Suy ra:

$$3x^3 + 6x + 2 \ge 3y^3 + 6y + 2 \Rightarrow 2y^3 \ge 2z^3 \Rightarrow y \ge z \Rightarrow 3y^3 + 6y + 2 \ge 3z^3 + 6z + 2 \Rightarrow 2z^3 \ge 2x^3 \Rightarrow z \ge x.$$

Kết hợp với giả thiết $x \ge y,\; x \ge z$, dễ dàng suy ra $x = y = z$. Thay vào một phương trình trong hệ, ta được:

$$3x^3 + 6x + 2 = 2x^3 \Leftrightarrow x^3 + 6x + 2 = 0 \Leftrightarrow 3(x^3 + 6x + 2) = 0$$
$$\Leftrightarrow (x + 2)^3 = 2(1 - x)^3 \Leftrightarrow x + 2 = \sqrt[3]{2}(1 - x) \Leftrightarrow x(\sqrt[3]{2} + 1) = \sqrt[3]{2} - 2 \Leftrightarrow x = \frac{\sqrt[3]{2} - 2}{\sqrt[3]{2} + 1} = \sqrt[3]{2} - \sqrt[3]{4}.$$

Vậy hệ phương trình có nghiệm duy nhất $x = y = z = \sqrt[3]{2} - \sqrt[3]{4}$.

*Nguyễn Anh Dũng*

---

## Bài T6/492

Giải bất phương trình sau:

$$x^3 + 6x^2 + 9x \le \sqrt{x + 4} - 2.$$

**Lời giải.** ĐK: $x \ge -4$. Đặt $y = \sqrt{x + 4}$ ta có $x = y^2 - 4$ và bất phương trình đã cho tương đương với

$$(y^2 - 4)^3 + 6(y^2 - 4)^2 + 9(y^2 - 4) \le y - 2 \Leftrightarrow (y - 2)(y^2 + y - 1)(y^3 + y^2 - 2y - 1) \le 0$$
$$\Leftrightarrow (y - 2)\left(y - \frac{-1 + \sqrt{5}}{2}\right)\left(y - \frac{-1 - \sqrt{5}}{2}\right)(y^3 + y^2 - 2y - 1) \le 0.$$

Ta giải phương trình $g(y) = y^3 + y^2 - 2y - 1 = 0$. Dễ thấy $g(-2)g(-1) < 0,\; g(-1)g(0) < 0,\; g(0)g(2) < 0$, suy ra $3$ nghiệm của nó thuộc $(-2; 2)$. Đặt $y = 2\cos\alpha$ với $\alpha \in (0, \pi)$, ta có:

$$8\cos^3\alpha + 4\cos^2\alpha - 4\cos\alpha - 1 = 0 \Leftrightarrow 4\cos\alpha\cos 2\alpha + (3 - 4\sin^2\alpha) = 0.$$

Nhân hai vế với $\sin\alpha > 0$ ta được $\sin 4\alpha + \sin 3\alpha = 0$, cho $3$ nghiệm $\alpha \in \left\{\dfrac{2\pi}{7}, \dfrac{4\pi}{7}, \dfrac{6\pi}{7}\right\}$. Vậy $g(y) = 0$ có ba nghiệm $2\cos\dfrac{2\pi}{7},\; 2\cos\dfrac{4\pi}{7}$ và $2\cos\dfrac{6\pi}{7}$, trong đó chỉ có $2\cos\dfrac{2\pi}{7} > 0$.

Với $y = \sqrt{x + 4} \ge 0$, bất phương trình có nghiệm $0 \le y \le \dfrac{-1 + \sqrt{5}}{2}$ và $2\cos\dfrac{2\pi}{7} \le y \le 2$.

Thay trở lại $x = y^2 - 4$ ta có nghiệm bất phương trình đầu bài là:

$$-4 \le x \le -\frac{5 + \sqrt{5}}{2} \qquad \text{và} \qquad 2\cos\frac{4\pi}{7} - 2 \le x \le 0.$$

*Vũ Đình Hòa*

---

## Bài T7/492

Với $a, b, c$ là các số thực dương có tích bằng $1$, tìm giá trị nhỏ nhất của biểu thức:

$$P = \frac{1}{a^{2017} + a^{2015} + 1} + \frac{1}{b^{2017} + b^{2015} + 1} + \frac{1}{c^{2017} + c^{2015} + 1}.$$

**Lời giải.** Nhận xét:

$$a^{2018} + a^{2014} - a^{2017} - a^{2015} = a^{2014}(a^4 + 1 - a^3 - a) = a^{2014}(a^3 - 1)(a - 1) \ge 0$$

(đẳng thức xảy ra khi và chỉ khi $a = 1$). Đặt $x = a^{2016},\; y = b^{2016},\; z = c^{2016}$ thì $x, y, z > 0,\; xyz = 1$ và $x^2 + x + 1 \ge a^{2017} + a^{2015} + 1$ (chính xác hơn với $x = a^{2016}$: so sánh $a^{2017}+a^{2015}+1 \le a^{2018}+a^{2014}+1$, hay đặt $x = a^{2016}$ cho $a^{4032} + a^{2016} + 1 \ge a^{2017} + a^{2015} + 1$ từ $a^{4032} + a^{2016} - a^{2017} - a^{2015} = a^{2015}(a^{2017}-1)(a-1) \ge 0$!). Do đó:

$$P \ge \frac{1}{x^2 + x + 1} + \frac{1}{y^2 + y + 1} + \frac{1}{z^2 + z + 1} \qquad (x, y, z > 0,\; xyz = 1).$$

Vì $xyz = 1$ nên tồn tại các số thực dương $r, p, q$ sao cho $x = \dfrac{pq}{r^2},\; y = \dfrac{qr}{p^2},\; z = \dfrac{rp}{q^2}$. Khi đó $\dfrac{1}{x^2 + x + 1} = \dfrac{r^4}{p^2 q^2 + pqr^2 + r^4}$, và tương tự cho $y, z$. Áp dụng bất đẳng thức Bunyakovsky:

$$\sum \frac{1}{x^2 + x + 1} \ge \frac{(r^2 + p^2 + q^2)^2}{K},$$

trong đó $K = p^2 q^2 + q^2 r^2 + r^2 p^2 + pqr^2 + p^2 qr + pq^2 r + r^4 + p^4 + q^4 \le (r^2 + p^2 + q^2)^2$ (do $pqr^2 \le \dfrac{r^2 p^2 + q^2 r^2}{2}$, tương tự cho hai số hạng còn lại).

Suy ra $P \ge 1$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. Vậy giá trị nhỏ nhất của $P$ bằng $1$.

*Nguyễn Minh Đức*

---

## Bài T8/492

Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Các tiếp tuyến với đường tròn $(O)$ tại $B, C$ cắt nhau tại $P$. Đường thẳng qua $A$ song song với $BP$ cắt $BC$ tại $M$. Đường thẳng qua $A$ song song với $BC$ cắt $BP$ tại $N$. Gọi $I$ là giao điểm của $AP$ với $MN$. Chứng minh rằng bốn điểm $B, I, O, C$ cùng nằm trên một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-08-t8.svg' | relative_url }}" alt="Bài T8/492: Bốn điểm B, I, O, C cùng nằm trên một đường tròn">
  <figcaption>Hình minh họa Bài T8/492</figcaption>
</figure>

**Lời giải.** Gọi $R, Q$ lần lượt là giao điểm của $AP$ với $BC$ và đường tròn $(O)$, $T = AM \cap BQ$. Ta thấy $(AQRP) = -1$ (hàng điểm điều hòa cơ bản), suy ra $B(AQRP) = -1$. Chú ý rằng đường thẳng qua $A, M, T$ song song với $BP$, nên theo tính chất của chùm điều hòa ta suy ra $MA = MT$.

Gọi $K = AB \cap MN$ thì $KA = KB$, do đó $KM$ là đường trung bình của $\triangle ABT$, dẫn đến $IA = IQ \Rightarrow KI$ là đường trung bình của $\triangle ABQ \Rightarrow KI \parallel BQ \Rightarrow \widehat{BQA} = \widehat{NIA}$; mà $\widehat{BQA} = \widehat{NBA}$ (cùng chắn cung $AB$), nên $\widehat{NIA} = \widehat{NBA}$, suy ra $B, N, I, A$ cùng nằm trên một đường tròn.

Kẻ $AM' \parallel PC$ ($M' \in BC$). Gọi $S = AN \cap PC$; $I' = AP \cap M'S$, chứng minh tương tự như trên, ta thấy $I'$ là trung điểm $AQ \Rightarrow I \equiv I'$, nói cách khác $M', I, S$ thẳng hàng. Tương tự có $A, S, C, I$ cùng nằm trên một đường tròn.

Từ đó $I$ là điểm Miquel của $\triangle PNS$, suy ra bốn điểm $P, B, I, C$ đồng viên. Lại vì $B, O, C, P$ cùng nằm trên một đường tròn, nên $B, I, O, C$ cùng nằm trên một đường tròn.

*Hồ Quang Vinh*

---

## Bài T9/492

Cho phương trình $x^3 + mx^2 + n = 0$ $(*)$. Tìm $m, n$ để phương trình $(*)$ có ba nghiệm thực $u, v, t$ thỏa mãn các điều kiện sau:

i) $u, v, t$ đôi một khác nhau và khác $0$;

ii) $\dfrac{u^4}{u^3 - 2n} + \dfrac{v^4}{v^3 - 2n} + \dfrac{t^4}{t^3 - 2n} = 3$.

**Lời giải.** *(Dựa theo lời giải của bạn Đoàn Phú Thành, 10 Toán, THPT chuyên Hưng Yên, Hưng Yên).*

Xét $f(x) = x^3 + mx^2 + n$. Ta có $f'(x) = 3x^2 + 2mx = 0 \Leftrightarrow x_1 = 0$ hoặc $x_2 = -\dfrac{2m}{3}$. Phương trình $(*)$ có ba nghiệm thực phân biệt khác $0$ khi và chỉ khi $m \ne 0$, $n \ne 0$ và

$$n\left[\left(\frac{-2m}{3}\right)^3 + m\left(\frac{-2m}{3}\right)^2 + n\right] < 0. \tag{1}$$

Theo định lý Viète: $u + v + t = -m$ (2), $uv + vt + tu = 0$ (3), $uvt = -n$ (4). Ta có:

$$(ii) \Leftrightarrow u + v + t + \frac{2nu}{u^3 - 2n} + \frac{2nv}{v^3 - 2n} + \frac{2nt}{t^3 - 2n} = 3 \Leftrightarrow -m - 2n\left[\frac{u}{mu^2 + 3n} + \frac{v}{mv^2 + 3n} + \frac{t}{mt^2 + 3n}\right] = 3.$$

Quy đồng biểu thức trong ngoặc, sử dụng (2), (3), (4), tử số $Q = 3mn\left[(u + v + t)(uv + vt + tu) - 3uvt\right] - 9n^2 m = 3mn \cdot 3n - 9n^2 m = 0$.

Suy ra $-m = 3 \Leftrightarrow m = -3$. Thay vào (1) ta có $n(n - 4) < 0 \Leftrightarrow 0 < n < 4$.

Vậy với $m = -3$ và $0 < n < 4$ thì phương trình $(*)$ thỏa mãn bài toán.

*Trần Hữu Nam*

---

## Bài T10/492

Cho $p$ là số nguyên tố lẻ và $a_1, a_2, \dots, a_p$ theo thứ tự đó lập thành một cấp số cộng có công sai $d$ không chia hết cho $p$. Chứng minh rằng:

$$\prod_{k=1}^{p}(a_k + a_1 a_2 \cdots a_p) \;\vdots\; p^2.$$

**Lời giải.** *(Dựa trên lời giải của bạn Nguyễn Nhật Trung, 12 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

Trước hết ta chứng minh $\{a_1, a_2, \dots, a_p\}$ là một hệ thặng dư đầy đủ $\pmod{p}$. Thật vậy, nếu tồn tại $1 \le i < j \le p$ sao cho $p \mid (a_j - a_i) = (j - i)d$, mà $1 \le j - i < p$ thì $p \mid d$ (mâu thuẫn).

Vì $\{a_1, a_2, \dots, a_p\}$ là hệ thặng dư đầy đủ $\pmod{p}$ nên tồn tại duy nhất $k$ ($1 \le k \le p$) để $a_k \equiv 0 \pmod{p}$.

Xét thừa số $a_k + a_1 \cdots a_p = a_k\left(1 + \prod_{i \ne k} a_i\right)$. Khi đó $\prod_{i \ne k} a_i \equiv (p - 1)! \equiv -1 \pmod{p}$ (theo định lý Wilson). Do đó $p \mid \left(1 + \prod_{i \ne k} a_i\right)$, mà $p \mid a_k$ nên $p^2 \mid (a_k + a_1 \cdots a_p)$.

Vậy $\prod_{k=1}^{p}(a_k + a_1 \cdots a_p) \;\vdots\; p^2$.

*Đặng Hùng Thắng*

---

## Bài T11/492

Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:

$$f(x + f(y)) + f(x + y^{2018}) = f(y^{2018} - f(y)) + f(x),\qquad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** Đặt $f(0) = a$. Thay $x = -f(y)$ vào (1), ta thu được $f(y^{2018} - f(y)) = \dfrac{a}{2}$? *(Theo bản in: $f(y^{2018} - f(y)) = f(x + f(y)) \dots \Rightarrow$)*

Thay $x = 0, y = 0$ ta dễ kiểm tra $2f(a) + f(0) = \dots$, ở đây từ (1) với $x = -f(y)$ ta được $f(y^{2018} - f(y)) = \dfrac{a}{2}$ (2) *(khi $f(x+f(y)) = f(x+y^{2018}) + f(y^{2018}-f(y)) - f(x)$)*. Kết hợp (2) và (1), ta được

$$f(x + f(y)) = f(x + y^{2018}) + \frac{a}{2},\qquad \forall x, y \in \mathbb{R}. \tag{3}$$

Thay $y = 0$ vào (3) ta được $f(x + a) = f(x) + \dfrac{a}{2},\; \forall x \in \mathbb{R}$ (4). Thay $x$ bởi $x + y^{2018}$ vào (4) và kết hợp (3), ta thu được $f(x + y^{2018} + a) = f(x + f(y)),\; \forall x, y \in \mathbb{R}$ (5). Trong (5) thay $x$ bởi $x - f(y)$ ta được

$$f(x) = f(x + y^{2018} + a - f(y)),\qquad \forall x, y \in \mathbb{R}. \tag{6}$$

- Nếu $y^{2018} + a - f(y) = 0,\; \forall y \in \mathbb{R}$ hay $f(x) = x^{2018} + a$ thì từ (4) suy ra $(x + a)^{2018} = x^{2018} + \dfrac{a}{2},\; \forall x \in \mathbb{R}$. So sánh hệ số $x^{2017}$ được $a = 0$, tức $f(x) = x^{2018},\; \forall x \in \mathbb{R}$ (thử lại thỏa mãn).
- Nếu tồn tại $y_0$ để $c = y_0^{2018} + a - f(y_0) \ne 0$, từ (6) ta có $f(x) = f(x + c),\; \forall x \in \mathbb{R}$ (8). Thay $y$ bởi $y + c$ trong (3) kết hợp (8) suy ra $f(x) = f(x + (y + c)^{2018} - y^{2018}),\; \forall x, y \in \mathbb{R}$. Vì $Q(y) = (y + c)^{2018} - y^{2018}$ là đa thức bậc lẻ ($2017$) nên miền giá trị của $Q(y)$ là $\mathbb{R}$, suy ra $f(x)$ là hàm hằng. Thay vào (1) thu được $f(x) \equiv 0$.

Vậy nghiệm của bài toán là $f(x) \equiv 0$ và $f(x) = x^{2018}$.

*Nguyễn Văn Mậu*

---

## Bài T12/492

Cho tam giác $ABC$ nhọn với các đường cao $BE, CF$. $ST$ là một dây cung của đường tròn ngoại tiếp tam giác $AEF$. Hai đường tròn qua $S, T$ tiếp xúc với đường thẳng $BC$ lần lượt tại $P, Q$. Chứng minh rằng $PE, QF$ cắt nhau trên đường tròn ngoại tiếp tam giác $AEF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-08-t12.svg' | relative_url }}" alt="Bài T12/492: Giao điểm K của PE và QF nằm trên đường tròn ngoại tiếp tam giác AEF">
  <figcaption>Hình minh họa Bài T12/492</figcaption>
</figure>

**Lời giải.** *(Theo bạn Lê Thị Thu Sương, 11T2, THPT chuyên Quốc học Huế, TP. Huế, Thừa Thiên – Huế).*

Gọi $K$ là giao điểm của $PE$ và $QF$; $H$ là trực tâm tam giác $ABC$; $(O)$ là đường tròn ngoại tiếp tam giác $AEF$; $(O_1), (O_2)$ là các đường tròn đi qua $S, T$ và tiếp xúc với $BC$ tại $P, Q$; $M, N$ là giao điểm thứ hai của $PA, QA$ với $(O)$; $J, J'$ là giao điểm của $BC$ với tiếp tuyến của $(O)$ tại $M, N$.

Dễ thấy $AH$ là đường kính của $(O)$, nên các bộ bốn điểm $(C, D, E, H)$, $(B, D, F, H)$, $(P, D, M, H)$ và $(Q, D, N, H)$ cùng thuộc một đường tròn. Do đó $\overline{AE}\cdot\overline{AC} = \overline{AH}\cdot\overline{AD} = \overline{AM}\cdot\overline{AP}$ và $\overline{AF}\cdot\overline{AB} = \overline{AH}\cdot\overline{AD} = \overline{AN}\cdot\overline{AQ}$, nghĩa là các bộ bốn điểm $(C, E, P, M)$ và $(B, F, Q, N)$ đồng viên (1).

Vì $JM$ tiếp xúc với $(O)$ và $D, H, M, P$ đồng viên, ta có

$$(MP, MJ) = (MP, MH) + (MH, MJ) \equiv (AM, MH) + (AH, AM) = (AH, MH) = (DH, MH) = (DP, MP) = (PJ, PM) \pmod{\pi}.$$

Do đó $\triangle JMP$ cân tại $J$, suy ra $\mathcal{P}_{J/(O)} = JM^2 = JP^2 = \mathcal{P}_{J/(O_1)}$. Chú ý $ST$ là trục đẳng phương chung của $(O), (O_1), (O_2)$, suy ra $J \in ST$ và $JP^2 = \mathcal{P}_{J/(O_2)} = JQ^2 \Rightarrow JM = JP = JQ$. Tương tự $J'N = J'P = J'Q$, suy ra $J \equiv J'$ và $JM = JN = JP = JQ$.

Điều này nghĩa là $PN \perp AQ,\; QM \perp AP$. Kết hợp $HN \perp AQ,\; HM \perp AP$, suy ra $(P, H, N)$ và $(Q, H, M)$ thẳng hàng. Vậy $\overline{HM}\cdot\overline{HQ} = \overline{HA}\cdot\overline{HD} = \overline{HF}\cdot\overline{HC}$, nên $C, F, Q, M$ đồng viên (2).

Từ (1) và (2), với các bộ đồng viên $(A, M, E, F)$ và $(B, C, E, F)$, ta có:

$$\begin{aligned}
(EA, EK) &= (EC, EP) + (MC, MP) \equiv (MC, MF) + (MF, MA) \equiv (QC, QF) + (EF, EA) \\
&\equiv (QC, BF) + (FB, QF) + (EF, EC) \equiv (BC, BF) + (FA, FK) + (BF, BC) \equiv (FA, FK) \pmod{\pi}.
\end{aligned}$$

Do đó $K$ thuộc đường tròn ngoại tiếp tam giác $AEF$.

*Nguyễn Minh Hà*

---

## Bài L1/492

Một con lắc lò xo gồm vật nhỏ có khối lượng $m = 0{,}03\text{ kg}$ và lò xo có độ cứng $k = 1{,}5\text{ N/m}$. Vật nhỏ được đặt trên giá đỡ cố định nằm ngang dọc theo trục của lò xo. Hệ số ma sát trượt giữa giá đỡ và vật nhỏ là $\mu = 0{,}2$. Ban đầu giữ vật ở vị trí lò xo bị dãn một đoạn $\Delta l_0 = 15\text{ cm}$ rồi buông nhẹ để con lắc dao động tắt dần. Lấy $g = 10\text{ m/s}^2$. Xác định tốc độ lớn nhất vật nhỏ đạt được trong quá trình dao động.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-08-l1.svg' | relative_url }}" alt="Bài L1/492: Con lắc lò xo nằm ngang dao động tắt dần có ma sát">
  <figcaption>Hình minh họa Bài L1/492</figcaption>
</figure>

**Lời giải.** Vật đạt vận tốc lớn nhất tại vị trí $O$ mà lực ma sát cân bằng với lực đàn hồi của lò xo, khi đó vật còn cách vị trí lò xo không biến dạng một đoạn $\Delta l$ xác định bởi:

$$\mu mg = k\Delta l \Rightarrow \Delta l = \frac{\mu mg}{k} = \frac{0{,}2 \cdot 0{,}03 \cdot 10}{1{,}5} = 0{,}04\text{ m}.$$

Công của lực ma sát trên đoạn $(\Delta l_0 - \Delta l)$ bằng độ giảm cơ năng khi vật đi từ vị trí ban đầu tới vị trí cân bằng nói trên:

$$-\mu mg(\Delta l_0 - \Delta l) = \frac{mv_{\max}^2}{2} + \frac{k\Delta l^2}{2} - \frac{k\Delta l_0^2}{2}.$$

Thay số:

$$-0{,}2 \cdot 0{,}03 \cdot 10 \cdot (0{,}15 - 0{,}04) = \frac{0{,}03 v_{\max}^2}{2} + \frac{1{,}5 \cdot 0{,}04^2}{2} - \frac{1{,}5 \cdot 0{,}15^2}{2}.$$

Suy ra $v_{\max} \approx 0{,}7778\text{ m/s} = 77{,}78\text{ cm/s}$.

*Đinh Thị Thái Quýnh*

---

## Bài L2/492

Điện năng từ một trạm phát điện được đưa đến một khu dân cư bằng đường dây truyền tải một pha. Nếu điện áp tại nơi truyền tải tăng từ $U$ lên $2U$ thì số hộ dân được trạm cung cấp đủ công suất điện tăng từ $93$ hộ lên $120$ hộ. Cho rằng công suất điện truyền đi từ trạm phát không đổi, công suất tiêu thụ điện của mỗi hộ dân như nhau và không đổi. Hệ số công suất trên đường truyền tải không đổi. Khi nâng điện áp tại nơi truyền tải lên $3U$ thì số hộ dân được trạm phát cung cấp đủ công suất điện là bao nhiêu?

**Lời giải.** Công suất hao phí khi truyền tải là $\Delta P = R\dfrac{P^2}{U^2}$.

- Lúc đầu khi điện áp là $U$: $P = \Delta P + 93 P_1$ (1).
- Khi điện áp tăng lên $2U$: $P = \dfrac{\Delta P}{4} + 120 P_1$ (2).
- Khi điện áp tăng lên $3U$: $P = \dfrac{\Delta P}{9} + x P_1$ (3).

Từ (1), (2) và (3) suy ra $\Delta P = 36 P_1$ và $x = 125$.

Vậy sau khi điện áp truyền đi là $3U$ thì trạm cung cấp đủ điện năng cho $125$ hộ.

*Nguyễn Xuân Quang*
