---
layout: thtt_article
title: "Rèn luyện kĩ năng khai thác, mở rộng một bài toán hình học lớp 9"
slug: "ren-luyen-ky-nang-khai-thac-mo-rong-bai-toan-hinh-hoc-lop-9"
section: "Diễn đàn dạy học toán"
author: "Lê Thảo Nguyên (GV THCS Đại Mỗ, Từ Liêm, Hà Nội)"
issue: 546
month: 12
year: 2022
magazine_pages: "32–37"
pages: "32–37"
lang: vi
permalink: /thtt/546/ren-luyen-ky-nang-khai-thac-mo-rong-bai-toan-hinh-hoc-lop-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Khi giảng dạy bộ môn hình học lớp 9, sách giáo khoa và sách bài tập chỉ đưa ra các bài tập tương đối đơn giản. Nhưng trong thực tế các bài toán áp dụng các tính chất, định lí hình học rất phong phú đa dạng và có nhiều bài toán khó đối với học sinh lớp 9. Trong quá trình dạy bồi dưỡng học sinh khá giỏi, tôi thấy học sinh rất lúng túng trong việc tìm cách giải cho các dạng bài toán hình học, khó khăn trong việc kẻ thêm các đường phụ, dự đoán kết quả hình học và luôn mong muốn có một quy tắc chính xác, phương pháp giải cụ thể cho từng dạng bài toán.

Để hệ thống và sắp xếp các bài toán hình học đưa về các dạng, tôi dựa trên các bước:
- Nêu bài toán gốc ban đầu.
- Phân tích bài toán, nhắc lại các kiến thức liên quan đến bài toán.
- Khai thác bài toán theo các định hướng khác nhau.
- Phát biểu bài toán mới.

## 1. Bài toán gốc ban đầu

**Bài toán.** Các đường cao hạ từ đỉnh $A$ và $B$ của $\triangle ABC$ cắt nhau tại $H$ ($\widehat{C} \ne 90^\circ$) và cắt đường tròn ngoại tiếp $\triangle ABC$ lần lượt tại $D$ và $E$. Chứng minh:
a) $CD = CE$;
b) $\triangle BHD$ cân;
c) $CD = CH$.

*(Bài tập 95 – SGK Toán 9 tập 2 trang 105)*

**Phân tích bài toán.** Đây là bài tập nhằm củng cố lại kiến thức về đường tròn và góc với đường tròn, nên để giải bài tập ta cần chỉ rõ cho học sinh phương pháp cũng như các kiến thức liên quan. Cụ thể:
a) Để chứng minh $CD = CE$ ta cần chứng minh hai góc nội tiếp chắn hai cung đó bằng nhau; từ hai cung bằng nhau, ta suy ra hai dây bằng nhau.
b) Từ kết quả chứng minh ở câu a, ta chứng minh được $\triangle BHD$ cân tại $B$.
c) Từ kết quả chứng minh ở câu b, ta chứng minh được $BC$ là đường trung trực của $HD$, từ đó cũng suy ra $CD = CH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ bài toán gốc ban đầu">
</figure>

**Lời giải.** Gọi $M, N$ lần lượt là giao điểm của $AD$ với $BC$ và $BE$ với $AC$.

a) Ta có $\widehat{DAC} + \widehat{AHN} = 90^\circ$ và $\widehat{CBE} + \widehat{BHM} = 90^\circ \implies \widehat{DAC} + \widehat{AHN} = \widehat{CBE} + \widehat{BHM} \; (= 90^\circ)$. Mà $\widehat{AHN} = \widehat{BHM} \implies \widehat{DAC} = \widehat{CBE} \implies \overset{\frown}{EC} = \overset{\frown}{DC} \implies CD = CE$ (liên hệ giữa cung và dây).

b) Ta có $\overset{\frown}{CD} = \overset{\frown}{CE} \implies \widehat{EBC} = \widehat{CBD}$. Xét $\triangle BHD$ có $BM$ vừa là đường cao vừa là đường phân giác nên $\triangle BHD$ cân tại $B$.

c) Ta có $\triangle BHD$ cân tại $B \implies BC$ là đường trung trực của $HD$ (vì $BC$ chứa $BM$) $\implies CD = CH$.

## 2. Khai thác bài toán gốc ban đầu để phát hiện, xây dựng các bài tập hình học

Xuất phát từ bài toán trong sách giáo khoa Toán 9, giáo viên đưa ra các tình huống khai thác, mở rộng bài toán mới thông qua các hệ thống câu hỏi được xây dựng trong mỗi định hướng. Từ các định hướng đó, học sinh trả lời và phát biểu thành bài toán mới, tạo thành một hệ thống bài tập hình học. Qua đó có thể củng cố kiến thức, nâng cao năng lực tư duy sáng tạo, năng lực giải toán cho học sinh.

### Tình huống 1

Xét tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Khi đó trong bài toán xuất hiện các tam giác đồng dạng, các tứ giác nội tiếp. Vậy có thể khai thác được kết quả gì từ các tam giác đồng dạng cũng như các tứ giác nội tiếp đó?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ Tình huống 1: tam giác ABC và ba đường cao AD, BE, CF">
</figure>

- **Định hướng 1:** *Tứ giác $AEHF$ nội tiếp không? Vì sao?*
  - *Học sinh chứng minh:* Xét tứ giác $AEHF$ có $\widehat{AEH} = \widehat{AFH} = 90^\circ \implies \widehat{AEH} + \widehat{AFH} = 180^\circ$. Do đó $AEHF$ là tứ giác nội tiếp.
  - *Khai thác:* Tương tự ta có $BDHF$, $CDHE$ là tứ giác nội tiếp.

- **Định hướng 2:** *Các tứ giác $ABDE$; $BCEF$; $ACDF$ có nội tiếp không? Vì sao?*
  - *Học sinh chứng minh:* Xét tứ giác $ABDE$ có $\widehat{AEB} = \widehat{ADB} = 90^\circ$. Do đó $ABDE$ là tứ giác nội tiếp. Tương tự ta có $BCEF$; $ACDF$ là tứ giác nội tiếp.

- **Định hướng 3:** *Các tam giác $AEH$ và $ADC$ có đồng dạng không? So sánh $AE \cdot AC$ với $AH \cdot AD$?*
  - *Học sinh chứng minh:* Xét $\triangle AEH$ và $\triangle ADC$ có $\widehat{AEH} = \widehat{ADC} = 90^\circ$ và $\widehat{DAC}$ chung $\implies \triangle AEH \sim \triangle ADC$ (g.g) $\implies \dfrac{AE}{AD} = \dfrac{AH}{AC} \implies AE \cdot AC = AH \cdot AD$.
  - Tương tự $\triangle AFH \sim \triangle ADB$ (g.g) $\implies \dfrac{AF}{AD} = \dfrac{AH}{AB} \implies AF \cdot AB = AH \cdot AD$.
  - Xuất phát từ đỉnh $A$ ta có $AE \cdot AC = AH \cdot AD = AF \cdot AB$. Tương tự từ $B, C$ có $BF \cdot BA = BH \cdot BE = BD \cdot BC$ và $CE \cdot CA = CH \cdot CF = CD \cdot CB$.

- **Định hướng 4:** *Từ các đẳng thức $AH \cdot AD = AF \cdot AB$; $BH \cdot BE = BF \cdot BA$, cộng vế với vế ta được kết quả như thế nào?*
  - *Học sinh chứng minh:* $AH \cdot AD + BH \cdot BE = AF \cdot AB + BF \cdot BA = AB(AF + BF) = AB^2$.
  - Tương tự $AH \cdot AD + CH \cdot CF = AC^2$; $BH \cdot BE + CH \cdot CF = BC^2$. Cộng vế với vế ba đẳng thức trên ta được:
    $$AH \cdot AD + BH \cdot BE + CH \cdot CF = \dfrac{AB^2 + BC^2 + CA^2}{2}.$$

- **Định hướng 5:** *Các tam giác $BDH$ và $ADC$ có đồng dạng không? So sánh $DH \cdot DA$ với $DB \cdot DC$?*
  - *Học sinh chứng minh:* Xét $\triangle BDH$ và $\triangle ADC$ có $\widehat{BDH} = \widehat{ADC} = 90^\circ$ và $\widehat{BHD} = \widehat{ACD}$ (cùng bù với $\widehat{EHD}$) $\implies \triangle BDH \sim \triangle ADC$ (g.g) $\implies \dfrac{BD}{AD} = \dfrac{DH}{DC} \implies DH \cdot DA = DB \cdot DC$.
  - Tương tự: $EH \cdot EB = EA \cdot EC$; $FH \cdot FC = FA \cdot FB$.

- **Định hướng 6:** *Chứng minh $AD \cdot BC = BE \cdot AC = CF \cdot AB$.*
  - *Cách 1:* $\triangle ADC \sim \triangle BEC$ (g.g) $\implies \dfrac{AD}{BE} = \dfrac{AC}{BC} \implies AD \cdot BC = BE \cdot AC$. Tương tự suy ra $AD \cdot BC = BE \cdot AC = CF \cdot AB$.
  - *Cách 2:* $S_{\triangle ABC} = \dfrac{1}{2} AD \cdot BC = \dfrac{1}{2} BE \cdot AC = \dfrac{1}{2} CF \cdot AB \implies AD \cdot BC = BE \cdot AC = CF \cdot AB$.

**Bài toán 1.** Cho $\triangle ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Chứng minh rằng:
a) Các tứ giác $AEHF$; $BDHF$; $CDHE$ nội tiếp;
b) Các tứ giác $ABDE$; $BCEF$; $ACDF$ nội tiếp;
c) $AE \cdot AC = AH \cdot AD = AF \cdot AB$; $BD \cdot BC = BH \cdot BE = BF \cdot BA$; $CE \cdot CA = CH \cdot CF = CD \cdot CB$;
d) $DH \cdot DA = DB \cdot DC$; $EH \cdot EB = EA \cdot EC$; $FH \cdot FC = FA \cdot FB$;
e) $AD \cdot BC = BE \cdot AC = CF \cdot AB$;
f) $AH \cdot AD + BH \cdot BE + CH \cdot CF = \dfrac{AB^2 + BC^2 + CA^2}{2}$.

### Tình huống 2

Xét $\triangle ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$ và cắt đường tròn lần lượt tại $M, N, P$. Từ các tứ giác nội tiếp có thể có trong hình vẽ, có thể suy ra các cặp góc, cặp cạnh, cặp tam giác nào bằng nhau?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ Tình huống 2: giao điểm M, N, P của ba đường cao với đường tròn ngoại tiếp">
</figure>

- **Định hướng 1:** *Chứng minh $EB$ là tia phân giác của góc $\widehat{DEF}$.*
  - *Cách 1:* Tứ giác $BCEF$ nội tiếp $\implies \widehat{FEB} = \widehat{FCB}$. Tứ giác $CEHD$ nội tiếp $\implies \widehat{HED} = \widehat{HCD} \implies \widehat{FEH} = \widehat{HED}$. Suy ra $EB$ là tia phân giác của góc $\widehat{DEF}$.
  - *Cách 2:* Tứ giác $ACDF$ nội tiếp $\implies \widehat{FAH} = \widehat{HCD}$. Tứ giác $AEHF$ nội tiếp $\implies \widehat{FAH} = \widehat{FEH}$. Tứ giác $CDHE$ nội tiếp $\implies \widehat{HCD} = \widehat{HED} \implies \widehat{FEH} = \widehat{HED}$.
  - *Khai thác:* Tương tự $DA$ là phân giác $\widehat{EDF}$, $FC$ là phân giác $\widehat{DFE}$, nên $H$ là tâm đường tròn nội tiếp $\triangle DEF$ và $H$ cách đều ba cạnh của $\triangle DEF$. Ngoài ra $\widehat{PNB} = \widehat{FCB} = \widehat{FEB}$ (đồng vị) nên $EF \parallel NP$; tương tự $ED \parallel NM$, $DF \parallel MP$, do đó $H$ cũng là tâm đường tròn nội tiếp $\triangle MNP$.

- **Định hướng 2:** *Chỉ ra mối quan hệ giữa $H$ và $M$?*
  - *Cách 1:* Tứ giác $CEHD$ nội tiếp nên $\widehat{BHM} = \widehat{DCE}$, mà $\widehat{BMH} = \widehat{DCE}$ (hai góc nội tiếp cùng chắn cung $AB$) $\implies \widehat{BMH} = \widehat{BHM} \implies \triangle BHM$ cân tại $B$, lại có $BD$ là đường cao nên $BD$ là đường trung trực của $HM$. Vậy $H$ và $M$ đối xứng nhau qua $BC$.
  - *Cách 2:* Chứng minh $\triangle CHM$ cân tại $C$.
  - *Cách 3:* $\widehat{HBD} = \widehat{HAE}$ (cùng phụ $\widehat{ACB}$), mà $\widehat{HAE} = \widehat{MBD}$ (cùng chắn cung $MC$) $\implies \widehat{HBD} = \widehat{MBD} \implies \triangle BHM$ cân tại $B$.
  - *Khai thác:* Tương tự $H$ và $N$ đối xứng qua $AC$; $H$ và $P$ đối xứng qua $AB$. Suy ra $EF, DE, DF$ lần lượt là đường trung bình của $\triangle HNP, \triangle HMN, \triangle HMP$, nên $EF \parallel NP$ và $EF = \dfrac{1}{2}NP$. (Cũng có thể chứng minh $EF \parallel NP$ qua hai tứ giác nội tiếp $BCEF$ và $BCNP$: $\widehat{BEF} = \widehat{BCF} = \widehat{BNP}$).

- **Định hướng 3:** *Khai thác các tam giác bằng nhau.*
  - ?1. Ta có $BM = BH,\; CM = CH \implies \triangle BMC = \triangle BHC$. Tương tự $\triangle APB = \triangle AHB$, $\triangle ANC = \triangle AHC$.
  - ?2. Các đường tròn ngoại tiếp các tam giác $\triangle AHB, \triangle BHC, \triangle AHC$ có bán kính bằng bán kính đường tròn ngoại tiếp $\triangle ABC$.

- **Định hướng 4:** *Vẽ bán kính $OA$, dự đoán vị trí tương đối giữa $OA$ và $EF$?*
  - *Cách 1:* $AP = AN$ nên $OA$ là đường trung trực của $NP$, do đó $OA \perp NP$. Mà $NP \parallel EF$ nên $OA \perp EF$.
  - *Cách 2:* $MA$ là tia phân giác $\widehat{NMP}$ nên $A$ là điểm chính giữa cung $NP \implies OA \perp NP \implies OA \perp EF$.
  - *Cách 3:* Vẽ tiếp tuyến $Ax$ và dùng góc tạo bởi tia tiếp tuyến và dây cung.

**Bài toán 2.** Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$ và cắt đường tròn tâm $O$ lần lượt tại $M, N, P$. Chứng minh rằng:
a) $\triangle BHM; \triangle CHM$ cân; (a1) $\triangle AHN; \triangle CHN$ cân; (a2) $\triangle AHP; \triangle BHP$ cân;
b) Bán kính đường tròn ngoại tiếp các tam giác $\triangle AHB, \triangle BHC, \triangle AHC$ bằng bán kính đường tròn ngoại tiếp $\triangle ABC$;
c) $DH$ là tia phân giác góc $\widehat{EDF}$; (c1) $EH$ là tia phân giác góc $\widehat{DEF}$; (c2) $FH$ là tia phân giác góc $\widehat{DFE}$;
d) $H$ là tâm đường tròn nội tiếp tam giác $DEF$; (d1) $H$ cách đều ba cạnh của tam giác $DEF$;
e) $H$ và $M$ đối xứng nhau qua $BC$;
f) $EF \parallel NP$ và $OA \perp EF$.

### Tình huống 3

Xét $\triangle ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE$ cắt nhau tại $H$. Gọi $I$ là trung điểm của $BC$ và $K$ là điểm đối xứng với $H$ qua $I$ thì có thể có thêm các kết quả gì?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ Tình huống 3: đường kính AK và đường thẳng Euler">
</figure>

- **Định hướng 1:** Tứ giác $BHCK$ là hình bình hành $\implies BK \parallel CH$. Mà $CH \perp AB \implies BK \perp AB \implies \triangle ABK$ vuông tại $B$. Suy ra $AK$ là đường kính của $(O)$ hay $A, O, K$ thẳng hàng.
- **Định hướng 2:** Gọi $G = AI \cap OH$. Vì $I$ là trung điểm $HK$ nên $AI, HO$ là các đường trung tuyến của $\triangle AHK \implies G$ là trọng tâm $\triangle AHK \implies \dfrac{GI}{AI} = \dfrac{1}{3}$, suy ra $G$ là trọng tâm $\triangle ABC$. Ta cũng có $\dfrac{HG}{HO} = \dfrac{2}{3}$, $HG = 2GO$, và $OI$ là đường trung bình $\triangle KAH$ nên $AH = 2OI$. *(Mở rộng về đường thẳng Euler: $H, G, O$ thẳng hàng).*
- **Định hướng 3:** Gọi $J$ là trung điểm của $AH$.
  - ?1. Tứ giác $BCKM$: $\widehat{AMK} = 90^\circ \implies MK \parallel BC$, mặt khác $\widehat{CBM} = \widehat{CAM} = \widehat{HBC} = \widehat{BCK}$, vậy $BCKM$ là hình thang cân.
  - ?2. Tứ giác $JOIM$: $IO \parallel MJ$, mà $OA = OM$ và $JI = OA$ nên $JI = OM$, do đó $JOIM$ là hình thang cân.
- **Định hướng 4:** Tứ giác $ABMC$ nội tiếp nên theo định lí Ptolemy: $AB \cdot CM + AC \cdot BM = AM \cdot BC$. Mà $S_{ABMC} = \dfrac{1}{2} AM \cdot BC$ nên
  $$S_{ABMC} = \dfrac{AB \cdot CM + AC \cdot BM}{2}.$$

**Bài toán 3.** Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $I$ là trung điểm của $BC$ và $K$ là điểm đối xứng với $H$ qua $I$. $M$ là giao điểm của $AD$ và $(O)$. Chứng minh rằng:
a) Tứ giác $BHCK$ là hình bình hành và $AK$ là đường kính của $(O)$; (a1) $A, O, K$ thẳng hàng;
b) Các tứ giác $BCKM$ và $JOIM$ là hình thang cân (với $J$ là trung điểm $AH$);
c) Gọi $G$ là giao điểm của $AI$ và $OH$. Chứng minh $G$ là trọng tâm $\triangle ABC$; (c1) $G$ là trọng tâm $\triangle AHK$; (c2) $HG = 2GO$; (c3) $AH = 2OI$;
d) $S_{ABMC} = \dfrac{AB \cdot CM + AC \cdot BM}{2}$.

### Tình huống 4

Xét tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$. Xét các hình chiếu của $D$ trên $AB, BE, CF, AC$. Khi đó có những tứ giác nào nội tiếp được? Từ các tứ giác nội tiếp đó, ta có thể suy ra thêm kết luận nào khác?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ Tình huống 4: bốn hình chiếu M, N, P, Q thẳng hàng">
</figure>

- **Định hướng 1:** Gọi $M, N, P, Q$ lần lượt là các hình chiếu vuông góc của $D$ trên $AB, BE, CF, AC$.
  - ?1. Tứ giác $DNHP$ nội tiếp $\implies \widehat{HNP} = \widehat{HDP} \implies \widehat{HNP} = \widehat{DCH}$. Tứ giác $BMND$ nội tiếp $\implies \widehat{MNB} = \widehat{MDB}$. Mà $MD \parallel CF$ (cùng vuông góc với $AB$) $\implies \widehat{DCH} = \widehat{MDB}$. Do đó $\widehat{HNP} = \widehat{MNB}$.
  - ?2. Từ $\widehat{HNP} = \widehat{BNM}$ suy ra $M, N, P$ thẳng hàng. Tương tự $N, P, Q$ thẳng hàng. Vậy bốn điểm $M, N, P, Q$ thẳng hàng.
- **Định hướng 2:** Cho dây $BC$ cố định, điểm $A$ di chuyển trên cung lớn $BC$ của $(O)$ sao cho $\triangle ABC$ nhọn. Gọi $I$ là trung điểm $BC \implies I$ cố định $\implies OI$ không đổi. Mà $OI = \dfrac{1}{2}AH \implies AH$ không đổi. Vì $AH$ là đường kính đường tròn ngoại tiếp tứ giác $AEHF$, nên bán kính và diện tích đường tròn ngoại tiếp tứ giác $AEHF$ không đổi.
- **Định hướng 3:** Gọi $H'$ là điểm đối xứng với $H$ qua $BC$. Giả sử $BH = 2HE,\; AH = H'H$. Hai tam giác $HDE$ và $HAB$ có $\widehat{DHE} = \widehat{AHB}$ và $\dfrac{HE}{HB} = \dfrac{HD}{HA} = \dfrac{1}{2}$ nên $\triangle HDE \sim \triangle HAB$, suy ra $\dfrac{DH}{AH} = \dfrac{DE}{AB} = \dfrac{1}{2}$ và $\widehat{HDE} = \widehat{HAB}$. Do đó $DE \parallel AB$; áp dụng định lí Thales ta có $\dfrac{CE}{CA} = \dfrac{CD}{CB} = \dfrac{DE}{AB} = \dfrac{1}{2}$, suy ra $D, E$ là trung điểm của $BC, AC$, hay $AD, BE$ là đường trung trực của $BC, AC$. Điều này dẫn tới tam giác $ABC$ đều.

**Bài toán 4.** Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AD, BE, CF$ cắt nhau tại $H$.
a) Gọi $M, N, P, Q$ lần lượt là các hình chiếu vuông góc của $D$ lên $AB, BE, CF, AC$. Chứng minh bốn điểm $M, N, P, Q$ thẳng hàng.
b) Cho dây $BC$ cố định, điểm $A$ di chuyển trên cung lớn $BC$ của đường tròn $(O)$ sao cho tam giác $ABC$ là tam giác nhọn. Chứng minh rằng đường tròn ngoại tiếp tứ giác $AEHF$ có diện tích không đổi.
c) Gọi $H'$ là điểm đối xứng với $H$ qua $BC$. Giả sử $BH = 2HE,\; AH = H'H$. Chứng minh tam giác $ABC$ đều.
