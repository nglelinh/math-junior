---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 445)"
slug: "09-giai-bai-ky-truoc-445"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 449
month: "11"
year: 2014
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/449/09-giai-bai-ky-truoc-445/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/445 (Lớp 6)

*Chứng minh rằng $\underbrace{111\dots 111}_{2014\text{ chữ số }1}\underbrace{222\dots 222}_{2014\text{ chữ số }2} - \underbrace{333\dots 333}_{2014\text{ chữ số }3}$ là một số chính phương.*

**Lời giải.** Đặt $a = \overline{11\dots 11}$ là số viết trong hệ thập phân có 2014 chữ số 1. Lúc đó số được viết bởi 2014 chữ số $b$ là $\overline{bb\dots bb} = b \cdot \overline{11\dots 11} = b \cdot a$ và $10^{2014} - 1 = \overline{99\dots 99} = 9a$. Ta có:
$$C = \overline{111\dots 111222\dots 222} - \overline{333\dots 333} = \overline{111\dots 111}\cdot 10^{2014} + \overline{222\dots 222} - \overline{333\dots 333}$$
$$= a \cdot 10^{2014} + 2a - 3a = a \cdot 10^{2014} - a = a(10^{2014} - 1) = a \cdot 9a = (3a)^2 = (\overline{33\dots 33})^2.$$
Vậy số $C$ là số chính phương. $\square$

*Nhận xét:* Một số bạn biến đổi dài. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Phòng, Hà Nam, Nghệ An, Quảng Ngãi có lời giải đúng.
— **VIỆT HẢI**

## Bài T2/445 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{BAC} > 90^\circ$ và độ dài ba cạnh là ba số chẵn liên tiếp. Tính độ dài ba cạnh của tam giác đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-t2-445.svg' | relative_url }}" alt="Hình vẽ Bài T2/445">
  <figcaption>Hình vẽ Bài T2/445</figcaption>
</figure>

**Lời giải.** Vẽ $BH \perp AC$ tại $H$. Vì $\widehat{BAC} > 90^\circ$ nên $BC$ là cạnh lớn nhất của tam giác $ABC$ và $A$ nằm giữa $H$ và $C$.
Tam giác $HAB$ vuông tại $H \Rightarrow AB^2 = BH^2 + AH^2$ (định lí Pythagore).
Tam giác $HBC$ vuông tại $H \Rightarrow BC^2 = BH^2 + CH^2$ (định lí Pythagore).
Ta có:
$$BC^2 = BH^2 + CH^2 = BH^2 + (AH + AC)^2 > BH^2 + AH^2 + AC^2 \text{ hay } BC^2 > AB^2 + AC^2 \tag{*}$$
Gọi độ dài ba cạnh của tam giác là $n - 2,\, n,\, n + 2$ ($n$ chẵn, $n > 2$). Vì $BC$ là cạnh lớn nhất nên $BC = n + 2$.
Từ $(*)$ ta có $(n + 2)^2 > (n - 2)^2 + n^2 \Rightarrow 8n > n^2 \Rightarrow n < 8$.
Mà $(n - 2) + n > n + 2$ (BĐT tam giác) nên $n > 4$. Từ $4 < n < 8$, $n$ chẵn $\Rightarrow n = 6$.
Vậy độ dài ba cạnh của tam giác là $4;\, 6;\, 8$. $\square$

*Nhận xét:* 1) Nhiều bạn sử dụng $BC^2 > AB^2 + AC^2$ nhưng không chứng minh. 2) Nếu thay "ba số chẵn liên tiếp" bằng "ba số tự nhiên liên tiếp" hoặc "ba số lẻ liên tiếp" ta cũng thu được những kết quả thú vị. Nhiều bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định có lời giải tốt.
— **NGUYỄN XUÂN BÌNH**

## Bài T3/445

*Cho hai số thực dương $a, b$ thỏa mãn $a + b$ và $ab$ là các số nguyên dương và $[a^2 + ab] + [b^2 + ab]$ là số chính phương, ở đó kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$. Chứng minh rằng $a, b$ là các số nguyên dương.*

**Lời giải.**
- Do $x - 1 < [x] \le x$ nên $[a^2 + ab] + [b^2 + ab] \le a^2 + ab + b^2 + ab = (a + b)^2$ và $[a^2 + ab] + [b^2 + ab] > (a + b)^2 - 2$.
  Ta có: $(a + b)^2 - 2 < [a^2 + ab] + [b^2 + ab] \le (a + b)^2$.
- Nếu $a + b = 1$ thì $0 < a < 1$ và $0 < b < 1$, suy ra $ab < 1$ trái với giả thiết.
- Nếu $a + b \ge 2$ thì giữa hai số $(a + b)^2$ và $(a + b)^2 - 2$ không tồn tại một số chính phương nào. Do đó $[a^2 + ab] + [b^2 + ab] = (a + b)^2 = a^2 + b^2 + 2ab$.
  Mặt khác, do $ab$ nguyên dương nên $[a^2 + ab] + [b^2 + ab] = [a^2] + [b^2] + 2ab$.
  Suy ra $[a^2] + [b^2] = a^2 + b^2$.
  Ta có $[a^2] \le a^2;\, [b^2] \le b^2 \Rightarrow [a^2] + [b^2] \le a^2 + b^2$, đẳng thức xảy ra khi và chỉ khi $[a^2] = a^2;\, [b^2] = b^2 \Rightarrow a^2$ và $b^2$ là các số nguyên dương. $(*)$
- Mặt khác, $a + b$ nguyên dương và $a - b = \dfrac{a^2 - b^2}{a + b}$ hữu tỉ, suy ra $a, b$ hữu tỉ. $(**)$

Từ $(*)$ và $(**)$ suy ra $a, b$ nguyên dương. $\square$

*Nhận xét:* Dễ chứng minh: nếu $a + b$ và $a - b$ hữu tỉ thì $a, b$ hữu tỉ; nếu $a$ hữu tỉ dương và $a^2$ nguyên dương thì $a$ nguyên dương. Nhiều bạn ở Bình Định, Vĩnh Phúc, Nghệ An, Quảng Ngãi, Hà Nội có lời giải đúng.
— **NGUYỄN ANH QUÂN**

## Bài T4/445

*Cho tam giác nhọn $ABC$ với các đường cao $AD, BE, CF$. Trên tia đối của các tia $DA, EB, FC$ lần lượt lấy các điểm $M, N, P$ sao cho $\widehat{BMC} = \widehat{CNA} = \widehat{APB} = 90^\circ$. Chứng minh rằng các đường thẳng chứa các cạnh của lục giác $APBMCN$ cùng tiếp xúc với một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-t4-445.svg' | relative_url }}" alt="Hình vẽ Bài T4/445">
  <figcaption>Hình vẽ Bài T4/445</figcaption>
</figure>

**Lời giải.** Vì $BE, CF$ là các đường cao trong tam giác $ABC$ nên ta có $AE \cdot AC = AF \cdot AB$ (1).
Áp dụng hệ thức trong các tam giác vuông $ANC$ và $APB$ ta có $AE \cdot AC = AN^2;\, AF \cdot AB = AP^2$ (2).
Từ (1) và (2) suy ra $AN = AP$. Tương tự ta nhận được $BP = BM$ và $CM = CN$.

Gọi $O$ là giao điểm của các đường trung trực của $MN, NP, PM$. Do các tam giác $PAN, PBM, MCN$ cân nên $AO, BO, CO$ tương ứng là các đường phân giác của các góc $\widehat{PAN}, \widehat{PBM}, \widehat{MCN}$. Mặt khác, theo tính chất đối xứng ta có
$$\widehat{OPA} = \widehat{ONA}; \quad \widehat{ONC} = \widehat{OMC}; \quad \widehat{OPB} = \widehat{OMB} \tag{3}$$
Lại có $\widehat{OPA} = \widehat{ONA} \Rightarrow \widehat{OPB} = \widehat{ONC}$. Kết hợp với (3), suy ra $\widehat{OMB} = \widehat{OMC}$.
Tương tự ta có $\widehat{OPB} = \widehat{OPA};\, \widehat{ONA} = \widehat{ONC}$.
Vậy các đường phân giác của các góc $\widehat{BMC}, \widehat{MCN}, \widehat{CNA}, \widehat{NAP}, \widehat{APB}, \widehat{PBM}$ đồng quy tại $O$. Do đó các cạnh của lục giác $APBMCN$ cùng tiếp xúc với một đường tròn. $\square$

*Nhận xét:* Các bạn ở Hà Nội, Phú Thọ có lời giải tốt.
— **NGUYỄN THANH HỒNG**

## Bài T5/445

*Tìm số nguyên $m$ để phương trình $x^3 + (m + 1)x^2 - (2m - 1)x - (2m^2 + m + 4) = 0$ (1) có nghiệm nguyên.*

**Lời giải.**

*Cách 1.* Biến đổi PT (1) như sau:
$$x^3 + (m + 1)x^2 - (2m - 1)x - (m + 1)(2m - 1) = 5 \Leftrightarrow (x + m + 1)(x^2 - 2m + 1) = 5 \tag{2}$$
Do $m$ và $x$ là các số nguyên nên $x + m + 1$ và $x^2 - 2m + 1$ là các ước nguyên của $5$.
Nhận thấy $x + m + 1$ và $x^2 - 2m + 1$ là số lẻ nên $x$ và $m$ là số chẵn. Suy ra $x^2 - 2m + 1$ chia $4$ dư $1$, do đó $x^2 - 2m + 1 \in \{1; 5\}$. Xảy ra hai khả năng:
1. $\begin{cases} x + m + 1 = 1 \\ x^2 - 2m + 1 = 5 \end{cases} \Leftrightarrow \begin{cases} m = -x \\ x^2 + 2x - 4 = 0 \end{cases}$ có nghiệm $x = -1 \pm \sqrt{5}$ không nguyên nên loại.
2. $\begin{cases} x + m + 1 = 5 \\ x^2 - 2m + 1 = 1 \end{cases} \Leftrightarrow \begin{cases} m = -x + 4 \\ x^2 + 2x - 8 = 0 \end{cases}$ có nghiệm nguyên $x = 2$ và $x = -4$, suy ra $m = 2$ và $m = 8$.

*Cách 2.* Biến đổi PT (1) thành $2m^2 - (x^2 - 2x - 1)m - (x^3 + x^2 + x - 4) = 0$ (3).
Coi (3) là PT bậc hai ẩn $m$ với $\Delta = (x^2 - 2x - 1)^2 + 8(x^3 + x^2 + x - 4) = (x^2 + 2x + 3)^2 - 40$.
Để PT (1) có nghiệm nguyên thì $\Delta$ phải là số chính phương. Đặt $(x^2 + 2x + 3)^2 - 40 = k^2$ ($k \in \mathbb{N}$):
$$(x^2 + 2x + 3 + k)(x^2 + 2x + 3 - k) = 40.$$
Vì hai thừa số cùng chẵn và $x^2 + 2x + 3 + k > x^2 + 2x + 3 - k > 0$ nên xét $40 = 20 \cdot 2 = 10 \cdot 4$:
1. $\begin{cases} x^2 + 2x + 3 + k = 20 \\ x^2 + 2x + 3 - k = 2 \end{cases} \Leftrightarrow \begin{cases} k = 9 \\ x^2 + 2x - 8 = 0 \end{cases} \Rightarrow x = 2;\, x = -4 \Rightarrow m = 2,\, m = 8$.
2. $\begin{cases} x^2 + 2x + 3 + k = 10 \\ x^2 + 2x + 3 - k = 4 \end{cases} \Leftrightarrow \begin{cases} k = 3 \\ x^2 + 2x - 4 = 0 \end{cases}$ (loại).

Vậy $m = 2$ hoặc $m = 8$. $\square$

*Nhận xét:* Nhiều bạn ở Phú Thọ, Nghệ An, Quảng Bình, Quảng Ngãi, Kon Tum có lời giải tốt.
— **PHẠM THỊ BẠCH NGỌC**

## Bài T6/445

*Chứng minh rằng với mọi số thực $a, b, c$ lớn hơn 1 ta luôn có:*
$$(\log_b a + \log_c a - 1)(\log_c b + \log_a b - 1)(\log_a c + \log_b c - 1) \le 1.$$

**Lời giải.** *(Theo số đông các bạn gửi bài về tòa soạn)*
Do $\log_a b \cdot \log_b c \cdot \log_c a = 1$ và $a, b, c > 1$ nên tồn tại các số thực dương $x, y, z$ thỏa mãn:
$$\log_a b = \frac{x}{y}; \quad \log_b c = \frac{y}{z}; \quad \log_c a = \frac{z}{x}.$$
Bất đẳng thức cần chứng minh tương đương với:
$$\left(\frac{y}{x} + \frac{z}{x} - 1\right)\left(\frac{z}{y} + \frac{x}{y} - 1\right)\left(\frac{x}{z} + \frac{y}{z} - 1\right) \le 1 \Leftrightarrow (y + z - x)(z + x - y)(x + y - z) \le xyz \tag{1}$$
- Không thể có hai trong ba thừa số vế trái của (1) cùng âm (vì cộng lại sẽ suy ra một biến âm, vô lí).
- Nếu có đúng một thừa số âm và hai thừa số còn lại không âm thì (1) hiển nhiên đúng.
- Nếu cả ba thừa số đều không âm, theo BĐT Cauchy:
  $$\sqrt{(y + z - x)(z + x - y)} \le z; \quad \sqrt{(x + y - z)(y + z - x)} \le y; \quad \sqrt{(z + x - y)(x + y - z)} \le x.$$
  Nhân theo vế ba bất đẳng thức trên ta được (1). Đẳng thức xảy ra khi $x = y = z \Leftrightarrow a = b = c$. $\square$

*Nhận xét:* Nhiều bạn ở Bắc Ninh, Nghệ An, Hà Nội, Tiền Giang, Long An, Vũng Tàu có bài giải tốt.
— **NGUYỄN ANH DŨNG**

## Bài T7/445

*Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $K$ là trung điểm của $BC$. Các tiếp tuyến với đường tròn $(O)$ tại $B$ và $C$ cắt nhau tại $J$. Chứng minh rằng $HK, JD, EF$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-t7-445.svg' | relative_url }}" alt="Hình vẽ Bài T7/445">
  <figcaption>Hình vẽ Bài T7/445</figcaption>
</figure>

**Lời giải.** Giả sử $EF \cap BC = G$; $HK \cap EF = I$; $GA \cap (O) = R$ ($R \ne A$); $OA \cap EF = M$.
Ta có $\overline{GB}\cdot\overline{GC} = \overline{GR}\cdot\overline{GA} = \overline{GF}\cdot\overline{GE}$, suy ra $R$ nằm trên đường tròn đường kính $AH$, hay $HR \perp AG$.
Áp dụng định lí Brocard cho tứ giác nội tiếp $BFEC$ với $BF \cap CE = A;\, EF \cap BC = G$ và chú ý rằng $K$ là tâm đường tròn ngoại tiếp tứ giác $BFEC$, ta được $HK \perp AG$. Từ đó ba điểm $H, K, R$ thẳng hàng.

Xét cực và đối cực đối với đường tròn $(O)$. Dễ thấy $(GDBC) = -1$, nên đường đối cực của $D$ đi qua $G$ (1).
Mặt khác, đường đối cực của $J$ là $BC$ đi qua $D$, nên theo định lí La Hire đường đối cực của $D$ đi qua $J$ (2).
Từ (1) và (2) suy ra $GJ$ là đường đối cực của $D$ đối với $(O)$, suy ra $OD \perp GJ$. Kết hợp với $GK \perp OJ$ suy ra $D$ là trực tâm tam giác $GOJ$, do đó $JD \perp GO$ (3).

Tiếp theo ta chứng minh $DI \perp GO$. Gọi $N = DI \cap GO$. Dễ thấy $OA \perp EF$ tại $M$ nên tứ giác $ARIM$ nội tiếp. Từ đó
$$\overline{GI}\cdot\overline{GM} = \overline{GR}\cdot\overline{GA} = \overline{GB}\cdot\overline{GC} = \overline{GD}\cdot\overline{GK}$$
(do $(GDBC) = -1$ và $K$ là trung điểm $BC$ nên theo hệ thức Maclaurin $\overline{GB}\cdot\overline{GC} = \overline{GD}\cdot\overline{GK}$).
Suy ra tứ giác $IMKD$ nội tiếp $\Rightarrow \widehat{BDN} = \widehat{IMK}$, mà tứ giác $GMOK$ nội tiếp nên $\widehat{IMK} = \widehat{NOK}$.
Vì vậy $\widehat{BDN} = \widehat{NOK}$, suy ra tứ giác $DNOK$ nội tiếp. Do đó $\widehat{DNO} = 90^\circ$, hay $DI \perp GO$ (4).
Từ (3) và (4) suy ra $D, I, J$ thẳng hàng, hay ba đường thẳng $HK, JD, EF$ đồng quy tại $I$ (đpcm). $\square$

*Nhận xét:* Nhiều bạn ở Hà Nội, Yên Bái, Hà Nam, Nghệ An, Hà Tĩnh, Bình Định có lời giải tốt.
— **HỒ QUANG VINH**

## Bài T8/445

*Tìm hàm số $f: \mathbb{R} \to \mathbb{R}$ bị chặn trên một khoảng chứa điểm $0$ và thỏa mãn $2f(2x) = x + f(x)$ với mọi $x \in \mathbb{R}$.*

**Lời giải.** Giả sử $f(x)$ là hàm số thỏa mãn bài toán. Chú ý $x = 2\cdot\dfrac{2x}{3} - \dfrac{x}{3}$. Do đó:
$$2f(2x) = x + f(x) \Leftrightarrow 2\left(f(2x) - \frac{2x}{3}\right) = f(x) - \frac{x}{3}.$$
Đặt $g(x) = f(x) - \dfrac{x}{3}$. Ta suy ra
$$g(x) = \frac{1}{2}g\left(\frac{x}{2}\right) = \frac{1}{2^2}g\left(\frac{x}{2^2}\right) = \dots = \frac{1}{2^n}g\left(\frac{x}{2^n}\right) = \dots$$
Từ giả thiết ta có $\exists a \in \mathbb{R}^+,\, \exists M \in \mathbb{R}^+$ sao cho $|f(x)| \le M,\,\forall x \in \mathbb{R},\, |x| < a$.
Bởi vậy $\forall x \in \mathbb{R}$, xét $n \in \mathbb{N}^*$ đủ lớn sao cho $\dfrac{|x|}{2^n} < a$, ta nhận được
$$|g(x)| = \frac{1}{2^n}\left|g\left(\frac{x}{2^n}\right)\right| \le \frac{1}{2^n}\left(M + \frac{a}{3}\right) \to 0 \text{ khi } n \to +\infty.$$
Từ đó suy ra $g(x) = 0,\,\forall x \in \mathbb{R}$, tức là $f(x) \equiv \dfrac{x}{3}$.
Các biến đổi trên là tương đương nên có duy nhất một hàm số thỏa mãn là $f(x) = \dfrac{x}{3},\, \forall x \in \mathbb{R}$. $\square$

*Nhận xét:* Các bạn ở Hà Nội, Nam Định, Hà Tĩnh có lời giải tốt.
— **NGUYỄN MINH ĐỨC**

## Bài T9/445

*Cho đa thức $f(x) = x^3 - 3x^2 + 9x + 1964$. Chứng minh rằng tồn tại số nguyên $a$ sao cho $f(a)$ chia hết cho $3^{2014}$.*

**Lời giải.** *(Theo bạn Trần Hậu Mạnh Cường, 12T1, THPT chuyên Hà Tĩnh)*
Ta có $f(x) = (x - 1)^3 + 6(x - 1) + 1971 \Rightarrow f(9x + 1) = (9x)^3 + 6 \cdot 9x + 1971 = 27(27x^3 + 2x + 73)$.
Xét đa thức $g(x) = 27x^3 + 2x + 73$ và tập $A = \{g(i)\}_{i=1}^{3^n}$. Ta chứng minh $A$ là một hệ đầy đủ $\pmod{3^n}$.
Thật vậy, giả sử trái lại tồn tại $1 \le i < j \le 3^n$ sao cho $g(i) \equiv g(j) \pmod{3^n}$:
$$27i^3 + 2i + 73 \equiv 27j^3 + 2j + 73 \pmod{3^n} \Rightarrow (i - j)\left[27(i^2 + j^2 + ij) + 2\right] \mathrel{\vdots} 3^n.$$
Vì $27(i^2 + j^2 + ij) + 2 \not\mathrel{\vdots} 3$ nên $j - i \mathrel{\vdots} 3^n$ (vô lí).
Vậy $A$ là hệ đầy đủ $\pmod{3^n}$. Do đó tồn tại $1 \le k_n \le 3^n$ sao cho $g(k_n) \mathrel{\vdots} 3^n$.
Đặt $a_n = 9k_n + 1$ ta có $f(a_n) = 27g(k_n) \mathrel{\vdots} 3^{n+3}$.
Với $n = 2011$ ta có $f(a_{2011}) \mathrel{\vdots} 3^{2014}$. $\square$

*Nhận xét:* Các bạn ở Hà Nội, Đà Nẵng, Quảng Trị, Bình Định, Nam Định có lời giải tốt.
— **ĐẶNG HÙNG THẮNG**

## Bài T10/445

*Tồn tại hay không hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho với mọi $x \in \mathbb{R}$, trong các số $f(x), f(x + 1), f(x + 2)$ luôn có hai số hữu tỉ và một số vô tỉ?*

**Lời giải.** *Nhận xét:* Không thể tồn tại hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho với mọi $x$, trong hai số $f(x), f(x + 1)$ có một số vô tỉ và một số hữu tỉ.

*Chứng minh nhận xét:* Giả sử tồn tại hàm $f$ thỏa mãn nhận xét. Xét $h(x) = f(x) + f(x + 1)$ và $g(x) = f(x) - f(x + 1)$.
- Nếu $h(x)$ và $g(x)$ đều là hàm hằng thì $f(x) = \dfrac{h(x) + g(x)}{2}$ cũng là hàm hằng (loại).
- Nếu $h(x)$ và $g(x)$ không đồng thời là hàm hằng thì không mất tính tổng quát giả sử $h(x)$ không hằng. Khi đó tồn tại $x_1, x_2$ sao cho $h(x_1) < h(x_2) \Rightarrow$ tồn tại số hữu tỉ $q \in [h(x_1); h(x_2)]$. Vì $h$ liên tục, theo định lí giá trị trung gian, tồn tại $x_0 \in [x_1; x_2]$ sao cho $h(x_0) = q$, tức là $f(x_0) + f(x_0 + 1) = q$. Vì $q$ hữu tỉ nên $f(x_0)$ và $f(x_0 + 1)$ đồng thời hữu tỉ hoặc đồng thời vô tỉ, trái giả thiết. Nhận xét được chứng minh.

Quay lại bài toán, xét 3 trường hợp đối với một $x$ cố định:
- $f(x)$ hữu tỉ, $f(x + 1)$ và $f(x + 2)$ vô tỉ;
- $f(x + 1)$ hữu tỉ, $f(x)$ và $f(x + 2)$ vô tỉ;
- $f(x + 2)$ hữu tỉ, $f(x)$ và $f(x + 1)$ vô tỉ.
(Ở đây giả thiết có 2 số hữu tỉ và 1 số vô tỉ; xét tương tự lập luận hàm liên tục cho các giá trị hữu tỉ/vô tỉ trên từng cặp bước nhảy $1$ hoặc $2$.) Từ nhận xét trên ta thấy trong cả 3 trường hợp đều không tồn tại hàm $f$. $\square$

*Nhận xét:* Có thể chứng minh bằng phản chứng và định lí giá trị trung gian nhận xét: nếu $f: \mathbb{R} \to \mathbb{R}$ liên tục và chỉ nhận giá trị vô tỉ thì $f(x) \equiv C$. Các bạn ở Yên Bái, Bình Định, Long An giải đúng bài này.
— **TRẦN HỮU NAM**

## Bài T11/445

*Cho dãy số $\{a_n\}_1^\infty$ được xác định bởi $a_1 = 1,\, a_2 = 2014$, $a_{n+1} = \dfrac{2013 a_n}{n} + \left(1 + \dfrac{2013}{n - 1}\right)a_{n-1}$ với mọi $n = 2, 3, \dots$ Tìm $\displaystyle\lim_{n \to \infty}\left(\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n}\right)$.*

**Lời giải.** *(Theo đa số các bạn)*

*Cách 1.* Ta có:
$$a_{n+1} = 2013\left(\frac{a_n}{n} + \frac{a_{n-1}}{n - 1}\right) + a_{n-1} = 2013\left(\frac{a_n}{n} + \frac{a_{n-1}}{n - 1} + \frac{a_{n-2}}{n - 2} + \frac{a_{n-3}}{n - 3}\right) + a_{n-3} = \dots = 2013\left(\sum_{i=1}^n \frac{a_i}{i}\right) + a_1.$$
Suy ra
$$a_{n+2} = 2013\left(\sum_{i=1}^{n+1} \frac{a_i}{i}\right) + a_1 = \frac{2013 a_{n+1}}{n + 1} + a_{n+1}.$$
Vậy $a_{n+1} = a_n\left(\dfrac{2013}{n} + 1\right)$ với mọi $n = 1, 2, \dots$, tức là $\dfrac{a_{n+1}}{a_n} = \dfrac{n + 2013}{n}$ và
$$a_n = \frac{(2013 + 1)(2013 + 2)\dots(2013 + n - 1)}{(n - 1)!}, \quad n = 2, 3, \dots$$
Suy ra
$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} = 1 + \frac{1}{2014} + \sum_{k=3}^n \frac{(k - 1)!}{(2013 + 1)(2013 + 2)\dots(2013 + k - 1)}$$
$$= 1 + \frac{1}{2012}\left(1 - \frac{2!}{2014}\right) + \frac{1}{2012}\sum_{k=3}^n \left(\frac{(k - 1)!}{(2013 + 1)\dots(2013 + k - 2)} - \frac{k!}{(2013 + 1)\dots(2013 + k - 1)}\right)$$
$$= 1 + \frac{1}{2012} - \frac{n!}{2012 \times 2014 \times 2015 \times \dots \times (2013 + n - 1)}.$$
Do $\displaystyle\lim_{n \to \infty} \frac{n!}{2012 \times 2014 \times \dots \times (2013 + n - 1)} = 0$ nên
$$\lim_{n \to \infty}\left(\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n}\right) = \frac{2013}{2012}.$$

*Cách 2.* Dễ thấy $a_n = C_{n+2012}^{2013}$, từ đó
$$\frac{1}{a_n} = \frac{2013!}{2012}\left(\frac{1}{(n + 2011)\dots(n + 1)n} - \frac{1}{(n + 2012)\dots(n + 1)}\right),$$
từ đó tính tổng sai phân và suy ra đpcm. $\square$

*Nhận xét:* Nhiều bạn ở Hà Tĩnh, Tiền Giang, Hưng Yên, Yên Bái, Hà Nội, Quảng Ngãi, Nghệ An, Bình Định, Vĩnh Long có lời giải đúng.
— **NGUYỄN VĂN MẬU**

## Bài T12/445

*Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. Các cạnh $AB, BC$ tiếp xúc với $(I)$ lần lượt tại $M, N$. Gọi $E$ là giao điểm của $AC$ và $MN$; $F$ là giao điểm của $BC$ và $DE$. $DM$ cắt $(I)$ tại điểm $T$ khác $M$. Chứng minh rằng $FT$ là tiếp tuyến của $(I)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-t12-445.svg' | relative_url }}" alt="Hình vẽ Bài T12/445">
  <figcaption>Hình vẽ Bài T12/445</figcaption>
</figure>

**Lời giải.** *(Theo bạn Phùng Đắc Vũ Anh, 12T1, THPT chuyên Amsterdam, Hà Nội)*
Gọi $P, Q$ thứ tự là tiếp điểm của $CD, DA$ với $(I)$; $S$ là giao điểm của $TN$ và $PQ$ (hình vẽ).
Các kết quả quen thuộc:
- $P, Q, E$ thẳng hàng;
- $AC, BD, MP, NQ$ đồng quy (tại $K$).

Áp dụng định lí Pascal cho lục giác suy biến $\begin{pmatrix} M & N & Q \\ Q & P & T \end{pmatrix}$ với $QQ \cap MT = D$, $QP \cap NT = S$, $MP \cap NQ = K$, suy ra $D, S, K$ thẳng hàng.

Xét cực và đối cực đối với $(I)$. Ta có $B$ là cực của $MN$, $D$ là cực của $PQ$, do đó $E = MN \cap PQ$ là cực của $BD$. Suy ra $E, S$ liên hợp (vì $S \in DK \equiv BD$). Điều đó có nghĩa $S$ là cực của $DE$ (vì $D, S$ liên hợp). Vậy $S, F$ liên hợp (vì $F \in DE$). Do đó $F$ là cực của $SN$ (vì $N, F$ liên hợp). Suy ra $F, T$ liên hợp (vì $T \in SN$). Nói cách khác $FT$ tiếp xúc với $(I)$. $\square$

*Nhận xét:* Ngoài bạn Vũ Anh, có 8 bạn ở Kon Tum, Nghệ An, Thanh Hóa, Hà Nội, Hà Tĩnh tham gia giải đúng.
— **NGUYỄN MINH HÀ**

## Bài L1/445

*Một thanh cứng đồng chất, tiết diện đều, chiều dài $L$ được treo nằm ngang bởi hai sợi dây mảnh, không giãn cùng chiều dài $l$ như hình vẽ. Kích thích cho thanh cứng dao động nhỏ trong mặt phẳng hai dây. Xác định chiều dài $l$ theo $L$ để chu kì dao động của thanh là nhỏ nhất và tính chu kì đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-l1-445.svg' | relative_url }}" alt="Hình vẽ Bài L1/445">
  <figcaption>Hình vẽ Bài L1/445</figcaption>
</figure>

**Lời giải.** Xét khi thanh lệch khỏi phương ngang một góc nhỏ $\varphi$ (đường cao $OG$ lệch khỏi phương thẳng đứng góc $\varphi$). Phương trình quay quanh $O$: $mg\cdot OG\sin\varphi = -I_O \varphi''$
$$\Leftrightarrow mg\sqrt{l^2 - \frac{L^2}{4}} \sin\varphi = -m\left(\frac{L^2}{12} + l^2 - \frac{L^2}{4}\right)\varphi''.$$
Với góc $\varphi$ nhỏ ($\sin\varphi \approx \varphi$), biến đổi ta được:
$$\varphi'' + \frac{3g\sqrt{4l^2 - L^2}}{6l^2 - L^2}\varphi = 0.$$
Như vậy thanh dao động điều hòa với chu kì:
$$T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{6l^2 - L^2}{3g\sqrt{4l^2 - L^2}}}.$$
Để chu kì dao động nhỏ nhất ta sử dụng đạo hàm hoặc bất đẳng thức Cauchy, tìm được $l = \dfrac{L}{\sqrt{3}}$ và chu kì nhỏ nhất khi ấy bằng:
$$T_{\min} = 2\pi\sqrt{\frac{L}{\sqrt{3}\,g}}.$$

*Nhận xét:* Các bạn ở Nam Định, Nghệ An, Bình Phước có lời giải đúng.
— **NGUYỄN XUÂN QUANG**

## Bài L2/445

*Mạch điện vô hạn là mạch điện tạo thành từ vô số mắt mạch giống nhau, nối liên tiếp theo một quy luật nhất định, sao cho khi thêm vào (hay bớt đi) một mắt mạch thì điện trở của cả đoạn mạch vẫn không thay đổi. Cho mạch điện vô hạn biểu diễn trên các sơ đồ (a) và (b). Mạch (a) tạo thành từ vô số các mắt như nhau gồm có ba điện trở $r, 2r, 3r$; Mạch (b) tạo thành từ vô số các hình vuông, cấu tạo từ các dây dẫn đồng chất, nối nội tiếp trong hình vuông khác, mà điện trở của mỗi cạnh hình vuông là $r$. Xác định điện trở của mỗi đoạn mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-l2-445-de.svg' | relative_url }}" alt="Hình vẽ đề bài L2/445">
  <figcaption>Sơ đồ mạch điện (a) và (b)</figcaption>
</figure>

**Lời giải.** *(Giới thiệu lời giải của bạn Chu Minh Thông, A3-K41, THPT chuyên Phan Bội Châu, Nghệ An)*

**a)** Gọi điện trở của đoạn mạch là $R$. Vì mạch vô hạn nên khi thêm hay bớt một mắt mạch thì điện trở của cả đoạn mạch không thay đổi, ta có sơ đồ tương đương:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-l2-445-giai-a.svg' | relative_url }}" alt="Sơ đồ tương đương mạch (a)">
  <figcaption>Mạch tương đương câu (a)</figcaption>
</figure>

Điện trở của cả đoạn mạch:
$$R = \frac{2rR}{R + 2r} + 4r \Leftrightarrow R^2 - 4rR - 8r^2 = 0.$$
Giải phương trình ta thu được $R = 2r(1 + \sqrt{3})$.

**b)** Do tính đối xứng nên những điểm có cùng điện thế có thể chập lại với nhau. Ta có hai dạng mạch tương đương như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-09-l2-445-giai-b.svg' | relative_url }}" alt="Sơ đồ tương đương mạch (b)">
  <figcaption>Mạch tương đương câu (b)</figcaption>
</figure>

Tương tự mạch a) ta có phương trình:
$$R_{A'B'}^2 - r R_{A'B'} - r\cdot\frac{r}{4} = 0.$$
Nghiệm của phương trình: $R_{A'B'} = \dfrac{(\sqrt{2} + 1)}{2}r$.
Từ đó tính được:
$$R_{AB} = \frac{r}{2} + \frac{\dfrac{r}{4}\cdot\dfrac{(\sqrt{2} + 1)}{2}r}{\dfrac{r}{4} + \dfrac{(\sqrt{2} + 1)}{2}r} = \frac{r\sqrt{2}}{2}.$$

*Nhận xét:* Các bạn Phạm Ngọc Nam (Nam Định) và Chu Minh Thông (Nghệ An) có lời giải đúng.
— **ĐẶNG THANH HẢI**
