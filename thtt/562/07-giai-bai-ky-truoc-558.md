---
layout: thtt_article
title: "Giải bài kì trước (Số 558)"
slug: "07-giai-bai-ky-truoc-558"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 562
month: 4
year: 2024
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/562/07-giai-bai-ky-truoc-558/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/558

*Tìm các số nguyên $a, b, c$ sao cho $a - bc = 8$ và $ac + b = 6$.*

**Cách 1.** Nhân $a$ vào phương trình thứ nhất và $b$ vào phương trình thứ hai rồi cộng lại:
$$a^2 + b^2 = 8a + 6b \Leftrightarrow (a - 4)^2 + (b - 3)^2 = 25.$$
Phân tích $25 = (\pm 5)^2 + 0^2 = (\pm 4)^2 + (\pm 3)^2$, giải các trường hợp cho $a, b$ rồi tìm $c$ nguyên thỏa mãn hệ ban đầu, thu được $6$ nghiệm $(a, b, c)$:
$$(4; -2; 2),\quad (8; 6; 0),\quad (7; -1; 1),\quad (1; 7; -1),\quad (1; -1; 7),\quad (-1; 3; -3).$$

**Cách 2.** Rút $b(c^2 + 1) = 6 - 8c$ và $a(c^2 + 1) = 8 + 6c$, suy ra $(4a + 3b)(c^2 + 1) = 50$, xét ước của $50$ cũng cho $6$ nghiệm trên. — **Nguyễn Việt Hải**

## Bài T2/558

*Cho tam giác nhọn $ABC$ ($AB < AC$) có tâm ngoại tiếp $O$. Kẻ $AH \perp BC$ tại $H$, $BK \perp AO$ tại $K$. Gọi $M$ là trung điểm $BC$. Chứng minh $MH = MK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T2/558">
</figure>

**Lời giải.** Gọi $N$ là trung điểm $AB$. Khi đó $MN \parallel AC$ và $HN = KN = \dfrac{1}{2}AB$. Ta có $\widehat{AOB} = 2\widehat{ACB} \Rightarrow 2\widehat{OAB} = 180^\circ - 2\widehat{ACB}$. Do đó:
$$\widehat{KNH} = \widehat{KNB} - \widehat{HNB} = 2\widehat{OAB} - 2\widehat{HAB} = 2(\widehat{ABC} - \widehat{ACB}).$$
Mặt khác $MN \parallel AC$ nên $\widehat{HNM} = \widehat{BNM} - \widehat{BNH} = \widehat{ABC} - \widehat{ACB}$, suy ra $\widehat{KNM} = \widehat{HNM}$. Do đó $\triangle KNM = \triangle HNM$ (c.g.c), suy ra $MH = MK$. — **Như Hoàng**

## Bài T3/558

*Tìm tất cả các cặp số nguyên dương $(x, y)$ thỏa mãn $x^3 + 2x^2 - 7x - 221 = 5^y$.*

**Lời giải.** Viết lại thành $(x - 1)^2(x + 4) = 5^y + 225$. Vì vế phải chia hết cho $5$ và $(x + 4) - (x - 1) = 5$, cả hai thừa số $x - 1$ và $x + 4$ đều chia hết cho $5$, suy ra $(5^y + 225) \vdots 5^3$. Với $y = 1$ không thỏa mãn; với $y \ge 2$ ta có $25(5^{y-2} + 9) \vdots 5^3 \Rightarrow (5^{y-2} + 9) \vdots 5 \Rightarrow y = 2$. Thay $y = 2$ được $(x - 6)(x^2 + 8x + 41) = 0 \Leftrightarrow x = 6$.

Vậy cặp duy nhất là $(x, y) = (6, 2)$. — **Nguyễn Anh Dũng**

## Bài T4/558

*Cho tam giác $ABC$ có đường cao $AH$ ($H \in BC$). Gọi $M$ là trung điểm $BC$ ($M \ne H$). Biết $\widehat{BAH} = \widehat{CAM} = 40^\circ$. Tính $\widehat{MAH}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/558">
</figure>

**Lời giải.**
- *TH1 ($H$ nằm giữa $B$ và $M$):* Gọi $E$ là trung điểm $AB$. Ta có $\widehat{EMA} = \widehat{MAC} = 40^\circ = \widehat{HAB} = \widehat{EHA}$, suy ra $AEMH$ nội tiếp. Do đó $\widehat{EHB} = \widehat{EAM} = \widehat{EAH} + \widehat{HAM}$. Mặt khác $\widehat{EHB} = \widehat{EBH} = 90^\circ - 40^\circ = 50^\circ$, nên $\widehat{MAH} = 50^\circ - 40^\circ = 10^\circ$.
- *TH2 ($M$ nằm giữa $H$ và $B$):* Khi đó $\widehat{AEH} = \widehat{AMH} < 90^\circ$, mâu thuẫn với $\widehat{AEH} = 100^\circ$.

Vậy $\widehat{MAH} = 10^\circ$. — **Nguyễn Thanh Hồng**

## Bài T5/558

*Giải phương trình* $\sqrt{16 - x^2} + \sqrt[3]{19683 - x^3} = 31$.

**Lời giải.** Điều kiện $-4 \le x \le 4$. Viết phương trình thành $\sqrt{4^2 - x^2} + \sqrt[3]{27^3 - x^3} = 31$.

- **Cách 1 (Bất đẳng thức):** Theo Cauchy, $\sqrt{(4^2 - x^2)\cdot 4^2} \le \dfrac{4^2 - x^2 + 4^2}{2} \Rightarrow \sqrt{4^2 - x^2} \le 4 - \dfrac{x^2}{8}$, và $\sqrt[3]{(27^3 - x^3)\cdot 27^3 \cdot 27^3} \le 27^3 - \dfrac{x^3}{3} \Rightarrow \sqrt[3]{27^3 - x^3} \le 27 - \dfrac{x^3}{3\cdot 27^2}$. Cộng lại:
$$\text{VT} \le 31 - x^2\left(\frac{1}{8} + \frac{x}{3\cdot 27^2}\right) \le 31 \quad (\text{do } x \ge -4).$$
Dấu "=" xảy ra khi và chỉ khi $x = 0$.
- **Cách 2 (Liên hợp):** $(4 - \sqrt{16 - x^2}) + (27 - \sqrt[3]{27^3 - x^3}) = 0$, đặt $x^2$ làm nhân tử chung và chứng minh nhân tử còn lại luôn dương trên $(-4; 4)$, suy ra nghiệm duy nhất $x = 0$. — **Phạm Thị Bạch Ngọc**

## Bài T6/558

*Giả sử $P(x), Q(x) \in \mathbb{Z}[x]$ sao cho $a$ và $a + 2023$ là nghiệm của $P(x)$ ($a \in \mathbb{Z}$). Biết $Q(2022) = 2024$, chứng minh không tồn tại $b \in \mathbb{Z}$ sao cho $Q(P(b)) = 1$.*

**Lời giải.** Ta có $P(x) = (x - a)(x - a - 2023)R(x)$ với $R(x) \in \mathbb{Z}[x]$. Nếu tồn tại $b \in \mathbb{Z}$ sao cho $Q(P(b)) = 1$ thì $Q(x) = (x - P(b))S(x) + 1$ ($S \in \mathbb{Z}[x]$), nên $(2022 - P(b))S(2022) + 1 = 2024$. Tuy nhiên $b - a$ và $b - a - 2023$ khác tính chẵn lẻ nên $P(b)$ chẵn, suy ra $2022 - P(b)$ chẵn, dẫn đến vế trái lẻ còn vế phải chẵn (mâu thuẫn). — **Trần Hữu Nam**

## Bài T7/558

*Giải phương trình* $4x^3 = \sqrt[3]{8x^3 + \dfrac{72}{x} + \dfrac{54}{x^3} }$.

**Lời giải.** ĐKXĐ: $x \ne 0$. Lập phương hai vế và nhân $x^3$:
$$(4x^4)^3 = 8x^6 + 72x^2 + 54 = (2x^2 + 3)^3 - 9(4x^4 - 2x^2 - 3).$$
Đặt $a = 4x^4, b = 2x^2 + 3$, ta được $a^3 - b^3 + 9(a - b) = 0 \Leftrightarrow (a - b)(a^2 + ab + b^2 + 9) = 0 \Leftrightarrow a = b$, tức $4x^4 - 2x^2 - 3 = 0 \Leftrightarrow x^2 = \dfrac{1 + \sqrt{13} }{4}$. Vậy $x = \pm\dfrac{\sqrt{1 + \sqrt{13} } }{2}$. — **Nguyễn Tiến Lâm**

## Bài T8/558

*Cho $\triangle ABC$ nội tiếp $(O; R)$. Các đường phân giác trong $AA_1, BB_1, CC_1$ cắt lại $(O)$ tại $A_2, B_2, C_2$. Chứng minh $A_1A_2 + B_1B_2 + C_1C_2 \ge \dfrac{3R}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/558">
</figure>

**Lời giải.** Từ $AA_1 \cdot A_1A_2 = BA_1 \cdot CA_1$ và công thức $AA_1 = \dfrac{2bc\cos\frac{A}{2} }{b + c}$, ta có:
$$A_1A_2 = \frac{a^2}{2(b + c)\cos\frac{A}{2} } = \frac{2R\sin^2\frac{A}{2} }{\cos\frac{B - C}{2} } \ge 2R\sin^2\frac{A}{2}.$$
Tương tự cho $B_1B_2, C_1C_2$ rồi cộng lại:
$$A_1A_2 + B_1B_2 + C_1C_2 \ge 2R\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}\right) = R(3 - (\cos A + \cos B + \cos C)) \ge \frac{3R}{2}$$
do $\cos A + \cos B + \cos C \le \dfrac{3}{2}$. Dấu bằng xảy ra khi $\triangle ABC$ đều. — **Hồ Quang Vinh**

## Bài T9/558

*Giải hệ phương trình* $\begin{cases} \sqrt{2^{2^x} } = 2(y + 1) \\ 2^{2^y} = 2x. \end{cases}$

**Lời giải.** Điều kiện $x > 0, y > -1$. Từ hệ suy ra $2^{2^{x-1} } + 2(x - 1) = 2^{2^y} + 2y$. Xét hàm $f(t) = 2^{2^t} + 2t$ đồng biến trên $\mathbb{R}$, suy ra $y = x - 1$. Thay vào phương trình thứ hai: $g(x) = 2^{2^{x-1} } - 2x = 0$. Do $g''(x) > 0$ trên $(0; +\infty)$, $g(x)$ có tối đa hai nghiệm, dễ thấy $x = 1$ và $x = 2$. Vậy hệ có hai nghiệm $(1; 0)$ và $(2; 1)$. — **Tạ Duy Phượng**

## Bài T10/558

*Tìm tất cả các số nguyên dương $n$ sao cho $\varphi(n) = 12$.*

**Lời giải.** Viết $n = 2^s p_1^{s_1}\cdots p_k^{s_k}$ với $p_i$ nguyên tố lẻ phân biệt. Ta có $\varphi(n) = \varphi(2^s)\prod p_i^{s_i - 1}(p_i - 1) = 12$.
- Nếu $s \in \{0, 1\}$:
  - $k = 1 \Rightarrow p_1 = 13, s_1 = 1 \Rightarrow n \in \{13, 26\}$.
  - $k = 2 \Rightarrow p_1 = 3, p_2 = 7, s_1 = s_2 = 1 \Rightarrow n \in \{21, 42\}$.
- Nếu $s \ge 2$: chỉ có $s = 2, k = 1 \Rightarrow p_1^{s_1 - 1}(p_1 - 1) = 6 \Rightarrow (p_1, s_1) \in \{(7, 1), (3, 2)\} \Rightarrow n \in \{28, 36\}$.

Đáp số: $n \in \{13; 21; 26; 28; 36; 42\}$. — **Đặng Hùng Thắng**

## Bài T11/558

*Tìm tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(2f(a) + f(b)) = 2a + b - 4$ (1) với mọi $a, b \in \mathbb{Z}$.*

**Lời giải.** Cho $b = 4$ trong (1) được $f(2f(a) + f(4)) = 2a$, suy ra $f$ đơn ánh. Do $2a + b - 4 = 2(a - 1) + (b + 2) - 4$ và $f$ đơn ánh nên:
$$2f(a) + f(b) = 2f(a - 1) + f(b + 2), \quad \forall a, b \in \mathbb{Z}.$$
Thay $a = b + 2$ suy ra $f(b + 2) - f(b + 1) = f(b + 1) - f(b)$, tức $f(n) = pn + q$ ($p, q \in \mathbb{Z}$). Thay lại vào (1) thu được $(p, q) \in \{(1, -1), (-1, 2)\}$. Vậy $f(x) = x - 1$ hoặc $f(x) = -x + 2$. — **Nguyễn Văn Mậu**

## Bài T12/558

*Cho $\triangle ABC$ không vuông có trực tâm $H$; $M, N$ là trung điểm $AC, AB$. $(HMN)$ cắt $(BHC)$ tại $K \ne H$; $HK$ cắt $BC$ tại $J$. Giả sử $(BHN)$ tiếp xúc $(CHM)$. Chứng minh $JA = JK$.*

**Lời giải.** Sử dụng bốn bổ đề về tiếp xúc hai đường tròn và điểm liên hợp đẳng giác:
- *Bổ đề 3:* Nếu $P \in AC, Q \in AB$ sao cho $(HP, HQ) \equiv (AB, AC)$ và $J = BC \cap PQ$ thì $O, H$ liên hợp đẳng giác trong $\triangle JBQ$ và $\triangle JCP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-4.svg' | relative_url }}" alt="Minh họa Bổ đề 3 trong Bài T12/558">
</figure>

- *Bổ đề 4:* Với $P, Q$ như trên, điểm đối xứng $L$ của $H$ qua $PQ$ nằm trên $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-5.svg' | relative_url }}" alt="Minh họa Bổ đề 4 trong Bài T12/558">
</figure>

*Trở lại bài toán:* Gọi $P, Q$ là giao điểm thứ hai của $(HMN)$ với $AC, AB$; $L$ đối xứng $H$ qua $PQ$; $J' = PQ \cap BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-6.svg' | relative_url }}" alt="Hình vẽ chính Bài T12/558">
</figure>

Từ điều kiện $(BHN)$ tiếp xúc $(CHM)$ tại $H$ suy ra $(HP, HQ) \equiv (AB, AC) \pmod\pi$, dẫn đến $L \in (APQ)$, $L \in (O)$ (theo Bổ đề 4), và $B, C, P, Q$ đồng viên. Suy ra $AL, PQ, BC$ đồng quy và $HK, PQ, BC$ đồng quy tại $J' \equiv J$. Do đó $JA \cdot JL = JP \cdot JQ = JK \cdot JH$, mà $JL = JH$ nên $JA = JK$. — **Nguyễn Minh Hà**

## Bài L1/558

*Giao thoa sóng hai nguồn cùng pha $S_1S_2 = 4{,}2\text{ cm}$, khoảng cách hai cực đại liên tiếp trên $S_1S_2$ là $0{,}5\text{ cm}$. Điểm $C$ sao cho $CS_1 \perp CS_2$ và nằm trên vân cực tiểu. Tìm khoảng cách lớn nhất từ $S_1$ đến $C$.*

**Lời giải.** Ta có $\dfrac{\lambda}{2} = 0{,}5 \Rightarrow \lambda = 1\text{ cm}$. Điều kiện $d_1^2 + d_2^2 = 4{,}2^2$ và $d_1 - d_2 = k\lambda$ ($k$ bán nguyên). Để $d_1$ lớn nhất chọn $k = 3{,}5$, giải hệ thu được $d_1 = 4{,}150\text{ cm}$. — **Đinh Thị Thái Quỳnh**

## Bài L2/558

*Đoạn mạch $AB$ gồm $L$, biến trở $R$, tụ $C$ nối tiếp ($5\omega^2 LC = 3$). Khi $R = R_0$ công suất cực đại. Gọi $M$ giữa $L, R$ và $N$ giữa $R, C$. Biết $u_{MB} = 290\sqrt{2}\cos\left(\omega t - \dfrac{\pi}{4}\right)$ (V). Viết biểu thức $u_{AN}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-7.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ Fresnel Bài L2/558">
</figure>

**Lời giải.** Từ $5\omega^2 LC = 3 \Rightarrow \dfrac{Z_L}{Z_C} = \dfrac{3}{5}$. Công suất cực đại khi $R = \lvert Z_L - Z_C \rvert$, chọn tỉ lệ $Z_L = 1{,}5 R, Z_C = 2{,}5 R$. Theo giản đồ vectơ: $\tan\varphi_{AN} = 1{,}5 \Rightarrow \varphi_{AN} \approx 56{,}3^\circ$; $\tan\varphi_{MB} = -2{,}5 \Rightarrow \varphi_{MB} \approx -68{,}2^\circ$, suy ra $u_{AN}$ sớm pha hơn $u_{MB}$ góc $124{,}5^\circ$, tức pha ban đầu là $+0{,}44\pi$. Biên độ $U_{0AN} = U_{0MB}\dfrac{\sqrt{1 + 1{,}5^2} }{\sqrt{1 + 2{,}5^2} } = 10\sqrt{674} \approx 259{,}6\text{ V}$. Vậy $u_{AN} = 259{,}6\cos(\omega t + 0{,}44\pi)$ (V). — **Nguyễn Xuân Quang**
