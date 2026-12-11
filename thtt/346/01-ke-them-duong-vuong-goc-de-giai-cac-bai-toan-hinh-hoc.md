---
layout: thtt_article
title: "Kẻ thêm đường vuông góc để giải các bài toán hình học"
slug: "01-ke-them-duong-vuong-goc-de-giai-cac-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 346
month: "04"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/346/01-ke-them-duong-vuong-goc-de-giai-cac-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Việc kẻ thêm đường trong bài toán hình học nhằm tạo thêm những mối quan hệ giữa các yếu tố về cạnh và góc trong bài toán. Kẻ thêm đường vuông góc là một cách thường được nghĩ đến khi chưa tìm ngay được lời giải của bài toán. Ta thường kẻ thêm đường vuông góc trong các trường hợp sau đây.

### 1. Kẻ đường vuông góc nhằm tạo ra nửa tam giác đều

Thường dùng cách này khi giải bài toán có góc $60^\circ, 120^\circ, 30^\circ, 150^\circ$.

**Thí dụ 1 (Lớp 8).** *Cho tam giác $ABC$ có $\widehat{A} = 120^\circ, AB = 4, AC = 6$. Tính độ dài đường trung tuyến $AM$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(h. 1).* Kẻ $BH \perp AC$. Tam giác $ABH$ vuông tại $H$ có $\widehat{BAH} = 60^\circ$ nên $AH = \dfrac{AB}{2} = 2$. Áp dụng định lí Pythagore, ta tính được $BH = 2\sqrt{3}$. Còn $CH = HA + AC = 2 + 6 = 8$. Kẻ $MK \perp CH$ thì $HK = \dfrac{HC}{2} = 4$ nên $AK = 2$. Ta lại có $MK = \dfrac{BH}{2} = \sqrt{3}$ nên $AM^2 = AK^2 + MK^2 = 4 + 3 = 7$. Vậy $AM = \sqrt{7}$.

### 2. Kẻ đường vuông góc nhằm tạo ra tam giác vuông cân

Thường dùng cách này khi giải bài toán có góc $45^\circ, 135^\circ$.

**Thí dụ 2 (Lớp 8).** *Cho tam giác $ABC$ có $\widehat{A} = 45^\circ$. Chứng minh rằng diện tích của tam giác $ABC$ bằng $\dfrac{AB^2 + AC^2 - BC^2}{4}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Giả sử $AC \ge AB$. Kẻ $BH \perp AC$. Ta có tam giác $ABH$ vuông cân tại $H$. Đặt $AH = BH = m$, $HC = n$. Khi đó:

$$AB^2 + AC^2 - BC^2 = (m\sqrt{2})^2 + (m + n)^2 - (m^2 + n^2) = 2m(m + n) = 2 \cdot BH \cdot AC = 4S_{ABC}.$$

**Thí dụ 3 (Lớp 8).** *Cho tam giác $ABC$ có $\widehat{A} = 135^\circ, BC = 5$, đường cao $AH = 1$. Tính độ dài các cạnh $AB$ và $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** *(h. 3).* Kẻ $CK \perp AB$. Ta có $\widehat{CAK} = 45^\circ$ nên tam giác $ACK$ vuông cân tại $K$. Đặt $AB = x$, $AK = KC = y$. Ta có $\triangle HBA \sim \triangle KBC$ (g.g) nên:

$$\frac{AH}{KC} = \frac{AB}{BC} \implies \frac{1}{y} = \frac{x}{5} \implies xy = 5 \qquad (1)$$

Xét tam giác $BKC$ vuông, ta có $BK^2 + KC^2 = BC^2 \iff x^2 + 2xy + 2y^2 = 25$ $(2)$.

Từ (1) và (2) ta tìm được $(x; y) = (\sqrt{5}; \sqrt{5})$ hoặc $(x; y) = \left(\sqrt{10}; \dfrac{\sqrt{10}}{2}\right)$. Từ đó suy ra $AB = \sqrt{5}; AC = \sqrt{10}$ hoặc $AB = \sqrt{10}; AC = \sqrt{5}$.

### 3. Kẻ đường vuông góc nhằm tạo ra tam giác vuông

**Thí dụ 4 (Lớp 8).** *Tứ giác $ABCD$ có $O$ là giao điểm hai đường chéo, $AB = 6, OA = 8, OB = 4, OD = 6$. Tính độ dài $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải** *(h. 4).* Kẻ $AH \perp OB$. Đặt $BH = x$, $AH = y$. Áp dụng định lí Pythagore vào các tam giác $ABH$ và $AOH$, ta có $x^2 + y^2 = 36$ và $(x + 4)^2 + y^2 = 64$. Từ đó ta tìm được $x = \dfrac{3}{2}$, $y^2 = \dfrac{135}{4}$. Do đó $AD^2 = HD^2 + AH^2 = y^2 + (x + 10)^2 = 166$. Vậy $AD = \sqrt{166}$.

### 4. Kẻ đường vuông góc nhằm tạo ra hai tam giác vuông bằng nhau

**Thí dụ 5 (Lớp 9).** *Cho tam giác $ABC$ vuông tại $A$, đường phân giác $BD$. Biết $BD = 7, DC = 15$. Tính độ dài $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** *(h. 5).* Kẻ $DE \perp BC$. Ta có $\triangle ABD = \triangle EBD$ (cạnh huyền – góc nhọn) nên $DA = DE$, $BA = BE$, suy ra $BD$ là đường trung trực của $AE$. Gọi $H$ là giao điểm của $AE$ và $BD$. Lấy $K$ đối xứng với $D$ qua $H$. Tứ giác $AKED$ là hình thoi. Đặt $EK = ED = AD = x$, $DH = HK = y$. Tam giác $EBD$ vuông nên $ED^2 = DB \cdot DH$, suy ra $x^2 = 7y$ $(1)$. Do $EK \parallel AC$ nên $\dfrac{EK}{CD} = \dfrac{BK}{BD} \iff \dfrac{x}{15} = \dfrac{7 - 2y}{7}$ $(2)$.

Từ (1) và (2) suy ra $30x^2 + 49x - 735 = 0$. Nghiệm dương của phương trình là $x = 4{,}2$. Vậy $AD = 4{,}2$.

### 5. Kẻ đường vuông góc nhằm tạo ra hai tam giác vuông đồng dạng

**Thí dụ 6.** *Cho tam giác $ABC$ ngoại tiếp đường tròn $(O)$. Gọi $D, E, F$ theo thứ tự là tiếp điểm trên các cạnh $BC, AB, AC$. Gọi $H$ là chân đường vuông góc kẻ từ $D$ đến $EF$. Chứng minh rằng $\widehat{BHE} = \widehat{CHF}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 6">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải** *(h. 6).* Kẻ $BI, CK$ vuông góc với $EF$. Tam giác $AEF$ cân tại $A$ nên $\widehat{BEI} = \widehat{CFK}$. Ta có $\triangle BEI \sim \triangle CFK$ (g.g). Từ đó suy ra:

$$\frac{BI}{CK} = \frac{BE}{CF} = \frac{BD}{CD} = \frac{HI}{HK}$$

nên $\triangle BHI \sim \triangle CHK$. Do đó $\widehat{BHE} = \widehat{CHF}$.

### Bài tập luyện tập

**Bài 1 (Lớp 7).** Cho tam giác $ABC$ có $\widehat{B} = 120^\circ, AB = 7, BC = 8$. Tính độ dài $AC$.

**Bài 2 (Lớp 7).** Cho tam giác $ABC$ có $\widehat{B} = 45^\circ, \widehat{C} = 120^\circ$. Trên tia đối của tia $CB$ lấy điểm $D$ sao cho $CD = 2CB$. Tính số đo góc $ADB$.

**Bài 3 (Lớp 7).** Cho tam giác $ABC$ ($AC > AB$), đường phân giác $AD$. Trên cạnh $AC$ lấy điểm $E$ sao cho $\widehat{CDE} = \widehat{BAC}$. Chứng minh rằng $DB = DE$.

**Bài 4 (Lớp 8).** Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Trên cạnh $AC$ lấy điểm $E$ sao cho $AE = AB$. Gọi $M$ là trung điểm của $BE$. Chứng minh rằng $HM$ là tia phân giác của góc $AHC$.

**Bài 5 (Lớp 8).** Cho tam giác $ABC$ vuông cân tại $A$. Các điểm $D, E, F$ theo thứ tự nằm trên các cạnh $AB, BC, CA$ sao cho $\dfrac{AD}{DB} = \dfrac{BE}{EC} = \dfrac{CF}{FA}$. Chứng minh rằng $AE$ vuông góc với $DF$.

**Bài 6 (Lớp 9).** Hai đường tròn $(O)$ và $(O')$ có cùng bán kính $R$, cắt nhau tại $A$ và $B$, trong đó $\widehat{OAO'} = 90^\circ$. Vẽ cát tuyến chung $MAN$. Tính tổng $AM^2 + AN^2$ theo $R$.
