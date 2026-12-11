---
layout: thtt_article
title: "Ứng dụng của một bài toán"
slug: "01-ung-dung-cua-mot-bai-toan"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 558
month: 12
year: 2023
magazine_pages: "1–8"
lang: vi
permalink: /thtt/558/01-ung-dung-cua-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Khi giải một bài toán, thông thường chúng ta hay gặp những dấu hiệu quen thuộc, từ những dấu hiệu đó hãy cố gắng liên hệ với những bài toán đã giải, những định lý, tính chất đã được chứng minh hoặc ta đã biết cách giải và hãy sử dụng những kết quả quen thuộc đã biết đó để giải bài toán mà ta đang xét. Bây giờ chúng ta cùng xét một bài toán khá quen thuộc sau đây:

**Bài toán 1.** *Từ điểm $A$ nằm ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $ADE$ với đường tròn ($B, C$ là các tiếp điểm; $DE$ không đi qua tâm $O$ và $AD < AE$). Gọi $M, N$ lần lượt là trung điểm của $DE, BC$. Chứng minh rằng:*
*a) $BC$ đối xứng với $BM$ qua đường phân giác của $\widehat{DBE}$; $CB$ đối xứng với $CM$ qua đường phân giác của $\widehat{DCE}$.*
*b) $DN$ đối xứng với $DE$ qua đường phân giác của $\widehat{BDC}$; $EN$ đối xứng với $ED$ qua đường phân giác của $\widehat{BEC}$.*

**Lời giải (h.1).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Xét trường hợp điểm $O$ nằm bên trong góc $\widehat{BAE}$ (trường hợp còn lại chứng minh tương tự).

a) Ta có $\widehat{ABO} = \widehat{ACO} = \widehat{AMO} = 90^\circ$ suy ra năm điểm $A, B, O, M, C$ cùng thuộc một đường tròn $\Rightarrow \widehat{AMB} = \widehat{ACB} = \widehat{ABC} = \widehat{AMC}$
$$\Rightarrow \widehat{AMB} = \widehat{AMC} = \frac{\widehat{BMC}}{2} = \frac{\widehat{BOC}}{2} = \widehat{BEC}.$$

Theo tính chất góc ngoài của tam giác $BME$ ta có:
$$\begin{aligned}
\widehat{MBE} &= \widehat{AMB} - \widehat{AEB} = \widehat{BEC} - \widehat{AEB} \\
&= \frac{1}{2}\text{sđ}\overset{\frown}{BC} - \frac{1}{2}\text{sđ}\overset{\frown}{BD} = \frac{1}{2}\text{sđ}\overset{\frown}{CD} = \widehat{DBC}.
\end{aligned}$$

Do đó $BC$ đối xứng với $BM$ qua đường phân giác của $\widehat{DBE}$. Vì $\widehat{MBE} = \widehat{DBC}$ nên
$$\triangle BCD \sim \triangle BEM \text{ (g.g)} \Rightarrow \frac{CD}{ME} = \frac{BC}{BE}$$
$$\Rightarrow \frac{CD}{2ME} = \frac{\dfrac{BC}{2}}{BE} \Rightarrow \frac{CD}{DE} = \frac{BN}{BE}$$
$$\Rightarrow \triangle CDE \sim \triangle NBE \text{ (c.g.c)} \Rightarrow \widehat{DEC} = \widehat{BEN} \Rightarrow EN$$
và $ED$ đối xứng với nhau qua đường phân giác của $\widehat{BEC}$.

b) Do $BC, BM$ đối xứng với nhau qua đường phân giác của $\widehat{DBE}$ nên $\widehat{DBM} = \widehat{EBC}$
$$\Rightarrow \triangle BDM \sim \triangle BCE \text{ (g.g)}$$
$$\Rightarrow \frac{BD}{BC} = \frac{DM}{CE} \Rightarrow \frac{BD}{\dfrac{BC}{2}} = \frac{2DM}{CE} \Rightarrow \frac{BD}{BN} = \frac{DE}{CE}$$
$$\Rightarrow \triangle DBN \sim \triangle DEC \text{ (c.g.c)} \Rightarrow \widehat{BDN} = \widehat{EDC}$$
$\Rightarrow DN$ và $DE$ đối xứng với nhau qua đường phân giác của $\widehat{BDC}$.

Tương tự ta có $EN$ đối xứng với $ED$ qua đường phân giác của $\widehat{BEC}$.

Bài toán 1 là bài toán khá quen thuộc với nhiều bạn học sinh và có nhiều ứng dụng. Chúng ta sẽ dùng bài toán này để giải một số bài toán sau:

**Bài toán 2.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ ($AB < AC$). Tiếp tuyến tại $A$ của đường tròn $(O)$ cắt đường thẳng $BC$ tại điểm $T$. Kẻ $AH \perp OT$ ($H \in OT$), chứng minh rằng*
$$\frac{BH}{CH} = \frac{AB^2}{AC^2}.$$

**Lời giải (h.2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2, cách 1">
  <figcaption>Hình 2</figcaption>
</figure>

Kéo dài $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $D$. Tam giác cân $OAD$ có $OH$ là đường cao nên $OH$ cũng là đường phân giác $\Rightarrow \triangle OAT = \triangle ODT \text{ (c.g.c)} \Rightarrow \widehat{ODT} = \widehat{OAT} = 90^\circ \Rightarrow OD \perp OT \Rightarrow TD$ là tiếp tuyến của đường tròn $(O)$. Theo bài toán 1 ta có:
$$\widehat{ACH} = \widehat{BCD} \quad \text{và} \quad \widehat{ABH} = \widehat{CBD}.$$

Xét $\triangle CHA$ và $\triangle CDB$ có:
$$\widehat{ACH} = \widehat{BCD} \quad \text{và} \quad \widehat{HAC} = \widehat{DBC} \left(= \frac{1}{2}\text{sđ}\overset{\frown}{CD}\right)$$
$$\Rightarrow \triangle CHA \sim \triangle CDB \text{ (g.g)} \Rightarrow \frac{CD}{CH} = \frac{BC}{AC} \quad (1).$$

Tương tự: $\triangle ABH \sim \triangle CBD \text{ (g.g)}$
$$\Rightarrow \frac{BH}{BD} = \frac{AB}{BC} \quad (2).$$

Mặt khác: $\triangle ABT \sim \triangle CAT \text{ (g.g)} \Rightarrow \dfrac{BT}{AT} = \dfrac{AB}{AC}$; $\triangle DBT \sim \triangle CDT \text{ (g.g)} \Rightarrow \dfrac{BT}{DT} = \dfrac{DB}{CD}$. Kết hợp với $DT = AT$ ta suy ra được
$$\frac{AB}{AC} = \frac{DB}{CD} \quad (3).$$

Từ (1), (2) và (3) suy ra:
$$\frac{CD}{CH} \cdot \frac{BH}{BD} = \frac{AB}{BC} \cdot \frac{BC}{AC} \Rightarrow \frac{BH}{CH} = \frac{AB}{AC} \cdot \frac{BD}{CD} = \frac{AB}{AC} \cdot \frac{AB}{AC} = \frac{AB^2}{AC^2}.$$

Ngoài ra ta có thể giải bài toán 2 theo các cách sau:

**Cách 2 (h.3).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 2, cách 2">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có: $\triangle ABT \sim \triangle CAT \text{ (g.g)}$
$$\Rightarrow \frac{AT}{CT} = \frac{BT}{AT} \Rightarrow AT^2 = TB \cdot TC \quad (1).$$

Mặt khác, theo hệ thức lượng trong tam giác vuông ta có $AT^2 = TH \cdot TO$ (2).

Từ (1) và (2) $\Rightarrow TB \cdot TC = TH \cdot TO \Rightarrow BHOC$ là tứ giác nội tiếp $\Rightarrow \widehat{THB} = \widehat{OCB} = \widehat{OBC} = \widehat{OHC}$.

Xét $\triangle THB$ và $\triangle CHO$ có: $\widehat{TBH} = \widehat{HOC}$ (do tứ giác $BHOC$ nội tiếp); $\widehat{THB} = \widehat{OHC}$ (theo chứng minh trên) $\Rightarrow \triangle THB \sim \triangle CHO \text{ (g.g)}$
$$\Rightarrow \frac{HB}{HO} = \frac{TH}{HC} = \frac{TB}{CO} \Rightarrow \frac{HB}{HO} \cdot \frac{TH}{HC} = \frac{TB^2}{CO^2} \Rightarrow \frac{HB}{HC} = \frac{TB^2}{CO^2} \cdot \frac{HO}{TH} \quad (3).$$

Mặt khác: $\dfrac{HO}{TH} = \dfrac{HO \cdot OT}{TH \cdot OT} = \dfrac{OA^2}{AT^2}$ (4).

Từ (3) và (4) suy ra:
$$\frac{HB}{HC} = \frac{TB^2}{CO^2} \cdot \frac{OA^2}{AT^2} = \frac{TB^2}{AT^2} = \frac{AB^2}{AC^2}$$
(do $\triangle ABT \sim \triangle CAT$ nên $\dfrac{BT}{AT} = \dfrac{AB}{AC}$).

**Cách 3 (h.4).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 2, cách 3">
  <figcaption>Hình 4</figcaption>
</figure>

Kéo dài $AH$ cắt $BC$ tại điểm $K$, theo cách 2 ta có $\widehat{THB} = \widehat{OHC}$ nên $HT$ là đường phân giác ngoài của tam giác $BHC \Rightarrow \dfrac{BH}{CH} = \dfrac{TB}{TC}$ (1).

Ta có: $\triangle ABT \sim \triangle CAT \text{ (g.g)} \Rightarrow \dfrac{BT}{AT} = \dfrac{AT}{CT} = \dfrac{AB}{AC}$
$$\Rightarrow \frac{BT}{AT} \cdot \frac{AT}{CT} = \frac{AB^2}{AC^2} \Rightarrow \frac{BT}{CT} = \frac{AB^2}{AC^2} \quad (2).$$

Từ (1) và (2) suy ra $\dfrac{BH}{CH} = \dfrac{AB^2}{AC^2}$.

**Bài toán 3.** *Từ điểm $A$ nằm bên ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $ADE$ với đường tròn đó ($B, C$ là các tiếp điểm; $DE$ không đi qua tâm $O$ và $AD < AE$). Từ $D$ vẽ đường thẳng vuông góc với $OB$, đường thẳng này cắt $BC$ tại $H$. Tia $EH$ cắt $AB$ tại $P$ và cắt đường tròn $(O)$ tại điểm $Q$. Chứng minh $\widehat{PAQ} = \widehat{PEA}$.*

**Lời giải (h.5).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 3">
  <figcaption>Hình 5</figcaption>
</figure>

Kéo dài $DH$ cắt $BE$ tại $M$ và gọi $I$ là trung điểm của $DE$. Vì $DH \perp OB$ nên $DH \parallel AB$
$$\Rightarrow \widehat{BDH} = \widehat{ABD} = \frac{1}{2}\text{sđ}\overset{\frown}{BD} = \widehat{BEI}.$$

Mà $\widehat{DBC} = \widehat{EBI}$ (theo bài toán 1). Do đó
$$\triangle BDH \sim \triangle BEI \text{ (g.g)} \Rightarrow \frac{DH}{EI} = \frac{BH}{BI} \quad (1).$$

Ta có $DH \parallel AB \Rightarrow \widehat{MHB} = \widehat{ABH} = \dfrac{1}{2}\text{sđ}\overset{\frown}{BC}$.

Mặt khác:
$$\widehat{BID} = \widehat{IBE} + \widehat{IEB} = \widehat{DBC} + \widehat{IEB} = \frac{1}{2}\text{sđ}\overset{\frown}{DC} + \frac{1}{2}\text{sđ}\overset{\frown}{DB} = \frac{1}{2}\text{sđ}\overset{\frown}{BC}.$$

Do đó $\widehat{MHB} = \widehat{BID}$. Xét $\triangle BDI$ và $\triangle BMH$ có: $\widehat{DBI} = \widehat{MBH}$ (do $\widehat{DBC} = \widehat{EBI}$) và $\widehat{MHB} = \widehat{BID}$
$$\Rightarrow \triangle BDI \sim \triangle BMH \text{ (g.g)} \Rightarrow \frac{MH}{DI} = \frac{BH}{BI} \quad (2).$$

Từ (1), (2) và kết hợp với $DI = EI$ suy ra $DH = MH$.

Vì $DM \parallel AB \Rightarrow \dfrac{DH}{AP} = \dfrac{EH}{EP} = \dfrac{HM}{BP} \Rightarrow AP = BP$ (do $DH = MH$) $\Rightarrow AP^2 = PB^2 = PQ \cdot PE$
$$\Rightarrow \frac{AP}{PQ} = \frac{PE}{AP} \Rightarrow \triangle APQ \sim \triangle EPA \text{ (c.g.c)} \Rightarrow \widehat{PAQ} = \widehat{PEA}.$$

**Bài toán 4.** *Từ một điểm $A$ nằm bên ngoài đường tròn $(O)$, kẻ các tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm). Trên cung nhỏ $BC$ lấy điểm $D$ sao cho $BD > CD$, tia $AD$ cắt đường tròn $(O)$ tại điểm $E$ ($E$ khác $D$). Kẻ $BH$ vuông góc với $DE$ tại $H$ và kẻ $EK$ vuông góc với $BC$ tại $K$. Đường thẳng $HK$ cắt đường thẳng $CE$ tại $M$. Chứng minh đường tròn ngoại tiếp tam giác $BEM$ đi qua trung điểm của đoạn thẳng $CK$.*

**Hướng dẫn (h.6).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 4">
  <figcaption>Hình 6</figcaption>
</figure>

**Cách 1.** Gọi $N, I$ lần lượt là trung điểm của $CK$ và $DE$. Ta cần chứng minh $BNMC$ là tứ giác nội tiếp
$$\begin{aligned}
&\Leftrightarrow \widehat{CMN} = \widehat{CBE} \Leftrightarrow \widehat{CMN} = \widehat{DBI} \quad (\text{do } \widehat{DBI} = \widehat{CBE}) \\
&\Leftrightarrow \triangle CMN \sim \triangle DBI \Leftrightarrow \frac{CM}{CN} = \frac{DB}{DI} \\
&\Leftrightarrow \frac{CM}{CK} = \frac{DB}{DE} \Leftrightarrow \triangle CMK \sim \triangle DBE \\
&\Leftrightarrow \widehat{CKM} = \widehat{DEB} \Leftrightarrow BHKE \text{ là tứ giác nội tiếp (điều này đúng).}
\end{aligned}$$

**Cách 2.** Gọi $N, P$ lần lượt là trung điểm của $CK$ và $CB$. Ta cần chứng minh $BNMC$ là tứ giác nội tiếp
$$\begin{aligned}
&\Leftrightarrow CM \cdot CE = CN \cdot CB \Leftrightarrow CM \cdot CE = CK \cdot CP \\
&\Leftrightarrow \frac{CM}{CK} = \frac{CP}{CE} \Leftrightarrow \triangle MCK \sim \triangle PCE \\
&\Leftrightarrow \widehat{CKM} = \widehat{CEP} \Leftrightarrow \widehat{HKB} = \widehat{DEB} \quad (\text{do } \widehat{CEP} = \widehat{DEB}) \\
&\Leftrightarrow BHKE \text{ là tứ giác nội tiếp (điều này đúng).}
\end{aligned}$$

**Bài toán 5.** *Từ một điểm $A$ nằm bên ngoài đường tròn $(O)$, kẻ các tiếp tuyến $AB, AC$ và cát tuyến $ADE$ với đường tròn đó ($B, C$ là các tiếp điểm; $AD < AE$ và điểm $O$ nằm bên trong $\widehat{BAD}$). Trên tia đối của tia $DB$ lấy điểm $M$ sao cho $DB = DM$. Qua điểm $M$ vẽ đường thẳng song song với $AB$ nó cắt đường thẳng $BC$ tại điểm $N$. Chứng minh $DN \parallel BE$.*

**Lời giải. Cách 1 (h.7).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7 — Bài toán 5, cách 1">
  <figcaption>Hình 7</figcaption>
</figure>

Qua $D$ kẻ đường thẳng song song với $AB$, đường thẳng này cắt $BC$ và $BE$ lần lượt tại $F$ và $G$. Khi đó theo cách giải bài toán 3 ta có $DF = FG$. Kéo dài $MN$ cắt $BE$ tại $P$. Vì $DG \parallel MP$ nên ta có:
$$\frac{DF}{MN} = \frac{BF}{BN} = \frac{GF}{PN} \Rightarrow MN = PN \quad (\text{do } DF = FG).$$
Khi đó $DN$ là đường trung bình của tam giác $BPM \Rightarrow DN \parallel BE$.

**Cách 2 (h.8).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8 — Bài toán 5, cách 2">
  <figcaption>Hình 8</figcaption>
</figure>

Gọi $K$ là trung điểm của $DE$, theo bài toán 1 ta có $\widehat{DBC} = \widehat{EBK} \Rightarrow \triangle BCD \sim \triangle BEK \text{ (g.g)}$
$$\Rightarrow \frac{BD}{CD} = \frac{KB}{KE} \Rightarrow \frac{MD}{CD} = \frac{KB}{KD}.$$

Mặt khác:
$$\begin{aligned}
\widehat{BKD} &= \widehat{KBE} + \widehat{KEB} = \widehat{CBD} + \widehat{KEB} \\
&= \frac{1}{2}\text{sđ}\overset{\frown}{CD} + \frac{1}{2}\text{sđ}\overset{\frown}{BD} = \frac{1}{2}\text{sđ}\overset{\frown}{BC} = \widehat{BEC} = \widehat{MDC}.
\end{aligned}$$

Từ đó suy ra:
$$\triangle MDC \sim \triangle BKD \text{ (c.g.c)} \Rightarrow \widehat{DMC} = \widehat{KBD} \quad (1).$$

Vì $MN \parallel AB \Rightarrow \widehat{BMN} = \widehat{ABM} = \dfrac{1}{2}\text{sđ}\overset{\frown}{BD} = \widehat{DCB} \Rightarrow DMCN$ là tứ giác nội tiếp $\Rightarrow \widehat{DMC} = \widehat{DNB}$ (2).

Vì $\widehat{DBC} = \widehat{EBK}$ (bài toán 1) $\Rightarrow \widehat{KBD} = \widehat{EBC}$ (3).

Từ (1), (2) và (3) suy ra $\widehat{DNB} = \widehat{EBC} \Rightarrow DN \parallel BE$.

**Cách 3 (h.9).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h9.svg' | relative_url }}" alt="Hình 9 — Bài toán 5, cách 3">
  <figcaption>Hình 9</figcaption>
</figure>

Gọi $I$ là trung điểm của $BC$, khi đó $DI$ là đường trung bình của $\triangle BCM \Rightarrow DI \parallel CM \Rightarrow \widehat{BDI} = \widehat{BMC}$ (1).

Mặt khác: $DMCN$ là tứ giác nội tiếp (đã chứng minh ở cách 2) nên $\widehat{DNB} = \widehat{BMC}$ (2).

Theo bài toán 1 ta có:
$$\widehat{BDI} = \widehat{CDE} = \frac{1}{2}\text{sđ}\overset{\frown}{CE} = \widehat{EBC} \quad (3).$$

Từ (1), (2) và (3) suy ra $\widehat{DNB} = \widehat{EBC} \Rightarrow DN \parallel BE$.

**Bài toán 6.** *Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), nội tiếp đường tròn $(O)$. Tiếp tuyến tại $A$ của đường tròn $(O)$ cắt đường thẳng $BC$ tại điểm $S$. Gọi $I$ là chân đường vuông góc kẻ từ điểm $O$ đến đường thẳng $BC$.*
*a) Chứng minh tứ giác $SAOI$ là tứ giác nội tiếp.*
*b) Gọi $H, D$ lần lượt là chân các đường vuông góc kẻ từ điểm $A$ đến các đường thẳng $SO$ và $SC$. Chứng minh $\widehat{OAH} = \widehat{IAD}$.*
*c) Vẽ đường cao $CE$ của tam giác $ABC$. Gọi $Q$ là trung điểm của đoạn thẳng $BE$. Đường thẳng $QD$ cắt đường thẳng $AH$ tại điểm $K$. Chứng minh $BQ \cdot BA = BD \cdot BI$ và đường thẳng $CK$ song song với đường thẳng $SO$.*
*(Đề tuyển sinh vào lớp 10 THPT TP. Hà Nội, năm học 2023–2024)*

Câu a) và câu b) của đề thi tương đối đơn giản. Sau đây tác giả chỉ nêu lời giải của câu c) bằng cách sử dụng bài toán 1.

**Lời giải (h.10).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h10.svg' | relative_url }}" alt="Hình 10 — Bài toán 6">
  <figcaption>Hình 10</figcaption>
</figure>

Ta có: $\triangle BDA \sim \triangle BEC \text{ (g.g)} \Rightarrow \dfrac{BD}{BE} = \dfrac{BA}{BC} \Rightarrow \dfrac{BD}{BQ} = \dfrac{BA}{BI}$ (do $BE = 2BQ$ và $BC = 2BI$) $\Rightarrow BQ \cdot BA = BD \cdot BI$.

Từ $\dfrac{BD}{BQ} = \dfrac{BA}{BI} \Rightarrow \triangle DBQ \sim \triangle ABI \text{ (c.g.c)} \Rightarrow \widehat{BDQ} = \widehat{BAI} \Rightarrow \widehat{KDC} = \widehat{BAI}$ (1).

Kéo dài $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $P$, khi đó ta dễ dàng chứng minh được $SP$ là tiếp tuyến của đường tròn $(O)$. Theo bài toán 1 ta có $\widehat{BAI} = \widehat{CAP}$ (2).

Từ (1) và (2) suy ra $\widehat{KDC} = \widehat{CAP} \Rightarrow ADKC$ là tứ giác nội tiếp $\Rightarrow \widehat{AKC} = \widehat{ADC} = 90^\circ \Rightarrow AK \perp CK \Rightarrow SO \parallel CK$.

**Bài toán 7.** *Cho tam giác nhọn $ABC$ ($AB < AC$), nội tiếp đường tròn $(O)$ có các đường cao $BE$ và $CF$. Tiếp tuyến tại $B$ và $C$ của đường tròn $(O)$ cắt nhau tại $M$; $AM$ cắt $BC$ tại $I$. Gọi $K$ là trung điểm của $BC$; $N$ là giao điểm của $AK$ và $EF$. Chứng minh rằng $NI \perp BC$.*

**Lời giải (h.11).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h11.svg' | relative_url }}" alt="Hình 11 — Bài toán 7">
  <figcaption>Hình 11</figcaption>
</figure>

Ta có $\widehat{BEC} = \widehat{BFC} = 90^\circ \Rightarrow BFEC$ là tứ giác nội tiếp $\Rightarrow \widehat{ABC} = \widehat{AEF}$.

Mặt khác: $\widehat{CAK} = \widehat{BAM}$ (theo bài toán 1).

Do đó $\triangle ABI \sim \triangle AEN \text{ (g.g)} \Rightarrow \dfrac{AN}{AI} = \dfrac{AE}{AB}$ (1).

Ta lại có:
$$\begin{aligned}
\widehat{AEK} &= 180^\circ - \widehat{KEC} = 180^\circ - \widehat{KCE} \\
&= 180^\circ - \widehat{ACB} = \frac{360^\circ - \text{sđ}\overset{\frown}{AB}}{2} \\
&= \frac{1}{2}\text{sđ}\overset{\frown}{ACB} = \widehat{ABM}.
\end{aligned}$$

Do đó $\triangle AEK \sim \triangle ABM \text{ (g.g)} \Rightarrow \dfrac{AE}{AB} = \dfrac{AK}{AM}$ (2).

Từ (1) và (2) suy ra:
$$\frac{AN}{AI} = \frac{AK}{AM} \Rightarrow NI \parallel KM \Rightarrow NI \perp BC.$$

**Bài toán 8.** *Cho đường tròn $(O)$ và dây cung $BC$ cố định không đi qua tâm $O$. Gọi $A$ là điểm di động trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn. $BE, CF$ là các đường cao của tam giác $ABC$ và $I$ là trung điểm của $EF$. Chứng minh rằng $AI$ luôn đi qua một điểm cố định.*

**Lời giải (h.12).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h12.svg' | relative_url }}" alt="Hình 12 — Bài toán 8">
  <figcaption>Hình 12</figcaption>
</figure>

Gọi $K$ là trung điểm của $BC$; tiếp tuyến tại $B, C$ của đường tròn $(O)$ cắt nhau tại $M$. Vì đường tròn $(O)$ và dây cung $BC$ cố định nên điểm $M$ cố định. Theo bài toán 1 ta có $\widehat{CAK} = \widehat{BAM}$ (1).

Mặt khác: $\triangle ABC \sim \triangle AEF \text{ (g.g)}$
$$\Rightarrow \frac{AC}{BC} = \frac{AF}{EF} \Rightarrow \frac{AC}{KC} = \frac{AF}{IF} \Rightarrow \triangle ACK \sim \triangle AFI \text{ (c.g.c)} \Rightarrow \widehat{CAK} = \widehat{FAI} \quad (2).$$

Từ (1) và (2) suy ra $\widehat{BAM} = \widehat{FAI}$. Do đó ba điểm $A, I, M$ thẳng hàng. Vậy $AI$ luôn đi qua điểm cố định $M$ được xác định như trên.

**Bài toán 9.** *Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) trực tâm $H$, nội tiếp đường tròn $(O)$ với ba đường cao $AD, BE$ và $CF$. Gọi $I$ là trung điểm của đoạn thẳng $EF$. Đường thẳng $AI$ cắt đường tròn $(O)$ tại điểm $P$ khác $A$, đường thẳng $PD$ cắt đường tròn $(O)$ tại điểm $G$ khác $P$. Chứng minh rằng đường thẳng $GH$ đi qua trung điểm của đoạn thẳng $BC$.*

**Lời giải (h.13).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h13.svg' | relative_url }}" alt="Hình 13 — Bài toán 9">
  <figcaption>Hình 13</figcaption>
</figure>

Gọi $M$ là trung điểm của đoạn thẳng $BC$, ta có: $\widehat{CAM} = \widehat{FAI}$ (theo bài 8) $\Rightarrow \widehat{BAP} = \widehat{CAM}$ và $\widehat{BAM} = \widehat{CAP}$. Ta có:
$$\widehat{BDG} = \frac{1}{2}\left(\text{sđ}\overset{\frown}{BG} + \text{sđ}\overset{\frown}{PC}\right) = \widehat{GAB} + \widehat{CAP} = \widehat{GAB} + \widehat{BAM} = \widehat{GAM}$$
$\Rightarrow$ tứ giác $AGDM$ là tứ giác nội tiếp $\Rightarrow \widehat{AGM} = \widehat{ADM} = 90^\circ$.

Vẽ đường kính $AK$ của đường tròn $(O)$, ta có $\widehat{AGK} = 90^\circ$. Từ đó suy ra ba điểm $G, M, K$ thẳng hàng (1).

Ta dễ dàng chứng minh được tứ giác $BHCK$ là hình bình hành nên ba điểm $H, M, K$ thẳng hàng (2).

Từ (1) và (2) suy ra bốn điểm $G, H, M, K$ thẳng hàng. Vậy đường thẳng $GH$ đi qua trung điểm của đoạn thẳng $BC$.

**Bài toán 10.** *Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) trực tâm $H$, nội tiếp đường tròn $(O)$ với ba đường cao $AD, BE$ và $CF$. Đường thẳng $EF$ cắt đường thẳng $AD$ tại điểm $Q$. Gọi $M$ và $I$ lần lượt là trung điểm của các đoạn thẳng $BC$ và $AH$. Đường thẳng $IM$ cắt đường thẳng $EF$ tại điểm $K$.*
*a) Chứng minh tam giác $AEK$ đồng dạng với tam giác $ABM$.*
*b) Đường thẳng $EF$ cắt đường thẳng $BC$ tại điểm $S$, đường thẳng $SI$ cắt đường thẳng $MQ$ tại điểm $T$. Chứng minh bốn điểm $A, T, H$ và $M$ cùng nằm trên một đường tròn.*
*c) Tia $TH$ cắt đường tròn $(O)$ tại điểm $P$. Chứng minh ba điểm $A, K$ và $P$ là ba điểm thẳng hàng.*
*(Đề thi tuyển sinh vào lớp 10, THPT chuyên toán, TP. Hà Nội, năm học 2023–2024)*

**Hướng dẫn (h.14).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h14.svg' | relative_url }}" alt="Hình 14 — Bài toán 10, cách 1">
  <figcaption>Hình 14</figcaption>
</figure>

b) Ta có $IM \perp EF$ (tính chất của đường nối tâm) và $ID \perp SC$ nên $Q$ là trực tâm của tam giác $ISM \Rightarrow MT \perp IS$. Kéo dài $SH$ cắt $AM$ tại $N \Rightarrow SN \perp AM$ (kết quả quen thuộc).

Mặt khác: $IH^2 = IE^2 = IK \cdot IM = IT \cdot IS$
$$\Rightarrow \frac{IH}{IT} = \frac{IS}{IH} \Rightarrow \triangle HIT \sim \triangle SIH \text{ (c.g.c)} \Rightarrow \widehat{THI} = \widehat{HSI} \quad (1).$$

Ta có tứ giác $STNM$ nội tiếp nên $\widehat{TSN} = \widehat{TMN}$ (2).

Từ (1) và (2) suy ra $\widehat{THI} = \widehat{TMN} \Rightarrow ATHM$ là tứ giác nội tiếp.

c) Gọi $L$ là giao điểm của tia $SA$ và đường tròn $(O)$; $G$ là giao điểm thứ hai của $AM$ với đường tròn $(O)$; $P'$ là giao điểm thứ hai của $LD$ với đường tròn $(O)$. Ta có $SL \cdot SA = SB \cdot SC = SE \cdot SF$ nên $ALFE$ là tứ giác nội tiếp. Mà $AFHE$ là tứ giác nội tiếp nên năm điểm $A, L, F, H, E$ cùng thuộc một đường tròn $\Rightarrow \widehat{ALH} = \widehat{AFH} = 90^\circ$ (1).

Mặt khác bốn điểm $D, M, E, F$ thuộc đường tròn Euler của $\triangle ABC$ nên ta có:
$$SD \cdot SM = SE \cdot SF = SB \cdot SC = SL \cdot SA.$$
Do đó $ALDM$ là tứ giác nội tiếp, cho nên:
$$\widehat{ALM} = \widehat{ADM} = 90^\circ \quad (2).$$

Từ (1) và (2) suy ra $\widehat{ALM} = \widehat{ALH}$ nên ba điểm $L, H, M$ thẳng hàng.

Vì $ALDM$ là tứ giác nội tiếp $\Rightarrow \widehat{SLD} = \widehat{LAM}$
$$\Rightarrow \frac{1}{2}\left(\text{sđ}\overset{\frown}{LB} + \text{sđ}\overset{\frown}{P'C}\right) = \frac{1}{2}\text{sđ}\overset{\frown}{LBG} \Rightarrow \overset{\frown}{BG} = \overset{\frown}{CP'} \Rightarrow \overset{\frown}{BP'} = \overset{\frown}{GC} \Rightarrow \widehat{BAP'} = \widehat{CAM} \quad (3).$$

Mặt khác: $\triangle ACB \sim \triangle AFE \text{ (g.g)}$ nên
$$\frac{AC}{BC} = \frac{AF}{EF} \Rightarrow \frac{AC}{MC} = \frac{AF}{KF} \Rightarrow \triangle ACM \sim \triangle AFK \text{ (c.g.c)} \Rightarrow \widehat{CAM} = \widehat{FAK} \quad (4).$$

Từ (3) và (4) suy ra $\widehat{BAP'} = \widehat{FAK}$ nên ba điểm $A, K, P'$ thẳng hàng.

Ta có: $\triangle DBH \sim \triangle DAC \text{ (g.g)} \Rightarrow \dfrac{DH}{DC} = \dfrac{DB}{DA} \Rightarrow DA \cdot DH = DC \cdot DB$;

$\triangle DMH \sim \triangle DAS \text{ (g.g)} \Rightarrow \dfrac{DM}{DA} = \dfrac{DH}{DS} \Rightarrow DA \cdot DH = DM \cdot DS$.

Từ đó suy ra: $DC \cdot DB = DM \cdot DS = DL \cdot DP'$ (do $DC \cdot DB = DL \cdot DP'$) nên $SLMP'$ là tứ giác nội tiếp.

Từ đó suy ra bảy điểm $S, P', M, N, K, T, L$ cùng nằm trên một đường tròn $\Rightarrow \widehat{MTP'} = \widehat{MLP'} = \widehat{MAD} = \widehat{MTH}$ nên ba điểm $T, H, P'$ thẳng hàng $\Rightarrow P' \equiv P$. Vậy ba điểm $A, K$ và $P$ thẳng hàng.

**Cách 2 (h.15).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-01-h15.svg' | relative_url }}" alt="Hình 15 — Bài toán 10, cách 2">
  <figcaption>Hình 15</figcaption>
</figure>

c) Gọi $P'$ là giao điểm của $TH$ với đường tròn $(STNM)$, ta có:
$$\widehat{NTM} = \widehat{NSM} = \widehat{MAD} = \widehat{MTH}$$
$\Rightarrow N$ và $P'$ đối xứng với nhau qua $BC \Rightarrow \widehat{BP'C} = \widehat{BNC}$.

Ta có: $SH \cdot SN = SE \cdot SF = SB \cdot SC \Rightarrow BHNC$ là tứ giác nội tiếp $\Rightarrow \widehat{BP'C} = \widehat{BNC} = \widehat{BHC} = 180^\circ - \widehat{BAC} \Rightarrow \widehat{BP'C} + \widehat{BAC} = 180^\circ$ nên $BACP'$ là tứ giác nội tiếp, suy ra $P \equiv P'$.

Mặt khác: $ME \perp IE \Rightarrow ME$ là tiếp tuyến của đường tròn $(I) \Rightarrow MC^2 = ME^2 = MN \cdot MA$
$$\Rightarrow \frac{MC}{MN} = \frac{MA}{MC} \Rightarrow \triangle CMN \sim \triangle AMC \text{ (c.g.c)} \Rightarrow \widehat{MAC} = \widehat{MCN} = \widehat{MCP} = \frac{1}{2}\text{sđ}\overset{\frown}{BP} = \widehat{BAP} \quad (3).$$

Ta lại có: $\widehat{MAC} = \widehat{FAK}$ (4) (do $\triangle AMC \sim \triangle AKF$).

Từ (3) và (4) suy ra $\widehat{BAP} = \widehat{FAK}$ nên ba điểm $A, K$ và $P$ thẳng hàng.
