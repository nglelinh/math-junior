---
layout: thtt_article
title: "Ứng dụng quan hệ các đường thẳng đồng quy trong tam giác"
slug: "ung-dung-quan-he-cac-duong-thang-dong-quy-trong-tam-giac"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (Thành phố Hải Phòng)"
issue: 586
month: 4
year: 2026
magazine_pages: "1–8, 24"
pages: "1–8, 24"
lang: vi
permalink: /thtt/586/ung-dung-quan-he-cac-duong-thang-dong-quy-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Các bài toán về các đường thẳng đồng quy trong tam giác học sinh đã được học từ năm lớp 7 ở bậc THCS, sau đó các em tiếp tục được nghiên cứu và tìm hiểu sâu hơn ở các năm học tiếp theo.

Các bài toán về các đường thẳng đồng quy trong tam giác dựa vào kiến thức đã được học ở lớp 7 là:

1. Ba đường trung tuyến của một tam giác cùng đi qua một điểm. Điểm đó cách mỗi đỉnh của tam giác một khoảng bằng $\dfrac{2}{3}$ độ dài đường trung tuyến đi qua đỉnh ấy.
2. Trong một tam giác, ba đường phân giác cùng đi qua một điểm, điểm này cách đều ba cạnh của tam giác đó.
3. Ba đường trung trực của một tam giác cùng đi qua một điểm. Điểm này cách đều ba đỉnh của tam giác và là tâm của đường tròn đi qua ba đỉnh của tam giác đó.
4. Ba đường cao của một tam giác cùng đi qua một điểm, điểm đó gọi là trực tâm của tam giác.

## Dạng 1. Quan hệ của các đường thẳng đồng quy trong một tam giác

**Thí dụ 1.1.** *Cho $\triangle ABC$ với $AB \ge AC$. Gọi $AD, AM$ theo thứ tự là đường phân giác trong, đường trung tuyến của $\triangle ABC$. Chứng minh rằng:*

$$\frac{AB + AC - BC}{2} < AD \le AM < \frac{AB + AC}{2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig01.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.1 (trường hợp góc C nhọn hoặc vuông)">
</figure>

- Trên tia đối của tia $MA$ lấy điểm $E$ sao cho $ME = MA$.

Ta có: $\triangle AMC = \triangle EMB$ (c.g.c) $\Rightarrow AC = BE$.

Từ đó: $2AM = AE < AB + BE = AB + AC \Rightarrow AM < \dfrac{AB + AC}{2} \quad (1).$

- Áp dụng bất đẳng thức trong tam giác có: $AB < AD + BD$, $AC < AD + CD$.

Cộng theo từng vế hai bất đẳng thức trên được:

$$AB + AC < 2AD + BC \Rightarrow \frac{AB + AC - BC}{2} < AD \quad (2).$$

Khẳng định trên vẫn đúng với $D$ là điểm bất kì nằm trên đoạn thẳng $BC$.

- Vẽ $AH \perp BC$ ($H \in BC$).
  - Với $AB = AC$ thì $AM = AD$.
  - Với $AB > AC$ thì $BH > CH \Rightarrow BM < BH \Rightarrow M$ thuộc đoạn thẳng $BH$.

Lại có $\widehat{ADB} > \widehat{ADC} \Rightarrow \widehat{ADB}$ tù $\Rightarrow D$ thuộc đoạn thẳng $BH$.

Vẽ điểm $P$ trên tia $AB$ sao cho $AP = AC$, có $P$ thuộc đoạn thẳng $AB$. Suy ra:

$$\triangle ADP = \triangle ADC \text{ (c.g.c)} \Rightarrow DP = DC,\; \widehat{APD} = \widehat{ACD}.$$

  - Nếu $\widehat{ACB} \le 90^\circ$ thì $\widehat{APD} = \widehat{ACB} \le 90^\circ$

$$\Rightarrow \widehat{BPD} \ge 90^\circ \ge \widehat{ACB} > \widehat{PBD} \Rightarrow BD > PD = CD \Rightarrow BM < BD \Rightarrow MH > DH \Rightarrow AM > AD.$$

  - Nếu $\widehat{ACB} > 90^\circ$, xét tương tự trường hợp trên, tuy nhiên lúc này có $\widehat{BPD} = \widehat{ACH} > \widehat{ADC} > \widehat{ABC}$ (góc ngoài tam giác).

Suy ra: $BD > PD = CD \Rightarrow BM < BD \Rightarrow MH > DH \Rightarrow AM > AD$.

Vậy mọi trường hợp ta đều có $AD \le AM \quad (3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.1 (trường hợp góc C tù)">
</figure>

Từ $(1)$, $(2)$ và $(3)$ ta suy ra điều phải chứng minh.

Nếu đường cao, đường trung tuyến, đường phân giác trong xuất phát tại ba đỉnh khác nhau của một tam giác, khi đó ta có bài toán sau:

**Thí dụ 1.2.** *Cho $\triangle ABC$ có 3 góc nhọn, đường cao $AH$, đường trung tuyến $BI$, đường phân giác trong $CK$ cắt nhau tại ba điểm phân biệt $D, E, F$. Chứng minh $\triangle DEF$ không thể là tam giác đều.*

**Lời giải.** Giả sử $\triangle DEF$ đều, ta có $\widehat{CDH} = 60^\circ$ nên $\widehat{HCD} = 30^\circ$. Từ $CK$ là phân giác $\widehat{ACB}$ nên $\widehat{ACD} = 30^\circ$. Ta có $\widehat{CFI} = \widehat{DFE} = 60^\circ$.

Xét $\triangle CFI$ có: $\widehat{CFI} = 60^\circ$, $\widehat{FCI} = 30^\circ \Rightarrow \widehat{CIF} = 90^\circ$ hay $BI \perp AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.2">
</figure>

Xét $\triangle ABC$ có $BI$ vừa là đường cao vừa là đường trung tuyến nên $\triangle ABC$ cân tại đỉnh $B$.

Mà $\widehat{ACB} = 60^\circ$, do đó $\triangle ABC$ đều. Suy ra $AH, BI, CK$ đồng quy tại một điểm hay $D, E, F$ trùng nhau (trái với giả thiết), vậy $\triangle DEF$ không đều.

**Thí dụ 1.3.** *Cho $\triangle ABC$ có đường trung tuyến $BM$, đường phân giác trong $CD$ cắt nhau tại $K$. Vẽ $AH \perp BC$ ($H \in BC$). Cho biết $KB = KC$. Chứng minh rằng $KM = KH$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig04.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.3">
</figure>

Xét $\triangle AHC$ vuông tại $H$ có $M$ là trung điểm của $AC$. Suy ra $MA = MH = MC$.

Suy ra $\triangle MHC$ cân tại $M$ nên:

$$\widehat{MHC} = \widehat{MCH} = 2\widehat{KCB} \quad (1).$$

Lại có $\widehat{MHC} = \widehat{CBM} + \widehat{HMB}$ (góc ngoài của $\triangle MHB$) $(2)$.

Từ $KB = KC$ nên $\triangle KBC$ cân tại $K$, do đó $\widehat{KCB} = \widehat{CBM} \quad (3)$.

Từ $(1)$, $(2)$ và $(3)$ suy ra $\widehat{CBM} = \widehat{HMB}$.

Suy ra $\triangle HBM$ cân tại $H$. Do đó $BH = HM = MC$.

Xét $\triangle BHK$ và $\triangle CMK$ có: $BK = CK$, $\widehat{HBM} = \widehat{MCK}$, $BH = MC$.

Suy ra $\triangle BHK = \triangle CMK$ (c.g.c). Suy ra $KM = KH$.

**Thí dụ 1.4.** *Cho $\triangle ABC$ có đường trung tuyến $BM$ và phân giác trong $CD$ cắt nhau tại $K$ sao cho $KB = KC$. Biết $\widehat{BAC} = 105^\circ$. Tính $\widehat{ABC}$ và $\widehat{ACB}$.*

**Lời giải.** Vẽ $AH \perp BC$, $H \in BC$, nối $H$ với $M$ khi đó $MH = MA = MC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig05.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.4">
</figure>

Suy ra $\widehat{MHC} = \widehat{MCH} = 2\widehat{BCK}$.

Theo giả thiết $KB = KC \Rightarrow \widehat{KBC} = \widehat{KCB}$.

Vậy có $\widehat{MHC} = 2\widehat{KBC} \quad (1)$.

Mặt khác $\widehat{MHC} = \widehat{KBC} + \widehat{HMB} \quad (2)$.

Từ $(1)$ và $(2)$ nên $\widehat{KBC} = \widehat{HMB}$.

Suy ra $\triangle HBM$ cân tại $H$ nên $MH = HB$.

- Nếu $HA > HB$ lúc đó $\widehat{ABH} > \widehat{BAH}$ nên $\widehat{BAH} < 45^\circ$ và $\widehat{ABH} > 45^\circ$.

Do $\widehat{BAH} + \widehat{CAH} = 105^\circ$, nên $\widehat{CAH} > 60^\circ$.

Có $\triangle AHM$ cân tại đỉnh $M$ suy ra:

$$\widehat{AHM} = \widehat{HAM} > 60^\circ \Rightarrow \widehat{AMH} < 60^\circ.$$

Do đó $HA < MH = HB$ (mâu thuẫn).

- Lập luận tương tự nếu $HA < HB$, ta cũng có điều mâu thuẫn.

Vậy $HA = HB \Rightarrow \triangle AHB$ vuông cân tại $H$.

Suy ra $\widehat{ABC} = 45^\circ$, $\widehat{ACB} = 30^\circ$.

*Nhận xét.* Thí dụ trên là bài toán đảo của bài toán: *Cho $\triangle ABC$ có $\widehat{BAC} = 105^\circ$, $\widehat{ABC} = 45^\circ$. Biết đường trung tuyến $BM$ và phân giác trong $CD$ cắt nhau tại $K$. Chứng minh $KB = KC$.*

Khi một tam giác có một đường cao, hai đường phân giác trong xuất phát tại ba đỉnh khác nhau, ta có bài toán sau:

**Thí dụ 1.5.** *Cho $\triangle ABC$ với $AB > AC$. Gọi $AH$ là đường cao của tam giác ($H$ nằm giữa $B$ và $C$). Đường phân giác trong của $\widehat{ABC}$ và $\widehat{ACB}$ cắt $AH$ theo thứ tự tại $E$ và $F$. Chứng minh rằng $BE > EF + FC$.*

**Lời giải.** Gọi $I$ là giao điểm của $BE$ và $CF$ thì $\widehat{BAI} = \widehat{CAI} = \dfrac{1}{2}\widehat{BAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig06.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.5">
</figure>

Xét $\triangle ABC$ có $AB > AC$ nên ta có:

$$\widehat{C} > \widehat{B} \Rightarrow 90^\circ - \widehat{C} < 90^\circ - \widehat{B} \Rightarrow \widehat{CAH} < \widehat{BAH}$$

$$\Rightarrow \widehat{CAH} + \widehat{BAH} < 2\widehat{BAH} \Rightarrow \widehat{BAC} < 2\widehat{BAH}.$$

Suy ra $\dfrac{1}{2}\widehat{BAC} < \widehat{BAH} \Rightarrow \widehat{BAI} < \widehat{BAH}$.

Do đó, tia $AI$ cắt đoạn thẳng $BE$ tại $I$. Ta có $BE = BI + IE$. Do đó $B$ và $I$ nằm cùng phía đối với đường thẳng $AH$, điểm $B$ và $C$ nằm khác phía đối với $AH$, nên $C$ và $I$ nằm khác phía đối với đường thẳng $AH$.

Suy ra $F$ nằm giữa $I$ và $C$. Suy ra $CI = IF + FC$.

Từ $\widehat{B} < \widehat{C} \Rightarrow \widehat{IBC} < \widehat{ICB} \Rightarrow BI > CI$

$$\Rightarrow BI + IE > CI + IE = IF + FC + IE \Rightarrow BE > (IE + IF) + FC \Rightarrow BE > EF + FC.$$

**Thí dụ 1.6.** *Cho $\triangle ABC$ có 3 góc nhọn, các đường cao $AH$, trung tuyến $BI$ và đường phân giác trong $CK$ đồng quy. Chứng minh rằng $\widehat{ACB} > 45^\circ$.*

**Lời giải.** Gọi $Hx$ là tia đối của tia $HC$. Trên tia $Hx$ lấy điểm $E$ sao cho $HC = HE$.

Giả sử $\widehat{ACB} \le 45^\circ$, thì $\widehat{ACE} = \widehat{AEC} \le 45^\circ \Rightarrow \widehat{CAE} \ge 90^\circ$.

Ta sẽ chứng minh $\widehat{CAB} > \widehat{CAE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig07.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.6">
</figure>

Gọi $O$ là giao điểm của $AH, BI, CK$; gọi $F$ là giao điểm của $OE$ với $AC$.

Xét $\triangle AEC$ có $\widehat{CAE} > \widehat{ACE}$, nên $EC > EA$.

Ta có $O$ là giao điểm ba đường phân giác trong của $\triangle AEC$. Suy ra $CF > AF$ nên $CF > \dfrac{AC}{2}$.

Lại có $I$ là trung điểm $AC$. Suy ra $CF > CI$, nên $I$ nằm giữa điểm $C$ và điểm $F$.

Xét $\triangle CEF$ có $I$ nằm giữa hai điểm $C$ và $F$, $O$ nằm giữa điểm $E$ và điểm $F$ suy ra $B$ thuộc tia $Ex$. Do đó $\widehat{CAB} > \widehat{CAE}$, mà $\widehat{CAE} \ge 90^\circ$.

Suy ra $\widehat{CAB} > 90^\circ$ (trái với giả thiết $\triangle ABC$ là tam giác có ba góc nhọn). Vậy $\widehat{ACB} > 45^\circ$.

**Thí dụ 1.7.** *Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$, trung tuyến $BM$ và phân giác trong $CD$ đồng quy tại một điểm. Tính tỉ số $\dfrac{AC}{BC}$.*

**Lời giải.** Gọi $O$ là giao điểm của $AH, BM, CD$. Qua điểm $M$ vẽ $MN \parallel BC$, $N \in AH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig08.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.7">
</figure>

Từ $\triangle OBH$ có $MN \parallel BH$, suy ra $\dfrac{MN}{BH} = \dfrac{OM}{OB}$, mà $MN = \dfrac{1}{2}CH \Rightarrow \dfrac{CH}{2BH} = \dfrac{OM}{OB}$.

Xét $\triangle BCM$ có $CO$ là đường phân giác trong của $\widehat{BCM}$, nên $\dfrac{OM}{OB} = \dfrac{CM}{BC} = \dfrac{AC}{2BC}$.

Do đó $\dfrac{CH}{BH} = \dfrac{AC}{BC} \Leftrightarrow AC \cdot BH = BC \cdot HC \quad (1)$.

Lại có $AC^2 = BC \cdot HC \quad (2)$.

Do đó $AC^2 = AC \cdot BH$ hay $AC = BH$.

Thay vào $(1)$, suy ra:

$$BH^2 = BC \cdot HC \Leftrightarrow BH^2 = (BH + HC) \cdot HC \Leftrightarrow HC^2 + BH \cdot HC - BH^2 = 0$$

$$\Leftrightarrow \left(\frac{HC}{BH}\right)^2 + \frac{HC}{BH} - 1 = 0.$$

Suy ra $\dfrac{HC}{BH} = \dfrac{\sqrt{5} - 1}{2}$ nên $\dfrac{HC}{AC} = \dfrac{\sqrt{5} - 1}{2}$ (vì $AC = BH$), mà theo $(1)$ suy ra:

$$\frac{HC}{AC} = \frac{AC}{BC} \Rightarrow \frac{AC}{BC} = \frac{\sqrt{5} - 1}{2}.$$

**Thí dụ 1.8.** *Cho $\triangle ABC$ không cân tại $A$ ($\widehat{A} < 90^\circ$). Đường trung trực của các cạnh $AB, AC$ theo thứ tự cắt trung tuyến $AM$ tại $E, F$. Gọi $K$ là giao điểm của $BE$ và $CF$. Chứng minh rằng $\widehat{AKB} = \widehat{AKC}$, $\widehat{MAB} = \widehat{KAC}$.*

**Lời giải.** Không mất tính tổng quát giả sử $AB > AC$.

Do $\widehat{BAC} < 90^\circ$ suy ra $AM > BM = CM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig09.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.8">
</figure>

- Gọi $X, Y$ theo thứ tự là chân đường vuông góc hạ từ đỉnh $A$ tới $BE, CF$; gọi $Z, T$ theo thứ tự là chân đường vuông góc hạ từ đỉnh $B, C$ tới $AM$.

Ta có: $\triangle ABE$ cân tại $E$, $\triangle ACF$ cân tại $F$, $\triangle MBZ = \triangle MCT$ (g.c.g), suy ra:

$$AX = BZ = CT = AY \text{ và } \widehat{AKX} = \widehat{AKY}.$$

Do đó $\widehat{AKB} = 180^\circ - \widehat{AKX} = 180^\circ - \widehat{AKY} = \widehat{AKC}$.

- Gọi $L$ là giao điểm của $AK$ với đường trung trực của $AC$, suy ra $\widehat{LAF} = \widehat{LCF}$.

Xét $\triangle AEK$ và $\triangle CLK$ có: $\widehat{LAF} = \widehat{LCF}$, $\widehat{AKB} = \widehat{AKC}$ nên $\widehat{AEK} = \widehat{CLK}$.

Vậy $180^\circ - \widehat{AEK} = 180^\circ - \widehat{CLK} \Rightarrow \widehat{AEB} = \widehat{ALC}$.

Lại có $\triangle AEB$ cân tại $E$, $\triangle ALC$ cân tại $L$.

Do đó $\widehat{MAB} = \widehat{KAC}$ (đpcm).

**Thí dụ 1.9.** *Cho $\triangle ABC$ không cân. Kẻ các đường trung tuyến $AA', BB', CC'$; các đường cao $AH, BF, CK$. Biết rằng $CK = BB'$, $BF = AA'$. Tính tỉ số $\dfrac{CC'}{AH}$.*

**Lời giải.** Không mất tính tổng quát, giả sử $BC > AC > AB = 1$ (đơn vị).

Gọi $M$ là trọng tâm $\triangle ABC$, vẽ $A'E \perp AC$, $B'Q \perp AB$ ($E \in AC, Q \in AB$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig10.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.9">
</figure>

Ta có: $A'E = \dfrac{1}{2}BF = \dfrac{1}{2}AA'$.

Xét $\triangle AA'E$ vuông tại $E$, $A'E = \dfrac{1}{2}AA'$ nên là một tam giác nửa đều, suy ra $\widehat{A'AE} = 30^\circ$.

Tương tự ta có $\widehat{B'BA} = 30^\circ$. Có $A'B' \parallel AB$, suy ra:

$$\widehat{A'B'M} = \widehat{B'BA} = \widehat{B'AM} = 30^\circ.$$

Xét $\triangle B'A'M$ và $\triangle AA'B'$ có $\widehat{A'B'M} = \widehat{B'AM} = 30^\circ$, $\widehat{B'A'M}$ chung nên $\triangle B'A'M \backsim \triangle AA'B'$ (g.g).

Suy ra: $\dfrac{A'B'}{A'M} = \dfrac{AA'}{A'B'} \Rightarrow A'B'^2 = AA' \cdot A'M$.

Do đó $A'B'^2 = 3A'M^2 \Rightarrow A'B' = \sqrt{3}\, A'M$.

Xét $\triangle A'B'M$ có: $\dfrac{A'B'}{\sin \widehat{A'MB'}} = \dfrac{A'M}{\sin \widehat{A'B'M}}$

$$\Rightarrow \frac{A'B'}{A'M} = \frac{\sin \widehat{A'MB'}}{\sin 30^\circ} = \sqrt{3} \Rightarrow \sin \widehat{A'MB'} = \frac{\sqrt{3}}{2}$$

$$\Rightarrow \widehat{A'MB'} = 120^\circ \text{ hoặc } \widehat{A'MB'} = 60^\circ.$$

- Nếu $\widehat{A'MB'} = 120^\circ$ thì $\triangle A'MB'$ cân tại $M$. Suy ra $AA' = BB'$ nên $AC = BC$ (mâu thuẫn với $AC < BC$).
- Nếu $\widehat{A'MB'} = 60^\circ$ thì $\widehat{B'A'A} = \widehat{A'AB} = 90^\circ$, $\widehat{B'BA} = 30^\circ$. Suy ra $\triangle BAB'$ cân tại $A$, nên $AB' = AB = 1$.

Do đó: $AC = 2AB = 2$; $\widehat{BAC} = 120^\circ$.

Suy ra $\triangle AKB'$ là tam giác đều. Do đó có: $AK = AB' = AC : 2 = 1$, $C'K = 1 + 0{,}5 = 1{,}5$;

$$CK = \sqrt{3} \Rightarrow CC'^2 = CK^2 + C'K^2 = 3 + 1{,}5^2 = \frac{21}{4}$$

$$\Rightarrow CC' = \frac{\sqrt{21}}{2} \text{ và } AA' = \frac{1}{2}CK = \frac{\sqrt{3}}{2}.$$

Mặt khác, $\triangle AA'B$ vuông tại $A$, $AH \perp BA'$. Suy ra: $AH \cdot A'B = AA' \cdot AB$

$$\Rightarrow AH = \frac{AA' \cdot AB}{\sqrt{(AA')^2 + AB^2}} = \frac{\sqrt{21}}{7}.$$

Do đó $\dfrac{CC'}{AH} = \dfrac{7}{2}$.

## Dạng 2. Quan hệ giữa các đường thẳng đồng quy trong nhiều tam giác

**Thí dụ 2.1.** *Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Gọi $P, Q$ theo thứ tự là giao điểm các đường phân giác trong của hai tam giác $AHB, AHC$. Đường thẳng $PQ$ cắt $AB$ tại $E$ và cắt $AC$ tại $F$. Chứng minh rằng $AE = AF$.*

**Lời giải.**

*Cách 1.* Gọi tia $BP$ cắt $CQ$ và $AQ$ lần lượt tại $K$ và $M$; tia $CQ$ cắt $AP$ tại $N$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig11.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.1">
</figure>

Ta có: $AK$ là tia phân giác của $\widehat{BAC} \quad (1)$.

$\widehat{BAH} = \widehat{ACH} \quad (2)$.

Suy ra $\widehat{BAP} = \widehat{ACN}$. Do đó: $\widehat{CAN} + \widehat{ACN} = \widehat{CAN} + \widehat{BAP} = 90^\circ$ nên $AP \perp CN$.

Chứng minh tương tự có $AQ \perp BM$.

Xét $\triangle APQ$ có $AP \perp QN$, $AQ \perp PM$ nên $K$ là trực tâm $\triangle APQ$, suy ra $AK \perp PQ \quad (3)$.

Từ $(1)$ và $(3)$ suy ra: $\triangle AEF$ cân tại $A$, nên $AE = AF$.

*Cách 2.* Gọi tia $AQ$ cắt $BC$ tại $D$.

Theo $(2)$ có $\widehat{BAH} = \widehat{ACH}$. Suy ra:

$$\widehat{ADB} = \widehat{ACD} + \widehat{CAD} = \widehat{BAH} + \widehat{HAD} = \widehat{BAD}.$$

Vậy $\triangle ABD$ cân tại $B$ mà $BP$ là đường phân giác của $\widehat{ABD}$ nên $BM \perp AD$.

Tương tự có $CN \perp AP$. Từ đó lập luận theo cách 1 ta có đpcm.

*Cách 3.* Ta có: $\widehat{PAQ} = \dfrac{1}{2}\widehat{BAH} + \dfrac{1}{2}\widehat{CAH} = 45^\circ$.

Mặt khác: $\widehat{AQN} = \widehat{CAQ} + \widehat{ACQ} = \dfrac{1}{2}\widehat{CAH} + \dfrac{1}{2}\widehat{ACH} = 45^\circ$.

Xét $\triangle AQN$ có $\widehat{PAQ} = \widehat{AQN} = 45^\circ$, suy ra $\widehat{ANQ} = 90^\circ$ do đó $CN \perp AP$.

Chứng minh tương tự có $BM \perp AD$. Từ đó lập luận theo cách 1 ta có đpcm.

*Cách 4.* Trên tia $AB$ lấy điểm $E'$, trên tia $AC$ lấy điểm $F'$ sao cho $AE' = AH = AF'$.

Suy ra $\triangle AE'F'$ vuông cân tại $A$, nên $\widehat{AE'F'} = \widehat{AF'E'} = 45^\circ$.

Gọi $E'F'$ cắt $AP, AQ$ lần lượt tại $P', Q'$. Ta có: $\triangle AP'E' = \triangle AP'H$ (c.g.c).

Suy ra $\widehat{AHP'} = 45^\circ$ mà $\widehat{AHP} = 45^\circ$.

Do đó $P \equiv P'$. Tương tự $Q \equiv Q'$. Suy ra $E \equiv E'$ và $F \equiv F'$. Vậy $AE = AF$.

*Nhận xét.* Bài toán có $K$ vừa là giao điểm ba đường phân giác trong của $\triangle ABC$ vừa là trực tâm $\triangle APQ$. Ngoài ra chứng minh được $S_{\triangle AEF} \le \dfrac{1}{2}S_{\triangle ABC}$.

**Thí dụ 2.2.** *Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Gọi $I, I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, AHB, AHC$. Chứng minh rằng bán kính đường tròn ngoại tiếp $\triangle II_1I_2$ bằng bán kính đường tròn nội tiếp $\triangle ABC$.*

**Lời giải.** Gọi $E, F$ lần lượt là giao điểm của $AI_1, AI_2$ với $BC$.

Ta có: $\widehat{BAF} = \widehat{BFA} = \widehat{ACB} + \dfrac{1}{2}\widehat{HAC}$.

Suy ra $\triangle ABF$ cân tại $B$. Tương tự $\triangle ACE$ cân tại $C$.

Vậy $BI \perp AF$, $CI \perp AE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig12.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.2">
</figure>

Do đó $BI_1$ là đường trung trực của $AF$, $CI_2$ là đường trung trực của $AE$.

Suy ra $\widehat{I_2AC} = \widehat{I_2EC}$. Lại có $\widehat{I_2AC} = \widehat{IBC}$.

Suy ra $\widehat{I_2EC} = \widehat{IBC}$, do đó $IB \parallel EI_2$, mà $BI \perp AF \Rightarrow EI_2 \perp AF \quad (1)$.

Lập luận tương tự có $FI_1 \perp AE \quad (2)$.

Có $I$ là giao điểm hai đường trung trực của đoạn thẳng $AE$ và $AF$. Suy ra $I$ là tâm đường tròn ngoại tiếp $\triangle AEF$.

Vẽ $IM \perp EF$, $M \in EF$ ta có $ME = MF$, $IM = r$ (bán kính đường tròn nội tiếp $\triangle ABC$) $(3)$.

Từ các tam giác $ABF$ và $ACE$ cân, nên $EF = AB + AC - BC = 2r \quad (4)$.

Từ $(3)$ và $(4)$ suy ra $\triangle IEF$ vuông cân tại $I \quad (5)$.

Từ $(1)$, $(2)$ và $(5)$, suy ra $EF$ là đường kính của đường tròn ngoại tiếp $\triangle II_1I_2$.

Suy ra bán kính của đường tròn ngoại tiếp $\triangle II_1I_2$ bằng $r$.

Vậy bán kính đường tròn ngoại tiếp $\triangle II_1I_2$ bằng bán kính đường tròn nội tiếp $\triangle ABC$.

**Thí dụ 2.3.** *Cho $\triangle ABC$ vuông tại $A$, đường phân giác trong $AD$. Gọi $M, N$ theo thứ tự là hình chiếu của $D$ trên hai cạnh $AB, AC$. Gọi $BN$ cắt $CM$ tại $K$; $AK$ cắt $DM$ tại $I$. Tính số đo $\widehat{BID}$.*

**Lời giải.**

*Trường hợp 1.* Xét $AB < AC$, khi đó điểm $I$ nằm giữa điểm $M$ và $D$. Gọi $E$ là giao điểm của $BN$ và $MD$; $F$ là giao điểm của $CM$ và $DN$. Ta có $AMDN$ là hình vuông. Áp dụng định lí Thalès, ta có:

$$\frac{MF}{FC} = \frac{BD}{DC} = \frac{BM}{MA} = \frac{BM}{DN} = \frac{ME}{ED}.$$

Suy ra $EF \parallel CD$ hay $EF \parallel BC \quad (1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig13.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.3 (Trường hợp 1: AB < AC)">
</figure>

Áp dụng định lí Thalès, ta có:

$$\frac{AN}{AB} = \frac{DN}{AB} = \frac{NC}{AC} = \frac{NF}{AM} = \frac{NF}{AN}.$$

Suy ra $\triangle ANF \backsim \triangle BAN$ (c.g.c). Do đó $\widehat{NAF} = \widehat{NBA}$, suy ra $AF \perp BN$.

Chứng minh tương tự có $AE \perp CM$.

Xét $\triangle AEF$ có $AF \perp BN$, $AE \perp CM$. Suy ra $K$ là trực tâm $\triangle AEF$ nên $AI \perp EF \quad (2)$.

Từ $(1)$ và $(2)$ có $AI \perp BD$ mà $DM \perp AB$. Suy ra $I$ là trực tâm $\triangle ABD$.

Do đó $\widehat{BID} = 180^\circ - \widehat{BAD} = 180^\circ - 45^\circ = 135^\circ$.

*Trường hợp 2.* Xét $AB > AC$, khi đó $D$ nằm giữa $M$ và $I$. Chứng minh tương tự trường hợp 1 ta được $\widehat{BID} = 45^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig14.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.3 (Trường hợp 2: AB > AC)">
</figure>

*Trường hợp 3.* Xét $AB = AC$, khi đó $D \equiv I$ nên $\widehat{BID}$ không xác định.

Vậy:
- Nếu $AB < AC$ thì $\widehat{BID} = 135^\circ$.
- Nếu $AB > AC$ thì $\widehat{BID} = 45^\circ$.

**Thí dụ 2.4.** *Cho $\triangle ABC$, trung tuyến $AM$. Gọi $O_1, O_2$ theo thứ tự là giao điểm của các đường phân giác trong hai $\triangle ABM$ và $\triangle ACM$. Chứng minh rằng: $AB = AC \Leftrightarrow MO_1 = MO_2$.*

**Lời giải.**

a) Giả sử $\triangle ABC$ cân tại $A$, suy ra $\triangle AMB = \triangle AMC$ (c.c.c).

Vẽ $O_1H \perp BM$, $O_2K \perp CM$ ($H, K \in BC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig15.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.4a">
</figure>

Suy ra $O_1H = O_2K$, $\widehat{AMH} = \widehat{AMK} = 90^\circ$.

Do đó $\triangle O_1MH = \triangle O_2MK$ (g.c.g). Suy ra $MO_1 = MO_2$ (đpcm).

b) Ngược lại, giả sử $MO_1 = MO_2$, ta chứng minh $AB = AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig16.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.4b">
</figure>

Giả sử $AB < AC$, gọi $r_1$ là khoảng cách từ $O_1$ đến các cạnh của $\triangle AMB$; $r_2$ là khoảng cách từ $O_2$ đến các cạnh của $\triangle AMC$; gọi $p_1, p_2$ lần lượt là chu vi của $\triangle AMB$ và $\triangle AMC$. Do $AB < AC$ nên $p_1 < p_2$. Lại có: $S_{AMB} = S_{AMC} \Rightarrow p_1r_1 = p_2r_2$.

Suy ra: $r_1 > r_2 \quad (1)$. Từ $MO_1 = MO_2$ nên $\triangle MO_1O_2$ vuông cân tại $M$. Suy ra: $\widehat{O_1MH} = \widehat{MO_2K}$.

Do đó $\triangle O_1MH = \triangle MO_2K$ (cạnh huyền – góc nhọn). Suy ra $HM = O_2K = r_2 \quad (2)$.

Xét $\triangle MAB$ và $\triangle MAC$ có: $MA$ chung, $MB = MC$, $AB < AC$ (giả sử) suy ra $\widehat{AMB} < \widehat{AMC}$, mà $\widehat{AMB} + \widehat{AMC} = 180^\circ$ nên ta có $\widehat{AMB} < 90^\circ$. Do đó: $\widehat{O_1MH} < 45^\circ$, $\widehat{MO_1H} > 45^\circ$.

Xét $\triangle O_1MH$ có: $\widehat{O_1MH} < \widehat{MO_1H}$ nên $r_1 = O_1H < HM \quad (3)$.

Từ $(2)$ và $(3)$ suy ra $r_1 < r_2 \quad (4)$.

Ta có $(1)$ và $(4)$ mâu thuẫn với nhau. Vậy không xảy ra $AB < AC$.

Lập luận tương tự $AB > AC$ cũng không xảy ra. Vậy $AB = AC$ nên $\triangle ABC$ cân tại $A$.

**Thí dụ 2.5.** *Cho $\triangle ABC$ và đường phân giác trong $AK$. Biết giao điểm ba đường phân giác trong của $\triangle ABK$ trùng với giao điểm ba đường trung trực của $\triangle ABC$. Tính số đo các góc của $\triangle ABC$.*

**Lời giải.** Gọi $O$ là giao điểm ba đường phân giác trong của $\triangle ABK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig17.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.5">
</figure>

Đặt $\widehat{OAB} = \alpha$ nên $\widehat{OAB} = \widehat{OAK} = \alpha$; $\widehat{OBA} = \widehat{OBC}$.

Do $O$ đồng thời cũng là giao điểm ba đường trung trực $\triangle ABC$ nên $\widehat{OAB} = \widehat{OBA} = \alpha$.

Suy ra: $\widehat{OAB} = \widehat{OBA} = \widehat{OBC} = \widehat{OCB} = \widehat{OAK} = \alpha$.

Do $AK$ là phân giác $\widehat{BAC}$ nên $\widehat{BAK} = \widehat{CAK} = 2\alpha$.

Mặt khác, do $OA = OC$, nên $\triangle OAC$ cân tại $O$ nên $\widehat{OAC} = \widehat{OCA} = 3\alpha$.

Vậy $\widehat{ABC} = 2\alpha$, $\widehat{BAC} = \widehat{BCA} = 4\alpha$.

Xét $\triangle ABC$ có: $\widehat{ABC} + \widehat{BAC} + \widehat{BCA} = 180^\circ \Rightarrow 2\alpha + 4\alpha + 4\alpha = 180^\circ \Rightarrow \alpha = 18^\circ$.

Vậy: $\widehat{ABC} = 2 \cdot 18^\circ = 36^\circ$; $\widehat{BAC} = \widehat{BCA} = 4 \cdot 18^\circ = 72^\circ$.

**Thí dụ 2.6.** *Cho $\triangle ABC$ có $M$ là một điểm nằm trong tam giác. Gọi $P, Q, R, H, G$ lần lượt là trọng tâm của các tam giác $MBC, MAC, MAB, PQR, ABC$. Chứng minh ba điểm $M, H, G$ thẳng hàng.*

**Lời giải.** Gọi $D, E, F$ lần lượt là trung điểm của $BC, CA, AB$ thì $AG$ đi qua trung điểm của $EF$, $BG$ đi qua trung điểm $I$ của $DF$ nên $G$ là trọng tâm của $\triangle DEF$. Gọi $J$ là giao điểm của $MI$ và $PR$. Ta có $\dfrac{MR}{MF} = \dfrac{MP}{MD} = \dfrac{2}{3}$ nên $PR \parallel DF$.

Xét $\triangle MDF$ có $PR \parallel DF$, áp dụng định lí Thalès có $\dfrac{JR}{IF} = \dfrac{MJ}{MI} = \dfrac{JP}{ID}$. Mà $ID = IF$ suy ra $JP = JR$, $\dfrac{MJ}{MI} = \dfrac{2}{3}$. Lại có $\dfrac{MQ}{ME} = \dfrac{2}{3} \Rightarrow \dfrac{MJ}{MI} = \dfrac{MQ}{ME}$.

Do đó $JQ \parallel IE$. Gọi $K$ là giao điểm của $JQ$ và $MG$.

Áp dụng định lí Thalès có $\dfrac{JK}{KQ} = \dfrac{IG}{GE} = \dfrac{1}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art01-fig18.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.6">
</figure>

Lại có $QJ$ là đường trung tuyến của $\triangle PQR$, nên $K$ là trọng tâm của $\triangle PQR$.

Do đó $K \equiv H$. Vậy ba điểm $M, H, G$ thẳng hàng.

## Một số bài toán tương tự

**Bài 1.** Ba xưởng máy nằm ở ba đỉnh của $\triangle ABC$, có độ dài các cạnh là $BC = a = 1{,}2\text{ km}$, $AC = b = 1{,}0\text{ km}$, $AB = c = 0{,}8\text{ km}$. Công nhân ở ba xưởng máy ở chung trong một nhà tập thể đặt tại giao điểm $O$ ba đường phân giác trong của $\triangle ABC$. Hằng ngày một ô tô đưa công nhân từ nhà tập thể đến ba xưởng máy rồi trở về $O$. Hỏi ô tô đi theo cách nào thì tổng độ dài quãng đường là ngắn nhất?

**Bài 2.** Cho $\triangle ABC$ nhọn, đường cao $AH$. Gọi $E$ và $F$ là các điểm đối xứng của $H$ qua các cạnh $AB, AC$. Gọi $M, N$ lần lượt là giao điểm của $EF$ với $AB, AC$.
a) Chứng minh rằng: $AH, BN, CM$ là các đường phân giác trong của $\triangle HMN$.
b) Chứng minh rằng: $AH, BN, CM$ là các đường cao của tam giác $\triangle ABC$.

**Bài 3.** Cho $\triangle ABC$ và các đường phân giác trong $AD, BE, CF$ của $\triangle ABC$ với $D \in BC, E \in CA, F \in AB$. Chứng minh rằng: $DE \perp DF \Leftrightarrow \widehat{BAC} = 120^\circ$.

**Bài 4.** Cho $\triangle ABC$ có $\widehat{BAC} = 45^\circ$, đường cao $BD$ và $CE$ cắt nhau tại $H$. Gọi $I$ là trung điểm của $DE$. Chứng minh rằng đường thẳng $HI$ đi qua trọng tâm $\triangle ABC$.

**Bài 5.** Cho $\triangle ABC$ đều và điểm $M$ nằm trong tam giác. Gọi $D, E, F$ lần lượt là các điểm đối xứng của $M$ qua $BC, CA, AB$. Chứng minh rằng $\triangle ABC$ và $\triangle DEF$ có cùng trọng tâm.

**Bài 6.** Cho $\triangle ABC$ đều, các đường cao $AH, BK$ cắt nhau tại điểm $G$. Tia phân giác của $\widehat{BKH}$ cắt các đoạn thẳng $CG, AH, BC$ lần lượt tại $M, N, P$. Chứng minh rằng $KM = NP$.

**Bài 7.** Cho $\triangle ABC$ nhọn có đường cao $AD$ ($D$ nằm giữa $B$ và $C$) thoả mãn $AD = CD = 3BD$. Gọi $O$ và $H$ theo thứ tự là giao điểm của ba đường trung trực và trực tâm của $\triangle ABC$. Tính tỉ số $\dfrac{BC}{OH}$.

**Bài 8.** Cho $\triangle ABC$ với đường trung tuyến $BD$, đường phân giác $BE$. Đường thẳng đi qua $C$ vuông góc với $BE$ tại $F$ và cắt đường thẳng $BD$ ở $G$. Chứng minh rằng $DF$ đi qua trung điểm của đoạn thẳng $GE$.

**Bài 9.** Cho $\triangle ABC$ không cân, có $G$ là trọng tâm và $I$ là giao điểm ba đường phân giác trong tam giác. Chứng minh rằng nếu $AB^2 - AC^2 = 2(IB^2 - IC^2)$ thì $GI \parallel BC$.

**Bài 10.** Cho $\triangle ABC$ nhọn, các đường cao $BK$ và $CL$ cắt nhau tại $H$; gọi $M$ là trung điểm $BC$. Một đường thẳng đi qua $H$ lần lượt cắt $AB, AC$ tại $P, Q$. Gọi $I$ là trực tâm của $\triangle BHP$. Chứng minh rằng $HP = HQ$ khi và chỉ khi $MP = MQ$.

**Bài 11.** Cho $\triangle ABC$ đều cạnh $a$ có $AD, BE, CF$ là các đường cao. Điểm $M$ bất kì nằm trong $\triangle ABC$. Gọi $I, K, L$ lần lượt là hình chiếu của $M$ trên các cạnh $AD, BE, CF$. Tính tổng $AI + BK + CL$ theo $a$.
