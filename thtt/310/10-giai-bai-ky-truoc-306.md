---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 306)"
slug: "10-giai-bai-ky-truoc-306"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 310
month: "04"
year: 2003
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/310/10-giai-bai-ky-truoc-306/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/306
*Tìm mọi nghiệm nguyên dương của phương trình $10(2^x - 1) = x(13x - 3)$ $(1)$.*

**Lời giải.** $(1) \iff 10(2^x - 1) = 10x^2 + 3x(x - 1) \implies x(x - 1) \;\vdots\; 10$. Với $1 \le x \le 5$, chỉ có $x = 1$ hoặc $x = 5$, thử lại đều thỏa mãn.

Ta chứng minh quy nạp $A_n = 10 \cdot 2^n - 10 - 13n^2 + 3n > 0$ với mọi $n \ge 6$:
- Với $n = 6$: $A_6 = 2^2(160 - 117) + 8 > 0$.
- Giả sử $A_m > 0$ ($m \ge 6$), khi đó $A_{m+1} = 2A_m + m(13m - 29) > 0$.

Vậy phương trình có đúng 2 nghiệm nguyên dương $x_1 = 1, x_2 = 5$.

*Việt Hải (kèm nhận xét và danh sách học sinh giải đúng ở nhiều tỉnh thành).*

## Bài T2/306
*Chứng minh rằng $(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8$ với $a, b, c > 0$ và $ab + bc + ca = abc$.*

**Lời giải.** Từ $ab + bc + ca = abc$ và $a, b, c > 0$ suy ra $a, b, c > 1$. Đặt $2x^3 = b + c - a - 1$, $2y^3 = c + a - b - 1$, $2z^3 = a + b - c - 1$.

Ta chứng minh $xyz \le 1$. Giả sử $xyz > 1$: vì tổng hai số bất kì trong $x^3, y^3, z^3$ đều dương nên có tối đa 1 số âm; mà $xyz > 1$ nên cả ba số $x, y, z$ đều dương. Khi đó:
$$y^3 + z^3 = (y + z)\left[yz + (y - z)^2\right] \ge yz(y + z) \implies x(y^3 + z^3 + 1) \ge xyz(y + z) + x > x + y + z,$$
suy ra $\dfrac{x}{x + y + z} > \dfrac{1}{y^3 + z^3 + 1} = \dfrac{1}{a}$. Tương tự cho $b, c$ rồi cộng lại được $1 > \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$, mâu thuẫn với giả thiết. Do đó $xyz \le 1$, suy ra vế trái $= 8x^3y^3z^3 \le 8$.

*Vũ Đình Hòa (kèm nhận xét và danh sách học sinh giải tốt: Dương Bảo Nhân, Quảng Trị; Nguyễn Xuân Trường, Phú Thọ).*

## Bài T3/306
*Giải phương trình $\left(\dfrac{8x^3 + 2001}{2002}\right)^3 = 4004x - 2001$ $(1)$.*

**Lời giải.** Đặt $t = 2x$ và $b = 2001$ thì $(1) \iff \left(\dfrac{t^3 + b}{b + 1}\right)^3 = (b + 1)t - b$. Đặt $y = \dfrac{t^3 + b}{b + 1}$ dẫn đến hệ đối xứng:
$$\begin{cases} y^3 - (b + 1)t + b = 0 \\ t^3 - (b + 1)y + b = 0 \end{cases}$$
Trừ hai vế được $(y - t)(y^2 + yt + t^2 + b + 1) = 0$. Vì $y^2 + yt + t^2 + b + 1 > 0$ nên $y = t$, suy ra $t^3 - (b + 1)t + b = 0 \iff (t - 1)(t^2 + t - b) = 0$.

Phương trình có 3 nghiệm: $x_1 = \dfrac{1}{2}$, $x_2 = \dfrac{-1 + \sqrt{8005}}{4}$, $x_3 = \dfrac{-1 - \sqrt{8005}}{4}$.

*Hoàng Nguyễn (kèm nhận xét và danh sách học sinh giải đúng).*

## Bài T4/306
*Cho tam giác $ABC$ có góc $C$ tù và $\widehat{A} = 2\widehat{B}$. Đường thẳng qua $B$ vuông góc với $BC$ cắt đường thẳng $AC$ tại $D$. Gọi $M$ là trung điểm $AB$. Chứng minh $\widehat{AMC} = \widehat{BMD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-t4-306.svg' | relative_url }}" alt="Hình vẽ bài T4/306">
  <figcaption>Hình vẽ bài T4/306</figcaption>
</figure>

**Lời giải.** Từ $C$ kẻ đường thẳng song song với $AB$ cắt $DM$ tại $I$, cắt $DB$ tại $J$. Ta có $\dfrac{CI}{AM} = \dfrac{IJ}{MB} = \dfrac{ID}{DM}$; vì $AM = MB$ nên $CI = IJ$. Tam giác $CBJ$ vuông tại $B$ có trung tuyến $BI$ nên $IB = CI \implies \widehat{ICB} = \widehat{IBC}$. Lại có $\widehat{ICB} = \widehat{CBA}$ nên $\widehat{IBA} = 2\widehat{CBA} = \widehat{CAB}$, chứng tỏ $ACIB$ là hình thang cân $\implies AC = BI$. Suy ra $\triangle CMA = \triangle IMB$ (c.g.c), nên $\widehat{AMC} = \widehat{BMD}$.

*Vũ Kim Thủy (kèm nhận xét và danh sách học sinh giải gọn).*

## Bài T5/306
*Cho tam giác $ABC$, lấy điểm $D$ trên cạnh $BC$ ($D \ne B, C$). Đường trung trực của $DB, DC$ cắt $AB, AC$ tại $M, N$. Chứng minh đường tròn ngoại tiếp $\triangle AMN$ luôn đi qua một điểm cố định khác $A$ khi $D$ di động trên $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-t5-306.svg' | relative_url }}" alt="Hình vẽ bài T5/306">
  <figcaption>Hình vẽ bài T5/306</figcaption>
</figure>

**Lời giải.** Gọi $I, J, O$ lần lượt là trung điểm $AB, AC$ và tâm đường tròn ngoại tiếp $\triangle ABC$. Qua $O$ kẻ đường thẳng song song với $BC$ cắt đường trung trực $DB, DC$ tại $H, K$. Dễ thấy $IJKH$ là hình bình hành nên $\widehat{IHK} + \widehat{JKH} = 180^\circ$ $(1)$. Vì $I, M, O, H$ đồng viên nên $\widehat{IHK} = \widehat{AMO}$ $(2)$; vì $J, N, K, O$ đồng viên nên $\widehat{JKH} = \widehat{ANO}$ $(3)$. Từ $(1), (2), (3)$ có $\widehat{AMO} + \widehat{ANO} = 180^\circ$, nên tứ giác $AMON$ nội tiếp. Vậy $(AMN)$ luôn đi qua tâm $O$ cố định.

*Hồ Quang Vinh (kèm nhận xét và danh sách học sinh giải đúng).*

## Bài T6/306
*Giả sử $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(m \cdot f(n)) = n^2 f(m)$ với mọi $m, n \in \mathbb{N}^*$. a) Chứng minh $f(2003)$ là số nguyên tố hoặc bình phương của số nguyên tố. b) Xây dựng một hàm $f$ thỏa điều kiện trên.*

**Lời giải.** *(Theo Vũ Quang Thanh, 11A Toán, ĐHKHTN – ĐHQG Hà Nội)*

Trước hết $f$ là đơn ánh (nếu $f(n_1) = f(n_2)$ thì $n_1^2 f(m) = n_2^2 f(m) \implies n_1 = n_2$). Thay $n = 1$ suy ra $f(1) = 1$; thay $m = 1$ suy ra $f(f(n)) = n^2$. Từ đó $f(f(m)f(n)) = n^2 f(f(m)) = m^2 n^2 = f(f(mn)) \implies f(mn) = f(m)f(n)$ $(*)$.

a) Nếu $f(2003) = ab$ ($a, b > 1, a \ne b$) thì $2003^2 = f(f(2003)) = f(a)f(b)$. Vì $f(a), f(b) > 1$ và $2003$ nguyên tố nên $f(a) = f(b) = 2003 \implies a = b$, vô lí. Vậy $f(2003)$ là số nguyên tố hoặc bình phương số nguyên tố.

b) Gọi $p_1, p_2, \ldots$ là dãy số nguyên tố. Định nghĩa $f(p_{2i+1}) = p_{2i+2}$, $f(p_{2i+2}) = p_{2i+1}^2$ ($i \ge 0$) và mở rộng nhân tính $f(ab) = f(a)f(b)$ ta được một hàm thỏa mãn bài toán.

*Nguyễn Văn Mậu (kèm danh sách học sinh giải tốt).*

## Bài T7/306
*Chứng minh phương trình $x^7 - 7x^6 + 35x^5 - x^4 - 5x^3 - 9x^2 + 39x - 1 = 0$ có nghiệm thực duy nhất.*

**Lời giải.** Đặt $f(x) = x^7 - 7x^6 + 35x^5 - x^4 - 5x^3 - 9x^2 + 39x - 1$. Ta có:
$$f'(x) = 7(x^3 - 3x^2)^2 + 2(x^2 - x)^2 + 10x^4 + (10x^2 - 1)^2 + 3(x - 3)^2 + 11 > 0, \quad \forall x \in \mathbb{R}.$$
Suy ra $f(x)$ đồng biến thực sự trên $\mathbb{R}$. Mà $f(0) = -1 < 0 < f(1) = 52$ nên phương trình có duy nhất một nghiệm thực thuộc $(0, 1)$.

*Nguyễn Minh Đức (kèm nhận xét và danh sách học sinh giải đúng).*

## Bài T8/306
*Cho số nguyên $m > 4$. Tìm GTLN, GTNN của $T = ab^{m-1} + a^{m-1}b$ với $a + b = 1$ và $0 \le a, b \le \dfrac{m - 2}{m}$.*

**Lời giải.** *(Của bạn Nguyễn Hoàng Duy, 11T, THPT Lê Quý Đôn, Khánh Hòa)*

Ta có $T = f(a) = a^{m-1} - a^m + (1 - a)^{m-1} - (1 - a)^m$ với $a \in \left[\dfrac{2}{m}, \dfrac{m - 2}{m}\right]$.
Tính đạo hàm cấp hai:
$$f''(x) = m(m - 1)x^{m-3}\left(\frac{m - 2}{m} - x\right) + m(m - 1)(1 - x)^{m-3}\left(x - \frac{2}{m}\right) \ge 0.$$
Do đó $f'(x)$ đồng biến trên $\left[\dfrac{2}{m}, \dfrac{m - 2}{m}\right]$ và $f'\left(\dfrac{1}{2}\right) = 0$. Vậy:
$$f_{\min} = f\left(\frac{1}{2}\right) = 2^{1-m}, \qquad f_{\max} = f\left(\frac{2}{m}\right) = \left(\frac{m - 2}{m}\right)\left(\frac{2}{m}\right)^{m-1} + \left(\frac{2}{m}\right)\left(\frac{m - 2}{m}\right)^{m-1}.$$

*Đặng Hùng Thắng (kèm danh sách học sinh giải tốt).*

## Bài T9/306
*Cho tứ giác lồi $ABCD$ có các cạnh $a, b, c, d$ và diện tích $S$. Chứng minh với $n \ge 1$:*
$$4S^n \le a^{2n} + b^{2n} + c^{2n} + d^{2n} - \left[\left(\frac{a - b}{2}\right)^{2n} + \left(\frac{b - c}{2}\right)^{2n} + \left(\frac{c - d}{2}\right)^{2n} + \left(\frac{d - a}{2}\right)^{2n}\right].$$

**Lời giải.** *(Dựa theo Nghiêm Ngọc Phương, 11 Toán 1, THPT chuyên Nguyễn Huệ, Hà Tây)*

Dùng hai BĐT quen thuộc: $(x + y)^n \ge x^n + y^n$ ($x, y \ge 0$) và $\dfrac{x^n + y^n}{2} \ge \left(\dfrac{x + y}{2}\right)^n$. Ta có:
$$\frac{a^{2n} + b^{2n}}{2} \ge \left(\frac{a^2 + b^2}{2}\right)^n = \left[\left(\frac{a + b}{2}\right)^2 + \left(\frac{a - b}{2}\right)^2\right]^n \ge (ab)^n + \left(\frac{a - b}{2}\right)^{2n}.$$
Cộng 4 BĐT tương tự được $\sum a^{2n} \ge \sum (ab)^n + \sum \left(\dfrac{a - b}{2}\right)^{2n}$ $(3)$. Mặt khác $2S = \dfrac{1}{2}(ab\sin B + cd\sin D + bc\sin C + da\sin A) \implies S \le \dfrac{ab + bc + cd + da}{4}$ $(4)$, và từ BĐT lồi có $\dfrac{1}{4}\sum (ab)^n \ge \left(\dfrac{ab + bc + cd + da}{4}\right)^n \ge S^n$ $(5)$. Kết hợp $(3), (4), (5)$ suy ra đpcm; dấu bằng khi $ABCD$ là hình vuông.

*Nguyễn Đăng Phất (kèm nhận xét về lời giải mạnh hơn của bạn Nguyễn Đình Minh, Đà Nẵng và danh sách học sinh giải gọn).*

## Bài T10/306
*Trên 6 cạnh $AB, BC, CD, DA, AC, BD$ của tứ diện $ABCD$ lấy $Q_1, Q_2, Q_3, Q_4, Q_5, Q_6$. Tìm GTLN của $\dfrac{V_1 V_2 V_3 V_4}{V^4}$, với $V_1, V_2, V_3, V_4, V$ lần lượt là thể tích các tứ diện $AQ_1Q_4Q_5$, $BQ_1Q_2Q_6$, $CQ_2Q_3Q_5$, $DQ_3Q_4Q_6$ và $ABCD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-t10-306.svg' | relative_url }}" alt="Hình vẽ bài T10/306">
  <figcaption>Hình vẽ bài T10/306</figcaption>
</figure>

**Lời giải.** *(Của bạn Nguyễn Trọng Hòa, 10T, THPT Lam Sơn, Thanh Hóa)*

Áp dụng công thức tỉ số thể tích cho 4 góc đỉnh $A, B, C, D$ rồi nhân vế theo vế:
$$\frac{V_1 V_2 V_3 V_4}{V^4} = \frac{AQ_1 \cdot BQ_1}{AB^2} \cdot \frac{BQ_2 \cdot CQ_2}{BC^2} \cdot \frac{CQ_3 \cdot DQ_3}{CD^2} \cdot \frac{DQ_4 \cdot AQ_4}{DA^2} \cdot \frac{AQ_5 \cdot CQ_5}{AC^2} \cdot \frac{BQ_6 \cdot DQ_6}{BD^2} \le \left(\frac{1}{4}\right)^6 = \frac{1}{2^{12}}.$$
Đẳng thức xảy ra khi và chỉ khi $Q_1, \ldots, Q_6$ lần lượt là trung điểm của 6 cạnh tứ diện.

*Nguyễn Minh Hà (kèm danh sách học sinh giải tốt).*

## Bài L1/306
*Từ $O$ trên bờ sông rộng $l = OA = 0{,}5\text{ km}$, một người đi thuyền từ $O$ đến $B$ rồi đi bộ từ $B$ đến $A$. Vận tốc thuyền đối với nước $v_1 = 3\text{ km/h}$, nước chảy $v_2 = 2\text{ km/h}$, đi bộ $v = 5\text{ km/h}$. Tìm $BA$ để thời gian ngắn nhất và tính thời gian đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-l1-306.svg' | relative_url }}" alt="Hình vẽ bài L1/306">
  <figcaption>Hình vẽ bài L1/306</figcaption>
</figure>

**Lời giải.** Giả sử $\vec{v}_1$ hợp với $OA$ góc $\alpha$. Thời gian qua sông $t_1 = \dfrac{l}{v_1 \cos\alpha}$ và quãng đường đi bộ $AB = t_1(v_2 - v_1\sin\alpha)$. Tổng thời gian:
$$t = t_1 + t_2 = \frac{l}{v v_1} \cdot \frac{v + v_2 - v_1\sin\alpha}{\cos\alpha} = \frac{1}{30} \cdot \frac{7 - 3\sin\alpha}{\cos\alpha} \text{ (giờ)}.$$
Đặt $\dfrac{dt}{d\alpha} = 0$ (hoặc dùng BĐT Bunhiacôpxki) tìm được $\sin\alpha = \dfrac{3}{7}$. Khi đó $t_{\min} = \dfrac{\sqrt{10}}{15}\text{ h} \approx 12{,}6\text{ phút}$ và $AB_{\min} = \dfrac{125\sqrt{10}}{3}\text{ m} \approx 132\text{ m}$.

*Mai Anh (kèm danh sách học sinh giải đúng).*

## Bài L2/306
*Một tụ điện phẳng chân không điện dung $C$ chưa tích điện, hai bản nối với nhau bằng dây dẫn. Một bản kim loại mỏng tích điện $+q$ đặt sát một trong 2 bản tụ. Tính công cần thiết của lực điện trường để tịnh tiến bản kim loại này đến vị trí cách đều hai bản tụ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-l2-306.svg' | relative_url }}" alt="Hình vẽ bài L2/306">
  <figcaption>Hình vẽ bài L2/306</figcaption>
</figure>

**Lời giải.** Ban đầu khi bản 3 sát bản 1, năng lượng tĩnh điện $W_0 = 0$. Khi bản 3 nằm cách đều bản 1 và bản 2, hệ gồm 2 tụ điện mắc song song có điện dung $C_1 = C_2 = 2C$ và điện tích $q_1 = q_2 = \dfrac{q}{2}$. Năng lượng của hệ lúc này là:
$$W = \frac{(q/2)^2}{2 \cdot 2C} + \frac{(q/2)^2}{2 \cdot 2C} = \frac{q^2}{8C}.$$
Công của lực điện trường bằng $A = W - W_0 = \dfrac{q^2}{8C}$.

*Mai Anh (kèm danh sách học sinh giải đúng).*
