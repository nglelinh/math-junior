---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 487)"
slug: 09-giai-bai-ky-truoc-487
section: "Giải bài kỳ trước"
author: "Tòa soạn THTT"
issue: 491
month: "05"
year: 2018
magazine_pages: "26–32"
pages: [28, 29, 30, 31, 32, 33, 34]
lang: vi
permalink: /thtt/491/09-giai-bai-ky-truoc-487/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/487
*Tìm tất cả các cặp số nguyên tố $(p; q)$ thỏa mãn phương trình $p^q - q^p = 79$.*

**Lời giải.** Vì $79$ là số lẻ nên trong hai số $p, q$ có một số lẻ và một số chẵn. Xét hai trường hợp:
- **TH1:** $p$ lẻ và $q$ chẵn. Vì $q$ là số nguyên tố nên $q = 2$, lúc đó $p^2 - 2^p = 79$. Đặt $p = 2k + 1 \ge 3$ thì $p^2 = 4k(k + 1) + 1$, còn $2^p \vdots 4$, suy ra $p^2 - 2^p \equiv 1 \pmod 4$, nhưng $79 \equiv 3 \pmod 4$, nên vô nghiệm.
- **TH2:** $q$ lẻ và $p$ chẵn. Khi đó $p = 2$ và $2^q - q^2 = 79$. Do $2^q > 79$ nên $q \ge 7$.
  - Với $q = 7$ thì $2^7 - 7^2 = 79$ (thỏa mãn).
  - Với $q \ge 11$, đặt $q = 2n + 1 \ge 11$ ($n \ge 5$). Ta có:
    $$2^q - q^2 > 2^{q-1} - q^2 = 2^{2n} - q^2 = (2^n + q)(2^n - q) > (2^n + q)(2^n - 2n - 2) = 2(2^n + q)(2^{n-1} - n - 1) \ge 86(2^{n-1} - n - 1). \quad (*)$$
    Bằng quy nạp chứng minh được $2^m > m + 2$ với mọi $m \ge 3$. Đặt $m = n - 1 \ge 3$ ta có $2^{n-1} - n - 1 > 1$, do đó $2^q - q^2 > 86 > 79$, vô nghiệm.

Vậy chỉ có một cặp số nguyên tố $(p; q) = (2; 7)$ thỏa mãn. *(Việt Hải — Nhận xét: có thể dùng phép chia cho 3 hoặc định lý nhỏ Fermat; tuyên dương các bạn lớp 6–7 từ Vĩnh Phúc, Hà Nội, Nghệ An, Gia Lai, Quảng Ngãi có lời giải đúng).*

## Bài T2/487
*Tìm các số nguyên $a, b, c, d$ thỏa mãn $\sqrt[3]{a^2 + b^2 + c^2} = \sqrt{a + b + c} = d$.*

**Lời giải.** Ta có $a + b + c, d \in \mathbb{N}$, $a^2 + b^2 + c^2 = d^3$, $a + b + c = d^2$. Từ $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0 \Rightarrow 3(a^2 + b^2 + c^2) \ge (a + b + c)^2$, suy ra $3d^3 \ge d^4 \Rightarrow d \in \{0; 1; 2; 3\}$.
- $d = 0 \Rightarrow a = b = c = 0$.
- $d = 1 \Rightarrow a^2 + b^2 + c^2 = 1, a + b + c = 1 \Rightarrow (a; b; c)$ là hoán vị của $(0; 0; 1)$.
- $d = 2 \Rightarrow a^2 + b^2 + c^2 = 8, a + b + c = 4 \Rightarrow (a; b; c)$ là hoán vị của $(0; 2; 2)$.
- $d = 3 \Rightarrow a^2 + b^2 + c^2 = 27, a + b + c = 9 \Rightarrow a = b = c = 3$.

Vậy các bộ $(a; b; c; d)$ cần tìm là $(0; 0; 0; 0)$, $(0; 0; 1; 1)$, $(0; 1; 0; 1)$, $(1; 0; 0; 1)$, $(0; 2; 2; 2)$, $(2; 0; 2; 2)$, $(2; 2; 0; 2)$, $(3; 3; 3; 3)$. *(Nguyễn Thị Trường — Tuyên dương các bạn có lời giải tốt từ Hà Nội, Vĩnh Phúc, Thanh Hóa).*

## Bài T3/487
*Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{21}{1 + 36abc}$.*

**Lời giải.** BĐT tương đương với:

$$(1 + 36abc)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 21 \Leftrightarrow (a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + 36(ab + bc + ca) \ge 21$$

$$\Leftrightarrow \frac{(a + b)^2}{ab} + \frac{(b + c)^2}{bc} + \frac{(c + a)^2}{ca} + 36(ab + bc + ca) \ge 24.$$

Áp dụng BĐT Cauchy:

$$\frac{(a + b)^2}{ab} + 36ab \ge 2\sqrt{\frac{(a + b)^2}{ab} \cdot 36ab} = 12(a + b).$$

Cộng ba bất đẳng thức tương tự ta thu được vế trái $\ge 24(a + b + c) = 24$ (đpcm). *(Trần Hữu Nam — Tuyên dương các bạn từ Hà Nội, Thanh Hóa).*

## Bài T4/487
*Cho tam giác $ABC$ ngoại tiếp đường tròn $(O)$. Các cạnh $AB, BC, CA$ lần lượt tiếp xúc với $(O)$ tại $D, E, F$ sao cho $EC = 2EB$. Kẻ đường kính $EI$ của $(O)$. Qua $D$ kẻ đường thẳng song song với $BC$, cắt đoạn $EF$ tại $K$. Chứng minh $A, I, K$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-31-t4-487.svg' | relative_url }}" alt="Hình vẽ Bài T4/487">
</figure>

**Lời giải.** Qua $I$ kẻ tiếp tuyến của $(O)$, cắt $AB, AC$ tại $P, Q$; dễ thấy $PQ \parallel BC$. Theo tính chất hai tiếp tuyến cắt nhau, $\widehat{QOC} = \widehat{QOF} + \widehat{FOC} = 90^\circ$, suy ra $QI \cdot CE = QF \cdot CF = OF^2$. Tương tự $PI \cdot BE = OD^2 = OF^2$, nên $PI \cdot BE = QI \cdot CE$ $(1)$.

Gọi $M$ là trung điểm $EC$, từ giả thiết suy ra $BM = CE$ và $BE = CM$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\dfrac{PI}{BM} = \dfrac{QI}{CM}$, theo hệ quả định lí Thales suy ra $A, I, M$ thẳng hàng $(3)$.

Qua $A$ kẻ đường thẳng song song với $BC$ cắt $EF$ tại $S$, gọi $N = DK \cap AE$. Ta có $\widehat{ASF} = \widehat{FEC} = \widehat{EFC} = \widehat{AFS} \Rightarrow AS = AF = AD$. Theo Thales trong $\triangle AES$ và $\triangle ABE$:

$$\frac{NK}{AS} = \frac{NE}{AE} = \frac{BD}{AB} = \frac{BE}{AB} = \frac{DN}{DA} \Rightarrow NK = ND \Rightarrow \frac{ND}{NK} = \frac{EB}{EM}.$$

Theo hệ quả Thales suy ra $A, K, M$ thẳng hàng $(4)$. Từ $(3)$ và $(4)$ suy ra $A, I, K$ thẳng hàng. *(Nguyễn Thanh Hồng — Tuyên dương các bạn từ Thanh Hóa, Phú Thọ).*

## Bài T5/487
*Tìm số $M$ lớn nhất sao cho $x^2 \ge M [x]\{x\}$ thỏa mãn với mọi số thực $x$.*

**Lời giải.** Chọn $x = 1 + a$ ($0 < a < 1$), khi đó $[x] = 1, \{x\} = a$. BĐT trở thành $(1 + a)^2 \ge Ma \Leftrightarrow a^2 + (2 - M)a + 1 \ge 0, \forall a \in (0; 1) \Leftrightarrow \Delta = (2 - M)^2 - 4 \le 0 \Leftrightarrow 0 \le M \le 4$.

Ngược lại, với $M = 4$: $x^2 \ge 4[x]\{x\} \Leftrightarrow ([x] + \{x\})^2 \ge 4[x]\{x\} \Leftrightarrow ([x] - \{x\})^2 \ge 0$, luôn đúng. Vậy $\max M = 4$. *(Như Hoàng — Tuyên dương 2 bạn giải đúng từ Hà Nội và Thanh Hóa).*

## Bài T6/487
*Giải phương trình $x^3 + x + 6 = 2(x + 1)\sqrt{3 + 2x - x^2}$ $(1)$.*

**Lời giải.** ĐK: $3 + 2x - x^2 \ge 0 \Leftrightarrow -1 \le x \le 3$.
- *Cách 1:* $(1) \Leftrightarrow (x - 1)^2(x + 2) + 2(x + 1)\left(2 - \sqrt{3 + 2x - x^2}\right) = 0 \Leftrightarrow (x - 1)^2\left(x + 2 + \dfrac{2(x + 1)}{2 + \sqrt{3 + 2x - x^2}}\right) = 0$. Với $-1 \le x \le 3$, biểu thức trong ngoặc dương nên $x = 1$ là nghiệm duy nhất.
- *Cách 2:* Theo BĐT Cauchy, $2\sqrt{3 + 2x - x^2} = 2\sqrt{(x + 1)(3 - x)} \le 4 \Rightarrow x^3 + x + 6 \le 4(x + 1)$. Mặt khác $x^3 + x + 6 - 4(x + 1) = (x - 1)^2(x + 2) \ge 0$. Do đó $x = 1$.

*(Phạm Thị Bạch Ngọc — Nhận xét: còn có thể viết $(x + 1 - \sqrt{3 + 2x - x^2})^2 + (x + 2)(x - 1)^2 = 0$; tuyên dương đông đảo bạn đọc có lời giải tốt từ nhiều tỉnh thành).*

## Bài T7/487
*Giải hệ phương trình:*

$$\begin{cases} \dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{y}} + \dfrac{1}{\sqrt{z}} = 3 \\ \dfrac{x^2}{y} + \dfrac{y^2}{z} + \dfrac{z^2}{x} = \sqrt[4]{\dfrac{x^4 + y^4}{2}} + \sqrt[4]{\dfrac{y^4 + z^4}{2}} + \sqrt[4]{\dfrac{z^4 + x^4}{2}}. \end{cases}$$

**Lời giải.** ĐK: $x, y, z > 0$. Ta có $\dfrac{x^2}{y} - 2x + y = \dfrac{(x - y)^2}{y} \ge 0$ và

$$\frac{x^2}{y} - x + 2y - 2\sqrt{x^2 - xy + y^2} = \frac{\left(\sqrt{x^2 - xy + y^2} - y\right)^2}{y} \ge 0.$$

Cộng lại được $\dfrac{2x^2}{y} - 3x + 3y \ge 2\sqrt{x^2 - xy + y^2}$. Cộng 3 BĐT hoán vị suy ra:

$$\frac{x^2}{y} + \frac{y^2}{z} + \frac{z^2}{x} \ge \sqrt{x^2 - xy + y^2} + \sqrt{y^2 - yz + z^2} + \sqrt{z^2 - zx + x^2}. \quad (1)$$

Mặt khác $2(x^2 - xy + y^2)^2 - (x^4 + y^4) = (x - y)^4 \ge 0 \Rightarrow \sqrt{x^2 - xy + y^2} \ge \sqrt[4]{\dfrac{x^4 + y^4}{2}}$ $(2)$. Từ $(1)$ và $(2)$ suy ra dấu bằng xảy ra $\Leftrightarrow x = y = z$. Thay vào PT đầu được nghiệm duy nhất $x = y = z = 1$. *(Nguyễn Minh Đức — Tuyên dương các bạn từ Hưng Yên, Vĩnh Phúc, Thái Bình, Quảng Bình, Vĩnh Long, Đồng Tháp).*

## Bài T8/487
*Cho tam giác $ABC$ có bán kính các đường tròn bàng tiếp $r_a, r_b, r_c$, các trung tuyến $m_a, m_b, m_c$ và diện tích $S$. Chứng minh:*

$$r_a^2 + r_b^2 + r_c^2 \ge 3\sqrt{3}\,S + (m_a - m_b)^2 + (m_b - m_c)^2 + (m_c - m_a)^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-32-t8-487.svg' | relative_url }}" alt="Hình vẽ Bài T8/487">
</figure>

**Lời giải.** Đặt $p = \dfrac{a + b + c}{2}$ và $x = p - a, y = p - b, z = p - c$.

**Bổ đề (Finsler–Hadwiger):** $a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S + (a - b)^2 + (b - c)^2 + (c - a)^2$ (tương đương $xy + yz + zx \ge \sqrt{3xyz(x + y + z)}$, đúng do $(xy - yz)^2 + (yz - zx)^2 + (zx - xy)^2 \ge 0$).

Áp dụng bổ đề cho $\triangle GMQ$ có 3 cạnh là $\dfrac{1}{3}m_a, \dfrac{1}{3}m_b, \dfrac{1}{3}m_c$ và $S_{GMQ} = \dfrac{1}{12}S$, ta thu được:

$$m_a^2 + m_b^2 + m_c^2 \ge 3\sqrt{3}\,S + (m_a - m_b)^2 + (m_b - m_c)^2 + (m_c - m_a)^2.$$

Ta chỉ cần chứng minh $r_a^2 + r_b^2 + r_c^2 \ge m_a^2 + m_b^2 + m_c^2 = \dfrac{3}{4}(a^2 + b^2 + c^2)$, tương đương:

$$(x + y + z)\left(\frac{xy}{z} + \frac{yz}{x} + \frac{zx}{y}\right) \ge \frac{3}{4}\big[(x + y)^2 + (y + z)^2 + (z + x)^2\big].$$

Vế trái bằng $x^2\left(\dfrac{y}{z} + \dfrac{z}{y}\right) + y^2\left(\dfrac{x}{z} + \dfrac{z}{x}\right) + z^2\left(\dfrac{x}{y} + \dfrac{y}{x}\right) + xy + yz + zx \ge 2(x^2 + y^2 + z^2) + xy + yz + zx \ge \dfrac{3}{2}(x^2 + y^2 + z^2 + xy + yz + zx)$, chính là vế phải. Dấu bằng khi $\triangle ABC$ đều. *(Hồ Quang Vinh — Tuyên dương các bạn từ Hà Nội, Vĩnh Phúc, Thừa Thiên Huế, Bến Tre).*

## Bài T9/487
*Cho $n \in \mathbb{N}^*$ và $a_1, a_2, \dots, a_n > 0$. Tìm số thực $\lambda$ sao cho $a_1^x + a_2^x + \dots + a_n^x \ge n + \lambda x, \forall x \in \mathbb{R}$.*

**Lời giải.** Dùng $e^t \ge t + 1, \forall t \in \mathbb{R}$, ta có:

$$a_1^x + \dots + a_n^x = e^{x\ln a_1} + \dots + e^{x\ln a_n} \ge n + x\ln(a_1 a_2 \cdots a_n), \quad \forall x \in \mathbb{R}.$$

Xét giới hạn một phía khi $x \to 0^+$ và $x \to 0^-$ của $\dfrac{a_1^x + \dots + a_n^x - n}{x}$ suy ra $\lambda = \ln(a_1 a_2 \cdots a_n)$ là giá trị duy nhất thỏa mãn. *(Vũ Đình Hòa — Tuyên dương các bạn từ Thừa Thiên Huế, Quảng Bình).*

## Bài T10/487
*a) Chứng minh với mỗi $n \in \mathbb{N}^*$, phương trình $2012^x(x^2 - n^2) = 1$ có nghiệm duy nhất $x_n$. b) Tìm $\lim_{n \to \infty}(x_{n+1} - x_n)$.*

**Lời giải.**
a) Viết lại $f_n(x) = \dfrac{1}{2012^x} - x^2 + n^2 = 0$. Trên $(0; +\infty)$, $f_n'(x) = -\dfrac{\ln 2012}{2012^x} - 2x < 0$ nên $f_n$ nghịch biến. Lại có $f_n(n) = \dfrac{1}{2012^n} > 0$ và $f_n(n + 1) = \dfrac{1}{2012^{n+1}} - 2n - 1 < 0$, nên có nghiệm duy nhất $x_n \in (n; n + 1)$.

b) Từ $x_n^2 - n^2 = \dfrac{1}{2012^{x_n}} < \dfrac{1}{2012^n}$ suy ra $0 < x_n - n < \dfrac{1}{2n \cdot 2012^n} \to 0$, do đó $\lim_{n \to \infty}(x_n - n) = 0$ và $\lim_{n \to \infty}(x_{n+1} - x_n) = 1$. *(Nguyễn Văn Mậu — Tuyên dương các bạn từ Bến Tre, Đồng Nai, Thừa Thiên Huế, Vĩnh Phúc).*

## Bài T11/487
*Gọi $T$ là tập hợp tất cả các ước số nguyên dương của $n = 2004^{2010}$. Giả sử $S \subset T$ thỏa mãn với mọi $a, b \in S$ mà $a > b$ thì $a$ không chia hết cho $b$. Tìm số phần tử lớn nhất của $S$.*

**Lời giải.** *(Dựa trên ý của bạn Nguyễn Văn Cảnh, Bến Tre).* Vì $2004^{2010} = 2^{4020} \cdot 3^{2010} \cdot 167^{2010}$, xét ánh xạ $f: S \to S_0$ xác định bởi $f(2^a 3^b 167^c) = 2^{4020-b-c} 3^b 167^c$, trong đó $S_0 = \{2^{4020-b-c} 3^b 167^c : 0 \le b, c \le 2010\}$. Nếu $f(x_1) = f(x_2)$ thì $b_1 = b_2, c_1 = c_2$, suy ra $x_1 \mid x_2$ hoặc $x_2 \mid x_1$, vô lí. Vậy $f$ đơn ánh, nên $|S| \le |S_0| = 2011^2$. Mặt khác chính $S_0$ thỏa mãn điều kiện đề bài, nên $\max |S| = 2011^2$. *(Đặng Hùng Thắng — Tuyên dương các bạn từ Vĩnh Phúc, Quảng Bình).*

## Bài T12/487
*Cho tam giác $ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc $BC$ tại $D$. $H$ là hình chiếu của $A$ trên $BC$, $N$ là trung điểm $AH$. Đường thẳng $DN$ cắt $CA, AB$ tại $J, S$; $BJ$ cắt $CS$ tại $P$. $DA, DP$ lần lượt cắt $(I)$ tại $G, L$. Chứng minh $B, C, G, L$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-33-t12-487.svg' | relative_url }}" alt="Hình vẽ Bài T12/487">
</figure>

**Lời giải.** Gọi $X, X', Q$ là giao điểm của $BC$ với $EF, AP, GL$; $K, T$ là giao điểm thứ hai của $DI, DN$ với $(I)$. Vì $AD, BE, CF$ đồng quy nên $(BCDX) = -1$; vì $JD, BA, CP$ đồng quy tại $S$ nên $(BCDX') = -1 \Rightarrow X \equiv X'$. Tứ giác $DEGF$ điều hòa nên $GX$ tiếp xúc $(I)$ $(1)$.

Vì $N$ là trung điểm $AH$ và $DK \parallel AH$ nên $D(GDTK) = D(AHNK) = -1$, do đó $DTGK$ điều hòa $(2)$. Từ $(1)$ và $(2)$ suy ra $KT$ đi qua $X$. Tiếp theo $D(GLTD) = D(APJB) = A(DPJB) = A(DXCB) = (DXCB) = -1$, nên $DGTL$ điều hòa, suy ra $TQ$ tiếp xúc $(I)$, nên $QD = QT$. Kết hợp $\widehat{XTD} = 90^\circ$ suy ra $QD = QX$. Theo hệ thức Newton, $\overline{QB} \cdot \overline{QC} = \overline{QD}^2 = \overline{QL} \cdot \overline{QG}$. Vậy $B, C, G, L$ cùng thuộc một đường tròn. *(Nguyễn Minh Hà — Tuyên dương bạn Võ Minh Quân và các bạn từ Vĩnh Phúc, Bắc Ninh, TP. Hồ Chí Minh, Đồng Tháp).*

## Bài L1/487
*Đoạn mạch $AB$ mắc nối tiếp gồm cuộn dây thuần cảm $L$, biến trở $R$ và tụ điện $C$ với $5\omega^2 LC = 3$. Khi $R = R_0$ công suất đạt cực đại. Biết $u_{MB} = 290\sqrt{2}\cos\left(\omega t - \dfrac{\pi}{4}\right)\text{ (V)}$ ($M$ giữa $L, R$; $N$ giữa $R, C$). Viết biểu thức $u_{AN}$.*

**Lời giải.** Từ $5\omega^2 LC = 3 \Rightarrow Z_L = \dfrac{3}{5}Z_C$. Khi công suất cực đại thì $R = Z_C - Z_L$, suy ra $Z_C = 2{,}5R$ và $Z_L = 1{,}5R$. Ta có $\tan\varphi_{AN} = \dfrac{Z_L}{R} = 1{,}5 \Rightarrow \varphi_{AN} \approx 56{,}3^\circ$; $\tan\varphi_{MB} = -\dfrac{Z_C}{R} = -2{,}5 \Rightarrow \varphi_{MB} \approx -68{,}2^\circ$. Do đó $u_{AN}$ nhanh pha hơn $u_{MB}$ góc $\varphi = 124{,}5^\circ \approx 2{,}17\text{ rad}$. Lại có $\dfrac{U_{AN}}{U_{MB}} = \dfrac{\sqrt{R^2 + Z_L^2}}{\sqrt{R^2 + Z_C^2}} = \dfrac{\sqrt{337}}{29} \Rightarrow U_{0AN} \approx 259{,}6\text{ V}$. Vậy $u_{AN} = 259{,}6\cos(\omega t + 1{,}38)\text{ (V)}$. *(Nguyễn Xuân Quang).*

## Bài L2/487
*Tại $O$ trên mặt nước có nguồn sóng $f = 80\text{ Hz}$, tốc độ truyền sóng $1{,}6\text{ m/s}$. Tam giác $OAB$ vuông tại $O$, $OA = 9\text{ cm}$, $OB = 12\text{ cm}$. Tìm số điểm dao động cùng pha với $A$ trên đoạn $BA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-34-l2-487.svg' | relative_url }}" alt="Hình vẽ Bài L2/487">
</figure>

**Lời giải.** $\lambda = \dfrac{160}{80} = 2\text{ cm}$; đường cao $OH = 7{,}2\text{ cm}$. Vì $OA = 9\text{ cm} = 4{,}5\lambda$ nên $A$ ngược pha với $O$. Điểm $P \in AB$ cùng pha với $A$ khi $P$ ngược pha với $O$, tức $OP = \left(k + \dfrac{1}{2}\right)\lambda$.
- Trên $AH$: $7{,}2 < 2\left(k + \dfrac{1}{2}\right) < 9 \Rightarrow$ không có $k \in \mathbb{Z}$.
- Trên $HB$: $7{,}2 < 2\left(k + \dfrac{1}{2}\right) \le 12 \Rightarrow 3{,}1 < k \le 5{,}5 \Rightarrow k \in \{4; 5\}$, có 2 điểm thỏa mãn.

*(Đinh Thị Thái Quỳnh — Tuyên dương các bạn từ Thừa Thiên Huế, Nam Định).*
