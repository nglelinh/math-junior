---
layout: thtt_article
title: "Một phương pháp chứng minh hai đoạn thẳng bằng nhau"
slug: "01-mot-phuong-phap-chung-minh-hai-doan-thang-bang-nhau"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn"
issue: 527
month: 5
year: 2021
magazine_pages: "1–5, 15"
pages: "1–5, 15"
lang: vi
permalink: /thtt/527/01-mot-phuong-phap-chung-minh-hai-doan-thang-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

*NGUYỄN ANH TUẤN (GV THCS Hoà Hiếu 2, TX. Thái Hoà, Nghệ An)*

Có nhiều dấu hiệu nhận biết hai đoạn thẳng bằng nhau, trong khuôn khổ bài viết này chúng ta sẽ dùng dấu hiệu sau đây: *"Đường thẳng đi qua trung điểm một cạnh của tam giác và song song với cạnh thứ hai thì đi qua trung điểm của cạnh thứ ba"*, dấu hiệu này được nêu trong Sách giáo khoa Toán 8, tập 1, trang 76 do NXBGD Việt Nam xuất bản năm 2013. Chúng ta cùng xét một số thí dụ sau:

**Thí dụ 1 (Toán 8).** *Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Kẻ $HE \perp AC\ (E \in AC)$, lấy điểm $M$ nằm trên đoạn $HC$ sao cho $\widehat{BEH} = \widehat{HEM}$. Chứng minh rằng $AM$ đi qua trung điểm của $HE$.*

**Lời giải.**

*Cách 1.* Trên $BC$ lấy điểm $N$ sao cho $M$ là trung điểm của $HN$. Vì $\widehat{BEH} = \widehat{HEM} \Rightarrow EH$ là đường phân giác trong của góc $\widehat{BEM}$. Mặt khác $HE \perp AC$ nên $EC$ là đường phân giác ngoài của $\triangle BEM$
$$\Rightarrow \frac{HM}{BH} = \frac{CM}{CB}\left(= \frac{EM}{BE}\right) \Rightarrow \frac{MN}{BH} = \frac{CM}{CB} \Rightarrow \frac{MN}{CM} = \frac{BH}{BC} \quad (1).$$

Vì $EH \parallel AB$ nên theo định lí Thales ta có:
$$\frac{AE}{AC} = \frac{BH}{BC} \quad (2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 — Cách 1">
  <figcaption>Hình vẽ Thí dụ 1 (Cách 1)</figcaption>
</figure>

Từ (1) và (2) $\Rightarrow \dfrac{MN}{CM} = \dfrac{AE}{AC} \Rightarrow AM \parallel EN$ (theo định lí Thales đảo).

Xét $\triangle EHN$ có $MN = MH$ và $AM \parallel EN$ nên theo dấu hiệu trên ta suy ra $AM$ đi qua trung điểm của $HE$.

*Cách 2.* Trên tia đối của tia $AC$ lấy điểm $K$ sao cho $AK = AE$. Vì $HE \parallel AB$ nên
$$\frac{BH}{BC} = \frac{AE}{AC} = \frac{AK}{AC} \quad (3) \quad \text{(theo định lí Thales)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 — Cách 2">
  <figcaption>Hình vẽ Thí dụ 1 (Cách 2)</figcaption>
</figure>

Từ $\widehat{BEH} = \widehat{HEM} \Rightarrow EH$ là đường phân giác trong của $\widehat{BEM}$. Mặt khác $HE \perp AC$ nên $EC$ là đường phân giác ngoài của $\triangle BEM$
$$\Rightarrow \frac{HM}{BH} = \frac{CM}{CB}\left(= \frac{EM}{BE}\right) \Rightarrow \frac{BH}{BC} = \frac{HM}{CM} \quad (4).$$

Từ (3) và (4) $\Rightarrow \dfrac{AK}{AC} = \dfrac{HM}{CM} \Rightarrow AM \parallel KH$ (theo định lí Thales đảo).

Xét $\triangle EHK$ có $AK = AE$ và $AM \parallel KH$, nên theo dấu hiệu trên ta suy ra $AM$ đi qua trung điểm của $HE$.

**Thí dụ 2.** *Cho tam giác $ABC$ nhọn, ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I, K$ lần lượt là hình chiếu vuông góc của điểm $D$ trên các cạnh $AB, AC$. $EF$ cắt $AD$ tại $O$. Chứng minh rằng: $IK$ đi qua trung điểm của $OD$.*

**Lời giải.**

*Cách 1.* Ta có: $\triangle AEB \sim \triangle AFC$ (g.g) $\Rightarrow \dfrac{AE}{AF} = \dfrac{AB}{AC} \Rightarrow \triangle AEF \sim \triangle ABC$ (c.g.c) $\Rightarrow \widehat{AFE} = \widehat{ACB}$ (1).

Tương tự: $\widehat{BFD} = \widehat{BCA}$ (2). Từ (1) và (2) $\Rightarrow \widehat{AFE} = \widehat{BFD}$ (3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 — Cách 1">
  <figcaption>Hình vẽ Thí dụ 2 (Cách 1)</figcaption>
</figure>

Lấy $P$ đối xứng với $D$ qua $AB$ thì $\widehat{BFP} = \widehat{BFD}$ (tính chất đối xứng) (4). Từ (3) và (4) suy ra $\widehat{AFE} = \widehat{BFP} \Rightarrow \widehat{AFP} + \widehat{AFE} = \widehat{AFP} + \widehat{BFP} = 180^\circ$. Do đó ba điểm $P, F, E$ thẳng hàng.

Vì $DI \parallel FH$ và $DK \parallel EH$ nên theo định lí Thales ta có:
$$\frac{AF}{AI} = \frac{AE}{AK}\left(= \frac{AH}{AD}\right) \Rightarrow EF \parallel IK \quad \text{(theo định lí Thales đảo) hay } PO \parallel IK.$$

Xét $\triangle POD$ có $PO \parallel IK$ và $IP = ID$, nên $IK$ đi qua trung điểm của $OD$.

*Cách 2.* Qua $D$ kẻ đường thẳng song song với $EF$, đường thẳng này cắt các đường thẳng $OI, AB$ lần lượt tại $M, N$. Vì $ID \parallel CF \Rightarrow \widehat{IDF} = \widehat{DFC}$ (hai góc so le trong) (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 — Cách 2">
  <figcaption>Hình vẽ Thí dụ 2 (Cách 2)</figcaption>
</figure>

Vì $MD \parallel EF \Rightarrow \widehat{MDF} = \widehat{DFE}$ (hai góc so le trong) (2). Theo chứng minh ở cách 1, ta có $\widehat{AFE} = \widehat{ACB} \Rightarrow \widehat{DFC} = \widehat{EFC}$ (3).

Từ (1), (2), (3) suy ra $\widehat{FDI} = \widehat{NDI}$ nên $\triangle DNF$ cân tại $D \Rightarrow IN = IF \Rightarrow \triangle OFI = \triangle MNI$ (g.c.g) $\Rightarrow IM = IO$. Xét $\triangle OMD$ có $IM = IO;\ IK \parallel MD$ (cùng song song với $EF$) nên theo dấu hiệu trên suy ra $IK$ đi qua trung điểm của $OD$.

**Thí dụ 3.** *Cho tam giác $ABC$ nhọn ($AB < AC$), kẻ đường phân giác $AD$ của góc $BAC$ và đường trung tuyến $AM\ (M, D \in BC)$, vẽ đường tròn ngoại tiếp tam giác $ADM$. Đường tròn này cắt các cạnh $AB, AC$ của tam giác $ABC$ theo thứ tự tại $E$ và $F$. Qua $M$ kẻ đường thẳng song song với $AD$ cắt $EF$ tại $K$. Chứng minh rằng $K$ là trung điểm của $EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3">
  <figcaption>Hình vẽ Thí dụ 3</figcaption>
</figure>

**Lời giải.** Lấy $N$ đối xứng với $F$ qua $M$, thì tứ giác $BFCN$ là hình bình hành $\Rightarrow \widehat{BNM} = \widehat{MFC}$. Mà $\widehat{MFC} = \widehat{AEM}$. Do đó $\widehat{BNM} = \widehat{AEM}$ nên tứ giác $BEMN$ nội tiếp
$$\Rightarrow \widehat{BEN} = \widehat{BMN} = \widehat{FMC} = \widehat{FAD} = \widehat{DAB} \Rightarrow EN \parallel AD \Rightarrow KM \parallel EN \quad (\text{do } KM \parallel AD).$$
Xét $\triangle ENF$ có $KM \parallel EN$ và $MN = MF$ nên theo dấu hiệu trên ta suy ra $KE = KF$.

**Thí dụ 4.** *Cho đường tròn tâm $O$, đường kính $AB$. Trên đường tròn lấy điểm $D$ khác $A$ và $\widehat{DAB} > 60^\circ$. Trên đường kính $AB$ lấy điểm $C$ ($C$ khác $A, B$) và kẻ $CH$ vuông góc với $AD$ tại $H$. Phân giác trong của góc $DAB$ cắt đường tròn tại $E$ và cắt $CH$ tại $F$. Đường thẳng $DF$ cắt đường tròn tại điểm thứ hai $N$.*

*a) Chứng minh tứ giác $AFCN$ nội tiếp đường tròn và ba điểm $N, C, E$ thẳng hàng.*

*b) Cho $AD = BC$, chứng minh $DN$ đi qua trung điểm của $AC$.* *(Đề thi vào lớp 10 THPT chuyên Phan Bội Châu, Nghệ An năm học 2014–2015).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4">
  <figcaption>Hình vẽ Thí dụ 4</figcaption>
</figure>

**Lời giải.**

a) Ta có $\widehat{ADB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow AD \perp BD$, mà $CH \perp AD$ nên $CH \parallel DB \Rightarrow \widehat{HCA} = \widehat{DBA}$ (1). Mặt khác $\widehat{AND} = \widehat{DBA}$ (2). Từ (1) và (2) $\Rightarrow \widehat{ANF} = \widehat{ACF}$ nên $AFCN$ là tứ giác nội tiếp. Gọi $E' = NC \cap (O)$, vì $AFCN$ là tứ giác nội tiếp nên $\widehat{DNE'} = \widehat{EAB} \Rightarrow \widehat{DE'} = \widehat{EB}$ (3).

Ta lại có $\widehat{DAE} = \widehat{EAB} \Rightarrow \widehat{DE} = \widehat{EB}$ (4). Từ (3) và (4) $\Rightarrow E' \equiv E$, do đó ba điểm $N, C, E$ thẳng hàng.

b) Lấy điểm $M$ đối xứng với $A$ qua $D$, ta có: $\widehat{MDE} = \widehat{ANE} = \widehat{CBE}$, $CB = DM = AD;\ DE = EB$ nên $\triangle DEM = \triangle BEC$ (c.g.c) $\Rightarrow \widehat{DME} = \widehat{ECB}$ nên tứ giác $ACEM$ nội tiếp đường tròn $\Rightarrow \widehat{MCE} = \widehat{MAE} = \widehat{DME} \Rightarrow MC \parallel DN$. Gọi $I = ND \cap AB$, xét $\triangle MAC$ có $DM = DA,\ DI \parallel CM$ nên theo dấu hiệu trên ta suy ra $IA = IC$.

**Thí dụ 5.** *Cho tam giác $ABC$ nhọn, nội tiếp đường tròn $(O)$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $P$ là điểm thuộc cung nhỏ $BC$ ($P$ khác $B, C$); $M, N$ lần lượt là hình chiếu của $P$ trên các đường thẳng $AB, AC$. Chứng minh rằng $MN$ đi qua trung điểm của đoạn thẳng $HP$.* *(Đề thi vào lớp 10 THPT chuyên Phan Bội Châu, Nghệ An, năm học 2014–2015).*

**Lời giải.** Gọi $I$ là hình chiếu của $P$ trên đường thẳng $BC$; $K$ là điểm đối xứng của $P$ qua $M$; $J$ là giao điểm của $HK$ và $AB$. Khi đó ta có ba điểm $M, I, N$ thẳng hàng ($MIN$ là đường thẳng Simson ứng với điểm $P$ của $\triangle ABC$). Vì $K$ đối xứng với $P$ qua $M$ và các tứ giác $ABPC, HDCE$ nội tiếp nên ta có: $\widehat{AKB} = \widehat{APB} = \widehat{ACB} = \widehat{BHD} \Rightarrow AKBH$ là tứ giác nội tiếp
$$\Rightarrow \widehat{BHK} = \widehat{BAK} = \widehat{BAP} = \widehat{BCP} = \widehat{PNM} \quad (1).$$
Mặt khác: $\widehat{ABE} = 90^\circ - \widehat{BAC} = 90^\circ - (180^\circ - \widehat{MPN}) = \widehat{MPN} - 90^\circ$ (2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-7.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5">
  <figcaption>Hình vẽ Thí dụ 5</figcaption>
</figure>

Áp dụng tính chất góc ngoài vào $\triangle JBH$ và kết hợp với (1), (2) ta có:
$$\widehat{KJB} = \widehat{BHK} + \widehat{ABE} = \widehat{PNM} + \widehat{MPN} - 90^\circ = (180^\circ - \widehat{PMN}) - 90^\circ = 90^\circ - \widehat{PMN} = \widehat{JMN} \Rightarrow KH \parallel MN.$$

Xét tam giác $KHP$ có $KH \parallel MN,\ MK = MP$ nên theo dấu hiệu trên ta suy ra $MI$ đi qua trung điểm của $HP$.

**Thí dụ 6.** *Cho hai đường tròn $(O), (O')$ cắt nhau tại $A$ và $B$. Từ điểm $C$ thuộc tia đối của tia $AB$ kẻ hai tiếp tuyến đến $(O)$ tại $D$ và $E$, $E$ nằm trong $(O')$. Các đường thẳng $AD, AE$ cắt $(O')$ tại điểm thứ hai tương ứng là $M, N$. Gọi $I$ là giao điểm của $DE$ và $MN$. Chứng minh rằng $I$ là trung điểm của $MN$.* *(Đề tuyển sinh vào lớp 10 THPT chuyên ĐH Vinh năm 2015, Vòng 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6">
  <figcaption>Hình vẽ Thí dụ 6</figcaption>
</figure>

**Lời giải.** Ta có: $\triangle CEA \sim \triangle CBE$ (g.g) $\Rightarrow \dfrac{CE}{CB} = \dfrac{AE}{BE}$ (1). Tương tự, ta có: $\dfrac{CD}{CB} = \dfrac{AD}{BD}$ (2). Từ (1), (2) và kết hợp với $CE = CD$ ta được:
$$\frac{AE}{BE} = \frac{AD}{BD} \Rightarrow \frac{BE}{BD} = \frac{AE}{AD} \quad (3).$$

Trên tia đối của tia $EN$ lấy điểm $K$ sao cho $EN = EK$. Xét $\triangle NEB$ và $\triangle MDB$ có: $\widehat{DMB} = \widehat{ENB}\left(= \dfrac{1}{2}\text{sđ}\ \widehat{AB}\right);\ \widehat{NEB} = \widehat{MDB}$ (vì tứ giác $ADBE$ nội tiếp) $\Rightarrow \triangle NEB \sim \triangle MDB$ (g.g) $\Rightarrow \dfrac{NE}{MD} = \dfrac{EB}{DB}$ (4). Từ (3) và (4) suy ra:
$$\frac{NE}{MD} = \frac{AE}{AD} \Rightarrow \frac{EK}{MD} = \frac{AE}{AD} \quad (\text{vì } EN = EK)$$
$$\Rightarrow \frac{EK}{AE} = \frac{MD}{AD} \Rightarrow \frac{EK - AE}{AE} = \frac{MD - AD}{AD} \Rightarrow \frac{AK}{AE} = \frac{AM}{AD} \Rightarrow \frac{AK}{AM} = \frac{AE}{AD}$$
$$\Rightarrow \triangle AKM \sim \triangle AED \text{ (c.g.c)} \Rightarrow \widehat{AKM} = \widehat{AED} \Rightarrow MK \parallel ED \text{ hay } MK \parallel EI.$$

Xét $\triangle MKN$ có $EN = EK$ và $MK \parallel EI$ nên theo dấu hiệu trên ta suy ra $IM = IN$.

**Thí dụ 7.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, $AB < AC$. Các tiếp tuyến tại $B$ và $C$ của đường tròn $(O)$ cắt nhau tại $N$. Vẽ dây $AM$ song song với $BC$. Gọi $P$ là giao điểm của $MN$ với $(O)$. Chứng minh rằng $AP$ đi qua trung điểm của $BC$.*

**Lời giải.** Ta có: $\triangle NCP \sim \triangle NMC$ (g.g) $\Rightarrow \dfrac{NC}{NM} = \dfrac{CP}{MC}$ (1).

$\triangle NBP \sim \triangle NMB$ (g.g) $\Rightarrow \dfrac{NB}{NM} = \dfrac{BP}{MB}$ (2).

Từ (1), (2) và kết hợp với $NC = NB$ ta có:
$$\frac{CP}{MC} = \frac{PB}{MB} \Rightarrow \frac{CP}{AB} = \frac{PB}{AC}$$
(do $AM \parallel BC$ nên tứ giác $AMCB$ là hình thang cân $\Rightarrow AC = MB;\ AB = MC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-9.svg' | relative_url }}" alt="Hình vẽ Thí dụ 7">
  <figcaption>Hình vẽ Thí dụ 7</figcaption>
</figure>

Trên tia đối của tia $AC$ lấy điểm $D$ sao cho $AD = AC$, kết hợp với $\dfrac{CP}{AB} = \dfrac{PB}{AC}$ ta được $\dfrac{CP}{AB} = \dfrac{PB}{AD}$. Mặt khác: $\widehat{BAD} = \widehat{CPB}\ (= 180^\circ - \widehat{BAC})$. Do đó $\triangle ABD \sim \triangle PCB$ (c.g.c) $\Rightarrow \widehat{ABD} = \widehat{PCB}$ (3).

Ta lại có: $\widehat{BAP} = \widehat{PCB}\left(= \dfrac{1}{2}\text{sđ}\ \widehat{PB}\right)$ (4).

Từ (3) và (4) suy ra $\widehat{BAP} = \widehat{ABD} \Rightarrow AP \parallel BD$. Xét $\triangle BDC$ có $AD = AC$ và $AP \parallel BD$ nên theo dấu hiệu trên ta thấy $AP$ đi qua trung điểm của $BC$.

**Thí dụ 8.** *Cho nửa đường tròn $(O)$ đường kính $AB$. $Ax$ là tia tiếp tuyến của nửa đường tròn ($Ax$ và nửa đường tròn $(O)$ cùng thuộc một nửa mặt phẳng bờ $AB$). Từ điểm $M$ bất kì thuộc tia $Ax$ ($M$ khác $A$), kẻ tiếp tuyến $MC$ với nửa đường tròn đó ($C$ là tiếp điểm). Kẻ $CH \perp AB\ (H \in AB)$. Chứng minh rằng $MB$ đi qua trung điểm của $CH$.*

**Lời giải.** Gọi $I = AC \cap MO;\ Q = MB \cap (O);\ N = CH \cap MB$. Ta có $\widehat{AQM} = \widehat{AIM}\ (= 90^\circ) \Rightarrow AMQI$ là tứ giác nội tiếp $\Rightarrow \widehat{MAI} = \widehat{IQB}$ (1). Mặt khác: Vì $Ax \parallel CH \Rightarrow \widehat{MAI} = \widehat{ICH}$ (2).

Từ (1) và (2) $\Rightarrow \widehat{ICH} = \widehat{IQB}$ nên tứ giác $IQCN$ nội tiếp đường tròn $\Rightarrow \widehat{CQN} = \widehat{CIN}$. Kết hợp với $\widehat{CQN} = \widehat{CAB}$ ta suy ra $\widehat{CIN} = \widehat{CAB} \Rightarrow IN \parallel AB$.

Xét $\triangle CAH$ có $IN \parallel AB$ và $IA = IC$ nên theo dấu hiệu trên ta suy ra $NC = NH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-10.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8">
  <figcaption>Hình vẽ Thí dụ 8</figcaption>
</figure>

**Thí dụ 9.** *Cho tam giác $ABC\ (\widehat{A} > 90^\circ)$ nội tiếp đường tròn $(O)$, $H$ là trực tâm của tam giác $ABC$. $M$ là điểm chuyển động trên cung nhỏ $BC$. Gọi $D$ là giao điểm của $BM$ và $CH$, $E$ là giao điểm của $CM$ và $BH$. Chứng minh rằng trung điểm của đoạn thẳng $DE$ nằm trên một đường thẳng cố định.*

**Lời giải.** Gọi $Q$ là giao điểm của $AB$ và $HC$; $P$ là giao điểm của $AC$ và $BH$. Qua $D$ kẻ một đường thẳng song song với $PQ$ cắt $BH$ tại $K$, theo định lý Thales ta có: $\dfrac{QD}{PK} = \dfrac{QH}{PH}$ (1).

Ta có: $\triangle PCH \sim \triangle QBH$ (g.g) $\Rightarrow \dfrac{PC}{QB} = \dfrac{PH}{QH}$ (2).

Vì $\widehat{PCE} = \widehat{QBD}\left(= \dfrac{1}{2}\text{sđ}\ \widehat{AM}\right) \Rightarrow \triangle PCE \sim \triangle QBD$ (g.g) $\Rightarrow \dfrac{PE}{QD} = \dfrac{PC}{QB}$ (3).

Từ (1), (2) và (3) suy ra:
$$\frac{QD}{PK} \cdot \frac{PE}{QD} = \frac{QH}{PH} \cdot \frac{PC}{QB} = \frac{QH}{PH} \cdot \frac{PH}{QH} = 1 \Rightarrow PE = PK.$$

Xét $\triangle KDE$ có $PK = PE$ và $KD \parallel PQ$ nên theo dấu hiệu trên ta suy ra $PQ$ đi qua trung điểm của $DE$. Vậy trung điểm của đoạn thẳng $DE$ nằm trên một đường thẳng $PQ$ cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-11.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9">
  <figcaption>Hình vẽ Thí dụ 9</figcaption>
</figure>

**Thí dụ 10.** *Cho tam giác $ABC$ nhọn và $AB < AC$. Gọi $H$ là trực tâm $\triangle ABC$. Hình chiếu của $H$ trên các đường phân giác trong và ngoài của góc $\widehat{BAC}$ lần lượt là $E$ và $F$. Chứng minh rằng $EF$ đi qua trung điểm $I$ của cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-01-12.svg' | relative_url }}" alt="Hình vẽ Thí dụ 10">
  <figcaption>Hình vẽ Thí dụ 10</figcaption>
</figure>

**Lời giải.** Gọi đường tròn tâm $O$ là đường tròn ngoại tiếp tam giác $ABC$, kéo dài $AO$ cắt đường tròn $(O)$ tại điểm thứ hai là $M$, khi đó ta dễ dàng chứng minh được $BHCM$ là hình bình hành nên $I$ cũng là trung điểm của $MH$. Tứ giác $HFAE$ có ba góc vuông nên nó là hình chữ nhật, gọi $K$ là giao điểm của $AH$ và $EF \Rightarrow \widehat{KAE} = \widehat{KEA}$ (1).

Gọi $D$ là giao điểm của $AH$ với $BC$, khi đó ta có $\triangle DBA \sim \triangle MCA$ (g.g) $\Rightarrow \widehat{BAD} = \widehat{MAC}$. Mà $AE$ là đường phân giác của góc $\widehat{BAC}$ nên suy ra $\widehat{HAE} = \widehat{MAE}$ (2).

Từ (1) và (2) $\Rightarrow \widehat{KEA} = \widehat{MAE} \Rightarrow EK \parallel AM$ (3).

Xét $\triangle HAM$ có $KH = KA;\ IH = IM \Rightarrow IK$ là đường trung bình của $\triangle HAM \Rightarrow IK \parallel AM$ (4).

Từ (3) và (4) suy ra ba điểm $K, E, I$ thẳng hàng hay $EF$ đi qua trung điểm $I$ của cạnh $BC$.

## Bài tập tự luyện

**Bài 1.** Cho tam giác $ABC$, đường trung tuyến $AM$. Qua điểm $D$ thuộc cạnh $BC$, vẽ đường thẳng song song với $AM$, nó cắt $AB$ và $AC$ theo thứ tự tại $E$ và $F$. Qua $A$ vẽ đường thẳng song song với $BC$, cắt $EF$ ở $K$. Chứng minh rằng $K$ là trung điểm của $EF$.

**Bài 2.** Cho tam giác $ABC$ nhọn, ba đường cao $AD, BE, CF$ cắt nhau tại $H$. Qua $D$ kẻ đường thẳng song song với $EF$, đường thẳng này cắt các đường thẳng $AB, HC$ lần lượt tại $P$ và $Q$. Chứng minh rằng $DP = DQ$.

**Bài 3.** Cho đường tròn $(O)$, đường kính $MN$ vuông góc với dây cung $AB$. Gọi $I$ là điểm thuộc dây $AB\ (IA < IB)$. Các tia $MI, NI$ cắt $(O)$ theo thứ tự ở $C, D$. Gọi hình chiếu của $C$ trên các đường thẳng $AD, AB, BD$ theo thứ tự là $E, F, H$. Chứng minh rằng $F$ là trung điểm của $EH$.

**Bài 4.** Đường tròn tâm $I$ nội tiếp tam giác $ABC$ tiếp xúc với $BC, AB, AC$ theo thứ tự ở $D, E, F$. Qua $E$ kẻ đường thẳng song song với $BC$ cắt $AD$ và $DF$ theo thứ tự ở $M$ và $N$. Chứng minh rằng $M$ là trung điểm của $EN$.

**Bài 5.** Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Qua $B$ kẻ đường thẳng cắt đường tròn tâm $C$ bán kính $CA$ tại $D$ và $E$ ($D$ là điểm nằm trong tam giác $ABC$). Trên cạnh $AB$ lấy điểm $M$ sao cho $\widehat{BDM} = \dfrac{1}{2}\widehat{ACD}$. Gọi $N$ là giao điểm của $MD$ và $AH$. Chứng minh rằng $D$ là trung điểm của $MN$.

**Bài 6.** Cho tam giác $ABC$ có các đường cao $BE, CF$ cắt nhau tại $H$. Gọi $M, N$ lần lượt là trung điểm của $AH, BC$. Gọi $P, Q$ lần lượt là chân đường vuông góc hạ từ $N$ xuống $BH, CH$. Chứng minh rằng $MN$ đi qua trung điểm của $PQ$.

**Bài 7.** Cho tam giác $ABC$ và điểm $J$ là tâm đường tròn bàng tiếp trong góc $A$ của tam giác. Đường tròn này tiếp xúc với các cạnh $AB, AC, BC$ lần lượt tại $K, L, M$. Giả sử $LM$ cắt $BJ$ tại $F$, $KM$ cắt $CJ$ tại $G$. Gọi $S, T$ lần lượt là giao điểm của $AF, AG$ với $BC$. Chứng minh rằng $M$ là trung điểm của $ST$.
