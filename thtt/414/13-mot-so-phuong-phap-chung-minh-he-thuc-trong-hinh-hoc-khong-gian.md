---
layout: thtt_article
title: "Một số phương pháp chứng minh hệ thức trong hình học không gian"
slug: "13-mot-so-phuong-phap-chung-minh-he-thuc-trong-hinh-hoc-khong-gian"
section: "Diễn đàn dạy học toán"
author: "Lê Quốc Hán (GV khoa Toán, ĐH Vinh, Nghệ An)"
issue: 414
month: "12"
year: 2011
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/414/13-mot-so-phuong-phap-chung-minh-he-thuc-trong-hinh-hoc-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

*Chứng minh hệ thức trong hình học không gian thường gặp trong chương trình toán bậc THPT. Thật khó tìm ra một phương pháp chung để giải các bài toán dạng này. Tuy nhiên dựa vào kinh nghiệm học tập và giảng dạy của mình, chúng tôi xin trao đổi một số phương pháp mà bản thân thấy có hiệu quả hơn cả.*

## 1. Sử dụng những hệ thức tương tự trong hình học phẳng

Rất nhiều hệ thức trong hình học không gian được chứng minh dựa trên kết quả hay phương pháp chứng minh các hệ thức tương tự trong hình học phẳng. Chẳng hạn các hệ thức trong tứ diện vuông (thí dụ 1), trong tứ diện tùy ý (thí dụ 2) được chứng minh dựa vào các hệ thức tương tự trong tam giác vuông và tam giác thường.

**Thí dụ 1.** Cho tứ diện $OABC$, góc tam diện đỉnh $O$ ba mặt vuông; $OA = a, OB = b, OC = c$; đường cao tứ diện $OH = h$. Thế thì:

1) $S_{OAB}^2 = S_{HAB} \cdot S_{ABC}$.
2) $S_{OAB}^2 + S_{OAC}^2 + S_{OBC}^2 = S_{ABC}^2$.
3) $\dfrac{1}{OH^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$.

**Thí dụ 2.** 1) Cho tứ diện $ABCD$ với các đường cao $h_a, h_b, h_c, h_d$ và bán kính mặt cầu nội tiếp bằng $r$. Thế thì

$$\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} + \frac{1}{h_d} = \frac{1}{r}.$$

2) Gọi $A_1, B_1, C_1, D_1$ là trọng tâm của các mặt đối diện với các đỉnh $A, B, C, D$ và $a, b, c, d, e, f$ là các cạnh của tứ diện $ABCD$. Thế thì

$$AA_1^2 + BB_1^2 + CC_1^2 + DD_1^2 = \frac{4}{9}(a^2 + b^2 + c^2 + d^2 + e^2 + f^2).$$

Bây giờ để có kết quả tương tự công thức tính đường phân giác trong của tam giác, cần xác lập công thức tính thể tích tứ diện tương tự công thức tính diện tích tam giác $S_{ABC} = \dfrac{1}{2}bc\sin A$.

**Thí dụ 3.** 1) Cho tứ diện $ABCD$ có $S_{ABC} = p$, $S_{ABD} = q$, $AB = a$ và góc nhị diện tạo bởi hai mặt phẳng $(ABC)$ và $(ABD)$ bằng $\alpha$. Thế thì

$$V_{ABCD} = \frac{2pq\sin\alpha}{3a}.$$

2) Mặt phẳng phân giác của góc nhị diện cạnh $AB$ cắt $CD$ tại $M$. Đặt $S_{ABM} = x$. Thế thì

$$x = \frac{2pq\cos\dfrac{\alpha}{2}}{p + q}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 3">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** (h. 1)

1) Kẻ $DH \perp \text{mp}(ABC)$, $DK \perp AB$ thì $HK \perp AB$. Do đó $\widehat{DKH} = \alpha$. Ta có

$$DH = DK\sin\alpha = \frac{2S_{ABD}}{AB}\cdot\sin\alpha = \frac{2q\sin\alpha}{a}$$

nên

$$V_{ABCD} = \frac{1}{3}S_{ABC}\cdot DH = \frac{2pq\sin\alpha}{3a}.$$

2) Tương tự

$$V_{ABCM} = \frac{2px\sin\dfrac{\alpha}{2}}{3a},\quad V_{ABDM} = \frac{2qx\sin\dfrac{\alpha}{2}}{3a}.$$

Vì $V_{ABCM} + V_{ABDM} = V_{ABCD}$, nên

$$\frac{2px\sin\dfrac{\alpha}{2}}{3a} + \frac{2qx\sin\dfrac{\alpha}{2}}{3a} = \frac{2pq\sin\alpha}{3a}.$$

Do đó $x = \dfrac{2pq\cos\dfrac{\alpha}{2}}{p + q}$. $\square$

## 2. Sử dụng công cụ lượng giác

Sử dụng định nghĩa tỉ số lượng giác của góc nhọn và các định lí sin, côsin trong tam giác để giải toán.

**Thí dụ 4.** Cho hình chóp $S.ABCD$ có $SA = h$ vuông góc với đáy và $ABCD$ là hình vuông cạnh bằng $a$. Trên hai cạnh $BC$ và $CD$ thứ tự có hai điểm $M, N$ chuyển động sao cho $BM = u, DN = v$. Tìm hệ thức liên hệ giữa $u$ và $v$ sao cho:

1) Mặt phẳng $(SAM)$ vuông góc với mặt phẳng $(SMN)$.
2) Góc tạo bởi hai mặt phẳng $(SAM)$ và $(SAN)$ bằng $45^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 4">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (h. 2)

1) Ta chứng minh được $\text{mp}(SAM) \perp \text{mp}(SMN)$ khi và chỉ khi tam giác $AMN$ vuông tại $M$. Ta có

$$\widehat{AMN} = 90^\circ \Leftrightarrow \widehat{M}_1 + \widehat{M}_2 = 90^\circ \Leftrightarrow \tan\widehat{M}_1 = \cot\widehat{M}_2 \Leftrightarrow \frac{a}{u} = \frac{a - u}{a - v}.$$

2) Góc tạo bởi hai mặt phẳng $(SAM)$ và $(SAN)$ chính là $\widehat{MAN}$. Mà $\widehat{MAN} = 45^\circ \Leftrightarrow \widehat{A}_1 + \widehat{A}_2 = 45^\circ \Leftrightarrow \tan(\widehat{A}_1 + \widehat{A}_2) = \tan 45^\circ$

$$\Leftrightarrow \frac{\tan\widehat{A}_1 + \tan\widehat{A}_2}{1 - \tan\widehat{A}_1\tan\widehat{A}_2} = 1 \Leftrightarrow \frac{u}{a} + \frac{v}{a} = 1 - \frac{u}{a}\cdot\frac{v}{a} \Leftrightarrow a(u + v) = a^2 - uv \Leftrightarrow uv + a(u + v) = a^2. \quad \square$$

**Thí dụ 5.** Cho tứ diện $ABCD$ có các cặp cạnh đối bằng nhau. Chứng minh điều kiện cần và đủ để hai mặt phẳng $(ABC)$ và $(ABD)$ vuông góc với nhau là $\tan\widehat{BAC}\cdot\tan\widehat{ABC} = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 5">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (h. 3)

Kẻ $CH \perp AB$, $DK \perp AB$ thì $CH = DK$, $BH = AK$. Hơn nữa

$$\begin{aligned}
\text{mp}(ABC) \perp \text{mp}(ABD) &\Leftrightarrow CH \perp HD \Leftrightarrow CH^2 + DH^2 = CD^2 \\
&\Leftrightarrow CH^2 + DK^2 + HK^2 = AB^2 \\
&\Leftrightarrow 2CH^2 + (AH - AK)^2 = (AH + BH)^2 \\
&\Leftrightarrow 2CH^2 = (AH + BH)^2 - (AH - BH)^2 \\
&\Leftrightarrow 2CH^2 = 4AH\cdot BH \Leftrightarrow \frac{CH}{AH}\cdot\frac{CH}{BH} = 2 \\
&\Leftrightarrow \tan\widehat{BAC}\cdot\tan\widehat{ABC} = 2. \quad \square
\end{aligned}$$

**Thí dụ 6.** Cho hình vuông $ABCD$ tâm $O$, có cạnh bằng $a$ và nửa đường tròn $(C)$ đường kính $BO$ nằm trong mặt phẳng vuông góc với mặt phẳng $(ABCD)$. Gọi $M$ là một điểm trên đường tròn $(C)$ và $N$ là giao điểm thứ hai (khác $M$) của $DM$ với $(C)$. Chứng minh hệ thức

$$\sin^2\widehat{MAO} + \sin^2\widehat{NAO} = \frac{1}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 6">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (h. 4)

Gọi $(\alpha)$ là mặt phẳng đi qua $BC$, vuông góc với mặt phẳng $(ABCD)$ và $H, K$ là giao điểm của $AM, AN$ với $(\alpha)$. Dễ thấy tứ giác $BCKH$ là hình thang và $OM \perp BM$. Vì $\text{mp}(MBD) \perp \text{mp}(ABCD)$ và $AC \perp BD$ nên $AC \perp \text{mp}(BMD) \Rightarrow AC \perp BM$. Do đó $BM \perp \text{mp}(AMC)$. Ta lại có $AB \perp BC$, $\text{mp}(ABCD) \perp \text{mp}(\alpha)$, nên $AB \perp \text{mp}(\alpha) \Rightarrow AB \perp CH$. Suy ra $CH \perp \text{mp}(AMB) \Rightarrow CH \perp BH$, $CH \perp HA$.

Tương tự $CK \perp KB$, $CK \perp KA$. Từ đó hình thang $BCKH$ nội tiếp nên là hình thang cân. Do đó

$$\sin^2\widehat{MAO} + \sin^2\widehat{NAO} = \frac{HC^2 + KC^2}{AC^2} = \frac{HC^2 + BH^2}{AC^2} = \frac{BC^2}{AC^2} = \frac{a^2}{2a^2} = \frac{1}{2}. \quad \square$$

**Thí dụ 7.** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $a$. Hai điểm $M, N$ chuyển động trên $AC$ và $A'B$ sao cho $AM = A'N = x$ ($0 \le x \le a\sqrt{2}$). Gọi $\alpha$ và $\beta$ thứ tự là các góc tạo bởi $MN$ với $AC$ và $A'B$. Chứng minh hệ thức

$$\cos^2\alpha + \cos^2\beta = \frac{1}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 7">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** (h. 5)

Kẻ $MH \parallel BC$. Khi đó $\dfrac{AH}{HB} = \dfrac{AM}{MC} = \dfrac{A'N}{NB}$ nên $NH \parallel AA'$. Vì $AA' \perp BC$ nên $HM \perp HN$. Hơn nữa các tam giác $AHM$ và $BHN$ vuông cân nên

$$HM = \frac{AM}{\sqrt{2}} = \frac{x}{\sqrt{2}},\quad HN = \frac{BN}{\sqrt{2}} = \frac{a\sqrt{2} - x}{\sqrt{2}}.$$

$$MN^2 = \frac{x^2}{2} + \frac{(a\sqrt{2} - x)^2}{2} = x^2 - a\sqrt{2}x + a^2.$$

Áp dụng định lí côsin cho các tam giác $ANA'$ và $AMN$ có $AN^2 = a^2 + x^2 - a\sqrt{2}x = MN^2$, suy ra

$$\cos\alpha = \frac{AM^2 + MN^2 - AN^2}{2AM\cdot MN} = \frac{AM}{2MN} = \frac{x}{2MN}.$$

Tương tự $\cos\beta = \dfrac{BN}{2MN} = \dfrac{a\sqrt{2} - x}{2MN}$. Do đó

$$\cos^2\alpha + \cos^2\beta = \frac{x^2 + (a\sqrt{2} - x)^2}{4MN^2} = \frac{2(x^2 - a\sqrt{2}x + a^2)}{4(x^2 - a\sqrt{2}x + a^2)} = \frac{1}{2}. \quad \square$$

## 3. Sử dụng công thức về tỉ số diện tích và tỉ số thể tích

**Kết quả 1.** Cho góc $\widehat{xOy} = \alpha$. Trên $Ox$ và $Oy$ thứ tự lấy hai cặp điểm $A, A'$ và $B, B'$. Thế thì

$$\frac{S_{OAB}}{S_{OA'B'}} = \frac{OA}{OA'}\cdot\frac{OB}{OB'}.$$

**Kết quả 2.** Cho góc tam diện $S.xyz$. Trên $Sx, Sy, Sz$ lấy các cặp điểm $A, A'$; $B, B'$; $C, C'$. Thế thì

$$\frac{V_{S.ABC}}{V_{S.A'B'C'}} = \frac{SA}{SA'}\cdot\frac{SB}{SB'}\cdot\frac{SC}{SC'}.$$

**Thí dụ 8.** Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành. Một mặt phẳng tùy ý cắt $SA, SB, SC, SD$ thứ tự tại $M, N, P, Q$. Chứng minh hệ thức

$$\frac{SA}{SM} + \frac{SC}{SP} = \frac{SB}{SN} + \frac{SD}{SQ}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 8">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** (h. 6)

Gọi $O$ là giao điểm của $AC$ và $BD$, $I$ là giao điểm của $SO$ với mặt phẳng $(MNPQ)$ thì $M, I, P$ thẳng hàng và $N, I, Q$ thẳng hàng.

Vì $AO = OC$ nên $S_{SAO} = S_{SCO} = \dfrac{1}{2}S_{SAC}$. Ta lại có

$$\frac{S_{SMI}}{S_{SAO}} + \frac{S_{SIP}}{S_{SOC}} = \frac{2S_{SMP}}{S_{SAC}}$$

nên

$$\frac{SM\cdot SI}{SA\cdot SO} + \frac{SI\cdot SP}{SO\cdot SC} = \frac{2SM\cdot SP}{SA\cdot SC}.$$

Do đó $\dfrac{SA}{SM} + \dfrac{SC}{SP} = \dfrac{2SO}{SI}$. Tương tự có $\dfrac{SB}{SN} + \dfrac{SD}{SQ} = \dfrac{2SO}{SI}$. Từ đó

$$\frac{SA}{SM} + \frac{SC}{SP} = \frac{SB}{SN} + \frac{SD}{SQ}. \quad \square$$

**Thí dụ 9.** Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình vuông cạnh bằng $a$ và $SA$ là đường cao. Góc tạo bởi $SC$ và mặt phẳng $(SAB)$ bằng $\alpha$. Một mặt phẳng đi qua $A$, vuông góc với $SC$ cắt $SB, SC, SD$ tại $M, N, P$. Chứng minh hệ thức

$$\frac{V_{S.AMNP}}{V_{S.ABCD}} = \left(\frac{\cos 2\alpha}{\cos\alpha}\right)^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/13-hinh-7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 9">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.** (h. 7)

Dễ thấy $\widehat{BSC} = \alpha$, $SB \perp BC$, $SC \perp AN$ và

$$\frac{V_{S.AMNP}}{V_{S.ABCD}} = \frac{2V_{S.AMN}}{2V_{S.ABC}} = \frac{SA}{SA}\cdot\frac{SM}{SB}\cdot\frac{SN}{SC} = \frac{SM}{SB}\cdot\frac{SN}{SC}.$$

Trong tam giác vuông $SAB$ có $SM\cdot SB = SA^2 \Rightarrow \dfrac{SM}{SB} = \dfrac{SA^2}{SB^2}$. Tương tự có $\dfrac{SN}{SC} = \dfrac{SA^2}{SC^2}$.

Mặt khác $SB = a\cot\alpha$, $SC = \dfrac{a}{\sin\alpha}$, nên

$$SA^2 = SB^2 - AB^2 = a^2\cot^2\alpha - a^2 = a^2\left(\frac{\cos^2\alpha}{\sin^2\alpha} - 1\right) = \frac{a^2\cos 2\alpha}{\sin^2\alpha}.$$

Do đó

$$\frac{SM}{SB} = \frac{SA^2}{SB^2} = \frac{a^2\cos 2\alpha}{\sin^2\alpha}\cdot\frac{\sin^2\alpha}{a^2\cos^2\alpha} = \frac{\cos 2\alpha}{\cos^2\alpha},$$

$$\frac{SN}{SC} = \frac{SA^2}{SC^2} = \frac{a^2\cos 2\alpha}{\sin^2\alpha}\cdot\frac{\sin^2\alpha}{a^2} = \cos 2\alpha.$$

Suy ra

$$\frac{V_{S.AMNP}}{V_{S.ABCD}} = \frac{\cos 2\alpha}{\cos^2\alpha}\cdot\cos 2\alpha = \left(\frac{\cos 2\alpha}{\cos\alpha}\right)^2. \quad \square$$

## 4. Sử dụng kết quả về diện tích hình chiếu

**Kết quả 3.** Giả sử góc giữa hai mặt phẳng $(P)$ và $(Q)$ là $\alpha$. Trên $(P)$ có một đa giác diện tích $S$ và hình chiếu của nó trên $(Q)$ có diện tích $S'$. Thế thì $S' = S\cos\alpha$.

**Thí dụ 10.** Cho tứ diện $ABCD$ có các cặp cạnh đối bằng nhau. Gọi $\alpha, \beta, \gamma$ là các góc phẳng nhị diện cạnh $BC, CD, DB$ của tứ diện đó. Chứng minh hệ thức

$$\cos\alpha + \cos\beta + \cos\gamma = 1.$$

**Lời giải.** Các đường thẳng kẻ từ $B, C, D$ thứ tự song song với $CD, BD, BC$ cắt nhau tại $M, N, P$. Kẻ $AH \perp \text{mp}(BCD)$. Khi đó tam giác $MNP$ có ba góc nhọn và $H$ là trực tâm của tam giác đó nên $H$ nằm trong tam giác $MNP$.

Dễ thấy diện tích các mặt của tứ diện bằng nhau và kí hiệu là $S$. Theo kết quả 3 có $S_{HBC} = S\cos\alpha$, $S_{HCD} = S\cos\beta$, $S_{HDB} = S\cos\gamma$.

- Nếu $H$ nằm trong tam giác $BCD$ thì $S_{HBC} + S_{HCD} + S_{HDB} = S_{BCD} = S$, nên $\cos\alpha + \cos\beta + \cos\gamma = 1$.
- Nếu $H$ nằm ngoài tam giác $BCD$, chẳng hạn $H$ nằm trong tam giác $PCB$. Gọi $\alpha_1$ là góc tạo bởi hai mặt phẳng $(ABC)$ và $(BCD)$ thì $\alpha_1 + \alpha = 180^\circ \Rightarrow \cos\alpha = -\cos\alpha_1$. Khi đó $S_{HCD} + S_{HBD} - S_{HBC} = S_{BCD} = S$ nên $\cos\beta + \cos\gamma - \cos\alpha_1 = 1$. Do đó $\cos\alpha + \cos\beta + \cos\gamma = 1$. $\square$

## Bài tập

1. Cho tứ diện $ABCD$ có các cặp cạnh đối vuông góc với nhau. Chứng minh hệ thức

$$AB^2 + CD^2 = AC^2 + BD^2 = AD^2 + BC^2.$$

2. a) Cho tứ diện $ABCD$ có $AB = a, CD = b$, khoảng cách giữa $AB$ và $CD$ là $d$, góc giữa $AB$ và $CD$ là $\alpha$. Chứng minh rằng $V_{ABCD} = \dfrac{1}{6}abd\sin\alpha$.

   b) Cho tứ diện $ABCD$ có $AB = CD = a, AC = BD = b, AD = BC = c$. Chứng minh rằng

$$V_{ABCD} = \frac{1}{3}\sqrt{(p^2 - a^2)(p^2 - b^2)(p^2 - c^2)},$$

trong đó $2p^2 = a^2 + b^2 + c^2$.

3. Cho tứ diện $OABC$, góc tam diện đỉnh $O$ ba mặt vuông, $OA = a, OB = b, OC = c$; đường cao $OH = h$.
   a) Gọi $\alpha, \beta, \gamma$ là các góc tạo bởi $OH$ với $OA, OB, OC$. Chứng minh rằng $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$.
   b) Gọi $\alpha_1, \beta_1, \gamma_1$ là các góc tạo bởi các mặt phẳng $(OAB), (OAC), (OBC)$ với mặt phẳng $(ABC)$. Chứng minh rằng $\cos^2\alpha_1 + \cos^2\beta_1 + \cos^2\gamma_1 = 1$.

4. Cho hình chóp $S.ABC$ và $G$ là trọng tâm tam giác $ABC$. Một mặt phẳng cắt $SA, SB, SC, SG$ tại $A', B', C'$ và $G'$. Chứng minh hệ thức

$$\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = \frac{3SG}{SG'}.$$

5. Cho tứ diện đều $ABCD$ cạnh bằng $a$, $AH$ là đường cao của tứ diện và $O$ là trung điểm của $AH$. Một mặt phẳng đi qua $O$ cắt $AB, AC, AD$ tại $M, N, P$. Chứng minh hệ thức

$$\frac{1}{AM} + \frac{1}{AN} + \frac{1}{AP} = \frac{6}{a}.$$
