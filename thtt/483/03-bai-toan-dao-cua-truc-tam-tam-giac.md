---
layout: thtt_article
title: "Bài toán đảo của trực tâm tam giác"
slug: 03-bai-toan-dao-cua-truc-tam-tam-giac
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hoà)"
issue: 483
month: "09"
year: 2017
magazine_pages: "7–8, tiếp tr. 11"
pages: [9, 10, 13]
lang: vi
permalink: /thtt/483/03-bai-toan-dao-cua-truc-tam-tam-giac/
---

Xét $\triangle ABC$ nhọn, ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Khi đó ta có các tính chất sau:

1) $AF \cdot AB = AE \cdot AC = AH \cdot AD$;
   $BF \cdot BA = BD \cdot BC = BH \cdot BE$;
   $CD \cdot CB = CE \cdot CA = CH \cdot CF$.
2) $DB \cdot DC = DH \cdot DA$; $EC \cdot EA = EH \cdot EB$; $FA \cdot FB = FH \cdot FC$.
3) $\widehat{ADF} = \widehat{ABE} = \widehat{ACF} = \widehat{ADE}$;
   $\widehat{BED} = \widehat{BCF} = \widehat{BAD} = \widehat{BEF}$;
   $\widehat{CFE} = \widehat{CAD} = \widehat{CBE} = \widehat{CFD}$.
4) $H$ là tâm đường tròn nội tiếp $\triangle DEF$.
5) $HA \cdot HD = HB \cdot HE = HC \cdot HF$.
6) $A, B, C$ là tâm các đường tròn bàng tiếp $\triangle DEF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-01-truc-tam.svg' | relative_url }}" alt="Hình 1: Tam giác ABC với ba đường AD, BE, CF đồng quy tại H">
  <figcaption>Hình 1</figcaption>
</figure>

Các tính chất trên quen thuộc, bạn đọc tự chứng minh. Một vấn đề đặt ra là khi xét $\triangle ABC$ nhọn có $AD, BE, CF$ đồng quy tại $H$ ($D, E, F$ lần lượt thuộc các cạnh $BC, CA, AB$ và không trùng với các đỉnh $\triangle ABC$) thì với điều kiện nào từ các tính chất trên, $H$ sẽ là trực tâm của $\triangle ABC$?

Ta có được các dấu hiệu của trực tâm tam giác sau đây.

**1.** a) *Nếu $AF \cdot AB = AE \cdot AC$ và $BE$ hoặc $CF$ là đường cao thì $H$ là trực tâm $\triangle ABC$.*
b) *Nếu $AF \cdot AB = AH \cdot AD$ và $AD$ hoặc $CF$ là đường cao thì $H$ là trực tâm $\triangle ABC$.*

*Thật vậy (xem h.1).* a) Từ $AF \cdot AB = AE \cdot AC \Rightarrow \dfrac{AB}{AC} = \dfrac{AE}{AF} \Rightarrow \triangle AEB \backsim \triangle AFC$ (c.g.c) $\Rightarrow \widehat{AEB} = \widehat{AFC}$. Do đó nếu một trong hai đường $BE$ và $CF$ là đường cao thì đường còn lại cũng là đường cao nên $H$ là trực tâm $\triangle ABC$.
b) Tương tự $\widehat{ADB} = \widehat{AFH}$. Do đó nếu một trong hai đường $AD$ và $CF$ là đường cao thì đường còn lại cũng là đường cao nên $H$ là trực tâm $\triangle ABC$.

**2.** *Nếu $DB \cdot DC = DH \cdot DA$ và $AD \perp BC$ thì $H$ là trực tâm $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-02-truc-tam.svg' | relative_url }}" alt="Hình 2: Chứng minh dấu hiệu 2 và 3">
  <figcaption>Hình 2</figcaption>
</figure>

*Thật vậy (xem h.2).* Từ $DB \cdot DC = DH \cdot DA \Rightarrow \dfrac{DA}{DC} = \dfrac{DB}{DH} \Rightarrow \triangle DAB \backsim \triangle DCH$ (c.g.c) $\Rightarrow \widehat{DAB} = \widehat{DCH} \Rightarrow \widehat{DCH} + \widehat{DBA} = \widehat{DAB} + \widehat{DBA} = 90^\circ \Rightarrow CF \perp AB$, tức là $CF$ là đường cao thứ hai nên $H$ là trực tâm $\triangle ABC$.

**3.** *Nếu $\widehat{ABE} = \widehat{ACF}$ và $AD \perp BC$ thì $H$ là trực tâm $\triangle ABC$ ($AB \neq AC$).*

*Thật vậy,* gọi $G$ là điểm đối xứng của $B$ qua $D$ thì $\widehat{AGH} = \widehat{ABH} = \widehat{ACH} \Rightarrow$ tứ giác $AHGC$ nội tiếp $\Rightarrow \widehat{HAC} = \widehat{HGD} = \widehat{HBD} \Rightarrow \widehat{HAE} + \widehat{AHE} = \widehat{HBD} + \widehat{BHD} = 90^\circ \Rightarrow BE \perp AC$, tức là $BE$ là đường cao thứ hai nên $H$ là trực tâm $\triangle ABC$.

**4.** *Nếu $H$ là tâm đường tròn nội tiếp $\triangle DEF$ thì $H$ là trực tâm $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-03-truc-tam.svg' | relative_url }}" alt="Hình 3: Đường thẳng qua H song song với BC">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh (h.3).* Qua $H$ kẻ đường thẳng song song với $BC$ cắt $AB, AC, DF, DE$ lần lượt tại $M, N, I, K$. Theo định lí Thales:
$$\frac{HI}{CD} = \frac{FH}{FC} = \frac{MH}{BC} \Rightarrow HI = \frac{CD \cdot MH}{BC}. \qquad (1)$$
$$\frac{HK}{BD} = \frac{EH}{EB} = \frac{HN}{BC} \Rightarrow HK = \frac{BD \cdot HN}{BC}. \qquad (2)$$
Mà $\dfrac{MH}{BD} = \dfrac{AH}{AD} = \dfrac{HN}{DC} \Rightarrow MH \cdot DC = BD \cdot HN$ $(3)$.

Từ $(1)$, $(2)$, $(3)$ suy ra $HI = HK$, mà $\widehat{HDI} = \widehat{HDK}$ nên $DH \perp IK \Rightarrow AD \perp BC$. Tương tự, $BE \perp AC$. Vậy $H$ là trực tâm $\triangle ABC$.

**5.** a) *Nếu $HA \cdot HD = HB \cdot HE$ và $AD$ hoặc $BE$ là đường cao thì $H$ là trực tâm $\triangle ABC$.*
b) *Nếu $HA \cdot HD = HB \cdot HE = HC \cdot HF$ thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh (h.3).* a) Từ $HA \cdot HD = HB \cdot HE \Rightarrow \dfrac{HA}{HB} = \dfrac{HE}{HD} \Rightarrow \triangle HEA \backsim \triangle HDB$ (c.g.c) $\Rightarrow \widehat{HEA} = \widehat{HDB}$. Do đó nếu một trong hai đường $AD$ và $BE$ là đường cao thì đường còn lại cũng là đường cao nên $H$ là trực tâm $\triangle ABC$.
b) Từ giả thiết suy ra các tứ giác $ABDE, BCEF, CAFD$ nội tiếp $\Rightarrow \widehat{ADE} = \widehat{ABE} = \widehat{ACF} = \widehat{ADF}$. Tương tự $\widehat{BED} = \widehat{BEF}$. Do đó $H$ là tâm đường tròn nội tiếp $\triangle DEF$. Theo dấu hiệu 4 thì $H$ là trực tâm $\triangle ABC$.

**6.** *Nếu $A, B$ là tâm đường tròn bàng tiếp của $\triangle DEF$ thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh.* Vì $A, B$ là tâm đường tròn bàng tiếp của $\triangle DEF$ nên $DA$ và $DB$ là phân giác trong và phân giác ngoài của $\widehat{EDF}$. Suy ra $AD \perp BD$. Tương tự có $BE \perp CE$. Vậy $H$ là trực tâm $\triangle ABC$.

**7.** *Nếu $AF \cdot AB = AE \cdot AC$; $BF \cdot BA = BD \cdot BC$; $CD \cdot CB = CE \cdot CA$ thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh.* Từ giả thiết suy ra các tứ giác $BCEF, CAFD, ABDE$ nội tiếp. Chứng minh tương tự dấu hiệu 5b ta được $H$ là trực tâm $\triangle ABC$.

**8.** *Nếu $AF \cdot AB = AH \cdot AD$; $BD \cdot BC = BH \cdot BE$; $CE \cdot CA = CH \cdot CF$ thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh.* Từ $BD \cdot BC = BH \cdot BE \Rightarrow$ tứ giác $DHEC$ nội tiếp. Tương tự $CAFD, ABDE$ nội tiếp. Chứng minh tương tự dấu hiệu 5b ta được $H$ là trực tâm $\triangle ABC$.

**9.** *Nếu $DB \cdot DC = DH \cdot DA$; $EC \cdot EA = EH \cdot EB$; $FA \cdot FB = FH \cdot FC$ thì $H$ là trực tâm $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-04-truc-tam.svg' | relative_url }}" alt="Hình 4: Chứng minh dấu hiệu 9">
  <figcaption>Hình 4</figcaption>
</figure>

*Chứng minh (h.4).* Gọi $I$ là điểm đối xứng của $C$ qua $D$, $K$ là điểm đối xứng của $C$ qua $E$. Ta có $DH \cdot DA = DB \cdot DC = DB \cdot DI \Rightarrow$ tứ giác $AHBI$ nội tiếp. Tương tự tứ giác $BHAK$ nội tiếp. Do đó $A, B, H, I, K$ cùng thuộc một đường tròn $\Rightarrow \widehat{ABD} = \widehat{IKC}$, mà $\widehat{IKC} = \widehat{DEC}$ ($DE \parallel IK$) nên $\widehat{ABD} = \widehat{DEC} \Rightarrow$ tứ giác $ABDE$ nội tiếp. Tương tự các tứ giác $BCEF, CAFD$ nội tiếp. Chứng minh tương tự dấu hiệu 5b ta được $H$ là trực tâm $\triangle ABC$.

**10.** *Nếu $\widehat{ABE} = \widehat{ADF}$; $\widehat{BCF} = \widehat{BEF}$; $\widehat{CAD} = \widehat{CFD}$ (hoặc $\widehat{ABE} = \widehat{ACF}$; $\widehat{BCF} = \widehat{BAD}$; $\widehat{CAD} = \widehat{CBE}$) thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh.* Từ giả thiết suy ra các tứ giác $ABDE, BCEF, CAFD$ nội tiếp. Chứng minh tương tự dấu hiệu 5b có $H$ là trực tâm $\triangle ABC$.

**11.** *Nếu $\widehat{ADF} = \widehat{ABE}$; $\widehat{BED} = \widehat{BCF}$; $\widehat{CFE} = \widehat{CAD}$ thì $H$ là trực tâm $\triangle ABC$.*

*Chứng minh.* Từ giả thiết có các tứ giác $BDHF, AFHE$ nội tiếp $\Rightarrow CD \cdot CB = CH \cdot CF = CE \cdot CA \Rightarrow$ tứ giác $ABDE$ nội tiếp. Tương tự các tứ giác $BCEF, CAFD$ nội tiếp. Chứng minh tương tự dấu hiệu 5b ta được $H$ là trực tâm $\triangle ABC$.

## Bài tập áp dụng

### Bài toán 1
Cho $\triangle ABC$. Đường tròn $(I)$ nội tiếp $\triangle ABC$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Đường thẳng vuông góc với $CI$ tại $C$ cắt $FD, FE$ lần lượt tại $P, Q$. Chứng minh rằng giao điểm $H$ của $CI$ và $DE$ là trực tâm của $\triangle IPQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-05-truc-tam.svg' | relative_url }}" alt="Hình 5: Bài toán 1 về đường tròn nội tiếp (I)">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải (h.5).** Vì $DE \parallel PQ$ và $CA$ tiếp xúc với đường tròn $(I)$ nên
$$\widehat{DPC} = \widehat{FDE} = \widehat{FEA} = \widehat{QEC} < 90^\circ.$$
Tương tự $\widehat{EQC} = \widehat{PDC} < 90^\circ$.
Do đó $\triangle CDP \backsim \triangle CQE$ (g.g) $\Rightarrow CD \cdot CE = CP \cdot CQ$.
Áp dụng hệ thức lượng trong $\triangle CDI$ vuông tại $I$, ta có $CH \cdot CI = CD^2 = CD \cdot CE = CP \cdot CQ$.
Kết hợp $CI \perp PQ$ và $\widehat{IPC} < \widehat{DPC} < 90^\circ$, $\widehat{IQC} < \widehat{EQC} < 90^\circ$, nên theo dấu hiệu 2 thì $H$ là trực tâm $\triangle IPQ$.

### Bài toán 2
Cho hình vuông $ABCD$. Trên tia đối của tia $AD$ lấy điểm $E$ ($E \neq A$). Trên tia đối của tia $BA$ lấy điểm $F$ sao cho $BF = AE$. Lấy điểm $H$ trên đoạn $EC$ và trong $\triangle DEF$ sao cho $\widehat{FDH} - \widehat{DFH} = \widehat{CEF} - \widehat{CED}$. Chứng minh rằng $H$ là trực tâm của $\triangle DEF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-06-truc-tam.svg' | relative_url }}" alt="Hình 6: Bài toán 2 về hình vuông ABCD">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải (h.6).** Đặt $AD = x,\ AE = y$. Ta có
$$DE^2 + CF^2 = (AD+AE)^2 + BC^2 + BF^2 = (x+y)^2 + x^2 + y^2;$$
$$EF^2 + CD^2 = AF^2 + AE^2 + CD^2 = (x+y)^2 + x^2 + y^2.$$
Do đó $DE^2 + CF^2 = EF^2 + CD^2 \Rightarrow CE \perp DF \qquad (1)$.

Mặt khác từ $\widehat{FDH} - \widehat{DFH} = \widehat{CEF} - \widehat{CED} \Rightarrow (90^\circ - \widehat{CHD}) - (90^\circ - \widehat{CHF}) = \widehat{CEF} - \widehat{CED} \Rightarrow \widehat{CHF} - \widehat{CEF} = \widehat{CHD} - \widehat{CED} \Rightarrow \widehat{HFE} = \widehat{HDE} \qquad (2)$.

Từ $(1)$ và $(2)$ suy ra $H$ là trực tâm $\triangle DEF$ (theo dấu hiệu 3).

## Bài tập tự luyện

Cho $\triangle ABC$ có $AB = 13\text{cm}$, $BC = 21\text{cm}$, $CA = 20\text{cm}$. Trên đường cao $AD$ lấy điểm $H$ sao cho $AH = \dfrac{16}{3}\text{cm}$. Chứng minh rằng $H$ là trực tâm của $\triangle ABC$.
