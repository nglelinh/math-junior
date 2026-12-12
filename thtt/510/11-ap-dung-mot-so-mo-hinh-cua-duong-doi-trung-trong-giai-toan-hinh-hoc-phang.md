---
layout: thtt_article
title: "Áp dụng một số mô hình của đường đối trung trong giải toán hình học phẳng"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Diễn đàn dạy học toán"
author: "Phạm Đoan Ngọc"
pages: "37–42"
permalink: /thtt/510/ap-dung-mot-so-mo-hinh-cua-duong-doi-trung-trong-giai-toan-hinh-hoc-phang/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Mục Diễn đàn dạy học toán">
</figure>

*Phạm Đoan Ngọc* (GV Trường THPT chuyên Lý Tự Trọng, Cần Thơ)

Mô hình **đường đối trung** là công cụ mạnh giúp định hướng lời giải cho nhiều bài toán hình học phẳng olympiad. Bài viết hệ thống hóa hai mô hình cơ bản nhất của đường đối trung — **mô hình đường đối song** và **mô hình cực và đối cực** — kèm theo $10$ thí dụ áp dụng chọn lọc.

### Bài toán 1 (Mô hình đường đối song)

Cho tam giác $ABC$. Các điểm $D \in AB,\; E \in AC$ sao cho $DE$ là đường đối song của $BC$ (tức tứ giác $BCED$ nội tiếp), và $N \in DE$. Chứng minh rằng $AN$ là đường đối trung của tam giác $ABC$ khi và chỉ khi $N$ là trung điểm của $DE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-09-duong-doi-trung-bt1.svg' | relative_url }}" alt="Mô hình đường đối song của đường đối trung">
  <figcaption>Mô hình đường đối song (Bài toán 1).</figcaption>
</figure>

**Chứng minh.** Gọi $M$ là trung điểm của $BC$. Đường thẳng $AN$ là đường đối trung của $\triangle ABC$ khi và chỉ khi $\widehat{DAN} = \widehat{CAM} \iff \triangle ADN \sim \triangle ACM$ (vì $\widehat{ADN} = \widehat{ACB}$). Do $M$ là trung điểm $BC$, điều này tương đương với $N$ là trung điểm của $DE$.

*Kết luận:* Đường đối trung xuất phát từ $A$ của $\triangle ABC$ là quỹ tích trung điểm các đoạn đối song $DE$ của $BC$, đồng thời cũng là trung tuyến của $\triangle ADE$.

---

**Thí dụ 1.** Cho $\triangle ABC$ nội tiếp $(O)$ có đường đối trung $AE$ ($E \in BC$), $K \in AE$. Qua $K$ kẻ $d_1 \parallel AB$ cắt $AC$ tại $I$, và $d_2 \parallel AC$ cắt $AB$ tại $J$. Chứng minh rằng $IJ \perp AO$.

**Lời giải.** Tứ giác $AIKJ$ là hình bình hành nên $AE$ đi qua trung điểm của $IJ$. Vì $AE$ là đường đối trung của $\triangle ABC$, theo Bài toán 1 suy ra $IJ$ đối song với $BC$, tức là $IJ$ song song với tiếp tuyến tại $A$ của $(O)$. Vậy $IJ \perp AO$.

**Thí dụ 2.** Cho $\triangle ABC$ nhọn, không cân, $M$ là trung điểm $BC$. Lấy $D, E \in AM$ sao cho $AD = BD$ và $AE = EC$. Gọi $F = BD \cap CE$. Một đường tròn qua $B, C$ cắt $AB, AC$ lần lượt tại $H, K$. Chứng minh rằng $AF$ đi qua trung điểm của $HK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-10-duong-doi-trung-vd2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2">
  <figcaption>Hình vẽ Thí dụ 2.</figcaption>
</figure>

**Lời giải.** Do $HK$ đối song với $BC$, ta chỉ cần chứng minh $AF$ là đường đối trung của $\triangle ABC$, tức là $\widehat{FAC} = \widehat{BAD}$.
- Định lí sin cho $\triangle AFB, \triangle AFC$ và $\triangle ABM, \triangle ACM$ (chú ý $\widehat{ABF} = \widehat{BAD},\; \widehat{ACF} = \widehat{CAD},\; BM = MC$):
  $$\frac{AC}{AB} \cdot \frac{\sin\widehat{AFB}}{\sin\widehat{AFC}} = \frac{\sin\widehat{BAD}}{\sin\widehat{CAD}} = \frac{AC}{AB} \implies \sin\widehat{AFB} = \sin\widehat{AFC} \implies \widehat{AFB} = \widehat{AFC}.$$
- Lại có $\widehat{BFC} = \widehat{FDE} + \widehat{FED} = 2\widehat{BAD} + 2\widehat{EAC} = 2\widehat{BAC} = \widehat{BOC}$, suy ra $\widehat{AFB} + \widehat{AFC} = 360^\circ - 2\widehat{BAC} \Rightarrow \widehat{AFC} = 180^\circ - \widehat{BAC}$. Do đó $\widehat{FAC} + \widehat{FCA} = \widehat{BAC} = \widehat{BAD} + \widehat{CAD}$, mà $\widehat{FCA} = \widehat{CAD}$ nên $\widehat{FAC} = \widehat{BAD}$.

Vậy $AF$ là đường đối trung của $\triangle ABC$, suy ra $AF$ đi qua trung điểm của $HK$.

**Thí dụ 3 (USAMO 2008).** Với giả thiết như Thí dụ 2, gọi $N, P$ lần lượt là trung điểm $AB, AC$ và $O$ là tâm $(ABC)$. Chứng minh rằng $N, F, O, P$ cùng thuộc một đường tròn.

**Lời giải.** Từ Thí dụ 2 ta có $\widehat{BFC} = \widehat{BOC}$, nên tứ giác $BFOC$ nội tiếp. Gọi $K$ là giao điểm thứ hai của $AF$ với $(BFOC)$. Vì $\widehat{BFA} = \widehat{AFC}$ nên $\widehat{BFK} = \widehat{KFC} \Rightarrow KB = KC$. Do $M$ là trung điểm $BC$, suy ra $K, M, O$ thẳng hàng và $KO$ là đường kính của $(BFOC)$. Vì vậy $\widehat{KFO} = 90^\circ \Rightarrow \widehat{AFO} = 90^\circ$. Kết hợp $\widehat{ANO} = \widehat{APO} = 90^\circ$, bốn điểm $N, F, O, P$ cùng thuộc đường tròn đường kính $AO$.

**Thí dụ 4.** Cho $\triangle ABC$ nhọn có các đường cao $AD, BE, CF$. Gọi $M, N$ lần lượt là trung điểm của $DE, DF$; $P = BN \cap CM$ và $Q = DP \cap EF$. Chứng minh rằng $\widehat{PAB} = \widehat{QAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-11-duong-doi-trung-vd4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4 (điểm Lemoine)">
  <figcaption>Hình vẽ Thí dụ 4.</figcaption>
</figure>

**Lời giải.** Do $DE, DF$ lần lượt đối song với $AB, AC$ nên $BN, CM$ là các đường đối trung của $\triangle ABC$, kéo theo $P$ là điểm Lemoine của $\triangle ABC$ và $AP$ là đường đối trung xuất phát từ $A$. Gọi $L, X$ là trung điểm $EF, BC$, $Q' = AX \cap EF$. Khi đó $AQ'$ là đường đối trung của $\triangle AEF$ nên $\widehat{LAF} = \widehat{Q'AE}$, tức cần chứng minh $D, P, Q'$ thẳng hàng.

Gọi $S$ là giao điểm hai tiếp tuyến tại $B, C$ của $(ABC)$ và $V = AL \cap BC$ (khi đó $A, L, V, S$ thẳng hàng). Vì $XE = XF$ và $LE = LF$ nên $XL \perp EF$. Hơn nữa $\widehat{LQ'X} = \widehat{AQ'E} = \widehat{AVB} = \widehat{LVB}$ nên tứ giác $LVXQ'$ nội tiếp, kéo theo $Q'V \perp BC$, tức $Q'V \parallel AD$. Đặt $P' = AL \cap DQ'$. Theo định lí Thales:
$$\frac{\overline{P'A}}{\overline{P'V}} = \frac{\overline{DA}}{\overline{Q'V}} = \frac{\overline{DA}}{\overline{XS}} \cdot \frac{\overline{XS}}{\overline{Q'V}} = \frac{\overline{VA}}{\overline{VS}} \cdot \frac{\overline{AS}}{\overline{AV}} = -\frac{\overline{SA}}{\overline{SV}},$$
nên $(AVP'S) = -1 = (AVPS) \Rightarrow P' \equiv P$. Vậy $D, P, Q'$ thẳng hàng, hay $\widehat{PAB} = \widehat{QAC}$.

**Thí dụ 5.** Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $B, C$. Điểm $A$ thay đổi trên $(O_1)$ khác $B, C$; $AB, AC$ cắt $(O_2)$ tại điểm thứ hai $E, F$. Gọi $MN$ là đường trung bình ứng với cạnh $BC$ của $\triangle ABC$, $P = BN \cap CM$, $Q$ là giao điểm thứ hai của $(BMP)$ và $(CNP)$, $K$ là trung điểm $EF$. Chứng minh rằng $A, Q, K$ thẳng hàng trên một đường thẳng $d$ luôn đi qua một điểm cố định khi $A$ di động trên $(O_1)$.

**Lời giải.** Do $EF$ đối song với $BC$ và $K$ là trung điểm $EF$, $AK$ là đường đối trung của $\triangle ABC$. Xét phép vị tự quay tâm $Q$ biến $B \mapsto M$ và $N \mapsto C$, ta có $\triangle BQM \sim \triangle NQC$. Gọi $D = AQ \cap BC$:
$$\frac{DB}{DC} = \frac{AB \cdot d(Q, AB)}{AC \cdot d(Q, AC)} = \frac{AB \cdot d(Q, MB)}{AC \cdot d(Q, NC)} = \frac{AB \cdot MB}{AC \cdot CN} = \frac{AB^2}{AC^2}.$$
Vậy $AQ$ cũng là đường đối trung của $\triangle ABC$, suy ra $A, Q, K$ thẳng hàng trên đường thẳng $d$ luôn đi qua giao điểm cố định của hai tiếp tuyến tại $B, C$ của $(O_1)$.

### Bài toán 2 (Mô hình cực và đối cực)

Cho $\triangle ABC$ nội tiếp $(O)$ và $E \in BC$. Chứng minh rằng $AE$ là đường đối trung của $\triangle ABC$ khi và chỉ khi $AE$ đi qua cực $D$ của dây $BC$ đối với $(O)$ (tức giao điểm hai tiếp tuyến tại $B, C$ của $(O)$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-12-duong-doi-trung-bt2.svg' | relative_url }}" alt="Mô hình cực và đối cực của đường đối trung">
  <figcaption>Mô hình cực và đối cực (Bài toán 2).</figcaption>
</figure>

**Chứng minh.** Giả sử hai tiếp tuyến tại $B, C$ của $(O)$ cắt nhau tại $D$ ($DB = DC$) và $E = AD \cap BC$. Ta có:
$$\frac{EB}{EC} = \frac{S_{\triangle ABD}}{S_{\triangle ACD}} = \frac{AB \cdot BD \sin\widehat{ABD}}{AC \cdot CD \sin\widehat{ACD}} = \frac{AB \sin\widehat{ACB}}{AC \sin\widehat{ABC}} = \frac{AB^2}{AC^2}.$$
Vậy $AD$ chính là đường đối trung xuất phát từ $A$ của $\triangle ABC$.

---

**Thí dụ 6 (St. Petersburg 1997).** Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$. Tiếp tuyến tại $A, B$ của $(O_1)$ cắt nhau tại $T$. Lấy $M \in (O_1)$ nằm ngoài $(O_2)$; $MA, MB$ cắt $(O_2)$ lần lượt tại $E, F$. Chứng minh rằng $MT$ đi qua trung điểm của $EF$.

**Lời giải.** Theo Bài toán 2, $MT$ là đường đối trung của $\triangle MAB$. Mà $EF$ đối song với $AB$ (do $AEFB$ nội tiếp $(O_2)$), nên theo Bài toán 1 thì $MT$ đi qua trung điểm của $EF$.

**Thí dụ 7 (Đề chọn đội tuyển PTNK 2010).** Cho đường tròn $(O)$ và điểm $A$ cố định trên $(O)$. Hai điểm $B, C$ thay đổi trên $(O)$ sao cho $BC \parallel d$ ($d$ cố định). Tiếp tuyến tại $B, C$ của $(O)$ cắt nhau tại $K$. Gọi $M$ là trung điểm $BC$, $N = AM \cap (O)$. Chứng minh rằng $KN$ đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-13-duong-doi-trung-vd7.svg' | relative_url }}" alt="Hình vẽ Thí dụ 7 (PTNK 2010)">
  <figcaption>Hình vẽ Thí dụ 7.</figcaption>
</figure>

**Lời giải.** Gọi $P = AK \cap (O)$ và $D = KN \cap (O)$. Vì $AK$ là đường đối trung của $\triangle ABC$ nên $\widehat{BAP} = \widehat{CAN} \Rightarrow BP = NC$, suy ra $BCNP$ là hình thang cân và $PN \parallel BC$. Do đó $KP = KN$ và $\widehat{KPN} = \widehat{PNK} = \widehat{NAD} \Rightarrow PN \parallel AD$. Vậy $A$ và $D$ đối xứng nhau qua đường thẳng cố định $KM$ (đi qua $O$ và vuông góc với $d$), suy ra $D$ cố định.

**Thí dụ 8 (IMO Shortlist 2003).** Cho ba điểm $A, B, C$ theo thứ tự đó nằm trên một đường thẳng. Đường tròn $(O)$ thay đổi luôn đi qua $A, C$ ($AC$ không là đường kính); hai tiếp tuyến tại $A, C$ của $(O)$ cắt nhau tại $P$, và $Q = PB \cap (O)$. Chứng minh rằng phân giác góc $\widehat{AQC}$ luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-14-duong-doi-trung-vd8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8 (IMO Shortlist 2003)">
  <figcaption>Hình vẽ Thí dụ 8.</figcaption>
</figure>

**Lời giải.** Gọi $I$ là giao điểm của phân giác góc $\widehat{AQC}$ với $AC$. Vì $QB$ đi qua cực $P$ của $AC$ đối với $(O)$ nên $QB$ là đường đối trung của $\triangle QAC$, suy ra $\frac{BA}{BC} = \frac{QA^2}{QC^2}$. Mặt khác tính chất đường phân giác cho $\frac{IA}{IC} = \frac{QA}{QC}$, dẫn tới $\frac{IA^2}{IC^2} = \frac{BA}{BC}$. Vì $A, B, C$ cố định nên $I$ cố định.

**Thí dụ 9 (Poland 2000).** Cho $\triangle ABC$ cân tại $C$. Điểm $P$ nằm trong tam giác sao cho $\widehat{PAB} = \widehat{PBC}$. Gọi $M$ là trung điểm $AB$. Chứng minh rằng $\widehat{CPB} + \widehat{APM} = 180^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-15-duong-doi-trung-vd9.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9 (Poland 2000)">
  <figcaption>Hình vẽ Thí dụ 9.</figcaption>
</figure>

**Lời giải.** Gọi $(O)$ là đường tròn ngoại tiếp $\triangle PAB$. Từ $\widehat{PAB} = \widehat{PBC}$ và $CA = CB$ suy ra $CA, CB$ là hai tiếp tuyến của $(O)$, nên $PC$ là đường đối trung của $\triangle PAB$. Gọi $F = CP \cap AB$, ta có $\widehat{BPM} = \widehat{APF}$, từ đó $\widehat{BPM} + \widehat{APC} = \widehat{APF} + \widehat{APC} = 180^\circ$, suy ra $\widehat{CPB} + \widehat{APM} = 360^\circ - (\widehat{BPM} + \widehat{APC}) = 180^\circ$.

**Thí dụ 10 (Vietnam TST 2001).** Hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$; $PT$ là tiếp tuyến chung của hai đường tròn ($P \in (O_1),\; T \in (O_2)$). Hai tiếp tuyến tại $P, T$ của đường tròn $(APT)$ cắt nhau tại $S$. Gọi $H$ là điểm đối xứng với $B$ qua $PT$. Chứng minh rằng $A, S, H$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-16-duong-doi-trung-vd10.svg' | relative_url }}" alt="Hình vẽ Thí dụ 10 (Vietnam TST 2001)">
  <figcaption>Hình vẽ Thí dụ 10.</figcaption>
</figure>

**Lời giải.** Theo Bài toán 2, $AS$ là đường đối trung của $\triangle APT$. Ta chứng minh $AH$ cũng là đường đối trung của $\triangle APT$. Dùng góc định hướng theo modulo $\pi$:
$$(PA, PT) \equiv (BA, BP), \qquad (TP, TA) \equiv (BT, BA) \pmod{\pi}.$$
Cộng lại kết hợp $(PA, PT) + (TP, TA) + (AT, AP) \equiv 0 \pmod{\pi}$ thu được $(BT, BP) \equiv (AP, AT) \pmod{\pi}$. Do $H$ đối xứng $B$ qua $PT$, ta có $(HP, HT) \equiv (BT, BP) \equiv (AP, AT) \pmod{\pi}$, suy ra $A, H, P, T$ đồng viên. Khi đó:
$$(AT, AH) \equiv (PT, PH) \equiv (PB, PT) \equiv (AB, AP) \pmod{\pi}.$$
Vậy $AH$ và $AB$ đẳng giác trong góc $\widehat{PAT}$. Mà đường thẳng $AB$ là trục đẳng phương của $(O_1), (O_2)$ nên đi qua trung điểm của tiếp tuyến chung $PT$, tức $AB$ là trung tuyến của $\triangle APT$. Suy ra $AH$ là đường đối trung của $\triangle APT$, nên $A, S, H$ thẳng hàng.
