---
layout: thtt_article
title: "Chứng minh hai góc bằng nhau (Kỳ 1)"
slug: "chung-minh-hai-goc-bang-nhau-ky-1"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 571
month: 1
year: 2025
magazine_pages: "12–17"
pages: "12–17"
lang: vi
permalink: /thtt/571/chung-minh-hai-goc-bang-nhau-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Một công cụ rất quen thuộc để phát hiện hoặc chứng minh hai góc bằng nhau là tứ giác nội tiếp đường tròn. Tuy nhiên, trong Chương trình Giáo dục phổ thông 2018 (các bộ sách *Kết nối tri thức với cuộc sống*, *Chân trời sáng tạo*, ...), nội dung tứ giác nội tiếp được trình bày vào cuối lớp 9 và phần dấu hiệu nhận biết không còn đầy đủ như chương trình 2006. Điều này gây không ít khó khăn cho giáo viên khi xây dựng đề kiểm tra cuối kỳ, đề thi chọn học sinh giỏi hay bồi dưỡng hình học. Bài viết giới thiệu cách chứng minh và nhận diện hai góc bằng nhau mà không cần dùng đến khái niệm tứ giác nội tiếp.

## I. LÝ THUYẾT

**1) Khái niệm tứ giác có hai đỉnh liên tiếp cùng nhìn một cạnh dưới hai góc bằng nhau**

Cho tứ giác $ABCD$ có $\widehat{DAC} = \widehat{DBC}$, khi đó ta nói hai đỉnh $A$ và $B$ cùng nhìn cạnh $CD$ dưới hai góc bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác ABCD có góc DAC bằng góc DBC">
  <figcaption>Hình 1</figcaption>
</figure>

**2) Dấu hiệu nhận biết và tính chất**

**2.1)** *Nếu một tứ giác có hai đỉnh liên tiếp cùng nhìn một cạnh dưới hai góc bằng nhau thì:*
a) *Hai đỉnh liên tiếp còn lại cũng nhìn một cạnh dưới hai góc bằng nhau.*
b) *Góc ngoài tại một đỉnh bằng góc trong đối diện với góc kề của nó và tổng số đo hai góc đối bằng $180^\circ$.*

*Chứng minh.*
- **TH1:** Tứ giác là hình chữ nhật thì kết luận hiển nhiên đúng.
- **TH2:** Tứ giác không phải là hình chữ nhật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh tính chất 2.1">
  <figcaption>Hình 2</figcaption>
</figure>

Xét tứ giác $ABCD$ có $\widehat{DAC} = \widehat{DBC}$, gọi $E = AC \cap BD$ và $F = AD \cap BC$ (Hình 2). Ta có:
$$\triangle AED \sim \triangle BEC\ \text{(g.g)} \Rightarrow \widehat{BCA} = \widehat{BDA},\ \frac{AE}{BE} = \frac{DE}{CE} \Rightarrow \widehat{ABD} = \widehat{ACD} \text{ và } \widehat{BAC} = \widehat{BDC}.$$

Vì $\widehat{BCA} = \widehat{BDA} \Rightarrow \triangle FBD \sim \triangle FAC\ \text{(g.g)} \Rightarrow \dfrac{FB}{FA} = \dfrac{FD}{FC} \Rightarrow \triangle FBA \sim \triangle FDC\ \text{(c.g.c)} \Rightarrow \widehat{FBA} = \widehat{FDC}$. Mà $\widehat{FBA} + \widehat{ABC} = 180^\circ$ (kề bù) nên $\widehat{ADC} + \widehat{ABC} = 180^\circ$.

**2.2)** *Nếu một tứ giác có tổng số đo hai góc đối bằng $180^\circ$ thì hai đỉnh liên tiếp cùng nhìn một cạnh dưới hai góc bằng nhau.*

*Chứng minh.*
- **TH1:** Tứ giác là hình chữ nhật thì hiển nhiên đúng.
- **TH2:** Tứ giác không phải là hình chữ nhật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh dấu hiệu 2.2">
  <figcaption>Hình 3</figcaption>
</figure>

Xét tứ giác $ABCD$ có $\widehat{ABC} + \widehat{ADC} = 180^\circ$ (Hình 3). Gọi $F = AD \cap BC$. Vì $\widehat{ABC} + \widehat{ABF} = 180^\circ$ (kề bù) và $\widehat{ABC} + \widehat{ADC} = 180^\circ$ nên $\widehat{ADC} = \widehat{ABF}$. Suy ra $\triangle FAB \sim \triangle FCD\ \text{(g.g)} \Rightarrow \widehat{ADB} = \widehat{ACB}$; áp dụng 2.1) thu được $\widehat{ABD} = \widehat{ACD},\ \widehat{DAC} = \widehat{DBC}$ và $\widehat{BAC} = \widehat{BDC}$.

## II. BÀI TẬP ÁP DỤNG

**Bài 1 (Lớp 8).** *Cho tam giác $ABC$ vuông cân tại $A$. Trên $AB, AC$ lần lượt lấy các điểm $M, N$ sao cho $AM = AN$. Gọi $P, Q$ lần lượt là chân các đường vuông góc hạ từ $M$ xuống $BN$ và $BC$. Chứng minh:*
a) $\widehat{APN} = 45^\circ$;
b) *Ba điểm $A, P, Q$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-4.svg' | relative_url }}" alt="Hình 4 — Bài 1">
  <figcaption>Hình 4</figcaption>
</figure>

a) Vì $AM = AN$ nên $\triangle AMN$ vuông cân tại $A \Rightarrow \widehat{AMN} = \widehat{ANM} = 45^\circ$. Xét tứ giác $AMPN$ có $\widehat{MAN} + \widehat{MPN} = 90^\circ + 90^\circ = 180^\circ \Rightarrow \widehat{APN} = \widehat{AMN} = 45^\circ$.

b) Xét tứ giác $BMPQ$ có $\widehat{BQM} = \widehat{BPM} = 90^\circ \Rightarrow \widehat{MBQ} + \widehat{MPQ} = 180^\circ \Rightarrow \widehat{MPQ} = 180^\circ - \widehat{MBQ} = 180^\circ - 45^\circ = 135^\circ$.
Mặt khác $\widehat{MPA} = \widehat{MNA} = 45^\circ$ (do tứ giác $AMPN$ có $\widehat{MAN} + \widehat{MPN} = 180^\circ$). Từ đó $\widehat{MPQ} + \widehat{MPA} = 135^\circ + 45^\circ = 180^\circ$, nên ba điểm $A, P, Q$ thẳng hàng.

**Bài 2 (Toán 8).** *Cho tam giác $ABC$ vuông tại $A$. Tia phân giác của góc $\widehat{ACB}$ cắt cạnh $AB$ tại $D$. Kẻ $BE \perp CD$ tại $E$. Qua $B$ kẻ đường thẳng song song với $AC$ cắt $AE$ tại $F$, $CF$ cắt $AB$ tại $G$. Kẻ $DH \perp BC$ tại $H$. Chứng minh $AB$ là tia phân giác của góc $\widehat{FAH}$ và $GH \parallel AC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-5.svg' | relative_url }}" alt="Hình 5 — Bài 2">
  <figcaption>Hình 5</figcaption>
</figure>

Xét tứ giác $AEBC$ có $\widehat{BEC} = \widehat{BAC} = 90^\circ \Rightarrow \widehat{BAE} = \widehat{BCE}$.
Xét tứ giác $ADHC$ có $\widehat{DAC} + \widehat{DHC} = 90^\circ + 90^\circ = 180^\circ \Rightarrow \widehat{DAH} = \widehat{BCE}$.
Suy ra $\widehat{BAE} = \widehat{DAH}$, nên $AB$ là tia phân giác của $\widehat{FAH}$.

Lại có:
- Từ tứ giác $AEBC$: $\widehat{BEC} = \widehat{BAC} = 90^\circ \Rightarrow \widehat{ACB} = \widehat{BEF}$ (1).
- Từ tứ giác $ADHC$: $\widehat{DAC} + \widehat{DHC} = 180^\circ \Rightarrow \widehat{BDH} = \widehat{ACB}$ (2).
- Từ tứ giác $DHBE$: $\widehat{DHB} + \widehat{DEB} = 180^\circ \Rightarrow \widehat{BDH} = \widehat{BEH}$ (3).

Từ (1), (2), (3) suy ra $\widehat{BEF} = \widehat{BEH}$.

Ta có $\widehat{EBA} = \widehat{ECA} = \widehat{ECB} = \widehat{EAB} \Rightarrow \triangle EAB$ cân tại $E \Rightarrow EB = EA$ (4).
Vì $BF \parallel AC \Rightarrow \widehat{ABF} = \widehat{BAC} = 90^\circ$. Ta có $90^\circ = \widehat{EBA} + \widehat{EBF} = \widehat{FAB} + \widehat{AFB}$ và $\widehat{EBA} = \widehat{EAB}$ nên $\widehat{EBF} = \widehat{EFB} \Rightarrow \triangle EBF$ cân tại $E \Rightarrow EF = EB$ (5).
Từ (4) và (5) suy ra $EF = EB = EA$.

Vì $\triangle DAC = \triangle DHC$ (cạnh huyền – góc nhọn) nên $DC$ là đường trung trực của $AH \Rightarrow EA = EH$. Từ $\widehat{BEF} = \widehat{BEH}$ và $EF = EB = EA = EH$ suy ra $\triangle BEH = \triangle BEF$ (c.g.c) $\Rightarrow BH = BF$.
Vì $BF \parallel AC$ nên $\dfrac{BF}{AC} = \dfrac{BG}{GA} \Rightarrow \dfrac{BH}{HC} = \dfrac{BG}{GA}$ (do $BH = BF$ và $AC = HC$) $\Rightarrow HG \parallel AC$.

**Bài 3 (Lớp 8).** *Cho hình vuông $ABCD$ có $O$ là giao điểm của hai đường chéo. Gọi $M$ là trung điểm của cạnh $BC$, $E$ là chân đường vuông góc kẻ từ $D$ xuống $AM$ và $N$ là trung điểm của $DE$. Chứng minh rằng $\widehat{ANO} = 90^\circ$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-6.svg' | relative_url }}" alt="Hình 6 — Bài 3">
  <figcaption>Hình 6</figcaption>
</figure>

Kéo dài $DE$ cắt cạnh $AB$ tại $I$, ta có $\triangle ADI = \triangle BAM$ (g.c.g) $\Rightarrow AI = BM = \dfrac{BC}{2} = \dfrac{AB}{2} \Rightarrow I$ là trung điểm của $AB \Rightarrow IO$ là đường trung bình của $\triangle ABD \Rightarrow OI \parallel AD \Rightarrow OI \perp AB$.

Gọi $K = AM \cap DC$, ta có $\triangle ABM = \triangle KCM$ (g.c.g) $\Rightarrow CK = AB = CD \Rightarrow CN$ là đường trung bình của $\triangle DEK \Rightarrow CN \parallel KE \Rightarrow CN \perp DE$.

Xét tứ giác $DNOC$ có $\widehat{DNC} = \widehat{DOC} = 90^\circ \Rightarrow \widehat{NDC} = \widehat{NOA}$. Mặt khác $AB \parallel DC \Rightarrow \widehat{NDC} = \widehat{NIA}$ (so le trong). Do đó $\widehat{NIA} = \widehat{NOA}$. Tứ giác $ANOI$ có $\widehat{NIA} = \widehat{NOA} \Rightarrow \widehat{ANO} + \widehat{AIO} = 180^\circ \Rightarrow \widehat{ANO} = 180^\circ - \widehat{AIO} = 180^\circ - 90^\circ = 90^\circ$.

**Bài 4 (Lớp 8)** *(Đề khảo sát CLB Toán 9, Q. Cầu Giấy, Hà Nội, năm học 2022–2023).* *Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$ ($H \in BC$).*
a) *Chứng minh $BH \cdot BC = BA^2$.*
b) *Gọi $D$ là điểm đối xứng với $A$ qua $B$, $E$ là điểm đối xứng với $A$ qua $H$. Chứng minh $\triangle BHD \sim \triangle BDC$.*
c) *Gọi $I = AE \cap CD$, $K \in AD$ sao cho $IK \perp CD$. Chứng minh $\dfrac{HI}{HA} = \dfrac{CI}{CD}$ và $HK \perp HD$.*

**Hướng dẫn giải câu c.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-7.svg' | relative_url }}" alt="Hình 7 — Bài 4">
  <figcaption>Hình 7</figcaption>
</figure>

- Ta có:
$$\frac{HI}{HA} = \frac{CI}{CD} \iff \frac{HI}{HE} = \frac{CI}{CD} \iff \frac{HI}{HE - HI} = \frac{CI}{CD - CI} \iff \frac{HI}{EI} = \frac{CI}{ID},$$
đẳng thức này đúng vì $DE \parallel HC$.

- Ta có $HK \perp HD \iff \widehat{KHD} = \widehat{KID} \iff \widehat{KIH} = \widehat{KDH}$. Vì $\triangle HBD \sim \triangle DBC \Rightarrow \widehat{BHD} = \widehat{BDC}$, mà $\widehat{BHD} = \widehat{HDE}$ nên $\widehat{KDH} = \widehat{EDI} = \widehat{HCI}$. Do đó ta cần chứng minh $\widehat{KIH} = \widehat{HCI}$, điều này đúng vì hai góc cùng bù với $\widehat{HIC}$.

**Bài 5 (Lớp 8)** *(Đề thi HSG Toán 9 vòng 2, ĐHSP Hà Nội, năm học 2023–2024).* *Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm của $BC$ và $D$ là điểm bất kì trên cạnh $AB$ ($D \ne A, B$). Trên cạnh $CD$ lấy các điểm $E, F$ sao cho $AE \perp CD$ và $AE = CF$.*
a) *Chứng minh $AC \cdot AD = CF \cdot CD$.*
b) *Chứng minh $\triangle MEF$ vuông cân.*
c) *Tính góc $\widehat{ACD}$ biết $S_{ABC} = 4 S_{MEF}$.*

**Hướng dẫn giải câu b, c.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-8.svg' | relative_url }}" alt="Hình 8 — Bài 5">
  <figcaption>Hình 8</figcaption>
</figure>

b) Xét tứ giác $AEMC$ có $\widehat{AEC} = \widehat{AMC} = 90^\circ \Rightarrow \widehat{EAM} = \widehat{ECM} \Rightarrow \triangle AEM = \triangle CFM$ (c.g.c) $\Rightarrow ME = MF$.
Đồng thời $\widehat{EMC} + \widehat{EAC} = 180^\circ \Rightarrow \widehat{EMC} + \widehat{ADC} = 180^\circ \Rightarrow \widehat{EMC} = \widehat{BDC}$. Vậy $\triangle MEF$ vuông cân tại $M$.

c) Gọi $N$ là trung điểm của $AC$, ta có $EN = MN = \dfrac{AC}{2}$ (1). Vì $S_{ABC} = 4 S_{MEF} \Rightarrow \dfrac{AB^2}{2} = 4 \cdot \dfrac{ME^2}{2} \Rightarrow \dfrac{AB}{2} = ME$ (2). Từ (1) và (2) suy ra $\triangle MEN$ đều $\Rightarrow \widehat{MEN} = 60^\circ \Rightarrow \widehat{ACD} = \widehat{NEC} = \widehat{MEN} - \widehat{MEC} = 60^\circ - 45^\circ = 15^\circ$.

**Bài 6 (Lớp 8)** *(Đề thi chọn đội tuyển HSG lớp 9, THPT chuyên Hà Nội – Amsterdam, vòng 2, năm học 2023–2024).* *Cho tam giác $ABC$ cân tại $A$ ($\widehat{BAC} < 90^\circ$), $D$ là chân đường cao hạ từ $A$ xuống $BC$, đường thẳng qua $B$ vuông góc với $AB$ cắt $AD$ tại $O$. Lấy $M$ bất kì trên đoạn $DC$ ($M \ne D, C$), $N$ là trung điểm của $AM$, điểm $P$ nằm trong $\triangle ADB$ sao cho $OB = OP$ và $\widehat{OPN} = 90^\circ$, trên tia $AP$ lấy điểm $Q \ne P$ sao cho $OP = OQ$.*
a) *Chứng minh $AP \cdot AQ - MB \cdot MC = AM^2$.*
b) *Chứng minh $\widehat{APM} = 90^\circ$.*
c) *Các đường trung trực của $PB$ và $PC$ cắt $PM$ lần lượt tại $K, L$. Chứng minh $\triangle AKL$ cân.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-9.svg' | relative_url }}" alt="Hình 9 — Bài 6 (câu a, b)">
  <figcaption>Hình 9</figcaption>
</figure>

a) Ta có $MB \cdot MC = (BD + DM)(CD - DM) = BD^2 - DM^2 = (AB^2 - AD^2) - (AM^2 - AD^2) = AB^2 - AM^2$.
Do đó:
$$AP \cdot AQ - MB \cdot MC = AM^2 \iff AP \cdot AQ = AB^2 \iff AP \cdot AQ = AD \cdot AO \quad (\text{do } AB^2 = AD \cdot AO)$$
$$\iff \frac{AP}{AD} = \frac{AO}{AQ} \iff \triangle PAD \sim \triangle OAQ \iff \widehat{PDA} = \widehat{OQA} \iff \widehat{OQD} = \widehat{OPD}.$$

Điều này đúng vì $OQ^2 = OB^2 = OD \cdot OA \Rightarrow \triangle OQD \sim \triangle OAQ \Rightarrow \widehat{OQD} = \widehat{OAQ}$ và $OP^2 = OB^2 = OD \cdot OA \Rightarrow \triangle OPD \sim \triangle OAP \Rightarrow \widehat{OPD} = \widehat{OAP}$.

b) Kẻ $PH \perp ON$ ($H \in ON$), ta có:
$$\widehat{MPA} = 90^\circ \iff PN = \frac{AM}{2} \iff PN = AN \iff PN^2 = AN^2 \iff NH \cdot NO = AN^2$$
$$\iff \frac{NH}{AN} = \frac{AN}{NO} \iff \triangle HNA \sim \triangle ANO \iff \widehat{NHA} = \widehat{NAO} \iff \widehat{NHA} = \widehat{NDA}$$
$$\iff \widehat{OHD} = \widehat{OAN} \iff \triangle ODN \sim \triangle OHA \iff \frac{OD}{ON} = \frac{OH}{OA} \iff OD \cdot OA = ON \cdot OH,$$
đúng do $ON \cdot OH = OP^2 = OB^2 = OD \cdot OA$.

c) *(Xem Hình 10)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-10.svg' | relative_url }}" alt="Hình 10 — Bài 6 (câu c)">
  <figcaption>Hình 10</figcaption>
</figure>

Ta có $90^\circ = \widehat{ACL} + \widehat{LCO} = \widehat{OPL} + \widehat{OPQ}$ và $\widehat{LCO} = \widehat{OPL}$ (vì $OL$ là trung trực của $PC$) nên $\widehat{ACL} = \widehat{OPQ}$. Mà $\widehat{OPQ} = \widehat{OQP} = \widehat{ADP} = \widehat{AMP}$, suy ra $\widehat{ACL} = \widehat{AMP} \Rightarrow \widehat{CAL} = \widehat{BMK}$ (1).

Mặt khác $AB^2 = AP \cdot AQ \Rightarrow \triangle BAP \sim \triangle QAB$ (c.g.c) $\Rightarrow \widehat{APB} = \widehat{ABQ} \Rightarrow \widehat{APK} + \widehat{KPB} = \widehat{ABO} + \widehat{OBQ} = 90^\circ + \widehat{OBQ} \Rightarrow \widehat{KPB} = \widehat{OBQ} \Rightarrow \widehat{KBP} = \widehat{OQB}$.
Suy ra $\widehat{KBA} + \widehat{PBA} = \widehat{OQA} + \widehat{BQA}$, mà $\widehat{PBA} = \widehat{BQA}$ nên $\widehat{KBA} = \widehat{OQA} = \widehat{PDA} = \widehat{PMA} = \widehat{ACL} = \widehat{AMP} \Rightarrow \widehat{BMK} = \widehat{BAK}$ (2).

Từ (1) và (2) suy ra $\triangle ALC = \triangle AKB$ (g.c.g) $\Rightarrow LC = KB$. Theo tính chất đường trung trực ta có $KB = KP$ và $LC = PL$, suy ra $KP = PL \Rightarrow \triangle AKL$ cân tại $A$.

**Bài 7 (Lớp 8).** *Cho hình vuông $ABCD$ có $O = AC \cap BD$, điểm $M$ nằm giữa $B$ và $C$. Hai đường thẳng $AM$ và $CD$ cắt nhau tại $P$, hai đường thẳng $DM$ và $AB$ cắt nhau tại $K$.*
a) *Chứng minh $\triangle BCK \sim \triangle CPB$.*
b) *Kẻ $CH \perp BP$ ($H \in BP$), $AB \cap CH = K$. Chứng minh $D, M, K$ thẳng hàng.*
c) *Tia phân giác trong góc $\widehat{CBK}$ cắt $MH$ tại $R$. Chứng minh $\triangle BRK$ vuông cân.*
d) *Các đường thẳng vuông góc với $OH$ kẻ từ $O$ và $H$ cắt $AB$ lần lượt tại $X, Y$. Lấy $Q$ thuộc tia đối của tia $BC$ sao cho $BQ = CM$. Gọi $N = DK \cap QR$. Chứng minh $\widehat{YXN} = \widehat{YMN}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-11.svg' | relative_url }}" alt="Hình 11 — Bài 7">
  <figcaption>Hình 11</figcaption>
</figure>

a) $\triangle BCK \sim \triangle CPB \iff \dfrac{BC}{BK} = \dfrac{CP}{CB} \iff \dfrac{CD}{BK} = \dfrac{CP}{AB}$, đúng vì theo hệ quả định lí Thales ta có $\dfrac{CD}{BK} = \dfrac{CM}{BM}$ và $\dfrac{CM}{BM} = \dfrac{CP}{AB}$.

b) Ta có $BO \cdot BD = BC^2 = BP \cdot BH \Rightarrow \dfrac{BO}{BP} = \dfrac{BH}{BD} \Rightarrow \triangle OBH \sim \triangle PBD$ (c.g.c) $\Rightarrow \widehat{BHO} = \widehat{BDP} = 45^\circ \Rightarrow \widehat{BHO} = \widehat{CHO} = 45^\circ$.
Gọi $M' = OH \cap BC \Rightarrow \dfrac{CH}{BH} = \dfrac{CM'}{BM'}$. Mà $\triangle CHB \sim \triangle PCB \Rightarrow \dfrac{CH}{BH} = \dfrac{PC}{BC}$, do đó $\dfrac{CM'}{BM'} = \dfrac{PC}{BC} = \dfrac{PC}{AB} = \dfrac{CM}{BM} \Rightarrow CM' = CM \Rightarrow M \equiv M'$.
Ta có $D, M, K$ thẳng hàng $\iff \triangle BKM \sim \triangle CDM \iff \dfrac{BK}{CD} = \dfrac{BM}{CM}$ $(*)$. Vì $\triangle BHK \sim \triangle CHB$ (g.g) $\Rightarrow \dfrac{BK}{CD} = \dfrac{BH}{CH}$ (1), mà $HM$ là phân giác trong $\widehat{BHC}$ nên $\dfrac{BM}{CM} = \dfrac{BH}{CH}$ (2). Từ (1) và (2) suy ra $(*)$.

c) Ta có $\widehat{RHK} = \widehat{CHO} = 45^\circ = \widehat{RBK} \Rightarrow \widehat{RKB} = \widehat{BHO} = 45^\circ \Rightarrow \triangle RBK$ vuông cân tại $R$.

d) Ta có $\widehat{XOH} = \widehat{BOC} = 90^\circ \Rightarrow \widehat{XOB} = \widehat{MOC} \Rightarrow \triangle OBX = \triangle OCM$ (g.c.g) $\Rightarrow BX = CM = BQ$.
Tứ giác $HMBY$ có $\widehat{MBY} = \widehat{MHY} = 90^\circ \Rightarrow \widehat{BYM} = \widehat{BHM} = 45^\circ \Rightarrow \triangle BYM$ vuông cân tại $B \Rightarrow BY = BM \Rightarrow XY = XB + BY = MC + BM = BC$.

Ta có $\widehat{ABD} = \widehat{BYM} = 45^\circ \Rightarrow MY \parallel BD \Rightarrow \dfrac{KY}{YM} = \dfrac{BK}{BD} = \dfrac{KR\sqrt{2} }{BC\sqrt{2} } = \dfrac{KR}{XY} \Rightarrow \triangle YKR \sim \triangle MYX$ (c.g.c) $\Rightarrow \widehat{KRY} = \widehat{YXM}$ (3).
Lấy $N'$ trên tia $KD$ sao cho $\widehat{KN'Y} = \widehat{YXM}$ (4). Từ (3) và (4) suy ra $\widehat{KN'Y} = \widehat{KRY} \Rightarrow \widehat{YN'R} + \widehat{YKR} = 180^\circ \Rightarrow \widehat{YN'R} = 135^\circ$.

Ta có $\triangle XBM = \triangle QBY$ (c.g.c) $\Rightarrow \widehat{MQY} = \widehat{MXY} = \widehat{KRY} = \widehat{KN'Y}$. Xét tứ giác $QMN'Y$ có $\widehat{MQY} = \widehat{KN'Y} \Rightarrow \widehat{YN'Q} = \widehat{YMQ} = 45^\circ$.
Do đó $\widehat{YN'R} + \widehat{YN'Q} = 135^\circ + 45^\circ = 180^\circ$ nên $Q, N', R$ thẳng hàng $\Rightarrow N \equiv N'$. Xét tứ giác $XMNY$ có $\widehat{KNY} = \widehat{YXM} \Rightarrow \widehat{YXN} = \widehat{YMN}$.

*Nhận xét.*
1) Bài 5 thực chất là đề tuyển sinh vào lớp 10 chuyên Toán TP. Hà Nội năm học 2024–2025 được phát biểu lại phù hợp kiến thức lớp 8.
2) Từ câu d) của Bài 7 có thể suy ra $XN$ đi qua trung điểm của $MY$ và $XN \parallel OP$.

*Chứng minh (Hình 12).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-05-12.svg' | relative_url }}" alt="Hình 12 — Nhận xét Bài 7">
  <figcaption>Hình 12</figcaption>
</figure>

- Gọi $F = XN \cap MY,\ T = XN \cap BD$. Ta có $\widehat{YXF} = \widehat{YMN} = \widehat{BDM} \Rightarrow \triangle XYF \sim \triangle DBM$ (g.g) $\Rightarrow \dfrac{YF}{BM} = \dfrac{XY}{BD} \Rightarrow \dfrac{YF}{MY/\sqrt{2} } = \dfrac{BC}{BC\sqrt{2} } \Rightarrow MY = 2YF$.
- Ta có $\widehat{YXM} = \widehat{BOM} = \widehat{BPD} \Rightarrow \triangle YXM \sim \triangle DPB$ (g.g) $\Rightarrow \dfrac{XY}{DP} = \dfrac{YM}{BD} = \dfrac{2FY}{2OD} = \dfrac{FY}{OD} \Rightarrow \triangle XYF \sim \triangle PDO$ (c.g.c) $\Rightarrow \widehat{DOP} = \widehat{YFX}$. Mà $BD \parallel MY \Rightarrow \widehat{YFX} = \widehat{DTF}$ nên $\widehat{DOP} = \widehat{DTF} \Rightarrow XN \parallel OP$.

*(Kỳ sau đăng tiếp)*
