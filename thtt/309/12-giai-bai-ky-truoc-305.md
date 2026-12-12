---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 305)"
slug: "12-giai-bai-ky-truoc-305"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 309
month: "03"
year: 2003
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/309/12-giai-bai-ky-truoc-305/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/305 *(bản in ghi T1/303)*
*Chứng minh rằng dãy số $2003 + 23k$ với $k = 1, 2, 3, \ldots$ chứa vô hạn số là lũy thừa của cùng một số nguyên tố.*

**Lời giải.** Giả sử tồn tại số nguyên tố $p$ và các số nguyên dương $k, n$ sao cho:
$$2003 + 23k = p^n. \qquad (1)$$
Từ $(1)$ dễ thấy $(p, 23) = 1$. Theo định lí nhỏ Fermat, $p^{22} - 1 \;\vdots\; 23$, suy ra $p^{22t} = 1 + 23s$ với mọi số nguyên dương $t$. Do đó:
$$p^{22t + n} = (1 + 23s)p^n = p^n + 23s \cdot p^n = 2003 + 23(k + sp^n), \quad \forall t = 1, 2, 3, \ldots$$
Để hoàn tất, ta chỉ ra một số nguyên tố $p$ thỏa $(1)$: chẳng hạn $p = 2$ ($2003 + 23 \cdot 91 = 2^{12}$), $p = 3$ ($2003 + 23 \cdot 8 = 3^7$), $p = 2141$ ($2003 + 23 \cdot 6 = 2141$), hoặc $p = 2003$ ($2003 + 23k = 2003^{23}$).

*Nhận xét:* Một số bạn quên chỉ ra sự tồn tại của $p$. Nhiều bạn dùng dãy $p^{n \cdot 23^t}$. *(Việt Hải — kèm danh sách học sinh giải đúng ở Phú Thọ, Vĩnh Phúc, Hòa Bình, Hà Nội, Bắc Ninh, Hưng Yên, Hải Dương, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Tp. Hồ Chí Minh).*

## Bài T2/305
*Giải phương trình $\sqrt[3]{3x^2 - x + 2001} - \sqrt[3]{3x^2 - 7x + 2002} - \sqrt[3]{6x - 2003} = \sqrt[3]{2002}$.*

**Lời giải.** Đặt $u = \sqrt[3]{3x^2 - x + 2001}$, $v = -\sqrt[3]{3x^2 - 7x + 2002}$, $w = -\sqrt[3]{6x - 2003}$. Khi đó $u^3 + v^3 + w^3 = 2002$ và phương trình trở thành $(u + v + w)^3 = u^3 + v^3 + w^3 \iff 3(u + v)(v + w)(w + u) = 0$.

1) $u + v = 0 \iff 3x^2 - x + 2001 = 3x^2 - 7x + 2002 \iff x_1 = \dfrac{1}{6}$.
2) $v + w = 0 \iff 3x^2 - 7x + 2002 = -(6x - 2003) \iff 3x^2 - x - 1 = 0 \iff x_{2,3} = \dfrac{1 \pm \sqrt{13}}{6}$.
3) $w + u = 0 \iff 3x^2 - 7x + 4004 = 0$ (vô nghiệm).

Vậy phương trình có đúng 3 nghiệm $x_1 = \dfrac{1}{6}$ và $x_{2,3} = \dfrac{1 \pm \sqrt{13}}{6}$.

*Vũ Đình Hòa (kèm danh sách học sinh giải tốt ở Nam Định, Quảng Nam, Hà Tĩnh, Vĩnh Phúc, Phú Thọ, Quảng Trị, Nghệ An, Hòa Bình, Bình Định).*

## Bài T3/305
*Chứng minh rằng $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le 10$ với mọi $a, b, c \in [1, 2]$.*

**Lời giải — Cách 1.** Giả sử $a \ge b \ge c$. Bất đẳng thức tương đương với:
$$(a + b + c)(ab + bc + ca) - 10abc \le 0 \iff (a + c)(b - a)(b - c) + b(2a - c)(a - 2c) \le 0.$$
Bất đẳng thức này đúng vì $2c \ge a \ge b \ge c > 0$. Đẳng thức xảy ra khi $(a, b, c)$ là hoán vị của $(2, 2, 1)$ hoặc $(2, 1, 1)$ (6 bộ số).

**Cách 2.** Giả sử $1 \le a \le b \le c \le 2$. Từ $\left(1 - \dfrac{a}{b}\right)\left(1 - \dfrac{b}{c}\right) + \left(1 - \dfrac{b}{a}\right)\left(1 - \dfrac{c}{b}\right) \ge 0$ suy ra $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{b}{a} + \dfrac{c}{b} \le 2 + \dfrac{a}{c} + \dfrac{c}{a}$. Do đó:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 5 + 2\left(\frac{a}{c} + \frac{c}{a}\right). \qquad (1)$$
Vì $\dfrac{1}{2} \le \dfrac{a}{c} \le 1$ nên $\left(2 - \dfrac{a}{c}\right)\left(\dfrac{1}{2} - \dfrac{a}{c}\right) \le 0 \implies \dfrac{a}{c} + \dfrac{c}{a} \le \dfrac{5}{2}$ $(2)$. Từ $(1)$ và $(2)$ suy ra đpcm.

*Vũ Kim Thủy (kèm danh sách học sinh giải tốt ở Vĩnh Phúc, Bắc Ninh, Hải Dương, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Bình Định, Phú Yên, Đồng Tháp).*

## Bài T4/305
*Cho tam giác $ABC$ có góc $A$ tù. Gọi $D, E$ lần lượt là chân đường vuông góc hạ từ $C$ tới $AB$ và từ $B$ tới $AC$. Gọi $M, N$ lần lượt là chân đường vuông góc hạ từ $B, C$ tới $DE$. Chứng minh $S_{ABC} = S_{ADE} + S_{BEM} + S_{CDN}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-t4-305.svg' | relative_url }}" alt="Hình vẽ bài T4/305">
  <figcaption>Hình vẽ bài T4/305</figcaption>
</figure>

**Lời giải.** Vì $\widehat{BEC} = \widehat{BDC} = 90^\circ$ nên tứ giác $BEDC$ nội tiếp, suy ra $\widehat{EDB} = \widehat{ECB} = \widehat{DCN}$, do đó $\triangle BMD \backsim \triangle BEC \backsim \triangle DNC$. Suy ra:
$$\frac{S_{BMD}}{S_{BEC}} + \frac{S_{DNC}}{S_{BEC}} = \frac{BD^2 + CD^2}{BC^2} = 1 \implies S_{BMD} + S_{DNC} = S_{BEC}.$$
Cộng hai vế với $S_{BDC}$ được $S_{BEC} + S_{BDC} = S_{BMNC}$, hay:
$$S_{BEA} + S_{BAC} + S_{BAC} + S_{DAC} = S_{BME} + S_{EAD} + S_{DCN} + S_{EBA} + S_{DAC} + S_{ABC}.$$
Rút gọn thu được $S_{ABC} = S_{ADE} + S_{BEM} + S_{CDN}$.

*Vũ Thanh Thành (kèm danh sách học sinh giải tốt ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đắk Lắk).*

## Bài T5/305
*Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Đường phân giác góc $\widehat{BAH}$ cắt $BH$ tại $E$. Từ trung điểm $M$ của $AB$ kẻ $ME$ cắt $AH$ tại $F$. Chứng minh $CF \parallel AE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-t5-305.svg' | relative_url }}" alt="Hình vẽ bài T5/305">
  <figcaption>Hình vẽ bài T5/305</figcaption>
</figure>

**Lời giải.** *(Theo bạn Trần Tấn Phong, 7A, THCS Lập Thạch, Vĩnh Phúc)*

Giải bài toán tổng quát hơn: Cho $\triangle ABC$ có $\widehat{A} > \widehat{B}$, lấy $H \in BC$ sao cho $\widehat{HAC} = \widehat{ABC}$. Khi đó $\widehat{CEA} = \widehat{CAE} = \widehat{B} + \widehat{BAE} \implies CA = CE$ $(1)$.

Qua $H$ kẻ đường thẳng song song với $AB$ cắt $MF$ tại $K$. Ta có:
$$\frac{BE}{EH} = \frac{MB}{KH} = \frac{MA}{KH} = \frac{FA}{FH}. \qquad (2)$$
Theo tính chất đường phân giác trong $\triangle ABH$: $\dfrac{BE}{EH} = \dfrac{AB}{AH}$ $(3)$. Do $\triangle CAH \backsim \triangle CBA$: $\dfrac{AB}{AH} = \dfrac{AC}{CH} = \dfrac{CE}{CH}$ $(4)$.

Từ $(2), (3), (4) \implies \dfrac{FA}{FH} = \dfrac{CE}{CH} \implies \dfrac{AH}{FH} = \dfrac{EH}{CH}$, suy ra $AE \parallel CF$ (đpcm).

*Hồ Quang Vinh (kèm danh sách học sinh giải gọn ở nhiều tỉnh thành).*

## Bài T6/305
*Tìm các số nguyên dương $a, b, c$ thỏa mãn: 1) $\dfrac{a}{2002} > \dfrac{b}{d} > \dfrac{c}{2004}$ với $d$ nguyên dương nhỏ nhất có thể; 2) $\dfrac{a}{2002} - \dfrac{c}{2004} = \dfrac{2}{2002 \cdot 2004}$.*

**Lời giải.** *(Theo bạn Nguyễn Xuân Trường, 9A, THCS Phong Châu, Phú Thọ)*

Từ 2) có $1002(a - 1) = 1001(c - 1)$. Do $(1001, 1002) = 1$ nên $a = 1001k + 1$, $c = 1002k + 1$ ($k \in \mathbb{N}$). Thay vào 1):
$$\frac{1}{2002} > \frac{2b - kd}{2d} > \frac{1}{2004}. \qquad (3)$$
Từ $(3)$ suy ra $d \ge 2003$ (nếu $d \le 2002$ thì $0 < 2b - kd < 2 \implies 2b - kd = 1 \implies \dfrac{1}{1001} > \dfrac{1}{d} > \dfrac{1}{2002}$, vô lí). Với $d = 2003$:
$$1 < \frac{2003}{1002} < 2b - kd < \frac{2003}{1001} < 3 \implies 2b - kd = 2 \implies k = 2t.$$
Vậy $b = td + 1 = 2003t + 1$. Kết luận: $a = 2002t + 1$, $b = 2003t + 1$, $c = 2004t + 1$, $d = 2003$ ($t \in \mathbb{N}$).

*Đặng Hùng Thắng (kèm danh sách học sinh giải tốt).*

## Bài T7/305
*Hỏi phương trình $x^2 = 100^{\sin x}$ có bao nhiêu nghiệm trên $[2\pi, 3\pi]$?*

**Lời giải.** Với $x > 0$, phương trình tương đương $\lg x = \sin x$. Xét $f(x) = \lg x - \sin x$ trên $[2\pi, 3\pi]$. Ta có $f'(x) = \dfrac{1}{x \ln 10} - \cos x = 0 \iff x \cos x = \dfrac{1}{\ln 10}$.

Xét $g(x) = x \cos x$: $g'(x) = \cos x - x \sin x = 0$ có duy nhất nghiệm $x_0 \in \left(2\pi, \dfrac{5\pi}{2}\right)$; $g(x)$ đồng biến trên $(2\pi, x_0)$ và nghịch biến trên $(x_0, 3\pi)$. Hơn nữa $g(2\pi) = 2\pi > \dfrac{1}{\ln 10}$ và $g(3\pi) = -3\pi < 0$ nên $f'(x) = 0$ có đúng một nghiệm trên $(2\pi, 3\pi)$.

Mặt khác $f(2\pi) = \lg(2\pi) > 0$, $f\left(\dfrac{5\pi}{2}\right) = \lg\left(\dfrac{5\pi}{2}\right) - 1 < 0$, $f(3\pi) = \lg(3\pi) > 0$. Theo định lí Rolle, phương trình có đúng $2$ nghiệm trên $[2\pi, 3\pi]$.

*Nguyễn Minh Đức (kèm danh sách học sinh giải tốt).*

## Bài T8/305
*Xét hàm $f: \mathbb{R}^2 \to \mathbb{R}$ thỏa mãn: 1) $f(x, y) = f(y, x)$; 2) $f(x, ky_1 + y_2) = k f(x, y_1) + f(x, y_2)$; 3) $f(x, x) \ge 0$ và $f(x, x) = 0 \iff x = 0$. Chứng minh: 1) $|f(x, y)|^2 = f(x, x) f(y, y)$; 2) $\sqrt{f(x + y, x + y)} \le \sqrt{f(x, x)} + \sqrt{f(y, y)}$.*

**Lời giải.**
1) Từ điều kiện 2) với $y_1 = y_2 = y$ suy ra $f(x, ky) = k f(x, y)$ $\forall k, x, y \in \mathbb{R}$. Do đó:
$$f(x, y) = f(x, y \cdot 1) = y f(x, 1) = y f(1, x) = xy f(1, 1). \qquad (*)$$
Suy ra $f(x, x) = x^2 f(1, 1)$ và $f(y, y) = y^2 f(1, 1)$ $(**)$. Từ $(*)$ và $(**)$ có $|f(x, y)|^2 = f(x, x) f(y, y)$.

2) Áp dụng $(*)$ được $f(x + y, x + y) = (x + y)^2 f(1, 1)$ $(***)$. Từ $(**)$ và $(***)$ suy ra $\sqrt{f(x + y, x + y)} = |x + y|\sqrt{f(1, 1)} \le (|x| + |y|)\sqrt{f(1, 1)} = \sqrt{f(x, x)} + \sqrt{f(y, y)}$.

*Nguyễn Văn Mậu (kèm nhận xét và danh sách học sinh giải tốt).*

## Bài T9/305
*Chứng minh rằng trong tam giác $ABC$ có bán kính đường tròn ngoại tiếp $R$, nội tiếp $r$, các đường cao $h_a, h_b, h_c$ và các đường phân giác $l_a, l_b, l_c$, ta có:*
$$\frac{h_a}{l_a} + \frac{h_b}{l_b} + \frac{h_c}{l_c} \ge 1 + \frac{4r}{R}. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-t9-305.svg' | relative_url }}" alt="Hình vẽ bài T9/305">
  <figcaption>Hình vẽ bài T9/305</figcaption>
</figure>

**Lời giải 1.** *(Dựa theo Nguyễn Quốc Khánh, 11 Toán, THPT NK Hàn Thuyên, Bắc Ninh)*

Ta có $\widehat{HAD} = \dfrac{1}{2}|\widehat{B} - \widehat{C}| \implies \dfrac{h_a}{l_a} = \cos\dfrac{B - C}{2}$. Kí hiệu $A_1, A_2, A_3$ thay cho $A, B, C$. Ta dùng các hệ thức $\dfrac{r}{R} = 4\prod \sin\dfrac{A_i}{2} = \sum \cos A_i - 1$ $(1)$ và $\prod \sin\dfrac{A_i}{2} \le \dfrac{1}{8}$ $(2)$.

Vì $\cos\dfrac{A_j - A_k}{2} = \sin\dfrac{A_i}{2} + 2\sin\dfrac{A_j}{2}\sin\dfrac{A_k}{2}$ nên:
$$t = \sum_{i=1}^3 \frac{h_i}{l_i} = \sum_{i=1}^3 \sin\frac{A_i}{2} + 2\sum_{j < k} \sin\frac{A_j}{2}\sin\frac{A_k}{2}. \qquad (**)$$
Mặt khác $\cos A_j + \cos A_k \le 2\sin\dfrac{A_i}{2} \implies \sum \sin\dfrac{A_i}{2} \ge \sum \cos A_i = 1 + \dfrac{r}{R}$ $(3)$. Theo BĐT Côsi và $(2)$:
$$2\sum_{j < k} \sin\frac{A_j}{2}\sin\frac{A_k}{2} \ge 6\sqrt[3]{\prod \sin^2\frac{A_i}{2}} \ge 12\prod \sin\frac{A_i}{2} = \frac{3r}{R}. \qquad (5)$$
Từ $(**), (3), (5)$ suy ra $t \ge 1 + \dfrac{4r}{R}$. Đẳng thức xảy ra khi $\triangle ABC$ đều.

**Lời giải 2.** *(Của Bùi Thiên Kim, 12A1, THPT chuyên Lê Quý Đôn, Đà Nẵng)*

BĐT tương đương với $t = \cos\dfrac{A-B}{2} + \cos\dfrac{B-C}{2} + \cos\dfrac{C-A}{2} \ge 1 + 16\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$.

Do $0 \le \cos\dfrac{A-B}{2}, \cos\dfrac{B-C}{2}, \cos\dfrac{C-A}{2} \le 1$, ta có:
$$t \ge \cos^2\frac{A-B}{2} + \cos^2\frac{B-C}{2} + \cos^2\frac{C-A}{2} = 1 + 2\cos\frac{A-B}{2}\cos\frac{B-C}{2}\cos\frac{C-A}{2}.$$
Mặt khác:
$$\begin{aligned}
8\cos\frac{A-B}{2}\cos\frac{B-C}{2}\cos\frac{C-A}{2}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} &= (\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A) \\
&\ge 8\sin A \sin B \sin C = 64\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.
\end{aligned}$$
Suy ra $2\cos\dfrac{A-B}{2}\cos\dfrac{B-C}{2}\cos\dfrac{C-A}{2} \ge 16\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, từ đó có đpcm.

*Nguyễn Đăng Phất (kèm nhận xét và danh sách học sinh giải gọn).*

## Bài T10/305
*Trong không gian cho đường tròn $(\omega)$ không nằm trên mặt phẳng $(\alpha)$, điểm $S$ nằm ngoài $(\alpha)$ và mặt phẳng chứa $(\omega)$. Mặt cầu $(O)$ thay đổi luôn đi qua $(\omega)$ và cắt $(\alpha)$. Gọi $I$ là tâm mặt cầu đi qua $S$ và giao tuyến của $(\alpha)$ và $(O)$. Chứng minh $I$ chạy trên một đường thẳng cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-t10-305.svg' | relative_url }}" alt="Hình vẽ bài T10/305">
  <figcaption>Hình vẽ bài T10/305</figcaption>
</figure>

**Lời giải.** *(Dựa theo Nguyễn Võ Vĩnh Lộc, 12T, THPT Sa Đéc, Đồng Tháp)*

Kí hiệu $\omega$ là tâm $(\omega)$, $(\Omega)$ là mặt phẳng chứa $(\omega)$, $(C)$ là đường tròn giao tuyến của $(\alpha)$ và $(O)$, $(I)$ là mặt cầu tâm $I$ đi qua $S$ và $(C)$.

- **Trường hợp 1:** $(\alpha) \parallel (\Omega)$. Dễ thấy $I$ chạy trên đường thẳng qua $\omega$ vuông góc với $(\Omega)$.
- **Trường hợp 2:** $(\alpha)$ cắt $(\Omega)$ theo giao tuyến $\Delta$. Lấy hai điểm cố định phân biệt $K, K' \in \Delta$. Gọi $P, P'$ là giao điểm thứ hai của $SK, SK'$ với mặt cầu $(I)$. Ta có:
$$\overline{KP} \cdot \overline{KS} = \mathcal{P}_{K/(I)} = \mathcal{P}_{K/(C)} = \mathcal{P}_{K/(O)} = \mathcal{P}_{K/(\omega)} \implies \overline{KP} = \frac{\mathcal{P}_{K/(\omega)}}{\overline{KS}} \text{ không đổi} \implies P \text{ cố định.}$$
Tương tự $P'$ cố định. Vậy $I$ luôn chạy trên trục của đường tròn ngoại tiếp $\triangle SPP'$ cố định (đpcm).

*Nguyễn Minh Hà (kèm nhận xét và danh sách học sinh giải tốt).*

## Bài L1/305
*Một con lắc lò xo nằm ngang có độ cứng $k = 100\text{ N/m}$, vật nặng $m = 400\text{ g}$. Tại $t = 0$ vật ở vị trí cân bằng $O$, tác dụng lực $F = 2\text{ N}$ theo chiều dương trục $Ox$ trong thời gian $0{,}3\text{ s}$. Viết phương trình dao động của vật (bỏ qua ma sát).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-l1-305.svg' | relative_url }}" alt="Hình vẽ bài L1/305">
  <figcaption>Hình vẽ bài L1/305</figcaption>
</figure>

**Lời giải.**
- Với $0 \le t \le 0{,}3\text{ s}$: $F - kx = mx'' \implies X'' + \omega^2 X = 0$ với $X = x - \dfrac{F}{k}$ và $\omega = \sqrt{\dfrac{k}{m}} = 5\sqrt{10}\text{ rad/s}$. Lúc $t = 0$, $x = 0, v = 0 \implies A = \dfrac{F}{k} = 2\text{ cm}, \varphi = -\dfrac{\pi}{2}$. Vậy:
$$x = 2 + 2\sin\left(5\sqrt{10}t - \frac{\pi}{2}\right) \text{ (cm)}. \qquad (1)$$
- Với $t \ge 0{,}3\text{ s}$ ($F = 0$): $x'' + \omega^2 x = 0 \implies x_1 = A_1\sin(\omega t + \varphi_1)$. Tại $t = 0{,}3\text{ s}$, theo $(1)$ ta có $x_1 = 2\text{ cm}$ và $v_1 = -10\sqrt{10}\text{ cm/s}$, suy ra $A_1 = 2\sqrt{2}\text{ cm}$ và $\varphi_1 = -\dfrac{3\pi}{4}$. Vậy:
$$x_1 = 2\sqrt{2}\sin\left(5\sqrt{10}t - \frac{3\pi}{4}\right) \text{ (cm)}.$$

*Mai Anh (kèm danh sách học sinh giải đúng).*

## Bài L2/305
*Hai quả cầu nhỏ $(q_1, m_1)$ và $(q_2, m_2)$ ban đầu có cùng vận tốc $\vec{v}_0$, bay vào điện trường đều. Sau thời gian $\Delta t$, hướng vận tốc quả cầu 1 quay góc $60^\circ$ và độ lớn giảm $2$ lần; hướng vận tốc quả cầu 2 quay góc $90^\circ$. a) Vận tốc quả cầu 2 tăng hay giảm bao nhiêu lần? b) Tính $k_2 = \dfrac{q_2}{m_2}$ theo $k_1 = \dfrac{q_1}{m_1}$.*

**Lời giải.** Chọn hệ trục $xOy$ với $Ox$ ngược hướng $\vec{v}_0$. Sau $\Delta t$:
- Quả cầu 1: $a_{1x} = \dfrac{q_1 E_x}{m_1} = \dfrac{-\frac{v_0}{2}\cos 60^\circ + v_0}{\Delta t}$ $(1)$ và $a_{1y} = \dfrac{q_1 E_y}{m_1} = \dfrac{\frac{v_0}{2}\sin 60^\circ}{\Delta t}$ $(2)$.
- Quả cầu 2: $a_{2x} = \dfrac{q_2 E_x}{m_2} = \dfrac{0 - (-v_0)}{\Delta t}$ $(3)$ và $a_{2y} = \dfrac{q_2 E_y}{m_2} = \dfrac{v_2 - 0}{\Delta t}$ $(4)$.

Từ $(1), (2), (3), (4)$ tìm được $v_2 = \dfrac{v_0}{\sqrt{3}}$ (vận tốc quả cầu 2 giảm $\sqrt{3}$ lần) và $k_2 = \dfrac{4}{3}k_1$.

*Mai Anh (kèm danh sách học sinh giải đúng).*
