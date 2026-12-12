---
layout: thtt_article
title: "Tính chất của hai tiếp tuyến cắt nhau trong một đường tròn"
slug: "01-tinh-chat-cua-hai-tiep-tuyen-cat-nhau-trong-mot-duong-tron"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn"
issue: 540
month: 6
year: 2022
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/540/01-tinh-chat-cua-hai-tiep-tuyen-cat-nhau-trong-mot-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/sec-danh-cho-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

*NGUYỄN ANH TUẤN (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)*

Trong quá trình giải toán, nếu biết vận dụng một số tính chất cơ bản sẽ giúp cho người học có một định hướng rõ ràng hơn. Bài viết này giới thiệu một số tính chất của hai cát tuyến cắt nhau trong một đường tròn và các ứng dụng.

## I. Tính chất

**Tính chất 1.** *Từ điểm $M$ nằm bên ngoài đường tròn $(O)$ kẻ hai cát tuyến $MAB$ và $MCD$ với đường tròn. Khi đó $\dfrac{MD}{MC} = \dfrac{DA \cdot DB}{CA \cdot CB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-tc1.svg' | relative_url }}" alt="Hình minh họa Tính chất 1">
</figure>

*Chứng minh.* Ta có $\triangle MBD \sim \triangle MCA\text{ (g.g)} \Rightarrow \dfrac{MD}{MA} = \dfrac{DB}{CA}$ và $\triangle MAD \sim \triangle MCB\text{ (g.g)} \Rightarrow \dfrac{MA}{MC} = \dfrac{DA}{CB}$.
Nhân vế theo vế: $\dfrac{MD}{MA} \cdot \dfrac{MA}{MC} = \dfrac{DA}{CB} \cdot \dfrac{DB}{CA}$ hay $\dfrac{MD}{MC} = \dfrac{DA \cdot DB}{CA \cdot CB}$.

**Tính chất 2.** *Từ điểm $M$ nằm bên trong đường tròn $(O)$ kẻ hai cát tuyến $AMB$ và $CMD$ với đường tròn. Khi đó $\dfrac{AM}{BM} = \dfrac{AD \cdot AC}{BC \cdot BD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-tc2.svg' | relative_url }}" alt="Hình minh họa Tính chất 2">
</figure>

*Chứng minh.* Ta có $\triangle MBD \sim \triangle MCA\text{ (g.g)} \Rightarrow \dfrac{AM}{DM} = \dfrac{AC}{DB}$ và $\triangle MAD \sim \triangle MCB\text{ (g.g)} \Rightarrow \dfrac{MD}{MB} = \dfrac{AD}{BC}$.
Nhân vế theo vế suy ra $\dfrac{MA}{MB} = \dfrac{AD \cdot AC}{BC \cdot BD}$.

**Tính chất 3.** *Từ điểm $M$ nằm bên ngoài đường tròn $(O)$ kẻ tiếp tuyến $MA$ và cát tuyến $MBC$ với đường tròn. Khi đó $\dfrac{MB}{MC} = \dfrac{BA^2}{CA^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-tc3.svg' | relative_url }}" alt="Hình minh họa Tính chất 3">
</figure>

*Chứng minh.* Ta có $\triangle MAB \sim \triangle MCA\text{ (g.g)} \Rightarrow \dfrac{MA}{MC} = \dfrac{MB}{MA} = \dfrac{BA}{CA} \Rightarrow \dfrac{MA}{MC} \cdot \dfrac{MB}{MA} = \left(\dfrac{BA}{CA}\right)^2$ hay $\dfrac{MB}{MC} = \left(\dfrac{AB}{CA}\right)^2$.

## II. Vận dụng

**Bài 1.** *Từ điểm $M$ nằm bên ngoài đường tròn $(O)$ kẻ các tiếp tuyến $MA, MB$ và cát tuyến $MCD$ với đường tròn ($A, B$ là các tiếp điểm, $MC$ nằm giữa hai tia $MA, MO$ và $MC < MD$). Gọi $K$ là trung điểm của $CD$, tia $OK$ cắt đường thẳng $AB$ tại $N$.*
a) *Chứng minh rằng $NC$ là tiếp tuyến của $(O)$.*
b) *Gọi $I$ là giao điểm của $AB$ và $CD$, chứng minh rằng $\dfrac{IA}{IB} = \dfrac{NA}{NB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b1.svg' | relative_url }}" alt="Hình vẽ Bài 1">
</figure>

**Lời giải.**
a) Gọi $H = AB \cap OM$, có $OM \perp AB$ nên $\triangle OHN \sim \triangle OKM\text{ (g.g)} \Rightarrow OH \cdot OM = OK \cdot ON$.
Mặt khác $OH \cdot OM = OA^2 = OC^2$, suy ra $OK \cdot ON = OC^2 \Rightarrow \triangle KOC \sim \triangle CON\text{ (c.g.c)} \Rightarrow \widehat{OCN} = \widehat{OKC} = 90^\circ \Rightarrow NC$ là tiếp tuyến của $(O)$.
b) Ta có $\triangle MCA \sim \triangle MAD \Rightarrow \dfrac{AC}{AD} = \dfrac{MC}{MA}$ và tương tự $\dfrac{BC}{BD} = \dfrac{MC}{MB}$, nên $\dfrac{AC}{AD} = \dfrac{BC}{BD}$ $(1)$ (do $MA = MB$).
Theo Tính chất 2 tại $I$: $\dfrac{IA}{IB} = \dfrac{AC \cdot AD}{BC \cdot BD} = \dfrac{AC^2}{BC^2}$ $(3)$.
Theo Tính chất 3 (cát tuyến $NAB$ và tiếp tuyến $NC$ tại $N$): $\dfrac{NA}{NB} = \dfrac{AC^2}{BC^2}$ $(4)$. Từ $(3)$ và $(4)$ suy ra $\dfrac{IA}{IB} = \dfrac{NA}{NB}$.

**Bài 2.** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Chứng minh rằng nếu $AB \cdot CD = AD \cdot BC$ thì các tiếp tuyến của đường tròn $(O)$ ở $A$ và $C$ cắt nhau tại một điểm (nếu có) nằm trên đường thẳng $BD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b2.svg' | relative_url }}" alt="Hình vẽ Bài 2">
</figure>

**Lời giải.** Gọi $M, N$ lần lượt là giao điểm của $BD$ với tiếp tuyến tại $A$ và tại $C$ của $(O)$. Theo Tính chất 3:
$$\frac{MB}{MD} = \frac{BA^2}{DA^2} \ (1), \qquad \frac{NB}{ND} = \frac{CB^2}{CD^2} \ (2).$$
Vì $AB \cdot CD = AD \cdot BC \Rightarrow \dfrac{AB^2}{AD^2} = \dfrac{BC^2}{CD^2}$, suy ra $\dfrac{MB}{MD} = \dfrac{NB}{ND} \Rightarrow \dfrac{MB}{MD - MB} = \dfrac{NB}{ND - NB} \Rightarrow MB = NB \Rightarrow M \equiv N$.

**Bài 3.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Trên tia đối của tia $AB$ lấy $M$ khác $A$. Qua $M$ vẽ các tiếp tuyến $MC, MD$ với $(O')$ ($C, D$ là các tiếp điểm và $C$ nằm ngoài $(O)$). Đường thẳng $AC$ cắt $(O)$ tại $P \ne A$, đường thẳng $AD$ cắt $(O)$ tại $Q \ne A$. Gọi $K = CD \cap PQ$. Chứng minh $KP = KQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b3.svg' | relative_url }}" alt="Hình vẽ Bài 3">
</figure>

**Lời giải.** Kéo dài $BK$ cắt $(O)$ tại $N$. Theo Tính chất 2 trong $(O)$: $\dfrac{KQ}{KP} = \dfrac{QN \cdot QB}{PN \cdot PB}$ $(1)$.
Ta có $\widehat{BDK} = \widehat{BAP} = \widehat{BQP} \Rightarrow BKQD$ nội tiếp $\Rightarrow \widehat{ADC} = \widehat{QBK} = \widehat{QPN}$, cùng với $\widehat{PNQ} = \widehat{DAC} \Rightarrow \triangle PNQ \sim \triangle DAC \Rightarrow \dfrac{QN}{PN} = \dfrac{AC}{AD}$ $(2)$.
Tương tự $\triangle QPB \sim \triangle DCB \Rightarrow \dfrac{QB}{PB} = \dfrac{DB}{CB}$ $(3)$.
Từ $(1), (2), (3)$ có $\dfrac{KQ}{KP} = \dfrac{AC}{AD} \cdot \dfrac{DB}{CB}$. Mặt khác $\dfrac{AC}{BC} = \dfrac{AD}{BD}$ (tương tự Bài 1), suy ra $\dfrac{KQ}{KP} = 1 \Rightarrow KQ = KP$.

**Bài 4.** *Cho đường tròn $(O; R)$ đường kính $AB$. $M$ là điểm đối xứng của $O$ qua $A$. Đường thẳng $d$ đi qua $M$ cắt $(O)$ tại $C$ và $D$ ($C$ nằm giữa $M$ và $D$). $AD$ cắt $BC$ tại $I$. Chứng minh rằng $\triangle IOA$ cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b4.svg' | relative_url }}" alt="Hình vẽ Bài 4">
</figure>

**Lời giải.** Kẻ $IE \perp AB$ ($E \in AB$). Theo Tính chất 1 với hai cát tuyến $CD, AB$ tại $M$:
$$\frac{AC \cdot AD}{BC \cdot BD} = \frac{MA}{MB} = \frac{R}{3R} = \frac{1}{3} \quad (1).$$
Kéo dài $CE$ cắt $(O)$ tại $F$. Vì $ACIE$ nội tiếp nên $\widehat{ICE} = \widehat{IAE} \Rightarrow \widehat{BD} = \widehat{DF} \Rightarrow \widehat{AD} = \widehat{AF} \Rightarrow BD = BF$ và $AD = AF$ $(2)$.
Theo Tính chất 2 tại $E$: $\dfrac{AE}{EB} = \dfrac{AC \cdot AF}{BC \cdot BF} = \dfrac{AC \cdot AD}{BC \cdot BD} = \dfrac{1}{3}$. Kết hợp $AE + EB = 2R$ được $AE = \dfrac{R}{2} = EO$. Do $IE \perp AO$ tại trung điểm $E$, $\triangle IAO$ cân tại $I$.

**Bài 5.** *Cho tứ giác $ABCD$ nội tiếp $(O)$, điểm $M$ nằm trên tia đối của tia $BD$ sao cho $MA, MC$ là hai tiếp tuyến của $(O)$. Tiếp tuyến tại $B$ của $(O)$ cắt $MC$ tại $N$ và cắt $CD$ tại $P$, $ND$ cắt $(O)$ tại $E$. Chứng minh ba điểm $A, P, E$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b5.svg' | relative_url }}" alt="Hình vẽ Bài 5">
</figure>

**Lời giải.** Gọi $K = CE \cap AD$. Theo định lí Menelaus đảo cho $\triangle CKD$, cần chứng minh $\dfrac{CP}{DP} \cdot \dfrac{DA}{KA} \cdot \dfrac{KE}{CE} = 1$ $(*)$.
Theo Tính chất 3: $\dfrac{CP}{DP} = \dfrac{CB^2}{DB^2}$. Tứ giác $ABCD$ điều hòa nên $AB \cdot CD = AD \cdot BC$, kết hợp định lí Ptolemy $AB \cdot CD + AD \cdot BC = AC \cdot BD$ cho $\dfrac{BC}{BD} = \dfrac{AC}{2AD}$. Tương tự cho tứ giác điều hòa $BCED$: $\dfrac{BC}{BD} = \dfrac{2CE}{DE}$.
Suy ra $\dfrac{CP}{DP} = \dfrac{AC}{2AD} \cdot \dfrac{2CE}{DE} = \dfrac{AC}{AD} \cdot \dfrac{CE}{DE}$. Thay vào $(*)$ trở thành $\dfrac{AC}{KA} = \dfrac{DE}{KE}$, đúng do $\triangle CAK \sim \triangle DEA$.

**Bài 6.** *Từ điểm $M$ nằm bên ngoài $(O)$ kẻ hai tiếp tuyến $MA, MB$ và hai cát tuyến $MCD, MEF$ ($MC < MD$, $ME < MF$). Chứng minh rằng đường thẳng $AB$ luôn đi qua giao điểm của hai đường thẳng $DE$ và $CF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b6.svg' | relative_url }}" alt="Hình vẽ Bài 6">
</figure>

**Lời giải.** Gọi $I = DE \cap AB$. Áp dụng Menelaus đảo cho $\triangle MED$, cần chứng minh $\dfrac{EI}{DI} \cdot \dfrac{DC}{MC} \cdot \dfrac{MF}{EF} = 1$.
Theo Tính chất 2 tại $I$: $\dfrac{EI}{DI} = \dfrac{EA \cdot EB}{DA \cdot DB}$. Tương tự Bài 5, vì $AEBF$ và $ACBD$ điều hòa nên $\dfrac{AE}{EF} = \dfrac{AB}{2BF}$ và $\dfrac{CD}{BD} = \dfrac{2AC}{AB} \Rightarrow \dfrac{AE}{EF} \cdot \dfrac{CD}{BD} = \dfrac{AC}{BF}$.
Lại có $\triangle MAC \sim \triangle MDA \Rightarrow \dfrac{AC}{AD} = \dfrac{MC}{MA} = \dfrac{MC}{MB}$, và $\triangle EBM \sim \triangle BFM \Rightarrow \dfrac{EB}{BF} = \dfrac{MB}{MF}$. Nhân lại ta thu được đẳng thức Menelaus bằng $1$, suy ra $C, I, F$ thẳng hàng.

**Bài 7.** *Cho tam giác $ABC$ nội tiếp $(O)$ và ngoại tiếp $(I)$, $D$ là tiếp điểm của $(I)$ với $BC$. Đường thẳng qua $I$ vuông góc với $IA$ cắt $AB, AC$ tại $E, F$. Đường tròn ngoại tiếp $\triangle AEF$ cắt $(O)$ tại điểm thứ hai là $K$. Đường thẳng $KD$ cắt $(O)$ tại điểm thứ hai $R$. Chứng minh rằng:*
a) $\dfrac{KB}{KC} = \left(\dfrac{BI}{CI}\right)^2$;
b) *$RA$ đi qua trung điểm của $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-01-b7.svg' | relative_url }}" alt="Hình vẽ Bài 7">
</figure>

**Lời giải.**
a) $\triangle BEK \sim \triangle CFK\text{ (g.g)} \Rightarrow \dfrac{KB}{KC} = \dfrac{BE}{CF}$ $(1)$.
Lại có $\triangle BEI \sim \triangle BIC \sim \triangle IFC \Rightarrow \dfrac{BE}{IF} = \dfrac{EI}{FC} = \dfrac{BI}{IC} \Rightarrow \dfrac{BE}{FC} = \left(\dfrac{BI}{IC}\right)^2$ $(2)$ (vì $EI = IF$). Từ $(1), (2)$ suy ra $\dfrac{KB}{KC} = \left(\dfrac{BI}{CI}\right)^2$ $(3)$.
b) Gọi $M = BC \cap AR$, $H$ đối xứng với $D$ qua $I$, kẻ $PQ \perp IH$ ($P \in AB, Q \in AC$). Theo Tính chất 2:
$$\frac{BM}{CM} = \frac{BA \cdot BR}{CA \cdot CR} \ (4), \qquad \frac{BD}{CD} = \frac{BK \cdot BR}{CK \cdot CR} \ (5).$$
Ta có $\triangle BDI \sim \triangle BIP \Rightarrow BI^2 = BD \cdot BP$, tương tự $CI^2 = CQ \cdot CD$, suy ra $\left(\dfrac{BI}{CI}\right)^2 = \dfrac{BD \cdot BP}{CQ \cdot CD}$ $(6)$.
Từ $(3), (5), (6)$ suy ra $\dfrac{BR}{CR} = \dfrac{CQ}{BP}$. Vì $PQ \parallel BC$ nên $\dfrac{AB}{PB} = \dfrac{AC}{CQ}$, thay vào $(4)$ được $\dfrac{BM}{CM} = 1 \Rightarrow BM = CM$.
