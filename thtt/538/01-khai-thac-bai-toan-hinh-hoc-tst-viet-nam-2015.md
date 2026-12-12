---
layout: thtt_article
title: "Khai thác bài toán hình học trong đề thi TST Việt Nam 2015"
slug: "01-khai-thac-bai-toan-hinh-hoc-tst-viet-nam-2015"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 538
month: 4
year: 2022
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/538/01-khai-thac-bai-toan-hinh-hoc-tst-viet-nam-2015/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong kì thi chọn Đội tuyển Việt Nam dự thi học sinh giỏi Toán Quốc tế IMO (International Mathematical Olympiad) ngày thứ nhất có bài toán hình học hay, phù hợp với đối tượng học sinh lớp 9 như sau:

**Bài toán 1.** *Cho đường tròn $(O)$ có dây $BC$ cố định và không phải là đường kính. Xét điểm $A$ di chuyển trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn và $AB < AC$. Gọi $I, H$ lần lượt là trung điểm của cạnh $BC$, trực tâm tam giác $ABC$. Tia $IH$ cắt đường tròn $(O)$ tại $K$, đường thẳng $AH$ cắt đường thẳng $BC$ tại $D$ và đường thẳng $KD$ cắt lại đường tròn $(O)$ tại $M$. Từ điểm $M$ kẻ đường thẳng vuông góc với $BC$ cắt $AI$ tại điểm $N$.*
*a) Chứng minh rằng điểm $N$ luôn thuộc đường tròn cố định khi $A$ thay đổi.*
*b) Đường tròn tiếp xúc với $AK$ ở $A$ và đi qua $N$ cắt $AB, AC$ lần lượt tại $P, Q$. Gọi $J$ là trung điểm của $PQ$. Chứng minh rằng đường thẳng $AJ$ luôn đi qua một điểm cố định.*

## Lời giải

### a) Cách 1 (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Vẽ đường kính $AE$ của đường tròn $(O)$ và kéo dài $AI$ cắt đường tròn $(O)$ tại điểm thứ hai là $F$, ta dễ dàng chứng minh được tứ giác $BHCE$ là hình bình hành nên ba điểm $E, I, H$ thẳng hàng. Mà ba điểm $I, H, K$ thẳng hàng nên suy ra bốn điểm $K, H, I, E$ thẳng hàng và $\widehat{AKI} = \widehat{AKE} = 90^\circ$. Ta có $\widehat{AKI} = \widehat{ADI} = 90^\circ \Rightarrow AKDI$ là tứ giác nội tiếp.

$$\Rightarrow \widehat{BDK} = \widehat{KAI}$$

$$\Rightarrow \frac{1}{2}\left(\text{sđ}\widehat{BK} + \text{sđ}\widehat{MC}\right) = \frac{1}{2}\text{sđ}\widehat{KBF}$$

$$\Rightarrow \text{sđ}\widehat{MC} = \text{sđ}\widehat{FB} \Rightarrow \text{sđ}\widehat{MB} = \text{sđ}\widehat{FC}$$

$$\Rightarrow BF = MC \text{ và } BM = FC$$

$$\Rightarrow \triangle BIM = \triangle CIF \text{ (c.g.c)} \Rightarrow \widehat{BIM} = \widehat{CIF}$$

$$\Rightarrow \widehat{BIM} = \widehat{BIN} \quad (\text{do } \widehat{BIN} = \widehat{CIF}).$$

Xét $\triangle IMN$ có $ID \perp MN$ và $\widehat{BIM} = \widehat{BIN} \Rightarrow ID$ là đường trung trực của $MN \Rightarrow M$ và $N$ đối xứng với nhau qua $BC \Rightarrow \widehat{BNC} = \widehat{BMC} = 180^\circ - \widehat{BAC}$ (không đổi) $\Rightarrow N$ nằm trên cung chứa góc $180^\circ - \widehat{BAC}$ dựng trên đoạn thẳng $BC$ là cung tròn cố định. Vậy điểm $N$ luôn thuộc đường tròn cố định khi $A$ thay đổi.

### a) Cách 2 (h.2)

Tương tự cách 1 ta chứng minh được $IK \perp AK$ và tứ giác $AKDI$ nội tiếp đường tròn.

Gọi $S$ là giao điểm của hai đường thẳng $AK$ và $BC$. Vì $AD \perp BC$ và $IK \perp AK$ nên $H$ là trực tâm của $\triangle SAI \Rightarrow \widehat{DAS} = \widehat{DIH} \Rightarrow \tan\widehat{DAS} = \tan\widehat{DIH} \quad (1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 1 cách 2">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $H$ là trực tâm $\triangle ABC \Rightarrow \widehat{DCA} = \widehat{DHB} \Rightarrow \tan\widehat{DCA} = \tan\widehat{DHB} \Rightarrow \frac{AD}{CD} = \frac{BD}{HD} \Rightarrow AD \cdot HD = CD \cdot BD \quad (2)$.

Ta lại có: $\triangle BDK \sim \triangle MDC \text{ (g.g)} \Rightarrow \frac{BD}{MD} = \frac{DK}{DC} \Rightarrow BD \cdot DC = MD \cdot DK \quad (3)$.

Từ $(1)$, $(2)$ và $(3) \Rightarrow SD \cdot DI = MD \cdot DK \Rightarrow SKIM$ là tứ giác nội tiếp $\Rightarrow \widehat{DIM} = \widehat{SKD} \quad (4)$.

Mặt khác $AKDI$ là tứ giác nội tiếp $\Rightarrow \widehat{SKD} = \widehat{DIN} \quad (5)$.

Từ $(4)$ và $(5) \Rightarrow \widehat{DIM} = \widehat{DIN}$. Từ đó suy ra được $M$ và $N$ đối xứng với nhau qua $BC \Rightarrow \widehat{BNC} = \widehat{BMC} = 180^\circ - \widehat{BAC}$ (không đổi) $\Rightarrow N$ nằm trên cung chứa góc $180^\circ - \widehat{BAC}$ dựng trên đoạn thẳng $BC$ là cung tròn cố định. Vậy điểm $N$ luôn thuộc đường tròn cố định khi $A$ thay đổi.

**Chú ý.** Chúng ta có thể chứng minh $DS \cdot DI = MD \cdot DK$ như sau (h.2):

Kéo dài $AD$ cắt đường tròn $(O)$ tại điểm thứ hai là $L$, ta có $\widehat{LBC} = \widehat{LAC} = \widehat{HBD} \Rightarrow \triangle HBD = \triangle LBD \text{ (g.c.g)} \Rightarrow H$ và $L$ đối xứng với nhau qua đường thẳng $BC \Rightarrow \widehat{DIL} = \widehat{DIH} = \widehat{DAS} \Rightarrow ASLI$ là tứ giác nội tiếp $\Rightarrow DL \cdot DA = DS \cdot DI$.

Ta lại có $DM \cdot DK = DL \cdot DA$ nên suy ra $SD \cdot DI = MD \cdot DK$.

### b) Cách 1 (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 1 câu b">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $\widehat{NQA} = \widehat{NAK} = \widehat{KDB} = \widehat{MDC} = \widehat{NDC}$ nên $DNQC$ là tứ giác nội tiếp. Vì $\widehat{CF} = \widehat{BM} \Rightarrow \widehat{QAN} = \widehat{BCM} = \widehat{BCN} = \widehat{DQN} \Rightarrow DQ$ là tiếp tuyến của đường tròn $(APNQ)$. Tương tự $DP$ là tiếp tuyến của đường tròn $(APNQ)$.

Gọi $G$ là giao điểm của $AD$ với đường tròn $(APNQ)$, ta có:
$$\triangle DPG \sim \triangle DAP \quad \text{và} \quad \triangle DQG \sim \triangle DAQ$$
$$\Rightarrow \frac{DP}{DA} = \frac{PG}{AP} \quad \text{và} \quad \frac{DQ}{DA} = \frac{QG}{AQ}$$
$$\Rightarrow \frac{PG}{AP} = \frac{QG}{AQ} \Rightarrow PG \cdot AQ = AP \cdot QG \quad (6).$$

Áp dụng định lý Ptolemy vào tứ giác nội tiếp $APNQ$ (thực tế là $APGQ$) có:
$$PG \cdot AQ + AP \cdot QG = AG \cdot PQ \quad (7).$$

Từ $(6)$ và $(7)$ suy ra:
$$PG \cdot AQ = AP \cdot QG = \frac{AG \cdot PQ}{2} = AG \cdot QJ \Rightarrow \frac{AQ}{QJ} = \frac{AG}{PG}$$
$$\Rightarrow \triangle AQJ \sim \triangle AGP \text{ (c.g.c)} \Rightarrow \widehat{QAJ} = \widehat{GAP} \quad (8).$$

Mặt khác ta dễ dàng chứng minh được: $\widehat{BAD} = \widehat{CAO} \quad (9)$.

Từ $(8)$ và $(9)$ suy ra: $\widehat{QAJ} = \widehat{CAO} \Rightarrow$ ba điểm $A, O, J$ thẳng hàng. Vậy đường thẳng $AJ$ luôn đi qua điểm cố định $O$.

### b) Cách 2

Gọi $J'$ là giao điểm của $AE$ và $PQ$. Ta có: $\widehat{PQA} = \widehat{PAK} = \widehat{IEB}$; $\widehat{QAJ'} = \widehat{EBI}$
$$\Rightarrow \triangle QAJ' \sim \triangle EBI \text{ (g.g)} \Rightarrow \frac{QJ'}{AJ'} = \frac{EI}{BI} \quad (*).$$

Vì $\widehat{PQA} = \widehat{PAK} = \widehat{IEB}$; $\widehat{QAJ'} = \widehat{EBI}$ nên áp dụng tính chất góc ngoài của tam giác vào các tam giác $APJ'$ và $CEI$ ta có:
$$\widehat{AJ'P} = \widehat{PQA} + \widehat{QAJ'} = \widehat{IEB} + \widehat{EBI} = \widehat{CIE}.$$

Mặt khác: $\widehat{ECI} = \widehat{PAJ'}$, từ đó suy ra:
$$\triangle APJ' \sim \triangle CEI \Rightarrow \frac{PJ'}{AJ'} = \frac{EI}{CI} \quad (**).$$

Kết hợp $(*)$, $(**)$ và $CI = BI$ suy ra:
$$\frac{QJ'}{AJ'} = \frac{PJ'}{AJ'} \Rightarrow QJ' = PJ' \Rightarrow J' \text{ là trung điểm của } PQ \Rightarrow J \equiv J'$$
nên ba điểm $A, J, O$ thẳng hàng.

## Các nhận xét và khai thác

**Nhận xét 1.** Cách giải thứ hai không cần sử dụng đến điểm $N$, có nghĩa là câu b) của đề thi đúng trong trường hợp tổng quát (tức là đường tròn này chỉ cần tiếp xúc với $AK$ và cắt các tia $AB, AC$ tại hai điểm $P, Q$). Vì vậy chúng ta có thể thay đổi câu b) của đề thi cho phù hợp hơn như sau: *"Một đường tròn thay đổi luôn tiếp xúc với $AK$ ở $A$ và cắt các tia $AB, AC$ lần lượt tại hai điểm $P, Q$. Gọi $J$ là trung điểm của $PQ$. Chứng minh rằng đường thẳng $AJ$ luôn đi qua một điểm cố định"*. Đây chính là nội dung của câu 4c trong đề thi tuyển sinh vào lớp 10 Trường THPT chuyên Phan Bội Châu, tỉnh Nghệ An, năm học 2021–2022.

**Nhận xét 2.** Gọi $L$ là trung điểm của $AM$, từ bài toán 1 chúng ta thu được một số kết quả sau:

**Kết quả 1.** *$BC, AM$ lần lượt là đường phân giác của $\widehat{AIM}$ và $\widehat{BLC}$.*

*Chứng minh (h.4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4 — Tứ giác điều hòa ABMC">
  <figcaption>Hình 4</figcaption>
</figure>

Vì $\widehat{BM} = \widehat{CF} \Rightarrow \widehat{BAM} = \widehat{CAI} \Rightarrow \widehat{BAI} = \widehat{CAM} \Rightarrow \triangle ABI \sim \triangle AMC \text{ (g.g)}$
$$\Rightarrow \begin{cases} \widehat{BIA} = \widehat{MCA} & (1) \\ \dfrac{AB}{AM} = \dfrac{BI}{MC} \Rightarrow AB \cdot MC = AM \cdot BI & (2) \end{cases}$$

Vì $\widehat{BAM} = \widehat{CAI}$ và $\widehat{BMA} = \widehat{ICA} \Rightarrow \triangle ABM \sim \triangle AIC \text{ (g.g)} \Rightarrow \frac{AM}{AC} = \frac{BM}{IC} \Rightarrow AC \cdot BM = AM \cdot IC \quad (3)$.

Từ $(2)$, $(3)$ và $BI = CI$ suy ra:
$$AC \cdot BM = AB \cdot MC = AM \cdot BI \quad (*)$$
$$\Rightarrow AC \cdot BM = AM \cdot BI \Rightarrow \frac{BI}{BM} = \frac{AC}{AM} \Rightarrow \triangle IBM \sim \triangle CAM \text{ (c.g.c)} \Rightarrow \widehat{BIM} = \widehat{ACM} \quad (4).$$

Từ $(1)$ và $(4) \Rightarrow \widehat{BIM} = \widehat{BIA} \Rightarrow BC$ là đường phân giác của $\widehat{AIM}$. Tương tự ta có $AM$ là đường phân giác của $\widehat{BLC}$.

**Kết quả 2.** *Các tứ giác $AOIM$ và $BLOC$ nội tiếp đường tròn.*

*Chứng minh (h.4).* Từ $\widehat{BIA} = \widehat{MCA}$ và $\widehat{BIM} = \widehat{ACM}$ (theo phần chứng minh ở kết quả 1) $\Rightarrow \widehat{AIM} = 2\widehat{MCA}$. Mặt khác $\widehat{AOM} = 2\widehat{MCA}$. Từ đó ta có $\widehat{AIM} = \widehat{AOM}$ nên $AOIM$ là tứ giác nội tiếp. Tương tự ta có $BLOC$ là tứ giác nội tiếp.

**Kết quả 3.** *Các tiếp tuyến của đường tròn $(O)$ tại $B$ và $C$ cắt nhau tại một điểm nằm trên đường thẳng $AM$.*

*Chứng minh (h.5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5 — Tiếp tuyến tại B và C cắt nhau trên AM">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $R$ là giao điểm của tia $AM$ với tiếp tuyến của đường tròn $(O)$ tại $B$; gọi $R'$ là giao điểm của tia $AM$ với tiếp tuyến của đường tròn $(O)$ tại $C$. Ta có $\triangle RMB \sim \triangle RBA \text{ (g.g)}$
$$\Rightarrow \frac{RM}{RB} = \frac{RB}{RA} = \frac{BM}{AB} \Rightarrow \frac{RM}{RA} = \left(\frac{BM}{AB}\right)^2 \quad (1).$$

Tương tự: $\triangle R'MC \sim \triangle R'CA \text{ (g.g)}$
$$\Rightarrow \frac{R'M}{R'C} = \frac{R'C}{R'A} = \frac{CM}{AC} \Rightarrow \frac{R'M}{R'A} = \left(\frac{MC}{AC}\right)^2 \quad (2).$$

Mặt khác từ đẳng thức $(*)$ ở kết quả 1 $\Rightarrow \frac{BM}{AB} = \frac{MC}{AC} \quad (3)$.

Từ $(1)$, $(2)$ và $(3)$ suy ra:
$$\frac{RM}{RA} = \frac{R'M}{R'A} \Rightarrow \frac{RA - RM}{RA} = \frac{R'A - R'M}{R'A} \text{ hay } \frac{AM}{RA} = \frac{AM}{R'A} \Rightarrow RA = R'A \Rightarrow R \equiv R'.$$

*Chú ý.* Tương tự ta chứng minh được các tiếp tuyến của đường tròn $(O)$ tại $A$ và $M$ cắt nhau tại một điểm nằm trên đường thẳng $BC$.

**Kết quả 4.** *$BL$ và $BC$ đối xứng với nhau qua đường phân giác của $\widehat{ABM}$.*

*Chứng minh (h.4).* Từ đẳng thức $(*)$ ở kết quả 1 suy ra:
$$AB \cdot MC = AM \cdot BI = AM \cdot \frac{BC}{2} = BC \cdot \frac{AM}{2} = BC \cdot AL$$
$$\Rightarrow \frac{AB}{AL} = \frac{BC}{MC} \Rightarrow \triangle BAL \sim \triangle BCM \text{ (c.g.c)} \Rightarrow \widehat{ABL} = \widehat{CBM},$$
suy ra $BL$ và $BC$ đối xứng với nhau qua đường phân giác của $\widehat{ABM}$.

*Chú ý.* Vì $\widehat{BAM} = \widehat{CAI}$ nên ta cũng có $AM$ và $AI$ đối xứng với nhau qua đường phân giác của $\widehat{BAC}$.

**Kết quả 5.** *$BL + LC = AI + MI$.*

*Chứng minh (h.6).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6 — Chứng minh BL + LC = AI + MI">
  <figcaption>Hình 6</figcaption>
</figure>

Gọi $T$ là giao điểm thứ hai của $BL$ và đường tròn $(O)$. Theo kết quả 4 ta có $\widehat{ABL} = \widehat{CBM} \Rightarrow \widehat{AT} = \widehat{MC}$. Mà theo bài toán 1 ta có $\widehat{BM} = \widehat{CF} \Rightarrow \widehat{BF} = \widehat{CM}$. Suy ra $\widehat{AT} = \widehat{BF} \Rightarrow AB \parallel FT \Rightarrow ATFB$ là hình thang cân $\Rightarrow BT = AF \quad (1)$.

Từ $\widehat{AT} = \widehat{MC} \Rightarrow \begin{cases} AT = MC \\ \widehat{AC} = \widehat{MT} \Rightarrow \widehat{TAL} = \widehat{CML} \end{cases}$.

Xét $\triangle ALT$ và $\triangle MLC$ có: $AT = MC$; $\widehat{TAL} = \widehat{CML}$; $AL = ML \Rightarrow \triangle ALT = \triangle MLC \text{ (c.g.c)} \Rightarrow LT = CL \Rightarrow BL + LC = BL + LT = BT \quad (2)$.

Mặt khác ở cách 1 của bài toán 1 ta có: $\triangle BIM = \triangle CIF \text{ (c.g.c)} \Rightarrow MI = IF \Rightarrow AI + MI = AI + IF = AF \quad (3)$.

Từ $(1)$, $(2)$ và $(3)$ suy ra: $BL + LC = AI + MI$.

Đến đây chắc hẳn sẽ có nhiều bạn đọc vẫn có thắc mắc là tại sao lại thu được các kết quả như trên. Câu trả lời đó là do có kết quả $\widehat{BAM} = \widehat{CAI}$ (hoặc $\widehat{AIB} = \widehat{MIB}$) nên suy ra tứ giác $ABMC$ là tứ giác điều hòa (tứ giác nội tiếp có tích các cặp cạnh đối bằng nhau được gọi là tứ giác điều hòa).

**Nhận xét 3.** Ở câu b) của bài toán 1 ta có ba điểm $A, J, O$ thẳng hàng (h.7) $\Rightarrow \widehat{QAJ} = \widehat{CAO}$, mà ta dễ dàng chứng minh được $\widehat{BAD} = \widehat{CAO} \Rightarrow \widehat{QAJ} = \widehat{BAD}$ nên $AJ$ và $AD$ đối xứng với nhau qua đường phân giác của $\widehat{PAQ}$. Vì vậy nếu gọi $G$ là giao điểm của tia $AD$ với đường tròn $(APQ)$ thì ta có $APGQ$ là tứ giác điều hòa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7 — Tứ giác điều hòa APGQ">
  <figcaption>Hình 7</figcaption>
</figure>

Thật vậy ta có: $\widehat{PAG} = \widehat{QAJ}$ và $\widehat{PGA} = \widehat{JQA} \Rightarrow \triangle APG \sim \triangle AJQ \text{ (g.g)} \Rightarrow \frac{PG}{JQ} = \frac{AG}{AQ} \Rightarrow PG \cdot AQ = AG \cdot JQ \quad (1)$.

Mặt khác: $\widehat{APJ} = \widehat{AGQ}$ và $\widehat{PAG} = \widehat{QAJ} \Rightarrow \widehat{PAJ} = \widehat{QAG} \Rightarrow \triangle APJ \sim \triangle AGQ \text{ (g.g)} \Rightarrow \frac{AP}{AG} = \frac{PJ}{GQ} \Rightarrow AP \cdot GQ = AG \cdot PJ \quad (2)$.

Kết hợp $(1)$, $(2)$ và $PJ = QJ \Rightarrow PG \cdot AQ = AP \cdot GQ$ nên $APGQ$ là tứ giác điều hòa.

Vì vậy nếu kí hiệu đường tròn ngoại tiếp tam giác $APQ$ là $(APQ)$; gọi $O'$ là tâm đường tròn $(APQ)$ và $X$ là trung điểm của $AG$, thì ta lại có thêm một số kết quả sau:

- **Kết quả 1.1.** *$PQ, AD$ lần lượt là đường phân giác của $\widehat{AJG}$ và $\widehat{PXQ}$.*
- **Kết quả 2.1.** *Các tứ giác $PXO'Q$ và $AO'JG$ nội tiếp đường tròn.*
- **Kết quả 3.1.** *Các tiếp tuyến của đường tròn $(APQ)$ tại $P$ và $Q$ cắt nhau tại một điểm nằm trên đường thẳng $AD$.*
- **Kết quả 4.1.** *$PX$ và $PQ$ đối xứng với nhau qua đường phân giác của $\widehat{APG}$.*
- **Kết quả 5.1.** *$PX + XQ = AJ + JG$.*

**Nhận xét 4.** Rõ ràng nếu thay câu b) bằng một trong năm kết quả mới này thì việc học sinh tìm ra được lời giải sẽ có phần khó hơn vì nó đã giấu đi bản chất ba điểm $A, J, O$ thẳng hàng.
