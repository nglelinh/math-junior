---
layout: thtt_article
title: "Khai thác bài toán đi tìm kho báu"
slug: "01-khai-thac-bai-toan-di-tim-kho-bau"
section: "Dành cho Trung học cơ sở"
author: "NGƯT. Nguyễn Phước"
issue: 458
month: "08"
year: 2015
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/458/01-khai-thac-bai-toan-di-tim-kho-bau/
---

*NGƯT. Nguyễn Phước (Hiệu trưởng THCS Chu Văn An, Thừa Thiên Huế)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/photos/banner-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở — THTT Số 458">
  <figcaption>Chuyên mục Dành cho Trung học cơ sở</figcaption>
</figure>

Trên website `http://www.jstor.org` và `http://www.nctm.org`, Ông Thomas W. Shilgalis, Bà Atasa Shriki, Ông Daniel Scher đã được National Council of Teachers of Mathematics công bố các bài viết của mình có liên quan đến *Bài toán đi tìm kho báu*, các bài viết đã giải quyết được bài toán gốc và đã đưa ra nhiều cách giải. Trong hội thi khoa học kỹ thuật do Phòng GD – ĐT TP Huế và Sở GD – ĐT Thừa Thiên Huế trong năm học 2013–2014 có đề tài *"Đi tìm kho báu bằng Hình học và phần mềm GSP"* của hai học sinh lớp 9 Trường THCS Phạm Văn Đồng, TP Huế là *Nguyễn Viết Quang Khang* và *Trần Minh Hoàng* do cô giáo *Trương Thị Bích Phương* hướng dẫn, đã khai thác mở rộng hơn bài toán trên. Sau đây tác giả bài viết xin đưa ra bài toán gốc và một mở rộng hơn nữa của bài toán này.

**Bài toán đi tìm kho báu:** *Một nhóm cướp biển chôn báu vật của họ tại một kho ở trên một hòn đảo và vẽ lại tấm bản đồ như Hình 1 dưới đây: Trên đảo có một cây Cọ $C$ và dọc bờ biển có hai tảng đá $A$ và $B$. Từ cây Cọ $C$, một tên cướp biển bước đến tảng đá $A$, quay phải $90^\circ$ rồi đi thẳng đến vị trí $D$ sao cho $AD = AC$. Một tên cướp biển khác cũng từ cây Cọ $C$ bước đến tảng đá $B$, quay trái $90^\circ$ rồi đi thẳng đến vị trí $E$ sao cho $BE = BC$. Nhóm cướp biển chôn báu vật tại trung điểm $F$ của $DE$. Nhiều năm sau, một nhóm nhà thám hiểm có được tấm bản đồ kho báu và đã cùng nhau tìm đến hòn đảo nhưng chỉ thấy hai tảng đá nhưng không thấy vị trí cây cọ. Hỏi các nhà thám hiểm đã tìm kho báu bằng cách nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Bản đồ kho báu">
  <figcaption>Hình 1</figcaption>
</figure>

Bài toán đi tìm kho báu là một bài toán nổi tiếng được rất nhiều người đam mê toán quan tâm, nó được diễn đạt bằng ngôn ngữ toán học như sau:

**Bài toán 1.** *Cho tam giác $ABC$ ($AB$ cố định, $C$ tùy ý). Về phía ngoài tam giác $ABC$ ta dựng hai tam giác vuông cân $ADC$ và $BEC$ ($\widehat{CAD} = \widehat{CBE} = 90^\circ$). Chứng minh rằng trung điểm $F$ của $DE$ không phụ thuộc vào vị trí điểm $C$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Cách 1.1">
  <figcaption>Hình 2</figcaption>
</figure>

*Cách 1.1.* Kẻ $DG \perp AB$; $CH \perp AB$; $EI \perp AB$ ($G, H, I \in AB$). Ta có $\widehat{ACH} = \widehat{DAG}$ (cùng phụ với góc $CAH$); $AD = AC$ (giả thiết), suy ra $\triangle GDA = \triangle HAC \Rightarrow GD = AH$ và $AG = HC$. Tương tự có $EI = BH$ và $BI = HC$, nên

$$AB = GD + EI \quad \text{và} \quad AG = HC = BI.$$

Gọi $O$ là trung điểm của $AB$ ta có: $OA + AG = OB + BI \Rightarrow OG = OI$. Lúc đó $OF$ là đường trung bình của hình thang $GIED$, nên

$$OF = \frac{GD + EI}{2} = \frac{AB}{2} = OA = OB.$$

Suy ra tam giác $AFB$ vuông tại $F$. Lại có $OF$ là đường trung trực của đoạn $AB$, vì thế tam giác $AFB$ vuông cân tại $F$, suy ra $F$ là điểm cố định. Ta có điều cần chứng minh.

*Cách 1.2.* (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Cách 1.2">
  <figcaption>Hình 3</figcaption>
</figure>

Kẻ $AJ \perp DC$; $BK \perp CE$ ($J \in DC$; $K \in CE$), khi đó $JD = JC$; $KC = KE$. Dễ thấy tứ giác $CJFK$ là hình bình hành, nên $FK = JC = AC \cdot \sin 45^\circ$ và $KB = BC \cdot \sin 45^\circ \Rightarrow \dfrac{FK}{KB} = \dfrac{AC}{BC}$.

Lại có $\widehat{FKB} = \widehat{FKC} + 90^\circ = 270^\circ - \widehat{JCK} = 270^\circ - (360^\circ - \widehat{DCA} - \widehat{ECB} - \widehat{ACB}) \Rightarrow \widehat{FKB} = \widehat{ACB} \Rightarrow \triangle FKB \sim \triangle ACB$ (c.g.c) $\Rightarrow \widehat{KBF} = \widehat{CBA}$. Vậy $\widehat{FBA} = \widehat{ABC} \pm \widehat{FBC} = \widehat{KBF} \pm \widehat{FBC} = \widehat{KBC} = 45^\circ$. Tương tự: $\widehat{FAB} = 45^\circ$, do đó trung điểm $F$ của $DE$ là điểm cố định.

Hai em Khang và Hoàng đã giải quyết được **bài toán mở** sau:

**Bài toán 2.** *Cho tam giác $ABC$ ($AB$ cố định, $C$ tùy ý). Về phía ngoài tam giác $ABC$ ta dựng hai tam giác $ADC$ và $BEC$ thỏa mãn điều kiện $\dfrac{AD}{AC} = \dfrac{BE}{BC} = k > 0$; $\widehat{CAD} = \widehat{CBE} = 90^\circ$. Chứng minh rằng trung điểm $F$ của $DE$ không phụ thuộc vào vị trí điểm $C$.*

*Cách 2.1.* (h.4) Kẻ $DG \perp AB$; $CH \perp AB$; $EI \perp AB$ ($G, H, I \in AB$). Từ $\widehat{ACH} = \widehat{GAD}$ (cùng phụ với góc $CAB$) $\Rightarrow \triangle GDA \sim \triangle HAC$ (g.g) $\Rightarrow \dfrac{GD}{AH} = \dfrac{AG}{CH} = \dfrac{AD}{AC} = k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Cách 2.1">
  <figcaption>Hình 4</figcaption>
</figure>

Tương tự: $\dfrac{EI}{BH} = \dfrac{BI}{CH} = \dfrac{BE}{BC} = k \Rightarrow \dfrac{AG}{CH} = \dfrac{BI}{CH} \Rightarrow AG = BI$; $GD + EI = k(AH + BH) = k \cdot AB$.

Gọi $O$ là trung điểm của $AB$ ta có: $OA + AG = OB + BI \Rightarrow OG = OI$.

Lúc đó $OF$ là đường trung bình hình thang vuông $GIED$, nên: $OF = \dfrac{GD + EI}{2} = \dfrac{k \cdot AB}{2}$; $EI \perp AB$ và $OF \parallel EI \Rightarrow OF \perp AB$. Vì thế $OF$ là đường trung trực của $AB$, suy ra tam giác $AFB$ cân tại $F$. Mặt khác $OF = \dfrac{k \cdot AB}{2}$ (chứng minh trên), do đó trung điểm $F$ của $DE$ là điểm cố định.

*Cách 2.2.* Chọn hệ trục tọa độ có gốc tọa độ $O(0; 0)$ là trung điểm của $AB$. Gọi tọa độ của $C$ là $C(a; b)$ và giả thiết $a < 0$, $b > 0$. Giả sử $AB = 2c > 0$ và $A(-c; 0)$ và $B(c; 0)$. Kẻ $DG \perp AB$; $CH \perp AB$; $EI \perp AB$ ($G, H, I \in AB$). Ta có $\widehat{ACH} = \widehat{DAG} \Rightarrow \triangle GDA \sim \triangle HAC \Rightarrow GD = k \cdot AH$ và $AG = k \cdot HC$.

Tương tự $EI = k \cdot BH$ và $BI = k \cdot HC$. Lúc đó $D(-c - kb; k(c + a))$; $E(c + kb; k(c - a))$. Do $F$ là trung điểm của $DE$ nên tọa độ của $F$ là $F(0; kc)$, suy ra $F$ là điểm cố định.

Tiếp tục mở rộng giả thiết $\widehat{CAD} = \widehat{CBE} = 90^\circ$ thành giả thiết hai góc $\widehat{CAD}$ và $\widehat{CBE}$ đều không đổi và có tổng bằng $180^\circ$, chúng ta cần bổ đề sau:

**Bổ đề 1.** *Cho $\widehat{xAy} = \alpha$, không đổi. Trên hai tia $Ax$ và $Ay$ lần lượt lấy hai điểm $B$ và $C$ sao cho $\dfrac{AC}{AB} = k$. Trên $BC$ lấy điểm $H$ sao cho $\dfrac{HC}{HB} = k'$. Chứng minh số đo $\widehat{BAH}$ và $\widehat{CAH}$ không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Bổ đề 1">
  <figcaption>Hình 5</figcaption>
</figure>

*Chứng minh.* Trên tia $Ax, Ay$ lần lượt lấy điểm $B'$ và $C'$ bất kỳ sao cho: $\dfrac{AC'}{AB'} = k; B \ne B'$ (h.5). Trên đoạn thẳng $B'C'$ lấy điểm $H'$ sao cho $\dfrac{H'C'}{H'B'} = k'$. Ta phải chứng minh: $\widehat{BAH} = \widehat{B'AH'}$.

Theo giả thiết và cách dựng: $\dfrac{HC}{HB} = \dfrac{H'C'}{H'B'} = k' \Rightarrow \dfrac{HB}{H'B'} = \dfrac{HC}{H'C'} = \dfrac{HB + HC}{H'B' + H'C'} = \dfrac{BC}{B'C'}$. Từ $\dfrac{AB}{AB'} = \dfrac{BC}{B'C'}$ ($\triangle ABC \sim \triangle AB'C'$) $\Rightarrow \dfrac{AB}{AB'} = \dfrac{HB}{H'B'}$ (1).

Ta lại có: $\dfrac{AC}{AB} = \dfrac{AC'}{AB'} = k \Rightarrow BC \parallel B'C'$, suy ra $\triangle ABC \sim \triangle AB'C' \Rightarrow \widehat{ABC} = \widehat{AB'C'}$ (2).

Từ (1) và (2) ta có: $\triangle ABH \sim \triangle AB'H'$ (c.g.c). Suy ra $\widehat{BAH} = \widehat{B'AH'}$. Do đó góc $BAH$ không đổi. Tương tự góc $CAH$ không đổi (đpcm).

Áp dụng bổ đề 1 chúng ta có cách giải thứ ba cho bài toán 2 và cũng là cơ sở để giải quyết bài toán 3.

*Cách 2.3 (bài toán 2).* (h.6) Gọi $J$ và $K$ lần lượt là trung điểm của $DC$ và $EC$. Khi đó $FK \parallel DC \Rightarrow \widehat{FKC} + \widehat{JCK} = 180^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6 — Cách 2.3">
  <figcaption>Hình 6</figcaption>
</figure>

Gọi $B'$ là điểm đối xứng của $B$ qua $K$. Ta chứng minh được: $\triangle DAC \sim \triangle B'CB \Rightarrow \triangle JCA \sim \triangle KBC$. Suy ra: $\dfrac{KB}{JC} = \dfrac{CB}{CA} = \dfrac{KB}{KF}$. Thêm vào đó:

$$\widehat{FKB} = \widehat{FKC} + \widehat{CKB} = 180^\circ - \widehat{JCK} + \widehat{AJC} = 180^\circ - (360^\circ - \widehat{JCA} - \widehat{KCB} - \widehat{ACB}) + \widehat{AJC} = \widehat{ACB} - 180^\circ + \widehat{JCA} + \widehat{JAC} + \widehat{AJC} = \widehat{ACB}.$$

Vì thế: $\triangle FKB \sim \triangle ACB$ (c.g.c) $\Rightarrow \widehat{KBF} = \widehat{CBA}$, nên $\widehat{FBA} = \widehat{ABC} \pm \widehat{FBC} = \widehat{KBF} \pm \widehat{FBC} = \widehat{KBC}$. Lại có góc $KBC$ không đổi (theo bổ đề 1: $\dfrac{BE}{BC} = k; \widehat{CBE} = 90^\circ; \dfrac{KC}{KE} = 1$), vì vậy số đo góc $FBA$ không đổi. Tương tự số đo góc $FAB$ không đổi. Theo giả thiết $A$ và $B$ cố định, nên trung điểm $F$ của $DE$ cố định, không phụ thuộc vào vị trí điểm $C$.

**Bài toán 3.** *Cho tam giác $ABC$ ($AB$ cố định, $C$ tùy ý). Về phía ngoài tam giác $ABC$ ta dựng hai tam giác $ADC$ và $BEC$ thỏa mãn điều kiện $\dfrac{AD}{AC} = \dfrac{BE}{BC} = k > 0$; hai góc $\widehat{CAD}$ và $\widehat{CBE}$ đều không đổi và có tổng bằng $180^\circ$. Chứng minh rằng trung điểm $F$ của $DE$ không phụ thuộc vào vị trí điểm $C$.*

**Lời giải.** (h.7) Gọi $J$ và $K$ lần lượt là trung điểm của $DC$ và $EC$. Khi đó $FK \parallel DC \Rightarrow \widehat{FKC} + \widehat{JCK} = 180^\circ$. Gọi $B'$ là điểm đối xứng của $B$ qua $K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7 — Bài toán 3">
  <figcaption>Hình 7</figcaption>
</figure>

Từ $\triangle DAC \sim \triangle B'CB$ (c.g.c) $\Rightarrow \triangle JCA \sim \triangle KBC \Rightarrow \dfrac{KB}{JC} = \dfrac{CB}{CA} = \dfrac{KB}{KF}$. Mặt khác

$$\widehat{FKB} = \widehat{FKC} + \widehat{CKB} = 180^\circ - \widehat{JCK} + \widehat{AJC} = 180^\circ - (360^\circ - \widehat{JCA} - \widehat{KCB} - \widehat{ACB}) + \widehat{AJC} = \widehat{ACB} - 180^\circ + \widehat{JCA} + \widehat{JAC} + \widehat{AJC} = \widehat{ACB}.$$

Vì thế: $\triangle FKB \sim \triangle ACB$ (c.g.c) $\Rightarrow \widehat{KBF} = \widehat{CBA}$, nên $\widehat{FBA} = \widehat{ABC} \pm \widehat{FBC} = \widehat{KBF} \pm \widehat{FBC} = \widehat{KBC}$. Lại có góc $KBC$ không đổi (theo bổ đề 1: $\dfrac{BE}{BC} = k; \widehat{CBE} = \alpha; \dfrac{KC}{KE} = 1$), vì vậy số đo góc $FBA$ không đổi. Tương tự số đo góc $FAB$ không đổi, nên $F$ là điểm cố định.

Để chứng minh được bài toán mở rộng chúng ta cần tiếp bổ đề 2.

**Bổ đề 2.** *Cho hai tam giác $ABC$ và $DEF$ có $\widehat{BAC} + \widehat{DEF} = 180^\circ$ và $\dfrac{AC}{AB} = k; \dfrac{EF}{DE} = k'$. Trên cạnh $BC$ và $DF$ theo thứ tự lấy điểm $H$ và $G$ sao cho $\dfrac{DG}{GF} = \dfrac{CH}{HB} = \dfrac{k}{k'}$. Chứng minh: $\triangle HBA \sim \triangle GED$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8 — Bổ đề 2">
  <figcaption>Hình 8</figcaption>
</figure>

*Chứng minh.* Trên tia đối của tia $GE$ lấy điểm $E'$ sao cho: $\dfrac{GE'}{GE} = \dfrac{k}{k'} = \dfrac{DG}{GF}$. Khi đó $EF \parallel DE' \Rightarrow \widehat{E'DE} = 180^\circ - \widehat{DEF} = \widehat{BAC}$. Ta có: $\widehat{E'DE} = \widehat{BAC}$; $\dfrac{AC}{AB} = \dfrac{DE'}{DE} = k$ (gt) $\Rightarrow \triangle ABC \sim \triangle DEE'$ (c.g.c) $\Rightarrow \dfrac{AB}{DE} = \dfrac{BC}{EE'}$. Mặt khác: $\dfrac{E'G}{GE} = \dfrac{CH}{HB} = \dfrac{k}{k'} \Rightarrow \dfrac{BC}{EE'} = \dfrac{HB}{GE} \Rightarrow \dfrac{AB}{DE} = \dfrac{HB}{GE}$.

Thêm vào đó: $\widehat{DEE'} = \widehat{ABC}$ ($\triangle ABC \sim \triangle DEE'$), suy ra $\triangle HBA \sim \triangle GED$ (đpcm).

**Bài toán mở rộng.** *Cho tam giác $ABC$ ($AB$ cố định, $C$ tùy ý). Về phía ngoài tam giác $ABC$ dựng hai tam giác $ADC$ và $BEC$ thỏa điều kiện: hai góc $\widehat{CAD}$ và $\widehat{CBE}$ đều không đổi và có tổng bằng $180^\circ$, $\dfrac{AD}{AC} = k$; $\dfrac{BE}{BC} = k'$. Trên đoạn $DE$ lấy điểm $F$ sao cho $\dfrac{DF}{FE} = \dfrac{k}{k'}$. Chứng minh điểm $F$ không phụ thuộc vào vị trí điểm $C$.*

**Lời giải.** (h.9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-01-h9.svg' | relative_url }}" alt="Hình 9 — Bài toán mở rộng">
  <figcaption>Hình 9</figcaption>
</figure>

Lấy $J \in DC$ và $K \in EC$ sao cho $\dfrac{DJ}{JC} = \dfrac{CK}{KE} = \dfrac{k}{k'} = \dfrac{DF}{FE}$, khi đó $FK \parallel DC \Rightarrow \widehat{FKC} + \widehat{JCK} = 180^\circ$.

Lấy $B'$ ở trên tia đối tia $KB$ sao cho $\dfrac{KB'}{KB} = \dfrac{k}{k'} = \dfrac{CK}{KE}$. Thì $B'C \parallel BE \Rightarrow \widehat{B'CB} = 180^\circ - \widehat{CBE} = \alpha = \widehat{CAD}$. Và: $\dfrac{B'C}{BC} = \dfrac{B'C}{BE} \cdot \dfrac{BE}{BC} = \dfrac{k}{k'} \cdot k' = k = \dfrac{AD}{AC} \Rightarrow \triangle DAC \sim \triangle B'CB \Rightarrow \triangle JCA \sim \triangle KBC$ (Bổ đề 2). Suy ra: $\dfrac{CB}{CA} = \dfrac{KB}{JC} = \dfrac{KB}{KF}$ ($FKCJ$ là hình bình hành).

$$\widehat{FKB} = \widehat{FKC} + \widehat{CKB} = 180^\circ - \widehat{JCK} + \widehat{AJC} = 180^\circ - (360^\circ - \widehat{JCA} - \widehat{KCB} - \widehat{ACB}) + \widehat{AJC} = \widehat{ACB} - 180^\circ + \widehat{JCA} + \widehat{JAC} + \widehat{AJC} = \widehat{ACB}.$$

Vì thế: $\triangle FKB \sim \triangle ACB$ (c.g.c) $\Rightarrow \widehat{KBF} = \widehat{CBA}$, nên: $\widehat{FBA} = \widehat{ABC} \pm \widehat{FBC} = \widehat{KBF} \pm \widehat{FBC} = \widehat{KBC}$. Do đó số đo góc $FBA$ không đổi (Bổ đề 1). Tương tự số đo góc $FAB$ không đổi. Theo giả thiết $A$ và $B$ cố định. Do đó điểm $F$ của $DE$ cố định.

Như vậy bài toán mở rộng của *"Bài toán đi tìm kho báu"* đã được giải quyết. Thực chất *"Bài toán đi tìm kho báu"* là dạng toán chứng minh đường thẳng đi qua một điểm cố định (đường thẳng $DE$ luôn đi qua điểm cố định $F$ khi $A, B$ cố định và $C$ bất kỳ).

Bài toán đã mở rộng từ hai góc $\widehat{CAD}$ và $\widehat{CBE}$ đều vuông và do đó có tổng bằng $180^\circ$ đến hai góc $\widehat{CAD}$ và $\widehat{CBE}$ chỉ cần không đổi và có tổng bằng $180^\circ$, nhưng liệu tổng hai góc $CAD$ và $CBE$ khác $180^\circ$ thì cần thêm điều kiện gì để bài toán trên vẫn còn đúng,... Xin mời các bạn cùng góp sức để làm phong phú thêm kho tàng toán học sơ cấp phục vụ cho việc nghiên cứu và dạy học môn Toán.
