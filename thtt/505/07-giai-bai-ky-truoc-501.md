---
layout: thtt_article
title: "Giải bài kỳ trước (T1/501 – T12/501, L1/501 – L2/501)"
slug: 07-giai-bai-ky-truoc-501
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 505
month: "07"
year: 2019
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/505/07-giai-bai-ky-truoc-501/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/501
*Tìm số tự nhiên $x$ sao cho $\dfrac{x - 1}{2018} + \dfrac{x - 7}{503} = \dfrac{x - 3}{1008} + \dfrac{x - 9}{670}$.*

**Lời giải.** Ta nhận thấy $2019 = 2018 + 1 = 503 \cdot 4 + 7 = 1008 \cdot 2 + 3 = 670 \cdot 3 + 9$ nên biến đổi thành

$$\frac{x - 2019}{2018} + \frac{x - 2019}{503} = \frac{x - 2019}{1008} + \frac{x - 2019}{670} \Leftrightarrow (x - 2019)\left[\frac{1}{2018} + \frac{1}{503} - \left(\frac{1}{1008} + \frac{1}{670}\right)\right] = 0. \quad (*)$$

Đặt $A = \dfrac{1}{2018} + \dfrac{1}{503} - \left(\dfrac{1}{1008} + \dfrac{1}{670}\right) = \dfrac{2521 \cdot 1008 \cdot 670 - 1678 \cdot 2018 \cdot 503}{2018 \cdot 503 \cdot 1008 \cdot 670}$. Tử số của $A$ có chữ số tận cùng khác $0$ nên $A \ne 0$, do đó từ $(*)$ suy ra $x = 2019$.
*(Nguyễn Việt Hải — Nhiều bạn học sinh lớp 6 trên cả nước có lời giải đúng.)*

## Bài T2/501
*Tìm tất cả các cặp số nguyên không âm $(x; y)$ thỏa mãn phương trình $1 + 3^{x+1} + 2 \cdot 3^{3x} = y^3$ (1).*

**Lời giải.**
- Với $x = 0$ thì dễ thấy không tồn tại số nguyên $y$ thỏa mãn (1).
- Với $x \ge 1$, PT (1) được viết lại thành $3^{x+1}(1 + 2 \cdot 3^{2x-1}) = (y - 1)(y^2 + y + 1)$ (2). Đặt $d = \gcd(y - 1, y^2 + y + 1)$ thì $d \mid 3$. Mặt khác từ (1) suy ra $y$ chia $3$ dư $1$ nên $d = 3$. Từ (2) suy ra $3^x \mid (y - 1)$ hoặc $3^x \mid (y^2 + y + 1)$.
  + **TH1:** $3^x \mid (y - 1)$. Đặt $y = k \cdot 3^x + 1$ ($k \in \mathbb{Z}^+$), thay vào (1) được $3^{x+1} + 2 \cdot 3^{3x} = k^3 \cdot 3^{3x} + k^2 \cdot 3^{2x+1} + k \cdot 3^{x+1}$. Nếu $k \ge 2$ thì vế phải $\ge 8 \cdot 3^{3x} + 4 \cdot 3^{2x+1} + 2 \cdot 3^{x+1} > 3^{x+1} + 2 \cdot 3^{3x}$. Suy ra $k = 1$, thay vào được $3^{3x} = 3^{2x+1} \Leftrightarrow x = 1 \Rightarrow y = 4$.
  + **TH2:** $3^x \mid (y^2 + y + 1)$. Nếu $x \ge 2$ thì $9 \mid (y^2 + y + 1) \Rightarrow 9 \mid (2y + 1)^2 + 3$, vô lý vì $3 \mid (2y + 1) \Rightarrow 9 \mid (2y + 1)^2$ nên $(2y + 1)^2 + 3$ chia $9$ dư $3$. Vậy $x = 1 \Rightarrow y = 4$.

Tóm lại, PT (1) có nghiệm duy nhất $(x; y) = (1; 4)$. *(Hồ Hải)*

## Bài T3/501
*Cho $0 \le a \le 2, 0 \le b \le 2, 0 \le c \le 2$ và $a + b + c = 3$. Chứng minh rằng $3 \le a^3 + b^3 + c^3 \le 9$.*

**Lời giải.** Ta có $a^3 - 3a + 2 = (a + 2)(a - 1)^2 \ge 0$ (vì $a \ge 0$), suy ra $a^3 \ge 3a - 2$. Tương tự $b^3 \ge 3b - 2$, $c^3 \ge 3c - 2$. Cộng lại: $a^3 + b^3 + c^3 \ge 3(a + b + c) - 6 = 3$. Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$.

Không mất tính tổng quát giả sử $a \ge b, a \ge c$. Ta có $3a \ge a + b + c = 3 \Rightarrow 2 \ge a \ge 1$. Từ $b \ge 0, c \ge 0$ suy ra:

$$a^3 + b^3 + c^3 \le a^3 + b^3 + c^3 + 3bc(b + c) = a^3 + (b + c)^3 = a^3 + (3 - a)^3 = 9(a - 1)(a - 2) + 9 \le 9.$$

Đẳng thức xảy ra $\Leftrightarrow (a, b, c)$ là một hoán vị của $(0, 1, 2)$. *(Nguyễn Minh Đức)*

## Bài T4/501
*Từ điểm $M$ nằm ngoài đường tròn $(O)$ vẽ tiếp tuyến $MA$ và cát tuyến $MBC$ với đường tròn $(O)$ ($B$ nằm giữa $M$ và $C$). Gọi $D, E, K$ lần lượt là trung điểm của $MA, MB, ME$. $H$ là điểm đối xứng với $D$ qua $K$. Đường thẳng $HE$ cắt $CD$ tại $N$. Chứng minh rằng $CNKH$ là tứ giác nội tiếp.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-14-t4-501.svg' | relative_url }}" alt="Hình vẽ Bài T4/501">
<figcaption>Hình vẽ Bài T4/501.</figcaption>
</figure>

**Lời giải.** Dễ thấy tứ giác $DMHE$ là hình bình hành, suy ra $MH \parallel DE$, ta có $\widehat{KHE} = \widehat{KDM}$ (so le trong) (1). Lại có $DK$ là đường trung bình của $\triangle AME$ nên $DK \parallel AE$, ta có $\widehat{KDM} = \widehat{EAM}$ (so le trong) (2). Mặt khác $DE$ là đường trung bình của $\triangle AMB$ nên $AB \parallel DE$, ta có $\widehat{EDM} = \widehat{BAM}$ (3). Mà $\widehat{BAM} = \widehat{ACB}$ (4). Từ (3) và (4) suy ra $\widehat{EDM} = \widehat{ACE}$, nên tứ giác $ADEC$ nội tiếp, suy ra $\widehat{DAE} = \widehat{DCE}$ (5). Từ (1), (2) và (5) suy ra $\widehat{KHN} = \widehat{KCN}$. Do đó tứ giác $CNKH$ nội tiếp. *(Nguyễn Thanh Hồng)*

## Bài T5/501
*Giải hệ phương trình $\begin{cases} 2x\sqrt{x} + 3x\sqrt{y} + \sqrt{y} = 138 \\ y\sqrt{y} + 6\sqrt{x} \cdot y + 8\sqrt{x} = 213. \end{cases}$*

**Lời giải.** ĐK: $x \ge 0, y \ge 0$. Đặt $a = \sqrt{x}, b = \sqrt{y}$ ($a, b \ge 0$), hệ trở thành $\begin{cases} 2a^3 + 3a^2b + b = 138 & (1) \\ b^3 + 6ab^2 + 8a = 213. \end{cases}$ Nhân PT (1) với $4$ rồi cộng theo vế với PT thứ hai ta được $(2a + b)^3 + 4(2a + b) = 765$. Đặt $t = 2a + b \ge 0 \Rightarrow (t - 9)(t^2 + 9t + 85) = 0 \Leftrightarrow t = 9 \Rightarrow b = 9 - 2a \ge 0$. Thay vào (1): $4a^3 - 27a^2 + 2a + 129 = 0 \Leftrightarrow (a - 3)(4a^2 - 15a - 43) = 0$. Hai nghiệm của $4a^2 - 15a - 43 = 0$ bị loại (một nghiệm âm, một nghiệm $> \frac{9}{2}$). Vậy $a = 3, b = 3 \Rightarrow (x; y) = (9; 9)$. *(Nguyễn Anh Dũng)*

## Bài T6/501
*Giải phương trình $12\sqrt[3]{x^2 + 4} \cdot \sqrt{2x - 3} = (x^2 + 16x - 12)\sqrt[3]{x - 1}$ (1).*

**Lời giải.** ĐK: $x \ge \dfrac{3}{2}$.
- **Cách 1:** Chia hai vế cho $\sqrt[3]{x - 1} \ne 0$: $12\sqrt[3]{\dfrac{x^2 + 4}{x - 1}}\sqrt{2x - 3} = x^2 + 16x - 12$ (2). Áp dụng BĐT Cauchy: $12\sqrt[3]{\dfrac{x^2 + 4}{x - 1}} = 3\sqrt[3]{\dfrac{x^2 + 4}{x - 1} \cdot 8 \cdot 8} \le \dfrac{x^2 + 4}{x - 1} + 16 = \dfrac{x^2 + 16x - 12}{x - 1}$ và $\sqrt{2x - 3} \le \dfrac{2x - 3 + 1}{2} = x - 1$. Nhân lại được $\text{VT}(2) \le \text{VP}(2)$. Đẳng thức xảy ra $\Leftrightarrow x = 2$.
- **Cách 2:** Đặt $a = \sqrt[3]{x^2 + 4}, b = \sqrt[3]{x - 1}$ ($a, b > 0$), PT trở thành $12a\sqrt{2b^3 - 1} = (a^3 + 16b^3)b$. Ta có $\text{VT} \le 12a \cdot \dfrac{2b^3 - 1 + 1}{2} = 12ab^3$ và $\text{VP} = (a^3 + 8b^3 + 8b^3)b \ge 12ab^3$. Đẳng thức $\Leftrightarrow a = 2, b = 1 \Leftrightarrow x = 2$. *(Phạm Thị Bạch Ngọc)*

## Bài T7/501
*Tìm hệ số của $x^3$ trong khai triển thành đa thức của $(1 + x)(1 + 2x)(1 + 3x)\cdots(1 + nx)$.*

**Lời giải.** Đặt $f(x) = \prod_{k=1}^n (1 + kx) = a_0 + a_1 x + \dots + a_n x^n$, khi đó $a_3 = \dfrac{f'''(0)}{3!}$. Ta có $f'(x) = f(x)\sum_{k=1}^n \dfrac{k}{1 + kx}$, suy ra $f'(0) = \sum_{k=1}^n k$, $f''(0) = \left(\sum k\right)^2 - \sum k^2$, và

$$f'''(0) = \left(\sum_{k=1}^n k\right)^3 - 3\left(\sum_{k=1}^n k\right)\left(\sum_{k=1}^n k^2\right) + 2\sum_{k=1}^n k^3 = \frac{n^2(n + 1)^2(n - 1)(n - 2)}{8}.$$

Suy ra $a_3 = \dfrac{f'''(0)}{3!} = \dfrac{n^2(n + 1)^2(n - 1)(n - 2)}{48}$. *(Vũ Đình Hòa)*

## Bài T8/501
*Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$ và bán kính đường tròn bàng tiếp $r_a, r_b, r_c$. Chứng minh $\dfrac{r_a}{r_b} + \dfrac{r_b}{r_c} + \dfrac{r_c}{r_a} \ge \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}$.*

**Lời giải.** Vì $S_{ABC} = (p - a)r_a = (p - b)r_b = (p - c)r_c$, đặt $x = 2(p - c), y = 2(p - b), z = 2(p - a)$ rồi đặt $m = \frac{x}{y}, n = \frac{y}{z}, p = \frac{z}{x}$ ($mnp = 1$), BĐT tương đương với

$$\frac{m + n}{n + 1} + \frac{n + p}{p + 1} + \frac{p + m}{m + 1} \ge 3. \quad (3)$$

Theo BĐT Schwarz, $\text{VT}(3) \ge \dfrac{4(m + n + p)^2}{m^2 + n^2 + p^2 + mn + np + pm + 2(m + n + p)}$. Ta chỉ cần chứng minh $(m + n + p - 3)^2 + 3(mn + np + pm - 3) \ge 0$, điều này đúng vì $mn + np + pm \ge 3\sqrt[3]{m^2n^2p^2} = 3$. Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều. *(Hồ Quang Vinh)*

## Bài T9/501
*Cho các số dương $a, b, c, d$ thỏa mãn $a \ge b \ge c \ge d$ và $abcd = 1$. Tìm hằng số $k$ nhỏ nhất sao cho $\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1} + \dfrac{k}{d + 1} \ge \dfrac{3 + k}{2}$ (1).*

**Lời giải.** Cho $a = b = c = n \in \mathbb{N}^*$, $d = \dfrac{1}{n^3}$ và cho $n \to +\infty$ ta được $k \ge \dfrac{3 + k}{2} \Leftrightarrow k \ge 3$. Với $k = 3$, dùng bổ đề: với $x, y > 0, xy \ge 1$ thì $\dfrac{1}{x^2 + 1} + \dfrac{1}{y^2 + 1} \ge \dfrac{2}{xy + 1}$. Do $ab \ge 1 \ge cd \ge d^2$, ta có

$$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} + \frac{3}{d + 1} \ge \frac{2}{\sqrt{ab} + 1} + \frac{1}{\frac{1}{d} + 1} + \frac{3}{d + 1} \ge \frac{2d}{d + 1} + \frac{d}{d + 1} + \frac{3}{d + 1} = 3.$$

Vậy $k = 3$ là giá trị nhỏ nhất. *(Nguyễn Văn Mậu)*

## Bài T10/501
*Cho $n \ge 6$ là số nguyên dương. Tìm số nguyên dương lớn nhất $m$ để trong $n$ số nguyên dương phân biệt bất kỳ không vượt quá $m$ luôn tồn tại $4$ số phân biệt mà một số bằng tổng của $3$ số còn lại.*

**Lời giải.** Xét $n$ số $m - n + 1, \dots, m$, ta cần $m \ge (m - n + 1) + (m - n + 2) + (m - n + 3) = 3m - 3n + 6 \Rightarrow m \le \left\lfloor\dfrac{3n - 6}{2}\right\rfloor$.

Ta chứng minh $m = \left\lfloor\dfrac{3n - 6}{2}\right\rfloor = n - 3 + \left\lfloor\dfrac{n}{2}\right\rfloor$ thỏa mãn. Giả sử $a_1 < a_2 < \dots < a_n \le m$. Đặt $s = \left\lfloor\dfrac{n}{4}\right\rfloor + 2$ và $t = 2 - \left\lfloor\dfrac{n}{2}\right\rfloor + 2\left\lfloor\dfrac{n}{4}\right\rfloor$. Xét $m$ số nguyên dương: $a_n - a_1 > \dots > a_2 - a_1$ và $a_2 + a_3 < \dots < a_2 + a_s < \dots < a_{s-t} + a_s$. Vì $a_i \le m - n + i$ nên mọi số trên đều không vượt quá $m - 1$. Theo nguyên lý Dirichlet có hai số bằng nhau, tức là $a_i - a_1 = a_j + a_k$, suy ra $a_i = a_1 + a_j + a_k$ với bốn số phân biệt. Vậy $m = \left\lfloor\dfrac{3n - 6}{2}\right\rfloor$. *(Như Hoàng)*

## Bài T11/501
*Tìm số nguyên dương $k$ nhỏ nhất để tồn tại hai dãy $\{a_i\}, \{b_i\}$ thỏa mãn: (a) $a_i, b_i \in \{1, 2018, 2018^2, \dots\}$; (b) $a_i \ne b_i$; (c) $a_i \le a_{i+1}, b_i \le b_{i+1}$; (d) $\sum_{i=1}^k a_i = \sum_{i=1}^k b_i$.*

**Lời giải.** *(Theo bạn Lê Chí Cường, 10A8, THPT Cam Lộ, Quảng Trị).*
- Với $k = 2019$, tồn tại hai dãy thỏa mãn: $\{2018^n, \dots, 2018^n\text{ (2018 số)}, 2018^{n+2}\}$ và $\{2018^{n+1}, \dots, 2018^{n+1}\text{ (2019 số)}\}$.
- Nếu $k \le 2018$: giả sử $a_k < b_k$, viết $a_k = 2018^p, b_k = 2018^{p+q}$ ($q \ge 1$). Khi đó $\sum_{i=1}^k a_i \le k \cdot 2018^p \le 2018^{p+1} \le 2018^{p+q} = b_k < \sum_{i=1}^k b_i$, mâu thuẫn với (d). Vậy $k_{\min} = 2019$. *(Trần Hữu Nam)*

## Bài T12/501
*Cho tam giác $ABC$ có $AB + AC = 2BC$ nội tiếp đường tròn $(O)$, trực tâm $H$. Gọi $M_a$ là trung điểm của $BC$. Chứng minh rằng các đường tròn đường kính $HM_a$ và $AO$ tiếp xúc với nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-15-t12-501.svg' | relative_url }}" alt="Hình vẽ Bài T12/501">
<figcaption>Hình vẽ Bài T12/501.</figcaption>
</figure>

**Lời giải.** Gọi $I$ là tâm nội tiếp $\triangle ABC$; $J$ là giao điểm thứ hai của $AI$ và $(O)$; $D = AI \cap BC$; $E$ là hình chiếu của $I$ trên $AB$; $G$ là trọng tâm $\triangle ABC$; $F = IG \cap OJ$; $P, Q$ là trung điểm $AO, HM_a$.
Ta có $AE = \dfrac{AB + AC - BC}{2} = \dfrac{BC}{2} = BM_a$, suy ra $\triangle AEI = \triangle BM_aJ \Rightarrow AI = BJ = IJ$ (1), nên $OI \perp AI \Rightarrow I \in (P)$ (2). Áp dụng Menelaus cho $\triangle AJM_a$ thu được $FM_a = M_aJ$ (3), nên $AF \parallel IM_a$ (4). Lại có $\dfrac{AI}{DI} = \dfrac{AB + AC}{BC} = 2 = \dfrac{AG}{M_aG}$ (5), nên $G$ là trọng tâm $\triangle AJF$, suy ra $OI \parallel HF \Rightarrow AI \perp HF$. Hơn nữa $FI \equiv GI \parallel BC \perp AH$, nên $I$ là trực tâm $\triangle AHF \Rightarrow AF \perp IH$ (6). Từ (4), (6) suy ra $IM_a \perp IH \Rightarrow I \in (Q)$ (7). Cuối cùng $AH \parallel OM_a \Rightarrow P, I, Q$ thẳng hàng (8). Từ (2), (7), (8) suy ra $(P)$ và $(Q)$ tiếp xúc nhau tại $I$. *(Nguyễn Minh Hà)*

## Bài L1/501
*Một học sinh thực hiện thí nghiệm kiểm chứng chu kì dao động điều hòa của con lắc đơn phụ thuộc vào chiều dài $l$. Đồ thị $T^2$ theo $l$ là đường thẳng hợp với trục $Ol$ góc $\alpha = 76{,}1^\circ$. Lấy $\pi = 3{,}14$, xác định gia tốc trọng trường $g$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-16-l1-501.svg' | relative_url }}" alt="Đồ thị Bài L1/501">
<figcaption>Đồ thị $T^2(l)$ Bài L1/501.</figcaption>
</figure>

**Hướng dẫn giải.** Từ đồ thị ta có $\dfrac{1}{\tan\alpha} = \dfrac{l}{T^2} \Rightarrow g = \dfrac{4\pi^2 l}{T^2} = \dfrac{4\pi^2}{\tan\alpha} = \dfrac{4 \cdot 3{,}14^2}{\tan 76{,}1^\circ} = 9{,}76\text{ m/s}^2$. *(Đinh Thị Thái Quỳnh)*

## Bài L2/501
*Một cuộn cảm thuần $L$ mắc vào nguồn (1) thì dòng điện hiệu dụng là $3\text{ A}$. Nếu mắc $L$ vào nguồn (2) thì dòng điện hiệu dụng bằng bao nhiêu? (Đồ thị điện áp hai nguồn cho ở hình vẽ.)*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-17-l2-501.svg' | relative_url }}" alt="Đồ thị Bài L2/501">
<figcaption>Đồ thị điện áp Bài L2/501.</figcaption>
</figure>

**Lời giải.** Từ đồ thị ta thấy $\dfrac{T_1}{4} = 5 \cdot 10^{-3}\text{ s} \Rightarrow T_1 = 0{,}02\text{ s}$; $\dfrac{T_2}{12} + \dfrac{T_2}{4} = \dfrac{25}{3} \cdot 10^{-3}\text{ s} \Rightarrow T_2 = 0{,}025\text{ s}$.
Xét $U_1$: $1{,}5 \cdot 100 = 3 \cdot 100\pi L \Rightarrow L = \dfrac{0{,}5}{\pi}\text{ (H)}$.
Xét $U_2$: $1 \cdot 100 = I \cdot L \cdot 80\pi \Rightarrow I = 2{,}5\text{ (A)}$. *(Nguyễn Xuân Quang)*
