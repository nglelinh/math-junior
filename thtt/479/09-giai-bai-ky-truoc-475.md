---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 475)"
slug: 09-giai-bai-ky-truoc-475
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 479
month: "05"
year: 2017
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/479/09-giai-bai-ky-truoc-475/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/475
Cho số tự nhiên $n$. Hãy tìm tất cả các số nguyên tố $p$ sao cho số $A = 1010n^2 + 2010(n + p) + 10^{10^{1954}}$ có thể viết được dưới dạng hiệu của hai số chính phương.

**Lời giải.** Giả sử $A = 1010n^2 + 2010(n + p) + 10^{10^{1954}} = a^2 - b^2$, trong đó $a, b$ là hai số tự nhiên. Do $A$ là số chẵn nên $a^2 - b^2 = (a + b)(a - b)$ là số chẵn. Ta thấy $a + b = a - b + 2b$ nên $a + b$ và $a - b$ phải cùng chẵn hoặc cùng lẻ, nhưng tích của chúng là số chẵn nên $a + b$ và $a - b$ đều là số chẵn, từ đó tích $(a + b)(a - b) = A$ chia hết cho $4$, suy ra số $B = 1010n^2 + 2010(n + p)$ chia hết cho $4$. Từ $B = 4 \cdot 252n^2 + 4 \cdot 502(n + p) + 2(n^2 + n + p)$ chia hết cho $4$ suy ra $n^2 + n + p = n(n + 1) + p$ chia hết cho $2$. Vì tích hai số nguyên liên tiếp $n(n + 1)$ chia hết cho $2$ nên $p$ phải chia hết cho $2$, mà $p$ là số nguyên tố nên $p = 2$. Với $p = 2$ ta có $A = 4k = (k + 1)^2 - (k - 1)^2$ với $k$ là số nguyên dương. Chỉ có một số nguyên tố $p = 2$ thỏa mãn điều kiện bài toán. $\square$

*Nhận xét (Việt Hải):* Cần chú ý bước thử lại $p = 2$. Có 4 bạn có lời giải đúng (đến từ Vĩnh Phúc, Hà Nội, Quảng Trị, Quảng Ngãi).

## Bài T2/475
Giả sử tam giác $ABC$ có trung tuyến $AM$ thỏa mãn $\widehat{ABC} + \widehat{MAC} = 90^\circ$. Chứng minh rằng tam giác $ABC$ là tam giác cân hoặc vuông.

**Lời giải.** Giả sử tam giác $ABC$ không cân tại $A$, ta xét trường hợp $AB < AC$ (trường hợp $AB > AC$, do cũng có $\widehat{ACB} + \widehat{MAB} = 90^\circ$, ta đổi vai trò của $B$ và $C$).

**Bổ đề.** Các tam giác vuông $EFH$ và $EFG$ có chung cạnh huyền $EF$ và $G, H$ nằm cùng nửa mặt phẳng bờ $EF$. Khi đó ta có $\widehat{HGE} = \widehat{HFE}$ và $\widehat{GEF} = \widehat{GHF}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-15-t2-475-bo-de.svg' | relative_url }}" alt="Minh họa Bổ đề Bài T2/475">
</figure>

*Chứng minh.* Gọi $P$ là trung điểm của $EF$, ta có $PH = PG = PE = PF$ nên $\widehat{H_1} + \widehat{H_2} = \widehat{G_1} + \widehat{G_2}$ và $\widehat{H_2} = \widehat{F_1}$, $\widehat{G_2} = \widehat{E_1}$, suy ra $\widehat{H_1} + \widehat{F_1} = \widehat{G_1} + \widehat{E_1}$ $(1)$. Mặt khác, $\widehat{H_1} + \widehat{G_1} = \widehat{F_1} + \widehat{E_1}$ $(2)$. Từ $(1)$ và $(2)$, trừ theo vế suy ra $\widehat{G_1} = \widehat{F_1}$, $\widehat{H_1} = \widehat{E_1}$ (đpcm).

*Trở lại bài toán.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-16-t2-475-main.svg' | relative_url }}" alt="Minh họa Bài T2/475">
</figure>

Kẻ trung trực của $BC$. Từ giả thiết suy ra góc $B$ nhọn, nên đường trung trực của $BC$ phải cắt tia $BA$ tại $N$ nằm ngoài đoạn $AB$. Tam giác $NBC$ cân tại $N$, có $NM$ là trung trực của $BC$ nên nó cũng là phân giác của góc $BNC$, do đó $\hat{B} + \widehat{MNB} = \hat{B} + \widehat{MNC} = 90^\circ$, mà $\hat{B} + \widehat{MAC} = 90^\circ$ (gt) $\Rightarrow \widehat{MAC} = \widehat{MNC}$ $(1)$.

Hạ $NA'$ vuông góc với $AC$, ta có $\widehat{NMC} = \widehat{NA'C} = 90^\circ$ suy ra $\widehat{MA'C} = \widehat{MNC}$ $(2)$ (theo Bổ đề).

Từ $(1)$ và $(2)$ suy ra $\widehat{MAC} = \widehat{MA'C}$, do đó $A'$ trùng $A$ và góc $BAC$ vuông. Vậy tam giác $ABC$ là tam giác cân hoặc vuông tại $A$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Chỉ có 1 bạn có lời giải đúng là Lê Đại Việt (7A2, THCS Hoa Lư, Q.9, TP. Hồ Chí Minh).

## Bài T3/475
Giải phương trình:

$$\frac{x}{2\sqrt{x} + 1} + \frac{x^2}{2\sqrt{x} + 3} = \frac{\sqrt{x^3} + x}{4}.$$

**Lời giải.** ĐK: $x \ge 0$.

*Cách 1.* Nhận thấy $x = 0$ là một nghiệm của phương trình. Với $x > 0$, chia cả hai vế của phương trình cho $x$, ta nhận được:

$$\frac{1}{2\sqrt{x} + 1} + \frac{x}{2\sqrt{x} + 3} = \frac{\sqrt{x} + 1}{4}.$$

Đặt $\sqrt{x} = y$ ($y > 0$), ta có:

$$\frac{1}{2y + 1} + \frac{y^2}{2y + 3} = \frac{y + 1}{4} \Leftrightarrow \frac{(y + 1)(2y - 3)^2}{4(2y + 1)(2y + 3)} = 0 \Leftrightarrow (y + 1)(2y - 3)^2 = 0.$$

Do $y > 0$ nên $y + 1 > 1$, suy ra $(2y - 3)^2 = 0 \Leftrightarrow y = \dfrac{3}{2}$. Từ đó suy ra $x = \dfrac{9}{4}$. Vậy tập nghiệm của PT là $S = \left\{0; \dfrac{9}{4}\right\}$.

*Cách 2.* Trước hết ta chứng minh bất đẳng thức Schwarz: Với hai số $x, y$ dương và hai số $a, b$ bất kì, ta có $\dfrac{a^2}{x} + \dfrac{b^2}{y} \ge \dfrac{(a + b)^2}{x + y}$ $(*)$, đẳng thức xảy ra khi và chỉ khi $\dfrac{a}{x} = \dfrac{b}{y}$. Thật vậy, $(*) \Leftrightarrow (a^2 y + b^2 x)(x + y) \ge xy(a + b)^2 \Leftrightarrow (bx - ay)^2 \ge 0$ (luôn đúng).

Trở về bài toán T3/475. Áp dụng BĐT $(*)$ ta có:

$$VT = \frac{x}{2\sqrt{x} + 1} + \frac{x^2}{2\sqrt{x} + 3} = \frac{(\sqrt{x})^2}{2\sqrt{x} + 1} + \frac{x^2}{2\sqrt{x} + 3} \ge \frac{(\sqrt{x} + x)^2}{4\sqrt{x} + 4} = \frac{x(\sqrt{x} + 1)^2}{4(\sqrt{x} + 1)} = \frac{x(\sqrt{x} + 1)}{4} = \frac{\sqrt{x^3} + x}{4} = VP.$$

Đẳng thức xảy ra khi và chỉ khi $\dfrac{\sqrt{x}}{2\sqrt{x} + 1} = \dfrac{x}{2\sqrt{x} + 3} \Leftrightarrow \sqrt{x}(2x - \sqrt{x} - 3) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ 2x - \sqrt{x} - 3 = 0 \end{array}\right. \Leftrightarrow x = 0$ hoặc $x = \dfrac{9}{4}$. Vậy tập nghiệm của PT là $S = \left\{0; \dfrac{9}{4}\right\}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số các bạn giải theo một trong hai cách trên; tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Thanh Hóa, Hà Tĩnh, Sơn La.

## Bài T4/475
Cho hình thang cân $ABCD$ nội tiếp đường tròn $(O)$ với $AB$ song song với $CD$ và $AB < CD$. $M$ là trung điểm $CD$. $P$ là điểm bất kỳ thuộc đoạn thẳng $MD$. $AP$ cắt $(O)$ tại $Q$ khác $A$, $BP$ cắt $(O)$ tại $R$ khác $B$. $QR$ cắt $CD$ tại $E$. Gọi $F$ là điểm đối xứng của $P$ qua $E$. Giả sử $EA$ tiếp xúc với $(O)$, chứng minh rằng $AF$ vuông góc với $AQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-17-t4-475.svg' | relative_url }}" alt="Minh họa Bài T4/475">
</figure>

**Lời giải.** Vì $EA$ tiếp xúc với đường tròn $(O)$ nên $\widehat{EAR} = \widehat{AQE}$ (cùng chắn cung $AR$). Suy ra $\triangle EAR \sim \triangle EQA$ (g.g), do đó:

$$EA^2 = ER \cdot EQ. \qquad (1)$$

Mặt khác, vì $ABCD$ là hình thang cân nên $\text{sđ}\overparen{BC} = \text{sđ}\overparen{DA}$, ta có:

$$\widehat{DPR} = \frac{1}{2}\text{sđ}\overparen{RD} + \frac{1}{2}\text{sđ}\overparen{BC} = \frac{1}{2}\text{sđ}\overparen{RD} + \frac{1}{2}\text{sđ}\overparen{DA} = \frac{1}{2}\text{sđ}\overparen{AR} = \widehat{AQR}.$$

Suy ra $\triangle EPR \sim \triangle EQP$ (g.g), do đó:

$$EP^2 = ER \cdot EQ. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $EA = EP$. Mà $E$ là trung điểm của $PF$ nên $EA = EP = EF$. Suy ra $\triangle FAP$ vuông tại $A$, do đó $AF \perp AQ$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Chỉ có bạn Hoàng Quốc Khánh (9A, THCS Đồng Lạng, Đức Thọ, Hà Tĩnh) cho lời giải tốt.

## Bài T5/475
Cho $x, y$ là các số thực thuộc khoảng $(0; 1)$. Tìm giá trị lớn nhất của biểu thức:

$$P = x\sqrt{1 - y^2} + y\sqrt{1 - x^2} + \frac{1}{\sqrt{3}}(x + y).$$

**Lời giải.** *Cách 1.* (Của bạn Đỗ Cao Bách Tùng, 8B, THCS Trần Mai Ninh, TP. Thanh Hóa).

Ta có:

$$2P^2 = 2\left(x\sqrt{1 - y^2} + y\sqrt{1 - x^2} + \frac{x + y}{\sqrt{3}}\right)^2 = \left(x\sqrt{2 - 2y^2} + \sqrt{2 - 2x^2} \cdot y + x\sqrt{\frac{2}{3}} + \sqrt{\frac{2}{3}} \cdot y\right)^2.$$

Áp dụng bất đẳng thức Bunyakovsky ta được:

$$2P^2 \le \left[x^2 + (\sqrt{2 - 2x^2})^2 + x^2 + \left(\sqrt{\frac{2}{3}}\right)^2\right]\left[y^2 + (\sqrt{2 - 2y^2})^2 + y^2 + \left(\sqrt{\frac{2}{3}}\right)^2\right]$$

$$\Leftrightarrow 2P^2 \le \left(\frac{8}{3}\right)^2 \Leftrightarrow P \le \frac{4\sqrt{2}}{3} \quad (\text{do } x, y \in (0; 1) \text{ nên } P > 0).$$

Đẳng thức xảy ra khi và chỉ khi $x = y = \sqrt{\dfrac{2}{3}}$. Vậy $\max P = \dfrac{4\sqrt{2}}{3}$ khi $x = y = \sqrt{\dfrac{2}{3}}$.

*Cách 2.* (Theo đa số các bạn). Áp dụng bất đẳng thức Cauchy ta được:

$$x\sqrt{1 - y^2} = \frac{1}{\sqrt{2}}(x\sqrt{2 - 2y^2}) \le \frac{1}{2\sqrt{2}}(x^2 + 2 - 2y^2), \qquad (1)$$

$$y\sqrt{1 - x^2} \le \frac{1}{2\sqrt{2}}(y^2 + 2 - 2x^2). \qquad (2)$$

Áp dụng bất đẳng thức Cauchy ta lại được:

$$x\sqrt{\frac{2}{3}} \le \frac{x^2 + \frac{2}{3}}{2} \Rightarrow \frac{x}{\sqrt{3}} \le \frac{1}{2\sqrt{2}}\left(x^2 + \frac{2}{3}\right), \qquad (3)$$

$$\frac{y}{\sqrt{3}} \le \frac{1}{2\sqrt{2}}\left(y^2 + \frac{2}{3}\right). \qquad (4)$$

Từ $(1), (2), (3)$ và $(4)$ suy ra $P \le \dfrac{4\sqrt{2}}{3}$. Đẳng thức xảy ra khi và chỉ khi $x = y = \sqrt{\dfrac{2}{3}}$. $\square$

*Nhận xét (Nguyễn Hiệp):* Tuyên dương các bạn có lời giải tốt đến từ Hà Tĩnh, Thanh Hóa, Hà Nội, Đồng Tháp.

## Bài T6/475
Cho $f(x) = x^2 - 6x + 12$. Giải phương trình $f(f(f(f(x)))) = 65539$.

**Lời giải.** (Của đa số các bạn). Ta có $f(x) = x^2 - 6x + 12 = (x - 3)^2 + 3 \Leftrightarrow f(x) - 3 = (x - 3)^2$. Do đó:

$$f(f(x)) = (f(x) - 3)^2 + 3 = (x - 3)^4 + 3 \Leftrightarrow f(f(x)) - 3 = (x - 3)^4;$$

$$f(f(f(x))) = (f(f(x)) - 3)^2 + 3 = (x - 3)^8 + 3 \Leftrightarrow f(f(f(x))) - 3 = (x - 3)^8;$$

$$f(f(f(f(x)))) = (f(f(f(x))) - 3)^2 + 3 = (x - 3)^{16} + 3. \qquad (1)$$

Vì vậy: $f(f(f(f(x)))) = 65539 \Leftrightarrow (x - 3)^{16} + 3 = 65539 \Leftrightarrow (x - 3)^{16} = 2^{16} \Leftrightarrow \left[\begin{array}{l} x - 3 = 2 \\ x - 3 = -2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 5 \\ x = 1. \end{array}\right.$

Vậy PT đã cho có hai nghiệm là $x = 5$ và $x = 1$.

*Nhận xét (Trần Hữu Nam):* Tổng quát, $f_n(x) = \underbrace{f(f(\dots f(x)\dots))}_{n\text{ lần } f} = (x - 3)^{2^n} + 3$ (chứng minh dễ dàng bằng quy nạp). Rất nhiều bạn trên cả nước có lời giải đúng và ngắn gọn.

## Bài T7/475
Giải hệ phương trình trên tập số thực:

$$\begin{cases} \sqrt{2^{2^x}} = 2(y + 1) \\ 2^{2^y} = 2x. \end{cases}$$

**Lời giải.** Đặt $z = y + 1$. Từ hệ phương trình ta suy ra $f(x) = f(z)$, trong đó $f(x) = 2^{2^{x-1}} + 2x$. Chú ý $f(x)$ là hàm số đồng biến (tổng của hai hàm số đồng biến). Từ đó suy ra $x = z$. Bởi vậy $2^{2^{x-1}} = 2x$ $(1)$.

Đặt $2^{x-1} = t$. Từ phương trình $(1)$ ta có $2^t = 2x$. Suy ra $2^{t-1} = x$. Do đó $g(x) = g(t)$, trong đó $g(x) = 2^{x-1} + x$. Lại chú ý $g(x)$ là hàm số đồng biến (tổng của hai hàm số đồng biến). Từ đó suy ra $x = t$, tức là $2^{x-1} = x$.

Xét hàm số $h(x) = 2^{x-1} - x$, $x \in \mathbb{R}$. Ta có $h'(x) = 2^{x-1}\ln 2 - 1$ là hàm số đồng biến. Do đó, theo định lý Rolle, phương trình $h(x) = 0$ có không quá hai nghiệm. Mặt khác $h(1) = h(2) = 0$, $x = 1 \Rightarrow y = x - 1 = 0$, $x = 2 \Rightarrow y = x - 1 = 1$.

Bởi vậy hệ phương trình có hai nghiệm $(x, y) = (1, 0)$ và $(x, y) = (2, 1)$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Bài toán ứng dụng đạo hàm giải hệ phương trình dạng cơ bản, nhiều bạn đến từ Bắc Ninh, Hà Nội, Quảng Trị, Thừa Thiên Huế, Lâm Đồng, Long An, Bến Tre có lời giải đúng.

## Bài T8/475
Cho hình lăng trụ đứng $ABC.A'B'C'$, đáy $ABC$ là tam giác đều. Gọi $\alpha$ là góc tạo bởi $A'B$ với mặt phẳng $(ACC'A')$, và $\beta$ là góc giữa mặt phẳng $(A'BC')$ với mặt phẳng $(ACC'A')$. Chứng minh rằng: $\alpha < 60^\circ$ và $\cot^2 \alpha - \cot^2 \beta = \dfrac{1}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-18-t8-475.svg' | relative_url }}" alt="Hình lăng trụ đứng ABC.A'B'C' Bài T8/475">
</figure>

**Lời giải.** Gọi $I$ và $J$ theo thứ tự là trung điểm của $AC$ và $A'C'$. Khi đó $BI \perp AC$, mà $AA' \perp (ABC)$ nên $AA' \perp BI$. Từ đó $BI \perp (AA'C'C) \Rightarrow \widehat{BA'I} = \alpha$.

Lại thấy $\triangle BA'C'$ cân tại $B$ (vì $BA' = BC'$) nên $BJ \perp A'C'$, kết hợp với $IJ \perp A'C'$ suy ra $\widehat{BJI} = \beta$. Ta có:

$$\cot^2 \alpha - \cot^2 \beta = \cot^2 \widehat{BA'I} - \cot^2 \widehat{BJI} = \frac{A'I^2}{BI^2} - \frac{IJ^2}{BI^2} = \frac{A'J^2}{BI^2} = \frac{AI^2}{BI^2} = \frac{1}{3}.$$

Vậy $\cot^2 \alpha - \cot^2 \beta = \dfrac{1}{3}$. Từ đây ta suy ra $\cot^2 \alpha = \cot^2 \beta + \dfrac{1}{3} > \dfrac{1}{3}$, hay $\cot \alpha > \dfrac{1}{\sqrt{3}} \Rightarrow \alpha < 60^\circ$ (do $0 < \alpha < 90^\circ$) (đpcm). $\square$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn trên cả nước có lời giải gọn đẹp.

## Bài T9/475
Cho $p, q$ là hai số nguyên tố cùng nhau. Đặt $T = \left[\dfrac{p}{q}\right] + \left[\dfrac{2p}{q}\right] + \dots + \left[\dfrac{(q - 1)p}{q}\right]$.

a) Tính $T$.

b) Xác định giá trị $p, q$ để $T$ là số nguyên tố, trong đó kí hiệu $[a]$ là phần nguyên lớn nhất không vượt quá $a$.

**Lời giải.** (Của bạn Phan Cảnh Minh Phước, 11 Toán 2, THPT chuyên Quốc học Huế, Thừa Thiên – Huế).

a) Ta có:

$$T = \left[\frac{p}{q}\right] + \left[\frac{2p}{q}\right] + \dots + \left[\frac{(q - 1)p}{q}\right] = \frac{p}{q} - \left\{\frac{p}{q}\right\} + \frac{2p}{q} - \left\{\frac{2p}{q}\right\} + \dots + \frac{(q - 1)p}{q} - \left\{\frac{(q - 1)p}{q}\right\}$$

$$= \left(\sum_{m=1}^{q-1} m\right) \cdot \frac{p}{q} - \sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\} = \frac{q(q - 1)}{2} \cdot \frac{p}{q} - \sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\} = \frac{p(q - 1)}{2} - \sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\}. \qquad (1)$$

Mặt khác, $\forall k = \overline{1, q - 1}$, $\dfrac{pk}{q} + \dfrac{p(q - k)}{q} = \dfrac{pq}{q} = p \in \mathbb{Z}$

$$\Rightarrow \left\{\frac{pk}{q}\right\} + \left\{\frac{p(q - k)}{q}\right\} = \frac{pk}{q} + \frac{p(q - k)}{q} - \left[\frac{pk}{q}\right] - \left[\frac{p(q - k)}{q}\right] \in \mathbb{Z}.$$

Ta lại có $\dfrac{pk}{q} \notin \mathbb{Z}$, $\dfrac{p(q - k)}{q} \notin \mathbb{Z}$ nên $0 < \left\{\dfrac{pk}{q}\right\} < 1$, $0 < \left\{\dfrac{p(q - k)}{q}\right\} < 1$. Suy ra $0 < \left\{\dfrac{pk}{q}\right\} + \left\{\dfrac{p(q - k)}{q}\right\} < 2 \Rightarrow \left\{\dfrac{pk}{q}\right\} + \left\{\dfrac{p(q - k)}{q}\right\} = 1$ với mọi $k = 1, 2, \dots, q - 1$.

Do đó $\displaystyle\sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\} + \sum_{k=1}^{q-1} \left\{\frac{p(q - k)}{q}\right\} = q - 1 \Rightarrow 2\sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\} = q - 1 \Rightarrow \sum_{k=1}^{q-1} \left\{\frac{pk}{q}\right\} = \frac{q - 1}{2}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $T = \dfrac{p(q - 1)}{2} - \dfrac{q - 1}{2} = \dfrac{(p - 1)(q - 1)}{2}$.

b) Để $T = \dfrac{(p - 1)(q - 1)}{2}$ là một số nguyên tố thì một trong hai số $p - 1$ và $q - 1$ phải là $2$ hoặc $1$.
- Nếu $p - 1 = 2 \Leftrightarrow p = 3$ thì $T$ nguyên tố khi và chỉ khi $q = r + 1$ với $r$ nguyên tố sao cho $r + 1$ không chia hết cho $3$.
- Nếu $p - 1 = 1 \Leftrightarrow p = 2$ thì $T$ nguyên tố khi và chỉ khi $q = 2r + 1$ với $r$ nguyên tố.

Do ở $T$, hai số $p, q$ có vai trò bình đẳng nên các cặp số $(p, q)$ để $T$ nguyên tố là:
- $(p, q) = (3, r + 1)$ hoặc $(p, q) = (r + 1, 3)$ với $r$ nguyên tố sao cho $r + 1$ không chia hết cho $3$.
- $(p, q) = (2, 2r + 1)$ hoặc $(p, q) = (2r + 1, 2)$ với $r$ nguyên tố. $\square$

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương các bạn có lời giải tốt đến từ Quảng Nam, Thanh Hóa, Vĩnh Phúc, Kon Tum, Hà Nội.

## Bài T10/475
Gọi $S$ là số các dãy nhị phân (là dãy chỉ gồm các số $0$ và $1$) có độ dài $n$ (gồm $n$ số) sao cho tổng ba số liên tiếp bất kì trong dãy là số dương. Chứng minh rằng:

$$2\left(\frac{3}{2}\right)^n \le S \le \frac{13}{2} \cdot \left(\frac{20}{9}\right)^n, \quad \forall n \ge 3.$$

**Lời giải.** Gọi $x_n$ là số các dãy có độ dài $n \ge 3$ thỏa mãn điều kiện đầu bài. Xét các dãy $n + 1$ phần tử thỏa mãn điều kiện bài toán. Ta phân chúng thành 3 loại:
1. Các dãy có tận cùng $1$: Dễ thấy số lượng của chúng chính là $x_n$.
2. Các dãy tận cùng $00$ sẽ phải có tận cùng là $100$ để thỏa mãn điều kiện đầu bài, và số các dãy như vậy là $x_{n-2}$.
3. Các dãy tận cùng $10$: Dễ thấy số lượng của chúng chính là $x_{n-1}$.

Như vậy $x_{n+1} = x_n + x_{n-1} + x_{n-2}$. Theo cách đếm trên, dễ thấy $x_3 = 7$, $x_4 = 13$ và $x_5 = 24$. Bằng kiểm tra trực tiếp ta thấy bất đẳng thức của đầu bài đúng cho $n = 3, 4, 5$. Bây giờ ta chứng minh kết luận bài toán bằng quy nạp. Giả sử bất đẳng thức đã cho đúng tới $n \ge 5$:

$$2\left(\frac{3}{2}\right)^k \le x_k \le \frac{13}{2} \cdot \left(\frac{20}{9}\right)^k \quad (k = n - 2, n - 1, n).$$

Cộng theo vế các bất đẳng thức và áp dụng $x_{n+1} = x_n + x_{n-1} + x_{n-2}$, ta có:

$$2\left(\frac{3}{2}\right)^{n-2} + 2\left(\frac{3}{2}\right)^{n-1} + 2\left(\frac{3}{2}\right)^n \le x_{n+1} \le \frac{13}{2}\left(\frac{20}{9}\right)^{n-2} + \frac{13}{2}\left(\frac{20}{9}\right)^{n-1} + \frac{13}{2}\left(\frac{20}{9}\right)^n.$$

Tổng vế trái là $2 \cdot \dfrac{38}{27} \cdot \left(\dfrac{3}{2}\right)^{n+1} > 2 \cdot \left(\dfrac{3}{2}\right)^{n+1}$, còn tổng vế phải là $\dfrac{13}{2} \cdot \dfrac{5949}{8000} \cdot \left(\dfrac{20}{9}\right)^{n+1} < \dfrac{13}{2} \cdot \left(\dfrac{20}{9}\right)^{n+1}$, từ đó ta có $2\left(\dfrac{3}{2}\right)^{n+1} \le x_{n+1} \le \dfrac{13}{2} \cdot \left(\dfrac{20}{9}\right)^{n+1}$. $\square$

*Nhận xét (Vũ Đình Hòa):* Tuyên dương các bạn có lời giải đúng đến từ Quảng Nam, Nghệ An, Thừa Thiên Huế.

## Bài T11/475
Tìm tất cả các hàm $f : \mathbb{R}^+ \to \mathbb{R}^+$ sao cho

$$f\left(\frac{x}{x - y}\right) + f(xf(y)) = f(xf(x)) \qquad (1), \quad \text{với mọi } x > y > 0.$$

**Lời giải.** (Theo đa số các bạn). Nhận xét rằng, từ $(1)$, ta thu được $f$ là đơn ánh. Thật vậy, giả sử $x > y > 0$ và $f(x) = f(y)$. Khi đó từ $(1)$ suy ra $f\left(\dfrac{x}{x - y}\right) = 0$, vô lý. Tiếp theo, ta chứng minh $f(x) \le \dfrac{1}{x}$ với mọi $x \in \mathbb{R}^+$. Giả sử $\exists u \in \mathbb{R}^+$ để $f(u) > \dfrac{1}{u}$. Đặt $u - \dfrac{1}{f(u)} = v \in \mathbb{R}^+$ thì $0 < v < u$ và $\dfrac{u}{u - v} = uf(u)$. Từ $(1)$ suy ra $f(uf(v)) = 0$, mâu thuẫn.

Giả sử $y_2 > y_1 > 0$. Đặt $x = y_2 + \dfrac{1}{f(y_1)} \Leftrightarrow \dfrac{x}{x - y_2} = xf(y_1)$ $(2)$.

Khi đó $x > y_2 > y_1 > 0$ và $f\left(\dfrac{x}{x - y_2}\right) + f(xf(y_2)) = f(xf(x)) = f\left(\dfrac{x}{x - y_1}\right) + f(xf(y_1))$ $(3)$.

Từ $(2)$ và $(3)$ suy ra $f(xf(y_2)) = f\left(\dfrac{x}{x - y_1}\right)$. Do đó $xf(y_2) = \dfrac{x}{x - y_1} \Leftrightarrow x = y_1 + \dfrac{1}{f(y_2)}$. Kết hợp với $(2)$ ta được $\dfrac{1}{f(y_2)} - y_2 = \dfrac{1}{f(y_1)} - y_1$ hay $f(x) = \dfrac{1}{x + c}$ với $c \ge 0$.

Ta chứng minh $c = 0$. Giả sử $c > 0$, khi đó với $x > y > 0$ ta có:

$$f\left(\frac{x}{x - y}\right) + f(xf(y)) = \frac{x - y}{x + c(x - y)} + \frac{y + c}{x + c(y + c)} > \frac{x - y}{x + c(x + c)} + \frac{y + c}{x + c(x + c)} = \frac{x + c}{x + c(x + c)} = f(xf(x)),$$

mâu thuẫn. Vậy $f(x) = \dfrac{1}{x}$. Thử lại, ta thấy hàm này thỏa mãn điều kiện bài ra. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Các bạn Trần Tiến Mạnh (Nghệ An) và Nguyễn Đức Thịnh (Sóc Trăng) có lời giải đúng.

## Bài T12/475
Cho tam giác $ABC$. Đường tròn nội tiếp $(I)$ của tam giác này tiếp xúc với $BC, CA, AB$ tại $D, E, F$ tương ứng. Gọi $B_1, C_1$ lần lượt là giao của các cặp đường thẳng $(AB, DE)$ và $(AC, DF)$. Gọi $H, K$ lần lượt là trực tâm của các tam giác $ABC, AB_1C_1$. Chứng minh rằng đường thẳng $HK$ đi qua điểm $I$.

**Lời giải.** Ta cần có một bổ đề.

*Bổ đề.* Cho bốn điểm $A, B, C, D$, không có ba điểm nào thẳng hàng. $O$ là giao điểm của $AC$ và $BD$. $H, K$ theo thứ tự là trực tâm của các tam giác $ABO, CDO$. Khi đó $HK$ là trục đẳng phương của đường tròn đường kính $AD$ và đường tròn đường kính $BC$. (Bổ đề quen thuộc, không trình bày chứng minh ở đây).

*Trở lại giải bài toán trên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-19-t12-475.svg' | relative_url }}" alt="Minh họa Bài T12/475">
</figure>

Gọi $(M), (N)$ theo thứ tự là đường tròn tâm $M$ đường kính $BC_1$ và đường tròn tâm $N$ đường kính $CB_1$; $P, Q$ theo thứ tự là giao điểm của $IB, IC$ với $DC_1, DB_1$.

Áp dụng bổ đề trên cho bốn điểm $B, C, B_1, C_1$, ta có $HK$ là trục đẳng phương của hai đường tròn $(M)$ và $(N)$ $(1)$.

Dễ thấy $IB, IC, ID$ theo thứ tự vuông góc với $DF, DE, BC$. Do đó:

$$\mathscr{P}_{I/(M)} = \overline{IB} \cdot \overline{IP} = \overline{ID}^2 = \overline{IC} \cdot \overline{IQ} = \mathscr{P}_{I/(N)}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $HK$ đi qua $I$ (đpcm). $\square$

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương các bạn có lời giải đúng đến từ Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Quảng Nam, Lâm Đồng, Kon Tum, Sóc Trăng.

## Bài L1/475
Cho đoạn mạch gồm hộp kín $X$ và $Y$. Trong đó, hộp $X$ chứa cuộn dây, hộp $Y$ chứa tụ điện $C$ và một trong hai phần tử điện trở thuần $R$ hoặc cuộn cảm thuần mắc nối tiếp. Người ta nối hai đầu hộp $X$ với một điện áp không đổi $U = 12\text{ (V)}$ thì dòng điện chạy qua có cường độ $I_1 = 0{,}3\text{ (A)}$; sau đó thay nguồn điện không đổi trên bằng điện áp $u = 12\sqrt{2}\cos\omega t\text{ (V)}$ vào hai đầu hộp $X$ thì cường độ dòng điện hiệu dụng chạy qua đoạn mạch là $I_2 = 0{,}15\text{ (A)}$. Lấy $X$ mắc nối tiếp với $Y$ và đặt điện áp xoay chiều trên vào hai đầu đoạn mạch. Khi điện áp tức thời giữa hai đầu cuộn dây $X$ bằng một nửa giá trị cực đại của nó và bằng $3\sqrt{6}\text{ (V)}$ đang giảm thì điện áp tức thời giữa hai đầu đoạn mạch là $6\sqrt{6}\text{ (V)}$ và đang giảm. Tính công suất tiêu thụ của mạch khi đó.

**Lời giải.** Biểu diễn giản đồ vectơ như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-20-l1-475-vector.svg' | relative_url }}" alt="Giản đồ vectơ Bài L1/475">
</figure>

Cuộn dây $X$ không thuần cảm, có điện trở $r = \dfrac{U_1}{I_1} = 40\ (\Omega)$, $Z_X = \sqrt{r^2 + Z_L^2} = \dfrac{U_2}{I_2} = 80\ (\Omega) \Rightarrow$ cảm kháng của cuộn dây $X$ là $Z_L = 40\sqrt{3}\ (\Omega)$.

Biểu diễn giản đồ vectơ cho hai đoạn mạch nối tiếp nhau, suy ra $Y$ phải chứa $R$ và $C$. Do $Z_L = \sqrt{3}r$ nên $\vec{U}_X$ nhanh pha hơn $i$ một góc $60^\circ$. Tại thời điểm $t$: $U_{X0} = 6\sqrt{6}\text{ (V)} \Rightarrow$ góc tạo bởi $Ox$ và $\vec{U}_{X0}$ bằng $60^\circ$ nên trục $Ox$ trùng với trục $\vec{I} \Rightarrow$ trục $\vec{U}_R$ và $\vec{U}_r$ trùng nhau trên $Ox$.

Ta có: $u_X + u_Y = u \Rightarrow u_Y = 3\sqrt{6}\text{ (V)} \Rightarrow U_{R0} = U_{r0} = 3\sqrt{6}\text{ (V)} \Rightarrow U_R = U_r = 3\sqrt{3}\text{ (V)} \Rightarrow R = r = 40\ (\Omega)$.

Công suất tiêu thụ của mạch là:

$$P = \frac{(U_R + U_r)^2}{R + r} = \frac{108}{80} = 1{,}35\text{ (W)}. \quad \square$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Rất tiếc bài khó nên không có bạn nào gửi lời giải cho bài Vật lí này.

## Bài L2/475
Một khối lập phương đặc, đồng chất cạnh $2a$. Trượt đều không ma sát, vận tốc $v_0$ trên mặt bàn nhẵn – nằm ngang, ở cạnh bàn có một gờ nhỏ. Với điều kiện nào của $v_0$ để vật có thể rơi khỏi bàn? Giả sử kích thước gờ rất nhỏ không làm sai lệch đáng kể chuyển động quay của vật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-21-l2-475-cube.svg' | relative_url }}" alt="Khối lập phương trượt tới gờ nhỏ Bài L2/475">
</figure>

**Lời giải.** Bảo toàn mô men động lượng đối với trục nằm ngang đi qua gờ:

$$mv_0 \cdot a = I\omega \qquad (1)$$

trong đó $\omega$ là tốc độ góc của vật ngay sau va chạm vào gờ. Để vật rơi khỏi bàn thì động năng ngay sau va chạm phải lớn hơn thế năng khi khối tâm của vật ở vị trí cao nhất:

$$I\frac{\omega^2}{2} > mga(\sqrt{2} - 1). \qquad (2)$$

Theo định lý Steiner – Huygens ta có:

$$I = I_G + m(a\sqrt{2})^2 = \frac{2}{3}ma^2 + m(a\sqrt{2})^2 = \frac{8}{3}ma^2. \qquad (3)$$

Từ $(1), (2)$ và $(3)$ ta tìm được:

$$v_0 > 4\sqrt{\left(\frac{\sqrt{2} - 1}{3}\right)ag}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc bài này không có bạn nào gửi lời giải.
