---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 359)"
slug: "12-giai-bai-ky-truoc-359"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Minh Hà, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Nguyễn Anh Dũng, Vũ Kim Thủy, Nguyễn Xuân Bình, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Hồ Quang Vinh, Nguyễn Đăng Phất, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 363
month: "09"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/363/12-giai-bai-ky-truoc-359/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/359 (Lớp 6)

*Tính tổng gồm 2005 số hạng*

$$S = \frac{2^2}{1 \cdot 3} + \frac{3^2}{2 \cdot 4} + \frac{4^2}{3 \cdot 5} + \cdots + \frac{2006^2}{2005 \cdot 2007}.$$

**Lời giải.** Ta thấy $(n + 1)^2 = n(n + 2) + 1$ nên

$$\frac{(n + 1)^2}{n(n + 2)} = 1 + \frac{1}{n(n + 2)} = 1 + \frac{1}{2}\left(\frac{1}{n} - \frac{1}{n + 2}\right) \qquad (1)$$

Thay $n$ lần lượt bằng $1, 2, \ldots, 2004, 2005$ vào (1) rồi cộng lại ta được:

$$S = 2005 + \frac{1}{2}\left(1 - \frac{1}{3} + \frac{1}{2} - \frac{1}{4} + \frac{1}{3} - \frac{1}{5} + \cdots + \frac{1}{2004} - \frac{1}{2006} + \frac{1}{2005} - \frac{1}{2007}\right)$$

$$= 2005 + \frac{1}{2}\left(\frac{3}{2} - \frac{1}{2006} - \frac{1}{2007}\right) = 2005\frac{3017525}{4026042}. \quad \square$$

*Nhận xét (Việt Hải).* Một số bạn đã nêu và giải bài toán tổng quát: $S = \dfrac{2^2}{1 \cdot 3} + \dfrac{3^2}{2 \cdot 4} + \cdots + \dfrac{(n + 1)^2}{n(n + 2)} = \dfrac{n(4n^2 + 15n + 13)}{4(n + 1)(n + 2)}$. (Nhiều học sinh THCS ở Vĩnh Phúc, Bắc Ninh, Bắc Giang, Hải Dương, Ninh Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định, Bình Phước gửi lời giải tốt.)

## Bài T2/359 (Lớp 7)

*Cho tam giác $ABC$ vuông cân tại $A$. Trên đường thẳng $AC$ lấy điểm $M$ tùy ý. Đường vuông góc với $BC$ qua $M$ cắt đường thẳng $BC$ tại $H$. Gọi $I$ là trung điểm của $BM$. Tính số đo của góc $HAI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t2-359.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/359">
</figure>

**Lời giải.** Có năm trường hợp cần xem xét: (1) $M \equiv A$; (2) $M \equiv C$; (3) $M$ thuộc đoạn $AC$; (4) $M$ thuộc tia đối của tia $AC$; (5) $M$ thuộc tia đối của tia $CA$. Trong các trường hợp 1 và 2 dễ thấy $\widehat{HAI} = 45^\circ$; trường hợp 4 và 5 tương tự trường hợp 3.

Xét trường hợp 3: Vì các tam giác $ABM, HBM$ vuông tại $A, H$ và $IB = IM$ nên $IA = IB = IH \Rightarrow \triangle IAH$ cân tại $I$ (1). Mặt khác, do các tam giác $IAB, IHB$ cân tại $I$:

$$\widehat{AIH} = \widehat{AIM} + \widehat{HIM} = 2\widehat{ABI} + 2\widehat{HBI} = 2(\widehat{ABI} + \widehat{HBI}) = 2\widehat{ABC} = 90^\circ \qquad (2)$$

Từ (1) và (2) suy ra $\triangle IAH$ vuông cân tại $I$, nên $\widehat{HAI} = 45^\circ$. $\square$

*Nhận xét (Nguyễn Minh Hà).* Rất ít bạn nhận thấy cần phải xét đủ năm trường hợp vị trí điểm $M$. (Khen ngợi các học sinh ở Phú Thọ, Vĩnh Phúc, Quảng Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh.)

## Bài T3/359

*Chứng minh rằng tồn tại vô số các số nguyên dương $n$ sao cho $n!$ chia hết cho $n^2 + 1$.*

**Lời giải.** *(Theo Nguyễn Ngọc Quý, Lê Thị Tuyết Mai, 8A1, THCS Yên Lạc, Vĩnh Phúc.)*

Xét số tự nhiên $n = 2(5k + 1)^2$ với $k \in \mathbb{N}^*$. Ta có:

$$n^2 + 1 = 4(5k + 1)^4 + 1 = \big(2(5k + 1)^2 + 1\big)^2 - \big(2(5k + 1)\big)^2$$

$$= \big(2(5k + 1)^2 + 1 - 2(5k + 1)\big)\big(2(5k + 1)^2 + 1 + 2(5k + 1)\big) = 5(50k^2 + 10k + 1)(10k^2 + 6k + 1).$$

Với $k \in \mathbb{N}^*$ thì $5 < 10k^2 + 6k + 1 < 50k^2 + 10k + 1 < 50k^2 + 20k + 2 = 2(5k + 1)^2 = n$. Do đó $n! \;\vdots\; (n^2 + 1)$. Vì có vô số $k \in \mathbb{N}^*$ nên tồn tại vô số số nguyên dương $n$ thỏa mãn. $\square$

*Nhận xét (Trần Hữu Nam).* Các chứng minh chủ yếu dựa trên nhận xét: nếu $n^2 + 1 = a_1 a_2 a_3$ với $a_1 < a_2 < a_3 < n$ thì $n! \;\vdots\; (n^2 + 1)$. (Khen ngợi các bạn ở Phú Thọ, Hà Nam, Hải Dương, Nghệ An.)

## Bài T4/359

*Cho ba số dương $a, b, c$ thỏa mãn điều kiện $a + b + c = abc$. Chứng minh rằng*

$$\frac{a}{b^3} + \frac{b}{c^3} + \frac{c}{a^3} \ge 1.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy cho hai số dương:

$$\frac{a}{b^3} + \frac{1}{ab} \ge 2\sqrt{\frac{a}{b^3} \cdot \frac{1}{ab}} = \frac{2}{b^2}; \quad \frac{b}{c^3} + \frac{1}{bc} \ge \frac{2}{c^2}; \quad \frac{c}{a^3} + \frac{1}{ac} \ge \frac{2}{a^2};$$

$$\frac{1}{a^2} + \frac{1}{b^2} \ge \frac{2}{ab}; \quad \frac{1}{b^2} + \frac{1}{c^2} \ge \frac{2}{bc}; \quad \frac{1}{c^2} + \frac{1}{a^2} \ge \frac{2}{ac}.$$

Cộng theo vế 6 bất đẳng thức trên rồi rút gọn ta được:

$$\frac{a}{b^3} + \frac{b}{c^3} + \frac{c}{a^3} \ge \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} = \frac{a + b + c}{abc} = 1.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \sqrt{3}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Một số bạn nêu và chứng minh bài toán tổng quát cho $n$ số dương $a_1 + \cdots + a_n = a_1 \cdots a_n$: $\dfrac{a_1}{a_2^n} + \dfrac{a_2}{a_3^n} + \cdots + \dfrac{a_n}{a_1^n} \ge 1$ (dấu bằng tại $a_1 = \cdots = a_n = \sqrt[n-1]{n}$). (Khen ngợi các học sinh giải tốt trên cả nước.)

## Bài T5/359

*Giải phương trình*

$$\frac{4}{x} + \sqrt{x - \frac{1}{x}} = x + \sqrt{2x - \frac{5}{x}} \qquad (1)$$

**Lời giải.** Điều kiện $x \ne 0$, $x - \dfrac{1}{x} \ge 0$ và $2x - \dfrac{5}{x} \ge 0$, giải ra được:

$$x \ge \sqrt{\frac{5}{2}} \quad \text{hoặc} \quad -1 \le x < 0 \qquad (2)$$

Phương trình (1) tương đương với $\sqrt{x - \dfrac{1}{x}} - \sqrt{2x - \dfrac{5}{x}} = x - \dfrac{4}{x}$.

Đặt $u = \sqrt{x - \dfrac{1}{x}} \ge 0$, $v = \sqrt{2x - \dfrac{5}{x}} \ge 0$. Ta có $u - v = x - \dfrac{4}{x}$ (3) và $v^2 - u^2 = \left(2x - \dfrac{5}{x}\right) - \left(x - \dfrac{1}{x}\right) = x - \dfrac{4}{x}$ (4).

Từ (3) và (4) suy ra $v^2 - u^2 = u - v \Leftrightarrow (u - v)(u + v + 1) = 0$. Vì $u + v + 1 > 0$ nên $u = v$. Từ (3) suy ra $x - \dfrac{4}{x} = 0 \Leftrightarrow x^2 = 4 \Leftrightarrow x = \pm 2$.

Thử lại theo (2), $x = -2$ loại, $x = 2$ thỏa mãn. Vậy phương trình có nghiệm duy nhất $x = 2$. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Cách khác: biến đổi về $\left(x - \dfrac{4}{x}\right)\left(\sqrt{x - \dfrac{1}{x}} + \sqrt{2x - \dfrac{5}{x}} + 1\right) = 0$ hoặc $\left(\sqrt{x - \dfrac{1}{x}} + \dfrac{1}{2}\right)^2 = \left(\sqrt{2x - \dfrac{5}{x}} + \dfrac{1}{2}\right)^2$.

## Bài T6/359

*Cho tam giác $ABC$ vuông tại $A$ với $AB < AC$, $BC = 2 + 2\sqrt{3}$ và bán kính đường tròn nội tiếp tam giác bằng $1$. Tính số đo các góc $B$ và $C$ của tam giác $ABC$.*

**Lời giải.**

*Cách 1 (h. 1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t6-359-h1.svg' | relative_url }}" alt="Hình 1 — Lời giải Cách 1 Bài T6/359">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $AC + AB = AH + AI + CH + IB = 2 + CK + BK = 2 + BC = 4 + 2\sqrt{3}$ (1). Mà $AC^2 + AB^2 = BC^2 = 16 + 8\sqrt{3}$. Còn $AC^2 + AB^2 + 2AC \cdot AB = 28 + 16\sqrt{3}$, nên $AC \cdot AB = 6 + 4\sqrt{3}$ (2).

Từ (1) và (2) cùng với $AB < AC$ suy ra $AC = 3 + \sqrt{3}$, $AB = 1 + \sqrt{3}$. Do đó $\sin C = \dfrac{AB}{BC} = \dfrac{1 + \sqrt{3}}{2(1 + \sqrt{3})} = \dfrac{1}{2}$, suy ra $\widehat{C} = 30^\circ$ và $\widehat{B} = 60^\circ$.

*Cách 2 (h. 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t6-359-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải Cách 2 Bài T6/359">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $BM = BN = x$, $CN = CP = y$. Ta có $AM = AP = 1$ và $x + y = 2 + 2\sqrt{3}$. Từ công thức diện tích:

$$(x + 1)(y + 1) = 2S_{ABC} = IM \cdot AB + IN \cdot BC + IP \cdot CA = 2(x + y) + 2 \Rightarrow xy = x + y + 1 = 3 + 2\sqrt{3}.$$

Kết hợp với $x + y = 2 + 2\sqrt{3}$ và $x < y$ ta có $x = \sqrt{3}$, $y = 2 + \sqrt{3}$. Suy ra $AB = x + 1 = \sqrt{3} + 1 = \dfrac{1}{2}BC$. Vậy $\widehat{C} = 30^\circ$, $\widehat{B} = 60^\circ$. $\square$

*Nhận xét (Vũ Kim Thủy).* Nhiều bạn tính toán đại số rất dài dòng. (Khen ngợi các bạn có lời giải gọn đẹp.)

## Bài T7/359

*Cho tam giác nhọn $ABC$, $AG$ là đường cao và $H$ là trực tâm của tam giác đó. Gọi $D$ là trung điểm của $BC$. Các đường tròn đường kính $BC$ và $AD$ cắt nhau tại $E$ và $F$. Chứng minh rằng: (1) Đường tròn đi qua ba điểm $H, E, G$ và đường tròn đi qua ba điểm $H, F, G$ đều tiếp xúc với đường tròn đường kính $BC$; (2) Ba điểm $H, E, F$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t7-359.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/359">
</figure>

**Lời giải.**

a) Gọi $BB', CC', AG$ là các đường cao của $\triangle ABC$. Vì $E, F$ thuộc đường tròn đường kính $AD$ nên $\widehat{AED} = \widehat{AFD} = 90^\circ \Rightarrow AE, AF$ là các tiếp tuyến của đường tròn $(D)$ đường kính $BC$ (1).

Mặt khác, $\widehat{BB'C} = \widehat{BC'C} = 90^\circ$ nên $B', C'$ cũng thuộc $(D)$, do đó $AE^2 = AC' \cdot AB$ (2). Tứ giác $BC'HG$ nội tiếp nên $AC' \cdot AB = AH \cdot AG$ (3). Từ (2) và (3) suy ra $AE^2 = AH \cdot AG$, do đó $AE$ là tiếp tuyến của đường tròn $(HEG)$ (4). Từ (1) và (4) suy ra đường tròn $(HEG)$ và đường tròn $(D)$ tiếp xúc với nhau tại $E$. Tương tự, đường tròn $(HFG)$ tiếp xúc với $(D)$ tại $F$.

b) Từ $AE^2 = AH \cdot AG \Rightarrow \dfrac{AE}{AH} = \dfrac{AG}{AE} \Rightarrow \triangle AEH \sim \triangle AGE \Rightarrow \widehat{AHE} = \widehat{AEG}$ (5). Tương tự $\widehat{AHF} = \widehat{AFG}$ (6). Từ (5) và (6) suy ra $\widehat{AHE} + \widehat{AHF} = \widehat{AEG} + \widehat{AFG} = 180^\circ$ (vì $AEGF$ nội tiếp đường tròn đường kính $AD$). Vậy $E, H, F$ thẳng hàng. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Ngoài cách trên, có thể nhận xét $H$ có cùng phương tích đối với hai đường tròn đường kính $BC$ và $AD$ (do $HB \cdot HB' = HA \cdot HG$), suy ra $H$ thuộc trục đẳng phương $EF$ của hai đường tròn này.

## Bài T8/359

*Tìm giá trị lớn nhất của biểu thức*

$$P(x_1, x_2, \ldots, x_n) = x_1^3 x_2^2 + x_2^3 x_3^2 + \cdots + x_n^3 x_1^2 + n^{2(n-1)} x_1^3 x_2^3 \ldots x_n^3$$

*trong đó $x_1, x_2, \ldots, x_n$ là các số không âm có tổng bằng $1$ và $n$ là số tự nhiên lớn hơn $2$.*

**Lời giải.** *(Theo Nguyễn Văn Thạch, 11 Toán, THPT chuyên Bắc Ninh.)*

Không mất tính tổng quát giả sử $x_1 = \max\{x_1, x_2, \ldots, x_n\}$. Ta chứng minh

$$P(x_1, x_2, \ldots, x_n) \le P(x_1, x_2 + x_3 + \cdots + x_n, 0, \ldots, 0).$$

Thật vậy:

$$P(x_1, x_2 + \cdots + x_n, 0, \ldots, 0) = x_1^3 (x_2 + \cdots + x_n)^2 \ge 2x_1^3(x_2 x_3 + x_3 x_4 + \cdots + x_{n-1} x_n) + x_1^3 x_2^2 + x_1^3 x_n^2$$

$$\ge x_1^3(x_2 x_3 + x_3 x_4 + \cdots + x_{n-1} x_n) + (x_2^3 x_3^2 + x_3^3 x_4^2 + \cdots + x_{n-1}^3 x_n^2) + x_1^3 x_2^2 + x_n^3 x_1^2$$

$$\ge x_1^3 x_2 x_3 + x_1^3 x_2^2 + x_2^3 x_3^2 + \cdots + x_{n-1}^3 x_n^2 + x_n^3 x_1^2.$$

Do đó ta cần chứng minh $x_1^3 x_2 x_3 \ge n^{2(n-1)} x_1^3 x_2^3 \ldots x_n^3$ (1). Với $n = 3$, (1) trở thành $x_2^2 x_3^2 \le \dfrac{1}{3^4} \Leftrightarrow x_2 x_3 \le \dfrac{1}{9}$, đúng vì $x_2 x_3 \le \left(\dfrac{x_2 + x_3}{2}\right)^2 \le \left(\dfrac{x_1 + x_2 + x_3}{3}\right)^2 = \dfrac{1}{9}$. Với $n \ge 3$, (1) tương đương với $x_2^2 x_3^2 x_4^3 \ldots x_n^3 \le \dfrac{1}{n^{2(n-1)}}$ (2). Theo bất đẳng thức AM–GM:

$$x_2^2 x_3^2 x_4^3 \ldots x_n^3 \le (x_2 x_3 \ldots x_n)^2 \le \left(\frac{x_2 + \cdots + x_n}{n - 1}\right)^{2(n-1)} \le \left(\frac{x_1 + \cdots + x_n}{n}\right)^{2(n-1)} = \frac{1}{n^{2(n-1)}}.$$

Vậy (2) đúng. Thành thử

$$P(x_1, \ldots, x_n) \le x_1^3(x_2 + \cdots + x_n)^2 = 108\left(\frac{x_1}{3}\right)^3 \left(\frac{x_2 + \cdots + x_n}{2}\right)^2 \le 108\left(\frac{x_1 + \cdots + x_n}{5}\right)^5 = \frac{108}{3125}.$$

Dấu bằng đạt được khi $x_1 = \dfrac{3}{5}$, $x_2 = \dfrac{2}{5}$, $x_3 = \cdots = x_n = 0$. Vậy $\max P = \dfrac{108}{3125}$. $\square$

*Nhận xét (Đặng Hùng Thắng).* Khen ngợi các học sinh chuyên ở Vĩnh Phúc, Hải Dương, Đắk Lắk, Cần Thơ, Kiên Giang gửi lời giải tốt.

## Bài T9/359

*Giải hệ phương trình*

$$\begin{cases} 20\left(x + \dfrac{1}{x}\right) = 11\left(y + \dfrac{1}{y}\right) = 2007\left(z + \dfrac{1}{z}\right) \\ xy + yz + zx = 1. \end{cases}$$

**Lời giải.** Điều kiện $x, y, z \ne 0$. Từ phương trình đầu suy ra $x, y, z$ cùng dấu, nên $x + y \ne 0, y + z \ne 0, z + x \ne 0$. Ta có:

$$20\left(x + \frac{1}{x}\right) = 20\frac{x^2 + xy + yz + zx}{x} = \frac{20(x + y)(x + z)}{x},$$

tương tự cho $y$ và $z$. Suy ra:

$$\frac{20(x + y)(x + z)}{x} = \frac{11(x + y)(y + z)}{y} = \frac{2007(z + y)(x + z)}{z}$$

$$\Leftrightarrow \begin{cases} 20(x + z)y = 11(y + z)x \\ 20(x + y)z = 2007(z + y)x \end{cases} \Leftrightarrow \begin{cases} 9xy + 20yz - 11xz = 0 \\ 2007xy - 20yz + 1987xz = 0. \end{cases}$$

Kết hợp với $xy + yz + zx = 1$ suy ra $xy = -\dfrac{988}{1019}$, tức $x, y$ trái dấu — mâu thuẫn. Vậy hệ phương trình vô nghiệm. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Có thể giải bằng lượng giác hóa: đặt $x = \tan A, y = \tan B, z = \tan C$ với $A + B + C = \dfrac{\pi}{2} + k\pi$, suy ra $\dfrac{20}{\sin 2A} = \dfrac{11}{\sin 2B} = \dfrac{2007}{\sin 2C}$ và dẫn đến $-1958y = 2038z$ (mâu thuẫn vì $y, z$ cùng dấu).

## Bài T10/359

*Tìm giới hạn tại $x = 0$ của hàm số*

$$\frac{\sqrt{\dfrac{\cos 2x + \sqrt[3]{1 + 3x}}{2}} - \sqrt[3]{\dfrac{\cos 3x + 3\cos x - \ln(1 + x)^4}{4}}}{x}.$$

**Lời giải.** Đặt

$$A = \frac{\cos 2x + \sqrt[3]{1 + 3x}}{2} = \cos^2 x + \frac{\sqrt[3]{1 + 3x} - 1}{2}, \qquad B = \frac{\cos 3x + 3\cos x - \ln(1 + x)^4}{4} = \cos^3 x - \ln(1 + x).$$

Ta có:

$$\frac{\sqrt{A} - \cos x}{x} = \frac{A - \cos^2 x}{x(\sqrt{A} + \cos x)} = \frac{1}{2(\sqrt{A} + \cos x)} \cdot \frac{\sqrt[3]{1 + 3x} - 1}{x}$$

$$= \frac{3}{2} \cdot \frac{1}{(\sqrt{A} + \cos x)\left(\sqrt[3]{(1 + 3x)^2} + \sqrt[3]{1 + 3x} + 1\right)} \xrightarrow{x \to 0} \frac{3}{2} \cdot \frac{1}{2 \cdot 3} = \frac{1}{4} \qquad (1)$$

(do $\lim_{x \to 0} A = 1$). Trong khi đó:

$$\frac{\cos x - \sqrt[3]{B}}{x} = \frac{\cos^3 x - B}{x\left(\cos^2 x + \cos x\sqrt[3]{B} + \sqrt[3]{B^2}\right)} = \frac{\ln(1 + x)^{1/x}}{\cos^2 x + \cos x\sqrt[3]{B} + \sqrt[3]{B^2}} \xrightarrow{x \to 0} \frac{1}{1 + 1 + 1} = \frac{1}{3} \qquad (2)$$

(do $\lim_{x \to 0} B = 1$ và $\lim_{x \to 0} \dfrac{\ln(1 + x)}{x} = 1$). Từ (1) và (2) suy ra giới hạn cần tìm bằng $\dfrac{1}{4} + \dfrac{1}{3} = \dfrac{7}{12}$. $\square$

*Nhận xét (Nguyễn Minh Đức).* Để khẳng định $\lim_{x \to 0} \dfrac{\ln(1 + x)}{x} = 1$ chặt chẽ, ta dùng định lí Lagrange: $\dfrac{\ln(1 + x) - \ln(1 + 0)}{x - 0} = \dfrac{1}{1 + c} \to 1$ khi $x \to 0$.

## Bài T11/359

*Cho tam giác $ABC$. Đường tròn $(O_1)$ nằm trong tam giác và tiếp xúc với các cạnh $AB, AC$. Đường tròn $(O_2)$ đi qua $B, C$ và tiếp xúc ngoài với đường tròn $(O_1)$ tại $T$. Chứng minh rằng phân giác của góc $BTC$ đi qua tâm đường tròn nội tiếp của tam giác $ABC$.*

**Lời giải.**

- **Bổ đề (Định lí Ptolemy mở rộng).** *Cho $\triangle ABC$ nội tiếp $(O)$. Đường tròn $(O')$ tiếp xúc với $(O)$ tại một điểm $M$ thuộc cung $BC$ không chứa $A$. Từ $A, B, C$ kẻ tới $(O')$ các tiếp tuyến $AA', BB', CC'$. Khi đó $BC \cdot AA' = CA \cdot BB' + AB \cdot CC'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t11-359-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh định lí Ptolemy mở rộng (Bài T11/359)">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Xét $(O)$ và $(O')$ tiếp xúc ngoài tại $M$ (tiếp xúc trong tương tự). $MA, MB, MC$ cắt $(O')$ tại $X, Y, Z$ (h. 1). Khi đó $YZ \parallel BC, XZ \parallel AC, XY \parallel AB$. Theo định lí Thales: $\dfrac{AX}{AM} = \dfrac{BY}{BM} = \dfrac{CZ}{CM}$ (1). Lại có $AA'^2 = AX \cdot AM$, $BB'^2 = BM \cdot BY$, $CC'^2 = CM \cdot CZ$ (2). Từ (1) và (2) suy ra $\dfrac{AA'}{AM} = \dfrac{BB'}{BM} = \dfrac{CC'}{CM}$. Kết hợp định lí Ptolemy cho tứ giác nội tiếp $MCAB$ ($BC \cdot MA = CA \cdot MB + AB \cdot MC$) ta có $BC \cdot AA' = CA \cdot BB' + AB \cdot CC'$.

- **Trở lại bài toán.** Gọi $M, N$ là giao điểm thứ hai của $AB, AC$ với $(O_2)$; $(O_1)$ tiếp xúc $AB, AC$ tại $K, H$; $I$ là tâm nội tiếp $\triangle ABC$; $E, F$ là giao điểm của $BI, CI$ với $(O_2)$; $R, r$ là bán kính của $(O_2), (O_1)$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t11-359-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải Bài T11/359">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $BE$ là phân giác $\widehat{ABC}$ nên $EM = EC$. Áp dụng bổ đề trên cho $\triangle CME$ với $(O_1)$: $CM \cdot d + EC \cdot MK = EM \cdot CH$ ($d$ là độ dài tiếp tuyến từ $E$ đến $(O_1)$), suy ra $d^2 = EC^2\left(\dfrac{CH - MK}{CM}\right)^2$ (3).

Áp dụng định lí Stewart cho $\triangle O_1EO_2$:

$$O_1E^2 \cdot R + R^2 \cdot r = ET^2(R + r) + Rr(R + r) \Leftrightarrow ET^2(R + r) = R(O_1E^2 - r^2) = R d^2 \qquad (4)$$

Từ (3) và (4) suy ra $\dfrac{ET^2}{EC^2} = \dfrac{R}{R + r}\left(\dfrac{CH - MK}{CM}\right)^2$. Tương tự $\dfrac{FT^2}{FB^2} = \dfrac{R}{R + r}\left(\dfrac{BK - NH}{BN}\right)^2$. Mặt khác $\triangle ABN \sim \triangle ACM \Rightarrow \dfrac{AC - AM}{CM} = \dfrac{AB - AN}{BN} \Rightarrow \dfrac{CH - MK}{CM} = \dfrac{BK - NH}{BN}$ (do $AH = AK$).

Từ đó $\dfrac{ET}{EC} = \dfrac{FT}{FB} \Rightarrow \dfrac{\sin\widehat{EBT}}{\sin\widehat{EBC}} = \dfrac{\sin\widehat{FCT}}{\sin\widehat{FCB}}$. Dựng phân giác $TD$ của $\widehat{BTC}$ ($D \in BC$), ta có $\dfrac{\sin\widehat{EBT}}{\sin\widehat{EBC}} \cdot \dfrac{\sin\widehat{FCB}}{\sin\widehat{FCT}} \cdot \dfrac{\sin\widehat{DTC}}{\sin\widehat{DTB}} = 1$. Theo định lí Ceva dạng lượng giác, $TD, BE, CF$ đồng quy tại $I$. Vậy phân giác $\widehat{BTC}$ đi qua $I$. $\square$

*Nhận xét (Hồ Quang Vinh).* Hai bạn Lương Thu Hương (Thái Bình) và Đỗ Đức Tài (Hải Dương) chỉ ra đây là bài thi Olympic Iran 1999 (Vòng 3).

## Bài T12/359

*Cho tứ diện $A_1A_2A_3A_4$ có các cặp cạnh đối diện vuông góc với nhau mà trực tâm của nó nằm trong tứ diện. Xác định vị trí điểm $M$ trong không gian sao cho tổng $S_1 \cdot MA_1 + S_2 \cdot MA_2 + S_3 \cdot MA_3 + S_4 \cdot MA_4$ đạt giá trị bé nhất, trong đó $S_i$ là diện tích mặt đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-t12-359.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/359 — Tứ diện trực tâm">
</figure>

**Lời giải 1.** Gọi $H$ là trực tâm tứ diện $A_1A_2A_3A_4$; theo giả thiết $H \in [A_1A_2A_3A_4]$. Kí hiệu độ dài đường cao $A_iA_i'$ là $h_i$ và khoảng cách $MM_i'$ từ $M$ đến mặt đối diện $A_i$ là $d_i$. Với mọi $M$ thuộc miền tứ diện ta có $MA_i \ge h_i - d_i$ (1) (đẳng thức khi $M \in [A_iA_i']$). Do đó:

$$f(M) = \sum_{i=1}^4 S_i \cdot MA_i \ge \sum_{i=1}^4 S_i(h_i - d_i) = \sum_{i=1}^4 S_i h_i - \sum_{i=1}^4 S_i d_i = 4(3V) - 3V = 9V,$$

với $V = \dfrac{1}{3}S_i h_i$ là thể tích tứ diện. Đẳng thức xảy ra khi và chỉ khi $M \equiv H$.

**Lời giải 2 (cho mọi $M$ trong không gian).** Ta có $MA_i \cdot HA_i \ge \overrightarrow{MA_i} \cdot \overrightarrow{HA_i}$ với mọi $M$. Suy ra:

$$f(M) = \sum_{i=1}^4 S_i \frac{MA_i \cdot HA_i}{HA_i} \ge \sum_{i=1}^4 \frac{S_i}{HA_i}\left(\overrightarrow{MH} + \overrightarrow{HA_i}\right)\cdot\overrightarrow{HA_i} = \sum_{i=1}^4 S_i HA_i + \left(\sum_{i=1}^4 S_i \frac{\overrightarrow{HA_i}}{HA_i}\right)\cdot\overrightarrow{MH}.$$

Vì $H$ thuộc miền tứ diện và theo định lí "con nhím" trong không gian, $\displaystyle\sum_{i=1}^4 S_i \dfrac{\overrightarrow{HA_i}}{HA_i} = \sum_{i=1}^4 S_i \vec{e}_i = \vec{0}$. Do đó $f(M) \ge \displaystyle\sum_{i=1}^4 S_i HA_i = 9V$, đạt được khi và chỉ khi $M \equiv H$. $\square$

*Nhận xét (Nguyễn Đăng Phất).* Bài toán đòi hỏi thiết yếu giả thiết trực tâm $H$ nằm trong tứ diện; nếu $H$ nằm ngoài tứ diện thì định lí "con nhím" đổi dấu ở thành phần tương ứng và điểm cực tiểu trùng với đỉnh đối diện mặt có diện tích lớn nhất. Đây là trường hợp đặc biệt của bài toán tìm điểm Fermat có trọng số của hệ điểm.

## Bài L1/359

*Hai xe lăn $A$ và $B$ có khối lượng $m_1 = 1\text{ kg}$ và $m_2 = 2m_1$ chuyển động không ma sát trên mặt nằm ngang. Một lò xo có độ cứng $k$, chiều dài tự nhiên $l_0 = 10\text{ cm}$ nối giữa hai xe. Đưa hai xe lại gần nhau cho lò xo nén còn một nửa rồi buông ra. Xe thứ nhất chuyển động với vận tốc $1\text{ m/s}$. Xác định độ cứng $k$ của lò xo.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-l1-359.svg' | relative_url }}" alt="Hình vẽ Bài L1/359 — Hai xe lăn A, B và lò xo">
</figure>

**Lời giải.** Áp dụng định luật bảo toàn động lượng:

$$m_1 v_A - m_2 v_B = 0 \Leftrightarrow v_B = \frac{m_1 v_A}{m_2} = \frac{v_A}{2} \qquad (1)$$

Áp dụng định luật bảo toàn cơ năng:

$$\frac{m_1 v_A^2}{2} + \frac{m_2 v_B^2}{2} = \frac{k \Delta l^2}{2} = \frac{k(l_0/2)^2}{2} = \frac{k l_0^2}{8} \qquad (2)$$

Từ (1) và (2) tìm được $k = 600\text{ N/m}$. $\square$ *(Nguyễn Xuân Quang)*

## Bài L2/359

*Cho mạch điện như hình vẽ. Nguồn điện có hiệu điện thế không đổi $U = 12\text{ V}$. Hai bóng đèn giống nhau ghi $6\text{ V} - 3\text{ W}$. Thanh dẫn $MN$ dài, đồng chất, tiết diện đều. Vị trí nối các bóng đèn với thanh là $X$ và $Y$ có thể di chuyển dọc theo thanh sao cho $MX = NY$. Khi thay đổi vị trí $X, Y$ thấy xảy ra hai trường hợp các đèn đều sáng bình thường nhưng công suất tiêu thụ trên toàn mạch ngoài trong hai trường hợp sai khác nhau $1{,}2$ lần. Tìm điện trở toàn phần của thanh $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/giai-l2-359.svg' | relative_url }}" alt="Hình vẽ Bài L2/359 — Mạch điện thanh dẫn MN và hai bóng đèn">
</figure>

**Lời giải.** Gọi $R$ là điện trở toàn phần của thanh $MN$, $P_{\text{đ}} = 3\text{ W}$, $U_{\text{đ}} = 6\text{ V}$.

- **Trường hợp 1:** $X$ và $Y$ trùng nhau tại trung điểm thanh. Khi đó $R_{MX} = R_{NY} = \dfrac{R}{2}$. Công suất tiêu thụ toàn mạch là:

$$P_1 = 2P_{\text{đ}} + 4\frac{U_{\text{đ}}^2}{R} \qquad (1)$$

- **Trường hợp 2:** $X, Y$ ở hai vị trí sao cho $MX = NY > \dfrac{MN}{2}$. Khi đó có mạch cầu cân bằng với $R_{MY} = R_{NX} = R_{\text{đ}}$. Công suất tiêu thụ toàn mạch là:

$$P_2 = 2P_{\text{đ}} + 2\frac{U_{\text{đ}}^2}{R_{MY}} = 2P_{\text{đ}} + 2\frac{U_{\text{đ}}^2}{R_{NX}} = 4P_{\text{đ}} \qquad (2)$$

Theo đề bài $P_2 = 1{,}2 P_1$ (3). Từ (1), (2), (3) suy ra:

$$R = \frac{4{,}8\, U_{\text{đ}}^2}{1{,}6\, P_{\text{đ}}} = \frac{4{,}8 \cdot 6^2}{1{,}6 \cdot 3} = 36\,\Omega. \quad \square$$

*(Nguyễn Văn Thuận)*
