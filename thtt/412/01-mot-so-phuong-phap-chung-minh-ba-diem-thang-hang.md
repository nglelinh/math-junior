---
layout: thtt_article
title: "Một số phương pháp chứng minh ba điểm thẳng hàng"
slug: "01-mot-so-phuong-phap-chung-minh-ba-diem-thang-hang"
section: "Dành cho Trung học cơ sở"
author: "Phạm Văn Binh (GV THCS Vũ Hữu, Bình Giang, Hải Dương)"
issue: 412
month: "10"
year: 2011
magazine_pages: "1–2, 9"
pages: "1–2, 9"
lang: vi
permalink: /thtt/412/01-mot-so-phuong-phap-chung-minh-ba-diem-thang-hang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bài viết hệ thống năm phương pháp cơ bản để chứng minh ba điểm $A, M, B$ thẳng hàng (với $M$ nằm giữa $A$ và $B$) trong hình học THCS.

### Phương pháp 1. Chứng minh $AM + MB = AB$

**Thí dụ 1.** Xét tính thẳng hàng của $A, M, B$ trong hai trường hợp:
a) $AM = 4\,\text{cm}$, $AB = 7\,\text{cm}$, $MB = 3\,\text{cm}$: do $AM + MB = 7\,\text{cm} = AB$ nên $A, M, B$ thẳng hàng.
b) $AM = 3\,\text{cm}$, $AB = 7\,\text{cm}$, $MB = 5\,\text{cm}$: mọi tổng hai đoạn đều lớn hơn đoạn thứ ba ($3 + 5 > 7$, $3 + 7 > 5$, $5 + 7 > 3$), nên ba điểm không thẳng hàng. $\blacksquare$

**Thí dụ 2.** *Cho tứ giác $ABCD$, $E$ và $F$ là trung điểm của $AD$ và $BC$. Biết $EF = \dfrac{1}{2}(AB + CD)$, chứng minh $ABCD$ là hình thang.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác ABCD với trung điểm E, K, F">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Lấy trung điểm $K$ của $AC$. Theo tính chất đường trung bình trong $\triangle ADC$ và $\triangle ABC$, ta có $EK // DC$, $EK = \dfrac{1}{2}DC$ và $KF // AB$, $KF = \dfrac{1}{2}AB$. Cộng lại được $EK + KF = \dfrac{1}{2}(AB + DC) = EF$, nên $E, K, F$ thẳng hàng. Suy ra $AB // EF // DC$, vậy $ABCD$ là hình thang. $\blacksquare$

### Phương pháp 2. Chứng minh $\widehat{AMB} = 180^\circ$

**Thí dụ 3 (Đường thẳng Simson).** *Cho $\triangle ABC$ nội tiếp $(O)$ và $M \in (O)$. Hình chiếu vuông góc của $M$ lên $AB, BC, AC$ lần lượt là $D, E, F$. Chứng minh $D, E, F$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Đường thẳng Simson">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Giả sử $M$ nằm trên cung nhỏ $BC$ (các cung nhỏ còn lại làm tương tự). Do $ABMC$ nội tiếp nên $\widehat{ABM} + \widehat{ACM} = 180^\circ$, mà $\widehat{MBD} + \widehat{MBA} = 180^\circ$, kéo theo $\widehat{MBD} = \widehat{MCA}$. Tứ giác $BDME$ nội tiếp cho $\widehat{DEM} = \widehat{MBD} = \widehat{MCA}$. Lại có tứ giác $MEFC$ nội tiếp nên $\widehat{MEF} + \widehat{MCA} = 180^\circ$. Do đó $\widehat{DEF} = \widehat{DEM} + \widehat{MEF} = 180^\circ$, tức $D, E, F$ thẳng hàng. $\blacksquare$

### Phương pháp 3. Chứng minh hai tia trùng nhau

**Thí dụ 4.** *Cho $\triangle ABC$ cân tại $A$ với $\widehat{BAC} = 100^\circ$. Điểm $M$ nằm trong tam giác sao cho $\widehat{MBC} = 10^\circ$, $\widehat{MCB} = 20^\circ$. Tính $\widehat{AMB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Dựng tam giác đều OBM">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Dựng $\triangle OBM$ đều về phía nửa mặt phẳng bờ $BM$ chứa $A$. Ta có $\widehat{ABC} = \widehat{ACB} = 40^\circ$ và $\widehat{BMC} = 150^\circ$, nên $\widehat{CMO} = 360^\circ - 150^\circ - 60^\circ = 150^\circ$. Khi đó $\triangle MBC = \triangle MOC$ (c.g.c), suy ra $\widehat{MCO} = 20^\circ = \widehat{MCA}$. Vậy hai tia $CA, CO$ trùng nhau nên $C, A, O$ thẳng hàng.

Vì $\triangle COB$ cân tại $C$ với $\widehat{OCB} = 40^\circ$ nên $\widehat{COB} = \widehat{CBO} = 70^\circ \Rightarrow \widehat{ABO} = 30^\circ = \widehat{ABM}$. Từ $\triangle ABO = \triangle ABM$ (c.g.c) suy ra $\widehat{AMB} = \widehat{AOB} = 70^\circ$. $\blacksquare$

### Phương pháp 4. Chứng minh hai đường cùng song song với một đường thẳng

**Thí dụ 5.** *Cho hình chữ nhật $ABCD$ và $P \in BD$. Gọi $M$ là điểm đối xứng của $C$ qua $P$; $E, F$ là hình chiếu của $M$ trên $AD, AB$. Chứng minh $P, F, E$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Chứng minh P, F, E thẳng hàng">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Gọi $O = AC \cap BD$, $I = AM \cap EF$. Vì $MEAF$ là hình chữ nhật nên $\widehat{IAE} = \widehat{IEA}$, và tương tự $\widehat{OAD} = \widehat{ODA}$. Do $OP$ là đường trung bình $\triangle ACM$ nên $AM // BD \Rightarrow \widehat{IAE} = \widehat{ODA} = \widehat{OAD}$, suy ra $\widehat{IEA} = \widehat{OAD} \Rightarrow EF // AC$ (1). Mặt khác $IP$ là đường trung bình $\triangle MAC$ nên $IP // AC$; kết hợp $IF // AC$ suy ra $I, F, P$ thẳng hàng và $FP // AC$ (2). Từ $(1), (2)$ suy ra $E, F, P$ thẳng hàng. $\blacksquare$

### Phương pháp 5. Chứng minh hai đường cùng vuông góc với một đường thẳng

**Thí dụ 6.** *Dựng ra phía ngoài $\triangle ABC$ các hình vuông $ABDE, ACFG$ và hình bình hành $EAKG$.*
a) *Chứng minh $AK = BC$ và $AK \perp BC$.*
b) *Gọi $M = BF \cap CD$. Chứng minh $K, A, M$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hai hình vuông dựng ngoài tam giác ABC">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.**
a) Gọi $H = KA \cap BC$. Vì $AEKG$ là hình bình hành nên $\widehat{AEK} = 180^\circ - \widehat{EAG} = \widehat{BAC}$. Kết hợp $EK = AG = AC$ và $EA = AB$ suy ra $\triangle ABC = \triangle EAK$ (c.g.c), nên $AK = BC$ và $\widehat{ABC} = \widehat{EAK}$. Do $\widehat{EAK} + \widehat{BAH} = 90^\circ$ nên $\widehat{ABC} + \widehat{BAH} = 90^\circ \Rightarrow AK \perp BC$.
b) Ta có $\widehat{KAG} = \widehat{ACH}$ (cùng phụ $\widehat{HAC}$) $\Rightarrow \widehat{KAC} = \widehat{BCF}$. Lại có $AK = BC, AC = CF \Rightarrow \triangle KAC = \triangle BCF$ (c.g.c) $\Rightarrow \widehat{AKC} = \widehat{CBF}$. Vì $\widehat{AKC} + \widehat{BCK} = 90^\circ$ nên $KC \perp BF$. Tương tự $CD \perp BK$, nên $M$ là trực tâm $\triangle KBC \Rightarrow KM \perp BC$. Mà $KA \perp BC$ nên $K, A, M$ thẳng hàng. $\blacksquare$

### Bài tập tự luyện

1. Cho $\triangle ABC$ cân tại $A$, $\widehat{BAC} = 108^\circ$, $O$ nằm trên tia phân giác $\widehat{ACB}$ sao cho $\widehat{CBO} = 12^\circ$. Dựng $\triangle BOM$ đều ($M, A$ cùng phía bờ $BO$). a) Chứng minh $C, A, M$ thẳng hàng. b) Tính $\widehat{AOB}$.
2. Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A, B$ với $O' \in (O)$. Đường kính $O'OC$ của $(O)$. Đường vuông góc $AO'$ tại $O'$ cắt $CB$ ở $I$; đường vuông góc $AC$ tại $C$ cắt $O'B$ ở $K$. Chứng minh $O, I, K$ thẳng hàng.
3. Nửa đường tròn $(O)$ đường kính $BC$ có $E, D$ thỏa $\overset{\frown}{BE} = \overset{\frown}{DE} = \overset{\frown}{CD}$. Lấy $M, N$ trên $BC$ sao cho $BN = NM = MC$. Dựng $\triangle ABC$ đều ($A$ khác phía $D$ bờ $BC$). Chứng minh $A, M, D$ thẳng hàng.
