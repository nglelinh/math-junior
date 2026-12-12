---
layout: thtt_article
title: "Ứng dụng của một bài toán"
slug: "01-ung-dung-cua-mot-bai-toan"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 558
month: 12
year: 2023
magazine_pages: "1–8"
pages: "1–8"
lang: vi
permalink: /thtt/558/ung-dung-cua-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Khi giải một bài toán, thông thường chúng ta hay gặp những dấu hiệu quen thuộc; từ những dấu hiệu đó hãy cố gắng liên hệ với những bài toán đã giải, những định lý, tính chất đã được chứng minh để giải bài toán đang xét. Sau đây là một bài toán quen thuộc cùng nhiều ứng dụng phong phú của nó.

**Bài toán 1.** *Từ điểm $A$ nằm ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $ADE$ với đường tròn ($B, C$ là các tiếp điểm; $DE$ không đi qua tâm $O$ và $AD < AE$). Gọi $M, N$ lần lượt là trung điểm của $DE, BC$. Chứng minh rằng:*
- a) *$BC$ đối xứng với $BM$ qua đường phân giác của $\widehat{DBE}$; $CB$ đối xứng với $CM$ qua đường phân giác của $\widehat{DCE}$.*
- b) *$DN$ đối xứng với $DE$ qua đường phân giác của $\widehat{BDC}$; $EN$ đối xứng với $ED$ qua đường phân giác của $\widehat{BEC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1: Tiếp tuyến AB, AC và cát tuyến ADE">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Xét trường hợp điểm $O$ nằm bên trong góc $\widehat{BAE}$ (trường hợp còn lại chứng minh tương tự).

a) Ta có $\widehat{ABO} = \widehat{ACO} = \widehat{AMO} = 90^\circ$ suy ra năm điểm $A, B, O, M, C$ cùng thuộc một đường tròn $\Rightarrow \widehat{AMB} = \widehat{ACB} = \widehat{ABC} = \widehat{AMC} = \dfrac{\widehat{BMC} }{2} = \dfrac{\widehat{BOC} }{2} = \widehat{BEC}$. Theo tính chất góc ngoài của tam giác $BME$:
$$\widehat{MBE} = \widehat{AMB} - \widehat{AEB} = \widehat{BEC} - \widehat{AEB} = \frac{1}{2}\operatorname{sđ}\widehat{BC} - \frac{1}{2}\operatorname{sđ}\widehat{BD} = \frac{1}{2}\operatorname{sđ}\widehat{CD} = \widehat{DBC}.$$
Do đó $BC$ đối xứng với $BM$ qua đường phân giác của $\widehat{DBE}$ (tương tự với $CB$ và $CM$). Vì $\widehat{MBE} = \widehat{DBC}$ nên $\triangle BCD \backsim \triangle BEM$ (g.g) $\Rightarrow \dfrac{CD}{ME} = \dfrac{BC}{BE} \Rightarrow \dfrac{CD}{2ME} = \dfrac{BC/2}{BE} \Rightarrow \dfrac{CD}{DE} = \dfrac{BN}{BE} \Rightarrow \triangle CDE \backsim \triangle NBE$ (c.g.c) $\Rightarrow \widehat{DEC} = \widehat{BEN}$, nên $EN$ và $ED$ đối xứng nhau qua phân giác $\widehat{BEC}$.

b) Do $BC, BM$ đối xứng nhau qua phân giác $\widehat{DBE}$ nên $\widehat{DBM} = \widehat{EBC} \Rightarrow \triangle BDM \backsim \triangle BCE$ (g.g) $\Rightarrow \dfrac{BD}{BC} = \dfrac{DM}{CE} \Rightarrow \dfrac{BD}{BN} = \dfrac{DE}{CE} \Rightarrow \triangle DBN \backsim \triangle DEC$ (c.g.c) $\Rightarrow \widehat{BDN} = \widehat{EDC} \Rightarrow DN$ và $DE$ đối xứng nhau qua phân giác $\widehat{BDC}$.

---

**Bài toán 2.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ ($AB < AC$). Tiếp tuyến tại $A$ của đường tròn $(O)$ cắt đường thẳng $BC$ tại điểm $T$. Kẻ $AH \perp OT$ ($H \in OT$), chứng minh rằng $\dfrac{BH}{CH} = \dfrac{AB^2}{AC^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2: Cách 1 Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải (Cách 1).** Kéo dài $AH$ cắt $(O)$ tại điểm thứ hai $D$. Tam giác cân $OAD$ có $OH$ là đường cao nên là đường phân giác $\Rightarrow \triangle OAT = \triangle ODT \Rightarrow \widehat{ODT} = 90^\circ \Rightarrow TD$ là tiếp tuyến của $(O)$. Theo bài toán 1 ta có $\widehat{ACH} = \widehat{BCD}$ và $\widehat{ABH} = \widehat{CBD}$. Suy ra $\triangle CHA \backsim \triangle CDB$ (g.g) $\Rightarrow \dfrac{CD}{CH} = \dfrac{BC}{AC} \quad (1)$ và $\triangle ABH \backsim \triangle CBD$ (g.g) $\Rightarrow \dfrac{BH}{BD} = \dfrac{AB}{BC} \quad (2)$. Mặt khác $\triangle ABT \backsim \triangle CAT$ và $\triangle DBT \backsim \triangle CDT$ kết hợp $DT = AT$ suy ra $\dfrac{AB}{BC} = \dfrac{DB}{CD} \quad (3)$ *(hoặc $\frac{AB}{AC} = \frac{DB}{CD}$)*. Từ (1), (2), (3) suy ra $\dfrac{BH}{CH} = \dfrac{AB}{AC}\cdot\dfrac{BD}{CD} = \dfrac{AB^2}{AC^2}$.

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3: Cách 2 Bài toán 2">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $AT^2 = TB \cdot TC$ và $AT^2 = TH \cdot TO \Rightarrow TB \cdot TC = TH \cdot TO \Rightarrow BHOC$ nội tiếp $\Rightarrow \widehat{THB} = \widehat{OCB} = \widehat{OBC} = \widehat{OHC}$. Từ đó $\triangle THB \backsim \triangle CHO$ (g.g) $\Rightarrow \dfrac{HB}{HC} = \dfrac{TB^2}{CO^2}\cdot\dfrac{HO}{TH}$. Mà $\dfrac{HO}{TH} = \dfrac{OA^2}{AT^2}$ và $OA = CO$ nên $\dfrac{HB}{HC} = \dfrac{TB^2}{AT^2} = \dfrac{AB^2}{AC^2}$.

**Cách 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4: Cách 3 Bài toán 2">
  <figcaption>Hình 4</figcaption>
</figure>

Kéo dài $AH$ cắt $BC$ tại $K$. Theo cách 2 có $\widehat{THB} = \widehat{OHC}$ nên $HT$ là phân giác ngoài của $\triangle BHC \Rightarrow \dfrac{BH}{CH} = \dfrac{TB}{TC}$. Mặt khác từ $\triangle ABT \backsim \triangle CAT$ suy ra $\dfrac{BT}{CT} = \dfrac{BT}{AT}\cdot\dfrac{AT}{CT} = \dfrac{AB^2}{AC^2}$. Vậy $\dfrac{BH}{CH} = \dfrac{AB^2}{AC^2}$.

---

**Bài toán 3.** *Từ điểm $A$ nằm bên ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $ADE$ ($B, C$ là tiếp điểm; $DE$ không đi qua $O$ và $AD < AE$). Từ $D$ vẽ đường thẳng vuông góc với $OB$ cắt $BC$ tại $H$. Tia $EH$ cắt $AB$ tại $P$ và cắt đường tròn $(O)$ tại $Q$. Chứng minh $\widehat{PAQ} = \widehat{PEA}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5: Bài toán 3">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Kéo dài $DH$ cắt $BE$ tại $M$ và gọi $I$ là trung điểm $DE$. Vì $DH \perp OB \Rightarrow DH \parallel AB \Rightarrow \widehat{BDH} = \widehat{ABD} = \widehat{BEI}$. Mà $\widehat{DBC} = \widehat{EBI}$ (bài toán 1), suy ra $\triangle BDH \backsim \triangle BEI$ (g.g) $\Rightarrow \dfrac{DH}{EI} = \dfrac{BH}{BI} \quad (1)$. Lại có $\widehat{MHB} = \widehat{ABH} = \dfrac{1}{2}\operatorname{sđ}\widehat{BC} = \widehat{BID} \Rightarrow \triangle BDI \backsim \triangle BMH$ (g.g) $\Rightarrow \dfrac{MH}{DI} = \dfrac{BH}{BI} \quad (2)$. Từ (1), (2) và $DI = EI$ suy ra $DH = MH$. Vì $DM \parallel AB \Rightarrow \dfrac{DH}{AP} = \dfrac{EH}{EP} = \dfrac{HM}{BP} \Rightarrow AP = BP \Rightarrow AP^2 = PB^2 = PQ \cdot PE \Rightarrow \triangle APQ \backsim \triangle EPA$ (c.g.c) $\Rightarrow \widehat{PAQ} = \widehat{PEA}$.

---

**Bài toán 4.** *Từ điểm $A$ nằm bên ngoài đường tròn $(O)$, kẻ các tiếp tuyến $AB, AC$. Trên cung nhỏ $BC$ lấy điểm $D$ sao cho $BD > CD$, tia $AD$ cắt $(O)$ tại $E$ ($E \ne D$). Kẻ $BH \perp DE$ tại $H$ và kẻ $EK \perp BC$ tại $K$. Đường thẳng $HK$ cắt $CE$ tại $M$. Chứng minh đường tròn ngoại tiếp tam giác $BEM$ đi qua trung điểm của đoạn thẳng $CK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6: Bài toán 4">
  <figcaption>Hình 6</figcaption>
</figure>

**Hướng dẫn.**
- **Cách 1.** Gọi $N, I$ là trung điểm $CK, DE$. Ta cần chứng minh $BNMC$ nội tiếp $\Leftrightarrow \widehat{CMN} = \widehat{CBE} = \widehat{DBI} \Leftrightarrow \triangle CMN \backsim \triangle DBI \Leftrightarrow \dfrac{CM}{CN} = \dfrac{DB}{DI} \Leftrightarrow \dfrac{CM}{CK} = \dfrac{DB}{DE} \Leftrightarrow \triangle CMK \backsim \triangle DBE \Leftrightarrow \widehat{CKM} = \widehat{DEB} \Leftrightarrow BHKE$ nội tiếp (đúng).
- **Cách 2.** Gọi $N, P$ là trung điểm $CK, CB$. Cần chứng minh $CM \cdot CE = CN \cdot CB \Leftrightarrow CM \cdot CE = CK \cdot CP \Leftrightarrow \triangle MCK \backsim \triangle PCE \Leftrightarrow \widehat{CKM} = \widehat{CEP} \Leftrightarrow \widehat{HKB} = \widehat{DEB} \Leftrightarrow BHKE$ nội tiếp (đúng).

---

**Bài toán 5.** *Từ điểm $A$ nằm bên ngoài đường tròn $(O)$, kẻ các tiếp tuyến $AB, AC$ và cát tuyến $ADE$ ($AD < AE$ và $O$ nằm trong $\widehat{BAD}$). Trên tia đối của tia $DB$ lấy điểm $M$ sao cho $DB = DM$. Qua $M$ vẽ đường thẳng song song với $AB$ cắt $BC$ tại $N$. Chứng minh $DN \parallel BE$.*

- **Cách 1.** Qua $D$ kẻ đường thẳng song song $AB$ cắt $BC, BE$ tại $F, G$. Theo bài toán 3 có $DF = FG$. Kéo dài $MN$ cắt $BE$ tại $P$, vì $DG \parallel MP \Rightarrow \dfrac{DF}{MN} = \dfrac{BF}{BN} = \dfrac{GF}{PN} \Rightarrow MN = PN$. Vậy $DN$ là đường trung bình $\triangle BPM \Rightarrow DN \parallel BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7: Cách 1 Bài toán 5">
  <figcaption>Hình 7</figcaption>
</figure>

- **Cách 2.** Gọi $K$ là trung điểm $DE$. Theo bài toán 1 có $\widehat{DBC} = \widehat{EBK} \Rightarrow \triangle BCD \backsim \triangle BEK \Rightarrow \dfrac{MD}{CD} = \dfrac{KB}{KD}$. Mà $\widehat{BKD} = \widehat{BEC} = \widehat{MDC} \Rightarrow \triangle MDC \backsim \triangle BKD \Rightarrow \widehat{DMC} = \widehat{KBD} = \widehat{EBC}$. Mặt khác $MN \parallel AB \Rightarrow DMCN$ nội tiếp $\Rightarrow \widehat{DMC} = \widehat{DNB}$. Vậy $\widehat{DNB} = \widehat{EBC} \Rightarrow DN \parallel BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-8.svg' | relative_url }}" alt="Hình 8: Cách 2 Bài toán 5">
  <figcaption>Hình 8</figcaption>
</figure>

- **Cách 3.** Gọi $I$ là trung điểm $BC$. Khi đó $DI \parallel CM \Rightarrow \widehat{BDI} = \widehat{BMC}$. Mà $DMCN$ nội tiếp nên $\widehat{DNB} = \widehat{BMC}$, và theo bài toán 1 có $\widehat{BDI} = \widehat{CDE} = \widehat{EBC}$. Suy ra $\widehat{DNB} = \widehat{EBC} \Rightarrow DN \parallel BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-9.svg' | relative_url }}" alt="Hình 9: Cách 3 Bài toán 5">
  <figcaption>Hình 9</figcaption>
</figure>

---

**Bài toán 6 (Đề tuyển sinh vào lớp 10 THPT TP. Hà Nội năm học 2023–2024).** *Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$. Tiếp tuyến tại $A$ cắt $BC$ tại $S$. Gọi $I$ là chân đường vuông góc từ $O$ đến $BC$; $H, D$ lần lượt là chân đường vuông góc từ $A$ đến $SO, SC$. Vẽ đường cao $CE$ của $\triangle ABC$. Gọi $Q$ là trung điểm $BE$. $QD$ cắt $AH$ tại $K$. Chứng minh $BQ \cdot BA = BD \cdot BI$ và $CK \parallel SO$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-10.svg' | relative_url }}" alt="Hình 10: Bài toán 6 (Đề thi lớp 10 Hà Nội 2023-2024)">
  <figcaption>Hình 10</figcaption>
</figure>

**Lời giải câu c.** Ta có $\triangle BDA \backsim \triangle BEC$ (g.g) $\Rightarrow \dfrac{BD}{BE} = \dfrac{BA}{BC} \Rightarrow \dfrac{BD}{BQ} = \dfrac{BA}{BI} \Rightarrow BQ \cdot BA = BD \cdot BI$. Từ đó $\triangle DBQ \backsim \triangle ABI$ (c.g.c) $\Rightarrow \widehat{BDQ} = \widehat{BAI} \Rightarrow \widehat{KDC} = \widehat{BAI} \quad (1)$. Kéo dài $AH$ cắt $(O)$ tại $P$ thì $SP$ là tiếp tuyến của $(O)$; theo bài toán 1 có $\widehat{BAI} = \widehat{CAP} \quad (2)$. Từ (1), (2) suy ra $\widehat{KDC} = \widehat{CAP} \Rightarrow ADKC$ nội tiếp $\Rightarrow \widehat{AKC} = \widehat{ADC} = 90^\circ \Rightarrow AK \perp CK \Rightarrow SO \parallel CK$.

---

**Bài toán 7.** *Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp $(O)$ có các đường cao $BE, CF$. Tiếp tuyến tại $B, C$ cắt nhau tại $M$; $AM$ cắt $BC$ tại $I$. Gọi $K$ là trung điểm $BC$; $N$ là giao điểm của $AK$ và $EF$. Chứng minh $NI \perp BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-11.svg' | relative_url }}" alt="Hình 11: Bài toán 7">
  <figcaption>Hình 11</figcaption>
</figure>

**Lời giải.** Tứ giác $BFEC$ nội tiếp $\Rightarrow \widehat{ABC} = \widehat{AEF}$. Mặt khác $\widehat{CAK} = \widehat{BAM}$ (bài toán 1), suy ra $\triangle ABI \backsim \triangle AEN$ (g.g) $\Rightarrow \dfrac{AN}{AI} = \dfrac{AE}{AB} \quad (1)$. Lại có $\widehat{AEK} = 180^\circ - \widehat{ACB} = \widehat{ABM} \Rightarrow \triangle AEK \backsim \triangle ABM$ (g.g) $\Rightarrow \dfrac{AE}{AB} = \dfrac{AK}{AM} \quad (2)$. Từ (1), (2) suy ra $\dfrac{AN}{AI} = \dfrac{AK}{AM} \Rightarrow NI \parallel KM \Rightarrow NI \perp BC$.

---

**Bài toán 8.** *Cho đường tròn $(O)$ và dây cung $BC$ cố định không đi qua $O$. $A$ di động trên cung lớn $BC$ sao cho $\triangle ABC$ nhọn. $BE, CF$ là các đường cao và $I$ là trung điểm $EF$. Chứng minh $AI$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-12.svg' | relative_url }}" alt="Hình 12: Bài toán 8">
  <figcaption>Hình 12</figcaption>
</figure>

**Lời giải.** Gọi $K$ là trung điểm $BC$; tiếp tuyến tại $B, C$ của $(O)$ cắt nhau tại $M$ (cố định). Theo bài toán 1 có $\widehat{CAK} = \widehat{BAM} \quad (1)$. Mặt khác $\triangle ABC \backsim \triangle AEF \Rightarrow \dfrac{AC}{KC} = \dfrac{AF}{IF} \Rightarrow \triangle ACK \backsim \triangle AFI \Rightarrow \widehat{CAK} = \widehat{FAI} \quad (2)$. Từ (1), (2) suy ra $A, I, M$ thẳng hàng. Vậy $AI$ luôn đi qua $M$ cố định.

---

**Bài toán 9.** *Cho tam giác nhọn $ABC$ ($AB < AC$) trực tâm $H$, nội tiếp $(O)$ với ba đường cao $AD, BE, CF$. Gọi $I$ là trung điểm $EF$. $AI$ cắt $(O)$ tại $P \ne A$, $PD$ cắt $(O)$ tại $G \ne P$. Chứng minh $GH$ đi qua trung điểm của $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-13.svg' | relative_url }}" alt="Hình 13: Bài toán 9">
  <figcaption>Hình 13</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm $BC$. Theo bài 8 có $\widehat{CAM} = \widehat{FAI} = \widehat{BAP} \Rightarrow \widehat{BAM} = \widehat{CAP}$. Ta có $\widehat{BDG} = \dfrac{1}{2}(\operatorname{sđ}\widehat{BG} + \operatorname{sđ}\widehat{PC}) = \widehat{GAB} + \widehat{CAP} = \widehat{GAM} \Rightarrow AGDM$ nội tiếp $\Rightarrow \widehat{AGM} = 90^\circ$. Vẽ đường kính $AK$ của $(O)$, có $\widehat{AGK} = 90^\circ \Rightarrow G, M, K$ thẳng hàng. Mà $BHCK$ là hình bình hành nên $H, M, K$ thẳng hàng. Suy ra $G, H, M$ thẳng hàng.

---

**Bài toán 10 (Đề thi vào lớp 10 THPT chuyên Toán TP. Hà Nội năm học 2023–2024).** *Cho tam giác nhọn $ABC$ ($AB < AC$) trực tâm $H$, nội tiếp $(O)$ với ba đường cao $AD, BE, CF$. $EF$ cắt $AD$ tại $Q$. Gọi $M, I$ lần lượt là trung điểm $BC, AH$. $IM$ cắt $EF$ tại $K$.*
- a) *Chứng minh $\triangle AEK \backsim \triangle ABM$.*
- b) *$EF$ cắt $BC$ tại $S$, $SI$ cắt $MQ$ tại $T$. Chứng minh $A, T, H, M$ cùng thuộc một đường tròn.*
- c) *Tia $TH$ cắt $(O)$ tại $P$. Chứng minh $A, K, P$ thẳng hàng.*

**Hướng dẫn.**
b) Ta có $IM \perp EF$ và $ID \perp SC$ nên $Q$ là trực tâm $\triangle ISM \Rightarrow MT \perp IS$. Kéo dài $SH$ cắt $AM$ tại $N \Rightarrow SN \perp AM$. Lại có $IH^2 = IE^2 = IK \cdot IM = IT \cdot IS \Rightarrow \triangle HIT \backsim \triangle SIH \Rightarrow \widehat{THI} = \widehat{HSI}$. Tứ giác $STNM$ nội tiếp nên $\widehat{TSN} = \widehat{TMN}$. Suy ra $\widehat{THI} = \widehat{TMN} \Rightarrow ATHM$ nội tiếp.

c) **Cách 1 (Hình 14):** Gọi $L$ là giao điểm tia $SA$ và $(O)$; $G$ là giao điểm thứ hai của $AM$ với $(O)$; $P'$ là giao điểm thứ hai của $LD$ với $(O)$. Ta có $SL \cdot SA = SB \cdot SC = SE \cdot SF \Rightarrow ALFE$ nội tiếp $\Rightarrow \widehat{ALH} = 90^\circ$. Lại có $SD \cdot SM = SL \cdot SA \Rightarrow ALDM$ nội tiếp $\Rightarrow \widehat{ALM} = 90^\circ$, nên $L, H, M$ thẳng hàng. Từ $ALDM$ nội tiếp suy ra $\widehat{SLD} = \widehat{LAM} \Rightarrow \widehat{BAP'} = \widehat{CAM} = \widehat{FAK}$, nên $A, K, P'$ thẳng hàng. Mặt khác $DC \cdot DB = DA \cdot DH = DM \cdot DS = DL \cdot DP' \Rightarrow SLMP'$ nội tiếp, dẫn đến $S, P', M, N, K, T, L$ cùng thuộc một đường tròn $\Rightarrow \widehat{MTP'} = \widehat{MLP'} = \widehat{MAD} = \widehat{MTH} \Rightarrow T, H, P'$ thẳng hàng $\Rightarrow P' \equiv P$. Vậy $A, K, P$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-14.svg' | relative_url }}" alt="Hình 14: Cách 1 câu c Bài toán 10">
  <figcaption>Hình 14</figcaption>
</figure>

**Cách 2 (Hình 15):** Gọi $P'$ là giao điểm của $TH$ với $(STNM)$. Ta có $\widehat{NTM} = \widehat{NSM} = \widehat{MAD} = \widehat{MTH} \Rightarrow N$ và $P'$ đối xứng qua $BC \Rightarrow \widehat{BP'C} = \widehat{BNC} = \widehat{BHC} = 180^\circ - \widehat{BAC} \Rightarrow P' \in (O) \Rightarrow P \equiv P'$. Mặt khác $ME$ tiếp tuyến $(I) \Rightarrow MC^2 = MN \cdot MA \Rightarrow \triangle CMN \backsim \triangle AMC \Rightarrow \widehat{MAC} = \widehat{MCP} = \widehat{BAP}$. Lại có $\widehat{MAC} = \widehat{FAK} \Rightarrow \widehat{BAP} = \widehat{FAK}$, nên $A, K, P$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-15.svg' | relative_url }}" alt="Hình 15: Cách 2 câu c Bài toán 10">
  <figcaption>Hình 15</figcaption>
</figure>
