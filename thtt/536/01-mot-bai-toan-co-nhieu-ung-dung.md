---
layout: thtt_article
title: "Một bài toán có nhiều ứng dụng"
slug: "01-mot-bai-toan-co-nhieu-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Dũng (GV THCS Lương Sơn, Bình Thuận)"
issue: 536
month: 2
year: 2022
magazine_pages: "1–4, 20"
pages: "1–4, 20"
lang: vi
permalink: /thtt/536/01-mot-bai-toan-co-nhieu-ung-dung/
---

Trong hình học có những bài toán tuy đơn giản nhưng lại có nhiều ứng dụng lớn trong việc giải các bài toán khác. Trong chuyên mục này tác giả trình bày một bài toán như vậy.

**Bài toán.** *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. $I$ là điểm nằm trong tam giác $ABC$, đường tròn đường kính $AI$ cắt $AB, AC, (O)$ lần lượt tại $E, F, M$ ($M$ khác $A$). Khi đó $\triangle BEM \sim \triangle CFM$.*

Thật vậy, ta có: $\widehat{MEA} = \widehat{MFA}$, suy ra:

$$\widehat{MEB} = \widehat{MFC}.$$

Kết hợp $\widehat{MBA} = \widehat{MCA}$ suy ra $\triangle BEM \sim \triangle CFM$ (g.g).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-1.svg' | relative_url }}" alt="Hình minh họa bài toán mở đầu với tam giác ABC và đường tròn đường kính AI">
  <figcaption>Hình 1 — Cấu hình cơ bản: $\triangle BEM \sim \triangle CFM$.</figcaption>
</figure>

Sử dụng kết quả này chúng ta có thể giải quyết được khá nhiều các bài toán hình học có cùng cấu hình.

---

### Bài 1

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ và $AB < AC$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Đường thẳng $AI$ cắt đường tròn $(O)$ tại điểm thứ hai $M$ ($M$ khác $A$). Gọi $D, E$ và $F$ lần lượt là các hình chiếu vuông góc của điểm $I$ trên các đường thẳng $BC, CA$ và $AB$. Đường tròn ngoại tiếp tam giác $AEF$ cắt đường tròn $(O)$ tại điểm thứ hai $P$ ($P$ khác $A$).*

a) *Chứng minh rằng ba điểm $P, M, D$ thẳng hàng.*  
b) *Gọi $H$ là giao điểm của đường thẳng $IP$ và đường thẳng $EF$. Chứng minh rằng đường thẳng $HD$ song song với đường thẳng $AM$.*

*(Thi vào lớp 10 chuyên Tin TP. Hà Nội, năm 2021)*

**Lời giải.**

a) Theo kết quả bài toán trên, ta có $\triangle BFP \sim \triangle CEP$ nên $\dfrac{PB}{PC} = \dfrac{BF}{CE}$.

Mặt khác để ý $BF = BD$, $CE = CD$ (tính chất hai tiếp tuyến cắt nhau), nên ta có $\dfrac{PB}{PC} = \dfrac{BF}{CE} = \dfrac{BD}{CD}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-2.svg' | relative_url }}" alt="Hình minh họa Bài 1 câu a">
  <figcaption>Hình 2 — Bài 1: chứng minh $P, M, D$ thẳng hàng.</figcaption>
</figure>

Do đó $PD$ là tia phân giác của $\widehat{BPC}$ nên đường thẳng $PD$ đi qua điểm chính giữa cung $BC$ không chứa $A$ của $(O)$. Theo giả thiết $AM$ là tia phân giác của $\widehat{BAC}$ nên $M$ là điểm chính giữa của cung $BC$ không chứa $A$ của $(O)$.

Vậy đường thẳng $PD$ đi qua $M$ hay ba điểm $P, M, D$ thẳng hàng.

b) **Cách 1.** Ta có: $\triangle BFP \sim \triangle CEP$ nên $\dfrac{PF}{PB} = \dfrac{PE}{PC}$. Để ý $\widehat{EPF} = \widehat{EAF} = \widehat{CAB} = \widehat{CPB}$, do đó $\triangle PEF \sim \triangle PCB$ (c.g.c).

Vì $IE = IF$ nên $PI$ là tia phân giác $\widehat{EPF}$. Mặt khác $PD$ là tia phân giác của $\widehat{BPC}$ nên suy ra $\triangle PFH \sim \triangle PBD$, ta cũng có $\triangle PIF \sim \triangle PMB$ (g.g).

Do đó $\dfrac{PH}{PD} = \dfrac{PF}{PB} = \dfrac{PI}{PM}$ hay $\dfrac{PH}{PI} = \dfrac{PD}{PM}$. Vậy $HD \parallel AM$.

**Cách 2.** Vì $PH$ là tia phân giác của $\widehat{EPF}$ nên ta có $\dfrac{HF}{HE} = \dfrac{PF}{PE} = \dfrac{BF}{CE}$. Mặt khác vì $AF = AE$ nên $\widehat{AFE} = \widehat{AEF}$, suy ra $\widehat{BFH} = \widehat{CEH}$.

Do đó $\triangle BFH \sim \triangle CEH$ (c.g.c) suy ra:

$$\widehat{BHF} = \widehat{CHE}, \qquad \frac{BH}{CH} = \frac{BF}{CE}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-3.svg' | relative_url }}" alt="Hình minh họa Bài 1 câu b cách 2 và cách 3">
  <figcaption>Hình 3 — Bài 1 câu b (Cách 2 và Cách 3).</figcaption>
</figure>

Tia $PD$ là phân giác của $\widehat{BPC}$ nên $\dfrac{DB}{DC} = \dfrac{PB}{PC} = \dfrac{BF}{CE}$. Do đó $\dfrac{DB}{DC} = \dfrac{BH}{CH}$. Suy ra $HD$ là tia phân giác của $\widehat{BHC}$ hay $\widehat{BHD} = \widehat{CHD}$.

Kết hợp $\widehat{BHF} = \widehat{CHE}$, suy ra $\widehat{DHF} = 90^\circ$ hay $DH \perp EF$ mà $AI \perp EF$ nên $DH \parallel AI$. Vậy $DH \parallel AM$.

**Cách 3.** Giả sử tia $DH$ cắt đường thẳng $AB$ tại $K$. Theo cách 1, ta có $\triangle PFH \sim \triangle PBD$, suy ra:

$$\widehat{FPH} = \widehat{BPD}, \qquad \frac{PH}{PD} = \frac{PF}{PB}.$$

Do đó $\widehat{DPH} = \widehat{BPF}$, $\dfrac{PH}{PD} = \dfrac{PF}{PB}$. Vậy $\triangle PHD \sim \triangle PFB$ (c.g.c).

Ta có $\widehat{PBK} = \widehat{PBF} = \widehat{PDH} = \widehat{PDK}$ hay tứ giác $BPKD$ nội tiếp, suy ra:

$$\widehat{BKD} = \widehat{BPD} = \widehat{BPM} = \widehat{BAM}.$$

Do đó ta có: $DK \parallel AM$ hay $DH \parallel AM$.

*Nhận xét.* Từ cách 3, ta có:

$$\widehat{FKH} = \widehat{BKD} = \widehat{BAM} = \widehat{FPI} = \widehat{FPH}.$$

Do đó tứ giác $PKHF$ là tứ giác nội tiếp, do $HK \perp HF$ nên $PK \perp PF$.

---

### Bài 2

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và có đường tròn nội tiếp $(I)$ tiếp xúc cạnh $BC$ tại $D$. Đường tròn đường kính $AI$ cắt đường tròn $(O)$ lần nữa tại $M$, cắt đường thẳng qua $A$ song song với cạnh $BC$ tại $N$. Chứng minh rằng đường thẳng $OM$ chia đôi đoạn thẳng $DN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-4.svg' | relative_url }}" alt="Hình minh họa Bài 2">
  <figcaption>Hình 4 — Bài 2: đường thẳng $OM$ đi qua trung điểm $J$ của $DN$.</figcaption>
</figure>

Gọi $E, F$ lần lượt là tiếp điểm của $(I)$ với $AC, AB$; $H, K$ lần lượt là trung điểm của cung $\wideparen{BC}$ và $\wideparen{BAC}$. Dễ thấy các điểm $A, I, H$ thẳng hàng và $H, O, K$ thẳng hàng.

Ta có $ID \perp BC$, $IN \perp AN$ ($N$ thuộc đường tròn đường kính $AI$) và $AN \parallel BC$ nên ba điểm $D, I, N$ thẳng hàng.

Theo bài toán 1, ta có ba điểm $M, D, H$ thẳng hàng.

Vì bốn điểm $A, M, I, N$ cùng thuộc đường tròn đường kính $AI$ nên $\widehat{AMN} = \widehat{AIN}$.

Do $IN \parallel HK$ (vì cùng vuông góc với $BC$) nên $\widehat{AIN} = \widehat{AHK} = \widehat{AMK}$. Suy ra $\widehat{AMN} = \widehat{AMK}$ hay ba điểm $M, N, K$ thẳng hàng.

Gọi giao điểm của $OM$ và $DN$ là $J$, vì $DN \parallel HK$ nên theo hệ quả định lí Thales ta có:

$$\frac{JD}{OH} = \frac{MJ}{MO} = \frac{JN}{OK}.$$

Mà $OH = OK$ nên $JD = JN$ hay $OM$ đi qua trung điểm đoạn thẳng $DN$.

---

### Bài 3

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và có đường tròn nội tiếp $(I)$ tiếp xúc cạnh $BC$ tại $D$, $H$ là hình chiếu của $A$ trên $BC$. Đường tròn đường kính $AI$ cắt đường tròn $(O)$ tại điểm $M$ ($M$ khác $A$), và cắt $AH$ tại $N$. Chứng minh rằng $M, N, D$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-5.svg' | relative_url }}" alt="Hình minh họa Bài 3">
  <figcaption>Hình 5 — Bài 3: chứng minh $M, N, D$ thẳng hàng.</figcaption>
</figure>

Gọi $E, F$ lần lượt là giao điểm của đường tròn đường kính $AI$ với $AC$ và $AB$. Giả sử $AI$ cắt đường tròn $(O)$ tại điểm thứ hai là $K$.

Theo bài toán 1, ta có ba điểm $M, D, K$ thẳng hàng.

Tiếp theo ta sẽ chứng minh $N$ thuộc đường thẳng đi qua ba điểm $M, D, K$. Thật vậy, giả sử đường thẳng $MK$ cắt đường thẳng $AH$ tại $N'$. Ta có: $\widehat{MEI} = \widehat{MAI} = \widehat{MAK}$.

Mà

$$\widehat{MAK} = \frac{1}{2}\operatorname{sđ}\wideparen{MK} = \frac{1}{2}\left(\operatorname{sđ}\wideparen{MB} + \operatorname{sđ}\wideparen{BK}\right) = \frac{1}{2}\left(\operatorname{sđ}\wideparen{MB} + \operatorname{sđ}\wideparen{KC}\right) = \widehat{MBD} = \widehat{N'DH},$$

do đó ta có $\widehat{MEI} = \widehat{N'DH}$. Chú ý rằng:

$$\widehat{MEI} + \widehat{MEA} = 90^\circ, \qquad \widehat{HN'D} + \widehat{N'DH} = 90^\circ,$$

vậy ta có $\widehat{MEA} = \widehat{HN'D}$ hay $\widehat{MEA} = \widehat{MN'A}$. Suy ra $N'$ thuộc đường tròn đường kính $AI$. Do đó $N \equiv N'$ hay ba điểm $M, N, D$ thẳng hàng.

---

### Bài 4

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Một đường tròn qua $A, O$ cắt $AB, AC$ lần lượt tại $P, Q$. Chứng minh rằng trực tâm tam giác $PQO$ nằm trên $BC$.*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, điểm $M$ là điểm bất kì thuộc đường tròn sao cho $M$ không trùng với các đỉnh của tam giác. Gọi $A_1, B_1, C_1$ lần lượt là các điểm đối xứng với $M$ qua các đường thẳng $BC, CA, AB$. Khi đó ba điểm $A_1, B_1, C_1$ và trực tâm $H$ của tam giác $ABC$ cùng nằm trên một đường thẳng (Đường thẳng này là đường thẳng Steiner của điểm $M$ đối với tam giác $ABC$).*

*(Bạn đọc tự chứng minh Bổ đề này).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-6.svg' | relative_url }}" alt="Hình minh họa Bổ đề đường thẳng Steiner">
  <figcaption>Hình 6 — Đường thẳng Steiner của điểm $M$ đối với $\triangle ABC$.</figcaption>
</figure>

Quay trở lại bài toán, gọi $(K)$ là đường tròn đi qua hai điểm $A, O$. Giả sử $(K)$ cắt $(O)$ tại điểm thứ hai là $M$.

Ta có $\widehat{MPA} = \widehat{MOA} = 2\widehat{MBA}$. Suy ra $\widehat{MBP} = \widehat{PMB}$ hay $PM = PB$.

Theo bài toán đầu tiên ta có $\triangle PBM \sim \triangle QCM$ do đó $\triangle QCM$ cân tại $Q$.

Chú ý $OM = OB$ và $OM = OC$ do đó $OP$ và $OQ$ là đường trung trực của $MB, MC$.

Áp dụng bổ đề trên cho tam giác $OPQ$ nội tiếp đường tròn $(K)$ và $M$ là điểm thuộc đường tròn $(K)$, từ đó suy ra trực tâm $H$ của tam giác $OPQ$ nằm trên $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-7.svg' | relative_url }}" alt="Hình minh họa Bài 4">
  <figcaption>Hình 7 — Bài 4: trực tâm $H$ của $\triangle OPQ$ nằm trên $BC$.</figcaption>
</figure>

---

### Bài 5

*Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$. Gọi $I$ là trung điểm của $BC$ và $H$ là trực tâm tam giác $ABC$; $BH, CH$ cắt $CA, AB$ tương ứng tại $E, F$. Đường tròn đường kính $AH$ cắt $(O)$ tại điểm $T$ ($T$ khác $A$). Chứng minh $TI$ là tia phân giác của góc $\widehat{FTC}$.*

**Lời giải.** Gọi $Tn$ là tia đối của tia $TB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-8.svg' | relative_url }}" alt="Hình minh họa Bài 5">
  <figcaption>Hình 8 — Bài 5: chứng minh $TI$ là phân giác $\widehat{FTC}$.</figcaption>
</figure>

Vì tứ giác $ATBC$ nội tiếp đường tròn $(O)$ nên $\widehat{ATn} = \widehat{ACB}$.

Ta có $\widehat{BEC} = \widehat{BFC} = 90^\circ$ nên bốn điểm $B, F, E, C$ cùng thuộc một đường tròn nên suy ra $\widehat{AFE} = \widehat{ECB} = \widehat{ACB}$. Mà $\widehat{AFE} = \widehat{ATE}$ nên $\widehat{ATn} = \widehat{ATE}$ hay $TA$ là tia phân giác của $\widehat{nTE}$.

Kết hợp $\widehat{AHT} = 90^\circ$ ($T$ thuộc đường tròn đường kính $AH$) nên suy ra $TH$ là tia phân giác của $\widehat{BTE}$. Do đó ta có: $\widehat{BTE} = 2\widehat{HTE} = 2\widehat{HAE} = 2\widehat{EBI}$.

Tam giác $BEC$ vuông tại $E$, có $I$ là trung điểm $BC$ nên $\widehat{EIC} = 2\widehat{EBI}$.

Vậy ta được $\widehat{BTE} = \widehat{EIC}$, nên tứ giác $BTEI$ nội tiếp. Mà $IB = IE$ suy ra $TI$ là tia phân giác của $\widehat{BTE}$. Do đó ba điểm $T, H, I$ thẳng hàng.

Theo bài toán mở đầu ta có $\triangle BFT \sim \triangle CET$, suy ra $\widehat{BTF} = \widehat{CTE}$. Do đó $\widehat{FTH} = \widehat{HTC}$. Vậy ta có $TI$ là tia phân giác của $\widehat{FTC}$.

---

### Bài 6

*Cho tứ giác $ABCD$ thỏa mãn $\widehat{ABC} = \widehat{ADC}$. Trên tia đối của tia $DA$ lấy điểm $P$, trên tia đối của tia $BA$ lấy điểm $Q$ sao cho $\widehat{DCP} = \widehat{BCQ}$. Gọi $O_1, O_2$ lần lượt là tâm của đường tròn ngoại tiếp $\triangle ABD$ và $\triangle APQ$. Giả sử hai đường tròn $(O_1)$ và $(O_2)$ không tiếp xúc nhau, chứng minh rằng đường thẳng $O_1O_2$ đi qua trung điểm đoạn thẳng $AC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-01-9.svg' | relative_url }}" alt="Hình minh họa Bài 6">
  <figcaption>Hình 9 — Bài 6: đường thẳng $O_1O_2$ đi qua trung điểm $AC$.</figcaption>
</figure>

Gọi $N$ là giao điểm thứ hai của $(O_1)$ và $(O_2)$. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $C$ trên hai đường thẳng $AB, AD$. Theo kết quả bài toán ban đầu, ta có $\triangle DNP \sim \triangle BNQ$.

Vì $\widehat{ADC} = \widehat{ABC}$ nên $\widehat{KDC} = \widehat{HBC}$ nên

$$\triangle KDC \sim \triangle HBC \text{ (g.g)}; \qquad \triangle DCP \sim \triangle BCQ \text{ (g.g)}.$$

Ta có: $\dfrac{DN}{BN} = \dfrac{DP}{BQ} = \dfrac{CD}{BC} = \dfrac{KD}{HB}$, kết hợp với $\widehat{KDN} = \widehat{HBN}$, suy ra $\triangle KDN \sim \triangle HBN$ (c.g.c). Do đó ta có $\widehat{KND} = \widehat{HNB}$.

Vì

$$\widehat{KNH} = \widehat{KND} + \widehat{DNH} = \widehat{HNB} + \widehat{DNH} = \widehat{DNB} = \widehat{DAB} = \widehat{KAH},$$

suy ra năm điểm $A, N, K, C, H$ cùng thuộc đường tròn đường kính $AC$.

Do đó $NC \perp NA$, mà $(O_1)$ và $(O_2)$ cắt nhau tại $A, N$ nên $O_1O_2$ vuông góc với $AN$ tại trung điểm của $AN$. Vậy $NC \parallel O_1O_2$ và $O_1O_2$ chứa đường trung bình của tam giác $ANC$. Từ đó ta có điều phải chứng minh.
