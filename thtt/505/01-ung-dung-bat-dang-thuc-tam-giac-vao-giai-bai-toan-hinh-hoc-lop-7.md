---
layout: thtt_article
title: "Ứng dụng bất đẳng thức tam giác vào giải bài toán hình học lớp 7"
slug: 01-ung-dung-bat-dang-thuc-tam-giac-vao-giai-bai-toan-hinh-hoc-lop-7
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 505
month: "07"
year: 2019
magazine_pages: "1–6"
pages: [3, 4, 5, 6, 7, 8]
lang: vi
permalink: /thtt/505/01-ung-dung-bat-dang-thuc-tam-giac-vao-giai-bai-toan-hinh-hoc-lop-7/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Bất đẳng thức liên hệ độ dài ba cạnh tam giác $ABC$ có dạng:

$$|AB - AC| < BC < AB + AC; \quad |AB - BC| < AC < AB + BC; \quad |AC - BC| < AB < AC + BC;$$

và gọi là bất đẳng thức tam giác.

## Dạng 1. Một số bài toán cơ bản trong tam giác

**Bài toán 1.** *Cho điểm $M$ nằm trong $\triangle ABC$. Chứng minh rằng:*
a) $MB + MC < AB + AC$.
b) $\dfrac{1}{2}(AB + BC + AC) < MA + MB + MC < AB + BC + AC$.
c) $BM + MN + NC < AB + AC$, trong đó $M, N$ nằm trong $\triangle ABC$ sao cho đường thẳng $MN$ cắt hai cạnh $AB, AC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-01-bdt-tam-giac-b1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** a) Do điểm $M$ nằm trong $\triangle ABC$ nên đường thẳng $BM$ cắt cạnh $AC$ ở $P$. Xét $\triangle MPC$ có $MC < MP + PC$

$$\Rightarrow MB + MC < MB + MP + PC \Rightarrow MB + MC < BP + PC < AB + AP + PC \Rightarrow MB + MC < AB + AC.$$

b) Theo phần a) ta có $BC < MB + MC < AB + AC$, $AC < MC + MA < AB + BC$, $AB < MA + MB < AC + BC$. Cộng theo từng vế các BĐT trên dẫn đến điều phải chứng minh.

c) Áp dụng câu a) ta có

$$BM + MN + NC < BE + EM + MN + NF + FC \Rightarrow BM + MN + NC < BE + EF + FC < BE + EA + AF + FC \Rightarrow BM + MN + NC < AB + AC.$$

**Nhận xét.** Từ kết quả của phần a) ta suy ra phần b), c). Với điểm $M$ nằm trong $\triangle ABC$ ta có $MB + MC < AB + AC$, bất đẳng thức này được dùng rất nhiều trong việc giải các bài toán về bất đẳng thức hình học.

**Bài toán 2.** *Chứng minh trong một tam giác tổng độ dài ba đường trung tuyến lớn hơn $\dfrac{3}{4}$ chu vi và nhỏ hơn chu vi của tam giác đó.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-02-bdt-tam-giac-b2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Xét $\triangle ABC$, gọi $AD, BE, CF$ là các đường trung tuyến, $G$ là trọng tâm của $\triangle ABC$. Ta có:

$$GA + GC > AC \Rightarrow \frac{2}{3}(AD + CF) > AC \Rightarrow AD + CF > \frac{3}{2}AC.$$

Chứng minh tương tự có: $AD + BE > \dfrac{3}{2}AB$, $BE + CF > \dfrac{3}{2}BC$. Cộng các bất đẳng thức trên ta có

$$AD + BE + CF > \frac{3}{4}(AB + BC + AC). \quad (1)$$

Trên tia đối của tia $DA$ lấy điểm $I$ sao cho $AD = DI$. Ta có $\triangle ADB = \triangle IDC$ (c.g.c) nên $AB = CI$. Xét $\triangle ACI$, theo bất đẳng thức tam giác có: $AI < AC + CI = AC + AB \Rightarrow AD < \dfrac{1}{2}(AB + AC)$.

Chứng minh tương tự có: $BE < \dfrac{1}{2}(AB + BC)$, $CF < \dfrac{1}{2}(AC + BC)$. Cộng các bất đẳng thức trên ta suy ra

$$AD + BE + CF < AB + BC + AC. \quad (2)$$

Từ (1) và (2) suy ra $\dfrac{3}{4}(AB + BC + AC) < AD + BE + CF < AB + BC + AC$.

**Nhận xét.** Để chứng minh bài toán trên ta đã sử dụng tính chất ba đường trung tuyến của tam giác và vẽ thêm trung điểm của đoạn thẳng. Từ bài toán 2 ta có bài toán 3.

**Bài toán 3.** *Cho $\triangle ABC$ với $AB \ge AC$. Gọi $AD, AM$ theo thứ tự là đường phân giác trong, đường trung tuyến của $\triangle ABC$. Chứng minh rằng*

$$\frac{AB + AC - BC}{2} < AD \le AM < \frac{AB + AC}{2}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-03-bdt-tam-giac-b3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 cho hai trường hợp góc ACB">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.**
- Trên tia đối của tia $MA$ lấy điểm $E$ sao cho $ME = AM$. Ta có $\triangle AMC = \triangle EMB$ (c.g.c) $\Rightarrow AC = BE$. Từ đó $2AM = AE < AB + BE = AB + AC \Rightarrow AM < \dfrac{AB + AC}{2}$ (1).
- Xét $\triangle ABD$ và $\triangle ACD$ có: $AB < AD + BD$, $AC < AD + DC$. Cộng theo từng vế hai BĐT trên được:

$$AB + AC < 2AD + BC \Rightarrow \frac{AB + AC - BC}{2} < AD. \quad (2)$$

*Lưu ý:* Chứng minh này vẫn đúng với $D$ là điểm bất kì thuộc đoạn thẳng $BC$.
- Dựng $AH \perp BC$, $H$ thuộc $BC$. Với $AB = AC$ thì $AM = AD$; với $AB > AC$ thì $BH > CH \Rightarrow BM < BH \Rightarrow M$ thuộc đoạn thẳng $BH$. Mặt khác $\widehat{ADB} > \widehat{ADC} \Rightarrow \widehat{ADB}$ tù $\Rightarrow D$ thuộc đoạn thẳng $BH$. Lấy điểm $P$ thuộc cạnh $AB$ sao cho $AP = AC$, nên $P$ nằm giữa $A$ và $B$. $\triangle ADP = \triangle ADC$ (c.g.c) $\Rightarrow DP = DC$, $\widehat{APD} = \widehat{ACD}$.
  + Nếu $\widehat{ACB} \le 90^\circ$ thì $\widehat{APD} = \widehat{ACB} \le 90^\circ \Rightarrow \widehat{BPD} \ge 90^\circ > \widehat{ACB} > \widehat{PBD} \Rightarrow BD > PD = CD \Rightarrow BM < BD \Rightarrow MH > DH \Rightarrow AM > AD$.
  + Nếu $\widehat{ACB} > 90^\circ$ thì $\widehat{BPD} = \widehat{ACH} > \widehat{ADC} > \widehat{ABC} \Rightarrow BD > PD = CD \Rightarrow BM < BD \Rightarrow MH > DH \Rightarrow AM > AD$.

Vậy trong mọi trường hợp ta đều có $AD \le AM$ (3). Từ (1), (2) và (3) ta suy ra điều cần chứng minh.

**Nhận xét.** Bất đẳng thức $\dfrac{AB + AC - BC}{2} < AD$ luôn đúng với điểm $D$ bất kì thuộc cạnh $BC$. Để chứng minh $AD \le AM$ phải xét hai trường hợp $\widehat{ACB} \le 90^\circ$ và $\widehat{ACB} > 90^\circ$, đồng thời dựa vào mối quan hệ giữa hình chiếu và đường xiên, mối quan hệ giữa cạnh và góc trong tam giác.

## Dạng 2. Một số bài toán về tam giác cân

**Bài toán 4.** *Cho $\triangle ABC$ cân tại $A$. Trên cạnh $AB$ lấy điểm $E$, trên cạnh $AC$ lấy điểm $F$ sao cho $AE = AF$. Chứng minh rằng $BC + EF < 2BF$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-04-bdt-tam-giac-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $CB$ lấy điểm $K$ sao cho $CK = EF$. Khi đó $BC + EF = BC + CK = BK$ (1). Ta có $\widehat{AEF} = \widehat{ACB} = \dfrac{180^\circ - \widehat{A}}{2}$, suy ra $\widehat{BEF} = \widehat{FCK}$. Xét $\triangle BEF$ và $\triangle FCK$ có $EF = CK$, $BE = CF$, $\widehat{BEF} = \widehat{FCK}$. Do đó $\triangle BEF = \triangle FCK$ (c.g.c), suy ra $BF = FK$ (2). Xét $\triangle BFK$ ta có $BK < BF + FK$ (3). Từ (1), (2), (3) suy ra $BC + EF = BK < BF + FK = 2BF$. Vậy $BC + EF < 2BF$.

**Nhận xét.** Để chứng minh $BC + EF < 2BF$ ta phải ghép tổng của 2 đoạn thẳng $BC + EF$ thành một đoạn thẳng bằng cách vẽ thêm hình. Khi đó bài toán chỉ còn việc so sánh độ dài đoạn thẳng $BK$ và $2BF$. Tương tự bài toán 4 ta có bài toán 5.

**Bài toán 5.** *Cho $\triangle ABC$ cân tại $A$. Lấy điểm $D$ (khác $A$) sao cho $AD \parallel BC$. Chứng minh rằng: $DB + DC > AB + AC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-05-bdt-tam-giac-b5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** Dựng điểm $E$ sao cho $AD$ là trung trực của $CE$. Ta có: $\widehat{DAC} = \widehat{DAE} = \widehat{ACB} = \widehat{ABC}$. Suy ra $\widehat{CAE} = \widehat{ACB} + \widehat{ABC}$. Do đó $\widehat{CAE} + \widehat{CAB} = \widehat{ACB} + \widehat{ABC} + \widehat{CAB} = 180^\circ$. Suy ra $B, A, E$ thẳng hàng, $DE = DC$, $AC = AE$. Xét $\triangle BDE$ có $DB + DC = DB + DE > BE \Rightarrow DB + DC > AB + AE = AB + AC$.

**Nhận xét.** Để chứng minh $DB + DC > AB + AC$, mà $AB = AC$, nên ta ghép tổng của hai đoạn thẳng $AB$ và $AC$ thành độ dài đoạn thẳng $BE$ bằng cách lấy điểm $E$ sao cho $AD$ là trung trực của $CE$ và chứng tỏ ba điểm $B, A, E$ thẳng hàng.

**Bài toán 6.** *Cho $\triangle ABC$ cân tại $A$, $\widehat{BAC} < 90^\circ$. Lấy các điểm $E, F$ (khác $B, C$) trên đường thẳng $BC$ sao cho $\widehat{BAC} = \widehat{EAF}$. Chứng minh rằng $AE + AF > AB + AC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-06-bdt-tam-giac-b6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6">
<figcaption>Hình vẽ Bài toán 6.</figcaption>
</figure>

**Lời giải.** Hạ $AH \perp BC$ ($H \in BC$) thì $HB = HC$. Nếu $E, F$ đều nằm ngoài đoạn thẳng $BC$ thì $\widehat{EAF} > \widehat{BAC}$, trái giả thiết. Nếu $E, F$ cùng thuộc đoạn thẳng $BC$ thì $\widehat{EAF} < \widehat{BAC}$, trái giả thiết. Vậy trong hai điểm $E$ và $F$ có một điểm thuộc đoạn thẳng $BC$ và một điểm nằm ngoài đoạn thẳng $BC$. Giả sử $E$ thuộc đoạn thẳng $BC$ (với $E$ gần $B$ hơn gần $C$), $F$ nằm ngoài đoạn thẳng $BC$. Lấy điểm $P$ thuộc cạnh $BC$ sao cho $HE = HP$. Khi đó $AC$ là tia phân giác $\widehat{PAF}$. Gọi $M$ là trung điểm $PF$. Xét $\triangle APF$ có $AC$ là tia phân giác $\widehat{PAF}$, $AM$ là đường trung tuyến. Theo bài toán 3 ta có

$$AB + AC = 2AC \le 2AM < AP + AF = AE + AF.$$

Vậy $AE + AF > AB + AC$.

**Nhận xét.** Để giải bài toán trên ta phải xét các trường hợp với vai trò của điểm $E$ và $F$ như nhau. Trong bài toán trên có sử dụng kết quả của bài toán 3 là trong một tam giác với đường phân giác và đường trung tuyến cùng xuất phát từ một đỉnh thì độ dài đường phân giác không vượt quá độ dài đường trung tuyến.

**Bài toán 7.** *Cho $\triangle ABC$ cân tại $A$. Lấy điểm $M$ thuộc cạnh $AB$ (khác $A, B$).*
a) *Trên tia đối của tia $CA$ lấy điểm $N$ sao cho $CN = BM$. Chứng minh chu vi $\triangle AMN$ lớn hơn chu vi $\triangle ABC$.*
b) *Dựng đường thẳng $BP \parallel CM$ cắt tia $AC$ tại $P$. Chứng minh chu vi $\triangle AMP$ lớn hơn chu vi $\triangle ABC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-07-bdt-tam-giac-b7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.**
a) Dựng $MH \perp BC$, $NK \perp BC$, $H$ thuộc cạnh $BC$, $K$ thuộc tia đối của tia $CB$, $MN$ cắt $BC$ tại $E$. Từ $\triangle MBH = \triangle NCK \Rightarrow BH = CK \Rightarrow BC = HK$. Mặt khác $MN = ME + EN > HE + EK \Rightarrow MN > HK = BC$. Từ đó

$$AM + AN + MN = AB - BM + AC + CN + MN \Rightarrow AM + AN + MN > AB + AC + BC.$$

Vậy chu vi $\triangle AMN$ lớn hơn chu vi $\triangle ABC$.

b) Dựng $\triangle CSP$ với $CS \parallel AB$, $SP \parallel BC$, thì $\triangle CSP$ cân tại $C \Rightarrow CS = CP$ và $BP$ cắt đoạn thẳng $CS$ tại $Q$. Do $CM \parallel BQ$, $BM \parallel CQ$ nên $BM = CQ < CS = CP \Rightarrow CN < CP \Rightarrow MN < MP$. Từ đó $AM + MP + PA > AM + MN + AN$. Kết hợp với phần a) suy ra $AM + MP + PA > AB + BC + AC$. Vậy chu vi $\triangle AMP$ lớn hơn chu vi $\triangle ABC$.

**Nhận xét.** Trong bài toán trên cần chứng minh chu vi $\triangle AMP$ và chu vi $\triangle AMN$ lớn hơn chu vi $\triangle ABC$. Để chứng minh phần b) dựa vào đề bài cho tam giác cân ta vẽ thêm hình phụ là $\triangle CSP$ cân.

**Bài toán 8.** *Cho $\triangle ABC$ đều và điểm $M$ bất kì. Chứng minh trong ba đoạn thẳng $MA, MB, MC$ mỗi đoạn thẳng không lớn hơn tổng của hai đoạn thẳng kia.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-08-bdt-tam-giac-b8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** Ta chứng minh $MA + MB \ge MC$ (tương tự: $MA + MC \ge MB$, $MB + MC \ge MA$). Xét các trường hợp:

a) *Điểm $M$ thuộc nửa mặt phẳng không chứa $C$ bờ $AB$.* Trên nửa mặt phẳng chứa $A$ bờ $BC$ vẽ tia $Bx$ sao cho $\widehat{ABM} = \widehat{CBx}$. Trên tia $Bx$ lấy điểm $N$ sao cho $BM = BN$. Vì $\triangle BCN = \triangle BAM$ (c.g.c) nên $NC = MA$ (1). Do $\triangle BMN$ cân tại $B$ và $\widehat{MBN} = 60^\circ$, suy ra $\triangle BMN$ đều $\Rightarrow BM = BN = MN$. Với ba điểm $C, M, N$, ta có $MN + NC \ge MC \Rightarrow MA + MB \ge MC$.

b) *Điểm $M$ thuộc nửa mặt phẳng chứa điểm $C$ có bờ $AB$.* Trên nửa mặt phẳng không chứa điểm $A$ bờ $BC$ vẽ tia $Bx$ sao cho $\widehat{CBx} = \widehat{ABM}$, trên tia $Bx$ lấy điểm $N$ sao cho $BM = BN$. Vì $\triangle BMA = \triangle BNC$ (c.g.c) nên $MA = CN$. $\triangle BMN$ cân tại $B$ và $\widehat{MBN} = 60^\circ$ nên $\triangle BMN$ đều $\Rightarrow BM = BN = MN$. Với ba điểm $C, M, N$ thì $MN + NC \ge MC \Rightarrow MA + MB \ge MC$.

c) *Điểm $M$ thuộc đường thẳng $AB$.*
- Với điểm $M$ thuộc cạnh $AB$, ta có $\widehat{AMC} + \widehat{BMC} = 180^\circ \Rightarrow \widehat{AMC} \ge 90^\circ$ hoặc $\widehat{BMC} \ge 90^\circ$. Nếu $\widehat{BMC} \ge 90^\circ$, xét $\triangle BMC$ có $BC > MC \Rightarrow AB > MC \Rightarrow MA + MB > MC$.
- Với điểm $M$ thuộc tia đối của tia $BA$ (hoặc tia đối của tia $AB$), ta có $MA + MB > MB + BC > MC \Rightarrow MA + MB > MC$.
- Với điểm $M$ trùng $A$ hoặc $B$ thì $MA + MB = MC$.

*Kết luận:* Trong mọi trường hợp ta có $MA + MB \ge MC$.

**Nhận xét.** Do vị trí của điểm $M$ bất kì cho nên ta phải xét 3 trường hợp trong đó trường hợp 3 lại chia ra thành 3 trường hợp. Trong quá trình giải bài học sinh ít khi xét đủ các trường hợp. Khi giải trường hợp a, b thì theo đề bài cho tam giác đều nên ta tạo thêm hình bằng cách vẽ thêm tam giác đều. Trong BĐT trên, dấu bằng xảy ra khi tam giác suy biến thành ba điểm thẳng hàng.

## Dạng 3. Một số bài toán cực trị

**Bài toán 9.** *Cho hai điểm $A$ và $B$ cùng nằm trên một nửa mặt phẳng bờ là đường thẳng $d$. Hãy tìm trên $d$ điểm $M$ sao cho $MA + MB$ nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-09-bdt-tam-giac-b9.svg' | relative_url }}" alt="Hình vẽ Bài toán 9">
<figcaption>Hình vẽ Bài toán 9.</figcaption>
</figure>

**Lời giải.** Gọi $B'$ là điểm đối xứng với $B$ qua đường thẳng $d$, $N$ là giao điểm của $AB'$ với $d$. Gọi $M$ là điểm bất kì thuộc $d$. Do $B$ và $B'$ đối xứng qua $d$ nên ta có $MB = MB'$, $NB = NB'$. Suy ra

$$MA + MB = MA + MB' \ge AB' \Rightarrow MA + MB \ge NA + NB' = NA + NB.$$

Dấu bằng xảy ra $\Leftrightarrow M$ trùng với $N$. Vậy $MA + MB$ nhỏ nhất khi $M$ trùng với $N$.

**Nhận xét.** Trong trường hợp tam giác suy biến: Với ba điểm $A, B, C$ bất kì ta có các bất đẳng thức $AB + AC \ge BC$, $AB + BC \ge AC$, $AC + BC \ge AB$. Dấu bằng xảy ra khi ba điểm $A, B, C$ thẳng hàng. Trong bài toán trên sử dụng phép đối xứng trục để biến đổi tổng $NA + NB$ thành độ dài đoạn thẳng $AB'$. Nếu lấy điểm $A'$ đối xứng với $A$ qua $d$ thì tìm được điểm $N_1$ trùng với điểm $N$ thoả mãn bài toán. Từ bài toán 9 ta có bài toán 10.

**Bài toán 10.** *Cho $\widehat{xOy} < 90^\circ$ và điểm $M$ cho trước nằm trong góc đó. Tìm trên tia $Ox$ điểm $A$, trên tia $Oy$ điểm $B$ sao cho chu vi $\triangle MAB$ nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-10-bdt-tam-giac-b10.svg' | relative_url }}" alt="Hình vẽ Bài toán 10">
<figcaption>Hình vẽ Bài toán 10.</figcaption>
</figure>

**Lời giải.** Gọi $M_1$ và $M_2$ lần lượt là điểm đối xứng với $M$ qua $Ox$ và $Oy$, $I$ và $J$ thứ tự là giao điểm của $M_1M_2$ với $Ox$ và $Oy$. Khi đó với điểm $A$ bất kì trên tia $Ox$, điểm $B$ bất kì trên tia $Oy$ có $MA = M_1A$, $MB = M_2B$. Từ đó:

$$\text{chu vi } \triangle MAB = MA + AB + MB = M_1A + AB + M_2B \ge M_1M_2.$$

Dấu bằng xảy ra khi $M_1, A, B, M_2$ thẳng hàng. Do đó chu vi $\triangle MAB$ bé nhất bằng $M_1M_2$ khi và chỉ khi $A$ trùng $I$ và $B$ trùng $J$.

**Nhận xét.** Bài toán trên sử dụng phép đối xứng trục và lấy điểm $M$ đối xứng qua hai trục $Ox, Oy$. Với bốn điểm $M_1, A, B, M_2$ luôn có $M_1A + AB + M_2B \ge M_1M_2$.

**Bài toán 11.**
a) *Cho $\triangle ABC$ nhọn, kẻ đường cao $AH$. Gọi $E$ và $F$ lần lượt là các điểm đối xứng của $H$ qua các cạnh $AB, AC$. Gọi $M$ và $N$ lần lượt là giao điểm của $EF$ với $AB$ và $AC$. Chứng minh: $MC \perp AB$, $NB \perp AC$.*
b) *Cho $\triangle ABC$ nhọn. Hãy tìm trên cạnh $BC, CA, AB$ các điểm $M, N, P$ tương ứng sao cho chu vi $\triangle MNP$ nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/figures/hinh-11-bdt-tam-giac-b11.svg' | relative_url }}" alt="Hình vẽ Bài toán 11">
<figcaption>Hình vẽ Bài toán 11.</figcaption>
</figure>

**Lời giải.**
a) Xét $\triangle HMN$ có $E$ và $F$ đối xứng với $H$ qua $AB$ và $AC$, nên $AB$ và $AC$ là các phân giác ngoài của $\widehat{HMN}$ và $\widehat{HNM}$, chúng cắt nhau tại $A$. Suy ra $HA$ là phân giác trong của $\widehat{MHN}$. Mà $AH \perp BC$ nên $BC$ là phân giác ngoài của $\widehat{MHN}$. Khi đó $BC$ và $AC$ là hai phân giác ngoài $\widehat{MHN}$ và $\widehat{HNM}$ của $\triangle HMN$. Mà $BC$ cắt $AC$ tại $C$, suy ra $MC$ là phân giác trong $\widehat{HMN}$. Khi đó $MC$ và $AB$ là phân giác trong và phân giác ngoài của góc $\widehat{HMN}$ của $\triangle HMN$. Do đó $MC \perp AB$. Chứng minh tương tự ta có $NB \perp AC$.

b) Lấy điểm $M$ bất kì thuộc cạnh $BC$, điểm $N$ bất kì thuộc cạnh $AC$, điểm $P$ bất kì thuộc cạnh $AB$. Gọi $M_1, M_2$ là các điểm đối xứng của $M$ qua $AB$ và $AC$. Ta có $MP = M_1P$, $MN = M_2N$. Suy ra:

$$\text{chu vi } \triangle MNP = MP + PN + MN = M_1P + PN + M_2N \ge M_1M_2. \quad (1)$$

Gọi $H$ là chân đường cao kẻ từ $A$ tới $BC$, $H_1, H_2$ lần lượt là các điểm đối xứng của $H$ qua $AB$ và $AC$. Gọi $K$ và $I$ lần lượt là giao điểm của $H_1H_2$ với $AB$ và $AC$. Theo phần a) ta có $K, I$ thứ tự là chân các đường cao kẻ từ $C$ và $B$ tới $AB$ và $AC$. Suy ra

$$\text{chu vi } \triangle KHI = KH + HI + IK = H_1K + KI + IH_2 = H_1H_2. \quad (2)$$

Xét $\triangle M_1AM_2$ và $\triangle H_1AH_2$ có $\widehat{M_1AM_2} = \widehat{H_1AH_2} = 2\widehat{BAC}$ và $AM_1 = AM = AM_2$, $AH_1 = AH = AH_2$. Vì $AM \ge AH$ nên $AM_1 \ge AH_1$, suy ra $M_1M_2 \ge H_1H_2$ (3). Từ (1), (2) và (3) suy ra chu vi $\triangle MNP \ge \text{chu vi } \triangle KHI$. Vậy chu vi $\triangle MNP$ bé nhất khi và chỉ khi $M, N, P$ là chân 3 đường cao của $\triangle ABC$ kẻ từ các đỉnh $A, B, C$ tương ứng.

## Các bài tập đề nghị

**Bài toán 12.** Cho tam giác $ABC$ có các đường trung tuyến $AD$ và $BE$ cắt nhau tại $G$. Chứng minh rằng nếu $\widehat{AGB} \le 90^\circ$ thì $AC + BC > 3AB$.

**Bài toán 13.** Cho tam giác $ABC$ có $\widehat{BAC} > 90^\circ$ và độ dài ba cạnh là ba số chẵn liên tiếp. Tính độ dài ba cạnh của tam giác đó.

**Bài toán 14.** Cho $\triangle ABC$ có $AC > AB$, các đường cao $BH$ và $CK$.
a) Chứng minh $CK > BH$.
b) So sánh $BH + AC$ và $AB + CK$.

**Bài toán 15.** Trong mặt phẳng cho bốn điểm, trong đó không có hai điểm nào mà khoảng cách giữa hai điểm này nhỏ hơn $\sqrt{2}\text{ cm}$. Chứng minh rằng trong bốn điểm đó tồn tại hai điểm có khoảng cách lớn hơn hoặc bằng $2\text{ cm}$.

**Bài toán 16.** Cho hình vuông $ABCD$ cạnh $a$. Trên cạnh $BC$ và $CD$ có hai điểm $M$ và $N$ di động tương ứng sao cho $\widehat{MAN} = 45^\circ$. Xác định vị trí điểm $M$ và $N$ sao cho độ dài đoạn $MN$: a) nhỏ nhất; b) lớn nhất.

**Bài toán 17.** Cho $\widehat{xOy} = 80^\circ$, hai điểm $A, B$ cho trước nằm trong $\widehat{xOy}$ thoả mãn $OA = 6\text{ cm}$, $OB = 11\text{ cm}$, $\widehat{xOA} = 15^\circ$, $\widehat{yOB} = 25^\circ$. Trên tia $Ox$ lấy điểm $M$, trên tia $Oy$ lấy điểm $N$. Tìm giá trị nhỏ nhất của biểu thức $P = AM + MN + NB$.

**Bài toán 18.** Cho đa giác lồi $n$ cạnh ($n \ge 4$), trong đó có tất cả các đường chéo bằng nhau. Tìm giá trị lớn nhất của $n$.

**Bài toán 19.** Trên đường thẳng $a$ cho bốn điểm phân biệt theo thứ tự $A, B, C, D$. Gọi $E$ là điểm bất kì nằm ngoài đường thẳng $a$. Chứng minh rằng: $AE + DE + |AB - CD| > BE + CE$.
