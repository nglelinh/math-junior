---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/535 – T12/535, L1/535 – L2/535)"
slug: "07-giai-bai-ky-truoc-535"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 539
month: 5
year: 2022
magazine_pages: "26–34"
pages: "26–34"
lang: vi
permalink: /thtt/539/07-giai-bai-ky-truoc-535/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/535 (Lớp 6)

*Cho $a, b$ là các số tự nhiên lẻ nguyên tố cùng nhau. Tìm tất cả các giá trị có thể có của $\gcd\left(2^a + 2^{\frac{a+1}{2}} + 1;\ 2^b + 2^{\frac{b+1}{2}} + 1\right)$.*

**Lời giải.** Ta dùng thuật toán Euclid: với các số tự nhiên dương $m = n + p$ thì $\gcd(m; n) = \gcd(n; p)$. Giả sử $a > b$, đặt $e = \gcd\left(2^a + 2^{\frac{a+1}{2}} + 1;\ 2^b + 2^{\frac{b+1}{2}} + 1\right)$.
Vì $\left(2^a + 2^{\frac{a+1}{2}} + 1\right)\left(2^a - 2^{\frac{a+1}{2}} + 1\right) = (2^a + 1)^2 - 2^{a+1} = 4^a + 1$, suy ra $e \mid (4^a + 1) \mid (4^{2a} - 1) = 16^a - 1$. Tương tự $e \mid (16^b - 1)$, nên $e \mid 16^b(16^{a-b} - 1)$.
Số $4^a + 1$ lẻ và không chia hết cho $3$ nên $e$ lẻ và $e \ne 3$, suy ra $e \mid (16^{a-b} - 1)$. Áp dụng liên tiếp bước trừ như thuật toán Euclid cho cặp $(a, b)$ với $\gcd(a, b) = 1$, ta đi tới $e \mid (16^1 - 1) = 15$. Vì $3 \nmid e$ nên $e \in \{1; 5\}$.
- Khi $a = 3, b = 1$: $e = \gcd(13; 5) = 1$.
- Khi $a = 7, b = 1$: $e = \gcd(145; 5) = 5$.
Vậy giá trị có thể có của ước chung lớn nhất là $1$ hoặc $5$.
*NGUYỄN VIỆT HẢI* *(Ghi nhận bạn Lê Tuấn Hiệp, Hưng Yên giải đúng).*

## Bài T2/535

*Biết $N$ là số chẵn không chia hết cho $10$, hãy tìm chữ số hàng chục của số $N^{20}$ và chữ số hàng trăm của $N^{200}$.*

**Lời giải.**
- Vì $N$ chẵn nên $4 \mid N^2 \mid N^{20}$. Mặt khác $5 \nmid N$ nên $N = 5k \pm 1$ hoặc $5k \pm 2$, từ đó $N^{20} \equiv 1 \pmod{25}$. Hai chữ số tận cùng của $N^{20}$ phải thuộc $\{01, 26, 51, 76\}$ và chia hết cho $4$, nên là $76$. Chữ số hàng chục của $N^{20}$ là **$7$**.
- Vì $2 \mid N$ nên $8 \mid N^3 \mid N^{200}$. Đặt $N^{20} = 25m + 1$ thì $N^{200} = (25m + 1)^{10} \equiv 1 \pmod{125}$. Ba chữ số tận cùng của $N^{200}$ phải thuộc $\{001, 251, 376, 501, 626, 751, 876\}$ và chia hết cho $8$, nên là $376$. Chữ số hàng trăm của $N^{200}$ là **$3$**.
*PHẠM THỊ BẠCH NGỌC* *(Tuyên dương 2 bạn tại Nghệ An giải đúng).*

## Bài T3/535

*Cho trước số nguyên tố $p$. Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $x^2 - (p + 2)x + 2p + 1 = p^y$.*

**Lời giải.** Rõ ràng $p^y \in \mathbb{Z} \Rightarrow y \ge 0$.
- Nếu $y = 0$: $x^2 - (p + 2)x + 2p = 0 \Leftrightarrow (x - 2)(x - p) = 0 \Leftrightarrow x \in \{2, p\}$.
- Nếu $y \ge 1$: viết lại $(x - 1)(x - p - 1) + p = p^y$. Vì $(x - 1) - (x - p - 1) = p$, nếu tích $(x - 1)(x - p - 1)$ chia hết cho $p$ thì nó chia hết cho $p^2$. Do $p^2 \nmid p$, suy ra $p^2 \nmid p^y \Rightarrow y = 1$. Khi đó $(x - 1)(x - p - 1) = 0 \Leftrightarrow x \in \{1, p + 1\}$.
Vậy tập nghiệm là $\{(2; 0), (1; 1), (3; 1)\}$ nếu $p = 2$; và $\{(2; 0), (p; 0), (1; 1), (p + 1; 1)\}$ nếu $p \ne 2$.
*NGUYỄN MINH ĐỨC* *(Ghi nhận nhiều bạn tại Bắc Ninh, Nghệ An, Hà Tĩnh giải đúng).*

## Bài T4/535

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Tiếp tuyến tại $B$ và $C$ cắt nhau tại $M$. $OM$ cắt $BC$ tại $I$, $AM$ cắt đường tròn $(O)$ tại $N$, kẻ đường kính $NP$. Các đường thẳng $PA$ và $BC$ cắt nhau tại $E$ và $Q$ là giao điểm của $PC$ và $BN$. Chứng minh rằng $ME$ tiếp xúc với đường tròn ngoại tiếp tam giác $OIQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/535">
</figure>

**Lời giải.** Gọi $D = MO \cap PC$. Vì $PN$ là đường kính của $(O)$ nên $\widehat{PBN} = \widehat{PAN} = 90^\circ$.
Ta có $\widehat{BMD} = 90^\circ - \widehat{BOM} = 90^\circ - \widehat{BPC} = \widehat{BQD}$, nên $BMQD$ nội tiếp. Suy ra $\widehat{MQB} = \widehat{MDB} = \widehat{MBN}$, do đó $MQ = MB = MC$.
Theo tính chất góc tạo bởi tiếp tuyến và dây cung, $\widehat{MQC} = \widehat{MCQ} = \widehat{PBC} = \widehat{PNC}$. Gọi $H = PN \cap MQ$, suy ra $QCNH$ nội tiếp nên $NH \perp MQ$.
Từ $\triangle BMN \sim \triangle AMB$ có $MI \cdot MO = MB^2 = MN \cdot MA$, suy ra $ANIO$ nội tiếp $\Rightarrow \widehat{AIO} = \widehat{ANO}$ $(1)$.
Lại có $\widehat{MIE} = \widehat{MAE} = 90^\circ$ nên $MEAI$ nội tiếp $\Rightarrow \widehat{AEM} = \widehat{AIO}$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $\widehat{ANO} = \widehat{AEM}$. Gọi $H' = PN \cap ME$ thì $AEH'N$ nội tiếp $\Rightarrow NH' \perp ME$, nên $H' \equiv H$, tức $M, Q, E$ thẳng hàng.
Mặt khác $MQ^2 = MI \cdot MO$ nên $MQ$ (tức $ME$) là tiếp tuyến của đường tròn $(OIQ)$.
*NGUYỄN THANH HỒNG* *(Ghi nhận lời giải hay từ Hà Giang, Hà Tĩnh).*

## Bài T5/535

*Cho các số $x_1, x_2, \dots, x_n$ dương. Chứng minh rằng*
$$\frac{x_2}{x_1(x_1 + x_2)} + \frac{x_3}{x_2(x_2 + x_3)} + \dots + \frac{x_1}{x_n(x_n + x_1)} \ge \frac{1}{x_1 + x_2} + \frac{1}{x_2 + x_3} + \dots + \frac{1}{x_n + x_1}.$$

**Lời giải.** Áp dụng $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ cho các cặp $(x_1, x_2), \dots, (x_n, x_1)$ rồi cộng vế theo vế:
$$2\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) \ge \frac{4}{x_1 + x_2} + \frac{4}{x_2 + x_3} + \dots + \frac{4}{x_n + x_1}.$$
Chia hai vế cho $2$ rồi trừ cả hai vế cho $\sum_{\text{cyc}} \dfrac{1}{x_1 + x_2}$, chú ý $\dfrac{1}{x_1} - \dfrac{1}{x_1 + x_2} = \dfrac{x_2}{x_1(x_1 + x_2)}$, ta thu được ngay bất đẳng thức cần chứng minh.
*VŨ ĐÌNH HÒA* *(Ghi nhận các bạn tại Quảng Trị, Hà Tĩnh, Nghệ An, Hà Giang giải đúng).*

## Bài T6/535

*Biết rằng phương trình $(x - 15)(x - 10)(x - 1964) = 2021$ có ba nghiệm là $x_1, x_2, x_3$. Tính giá trị của biểu thức $S = \sum_{i=1}^3 \left[(x_i - 15)^3 + (x_i - 10)^3 + (x_i - 1964)^3\right]$.*

**Lời giải.** Xét phương trình tổng quát $(x - a)(x - b)(x - c) = m$, tức $x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc - m = 0$. Theo định lý Viète:
$$x_1 + x_2 + x_3 = a + b + c, \quad x_1x_2 + x_2x_3 + x_3x_1 = ab + bc + ca, \quad x_1x_2x_3 = abc + m.$$
Suy ra $x_1^2 + x_2^2 + x_3^2 = a^2 + b^2 + c^2$ và từ đẳng thức $u^3 + v^3 + w^3 - 3uvw = (u + v + w)(u^2 + v^2 + w^2 - uv - vw - wu)$ ta có:
$$x_1^3 + x_2^3 + x_3^3 = a^3 + b^3 + c^3 + 3m.$$
Khai triển $S$:
$$S = 3(x_1^3 + x_2^3 + x_3^3) - 3(a + b + c)(x_1^2 + x_2^2 + x_3^2) + 3(a^2 + b^2 + c^2)(x_1 + x_2 + x_3) - 3(a^3 + b^3 + c^3) = 9m.$$
Với $m = 2021$ ta được $S = 9 \cdot 2021 = 18189$.
*NGUYỄN ANH DŨNG* *(Ghi nhận nhiều bạn tại Thừa Thiên Huế, Bắc Ninh, Hà Tĩnh, Hưng Yên, Phú Thọ, Bình Định, TP. Hồ Chí Minh).*

## Bài T7/535

*Cho hàm số $f: \mathbb{N}^* \to \mathbb{R}$ thỏa mãn: Với mọi số nguyên dương $n > 1$, tồn tại một ước nguyên tố $p$ của $n$ sao cho $f(n) = f\left(\dfrac{n}{p}\right) - f(p)$. Biết rằng $f(2022) = 1$, hãy tính $f(2024)$.*

**Lời giải.** Với mọi số nguyên tố $p$, ta có $f(p) = f(1) - f(p) \Rightarrow f(p) = \dfrac{f(1)}{2}$.
Bằng quy nạp theo số ước nguyên tố (kể cả bội) $k$ của $n$: nếu $n$ là tích của $k$ số nguyên tố thì $f(n) = (2 - k)\dfrac{f(1)}{2}$.
Đặc biệt $1 = f(2022) = f(2 \cdot 3 \cdot 337) = (2 - 3)\dfrac{f(1)}{2} \Rightarrow f(1) = -2$.
Do đó $f(2024) = f(2 \cdot 2 \cdot 2 \cdot 11 \cdot 23) = (2 - 5)\dfrac{-2}{2} = 3$.
*NHƯ HOÀNG* *(Ghi nhận 5 bạn tại Hưng Yên, Hà Tĩnh, Thừa Thiên Huế, Sóc Trăng giải đúng).*

## Bài T8/535

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Một đường tròn $(J)$ đi qua $A$ cắt các cạnh $AB, AC$ lần lượt tại $D$ và $E$; cắt lại $(O)$ tại $P$. Gọi $I, K$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $BDP, CEP$. Chứng minh rằng $ID, KE, AO$ đồng quy tại một điểm nằm trên $(J)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/535">
</figure>

**Lời giải.** *(Dựa theo bạn Nguyễn Quang Huy, THPT chuyên Quốc học Huế).* Xét trường hợp $\widehat{ABC}, \widehat{ACB}$ nhọn (trường hợp góc tù tương tự). Gọi $H$ là giao điểm thứ hai của $OA$ với $(J)$, $F = ED \cap BC$ (giả sử $B$ nằm giữa $F$ và $C$).
Vì $P = (O) \cap (J)$ là điểm Miquel của tứ giác toàn phần $CEDB.AF$, nên $(B, D, P, F)$ và $(C, E, P, F)$ cùng thuộc các đường tròn tâm $I, K$ tương ứng. Ta có:
$$\widehat{HEC} = \widehat{OAC} + \widehat{AHE} = 90^\circ - \widehat{ABC} + \widehat{ADE} = 90^\circ - (\widehat{ABC} - \widehat{BDF}) = 90^\circ - \widehat{EFC} = \widehat{KEC},$$
nên $E, H, K$ thẳng hàng. Mặt khác:
$$\widehat{ADH} = 180^\circ - \widehat{OAB} - \widehat{AHD} = 90^\circ - (\widehat{AED} - \widehat{ACB}) = 90^\circ - \widehat{DFB} = \widehat{IDB},$$
nên $I, D, H$ thẳng hàng. Vậy $ID, KE, AO$ đồng quy tại điểm $H \in (J)$.
*HỒ QUANG VINH* *(Ghi nhận nhiều bạn trên cả nước giải đúng).*

## Bài T9/535

*Cho $p$ là một số nguyên tố bất kì, $q$ là một số nguyên thỏa mãn $0 \le q \le p - 1$. Chứng minh rằng $q!(p - q - 1)! + (-1)^q \equiv 0 \pmod{p}$.*

**Lời giải.**
**Cách 1.** Đẳng thức cần chứng minh tương đương $q!(p - q - 1)! \equiv -(-1)^q \pmod{p}$. Nhân hai vế với $(p - q)(p - q + 1)\cdots(p - 1)$:
- Vế trái là $q!(p - 1)! \equiv -q! \pmod{p}$ (theo định lý Wilson $(p - 1)! \equiv -1 \pmod{p}$).
- Vế phải là $-(-1)^q(p - q)\cdots(p - 1) \equiv -(-1)^q(-q)(-q + 1)\cdots(-1) = -(-1)^q(-1)^q q! = -q! \pmod{p}$.
Hai vế đồng dư theo modulo $p$, đpcm.

**Cách 2.** Dùng bổ đề nghịch đảo modulo $p$ trên $X = \{1, 2, \dots, p - 1\}$ để chứng minh trực tiếp $(p - 1)! + 1 \equiv 0 \pmod{p}$, rồi suy ra kết quả với mọi $1 \le q \le p - 1$:
$$(p - 1)! + 1 = (p - 1)\cdots(p - q)(p - q - 1)! + 1 \equiv (-1)^q q!(p - q - 1)! + 1 \equiv 0 \pmod{p}.$$
Nhân hai vế với $(-1)^q$ được $q!(p - q - 1)! + (-1)^q \equiv 0 \pmod{p}$.
*TRẦN HỮU NAM* *(Tuyên dương nhiều bạn tại Tuyên Quang, Hưng Yên, Phú Thọ, Hà Tĩnh, Thừa Thiên Huế, Bình Định, TP. HCM, Sóc Trăng).*

## Bài T10/535

*Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$, biết $f$ đơn điệu tăng trên $\mathbb{R}$ và thỏa mãn $f(f(x)) = f(x) + 1$ $(1),\ \forall x \in \mathbb{R}$.*

**Lời giải.** *(Theo bạn Phạm Ngọc Long, THPT chuyên Quốc học Huế).*
Nếu $\lim_{x \to +\infty} f(x) = q \in \mathbb{R}$ thì $f(x) \le q,\ \forall x$ và $\lim_{x \to +\infty} f(f(x)) = \lim_{x \to +\infty} f(x) + 1 > q$, mâu thuẫn. Vậy $\lim_{x \to +\infty} f(x) = +\infty$.
- **Trường hợp 1:** $\lim_{x \to -\infty} f(x) = -\infty$. Khi đó miền giá trị $D_f = \mathbb{R}$, từ $(1)$ suy ra $f(t) = t + 1,\ \forall t \in \mathbb{R}$ (thỏa mãn).
- **Trường hợp 2:** $\lim_{x \to -\infty} f(x) = a \in \mathbb{R}$. Khi đó $D_f = (a; +\infty)$, từ $(1)$ suy ra $f(x) = x + 1,\ \forall x \ge a$. Trên $(-\infty; a]$, $f(x) = g(x)$ với $g$ là hàm liên tục, đơn điệu tăng bất kỳ thỏa $\lim_{x \to -\infty} g(x) = a$ và $g(a) = a + 1$ (chẳng hạn với $a = 0$, $g(x) = \dfrac{1}{1 - x}$ khi $x \le 0$).
*NGUYỄN VĂN MẬU*

## Bài T11/535

*Tìm số thực dương $a > 1$ nhỏ nhất thỏa mãn điều kiện: Với mọi điểm $P$ nằm trong hình vuông $ABCD$ (có thể trên cạnh hình vuông) thì luôn tồn tại hai trong bốn tam giác $PAB, PCD, PDA, PBC$ (tam giác có thể suy biến) có tỉ số diện tích thuộc đoạn $\left[\dfrac{1}{a}; a\right]$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-07-t11.svg' | relative_url }}" alt="Các miền tốt trong hình vuông ABCD của Bài T11/535">
</figure>

**Lời giải.** *(Của tác giả Lê Xuân Đại).* Không mất tính tổng quát, coi cạnh hình vuông $ABCD$ bằng $1$. Một miền trong hình vuông gọi là *miền tốt* nếu mọi điểm $P$ trong đó đều thỏa mãn đề bài.
1. Lấy $E, F \in AB$ và $G, H \in CD$ sao cho $AE = BF = CG = DH = \dfrac{1}{a + 1}$. Với $t = d(P; AD)$, ta có $\dfrac{1}{a} \le \dfrac{S_{PAD}}{S_{PBC}} = \dfrac{t}{1 - t} \le a \Leftrightarrow \dfrac{1}{a + 1} \le t \le \dfrac{a}{a + 1}$, tức $P$ nằm trong hình chữ nhật $EFGH$. Tương tự hình chữ nhật nằm ngang $MNIJ$ (với $AM = JD = IC = BN = \dfrac{1}{a + 1}$) cũng là miền tốt.
2. Lấy $Q \in BC, R \in AD$ sao cho $BQ = DR = \dfrac{1}{a}$. Với $P \in \triangle ACQ$, gọi $T = AP \cap BD$, $S = AP \cap BC$, ta có $\dfrac{S_{PAB}}{S_{PAD}} = \dfrac{TB}{TD} = \dfrac{BS}{AD} = BS \ge BQ = \dfrac{1}{a}$ và $\dfrac{TB}{TD} \le 1 < a$. Tương tự cho $\triangle ACR$, suy ra hình bình hành $AQCR$ là miền tốt. Có tổng cộng $4$ hình bình hành đối xứng như vậy.
Số $a$ thỏa mãn khi và chỉ khi hợp của $6$ miền tốt phủ kín hình vuông $ABCD$, điều này xảy ra khi và chỉ khi:
$$CQ \ge CI \Leftrightarrow 1 - \frac{1}{a} \ge \frac{1}{a + 1} \Leftrightarrow a^2 - a - 1 \ge 0 \Leftrightarrow a \ge \frac{\sqrt{5} + 1}{2}.$$
Vậy $a_{\min} = \dfrac{\sqrt{5} + 1}{2}$.
*TẠ DUY PHƯỢNG* *(Ghi nhận 3 bạn tại Hà Tĩnh, Hưng Yên, Thừa Thiên Huế giải đúng).*

## Bài T12/535

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với trực tâm $H$. Đường tròn đường kính $AH$ cắt $(O)$ tại $K$ khác $A$. $OH$ cắt tiếp tuyến tại $A$ của $(O)$ tại $P$. Trên $(O)$ lấy điểm $S$ sao cho $AS \parallel OH$. Đường thẳng qua $S$ vuông góc với $BC$ cắt $(O)$ tại $T$. Chứng minh rằng $KT$ đi qua trực tâm tam giác $APH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/535">
</figure>

**Lời giải.** *(Của bạn Trần Minh Hoàng, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).*
Gọi $D$ là giao điểm thứ hai của $AO$ với $(O)$; $E$ là trực tâm $\triangle APH$; $F = AE \cap PH$. Dễ thấy $K, H, D$ thẳng hàng và $F$ thuộc đường tròn đường kính $AH$.
Vì $OK = OA$, $\widehat{OAP} = 90^\circ$ và $AF \perp PH$ nên $OK^2 = OA^2 = \overline{OP}\cdot\overline{OF}$, do đó $OK$ tiếp xúc với $(KPF)$.
Dùng góc định hướng modulo $\pi$:
$$(PK, HK) \equiv (PK, PH) + (PH, HK) \equiv (KO, KF) + (HF, KD) \equiv (KO, KD) + (HF, KF)$$
$$\equiv (DK, DO) + (HA, KA) \equiv (AK, AP) + (HA, KA) \equiv (AH, AP) \equiv (AH, PE) + (PE, PA)$$
$$\equiv \frac{\pi}{2} + (PE, PA) \equiv (PA, HE) + (PE, PA) \equiv (PE, HE) \pmod{\pi}.$$
Suy ra $P, K, H, E$ đồng viên. Mặt khác $SD \perp SA \parallel OH \equiv PH \Rightarrow SD \perp PH$, và $ST \perp BC, AH \perp BC, AH \perp PE \Rightarrow ST \perp PE$. Do đó:
$$(KD, KT) \equiv (SD, ST) \equiv (PH, PE) \equiv (KH, KE) \equiv (KD, KE) \pmod{\pi},$$
suy ra $K, E, T$ thẳng hàng.
*NGUYỄN MINH HÀ*

## Bài L1/535

*Hai nguồn kết hợp $S_1, S_2$ cách nhau $50\text{ mm}$ đều dao động theo phương trình $u = a\sin(200\pi t)\text{ (mm)}$ trên mặt nước. Biết vận tốc truyền sóng $v = 0{,}8\text{ m/s}$ và biên độ không đổi. Hỏi điểm gần nhất dao động cùng pha với nguồn trên đường trung trực của $S_1S_2$ cách nguồn $S_1$ bao nhiêu?*

**Lời giải.** Bước sóng $\lambda = v \cdot \dfrac{2\pi}{\omega} = 0{,}8 \cdot \dfrac{2\pi}{200\pi} = 0{,}008\text{ m} = 8\text{ mm}$.
Trên đường trung trực $S_1S_2$ ta có $d_1 = d_2 = d$, nên độ lệch pha của $M$ so với nguồn là $\Delta\varphi_M = \dfrac{2\pi d}{\lambda}$. Để $M$ cùng pha với nguồn thì $\Delta\varphi_M = 2k\pi \Rightarrow d = k\lambda = 8k\text{ (mm)}$ ($k \in \mathbb{Z}$).
Do $d \ge \dfrac{S_1S_2}{2} = 25\text{ mm} \Rightarrow 8k \ge 25 \Rightarrow k \ge 3{,}125 \Rightarrow k_{\min} = 4 \Rightarrow d_{\min} = 4 \cdot 8 = 32\text{ mm}$.
*ĐINH THỊ THÁI QUỲNH*

## Bài L2/535

*Một đoạn mạch điện $AB$ gồm hai đoạn $AM$ và $MB$ mắc nối tiếp. Trên đoạn $AM$ có điện trở $R = 200\ \Omega$ và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu đoạn mạch điện áp xoay chiều có giá trị hiệu dụng $U$ và tần số thay đổi được. Điều chỉnh tần số để điện áp hiệu dụng trên $MB$ đạt cực đại thì thấy điện áp trên $AM$ lệch pha $\dfrac{\pi}{4}$ so với cường độ dòng điện. Tính tổng trở của đoạn mạch lúc đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch RLC và giản đồ vectơ Bài L2/535">
</figure>

**Lời giải.** Để $U_C$ cực đại thì $\omega_C = \dfrac{1}{L}\sqrt{\dfrac{L}{C} - \dfrac{R^2}{2}} \Rightarrow Z_L = \sqrt{Z_L Z_C - \dfrac{R^2}{2}} \Rightarrow \dfrac{Z_L}{R} \cdot \dfrac{Z_C - Z_L}{R} = \tan\alpha_1 \tan\alpha_2 = \dfrac{1}{2}$ $(1)$.
Vì $\varphi_{u_{AM}/i} = \alpha_1 = \dfrac{\pi}{4} \Rightarrow \dfrac{Z_L}{R} = \tan\alpha_1 = 1$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $Z_C - Z_L = \dfrac{R}{2}$. Tổng trở của đoạn mạch là:
$$Z = \sqrt{R^2 + (Z_L - Z_C)^2} = \sqrt{\frac{5R^2}{4}} = 100\sqrt{5} \approx 223{,}6\ \Omega.$$
*NGUYỄN XUÂN QUANG*
