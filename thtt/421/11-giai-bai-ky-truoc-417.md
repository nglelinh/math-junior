---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 417)"
slug: "11-giai-bai-ky-truoc-417"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 421
month: "07"
year: 2012
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/421/11-giai-bai-ky-truoc-417/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/417

*So sánh hai số $A = 2^{3100}$ và $B = 3^{2100}$.*

**Lời giải.** Viết $A = (2^{31})^{100}$ và $B = (3^{21})^{100}$, ta chỉ cần so sánh $C = 2^{31}$ và $D = 3^{21}$. Ta có

$$C = 2^{31} = 2 \cdot 2^{30} = 2 \cdot (2^3)^{10} = 2 \cdot 8^{10}, \qquad D = 3^{21} = 3 \cdot 3^{20} = 3 \cdot (3^2)^{10} = 3 \cdot 9^{10}.$$

Vì $2 < 3$ và $8^{10} < 9^{10}$ nên $C < D$, suy ra $(2^{31})^{100} < (3^{21})^{100}$, hay $A < B$. $\blacksquare$

*Nhận xét.* Có thể so sánh qua số trung gian: $2^{3100} < 2^{3150} = 8^{1050} < 9^{1050} = 3^{2100}$. *(Nhiều bạn học sinh lớp 6 đến từ Phú Thọ, Thái Nguyên, Vĩnh Phúc, Hà Nội, Hà Nam, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Ngãi và Tiền Giang có lời giải đúng, trình bày tốt — Việt Hải.)*

## Bài T2/417

*Cho $\triangle ABC$ cân tại $A$, trung tuyến $BM$. Trên cạnh $BC$ lấy điểm $N$ sao cho $\widehat{CAN} = \widehat{ABM}$. Chứng minh $CM \ge CN$.*

**Lời giải.** *Bổ đề:* Trong $\triangle ABC$ có trung tuyến $AM$, nếu $AB < AC$ thì $\widehat{BAM} > \widehat{CAM}$ *(bạn đọc tự chứng minh)*.

Xét ba trường hợp:

- **Trường hợp 1:** $\widehat{BAC} = 60^\circ$. Khi đó $\triangle ABC$ đều nên $\widehat{CAN} = \widehat{ABM} = 30^\circ$, suy ra $AN$ là trung tuyến và $CM = CN$.
- **Trường hợp 2:** $\widehat{BAC} > 60^\circ$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-t2-417-h1.svg' | relative_url }}" alt="Hình 1 — Bài T2/417 trường hợp góc BAC > 60 độ">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $\widehat{C} < 60^\circ$ nên $BC > BA$, theo bổ đề có $\widehat{B}_1 > \widehat{B}_2$. Trên tia $BM$ lấy $D$ sao cho $BD = AN$. Ta có $\triangle ABD = \triangle CAN$ (c.g.c) $\Rightarrow \widehat{BAD} = \widehat{C} < \widehat{BAC}$, nên $D$ nằm giữa $B$ và $M$, đồng thời $AD = CN$. Trong $\triangle ADM$:

$$\widehat{ADM} = \widehat{A}_2 + \widehat{B}_1 > \widehat{C} + \widehat{B}_2 = \widehat{AMD} \Rightarrow AM > AD \Rightarrow CM > CN$$

(do $AM = CM$ và $AD = CN$).

- **Trường hợp 3:** $\widehat{BAC} < 60^\circ$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-t2-417-h2.svg' | relative_url }}" alt="Hình 2 — Bài T2/417 trường hợp góc BAC < 60 độ">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó $\widehat{C} > 60^\circ$, nên $BC < BA$ và $\widehat{B}_1 < \widehat{B}_2$. Trên tia $BM$ lấy $D$ sao cho $BD = AN$. Tương tự $\triangle ABD = \triangle CAN$ (c.g.c) $\Rightarrow \widehat{BAD} = \widehat{C} > \widehat{BAC}$, nên $M$ nằm giữa $B$ và $D$, và $AD = CN$. Trong $\triangle AMD$:

$$\widehat{ADM} = 180^\circ - (\widehat{DAB} + \widehat{B}_1) > 180^\circ - (\widehat{C} + \widehat{B}_2) = \widehat{BMC} = \widehat{AMD} \Rightarrow AM > AD \Rightarrow CM > CN.$$

Vậy trong mọi trường hợp ta đều có $CM \ge CN$. $\blacksquare$

*Nhận xét.* Cần xét đủ cả ba trường hợp. *(Các bạn đến từ Thanh Hóa và Quảng Ngãi có lời giải tốt — Nguyễn Xuân Bình.)*

## Bài T3/417

*Cho các số thực $a, b, c$ thỏa mãn*

$$\begin{cases} |a + b + c| \le 1 \\ |a - b + c| \le 1 \\ |4a + 2b + c| \le 8 \\ |4a - 2b + c| \le 8. \end{cases}$$

*Chứng minh $|a| + 3|b| + |c| \le 7$.*

**Lời giải.** Xét dấu của $(a + c)b$:
- Nếu $(a + c)b \ge 0$ thì $|a + b + c| = |a + c| + |b| \le 1$.
- Nếu $(a + c)b < 0$ thì $|a - b + c| = |a + c| + |-b| = |a + c| + |b| \le 1$.

Vậy luôn có $|a + c| + |b| \le 1$ (1). Tương tự, từ hai bất đẳng thức sau ta thu được $|4a + c| + 2|b| \le 8$ (2).

Cộng (1) và (2) theo vế:

$$9 \ge 3|b| + |4a + c| + |a + c| \ge 3|b| + |4a + c - a - c| = 3|b| + 3|a| \Leftrightarrow |a| + |b| \le 3. \qquad (3)$$

Nhân (1) với $4$ rồi cộng với (2):

$$12 \ge 6|b| + |4a + 4c| + |4a + c| \ge 6|b| + |4a + 4c - 4a - c| = 6|b| + 3|c| \Leftrightarrow 2|b| + |c| \le 4. \qquad (4)$$

Cộng (3) và (4) theo vế suy ra $|a| + 3|b| + |c| \le 7$. Đẳng thức xảy ra chẳng hạn khi $a = -3,\; b = 0,\; c = 4$. $\blacksquare$

*Nhận xét.* Nếu $a, b, c > 0$ thì bài toán trở nên rất đơn giản vì $|a| + 3|b| + |c| < 5 < 7$. Bạn Nguyễn Chí Tùng (9A10, THCS Giảng Võ, Hà Nội) có lời giải tốt nhất *(Trần Hữu Nam)*.

## Bài T4/417

*Giải phương trình* $(x - 2)(x^2 + 6x - 11)^2 = (5x^2 - 10x + 1)^2$.

**Lời giải.** *(Theo đa số các bạn)* Đặt $y = x - 2 \Rightarrow x = y + 2$. Ta có

$$x^2 + 6x - 11 = (y + 2)^2 + 6(y + 2) - 11 = y^2 + 10y + 5,$$

$$5x^2 - 10x + 1 = 5(y + 2)^2 - 10(y + 2) + 1 = 5y^2 + 10y + 1.$$

Phương trình trở thành

$$\begin{aligned}
y(y^2 + 10y + 5)^2 &= (5y^2 + 10y + 1)^2 \\
\Leftrightarrow y^5 + 20y^4 + 110y^3 + 100y^2 + 25y &= 25y^4 + 100y^3 + 110y^2 + 20y + 1 \\
\Leftrightarrow y^5 - 5y^4 + 10y^3 - 10y^2 + 5y - 1 &= 0 \\
\Leftrightarrow (y - 1)^5 &= 0 \Leftrightarrow y = 1 \Leftrightarrow x = 3.
\end{aligned}$$

Vậy phương trình có nghiệm duy nhất $x = 3$. $\blacksquare$

*(Nhiều bạn học sinh đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Phú Thọ, Thái Nguyên, Nghệ An, Hà Tĩnh, Thanh Hóa, TP. Hồ Chí Minh và Quảng Ngãi có lời giải tốt — Phạm Thị Bạch Ngọc.)*

## Bài T5/417

*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Gọi $I, J$ lần lượt là tâm đường tròn nội tiếp $\triangle HAB$ và $\triangle HAC$. Đường thẳng $IJ$ cắt $AB, AC$ tại $M, N$. Gọi $X, Y$ lần lượt là giao điểm của $HI$ với $AB$ và $HJ$ với $AC$; $BY, CX$ cắt $MN$ tương ứng tại $P, Q$. Chứng minh $\dfrac{AI}{AJ} = \dfrac{HQ}{HP}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-t5-417.svg' | relative_url }}" alt="Hình vẽ — Bài T5/417">
</figure>

- Trước hết chứng minh $AM = AN = AH$. Lấy $M' \in AB,\; N' \in AC$ sao cho $AM' = AN' = AH$, suy ra $\triangle AM'N'$ vuông cân tại $A$ nên $\widehat{AM'N'} = \widehat{AN'M'} = 45^\circ$. Các tia phân giác góc $\widehat{BAH}, \widehat{CAH}$ cắt $M'N'$ tại $I', J'$. Từ $\triangle AI'M' = \triangle AI'H$ (c.g.c) có $\widehat{AHI'} = \widehat{AM'I'} = 45^\circ$, suy ra $I'$ là tâm nội tiếp $\triangle AHB$, tức $I' \equiv I$. Tương tự $J' \equiv J$, kéo theo $M' \equiv M,\; N' \equiv N$ và

$$AM = AN = AH \Rightarrow \widehat{AMN} = \widehat{ANM} = 45^\circ. \qquad (1)$$

- Do $\widehat{XAY} = \widehat{XHY} = 90^\circ$ nên tứ giác $AXHY$ nội tiếp, suy ra $\widehat{AXY} = \widehat{AHY} = 45^\circ$ (2). Từ (1) và (2) có $\widehat{AXY} = \widehat{AMN} \Rightarrow XY \parallel MN$.
- Đặt $K = AH \cap MN$. Vì $\widehat{XMI} = \widehat{IHK} = 45^\circ$, $IM = IH$ và $\widehat{MIX} = \widehat{HIK}$ nên $\triangle MXI = \triangle HKI \Rightarrow MX = HK$, do đó $AX = AK$. Vì $AI$ là phân giác $\widehat{XAK}$ nên $XK \perp AI$ (3).
- Lại có $\widehat{BAH} = \widehat{ACH} \Rightarrow \widehat{A}_1 = \widehat{C}_1$; mà $\widehat{A}_1 + \widehat{IAC} = 90^\circ \Rightarrow \widehat{C}_1 + \widehat{IAC} = 90^\circ$, suy ra $CJ \perp AI$ (4).
- Từ (3) và (4) có $CJ \parallel XK$, kết hợp $XY \parallel MN$ thu được

$$\frac{KQ}{QJ} = \frac{XQ}{QC} = \frac{YN}{NC}. \qquad (5)$$

- Vì $\widehat{JHC} = \widehat{JNY} = 45^\circ$ nên tứ giác $HJNC$ nội tiếp, suy ra $\widehat{HCN} = 180^\circ - \widehat{HJN}$. Do $\widehat{KHJ} = \widehat{YHC} = 45^\circ$ và $\widehat{HJK} = 180^\circ - \widehat{HJN} = \widehat{HCY}$ nên $\triangle KHJ \sim \triangle YHC$. Kết hợp (5) suy ra $\widehat{KHQ} = \widehat{YHN} = \widehat{JHN} = \widehat{JCN} = \dfrac{\widehat{BAH}}{2} = \widehat{IAH}$.
- Do đó $AI \parallel HQ \Rightarrow \dfrac{AI}{HQ} = \dfrac{AK}{KH}$ (6). Tương tự $HP \parallel AJ \Rightarrow \dfrac{AJ}{HP} = \dfrac{AK}{KH}$ (7). Từ (6) và (7) suy ra $\dfrac{AI}{AJ} = \dfrac{HQ}{HP}$. $\blacksquare$

*Nhận xét.* Do sơ suất in ấn, đề bài ở số 417 đã in nhầm thành $\dfrac{AI}{AJ} = \dfrac{HP}{HQ}$; Tòa soạn xin lỗi bạn đọc *(Nguyễn Thị Thanh)*.

## Bài T6/417

*Cho các số thực $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 3$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $P = (x + 2)(y + 2)(z + 2)$.*

**Lời giải.** Từ $x^2 + y^2 + z^2 = 3$ có $|x|, |y|, |z| \le \sqrt{3}$ và $(x + y + z)^2 \le 3(x^2 + y^2 + z^2) = 9 \Rightarrow -3 \le x + y + z \le 3$. Theo BĐT Cauchy:

$$P \le \left(\frac{x + y + z + 6}{3}\right)^3 \le 27.$$

Vậy $\max P = 27$ khi $x = y = z = 1$.

Để tìm giá trị nhỏ nhất, nhận thấy $P$ nhỏ nhất khi $x, y, z \le 0$. Không mất tính tổng quát, giả sử $x \le y \le z \le 0$; khi đó $z \in [-1; 0]$ và

$$P = (x + 2)(y + 2)(z + 2) = \frac{1}{2}\bigl((x + y + 2)^2 + z^2 + 1\bigr)(z + 2) \ge \frac{1}{2}(z^2 + 1)(z + 2).$$

Xét $f(z) = \dfrac{1}{2}(z^2 + 1)(z + 2)$ trên $[-1; 0]$, ta có $f'(z) = \dfrac{1}{2}(3z + 1)(z + 1) = 0 \Leftrightarrow z = -\dfrac{1}{3}$ hoặc $z = -1$. Lập bảng biến thiên trên $[-1; 0]$ thu được $\min_{[-1;0]} f(z) = f\left(-\dfrac{1}{3}\right) = \dfrac{25}{27}$.

Vậy $\min P = \dfrac{25}{27}$, đạt được chẳng hạn khi $x = z = -\dfrac{1}{3},\; y = -\dfrac{5}{3}$. $\blacksquare$

*(Nhiều bạn học sinh đến từ Lào Cai, Vĩnh Phúc, Hải Dương, Hà Tĩnh, Thừa Thiên – Huế, Đồng Tháp, Đồng Nai, Cần Thơ và Quảng Ngãi có lời giải tốt — Nguyễn Thanh Hồng.)*

## Bài T7/417

*Cho $\triangle ABC$ có các trung tuyến $m_a, m_b, m_c$, các phân giác trong $l_a, l_b, l_c$ và nửa chu vi $p$. Chứng minh $m_a + m_b + m_c + l_a + l_b + l_c \le 2\sqrt{3}\,p$.*

**Lời giải.** Không mất tính tổng quát, giả sử $c = \max\{a, b, c\}$, suy ra $\dfrac{3c}{2} \ge p$ (1).

Ta chứng minh $m_a + m_b + l_c \le \sqrt{3}\,p$ (2). Trước hết chứng minh

$$m_a + m_b = \sqrt{\frac{2b^2 + 2c^2 - a^2}{4}} + \sqrt{\frac{2a^2 + 2c^2 - b^2}{4}} \le \sqrt{\frac{(a + b)^2}{4} + 2c^2}. \qquad (3)$$

Bình phương hai vế, (3) tương đương với

$$\sqrt{(2b^2 + 2c^2 - a^2)(2a^2 + 2c^2 - b^2)} \le ab + 2c^2 \Leftrightarrow (a - b)^2(a + b + c)(a + b - c) \ge 0 \text{ (đúng)}.$$

Đẳng thức khi $a = b$. Lại có

$$l_c = \frac{2ab\cos\frac{C}{2}}{a + b} \le \sqrt{ab}\cos\frac{C}{2} \Rightarrow l_c^2 \le ab\frac{1 + \cos C}{2} = \frac{(a + b + c)(a + b - c)}{4} = p(p - c),$$

suy ra $l_c \le \sqrt{p(p - c)}$ (4). Từ (3) và (4), để có (2) ta chứng minh

$$\sqrt{\frac{(2p - c)^2}{4} + 2c^2} + \sqrt{p(p - c)} \le \sqrt{3}\,p \Leftrightarrow \sqrt{p(p - c)\bigl((2p - c)^2 + 8c^2\bigr)} \le p^2 + 2pc - \frac{9c^2}{4}.$$

Bình phương và rút gọn thu được $\left(\dfrac{3c}{2} - p\right)^2\left(\dfrac{3c}{2} + 3p\right) \ge 0$ (đúng). Vậy (2) được chứng minh.

Tiếp theo chứng minh $l_a + l_b + m_c \le \sqrt{3}\,p$ (5). Ta có

$$4m_c^2 = 2a^2 + 2b^2 - c^2 = (a + b)^2 - \bigl(c^2 - (a - b)^2\bigr) = 4p^2 - 2p(\sqrt{p - a} + \sqrt{p - b})^2 \text{ (qua đánh giá } \le),$$

suy ra $\sqrt{p(p - a)} + \sqrt{p(p - b)} \le \sqrt{2(p^2 - m_c^2)}$ (6). Tương tự (4) và dùng (6) cùng BĐT Cauchy–Schwarz:

$$l_a + l_b + m_c \le m_c + \sqrt{2(p^2 - m_c^2)} \le \sqrt{(1 + 2)(m_c^2 + p^2 - m_c^2)} = \sqrt{3}\,p.$$

Cộng (2) và (5) ta có $m_a + m_b + m_c + l_a + l_b + l_c \le 2\sqrt{3}\,p$. Đẳng thức xảy ra khi $\triangle ABC$ đều. $\blacksquare$

*(Các bạn đến từ Thái Bình, Nghệ An, Hà Tĩnh, Quảng Bình và Đồng Nai có lời giải tốt — Nguyễn Anh Dũng.)*

## Bài T8/417

*Cho hình chóp $S.ABC$ có mặt bên $SAB$ cân tại $S$, $\widehat{BSA} = 120^\circ$ và $(SAB) \perp (ABC)$. Chứng minh $\dfrac{S_{ABC}}{S_{SAC}} \le \sqrt{3}$. Đẳng thức xảy ra khi nào?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-t8-417.svg' | relative_url }}" alt="Hình vẽ — Bài T8/417">
</figure>

Trong $(SAB)$ kẻ $SH \perp AB$. Vì $(SAB) \perp (ABC)$ nên $SH \perp (ABC)$, suy ra $SH \perp AC$. Trong $(ABC)$ kẻ $HI \perp AC$. Theo định lí ba đường vuông góc có $SI \perp AC$, nên $\alpha = \widehat{SIH}$ là góc giữa $(SAC)$ và $(ABC)$.

Ta có $SH < SI \le SA \Rightarrow \dfrac{SH}{SA} \le \dfrac{SH}{SI} < 1 \Leftrightarrow \sin 30^\circ \le \sin\alpha < 1$, hay $30^\circ \le \alpha < 90^\circ$ $(*)$.

Mặt khác $S_{AHC} = \cos\alpha \cdot S_{SAC} \Leftrightarrow S_{ABC} = 2\cos\alpha \cdot S_{SAC}$. Từ $(*)$ có $0 < \cos\alpha \le \dfrac{\sqrt{3}}{2}$, nên $S_{ABC} \le \sqrt{3}\,S_{SAC} \Leftrightarrow \dfrac{S_{ABC}}{S_{SAC}} \le \sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ vuông tại $A$. $\blacksquare$

*(Nhiều bạn học sinh đến từ Hà Nội, Hưng Yên, Hải Dương, Thái Bình, Nghệ An, Quảng Bình, Lâm Đồng, Đồng Tháp, Bình Định và Đồng Nai có lời giải gọn — Hồ Quang Vinh.)*

## Bài T9/417

*Một số tự nhiên $n$ gọi là **số tốt** nếu có thể chia một hình vuông bất kì thành $n$ hình vuông nhỏ sao cho có ít nhất hai hình vuông nhỏ không bằng nhau.*

1) *Chứng minh nếu $n$ là số tốt thì $n \ge 4$.*

2) *Chứng minh $4$ và $5$ không phải là số tốt.*

3) *Tìm tất cả các số tốt.*

**Lời giải.** *(Theo bạn Nguyễn Thị Việt Hà, 10 Toán, THPT chuyên Hưng Yên)*

1) Vì $4$ đỉnh của hình vuông lớn $ABCD$ phải thuộc $4$ hình vuông nhỏ phân biệt (mỗi hình vuông nhỏ đều có cạnh nhỏ hơn cạnh $a$ của $ABCD$), nên $n \ge 4$.

2) Gọi $a_1, a_2, a_3, a_4$ là độ dài cạnh bốn hình vuông nhỏ tại bốn đỉnh $A, B, C, D$.
- Với $n = 4$: $\begin{cases} a_1 + a_2 = a_2 + a_3 = a_3 + a_4 = a_4 + a_1 = a \\ a_1^2 + a_2^2 + a_3^2 + a_4^2 = a^2 \end{cases} \Rightarrow a_1 = a_3,\; a_2 = a_4,\; (a_1 + a_2)^2 = 2a_1^2 + 2a_2^2 \Rightarrow a_1 = a_2 = a_3 = a_4$ (loại).
- Với $n = 5$: gọi $a_5$ là cạnh hình vuông thứ năm.
  - Nếu hình vuông thứ năm không có cạnh nào nằm trên biên của $ABCD$: $a_1 = a_3,\; a_2 = a_4,\; a_1 + a_2 = a$ và $2a_1^2 + 2a_2^2 + a_5^2 = a^2 \Rightarrow a_5^2 = -(a_1 - a_2)^2 \Rightarrow a_5 = 0$ (vô lí).
  - Nếu nó có cạnh nằm trên cạnh của $ABCD$: chẳng hạn $a_1 + a_5 + a_2 = a = a_2 + a_3 = a_3 + a_4 \Rightarrow a_5 = 0$ (vô lí).

Vậy $4$ và $5$ không là số tốt.

3) Nếu $n$ là số tốt thì $n + 3$ cũng là số tốt: chia hình vuông nhỏ nhất trong $n$ hình vuông thành $4$ hình vuông bằng nhau, số hình vuông tăng thêm $3$ và vẫn có ít nhất hai hình vuông không bằng nhau. Với $n = 6, 7, 8$, các cách chia dưới đây chứng tỏ chúng là số tốt:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-t9-417.svg' | relative_url }}" alt="Cách chia hình vuông thành n = 6, 7, 8 hình vuông nhỏ — Bài T9/417">
</figure>

Vậy mọi số nguyên $n \ge 6$ đều là số tốt. $\blacksquare$

*(Các bạn đến từ Vĩnh Phúc, Nam Định, Hưng Yên, Thanh Hóa, Đắk Lắk và Phú Yên có lời giải tốt — Đặng Hùng Thắng.)*

## Bài T10/417

*Cho dãy $a_0, a_1, \dots, a_n$ ($n \ge 2$) với $a_0 = 0$ và $a_k = \dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \dots + \dfrac{1}{n + k}$ ($k = 1, \dots, n$). Chứng minh*

$$\sum_{k=0}^{n-1} \frac{e^{a_k}}{n + k + 1} + (\ln 2 - a_n)e^{a_n} < 1.$$

**Lời giải.** *(Theo bạn Phạm Thế Dương, 11T, THPT chuyên Lam Sơn, Thanh Hóa)*

1) Xét $f(x) = \ln x$ với $m \in \mathbb{N}^*$. Theo định lí Lagrange, tồn tại $b \in (m; m + 1)$ sao cho $f(m + 1) - f(m) = \dfrac{1}{b} > \dfrac{1}{m + 1}$. Do đó

$$a_n = \sum_{i=1}^n \frac{1}{n + i} < \sum_{i=1}^n \bigl(\ln(n + i) - \ln(n + i - 1)\bigr) = \ln(2n) - \ln n = \ln 2. \qquad (1)$$

2) Xét $g(x) = e^x$ với $x > 0$. Theo định lí Lagrange, tồn tại $c \in (0; x)$ để $e^x - 1 = e^c x > x$. Suy ra

$$\sum_{k=0}^{n-1} \frac{e^{a_k}}{n + k + 1} < \sum_{k=0}^{n-1} e^{a_k}\left(e^{\frac{1}{n + k + 1}} - 1\right) = \sum_{k=0}^{n-1} \left(e^{a_{k+1}} - e^{a_k}\right) = e^{a_n} - e^{a_0} = e^{a_n} - 1. \qquad (2)$$

3) Xét $h(x) = e^x - 1 + (\ln 2 - x)e^x$ trên $[0; \ln 2]$. Có $h'(x) = (\ln 2 - x)e^x > 0,\; \forall x \in (0; \ln 2)$, nên $h(x)$ đồng biến trên $[0; \ln 2]$ (3).

Từ (1), (2) và (3) suy ra

$$\sum_{k=0}^{n-1} \frac{e^{a_k}}{n + k + 1} + (\ln 2 - a_n)e^{a_n} < h(a_n) < h(\ln 2) = 1. \quad \blacksquare$$

*(Nguyễn Minh Đức)*

## Bài T11/417

*Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn* $f(x)f\bigl(yf(x)\bigr) = f\bigl(y + f(x)\bigr),\; \forall x, y \in \mathbb{R}^+$ (1).

**Lời giải.** *(Theo đa số các bạn)* Thay $y$ bởi $f(y)$ trong (1):

$$f(x)f\bigl(f(y)f(x)\bigr) = f\bigl(f(y) + f(x)\bigr), \quad \forall x, y \in \mathbb{R}^+. \qquad (2)$$

Đổi vai trò $x, y$ trong (2):

$$f(y)f\bigl(f(x)f(y)\bigr) = f\bigl(f(x) + f(y)\bigr), \quad \forall x, y \in \mathbb{R}^+. \qquad (3)$$

Từ (2), (3) và $f(x) > 0$ suy ra $f(x) = f(y),\; \forall x, y \in \mathbb{R}^+$, tức $f(x) \equiv c > 0$. Thay vào (1) được $c^2 = c \Rightarrow c = 1$. Thử lại $f(x) \equiv 1$ thỏa mãn. $\blacksquare$

*(Nhiều bạn học sinh đến từ Vĩnh Phúc, Hải Dương, Hưng Yên, Thái Bình, Thanh Hóa, Lâm Đồng, Phú Yên, Bà Rịa – Vũng Tàu, Quảng Ngãi, Quảng Trị, Bình Định và Đồng Nai có lời giải tốt — Nguyễn Văn Mậu.)*

## Bài T12/417

*Cho $\triangle ABC$ nội tiếp $(O, R)$, trọng tâm $G$, diện tích $S$. Chứng minh*

$$a^2 + b^2 + c^2 \ge \left(4\sqrt{3} + \frac{OG^2}{R^2}\right)S + (a - b)^2 + (b - c)^2 + (c - a)^2.$$

**Lời giải.** *(Theo bạn Dương Phước Thọ, 11A1, THPT chuyên Vĩnh Phúc)*

Dùng kết quả quen thuộc $OG^2 = R^2 - \dfrac{1}{9}\sum a^2$, suy ra $\dfrac{OG^2}{R^2} = 1 - \dfrac{16S^2 \sum a^2}{9\prod a^2}$. Đặt $x = p - a,\; y = p - b,\; z = p - c$ thì $a = y + z,\; b = z + x,\; c = x + y$ và $S = \sqrt{(\sum x)\prod x}$. Bất đẳng thức cần chứng minh tương đương với

$$\frac{2\sum bc - \sum a^2}{S} + \frac{16S^2\sum a^2}{9\prod a^2} \ge 1 + 4\sqrt{3} \Leftrightarrow \frac{4\sum yz}{\sqrt{(\sum x)\prod x}} + \frac{32(\sum x)\prod x(\sum x^2 + \sum yz)}{9\prod(y + z)^2} \ge 1 + 4\sqrt{3}. \qquad (2)$$

Áp dụng BĐT Cauchy cho $7$ số dương (tách $\dfrac{6}{\sqrt{3}}\dfrac{\sum yz}{\sqrt{(\sum x)\prod x}} = \dfrac{12\sum yz}{2\sqrt{3(\sum x)\prod x}}$ thành $6$ hạng tử tương ứng với $3x(y+z),\; 3y(z+x),\; 3z(x+y)$ lặp lại):

$$\frac{6}{\sqrt{3}}\frac{\sum yz}{\sqrt{(\sum x)\prod x}} + \frac{32(\sum x)\prod x(\sum x^2 + \sum yz)}{9\prod(y + z)^2} \ge 7\sqrt[7]{\frac{3(\sum x^2 + \sum yz)}{2(\sum x)^2}} = 7\sqrt[7]{1 + \frac{\sum(y - z)^2}{4(\sum x)^2}} \ge 7. \qquad (3)$$

Mặt khác, từ $(\sum yz)^2 - 3(\sum x)\prod x = \dfrac{1}{2}\sum x^2(y - z)^2 \ge 0$ suy ra

$$\left(4 - \frac{6}{\sqrt{3}}\right)\frac{\sum yz}{\sqrt{(\sum x)\prod x}} \ge 4\sqrt{3} - 6. \qquad (4)$$

Cộng (3) và (4) theo vế thu được (2). Đẳng thức xảy ra $\Leftrightarrow x = y = z \Leftrightarrow \triangle ABC$ đều. $\blacksquare$

*(Các bạn đến từ Hưng Yên, Đồng Tháp, Đồng Nai, Quảng Bình, Phú Yên, Bình Định và Hà Nội cũng có lời giải tốt — Nguyễn Minh Hà.)*

## Bài L1/417

*Một chiếc nêm dạng như hình vẽ đặt trên mặt phẳng nằm ngang nhẵn. Một vật nhỏ khối lượng bằng khối lượng nêm được giữ yên ở đỉnh $A$, buông nhẹ cho trượt xuống; sau khi rời mặt nêm $AB$, vật rơi đúng vào chân nêm $C$. Bỏ qua mọi ma sát, tính tỉ số $\dfrac{BC}{AB}$.*

**Lời giải.** *(Theo bạn Lê Xuân Trường, 10A5, THPT chuyên ĐH Vinh, Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-l1-417.svg' | relative_url }}" alt="Sơ đồ chiếc nêm và các vectơ vận tốc — Bài L1/417">
</figure>

Gọi $\vec{v}_1, \vec{v}_2$ lần lượt là vận tốc của vật và nêm ngay khi rời mặt $AB$; $\vec{v}_x, \vec{v}_y$ là các thành phần của $\vec{v}_1$; $\vec{v}_{1,2} = \vec{v}_1 - \vec{v}_2$ là vận tốc tương đối của vật đối với nêm.

- Bảo toàn động lượng theo phương ngang: $m\vec{v}_x + m\vec{v}_2 = \vec{0} \Leftrightarrow mv_x - mv_2 = 0 \Rightarrow v_2 = v_x$.
- Từ hình vẽ: $v_{1,2} = \dfrac{v_x + v_2}{\cos 30^\circ} = \dfrac{4v_x}{\sqrt{3}} \Rightarrow v_y = v_{1,2}\sin 30^\circ = \dfrac{2v_x}{\sqrt{3}} \Rightarrow v_1 = \sqrt{v_x^2 + v_y^2} = \sqrt{\dfrac{7}{3}}\,v_x$.
- Bảo toàn năng lượng:

$$mgh = \frac{1}{2}mv_1^2 + \frac{1}{2}mv_2^2 \Leftrightarrow 2g\cdot AB\cos 60^\circ = \frac{10}{3}v_x^2 \Rightarrow AB = \frac{10v_x^2}{3g}. \qquad (1)$$

- Thời gian rơi từ $B$ tới $C$: $t = \dfrac{BC\sin 30^\circ}{v_x + v_2} = \dfrac{BC}{4v_x}$.
- Phương trình rơi theo phương thẳng đứng:

$$BC\cos 30^\circ = v_y t + \frac{1}{2}gt^2 = \frac{2v_x}{\sqrt{3}}\cdot\frac{BC}{4v_x} + \frac{1}{2}g\frac{BC^2}{16v_x^2} \Rightarrow BC = \frac{32v_x^2}{\sqrt{3}\,g}. \qquad (2)$$

Từ (1) và (2) suy ra $\dfrac{BC}{AB} = \dfrac{16\sqrt{3}}{5}$. $\blacksquare$

*(Các bạn đến từ Nghệ An và TP. Hồ Chí Minh cũng có lời giải đúng — Đặng Thanh Hải.)*

## Bài L2/417

*Cho thấu kính hội tụ $O_2$ tiêu cự $f_2 = 24\text{ cm}$ và vật $AB$ đặt cách $O_2$ một khoảng không đổi $a = 44\text{ cm}$. Đặt thấu kính phân kì $O_1$ tiêu cự $f_1 = -15\text{ cm}$ đồng trục với $O_2$, ở trước và cách $O_2$ một khoảng $L$ (hình vẽ).*

1) *Để ảnh cuối cùng $A_2B_2$ là ảnh thật thì $L$ nằm trong khoảng nào?*

2) *Xác định $L$ để $A_2B_2$ có độ phóng đại $k = \dfrac{5}{8}$; khi đó $A_2B_2$ là ảnh thật hay ảnh ảo?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/11-l2-417.svg' | relative_url }}" alt="Sơ đồ hệ hai thấu kính O1, O2 — Bài L2/417">
</figure>

1) Sơ đồ tạo ảnh: $AB \xrightarrow[\,d_1,\; d'_1\,]{O_1} A_1B_1 \xrightarrow[\,d_2,\; d'_2\,]{O_2} A_2B_2$.

Áp dụng công thức thấu kính $\dfrac{1}{d} + \dfrac{1}{d'} = \dfrac{1}{f}$, ta có $L = d'_1 + d_2 = \dfrac{d_1 f_1}{d_1 - f_1} + \dfrac{d'_2 f_2}{d'_2 - f_2}$ (1). Với $d_1 = a - L$ (2), thay (2) vào (1) rút ra

$$d'_2 = \frac{24(L^2 - 44L - 660)}{L^2 - 68L + 756} \approx \frac{24(L - 55{,}82)(L + 11{,}82)}{(L - 54)(L - 14)}. \qquad (3)$$

Xét dấu $d'_2$ theo $L \in (0; +\infty)$:
- $L \in (0; 14)$: $d'_2 < 0$;
- $L \in (14; 54)$: $d'_2 > 0$;
- $L \in (54; 55{,}82)$: $d'_2 < 0$;
- $L \in (55{,}82; +\infty)$: $d'_2 > 0$.

Để $A_2B_2$ là ảnh thật ($d'_2 > 0$) và thỏa $L < a = 44\text{ cm}$, suy ra $14\text{ cm} < L < 44\text{ cm}$.

2) Ta có $k = \dfrac{5}{8} = \dfrac{f_1}{f_2}\cdot\dfrac{d'_2 - f_2}{d_1 - f_1} = \dfrac{-15(d'_2 - 24)}{24(d_1 + 15)} \Rightarrow d'_2 = 9 - d_1$. Thay vào (1) được $L = \dfrac{9(d_1 - 24)}{d_1 + 15}$. Kết hợp $d_1 = 44 - L$ thu được phương trình

$$L^2 - 68L + 180 = 0.$$

Giải ra $L_1 \approx 2{,}76\text{ cm} < 44\text{ cm}$ (chọn) và $L_2 \approx 65{,}24\text{ cm} > 44\text{ cm}$ (loại). Theo bảng xét dấu ở câu 1, với $L = 2{,}76\text{ cm}$ thì $d'_2 < 0$ nên $A_2B_2$ là ảnh ảo. $\blacksquare$

*(Nhiều bạn học sinh đến từ Hà Nam, Nam Định, Bình Định, Thái Bình, Nghệ An, Quảng Bình và TP. Hồ Chí Minh có lời giải tốt — Nguyễn Văn Thuận.)*
