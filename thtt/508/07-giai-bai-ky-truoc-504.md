---
layout: thtt_article
title: "Giải bài kỳ trước (T1/504 – T12/504, L1/504 – L2/504)"
issue: 508
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
pages: "23-31"
permalink: /thtt/508/giai-bai-ky-truoc-504/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước" />
</figure>

## Bài T1/504

**Đề bài.** Tìm số tự nhiên $n$ biết rằng $n^5 + n + 1$ chỉ có một ước số nguyên tố duy nhất.

**Lời giải.** Phân tích thành nhân tử:
$$n^5 + n + 1 = n^3(n^2+n+1) - n^2(n^2+n+1) + (n^2+n+1) = (n^2+n+1)(n^3 - n^2 + 1).$$
Vì $n^5 + n + 1$ chỉ có một ước nguyên tố duy nhất $p$, nên $n^5 + n + 1 = p^s$ ($s \in \mathbb{N}^*$). Xét ba trường hợp:
1. $n^2 + n + 1 = 1 \implies n = 0 \implies p^s = 1$ (loại).
2. $n^3 - n^2 + 1 = 1 \implies n^2(n - 1) = 0$. Với $n > 0$ ta được $n = 1$, khi đó $n^5 + n + 1 = 3$ là số nguyên tố (thỏa mãn).
3. $n^2 + n + 1 = p^r$ và $n^3 - n^2 + 1 = p^v$ với $r, v \ge 1$.
   - Với $n = 2$: $n^2 + n + 1 = 7$ và $n^3 - n^2 + 1 = 5$ (không cùng ước nguyên tố, loại).
   - Với $n \ge 3$: do $n(n - 2) > 1$ nên $n^3 - n^2 + 1 > n^2 + n + 1$, suy ra $v > r$. Ta biến đổi:
     $$p^v = n^3 - n^2 + 1 = (n - 2)(n^2 + n + 1) + n + 3 = (n - 2)p^r + n + 3.$$
     Do $p^r \mid p^v$ nên $p^r \mid (n + 3)$, kéo theo $n + 3 \ge p^r = n^2 + n + 1 \iff n^2 \le 2$, mâu thuẫn vì $n \ge 3$.

Vậy nghiệm duy nhất là $n = 1$.

*Nhận xét.* Các bạn Lê Tuấn Nghĩa (Hưng Yên), Lê Văn Quang Hiếu, Nguyễn Cảnh Nam Khánh (Nghệ An), Nguyễn Anh Thư (Sóc Trăng) có lời giải đúng. — *Nguyễn Việt Hải*

## Bài T2/504

**Đề bài.** Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N, I$ lần lượt là trung điểm các đoạn thẳng $AB, AC, NC$; $K$ là hình chiếu của $N$ trên $BC$. Chứng minh ba đường thẳng $AK, BI, CM$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-17-t2-504.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/504" />
  <figcaption>Minh họa lời giải Bài T2/504.</figcaption>
</figure>

**Lời giải.** Gọi $E, H$ lần lượt là hình chiếu của $A$ và $N$ trên $CM$. Qua $C$ kẻ đường thẳng vuông góc với $AC$ cắt tia $NH$ tại $D$. Gọi $F$ là trung điểm $CD$, $BF$ cắt $ND$ tại $G$.

Trong các tam giác vuông $NHC, NKC$ có trung tuyến $HI, KI$ ứng với cạnh huyền $NC$, nên $\triangle NHI, \triangle HIK, \triangle IKC$ cân tại $I$. Từ tổng các góc trong hai tam giác vuông suy ra $2\widehat{NHK} + 2\widehat{ICK} = 360^\circ$, tức:
$$\widehat{NHK} = 180^\circ - \widehat{ICK} = 135^\circ. \tag{1}$$
Theo tính chất đường trung bình, $EH = HC$; lại có $\triangle AME = \triangle CNH$ nên $AE = HC = EH$, kéo theo $\triangle EAH$ vuông cân tại $E$, suy ra $\widehat{EHA} = 45^\circ \implies \widehat{AHN} = 45^\circ$ (2). Từ $(1)$ và $(2)$ suy ra $\widehat{NHK} + \widehat{AHN} = 180^\circ$, nên $A, H, K$ thẳng hàng (3).

Mặt khác $\triangle AMC = \triangle CND$ (g.c.g) nên $DC = AC$, suy ra $CF = BM = AM$, dẫn tới $\triangle MBC = \triangle FCB$ (c.g.c) và $BF \parallel CM$. Vì $CM \perp ND$ nên $BF \perp ND$. Trong $\triangle DHC$, $F$ là trung điểm $CD$ và $FG \parallel CH$ nên $G$ là trung điểm $HD$, suy ra $\triangle BDH$ cân tại $B$ và $BH = BD = AC = AB$.

Từ $\triangle ABH$ cân tại $B$ có $\widehat{BHA} = \widehat{BAH}$ và $\widehat{EAH} = \widehat{EHA} = 45^\circ$, suy ra $\widehat{BHM} = \widehat{MAE} = \widehat{HCN}$. Do đó:
$$\widehat{BHN} + \widehat{NHI} = \widehat{BHM} + 90^\circ + \widehat{NHI} = 90^\circ + \widehat{HCN} + \widehat{HNC} = 180^\circ,$$
tức $B, H, I$ thẳng hàng (4). Từ $(3)$ và $(4)$, ba đường thẳng $AK, BI, CM$ đồng quy tại $H$.

*Nhận xét.* Một số bạn giải bằng định lý Ceva cho kết quả tốt (Hoàng Xuân Tú, Nguyễn Công An, Phan Minh Khôi). — *Nguyễn Hiệp*

## Bài T3/504

**Đề bài.** Cho các số thực dương $a, b, c, d$ thỏa mãn $a + b = c + d = 2019$ và $ab \ge cd$. Tìm giá trị nhỏ nhất của:
$$P = \frac{a + 3\sqrt[3]{b} + 2}{\sqrt[3]{c} + \sqrt[3]{d}}.$$

**Lời giải.** Đặt $x = \sqrt[3]{a}, y = \sqrt[3]{b}, z = \sqrt[3]{c}, t = \sqrt[3]{d} > 0$. Ta có $x^3 + y^3 = z^3 + t^3$ và $xy \ge zt$. Từ hằng đẳng thức $x^3 + y^3 = (x+y)[(x+y)^2 - 3xy]$, dễ dàng chứng minh bằng phản chứng rằng $x + y \ge z + t$. Khi đó:
$$P = \frac{x^3 + 3y + 2}{z + t} = \frac{(x^3 - 3x + 2) + 3(x + y)}{z + t} = \frac{(x - 1)^2(x + 2) + 3(x + y)}{z + t} \ge \frac{3(x + y)}{z + t} \ge 3.$$
Dấu bằng xảy ra khi $x = 1, x + y = z + t, xy = zt$, tức $a = 1, b = 2018$ và $(c, d) \in \{(1, 2018), (2018, 1)\}$. Vậy $\min P = 3$.

*Nhận xét.* Nhiều bạn giải đúng (Lê Ngọc Tùng, Trương Công Cảnh, Nguyễn Hữu Hoàng Long…). — *Nguyễn Minh Đức*

## Bài T4/504

**Đề bài.** Cho $\triangle ABC$ có $\widehat{A} > 90^\circ$. Lấy $I$ nằm giữa $B$ và $C$ sao cho $BA$ cắt $(ACI)$ tại $D \neq A$ và $CA$ cắt $(ABI)$ tại $E \neq A$. Gọi $N = BE \cap CD$, $M$ là trung điểm $BC$, $F = MA \cap (BNC)$. Chứng minh $A, D, E, F, N$ cùng thuộc một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-18-t4-504.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/504" />
  <figcaption>Minh họa lời giải Bài T4/504.</figcaption>
</figure>

**Cách 1 (Lê Ngọc Tùng, Hà Nội).** Do các tứ giác $BEAI$ và $CDAI$ nội tiếp, ta có $\widehat{NEA} = \widehat{AIB} = \widehat{ADC}$, nên tứ giác $ADNE$ nội tiếp. Gọi $F'$ là giao điểm thứ hai của $(ADNE)$ và $(BNC)$, $M' = F'A \cap BC$. Vì $ADNF'$ và $BCNF'$ nội tiếp nên $\widehat{CBF'} = 180^\circ - \widehat{F'NC} = \widehat{F'AD} = \widehat{BAM'}$. Suy ra $\triangle M'BF' \sim \triangle M'AB$ (g.g), kéo theo $M'B^2 = M'A \cdot M'F'$. Tương tự $M'C^2 = M'A \cdot M'F'$, nên $M'B = M'C$, tức $M' \equiv M$ và $F' \equiv F$. Do đó năm điểm $A, D, E, F, N$ đồng viên.

**Cách 2 (Trương Công Cảnh, Nghệ An).** Lấy $K$ đối xứng với $A$ qua $M$, suy ra $ABKC$ là hình bình hành. Ta có $\widehat{BKC} = \widehat{BAC} = \widehat{DAE} = 180^\circ - \widehat{DNE}$, nên $K \in (BNC)$. Từ đó $\widehat{MBA} = \widehat{BCK} = \widehat{BFK}$, suy ra $\triangle MBA \sim \triangle MFB$, dẫn đến $\widehat{FAD} = \widehat{MAB} = \widehat{MBF} = 180^\circ - \widehat{FNC} = 180^\circ - \widehat{FND}$. Vậy $ADNF$ nội tiếp, suy ra đpcm.

*— Nguyễn Thanh Hồng*

## Bài T5/504

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x^4 + 3x = y^4 + y, \\ x^2 - y^2 = 2. \end{cases}$$

**Lời giải.** Đặt $a = x + y$, $b = x - y$, khi đó $x = \frac{a+b}{2}$, $y = \frac{a-b}{2}$. Từ phương trình thứ hai: $ab = 2 \implies b = \frac{2}{a}$. Ta có:
$$x^2 + y^2 = \frac{a^2 + b^2}{2}, \qquad x^4 - y^4 = ab\left(\frac{a^2 + b^2}{2}\right) = a^2 + b^2.$$
Thay vào phương trình thứ nhất:
$$a^2 + b^2 + 3\cdot\frac{a+b}{2} - \frac{a-b}{2} = 0 \iff a^2 + b^2 + a + 2b = 0$$
$$\iff a^2 + \frac{4}{a^2} + a + \frac{4}{a} = 0 \iff a^4 + a^3 + 4a + 4 = 0 \iff (a + 1)(a^3 + 4) = 0.$$
- Với $a = -1 \implies b = -2 \implies (x; y) = \left(-\frac{3}{2}; \frac{1}{2}\right)$.
- Với $a = -\sqrt[3]{4} \implies b = -\sqrt[3]{2} \implies (x; y) = \left(-\frac{\sqrt[3]{4}+\sqrt[3]{2}}{2}; \frac{-\sqrt[3]{4}+\sqrt[3]{2}}{2}\right)$.

*— Nguyễn Anh Dũng*

## Bài T6/504

**Đề bài.** Tìm tổng các bình phương tất cả các nghiệm thực của phương trình:
$$x^5 + 2018x^2 + 2019 = x^4 + 2019x^3 + 2020x. \tag{1}$$

**Lời giải.** Đặt $a = 2019$. Phương trình $(1)$ viết lại thành:
$$x^5 + (a - 1)x^2 + a = x^4 + ax^3 + (a + 1)x \iff (x^2 + 1)\big[x^3 - x^2 - (a + 1)x + a\big] = 0.$$
Vì $x^2 + 1 > 0$, phương trình tương đương với $f(x) = x^3 - x^2 - (a + 1)x + a = 0$ (2).

Hàm $f(x)$ liên tục trên $\mathbb{R}$, có $f(-50) = -24481 < 0$, $f(0) = a > 0$, $f(1) = -1 < 0$, $f(50) = 23519 > 0$. Do đó phương trình bậc ba $(2)$ có đủ ba nghiệm thực phân biệt $x_1, x_2, x_3$. Theo định lý Viète:
$$x_1 + x_2 + x_3 = 1, \qquad x_1x_2 + x_2x_3 + x_3x_1 = -(a + 1).$$
Suy ra $x_1^2 + x_2^2 + x_3^2 = (x_1 + x_2 + x_3)^2 - 2(x_1x_2 + x_2x_3 + x_3x_1) = 1 + 2(2020) = 4041$.

*Nhận xét.* Đa số bạn giải ra đáp số đúng, nhưng cần lưu ý chứng minh rõ phương trình $(2)$ có đủ 3 nghiệm thực trước khi áp dụng định lý Viète. — *Phạm Thị Bạch Ngọc*

## Bài T7/504

**Đề bài.** Cho ba số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh với mọi $k \in \mathbb{N}^*$:
$$\frac{1}{x^{k+1}(y+z)} + \frac{1}{y^{k+1}(z+x)} + \frac{1}{z^{k+1}(x+y)} \ge \frac{3}{2}.$$

**Lời giải.** Đặt $a = \frac{1}{x}, b = \frac{1}{y}, c = \frac{1}{z}$ thì $abc = 1$, bất đẳng thức trở thành:
$$\frac{a^k}{b+c} + \frac{b^k}{c+a} + \frac{c^k}{a+b} \ge \frac{3}{2}.$$
- Với $k = 1$: đây chính là bất đẳng thức Nesbitt, hiển nhiên đúng.
- Với $k \ge 2$: áp dụng bất đẳng thức AM–GM cho $k$ số dương:
  $$\frac{a^k}{b+c} + \frac{b+c}{4} + \underbrace{\frac{1}{2} + \dots + \frac{1}{2}}_{k-2\text{ số}} \ge k\sqrt[k]{\frac{a^k}{b+c}\cdot\frac{b+c}{4}\cdot\frac{1}{2^{k-2}}} = \frac{ka}{2}.$$
  Suy ra $\frac{a^k}{b+c} \ge \frac{ka}{2} - \frac{b+c}{4} - \frac{k-2}{2}$. Viết tương tự cho $b, c$ rồi cộng vế theo vế:
  $$\sum_{\text{cyc}}\frac{a^k}{b+c} \ge \frac{k-1}{2}(a + b + c) - \frac{3(k-2)}{2} \ge \frac{3(k-1)}{2}\sqrt[3]{abc} - \frac{3(k-2)}{2} = \frac{3}{2}.$$
Đẳng thức xảy ra khi $x = y = z = 1$.

*— Vũ Đình Hòa*

## Bài T8/504

**Đề bài.** Cho hai tam giác đều cùng hướng $ABC$ và $AB'C'$. Gọi $K$ là giao điểm thứ hai của $(ABC)$ và $(AB'C')$, $M = BC' \cap CB'$. Chứng minh $MA = MK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-19-t8-504.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/504" />
  <figcaption>Minh họa lời giải Bài T8/504.</figcaption>
</figure>

**Lời giải.** Gọi $N, P$ lần lượt là giao điểm của đường trung trực đoạn $AK$ với $KB$ và $KC$. Khi đó $\triangle ANK$ và $\triangle APK$ là các tam giác đều. Xét phép quay tâm $A$, góc quay $60^\circ$ ($R_A^{60^\circ}$):
$$R_A^{60^\circ}: B \mapsto C,\quad B' \mapsto C',\quad N \mapsto K,\quad K \mapsto P.$$
Theo tính chất bảo toàn tỉ số kép của phép quay, ta có:
$$C(BMNP) = C(BB'NK) = B(CC'KP) = B(CMNP).$$
Suy ra ba điểm $M, N, P$ thẳng hàng. Vì $NP$ là đường trung trực của $AK$, ta kết luận $MA = MK$.

*Nhận xét.* Tòa soạn nhận được một lời giải đúng bằng phương pháp tọa độ của bạn Phan Trung Đức (Cần Thơ). — *Hồ Quang Vinh*

## Bài T9/504

**Đề bài.** Xác định hệ số của $x$ trong khai triển đa thức của biểu thức $(1+x)(1+2x)^2\cdots(1+nx)^n$.

**Lời giải.** Với mỗi $k \ge 1$, theo nhị thức Newton ta có $(1 + kx)^k = 1 + k^2 x + x^2 P_k(x)$ với $P_k(x)$ là đa thức. Khi nhân $n$ thừa số này lại:
$$\prod_{k=1}^n \big(1 + k^2 x + x^2 P_k(x)\big) = 1 + \left(\sum_{k=1}^n k^2\right)x + x^2 Q(x).$$
Vậy hệ số của $x$ bằng $1^2 + 2^2 + \dots + n^2 = \frac{n(n+1)(2n+1)}{6}$.

*Nhận xét.* Có thể tính nhanh kết quả này bằng đạo hàm $f'(0)$ với $f(x) = \prod_{k=1}^n (1+kx)^k$. — *Nguyễn Văn Mậu*

## Bài T10/504

**Đề bài.** Cho dãy số $\{x_n\}$ xác định bởi $x_1 = 1$ và $x_{n+1} = x_n + \frac{1}{2x_n}$ ($\forall n \ge 1$). Chứng minh $[9x_{81}] = 81$.

**Lời giải (Trương Gia Bảo, Vĩnh Long).** Đặt $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$.

*Bước 1:* Chứng minh $n \le \sqrt{n}x_n < n + \frac{H_n}{6}$ (1).
Trước hết bằng quy nạp chứng minh $x_n^2 \ge n$ (2): đúng với $n = 1$; nếu $x_n^2 \ge n$ thì $x_{n+1}^2 = x_n^2 + 1 + \frac{1}{4x_n^2} > n + 1$.
Áp dụng $(2)$ ta thu được:
$$x_n^2 = x_1^2 + (n - 1) + \sum_{k=1}^{n-1}\frac{1}{4x_k^2} \le n + \frac{1}{4}\sum_{k=1}^{n-1}\frac{1}{k} < n + \frac{1}{4}H_n < \left(\sqrt{n} + \frac{H_n}{6\sqrt{n}}\right)^2,$$
suy ra $\sqrt{n}x_n < n + \frac{H_n}{6}$.

*Bước 2:* Xét $f(x) = \ln(x+1) - \ln x - \frac{1}{x+1}$ trên $(0; +\infty)$, ta có $f'(x) < 0$ và $\lim_{x\to+\infty} f(x) = 0$, nên $\frac{1}{x+1} < \ln(x+1) - \ln x$. Suy ra:
$$H_{81} = 1 + \frac{1}{2} + \dots + \frac{1}{81} < 1 + \ln 81 < 6.$$
Thay $n = 81$ vào $(1)$ ta được $81 \le 9x_{81} < 81 + \frac{H_{81}}{6} < 82$, nên $[9x_{81}] = 81$.

*— Đặng Hùng Thắng*

## Bài T11/504

**Đề bài.** Cho số nguyên dương $k \ge 2$ và $n \ge \frac{k(k+1)}{2}$. Tìm số nguyên dương $m$ lớn nhất sao cho trong $n$ số nguyên dương phân biệt bất kỳ không vượt quá $m$ luôn tồn tại $k + 1$ số phân biệt mà một số bằng tổng của $k$ số còn lại.

**Lời giải.** Dễ thấy $m \ge n \ge k$. Xét tập $n$ số nguyên dương lớn nhất không vượt quá $m$: $\{m-n+1, m-n+2, \dots, m\}$. Tổng nhỏ nhất của $k$ số phân biệt trong tập này là $k(m-n) + \frac{k(k+1)}{2}$. Để điều kiện đề bài đúng với tập này, ta cần:
$$m \ge k(m - n) + \frac{k(k+1)}{2} \iff m \le \left\lfloor \frac{kn}{k-1} - \frac{k(k+1)}{2(k-1)} \right\rfloor.$$

Ngược lại, ta chứng minh $m = \left\lfloor \frac{kn}{k-1} - \frac{k(k+1)}{2(k-1)} \right\rfloor$ thỏa mãn. Giả sử $1 \le a_1 < a_2 < \dots < a_n \le m$. Đặt $s = \left\lfloor \frac{m-n-1}{k-1} \right\rfloor + 1 + k$, suy ra $s \ge \frac{m-n}{k-1} + k$. Gọi $t$ là số nguyên nhỏ nhất thỏa $t(s - k) \ge m - n$ thì $t \le k - 1$ và $(t-1)(s-k) < m - n$. Đặt $p = (m - n) - t(s - k) + s - t + 1$, khi đó $k - t + 1 < p \le s - t + 1$.

Xét dãy gồm $m$ số nguyên dương sau:
- $n - 1$ hiệu: $a_n - a_1 > a_{n-1} - a_1 > \dots > a_2 - a_1$;
- $(t-1)(s-k) - 1 + (p - k + t + 1)$ tổng tăng dần gồm $k - 1$ phần tử tăng dần từ $a_2 + a_3 + \dots + a_k$ đến $a_2 + \dots + a_{k-t} + a_p + a_{s-t+2} + \dots + a_s$.

Vì $a_i \le m - n + i$ với mọi $i$, nên số lớn nhất trong các tổng trên thỏa mãn:
$$a_2 + \dots + a_{k-t} + a_p + a_{s-t+2} + \dots + a_s \le k(m-n) + \frac{k(k+1)}{2} - 1 \le m - 1,$$
và hiển nhiên $a_n - a_1 \le m - 1$. Theo nguyên lý Dirichlet cho $m$ số nguyên dương không vượt quá $m - 1$, tồn tại hai số bằng nhau, bắt buộc phải là một hiệu và một tổng:
$$a_i - a_1 = a_{i_1} + a_{i_2} + \dots + a_{i_{k-1}} \iff a_i = a_1 + a_{i_1} + \dots + a_{i_{k-1}},$$
với $2 \le i_1 < \dots < i_{k-1} < i$. Vậy $m_{\max} = \left\lfloor \frac{kn}{k-1} - \frac{k(k+1)}{2(k-1)} \right\rfloor$.

*Nhận xét.* Đây là bài toán khó, không có bạn nào giải được. — *Trần Hữu Nam*

## Bài T12/504

**Đề bài.** Cho $\triangle ABC$ không vuông có các đường cao $BB', CC'$ cắt nhau tại $H$. Gọi $M$ là trung điểm $AH$, $K \in B'C'$ ($K \neq B', C'$). Đường thẳng $AK$ cắt $MB', MC'$ lần lượt tại $E, F$. Gọi $N = BE \cap CF$. Chứng minh $K$ là trực tâm $\triangle NBC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-20-t12-504.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/504" />
  <figcaption>Minh họa lời giải Bài T12/504.</figcaption>
</figure>

**Lời giải (Trần Hoàng Minh, THPT chuyên Thái Nguyên).** Gọi $(O)$ là đường tròn ngoại tiếp $\triangle ABC$ và $S$ là giao điểm thứ hai của $AK$ với $(O)$. Do các tứ giác $ABCS$ và $BCB'C'$ nội tiếp, dùng góc định hướng modulo $\pi$:
$$(SC, SK) \equiv (SC, SA) \equiv (BC, BA) \equiv (BC, BC') \equiv (B'C, B'C') \equiv (B'C, B'K) \pmod{\pi}.$$
Suy ra bốn điểm $C, K, B', S$ đồng viên (1). Vì $\widehat{AB'H} = 90^\circ$ và $MA = MH$ nên $\triangle MAB'$ cân tại $M$. Kết hợp $MA \perp BC$ và $B'A \perp BB'$:
$$(ES, EB') \equiv (AS, AC) + (AB', MB') \equiv (BS, BC) + (MA, B'A) \equiv (BS, BC) + (BC, BB') \equiv (BS, BB') \pmod{\pi}.$$
Suy ra bốn điểm $B, B', E, S$ đồng viên (2). Từ $(1)$ và $(2)$:
$$(CK, C'B) \equiv (SK, SB') \equiv (SE, SB') \equiv (BE, BB') \equiv (BN, BB') \pmod{\pi}.$$
Kết hợp $BB' \perp CB'$, ta được $BN \perp CK$. Chứng minh tương tự có $CN \perp BK$. Vậy $K$ là trực tâm $\triangle NBC$.

*— Nguyễn Minh Hà*

## Bài L1/504

**Đề bài.** Một vật dao động điều hòa với phương trình $x = 10\cos(2\pi t + \varphi)\text{ (cm)}$. Trong một chu kỳ, khoảng thời gian ngắn nhất giữa hai lần liên tiếp vật cách vị trí cân bằng một khoảng $m\text{ (cm)}$ bằng khoảng thời gian giữa hai lần liên tiếp vật cách vị trí cân bằng một khoảng $n\text{ (cm)}$; đồng thời khoảng thời gian mà tốc độ không vượt quá $2\pi(m - n)\text{ (cm/s)}$ là $0{,}5\text{ s}$. Tính tỉ số $\frac{n}{m}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-21-l1-504-a.svg' | relative_url }}" alt="Giản đồ Fresnel cho li độ x trong Bài L1/504" />
  <figcaption>Giản đồ Fresnel cho li độ $x$.</figcaption>
</figure>

**Lời giải.** Trên giản đồ Fresnel cho li độ $x$, hai khoảng thời gian bằng nhau ứng với hai cung $MM'$ và $NN'$ bằng nhau, suy ra $HM = HM' = KN = KN' = m$ và $OH = OK = n$. Theo định lý Pythagore:
$$m^2 + n^2 = OM^2 = 100. \tag{1}$$
Phương trình vận tốc là $v = x' = -20\pi\sin(2\pi t + \varphi)\text{ (cm/s)}$ có chu kỳ $T = \frac{2\pi}{2\pi} = 1\text{ s}$. Khoảng thời gian tốc độ không vượt quá $2\pi(m - n)$ bằng $0{,}5\text{ s} = \frac{T}{2}$, tương ứng hai cung $PQ$ và $RS$ mỗi cung bằng $\frac{1}{4}$ đường tròn trên giản đồ Fresnel cho $v$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-22-l1-504-b.svg' | relative_url }}" alt="Giản đồ Fresnel cho vận tốc v trong Bài L1/504" />
  <figcaption>Giản đồ Fresnel cho vận tốc $v$.</figcaption>
</figure>

Do đó $2\pi(n - m) = \frac{20\pi}{\sqrt{2}} = 10\pi\sqrt{2} \implies n = m + 5\sqrt{2}$ (2). Thay $(2)$ vào $(1)$ được $m^2 + 5\sqrt{2}\,m - 25 = 0 \implies m \approx 2{,}588$ và $n \approx 9{,}659$. Vậy $\frac{n}{m} \approx 3{,}73$.

*— Đinh Thị Thái Quỳnh*

## Bài L2/504

**Đề bài.** Cho đoạn mạch $RL$ mắc nối tiếp với $R = 100\,\Omega$, cuộn cảm thuần có độ tự cảm $L = \frac{\sqrt{3}}{\pi}\text{ (H)}$. Đặt điện áp $u = 400\cos^2(50\pi t + \pi)\text{ (V)}$ vào hai đầu đoạn mạch. Xác định cường độ dòng điện hiệu dụng qua đoạn mạch.

**Lời giải.** Hạ bậc điện áp:
$$u = 400\cos^2(50\pi t + \pi) = 200 + 200\cos(100\pi t)\text{ (V)}.$$
Dòng điện gồm hai thành phần độc lập:
- Thành phần một chiều: $I_{\text{1 chiều}} = \frac{U_0}{R} = \frac{200}{100} = 2\text{ A}$.
- Thành phần xoay chiều (tần số góc $\omega = 100\pi$, $Z_L = 100\sqrt{3}\,\Omega$, $Z = \sqrt{R^2 + Z_L^2} = 200\,\Omega$, $U_{\text{xc}} = \frac{200}{\sqrt{2}} = 100\sqrt{2}\text{ V}$):
  $$I_{\text{xc}} = \frac{U_{\text{xc}}}{Z} = \frac{100\sqrt{2}}{200} = \frac{1}{\sqrt{2}}\text{ A}.$$

Theo định nghĩa dòng điện hiệu dụng:
$$P = I^2 R = \left(I_{\text{1 chiều}}^2 + I_{\text{xc}}^2\right)R \implies I = \sqrt{2^2 + \frac{1}{2}} = \frac{3}{\sqrt{2}}\text{ A}.$$

*— Nguyễn Xuân Quang*
